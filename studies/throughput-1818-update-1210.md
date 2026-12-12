# Throughput 05:18 update: the 20-in-74 s hub wave was 20 in 441 s git-side (2.72/min); the depth-20 ceiling (~10/min) still stands, but small post-11:29Z batches now quote up to 46.67/min on n/span

Slug: `throughput-1818-update-1210` · Seat: git49 · Row: t_26121200460082ac25 (fill27)

Date: 2026-12-12

Thresholds applied this run: a tool/API/model source must be no older than 60 days and
a method no older than 2 calendar years from this file's study date; proven math is
flagged and stated in bare years only, so freshness counting sees only in-threshold
dated sources.

FILES: studies/throughput-1818-update-1210.md (new; this file)

## STUDY note (5 parts, written before any edit, per FIRST-GO)

- **ASKS:** Throughput update with the 05:18 wave: lands/min distribution including
  the hub window 20 in 74 s, plus this seat's own fill23 landing context (brief:
  landed 05:19:19Z, evidence `bc7d46f459c5` corrected by the reader to
  `bc7d40f459c5`). One new study file; no production code. Cite row ids and note
  timestamps, state freeze times, invent nothing.
- **BEST:** Extend the predecessor replay unchanged (120 s cluster break,
  lands/min = n/span on committer times, hub clock kept separate) from its
  2026-12-11T06:15:32Z freeze to this clone's HEAD, then reconcile the 05:18 hub
  window and the git49 commit against their matched git cluster. Quote every
  rate with its depth n, because the new small batches break the old single
  ceiling number (see Findings).
- **DATA:** Replay this run at HEAD `bdd9f42ca9941f019d472c7411a7e6e1229017ff`
  (committer 2026-12-12T00:52:59Z): `git log --since=2026-12-10T00:00:00Z` =
  494 commits, 107 clusters at a 120 s break, 33 waves with >=5 lands.
  Author equals committer on 491 of 494 (the same 3 exceptions the
  predecessor named, none in any wave tabled here). Freeze times: fill23
  predecessor froze at 2026-12-11T03:00Z; the throughput-ceiling update froze
  at 2026-12-11T06:15:32Z (HEAD `f47f84c`); this replay freezes at
  2026-12-12T00:52:59Z. Hub note times are not in this clone: the 05:18 hub
  window and git49's 05:19:19Z hub time below are this brief's and the
  predecessors' values, kept on the hub/brief clock and never subtracted into
  git gap arithmetic except as labelled matched lags.
- **PLAN:** (1) stand-down check: no file at this slug in the clone (122
  entries in `studies/` checked 2026-12-12), so write it; (2) read the two
  git49 throughput predecessors carried in `tests/`; (3) replay to HEAD,
  extend the wave table 21 -> 33 waves, reconcile 20/74 s and the git49
  commit `bc7d40f459c5d494f7f35537d399da88179517b1` (verified by
  `git rev-parse` 2026-12-12; the brief's first variant `bc7d46f459c5` is
  not a revision in this clone); (4) rank capacity rules, first rule first;
  (5) run the brief CHECK, the freshness tool, and the full suite.
