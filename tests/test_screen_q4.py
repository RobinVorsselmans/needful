"""Vraag 4 in de Kringwinkelstip-stijl.

Regels uit het prototype (.design/prototype/vraag-4.html):
- per criterium drie keuzes "ja / deels / nee", zonder ✓ ~ ✗-tekens (het bolletje zegt het al)
- de score landt als gele sticker (geel = wat jij koos)
- verander je een keuze, dan volgt de sticker meteen
- de kop toont het product als chip
"""

from nicegui import ui
from nicegui.testing import User


async def test_choices_are_plain_words(user: User) -> None:
    await user.open("/vraag/4")
    toggles = user.find(kind=ui.toggle).elements
    assert len(toggles) == 4
    assert all(list(t.options.values()) == ["ja", "deels", "nee"] for t in toggles)


async def test_score_lands_as_a_sun_sticker(user: User) -> None:
    await user.open("/vraag/4")
    (label,) = user.find(marker="sticker", content="62").elements
    assert "nf-c-sun" in label.classes


async def test_score_sticker_follows_the_choices(user: User) -> None:
    """Herstelbaar 'ja' in plaats van 'deels': de score stijgt."""
    await user.open("/vraag/4")
    toggles = user.find(kind=ui.toggle).elements
    repairable = next(t for t in toggles if t.value == "deels")
    repairable.value = "ja"
    (label,) = user.find(marker="score").elements
    assert int(label.text) > 62


async def test_header_shows_the_product(user: User) -> None:
    await user.open("/vraag/4")
    await user.should_see(marker="product-chip", content="hogedrukreiniger")
