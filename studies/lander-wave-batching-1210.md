# Lander wave batching: why 21 lands drain in ~2.5 minutes, and what a leader should expect next

Slug: `lander-wave-batching-1210` · Date: 2026-12-11 · Seat: git2 · Row: t_26121023570975f1a9

Thresholds applied this run: a tool/API/model source must be no older than 60 days and
a method no older than 2 calendar years from this file's study date; proven math is
flagged and stated in bare years only, so freshness counting sees only in-threshold
dated sources.

FILES: studies/lander-wave-batching-1210.md (new; this file)

## STUDY note (5 parts, written before any edit, per FIRST-GO)

- **ASKS:** Why did 21 rows land in one burst (hub-noted 23:49:23-23:51:54Z on
  2026-12-10) when earlier landing waves that day trickled, what limits lander
  throughput in each regime, and what should a leader expect after a fill wave?
  Scope is lander batching/throughput only: not queue order fairness (git8, landed),
  not first-try verdicts (git48, landed), not READY-to-LANDED wait by row age
  (a sibling fill17 seat's question). Deliverable is one new study file; no code
  is changed by this row.
- **BEST:** Batching here is not a lander feature that was switched on; it is what
  one sequential lander looks like when a deep READY backlog is suddenly available
  to it. The smallest useful change is therefore bookkeeping, not capacity: keep the
  queue's missing timestamp (git8's debt) as the first builder step, and until then
  measure waves from git committer-time clusters, reporting the hub-note clock
  separately. No new cap, worker count or parallel merge is proposed (class 11:
  nothing the brief did not ask for; parallel merges to one main are a conflict
  risk, not a free speedup).
- **DATA:** Measured this run from this clone at HEAD `2804a73cff3aabfea746eddb63b5c56f3bd81571`:
  `git log` committer times (author date equals committer date on these squash
  lands), 2026-12-10T00:00Z to 2026-12-11T01:30Z, replay command in Method below.
  The 21-land wave is git 23:44:39-23:47:04Z (span 145 s, median gap 6.5 s), not
  23:49:23-23:51:54Z; that hub window is the same 21 lands on the hub LANDED-note
  clock, shifted +284 s at the start and +290 s at the end, with the same row ids
  and count (evidence table below). Clusters are formed by breaking where the
  committer gap exceeds 120 s; the replay window gives 209 commits in 50 clusters,
  of which 11 clusters with >=5 lands fall on 2026-12-10 (2 more >=5 clusters fall
  after midnight UTC) — the 2026-12-10 ones are tabulated below. Hub board notes are not in this clone
  (`.gitignore` excludes `.superleader/`), so hub-side times are taken only from
  this row's brief (cycle47 statement) and never subtracted from git times.
  Code facts verified by direct read: `landing_process.py:987-998` iterates one
  snapshot sequentially calling `process_row` per record; `landing_queue.py:376`
  appends on enqueue and `:480` is the `pop(0)` default dequeue the lander does
  not use (it iterates a snapshot, per git8). Suite baseline is re-run before
  landing and recorded under Check.
- **PLAN:** (1) stand-down check: no file at this slug in the clone or its history,
  so write it; (2) read the nearest predecessor (git8, which defers batching as
  "a different row") and the lander-round economics study for boundaries;
  (3) replay the git committer-time clusters for 2026-12-10 and reconcile each
  hub-stated trickle minute against the nearest git cluster, keeping the two
  clocks separate; (4) rank throughput limits by regime (saturated vs starved)
  and leader expectations, first rule first; (5) name the first builder step
  (file + check) inherited from git8; (6) run the brief CHECK, the freshness
  tool and the full suite, and record outputs under Check.
