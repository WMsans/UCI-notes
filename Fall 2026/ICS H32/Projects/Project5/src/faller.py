from __future__ import annotations

from art import ART_SIZE
from board import Board
from columns import FALLER, LANDED
from game_object import GameObject
from jewel import Jewel
from tween import is_sliding, slide_to, stop


FLASH_PERIOD = 0.1      # seconds lit, then dark, while the faller sits landed


def faller_cells(game) -> dict[tuple[int, int], tuple[str, str]]:
    """{(row, col): (color, state)} for each faller cell in the field"""
    cells = {}

    for col in range(game.cols):
        for row in range(game.rows):
            color, state = game.cell(row, col)

            if state in (FALLER, LANDED):
                cells[row, col] = color, state

    return cells


class Faller(GameObject):
    """The three falling jewels, one child sprite each, with the transform on the middle one."""

    def __init__(self, game, board: Board):
        super().__init__('Faller')
        self.game = game
        self.board = board
        self.jewels = [self.add_child(Jewel(f'Jewel {index}')) for index in range(3)]
        self._landed_for = 0.0
        self._slot: tuple[int, int] | None = None
        self._enter = True

        for index, jewel in enumerate(self.jewels):
            jewel.set_active(False)
            jewel.transform.position = self._jewel_slot(index)

    def enter(self) -> None:
        """Drop the next faller in from above the field instead of planting it."""
        self._enter = True
        self._slot = None       # a fresh faller owns no slot yet, so it always slides in

        for index, jewel in enumerate(self.jewels):
            stop(jewel.transform)
            jewel.transform.position = self._jewel_slot(index)

    def rotate(self) -> None:
        self.jewels = [self.jewels[1], self.jewels[2], self.jewels[0]]

        for index, jewel in enumerate(self.jewels):
            slide_to(jewel.transform, self._jewel_slot(index))

    def _jewel_slot(self, index: int) -> tuple[float, float]:
        return 0.0, (1 - index) * ART_SIZE

    def update(self, seconds: float) -> None:
        cells = faller_cells(self.game)

        if not cells:
            self._landed_for = 0.0

            for jewel in self.jewels:
                jewel.set_active(False)
            return

        landed = any(state == LANDED for _, state in cells.values())
        self._landed_for = self._landed_for + seconds if landed else 0.0
        lit = int(self._landed_for / FLASH_PERIOD) % 2 == 0

        bottom_row = max(row for row, _ in cells)
        col = next(iter(cells))[1]
        shown = set()

        for (row, _), (color, state) in cells.items():
            index = bottom_row - row
            jewel = self.jewels[index]
            shown.add(index)
            jewel.show(color, state == LANDED and lit, outlined=True)

        for index, jewel in enumerate(self.jewels):
            jewel.set_active(index in shown)

        self.transform.scale = self.board.transform.scale

        slot = bottom_row - 1, col
        target = self.board.cell_center(*slot)

        if self._enter:
            self._enter = False
            self.transform.position = (target[0],
                                       target[1] - ART_SIZE * 3 * self.transform.scale[1])

        if slot != self._slot:
            self._slot = slot
            slide_to(self.transform, target)
        elif not is_sliding(self.transform):
            self.transform.position = target    # stay glued to the slot, e.g. after a resize
