"""superleader.fleet_aging - age every open row, not only READY waits.

A lead at a wake asks how long each piece of work has waited. ``superleader.status``
answers that only for rows whose newest note is a READY (lead waits) and for
stale claims, so an open row nobody touched, or a claimed row that never got a
note, stays invisible. This module ages *every* row the lead still owns: open,
claimed, in progress, blocked, under review, anything not finished.

An age comes from the newest note time when the row has notes, otherwise from the
row's own ``updated_at``, ``created_at`` or ``claimed_at`` (the same timestamp
keys :mod:`superleader.status` accepts, in the order the board writes them).
Landed, merged, done and closed rows are finished work, so they are left out
unless the caller asks for them. Two views: :func:`ages` lists the rows oldest
first (the top has waited longest) and :func:`overdue` returns the ones past a
limit. Standard library only; no network and no I/O.
"""

import math
import time

try:
    from . import status as _status
except ImportError:  # pragma: no cover
    import status as _status


# Statuses that mean the work is over: nobody waits on them any more. The same
# vocabulary the fleet renderers count as landed work.
_DONE_STATUSES = frozenset(("landed", "merged", "done", "closed"))

# Row timestamp keys tried after notes. The first three are the ones the board
# writes on a row; the rest are the other keys superleader.status accepts, in its
# order, so every row source ages the same way here and in the status report.
_ROW_TIME_KEYS = ("updated_at", "created_at", "claimed_at", "at", "ts", "t",
                  "time", "timestamp", "modified", "mtime", "epoch", "date")

# Keys read for a row's owner and status, matching the fleet report's vocabulary.
_OWNER_KEYS = ("assignee", "claimed_by", "owner", "agent", "assigned_to",
               "assigned", "assigned_to_agent")
_STATUS_KEYS = ("status", "state")

# Default limit of :func:`overdue`, in minutes (a day).
_DEFAULT_MAX_MINUTES = 24 * 60

_ROWS_WRAPPER_KEYS = ("rows", "tasks", "items")

# Sentinel for "key not readable" in _safe_get, distinct from a stored None.
_MISSING = object()


def _finite_or_none(value):
    """Return ``float(value)`` when it is finite, else None; never raises.

    Coercion helpers in :mod:`superleader.status` pass NaN/Infinity through
    and let ``OverflowError`` from huge ints escape. Either would poison an
    age (and the sort) instead of being treated as a missing time, so every
    time this module reads goes through here first.
    """
    try:
        number = float(value)
    except Exception:  # noqa: BLE001 - an unreadable time is a missing time
        return None
    return number if math.isfinite(number) else None


def _safe_coerce_time(value):
    """Return a finite epoch for ``value`` via ``status``, or None.

    Any failure inside the shared coercion (overflow on a huge int from
    damaged board data, a broken helper) means "no usable time here", so
    the caller can try the next timestamp key instead of crashing.
    """
    try:
        moment = _status._coerce_time(value)
    except Exception:  # noqa: BLE001 - degrade to the next key, not a crash
        return None
    if moment is None:
        return None
    return _finite_or_none(moment)


def _safe_dict_time(obj):
    """Return a finite epoch for a note/row mapping via ``status``, or None."""
    try:
        moment = _status._dict_time(obj)
    except Exception:  # noqa: BLE001 - one damaged note must not sink its row
        return None
    if moment is None:
        return None
    return _finite_or_none(moment)


def _safe_get(row, key, default=None):
    """Return ``row.get(key, default)``, or ``default`` when the lookup fails.

    Rows should be plain dicts, but a damaged mapping whose ``get`` raises
    must not crash aging for the whole board; the caller decides whether
    the default means "missing" (skip this key) or "no value".
    """
    try:
        return row.get(key, default)
    except Exception:  # noqa: BLE001 - one damaged row must not hide the rest
        return default


def _wall_now():
    """Return the wall-clock epoch, or 0.0 when even the clock fails.

    ``time.time`` is this module's only external call (it does no file,
    subprocess or network I/O). If injected/real clock failure raises or
    returns garbage, falling back to the epoch keeps ages computable
    instead of crashing a lead's wake check.
    """
    try:
        moment = _safe_coerce_time(time.time())
    except Exception:  # noqa: BLE001 - a broken clock must not crash aging
        return 0.0
    return 0.0 if moment is None else moment


def _coerce_now(value):
    """Return ``value`` as epoch seconds, or the wall clock when unusable.

    Unusable includes non-finite and overflowing values (NaN, infinities,
    huge ints), which are treated like any other unreadable time; a valid
    epoch of 0 is finite and is kept, not mistaken for "no now".
    """
    if value is None:
        return _wall_now()
    coerced = _safe_coerce_time(value)
    if coerced is None:
        return _wall_now()
    return coerced


