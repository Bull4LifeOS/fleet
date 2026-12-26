"""The call budget: how long to wait before the next call is allowed.

A limit is (calls, seconds), such as (10, 60) for ten calls a minute or
(200, 86400) for two hundred a day. A call counts against a limit while
less than its seconds have gone by.
"""


def _counting(times, now, seconds):
    """The moments that still count against a window of this many seconds."""
    return [t for t in times if now - t < seconds]


def wait(times, now, limits):
    """The smallest number of seconds after which one more call breaks no limit.

    0 when a call may go now, None when a limit allows no call at all.
    """
    waits = []
    for calls, seconds in limits:
        if calls == 0:
            return None  # this limit allows no call, ever
        recent = sorted(_counting(times, now, seconds))
        if len(recent) >= calls:
            # The window is full: it must slide until enough of the counted
            # calls have gone by, and the oldest of those sets the wait.
            waits.append(recent[len(recent) - calls] + seconds - now)
    return max(waits) if waits else 0


def trim(times, now, limits):
    """The moments, sorted, that still count against at least one limit."""
    return sorted(t for t in times if any(now - t < seconds for _, seconds in limits))