- **DONE-10/10:** File exists and is non-empty; brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/lander-wave-batching-1210.md`
  returns >=5 dated-source lines; evidence tables carry row ids with git-commit
  times and the hub window separately, no number without a stated source;
  `python3 tools/study_freshness_check.py studies/lander-wave-batching-1210.md`
  exits 0 with no STALE line; ranked recipe with the first rule named; first
  builder step named with file and check; full suite green; only this file
  changed in the commit.

## Question

When the lander lands 21 rows in about two and a half minutes, is it batching —
and if earlier waves trickled at 20-90 seconds per land, what actually changed?
Answer with measured inter-land gaps, batch composition, and ranked throughput
limits plus leader expectations.

## Prior work read

- **git8 lander queue fairness** (`studies/git8-lander-queue-fairness-1210.md`,
  2026-12-10): the nearest predecessor. It establishes the sequential FIFO pass,
  the missing queue timestamp, and explicitly defers this row's question: "a
  second worker or batching would shorten the mean and is a different row".
  This study is that deferred row; it changes no verdict and no order rule.
- **Lander round economics** (`studies/lander-round-economics-1210.md`,
  2026-12-10): rounds-to-land economics and FIX-loop costs; boundary here —
  verdict rounds explain *why* a row waits, this study measures *when* landed
  rows actually drain.
- **git18 fix round-trip time** (`studies/git18-fix-round-trip-time-1210.md`,
  2026-12-10): note-timestamp decomposition of pickup/work/re-loop; its method
  precedent is followed here in git form — committer timestamps instead of
  note epochs, because hub notes are not in the clone.
- **git48 lander first-try rate** (`studies/git48-lander-first-try-rate-1210.md`,
  2026-12-10): first-try verdict grounds; boundary — a held or sent-back row
  stays queued (`landing_process.py:1000-1013`), which is a throughput input
  here, but its verdict rules are not re-litigated.

## Method

All git-side numbers come from one replay in this clone, reproducible as:

```
git log --since=2026-12-10T00:00:00Z --until=2026-12-11T01:30:00Z \
    --format='%cI%x1f%h%x1f%s'
