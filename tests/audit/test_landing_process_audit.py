"""Audit tests for ``superleader.landing_process`` (SL-GOAL round 2, git5).

STUDY (written before the first edit, per FIRST-GO):
- ASKS: audit the one named module ``superleader/landing_process.py``
  end to end; prove each defect with a test that fails on the
  unmodified module, then fix the module minimally. Files: this new
  audit file plus bug fixes in ``superleader/landing_process.py`` only.
- BEST: keep the module's own house style - one bad row must not stop
  the pass, unreadable input degrades to a structured error/hold row,
  never raises out of ``process_queue``/``process_row`` (see the pins
  in ``tests/test_landing_process_edge.py``). Each fix mirrors that
  fail-closed style instead of inventing new error shapes.
- DATA: baseline before edits ``python3 -m pytest -q`` ->
  3650 passed, 6 skipped, 100 xfailed. Module path confirmed:
  ``superleader/landing_process.py`` (1045 lines). git16 sweep row
  (t_26121010243237303d): no local board evidence in this clone;
  none of the lines these tests prove wrong carry a leak pattern
  (no home path / user name / email string), so no sweep overlap.
- PLAN: probe bad-input classes -> write these tests -> watch the
  defect tests go red on the unmodified module -> minimal fixes in
  the module (each naming its test) -> this file and the whole
  suite green.
- DONE-10/10: baseline recorded; red tests named below; each fix
  names its test; sweep overlaps named (none); full suite green
  after; probed classes listed (including honest negatives).

Defect classes probed and pinned RED-then-fixed (see each docstring):
an empty-string/bytes worktree silently becoming the process cwd
(``test_empty_worktree_is_an_error_not_the_cwd``), an empty dict test
result defaulting to passed (``test_empty_dict_test_result_is_not_
passed``), a cyclic record escaping ``process_queue`` as
RecursionError (``test_cyclic_record_does_not_escape_process_queue``),
a queue object whose ``list()`` returns a generator being read as an
empty queue (``test_generator_queue_records_are_processed``), a
``records=`` generator being dropped
(``test_generator_records_argument_is_processed``), a merge result
of None or the bare string "conflict" being ignored so tests ran on
an unmerged tree (``test_none_merge_result_is_an_error_row``,
``test_string_conflict_merge_result_is_a_conflict``), and a
dash-prefixed branch reaching git argv in the fallback merge
(``test_dash_prefixed_branch_never_reaches_git``).

Honest negatives (probed, no defect found - pinned below): a
whitespace-only worktree is already an error row; ``RowResult``
deliberately forces ``outcome`` to mirror ``status``; a result with
an unknown status lands in no outcome bucket but still counts in
``total``; an error row stays queued with its original status (the
module docstring only promises a status sync for conflict/hold
rows); and the documented module-level ``__getattr__`` alias
fallback (any plausible pass name resolves to ``process_queue``)
is left as designed - narrowing it could break unseen callers.

RESULTS: baseline 3650 passed, 6 skipped, 100 xfailed; this file
on the unmodified module 10 failed / 5 passed (the 5 negatives);
after the fixes 15 passed here and the full suite 3665 passed,
6 skipped, 100 xfailed. Fixes, each naming its test above:
``_to_path`` rejects an empty decoded path
(``test_empty_worktree_is_an_error_not_the_cwd``); ``_plain`` grew a
cycle guard with a recursion-stack set
(``test_cyclic_record_does_not_escape_process_queue``,
``test_plain_handles_shared_and_cyclic_containers``); a dict test
result now defaults passed to False
(``test_empty_dict_test_result_is_not_passed``); ``_as_record_list``
materialises any non-string iterable of records
(``test_generator_queue_records_are_processed``,
``test_generator_records_argument_is_processed``); a None merge
result is an error row and a bare-string merge result supplies the
status (``test_none_merge_result_is_an_error_row``,
``test_string_conflict_merge_result_is_a_conflict``); and the
fallback merge refuses a dash-prefixed target before any git call
(``test_dash_prefixed_branch_never_reaches_git``). No line changed
for a leak pattern; sweep overlap: none.
"""

import json
import subprocess
from types import SimpleNamespace

import pytest

pytest.importorskip("superleader.landing_queue")
pytest.importorskip("superleader.landing_merge")
pytest.importorskip("superleader.landing_runner")
pytest.importorskip("superleader.landing_decide")

from superleader import landing_process as lp


