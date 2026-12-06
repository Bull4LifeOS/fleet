"""superleader.loop - one wake of a lead end to end against the board.

A lead's wake reads its assigned work and the open work, plans what to answer, take
and hand on, claims the row it takes, and leaves one note recording the wake. This
module is the glue that turns the board, queue and wake modules into one runnable
lead step, so a lead can be driven by a clock instead of by hand.
"""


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


def _to_item(row):
    """Copy a board row into a queue item, defaulting score and cost to 1."""
    if not isinstance(row, dict):
        return row
    item = dict(row)
    if 'score' not in item or item.get('score') is None:
        item['score'] = 1
    if 'cost' not in item or item.get('cost') is None:
        item['cost'] = 1
    return item


def run_once(board, me, inbox=(), events_path=None):
    """Run one wake of lead ``me`` against ``board``.

    Reads rows assigned to ``me`` and the open rows, builds a :func:`wake.plan`,
    claims the row it takes (if any) and posts one ``WAKE`` note on it. Returns
    the plan with an added ``claimed`` key (the claimed id or ``None``), or
    ``{"error": str}`` when the board raises :class:`BoardError`.
    """
    try:
        assigned = board.rows(assignee=me)
        open_rows = board.rows(status='open')
    except BoardError as exc:
        return {'error': str(exc)}

    rows = []
    for row in list(assigned or []):
        rows.append(_to_item(row))
    for row in list(open_rows or []):
        rows.append(_to_item(row))

    plan = _wake_mod.plan(inbox, rows, me)

    claimed = None
    take = plan.get('take') if isinstance(plan, dict) else None
    if isinstance(take, dict):
        take_id = take.get('id')
    else:
        take_id = take

    if take_id is not None and not (isinstance(plan, dict) and plan.get('idle')):
        try:
            board.claim(take_id)
            if events_path is not None:
                events.append(events_path, 'start', me, row=take_id)
            answers = len(plan.get('answer', []) or [])
            handed = len(plan.get('hand', []) or [])
            board.note(take_id, 'WAKE %s: took %s, answers %d, handed %d'
                       % (me, take_id, answers, handed))
            claimed = take_id
        except BoardError as exc:
            return {'error': str(exc)}

    if events_path is not None and isinstance(plan, dict) and plan.get('idle'):
        events.append(events_path, 'idle', me)

    result = dict(plan) if isinstance(plan, dict) else {'plan': plan}
    result['claimed'] = claimed
    return result
