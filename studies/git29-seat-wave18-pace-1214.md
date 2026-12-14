# SL-GOAL study: git29 seat wave-18 pace - one 15-minute sweep, not two seat paces

Slug: `git29-seat-wave18-pace-1214` · Seat: git29 · Row: t_261214145109d1f6ae · Fill 2, cycle412

Study date: 2026-12-14. Cohort: the 2 landings that emptied seats git9 and git29 at
2026-12-14T14:45:01Z (this row's brief, tier B): git9 row `t_261214132042b62e95`, git29 row
`t_261214122046555ce4`, proofs PASS. Their commits are 14:43:07Z and 14:43:10Z (tier C);
the brief's hub window leads the commits by 111-114 s (see L3).

FILES: studies/git29-seat-wave18-pace-1214.md (new, this file only)

## STUDY note (5 parts, written before the first edit on this row)

- **ASKS:** one 15-60 minute study for seat git29 in fill2 cycle412. For the 2 landings
  that emptied wave-18 seats (git9, git29), what was each seat's pace on the row clock
  (filed->commit), the seat clock (return gap from its own previous landing) and the wave
  clock (commit batch), is wave-18 one sweep or two independent paces, and which clock
  should a lead budget from? End in a ranked rule with deciding numbers. Deliverable is
  this one file; no code, no other study, no engine/bot edit.
- **BEST:** reuse-after-audit, extend the gap. Predecessors own adjacent facets:
  `studies/git29-seat-wave8-pace-1214.md` (landed `b725b74` 14:43:07Z, 2026-12-14: wave 8
  was one 26 s batch, n=8, filed->commit 20.57-200.37 min), `studies/git29-seat-wave6-pace-1214.md`
  (landed `5cfa091` 12:13:38Z, 2026-12-14: wave 6 was three batches, 13/13 filing-cohort
  map, inter-batch 13.58/14.20 min), `studies/git4-claim-to-landed-wave-1214.md`
  (2026-12-14: the three-clock trap), and `studies/git32-pulse-claim-lag-1214.md`
  (2026-12-14: tier-D row-id filed decode). Gap owned here: nobody has timed the
  **14:43:07-10Z wave** or joined it to the afternoon's inter-batch cadence; this study
  prices wave-18 (n=2) inside the 12-batch, 11-gap afternoon sequence (11:58:01-14:43:10Z)
  and asks whether the same ~15 min period that separated waves 6's batches still holds
  when a wave collapses to 2 landings in 3 s.
- **DATA:** tier B (this row's brief, 2026-12-14): 2 seats, hub LANDED 14:45:01Z, proofs
  PASS, blocked13 cited (git1,2,9,10,13,14,16,19,21,24,27,40,42), zero-open git9,29,
  scoped landed >=1759. Tier C (measured this run): `git log --all` committer epochs;
  the 12 seat-attributed commit batches B01-B12 and their spans; each wave-18 seat's
  previous landing; the 11 inter-batch gaps. Tier D: row-id filed decode, first 12 digits
  as YYMMDDHHMMSS. Tier M: medians, ranges and ratio-to-span recomputed with stdlib
  `datetime`/`statistics` this run. Per-seat hub claim/SEEN/READY instants are NIC:
  `burst/supervisor.py:102-106` drops event `at` (re-read 2026-12-14).
- **PLAN:** (1) fix the wave-18 cohort and confirm it is one commit batch; (2) build the
  per-seat filed / return / type table; (3) build the 12-batch afternoon table and its 11
  inter-batch gaps; (4) band by batch, row clock and return gap; (5) test whether the two
  seats' large row/return spreads collapse into the 3 s span; (6) rank the rules with
  deciding numbers; (7) state limits/unscanned scope; (8) checker runs the brief CHECK
  and the full suite.
- **DONE-10/10:** file exists and is non-empty; brief CHECK
  `test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git29-seat-wave18-pace-1214.md) -ge 5`
  passes; question, method (row sets + time fields + bands), results tables with n +
  medians/ranges, ranked recipe with a named winner and deciding numbers, and
  limits/unscanned scope are all present; `git status` shows only this one new file
  (the harness `opencode.json` edit is restored, never staged); full suite green.

Stand-down: `studies/git29-seat-wave18-pace-1214.md` did not exist before this round
(checked 2026-12-14). Wave 6 (`5cfa091`), wave 8 (`b725b74`), the three-clock trap
(`git4`), the row-id decode (`git32`) and the git9 sibling study (`d80040d`, below) are
cited gap-only, not duplicated. The older `studies/*wave18*` files from 2026-12-10 are a
different day's wave numbering and are not reused.

## Question

Two seats were emptied at the 2026-12-14T14:45:01Z probe when rows `t_261214132042b62e95`
(git9) and `t_261214122046555ce4` (git29) landed (this row's brief, proofs PASS); their
commits are 14:43:10Z and 14:43:07Z. **What was each seat's wave-18 pace, is wave-18 one
sweep or two independent paces, and which clock decides the landing - the row the seat
held (filed->commit), the seat's own return from its previous landing, or the landing
batch?**

Pace is defined on three clocks, never pooled: (a) **row clock** - filed->commit;
(b) **seat clock** - the same seat's previous landing->this landing (return gap);
(c) **wave clock** - the commit batch and the inter-batch period it joins. Claim->commit
is not reported as a point because claim instants are NIC in this clone
(`burst/supervisor.py:102-106`, re-read 2026-12-14); filed->commit is an upper bound on it.

## Method

Row set (all times UTC, 2026-12-14):

- **W18 cohort (primary, n=2):** exactly the brief's 2 seats. Each seat has exactly one
  wave-18 commit. Commits: git29 `b725b74` 14:43:07Z, git9 `d80040d` 14:43:10Z (tier C,
  `git log --all`, measured this run). Row subjects: git29 `SL-GOAL study git29
  seat-wave8-pace [fill6-cycle397]`, git9 `SL-GOAL study git9 blocked-seat-recovery-wave12
  [fill7-cycle403]`.
- **Filed (tier D):** first 12 digits of the row id as YYMMDDHHMMSS, the decode discipline
  used by `studies/git32-pulse-claim-lag-1214.md` (2026-12-14). git29
  `t_261214122046555ce4` -> 12:20:46Z; git9 `t_261214132042b62e95` -> 13:20:42Z.
- **Previous landing (tier C):** the latest other commit attributed to that seat ("burst
  agent gitNN") before its wave-18 commit, read from the same `git log --all`. Return gap
  = wave-18 commit - previous landing. git29 previous `5cfa091` 12:13:38Z; git9 previous
  `23bcb00` 11:58:01Z.
- **Afternoon comparison set (tier C):** the 12 seat-attributed commit batches from
  11:58:01Z to 14:43:10Z. A batch splits when the gap inside the wave exceeds 5 min. Only
  commits whose subject carries "burst agent gitNN" are counted, so harness recovery
  commits that re-commit an agent's uncommitted files are excluded (L5). The 12 batches
  hold n=1-15 and span 0-47 s; their 11 inter-batch gaps are the wave-clock reading.
- **Bands (named before computing):**
  - **Commit batch:** a gap >5 min inside the sequence splits batches; this yields B01-B12.
  - **Inter-batch gap:** the start of a batch minus the end of the previous batch; the
    wave-clock measurement.
  - **Row clock:** <60 min, 60-120 min, >120 min.
  - **Return gap:** <60 min, 60-150 min, >150 min.
- **Hub clock (tier B):** the brief's LANDED 14:45:01Z leads the commits 14:43:07-10Z by
  111-114 s. The landable comparison is the sibling wave-12 study
  (`studies/git9-blocked-seat-recovery-wave12-1214.md`, landed `d80040d` 14:43:10Z,
  2026-12-14): its hub LANDED window 13:15:50-13:16:37Z maps to its own commits
  13:13:16-13:13:33Z, a 154-184 s lead. Together the two waves put the hub LANDED clock
  111-184 s behind the commit clock.
- **Medians** are ordinary medians of the stated n; ranges are min-max. Ratios are
  spread-to-span, computed explicitly; they are descriptive, not tests.

## Results

### Per-seat wave-18 pace (n=2, UTC 2026-12-14)

| Seat | Commit | Sha | Row id (D) | Filed (D) | Filed->commit (min) | Previous landing (C) | Return gap (min) | Row type |
|---|---|---|---:|---:|---:|---|---:|---|
| git29 | 14:43:07 | `b725b74` | `t_261214122046555ce4` | 12:20:46 | **142.35** | 12:13:38 `5cfa091` | **149.48** | GOAL seat-wave8-pace |
| git9 | 14:43:10 | `d80040d` | `t_261214132042b62e95` | 13:20:42 | **82.47** | 11:58:01 `23bcb00` | **165.15** | GOAL blocked-seat-recovery-wave12 |

The two rows were filed 59 m 56 s apart (12:20:46Z vs 13:20:42Z) and their row clocks
differ by **59.88 min** (142.35 vs 82.47, ratio **1.73x**); their return gaps differ by
**15.67 min** (149.48 vs 165.15, ratio **1.10x**). Yet their commits are **3 s apart**.
The seat with the longer row clock (git29) still lands inside the same sweep as the seat
with the shorter one (git9), and the seat with the longer return gap (git9) lands after,
not before, the other.

### The 12-batch afternoon sequence (tier C, 11:58:01-14:43:10Z)

| Batch | Window (UTC) | n | Span | Inter-batch gap (min) | Seats | Row clock median (range, min) | Boundary shas |
|---|---|---:|---:|---:|---|---|---|
| B01 | 11:58:01-11:58:48 | 15 | 47 s | - | git9,41,50,5,6,2,15,30,17,26,6,21,23,8,24 | 24.18 (23.27-214.53) | `23bcb00`..`9634ba6` |
| B02 | 12:13:12-12:13:38 | 8 | 26 s | 14.40 | git3,1,13,11,14,18,7,29 | 126.00 (20.57-200.37) | `30f9010`..`5cfa091` |
| B03 | 12:28:08-12:28:26 | 6 | 18 s | 14.50 | git19,22,28,25,7,6 | 53.63 (20.52-188.65) | `fced390`..`9dc98a1` |
| B04 | 12:43:04-12:43:07 | 2 | 3 s | 14.63 | git43,4 | 177.47 (155.22-199.73) | `5f61476`..`8b19f86` |
| B05 | 12:58:03-12:58:09 | 4 | 6 s | 14.93 | git37,49,7,47 | 126.79 (35.22-179.87) | `2126033`..`c617c3a` |
| B06 | 13:13:16-13:13:33 | 7 | 17 s | 15.12 | git36,31,40,18,35,11,3 | 185.52 (52.65-233.97) | `0641f4b`..`30de340` |
| B07 | 13:28:26-13:28:34 | 4 | 8 s | 14.88 | git7,3,32,4 | 133.25 (20.35-248.97) | `145de2b`..`13eb48a` |
| B08 | 13:43:12-13:43:12 | 1 | 0 s | 14.63 | git13 | 82.52 (82.52-82.52) | `d8fa15f`..`d8fa15f` |
| B09 | 13:58:05-13:58:15 | 3 | 10 s | 14.88 | git39,40,14 | 97.55 (37.35-230.28) | `f9f7f59`..`877bc5c` |
| B10 | 14:13:04-14:13:16 | 6 | 12 s | 14.82 | git11,33,35,48,13,44 | 148.85 (22.68-255.03) | `762162f`..`3f4e5b6` |
| B11 | 14:28:05-14:28:06 | 2 | 1 s | 14.82 | git43,18 | 82.62 (67.33-97.92) | `c7736a5`..`df36bff` |
| **B12 = W18** | **14:43:07-14:43:10** | **2** | **3 s** | **15.02** | **git29,9** | **112.41 (82.47-142.35)** | **`b725b74`..`d80040d`** |

B01 holds 15 commits from 14 distinct seats (git6 commits twice); the count is
commits, not seats. All shas are tier C (`git log --all`, measured this run).

### The wave clock: 11 gaps in 14.40-15.12 min, while n and span move 15-fold

| Measure | n | Value |
|---|---:|---|
| Inter-batch gaps | 11 | **14.40-15.12 min**, median **14.82**, mean 14.79, spread **0.72 min (43 s)** |
| Batch span | 12 | 0-47 s (B01 47 s, B02 26 s, B03 18 s, B06 17 s, B10 12 s, B09 10 s, B07 8 s, B05 6 s, B04/B12 3 s, B11 1 s, B08 0 s) |
| Batch size | 12 | n=1-15 (median 4) |
| Wave-window budget | 1 | total 11:58:01-14:43:10 = **9 909 s**; spans sum to **151 s (1.5%)**; inter-batch waits = **9 758 s (98.5%)** |

Deciding shape: **98.5% of the 2 h 45 m wave window is inter-batch waiting, and that
waiting is a ~15 min metronome (14.40-15.12 min, spread 43 s).** The batch spans (0-47 s)
and batch sizes (1-15) vary by 25x and 15x, but the period does not. Wave-18 is B12 and
opens **15.02 min** after B11, inside the measured band; its 3 s span is the smallest
non-zero span in the sequence, not an outlier in time.

### Row clock vs sweep clock (the wave-18 collapse)

| Seat | Row clock (min) | Return gap (min) | Commit | Within-batch rank |
|---|---:|---:|---|---:|
| git29 | 142.35 | 149.48 | 14:43:07 | 1 |
| git9 | 82.47 | 165.15 | 14:43:10 | 2 |

- Row-clock spread **59.88 min = 3 593 s** is **1 198x** the 3 s batch span.
- Return-gap spread **15.67 min = 940 s** is **313x** the 3 s batch span.
- The older row (git29, filed 12:20:46Z) commits first by 3 s; the seat with the longer
  return gap (git9, 165.15 min) commits second by 3 s. Neither ordering is a pace signal
  at n=2 - both are one sweep.

### Wave-18 against the prior single/multi-batch waves

| Wave | Cohort | Batches | n | Batch span | Inter-batch gap | Filed->commit median (range, min) |
|---|---|---:|---:|---:|---|---|
| W6 (`5cfa091`) | 13 seats | 3 (C1/C2/C3) | 13 | 75 / 35 / 9 s | 13.58 / 14.20 min | 111.07 (20.93-169.07) |
| W8 (`b725b74`) | 8 seats | 1 | 8 | 26 s | - | 125.99 (20.57-200.37) |
| **W18 (B12)** | **2 seats** | **1** | **2** | **3 s** | **15.02 min from B11** | **112.41 (82.47-142.35)** |

The period is the stable number: W6's 13.58/14.20 min gaps, W8's single sweep and W18's
15.02 min gap from B11 all sit in the same ~14-15 min afternoon cadence (B01-B12:
14.40-15.12 min). The count (13 -> 8 -> 2) and the span (75/35/9 -> 26 -> 3 s) are not
stable and must not be carried across waves.

### Return-gap bands (n=2)

| Band | n | Seats | Return-gap median (min) | Range (min) |
|---|---:|---|---:|---:|
| 60-150 | 1 | git29 | 149.48 | 149.48-149.48 |
| >150 | 1 | git9 | 165.15 | 165.15-165.15 |

Both seats returned ~2.5 h after their own previous landing (149.48 and 165.15 min), and
both landed in the same 3 s sweep. The return band is "mid-long"; it does not separate the
two seats' landing slot.

## Findings

**F1. Wave-18 is one sweep, not two seat paces.** The 2 commits fall in 14:43:07-14:43:10Z
(3 s). The row clocks differ by 59.88 min (1 198x the span) and the return gaps by
15.67 min (313x the span), yet both rows land inside the same 3 s opener. A lead who reads
wave-18 as two independent paces is measuring two points inside one sweep.

**F2. The wave clock is a ~15 min afternoon metronome.** The 11 inter-batch gaps from
11:58:01Z to 14:43:10Z are 14.40-15.12 min (median 14.82, spread 43 s), while batch spans
run 0-47 s and batch sizes 1-15. Wave-18 opens 15.02 min after B11. The wave clock, not
the count or the span, is the number that repeats.

**F3. Wave-18 lands on schedule, not late.** Both wave-18 rows are long studies (82.47 and
142.35 min row clocks; 149.48 and 165.15 min returns), but B12 opens in the next measured
slot (15.02 min after B11). The length of the row or the return gap does not add a slot;
the sweep does. This is consistent with wave 6 (three batches, 13/13 filing-cohort map)
and wave 8 (one 26 s sweep), and it extends them: the cadence survives even when a wave
carries only 2 landings.

**F4. The seat clock is cadence, not a seat trait.** The two seats' return gaps converge
(149.48 vs 165.15, 1.10x) more tightly than their row clocks (142.35 vs 82.47, 1.73x),
and both land in the same 3 s. Two seats cannot establish a per-seat period; what they
show is that both were served on the same queue cadence. The seat's prior-wave leg does
not predict its wave-18 slot.

**F5. The sweep collects out of filing order.** git29 filed 59 m 56 s before git9
(12:20:46Z vs 13:20:42Z) but commits 3 s after it (14:43:07Z vs 14:43:10Z). At n=2 this is
a description, not an ordering test; the point is that the older row did not get a
materially earlier slot. The batch collects, it does not sort by age.

## Ranked recipe: judging pace in wave 18 (first = do first)

| Rank | Rule | Deciding numbers |
|---|---|---|
| 1 (WINNER) | **Budget a returning seat's landing from the ~15 min sweep period and the batch, never from its row clock or its return gap. Wave-18 is B12 of a 12-batch afternoon sequence; it opens 15.02 min after B11 (14:28:06Z), and the 11 inter-batch gaps are 14.40-15.12 min (median 14.82, spread 0.72). The two seats' row clocks (82.47 vs 142.35) and returns (149.48 vs 165.15) differ far more than their 3 s commit span.** | 11 gaps 14.40-15.12 min; row spread 59.88 min = 1 198x span; return spread 15.67 min = 313x span; wave-18 gap 15.02 min. |
| 2 | **Do not call a seat slow inside its own sweep period. Wait one measured period (14.40-15.12 min) past readiness before a slow-call; a long row clock or a ~2.5 h return is normal when the next slot is the first one after the study finishes.** | Both W18 seats have long clocks (82-142 min rows, 149-165 min returns) and land 3 s apart; the prior slot B11 was 14:28:05-06Z and the next B12 14:43:07-10Z. |
| 3 | **Quote the slot with its n and span, not a per-seat time. A wave can hold 1-15 rows in 0-47 s, so the count and span are per-sweep readings; only the period is stable.** | B01-B12: n=1-15, spans 0-47 s; W6 6/4/3 in 75/35/9 s; W8 8 in 26 s; W18 2 in 3 s. |
| 4 (REJECTED) | **Predict a seat's next landing from its prior-wave leg or seat identity (fast seat stays fast).** | git29's wave-6 leg was 111.07 min and its wave-18 leg 142.35 min (1.28x); the two W18 seats' returns differ by 15.67 min but their legs by 59.88 min, and both land in 3 s. |
| 5 (REJECTED) | **Carry wave-8's 26 s / 8-landing single batch or wave-6's 3-batch / 13-landing model as the wave-18 budget.** | W18 is n=2 in 3 s; the count varies 7.5x (2 -> 8 -> 13) and the span 25x (3 -> 26 -> 75 s) while the ~15 min period holds. Thresholds are per-wave readings, never constants (`studies/git4-claim-to-landed-wave-1214.md`, 2026-12-14). |

Winner: rule 1. It is the only rule the three clocks support: the same 3 s batch holds a
1 198x row-clock spread and a 313x return-gap spread, so neither the row nor the seat can
be the deciding clock, and the 15.02 min gap from B11 sits inside the 11-gap 14.40-15.12
min band. Rule 2 stops a lead from issuing a slow-call inside a sweep that is on schedule;
rule 3 keeps the instrument honest about n and span; rules 4-5 are rejected on this
cohort's own spreads and on the prior waves' differing counts, not on taste.

Measurable check for the winner (follow-up row): at the next afternoon wave, split commits
on gaps >5 min and measure the inter-batch gap. If it stays in 14-16 min while n and span
vary, rule 1 holds. Any re-route issued inside a batch's own sweep period that then lands
in that batch counts as a false slow-call against the rule.

## Limits / unscanned scope (stated honestly)

- **L1. Primary n=2, one afternoon, one day.** The 12-batch sequence gives 11 gaps, but
  they are one clone's 2026-12-14 afternoon. The 15-min cadence is that phase's reading,
  not a day-long constant: the 11:13:07Z (B/C3) to 11:45:03Z gap was 31 m 56 s. Wave-18's
  shape is not a fleet rate.
- **L2. Claim/SEEN/READY instants are NIC.** `burst/supervisor.py:102-106` drops note `at`
  (re-read 2026-12-14), so filed->commit is an upper bound on claim->commit; the true
  seat-work leg is shorter by the unknown claim delay. No claim->landed point is reported.
- **L3. Hub window vs commit window.** The brief records LANDED 14:45:01Z (suffixed
  "-04"); the measured commits are 14:43:07-14:43:10Z, a **111-114 s** lead. The sibling
  wave-12 study (`studies/git9-blocked-seat-recovery-wave12-1214.md`, landed `d80040d`
  14:43:10Z, 2026-12-14) puts its hub window 13:15:50-13:16:37Z over commits
  13:13:16-13:13:33Z, a 154-184 s lead; the two waves bracket the hub clock at 111-184 s.
  I treat 14:45:01 as the LANDED instant for the 14:43 commits; the "-04" suffix is noted
  as ambiguous and not used as a timezone shift.
- **L4. Row-id decode is a filing stamp, not a claim stamp.** The first 12 digits of the
  row id (tier D) are read as YYMMDDHHMMSS per `studies/git32-pulse-claim-lag-1214.md`
  (2026-12-14). If the board files and claims at different instants, the row clock is an
  upper bound from filing.
- **L5. Batch membership is a commit-subject split, and off-sweep commits are excluded.**
  Only subjects carrying "burst agent gitNN" are batched. Three harness recovery commits
  are excluded: `45ca70c` 13:45:58Z (git10 study, also touches the harness config),
  `4b2cc66` 14:49:57Z (git45 study, after B12), and the "left changes uncommitted" commits
  `3e6e8ab`/`3e967fa` 14:01-14:03Z. Including `45ca70c` would make the 13:43->13:58 gap
  12.12 min; the tight 14.40-15.12 min band is specifically the seat-attributed landings.
  The next sweep after B12 (about 14:58) is outside the measured window.
- **L6. B01 counts commits, not seats.** B01 holds 15 commits from 14 distinct seats
  (git6 commits twice, `9ce9007` 11:58:17Z and `02c982e` 11:58:37Z). All batch counts in
  the table are commit counts.
- **L7. Row types are commit-subject strings, not hub states.** Both wave-18 rows are
  SL-GOAL studies, whose row clocks include study-writing time; that may be longer than
  other row types. The sweep conclusion holds on the two measured clocks, not on the label.
- **L8. Not duplicated.** Wave 6 (`5cfa091`), wave 8 (`b725b74`), the three-clock trap
  (`git4`), the row-id decode (`git32`), the wave-5 latency
  (`studies/git46-wave5-seat-latency-1214.md`, `1842b1f`) and the NIC note limit
  (`burst/supervisor.py`) are cited gap-only. The git9 sibling allocation for this fill
  (blocked-seat recovery wave-18) is a different question and is not duplicated; its
  landed wave-12 file is used only for the hub-clock mapping.

## Dated sources (reference date 2026-12-14; tool sources within 60 d)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's brief (t_261214145109d1f6ae): 2 seats, hub LANDED 14:45:01Z, proofs PASS, blocked13, zero-open git9,29, scoped landed >=1759 | 2026-12-14 | tool (60 d) | Cohort, hub window, proof context |
| S2 | `git log --all` measured this run at base `d80040d` (14:43:10Z): the 2 wave-18 commits and shas; the 12 batches B01-B12; all inter-batch gaps; each wave-18 seat's previous landing | 2026-12-14 | tool (60 d) | All tier-C times, batches, return gaps |
| S3 | `studies/git29-seat-wave8-pace-1214.md` (landed `b725b74` 14:43:07Z): wave 8 = one 26 s batch, n=8, filed->commit 20.57-200.37 min; three-clock method | 2026-12-14 | tool (60 d) | Wave-8 contrast, clock discipline |
| S4 | `studies/git29-seat-wave6-pace-1214.md` (landed `5cfa091` 12:13:38Z): wave 6 = three batches 6/4/3 in 75/35/9 s, inter-batch 13.58/14.20 min, 13/13 filing-cohort map | 2026-12-14 | tool (60 d) | Wave-6 contrast, period precedent |
| S5 | `studies/git9-blocked-seat-recovery-wave12-1214.md` (landed `d80040d` 14:43:10Z): hub LANDED window 13:15:50-13:16:37Z over commits 13:13:16-13:13:33Z | 2026-12-14 | tool (60 d) | Hub-clock lead bracket (154-184 s) |
| S6 | `studies/git4-claim-to-landed-wave-1214.md` (2026-12-14): three-clock trap; age does not predict the landing pass | 2026-12-14 | tool (60 d) | Clock discipline, rejected thresholds |
| S7 | `studies/git32-pulse-claim-lag-1214.md` (2026-12-14): tier-D row-id filed decode (t_YYMMDDHHMMSS) | 2026-12-14 | tool (60 d) | Filed-time decode method |
| S8 | `studies/git46-wave5-seat-latency-1214.md` (landed `1842b1f` 11:45:03Z): wave-5 10:15Z batch, filed->commit 53.3-80.2 min | 2026-12-14 | tool (60 d) | Prior-wave context, commit->LANDED precedent |
| S9 | `burst/supervisor.py:102-106` (read 2026-12-14): `notes_of` drops event `at`; claim/SEEN/READY seconds are not in this clone | 2026-12-14 | tool (60 d) | Why claim instants are NIC |

In-threshold tally: 9 dated sources, all 2026-12-14 (within 60 days for tool rows).

## CHECK

Brief CHECK: `test -f studies/git29-seat-wave18-pace-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git29-seat-wave18-pace-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git29-seat-wave18-pace-1214.md --today 2026-12-14` (expect exit 0, no STALE line).

Scope: `git status --porcelain` shows only `studies/git29-seat-wave18-pace-1214.md` added (the pre-existing harness `opencode.json` edit is restored, never committed).

## FILES

studies/git29-seat-wave18-pace-1214.md (new, this file only)