def _stub_pipeline(monkeypatch, decide_status="hold"):
    """Replace merge/runner/decide with inert fakes; return the call log."""
    calls = {"merge": 0, "run": 0}

    def fake_merge(*a, **k):
        calls["merge"] += 1
        return SimpleNamespace(status="up-to-date", conflicts=[])

    def fake_run(*a, **k):
        calls["run"] += 1
        return {"passed": True, "failing_test": None}

    monkeypatch.setattr(lp.landing_merge, "merge", fake_merge)
    monkeypatch.setattr(lp.landing_runner, "run_tests", fake_run)
    monkeypatch.setattr(
        lp.landing_decide, "decide",
        lambda notes, **k: {"status": decide_status, "reason": "gate"},
    )
    return calls


@pytest.mark.parametrize("worktree", ["", b""])
def test_empty_worktree_is_an_error_not_the_cwd(tmp_path, monkeypatch, worktree):
    """Bug found: worktree="" became Path(".") (the process cwd), so
    merge and tests silently ran in whatever directory the pass was
    launched from instead of reporting the missing worktree."""
    calls = _stub_pipeline(monkeypatch)
    result = lp.process_row(
        {"row": "r1", "branch": "row/r1", "worktree": worktree}, repo=tmp_path
    )
    assert result["status"] == "error"
    assert "worktree" in result["reason"].lower()
    assert calls["merge"] == 0
    assert calls["run"] == 0


def test_empty_dict_test_result_is_not_passed(tmp_path, monkeypatch):
    """Bug found: a dict test result with no passed/ok key defaulted
    to True (an object result without ``passed`` counts False), so a
    broken runner returning {} green-lit landing on the decide alone."""
    _stub_pipeline(monkeypatch, decide_status="land")
    monkeypatch.setattr(lp.landing_runner, "run_tests", lambda *a, **k: {})
    applied = []

    def fake_apply(*a, **k):
        applied.append(a)
        return True, [], "landed"

    monkeypatch.setattr(lp, "_apply_to_main", fake_apply)
    result = lp.process_row(
        {"row": "r1", "branch": "row/r1", "worktree": str(tmp_path)},
        repo=tmp_path,
    )
    assert result["status"] == "send_back"
    assert result["passed"] is False
    assert applied == []


def test_cyclic_record_does_not_escape_process_queue(monkeypatch):
    """Bug found: a self-referential record made _plain recurse to
    RecursionError, and the plain-conversion ran before the try in
    _save_remaining, so the one bad row crashed the whole pass."""
    record = {"row": "r1", "worktree": "/nonexistent"}
    record["notes"] = [record]  # cycle through the notes list
    records = [record]
    monkeypatch.setattr(
        lp, "process_row",
        lambda *a, **k: lp.RowResult(row="r1", status="hold", reason="held"),
    )
    result = lp.process_queue(records=records)
    assert result.counts["hold"] == 1
    assert result.counts["total"] == 1
    # The caller's list was updated in place, without raising.
    assert records[0]["status"] == "hold"


def test_plain_handles_shared_and_cyclic_containers():
    """Bug found: _plain had no cycle guard; shared (non-cyclic)
    sub-containers must still expand at every occurrence."""
    shared = {"x": 1}
    cyclic = [1]
    cyclic.append(cyclic)
    assert lp._plain([shared, shared]) == [{"x": 1}, {"x": 1}]
    plain = lp._plain(cyclic)
    assert plain[0] == 1
    assert plain[1] is None


def test_generator_queue_records_are_processed(monkeypatch):
    """Bug found: a queue object's list() returning a generator of
    records was read as an empty queue (only list/tuple accepted),
    silently dropping every row in the pass."""
    saved = {}

    class GenQueue:
        path = None
        _items = []

        def list(self):
            return iter([{"row": "r1", "worktree": "/nonexistent"}])

        def dequeue(self):
            return None

        def _save(self):
            saved["items"] = list(self._items)

    monkeypatch.setattr(
        lp, "process_row",
        lambda *a, **k: lp.RowResult(row="r1", status="hold", reason="held"),
    )
    result = lp.process_queue(GenQueue())
    assert result.counts["total"] == 1
    assert result.counts["hold"] == 1
    assert saved["items"][0]["row"] == "r1"


