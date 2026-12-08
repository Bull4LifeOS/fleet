"""superleader.fleet_diff - what changed between two fleet reports.

At each wake a lead collects a fresh fleet report with
``superleader.fleet_data.collect`` and would otherwise reread every section
to spot the changes. This module compares two such report dicts and returns
just the differences -- rows that appeared or vanished, lead waits that
opened or cleared, rows that newly landed, and how each agent's idle
minutes moved -- plus a markdown rendering of those differences. Pure
functions over plain dicts: no files, no network.
"""

import math
import sys

__all__ = ["diff", "render"]

# Statuses that mean the work is landed and over. The same vocabulary the
# fleet renderers count as landed work.
_LANDED_STATUSES = frozenset(("landed", "done", "merged", "closed"))

# Id keys tried, in order, matching ``superleader.fleet_data`` so rows from
# any board shape identify the same way here as in the report itself.
_ROW_ID_KEYS = ("id", "row", "task_id", "task", "uid", "key", "number", "slug")

# Status keys tried, in order, again matching ``fleet_data``.
_STATUS_KEYS = ("status", "state")


def _safe_str(value):
    """Return ``str(value)``, or a placeholder when a value cannot be printed."""
    try:
        return str(value)
    except Exception:  # noqa: BLE001 - a bad value must not crash the wake loop
        return "<unprintable>"


def _items(value):
    """Return ``value`` as a list of items.

    Any iterable (list, tuple, set, generator, range, ...) is materialised;
    strings, bytes, bytearrays and dicts stay single items, as does any
    non-iterable, preserving the single-value shapes callers already use.
    An iterable that raises while being read is treated as empty.
    """
    if isinstance(value, (str, bytes, bytearray, dict)):
        return [value]
    try:
        iterator = iter(value)
    except TypeError:
        return [value]
    except Exception:  # noqa: BLE001 - an unusable iterator is an empty one
        return []
    try:
        return list(iterator)
    except Exception:  # noqa: BLE001 - see above
        return []


def _report_dict(report):
    """Return ``report`` as a dict, treating anything unusable as empty."""
    if isinstance(report, dict):
        return report
    if isinstance(report, (str, bytes, bytearray)):
        return {}
    try:
        iterator = iter(report)
    except Exception:  # noqa: BLE001 - not a rows shorthand: no rows
        return {}
    try:
        return {"rows": list(iterator)}
    except Exception:  # noqa: BLE001 - an unusable iterable has no rows
        return {}


def _row_id(row):
    """Return a row's id: from its id keys when a dict, else the row itself."""
    if isinstance(row, dict):
        for key in _ROW_ID_KEYS:
            if key in row and row.get(key) is not None:
                return row.get(key)
        return None
    return row


def _unique(values):
    """Return ``values`` de-duplicated, keeping first-seen order."""
    seen = set()
    out = []
    for value in values:
        try:
            if value in seen:
                continue
            seen.add(value)
        except Exception:  # noqa: BLE001 - unhashable/uncomparable: equality scan
            try:
                if value in out:
                    continue
            except Exception:  # noqa: BLE001 - cannot compare: keep the value
                pass
        out.append(value)
    return out


def _sorted(values):
    """Return ``values`` sorted deterministically.

    Natural order is used when the values are mutually comparable (the
    usual all-strings or all-ints case); mixed-type ids fall back to a
    string sort so the result never depends on input order.
    """
    try:
        return sorted(values)
    except Exception:  # noqa: BLE001 - mixed/uncomparable types: text sort
        return sorted(
            values,
            key=lambda v: (_safe_str(type(v).__name__), _safe_str(v)),
        )


def _sorted_unique(values):
    """Return the non-None ``values`` de-duplicated and sorted."""
    return _sorted(_unique([v for v in values if v is not None]))


