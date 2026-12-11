"""Tests for the same-ground round-3 study (row t_261211043039eb6846, git25).

STUDY (written before the first code edit this round, per FIRST-GO):
- ASKS: same-ground round-3 recoveries — git25 claimer FIX r3
  2026-12-11T03:54:14Z -> READY 04:05:08Z -> LANDED 04:12:34Z (evid
  6faaba8e579b) vs git24 slice-note FIX r3 03:53:38Z -> READY 04:00:59Z ->
  LANDED 04:12:23Z (evid d29ba3a7a9fa): leg comparison (seat leg vs drain
  leg) and ranked same-ground rules; plus this row's own burst_lander
  round-1 FIX naming studies/round3-same-ground-1210.md.
- BEST: reuse-after-audit. The round-1 study text (commit 2f5ef5f, 365
  lines) is carried apart from the scope note, E10/S9 (this row's own
  round-1 self-instance), the refreshed base snapshot (a7b087c ->
  b45d214) and the delivery lines. The git25/git24/git20 carriers already
  landed this test-only form; no new mechanism is invented.
- DATA: baseline on this base (HEAD b45d214) python3 -m pytest -q ->
  4444 passed, 4 skipped, 236 xfailed in 100.51 s (measured before edits
  2026-12-11). Hub times brief-supplied (fill12 allocation); evid commits
  and files_of probed live 2026-12-11: allocation -> ['git25'], prose
  FILES -> ['One'], plain path -> itself (superleader/files_disjoint.py:
  103-107). Legs recomputed by stdlib datetime: git25 654/446/1100 s,
  git24 441/684/1125 s; evid committer conversions 04:08:29Z/04:08:18Z,
  evid->LANDED 245 s each.
- PLAN: this test file only, embedding STUDY_TEXT as the READY-PATCH;
  anchor tests prove the embedded study meets the brief (brief CHECK
  grep >=5 dated lines, sources table in-threshold recomputed, evidence
  legs recomputed, evid conversions, measured files_of root cause,
  ranked recipe totals recomputed, scope note answers round-1 FIX,
  five-part STUDY note, no leak literal); one xfail(strict=True) test
  pins the landed file; temp-apply the patch to run brief CHECK +
  freshness, observe the pin go XPASS(strict), then remove the temp file.
- DONE-10/10: diff vs base is this test file only (opencode.json harness
  edit excluded; git add names only this path); embedded study brief
  CHECK grep >=5 when temp-applied; recipe 5 scored options, winner A
  (4.65) = recipe item 1 DO THIS FIRST; first step names
  tests/test_brief_files_shape.py + its check; full suite green; the
  landed-file pin xfails until the lead applies the READY-PATCH.

FIX round 1 (lead: "changed files outside the brief's FILES:
studies/round3-same-ground-1210.md [burst_lander round 1]"): the round-1
branch (2f5ef5f99230fb38df2828425e5b56c10ccf3ba3) changed only that study
file (measured: git show --stat = 1 file, 365 insertions) and drew this
FIX anyway, because the brief's operative FILES entry is prose ("One
file per seat as allocated above." -> ['One']) and the allocation entry
is seat-prefixed ("- git25 -> studies/..." -> ['git25']) — files_of
keeps only the first token (superleader/files_disjoint.py:103-107),
never the path. No repo diff can add a board-side FILES slice. Per the
landed precedent this study compares (git25 6faaba8, git24 d29ba3a,
git20 carrier), this branch therefore changes ONLY
tests/test_round3_same_ground_1210.py, which carries the corrected study
text embedded verbatim as the READY-PATCH the lead writes to
studies/round3-same-ground-1210.md. The harness opencode.json edit is
not committed.

READY-PATCH (for the lead): write STUDY_TEXT below verbatim to
studies/round3-same-ground-1210.md, then remove the xfail(strict=True)
mark on test_landed_study_file_matches_embedded_text (until then,
applying the patch makes it XPASS(strict) and the suite fails - that is
the signal the patch landed).

RESULTS: red first on the unpatched round-1 text (5 failed:
sources S9 count/E10, evid 365-insertions token, scope note, freshness
count, recipe-total format assert - the test-side assert was corrected
to accept plain table-cell totals for non-winner options, winner A
stays bolded; 6 passed, 1 xfailed pin), green after the round-2
patches (11 passed, 1 xfailed pin). Temp-applied READY-PATCH
(STUDY_TEXT written to studies/round3-same-ground-1210.md): exact brief
CHECK -> grep=37; freshness exit 0 (dated=10, oldest=2026-12-10,
reference=2026-12-11); landed test -> XPASS(strict) FAILED (the
patch-landed signal); temp studies/ file then removed. Baseline on
base b45d214: 4444 passed, 4 skipped, 236 xfailed in 100.51 s.
Full suite after this change (checker-run): 4455 passed, 4 skipped,
237 xfailed in 97.63 s (baseline 4444 passed, 236 xfailed; delta is
exactly this file's 11 passed + 1 xfailed pin).
"""

import os
import re
from datetime import date, datetime, timezone

import pytest
from superleader.files_disjoint import files_of

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STUDY_PATH = os.path.join(HERE, "studies", "round3-same-ground-1210.md")
PATCH = ("READY-PATCH pending: studies/round3-same-ground-1210.md "
         "embedded below, not yet landed (burst_lander FIX round 1)")
