"""superleader.pace - say whether a weekly usage allowance is spent too fast, too slow or on pace."""


TWO_HOURS = 2 * 60 * 60
TWENTY_MIN = 20 * 60


def _new_history(readings):
    out = []
    high = None
    for reading in (readings or []):
        if not isinstance(reading, (tuple, list)) or len(reading) < 2:
            continue
        ts, pct = reading[0], reading[1]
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
    if hours == 0:
        return None
    return (last_pct - first_pct) / hours


def pace(used_pct, hours_left, history, stop_pct=97.0, bonus_pct=0.0):
    if used_pct is None:
        used_pct = 0.0
    if stop_pct is None:
        stop_pct = 0.0
    if bonus_pct is None:
        bonus_pct = 0.0
    if hours_left is None:
        hours_left = 0
    left = max(0, stop_pct - used_pct) + bonus_pct
    if not hours_left:
        target = float('inf') if left > 0 else 0.0
    else:
        target = left / hours_left

    readings = list(history or [])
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