def _rows_by_id(report):
    """Map each row id in a report to its row; rows without an id are skipped.

    When an id appears twice the later row wins, matching how a rebuilt
    report supersedes the row it replaces.
    """
    raw = report.get("rows") if isinstance(report, dict) else None
    rows = [] if raw is None else _items(raw)
    by_id = {}
    for row in rows:
        rid = _row_id(row)
        if rid is None:
            continue
        try:
            hash(rid)
        except Exception:  # noqa: BLE001 - unhashable id: skip the row
            continue
        by_id[rid] = row
    return by_id


def _row_status(row):
    """Return a row's status lowercased and stripped, or None when absent.

    A status key that is present but None, blank, bytes-undecodable in text
    form, or unprintable does not mask the next alias key, matching how
    ``_row_id`` falls through a None id to the next id key. Bytes statuses
    are decoded as UTF-8 (replacement characters on errors).
    """
    if not isinstance(row, dict):
        return None
    for key in _STATUS_KEYS:
        if key not in row:
            continue
        value = row.get(key)
        if value is None:
            continue
        if isinstance(value, (bytes, bytearray)):
            text = bytes(value).decode("utf-8", "replace")
        else:
            try:
                text = str(value)
            except Exception:  # noqa: BLE001 - unprintable status: try next key
                continue
        text = text.strip().lower()
        if text:
            return text
    return None


def _is_landed(row):
    """True when a row's status says its work is finished."""
    return _row_status(row) in _LANDED_STATUSES


def _ids_from(value):
    """Extract ids from a wait list whose entries may be rows or bare ids."""
    if value is None:
        return []
    ids = []
    for item in _items(value):
        rid = _row_id(item)
        if rid is not None:
            ids.append(rid)
    return ids


def _lead_wait_ids(report):
    """Return the ids a report says are waiting on the lead.

    ``lead_wait_ids`` wins when present (even when empty), because
    ``fleet_data.collect`` writes it alongside ``lead_waits`` and the id
    list is the canonical form; otherwise ids are read from the
    ``lead_waits`` rows. The ``ready_waiting`` aliases ``collect`` also
    writes are a last resort when neither primary field is present.
    """
    if not isinstance(report, dict):
        return []
    if "lead_wait_ids" in report and report.get("lead_wait_ids") is not None:
        return _ids_from(report.get("lead_wait_ids"))
    if "lead_waits" in report and report.get("lead_waits") is not None:
        return _ids_from(report.get("lead_waits"))
    if "ready_waiting_ids" in report and report.get("ready_waiting_ids") is not None:
        return _ids_from(report.get("ready_waiting_ids"))
    if "ready_waiting" in report and report.get("ready_waiting") is not None:
        return _ids_from(report.get("ready_waiting"))
    return []


def _id_set(values):
    """Return ``values`` as a set, skipping any unhashable id."""
    out = set()
    for value in values:
        try:
            out.add(value)
        except Exception:  # noqa: BLE001 - unhashable id: skip it
            continue
    return out


def _number(value):
    """Coerce an idle-minutes value to a finite float, else 0.0."""
    if value is None or isinstance(value, bool):
        return 0.0
    try:
        number = float(value)
    except Exception:  # noqa: BLE001 - any unconvertible value counts as zero
        return 0.0
    return number if math.isfinite(number) else 0.0


def _idle_minutes(report):
    """Return a report's ``idle_minutes`` mapping as agent -> float."""
    raw = report.get("idle_minutes") if isinstance(report, dict) else None
    if not isinstance(raw, dict):
        return {}
    out = {}
    for agent, value in raw.items():
        try:
            hash(agent)
        except Exception:  # noqa: BLE001 - unhashable agent name: skip it
            continue
        out[agent] = _number(value)
    return out


def _idle_delta(before, after):
    """Return per-agent idle change (after minus before), agents sorted.

    An agent missing from one report counts as zero minutes there.
    Agents whose idle time did not move are omitted so that equal
    reports produce an empty delta. A change too large for a finite
    float (e.g. 1e308 minus -1e308) is clamped to the largest finite
    float, keeping its sign, so deltas stay finite like their inputs.
    """
    before_idle = _idle_minutes(before)
    after_idle = _idle_minutes(after)
    delta = {}
    for agent in _sorted(list(set(before_idle) | set(after_idle))):
        change = after_idle.get(agent, 0.0) - before_idle.get(agent, 0.0)
        if change == 0 or math.isnan(change):
            continue
        if not math.isfinite(change):
            change = math.copysign(sys.float_info.max, change)
        delta[agent] = int(change) if float(change).is_integer() else change
    return delta


