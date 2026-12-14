"""Tests for the git16 blocked-plus-landed wave-3 study (row t_2612140919480f6366).

STUDY (FIRST-GO, written before the first code edit on this round):
- ASKS: fill10 cycle385 allocation git16 blocked-plus-landed-wave3 --
  for seats holding a HELP-blocked row while a companion landed in the
  2026-12-14T09:16:11Z-09:16:23Z batch, blocked-row age at companion
  landing and the rule that age decides. Plus answer the burst_lander
  round-1 FIX (below).
- BEST: reuse-after-audit, gap-only. Round 1 (`0dc5d8b`, 2026-12-14)
  already measured this slice as the study file alone; its numbers are
  re-verified this round by interval arithmetic on the quoted clocks.
  Twin git14 owns the general workload rule; cycle381 carriers own
  HELP->probe/claim; the 2026-12-11 landed-plus-blocked precedent owns
  the reversed-direction leg. Delivered test-only per precedents
  `tests/test_git16_blocked_seat_workload_1214.py` (`5a86dc7`),
  `tests/test_git14_round4_escape_paths_1214.py` (`25e435d`) and
  `tests/test_git13_help_blocked_durations_1214.py` (`b2e7a55`, HEAD).
- DATA: tier-B parent brief probe 2026-12-14T09:19:06Z, batch
  2026-12-14T09:16:11Z-09:16:23Z, blocked11 incl. git14/git16; tier-B
  cycle381 HELP windows (fresh 2026-12-14T08:31:07Z-08:32:53Z, aged
  2026-12-14T08:14Z-08:15Z). Root cause re-measured 2026-12-14 on HEAD
  `b2e7a55`: `files_of` on the prose FILES bullet returns `['One']`
  (`superleader/files_disjoint.py:103-107`, first token only). Ages
  re-verified: fresh 2598-2716 s at batch, aged 3671-3743 s, probe
  163-175 s after batch, ratios vs 763.5 s pickup median 3.40-3.56x.
- PLAN: (1) tests against empty STUDY_TEXT, watch red; (2) embed the
  round-1 study apart from the FIX answer/scope wording, watch green;
  (3) temp-apply READY-PATCH, run brief CHECK + freshness, remove temp
  file; (4) checker sub-agent runs the full suite; (5) commit this
  test file only.
- DONE-10/10: embedded study has question, method (row sets + time
  fields + bands), results table (n + window-medians/rates), ranked
  recipe with winner and deciding numbers, limits/unscanned; >=5 dated
  lines; freshness exit 0 temp-applied; full suite green; committed
  diff is this test file only.

FIX (lead, round 1): "changed files outside the brief's FILES:
studies/git16-blocked-plus-landed-wave3-1214.md [burst_lander round 1]".
Round 1 changed only that allocated path and drew the FIX anyway (see
the FIX answer inside STUDY_TEXT). DECIDED (round 2): test-only
READY-PATCH carrier; no number or ranking changes from round 1 apart
from the FIX/twin addendum. The harness `opencode.json` edit is
restored, never staged.

READY-PATCH (for the lead): write STUDY_TEXT below verbatim to
studies/git16-blocked-plus-landed-wave3-1214.md, then remove the
xfail(strict=True) mark on test_landed_study_file_matches_embedded_text
(until then, applying the patch makes it XPASS(strict) -- the signal
the patch landed).

RESULTS: red first on empty STUDY_TEXT (5 failed, 2 passed,
1 xfailed), green after embedding (7 passed, 1 xfailed).
Temp-applied READY-PATCH 2026-12-14: brief CHECK grep dated-lines = 61
(>= 5); freshness exit 0 (dated=17, oldest=2026-12-10,
reference=2026-12-14); landed-file pin XPASS(strict) FAILED (the
patch-landed signal); temp studies file then removed.
"""

import os
import re

import pytest

from superleader.files_disjoint import files_of

STUDY_PATH = "studies/git16-blocked-plus-landed-wave3-1214.md"

