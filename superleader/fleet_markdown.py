"""superleader.fleet_markdown - render a normalized fleet report as markdown.

A fleet report (see ``superleader.fleet_data`` when it is available, otherwise a
plain dict with the same fields) is turned into one readable markdown document
with four sections: who works on what, what waits on the lead, idle minutes, and
rows landed per hour. Rendering is a pure function of the report data, so the
same input always yields the same string.
"""

import math as _math

try:
    from . import meter as _meter  # noqa: F401
except Exception:  # pragma: no cover - optional helper
    _meter = None

# Nesting deeper than this is treated as absent: real reports are shallow,
# and the bound keeps cyclic or absurdly deep input from recursing forever.
_MAX_DEPTH = 100


def _safe_str(value):
    """Return ``str(value)`` without ever raising on messy values.

    Bytes are decoded as UTF-8 (with replacement characters on errors)
    instead of showing their ``b'...'`` repr, sets render in sorted order so
    output stays deterministic, and values whose ``__str__`` raises (or that
    are nested too deeply to print) become ``"<unprintable>"``.
    """
    if isinstance(value, (bytes, bytearray)):
        return bytes(value).decode("utf-8", "replace")
    if isinstance(value, (set, frozenset)):
        return ", ".join(sorted(_safe_str(item) for item in value))
    try:
        return str(value)
    except Exception:  # noqa: BLE001 - rendering must never crash on a value
        return "<unprintable>"


def _clean_line(value):
    """Render ``value`` as a single safe markdown line fragment.

    Newlines and other control characters become spaces, so a messy title or
    agent name cannot break the bullet structure or inject a fake heading.
    """
    return "".join(
        " " if (ord(ch) < 32 or ord(ch) == 127) else ch
        for ch in _safe_str(value)
    )


def _is_missing(value):
    """Return True when ``value`` counts as absent in an ``or``-style chain.

    ``None`` and empty containers/strings are missing; falsy-but-real values
    such as ``0`` are not.
    """
    if value is None:
        return True
    if isinstance(value, (str, bytes, list, tuple, dict, set, frozenset)):
        try:
            return len(value) == 0
        except Exception:  # noqa: BLE001 - a broken container counts as present
            return False
    return False


def _first_present(*values):
    """Return the first value that is not missing (see :func:`_is_missing`).

    This replaces ``a or b or c`` chains, which silently skip a legitimate
    ``0`` id and fall through to the next candidate (or to "unassigned").
    """
    for value in values:
        if not _is_missing(value):
            return value
    return None


def _finite_number(value):
    """Return ``value`` if it is a usable finite number, else ``None``.

    Booleans (a subclass of ``int``), NaN and infinities are rejected so one
    bad event timestamp cannot poison a span or rate calculation.
    """
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        return None
    if isinstance(value, float) and not _math.isfinite(value):
        return None
    return value


def _as_dict(report):
    """Coerce a report object into a plain dict."""
    if report is None:
        return {}
    if isinstance(report, dict):
        try:
            return dict(report)
        except Exception:  # noqa: BLE001 - a broken mapping is an empty report
            return {}
    if isinstance(report, (list, tuple)):
        try:
            return {"rows": list(report)}
        except Exception:  # noqa: BLE001 - a broken sequence is an empty report
            return {}
    try:
        to_dict = getattr(report, "to_dict", None)
    except Exception:  # noqa: BLE001 - a raising property/__getattr__ is absent
        to_dict = None
    if callable(to_dict):
        try:
            value = to_dict()
            if isinstance(value, dict):
                return dict(value)
        except Exception:  # noqa: BLE001 - fall through to attribute scraping
            pass
    try:
        attrs = getattr(report, "__dict__", None)
    except Exception:  # noqa: BLE001 - fall through to an empty report
        attrs = None
    if isinstance(attrs, dict):
        return {k: v for k, v in attrs.items()
                if not _safe_str(k).startswith("_")}
    return {}


def _find(rep, needles, _depth=0):
    """Return the first value in ``rep`` whose key contains one of ``needles``.

    A matched value of ``None`` does not shadow a real value nested deeper,
    and nesting beyond ``_MAX_DEPTH`` is not searched, so cyclic or very
    deep reports terminate instead of recursing forever.
    """
    if not isinstance(rep, dict) or _depth > _MAX_DEPTH:
        return None
    try:
        items = list(rep.items())
    except Exception:  # noqa: BLE001 - a broken mapping has nothing to find
        return None
    for key, value in items:
        key_norm = _safe_str(key).lower().replace(" ", "_").replace("-", "_")
        if value is not None and any(n in key_norm for n in needles):
            return value
    for _key, value in items:
        if isinstance(value, dict):
            found = _find(value, needles, _depth + 1)
            if found is not None:
                return found
    return None


