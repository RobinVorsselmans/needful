"""Vraag 3 in de Kringwinkelstip-stijl.

Regels uit het prototype (.design/prototype/vraag-3.html):
- elke plaats is een sticker in de kleur van wat je er kan doen:
  groen = lenen, blauw = huren, roze = tweedehands (op de kaart én in de lijst)
- elke plaats in de lijst is een wit kaartje met naam, soort en afstand, en de prijs rechts
- de kop toont het product als chip
"""

import pytest
from nicegui.element import Element
from nicegui.testing import User


def texts(element: Element) -> list[str]:
    """Alle teksten in een element en zijn kinderen."""
    return [getattr(d, "text", "") for d in element.descendants()]


@pytest.mark.parametrize(
    ("name", "colour"),
    [
        ("Gereedschapsbib", "green"),
        ("Buren", "green"),
        ("Brico Hub", "blue"),
        ("Tweedehands", "pink"),
    ],
)
async def test_each_place_wears_the_colour_of_what_you_can_do(
    user: User, name: str, colour: str
) -> None:
    await user.open("/vraag/3")
    (row,) = [r for r in user.find(marker="place").elements if name in texts(r)]
    assert f"nf-c-{colour}" in row.classes


async def test_map_pins_wear_the_same_colours(user: User) -> None:
    await user.open("/vraag/3")
    pins = user.find(marker="map-pin").elements
    colours = sorted(next(c for c in pin.classes if c.startswith("nf-c-")) for pin in pins)
    assert colours == ["nf-c-blue", "nf-c-green", "nf-c-green", "nf-c-pink"]


async def test_header_shows_the_product(user: User) -> None:
    await user.open("/vraag/3")
    await user.should_see(marker="product-chip", content="hogedrukreiniger")
