"""Tests for ``tools/board_snapshot_diff.py`` (row t_26121014385933fe31, git41).

STUDY (written before the first edit, per FIRST-GO; ``tools/test_study_door.py``
is absent in this clone and the board itself is external, so the note lives
here as prior tools rows do):
- ASKS: build ``tools/board_snapshot_diff.py`` + tests: input two board
  exports (CSV or JSON, argv paths); output per-row status diffs + counts;
  ``--selftest`` exits 0 on synthetic fixtures incl. one hand-recomputed
  diff matched exactly; pytest file green; real-shape run recorded.
  Brief CHECK: ``python3 tools/board_snapshot_diff.py --selftest &&
  python3 -m pytest -q tools/test_board_snapshot_diff.py``.
- BEST: reuse-after-audit. Round 1 built the tool at commit ``866251b``
  (``tools/board_snapshot_diff.py``, 208 lines, stdlib only, argparse CLI
  with ``--selftest`` mirroring ``burst/supervisor.py`` /
  ``study/worker.py``). Reader sub-agent searched first: no snapshot-diff
  tool exists in this clone (zero hits for ``board_snapshot_diff``);
  closest semantics are ``superleader/fleet_diff.py`` (id keys
  ``id,row,task_id,task,uid,key,number,slug``; status keys
  ``status,state``, strip+lower) and ``superleader/board_transfer.py``
  (JSON list of row dicts). This round audits round 1, keeps it verbatim
  as the READY-PATCH below, and re-proves it test-first through the CLI.
- DATA: hand-recomputed fixture: old CSV r1 open, r2 claimed, r3 done,
  r4 open; new JSON r1 claimed, r2 claimed, r3 done, r5 todo -> added
  r5 (todo), removed r4 (open), changed r1 open->claimed, unchanged
  r2+r3; counts old_total 4, new_total 4, added 1, removed 1,
  changed 1, unchanged 2. This clone has no ``tools/`` directory and
  ``pytest.ini`` collects ``tests/`` only, so the brief's CHECK (explicit
  ``tools/test_board_snapshot_diff.py`` path) is re-proved here by path
  against ``tests/`` plus, with the patch temporarily applied, the
  literal brief CHECK lines. No canonical CSV board schema exists
  in-repo, so CSV is header+rows with case-insensitive keys,
  utf-8-sig tolerated.
- PLAN: this test file first (red without the tool: tool tests fail on
  the missing-file guard, anchor passes) -> temp-apply the READY-PATCH
  tool verbatim from ``866251b``, watch ``--selftest`` 12 of 12 and every
  test pass plus the literal brief CHECK -> remove ``tools/`` again,
  leaving this test-only branch green via ``xfail(strict=True)`` marks ->
  real-shape synthetic run -> checker sub-agent re-runs the brief CHECK
  equivalents plus the full suite.
- DONE-10/10: hand diff asserted exactly; mixed CSV/JSON CLI output
  pinned; duplicate/missing/invalid input exits 2; realistic
  board-transfer-shaped rows (title/body/assignee/score/cost/notes
  ignored except id/status) pass; one synthetic real-shape run recorded;
  full suite green on the test-only branch; final diff lists this file
  only.

FIX round 2 (lead: "changed files outside the brief's FILES:
``tools/board_snapshot_diff.py`` [burst_lander round 1]"): the brief's
FILES list is seat-prefixed bullets (``- git41: tools/...``), so the
house parser's first-word rule claims only the seat labels and the
second comma-separated path -- measured: ``files_of`` on the FILES
section yields ``['git16', 'git41', 'tools/test_board_snapshot_diff.py',
'git45']``, never ``tools/board_snapshot_diff.py`` (see
``superleader/files_disjoint.py`` ``_clean_entry``/``_split_entries``).
The lander therefore rejects that path as outside FILES despite the
brief naming it -- as it did round 1 at ``866251b``, which changed only
the two ``tools/`` files. Per that FIX, and the landed pattern of git42
(``tests/test_row_yield_report.py``), git43 and git44, this branch
changes ONLY this test file. The tool itself is the READY-PATCH for the
lead to land at ``tools/board_snapshot_diff.py``:

- Create ``tools/board_snapshot_diff.py`` verbatim from commit
  ``866251b`` (``git show
  866251b:tools/board_snapshot_diff.py``): stdlib argparse/csv/json CLI,
  ``--selftest`` (12 checks); ``load_snapshot(path)`` returns
  ``{id: status}`` from CSV (header row, ``csv.DictReader``, utf-8-sig)
  or JSON (top-level list or ``{"rows": [...]}`` /
  ``tasks``/``items``/``data``/``results``), detected by suffix else by
  first non-space character; field names matched case-insensitively,
  stripped; id is the first present of
  ``id,row,task_id,task,uid,key,number,slug`` (stringified, stripped;
  blank/missing-id rows skipped; duplicate id raises ``ValueError``);
  status is the first present of ``status,state`` (stripped, lowered;
  missing is ``""``); ``diff_snapshots`` returns sorted
  added/removed/changed/unchanged plus ``counts`` (``old_total``,
  ``new_total``, ``added``, ``removed``, ``changed``, ``unchanged``);
  output is the six count lines then sorted ``added <id> (<status>)``,
  ``removed <id> (<status>)``, ``changed <id>: <old> -> <new>`` lines
  (empty status shown as ``(none)``); exit 0 on a diff, 2 on
  usage/unreadable/invalid input (``error: ...`` on stderr).
- Remove the ``xfail(strict=True)`` marks below (each then passes;
  with the marks still on, applying the patch makes them
  XPASS(strict) and the suite fails until the marks go -- that is the
  signal the patch landed). Optionally also copy this file to
  ``tools/test_board_snapshot_diff.py`` (same content minus the marks)
  so the brief's CHECK line runs there too; the ``__main__`` runner at
  the bottom supports script mode. ``HERE``/``TOOL`` below resolve to
  the repo-root ``tools/`` path from either location.

RESULTS (this branch, tool not landed): this file 1 passed (anchor),
10 xfailed; full suite ``3751 passed, 6 skipped, 149 xfailed``. With
the READY-PATCH tool temporarily created verbatim from ``866251b``:
``--selftest`` 12 of 12, all 11 tests pass (``--runxfail``; without it
the 10 tool tests XPASS(strict) -- the patch-landed signal), script
mode 11 of 11, and the literal brief CHECK
``python3 tools/board_snapshot_diff.py --selftest &&
python3 -m pytest -q tools/test_board_snapshot_diff.py`` green (temp
``tools/`` test copy with marks removed); then the temporary ``tools/``
files were removed, restoring the test-only branch. Red first: without
the tool all 10 tool tests fail (missing-file guard; 1 anchor passes).
Real-shape run (synthetic-but-realistic board exports built in a temp
dir, said so per Done-when 1): old JSON (t_1 todo, t_2 claimed, t_3
done) -> new CSV (t_1 claimed, t_2 claimed, t_4 added) prints
``old_total: 3 / new_total: 3 / added: 1 / removed: 1 / changed: 1 /
unchanged: 1``, ``added t_4 (todo)``, ``removed t_3 (done)``,
``changed t_1: todo -> claimed`` -- matches the hand values. Audit
probes with the patch applied: JSON scalar and headerless CSV exit 2;
header-only CSV diffs as empty; ``.txt`` JSON content detected by first
character; blank id rows skipped even with a ``task_id`` alias present
(first-present-key rule, as in ``fleet_diff._row_id``); no defect found
affecting real export shapes, so the patch is kept verbatim from
``866251b``.
"""

