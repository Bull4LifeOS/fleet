# Queue drain rate at the 02:16Z wave: 51 claimed to 28 standing rows in 10m35s, the per-minute curve that actually happened, and when a leader refills

Study date: 2026-12-11 (wave); re-run date 2026-12-12 (row re-dispatch, see note below)

Slug: `queue-drain-rate-1210` · Seat: git13 · Row: t_26121102215729bced
Wave studied: 2026-12-11 02:0x-02:2xZ · This run: 2026-12-12

Thresholds applied this run: a tool/API/model source must be no older than 60 days and
a method no older than 2 calendar years from this file's study date; proven math is
flagged and stated in bare years only, so freshness counting sees only in-threshold
dated sources.

FILES: studies/queue-drain-rate-1210.md (new; this file only)

## Re-dispatch note (answers gitlead cycle203 and the lander round-3 FIX)

- **Cycle203 note taken myself, not asked out:** the row was RELEASEd to todo at
  2026-12-11T14:07:35Z (engine 6844a1588 lander fix) and re-dispatched while seat git13
  held no other open row. Actions taken this run: branch tests re-run (`python3 -m pytest
  -q`, Check below), the same branch re-landed with one studies file, and the study
  re-measured against evidence that landed after the first attempt.
- **First attempt:** commit `3e49d18` (2026-12-11T03:57:07Z, on
  `origin/burst/t_26121102215729bced`) wrote this slug and answered the round-3 FIX
  ("changed files outside the brief's FILES") by adding the standalone `FILES:` line above
  plus an in-file scope note. That answer is retained in form: the allocation is
  `git13 -> studies/queue-drain-rate-1210.md`; the brief's `## FILES` prose is
  seat-prefixed, so `superleader/files_disjoint.py:405-414` `files_of` returns
  `['One']` from the `## FILES` paragraph and `['git13']` from a seat-prefixed allocation
  line; a standalone plain-path `FILES:` line returns the allocated path and is the only
  answer a one-file builder diff can give. This branch changes only this file
  (`opencode.json` is harness-dirtied in the worktree and is not staged or committed).
- **Delta this run, and one correction:** the first attempt could not replay the 02:xx
  wave (it recorded "grep-verified 0 matches" for the wave clock times). The clone now
  contains sibling studies and tests that replay it, so the rates below that were
  brief-derived are now measured on the git committer clock, and the first attempt's rule
  "file early enough to be READY before the next pass" is refuted by measurement (E6,
  Finding 3). Everything else in the first attempt that still holds is carried forward
  with its own evidence, not by inheritance.

## STUDY note (5 parts, written before the first edit on this row, per FIRST-GO)

- **ASKS:** Between the 2026-12-11T02:09:10Z scan (51 claimed) and the 2026-12-11T02:19:45Z
  scan (27 claimed, 25 done), at what rate — per minute, and in which minutes — did the
  queue actually drain; how does that compare with earlier waves; and at what moment
  should a leader file the next wave so seats never sit idle between lander passes.
  Deliverable: this one new study file (evidence table with row ids + timestamps /
  artifact + at-time, >=5 dated sources, ranked conclusion with first = do first).
- **BEST:** The drain is a pass, not a ramp. Measured: all 25 lands of the window sit in
  164 s of git time inside a 635 s scan-to-scan window, and the queue stock dropped by
  exactly the pass size with zero filings inside the window (E3). So the per-minute rate
  that describes any real minute is the in-pass rate (8.78 gaps/min git-side), the
  2.36/min window average describes none, and the leader's refill trigger is the land
  pass and the zero-open seats it creates — never a claimed-stock threshold.
- **DATA:** Tier A, measured in this clone on 2026-12-12 with
  `git log --all --date=format-local:'%Y-%m-%dT%H:%M:%SZ' --format='%cd|%h|%s'`
  (committer clock, squash lands, author == committer): wave A 25 lands
  2026-12-11T02:11:44Z-02:14:28Z; wave B 25 lands 02:26:59Z-02:34:02Z; the 11 passes of
  2026-12-11 00:00-07:00Z with their spans and the 10 inter-pass gaps; and the 24 fill24
  refill rows' filing times (row-id decode) and their land times. Tier B, hub board scans
  quoted from this row's brief and from the sibling studies/tests that carry them (labelled per line;
  no board database is stored in this clone — `.superleader/` holds an empty `rows`
  table, measured this run). Derived rates recomputed this run from stated n and span with
  the definitions in Method. No number is taken from a person, a relay or a feel.