def diff(before, after):
    """Compare two ``fleet_data.collect`` report dicts.

    Returns a dict with sorted ``new_rows`` (ids only in ``after``),
    ``gone_rows`` (ids only in ``before``), ``new_lead_waits`` and
    ``cleared_lead_waits`` (from ``lead_wait_ids`` when present, else
    ``lead_waits``), ``newly_landed`` (ids whose status is landed, done,
    merged or closed in ``after`` but was not landed in ``before`` --
    including a row first seen already landed), and ``idle_delta``
    (per-agent idle minutes, after minus before, a missing agent
    counting as zero, unchanged agents omitted). Equal reports give
    empty lists and an empty ``idle_delta``.
    """
    before_rep = _report_dict(before)
    after_rep = _report_dict(after)

    before_rows = _rows_by_id(before_rep)
    after_rows = _rows_by_id(after_rep)
    before_ids = set(before_rows)
    after_ids = set(after_rows)

    before_waits = _id_set(_lead_wait_ids(before_rep))
    after_waits = _id_set(_lead_wait_ids(after_rep))

    newly_landed = [
        rid for rid, row in after_rows.items()
        if _is_landed(row)
        and not (rid in before_rows and _is_landed(before_rows[rid]))
    ]

    return {
        "new_rows": _sorted_unique(after_ids - before_ids),
        "gone_rows": _sorted_unique(before_ids - after_ids),
        "new_lead_waits": _sorted_unique(after_waits - before_waits),
        "cleared_lead_waits": _sorted_unique(before_waits - after_waits),
        "newly_landed": _sorted_unique(newly_landed),
        "idle_delta": _idle_delta(before_rep, after_rep),
    }


def _format_delta(value):
    """Format an idle delta with its sign, e.g. ``+15`` or ``-2.5``."""
    if isinstance(value, bool):
        return str(value)
    try:
        number = float(value)
    except Exception:  # noqa: BLE001 - unconvertible values print as themselves
        return _safe_str(value)
    if not math.isfinite(number):
        return _safe_str(value)
    return "%+g" % number


def _display(value):
    """Return one-line display text for an id or agent in rendered output.

    Control characters (newlines, CR, tab, NUL, DEL, ...) become spaces so
    a messy id can never split the one-bullet-per-group markdown lines or
    forge extra bullets; everything else, including unicode and Windows
    path backslashes, is preserved verbatim.
    """
    text = _safe_str(value)
    return "".join(ch if ch >= " " and ch != "\x7f" else " " for ch in text)


def render(diff):
    """Render a :func:`diff` result as markdown bullets, one per group.

    Only non-empty groups are shown, in a fixed order with ids and
    agents sorted, so equal diffs always render identically. An empty
    diff renders as ``- No changes``.
    """
    if not isinstance(diff, dict):
        return "- No changes"

    lines = []
    groups = (
        ("New rows", "new_rows"),
        ("Gone rows", "gone_rows"),
        ("New lead waits", "new_lead_waits"),
        ("Cleared lead waits", "cleared_lead_waits"),
        ("Newly landed", "newly_landed"),
    )
    for label, key in groups:
        ids = _sorted_unique(_ids_from(diff.get(key)))
        if ids:
            shown = ", ".join(_display(rid) for rid in ids)
            lines.append("- %s: %s" % (label, shown))

    idle = diff.get("idle_delta")
    if isinstance(idle, dict) and idle:
        parts = [
            "%s %s minutes" % (_display(agent), _format_delta(idle[agent]))
            for agent in _sorted(list(idle))
        ]
        if parts:
            lines.append("- Idle delta: %s" % ", ".join(parts))

    if not lines:
        return "- No changes"
    return "\n".join(lines)
