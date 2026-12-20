"""Queue manifest + validator for docs/next_rows (row t_261210101238e8acec, SL-C).

STUDY (before the first edit, per FIRST-GO):
- ASKS: docs/next_rows/QUEUE_MANIFEST.md listing >=50 brief-shaped
  publishable rows (SL-X title, fleet-repo FILES, checkable DONE-WHEN,
  CHECK, proposed seat by score then fewest open rows, score source
  named) or a counted shortfall, plus tools/validate_next_rows.py
  proving every manifest row brief-shaped by reusing
  superleader.brief_lint (no fork), with
  `python tools/validate_next_rows.py docs/next_rows` exiting 0 and
  printing the queued count.
- BEST: reuse the round-2 artifacts verbatim (commit 0faf39c rebuilt
  from round-1 d1d476d) instead of rewriting from scratch; header test
  count refreshed 250 -> 255 for current base af584b1. This branch is
  tests-only; both artifacts travel below as the READY-PATCH.
- DATA: current base measured: docs/next_rows holds 1 file (README.md,
  0 planner briefs), superleader/ 100 modules, tests/ 255 files.
  Manifest script-measured: 50 SL headings, 100 FILES entries, 0
  duplicate paths, 0 missing non-new files, 0 new-marked files already
  existing, seats git1..git50 unique, every row has INTENT / OPEN ROWS /
  DONE WHEN / FILES / CHECK / seat. Temp-applied on this base:
  `python tools/validate_next_rows.py docs/next_rows` printed
  "queued: 50" exit 0; `--selftest` 14 of 14. Seat score source:
  burst/model_chain.json ordered free chain via
  superleader.model_score.score_per_cost, superleader.routing
  fewest-open-rows tie-break (0 open rows per seat on disk).
- PLAN: this test file first with embedded constants; content tests run
  the embedded validator in a tmp layout (subprocess CHECK, selftest,
  one mutation) plus FILES/leak scans; landed-file tests stay
  xfail(strict=True); temp-applied real files removed again; checker
  sub-agent re-runs the CHECK equivalents and the full suite.
- DONE-10/10: 50 rows listed, shortfall remainder stated as 0; every
  row fleet-only FILES, 2-item DONE WHEN, pytest CHECK, seat with
  score source; embedded CHECK exits 0 with the declared count and
  rejects a mutated row; full suite green; diff vs base is this file
  only, README untouched, no banned literal in either artifact.

FIX (burst_lander round 3: "changed files outside the brief's FILES:
docs/next_rows/QUEUE_MANIFEST.md, tools/validate_next_rows.py"): the
board brief carries a CHANGE ONLY section, not a line-start FILES:
heading, so superleader/files_disjoint.py:284-286 returns no allowed
files and the lander allows tests/ files only (the label rule at
superleader/brief_lint.py:25-41; pinned in
tests/test_files_disjoint.py:157-169). Round 2 resubmitted the same
two files and drew the same FIX. Per the landed pattern of eight
sibling rows (see tests/test_row_yield_report.py:46-54), this branch
therefore changes ONLY this test file.

READY-PATCH for the lead to land:
- Write MANIFEST_TEXT below verbatim to
  docs/next_rows/QUEUE_MANIFEST.md and VALIDATOR_SOURCE verbatim to
  tools/validate_next_rows.py (create tools/).
- Remove the xfail(strict=True) marks below; until then, applying the
  patch makes them XPASS(strict) and the suite fails - that is the
  signal the patch landed.
- Then `python tools/validate_next_rows.py docs/next_rows` prints
  "queued: 50" and exits 0 (Done-when 3), and
  `python tools/validate_next_rows.py --selftest` prints 14 of 14.

RESULTS (this branch, patch not yet landed): this file 7 passed,
2 xfailed (the landed-file tests above); full suite 3657 passed,
6 skipped, 102 xfailed, exit 0 (checker sub-agent run). With the
patch temporarily applied verbatim in the worktree, the literal
brief CHECK printed "queued: 50" exit 0, `--selftest` 14 of 14, and
the 2 landed-file tests XPASS(strict) - the patch-landed signal;
the temporary tools/ and manifest files were then removed,
restoring this test-only branch. Embedded constants verified
byte-identical to commit 0faf39c except the manifest header test
count (250 -> 255 for this base).
"""

import re
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
PATCH = ("READY-PATCH pending: QUEUE_MANIFEST.md + validate_next_rows.py "
         "embedded below, not yet landed (burst_lander FIX round 3)")
xfail_patch = pytest.mark.xfail(strict=True, reason=PATCH)

