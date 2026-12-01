import unittest

import pygame

from input_manager import InputManager


class InputManagerTests(unittest.TestCase):
    def setUp(self):
        self.input = InputManager()

    def test_bind_runs_action_on_key_down(self):
        actions = []
        self.input.bind(pygame.K_LEFT, lambda: actions.append('left'))
        self.input.bind(pygame.K_SPACE, lambda: actions.append('rotate'))

        self.input.process([
            pygame.event.Event(pygame.KEYDOWN, key=pygame.K_LEFT),
            pygame.event.Event(pygame.KEYDOWN, key=pygame.K_RIGHT),
            pygame.event.Event(pygame.KEYDOWN, key=pygame.K_SPACE),
        ])

        self.assertEqual(actions, ['left', 'rotate'])

    def test_bind_release_runs_action_on_key_up(self):
        events = []
        self.input.bind_release(pygame.K_LEFT, lambda: events.append('released'))

        self.input.handle_event(pygame.event.Event(pygame.KEYDOWN, key=pygame.K_LEFT))
        self.assertEqual(events, [])

        self.input.handle_event(pygame.event.Event(pygame.KEYUP, key=pygame.K_LEFT))
        self.assertEqual(events, ['released'])

    def test_tracks_held_key_state(self):
        self.assertFalse(self.input.is_pressed(pygame.K_RIGHT))

        self.input.handle_event(pygame.event.Event(pygame.KEYDOWN, key=pygame.K_RIGHT))
        self.assertTrue(self.input.is_pressed(pygame.K_RIGHT))

        self.input.handle_event(pygame.event.Event(pygame.KEYUP, key=pygame.K_RIGHT))
        self.assertFalse(self.input.is_pressed(pygame.K_RIGHT))

    def test_unbind_removes_specific_or_all_actions(self):
        calls = []

        def first():
            calls.append('first')

        def second():
            calls.append('second')

        self.input.bind(pygame.K_SPACE, first)
        self.input.bind(pygame.K_SPACE, second)
        self.input.unbind(pygame.K_SPACE, first)

        self.input.handle_event(pygame.event.Event(pygame.KEYDOWN, key=pygame.K_SPACE))
        self.assertEqual(calls, ['second'])

        self.input.unbind(pygame.K_SPACE)
        self.input.handle_event(pygame.event.Event(pygame.KEYDOWN, key=pygame.K_SPACE))
        self.assertEqual(calls, ['second'])


if __name__ == '__main__':
    unittest.main()
