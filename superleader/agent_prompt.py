"""superleader.agent_prompt - build the single prompt a headless agent receives for one row.

Every adapter needs the same ingredients in the same order - the row id, its
title, its body, and the brief (with its CHECK command) - instead of each
adapter improvising from title and body alone and dropping the brief. This
module is that shared builder: it reads a row given as a mapping or as an
attribute object, never mutates it, and appends one final instruction telling
the agent to print exactly one RESULT line.
"""

from collections.abc import Mapping

__all__ = ["build_prompt"]

# Field names tried, in order, as the body when a row carries its work under a
# prompt-like alias instead of a ``body`` field.
_BODY_ALIASES = ("prompt", "message", "text")

# The one closing instruction every prompt ends with, so the shared runner can
# read the agent's done / blocked / failed status from its final line.
_FINAL_LINE = (
    "Print exactly one final RESULT line in the form "
    "RESULT: done, RESULT: blocked, or RESULT: failed."
)


def _text(value):
    """Return ``value`` as stripped text, because row fields may be non-strings."""
    if value is None:
        return ""
    if isinstance(value, (bytes, bytearray)):
        return value.decode("utf-8", "replace").strip()
    if isinstance(value, str):
        return value.strip()
    return str(value).strip()


def _field(row, name):
    """Read field ``name`` from a mapping row or an attribute row without mutating it."""
    if row is None:
        return None
    if isinstance(row, Mapping):
        return row.get(name)
    value = getattr(row, name, None)
    if value is not None:
        return value
    getter = getattr(row, "get", None)
    if callable(getter):
        try:
            return getter(name, None)
        except TypeError:
            return value
    return value


def build_prompt(row, brief=None):
    """Build the prompt string for one board ``row`` plus an optional ``brief``.

    ``row`` may be a mapping or an attribute object carrying any of ``id``,
    ``title`` and ``body``. When there is no usable ``body`` text, the first
    non-empty ``prompt``, ``message`` or ``text`` field is used as the body.
    The prompt is the row id (when present), then the title, then the body,
    then ``brief`` verbatim (when given), and finally one instruction line
    telling the agent to print exactly one final RESULT line. Raises
    ``ValueError`` when the row yields no id, title, body or prompt-alias
    text. The input row is never mutated.
    """
    row_id = _text(_field(row, "id"))
    title = _text(_field(row, "title"))
    body = _text(_field(row, "body"))
    if not body:
        for alias in _BODY_ALIASES:
            body = _text(_field(row, alias))
            if body:
                break

    if not (row_id or title or body):
        raise ValueError(
            "row has no id, title, body, or prompt/message/text text"
        )

    parts = []
    if row_id:
        parts.append(row_id)
    if title:
        parts.append(title)
    if body:
        parts.append(body)

    if brief is not None:
        brief_text = brief if isinstance(brief, str) else _text(brief)
        if isinstance(brief, (bytes, bytearray)):
            brief_text = brief.decode("utf-8", "replace")
        if brief_text.strip():
            parts.append(brief_text)

    parts.append(_FINAL_LINE)
    return "\n\n".join(parts)