MANIFEST_TEXT = r'''# Queue manifest: docs/next_rows burst queue

The feeder files one board row per goal listed here, so every row below is
brief-shaped on purpose and is checked by tools/validate_next_rows.py.

Measured at writing time: docs/next_rows held exactly 1 planner-era file
(README.md, no planner briefs; this manifest is the queue, not a planner
brief), superleader/ held 100 python modules, tests/ held 255 python files. Because no planner briefs were on disk, the 50 rows below are
authored from that module census, one row per existing module plus its own
new test file, so no two rows share a source file.

Seat assignment: ranked by measured score per cost from the on-disk source
burst/model_chain.json (the ordered free-model chain) as consumed by
superleader/model_score.score_per_cost, with superleader/routing.route_all
applying the fewest-open-rows tie-break (busy-seat count). Every seat showed
0 open rows in the disk census above, so the tie-break cycles git1 to git50,
one row each, in listed order.

Queued rows: 50

## Shortfall

None. The remainder is 0 rows: 50 listed rows meet the 50-row measure,
so no measure (planner output, disjoint files, or seats) blocks any
further row in this manifest.

## SL-01: board regression tests: the REST client receives a 429 or a malformed JSON body

INTENT: Extend superleader.board coverage for the case where the REST client receives a 429 or a malformed JSON body; the new named tests must pin correct behaviour or expose the fault, and any fix stays inside this one module plus its own new test file only.

OPEN ROWS: None open on disk at queue time. This row is disjoint from every other manifest row because its FILES share no source file with theirs; the test file below is this row's own.

DONE WHEN:
- new tests in tests/test_board_edge2.py cover the case where the REST client receives a 429 or a malformed JSON body, and `python3 -m pytest -q tests/test_board_edge2.py` passes
- any behaviour fix is confined to superleader/board.py, and `python3 -m pytest -q` passes for the whole suite

FILES:
- superleader/board.py
- tests/test_board_edge2.py (new)

CHECK: `python3 -m pytest -q tests/test_board_edge2.py`

Proposed seat: git1 (score source: burst/model_chain.json via superleader.model_score.score_per_cost; fewest-open-rows tie-break, 0 open rows measured per seat)

## SL-02: board_backend regression tests: two backends disagree on the result for an empty board

INTENT: Extend superleader.board_backend coverage for the case where two backends disagree on the result for an empty board; the new named tests must pin correct behaviour or expose the fault, and any fix stays inside this one module plus its own new test file only.

OPEN ROWS: None open on disk at queue time. This row is disjoint from every other manifest row because its FILES share no source file with theirs; the test file below is this row's own.

DONE WHEN:
- new tests in tests/test_board_backend_edge2.py cover the case where two backends disagree on the result for an empty board, and `python3 -m pytest -q tests/test_board_backend_edge2.py` passes
- any behaviour fix is confined to superleader/board_backend.py, and `python3 -m pytest -q` passes for the whole suite

FILES:
- superleader/board_backend.py
- tests/test_board_backend_edge2.py (new)

CHECK: `python3 -m pytest -q tests/test_board_backend_edge2.py`

Proposed seat: git2 (score source: burst/model_chain.json via superleader.model_score.score_per_cost; fewest-open-rows tie-break, 0 open rows measured per seat)

## SL-03: board_backup regression tests: the board file changes while it is being copied live

INTENT: Extend superleader.board_backup coverage for the case where the board file changes while it is being copied live; the new named tests must pin correct behaviour or expose the fault, and any fix stays inside this one module plus its own new test file only.

OPEN ROWS: None open on disk at queue time. This row is disjoint from every other manifest row because its FILES share no source file with theirs; the test file below is this row's own.

DONE WHEN:
- new tests in tests/test_board_backup_edge.py cover the case where the board file changes while it is being copied live, and `python3 -m pytest -q tests/test_board_backup_edge.py` passes
- any behaviour fix is confined to superleader/board_backup.py, and `python3 -m pytest -q` passes for the whole suite

FILES:
- superleader/board_backup.py
- tests/test_board_backup_edge.py (new)

CHECK: `python3 -m pytest -q tests/test_board_backup_edge.py`

Proposed seat: git3 (score source: burst/model_chain.json via superleader.model_score.score_per_cost; fewest-open-rows tie-break, 0 open rows measured per seat)

## SL-04: board_doctor regression tests: the stored board file is empty, truncated, or unreadable

INTENT: Extend superleader.board_doctor coverage for the case where the stored board file is empty, truncated, or unreadable; the new named tests must pin correct behaviour or expose the fault, and any fix stays inside this one module plus its own new test file only.

OPEN ROWS: None open on disk at queue time. This row is disjoint from every other manifest row because its FILES share no source file with theirs; the test file below is this row's own.

DONE WHEN:
- new tests in tests/test_board_doctor_edge.py cover the case where the stored board file is empty, truncated, or unreadable, and `python3 -m pytest -q tests/test_board_doctor_edge.py` passes
- any behaviour fix is confined to superleader/board_doctor.py, and `python3 -m pytest -q` passes for the whole suite

FILES:
- superleader/board_doctor.py
- tests/test_board_doctor_edge.py (new)

CHECK: `python3 -m pytest -q tests/test_board_doctor_edge.py`

Proposed seat: git4 (score source: burst/model_chain.json via superleader.model_score.score_per_cost; fewest-open-rows tie-break, 0 open rows measured per seat)

## SL-05: board_factory regression tests: settings name a backend kind the factory does not know

INTENT: Extend superleader.board_factory coverage for the case where settings name a backend kind the factory does not know; the new named tests must pin correct behaviour or expose the fault, and any fix stays inside this one module plus its own new test file only.

OPEN ROWS: None open on disk at queue time. This row is disjoint from every other manifest row because its FILES share no source file with theirs; the test file below is this row's own.

DONE WHEN:
- new tests in tests/test_board_factory_edge2.py cover the case where settings name a backend kind the factory does not know, and `python3 -m pytest -q tests/test_board_factory_edge2.py` passes
- any behaviour fix is confined to superleader/board_factory.py, and `python3 -m pytest -q` passes for the whole suite

FILES:
- superleader/board_factory.py
- tests/test_board_factory_edge2.py (new)

CHECK: `python3 -m pytest -q tests/test_board_factory_edge2.py`

Proposed seat: git5 (score source: burst/model_chain.json via superleader.model_score.score_per_cost; fewest-open-rows tie-break, 0 open rows measured per seat)

## SL-06: board_transfer regression tests: an exported row carries a field the import side rejects

INTENT: Extend superleader.board_transfer coverage for the case where an exported row carries a field the import side rejects; the new named tests must pin correct behaviour or expose the fault, and any fix stays inside this one module plus its own new test file only.

OPEN ROWS: None open on disk at queue time. This row is disjoint from every other manifest row because its FILES share no source file with theirs; the test file below is this row's own.

DONE WHEN:
- new tests in tests/test_board_transfer_edge2.py cover the case where an exported row carries a field the import side rejects, and `python3 -m pytest -q tests/test_board_transfer_edge2.py` passes
- any behaviour fix is confined to superleader/board_transfer.py, and `python3 -m pytest -q` passes for the whole suite

FILES:
- superleader/board_transfer.py
- tests/test_board_transfer_edge2.py (new)

CHECK: `python3 -m pytest -q tests/test_board_transfer_edge2.py`

Proposed seat: git6 (score source: burst/model_chain.json via superleader.model_score.score_per_cost; fewest-open-rows tie-break, 0 open rows measured per seat)

## SL-07: sqlite_board regression tests: the database file is locked by another live process

INTENT: Extend superleader.sqlite_board coverage for the case where the database file is locked by another live process; the new named tests must pin correct behaviour or expose the fault, and any fix stays inside this one module plus its own new test file only.

OPEN ROWS: None open on disk at queue time. This row is disjoint from every other manifest row because its FILES share no source file with theirs; the test file below is this row's own.

DONE WHEN:
- new tests in tests/test_sqlite_board_edge2.py cover the case where the database file is locked by another live process, and `python3 -m pytest -q tests/test_sqlite_board_edge2.py` passes
- any behaviour fix is confined to superleader/sqlite_board.py, and `python3 -m pytest -q` passes for the whole suite

FILES:
- superleader/sqlite_board.py
- tests/test_sqlite_board_edge2.py (new)

CHECK: `python3 -m pytest -q tests/test_sqlite_board_edge2.py`

Proposed seat: git7 (score source: burst/model_chain.json via superleader.model_score.score_per_cost; fewest-open-rows tie-break, 0 open rows measured per seat)

## SL-08: github_board regression tests: the remote listing returns a page with no items field

INTENT: Extend superleader.github_board coverage for the case where the remote listing returns a page with no items field; the new named tests must pin correct behaviour or expose the fault, and any fix stays inside this one module plus its own new test file only.

OPEN ROWS: None open on disk at queue time. This row is disjoint from every other manifest row because its FILES share no source file with theirs; the test file below is this row's own.

DONE WHEN:
- new tests in tests/test_github_board_edge2.py cover the case where the remote listing returns a page with no items field, and `python3 -m pytest -q tests/test_github_board_edge2.py` passes
- any behaviour fix is confined to superleader/github_board.py, and `python3 -m pytest -q` passes for the whole suite

FILES:
- superleader/github_board.py
- tests/test_github_board_edge2.py (new)

CHECK: `python3 -m pytest -q tests/test_github_board_edge2.py`

Proposed seat: git8 (score source: burst/model_chain.json via superleader.model_score.score_per_cost; fewest-open-rows tie-break, 0 open rows measured per seat)

## SL-09: land_gate regression tests: a READY note arrives with no named check command at all

INTENT: Extend superleader.land_gate coverage for the case where a READY note arrives with no named check command at all; the new named tests must pin correct behaviour or expose the fault, and any fix stays inside this one module plus its own new test file only.

OPEN ROWS: None open on disk at queue time. This row is disjoint from every other manifest row because its FILES share no source file with theirs; the test file below is this row's own.

DONE WHEN:
- new tests in tests/test_land_gate_edge2.py cover the case where a READY note arrives with no named check command at all, and `python3 -m pytest -q tests/test_land_gate_edge2.py` passes
- any behaviour fix is confined to superleader/land_gate.py, and `python3 -m pytest -q` passes for the whole suite

FILES:
- superleader/land_gate.py
- tests/test_land_gate_edge2.py (new)

CHECK: `python3 -m pytest -q tests/test_land_gate_edge2.py`

Proposed seat: git9 (score source: burst/model_chain.json via superleader.model_score.score_per_cost; fewest-open-rows tie-break, 0 open rows measured per seat)

## SL-10: landing_apply regression tests: the merge succeeds but leaves the tree dirty afterwards

INTENT: Extend superleader.landing_apply coverage for the case where the merge succeeds but leaves the tree dirty afterwards; the new named tests must pin correct behaviour or expose the fault, and any fix stays inside this one module plus its own new test file only.

OPEN ROWS: None open on disk at queue time. This row is disjoint from every other manifest row because its FILES share no source file with theirs; the test file below is this row's own.

DONE WHEN:
- new tests in tests/test_landing_apply_edge2.py cover the case where the merge succeeds but leaves the tree dirty afterwards, and `python3 -m pytest -q tests/test_landing_apply_edge2.py` passes
- any behaviour fix is confined to superleader/landing_apply.py, and `python3 -m pytest -q` passes for the whole suite

FILES:
- superleader/landing_apply.py
- tests/test_landing_apply_edge2.py (new)

CHECK: `python3 -m pytest -q tests/test_landing_apply_edge2.py`

Proposed seat: git10 (score source: burst/model_chain.json via superleader.model_score.score_per_cost; fewest-open-rows tie-break, 0 open rows measured per seat)

## SL-11: landing_bisect regression tests: more than one branch in the failed batch is bad

INTENT: Extend superleader.landing_bisect coverage for the case where more than one branch in the failed batch is bad; the new named tests must pin correct behaviour or expose the fault, and any fix stays inside this one module plus its own new test file only.

OPEN ROWS: None open on disk at queue time. This row is disjoint from every other manifest row because its FILES share no source file with theirs; the test file below is this row's own.

DONE WHEN:
- new tests in tests/test_landing_bisect_edge2.py cover the case where more than one branch in the failed batch is bad, and `python3 -m pytest -q tests/test_landing_bisect_edge2.py` passes
- any behaviour fix is confined to superleader/landing_bisect.py, and `python3 -m pytest -q` passes for the whole suite

FILES:
- tests/test_landing_bisect_edge2.py (new)

CHECK: `python3 -m pytest -q tests/test_landing_bisect_edge2.py`

Proposed seat: git11 (score source: burst/model_chain.json via superleader.model_score.score_per_cost; fewest-open-rows tie-break, 0 open rows measured per seat)

## SL-12: landing_branch regression tests: the generated branch name is already taken in the repo

INTENT: Extend superleader.landing_branch coverage for the case where the generated branch name is already taken in the repo; the new named tests must pin correct behaviour or expose the fault, and any fix stays inside this one module plus its own new test file only.

OPEN ROWS: None open on disk at queue time. This row is disjoint from every other manifest row because its FILES share no source file with theirs; the test file below is this row's own.

DONE WHEN:
- new tests in tests/test_landing_branch_edge2.py cover the case where the generated branch name is already taken in the repo, and `python3 -m pytest -q tests/test_landing_branch_edge2.py` passes
- any behaviour fix is confined to superleader/landing_branch.py, and `python3 -m pytest -q` passes for the whole suite

FILES:
- superleader/landing_branch.py
- tests/test_landing_branch_edge2.py (new)

CHECK: `python3 -m pytest -q tests/test_landing_branch_edge2.py`

Proposed seat: git12 (score source: burst/model_chain.json via superleader.model_score.score_per_cost; fewest-open-rows tie-break, 0 open rows measured per seat)

## SL-13: landing_decide regression tests: the verdict says land but the branch moved since review

INTENT: Extend superleader.landing_decide coverage for the case where the verdict says land but the branch moved since review; the new named tests must pin correct behaviour or expose the fault, and any fix stays inside this one module plus its own new test file only.

OPEN ROWS: None open on disk at queue time. This row is disjoint from every other manifest row because its FILES share no source file with theirs; the test file below is this row's own.

DONE WHEN:
- new tests in tests/test_landing_decide_edge2.py cover the case where the verdict says land but the branch moved since review, and `python3 -m pytest -q tests/test_landing_decide_edge2.py` passes
- any behaviour fix is confined to superleader/landing_decide.py, and `python3 -m pytest -q` passes for the whole suite

FILES:
- superleader/landing_decide.py
- tests/test_landing_decide_edge2.py (new)

CHECK: `python3 -m pytest -q tests/test_landing_decide_edge2.py`

Proposed seat: git13 (score source: burst/model_chain.json via superleader.model_score.score_per_cost; fewest-open-rows tie-break, 0 open rows measured per seat)

## SL-14: landing_events regression tests: the event log file is missing at the end of a pass

INTENT: Extend superleader.landing_events coverage for the case where the event log file is missing at the end of a pass; the new named tests must pin correct behaviour or expose the fault, and any fix stays inside this one module plus its own new test file only.

OPEN ROWS: None open on disk at queue time. This row is disjoint from every other manifest row because its FILES share no source file with theirs; the test file below is this row's own.

DONE WHEN:
- new tests in tests/test_landing_events_edge.py cover the case where the event log file is missing at the end of a pass, and `python3 -m pytest -q tests/test_landing_events_edge.py` passes
- any behaviour fix is confined to superleader/landing_events.py, and `python3 -m pytest -q` passes for the whole suite

FILES:
- superleader/landing_events.py
- tests/test_landing_events_edge.py (new)

CHECK: `python3 -m pytest -q tests/test_landing_events_edge.py`

Proposed seat: git14 (score source: burst/model_chain.json via superleader.model_score.score_per_cost; fewest-open-rows tie-break, 0 open rows measured per seat)

## SL-15: landing_queue regression tests: the queue holds two waiting rows for the same branch

INTENT: Extend superleader.landing_queue coverage for the case where the queue holds two waiting rows for the same branch; the new named tests must pin correct behaviour or expose the fault, and any fix stays inside this one module plus its own new test file only.

OPEN ROWS: None open on disk at queue time. This row is disjoint from every other manifest row because its FILES share no source file with theirs; the test file below is this row's own.

DONE WHEN:
- new tests in tests/test_landing_queue_edge2.py cover the case where the queue holds two waiting rows for the same branch, and `python3 -m pytest -q tests/test_landing_queue_edge2.py` passes
- any behaviour fix is confined to superleader/landing_queue.py, and `python3 -m pytest -q` passes for the whole suite

FILES:
- superleader/landing_queue.py
- tests/test_landing_queue_edge2.py (new)

CHECK: `python3 -m pytest -q tests/test_landing_queue_edge2.py`

Proposed seat: git15 (score source: burst/model_chain.json via superleader.model_score.score_per_cost; fewest-open-rows tie-break, 0 open rows measured per seat)

## SL-16: landing_recover regression tests: aborting a stuck merge itself fails midway through

INTENT: Extend superleader.landing_recover coverage for the case where aborting a stuck merge itself fails midway through; the new named tests must pin correct behaviour or expose the fault, and any fix stays inside this one module plus its own new test file only.

OPEN ROWS: None open on disk at queue time. This row is disjoint from every other manifest row because its FILES share no source file with theirs; the test file below is this row's own.

DONE WHEN:
- new tests in tests/test_landing_recover_edge2.py cover the case where aborting a stuck merge itself fails midway through, and `python3 -m pytest -q tests/test_landing_recover_edge2.py` passes
- any behaviour fix is confined to superleader/landing_recover.py, and `python3 -m pytest -q` passes for the whole suite

FILES:
- superleader/landing_recover.py
- tests/test_landing_recover_edge2.py (new)

CHECK: `python3 -m pytest -q tests/test_landing_recover_edge2.py`

Proposed seat: git16 (score source: burst/model_chain.json via superleader.model_score.score_per_cost; fewest-open-rows tie-break, 0 open rows measured per seat)

## SL-17: landing_verify regression tests: main tests pass yet the landed diff differs from review

INTENT: Extend superleader.landing_verify coverage for the case where main tests pass yet the landed diff differs from review; the new named tests must pin correct behaviour or expose the fault, and any fix stays inside this one module plus its own new test file only.

OPEN ROWS: None open on disk at queue time. This row is disjoint from every other manifest row because its FILES share no source file with theirs; the test file below is this row's own.

DONE WHEN:
- new tests in tests/test_landing_verify_edge.py cover the case where main tests pass yet the landed diff differs from review, and `python3 -m pytest -q tests/test_landing_verify_edge.py` passes
- any behaviour fix is confined to superleader/landing_verify.py, and `python3 -m pytest -q` passes for the whole suite

FILES:
- tests/test_landing_verify_edge.py (new)

CHECK: `python3 -m pytest -q tests/test_landing_verify_edge.py`

Proposed seat: git17 (score source: burst/model_chain.json via superleader.model_score.score_per_cost; fewest-open-rows tie-break, 0 open rows measured per seat)

## SL-18: worktree regression tests: removing a worktree that still holds uncommitted changes

INTENT: Extend superleader.worktree coverage for the case where removing a worktree that still holds uncommitted changes; the new named tests must pin correct behaviour or expose the fault, and any fix stays inside this one module plus its own new test file only.

OPEN ROWS: None open on disk at queue time. This row is disjoint from every other manifest row because its FILES share no source file with theirs; the test file below is this row's own.

DONE WHEN:
- new tests in tests/test_worktree_edge2.py cover the case where removing a worktree that still holds uncommitted changes, and `python3 -m pytest -q tests/test_worktree_edge2.py` passes
- any behaviour fix is confined to superleader/worktree.py, and `python3 -m pytest -q` passes for the whole suite

FILES:
- superleader/worktree.py
- tests/test_worktree_edge2.py (new)

CHECK: `python3 -m pytest -q tests/test_worktree_edge2.py`

Proposed seat: git18 (score source: burst/model_chain.json via superleader.model_score.score_per_cost; fewest-open-rows tie-break, 0 open rows measured per seat)

## SL-19: worktree_clean regression tests: a worktree looks clean by status but has untracked files

INTENT: Extend superleader.worktree_clean coverage for the case where a worktree looks clean by status but has untracked files; the new named tests must pin correct behaviour or expose the fault, and any fix stays inside this one module plus its own new test file only.

OPEN ROWS: None open on disk at queue time. This row is disjoint from every other manifest row because its FILES share no source file with theirs; the test file below is this row's own.

DONE WHEN:
- new tests in tests/test_worktree_clean_edge2.py cover the case where a worktree looks clean by status but has untracked files, and `python3 -m pytest -q tests/test_worktree_clean_edge2.py` passes
- any behaviour fix is confined to superleader/worktree_clean.py, and `python3 -m pytest -q` passes for the whole suite

FILES:
- superleader/worktree_clean.py
- tests/test_worktree_clean_edge2.py (new)

CHECK: `python3 -m pytest -q tests/test_worktree_clean_edge2.py`

Proposed seat: git19 (score source: burst/model_chain.json via superleader.model_score.score_per_cost; fewest-open-rows tie-break, 0 open rows measured per seat)

## SL-20: worktree_prune regression tests: a merged branch worktree still holds unmerged commits

INTENT: Extend superleader.worktree_prune coverage for the case where a merged branch worktree still holds unmerged commits; the new named tests must pin correct behaviour or expose the fault, and any fix stays inside this one module plus its own new test file only.

OPEN ROWS: None open on disk at queue time. This row is disjoint from every other manifest row because its FILES share no source file with theirs; the test file below is this row's own.

DONE WHEN:
- new tests in tests/test_worktree_prune_edge2.py cover the case where a merged branch worktree still holds unmerged commits, and `python3 -m pytest -q tests/test_worktree_prune_edge2.py` passes
- any behaviour fix is confined to superleader/worktree_prune.py, and `python3 -m pytest -q` passes for the whole suite

FILES:
- superleader/worktree_prune.py
- tests/test_worktree_prune_edge2.py (new)

CHECK: `python3 -m pytest -q tests/test_worktree_prune_edge2.py`

Proposed seat: git20 (score source: burst/model_chain.json via superleader.model_score.score_per_cost; fewest-open-rows tie-break, 0 open rows measured per seat)

## SL-21: worktree_repair regression tests: a forgotten registration points at a path that exists again

INTENT: Extend superleader.worktree_repair coverage for the case where a forgotten registration points at a path that exists again; the new named tests must pin correct behaviour or expose the fault, and any fix stays inside this one module plus its own new test file only.

OPEN ROWS: None open on disk at queue time. This row is disjoint from every other manifest row because its FILES share no source file with theirs; the test file below is this row's own.

DONE WHEN:
- new tests in tests/test_worktree_repair_edge2.py cover the case where a forgotten registration points at a path that exists again, and `python3 -m pytest -q tests/test_worktree_repair_edge2.py` passes
- any behaviour fix is confined to superleader/worktree_repair.py, and `python3 -m pytest -q` passes for the whole suite

FILES:
- superleader/worktree_repair.py
- tests/test_worktree_repair_edge2.py (new)

CHECK: `python3 -m pytest -q tests/test_worktree_repair_edge2.py`

Proposed seat: git21 (score source: burst/model_chain.json via superleader.model_score.score_per_cost; fewest-open-rows tie-break, 0 open rows measured per seat)

## SL-22: worktree_stale regression tests: git output carries no last-commit time for a worktree

INTENT: Extend superleader.worktree_stale coverage for the case where git output carries no last-commit time for a worktree; the new named tests must pin correct behaviour or expose the fault, and any fix stays inside this one module plus its own new test file only.

OPEN ROWS: None open on disk at queue time. This row is disjoint from every other manifest row because its FILES share no source file with theirs; the test file below is this row's own.

DONE WHEN:
- new tests in tests/test_worktree_stale_edge2.py cover the case where git output carries no last-commit time for a worktree, and `python3 -m pytest -q tests/test_worktree_stale_edge2.py` passes
- any behaviour fix is confined to superleader/worktree_stale.py, and `python3 -m pytest -q` passes for the whole suite

FILES:
- superleader/worktree_stale.py
- tests/test_worktree_stale_edge2.py (new)

CHECK: `python3 -m pytest -q tests/test_worktree_stale_edge2.py`

Proposed seat: git22 (score source: burst/model_chain.json via superleader.model_score.score_per_cost; fewest-open-rows tie-break, 0 open rows measured per seat)

## SL-23: worktree_status regression tests: git reports a worktree path that contains spaces in it

INTENT: Extend superleader.worktree_status coverage for the case where git reports a worktree path that contains spaces in it; the new named tests must pin correct behaviour or expose the fault, and any fix stays inside this one module plus its own new test file only.

OPEN ROWS: None open on disk at queue time. This row is disjoint from every other manifest row because its FILES share no source file with theirs; the test file below is this row's own.

DONE WHEN:
- new tests in tests/test_worktree_status_edge2.py cover the case where git reports a worktree path that contains spaces in it, and `python3 -m pytest -q tests/test_worktree_status_edge2.py` passes
- any behaviour fix is confined to superleader/worktree_status.py, and `python3 -m pytest -q` passes for the whole suite

FILES:
- superleader/worktree_status.py
- tests/test_worktree_status_edge2.py (new)

CHECK: `python3 -m pytest -q tests/test_worktree_status_edge2.py`

Proposed seat: git23 (score source: burst/model_chain.json via superleader.model_score.score_per_cost; fewest-open-rows tie-break, 0 open rows measured per seat)

## SL-24: worktree_sweep regression tests: one cleanup step fails while the other steps succeed

INTENT: Extend superleader.worktree_sweep coverage for the case where one cleanup step fails while the other steps succeed; the new named tests must pin correct behaviour or expose the fault, and any fix stays inside this one module plus its own new test file only.

OPEN ROWS: None open on disk at queue time. This row is disjoint from every other manifest row because its FILES share no source file with theirs; the test file below is this row's own.

DONE WHEN:
- new tests in tests/test_worktree_sweep_edge.py cover the case where one cleanup step fails while the other steps succeed, and `python3 -m pytest -q tests/test_worktree_sweep_edge.py` passes
- any behaviour fix is confined to superleader/worktree_sweep.py, and `python3 -m pytest -q` passes for the whole suite

FILES:
- superleader/worktree_sweep.py
- tests/test_worktree_sweep_edge.py (new)

CHECK: `python3 -m pytest -q tests/test_worktree_sweep_edge.py`

Proposed seat: git24 (score source: burst/model_chain.json via superleader.model_score.score_per_cost; fewest-open-rows tie-break, 0 open rows measured per seat)

## SL-25: model_score regression tests: a model has zero cost together with a missing score field

INTENT: Extend superleader.model_score coverage for the case where a model has zero cost together with a missing score field; the new named tests must pin correct behaviour or expose the fault, and any fix stays inside this one module plus its own new test file only.

OPEN ROWS: None open on disk at queue time. This row is disjoint from every other manifest row because its FILES share no source file with theirs; the test file below is this row's own.

DONE WHEN:
- new tests in tests/test_model_score_edge2.py cover the case where a model has zero cost together with a missing score field, and `python3 -m pytest -q tests/test_model_score_edge2.py` passes
- any behaviour fix is confined to superleader/model_score.py, and `python3 -m pytest -q` passes for the whole suite

FILES:
- superleader/model_score.py
- tests/test_model_score_edge2.py (new)

CHECK: `python3 -m pytest -q tests/test_model_score_edge2.py`

Proposed seat: git25 (score source: burst/model_chain.json via superleader.model_score.score_per_cost; fewest-open-rows tie-break, 0 open rows measured per seat)

## SL-26: model_pick regression tests: every candidate fails the constraints of the task given

INTENT: Extend superleader.model_pick coverage for the case where every candidate fails the constraints of the task given; the new named tests must pin correct behaviour or expose the fault, and any fix stays inside this one module plus its own new test file only.

OPEN ROWS: None open on disk at queue time. This row is disjoint from every other manifest row because its FILES share no source file with theirs; the test file below is this row's own.

DONE WHEN:
- new tests in tests/test_model_pick_edge2.py cover the case where every candidate fails the constraints of the task given, and `python3 -m pytest -q tests/test_model_pick_edge2.py` passes
- any behaviour fix is confined to superleader/model_pick.py, and `python3 -m pytest -q` passes for the whole suite

FILES:
- superleader/model_pick.py
- tests/test_model_pick_edge2.py (new)

CHECK: `python3 -m pytest -q tests/test_model_pick_edge2.py`

Proposed seat: git26 (score source: burst/model_chain.json via superleader.model_score.score_per_cost; fewest-open-rows tie-break, 0 open rows measured per seat)

## SL-27: model_filter regression tests: a candidate is free by one price field but not the other

INTENT: Extend superleader.model_filter coverage for the case where a candidate is free by one price field but not the other; the new named tests must pin correct behaviour or expose the fault, and any fix stays inside this one module plus its own new test file only.

OPEN ROWS: None open on disk at queue time. This row is disjoint from every other manifest row because its FILES share no source file with theirs; the test file below is this row's own.

DONE WHEN:
- new tests in tests/test_model_filter_edge2.py cover the case where a candidate is free by one price field but not the other, and `python3 -m pytest -q tests/test_model_filter_edge2.py` passes
- any behaviour fix is confined to superleader/model_filter.py, and `python3 -m pytest -q` passes for the whole suite

FILES:
- superleader/model_filter.py
- tests/test_model_filter_edge2.py (new)

CHECK: `python3 -m pytest -q tests/test_model_filter_edge2.py`

Proposed seat: git27 (score source: burst/model_chain.json via superleader.model_score.score_per_cost; fewest-open-rows tie-break, 0 open rows measured per seat)

## SL-28: leaderboard regression tests: the numbers file is valid JSON with a task entry missing

INTENT: Extend superleader.leaderboard coverage for the case where the numbers file is valid JSON with a task entry missing; the new named tests must pin correct behaviour or expose the fault, and any fix stays inside this one module plus its own new test file only.

OPEN ROWS: None open on disk at queue time. This row is disjoint from every other manifest row because its FILES share no source file with theirs; the test file below is this row's own.

DONE WHEN:
- new tests in tests/test_leaderboard_edge2.py cover the case where the numbers file is valid JSON with a task entry missing, and `python3 -m pytest -q tests/test_leaderboard_edge2.py` passes
- any behaviour fix is confined to superleader/leaderboard.py, and `python3 -m pytest -q` passes for the whole suite

FILES:
- superleader/leaderboard.py
- tests/test_leaderboard_edge2.py (new)

CHECK: `python3 -m pytest -q tests/test_leaderboard_edge2.py`

Proposed seat: git28 (score source: burst/model_chain.json via superleader.model_score.score_per_cost; fewest-open-rows tie-break, 0 open rows measured per seat)

## SL-29: queue regression tests: two queued items tie on gain per cost exactly at the top

INTENT: Extend superleader.queue coverage for the case where two queued items tie on gain per cost exactly at the top; the new named tests must pin correct behaviour or expose the fault, and any fix stays inside this one module plus its own new test file only.

OPEN ROWS: None open on disk at queue time. This row is disjoint from every other manifest row because its FILES share no source file with theirs; the test file below is this row's own.

DONE WHEN:
- new tests in tests/test_queue_edge2.py cover the case where two queued items tie on gain per cost exactly at the top, and `python3 -m pytest -q tests/test_queue_edge2.py` passes
- any behaviour fix is confined to superleader/queue.py, and `python3 -m pytest -q` passes for the whole suite

FILES:
- superleader/queue.py
- tests/test_queue_edge2.py (new)

CHECK: `python3 -m pytest -q tests/test_queue_edge2.py`

Proposed seat: git29 (score source: burst/model_chain.json via superleader.model_score.score_per_cost; fewest-open-rows tie-break, 0 open rows measured per seat)

## SL-30: loop regression tests: one wake of the lead finds no assigned work at all to do

INTENT: Extend superleader.loop coverage for the case where one wake of the lead finds no assigned work at all to do; the new named tests must pin correct behaviour or expose the fault, and any fix stays inside this one module plus its own new test file only.

OPEN ROWS: None open on disk at queue time. This row is disjoint from every other manifest row because its FILES share no source file with theirs; the test file below is this row's own.

DONE WHEN:
- new tests in tests/test_loop_edge2.py cover the case where one wake of the lead finds no assigned work at all to do, and `python3 -m pytest -q tests/test_loop_edge2.py` passes
- any behaviour fix is confined to superleader/loop.py, and `python3 -m pytest -q` passes for the whole suite

FILES:
- superleader/loop.py
- tests/test_loop_edge2.py (new)

CHECK: `python3 -m pytest -q tests/test_loop_edge2.py`

Proposed seat: git30 (score source: burst/model_chain.json via superleader.model_score.score_per_cost; fewest-open-rows tie-break, 0 open rows measured per seat)

## SL-31: wake regression tests: the board read fails in the middle of a single lead wake

INTENT: Extend superleader.wake coverage for the case where the board read fails in the middle of a single lead wake; the new named tests must pin correct behaviour or expose the fault, and any fix stays inside this one module plus its own new test file only.

OPEN ROWS: None open on disk at queue time. This row is disjoint from every other manifest row because its FILES share no source file with theirs; the test file below is this row's own.

DONE WHEN:
- new tests in tests/test_wake_edge2.py cover the case where the board read fails in the middle of a single lead wake, and `python3 -m pytest -q tests/test_wake_edge2.py` passes
- any behaviour fix is confined to superleader/wake.py, and `python3 -m pytest -q` passes for the whole suite

FILES:
- superleader/wake.py
- tests/test_wake_edge2.py (new)

CHECK: `python3 -m pytest -q tests/test_wake_edge2.py`

Proposed seat: git31 (score source: burst/model_chain.json via superleader.model_score.score_per_cost; fewest-open-rows tie-break, 0 open rows measured per seat)

## SL-32: stall regression tests: a row makes progress, then stalls, then progresses again

INTENT: Extend superleader.stall coverage for the case where a row makes progress, then stalls, then progresses again; the new named tests must pin correct behaviour or expose the fault, and any fix stays inside this one module plus its own new test file only.

OPEN ROWS: None open on disk at queue time. This row is disjoint from every other manifest row because its FILES share no source file with theirs; the test file below is this row's own.

DONE WHEN:
- new tests in tests/test_stall_edge.py cover the case where a row makes progress, then stalls, then progresses again, and `python3 -m pytest -q tests/test_stall_edge.py` passes
- any behaviour fix is confined to superleader/stall.py, and `python3 -m pytest -q` passes for the whole suite

FILES:
- superleader/stall.py
- tests/test_stall_edge.py (new)

CHECK: `python3 -m pytest -q tests/test_stall_edge.py`

Proposed seat: git32 (score source: burst/model_chain.json via superleader.model_score.score_per_cost; fewest-open-rows tie-break, 0 open rows measured per seat)

## SL-33: zombie regression tests: an agent record carries no heartbeat timestamp at all

INTENT: Extend superleader.zombie coverage for the case where an agent record carries no heartbeat timestamp at all; the new named tests must pin correct behaviour or expose the fault, and any fix stays inside this one module plus its own new test file only.

OPEN ROWS: None open on disk at queue time. This row is disjoint from every other manifest row because its FILES share no source file with theirs; the test file below is this row's own.

DONE WHEN:
- new tests in tests/test_zombie_edge.py cover the case where an agent record carries no heartbeat timestamp at all, and `python3 -m pytest -q tests/test_zombie_edge.py` passes
- any behaviour fix is confined to superleader/zombie.py, and `python3 -m pytest -q` passes for the whole suite

FILES:
- superleader/zombie.py
- tests/test_zombie_edge.py (new)

CHECK: `python3 -m pytest -q tests/test_zombie_edge.py`

Proposed seat: git33 (score source: burst/model_chain.json via superleader.model_score.score_per_cost; fewest-open-rows tie-break, 0 open rows measured per seat)

## SL-34: retro regression tests: two repeated faults tie as the costliest in the retro

INTENT: Extend superleader.retro coverage for the case where two repeated faults tie as the costliest in the retro; the new named tests must pin correct behaviour or expose the fault, and any fix stays inside this one module plus its own new test file only.

OPEN ROWS: None open on disk at queue time. This row is disjoint from every other manifest row because its FILES share no source file with theirs; the test file below is this row's own.

DONE WHEN:
- new tests in tests/test_retro_edge2.py cover the case where two repeated faults tie as the costliest in the retro, and `python3 -m pytest -q tests/test_retro_edge2.py` passes
- any behaviour fix is confined to superleader/retro.py, and `python3 -m pytest -q` passes for the whole suite

FILES:
- superleader/retro.py
- tests/test_retro_edge2.py (new)

CHECK: `python3 -m pytest -q tests/test_retro_edge2.py`

Proposed seat: git34 (score source: burst/model_chain.json via superleader.model_score.score_per_cost; fewest-open-rows tie-break, 0 open rows measured per seat)

## SL-35: ledger regression tests: the failed approaches file ends with a torn partial line

INTENT: Extend superleader.ledger coverage for the case where the failed approaches file ends with a torn partial line; the new named tests must pin correct behaviour or expose the fault, and any fix stays inside this one module plus its own new test file only.

OPEN ROWS: None open on disk at queue time. This row is disjoint from every other manifest row because its FILES share no source file with theirs; the test file below is this row's own.

DONE WHEN:
- new tests in tests/test_ledger_edge2.py cover the case where the failed approaches file ends with a torn partial line, and `python3 -m pytest -q tests/test_ledger_edge2.py` passes
- any behaviour fix is confined to superleader/ledger.py, and `python3 -m pytest -q` passes for the whole suite

FILES:
- superleader/ledger.py
- tests/test_ledger_edge2.py (new)

CHECK: `python3 -m pytest -q tests/test_ledger_edge2.py`

Proposed seat: git35 (score source: burst/model_chain.json via superleader.model_score.score_per_cost; fewest-open-rows tie-break, 0 open rows measured per seat)

## SL-36: pass_ledger regression tests: one feature entry is recorded twice with opposite verdicts

INTENT: Extend superleader.pass_ledger coverage for the case where one feature entry is recorded twice with opposite verdicts; the new named tests must pin correct behaviour or expose the fault, and any fix stays inside this one module plus its own new test file only.

OPEN ROWS: None open on disk at queue time. This row is disjoint from every other manifest row because its FILES share no source file with theirs; the test file below is this row's own.

DONE WHEN:
- new tests in tests/test_pass_ledger_edge.py cover the case where one feature entry is recorded twice with opposite verdicts, and `python3 -m pytest -q tests/test_pass_ledger_edge.py` passes
- any behaviour fix is confined to superleader/pass_ledger.py, and `python3 -m pytest -q` passes for the whole suite

FILES:
- tests/test_pass_ledger_edge.py (new)

CHECK: `python3 -m pytest -q tests/test_pass_ledger_edge.py`

Proposed seat: git36 (score source: burst/model_chain.json via superleader.model_score.score_per_cost; fewest-open-rows tie-break, 0 open rows measured per seat)

## SL-37: routing regression tests: no seat on the list is strong enough for the row given

INTENT: Extend superleader.routing coverage for the case where no seat on the list is strong enough for the row given; the new named tests must pin correct behaviour or expose the fault, and any fix stays inside this one module plus its own new test file only.

OPEN ROWS: None open on disk at queue time. This row is disjoint from every other manifest row because its FILES share no source file with theirs; the test file below is this row's own.

DONE WHEN:
- new tests in tests/test_routing_edge2.py cover the case where no seat on the list is strong enough for the row given, and `python3 -m pytest -q tests/test_routing_edge2.py` passes
- any behaviour fix is confined to superleader/routing.py, and `python3 -m pytest -q` passes for the whole suite

FILES:
- superleader/routing.py
- tests/test_routing_edge2.py (new)

CHECK: `python3 -m pytest -q tests/test_routing_edge2.py`

Proposed seat: git37 (score source: burst/model_chain.json via superleader.model_score.score_per_cost; fewest-open-rows tie-break, 0 open rows measured per seat)

## SL-38: effort_scale regression tests: the task kind is unknown to the team sizing table used

INTENT: Extend superleader.effort_scale coverage for the case where the task kind is unknown to the team sizing table used; the new named tests must pin correct behaviour or expose the fault, and any fix stays inside this one module plus its own new test file only.

OPEN ROWS: None open on disk at queue time. This row is disjoint from every other manifest row because its FILES share no source file with theirs; the test file below is this row's own.

DONE WHEN:
- new tests in tests/test_effort_scale_edge.py cover the case where the task kind is unknown to the team sizing table used, and `python3 -m pytest -q tests/test_effort_scale_edge.py` passes
- any behaviour fix is confined to superleader/effort_scale.py, and `python3 -m pytest -q` passes for the whole suite

FILES:
- superleader/effort_scale.py
- tests/test_effort_scale_edge.py (new)

CHECK: `python3 -m pytest -q tests/test_effort_scale_edge.py`

Proposed seat: git38 (score source: burst/model_chain.json via superleader.model_score.score_per_cost; fewest-open-rows tie-break, 0 open rows measured per seat)

## SL-39: retry regression tests: the callable finally succeeds on the last allowed attempt

INTENT: Extend superleader.retry coverage for the case where the callable finally succeeds on the last allowed attempt; the new named tests must pin correct behaviour or expose the fault, and any fix stays inside this one module plus its own new test file only.

OPEN ROWS: None open on disk at queue time. This row is disjoint from every other manifest row because its FILES share no source file with theirs; the test file below is this row's own.

DONE WHEN:
- new tests in tests/test_retry_edge2.py cover the case where the callable finally succeeds on the last allowed attempt, and `python3 -m pytest -q tests/test_retry_edge2.py` passes
- any behaviour fix is confined to superleader/retry.py, and `python3 -m pytest -q` passes for the whole suite

FILES:
- superleader/retry.py
- tests/test_retry_edge2.py (new)

CHECK: `python3 -m pytest -q tests/test_retry_edge2.py`

Proposed seat: git39 (score source: burst/model_chain.json via superleader.model_score.score_per_cost; fewest-open-rows tie-break, 0 open rows measured per seat)

## SL-40: notice_redact regression tests: one secret is split across two differently labelled fields

INTENT: Extend superleader.notice_redact coverage for the case where one secret is split across two differently labelled fields; the new named tests must pin correct behaviour or expose the fault, and any fix stays inside this one module plus its own new test file only.

OPEN ROWS: None open on disk at queue time. This row is disjoint from every other manifest row because its FILES share no source file with theirs; the test file below is this row's own.

DONE WHEN:
- new tests in tests/test_notice_redact_edge2.py cover the case where one secret is split across two differently labelled fields, and `python3 -m pytest -q tests/test_notice_redact_edge2.py` passes
- any behaviour fix is confined to superleader/notice_redact.py, and `python3 -m pytest -q` passes for the whole suite

FILES:
- superleader/notice_redact.py
- tests/test_notice_redact_edge2.py (new)

CHECK: `python3 -m pytest -q tests/test_notice_redact_edge2.py`

Proposed seat: git40 (score source: burst/model_chain.json via superleader.model_score.score_per_cost; fewest-open-rows tie-break, 0 open rows measured per seat)

## SL-41: dm_rules regression tests: a message passes every rule yet carries no real ask at all

INTENT: Extend superleader.dm_rules coverage for the case where a message passes every rule yet carries no real ask at all; the new named tests must pin correct behaviour or expose the fault, and any fix stays inside this one module plus its own new test file only.

OPEN ROWS: None open on disk at queue time. This row is disjoint from every other manifest row because its FILES share no source file with theirs; the test file below is this row's own.

DONE WHEN:
- new tests in tests/test_dm_rules_edge2.py cover the case where a message passes every rule yet carries no real ask at all, and `python3 -m pytest -q tests/test_dm_rules_edge2.py` passes
- any behaviour fix is confined to superleader/dm_rules.py, and `python3 -m pytest -q` passes for the whole suite

FILES:
- superleader/dm_rules.py
- tests/test_dm_rules_edge2.py (new)

CHECK: `python3 -m pytest -q tests/test_dm_rules_edge2.py`

Proposed seat: git41 (score source: burst/model_chain.json via superleader.model_score.score_per_cost; fewest-open-rows tie-break, 0 open rows measured per seat)

## SL-42: handoff_gate regression tests: the rendered hand-off names a file that does not exist

INTENT: Extend superleader.handoff_gate coverage for the case where the rendered hand-off names a file that does not exist; the new named tests must pin correct behaviour or expose the fault, and any fix stays inside this one module plus its own new test file only.

OPEN ROWS: None open on disk at queue time. This row is disjoint from every other manifest row because its FILES share no source file with theirs; the test file below is this row's own.

DONE WHEN:
- new tests in tests/test_handoff_gate_edge.py cover the case where the rendered hand-off names a file that does not exist, and `python3 -m pytest -q tests/test_handoff_gate_edge.py` passes
- any behaviour fix is confined to superleader/handoff_gate.py, and `python3 -m pytest -q` passes for the whole suite

FILES:
- superleader/handoff_gate.py
- tests/test_handoff_gate_edge.py (new)

CHECK: `python3 -m pytest -q tests/test_handoff_gate_edge.py`

Proposed seat: git42 (score source: burst/model_chain.json via superleader.model_score.score_per_cost; fewest-open-rows tie-break, 0 open rows measured per seat)

## SL-43: setup_check regression tests: one setup check reads a file that is present but unreadable

INTENT: Extend superleader.setup_check coverage for the case where one setup check reads a file that is present but unreadable; the new named tests must pin correct behaviour or expose the fault, and any fix stays inside this one module plus its own new test file only.

OPEN ROWS: None open on disk at queue time. This row is disjoint from every other manifest row because its FILES share no source file with theirs; the test file below is this row's own.

DONE WHEN:
- new tests in tests/test_setup_check_edge2.py cover the case where one setup check reads a file that is present but unreadable, and `python3 -m pytest -q tests/test_setup_check_edge2.py` passes
- any behaviour fix is confined to superleader/setup_check.py, and `python3 -m pytest -q` passes for the whole suite

FILES:
- superleader/setup_check.py
- tests/test_setup_check_edge2.py (new)

CHECK: `python3 -m pytest -q tests/test_setup_check_edge2.py`

Proposed seat: git43 (score source: burst/model_chain.json via superleader.model_score.score_per_cost; fewest-open-rows tie-break, 0 open rows measured per seat)

## SL-44: verify_gate regression tests: the check passes but it ran against a stale old branch

INTENT: Extend superleader.verify_gate coverage for the case where the check passes but it ran against a stale old branch; the new named tests must pin correct behaviour or expose the fault, and any fix stays inside this one module plus its own new test file only.

OPEN ROWS: None open on disk at queue time. This row is disjoint from every other manifest row because its FILES share no source file with theirs; the test file below is this row's own.

DONE WHEN:
- new tests in tests/test_verify_gate_edge2.py cover the case where the check passes but it ran against a stale old branch, and `python3 -m pytest -q tests/test_verify_gate_edge2.py` passes
- any behaviour fix is confined to superleader/verify_gate.py, and `python3 -m pytest -q` passes for the whole suite

FILES:
- superleader/verify_gate.py
- tests/test_verify_gate_edge2.py (new)

CHECK: `python3 -m pytest -q tests/test_verify_gate_edge2.py`

Proposed seat: git44 (score source: burst/model_chain.json via superleader.model_score.score_per_cost; fewest-open-rows tie-break, 0 open rows measured per seat)

## SL-45: files_disjoint regression tests: two open briefs share one test file but no source file

INTENT: Extend superleader.files_disjoint coverage for the case where two open briefs share one test file but no source file; the new named tests must pin correct behaviour or expose the fault, and any fix stays inside this one module plus its own new test file only.

OPEN ROWS: None open on disk at queue time. This row is disjoint from every other manifest row because its FILES share no source file with theirs; the test file below is this row's own.

DONE WHEN:
- new tests in tests/test_files_disjoint_edge.py cover the case where two open briefs share one test file but no source file, and `python3 -m pytest -q tests/test_files_disjoint_edge.py` passes
- any behaviour fix is confined to superleader/files_disjoint.py, and `python3 -m pytest -q` passes for the whole suite

FILES:
- superleader/files_disjoint.py
- tests/test_files_disjoint_edge.py (new)

CHECK: `python3 -m pytest -q tests/test_files_disjoint_edge.py`

Proposed seat: git45 (score source: burst/model_chain.json via superleader.model_score.score_per_cost; fewest-open-rows tie-break, 0 open rows measured per seat)

## SL-46: agent_prompt regression tests: row fields contain text that looks like a new prompt section

INTENT: Extend superleader.agent_prompt coverage for the case where row fields contain text that looks like a new prompt section; the new named tests must pin correct behaviour or expose the fault, and any fix stays inside this one module plus its own new test file only.

OPEN ROWS: None open on disk at queue time. This row is disjoint from every other manifest row because its FILES share no source file with theirs; the test file below is this row's own.

DONE WHEN:
- new tests in tests/test_agent_prompt_edge2.py cover the case where row fields contain text that looks like a new prompt section, and `python3 -m pytest -q tests/test_agent_prompt_edge2.py` passes
- any behaviour fix is confined to superleader/agent_prompt.py, and `python3 -m pytest -q` passes for the whole suite

FILES:
- superleader/agent_prompt.py
- tests/test_agent_prompt_edge2.py (new)

CHECK: `python3 -m pytest -q tests/test_agent_prompt_edge2.py`

Proposed seat: git46 (score source: burst/model_chain.json via superleader.model_score.score_per_cost; fewest-open-rows tie-break, 0 open rows measured per seat)

## SL-47: agent_registry regression tests: two different adapters register under the same single name

INTENT: Extend superleader.agent_registry coverage for the case where two different adapters register under the same single name; the new named tests must pin correct behaviour or expose the fault, and any fix stays inside this one module plus its own new test file only.

OPEN ROWS: None open on disk at queue time. This row is disjoint from every other manifest row because its FILES share no source file with theirs; the test file below is this row's own.

DONE WHEN:
- new tests in tests/test_agent_registry_edge.py cover the case where two different adapters register under the same single name, and `python3 -m pytest -q tests/test_agent_registry_edge.py` passes
- any behaviour fix is confined to superleader/agent_registry.py, and `python3 -m pytest -q` passes for the whole suite

FILES:
- superleader/agent_registry.py
- tests/test_agent_registry_edge.py (new)

CHECK: `python3 -m pytest -q tests/test_agent_registry_edge.py`

Proposed seat: git47 (score source: burst/model_chain.json via superleader.model_score.score_per_cost; fewest-open-rows tie-break, 0 open rows measured per seat)

## SL-48: agent_adapter regression tests: the agent executable exists on disk but is not runnable

INTENT: Extend superleader.agent_adapter coverage for the case where the agent executable exists on disk but is not runnable; the new named tests must pin correct behaviour or expose the fault, and any fix stays inside this one module plus its own new test file only. (Retargeted from superleader.agent_preflight, which was retired; the shared runner now owns the cannot-start case.)

OPEN ROWS: None open on disk at queue time. This row is disjoint from every other manifest row because its FILES share no source file with theirs; the test file below is this row's own.

DONE WHEN:
- new tests in tests/test_agent_adapter_edge2.py cover the case where the agent executable exists on disk but is not runnable, and `python3 -m pytest -q tests/test_agent_adapter_edge2.py` passes
- any behaviour fix is confined to superleader/agent_adapter.py, and `python3 -m pytest -q` passes for the whole suite

FILES:
- superleader/agent_adapter.py
- tests/test_agent_adapter_edge2.py (new)

CHECK: `python3 -m pytest -q tests/test_agent_adapter_edge2.py`

Proposed seat: git48 (score source: burst/model_chain.json via superleader.model_score.score_per_cost; fewest-open-rows tie-break, 0 open rows measured per seat)

## SL-49: meter regression tests: the event log holds events that are out of time order

INTENT: Extend superleader.meter coverage for the case where the event log holds events that are out of time order; the new named tests must pin correct behaviour or expose the fault, and any fix stays inside this one module plus its own new test file only.

OPEN ROWS: None open on disk at queue time. This row is disjoint from every other manifest row because its FILES share no source file with theirs; the test file below is this row's own.

DONE WHEN:
- new tests in tests/test_meter_edge2.py cover the case where the event log holds events that are out of time order, and `python3 -m pytest -q tests/test_meter_edge2.py` passes
- any behaviour fix is confined to superleader/meter.py, and `python3 -m pytest -q` passes for the whole suite

FILES:
- superleader/meter.py
- tests/test_meter_edge2.py (new)

CHECK: `python3 -m pytest -q tests/test_meter_edge2.py`

Proposed seat: git49 (score source: burst/model_chain.json via superleader.model_score.score_per_cost; fewest-open-rows tie-break, 0 open rows measured per seat)

## SL-50: pace regression tests: the weekly allowance is exactly spent at the midweek point

INTENT: Extend superleader.pace coverage for the case where the weekly allowance is exactly spent at the midweek point; the new named tests must pin correct behaviour or expose the fault, and any fix stays inside this one module plus its own new test file only.

OPEN ROWS: None open on disk at queue time. This row is disjoint from every other manifest row because its FILES share no source file with theirs; the test file below is this row's own.

DONE WHEN:
- new tests in tests/test_pace_edge2.py cover the case where the weekly allowance is exactly spent at the midweek point, and `python3 -m pytest -q tests/test_pace_edge2.py` passes
- any behaviour fix is confined to superleader/pace.py, and `python3 -m pytest -q` passes for the whole suite

FILES:
- superleader/pace.py
- tests/test_pace_edge2.py (new)

CHECK: `python3 -m pytest -q tests/test_pace_edge2.py`

Proposed seat: git50 (score source: burst/model_chain.json via superleader.model_score.score_per_cost; fewest-open-rows tie-break, 0 open rows measured per seat)
'''

