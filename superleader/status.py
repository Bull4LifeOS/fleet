"""superleader.status - one-screen status report for a lead at each wake.

A lead reads the fleet in a few lines: how many rows are in each status, which
READY rows have been waiting too long, which claimed rows look stuck, and which
agents have nothing assigned. This module turns a list of board rows (as
returned by ``Board.rows``) into that compact report and renders it as text.
"""

import datetime
import math
import time


# Timestamp keys tried, in order, when reading a note's or row's time. The board
# stores note times under ``at`` (see burst supervisor's ``notes_of``), but other
# shapes are accepted so the report works on any row source.
_TIME_KEYS = ("at", "ts", "t", "time", "timestamp", "created_at", "updated_at",
              "claimed_at", "modified", "mtime", "epoch", "date")


def _safe_str(value):
    """Return ``value`` as text, decoding bytes and never raising.

    Used only for rendering: a value whose ``__str__`` raises (or a bytes id)
    must not take the whole one-screen report down with it.
    """
    if isinstance(value, (bytes, bytearray)):
        return bytes(value).decode("utf-8", "replace")
    try:
        return str(value)
    except Exception:  # noqa: BLE001 - rendering must never crash the report
        return "?"


def _safe_get(obj, key):
    """Return ``obj[key]`` for a dict, or None when missing/unreadable."""
    if not isinstance(obj, dict):
        return None
    try:
        return obj.get(key)
    except Exception:  # noqa: BLE001 - a damaged row must not hide the rest
        return None


def _coerce_time(value):
    """Coerce a timestamp to a float (epoch seconds), or None when unusable."""
    if value is None or isinstance(value, bool):
        return None
    if isinstance(value, (bytes, bytearray)):
        value = bytes(value).decode("utf-8", "replace")
    if isinstance(value, str):
        text = value.strip()
        if not text:
            return None
        try:
            number = float(text)
        except (TypeError, ValueError, OverflowError):
            number = None
        if number is not None:
            return number if math.isfinite(number) else None
        # Try a couple of common ISO-ish forms without pulling in heavy parsing.
        for fmt in ("%Y-%m-%dT%H:%M:%S", "%Y-%m-%d %H:%M:%S",
                    "%Y-%m-%dT%H:%M:%S.%f", "%Y-%m-%d %H:%M:%S.%f"):
            try:
                dt = datetime.datetime.strptime(text, fmt)
                number = dt.replace(tzinfo=datetime.timezone.utc).timestamp()
            except (ValueError, OverflowError, OSError):
                continue
            return number if math.isfinite(number) else None
        # Offsets, a trailing Z and date-only forms via fromisoformat.
        iso_text = text[:-1] + "+00:00" if text[-1:] in ("Z", "z") else text
        try:
            dt = datetime.datetime.fromisoformat(iso_text)
        except (ValueError, OverflowError):
            return None
        try:
            if dt.tzinfo is None:
                dt = dt.replace(tzinfo=datetime.timezone.utc)
            number = float(dt.timestamp())
        except (ValueError, OverflowError, OSError):
            return None
        return number if math.isfinite(number) else None
    if isinstance(value, (int, float)):
        try:
            number = float(value)
        except (TypeError, ValueError, OverflowError):
            return None
        return number if math.isfinite(number) else None
    # datetime/date objects and other numeric types (Decimal and friends).
    try:
        if isinstance(value, datetime.datetime):
            number = float(value.timestamp())
        elif isinstance(value, datetime.date):
            moment = datetime.datetime(value.year, value.month, value.day,
                                       tzinfo=datetime.timezone.utc)
            number = float(moment.timestamp())
        else:
            stamp = getattr(value, "timestamp", None)
            number = float(stamp()) if callable(stamp) else float(value)
    except Exception:  # noqa: BLE001 - any unusable timestamp shape is None
        return None
    return number if math.isfinite(number) else None


def _dict_time(obj):
    if not isinstance(obj, dict):
        return None
    for source in (obj, _safe_get(obj, "data")):
        if not isinstance(source, dict):
            continue
        for key in _TIME_KEYS:
            value = _coerce_time(_safe_get(source, key))
            if value is not None:
                return value
    return None


