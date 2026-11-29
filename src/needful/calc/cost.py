"""Rekenkern: pure Python, geen I/O, volledig getest.

Voorbeeld uit de pitch: €149 · 3× per jaar · 4 jaar → €12,42 per gebruik.
Met de extra kosten erbij (€2,20 per keer, €8 per jaar: samen €58,40) → €17,28 per gebruik.
"""

import math
from dataclasses import dataclass
from typing import Literal


def total_uses(uses_per_year: int, years: int) -> int:
    """Totaal aantal gebruiken."""
    return uses_per_year * years


def cost_per_use(price: float, uses_per_year: int, years: int) -> float:
    """Kost per gebruik in euro, afgerond op 2 cijfers."""
    if price <= 0:
        raise ValueError("prijs moet groter zijn dan 0")
    uses = total_uses(uses_per_year, years)
    if uses <= 0:
        raise ValueError("aantal gebruiken moet groter zijn dan 0")
    return round(price / uses, 2)


@dataclass(frozen=True)
class Cost:
    """Wat iets kost: eenmalig (de aankoop), per keer (stroom, water, huur) en per jaar
    (onderhoud, abonnement). Kopen en elk alternatief rekenen met dezelfde vorm, zodat het
    advies en de vergelijking altijd dezelfde getallen gebruiken."""

    once: float = 0
    per_use: float = 0
    per_year: float = 0

    def total(self, uses_per_year: int, years: int) -> float:
        """Alles samen over de hele gebruiksduur, afgerond op 2 cijfers.
        Pitch, €149 + €2,20 per keer + €8 per jaar, 3× per jaar, 4 jaar → €207,40."""
        return round(
            self.once + self.per_use * total_uses(uses_per_year, years) + self.per_year * years,
            2,
        )

    def extra(self, uses_per_year: int, years: int) -> float:
        """Enkel wat er bovenop de aankoop komt (per keer en per jaar). Pitch → €58,40."""
        return Cost(0, self.per_use, self.per_year).total(uses_per_year, years)


Side = Literal["kopen", "alternatief"]


@dataclass(frozen=True)
class BreakEven:
    """Wat is goedkoper als je het weinig gebruikt, en vanaf hoeveel keer per jaar wordt het
    andere goedkoper? switch_from None: dat gebeurt nooit."""

    cheapest_at_first: Side
    switch_from: int | None


def break_even(*, buy: Cost, alternative: Cost, years: int) -> BreakEven:
    """Vergelijk zelf kopen met een alternatief over dezelfde gebruiksduur.

    Wie vooraf meer kost (eenmalig en per jaar samen), haalt dat enkel in als hij per keer
    goedkoper is. Vier uitkomsten:
    - het alternatief is eerst goedkoper, kopen vanaf n keer per jaar (wasmachine €600 + €0,79
      per keer + €15 per jaar tegenover een wassalon van €7, 4 jaar → vanaf 27 keer);
    - het alternatief blijft altijd goedkoper (vooraf niet duurder, per keer niet duurder);
    - kopen blijft altijd goedkoper;
    - kopen is eerst goedkoper, het alternatief vanaf n keer per jaar (vooraf duurder, per keer
      goedkoper).
    """
    if years <= 0:
        raise ValueError("aantal jaar moet groter zijn dan 0")
    # wat kopen vooraf méér kost, en wat het alternatief per keer méér kost
    head_start = buy.once - alternative.once + (buy.per_year - alternative.per_year) * years
    more_per_use = alternative.per_use - buy.per_use

    if head_start > 0:
        first, catch_up, per_use_gain = "alternatief", head_start, more_per_use
    elif head_start < 0:
        first, catch_up, per_use_gain = "kopen", -head_start, -more_per_use
    else:
        # vooraf even duur: wie per keer goedkoper is, wint altijd
        first = "kopen" if more_per_use > 0 else "alternatief"
        return BreakEven(cheapest_at_first=first, switch_from=None)

    if per_use_gain <= 0:
        return BreakEven(cheapest_at_first=first, switch_from=None)
    # het kleinste aantal keer per jaar waarbij de ander écht goedkoper is
    switch_from = math.floor(catch_up / (per_use_gain * years)) + 1
    if switch_from <= 1:
        other: Side = "kopen" if first == "alternatief" else "alternatief"
        return BreakEven(cheapest_at_first=other, switch_from=None)
    return BreakEven(cheapest_at_first=first, switch_from=switch_from)
