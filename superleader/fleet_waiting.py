"""superleader.fleet_waiting - rows waiting on the lead, with branch, sha and age.

``superleader.status`` already finds rows whose newest note is a READY line,
but its report reduces each one to an id and a number. A lead deciding what
to land needs more: which branch and sha to check, what the row is, and how
long it has waited. This module joins ``status`` note extraction (which
notes a row carries, in which order, and when the newest one was posted)
with ``ready_note.parse`` (what a READY line names), so every waiting row
can be shown in one line.
"""

import math

try:
    from . import ready_note, status
except ImportError:  # pragma: no cover - direct module import
    import ready_note, status


__all__ = ["waiting", "text"]


def _min_minutes(value):
    """Coerce ``min_minutes`` to a finite float, defaulting to 30 minutes.

    A bad threshold (``None``, a bool, text, NaN/infinity, a negative wait,
    or a value whose ``float()`` conversion itself raises) falls back to the
    30-minute default rather than raising or silently waiting on nothing.
    """
    if isinstance(value, bool) or value is None:
        return 30.0
    try:
        minutes = float(value)
    except Exception:  # noqa: BLE001 - any failed conversion means "bad threshold"
        return 30.0
    return minutes if math.isfinite(minutes) and minutes >= 0 else 30.0


def _title(row):
    """Return a row's title (``title``, else ``summary``, else ``name``), or None."""
    if not isinstance(row, dict):
        return None
    for key in ("title", "summary", "name"):
        try:
            value = row.get(key)
        except Exception:  # noqa: BLE001 - a damaged row must not raise here
            continue
        if value is None:
            continue
        try:
            title = str(value).strip()
        except Exception:  # noqa: BLE001 - unstringifiable title: try the next key
            continue
        if title:
            return title
    return None


def _row_id(row):
    """Return a row's id, reusing ``status`` and accepting the other id keys."""
    try:
        rid = status._row_id(row)
    except Exception:  # noqa: BLE001 - fall through to the other id keys
        rid = None
    if rid is not None:
        return rid
    if isinstance(row, dict):
        for key in ("task_id", "task", "uid", "key", "number", "slug"):
            try:
                value = row.get(key)
            except Exception:  # noqa: BLE001 - a damaged row must not raise here
                continue
            if value is not None:
                return value
    return None


def waiting(rows, now, min_minutes=30):
    """Return the rows waiting on the lead, oldest wait first.

    A row waits when its newest note (in the order and shapes understood
    by ``superleader.status``, including board events) is a READY line and
    that note was posted strictly more than ``min_minutes`` before ``now``.
    A later non-READY note (for example a FIX) therefore removes the wait.

    Each entry is a dict with ``id``, ``title``, ``branch``, ``sha``,
    ``age_minutes`` (also aliased as ``minutes``), ``at`` (the READY note's
    epoch time) and ``row`` (the original row). ``branch`` and ``sha`` come
    from ``superleader.ready_note.parse`` of the newest note: a malformed
    READY line still counts as a wait -- hiding it would hide work the lead
    owes -- with the missing parts as ``None`` instead of raising. A row
    with no usable note time has no provable age and is skipped, never
    raising. Bad ``rows``/``now``/``min_minutes`` values likewise yield an
    empty or default-filtered list rather than an exception.
    """
    threshold = _min_minutes(min_minutes)
    if rows is None or isinstance(rows, (str, bytes, dict)):
        return []
    # Read rows one at a time so a source that fails part-way (not just a
    # non-iterable) keeps the rows already read instead of raising.
    row_list = []
    try:
        for row in rows:
            row_list.append(row)
    except Exception:  # noqa: BLE001 - keep what was read before the failure
        pass

    found = []  # (note_time, sequence, entry); sequence keeps ties stable
    for sequence, row in enumerate(row_list):
        try:
            notes = status._row_notes(row)
            newest = status._newest_note(notes)
            if newest is None:
                continue
            parsed = ready_note.parse(status._note_text(newest))
            if parsed.get("kind") != "READY":
                continue
            age = status._age_minutes(newest, row, now)
            at = status._note_time(newest, row)
        except Exception:  # noqa: BLE001 - one damaged row must not hide the rest
            continue
        if age is None or at is None:
            continue
        try:
            age = float(age)
            at = float(at)
        except (TypeError, ValueError, OverflowError):
            continue
        if not (math.isfinite(age) and math.isfinite(at)):
            continue
        if age <= threshold:
            continue
        entry = {
            "id": _row_id(row),
            "title": _title(row),
            "branch": parsed.get("branch"),
            "sha": parsed.get("sha"),
            "age_minutes": age,
            "minutes": age,
            "at": at,
            "row": row,
        }
        found.append((at, sequence, entry))

    # Oldest first: the longest-waiting row leads the list.
    found.sort(key=lambda item: (item[0], item[1]))
    return [entry for _, _, entry in found]


def _one_line(value):
    """Coerce a line segment to single-line text, or ``-`` when empty."""
    if value is None:
        return "-"
    try:
        text = " ".join(str(value).replace("\r", " ").replace("\n", " ").split())
    except Exception:  # noqa: BLE001 - an unstringifiable field renders as '-'
        return "-"
    return text if text else "-"


def _age_text(entry):
    """Format an entry's waiting age as a compact number, or ``?`` if unknown."""
    try:
        value = entry.get("age_minutes")
        if value is None:
            value = entry.get("waiting_minutes")
        if value is None:
            value = entry.get("minutes")
        if value is None:
            value = entry.get("age")
    except Exception:  # noqa: BLE001 - a damaged entry has no readable age
        return "?"
    if isinstance(value, bool):
        return "?"
    try:
        minutes = float(value)
    except Exception:  # noqa: BLE001 - any failed conversion means "unknown age"
        return "?"
    return format(minutes, "g") if math.isfinite(minutes) else "?"


def text(waits):
    """Render :func:`waiting` output as one line per wait, oldest first.

    Each line carries the row id, its title when it has one, the branch and
    sha from its READY note (``-`` when a malformed READY named neither),
    and how many minutes it has waited. An empty (or ``None``) list renders
    as an empty string: no waits, no lines.
    """
    if waits is None or isinstance(waits, (str, bytes, dict)):
        return ""
    # Read entries one at a time so a source that fails part-way keeps the
    # lines already read instead of raising (or losing everything).
    entries = []
    try:
        for entry in waits:
            entries.append(entry)
    except Exception:  # noqa: BLE001 - keep what was read before the failure
        pass

    lines = []
    for entry in entries:
        try:
            if not isinstance(entry, dict):
                lines.append(_one_line(entry))
                continue
            parts = [entry.get("id")]
            title = entry.get("title")
            if title is not None:
                try:
                    differs = str(title) != str(entry.get("id"))
                except Exception:  # noqa: BLE001 - unstringifiable: show both sides
                    differs = True
                if differs:
                    parts.append(title)
            parts.append("branch=%s" % _one_line(entry.get("branch")))
            parts.append("sha=%s" % _one_line(entry.get("sha")))
            parts.append("waiting %sm" % _age_text(entry))
            lines.append("  ".join(_one_line(part) for part in parts))
        except Exception:  # noqa: BLE001 - one damaged entry must not lose the rest
            lines.append("-")
    return "\n".join(lines)
