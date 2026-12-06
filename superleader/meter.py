"""superleader.meter - read waste meters from an event log.

An event is a dict ``{"t": epoch, "agent": str, "kind": "start" | "end" | "idle" |
"row_done", "row": id or None}``, in time order. The meter turns that log into the
waste signals a lead reads instead of guessing: how long each agent sat idle, which
agents were busy without delivering a row, and a one-line summary per agent.
"""


def _events(events):
    return list(events or [])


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
