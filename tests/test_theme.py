"""Huisstijl Kringwinkelstip (PR 1 van de restyle).

Regels uit de spec:
- de kleuren zijn die van het prototype (.design/prototype/needful.css)
- de oude namen bestaan nog tot hun scherm-PR, zodat geen scherm breekt
- de lettertypes zitten in het project en worden geserveerd (offline/PWA)
- de kop van een vraag toont bolletjes: gedaan, nu, nog te doen
"""

from pathlib import Path

import pytest
from nicegui import ui
from nicegui.testing import User

from needful.ui import theme
from needful.ui.components import sticker

FONTS = Path(theme.__file__).parent / "static" / "fonts"
FONT_FILES = ["Gabarito-Variable.woff2", "ShantellSans-Bold.woff2", "OFL.txt"]


@pytest.mark.parametrize(
    ("name", "value"),
    [
        ("GROUND", "#F6F7F9"),
        ("CARD", "#FFFFFF"),
        ("INK", "#1D2433"),
        ("SOFT", "#5B6475"),
        ("LINE", "#DFE3EA"),
        ("RING", "#7F899B"),
        ("ORANGE", "#FF8A3D"),
        ("GREEN", "#34B27B"),
        ("BLUE", "#4A9BFF"),
        ("PINK", "#FF6FA5"),
        ("SUN", "#FFC83D"),
    ],
)
def test_colours_are_the_prototype_tokens(name: str, value: str) -> None:
    assert getattr(theme, name) == value


@pytest.mark.parametrize(
    ("old", "new"), [("PAPER", "GROUND"), ("YELLOW", "SUN"), ("MUTED", "SOFT")]
)
def test_old_names_still_point_to_the_new_colours(old: str, new: str) -> None:
    """Schermen die nog niet omgezet zijn, blijven werken."""
    assert getattr(theme, old) == getattr(theme, new)


@pytest.mark.parametrize("file", FONT_FILES)
def test_font_files_live_in_the_project(file: str) -> None:
    assert (FONTS / file).is_file()


async def test_fonts_are_served_without_google(user: User) -> None:
    await user.open("/")
    for file in FONT_FILES[:2]:
        response = await user.http_client.get(f"/static/fonts/{file}")
        assert response.status_code == 200
    assert "fonts.googleapis.com" not in theme.CSS


async def test_question_header_shows_done_now_and_todo_dots(user: User) -> None:
    """Op vraag 2 van 4: één gedaan, één nu, twee nog te doen."""
    await user.open("/vraag/2")
    assert len(user.find(marker="step-done").elements) == 1
    assert len(user.find(marker="step-now").elements) == 1
    assert len(user.find(marker="step-todo").elements) == 2


async def test_sticker_wears_the_colour_of_its_role(user: User) -> None:
    """Oranje = kopen: de sticker krijgt de kleurrol, en landt met een animatie."""

    @ui.page("/test-sticker")
    def page() -> None:
        sticker("€12", "orange")

    await user.open("/test-sticker")
    (label,) = user.find(content="€12").elements
    assert {"nf-sticker", "nf-c-orange", "nf-land"} <= set(label.classes)


def test_sticker_refuses_a_colour_without_a_role() -> None:
    """Een tikfout mag geen stille gele sticker geven."""
    with pytest.raises(ValueError, match="organe"):
        sticker("€12", "organe")
