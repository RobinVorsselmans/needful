from nicegui import ui

from needful.ui.components import answer, header, nav, screen
from needful.ui.storage import load_answers, save_answer

# key = de waarde die calc/advice.py verwacht, waarde = tekst en stickerkleur van het antwoord
CHOICES = {
    "concreet": ("Ja, voor iets concreets", "green"),
    "handig": ("Het zou handig zijn", "sun"),
    "impuls": ("Eerlijk? Ik wil het gewoon", "pink"),
    "kapot": ("Iets ging kapot", "blue"),
}


@ui.page("/vraag/1")
def q1() -> None:
    answers = load_answers()
    with screen("vraag 1"):
        header(1, answers.product)
        ui.html("Heb je dit écht nodig?", tag="h1").classes("nf-h1 nf-h1-narrow")

        def choose(need: str) -> None:
            save_answer("need", need)
            ui.navigate.to("/vraag/2")

        with (
            ui.column()
            .classes("w-full gap-3")
            .props('role=group aria-label="Heb je dit écht nodig?"')
        ):
            for need, (label, colour) in CHOICES.items():
                # need=need: elk antwoord onthoudt zijn eigen waarde (anders krijgen ze allemaal de laatste)
                answer(label, colour, need == answers.need, lambda need=need: choose(need))
        ui.label(
            "„Voor het terras, één keer in de lente.” → handig, niet nodig. "
            "Geen oordeel, we rekenen gewoon verder."
        ).classes("nf-tip w-full")
        nav(back="/", next_to="/vraag/2")
