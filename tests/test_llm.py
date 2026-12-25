"""De koppeling met OpenRouter, zonder internet: httpx krijgt een nagemaakte server."""

import json

import httpx
import pytest
from pydantic import BaseModel, ConfigDict

from needful.alternatives import llm


class Answer(BaseModel):
    model_config = ConfigDict(extra="forbid")

    product: str
    co2_kg: float


def openrouter(content: str) -> dict:
    """Een antwoord zoals OpenRouter het geeft, met deze tekst van het model erin."""
    return {"choices": [{"message": {"content": content}}], "usage": {"total_tokens": 42}}


@pytest.fixture
def server(monkeypatch):
    """Zet een sleutel en vervang OpenRouter door `server.reply`; `server.requests` houdt bij
    wat er gevraagd werd."""
    monkeypatch.setenv("OPENROUTER_API_KEY", "test-sleutel")

    class Server:
        def __init__(self):
            self.requests: list[httpx.Request] = []
            self.reply = httpx.Response(200, json=openrouter('{"product": "boor", "co2_kg": 12}'))

    server = Server()

    def handle(request: httpx.Request) -> httpx.Response:
        server.requests.append(request)
        if isinstance(server.reply, Exception):
            raise server.reply
        return server.reply

    real_client = httpx.AsyncClient
    monkeypatch.setattr(
        llm.httpx,
        "AsyncClient",
        lambda **kwargs: real_client(transport=httpx.MockTransport(handle), **kwargs),
    )
    return server


def test_valid_answer_is_parsed():
    data = openrouter('{"product": "boor", "co2_kg": 12}')
    assert llm.parse_answer(data, Answer) == Answer(product="boor", co2_kg=12)


def test_answer_that_is_no_json_gives_none():
    assert llm.parse_answer(openrouter("Sorry, dat weet ik niet."), Answer) is None


def test_answer_with_missing_field_gives_none():
    assert llm.parse_answer(openrouter('{"co2_kg": 12}'), Answer) is None


def test_answer_with_an_extra_field_gives_none():
    content = '{"product": "boor", "co2_kg": 12, "bijverzonnen": true}'
    assert llm.parse_answer(openrouter(content), Answer) is None


def test_empty_response_gives_none():
    assert llm.parse_answer({"choices": []}, Answer) is None


async def test_without_api_key_the_llm_is_skipped(server, monkeypatch):
    monkeypatch.setenv("OPENROUTER_API_KEY", "")
    assert await llm.ask("systeem", "vraag", Answer) is None
    assert server.requests == []


async def test_ask_returns_the_parsed_answer(server):
    assert await llm.ask("systeem", "vraag", Answer) == Answer(product="boor", co2_kg=12)


async def test_ask_sends_a_strict_schema_and_the_key(server):
    await llm.ask("systeem", "vraag", Answer)
    request = server.requests[0]
    body = json.loads(request.content)
    assert request.headers["Authorization"] == "Bearer test-sleutel"
    assert [m["role"] for m in body["messages"]] == ["system", "user"]
    schema = body["response_format"]["json_schema"]
    assert schema["strict"] is True
    assert schema["schema"]["additionalProperties"] is False
    assert body["provider"] == {"require_parameters": True}


async def test_server_error_gives_none(server):
    server.reply = httpx.Response(502, json={"error": {"message": "at capacity"}})
    assert await llm.ask("systeem", "vraag", Answer) is None


async def test_timeout_gives_none(server):
    server.reply = httpx.ReadTimeout("te traag")
    assert await llm.ask("systeem", "vraag", Answer) is None


async def test_response_that_is_no_json_gives_none(server):
    server.reply = httpx.Response(200, text="<html>onderhoud</html>")
    assert await llm.ask("systeem", "vraag", Answer) is None


def test_error_from_openrouter_is_logged(caplog):
    # OpenRouter geeft soms 200 met enkel een foutmelding: log die, niet enkel KeyError('choices')
    data = {"error": {"code": 429, "message": "Rate limit exceeded"}}
    assert llm.parse_answer(data, Answer) is None
    assert "Rate limit exceeded" in caplog.text


async def test_error_body_of_a_failed_request_is_logged(server, caplog):
    server.reply = httpx.Response(502, json={"error": {"message": "at capacity"}})
    assert await llm.ask("systeem", "vraag", Answer) is None
    assert "at capacity" in caplog.text


@pytest.mark.parametrize("body", [b"[]", b'"ok"', b"42", b"null"])
async def test_json_that_is_no_object_gives_none(server, caplog, body):
    # issue #10: 200 met JSON die geen object is, gaf een AttributeError tot in het scherm
    server.reply = httpx.Response(200, content=body, headers={"content-type": "application/json"})
    assert await llm.ask("systeem", "vraag", Answer) is None
    assert "geen JSON-object" in caplog.text


class Loose(BaseModel):
    """Zonder extra="forbid": OpenRouter weigert dat schema in strict mode."""

    product: str


class Inner(BaseModel):
    name: str


class LooseInside(BaseModel):
    model_config = ConfigDict(extra="forbid")

    parts: list[Inner]  # het geneste model mist extra="forbid"


@pytest.mark.parametrize("model", [Loose, LooseInside])
async def test_model_without_extra_forbid_is_refused(model):
    # issue #11: zonder additionalProperties: false geeft strict mode een 400, en dus stil None.
    # Daarom een fout bij het ontwikkelen, ook zonder sleutel, in plaats van None in productie.
    with pytest.raises(TypeError, match='extra="forbid"'):
        await llm.ask("systeem", "vraag", model)


async def test_strict_model_with_nested_strict_models_is_accepted(server):
    class Part(BaseModel):
        model_config = ConfigDict(extra="forbid")
        name: str

    class Whole(BaseModel):
        model_config = ConfigDict(extra="forbid")
        parts: list[Part]

    server.reply = httpx.Response(200, json=openrouter('{"parts": [{"name": "kop"}]}'))
    assert await llm.ask("systeem", "vraag", Whole) == Whole(parts=[Part(name="kop")])
