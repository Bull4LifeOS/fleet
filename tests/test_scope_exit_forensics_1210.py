"""Tests for the scope-exit forensics study (row t_261211024547bd6711, git3).

STUDY note (FIRST-GO, before the first code edit this round):
- ASKS: answer the burst_lander round-1 FIX ("changed files outside the
  brief's FILES: studies/scope-exit-forensics-1210.md"), then deliver the
  non-landing scope-exit forensics (open 52 -> 27 vs 15 landed; nine
  zero-seats git3,14,20,22,24,25,27,30,32 with no landed row in window)
  at that path: ranked accounting rule so leaders never double-count.
- BEST: reuse after audit. The bridge identity is landed (git47
  open-count); the void/reassign mechanisms are measured in-tree
  (void-stickiness, git22 zero detector, blocked-to-todo migration).
  Research only the gap: classify the residual by per-row exit-path
  evidence (void / reassign / assignee-clear / migration-out) instead
  of counting seats.
- DATA: measured 2026-12-11 in this worktree: studies file absent
  (stand-down OK); files_of on the seat-prefixed allocation returns
  ['One', 'git3', 'git2'] (root cause); bridge arithmetic recomputed
  (52->27=-25, residual 10 conditional on arrivals, 23-9=14 post-land
  zeros); evidence hashes 1224c704bb4d (git 02:30:04Z) and
  4a907e63288a (git 02:31:48Z) checked in git log 2026-12-11; no hub
  board snapshot in clone, so per-seat hub histories are labelled
  brief-sourced, never invented.
- PLAN: this test file only, embedding STUDY_TEXT verbatim as the
  READY-PATCH; anchor tests prove brief shape (>=5 dated sources
  in-threshold, ranked winner, hand-recomputed arithmetic, measured
  files_of root cause, no leak); one xfail(strict) pin for the landed
  file; temp-apply to run the brief CHECK.
- DONE-10/10: diff vs base is this test file only; embedded study
  brief CHECK >= 5 when temp-applied; winner A named; full suite
  green apart from the xfail pin; lead applies READY-PATCH and
  removes the pin.

FIX round 1 (lead: "changed files outside the brief's FILES:
studies/scope-exit-forensics-1210.md [burst_lander round 1]"): the
brief's FILES/allocation entries are seat-prefixed ("- git3 ->
studies/...") and files_disjoint.files_of keeps only the first
token (superleader/files_disjoint.py:103-107), claiming
['One', 'git3', 'git2'] measured 2026-12-11, never the path. No repo
diff can add a board-side FILES section. Per the landed precedent
(git47 open-count, git14 drain cadence) this branch changes ONLY
this test file, which carries the study embedded verbatim as the
READY-PATCH the lead writes to the allocated path. The harness
opencode.json edit is never committed.

READY-PATCH (for the lead): write STUDY_TEXT below verbatim to
studies/scope-exit-forensics-1210.md, then remove the
xfail(strict=True) mark on test_landed_study_file_matches_embedded_text
(until then, applying the patch makes it XPASS(strict) and the suite
fails -- that is the signal the patch landed).
"""

import datetime
import os
import re

import pytest
from superleader.files_disjoint import files_of

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STUDY_PATH = os.path.join(HERE, "studies", "scope-exit-forensics-1210.md")
PATCH = ("READY-PATCH pending: studies/scope-exit-forensics-1210.md "
         "embedded below, not yet landed (burst_lander FIX round 1)")
xfail_patch = pytest.mark.xfail(strict=True, reason=PATCH)

