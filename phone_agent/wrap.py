"""Lines broken so that a small screen can show them."""

MARK = "- "    # a line that begins with this is a point of a list
HANG = "  "    # what is broken off goes this far in, below its text
NARROW = 8     # a width under this is too small and raises ValueError


def wrap(text, width):
    """Break each line of the text at its spaces so none is longer than width.

    Line ends that are there stay, also empty lines, and several spaces between
    words become one.  A line that begins with "- " is a point of a list: what
    is broken off goes on two spaces in, below its text.  A word longer than the
    room begins on a new line, unless nothing but the point's mark stands before
    it, and is cut into pieces that fill the room; the next word goes on behind
    the last piece when it fits.  A width under 8 raises ValueError.
    """
    if width < NARROW:
        raise ValueError("width is under 8")
    return "\n".join(part for line in text.split("\n") for part in _line(line, width))


def _line(line, width):
    """The wrapped lines that one line of the text becomes."""
    point = line.startswith(MARK)
    words = line[len(MARK):].split() if point else line.split()
    if not words:
        return [""]                               # an empty line stays
    room = width - len(MARK) if point else width  # the room behind mark or hang
    out = []
    cur = None   # the words standing on the line now being built

    for word in words:
        if cur is not None and len(cur) + 1 + len(word) <= room:
            cur = cur + " " + word                # it fits behind the words there
            continue
        if cur is not None:
            out.append(_before(point, len(out)) + cur)   # the line is full
        if len(word) > room:
            pieces = [word[i:i + room] for i in range(0, len(word), room)]
            for piece in pieces[:-1]:             # cut into pieces that fill the room
                out.append(_before(point, len(out)) + piece)
            cur = pieces[-1]                      # the next word goes behind it when it fits
        else:
            cur = word                            # it begins on the fresh line

    if cur is not None:
        out.append(_before(point, len(out)) + cur)
    return out


def _before(point, done):
    """What stands before the words: the mark on the first line, two spaces below it."""
    if not point:
        return ""
    return MARK if done == 0 else HANG