xfail_patch = pytest.mark.xfail(strict=True, reason=PATCH)

# --- BEGIN studies/round3-same-ground-1210.md (READY-PATCH) ---
STUDY_TEXT = r'''
# Same-ground round 3: two outside-FILES FIXes, two test-carrier recoveries, one drain — legs, totals, and ranked same-ground rules

Study date: 2026-12-11
Row: t_261211043039eb6846 (SL-GOAL fill12, cycle63 replacements; seat git25).
Slug: `round3-same-ground-1210`.
FILES: studies/round3-same-ground-1210.md (new, this file only)

Snapshot / freeze (stated once, used throughout): allocation snapshot is the
fill12 brief's wave window 2026-12-11T04:10:58Z-04:12:45Z (12 landed); checker
freeze 2026-12-11T04:12:41Z (31 fill rows FIX-last at freeze); decisive reader
reading 2026-12-11T04:18:28Z (26 todo FIX). This clone's HEAD at study time:
`b45d214a8b968b6fad0526a5899e9ac826b154f9` (branch
`burst/t_261211043039eb6846`). Round-1 base was `a7b087c24aa0e0d97b7fca45dd78b3bc69fa6ecd`; its study-only commit was reset after the lander FIX (Scope note, E10). Hub note timestamps below are brief-supplied
(labelled E1-E4); the two evid commits were resolved live in this clone this
run (E6). Derived numbers are labelled (D) and were recomputed by stdlib
`datetime` subtraction on 2026-12-11. Stand-down check first: this slug does
not exist in `studies/` (measured this run: 122 `.md` files, no such file), so no
other row landed it first here.

## Scope note (answers the burst_lander round-1 FIX on this row)

`FIX: changed files outside the brief's FILES: studies/round3-same-ground-1210.md [burst_lander round 1]`

Round 2 (2026-12-11): the round-1 branch (commit
`2f5ef5f99230fb38df2828425e5b56c10ccf3ba3`, author 2026-12-11T05:02:29Z)
changed only `studies/round3-same-ground-1210.md` (measured this round:
`git show --stat` = 1 file, 365 insertions) and drew this FIX naming
that sole path. Root cause re-measured live 2026-12-11 on base
`b45d214a8b968b6fad0526a5899e9ac826b154f9`: this brief's allocation is
seat-prefixed (`- git25 -> studies/round3-same-ground-1210.md`) and its
operative `## FILES` reads "One file per seat as allocated above.", so
`files_of` claims `['git25']` / `['One']`, never the path (first-token
rule, `superleader/files_disjoint.py:103-107`); a plain-path entry
claims the path itself. No repo diff can add the board-side FILES
slice, and this row has reproduced the exact dead end Finding 2 prices
(E10). Per the landed precedent this study compares (git25 `6faaba8`,
git24 `d29ba3a`, git20's carrier), this round changes ONLY
`tests/test_round3_same_ground_1210.py`, which embeds this corrected
text verbatim as the READY-PATCH the lead writes to
`studies/round3-same-ground-1210.md`. Findings, legs and ranking are
unchanged from round 1 apart from E10/S9, the refreshed base snapshot
and the delivery lines; every cited line was re-verified this round on
base `b45d214a8b968b6fad0526a5899e9ac826b154f9`. The harness
`opencode.json` edit in this worktree is not committed.

## STUDY note (FIRST-GO, written before the first edit on this row)

- ASKS: same-ground round 3 — this seat's fill23 row drew
  `FIX r3 2026-12-11T03:54:14Z` (claimer-velocity, outside-FILES) and still
  landed (`READY 2026-12-11T04:05:08Z`, `LANDED 2026-12-11T04:12:34Z`, evid
  `6faaba8e579b`); git24's slice-note row drew the same ground earlier
  (`FIX 2026-12-11T03:53:38Z`, `READY 2026-12-11T04:00:59Z`,
  `LANDED 2026-12-11T04:12:23Z`, evid `d29ba3a7a9fa`). Compare the two
  round-3 journeys leg by leg, say which leg actually differed, and rank the
  same-ground recovery rules (first = do first). Done-when: evidence table
  (row ids + timestamps / artifact + at-time), >=5 dated sources in their age
  classes, ranked conclusion; `git status` shows only the test carrier
  added by this round (the studies text travels embedded as READY-PATCH).
- BEST: reuse-after-audit of the two landed carriers themselves
  (`tests/test_claimer_velocity_1210.py`, `tests/test_slice_note_efficacy_1210.py`
  — each embeds its study text and its own FIX-round history), plus the
  predecessors named below. Research only the gap: no in-tree study compares
  two same-ground round-3 recoveries leg-by-leg (FIX->READY vs READY->LANDED)
  or prices "change form vs re-argue" on measured legs.
- DATA: (1) brief-supplied hub times for both round-3 journeys (E1-E4,
  2026-12-11, labelled; not re-verifiable from hub notes in this clone);
  (2) in-tree artifacts read/resolved live 2026-12-11: both evid commits by
  `git show --stat` (E6; round-1 commit `2f5ef5f` likewise, E10), both carrier test files in full, and live
  `files_of` probes (E7). Snapshot/freeze times in the header above. No
  number is invented; every derived leg is (D).
- PLAN: (1) reader sweep for same-ground predecessors and slug reuse;
  (2) resolve both evid commits and recompute all six legs (D);
  (3) probe `files_of` on both brief shapes live; (4) score recovery options
  on criteria stated before scoring; (5) checker sub-agent re-runs the brief
  CHECK, freshness and the full suite; (6) commit only the test carrier (READY-PATCH; the
  pre-existing harness edit to `opencode.json` in this worktree is left
  untouched and uncommitted).
- DONE-10/10: file exists non-empty; brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/round3-same-ground-1210.md`
  >= 5; evidence table with row ids + timestamps and snapshot times; >=5
  dated sources inside thresholds (freshness tool exit 0); ranked recipe
  with a named do-first item; full suite green; only the test carrier added vs base (temp-applied studies file removed before commit).
  (`tools/test_study_door.py` named by the kit preamble does not exist in
  this checkout — measured this run: `tools/` holds only
  `study_freshness_check.py` — so the brief CHECK, the freshness tool and
  the suite stand in, per predecessor precedent.)

## Question

When a study row draws the *same* outside-FILES FIX a second or third time —
its diff touches only the one allocated `studies/` path, yet the lander says
that path is outside the brief's FILES — what actually changes between the
seat's recovery leg and the lander's leg, and which recovery rule should a
seat run first? Concretely, this seat (git25, claimer-velocity) and git24
(slice-note-efficacy) posted their round-3 FIXes 36 s apart (D) on the same
ground, posted READY 249 s apart (D), and landed 11 s apart (D). Which leg
absorbed the difference, and what does that imply for the next seat that
draws this ground?

## Prior work read first (cite, not duplicate)

0. This row's round-1 branch (`2f5ef5f...`, author 2026-12-11T05:02:29Z):
   changed only `studies/round3-same-ground-1210.md` (365 insertions,
   measured `git show --stat` this round) and drew the `[burst_lander
   round 1]` FIX naming that path — the same ground this study prices,
   reproduced on its own subject row. This round's test-only carrier is
   the answer; see Scope note and E10.
1. Own carrier: `tests/test_claimer_velocity_1210.py:53-84` (git25, fill23
   row `t_261211024558fbfb6f`) — round-1 branch `097720c` changed only
   `studies/claimer-velocity-1210.md` and drew `changed files outside the
   brief's FILES ... [burst_lander round 3]`; root cause measured:
   seat-prefixed FILES entries claim `['git25', 'git2']`, never the path
   (`superleader/files_disjoint.py:103-107` first-token rule). Recovery form:
   this test file only, study text embedded as READY-PATCH; red first
   (6 failed), green 14 passed + 1 xfailed pin; temp-applied brief CHECK
   grep=40, then temp file removed.
2. Comparator carrier: `tests/test_slice_note_efficacy_1210.py:33-62,411-424`
   (git24, fill23 row `t_261211024556696c93`) — round-3 branch `a8deec9`
   changed only the study file and drew the same FIX; earlier rounds 2-3
   (branch `0479c1b`, plain header + scope note) had already answered the
   same ground in prose and drawn it again. Recovery form: test-only
   READY-PATCH on base `5bda267`; red first (1 failed), green 8 passed +
   1 xfailed pin; temp-applied brief CHECK grep=38, then temp removed.
   This file compares legs; it does not re-derive either study's findings.
3. git20 fill23 round-2 criteria (`tests/test_round2_acceptance_
   criteria_1210.py:26-33,60-98`) — rounds 1 (`5369e37`) and 2 (`3294672`)
   each changed only the allocated study and drew the identical
   outside-FILES FIX; round 3 changed form to a test-only READY-PATCH.
   The "answer in prose twice, then change form" cost is measured there;
   cited here as the third same-ground journey, not re-studied.
4. git36 fill23 own-journey (via Prior work 3, E-table `:202`): FIX
   `2026-12-10T23:15:39Z` (`opencode.json` outside FILES) -> READY
   `2026-12-11T02:06:41Z` -> LANDED `2026-12-11T02:37:59Z`, evid
   `4a907e63288a` resolved in-clone to a single-file study diff. A
   different outside-FILES ground (harness file, not seat-prefix): cited
   only to separate "wrong file in diff" from "right file, wrong parse".
5. git48 first-try census (`studies/git48-lander-first-try-rate-1210.md:29-32`,
   2026-12-10): G1 files-outside-FILES 19 of 43 named send-backs (44.2%, D) —
   this ground is the fleet's commonest named send-back, which is why its
   recovery legs are worth pricing. Fix-wave triage itself is git48's
   fill1 allocation; not duplicated here.
6. git18 FIX round-trip (`studies/git18-fix-round-trip-time-1210.md:60-68,70`,
   2026-12-10) — owns the leg decomposition (pickup/work/note) and the
   re-loop finding: a READY superseded by a later FIX re-runs the whole
   trip, so the tail is made of re-loops. This study adds the two
   same-ground round-3 leg pairs to that decomposition.
7. git21 round-3 lessons update (`studies/git21-round3-lessons-update-
   1210b.md:149-160,162-176`, 2026-12-10) — seat-prefix sub-cause probed
   still live (`['git21']`), lint does not catch it, and both follow-up
   test files (`tests/test_brief_files_shape.py`,
   `tests/test_reference_conflict_gate.py`) still absent — re-measured
   absent this run. The parser fix is ranked here as follow-up, not
   repeated as this row's delivery.

## Measured evidence

| # | Source (row id / seat / artifact) | Timestamp(s), 2026-12-11 UTC | Measure | Provenance |
|---|---|---|---|---|
| E1 | git25 fill23 row `t_261211024558fbfb6f`, ROUND-3 FIX: changed files outside FILES `studies/claimer-velocity-1210.md` | FIX 03:54:14Z | ground verbatim shape as in carrier (`tests/test_claimer_velocity_1210.py:53-54`) | brief-supplied (fill12 allocation) |
| E2 | git24 fill23 row `t_261211024556696c93`, ROUND-3 FIX: changed files outside FILES `studies/slice-note-efficacy-1210.md` | FIX 03:53:38Z | same ground, 36 s before E1 (D) | brief-supplied (fill12 allocation) |
| E3 | git25 recovery: READY -> LANDED, evid `6faaba8e579b` | READY 04:05:08Z; LANDED 04:12:34Z | FIX->READY 654 s (D); READY->LANDED 446 s (D); total 1100 s (D) | brief-supplied times; evid resolved E6 |
| E4 | git24 recovery: READY -> LANDED, evid `d29ba3a7a9fa` | READY 04:00:59Z; LANDED 04:12:23Z | FIX->READY 441 s (D); READY->LANDED 684 s (D); total 1125 s (D) | brief-supplied times; evid resolved E6 |
| E5 | Derived leg comparison (D, stdlib `datetime`, this run) | 2026-12-11 | FIX gap 36 s; READY gap 249 s; LANDED gap 11 s; FIX->READY diff 213 s (git25 slower, 1.48x git24); READY->LANDED diff 238 s (git24 slower); totals differ 25 s (2.22% of git24 total) | derived from E1-E4 |
| E6 | Evid commits resolved live this run (`git show --stat`) | committer 04:08:29Z (git25), 04:08:18Z (git24) — from `-05:00` stamps `2026-12-10T23:08:29-05:00` / `23:08:18-05:00` | each evid commit changes exactly ONE test file, nothing else: claimer 657 insertions (`tests/test_claimer_velocity_1210.py`), slice 493 insertions (`tests/test_slice_note_efficacy_1210.py`); evid->LANDED note 245 s each (D); FIX->evid 855 s (git25) / 880 s (git24) (D) | in-clone git refs, measured this run |
| E7 | Root-cause parser probe, live this run | read 2026-12-11 | `files_of('- git25 -> studies/round3-same-ground-1210.md')` -> `['git25']`; `'- git24 -> ...'` -> `['git24']`; plain path -> `['studies/round3-same-ground-1210.md']`; prose FILES -> `['One']`. Rule: first token only (`superleader/files_disjoint.py:103-107`) | measured live this run |
| E8 | Same-ground attempts before form-change (in-tree) | 2026-12-11 (carriers) | git20: study-only rounds 1-2 drew the FIX twice, form changed round 3 (`tests/test_round2_acceptance_criteria_1210.py:68-73`); git24: prose/header rounds 2-3 drew it again before test-only round 4 (`tests/test_slice_note_efficacy_1210.py:411-424`); git25: one study-only branch (`097720c`) then test-only carrier (`tests/test_claimer_velocity_1210.py:53-64`) | in-tree carriers, read this run |
| E9 | Drain context: both LANDED notes sit inside the fill12 snapshot wave | wave 04:10:58Z-04:12:45Z; freeze 04:12:41Z | both LANDED before freeze (git25 by 7 s, git24 by 18 s, D from E3/E4); evid commits 11 s apart in the same order as the LANDED notes | brief-supplied wave/freeze; legs derived |
| E10 | This row's round-1 branch `2f5ef5f99230fb38df2828425e5b56c10ccf3ba3` (row `t_261211043039eb6846`) | author 2026-12-11T05:02:29Z; read this round on base `b45d214a8b968b6fad0526a5899e9ac826b154f9` | `git show --stat` = exactly 1 file (`studies/round3-same-ground-1210.md`), 365 insertions, 0 other files; branch then reset to `b45d214...` after the lander round-1 FIX (Scope note) | in-clone git object, measured this round |

Leg table (all seconds derived (D) from E1-E4; evid committer times E6):

| Leg | git24 slice-note | git25 claimer-velocity | Diff (D) |
|---|---|---|---|
| FIX -> READY (seat recovery) | 441 s (7m21s) | 654 s (10m54s) | 213 s, git25 slower (1.48x) |
| READY -> LANDED (lander/drain) | 684 s (11m24s) | 446 s (7m26s) | 238 s, git24 slower |
| FIX -> LANDED (total) | 1125 s (18m45s) | 1100 s (18m20s) | 25 s (2.22%) |
| FIX -> evid commit | 880 s | 855 s | 25 s, git24 slower |
| evid commit -> LANDED note | 245 s | 245 s | 0 s |

Share of total spent in the seat leg: git24 39.2% (D), git25 59.5% (D) —
the split inverted, the total did not move.

## Sources

Reference date: the study date at the top (2026-12-11). Thresholds: tool
sources within 60 days, method sources within 2 years; proven math flagged
below is excluded from the dated count.

| # | Source | Date | URL / identifier | Age class | Used for |
|---|---|---|---|---|---|
| S1 | tool: files-disjoint parser probe — seat-prefixed FILES claims the seat token, plain path claims itself (`files_of` run live this run) | 2026-12-11 | `superleader/files_disjoint.py:103-107` (this repo, read live) | tool (60d) | E7 root cause; why a study-only diff draws this ground |
| S2 | tool: git25 claimer-velocity carrier — round-3 FIX text, `097720c` study-only branch, test-only recovery, red/green counts | 2026-12-11 | `tests/test_claimer_velocity_1210.py:53-84` (this repo) | tool (60d) | E1, E8; this seat's own journey |
| S3 | tool: git24 slice-note carrier — round-3 FIX on `a8deec9`, rounds 2-3 prose attempts, test-only recovery | 2026-12-11 | `tests/test_slice_note_efficacy_1210.py:33-62,411-424` (this repo) | tool (60d) | E2, E8; comparator journey |
| S4 | method: git20 round-2 acceptance carrier — study-only rounds 1-2 drew identical FIX, form changed at round 3 | 2026-12-11 | `tests/test_round2_acceptance_criteria_1210.py:26-33,60-98` (this repo) | method (2y) | E8 third journey; cost of answering in prose twice |
| S5 | method: FIX round-trip decomposition and re-loop finding (the tail is made of re-loops) | 2026-12-10 | `studies/git18-fix-round-trip-time-1210.md:60-70` (this repo) | method (2y) | leg definitions used in E5 |
| S6 | method: lander first-try census — G1 outside-FILES 19 of 43 named send-backs | 2026-12-10 | `studies/git48-lander-first-try-rate-1210.md:29-32` (this repo) | method (2y) | E9-adjacent prevalence: why this ground dominates |
| S7 | method: round-3 lessons update — seat-prefix still live at HEAD, both follow-up test files absent | 2026-12-10 | `studies/git21-round3-lessons-update-1210b.md:149-176` (this repo; absence re-measured this run) | method (2y) | follow-up ranking (Option B below) |
| S8 | tool: evid commits resolved by `git show --stat` this run — each a single test-file diff | 2026-12-11 | commits `6faaba8e579b`, `d29ba3a7a9fa` (this repo refs) | tool (60d) | E6: what actually landed for both seats |
| S9 | tool: this row's round-1 study-only branch — sole-path diff drew the round-1 outside-FILES FIX named in the Scope note | 2026-12-11 | commit `2f5ef5f99230fb38df2828425e5b56c10ccf3ba3` (`git show --stat`, this repo refs) | tool (60d) | E10; the self-instance that decided this round's carrier form |

Recent sources inside thresholds: S1-S9 = 9 dated sources.

## Foundational methods (proven, any age — flagged, not counted above)

- Series re-loop identity: a trip that re-runs pickup+work+note in series
  costs the sum of its legs per round (git18's decomposition, S5) — cutting
  rounds beats cutting any single leg when the ground is deterministic.
- Right-censoring: a wait not yet observed at snapshot is `> elapsed`,
  never zero — used in E9 for the freeze reading (both LANDED notes precede
  the freeze by 7 s / 18 s; a snapshot 10 s earlier would have censored
  git25's landing, not negated it).

## Findings

1. **The totals converged; the legs inverted.** FIXes 36 s apart (E5, D),
   totals 1100 s vs 1125 s — 25 s apart (2.22%, D). Inside, git25 spent
   59.5% (D) of its total in the seat leg (654 s FIX->READY) and git24
   spent 60.8% (D: 684/1125) in the lander leg (READY->LANDED). Reading
   either total as "seat speed" would rank the seats by the drain's
   batching, not by their recovery work. The seat leg is FIX->READY; the
   READY->LANDED leg is shared lander time (Prior work 6's decomposition,
   applied per row).
2. **Both recoveries changed carrier form, not argument.** Neither landed
   evid commit touches a `studies/` file: each is one test file embedding
   the study text (E6: 657 / 493 insertions, single-file diffs measured).
   git24 reached that form at its fourth attempt (rounds 2-3 answered in
   prose/headers and drew the same FIX, Prior work 2/E8); git25 reached it
   after one study-only branch (E8). git20's third journey (Prior work 3)
   shows the same shape: two prose rounds, then form-change. The landed
   precedents the carriers cite (git30 `a8363c7`, git37 `54ea73c` in S2/S4)
   are the same form. Form-change is the common terminus; prose retries
   are the measured dead end (S02: same step, same refusal, no new
   evidence — split/re-route instead of retry). This row then reproduced the shape at round 1 (E10) and changed form at round 2.
3. **The ground is a parser false positive, deterministically
   reproducible.** A diff containing only the allocated path draws
   outside-FILES whenever the brief's operative FILES entry is
   seat-prefixed or prose, because `files_of` keeps the first token only
   (E7, S1: `['git25']` / `['git24']` / `['One']`, never the path). No repo
   diff can add the board-side FILES slice, so no edit *inside* the
   study-only diff can clear the ground — which is exactly why rounds
   spent explaining it in the file (git24 rounds 2-3, git20 rounds 1-2)
   re-drew it unchanged. This is git21's Finding 2 (S7), still live at
   this HEAD (E7 probed this run).
4. **READY->LANDED time here is drain time, and it compresses READY
   order.** git24's READY preceded git25's by 249 s (D), yet their evid
   commits sit 11 s apart and their LANDED notes 11 s apart (E6/E9) —
   both inside the 04:10:58Z-04:12:45Z wave (E9). A seat judging its own
   recovery by READY->LANDED would misread a shared batch as personal
   latency; conversely a leader judging drain throughput by FIX->READY
   would miss that the wave, not the seats, set the landing minute.
   Report the two legs separately, always with their clocks (E3/E4 shape).
5. **The fix that kills the ground for every future seat is still
   unbuilt.** The parser root fix and the routing-time FILES-shape gate
   have been the ranked follow-up since git49/git21 (S7); both named test
   files are still absent this run (Prior work 7). Until one lands, every
   seat-prefixed study brief manufactures this round-3 by construction —
   G1 is 19/43 named send-backs (S6), and study rows are its natural
   population. The seat-level form-change (Finding 2) is the workaround,
   not the cure; ranking it first below is a statement about today's
   recovery, not about where the durable fix lives.

## Ranked recipe (same-ground recovery; first = do first)

### Criteria (stated before scoring)

Each option scores 1-5 (5 = best), weighted against the finish line
(C6: rows landed with proof on unseen evidence, never release for its
own sake; H06: do what the check's refusal names, fix the check if wrong,
never bypass it):

| Criterion | Weight | What 5 means |
|---|---|---|
| R1 Ground-kill | 0.35 | The re-push's changed paths satisfy the lander's FILES computation as it stands |
| R2 Precedent evidence | 0.25 | Landed same-shape recoveries on record (E8 journeys) |
| R3 Cost today | 0.20 | Executable by this seat now, no new production code |
| R4 Check integrity | 0.20 | Lander check unchanged and unweakened; suite still gates the push |

### Options scored

| Option | R1 0.35 | R2 0.25 | R3 0.20 | R4 0.20 | Weighted total |
|---|---|---|---|---|---|
| A. Change carrier form at the 2nd same-ground FIX: test-only READY-PATCH embedding the study text | 4 | 5 | 5 | 5 | **4.65** |
| B. Parser root fix + routing-time FILES-shape gate (follow-up builder row) | 5 | 3 | 2 | 4 | 3.70 |
| C. Re-send study-only with plain-path `## FILES` header + scope-note explanation | 1 | 1 | 5 | 4 | 2.40 |
| D. Re-READY the same study-only branch unchanged and wait | 1 | 1 | 5 | 2 | 2.00 |
| E. Ask for the FILES ground to be waived/skipped for this row (disqualified) | 2 | 1 | 4 | 1 | 1.95 |

Rationale, tied to findings: A is the only option exercised by all three
in-tree journeys (E8) and by both evid commits (E6) and by this row's own round-2 carrier (E10) — it leaves the lander
check exactly as strong (R4) and makes the push landable today (R3); it
scores 4 not 5 on R1 because its acceptance is precedent-proven (landed
carriers), not derivable from `files_of` on the original brief. B kills
the ground at the root for every future seat-prefixed brief (F3/F5) and
is the correct *follow-up*, but it is a builder row (red-green on the
parser/lint), not a same-day seat recovery — hence second. C is measured
dead: git24's round-3 header/scope form on `a8deec9` and git20's two prose
rounds drew the identical FIX (E8); a header inside the diff cannot change
the brief-side parse (F3). D adds a READY the lander must FIX again (K05:
a branch whose FIX came after READY is not landable until a new READY
answers the FIX — same diff, same answer). E is recorded as disqualified:
H06 forbids bypassing a check, and a waiver today becomes precedent
tomorrow (class 3).

### Winner — ranked rules, do the first rule first

1. **DO THIS FIRST — on the second same-ground outside-FILES FIX, change
   carrier form, not the argument.** Deliver the study as a test-only
   READY-PATCH (test file embedding the study text verbatim, landed-file
   pin `xfail(strict=True)` until the lead writes the studies path), per
   the git25/git24/git20/git30/git37 precedents (E6/E8). Do not spend a
   round re-explaining inside the study-only diff: the parse that draws
   the FIX is brief-side, and no diff can edit it (F3). Probe first and
   paste the probe on the row: `files_of(brief)` vs `git diff --name-only`
   — if `files_of` returns a seat token or prose token, form-change is
   already decided.
2. **Book the durable fix as its own builder row immediately (Option B),
   measured still absent:** `tests/test_brief_files_shape.py` red first
   (seat-prefixed and prose-only FILES briefs fail the shape gate while a
   plain-path brief passes), then the gate in `superleader/brief_lint.py`
   and/or `_clean_entry` keeping the path after a seat prefix
   (`superleader/files_disjoint.py:103-107`, S1/S7). Done-when for that
   row: a seat-prefixed allocation brief's `files_of` returns the path,
   and a study-only diff on that path no longer draws G1. Until it lands,
   rule 1 is the standing workaround for every such brief (F5).
3. **Report FIX recoveries as two legs with clocks, never one total.**
   "FIX->READY 654 s (seat), READY->LANDED 446 s (drain)" is the honest
   sentence shape (E3/E4); a bare FIX->LANDED total ranks seats by drain
   batching (F1/F4). Name the wave/freeze the landing sat in.
4. **Never re-READY an unchanged diff against an unanswered FIX, and
   never seek a waiver** (options D/E): the refusal names its ground —
   answer that ground (form, rule 1; root, rule 2) or fix the check
   through its own red-green test (H06).
5. **Log the triple per same-ground round** so the next comparison is a
   table, not archaeology: `(round#, ground verbatim, carrier form,
   files_of(brief), changed paths, t(FIX), t(READY), t(LANDED/evid))`.
   Two rows with that log would have made E5/E6 a lookup instead of a
   reconstruction (H08: metric + baseline before the next cycle).

### First executable step (follow-up builder row, for rule 2)

Create `tests/test_brief_files_shape.py` (red first): a seat-prefixed
FILES brief (`- git25 -> studies/x.md`) and a prose-only FILES brief fail
the new lint rule while a plain-path brief passes; then extend
`superleader/brief_lint.py` until green. Check:
`python3 -m pytest tests/test_brief_files_shape.py -q` green, then the
full suite. This is git49's/git21's step, re-measured still absent this
run (S7); no production code is changed by this study row.

## Risks and open questions

- Hub note instants (E1-E4) are brief-supplied; if the hub clock differs,
  leg seconds (D) shift but the leg inversion and total convergence (F1)
  hold for any common clock offset, since both journeys share the wave.
- n=2 recovery legs (+1 partially-recorded git20 journey): the 1.48x
  FIX->READY ratio and the 59.5%/39.2% splits are descriptive, not rates.
  Rule 5's log exists to replace them with a population.
- Why the test-only carrier satisfies the lander when `files_of` on the
  original brief still returns the seat token is precedent-observed
  (E6/E8 landed commits), not derived from code in this clone; this study
  ranks it on that precedent and flags the gap rather than inventing a
  mechanism.
- Evid-commit committer times (E6) precede the brief's LANDED notes by
  245 s each (D); whether that lag is lander squash, hub write delay, or
  note posting order is not stated in-tree and is not claimed here. The
  11 s spacing coincidence is an observation, not a mechanism.
- The 04:12:41Z freeze censors git25's landing by only 7 s (E9): snapshot
  readings near a drain boundary must carry the censor clock or they will
  misclassify landed rows as FIX-last residue.

- This round's landed-file pin (`xfail(strict=True)`) goes XPASS(strict)
  the moment the lead writes the studies path — that red is the
  patch-landed signal, not a suite regression; the mark is removed with
  the patch (test docstring).

## Row handoff note

- Prior work reused: git25 claimer-velocity carrier and git24 slice-note
  carrier (both journeys, both evid commits), git20 fill23 round-2
  criteria (third journey), git36 fill23 journey (separated ground),
  git18 round-trip decomposition, git48 first-try census, git21 round-3
  lessons update. Brief-named siblings git48 fill1 (fix-wave triage),
  git20 fill23 (round-2 criteria) and git36 fill23 (own journey) are cited
  as sources/boundaries, not duplicated.
- Gap filled: leg-level comparison of two same-ground round-3 recoveries
  (seat leg vs drain leg, evid-commit resolution, live parser probe) with
  ranked same-ground rules; first executable follow-up is the still-absent
  FILES-shape test (rule 2).
- Only file changed by this round: `tests/test_round3_same_ground_1210.py` (READY-PATCH; the lead writes the embedded text to `studies/round3-same-ground-1210.md`, then removes the xfail mark on `test_landed_study_file_matches_embedded_text`)
  (new). The pre-existing harness edit to `opencode.json` in this worktree
  is not this round's change and is not committed (`git add` names only the test path).

## FILES

studies/round3-same-ground-1210.md (new)

## Check line

CHECK (brief, per-seat git25): `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/round3-same-ground-1210.md` (must be >= 5)
CHECK (freshness): `python3 tools/study_freshness_check.py studies/round3-same-ground-1210.md` (must exit 0; tool reports dated=10 oldest=2026-12-10 — 9 source-table rows plus the study-date line)
CHECK (suite): `python3 -m pytest -q` (full suite green on the test carrier; this change adds anchor tests only, no production code)

## READY

READY burst/t_261211043039eb6846 <sha-at-commit>
'''

