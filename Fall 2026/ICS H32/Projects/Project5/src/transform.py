from __future__ import annotations


class Transform:
    """A local transform whose children inherit its world position and scale."""

    def __init__(self, position: tuple[float, float] = (0.0, 0.0), rotation: float = 0.0,
                 scale: tuple[float, float] = (1.0, 1.0),
                 parent: Transform | None = None):
        self.position = position
        self.rotation = rotation
        self.scale = scale
        self.parent: Transform | None = None
        self.children: list[Transform] = []
        self.owner = None

        if parent is not None:
            self.set_parent(parent)

    def set_parent(self, parent: Transform | None) -> None:
        if self.parent is not None:
            self.parent.children.remove(self)

        self.parent = parent

        if parent is not None:
            parent.children.append(self)

    @property
    def world_position(self) -> tuple[float, float]:
        if self.parent is None:
            return self.position

        x, y = self.parent.world_position
        scale_x, scale_y = self.parent.world_scale

        return x + self.position[0] * scale_x, y + self.position[1] * scale_y

    @property
    def world_rotation(self) -> float:
        if self.parent is None:
            return self.rotation

        return self.rotation + self.parent.world_rotation

    @property
    def world_scale(self) -> tuple[float, float]:
        if self.parent is None:
            return self.scale

        scale_x, scale_y = self.parent.world_scale

        return self.scale[0] * scale_x, self.scale[1] * scale_y
