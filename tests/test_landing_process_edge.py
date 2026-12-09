"""Edge and bad-input tests for :mod:`superleader.landing_process`.

The happy path lives in ``tests/test_landing_process.py``. These tests cover
the input a lead or builder can actually produce: a missing or wrong-typed
queue argument, records that are not dicts, worktrees that are absent or not
paths, note lists/boards of unexpected shapes, and a bytes queue path. Every
case must return a structured result instead of raising.
"""

import json
from types import SimpleNamespace

import pytest

pytest.importorskip("superleader.landing_queue")
pytest.importorskip("superleader.landing_merge")
pytest.importorskip("superleader.landing_runner")
pytest.importorskip("superleader.landing_decide")

from superleader import landing_process as lp


def _stub_pipeline(monkeypatch):
    """Replace git-touching pieces with a merge that changes nothing."""
    monkeypatch.setattr(
        lp.landing_merge, "merge",
        lambda *a, **k: SimpleNamespace(status="up-to-date", conflicts=[]),
    )
    monkeypatch.setattr(
        lp.landing_runner, "run_tests",
        lambda *a, **k: {"passed": True, "failing_test": None},
    )


class _Exploding:
    """An object whose every attribute lookup raises."""

    def __getattr__(self, name):
        raise RuntimeError("bad object")


class _BadQueue:
    """A queue-like object whose list() returns the wrong type."""

    path = None

    def list(self):
        return 42

    def dequeue(self):
        return None


def test_run_handles_empty_and_none_arguments():
    """run() returns zero counts for None, empty and scalar arguments."""
    for args in ((), (None,), ([],), ({},), ("",), (0,), (False,)):
        result = lp.run(*args)
        assert result.counts["total"] == 0
        assert result.results == []


@pytest.mark.parametrize("worktree", [123, [], {}, object()])
def test_non_path_worktree_reports_error(worktree):
    """A worktree value that is not path-like becomes an error row, not a raise."""
    result = lp.process_row({"row": "r1", "branch": "row/r1", "worktree": worktree})
    assert result["status"] == "error"
    assert result["row"] == "r1"
    assert "worktree" in result["reason"].lower()


def test_missing_worktree_reports_error(tmp_path):
    """A worktree path that does not exist reports that clearly."""
    missing = tmp_path / "gone"
    result = lp.process_row(
        {"row": "r1", "branch": "row/r1", "worktree": str(missing)}, repo=tmp_path
    )
    assert result["status"] == "error"
    assert "worktree" in result["reason"].lower()
    assert result["row"] == "r1"


def test_malformed_records_each_become_error_rows():
    """None and scalar records are rows with an error outcome, in order."""
    records = [None, 42, "not a record", [], {}, {"row": "r", "worktree": 123}]
    result = lp.process_queue(records=records)
    assert result.counts["total"] == len(records)
    assert result.counts["error"] == len(records)
    assert [row["status"] for row in result.results] == ["error"] * len(records)


@pytest.mark.parametrize("records", [42, "abc", object()])
def test_wrong_typed_records_argument_is_empty(records):
    """A non-list records argument is ignored rather than raising or iterated."""
    result = lp.process_queue(records=records)
    assert result.counts["total"] == 0


def test_queue_object_returning_non_list_is_empty():
    """A queue-like object whose list() is not a list yields an empty pass."""
    result = lp.process_queue(_BadQueue())
    assert result.counts["total"] == 0


def test_exploding_record_reports_error():
    """A record object whose attributes explode is an error row."""
    result = lp.process_row(_Exploding())
    assert result["status"] == "error"
    assert "worktree" in result["reason"].lower()


def test_bad_note_shapes_are_passed_through_as_a_list(tmp_path, monkeypatch):
    """Odd note values reach the decision as a list instead of crashing."""
    _stub_pipeline(monkeypatch)
    seen = {}

    def fake_decide(notes, **kwargs):
        seen["notes"] = notes
        return {"status": "hold", "reason": "not ready"}

    monkeypatch.setattr(lp.landing_decide, "decide", fake_decide)
    weird = [None, 7, "text", {"note": {"nested": True}}, object()]
    result = lp.process_row(
        {"row": "r1", "branch": "row/r1", "worktree": str(tmp_path)},
        notes_by_row={"r1": weird},
    )
    assert result["status"] == "hold"
    assert seen["notes"] == weird


def test_exploding_board_does_not_crash(tmp_path, monkeypatch):
    """A board whose attribute lookups raise just yields no notes."""
    _stub_pipeline(monkeypatch)
    monkeypatch.setattr(
        lp.landing_decide, "decide",
        lambda notes, **kwargs: {"status": "hold", "reason": "no notes"},
    )
    result = lp.process_row(
        {"row": "r1", "branch": "row/r1", "worktree": str(tmp_path)},
        board=_Exploding(),
    )
    assert result["status"] == "hold"


def test_exploding_positional_argument_does_not_crash():
    """A positional object whose attributes raise is ignored by the parser."""
    result = lp.process_queue(_Exploding())
    assert result.counts["total"] == 0


def test_bytes_queue_path_saves_remaining_rows(tmp_path, monkeypatch):
    """A bytes queue path is still written when a row stays queued."""
    qpath = tmp_path / "queue.json"
    qpath.write_text(json.dumps([{"row": "r1", "worktree": str(tmp_path)}]))
    monkeypatch.setattr(
        lp, "process_row",
        lambda *a, **k: lp.RowResult(row="r1", status="hold", reason="held"),
    )
    result = lp.process_queue(queue_path=str(qpath).encode())
    assert result.counts["hold"] == 1
    kept = json.loads(qpath.read_text())
    assert kept[0]["row"] == "r1"
    assert kept[0]["status"] == "hold"