def _find_rows(rep):
    """Best-effort extraction of a list of board rows from ``rep``."""
    if not isinstance(rep, dict):
        return []
    for key in ("rows", "tasks", "items", "work_items", "board_rows", "board"):
        try:
            if key in rep and isinstance(rep[key], (list, tuple)):
                return list(rep[key])
        except Exception:  # noqa: BLE001 - skip a key whose value cannot be read
            continue
    try:
        values = list(rep.values())
    except Exception:  # noqa: BLE001 - a broken mapping has no rows
        return []
    for value in values:
        try:
            if isinstance(value, (list, tuple)) and value and all(isinstance(x, dict) for x in value):
                return list(value)
        except Exception:  # noqa: BLE001 - skip a value that cannot be read
            continue
    return []


def _work_text(work, _depth=0):
    """Render one assignment's work as a short string.

    Nesting beyond ``_MAX_DEPTH`` renders as ``""`` so cyclic or very deep
    work values terminate instead of recursing forever.
    """
    if work is None or _depth > _MAX_DEPTH:
        return ""
    if isinstance(work, (list, tuple)):
        parts = [_work_text(x, _depth + 1) for x in work]
        return ", ".join(p for p in parts if p)
    if isinstance(work, (set, frozenset)):
        parts = [_work_text(x, _depth + 1)
                 for x in sorted(work, key=_safe_str)]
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
        if rid is not None and title is not None and _safe_str(title) != _safe_str(rid):
            return "%s (%s)" % (_safe_str(rid), _safe_str(title))
        if rid is not None:
            return _safe_str(rid)
        if title is not None:
            return _safe_str(title)
        return _safe_str(work)
    return _safe_str(work).strip()


def _collect_assignments(rep):
    """Return ``{agent: [work, ...]}`` describing who works on what."""
    grouped = {}
    value = _find(rep, ("assign", "who", "works_on", "busy", "owner", "work"))
    if value is not None:
        if isinstance(value, (set, frozenset)):
            value = sorted(value, key=_safe_str)
        if isinstance(value, dict):
            for agent, work in value.items():
                grouped.setdefault(_safe_str(agent), []).append(work)
        elif isinstance(value, (list, tuple)):
            for item in value:
                if isinstance(item, dict):
                    agent = _first_present(item.get("agent"), item.get("assignee"),
                                           item.get("owner"), item.get("worker"),
                                           item.get("name"), item.get("user"),
                                           item.get("builder"))
                    work = _first_present(item.get("row"), item.get("rows"),
                                          item.get("id"), item.get("task"),
                                          item.get("title"), item.get("work"),
                                          item.get("assignment"), item.get("item"))
                    if agent is None and work is None:
                        work = item
                    grouped.setdefault("unassigned" if agent is None else _safe_str(agent),
                                       []).append(work)
                elif isinstance(item, (list, tuple)):
                    if len(item) >= 2:
                        grouped.setdefault(_safe_str(item[0]), []).append(item[1])
                    elif item:
                        grouped.setdefault("unassigned", []).append(item[0])
                else:
                    grouped.setdefault("unassigned", []).append(item)
    if not grouped:
        for row in _find_rows(rep):
            if not isinstance(row, dict):
                continue
            owner = _first_present(row.get("assignee"), row.get("claimed_by"),
                                   row.get("owner"), row.get("agent"))
            if owner is None:
                continue
            rid = row.get("id")
            if rid is None:
                rid = row.get("row")
            title = row.get("title")
            if title is None:
                title = row.get("summary")
            work = rid
            if title is not None and rid is not None and _safe_str(title) != _safe_str(rid):
                work = "%s (%s)" % (_safe_str(rid), _safe_str(title))
            elif rid is None and title is not None:
                work = title
            elif rid is None:
                work = row
            grouped.setdefault(_safe_str(owner), []).append(work)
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
    if isinstance(value, (set, frozenset)):
        value = sorted(value, key=_safe_str)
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
            text = _safe_str(rid) if rid is not None else _safe_str(item)
            if title is not None and _safe_str(title) != _safe_str(rid):
                text = "%s: %s" % (text, _safe_str(title))
            if not _is_missing(status):
                text = "%s (%s)" % (text, _safe_str(status))
            out.append(text)
        elif isinstance(item, (list, tuple)):
            out.append(" ".join(_safe_str(x) for x in item))
        else:
            # A None entry is missing data, not a wait: render it blank so
            # the blank-filter below drops it instead of showing "None".
            out.append("" if item is None else _safe_str(item))
    # De-duplicate while keeping order, dropping blank renderings.
    seen = set()
    unique = []
    for text in out:
        if not text.strip() or text in seen:
            continue
        seen.add(text)
        unique.append(text)
    return unique


