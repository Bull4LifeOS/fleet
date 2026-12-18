"""superleader.stall - count a row's cycles without progress and class one claimed row's stall.

The wake loop names one rule that nothing enforced: a row that makes no progress
for more than two cycles must be re-planned instead of retried again. This module
keeps one integer per row in a caller-owned ``state`` mapping: a cycle with no
progress increments the count, a progress event resets it to zero, and ``replan``
reports whether the count has passed the limit of two.

The same module classifies one claimed row from the evidence read for it, returning
exactly one of four stall classes - ``seat_gone``, ``no_progress``, ``waiting``,
``looping`` - or ``unknown`` when nothing was read, carrying the evidence that
decided the class. This is the STALL-VERDICT of docs/research/sl-q2.md "Take
first" (line 85) with its sources: a dead session beside a claim is declared from
the machine's live state and not from confidence (source 4, FieldMedic); slow and
stalled are different measurements, so a named blocker is its own class (source 6,
MGraph); the trigger is the same action committed twice, not a calendar nudge
(source 3, Think Again); and a verdict with no trigger evidence is unknown rather
than a guess (source 2, CG-Lateral). The measure this module exposes is
:func:`counts`, verdicts by class: a rising ``unknown`` is the fleet waking
without reading its seats.
"""

import time
from collections.abc import MutableMapping


#: A row may stall for two cycles; the third stalled cycle forces a re-plan.
STALL_LIMIT = 2


def _count(state, row):
    """Return ``row``'s stored stall count as a non-negative int, or 0.

    Why: a state file edited by hand or written by an older version can hold
    ``None``, a numeric string, a negative number or a bool where a count
    belongs. Treating those as 0 keeps ``update`` arithmetic safe and keeps a
    corrupt entry from either crashing the wake loop or inventing stalls.
    """
    try:
        value = state.get(row, 0)
    except (AttributeError, TypeError):
        # ``state`` is not a mapping (or ``row`` is unhashable): no count yet.
        return 0
    if isinstance(value, bool):
        return int(value)
    if isinstance(value, int):
        count = value
    else:
        try:
            count = int(value)
        except (TypeError, ValueError, OverflowError):
            return 0
    return count if count > 0 else 0


def update(state, row, progressed):
    """Record one cycle for ``row`` and return its new stall count.

    ``progressed`` is the cycle's outcome. A truthy value is a progress event
    and resets the row's count to zero; a falsy value is a stalled cycle and
    adds one to the previous count. ``state`` maps row ids to counts and is
    updated in place, so the next wake sees the same number.

    A non-mapping ``state`` is a programming error and raises ``TypeError``
    rather than silently dropping the count the lead depends on.
    """
    if not isinstance(state, MutableMapping):
        raise TypeError('state must be a mutable mapping, got %s'
                        % type(state).__name__)
    try:
        if progressed:
            count = 0
        else:
            count = _count(state, row) + 1
        state[row] = count
    except TypeError:
        # Almost always an unhashable row (a list or dict); a row id must be
        # hashable to key the state, and guessing one would hide the bug.
        raise TypeError('row must be hashable, got %s' % type(row).__name__) from None
    return count


def replan(state, row):
    """Return true when ``row`` has stalled for more than two cycles.

    Why: the loop's rule is "more than 2 stalled cycles -> re-plan", so a count
    of 2 is still retryable and a count of 3 is not. A row with no entry, or a
    state that cannot be read, has not stalled and returns false.
    """
    return _count(state, row) > STALL_LIMIT


#: The classes one verdict returns; ``unknown`` means nothing was read.
CLASSES = ('seat_gone', 'no_progress', 'waiting', 'looping', 'unknown')

#: Verdicts counted by class - the module's measure. A rise in ``unknown`` means
#: the fleet is planning wakes without reading its seats.
COUNTS = dict.fromkeys(CLASSES, 0)

# The field names the evidence may spell. Aliases exist because a seat read is
# written by whichever adapter fetched it, and one spelled alias must not turn
# a dead seat into an unknown one.
_LIVENESS_KEYS = ('session_live', 'live', 'alive')
_LAST_SEEN_KEYS = ('last_seen_at', 'last_seen', 'last_progress_at', 'last_progress',
                   'seen_at', 'last_activity', 'last_event_at')
