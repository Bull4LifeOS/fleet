"""superleader.brief_lint - check that a hand-off brief carries the four parts.

A receiver of a brief should not have to ask what is wanted, what else is open,
when it counts as done, or which files to touch. This module checks that a brief
carries all four of those parts and that none of them is empty, and flags two
common failure modes: a brief so long it should be split into rows, and a brief
that pastes a quoted block instead of stating the intent in current terms.
"""

import os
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
                # OPEN-NONE (engine 12-20): "OPEN ROWS" is the same label (the planner template's heading), not OPEN + the text "ROWS".
                if part == "OPEN" and re.match(r"(?i)rows\b", rest):
                    rest = rest[4:].strip()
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
        if (
            stripped.startswith("- ")
            or stripped.startswith("* ")
            or re.match(r"\d+[.)](\s|$)", stripped)
        ):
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


def _coerce_text(text):
    """Return ``text`` as str without ever raising on messy input.

    A lead agent may hand lint bytes read from a file, or values of the
    wrong type entirely; bytes decode as UTF-8 (replacement characters
    for bad bytes) so a real brief still lints, and anything that cannot
    be stringified becomes empty rather than crashing the caller.
    """
    if text is None:
        return ""
    if isinstance(text, str):
        return text
    if isinstance(text, (bytes, bytearray, memoryview)):
        return bytes(text).decode("utf-8", errors="replace")
    try:
        return str(text)
    except Exception:
        return ""


def _safe_exists(path):
    """True if ``path`` exists; False instead of raising on any I/O failure.

    Probing a path named by a brief must never crash lint: permission
    errors, embedded NUL bytes, and injected I/O failures all degrade
    to "does not exist" so the rest of the lint still reports.
    """
    try:
        return bool(path.exists())
    except (OSError, ValueError):
        return False


def _normalise_files_path(path):
    """Return a FILES entry path with forward slashes.

    A brief written on another platform names files with backslashes;
    on this platform that is a different (missing) file, so the
    separator is normalised before the path is probed or reported.
    """
    return path.strip().replace("\\", "/")


def _is_relative_inside(path):
    """True if a normalised path stays inside the repo root.

    Absolute, drive-letter, and ".." entries would make the exists
    probe escape the given root, so they are not probed at all.
    """
    if not path or path.startswith("/"):
        return False
    if re.match(r"[A-Za-z]:", path):
        return False
    return ".." not in path.split("/")


def lint(text, repo_root=None):
    """Return the list of problems in a hand-off brief; an empty list means ok.

    A brief has four parts - INTENT, OPEN, DONE WHEN, FILES - each either a
    heading or a line that starts with its label (case-insensitive). Each part
    needs at least 20 characters of text before the next part. A brief over
    6000 characters should be split into rows, and a quoted block over 300
    characters should be restated in current terms instead of pasted.

    Additional checks: INTENT must carry at least 12 words; DONE WHEN must hold
    at least 2 checkable items (lines starting "- ", "* ", or a
    number with "." or ")" such as "1." or "2)"; "1.5 hours" is prose) unless an
    item names a command in backticks. When ``repo_root`` is given, a FILES
    entry marked "(new)" that already exists, or an INTENT/OPEN line claiming
    "no <name> module exists" while superleader/<name>.py exists, is flagged.
    ``repo_root`` is never read when it is None.
    """
    text = _coerce_text(text)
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
            # OPEN-NONE (engine 12-20, row t_2612201930483e5e08): "none" is a whole answer for OPEN - the feeder checks the FILES
            # overlap with open rows itself - so it passes the floor; 12-20 the planners' "OPEN ROWS: none" dropped 19 good rows.
            if len(body) < 20 and not (part == "OPEN" and re.match(r"(?i)none\b", body)):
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

    root = None
    if repo_root is not None:
        try:
            if isinstance(repo_root, (bytes, bytearray)):
                root = Path(os.fsdecode(bytes(repo_root)))
            else:
                root = Path(repo_root)
        except Exception:
            # A repo_root of the wrong type (or a path-like that raises)
            # simply skips the filesystem checks instead of crashing.
            root = None
    if root is not None:
        # FILES entries marked (new) that already exist.
        if found["FILES"]:
            files_body = "\n".join(content["FILES"]).strip()
            seen_paths = set()
            for entry in _split_files_entries(files_body):
                if "(new)" in entry.lower():
                    path = _normalise_files_path(
                        re.sub(r"\(new\)", "", entry, flags=re.IGNORECASE)
                    )
                    if not _is_relative_inside(path):
                        continue
                    if path in seen_paths:
                        continue
                    seen_paths.add(path)
                    if _safe_exists(root / path):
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
                    if _safe_exists(root / path):
                        problems.append("claims new but exists: {}".format(path))

    return problems


def main(argv=None):
    """Lint the brief in the file named by ``argv[0]``; return an exit code.

    Returns 0 when the brief lints clean, 1 when it has problems, and 2
    for usage errors or a file that cannot be read, so a missing or
    unreadable file is reported on stderr instead of crashing.
    """
    import sys
    usage = "usage: python3 -m superleader.brief_lint FILE\n"
    if argv is None:
        argv = sys.argv[1:]
    elif isinstance(argv, (str, bytes, os.PathLike)):
        argv = [argv]
    else:
        try:
            argv = list(argv)
        except TypeError:
            sys.stderr.write(usage)
            return 2
    if not argv:
        sys.stderr.write(usage)
        return 2
    try:
        path = os.fspath(argv[0])
    except TypeError:
        sys.stderr.write(usage)
        return 2
    try:
        with open(path, "r", encoding="utf-8", errors="replace", newline=None) as handle:
            text = handle.read()
    except (OSError, ValueError) as exc:
        sys.stderr.write("brief_lint: cannot read {}: {}\n".format(path, exc))
        return 2
    problems = lint(text)
    for problem in problems:
        print(problem)
    return 1 if problems else 0


if __name__ == "__main__":
    raise SystemExit(main())