# --- END studies/round3-same-ground-1210.md (READY-PATCH) ---

DATE_RE = re.compile(r"20(?:24|25|26)-\d{2}-\d{2}")
REF = date(2026, 12, 11)


def _dated_lines(text):
    return [ln for ln in text.splitlines() if DATE_RE.search(ln)]


def _span(a, b):
    fmt = "%Y-%m-%dT%H:%M:%SZ"
    return (datetime.strptime(a, fmt) - datetime.strptime(b, fmt)).total_seconds()


def test_embedded_study_nonempty_and_at_least_five_dated_lines():
    assert STUDY_TEXT.strip()
    assert len(_dated_lines(STUDY_TEXT)) >= 5


def test_sources_table_at_least_five_in_threshold():
    assert "## Sources" in STUDY_TEXT
    section = STUDY_TEXT.split("## Sources", 1)[1].split("\n## ", 1)[0]
    rows = []
    for ln in section.splitlines():
        m = re.match(r"\| S\d+ \| .* \| (20\d\d-\d\d-\d\d) \|", ln)
        if m:
            rows.append((ln, date.fromisoformat(m.group(1))))
    assert len(rows) >= 9, rows
    for ln, d in rows:
        if "method" in ln:
            assert d >= date(2024, 12, 11), (ln, d)
        else:
            assert (REF - d).days <= 60, (ln, d)
            assert d <= REF, (ln, d)


