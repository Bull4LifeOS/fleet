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

import re
import unicodedata
from pathlib import Path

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


def _safe_str(value):
    """Return ``str(value)`` or "" when even that fails; never raises."""
    if value is None:
        return ""
    try:
        return str(value)
    except Exception:  # noqa: BLE001 - a hostile __str__ must not crash a scan
        return ""


def _text(value, _depth=0):
    """Return a messy scalar as stripped NFC text, or None when blank/failing.

    Bytes decode as UTF-8 (replacement on error) and a container's first
    usable entry wins, so ``b"agent-a"`` and ``["agent-a"]`` read as the name
    they carry. Depth is capped so a self-referencing container stops.
    """
    if value is None or _depth > 10:
        return None
    if isinstance(value, (bytes, bytearray)):
        try:
            value = bytes(value).decode("utf-8", "replace")
        except Exception:  # noqa: BLE001 - decode of bytes cannot normally fail
            return None
    if isinstance(value, (list, tuple, set, frozenset)):
        try:
            items = list(value)
        except Exception:  # noqa: BLE001 - keep the scan alive on odd containers
            return None
        for item in items:
            text = _text(item, _depth + 1)
            if text:
                return text
        return None
    if not isinstance(value, str):
        value = _safe_str(value)
        if not value:
            return None
    text = unicodedata.normalize("NFC", value).strip()
    return text or None


def _names_of(value, _depth=0):
    """Return every roster name carried by ``value`` as a list of clean names.

    Comma-separated strings split, containers flatten (depth-capped), a dict
    contributes its keys, bytes decode, and ``None``/blank/unusable entries
    contribute nothing - in particular ``None`` is not the name ``"None"``.
    """
    if value is None or _depth > 10:
        return []
    if isinstance(value, (bytes, bytearray)):
        text = _text(value)
        return _names_of(text, _depth + 1) if text else []
    if isinstance(value, str):
        parts = []
        for part in value.split(","):
            clean = unicodedata.normalize("NFC", part).strip()
            if clean:
                parts.append(clean)
        return parts
    if isinstance(value, dict):
        try:
            keys = list(value)
        except Exception:  # noqa: BLE001 - an uniterable dict reads as no names
            return []
        names = []
        for key in keys:
            names.extend(_names_of(key, _depth + 1))
        return names
    if isinstance(value, (list, tuple, set, frozenset)):
        names = []
        try:
            items = list(value)
        except Exception:  # noqa: BLE001 - keep names gathered so far
            return names
        for item in items:
            names.extend(_names_of(item, _depth + 1))
        return names
    text = _text(value, _depth)
    return [text] if text else []


def _roster(agents):
    """Return the roster as a set of names.

    ``agents`` is an iterable of names or one comma-separated string; ``None``
    and blanks give an empty roster, where no owner counts as live.
    """
    if agents is None:
        return set()
    if isinstance(agents, (str, bytes, bytearray)):
        return set(_names_of(agents))
    try:
        iterator = iter(agents)
    except Exception:  # noqa: BLE001 - a non-iterable agents reads as no roster
        return set()
    names = set()
    try:
        for item in iterator:
            names.update(_names_of(item))
    except Exception:  # noqa: BLE001 - keep the names gathered before a failure
        pass
    return names


def _plain_row(row):
    """Return a plain-dict copy of a dict row, or the row itself when not a dict.

    Copying through ``dict(row)`` reads a dict subclass's stored items rather
    than its (possibly hostile) ``get``; a copy that cannot be made reads as an
    empty row instead of escaping the scan.
    """
    if not isinstance(row, dict):
        return row
    try:
        return dict(row)
    except Exception:  # noqa: BLE001 - an unreadable row reads as an empty row
        return {}


def _materialize(value):
    """Return ``value``'s items as plain rows, gathered best-effort, or None.

    A generator (or other non-string iterable) of rows is read item by item;
    an iterator that fails part-way keeps the rows gathered before it failed.
    Strings, bytes, dicts and paths are not row collections and return None.
    """
    if isinstance(value, (str, bytes, bytearray, dict, Path)):
        return None
    try:
        iterator = iter(value)
    except Exception:  # noqa: BLE001 - a non-iterable is not a row collection
        return None
    rows = []
    try:
        for item in iterator:
            rows.append(_plain_row(item))
    except Exception:  # noqa: BLE001 - keep the rows gathered before a failure
        pass
    return rows


