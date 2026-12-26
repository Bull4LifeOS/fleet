"""An agent's change of a text, all of it or nothing."""


def apply(text, edits):
    """Put every (old, new) into the text, one after the other, each into the
    text the ones before it have made, and give the new text.

    old has to stand there exactly once. When it stands nowhere, whole lines
    are compared once more without the spaces and tabs at their ends: if old's
    lines then stand exactly once, those lines are replaced by new, and a line
    end behind them stays when old did not end with one. Anything else raises
    ValueError that says which edit (the first is 1) and how often old was
    found; then nothing is changed at all, for the text handed in is never
    touched.
    """
    for number, (old, new) in enumerate(edits, 1):
        if old == "":
            raise ValueError(f"edit {number}: old is empty")
        if old == new:
            raise ValueError(f"edit {number}: old is the same as new")

        times, at = 0, text.find(old)
        while at > -1:                  # "aa" stands in "aaa" twice, though count() says once
            times, at = times + 1, text.find(old, at + 1)
        if times > 1:
            raise ValueError(f"edit {number}: old was found {times} times")
        if times == 1:
            text = text.replace(old, new, 1)
            continue

        # old stands nowhere: compare whole lines without the spaces and tabs at their ends
        old_lines = old.split("\n")
        if old.endswith("\n"):
            old_lines = old_lines[:-1]  # the last one is only the line end, not a line of its own
        old_lines = [line.rstrip(" \t") for line in old_lines]
        text_lines = text.split("\n")
        bare = [line.rstrip(" \t") for line in text_lines]
        n = len(old_lines)
        where = [i for i in range(len(bare) - n + 1) if bare[i:i + n] == old_lines]
        if len(where) != 1:
            raise ValueError(f"edit {number}: old was found {len(where)} times")

        first, last = where[0], where[0] + n - 1
        start = sum(len(line) + 1 for line in text_lines[:first])
        end = start + sum(len(line) + 1 for line in text_lines[first:last + 1]) - 1
        # `end` is the position of the line end behind the lines, or the end of the text when there is none
        if old.endswith("\n") and end < len(text):
            end += 1  # old ends with a line end, so the one behind the lines goes too
        text = text[:start] + new + text[end:]
    return text
