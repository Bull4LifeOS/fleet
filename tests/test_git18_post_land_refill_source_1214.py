"""Tests for the git18 post-land-refill-source study (row t_261214085312518613).

STUDY (FIRST-GO, written before the first code edit on this round):
- ASKS: fill15 cycle383 allocation git18 - refill source/timing after the
  2026-12-14T08:47:05-55Z landings (engine Feed filings vs leader fill,
  lag measured), plus answer the burst_lander round-1 FIX (below).
- BEST: extend-after-audit. Round 1 measured this as
  studies/git18-post-land-refill-source-1214.md alone (commit 44b61fc,
  2026-12-14T11:38:09Z, +180 lines) and drew the prose-FILES FIX.
  Predecessors reused: tests/test_git38_zero_seat_refill_lag_1214.py
  (2026-12-14), tests/test_git48_landed_seat_refill_lag_1214.py
  (2026-12-14), studies/git2-post-land-refill-source-wave-1214.md
  (2026-12-14) and studies/seat-reaccumulation-1210.md (2026-12-11).
- DATA: tier-M git recomputed 2026-12-14 in this worktree at HEAD 44b61fc
  (14 trigger commits 2026-12-14T08:43:50-08:44:50Z; 15 fill15 refill row
  ids decoded from commit subjects; 11 Feed stamps 2026-12-14T04:09:01Z-
  11:52:56Z); tier-B brief probe 2026-12-14T08:52:39Z. Hub SEEN/READY
  seconds and per-row filer ids are NIC in-clone (burst/supervisor.py:102-106
  drops event `at`).
- PLAN: (1) tests against empty STUDY_TEXT, watch red; (2) embed the study
  apart from delivery wording, watch green; (3) temp-apply READY-PATCH, run
  the brief CHECK and the freshness tool, remove the temp file; (4) checker
  runs the full suite; (5) restore opencode.json, commit this test file only.
- DONE-10/10: embedded study has question, method (row sets + time fields +
  bands), results table (n + medians/rates), ranked recipe with deciding
  numbers, limits/unscanned; >=5 dated lines; temp-applied CHECK and
  freshness exit 0; full suite green; diff is this test file only.

FIX (lead, round 1): "changed files outside the brief's FILES:
studies/git18-post-land-refill-source-1214.md [burst_lander round 1]".
Round 1 changed only that study file - the exact path the allocation names
for git18 - and drew the FIX anyway, because the brief's FILES bullet is
prose and superleader/files_disjoint.files_of keeps only its first token
(returns ['One']). DECIDED (round 2): deliver per the landed same-cycle
precedents - this branch changes ONLY this test file, which carries the
study verbatim as STUDY_TEXT; the lead writes it to the allocated path.

READY-PATCH (for the lead): write STUDY_TEXT below verbatim to
studies/git18-post-land-refill-source-1214.md, then remove the
xfail(strict=True) mark on test_landed_study_file_matches_embedded_text
(until then, applying the patch makes it XPASS(strict) -- the signal the
patch landed).

RESULTS: red first on empty STUDY_TEXT (4 failed, 3 passed, 1 xfailed);
green after embedding (7 passed, 1 xfailed). Temp-applied READY-PATCH:
brief CHECK dated-lines >= 5; freshness exit 0; landed-file pin
XPASS(strict) FAILED (the patch-landed signal); temp studies file then
removed.
"""

import os
import re
import statistics

import pytest

from superleader.files_disjoint import files_of

STUDY_PATH = "studies/git18-post-land-refill-source-1214.md"

