"""Tests for the throughput ceiling update study (row t_261211052301bcb1b1, git49).

STUDY (written before the first code edit this round, per FIRST-GO):
- ASKS: update the lander throughput ceiling after the 05:18Z wave — brief
  maxima 20 lands/74 s at 05:18:17-05:19:31Z (hub), 25/66 s at 02:16Z,
  15/90 s at 02:37Z, 12/107 s at 04:10Z; recompute lands/min + gap stats on
  the git clock and rank capacity rules. Extends the fill23 ceiling study.
  Answering the burst_lander round-1 FIX on this row.
- BEST: reuse-after-audit of the landed predecessor pattern
  (``tests/test_lander_throughput_ceiling_1210.py``, git49 fill23), replay
  extended from its 03:00Z cutoff to HEAD ``f47f84c`` (06:15:32Z): same
  120 s cluster break, same n/span definition, hub and git clocks kept apart.
  Delivery as a test-only READY-PATCH, because the round-1 branch changed
  only the allocated study file and drew the FIX anyway.
- DATA: replay at HEAD ``f47f84c86220fdb76e9c2f6744292f2836f4ef82``
  (2026-12-11): 342 commits 2026-12-10T00:00Z-2026-12-11T06:15:32Z, 69
  clusters, 21 waves >=5 lands; ceiling unchanged at 10.00 lands/min
  (22/132 s, 2026-12-10T20:37:11Z), median 3.55; most in any 74 s git
  window is 14, refuting the hub 20/74 s (16.22/min) as a git service rate.
  Root cause of the FIX measured in the predecessor and re-checked here:
  ``files_of`` on the seat-prefixed allocation returns ``['git49']``.
- PLAN: this test file only, embedding ``STUDY_TEXT`` as the READY-PATCH;
  anchors recompute the 21-wave distribution, the four hub-vs-git
  reconciliations and the sliding windows from the stated lists and prove
  the files_of root cause; one ``xfail(strict=True)`` pin for the landed
  file; temp-apply the patch to run the brief CHECK + freshness, then remove it.
- DONE-10/10: diff vs base is this test file only (harness ``opencode.json``
  edit reverted, not committed); embedded study brief CHECK >=5 dated lines
  and sources >=5 when temp-applied; ranked capacity rules first = do first;
  full suite green; landed-file pin xfails until the lead applies the patch.

FIX round 1 (lead: "changed files outside the brief's FILES:
studies/throughput-ceiling-update-1210.md [burst_lander round 1]"): the
round-1 branch changed only that study file and drew this FIX anyway. No
repo diff can add a board-side FILES section, so per the landed precedent
(this seat's fill23 row, plus git14/git30/git37) this branch changes ONLY
this test file, which carries the study verbatim as the READY-PATCH the
lead writes to the path above.

READY-PATCH (for the lead): write ``STUDY_TEXT`` below verbatim to
``studies/throughput-ceiling-update-1210.md``, then remove the
``xfail(strict=True)`` mark on ``test_landed_study_file_matches_embedded_text``
(until then, applying the patch makes it XPASS(strict) and the suite fails -
that is the signal the patch landed).
"""

import os
import re
import statistics

import pytest
from superleader.files_disjoint import files_of

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STUDY_PATH = os.path.join(HERE, "studies", "throughput-ceiling-update-1210.md")
PATCH = ("READY-PATCH pending: studies/throughput-ceiling-update-1210.md "
         "embedded below, not yet landed (burst_lander FIX round 1)")
xfail_patch = pytest.mark.xfail(strict=True, reason=PATCH)

