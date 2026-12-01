from collections.abc import Callable, Generator


BURST_PERIOD = 0.5     
BURST_AMOUNT = 0.06    
BURST_SETTLE = 0.25    

SLIDE_TIME = 0.15      
SLIDE_LEAN = 1.70158   


def ease_out_cubic(progress: float) -> float:
    return 1.0 - (1.0 - progress) ** 3


def ease_out_back(progress: float) -> float:
    return 1.0 + (SLIDE_LEAN + 1.0) * (progress - 1.0) ** 3 + SLIDE_LEAN * (progress - 1.0) ** 2


_playing: dict[object, Generator[None, float, None]] = {}


def update(seconds: float) -> None:
    for key, tween in list(_playing.items()):
        try:
            tween.send(seconds)
        except StopIteration:
            if _playing.get(key) is tween:
                del _playing[key]


def slide_to(transform, target: tuple[float, float],
             duration: float = SLIDE_TIME) -> None:
    _start(transform, _slide(transform, target, duration))


def is_sliding(transform) -> bool:
    return transform in _playing


def scale_burst(set_scale: Callable[[float], None], period: float = BURST_PERIOD,
                amount: float = BURST_AMOUNT,
                settle: float = BURST_SETTLE) -> None:
    _start(set_scale, _burst(set_scale, period, amount, settle))


def stop(key: object) -> None:
    tween = _playing.pop(key, None)

    if tween is not None:
        tween.close()


def _start(key: object, tween: Generator[None, float, None]) -> None:
    stop(key)
    next(tween)
    _playing[key] = tween


def _slide(transform, target: tuple[float, float],
           duration: float) -> Generator[None, float, None]:
    start_x, start_y = transform.position
    target_x, target_y = target
    elapsed = 0.0
    seconds = yield

    while True:
        elapsed = min(elapsed + seconds, duration)

        if elapsed >= duration:
            transform.position = target      # land exactly on it, no float drift
            return

        progress = ease_out_back(elapsed / duration)
        transform.position = (start_x + (target_x - start_x) * progress,
                              start_y + (target_y - start_y) * progress)
        seconds = yield


def _burst(set_scale: Callable[[float], None], period: float, amount: float,
           settle: float) -> Generator[None, float, None]:
    elapsed = 0.0
    seconds = yield

    while True:
        elapsed += seconds
        pop = max(0.0, 1.0 - elapsed % period / settle)
        set_scale(1.0 + amount * ease_out_cubic(pop))
        seconds = yield
