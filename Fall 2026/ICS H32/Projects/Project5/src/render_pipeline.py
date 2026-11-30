from __future__ import annotations

import pygame

from art import BACKGROUND, Color
from renderer import Renderer


class RenderPipeline:
    """The renderers that make up a frame, drawn in the order they were added."""

    def __init__(self, background: Color = BACKGROUND):
        self.renderers: list[Renderer] = []
        self.background = background

    def add(self, renderer: Renderer) -> Renderer:
        self.renderers.append(renderer)
        return renderer

    def render(self, surface: pygame.Surface) -> pygame.Surface:
        surface.fill(self.background)

        for renderer in self.renderers:
            renderer.render(surface)

        return surface
