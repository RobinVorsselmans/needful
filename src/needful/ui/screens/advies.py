"""Resultaat: één advies, met de vergelijking en de reden erbij."""

import logging
import math

from nicegui import ui

from needful.alternatives.examples import EXAMPLE_ALTERNATIVES
from needful.calc.advice import best, decide
from needful.calc.cost import Cost, cost_per_use
from needful.calc.format import euro, km
from needful.calc.score import durability_score
from needful.ui.components import KIND_COLOURS, button, logo, screen, sticker
from needful.ui.storage import load_answers

log = logging.getLogger(__name__)


# De grote sticker draagt de kleur van de uitkomst; "laten" is geel: het geld blijft bij jou
OUTCOME_COLOURS = {
    "lenen": "green",
    "huren": "blue",
    "kopen & doorverkopen": "pink",
    "bewust kopen": "orange",
    "laten": "sun",
}
# Welke regel in de vergelijking oplicht bij welke uitkomst
OUTCOME_KINDS = {
    "lenen": "lenen",
    "huren": "huren",
    "kopen & doorverkopen": "tweedehands",
    "bewust kopen": "kopen",
}
DOT_MAX = 44  # px: het bolletje van de duurste mogelijkheid


def dot_size(value: float, most: float) -> float:
    """Oppervlakte op schaal: twee keer zo duur = twee keer zoveel oppervlak."""
    return round(DOT_MAX * math.sqrt(value / most), 1) if most else 0


def option_row(kind: str, label: str, value: float, unit: str, most: float, win: bool) -> None:
    """Eén mogelijkheid: bolletje op schaal, naam, prijs en eenheid. Gratis = lege ring."""
    classes = f"nf-option nf-c-{KIND_COLOURS[kind]}" + (" is-win" if win else "")
    with ui.element("div").classes(classes).mark("option"):
        with ui.element("div").classes("nf-scale").props("aria-hidden=true"):
            dot = ui.element("div").classes("nf-scale-dot")
            if value > 0:
                # De maat hangt af van de data, dus die blijft inline
                dot.style(f"--s: {dot_size(value, most)}px")
            else:
                dot.classes("is-zero")
        ui.label(label)
        ui.label(euro(value)).classes("nf-price")
        ui.label(unit).classes("nf-unit")


def feedback(useful: bool) -> None:
    log.info("feedback op advies: nuttig=%s", useful)
    ui.notify("Bedankt!")


@ui.page("/advies")
def advies() -> None:
    a = load_answers()
    log.debug("antwoorden: %s", a)
    score = durability_score(a.lifespan, a.repairable, a.recyclable, a.review)
    advice = decide(
        a.need,
        buy=Cost(once=a.price),
        uses_per_year=a.uses_per_year,
        years=a.years,
        alternatives=EXAMPLE_ALTERNATIVES,
        score=score,
    )
    period = (a.uses_per_year, a.years)
    # calc/ logt zelf niet; het geeft zijn redenering terug en wij loggen die hier
    for check in advice.checks:
        log.debug("regel %s: %s (%s)", check.rule, check.matched, check.why)
    log.info("advies: %s · %s", advice.outcome, advice.reason)

    # (soort, naam, bedrag, eenheid): wat elke mogelijkheid kost
    options = [("kopen", "Kopen", cost_per_use(a.price, a.uses_per_year, a.years), "/keer")]
    # "if x := ...": maak x aan en ga verder als het iets is (geen None)
    if rent := best(EXAMPLE_ALTERNATIVES, "huren", *period):
        options.append(("huren", "Huren", rent.cost.per_use, "/dag"))
    if second := best(EXAMPLE_ALTERNATIVES, "tweedehands", *period):
        per_use = cost_per_use(second.cost.total(*period), *period)
        options.append(("tweedehands", "Tweedehands", per_use, "/keer"))
    if lend := best(EXAMPLE_ALTERNATIVES, "lenen", *period):
        name = f"Lenen · {lend.name}, {km(lend.distance_km)}"
        options.append(("lenen", name, lend.cost.total(*period), ""))
    most = max(value for _, _, value, _ in options)
    advised = OUTCOME_KINDS.get(advice.outcome)

    with screen("advies"):
        with ui.row().classes("w-full justify-between items-center"):
            logo()
            ui.label("Jouw advies").classes("nf-label")
        ui.html(advice.headline, tag="h1").classes("nf-h1")

        with ui.element("div").classes("nf-saving"):
            if advice.savings > 0:
                colour = OUTCOME_COLOURS[advice.outcome]
                sticker(euro(advice.savings), colour, "bespaard").classes("nf-sticker-big").mark(
                    "sticker", "outcome"
                )
            sticker(f"{score}/100", "sun", "duurzaam").classes("nf-sticker-side")

        ui.label(advice.reason).classes("nf-reason")
        ui.label(
            f"{a.product} · {euro(a.price)} · {a.uses_per_year}×/jaar · {a.years} jaar"
        ).classes("nf-meta nf-num")

        with (
            ui.element("div").classes("nf-compare").props('aria-label="Wat elke mogelijkheid kost"')
        ):
            for kind, label, value, unit in options:
                option_row(kind, label, value, unit, most, win=kind == advised)

        button("Toon uitleenpunten op kaart", lambda: ui.navigate.to("/vraag/3")).classes("w-full")
        button("Nieuwe vraag", lambda: ui.navigate.to("/"), "nf-btn-ghost").classes("w-full")

        ui.space()
        with ui.element("div").classes("nf-feedback"):
            ui.label("Was dit advies nuttig?")
            with ui.row().classes("gap-2").props('role=group aria-label="Was dit advies nuttig?"'):
                for useful, icon, label in (
                    (True, "thumb_up_off_alt", "Ja, nuttig"),
                    (False, "thumb_down_off_alt", "Nee, niet nuttig"),
                ):
                    ui.button(
                        icon=icon, on_click=lambda useful=useful: feedback(useful), color=None
                    ).props(f'round unelevated aria-label="{label}"').classes("nf-thumb")