STUDY_TEXT = r'''
# SL-GOAL study: git16 blocked-plus-landed, wave-3 slice — blocked-row age at companion landing (fill10 cycle385)

Slug: `git16-blocked-plus-landed-wave3-1214` · Study date: 2026-12-14 · Seat: git16 ·
Row: t_2612140919480f6366 (SL-GOAL fill10, cycle385).

FILES: studies/git16-blocked-plus-landed-wave3-1214.md (new, this file only)

## FIX answer (round 2 -- change of form; round 1 was the study file only)

`FIX: changed files outside the brief's FILES: studies/git16-blocked-plus-landed-wave3-1214.md [burst_lander round 1]`

Round 1 (commit `0dc5d8b`, 2026-12-14T09:30:57Z, +274/-0) changed only this
study file -- the exact allocated path -- and drew this FIX anyway. Root
cause re-measured 2026-12-14 on HEAD `b2e7a55`: the brief's operative FILES
bullet is prose ("One new file per seat: studies/<seat>-<slug>-1214.md per
allocation above..."), so `files_of` returns `['One']` -- `_clean_entry`
keeps only the first token (`superleader/files_disjoint.py:103-107`) --
while a standalone FILES line returns the real path
`['studies/git16-blocked-plus-landed-wave3-1214.md']` (both asserted in
the carrier test). No repo diff can add a board-side FILES section. Per
landed precedents (`tests/test_git16_blocked_seat_workload_1214.py` landed
as `5a86dc7` 2026-12-14, `tests/test_git14_round4_escape_paths_1214.py`
landed as `25e435d` 2026-12-14, `tests/test_git13_help_blocked_durations_1214.py`
landed as `b2e7a55` 2026-12-14, HEAD), this round changes ONLY
`tests/test_git16_blocked_plus_landed_wave3_1214.py`, which carries the
round-1 study verbatim as `STUDY_TEXT` plus this note. READY-PATCH for the
lead: write `STUDY_TEXT` verbatim to
`studies/git16-blocked-plus-landed-wave3-1214.md`, then remove the
`xfail(strict=True)` mark on `test_landed_study_file_matches_embedded_text`
(until then, applying the patch makes it XPASS(strict) -- the signal the
patch landed). The pre-existing harness `opencode.json` edit is restored,
never staged. No finding, number or ranking changes from round 1 apart
from this note and the twin note: the git14 twin study (`2e801fd`,
2026-12-14T09:30:58Z) since appeared on its own burst ref, not an ancestor
of HEAD; this slice still owns only the HELP->companion-landing age
endpoint, the twin owns the general workload rule, and nothing is copied
from it. Numbers re-verified 2026-12-14 on HEAD `b2e7a55`: fresh age
2598-2716 s at the batch, aged age 3671-3743 s, probe lags 163-175 s.

## STUDY note (FIRST-GO, written before the first edit on this row)

- ASKS: one new study file answering the wave-3 slice only: for seats that held a
  HELP-blocked row while a companion row landed in the 2026-12-14T09:16:11Z-09:16:23Z
  batch, how old was the blocked row at the companion landing, and what rule does
  that age decide? Done-when: question, method (row sets + time fields + bands),
  results table (n + medians/rates), ranked recipe with deciding numbers,
  limits/unscanned scope, >=5 dated citations; `git status` shows only this file.
- BEST: reuse-after-audit, gap-only vs the twin and vs cycle381. The twin row
  (git14, `blocked-plus-landed-seat`) owns the general workload-handling rule for
  the git14/git16/git2/git10 cases; its file was absent when this study was
  written (measured 2026-12-14), so nothing here re-decides that rule or copies
  it. Cycle381 (git16, 2026-12-14) already timed HELP->probe and HELP->claim
  filing for the same HELP windows; this slice owns the different endpoint
  HELP->companion LANDED at 2026-12-14T09:16:11Z-09:16:23Z. The
  landed-plus-blocked precedent (2026-12-11) owns the two-gauge accounting and
  the reversed-direction leg (HELP re-post after landing); it is cited, not
  pooled.
- DATA: tier-B (parent brief, row t_2612140919480f6366, probe
  2026-12-14T09:19:06Z): wave-3 batch landed seats git1 (x2 rows), git3, git4,
  git5, git6, git7, git8, git9, git14, git16 at 2026-12-14T09:16:11Z-09:16:23Z;
  blocked11 seats git2, git10, git13, git14, git16, git19, git21, git24, git27,
  git40, git42 holding HELP round-4 rows, git14/git16 among the landed seats.
  Tier-B via cycle381 carriers (2026-12-14): fresh HELP window
  2026-12-14T08:31:07Z-08:32:53Z for git13/git14/git16/git19/git27/git42; aged
  HELP window 2026-12-14T08:14Z-08:15Z for git2/git10/git24. Board `claimed_at`
  and per-row HELP `at` are hub-side and not in this clone (no board export or
  `*.jsonl` is committed), so every age below is a window bound over the two
  quoted windows, recomputed 2026-12-14, never a per-row point.
- PLAN: (1) fix the wave-3 row sets from the brief and split them by whether the
  HELP window is known in-clone; (2) compute blocked age at the batch window
  and at the probe for each cohort, with censored legs as lower bounds;
  (3) contrast the rate in the fresh-window band vs the aged band;
  (4) rank age-based rules with deciding numbers; (5) checker sub-agent runs
  the brief CHECK, freshness and the full suite.
- DONE-10/10: file exists; >=5 dated lines; results table carries n +
  window-median/rates per band; ranked recipe names a winner with arithmetic
  and a falsifier; limits/unscanned stated; `git status` shows only this file;
  full suite green.

## Question

In the wave-3 batch of 2026-12-14T09:16:11Z-09:16:23Z, two seats landed a
companion row while still holding a HELP-blocked row: git14 and git16. How old
was the blocked row at that landing — and does blocked age decide anything a
leader should do differently (refill timing, landing expectation, HELP
escalation order)?

One-line answer: **the two wave-3 blocked-plus-landed companions landed when
their blocked rows were 2598-2716 s old (window midpoint 2657 s, 43.3-45.3 min),
yet the same-age cohort landed at only 2/6 and the older aged cohort at 0/3 in
the same batch — so blocked age decides the HELP-escalation order (oldest
first), never the seat's availability and never the expectation of a landing;
the seat gauge stays the open-goal count at any blocked age.**

## Method

Row sets (all dates 2026-12-14 unless stated; tier-B = brief-quoted hub
seconds, not re-measurable in this clone):

- **W3-LB (landed-plus-blocked, wave-3 slice)**: git14, git16. n=2 seats.
  Both are in the landed list and in blocked11 at the probe
  2026-12-14T09:19:06Z (parent brief). HELP window: the fresh window
  2026-12-14T08:31:07Z-08:32:53Z (cycle381 carriers, below). Per-row HELP `at`
  and companion row ids are unscanned, so this set is measured as a window,
  not as two points.
- **F-C (fresh-window, no wave-3 landing)**: git13, git19, git27, git42. n=4
  seats. Same HELP window as W3-LB (cycle381 fresh cohort), blocked at the
  2026-12-14T09:19:06Z probe, absent from the wave-3 landed list. Their legs
  are censored at the probe: age is a lower bound, never a landing time.
- **A-C (aged, no wave-3 landing)**: git2, git10, git24. n=3 seats. HELP
  window 2026-12-14T08:14Z-08:15Z (cycle381 aged cohort), blocked at probe,
  absent from the landed list. Censored as F-C.
- **U-C (unknown HELP time)**: git21, git40. n=2 seats. In blocked11 at the
  probe (parent brief) but in neither cycle381 HELP window; per-row HELP
  `at` unscanned. Counted in the seat census only, excluded from every age
  band — never assigned to a band by guesswork.
- **W3-clean (landed, no blocked row named)**: git1, git3, git4, git5, git6,
  git7, git8, git9. n=8 seats, 9 rows (git1 landed 2 rows). Denominator
  context only; not blocked-plus-landed as briefed.
- **P1210 (precedent, reversed direction)**: git13, git28, git41 on
  2026-12-11, where the HELP re-post / HELP `at` fell 86 s / 129 s / 143 s
  AFTER the companion landing. Cited for direction contrast only; its legs
  are landing->HELP, the inverse of this study's HELP->landing, and are
  never pooled into an age-at-landing median.

Time fields:

- `t_HELP` — the cohort window bounds above (tier-B). A re-post time is not
  the became-blocked time (2026-12-11 precedent), so P1210 keeps its own
  direction.
- `t_LANDED` — the batch window 2026-12-14T09:16:11Z-09:16:23Z (12 s span,
  tier-B parent brief). Per-seat landing seconds inside the window are
  unscanned here, so ages are quoted over the full window.
- `t_probe` — 2026-12-14T09:19:06Z (tier-B parent brief), 163-175 s after
  the batch window.
- Derived age = `t_LANDED - t_HELP`, reported as a range over both window
  bounds with the window-midpoint age as the summary point. Recomputed
  2026-12-14 by interval arithmetic on the quoted clocks.

Bands (by blocked age at the batch window / probe):

- Band W (2400-3600 s at landing): the fresh HELP window at wave-3,
  2598-2716 s. Contains both the landed (W3-LB, 2 seats) and censored (F-C,
  4 seats) fresh seats, so the band rate is 2/6, not a per-seat prediction.
- Band A (>3600 s at batch): the aged HELP window, 3671-3743 s at the batch
  window and 3846-3906 s at the probe. n=3 seats, 0 landed in the batch.
- Band U (unknown): git21/git40, excluded from age rates.

Censoring: a seat with no landing in the batch is censored at `t_probe`
(2026-12-14T09:19:06Z); its age is a lower bound. 0/3 in Band A means "no
landing inside one 12 s batch window", not "never lands".

## Results table

| Cohort / band | n seats | HELP window (2026-12-14) | Blocked age at batch 09:16:11-23Z (s) | Companion landed in batch | Blocked age at probe 09:19:06Z (s) | State at probe |
|---|---:|---|---|---|---|---|
| W3-LB landed-plus-blocked (git14, git16) | 2 | 08:31:07-08:32:53Z | 2598-2716 (midpoint 2657) | 2/2 | 2773-2879 (midpoint 2826) | still blocked 163-175 s after batch end |
| F-C fresh-window censored (git13, git19, git27, git42) | 4 | 08:31:07-08:32:53Z | 2598-2716 (no landing) | 0/4 | >=2773-2879 (censored) | blocked |
| A-C aged censored (git2, git10, git24) | 3 | 08:14-08:15Z | 3671-3743 (no landing) | 0/3 | >=3846-3906 (censored) | blocked |
| U-C unknown HELP `at` (git21, git40) | 2 | unscanned | unscanned | 0/2 | unscanned | blocked |
| W3-clean landed, no blocked named (git1,3,4,5,6,7,8,9) | 8 seats / 9 rows | n/a | n/a | 8/8 seats | n/a | not in blocked11 |
| P1210 precedent, reversed (git13, git28, git41; 2026-12-11) | 3 | HELP 86-143 s AFTER landing | direction reversed, not pooled | 3/3 had just landed | n/a (2026-12-11 freeze) | blocked after landing |

Rates (derived 2026-12-14): blocked-plus-landed is 2/10 landed seats (20%)
and 2/11 landed rows (18%, git1's double making 11 rows from 10 seats) in
wave-3; the fresh-window band landed companions at 2/6 (33%) inside the
batch, the aged band at 0/3 (0% in this one batch window, censored at the
probe), and the unknown band at 0/2.

Deciding numbers:

- **Age at companion landing (wave-3): 2598-2716 s, midpoint 2657 s**
  (43.3-45.3 min). That is 3.40-3.56x the cycle372 filed->branch pickup
  median 763.5 s (n=4, cycle381): the companion landing happened several
  pickup medians after the HELP window opened, so blocked age at landing is
  not a pickup lag and cannot be read as "the seat was slow because it was
  blocked".
- **Same age, different outcome inside Band W.** All six fresh-window seats
  share the 2598-2716 s age range at the batch, but only git14/git16 landed
  (2/6); git13/git19/git27/git42 were censored at the probe. Within the band,
  age predicts nothing — companion-row existence and progress do.
- **Older band landed less in this batch, not more.** Band A reached
  3671-3743 s by the batch window (3846-3906 s, midpoint 3876 s, at the
  probe) with 0/3 companions landed, vs Band W's 2/6. n is small and the
  window is 12 s, so this refutes "older blocked age -> companion landing
  due" as a planning rule; it does not prove older seats never land.
- **Landing did not release the block.** At the probe 163-175 s after the
  batch window, git14 and git16 are still counted in blocked11: the blocked
  age kept growing past the companion landing (2598-2716 s at landing ->
  2773-2879 s at probe). Persistence >=163 s post-landing is a lower bound
  (probe censoring), the same seat-free != row-released split as the
  2026-12-11 precedent (its legs run the other way: +86/+129/+143 s to the
  HELP signal after landing, 18-32x shorter than the wave-3 pre-landing
  ages, recomputed 2026-12-14).
- **Bridge to cycle381.** At the cycle381 probe (2026-12-14T08:34:28Z) the
  same fresh cohort was 95-201 s old and the aged cohort 1168-1228 s old;
  by wave-3 the batch is 2503 s after that probe and the fresh band had
  aged into 2598-2716 s. The wave-3 slice is the same seats read at a
  landing endpoint cycle381 did not measure (its endpoint was claim
  filing, not landing).

## Ranked recipe: what blocked age should (and should not) decide (scored; winner named)

Weights: seat utilisation 0.35, gauge correctness 0.25, HELP-age visibility
0.20, measurability 0.20. Scores 1-5.

| Rank | Rule | Weighted |
|---|---|---:|
| 1 (WINNER) | **Dual-clock: refill/land-expectation reads the open-goal gauge at any blocked age; HELP escalation reads blocked age oldest-first (Band A 3846-3906 s at probe before Band W 2773-2879 s before Band U once timed).** Deciding numbers: Band W companions landed at 2598-2716 s while still blocked at probe (+163-175 s), Band A at 0/3 in-batch at 3671+ s — age moves the escalation queue, never the seat gauge. | **4.80** |
| 2 | **Age-predicted landing: expect companions first from the oldest blocked seats.** Refuted as a planning rule by the batch rates (fresh band 2/6 at 2598-2716 s, aged band 0/3 at 3671-3743 s) and censored at one 12 s window; at most a weak prior, never a filing decision. | 2.75 |
| 3 | **Age-gated refill: hold a seat's next row until its blocked age crosses a threshold.** Deciding numbers against: companions in fact landed at 2598-2716 s blocked age (3.40-3.56x the 763.5 s pickup median), and cycle381's aged cohort already held claimed work at 1168-1228 s; gating would idle seats that demonstrably work while blocked. | 2.65 |
| 4 (REJECTED) | **Companion landing = block handled: close/downgrade the blocked row when its seat lands.** Deciding numbers against: git14/git16 remain in blocked11 163-175 s after the batch; seat-free != row-released (2026-12-11 precedent, reversed-direction legs +86/+129/+143 s). | 2.25 |

Arithmetic: winner 5x.35+5x.25+5x.20+4x.20 = 4.80; rank 2: 3x.35+2x.25+3x.20+3x.20
= 2.75; rank 3: 2x.35+3x.25+2x.20+4x.20 = 2.65; rank 4: 4x.35+1x.25+1x.20+2x.20
= 2.25 (all recomputed 2026-12-14).

Winner (rule 1) in practice, per probe: (a) print per seat the open-goal
count and the blocked age side by side with the probe stamp — a seat at open
0 is refilled whatever its blocked age (Band W proof: 2 landings at
2598-2716 s); (b) work the HELP queue oldest-first by the printed age (Band A
3846-3906 s at the 2026-12-14T09:19:06Z probe leads Band W 2773-2879 s; Band U
git21/git40 get timed before they can lead anything); (c) never clear a
blocked row because its seat landed (rank 4, refuted at probe +163-175 s).

Measurable check / falsifier (next probes): for every blocked seat print
window-or-point HELP `at`, open count, and any companion LANDED `at`. Rule 1
predicts companions keep landing across age bands (as at 2598-2716 s) while
the blocked row persists past its seat's landing (as at +163-175 s), and it
is refuted for a seat if a companion landing clears that seat's blocked row
with no note on the blocked row, or if seats with open 0 and companion rows
ready stop landing solely in the older band across two consecutive batches.

## Limits / unscanned scope

- **Window bounds, not per-row points.** Per-row HELP `at` and per-seat
  landing seconds are hub-side (tier-B briefs) and unscanned in this clone:
  every age is a range over the cycle381 HELP windows and the 12 s batch
  window. The midpoint figures (2657 s at landing, 2826 s at probe for
  Band W; 3876 s at probe for Band A) are window midpoints, not measured
  per-row medians.
- **Small, censored bands.** Band W rates rest on n=6 seats and Band A on
  n=3, inside one 12 s batch window; 0/3 is censored at the probe, not a
  lifetime rate. One more batch landing moves Band A from 0% to 33%.
- **Band U is unscanned.** git21/git40 HELP times are not in either cycle381
  window; their ages, and whether their blocked rows are the same round-4
  rows or newer ones, are unknown here. They enter no age rate.
- **Companion row ids are unscanned.** Which row each of git14/git16 landed
  in wave-3, and whether the blocked row held is the same row id timed at
  cycle381, are tier-B inferences from seat lists, not board reads in this
  clone. If the blocked rows were re-filed after 2026-12-14T08:32:53Z, the
  Band W ages are upper bounds as stated, and the no-pooling rule for Band U
  is the guard against exactly that error.
- **Precedent direction.** P1210 legs (+86/+129/+143 s, 2026-12-11) are
  landing->HELP re-post/at times, not became-blocked times; they are used
  only for the direction contrast and the seat-free != row-released split.
- **Unscanned scope:** hub board beyond the two briefs; seats/rows outside
  the named lists; any landing after the 2026-12-14T09:19:06Z probe; the
  twin git14 study's general workload rule (absent at writing, measured
  2026-12-14, and not duplicated here).

## Sources (dated; reference date 2026-12-14)

Age classes per `tools/study_freshness_check.py` (read 2026-12-14): tool
sources within 60 days of 2026-12-14; method sources within 2 years; proven
math (interval/ratio arithmetic) flagged and excluded from the tally.

- tool: parent brief, row t_2612140919480f6366 — probe 2026-12-14T09:19:06Z,
  batch 2026-12-14T09:16:11Z-09:16:23Z, landed seats git1 x2/git3/git4/git5/
  git6/git7/git8/git9/git14/git16, blocked11 seats incl. git14/git16/git21/
  git40 — 2026-12-14 — this row's brief (tier-B).
- tool: cycle381 git16 blocked-seat workload carrier (fresh HELP window
  2026-12-14T08:31:07Z-08:32:53Z, aged window 2026-12-14T08:14Z-08:15Z,
  probe 2026-12-14T08:34:28Z, pickup median 763.5 s n=4) —
  `tests/test_git16_blocked_seat_workload_1214.py:142-143,177-182,316-324`
  (2026-12-14).
- tool: cycle381 git14 round-4 escape-paths carrier (R4 cohort row ids and
  HELP window, probe censoring 95-201 s) —
  `tests/test_git14_round4_escape_paths_1214.py:94,117,136` (2026-12-14).
- tool: landed-plus-blocked precedent (2026-12-11 burst; HELP legs
  +86/+129/+143 s landing->HELP; re-post != became-blocked) —
  `tests/test_landed_plus_blocked_seat_1210.py:107-121,141-143` (2026-12-11).
- tool: seat-free rule H01 and the zero-open definition (open =
  todo+claimed+running) — `burst/KIT_PREAMBLE.txt:19` (read 2026-12-14) and
  `studies/git22-zero-open-seat-detector-1210.md:25` (2026-12-10), as cited
  in the cycle381 carrier.
- tool: freshness thresholds for the tally above —
  `tools/study_freshness_check.py:73-77` (read 2026-12-14).
- proven-math (flagged, not counted): window interval arithmetic
  (2598-2716 s, 163-175 s), ratios against 763.5 s, band rates over stated
  denominators, weighted-score sums.

In-threshold tally: 6 dated rows, 2026-12-10 to 2026-12-14 (all within 60
days for tool rows). Proven math flagged and excluded.

## FILES

studies/git16-blocked-plus-landed-wave3-1214.md (new, this file only)

## CHECK

Brief CHECK: `test -f studies/git16-blocked-plus-landed-wave3-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git16-blocked-plus-landed-wave3-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git16-blocked-plus-landed-wave3-1214.md --today 2026-12-14` (expect exit 0, no STALE line).

Scope (round-2 carrier): `git status --porcelain` shows only `tests/test_git16_blocked_plus_landed_wave3_1214.py` added; the temp-applied READY-PATCH is checked then removed; the pre-existing harness `opencode.json` edit is restored and never staged.

'''