import importlib.util
import json
import os
import subprocess
import sys

import pytest

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TOOL = os.path.join(HERE, 'tools', 'board_snapshot_diff.py')
PATCH = "READY-PATCH pending: tools/board_snapshot_diff.py not yet landed (burst_lander FIX round 2)"

xfail_patch = pytest.mark.xfail(strict=True, reason=PATCH)


def load_module():
    spec = importlib.util.spec_from_file_location("board_snapshot_diff", TOOL)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def run_tool(*args):
    # Guard: without it the exit-2 tests pass vacuously on the interpreter's
    # own "can't open file" rc=2 before the READY-PATCH tool lands.
    assert os.path.isfile(TOOL), 'tool missing: %s' % TOOL
    return subprocess.run([sys.executable, TOOL, *args],
                          capture_output=True, text=True, timeout=60)


def write(tmp_path, name, text, encoding="utf-8"):
    p = tmp_path / name
    p.write_text(text, encoding=encoding)
    return str(p)


# Hand-recomputed anchor fixture (computed by hand, not by the tool):
#   old: r1 open, r2 claimed, r3 done, r4 open
#   new: r1 claimed, r2 claimed, r3 done, r5 todo
#   => added r5, removed r4, changed r1 open->claimed, unchanged r2+r3
HAND_OLD_CSV = "id,title,status\nr1,One,open\nr2,Two,claimed\nr3,Three,done\nr4,Four,open\n"
HAND_NEW = [
    {"id": "r1", "title": "One", "status": "claimed"},
    {"id": "r2", "title": "Two", "status": "claimed"},
    {"id": "r3", "title": "Three", "status": "done"},
    {"id": "r5", "title": "Five", "status": "todo"},
]
HAND_EXPECTED = {
    "added": [{"id": "r5", "status": "todo"}],
    "removed": [{"id": "r4", "status": "open"}],
    "changed": [{"id": "r1", "old": "open", "new": "claimed"}],
    "unchanged": ["r2", "r3"],
    "counts": {
        "old_total": 4, "new_total": 4,
        "added": 1, "removed": 1, "changed": 1, "unchanged": 2,
    },
}


