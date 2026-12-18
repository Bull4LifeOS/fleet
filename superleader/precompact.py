"""superleader.precompact - write the lead's handoff to disk before a compaction.

The handoff renderer in :mod:`superleader.handoff` builds brief-shaped text, but
nothing called it before a context compaction, so the lead's state lived only in
the window that was about to be cut. This module is that missing call: it renders
open rows, claims, decisions and the next step into a brief-shaped file (so
:mod:`superleader.brief_lint` accepts it) and writes it to one path, overwriting
any earlier handoff there. After a compaction, reading that one file resumes work.
"""

import os
from pathlib import Path

try:
    from . import handoff as _handoff
except ImportError:  # pragma: no cover
    import handoff as _handoff

# Fixed framing for INTENT. It is long enough to satisfy the lint's thin-intent
# check (>= 12 words, >= 20 characters) whatever the caller passes in.
_INTENT = (
    "Pre-compaction handoff written before the lead context is cut so the next "
    "agent can resume from disk alone, without relying on memory that was lost "
    "in the compaction"
)

# Container keys a caller may wrap a list in, e.g. a board payload
# ``{"tasks": [...]}`` passed straight through as ``rows``.
_CONTAINER_KEYS = (
    "rows",
    "tasks",
    "items",
    "open_rows",
    "claims",
    "decisions",
    "next_step",
    "next",
)

# Keys that mark a dict as one row/record rather than a container or a mapping.
_IDENTITY_KEYS = ("id", "title", "name", "status", "assignee", "agent")

# Attributes read off a record object (e.g. a row object with .id/.title).
_RECORD_ATTRS = _IDENTITY_KEYS + (
    "row",
    "claim",
    "decision",
    "text",
    "step",
    "next_step",
    "summary",
    "description",
    "note",
)


def _clean(value):
    """Collapse ``value`` to one line of text.

    Newlines become spaces so a multi-line item can never start a new section,
    read as a quoted block, or break the one-bullet-per-item layout. ``None`` and
    an object whose ``__str__`` raises become empty text, bytes are decoded, and
    lone surrogates are replaced so writing the result as UTF-8 cannot fail: a
    handoff is written while the context is being cut and must accept any row.
    """
    if value is None:
        return ""
    if isinstance(value, (bytes, bytearray, memoryview)):
        try:
            text = bytes(value).decode("utf-8", "replace")
        except Exception:
            return ""
    elif isinstance(value, str):
        text = value
    else:
        try:
            text = str(value)
        except Exception:
            return ""
    text = " ".join(text.split()).lstrip("\ufeff")
    return text.encode("utf-8", "replace").decode("utf-8")


def _format_value(value):
    """Render a dict value as flat text: sequences join with ', ', dicts flatten."""
    if isinstance(value, dict):
        parts = []
        for key, sub in value.items():
            if sub is None or sub == "" or sub == []:
                continue
            parts.append("%s: %s" % (key, _format_value(sub)))
        return "; ".join(parts)
    if isinstance(value, (list, tuple, set, frozenset)):
        pieces = []
        for item in value:
            rendered = _format_item(item)
            if rendered:
                pieces.append(rendered)
        return ", ".join(pieces)
    if value is None:
        return ""
    return _clean(value)


def _format_dict(item):
    """Render one record dict as a single readable line.

    An ``id`` plus ``title``/``name`` pair stays together as ``"<id> <title>"``
    (the way a board row reads); every other non-empty field follows as
    ``key: value`` so no caller-supplied fact is dropped.
    """
    used = set()
    parts = []
    title_key = "title" if "title" in item else "name" if "name" in item else None
    if "id" in item and title_key:
        parts.append(_clean("%s %s" % (item.get("id"), item.get(title_key))))
        used.update(("id", title_key))
    elif "id" in item:
        parts.append(_clean(item.get("id")))
        used.add("id")
    elif title_key:
        parts.append(_clean(item.get(title_key)))
        used.add(title_key)
    for key, value in item.items():
        if key in used or value is None or value == "" or value == [] or value == {}:
            continue
        rendered = _format_value(value)
        if rendered:
            parts.append("%s: %s" % (key, rendered))
    return _clean("; ".join(parts))


