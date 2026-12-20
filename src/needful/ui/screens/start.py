"""Startscherm: product invullen en starten."""

from nicegui import ui

from needful.ui.components import button, logo, screen, sticker
from needful.ui.storage import start_new

# Het pitchvoorbeeld als blad stickers: wat de app je straks vertelt
SHEET = [
    ("€12,42", "orange", "per keer", "nf-sheet-buy nf-hand-l"),
    ("€0", "green", "lenen", "nf-sheet-lend nf-hand-m"),
    ("€25", "blue", "huren", "nf-sheet-rent nf-hand-m"),
    ("€60", "pink", "tweedehands", "nf-sheet-used nf-hand-m"),
]
PROMISES = ["gratis", "geen login", "tik · spreken komt later"]


@ui.page("/")
def start() -> None:
    with screen("start"):
        with ui.row().classes("w-full justify-between items-center"):
            logo()
            ui.label("PWA - NL").classes("nf-label")

        with ui.element("div").classes("nf-sheet").props("aria-hidden=true"):
            for price, colour, note, place in SHEET:
                sticker(price, colour, note).classes(place)
            sticker("echt nodig?").classes("nf-sheet-need")

        ui.html("Koop minder. Kies beter.", tag="h1").classes("nf-h1 nf-display")
        ui.label(
            "Vier eerlijke vragen, ± 3 minuten. Je ziet wat je aankoop écht kost per gebruik "
            "en of lenen of huren slimmer is."
        ).classes("nf-lead")

        product = (
            ui.input("Wat wil je kopen", value="hogedrukreiniger")
            .props("borderless stack-label")
            .classes("nf-field w-full")
        )

        def go() -> None:
            start_new(product.value.strip() or "iets")
            ui.navigate.to("/vraag/1")

        button("Start →", go).classes("w-full")
        ui.space()

        with ui.row().classes("nf-promises"):
            for promise in PROMISES:
                ui.label(promise).classes("nf-promise")
