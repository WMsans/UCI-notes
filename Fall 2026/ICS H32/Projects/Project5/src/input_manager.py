from __future__ import annotations

from collections.abc import Callable, Iterable

import pygame


Action = Callable[[], None]


class InputManager:
    """Translates pygame input events into callbacks and key state."""

    def __init__(self):
        self._key_down_bindings: dict[int, list[Action]] = {}
        self._key_up_bindings: dict[int, list[Action]] = {}
        self._pressed: set[int] = set()

    def bind(self, key: int, action: Action) -> None:
        """Run `action` whenever `key` is pressed."""
        self._key_down_bindings.setdefault(key, []).append(action)

    def bind_release(self, key: int, action: Action) -> None:
        """Run `action` whenever `key` is released."""
        self._key_up_bindings.setdefault(key, []).append(action)

    def unbind(self, key: int, action: Action | None = None) -> None:
        """Remove a binding for `key`, or all of its bindings when `action` is None."""
        if action is None:
            self._key_down_bindings.pop(key, None)
            self._key_up_bindings.pop(key, None)
            return

        for bindings in (self._key_down_bindings, self._key_up_bindings):
            actions = bindings.get(key)

            if actions is not None and action in actions:
                actions.remove(action)

                if not actions:
                    del bindings[key]

    def is_pressed(self, key: int) -> bool:
        """Whether `key` is currently held down."""
        return key in self._pressed

    def process(self, events: Iterable[pygame.event.Event]) -> None:
        """Dispatch a sequence of pygame events."""
        for event in events:
            self.handle_event(event)

    def handle_event(self, event: pygame.event.Event) -> None:
        """Dispatch a single pygame input event."""
        if event.type == pygame.KEYDOWN:
            self._pressed.add(event.key)

            for action in list(self._key_down_bindings.get(event.key, ())):
                action()
        elif event.type == pygame.KEYUP:
            self._pressed.discard(event.key)

            for action in list(self._key_up_bindings.get(event.key, ())):
                action()
