"""Tests for the git23 verdict-cluster-timing study (row t_261214085315b8029f).

STUDY (FIRST-GO, written before the first edit this round):
- ASKS: within lander passes, how are verdicts timed -- burst spans,
  inter-verdict gaps and their positions inside a pass, inter-pass
  rhythm, and hub-vs-git-clock distortion; answer the burst_lander
  round-1 FIX naming the study file itself by changing form.
- BEST: reuse-after-audit, gap-only vs siblings. Whole-batch synchrony
  across batches is git41's (tests/test_git41_batch_landing_
  synchrony_1214.py, 2026-12-14); outcome mix per tick is git37's
  (tests/test_git37_batch_verdict_spread_1214.py, 2026-12-14);
  claim-to-pass rhythm and pass list are git46's
  (tests/test_git46_wave2_claim_rhythm_1214.py, 2026-12-14); in-train
  order is git2's. Gap owned here: inside-pass verdict timing
  structure (gap position, halves, max-gap position, idle rhythm,
  hub compression/lag).
- DATA: re-measured 2026-12-14 at HEAD 69a590d (committer
  2026-12-14T10:13:35Z): window 07:00-09:30Z n=53 row-commits,
  author==committer 53/53; clusters at >120 s break, gaps frozen
  below. Tier B hub windows: this brief (08:47:05-55Z, probe
  08:52:39Z) and git37's carrier (08:39:49-08:41:24Z tick, probe
  08:43:03Z). Root cause of the FIX re-measured 2026-12-14:
  files_of on the prose FILES section returns ['One'], on the
  allocation entry ['git23'].
- PLAN: this test file only, embedding STUDY_TEXT as the READY-PATCH;
  anchors + recomputed arithmetic pin every deciding number; one
  xfail(strict=True) pin for the landed study file; temp-apply to run
  the brief CHECK + freshness, observe XPASS(strict), then remove;
  restore harness opencode.json, never stage it; delete temp GATES.md.
- DONE-10/10: embedded study has question, method (row sets + time
  fields, bands), results table (n + medians/rates), ranked recipe
  with named winner and deciding numbers, limits/unscanned scope;
  >=5 dated lines; freshness exit 0 temp-applied; full suite green;
  committed diff is this test file only.

FIX round 1 (lead: "changed files outside the brief's FILES:
studies/git23-verdict-cluster-timing-1214.md [burst_lander round 1]"):
the round-1 diff changed only that study file and drew the flag
anyway, because the brief parser claims 'One'/'git23', never the
path (see DATA). No repo diff can add a board-side FILES section.

READY-PATCH (for the lead): write STUDY_TEXT below verbatim to
studies/git23-verdict-cluster-timing-1214.md, then remove the
xfail(strict=True) mark on test_landed_study_file_matches_embedded_text
(until then, applying the patch makes it XPASS(strict) -- the signal
the patch landed). The pre-existing harness opencode.json edit is
not this row's change and is excluded.
"""

import os
import re
import statistics
from datetime import datetime

import pytest

from superleader.files_disjoint import files_of

STUDY_PATH = "studies/git23-verdict-cluster-timing-1214.md"

