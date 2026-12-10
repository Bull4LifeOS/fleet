"""Tests for ``examples.howto_run_row``.

One row is walked through the kit's run-row loop against a fake agent so a
reader can see the claim, the prompt, the done status and the READY note on
the same row. The example must run end to end with no network and no installed
agent: it builds a real SQLite board, writes a real temporary executable
(the fake agent) and runs the row through ``superleader.agent_run.run_row``.

These tests run the example as a subprocess (the same way a new user would),
assert it exits cleanly with no traceback, and assert its output shows a
claimed row, a ``done`` status and a ``READY`` note on that row. They also
exercise the example's helpers directly so a regression in the fake-agent or
status parsing shows up even without the full subprocess walk.
"""

import subprocess
import sys

import pytest

import examples.howto_run_row as howto


def _run_example():
    """Run ``examples.howto_run_row`` as a subprocess and return the result."""
    return subprocess.run(
        [sys.executable, "-m", "examples.howto_run_row"],
        capture_output=True,
        text=True,
        timeout=60,
    )


def test_example_exits_cleanly():
    r = _run_example()
    assert r.returncode == 0, r.stderr


def test_example_has_no_traceback():
    r = _run_example()
    combined = r.stdout + r.stderr
    assert "Traceback" not in combined


def test_example_shows_a_claimed_row():
    r = _run_example()
    assert "claimed" in r.stdout.lower()


def test_example_shows_a_done_status():
    r = _run_example()
    assert "done" in r.stdout.lower()


def test_example_shows_a_ready_note():
    r = _run_example()
    assert "READY" in r.stdout


def test_example_links_the_ready_note_to_the_claimed_row():
    r = _run_example()
    out = r.stdout
    # The same row id must appear next to both the claim and the READY note.
    assert "row run-row-1" in out
    assert out.index("row run-row-1") < out.index("READY")


def test_write_fake_agent_makes_an_executable_script(tmp_path):
    agent_path = tmp_path / "fake_agent.py"
    howto.write_fake_agent(agent_path)
    assert agent_path.is_file()
    # The script must be executable by the current user.
    assert os.access(agent_path, os.X_OK)


def test_fake_agent_reports_done_via_result_line(tmp_path):
    agent_path = tmp_path / "fake_agent.py"
    howto.write_fake_agent(agent_path)
    r = subprocess.run(
        [sys.executable, str(agent_path), "do the work"],
        capture_output=True,
        text=True,
        timeout=30,
    )
    assert r.returncode == 0
    assert "RESULT: done" in r.stdout


def test_status_from_text_reads_result_line():
    assert howto.status_from_text("working\nRESULT: done\nbye") == "done"
    assert howto.status_from_text("RESULT: blocked") == "blocked"
    assert howto.status_from_text("RESULT: failed") == "failed"


def test_status_from_text_defaults_to_failed_when_unknown():
    assert howto.status_from_text("no result line here") == "failed"
    assert howto.status_from_text("RESULT: maybe") == "failed"


def test_run_example_returns_the_claimed_row_and_ready_note(tmp_path):
    result = howto.run_example(tmp_path)
    row = result["row"]
    assert row["status"] == "claimed"
    notes = [n["note"] for n in row["notes"]]
    assert any(note.startswith("READY") for note in notes)
    # The printed status and the note are consistent.
    assert result["status"] == "done"


import os  # noqa: E402 - kept with the access checks above for readability
