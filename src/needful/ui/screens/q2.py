"""Vraag 2: hoe vaak ga je het gebruiken"""

import logging

from nicegui import ui

from needful.calc.cost import cost_per_use
from needful.calc.format import euro
from needful.ui.components import header, nav, screen, sticker
from needful.ui.storage import load_answers, save_answer

log = logging.getLogger(__name__)


@ui.page("/vraag/2")
def q2() -> None:
    answers = load_answers()
    with screen("vraag 2"):
        header(2, answers.product)
        ui.html("Hoe vaak ga je het gebruiken?", tag="h1").classes("nf-h1")

        with ui.element("div").classes("nf-voice"):
            ui.button(icon="mic", color=None).props(
                'round unelevated disable aria-label="Spraak komt later"'
            ).classes("nf-mic")
            ui.label("spraak komt later - typ hieronder").classes("nf-hint")

        with ui.element("div").classes("nf-fields"):
            uses = ui.number("Gebruik per jaar", value=answers.uses_per_year, min=1, precision=0)
            years = ui.number("Aantal jaar", value=answers.years, min=1, precision=0)
            price = ui.number("Nieuwprijs (€)", value=answers.price, min=0.01, precision=2)
            for field in (uses, years, price):
                field.props("borderless stack-label").classes("nf-field nf-num")

        # De som uitgeschreven; de uitkomst landt als prijssticker. De zin voor schermlezers
        # staat apart en wordt voorgelezen als hij verandert.
        with ui.element("div").classes("nf-sum"):
            calc = ui.label().classes("nf-calc nf-num")
            ui.label("=").classes("nf-equals").props("aria-hidden=true")
            per_use = sticker("", "orange", "per gebruik").classes("nf-sticker-price")
            per_use.props("aria-hidden=true")
        spoken = ui.label().classes("nf-sr").props("aria-live=polite")

        def update() -> None:
            # veld kan leeg zijn als je typt
            if None in (uses.value, years.value, price.value):
                show("–", "–")
                return
            sum_text = f"{euro(price.value)} ÷ ({int(uses.value)} × {int(years.value)})"
            try:
                value = cost_per_use(price.value, int(uses.value), int(years.value))
            except ValueError as error:
                log.warning("ongeldige invoer op vraag 2: %s", error)
                show(sum_text, "–")
                return
            show(sum_text, euro(value))

        def show(sum_text: str, amount: str) -> None:
            calc.text = sum_text
            per_use.text = amount
            spoken.text = f"= {amount} per gebruik"

        def save(field: str, value: float | None, cast: type) -> None:
            if value is not None:
                save_answer(field, cast(value))
            update()

        uses.on_value_change(lambda e: save("uses_per_year", e.value, int))
        years.on_value_change(lambda e: save("years", e.value, int))
        price.on_value_change(lambda e: save("price", e.value, float))
        update()

        nav(back="/vraag/1", next_to="/vraag/3", next_label="Klopt →")
