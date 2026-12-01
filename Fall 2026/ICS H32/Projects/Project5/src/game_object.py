from __future__ import annotations

from transform import Transform


class GameObject:
    """Something in a scene, with a transform and lifecycle hooks to override."""

    def __init__(self, name: str = 'GameObject', layer: int = 0):
        self.name = name
        self.layer = layer       # renderers are drawn from the lowest layer up
        self.transform = Transform()
        self.transform.owner = self
        self.active = True
        self._started = False

    def start(self) -> None:
        """Called once, before the first update."""

    def update(self, seconds: float) -> None:
        """Called once per frame while the object is active."""

    def on_enable(self) -> None:
        """Called when the object becomes active."""

    def on_disable(self) -> None:
        """Called when the object becomes inactive."""

    def add_child(self, child: GameObject) -> GameObject:
        child.transform.set_parent(self.transform)
        return child

    @property
    def children(self) -> list[GameObject]:
        return [transform.owner for transform in self.transform.children
                if transform.owner is not None]

    def set_active(self, active: bool) -> None:
        if active == self.active:
            return

        self.active = active

        if active:
            self.on_enable()
        else:
            self.on_disable()

    def start_tree(self) -> None:
        if not self._started:
            self._started = True
            self.start()

        for child in self.children:
            child.start_tree()

    def update_tree(self, seconds: float) -> None:
        if not self.active:
            return

        self.update(seconds)

        for child in self.children:
            child.update_tree(seconds)