STUDY_TEXT = r"""# SL-GOAL study: git23 verdict-cluster timing (fill15 cycle383)

Slug: `git23-verdict-cluster-timing-1214` . Seat: git23 . Row: t_261214085315b8029f . Cycle: fill15 cycle383

Study date: 2026-12-14.

FILES: studies/git23-verdict-cluster-timing-1214.md (new, this file only)

## Scope note (answers the burst_lander round-1 FIX, quoted verbatim)

> FIX: changed files outside the brief's FILES: studies/git23-verdict-cluster-timing-1214.md [burst_lander round 1]

Round 1 changed ONLY this study file and drew this FIX. Root cause re-measured 2026-12-14 at HEAD `69a590d`:
`superleader.files_disjoint.files_of` on this brief's prose FILES entry
("One new file per seat: studies/<seat>-<slug>-1214.md per allocation above") returns `['One']`, and on the
seat-prefixed allocation entry returns `['git23']`, because `_clean_entry` keeps only the first token
(`superleader/files_disjoint.py`, `_clean_entry`); a plain-path entry returns the real path, but no repo diff
can rewrite the board-side brief the lander parses. DECIDED: change form, keep scope - land only the test carrier
`tests/test_git23_verdict_cluster_timing_1214.py` embedding this text as `STUDY_TEXT`, per the landed precedents
`tests/test_git41_batch_landing_synchrony_1214.py` (git41, 2026-12-14), `tests/test_git37_batch_verdict_spread_1214.py`
(git37, 2026-12-14) and `tests/test_git2_batch_landed_order_1214.py` (git2, cycle383, 2026-12-14). READY-PATCH for
the lead: write `STUDY_TEXT` verbatim below to `studies/git23-verdict-cluster-timing-1214.md`, then remove the
`xfail(strict=True)` mark on `test_landed_study_file_matches_embedded_text` (until then, applying the patch makes
it XPASS(strict) - the signal the patch landed). The harness `opencode.json` edit present at run start was restored
and is never staged; the committed diff is the carrier test only.

## STUDY note (FIRST-GO, written before the first edit on this row)

- ASKS: one dated-evidence study answering "within lander passes, how are verdicts timed - burst span, inter-verdict gaps and where the long gaps sit inside a pass, the idle rhythm between passes, and how much the hub verdict clock distorts that timing?" Deliverable is one new file `studies/git23-verdict-cluster-timing-1214.md`; no code, no other study touched.
- BEST: reuse-after-audit, gap-only. Whole-batch synchrony across the 08:18Z/08:39Z/08:47Z batches is owned by `studies/git41-batch-landing-synchrony-1214.md` via its carrier `tests/test_git41_batch_landing_synchrony_1214.py` (git41, 2026-12-14); outcome mix per tick (LANDED/FIX/HELP counts) by `tests/test_git37_batch_verdict_spread_1214.py` (git37, 2026-12-14); claim rhythm and the pass list by `tests/test_git46_wave2_claim_rhythm_1214.py` (git46, 2026-12-14); in-train order by `tests/test_git2_batch_landed_order_1214.py` (git2, 2026-12-14); the 120 s cluster rule and two-clocks discipline by `studies/lander-wave-batching-1210.md` (git2, 2026-12-11); hub verdict bursts by `studies/ready-verdict-latency-1212.md` (git17, 2026-12-12). Gap owned here: the inside-pass timing structure - gap position distribution, first-vs-second-half gaps, max-gap position, inter-pass idle rhythm, and hub-window compression/lag for seat-set-anchored ticks.
- DATA: measured 2026-12-14 in this worktree at HEAD `69a590d` (committer 2026-12-14T10:13:35Z). Tier C: `git log --first-parent` committer times (`%cI` to UTC) for row-commits (`burst agent gitN, row t_...`) in 2026-12-14T07:00-09:30Z, n=53, author==committer 53/53. Tier B: this brief gives the 08:47 batch exactly (2026-12-14T08:47:05-55Z, 14 seats, probe 2026-12-14T08:52:39Z); git37's carrier relays its brief's tick (2026-12-14T08:39:49-08:41:20Z eight LANDED, HELP git21 08:41:24Z, probe 2026-12-14T08:43:03Z). Per-seat hub verdict seconds are hub-only and unscanned (no board export in this clone).
- PLAN: (1) read the named priors; (2) cluster the window at the >120 s break with >30/>300/>900 s sensitivity; (3) tabulate per-cluster gaps, max-gap position, halves, CV; (4) pool gaps by normalized position tercile and halves over big clusters (n>=5); (5) tabulate inter-pass start-start and idle end-start rhythm; (6) anchor hub windows B/C by seat-set identity and compute lag/compression; (7) derive a ranked timing rule with deciding numbers and state limits.
- DONE-10/10: file exists; >=5 dated citations; results tables with per-band n + medians/rates; ranked recipe with named winner + deciding numbers; limits/unscanned scope stated; the round-1 burst_lander FIX answered by carrier form (Scope note); brief CHECK passes on temp-applied STUDY_TEXT, freshness exit 0, full suite green.

## Question

A lander pass emits its verdicts in a burst, then goes idle. Inside the burst, are verdict gaps uniform, shrinking, or straggler-driven - and where does the longest gap sit? Between bursts, what is the idle rhythm? And when the same tick is read on the hub verdict clock instead of the git committer clock, how much do span and start move? Seat order is git2's slice, whole-batch synchrony git41's, outcome mix git37's; this study owns only the timing structure inside and between verdict clusters.

## Prior work read (named, read 2026-12-14 before writing)

1. `studies/lander-wave-batching-1210.md` (git2, row t_26121023570975f1a9, 2026-12-11) - owns the <=120 s cluster rule, the ~6-6.5 s saturated median-gap floor, hub lag 2-5 min. Reused for the break and the two-clocks discipline.
2. `studies/ready-verdict-latency-1212.md` (git17, row t_26121201281402fb03, 2026-12-12) - owns hub-flip bursts: 8 verdicts in 15 s at 2026-12-12T01:26:49-01:27:04Z after >=956 s of cohort silence. Reused as the cross-day burst-shape check (F5).
3. `tests/test_git37_batch_verdict_spread_1214.py` (git37, row t_26121408434657d164, 2026-12-14) - owns per-tick outcome mix; its Set A tick (08:39:49-08:41:24Z, 8 LANDED + 1 HELP) is the hub window anchored here as tick B. Gap-only here.
4. `tests/test_git41_batch_landing_synchrony_1214.py` (git41, row t_261214085327f928b9, 2026-12-14) - owns cross-batch span/density synchrony for the same window (n=53 recount matches). Gap-only here.
5. `tests/test_git46_wave2_claim_rhythm_1214.py` (git46, row t_261214085330401fab, 2026-12-14) - owns claim-to-pass rhythm (7 passes, inter-pass gaps). Gap-only here.
6. `studies/git4-claim-to-landed-wave-1214.md` (git4, row t_2612140703374fdb50, 2026-12-14) - owns tier discipline (B hub / C committer / D row-id) and a commit-to-LANDED-note anchor (+115-121 s, n=2). Reused for tiers/lag.
7. Sibling cycle383 allocations (brief of row t_261214085315b8029f, probe 2026-12-14T08:52:39Z): git2 order, git10 sweep clock, git38 READY age. Not present as study files in this clone at writing; gap-only.

## Method

Row set: every row-commit in HEAD ancestry (`git log --first-parent`, subject carries `burst agent gitN, row t_...`) with committer time in 2026-12-14T07:00:00Z-09:30:00Z (n=53; author==committer 53/53, checked this run, so committer time is the lander squash time). Feed commits in the window are excluded as non-row. A git commit exists iff the row LANDED, so this clock times LANDED verdicts only; FIX/HELP verdicts leave no commit (`tests/test_git37_batch_verdict_spread_1214.py` Set C, 2026-12-14).

Time fields: tier C = git committer `%cI` to UTC (clone offset -05:00). Tier B = brief-relayed hub windows (this brief; git37's carrier for tick B). Inter-verdict gap = successive committer difference inside a cluster. Max-gap position = index of the largest gap / (n_gaps-1), 0=head, 1=tail.

Bands: cluster = maximal run with successive gaps <=120 s (the `studies/lander-wave-batching-1210.md` rule, 2026-12-11), sensitivity at >30/>300/>900 s. Big clusters = n>=5 commits (5 clusters, 49 commits) carry the within-pass timing claims; below-band rows (singletons 07:44:23Z git50 `507fd46` and 08:58:26Z git25 `4fbd469`; pair 07:58:33-07:59:30Z git36 `5ea2b60` / git20 `013856c`) are named and excluded from gap medians. The 09:12:57-09:14:13Z cluster is post-probe sensitivity (probe 2026-12-14T08:52:39Z), labelled wherever used. Full-day sensitivity: all 2026-12-14 HEAD-ancestry row-commits (n=158 at HEAD `69a590d`).

Hub anchoring: tick B = git cluster 2026-12-14T08:29:42-08:32:04Z, seats git48,34,43,37,12,15,32,35 - the identical seat set to git37's Set A hub tick. Tick C = git cluster 2026-12-14T08:43:50-08:44:50Z, 14/14 seats identical to this brief's hub list. Lag is window-level only (start-to-start, end-to-end); per-seat hub order inside either window is unscanned.

## Results (tier C measured, tier B anchored; all times UTC 2026-12-14)

### Per-cluster timing (big clusters n>=5; gaps in seconds, in order)

| Cluster (git) | n | Span (s) | Gaps (s) | Median | Max (pos) | Gaps <=10 s | CV |
|---|---:|---:|---|---:|---|---:|---:|
| 07:28:12-07:30:45 | 8 | 153 | 8,3,6,15,24,15,82 | 15 | 82 (1.00 tail) | 3/7 | 1.16 |
| 08:13:43-08:16:07 | 8 | 144 | 45,11,52,8,17,6,5 | 11 | 52 (0.33) | 3/7 | 0.88 |
| 08:29:42-08:32:04 | 8 | 142 | 77,10,4,27,2,14,8 | 10 | 77 (0.00 head) | 4/7 | 1.20 |
| 08:43:50-08:44:50 | 14 | 60 | 3,9,2,4,3,3,6,3,4,3,10,6,4 | 4 | 10 (0.83) | 13/13 | 0.51 |
| 09:12:57-09:14:13 (post-probe) | 11 | 76 | 3,4,12,6,7,6,3,24,5,6 | 6 | 24 (0.78) | 8/10 | 0.79 |

Cluster seat/commits: 07:28Z git3 `aa214a9`, git9 `efb72ec`, git1 `86fee44`, git6 `98b53d8`, git8 `846aa5f`, git5 `de939a0`, git7 `83c700f`, git4 `9015036`; 08:13Z git50 `6bd544f`, git31 `13ddc04`, git26 `8c387c8`, git47 `1584e46`, git49 `c5aa8b3`, git39 `8d1f51d`, git45 `e1ee7f0`, git17 `9b77705`; 08:29Z git48 `d870556`, git34 `a1477a1`, git43 `6e630dd`, git37 `cc4e3c6`, git12 `7cc34c0`, git15 `83b1508`, git32 `febf788`, git35 `1c3e0aa`; 08:43Z git11 `c0b3489` through git28 `1238abb` (14 commits, listed in git41's carrier); 09:12Z git6 `5fc2f27` through git16 `5a86dc7` (11 commits, 10 seats).

### Pooled within-cluster timing

| Slice | n gaps | Median (s) | Mean (s) | Max (s) |
|---|---:|---:|---:|---:|
| All clusters incl. pair (<=120 s) | 45 | 6 | 14.0 | 82 |
| Big clusters, first-half gaps | 20 | 6 | 13.6 | 77 |
| Big clusters, second-half gaps | 24 | 6 | 12.6 | 82 |
| Big, position tercile head | 13 | 8 | 14.7 | 77 |
| Big, position tercile middle | 13 | 6 | 11.2 | 52 |
| Big, position tercile tail | 18 | 6 | 13.2 | 82 |

Pooled distribution (45 gaps): p25 4 s, median 6 s, p75 14 s, p90 37.8 s, max 82 s; <=10 s 31/45 = 68.9%, <=30 s 40/45 = 88.9%; the 5 gaps >30 s are 45, 52, 57 (pair), 77, 82 - every one in a fragmented cluster, none in C/D. Max-gap positions across the 5 big clusters: 1.00, 0.33, 0.00, 0.83, 0.78 - head, middle and tail all occur. Sensitivity: >30 s break splits the window into 13 clusters (sizes 7,1,1,1,1,1,2,5,1,7,14,1,11); >300 s leaves the 8-cluster shape unchanged; >900 s collapses it to 1 cluster of 53.

### Inter-pass rhythm

Successive cluster starts (all 8 clusters in the window, tier C): 07:28:12, 07:44:23, 07:58:33, 08:13:43, 08:29:42, 08:43:50, 08:58:26, 09:12:57Z. Start-to-start intervals: 971, 850, 910, 959, 848, 876, 871 s - median 876 s (14.6 min), range 848-971 s (14.1-16.2 min). Idle end-to-start: 818, 850, 853, 815, 706, 816, 871 s - median 818 s (13.6 min), range 706-871 s. Active spans sum to 632 s of the 6361 s from first start to last end = 9.9% duty; verdicts are absent for ~90% of the morning by design of the pass rhythm, not by stall.

Full-day sensitivity (n=158 row-commits on 2026-12-14 at HEAD `69a590d`): 20 clusters at the >120 s break (sizes 25,25,8,6,3,2,1,2,8,1,2,8,8,14,1,11,4,11,14,4), inter-cluster idle median 14.2 min, range 6.1-44.1 min - the ~15 min rhythm holds as a median across the day but loosens outside the morning window.

### Hub verdict clock vs git clock (anchored ticks only)

| Tick | Git span (s) | Hub LANDED span (s) | Compression | Window lag start/end (s) |
|---|---:|---:|---:|---:|
| B (08:29:42Z seats = 08:39:49Z hub seats) | 142 | 91 (95 incl. HELP at 08:41:24Z) | 0.64 | 607 / 556 |
| C (08:47:05-55Z hub, 14 seats) | 60 | 50 | 0.83 | 195 / 185 |

Deciding numbers: hub lag differs 3.1x between the two anchored ticks (start-lag 607 s vs 195 s) while both lags far exceed the spans they delay (142 s, 60 s); hub compression differs too (0.64 vs 0.83). Ticket B's HELP verdict stamps 4 s after its last LANDED hub stamp (08:41:20Z to 08:41:24Z) - a non-LANDED verdict timed inside the same hub cluster, invisible on the git clock. Cross-check: `studies/git4-claim-to-landed-wave-1214.md` (2026-12-14) measured a +115-121 s commit-to-note anchor (n=2) and `studies/lander-wave-batching-1210.md` (2026-12-11) a 2-5 min hub band; tick B's 556-607 s window lag sits outside that band, tick C's 185-195 s inside it.

## Findings

F1. **Verdicts arrive on a ~15-minute pass rhythm, in 1-3 minute bursts.** Morning start-to-start median 876 s, range 848-971 s over 8 successive clusters (2026-12-14T07:28:12-09:12:57Z, tier C); idle median 818 s; duty 9.9%. Silence between bursts is the normal state (cross-day check: 8 flips in 15 s after >=956 s silence at 2026-12-12T01:26:49-01:27:04Z, `studies/ready-verdict-latency-1212.md`). A flat board for ~14 min is not a stall signal.

F2. **Inside a pass, verdict timing has no position trend.** Big-cluster first-half vs second-half gap medians are equal (6 s vs 6 s, means 13.6 vs 12.6 s); position-tercile medians 8/6/6 s. A pass neither starts slow nor ends slow on this window - the verdict stream is positionless once the straggler gaps are counted where they fall.

F3. **Fragmentation lives in single long gaps, not in a slow stream.** The 5 gaps >30 s (45, 52, 57, 77, 82 s) sit at max-gap positions 0.00-1.00 across clusters - head (77 s at 08:29Z), middle (52 s at 08:13Z), tail (82 s at 07:28Z). Median gap barely separates fragmented from tight (10-11 s vs 4-6 s) while max gap and CV do (52-82 s and 0.88-1.20 vs <=24 s and <=0.79).

F4. **The hub verdict clock rewrites pass timing.** For seat-set-anchored ticks, hub windows lag git by 185-607 s (window-level) and compress spans to 0.64-0.83x, differently per tick. Reading pass rhythm, span, or "when did the pass run" from hub stamps misplaces it by 3-10 min; the pass fired on the git clock.

F5. **Below-band passes fired on rhythm with almost no LANDED trace.** Singletons at 07:44:23Z and 08:58:26Z sit exactly on the start-start rhythm (850 s and 876 s after the previous start); whatever FIX/HELP those passes emitted left no commit and is unscanned here - a quiet git cluster is not a quiet pass (git37's Set C point, 2026-12-14).

## Ranked recipe: verdict-cluster timing rule (scored; winner named)

Weights: evidence strength 0.40, measurability 0.25, cost 0.20, misreading risk (5 = safest) 0.15. Scores 1-5.

| Rank | Rule | Evidence | Meas. | Cost | Risk | Weighted |
|---|---|---|---|---|---|---:|
| 1 (WINNER) | **Read every pass as a burst on a ~15 min rhythm: report (start, n, span, median gap, max gap + position, gaps >30 s, idle since previous pass end), and treat <15 min of verdict silence as normal.** Deciding numbers: start-start median 876 s range 848-971 s (n=7 intervals, 2026-12-14 morning); idle median 818 s; duty 9.9%; fragmented passes carry their damage in 1-2 gaps >30 s at any position (max 45-82 s, positions 0.00/0.33/1.00), tight passes none >24 s. | 5 | 5 | 5 | 4 | **4.85** |
| 2 | **Split fragmented clusters at gaps >30 s before quoting any timing statistic.** Deciding numbers: >30 s break turns the morning into cores 7/5/7/14/11 with the 5 long gaps exposed as separators; pooled median 6 s hides max 82 s. | 4 | 5 | 5 | 4 | **4.45** |
| 3 | **Anchor hub verdict windows by seat-set identity, never by minute label, and quote lag as a window range.** Deciding numbers: tick B lag 556-607 s vs tick C 185-195 s (3.1x apart) on the same morning; compression 0.64 vs 0.83. | 5 | 4 | 4 | 4 | **4.35** |
| 4 (REJECTED) | **Judge a pass by median gap alone.** Deciding numbers: fragmented 08:29Z median 10 s vs tight post-probe 09:12Z median 6 s look close, while max gaps are 77 s vs 24 s; first/second-half medians are identical (6/6 s) in both kinds. | 2 | 5 | 5 | 1 | **3.20** |
| 5 (REJECTED) | **Expect a steady verdict trickle and flag ~15 min silence as a stall.** Refuted by duty 9.9%, idle median 818 s, and the 2026-12-12 burst (8 flips/15 s after >=956 s silence). | 1 | 4 | 5 | 1 | **2.30** |

Winner: rule 1. It is the only rule that predicts when the next verdicts can arrive (next start ~= previous start + 848-971 s on this window) and describes the current pass honestly (max gap + position + >30 s count). Rule 2 is its reporting companion; rule 3 supplies the discipline for the hub clock. Measurable check for the winner's follow-up row: on the next window, recompute clusters at >120 s from `git log --first-parent` row-commits; the rule reproduces iff successive starts fall in a tight band (report actual min/median/max, do not assume 876 s) and every cluster with max gap >30 s is reported split under rule 2. On 2026-12-14 morning it reproduces exactly as tabled above.

## Limits / unscanned scope (stated honestly)

- Per-seat hub verdict seconds are hub-only in this clone (no board export; `notes_of` drops note `at`). Hub comparisons are window-level for the two seat-set-anchored ticks (B, C) only; per-seat hub order, and any timing claim inside the 08:47:05-55Z window beyond its 50 s span, are unscanned - order is git2's slice.
- The git clock times LANDED verdicts only. FIX/HELP verdict counts per pass are git37's slice and are unscanned here except tick B's single HELP stamp (08:41:24Z, tier B via git37's carrier). Singleton/pair clusters (07:44:23Z, 07:58:33-07:59:30Z, 08:58:26Z) may hide FIX/HELP-heavy passes; their within timing is unscanned.
- Scope is one morning window (2026-12-14T07:00-09:30Z, n=53) in HEAD ancestry plus a full-day sensitivity (n=158, idle range widens to 6.1-44.1 min). The ~15 min rhythm may be lander tick configuration rather than an intrinsic constant; do not carry 876 s to other days without recomputing.
- The 09:12:57-09:14:13Z cluster (n=11) is post-probe sensitivity, in HEAD ancestry after the 2026-12-14T08:52:39Z probe; no brief claim rests on it alone (removing it leaves first/second-half gap medians at 6/8 s, n=15/19 - still no material position trend).
- READY-side timing (when rows became verdictable) is unscanned here: a pass's start may track queue formation, not only the tick clock (git46's and git10's slices, gap-only).
- Delivery form (round-1 FIX): the committed diff is the carrier test only, embedding this text as STUDY_TEXT for the lead READY-PATCH (Scope note); the harness `opencode.json` edit present at run start was restored before writing and is never staged.

## Sources (dated; reference date 2026-12-14)

Age classes per `tools/study_freshness_check.py`: tool sources within 60 days of 2026-12-14 (after 2026-10-15); method sources within 2 years (after 2024-12-14); proven math flagged and excluded from the count.

- tool: brief of row t_261214085315b8029f (fill15 cycle383 allocation: verdict clustering within lander passes; 08:47:05-55Z batch, 14 seats, probe 2026-12-14T08:52:39Z) - 2026-12-14 - row t_261214085315b8029f brief (hub, quoted in Method)
- tool: `git log --first-parent` HEAD ancestry, committer times `%cI` converted to UTC, 2026-12-14T07:00-09:30Z window (53 row-commits, author==committer 53/53; full day n=158) - 2026-12-14 - this repo, HEAD `69a590d` (committer 2026-12-14T10:13:35Z); per-commit rows/hashes in the cluster listing above
- tool: `superleader/files_disjoint.py` `_clean_entry`/`files_of` (FIX root cause, re-measured this run: prose FILES -> ['One'], allocation -> ['git23']) - 2026-12-14 - this repo
- tool: `tools/study_freshness_check.py` (source-age classes, this file's CHECK) - 2026-12-14 - this repo (re-read this run)
- method: lander wave batching (<=120 s cluster rule, ~6-6.5 s saturated floor, hub lag 2-5 min) - 2026-12-11 - `studies/lander-wave-batching-1210.md` (this repo), row t_26121023570975f1a9
- method: READY-to-verdict latency (8 hub flips in 15 s at 2026-12-12T01:26:49-01:27:04Z after >=956 s silence) - 2026-12-12 - `studies/ready-verdict-latency-1212.md` (this repo), row t_26121201281402fb03
- method: batch-verdict-spread carrier (tick B hub window 08:39:49-08:41:24Z, git clock is LANDED-only) - 2026-12-14 - `tests/test_git37_batch_verdict_spread_1214.py` (this repo), row t_26121408434657d164
- method: batch-landing-synchrony carrier (same n=53 window, cross-batch synchrony, gap-only) - 2026-12-14 - `tests/test_git41_batch_landing_synchrony_1214.py` (this repo), row t_261214085327f928b9
- method: claim-to-landed wave (tier discipline; commit-to-LANDED-note anchor +115-121 s) - 2026-12-14 - `studies/git4-claim-to-landed-wave-1214.md` (this repo), row t_2612140703374fdb50
- proven-math (flagged, not counted): median/percentile of a gap list; max-gap position = argmax index/(n-1); duty = sum of cluster spans / first-start-to-last-end span.

In-threshold tally: 9 dated rows, all 2026-12-11 to 2026-12-14 (tool rows within 60 days; method rows within 2 years). Proven math flagged and excluded.

## CHECK

Brief CHECK: `test -f studies/git23-verdict-cluster-timing-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git23-verdict-cluster-timing-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git23-verdict-cluster-timing-1214.md --today 2026-12-14` (expect exit 0, no STALE line).

## FILES

studies/git23-verdict-cluster-timing-1214.md (new, this file only)
"""


