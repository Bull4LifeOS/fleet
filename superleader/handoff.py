"""superleader.handoff - build a hand-off brief that passes brief_lint by construction.

A lead hands work on with a brief carrying four parts: INTENT, OPEN, DONE WHEN,
FILES (with a CHECK line under FILES). This module renders those parts from their
fields in the shape brief_lint accepts, and parses its own output back into the
same fields, so every brief a lead sends is well-formed. A done-when that names
no check a command can run is refused here, so a hand-off cannot hand a builder
a wish as its finish line.
"""

import json
import re

try:
    from . import brief_lint
except ImportError:  # pragma: no cover
    import brief_lint

# A done-when item is checkable when it names something a command can verify: a
# backtick command, a test name, or a verb for a check that ran. An item that
# only names an outside audience is a wish, not a finish line -- failure class
# 6, a plan that ends on an audience instead of a passing check -- so build
# refuses it rather than letting a builder stop there.
_BACKTICK_RE = re.compile(r"`[^`]+`")
_TEST_NAME_RE = re.compile(r"\btest\w*|\bpytest\b", re.IGNORECASE)
_CHECK_VERB_RE = re.compile(
    r"\b(?:pass(?:es|ed)?|exit(?:s|ed)?|return(?:s|ed)?|print(?:s|ed)?"
    r"|check(?:s|ed|ing)?)\b",
    re.IGNORECASE)


def _has_checkable_item(done_when):
    """True when one done-when item names something a command can verify.

    A string or a list is checked item by item; one checkable item is enough,
    because a hand-off may name several finish lines. No item means the whole
    done-when is a wish: the build raises rather than emit a brief that lets a
    builder stop at an audience. "check" counts as a verb because a done-when
    saying a board or a row has been checked names a check that ran, not an
    audience that will look.
    """
    items = done_when if isinstance(done_when, (list, tuple)) else [done_when]
    for item in items:
        if item is None:
            continue
        text = str(item)
        if (_BACKTICK_RE.search(text) or _TEST_NAME_RE.search(text)
                or _CHECK_VERB_RE.search(text)):
            return True
    return False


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
        # An item that already begins with a dash is its own bullet: adding the
        # prefix again would render "- - item" and read as a nested list.
        return "\n".join(
            item if item.startswith("-") else "- " + item for item in items)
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


def build(
        intent, open_rows, done_when, files, check, title="", contract=None,
        receipt=None):
    """Build a hand-off brief from its fields.

    Returns markdown text with the headings INTENT, OPEN, DONE WHEN and FILES (the
    check is written under FILES as "CHECK: <check>"). ``open_rows`` and
    ``done_when`` may be a string or a list; a list renders one "- " line per
    item and an empty list renders "none". An optional goal contract or takeover
    receipt is attached as canonical JSON so its state travels with the brief;
    omitting both preserves the original brief and parse shape. Raises
    ``ValueError`` naming the field when ``intent``, ``done_when``, ``files`` or
    ``check`` is empty, and when ``done_when`` names nothing a command can
    verify -- a backtick command, a test name or a verb such as passes, exits,
    returns or prints -- because a hand-off whose done-when only names an
    audience lets a builder stop at a wish (failure class 6, a wrong finish line).
    """
    if _is_empty(intent):
        raise ValueError("intent")
    if _is_empty(done_when):
        raise ValueError("done_when")
    if not _has_checkable_item(done_when):
        raise ValueError(
            "done_when needs a checkable item: a backtick command, a test "
            "name, or a verb such as passes, exits, returns or prints")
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
    if contract is not None:
        contract_text = json.dumps(
            contract, sort_keys=True, separators=(",", ":"), ensure_ascii=False,
            allow_nan=False,
        )
        files_section = files_section + "\nGOAL CONTRACT: " + contract_text
    if receipt is not None:
        receipt_text = json.dumps(
            receipt, sort_keys=True, separators=(",", ":"), ensure_ascii=False,
            allow_nan=False,
        )
        files_section = files_section + "\nTAKEOVER RECEIPT: " + receipt_text
    lines.append(files_section)

    return "\n".join(lines) + "\n"


class _HandoffDict(dict):
    """A dict that also answers to common alias keys for its fields."""

    _ALIASES = {
        "open": "open_rows",
        "done": "done_when",
        "goal_contract": "contract",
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
    and ``check``. A brief built with a goal contract also has ``contract``; one
    built with a takeover receipt also has ``receipt``. Legacy briefs keep
    exactly the original five keys.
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
    no_contract = object()
    attached_contract = no_contract
    no_receipt = object()
    attached_receipt = no_receipt
    remaining = []
    for ln in files_body.splitlines():
        s = ln.strip()
        if check and s.upper().startswith("GOAL CONTRACT:"):
            if attached_contract is no_contract:
                try:
                    attached_contract = json.loads(s[len("GOAL CONTRACT:"):].strip())
                except (TypeError, ValueError):
                    # A malformed attachment is present but unusable; admission
                    # will refuse it instead of parse silently dropping the goal.
                    attached_contract = None
            continue
        if check and s.upper().startswith("TAKEOVER RECEIPT:"):
            if attached_receipt is no_receipt:
                try:
                    attached_receipt = json.loads(s[len("TAKEOVER RECEIPT:"):].strip())
                except (TypeError, ValueError):
                    # Keep a malformed receipt visible as None so admission can
                    # refuse it rather than silently dropping the sender's state.
                    attached_receipt = None
            continue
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
    if attached_contract is not no_contract:
        result["contract"] = attached_contract
    if attached_receipt is not no_receipt:
        result["receipt"] = attached_receipt
    return result
