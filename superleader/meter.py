"""superleader.meter - read waste meters from an event log.

An event is a dict ``{"t": epoch, "agent": str, "kind": "start" | "end" | "idle" |
"row_done", "row": id or None}``, in time order. The meter turns that log into the
waste signals a lead reads instead of guessing: how long each agent sat idle, which
agents were busy without delivering a row, and a one-line summary per agent.
"""

import math
import os
from collections.abc import Mapping
from numbers import Number

try:
    from . import events as _events_mod
except ImportError:  # pragma: no cover - direct module import
    try:
        import events as _events_mod
    except ImportError:
        _events_mod = None


def _finite_number(value):
    """Return ``float(value)`` for a real number, else ``None``.

    Booleans are rejected even though ``bool`` subclasses ``int``: ``True``
    is not a timestamp or a ``now``. Non-finite values (NaN, infinities)
    are rejected too, since arithmetic on them would silently produce
    nonsense (a NaN idle total, for instance) instead of skipping the
    malformed event. Strings and other non-numbers are not numbers.
    A broken ``__float__`` is also not a number, so it cannot crash a pass.
    """
    if isinstance(value, bool) or not isinstance(value, Number):
        return None
    try:
        number = float(value)
    except Exception:  # noqa: BLE001 - a broken __float__ is not a number
        return None
    return number if math.isfinite(number) else None


def _field(event, key, default=None):
    """Return one event field, or ``default`` when the record is damaged.

    A mapping read from a damaged log can raise on ``get``; such a record
    is skipped rather than aborting the whole meter pass.
    """
    try:
        return event.get(key, default)
    except Exception:  # noqa: BLE001 - one bad record must not abort the pass
        return default


def _agent(event):
    """Return the event's agent, or ``None`` when it has no usable one.

    A missing agent (``None``) or an unhashable one (a list/dict from a
    damaged log line) cannot be a dict key or set member, so such events
    are skipped rather than crashing or inventing a ``None`` agent.
    A hash that raises for any reason is treated the same way.
    """
    agent = _field(event, "agent")
    if agent is None:
        return None
    try:
        hash(agent)
    except Exception:  # noqa: BLE001 - unhashable or broken agent
        return None
    return agent


def _agent_text(agent):
    """Return a printable agent name without letting a broken ``__str__`` raise."""
    try:
        return str(agent)
    except Exception:  # noqa: BLE001 - a label must not crash a report
        return "<agent>"


def _events(events):
    """Return ``events`` as a list of event mappings, skipping junk.

    ``events`` may be a list/iterable of events, ``None``, or a path to a
    JSONL usage log. Missing, empty and non-JSON files read as ``[]`` (via
    :func:`superleader.events.read`, which skips malformed lines); a bare
    mapping is a single record, not a log, and also yields ``[]``. Entries
    that are not mappings are skipped. Iteration stops (keeping events
    already collected) if the iterable itself raises: a producer failing
    mid-stream is a damaged log, not a reason for the meter to crash on a
    user's repository.
    """
    if events is None or isinstance(events, Mapping):
        return []
    if isinstance(events, (str, bytes, bytearray, os.PathLike)):
        if _events_mod is None:
            return []
        try:
            loaded = list(_events_mod.read(events))
        except Exception:  # noqa: BLE001 - unreadable usage log is an empty log
            return []
        return [event for event in loaded if isinstance(event, Mapping)]
    try:
        iterator = iter(events)
    except Exception:  # noqa: BLE001 - not an iterable log
        return []
    out = []
    while True:
        try:
            event = next(iterator)
        except StopIteration:
            break
        except Exception:  # noqa: BLE001 - a failed producer ends the log here
            break
        if isinstance(event, Mapping):
            out.append(event)
    return out


class _Agents(list):
    """A list of agent names that also compares equal to a set of names."""

    def __eq__(self, other):
        if isinstance(other, (set, frozenset)):
            return set(self) == set(other)
        if isinstance(other, (list, tuple)):
            return list(self) == list(other)
        return NotImplemented

    def __ne__(self, other):
        result = self.__eq__(other)
        if result is NotImplemented:
            return NotImplemented
        return not result

    def add(self, item):
        if item not in self:
            self.append(item)


