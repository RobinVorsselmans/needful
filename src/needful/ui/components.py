"""Bouwstenen die op meerdere schermen terugkomen."""

import logging
from collections.abc import Callable

from nicegui import ui

from needful.ui.theme import GROUND, apply_theme

log = logging.getLogger(__name__)

QUESTIONS = 4
STICKER_COLOURS = ("orange", "green", "blue", "pink", "sun")
# Wat je met een product kan doen, en de stickerkleur die daarbij hoort
KIND_COLOURS = {"kopen": "orange", "lenen": "green", "huren": "blue", "tweedehands": "pink"}


def screen(name: str, background: str = GROUND) -> ui.column:
    """Thema toepassen, het bezoek loggen en de smalle kolom maken voor het scherm."""
    log.info("scherm geopend: %s", name)
    apply_theme(background)
    return ui.column().classes("nf-frame")


def logo(dot: str | None = None) -> None:
    """Enkel de naam: 'needful' ligt vast, het puntje niet.
    dot wordt genegeerd; weg zodra start en advies omgezet zijn."""
    ui.label("needful").classes("nf-brand")


def header(step: int, product: str | None = None) -> None:
    """Naam en stapbolletjes; daaronder het product als chip en de stap als sticker.
    'VRAAG n/4' blijft als tekst voor schermlezers (en tests), maar is onzichtbaar."""
    with ui.element("div").classes("nf-head"):
        with ui.row().classes("w-full justify-between items-center"):
            logo()
            with ui.row().classes("nf-steps"):
                for i in range(1, QUESTIONS + 1):
                    state = "done" if i < step else "now" if i == step else "todo"
                    ui.element("div").classes(f"nf-step is-{state}").mark(f"step-{state}")
        ui.label(f"VRAAG {step}/{QUESTIONS}").classes("nf-sr")
        if product is not None:
            ui.label(product).classes("nf-chip nf-context").mark("product-chip")
            sticker(f"{step}/{QUESTIONS}").classes("nf-sticker-step").props("aria-hidden=true")


def answer(text: str, colour: str, chosen: bool, on_click: Callable[[], None]) -> ui.button:
    """Antwoordkaart met een gekleurd bolletje; gevuld en met vinkje als het gekozen is."""
    card = (
        ui.button(text, on_click=on_click, color=None)
        .props(f"unelevated no-caps aria-pressed={'true' if chosen else 'false'}")
        .classes(f"nf-answer nf-c-{colour}" + (" is-chosen" if chosen else ""))
        .mark("answer")
    )
    with card:
        ui.element("span").classes("nf-dot").props("aria-hidden=true")
    return card


def sticker(
    text: str, colour: str = "sun", note: str | None = None, size: int | None = None
) -> ui.label:
    """Ronde prijssticker met handgeschreven cijfers. colour: een rol uit STICKER_COLOURS.
    note: kleine tekst onder het getal. size: diameter in px; zonder size beslist de CSS."""
    if colour not in STICKER_COLOURS:
        raise ValueError(f"onbekende stickerkleur: {colour}")
    label = ui.label(text).classes(f"nf-sticker nf-land nf-c-{colour}").mark("sticker")
    if size is not None:
        label.style(f"--d: {size}px")
    if note:
        with label:
            ui.label(note).classes("nf-sticker-note")
    return label


def button(text: str, on_click: Callable[[], None], style: str = "nf-dark") -> ui.button:
    """Knop in de huisstijl. style: nf-dark, nf-yellow of nf-choice."""
    return (
        ui.button(text, on_click=on_click, color=None)
        .props("unelevated no-caps")
        .classes(f"nf-btn {style}")
    )


def nav(back: str, next_to: str, next_label: str = "Volgende →", style: str = "nf-dark") -> None:
    """Onderste rij: '← Terug' links, volgende-knop rechts. Duwt zichzelf naar onder."""
    ui.space()
    with ui.row().classes("w-full justify-between items-center"):
        ui.link("← Terug", back).classes("nf-back")
        button(next_label, lambda: ui.navigate.to(next_to), style).classes("nf-btn-sm")
