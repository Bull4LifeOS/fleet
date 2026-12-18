"""superleader.wake - one wake of a lead: what to answer, take, hand on, idle.

One wake also routes the rows this lead holds by their stall verdict
(:func:`superleader.stall.verdict`, the STALL-VERDICT of docs/research/sl-q2.md
"Take first", line 85, and its sources 2/3/4/6): a decided class routes to one
wake action - answer, unblock, stop - and a wake with no trigger evidence is
refused instead of sent (source 2: a scheduled nudge measures zero; sl-q2.md:81:
a wake with no logged trigger is a refused wake). The measure this module exposes
is :func:`refusals`: the wakes refused for want of evidence.
"""

try:
    from . import queue
    from . import stall
except ImportError:  # pragma: no cover
    import queue
    import stall

_ANSWER_PRIORITY = {
    'STOP': 0,
    'ALARM': 1,
    'FIX': 2,
    'HELP': 3,
    'MERGE': 4,
}

#: The wake action each decided stall class routes to. ``stop`` never nudges a
#: dead seat or a repeating action; ``unblock`` clears the named blocker; ``answer``
#: asks the live holder why the row is silent.
_VERDICT_ACTION = {
    'seat_gone': 'stop',
    'no_progress': 'answer',
    'waiting': 'unblock',
    'looping': 'stop',
}

#: Wakes refused because their row carried no trigger evidence: the module's
#: measure that the rule held, and the number that must never be positive.
_REFUSALS = 0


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


def _evidence_for(row_id, evidence):
    """Return the evidence read for the row ``row_id``, or None.

    ``evidence`` maps a row id to the reads taken for that row. One evidence dict
    that names its own read fields is used for every row. A row id absent from
    the mapping has no evidence at all, which is a refused wake rather than a
    guessed one (source 4: the seat is read, never assumed).
    """
    if not isinstance(evidence, dict):
        return None
    per_row = evidence.get(row_id)
    if isinstance(per_row, dict):
        return per_row
    if stall.evidence_seen(evidence):
        return evidence
    return None


def _claimed_route(rows, me, evidence, now):
    """Route every row this lead holds by its stall verdict.

    Returns ``({'verdicts'}, {'route'}, {'refused'})``. ``verdicts`` maps each held
    row id to its verdict; ``route`` holds one entry ``{'row', 'class', 'action',
    'why', 'evidence'}`` per row whose verdict decided a class - answer for a live
    row silent past its pace, unblock for a named blocker, stop for a gone seat or
    a repeated action; ``refused`` holds ``{'row', 'why'}`` per row woken with no
    trigger evidence, which is never routed and never woken.

    Only the rows this lead holds are routed: another seat's claim belongs to that
    seat's wake. A row id that cannot be keyed is neither routed nor refused, so a
    broken id cannot crash the wake that found it. A held row with no trigger
    evidence - the evidence mapping never named it, or is empty - is refused here
    rather than woken, so a read that found nothing cannot pass for a wake.
    """
    global _REFUSALS
    verdicts = {}
    route = []
    refused = []
    for row in rows:
        if not isinstance(row, dict) or not isinstance(me, str) or me == '':
            continue
        if row.get('assignee') != me:
            continue
        row_id = row.get('id')
        try:
            hash(row_id)
        except TypeError:
            continue
        verdict = stall.verdict(row, _evidence_for(row_id, evidence), now)
        verdicts[row_id] = verdict
        action = _VERDICT_ACTION.get(verdict['class'])
        if action is not None:
            route.append({'row': row_id, 'class': verdict['class'], 'action': action,
                          'why': verdict['why'], 'evidence': verdict['evidence']})
        elif not verdict['evidence_seen']:
            refused.append({'row': row_id, 'why': verdict['why']})
            _REFUSALS = _REFUSALS + 1
    return verdicts, route, refused


def plan(inbox, rows, me, evidence=None, now=None):
    """Plan one wake of the lead ``me``.

    ``inbox`` is a list of DMs ``{'seq', 'sender', 'text'}``; ``rows`` are queue items carrying
    ``assignee`` and ``fits``; ``evidence`` maps a row id to the reads taken for it (or one
    such dict for every row); ``now`` is the clock the verdicts measure at. Returns
    ``{'answer', 'take', 'hand', 'idle', 'verdicts', 'route', 'refused'}``.

    ``answer`` lists DMs needing a reply, STOP then ALARM, FIX, HELP, MERGE, each group in
    ``seq`` order; ANSWER DMs need no answer. ``take`` is the single biggest row assigned to
    ``me``, or, if none, the biggest unassigned row whose ``fits`` holds ``me``. ``hand`` is the
    other unassigned rows whose ``fits`` names someone else, ranked by ``queue.rank``. ``idle``
    is true only when there is nothing to take, nothing to answer and no stall to route.

    ``verdicts`` classes every row ``me`` holds, ``route`` routes each decided class to its
    wake action and ``refused`` lists the rows woken with no trigger evidence. With no
    ``evidence`` argument no read step ran, so the plan is exactly the four-key wake it was
    before and nothing is classed, routed or refused.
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

    verdicts, route, refused = _claimed_route(rows, me, evidence, now)

    idle = (take is None) and (not answer) and (not route)

    result = {'answer': answer, 'take': take, 'hand': hand, 'idle': idle}
    if evidence is None:
        # No read step ran, so the wake is exactly the four-key wake it was before:
        # existing callers see no change at all (KEEP).
        return result
    result['verdicts'] = verdicts
    result['route'] = route
    result['refused'] = refused
    return result


def refusals():
    """Return the number of wakes refused for want of trigger evidence.

    Why: the measure of the rule is that a no-evidence wake is visible and
    refusable (source 2, sl-q2.md:29-31/81), so the count must be readable, not
    assumed. A rising count is the fleet planning wakes without reading seats.
    """
    return _REFUSALS


def reset_refusals():
    """Zero the refusal counter, for a new wake cycle or a test."""
    global _REFUSALS
    _REFUSALS = 0
