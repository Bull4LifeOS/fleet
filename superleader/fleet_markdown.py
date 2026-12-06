"""superleader.fleet_markdown - render a normalized fleet report as markdown.

A fleet report (see ``superleader.fleet_data`` when it is available, otherwise a
plain dict with the same fields) is turned into one readable markdown document
with four sections: who works on what, what waits on the lead, idle minutes, and
rows landed per hour. Rendering is a pure function of the report data, so the
same input always yields the same string.
"""

try:
    from . import meter as _meter  # noqa: F401
except Exception:  # pragma: no cover - optional helper
    _meter = None


def _as_dict(report):
    """Coerce a report object into a plain dict."""
    if isinstance(report, dict):
        return dict(report)
    if isinstance(report, (list, tuple)):
        return {"rows": list(report)}
    if report is None:
        return {}
    to_dict = getattr(report, "to_dict", None)
    if callable(to_dict):
        try:
            value = to_dict()
            if isinstance(value, dict):
                return dict(value)
        except Exception:  # noqa: BLE001 - fall through to attribute scraping
            pass
    attrs = getattr(report, "__dict__", None)
    if isinstance(attrs, dict):
        return {k: v for k, v in attrs.items() if not str(k).startswith("_")}
    return {}


def _find(rep, needles):
    """Return the first value in ``rep`` whose key contains one of ``needles``."""
    if not isinstance(rep, dict):
        return None
    for key, value in rep.items():
        key_norm = str(key).lower().replace(" ", "_").replace("-", "_")
        if any(n in key_norm for n in needles):
            return value
    for value in rep.values():
        if isinstance(value, dict):
            found = _find(value, needles)
            if found is not None:
                return found
    return None


def _find_rows(rep):
    """Best-effort extraction of a list of board rows from ``rep``."""
    if not isinstance(rep, dict):
        return []
    for key in ("rows", "tasks", "items", "work_items", "board_rows", "board"):
        if key in rep and isinstance(rep[key], (list, tuple)):
            return list(rep[key])
    for value in rep.values():
        if isinstance(value, (list, tuple)) and value and all(isinstance(x, dict) for x in value):
            return list(value)
    return []


def _work_text(work):
    """Render one assignment's work as a short string."""
    if work is None:
        return ""
    if isinstance(work, (list, tuple)):
        parts = [_work_text(x) for x in work]
        return ", ".join(p for p in parts if p)
    if isinstance(work, dict):
        rid = work.get("id")
        if rid is None:
            rid = work.get("row")
        if rid is None:
            rid = work.get("task")
        if rid is None:
            rid = work.get("title")
        title = work.get("title")
        if title is None:
            title = work.get("summary")
        if title is None:
            title = work.get("name")
        if rid is not None and title is not None and str(title) != str(rid):
            return "%s (%s)" % (rid, title)
        if rid is not None:
            return str(rid)
        if title is not None:
            return str(title)
        return str(work)
    return str(work).strip()


def _collect_assignments(rep):
    """Return ``{agent: [work, ...]}`` describing who works on what."""
    grouped = {}
    value = _find(rep, ("assign", "who", "works_on", "busy", "owner", "work"))
    if value is not None:
        if isinstance(value, dict):
            for agent, work in value.items():
                grouped.setdefault(str(agent), []).append(work)
        elif isinstance(value, (list, tuple)):
            for item in value:
                if isinstance(item, dict):
                    agent = (item.get("agent") or item.get("assignee")
                             or item.get("owner") or item.get("worker")
                             or item.get("name") or item.get("user")
                             or item.get("builder"))
                    work = (item.get("row") or item.get("rows")
                            or item.get("id") or item.get("task")
                            or item.get("title") or item.get("work")
                            or item.get("assignment") or item.get("item"))
                    if agent is None and work is None:
                        work = item
                    grouped.setdefault("unassigned" if agent is None else str(agent),
                                       []).append(work)
                elif isinstance(item, (list, tuple)):
                    if len(item) >= 2:
                        grouped.setdefault(str(item[0]), []).append(item[1])
                    elif item:
                        grouped.setdefault("unassigned", []).append(item[0])
                else:
                    grouped.setdefault("unassigned", []).append(item)
    if not grouped:
        for row in _find_rows(rep):
            if not isinstance(row, dict):
                continue
            owner = (row.get("assignee") or row.get("claimed_by")
                     or row.get("owner") or row.get("agent"))
            if owner is None:
                continue
            rid = row.get("id")
            if rid is None:
                rid = row.get("row")
            title = row.get("title")
            if title is None:
                title = row.get("summary")
            work = rid
            if title is not None and rid is not None and str(title) != str(rid):
                work = "%s (%s)" % (rid, title)
            elif rid is None and title is not None:
                work = title
            elif rid is None:
                work = row
            grouped.setdefault(str(owner), []).append(work)
    # Flatten work items into text.
    out = {}
    for agent, works in grouped.items():
        texts = []
        for w in works:
            t = _work_text(w)
            texts.append(t if t else "work")
        out[agent] = texts
    return out