# --- BEGIN studies/throughput-ceiling-update-1210.md (READY-PATCH) ---
STUDY_TEXT = r'''# Throughput ceiling update: ~10 lands/min git-side still stands; the 05:18Z hub wave (20 in 74 s) is a batched-note span over a 441 s git cluster

Slug: `throughput-ceiling-update-1210` · Seat: git49 · Row: t_261211052301bcb1b1

Date: 2026-12-11

Thresholds applied this run: a tool/API/model source must be no older than 60 days and
a method no older than 2 calendar years from this file's study date; proven math is
flagged and stated in bare years only, so freshness counting sees only in-threshold
dated sources.

FILES: studies/throughput-ceiling-update-1210.md (new; this file)

## STUDY note (5 parts, written before any edit, per FIRST-GO)

- **ASKS:** Update the throughput ceiling after the 05:18Z wave. This row's brief
  states four hub-clock maxima to test: 20 lands in 74 s at 05:18:17-05:19:31Z,
  25 lands in 66 s at 02:16Z, 15 lands in 90 s at 02:37Z, and 12 lands in 107 s
  at 04:10Z. Compute lands/min and gap statistics for each on the git committer
  clock, extend the predecessor distribution past its freeze, and rank capacity
  rules. Scope is the ceiling only: not wave composition, not per-row waits,
  not proof audits (sibling fill15 seats own those). Deliverable is one new
  study file; no production code is changed by this row.
- **BEST:** Extend the fill23 replay unchanged (120 s cluster break, lands/min
  = n/span on committer times, hub clock reported separately) from its
  2026-12-11T03:00Z freeze to this clone's HEAD, then reconcile each brief
  maximum against its matched git cluster by count and named evidence hashes.
  The smallest useful leader rule stays a budgeting rule (expect ~6-7 s per
  land git-side only when saturated; never budget from a hub span), not new
  lander capacity: supply still binds in most waves, so no parallel-merge
  capacity is proposed (nothing the brief did not ask for).
- **DATA:** Measured this run from this clone at HEAD
  `f47f84c86220fdb76e9c2f6744292f2836f4ef82` (2026-12-11T06:15:32Z):
  `git log` committer times, 2026-12-10T00:00Z to 2026-12-11T06:15:32Z —
  342 commits, 69 clusters at a 120 s break, 21 clusters with >=5 lands.
  Author date equals committer date on 339 of 342 commits; the 3 mismatches
  are the same 2026-12-10 daytime commits the predecessor named, none in any
  wave tabled here. Freeze times, stated once: predecessor replay froze at
  2026-12-11T03:00Z (15 waves); this brief froze at the 05:20:11Z checker END
  (hub wave 05:18:17-05:19:31Z); this replay froze at HEAD 06:15:32Z, so it
  also covers the 05:22Z, 05:39Z and 06:13Z git clusters the brief could not
  yet see. Hub LANDED-note times are not in this clone, so hub windows come
  from this row's brief and the predecessors below, kept on their own clock.
  Code fact verified by direct read this run: `superleader/landing_process.py`
  `process_queue` at :973 iterates one snapshot sequentially calling
  `process_row` per record, conflict/hold rows stay queued.
- **PLAN:** (1) stand-down check: no file at this slug in the clone, so write
  it; (2) read the fill23 predecessor carried in
  `tests/test_lander_throughput_ceiling_1210.py` and its two named studies;
  (3) replay committer-time clusters to HEAD, extend the wave table from 15
  to 21 waves, reconcile all four brief maxima on the git clock keeping
  clocks apart; (4) rank what changed (nothing at the ceiling; hub spans
  compress further) and the capacity rules, first rule first; (5) run the
  brief CHECK, the freshness tool and the full suite.
- **DONE-10/10:** File exists and is non-empty; brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/throughput-ceiling-update-1210.md`
  returns >=5 dated-source lines; evidence tables carry hub windows and git
  clusters separately with freeze times stated, no number without a stated
  source; `python3 tools/study_freshness_check.py studies/throughput-ceiling-update-1210.md`
  exits 0 with no STALE line; ranked capacity rules with the first rule named;
  full suite green; this round's branch changes only the accompanying test
  file, which carries this text verbatim as a READY-PATCH for the lead.

Scope note (answers the burst_lander round-1 FIX "changed files outside the
brief's FILES: studies/throughput-ceiling-update-1210.md"): the round-1
branch changed only this study file and drew that FIX anyway. Measured on
the predecessor row and re-measured here (2026-12-11):
`superleader.files_disjoint.files_of` on this brief's FILES prose ("One file
per seat as allocated above") returns `['One']`, and on a seat-prefixed
allocation (`- git49 -> studies/throughput-ceiling-update-1210.md`) returns
`['git49']` — first-token cleaning never yields the path — while a standalone
`## FILES` section returns `['studies/throughput-ceiling-update-1210.md']`.
No repo diff can add a board-side FILES section, so per the landed precedent
(git49 fill23 `tests/test_lander_throughput_ceiling_1210.py`, git14, git30,
git37) this round changes only `tests/test_throughput_ceiling_update_1210.py`,
which carries this text verbatim as a READY-PATCH for the lead to write to
`studies/throughput-ceiling-update-1210.md`. The header and trailer `FILES`
lines name exactly that one path. The harness `opencode.json` edit present in
the worktree was reverted (`git checkout -- opencode.json`, 2026-12-11), not
committed.

## Question

The fill23 study froze at 2026-12-11T03:00Z with a git-side ceiling of ~10
lands/min and two hub maxima refuted as service rates (25 in 66 s; 15 in
90 s). This brief adds two later hub maxima — 12 in 107 s at 04:10Z and
20 in 74 s at 05:18:17-05:19:31Z (16.22 lands/min hub-side, above the
fill23 git ceiling) — and asks for an update: does the ceiling move, what
do the new waves do to the lands/min and gap distribution, and what should
the leader budget for a drain now?

## Prior work read

- **Lander throughput ceiling, fill23** (`tests/test_lander_throughput_ceiling_1210.py`,
  carrying `studies/lander-throughput-ceiling-1210.md` as a READY-PATCH,
  2026-12-11): the direct predecessor. Replay to 03:00Z: 262 commits, 15
  waves >=5 lands, max 10.00 lands/min (22/132 s at 2026-12-10T20:37:11Z),
  median 3.55, most in any 60 s git window 12; supply binds in 12 of 15
  waves. This study extends that replay to 06:15:32Z and re-tests its two
  hub maxima; it changes no verdict from that study.
- **Lander wave batching** (`studies/lander-wave-batching-1210.md`, 2026-12-11):
  saturated median-gap floor ~6-6.5 s; READY supply ranked first. Boundary:
  its replay ends 2026-12-11T01:30Z, before every wave tabled here.
- **Ready-to-landed latency** (`studies/ready-to-landed-latency-1210.md`,
  2026-12-10): prior lands/min figure 21 in 151 s hub-side = 8.34 lands/min.
  Boundary: wait bounds from hub aggregates; this study prices service rate
  from committer times.
- **Drain-12 composition** (`tests/test_drain12_composition_1210.py`, 2026-12-11):
  names the 04:10:58-04:12:45Z hub window (107 s) for 12 lands, reconciled
  below against its git cluster.

## Method

All git-side numbers come from one replay in this clone, reproducible as:

```
git log --since=2026-12-10T00:00:00Z --until=2026-12-11T06:15:32Z \
    --format='%cI%x1f%h%x1f%aI%x1f%s'
```

Committer times are converted to UTC. Author equals committer on 339 of 342
commits (the 3 exceptions are the predecessor's: 2026-12-10T00:02:16Z
`555a98c`, 11:33:01Z `f71563a`, 13:05:39Z `3d1ae8d`), none in any wave below,
so committer time is the lander's squash time for every wave tabled. A
**cluster** (wave) is a maximal run whose successive committer gaps are all
<=120 s (the predecessors' break, kept so the replays join). Lands/min uses
n/span, span = last minus first committer time inside the cluster. The hub
clock is kept separate throughout: hub note times are not in this clone, so
brief maxima are reconciled against nearest git clusters by count, order and
named evidence hashes, never subtracted into gap arithmetic. Limit, stated
once: per-row hub lags are measured only where this brief names the seat's
LANDED timestamp and evidence hash.

## Evidence: lands/min distribution, all waves with >=5 lands (git clock)

Replay: 342 commits, 69 clusters, 21 with >=5 lands. Times UTC. The first 15
rows are the predecessor table verbatim (freeze 03:00Z); the last 6 are new.

| Wave (git) | n | Span (s) | Median gap (s) | Max gap (s) | Lands/min (n/span) |
|---|---|---|---|---|---|
| 2026-12-10T12:56:34Z | 8 | 267 | 29 | 86 | 1.80 |
| 2026-12-10T13:29:57Z | 7 | 196 | 30 | 54 | 2.14 |
| 2026-12-10T14:04:07Z | 9 | 285 | 27 | 71 | 1.89 |
| 2026-12-10T14:52:47Z | 10 | 324 | 27 | 102 | 1.85 |
| 2026-12-10T15:27:19Z | 16 | 400 | 22 | 60 | 2.40 |
| 2026-12-10T19:21:55Z | 5 | 354 | 91 | 98 | 0.85 |
| 2026-12-10T20:16:49Z | 14 | 606 | 37 | 92 | 1.39 |
| 2026-12-10T20:37:11Z | 22 | 132 | 6 | 12 | 10.00 |
| 2026-12-10T21:05:30Z | 19 | 233 | 12 | 26 | 4.89 |
| 2026-12-10T23:12:05Z | 7 | 114 | 14.5 | 47 | 3.68 |
| 2026-12-10T23:44:39Z | 21 | 145 | 6.5 | 13 | 8.69 |
| 2026-12-11T00:03:33Z | 5 | 57 | 15.5 | 17 | 5.26 |
| 2026-12-11T00:11:39Z | 14 | 176 | 14 | 33 | 4.77 |
| 2026-12-11T02:11:44Z | 25 | 164 | 7 | 12 | 9.15 |
| 2026-12-11T02:26:59Z | 25 | 423 | 17.5 | 26 | 3.55 |
| 2026-12-11T04:06:17Z | 12 | 140 | 8 | 34 | 5.14 |
| 2026-12-11T04:21:27Z | 5 | 51 | 10.5 | 21 | 5.88 |
| 2026-12-11T05:08:48Z | 20 | 441 | 18 | 64 | 2.72 |
| 2026-12-11T05:22:04Z | 18 | 186 | 6 | 31 | 5.81 |
| 2026-12-11T05:39:16Z | 7 | 138 | 19 | 50 | 3.04 |
| 2026-12-11T06:13:15Z | 5 | 137 | 27.5 | 57 | 2.19 |

Distribution over the 21 waves: min 0.85, first quartile 2.02 (exclusive
method), median 3.55, third quartile 5.54, max 10.00, mean 4.15. Bands by
rate: 9 waves below 3 lands/min, 9 waves at 3-6, and the same 3 saturated
waves at 8.69-10.00 as the predecessor — the ceiling did not move. 15 of 21
waves have a median gap of 12 s or more (supply still completing into the
drain, not service-bound); the 4 waves with median gap <=7 s floor at
6, 6.5, 7 and 6 s. Sliding-window check on the same replay: the most lands
in any 60 s git window is 12, in any 66 s window 12, in any 74 s window 14,
in any 90 s window 16, in any 107 s window 18, in any 132 s window 22, in any
151 s window 23, in any 164 s window 25. Hour-scale unchanged: the most in
any sliding 60 min is 56 lands (2026-12-10T20:16:49Z-21:09:23Z) — 0.93 lands/min
sustained over an hour; busiest clock hour is 2026-12-11T02 with
53 commits, then 2026-12-11T05 with 46.

## Evidence: the four brief maxima against their git waves

| Brief hub window | Hub lands/min | Matched git cluster | Git span (s) | Git lands/min |
|---|---|---|---|---|
| 25 in 66 s near 02:16Z | 22.73 | 2026-12-11T02:11:44Z, n=25 | 164 | 9.15 |
| 15 in 90 s at 02:37:16-02:38:46Z | 10.00 | drain subset of 02:26:59Z cluster | 238 | 3.78 |
| 12 in 107 s at 04:10:58-04:12:45Z | 6.73 | 2026-12-11T04:06:17Z, n=12 | 140 | 5.14 |
| 20 in 74 s at 05:18:17-05:19:31Z | 16.22 | 2026-12-11T05:08:48Z, n=20 | 441 | 2.72 |

**25/66 s (02:16Z hub) and 15/90 s (02:37Z hub): unchanged from the
predecessor.** Git spans 164 s (median gap 7.0 s, max 12 s) and 238 s
(median 16.5 s) respectively; hub-git end lags +432 s shrinking to +284 s on
the drain subset. No 66 s committer window holds more than 12 lands, so
22.73/min is refuted as a git service rate here as before.

**12/107 s (04:10Z hub) vs 2026-12-11T04:06:17Z git cluster (n=12).** Gaps in
order: 5, 6, 5, 6, 34, 24, 16, 5, 20, 11, 8 s — span 140 s, median 8.0 s, max
34 s, 5.14 lands/min. First land `9becb56` at 04:06:17Z (git46), last
`2ebe939` at 04:08:37Z (git7). Hub-git deltas at the matched ends: start
+281 s (04:10:58Z hub vs 04:06:17Z git), end +248 s (04:12:45Z hub vs
04:08:37Z git). The hub span (107 s) is mildly compressed from the git span
(140 s); this wave is near-saturated (median 8 s) but its 34 s and 24 s gaps
keep it well under the ceiling. Preceded by 793 s with no land.

**20/74 s (05:18:17-05:19:31Z hub) vs 2026-12-11T05:08:48Z git cluster
(n=20).** Same count, and the cluster holds every evidence hash this brief
names for the 15 fill15 seats plus its 5 SL-next/other lands. Git gaps in
order: 38, 64, 49, 19, 18, 26, 15, 4, 5, 25, 61, 27, 18, 8, 10, 8, 25, 16, 5 s
— span 441 s, median 18 s, max 64 s, 2.72 lands/min. First land `bdc8aaa` at
05:08:48Z, last `b45d214` at 05:16:09Z (git50, the brief's last-of-wave seat).
Hub lags at the seats this brief names (hub LANDED minus git committer time):
git11 `5a93973` +473 s, git19 `4d1942a` +412 s, git17 `263c8a5` +362 s, git40
`d226d85` +374 s, git18 `fbf731b` +340 s, git48 `81a163d` +284 s, git35
`668e705` +263 s, git12 `3101a4c` +249 s, git36 `1bf7c05` +240 s, git38
`a32a318` +217 s, git26 `a624103` +205 s, git50 `b45d214` +202 s. The lag
shrinks across the wave (+473 s to +202 s), so the hub span (74 s) is heavily
compressed from the git span (441 s): notes batched. 16.22 lands/min hub-side
is refuted as a git service rate two ways — the matched cluster runs at
2.72/min with an 18 s median gap (supply-bound, seats completing into the
drain), and no 74 s committer window anywhere in the replay holds more than
14 lands. Preceded by 961 s with no land since the 04:21:27Z cluster.

**Post-freeze waves the brief could not see (replay to 06:15:32Z).** The
2026-12-11T05:22:04Z cluster (n=18, span 186 s, median gap 6 s, max 31 s,
5.81 lands/min; gaps 6, 6, 6, 7, 31, 6, 12, 28, 5, 24, 15, 5, 4, 13, 8, 5, 5 s)
opened 355 s after the 05:08Z cluster closed — a second drain minutes later,
near the saturated gap floor but held to 5.81/min by two 28-31 s gaps. The
05:39:16Z (n=7, 3.04/min) and 06:13:15Z (n=5, 2.19/min) clusters are
supply-bound tails. None approaches the 10.00/min ceiling; together they
show the post-05:18 period drains in repeated waves, not one deeper burst.

## Sources

Every row carries a date; age class uses this file's thresholds. In-threshold
dated sources: 9 (tool 4, method 5). External method rows are as catalogued
in the git8 study cited via the predecessor and were not re-fetched this run;
that is stated, not hidden.

| # | Source | Date | URL / identifier | Age class |
|---|---|---|---|---|
| 1 | tool: this clone git log committer replay, HEAD `f47f84c86220fdb76e9c2f6744292f2836f4ef82` (342 commits, 2026-12-10T00:00Z-2026-12-11T06:15:32Z) | 2026-12-11 | git log --format=%cI (local) | tool, within 60d |
| 2 | tool: this row's brief, fill15 cycle66 (20/74 s at 05:18:17-05:19:31Z; 25/66 s; 15/90 s; 12/107 s; checker END 05:20:11Z) | 2026-12-11 | row t_261211052301bcb1b1 (hub) | tool, within 60d |
| 3 | tool: predecessor ceiling test carrying the fill23 study as READY-PATCH (15 waves to 2026-12-11T03:00Z; max 10.00/min; window maxima) | 2026-12-11 | tests/test_lander_throughput_ceiling_1210.py (local) | tool, within 60d |
| 4 | tool: this repo landing pass (one sequential snapshot loop; conflict/hold rows stay queued) | 2026-12-11 | superleader/landing_process.py:973 (local) | tool, within 60d |
| 5 | method: lander wave batching study (saturated floor ~6-6.5 s; hub-lag reconciliation) | 2026-12-11 | studies/lander-wave-batching-1210.md (local) | method, within 2y |
| 6 | method: ready-to-landed latency study (21 lands/151 s hub = 8.34 lands/min) | 2026-12-10 | studies/ready-to-landed-latency-1210.md (local) | method, within 2y |
| 7 | method: drain-12 composition test (12 lands, hub 04:10:58-04:12:45Z = 107 s) | 2026-12-11 | tests/test_drain12_composition_1210.py (local) | method, within 2y |
| 8 | method: backpressure dispatch control under multi-resource rate limits (arXiv 2611.02926, as catalogued in git8 via the predecessor) | 2026-11-02 | https://arxiv.org/abs/2611.02926 | method, within 2y |
| 9 | method: Justitia fair scheduling of task-parallel LLM agents (arXiv 2510.17015, as catalogued in git8 via the predecessor) | 2025-10-19 | https://arxiv.org/abs/2510.17015 | method, within 2y |

Proven math (flagged, any age, kept out of the table so counting stays clean):
Little's law 1961 (L = throughput x wait; during a landless interval the
backlog grows, then drains at the service rate); conservation law (one
work-conserving sequential server has the same mean wait under any order).

## Findings: what saturates first, ranked

Ranked by how often each term binds across the 21 measured waves. The update
changes the evidence, not the ordering: the ceiling stands, hub spans
compress harder, and the post-wave period drains in repeated waves.

1. **READY supply saturates first (15 of 21 waves).** Every wave outside the
   saturated floor has a median gap of 12 s or more. The matched 05:08Z
   cluster is the clearest new case: 20 lands in 441 s at an 18 s median gap
   — a deep backlog whose seats were still completing into it, so its
   2.72 lands/min measures seat supply, not the lander. Little's law
   (flagged above) is the mechanism: 961 s landless before it, then a drain
   throttled by completions.
2. **The sequential per-row service is unchanged as the ceiling (~10
   lands/min git-side).** The same 3 waves hold the top band (10.00, 9.15,
   8.69 lands/min; median gaps 6, 7, 6.5 s). Six new waves added none above
   5.88/min, and the nearest new wave (05:22:04Z, median gap 6 s) is held to
   5.81/min by 31 s and 28 s gaps — supply interruptions inside a drain, not
   a slower service floor. `process_queue`'s one-row-at-a-time loop
   (`superleader/landing_process.py:973`) is still the only ceiling mechanism
   in evidence.
3. **Pass cadence / wave repetition now dominates the hour.** After the
   05:18Z hub wave the git record shows a fresh 18-land drain 355 s after
   the first closed, then 7-land and 5-land tails. Hour throughput is set by
   how often ~15-25 READY rows accumulate and drain, not by squeezing the
   per-land service: the best sliding hour is still 56 lands (0.93/min).
4. **Hub-note recording saturates as a measurement, worse than before.**
   Compression (git span to hub span) on the four brief maxima: 164 s to
   66 s, 238 s to 90 s, 140 s to 107 s, and now 441 s to 74 s — a 6x squeeze
   with lags shrinking +473 s to +202 s across the wave. Quoting the 20/74 s
   hub span as throughput overstates the matched git rate (2.72/min) by ~6x
   and the ceiling itself by ~1.6x. Hub spans measure note batching.

## Ranked capacity rules for the leader (first = do first)

1. **Budget drains git-side: ~6-7 s per land only when saturated, ceiling
   ~10 lands/min, and a 20-row backlog lands in ~2-7 min of git time
   depending on supply (441 s for the 05:08Z wave at an 18 s median gap;
   164 s for a saturated 25-row wave), with hub visibility lagging minutes
   behind (observed matched lags +202 s to +473 s on 2026-12-11). Never
   budget from a hub span: 20 in 74 s hub-side was 20 in 441 s git-side.**
2. **Count READY depth and seat completion before timing the lander.** In
   15 of 21 waves a median gap >=12 s measures supply. Only a wave with
   median gap well above the saturated max (~13 s) despite >=20 READY
   standing is evidence of a lander problem; check held/conflict keeps first.
3. **Quote both clocks with the matched delta, always.** State hub window,
   git cluster span and lag range separately, as tabled above. A
   single-clock maximum ("20 in 74 s", "25 in 66 s") must not be filed as
   throughput.
4. **Raise hour throughput by wave frequency and READY depth, not by
   parallelising merges.** The 05:22Z second drain (355 s after the first)
   shows repeated waves carry the hour; the observed hour ceiling is 56
   lands against an arithmetic service bound near 600/hour that idleness
   never lets the lander approach.
5. **Refutation watch:** if a future wave with >=20 READY standing shows a
   median gap >30 s on the git clock, or any 74 s committer window holds
   >14 lands, the ceiling or the floor has moved — re-measure before quoting
   this update. No wave in this replay does.

## First builder step (inherited, still the blocker)

Add an enqueue timestamp to the landing queue record and preserve it across
re-create/rewrites, so wait vs service is measurable from the record itself
(git8, fill23 predecessor, still unlanded): `superleader/landing_queue.py`,
with its check in `tests/test_landing_queue.py`. Until that lands, the replay
method here (git committer clusters, 120 s break, both clocks reported) is
the measurement substitute.

## Check

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/throughput-ceiling-update-1210.md`
  (output recorded in the landing commit for this row; this round the text
  is carried verbatim in the accompanying test and temp-applied for the
  CHECK, then removed).
- Freshness: `python3 tools/study_freshness_check.py studies/throughput-ceiling-update-1210.md`
- Suite: `python3 -m pytest -q` (whole suite, not only this file's checks).

## FILES
studies/throughput-ceiling-update-1210.md (new)
'''
# --- END studies/throughput-ceiling-update-1210.md (READY-PATCH) ---


