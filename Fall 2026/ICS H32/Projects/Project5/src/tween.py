from __future__ import annotations

from collections.abc import Callable, Generator


BURST_PERIOD = 0.5      # seconds between scale bursts
BURST_AMOUNT = 0.06     # how much bigger each part gets
BURST_SETTLE = 0.25     # seconds the pop takes to ease back to 1


def ease_out_cubic(progress: float) -> float:
    """Snap at the start, slow at the end."""
    return 1.0 - (1.0 - progress) ** 3


class Tween:
    """Advances one coroutine, handing it the seconds that passed since the last frame."""

    def __init__(self, coroutine: Generator[None, float, None]):
        self.coroutine = coroutine
        self.finished = False
        next(coroutine)     # run up to the first yield, so it is ready for seconds

    def update(self, seconds: float) -> None:
        if self.finished:
            return

        try:
            self.coroutine.send(seconds)
        except StopIteration:
            self.finished = True


def scale_burst(set_scale: Callable[[float], None], period: float = BURST_PERIOD,
                amount: float = BURST_AMOUNT,
                settle: float = BURST_SETTLE) -> Generator[None, float, None]:
    """Pop every scale up by `amount`, then ease it back, every `period` seconds."""
    elapsed = 0.0
    seconds = yield

    while True:
        elapsed += seconds
        pop = max(0.0, 1.0 - elapsed % period / settle)
        set_scale(1.0 + amount * ease_out_cubic(pop))
        seconds = yield
