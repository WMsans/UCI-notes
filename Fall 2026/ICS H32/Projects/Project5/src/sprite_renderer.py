from __future__ import annotations

import pygame

from art import Art
from renderer import Renderer
from sprite import Sprite


def _surface_from_art(art: Art) -> pygame.Surface | None:
    """Turn rows of colours into a pygame surface with no scaling."""
    height = len(art)
    width = len(art[0]) if height else 0

    if width == 0:
        return None

    image = pygame.Surface((width, height), pygame.SRCALPHA)

    for y, row in enumerate(art):
        x = 0

        while x < width:
            color = row[x]
            run = 1

            while x + run < width and row[x + run] == color:
                run += 1

            if color is not None:
                image.fill(color, (x, y, run, 1))

            x += run

    return image


class SpriteRenderer(Renderer):
    """Draws a sprite at its world scale, so scale 6 makes each art pixel a 6x6 block."""

    def __init__(self, sprite: Sprite):
        super().__init__(sprite)
        self._image: pygame.Surface | None = None
        self._image_revision = -1
        self._scaled: pygame.Surface | None = None
        self._scaled_key: tuple | None = None

    def image(self) -> pygame.Surface | None:
        sprite = self.target

        if self._image is None or self._image_revision != sprite.revision:
            self._image = _surface_from_art(sprite.pixels())
            self._image_revision = sprite.revision

        return self._image

    def render(self, surface: pygame.Surface) -> None:
        sprite = self.target

        if not sprite.active:
            return

        image = self.image()

        if image is None:
            return

        scale_x, scale_y = sprite.transform.world_scale
        size = (max(1, round(image.get_width() * scale_x)),
                max(1, round(image.get_height() * scale_y)))

        if self._scaled_key != (size, self._image_revision):
            self._scaled = (image if size == image.get_size()
                            else pygame.transform.scale(image, size))
            self._scaled_key = (size, self._image_revision)

        center_x, center_y = sprite.transform.world_position
        surface.blit(self._scaled, (round(center_x - size[0] / 2),
                                    round(center_y - size[1] / 2)))