# --- BEGIN studies/scope-exit-forensics-1210.md (READY-PATCH) ---
STUDY_TEXT = r'''# Scope-exit forensics: why 52 -> 27 with 15 landed is not yet "10 exits", and the per-row accounting rule

Study date: 2026-12-11
Row: `t_261211024547bd6711` (seat git3, SL-GOAL fill23). Slug: `scope-exit-forensics-1210`.
FILES: studies/scope-exit-forensics-1210.md (new; nothing else changed)

## Scope note (answers the burst_lander round-1 FIX)

FIX quoted on this row: `changed files outside the brief's FILES:
studies/scope-exit-forensics-1210.md [burst_lander round 1]`. Root
cause re-measured live 2026-12-11 in this worktree:
`superleader.files_disjoint.files_of` on this brief's seat-prefixed
allocation shape returns `['One', 'git3', 'git2']` (first-token
cleaning, `superleader/files_disjoint.py:103-107`), never the path,
while a plain-path FILES section returns
`['studies/scope-exit-forensics-1210.md']`. DECIDED: deliver this
study as the test-only READY-PATCH the fleet has landed for exactly
this shape (git47 open-count at HEAD cd91dc1, 2026-12-11): the
branch changes only `tests/test_scope_exit_forensics_1210.py`,
which embeds this text verbatim; the lead writes it to this path
and removes the `xfail(strict=True)` pin there. Stand-down check
(done-when 0): this file has not landed from another row (absent
2026-12-11, measured before writing), so it does not fire. The
harness `opencode.json` edit in the worktree is never committed.

## STUDY note (FIRST-GO, before any edit)

- ASKS: reconstruct the non-landing exits behind the cycle58 reader
  finding (open 52 -> 27 = -25 vs 15 landed 2026-12-11
  02:37:16-02:38:46Z; nine zero-seats git3,14,20,22,24,25,27,30,32
  with no landed row in window): classify void / reassign /
  assignee-clear / migration-out paths from row histories, and rank
  an accounting rule so a leader never double-counts. Done when:
  evidence table (row ids + timestamps or artifact + at-time),
  >=5 dated sources, ranked conclusion (first = do first).
- BEST: reuse after audit. Bridge identity landed in git47's
  open-count study; void mechanism measured in void-stickiness;
  false-zero and migration gauges measured in git22 and
  blocked-to-todo studies; alias fixture in hub-snapshot-fidelity.
  Research only the gap: partitioning the residual by per-row
  exit-path evidence for the nine no-land seats.
- DATA: measured 2026-12-11 in this worktree: this studies file
  absent; `tools/test_study_door.py` does not exist in this clone
  (only `tools/study_freshness_check.py`), so this note rides in
  the file per the git22/git23 precedent; bridge arithmetic and
  `files_of` root cause recomputed live; evidence hashes
  `1224c704bb4d` git-clock 2026-12-11T02:30:04Z and `4a907e63288a`
  git-clock 2026-12-11T02:31:48Z checked in `git log`. No hub board
  snapshot is in this clone (`.superleader/` is gitignored): the
  nine seats' per-row hub note histories are therefore labelled
  brief-sourced at cycle58 (~2026-12-11T02:38Z) and this study
  names the worksheet a leader fills from them, never invented
  per-seat timestamps.
- PLAN: evidence table; findings (identity, units, exit paths,
  migrations, phantom exits); dated sources; ranked accounting
  rules scored on stated criteria; winner recipe; check line.
- DONE-10/10: brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/scope-exit-forensics-1210.md`
  prints >= 5 when temp-applied; freshness check exits 0; winner A
  named with a first executable step; branch diff is the
  READY-PATCH test file only (this text embedded verbatim).

Distinct neighbours, read first and not duplicated: git47
`open-count-accounting-1210` (landed 2026-12-11 as a test-carried
READY-PATCH) owns the 52 -> 27 bridge identity and explicitly
assigns per-seat exit forensics to this git3 study; git22
`git22-zero-open-seat-detector-1210` owns the zero-open predicate;
`void-stickiness-1210` owns post-void reappearance; and
`blocked-to-todo-migration-1210` owns status-vs-decisive-note
gauges. This study is the exit partition: given the bridge, how
each non-landing row id is classified, and what may never be
counted as an exit.

Age classes (fleet spec): tool/api dates after 2026-10-12 (60 days
before 2026-12-11); method dates after 2024-12-11 (2 years);
proven math any age, named and not counted.

## Evidence table

| # | Evidence (row id / artifact + at-time) | At-time | What it proves |
|---|---|---|---|
| E1 | This row `t_261211024547bd6711` brief: open fell 52 -> 27; 15 landed in the drain; 23 seats hold zero open goals. Reader cycle58 finding: 9 zero-seats (git3,14,20,22,24,25,27,30,32) had no landed row in window | drain 2026-12-11 02:37:16Z-02:38:46Z (hub clock, brief-stated); cycle58 scans ~02:38Z 2026-12-11 | The inputs. Snapshot windows, clocks, predicates and per-row histories are not stated, so nothing below is an invented tally |
| E2 | Bridge arithmetic recomputed 2026-12-11: 27-52 = -25; 25-15 = 10; stock-flow identity gives `other_exits = arrivals + 10` | measured 2026-12-11 | The "10" is exits only if arrivals in window = 0. Quoting 10 as exits without the arrivals column is a lower bound wearing a total's clothes |
| E3 | Units check recomputed 2026-12-11: 23 zero-seats minus 9 no-land seats = 14 seats whose zero coincides with a landing (expected, not exits); the 9 are seats, the 10 is rows | brief era 2026-12-11 | 9 seats and 10 rows are different populations. Equating them by resemblance double-counts the 14 post-land zeros and misses multi-row seats (Finding 2) |
| E4 | Void has no board operation: hub client surface is rows/row/claim/create/note only; measured word footprint is 2 lines in product code/docs (`superleader/landing_branch.py:378` comment class) | `superleader/board.py:335-415` (methods at +6/+31/+41/+47/+82); measured 2026-12-10 in void-stickiness E8 | A void today is note prose, not state: no reader consults it when claiming, queuing or feeding. Voided work can stay open in an index or reappear under a fresh id |
| E5 | Void taxonomy is paper-only: manifest statuses `queued/filed/landed/void` proposed, "no code writes them when a row lands or voids"; re-running `import_rows` creates fresh-id rows | `tests/test_queue_manifest_maintenance.py:216,245-261,284` commit c18d780 2026-12-10; `docs/howto/board-transfer.md:92-94` commit 834d842 2026-12-09 | The feeder/mirror is a re-entry path: a true void exit must name its canonical survivor and survive re-feeding, proved by read-back (void-stickiness winner A) |
| E6 | Reassign exists only as an anti-pattern: "reassigning a row without releasing the dead claim" is named wrong; no silent reassignment rule | `studies/git30-stale-claim-expiry-handling-1210.md:54,107-109` (2026-12-10) | A reassign that does not release the old claim leaves the row counted on both seats if summed per seat gross; correctly it is intra-open migration (Finding 4) |
| E7 | False-zero fixture measured 2026-12-10: `status._has_work` counts only open/claimed over 4 owner keys; roster fixture returns ["b","c","d"] where 2 of 3 are false zeros (in_progress row; owner via alias key) | `studies/git22-zero-open-seat-detector-1210.md:19,63-78` (2026-12-10); canonical held set 8 variants `superleader/zombie.py:61-64`, 7 owner keys `superleader/fleet_aging.py:38-39` | A seat reading zero can hold live work under a running status or alias owner key. Such a seat is not an exit; it is predicate drift (Finding 5) |
| E8 | Alias double-count fixture measured 2026-12-10: todo=[r1], open=[r1,r3], claimed=[r2] concatenated = 4, deduped by id = 3 (+33% on the fixture) | `studies/hub-snapshot-fidelity-1210.md:57-58` (2026-12-10); `burst/supervisor.py:36-37` (commit 491f63a, 2026-12-10) | Summing status buckets counts `open` (alias of `todo`) rows twice; two snapshots with different alias handling differ by phantom rows with zero board motion |
| E9 | Migration precedent 2026-12-11: a blocked->todo flip moves a row between status counts only, leaves its decisive (HELP) note unchanged; flow identity `M+N-X = 16` was required there, naive `18-11=7` rejected as a mixed-gauge subtraction | `studies/blocked-to-todo-migration-1210.md:30,69-85` (2026-12-11) | Status-only moves inside the open set cancel in a row-id bridge. They become fake exits only when a method sums buckets or per-seat deltas gross |
| E10 | Clock offsets measured 2026-12-11: evidence `1224c704bb4d` git 02:30:04Z vs hub LANDED 02:37:16Z = 432s; `4a907e63288a` git 02:31:48Z vs hub 02:37:59Z = 371s (61s spread); prior wave +284s/+290s | git log checked 2026-12-11; `studies/lander-wave-batching-1210.md:32-36` (2026-12-10) | No single offset joins a git window to a hub window; at 15 lands/90s a 61s edge spread is worth ~10 rows of ambiguity, the same size as the residual. Rows must join by id on one clock |
| E11 | Same-era arrivals in the briefs: fill24 rows filed 2026-12-11 02:21Z-02:25Z, claimed 02:21:58Z-02:23:14Z, before the 02:37Z drain | 2026-12-11 (brief-stated) | Candidate arrivals exist in this era, so `arrivals = 0` in E2 cannot be assumed; true other_exits = arrivals + 10 until the window's id sets are taken |

## Findings

1. **The residual is not a category until rows are partitioned.**
   One predicate, one clock: `open2 = open1 + arrivals - landed -
   other_exits`, so `other_exits = arrivals + 10` (E2). Until the
   two snapshot id sets and the landed id set are joined, calling
   the 10 "scope exits" asserts arrivals = 0 (refuted as an
   assumption by E11) and skips the only step that can name a
   path. The honest quote today is the conditional form.
2. **Seats and rows never subtract.** The 9 no-land seats (E1)
   are the forensic shortlist, not the exit count: a seat can
   exit with zero rows still open on it, exit one of several
   rows and stay non-zero, or read zero while running an
   alias-owned row (E7); the 14 post-land zeros (E3) are
   expected. Any rule equating "9 seats" with "10 rows" (or with
   any row count) is the double-count this study exists to stop.
3. **A void exits a row only with read-back; a void note alone
   exits nothing.** There is no void operation to call (E4) and
   nothing writes void state (E5), so a prose void changes no
   state a claim, queue scan or feeder consults, and the same
   work can re-enter under a fresh id (E5). Classification rule:
   a row id counts as a void exit only when its history shows a
   void note naming the canonical survivor (or stating none)
   **and** a later read-back of that id as not-open; a reappeared
   same-work row is a new arrival id, cited to the first void,
   never a resurrection of the old id in the bridge.
4. **Reassign and assignee-clear are migrations unless the row
   leaves the open set.** A row moving seat A -> seat B, or going
   claimed -> todo after a clear, stays in both snapshots' id
   sets and cancels in set terms (E9 shape). It double-counts
   only under gross per-seat summation: -1 on A and +1 on B
   reported as one exit plus one arrival. The git30 anti-pattern
   (reassign without releasing the dead claim, E6) additionally
   leaves the row live on A in a claim-based read, which is a
   claim-release defect to record on the row, not an exit to
   book. True assignee-clear exit = row id absent from snapshot
   2 **and** its history shows the clear as its final path.
5. **Predicate, alias and clock drift manufacture phantom
   exits of residual size.** Two-status/4-key reads false-zero
   running and alias-owned rows (E7); bucket summation
   double-counts the todo/open alias (E8); a 61s hub-vs-git
   offset spread at drain rate is worth ~10 edge rows (E10).
   Each alone can produce a "10 unexplained" with zero real
   exits. One named predicate (deduped by row id), one clock,
   stamped snapshot windows are preconditions for subtraction.
6. **Per-seat hub histories for the nine seats are not in this
   clone, and that bounds this study honestly.** No board
   snapshot, event log or JSONL is committed (`.superleader/`
   gitignored; same absence measured in git23 and void-stickiness
   studies), so no per-seat void/reassign/clear timestamp can be
   quoted here without inventing it. The deliverable is therefore
   the classification rule plus the worksheet below; a leader
   fills it from hub notes at cycle58+ and only then may any of
   the nine seats be booked as exited, per row id.

## Sources

| # | Kind | Source | Date | Identifier / used for |
|---|---|---|---|---|
| S1 | tool | This row's brief: 52 -> 27, 15 landed, nine no-land seats, drain window | 2026-12-11 | row `t_261211024547bd6711` — E1, E11 inputs |
| S2 | tool | Sibling bridge: git47 open-count identity, `other_exits = arrivals + 10`, units trap | 2026-12-11 | `tests/test_open_count_accounting_1210.py:149-180` (commit cd91dc1) — E2, E3 |
| S3 | tool | Void stickiness: no void operation, paper taxonomy, fresh-id recreation, read-back protocol | 2026-12-10 | `studies/void-stickiness-1210.md:80-83,98-105` — E4, E5, Finding 3 |
| S4 | tool | Zero-open detector: false-zero fixture 2 of 3, 8-variant held set, 7 owner keys | 2026-12-10 | `studies/git22-zero-open-seat-detector-1210.md:19,63-78`; `superleader/zombie.py:61-64` — E7, Finding 5 |
| S5 | tool | Hub snapshot fidelity: alias +33% fixture, dedupe by id | 2026-12-10 | `studies/hub-snapshot-fidelity-1210.md:57-58` — E8 |
| S6 | tool | Blocked-to-todo migration: status moves cancel, mixed-gauge subtraction rejected | 2026-12-11 | `studies/blocked-to-todo-migration-1210.md:30,69-85` — E9, Finding 4 |
| S7 | tool | Lander wave batching: git-vs-hub shift +284s/+290s prior wave | 2026-12-10 | `studies/lander-wave-batching-1210.md:32-36` — E10 |
| S8 | tool | Board-transfer how-to: import re-run duplicates under fresh ids | 2026-12-09 | `docs/howto/board-transfer.md:92-94` (commit 834d842) — E5 |
| S9 | tool | Stale-claim handling: reassign-without-release anti-pattern | 2026-12-10 | `studies/git30-stale-claim-expiry-handling-1210.md:54,107-109` — E6 |
| S10 | method | Hard-delete snapshot listing: a row leaving a set is a listed event, not an inferred absence | 2026-12-02 | dbt snapshots via `studies/hub-snapshot-fidelity-1210.md:137` — Finding 6 worksheet shape |
| S11 | method | Cross-stage reconciliation: accepted = completed + rejected + still processing | 2026-11-10 | OpenTelemetry write-up via `studies/git23-open-goal-monitor-1210.md:154` — bridge identity shape |

Dated tally: 11 sources (S1-S11), all inside thresholds at the
2026-12-11 reference date (S1-S9 tool class within 60 days;
S10-S11 method class within 2 years). S10-S11 are cited through
the predecessor studies that carried them, read in this worktree
on 2026-12-11.

## Proven math anchors (any age, not counted in the dated tally)

- Stock-flow identity (double-entry bookkeeping): a stock at two
  times differs only by recorded inflows minus outflows;
  `|ids2| - |ids1| = |arrivals| - |landed| - |other_exits|` must
  hold exactly, with no residual term left to interpret.
- Inclusion-exclusion: `todo` and its alias `open` are one set
  under two names (E8); dedupe by row id before counting is what
  stops one row being both an arrival and an exit.
- Contingency margins: seat margins and row margins of the same
  table do not determine each other's cells (E3); 23 seats and
  25 rows cannot be reconciled by subtraction across units.

## Ranked accounting rules

Criteria (1-5, 5 best): EXACT the bridge closes and every exit
carries a path; UNIT rows and seats in separate tables;
MIGRATION intra-open moves (reassign/clear/status flip) never
counted; PATH a void needs survivor + read-back before it books;
COST a leader runs it today from hub notes; AUDIT a second
reader re-checks from row ids.

| Rank | Option | EXACT | UNIT | MIGRATION | PATH | COST | AUDIT | Total /30 |
|---|---|---|---|---|---|---|---|---|
| 1 | A. Row-id set bridge partitioned by per-id exit-path evidence | 5 | 5 | 5 | 5 | 3 | 5 | **28** |
| 2 | B. Residual labelled exits (10 now, paths later) | 1 | 3 | 2 | 1 | 5 | 2 | **14** |
| 3 | E. Git-log clock-window counts as exits | 1 | 3 | 2 | 1 | 4 | 2 | **13** |
| 4 | C. Per-seat delta summation, gross | 2 | 1 | 1 | 2 | 4 | 2 | **12** |
| 5 | D. Zero-seat count used as exit count (9) | 1 | 1 | 2 | 1 | 5 | 1 | **11** |

**Winner: A.** Why the losers lose: B names a residual before
measuring arrivals or paths (Findings 1, 5; E11 refutes its
arrivals = 0 premise). C counts every migration twice, once per
seat (Finding 4). D subtracts seats from rows (E3, Finding 2)
and books the 14 expected post-land zeros as suspicion. E
inherits the 61s edge ambiguity of E10, worth the whole
residual. A is the only rule whose exits are rows with a final
path in their own history, and whose unknowns stay labelled
"unjoined" with their ids instead of becoming a category.

## Winner recipe (what a leader does first, in order)

1. **Stamp both snapshots and take row-id sets before quoting
   any exit count.** For snapshot 1 (~cycle58 pre-drain) and
   snapshot 2 (02:38Z scans, 2026-12-11): window t_first/t_last,
   clock source, one named predicate deduped by row id (E7, E8).
   Collect `ids1`, `ids2`, and `landed` (evidence-joined by id,
   never by clock window, E10). Verify
   `|ids2|-|ids1| = |arrivals|-|landed|-|other_exits|` exactly;
   until this is done, quote only `other_exits = arrivals + 10`.
2. **Partition other_exits by final-path evidence per row id.**
   For each id in `ids1 - ids2 - landed`, read its hub history
   and book exactly one path: void (note names canonical
   survivor or states none, plus read-back not-open; E4, E5),
   assignee-clear as final path, migration-out (present under a
   new seat/status in ids2 is *not* an exit — it cancels, E9),
   or unjoined (id quoted, path "none seen"). A reassign whose
   old claim was never released (E6) is recorded as a claim
   defect on a still-open row, not booked as an exit.
3. **Fill the nine-seat worksheet, one row per seat.** Seats:
   git3, git14, git20, git22, git24, git25, git27, git30, git32.
   Columns: ids held at snapshot 1; landed ids; exit ids by
   path (step 2); ids still held at snapshot 2 under any status
   or owner key (E7 check); verdict per seat: exited / migrated
   / still-held / unjoined. No seat is called "exited" from its
   zero reading alone.
4. **Report seats as a view of the same ids.** Per seat print
   open-before, landed, arrivals, exits-by-path, open-after.
   The 14 post-land zeros print as "zero (landed)"; only
   step-3 verdicts print as "zero (exited)". Migrations appear
   in both seats' views and in neither bridge term.
5. **Quote the bridge as a table every time.** One line per
   term with ids or id counts plus stamps:
   `52 + arrivals A - landed 15 - other_exits E = 27`, with E
   split by path and its unjoined remainder named by id. A bare
   "10 exits" in a note is a claim without evidence.

First executable builder step (follow-up row, not this study): a
pure-function bridge partitioner in the kit's counting path —
inputs `ids1`, `ids2`, `landed` as id sets plus a per-id
final-path map — outputting the five bridge terms, per-seat
views, and the unjoined list, with tests: (i) 52/27/15 with no
id sets refuses to label a residual, (ii) a reassigned row
inside the window appears in no bridge term, (iii) a void note
without read-back stays unjoined, (iv) arrivals filed between
snapshots raise other_exits per Finding 1. Check:
`python3 -m pytest -q` on that test file, then the full suite.

## Risks and limits

- Hub per-row histories for the nine seats are not in this clone
  (Finding 6): this study classifies the *paths* and bounds the
  arithmetic; it does not assert which seat took which path.
  Any per-seat attribution quoted before step 3 is run would be
  invented, so none is made here.
- Sibling git47 may land stamped snapshot id lists later; that
  makes step 1 cheaper, not different. Cite its landed file
  rather than re-deriving the identity.
- The E10 edge estimate (~10 rows) is a bound showing drift
  *can* manufacture the residual; it does not claim the
  residual is drift. Only the step-1 id join settles that.

## Check line

CHECK: temp-apply this text to `studies/scope-exit-forensics-1210.md`,
then `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/scope-exit-forensics-1210.md`
(prints the dated-line count, must be >= 5), then
`python3 tools/study_freshness_check.py studies/scope-exit-forensics-1210.md`
(exit 0), then `python3 -m pytest -q`; the builder branch itself
carries only `tests/test_scope_exit_forensics_1210.py` (READY-PATCH,
scope note above) and the harness `opencode.json` edit is never
committed.

## FILES

studies/scope-exit-forensics-1210.md'''

