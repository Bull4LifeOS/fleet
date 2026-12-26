"""The hours in which the phone makes no sound: one span of the day, read and asked."""

import re

MINUTES_PER_DAY = 24 * 60   # the day ends here and wraps back to minute 0

_CLOCK = re.compile(r"([0-9]{1,2}):([0-9]{1,2})")   # a clock time such as 7:00 or 22:30


def _minutes(token):
    """Read one clock time and give its minute of the day, or say no."""
    match = _CLOCK.fullmatch(token.strip())
    if match is None:
        raise ValueError(token)
    hour, minute = int(match[1]), int(match[2])
    if hour > 23 or minute > 59:
        raise ValueError(token)
    return hour * 60 + minute


def parse(text):
    """Read a span such as 22:30-7:00 and give (start, end) in minutes of the day."""
    left, dash, right = text.strip().partition("-")
    try:
        if not dash or "-" in right:
            raise ValueError(left)
        return _minutes(left), _minutes(right)
    except ValueError:
        raise ValueError(f"no quiet-hours span in {text!r}") from None


def quiet(span, minute):
    """Say whether one minute of the day lies in the span: the start does, the end does not."""
    start, end = span
    if start == end:
        return False                                    # a span that begins where it ends is never quiet
    if start < end:
        return start <= minute < end                    # one span inside a day
    return minute >= start or minute < end              # the span goes over midnight


def until_loud(span, minute):
    """Give the minutes until sound is allowed again, 0 when it is allowed now."""
    if not quiet(span, minute):
        return 0
    _, end = span
    return (end - minute) % MINUTES_PER_DAY