def _manual_rows(report):
    """Normalize ``report`` by hand, without ``collect``; the salvage path.

    Used when ``fleet_data`` is unavailable or its ``collect`` rejects a messy
    row: wrapper keys and known row keys are read directly, so one bad row
    cannot hide the whole report (the failure this replaces returned ``[]``).
    """
    if isinstance(report, dict):
        try:
            keys = list(report)
        except Exception:  # noqa: BLE001 - an unreadable dict has no rows here
            return []
        plain = _plain_row(report)
        for key in ("rows", "tasks", "items", "data", "results"):
            if key not in keys:
                continue
            try:
                candidate = plain.get(key)
            except Exception:  # noqa: BLE001 - keep looking for a readable key
                continue
            if isinstance(candidate, (list, tuple)):
                return [_plain_row(r) for r in candidate]
            rows = _materialize(candidate)
            if rows is not None:
                return rows
        known = set(_ID_KEYS) | set(_OWNER_KEYS) | set(_STATUS_KEYS)
        if known.intersection(keys):
            return [plain]
        return []
    if isinstance(report, (list, tuple)):
        return [_plain_row(r) for r in report]
    rows = _materialize(report)
    return rows if rows is not None else []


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
        try:
            rows = report.get("rows")
        except Exception:  # noqa: BLE001 - fall through to the salvaging paths
            rows = None
        if isinstance(rows, (list, tuple)):
            return [_plain_row(r) for r in rows]
        materialized = _materialize(rows)
        if materialized is not None:
            return materialized
    elif not isinstance(report, (str, bytes, bytearray, Path)):
        # A generator of rows: collect would file the generator itself as a
        # row id, so read the rows it yields instead.
        materialized = _materialize(report)
        if materialized is not None and not isinstance(report, (list, tuple)):
            return materialized
    if _fleet_data is not None:
        try:
            collected = list(_fleet_data.collect(report).get("rows") or [])
            return [_plain_row(r) for r in collected]
        except Exception:  # noqa: BLE001 - salvage by hand; never drop all rows
            return _manual_rows(report)
    return _manual_rows(report)


_MISSING = object()


def _row_value(row, key):
    """Return ``row[key]`` when readable and present, else ``_MISSING``.

    A hostile dict subclass whose ``__contains__`` or ``get`` raises reads as
    missing for that key instead of aborting the whole scan.
    """
    try:
        if key not in row:
            return _MISSING
        return row.get(key)
    except Exception:  # noqa: BLE001 - one unreadable key must not abort a scan
        return _MISSING


def _status_text(row):
    """Return a row's status normalized to lowercase underscores, or None.

    Only text statuses count; a blank, non-text or bytes-unreadable status
    falls through to the next status key rather than shadowing it. Runs of
    spaces, tabs, dashes and underscores collapse to one underscore, so
    ``"in  progress"``, ``"in\tprogress"`` and ``"In - Progress"`` all read
    as ``in_progress``.
    """
    if not isinstance(row, dict):
        return None
    for key in _STATUS_KEYS:
        value = _row_value(row, key)
        if value is _MISSING or value is None:
            continue
        if not isinstance(value, (str, bytes, bytearray)):
            continue
        text = _text(value)
        if not text:
            continue
        normalized = re.sub(r"[\s\-_]+", "_", text.casefold()).strip("_")
        if normalized:
            return normalized
    return None


def _owner_text(row):
    """Return the owner named on a row (stripped), or None when none is.

    A blank or unreadable owner falls through to the next owner key rather
    than shadowing a real name recorded under a later key.
    """
    if not isinstance(row, dict):
        return None
    for key in _OWNER_KEYS:
        value = _row_value(row, key)
        if value is _MISSING or value is None:
            continue
        text = _text(value)
        if text:
            return text
    return None


def _row_id_value(row):
    """Return a row's id value as carried on the row (not stringified).

    A blank string id falls through to the next id key; non-string ids such
    as ``0`` are kept exactly as carried.
    """
    if not isinstance(row, dict):
        return row
    for key in _ID_KEYS:
        value = _row_value(row, key)
        if value is _MISSING or value is None:
            continue
        if isinstance(value, str) and not value.strip():
            continue
        if isinstance(value, (bytes, bytearray)) and not bytes(value).strip():
            continue
        return value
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
    try:
        rid = item.get("id") if isinstance(item, dict) else None
    except Exception:  # noqa: BLE001 - an unreadable finding sorts as id-less
        rid = None
    text = _safe_str(rid)
    try:
        text = unicodedata.normalize("NFC", text)
    except Exception:  # noqa: BLE001 - sorting must never abort the scan
        text = _safe_str(rid)
    return (rid is None, text)


def _scan(report, agents):
    """Return every problem row in ``report``, sorted by id."""
    roster = _roster(agents)
    found = []
    for row in _rows_of(report):
        try:
            info = _classify(row, roster)
            rid = _row_id_value(row)
        except Exception:  # noqa: BLE001 - one unreadable row must not hide others
            info = (None, None, _NO_OWNER)
            rid = None
        if info is None:
            continue
        status, owner, reason = info
        found.append({
            "id": rid,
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