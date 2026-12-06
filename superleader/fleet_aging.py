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


def _coerce_now(value):
    """Return ``value`` as epoch seconds, or the wall clock when unusable."""
    if value is None:
        return time.time()
    coerced = _status._coerce_time(value)
    if coerced is None:
        return time.time()
    return coerced


def _rows_from(rows):
    """Accept a list/tuple of rows, a ``{"rows": [...]}`` wrapper, or one row."""
    if rows is None:
        return []
    if isinstance(rows, dict):
        for key in _ROWS_WRAPPER_KEYS:
            value = rows.get(key)
            if isinstance(value, (list, tuple)):
                return list(value)
        return [rows]
    if isinstance(rows, (list, tuple)):
        return list(rows)
    return [rows]


def _row_time(row):
    """Return ``(epoch_seconds, source)`` for a row's own timestamps.

    ``source`` names the key that supplied the time (``"updated_at"``, or
    ``"data.updated_at"`` for a nested payload); ``(None, None)`` when the row
    carries no usable time.
    """
    if not isinstance(row, dict):
        return None, None
    for key in _ROW_TIME_KEYS:
        if key in row:
            moment = _status._coerce_time(row.get(key))
            if moment is not None:
                return moment, key
    data = row.get("data")
    if isinstance(data, dict):
        for key in _ROW_TIME_KEYS:
            if key in data:
                moment = _status._coerce_time(data.get(key))
                if moment is not None:
                    return moment, "data." + key
    return None, None


def _note_time(notes):
    """Return ``(epoch_seconds, "note")`` for the newest note time, else ``(None, None)``."""
    newest = None
    for note in notes:
        moment = _status._dict_time(note)
        if moment is not None and (newest is None or moment > newest):
            newest = moment
    if newest is None:
        return None, None
    return newest, "note"


def _owner_of(row):
    """Return the agent a row is assigned to, or None."""
    if not isinstance(row, dict):
        return None
    for key in _OWNER_KEYS:
        owner = row.get(key)
        if owner is not None:
            return owner
    return None


def _status_of(row):
    """Return a row's status, or None when it carries none."""
    if not isinstance(row, dict):
        return None
    for key in _STATUS_KEYS:
        if key in row:
            return row.get(key)
    return None


def _is_finished(status):
    """True when a status names finished work (case and spacing tolerant)."""
    if not isinstance(status, str):
        return False
    return status.strip().lower() in _DONE_STATUSES


def _one_age(row, now, include_done):
    """Return one aging entry for a row, or None when the row is finished."""
    status = _status_of(row)
    if _is_finished(status) and not include_done:
        return None
    moment, source = _note_time(_status._row_notes(row))
    if moment is None:
        moment, source = _row_time(row)
    if moment is None:
        minutes = None
    else:
        minutes = (now - moment) / 60.0
    return {
        "id": _status._row_id(row),
        "status": status,
        "owner": _owner_of(row),
        "age_minutes": minutes,
        "source": source,
    }


def _sort_key(entry):
    """Oldest first; a row with no usable time sorts last."""
    minutes = entry["age_minutes"]
    if minutes is None:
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
    entries = []
    for row in _rows_from(rows):
        entry = _one_age(row, now, include_done)
        if entry is not None:
            entries.append(entry)
    entries.sort(key=_sort_key)
    return entries


def _limit_minutes(max_hours):
    """Coerce a limit in hours to minutes, or None when no limit can be read."""
    if max_hours is None or isinstance(max_hours, bool):
        return None
    if isinstance(max_hours, (int, float)):
        try:
            return float(max_hours) * 60.0
        except (TypeError, ValueError, OverflowError):
            return None
    if isinstance(max_hours, str):
        try:
            return float(max_hours.strip()) * 60.0
        except (TypeError, ValueError):
            return None
    return None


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