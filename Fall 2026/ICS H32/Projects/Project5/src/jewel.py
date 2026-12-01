from __future__ import annotations

from art import jewel_pixels
from sprite import Sprite


class Jewel(Sprite):
    """One jewel as a part in falling parts."""

    def __init__(self, name: str = 'Jewel'):
        super().__init__(name, layer=1)     # over the board's dots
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
