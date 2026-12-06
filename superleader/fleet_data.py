"""superleader.fleet_data - normalize board rows and event-log events into one report.

A fleet report has several renderers (markdown, html, files, command). They all
need the same derived facts: who is assigned to what, which rows wait on the
lead, how many minutes each agent sat idle, which agents were busy without
landing a row, and how many rows were landed per hour. This module computes all
of them once, from plain rows and events, using :mod:`meter` and :mod:`status`,
with no network and no I/O beyond reading an optional events file.

The result is a plain dict of JSON-serializable, deterministically ordered values
so equal inputs always yield equal reports.
"""

import json
import time
from pathlib import Path

try:
    from . import events as _events_mod
except ImportError:  # pragma: no cover
    try:
        import events as _events_mod
    except ImportError:
        _events_mod = None

try:
    from . import meter as _meter_mod
except ImportError:  # pragma: no cover
    try:
        import meter as _meter_mod
    except ImportError:
        _meter_mod = None

try:
    from . import status as _status_mod
except ImportError:  # pragma: no cover
    try:
        import status as _status_mod
    except ImportError:
        _status_mod = None


_ROW_ID_KEYS = ("id", "row", "task_id", "task", "uid", "key", "number", "slug")
_OWNER_KEYS = ("assignee", "claimed_by", "owner", "agent", "assigned_to",
               "assigned", "assigned_to_agent")
_STATUS_KEYS = ("status", "state")
_EVENTS_INPUT_KEYS = ("events", "items", "data", "results", "rows", "tasks")
_ROWS_INPUT_KEYS = ("rows", "tasks", "items", "data", "results")


def _read_json_path(path):
    try:
        with open(path, "r", encoding="utf-8", newline=None) as handle:
            return json.load(handle)
    except (OSError, ValueError, TypeError):
        return None


def _coerce_now(value):
    if value is None:
        return None
    if isinstance(value, bool):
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
            return None
    return None


def _rows_from(value):
    """Accept a list, a dict wrapper, or a file path and return a list of rows."""
    if value is None:
        return []
    if isinstance(value, (str, Path)):
        path = Path(value).expanduser()
        if path.exists():
            loaded = _read_json_path(path)
            if loaded is not None:
                value = loaded
            else:
                return []
        else:
            return []
    if isinstance(value, dict):
        for key in _ROWS_INPUT_KEYS:
            candidate = value.get(key)
            if isinstance(candidate, list):
                return list(candidate)
        # A dict that looks like a single row.
        if any(k in value for k in _ROW_ID_KEYS) or "notes" in value or "events" in value:
            return [dict(value)]
        return []
    if isinstance(value, (list, tuple)):
        return list(value)
    return [value]


def _events_from(value):
    """Accept a list, a dict wrapper, a file path, or None and return events."""
    if value is None:
        return []
    if isinstance(value, (str, Path)):
        path = Path(value).expanduser()
        if not path.exists():
            return []
        loaded = _read_json_path(path)
        if isinstance(loaded, list):
            return list(loaded)
        if isinstance(loaded, dict):
            for key in _EVENTS_INPUT_KEYS:
                candidate = loaded.get(key)
                if isinstance(candidate, list):
                    return list(candidate)
        if _events_mod is not None and hasattr(_events_mod, "read"):
            try:
                result = list(_events_mod.read(str(path)))
                if result:
                    return result
            except Exception:  # noqa: BLE001 - never let reading hide a report
                pass
        return []
    if isinstance(value, dict):
        for key in _EVENTS_INPUT_KEYS:
            candidate = value.get(key)
            if isinstance(candidate, list):
                return list(candidate)
        return []
    if isinstance(value, (list, tuple)):
        return list(value)
    return [value]


def _row_id(row):
    if not isinstance(row, dict):
        return row
    for key in _ROW_ID_KEYS:
        if key in row and row.get(key) is not None:
            return row.get(key)
    return None


def _row_owner(row):
    if not isinstance(row, dict):
        return None
    for key in _OWNER_KEYS:
        if key in row and row.get(key) is not None:
            return row.get(key)
    return None


def _row_status(row):
    if not isinstance(row, dict):
        return None
    for key in _STATUS_KEYS:
        if key in row:
            return row.get(key)
    return None


