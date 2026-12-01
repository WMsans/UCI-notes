from pathlib import Path

import pygame

from art import WHITE, Art
from renderer import Renderer
from sprite import Sprite


_IMAGE_CACHE: dict[tuple[Path, bool], pygame.Surface] = {}


def _outline_surface(image: pygame.Surface) -> pygame.Surface:
    """Return a copy of `image` with a 1-pixel white outline around opaque pixels."""
    width, height = image.get_size()
    outlined = image.copy()

    for y in range(height):
        for x in range(width):
            if image.get_at((x, y)).a != 0:
                continue

            for dx, dy in ((-1, 0), (1, 0), (0, -1), (0, 1)):
                nx, ny = x + dx, y + dy
                if 0 <= nx < width and 0 <= ny < height and image.get_at((nx, ny)).a != 0:
                    outlined.set_at((x, y), (*WHITE, 255))
                    break

    return outlined


def _load_image(path: Path, outlined: bool = False) -> pygame.Surface:
    """Load a sprite image from disk, caching both base and outlined variants."""
    key = (path, outlined)
    cached = _IMAGE_CACHE.get(key)

    if cached is not None:
        return cached

    base = _IMAGE_CACHE.get((path, False))

    if base is None:
        loaded = pygame.image.load(str(path))
        base = loaded.convert_alpha() if pygame.display.get_surface() is not None else loaded
        _IMAGE_CACHE[(path, False)] = base

    if not outlined:
        return base

    outlined_surface = _outline_surface(base)
    _IMAGE_CACHE[key] = outlined_surface
    return outlined_surface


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
            if sprite.image_path is not None:
                self._image = _load_image(sprite.image_path, sprite.outlined)
            else:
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
