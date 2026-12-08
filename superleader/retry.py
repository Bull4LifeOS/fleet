"""superleader.retry - retry a callable with exponential backoff.

Used by the board client so transient 5xx / 429 / network failures on reads do not
surface to callers, while writes stay single-shot.
"""

import time

#: Longest delay (seconds) ever slept between two attempts. A mis-set ``base`` or a
#: hostile ``retry_after`` must not be able to hang a lead agent for minutes.
MAX_DELAY = 30.0


def _clamp_delay(value, fallback):
    """Coerce a delay to a float in ``0..MAX_DELAY``; return ``fallback`` for junk.

    ``time.sleep`` rejects negative and NaN lengths, and an unbounded delay would
    stall a whole fleet run, so every delay is sanitised here: non-numbers fall
    back to the caller's backoff, negatives and NaN become 0, and anything over
    ``MAX_DELAY`` is capped.
    """
    try:
        value = float(value)
    except (TypeError, ValueError):
        return fallback
    if not value >= 0.0:  # comparisons are false for NaN too, which sleep rejects
        return 0.0
    if value > MAX_DELAY:
        return MAX_DELAY
    return value


def call(fn, attempts=3, base=0.5, retry_if=None, sleep=time.sleep):
    """Call ``fn()`` up to ``attempts`` times.

    When an attempt raises and ``retry_if`` is given and returns true for the
    exception, the call is retried after sleeping. The delay between attempts is
    ``base``, ``2*base``, ``4*base`` ... unless the exception carries a
    ``retry_after`` attribute (seconds), in which case that delay is used instead,
    capped at 30 seconds. With ``retry_if=None`` no retry is ever attempted.

    The last exception is re-raised once the attempts are exhausted.

    Mis-set arguments fail fast before ``fn`` ever runs -- a non-callable ``fn``,
    ``retry_if`` or ``sleep``, a non-number ``base``, or a non-int ``attempts``
    below 1 raise ``TypeError``/``ValueError`` -- because those are programming
    errors, and retrying them would only hide the bug behind a sleep. Every delay
    is bounded to the ``0..30`` second window, so no argument a user passes can
    crash or hang the retry loop.
    """
    if not callable(fn):
        raise TypeError('fn must be callable, got %s' % type(fn).__name__)
    if not isinstance(attempts, int):
        raise TypeError('attempts must be an int, got %s' % type(attempts).__name__)
    if attempts < 1:
        raise ValueError('attempts must be at least 1, got %r' % (attempts,))
    if not isinstance(base, (int, float)):
        raise TypeError('base must be a number, got %s' % type(base).__name__)
    if retry_if is not None and not callable(retry_if):
        raise TypeError('retry_if must be callable or None, got %s' % type(retry_if).__name__)
    if not callable(sleep):
        raise TypeError('sleep must be callable, got %s' % type(sleep).__name__)
    last_exc = None
    for i in range(attempts):
        try:
            return fn()
        except Exception as exc:  # noqa: BLE001 - re-raised below
            last_exc = exc
            # last attempt: no more retries
            if i == attempts - 1:
                raise
            if retry_if is None or not retry_if(exc):
                raise
            # retry_after (seconds) wins over backoff; junk values fall back.
            fallback = _clamp_delay(base * (2 ** i), 0.0)
            delay = _clamp_delay(getattr(exc, 'retry_after', None), fallback)
            sleep(delay)
    # Should not be reached, but keep a safe re-raise.
    if last_exc is not None:
        raise last_exc
