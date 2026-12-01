import random

from art import ART_SIZE
from board import Board
from columns import COLORS, EMPTY, FROZEN, MATCHED, ColumnsError, ColumnsGame
from faller import Faller, faller_cells
from hud import Hud
from hud_renderer import HudRenderer
from next_faller import NextFaller
from render_pipeline import RenderPipeline
from scene import Scene
from score import Score
from sprite_renderer import SpriteRenderer
from tween import scale_burst


ROWS = 13
COLUMNS = 6

JEWEL_LETTERS = sorted(COLORS)

PANEL_WIDTH = (150, 220)
FOOTER_HEIGHT = 56
PADDING = 14


class GameScene(Scene):
    def __init__(self, pipeline: RenderPipeline):
        super().__init__('Columns')
        self.pipeline = pipeline
        self.game = ColumnsGame(ROWS, COLUMNS)
        self.board = Board(self.game)
        self.faller = Faller(self.game, self.board)
        self.next_faller = NextFaller()
        self.hud = Hud()
        self.score = Score(self.hud)
        self.random = random.Random()
        self.next_colors: list[str] = self._random_colors()
        scale_burst(self.set_pop)

    def build(self) -> None:
        self.spawn(self.board)
        self.spawn(self.faller)
        self.spawn(self.next_faller)
        self.spawn(self.hud)
        self.spawn(self.score)

        for jewel in self.faller.jewels:
            self.pipeline.add(SpriteRenderer(jewel))

        for jewel in self.next_faller.jewels:
            self.pipeline.add(SpriteRenderer(jewel))

        self.pipeline.add(HudRenderer(self.hud))

        for cells in self.board.cells:
            for cell in cells:
                self.pipeline.add(SpriteRenderer(cell))

        self.create_faller()

    def create_faller(self) -> None:
        if self.game.game_over:
            return

        colors = list(self.next_colors)

        try:
            self.game.create_faller(self._random_column(), colors)
        except ColumnsError:
            return

        self.next_colors = self._random_colors()
        self.next_faller.show(self.next_colors)
        self.faller.enter()
        self.board.refresh()

    def update(self, seconds: float) -> None:
        super().update(seconds)

    def set_pop(self, pop: float) -> None:
        """Scale every cell and jewel about its own centre."""
        for cells in self.board.cells:
            for cell in cells:
                cell.transform.scale = (pop, pop)

        for jewel in self.faller.jewels:
            jewel.transform.scale = (pop, pop)

        for jewel in self.next_faller.jewels:
            jewel.transform.scale = (pop, pop)

    def tick(self) -> None:
        if self.game.game_over:
            return

        jewels_before = self._jewel_count()
        self.game.time_passes()
        removed = jewels_before - self._jewel_count()

        if removed > 0:
            self.score.record_clear(removed)
        elif not self._has_matched():
            self.score.reset_chain()

        if not faller_cells(self.game) and not self._has_matched():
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
            return

        self.faller.rotate()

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

        next_label_y = self.hud['next'].position[1]
        available_preview_height = max(height - (next_label_y + 28) - PADDING, ART_SIZE)
        preview_scale = min(
            scale,
            max(panel_width - 2 * PADDING, ART_SIZE) / (ART_SIZE * 1.5),
            available_preview_height / (ART_SIZE * 3),
        )
        preview_scale = max(preview_scale, 0.5)
        preview_center_x = field_width + panel_width / 2
        preview_center_y = next_label_y + 24 + (ART_SIZE * 1.5) * preview_scale
        self.next_faller.transform.position = (preview_center_x, preview_center_y)
        self.next_faller.transform.scale = (preview_scale, preview_scale)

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

    def _has_matched(self) -> bool:
        return any(self.game.cell(row, col)[1] == MATCHED
                   for row in range(self.game.rows)
                   for col in range(self.game.cols))
