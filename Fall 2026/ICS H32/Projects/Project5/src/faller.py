from __future__ import annotations

from art import ART_SIZE
from board import Board
from columns import FALLER, LANDED
from game_object import GameObject
from jewel import Jewel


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

        for jewel in self.jewels:
            jewel.set_active(False)

    def update(self, seconds: float) -> None:
        cells = faller_cells(self.game)

        if not cells:
            for jewel in self.jewels:
                jewel.set_active(False)
            return

        bottom_row = max(row for row, _ in cells)
        col = next(iter(cells))[1]
        shown = set()

        for (row, _), (color, state) in cells.items():
            index = bottom_row - row
            jewel = self.jewels[index]
            shown.add(index)
            jewel.show(color, state == LANDED, outlined=True)
            jewel.transform.position = (0.0, (row - bottom_row + 1) * ART_SIZE)

        for index, jewel in enumerate(self.jewels):
            jewel.set_active(index in shown)

        self.transform.position = self.board.cell_center(bottom_row - 1, col)
        self.transform.scale = self.board.transform.scale