def _note_text(note):
    try:
        if isinstance(note, (bytes, bytearray)):
            note = bytes(note).decode("utf-8", "replace")
        elif isinstance(note, dict):
            clone = None
            for key in ("note", "text"):
                raw = _safe_get(note, key)
                if isinstance(raw, (bytes, bytearray)):
                    if clone is None:
                        clone = dict(note)
                    clone[key] = bytes(raw).decode("utf-8", "replace")
            if clone is not None:
                note = clone
        # Inline note extraction (the retired landing gate's _note_text):
        # a dict note carries its body under "note"/"text", anything else is
        # the body itself; None is "", bytes decode, other values go through
        # str() (a failing str() is ""), and a leading BOM is dropped.
        if isinstance(note, dict):
            value = note.get("note") or note.get("text") or ""
        else:
            value = note
        if value is None:
            text = ""
        elif isinstance(value, (bytes, bytearray)):
            text = bytes(value).decode("utf-8", "replace")
        elif isinstance(value, str):
            text = value
        else:
            try:
                text = str(value)
            except Exception:  # noqa: BLE001 - an unreadable note is not READY
                text = ""
        text = text.lstrip("﻿")
    except Exception:  # noqa: BLE001 - an unreadable note is simply not READY
        return ""
    if isinstance(text, str):
        return text
    if isinstance(text, (bytes, bytearray)):
        return bytes(text).decode("utf-8", "replace")
    return _safe_str(text)


def _collect(value):
    """``list(value)`` that stops instead of raising when the iterator fails.

    A generator that raises part-way (or a non-iterable) yields what was
    collected so far; the caller handles str/dict shapes before calling.
    """
    try:
        iterator = iter(value)
    except Exception:  # noqa: BLE001 - not iterable at all
        return []
    out = []
    while True:
        try:
            item = next(iterator)
        except StopIteration:
            break
        except Exception:  # noqa: BLE001 - keep the rows collected so far
            break
        out.append(item)
    return out


def _list_or_single(value):
    """Return ``value`` as a list, wrapping a scalar as a single item."""
    try:
        iter(value)
    except Exception:  # noqa: BLE001 - a scalar such as one agent name
        return [value]
    return _collect(value)


def _rows_list(rows):
    """Coerce the ``rows`` argument of :func:`report` to a list of rows.

    None, text and other non-iterables become an empty list. A dict is a
    ``{"rows": [...]}`` wrapper (also ``tasks``/``items``) or a single row;
    any other mapping is not a board, so it yields no rows.
    """
    if rows is None or isinstance(rows, (str, bytes, bytearray)):
        return []
    if isinstance(rows, dict):
        for key in ("rows", "tasks", "items"):
            candidate = _safe_get(rows, key)
            if isinstance(candidate, (list, tuple, set, frozenset)):
                return _collect(candidate)
        row_keys = ("id", "row", "status", "state", "notes", "events",
                    "assignee", "claimed_by", "owner", "agent")
        try:
            has_row_key = any(key in rows for key in row_keys)
        except Exception:  # noqa: BLE001 - an unreadable mapping has no rows
            has_row_key = False
        return [rows] if has_row_key else []
    return _collect(rows)


def _agents_list(agents):
    """Coerce the ``agents`` argument of :func:`report` to a list of names.

    A comma string is split and each name stripped; blank and None entries
    are dropped. A single non-iterable value is one agent name.
    """
    if agents is None:
        return []
    if isinstance(agents, (bytes, bytearray)):
        agents = bytes(agents).decode("utf-8", "replace")
    if isinstance(agents, str):
        return [part.strip() for part in agents.split(",") if part.strip()]
    if isinstance(agents, dict):
        return []
    out = []
    for name in _list_or_single(agents):
        if name is None:
            continue
        if isinstance(name, (bytes, bytearray)):
            name = bytes(name).decode("utf-8", "replace")
        if isinstance(name, str):
            name = name.strip()
            if not name:
                continue
        out.append(name)
    return out


def _threshold_minutes(value, default):
    """Coerce a minute threshold to a finite float, else ``default``.

    Bad thresholds (None, a bool, text that is not a number, NaN/infinity or
    an int too large for a float) fall back to the documented default rather
    than raising or silently filtering out every row.
    """
    fallback = float(default)
    if value is None or isinstance(value, bool):
        return fallback
    if isinstance(value, (bytes, bytearray)):
        value = bytes(value).decode("utf-8", "replace")
    try:
        if isinstance(value, str):
            value = value.strip()
            if not value:
                return fallback
        number = float(value)
    except Exception:  # noqa: BLE001 - any unusable threshold shape
        return fallback
    return number if math.isfinite(number) else fallback


