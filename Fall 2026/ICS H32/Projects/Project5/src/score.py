from game_object import GameObject


POINTS_PER_JEWEL = 100


class Score(GameObject):
    """Tracks points, cleared jewels, and cascade chains."""

    def __init__(self, hud=None):
        super().__init__('Score')
        self.hud = hud
        self.points = 0
        self.jewels_cleared = 0
        self.chain = 0

    def reset(self) -> None:
        self.points = 0
        self.jewels_cleared = 0
        self.chain = 0
        self._refresh_hud()

    def record_clear(self, removed: int) -> int:
        """Award points for `removed` cleared jewels and advance the chain."""
        if removed <= 0:
            return 0

        self.chain += 1
        self.jewels_cleared += removed
        earned = removed * POINTS_PER_JEWEL * self.chain
        self.points += earned
        self._refresh_hud()
        return earned

    def reset_chain(self) -> None:
        """End the current cascade chain."""
        if self.chain == 0:
            return

        self.chain = 0
        self._refresh_hud()

    def _refresh_hud(self) -> None:
        if self.hud is None:
            return

        self.hud.set_text('score', f'SCORE {self.points}')
        self.hud.set_text('jewels', f'JEWELS {self.jewels_cleared}')
        self.hud.set_text('chain', f'CHAIN x{self.chain}')
        self.hud.set_visible('chain', self.chain > 1)
