"""superleader.loop - one wake of a lead end to end against the board.

A lead's wake reads its assigned work and the open work, plans what to answer, take
and hand on, claims the row it takes, and leaves one note recording the wake. This
module is the glue that turns the board, queue and wake modules into one runnable
lead step, so a lead can be driven by a clock instead of by hand.
"""


import math


try:
    from . import board as _board_mod
except ImportError:  # pragma: no cover
    import board as _board_mod

try:
    from . import wake as _wake_mod
except ImportError:  # pragma: no cover
    import wake as _wake_mod

try:
    from . import events as _events_mod
except ImportError:  # pragma: no cover
    import events as _events_mod


BoardError = _board_mod.BoardError
board = _board_mod
wake = _wake_mod
events = _events_mod


def _error_text(exc):
    """Return the text for an ``{"error": ...}`` result for ``exc``.

    Falls back to the exception class name so the error is never an empty
    string, because callers treat a falsy error as success.
    """
    text = str(exc).strip()
    return text or type(exc).__name__


def _as_list(value):
    """Materialise messy board/inbox input as a list of rows or DMs.

    ``None`` and non-iterable scalars become ``[]``, a single dict becomes
    a one-item list, and strings/bytes become ``[]`` rather than being
    iterated character by character. Other iterables are listed; an
    iterator that raises mid-stream propagates so the caller can report
    it as an error instead of acting on a silently truncated list.
    """
    if value is None:
        return []
    if isinstance(value, dict):
        return [value]
    if isinstance(value, (str, bytes)):
        return []
    try:
        iterator = iter(value)
    except TypeError:
        return []
    return list(iterator)


def _finite_or(value, default):
    """Return ``value`` if queue can rank it, else ``default``.

    Queue ranks with ``float(...)``, which raises on non-numeric types and
    huge ints, and lets nan/inf poison the ranking, so only a finite
    float-convertible value is kept (unchanged, preserving valid input).
    """
    try:
        number = float(value)
    except (TypeError, ValueError, OverflowError):
        return default
    return value if math.isfinite(number) else default


def _to_item(row):
    """Copy a board row into a queue item, defaulting score and cost to 1.

    Score, cost and age_h values the queue cannot rank (non-numeric or
    non-finite) fall back to 1, 1 and 0, and ``fits`` is normalised to a
    list, so one messy row cannot crash the wake or substring-match an
    agent name. The board's own row dict is never mutated.
    """
    if not isinstance(row, dict):
        return row
    item = dict(row)
    if 'score' not in item or item.get('score') is None:
        item['score'] = 1
    else:
        item['score'] = _finite_or(item['score'], 1)
    if 'cost' not in item or item.get('cost') is None:
        item['cost'] = 1
    else:
        item['cost'] = _finite_or(item['cost'], 1)
    if 'age_h' in item and item.get('age_h') is not None:
        item['age_h'] = _finite_or(item['age_h'], 0)
    if 'fits' in item and item.get('fits') is not None:
        fits = item['fits']
        if isinstance(fits, str):
            item['fits'] = [fits]
        elif isinstance(fits, (list, tuple, set, frozenset)):
            item['fits'] = list(fits)
        else:
            try:
                item['fits'] = list(fits)
            except TypeError:
                item['fits'] = []
    return item


def _count(value):
    """Return ``len(value)`` for a sized plan section, else 0.

    A plan whose ``answer``/``hand`` is a wrong type (e.g. an int) must
    not crash the wake after the claim has already succeeded.
    """
    if value is None:
        return 0
    try:
        return len(value)
    except TypeError:
        return 0


def _append_event(events_path, kind, me, row=None):
    """Best-effort append to the event log; never raises, never blocks a wake.

    Logging is secondary to claiming and noting, so an empty or wrong-type
    path, a directory, or any I/O failure in the log is skipped rather
    than losing a successful claim or crashing an idle wake.
    """
    try:
        if not events_path:
            return
        if row is None:
            events.append(events_path, kind, me)
        else:
            events.append(events_path, kind, me, row=row)
    except Exception:  # noqa: BLE001 - event logging must not break the wake
        return


def run_once(board, me, inbox=(), events_path=None):
    """Run one wake of lead ``me`` against ``board``.

    Reads rows assigned to ``me`` and the open rows, builds a :func:`wake.plan`,
    claims the row it takes (if any) and posts one ``WAKE`` note on it. Returns
    the plan with an added ``claimed`` key (the claimed id or ``None``), or
    ``{"error": str}`` when the board raises :class:`BoardError`. Messy
    input (wrong types, failing iterators, an unwritable event log) is
    likewise contained: board/planning failures return ``{"error": ...}``
    and event logging is best-effort, so a wake never crashes on it.
    """
    try:
        assigned = board.rows(assignee=me)
        open_rows = board.rows(status='open')
        rows = []
        for row in _as_list(assigned):
            rows.append(_to_item(row))
        for row in _as_list(open_rows):
            rows.append(_to_item(row))
    except Exception as exc:  # noqa: BLE001 - board/network failure is an error result
        return {'error': _error_text(exc)}

    try:
        plan = _wake_mod.plan(_as_list(inbox), rows, me)
    except Exception as exc:  # noqa: BLE001 - planning failure is an error result
        return {'error': _error_text(exc)}

    claimed = None
    take = plan.get('take') if isinstance(plan, dict) else None
    if isinstance(take, dict):
        take_id = take.get('id')
    else:
        take_id = take

    claimable = take_id is not None and not (
        isinstance(take_id, str) and take_id == '')
    if claimable and not (isinstance(plan, dict) and plan.get('idle')):
        try:
            board.claim(take_id)
        except Exception as exc:  # noqa: BLE001 - board failure is an error result
            return {'error': _error_text(exc)}
        _append_event(events_path, 'start', me, row=take_id)
        try:
            answers = _count(plan.get('answer') if isinstance(plan, dict) else None)
            handed = _count(plan.get('hand') if isinstance(plan, dict) else None)
            board.note(take_id, 'WAKE %s: took %s, answers %d, handed %d'
                       % (me, take_id, answers, handed))
        except Exception as exc:  # noqa: BLE001 - board failure is an error result
            return {'error': _error_text(exc)}
        claimed = take_id

    if isinstance(plan, dict) and plan.get('idle'):
        _append_event(events_path, 'idle', me)

    result = dict(plan) if isinstance(plan, dict) else {'plan': plan}
    result['claimed'] = claimed
    return result
