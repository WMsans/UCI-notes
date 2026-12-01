from collections.abc import Sequence

from art import ART_SIZE
from game_object import GameObject
from jewel import Jewel


class NextFaller(GameObject):
    """The three upcoming jewels, stacked top-to-bottom in the HUD panel."""

    def __init__(self):
        super().__init__('NextFaller')
        self.jewels = [self.add_child(Jewel(f'Next Jewel {index}')) for index in range(3)]

        for index, jewel in enumerate(self.jewels):
            jewel.set_active(False)
            jewel.transform.position = (0.0, (index - 1) * ART_SIZE)

    def show(self, colors: Sequence[str]) -> None:
        """Display the three upcoming jewel colors from top (index 0) to bottom (index 2)."""
        for jewel, color in zip(self.jewels, colors):
            jewel.show(color, flashed=False, outlined=True)
            jewel.set_active(True)