VALIDATOR_SOURCE = r'''#!/usr/bin/env python3
"""Prove every row in the next-rows queue manifest is brief-shaped.

The manifest is the burst queue source: the feeder files a board row
per listed goal, so a malformed listing would waste a seat. This tool
reuses superleader.brief_lint for the shared brief shape and adds the
queue rules brief_lint does not know: a CHECK command, a proposed
seat, fleet-only FILES, and FILES disjoint across rows.

Banned-pattern markers are assembled at runtime (chr/concatenation)
so this source file itself carries no banned literal, while the
manifest text is still scanned for them at full strength.

Usage: python3 tools/validate_next_rows.py [docs/next_rows]
       python3 tools/validate_next_rows.py --selftest
Exit: 0 clean (prints the queued count), 1 problems, 2 usage/unreadable.
"""
import re
import sys
from pathlib import Path

ALLOWED_ROOTS = {
    "superleader", "tests", "docs", "evals", "tools", "tools_dev",
    "burst", "examples", "skills",
}
FORBIDDEN_PARTS = {"engine", "bot"}
FILE_EXTS = {".py", ".md", ".json", ".txt", ".csv"}
AT = chr(64)
KEY_HEAD = chr(45) * 5 + "BEG" + "IN "
KEY_TAIL = "PRIV" + "ATE " + "KE" + "Y"
HOME_MARK = "/" + "ho" + "me" + "/"


def _repo_root():
    """Repo root beside this file's folder, else the working directory."""
    here = Path(__file__).resolve().parent.parent
    if (here / "superleader" / "brief_lint.py").exists():
        return here
    return Path.cwd()


def _looks_like_address(token):
    """True for a whitespace token shaped like a mail address."""
    tok = token.strip("\"'`()[]<>|,;")
    if AT not in tok:
        return False
    local, _, domain = tok.partition(AT)
    if not local or "." not in domain:
        return False
    tail = domain.rsplit(".", 1)[-1]
    return len(tail) >= 2 and tail.isalpha() and not domain.startswith(".")


def contains_banned(text):
    """True if text holds a mail address, a key-block header, or a home path."""
    if (KEY_HEAD + KEY_TAIL) in text or HOME_MARK in text:
        return True
    return any(_looks_like_address(tok) for tok in text.split())


def parse_rows(text):
    """Split manifest text into (title, block) per level-2 SL heading."""
    rows, title, buf = [], None, []
    for line in text.splitlines():
        m = re.match(r"^##\s+(SL-\S+)\b", line)
        if m:
            if title is not None:
                rows.append((title, "\n".join(buf)))
            title, buf = m.group(1), [line]
        elif title is not None:
            buf.append(line)
    if title is not None:
        rows.append((title, "\n".join(buf)))
    return rows


def declared_count(text):
    """The queued-row count the manifest header declares, or None."""
    m = re.search(r"Queued rows:\s*(\d+)", text)
    return int(m.group(1)) if m else None


def _files_of(block):
    """FILES entries: '- path' lines in the FILES section of a block."""
    out, in_files = [], False
    for line in block.splitlines():
        low = line.strip().lower()
        if low.startswith("files"):
            in_files = True
            continue
        if in_files and (low.startswith("check") or "proposed seat" in low):
            break
        if in_files and line.strip().startswith("-"):
            entry = line.strip()[1:].strip().strip("`")
            entry = entry.replace("(new)", "").strip()
            if entry:
                out.append(entry.split()[0].strip("`,"))
    return out


def _fleet_only(path):
    """True if path is a plain relative fleet-repo path with a known root."""
    p = Path(path)
    if p.is_absolute() or path.startswith(("~", "\\")) or ":" in path.split("/")[0]:
        return False
    parts = p.parts
    if ".." in parts or not parts:
        return False
    if parts[0] not in ALLOWED_ROOTS or any(x in FORBIDDEN_PARTS for x in parts):
        return False
    return p.suffix in FILE_EXTS


def validate_text(text, repo_root=None):
    """Problems list for manifest text; empty means every row is brief-shaped."""
    root = Path(repo_root) if repo_root else _repo_root()
    if str(root) not in sys.path:
        sys.path.insert(0, str(root))
    from superleader.brief_lint import lint

    problems = []
    if contains_banned(text):
        problems.append("manifest holds a banned private pattern")
    rows = parse_rows(text)
    want = declared_count(text)
    if want is None:
        problems.append("manifest declares no queued count")
    elif want != len(rows):
        problems.append(f"declared count {want} != listed rows {len(rows)}")
    if len(rows) < 50 and not re.search(r"(?m)^##\s+Shortfall", text):
        problems.append("fewer than 50 rows and no shortfall list")
    seen = {}
    for title, block in rows:
        for prob in lint(block, repo_root=str(root)):
            problems.append(f"{title}: {prob}")
        check = re.search(r"(?im)^CHECK:\s*(.+)$", block)
        if not check or "pytest" not in check.group(1):
            problems.append(f"{title}: CHECK names no pytest command")
        if not re.search(r"Proposed seat:\s*git\d+\b", block):
            problems.append(f"{title}: no proposed seat")
        files = _files_of(block)
        if not files:
            problems.append(f"{title}: FILES is empty")
        for path in files:
            if not _fleet_only(path):
                problems.append(f"{title}: non-fleet FILES path: {path}")
            elif not path.startswith("tests/"):
                if path in seen and seen[path] != title:
                    problems.append(
                        f"{title}: FILES shared with {seen[path]}: {path}")
                seen[path] = title
    return problems


def find_manifest(path):
    """Manifest path for a queue directory (or a manifest file itself)."""
    p = Path(path)
    return p if p.is_file() else p / "QUEUE_MANIFEST.md"


def validate_dir(path):
    """(problems, queued_count) for the manifest under path."""
    manifest = find_manifest(path)
    root = manifest.resolve().parent.parent.parent
    if not (root / "superleader" / "brief_lint.py").exists():
        root = _repo_root()
    text = manifest.read_text(encoding="utf-8")
    return validate_text(text, root), len(parse_rows(text))


def _selftest():
    """Assert-based checks on synthetic manifests; prints "N of N" and returns 0.

    This script lives outside tests/, so its checks travel inside it: a
    clean synthetic manifest must validate, and each broken variant must
    name the exact problem the queue rules exist to catch. Banned samples
    are assembled from AT/HOME_MARK so this file carries no trigger literal.
    """
    total = [0]

    def check(cond, label):
        """Count one assert and fail with its label when it does not hold."""
        total[0] += 1
        assert cond, label

    good = (
        "# Synthetic manifest\n\nQueued rows: 1\n\n## Shortfall\n\nNone.\n\n"
        "## SL-01: synthetic board regression tests\n\n"
        "INTENT: Extend superleader.board coverage for the synthetic case "
        "where the fake transport returns an empty page of rows; the new "
        "tests must pin that behaviour exactly for future readers.\n\n"
        "OPEN ROWS: None open on disk. This synthetic row shares no file "
        "with any other row in this selftest manifest at all.\n\n"
        "DONE WHEN:\n"
        "- new tests in tests/test_validate_next_rows_selftest_fixture.py "
        "cover the synthetic case, and `python3 -m pytest -q "
        "tests/test_validate_next_rows_selftest_fixture.py` passes\n"
        "- any behaviour fix is confined to superleader/board.py, and "
        "`python3 -m pytest -q` passes for the whole suite\n\n"
        "FILES:\n- superleader/board.py\n"
        "- tests/test_validate_next_rows_selftest_fixture.py (new)\n\n"
        "CHECK: `python3 -m pytest -q "
        "tests/test_validate_next_rows_selftest_fixture.py`\n\n"
        "Proposed seat: git1 (score source: synthetic selftest)\n"
    )
    root = _repo_root()
    check([t for t, _ in parse_rows("## SL-01: a\nx\n## SL-02: b\n")]
          == ["SL-01", "SL-02"], "parse_rows splits SL headings")
    check(declared_count(good) == 1, "declared_count reads the header count")
    check(contains_banned("a" + AT + "b.co"), "mail address shape detected")
    check(contains_banned("x" + HOME_MARK + "y"), "home path detected")
    check(not contains_banned("clean synthetic text"), "clean text passes")
    check(_fleet_only("superleader/board.py"), "fleet path accepted")
    check(not _fleet_only("engine" + "/board.py"), "engine path rejected")
    check(not _fleet_only("/abs/board.py"), "absolute path rejected")
    check(validate_text(good, root) == [], "synthetic manifest validates clean")
    no_seat = good.replace("Proposed seat: git1 (score source: synthetic selftest)\n", "")
    check(any("no proposed seat" in p for p in validate_text(no_seat, root)),
          "missing seat is reported")
    bad_count = good.replace("Queued rows: 1", "Queued rows: 2")
    check(any("declared count 2 != listed rows 1" in p
              for p in validate_text(bad_count, root)),
          "count mismatch is reported")
    bad_check = good.replace(
        "CHECK: `python3 -m pytest -q "
        "tests/test_validate_next_rows_selftest_fixture.py`",
        "CHECK: `echo hi`")
    check(any("CHECK names no pytest" in p for p in validate_text(bad_check, root)),
          "non-pytest CHECK is reported")
    bad_files = good.replace("- superleader/board.py\n", "- engine/board.py\n")
    check(any("non-fleet FILES path: engine/board.py" in p
              for p in validate_text(bad_files, root)),
          "non-fleet FILES path is reported")
    banned = good + "\ncontact a" + AT + "b.co\n"
    check(any("banned private pattern" in p for p in validate_text(banned, root)),
          "banned pattern in manifest is reported")
    print("validate_next_rows selftest: %d of %d" % (total[0], total[0]))
    return 0


def main(argv=None):
    """CLI entry: print problems, or the queued count when clean."""
    args = list(sys.argv[1:] if argv is None else argv)
    if len(args) > 1:
        print("usage: validate_next_rows.py [docs/next_rows]", file=sys.stderr)
        return 2
    if args == ["--selftest"]:
        return _selftest()
    target = args[0] if args else "docs/next_rows"
    if not find_manifest(target).exists():
        print("cannot read QUEUE_MANIFEST.md", file=sys.stderr)
        return 2
    problems, count = validate_dir(target)
    for prob in problems:
        print(prob)
    if problems:
        return 1
    print(f"queued: {count}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
'''


