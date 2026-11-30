from __future__ import annotations

import pygame

from game_scene import GameScene
from render_pipeline import RenderPipeline


WINDOW_TITLE = 'Columns'
WINDOW_SIZE = (600, 860)
FRAMES_PER_SECOND = 60
SECONDS_PER_TICK = 1.0


class ColumnsApp:
    """The window, the scene, and the loop that keeps them running."""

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
                self.screen = pygame.display.set_mode((event.w, event.h),
                                                      pygame.RESIZABLE)
                self.scene.resize(event.w, event.h)
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_LEFT:
                    self.scene.move(-1)
                elif event.key == pygame.K_RIGHT:
                    self.scene.move(1)
                elif event.key == pygame.K_SPACE:
                    self.scene.rotate()


def main() -> None:
    ColumnsApp().run()


if __name__ == '__main__':
    main()
