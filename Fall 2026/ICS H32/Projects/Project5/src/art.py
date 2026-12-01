from collections.abc import Sequence


Color = tuple[int, int, int]
Art = Sequence[Sequence[Color | None]]

ART_SIZE = 16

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

PIXEL_COLORS: dict[str, Color | None] = {
    ' ': None,
    '.': None,
    'K': BLACK,
    'W': WHITE,
    'R': ROSE,
    'B': BLUSH,
    'L': LILAC,
    'V': VIOLET,
    'P': PERIWINKLE,
}

DIAMOND = (
    '       ..       ',
    '      .LL.      ',
    '     .LWWL.     ',
    '    .LWWWRL.    ',
    '   .LWWWWRRL.   ',
    '  .LWWWWWRRRL.  ',
    ' .LWWWRRRRRRRL. ',
    '.LWRRRRRRRRRBBL.',
    '.LRBRBRBRBRBBBL.',
    ' .LRBRBRBRBBBL. ',
    '  .LRBRBRBBBL.  ',
    '   .LRBRBBBL.   ',
    '    .LBBBBL.    ',
    '     .LBBL.     ',
    '      .LL.      ',
    '       ..       ',
)

DIAMOND_FLASHED = (
    '       ..       ',
    '      .RR.      ',
    '     .RWWR.     ',
    '    .RWWWWR.    ',
    '   .RWWWWWWR.   ',
    '  .RWWWWWWWWR.  ',
    ' .RWWWWWWWWWWR. ',
    '.RWWWWWWWWWWRRR.',
    '.RWRWWWRWWWRWRR.',
    ' .RWRWRWRWRRRR. ',
    '  .RWRWWWRWRR.  ',
    '   .RWRWRRRR.   ',
    '    .RWRWRR.    ',
    '     .RRRR.     ',
    '      .RR.      ',
    '       ..       ',
)

HEART = (
    '                ',
    '   ...    ...   ',
    '  .VVV.  .VVV.  ',
    ' .VRRRV..VBRBV. ',
    '.VRWWRRVVBRRBLV.',
    '.VRWRRRRBBBBBLV.',
    '.VRRRRBBBBBBBLV.',
    '.VRBBBBBBBBBLLV.',
    ' .VBBBBBBBBLLV. ',
    '  .VBBLBLBLLV.  ',
    '   .VBBLBLLV.   ',
    '    .VBLLLV.    ',
    '     .VLLV.     ',
    '      .VV.      ',
    '       ..       ',
    '                ',
)

HEART_FLASHED = (
    '                ',
    '   ...    ...   ',
    '  .BBB.  .BBB.  ',
    ' .BWWWB..BWWWB. ',
    '.BWWWWWBBWWWWBB.',
    '.BWWWWWWWWWWWWB.',
    '.BWWWWWWWWWWWBB.',
    '.BWWWWWWWWWWBBB.',
    ' .BWWWWWWWWBWB. ',
    '  .BWWBWBWBBB.  ',
    '   .BWWWWBWB.   ',
    '    .BWWBBB.    ',
    '     .BBWB.     ',
    '      .BB.      ',
    '       ..       ',
    '                ',
)

EMERALD = (
    '   ..........   ',
    '  .PPPPPPPPPP.  ',
    ' .PBBBBBBBBBLP. ',
    '.PBWBBBBBBBBLLP.',
    '.PBBLLLLLLLLVVP.',
    '.PBBLWLLLLLLVVP.',
    '.PBBLLLLLLLVLVP.',
    '.PBBLLLLLLVLVVP.',
    '.PBBLLLLLVLVLVP.',
    '.PBBLLLLVLVLVVP.',
    '.PBBLLLVLVLVLVP.',
    '.PBLLLVLVLVLVVP.',
    '.PLLVVVVVVVVVVP.',
    ' .PVVVVVVVVVVP. ',
    '  .PPPPPPPPPP.  ',
    '   ..........   ',
)

