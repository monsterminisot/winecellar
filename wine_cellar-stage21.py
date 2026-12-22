# === Stage 21: Прогноз сроков ===
# Project: WineCellar
import math
from datetime import date, timedelta

DEFAULT_WINDOW = 12


def _days_left(reference: date) -> int:
    return (reference - date.today()).days


def _parse_date(value) -> date | None:
    if isinstance(value, date):
        return value
    if isinstance(value, str):
        try:
            return date.fromisoformat(value.strip())
        except ValueError:
            return None
    return None


def predict_wine_windows(bottle, reference: date | None = None) -> list[tuple[date, date]]:
    """Прогноз ближайших сроков бутылки на основе предыдущих интервалов.

    Если доступны прошлые окна употребления, берётся их средняя длина,
    и из неё последовательно выстраиваются ближайшие окна. Если история
    отсутствует, строится единое окно длиной DEFAULT_WINDOW дней.
    """
    reference = date.today() if reference is None else reference
    windows = []
    if hasattr(bottle, "consumption_windows") and bottle.consumption_windows:
        history = [_parse_date(w) for w in bottle.consumption_windows]
        history = [d for d in history if d]
        if history:
            span = max(h for h in history) - min(h for h in history)
            length = max(DEFAULT_WINDOW, int(round(span)) + 1) if span > 0 else DEFAULT_WINDOW
            cursor = reference
            while _days_left(cursor) >= 0 and len(windows) < DEFAULT_WINDOW:
                start = cursor
                end = min(cursor + length, reference + timedelta(days=DEFAULT_WINDOW))
                if end <= start:
                    break
                windows.append((start, end))
                cursor = end + timedelta(days=1)
    else:
        start = min(reference, date.today())
        end = start + timedelta(days=DEFAULT_WINDOW)
        windows.append((start, end))
    return windows


def average_window_length(bottle) -> float:
    history = [_parse_date(w) for w in getattr(bottle, "consumption_windows", [])]
    history = [d for d in history if d]
    if len(history) < 2:
        return float(DEFAULT_WINDOW)
    spans = [(max(history[i:i + 2]) - min(history[i:i + 2])).days for i in range(len(history) - 1)]
    return sum(spans) / len(spans)