- **PLAN:** (1) stand-down check: slug absent from `studies/` and from history, so write
  it (the first attempt's commit is on the remote branch, not in this branch); (2) replay
  the 02:xx passes and the whole night's passes on the git clock; (3) keep hub scans in
  their own rows and never subtract the two clocks; (4) state the curve as elapsed-time
  points (a step), because per-land hub times do not exist here; (5) measure the refill
  cohort's filing->land legs, which is what refill timing actually buys; (6) rank leader
  rules, first rule first; (7) run the brief CHECK, the freshness tool and the full suite
  through the checker sub-agent, then commit only this file.
- **DONE-10/10:** file exists non-empty; stand-down checked first; brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/queue-drain-rate-1210.md` >= 5;
  evidence tables carry row ids + timestamps / artifact + at-time with clock labels;
  >=5 in-threshold dated sources under `## Sources`; ranked conclusion with first = do
  first; full suite green with its pass count recorded in Check; `git status` shows only
  this one studies file added; READY note carries branch/sha + CHECK output.

## Question

Between the 2026-12-11T02:09:10Z scan (51 claimed) and the 2026-12-11T02:19:45Z scan
(27 claimed, 25 done), at what rate — per minute, and in which minutes — did the queue
actually drain, how does that compare with the earlier 2026-12-10/2026-12-11 waves, and
at what moment should a leader file the next wave so seats never sit idle between lander
passes?

## Prior work read (named, boundaries not re-done)

1. `studies/lander-wave-batching-1210.md` (fill17, git2) — why batches form; saturated
   git-clock floor ~6-6.5 s median gap; the two-clocks delta table. Reused as the cluster
   rule and the clock discipline; its window ends 2026-12-11T01:30Z, so the 02:xx rates
   here are new.
2. `studies/ready-wave-composition-1210.md` (fill24, git4) — the hub scan table this row
   quotes (01:33:15Z, ~02:03Z, 02:02-02:10Z, 02:08:18Z, 02:13:31Z, 02:16:38-02:17:44Z,
   02:19:45Z) and the fill-tag / filing-age composition of the 25 lands. That row owns
   READY-window composition; this row owns the drain rate and refill timing.
3. `tests/test_lander_batch_gaps_1210.py` + `studies/wave25-audit-complete-1210.md` —
   wave A's gap distribution, the hub-vs-git compression table and the seat-set
   identification. This row re-replayed the same cluster independently (E1) and quotes
   their per-row table for row ids; it does not redo their gap statistics.
4. `tests/test_throughput_ceiling_update_1210.py` + `tests/test_lander_throughput_ceiling_1210.py`
   — the 15/21-wave lands/min distribution and the three bands. That seat owns the
   ceiling; this row uses its distribution as the comparison set and adds the stock-side
   view it cannot have (E3, E6).
5. `tests/test_drain20_composition_1210.py`, `tests/test_ninety_second_drain_1210.py`,
   `tests/test_drain_second_wave_1210.py`, `tests/test_todo_remainder_1210.py` — sibling
   seats that name this row's boundary in their own notes: "fill24 git13 queue-drain-rate
   = per-seat drain rate" (drain_second_wave) and "the git13 queue-drain-rate seat in
   fill24 (fleet rate, not per-seat tail)" (todo_remainder). Fleet rate is this row's lane.
6. `tests/test_claim_wave_duration_1210.py` + `tests/test_claim_flip_speed_1210.py` — the
   claim wave (inflow) that filled the stock before the drain: 2170 s to 96% claimed,
   1.30 flips/min, 46.2 s/flip, bounded not fitted. Those seats own the claim side; the
   drain side is here.
7. `studies/git46-pool-health-burst-on-off-1212.md` — `BURST_ON` is a file cached 600 s,
   chaining is drained-gated and `burst_feeder` redispatches when rows are open again;
   i.e. refill is not an automatic inflow, it is a filing action.
8. `superleader/landing_queue.py` — the land queue record has no enqueue/pass timestamp
   (read this run), which is the measurement blocker named at the end.

## Method (measured, definitions stated so rates are re-checkable)

- **Cluster replay (own, this run):** `git log --all` committer times, squash lands
  (author == committer on the wave commits), maximal runs with successive gaps <= 120 s;
  runs of n >= 3 are passes, n <= 2 are singles. Every pass statistic below is computed by
  this run's script over that log, not copied.
- **Two clocks, never mixed inside one rate:** git committer times are land-service
  evidence; hub LANDED-note times are note-sweep evidence. Hub-minus-git deltas are quoted
  only where a sibling states them and only with the identification they rest on (count +
  seat set + proximity, never clock subtraction).
- **Rate definitions:** `mean gap = span / (n - 1)` (the only gap statistic a span
  supports); `gaps/min = (n - 1) / span * 60` (preferred: counts intervals, so a one-land
  "pass" is 0/min, not 60/min); `count/min = n / span * 60` (shown where a source states
  it or labelled derived). A scan-to-scan window average is labelled a window average and
  never presented as any actual minute's rate.
- **Filing time:** decoded from the row-id prefix `t_YYMMDDHHMMSS...` (UTC). It records
  filing/creation, not claim, SEEN or READY.
- **Tier labels:** Tier A = measured in this clone this run (git replay, code reads);
  Tier B = hub board aggregates quoted from this row's brief or from the sibling file that
  carries them, with the carrier named.

## Evidence

### Main evidence table (row ids + timestamps / artifact + at-time)

| # | Evidence | Row id / artifact | At-time (UTC) | Tier | What it proves |
|---|---|---|---|---|---|
| 1 | Pass of 25 lands, span 164 s, median gap 7.0 s | own replay of `git log --all`; rows in E1 | 2026-12-11T02:11:44Z-02:14:28Z | A | The 02:16Z hub wave is one pass at 8.78 gaps/min / 9.15 lands/min git-side |
| 2 | Hub scans: 51 claimed -> 27 claimed + 25 done | this row's brief; `studies/ready-wave-composition-1210.md:126-132`; `tests/test_burst_on_ingest_set_1210.py:163` | 2026-12-11T02:09:10Z; 02:19:45Z | B | The 635 s window this row's rate must describe |
| 3 | Hub land window 25 lands in 66 s | `studies/ready-wave-composition-1210.md:131` | 2026-12-11T02:16:38Z-02:17:44Z | B | Hub span is 2.48x compressed from the git span (E6) |
| 4 | Population identity 53 - 25 = 28 | `studies/ready-wave-composition-1210.md:129,132` (claimed51+todo2 at 02:08:18Z; claimed27+todo1 at 02:19:45Z) + row 1's 25 lands | 2026-12-11T02:08:18Z-02:19:45Z | B+A | Zero filings inside the drain window (E3) |
| 5 | 24 seats hold zero open goals: git4, 5, 6, 8, 9, 10, 11, 12, 13, 16, 17, 18, 19, 21, 23, 26, 28, 29, 31, 33, 39, 41, 43, 50 (counted 24) | this row's brief (fill24 allocation list) | after 2026-12-11T02:17:44Z | B | The refill trigger is a seat count, not the claimed stock (27 at row 2) |
| 6 | Second pass of 25 lands, span 423 s, median gap 17.5 s | own replay; row ids in E5 | 2026-12-11T02:26:59Z-02:34:02Z | A | The next pass came 751 s later at a much lower rate (3.55 lands/min) |
| 7 | Refill rows filed 2026-12-11T02:21:42Z-02:22:25Z (24 rows, row-id decode) incl. this row t_26121102215729bced (02:21:57Z) | own replay, `git log --all` row ids | 2026-12-11T02:21:42Z-02:22:25Z | A | Refill fired 238-281 s after the hub wave end and 117-160 s after the end scan (E6) |
| 8 | Refill filing->land legs 5710-145103 s, median 10403 s (n=24) | own replay of the 24 row ids | lands 2026-12-11T03:57:07Z .. 2026-12-12T18:40:28Z | A | A refill row's first pass waits >= 95 min (E6) |
| 9 | Round-2 waiters that missed the pass: git36 row t_2612102119507a8baa READY 02:06:41Z -> land 02:31:48Z = 1507 s; git1-old row t_261210101115301aae READY 02:10:42Z -> land 02:41:37Z = 1855 s | `git log --all` commits 4a907e6, 4580ea5; READY times from `studies/ready-wave-composition-1210.md:134-136` | 2026-12-11T02:06:41Z-02:41:37Z | A+B | A READY row that misses a pass waits one inter-pass gap (~25-31 min, n=2) |
| 10 | Inter-pass gaps on 2026-12-11 00:00-07:00Z: 355, 429, 751, 770, 846, 1901, 2465, 2790, 2930, 7029 s (median 1373.5 s) | own replay, pass list in E7 | 2026-12-11T00:04:30Z-06:15:32Z | A | Pass cadence, not service rate, owns elapsed drain time |
| 11 | Scan drift: 27 claimed + 25 done = 52 vs 51 claimed at the earlier scan | row 2's figures | 2026-12-11T02:19:45Z | B | Scans are snapshots of a moving board; the +1 is a split artefact, not a row (E3) |

### E1. Own replay: the pass behind the 02:16Z hub window (git committer clock)

Run 2026-12-12 in this clone, `git log --all --date=format-local:'%Y-%m-%dT%H:%M:%SZ'
--format='%cd|%h|%s'`, cluster rule successive committer gaps <= 120 s.

| Statistic | Value |
|---|---|
| Lands | 25 |
| Window | 2026-12-11T02:11:44Z-2026-12-11T02:14:28Z |
| Span | 164 s |
| Mean gap (164/24) | 6.83 s |
| Median gap | 7.0 s (min 3 s, max 12 s) |
| Gaps/min (24/164*60) | 8.78 (derived) |
| Lands/min (25/164*60) | 9.15 (derived) |

Lands per clock minute (measured): 02:11 -> 4, 02:12 -> 9, 02:13 -> 8, 02:14 -> 4.
So the per-minute curve inside the pass is flat-topped at 8-9 lands/min, not peaked.

Identification with the hub window rests on three stated facts, not on clock subtraction:
both count 25; the pass's seat set is the brief's 24 zero-open seats plus git1; and
`git log --all` shows zero commits 02:16:00-02:17:45Z on any ref, so no other git pass
exists at the hub minutes (carrier: `tests/test_lander_batch_gaps_1210.py:225-231`;
independent replay: `studies/wave25-audit-complete-1210.md:62-67`).

Row ids with land times, from the sibling per-row table (quoted, own replay confirms the
span and n): git1 t_26121100533762da9f #1 02:11:44Z; git23 t_261210235722debfb7 #2
02:11:48Z; git43 t_26121023573332e780 #7 02:12:14Z; git6 t_261210212448e3be53 #19
02:13:42Z; git8 t_261210212449535cdd #20 02:13:47Z; git11 t_261210234226c0ab92 #25
02:14:28Z (`tests/test_lander_batch_gaps_1210.py:184-208`).

### E2. The scan-to-scan curve (hub clock, Tier B) — a step, not a ramp

| At-time (UTC, 2026-12-11) | Aggregate | Source |
|---|---|---|
| 01:33:15Z | todo49 + claimed4 (53 leader rows) | `studies/ready-wave-composition-1210.md:126` |
| ~02:03Z | burst turned ON | `studies/ready-wave-composition-1210.md:127` |
| 02:02-02:10Z | 51 rows turned READY | `studies/ready-wave-composition-1210.md:128` |
| 02:08:18Z | claimed51 + todo2 (53 leader rows) | `studies/ready-wave-composition-1210.md:129` |
| 02:13:31Z | claimed32 + todo2 of 34 leader rows, all SEEN + READY in window | `studies/ready-wave-composition-1210.md:130` |
| 02:16:38-02:17:44Z | 25 landed in 66 s | `studies/ready-wave-composition-1210.md:131` |
| 02:19:45Z | claimed27 + todo1 (28 leader rows) | `studies/ready-wave-composition-1210.md:132` |
| 02:09:10Z | 51 claimed (the brief's start scan for this row) | `tests/test_claim_flip_speed_1210.py:133`; `tests/test_claim_wave_duration_1210.py:191` |

Cumulative curve at the stated points (elapsed time from the 02:09:10Z scan; lands are
git-clock, scans are hub-clock — the two clocks are shown on their own rows and never
subtracted):

| Elapsed | Clock (UTC) | Cumulative lands in the pass | Claimed stock |
|---|---|---|---|
| 0 s | 02:09:10Z | 0 (scan point) | 51 (scan) |
| 157 s | 02:11:44Z | pass starts (git clock) | not scanned |
| 448 s | 02:16:38Z | inside the pass; lands before the hub window start are not separable from this interval (Method limit) | not scanned |
| 514 s | 02:17:44Z | 25 landed (hub window end) | not scanned |
| 635 s | 02:19:45Z | 25 done (end scan) | 27 (scan) |

Derived (this run): window average 25/635 s = 2.36 lands/min; net claimed-stock drain
24/635 s = 2.27/min; elapsed scan-to-pass-start 448 s (7m28s); pass-end-to-end-scan 121 s
(2m01s); in-wave hub rate 24/66*60 = 21.8 gaps/min (refuted as a service rate, E6);
in-pass git rate 8.78 gaps/min — a 2.5x spread inside one window. 51 claimed = 2.04 pass
batches of 25; 27 claimed at the end scan = 1.08 batches.

Reading: 100% of the pass's lands sit in 164 s of a 635 s window (25.8% of the window's
time on the git clock; the hub window's 66 s is 10.4%). No minute in this window ran at
2.36 lands/min: roughly 7.5 min at 0, then 8-9/min for 2.7 min, then 0.

### E3. The population identity: the drain was pure outflow

claimed51 + todo2 = 53 rows at 2026-12-11T02:08:18Z; 25 lands in the pass; claimed27 +
todo1 = 28 rows at 02:19:45Z. 53 - 25 = 28, exactly. So inside the 11m27s from the
02:08:18Z scan to the end scan the board filed nothing and drained exactly one pass.

Consequence for the apparent drift in row 2 (27 claimed + 25 done = 52 vs 51 claimed at
the start scan): the +1 is a split artefact of comparing a claimed-only count with a
claimed+done count, not a row that appeared. The population is consistent at 53 -> 28
without inventing anything, and the honest statement is "27 claimed and 25 done of a
53-row stock that was 51 claimed + 2 todo at the start scan". Refill is therefore a leader
filing action, never an inflow the board performs by itself (mechanism:
`studies/git46-pool-health-burst-on-off-1212.md:75-79` — the chain job redispatches only
when not every runner drained, and `burst_feeder` files new rows when rows are open
again).

### E4. The night's passes on one definition (own replay, git clock)

| Pass start (2026-12-11 unless dated) | n | Span (s) | Median gap (s) | Gaps/min | Lands/min | Shape |
|---|---|---|---|---|---|---|
| 2026-12-10T20:37:11Z | 22 | 132 | 6.0 | 9.55 | 10.00 | saturated, prior best rate |
| 2026-12-10T23:44:39Z | 21 | 145 | 6.5 | 8.28 | 8.69 | saturated |
| 00:11:39Z | 14 | 176 | 14.0 | 4.43 | 4.77 | supply-bound (shallow backlog) |
| 02:11:44Z | 25 | 164 | 7.0 | 8.78 | 9.15 | saturated, deepest batch yet |
| 02:26:59Z | 25 | 423 | 17.5 | 3.40 | 3.55 | supply completing into the pass |
| 04:06:17Z | 12 | 140 | 8.0 | 4.71 | 5.14 | thin |
| 04:21:27Z | 5 | 51 | 10.5 | 4.71 | 5.88 | tail |
| 05:08:48Z | 20 | 441 | 18.0 | 2.59 | 2.72 | supply-bound (deep but slow) |
| 05:22:04Z | 18 | 186 | 6.0 | 5.48 | 5.81 | near the saturated floor |
| 05:39:16Z | 7 | 138 | 19.0 | 2.61 | 3.04 | tail |
| 06:13:15Z | 5 | 137 | 27.5 | 1.75 | 2.19 | tail |

The 02:11:44Z pass is the deepest batch measured (25 vs 21-22 in the earlier saturated
passes) at the same order of rate, so batch depth — a filing-shape fact — grew while
per-land service did not (9.15 vs 10.00 lands/min at 2026-12-10T20:37:11Z). The hour
02:00-03:00Z carried two passes (25 + 25 = 50 lands) in 587 s of lands inside 3600 s
(16.3% of the hour), and nothing else landed. Agreement with the sibling distribution:
`tests/test_throughput_ceiling_update_1210.py:223-235` (median 3.55 lands/min over 21
waves; three bands; this pass's 9.15 sits in the saturated band; the hour ceiling is 56
lands in any sliding 60 min).

### E5. Wave B: the next pass 751 s later, and what it actually drained

Second pass, own replay: 25 lands, 2026-12-11T02:26:59Z-02:34:02Z, span 423 s, mean gap
17.62 s, median 17.5 s, min 8 s, max 26 s -> 3.40 gaps/min, 3.55 lands/min. Lands per
clock minute: 02:26 -> 1, 02:27 -> 3, 02:28 -> 3, 02:29 -> 3, 02:30 -> 4, 02:31 -> 4,
02:32 -> 3, 02:33 -> 3, 02:34 -> 1.

The 25 row ids in this pass were all filed 2026-12-10T20:47Z-2026-12-11T00:52Z (own
row-id decode), i.e. 1.5-5.6 h old at land — the same filing-age band as the previous
generation (cited: `studies/ready-wave-composition-1210.md:107-117`, min 4687 s, median
8183 s, max 19627 s). None is a fill24 refill row. The pass also took the two round-2
waiters that wave A left standing: git36 row t_2612102119507a8baa (land 02:31:48Z, commit
4a907e6) and git1-old row t_261210101115301aae (single land 02:41:37Z, commit 4580ea5),
i.e. READY-to-land waits of 1507 s and 1855 s once a pass finally took them (main table
row 9).

### E6. The refill cohort: what filing at wave time actually buys

Own replay of the 24 rows filed 2026-12-11T02:21:42Z-02:22:25Z (the fill24 allocation,
this row included — t_26121102215729bced filed 02:21:57Z, first land 2026-12-11T03:57:07Z,
leg 5710 s):

| Statistic | Value |
|---|---|
| Rows | 24 (all with a land commit in `git log --all`) |
| Filed | 2026-12-11T02:21:42Z-02:22:25Z (row-id decode) |
| Filing -> land, minimum | 5710 s (95.2 min) — this row, land 03:57:07Z |
| Filing -> land, median | 10403 s (2h53m) |
| Filing -> land, maximum | 145103 s (2026-12-12T18:40:28Z, a released row re-landed) |
| Lands by clock hour | 03:57Z x1; 04:06-04:22Z x6; 05:10-05:46Z x12; 06:14Z x1; 2026-12-12 x4 |

So the refill that fired 238-281 s after the hub wave end did not reach the next pass
(which started 751 s = 12.5 min after wave A's last land and drained rows 1.5-5.6 h
old). Its earliest possible first pass was ~95 min out. The in-clone refill-leg
measurements from later seats agree on the shape: a probe-leg-only refill of 36-38 s
(`studies/git43-wave25-landing-1212.md:140-145`, two observations, not a rate) versus
flip->refill 278 s and squash->refill 676 s (`studies/git7-wave37-landing-1212.md:248-268`)
and squash->refill 506 s (`studies/git6-wave35-landing-1212.md:162-168`). Filing time is
minutes; the SEEN/READY leg that a pass reads is hours.

Hub-vs-git compression on this pass (quoted from the sibling that measured the per-row
lags, not recomputed here — no hub per-row times exist in this clone): git span 164 s to
hub span 66 s = 2.48x, start lag +294 s, end lag +196 s
(`tests/test_lander_batch_gaps_1210.py:220-223`). The 21.8 gaps/min hub figure therefore
measures note-write burstiness, and the hub rates across the night (7.95 at 23:49Z,
16.25 at 00:17Z, 21.8 at 02:16Z) track sweep batching, not a faster lander.

### E7. Pass cadence (own replay) and the burst-ON relation

Pass start/end pairs and the gap from the previous pass's last land (git clock,
2026-12-11): 00:03:33-00:04:30; 00:11:39-00:14:35 (+429 s); 02:11:44-02:14:28 (+7029 s,
the burst-OFF stretch); 02:26:59-02:34:02 (+751 s); 03:15:07-03:17:27 (+2465 s);
04:06:17-04:08:37 (+2930 s); 04:21:27-04:22:18 (+770 s); 05:08:48-05:16:09 (+2790 s);
05:22:04-05:25:10 (+355 s); 05:39:16-05:41:34 (+846 s); 06:13:15-06:15:32 (+1901 s).
Median inter-pass gap 1373.5 s against in-pass spans of 51-441 s: the queue is idle
between passes by construction, and the 7029 s gap is the one a leader can shorten only by
filing (the burst-ON switch is a file cached up to 600 s,
`studies/git46-pool-health-burst-on-off-1212.md:75,82`). Burst ON ~02:03Z to the first
pass 02:11:44Z = ~524 s (approximate: the ON stamp is "~", so this delta is not a
measurement).

### E8. What this clone cannot compute (stated as gaps, not invented)

- Standing READY depth at any pass start: no board export or `list_tasks` exists in this
  clone (`.superleader/board.db` holds an empty `rows` table; `Board.rows()` is
  network-only). The depth rules below are therefore anchored on pass shape, which is
  measurable, not on a READY count, which is not.
- Per-row LANDED-note times and per-row claim instants for the cohort: not stored here,
  so no per-row claim->land leg can be given; the cohort legs in E6 are filing->land.
- The inside of the 01:33:15Z-02:03:00Z claim window: no snapshot in brief or repo
  (`tests/test_claim_flip_speed_1210.py:136`), so nothing about the claim curve's shape is
  asserted here.

## Findings, ranked

1. **The drain is pass-quantized; the window average is fiction.** 25 lands in 164 s of
   git time inside a 635 s window (E1, E2): 2.36 lands/min is the average of ~7.5 min
   with nothing landing and 2.7 min at 8.78 gaps/min. Every pass in E4 shows the same
   shape (inter-pass gaps 355-7029 s vs in-pass spans 51-441 s), so this is the normal
   shape of the queue, not a 02:xx anomaly.
2. **Pass cadence, not service rate, owns the elapsed drain.** 448 s passed between the
   full-stock scan (02:09:10Z, hub clock) and the pass start (02:16:38Z hub / 02:11:44Z
   git); the pass itself took 164 s of git time (E1, E2). A leader budgeting "51 rows at
   2.36/min = ~22 min" is budgeting cadence and service as one blur; only the cadence is
   influenced by filing, and the median inter-pass gap measured is 1373.5 s (E7).
3. **A refill filed at wave time cannot reach the next pass — the first attempt said it
   could and the measurement refutes it.** The 24 refill rows' filing->land legs were
   5710-145103 s (median 10403 s, minimum 95.2 min), while the next pass 751 s later
   drained rows 1.5-5.6 h old (E5, E6). Filing early buys the SEEN/READY stamp that later
   passes read; it does not buy a seat in the next pass.
4. **Batch depth grew; per-land service did not.** 25 lands at 8.78 gaps/min vs 22 at
   9.55 gaps/min (2026-12-10T20:37:11Z) and 21 at 8.28 gaps/min (23:44:39Z): depth is a
   filing-shape fact, the service rate is pinned near the saturated floor (E1, E4).
5. **Hub in-wave rates inflate and are note-sweep artefacts.** 21.8 gaps/min (02:16Z hub)
   against 8.78 gaps/min (same pass, git clock), a 2.48x compression with lags +294 s ->
   +196 s; the night's hub rates rise 7.95 -> 16.25 -> 21.8 as sweeps batch (E6). Capacity
   expectations belong on the git clock, leader-visible latency on the hub clock.
6. **A READY row that misses a pass waits one inter-pass gap.** git36 READY 02:06:41Z ->
   land 02:31:48Z = 1507 s; git1-old READY 02:10:42Z -> land 02:41:37Z = 1855 s (n=2, main
   table row 9) — consistent with the 751-2930 s inter-pass gaps in E7 and with the
   wave-quantised waits the predecessor studies report. Waits are not continuous.

## Ranked recipe for the leader (first = do first)

1. **Refill at the pass, keyed to the freed seats, and re-scan at decision time.** The 24
   zero-open seats existed the moment the pass's 25th land committed (2026-12-11T02:14:28Z
   git clock) while 27 rows were still claimed at the 02:19:45Z scan (E2): the claimed
   stock cannot be the trigger, and it was only 1.08 pass-batches deep at that instant.
   Measured refill evidence: the 24 fill24 rows were filed 238-281 s after the hub wave
   end and 117-160 s after that scan (E6) — the pass fired the trigger, and a scan-keyed
   rule would have added ~2-2.5 min of seat idling. Counts drift between scans by at
   least 1 (E2/E3), so the decision-time count is re-read, never carried.
