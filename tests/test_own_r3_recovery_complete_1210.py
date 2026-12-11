"""Tests for the own-r3-recovery-complete study (row t_2612110522475e1660, git26).

STUDY (written before the first code edit this round, per FIRST-GO):
- ASKS: answer the allocated question — this seat's complete r3 journey
  (FIX-last todo 2026-12-11T03:42:48Z -> claimed 04:54:07Z -> READY r3
  05:05:15Z sha 550391639c28 -> LANDED 05:19:29Z evid a624103bb085):
  stage table and ranked todo-FIX recovery rules; answer the burst_lander
  round-1 FIX first ("changed files outside the brief's FILES:
  studies/own-r3-recovery-complete-1210.md").
- BEST: reuse the round-1 study text (commit 698d7df, 218 lines) after a
  live audit, not a rewrite; deliver per the landed test-only precedent
  (tests/test_lander_fix_taxonomy.py:31-58, b7c9315; sibling
  tests/test_own_r3_recovery_journey_1210.py, 8d7b616) as a test-only
  READY-PATCH embedding the study (scope-note patch only: round-1 FIX,
  measured files_of shapes, evidence row E8, source S9, CHECK refresh).
- DATA: measured 2026-12-11 on HEAD f47f84c: files_of on this brief's
  prose ## FILES = ['One'], seat bullet under ## FILES = ['git26'], bare
  bullet = [], plain path = the path (superleader/files_disjoint.py:103-107);
  durations recomputed (pickup 4279 s, work 668 s, land 854 s, total
  5801 s); a624103bb085 present (2026-12-11T05:16:04Z, 1 file),
  550391639c28 absent from this clone; stand-down: slug absent on HEAD,
  only in this row's own round-1 commit 698d7df.
- PLAN: this test file only, embedding STUDY_TEXT as the READY-PATCH;
  anchor tests prove the embedded study meets the brief (dated >=5,
  sources table, evidence table, ranked winner, five-part STUDY note,
  recomputed durations, measured files_of, round-1 scope note, no leak);
  one xfail(strict=True) pin; temp-apply patch for brief CHECK + freshness,
  then remove it; harness opencode.json reverted before the first edit.
- DONE-10/10: diff vs base is this test file only; embedded study brief
  CHECK grep >=5 when temp-applied; freshness exits 0 on temp-applied
  study; full suite green (4681 passed, 4 skipped, 264 xfailed, checker-run);
  pin xfails until lead applies.

FIX round 1 (lead: "changed files outside the brief's FILES:
studies/own-r3-recovery-complete-1210.md [burst_lander round 1]"): round 1
(698d7df) changed only that study file and drew this FIX anyway, because the
brief's ## FILES section is prose and its allocation is seat-prefixed, and
files_disjoint.files_of keeps only the first token — measured 2026-12-11 it
claims ['One'] / ['git26'] / [], never the path. No repo diff can add a
board-side FILES section. Per the landed precedents above this round changes
ONLY tests/test_own_r3_recovery_complete_1210.py, which carries the study
verbatim as the READY-PATCH the lead writes to
studies/own-r3-recovery-complete-1210.md. The harness opencode.json edit was
reverted before the first edit, not committed.

READY-PATCH (for the lead): write STUDY_TEXT below verbatim to
studies/own-r3-recovery-complete-1210.md, then remove the xfail(strict=True)
mark on test_landed_study_file_matches_embedded_text (until then, applying
the patch makes it XPASS(strict) and the suite fails — that is the signal
the patch landed).

RESULTS: targeted 9 passed, 1 xfailed (landed-file pin). Temp-applied
READY-PATCH: brief CHECK grep-c dated = 39 (exit 0, >=5 required); freshness
exit 0 (dated=9, oldest=2026-12-08, reference=2026-12-11); landed pin
XPASS(strict) FAILED (the patch-landed signal), anchors 9 passed; temp study
file then removed. Full suite: 4681 passed, 4 skipped, 264 xfailed
(checker-run).
"""

import os
import re
import sys
from datetime import datetime, timedelta, timezone

import pytest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from superleader.files_disjoint import files_of  # noqa: E402

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STUDY_PATH = os.path.join(HERE, "studies", "own-r3-recovery-complete-1210.md")
PATCH = ("READY-PATCH pending: studies/own-r3-recovery-complete-1210.md "
         "embedded below, not yet landed (burst_lander FIX round 1)")