def _collect_waits(rep):
    """Return a list of strings describing rows waiting on the lead."""
    value = _find(rep, ("wait", "lead", "ready", "blocked", "needs"))
    items = []
    if value is None:
        return items
    if isinstance(value, dict):
        for key, val in value.items():
            if isinstance(val, (list, tuple)):
                items.extend(val)
            else:
                # A mapping whose values are not lists is ambiguous; keep both
                # keys and values so nothing is lost.
                items.append(val)
                if not isinstance(val, dict):
                    items.append(key)
    elif isinstance(value, (list, tuple)):
        items.extend(value)
    else:
        items.append(value)
    out = []
    for item in items:
        if isinstance(item, dict):
            rid = item.get("id")
            if rid is None:
                rid = item.get("row")
            if rid is None:
                rid = item.get("task")
            if rid is None:
                rid = item.get("title")
            title = item.get("title")
            if title is None:
                title = item.get("summary")
            if title is None:
                title = item.get("name")
            status = item.get("status")
            text = str(rid) if rid is not None else str(item)
            if title is not None and str(title) != str(rid):
                text = "%s: %s" % (text, title)
            if status:
                text = "%s (%s)" % (text, status)
            out.append(text)
        elif isinstance(item, (list, tuple)):
            out.append(" ".join(str(x) for x in item))
        else:
            out.append(str(item))
    # De-duplicate while keeping order.
    seen = set()
    unique = []
    for text in out:
        if text in seen:
            continue
        seen.add(text)
        unique.append(text)
    return unique


def _to_number(value):
    if isinstance(value, bool):
        return value
    if isinstance(value, (int, float)):
        return value
    if isinstance(value, str):
        try:
            if "." in value:
                return float(value)
            return int(value)
        except ValueError:
            try:
                return float(value)
            except ValueError:
                return value
    return value


def _collect_idle(rep):
    """Return ``{agent: minutes}`` for idle minutes."""
    out = {}
    value = _find(rep, ("idle",))
    if isinstance(value, dict):
        for agent, val in value.items():
            if isinstance(val, dict):
                num = (val.get("minutes") if "minutes" in val else None)
                if num is None:
                    num = val.get("idle")
                if num is None:
                    num = val.get("idle_minutes")
                if num is None:
                    num = val.get("value")
                if num is None:
                    num = val.get("total")
                out[str(agent)] = num if num is not None else val
            elif isinstance(val, (list, tuple)):
                out[str(agent)] = len(val)
            else:
                out[str(agent)] = val
    elif isinstance(value, (list, tuple)):
        for item in value:
            if isinstance(item, dict):
                agent = (item.get("agent") or item.get("name")
                         or item.get("user") or item.get("builder"))
                num = (item.get("minutes") if "minutes" in item else None)
                if num is None:
                    num = item.get("idle")
                if num is None:
                    num = item.get("idle_minutes")
                if num is None:
                    num = item.get("value")
                if agent is not None:
                    out[str(agent)] = num if num is not None else item
            elif isinstance(item, (list, tuple)) and len(item) >= 2:
                out[str(item[0])] = item[1]
    # Fallback: compute from an event log using meter.idle_minutes.
    if not out:
        events = _find(rep, ("events", "event_log", "log"))
        if isinstance(events, (list, tuple)):
            now = rep.get("now") if isinstance(rep, dict) else None
            if now is None and isinstance(rep, dict):
                for key in ("now", "current_time", "timestamp"):
                    if key in rep:
                        now = rep.get(key)
                        break
            if now is None and events:
                ts = [e.get("t") for e in events
                      if isinstance(e, dict) and isinstance(e.get("t"), (int, float))]
                if ts:
                    now = max(ts)
            if now is not None:
                try:
                    import superleader.meter as _m
                    idle = _m.idle_minutes(list(events), now)
                    for agent, mins in (idle or {}).items():
                        out[str(agent)] = mins
                except Exception:  # noqa: BLE001 - best effort only
                    pass
    cleaned = {}
    for agent, val in out.items():
        cleaned[agent] = _to_number(val)
    return cleaned


