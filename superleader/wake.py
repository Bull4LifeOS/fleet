"""superleader.wake - one wake of a lead: what to answer, take, hand on, idle."""

try:
    from . import queue
except ImportError:  # pragma: no cover
    import queue

_ANSWER_PRIORITY = {
    'STOP': 0,
    'ALARM': 1,
    'FIX': 2,
    'HELP': 3,
    'MERGE': 4,
}


def _kind(dm):
    """Return the kind of a DM: its first whitespace-delimited word."""
    text = dm.get('text') if isinstance(dm, dict) else None
    if not isinstance(text, str):
        return ''
    parts = text.split()
    return parts[0] if parts else ''


def plan(inbox, rows, me):
    """Plan one wake of the lead ``me``.

    ``inbox`` is a list of DMs ``{'seq', 'sender', 'text'}``; ``rows`` are queue items carrying
    ``assignee`` and ``fits``. Returns ``{'answer', 'take', 'hand', 'idle'}``.

    ``answer`` lists DMs needing a reply, STOP then ALARM, FIX, HELP, MERGE, each group in
    ``seq`` order; ANSWER DMs need no answer. ``take`` is the single biggest row assigned to
    ``me``, or, if none, the biggest unassigned row whose ``fits`` holds ``me``. ``hand`` is the
    other unassigned rows whose ``fits`` names someone else, ranked by ``queue.rank``. ``idle``
    is true only when there is nothing to take and nothing to answer.
    """
    inbox = list(inbox or [])
    rows = list(rows or [])

    answer = [dm for dm in inbox if _kind(dm) in _ANSWER_PRIORITY]
    answer.sort(key=lambda dm: (_ANSWER_PRIORITY[_kind(dm)], dm.get('seq', 0)))

    assigned_to_me = [r for r in rows if r.get('assignee') == me]
    if assigned_to_me:
        take = queue.biggest(assigned_to_me)
    else:
        fits_me = [r for r in rows if not r.get('assignee') and me in (r.get('fits') or [])]
        take = queue.biggest(fits_me)

    hand_candidates = [
        r for r in rows
        if not r.get('assignee') and (r.get('fits') or []) and any(x != me for x in (r.get('fits') or []))
    ]
    if take is not None:
        hand_candidates = [r for r in hand_candidates if r is not take]
    hand = queue.rank(hand_candidates)

    idle = (take is None) and (not answer)
    return {'answer': answer, 'take': take, 'hand': hand, 'idle': idle}