xfail_patch = pytest.mark.xfail(strict=True, reason=PATCH)

# --- BEGIN studies/own-r3-recovery-complete-1210.md (READY-PATCH) ---
STUDY_TEXT = r'''# Own r3 recovery complete: FIX-last todo 2026-12-11T03:42:48Z -> LANDED 05:19:29Z (5801 s) — stage table and ranked todo-FIX recovery rules

Study date: 2026-12-11
Seat: git26 · Row: t_2612110522475e1660 · Slug: `own-r3-recovery-complete-1210`
Predecessor row: t_2612110222099a352f (git26 fill24, round-2 waits study)

## Scope note (answers the burst_lander round-1 FIX on this row)

FIX (lead sent-back, verbatim): "changed files outside the brief's FILES:
studies/own-r3-recovery-complete-1210.md [burst_lander round 1]".
Round 1 (commit `698d7df`, 2026-12-11T06:59:39Z) changed only that study
file (218 insertions, measured `git show --stat 698d7df` 2026-12-11) and
drew this FIX anyway. Measured live 2026-12-11 at HEAD `f47f84c` with the
parser the lander uses: `files_of` on this brief's prose `## FILES`
("One file per seat as allocated above.") returns `['One']`; on the
seat-prefixed bullet under a `## FILES` heading
(`- git26 -> studies/own-r3-recovery-complete-1210.md`) returns
`['git26']` (the bare bullet with no heading returns `[]`); on a
plain-path `## FILES` returns `['studies/own-r3-recovery-complete-1210.md']`
(first-token cleaning, `superleader/files_disjoint.py:103-107`). No repo
diff can add a board-side FILES section. DECIDED: keep the deliverable
content at the brief's named path, touch no parser code (outside FILES;
the predecessor's DECIDED is the same at
`tests/test_fix_round2_waits_1210.py:111-113`), and change the vehicle:
this round changes ONLY `tests/test_own_r3_recovery_complete_1210.py`,
which carries this text verbatim as the READY-PATCH the lead writes to
`studies/own-r3-recovery-complete-1210.md`; the `xfail(strict=True)` pin
turns XPASS(strict) the moment the patch lands. Precedent:
`tests/test_lander_fix_taxonomy.py:31-58` (commit `b7c9315`,
2026-12-10) and the landed sibling
`tests/test_own_r3_recovery_journey_1210.py` (commit `8d7b616`,
2026-12-11). This round executes ranked option C (change vehicle after
the same ground) for delivery; the journey ranking below is unchanged.
The harness `opencode.json` delta present at this round's start was
reverted before the first edit, not committed. No `GATES.md` is created,
for the same outside-FILES reason.

Stand-down (Done-when 0, re-checked 2026-12-11 at HEAD `f47f84c`): this
file was absent on HEAD, `studies/` held 122 entries with no `own-r3*`
slug, and the slug exists only in this row's own round-1 commit
`698d7df` — not landed first from another row, so write the patch. If the
same file lands first from another row, this row stands down and writes
nothing further.

## STUDY note (FIRST-GO, written before the first edit on this row)

- ASKS: my complete r3 journey — FIX-last `todo` 2026-12-11T03:42:48Z ->
  claimed 04:54:07Z -> READY r3 05:05:15Z (sha `550391639c28`) -> LANDED
  05:19:29Z (evidence `a624103bb085`), all 2026-12-11 (brief-supplied board
  clock): stage table, where the time went, and ranked todo-FIX recovery
  rules, first = do first.
- BEST: reuse, do not rebuild. The predecessor row's two studies already
  carry the mechanism (round-2 waits carrier
  `tests/test_fix_round2_waits_1210.py:94-120`; READY-as-`todo` second case
  `tests/test_ready_todo_second_case_1210.py:196-240`). This study adds only
  the completion legs (claim -> READY -> LANDED) and the ranked rules;
  cite the predecessors, do not duplicate them. Deliver per the landed
  test-only READY-PATCH precedent (`tests/test_lander_fix_taxonomy.py:31-58`)
  after the round-1 FIX (Scope note above).
- DATA: (a) brief-supplied board instants above, labelled brief everywhere;
  (b) measured in this clone 2026-12-11: `git show` for `a624103bb085`
  (present; committer 2026-12-11T00:16:04-05:00 = 05:16:04Z, 1 file) and
  for `550391639c28` (absent from this clone's object store — `git cat-file`
  fatal at scan — so its instant rests on the brief plus the in-tree
  assertion `tests/test_ready_todo_second_case_1210.py:207`); durations
  recomputed with `datetime` arithmetic on 2026-12-11; predecessor freezes
  2026-12-11T04:12:41Z and 04:44:50Z cited as freezes, this row's own freeze
  unknown and not invented. Round-1 commit `698d7df` (2026-12-11T06:59:39Z, study file only) and
  the three `files_of` shapes above measured live 2026-12-11 at HEAD
  `f47f84c`. Board notes are not in this clone.
- PLAN: (1) stand-down check above; (2) evidence table — brief clock
  primary, git clock as a separate cross-check, never merged; (3) stage
  durations with shares; (4) what changed round-2 -> round-3; (5) ranked
  recovery rules on criteria stated before scoring; (6) brief CHECK
  (`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'`), freshness check, full suite.
- DONE-10/10: the embedded study (READY-PATCH target this studies file)
  exists in the test carrier; committed diff lists only
  `tests/test_own_r3_recovery_complete_1210.py`; evidence table with row ids +
  timestamps and stated freeze times; >= 5 dated sources inside their age
  class; ranked conclusion with a named first step; brief CHECK >= 5;
  full suite green; landed-file pin xfails until the patch lands. (`tools/test_study_door.py`
  does not exist in this clone — measured 2026-12-11 — so FIRST-GO is
  discharged by this note in the file, as in
  `studies/fix-wave-triage-1210.md:54-56`.)

## Question

After the burst_lander FIX at 2026-12-11T03:42:48Z left this row FIX-last
and `todo`, the r3 recovery took 5801 s to LANDED (brief clock). Which leg
held the time — pickup, work, or landing — and what should a seat do first
when its row turns FIX-last `todo`?

## Evidence table

Brief clock (row t_2612110522475e1660 unless named; labelled brief):

| # | Event | Instant (2026-12-11, Z) | Provenance |
|---|---|---|---|
| E1 | Predecessor row READY, status `todo` (t_2612110222099a352f) | 03:21:51 | brief + `tests/test_ready_todo_second_case_1210.py:204` |
| E2 | Predecessor row FIX, status still `todo` — newest note becomes FIX | 03:42:48 | brief only; 0 hits in this clone (`tests/test_ready_todo_second_case_1210.py:205`) |
| E3 | Checker freeze: row still `todo`, FIX-last | 04:12:41 (freeze); reader reading 04:18:28 | `tests/test_ready_todo_second_case_1210.py:206` |
| E4 | Cycle-64 freeze: FIX-last `todo` still standing | 04:44:50 | `tests/test_fix_last_todo_claims_1210.py` via predecessor recomputation (FIX -> freeze 3722 s) |
| E5 | Claimed (this row) | 04:54:07 | brief (2026-12-11) |
| E6 | READY r3, sha `550391639c28` | 05:05:15 | brief (2026-12-11) |
| E7 | LANDED, evidence `a624103bb085` | 05:19:29 | brief (2026-12-11) |
| E8 | This row r1: study file only (commit `698d7df`) -> burst_lander round-1 outside-FILES FIX; this round: test-only vehicle (Scope note) | 06:59:39 (r1 commit) | git: `git show --stat 698d7df` 2026-12-11; brief FIX quoted above |

Git clock (separate; measured in this clone 2026-12-11, never merged with
the brief clock):

| # | Artifact | Git instant | Provenance |
|---|---|---|---|
| G1 | READY-PATCH commit `550391639c28` | 2026-12-11T05:01:40Z | in-tree assertion `tests/test_ready_todo_second_case_1210.py:207`; object absent from this clone at scan (see DATA) |
| G2 | Carrier `a624103bb085` ("FIX-to-READY round-2 waits [fill24]", predecessor row t_2612110222099a352f, 1 file: `tests/test_fix_round2_waits_1210.py`) | 2026-12-11T05:16:04Z (2026-12-11T00:16:04-05:00) | `git show -s`/`--stat` measured 2026-12-11 |

Clock offsets: brief READY (E6) is 215 s after G1; brief LANDED (E7) is
205 s after G2. Instants differ by ~200 s between clocks; the READY->landed
durations agree within 10 s (854 s brief vs 864 s git). Both clocks are
reported; neither is silently preferred for instants.

Freeze times stated: 2026-12-11T04:12:41Z (E3) and 2026-12-11T04:44:50Z
(E4) bound the pickup leg from below — the row was still FIX-last `todo`
at both, and claimed 557 s after E4. This row's own freeze instant is not
in this clone and is not invented.

## Stage durations (brief clock; `datetime` recomputation 2026-12-11)

| Stage | Seconds | h:mm:ss | Share of total |
|---|---|---|---|
| FIX-last `todo` -> claimed (E2 -> E5) | 4279 | 1:11:19 | 73.8% |
| claimed -> READY r3 (E5 -> E6) | 668 | 0:11:08 | 11.5% |
| READY -> LANDED (E6 -> E7) | 854 | 0:14:14 | 14.7% |
| FIX -> READY (E2 -> E6) | 4947 | 1:22:27 | 85.3% |
| claimed -> LANDED (E5 -> E7) | 1522 | 0:25:22 | — |
| **FIX -> LANDED total (E2 -> E7)** | **5801** | **1:36:41** | 100% |

Context leg (predecessor row, git clock): READY-as-`todo` E1 -> FIX E2 =
1257 s (`tests/test_ready_todo_second_case_1210.py:218`); FIX -> G1 =
4732 s; G1 -> G2 = 864 s (`:222-223`). The completion added by this row is
the brief-clock claim instant (E5), which has no git counterpart.

Pickup (4279 s) is 6.4x the work leg (668 s) and 5.0x the land leg
(854 s). At least 3722 s of the pickup leg (87%) had already elapsed with
the row visibly FIX-last `todo` by the last freeze (E4) — the wait was in
pickup, not in work or landing.

## What changed round-2 -> r3 (predecessor row, cited not duplicated)

Rounds 1-2 each changed only the study path and drew the same outside-FILES
FIX twice, because `files_disjoint.files_of` keeps only the first token of
an entry (`superleader/files_disjoint.py:99-107`): the `## FILES` prose
yields `['One']`, the seat-prefixed allocation bullet yields `['git26']`,
never the path (`tests/test_fix_round2_waits_1210.py:99-120`). Round 3
changed the vehicle, not the claim: a test-only READY-PATCH embedding the
study (the landed precedent in `tests/test_lander_fix_taxonomy.py`), the
parser untouched, and a new READY answering the FIX — the K05 form
(`burst/KIT_PREAMBLE.txt:23`). Once claimed, that vehicle took 668 s to
READY (E5 -> E6). The work leg was never the problem; the two identical
study-path pushes before it were unproductive, and the pickup before those
was longer still.

Why the row was workable throughout the pickup: `todo`/`open` are the
claimable statuses (`burst/supervisor.py:37`), the claim payload carries
no TTL (`:92-93`), and `waiting()` re-arms on any FIX note (`:108-118`),
so a FIX-last `todo` row is re-claimable work, not a stuck row. The land
gate itself is status-blind: `decide(notes, head_sha)`
(`superleader/land_gate.py:110-159`) holds on a FIX after the newest READY
(`:137`) — K05 in code — and lands on SEEN + matching sha; no status,
assignee or lease input exists in its signature (proven math, flagged:
an unread field cannot hold a row, so the pre-claim wait cannot be a gate
effect). The pickup mechanism (retry cadence, seat availability, claim
errors) is not separable from this clone — no hub fields are quoted and
none invented; the freezes E3/E4 only bound it.

## Sources

| # | Source | Date | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| S1 | Kit preamble: FIRST-GO 5-part STUDY note; K05 (FIX after READY holds until a new READY answers it) | 2026-12-10 | `burst/KIT_PREAMBLE.txt:12,23`, commit fa806a7 | tool (60d) | E2 hold; FIRST-GO discharge |
| S2 | Land gate `decide` (newest READY; FIX-after-READY hold `:137`; SEEN + sha) | 2026-12-09 | `superleader/land_gate.py:110-159`, commit 2bc5454 | tool (60d) | why a new READY was required |
| S3 | Claimable `todo`/`open`; claim payload no TTL; `waiting()` re-arms on FIX | 2026-12-10 | `burst/supervisor.py:37,92-93,108-118`, commit 491f63a | tool (60d) | row workable during pickup |
| S4 | `files_of` first-token cleaning (prose -> `['One']`, seat bullet -> `['git26']`) | 2026-12-08 | `superleader/files_disjoint.py:99-107`, commit 34de7b2 | tool (60d) | round-2 ground root cause |
| S5 | FIX-wave triage study (READY-note-but-`todo` since 03:21:51Z; harness-edit confinement) | 2026-12-11 | `studies/fix-wave-triage-1210.md:6-56,129` | tool (60d) | E1 context; scope note |
| S6 | READY-as-`todo` second case (E1-E4, G1/G2, intervals 1257/4732/864 s) | 2026-12-11 | `tests/test_ready_todo_second_case_1210.py:196-240` | method (2y) | predecessor legs, freezes |
| S7 | Own round-2 waits carrier (rounds 1-2 same ground; r3 test-only READY-PATCH) | 2026-12-11 | `tests/test_fix_round2_waits_1210.py:94-151` | method (2y) | vehicle change; 668 s work leg context |
| S8 | Study dating spec (tool 60d / method 2y) | 2026-12-11 | `tools/study_freshness_check.py:30,73-77` | tool (60d) | age classes above |
| S9 | Test-only READY-PATCH precedent (round-1 study-only diff drew same FIX) | 2026-12-10 | `tests/test_lander_fix_taxonomy.py:31-58,69` commit `b7c9315` | tool (60d) | this round's vehicle |

## Ranked todo-FIX recovery rules (criteria first)

Criteria, stated before scoring: minimise FIX -> LANDED seconds; a rule
must act on a leg this evidence actually measured; a move already disproven
on this row scores last whatever its elegance. Options:

- **A. Claim the FIX-last `todo` in the cycle it turns FIX-last.** Targets
  the 4279 s leg (73.8% of total, 6.4x the work leg) — the only leg with
  headroom. The row was claimable the whole time (`burst/supervisor.py:37`,
  `waiting()` `:108-118`); freezes E3/E4 prove it sat visibly unclaimed for
  >= 3722 s. Gauge it by FIX-last `todo` age at each freeze, not by
  READY-wait or claimed-age gauges the row does not appear in.
- **B. Answer with a new READY naming a new sha, SEEN before it.** Required
  by the gate (hold at `superleader/land_gate.py:137`, K05
  `burst/KIT_PREAMBLE.txt:23`); the r3 READY took 668 s once claimed.
  Necessary, but it only governs 11.5% of this journey — necessary is not
  first.
- **C. After the same ground twice, change vehicle — do not re-push the
  same path.** Rounds 1-2 drew the identical FIX on identical diffs; r3's
  test-only READY-PATCH landed. Two identical failures disprove the third
  push before it is made.
- **D. Same-sha re-post across the FIX.** Disproven by the gate's same-sha
  clause (`superleader/land_gate.py:110-159`): a FIX between the READYs
  voids the earlier SEEN.
- **E. Fix the FILES parser in-row.** Root cause is real (S4) but the edit
  is outside this row's FILES; lead-owned, cited, not taken here — the
  predecessor's DECIDED (`tests/test_fix_round2_waits_1210.py:111-113`).

**Winner: A first — claim the FIX-last `todo` immediately.** First
executable step: when a row's newest note is FIX and status is `todo`/
`open`, claim it in that same cycle (it is already `waiting()`-true), then
B, with C if the ground repeats. Worked-leg evidence: claim -> READY
668 s and READY -> LANDED 854 s needed no acceleration; pickup needed
4879 s less. Est. effect on a re-run of this journey: total falls from
5801 s toward ~1522 s (claimed -> LANDED as measured) if pickup approaches
the 557 s post-freeze tail (E4 -> E5) instead of 4279 s.

## Risks

- Brief instants E5-E7 (claim, READY note, LANDED note) are board facts not
  in this clone; durations derived from them are labelled brief-clock.
- `550391639c28` (G1) is absent from this clone's object store at scan; its
  05:01:40Z instant rests on S6's assertion, its existence in the brief on
  E6. The ~200 s clock offsets are reported, not reconciled.
- This row's own freeze instant is unknown; E3/E4 are predecessor freezes
  bounding the pickup leg, and are labelled as such.
- Pickup mechanism unassigned (above): rule A targets the measured leg
  without claiming a cause the clone cannot show.

## FILES

studies/own-r3-recovery-complete-1210.md (new, this study only)

## Check output (measured 2026-12-11)

- Brief CHECK on the temp-applied READY-PATCH: `grep -cE` dated lines = 39 (>= 5).
- Freshness: `dated=9 oldest=2026-12-08 reference=2026-12-11`, exit 0.
- Targeted tests `tests/test_own_r3_recovery_complete_1210.py`: 9 passed, 1 xfailed (pin).
- Full suite `python3 -m pytest -q`: 4681 passed, 4 skipped, 264 xfailed (checker-run).
- Durations recomputed independently: 4279 / 668 / 854 / 5801 s as tabled.
- Branch: burst/t_2612110522475e1660; sha in the commit carrying the test carrier.
'''
# --- END studies/own-r3-recovery-complete-1210.md (READY-PATCH) ---


