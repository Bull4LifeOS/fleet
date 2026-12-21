"""superleader.brief - build a hand-off brief from fields and parse one back.

A lead or a planner agent files many rows, and a brief written by hand misses
parts.  This module renders the four (plus) parts of a brief from their fields
in the order the linter and the receiver expect, and reads that text back into
the same fields, so every brief written through it is well-formed by
construction.

This module is live and is not a retire candidate (SL-X I-brief-retire):
:mod:`superleader.files_disjoint` reads every brief's FILES through
:func:`parse` on the landing path, and the brief test suites import
:func:`build` and :func:`parse` directly.  The retire row therefore kept the
module intact and recorded the decision here instead of deleting it.
"""

import re

try:
    from . import brief_lint
except ImportError:  # pragma: no cover
    import brief_lint


def _text(value):
    """Render ``value`` as text without ever raising on messy input.

    Bytes (a file read in binary mode, a Windows editor's output) are
    decoded as UTF-8 with replacement, a leading BOM is dropped, ``None``
    is empty, and anything else goes through ``str`` -- except an object
    whose ``__str__`` raises, which is treated as empty rather than
    crashing a lead agent that fed the module a user's repository.
    """
    if value is None:
        return ""
    if isinstance(value, (bytes, bytearray, memoryview)):
        return bytes(value).decode("utf-8", errors="replace").lstrip("\ufeff")
    if isinstance(value, str):
        return value.lstrip("\ufeff")
    try:
        return str(value).lstrip("\ufeff")
    except Exception:
        return ""


def _single_line(value):
    """Render ``value`` on one line, joining wrapped lines with a space.

    The title, CHECK and IF TIME slots, and each list item, occupy exactly
    one line in the brief format; a newline in them would be read back as
    a new part (or lost), so line breaks are folded instead.
    """
    return " ".join(part.strip() for part in _text(value).splitlines() if part.strip())


def _is_empty(value):
    """True when ``value`` carries no content."""
    if value is None:
        return True
    if isinstance(value, (list, tuple)):
        if not value:
            return True
        return all(_text(item).strip() == "" for item in value)
    return _text(value).strip() == ""


def _render_list(value):
    """Render a list as one '- ' line per item; an empty list becomes 'none'.

    Items that carry no content (``None``, ``""``, whitespace, empty
    bytes) are skipped rather than rendered as ``- None`` / ``- `` lines
    that parsing cannot read back.
    """
    if value is None:
        return "none"
    if isinstance(value, (list, tuple)):
        items = [_single_line(item) for item in value]
        items = [item for item in items if item]
        if not items:
            return "none"
        return "\n".join("- " + item for item in items)
    text = _text(value).strip()
    return text if text else "none"


def _section(label, value):
    """Render one part.  Lists become a heading line followed by '- ' items."""
    if value is None:
        value = ""
    if isinstance(value, (list, tuple)):
        return "{}:\n{}".format(label, _render_list(value))
    text = _text(value).strip()
    if text == "":
        text = "none"
    return "{}: {}".format(label, text)


def _scalar_text(value):
    """Render ``value`` as a single scalar string."""
    if value is None:
        return ""
    if isinstance(value, (list, tuple)):
        parts = [_text(item).strip() for item in value]
        return ", ".join(part for part in parts if part)
    return _text(value).strip()


def _one_line(value):
    """Render ``value`` (scalar or list) as one line for a single-line slot."""
    return _single_line(_scalar_text(value))


def build(title, intent, open_rows, done, files, check, if_time=None):
    """Build a hand-off brief from its fields.

    Returns markdown with a ``# title`` heading (when ``title`` is given) and
    the parts in order: INTENT, OPEN ROWS, DONE WHEN, FILES, CHECK and, only
    when ``if_time`` is given, an ``IF TIME:`` line.  ``done`` is rendered as
    one ``- `` line per item.  Raises ``ValueError`` naming the missing part
    when ``intent``, ``done``, ``files`` or ``check`` is empty.
    """
    if _is_empty(intent):
        raise ValueError("missing part: INTENT (intent)")
    if _is_empty(done):
        raise ValueError("missing part: DONE WHEN (done)")
    if _is_empty(files):
        raise ValueError("missing part: FILES (files)")
    if _is_empty(check):
        raise ValueError("missing part: CHECK (check)")

    lines = []
    title_text = _one_line(title)
    if title_text:
        lines.append("# " + title_text)
        lines.append("")

    lines.append(_section("INTENT", intent))
    lines.append(_section("OPEN ROWS", open_rows))
    lines.append(_section("DONE WHEN", done))

    files_section = _section("FILES", files)
    files_section = files_section + "\nCHECK: " + _one_line(check)
    if_time_text = _one_line(if_time)
    if if_time_text:
        files_section = files_section + "\nIF TIME: " + if_time_text
    lines.append(files_section)

    return "\n".join(lines) + "\n"