def _record_dict(value):
    """Return ``value`` as a dict when it is a record object, else None.

    A row may arrive as an object with attributes rather than a dict; paths and
    plain scalars are not records and return None here.
    """
    if isinstance(value, (str, bytes, dict, list, tuple, set, frozenset, Path)):
        return None
    record = {}
    try:
        stored = vars(value)
    except TypeError:
        stored = {}
    if isinstance(stored, dict):
        record.update(stored)
    for attr in _RECORD_ATTRS:
        if attr not in record and hasattr(value, attr):
            try:
                attr_value = getattr(value, attr)
            except Exception:  # noqa: BLE001 - a property that raises is not a fact
                continue
            if not callable(attr_value):
                record[attr] = attr_value
    if any(key in record for key in _IDENTITY_KEYS):
        return record
    return None


def _format_item(item):
    """Render one item (string, record dict, or nested sequence) as one line."""
    if item is None:
        return ""
    if isinstance(item, dict):
        return _format_dict(item)
    record = _record_dict(item)
    if record is not None:
        return _format_dict(record)
    if isinstance(item, (list, tuple, set, frozenset)):
        pieces = []
        for sub in item:
            rendered = _format_item(sub)
            if rendered:
                pieces.append(rendered)
        return "; ".join(pieces)
    return _clean(item)


def _items(value):
    """Normalise a rows/claims/decisions/next-step argument to a list of lines.

    Accepts ``None`` (no items), a single string or record dict (one item, never
    split into characters), a mapping of label to value, a container dict such
    as ``{"tasks": [...]}``, or a list/tuple/set of any of those. Empty entries
    are dropped so the caller can pad with a fallback sentence instead.
    """
    if value is None:
        return []
    if isinstance(value, (str, bytes)):
        text = _clean(value)
        return [text] if text else []
    if isinstance(value, dict):
        if not any(key in value for key in _IDENTITY_KEYS):
            for key in _CONTAINER_KEYS:
                if isinstance(value.get(key), (list, tuple, set, frozenset, str)):
                    return _items(value.get(key))
        rendered = _format_dict(value)
        return [rendered] if rendered else []
    if isinstance(value, (list, tuple, set, frozenset)):
        items = []
        # Sets have no order; sort their text so output is deterministic.
        sequence = sorted(value, key=lambda item: str(item)) if isinstance(
            value, (set, frozenset)
        ) else value
        for item in sequence:
            items.extend(_items(item))
        return items
    record = _record_dict(value)
    if record is not None:
        rendered = _format_dict(record)
        return [rendered] if rendered else []
    try:
        iterator = iter(value)
    except TypeError:
        text = _clean(value)
        return [text] if text else []
    items = []
    for item in iterator:
        items.extend(_items(item))
    return items


