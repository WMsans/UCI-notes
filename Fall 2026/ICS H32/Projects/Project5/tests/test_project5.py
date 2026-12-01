import os
import unittest

os.environ.setdefault('SDL_VIDEODRIVER', 'dummy')

import pygame

import art
from columns import COLORS, FROZEN, ColumnsGame
from faller import faller_cells
from game_object import GameObject
from game_scene import GameScene
from jewel import Jewel
from render_pipeline import RenderPipeline
from score import POINTS_PER_JEWEL, Score
from sprite import Sprite
from sprite_renderer import SpriteRenderer
from transform import Transform
from tween import SLIDE_TIME


class TransformTests(unittest.TestCase):
    def test_child_can_be_reparented(self):
        first = Transform()
        second = Transform()
        child = Transform(parent=first)

        child.set_parent(second)

        self.assertEqual(first.children, [])
        self.assertEqual(second.children, [child])

    def test_child_position_and_scale_follow_the_parent(self):
        parent = Transform(position=(100.0, 100.0), scale=(2.0, 2.0))
        child = Transform(position=(0.0, 12.0), parent=parent)

        self.assertEqual(child.world_position, (100.0, 124.0))
        self.assertEqual(child.world_scale, (2.0, 2.0))


class GameObjectTests(unittest.TestCase):
    def test_children_are_game_objects(self):
        parent = GameObject('parent')
        child = parent.add_child(GameObject('child'))

        self.assertEqual(parent.children, [child])

    def test_inactive_objects_and_their_children_stop_updating(self):
        updates = []

        class Counter(GameObject):
            def update(self, seconds):
                updates.append(seconds)

        parent = Counter('parent')
        parent.add_child(Counter('child'))

        parent.update_tree(1.0)
        parent.set_active(False)
        parent.update_tree(1.0)
        parent.set_active(True)
        parent.update_tree(1.0)

        self.assertEqual(updates, [1.0, 1.0, 1.0, 1.0])

    def test_sprite_revision_changes_with_the_art(self):
        sprite = Sprite('test', [[None]])

        self.assertEqual(sprite.art_size, (1, 1))

        sprite.set_art([[None, None]])

        self.assertEqual(sprite.revision, 1)
        self.assertEqual(sprite.art_size, (2, 1))

    def test_sprite_revision_changes_with_image(self):
        sprite = Sprite('test')
        path = art.jewel_image_path('S')

        sprite.set_image(path, outlined=True)

        self.assertEqual(sprite.revision, 1)
        self.assertEqual(sprite.image_path, path)
        self.assertTrue(sprite.outlined)
        self.assertEqual(sprite.art_size, (art.ART_SIZE, art.ART_SIZE))


class JewelImageTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        pygame.init()

    @classmethod
    def tearDownClass(cls):
        pygame.quit()

    def test_all_jewel_png_files_exist_and_are_small(self):
        total_bytes = 0

        for color in COLORS:
            for flashed in (False, True):
                path = art.jewel_image_path(color, flashed)
                self.assertTrue(path.is_file(), f'Missing image: {path}')
                total_bytes += path.stat().st_size

        self.assertLess(total_bytes, 1024 * 1024)

    def test_sprite_renderer_loads_jewel_png_and_outline(self):
        jewel = Jewel('S')
        jewel.show('S', flashed=False, outlined=False)
        renderer = SpriteRenderer(jewel)
        base_surface = renderer.image()

        self.assertIsNotNone(base_surface)
        self.assertEqual(base_surface.get_size(), (art.ART_SIZE, art.ART_SIZE))

        jewel.show('S', flashed=False, outlined=True)
        outlined_surface = renderer.image()

        self.assertIsNotNone(outlined_surface)
        self.assertEqual(outlined_surface.get_size(), (art.ART_SIZE, art.ART_SIZE))
        # Outlined image has strictly more opaque pixels than the base image
        base_opaque = sum(
            1 for x in range(art.ART_SIZE) for y in range(art.ART_SIZE)
            if base_surface.get_at((x, y)).a > 0
        )
        outlined_opaque = sum(
            1 for x in range(art.ART_SIZE) for y in range(art.ART_SIZE)
            if outlined_surface.get_at((x, y)).a > 0
        )
        self.assertGreater(outlined_opaque, base_opaque)


class SceneTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        pygame.init()

    @classmethod
    def tearDownClass(cls):
        pygame.quit()

    def setUp(self):
        self.pipeline = RenderPipeline()
        self.scene = GameScene(self.pipeline)
        self.scene.start()
        self.scene.resize(640, 960)

    def test_start_spawns_a_faller_at_the_top_of_the_field(self):
        self.assertEqual(len(faller_cells(self.scene.game)), 1)
        self.assertEqual(max(row for row, _ in faller_cells(self.scene.game)), 0)

    def test_faller_has_three_jewel_children(self):
        self.assertEqual(len(self.scene.faller.children), 3)

    def test_tick_moves_the_faller_down_one_row(self):
        self.scene.tick()
        rows = [row for row, _ in faller_cells(self.scene.game)]

        self.assertEqual(max(rows), 1)

    def test_move_and_rotate_keep_the_rows(self):
        before = faller_cells(self.scene.game)
        self.scene.move(1)
        self.scene.rotate()

        self.assertEqual(len(faller_cells(self.scene.game)), len(before))

    def test_faller_eases_down_a_cell_instead_of_snapping(self):
        self.scene.update(SLIDE_TIME)       # let the faller finish easing in
        start = self.scene.faller.transform.position

        self.scene.tick()
        row, col = max(faller_cells(self.scene.game))
        slot = self.scene.board.cell_center(row - 1, col)
        self.scene.update(1 / 60)           # one frame of the slide

        y = self.scene.faller.transform.position[1]
        self.assertGreater(y, start[1])
        self.assertLess(y, slot[1])

        self.scene.update(SLIDE_TIME)

        x, y = self.scene.faller.transform.position
        self.assertAlmostEqual(x, slot[0])
        self.assertAlmostEqual(y, slot[1])

    def test_board_has_one_cell_sprite_per_square(self):
        self.assertEqual(len(self.scene.board.cells), self.scene.game.rows)
        self.assertTrue(all(len(row) == self.scene.game.cols for row in self.scene.board.cells))

    def test_board_does_not_draw_the_faller(self):
        (row, col), _ = next(iter(faller_cells(self.scene.game).items()))
        cell = self.scene.board.cells[row][col]

        self.assertIsNone(cell.image_path)
        self.assertEqual(cell.pixels(), art.dot_pixels())

    def test_each_jewel_drawn_is_a_known_colour_using_image(self):
        self.scene.update(0.0)

        for jewel in self.scene.faller.jewels:
            if jewel.active:
                self.assertIn(jewel.color, COLORS)
                self.assertEqual(jewel.image_path, art.jewel_image_path(jewel.color))

    def test_landing_freezes_the_jewels_and_uses_images(self):
        for _ in range(self.scene.game.rows + 2):
            self.scene.tick()

        frozen_cells = [
            (row, col)
            for row in range(self.scene.game.rows)
            for col in range(self.scene.game.cols)
            if self.scene.game.cell(row, col)[1] == FROZEN
        ]

        self.assertTrue(frozen_cells)
        row, col = frozen_cells[0]
        color, _ = self.scene.game.cell(row, col)
        self.assertEqual(self.scene.board.cells[row][col].image_path,
                         art.jewel_image_path(color))

    def test_next_faller_preview_matches_upcoming_faller(self):
        expected_colors = list(self.scene.next_colors)
        self.assertEqual([jewel.color for jewel in self.scene.next_faller.jewels], expected_colors)
        self.assertTrue(all(jewel.active for jewel in self.scene.next_faller.jewels))

        # Drop current faller until it freezes (and any self-match clears) and the next faller spawns
        self.scene.tick()
        while True:
            cells = faller_cells(self.scene.game)
            if len(cells) == 1 and max(row for row, _ in cells) == 0:
                break
            self.scene.tick()

        # The bottom jewel of the newly spawned faller at row 0 is expected_colors[2]
        cells = faller_cells(self.scene.game)
        self.assertEqual(len(cells), 1)
        (_, _), (bottom_color, _) = next(iter(cells.items()))
        self.assertEqual(bottom_color, expected_colors[2])

        # Advance two more ticks so all three jewels of the new faller are visible
        self.scene.tick()
        self.scene.tick()
        cells = faller_cells(self.scene.game)
        ordered = [color for _, (color, _) in sorted(cells.items())]
        self.assertEqual(ordered, expected_colors)

    def test_next_faller_is_positioned_inside_hud_panel(self):
        panel_left, panel_top, panel_width, panel_height = self.scene.hud.panel
        px, py = self.scene.next_faller.transform.position

        self.assertGreaterEqual(px, panel_left)
        self.assertLessEqual(px, panel_left + panel_width)
        self.assertGreater(py, self.scene.hud['next'].position[1])
        self.assertLess(py, panel_top + panel_height)

    def test_scoring_single_match_and_cascade_chain(self):
        # Vertical S match in col 0 clears on tick 1; T at (9,0) drops to (12,0)
        # and matches T at (12,1) and (12,2) for a x2 chain on tick 2.
        rows = ['      '] * 9 + [
            'T     ',
            'S     ',
            'S     ',
            'STT   ',
        ]
        self.scene.game = ColumnsGame(13, 6, rows)
        self.scene.board.game = self.scene.game
        self.scene.faller.game = self.scene.game

        # Tick 1: clears the 3 'S' jewels (chain 1)
        self.scene.tick()
        self.assertIsInstance(self.scene.score, Score)
        self.assertIn(self.scene.score, self.scene.objects)
        self.assertEqual(self.scene.score.chain, 1)
        self.assertEqual(self.scene.score.jewels_cleared, 3)
        self.assertEqual(self.scene.score.points, 3 * POINTS_PER_JEWEL)
        self.assertEqual(self.scene.hud['score'].text, f'SCORE {3 * POINTS_PER_JEWEL}')
        self.assertEqual(self.scene.hud['jewels'].text, 'JEWELS 3')
        self.assertFalse(self.scene.hud['chain'].visible)

        # Tick 2: clears the cascaded 3 'T' jewels (chain 2)
        self.scene.tick()
        expected_total = 3 * POINTS_PER_JEWEL + 3 * POINTS_PER_JEWEL * 2
        self.assertEqual(self.scene.score.chain, 2)
        self.assertEqual(self.scene.score.jewels_cleared, 6)
        self.assertEqual(self.scene.score.points, expected_total)
        self.assertEqual(self.scene.hud['score'].text, f'SCORE {expected_total}')
        self.assertEqual(self.scene.hud['jewels'].text, 'JEWELS 6')
        self.assertTrue(self.scene.hud['chain'].visible)
        self.assertEqual(self.scene.hud['chain'].text, 'CHAIN x2')

        # Tick 3: no more matches -> chain resets
        self.scene.tick()
        self.assertEqual(self.scene.score.chain, 0)
        self.assertFalse(self.scene.hud['chain'].visible)

    def test_pipeline_renders_full_scene(self):
        surface = pygame.Surface((640, 960))
        self.scene.update(0.016)
        rendered = self.pipeline.render(surface)

        self.assertIs(rendered, surface)


if __name__ == '__main__':
    unittest.main()
