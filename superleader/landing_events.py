"""superleader.landing_events - record each landing pass outcome in the event log.

The fleet views (``meter``, ``fleet_rate``, ``fleet_data``) read the shared
event log, but only ``loop`` fed it: ``landing_process`` decided what happened
to every queued row and nothing wrote it down, so a landed row left no
``row_done`` event and the log under-reported what the fleet actually landed.
This module closes that gap: after one landing pass it appends its results to
the log, so the readers see the real landed rows and what stopped the rest.

One call per pass::

    process_result, counts = landing_events.process_and_record(
        queue_path, repo, agent, events_path=events_path)
    counts  # {"row_done": <landed>, "note": <send_back/conflict/hold/error>}

A landed result becomes one ``row_done`` event with the row id as ``row``; any
other outcome becomes one ``note`` event carrying ``outcome`` and ``reason``,
because a lead needs the stopping reason, not just the count. Results without a
row id are skipped, and a missing or ``None`` events path writes nothing. Only
the standard library is used.
"""

try:
    from . import events as _events_mod
    from . import landing_process as _landing_process
except ImportError:  # pragma: no cover - exercised only without the package
    import events as _events_mod
    import landing_process as _landing_process

__all__ = ["record_results", "process_and_record"]

_LANDED = "landed"
_ROW_KEYS = ("row", "row_id", "id")
_STATUS_KEYS = ("status", "outcome")


def _row_id(result):
    """Return the result's row id, or ``None`` when it carries none.

    The row id is read under the names ``landing_process`` rows use
    (``row``, ``row_id``, ``id``), so plain dicts and ``RowResult`` objects
    alike are recorded. An empty string counts as no id: a row the pass
    could not name must not be logged under a blank ``row``.
    """
    for key in _ROW_KEYS:
        try:
            value = result.get(key)
        except Exception:  # noqa: BLE001 - a bad mapping has no usable id
            continue
        if value:
            return value
    return None


def _status(result):
    """Return the result's outcome word, normalised, or ``""`` when absent.

    ``status`` and its ``outcome`` alias name the same field on a
    ``RowResult``; the word is lower-cased and de-spaced so ``"Landed"``
    still maps to the ``row_done`` event.
    """
    for key in _STATUS_KEYS:
        try:
            value = result.get(key)
        except Exception:  # noqa: BLE001 - a bad mapping has no status
            continue
        if value:
            try:
                return str(value).strip().lower().replace("-", "_").replace(" ", "_")
            except Exception:  # noqa: BLE001 - an unusable status is none
                return ""
    return ""


def _reason(result):
    """Return the result's reason as a string (``""`` when there is none)."""
    try:
        value = result.get("reason")
    except Exception:  # noqa: BLE001 - a bad mapping simply has no reason
        return ""
    if value is None:
        return ""
    try:
        return str(value)
    except Exception:  # noqa: BLE001 - a broken __str__ is no reason at all
        return ""


def _as_results(results):
    """Return *results* as an iterable of result rows, tolerating junk input.

    ``None``, a bare string/bytes and other non-iterables become ``[]``, so
    one odd call cannot crash a landing pass that already decided its rows.
    """
    if results is None or isinstance(results, (str, bytes, bytearray)):
        return []
    try:
        iter(results)
    except TypeError:
        return []
    return results


def record_results(results, events_path, agent, now=None):
    """Append one event per landing result to the log at ``events_path``.

    A result whose outcome is ``landed`` becomes one ``row_done`` event with
    its row id as ``row``; a ``send_back``, ``conflict``, ``hold`` or
    ``error`` result becomes one ``note`` event also carrying ``outcome``
    and ``reason``. ``now`` pins every event's timestamp (the current time
    is used when it is not given). Returns the counts written by kind,
    ``{"row_done": n, "note": n}``.

    A missing or ``None`` events path writes nothing and returns zero
    counts, and a result without a row id (or without an outcome) is
    skipped: an unnameable row must not appear in the log at all. An I/O
    failure propagates as :class:`OSError`, so the caller knows the
    outcome was not recorded (``events.append``'s own contract).
    """
    counts = {"row_done": 0, "note": 0}
    if not events_path:
        return counts
    for result in _as_results(results):
        row = _row_id(result)
        status = _status(result)
        if row is None or not status:
            continue
        if status == _LANDED:
            _events_mod.append(events_path, "row_done", agent, row=row, t=now)
            counts["row_done"] += 1
        else:
            _events_mod.append(
                events_path, "note", agent, row=row, t=now,
                outcome=status, reason=_reason(result),
            )
            counts["note"] += 1
    return counts


def process_and_record(queue_path, repo, agent, board=None, events_path=None,
                       notes_by_row=None, timeout=None, main_branch=None):
    """Run one landing pass and record its outcomes in the event log.

    Runs :func:`landing_process.process_queue` over ``queue_path`` exactly
    as a lander would, then :func:`record_results` on its results against
    ``events_path``. Returns ``(process_result, counts)``: the pass result
    itself (which also carries its own per-outcome counts) together with
    the events written by kind. With no ``events_path`` the pass still
    runs, nothing is logged and the counts are zero.
    """
    process_result = _landing_process.process_queue(
        queue_path, repo, board=board, notes_by_row=notes_by_row,
        timeout=timeout, main_branch=main_branch,
    )
    counts = record_results(process_result.results, events_path, agent)
    return process_result, counts