"""superleader.retry - retry a callable with exponential backoff.

Used by the board client so transient 5xx / 429 / network failures on reads do not
surface to callers, while writes stay single-shot.
"""

import time


def call(fn, attempts=3, base=0.5, retry_if=None, sleep=time.sleep):
    """Call ``fn()`` up to ``attempts`` times.

    When an attempt raises and ``retry_if`` is given and returns true for the
    exception, the call is retried after sleeping. The delay between attempts is
    ``base``, ``2*base``, ``4*base`` ... unless the exception carries a
    ``retry_after`` attribute (seconds), in which case that delay is used instead,
    capped at 30 seconds. With ``retry_if=None`` no retry is ever attempted.

    The last exception is re-raised once the attempts are exhausted.
    """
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
            delay = getattr(exc, 'retry_after', None)
            if delay is None:
                delay = base * (2 ** i)
            else:
                try:
                    delay = float(delay)
                except (TypeError, ValueError):
                    delay = base * (2 ** i)
                if delay < 0:
                    delay = 0.0
                if delay > 30:
                    delay = 30.0
            sleep(delay)
    # Should not be reached, but keep a safe re-raise.
    if last_exc is not None:
        raise last_exc
