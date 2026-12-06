"""superleader.fleet_orphans - find board rows that no live agent can own.

Two blind spots hide inside an otherwise healthy board. A row can stay
``claimed`` (or in progress) by an agent that is no longer on the roster, so it
never moves and nobody is accountable for it; a row can sit ``open`` with no
owner at all, so no worker ever picks it up. ``status`` only reports stale
claims for owners it knows, and the assignment view only groups rows by the
owner name on the row, so neither view compares owners against a roster.

This module makes that comparison once: hand it the normalized report built by
:mod:`superleader.fleet_data` (or the plain row list that report was built from)
plus the roster of live agent names, and it returns the problem rows with a
reason for each. Standard library only, no network, no I/O.
"""

try:
    from . import fleet_data as _fleet_data
except ImportError:  # pragma: no cover - import shape varies
    try:
        import fleet_data as _fleet_data
    except ImportError:
        _fleet_data = None


# Statuses a row can carry once its work is finished; never a problem.
_IGNORED_STATUS = frozenset({"landed", "done", "merged", "closed"})

# Statuses that mean an agent holds the row. Spellings with spaces or dashes
# normalize to underscores ("in-progress", "In Progress" -> "in_progress"), the
# way the board backends write them.
_CLAIMED_STATUS = frozenset({"claimed", "claiming", "in_progress", "doing",
                             "wip", "busy"})

# Row keys tried, in order, when reading an id, an owner, and a status. They
# match :mod:`superleader.fleet_data` so both modules read a row the same way.
_ID_KEYS = ("id", "row", "task_id", "task", "uid", "key", "number", "slug")
_OWNER_KEYS = ("assignee", "claimed_by", "owner", "agent", "assigned_to",
               "assigned", "assigned_to_agent")
_STATUS_KEYS = ("status", "state")

# The two reasons a row is reported. "unknown owner" covers a claim held by an
# agent that is not on the roster (a claim with no name at all is held by
# nobody, which is not a live agent either); "no owner" covers an open row that
# nobody is named on.
_UNKNOWN_OWNER = "unknown owner"
_NO_OWNER = "no owner"


def _roster(agents):
    """Return the roster as a set of names.

    ``agents`` is an iterable of names or one comma-separated string; ``None``
    and blanks give an empty roster, where no owner counts as live.
    """
    if agents is None:
        return set()
    if isinstance(agents, str):
        parts = [a.strip() for a in agents.split(",")]
    elif isinstance(agents, (list, tuple, set, frozenset)):
        parts = [str(a).strip() if not isinstance(a, str) else a.strip() for a in agents]
    else:
        try:
            parts = [str(a).strip() if not isinstance(a, str) else a.strip() for a in agents]
        except TypeError:
            return set()
    return {p for p in parts if p}


def _rows_of(report):
    """Return the report's rows as a list of plain dicts.

    A report dict is read as ``collect`` wrote it (``report["rows"]``); anything
    else - a plain list of rows, a wrapper dict such as ``{"tasks": [...]}``, or
    a single row dict - is normalized through ``collect`` so every caller sees
    the same ids and statuses.
    """
    if report is None:
        return []
    if isinstance(report, dict):
        rows = report.get("rows")
        if isinstance(rows, (list, tuple)):
            return list(rows)
    if _fleet_data is not None:
        try:
            return list(_fleet_data.collect(report).get("rows") or [])
        except Exception:  # noqa: BLE001 - never let a bad row hide the report
            return []
    # Without fleet_data, normalize the one shape that matters here by hand.
    if isinstance(report, dict):
        return [dict(report)]
    if isinstance(report, (list, tuple)):
        return [dict(r) if isinstance(r, dict) else {"id": r} for r in report]
    return []


def _status_text(row):
    """Return a row's status normalized to lowercase underscores, or None."""
    if not isinstance(row, dict):
        return None
    for key in _STATUS_KEYS:
        if key in row and row.get(key) is not None:
            value = row.get(key)
            if not isinstance(value, str):
                return None
            value = value.strip().lower().replace("-", "_").replace(" ", "_")
            return value or None
    return None


def _owner_text(row):
    """Return the owner named on a row (stripped), or None when none is."""
    if not isinstance(row, dict):
        return None
    for key in _OWNER_KEYS:
        if key in row and row.get(key) is not None:
            value = row.get(key)
            if not isinstance(value, str):
                value = str(value)
            value = value.strip()
            return value or None
    return None


def _row_id_value(row):
    """Return a row's id value as carried on the row (not stringified)."""
    if not isinstance(row, dict):
        return row
    for key in _ID_KEYS:
        if key in row and row.get(key) is not None:
            return row.get(key)
    return None


def _classify(row, roster):
    """Return ``(status, owner, reason)`` for one row, or None when it is fine.

    A finished row is never a problem. A claimed row is a problem when the
    agent holding it is not on the roster; an open row is a problem when no
    owner is named at all. Any other status is treated as open: a row waiting
    with nobody on it is exactly what a lead wants to see.
    """
    status = _status_text(row)
    if status in _IGNORED_STATUS:
        return None
    owner = _owner_text(row)
    if status in _CLAIMED_STATUS:
        if owner is not None and owner in roster:
            return None
        return status, owner, _UNKNOWN_OWNER
    if owner is None:
        return status, None, _NO_OWNER
    return None


def _sort_key(item):
    """Order findings by id, rows without an id last."""
    rid = item.get("id")
    return (rid is None, "" if rid is None else str(rid))


def _scan(report, agents):
    """Return every problem row in ``report``, sorted by id."""
    roster = _roster(agents)
    found = []
    for row in _rows_of(report):
        info = _classify(row, roster)
        if info is None:
            continue
        status, owner, reason = info
        found.append({
            "id": _row_id_value(row),
            "status": status,
            "owner": owner,
            "reason": reason,
        })
    found.sort(key=_sort_key)
    return found


def orphans(report, agents=None):
    """Find rows no live agent can own, sorted by id.

    ``report`` is the dict from :func:`superleader.fleet_data.collect` or a plain
    list of rows (normalized through ``collect``); ``agents`` is an iterable of
    live agent names or one comma-separated string. Returns a list of dicts with
    ``id``, ``status``, ``owner`` and ``reason``, where ``reason`` is
    ``"unknown owner"`` for a claim held off the roster and ``"no owner"`` for
    an open row nobody is named on. Landed, done, merged and closed rows are
    ignored.
    """
    return _scan(report, agents)


def unowned(report):
    """Find open rows with no owner at all, sorted by id.

    Same result shape as :func:`orphans`; ``reason`` is always ``"no owner"``.
    No roster is needed: a row with nobody named on it is unowned whatever the
    fleet looks like.
    """
    return [item for item in _scan(report, None) if item["reason"] == _NO_OWNER]