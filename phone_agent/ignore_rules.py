"""Which files an agent does not have to read, by lines written as in a .gitignore."""

STAR, ONE, FOLDERS = "*", "?", "**/"      # any letters but /, one but /, any number of whole folders


def _pieces(pattern):
    """The pattern as a list: STAR, ONE, FOLDERS, and every other letter as (letter,)."""
    out, i = [], 0
    while i < len(pattern):
        if pattern.startswith(FOLDERS, i) and (i == 0 or pattern[i - 1] == "/"):
            out.append(FOLDERS)
            i += 3
        else:
            out.append(pattern[i] if pattern[i] in (STAR, ONE) else (pattern[i],))
            i += 1
    return out


def _fits(pieces, name):
    """Whether the whole name fits. All places it can stand at go on together, letter by letter, so many stars cost no more
    than their number; a regex would try every way to share the letters among them."""
    def settle(places):
        """a place before a star or before folders can also stand behind it"""
        for i, inside in list(places):
            while not inside and i < len(pieces) and pieces[i] in (STAR, FOLDERS):
                i += 1
                places.add((i, False))
        return places

    places = settle({(0, False)})
    for letter in name:
        after = set()
        for i, inside in places:            # inside: in the middle of a folder that ** stands for
            if inside or (i < len(pieces) and pieces[i] == FOLDERS):
                after.add((i, letter != "/"))
            elif i < len(pieces) and pieces[i] == STAR:
                if letter != "/":
                    after.add((i, False))
            elif i < len(pieces) and (letter != "/" if pieces[i] == ONE else pieces[i] == (letter,)):
                after.add((i + 1, False))
        places = settle(after)
    return (len(pieces), False) in places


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
        parsed.append((negated, folders_only, from_top, _pieces(pattern.lstrip("/"))))

    out = False
    pieces = path.split("/")
    for i in range(1, len(pieces) + 1):
        if out:
            break  # nothing inside a folder that is left out can be taken in again
        piece = "/".join(pieces[:i])
        folder = i < len(pieces)
        hit = None
        for negated, folders_only, from_top, pattern in parsed:
            if folders_only and not folder:
                continue
            name = piece if from_top else piece.rsplit("/", 1)[-1]
            if _fits(pattern, name):
                hit = negated
        if hit is not None:
            out = not hit  # the last rule that fits decides
    return out