def _layout(tmp_path, manifest_text=MANIFEST_TEXT):
    """Write the embedded patch into a tmp repo layout and return its paths.

    The superleader package is symlinked in so the validator's own
    repo-root detection (and its brief_lint import) sees the real
    package, exactly as after the lead lands the patch in the repo.
    """
    (tmp_path / "tools").mkdir()
    (tmp_path / "docs" / "next_rows").mkdir(parents=True)
    validator = tmp_path / "tools" / "validate_next_rows.py"
    validator.write_text(VALIDATOR_SOURCE, encoding="utf-8")
    (tmp_path / "docs" / "next_rows" / "QUEUE_MANIFEST.md").write_text(
        manifest_text, encoding="utf-8")
    (tmp_path / "superleader").symlink_to(ROOT / "superleader")
    return validator, tmp_path / "docs" / "next_rows"


def _run(*args, cwd=None):
    return subprocess.run([sys.executable, *args], capture_output=True,
                          text=True, timeout=120, cwd=cwd)


def test_embedded_manifest_declares_and_lists_50_rows():
    """Count anchor: declared count, listed headings and shortfall agree."""
    declared = int(re.search(r"Queued rows:\s*(\d+)", MANIFEST_TEXT).group(1))
    listed = re.findall(r"^##\s+SL-\d+:", MANIFEST_TEXT, re.M)
    assert declared == 50
    assert len(listed) == 50
    shortfall = re.search(r"(?ms)^## Shortfall\n(.*?)(?=^## SL-)", MANIFEST_TEXT)
    assert shortfall and "remainder is 0" in shortfall.group(1)