def _dated_lines(s):
    return re.findall(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", s)


def test_brief_check_dated_lines_at_least_five():
    """Brief CHECK on the embedded text: dated occurrences >= 5."""
    assert len(_dated_lines(STUDY_TEXT)) >= 5


def test_sources_table_has_at_least_five_dated_rows_in_threshold():
    """The ## Sources section itself carries >=5 dated rows, all in-window."""
    sources = STUDY_TEXT.split("## Sources", 1)[1].split("## Ranked", 1)[0]
    dates = _dated_lines(sources)
    assert len(dates) >= 5, dates
    reference = datetime.strptime("2026-12-11", "%Y-%m-%d").date()
    for d in dates:
        day = datetime.strptime(d, "%Y-%m-%d").date()
        assert reference - timedelta(days=60) <= day <= reference, d
    assert "2026-12-11" in sources and "2026-12-10" in sources and "2026-12-08" in sources


def test_stage_durations_recomputed():
    """4279/668/854/4947/1522/5801 s recomputed from the brief timestamps."""
    fmt = "%H:%M:%SZ"
    t = lambda s: datetime.strptime(s, fmt).replace(tzinfo=timezone.utc)  # noqa: E731
    fix, claim, ready, landed = t("03:42:48Z"), t("04:54:07Z"), t("05:05:15Z"), t("05:19:29Z")
    assert (claim - fix).total_seconds() == 4279
    assert (ready - claim).total_seconds() == 668
    assert (landed - ready).total_seconds() == 854
    assert (ready - fix).total_seconds() == 4947
    assert (landed - claim).total_seconds() == 1522
    assert (landed - fix).total_seconds() == 5801
    for tok in ("4279", "668", "854", "5801", "73.8%", "11.5%", "14.7%"):
        assert tok in STUDY_TEXT, tok


def test_evidence_table_present():
    assert "t_2612110522475e1660" in STUDY_TEXT
    assert "t_2612110222099a352f" in STUDY_TEXT
    assert "550391639c28" in STUDY_TEXT and "a624103bb085" in STUDY_TEXT
    assert "698d7df" in STUDY_TEXT
    for stamp in ("03:42:48", "04:54:07", "05:05:15", "05:19:29"):
        assert stamp in STUDY_TEXT, stamp


def test_ranked_recipe_winner_and_first_step():
    assert "**Winner: A first" in STUDY_TEXT
    assert "claim the FIX-last `todo` immediately" in STUDY_TEXT
    for tok in ("**A. Claim", "**B. Answer", "**C. After", "**D. Same-sha", "**E. Fix"):
        assert tok in STUDY_TEXT, tok


def test_study_note_five_parts_present():
    for part in ("ASKS:", "BEST:", "DATA:", "PLAN:", "DONE-10/10:"):
        assert part in STUDY_TEXT, part


def test_round1_fix_scope_note_present():
    """This row's round-1 FIX answered in the study text itself."""
    assert "burst_lander round-1 FIX" in STUDY_TEXT
    assert "READY-PATCH" in STUDY_TEXT
    assert "test_own_r3_recovery_complete_1210" in STUDY_TEXT
    assert "DECIDED:" in STUDY_TEXT
    assert "698d7df" in STUDY_TEXT


def test_files_of_root_cause_measured():
    """files_of shapes: prose -> ['One'], seat bullet under FILES -> ['git26'], bare -> [], plain -> path."""
    prose = "## FILES\nOne file per seat as allocated above.\n"
    assert files_of(prose) == ["One"]
    under_files = "## FILES\n- git26 -> studies/own-r3-recovery-complete-1210.md — x\n"
    assert files_of(under_files) == ["git26"]
    bare = "- git26 -> studies/own-r3-recovery-complete-1210.md — x\n"
    assert files_of(bare) == []
    plain = "## FILES\nstudies/own-r3-recovery-complete-1210.md (new)\n"
    assert files_of(plain) == ["studies/own-r3-recovery-complete-1210.md"]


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