def _count_key(status):
    """Return a hashable key for counting ``status``.

    Unhashable statuses (a list or dict from messy input) are counted under
    their text form, and non-finite floats under ``"nan"``/``"inf"`` so equal
    bad values group together instead of raising or splitting.
    """
    if isinstance(status, float) and not math.isfinite(status):
        return _safe_str(status)
    try:
        hash(status)
    except Exception:  # noqa: BLE001 - unhashable or a hostile __hash__
        return _safe_str(status)
    return status


def _clean_name(value):
    """Return an agent name for comparison: bytes decoded, text stripped."""
    if isinstance(value, (bytes, bytearray)):
        value = bytes(value).decode("utf-8", "replace")
    if isinstance(value, str):
        return value.strip()
    return value


def _status_norm(row):
    """Return a row's status stripped/lowered, or None when it has none.

    A non-text status returns ``""`` so it matches neither ``"open"`` nor
    ``"claimed"``, while a missing status returns None.
    """
    if not isinstance(row, dict):
        return None
    status = _safe_get(row, "status")
    if status is None:
        return None
    if isinstance(status, (bytes, bytearray)):
        status = bytes(status).decode("utf-8", "replace")
    if isinstance(status, str):
        return status.strip().lower()
    return ""


def _name_matches(owner, name):
    """True when ``owner`` (or one of a list of owners) is ``name``."""
    try:
        if isinstance(owner, (list, tuple, set, frozenset)):
            return any(_name_matches(item, name) for item in owner)
        return _clean_name(owner) == _clean_name(name)
    except Exception:  # noqa: BLE001 - a hostile __eq__ simply does not match
        return False


def _row_notes(row):
    """Return a row's notes as a list, oldest first, supporting events too."""
    if not isinstance(row, dict):
        return []
    notes = _safe_get(row, "notes")
    if isinstance(notes, (list, tuple)):
        out = _collect(notes)
    elif isinstance(notes, (dict, str, bytes, bytearray)):
        # A single note supplied instead of a list of notes.
        out = [notes]
    else:
        out = []
    # Board rows may carry notes as events: [{'by', 'at', 'data': {'note'}}].
    events = _safe_get(row, "events")
    if isinstance(events, (list, tuple)):
        event_items = _collect(events)
    elif isinstance(events, dict):
        event_items = [events]
    else:
        event_items = []
    if event_items:
        converted = []
        for e in event_items:
            if not isinstance(e, dict):
                continue
            data = _safe_get(e, "data")
            note = None
            if isinstance(data, dict):
                note = _safe_get(data, "note")
                if note is None:
                    note = _safe_get(data, "text")
            if note is None:
                note = _safe_get(e, "note")
            if note is None:
                note = _safe_get(e, "text")
            if note is None:
                continue
            item = {"by": _safe_get(e, "by"), "note": note}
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
    try:
        if not notes:
            return None
        return notes[-1]
    except Exception:  # noqa: BLE001 - an unreadable note list has no newest
        return None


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
    now_value = _coerce_time(now)
    if now_value is None:
        return None
    try:
        age = (now_value - float(t)) / 60.0
    except (TypeError, ValueError, OverflowError):
        return None
    return age if math.isfinite(age) else None


def _row_id(row):
    if isinstance(row, dict):
        rid = _safe_get(row, "id")
        if rid is None:
            rid = _safe_get(row, "row")
        return rid
    return row


def _has_work(row, name):
    if not isinstance(row, dict):
        return False
    status = _status_norm(row)
    if status is not None and status not in ("open", "claimed"):
        return False
    owner = None
    for key in ("assignee", "claimed_by", "owner", "agent"):
        candidate = _safe_get(row, key)
        if candidate is None:
            continue
        if isinstance(candidate, (bytes, bytearray)):
            candidate = bytes(candidate).decode("utf-8", "replace")
        if isinstance(candidate, str) and not candidate.strip():
            continue
        if isinstance(candidate, (list, tuple, set, frozenset)) and not candidate:
            continue
        owner = candidate
        break
    if owner is None:
        return False
    return _name_matches(owner, name)