def _normalize_row(row):
    if isinstance(row, dict):
        out = dict(row)
        if "id" not in out:
            rid = _row_id(row)
            if rid is not None:
                out["id"] = rid
        if "status" not in out and "state" in out:
            out["status"] = out.get("state")
        return out
    return {"id": row}


def _split_agents(value):
    if value is None:
        return None
    if isinstance(value, str):
        if "," in value:
            return [a.strip() for a in value.split(",") if a.strip()]
        value = value.strip()
        return [value] if value else []
    if isinstance(value, (list, tuple, set, frozenset)):
        return [str(x) if not isinstance(x, str) else x for x in value]
    return [value]


def _coerce_hours(value):
    try:
        v = float(value)
    except (TypeError, ValueError):
        return 2.0
    if v <= 0:
        return 2.0
    return v


def _agents_from_inputs(rows, events, agents):
    if agents is not None:
        result = _split_agents(agents)
        if result is None:
            result = []
        # de-dup preserving order
        seen = set()
        out = []
        for name in result:
            if name is None:
                continue
            key = str(name)
            if key in seen:
                continue
            seen.add(key)
            out.append(key)
        return out

    names = set()
    for e in (events or []):
        if isinstance(e, dict):
            a = e.get("agent")
            if a is not None:
                names.add(a)
    for row in (rows or []):
        if isinstance(row, dict):
            owner = _row_owner(row)
            if owner is not None:
                names.add(owner)
    return sorted(names, key=lambda x: str(x))


def _row_done_count(events):
    count = 0
    for e in (events or []):
        if isinstance(e, dict) and e.get("kind") == "row_done":
            count += 1
    return count


