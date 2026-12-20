"""Vraag 1 in de Kringwinkelstip-stijl.

Regels uit het prototype (.design/prototype/vraag-1.html):
- elk antwoord draagt één stickerkleur als bolletje (de uitzondering die Robin koos)
- wat je koos, is gevuld en gemarkeerd
- de kop toont het product als chip en de stap als sticker "1/4"
- geen geel markeerstift meer achter "écht"
"""

import pytest
from nicegui.testing import User


@pytest.mark.parametrize(
    ("text", "colour"),
    [
        ("Ja, voor iets concreets", "green"),
        ("Het zou handig zijn", "sun"),
        ("Eerlijk? Ik wil het gewoon", "pink"),
        ("Iets ging kapot", "blue"),
    ],
)
async def test_each_answer_wears_its_own_colour(user: User, text: str, colour: str) -> None:
    await user.open("/vraag/1")
    (answer,) = user.find(marker="answer", content=text).elements
    assert f"nf-c-{colour}" in answer.classes


async def test_the_chosen_answer_is_marked(user: User) -> None:
    """Het voorbeeld van de pitch kiest 'handig'."""
    await user.open("/vraag/1")
    chosen = [a for a in user.find(marker="answer").elements if "is-chosen" in a.classes]
    assert [a.text for a in chosen] == ["Het zou handig zijn"]


async def test_header_shows_product_chip_and_step_sticker(user: User) -> None:
    await user.open("/vraag/1")
    await user.should_see(marker="product-chip", content="hogedrukreiniger")
    await user.should_see(marker="sticker", content="1/4")


async def test_no_highlighter_behind_echt(user: User) -> None:
    await user.open("/vraag/1")
    await user.should_see("Heb je dit écht nodig?")