def report(rows, now, agents=(), stale_claim_min=60, ready_wait_min=30):
    """Build a one-screen status report.

    ``rows`` is a list of board rows. ``now`` is the current epoch. ``agents`` is
    an iterable of agent names. Returns a dict with ``counts``, ``ready_waiting``,
    ``stale_claims`` and ``no_work``. ``ready_waiting`` and ``stale_claims``
    hold the original row dicts (oldest first where stated); ``no_work`` holds
    agent names.
    """
    rows = _rows_list(rows)
    agents = _agents_list(agents)
    stale_claim_min = _threshold_minutes(stale_claim_min, 60)
    ready_wait_min = _threshold_minutes(ready_wait_min, 30)

    counts = {}
    for row in rows:
        status = _safe_get(row, "status") if isinstance(row, dict) else None
        key = _count_key(status)
        counts[key] = counts.get(key, 0) + 1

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
        if not (isinstance(row, dict) and _status_norm(row) == "claimed"):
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


def _row_list_for_text(value):
    """Coerce a report field of rows for display: a scalar/dict is one row."""
    if value is None:
        return []
    if isinstance(value, dict):
        return [value]
    if isinstance(value, (str, bytes, bytearray)):
        return [value]
    return _list_or_single(value)


def _name_list_for_text(value):
    """Coerce a report field of agent names for display, dropping blanks."""
    if value is None:
        return []
    if isinstance(value, (bytes, bytearray)):
        value = bytes(value).decode("utf-8", "replace")
    if isinstance(value, str):
        name = value.strip()
        return [name] if name else []
    if isinstance(value, dict):
        items = _collect(value)
    else:
        items = _list_or_single(value)
    out = []
    for name in items:
        if name is None:
            continue
        if isinstance(name, (bytes, bytearray)):
            name = bytes(name).decode("utf-8", "replace")
        if isinstance(name, str):
            name = name.strip()
            if not name:
                continue
        out.append(name)
    return out


def _format_minutes(minutes):
    """Format an age in minutes compactly; unusable ages render as ``0``."""
    try:
        value = float(minutes)
    except Exception:  # noqa: BLE001 - a bad age must not break rendering
        return "0"
    if not math.isfinite(value):
        return "0"
    try:
        return format(value, "g")
    except Exception:  # noqa: BLE001 - rendering must never crash the report
        return "0"


def text(rep):
    """Render a report as a short multi-line string (at most 12 lines)."""
    rep = rep if isinstance(rep, dict) else {}
    counts = _safe_get(rep, "counts")
    if not counts:
        counts = {}
    ready = _row_list_for_text(_safe_get(rep, "ready_waiting"))
    stale = _row_list_for_text(_safe_get(rep, "stale_claims"))
    no_work = _name_list_for_text(_safe_get(rep, "no_work"))
    now = _safe_get(rep, "now")
    if now is None:
        # The wall clock is the only external call this module makes; a
        # failing clock renders ages as 0 instead of raising.
        try:
            now = _coerce_time(time.time())
        except Exception:  # noqa: BLE001 - no clock, no provable ages
            now = None
    # A present-but-unusable ``now`` is kept raw: _row_age_minutes coerces
    # it and renders an age of 0 for rows it cannot date.

    lines = []
    # Counts line.
    if isinstance(counts, dict):
        try:
            items = list(counts.items())
        except Exception:  # noqa: BLE001 - fall back to an empty counts line
            items = []
        parts = ["%s %s" % (_safe_str(k), _safe_str(v)) for k, v in items]
        lines.append(" ".join(parts))
    else:
        lines.append(_safe_str(counts))

    all_empty = not ready and not stale and not no_work

    # Ready waiting rows.
    for row in ready:
        if len(lines) >= 12:
            break
        rid = _row_id(row)
        minutes = _row_age_minutes(row, now)
        lines.append("%s %s" % (_safe_str(rid), _format_minutes(minutes)))

    # Stale claims.
    for row in stale:
        if len(lines) >= 12:
            break
        rid = _row_id(row)
        minutes = _row_age_minutes(row, now)
        lines.append("%s %s" % (_safe_str(rid), _format_minutes(minutes)))

    # Agents with no work.
    if no_work and len(lines) < 12:
        # Keep on one line to save space.
        lines.append("no work: %s" % ", ".join(_safe_str(x) for x in no_work))

    if all_empty and len(lines) < 12:
        lines.append("nothing waits")

    # Hard cap.
    lines = lines[:12]
    return "\n".join(lines)
