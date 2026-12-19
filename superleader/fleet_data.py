"""superleader.fleet_data - normalize board rows and event-log events into one report.

A fleet report has several renderers (markdown, html, files, command). They all
need the same derived facts: who is assigned to what, which rows wait on the
lead, how many minutes each agent sat idle, which agents were busy without
landing a row, and how many rows were landed per hour. This module computes all
of them once, from plain rows and events, using :mod:`status` and its own
event-log scans, with no network and no I/O beyond reading an optional events
file.

The result is a plain dict of JSON-serializable, deterministically ordered values
so equal inputs always yield equal reports.
"""

import json
import math
import os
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
    # utf-8-sig decodes plain UTF-8 and also files saved with a BOM (common
    # from Windows editors). RecursionError: a pathologically nested JSON
    # document must degrade to "no data", never crash the report.
    try:
        with open(path, "r", encoding="utf-8-sig", newline=None) as handle:
            return json.load(handle)
    except (OSError, ValueError, TypeError, RecursionError):
        return None


def _safe_exists(path):
    """True when ``path`` exists; any I/O error reading it counts as missing."""
    try:
        return path.exists()
    except (OSError, TypeError, ValueError):
        return False


def _as_path(value):
    """Build a Path from a str/bytes/PathLike input (bytes via os.fsdecode)."""
    if isinstance(value, bytes):
        value = os.fsdecode(value)
    return Path(value).expanduser()


def _coerce_now(value):
    # Reject bools, non-finite values (inf/nan, which would poison the
    # JSON-serializable report), and ints too large for float (OverflowError).
    if value is None or isinstance(value, bool):
        return None
    if isinstance(value, (int, float)):
        try:
            result = float(value)
        except (TypeError, ValueError, OverflowError):
            return None
        return result if math.isfinite(result) else None
    if isinstance(value, str):
        value = value.strip()
        if not value:
            return None
        try:
            result = float(value)
        except ValueError:
            return None
        return result if math.isfinite(result) else None
    return None


def _rows_from(value):
    """Accept a list, a dict wrapper, or a file path and return a list of rows."""
    if value is None:
        return []
    if isinstance(value, (str, bytes, Path)):
        try:
            path = _as_path(value)
        except Exception:  # noqa: BLE001 - a bad path means no rows, not a crash
            return []
        if _safe_exists(path):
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
    # Any other iterable (generator, set, ...) is materialized; a scalar
    # stays a single bare row, as before.
    try:
        return list(value)
    except Exception:  # noqa: BLE001 - not iterable: treat as one bare row
        return [value]


def _events_from(value):
    """Accept a list, a dict wrapper, a file path, or None and return events."""
    if value is None:
        return []
    if isinstance(value, (str, bytes, Path)):
        try:
            path = _as_path(value)
        except Exception:  # noqa: BLE001 - a bad path means no events, not a crash
            return []
        if not _safe_exists(path):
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
    try:
        return list(value)
    except Exception:  # noqa: BLE001 - not iterable: treat as one bare event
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


def _json_safe_id(value, _depth=0):
    """Coerce a row id to a JSON-safe value, keeping ordinary ids untouched.

    Bytes decode as UTF-8 (errors replaced), non-finite floats and other
    exotic objects become their text form, sets become sorted lists, and
    containers nested past a small depth (including cyclic ones) collapse
    to a placeholder so the report stays serializable and always terminates.
    """
    if value is None or isinstance(value, (str, int, bool)):
        return value
    if isinstance(value, float):
        return value if math.isfinite(value) else str(value)
    if isinstance(value, bytes):
        return value.decode("utf-8", "replace")
    if _depth >= 8:
        return "..."
    if isinstance(value, list):
        return [_json_safe_id(v, _depth + 1) for v in value]
    if isinstance(value, tuple):
        return tuple(_json_safe_id(v, _depth + 1) for v in value)
    if isinstance(value, dict):
        out = {}
        for key, val in value.items():
            if isinstance(key, str):
                safe_key = key
            elif key is None or isinstance(key, (int, float, bool, bytes)):
                safe_key = _json_safe_id(key, _depth + 1)
            else:
                safe_key = str(key)
            out[safe_key] = _json_safe_id(val, _depth + 1)
        return out
    if isinstance(value, (set, frozenset)):
        return sorted((_json_safe_id(v, _depth + 1) for v in value), key=str)
    return str(value)


def _agent_label(value):
    """Hashable agent name for the derived roster: bytes decode, unhashable
    values (lists/dicts from messy input) fall back to their text form."""
    if isinstance(value, bytes):
        return value.decode("utf-8", "replace")
    try:
        hash(value)
    except Exception:  # noqa: BLE001 - unhashable name: use its text form
        return str(value)
    return value


def _owner_key(owner):
    """Assignments dict key for an owner (JSON object keys must be text)."""
    if isinstance(owner, bytes):
        return owner.decode("utf-8", "replace")
    return str(owner)