def _split_parts(text):
    """Split a brief into its parts using brief_lint's matching rules."""
    content = {part: [] for part in brief_lint.PARTS}
    current = None
    for line in _text(text).splitlines():
        # A BOM before a label (not only at the very start of the text)
        # must not stop the label being recognised.
        part, rest = brief_lint._match_part(line.strip().lstrip("\ufeff"))
        if part is not None:
            current = part
            if part == "OPEN" and rest:
                match = re.match(r"ROWS\b\s*[:\-\u2014]?\s*(.*)$", rest, re.IGNORECASE)
                if match:
                    rest = match.group(1).strip()
            if rest:
                content[part].append(rest)
        elif current is not None:
            content[current].append(line)
    return content


def _bullet_text(line):
    """Text after a '- '/'* ' marker (a bare marker counts), else ``None``.

    Handwritten briefs use ``* `` bullets (brief_lint counts them as
    checkable items) and sometimes an empty ``-`` bullet; both must parse
    as items instead of collapsing the whole body into one string.
    """
    stripped = _text(line).strip()
    if stripped in ("-", "*"):
        return ""
    if stripped.startswith("- ") or stripped.startswith("* "):
        return stripped[2:].strip()
    return None


def _bullets(lines):
    """Item texts when every line is a bullet, else ``None``."""
    if not lines:
        return None
    items = [_bullet_text(ln) for ln in lines]
    if all(item is not None for item in items):
        return items
    return None


def _list_if_markers(body):
    """Return a list when ``body`` contains '- ' item lines, else a string.

    A body of exactly 'none' becomes an empty list, matching build's rendering
    of an empty list.
    """
    body = _text(body)
    stripped = body.strip()
    if stripped == "none":
        return []
    lines = [ln.strip() for ln in body.splitlines() if ln.strip() != ""]
    items = _bullets(lines)
    if items is not None:
        return items
    return stripped


def _list_always(body):
    """Return ``body`` as a list of items (one per '- ' line, or one item)."""
    body = _text(body)
    stripped = body.strip()
    if stripped == "none" or stripped == "":
        return []
    lines = [ln.strip() for ln in body.splitlines() if ln.strip() != ""]
    items = _bullets(lines)
    if items is not None:
        return items
    return [stripped]


def _looks_like_file_line(line):
    """True when ``line`` looks like a FILES entry or a known sub-key."""
    stripped = _text(line).strip()
    if not stripped:
        return True
    upper = stripped.upper()
    return (
        upper.startswith("CHECK")
        or upper.startswith("IF TIME")
        or stripped.startswith("- ")
        or stripped.startswith("* ")
    )



def _drop_trailing_note(body):
    """Drop a trailing free-form note from a FILES body."""
    lines = _text(body).splitlines()
    while lines and not lines[-1].strip():
        lines.pop()
    last_blank = None
    for i, line in enumerate(lines):
        if not line.strip():
            last_blank = i
    if last_blank is not None and last_blank < len(lines) - 1:
        tail = lines[last_blank + 1:]
        if not any(_looks_like_file_line(ln) for ln in tail):
            lines = lines[:last_blank]
            while lines and not lines[-1].strip():
                lines.pop()
    return "\n".join(lines).strip()


def parse(text):
    """Parse a brief produced by :func:`build` back into its fields.

    Returns a dict with keys ``title``, ``intent``, ``open_rows``, ``done``,
    ``files``, ``check`` and ``if_time``.  ``done`` is always a list.
    """
    text = _text(text)

    title = ""
    for line in text.splitlines():
        stripped = line.strip().lstrip("\ufeff")
        if stripped:
            if stripped.startswith("#"):
                title = stripped.lstrip("#").strip()
            break

    parts = _split_parts(text)

    intent_body = "\n".join(parts["INTENT"]).strip()
    open_body = "\n".join(parts["OPEN"]).strip()
    done_body = "\n".join(parts["DONE WHEN"]).strip()
    files_body = "\n".join(parts["FILES"]).strip()

    check = ""
    if_time = None
    remaining = []
    for ln in files_body.splitlines():
        s = ln.strip()
        upper = s.upper()
        if upper.startswith("CHECK:"):
            if not check:
                check = s[len("CHECK:"):].strip()
            continue
        if upper.startswith("CHECK "):
            rest = s[5:].strip()
            if rest[:1] in (":", "-", "\u2014"):
                rest = rest[1:].strip()
            if not check and rest:
                check = rest
            continue
        if upper.startswith("IF TIME:"):
            if if_time is None:
                value = s[len("IF TIME:"):].strip()
                if value:
                    if_time = value
            continue
        if upper.startswith("IF TIME "):
            rest = s[7:].strip()
            if rest[:1] in (":", "-", "\u2014"):
                rest = rest[1:].strip()
            if if_time is None and rest:
                if_time = rest
            continue
        remaining.append(ln)

    files_body = _drop_trailing_note("\n".join(remaining).strip())

    open_rows = _list_if_markers(open_body)
    done = _list_always(done_body)

    files_lines = [ln.strip() for ln in files_body.splitlines() if ln.strip()]
    files_items = _bullets(files_lines)
    if files_items is not None:
        files_value = files_items
    else:
        files_value = files_body

    result = {}
    result["title"] = title
    result["intent"] = intent_body
    result["open_rows"] = open_rows
    result["done"] = done
    result["files"] = files_value
    result["check"] = check
    result["if_time"] = if_time
    return result
