# SL-GOAL study: git29 seat wave-6 pace - three batches, not thirteen paces

Slug: `git29-seat-wave6-pace-1214` · Seat: git29 · Row: t_2612141134442eb045 · Fill 18, cycle394

Study date: 2026-12-14. Cohort: the 13 landings that emptied seats git2, git5, git21,
git22, git23, git24, git25, git26, git28, git29, git30, git49 and git50 at probe
2026-12-14T11:17Z (this row's brief, tier B). Commit stamps run 10:43:21Z-11:13:07Z
(tier C); the brief's hub window is 10:46-11:15Z (tier B).

FILES: studies/git29-seat-wave6-pace-1214.md (new, this file only)

## STUDY note (5 parts, written before the first edit on this row)

- **ASKS:** one 15-60 minute study for seat git29 in fill18 cycle394. For the 13
  wave-6 landings, what was each seat's pace - filed->commit, the return gap from its
  own previous landing, and its landing batch - and which clock decides that pace: the
  seat, the row's filing cohort, or the landing cadence? End in a ranked rule with
  deciding numbers. Deliverable is this one file; no code, no other study, no
  engine/bot edit.
- **BEST:** reuse-after-audit, extend the gap. Predecessors already own adjacent
  facets: `studies/git4-claim-to-landed-wave-1214.md` (2026-12-14: three-clock trap,
  wave-1 pass structure 30.7/50.9 min), the git29 wave-2 carrier
  `tests/test_git29_seat_wave2_pace_1214.py` (landed `39f6dae` 10:44:23Z, 2026-12-14:
  wave-2 batch legs 97.3-98.3 min mid-anchor), `studies/git46-wave5-seat-latency-1214.md`
  (landed `c9c1553` 11:36:01Z, 2026-12-14: wave-5 10:15Z batch, filed->commit
  53.3-80.2 min, one 34 s pass), `tests/test_git46_wave2_claim_rhythm_1214.py` (landed
  `69a590d` 10:13:35Z, 2026-12-14: wave-2 claim window 07:04-07:09Z, 7 passes, median
  82.7-87.7 min), `tests/test_git41_batch_landing_synchrony_1214.py` (landed `81d7642`
  10:13:01Z, 2026-12-14: batch synchrony), and `studies/git2-post-land-refill-source-wave-1214.md`
  (landed `b1dcd76` 10:43:21Z, 2026-12-14: refill after a landing). Gap owned here:
  nobody prices the wave-6 cohort's pace on all three clocks (filed, seat return,
  batch) and tests whether the seat's earlier wave leg survives into wave 6.
