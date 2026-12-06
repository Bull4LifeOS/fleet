"""superleader.status - one-screen status report for a lead at each wake.

A lead reads the fleet in a few lines: how many rows are in each status, which
READY rows have been waiting too long, which claimed rows look stuck, and which
agents have nothing assigned. This module turns a list of board rows (as
returned by ``Board.rows``) into that compact report and renders it as text.
"""

import time

try:
    from . import land_gate
except ImportError:  # pragma: no cover
    import land_gate


# Timestamp keys tried, in order, when reading a note's or row's time. The board
# stores note times under ``at`` (see burst supervisor's ``notes_of``), but other
# shapes are accepted so the report works on any row source.
_TIME_KEYS = ("at", "ts", "t", "time", "timestamp", "created_at", "updated_at",
              "claimed_at", "modified", "mtime", "epoch", "date")


def _coerce_time(value):
    """Coerce a timestamp to a float (epoch seconds), or None when unusable."""
    if value is None or isinstance(value, bool):
        return None
    if isinstance(value, (int, float)):
        try:
            return float(value)
        except (TypeError, ValueError):
            return None
    if isinstance(value, str):
        value = value.strip()
        if not value:
            return None
        try:
            return float(value)
        except ValueError:
            # Try a couple of common ISO-ish forms without pulling in heavy parsing.
            for fmt in ("%Y-%m-%dT%H:%M:%S", "%Y-%m-%d %H:%M:%S"):
                try:
                    import datetime
                    dt = datetime.datetime.strptime(value, fmt)
                    return dt.replace(tzinfo=datetime.timezone.utc).timestamp()
                except ValueError:
                    continue
            return None
    return None


def _dict_time(obj):
    if not isinstance(obj, dict):
        return None
    for key in _TIME_KEYS:
        if key in obj:
            value = _coerce_time(obj.get(key))
            if value is not None:
                return value
    # Nested data payload (board events store the note under data.note).
    data = obj.get("data")
    if isinstance(data, dict):
        for key in _TIME_KEYS:
            if key in data:
                value = _coerce_time(data.get(key))
                if value is not None:
                    return value
    return None


def _note_text(note):
    return land_gate._note_text(note)


def _row_notes(row):
    """Return a row's notes as a list, oldest first, supporting events too."""
    if not isinstance(row, dict):
        return []
    notes = row.get("notes")
    if isinstance(notes, list):
        out = list(notes)
    else:
        out = []
    # Board rows may carry notes as events: [{'by', 'at', 'data': {'note'}}].
    events = row.get("events")
    if isinstance(events, list):
        converted = []
        for e in events:
            if not isinstance(e, dict):
                continue
            data = e.get("data")
            note = None
            if isinstance(data, dict):
                note = data.get("note")
                if note is None:
                    note = data.get("text")
            if note is None:
                note = e.get("note")
            if note is None:
                note = e.get("text")
            if note is None:
                continue
            item = {"by": e.get("by"), "note": note}
            t = _dict_time(e)
            if t is not None:
                item["at"] = t
            # Also keep any time already on the event's data payload.
            if "at" not in item:
                dt = _dict_time(data) if isinstance(data, dict) else None
                if dt is not None:
                    item["at"] = dt
            converted.append(item)
        if converted:
            # Prefer events when present (they are the board's canonical form).
            out = converted
    # Sort by time when every note has one; otherwise keep given order.
    times = [_dict_time(n) for n in out]
    if times and all(t is not None for t in times):
        order = sorted(range(len(out)), key=lambda i: times[i])
        out = [out[i] for i in order]
    return out


def _newest_note(notes):
    if not notes:
        return None
    return notes[-1]


def _note_time(note, row=None):
    t = _dict_time(note)
    if t is not None:
        return t
    if row is not None:
        return _dict_time(row)
    return None


def _age_minutes(note, row, now):
    t = _note_time(note, row)
    if t is None:
        return None
    try:
        return (float(now) - float(t)) / 60.0
    except (TypeError, ValueError):
        return None


def _row_id(row):
    if isinstance(row, dict):
        rid = row.get("id")
        if rid is None:
            rid = row.get("row")
        return rid
    return row