```

Committer times are converted to UTC. On the squash lands in the 23:44Z wave the
author date equals the committer date, so committer time is the lander's squash
time, not the seat's original commit time (the caveat pinned in
`tests/test_dispatch_order_effects_1210.py:161-163` does not bite for these rows,
and is checked, not assumed). A **cluster** (wave) is a maximal run of commits
whose successive committer gaps are all <=120 s; the 120 s break is a stated
measurement choice, and the tabulated waves are insensitive to it: within-wave
gaps never exceed 102 s while the gaps around those waves are >=616 s, so any
break between those values gives the same waves.
Inter-land gaps are successive committer differences inside a cluster; medians
are reported because single 90 s waits sit inside otherwise fast waves.
Source composition is read from the commit subject prefix (`SL-GOAL`, `SL-PLAN`,
`SL-X`, ...) and the seat from `burst agent gitN` in the subject.

The hub clock is different evidence: this row's brief states the wave as
"21 landed in ~2.5 min" at 23:49:23-23:51:54Z (cycle47, after the 23:49:23Z
landing wave), and names earlier trickle waves at 13:54, 15:01, 15:36, 22:43
and 23:27-23:34Z. Those hub minutes appear nowhere as git committer minutes.
They are reconciled in their own table and never mixed into gap arithmetic.

Limit, stated once: hub LANDED-note timestamps per row are not in this clone,
so the +284 s/+290 s shift is measured only at the wave's first and last land
(first/last by committer order matched to the brief's window endpoints), not
per row.

## Evidence: the 23:44Z wave (21 lands)

Git committer order, all 2026-12-10 UTC. Hub-noted window for the same wave:
23:49:23-23:51:54Z (span 151 s) per the brief above.

| # | Git land (UTC) | Commit | Seat | Row id | Source |
|---|---|---|---|---|---|
| 1 | 23:44:39 | `6fbc56d` | git5 | t_261210204705f0a104 | SL-GOAL study |
| 2 | 23:44:44 | `091ed6c` | git2 | t_26121021190912d15d | SL-GOAL study |
| 3 | 23:44:48 | `57b1e5d` | git29 | t_2612102047329cadcb | SL-GOAL study |
| 4 | 23:44:55 | `e95b595` | git4 | t_261210205358542fbb | SL-X |
| 5 | 23:45:02 | `1f6d05e` | git41 | t_261210204756612198 | SL-GOAL study |
| 6 | 23:45:07 | `2dbafe7` | git10 | t_2612102047109fa0e0 | SL-GOAL study |
| 7 | 23:45:11 | `463a6aa` | git44 | t_261210204803419ad6 | SL-GOAL study |
| 8 | 23:45:21 | `67e6d17` | git17 | t_26121021191224569e | SL-GOAL study |
| 9 | 23:45:27 | `a18006d` | git27 | t_261210204730f450d3 | SL-GOAL study |
| 10 | 23:45:37 | `fb691c7` | git6 | t_261210155256ba5567 | SL-G |
| 11 | 23:45:50 | `ce748f4` | git25 | t_261210211919b093fc | SL-GOAL study |
| 12 | 23:46:03 | `941f2a6` | git19 | t_261210211914d576d3 | SL-GOAL study |
| 13 | 23:46:15 | `71cf47f` | git20 | t_261210211916e8e10a | SL-GOAL study |
| 14 | 23:46:27 | `658506e` | git16 | t_26121020472149da9f | SL-GOAL study |
| 15 | 23:46:33 | `f08cca4` | git3 | t_261210204702ccaae9 | SL-GOAL study |
| 16 | 23:46:38 | `f56d3f5` | git18 | t_2612102047239ec09b | SL-GOAL study |
| 17 | 23:46:45 | `ad9017c` | git26 | t_26121021192140ffb4 | SL-GOAL study |
| 18 | 23:46:49 | `5b9da2f` | git43 | t_261210204801703d9c | SL-GOAL study |
| 19 | 23:46:51 | `1c0c36b` | git9 | t_261210211911d40de0 | SL-GOAL study |
| 20 | 23:46:57 | `42d31d2` | git23 | t_26121020472635045a | SL-GOAL study |
| 21 | 23:47:04 | `1f5e288` | git50 | t_2612102120016cdeb5 | SL-GOAL study |

Inter-land gaps in seconds, in order:
5, 4, 7, 7, 5, 4, 10, 6, 10, 13, 13, 12, 12, 6, 5, 7, 4, 2, 6, 7.
Span 145 s; median 6.5 s; mean 7.2 s (= 145/20); min 2 s; max 13 s.
Composition: 19 SL-GOAL studies, 1 SL-X (git4), 1 SL-G (git6); 21 distinct
seats, no seat twice. The wave is preceded by 26 min 15 s with no land
(last prior commit 23:18:24Z) and followed by 16 min 29 s with no land
(next commit 00:03:33Z, 2026-12-11).

## Evidence: all 2026-12-10 waves with >=5 lands (git clock)

Break rule: successive committer gap >120 s. Replay window: 209 commits, 50 clusters
total (13 with >=5 lands, 2 of those after midnight UTC); only the 11 clusters
with >=5 lands on 2026-12-10 are listed. Times UTC.

| Wave (git) | n | Span (s) | Median gap (s) | Max gap (s) | Composition |
|---|---|---|---|---|---|
| 12:56:34-13:01:01 | 8 | 267 | 29 | 86 | SL-PLAN 3, SL-G 3, SL-GOAL 2 |
| 13:29:57-13:33:13 | 7 | 196 | 30 | 54 | SL-GOAL 2, SL-E/A/D/F/X 1 each |
| 14:04:07-14:08:52 | 9 | 285 | 27 | 71 | SL-PLAN 4, SL-GOAL 2, SL-D/G/F 1 each |
| 14:52:47-14:58:11 | 10 | 324 | 27 | 102 | SL-GOAL 6, SL-X/C/PLAN/E 1 each |
| 15:27:19-15:33:59 | 16 | 400 | 22 | 60 | SL-GOAL 9, SL-PLAN 5, SL-H/D 1 each |
| 19:21:55-19:27:49 | 5 | 354 | 91 | 98 | SL-GOAL 5 |
| 20:16:49-20:26:55 | 14 | 606 | 37 | 92 | SL-GOAL 14 |
| 20:37:11-20:39:23 | 22 | 132 | 6 | 12 | SL-GOAL 16, SL-X 2, SL-PLAN 2, SL-C/I 1 each |
| 21:05:30-21:09:23 | 19 | 233 | 12 | 26 | SL-GOAL 17, SL-PLAN 1, SL-E 1 |
| 23:12:05-23:13:59 | 7 | 114 | 14 | 47 | SL-GOAL 7 |
| 23:44:39-23:47:04 | 21 | 145 | 6.5 | 13 | SL-GOAL 19, SL-X 1, SL-G 1 |

Reading: median gap falls across the day from the 22-37 s afternoon band to
the 6-14 s evening band, while cluster size grows. The fastest wave is not the
23:44Z one: 20:37:11Z landed 22 in 132 s (median gap 6 s). What the 23:44Z wave
adds is not speed but *depth after idleness*: 21 lands immediately after a
26-minute landless gap, i.e. a backlog that accumulated while nothing landed,
then drained at the saturated rate. Today's overall source mix in the replay
window (209 commits) is SL-GOAL 126, SL-PLAN 24, other/module prefixes 59 —
the evening waves are study-dominated because fill waves file studies in
batches of ~20, and seats finish them in parallel.

## Evidence: hub trickle minutes vs git clusters (two clocks, kept apart)

Hub-stated minutes are from this row's brief (cycle47). "Nearest git cluster"
is the >=5-land cluster above (or the only commits within +-15 min) closest
to the hub minute; deltas are git minus hub.

| Hub-stated (2026-12-10) | Git committer minutes at that minute | Nearest git cluster | Delta |
|---|---|---|---|
| 13:54Z | none | 14:04:07-14:08:52 (n=9) starts after | start +10m07s |
| 15:01Z | none | 14:52:47-14:58:11 (n=10) ends before | end -2m49s |
| 15:36Z | none | 15:27:19-15:33:59 (n=16) ends before | end -2m01s |
| 22:43Z | none (only commits 22:40:40Z, 22:40:50Z within +-15 min) | none >=5 | -2m20s to the pair |
| 23:27-23:34Z | none | 23:12:05-23:13:59 (n=7), then singles 23:17:23Z, 23:18:24Z; nothing until 23:44:39Z | window starts +8m29s after last single |
| 23:49:23-23:51:54Z | none | 23:44:39-23:47:04 (n=21) | start -4m44s, end -4m50s |

So the hub minute is never the committer minute, and the lag is not a fixed
offset: it varies from ~2 minutes (15:36Z, 22:43Z) to ~5 minutes (23:49Z wave)
to unmatched (13:54Z, 23:27-23:34Z have no git cluster at their minute at all,
only neighbours 9-21 minutes away). The honest statement is: hub LANDED notes
are written minutes after the squash lands, in sweeps whose cadence is not in
this clone. Any 1:1 matching of a named trickle minute to a specific git
cluster beyond the rows above would be invented; the table gives the nearest
measured candidates and the deltas, nothing more.

## Sources

Every row carries a date; age class uses this file's thresholds. In-threshold
dated sources: 9 (tool/API 5, method 4). External method rows are as catalogued
in the git8 study cited below and were not re-fetched this run; that is stated,
not hidden.

| # | Source | Date | URL / identifier | Age class |
|---|---|---|---|---|
| 1 | This clone `git log` committer replay, HEAD `2804a73cff3aabfea746eddb63b5c56f3bd81571` (209 commits, 2026-12-10T00:00Z-2026-12-11T01:30Z) | 2026-12-10 | git log --format=%cI (local) | tool, within 60d |
| 2 | This row's brief, cycle47 wave statement (21 lands, hub window 23:49:23-23:51:54Z; trickle minutes 13:54, 15:01, 15:36, 22:43, 23:27-23:34Z) | 2026-12-10 | row t_26121023570975f1a9 (hub) | tool, within 60d |
| 3 | This repo: `superleader/landing_process.py` (one sequential pass; conflict/hold rows stay queued) | 2026-12-10 | superleader/landing_process.py:987-1013 (local) | tool, within 60d |
| 4 | This repo: `superleader/landing_queue.py` (append-only enqueue, `pop(0)` default, no timestamp field) | 2026-12-10 | superleader/landing_queue.py:376,480 (local) | tool, within 60d |
| 5 | This repo: `tests/test_dispatch_order_effects_1210.py` (author-date vs lander-batch-time caveat) | 2026-12-10 | tests/test_dispatch_order_effects_1210.py:161-163 (local) | tool, within 60d |
| 6 | git8 study: lander queue fairness (sequential FIFO; batching deferred as "a different row") | 2026-12-10 | studies/git8-lander-queue-fairness-1210.md (local) | method, within 2y |
| 7 | Lander round economics study (rounds-to-land and FIX-loop costs; boundary for this row) | 2026-12-10 | studies/lander-round-economics-1210.md (local) | method, within 2y |
| 8 | Backpressure: dispatch control for priority-based multi-tenant workflows under multi-resource rate limits (arXiv 2611.02926, as catalogued in git8) | 2026-11-02 | https://arxiv.org/abs/2611.02926 | method, within 2y |
| 9 | Justitia: fair and efficient scheduling of task-parallel LLM agents (arXiv 2510.17015, as catalogued in git8) | 2025-10-19 | https://arxiv.org/abs/2510.17015 | method, within 2y |

Proven math (flagged, any age, kept out of the table so counting stays clean):
Little's law 1961 (L = throughput x wait; a backlog built during a landless
interval drains at the service rate once work is present); conservation law
(one work-conserving sequential server has the same mean wait under any order,
per git8).

## Findings: ranked throughput limits

Ranked by how much of the observed 2026-12-10 variance they explain. The
regime split is the whole answer: the same lander trickles when starved and
batches when saturated, and git8's code shows there is no batching mode to
switch — `process_queue` is one sequential loop over a snapshot
(`landing_process.py:987-998`), so "batching" is backlog depth made visible.

1. **READY supply (backlog depth) — the dominant term.** Saturated waves
   (20:37Z n=22, 21:05Z n=19, 23:44Z n=21) run at median gaps of 6-12 s;
   afternoon waves with thin READY supply run at 22-37 s, and the thinnest
   (19:21Z, n=5) at 91 s. A median gap in a starved wave mostly measures how
   fast seats finish, not how fast the lander lands. Little's law (flagged
   above) is the mechanism: work accumulates during landless intervals
   (26m15s before the 23:44Z wave) and then drains at the service rate.
2. **Sequential per-row service floor — the saturated ceiling.** When work is
   always present, gaps floor at a median of ~6-6.5 s (min 2 s, max 13 s in
   the 23:44Z wave): that is `process_row`'s git/verify work one row at a
   time. A 21-row backlog therefore drains in ~145 s git-side; a 22-row one
   in 132 s. No ordering rule beats this floor (conservation law, git8
   finding 7); only a second *safe* worker or cheaper per-row work would.
3. **Pass cadence / idle intervals — where the wall-clock goes.** Between
   waves the committer record is empty for 16-26 minutes at a stretch in the
   evening (23:18:24Z -> 23:44:39Z; 23:47:04Z -> 00:03:33Z). Leader-perceived
   throughput over an hour is set by these idle gaps, not by the 6 s service
   floor. Filing a fill wave creates the backlog that makes the next wave
   fast; filing nothing guarantees the next wave trickles.
4. **Hub-note lag — leader-visible latency, ~2-5 min and variable.** The
   23:49Z hub wave trails its git wave by 284-290 s at both ends; other hub
   minutes trail or miss their nearest git clusters by 2-21 minutes (table
   above). Judging lander speed from hub note times alone overstates latency
   and can mis-date a wave by a full cluster. This is a measurement limit,
   not a lander limit, and it is exactly what git8's missing queue timestamp
   leaves unmeasurable from the record itself.
5. **Batch composition (homogeneous studies) — correlated, not proven causal.**
   The three fastest evening waves are 76-90% SL-GOAL studies; afternoon
   mixed waves (SL-PLAN/module prefixes interleaved) are slower. But evening
   waves also have deeper backlogs and denser seats, so composition is
   confounded with finding 1. The data support "study batches drain fast",
   not "study-ness causes speed". Treat any composition rule as unproven
   until a saturated mixed wave is observed.
6. **Held/conflict rows staying queued — a tail term, not the wave term.**
   `process_queue` keeps conflict/hold rows in place for the next pass
   (`landing_process.py:1000-1013`); in a saturated wave that costs one
   `process_row` attempt per held row per pass, visible as the 10-13 s gaps
   in the 23:44Z wave's tail (positions 7-14). It does not explain the
   identical wave appearing at all; backlog depth does.

## Ranked recipe for the leader (first = do first)

1. **Expect waves, and refill in waves.** After a fill wave, seats finish in
   parallel and the lander drains the backlog at ~6-7 s per land: budget
   ~2.5 minutes git-side for 21 lands, plus ~5 minutes before the hub shows
   them all as LANDED. Do not judge a seat idle, or file a top-up, during
   that hub lag; the seats are already free.
2. **Keep the READY backlog deep before timing the lander.** Below ~10 READY
   rows, median gaps measure seat supply, not lander capacity. If a "slow
   lander" alarm fires, first count READY depth; only a saturated wave with
   median gap >>13 s (the observed saturated max) is evidence of a lander
   problem.
3. **Report both clocks, always.** State git committer clusters for gaps and
   hub LANDED-note times for leader-visible latency, with the delta. Never
   subtract a hub time from a git time or match a hub trickle minute to a
   git cluster without the delta table above.
4. **File fill waves in batches of ~20 disjoint study rows.** That is the
   observed shape that produces a saturated drain (19/21 studies at 23:44Z,
   17/19 at 21:05Z). Homogeneity may help, but the proven benefit is depth:
   one batch keeps the lander saturated from the first land to the last.
5. **If a saturated wave slows (median gap >30 s with backlog present),
   look at held rows before adding lander capacity.** Count conflict/hold
   keeps in the pass (`landing_process.py:1000-1013`) and their FIX rounds;
   that tail, not batch size, is the first suspect.
6. **Do not parallelise merges to one main expecting a linear speedup.**
   The sequential loop is also the conflict-safety mechanism. Capacity
   claims need git8's timestamp first (next section), so wait and service
   can be separated; until then, a second worker is a guess with a
   data-loss mode.

## First builder step (inherited from git8, now the blocker)

Add an enqueue timestamp to the landing queue record and preserve it across
re-create/rewrites, so wait vs service is measurable from the record itself:
`superleader/landing_queue.py` (`_merge_items`, currently adds no timestamp,
per git8 lines 125-172), with its check in `tests/test_landing_queue.py`
(assert a queued record carries the timestamp through enqueue and pop/list).
Until that lands, the replay method in this study (git committer clusters,
120 s break) is the measurement substitute — state both clocks whenever it
is used.

## Check

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/lander-wave-batching-1210.md`
  (output recorded in the landing commit for this row).
- Freshness: `python3 tools/study_freshness_check.py studies/lander-wave-batching-1210.md`
- Suite: `python3 -m pytest -q` (whole suite, not only this file's checks).

FILES: studies/lander-wave-batching-1210.md (new file only)
