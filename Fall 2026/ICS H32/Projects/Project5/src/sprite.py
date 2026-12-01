from pathlib import Path

from art import ART_SIZE, Art
from game_object import GameObject


class Sprite(GameObject):
    """A game object drawn from either a grid of pixels or an image file."""

    def __init__(self, name: str = 'Sprite', art: Art | None = None, layer: int = 0):
        super().__init__(name, layer)
        self._art: Art = art if art is not None else []
        self._image_path: Path | None = None
        self._outlined = False
        self.revision = 0

    def pixels(self) -> Art:
        """The image: rows of RGB colours, with None for a transparent pixel."""
        return self._art

    @property
    def image_path(self) -> Path | None:
        return self._image_path

    @property
    def outlined(self) -> bool:
        return self._outlined

    def set_art(self, art: Art) -> None:
        self._art = art
        self._image_path = None
        self._outlined = False
        self.revision += 1

    def set_image(self, path: Path, outlined: bool = False) -> None:
        self._art = []
        self._image_path = path
        self._outlined = outlined
        self.revision += 1

    @property
    def art_size(self) -> tuple[int, int]:
        if self._image_path is not None:
            return ART_SIZE, ART_SIZE

        if not self._art:
            return 0, 0

        return len(self._art[0]), len(self._art)
