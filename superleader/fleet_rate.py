"""superleader.fleet_rate - true rows-landed-per-hour over a time window.

The fleet report's ``rows_landed_per_hour`` field is a raw count of
``row_done`` events, so a lead cannot tell whether the fleet landed two rows
in an hour or in a week. This module computes the real rate: how many
``row_done`` events fall inside a chosen window ``[now - hours, now]``
(inclusive at both ends), divided by ``hours`` -- overall, and per agent.
Bad input (an empty log, a non-positive window, a bad ``now``, or events
with missing/boolean/non-numeric timestamps) yields ``0.0`` / ``{}`` rather
than raising, so a report built on a damaged log still renders.
"""

import math
import os

try:
    from . import events as _events_mod
except ImportError:  # pragma: no cover - direct module import
    try:
        import events as _events_mod
    except ImportError:
        _events_mod = None

__all__ = ["landed_per_hour", "per_agent"]


def _finite_number(value):
    """Return ``float(value)`` for a real ``int``/``float``, else ``None``.

    Booleans are rejected even though ``bool`` subclasses ``int``: ``True``
    is not a timestamp, a ``now``, or a window length. Non-finite values
    (NaN, infinities) are rejected too, since window arithmetic on them
    would silently produce nonsense.
    """
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        return None
    try:
        number = float(value)
    except Exception:  # noqa: BLE001 - a broken __float__ is not a number
        return None
    return number if math.isfinite(number) else None


def _agent_sort_key(agent):
    """Return a sortable string for ``agent`` without ever raising.

    Agents are normally names, but per-agent results keep whatever
    hashable value the log carried; a value whose ``__str__`` raises
    must not crash a report, so it sorts as an empty name.
    """
    try:
        return str(agent)
    except Exception:  # noqa: BLE001 - sorting must not crash the report
        return ""


def _load_events(events):
    """Return ``events`` as a list, reading a path through ``events.read``.

    ``events`` may be a list (or any iterable) of event dicts, a string or
    path-like path to a JSONL log as written by :mod:`superleader.events`,
    or ``None``. Anything unreadable is treated as an empty log.
    """
    if events is None:
        return []
    if isinstance(events, (str, os.PathLike)):
        if _events_mod is None or not hasattr(_events_mod, "read"):
            return []
        try:
            return list(_events_mod.read(events) or [])
        except Exception:  # noqa: BLE001 - a damaged log is an empty log here
            return []
    try:
        return list(events)
    except Exception:  # noqa: BLE001 - a damaged log is an empty log here
        return []


def _window_counts(events, now, hours):
    """Count in-window ``row_done`` events per agent, or ``None`` if invalid.

    Validation is shared by both public functions so they can never
    disagree: a bad ``now`` or a non-positive/bad ``hours`` makes the whole
    window invalid. Returns ``(counts_by_agent, total, hours)`` where
    agents with no landed row in the window are absent from the dict, and
    ``hours`` is the already-validated float window length -- callers
    must divide by it rather than converting ``hours`` a second time,
    which a hostile numeric subclass could make inconsistent.
    Damaged events and agents (accessors, hashing, or equality raising)
    are skipped rather than crashing the report; a landed row whose
    agent cannot be used still counts toward ``total``.
    """
    now_f = _finite_number(now)
    hours_f = _finite_number(hours)
    if now_f is None or hours_f is None or hours_f <= 0:
        return None

    start = now_f - hours_f * 3600.0
    counts = {}
    total = 0
    for event in _load_events(events):
        try:
            if not isinstance(event, dict) or event.get("kind") != "row_done":
                continue
            t = _finite_number(event.get("t"))
            if t is None or t < start or t > now_f:
                continue
        except Exception:  # noqa: BLE001 - a damaged event is skipped
            continue
        total += 1
        try:
            agent = event.get("agent")
        except Exception:  # noqa: BLE001 - counts in total, no agent entry
            continue
        if agent is None:
            continue
        try:
            counts[agent] = counts.get(agent, 0) + 1
        except Exception:  # noqa: BLE001 - unhashable/evil agent: total only
            continue
    return counts, total, hours_f


def landed_per_hour(events, now, hours=2):
    """Rows landed per hour over the window ending at ``now``.

    Counts ``row_done`` events whose ``t`` lies in
    ``[now - hours*3600, now]`` (both ends included) and divides by
    ``hours``. ``events`` may be a list of events or a path read through
    :func:`superleader.events.read`. Events with a missing, boolean, or
    non-numeric ``t`` are ignored. An empty log, a non-positive window,
    or a bad ``now`` returns ``0.0``.
    """
    result = _window_counts(events, now, hours)
    if result is None:
        return 0.0
    _, total, hours_f = result
    return total / hours_f


def per_agent(events, now, hours=2):
    """Rows landed per hour per agent over the window ending at ``now``.

    Like :func:`landed_per_hour`, but returns a dict mapping each agent
    with at least one in-window ``row_done`` to that agent's rate
    (their landed count divided by ``hours``). Agents with no landed row
    in the window are omitted. Invalid input as described there returns
    ``{}``.
    """
    result = _window_counts(events, now, hours)
    if result is None:
        return {}
    counts, _, hours_f = result
    return {
        agent: counts[agent] / hours_f
        for agent in sorted(counts, key=_agent_sort_key)
    }
