from art import BLACK, BLUSH, LILAC, PERIWINKLE, ROSE, WHITE, Color
from game_object import GameObject
from hud_text import HudText
from tween import scale_burst


PANEL_DITHER = 3


class Hud(GameObject):
    """The panel of text drawn beside the field."""

    def __init__(self):
        super().__init__('HUD')
        self.elements: dict[str, HudText] = {
            'title': HudText('COLUMNS', size=22, color=ROSE),
            'score': HudText('SCORE 0', size=20, color=WHITE),
            'jewels': HudText('JEWELS 0', size=16, color=LILAC),
            'chain': HudText('', size=16, color=BLUSH, visible=False),
            'next': HudText('NEXT', size=18, color=ROSE),
            'status': HudText('GAME OVER', size=32, color=BLUSH, visible=False),
            'keys1': HudText('left / right  move', size=16, color=PERIWINKLE),
            'keys2': HudText('space  rotate', size=16, color=PERIWINKLE),
        }
        self.panel: tuple[int, int, int, int] | None = None
        self.scale = 1.0
        self.panel_color: Color = BLACK
        self.panel_speckle: Color = PERIWINKLE
        self.panel_dither = PANEL_DITHER
        scale_burst(self.set_scale)

    def __getitem__(self, name: str) -> HudText:
        return self.elements[name]

    def set_text(self, name: str, text: str) -> None:
        self.elements[name].text = text

    def set_visible(self, name: str, visible: bool) -> None:
        self.elements[name].visible = visible

    def set_position(self, name: str, position: tuple[float, float]) -> None:
        self.elements[name].position = position

    def set_scale(self, scale: float) -> None:
        """Grow the panel and every line of text about its own centre."""
        self.scale = scale

        for element in self.elements.values():
            element.scale = scale

    def layout(self, width: int, height: int, field_width: float) -> None:
        """Put the panel on the right of the field and spread the text over it."""
        panel_width = max(width - field_width, 0)
        panel_center = field_width + panel_width / 2
        field_center = field_width / 2

        self.panel = (round(field_width), 0, round(panel_width), round(height))
        self.set_position('title', (panel_center, 34))
        self.set_position('score', (panel_center, 74))
        self.set_position('jewels', (panel_center, 102))
        self.set_position('chain', (panel_center, 128))
        self.set_position('next', (panel_center, 174))
        self.set_position('keys1', (field_center, height - 42))
        self.set_position('keys2', (field_center, height - 18))
        self.set_position('status', (field_center, height / 2 - 90))
