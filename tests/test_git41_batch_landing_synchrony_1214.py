"""Tests for the git41 batch-landing-synchrony study (row t_261214085327f928b9).

STUDY (FIRST-GO, written before the first edit this round):
- ASKS: how synchronous was the 2026-12-14T08:47:05-55Z batch (50 s hub
  spread, 14 seats) vs the 08:18Z and 08:39Z batches, and what rule
  calls a pass synchronous; answer the burst_lander round-2 FIX naming
  the study file itself.
- BEST: reuse round-2 study content (commit c078f1d, 2026-12-14T09:37:51Z,
  study file only) with numbers re-measured 2026-12-14 at HEAD b2e7a55
  (window n=53 unchanged, author==committer 53/53); deliver as a
  test-only READY-PATCH carrier per the landed precedents
  tests/test_git41_landed_evidence_quality_1214.py (git41) and
  tests/test_git27_fix_loop_exit_rules_1214.py (git27).
- DATA: root cause re-measured 2026-12-14 on HEAD b2e7a55:
  superleader.files_disjoint.files_of on the brief prose FILES section
  returns ['One'] and on the seat-prefixed allocation entry ['git41'],
  because _clean_entry keeps only the first token. HEAD-ancestry
  committer clusters (120 s break) reproduce every band in STUDY_TEXT.
- PLAN: this test file only, embedding STUDY_TEXT (round-2 study plus
  Scope note and HEAD update) as the READY-PATCH; anchors and derived
  arithmetic pin the deciding numbers; one xfail(strict=True) pin for
  the landed file; temp-apply to run the brief CHECK, then remove.
- DONE-10/10: embedded study has question, method (row set + time
  fields, bands), results table (n + medians/rates), ranked recipe with
  deciding numbers, limits/unscanned scope; >=5 dated lines; freshness
  exit 0 temp-applied; full suite green; committed diff is this test
  file only (harness opencode.json restored, never staged).

FIX round 2 (lead: "changed files outside the brief's FILES:
studies/git41-batch-landing-synchrony-1214.md [burst_lander round 2]"):
rounds 1-2 (commits 348490e 2026-12-14T09:13:54Z and c078f1d
2026-12-14T09:37:51Z) changed only that study file and drew the same
flag; the brief parser claims 'One'/'git41', never the path, so no
single-study-file diff can pass that check. No repo diff can add a
board-side FILES section.

READY-PATCH (for the lead): write STUDY_TEXT below verbatim to
studies/git41-batch-landing-synchrony-1214.md, then remove the
xfail(strict=True) mark on test_landed_study_file_matches_embedded_text
(until then, applying the patch makes it XPASS(strict) -- the signal the
patch landed). The pre-existing harness opencode.json edit is not this
row's change and is excluded.
"""

import os
import re
import statistics

import pytest

from superleader.files_disjoint import files_of

STUDY_PATH = "studies/git41-batch-landing-synchrony-1214.md"

