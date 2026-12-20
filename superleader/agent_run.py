"""superleader.agent_run - run one agent on one claimed board row.

A lead hands one piece of work to one agent without a person in the loop:
this module claims the row, builds the shared prompt from it, runs the
named adapter through :mod:`superleader.agent_registry` with an explicit
timeout, and posts the result back on the same row. A ``done`` run posts a
READY note; a ``blocked`` or ``failed`` run posts that status instead, so a
lead reading the row never mistakes a failed run for finished work.
"""

from collections.abc import Mapping

from . import agent_registry, ready_note
from .journal import Journal

__all__ = ["DEFAULT_TIMEOUT", "run", "run_row"]

#: Timeout (seconds) used when the caller does not name one. A run always
#: passes a timeout to the adapter so a hung agent cannot wait forever.
DEFAULT_TIMEOUT = 300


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



import re as _re

_SURROGATE_RE = _re.compile(r"[\ud800-\udfff]")


def _clean_text(text):
    """Scrub text so it is safe to carry in an argv element.

    NUL characters are removed (they would truncate argv) and lone
    surrogates are replaced with U+FFFD (UTF-8 cannot encode them).
    Retained from the retired ``agent_prompt`` module so the inline
    prompt stays safe to pass to a child process.
    """
    if "\x00" in text:
        text = text.replace("\x00", "")
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        text = _SURROGATE_RE.sub("\ufffd", text)
    return text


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
    journal=None,
):
    """Claim ``row_id``, run ``agent`` on it, post its status, and return the result.

    The prompt is built from the row (row id, title, body and optional
    ``brief``), ending in the RESULT-line instruction, and the adapter is
    selected and run through :func:`agent_registry.run` with ``timeout``
    passed explicitly.

    A ``done`` result posts a READY note; ``blocked`` and ``failed`` post
    that status. If the runner itself raises, a ``failed`` note is posted
    before the error is re-raised, so the row still records that the run did
    not finish. ``timeout=None`` falls back to :data:`DEFAULT_TIMEOUT`:
    every run reaches the adapter with an explicit timeout, so a caller
    cannot accidentally start an unbounded run.

    When ``journal`` is set to a path or :class:`superleader.journal.Journal`,
    the successful board claim is recorded with the next lease generation for
    this agent, so later state writes can refuse a superseded holder. With no
    journal (the default), no journal file is touched and behavior is unchanged.
    """
    if timeout is None:
        timeout = DEFAULT_TIMEOUT
    board.claim(row_id)
    if journal is not None:
        row_journal = journal if isinstance(journal, Journal) else Journal(journal)
        row_journal.claim(row_id, agent, branch=branch, head_sha=sha)
    row = board.row(row_id)
    # agent_prompt retired (SL-X I-agent-prompt-cluster-retire); build a
    # minimal prompt from the row so the adapter still receives text.
    if isinstance(row, Mapping):
        prompt = "%s %s\n%s" % (_clean_text(str(row.get("id", row_id))),
                                 _clean_text(str(row.get("title", ""))),
                                 _clean_text(str(row.get("body", ""))))
    else:
        prompt = _clean_text(str(row))
    if brief is not None:
        prompt = "%s\n%s" % (prompt, _clean_text(str(brief)))
    prompt = "%s\nPrint exactly one final RESULT line in the form RESULT: done, RESULT: blocked, or RESULT: failed." % prompt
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
