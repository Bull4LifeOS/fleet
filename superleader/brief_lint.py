"""superleader.brief_lint - check that a hand-off brief carries the four parts.

A receiver of a brief should not have to ask what is wanted, what else is open,
when it counts as done, or which files to touch. This module checks that a brief
carries all four of those parts and that none of them is empty, and flags two
common failure modes: a brief so long it should be split into rows, and a brief
that pastes a quoted block instead of stating the intent in current terms.
"""

import re
from pathlib import Path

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


def _word_count(text):
    """Count whitespace-separated words in ``text``."""
    return len(text.split())


def _checkable_items(body):
    """Lines in ``body`` that count as checkable DONE WHEN items."""
    items = []
    for line in body.splitlines():
        stripped = line.strip()
        if stripped.startswith("- ") or stripped.startswith("* ") or stripped.startswith("1."):
            items.append(stripped)
    return items


def _has_backtick_command(text):
    """True if ``text`` names a command inside backticks."""
    return bool(re.search(r"`[^`]+`", text))


def _split_files_entries(body):
    """Split a FILES body into individual entries."""
    entries = []
    for line in body.splitlines():
        stripped = line.strip()
        if not stripped:
            continue
        if stripped.startswith("- ") or stripped.startswith("* "):
            stripped = stripped[2:].strip()
        for piece in stripped.split(","):
            piece = piece.strip()
            if piece:
                entries.append(piece)
    return entries


def lint(text, repo_root=None):
    """Return the list of problems in a hand-off brief; an empty list means ok.

    A brief has four parts - INTENT, OPEN, DONE WHEN, FILES - each either a
    heading or a line that starts with its label (case-insensitive). Each part
    needs at least 20 characters of text before the next part. A brief over
    6000 characters should be split into rows, and a quoted block over 300
    characters should be restated in current terms instead of pasted.

    Additional checks: INTENT must carry at least 12 words; DONE WHEN must hold
    at least 2 checkable items (lines starting "- ", "* " or "1.") unless an
    item names a command in backticks. When ``repo_root`` is given, a FILES
    entry marked "(new)" that already exists, or an INTENT/OPEN line claiming
    "no <name> module exists" while superleader/<name>.py exists, is flagged.
    ``repo_root`` is never read when it is None.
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

    # Intent thin check.
    if found["INTENT"]:
        intent_body = "\n".join(content["INTENT"]).strip()
        if _word_count(intent_body) < 12:
            problems.append("intent is thin")

    # Done when thin check.
    if found["DONE WHEN"]:
        done_body = "\n".join(content["DONE WHEN"]).strip()
        items = _checkable_items(done_body)
        if len(items) < 2 and not _has_backtick_command(done_body):
            problems.append("done when is thin")

    if len(text) > 6000:
        problems.append("too long: split the row")

    if _quoted_blocks_over(text):
        problems.append("a pasted quote: say the intent in current terms")

    if repo_root is not None:
        root = Path(repo_root)
        # FILES entries marked (new) that already exist.
        if found["FILES"]:
            files_body = "\n".join(content["FILES"]).strip()
            seen_paths = set()
            for entry in _split_files_entries(files_body):
                if "(new)" in entry.lower():
                    path = re.sub(r"\(new\)", "", entry, flags=re.IGNORECASE).strip()
                    if not path:
                        continue
                    if path in seen_paths:
                        continue
                    seen_paths.add(path)
                    if (root / path).exists():
                        problems.append("claims new but exists: {}".format(path))
        # OPEN or INTENT lines claiming no module exists.
        for part in ("INTENT", "OPEN"):
            if not found[part]:
                continue
            body_lines = content[part]
            seen_mods = set()
            for line in body_lines:
                for match in re.finditer(r"no\s+([A-Za-z_][\w]*)\s+module\s+exists", line, re.IGNORECASE):
                    name = match.group(1)
                    path = "superleader/{}.py".format(name)
                    if path in seen_mods:
                        continue
                    seen_mods.add(path)
                    if (root / path).exists():
                        problems.append("claims new but exists: {}".format(path))

    return problems


def main(argv=None):
    import sys
    if argv is None:
        argv = sys.argv[1:]
    if not argv:
        sys.stderr.write("usage: python3 -m superleader.brief_lint FILE\n")
        return 2
    with open(argv[0], "r", encoding="utf-8", newline=None) as handle:
        text = handle.read()
    problems = lint(text)
    for problem in problems:
        print(problem)
    return 1 if problems else 0


if __name__ == "__main__":
    raise SystemExit(main())
