"""superleader.pace - say whether a weekly usage allowance is spent too fast, too slow or on pace."""

import math


TWO_HOURS = 2 * 60 * 60
TWENTY_MIN = 20 * 60


def _number(value, fallback):
    """Return ``value`` as a finite float, else ``fallback``.

    Why: percents, hours and timestamps arrive from files, JSON and CLIs as
    strings, ``None``, NaN or objects ``float`` cannot handle, and arithmetic
    on those used to crash or silently yield a NaN verdict. Booleans are
    rejected too: ``True`` is a flag, not a percent. Numeric strings such as
    ``"50"`` are coerced, as elsewhere in the kit.
    """
    if value is None or isinstance(value, bool):
        return fallback
    try:
        number = float(value)
    except Exception:
        return fallback
    return number if math.isfinite(number) else fallback


def _readings(history):
    """Return the readings collected from ``history`` without raising.

    Why: a lead may hand us a non-iterable or a generator backed by a file
    that fails mid-stream; strings and bytes are not readings at all, and
    readings gathered before a failure are still worth using.
    """
    if history is None or isinstance(history, (str, bytes)):
        return []
    out = []
    try:
        for reading in history:
            out.append(reading)
    except Exception:
        pass
    return out


def _new_history(readings):
    out = []
    high = None
    for reading in (readings or []):
        if not isinstance(reading, (tuple, list)) or len(reading) < 2:
            continue
        ts = _number(reading[0], None)
        pct = _number(reading[1], None)
        if ts is None or pct is None:
            continue
        if high is not None and pct <= high - 50:
            out = []
            high = None
            continue
        out.append((ts, pct))
        if high is None or pct > high:
            high = pct
    return out


def _actual_rate(history):
    if not history:
        return None
    last_ts = history[-1][0]
    cutoff = last_ts - TWO_HOURS
    window = [(ts, pct) for (ts, pct) in history if ts >= cutoff]
    if len(window) < 2:
        return None
    first_ts, first_pct = window[0]
    last_ts2, last_pct = window[-1]
    if last_ts2 - first_ts < TWENTY_MIN:
        return None
    hours = (last_ts2 - first_ts) / 3600.0
    if hours == 0 or not math.isfinite(hours):
        return None
    return (last_pct - first_pct) / hours


def pace(used_pct, hours_left, history, stop_pct=97.0, bonus_pct=0.0):
    used_pct = _number(used_pct, 0.0)
    stop_pct = _number(stop_pct, 0.0)
    bonus_pct = _number(bonus_pct, 0.0)
    hours_left = _number(hours_left, 0.0)
    if hours_left < 0:
        hours_left = 0.0
    left = max(0.0, stop_pct - used_pct) + bonus_pct
    if left < 0:
        left = 0.0
    if not hours_left:
        target = float('inf') if left > 0 else 0.0
    else:
        target = left / hours_left

    readings = _readings(history)
    fresh = _new_history(readings)
    actual = _actual_rate(fresh)

    if left == 0:
        verdict = "DONE"
    elif actual is None:
        verdict = "NO PACE YET"
    elif actual < 0.7 * target:
        verdict = "SLOW"
    elif actual > 1.3 * target:
        verdict = "FAST"
    else:
        verdict = "ON PACE"

    return {
        "left_pct": left,
        "target_pct_h": target,
        "actual_pct_h": actual,
        "verdict": verdict,
    }