def idle_minutes(events, now):
    """Minutes each agent spent idle.

    For every ``"idle"`` event, measure the time to that agent's next
    ``"start"`` event (in time order); an idle with no following start counts
    up to ``now``. Durations are summed per agent and converted to minutes.
    Records with a missing, non-numeric or non-finite ``t`` or agent are
    skipped, as is an open idle when ``now`` is not a usable number, so one
    bad record never aborts the pass.
    """
    events = _events(events)
    now_value = _finite_number(now)
    totals = {}
    for i, e in enumerate(events):
        if _field(e, "kind") != "idle":
            continue
        agent = _agent(e)
        if agent is None:
            continue
        t0 = _finite_number(_field(e, "t"))
        if t0 is None:
            continue
        # next usable start for the same agent after this idle event
        end_t = None
        for j in range(i + 1, len(events)):
            other = events[j]
            if _field(other, "kind") != "start":
                continue
            try:
                same_agent = _agent(other) == agent
            except Exception:  # noqa: BLE001 - broken equality is not a match
                same_agent = False
            if not same_agent:
                continue
            candidate = _finite_number(_field(other, "t"))
            if candidate is None:
                continue  # skip the damaged start, keep looking
            end_t = candidate
            break
        if end_t is None:
            end_t = now_value
        if end_t is None:
            continue  # an open idle cannot be measured against a bad now
        duration = end_t - t0
        if not math.isfinite(duration):
            continue  # out-of-range difference, not a usable duration
        if duration < 0:
            duration = 0.0
        minutes = duration / 60.0
        try:
            total = totals.get(agent, 0.0) + minutes
            if not math.isfinite(total):
                continue
            totals[agent] = total
        except Exception:  # noqa: BLE001 - damaged agent cannot be a key
            continue
    return totals


def busy_no_gain(events, now, hours=2):
    """Agents with ``start``/``end`` activity in the last ``hours`` hours but no
    ``row_done`` in that same window.

    Returns a sorted list of agent names. A bad ``now`` means no usable
    window, hence ``[]``. A missing, non-numeric, non-finite or non-positive
    ``hours`` falls back to the documented 2-hour default, and records with
    an unusable ``t`` or agent are skipped instead of raising.
    """
    events = _events(events)
    now_value = _finite_number(now)
    if now_value is None:
        return _Agents()
    hours_value = _finite_number(hours)
    if hours_value is None or hours_value <= 0:
        hours_value = 2.0
    window = hours_value * 3600.0
    if not math.isfinite(window):
        window = 2.0 * 3600.0  # out-of-range window, use the default
    cutoff = now_value - window
    activity = set()
    done = set()
    for e in events:
        t = _finite_number(_field(e, "t"))
        if t is None or t < cutoff or t > now_value:
            continue
        agent = _agent(e)
        if agent is None:
            continue
        kind = _field(e, "kind")
        try:
            if kind in ("start", "end"):
                activity.add(agent)
            elif kind == "row_done":
                done.add(agent)
        except Exception:  # noqa: BLE001 - unusable agent is skipped
            continue
    out = []
    for agent in activity:
        try:
            if agent not in done:
                out.append(agent)
        except Exception:  # noqa: BLE001 - broken equality is not a match
            continue
    out.sort(key=_agent_text)
    return _Agents(out)


def summary(events, now):
    """One line per agent: ``"agent: idle Xm, rows N"``, sorted by idle desc.

    ``X`` is the agent's idle minutes from :func:`idle_minutes`; ``N`` is the count
    of ``row_done`` events for that agent. Ties on idle break by agent name.
    Malformed records and unusable agents are skipped, and a broken agent
    label or comparison cannot crash the summary.
    """
    events = _events(events)
    idle = idle_minutes(events, now)
    rows = {}
    agents = set(idle)
    for e in events:
        agent = _agent(e)
        if agent is None:
            continue
        try:
            agents.add(agent)
            if _field(e, "kind") == "row_done":
                rows[agent] = rows.get(agent, 0) + 1
        except Exception:  # noqa: BLE001 - one bad agent cannot sink the report
            continue
    for a in list(agents):
        try:
            idle.setdefault(a, 0.0)
        except Exception:  # noqa: BLE001 - damaged agent cannot be measured
            continue

    def _idle_for(agent):
        try:
            return idle.get(agent, 0.0)
        except Exception:  # noqa: BLE001 - broken equality is no reading
            return 0.0

    def _rows_for(agent):
        try:
            return rows.get(agent, 0)
        except Exception:  # noqa: BLE001 - broken equality is no count
            return 0

    def _sort_key(agent):
        try:
            minutes = -float(_idle_for(agent))
        except Exception:  # noqa: BLE001 - broken reading sorts as zero
            minutes = 0.0
        if not math.isfinite(minutes):
            minutes = 0.0
        return (minutes, _agent_text(agent))

    lines = []
    for agent in sorted(agents, key=_sort_key):
        minutes = _idle_for(agent)
        text_minutes = format(minutes, "g")
        lines.append("%s: idle %sm, rows %d" % (_agent_text(agent), text_minutes, _rows_for(agent)))
    return lines