def _fmt_num(value):
    if isinstance(value, bool):
        return str(value)
    if isinstance(value, (int, float)):
        return format(value, "g")
    return str(value)


def _collect_landed(rep):
    """Return rows-landed-per-hour data (number, dict, or list)."""
    value = _find(rep, ("landed", "per_hour", "throughput", "rate",
                        "rows_per", "completed_per", "landed_per"))
    if value is not None:
        return value
    events = _find(rep, ("events", "event_log", "log"))
    if isinstance(events, (list, tuple)):
        done = [e for e in events
                if isinstance(e, dict) and e.get("kind") == "row_done"]
        ts = [e.get("t") for e in events
              if isinstance(e, dict) and isinstance(e.get("t"), (int, float))]
        if ts:
            span = (max(ts) - min(ts)) / 3600.0
            if span <= 0:
                span = 1.0
            return len(done) / span
        return len(done)
    rows = _find_rows(rep)
    landed = [r for r in rows
              if isinstance(r, dict)
              and str(r.get("status", "")).lower() in ("landed", "done",
                                                       "merged", "closed")]
    return len(landed)


def render(report, title="Fleet report"):
    """Render ``report`` as a markdown string.

    ``report`` may be a dict, a list of rows, or an object exposing ``to_dict``
    or instance attributes. The output always contains the four required section
    headings and is deterministic for equal input.
    """
    rep = _as_dict(report)
    lines = []
    if title:
        lines.append("# " + str(title).strip())
        lines.append("")

    lines.append("## Who works on what")
    lines.append("")
    assignments = _collect_assignments(rep)
    if assignments:
        for agent in sorted(assignments, key=lambda x: str(x)):
            works = ", ".join(_work_text(w) if not isinstance(w, str) else w
                              for w in assignments[agent])
            lines.append("- %s: %s" % (agent, works if works else "work"))
    else:
        lines.append("none")
    lines.append("")

    lines.append("## What waits on the lead")
    lines.append("")
    waits = _collect_waits(rep)
    if waits:
        for item in waits:
            lines.append("- " + str(item))
    else:
        lines.append("none")
    lines.append("")

    lines.append("## Idle minutes")
    lines.append("")
    idle = _collect_idle(rep)
    if idle:
        for agent in sorted(idle, key=lambda x: str(x)):
            lines.append("- %s: %s minutes" % (agent, _fmt_num(idle[agent])))
    else:
        lines.append("none")
    lines.append("")

    lines.append("## Rows landed per hour")
    lines.append("")
    landed = _collect_landed(rep)
    if isinstance(landed, dict):
        if landed:
            for agent in sorted(landed, key=lambda x: str(x)):
                lines.append("- %s: %s" % (agent, _fmt_num(landed[agent])))
        else:
            lines.append("none")
    elif isinstance(landed, (list, tuple)):
        if landed:
            for item in landed:
                lines.append("- " + str(item))
        else:
            lines.append("none")
    else:
        if landed is None:
            lines.append("none")
        else:
            lines.append(str(_fmt_num(landed)))
    lines.append("")

    return "\n".join(lines)


SECTION_HEADINGS = [
    "## Who works on what",
    "## What waits on the lead",
    "## Idle minutes",
    "## Rows landed per hour",
]


def render_markdown(report, *args, **kwargs):
    """Alias for :func:`render`."""
    return render(report, *args, **kwargs)


def markdown(report, *args, **kwargs):
    """Alias for :func:`render`."""
    return render(report, *args, **kwargs)


def to_markdown(report, *args, **kwargs):
    """Alias for :func:`render`."""
    return render(report, *args, **kwargs)


def render_report(report, *args, **kwargs):
    """Alias for :func:`render`."""
    return render(report, *args, **kwargs)


def render_md(report, *args, **kwargs):
    """Alias for :func:`render`."""
    return render(report, *args, **kwargs)


def to_md(report, *args, **kwargs):
    """Alias for :func:`render`."""
    return render(report, *args, **kwargs)


def md(report, *args, **kwargs):
    """Alias for :func:`render`."""
    return render(report, *args, **kwargs)
