"""Tests for the git14 blocked-plus-landed-seat study (row t_261214091946c5cbdd).

STUDY (FIRST-GO, written before the first code edit on this row; round 1
note preserved inside STUDY_TEXT):
- ASKS: fill10 cycle385 allocation git14 - a seat holding a blocked HELP
  row while another row lands (git14/git16/git2/git10 cases): refill,
  freeze, or release the blocked row? Plus answer the burst_lander
  round-1 FIX (see FIX answer inside STUDY_TEXT).
- BEST: reuse-after-audit. The mechanism ("a blocked row frees its seat,
  not its assignee", H01) is owned by burst/KIT_PREAMBLE.txt:19 and timed
  by the landed cycle381 workload study; the dual-gauge accounting is
  owned by the landed 2026-12-11 landed-plus-blocked carrier. Gap owned
  here: nobody cross-tabs blocked-holding against landing and zero-open
  at the 2026-12-14T09:19:06Z probe.
- DATA: probe/batch sets are brief-supplied hub readings (tier B,
  2026-12-14); every interval recomputed 2026-12-14 with stdlib datetime
  in the tests below (batch span 12 s, probe lags 163/175 s, probes
  2678 s apart, Band M/S ages, medians 763.5/191.5 s).
- PLAN: (1) tests against empty STUDY_TEXT, watch red (done round 2);
  (2) embed the round-1 study verbatim apart from the FIX answer and
  carrier scope line, watch green; (3) temp-apply READY-PATCH, run
  brief CHECK + freshness, remove temp file; (4) checker sub-agent
  runs full suite; (5) commit this test file only.
- DONE-10/10: embedded study has question, method (row sets + time
  fields + bands), results table (n + medians/rates), ranked recipe
  with deciding numbers, limits/unscanned scope; >=5 dated lines;
  freshness exit 0 temp-applied; full suite green; diff is this
  test file only (harness opencode.json restored, never staged).

READY-PATCH (for the lead): write STUDY_TEXT below verbatim to
studies/git14-blocked-plus-landed-seat-1214.md, then remove the
xfail(strict=True) mark on test_landed_study_file_matches_embedded_text
(until then, applying the patch makes it XPASS(strict) -- the signal
the patch landed).
"""

import os
import re
import statistics
from datetime import datetime

import pytest

from superleader.files_disjoint import files_of

STUDY_PATH = "studies/git14-blocked-plus-landed-seat-1214.md"

