from __future__ import annotations

import pygame

from art import BAYER4, Color
from hud import Hud
from renderer import Renderer


def _dither_surface(size: tuple[int, int], back: Color, speckle: Color,
                    level: int) -> pygame.Surface:
    """A `size` surface of `speckle` pixels over `back` in a 4x4 Bayer pattern."""
    tile = pygame.Surface((4, 4))
    tile.fill(back)

    for y in range(4):
        for x in range(4):
            if BAYER4[y][x] < level:
                tile.set_at((x, y), speckle)

    panel = pygame.Surface(size)
    panel.fill(back)

    for y in range(0, size[1], 4):
        for x in range(0, size[0], 4):
            panel.blit(tile, (x, y))

    return panel


def _scaled(image: pygame.Surface, scale: float) -> pygame.Surface:
    """`image` grown by `scale`, or the same image when there is nothing to grow."""
    if scale == 1.0:
        return image

    return pygame.transform.scale(image, (max(1, round(image.get_width() * scale)),
                                          max(1, round(image.get_height() * scale))))


class HudRenderer(Renderer):
    """Draws a HUD's dithered panel and its lines of text."""

    def __init__(self, hud: Hud):
        super().__init__(hud)
        self._fonts: dict[int, pygame.font.Font] = {}
        self._panel_key: tuple | None = None
        self._panel_image: pygame.Surface | None = None

    def font(self, size: int) -> pygame.font.Font:
        font = self._fonts.get(size)

        if font is None:
            font = pygame.font.SysFont(
                'consolas,dejavusansmono,liberationmono,monospace', size)
            self._fonts[size] = font

        return font

    def panel_image(self) -> pygame.Surface | None:
        """The dithered panel, built again only when its look or size changes."""
        hud = self.target

        if hud.panel is None or hud.panel[2] <= 0 or hud.panel[3] <= 0:
            return None

        key = (hud.panel[2:], hud.panel_color, hud.panel_speckle, hud.panel_dither)

        if key != self._panel_key:
            self._panel_key = key
            self._panel_image = _dither_surface(hud.panel[2:], hud.panel_color,
                                                hud.panel_speckle,
                                                hud.panel_dither)

        return self._panel_image

    def render(self, surface: pygame.Surface) -> None:
        hud = self.target
        panel = self.panel_image()

        if panel is not None:
            left, top, width, height = hud.panel
            panel = _scaled(panel, hud.scale)
            surface.blit(panel, (left, top) if hud.scale == 1.0 else panel.get_rect(
                center=(left + width / 2, top + height / 2)))

        for element in hud.elements.values():
            if not element.visible or not element.text:
                continue

            # No antialiasing: the text may only ever use palette colours.
            image = self.font(element.size).render(element.text, False, element.color)
            image = _scaled(image, element.scale)
            rect = image.get_rect()

            if element.align == 'left':
                rect.midleft = element.position
            elif element.align == 'right':
                rect.midright = element.position
            else:
                rect.center = element.position

            surface.blit(image, rect)
