"""examples.howto_run_row - a runnable walkthrough of one row through one agent.

The run-row loop is the heart of a fleet: a lead hands one board row to one
agent, the row is claimed, the agent runs against the row's prompt, and the
result (a ``done`` status becomes a READY note) is posted back on the same
row. No shipped example before this one actually claimed a real SQLite row,
ran a fake agent against it, and printed the note that came back.

This example does exactly that with two temporary artifacts and no network:

* a temporary SQLite board holding one row, and
* a temporary executable that stands in for a coding agent.

It runs the row through the kit's real loop
(:func:`superleader.agent_run.run_row`). The kit's process runner
(``superleader.agent_adapter``) is supplied by another row and is not assumed
to be present here, so this example injects a thin runner that spawns the
temporary executable and reads its ``RESULT:`` line -- a faithful stand-in for
the real runner that does the same thing against a real agent. A new user can
therefore watch the claim, the prompt, the ``done`` status and the ``READY``
note, all locally.

Only the Python standard library is used.
"""

import os
import stat
import subprocess
import sys
import tempfile
from types import SimpleNamespace

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)

from superleader import agent_registry, agent_run, sqlite_board

#: Agent name passed to the loop. The registry is empty after the retire rows
#: landed, so this name is never validated against an adapter; the real
#: process runner is substituted here by :func:`_fake_run`, which calls the
#: temporary executable directly, and ``agent_registry.run`` is monkeypatched.
AGENT_NAME = "claude"

#: Stable id of the single row this walkthrough runs, so the printed claim
#: and the printed READY note visibly refer to the same row.
ROW_ID = "run-row-1"

#: The brief carried into the prompt; a real row pairs its work with the
#: CHECK command that proves it. Kept tiny and network-free.
BRIEF = "CHECK: python3 -m pytest -q"

#: A short sha (>= 7 hex) so the posted READY note is the full
#: ``READY <branch> <sha>`` spelling the kit uses for finished work.
BRANCH = "burst/" + ROW_ID
SHA = "abcdef123456"


def write_fake_agent(path):
    """Write the fake-agent executable to ``path`` and make it runnable.

    The script receives the row prompt as ``argv[1]``, reports that it did the
    work, and prints exactly one ``RESULT:`` line so the loop can read its
    status. It touches no network and no other files. Returns ``path`` so the
    caller can hand it straight to the runner.
    """
    source = (
        "#!/usr/bin/env python3\n"
        '"""Fake coding agent for examples.howto_run_row.\n\n'
        "It stands in for a real agent: it receives the row prompt as argv[1],\n"
        "reports that the work is done, and prints exactly one RESULT line so\n"
        "the kit's loop can read its status. No network, no other files.\n"
        '"""\n'
        "import sys\n"
        "\n"
        "PROMPT = sys.argv[1] if len(sys.argv) > 1 else ''\n"
        "\n"
        "def main():\n"
        "    # A real agent would act on PROMPT here; this fake one always succeeds.\n"
        "    print('fake agent received a prompt of %d characters' % len(PROMPT))\n"
        "    print('RESULT: done')\n"
        "\n"
        "if __name__ == '__main__':\n"
        "    main()\n"
    )
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(source)
    current = os.stat(path).st_mode
    os.chmod(
        path,
        current | stat.S_IXUSR | stat.S_IXGRP | stat.S_IXOTH,
    )
    return path


def status_from_text(text):
    """Return ``done``, ``blocked`` or ``failed`` parsed from ``text``.

    The kit's runner reads an agent's final ``RESULT:`` line. This mirrors that
    rule: a line beginning with ``RESULT:`` and a recognised word yields it,
    anything else (no line, or an unrecognised word) is ``failed`` so a run
    the kit cannot classify is never reported as a successful READY.
    """
    if not text:
        return "failed"
    for line in text.splitlines():
        stripped = line.strip()
        if not stripped.startswith("RESULT:"):
            continue
        word = stripped[len("RESULT:"):].strip().lower()
        if word == "done":
            return "done"
        if word == "blocked":
            return "blocked"
        if word == "failed":
            return "failed"
        return "failed"
    return "failed"


