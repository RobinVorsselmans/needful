"""Bouwstenen die op meerdere schermen terugkomen."""

import logging
from collections.abc import Callable

from nicegui import ui

from needful.ui.theme import GROUND, apply_theme

log = logging.getLogger(__name__)

QUESTIONS = 4
STICKER_COLOURS = ("orange", "green", "blue", "pink", "sun")


def screen(name: str, background: str = GROUND) -> ui.column:
    """Thema toepassen, het bezoek loggen en de smalle kolom maken voor het scherm."""
    log.info("scherm geopend: %s", name)
    apply_theme(background)
    return ui.column().classes("nf-frame")


def logo(dot: str | None = None) -> None:
    """Enkel de naam: 'needful' ligt vast, het puntje niet.
    dot wordt genegeerd; weg zodra start en advies omgezet zijn."""
    ui.label("needful").classes("nf-brand")


def header(step: int) -> None:
    """Naam en stapbolletjes; 'VRAAG n/4' blijft als tekst (schermlezers en tests)."""
    with ui.row().classes("w-full justify-between items-center"):
        logo()
        with ui.row().classes("nf-steps"):
            for i in range(1, QUESTIONS + 1):
                state = "done" if i < step else "now" if i == step else "todo"
                ui.element("div").classes(f"nf-step is-{state}").mark(f"step-{state}")
    ui.label(f"VRAAG {step}/{QUESTIONS}").classes("nf-label")


def sticker(text: str, colour: str = "sun", size: int = 76) -> ui.label:
    """Ronde prijssticker met handgeschreven cijfers. colour: een rol uit STICKER_COLOURS."""
    if colour not in STICKER_COLOURS:
        raise ValueError(f"onbekende stickerkleur: {colour}")
    return ui.label(text).classes(f"nf-sticker nf-land nf-c-{colour}").style(f"--d: {size}px")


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
