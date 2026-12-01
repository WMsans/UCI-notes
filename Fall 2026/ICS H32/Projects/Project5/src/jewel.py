from art import jewel_image_path
from sprite import Sprite


class Jewel(Sprite):
    def __init__(self, name: str = 'Jewel'):
        super().__init__(name, layer=1)     # over the board's background dots
        self.color: str | None = None
        self.flashed = False

    def show(self, color: str, flashed: bool, outlined: bool = False) -> None:
        if (color, flashed, outlined) == (self.color, self.flashed, self.outlined) and self.image_path is not None:
            return

        self.color = color
        self.flashed = flashed
        self.set_image(jewel_image_path(color, flashed), outlined=outlined)