def _normalize_row(row):
    if isinstance(row, dict):
        out = dict(row)
        if "id" in out and out["id"] is not None:
            out["id"] = _json_safe_id(out["id"])
        elif "id" not in out:
            rid = _row_id(row)
            if rid is not None:
                out["id"] = _json_safe_id(rid)
        if "status" not in out and "state" in out:
            out["status"] = out.get("state")
        if "status" in out:
            # Counts are keyed by status, so it must be hashable and
            # JSON-safe: text-ify bytes, non-finite floats, containers
            # (unhashable) and any other exotic value. Plain str/int/
            # float/bool/None statuses pass through unchanged.
            status = out["status"]
            if isinstance(status, bytes):
                out["status"] = status.decode("utf-8", "replace")
            elif isinstance(status, float) and not math.isfinite(status):
                out["status"] = str(status)
            elif status is not None and not isinstance(status, (str, int, float, bool)):
                out["status"] = str(status)
        # Shallow field hygiene, same rationale: a bytes/non-finite/set/
        # exotic top-level field value (e.g. ``assignee=b"a"``) must not
        # break the JSON-serializable report. Nested structures and all
        # ordinary values pass through untouched.
        for key, val in list(out.items()):
            if isinstance(val, bytes):
                out[key] = val.decode("utf-8", "replace")
            elif isinstance(val, float) and not math.isfinite(val):
                out[key] = str(val)
            elif isinstance(val, (set, frozenset)):
                out[key] = _json_safe_id(val)
            elif val is not None and not isinstance(val, (str, int, float, bool, list, tuple, dict)):
                out[key] = str(val)
        return out
    return {"id": _json_safe_id(row)}


def _split_agents(value):
    if value is None:
        return None
    if isinstance(value, bytes):
        value = value.decode("utf-8", "replace")
    if isinstance(value, str):
        if "," in value:
            return [a.strip() for a in value.split(",") if a.strip()]
        value = value.strip()
        return [value] if value else []
    if isinstance(value, (list, tuple, set, frozenset)):
        out = []
        for x in value:
            if x is None:
                continue
            if isinstance(x, str):
                out.append(x)
            elif isinstance(x, bytes):
                out.append(x.decode("utf-8", "replace"))
            else:
                out.append(str(x))
        return out
    # Any other iterable (generator, dict keys, ...) is materialized;
    # a scalar agent stays a single name, as before.
    try:
        return _split_agents(list(value))
    except Exception:  # noqa: BLE001 - not iterable: one bare agent name
        return [str(value)]


def _coerce_hours(value):
    # Reject bools (True would silently become 1.0), non-finite values and
    # ints too large for float; all fall back to the 2-hour default window.
    if isinstance(value, bool):
        return 2.0
    try:
        v = float(value)
    except (TypeError, ValueError, OverflowError):
        return 2.0
    if not math.isfinite(v) or v <= 0:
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
                names.add(_agent_label(a))
    for row in (rows or []):
        if isinstance(row, dict):
            owner = _row_owner(row)
            if owner is not None:
                names.add(_agent_label(owner))
    return sorted(names, key=lambda x: str(x))


def _row_done_count(events):
    count = 0
    for e in (events or []):
        if isinstance(e, dict) and e.get("kind") == "row_done":
            count += 1
    return count


def _idle_minutes_fast(events, now):
    """Linear-time idle minutes over an event log.

    One reverse pass remembers each agent's next ``start`` time, so every
    ``idle`` event resolves in O(1) instead of scanning forward (a long
    all-idle log stays linear in ``fleet_data.collect``). Failure behaviour:
    a non-dict event or a non-numeric ``t`` raises, and the caller falls
    back to ``{}``.
    """
    totals = {}
    next_start = {}
    for e in reversed(events):
        kind = e.get("kind")
        if kind == "start":
            try:
                next_start[e.get("agent")] = e.get("t")
            except TypeError:
                pass  # unhashable agent can never match a hashable idle agent
        elif kind == "idle":
            agent = e.get("agent")
            totals.setdefault(agent, 0.0)
            end_t = next_start.get(agent) if agent in next_start else None
            if end_t is None:
                end_t = now
            duration = end_t - e.get("t")
            if duration < 0:
                duration = 0
            totals[agent] += duration / 60.0
    return totals


def _busy_no_gain(events, now, hours):
    """Agents with ``start``/``end`` activity in the window but no ``row_done``.

    The window is ``[now - hours * 3600, now]``; an agent counts as busy with
    no gain when it has ``start``/``end`` activity inside the window and no
    ``row_done`` in that same window. Records with an unusable timestamp or
    agent are skipped, never raised; ``now`` and ``hours`` arrive already
    coerced by :func:`collect`. Returns a list sorted by agent name.
    """
    cutoff = now - hours * 3600.0
    activity = set()
    done = set()
    for e in events:
        if not isinstance(e, dict):
            continue
        t = e.get("t")
        if isinstance(t, bool) or not isinstance(t, (int, float)):
            continue
        try:
            if not math.isfinite(float(t)) or t < cutoff or t > now:
                continue
        except (OverflowError, TypeError, ValueError):
            continue  # a huge int past float range is not a usable stamp
        agent = e.get("agent")
        if agent is None:
            continue
        try:
            hash(agent)
        except TypeError:
            continue  # an unhashable agent can never be a result entry
        kind = e.get("kind")
        if kind in ("start", "end"):
            activity.add(agent)
        elif kind == "row_done":
            done.add(agent)
    out = [agent for agent in activity if agent not in done]
    out.sort(key=str)
    return out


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
                t = _coerce_now(e.get("t"))
                if t is not None:
                    ts.append(t)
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
        assignments.setdefault(_owner_key(owner), []).append(rid)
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

    # Idle minutes from the module's own linear-time scan, at every log size.
    try:
        idle = _idle_minutes_fast(events, now)
    except Exception:  # noqa: BLE001 - a damaged log means no idle numbers
        idle = {}
    idle_minutes = {}
    for key, value in (idle or {}).items():
        try:
            idle_minutes[key] = float(value)
        except (TypeError, ValueError):
            idle_minutes[key] = value

    # Busy agents from the module's own window scan (see _busy_no_gain).
    try:
        busy_agents = _busy_no_gain(events, now, hours)
    except Exception:  # noqa: BLE001 - a damaged log means no busy list
        busy_agents = []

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