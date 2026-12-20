"""Vraag 2 in de Kringwinkelstip-stijl.

Regels uit het prototype (.design/prototype/vraag-2.html):
- de som staat uitgeschreven: prijs ÷ (keer per jaar × jaren)
- de uitkomst landt als oranje prijssticker (oranje = kopen) met "per gebruik"
- verander je een getal, dan volgen som en sticker meteen
- de kop toont het product als chip
"""

from nicegui import ui
from nicegui.testing import User


async def test_sum_is_written_out(user: User) -> None:
    await user.open("/vraag/2")
    await user.should_see("€149 ÷ (3 × 4)")


async def test_cost_per_use_lands_as_an_orange_sticker(user: User) -> None:
    await user.open("/vraag/2")
    (label,) = user.find(marker="sticker", content="€12,42").elements
    assert "nf-c-orange" in label.classes


async def test_sum_and_sticker_follow_the_fields(user: User) -> None:
    """Zes keer per jaar in plaats van drie: de helft per gebruik."""
    await user.open("/vraag/2")
    (uses,) = user.find(kind=ui.number, content="Gebruik per jaar").elements
    uses.value = 6
    await user.should_see("€149 ÷ (6 × 4)")
    await user.should_see(marker="sticker", content="€6,21")


async def test_header_shows_the_product(user: User) -> None:
    await user.open("/vraag/2")
    await user.should_see(marker="product-chip", content="hogedrukreiniger")