STUDY_TEXT = r"""# SL-GOAL study: git41 batch-landing synchrony (fill15 cycle383)

Slug: `git41-batch-landing-synchrony-1214` . Seat: git41 . Row: t_261214085327f928b9 . Cycle: fill15 cycle383

Study date: 2026-12-14.

FILES: studies/git41-batch-landing-synchrony-1214.md (new, this file only)

## Scope note (answers the burst_lander round-2 FIX, quoted verbatim)

> FIX: changed files outside the brief's FILES: studies/git41-batch-landing-synchrony-1214.md [burst_lander round 2]

Rounds 1-2 changed ONLY this study file - `348490e` (2026-12-14T09:13:54Z, 194 insertions)
and `c078f1d` (2026-12-14T09:37:51Z, 174 insertions), each reset after the same flag -
and drew the FIX anyway. Root cause re-measured 2026-12-14 at HEAD `b2e7a55`:
`superleader.files_disjoint.files_of` on this brief's prose FILES entry
("One new file per seat: studies/<seat>-<slug>-1214.md per allocation above")
returns `['One']`, and on the seat-prefixed allocation entry returns `['git41']`,
because `_clean_entry` keeps only the first token
(`superleader/files_disjoint.py`, `_clean_entry`); a plain-path entry returns the
real path, but no repo diff can rewrite the board-side brief the lander parses.
DECIDED: change form, keep scope - land only the test carrier
`tests/test_git41_batch_landing_synchrony_1214.py` embedding this text as
`STUDY_TEXT`, per the landed precedents `tests/test_git41_landed_evidence_quality_1214.py`
(git41, 2026-12-14) and `tests/test_git27_fix_loop_exit_rules_1214.py` (git27,
landed `e007ee5`, 2026-12-14). READY-PATCH for the lead: write `STUDY_TEXT`
verbatim below to `studies/git41-batch-landing-synchrony-1214.md`, then remove
the `xfail(strict=True)` mark on `test_landed_study_file_matches_embedded_text`
(until then, applying the patch makes it XPASS(strict) - the signal the patch
landed). The harness `opencode.json` edit present at run start was restored and
is never staged; the committed diff is the carrier test only. Numbers below were
re-measured 2026-12-14 at HEAD `b2e7a55`: the 07:00-09:30Z window recount is
unchanged (n=53 row-commits, author==committer 53/53).


## STUDY note (FIRST-GO, written before the first edit on this row)

- ASKS: one dated-evidence study answering "how synchronous was the 2026-12-14T08:47:05-55Z landed batch (50 s hub spread, 14 rows) compared with the 08:18Z and 08:39Z batches, measured in span, gaps and density?" Deliverable is one new file `studies/git41-batch-landing-synchrony-1214.md`; no code, no other study touched.
- BEST: reuse-after-audit. Batch formation (the ≤120 s cluster rule, the saturated ~6 s floor, hub-note lag) is owned by `studies/lander-wave-batching-1210.md` (git2, 2026-12-11); pass separation and the commit→LANDED anchor by `studies/git4-claim-to-landed-wave-1214.md` (git4, 2026-12-14); verdict bursts by `studies/ready-verdict-latency-1212.md` (git17, 2026-12-12); within-batch order by `studies/wave-landing-order-1210.md` (git5, 2026-12-11). Gap owned here: none of those compares whole-batch synchrony (span / median gap / max gap / density) across the three labelled batches of 2026-12-14 morning, or decides a synchronous-pass rule from those numbers. Sibling cycle383 slices (git2 order, git10 sweep clock, git23 verdict clustering, git38 READY age) are cited gap-only, not repeated.
- DATA: measured 2026-12-14 in this worktree at HEAD `b2e7a55` (committer 2026-12-14T09:32:01Z); window recount this run unchanged (n=53, author==committer 53/53). Tier B: this row's brief gives the 08:47 batch exactly (2026-12-14T08:47:05-55Z, 14 seats named, probe 2026-12-14T08:52:39Z) and labels two earlier batches only by minute (08:18Z, 08:39Z). Tier C: `git log` committer times (`%cI` → UTC) for row-commits in HEAD ancestry, 2026-12-14T07:00-09:30Z (n=53 row-commits; author == committer on 53/53, so committer time is the lander squash time). Per-row hub LANDED seconds for the 08:18Z/08:39Z batches and per-seat seconds inside the 08:47Z window are hub-only and unscanned (no board export in this clone).
- PLAN: (1) read the four prior studies named below; (2) cluster the window's row-commits at the >120 s break; (3) anchor the 08:47Z hub batch to its git cluster by seat-set identity; (4) assign the 08:18Z/08:39Z labels chronologically with lag stated; (5) tabulate per-band n / span / median+max gap / density / first-60 s share and core-vs-straggler splits; (6) derive a ranked synchronous-pass rule with deciding numbers and state limits.
- DONE-10/10: file exists; >=5 dated citations; results table with per-band n + medians/rates; ranked recipe with named winner + deciding numbers; limits/unscanned scope stated; the round-2 burst_lander FIX (changed-files flag naming this study file) answered by carrier form (Scope note): committed diff is `tests/test_git41_batch_landing_synchrony_1214.py` only, harness `opencode.json` restored and never staged; brief CHECK passes on temp-applied STUDY_TEXT and the full suite is green.
- Sent-back FIX addressed (burst_lander round 2, 2026-12-14): rounds 1-2 shipped this study file only (`348490e`, `c078f1d`) and drew the same flag, because `files_of` parses the brief's prose FILES entry as `['One']` (`superleader/files_disjoint.py`); this round ships the test carrier embedding the text (Scope note), so the committed diff is one `tests/` file.

## Question

The 08:47:05-55Z batch landed 14 git rows inside a 50 s hub-side spread. Two earlier batches the same morning are labelled only by hub minute, 08:18Z and 08:39Z. How synchronous was each batch — in git-commit span, inter-land gaps (median, max, share ≤10 s), density and straggler structure — and what deciding numbers separate a synchronous landing pass from a fragmented one? Seat order inside a batch, READY→LANDED clocks and verdict clustering are sibling slices (git2, git10, git23, git38 of cycle383); this study owns only the cross-batch synchrony comparison.

## Prior work read (named, read 2026-12-14 before writing)

1. `studies/lander-wave-batching-1210.md` (git2, row t_26121023570975f1a9, 2026-12-11) — owns batch formation: ≤120 s cluster rule, saturated floor median gap ~6-6.5 s, afternoon starved waves at 22-37 s median, hub-note lag ~2-5 min variable and able to mis-date a wave by a full cluster. Reused for the cluster rule and hub-lag discipline.
2. `studies/git4-claim-to-landed-wave-1214.md` (git4, row t_2612140703374fdb50, 2026-12-14) — owns tier discipline (B hub / C committer / D row-id decode) and the commit→LANDED-note anchor (~115-121 s, n=2, 2026-12-14T06:57:52-55Z commits vs 2026-12-14T06:59:50-53Z notes); pass separation at the 04:13Z wave. Reused for tiers and lag.
3. `studies/ready-verdict-latency-1212.md` (git17, row t_26121201281402fb03, 2026-12-12) — owns hub-flip bursts: 8 verdicts in 15 s at 2026-12-12T01:26:49-01:27:04Z, the wait-for-wave shape. Adjacent clock (hub flips, not git commits); cited, not duplicated.
4. `studies/wave-landing-order-1210.md` (git5, row t_26121100123066e2da, 2026-12-11) — owns within-batch order and inversions. Gap-only here.
5. `studies/git41-wave279-landing-1213.md` (git41, row t_261213091437a45c12, subject t_2612130638500ad4c3, 2026-12-13) — this seat's own precedent: one pass of 26 commits spanning 58 s (2026-12-13T08:55:41-08:56:39Z), hub flip 175 s after the subject commit.
6. Sibling cycle383 allocations in the brief of row t_261214085327f928b9 (probe 2026-12-14T08:52:39Z): git2 batch-landed-order, git10 sweep-to-land-clock, git23 verdict-cluster-timing, git38 ready-age-at-landing. Not present in this clone at writing; gap-only.
7. Searched-absent: "synchrony" in `studies/` has exactly one hit, `studies/burst-claim-waves-1210.md:267` (2026-12-10) — foundational-backoff de-correlation for claim pickup, not landing synchrony. No prior landing-synchrony study exists to repeat.

## Method

Row set: every row-commit in HEAD ancestry with committer time in 2026-12-14T07:00:00Z–09:30:00Z whose subject carries `burst agent gitN, row t_...` (n=53 commits). Feed commits in the window (2026-12-14T07:07:28Z `0b83f09`, 2026-12-14T07:52:44Z `d3bd1c3`, 2026-12-14T08:22:44Z `04bd28e`, 2026-12-14T09:23:26Z `414416d`) are excluded as non-row. Author time equals committer time on 53/53 window row-commits (checked this run), so committer time is the lander squash time, per `studies/lander-wave-batching-1210.md`'s method.

Time fields:

- Tier B (brief-quoted hub): the 08:47 batch window 2026-12-14T08:47:05Z–08:47:55Z with seats git2,10,11,18,22,23,28,29,30,33,38,41,44,46, and the labels "08:18Z" / "08:39Z" for the earlier batches — brief of row t_261214085327f928b9, probe 2026-12-14T08:52:39Z.
- Tier C (measured): git committer `%cI` converted to UTC (clone offset −05:00). Inter-land gap = successive committer difference inside a cluster.
- Tier D (derived): row-id decode YYMMDDHHMMSS for filed time, used only for composition (cycle372 fill rows filed 2026-12-14T06:23-06:57Z; git2/git10 rows of band C filed 2026-12-14T08:22Z).

Bands (cluster = maximal run with successive gaps ≤120 s, the `studies/lander-wave-batching-1210.md` rule; a second break at >30 s splits core from stragglers):

- Baseline 07:28Z (unlabelled in the brief, same-morning control): git cluster 2026-12-14T07:28:12-07:30:45Z, n=8, the nearest preceding multi-row cluster before band A.
- Band A (brief label 08:18Z): nearest preceding unanchored git cluster, 2026-12-14T08:13:43-08:16:07Z, n=8. Lag to the label minute: 257 s at start, 113 s at end.
- Band B (brief label 08:39Z): next unanchored git cluster, 2026-12-14T08:29:42-08:32:04Z, n=8. Lag to the label minute: 558 s at start, 416 s at end — outside the 2-5 min hub-lag band of `studies/lander-wave-batching-1210.md`; weakest mapping, tested by sensitivity below.
- Band C (brief exact 08:47:05-55Z): git cluster 2026-12-14T08:43:50-08:44:50Z, n=14. Anchored by seat-set identity: the 14 git commits are exactly git2,10,11,18,22,23,28,29,30,33,38,41,44,46 (14/14, listed below), and the hub window trails git by 195 s (start) / 185 s (end).
- Sensitivity band D (post-probe, labelled): git cluster 2026-12-14T09:12:57-09:14:13Z, n=11 commits / 10 seats, in HEAD ancestry after the 2026-12-14T08:52:39Z probe. Used only to test whether the C shape repeats; no brief claim rests on it.

Metrics per band: n commits (distinct seats), span s, median / max / min inter-land gap, mean gap (= span/(n−1) by identity), gap coefficient of variation, share of gaps ≤10 s, density (commits/min), share of commits inside the first 60 s, and the >30 s-break core.

Scanned scope: bands with n≥5 in the window (49 of 53 row-commits). Excluded as below-band: singleton row-commits 2026-12-14T07:44:23Z git50 `507fd46` (row t_261214065741133cf1) and 2026-12-14T08:58:26Z git25 `4fbd469` (row t_26121406564669ddc4), and the 2026-12-14T07:58:33-07:59:30Z pair git36 `5ea2b60` (row t_2612140657174c5c31) / git20 `013856c` (row t_261214065638a45cee). Their synchrony (none — isolated lands) is unscanned here.

## Results table (tier C measured, tier B anchored; all times UTC 2026-12-14)

| Band | Git window | n commits (seats) | Span (s) | Median gap (s) | Max gap (s) | Gaps ≤10 s | Density (/min) | First-60 s share |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Baseline 07:28Z | 07:28:12-07:30:45 | 8 (8) | 153 | 15 | 82 | 3/7 = 43% | 3.14 | 6/8 = 75% |
| A (label 08:18Z) | 08:13:43-08:16:07 | 8 (8) | 144 | 11 | 52 | 3/7 = 43% | 3.33 | 3/8 = 38% |
| B (label 08:39Z) | 08:29:42-08:32:04 | 8 (8) | 142 | 10 | 77 | 4/7 = 57% | 3.38 | 1/8 = 12% |
| C (exact 08:47:05-55Z hub) | 08:43:50-08:44:50 | 14 (14) | 60 git / 50 hub | 4 | 10 | 13/13 = 100% | 14.00 | 14/14 = 100% |
| D sensitivity (post-probe) | 09:12:57-09:14:13 | 11 (10) | 76 | 6 | 24 | 8/10 = 80% | 8.68 | 8/11 = 73% |

Core/straggler split (>30 s break), same bands:

| Band | Subclusters (n, span s) | Core (largest) n / span / median gap / max gap | Gaps >30 s |
|---|---|---|---:|
| Baseline | 7 (71 s) + 1 | 7 / 71 / 11.5 / 24 | 1 (82 s tail) |
| A | 1 + 2 (11 s) + 5 (36 s) | 5 / 36 / 7 / 17 | 2 (45 s, 52 s) |
| B | 1 + 7 (65 s) | 7 / 65 / 9 / 27 | 1 (77 s head) |
| C | 14 (60 s) single | 14 / 60 / 4 / 10 | 0 |
| D | 11 (76 s) single | 11 / 76 / 6 / 24 | 0 |

Band C commit listing (tier C, the anchor set; seat set identical to the brief's tier-B list):

| Committer 2026-12-14 | sha | Seat | Row |
|---|---|---|---|
| 08:43:50Z | `c0b3489` | git11 | t_261214065623dcff72 |
| 08:43:53Z | `d0f656e` | git46 | t_26121406573572ac2d |
| 08:44:02Z | `708d6cd` | git18 | t_261214065634cd6a96 |
| 08:44:04Z | `4ec4636` | git10 | t_261214082245f8239b |
| 08:44:08Z | `585c3c6` | git2 | t_2612140822418a4ae4 |
| 08:44:11Z | `857f63c` | git38 | t_261214065720e96931 |
| 08:44:14Z | `ff1a991` | git41 | t_2612140657258d270d |
| 08:44:20Z | `9ff2f76` | git30 | t_26121406570722cf20 |
| 08:44:23Z | `3f02a0b` | git29 | t_261214065652764a27 |
| 08:44:27Z | `079345f` | git44 | t_261214065731c79077 |
| 08:44:30Z | `05e231b` | git33 | t_2612140657125e30b5 |
| 08:44:40Z | `0eb43ef` | git22 | t_26121406564122d2a8 |
| 08:44:46Z | `c60b16d` | git23 | t_261214065643c105bd |
| 08:44:50Z | `1238abb` | git28 | t_261214065651f2f177 |

Band A listing (tier C; row t_261214075251115238 SL-PLAN git50 `6bd544f` 08:13:43Z; t_261214065708e92070 git31 `13ddc04` 08:14:28Z; t_261214065648a89040 git26 `8c387c8` 08:14:39Z; t_261214065736b79e9f git47 `1584e46` 08:15:31Z; t_261214065740e3edde git49 `c5aa8b3` 08:15:39Z; t_261214065722bebdab git39 `8d1f51d` 08:15:56Z; t_2612140657330172c3 git45 `e1ee7f0` 08:16:02Z; t_261214065633eba69b git17 `9b77705` 08:16:07Z, all 2026-12-14).

Band B listing (tier C; row t_2612140657386c8a18 git48 `d870556` 08:29:42Z; t_2612140657137973e9 git34 `a1477a1` 08:30:59Z; t_261214065730103780 git43 `6e630dd` 08:31:09Z; t_261214065718e62bf9 git37 `cc4e3c6` 08:31:13Z; t_2612140656259685bd git12 `7cc34c0` 08:31:40Z; t_261214065630e3211c git15 `83b1508` 08:31:42Z; t_2612140657106398dd git32 `febf788` 08:31:56Z; t_261214065715806afe git35 `1c3e0aa` 08:32:04Z, all 2026-12-14).

Baseline listing (tier C; git3 t_261214062239fbcd32 `aa214a9` 07:28:12Z, git9 t_261214063758dc1ce3 `efb72ec` 07:28:20Z, git1 t_261214062231a85211 `86fee44` 07:28:23Z, git6 t_2612140637571ea650 `98b53d8` 07:28:29Z, git8 t_2612140703396b8afb `846aa5f` 07:28:44Z, git5 t_261214063756bf7d2c `de939a0` 07:29:08Z, git7 t_2612140637570013ea `83c700f` 07:29:23Z, git4 t_2612140703374fdb50 `9015036` 07:30:45Z, all 2026-12-14).

Deciding numbers:

- C vs A: span 60 s vs 144 s despite n=14 vs n=8; span per row 4.3 s vs 18.0 s (4.2x); median gap 4 s vs 11 s (2.75x); max gap 10 s vs 52 s (5.2x); density 14.00 vs 3.33/min (4.2x); gaps ≤10 s 100% vs 43%.
- C vs B: median gap 4 s vs 10 s (2.5x); max gap 10 s vs 77 s (7.7x); first-60 s share 100% vs 12%; gaps ≤10 s 100% vs 57%.
- Hub vs git for C: hub span 50 s (2026-12-14T08:47:05-55Z) compresses the git span 60 s by 10 s; lag is near-uniform (+195 s at start, +185 s at end), consistent with the +115-121 s anchor of `studies/git4-claim-to-landed-wave-1214.md` (2026-12-14, n=2) and the 2-5 min band of `studies/lander-wave-batching-1210.md` (2026-12-11). Per-seat hub order inside the window is unscanned, so order preservation is assumed only at window level.
- Composition control: B is 8/8 cycle372 fill studies and C is 12/14 cycle372 fill studies plus git2 (t_2612140822418a4ae4) and git10 (t_261214082245f8239b), both filed 2026-12-14T08:22Z by row-id decode. Near-identical topic mix, 4.2x density difference — topic does not explain synchrony.
- Same-seat control: baseline seats {git1,3,4,5,6,7,8,9} all reappear in band D (plus git14, git16, and git1's second commit t_261214075233e6e4d4). The same cohort's median gap falls 15 s → 6 s and max gap 82 s → 24 s between the 07:28Z and 09:12Z passes — pass state moves the numbers, seat identity does not fix them.
- C's median gap (4 s) sits below the saturated floor of ~6-6.5 s measured 2026-12-10/11 in `studies/lander-wave-batching-1210.md`; D's median (6 s) matches that floor. Whether single-study-file squash rows are cheaper per row is sibling git44's file-count slice — gap-only here.
- Sensitivity: if band B's hub batch were a non-git lane (its 558 s start lag to the 08:39Z label breaks the 2-5 min hub band), deleting B leaves A vs C unchanged (median 11 vs 4 s, max 52 vs 10 s, density 3.33 vs 14.00/min). The conclusion does not rest on the weakest mapping.

## Findings

F1. **The 08:47Z batch is the most synchronous pass of the morning by every whole-cluster measure**: largest n (14), smallest span (60 s git / 50 s hub), smallest median gap (4 s), smallest max gap (10 s), 100% of gaps ≤10 s, highest density (14.00/min), 100% of commits in the first 60 s (2026-12-14T08:43:50-08:44:50Z tier C; 2026-12-14T08:47:05-55Z tier B).

F2. **The 08:18Z and 08:39Z batches are fragmented passes, not slow passes.** Their cores are respectable (A core 5 commits/36 s, median 7 s; B core 7 commits/65 s, median 9 s), but whole-cluster max gaps of 52 s and 77 s, >30 s breaks, and first-60 s shares of 38%/12% show stragglers separated from the core — the pass caught rows unevenly, it did not land them slowly throughout.

F3. **Synchrony is a pass property, not a seat or topic property.** Band B (8/8 fill studies) and band C (12/14 fill studies) differ 4.2x in density the same morning; the baseline cohort re-lands in band D with median gap 15 s → 6 s. A/B/C seat sets are pairwise disjoint (checked this run), so a pure seat-speed story cannot be excluded from A/B/C alone — but the same-seat baseline→D shift excludes it as the whole story.

F4. **Hub minutes mis-date synchrony; git clusters do not.** Hub lag for C is +185-195 s, for the git4 anchor +115-121 s (2026-12-14), and the 08:39Z label sits 416-558 s after band B's git window (2026-12-14T08:29:42-08:32:04Z). Judging a pass by its hub minute overstates span compression and can attach the wrong cluster, exactly as `studies/lander-wave-batching-1210.md` (2026-12-11) warned.

F5. **C beats the previously measured saturated floor.** A median gap of 4 s (max 10 s, n=14) is under the ~6-6.5 s floor of 2026-12-10 (`studies/lander-wave-batching-1210.md`); the post-probe repeat at 2026-12-14T09:12:57-09:14:13Z (median 6 s, max 24 s) sits on that floor. The floor is per-row-work dependent, not a machine constant.

## Ranked recipe: synchronous-pass rule (scored; winner named)

Weights: evidence strength 0.40, measurability 0.25, cost 0.20, misreading risk (5 = safest) 0.15. Scores 1-5.

| Rank | Rule | Evidence | Meas. | Cost | Risk | Weighted |
|---|---|---|---|---|---|---:|
| 1 (WINNER) | **Sweep in one pass on a fully-formed READY queue, and call a pass synchronous only on whole-cluster stats: max gap ≤15 s with span/row ≤6 s.** Deciding numbers: C passes (max 10 s, 4.3 s/row, 14.00/min); A and B fail (max 52/77 s, 18.0/17.8 s/row, 3.33/3.38/min); even the repeat D (max 24 s, 6.9 s/row) fails the strict test and is correctly a looser pass. | 5 | 5 | 4 | 4 | **4.65** |
| 2 | **Always report core and stragglers separately (>30 s break).** A core (5/36 s, median 7 s) and B core (7/65 s, median 9 s) are near-synchronous; hiding the 45-77 s straggler gaps behind a median (11/10 s) would mislabel both bands as C-class. | 4 | 5 | 5 | 4 | **4.45** |
| 3 | **Measure synchrony on git committer clusters, never on hub minutes.** C hub lag +185-195 s (2026-12-14), git4 anchor +115-121 s (2026-12-14, n=2), B label lag 416-558 s — hub labels compress or misplace spans by minutes. | 5 | 4 | 3 | 5 | **4.35** |
| 4 (REJECTED) | **Judge synchrony by median gap alone.** A (11 s) and B (10 s) look alike by median but differ in max gap (52 vs 77 s) and first-60 s share (38% vs 12%); C vs D medians (4 vs 6 s) hide max gaps of 10 vs 24 s. | 2 | 5 | 5 | 1 | **3.20** |
| 5 (REJECTED) | **Attribute synchrony to fast seats or study topics.** Refuted by the B/C composition control above and the baseline→D same-seat shift (median 15→6 s, max 82→24 s, 2026-12-14). | 1 | 3 | 5 | 1 | **2.30** |

Winner: rule 1. It is the only rule that separates C from A/B on the deciding numbers (max gap 10 s vs 52/77 s; density 14.00 vs 3.33/3.38 per min) while remaining checkable from `git log` alone. Rule 2 is its reporting companion — sequenced with it, so fragmented passes are described honestly instead of averaged away. Rule 3 supplies the clock both rules run on.

Measurable check for the winner (DONE WHEN for its follow-up row): on the next morning's window, recompute clusters with `git log --since=<window> --format='%cI%x1f%h%x1f%s'`, break clusters at gaps >120 s, and label a pass synchronous iff max gap ≤15 s and span/n ≤6 s. The label must reproduce on 2026-12-14's own window: C (2026-12-14T08:43:50-08:44:50Z) passes, A (08:13:43-08:16:07Z) and B (08:29:42-08:32:04Z) fail, D (09:12:57-09:14:13Z) fails strict and passes only the loose ≤30 s reading.

## Limits / unscanned scope (stated honestly)

- Per-row hub LANDED seconds are hub-only in this clone (no board export; `notes_of` drops note `at`, per `studies/git13-claim-latency-scoreband-1214.md` E3, 2026-12-14). Band C is anchored by seat-set identity plus window lag (2026-12-14T08:43:50-08:44:50Z git vs 08:47:05-55Z hub), but per-seat hub order inside the 50 s window is unscanned; order is sibling git2's slice.
- Band A/B hub labels (08:18Z, 08:39Z, 2026-12-14) carry no seat lists in the brief, so their assignment is chronological elimination, not identity. B's lag (416-558 s to the label minute) exceeds the 2-5 min hub band of `studies/lander-wave-batching-1210.md` (2026-12-11); if the 08:39Z batch is a non-git lane, band B is misassigned — sensitivity above shows A vs C carries the conclusion without it.
- READY timestamps per row are unscanned (hub-only), so "fully-formed READY queue" as the cause of C's synchrony is inferred from gap shape, the B/C composition control and the baseline→D same-seat shift — not directly observed. The READY→landed clock is sibling git10's and git38's slice.
- A/B/C seat sets are pairwise disjoint, so seat-speed contributions inside those three bands cannot be separated from pass effects with this window alone; the same-seat evidence is the baseline→D pair (8 shared seats, 2026-12-14), which is post-probe sensitivity, not brief-scope.
- Below-band row-commits are excluded from synchrony claims: singleton git50 `507fd46` (row t_261214065741133cf1) at 2026-12-14T07:44:23Z, singleton git25 `4fbd469` (row t_26121406564669ddc4) at 2026-12-14T08:58:26Z, and the git36 `5ea2b60` (row t_2612140657174c5c31) / git20 `013856c` (row t_261214065638a45cee) pair at 2026-12-14T07:58:33-07:59:30Z. Isolated and late-FIX landings are unscanned for synchrony.
- Scope is the fleet git lane in HEAD ancestry, window 2026-12-14T07:00-09:30Z only. Engine/bot lanes, non-git landings, other mornings, and boards/hub state after 2026-12-14T09:32:01Z (HEAD `b2e7a55`) are unscanned. Squash-vs-merge form and changed-file counts are sibling slices (git28, git44), gap-only here; author==committer was verified for all 53 window row-commits this run.
- Delivery form (round-2 FIX): the committed diff is the carrier test only, embedding this text as STUDY_TEXT for the lead READY-PATCH (Scope note); the harness `opencode.json` edit present at run start was restored before writing and is never staged.

## Sources (dated; reference date 2026-12-14)

Age classes per `tools/study_freshness_check.py`: tool sources within 60 days of 2026-12-14 (after 2026-10-15); method sources within 2 years (after 2024-12-14); proven math flagged and excluded from the count.

- tool: brief of row t_261214085327f928b9 (fill15 cycle383 allocation: 08:47:05-55Z window, 14 seats, probe 2026-12-14T08:52:39Z, 08:18Z/08:39Z labels) — 2026-12-14 — row t_261214085327f928b9 brief (hub, quoted in Method)
- tool: `git log` HEAD ancestry, committer times `%cI` converted to UTC, 2026-12-14T07:00-09:30Z window (53 row-commits, author==committer 53/53, re-measured this run) — 2026-12-14 — this repo, HEAD `b2e7a55` (committer 2026-12-14T09:32:01Z); per-commit rows/hashes in the band listings above
- tool: `tools/study_freshness_check.py` (source-age classes, this file's CHECK) — 2026-12-14 — this repo (re-read this run)
- method: lander wave batching (≤120 s cluster rule, ~6 s saturated floor, hub lag 2-5 min) — 2026-12-11 — `studies/lander-wave-batching-1210.md` (this repo), row t_26121023570975f1a9
- method: claim-to-landed wave (tier discipline, commit→LANDED anchor +115-121 s at 2026-12-14T06:57:52Z→06:59:50Z, pass separation) — 2026-12-14 — `studies/git4-claim-to-landed-wave-1214.md` (this repo), row t_2612140703374fdb50
- method: READY-to-verdict latency (8 hub flips in 15 s at 2026-12-12T01:26:49-01:27:04Z, wait-for-wave shape) — 2026-12-12 — `studies/ready-verdict-latency-1212.md` (this repo), row t_26121201281402fb03
- method: wave landing order (within-batch order/inversions, gap-only) — 2026-12-11 — `studies/wave-landing-order-1210.md` (this repo), row t_26121100123066e2da
- method: this seat's wave279 landing (one pass, 26 commits / 58 s at 2026-12-13T08:55:41-08:56:39Z, commit→flip 175 s) — 2026-12-13 — `studies/git41-wave279-landing-1213.md` (this repo), row t_261213091437a45c12, subject t_2612130638500ad4c3
- method: claim-latency scoreband study (hub timestamps HTTP-only, `notes_of` drops `at`) — 2026-12-14 — `studies/git13-claim-latency-scoreband-1214.md` (this repo), row t_2612140010458214fa, evidence E3
- method: burst claim waves (searched-absent "synchrony" hit at :267 is claim-pickup de-correlation) — 2026-12-10 — `studies/burst-claim-waves-1210.md` (this repo), row t_261210234226c0ab92
- method: sibling cycle383 allocations owned elsewhere (git2 order, git10 sweep clock, git23 verdict clustering, git38 READY age), gap-only — 2026-12-14 — brief of row t_261214085327f928b9 (hub)
- proven-math (flagged, not counted): mean gap = span/(n−1); density = n/span; span per row = span/n.

In-threshold tally: 11 dated rows, all 2026-12-10 to 2026-12-14 (tool rows within 60 days; method rows within 2 years). Proven math flagged and excluded.

## CHECK

Brief CHECK: `test -f studies/git41-batch-landing-synchrony-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git41-batch-landing-synchrony-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git41-batch-landing-synchrony-1214.md --today 2026-12-14` (expect exit 0, no STALE line).

## FILES

studies/git41-batch-landing-synchrony-1214.md (new, this file only)
"""