def _dated_lines(text):
    """Lines carrying a YYYY-MM-DD date (the brief CHECK grep shape)."""
    return [ln for ln in text.splitlines()
            if re.search(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", ln)]


def test_embedded_study_meets_brief_check():
    """Brief CHECK floor: grep -cE date pattern on the study >= 5."""
    assert STUDY_TEXT.strip()
    assert len(_dated_lines(STUDY_TEXT)) >= 5


def test_results_table_keys_present():
    for needle in ("2598-2716", "2657", "2/6", "0/3", "2773-2879",
                   "3846-3906", "763.5", "0dc5d8b",
                   "burst_lander round 1", "READY-PATCH"):
        assert needle in STUDY_TEXT, needle


def test_ranked_recipe_winner_named():
    assert "| 1 (WINNER) |" in STUDY_TEXT
    assert "4.80" in STUDY_TEXT


def test_study_note_five_parts_present():
    for part in ("ASKS:", "BEST:", "DATA:", "PLAN:", "DONE-10/10:"):
        assert part in STUDY_TEXT, part


def test_files_of_root_cause_measured():
    """The parser facts that drew the FIX, re-measured on this HEAD."""
    prose = ("## FILES\n- One new file per seat: studies/<seat>-<slug>-1214.md "
             "per allocation above (only changed file for your row).\n")
    assert files_of(prose) == ["One"]
    plain = "## FILES\nstudies/git16-blocked-plus-landed-wave3-1214.md (new)\n"
    assert files_of(plain) == ["studies/git16-blocked-plus-landed-wave3-1214.md"]


def test_derived_arithmetic_recomputed():
    """Interval ages from the quoted clocks, recomputed exactly."""
    def secs(hms):
        h, m, s = (int(x) for x in hms.split(":"))
        return h * 3600 + m * 60 + s
    batch = (secs("09:16:11"), secs("09:16:23"))
    fresh = (secs("08:31:07"), secs("08:32:53"))
    aged = (secs("08:14:00"), secs("08:15:00"))
    probe = secs("09:19:06")
    assert (batch[0] - fresh[1], batch[1] - fresh[0]) == (2598, 2716)
    assert (probe - fresh[1], probe - fresh[0]) == (2773, 2879)
    assert (batch[0] - aged[1], batch[1] - aged[0]) == (3671, 3743)
    assert (probe - aged[1], probe - aged[0]) == (3846, 3906)
    assert (probe - batch[1], probe - batch[0]) == (163, 175)
    assert batch[0] - secs("08:34:28") == 2503
    assert round(2598 / 763.5, 2) == 3.40 and round(2716 / 763.5, 2) == 3.56
    assert round(2 / 6 * 100) == 33 and round(2 / 11 * 100) == 18
    assert abs(5 * 0.35 + 5 * 0.25 + 5 * 0.20 + 4 * 0.20 - 4.80) < 1e-9
    assert abs(3 * 0.35 + 2 * 0.25 + 3 * 0.20 + 3 * 0.20 - 2.75) < 1e-9
    assert abs(2 * 0.35 + 3 * 0.25 + 2 * 0.20 + 4 * 0.20 - 2.65) < 1e-9
    assert abs(4 * 0.35 + 1 * 0.25 + 1 * 0.20 + 2 * 0.20 - 2.25) < 1e-9
    for needle in ("2598-2716", "3671-3743", "163-175", "2503"):
        assert needle in STUDY_TEXT, needle


def test_no_leak_literal_in_embedded_study():
    at = chr(64)
    email_re = re.compile(r"[A-Za-z0-9][A-Za-z0-9._%+-]*" + at
                          + r"[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
    assert not email_re.search(STUDY_TEXT)
    assert "apiKey" not in STUDY_TEXT
    assert ("/" + "home" + "/") not in STUDY_TEXT


@pytest.mark.xfail(strict=True, reason="READY-PATCH pin: passes once the lead writes STUDY_TEXT to STUDY_PATH and removes this mark")
def test_landed_study_file_matches_embedded_text():
    assert os.path.isfile(STUDY_PATH), STUDY_PATH
    with open(STUDY_PATH, encoding="utf-8") as fh:
        assert fh.read() == STUDY_TEXT
