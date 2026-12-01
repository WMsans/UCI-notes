from __future__ import annotations

import pygame

from game_scene import GameScene
from input_manager import InputManager
from render_pipeline import RenderPipeline


WINDOW_TITLE = 'Columns'
WINDOW_SIZE = (600, 860)
FRAMES_PER_SECOND = 60
SECONDS_PER_TICK = 1.0


class ColumnsApp:
    """The core loop"""

    def __init__(self):
        pygame.init()
        pygame.display.set_caption(WINDOW_TITLE)

        self.screen = pygame.display.set_mode(WINDOW_SIZE, pygame.RESIZABLE)
        self.clock = pygame.time.Clock()

        self.scene = GameScene()
        self.scene.start()

        self.pipeline = RenderPipeline()

        for renderer in self.scene.renderers:
            self.pipeline.add(renderer)

        self.scene.resize(*self.screen.get_size())

        self.input = InputManager()
        self.input.bind(pygame.K_LEFT, lambda: self.scene.move(-1))
        self.input.bind(pygame.K_RIGHT, lambda: self.scene.move(1))
        self.input.bind(pygame.K_SPACE, self.scene.rotate)

        self.tick_timer = 0.0
        self.running = True

    def run(self) -> None:
        while self.running:
            seconds = self.clock.tick(FRAMES_PER_SECOND) / 1000

            self.handle_events()

            self.tick_timer += seconds

            while self.tick_timer >= SECONDS_PER_TICK:
                self.tick_timer -= SECONDS_PER_TICK
                self.scene.tick()

            self.scene.update(seconds)
            self.pipeline.render(self.screen)
            pygame.display.flip()

        pygame.quit()

    def handle_events(self) -> None:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            elif event.type == pygame.VIDEORESIZE:
                self.screen = pygame.display.get_surface()
                self.scene.resize(*self.screen.get_size())
            else:
                self.input.handle_event(event)


def main() -> None:
    ColumnsApp().run()


if __name__ == '__main__':
    main()