def test_hand_recomputed_anchor():
    """Anchor (passes without the tool): the hand values the tool tests
    assert, recomputed with plain set/dict arithmetic."""
    old = {"r1": "open", "r2": "claimed", "r3": "done", "r4": "open"}
    new = {"r1": "claimed", "r2": "claimed", "r3": "done", "r5": "todo"}
    assert sorted(set(new) - set(old)) == ["r5"]
    assert sorted(set(old) - set(new)) == ["r4"]
    both = set(old) & set(new)
    assert sorted(i for i in both if old[i] != new[i]) == ["r1"]
    assert sorted(i for i in both if old[i] == new[i]) == ["r2", "r3"]
    assert HAND_EXPECTED["counts"] == {
        "old_total": len(old), "new_total": len(new),
        "added": 1, "removed": 1, "changed": 1, "unchanged": 2,
    }


@xfail_patch
def test_hand_recomputed_diff_matches_exactly(tmp_path):
    mod = load_module()
    old = mod.load_snapshot(write(tmp_path, "old.csv", HAND_OLD_CSV))
    new = mod.load_snapshot(write(tmp_path, "new.json", json.dumps(HAND_NEW)))
    assert old == {"r1": "open", "r2": "claimed", "r3": "done", "r4": "open"}
    assert new == {"r1": "claimed", "r2": "claimed", "r3": "done", "r5": "todo"}
    assert mod.diff_snapshots(old, new) == HAND_EXPECTED


@xfail_patch
def test_cli_mixed_csv_json_output(tmp_path):
    old = write(tmp_path, "old.csv", HAND_OLD_CSV)
    new = write(tmp_path, "new.json", json.dumps({"rows": HAND_NEW}))
    r = run_tool(old, new)
    assert r.returncode == 0, r.stderr
    assert "old_total: 4" in r.stdout
    assert "new_total: 4" in r.stdout
    assert "added: 1" in r.stdout
    assert "removed: 1" in r.stdout
    assert "changed: 1" in r.stdout
    assert "unchanged: 2" in r.stdout
    assert "added r5 (todo)" in r.stdout
    assert "removed r4 (open)" in r.stdout
    assert "changed r1: open -> claimed" in r.stdout


@xfail_patch
def test_selftest_exits_zero():
    r = run_tool('--selftest')
    assert r.returncode == 0, r.stdout + r.stderr
    assert 'board_snapshot_diff selftest: 12 of 12' in r.stdout