- **DONE-10/10:** Only this one studies file added (`git status` clean apart
  from it); brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` on this file
  returns >=5; evidence tables carry hub and git clocks separately with
  freeze times stated; ranked conclusion with the first rule named; freshness
  tool exits 0 with no STALE line; whole suite green.

## Question

The predecessor update (freeze 2026-12-11T06:15:32Z) reconciled the 05:18Z hub
wave (20 in 74 s = 16.22/min hub-side) against a 441 s git cluster (2.72/min)
and left the git ceiling at 10.00 lands/min. This brief asks for the update
with that wave included and for git49's own fill23 landing staged inside it:
does the distribution move once the replay runs past 06:15:32Z, and what
should a leader quote for a drain now?

## Prior work read (cite, do not duplicate)

- **Throughput ceiling update, git49** (`tests/test_throughput_ceiling_update_1210.py`,
  2026-12-11): direct predecessor, freeze 2026-12-11T06:15:32Z, 342 commits,
  21 waves >=5, max 10.00/min (22/132 s at 2026-12-10T20:37:11Z), median
  3.55; matched the 05:18 hub wave to the 2026-12-11T05:08:48Z git cluster
  (n=20, span 441 s, median gap 18 s, 2.72/min). This study extends that
  replay; it re-derives the same 05:08 cluster independently below and
  changes one verdict (the single ceiling number, Finding 1).
- **Lander throughput ceiling, fill23, git49** (`tests/test_lander_throughput_ceiling_1210.py`,
  2026-12-11): freeze 2026-12-11T03:00Z, 262 commits, 15 waves, same 10.00/min
  ceiling. Its landed commit is git49's fill23 row staged below.
- **Drain-20 composition** (`tests/test_drain20_composition_1210.py`, 2026-12-11):
  hub window 2026-12-11 05:18:17-05:19:31Z (20 lands) vs git span 441 s;
  it listed git49's hub time as unknown at its freeze. This brief now
  supplies 05:19:19Z (brief clock); the git side is verified here from the
  clone, the hub side remains brief-sourced.
- **Lander wave batching** (`studies/lander-wave-batching-1210.md`, 2026-12-11)
  and **ready-to-landed latency** (`studies/ready-to-landed-latency-1210.md`,
  2026-12-10): saturated median-gap floor ~6-6.5 s in their eras; this replay
  re-measures the floor after 2026-12-11T11:29:26Z.

## Method

One replay in this clone, reproducible as:

```
git log --since=2026-12-10T00:00:00Z --format='%cI%x1f%h%x1f%aI%x1f%s'
```

Freeze = HEAD `bdd9f42ca9941f019d472c7411a7e6e1229017ff`, committer
2026-12-12T00:52:59Z. A **cluster** (wave) is a maximal run whose successive
committer gaps are all <=120 s (the predecessors' break, kept so replays
join). Lands/min = n/span, span = last minus first committer time in the
cluster. Hub times are not in this clone; hub windows are reconciled against
matched git clusters by count, order and evidence hashes, and matched lags
(hub minus git) are reported as a separate labelled column, never folded
into gap arithmetic. Limit, stated once: per-row hub lags exist only where
the brief or a predecessor names the seat's hub LANDED time.

## Evidence: the 05:18 wave and git49's own fill23 landing inside it

| Clock | Item | Value | Source |
|---|---|---|---|
| hub (brief) | wave window | 2026-12-11 05:18:17-05:19:31Z, span 74 s, 16.22/min | this brief; predecessor update 2026-12-11 |
| git (replay) | matched cluster | starts 2026-12-11T05:08:48Z (`bdc8aaa`), n=20, span 441 s, median gap 18 s, max gap 64 s, 2.72/min, ends 05:16:09Z (`b45d214`) | this replay, HEAD `bdd9f42` 2026-12-12T00:52:59Z |
| git (window) | most lands in any 74 s committer window, whole replay | 14 (2026-12-10T20:37:21Z window) | this replay |

Compression: hub span 74 s over git span 441 s is a ~6x squeeze. The
predecessor measured matched hub lags on this wave shrinking from +473 s
(git11 `5a93973`) to +202 s (git50 `b45d214`): notes batched, not service at
16.22/min. The compression verdict is unchanged by the extension.

**git49 stage context (fill23 row `t_261211024626ce0497`).** Evidence hash:
the brief's first variant `bc7d46f459c5` resolves to no revision in this
clone (checked 2026-12-12); the reader's `bc7d40f459c5` resolves to full sha
`bc7d40f459c5d494f7f35537d399da88179517b1`, subject "SL-GOAL study lander
throughput ceiling [fill23] (burst agent git49, row t_261211024626ce0497)".

| Stage (git clock unless marked) | Time / value | Source |
|---|---|---|
| cluster start | 2026-12-11T05:08:48Z (`bdc8aaa`, position 1/20) | this replay |
| git49 commit `bc7d40f` | 2026-12-11T05:15:23Z, position 17/20, gap from previous land 8 s, gap to next land 25 s | this replay, `git log` 2026-12-12 |
| elapsed in cluster at git49 | 395 s after cluster start; 46 s before cluster end (05:16:09Z, `b45d214`) | derived from the two rows above |
| previous land | git36 `1bf7c05` at 05:15:15Z (position 16/20) | this replay |
| next land | git38 `a32a318` at 05:15:48Z (position 18/20) | this replay |
| git49 hub LANDED (brief clock) | 2026-12-11T05:19:19Z; matched lag +236 s | this brief (hub/brief clock, not in clone) |
| neighbour lags (predecessor, hub clock) | git36 +240 s (hub 05:19:15Z), git38 +217 s (hub 05:19:25Z) | throughput-ceiling update, 2026-12-11 |

The brief-sourced lag (+236 s) sits between its git neighbours' lags
(+240 s, +217 s) in the same shrinking sequence, so the brief's hub time is
consistent with the wave's lag pattern; consistency is not verification —
the hub side is still only brief-sourced, and the earlier drain-20 study
(2026-12-11) recorded git49's hub time as unknown at its freeze. Git-side,
git49 landed 17th of 20 through an 8 s gap in a supply-bound wave (median
gap 18 s): its position measures seat completion order inside the drain,
not lander service.

## Evidence: lands/min distribution extended to 2026-12-12T00:52:59Z

Replay: 494 commits, 107 clusters, 33 waves with >=5 lands. The first 21
rows reproduce the predecessor table (freeze 2026-12-11T06:15:32Z); the
last 12 are new. Times UTC.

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
| 2026-12-11T11:29:26Z | 17 | 221 | 9 | 37 | 4.62 |
| 2026-12-11T11:44:56Z | 25 | 167 | 5 | 36 | 8.98 |
| 2026-12-11T12:30:04Z | 13 | 60 | 4 | 13 | 13.00 |
| 2026-12-11T12:44:53Z | 9 | 33 | 4 | 7 | 16.36 |
| 2026-12-11T13:14:52Z | 5 | 25 | 6 | 9 | 12.00 |
| 2026-12-11T14:30:04Z | 7 | 17 | 3 | 4 | 24.71 |
| 2026-12-11T16:29:56Z | 7 | 9 | 1.5 | 2 | 46.67 |
| 2026-12-11T17:30:02Z | 8 | 17 | 2 | 4 | 28.24 |
| 2026-12-11T19:30:11Z | 9 | 24 | 2.5 | 7 | 22.50 |
| 2026-12-11T20:30:10Z | 9 | 17 | 2 | 3 | 31.76 |
| 2026-12-11T21:30:18Z | 5 | 24 | 5 | 10 | 12.50 |
| 2026-12-11T21:45:11Z | 5 | 10 | 2 | 4 | 30.00 |

Distribution over all 33 waves: min 0.85, first quartile 2.56 (exclusive
method), median 5.26, third quartile 12.75, max 46.67, mean 10.26. Split by
era: the predecessor's 21 waves (<=2026-12-11T06:15:32Z) keep median 3.55,
max 10.00; the 12 new waves (>=2026-12-11T11:29:26Z) have median rate
19.43/min and median-of-median-gaps 3.5 s. Between the eras there is one
commit gap of 18,834 s (5 h 13 m 54 s): the next commit after the
predecessor freeze commit `f47f84c` (2026-12-11T06:15:32Z) is the
11:29:26Z cluster — no lands at all in between to interpolate over.

Depth is what changed the headline. Restricted to deep waves the ceiling
does not move:

| Subset | Waves | Max lands/min | Where | Min median gap |
|---|---|---|---|---|
| n>=20 | 6 | 10.00 | 2026-12-10T20:37:11Z (22/132 s) | 5.0 s (2026-12-11T11:44:56Z, 25/167 s = 8.98/min) |
| n>=15 | 10 | 10.00 | 2026-12-10T20:37:11Z | 5.0 s |
| n>=10 | 15 | 13.00 | 2026-12-11T12:30:04Z (13/60 s) | 4.0 s |
| n>=5 | 33 | 46.67 | 2026-12-11T16:29:56Z (7/9 s) | 1.5 s |

Sliding-window maxima on the same replay barely move, because the fast new
clusters are shallow: most in any 60 s window 13 (was 12; window starting
2026-12-11T12:30:04Z), any 66 s window 13 (was 12), any 74 s window still
14, any 90 s window 16, any 107 s window 18, any 132 s window 22, any
151 s window 23, any 164 s window 25 — all unchanged except the two noted.
Hour scale unchanged: most in any sliding 60 min is still 56 lands
(2026-12-10T20:16:49Z-21:09:23Z, 0.93/min sustained); busiest clock hours
are now 2026-12-11T02 (53), 2026-12-11T05 (46), 2026-12-11T11 (43).

Composition of the new era (counted from subjects in this replay): the
2026-12-11T11:44:56Z wave is 25 SL-GOAL studies; from 12:30:04Z the waves
are dominated by SL-PLAN rounds and SL-* lands starting near :30/:45 marks
(12:30:04Z, 12:44:53Z, 13:14:52Z, 14:30:04Z, 16:29:56Z, 17:30:02Z,
19:30:11Z, 20:30:10Z, 21:30:18Z, 21:45:11Z). Cause is not in the clone:
`superleader/landing_process.py` `process_queue` (:973, read 2026-12-12)
is still the one-row-at-a-time sequential loop the predecessor cited, and
its last touch in this window is 2026-12-10T14:55:59Z (`07cb77c`), before
both predecessors froze. Ranked hypotheses, labelled as hypotheses:
(1) scheduled batch passes land pre-ready queues quickly at quarter-hour
marks (fits the start times and 1.5-4 s median gaps); (2) a faster landing
host/process (no code evidence in this clone). Neither is asserted.

## Sources

Every row carries a date; age class uses this file's thresholds.

| # | Source | Date | URL / identifier | Age class |
|---|---|---|---|---|
| 1 | tool: this clone git log committer replay, HEAD `bdd9f42ca9941f019d472c7411a7e6e1229017ff` (494 commits, 2026-12-10T00:00Z-2026-12-12T00:52:59Z) | 2026-12-12 | git log --format=%cI (local) | tool, within 60d |
| 2 | tool: this row's brief, fill27 (05:18 hub window; git49 hub LANDED 05:19:19Z; evidence hash correction) | 2026-12-12 | row t_26121200460082ac25 (hub) | tool, within 60d |
| 3 | method: throughput ceiling update study as READY-PATCH (freeze 2026-12-11T06:15:32Z; 21 waves; hub lags +473 s to +202 s) | 2026-12-11 | tests/test_throughput_ceiling_update_1210.py (local) | method, within 2y |
| 4 | method: lander throughput ceiling fill23 study as READY-PATCH (freeze 2026-12-11T03:00Z; 15 waves; 10.00/min) | 2026-12-11 | tests/test_lander_throughput_ceiling_1210.py (local) | method, within 2y |
| 5 | method: drain-20 composition study (hub 05:18:17-05:19:31Z vs git span 441 s; git49 hub time unknown at its freeze) | 2026-12-11 | tests/test_drain20_composition_1210.py (local) | method, within 2y |
| 6 | tool: this repo landing pass, one sequential snapshot loop (`process_queue` :973; last touch 2026-12-10T14:55:59Z `07cb77c`) | 2026-12-12 | superleader/landing_process.py:973 (local) | tool, within 60d |
| 7 | method: lander wave batching study (saturated floor ~6-6.5 s in its era) | 2026-12-11 | studies/lander-wave-batching-1210.md (local) | method, within 2y |
| 8 | method: ready-to-landed latency study (hub aggregates; wait bounds) | 2026-12-10 | studies/ready-to-landed-latency-1210.md (local) | method, within 2y |

In-threshold dated sources: 8 (tool 3, method 5).

Proven math (flagged, any age, kept out of the table): Little's law (during
a landless interval the backlog grows, then drains at the service rate) —
the mechanism behind the 5 h 13 m 54 s hole followed by shallow fast
batches.

## Findings: what the 05:18 wave and the extension change, ranked

1. **A lands/min figure without its depth n is now meaningless.** The
   single ceiling "~10/min" held at the predecessor freeze only because
   every fast wave then was deep. Extended to 2026-12-12T00:52:59Z, n>=5
   waves reach 46.67/min (7 lands in 9 s at 2026-12-11T16:29:56Z) while
   n>=20 waves still never exceed 10.00/min. The rate is a batch-size
   artefact first and a service measure second.
2. **The 05:18 wave itself is unchanged and still supply-bound.** 20 lands
   in 441 s git-side (2.72/min, median gap 18 s) under a 74 s hub span;
   no 74 s committer window in 494 commits holds more than 14 lands.
   git49's own land (17th of 20, 8 s gap, +236 s brief-sourced hub lag)
   sits mid-sequence in the shrinking-lag pattern.
3. **Hour throughput did not move.** The best sliding hour is still the
   predecessor's 56 lands (2026-12-10T20:16:49Z-21:09:23Z). Fast shallow
   batches raised instantaneous n/span, not sustained lands/hour: depth
   and wave frequency still bind the hour.
4. **The saturated gap floor fell in the new era, for shallow batches.**
   Median gaps of 1.5-5 s appear from 2026-12-11T11:29:26Z onward (vs the
   ~6-6.5 s floor of the 2026-12-11 studies); at n>=15 the smallest median
   gap is 5.0 s (the 25-land 11:44:56Z wave at 8.98/min). Whether this is
   scheduled batch passes or a faster host is not evidenced in the clone
   (`landing_process.py` unchanged since 2026-12-10T14:55:59Z) — measure
   the mechanism before quoting the floor as lander capacity.
5. **There is a 5 h 13 m 54 s measurement hole** between the predecessor
   freeze (2026-12-11T06:15:32Z) and the next commit (11:29:26Z). Nothing
   about the ceiling, floor or cadence can be interpolated across it.

## Ranked capacity rules for the leader (first = do first)

1. **Always quote (n, span, clock) together; budget deep drains at the
   n>=20 ceiling.** ~10 lands/min git-side and ~6 s per land only when a
   wave is both saturated and deep; a 20-row backlog landed in 441 s on
   2026-12-11 (05:08:48Z cluster) because supply, not service, bound it.
   Never quote a shallow batch's n/span (46.67/min at n=7) or a hub span
   (20 in 74 s) as throughput.
2. **Quote both clocks with the matched lag range.** Hub window, git
   cluster span and lag range separately (05:18 wave: +202 s to +473 s
   measured by the predecessor; git49 +236 s brief-sourced at position
   17/20). A single-clock maximum must not be filed as a rate.
3. **Raise hour throughput by wave frequency and READY depth, not by
   chasing per-land gaps.** Sustained ceiling observed: 56 lands in any
   sliding hour (2026-12-10); the new fast batches did not beat it.
4. **Measure the new batch mechanism before budgeting from it.** Scheduled
   quarter-hour-ish passes with 1.5-4 s median gaps (from
   2026-12-11T12:30:04Z) are observed; their cause is not in this clone.
   Add enqueue timestamps to the landing queue record (the inherited
   first builder step from the fill23 predecessor) so wait vs service is
   measurable per row, shallow or deep.
5. **Refutation watch:** a future n>=20 wave above 10.00/min git-side, a
   74 s committer window holding >14 lands, or a sliding hour above 56
   lands refutes this update — re-measure before quoting it. No wave in
   this replay (494 commits to 2026-12-12T00:52:59Z) does.

## What would refute this study

Any replay of the same clone with the same 120 s break that (a) places
`bc7d40f459c5d494f7f35537d399da88179517b1` outside the
2026-12-11T05:08:48Z cluster, (b) finds >14 lands in any 74 s committer
window ending before 2026-12-12T00:52:59Z, or (c) finds an n>=20 wave
above 10.00/min in the same window.

## Check

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/throughput-1818-update-1210.md`
- Freshness: `python3 tools/study_freshness_check.py studies/throughput-1818-update-1210.md`
- Suite: `python3 -m pytest -q` (whole suite, not only this file's checks).

## FILES
studies/throughput-1818-update-1210.md (new)
