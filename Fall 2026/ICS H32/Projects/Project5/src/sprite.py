from __future__ import annotations

from art import Art
from game_object import GameObject


class Sprite(GameObject):
    """A game object drawn from a grid of pixels"""

    def __init__(self, name: str = 'Sprite', art: Art | None = None, layer: int = 0):
        super().__init__(name, layer)
        self._art: Art = art if art is not None else []
        self.revision = 0

    def pixels(self) -> Art:
        """The image: rows of RGB colours, with None for a transparent pixel."""
        return self._art

    def set_art(self, art: Art) -> None:
        self._art = art
        self.revision += 1

    @property
    def art_size(self) -> tuple[int, int]:
        if not self._art:
            return 0, 0

        return len(self._art[0]), len(self._art)