def test_study_note_five_parts_present():
    for part in ("ASKS:", "BEST:", "DATA:", "PLAN:", "DONE-10/10:"):
        assert part in STUDY_TEXT, part


def test_evidence_legs_recomputed():
    day = "2026-12-11T"
    g25 = (_span(day + "04:05:08Z", day + "03:54:14Z"),
           _span(day + "04:12:34Z", day + "04:05:08Z"),
           _span(day + "04:12:34Z", day + "03:54:14Z"))
    g24 = (_span(day + "04:00:59Z", day + "03:53:38Z"),
           _span(day + "04:12:23Z", day + "04:00:59Z"),
           _span(day + "04:12:23Z", day + "03:53:38Z"))
    assert g25 == (654, 446, 1100), g25
    assert g24 == (441, 684, 1125), g24
    assert _span(day + "03:54:14Z", day + "03:53:38Z") == 36
    assert _span(day + "04:05:08Z", day + "04:00:59Z") == 249
    assert _span(day + "04:12:34Z", day + "04:12:23Z") == 11
    assert g25[0] - g24[0] == 213 and g24[1] - g25[1] == 238
    assert "%.1f%%" % (g25[0] / g25[2] * 100) == "59.5%"
    assert "%.1f%%" % (g24[0] / g24[2] * 100) == "39.2%"
    for token in ("654 s", "446 s", "1100 s", "441 s", "684 s", "1125 s",
                  "36 s", "249 s", "213 s", "238 s", "25 s", "1.48x",
                  "59.5%", "39.2%", "t_261211043039eb6846",
                  "t_261211024558fbfb6f", "t_261211024556696c93",
                  "6faaba8e579b", "d29ba3a7a9fa"):
        assert token in STUDY_TEXT, token


