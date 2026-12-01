from __future__ import annotations

import pygame

from game_object import GameObject


class Renderer:
    """Draws one game object onto a surface."""

    def __init__(self, target: GameObject):
        self.target = target

    @property
    def layer(self) -> int:
        return self.target.layer

    def render(self, surface: pygame.Surface) -> None:
        raise NotImplementedError
