from __future__ import annotations

import pygame

from game_object import GameObject


class Renderer:
    """Draws one game object onto a surface."""

    def __init__(self, target: GameObject):
        self.target = target

    def render(self, surface: pygame.Surface) -> None:
        raise NotImplementedError