def _iterable_rows(value):
    """Collect an iterable of rows, or None when ``value`` is not iterable.

    Rows already collected are kept when iteration fails part-way (for
    example a generator backed by a damaged source), so a late failure
    loses nothing that was readable. None signals "treat the value itself
    as one bare row" to the caller.
    """
    try:
        iterator = iter(value)
    except Exception:  # noqa: BLE001 - an unreadable iterable is one bare row
        return None
    collected = []
    try:
        for item in iterator:
            collected.append(item)
    except Exception:  # noqa: BLE001 - keep what was collected before failure
        pass
    return collected


def _rows_from(rows):
    """Accept a list/tuple of rows, a ``{"rows": [...]}`` wrapper, or one row.

    Any other iterable of rows (a generator, a view) is collected the same
    way, since lead code often hands over whatever a board query yielded.
    Strings and bytes stay single bare rows rather than being read as a
    collection of characters, and a wrapper whose value is one row dict or
    one bare id yields that single row. An unreadable iterable falls back
    to one bare row instead of raising.
    """
    if rows is None:
        return []
    if isinstance(rows, dict):
        for key in _ROWS_WRAPPER_KEYS:
            value = _safe_get(rows, key, _MISSING)
            if value is _MISSING or value is None:
                continue
            if isinstance(value, dict):
                return [value]
            if isinstance(value, (str, bytes, bytearray)):
                return [value]
            collected = _iterable_rows(value)
            return [value] if collected is None else collected
        return [rows]
    if isinstance(rows, (str, bytes, bytearray)):
        return [rows]
    collected = _iterable_rows(rows)
    return [rows] if collected is None else collected


def _row_time(row):
    """Return ``(epoch_seconds, source)`` for a row's own timestamps.

    ``source`` names the key that supplied the time (``"updated_at"``, or
    ``"data.updated_at"`` for a nested payload); ``(None, None)`` when the row
    carries no usable time.
    """
    if not isinstance(row, dict):
        return None, None
    for key in _ROW_TIME_KEYS:
        value = _safe_get(row, key, _MISSING)
        if value is _MISSING:
            continue
        moment = _safe_coerce_time(value)
        if moment is not None:
            return moment, key
    data = _safe_get(row, "data")
    if isinstance(data, dict):
        for key in _ROW_TIME_KEYS:
            value = _safe_get(data, key, _MISSING)
            if value is _MISSING:
                continue
            moment = _safe_coerce_time(value)
            if moment is not None:
                return moment, "data." + key
    return None, None


def _note_time(notes):
    """Return ``(epoch_seconds, "note")`` for the newest note time, else ``(None, None)``.

    Damaged notes (no time, a non-finite or overflowing time, a note whose
    time cannot be read at all) are skipped individually so one bad note
    never sinks the row or the whole board.
    """
    if notes is None or isinstance(notes, (str, bytes, bytearray)):
        return None, None
    try:
        iterator = iter(notes)
    except Exception:  # noqa: BLE001 - unreadable notes mean "no note time"
        return None, None
    newest = None
    try:
        for note in iterator:
            moment = _safe_dict_time(note)
            if moment is not None and (newest is None or moment > newest):
                newest = moment
    except Exception:  # noqa: BLE001 - keep the newest time read so far
        pass
    if newest is None:
        return None, None
    return newest, "note"


def _owner_of(row):
    """Return the agent a row is assigned to, or None.

    Missing (None) and blank-string owners fall through to the next owner
    key, so an empty ``assignee`` does not hide a real ``owner``; a padded
    but non-blank name is returned verbatim.
    """
    if not isinstance(row, dict):
        return None
    for key in _OWNER_KEYS:
        owner = _safe_get(row, key)
        if owner is None:
            continue
        if isinstance(owner, str) and not owner.strip():
            continue
        return owner
    return None


def _status_of(row):
    """Return a row's status, or None when it carries none.

    Missing (None) and blank-string values fall through to the next status
    key, so ``{"status": None, "state": "landed"}`` is finished work
    rather than an open row with no status.
    """
    if not isinstance(row, dict):
        return None
    for key in _STATUS_KEYS:
        status = _safe_get(row, key)
        if status is None:
            continue
        if isinstance(status, str) and not status.strip():
            continue
        return status
    return None


def _safe_row_notes(row):
    """Return ``status._row_notes(row)``, or [] when that helper fails.

    ``_row_notes`` walks every note/event time through the shared
    coercion, so one overflowing timestamp inside a note used to crash
    aging for the whole board; the row's own timestamps still apply.
    """
    try:
        return _status._row_notes(row)
    except Exception:  # noqa: BLE001 - fall back to the row's own timestamps
        return []