def _fit(lists):
    """Shrink item lists in place until they fit the lint's 6000-character limit.

    Whitespace beyond the item text (a bullet marker and newline per item, the
    fixed framing, and the next step's second copy after CHECK) also counts, so a
    handoff of thousands of tiny rows cannot slip past an item-only budget. The
    longest item is halved first, preserving as much content as possible; only
    when every item is short are items dropped, from the end of the longest list.
    Normal-sized handoffs are returned untouched.
    """
    budget = 4200
    while True:
        weight = sum(len(item) + 3 for group in lists for item in group)
        # NEXT STEP is rendered twice: once as a DONE WHEN item and once after
        # CHECK, so its text contributes to the rendered length twice.
        weight += sum(len(item) + 3 for item in lists[3])
        if weight <= budget:
            return
        longest = None
        longest_group = None
        for group in lists:
            for index, item in enumerate(group):
                if longest is None or len(item) > len(longest[1]):
                    longest = (index, item)
                    longest_group = group
        if longest is None:
            return
        index, item = longest
        if len(item) > 120:
            longest_group[index] = item[: max(60, len(item) // 2)].rstrip() + "..."
        else:
            # All items are short; drop from the end of the longest list.
            largest = max(lists, key=len)
            if not largest:
                return
            largest.pop()


def _bullets(items, fallback):
    """Render ``items`` as '- ' lines, or one fallback bullet when empty."""
    lines = ["- " + item for item in items if item]
    return lines if lines else ["- " + fallback]


def render(
        rows=None, claims=None, decisions=None, next_step=None, path=None,
        receipt=None):
    """Render a pre-compaction handoff as brief-shaped text.

    ``rows``, ``claims`` and ``decisions`` may each be a string, a record dict,
    a mapping, or a list of those; ``next_step`` is usually a string. Empty or
    ``None`` inputs render an explicit "none recorded" line rather than a blank
    section, so the result passes :func:`superleader.brief_lint.lint` for any
    input, while every supplied item appears verbatim (flattened to one line).
    ``path``, when given, is named in the FILES section so the reader knows
    which file on disk they are holding. An optional takeover ``receipt`` uses
    the same canonical attachment as another-seat handoffs; omitting it leaves
    the resumed-self output unchanged.
    """
    row_items = _items(rows)
    claim_items = _items(claims)
    decision_items = _items(decisions)
    next_items = _items(next_step)
    _fit([row_items, claim_items, decision_items, next_items])
    next_text = "; ".join(next_items)

    if next_text:
        resume_item = "the recorded next step is taken first: " + next_text
        next_line = "NEXT STEP: " + next_text
    else:
        resume_item = (
            "this handoff has been read first and the board checked "
            "for open rows to take next"
        )
        next_line = (
            "NEXT STEP: read this handoff file first, check the board for "
            "open rows, and record the next decision before taking new work"
        )

    where = _clean(path) if path else ""
    files_line = (
        "- this pre-compaction handoff file at %s, plus the board named "
        "in the sections above" % where
        if where
        else "- this pre-compaction handoff file, plus the board named "
        "in the sections above"
    )

    # Build through handoff.build so the four lint parts keep the exact shape
    # handoff guarantees, then add the claims/decisions/next-step headings
    # inside the OPEN, DONE WHEN and FILES bodies they belong to.
    open_rows = row_items if row_items else [
        "no open rows were recorded before compaction"
    ]
    done_when = [
        resume_item,
        "the board, the claims and the open rows above have been checked "
        "and still agree before new work is taken",
    ]
    text = _handoff.build(
        _INTENT,
        open_rows,
        done_when,
        files_line[2:],
        "read this handoff file first after compaction, then take the "
        "recorded next step named below",
        title="Pre-compaction handoff",
        receipt=receipt,
    )

    # Insert CLAIMS at the end of the OPEN body, DECISIONS at the end of the
    # DONE WHEN body, and NEXT STEP after CHECK. Anchoring on the next part's
    # heading keeps each addition inside the section it belongs to.
    claims_block = "\nCLAIMS:\n" + "\n".join(
        _bullets(claim_items, "no claims were recorded before compaction")
    )
    # A handoff whose rows and claims are both a few characters long would
    # leave OPEN under the lint's 20-character minimum; pad it with a plain
    # framing line rather than inventing state.
    open_body = "\n".join(open_rows) + claims_block
    if len(open_body) < 40:
        claims_block += "\n- end of the open rows and claims recorded before compaction"
    text = text.replace("\nDONE WHEN:", claims_block + "\nDONE WHEN:", 1)

    decisions_block = "\nDECISIONS:\n" + "\n".join(
        _bullets(
            decision_items,
            "no decisions were recorded before compaction and none is invented here",
        )
    )
    text = text.replace("\nFILES:", decisions_block + "\nFILES:", 1)

    return text.rstrip("\n") + "\n" + next_line + "\n"


def _destination(path):
    """Return ``path`` as a :class:`Path`, or raise ``ValueError`` when unnamed.

    A caller may pass a string, ``Path``, another path-like, or a filesystem-
    encoded bytes path; bytes are decoded with :func:`os.fsdecode`. Rejecting a
    blank value here means a bug in the caller cannot overwrite the current
    directory or an unrelated file.
    """
    if path is None:
        raise ValueError("path")
    try:
        raw = os.fspath(path)
    except TypeError:
        raise ValueError("path")
    if isinstance(raw, bytes):
        raw = os.fsdecode(raw)
    if not str(raw).strip():
        raise ValueError("path")
    return Path(raw)


def write(
        path, rows=None, claims=None, decisions=None, next_step=None, receipt=None):
    """Write the pre-compaction handoff to ``path`` and return that path.

    Parent directories are created when missing. Writing is a plain overwrite,
    so calling this twice keeps exactly one file at ``path`` holding the newest
    handoff -- the stale state from the earlier call is gone. The optional
    takeover ``receipt`` is forwarded to :func:`render` unchanged. Raises
    ``ValueError`` when ``path`` is empty or is not path-like.
    """
    dest = _destination(path)
    text = render(rows, claims, decisions, next_step, path=dest, receipt=receipt)
    parent = dest.parent
    if str(parent) not in ("", "."):
        parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(text, encoding="utf-8")
    return dest


__all__ = ["write", "render"]