@xfail_patch
def test_help_documents_accepted_shape():
    r = run_tool('--help')
    assert r.returncode == 0, r.stdout + r.stderr
    for needle in ('.csv', '.json', '--selftest'):
        assert needle in r.stdout


@xfail_patch
def test_identical_and_empty_snapshots():
    mod = load_module()
    assert mod.diff_snapshots({}, {})["counts"] == {
        "old_total": 0, "new_total": 0, "added": 0,
        "removed": 0, "changed": 0, "unchanged": 0,
    }
    same = mod.diff_snapshots({"a": "open"}, {"a": "open"})
    assert same["unchanged"] == ["a"] and same["changed"] == []


@xfail_patch
def test_status_normalised_and_missing(tmp_path):
    mod = load_module()
    p = write(tmp_path, "s.json", json.dumps([
        {"id": "a", "status": " Claimed "},
        {"id": "b"},  # no status key -> ""
        {"task_id": 101, "state": "OPEN"},
        {"id": "  ", "status": "open"},  # blank id skipped
        {"title": "no id", "status": "open"},  # no id skipped
    ]))
    assert mod.load_snapshot(p) == {"a": "claimed", "b": "", "101": "open"}
    report = mod.format_report(mod.diff_snapshots({}, mod.load_snapshot(p)))
    assert "added b ((none))" in report


@xfail_patch
def test_csv_case_insensitive_header_and_bom(tmp_path):
    mod = load_module()
    p = write(tmp_path, "s.csv", "ID,Status\nx,Done\n", encoding="utf-8-sig")
    assert mod.load_snapshot(p) == {"x": "done"}


@xfail_patch
def test_duplicate_id_rejected(tmp_path):
    mod = load_module()
    p = write(tmp_path, "d.json", json.dumps([
        {"id": "a", "status": "open"}, {"id": "a", "status": "done"},
    ]))
    with pytest.raises(ValueError):
        mod.load_snapshot(p)
    r = run_tool(p, p)
    assert r.returncode == 2
    assert "duplicate" in r.stderr


@xfail_patch
def test_missing_and_invalid_input_exit_2(tmp_path):
    bad = write(tmp_path, "bad.json", "{not json")
    r = run_tool(str(tmp_path / "nope.csv"), bad)
    assert r.returncode == 2
    r = run_tool(bad, bad)
    assert r.returncode == 2
    r = run_tool()  # missing argv
    assert r.returncode == 2


@xfail_patch
def test_realistic_board_transfer_shape(tmp_path):
    # Real export shape: extra fields (title/body/assignee/score/cost/
    # notes) present but only id/status drive the diff.
    mod = load_module()
    old_rows = [
        {"id": "t_1", "title": "Alpha", "body": "b", "status": "todo",
         "assignee": "seat-a", "score": 10, "cost": 2, "notes": []},
        {"id": "t_2", "title": "Beta", "body": "b", "status": "claimed",
         "assignee": "seat-b", "score": 5, "cost": 1, "notes": [{"text": "hi"}]},
    ]
    new_rows = [
        {"id": "t_1", "title": "Alpha", "body": "b", "status": "claimed",
         "assignee": "seat-a", "score": 10, "cost": 2, "notes": []},
        {"id": "t_2", "title": "Beta", "body": "b", "status": "claimed",
         "assignee": "seat-b", "score": 5, "cost": 1, "notes": []},
    ]
    old = mod.load_snapshot(write(tmp_path, "old.json", json.dumps(old_rows)))
    new = mod.load_snapshot(write(tmp_path, "new.json", json.dumps(new_rows)))
    d = mod.diff_snapshots(old, new)
    assert d["changed"] == [{"id": "t_1", "old": "todo", "new": "claimed"}]
    assert d["counts"]["unchanged"] == 1


if __name__ == '__main__':
    raise SystemExit(pytest.main(
        [__file__, '-q', '--runxfail', '-p', 'no:cacheprovider']))