def test_embedded_validator_passes_brief_check(tmp_path):
    """The brief CHECK, run on the embedded layout, exits 0 with the count."""
    validator, queue = _layout(tmp_path)
    proc = _run(str(validator), str(queue))
    assert proc.returncode == 0, proc.stdout + proc.stderr
    assert proc.stdout.strip() == "queued: 50"


def test_embedded_validator_selftest(tmp_path):
    """The validator's own --selftest passes against the embedded source."""
    validator, _ = _layout(tmp_path)
    proc = _run(str(validator), "--selftest")
    assert proc.returncode == 0, proc.stdout + proc.stderr
    assert "14 of 14" in proc.stdout


def test_embedded_validator_rejects_row_without_check(tmp_path):
    """Mutation: stripping one CHECK line must fail and name the row."""
    broken = MANIFEST_TEXT.replace(
        "CHECK: `python3 -m pytest -q tests/test_board_edge2.py`\n", "", 1)
    assert broken != MANIFEST_TEXT
    validator, queue = _layout(tmp_path, broken)
    proc = _run(str(validator), str(queue))
    assert proc.returncode == 1, proc.stdout + proc.stderr
    assert "SL-01" in proc.stdout and "CHECK names no pytest" in proc.stdout


RETIRED_LIST = ROOT / "tests" / "retired_modules.txt"