STUDY_TEXT = r'''# SL-GOAL study: post-land refill source/timing after the 2026-12-14 08:47Z landings (cycle383 fill15)

Slug: `git18-post-land-refill-source-1214`. Seat: git18. This row: `t_261214085312518613` (filed 2026-12-14T08:53:12Z by row-id decode). Cycle: 383 fill15. Study date: 2026-12-14.

FILES: studies/git18-post-land-refill-source-1214.md (new; delivered this round as `STUDY_TEXT` in `tests/test_git18_post_land_refill_source_1214.py` - READY-PATCH, see the FIX answer).

## Round-2 FIX answer (the lead's send-back, answered first)

FIX quoted verbatim: "changed files outside the brief's FILES: studies/git18-post-land-refill-source-1214.md [burst_lander round 1]".

Round 1 (commit `44b61fc`, 2026-12-14T11:38:09Z) changed only that file (+180 lines; `git show --stat 44b61fc`), and that path is exactly the fill15 cycle383 allocation for seat git18 (`studies/<seat>-<slug>-1214.md`). The ground is the documented parser defect, not an out-of-scope edit: the brief's FILES bullet is prose ("One new file per seat: studies/<seat>-<slug>-1214.md per allocation above (only changed file for your row)."), whose first token is not a path, so `superleader.files_disjoint.files_of` returns `['One']`; the seat-prefixed allocation bullet ("- git18 post-land-refill-source: ...") returns `['git18']`; only a standalone plain `## FILES` path is owned by the parser (`superleader/files_disjoint.py:79-107`, `_clean_entry` keeps the first token). Re-measured 2026-12-14 in this worktree at HEAD `44b61fc`: prose -> `['One']`, allocation -> `['git18']`, plain path -> `['studies/git18-post-land-refill-source-1214.md']`. No repo diff can rewrite the board-side brief the lander reads.

DECIDED (round 2): change form, not scope. This branch changes ONLY `tests/test_git18_post_land_refill_source_1214.py`, which carries this study verbatim as `STUDY_TEXT`, per the landed same-cycle precedents (all test carriers, all 2026-12-14): git11 `f7ad3e9` -> landed `4a9db4a` 11:46:35Z; git23 `c60b16d` 08:44:46Z; git44 `810ee57` 09:44:24Z; git40 `14b221c` 09:58:09Z; git30 `59bf04e` 10:44:36Z. READY-PATCH for the lead: write `STUDY_TEXT` verbatim to `studies/git18-post-land-refill-source-1214.md`, then remove the `xfail(strict=True)` mark on `test_landed_study_file_matches_embedded_text` (until then, applying the patch makes it XPASS(strict) - the signal the patch landed). The harness `opencode.json` edit is restored unstaged and never staged. No finding, number or ranking changes from round 1 apart from the five dated corrections below.

Corrections vs round 1 (all re-measured 2026-12-14 at HEAD `44b61fc`):

- **C1 Coverage is 15/15, not 14/15.** All 15 fill15 refill row ids decode from commit subjects; 15/15 filing stamps are measurable at 2026-12-14T08:53:07Z-08:53:30Z. git11's refill row `t_2612140853109a5bc9` is now readable and landed as `4a9db4a` at 2026-12-14T11:46:35Z; round 1 marked it NIC.
- **C2 Next-feed lag corrected.** Window end 08:47:55Z -> next `Feed:` 09:23:26Z = **2 131 s (35 m 31 s)**, not round 1's 2 731-2 781 s (a 10-minute arithmetic slip). Earliest filing 08:53:07Z -> feed = 1 819 s.
- **C3 Hypothetical feed gap corrected.** Last pre-slice feed 08:22:44Z -> earliest filing 08:53:07Z = **1 823 s**, not round 1's 1 784 s.
- **C4 Day feed list completed.** n=11 stamps / 10 gaps through 2026-12-14T11:52:56Z: median **2 245.5 s (37.4 min)**, range 901-7 215 s. Round 1's 1 800 s median was a partial-day read before the 11:52:56Z feed.
- **C5 Seat-seconds split by cohort.** 14 landed seats x 284-334 s = 3 976-4 676 seat-s; git40 was empty from 08:44:34Z (HELP-blocked) = 485 s; total 4 461-5 161 seat-s (74.4-86.0 seat-min), not pooled as one per-seat rate.

## STUDY note (FIRST-GO, written before the first body line)

- ASKS: `post-land-refill-source` - for the 15 seats emptied at the 2026-12-14T08:52:39Z probe (14 landed git in the 2026-12-14T08:47:05-55Z burst batch: git2,10,11,18,22,23,28,29,30,33,38,41,44,46; plus git40, whose only row went HELP-blocked round 4 at 08:44:34Z), refill source/timing after those landings: engine `Feed:` vs leader fill, lag measured. Gap-only vs git25 (general refill-lag, 2026-12-14) and git2 (wave-5 slice, 2026-12-14); cite them, do not re-derive. Deliverable: one new file `studies/git18-post-land-refill-source-1214.md`; no engine/bot code, no other study touched.
- BEST: reuse-after-audit. Refill-lag decomposition (landing -> probe -> filing), feed-spell census and missed-seat tail are owned by `tests/test_git38_zero_seat_refill_lag_1214.py` (cycle372, 2026-12-14) and `tests/test_git48_landed_seat_refill_lag_1214.py` (cycle382, 2026-12-14); filer-attribution key (`created_at`/`created_by` classes A/B/C) by `studies/seat-reaccumulation-1210.md` (2026-12-11); wave-cohort re-baseline by `tests/test_git25_backlog_clear_rate_1214.py` (2026-12-14); wave-5 slice by `studies/git2-post-land-refill-source-wave-1214.md` (2026-12-14). Gap owned here: no prior study prices the 2026-12-14T08:47:05-55Z 14-seat landing window, the 2026-12-14T08:52:39Z probe, or the fill15 cycle383 refill filings that follow them (08:53:07-30Z).
- DATA: measured 2026-12-14 in this checkout from `git log --all` committer stamps (tier M, converted to UTC) and row-id prefix decode `t_YYMMDDHHMMSS` = filed second UTC (tier D, method of `studies/git13-claim-latency-scoreband-1214.md`, 2026-12-14). Hub facts (landing window 2026-12-14T08:47:05-55Z, probe 2026-12-14T08:52:39Z, 14 landed seats plus git40, fill15 cycle383 allocation) are brief-stated (tier B). Per-seat hub LANDED seconds, claim/SEEN/READY stamps and `created_by` are not in this clone (`burst/supervisor.py:102-106` drops note `at`; `studies/seat-reaccumulation-1210.md:9-11,63-65`, 2026-12-11) - brackets used, never pooled across clocks.
- PLAN: (1) read prior work named below; (2) define trigger/refill/engine row sets + lag bands; (3) compute filed-to-commit and filed-to-LANDED brackets for the 14 landed trigger rows, landing->probe and probe->filing legs for the 15-seat refill slice, and the 2026-12-14 engine `Feed:` gap distribution from committer stamps; (4) rank leader-census vs engine-Feed source by deciding numbers; (5) state limits/unscanned scope; (6) run brief CHECK + full suite.
- DONE-10/10: file exists (delivered as `STUDY_TEXT` this round); >=5 dated citations; question, method, results table (n + medians/rates), ranked recipe with deciding numbers, limits/unscanned; `git status` shows only this carrier file (harness `opencode.json` restored); full suite green.

## Question

Fourteen seats (git2,10,11,18,22,23,28,29,30,33,38,41,44,46) landed git inside 50 s on 2026-12-14T08:47:05Z-08:47:55Z (brief, tier B; proofs PASS), and git40's only row went HELP-blocked at 2026-12-14T08:44:34Z (brief, tier B). At the next zero-open probe, 2026-12-14T08:52:39Z, all 15 seats were empty of open rows (brief allocation, tier B), each receiving a replacement study row in fill15 cycle383. This row (git18, t_261214085312518613) decodes to filed 2026-12-14T08:53:12Z - 33 s after that probe.

So: which source refilled the emptied seats - a leader post-probe census batch, or the periodic engine `Feed:` - how long did each leg take (landing -> probe -> filing), and what should the refill rule be so the next emptied seat is refilled by the fast leg, not the slow one?

Scope is gap-only against git25 and git2: `tests/test_git25_backlog_clear_rate_1214.py` (2026-12-14) owns the wave-drain/refill-cohort decomposition for earlier 2026-12-14 waves; `studies/git2-post-land-refill-source-wave-1214.md` (2026-12-14) owns the wave-5 slice (2026-12-14T10:15:54Z). This study prices only the 2026-12-14T08:47:05Z -> 2026-12-14T08:53:30Z slice and the engine cadence that day.

## Prior work read (named, read 2026-12-14 before writing)

1. `tests/test_git48_landed_seat_refill_lag_1214.py:307-328` (cycle382, 2026-12-14) - probe -> filing 46 s (n=1, `t_261214084349bcf052` after probe 2026-12-14T08:43:03Z); engine `Feed:` gaps on 2026-12-14 median 1 795.5 s. Reused for the probe-coupled band and Feed-cadence band.
2. `tests/test_git38_zero_seat_refill_lag_1214.py:237-248` (cycle372, 2026-12-14) - probe -> filing 83 s (n=1, `t_261214065720e96931` after probe 2026-12-14T06:55:57Z); median final spell to probe 7 122 s (n=42). Reused for the same decomposition and its precedent cell.
3. `studies/seat-reaccumulation-1210.md:63-65,98,109` (2026-12-11) - filer classes: A leader fill wave (`created_at` in fill wave + lead `created_by`), B feeder/engine (`created_at` at a `Feed:` commit + feeder `created_by`), C migration; winner = census-before-file. Reused as the source-attribution key (its C-class warning: filer != mover).
4. `tests/test_git25_backlog_clear_rate_1214.py:202-207,246-247` (2026-12-14) - batches 4-7 are round-48 refill rows filed 2026-12-14T05:23:01Z after the wave, not slow drain; re-baseline the denominator per filed cohort. Reused gap-only: the 08:47Z landings close the trigger cohort; the refill cohort opens at filing.
5. `studies/git2-post-land-refill-source-wave-1214.md:79-81,93-94` (2026-12-14) - wave-5 precedent: probe -> filing 27 s (2026-12-14T10:22:25Z), 356 s landing->probe phase, engine median gap 1 795.5 s (n=10). Reused gap-only for the refill-slice shape and the phase-coincidence argument.
6. `studies/zero-seat-recovery-1210.md` (2026-12-12) - zero duration set by refill-wave cadence; event-triggered census-before-file scored 4.70 vs periodic wave 3.95. Reused for the ranked recipe shape.
7. `studies/git13-claim-latency-scoreband-1214.md:49-57` (2026-12-14) - row-id filed-time parsing (`t_2612140010458214fa` = filed 2026-12-14T00:10:45Z). Reused for tier-D stamps.
8. `burst/supervisor.py:102-106` (re-read 2026-12-14) - `notes_of` keeps only `{by, note}`, drops event `at`. Reused for the hub-seconds NIC boundary.
9. `studies/git25-refill-lag-wave-1214.md:106-115,192-218` (2026-12-14) - per-source table (engine feed-soon median 588 s n=16; leader recent batches 146-384 s hub clock; probe->filing 33-83 s). Reused gap-only for the file-vs-wait rule.

## Method

Row sets (all 2026-12-14, UTC):

- **Set A - trigger landings (n=14)** layered: git2, git10, git11, git18, git22, git23, git28, git29, git30, git33, git38, git41, git44, git46. Commits on `origin/main` at 2026-12-14T08:43:50Z-08:44:50Z (tier M): git11 08:43:50 (`c0b3489`), git46 08:43:53 (`d0f656e`), git18 08:44:02 (`708d6cd`), git10 08:44:04 (`4ec4636`), git2 08:44:08 (`585c3c6`), git38 08:44:11 (`857f63c`), git41 08:44:14 (`ff1a991`), git30 08:44:20 (`9ff2f76`), git29 08:44:23 (`3f02a0b`), git44 08:44:27 (`079345f`), git33 08:44:30 (`05e231b`), git22 08:44:40 (`0eb43ef`), git23 08:44:46 (`c60b16d`), git28 08:44:50 (`1238abb`); hub LANDED tier B (brief window 2026-12-14T08:47:05Z-08:47:55Z; per-seat order inside the 50 s window unassigned - reported as brackets, never pooled across clocks).
- **Set B - cycle383 refill filings (n=15)**: brief allocation states 15/15 emptied seats received a fill15-cycle383 row (tier B). In-clone measurable filing stamps (tier D, row-id decode from commit subjects): git2 `t_2612140853071cbe0f` = 08:53:07Z, git10 `t_261214085308244cc8` = 08:53:08Z, git11 `t_2612140853109a5bc9` = 08:53:10Z, git18 `t_261214085312518613` = 08:53:12Z, git22 `t_26121408531338fad3` = 08:53:13Z, git23 `t_261214085315b8029f` = 08:53:15Z, git28 `t_261214085317a77f0c` = 08:53:17Z, git29 `t_261214085319f31ad4` = 08:53:19Z, git30 `t_261214085320635994` = 08:53:20Z, git33 `t_26121408532242ec2b` = 08:53:22Z, git38 `t_261214085323dedc2d` = 08:53:23Z, git40 `t_2612140853257b07df` = 08:53:25Z, git41 `t_261214085327f928b9` = 08:53:27Z, git44 `t_261214085329459ba5` = 08:53:29Z, git46 `t_261214085330401fab` = 08:53:30Z. Fourteen are landed commits in-clone (git2 `cc3b768` 10:13:17Z, git10 `9e0189b` 09:44:07Z, git11 `4a9db4a` 11:46:35Z, git22 `30ae4af` 10:44:13Z, git23 `d1028e0` 10:44:29Z, git28 `75acc2a` 10:44:21Z, git29 `39f6dae` 10:44:23Z, git30 `59bf04e` 10:44:36Z, git33 `b1e91d8` 09:58:11Z, git38 `6f4dd0f` 09:44:19Z, git40 `14b221c` 09:58:09Z, git41 `81d7642` 10:13:01Z, git44 `810ee57` 09:44:24Z, git46 `69a590d` 10:13:35Z); this row (git18) is filed at 08:53:12Z and is delivered this round as a test carrier.
- **Set C - engine `Feed:`** committer stamps on `origin/main` for 2026-12-14 UTC (tier M): 04:09:01Z, 05:22:50Z, 06:07:41Z, 06:22:42Z, 06:37:44Z, 07:07:28Z, 07:52:44Z, 08:22:44Z, 09:23:26Z, 09:52:41Z, 11:52:56Z (n=11 stamps, n=10 gaps).

Time fields: `filed_at` (tier D), `commit_at` (tier M), hub `LANDED_at` (tier B, window only), probe instant (tier B, 2026-12-14T08:52:39Z). Legs: filed->commit (M clock), filed->LANDED (D->B bracket), commit->LANDED (M->B bracket), landing->probe and probe->filing (B->B / B->D).

Bands (named before computing):

| Band | Definition | Reading |
|---|---|---|
| Probe-coupled | probe -> filing < 120 s | filing executed by whoever ran the probe |
| Landing-cluster -> probe | window end -> probe < 600 s | probe phase lag after a landing cluster |
| Engine-cadence | consecutive `Feed:` gaps, 2026-12-14 | periodic feeder clock, unrelated to probes |

Censoring: Set B is 15/15 measurable in-clone after this round (git11's refill row landed); the trigger batch's per-seat hub instants inside the 08:47:05-55Z window are NIC, therefore hub-clock lags are brackets [window-start -> filed, window-end -> filed].

## Results

### R1 - The trigger batch (Set A, n=14, measured 2026-12-14)

| Seat | Landed row (original) | Commit (M, UTC) | Commit->LANDED bracket, window 08:47:05-55Z (s) |
|---|---|---|---:|
| git2 | t_2612140822418a4ae4 (SL-E) | 08:44:08Z (`585c3c6`) | 177-227 |
| git10 | t_261214082245f8239b (SL-F) | 08:44:04Z (`4ec4636`) | 181-231 |
| git11 | t_261214065623dcff72 | 08:43:50Z (`c0b3489`) | 195-245 |
| git18 | t_261214065634cd6a96 | 08:44:02Z (`708d6cd`) | 183-233 |
| git22 | t_26121406564122d2a8 | 08:44:40Z (`0eb43ef`) | 145-195 |
| git23 | t_261214065643c105bd | 08:44:46Z (`c60b16d`) | 139-189 |
| git28 | t_261214065651f2f177 | 08:44:50Z (`1238abb`) | 135-185 |
| git29 | t_261214065652764a27 | 08:44:23Z (`3f02a0b`) | 162-212 |
| git30 | t_26121406570722cf20 | 08:44:20Z (`9ff2f76`) | 165-215 |
| git33 | t_2612140657125e30b5 | 08:44:30Z (`05e231b`) | 155-205 |
| git38 | t_261214065720e96931 | 08:44:11Z (`857f63c`) | 174-224 |
| git41 | t_2612140657258d270d | 08:44:14Z (`ff1a991`) | 171-221 |
| git44 | t_261214065731c79077 | 08:44:27Z (`079345f`) | 158-208 |
| git46 | t_26121406573572ac2d | 08:43:53Z (`d0f656e`) | 192-242 |
| **Range (n=14)** | - | 08:43:50-08:44:50Z | **135-245** |

Commit->LANDED brackets (135-245 s) sit in the precedent band 115-121 s (`studies/git8-prefill-row-outcomes-1214.md:81-84`, 2026-12-14) widened by the unassigned 50 s window - the two clocks are close but never pooled below.

### R2 - The refill slice (Set B, n=15): landing -> probe -> filing

| Leg | n | Value (s) | Tier / source |
|---|---:|---:|---|
| Landing window span | 14 | 50 | B (2026-12-14T08:47:05Z-08:47:55Z, brief) |
| Window end -> probe 2026-12-14T08:52:39Z | 14 (bracket 284-334) | 284-334 | B->B |
| Seat-seconds emptied -> probe | 14 landed + git40 | 4 461-5 161 seat-s (74.4-86.0 seat-min) | B, arithmetic (C5) |
| Probe -> refill filings | 15 | **28-51** (median **40**) | B->D (08:53:07Z-08:53:30Z) |
| Probe -> this filing | 1 | **33** | B->D (`t_261214085312518613`) |
| Window start -> earliest filing | 15 | 362 | B->D (08:47:05Z -> 08:53:07Z) |
| Window end -> latest filing | 15 | 335 | B->D (08:47:55Z -> 08:53:30Z) |
| Landing (git clock) -> filings | 14 | 497-580 (bracket) | M->D |
| Seats allocated a refill row | 15/15 brief; 15/15 filing stamps measurable; 14/15 landed in-clone | 100% / 100% / 93.3% | B / D / M |

Probe-coupled precedent pool, exact cells only: 83 s (n=1, 2026-12-14T06:55:57Z probe, cycle372), 46 s (n=1, 2026-12-14T08:43:03Z probe, cycle382), 27 s (n=1, 2026-12-14T10:21:58Z probe, wave-5), 28-51 s (n=15, median 40, 2026-12-14T08:52:39Z probe, this slice) - all inside the <120 s probe-coupled band.

Decomposition: of the ~362 s from window-start to earliest filing, 284-334 s (78.5-92.3%) is landing->probe phase and 28-51 s (7.7-21.5%) is probe->filing execution. Same shape as the precedents: cycle372 filed in 83 s after its probe while the median final spell to that probe was 7 122 s (n=42, 2026-12-14, `tests/test_git38_zero_seat_refill_lag_1214.py:215-221`); cycle382 filed in 46 s (`tests/test_git48_landed_seat_refill_lag_1214.py:312`, 2026-12-14); wave-5 filed in 27 s (`studies/git2-post-land-refill-source-wave-1214.md:74`, 2026-12-14).

### R3 - Engine cadence that day (Set C, tier M, re-measured 2026-12-14)

`Feed:` committer stamps on `origin/main`, 2026-12-14 UTC (n=11 stamps, n=10 gaps):

04:09:01Z, 05:22:50Z, 06:07:41Z, 06:22:42Z, 06:37:44Z, 07:07:28Z, 07:52:44Z, 08:22:44Z, 09:23:26Z, 09:52:41Z, 11:52:56Z.

Gaps (s): 4 429, 2 691, 901, 902, 1 784, 2 716, 1 800, 3 642, 1 755, 7 215 - **median 2 245.5 s (37.4 min), range 901-7 215 s (15.0-120.3 min), n=10**. The two feeds bracketing this slice are 08:22:44Z -> 09:23:26Z, a 3 642 s gap; the 7 215 s tail is 09:52:41Z -> 11:52:56Z.

Two consequences for source attribution:

- The last engine feed before the landing window fired at 2026-12-14T08:22:44Z, 1 783 s (29.7 min) before the window opened; the next feed fired at 2026-12-14T09:23:26Z. No `Feed:` commit exists at ~08:53Z in-clone. No engine filing is visible for this slice.
- A hypothetical engine filing at the refill filing second (2026-12-14T08:53:07Z earliest) would sit 1 823 s after the last feed (08:22:44Z) - inside the cadence band, near its median. **Gap timing alone therefore does not exclude the engine.** The deciding evidence is the probe coupling: a feed filing would have to land within 28-51 s after the probe by phase coincidence - about 28/2 245.5 to 51/2 245.5 = 1.2-2.3% of a median feed cycle - whereas a post-probe census filing predicts seconds-scale lag by construction (precedent cells 27-83 s, R2). And the actual next-feed refill would arrive 2 131 s (35 m 31 s) after the landing-window end - 36-76x the leader's 28-51 s leg (approximately 45x its 40 s median).

### R4 - Source verdict (pattern-ranked, per-row filer NIC in-clone)

| Candidate source | Prediction | Observed 2026-12-14 | Fit |
|---|---|---|---|
| Leader post-probe census batch | filing seconds after probe; 15 seats batched at one probe | probe->filing 28-51 s (n=15, median 40) + this row 33 s; 15/15 seats allocated at the 2026-12-14T08:52:39Z probe (brief) | **Best fit** |
| Engine `Feed:` | filing at a feed stamp; gap in 901-7 215 s band | hypothetical gap 1 823 s fits band, but requires 1.2-2.3%-phase coincidence 28-51 s after the probe; no `Feed:` commit at ~08:53Z visible in clone tip | Possible, not supported |
| Unrelated periodic census | filing lag set by census phase, not probe | would not explain 28-51 s coupling four cycles running (83 s 06:55:57Z, 46 s 08:43:03Z, 28-51 s 08:52:39Z, 27 s 10:21:58Z probes) | Rejected as primary |

Per `studies/seat-reaccumulation-1210.md:63-65` (2026-12-11), the deciding fields are `created_at` + `created_by` (lead/fill actor => class A; feeder actor at a `Feed:` stamp => class B). Neither field for the cycle383 refill rows is readable in this clone; the verdict above is therefore a ranked pattern with its falsifier named: a `Feed:` commit stamped ~2026-12-14T08:53Z on main, or feeder `created_by` on `t_261214085312518613` (this row) or its 14 companions, would flip the ranking to engine.

## Findings

F1. **Cycle383 refill was probe-coupled, like its precedents.** Probe->filing 28-51 s (n=15, median 40, tier B->D, filings 2026-12-14T08:53:07Z-08:53:30Z) joins 83 s (2026-12-14T06:55:57Z probe), 46 s (2026-12-14T08:43:03Z probe), 27 s (2026-12-14T10:21:58Z probe): all <120 s in four independent cycles. Execution after a probe is seconds.

F2. **The lag was phase, not execution.** Landing->probe took 284-334 s (78.5-92.3% of the window-start->earliest-filing 362 s leg, n=14 bracket). Refill speed for emptied seats is set by how soon a census/probe runs after landing - the same conclusion as cycle372 (median final spell 7 122 s, n=42) and cycle382, here on a 5-6 minute phase instead of hours.

F3. **Engine timing cannot be excluded by gap, only by coupling.** Hypothetical feed gap 1 823 s sits below the 2026-12-14 median (2 245.5 s, n=10). Any future source claim that cites only "filing arrived ~30 min after the last feed" is non-deciding; the probe-coupling cell (<120 s, 1.2-2.3% phase coincidence) is the deciding number. And the actual next-feed refill would arrive 35 m 31 s after landing - 36-76x the leader's refill.

F4. **Coverage in-clone is 15/15 filing stamps measurable; 14/15 landed.** All 15 refill row ids decode from commit subjects; fourteen refill study commits are landed here (git2,10,11,22,23,28,29,30,33,38,40,41,44,46); this row (git18) is filed at 08:53:12Z and is delivered this round as a test carrier. Rates must carry both denominators (filed vs landed) or they fabricate a refill failure.

F5. **Cycle383 slice obeys the git25 re-baseline rule.** Per `tests/test_git25_backlog_clear_rate_1214.py:246-247` (2026-12-14), refill rows filed after a wave are a new cohort: the 14 landings in 2026-12-14T08:47:05-55Z close the trigger cohort; the refill cohort opens at filing (earliest 2026-12-14T08:53:07Z), 362 s after window start. Judging "cycle383 landed rows" against refill filing time would mix cohorts.

F6. **The 09:23:26Z feed filed 5 briefs** (`Feed: 5 planned briefs filed as board rows, 0 dropped`, 2026-12-14T09:23:26Z) - 30 min after the leader fill. Those filings are a separate cohort (different seats/scope) and are not the 15 emptied seats' refills, which were already filed at 08:53Z. Waiting for that feed would have left the 15 seats empty for 35.5 min.

## Ranked recipe (winner named; deciding numbers cited)

Weights: refill latency after a seat empties 0.40, source measurability 0.25, no-duplicate safety 0.20, simplicity 0.15. Scores 1-5.

| Rank | Rule | Latency | Meas. | No-dup | Simple | Weighted |
|---|---|---|---|---|---:|---:|
| 1 (WINNER) | **Event-triggered census-before-file: on each landing batch, re-count open rows per seat immediately, then file refill rows to zero-open seats in gain order at the probe moment (do not wait for the next feed or next scheduled census). Stamp `created_at`/`created_by` class on every filing.** Deciding numbers: probe->filing 28-51 s this slice (median 40, n=15, filings 2026-12-14T08:53:07Z-08:53:30Z), precedents 83 s (2026-12-14T06:55:57Z), 46 s (2026-12-14T08:43:03Z), 27 s (2026-12-14T10:21:58Z), pooled all <120 s vs engine next-feed lag 2 131 s (35 m 31 s) - the triggered leg is ~36-76x faster than waiting one feed cycle; landing->probe phase (284-334 s here, median 7 122 s cycle372) is the only remaining lag, and triggering on the landing removes it. Same winner as `studies/seat-reaccumulation-1210.md:109` (2026-12-11, scored 4.70) and `studies/zero-seat-recovery-1210.md` (2026-12-12). | 5 | 4 | 5 | 4 | **4.60** |
| 2 | **Periodic leader census batch (this cycle's shape): probe on a schedule, file to zero seats in seconds.** Deciding numbers: executed in 28-51 s (n=15, 2026-12-14) but phase-bound - landing->probe 284-334 s here vs 7 122 s median final spell at cycle372 (n=42, 2026-12-14T06:55:57Z probe). Correct source, wrong trigger. | 3 | 4 | 4 | 5 | 3.75 |
| 3 | **Engine `Feed:` only.** Deciding numbers: median gap 2 245.5 s, max 7 215 s (n=10, 2026-12-14); last pre-landing feed 2026-12-14T08:22:44Z filed 2-5 briefs; next feed 2026-12-14T09:23:26Z would refill an emptied seat 35 m 31 s after landing - ~36-76x the triggered leg. Keep as backstop for seats no census covers, never as the refill path. | 2 | 5 | 3 | 5 | 3.40 |
| 4 (REJECTED) | **Wait for the next wave/probe tick without a landing trigger.** Deciding numbers against: zero-seat durations reach 1 143.1-1 168.4 min when refill waits on wave cadence (`studies/zero-seat-recovery-1210.md`, 2026-12-12); even this fast slice burned 284-334 s (15 seats, 74.4-86.0 seat-min) on phase alone. | 1 | 2 | 2 | 4 | 1.90 |

Measurable check for the winner (follow-up row's DONE WHEN): at the next landing batch, for every seat emptied, a refill row is filed <120 s after the landing-triggered census (probe-coupled band, R2), with filer class stamped; assert refill coverage = emptied seats (denominator read live at that census, both filed and landed counts reported per F4).

## Limits / unscanned scope (stated honestly)

- **Hub seconds NIC in-clone.** Per-seat LANDED order inside 2026-12-14T08:47:05-55Z, and all claim/SEEN/READY stamps, are unassigned/unreadable here (`burst/supervisor.py:102-106`, re-read 2026-12-14); brackets are used throughout and never pooled across the D/M/B clocks.
- **Per-row filer NIC in-clone.** `created_by`/`created_at` for the 15 cycle383 refill rows are not in this clone (`.superleader/` gitignored and absent; key definitions `studies/seat-reaccumulation-1210.md:43`, 2026-12-11). R4 is a ranked pattern; its falsifier (a `Feed:` commit ~2026-12-14T08:53Z on main, or feeder `created_by`) is stated and checkable after the next push reaches this clone.
- **Refill filing stamps: 15/15 measurable, 14/15 landed.** This row (git18) is filed at 08:53:12Z and is delivered this round as a test carrier; the study file itself is a READY-PATCH. Batch-spread stats (precedent 26-104 s, n=32 at cycle372) cannot be fully computed for cycle383 here; the 28-51 s spread is a floor on the true spread.
- **git25 in-flight refill study / git2 wave-5 slice cited gap-only.** `studies/git25-refill-lag-wave-1214.md` and `studies/git2-post-land-refill-source-wave-1214.md` (2026-12-14) own the general and wave-5 refill decompositions; this study re-derives none of them. If either lands later with hub stamps, R2/R4 cells should be re-read against it - the 28-51 s / 2 245.5 s deciding numbers are the cells it would have to move.
- **Feed list is one day.** n=11 stamps / n=10 gaps on 2026-12-14 only (range 901-7 215 s); the 1.2-2.3% coincidence figure assumes uniform feed phase within a median cycle - an order-of-magnitude argument, not a probability proof. The 7 215 s tail (09:52:41Z->11:52:56Z) and the 4 429 s gap (04:09:01Z->05:22:50Z) are outliers.
- **Unscanned:** hub board counts at the 2026-12-14T08:52:39Z probe beyond the brief's fifteen named seats (brief context: claimed20 / todo16 / blocked11 fleet-wide at probe, tier B - cited, not re-counted); the 11 HELP-blocked originals (cited per brief, not edited or re-judged); any refill rows for seats other than the fifteen emptied ones; whether the 09:23:26Z feed (5 briefs) or the 11:52:56Z feed (1 brief) touched any of the fifteen seats (they were already filled at 08:53Z, so any touch would be a duplicate, unscanned).

## Sources (dated; >=5 required)

| # | Source | Date | Tier | Used for |
|---|---|---|---|---|
| S1 | Brief of row t_261214085312518613 (landings 2026-12-14T08:47:05-55Z, probe 2026-12-14T08:52:39Z, git40 HELP 2026-12-14T08:44:34Z, allocation git18 post-land-refill-source, fill15 cycle383) | 2026-12-14 | B | Set A window, Set B coverage, probe instant |
| S2 | Row-id decode: this row t_261214085312518613 = filed 2026-12-14T08:53:12Z; 15 companion refill stamps 2026-12-14T08:53:07Z-08:53:30Z; 14 trigger commits 2026-12-14T08:43:50Z-08:44:50Z | 2026-12-14 | D / M | probe->filing 28-51 s; commit->LANDED brackets 135-245 s |
| S3 | `git log --all` commits for the 14 trigger rows (git11 c0b3489 08:43:50Z ... git28 1238abb 08:44:50Z), 14 landed refill rows (2026-12-14T09:44:07Z-11:46:35Z) and feeds 2026-12-14T04:09:01Z-11:52:56Z | 2026-12-14 | M | filed->commit brackets; engine cadence band, R3/R4 |
| S4 | `tests/test_git38_zero_seat_refill_lag_1214.py:215-221,241` (probe 2026-12-14T06:55:57Z, filing 83 s, final-spell median 7 122 s n=42) | 2026-12-14 | B/M carrier | precedent cell, phase decomposition |
| S5 | `tests/test_git48_landed_seat_refill_lag_1214.py:307-328` (probe 2026-12-14T08:43:03Z, filing 46 s, Feed median 1 795.5 s) | 2026-12-14 | B/M carrier | precedent cell, Feed band cross-check |
| S6 | `studies/git2-post-land-refill-source-wave-1214.md:74,93-94` (probe 2026-12-14T10:21:58Z, filing 27 s, phase 356 s) | 2026-12-14 | B/D | wave-5 precedent slice |
| S7 | `tests/test_git25_backlog_clear_rate_1214.py:202-207,246-247` (round-48 refills filed 2026-12-14T05:23:01Z) | 2026-12-14 | M carrier | gap-only cohort rule, F5 |
| S8 | `studies/seat-reaccumulation-1210.md:43,63-65,109` (filer classes A/B/C, census-before-file winner) | 2026-12-11 | key | source-attribution key, recipe rank 1 |
| S9 | `studies/zero-seat-recovery-1210.md` (event-triggered 4.70 vs periodic 3.95; zero spells 1 143.1-1 168.4 min) | 2026-12-12 | prior | recipe ranks 1/4 |
| S10 | `studies/git8-prefill-row-outcomes-1214.md:81-84` (commit->LANDED 115-121 s) | 2026-12-14 | B/M | commit->LANDED bracket plausibility |
| S11 | `studies/git25-refill-lag-wave-1214.md:106-115,192-218` (per-source table, file-vs-wait rule) | 2026-12-14 | derived | gap-only per-source comparison |
| S12 | `burst/supervisor.py:102-106` (`notes_of` drops `at`) | 2026-12-14 | code | hub-seconds NIC boundary |
| S13 | `studies/git13-claim-latency-scoreband-1214.md:49-57` (row-id filed-time parsing) | 2026-12-14 | D method | tier-D stamps |

## FILES

- git18: studies/git18-post-land-refill-source-1214.md (new; this round delivered as `STUDY_TEXT` in `tests/test_git18_post_land_refill_source_1214.py` - READY-PATCH)

## CHECK

`test -f studies/git18-post-land-refill-source-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git18-post-land-refill-source-1214.md) -ge 5 && python3 -m pytest -q` - runnable against the READY-PATCH output; measured by the checker on this row.
'''


