"""A table that fits a phone's narrow screen."""

GAP = 2  # spaces between columns
FLOOR = 3  # no column gives up characters below this
ELLIPSIS = "\u2026"


def _is_number(value):
    """Is the value a number (a bool is not)?"""
    return isinstance(value, (int, float)) and not isinstance(value, bool)


def _shown(value):
    """The characters a cell shows: None is "-"."""
    return "-" if value is None else str(value)


def show(headers, rows, width):
    """The table as text: the headers, then one line a row.

    Two spaces between columns and no spaces at a line's end; None is
    shown as "-".  A column whose values are all numbers or None, with
    at least one number, stands to the right, its header too; every
    other column to the left.  While a line is wider than width, the
    widest column (the first of equals) gives up one character, but no
    column goes under 3 by that; when that is not enough, ValueError.
    A text too long for its column ends with the one character "…";
    a number is never cut: ValueError.
    """
    n = len(headers)
    if n == 0:
        return ""
    column = [[row[i] if i < len(row) else None for row in rows] for i in range(n)]
    right = [
        any(_is_number(v) for v in values) and all(_is_number(v) or v is None for v in values)
        for values in column
    ]
    widths = [max(len(_shown(v)) for v in [headers[i], *values]) for i, values in enumerate(column)]
    total = sum(widths) + GAP * (n - 1)
    while total > width:
        i = max(range(n), key=lambda k: widths[k])
        if widths[i] <= FLOOR:
            raise ValueError(f"the table needs {total} characters, more than {width}")
        widths[i] -= 1
        total -= 1
    lines = []
    for row in [headers, *rows]:
        cells = []
        for i in range(n):
            value = row[i] if i < len(row) else None
            text = _shown(value)
            if len(text) > widths[i]:
                if _is_number(value):
                    raise ValueError(f"{text} does not fit in {widths[i]} characters")
                cut = widths[i] - 1
                text = (text[:cut] + ELLIPSIS) if cut >= 0 else ""
            cells.append(text.rjust(widths[i]) if right[i] else text.ljust(widths[i]))
        lines.append((" " * GAP).join(cells).rstrip())
    return "\n".join(lines)
