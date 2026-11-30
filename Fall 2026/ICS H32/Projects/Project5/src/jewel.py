from __future__ import annotations

from art import jewel_pixels
from sprite import Sprite


class Jewel(Sprite):
    """One jewel, drawn in a colour and optionally lit up as a visual cue."""

    def __init__(self, name: str = 'Jewel'):
        super().__init__(name)
        self.color: str | None = None
        self.flashed = False
        self.outlined = False

    def show(self, color: str, flashed: bool, outlined: bool = False) -> None:
        if (color, flashed, outlined) == (self.color, self.flashed, self.outlined) and self.pixels():
            return

        self.color = color
        self.flashed = flashed
        self.outlined = outlined
        self.set_art(jewel_pixels(color, flashed, outlined))