def _to_number(value):
    if isinstance(value, bool):
        return value
    if isinstance(value, (int, float)):
        return value
    if isinstance(value, (bytes, bytearray)):
        return _to_number(bytes(value).decode("utf-8", "replace"))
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
                out[_safe_str(agent)] = num if num is not None else val
            elif isinstance(val, (list, tuple)):
                out[_safe_str(agent)] = len(val)
            else:
                out[_safe_str(agent)] = val
    elif isinstance(value, (list, tuple)):
        for item in value:
            if isinstance(item, dict):
                agent = _first_present(item.get("agent"), item.get("name"),
                                       item.get("user"), item.get("builder"))
                num = (item.get("minutes") if "minutes" in item else None)
                if num is None:
                    num = item.get("idle")
                if num is None:
                    num = item.get("idle_minutes")
                if num is None:
                    num = item.get("value")
                if agent is not None:
                    out[_safe_str(agent)] = num if num is not None else item
            elif isinstance(item, (list, tuple)) and len(item) >= 2:
                out[_safe_str(item[0])] = item[1]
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
            if isinstance(now, float) and not _math.isfinite(now):
                now = None
            if now is None and events:
                ts = []
                for event in events:
                    if isinstance(event, dict):
                        stamp = _finite_number(event.get("t"))
                        if stamp is not None:
                            ts.append(stamp)
                if ts:
                    now = max(ts)
            if now is not None:
                try:
                    import superleader.meter as _m
                    idle = _m.idle_minutes(list(events), now)
                    for agent, mins in (idle or {}).items():
                        out[_safe_str(agent)] = mins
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
    return _safe_str(value)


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
        ts = []
        for event in events:
            if isinstance(event, dict):
                stamp = _finite_number(event.get("t"))
                if stamp is not None:
                    ts.append(stamp)
        if ts:
            span = (max(ts) - min(ts)) / 3600.0
            if span <= 0:
                span = 1.0
            return len(done) / span
        return len(done)
    rows = _find_rows(rep)
    landed = [r for r in rows
              if isinstance(r, dict)
              and _safe_str(r.get("status", "")).lower() in ("landed", "done",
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
    if title is not None:
        try:
            show_title = bool(title)
        except Exception:  # noqa: BLE001 - a title with a broken bool still shows
            show_title = True
        if show_title:
            lines.append("# " + _clean_line(title).strip())
            lines.append("")

    lines.append("## Who works on what")
    lines.append("")
    assignments = _collect_assignments(rep)
    if assignments:
        for agent in sorted(assignments, key=_safe_str):
            works = ", ".join(_work_text(w) if not isinstance(w, str) else w
                              for w in assignments[agent])
            lines.append("- %s: %s" % (_clean_line(agent),
                                       _clean_line(works) if works else "work"))
    else:
        lines.append("none")
    lines.append("")

    lines.append("## What waits on the lead")
    lines.append("")
    waits = _collect_waits(rep)
    if waits:
        for item in waits:
            lines.append("- " + _clean_line(item))
    else:
        lines.append("none")
    lines.append("")

    lines.append("## Idle minutes")
    lines.append("")
    idle = _collect_idle(rep)
    if idle:
        for agent in sorted(idle, key=_safe_str):
            lines.append("- %s: %s minutes" % (_clean_line(agent),
                                               _clean_line(_fmt_num(idle[agent]))))
    else:
        lines.append("none")
    lines.append("")

    lines.append("## Rows landed per hour")
    lines.append("")
    landed = _collect_landed(rep)
    if isinstance(landed, dict):
        if landed:
            for agent in sorted(landed, key=_safe_str):
                lines.append("- %s: %s" % (_clean_line(agent),
                                           _clean_line(_fmt_num(landed[agent]))))
        else:
            lines.append("none")
    elif isinstance(landed, (list, tuple, set, frozenset)):
        if landed:
            items = (sorted(landed, key=_safe_str)
                     if isinstance(landed, (set, frozenset)) else landed)
            for item in items:
                lines.append("- " + _clean_line(item))
        else:
            lines.append("none")
    else:
        if landed is None:
            lines.append("none")
        else:
            lines.append(_clean_line(_fmt_num(landed)))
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