def test_embedded_study_passes_brief_check_shape():
    dated = [ln for ln in STUDY_TEXT.splitlines()
             if re.search(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", ln)]
    assert len(dated) >= 5, len(dated)


def test_sources_table_has_at_least_five_dated_rows():
    assert "\n## Sources\n" in STUDY_TEXT
    section = STUDY_TEXT.split("\n## Sources\n", 1)[1].split("\n## ", 1)[0]
    assert len(re.findall(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", section)) >= 5
    assert "dated sources: 9 (tool 4, method 5)" in section


def test_study_note_five_parts_present():
    for part in ("ASKS:**", "BEST:**", "DATA:**", "PLAN:**", "DONE-10/10:**"):
        assert part in STUDY_TEXT, part


def test_distribution_recomputes_from_wave_table():
    # (n, span_s, median_gap_s, max_gap_s) for the 21 waves >=5 lands.
    waves = [(8, 267, 29, 86), (7, 196, 30, 54), (9, 285, 27, 71),
             (10, 324, 27, 102), (16, 400, 22, 60), (5, 354, 91, 98),
             (14, 606, 37, 92), (22, 132, 6, 12), (19, 233, 12, 26),
             (7, 114, 14.5, 47), (21, 145, 6.5, 13), (5, 57, 15.5, 17),
             (14, 176, 14, 33), (25, 164, 7, 12), (25, 423, 17.5, 26),
             (12, 140, 8, 34), (5, 51, 10.5, 21), (20, 441, 18, 64),
             (18, 186, 6, 31), (7, 138, 19, 50), (5, 137, 27.5, 57)]
    rates = [round(n / span * 60, 2) for n, span, _, _ in waves]
    assert rates == [1.80, 2.14, 1.89, 1.85, 2.40, 0.85, 1.39, 10.00,
                     4.89, 3.68, 8.69, 5.26, 4.77, 9.15, 3.55, 5.14, 5.88,
                     2.72, 5.81, 3.04, 2.19]
    assert (min(rates), statistics.median(rates), max(rates),
            round(statistics.mean(rates), 2)) == (0.85, 3.55, 10.00, 4.15)
    q1, _, q3 = statistics.quantiles(rates, n=4, method="exclusive")
    assert (round(q1, 2), round(q3, 2)) == (2.02, 5.54)
    assert "min 0.85, first quartile 2.02" in STUDY_TEXT
    assert "median 3.55, third quartile 5.54, max 10.00, mean 4.15" in STUDY_TEXT
    assert "| 2026-12-11T05:08:48Z | 20 | 441 | 18 | 64 | 2.72 |" in STUDY_TEXT
    assert sum(1 for _, _, med, _ in waves if med >= 12) == 15


def test_brief_maxima_reconcile_on_git_clock():
    # Hub-clock rates from the brief (n, span_s), git-clock rates matched.
    hub = [(25, 66, 22.73), (15, 90, 10.00), (12, 107, 6.73), (20, 74, 16.22)]
    for n, span, rate in hub:
        assert round(n / span * 60, 2) == rate, (n, span)
    assert round(20 / 441 * 60, 2) == 2.72   # 05:08:48Z git cluster
    assert round(12 / 140 * 60, 2) == 5.14   # 04:06:17Z git cluster
    assert round(15 / 238 * 60, 2) == 3.78   # drain subset (predecessor)
    wave_0406 = [5, 6, 5, 6, 34, 24, 16, 5, 20, 11, 8]
    assert (sum(wave_0406), statistics.median(wave_0406), max(wave_0406)) == (140, 8.0, 34)
    wave_0508 = [38, 64, 49, 19, 18, 26, 15, 4, 5, 25, 61, 27, 18, 8, 10, 8, 25, 16, 5]
    assert (sum(wave_0508), statistics.median(wave_0508), max(wave_0508)) == (441, 18, 64)
    for token in ("+281 s", "+248 s", "`9becb56`", "`2ebe939`", "`bdc8aaa`",
                  "`b45d214`", "+473 s", "+202 s", "`5a93973`", "`263c8a5`"):
        assert token in STUDY_TEXT, token


def test_sliding_windows_recompute_from_full_gap_list():
    # Every successive committer gap in the replay window (341 gaps, 342
    # commits): the predecessor's 261 gaps to its 03:00Z freeze, then the
    # tail to HEAD f47f84c at 06:15:32Z.
    gaps = [
        447,563,319,9,8,6615,10691,8146,8908,790,4448,501,
        490,3983,260,63,82,135,43,38,20,86,29,23,
        28,278,889,569,36,54,16,17,49,24,134,168,
        26,1286,87,153,62,21,25,71,29,20,32,25,
        827,760,62,51,935,102,20,21,27,22,47,31,
        34,20,601,1147,41,23,18,22,16,16,27,18,
        15,12,60,28,34,58,12,1139,515,14,135,27,
        116,483,4793,6163,77,214,96,74,98,86,723,2217,
        75,30,70,92,30,37,44,38,36,32,23,74,
        25,616,10,6,4,7,12,5,3,7,5,7,
        2,4,6,6,5,10,12,6,3,6,6,876,
        691,5,9,10,14,12,12,11,19,17,17,7,
        12,26,19,14,7,16,6,641,278,4558,10,1875,
        15,10,16,14,12,47,204,61,1575,5,4,7,
        7,5,4,10,6,10,13,13,12,12,6,5,
        7,4,2,6,7,989,17,9,15,16,429,33,
        24,18,7,6,16,14,14,18,8,6,6,6,
        1616,12,718,2029,2654,4,8,3,6,5,4,5,
        9,9,6,8,4,8,12,6,8,6,7,5,
        7,8,9,9,8,751,13,19,16,21,20,23,
        13,26,16,18,8,11,24,13,15,14,19,18,
        16,21,22,17,24,16,455,2,677,
        1148,183,88,47,5,754,47,344,286,190,516,793,
        5,6,5,6,34,24,16,5,20,11,8,770,
        21,12,9,9,1829,961,38,64,49,19,18,26,
        15,4,5,25,61,27,18,8,10,8,25,16,
        5,355,6,6,6,7,31,6,12,28,5,24,15,
        5,4,13,8,5,5,846,50,26,37,12,6,
        7,714,1187,57,25,30,25
    ]
    assert (len(gaps), sum(gaps) <= 108932) == (341, True)
    times = [0.0]
    for g in gaps:
        times.append(times[-1] + g)

    def max_in(width):
        best, j = 0, 0
        for i, t in enumerate(times):
            while t - times[j] > width:
                j += 1
            best = max(best, i - j + 1)
        return best

    assert (max_in(60), max_in(66), max_in(74), max_in(90), max_in(107),
            max_in(132), max_in(151), max_in(164)) == (12, 12, 14, 16, 18, 22, 23, 25)
    assert "in any 74 s window 14" in STUDY_TEXT
    assert "56 lands" in STUDY_TEXT and "0.93 lands/min" in STUDY_TEXT


def test_ranked_capacity_rules_present_first_is_do_first():
    assert "## Ranked capacity rules for the leader (first = do first)" in STUDY_TEXT
    assert "1. **Budget drains git-side" in STUDY_TEXT
    assert "READY supply saturates first (15 of 21 waves)" in STUDY_TEXT


def test_files_of_brief_root_cause_measured():
    assert files_of("## FILES\nOne file per seat as allocated above.\n") == ["One"]
    assert files_of("## FILES\n- git49 -> studies/throughput-ceiling-update-1210.md\n") == ["git49"]
    assert files_of("## FILES\nstudies/throughput-ceiling-update-1210.md (new)\n") == [
        "studies/throughput-ceiling-update-1210.md"]
    assert "## FILES\nstudies/throughput-ceiling-update-1210.md (new)" in STUDY_TEXT


def test_scope_note_answers_round1_fix():
    assert "burst_lander round-1 FIX" in STUDY_TEXT
    assert "READY-PATCH" in STUDY_TEXT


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