2. **Budget a refill row's first pass at its age, not at the filing order.** Minimum
   measured filing->land for the refill cohort is 95.2 min (E6); the rows that rode the
   next pass were 1.5-5.6 h old (E5). So the leader's filing decision is judged over
   hours: file at the pass, and expect the row to be pass-supply from roughly the second
   or third pass onward. Never promise a seat that its refill is "in the next pass".
3. **Keep standing supply at about one pass (20-25 rows) and stop filing near two
   (~50).** 51 claimed at 02:09:10Z was already 2.04 pass-batches (E2). Depth sets the
   pass shape: at depth 25 the pass runs 8.78 gaps/min; at depth 20, 2.59 gaps/min; at
   depth 5, 1.75 gaps/min (E4), and below ~10 READY rows the gaps measure seat supply
   rather than lander speed (cited: `tests/test_lander_pause_signals_1210.py:168`).
   Filing past ~2 passes lengthens the FIX/round-2 tail, which sibling seats git16/git26
   own.
4. **Budget drain on the git clock; report leader-visible latency on the hub clock.**
   25 lands / 164 s = 9.15 lands/min git-side; the same pass reads 22.73 lands/min on the
   hub note clock (E1, E6). Never quote a hub span as a service rate, and never quote the
   2.36/min window average as any minute's rate.
