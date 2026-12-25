"""Eén vraag aan een taalmodel via OpenRouter, met het antwoord in een vaste vorm (JSON).

Lukt het niet (geen sleutel, netwerkfout, ongeldig antwoord), dan geeft ask() None terug en
kiest de aanroeper zelf een fallback. De app loopt dus nooit vast door het LLM.
"""

import logging
import time
from typing import Any

import httpx
from pydantic import BaseModel, ValidationError

from needful.settings import Settings

log = logging.getLogger(__name__)

URL = "https://openrouter.ai/api/v1/chat/completions"
TIMEOUT_S = 30


def reported_error(data: Any) -> Any:
    """Wat OpenRouter zelf als fout meegeeft ({"error": {...}}), of None."""
    return data.get("error") if isinstance(data, dict) else None


def parse_answer[T: BaseModel](data: dict[str, Any], answer: type[T]) -> T | None:
    """Haal de JSON uit het antwoord van OpenRouter en controleer ze met het Pydantic-model."""
    try:
        return answer.model_validate_json(data["choices"][0]["message"]["content"])
    except (KeyError, IndexError, TypeError, ValidationError) as error:
        log.warning(
            "ongeldig antwoord van het LLM: %r, fout van OpenRouter: %s",
            error,
            reported_error(data),
        )
        return None


def safe_json(response: httpx.Response) -> Any:
    """De JSON van een antwoord, of None als het geen JSON is (bv. een HTML-foutpagina)."""
    try:
        return response.json()
    except ValueError:
        return None


def loose_objects(schema: Any, path: str = "") -> list[str]:
    """Waar in het schema een object staat dat extra velden toelaat (strict mode weigert dat)."""
    found = []
    if isinstance(schema, dict):
        if schema.get("type") == "object" and schema.get("additionalProperties") is not False:
            found.append(schema.get("title") or path or "het antwoord")
        for key, value in schema.items():
            found += loose_objects(value, f"{path}/{key}")
    elif isinstance(schema, list):
        for index, value in enumerate(schema):
            found += loose_objects(value, f"{path}/{index}")
    return found


def strict_schema(answer: type[BaseModel]) -> dict[str, Any]:
    """Het JSON-schema voor strict mode. Elk model, ook een genest, moet extra="forbid" hebben:
    anders weigert OpenRouter het schema (400) en zou ask() altijd stil None geven."""
    schema = answer.model_json_schema()
    if loose := loose_objects(schema):
        raise TypeError(
            f'{answer.__name__}: zet model_config = ConfigDict(extra="forbid") op {", ".join(loose)}'
        )
    return schema


async def ask[T: BaseModel](system: str, prompt: str, answer: type[T]) -> T | None:
    """Stel de vraag; het antwoord moet de vorm van `answer` hebben, anders None.

    `answer` moet strikt zijn (extra="forbid", ook in geneste modellen), anders TypeError:
    dat is een fout in de code, geen probleem met het LLM."""
    schema = strict_schema(answer)
    settings = Settings()
    if not settings.openrouter_api_key:
        log.info("geen OPENROUTER_API_KEY, LLM overgeslagen")
        return None
    body = {
        "model": settings.openrouter_model,
        "messages": [
            {"role": "system", "content": system},
            {"role": "user", "content": prompt},
        ],
        # het model moet antwoorden in precies de vorm van het Pydantic-model
        "response_format": {
            "type": "json_schema",
            "json_schema": {
                "name": answer.__name__,
                "strict": True,
                "schema": schema,
            },
        },
        # enkel providers die response_format echt ondersteunen
        "provider": {"require_parameters": True},
    }
    headers = {"Authorization": f"Bearer {settings.openrouter_api_key}", "X-Title": "needful."}
    start = time.perf_counter()
    try:
        async with httpx.AsyncClient(timeout=TIMEOUT_S) as client:
            response = await client.post(URL, json=body, headers=headers)
            if response.is_error:
                log.warning(
                    "LLM-vraag mislukt (%s): HTTP %s, fout van OpenRouter: %s",
                    settings.openrouter_model,
                    response.status_code,
                    reported_error(safe_json(response)),
                )
                return None
            data = response.json()
    except (httpx.HTTPError, ValueError) as error:
        log.warning("LLM-vraag mislukt (%s): %r", settings.openrouter_model, error)
        return None
    if not isinstance(data, dict):
        log.warning("LLM-antwoord is geen JSON-object (%s): %r", settings.openrouter_model, data)
        return None
    # usage = tokens en kost: de basis voor de admin-module later
    log.info(
        "LLM %s: %.1f s, gebruik %s",
        settings.openrouter_model,
        time.perf_counter() - start,
        data.get("usage"),
    )
    return parse_answer(data, answer)
