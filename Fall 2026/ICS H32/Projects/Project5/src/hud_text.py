from __future__ import annotations

from dataclasses import dataclass

from art import WHITE, Color


@dataclass
class HudText:
    """One line of text, anchored at `position`."""

    text: str = ''
    position: tuple[float, float] = (0.0, 0.0)
    size: int = 20
    color: Color = WHITE
    align: str = 'center'
    visible: bool = True
    scale: float = 1.0