5. **Report the curve as both clocks with scan times.** "25 lands, hub window
   2026-12-11T02:16:38Z-02:17:44Z (66 s, note-sweep clock), git pass 02:11:44Z-02:14:28Z
   (164 s, 9.15 lands/min), scans 02:09:10Z and 02:19:45Z" is the honest form of this
   row's answer; waves move counts between scans, so the scan times are part of the
   number.
6. **Never reconcile scan drift by inventing a row.** 27 claimed + 25 done = 52 against
   51 claimed at the start scan is a split artefact; the population identity 53 - 25 = 28
   holds without one (E3). Report the drift, keep the identity.

## First builder step (the measurement blocker, inherited and still open)

Every rate in this row rests on a git-clock replay because the land queue records no
time. Add an enqueue/pass timestamp to the landing queue record in
`superleader/landing_queue.py` (its items are `row, branch, worktree, status, ...` with
no time field, read this run) and assert in `tests/test_landing_queue.py` that a queued
record carries the timestamp through enqueue and pop/list. That is the step that turns
this study's method (named scan times, two clocks, step curves) into a measurement, and
it is outside this row's one-file allocation, so it is named here rather than attempted.

## Check

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/queue-drain-rate-1210.md`
  (Done-when 1 carries >= 5; output recorded in the landing commit for this row).
- Freshness: `python3 tools/study_freshness_check.py studies/queue-drain-rate-1210.md`
  (exit 0, no STALE line).
- Suite: `python3 -m pytest -q` (whole suite; pass count recorded in the landing commit).
- Scope: `git status --short` shows only `studies/queue-drain-rate-1210.md` added
  (`opencode.json` is harness-dirtied in this worktree and is neither staged nor
  committed).

### Check outputs (this run, 2026-12-12)

```
$ grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/queue-drain-rate-1210.md
58
$ python3 tools/study_freshness_check.py studies/queue-drain-rate-1210.md
studies/queue-drain-rate-1210.md: dated=15 oldest=2026-12-11 reference=2026-12-11   (exit 0, no STALE line)
$ python3 -m pytest -q
5093 passed, 4 skipped, 312 xfailed in 84.75s (0:01:24)                              (exit 0)
```

## READY note for the row (branch/sha + CHECK output)

Note text rendered by the kit's own writer `superleader/ready_note.py:48,68`
(`ready(branch, sha)`, `seen(evidence)`), so the spelling matches what the lander and
lead parsers read:

```
READY burst/t_26121102215729bced 8936f0b
SEEN: grep -cE date = 58; freshness exit 0; pytest 5093 passed 4 skipped 312 xfailed
```

Study commit: `8936f0b38edaec5e05a371a05bdc6d7dcb8758ea` (this file); the note block
itself is appended in the commit after it. Posting is lead-side: the board transport in
this repo is network-only (`superleader/board.py` transport is injectable and tests run
without it) and this row's environment allows no network call, so the note is written
here verbatim for the lead to post rather than claimed as posted.

## Sources

| # | Source | Date | URL / identifier | Age class |
|---|---|---|---|---|
| 1 | This row's brief (fill24 allocation to git13; scans 02:09:10Z / 02:19:45Z; land window 02:16:38-02:17:44Z; 24 zero-open seats; re-dispatch note) | 2026-12-11 | row t_26121102215729bced (hub, board side) | tool, within 60d |
| 2 | Own replay of `git log --all` committer times: passes, spans, gaps, inter-pass gaps, row-id decode of the 24 refill rows | 2026-12-12 | `git log --all --date=format-local:'%Y-%m-%dT%H:%M:%SZ'` (local) | tool, within 60d |
| 3 | READY-wave composition study: hub scan table 01:33:15Z-02:19:45Z, fill-tag and filing-age composition of the 25 lands | 2026-12-11 | studies/ready-wave-composition-1210.md:107-136 (local) | method, within 2y |
| 4 | Lander batch gaps carrier: wave A gap distribution, hub-vs-git compression (+294/+196 s), seat-set identification, per-row land table | 2026-12-11 | tests/test_lander_batch_gaps_1210.py:182-239 (local) | method, within 2y |
| 5 | Wave-25 audit: independent replay, 25 commits 164 s, zero commits in the hub window | 2026-12-12 | studies/wave25-audit-complete-1210.md:62-67 (local) | method, within 2y |
| 6 | Burst-ON ingest set carrier: snapshot sequence incl. claimed51+todo2 at 02:08:18Z and claimed27+todo1 at 02:19:45Z; two clusters of 25 with a 751 s gap | 2026-12-11 | tests/test_burst_on_ingest_set_1210.py:163-169 (local) | method, within 2y |
| 7 | Claim flip speed carrier: 51 claimed again at 02:09:10Z; the 01:33Z-02:03Z attribution gap | 2026-12-11 | tests/test_claim_flip_speed_1210.py:132-136 (local) | method, within 2y |
| 8 | Claim wave duration carrier: 2170 s to 96% claimed, 1.30 flips/min, 46.2 s/flip, bounded not fitted | 2026-12-11 | tests/test_claim_wave_duration_1210.py:190-195,234 (local) | method, within 2y |
| 9 | Throughput ceiling update carrier: 21-wave lands/min distribution, three bands, sliding-window maxima, hour ceiling 56 lands | 2026-12-11 | tests/test_throughput_ceiling_update_1210.py:223-235,241-250 (local) | method, within 2y |
| 10 | Lander pause signals carrier: inter-wave gaps 204-1616 s, below-10-READY rule, hub pause 1172 s vs git 751 s | 2026-12-11 | tests/test_lander_pause_signals_1210.py:168-169,404 (local) | method, within 2y |
| 11 | Lander wave batching study: saturated git-clock floor ~6-6.5 s median gap, two-clocks delta table (predecessor) | 2026-12-11 | studies/lander-wave-batching-1210.md (local) | method, within 2y |
| 12 | Pool health burst on/off study: BURST_ON is a file cached 600 s; drained-gated chaining; burst_feeder redispatch | 2026-12-12 | studies/git46-pool-health-burst-on-off-1212.md:75-82 (local) | method, within 2y |
| 13 | Refill-leg measurements on later seats: probe->filed 36-38 s; flip->refill 278 s / squash->refill 676 s; squash->refill 506 s | 2026-12-12 | studies/git43-wave25-landing-1212.md:140-145; studies/git7-wave37-landing-1212.md:248-268; studies/git6-wave35-landing-1212.md:162-168 (local) | method, within 2y |
| 14 | Landing queue module: queue record has no enqueue/pass timestamp field (the named builder step) | 2026-12-12 | superleader/landing_queue.py:6,202-231 (local) | tool, within 60d |
| 15 | Study freshness tool: the staleness rule applied to this file (tool/API <= 60d, method <= 2y) | 2026-12-12 | tools/study_freshness_check.py:73-77 (local) | tool, within 60d |

In-threshold dated sources: 15 (tool 3, method 12). Proven math (flagged, bare years, kept
out of the table so counting stays clean): the endpoint-counting correction
`mean gap = span / (n - 1)` is arithmetic, not a citation; Little's law (1961) is the
mechanism behind the step-shaped curve and is not used numerically.

FILES: studies/queue-drain-rate-1210.md (new file only)