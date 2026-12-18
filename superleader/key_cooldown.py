"""Scope cooldowns to exact keys and restore them only after a live probe.

This implements the ``Take first`` mechanism in ``docs/research/sl-q10.md``.
Transient failures cool one exact ``(key, model id)`` pair, while hard failures
and failed restore probes cool only that key across its model ids. A cooling
entry never becomes ready merely because its window elapsed: it first becomes
probe-due, and only ``probe_ok`` restores it. This prevents both family-wide
blacklisting and wall-clock restoration of a key that still cannot answer.

The caller owns every cooldown record in a plain dictionary, so independent
routers cannot leak health state into one another. Windows always come from the
caller; a failed probe reuses the window already recorded for that pair or key.
The module performs no I/O or network calls and leaves in-call retry backoff to
``superleader.retry``. Its measure is :func:`counters`: cooled pairs, probes run,
restores, and probe failures; :func:`reset_counters` starts a new window.
"""

__all__ = [
    "classify",
    "counters",
    "fail",
    "order",
    "probe_due",
    "probe_fail",
    "probe_ok",
    "ready",
    "reset_counters",
]

_COUNTER_NAMES = ("cooled_pairs", "probes_run", "restores", "probe_failures")
_COUNTERS = {name: 0 for name in _COUNTER_NAMES}


def counters():
    """Return an independent counter snapshot so recovery events stay measurable."""
    return {name: _COUNTERS[name] for name in _COUNTER_NAMES}


def reset_counters():
    """Zero only the measurement window, preserving every caller-owned cooldown."""
    for name in _COUNTER_NAMES:
        _COUNTERS[name] = 0


def classify(status=None, exc=None):
    """Return the failure class that selects pair-scoped or key-scoped cooldown.

    Rate limits, request timeouts, and timeout/connection exceptions are
    transient; authentication and missing-route responses are hard. Every other
    status or exception returns ``None`` so callers do not invent a cooldown for
    an unrelated application error.
    """
    if status in (429, 408):
        return "transient"
    if status in (401, 404):
        return "hard"
    if isinstance(exc, (TimeoutError, ConnectionError)):
        return "transient"
    return None


def _hard_cool(store, key, now, window):
    """Replace one key's pair records with a hard record to avoid mixed verdicts."""
    pairs = store.setdefault("pairs", {})
    for pair in [pair for pair in pairs if pair[0] == key]:
        del pairs[pair]
    store.setdefault("hard_keys", {})[key] = {
        "until": now + window,
        "window": window,
    }


def fail(store, key, model, kind, now, window):
    """Record one classified failure using only the caller-supplied time window.

    ``transient`` state is keyed by the exact pair; ``hard`` state replaces all
    pair state for that one key. Other classes make no state change because
    :func:`classify` deliberately returns ``None`` for errors it does not know.
    """
    if kind not in ("transient", "hard"):
        return
    if kind == "hard":
        _hard_cool(store, key, now, window)
    else:
        store.setdefault("pairs", {})[(key, model)] = {
            "until": now + window,
            "window": window,
        }
        store.setdefault("hard_keys", {})
    _COUNTERS["cooled_pairs"] += 1


def ready(store, key, model, now):
    """Return whether a pair may take work, never treating elapsed time as health.

    ``now`` is part of the common routing interface but is intentionally not an
    expiry check: an absent record is ready, while every cooling record requires
    a successful probe first.
    """
    pair_cooling = (key, model) in store.get("pairs", {})
    key_cooling = key in store.get("hard_keys", {})
    return not pair_cooling and not key_cooling


def probe_due(store, key, model, now):
    """Return whether all records blocking this pair permit one restore probe.

    The closed ``now >= until`` boundary makes the probe available as soon as its
    caller-set window has elapsed. Polling is side-effect free and therefore is
    not counted as running a probe.
    """
    records = []
    pair = store.get("pairs", {}).get((key, model))
    hard = store.get("hard_keys", {}).get(key)
    if pair is not None:
        records.append(pair)
    if hard is not None:
        records.append(hard)
    return bool(records) and all(now >= record["until"] for record in records)


def probe_ok(store, key, model, now):
    """Restore a successfully probed key immediately and count the live recovery.

    Removing both the exact pair and its hard-key record makes success visible to
    routing at the same ``now``; ``now`` otherwise needs no stored timestamp.
    """
    store.get("pairs", {}).pop((key, model), None)
    store.get("hard_keys", {}).pop(key, None)
    _COUNTERS["probes_run"] += 1
    _COUNTERS["restores"] += 1


def probe_fail(store, key, model, now):
    """Reapply the recorded window as a hard cooldown after a failed live probe.

    Reusing the previous caller-set window avoids introducing a module-owned
    quota. The exact pair and any hard-key record supply that window; probing an
    uncooled pair has no cooldown state to change but still records the outcome.
    """
    pair = store.get("pairs", {}).get((key, model))
    hard = store.get("hard_keys", {}).get(key)
    record = hard if hard is not None else pair
    if record is not None:
        _hard_cool(store, key, now, record["window"])
        _COUNTERS["cooled_pairs"] += 1
    _COUNTERS["probes_run"] += 1
    _COUNTERS["probe_failures"] += 1


def order(store, keys, model, now):
    """Rank exact key candidates as ready, probe-due, then still cooling.

    Python's stable sort preserves the caller's quality order within each health
    class, so recovery cannot silently replace the strongest verified candidate.
    """
    def health_rank(key):
        """Map one exact key to its routing class without changing its state."""
        if ready(store, key, model, now):
            return 0
        if probe_due(store, key, model, now):
            return 1
        return 2

    return sorted(keys, key=health_rank)