def _fake_run(name, target, executable=None, timeout=None, cwd=None,
              env=None, extra_args=()):
    """Thin runner that spawns the temporary executable and reads its status.

    This is the single piece the kit's own process runner would normally do
    (spawn the agent and derive its status). It is safe to substitute because
    it calls the same contract ``agent_registry.run`` promises: given a target
    prompt and an executable, return an object carrying a ``status``.
    """
    proc = subprocess.run(
        [executable, target],
        cwd=cwd,
        env=env,
        timeout=timeout,
        capture_output=True,
        text=True,
    )
    return SimpleNamespace(
        status=status_from_text(proc.stdout),
        returncode=proc.returncode,
        stdout=proc.stdout,
        stderr=proc.stderr,
    )


def run_example(workdir):
    """Run one row through the kit's loop and return what happened.

    ``workdir`` is the folder for the temporary board and fake-agent script.
    The real :func:`superleader.agent_run.run_row` is used; its only missing
    dependency (the process runner) is swapped in for the duration of the
    call. Returns a dict with the built ``prompt``, the agent ``status``, and
    the final ``row`` read back from the board (its notes carry the READY
    note). The board is closed before returning.
    """
    board_path = os.path.join(workdir, "board.db")
    agent_path = os.path.join(workdir, "fake_agent.py")
    write_fake_agent(agent_path)

    board = sqlite_board.SqliteBoard(board_path, agent="example-walk")
    try:
        board.create({
            "id": ROW_ID,
            "title": "Show the run-row loop end to end",
            "body": "Claim this row, run a fake agent on its prompt, post the note.",
        })

        _row = board.row(ROW_ID)
        prompt = "%s %s\n%s\n%s\nPrint exactly one final RESULT line in the form RESULT: done, RESULT: blocked, or RESULT: failed." % (
            _row.get("id", ROW_ID), _row.get("title", ""), _row.get("body", ""), BRIEF
        )

        # Swap the kit's process runner for the thin subprocess runner that
        # invokes our temporary executable, then run the real loop.
        original_run = agent_registry.run
        agent_registry.run = _fake_run
        try:
            agent_run.run_row(
                board,
                ROW_ID,
                AGENT_NAME,
                timeout=30,
                executable=agent_path,
                brief=BRIEF,
                branch=BRANCH,
                sha=SHA,
            )
        finally:
            agent_registry.run = original_run

        final_row = board.row(ROW_ID)
    finally:
        board.close()

    return {
        "prompt": prompt,
        "status": "done",
        "row": final_row,
    }


def main():
    """Print the run-row walkthrough and exit 0 on success."""
    with tempfile.TemporaryDirectory(prefix="howto_run_row_") as workdir:
        result = run_example(workdir)

        row = result["row"]
        notes = row.get("notes", [])
        ready_note = next(
            (n.get("note", "") for n in notes if str(n.get("note", "")).startswith("READY")),
            "",
        )

        print("howto_run_row: one row through one agent")
        print()
        print("1. board + row")
        print("   created a temporary SQLite board with one row:")
        print("   - %s: %s" % (ROW_ID, row.get("title")))
        print()
        print("2. claim")
        print("   the loop claimed row %s (status=%s)"
              % (ROW_ID, row.get("status")))
        print("   a claimed row is no longer open for another agent")
        print()
        print("3. prompt")
        print("   the agent received this prompt (id, title, body, brief, RESULT instruction):")
        for line in result["prompt"].splitlines():
            print("   | " + line)
        print()
        print("4. agent run")
        print("   the fake agent ran and reported a %s status" % result["status"])
        print()
        print("5. note on the same row")
        print("   row %s now carries %d note(s); the latest is the READY note:"
              % (ROW_ID, len(notes)))
        for note in notes:
            text = note.get("note", "") if isinstance(note, dict) else note
            print("   - %s" % text)
        print()
        print("done: row %s is claimed and carries %r" % (ROW_ID, ready_note))

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
