"""How long to wait before asking a model again (Retry-After and backoff)."""

from email.utils import parsedate_to_datetime

FIRST = 5        # seconds to wait after the first failure in a row
MOST = 15 * 60   # the doubling never goes past fifteen minutes
SERVER_MOST = 60 * 60   # the server's own wish never goes past one hour
SPREAD = 0.25    # the drawn share adds up to this much of the wait


def retry_after(value, now):
    """Read a Retry-After header: whole seconds, or an HTTP date.

    A date becomes the seconds from now until it, never below zero.
    Returns None for a missing or unreadable value; now is seconds since 1970.
    """
    if value is None:
        return None
    text = value.strip()
    if not text:
        return None
    if text.isascii() and text.isdigit():
        return int(text) if len(text) < 20 else SERVER_MOST     # no server means that many digits
    try:
        when = parsedate_to_datetime(text).timestamp()
    except (ValueError, TypeError, OverflowError):
        return None
    return max(0.0, when - now)


def wait(fails, asked, share):
    """Give the seconds to wait after so many failures in a row.

    Five seconds doubled with each failure after the first, at most fifteen
    minutes; the server's own wish (or None) wins when it is longer, at most
    one hour. The share between 0 and 1, drawn by the caller, adds up to a
    quarter so that many phones do not come back at once.
    """
    if fails <= 0:
        return 0
    seconds = min(FIRST * 2 ** (fails - 1), MOST)
    if asked is not None and asked > seconds:
        seconds = min(asked, SERVER_MOST)
    return seconds * (1 + SPREAD * share)