_BLOCKER_KEYS = ('blocked_on', 'blocker', 'wait_on', 'waiting_on')
_PACE_KEYS = ('pace_seconds', 'pace_s', 'pace')


def _field(sources, keys, coerce=None):
    """Return the first usable value for ``keys`` across ``sources``, or None.

    A missing key, a ``None``, an empty string and a value the coerce rejects
    all count as unread, because an empty field is not evidence of anything.
    """
    for source in sources:
        if not isinstance(source, dict):
            continue
        for key in keys:
            value = source.get(key)
            if value is None:
                continue
            if isinstance(value, str) and not value.strip():
                continue
            if coerce is None:
                return value
            try:
                number = coerce(value)
            except (TypeError, ValueError, OverflowError):
                continue
            if isinstance(value, bool):
                continue
            if number != number:  # NaN reads as nothing.
                continue
            return number
    return None


def _liveness(evidence):
    """Return the seat's liveness as read, or None when it was never read.

    Why H10: the seat is read live on that seat; a read of ``False`` (or a dead
    pid) is the only thing that says the seat is gone, and a missing read says
    nothing at all.
    """
    return _field((evidence,), _LIVENESS_KEYS)


def _blocker(row, evidence):
    """Return the named blocker on the row or in its evidence, or None.

    Why source 6: ``waiting`` is its own class - a row that names a blocker is
    not slow, and clearing the blocker is the aimed response.
    """
    return _field((evidence, row), _BLOCKER_KEYS)


def _pace(row, evidence):
    """Return the row's own measured pace in seconds, or None.

    Why sl-q2.md:85: no_progress needs the row's own pace, not a family default.
    Without it there is no measure to miss, so the row stays unknown (H08).
    """
    for source in (row, evidence):
        if not isinstance(source, dict):
            continue
        for key in _PACE_KEYS:
            value = source.get(key)
            if isinstance(value, bool) or value is None:
                continue
            try:
                pace = float(value)
            except (TypeError, ValueError, OverflowError):
                continue
            if pace > 0 and pace == pace:
                return pace
    return None


def _action(evidence):
    """Return the action the evidence names as committed last, or None."""
    actions = evidence.get('actions') if isinstance(evidence, dict) else None
    if isinstance(actions, (list, tuple)) and actions:
        return actions[-1]
    return _field((evidence,), ('last_action', 'action'))


def _repeated(evidence):
    """Return the action the evidence names committed twice, or None.

    Why source 3: the trigger is the same action with no new result - a list
    whose last two entries match, or one action named with a repeat count.
    """
    action = _action(evidence)
    if action is None:
        return None
    actions = evidence.get('actions') if isinstance(evidence, dict) else None
    if isinstance(actions, (list, tuple)) and len(actions) >= 2 and actions[-1] == actions[-2]:
        return action
    times = _field((evidence,), ('times', 'repeat_times', 'count'), int)
    if times is not None and times >= 2:
        return action
    return None


def evidence_seen(evidence):
    """Return true when ``evidence`` carries at least one usable read.

    A verdict is only as good as what was read: with no liveness read, no sign
    of life, no named blocker, no committed action and no pace there is nothing
    to class a row from. Row-keyed maps of per-row evidence report false here;
    they are read per row, not as evidence themselves.
    """
    if not isinstance(evidence, dict):
        return False
    return (_liveness(evidence) is not None
            or _field((evidence,), _LAST_SEEN_KEYS) is not None
            or _blocker({}, evidence) is not None
            or _action(evidence) is not None
            or _pace({}, evidence) is not None)


def _clock(now, evidence):
    """Return the moment to measure at: ``now``, the evidence's ``now``, or the clock."""
    sources = []
    if now is not None:
        sources.append({'now': now})
    sources.append(evidence)
    moment = _field(sources, ('now',), float)
    return moment if moment is not None else time.time()