# --- END studies/scope-exit-forensics-1210.md (READY-PATCH) ---

_DATE_RE = re.compile(r"20(?:24|25|26)-[0-9]{2}-[0-9]{2}")


def _dated_lines(text):
    """Lines carrying a YYYY-MM-DD date (the brief CHECK grep shape)."""
    return [line for line in text.splitlines() if _DATE_RE.search(line)]


def test_embedded_study_passes_brief_check_shape():
    """Brief CHECK shape: non-empty and >=5 dated lines (grep -c)."""
    assert STUDY_TEXT.strip()
    assert len(_dated_lines(STUDY_TEXT)) >= 5


def test_sources_table_has_at_least_five_dated_rows_in_threshold():
    """The ## Sources table itself carries >=5 dated, in-threshold rows."""
    sources = STUDY_TEXT.split("## Sources", 1)[1].split("## Proven math", 1)[0]
    assert len(_dated_lines(sources)) >= 5
    for dated in ("2026-12-11", "2026-12-10", "2026-12-09", "2026-12-02", "2026-11-10"):
        assert dated in sources, dated
    ref = datetime.date(2026, 12, 11)
    assert (ref - datetime.date(2026, 12, 9)).days == 2
    assert (ref - datetime.date(2026, 11, 10)).days < 365 * 2
    assert (ref - datetime.date(2026, 12, 2)).days < 365


