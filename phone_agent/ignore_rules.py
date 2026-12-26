"""Which files an agent does not have to read, by lines written as in a .gitignore."""
import re


def _regex(pattern):
    """A regex for one pattern: * any letters but /, ? one but /, **/ any number of folders."""
    out = []
    i = 0
    while i < len(pattern):
        if pattern.startswith("**/", i) and (i == 0 or pattern[i - 1] == "/"):
            out.append("(?:[^/]+/)*")      # zero or more whole folders
            i += 3
        elif pattern[i] == "*":
            out.append("[^/]*")            # any letters but /
            i += 1
        elif pattern[i] == "?":
            out.append("[^/]")             # one letter but /
            i += 1
        else:
            out.append(re.escape(pattern[i]))
            i += 1
    return "".join(out)


def ignored(path, rules):
    """Whether a file's path from the top is left out by the rules.

    Empty lines and lines that begin with # count for nothing.  A rule with
    a / at its beginning or in its middle counts from the top, every other
    rule counts at any depth.  A rule with a / at its end means folders only.
    A rule with ! in front takes a file in again.  The last rule that fits
    decides, but nothing inside a folder that is left out can be taken in
    again.
    """
    parsed = []
    for line in rules:
        line = line.rstrip()
        if not line or line.startswith("#"):
            continue
        negated = line.startswith("!")
        if negated:
            line = line[1:]
        folders_only = line.endswith("/")
        pattern = line.rstrip("/")
        from_top = "/" in pattern
        parsed.append((negated, folders_only, from_top, _regex(pattern.lstrip("/"))))

    out = False
    pieces = path.split("/")
    for i in range(1, len(pieces) + 1):
        if out:
            break  # nothing inside a folder that is left out can be taken in again
        piece = "/".join(pieces[:i])
        folder = i < len(pieces)
        hit = None
        for negated, folders_only, from_top, regex in parsed:
            if folders_only and not folder:
                continue
            name = piece if from_top else piece.rsplit("/", 1)[-1]
            if re.fullmatch(regex, name):
                hit = negated
        if hit is not None:
            out = not hit  # the last rule that fits decides
    return out
