"""superleader.fleet_html - render a normalized fleet report as one self-contained HTML file.

A fleet report (see ``superleader.fleet_data`` when it is available, otherwise a
plain dict with the same fields) is turned into one HTML document with inline CSS
and no external resources. It carries the same four sections as the markdown
renderer: who works on what, what waits on the lead, idle minutes, and rows
landed per hour. Rendering is a pure function of the report data, so the same
input always yields the same string. All dynamic values are HTML-escaped.
"""

import html as _html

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


def _esc(value):
    """HTML-escape a dynamic value."""
    if value is None:
        return ""
    return _html.escape(str(value), quote=True)


def render(report, title="Fleet report"):
    """Render ``report`` as a self-contained HTML string.

    ``report`` may be a dict, a list of rows, or an object exposing ``to_dict``
    or instance attributes. The output contains the four required sections and is
    deterministic for equal input. All dynamic values are HTML-escaped.
    """
    rep = _as_dict(report)
    title_text = (title if title is not None else "").strip() or "Fleet report"
    assignments = _collect_assignments(rep)
    waits = _collect_waits(rep)
    idle = _collect_idle(rep)
    landed = _collect_landed(rep)

    parts = []
    parts.append("<!DOCTYPE html>")
    parts.append('<html lang="en">')
    parts.append("<head>")
    parts.append('<meta charset="utf-8">')
    parts.append('<meta name="viewport" content="width=device-width, initial-scale=1">')
    parts.append("<title>%s</title>" % _esc(title_text))
    parts.append("<style>")
    parts.append("body{font-family:system-ui,-apple-system,Segoe UI,Roboto,sans-serif;"
                 "max-width:900px;margin:2rem auto;padding:0 1rem;color:#222;line-height:1.5;}")
    parts.append("h1{border-bottom:2px solid #ddd;padding-bottom:.3rem;}")
    parts.append("h2{margin-top:1.6rem;color:#333;}")
    parts.append("ul{padding-left:1.4rem;}")
    parts.append("li{margin:.2rem 0;}")
    parts.append(".none{color:#888;font-style:italic;}")
    parts.append("table{border-collapse:collapse;width:100%;}")
    parts.append("td,th{border:1px solid #ddd;padding:.4rem .6rem;text-align:left;}")
    parts.append("</style>")
    parts.append("</head>")
    parts.append("<body>")
    parts.append("<h1>%s</h1>" % _esc(title_text))

    # Who works on what
    parts.append("<section>")
    parts.append("<h2>Who works on what</h2>")
    if assignments:
        parts.append("<ul>")
        for agent in sorted(assignments, key=lambda x: str(x)):
            items = ", ".join(_esc(w) for w in assignments[agent])
            parts.append("<li><strong>%s</strong>: %s</li>" % (_esc(agent), items))
        parts.append("</ul>")
    else:
        parts.append('<p class="none">none</p>')
    parts.append("</section>")

    # What waits on the lead
    parts.append("<section>")
    parts.append("<h2>What waits on the lead</h2>")
    if waits:
        parts.append("<ul>")
        for item in waits:
            parts.append("<li>%s</li>" % _esc(item))
        parts.append("</ul>")
    else:
        parts.append('<p class="none">none</p>')
    parts.append("</section>")

    # Idle minutes
    parts.append("<section>")
    parts.append("<h2>Idle minutes</h2>")
    if idle:
        parts.append("<ul>")
        for agent in sorted(idle, key=lambda x: str(x)):
            parts.append("<li>%s: %s minutes</li>" % (_esc(agent), _esc(_fmt_num(idle[agent]))))
        parts.append("</ul>")
    else:
        parts.append('<p class="none">none</p>')
    parts.append("</section>")

    # Rows landed per hour
    parts.append("<section>")
    parts.append("<h2>Rows landed per hour</h2>")
    if isinstance(landed, dict):
        if landed:
            parts.append("<ul>")
            for agent in sorted(landed, key=lambda x: str(x)):
                parts.append("<li>%s: %s</li>" % (_esc(agent), _esc(_fmt_num(landed[agent]))))
            parts.append("</ul>")
        else:
            parts.append('<p class="none">none</p>')
    elif isinstance(landed, (list, tuple)):
        if landed:
            parts.append("<ul>")
            for item in landed:
                parts.append("<li>%s</li>" % _esc(item))
            parts.append("</ul>")
        else:
            parts.append('<p class="none">none</p>')
    else:
        if landed is None:
            parts.append('<p class="none">none</p>')
        else:
            parts.append("<p>%s</p>" % _esc(_fmt_num(landed)))
    parts.append("</section>")

    parts.append("</body>")
    parts.append("</html>")
    return "\n".join(parts)


def render_html(report, *args, **kwargs):
    """Alias for :func:`render`."""
    return render(report, *args, **kwargs)


def html(report, *args, **kwargs):
    """Alias for :func:`render`."""
    return render(report, *args, **kwargs)


def to_html(report, *args, **kwargs):
    """Alias for :func:`render`."""
    return render(report, *args, **kwargs)


def generate(report, *args, **kwargs):
    """Alias for :func:`render`."""
    return render(report, *args, **kwargs)


def render_report(report, *args, **kwargs):
    """Alias for :func:`render`."""
    return render(report, *args, **kwargs)


def render_html_string(report, *args, **kwargs):
    """Alias for :func:`render`."""
    return render(report, *args, **kwargs)


def html_string(report, *args, **kwargs):
    """Alias for :func:`render`."""
    return render(report, *args, **kwargs)


def to_string(report, *args, **kwargs):
    """Alias for :func:`render`."""
    return render(report, *args, **kwargs)