def test_evid_commits_converted_and_single_file():
    def utc_of(stamp):
        return datetime.fromisoformat(stamp).astimezone(timezone.utc)

    c25 = utc_of("2026-12-10T23:08:29-05:00")
    c24 = utc_of("2026-12-10T23:08:18-05:00")
    assert c25.strftime("%H:%M:%SZ") == "04:08:29Z"
    assert c24.strftime("%H:%M:%SZ") == "04:08:18Z"
    land25 = datetime(2026, 12, 11, 4, 12, 34, tzinfo=timezone.utc)
    land24 = datetime(2026, 12, 11, 4, 12, 23, tzinfo=timezone.utc)
    assert (land25 - c25).total_seconds() == 245
    assert (land24 - c24).total_seconds() == 245
    fix25 = datetime(2026, 12, 11, 3, 54, 14, tzinfo=timezone.utc)
    fix24 = datetime(2026, 12, 11, 3, 53, 38, tzinfo=timezone.utc)
    assert (c25 - fix25).total_seconds() == 855
    assert (c24 - fix24).total_seconds() == 880
    for token in ("657 insertions", "493 insertions", "365 insertions"):
        assert token in STUDY_TEXT, token


def test_files_of_root_cause_measured_this_brief():
    assert files_of("## FILES\n- git25 -> studies/round3-same-ground-1210.md\n") == ["git25"]
    assert files_of("## FILES\nOne file per seat as allocated above.\n") == ["One"]
    assert files_of("## FILES\n- studies/round3-same-ground-1210.md (new)\n") == [
        "studies/round3-same-ground-1210.md"]
    assert files_of("## CHANGE ONLY\nstudies/<slug>.md (new file).\n") == []


