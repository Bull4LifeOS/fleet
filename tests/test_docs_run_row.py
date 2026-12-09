"""Tests for docs/howto/run-row.md.

The page teaches one agent run tied to one board row:
``superleader.agent_run.run_row`` claims the row, builds the shared
prompt, runs a named adapter with an explicit timeout, and posts READY,
blocked or failed back on that same row. These tests check that the page
exists, names the loop's calls and the three statuses, names only landed
kit modules, stays inside its word budget, and carries a worked example
that runs the whole loop offline with a fake board and a fake executable.
The example is executed here with the shared process runner faked when it
has not landed yet, so the check starts no real agent and touches no
network.
"""

import re
import subprocess
import sys
from pathlib import Path
from types import SimpleNamespace

from superleader import opencode_adapter

ROOT = Path(__file__).resolve().parents[1]
DOC = ROOT / "docs" / "howto" / "run-row.md"


def _doc_text():
    return DOC.read_text(encoding="utf-8")


def _worked_example():
    """Return the first fenced block after the Worked example heading."""
    text = _doc_text()
    lines = text.splitlines()
    start = None
    for i, line in enumerate(lines):
        if re.match(r"^#{1,6}\s*Worked example\s*$", line.strip(), re.IGNORECASE):
            start = i + 1
            break
    assert start is not None, "Worked example heading missing"
    in_block = False
    block = []
    for line in lines[start:]:
        if line.strip().startswith("```"):
            if in_block:
                break
            in_block = True
            continue
        if in_block:
            block.append(line)
    assert block, "no fenced block after Worked example"
    return "\n".join(block)


def test_doc_exists():
    assert DOC.is_file()


def test_word_count_in_range():
    words = len(_doc_text().split())
    assert 250 <= words <= 700, words


def test_page_names_run_row_and_the_row_calls():
    """The page names the one call and the two board calls it makes."""
    text = _doc_text()
    assert "run_row" in text
    assert re.search(r"\bclaim\b", text), text
    assert re.search(r"\bnote\b", text), text


def test_page_names_the_three_statuses():
    """The page names the READY, blocked and failed posts of one run."""
    text = _doc_text()
    assert "READY" in text
    assert re.search(r"\bblocked\b", text, re.IGNORECASE), text
    assert re.search(r"\bfailed\b", text, re.IGNORECASE), text


def test_named_modules_exist():
    """Every ``superleader/<name>.py`` path named in the page must exist."""
    text = _doc_text()
    names = set(re.findall(r"superleader/([A-Za-z_][A-Za-z0-9_]*)\.py", text))
    assert names, "doc names no modules"
    for name in names:
        assert (ROOT / "superleader" / (name + ".py")).is_file(), name


def test_page_names_the_modules_the_loop_touches():
    """The page names the run-row module, the registry and the prompt builder."""
    text = _doc_text()
    assert "superleader/agent_run.py" in text
    assert "agent_registry" in text
    assert "agent_prompt" in text


def test_page_shows_the_timeout_and_one_row_per_run():
    """The page names the explicit timeout and one-row-per-run discipline."""
    text = _doc_text()
    assert re.search(r"\btimeout\b", text)
    assert re.search(r"one row per run", text, re.IGNORECASE)


def test_page_has_no_external_web_address():
    text = _doc_text()
    assert "http://" not in text
    assert "https://" not in text
    assert "www." not in text


def test_worked_example_uses_a_fake_board_and_a_fake_executable():
    """The offline example fakes the board and the agent executable."""
    example = _worked_example()
    assert "FakeBoard" in example
    assert "TemporaryDirectory" in example or "tempfile" in example
    assert "write_text" in example
    assert "chmod" in example
    assert "fake" in example


def test_worked_example_calls_run_row_with_an_explicit_timeout():
    """The example drives the loop through run_row with a named timeout."""
    example = _worked_example()
    assert "run_row(" in example
    assert re.search(r"timeout\s*=\s*\d+", example)


def test_worked_example_shows_the_result_line():
    """The fake executable reports done the way a real agent does."""
    example = _worked_example()
    assert "RESULT: done" in example


class _FakeSharedRunner:
    """Stand-in for the shared process runner while it has not landed.

    It runs the argv it is given -- in the page's example that is the
    fake executable -- under the given timeout, captures both streams
    separately, and takes the status from the child's ``RESULT:`` line
    with the exit code as the fallback: the contract the shared runner
    owns. No network is touched and no real agent is started.
    """

    def run_command(self, argv, timeout=None, cwd=None, env=None):
        completed = subprocess.run(
            [str(part) for part in argv],
            capture_output=True,
            text=True,
            timeout=timeout,
            cwd=cwd,
            env=env,
        )
        text = completed.stdout + completed.stderr
        found = re.findall(r"RESULT\s*:\s*(done|blocked|failed)", text, re.IGNORECASE)
        if found:
            status = found[-1].lower()
        elif completed.returncode == 0:
            status = "done"
        else:
            status = "failed"
        return SimpleNamespace(
            status=status,
            returncode=completed.returncode,
            stdout=completed.stdout,
            stderr=completed.stderr,
            timed_out=False,
        )


def _use_the_shared_runner(monkeypatch):
    """Point the adapter at the fake runner, unless the real one landed.

    When the shared runner module has landed, the example runs on it
    unchanged; until then the fake stands in, the way the kit's own
    adapter tests stand in for it.
    """
    if getattr(opencode_adapter, "_aa", None) is not None:
        return
    monkeypatch.setattr(opencode_adapter, "_aa", _FakeSharedRunner())


def test_worked_example_runs_the_whole_loop(monkeypatch, capsys):
    """Execute the page's example: claim, prompt, run, note, all offline."""
    _use_the_shared_runner(monkeypatch)
    example = _worked_example()
    exec(compile(example, "docs/howto/run-row.md", "exec"), {"__name__": "__main__"})

    printed = capsys.readouterr().out
    assert "('r1', 'READY')" in printed, printed
    assert "fake agent ran" in printed, printed
    assert "status: done" in printed, printed