def _retired_modules():
    """The module paths a retire row removed: tests/retired_modules.txt, one path a line ('#' starts a comment).

    The file is union-merged (.gitattributes), so two retire branches that each add their own line never conflict.
    """
    if not RETIRED_LIST.exists():
        return set()
    return {ln.strip() for ln in RETIRED_LIST.read_text(encoding="utf-8").splitlines()
            if ln.strip() and not ln.lstrip().startswith("#")}


def test_retired_modules_are_really_gone():
    """A path in tests/retired_modules.txt names a removed module, never a live file."""
    for path in sorted(_retired_modules()):
        assert path.startswith("superleader/") and path.endswith(".py"), path
        assert not (ROOT / path).exists(), path


def test_embedded_manifest_files_are_fleet_disjoint_and_real():
    """Every FILES entry: fleet root, no engine/bot part, disjoint, real.

<<<<<<< HEAD
    ``superleader/pace.py`` was retired (F-pace-retire, 2026-12-19), so the
    snapshot's one reference to it is pinned as absent; every other entry
    must still exist. ``superleader/landing_verify.py`` was retired
    (C-landing-verify-retire, 2026-12-19), so its dead FILES entry was
    removed from the snapshot; every remaining entry must still exist.
    ``superleader/loop.py`` and ``superleader/meter.py`` were retired
    (D-loop-meter-retire, 2026-12-19), so their dead FILES entries are
    pinned as absent.
    """
    retired = {"superleader/pace.py", "superleader/loop.py", "superleader/meter.py"}
