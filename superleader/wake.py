"""superleader.wake - one wake of a lead: what to answer, take, hand on, idle.

One wake answers the DMs that need it, takes the biggest row this lead holds
(or the biggest unassigned row whose fits name it), hands the rest on, and
reports when it is idle.
"""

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
    # A byte-order mark glued to the first word (common in files edited on
    # Windows) is not part of the word: '\ufeffHELP' must still read as HELP.
    parts = [word.lstrip('\ufeff') for word in text.split()]
    parts = [word for word in parts if word]
    return parts[0] if parts else ''


def _seq(dm):
    """Coerce a DM's seq to an int for sorting; missing/None become 0."""
    if not isinstance(dm, dict):
        return 0
    value = dm.get('seq', 0)
    if value is None:
        return 0
    if isinstance(value, bool):
        return int(value)
    if isinstance(value, int):
        return value
    try:
        return int(value)
    except (TypeError, ValueError, OverflowError):
        # OverflowError covers int(float('inf')): an infinite seq counts as 0.
        return 0


def _as_list(value):
    """Return ``value`` as a list, or [] for None, a string/dict, or a non-iterable.

    A messy board export can hand ``plan`` a bare string or an int where a
    collection of DMs/rows belongs; iterating a string would yield characters
    and iterating an int crashes, so both count as no input instead.
    """
    if value is None or isinstance(value, (str, bytes, bytearray, dict)):
        return []
    try:
        return list(value)
    except TypeError:
        return []


def _fits(row):
    """Return a row's ``fits`` names as a tuple; only a real collection counts.

    A string ``fits`` is not a collection of names: ``me in 'abc'`` would be a
    substring test and 'other' would iterate character by character. Anything
    that is not a list/tuple/set/frozenset (None, a number, a string, a dict)
    therefore names nobody, instead of crashing or matching by accident.
    """
    fits = row.get('fits') if isinstance(row, dict) else None
    if isinstance(fits, (list, tuple, set, frozenset)):
        return tuple(fits)
    return ()


def _queue_pairs(rows):
    """Pair each row with the item ``queue`` should rank for it.

    ``queue`` calls ``float`` on score/cost/age_h and raises on a garbled
    value such as 'bad', [1] or a huge int. Such a field counts as 0 instead:
    a sanitised copy is ranked and the caller's row is never mutated. A row
    whose numbers all coerce is paired with itself, so well-formed rows pass
    through untouched and are returned exactly as given.
    """
    pairs = []
    for row in rows:
        item = row
        for key in ('score', 'cost', 'age_h'):
            try:
                float(row.get(key) or 0.0)
            except (TypeError, ValueError, OverflowError):
                if item is row:
                    item = dict(row)
                item[key] = 0.0
        pairs.append((row, item))
    return pairs


def _biggest(rows):
    """The biggest of ``rows`` by ``queue.biggest``, as the caller's original row."""
    pairs = _queue_pairs(rows)
    best = queue.biggest([item for _row, item in pairs])
    for row, item in pairs:
        if item is best:
            return row
    return None


def _ranked(rows):
    """``rows`` ranked by ``queue.rank``, as the caller's original rows."""
    pairs = _queue_pairs(rows)
    original_by_item = {id(item): row for row, item in pairs}
    return [original_by_item[id(item)]
            for item in queue.rank([item for _row, item in pairs])]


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
    inbox = _as_list(inbox)
    rows = _as_list(rows)

    answer = [dm for dm in inbox if _kind(dm) in _ANSWER_PRIORITY]
    answer.sort(key=lambda dm: (_ANSWER_PRIORITY[_kind(dm)], _seq(dm)))

    # A lead identity is a non-empty string. None (and a missing/empty or
    # non-string identity from a messy config) claims nothing: otherwise
    # me='' would match every row whose assignee is the empty string.
    have_me = isinstance(me, str) and me != ''
    if not have_me:
        assigned_to_me = []
    else:
        assigned_to_me = [r for r in rows if isinstance(r, dict) and r.get('assignee') == me]
    if assigned_to_me:
        take = _biggest(assigned_to_me)
    else:
        if not have_me:
            fits_me = []
        else:
            fits_me = [r for r in rows if isinstance(r, dict) and not r.get('assignee')
                       and me in _fits(r)]
        take = _biggest(fits_me)

    hand_candidates = []
    for r in rows:
        if not isinstance(r, dict) or r.get('assignee'):
            continue
        fits = _fits(r)
        if fits and any(x != me for x in fits):
            hand_candidates.append(r)
    if take is not None:
        hand_candidates = [r for r in hand_candidates if r is not take]
    hand = _ranked(hand_candidates)

    idle = (take is None) and (not answer)

    return {'answer': answer, 'take': take, 'hand': hand, 'idle': idle}
