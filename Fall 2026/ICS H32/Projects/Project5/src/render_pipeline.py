import pygame

from art import BACKGROUND, Color
from renderer import Renderer


class RenderPipeline:
    def __init__(self, background: Color = BACKGROUND):
        self.renderers: list[Renderer] = []
        self.background = background

    def add(self, renderer: Renderer) -> Renderer:
        self.renderers.append(renderer)
        self.renderers.sort(key=lambda added: added.layer)     # stable, so layer 0 keeps its order
        return renderer

    def render(self, surface: pygame.Surface) -> pygame.Surface:
        surface.fill(self.background)

        for renderer in self.renderers:
            renderer.render(surface)

        return surface
