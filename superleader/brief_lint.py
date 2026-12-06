"""superleader.brief_lint - check that a hand-off brief carries the four parts.

A receiver of a brief should not have to ask what is wanted, what else is open,
when it counts as done, or which files to touch. This module checks that a brief
carries all four of those parts and that none of them is empty, and flags two
common failure modes: a brief so long it should be split into rows, and a brief
that pastes a quoted block instead of stating the intent in current terms.
"""

PARTS = ("INTENT", "OPEN", "DONE WHEN", "FILES")


def _strip_heading(line):
    """Drop leading markdown heading markers so a heading is treated like its label."""
    text = line.strip()
    if text.startswith("#"):
        text = text.lstrip("#").strip()
    return text


def _match_part(line):
    """Return (part label, inline content) if the line starts one of the four parts."""
    text = _strip_heading(line)
    upper = text.upper()
    for part in PARTS:
        if upper == part:
            return part, ""
        if upper.startswith(part):
            rest = text[len(part):]
            # The label must end at a word boundary: "INTENTION" is not INTENT.
            if rest == "" or not rest[0].isalnum():
                rest = rest.strip()
                # Drop a single leading separator so "INTENT: foo" yields "foo".
                if rest and rest[0] in (":", "-", "\u2014"):
                    rest = rest[1:].strip()
                return part, rest
    return None, None


def _quoted_blocks_over(text, limit=300):
    """True if any contiguous run of lines starting with '>' is longer than limit."""
    run = []
    runs = []
    for line in text.splitlines():
        if line.strip().startswith(">"):
            run.append(line.strip())
        else:
            if run:
                runs.append(run)
                run = []
    if run:
        runs.append(run)
    return any(len("\n".join(r)) > limit for r in runs)


def lint(text):
    """Return the list of problems in a hand-off brief; an empty list means ok.

    A brief has four parts - INTENT, OPEN, DONE WHEN, FILES - each either a
    heading or a line that starts with its label (case-insensitive). Each part
    needs at least 20 characters of text before the next part. A brief over
    6000 characters should be split into rows, and a quoted block over 300
    characters should be restated in current terms instead of pasted.
    """
    if text is None:
        text = ""
    elif not isinstance(text, str):
        text = str(text)
    problems = []
    found = {part: False for part in PARTS}
    content = {part: [] for part in PARTS}
    current = None
    for line in text.splitlines():
        part, rest = _match_part(line)
        if part is not None:
            current = part
            found[part] = True
            if rest:
                content[part].append(rest)
        elif current is not None:
            content[current].append(line)

    for part in PARTS:
        if not found[part]:
            problems.append("missing: {}".format(part))
        else:
            body = "\n".join(content[part]).strip()
            if len(body) < 20:
                problems.append("empty: {}".format(part))

    if len(text) > 6000:
        problems.append("too long: split the row")

    if _quoted_blocks_over(text):
        problems.append("a pasted quote: say the intent in current terms")

    return problems


def main(argv=None):
    import sys
    if argv is None:
        argv = sys.argv[1:]
    if not argv:
        sys.stderr.write("usage: python3 -m superleader.brief_lint FILE\n")
        return 2
    with open(argv[0], "r", encoding="utf-8") as handle:
        text = handle.read()
    problems = lint(text)
    for problem in problems:
        print(problem)
    return 1 if problems else 0


if __name__ == "__main__":
    raise SystemExit(main())