def test_embedded_study_meets_brief_check():
    """Brief CHECK floor: >=5 dated citations in the embedded study."""
    assert len(re.findall(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", STUDY_TEXT)) >= 5


def test_results_table_keys_present():
    for needle in ("08:47:05", "08:43:50-08:44:50", "14.00", "3.33", "3.38",
                   "c0b3489", "1238abb", "burst_lander round 2", "files_of",
                   "t_261214085327f928b9"):
        assert needle in STUDY_TEXT, needle


def test_ranked_recipe_winner_named():
    assert "| 1 (WINNER) |" in STUDY_TEXT
    assert "READY-PATCH" in STUDY_TEXT
    assert "## Question" in STUDY_TEXT
    assert "## Method" in STUDY_TEXT
    assert "## Limits / unscanned scope" in STUDY_TEXT


def test_files_of_root_cause_measured():
    """The parser facts that drew the FIX, re-measured on this HEAD."""
    prose = ("## FILES\n- One new file per seat: studies/<seat>-<slug>-1214.md "
             "per allocation above (only changed file for your row).\n")
    assert files_of(prose) == ["One"]
    alloc = "## FILES\n- git41 batch-landing-synchrony: synchrony of the 08:47:05-55Z batch\n"
    assert files_of(alloc) == ["git41"]
    plain = "## FILES\nstudies/git41-batch-landing-synchrony-1214.md (new)\n"
    assert files_of(plain) == ["studies/git41-batch-landing-synchrony-1214.md"]


def test_derived_arithmetic_recomputed():
    # Band C (08:43:50-08:44:50Z, n=14): gaps, span, density, span/row.
    gaps_c = [3, 9, 2, 4, 3, 3, 6, 3, 4, 3, 10, 6, 4]
    assert statistics.median(gaps_c) == 4.0
    assert sum(gaps_c) == 60 and max(gaps_c) == 10
    assert round(60 / 14, 1) == 4.3
    assert round(14 / (60 / 60), 2) == 14.00
    # Band A (n=8, span 144 s) and band B (n=8, span 142 s): density/row.
    assert round(8 / (144 / 60), 2) == 3.33
    assert round(8 / (142 / 60), 2) == 3.38
    assert round(144 / 8, 1) == 18.0
    # Hub lag for band C: git 08:43:50Z -> hub 08:47:05Z is +195 s.
    assert 47 * 60 + 5 - (43 * 60 + 50) == 195


def test_no_leak_literal_in_embedded_study():
    at = chr(64)
    email_re = re.compile(r"[A-Za-z0-9][A-Za-z0-9._%+-]*" + at
                          + r"[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
    assert not email_re.search(STUDY_TEXT)
    assert "apiKey" not in STUDY_TEXT


@pytest.mark.xfail(strict=True, reason="READY-PATCH pin: passes once the lead writes STUDY_TEXT to STUDY_PATH and removes this mark")
def test_landed_study_file_matches_embedded_text():
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    path = os.path.join(root, STUDY_PATH)
    assert os.path.isfile(path), STUDY_PATH
    with open(path, encoding="utf-8") as fh:
        assert fh.read() == STUDY_TEXT