def _result(row, cls, stalled, why, evidence, seen=True):
    """Count one verdict and return it with the evidence that decided the class."""
    COUNTS[cls] = COUNTS[cls] + 1
    return {'class': cls, 'row': row.get('id'), 'why': why, 'evidence': evidence,
            'stalled': stalled, 'evidence_seen': seen}


def verdict(row, evidence, now=None):
    """Class the claimed ``row`` from the evidence read for it.

    Returns ``{'class', 'row', 'why', 'evidence', 'stalled', 'evidence_seen'}``:
    one of ``seat_gone``, ``no_progress``, ``waiting``, ``looping``, or
    ``unknown`` when nothing was read. The classes are decided in that order,
    because a dead seat outranks the row's own report of a blocker (source 4:
    the machine's state decides), a named blocker outranks a missed pace
    (source 6: waiting is not slow), and a repeated action outranks a missed
    pace on its own row.

    ``evidence`` holds the reads taken for the row: a liveness read
    (``session_live``), the last sign of life at its seat (``last_seen_at``), a
    named blocker (``blocked_on``), the actions it committed (``actions`` or
    ``last_action`` with ``times``) and, in ``row`` or the evidence, the row's
    own pace (``pace_seconds``). ``now`` defaults to the evidence's ``now`` or
    the wall clock.

    ``seat_gone`` - the live read says no session at that seat: the claim is
    stranded. ``waiting`` - a named blocker. ``looping`` - the same action
    committed twice with no new result. ``no_progress`` - the seat is alive but
    silent strictly past the row's own pace. ``unknown`` - nothing was read (or
    the row has no pace to miss), and a wake on it is refused, never guessed.
    """
    row = row if isinstance(row, dict) else {}
    reads = evidence if isinstance(evidence, dict) else {}
    if not evidence_seen(reads):
        return _result(row, 'unknown', False,
                       'no evidence read for row %s: nothing was read at its seat'
                       % row.get('id'), {}, seen=False)
    moment = _clock(now, reads)
    live = _liveness(reads)
    if live is False:
        return _result(row, 'seat_gone', True,
                       'row %s: the live read at its seat says no session, so its '
                       'claim is stranded' % row.get('id'),
                       {'session_live': False})
    blocker = _blocker(row, reads)
    if blocker is not None:
        return _result(row, 'waiting', True,
                       'row %s: waits on a named blocker %r' % (row.get('id'), blocker),
                       {'blocked_on': blocker})
    action = _repeated(reads)
    if action is not None:
        return _result(row, 'looping', True,
                       'row %s: committed the same action %r twice with no new result'
                       % (row.get('id'), action), {'action': action})
    pace = _pace(row, reads)
    last_seen = _field((reads, row), _LAST_SEEN_KEYS, float)
    if pace is not None and last_seen is not None and live is True:
        silence = moment - last_seen
        if silence > pace:
            return _result(row, 'no_progress', True,
                           'row %s: silent %ss past its own %ss pace with no new event'
                           % (row.get('id'), silence, pace),
                           {'last_seen_at': last_seen, 'now': moment,
                            'silence_s': silence, 'pace_s': pace})
    if live is None:
        return _result(row, 'unknown', False,
                       'row %s: no stall without a live read at its seat' % row.get('id'),
                       {})
    if pace is None:
        return _result(row, 'unknown', False,
                       'row %s: no stall without the pace the row itself measures'
                       % row.get('id'), {'pace_s': None})
    if last_seen is None:
        return _result(row, 'unknown', False,
                       'row %s: no stall without a sign of life read at its seat'
                       % row.get('id'), {})
    return _result(row, 'unknown', False,
                   'row %s: no stall, progress inside its measured pace of %ss '
                   '(silent %ss)' % (row.get('id'), pace, moment - last_seen),
                   {'pace_s': pace, 'silence_s': moment - last_seen})


def counts():
    """Return a copy of the verdict counts by class - the module's measure.

    Why: the retro scores responses by outcome, so the classes must be countable
    (sl-q2.md:76). A copy keeps a caller's tallying from rewriting the module's
    own numbers.
    """
    return dict(COUNTS)


def reset_counts():
    """Zero every class count, for a new wake cycle or a test."""
    for cls in CLASSES:
        COUNTS[cls] = 0
