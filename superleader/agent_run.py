"""superleader.agent_run - run one agent on one claimed board row.

A lead hands one piece of work to one agent without a person in the loop:
this module claims the row, builds the shared prompt from it, runs the
named adapter through :mod:`superleader.agent_registry` with an explicit
timeout, and posts the result back on the same row. A ``done`` run posts a
READY note; a ``blocked`` or ``failed`` run posts that status instead, so a
lead reading the row never mistakes a failed run for finished work.
"""

import re
from collections.abc import Mapping

from . import agent_registry, ready_note

__all__ = ["DEFAULT_TIMEOUT", "build_prompt", "run", "run_row"]

#: Timeout (seconds) used when the caller does not name one. A run always
#: passes a timeout to the adapter so a hung agent cannot wait forever.
DEFAULT_TIMEOUT = 300

# Lone surrogates are the only characters a str holds that UTF-8 encoding
# rejects; they are replaced with U+FFFD, the usual marker for lost text.
_SURROGATE_RE = re.compile(r"[\ud800-\udfff]")

# Field names tried, in order, as the body when a row carries its work under a
# prompt-like alias instead of a ``body`` field.
_BODY_ALIASES = ("prompt", "message", "text")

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
    each did to their own argv, done once here so every adapter receives the
    prompt exactly as built.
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


def _result_status(result):
    """Return ``done``, ``blocked`` or ``failed`` for a runner result.

    Adapters return an ``AgentResult``, but a caller may inject a plain
    mapping; both shapes are read. Status text is stripped and lowercased,
    and anything unrecognised counts as ``failed``: a run the kit cannot
    classify must never be reported as a successful READY.
    """
    raw = None
    if isinstance(result, Mapping):
        try:
            raw = result.get("status")
        except TypeError:
            try:
                raw = result.get("status", None)
            except Exception:  # noqa: BLE001 - a broken get is not a success
                raw = None
        except Exception:  # noqa: BLE001 - a broken get is not a success
            raw = None
    else:
        try:
            raw = getattr(result, "status", None)
        except Exception:  # noqa: BLE001 - a broken accessor is not a success
            raw = None
    if isinstance(raw, (bytes, bytearray, memoryview)):
        try:
            raw = bytes(raw).decode("utf-8", "replace")
        except Exception:  # noqa: BLE001 - undecodable status is not a success
            raw = None
    try:
        text = str(raw).strip().lower()
    except Exception:  # noqa: BLE001 - a broken __str__ cannot be a success
        text = ""
    if text == "done":
        return "done"
    if text == "blocked":
        return "blocked"
    return "failed"


def _normalize_status(status):
    """Coerce a status value to a canonical lowercase string.

    Bytes are decoded, other values go through ``str()``, and a value whose
    conversion raises becomes ``""`` instead of propagating, so posting a note
    can never crash on a messy status.
    """
    if isinstance(status, (bytes, bytearray, memoryview)):
        try:
            status = bytes(status).decode("utf-8", "replace")
        except Exception:  # noqa: BLE001
            return ""
    if isinstance(status, str):
        return status.strip().lower()
    try:
        return str(status).strip().lower()
    except Exception:  # noqa: BLE001
        return ""


def _note_for(status, branch, sha):
    """Return the note text for ``status``.

    ``done`` becomes a READY note (the kit's spelling for finished work).
    When the caller supplies both ``branch`` and ``sha`` the note uses the
    shared ``READY <branch> <sha>`` format; otherwise a bare ``READY`` still
    carries the status. ``blocked`` and ``failed`` are posted verbatim so
    they are visibly not READY.
    """
    canonical = _normalize_status(status)
    if canonical == "done":
        if branch is not None and sha is not None:
            return ready_note.ready(branch, sha)
        return "READY"
    if canonical in ("blocked", "failed"):
        return canonical
    return "failed"


def run_row(
    board,
    row_id,
    agent,
    timeout=DEFAULT_TIMEOUT,
    executable=None,
    cwd=None,
    env=None,
    extra_args=(),
    brief=None,
    branch=None,
    sha=None,
):
    """Claim ``row_id``, run ``agent`` on it, post its status, and return the result.

    The agent name is validated through :func:`agent_registry.get_adapter`
    before the row is claimed, so a typo in a config name cannot leave a row
    claimed with no run behind it. The prompt is built here by
    :func:`build_prompt` (row id, title, body and optional ``brief``, ending in
    the RESULT-line instruction), and the adapter is
    selected and run through :func:`agent_registry.run` with ``timeout``
    passed explicitly.

    A ``done`` result posts a READY note; ``blocked`` and ``failed`` post
    that status. If the runner itself raises, a ``failed`` note is posted
    before the error is re-raised, so the row still records that the run did
    not finish. ``timeout=None`` falls back to :data:`DEFAULT_TIMEOUT`:
    every run reaches the adapter with an explicit timeout, so a caller
    cannot accidentally start an unbounded run.
    """
    agent_registry.get_adapter(agent)
    if timeout is None:
        timeout = DEFAULT_TIMEOUT
    board.claim(row_id)
    row = board.row(row_id)
    prompt = build_prompt(row, brief)
    try:
        result = agent_registry.run(
            agent,
            prompt,
            executable=executable,
            timeout=timeout,
            cwd=cwd,
            env=env,
            extra_args=extra_args,
        )
    except Exception:
        board.note(row_id, _note_for("failed", branch, sha))
        raise
    status = _result_status(result)
    board.note(row_id, _note_for(status, branch, sha))
    return result


#: Short alias for callers that read ``run`` as "run one agent on one row".
run = run_row
