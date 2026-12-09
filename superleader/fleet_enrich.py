"""superleader.fleet_enrich - one fleet report with the four missing slices.

``fleet_data.collect`` counts ``row_done`` events raw, so its
``rows_landed_per_hour`` says nothing about when those rows landed.
``fleet_rate``, ``fleet_waiting``, ``fleet_aging`` and ``fleet_orphans`` each
compute one true slice, but no report path calls them; a lead reading the
report therefore misses the windowed rate, who is waiting with which branch,
what is overdue and what nobody can own. This module joins those four slices
onto the collected report in one pure function and renders them as markdown.

Standard library only; no network and no I/O beyond what ``collect`` does.
"""

import math

try:
    from . import fleet_aging, fleet_data, fleet_orphans, fleet_rate, fleet_waiting
except ImportError:  # pragma: no cover - direct module import
    import fleet_aging, fleet_data, fleet_orphans, fleet_rate, fleet_waiting


__all__ = ["enrich", "render_sections", "SECTION_HEADINGS"]


SECTION_HEADINGS = (
    "## Landed per hour",
    "## Landed per hour per agent",
    "## Waiting on the lead",
    "## Overdue rows",
    "## Orphan rows",
    "## Busy without landing",
)


def enrich(rows=None, events=None, now=None, agents=None, hours=2):
    """Collect a fleet report and add the true rate, waits, overdue and orphans.

    ``rows``, ``events``, ``now``, ``agents`` and ``hours`` mean exactly what
    they mean for :func:`superleader.fleet_data.collect`, including its
    resolution of ``now`` (latest event time, else 0) and its coercion of a
    bad ``hours`` to the two-hour default. The returned dict is the collected
    report with:

    * ``rows_landed_per_hour`` (and its alias ``landed_per_hour``) replaced by
      :func:`superleader.fleet_rate.landed_per_hour` over the window ending at
      the resolved ``now``; ``rows_landed_total`` keeps the raw count.
    * ``landed_per_agent`` from :func:`superleader.fleet_rate.per_agent`.
    * ``lead_wait_details`` from :func:`superleader.fleet_waiting.waiting`.
    * ``overdue_rows`` from :func:`superleader.fleet_aging.overdue`.
    * ``orphans`` from :func:`superleader.fleet_orphans.orphans` against the
      report's collected agent roster.

    Events whose ``t`` is missing or non-numeric are ignored by the rate
    helpers instead of raising, so a damaged log still yields a report.
    """
    report = fleet_data.collect(
        rows=rows, events=events, now=now, agents=agents, hours=hours
    )
    resolved_now = report.get("now")
    resolved_hours = report.get("hours", hours)
    event_list = fleet_data._events_from(events)

    rate = fleet_rate.landed_per_hour(event_list, resolved_now, hours=resolved_hours)
    report["rows_landed_per_hour"] = rate
    report["landed_per_hour"] = rate
    report["landed_per_agent"] = fleet_rate.per_agent(
        event_list, resolved_now, hours=resolved_hours
    )
    report["lead_wait_details"] = fleet_waiting.waiting(report["rows"], resolved_now)
    report["overdue_rows"] = fleet_aging.overdue(report["rows"], resolved_now)
    report["orphans"] = fleet_orphans.orphans(report, report["agents"])
    return report


def _one_line(value):
    """Coerce a markdown fragment to single-line text, or ``-`` when empty."""
    if value is None:
        return "-"
    try:
        text = " ".join(str(value).replace("\r", " ").replace("\n", " ").split())
    except Exception:  # noqa: BLE001 - an unprintable field still needs a cell
        return "-"
    return text or "-"


def _number(value, default="-"):
    """Format a finite number compactly, or ``default`` when it is not one."""
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        return default
    try:
        if not math.isfinite(float(value)):
            return default
        return format(value, "g")
    except Exception:  # noqa: BLE001 - a broken number renders as default
        return default


def _entry_key(entry):
    """Sort key: entries by id, id-less entries last."""
    try:
        rid = entry.get("id") if isinstance(entry, dict) else entry
    except Exception:  # noqa: BLE001 - an unreadable id sorts as id-less
        rid = None
    if rid is None:
        return (1, "")
    try:
        return (0, str(rid))
    except Exception:  # noqa: BLE001 - an unprintable id sorts as blank
        return (0, "")


def _entries(items):
    """Return ``items`` as a list sorted by id, or [] when it is not a list."""
    if not isinstance(items, (list, tuple)):
        return []
    try:
        return sorted(items, key=_entry_key)
    except Exception:  # noqa: BLE001 - sorting must not hide the entries
        return list(items)


def _landed_lines(report):
    """One line for the overall windowed rate."""
    return ["- overall: %s" % _number(report.get("rows_landed_per_hour"), "0")]


def _per_agent_lines(report):
    """One sorted line per agent that landed a row in the window."""
    per_agent = report.get("landed_per_agent")
    if not isinstance(per_agent, dict):
        return []
    lines = []
    for agent in sorted(per_agent, key=lambda name: _one_line(name)):
        lines.append("- %s: %s" % (_one_line(agent), _number(per_agent[agent], "0")))
    return lines


def _waiting_lines(report):
    """Waiting rows through the shared waiter, sorted by id, with branch/sha."""
    entries = _entries(report.get("lead_wait_details"))
    return ["- " + line for line in fleet_waiting.text(entries).splitlines()]


def _overdue_lines(report):
    """One sorted line per overdue row with status, owner and age."""
    lines = []
    for entry in _entries(report.get("overdue_rows")):
        if not isinstance(entry, dict):
            lines.append("- " + _one_line(entry))
            continue
        lines.append("- %s: status=%s owner=%s age=%sm" % (
            _one_line(entry.get("id")),
            _one_line(entry.get("status")),
            _one_line(entry.get("owner")),
            _number(entry.get("age_minutes"), "?"),
        ))
    return lines


def _orphan_lines(report):
    """One sorted line per orphan row with its status, owner and reason."""
    lines = []
    for entry in _entries(report.get("orphans")):
        if not isinstance(entry, dict):
            lines.append("- " + _one_line(entry))
            continue
        lines.append("- %s: status=%s owner=%s reason=%s" % (
            _one_line(entry.get("id")),
            _one_line(entry.get("status")),
            _one_line(entry.get("owner")),
            _one_line(entry.get("reason")),
        ))
    return lines


def _busy_lines(report):
    """One sorted line per agent that was busy without landing a row."""
    agents = report.get("busy_agents")
    if not isinstance(agents, (list, tuple)):
        return []
    return ["- " + _one_line(agent) for agent in sorted(agents, key=_one_line)]


def render_sections(report):
    """Render the enriched slices as deterministic markdown sections.

    Each section lists its entries sorted by id (agents by name); an empty
    section prints ``none``. Rendering is a pure function of the report, so
    equal reports always produce equal text, and a missing or non-dict report
    renders as empty sections instead of raising.
    """
    rep = report if isinstance(report, dict) else {}
    sections = (
        ("## Landed per hour", _landed_lines(rep)),
        ("## Landed per hour per agent", _per_agent_lines(rep)),
        ("## Waiting on the lead", _waiting_lines(rep)),
        ("## Overdue rows", _overdue_lines(rep)),
        ("## Orphan rows", _orphan_lines(rep)),
        ("## Busy without landing", _busy_lines(rep)),
    )
    lines = []
    for heading, entries in sections:
        lines.append(heading)
        lines.append("")
        lines.extend(entries or ["none"])
        lines.append("")
    return "\n".join(lines)
