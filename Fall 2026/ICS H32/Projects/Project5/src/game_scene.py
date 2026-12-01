from __future__ import annotations

import random

from art import ART_SIZE
from board import Board
from columns import COLORS, EMPTY, FROZEN, MATCHED, ColumnsError, ColumnsGame
from faller import Faller, faller_cells
from hud import Hud
from hud_renderer import HudRenderer
from scene import Scene
from sprite_renderer import SpriteRenderer
from tween import Tween, scale_burst


ROWS = 13
COLUMNS = 6

JEWEL_LETTERS = sorted(COLORS)

PANEL_WIDTH = (150, 220)    # narrowest and widest the HUD panel gets
FOOTER_HEIGHT = 56          # room under the board for the key hints
PADDING = 14


class GameScene(Scene):
    """Columns, played one grid cell at a time."""

    def __init__(self):
        super().__init__('Columns')
        self.game = ColumnsGame(ROWS, COLUMNS)
        self.board = Board(self.game)
        self.faller = Faller(self.game, self.board)
        self.hud = Hud()
        self.score = 0
        self.random = random.Random()
        self.tween = Tween(scale_burst(self.set_pop))

    def build(self) -> None:
        self.spawn(self.board)
        self.spawn(self.faller)
        self.spawn(self.hud)

        for jewel in self.faller.jewels:
            self.add_renderer(SpriteRenderer(jewel))

        self.add_renderer(HudRenderer(self.hud))

        for cells in self.board.cells:
            for cell in cells:
                self.add_renderer(SpriteRenderer(cell))

        self.create_faller()

    def create_faller(self) -> None:
        if self.game.game_over:
            return

        try:
            self.game.create_faller(self._random_column(), self._random_colors())
        except ColumnsError:
            return

        self.board.refresh()

    def update(self, seconds: float) -> None:
        self.tween.update(seconds)
        super().update(seconds)

    def set_pop(self, pop: float) -> None:
        """Scale every cell and jewel about its own centre."""
        for cells in self.board.cells:
            for cell in cells:
                cell.transform.scale = (pop, pop)

        for jewel in self.faller.jewels:
            jewel.transform.scale = (pop, pop)

    def tick(self) -> None:
        if self.game.game_over:
            return

        jewels_before = self._jewel_count()
        self.game.time_passes()
        removed = jewels_before - self._jewel_count()

        if removed > 0:
            self.score += removed
            self.hud.set_text('score', f'SCORE {self.score}')

        if not faller_cells(self.game):
            self.create_faller()

        self.board.refresh()
        self.hud.set_visible('status', self.game.game_over)

    def move(self, offset: int) -> None:
        if self.game.game_over:
            return

        try:
            if offset < 0:
                self.game.move_left()
            else:
                self.game.move_right()
        except ColumnsError:
            pass

    def rotate(self) -> None:
        if self.game.game_over:
            return

        try:
            self.game.rotate()
        except ColumnsError:
            pass

    def resize(self, width: int, height: int) -> None:
        panel_width = max(PANEL_WIDTH[0], min(PANEL_WIDTH[1], round(width * 0.26)))
        field_width = max(width - panel_width, 1)
        field_height = max(height - FOOTER_HEIGHT, 1)

        scale = min((field_width - 2 * PADDING) / (self.game.cols * ART_SIZE),
                    (field_height - 2 * PADDING) / (self.game.rows * ART_SIZE))
        scale = max(scale, 0.5)

        self.board.transform.position = (field_width / 2, field_height / 2)
        self.board.transform.scale = (scale, scale)
        self.faller.transform.scale = (scale, scale)

        self.hud.layout(width, height, field_width)

    def _random_column(self) -> int:
        open_columns = [col for col in range(self.game.cols)
                        if not self._column_full(col)]

        return self.random.choice(open_columns or list(range(self.game.cols)))

    def _column_full(self, col: int) -> bool:
        return all(self.game.cell(row, col)[1] != EMPTY
                   for row in range(self.game.rows))

    def _random_colors(self) -> list[str]:
        return [self.random.choice(JEWEL_LETTERS) for _ in range(3)]

    def _jewel_count(self) -> int:
        return sum(1 for row in range(self.game.rows)
                   for col in range(self.game.cols)
                   if self.game.cell(row, col)[1] in (FROZEN, MATCHED))