EMERALD_FLASHED = (
    '   ..........   ',
    '  .LLLLLLLLLL.  ',
    ' .LWWWWWWWWWWL. ',
    '.LWWWWWWWWWWWWL.',
    '.LWWWWWWWWWWWLL.',
    '.LWWWWWWWWWWLWL.',
    '.LWWWWWWWWWWWLL.',
    '.LWWWWWWWWLWLLL.',
    '.LWWWWWWWWWLWLL.',
    '.LWWWWWWLWLWLWL.',
    '.LWWWWWWWLWWWLL.',
    '.LWWWWLWLWLWLLL.',
    '.LWWWLWLWLWLWLL.',
    ' .LLLWLLLWLLLL. ',
    '  .LLLLLLLLLL.  ',
    '   ..........   ',
)

CRYSTAL = (
    '       ..       ',
    '      .LL.      ',
    '     .LLVL.     ',
    '    .LLLVVL.    ',
    '   .LLWLVVVL.   ',
    '  .LLWLLVVPPL.  ',
    '  .LLLLVVPVPL.  ',
    '  .LLLLVVVPPL.  ',
    '  .LLLLVVPVPL.  ',
    '  .LLLVVPVPPL.  ',
    '  .LLLVVVPVPL.  ',
    '   .LVVVPVPL.   ',
    '    .LPPPPL.    ',
    '     .LPPL.     ',
    '      .LL.      ',
    '       ..       ',
)

CRYSTAL_FLASHED = (
    '       ..       ',
    '      .VV.      ',
    '     .VWWV.     ',
    '    .VWWWWV.    ',
    '   .VWWWWWWV.   ',
    '  .VWWWWWWVVV.  ',
    '  .VWWWWWVWVV.  ',
    '  .VWWWWWWVWV.  ',
    '  .VWWWWWWWVV.  ',
    '  .VWWWWVWVVV.  ',
    '  .VWWWWWVWVV.  ',
    '   .VWWWVWVV.   ',
    '    .VWVWVV.    ',
    '     .VVVV.     ',
    '      .VV.      ',
    '       ..       ',
)

ORB = (
    '     ......     ',
    '   ..PPPPPP..   ',
    '  .PPPWWWPVPP.  ',
    ' .PWWWPWPVVVVP. ',
    ' .PPWWWPVVVVVP. ',
    '.PPWPWVVVVPVVPP.',
    '.PWWVVVVVPVPPPP.',
    '.PPVVVVVPVPVPPP.',
    '.PVVVVVPVPVPPPP.',
    '.PVVVVPVPVPPPPP.',
    '.PPVVPVPVPPPPPP.',
    ' .PVPVPVPPPPPP. ',
    ' .PPPPPPPPPPPP. ',
    '  .PPPPPPPPPP.  ',
    '   ..PPPPPP..   ',
    '     ......     ',
)

ORB_FLASHED = (
    '     ......     ',
    '   ..PPPPPP..   ',
    '  .PPWWWWWWPP.  ',
    ' .PWWWWWWWWWWP. ',
    ' .PWWWWWWWWWWP. ',
    '.PPWWWWWWWPWWPP.',
    '.PWWWWWWWPWWWPP.',
    '.PWWWWWWPWPWPPP.',
    '.PWWWWWPWWWPWPP.',
    '.PWWWWPWPWPPPWP.',
    '.PPWWPWWWPWPWPP.',
    ' .PWPWPWPPPWPP. ',
    ' .PPWPWPWPWPWP. ',
    '  .PPWPPPWPPP.  ',
    '   ..PPPPPP..   ',
    '     ......     ',
)

