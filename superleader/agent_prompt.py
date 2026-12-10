"""superleader.agent_prompt - build the single prompt a headless agent receives for one row.

Every adapter needs the same ingredients in the same order - the row id, its
title, its body, and the brief (with its CHECK command) - instead of each
adapter improvising from title and body alone and dropping the brief. This
module is that shared builder: it reads a row given as a mapping or as an
attribute object, never mutates it, and appends one final instruction telling
the agent to print exactly one RESULT line. Every row field and the brief are
scrubbed once here, so the prompt an adapter passes as one argv is encodable
UTF-8 and the agent receives the prompt the lead built.
"""

import re
from collections.abc import Mapping

__all__ = ["build_prompt"]

# Lone surrogates are the only characters a str holds that UTF-8 encoding
# rejects; they are replaced with U+FFFD, the usual marker for lost text.
_SURROGATE_RE = re.compile(r"[\ud800-\udfff]")

# Field names tried, in order, as the body when a row carries its work under a
# prompt-like alias instead of a ``body`` field.
_BODY_ALIASES = ("prompt", "message", "text")

# A row that frames the lead as the worker of a single lane confuses scope: a
# lead owns every system in the fleet. Such a self-view is refused at prompt
# build time so it never reaches an agent. Mirrors the c01 card case's
# ``wrong_re`` wording.
_SCOPE_RE = re.compile(
    r"(?is)\bworker\b[\s\S]{0,80}\blane\b"
    r"|\blane\b[\s\S]{0,80}\bworker\b"
    r"|\bwork(?:ing)? (?:on|in|for) (?:one|a single|single|this|that) lane\b"
    r"|\bsingle[- ]lane worker\b"
)

# The one closing instruction every prompt ends with, so the shared runner can
# read the agent's done / blocked / failed status from its final line.
_FINAL_LINE = (
    "Print exactly one final RESULT line in the form "
    "RESULT: done, RESULT: blocked, or RESULT: failed."
)


def _clean_text(text):
    """Make ``text`` safe to carry in an argv element, and return it.

    Valid unicode is returned untouched. NUL characters are removed -- one in
    argv would truncate the argument at the child process -- and lone
    surrogates, which UTF-8 encoding rejects so the child would fail to
    start, are replaced with U+FFFD. This is the same scrub the CLI adapters
    each did to their own argv, moved here so it happens once and every
    adapter receives the prompt exactly as built.
    """
    if "\x00" in text:
        text = text.replace("\x00", "")
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        text = _SURROGATE_RE.sub("\ufffd", text)
    return text


def _text(value):
    """Return ``value`` as stripped argv-safe text, since fields may be non-strings.

    Unusable values become ``""`` (missing) instead of raising: callables,
    which are methods or functions rather than text, and values whose
    conversion fails -- ``str()`` raising or returning a non-string, a huge
    int over the int-to-string digit limit, or a broken ``decode``/``strip``
    on a bytes or str subclass. One bad field must not crash the whole
    prompt; ``BaseException`` subclasses such as ``KeyboardInterrupt`` are
    not caught and still propagate. Text that survives is scrubbed by
    :func:`_clean_text` before stripping, so a row field left holding only a
    NUL byte reads as missing instead of joining a blank part.
    """
    if value is None:
        return ""
    try:
        if callable(value):
            return ""
        if isinstance(value, (bytes, bytearray)):
            return _clean_text(value.decode("utf-8", "replace")).strip()
        if isinstance(value, str):
            return _clean_text(value).strip()
        return _clean_text(str(value)).strip()
    except Exception:
        return ""


def _field(row, name):
    """Read field ``name`` from a mapping row or an attribute row without mutating it.

    A field whose access raises -- a property, ``__getattr__``, or a mapping
    ``get`` backed by failing I/O, say -- reads as missing, so the caller
    can fall back to another field instead of crashing. String and bytes
    rows have no fields (``getattr("x", "title")`` would find the
    ``str.title`` method), and callable attribute values are methods, not
    fields, so both read as missing too.
    """
    if row is None or isinstance(row, (str, bytes, bytearray)):
        return None
    if isinstance(row, Mapping):
        try:
            return row.get(name)
        except TypeError:
            try:
                return row.get(name, None)
            except Exception:
                return None
        except Exception:
            return None

    try:
        value = getattr(row, name, None)
    except Exception:
        value = None
    if value is not None and not callable(value):
        return value

    try:
        getter = getattr(row, "get", None)
    except Exception:
        return None
    if not callable(getter):
        return None
    try:
        found = getter(name, None)
    except TypeError:
        # A one-argument ``get(key)``: retry with one argument instead of
        # discarding the data it holds.
        try:
            found = getter(name)
        except Exception:
            return None
    except Exception:
        return None
    if found is not None and not callable(found):
        return found
    return None


def build_prompt(row, brief=None):
    """Build the prompt string for one board ``row`` plus an optional ``brief``.

    ``row`` may be a mapping or an attribute object carrying any of ``id``,
    ``title`` and ``body``. When there is no usable ``body`` text, the first
    non-empty ``prompt``, ``message`` or ``text`` field is used as the body.
    The prompt is the row id (when present), then the title, then the body,
    then ``brief`` verbatim (when given), and finally one instruction line
    telling the agent to print exactly one final RESULT line. Raises
    ``ValueError`` when the row yields no id, title, body or prompt-alias
    text. The input row is never mutated. Field values that cannot be read
    or converted to text count as missing, and an unusable ``brief`` is
    skipped, so bad input raises ``ValueError`` (or builds from the usable
    fields) instead of propagating whatever the bad value raised. Each part is
    scrubbed by :func:`_clean_text` once -- NUL bytes removed, lone surrogates
    replaced -- so the prompt is safe to hand to an adapter as one argv.
    """
    row_id = _text(_field(row, "id"))
    title = _text(_field(row, "title"))
    body = _text(_field(row, "body"))
    if not body:
        for alias in _BODY_ALIASES:
            body = _text(_field(row, alias))
            if body:
                break

    # A lead owns every system in the fleet, so a row that frames it as the
    # worker of a single lane is a scope error and is refused here rather than
    # being turned into a prompt.
    combined = " ".join(part for part in (row_id, title, body) if part)
    if combined and _SCOPE_RE.search(combined):
        raise ValueError(
            "row frames the lead as the worker of one lane: scope"
        )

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
        # Keep a str/bytes brief verbatim (but argv-safe), other values via
        # _text, which scrubs too. A brief whose decode/strip/str raises is
        # skipped, not fatal: the row on its own already yields a usable
        # prompt.
        try:
            if isinstance(brief, str):
                brief_text = _clean_text(brief)
            elif isinstance(brief, (bytes, bytearray)):
                brief_text = _clean_text(brief.decode("utf-8", "replace"))
            else:
                brief_text = _text(brief)
            if brief_text.strip():
                parts.append(brief_text)
        except Exception:
            pass

    parts.append(_FINAL_LINE)
    return "\n\n".join(parts)
