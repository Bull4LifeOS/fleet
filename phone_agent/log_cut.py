"""The cutter of long output: its first lines, a note about the left-out ones, its last lines."""

MARK = " ... "
NOTE = "[%d lines left out]"
LEAST = 60


def _middle(line, room):
    """The line cut in its middle to room characters."""
    keep = room - len(MARK)
    first = keep // 2
    return line[:first] + MARK + line[len(line) - keep + first:]


def cut(text, most):
    """The text within most characters: whole lines, the end kept best."""
    if most < LEAST:
        raise ValueError("most must be at least %d" % LEAST)
    if len(text) <= most:
        return text
    lines = text.split("\n")
    if len(lines) == 1:
        return _middle(text, most)
    room = most // 4
    head, used = [], 0
    for line in lines:
        if used + len(line) + 1 > room:
            break
        head.append(line)
        used += len(line) + 1
    i = len(head)
    if not head:
        head.append(_middle(lines[0], room))
        i, used = 1, room
    # the note is reserved with the widest count the lines could name
    reserve = len(NOTE) - 2 + len(str(len(lines)))
    budget = most - used - reserve
    tail, taken = [], 0
    for j in range(len(lines) - 1, i - 1, -1):
        if taken + len(lines[j]) + 1 > budget:
            break
        tail.append(lines[j])
        taken += len(lines[j]) + 1
    if not tail:
        tail.append(_middle(lines[j], budget))
    tail.reverse()
    left = len(lines) - len(head) - len(tail)
    return "\n".join(head + ([NOTE % left] if left else []) + tail)