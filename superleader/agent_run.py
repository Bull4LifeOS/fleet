"""superleader.agent_run - run one agent on one claimed board row.

A lead hands one piece of work to one agent without a person in the loop:
this module claims the row, builds the shared prompt from it, runs the
named adapter through :mod:`superleader.agent_registry` with an explicit
timeout, and posts the result back on the same row. A ``done`` run posts a
READY note; a ``blocked`` or ``failed`` run posts that status instead, so a
lead reading the row never mistakes a failed run for finished work.
"""

from . import agent_prompt, agent_registry, ready_note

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
    if isinstance(result, dict):
        raw = result.get("status")
    else:
        raw = getattr(result, "status", None)
    if isinstance(raw, (bytes, bytearray)):
        raw = bytes(raw).decode("utf-8", "replace")
    try:
        text = str(raw).strip().lower()
    except Exception:  # noqa: BLE001 - a broken __str__ cannot be a success
        text = ""
    if text == "done":
        return "done"
    if text == "blocked":
        return "blocked"
    return "failed"


def _note_for(status, branch, sha):
    """Return the note text for ``status``.

    ``done`` becomes a READY note (the kit's spelling for finished work).
    When the caller supplies both ``branch`` and ``sha`` the note uses the
    shared ``READY <branch> <sha>`` format; otherwise a bare ``READY`` still
    carries the status. ``blocked`` and ``failed`` are posted verbatim so
    they are visibly not READY.
    """
    if status == "done":
        if branch is not None and sha is not None:
            return ready_note.ready(branch, sha)
        return "READY"
    return status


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
    claimed with no run behind it. The prompt comes from the shared
    :func:`agent_prompt.build_prompt` (row id, title, body and optional
    ``brief``, ending in the RESULT-line instruction), and the adapter is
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
    prompt = agent_prompt.build_prompt(row, brief)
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