- **DATA:** tier B (this row's brief, 2026-12-14): 13 seat names, hub landing window
  10:46-11:15Z, probe 11:17Z, blocked12 (git21 and git24 included), zero-open(excl)
  git1,2,5,21,22,23,24,25,26,28,29,30,49,50, "13 new since 10:33:50Z BASE". Tier C
  (measured this run): `git log --all` committer epochs converted to UTC; the 13
  commits and their row ids are in the per-seat table. Tier D: row-id filed decode,
  first 12 digits as YYMMDDHHMMSS. Tier M: previous landing per seat, gaps, batch
  spans and Spearman ranks recomputed with stdlib `datetime`/`statistics` this run.
  Per-seat hub claim/SEEN/READY instants are NIC: `burst/supervisor.py:102-106`
  drops note `at` (re-read 2026-12-14).
- **PLAN:** (1) fix the 13-seat cohort and its three commit batches; (2) build the
  per-seat filed / return / batch table; (3) band by batch, filing cohort and fill
  round; (4) cross-check the six seats that also landed in the wave-2 batch; (5) test
  return-gap bands and within-batch order; (6) rank the rules with deciding numbers;
  (7) state limits/unscanned scope; (8) checker runs the brief CHECK, the freshness
  tool and the full suite.
- **DONE-10/10:** file exists and is non-empty; brief CHECK
  `test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git29-seat-wave6-pace-1214.md) -ge 5`
  passes; question, method (row sets + time fields + bands), results tables with n +
  medians/ranges, ranked recipe with a named winner and deciding numbers, and
  limits/unscanned scope are all present; `git status` shows only this one new file
  (the harness `opencode.json` edit is restored, never staged); full suite green.

Stand-down: `studies/git29-seat-wave6-pace-1214.md` did not exist before this round
(checked 2026-12-14). Prior fills still in flight are cited gap-only, not duplicated.

## Question

Thirteen seats were emptied at the 2026-12-14T11:17Z probe when their rows landed in
the hub window 10:46-11:15Z (`git2,5,21,22,23,24,25,26,28,29,30,49,50`, this row's
brief, 2026-12-14). Their git commits are 10:43:21Z-11:13:07Z. **What was each seat's
wave-6 pace, and is that pace a property of the seat, of the row it happened to be
holding (filing cohort / fill round), or of the landing batch - and should a lead
expect a returning seat to be fast or slow from its previous wave?**

Pace is defined on three clocks, never pooled: (a) **row clock** - filed->commit;
(b) **seat clock** - the same seat's previous landing->this landing; (c) **wave clock**
- which commit batch the landing joined (batch span and inter-batch gap). Claim->commit
is not reported as a point because claim instants are NIC in this clone (`burst/supervisor.py:102-106`,
re-read 2026-12-14); filed->commit is an upper bound on it.

## Method

Row set (all times UTC, 2026-12-14):

- **W6 cohort (primary, n=13):** exactly the brief's 13 seats. Each seat has exactly
  one wave-6 commit (rate 13/13 seats, one row each); no double landing in this cohort.
  Commit -> shas: git2 `b1dcd76` 10:43:21Z, git22 `30ae4af` 10:44:13Z, git28 `75acc2a`
  10:44:21Z, git29 `39f6dae` 10:44:23Z, git23 `d1028e0` 10:44:29Z, git30 `59bf04e`
  10:44:36Z, git50 `931e4d5` 10:58:11Z, git25 `5fd90f1` 10:58:18Z, git49 `23378e7`
  10:58:39Z, git5 `e682907` 10:58:46Z, git26 `2298e59` 11:12:58Z, git21 `52ce711`
  11:13:00Z, git24 `f8b0d92` 11:13:07Z (tier C, `git log --all`, measured this run).
- **Filed (tier D):** first 12 digits of the row id as YYMMDDHHMMSS, the decode
  discipline used by `studies/git4-claim-to-landed-wave-1214.md:37-38` (2026-12-14)
  and `studies/git32-pulse-claim-lag-1214.md` (2026-12-14).
- **Previous landing (tier C):** the latest other commit attributed to that seat
  ("burst agent gitNN") before its wave-6 commit, read from the same `git log --all`.
  Return gap = wave-6 commit - previous landing.
- **Wave-2 cross-check (tier C + tier B):** the six wave-6 seats that also landed in
  the 2026-12-14T08:43:50-08:44:50Z wave-2 batch (`studies/git29-seat-wave2-pace-1214.md`
  carrier `39f6dae`, 2026-12-14). Their wave-2 legs are that study's claim-midpoint
  numbers (07:06:30Z anchor); git2's fresh-row leg is the published <=21.4 min bound.
- **Bands (named before computing):**
  - **Commit batch:** a gap >5 min inside the wave splits batches. This yields three:
    C1 10:43:21-10:44:36Z (n=6), C2 10:58:11-10:58:46Z (n=4), C3 11:12:58-11:13:07Z
    (n=3).
  - **Filing cohort:** 08:24Z (n=2), 08:43Z (n=1), 08:53Z (n=5), 10:22Z (n=1),
    10:33Z (n=4).
  - **Fill round:** commit-subject label - `fill15-cycle383` (n=5), `fill4-cycle392`
    (n=1), `fill4-cycle393` (n=4), `fill9-cycle380` (n=2), `fill9-cycle382` (n=1).
  - **Return gap:** ~30 min (n=5), ~120 min (n=5, plus git2 at 119.22 min to the
    wave-2 commit), long (n=3).
- **Hub window (tier B):** the brief's 10:46-11:15Z is a hub LANDED window. Git2's
  commit at 10:43:21Z precedes 10:46Z by 2m39s, inside the 139-181 s commit->LANDED
  bracket measured for the prior 10:15Z batch (`studies/git46-wave5-seat-latency-1214.md`,
  landed `c9c1553` 11:36:01Z, 2026-12-14); per-row note lag is not measured here.
- **Medians** are ordinary medians of the stated n; ranges are min-max. Rates are
  counts with their denominator, not fleet rates.

## Results

### Per-seat wave-6 pace (n=13, UTC 2026-12-14)

| Seat | Commit | Batch | Filed (D) | Filed->commit (min) | Previous landing (C) | Return gap (min) | Fill round |
|---|---|---|---:|---:|---|---:|---|
| git2 | 10:43:21 | C1 | 10:22:25 | **20.93** | 10:13:17 | **30.07** | fill4-cycle392 |
| git22 | 10:44:13 | C1 | 08:53:13 | 111.00 | 08:44:40 | 119.55 | fill15-cycle383 |
| git28 | 10:44:21 | C1 | 08:53:17 | 111.07 | 08:44:50 | 119.52 | fill15-cycle383 |
| git29 | 10:44:23 | C1 | 08:53:19 | 111.07 | 08:44:23 | 120.00 | fill15-cycle383 |
| git23 | 10:44:29 | C1 | 08:53:15 | 111.23 | 08:44:46 | 119.72 | fill15-cycle383 |
| git30 | 10:44:36 | C1 | 08:53:20 | 111.27 | 08:44:20 | 120.27 | fill15-cycle383 |
| git50 | 10:58:11 | C2 | 10:33:38 | 24.55 | 10:28:13 | 29.97 | fill4-cycle393 |
| git25 | 10:58:18 | C2 | 10:33:34 | 24.73 | 10:28:22 | 29.93 | fill4-cycle393 |
| git49 | 10:58:39 | C2 | 10:33:36 | 25.05 | 10:28:17 | 30.37 | fill4-cycle393 |
| git5 | 10:58:46 | C2 | 10:33:32 | 25.23 | 10:28:26 | 30.33 | fill4-cycle393 |
| git26 | 11:12:58 | C3 | 08:24:05 | 168.88 | 08:14:39 | 178.32 | fill9-cycle380 |
| git21 | 11:13:00 | C3 | 08:43:39 | 149.35 | 05:05:09 | 367.85 | fill9-cycle382 |
| git24 | 11:13:07 | C3 | 08:24:03 | 169.07 | 05:04:19 | 368.80 | fill9-cycle380 |

### The three batches (n + medians)

| Batch | Commit window (UTC) | n | Commit span | Filed->commit median (range, min) | Return-gap median (range, min) | Fill rounds |
|---|---|---:|---:|---|---|---|
| C1 | 10:43:21-10:44:36 | 6 | 75 s | 111.07 (20.93-111.27) | 119.63 (30.07-120.27) | fill15 x5, fill4-cycle392 x1 |
| C2 | 10:58:11-10:58:46 | 4 | 35 s | 24.89 (24.55-25.23) | 30.15 (29.93-30.37) | fill4-cycle393 x4 |
| C3 | 11:12:58-11:13:07 | 3 | 9 s | 168.88 (149.35-169.07) | 367.85 (178.32-368.80) | fill9 x3 |
| **All** | 10:43:21-11:13:07 | **13** | **29 m 46 s** | **111.07 (20.93-169.07)** | **119.55 (29.93-368.80)** | 5 rounds |

Deciding shape: **93.3% of the 29 m 46 s wave span is the two inter-batch waits**
(815 s + 852 s = 1 667 s of 1 786 s). The three commit spans themselves total 119 s
(75 + 35 + 9) and hold all 13 landings. Within C1 the five old-row seats are even
tighter: commits 10:44:13-10:44:36 (23 s span) and filed->commit 111.00-111.27
(spread **0.27 min = 16 s**). C2's four seats span 0.68 min (41 s) in filed->commit.
C3's three seats differ by 19.72 min in filed->commit (149.35-169.07) but still commit
inside 9 s - the difference is their filing time, not their work time.

### Filing cohort / fill round maps to batch (13/13)

| Filing cohort | n | Fill round | Batch | Filed->commit median (min) | Mapping rate |
|---|---:|---|---|---:|---:|
| 08:53Z | 5 | fill15-cycle383 | C1 | 111.07 | 5/5 C1 |
| 10:22Z | 1 | fill4-cycle392 | C1 | 20.93 | 1/1 C1 |
| 10:33Z | 4 | fill4-cycle393 | C2 | 24.89 | 4/4 C2 |
| 08:24Z + 08:43Z | 3 | fill9-cycle380/382 | C3 | 168.88 | 3/3 C3 |

All 13 seats land in the batch their filing cohort / fill round predicts (13/13); the
split is not by seat. The two late clusters are not a slow *seat* effect: the same
five fill15 seats land 111 min after filing while four fill4-cycle393 seats land 25 min
after a *later* filing, and the three fill9 rows land last despite two of them filing
earlier than the fill15 rows.

### Return-gap bands (seat clock)

| Band | n | Seats | Return-gap median (min) | Spread (min) | Prior landing |
|---|---:|---|---:|---:|---|
| ~30 min | 5 | git2, git5, git25, git49, git50 | 30.07 | 0.44 | 10:13-10:28Z |
| ~120 min | 5 | git22, git23, git28, git29, git30 | 119.72 | 0.75 | wave-2 08:44Z |
| long | 3 | git26, git21, git24 | 367.85 | 190.48 | 05:04-08:14Z |

The ~30 min band's five seats all landed again 29.93-30.37 min after their previous
landing; the ~120 min band's five all landed 119.52-120.27 min after the wave-2 commit.
Git2 is the bridge: its previous landing was 10:13:17Z (30.07 min), but its wave-2
commit was 08:44:08Z (119.22 min before the wave-6 commit) - both cadences are visible
on one seat. The long band is dominated by two HELP-blocked seats (git21, git24, per
the brief's blocked12) at 367.85 / 368.80 min; git26's 178.32 min has no in-clone
explanation.

### Cross-wave check: six seats in the wave-2 batch and wave 6

| Seat | W2 commit | W2 leg, claim-mid (min) | W6 commit | W2->W6 gap (min) | W6 filed->commit (min) |
|---|---|---:|---|---:|---:|
| git2 | 08:44:08 | <=21.4 (fresh bound) | 10:43:21 | 119.22 | 20.93 |
| git22 | 08:44:40 | 98.2 | 10:44:13 | 119.55 | 111.00 |
| git23 | 08:44:46 | 98.3 | 10:44:29 | 119.72 | 111.23 |
| git28 | 08:44:50 | 98.3 | 10:44:21 | 119.52 | 111.07 |
| git29 | 08:44:23 | 97.9 | 10:44:23 | 120.00 | 111.07 |
| git30 | 08:44:20 | 97.8 | 10:44:36 | 120.27 | 111.27 |

Five seats with wave-2 legs distinguishable only by 0.5 min (97.8-98.3) have wave-6
filed legs distinguishable only by 0.27 min (111.00-111.27). The sixth (git2) differs
on both clocks because its wave-6 row was **fresh** (filed 10:22Z, 20.93 min leg), not
because of a seat trait: its wave-2 row was also fresh (<=21.4 min bound). All six
returned **119.22-120.27 min** after their wave-2 commit (median 119.63) - the batch
period, not a per-seat rhythm.

### Within-batch order is not filing order

Spearman rho(filed order, commit order) is **+0.7 (C1, n=5), -0.8 (C2, n=4), -0.5
(C3, n=3)** - the sign flips across batches and n is tiny. Examples: in C2, git50
filed last (10:33:38Z) commits first (10:58:11Z) and git5 filed first (10:33:32Z)
commits last (10:58:46Z); in C3, git24 filed first (08:24:03Z) commits last (11:13:07Z).
The batch, not a per-row filing rank, decides landing order.

## Findings

**F1. Wave-6 is three batch openings, not 13 seat paces.** C1/C2/C3 hold 6/4/3
landings in commit spans of 75/35/9 s, separated by 13 m 35 s and 14 m 12 s; the two
waits are 93.3% of the 29 m 46 s wave span. A lead who reads the wave as 13 independent
paces is measuring 13 points inside three sweeps.

**F2. The row's filing cohort / fill round, not the seat, sets the pace clock.**
Fill15-cycle383 -> C1 (5/5, 111.07 min), fill4-cycle393 -> C2 (4/4, 24.89 min),
fill9 -> C3 (3/3, 168.88 min), fill4-cycle392 -> C1 (1/1, 20.93 min). Within a
same-fill group the filed->commit spread is 16 s (C1 five) to 41 s (C2 four), while
across groups it is 20.93-169.07 min. The 08:24-08:43Z fill9 rows land last even
though they filed before the 08:53Z rows, so filing time alone is not the predictor -
the fill round's queue/pass is.

**F3. The seat clock is cadence, not a seat trait.** Five seats return in 30.07 min
(spread 0.44), five more in 119.72 min (spread 0.75), and the same six seats that
shared the wave-2 batch return 119.22-120.27 min after it. The near-constant gaps are
the wave/batch schedule; a single pair of waves cannot separate a seat period from the
schedule.

**F4. Prior-wave pace does not carry a rank into wave 6.** The five wave-2 seats had
wave-2 legs 97.8-98.3 min (spread 0.5) and wave-6 legs 111.00-111.27 (spread 0.27);
the sixth seat, git2, had a fresh-row bound in both waves (<=21.4 -> 20.93). No seat
moved relative to its cohort; the row changed, not the seat. Wave-2's compressed
97-98 min is not a wave-6 budget (wave 6 spans 20.93-169.07 min across cohorts).

**F5. The long tail is censoring, not slowness.** The two longest return gaps belong
to the HELP-blocked seats git21 (367.85 min) and git24 (368.80 min) named in the
brief's blocked12; git26's 178.32 min is unexplained in-clone. They still land in one
9 s batch at 11:13, which is the shape of a sweep releasing several rows at once, not
three seats independently finishing work.

## Ranked recipe: judging pace in a multi-batch wave (first = do first)

| Rank | Rule | Deciding numbers |
|---|---|---|
| 1 (WINNER) | **Budget a returning seat's wave-6 pace from its row's filing cohort and the landing batch - never from the seat's prior-wave leg. A row filed in the 10:22-10:33Z window lands in the next batch at 20.9-25.2 min; a row filed 08:53Z lands at ~111 min; a wave-2 returnee's next old-row landing is ~120 min after its wave-2 commit. Do not re-route inside the observed batch cadence (13 m 35 s-14 m 12 s) or before its cohort's observed leg.** | Five fill15 seats: 111.00-111.27 min (0.27 spread); four fill4-cycle393: 24.55-25.23 (0.68); git2 fresh: 20.93. Three batches 6/4/3 in 75/35/9 s, 93.3% of the wave span between them. Six wave-2 returnees 119.22-120.27 min after wave-2. |
| 2 | **Read the wave as batch openings and quote the batch time with its span, not a per-seat landing time. Wait one batch interval past a cohort's observed leg before calling a row slow.** | C1 10:43:21-10:44:36 (75 s), C2 10:58:11-10:58:46 (35 s), C3 11:12:58-11:13:07 (9 s); inter-batch gaps 815 s and 852 s. Within-batch rho(filed, commit) = +0.7/-0.8/-0.5 - no stable order. |
| 3 | **Use fill round + filing time as a cohort prior for ordering attention (13/13 mapping), never as a slow-call threshold by itself: a fill9 row can be late because a HELP block or a queue holds it, not because the seat is slow.** | Fill map 13/13; but git21/git24 are blocked12 seats (367.85/368.80 min return) and git26 (178.32) is unexplained - three different causes behind one "late" label. |
| 4 (REJECTED) | **Predict wave-6 pace from the seat's earlier wave leg or seat identity (fast seat stays fast).** | Five wave-2 seats had 97.8-98.3 min legs (0.5 spread) and 111.00-111.27 wave-6 legs (0.27 spread); git2, which shared the wave-2 batch, split to 20.93 on a fresh row. The between-seat variance is smaller than the between-cohort variance (0.27-0.5 vs 20.9-169.1 min). |
| 5 (REJECTED) | **Carry wave-1's 37.8 min, wave-2's 97.9 min or wave-5's 79.8 min as the wave-6 budget or slow threshold.** | Wave 6's 13 rows span 20.93-169.07 min in three cohorts (medians 111.07/24.89/168.88); the earlier medians sit inside that range but describe different cohorts. Thresholds are per-wave pass readings (`studies/git4-claim-to-landed-wave-1214.md`, 2026-12-14), never constants. |

Winner: rule 1. It is the only rule the three clocks support: the same seat changes
leg when its row's cohort changes (git2 20.93 vs its 30-min return; five fill15 seats
111.07), while seats with different histories share a batch minute. Rule 2 is the
instrument that keeps a lead from quoting a false per-seat time; rule 3 sequences
attention without turning a fill label into a blame label; rules 4-5 are rejected on
this cohort's own spread, not on taste.

Measurable check for the winner (follow-up row): at the next wave with >=10 seats,
split commits on gaps >5 min. If same-fill seats inside a batch again have a
filed->commit spread <2 min, across-batch spreads >10 min, and the seats' prior-wave
legs do not separate their next-wave legs, rule 1 holds. Any re-route issued inside a
batch's own commit span, or before its cohort's observed leg plus one batch interval,
that then lands in that batch counts as a false slow call against the rule.

## Limits / unscanned scope (stated honestly)

- **L1. Claim/SEEN/READY instants are NIC.** `burst/supervisor.py:102-106` drops note
  `at` (re-read 2026-12-14), so filed->commit is an upper bound on claim->commit; the
  true seat-work leg is shorter by the unknown claim delay. No claim->landed point is
  reported.
- **L2. Hub window vs commit window.** The brief's 10:46-11:15Z is tier B (hub LANDED);
  the measured commits are 10:43:21-11:13:07Z (tier C). Git2's commit precedes 10:46Z
  by 2m39s, inside the 139-181 s commit->LANDED bracket of the prior 10:15Z batch
  (`studies/git46-wave5-seat-latency-1214.md`, `c9c1553`, 2026-12-14), but per-row note
  lag is unscanned.
- **L3. n=13, one wave, one day.** Cluster medians, spreads and rates describe this
  cohort; they are not fleet rates. The three-batch shape is this wave's reading, not
  a constant.
- **L4. The long band is censored, not measured.** git21 and git24 are in the brief's
  blocked12 (2026-12-14); their 367.85/368.80 min return gaps measure the block, not
  the seat's work. git26's 178.32 min has no in-clone session log; it is stated as
  unexplained.
- **L5. Batch membership is a commit-timestamp split, and hub order inside a batch is
  unassigned.** The batch spans are 9-75 s; commit order is the only order measured.
  Within-batch Spearman values (n=5/4/3) are descriptive, not a test.
- **L6. Fill labels are commit-subject strings**, not hub states; git2's
  `fill4-cycle392` differs from the four `fill4-cycle393` seats by one round. The
  13/13 mapping is to these labels plus the filing cohort.
- **L7. "Seat pace" and "queue/pass" cannot be fully separated for old rows** without
  claim instants; the within-group spreads (16-41 s) bound any residual seat/work
  variance at that scale, but a late claim inside a cohort would be invisible here.
- **L8. Nomenclature.** The four commits in C2 label their content "wave5" in their
  subjects (git5/git25/git49/git50); this study follows the brief's wave-6 cohort label
  (13 landings, 10:46-11:15Z) and does not renumber the day's waves.
- **L9. Not duplicated.** Wave-2 pace (`39f6dae`), wave-5 latency (`c9c1553`), batch
  synchrony (`81d7642`), wave-2 claim rhythm (`69a590d`) and post-land refill
  (`b1dcd76`) are cited gap-only; refill source/timing, HELP-escape latency and
  verdict ordering are other seats' allocations.
- **L10. FILES parse.** The brief's per-seat FILES bullet (`- git29: studies/...`)
  makes `files_of` return `['git29', 'only']` (measured this run), so the literal path
  is named by the brief's DONE WHEN and CHECK; this one file is the only change.

## Dated sources (reference date 2026-12-14; tool sources within 60 d)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's brief (t_2612141134442eb045): 13 seats, hub window 10:46-11:15Z, probe 11:17Z, blocked12 incl. git21/git24, zero-open list, 13 new since 10:33:50Z BASE | 2026-12-14 | tool (60 d) | Cohort, hub window, probe, block context |
| S2 | `git log --all` measured this run at HEAD `f8b0d92` (11:13:07Z): the 13 commits and shas above; prior landings per seat; batch spans and gaps | 2026-12-14 | tool (60 d) | All tier-C times, return gaps, batch spans |
| S3 | `tests/test_git29_seat_wave2_pace_1214.py` (landed `39f6dae` 10:44:23Z): wave-2 batch commits 08:43:50-08:44:50Z, 14 seats, legs 97.3-98.3 min mid-anchor; git2 fresh bound <=21.4 min | 2026-12-14 | tool (60 d) | Wave-2 cross-check, six-seat comparison |
| S4 | `studies/git46-wave5-seat-latency-1214.md` (landed `c9c1553` 11:36:01Z): wave-5 10:15Z batch, 4 rows, filed->commit 53.3-80.2 min, one 34 s pass, commit->LANDED 139-181 s | 2026-12-14 | tool (60 d) | Commit->LANDED bracket, prior-wave context |
| S5 | `studies/git4-claim-to-landed-wave-1214.md` (2026-12-14): three-clock trap; wave-1 passes 30.7/50.9 min; age does not predict landing pass | 2026-12-14 | tool (60 d) | Clock discipline, rejected thresholds |
| S6 | `tests/test_git46_wave2_claim_rhythm_1214.py` (landed `69a590d` 10:13:35Z): wave-2 claim window 07:04-07:09Z, 7 passes, median claim->commit 82.7-87.7 min, gaps 5.2-15.0 min | 2026-12-14 | tool (60 d) | Wave-2 context, pass-cadence precedent |
| S7 | `studies/git25-pulse-release-outcomes-1214.md` (landed `5fd90f1` 10:58:18Z): commit->LANDED split 321 s/1011 s; squash batch windows 09:12:57-09:14:13Z and 09:30:15-09:32:01Z | 2026-12-14 | tool (60 d) | Batch/sweep precedent, note-lag context |
| S8 | `burst/supervisor.py:102-106` (read 2026-12-14): `notes_of` drops event `at`; claim/SEEN/READY seconds are not in this clone | 2026-12-14 | tool (60 d) | Why claim instants are NIC |
| S9 | `studies/git32-pulse-claim-lag-1214.md` (2026-12-14): tier-B clock discipline and row-id filed decode | 2026-12-14 | method (2 y) | Decode and tier method |

In-threshold tally: 9 dated sources, 2026-12-14 (all within 60 days for tool rows;
method row within 2 years).

## CHECK

Brief CHECK: `test -f studies/git29-seat-wave6-pace-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git29-seat-wave6-pace-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git29-seat-wave6-pace-1214.md --today 2026-12-14` (expect exit 0, no STALE line).

Scope: `git status --porcelain` shows only `studies/git29-seat-wave6-pace-1214.md` added (the pre-existing harness `opencode.json` edit is restored, never committed).

## FILES

studies/git29-seat-wave6-pace-1214.md (new, this file only)
