import unittest

import art
from columns import COLORS, FROZEN
from faller import faller_cells
from game_object import GameObject
from game_scene import GameScene
from render_pipeline import RenderPipeline
from sprite import Sprite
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
        child = parent.add_child(Counter('child'))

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


class SceneTests(unittest.TestCase):
    def setUp(self):
        self.scene = GameScene(RenderPipeline())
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

    def test_board_image_covers_the_whole_field(self):
        rows = self.scene.board.pixels()

        self.assertEqual(len(rows), self.scene.game.rows * art.ART_SIZE)
        self.assertEqual(len(rows[0]), self.scene.game.cols * art.ART_SIZE)

    def test_board_does_not_draw_the_faller(self):
        empty = art.empty_cell_pixels()
        rows = self.scene.board.pixels()
        middle = art.ART_SIZE // 2

        self.assertEqual(rows[middle][:art.ART_SIZE], list(empty[middle]))

    def test_each_jewel_drawn_is_a_known_colour(self):
        self.scene.update(0.0)

        for jewel in self.scene.faller.jewels:
            if jewel.active:
                self.assertIn(jewel.color, COLORS)

    def test_landing_freezes_the_jewels(self):
        for _ in range(self.scene.game.rows + 2):
            self.scene.tick()

        states = [self.scene.game.cell(row, col)[1]
                  for row in range(self.scene.game.rows)
                  for col in range(self.scene.game.cols)]

        self.assertIn(FROZEN, states)


if __name__ == '__main__':
    unittest.main()