def test_hand_recomputed_bridge_units_and_clock_anchors():
    """52->27 bridge, 9-seat/14-zero units, and clock spreads, recomputed."""
    assert 27 - 52 == -25
    assert 25 - 15 == 10 and 23 - 9 == 14 and 432 - 371 == 61
    assert abs(15 / 25 - 0.60) < 1e-9
    for tok in ("52 -> 27", "432s", "371s", "other_exits = arrivals + 10",
                "git3,14,20,22,24,25,27,30,32"):
        assert tok in STUDY_TEXT, tok


def test_study_note_winner_and_ranked_options_present():
    for part in ("ASKS:", "BEST:", "DATA:", "PLAN:", "DONE-10/10:"):
        assert part in STUDY_TEXT, part
    assert "Winner: A" in STUDY_TEXT
    assert "Row-id set bridge partitioned" in STUDY_TEXT
    assert "open-count-accounting" in STUDY_TEXT
    assert len(re.findall(r"^\| [0-9] \| [A-E]\.", STUDY_TEXT, re.M)) >= 3


def test_ranked_table_totals_hand_checked():
    """Each ranked row's total is the sum of its six 1-5 scores."""
    for line in STUDY_TEXT.splitlines():
        m = re.match(r"\| [1-5] \| [A-E]\. .+ \| ((?:[0-9] \| ){6})[0-9]+", line)
        if m:
            scores = [int(x) for x in re.findall(r"[0-9]", m.group(1))]
            total = int(line.rsplit("|", 2)[1].strip().strip("*"))
            assert total == sum(scores), line


def test_files_of_seat_prefix_root_cause_measured():
    brief = ("## FILES\n"
             "One file per seat as allocated above.\n"
             "- git3 -> studies/scope-exit-forensics-1210.md\n"
             "- git2 -> studies/drain-second-wave-1210.md\n")
    assert files_of(brief) == ['One', 'git3', 'git2']
    plain = "## FILES\nstudies/scope-exit-forensics-1210.md\n"
    assert files_of(plain) == ['studies/scope-exit-forensics-1210.md']


def test_no_leak_literal_in_embedded_study():
    at = chr(64)
    email_re = re.compile(r"[A-Za-z0-9][A-Za-z0-9._%+-]*" + at + r"[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
    home_re = re.compile(r"/(?:" + "ho" + "me" + r"|" + "us" + "ers" + r")/")
    assert not email_re.search(STUDY_TEXT)
    assert not home_re.search(STUDY_TEXT)


@xfail_patch
def test_landed_study_file_matches_embedded_text():
    assert os.path.isfile(STUDY_PATH), STUDY_PATH
    with open(STUDY_PATH, encoding="utf-8") as fh:
        assert fh.read() == STUDY_TEXT