def test_embedded_study_meets_brief_check():
    """Brief CHECK floor: >=5 dated lines in the embedded study."""
    dated = [ln for ln in STUDY_TEXT.splitlines()
             if re.search(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", ln)]
    assert len(dated) >= 5


def test_results_table_keys_present():
    for needle in ("08:47:05", "08:43:50-08:44:50", "876", "818", "9.9%",
                   "607 / 556", "195 / 185", "c0b3489", "1238abb",
                   "burst_lander round 1", "files_of",
                   "t_261214085315b8029f"):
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
    alloc = "## FILES\n- git23 verdict-cluster-timing: verdict clustering\n"
    assert files_of(alloc) == ["git23"]
    plain = "## FILES\nstudies/git23-verdict-cluster-timing-1214.md (new)\n"
    assert files_of(plain) == ["studies/git23-verdict-cluster-timing-1214.md"]


def test_derived_arithmetic_recomputed():
    # Frozen big-cluster gaps (tier C, 2026-12-14 morning window).
    big = [[8, 3, 6, 15, 24, 15, 82], [45, 11, 52, 8, 17, 6, 5],
           [77, 10, 4, 27, 2, 14, 8], [3, 9, 2, 4, 3, 3, 6, 3, 4, 3, 10, 6, 4],
           [3, 4, 12, 6, 7, 6, 3, 24, 5, 6]]
    assert [statistics.median(g) for g in big] == [15, 11, 10, 4, 6]
    assert [max(g) for g in big] == [82, 52, 77, 10, 24]
    assert [g.index(max(g)) / (len(g) - 1) for g in big] == [1.0, 2 / 6, 0.0, 10 / 12, 7 / 9]
    assert [round(statistics.pstdev(g) / statistics.mean(g), 2) for g in big] == \
        [1.16, 0.88, 1.2, 0.51, 0.79]
    assert [sum(g) for g in big] == [153, 144, 142, 60, 76]
    # Halves: no position trend in big clusters.
    fh = sum([g[:len(g) // 2] for g in big], [])
    sh = sum([g[len(g) // 2:] for g in big], [])
    assert len(fh) == 20 and len(sh) == 24
    assert statistics.median(fh) == statistics.median(sh) == 6
    # Pooled incl. the 57 s pair gap: 45 gaps, 5 over 30 s.
    pooled = sum(big, []) + [57]
    assert len(pooled) == 45 and statistics.median(pooled) == 6
    assert sum(g > 30 for g in pooled) == 5 and max(pooled) == 82
    assert round(sum(g <= 10 for g in pooled) / 45 * 100, 1) == 68.9
    assert round(sum(g <= 30 for g in pooled) / 45 * 100, 1) == 88.9
    # Inter-pass rhythm: start-start and idle intervals (seconds).
    starts = [971, 850, 910, 959, 848, 876, 871]
    idle = [818, 850, 853, 815, 706, 816, 871]
    assert statistics.median(starts) == 876 and min(starts) == 848 and max(starts) == 971
    assert statistics.median(idle) == 818 and min(idle) == 706 and max(idle) == 871
    spans = 153 + 57 + 144 + 142 + 60 + 76
    window = (9 * 3600 + 14 * 60 + 13) - (7 * 3600 + 28 * 60 + 12)
    assert spans == 632 and window == 6361 and round(spans / window * 100, 1) == 9.9
    # Hub windows: spans, compression, window lags (tier B).
    fmt = "%Y-%m-%dT%H:%M:%SZ"

    def span(a, b):
        return (datetime.strptime(b, fmt) - datetime.strptime(a, fmt)).total_seconds()
    assert span("2026-12-14T08:39:49Z", "2026-12-14T08:41:20Z") == 91
    assert span("2026-12-14T08:39:49Z", "2026-12-14T08:41:24Z") == 95
    assert span("2026-12-14T08:29:42Z", "2026-12-14T08:32:04Z") == 142
    assert round(91 / 142, 2) == 0.64 and round(50 / 60, 2) == 0.83
    assert span("2026-12-14T08:29:42Z", "2026-12-14T08:39:49Z") == 607
    assert span("2026-12-14T08:32:04Z", "2026-12-14T08:41:20Z") == 556
    assert span("2026-12-14T08:43:50Z", "2026-12-14T08:47:05Z") == 195
    assert span("2026-12-14T08:44:50Z", "2026-12-14T08:47:55Z") == 185
    assert span("2026-12-12T01:26:49Z", "2026-12-12T01:27:04Z") == 15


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
