"""superleader.stall - count a row's cycles without progress, so the lead re-plans.

The wake loop names one rule that nothing enforced: a row that makes no progress
for more than two cycles must be re-planned instead of retried again. This module
keeps one integer per row in a caller-owned ``state`` mapping: a cycle with no
progress increments the count, a progress event resets it to zero, and ``replan``
reports whether the count has passed the limit of two.
"""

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