def collect(*args, **kwargs):
    """Collect rows and events into one normalized fleet report dict.

    Signature (all optional)::

        collect(rows=None, events=None, now=None, agents=None, hours=2, **kw)

    Positional arguments are interpreted as ``(rows, events, now, agents)``.
    ``rows``/``events`` may be lists, dict wrappers (``{"rows": [...]}``,
    ``{"tasks": [...]}``, ``{"events": [...]}``), or paths to JSON files.
    ``events`` may also be ``None`` or a missing path (treated as no events).

    Returns a JSON-serializable dict. Keys include at least: ``rows``,
    ``assignments``, ``lead_waits`` (alias ``ready_waiting``), ``idle_minutes``,
    ``busy_agents`` (alias ``busy_no_gain``), ``rows_landed_per_hour``,
    ``counts``, ``stale_claims``, ``no_work``, ``agents``, ``now``.
    """
    # Unpack positional args.
    rows_arg = kwargs.pop("rows", None)
    events_arg = kwargs.pop("events", None)
    now_arg = kwargs.pop("now", None)
    agents_arg = kwargs.pop("agents", None)
    hours_arg = kwargs.pop("hours", None)
    if hours_arg is None:
        hours_arg = kwargs.pop("window_hours", None)
    if hours_arg is None:
        hours_arg = kwargs.pop("window", None)
    if hours_arg is None:
        hours_arg = kwargs.pop("hours_window", 2)

    positional = list(args)
    if len(positional) >= 1 and rows_arg is None:
        rows_arg = positional.pop(0)
    if len(positional) >= 1 and events_arg is None:
        events_arg = positional.pop(0)
    if len(positional) >= 1 and now_arg is None:
        now_arg = positional.pop(0)
    if len(positional) >= 1 and agents_arg is None:
        agents_arg = positional.pop(0)
    if len(positional) >= 1 and hours_arg is None:
        try:
            hours_arg = positional.pop(0)
        except Exception:  # noqa: BLE001
            pass

    # Allow a single dict carrying both rows and events.
    if isinstance(rows_arg, dict) and events_arg is None and not any(
            k in rows_arg for k in _ROW_ID_KEYS) and ("rows" in rows_arg or "events" in rows_arg
            or "tasks" in rows_arg):
        if "rows" in rows_arg or "tasks" in rows_arg or "items" in rows_arg:
            events_candidate = rows_arg.get("events")
            rows_candidate = None
            for key in _ROWS_INPUT_KEYS:
                if key in rows_arg and key != "events":
                    rows_candidate = rows_arg.get(key)
                    break
            if rows_candidate is None:
                rows_candidate = rows_arg.get("rows")
            rows_arg = rows_candidate
            events_arg = events_candidate if events_arg is None else events_arg

    rows = _rows_from(rows_arg)
    events = _events_from(events_arg)

    now = _coerce_now(now_arg)
    if now is None:
        # Deterministic default: latest event time, else 0.
        ts = []
        for e in events:
            if isinstance(e, dict):
                t = e.get("t")
                if isinstance(t, (int, float)) and not isinstance(t, bool):
                    ts.append(float(t))
        now = max(ts) if ts else 0.0

    agents = _agents_from_inputs(rows, events, agents_arg)
    hours = _coerce_hours(hours_arg)

    normalized_rows = [_normalize_row(r) for r in rows]

    # Assignments: agent -> sorted list of row ids.
    assignments = {}
    for row in normalized_rows:
        owner = _row_owner(row)
        if owner is None:
            continue
        rid = _row_id(row)
        assignments.setdefault(str(owner), []).append(rid)
    for owner in list(assignments):
        # sort by string form for stability
        assignments[owner] = sorted(assignments[owner], key=lambda x: (x is None, "" if x is None else str(x)))

    # Sort agent keys for stable output.
    assignments = {k: assignments[k] for k in sorted(assignments, key=lambda x: str(x))}

    # Status report (lead waits, counts, stale claims, no work).
    if _status_mod is not None:
        try:
            rep = _status_mod.report(normalized_rows, now, agents=agents)
        except Exception:  # noqa: BLE001
            rep = {"counts": {}, "ready_waiting": [], "stale_claims": [], "no_work": [], "now": now}
    else:
        rep = {"counts": {}, "ready_waiting": [], "stale_claims": [], "no_work": [], "now": now}

    ready_waiting = list(rep.get("ready_waiting") or [])
    ready_waiting = [_normalize_row(r) if isinstance(r, dict) else r for r in ready_waiting]
    stale_claims = list(rep.get("stale_claims") or [])
    stale_claims = [_normalize_row(r) if isinstance(r, dict) else r for r in stale_claims]
    counts = rep.get("counts")
    if not isinstance(counts, dict):
        counts = {}
    no_work = list(rep.get("no_work") or [])

    # Idle minutes from meter.
    if _meter_mod is not None:
        try:
            idle = _meter_mod.idle_minutes(events, now)
        except Exception:  # noqa: BLE001
            idle = {}
    else:
        idle = {}
    idle_minutes = {}
    for key, value in (idle or {}).items():
        try:
            idle_minutes[key] = float(value)
        except (TypeError, ValueError):
            idle_minutes[key] = value

    # Busy agents from meter.
    if _meter_mod is not None:
        try:
            busy = _meter_mod.busy_no_gain(events, now, hours=hours)
        except TypeError:
            try:
                busy = _meter_mod.busy_no_gain(events, now)
            except Exception:  # noqa: BLE001
                busy = []
        except Exception:  # noqa: BLE001
            busy = []
    else:
        busy = []
    try:
        busy_agents = [x for x in busy]
    except Exception:  # noqa: BLE001
        busy_agents = list(busy or [])

    landed_total = _row_done_count(events)

    data = {
        "rows": normalized_rows,
        "assignments": assignments,
        "lead_waits": ready_waiting,
        "ready_waiting": ready_waiting,
        "idle_minutes": idle_minutes,
        "busy_agents": busy_agents,
        "busy_no_gain": busy_agents,
        "rows_landed_per_hour": landed_total,
        "landed_per_hour": landed_total,
        "rows_landed_total": landed_total,
        "counts": counts,
        "status_counts": counts,
        "stale_claims": stale_claims,
        "no_work": no_work,
        "agents": list(agents),
        "now": now,
        "events_count": len(events),
        "hours": hours,
    }

    # Lead-wait ids convenience.
    lead_wait_ids = []
    for r in ready_waiting:
        rid = _row_id(r) if isinstance(r, dict) else r
        lead_wait_ids.append(rid)
    data["lead_wait_ids"] = lead_wait_ids
    data["ready_waiting_ids"] = lead_wait_ids

    return data


# Aliases for callers that use other naming conventions.
build = collect
build_report = collect
report = collect
normalize = collect
collect_report = collect