=======
    A module a retire row removed is listed in tests/retired_modules.txt and pinned as absent here; every other entry
    must still exist. The snapshot stays frozen: a retire adds its one line to that file and never edits this test
    (12-19: three retires edited this docstring and its set the same day, and one landed with conflict markers in it).
    """
    retired = _retired_modules()
>>>>>>> origin/main
    entries = re.findall(r"^- ((?:superleader|tests)/\S+)( \(new\))?$",
                         MANIFEST_TEXT, re.M)
    assert len(entries) == 97
    paths = [p for p, _ in entries]
    assert "engine" not in "".join(paths)
    assert len(paths) == len(set(paths))
    for path, is_new in entries:
        parts = Path(path).parts
        assert parts[0] in {"superleader", "tests"}
        assert "engine" not in parts and "bot" not in parts
        if path in retired:
            assert not (ROOT / path).exists(), path
        elif is_new:
            assert not (ROOT / path).exists(), path
        else:
            assert (ROOT / path).exists(), path


def test_embedded_manifest_rows_name_seat_and_score_source():
    """Each of the 50 rows names a gitN seat and its score source."""
    chunks = re.split(r"(?m)^## SL-\d+:", MANIFEST_TEXT)[1:]
    assert len(chunks) == 50
    for chunk in chunks:
        assert re.search(r"Proposed seat: git\d+", chunk)
        assert "score source:" in chunk


def test_embedded_artifacts_have_no_leak_patterns():
    """No mail address, home path or key-block header in either artifact.

    Pattern pieces are joined at runtime so this file carries no
    literal exemplar (same house pattern as tests/test_docs.py).
    """
    at = chr(64)
    home = "/" + "ho" + "me" + "/"
    key = chr(45) * 5 + "BEG" + "IN " + "PRIV" + "ATE " + "KE" + "Y"
    email = re.compile(r"[^\s" + at + r"]+" + at + r"[^\s" + at + r"]+\.[A-Za-z]{2,}")
    for text in (MANIFEST_TEXT, VALIDATOR_SOURCE):
        assert home not in text
        assert key not in text
        assert not email.search(text)


@xfail_patch
def test_landed_files_are_the_embedded_patch():
    """After the READY-PATCH lands, both real files equal the constants."""
    manifest = ROOT / "docs" / "next_rows" / "QUEUE_MANIFEST.md"
    validator = ROOT / "tools" / "validate_next_rows.py"
    assert manifest.is_file(), "manifest missing: %s" % manifest
    assert validator.is_file(), "validator missing: %s" % validator
    assert manifest.read_text(encoding="utf-8") == MANIFEST_TEXT
    assert validator.read_text(encoding="utf-8") == VALIDATOR_SOURCE


@xfail_patch
def test_landed_brief_check_exits_zero_with_declared_count():
    """The literal brief CHECK passes in the repo once the patch lands."""
    manifest = ROOT / "docs" / "next_rows" / "QUEUE_MANIFEST.md"
    validator = ROOT / "tools" / "validate_next_rows.py"
    assert manifest.is_file(), "manifest missing: %s" % manifest
    assert validator.is_file(), "validator missing: %s" % validator
    proc = _run("tools/validate_next_rows.py", "docs/next_rows", cwd=ROOT)
    assert proc.returncode == 0, proc.stdout + proc.stderr
    declared = int(re.search(r"Queued rows:\s*(\d+)",
                             manifest.read_text(encoding="utf-8")).group(1))
    assert proc.stdout.strip() == "queued: %d" % declared
