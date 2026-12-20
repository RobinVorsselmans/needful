"""Startscherm in de Kringwinkelstip-stijl.

Regels uit het prototype (.design/prototype/start.html):
- het pitchvoorbeeld staat als een blad prijsstickers, elk in de kleur van zijn rol
- de beloftes zeggen eerlijk dat spreken later komt
- het scherm is licht: geen donkere achtergrond meer
"""

import pytest
from nicegui import ui
from nicegui.testing import User


@pytest.mark.parametrize(
    ("price", "colour"),
    [("€12,42", "orange"), ("€0", "green"), ("€25", "blue"), ("€60", "pink")],
)
async def test_pitch_example_is_a_sheet_of_stickers(user: User, price: str, colour: str) -> None:
    await user.open("/")
    (label,) = user.find(content=price, marker="sticker").elements
    assert f"nf-c-{colour}" in label.classes


async def test_promises_say_speaking_comes_later(user: User) -> None:
    await user.open("/")
    await user.should_see("tik · spreken komt later")
    await user.should_not_see("tik óf spreek")


async def test_start_screen_is_light(user: User) -> None:
    await user.open("/")
    frames = [c for c in user.find(kind=ui.column).elements if "nf-frame" in c.classes]
    assert frames, "geen schermkolom gevonden"
    assert all("nf-on-dark" not in frame.classes for frame in frames)
