"""superleader.handoff - build a hand-off brief that passes brief_lint by construction.

A lead hands work on with a brief carrying four parts: INTENT, OPEN, DONE WHEN,
FILES (with a CHECK line under FILES). This module renders those parts from their
fields in the shape brief_lint accepts, and parses its own output back into the
same fields, so every brief a lead sends is well-formed.
"""

try:
    from . import brief_lint
except ImportError:  # pragma: no cover
    import brief_lint


def _is_empty(value, allow_empty_list=False):
    """True when ``value`` carries no content."""
    if value is None:
        return True
    if isinstance(value, (list, tuple)):
        if allow_empty_list:
            return False
        # A list of blank strings carries no more content than an empty list.
        return all(_is_empty(item) for item in value)
    return str(value).strip() == ""


def _render_list(value):
    """Render a list as one '- ' line per item; an empty list becomes 'none'."""
    if value is None:
        return "none"
    if isinstance(value, (list, tuple)):
        # One item must stay on one line so parse can recover the same list.
        items = [" ".join(str(item).split()) for item in value]
        items = [item for item in items if item]
        if not items:
            return "none"
        return "\n".join("- " + item for item in items)
    text = str(value).strip()
    return text if text else "none"


def _section(label, value):
    """Render one part. Lists become a heading line followed by '- ' items."""
    if value is None:
        value = ""
    if isinstance(value, (list, tuple)):
        return "{}:\n{}".format(label, _render_list(value))
    text = str(value).strip()
    if text == "":
        text = "none"
    return "{}: {}".format(label, text)


def build(intent, open_rows, done_when, files, check, title=""):
    """Build a hand-off brief from its fields.

    Returns markdown text with the headings INTENT, OPEN, DONE WHEN and FILES (the
    check is written under FILES as "CHECK: <check>"). ``open_rows`` and
    ``done_when`` may be a string or a list; a list renders one "- " line per
    item and an empty list renders "none". Raises ``ValueError`` naming the
    field when ``intent``, ``done_when``, ``files`` or ``check`` is empty.
    """
    if _is_empty(intent):
        raise ValueError("intent")
    if _is_empty(done_when):
        raise ValueError("done_when")
    if _is_empty(files):
        raise ValueError("files")
    if _is_empty(check):
        raise ValueError("check")
    # A check names one command line; collapse stray newlines so parse keeps it
    # with FILES instead of mistaking the rest for file entries.
    check_text = " ".join(str(check).split())

    lines = []
    if str(title or "").strip():
        lines.append("# " + str(title).strip())
        lines.append("")

    lines.append(_section("INTENT", intent))
    lines.append(_section("OPEN", open_rows))
    lines.append(_section("DONE WHEN", done_when))
    files_section = _section("FILES", files)
    files_section = files_section + "\nCHECK: " + check_text
    lines.append(files_section)

    return "\n".join(lines) + "\n"


class _HandoffDict(dict):
    """A dict that also answers to common alias keys for its fields."""

    _ALIASES = {
        "open": "open_rows",
        "done": "done_when",
    }

    def __getitem__(self, key):
        key = self._ALIASES.get(key, key)
        return super().__getitem__(key)

    def get(self, key, default=None):
        key = self._ALIASES.get(key, key)
        return super().get(key, default)

    def __contains__(self, key):
        if key in self._ALIASES:
            key = self._ALIASES[key]
        return super().__contains__(key)


def _split_parts(text):
    """Split a brief into its four parts using brief_lint's matching rules."""
    content = {part: [] for part in brief_lint.PARTS}
    current = None
    for line in (text or "").splitlines():
        part, rest = brief_lint._match_part(line)
        if part is not None:
            current = part
            if rest:
                content[part].append(rest)
        elif current is not None:
            content[current].append(line)
    return content


def _list_if_markers(body):
    """Return a list when ``body`` contains '- ' item lines, else a string.

    A body of exactly 'none' becomes an empty list, matching build's rendering
    of an empty list.
    """
    stripped = body.strip()
    if stripped == "none":
        return []
    lines = [ln.strip() for ln in body.splitlines() if ln.strip() != ""]
    if lines and all(ln.startswith("- ") for ln in lines):
        return [ln[2:].strip() for ln in lines]
    return stripped


def parse(text):
    """Parse a brief produced by :func:`build` back into its fields.

    Returns a dict with keys ``intent``, ``open_rows``, ``done_when``, ``files``
    and ``check``.
    """
    text = "" if text is None else text
    if isinstance(text, bytes):
        text = text.decode("utf-8", "replace")
    elif not isinstance(text, str):
        text = str(text)
    # A BOM is invisible in editors but would hide the first INTENT heading.
    text = text.lstrip("\ufeff")
    parts = _split_parts(text)

    intent_body = "\n".join(parts["INTENT"]).strip()
    open_body = "\n".join(parts["OPEN"]).strip()
    done_body = "\n".join(parts["DONE WHEN"]).strip()
    files_body = "\n".join(parts["FILES"]).strip()

    check = ""
    remaining = []
    for ln in files_body.splitlines():
        s = ln.strip()
        if s.upper().startswith("CHECK:"):
            if not check:
                check = s[len("CHECK:"):].strip()
            continue
        if s.upper().startswith("CHECK "):
            rest = s[5:].strip()
            if rest[:1] in (":", "-", "\u2014"):
                rest = rest[1:].strip()
            if not check and rest:
                check = rest
            continue
        remaining.append(ln)
    files_body = "\n".join(remaining).strip()

    open_rows = _list_if_markers(open_body)
    done_when = _list_if_markers(done_body)

    files_lines = [ln.strip() for ln in files_body.splitlines() if ln.strip()]
    if files_lines and all(ln.startswith("- ") for ln in files_lines):
        files_value = [ln[2:].strip() for ln in files_lines]
    else:
        files_value = files_body

    result = _HandoffDict()
    result["intent"] = intent_body
    result["open_rows"] = open_rows
    result["done_when"] = done_when
    result["files"] = files_value
    result["check"] = check
    return result
