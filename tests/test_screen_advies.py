"""Advies in de Kringwinkelstip-stijl.

Regels uit het prototype (.design/prototype/advies.html):
- de besparing landt als grote sticker in de kleur van de uitkomst (lenen = groen)
- de duurzaamheidsscore staat ernaast als gele sticker
- elke mogelijkheid in de vergelijking draagt haar kleur, met een bolletje op schaal:
  hoe groter het bolletje, hoe duurder; gratis is een lege gestippelde ring
- wat het advies kiest, licht op in zijn eigen tint
- de achtergrond is licht, niet meer geel (nagekeken met een schermafdruk)
"""

from nicegui.element import Element
from nicegui.testing import User


def texts(element: Element) -> list[str]:
    return [getattr(d, "text", "") for d in element.descendants()]


def option(user: User, name: str) -> Element:
    (row,) = [r for r in user.find(marker="option").elements if any(name in t for t in texts(r))]
    return row


def dot_size(row: Element) -> float:
    (dot,) = [d for d in row.descendants() if "nf-scale-dot" in d.classes]
    if "is-zero" in dot.classes:
        return 0
    return float(dot.style["--s"].removesuffix("px"))


async def test_saving_lands_as_a_sticker_in_the_colour_of_the_outcome(user: User) -> None:
    await user.open("/advies")
    (label,) = user.find(marker="outcome").elements
    assert label.text == "€149"
    assert "nf-c-green" in label.classes


async def test_score_sits_beside_it_as_a_sun_sticker(user: User) -> None:
    await user.open("/advies")
    (label,) = user.find(marker="sticker", content="62/100").elements
    assert "nf-c-sun" in label.classes


async def test_each_option_wears_its_colour_and_the_advice_lights_up(user: User) -> None:
    await user.open("/advies")
    for name, colour in [
        ("Kopen", "orange"),
        ("Huren", "blue"),
        ("Tweedehands", "pink"),
        ("Lenen", "green"),
    ]:
        assert f"nf-c-{colour}" in option(user, name).classes
    wins = [r for r in user.find(marker="option").elements if "is-win" in r.classes]
    assert wins == [option(user, "Lenen")]


async def test_dots_are_drawn_to_scale(user: User) -> None:
    """Huren (€25) > kopen (€12,42) > tweedehands (€5) > lenen (gratis: lege ring)."""
    await user.open("/advies")
    sizes = [dot_size(option(user, n)) for n in ("Huren", "Kopen", "Tweedehands", "Lenen")]
    assert sizes == sorted(sizes, reverse=True)
    assert sizes[-1] == 0