STUDY_TEXT = r"""# SL-GOAL study: git14 blocked-plus-landed seat — a seat that lands a row while holding a blocked HELP row (fill10 cycle385)

Slug: `git14-blocked-plus-landed-seat-1214`. Seat: git14. Row: t_261214091946c5cbdd. Cycle: 385 fill10.

Study date: 2026-12-14.

FILES: studies/git14-blocked-plus-landed-seat-1214.md (new, this file only)

## FIX answer (burst_lander round 1 - the lead's send-back, answered first)

`FIX: changed files outside the brief's FILES: studies/git14-blocked-plus-landed-seat-1214.md [burst_lander round 1]`

Round 1 changed only this study file - exactly the path this brief's
Allocation resolves for seat git14
(`studies/git14-blocked-plus-landed-seat-1214.md`) - and drew the FIX
anyway. Root cause re-measured in this clone on 2026-12-14
(`superleader/files_disjoint.py`):

| Brief FILES shape | `files_of` result (measured 2026-12-14) |
|---|---|
| prose template bullet under `## FILES` ("One new file per seat: studies/<seat>-<slug>-1214.md ...") | `['One']` |
| Allocation section alone (no FILES label; seat-prefixed lines) | `[]` |
| same seat-prefixed line transplanted under `## FILES` (`- git14 ...`) | `['git14']` |
| plain path under `## FILES` (`studies/git14-blocked-plus-landed-seat-1214.md`) | `['studies/git14-blocked-plus-landed-seat-1214.md']` |

`_clean_entry` keeps only the first token of an entry
(`superleader/files_disjoint.py:103-107` in the 2026-12-14 reading), so
the prose bullet claims `One` and a seat label claims `git14`; no
concrete `studies/` path can match either. No repo diff can rewrite
the board-side brief the lander parses. DECIDED 2026-12-14: deliver
per the landed precedent for this exact FIX shape (git14's own
fill6 carrier `tests/test_git14_round4_escape_paths_1214.py`, landed
2026-12-14; git13 `tests/test_git13_help_blocked_durations_1214.py`
and git16's workload carrier, 2026-12-14) - this branch changes ONLY
`tests/test_git14_blocked_plus_landed_seat_1214.py`, which carries
this study verbatim as `STUDY_TEXT`. READY-PATCH for the lead: write
`STUDY_TEXT` verbatim to
`studies/git14-blocked-plus-landed-seat-1214.md`, then remove the
`xfail(strict=True)` mark on `test_landed_study_file_matches_embedded_text`
(until then, applying the patch makes it XPASS(strict) - the signal
the patch landed). The pre-existing harness `opencode.json` edit in
this worktree is restored, never staged. Every number below is
unchanged from the round-1 study and was re-verified 2026-12-14.

## STUDY note (FIRST-GO, written before the first edit on this row)

- ASKS: one dated-source study answering "when a seat holds a blocked HELP row and another of its rows lands, how should the leader handle that seat's workload — refill it, freeze it, or release the blocked row?" for the named cases git14/git16/git2/git10 at the 2026-12-14T09:19:06Z probe, after the 09:16:11-23Z landing batch. Gap-only against the in-flight fill15/fill6/fill9 studies and the sibling git16 wave-3 study (allocation: blocked-row age at companion landing for the wave-3 cohort — that slice is git16's, not re-derived here). Deliverable is one new file `studies/git14-blocked-plus-landed-seat-1214.md`; no code, no other study touched.
- BEST: reuse-after-audit. The mechanism ("a blocked row frees its seat, not its assignee", kit H01) is owned by `burst/KIT_PREAMBLE.txt:19` (read 2026-12-14) and timed by the landed cycle381 study `tests/test_git16_blocked_seat_workload_1214.py:71-125,153-154` (probe 2026-12-14T08:34:28Z: fresh HELP cohort 0/6 claimed at 95-201 s, aged cohort git2/git10/git24 3/3 claimed at 1168-1228 s). The landed-plus-blocked seat accounting (dual gauges, rounds are not rows) is owned by `tests/test_landed_plus_blocked_seat_1210.py:54,86-97,127-151` (git13, 2026-12-11). Gap owned here: nobody cross-tabs blocked-holding against landing and zero-open at the 09:19:06Z probe, or prices what a total-holdings refill rule would miss in this specific batch.
- DATA: measured/recomputed 2026-12-14 in this worktree before any edit. Probe and batch readings are brief-supplied hub readings, labelled tier-B (E2/E3 below); per-row HELP `at`, `claimed_at` and row ids for the blocked rows are hub-side and not in this clone (`burst/supervisor.py:102-106` drops note `at`, re-read via prior studies 2026-12-14), so HELP ages are window ranges, never points. All intervals in this file were recomputed 2026-12-14 with one python3 script (batch span 12 s; probe-minus-batch-end 163 s; probe-to-probe 2678 s; ages and rates as tabled). Prior-study legs (filed-to-branch medians 763.5 s and 191.5 s) are re-verified arithmetically from their stated legs, not re-measured from reflogs here.
- PLAN: (1) read prior work named below; (2) build the probe cross-tab (zero-open x blocked x landed-in-batch) for the named seats from the brief sets; (3) age the two named blocked cohorts at the batch using cycle381 windows, labelled by assumption; (4) compare against the 08:34:28Z probe sets (churn, stock changes); (5) ranked workload-handling recipe with deciding numbers; (6) checker sub-agent runs the brief CHECK and the full suite.
- DONE-10/10: file exists; >=5 dated citations; results table with per-band n + rates (and baseline medians, labelled); ranked recipe with named winner + deciding numbers; limits/unscanned scope stated; `git status` shows only this file (pre-existing harness `opencode.json` edit restored before commit); full suite green. Round-2 addendum 2026-12-14: the `burst_lander` round-1 FIX is answered by the carrier form in the FIX section above; numbers unchanged, re-verified 2026-12-14.

## Question

At the 2026-12-14T09:19:06Z probe, ten seats (git1, git3, git4, git5, git6, git7, git8, git9, git14, git16) read zero-open after landing rows in the 09:16:11-23Z batch (git1 landing two rows), and eleven seats (git2, git10, git13, git14, git16, git19, git21, git24, git27, git40, git42) hold a blocked HELP round-4 row. Two seats — git14 and git16 — are in both sets: they landed a companion row while their blocked row was held. The named comparison cases git2 and git10 hold a blocked row but neither landed in this batch nor read zero-open. Question: **what workload rule handles a blocked-plus-landed seat correctly — and what does each rival rule (count blocked as staffing, freeze the seat, auto-release the blocked row on landing) cost in this batch?**

Terms, as the tree defines them: a HELP-blocked row has an open HELP ask (`studies/git16-help-escalation-threshold-1210.md:16-24`, 2026-12-10); "open" for a seat is `todo+claimed+running` (`studies/git22-zero-open-seat-detector-1210.md:25`, 2026-12-10), so a blocked row does not count as open and a seat can read zero-open while still holding the blocked row (the two-gauge split of `studies/blocked-to-todo-migration-1210.md:59-73`, 2026-12-11).

One-line answer: **land the companion, refill by the open gauge only: at this probe the blocked-plus-landed seats are exactly the mixed cell (open 0, blocked >= 1) — 2 of 10 zero-open seats (git14, git16) — so a leader who counts blocked holdings as staffing misses 2 of 10 refills (20%) and idles the only two seats that just proved they can land while blocked; the blocked rows themselves stay held on their own notes (blocked stock rose 9 -> 11 between probes despite the landings).**

## Prior work read (named, read 2026-12-14 before writing)

1. `tests/test_git16_blocked_seat_workload_1214.py:24-28,71-73,119-125,142-154,177-201` (cycle381, probe 2026-12-14T08:34:28Z) — direct predecessor: fresh HELP cohort git13/14/16/19/27/42 (HELP 08:31:07-08:32:53Z, 0/6 claimed at probe, 95-201 s elapsed) vs aged cohort git2/git10/git24 (HELP 08:14-08:15Z, 3/3 claimed, 1168-1228 s); pickup baselines filed-to-branch medians 763.5 s (cycle372, n=4) and 191.5 s (fill6 batch, n=4), probe-to-filed 33-38 s (n=4). Reused for cohort identity, windows and baseline medians; not duplicated (that study times HELP-to-next-claim; this one cross-tabs blocked x landed x zero-open at a later probe).
2. `tests/test_landed_plus_blocked_seat_1210.py:54,80-97,107-159,193-229` (git13 fill5, 2026-12-11) — owns the mixed-seat accounting: git13 fill12 LANDED 2026-12-11T06:25:23Z while fill24 HELP-blocked r13 re-posted 06:26:49Z (+86 s); mixed seats were 3/5 zero-open seats there; rounds are not rows; a landing does not answer the sibling HELP ask. Reused for gauge definitions and the recipient rule shape.
3. `studies/git8-prefill-row-outcomes-1214.md:13,36,58,90` (git8, 2026-12-14) — owns the evidence limits (hub event `at` dropped in-clone, `burst/supervisor.py:102-106`) and the censoring discipline (unobserved legs as lower bounds). Reused for labelling.
4. `studies/git22-zero-open-seat-detector-1210.md:25,44` (git22, 2026-12-10) — owns the zero-open definition (`todo+claimed+running = 0`) and H01-as-fill-rule. Reused for the open gauge.
5. `studies/blocked-to-todo-migration-1210.md:59-73,85` (git46, 2026-12-11) — owns the status-gauge vs decisive-note split and the mixed-clock warning. Reused: seat counts live on the status gauge, blocked-held lives on the note gauge.
6. `burst/KIT_PREAMBLE.txt:19` (H01, read 2026-12-14) — "Fill idle agents and open rows now; a READY or blocked row frees its seat, not its assignee." The rule this study prices.

## Evidence availability (measured 2026-12-14)

| # | Claim | Evidence |
|---|---|---|
| E1 | Hub per-row times (`claimed_at`, HELP note `at`/ground per row, assignee) are not in this clone; `notes_of` keeps only `{by, note}` and drops event `at` | `burst/supervisor.py:102-106` (via `studies/git8-prefill-row-outcomes-1214.md:36`, 2026-12-14); repo grep 2026-12-14 for `09:16` batch row stamps: no substantive hits in `studies/`/`tests/` (reader scan, 2026-12-14) |
| E2 | Probe 2026-12-14T09:19:06Z: git claimed33 todo7 blocked11, doubles none; zero-open (todo+claimed+running meter) git1, git3, git4, git5, git6, git7, git8, git9, git14, git16. Landing batch 09:16:11-23Z: git1 x2 rows, git3, git4, git5, git6, git7, git8, git9, git14, git16 landed (proofs PASS).git14/git16 also hold blocked HELP rows | brief of row t_261214091946c5cbdd (2026-12-14), tier-B hub reading |
| E3 | Blocked11 at probe (cite, do not edit): git2, git10, git13, git14, git16, git19, git21, git24, git27, git40, git42 — HELP round-4 rows | brief of row t_261214091946c5cbdd (2026-12-14), tier-B hub reading |
| E4 | Cycle381 probe 2026-12-14T08:34:28Z: todo10 claimed35 blocked9; zero-open git13/14/16/19/27/42; fresh HELP window 08:31:07-08:32:53Z (round 4, git13/14/16/19/27/42); aged git2/git10/git24 HELP 08:14-08:15Z and already holding claimed fill rows | `tests/test_git16_blocked_seat_workload_1214.py:142-144,153-154` (2026-12-14), tier-B hub reading quoted there |
| E5 | Precedent: git13 mixed seat (landed 2026-12-11T06:25:23Z, HELP re-post 06:26:49Z, +86 s); mixed share 3/5 zero-open seats in that burst | `tests/test_landed_plus_blocked_seat_1210.py:54,88,113-114,143-151` (2026-12-11) |
| E6 | Pickup baselines: cycle372 filed-to-branch legs 757/760/767/778 s (median 763.5 s, n=4); fill6 batch legs 180/184/199/224 s (median 191.5 s, n=4); probe-to-filed 33-38 s (n=4) | `tests/test_git16_blocked_seat_workload_1214.py:145-146,315-324` (2026-12-14); medians re-verified arithmetically 2026-12-14 |

## Method

Row sets (all dates 2026-12-14 unless stated):

- **Probe sets P** (E2/E3, tier-B): zero-open set Z (n=10 seats), blocked set B (n=11 seats), landed-batch set L (n=10 seats, 11 rows: git1 x2 + 9 singles) in 09:16:11-23Z. The seat is the decision unit throughout; row-unit rates are printed alongside where they differ.
- **Named-case set N** (the allocation): git14, git16 (landed + blocked + zero-open), git2, git10 (blocked, not in L, not in Z).
- **Prior-probe sets P381** (E4): zero-open set Z381 = {git13, git14, git16, git19, git27, git42} (n=6); named blocked cohorts fresh F381 (same 6, window 08:31:07-08:32:53Z) and aged A381 = {git2, git10, git24} (window 08:14-08:15Z). Their union is 9 seats, matching the E4 blocked9 probe reading — the B381 set is therefore *reconstructed* from the two named cohorts, labelled as such wherever used.
- **Precedent set P1211** (E5): git13, 2026-12-11, n=1 mixed seat in a 5-seat zero-open burst.

Time fields:

- Probe `at` — 2026-12-14T09:19:06Z (E2) and 2026-12-14T08:34:28Z (E4).
- Batch window — 09:16:11Z-09:16:23Z (E2); span and probe lags recomputed 2026-12-14.
- HELP note `at` — hub-side, unscanned per row (E1). Ages at the batch use the E4 cohort windows and are reported as ranges over window bounds. For git14/git16 there is an additional assumption, stated wherever the number is used: the round-4 label at both probes (E3/E4) is read as the same held rows; the assumption-free version is the lower bound "blocked at the 08:34:28Z probe AND at the 09:19:06Z probe" (batch-start minus 08:34:28Z = 2503 s).
- Landed order inside the batch is brief-order only (E2); per-seat landed seconds are unscanned, so no per-seat landed-to-probe leg is computed.

Bands (by blocked age at the 09:16:11Z batch start, window-derived):

- Band M (mixed, aged-fresh identifier): git14, git16 — HELP window 08:31:07-08:32:53Z (E4) -> age at batch 2598-2704 s (3.40-3.54 x the 763.5 s pickup median, E6). n=2 seats.
- Band S (staffed-blocked, aged): git2, git10 — HELP window 08:14-08:15Z (E4) -> age at batch 3671-3731 s (4.81-4.89 x 763.5 s), and they held claimed fill rows already at the 08:34:28Z probe (E4). n=2 seats (git24 shares the window but is not a named case; it also sits in B and outside Z/L at the 09:19:06Z probe).
- Band C (clean landed): git1, git3, git4, git5, git6, git7, git8, git9 — in L and Z, not in B. n=8 seats, 9 rows.
- Band U (blocked, age unscanned here): git13, git19, git21, git24, git27, git40, git42 — in B, outside Z and L at probe. git13/git19/git27/git42 share the F381 window (E4) but are banded U because their cycle385 HELP `at` is unscanned and they are not named cases; git21/git40 appear in B385 without appearing in either E4 cohort (set difference, reconstructed B381 — see Results).

Censoring: ages for Band U and per-seat HELP `at` values are unscanned, reported as such, never as zero. The in-flight sibling study (git16, wave-3 blocked-row age at companion landing) is not in this clone at study time (2026-12-14 scan); its cohort distribution is unscanned scope here, not copied.

## Results table

All counts from E2/E3 sets (tier-B); ages recomputed 2026-12-14 from E4 windows. Rates use the seat as unit unless marked (rows).

| Band / cell at probe 2026-12-14T09:19:06Z | n seats | Blocked-held | Landed in 09:16:11-23Z batch | Zero-open at probe | Blocked age at batch start (s) |
|---|---:|---:|---:|---:|---:|
| M mixed: git14, git16 | 2 | 2/2 | 2/2 seats (2/11 batch rows) | 2/2 | 2598-2704 (window; >=2503 assumption-free lower bound) |
| S staffed-blocked named: git2, git10 | 2 | 2/2 | 0/2 | 0/2 | 3671-3731 |
| C clean landed: git1,3,4,5,6,7,8,9 | 8 | 0/8 | 8/8 seats (9/11 rows; git1 x2) | 8/8 | n/a (no blocked row named) |
| U blocked/unscanned-age: git13,19,21,24,27,40,42 | 7 | 7/7 | 0/7 | 0/7 | NIC (per-row HELP `at` unscanned) |
| All zero-open Z | 10 | 2/10 = 20.0% blocked | 10/10 | 10/10 | — |
| All blocked B | 11 | 11/11 | 2/11 = 18.2% | 2/11 = 18.2% | — |
| All landed-batch seats L | 10 | 2/10 = 20.0% | 10/10 (11 rows) | 10/10 | — |
| Named cases N (git14,16,2,10) | 4 | 4/4 | 2/4 = 50% | 2/4 = 50% | M 2598-2704; S 3671-3731 |

Batch/probe clock (recomputed 2026-12-14): batch span 09:16:11Z -> 09:16:23Z = 12 s (11 rows); probe is 163 s after batch end (175 s after batch start); the two probes are 2678 s apart (44 min 38 s). Baseline pickup medians (E6, cited not re-measured): filed-to-branch 763.5 s (n=4, cycle372) and 191.5 s (n=4, fill6 batch B) — both bands M and S had lived 3.4-4.9 x the 763.5 s median before the batch, so neither band's behaviour at the batch is a fresh-block clock effect (compare the cycle381 fresh cohort at 95-201 s, E4).

Probe-to-probe churn (E4 sets -> E2/E3 sets, reconstructed B381 labelled):

- Zero-open: Z381 (n=6) -> Z385 (n=10), net +4 over 2678 s. Retained: {git14, git16} (2/6). Left zero-open: {git13, git19, git27, git42} (4/6) — all four sit in B385 outside Z385, i.e. blocked-holding but staffed at the later probe. New zero-open: {git1, git3, git4, git5, git6, git7, git8, git9} (8 seats), exactly the clean-landed Band C.
- Blocked: B381-reconstructed (n=9) -> B385 (n=11), net +2 (+22.2%). Added {git21, git40}; none of the 9 reconstructed seats left B. (Reconstructed-set caveat: B381 is the union of the two E4 named cohorts, matched to the blocked9 reading; a seat blocked at 08:34:28Z outside both cohorts would break this difference.)
- Mixed share of blocked: 6/9 = 66.7% at the 08:34:28Z probe (E4: all of F381 zero-open) -> 2/11 = 18.2% at the 09:19:06Z probe. Mixed share of zero-open: 6/6 = 100% at the 08:34:28Z probe (all of Z381 is in the reconstructed B381) -> 2/10 = 20.0% at the 09:19:06Z probe. Precedent P1211 (2026-12-11): mixed 3/5 = 60% of its zero-open burst seats (E5).

Deciding numbers:

- **The batch and the zero-open set coincide seat-for-seat (10/10).** At a probe 163-175 s after the batch, zero-open cannot be read as the pre-landing state: landing is what empties the open set. What the probe proves is narrower and sufficient: git14/git16 landed a companion while blocked-held (Band M ages 2598-2704 s at batch start, or >=2503 s assumption-free) and read zero-open 163 s after batch end.
- **A total-holdings refill rule misses exactly the mixed cell.** Counting blocked as staffing reads git14/git16 as "holding work" and refills only Band C: 8 of 10 zero-open seats refilled, 2 seats (20% of refill demand, 2/11 batch rows) idled despite having just landed. The same error in the 2026-12-11 burst masked 3/5 seats (60%, E5) — the miss rate is batch-dependent, so it cannot be waved away as a constant 20%.
- **Blocked stock does not fall when companions land.** 9 -> 11 blocked between the probes (2678 s) while 11 rows landed in the batch window's hour: the two gauges move independently (stock-flow identity, proven math flagged in Sources). Any rule that treats a companion landing as evidence the HELP ask is closing is refuted by the stock change.
- **Staffed-blocked is the modal blocked state at this probe (9/11 = 81.8%).** Bands S+U hold open work while blocked; refilling them by the open gauge adds nothing (open > 0), which is exactly the double-filing a blocked-blind rule must avoid — the open gauge already excludes them without any blocked-row information.

## Findings

F1. **A blocked-plus-landed seat is a refill seat, not a staffed seat.** git14 and git16 (Band M) landed 2 of the 11 batch rows while holding round-4 HELP rows aged 2598-2704 s at batch start, and read zero-open at the probe 163 s after batch end (E2/E3). On the open gauge they are indistinguishable from the 8 clean-landed seats (Band C) — which is the point: the refill decision reads the open gauge (E2 definition), and the blocked row is simply not in it.

F2. **Landing while blocked is not rare or fresh-clock luck.** Both named mixed seats had been blocked for at least 2503 s (probe-to-batch lower bound) — 3.3 x the 763.5 s pickup median (E6) — when they landed. The cycle381 fresh-cohort confound (0/6 claimed at 95-201 s, E4) does not apply here; these seats were free, aged, and still landed only their companion row, leaving the HELP row held (F4).

F3. **The named staffed cases show the other cell, not a contradiction.** git2/git10 (Band S, HELP aged 3671-3731 s at batch start, holding claimed fill rows since the 08:34:28Z probe) neither landed in this batch nor read zero-open at 09:19:06Z (E2/E3/E4). Blocked-plus-staffed (9/11 of B) and blocked-plus-landed-plus-zero-open (2/11) coexist at one probe because they are different cells of the same 2x2 — the table, not a total, is the workload picture.

F4. **Seat-free is not row-released (again, now with a stock number).** git14/git16 seats moved; their blocked rows did not: blocked stock 9 -> 11 over 2678 s (E2/E4), and both seats remain in B385 (E3). A companion landing answers nothing on the sibling HELP row (per-row decisive notes, `studies/blocked-to-todo-migration-1210.md:59-73`, 2026-12-11; E5 precedent). Reports must print both gauges or they will, sooner or later, read "git14 landed, therefore git14 is handled" and lose the held row.

F5. **Churn between probes is the normal state; single-probe rules must be re-run, not remembered.** Of the 6 zero-open seats at 08:34:28Z, only 2 remained zero-open at 09:19:06Z; the other 4 (all blocked-holding) held open work by the later probe. A leader who refills from a stale zero-open list double-files those 4 seats. Rule 1 below is therefore stated per-probe (stamp the freeze, refill in the same wake), matching the cycle381 probe-to-filed lags of 33-38 s (E6).

F6. **Attribution limit.** Which specific rows git14/git16 landed in the batch, their per-row landed seconds, and their blocked row ids are hub-side (E1/E2): this study's unit-correct claims are seat-level set memberships at the probe, plus window-bounded ages. The sibling git16 wave-3 study owns the cohort age distribution; if its numbers conflict with the Band M/S windows here, the windows (E4, tier-B) are the ones to re-check first.

## Ranked recipe: handling a blocked-plus-landed seat (scored; winner named)

Weights: open-truth 0.35, seat utilisation 0.25, held-work visibility 0.20, measurability/cost 0.20. Scores 1-5.

| Rank | Rule | Open-truth | Util. | Held-vis. | Meas./cost | Weighted |
|---|---|---|---|---|---|---|
| 1 (WINNER) | **Dual-gauge refill at the probe: stamp the freeze, print per seat open (`todo+claimed+running`) beside blocked-HELP count (per row id), refill every open=0 seat in the same wake regardless of blocked holdings, and keep each blocked row held on its own notes until its HELP ask is answered.** Deciding numbers: mixed cell 2/10 zero-open seats (git14, git16, Band M age 2598-2704 s); staffed-blocked 9/11 needs no refill on the open gauge alone; probe-to-filed precedent 33-38 s (n=4, E6); blocked stock 9 -> 11 shows the held gauge needs its own queue regardless of landings. | 5 | 5 | 5 | 4 | **4.80** |
| 2 | **Refill by open gauge only, print blocked counts but never act on them.** Same refill set as rule 1 at this probe (Band C + Band M = 10/10), cheaper to state, but the held rows become invisible to the leader's queue — the F4 stock rise (9 -> 11) would have no owner. Adopted inside rule 1 as the refill half; rejected as a standalone because held visibility scores 1. | 5 | 5 | 1 | 5 | **4.20** |
| 3 (REJECTED) | **Count total holdings (open + blocked) as staffing; refill only clean-zero seats.** Deciding numbers against: misses 2/10 refills here (20%; 60% in the 2026-12-11 precedent, E5) and idles precisely the seats that just landed while blocked (Band M, 2/2 landed). The blocked row cannot be worked by the seat (queue skips blocked items, E5 carrier), so it must not decrement refill demand. | 1 | 2 | 3 | 5 | **2.45** |
| 4 (REJECTED) | **Freeze a seat that holds a blocked row; give it no other work until the HELP is answered.** Deciding numbers against: contradicts H01; Band S seats held claimed work while blocked from 08:34:28Z to the 09:19:06Z probe (3671-3731 s at batch start) and Band M landed while blocked (2/2) — freezing would idle 11/11 blocked holders fleet-wide at this probe for an age already exceeding 2503 s on the named cases. | 1 | 1 | 4 | 4 | **2.20** |
| 5 (REJECTED) | **Treat a companion landing as releasing/reassigning the seat's blocked row.** Deciding numbers against: blocked stock rose 9 -> 11 between probes while seats landed (E2/E4); seat-free is not row-released (E5, 2026-12-11). This rule silently deletes held work from every gauge. | 2 | 3 | 1 | 3 | **2.25** |

Winner: rule 1. It is the only option that refills the mixed cell (utilisation: git14/git16 are back in the refill set the same wake they land), keeps the held gauge honest (visibility: blocked 9 -> 11 is printed as its own stock with its own queue), and needs no new measurement beyond the per-seat print the probe already implies. Rule 2's refill half is rule 1's step 2; rules 3-5 are rejected on this probe's deciding numbers above, not on taste.

Executable steps for the winner:

1. At each probe, stamp freeze time; per seat print `open` and `blocked-HELP` side by side (row ids, not round counts — r13-style re-posts increment nothing, E5).
2. Refill set = seats with open = 0 at that freeze (here: 10 seats, Band C 8 + Band M 2), filed in the same wake (precedent lag 33-38 s, E6).
3. Held queue = blocked rows per row id (here: 11), each awaiting a DECIDED/repair answer on its own row; a seat landing a companion changes nothing in this queue (stock 9 -> 11 check).
4. Never quote a total-holdings number for a staffing decision; the two legal sentences are "open = N at freeze T" and "blocked = M at freeze T" (E5 shape, reused).

Measurable check / refutation: at the next probe, re-print the 2x2. Rule 1 predicts (a) Band M seats that received refill work no longer read zero-open unless they landed again, while remaining in B until their HELP rows are answered; (b) no seat with open = 0, claimable rows on the board, and a blocked row older than 2503 s (this probe's minimum named age) stays unrefilled at two consecutive probes. A seat violating (b) refutes rule 1 for that seat — investigate as a dead/photo seat (kit S06), not by editing the gauges.

## Limits / unscanned scope (stated honestly)

- **Brief-tier-B sets.** Z, B, L memberships and the batch window are hub readings quoted in the row brief (E2/E3, 2026-12-14), not re-read from the board in this clone. Hub fields are not exported here (E1); if the brief sets are wrong, every rate in the Results table moves. Per-row landed seconds, landed row ids for git14/git16, and the meaning of "doubles none" beyond its probe-time zero are unscanned.
- **HELP ages are windows, not points.** Band M/S ages inherit the E4 cohort windows (08:31:07-08:32:53Z; 08:14-08:15Z). Band M additionally assumes round-4 label continuity between the 08:34:28Z and 09:19:06Z probes (E3/E4); the assumption-free bound is >=2503 s. Band U ages and git21/git40's entry into B are NIC here. Per-seat median blocked age is therefore NIC — ranges and rates are reported instead of an invented median.
- **Reconstructed B381.** The 9 -> 11 blocked-stock change and the {git21, git40} addition rest on B381 = F381 union A381 (matched to blocked9, E4). If a tenth seat was blocked at 08:34:28Z outside both named cohorts, the stock arithmetic changes by that seat; the cross-tab at the 09:19:06Z probe does not.
- **Causality at one probe.** Z = L seat-for-seat (10/10) at a probe 163-175 s after the batch: zero-open here is at least partly the *effect* of landing. This study claims set membership and window ages at/after the batch, not pre-batch seat states.
- **In-flight siblings unscanned.** fill15-cycle383, fill9 and fill6 studies in flight, and the sibling git16 blocked-plus-landed-wave3 study (wave-3 blocked-row age at companion landing), were not in this clone at the 2026-12-14 scan; overlap is limited by construction (this study: named cases + probe cross-tab; git16's: wave-3 age distribution) and any numeric conflict should be resolved by re-reading the hub, not by averaging the studies.
- **Small n.** Named cases n=4 seats; Band M n=2. Rates like 20.0% (2/10) are exact for this probe's sets and fragile as fleet estimates — the 2026-12-11 precedent read 60% (3/5) on a different burst (E5). The recipe's force is per-probe re-printing, not the point rates.
- Only git seats named in the brief are in scope; non-study (engine/bot) rows, other seats' blocked-at-landing legs on 2026-12-14, and post-probe developments after 2026-12-14T09:19:06Z are unscanned.

## Sources (dated; reference date 2026-12-14)

Age classes per `tools/study_freshness_check.py` (2026-12-14 reading): tool sources within 60 days of 2026-12-14; method sources within 2 years; proven math flagged and excluded from the tally.

- tool: brief of row t_261214091946c5cbdd — probe 2026-12-14T09:19:06Z (claimed33 todo7 blocked11, doubles none; zero-open git1,3,4,5,6,7,8,9,14,16), batch 09:16:11-23Z (git1 x2, git3,4,5,6,7,8,9,14,16 landed, proofs PASS), blocked11 git2,10,13,14,16,19,21,24,27,40,42 HELP round-4 — 2026-12-14 — row t_261214091946c5cbdd brief (hub, quoted in E2/E3)
- tool: cycle381 blocked-seat workload carrier — probe 2026-12-14T08:34:28Z sets and windows, pickup medians 763.5 s / 191.5 s, probe-to-filed 33-38 s — 2026-12-14 — `tests/test_git16_blocked_seat_workload_1214.py:71-73,142-154,177-201,315-324` (this repo)
- tool: landed-plus-blocked seat accounting carrier — git13 mixed seat 2026-12-11T06:25:23Z / 06:26:49Z, dual-gauge recipe — 2026-12-11 — `tests/test_landed_plus_blocked_seat_1210.py:54,86-97,127-159,193-229` (this repo)
- tool: kit fill rule H01 — 2026-12-14 — `burst/KIT_PREAMBLE.txt:19` (this repo, read 2026-12-14)
- tool: prefill row outcomes study (hub `at` dropped in-clone; censoring discipline) — 2026-12-14 — `studies/git8-prefill-row-outcomes-1214.md:13,36,58` (this repo)
- tool: zero-open seat detector study (open = todo+claimed+running) — 2026-12-10 — `studies/git22-zero-open-seat-detector-1210.md:25,44` (this repo)
- method: blocked-to-todo migration study (status gauge vs decisive-note gauge) — 2026-12-11 — `studies/blocked-to-todo-migration-1210.md:59-73,85` (this repo)
- method: HELP escalation threshold study (HELP-blocked = open ask; repair semantics) — 2026-12-10 — `studies/git16-help-escalation-threshold-1210.md:16-24` (this repo)
- proven-math (flagged, not counted): flow conservation (each gauge's stock changes only by its own entries minus exits — the 9 -> 11 blocked-stock reading); contingency-table margins (open and blocked margins do not determine the mixed cell); ordinary median of a stated n (763.5 s, 191.5 s legs).

In-threshold tally: 8 dated rows, 2026-12-10 to 2026-12-14 (all within 60 days for tool rows; method rows within 2 years). Proven math flagged and excluded.

## CHECK

Brief CHECK: `test -f studies/git14-blocked-plus-landed-seat-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git14-blocked-plus-landed-seat-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git14-blocked-plus-landed-seat-1214.md --today 2026-12-14` (expect exit 0, no STALE line).

Scope (round-2 carrier): `git status --porcelain` shows only `tests/test_git14_blocked_plus_landed_seat_1214.py` added by this row (pre-existing harness `opencode.json` edit restored, never staged); the READY-PATCH above writes this text to `studies/git14-blocked-plus-landed-seat-1214.md`.

## FILES

studies/git14-blocked-plus-landed-seat-1214.md (new, this file only)
"""