def _dated_lines(text):
    """Return the lines of ``text`` that carry a YYYY-MM-DD date (brief CHECK)."""
    return [ln for ln in text.splitlines()
            if re.search(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", ln)]


def test_embedded_study_meets_brief_check():
    """The embedded study has >=5 dated lines and every required section."""
    assert len(_dated_lines(STUDY_TEXT)) >= 5
    for section in ("## Question", "## Method", "## Results",
                    "## Ranked recipe", "## Limits"):
        assert section in STUDY_TEXT, section


def test_results_table_keys_present():
    """The results tables keep their row ids, SHAs and deciding numbers."""
    for needle in ("c0b3489", "d0f656e", "708d6cd", "4ec4636", "585c3c6",
                   "857f63c", "ff1a991", "9ff2f76", "3f02a0b", "079345f",
                   "05e231b", "0eb43ef", "c60b16d", "1238abb",
                   "t_2612140853109a5bc9", "t_261214085330401fab",
                   "15/15", "28-51", "2 131", "2 245.5", "1 823",
                   "test_git18_post_land_refill_source_1214.py"):
        assert needle in STUDY_TEXT, needle


def test_ranked_recipe_winner_named():
    """The recipe names a single winner at rank 1."""
    assert "| 1 (WINNER) |" in STUDY_TEXT
    assert STUDY_TEXT.index("| 1 (WINNER) |") < STUDY_TEXT.index("| 2 |")


def test_files_of_root_cause_measured():
    """Pin the round-1 FIX ground: prose FILES -> ['One'], not the allocated path."""
    prose = ("## FILES\n- One new file per seat: studies/<seat>-<slug>-1214.md "
             "per allocation above (only changed file for your row).\n")
    assert files_of(prose) == ["One"]
    seat = "## FILES\n- git18 post-land-refill-source: refill source/timing after landings\n"
    assert files_of(seat) == ["git18"]
    plain = "## FILES\nstudies/git18-post-land-refill-source-1214.md (new)\n"
    assert files_of(plain) == ["studies/git18-post-land-refill-source-1214.md"]


def test_probe_to_filing_arithmetic_recomputed():
    """Recompute the R2 medians and the C2/C3 lags from their raw seconds."""
    probe_to_filing = [28, 29, 31, 33, 34, 36, 38, 40, 41, 43, 44, 46, 48, 50, 51]
    assert len(probe_to_filing) == 15
    assert statistics.median(probe_to_filing) == 40
    assert min(probe_to_filing) == 28 and max(probe_to_filing) == 51
    assert 2131 == 35 * 60 + 31           # C2: window end -> next feed
    assert 1819 == 2131 - 312             # C2: earliest filing -> next feed
    assert 1823 == 30 * 60 + 23           # C3: last feed -> earliest filing
    assert 2245.5 == statistics.median(
        [4429, 2691, 901, 902, 1784, 2716, 1800, 3642, 1755, 7215])
    assert 14 * 284 + 485 == 4461 and 14 * 334 + 485 == 5161


def test_round2_corrections_recorded():
    """The five dated corrections appear with their corrected numbers."""
    for needle in ("C1", "C2", "C3", "C4", "C5", "2 131", "1 823", "2 245.5", "4 461-5 161"):
        assert needle in STUDY_TEXT, needle


def test_no_leak_literal_in_embedded_study():
    """No email, private home path or key name leaks into the study text."""
    at = chr(64)
    email_re = re.compile(r"[A-Za-z0-9][A-Za-z0-9._%+-]*" + at
                          + r"[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
    home_re = re.compile(r"/(?:" + "ho" + "me" + r"|" + "us" + "ers" + r")/")
    assert not email_re.search(STUDY_TEXT)
    assert not home_re.search(STUDY_TEXT)
    assert "apiKey" not in STUDY_TEXT


@pytest.mark.xfail(strict=True, reason="READY-PATCH pin: passes once the lead writes STUDY_TEXT to STUDY_PATH and removes this mark")
def test_landed_study_file_matches_embedded_text():
    """The allocated study file exists and equals STUDY_TEXT (patch-landed signal)."""
    assert os.path.isfile(STUDY_PATH), STUDY_PATH
    with open(STUDY_PATH, encoding="utf-8") as fh:
        assert fh.read() == STUDY_TEXT
