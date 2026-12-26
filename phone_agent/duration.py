"""Times a person can type and read: 1h 20m."""
import re

# The units, biggest first: a day, an hour, a minute, a second.
UNIT = {"d": 86400, "h": 3600, "m": 60, "s": 1}

# One piece of a time: a number and, unless it stands alone, one unit.
_PIECE = re.compile(r"\s*([0-9]+)\s*([dhms])?", re.I)


def parse(text):
    """The whole seconds in a time a person typed, like "90" or "1h 20m".

    A number alone is seconds. The units d, h, m and s may follow numbers,
    each at most once and biggest first, with spaces free. Everything else
    is a ValueError that names the text.
    """
    if not isinstance(text, str):
        raise ValueError(f"not a time: {text!r}")

    given = text
    text = text.strip()
    pieces, at = [], 0
    while at < len(text):
        piece = _PIECE.match(text, at)
        if piece is None:
            break
        number, unit = piece.group(1), piece.group(2)
        if unit is None and pieces:
            break  # a bare number may stand only alone
        pieces.append((number, (unit or "s").lower()))
        at = piece.end()

    units = [unit for _, unit in pieces]
    if (
        at != len(text)
        or not pieces
        or any(UNIT[later] >= UNIT[earlier] for earlier, later in zip(units, units[1:]))
    ):
        raise ValueError(f"not a time: {given!r}")

    return sum(int(number) * UNIT[unit] for number, unit in pieces)


def show(seconds):
    """The short form of a time in seconds, its two biggest units not zero."""
    words, rest = [], int(seconds)
    for unit, size in UNIT.items():
        value, rest = divmod(rest, size)
        if value:
            words.append(f"{value}{unit}")
        if len(words) == 2:
            break
    return " ".join(words) or "0s"
