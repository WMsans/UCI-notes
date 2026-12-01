from __future__ import annotations

import tween

from game_object import GameObject
from renderer import Renderer


class Scene:
    """A collection of game objects, their renderers, and the hooks that run them."""

    def __init__(self, name: str = 'Scene'):
        self.name = name
        self.objects: list[GameObject] = []
        self.renderers: list[Renderer] = []
        self._built = False

    def spawn(self, game_object: GameObject) -> GameObject:
        self.objects.append(game_object)
        return game_object

    def add_renderer(self, renderer: Renderer) -> Renderer:
        self.renderers.append(renderer)
        self.renderers.sort(key=lambda added: added.layer)     # stable, so layer 0 keeps its order
        return renderer

    def build(self) -> None:
        """Create the scene's game objects"""

    def start(self) -> None:
        if self._built:
            return

        self._built = True
        self.build()

        for game_object in self.objects:
            game_object.start_tree()

    def update(self, seconds: float) -> None:
        for game_object in self.objects:
            game_object.update_tree(seconds)

        tween.update(seconds)

    def tick(self) -> None:
        """One step of game time"""

    def move(self, offset: int) -> None:
        """Move whatever the player is controlling left (negative) or right."""

    def rotate(self) -> None:
        """Rotate whatever the player is controlling."""

    def resize(self, width: int, height: int) -> None:
        """Lay the scene out for a window of this size."""
