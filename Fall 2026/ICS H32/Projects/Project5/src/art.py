from __future__ import annotations

from collections.abc import Callable, Sequence
from functools import lru_cache
from typing import NamedTuple


Color = tuple[int, int, int]
Art = Sequence[Sequence[Color | None]]

ART_SIZE = 16

# Pallete
BLACK: Color = (0, 0, 0)
WHITE: Color = (255, 255, 255)
ROSE: Color = (249, 197, 196)
BLUSH: Color = (239, 169, 197)
LILAC: Color = (209, 168, 217)
VIOLET: Color = (174, 158, 225)
PERIWINKLE: Color = (147, 154, 223)

PALETTE: tuple[Color, ...] = (ROSE, BLUSH, LILAC, VIOLET, PERIWINKLE, WHITE, BLACK)

BACKGROUND: Color = BLACK

BAYER4 = ((0, 8, 2, 10),
          (12, 4, 14, 6),
          (3, 11, 1, 9),
          (15, 7, 13, 5))


class Mix(NamedTuple):
    """Two palette colours (or None) dithered together `level` pixels in 16."""
    front: Color | None
    back: Color | None
    level: int


Shade = Color | Mix


def dithered(front: Color | None, back: Color | None,
             level: int) -> Callable[[int, int], Color | None]:
    """A pixel function that mixes two colours in a Bayer pattern."""
    def pixel(x: int, y: int) -> Color | None:
        return front if BAYER4[y & 3][x & 3] < level else back

    return pixel


def _shade_pixels(shade: Shade) -> Callable[[int, int], Color | None]:
    if isinstance(shade, Mix):
        return dithered(*shade)

    return dithered(shade, shade, 0)


#   s = specular glint   l = light facet   m = mid body
#   t = dithered blend   d = shadow facet  o = crisp outer rim

DIAMOND = (
    '                ',
    '       oo       ',
    '      ollo      ',
    '     olllmo     ',
    '    olsslmmo    ',
    '   olssllmmmo   ',
    '  olllmmmmmmmo  ',
    ' olmmmmmmmmttdo ',
    ' omtttttttttddo ',
    '  omtttttttddo  ',
    '   omtttttddo   ',
    '    omtttddo    ',
    '     oddddo     ',
    '      oddo      ',
    '       oo       ',
    '                ',
)

HEART = (
    '                ',
    '                ',
    '   ooo    ooo   ',
    '  olllo  omlmo  ',
    ' olsslloomllmdo ',
    ' olsllllmmmmmdo ',
    ' ollllmmmmmmtdo ',
    ' olmmmmmmmmttdo ',
    '  ommmmmmmttdo  ',
    '   omttttttdo   ',
    '    omttttdo    ',
    '     omdddo     ',
    '      oddo      ',
    '       oo       ',
    '                ',
    '                ',
)

EMERALD = (
    '                ',
    '   oooooooooo   ',
    '  olllllllllmo  ',
    ' olsllllllllmmo ',
    ' ollmmmmmmmmddo ',
    ' ollmsmmmmmttdo ',
    ' ollmmmmmmtttdo ',
    ' ollmmmmmmtttdo ',
    ' ollmmmmmttttdo ',
    ' ollmmmmtttttdo ',
    ' ollmmmttttttdo ',
    ' olmmttttttttdo ',
    ' ommddddddddddo ',
    '  oddddddddddo  ',
    '   oooooooooo   ',
    '                ',
)

CRYSTAL = (
    '                ',
    '       oo       ',
    '      olmo      ',
    '     ollmmo     ',
    '    olslmmmo    ',
    '   olsllmmtdo   ',
    '   olllmmttdo   ',
    '   olllmmttdo   ',
    '   olllmmttdo   ',
    '   ollmmtttdo   ',
    '   ollmmtttdo   ',
    '    ommtttdo    ',
    '     oddddo     ',
    '      oddo      ',
    '       oo       ',
    '                ',
)

ORB = (
    '                ',
    '     oooooo     ',
    '   oolllllmoo   ',
    '  olsslllmmmmo  ',
    '  olssllmmmmmo  ',
    ' oolllmmmmttmoo ',
    ' ollmmmmttttddo ',
    ' olmmmmtttttddo ',
    ' ommmmttttttddo ',
    ' ommmttttttdddo ',
    ' oomttttttdddoo ',
    '  omtttttddddo  ',
    '  oodddddddddo  ',
    '   ooddddddoo   ',
    '     oooooo     ',
    '                ',
)

STAR = (
    '                ',
    '       oo       ',
    '       oo       ',
    '      olmo      ',
    '      olmo      ',
    '     olsllo     ',
    '   oolssllmoo   ',
    ' oollllmmmmtdoo ',
    ' oommmmttttddoo ',
    '   oommtttdoo   ',
    '     omttdo     ',
    '      otdo      ',
    '      oddo      ',
    '       oo       ',
    '       oo       ',
    '                ',
)

