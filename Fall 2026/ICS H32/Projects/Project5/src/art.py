from collections.abc import Sequence
from pathlib import Path


Color = tuple[int, int, int]
Art = Sequence[Sequence[Color | None]]

ART_SIZE = 16
ASSET_DIR = Path(__file__).resolve().parent

# Palette
BLACK: Color = (0, 0, 0)
WHITE: Color = (255, 255, 255)
ROSE: Color = (249, 197, 196)
BLUSH: Color = (239, 169, 197)
LILAC: Color = (209, 168, 217)
VIOLET: Color = (174, 158, 225)
PERIWINKLE: Color = (147, 154, 223)

PALETTE: tuple[Color, ...] = (ROSE, BLUSH, LILAC, VIOLET, PERIWINKLE, WHITE, BLACK)

BACKGROUND: Color = BLACK
EMPTY_COLOR: Color = PERIWINKLE

BAYER4 = ((0, 8, 2, 10),
          (12, 4, 14, 6),
          (3, 11, 1, 9),
          (15, 7, 13, 5))

DOT: tuple[tuple[Color | None, ...], ...] = ((EMPTY_COLOR,),)


def jewel_image_path(letter: str, flashed: bool = False) -> Path:
    """Path to the small PNG image for one jewel."""
    suffix = '_flashed' if flashed else ''
    return ASSET_DIR / f'jewel_{letter.lower()}{suffix}.png'


def dot_pixels() -> Art:
    """2-D pixel art for the dot that marks an empty cell."""
    return DOT