def _has_work(row, name):
    if not isinstance(row, dict):
        return False
    status = row.get("status")
    if status not in (None, "open", "claimed", "in_progress", "in progress"):
        # Only open/claimed rows count as "work"; be strict but tolerant.
        if status not in ("open", "claimed"):
            return False
    # If status is None, treat as potentially work only when assigned.
    if status is not None and status not in ("open", "claimed"):
        return False
    owner = row.get("assignee")
    if owner is None:
        owner = row.get("claimed_by")
    if owner is None:
        owner = row.get("owner")
    if owner is None:
        owner = row.get("agent")
    return owner == name


def report(rows, now, agents=(), stale_claim_min=60, ready_wait_min=30):
    """Build a one-screen status report.

    ``rows`` is a list of board rows. ``now`` is the current epoch. ``agents`` is
    an iterable of agent names. Returns a dict with ``counts``, ``ready_waiting``,
    ``stale_claims`` and ``no_work``. ``ready_waiting`` and ``stale_claims``
    hold the original row dicts (oldest first where stated); ``no_work`` holds
    agent names.
    """
    rows = list(rows or [])
    if isinstance(agents, str):
        agents = [a for a in agents.split(",") if a.strip()] if "," in agents else [agents]
    agents = list(agents or [])

    counts = {}
    for row in rows:
        if not isinstance(row, dict):
            row = {}
        status = row.get("status") if isinstance(row, dict) else None
        counts[status] = counts.get(status, 0) + 1

    ready_items = []  # (note_time, row)
    for row in rows:
        notes = _row_notes(row)
        if not notes:
            continue
        newest = _newest_note(notes)
        if newest is None:
            continue
        if not _note_text(newest).lstrip().startswith("READY "):
            continue
        age = _age_minutes(newest, row, now)
        if age is None:
            continue
        if age > ready_wait_min:
            nt = _note_time(newest, row)
            ready_items.append((nt if nt is not None else 0, row))

    # Oldest first by note time.
    ready_items.sort(key=lambda item: item[0])
    ready_waiting = [row for _, row in ready_items]

    stale_claims = []
    for row in rows:
        if not (isinstance(row, dict) and row.get("status") == "claimed"):
            continue
        notes = _row_notes(row)
        if not notes:
            continue
        newest = _newest_note(notes)
        if newest is None:
            continue
        age = _age_minutes(newest, row, now)
        if age is None:
            continue
        if age > stale_claim_min:
            stale_claims.append(row)

    no_work = []
    for name in agents:
        has = any(_has_work(row, name) for row in rows)
        if not has:
            no_work.append(name)

    rep = {
        "counts": counts,
        "ready_waiting": ready_waiting,
        "stale_claims": stale_claims,
        "no_work": no_work,
        "now": now,
    }
    return rep


def _row_age_minutes(row, now):
    notes = _row_notes(row)
    if not notes:
        return 0
    newest = _newest_note(notes)
    if newest is None:
        return 0
    age = _age_minutes(newest, row, now)
    if age is None:
        return 0
    return age


def text(rep):
    """Render a report as a short multi-line string (at most 12 lines)."""
    rep = rep or {}
    counts = rep.get("counts") or {}
    ready = rep.get("ready_waiting") or []
    stale = rep.get("stale_claims") or []
    no_work = rep.get("no_work") or []
    now = rep.get("now")
    if now is None:
        now = time.time()

    lines = []
    # Counts line.
    if isinstance(counts, dict):
        parts = ["%s %s" % (str(k), v) for k, v in counts.items()]
        lines.append(" ".join(parts))
    else:
        lines.append(str(counts))

    all_empty = not ready and not stale and not no_work

    # Ready waiting rows.
    for row in ready:
        if len(lines) >= 12:
            break
        rid = _row_id(row)
        minutes = _row_age_minutes(row, now)
        lines.append("%s %s" % (rid, format(minutes, "g")))

    # Stale claims.
    for row in stale:
        if len(lines) >= 12:
            break
        rid = _row_id(row)
        minutes = _row_age_minutes(row, now)
        lines.append("%s %s" % (rid, format(minutes, "g")))

    # Agents with no work.
    if no_work and len(lines) < 12:
        # Keep on one line to save space.
        lines.append("no work: %s" % ", ".join(str(x) for x in no_work))

    if all_empty and len(lines) < 12:
        lines.append("nothing waits")

    # Hard cap.
    lines = lines[:12]
    return "\n".join(lines)