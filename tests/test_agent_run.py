"""Tests for ``superleader.agent_run``.

One agent run is tied to one claimed board row: the row is claimed, the
agent named by a registry name is run headless with an explicit timeout,
and a note carrying the result status is posted back on the row. These
tests use a fake board and a fake registry run (no process, no network),
plus one end-to-end check against the real SQLite board.
"""

from types import SimpleNamespace

import pytest

from superleader import agent_run, agent_registry, sqlite_board


class FakeBoard:
    """A tiny board recording claims, notes and the row it serves."""

    def __init__(self, rows=None):
        self.rows = rows or {}
        self.claimed = []
        self.notes = []

    def claim(self, row_id):
        self.claimed.append(row_id)
        row = dict(self.rows[row_id])
        row["status"] = "claimed"
        return row

    def row(self, row_id):
        return dict(self.rows[row_id])

    def note(self, row_id, text):
        self.notes.append((row_id, text))
        return dict(self.rows[row_id])


def _row():
    return {"id": "r1", "title": "Fix the failing test", "body": "Run the tests first."}


def _fake_run(monkeypatch, status="done"):
    """Capture registry.run calls and return a result with ``status``."""
    calls = []

    def run(name, target, **kwargs):
        calls.append({"name": name, "target": target, "kwargs": kwargs})
        return SimpleNamespace(status=status, returncode=0, stdout="", stderr="")

    monkeypatch.setattr(agent_registry, "run", run)
    return calls


def test_done_run_claims_runs_and_posts_ready(monkeypatch):
    board = FakeBoard({"r1": _row()})
    calls = _fake_run(monkeypatch, status="done")

    result = agent_run.run_row(board, "r1", "opencode", timeout=30)

    assert result.status == "done"
    assert board.claimed == ["r1"]
    assert len(calls) == 1
    assert calls[0]["name"] == "opencode"
    assert "Fix the failing test" in calls[0]["target"]
    assert "Run the tests first." in calls[0]["target"]
    assert calls[0]["kwargs"]["timeout"] == 30
    assert board.notes == [("r1", "READY")]


def test_done_run_uses_the_default_timeout_when_none_is_named(monkeypatch):
    board = FakeBoard({"r1": _row()})
    calls = _fake_run(monkeypatch, status="done")

    agent_run.run_row(board, "r1", "opencode")

    assert calls[0]["kwargs"]["timeout"] == agent_run.DEFAULT_TIMEOUT


def test_timeout_none_falls_back_to_the_default(monkeypatch):
    board = FakeBoard({"r1": _row()})
    calls = _fake_run(monkeypatch, status="done")

    agent_run.run_row(board, "r1", "opencode", timeout=None)

    assert calls[0]["kwargs"]["timeout"] == agent_run.DEFAULT_TIMEOUT


def test_brief_is_included_in_the_prompt(monkeypatch):
    board = FakeBoard({"r1": _row()})
    calls = _fake_run(monkeypatch, status="done")

    agent_run.run_row(board, "r1", "opencode", timeout=30, brief="FILE: only this note")

    assert "FILE: only this note" in calls[0]["target"]


@pytest.mark.parametrize("status", ["blocked", "failed"])
def test_blocked_or_failed_run_posts_that_status_not_ready(monkeypatch, status):
    board = FakeBoard({"r1": _row()})
    _fake_run(monkeypatch, status=status)

    result = agent_run.run_row(board, "r1", "opencode", timeout=30)

    assert result.status == status
    assert board.notes == [("r1", status)]
    assert all("READY" not in text for _, text in board.notes)


def test_status_is_case_folded_and_unknown_means_failed(monkeypatch):
    board = FakeBoard({"r1": _row()})
    _fake_run(monkeypatch, status=" BLOCKED ")

    agent_run.run_row(board, "r1", "opencode", timeout=5)
    assert board.notes == [("r1", "blocked")]

    board = FakeBoard({"r1": _row()})
    _fake_run(monkeypatch, status="nonsense")
    agent_run.run_row(board, "r1", "opencode", timeout=5)
    assert board.notes == [("r1", "failed")]


def test_dict_result_status_is_read(monkeypatch):
    board = FakeBoard({"r1": _row()})
    monkeypatch.setattr(
        agent_registry, "run", lambda *a, **k: {"status": "done"}
    )

    agent_run.run_row(board, "r1", "opencode", timeout=5)
    assert board.notes == [("r1", "READY")]


def test_done_with_branch_and_sha_posts_a_parsable_ready_note(monkeypatch):
    board = FakeBoard({"r1": _row()})
    _fake_run(monkeypatch, status="done")

    agent_run.run_row(
        board,
        "r1",
        "opencode",
        timeout=5,
        branch="burst/r1",
        sha="abcdef1234567890",
    )

    assert board.notes == [("r1", "READY burst/r1 abcdef123456")]


def test_unknown_agent_raises_before_claiming(monkeypatch):
    board = FakeBoard({"r1": _row()})

    with pytest.raises(ValueError):
        agent_run.run_row(board, "r1", "not-an-agent", timeout=5)

    assert board.claimed == []
    assert board.notes == []


def test_runner_failure_posts_failed_and_reraises(monkeypatch):
    board = FakeBoard({"r1": _row()})

    def explode(*args, **kwargs):
        raise RuntimeError("runner broke")

    monkeypatch.setattr(agent_registry, "run", explode)

    with pytest.raises(RuntimeError, match="runner broke"):
        agent_run.run_row(board, "r1", "opencode", timeout=5)

    assert board.notes == [("r1", "failed")]


def test_sqlite_board_end_to_end(monkeypatch, tmp_path):
    board = sqlite_board.SqliteBoard(tmp_path / "board.db")
    try:
        created = board.create(_row())
        row_id = created.get("task", created)["id"]
        _fake_run(monkeypatch, status="done")

        result = agent_run.run_row(board, row_id, "opencode", timeout=30)

        assert result.status == "done"
        fetched = board.row(row_id)
        assert fetched["status"] == "claimed"
        assert fetched["notes"][-1]["note"] == "READY"
    finally:
        board.close()


def test_claim_happens_before_the_agent_runs(monkeypatch):
    board = FakeBoard({"r1": _row()})
    order = []

    def claim(row_id):
        order.append("claim")
        return dict(board.rows[row_id])

    def run(*args, **kwargs):
        order.append("run")
        return SimpleNamespace(status="done", returncode=0, stdout="", stderr="")

    board.claim = claim
    monkeypatch.setattr(agent_registry, "run", run)

    agent_run.run_row(board, "r1", "opencode", timeout=5)

    assert order == ["claim", "run"]


def test_default_timeout_is_passed_explicitly_and_is_positive(monkeypatch):
    board = FakeBoard({"r1": _row()})
    calls = _fake_run(monkeypatch, status="done")

    agent_run.run_row(board, "r1", "opencode")

    assert calls[0]["kwargs"]["timeout"] == agent_run.DEFAULT_TIMEOUT
    assert calls[0]["kwargs"]["timeout"] > 0


def test_prompt_carries_the_brief_and_the_result_instruction(monkeypatch):
    board = FakeBoard({"r1": _row()})
    calls = _fake_run(monkeypatch, status="done")

    agent_run.run_row(
        board, "r1", "opencode", timeout=5, brief="CHECK: python3 -m pytest -q"
    )

    prompt = calls[0]["target"]
    assert "CHECK: python3 -m pytest -q" in prompt
    assert "RESULT:" in prompt