TRILLION = (
    '                ',
    '       oo       ',
    '      ollo      ',
    '     olslmo     ',
    '     olllmo     ',
    '    ollttmmo    ',
    '    olttttmo    ',
    '   ollttttmmo   ',
    '   oltttttdmo   ',
    '  olltttttdmmo  ',
    '  olttttttddmo  ',
    ' ollttttttddmmo ',
    ' olmmmmmmmmmmmo ',
    '  olmmmmmmmmmo  ',
    '   oooooooooo   ',
    '                ',
)

SHAPES: dict[str, tuple[str, ...]] = {
    'S': DIAMOND,
    'T': HEART,
    'V': EMERALD,
    'W': CRYSTAL,
    'X': ORB,
    'Y': STAR,
    'Z': TRILLION,
}

_SHADES: dict[str, tuple[Shade, Shade, Shade, Shade, Shade, Shade]] = {
    'S': (WHITE, WHITE, ROSE, Mix(ROSE, BLUSH, 8), BLUSH, LILAC),                       # pearl rose
    'T': (WHITE, ROSE, BLUSH, Mix(BLUSH, LILAC, 8), LILAC, VIOLET),                     # candy blush
    'V': (WHITE, BLUSH, LILAC, Mix(LILAC, VIOLET, 8), VIOLET, PERIWINKLE),              # orchid emerald
    'W': (WHITE, LILAC, VIOLET, Mix(VIOLET, PERIWINKLE, 8), PERIWINKLE, LILAC),         # lavender crystal
    'X': (WHITE, Mix(WHITE, PERIWINKLE, 10), VIOLET, Mix(VIOLET, PERIWINKLE, 8), PERIWINKLE, PERIWINKLE),  # periwinkle orb
    'Y': (WHITE, WHITE, Mix(WHITE, PERIWINKLE, 10), PERIWINKLE, VIOLET, PERIWINKLE),    # frosted ice star
    'Z': (WHITE, ROSE, BLUSH, Mix(ROSE, BLACK, 8), Mix(BLUSH, BLACK, 8), ROSE),         # velvet rose trillion
}

JEWEL_COLORS: dict[str, Color] = {
    'S': ROSE,
    'T': BLUSH,
    'V': LILAC,
    'W': VIOLET,
    'X': PERIWINKLE,
    'Y': PERIWINKLE,
    'Z': ROSE,
}

EMPTY_CELL = (
    '................',
    '................',
    '................',
    '................',
    '................',
    '................',
    '................',
    '.......e........',
    '................',
    '................',
    '................',
    '................',
    '................',
    '................',
    '................',
    '................',
)

EMPTY_COLOR: Color = PERIWINKLE


def _shades(letter: str, flashed: bool) -> dict[str, Callable[[int, int], Color | None]]:
    if flashed:
        accent = JEWEL_COLORS[letter]
        return {
            's': _shade_pixels(WHITE),
            'l': _shade_pixels(WHITE),
            'm': _shade_pixels(WHITE),
            't': _shade_pixels(Mix(WHITE, accent, 10)),
            'd': _shade_pixels(Mix(WHITE, accent, 6)),
            'o': _shade_pixels(accent),
        }

    return {band: _shade_pixels(shade)
            for band, shade in zip('slmtdo', _SHADES[letter])}


def _add_outline(pixels: tuple[tuple[Color | None, ...], ...],
                 color: Color = WHITE) -> tuple[tuple[Color | None, ...], ...]:
    """Wrap every filled pixel of a sprite in a 1-pixel outline."""
    height = len(pixels)
    width = len(pixels[0]) if height else 0

    def is_border(x: int, y: int) -> bool:
        if pixels[y][x] is not None:
            return False
        for dx, dy in ((-1, 0), (1, 0), (0, -1), (0, 1)):
            nx, ny = x + dx, y + dy
            if 0 <= nx < width and 0 <= ny < height and pixels[ny][nx] is not None:
                return True
        return False

    return tuple(
        tuple(color if is_border(x, y) else pixels[y][x] for x in range(width))
        for y in range(height)
    )


@lru_cache(maxsize=None)
def jewel_pixels(letter: str, flashed: bool = False, outlined: bool = False):
    """2-D pixel art for one jewel"""
    shades = _shades(letter, flashed)

    pixels = tuple(tuple(shades[pixel](x, y) if pixel in shades else None
                         for x, pixel in enumerate(row))
                   for y, row in enumerate(SHAPES[letter]))

    return _add_outline(pixels, WHITE) if outlined else pixels


@lru_cache(maxsize=None)
def empty_cell_pixels():
    """2-D pixel art for one empty cell"""
    return tuple(tuple(EMPTY_COLOR if pixel == 'e' else None
                       for pixel in row)
                 for row in EMPTY_CELL)
