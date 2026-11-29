"""Adviesbepaling: antwoorden -> 1 uitkomst met een reden, pure Python, geen I/O.

De regels worden in volgorde gecontroleerd; de eerste die past, wint.
"""

from dataclasses import dataclass
from typing import Literal

from needful.calc.cost import Cost, total_uses
from needful.calc.format import euro, km

Need = Literal["concreet", "handig", "impuls", "kapot"]
Kind = Literal["lenen", "huren", "tweedehands"]
Outcome = Literal["laten", "lenen", "huren", "kopen & doorverkopen", "bewust kopen"]

LEND_MAX_KM = 2.0  # verder dan dit gaan we niet lenen
OWN_FROM_USES = 24  # gebruiken we het meer dan dit, dan is het zelf hebben het waard


@dataclass(frozen=True)
class Alternative:
    name: str
    kind: Kind
    distance_km: float
    # alles wat het kost over de gebruiksduur, ook stroom en onderhoud als die erbij horen:
    # dezelfde getallen als in de vergelijking op het scherm
    cost: Cost


@dataclass(frozen=True)
class RuleCheck:
    rule: str
    matched: bool
    why: str


@dataclass(frozen=True)
class Advice:
    outcome: Outcome
    headline: str
    reason: str
    savings: float  # bespaarde euro's t.o.v. kopen, extra kosten inbegrepen
    checks: list[RuleCheck]


def best(
    alternatives: list[Alternative], kind: Kind, uses_per_year: int, years: int
) -> Alternative | None:
    """Goedkoopste alternatief van deze soort over de gebruiksduur; bij gelijke prijs het
    dichtstbijzijnde."""
    options = [alternative for alternative in alternatives if alternative.kind == kind]
    return min(
        options,
        key=lambda alternative: (
            alternative.cost.total(uses_per_year, years),
            alternative.distance_km,
        ),
        default=None,
    )


def decide(
    need: Need,
    *,
    buy: Cost,
    uses_per_year: int,
    years: int,
    alternatives: list[Alternative],
    score: int,
) -> Advice:
    """Kopen en de alternatieven worden vergeleken op wat ze kosten over de hele gebruiksduur:
    bij kopen de aankoopprijs plus de extra kosten. Savings is wat je bespaart tegenover dat."""
    checks: list[RuleCheck] = []
    uses = total_uses(uses_per_year, years)
    rarely = uses <= OWN_FROM_USES
    buy_total = buy.total(uses_per_year, years)

    def total(alternative: Alternative) -> float:
        return alternative.cost.total(uses_per_year, years)

    # 1 - impulsaankoop -> laten
    impulse = need == "impuls"
    checks.append(RuleCheck("impuls", impulse, f"behoefte is {need!r}"))
    if impulse:
        return Advice(
            "laten",
            "Laat het even liggen.",
            "Je wilt het vooral, je hebt het niet echt nodig. "
            "Wacht een maand en kijk of je het dan nog wilt.",
            buy_total,
            checks,
        )

    # 2 gratis lenen dichtbij, en je gebruikt het weinig -> lenen
    lend = best(alternatives, "lenen", uses_per_year, years)
    free_nearby = lend is not None and total(lend) == 0 and lend.distance_km <= LEND_MAX_KM
    checks.append(
        RuleCheck(
            "lenen",
            free_nearby and rarely,
            f"gratis lenen binnen {km(LEND_MAX_KM)}: {free_nearby}, "
            f"{uses} keer <= {OWN_FROM_USES}: {rarely}",
        )
    )
    if free_nearby and rarely:
        return Advice(
            "lenen",
            "Lenen is de slimste keuze.",
            f"Je gebruikt het {uses} keer. "
            f"{lend.name} leent het gratis uit op {km(lend.distance_km)}.",
            buy_total,
            checks,
        )

    # 3 huren is goedkoper dan kopen -> huren
    rent = best(alternatives, "huren", uses_per_year, years)
    rent_total = total(rent) if rent else None
    cheaper_to_rent = rent_total is not None and rent_total < buy_total
    checks.append(
        RuleCheck("huren", cheaper_to_rent, f"huren in totaal {rent_total} vs kopen {buy_total}")
    )
    if cheaper_to_rent:
        return Advice(
            "huren",
            "Huren is de slimste keuze.",
            f"{uses} keer huren bij {rent.name} kost {euro(rent_total)}. "
            f"Zelf kopen kost {euro(buy_total)}.",
            round(buy_total - rent_total, 2),
            checks,
        )

    # 4 tweedehands is goedkoper en je gebruikt het niet vaak -> kopen en doorverkopen
    second = best(alternatives, "tweedehands", uses_per_year, years)
    second_total = total(second) if second else None
    cheaper_second = second_total is not None and second_total < buy_total
    checks.append(
        RuleCheck(
            "tweedehands",
            cheaper_second and rarely,
            f"tweedehands goedkoper: {cheaper_second}, {uses} keer <= {OWN_FROM_USES}: {rarely}",
        )
    )
    if cheaper_second and rarely:
        return Advice(
            "kopen & doorverkopen",
            "Koop tweedehands, verkoop later door.",
            f"Je gebruikt het {uses} keer. Tweedehands kost het {euro(second_total)} "
            "en je kunt het daarna weer verkopen.",
            round(buy_total - second_total, 2),
            checks,
        )

    # 5 niets anders past -> bewust kopen
    checks.append(RuleCheck("bewust kopen", True, "geen andere regel paste"))
    return Advice(
        "bewust kopen",
        "Kopen kan, maar kies bewust.",
        f"Je gebruikt het {uses} keer en de duurzaamheidsscore is {score}/100. "
        "Kies een model dat je kunt laten herstellen.",
        0,
        checks,
    )