STAR = (
    '       ..       ',
    '      .PP.      ',
    '      .PP.      ',
    '     .PWPP.     ',
    '     .PWWP.     ',
    '   ..PWWWWP..   ',
    ' ..PPWWWWWWPP.. ',
    '.PPWWWWWPWPPVPP.',
    '.PPPWWWPPPPVVPP.',
    ' ..PPWPPPPVPP.. ',
    '   ..PWPPVP..   ',
    '     .PPVP.     ',
    '     .PVVP.     ',
    '      .PP.      ',
    '      .PP.      ',
    '       ..       ',
)

STAR_FLASHED = (
    '       ..       ',
    '      .PP.      ',
    '      .PP.      ',
    '     .PWWP.     ',
    '     .PWWP.     ',
    '   ..PWWWWP..   ',
    ' ..PPWWWWWWPP.. ',
    '.PPWWWWWWWWWPPP.',
    '.PPWWWWPWWWPWPP.',
    ' ..PPWWWPWPPP.. ',
    '   ..PWWWPP..   ',
    '     .PWPP.     ',
    '     .PPWP.     ',
    '      .PP.      ',
    '      .PP.      ',
    '       ..       ',
)

TRILLION = (
    '       ..       ',
    '      .RR.      ',
    '     .RRRR.     ',
    '    .RRWRBR.    ',
    '    .RRRRBR.    ',
    '   .RRRRKBBR.   ',
    '   .RRRKRKBR.   ',
    '  .RRRKRKRBBR.  ',
    '  .RRKRKRKBBR.  ',
    ' .RRRRKRKRKBBR. ',
    ' .RRRKRKRKBKBR. ',
    '.RRRKRKRKRKBBBR.',
    '.RRBBBBBBBBBBBR.',
    ' .RRBBBBBBBBBR. ',
    '  .RRRRRRRRRR.  ',
    '   ..........   ',
)

TRILLION_FLASHED = (
    '       ..       ',
    '      .RR.      ',
    '     .RWWR.     ',
    '    .RWWWWR.    ',
    '    .RWWWWR.    ',
    '   .RWWWRWWR.   ',
    '   .RWWWWRWR.   ',
    '  .RWWRWRWWWR.  ',
    '  .RWWWRWWWWR.  ',
    ' .RWWWRWRWRWWR. ',
    ' .RWWRWWWRWRWR. ',
    '.RWWRWRWRWRWWWR.',
    '.RWWWWWWWWWWWWR.',
    ' .RWWWWWWWWWWR. ',
    '  .RRRRRRRRRR.  ',
    '   ..........   ',
)

JEWEL_PATTERNS: dict[tuple[str, bool], tuple[str, ...]] = {
    ('S', False): DIAMOND,
    ('S', True): DIAMOND_FLASHED,
    ('T', False): HEART,
    ('T', True): HEART_FLASHED,
    ('V', False): EMERALD,
    ('V', True): EMERALD_FLASHED,
    ('W', False): CRYSTAL,
    ('W', True): CRYSTAL_FLASHED,
    ('X', False): ORB,
    ('X', True): ORB_FLASHED,
    ('Y', False): STAR,
    ('Y', True): STAR_FLASHED,
    ('Z', False): TRILLION,
    ('Z', True): TRILLION_FLASHED,
}

_JEWELS: dict[tuple[str, bool, bool], tuple[tuple[Color | None, ...], ...]] = {
    (letter, flashed, outlined): tuple(
        tuple(WHITE if outlined and pixel == '.' else PIXEL_COLORS[pixel]
              for pixel in row)
        for row in pattern
    )
    for (letter, flashed), pattern in JEWEL_PATTERNS.items()
    for outlined in (False, True)
}

DOT: tuple[tuple[Color | None, ...], ...] = ((EMPTY_COLOR,),)


def jewel_pixels(letter: str, flashed: bool = False, outlined: bool = False) -> Art:
    """2-D pixel art for one jewel."""
    return _JEWELS[letter, flashed, outlined]


def dot_pixels() -> Art:
    """2-D pixel art for the dot that marks an empty cell."""
    return DOT