def test_generator_records_argument_is_processed(monkeypatch):
    """Bug found: records=<generator> was treated like records=42
    (wrong type -> empty), dropping rows the caller handed in."""
    monkeypatch.setattr(
        lp, "process_row",
        lambda *a, **k: lp.RowResult(row="r1", status="hold", reason="held"),
    )
    result = lp.process_queue(records=iter([{"row": "r1", "worktree": "/x"}]))
    assert result.counts["total"] == 1
    assert result.counts["hold"] == 1


def test_none_merge_result_is_an_error_row(tmp_path, monkeypatch):
    """Bug found: landing_merge.merge returning None produced an
    empty status, so the pass ran tests on a tree whose main had
    never been merged in and could land on that stale content."""
    calls = _stub_pipeline(monkeypatch, decide_status="land")
    monkeypatch.setattr(lp.landing_merge, "merge", lambda *a, **k: None)
    result = lp.process_row(
        {"row": "r1", "branch": "row/r1", "worktree": str(tmp_path)},
        repo=tmp_path,
    )
    assert result["status"] == "error"
    assert "merge" in result["reason"].lower()
    assert calls["run"] == 0


def test_string_conflict_merge_result_is_a_conflict(tmp_path, monkeypatch):
    """Bug found: a bare "conflict" string merge result had no
    .status attribute, read as "", and the conflict was ignored."""
    calls = _stub_pipeline(monkeypatch, decide_status="land")
    monkeypatch.setattr(lp.landing_merge, "merge", lambda *a, **k: "conflict")
    result = lp.process_row(
        {"row": "r1", "branch": "row/r1", "worktree": str(tmp_path)},
        repo=tmp_path,
    )
    assert result["status"] == "conflict"
    assert calls["run"] == 0


def test_dash_prefixed_branch_never_reaches_git(tmp_path, monkeypatch):
    """Bug found: the fallback merge passed the queue record's branch
    straight into ``git merge --no-edit <branch>``, so a branch
    starting with "-" was parsed by git as an option, not a ref."""
    monkeypatch.setattr(lp, "_ensure_main_checkout", lambda *a, **k: (True, ""))
    git_calls = []

    def fake_git(cwd, *args):
        git_calls.append(args)
        return subprocess.CompletedProcess(["git"], 1, "", "nope")

    monkeypatch.setattr(lp, "_run_git", fake_git)
    landed, conflicts, reason = lp._apply_fallback(
        tmp_path, tmp_path, "--upload-pack=touch", "", "main"
    )
    assert landed is False
    assert conflicts == []
    assert "invalid" in reason.lower()
    assert all("merge" not in args for args in git_calls)


# --- Honest negatives: probed, current behavior pinned as designed ---


def test_whitespace_worktree_is_already_an_error(tmp_path):
    """Negative pin: a whitespace-only worktree names a directory
    that does not exist and is already an error row."""
    result = lp.process_row(
        {"row": "r1", "branch": "row/r1", "worktree": "   "}, repo=tmp_path
    )
    assert result["status"] == "error"


def test_rowresult_outcome_always_mirrors_status():
    """Negative pin: RowResult forces outcome=status by design, so
    the dict and attribute views can never disagree."""
    row = lp.RowResult(row="r1", status="hold", outcome="landed")
    assert row["outcome"] == "hold"
    assert row.outcome == "hold"


def test_unknown_status_counts_only_in_total():
    """Negative pin: a row with an unrecognised status is in total
    but in no outcome bucket (and in no *_rows list)."""
    result = lp.ProcessResult([{"row": "r1", "status": "banana"}])
    assert result.counts["total"] == 1
    assert sum(result.counts[name] for name in lp._OUTCOMES) == 0
    assert result.landed_rows == []


def test_error_row_keeps_original_status_in_queue_file(tmp_path):
    """Negative pin (current design): only conflict/hold rows get
    their status synced into the queue file (module docstring);
    an error row stays queued under its original status, with the
    error named in reason."""
    qpath = tmp_path / "queue.json"
    rows = [{"row": "r1", "status": "queued", "worktree": str(tmp_path / "gone")}]
    qpath.write_text(json.dumps(rows))
    result = lp.process_queue(qpath, tmp_path)
    assert result.counts["error"] == 1
    kept = json.loads(qpath.read_text())
    assert kept[0]["status"] == "queued"
    assert "worktree" in kept[0]["reason"].lower()


def test_module_alias_fallback_resolves_plausible_pass_names():
    """Negative pin: the documented __getattr__ fallback resolves
    any plausible name for the one pass to process_queue."""
    assert lp.land_the_queue is lp.process_queue
    assert lp.run_landing_pass is lp.process_queue
