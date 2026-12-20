"""Vraag 3: kan het anders in jouw buurt? Kaart en lijst zijn voorlopig voorbeelden."""

from nicegui import ui

from needful.alternatives.examples import EXAMPLE_ALTERNATIVES
from needful.calc.advice import Alternative
from needful.calc.format import euro, km
from needful.ui.components import KIND_COLOURS, header, nav, screen
from needful.ui.storage import load_answers, save_answer

# Waar de genummerde stickers op de voorbeeldkaart staan: (links %, boven %, kanteling)
SPOTS = [(24, 30, -6), (67, 66, 5), (31, 80, 8), (85, 27, -4)]


def price_text(alt: Alternative) -> str:
    """€0, €60 of €25/dag: huren is per dag, de rest eenmalig."""
    if alt.kind == "huren":
        return f"{euro(alt.cost.per_use)}/dag"
    return euro(alt.cost.once)


def pin(number: int, alt: Alternative) -> ui.label:
    """Genummerde sticker in de kleur van wat je er kan doen."""
    return (
        ui.label(str(number))
        .classes(f"nf-pin nf-c-{KIND_COLOURS[alt.kind]}")
        .props("aria-hidden=true")
    )


def map_placeholder() -> None:
    """Voorbeeldkaart met genummerde stickers. De echte OpenStreetMap-kaart komt in sprint 3."""
    with (
        ui.element("div")
        .classes("nf-map nf-map-example")
        .props('role=img aria-label="Voorbeeldkaart met vier plaatsen rond jouw postcode"')
    ):
        ui.element("div").classes("nf-you")
        for number, (alt, (left, top, tilt)) in enumerate(
            zip(EXAMPLE_ALTERNATIVES, SPOTS), start=1
        ):
            # De positie hangt af van de data, dus die blijft inline
            pin(number, alt).mark("map-pin").style(f"left: {left}%; top: {top}%; --r: {tilt}deg")
        ui.label("kaart en lijst · voorbeeld").classes("nf-map-note")


@ui.page("/vraag/3")
def q3() -> None:
    answers = load_answers()
    with screen("vraag 3"):
        header(3, answers.product)
        ui.html("Kan het anders in jouw buurt?", tag="h1").classes("nf-h1")

        postcode = (
            ui.input("Postcode", value=answers.postcode)
            .props("borderless stack-label autocomplete=postal-code")
            .classes("nf-field w-full")
        )
        # "blur" = je verlaat het veld: één logregel per wijziging, niet per letter
        postcode.on("blur", lambda: save_answer("postcode", postcode.value))

        map_placeholder()

        with ui.element("div").classes("nf-rows"):
            for number, alt in enumerate(EXAMPLE_ALTERNATIVES, start=1):
                colour = KIND_COLOURS[alt.kind]
                with ui.element("div").classes(f"nf-place nf-c-{colour}").mark("place"):
                    pin(number, alt)
                    with ui.column().classes("gap-0"):
                        ui.label(alt.name).classes("nf-place-name")
                        ui.label(f"{alt.kind} · {km(alt.distance_km)}").classes("nf-place-kind")
                    ui.label(price_text(alt)).classes("nf-price")

        nav(back="/vraag/2", next_to="/vraag/4")
