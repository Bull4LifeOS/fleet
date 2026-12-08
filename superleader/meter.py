"""superleader.meter - read waste meters from an event log.

An event is a dict ``{"t": epoch, "agent": str, "kind": "start" | "end" | "idle" |
"row_done", "row": id or None}``, in time order. The meter turns that log into the
waste signals a lead reads instead of guessing: how long each agent sat idle, which
agents were busy without delivering a row, and a one-line summary per agent.
"""

import math
from collections.abc import Mapping
from numbers import Number


def _finite_number(value):
    """Return ``float(value)`` for a real number, else ``None``.

    Booleans are rejected even though ``bool`` subclasses ``int``: ``True``
    is not a timestamp or a ``now``. Non-finite values (NaN, infinities)
    are rejected too, since arithmetic on them would silently produce
    nonsense (a NaN idle total, for instance) instead of skipping the
    malformed event. Strings and other non-numbers are not numbers.
    """
    if isinstance(value, bool) or not isinstance(value, Number):
        return None
    try:
        number = float(value)
    except (TypeError, ValueError, OverflowError):
        return None
    return number if math.isfinite(number) else None


def _agent(event):
    """Return the event's agent, or ``None`` when it has no usable one.

    A missing agent (``None``) or an unhashable one (a list/dict from a
    damaged log line) cannot be a dict key or set member, so such events
    are skipped rather than crashing or inventing a ``None`` agent.
    Other hashable agents are kept as-is, matching existing behaviour.
    """
    agent = event.get("agent")
    if agent is None:
        return None
    try:
        hash(agent)
    except TypeError:
        return None
    return agent


def _events(events):
    """Return ``events`` as a list of event mappings, skipping junk.

    ``None``, a bare string/bytes/mapping (not a log), and non-iterables
    yield ``[]``; entries that are not mappings are skipped. Iteration
    stops (keeping events already collected) if the iterable itself
    raises: a producer failing mid-stream is a damaged log, not a reason
    for the meter to crash on a user's repository.
    """
    if events is None or isinstance(events, (str, bytes, bytearray, Mapping)):
        return []
    try:
        iterator = iter(events)
    except TypeError:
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

    For every ``"idle"`` event, measure the time to that agent's next ``"start"``
    event (in time order); an idle with no following start counts up to ``now``.
    Durations are summed per agent and converted to minutes.
    """
    events = _events(events)
    totals = {}
    for i, e in enumerate(events):
        if e.get("kind") != "idle":
            continue
        agent = e.get("agent")
        totals.setdefault(agent, 0.0)
        # next start for the same agent after this idle event
        end_t = None
        for j in range(i + 1, len(events)):
            other = events[j]
            if other.get("agent") == agent and other.get("kind") == "start":
                end_t = other.get("t")
                break
        if end_t is None:
            end_t = now
        t0 = e.get("t")
        duration = end_t - t0
        if duration < 0:
            duration = 0
        totals[agent] += duration / 60.0
    return totals


def busy_no_gain(events, now, hours=2):
    """Agents with ``start``/``end`` activity in the last ``hours`` hours but no
    ``row_done`` in that same window.

    Returns a sorted list of agent names.
    """
    events = _events(events)
    cutoff = now - hours * 3600
    activity = set()
    done = set()
    for e in events:
        t = e.get("t")
        if t is None or t < cutoff or t > now:
            continue
        agent = e.get("agent")
        kind = e.get("kind")
        if kind in ("start", "end"):
            activity.add(agent)
        elif kind == "row_done":
            done.add(agent)
    return _Agents(sorted(a for a in activity if a not in done))


def summary(events, now):
    """One line per agent: ``"agent: idle Xm, rows N"``, sorted by idle desc.

    ``X`` is the agent's idle minutes from :func:`idle_minutes`; ``N`` is the count
    of ``row_done`` events for that agent. Ties on idle break by agent name.
    """
    events = _events(events)
    idle = idle_minutes(events, now)
    rows = {}
    agents = set(idle)
    for e in events:
        agent = e.get("agent")
        agents.add(agent)
        if e.get("kind") == "row_done":
            rows[agent] = rows.get(agent, 0) + 1
    for a in agents:
        idle.setdefault(a, 0.0)
    lines = []
    for agent in sorted(agents, key=lambda a: (-idle.get(a, 0.0), str(a))):
        minutes = idle.get(agent, 0.0)
        text_minutes = format(minutes, "g")
        lines.append("%s: idle %sm, rows %d" % (agent, text_minutes, rows.get(agent, 0)))
    return lines