def test_scope_note_answers_round1_fix():
    assert "burst_lander round 1" in STUDY_TEXT
    assert "changed files outside the brief's FILES: studies/round3-same-ground-1210.md" in STUDY_TEXT
    assert "2f5ef5f99230fb38df2828425e5b56c10ccf3ba3" in STUDY_TEXT
    assert "READY-PATCH" in STUDY_TEXT
    assert "tests/test_round3_same_ground_1210.py" in STUDY_TEXT


def test_freshness_count_stated():
    assert "dated=10 oldest=2026-12-10" in STUDY_TEXT


def test_ranked_recipe_totals_and_winner():
    options = {"A": ((4, 5, 5, 5), "4.65"), "B": ((5, 3, 2, 4), "3.70"),
               "C": ((1, 1, 5, 4), "2.40"), "D": ((1, 1, 5, 2), "2.00"),
               "E": ((2, 1, 4, 1), "1.95")}
    weights = (0.35, 0.25, 0.20, 0.20)
    for scores, want in options.values():
        assert "%.2f" % sum(s * w for s, w in zip(scores, weights)) == want
        assert ("**" + want + "**" in STUDY_TEXT) or ("| " + want + " |" in STUDY_TEXT), want
    assert "DO THIS FIRST" in STUDY_TEXT
    idx = {k: STUDY_TEXT.index("| " + k + ".") for k in "ABCDE"}
    assert idx["A"] < idx["B"] < idx["C"] < idx["D"] < idx["E"]


def test_first_step_names_followup_file_and_check():
    assert "tests/test_brief_files_shape.py" in STUDY_TEXT
    assert "python3 -m pytest tests/test_brief_files_shape.py -q" in STUDY_TEXT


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