def _safe_row_id(row):
    """Return ``status._row_id(row)``, degraded instead of raising.

    A dict row whose id cannot be read reports None; a bare row keeps
    itself as its id, matching ``status`` for non-dict rows.
    """
    try:
        return _status._row_id(row)
    except Exception:  # noqa: BLE001 - a damaged row still gets an entry
        return None if isinstance(row, dict) else row


def _is_finished(status):
    """True when a status names finished work (case and spacing tolerant).

    Bytes are decoded like :func:`superleader.status._status_norm` does, so a
    row storing ``b"landed"`` is finished work here too; a non-text status is
    open, matching the status report.
    """
    if isinstance(status, (bytes, bytearray)):
        status = bytes(status).decode("utf-8", "replace")
    if not isinstance(status, str):
        return False
    return status.strip().lower() in _DONE_STATUSES


def _one_age(row, now, include_done):
    """Return one aging entry for a row, or None when the row is finished."""
    status = _status_of(row)
    if _is_finished(status) and not include_done:
        return None
    moment, source = _note_time(_safe_row_notes(row))
    if moment is None:
        moment, source = _row_time(row)
    if moment is None:
        minutes = None
    else:
        minutes = (now - moment) / 60.0
    return {
        "id": _safe_row_id(row),
        "status": status,
        "owner": _owner_of(row),
        "age_minutes": minutes,
        "source": source,
    }


def _sort_key(entry):
    """Oldest first; a row with no usable time sorts last.

    A NaN age (which no finite ``now``/moment pair can now produce, but a
    damaged entry might carry) sorts last like a missing time instead of
    poisoning the comparison for every other row.
    """
    minutes = entry["age_minutes"]
    if minutes is None:
        return (1, 0.0)
    try:
        if math.isnan(minutes):
            return (1, 0.0)
    except TypeError:
        return (1, 0.0)
    return (0, -minutes)


def ages(rows, now=None, include_done=False):
    """Age every open or claimed row, oldest first.

    ``rows`` is a list of board rows, a ``{"rows": [...]}`` wrapper or one row.
    ``now`` is the current epoch (the wall clock when omitted). Each result is a
    dict with ``id``, ``status``, ``owner``, ``age_minutes`` and ``source``
    (``"note"`` or the row timestamp key the age came from). Rows whose work is
    finished (landed, merged, done, closed) are left out unless
    ``include_done`` is true. A row with no usable time has ``age_minutes`` None
    and sorts last; equal ages keep the order the rows came in.
    """
    now = _coerce_now(now)
    try:
        include_done = bool(include_done)
    except Exception:  # noqa: BLE001 - a broken flag value means "exclude done"
        include_done = False
    entries = []
    for row in _rows_from(rows):
        try:
            entry = _one_age(row, now, include_done)
        except Exception:  # noqa: BLE001 - one damaged row must not hide the rest
            entry = {
                "id": _safe_row_id(row),
                "status": None,
                "owner": None,
                "age_minutes": None,
                "source": None,
            }
        if entry is not None:
            entries.append(entry)
    entries.sort(key=_sort_key)
    return entries


def _limit_minutes(max_hours):
    """Coerce a limit in hours to minutes, or None when no limit can be read.

    Non-finite limits (NaN, infinities, ``"inf"``, ``"1e400"``) and finite
    limits whose minute product overflows to infinity are unusable, so
    the caller falls back to the day default instead of silently
    reporting nothing (or everything) as overdue.
    """
    if max_hours is None or isinstance(max_hours, bool):
        return None
    if isinstance(max_hours, (int, float)):
        try:
            hours = float(max_hours)
        except Exception:  # noqa: BLE001 - an unreadable limit uses the default
            return None
    elif isinstance(max_hours, str):
        try:
            hours = float(max_hours.strip())
        except Exception:  # noqa: BLE001 - an unreadable limit uses the default
            return None
    else:
        return None
    if not math.isfinite(hours):
        return None
    minutes = hours * 60.0
    return minutes if math.isfinite(minutes) else None


def overdue(rows, now=None, max_hours=24, include_done=False):
    """The rows that have waited longer than ``max_hours``, oldest first.

    Calls :func:`ages` and keeps the entries whose age is above
    ``max_hours`` * 60 minutes; rows with no usable time are never overdue. An
    unusable limit falls back to a day.
    """
    limit = _limit_minutes(max_hours)
    if limit is None:
        limit = float(_DEFAULT_MAX_MINUTES)
    return [
        entry for entry in ages(rows, now, include_done=include_done)
        if entry["age_minutes"] is not None and entry["age_minutes"] > limit
    ]