def _dated_lines(text):
    return [ln for ln in text.splitlines()
            if re.search(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", ln)]


def _t(s):
    return datetime.fromisoformat(s.replace("Z", "+00:00"))


def test_embedded_study_meets_brief_check():
    """Brief CHECK floor: grep -cE date pattern on the study >= 5."""
    assert len(_dated_lines(STUDY_TEXT)) >= 5
    for section in ("## Question", "## Method", "## Results",
                    "## Ranked recipe", "## Limits"):
        assert section in STUDY_TEXT, section


def test_results_table_keys_present():
    for needle in ("2598-2704", "3671-3731", ">=2503", "2/10", "9 -> 11",
                   "763.5", "191.5", "burst_lander round 1", "READY-PATCH",
                   "test_git14_blocked_plus_landed_seat_1214.py"):
        assert needle in STUDY_TEXT, needle


def test_ranked_recipe_winner_named():
    assert "rule 1" in STUDY_TEXT
    assert "4.80" in STUDY_TEXT


def test_files_of_root_cause_measured():
    """The parser facts that drew the round-1 FIX, re-measured on this HEAD."""
    prose = ("## FILES\n- One new file per seat: studies/<seat>-<slug>-1214.md "
             "per allocation above (only changed file for your row).\n")
    assert files_of(prose) == ["One"]
    alloc = ("## Allocation (seat: slug; file studies/<seat>-<slug>-1214.md)\n"
             "- git14 blocked-plus-landed-seat: seats holding a blocked row\n")
    assert files_of(alloc) == []
    seat = "## FILES\n- git14 blocked-plus-landed-seat: ...\n"
    assert files_of(seat) == ["git14"]
    plain = "## FILES\nstudies/git14-blocked-plus-landed-seat-1214.md (new)\n"
    assert files_of(plain) == ["studies/git14-blocked-plus-landed-seat-1214.md"]


def test_probe_cross_tab_recomputed():
    """Seat sets from the brief (E2/E3) cross-tabbed; study rates follow."""
    zero_open = {"git1", "git3", "git4", "git5", "git6", "git7", "git8",
                 "git9", "git14", "git16"}
    blocked = {"git2", "git10", "git13", "git14", "git16", "git19",
               "git21", "git24", "git27", "git40", "git42"}
    landed = zero_open  # batch seats coincide with zero-open at probe
    assert len(zero_open) == 10 and len(blocked) == 11
    assert zero_open & blocked == {"git14", "git16"}          # Band M
    assert len(blocked & landed) == 2
    assert round(len(zero_open & blocked) / len(zero_open) * 100, 1) == 20.0
    assert round(len(blocked & landed) / len(blocked) * 100, 1) == 18.2
    staffed = blocked - zero_open
    assert len(staffed) == 9
    assert round(len(staffed) / len(blocked) * 100, 1) == 81.8


def test_derived_arithmetic_recomputed():
    batch_start = _t("2026-12-14T09:16:11Z")
    assert (_t("2026-12-14T09:16:23Z") - batch_start).total_seconds() == 12
    probe = _t("2026-12-14T09:19:06Z")
    assert (probe - _t("2026-12-14T09:16:23Z")).total_seconds() == 163
    assert (probe - batch_start).total_seconds() == 175
    p381 = _t("2026-12-14T08:34:28Z")
    assert (probe - p381).total_seconds() == 2678
    # Band M window 08:31:07-08:32:53Z -> batch start
    assert (batch_start - _t("2026-12-14T08:32:53Z")).total_seconds() == 2598
    assert (batch_start - _t("2026-12-14T08:31:07Z")).total_seconds() == 2704
    assert (batch_start - p381).total_seconds() == 2503  # assumption-free lb
    # Band S window 08:14-08:15Z (minute precision) -> batch start
    assert (batch_start - _t("2026-12-14T08:15:00Z")).total_seconds() == 3671
    assert (batch_start - _t("2026-12-14T08:14:00Z")).total_seconds() == 3731
    assert statistics.median([757, 760, 767, 778]) == 763.5
    assert statistics.median([180, 184, 199, 224]) == 191.5
    assert round(2598 / 763.5, 2) == 3.40 and round(2704 / 763.5, 2) == 3.54
    assert round(3671 / 763.5, 2) == 4.81 and round(3731 / 763.5, 2) == 4.89
    # ranked-recipe weighted scores (weights 0.35/0.25/0.20/0.20)
    assert round(5*.35 + 5*.25 + 5*.20 + 4*.20, 2) == 4.80
    assert round(5*.35 + 5*.25 + 1*.20 + 5*.20, 2) == 4.20
    assert round(1*.35 + 2*.25 + 3*.20 + 5*.20, 2) == 2.45
    assert round(1*.35 + 1*.25 + 4*.20 + 4*.20, 2) == 2.20
    assert round(2*.35 + 3*.25 + 1*.20 + 3*.20, 2) == 2.25


def test_no_leak_literal_in_embedded_study():
    at = chr(64)
    email_re = re.compile(r"[A-Za-z0-9][A-Za-z0-9._%+-]*" + at
                          + r"[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
    assert not email_re.search(STUDY_TEXT)
    assert "api" + "Key" not in STUDY_TEXT


@pytest.mark.xfail(strict=True, reason="READY-PATCH pin: passes once the lead writes STUDY_TEXT to STUDY_PATH and removes this mark")
def test_landed_study_file_matches_embedded_text():
    assert os.path.isfile(STUDY_PATH), STUDY_PATH
    with open(STUDY_PATH, encoding="utf-8") as fh:
        assert fh.read() == STUDY_TEXT
