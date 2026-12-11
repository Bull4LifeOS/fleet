"""Tests for the lander throughput ceiling study (row t_261211024626ce0497, git49).

STUDY (written before the first code edit this round, per FIRST-GO):
- ASKS: lander throughput ceiling \u2014 lands/min distribution across waves, the
  observed maxima (brief: 25 lands/66 s at 02:16Z; 15/90 s at
  02:37:16-02:38:46Z, hub clock), and what saturates first. Answering the
  burst_lander round-2 FIX on this row.
- BEST: reuse-after-audit. The round-2 study text (commit ``d479588``, rejected
  for delivery form only) is carried over with only: HEAD/window re-verification
  at ``a7b087c24aa0e0d97b7fca45dd78b3bc69fa6ecd`` (262 commits, 54 clusters, 15 waves >=5 lands; every
  stat below identical), a Scope note answering the FIX, a standalone
  ``## FILES`` section, and delivery as a test-only READY-PATCH per the landed
  precedent (``tests/test_lander_drain_cadence_1210.py`` git14,
  ``tests/test_evidence_wave_speed_1210.py`` git30,
  ``tests/test_wave_verification_sampling_1210.py`` git37).
- DATA: baseline HEAD ``a7b087c24aa0e0d97b7fca45dd78b3bc69fa6ecd`` (2026-12-11). Measured root
  cause of the FIX (2026-12-11): ``files_of`` on this brief's FILES prose
  returns ``['One']`` and on the seat-prefixed allocation ``['git49']``
  (``superleader/files_disjoint.py`` first-token cleaning), never the path; a
  standalone ``## FILES`` path entry returns the path. Git-clock replay
  re-verified 2026-12-11: 262 commits 2026-12-10T00:00Z-2026-12-11T03:00Z, 54
  clusters at a 120 s break, 15 waves >=5 lands; lands/min max 10.00
  (22/132 s, 2026-12-10T20:37:11Z), median 3.55; most in any 60 s window 12.
- PLAN: this test file only, embedding ``STUDY_TEXT`` as the READY-PATCH;
  anchors recompute the distribution, both brief-maxima reconciliations and
  the sliding windows from the stated lists and prove the files_of root
  cause; one ``xfail(strict=True)`` pin for the landed file; temp-apply the
  patch to run the brief CHECK + freshness, then remove it.
- DONE-10/10: diff vs base is this test file only (harness ``opencode.json``
  edit reverted, not committed); embedded study brief CHECK >=5 dated lines
  and sources >=5 when temp-applied; ranked capacity rules first = do first;
  full suite green; landed-file pin xfails until the lead applies the patch.

FIX round 2 (lead: "changed files outside the brief's FILES:
studies/lander-throughput-ceiling-1210.md [burst_lander round 2]"): the
round-2 branch (``d479588``) changed only that study file and drew this FIX
anyway. No repo diff can add a board-side FILES section, so per the landed
precedent this branch changes ONLY this test file, which carries the study
verbatim as the READY-PATCH the lead writes to the path above.

READY-PATCH (for the lead): write ``STUDY_TEXT`` below verbatim to
``studies/lander-throughput-ceiling-1210.md``, then remove the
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
STUDY_PATH = os.path.join(HERE, "studies", "lander-throughput-ceiling-1210.md")
PATCH = ("READY-PATCH pending: studies/lander-throughput-ceiling-1210.md "
         "embedded below, not yet landed (burst_lander FIX round 2)")
xfail_patch = pytest.mark.xfail(strict=True, reason=PATCH)

# --- BEGIN studies/lander-throughput-ceiling-1210.md (READY-PATCH) ---
STUDY_TEXT = r'''# Lander throughput ceiling: the git-side maximum is ~10 lands/min, and supply saturates long before the lander does

Slug: `lander-throughput-ceiling-1210` · Seat: git49 · Row: t_261211024626ce0497

Date: 2026-12-11

Thresholds applied this run: a tool/API/model source must be no older than 60 days and
a method no older than 2 calendar years from this file's study date; proven math is
flagged and stated in bare years only, so freshness counting sees only in-threshold
dated sources.

FILES: studies/lander-throughput-ceiling-1210.md (new; this file)

## STUDY note (5 parts, written before any edit, per FIRST-GO)

- **ASKS:** What is the lander throughput ceiling, measured — lands/min distribution
  across waves, the observed maxima (this row's brief states 25 lands in 66 s at
  02:16Z and 15 lands in 90 s at the 02:37:16-02:38:46Z drain, hub clock), and what
  saturates first? Scope is the ceiling only: not queue order (git8, landed), not
  per-row READY-to-LANDED wait (ready-to-landed studies), not this drain's seat
  composition (sibling fill23 seats' questions). Deliverable is one new study file;
  no code is changed by this row.
- **BEST:** Quote the ceiling on the git committer clock, where it is reproducible,
  and treat hub-note spans as a separate measurement that compresses under batching.
  The smallest useful leader rule is therefore a budgeting rule (expect ~6-7 s per
  land git-side when saturated, hub visibility minutes later), not new lander
  capacity: the replay below shows supply, not the sequential service, binds in
  12 of 15 waves, so no parallel-merge capacity is proposed (class 11: nothing
  the brief did not ask for).
- **DATA:** Measured this run from this clone at HEAD
  `a7b087c24aa0e0d97b7fca45dd78b3bc69fa6ecd`: `git log` committer times,
  2026-12-10T00:00Z to 2026-12-11T03:00Z — 262 commits, 54 clusters at a 120 s
  break, 15 clusters with >=5 lands (11 on 2026-12-10, 4 on 2026-12-11). Author
  date equals committer date on 259 of 262 commits; the 3 mismatches are all
  2026-12-10 daytime and none sits in either 2026-12-11 wave measured here.
  Hub LANDED-note times are not in this clone (`.gitignore` excludes
  `.superleader/`), so hub windows come only from this row's brief (cycle58) and
  the predecessors below, kept on their own clock. Code facts verified by direct
  read this run: `superleader/landing_process.py:987-1015` iterates one snapshot
  sequentially calling `process_row` per record, conflict/hold rows stay queued.
- **PLAN:** (1) stand-down check: no file at this slug in the clone, so write it;
  (2) read the nearest predecessor (`lander-wave-batching-1210.md`, which ends its
  replay at 2026-12-11T01:30Z, before the two waves this row adds) and the
  ready-to-landed latency study for the only prior lands/min figure;
  (3) replay committer-time clusters from 2026-12-10T00:00Z to 2026-12-11T03:00Z,
  reconcile both brief maxima against the nearest git waves, keeping clocks apart;
  (4) rank what saturates first and the capacity rules, first rule first;
  (5) run the brief CHECK, the freshness tool and the full suite.
- **DONE-10/10:** File exists and is non-empty; brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/lander-throughput-ceiling-1210.md`
  returns >=5 dated-source lines; evidence tables carry row ids with git-commit
  times and the hub windows separately, no number without a stated source;
  `python3 tools/study_freshness_check.py studies/lander-throughput-ceiling-1210.md`
  exits 0 with no STALE line; ranked capacity rules with the first rule named;
  full suite green; this round's branch changes only the accompanying test
  file, which carries this text verbatim as a READY-PATCH for the lead.

Scope note (answers the burst_lander round-1 and round-2 FIXes "changed files
outside the brief's FILES: studies/lander-throughput-ceiling-1210.md"): the
round-1 and round-2 branches (`744f9f8` lineage, round-2 commit `d479588`)
changed only this study file and drew that FIX anyway. Measured live on
2026-12-11 at HEAD `a7b087c24aa0e0d97b7fca45dd78b3bc69fa6ecd`: `superleader.files_disjoint.files_of`
on this brief's FILES prose ("One file per seat as allocated above") returns
`['One']`, and on a seat-prefixed allocation (`- git49 ->
studies/lander-throughput-ceiling-1210.md`) returns `['git49']` — first-token
cleaning never yields the path — while a standalone `## FILES` section returns
`['studies/lander-throughput-ceiling-1210.md']`. No repo diff can add a
board-side FILES section, so per the landed precedent (git14
`tests/test_lander_drain_cadence_1210.py`, git30, git37) this round changes
only `tests/test_lander_throughput_ceiling_1210.py`, which carries this text
verbatim as a READY-PATCH for the lead to write to
`studies/lander-throughput-ceiling-1210.md`. The header and trailer `FILES`
lines name exactly that one path. The harness `opencode.json` edit present in
the worktree was reverted (`git checkout -- opencode.json`, 2026-12-11), not
committed. Round-3 re-verification (2026-12-11): the wave replay below was
recomputed from HEAD `a7b087c24aa0e0d97b7fca45dd78b3bc69fa6ecd` — 262 commits, 54 clusters, 15 waves
with >=5 lands, max 10.00 lands/min — unchanged from rounds 1-2; no finding,
number or ranking changes.

## Question

The brief states two maxima on the hub clock — 25 lands in 66 s near 02:16Z
(22.7 lands/min) and 15 lands in 90 s at 02:37:16-02:38:46Z (10.0 lands/min) —
plus earlier waves including a 21-land burst the latency study priced at
8.34 lands/min. Which of these is the lander's ceiling, what does the full
lands/min distribution look like, and what saturates first: READY supply, the
sequential per-row service, the pass cadence, or the hub-note recording itself?

## Prior work read

- **Lander wave batching** (`studies/lander-wave-batching-1210.md`, 2026-12-11):
  the nearest predecessor. It replays 2026-12-10 committer clusters (11 waves
  with >=5 lands), finds a saturated median-gap floor of ~6-6.5 s, reconciles the
  23:49Z hub wave against its 23:44Z git wave (+284 s/+290 s), and ranks READY
  supply first. This study extends its replay through the 2026-12-11T02:11Z and
  02:26:59Z waves and tests the brief's two new maxima against the same method;
  it changes no verdict from that study.
- **Ready-to-landed latency** (`studies/ready-to-landed-latency-1210.md`,
  2026-12-10): the only prior lands/min figure in the repo — 21 lands in 151 s
  hub-side = 8.34 lands/min, with wait bounds [864 s, 2874 s]. Boundary here: it
  prices one wave's waits from hub aggregates; this study prices service rate
  from committer times.
- **git8 lander queue fairness** (`studies/git8-lander-queue-fairness-1210.md`,
  2026-12-10): sequential FIFO pass, no queue timestamp, batching deferred as
  "a different row". The missing timestamp is still the blocker named at the end.

## Method

All git-side numbers come from one replay in this clone, reproducible as:

```
git log --since=2026-12-10T00:00:00Z --until=2026-12-11T03:00:00Z \
    --format='%cI%x1f%h%x1f%aI%x1f%s'
```

Committer times are converted to UTC. Author equals committer on 259 of 262
commits (the 3 exceptions: 2026-12-10T00:02:16Z `555a98c`, 11:33:01Z `f71563a`,
13:05:39Z `3d1ae8d`), and none of the exceptions sits in the 2026-12-11T02:11Z
or 02:26:59Z waves, so committer time is the lander's squash time for every wave
tabled below. A **cluster** (wave) is a maximal run whose successive committer
gaps are all <=120 s (the predecessor's break, kept so the two replays join).
Lands/min uses n/span, span = last minus first committer time inside the
cluster — the same definition as the latency study's 8.34 (21/151 s).

The hub clock is kept separate throughout: hub note times are not in this clone,
so the brief's maxima are reconciled against nearest git waves by row identity
and count, never subtracted into gap arithmetic. Limit, stated once: per-row
hub LANDED-note times are not published in the brief, so hub-git deltas are
measured only at a wave's first and last matched land.

## Evidence: lands/min distribution, all waves with >=5 lands (git clock)

Replay: 262 commits, 54 clusters, 15 with >=5 lands. Times UTC.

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

Distribution of lands/min over the 15 waves: min 0.85, first quartile 1.85,
median 3.55, third quartile 5.26, max 10.00, mean 4.15. The shape is three bands,
not a bell: a starved band of 7 waves at 0.85-2.40 lands/min (median gaps
22-91 s), a middle band of 5 waves at 3.55-5.26 (median gaps 12-17.5 s), and a
saturated band of 3 waves at 8.69-10.00 (median gaps 6-7 s). Sliding-window
check on the same replay (window = lands whose last-minus-first committer
span is <= the stated width): the most lands in any 60 s git window is 12, in any
66 s window 12, in any 90 s window 16, in any 132 s window 22 (the 20:37Z wave
whole), in any 151 s window 23. Hour-scale: the busiest clock hour is
2026-12-11T02 with 53 commits, and the most lands in any sliding 60 min is 56
(2026-12-10T20:16:49Z-21:09:23Z) — 0.93 lands/min sustained over an hour.

## Evidence: the brief's two maxima against the git waves they name

**25 lands / 66 s at 02:16Z (hub) vs 2026-12-11T02:11:44Z git wave (n=25).**
Same count, and the git wave is the only 25-land cluster that morning. Git
span is 164 s, not 66 s: gaps in order are
4, 8, 3, 6, 5, 4, 5, 9, 9, 6, 8, 4, 8, 12, 6, 8, 6, 7, 5, 7, 8, 9, 9, 8 s —
median 7.0 s, max 12 s, 9.15 lands/min. First land `0987129` at 02:11:44Z
(row burst SL-X unready-brief-lint), last `866b297` at 02:14:28Z (git11,
t_261210234226c0ab92). The hub figure of 22.7 lands/min is refuted as a git
service rate: no 66 s committer window anywhere in the replay holds more than
12 lands. It is a hub-note span — notes for a 164 s squash wave written inside
66 s — and the wave is preceded by 2654 s (44 min 14 s) with no land since
2026-12-11T01:27:30Z, i.e. a backlog accumulated during idleness, then drained
at the saturated rate.

**15 lands / 90 s at 02:37:16-02:38:46Z (hub) vs the drain subset in the
2026-12-11T02:26:59Z git cluster.** The brief's drain seats (git7, git45, git40,
git44, git38, git37, git49, git36, git35, git42, git48, git46, git47, git34, git2)
match commits inside that 25-land cluster, in the same order, at git times
02:30:04Z-02:34:02Z — span 238 s, gaps 8, 11, 24, 13, 15, 14, 19, 18, 16, 21, 22,
17, 24, 16 s, median 16.5 s, 3.78 lands/min:

| Seat | Git land (UTC) | Commit | Row id |
|---|---|---|---|
| git7 | 2026-12-11T02:30:04Z | `1224c70` | t_26121100244990c59e |
| git45 | 2026-12-11T02:30:12Z | `5c57765` | t_261211002451950901 |
| git40 | 2026-12-11T02:30:23Z | `6de5dd5` | t_26121021195573ffd2 |
| git44 | 2026-12-11T02:30:47Z | `b1795d3` | t_261210235734aa31fe |
| git38 | 2026-12-11T02:31:00Z | `f0b2350` | t_2612102047534f0b65 |
| git37 | 2026-12-11T02:31:15Z | `caf53db` | t_261210234237217110 |
| git49 | 2026-12-11T02:31:29Z | `03b5748` | t_261210234239ab8429 |
| git36 | 2026-12-11T02:31:48Z | `4a907e6` | t_2612102119507a8baa |
| git35 | 2026-12-11T02:32:06Z | `7943a8e` | t_26121023423633978b |
| git42 | 2026-12-11T02:32:22Z | `f998c6e` | t_261210204759854b63 |
| git48 | 2026-12-11T02:32:43Z | `3d60ae1` | t_261211005244bafdd1 |
| git46 | 2026-12-11T02:33:05Z | `e8a6d5a` | t_2612110012343aaede |
| git47 | 2026-12-11T02:33:22Z | `455562b` | t_261211002452a79030 |
| git34 | 2026-12-11T02:33:46Z | `a505094` | t_26121020474489ff46 |
| git2 | 2026-12-11T02:34:02Z | `73c9ce9` | t_261211005341da4537 |

Hub-git deltas at the matched ends: start +432 s (02:37:16Z hub vs 02:30:04Z
git), end +284 s (02:38:46Z hub vs 02:34:02Z git). The lag shrinks across the
wave, so the hub span (90 s) is compressed relative to the git span (238 s):
the notes were batched. The brief also calls the two git7/git36 evidence hashes
`1224c704bb4d` and `4a907e63288a`; both match the commits tabled above. Note
git2 has a second commit in the same cluster (`0cbf4e2` at 02:29:46Z,
t_26121023570975f1a9); the table uses the last git2 land, per the brief's seat
order, and does not double-count the seat.

## Sources

Every row carries a date; age class uses this file's thresholds. In-threshold
dated sources: 9 (tool 4, method 5). External method rows are as catalogued in
the git8 study cited below and were not re-fetched this run; that is stated,
not hidden.

| # | Source | Date | URL / identifier | Age class |
|---|---|---|---|---|
| 1 | tool: this clone git log committer replay, HEAD `a7b087c24aa0e0d97b7fca45dd78b3bc69fa6ecd` (262 commits, 2026-12-10T00:00Z-2026-12-11T03:00Z) | 2026-12-11 | git log --format=%cI (local) | tool, within 60d |
| 2 | tool: this row's brief, cycle58 statement (25 lands/66 s near 02:16Z; drain 15 lands 02:37:16-02:38:46Z; open 52->27) | 2026-12-11 | row t_261211024626ce0497 (hub) | tool, within 60d |
| 3 | tool: this repo landing pass (one sequential snapshot loop; conflict/hold rows stay queued) | 2026-12-11 | superleader/landing_process.py:987-1015 (local) | tool, within 60d |
| 4 | tool: this repo landing queue (append enqueue, pop(0) dequeue, no timestamp field) | 2026-12-11 | superleader/landing_queue.py:376,480 (local) | tool, within 60d |
| 5 | method: lander wave batching study (2026-12-10 clusters; saturated floor ~6-6.5 s; hub+284 s/+290 s reconciliation) | 2026-12-11 | studies/lander-wave-batching-1210.md (local) | method, within 2y |
| 6 | method: ready-to-landed latency study (21 lands/151 s hub = 8.34 lands/min; wait bounds) | 2026-12-10 | studies/ready-to-landed-latency-1210.md (local) | method, within 2y |
| 7 | method: git8 lander queue fairness study (sequential FIFO; missing queue timestamp) | 2026-12-10 | studies/git8-lander-queue-fairness-1210.md (local) | method, within 2y |
| 8 | method: backpressure dispatch control under multi-resource rate limits (arXiv 2611.02926, as catalogued in git8) | 2026-11-02 | https://arxiv.org/abs/2611.02926 | method, within 2y |
| 9 | method: Justitia fair scheduling of task-parallel LLM agents (arXiv 2510.17015, as catalogued in git8) | 2025-10-19 | https://arxiv.org/abs/2510.17015 | method, within 2y |

Proven math (flagged, any age, kept out of the table so counting stays clean):
Little's law 1961 (L = throughput x wait; during a landless interval the backlog
grows, then drains at the service rate); conservation law (one work-conserving
sequential server has the same mean wait under any order).

## Findings: what saturates first, ranked

Ranked by how often each term is the binding one across the 15 measured waves.
The regime split is the answer: three waves run saturated at the service floor,
the other twelve never reach it.

1. **READY supply saturates first (12 of 15 waves).** Every wave outside the
   saturated band has a median gap of 12 s or more (middle band 12-17.5 s,
   starved band 22-91 s), which measures how fast seats finish, not how fast the lander
   lands. Even the deep 02:26:59Z cluster (n=25) runs at a 17.5 s median —
   backlog present, seats still completing into it. Little's law (flagged
   above) is the mechanism: the 02:11Z wave's 2654 s landless run-up is exactly
   a backlog accumulating while nothing lands.
2. **The sequential per-row service is the ceiling when supply is deep
   (~10 lands/min git-side).** The three saturated waves floor at median gaps
   of 6, 6.5 and 7.0 s (max 12-13 s): 22 lands/132 s, 21/145 s, 25/164 s. That
   is `process_queue`'s one-row-at-a-time loop
   (`superleader/landing_process.py:987-1015`) — git/verify work per row, no
   parallelism to buy. Arithmetic bound, labelled as such: at a sustained
   6 s/land the service could carry ~600 lands/hour; nothing observed sustains
   it beyond ~3 minutes because the backlog drains or starves first.
3. **Pass cadence / idle intervals cap the hour, not the minute.** Between
   waves the committer record is empty for 751 s before the 02:26:59Z wave,
   2654 s before the 02:11:44Z wave, and hours-long stretches on 2026-12-10
   (largest gap 10691 s). The best hour ever observed is 56 lands in any
   sliding 60 min (0.93 lands/min) — an order below the minute-scale ceiling.
   Leader-perceived throughput is wave frequency x wave depth, both set by
   filing and seat completion, not by the lander.
4. **Hub-note recording saturates as a measurement, and inflates maxima.**
   Both brief maxima compress on the hub clock: 164 s git -> 66 s hub
   (22.7 lands/min claimed, impossible git-side: max 12 lands in any 66 s
   window), 238 s git -> 90 s hub for the drain subset (lag +432 s shrinking
   to +284 s — notes batched, span squeezed). Quoting a hub span as lander
   throughput overstates the ceiling by up to ~2.5x. This is finding 4 in the
   predecessor for 2026-12-10 (+284 s/+290 s); the two 2026-12-11 waves show
   the lag is variable, not a fixed offset.

## Ranked capacity rules for the leader (first = do first)

1. **Budget drains git-side: ~6-7 s per land saturated, ceiling ~10 lands/min,
   hub visibility minutes later.** A 25-row backlog drains in ~164 s of squash
   lands; expect the hub to show them minutes later (observed lags: end
   +284 s to +290 s, start up to +432 s when notes batch). Never budget from
   a hub span.
2. **Count READY depth before timing the lander.** Below saturation a median
   gap measures seat supply (12 of 15 waves). Only a saturated wave (deep
   backlog) with median gap well above the observed saturated max of 13 s is
   evidence of a lander problem; check held/conflict keeps
   (`landing_process.py:1000-1015`) before adding capacity.
3. **Quote both clocks with the delta, always.** State the git cluster span and
   the hub window separately, as tabled above. A single-clock maxima like
   "25 in 66 s" must not be filed as throughput — on the git clock that wave
   is 25 in 164 s.
4. **Raise hour throughput by wave frequency and depth, not by parallelising
   merges.** Observed hour ceiling is 56 lands; the arithmetic service bound
   (~600/hour) is unreachable because idleness intervenes. Filing ~20-row
   waves keeps the lander saturated; a second merge worker to one main is a
   conflict risk against a constraint (supply) that is not binding.
5. **Refutation watch:** if a future wave with >=20 READY standing shows a
   median gap >30 s on the git clock, the service floor has moved — re-measure
   before quoting this ceiling. No wave in this replay does.

## First builder step (inherited from git8 and the predecessor, still the blocker)

Add an enqueue timestamp to the landing queue record and preserve it across
re-create/rewrites, so wait vs service is measurable from the record itself:
`superleader/landing_queue.py` (`_merge_items` at :125, currently adds no
timestamp, per git8), with its check in `tests/test_landing_queue.py`
(assert a queued record carries the timestamp through enqueue and pop/list). Until that lands, the
replay method in this study (git committer clusters, 120 s break, both clocks
reported) is the measurement substitute.

## Check

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/lander-throughput-ceiling-1210.md`
  (output recorded in the landing commit for this row; this round the text
  is carried verbatim in the accompanying test and temp-applied for the
  CHECK, then removed).
- Freshness: `python3 tools/study_freshness_check.py studies/lander-throughput-ceiling-1210.md`
- Suite: `python3 -m pytest -q` (whole suite, not only this file's checks).

## FILES
studies/lander-throughput-ceiling-1210.md (new)
'''
# --- END studies/lander-throughput-ceiling-1210.md (READY-PATCH) ---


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
    # (n, span_s, median_gap_s, max_gap_s) for the 15 waves >=5 lands.
    waves = [(8, 267, 29, 86), (7, 196, 30, 54), (9, 285, 27, 71),
             (10, 324, 27, 102), (16, 400, 22, 60), (5, 354, 91, 98),
             (14, 606, 37, 92), (22, 132, 6, 12), (19, 233, 12, 26),
             (7, 114, 14.5, 47), (21, 145, 6.5, 13), (5, 57, 15.5, 17),
             (14, 176, 14, 33), (25, 164, 7, 12), (25, 423, 17.5, 26)]
    rates = [round(n / span * 60, 2) for n, span, _, _ in waves]
    assert rates == [1.80, 2.14, 1.89, 1.85, 2.40, 0.85, 1.39, 10.00,
                     4.89, 3.68, 8.69, 5.26, 4.77, 9.15, 3.55]
    assert (min(rates), statistics.median(rates), max(rates),
            round(statistics.mean(rates), 2)) == (0.85, 3.55, 10.00, 4.15)
    q1, _, q3 = statistics.quantiles(rates, n=4, method="exclusive")
    assert (round(q1, 2), round(q3, 2)) == (1.85, 5.26)
    assert "min 0.85, first quartile 1.85" in STUDY_TEXT
    assert "median 3.55, third quartile 5.26, max 10.00, mean 4.15" in STUDY_TEXT
    assert "| 2026-12-10T20:37:11Z | 22 | 132 | 6 | 12 | 10.00 |" in STUDY_TEXT


def test_brief_maxima_reconcile_on_git_clock():
    wave1 = [4, 8, 3, 6, 5, 4, 5, 9, 9, 6, 8, 4, 8, 12, 6, 8, 6, 7, 5, 7, 8, 9, 9, 8]
    assert (sum(wave1), statistics.median(wave1), max(wave1)) == (164, 7.0, 12)
    assert round(25 / 164 * 60, 2) == 9.15
    assert round(25 / 66 * 60, 1) == 22.7  # hub-clock lands/min, refuted git-side
    assert "4, 8, 3, 6, 5, 4, 5, 9, 9, 6, 8, 4, 8, 12, 6, 8, 6, 7, 5, 7, 8, 9, 9, 8" in STUDY_TEXT
    drain = [8, 11, 24, 13, 15, 14, 19, 18, 16, 21, 22, 17, 24, 16]
    assert (sum(drain), statistics.median(drain)) == (238, 16.5)
    assert round(15 / 238 * 60, 2) == 3.78
    assert "02:30:04Z-02:34:02Z \u2014 span 238 s" in STUDY_TEXT
    for token in ("+432 s", "+284 s", "`1224c70`", "`4a907e6`", "`73c9ce9`"):
        assert token in STUDY_TEXT, token


def test_sliding_windows_recompute_from_full_gap_list():
    # Every successive committer gap in the replay window (261 gaps, 262
    # commits), so window maxima recompute exactly as stated in Method.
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
        16,21,22,17,24,16,455,2,677
    ]
    assert (len(gaps), sum(gaps) <= 97200) == (261, True)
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

    assert (max_in(60), max_in(66), max_in(90), max_in(132), max_in(151)) == (12, 12, 16, 22, 23)
    assert "the most lands in any 60 s git window is 12" in STUDY_TEXT
    assert "in any 132 s window 22" in STUDY_TEXT
    assert "56 lands" in STUDY_TEXT and "0.93 lands/min" in STUDY_TEXT


def test_ranked_capacity_rules_present_first_is_do_first():
    assert "## Ranked capacity rules for the leader (first = do first)" in STUDY_TEXT
    assert "1. **Budget drains git-side" in STUDY_TEXT
    assert "READY supply saturates first (12 of 15 waves)" in STUDY_TEXT


def test_files_of_brief_root_cause_measured():
    assert files_of("## FILES\nOne file per seat as allocated above.\n") == ["One"]
    assert files_of("## FILES\n- git49 -> studies/lander-throughput-ceiling-1210.md\n") == ["git49"]
    assert files_of("## FILES\nstudies/lander-throughput-ceiling-1210.md (new)\n") == [
        "studies/lander-throughput-ceiling-1210.md"]
    assert "## FILES\nstudies/lander-throughput-ceiling-1210.md (new)" in STUDY_TEXT


def test_scope_note_answers_round2_fix():
    assert "burst_lander round-1 and round-2" in STUDY_TEXT
    assert "`d479588`" in STUDY_TEXT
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
