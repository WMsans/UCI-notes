from __future__ import annotations

from art import ART_SIZE, Art, empty_cell_pixels, jewel_pixels
from columns import EMPTY, FALLER, LANDED, MATCHED
from sprite import Sprite


class Board(Sprite):
    """Everything frozen on the field."""

    def __init__(self, game):
        super().__init__('Board')
        self.game = game
        self._image: Art | None = None

    def pixels(self) -> Art:
        if self._image is None:
            self._image = self._draw()

        return self._image

    def refresh(self) -> None:
        self._image = None
        self.revision += 1

    def _draw(self) -> Art:
        empty = empty_cell_pixels()
        rows: list[list] = [[] for _ in range(self.game.rows * ART_SIZE)]

        for row in range(self.game.rows):
            cells = []

            for col in range(self.game.cols):
                color, state = self.game.cell(row, col)

                if state in (EMPTY, FALLER, LANDED):
                    cells.append(empty)
                else:
                    cells.append(jewel_pixels(color, state == MATCHED))

            for line in range(ART_SIZE):
                pixels = rows[row * ART_SIZE + line]

                for cell in cells:
                    pixels.extend(cell[line])

        return rows

    def cell_center(self, row: int, col: int) -> tuple[float, float]:
        """The screen position of the middle of one cell."""
        scale = self.transform.scale[0]
        center_x, center_y = self.transform.position
        left = center_x - self.game.cols * ART_SIZE * scale / 2
        top = center_y - self.game.rows * ART_SIZE * scale / 2

        return (left + (col + 0.5) * ART_SIZE * scale,
                top + (row + 0.5) * ART_SIZE * scale)
