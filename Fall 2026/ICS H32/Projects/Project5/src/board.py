from art import ART_SIZE, dot_pixels, jewel_image_path
from columns import EMPTY, FALLER, LANDED, MATCHED
from game_object import GameObject
from sprite import Sprite


class Cell(Sprite):
    """One square of the field: a dot while it is empty, otherwise a jewel."""

    def __init__(self, name: str = 'Cell'):
        super().__init__(name, dot_pixels())

    def show(self, color: str, state: str) -> None:
        if state in (EMPTY, FALLER, LANDED):
            if self.image_path is not None or self.pixels() != dot_pixels():
                self.set_art(dot_pixels())
            return

        path = jewel_image_path(color, state == MATCHED)

        if self.image_path != path or self.outlined:
            self.set_image(path)


class Board(GameObject):
    """Everything frozen on the field, one cell sprite per square."""

    def __init__(self, game):
        super().__init__('Board')
        self.game = game
        self.cells = [[self.add_child(Cell(f'Cell {row},{col}'))
                       for col in range(game.cols)]
                      for row in range(game.rows)]

        for row, cells in enumerate(self.cells):
            for col, cell in enumerate(cells):
                cell.transform.position = self.cell_offset(row, col)

    def cell_offset(self, row: int, col: int) -> tuple[float, float]:
        """Where the middle of one cell sits inside the board, in art pixels."""
        return ((col + 0.5 - self.game.cols / 2) * ART_SIZE,
                (row + 0.5 - self.game.rows / 2) * ART_SIZE)

    def cell_center(self, row: int, col: int) -> tuple[float, float]:
        """The screen position of the middle of one cell."""
        scale = self.transform.scale[0]
        center_x, center_y = self.transform.position
        offset_x, offset_y = self.cell_offset(row, col)

        return center_x + offset_x * scale, center_y + offset_y * scale

    def refresh(self) -> None:
        """Show the field as it is now."""
        for row, cells in enumerate(self.cells):
            for col, cell in enumerate(cells):
                cell.show(*self.game.cell(row, col))
