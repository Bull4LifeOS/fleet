# SL-GOAL study: git28 seat wave-20 pace - five seats, one 10-second sweep, three slots late

Slug: `git28-seat-wave20-pace-1214` · Seat: git28 · Row: t_26121415403875aac0 · Fill 5, cycle417

Study date: 2026-12-14. Cohort: the 5 landings that emptied seats git23, git26, git28, git29 and
git30 at the hub window 2026-12-14T15:30:51-15:31:09Z (this row's brief, tier B; proofs PASS).
Their git commits run 15:28:14-15:28:24Z (tier C), a 147-175 s commit->LANDED lead inside the
111-184 s bracket measured for waves 5, 9, 12 and 18 (see L2).

FILES: studies/git28-seat-wave20-pace-1214.md (new, this file only)

## STUDY note (5 parts, written before the first edit on this row)

- **ASKS:** one 15-60 minute study for seat git28 in fill5 cycle417. For the 5 landings that
  emptied wave-20 seats (git23, git26, git28, git29, git30), what was each seat's pace on the
  row clock (filed->commit), the seat clock (return gap from its own previous landing) and the
  wave clock (commit batch), is wave-20 one sweep or five independent paces, which clock decides
  the landing, and why did wave-20 open 45.07 min (three pulse slots) after wave 18? End in a
  ranked rule with deciding numbers. Deliverable is this one file; no code, no other study, no
  engine/bot edit.
- **BEST:** reuse-after-audit, extend the gap. The closest predecessor is my own
  `studies/git28-seat-wave9-pace-1214.md` (landed `b44780f` 15:28:22Z, 2026-12-14: wave 9 was
  one 18 s sweep of 6 seats, filed->commit 20.52-188.65 min, pulse ~14.5 min), then
  `studies/git29-seat-wave18-pace-1214.md` (landed `4ad3eac` 15:28:16Z, 2026-12-14: 12-batch
  afternoon sequence, 11 gaps 14.40-15.12 min, median 14.82). Gap owned here: nobody has timed
  the **15:28:14-24Z batch**, extended the metronome series past its B01-B12 (14:43:10Z), or
  answered why a wave opens **three slots late** - the only afternoon gap >30 min with no
  `Feed:` commit inside it, on the cohort with the longest row clocks measured to date.
  Method borrow: three-clock discipline (`studies/git4-claim-to-landed-wave-1214.md`,
  2026-12-14) and tier-D row-id filed decode (`studies/git32-pulse-claim-lag-1214.md`,
  2026-12-14).
- **DATA:** tier B (this row's brief, 2026-12-14): 5 seats git23/26/28/29/30, hub LANDED window
  15:30:51-15:31:09Z, proofs PASS, zero-open git23,26,28,29,30, scoped landed >=1764, sibling
  allocations named. Tier C (measured this run): `git log --all` committer epochs -> UTC; the 5
  wave-20 commits and shas; each seat's previous landing; all 48 seat-attributed batches on
  2026-12-14 (289 commits, 50 seats) and their 47 inter-batch gaps; the 18 `Feed:` commits and
  their 17 feed->batch leads; the 18 recovery commits excluded. Tier D: row-id filed decode,
  first 12 digits as YYMMDDHHMMSS. Tier M: medians, ranges, ratios and the Spearman rank
  recomputed with stdlib `datetime`/`statistics` this run. Per-seat hub claim/SEEN/READY
  instants are NIC: `burst/supervisor.py:102-106` drops note `at` (re-read 2026-12-14).
- **PLAN:** (1) fix the 5-seat wave-20 cohort and confirm it is one commit batch; (2) build the
  per-seat filed / return / type table; (3) build the day's 48-batch frame and the afternoon
  21-gap series, cross-checked against the wave-18 study's B01-B12; (4) band by batch, row
  clock, return gap and inter-batch gap (tight vs drought), with the Feed commits inside each
  drought; (5) test whether filing order predicts commit order (Spearman); (6) rank the rules
  with deciding numbers; (7) state limits/unscanned scope; (8) checker runs the brief CHECK,
  the freshness tool and the full suite.
- **DONE-10/10:** file exists and is non-empty; brief CHECK
  `test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git28-seat-wave20-pace-1214.md) -ge 5`
  passes; question, method (row sets + time fields + bands), results tables with n +
  medians/ranges, ranked recipe with a named winner and deciding numbers, and limits/unscanned
  scope are all present; `git status` shows only this one new file (the pre-existing harness
  `opencode.json` edit is never staged); full suite green.

Stand-down: `studies/git28-seat-wave20-pace-1214.md` did not exist before this round (checked
2026-12-14). The four sibling wave-20 files - git23 verdict-wave20-ordering, git26
squash-share-wave20, git29 fix-to-landed-wave20, git30 fix-landed-recovery-wave20 - are the
other seats' allocations in fill5 cycle417 and are cited gap-only, not duplicated (L7). My own
wave-9 pace study and git29's wave-18/8/6 pace studies are cited for contrast, not re-derived.

## Question

Five seats were emptied at the 2026-12-14T15:30:51-15:31:09Z probe when their rows landed
(git23, git26, git28, git29, git30, this row's brief, proofs PASS); their commits are
15:28:14-15:28:24Z. **What was each seat's wave-20 pace, is wave-20 one sweep or five
independent paces, which clock decides the landing - and why did wave-20 open 45.07 min (three
pulse slots) after wave 18 instead of on the next slot?**

Pace is defined on three clocks, never pooled: (a) **row clock** - filed->commit; (b) **seat
clock** - the same seat's previous landing->this landing (return gap); (c) **wave clock** -
the commit batch and the inter-batch period it joins. Claim->commit is not reported as a point
because claim instants are NIC in this clone (`burst/supervisor.py:102-106`, re-read
2026-12-14); filed->commit is an upper bound on it.

## Method

Row set (all times UTC, 2026-12-14):

- **W20 cohort (primary, n=5):** exactly the brief's 5 seats. Each seat has exactly one wave-20
  commit. Commits: git30 `fd10910` 15:28:14Z, git29 `4ad3eac` 15:28:16Z, git26 `e2be85b`
  15:28:19Z, git28 `b44780f` 15:28:22Z, git23 `3869654` 15:28:24Z (tier C, `git log --all`,
  measured this run). The brief's 5 seats match the 5 commits' seats exactly.
- **Filed (tier D):** first 12 digits of the row id as YYMMDDHHMMSS, the decode discipline of
  `studies/git32-pulse-claim-lag-1214.md` (2026-12-14). git30 `t_261214121355923ad0` ->
  12:13:55Z; git29 `t_261214145109d1f6ae` -> 14:51:09Z; git26 `t_261214121354d945c7` ->
  12:13:54Z; git28 `t_261214124238911e41` -> 12:42:38Z; git23 `t_261214121350674b10` ->
  12:13:50Z.
- **Previous landing (tier C):** the latest other commit attributed to that seat ("burst agent
  gitNN") before its wave-20 commit, from the same `git log --all`. Return gap = wave-20
  commit - previous landing.
- **Row type (tier C):** commit-subject labels - all 5 rows are SL-GOAL studies.
- **Day frame (tier C):** every seat-attributed commit on 2026-12-14, batched on a >5 min
  internal-gap split: 48 batches, 289 commits, 50 seats. The afternoon phase 11:58:01Z onward
  holds 22 batches and 21 inter-batch gaps; this extends the wave-18 study's 12-batch /
  11-gap series (ended 14:43:10Z) to 18:28:38Z. Recovery commits (subjects without a seat
  attribution, e.g. "the agent left these changes uncommitted") are excluded: 18 on 2026-12-14
  after 11:58Z (L5).
- **Feed commits (tier C):** 18 `Feed: ... filed as board rows` commits on 2026-12-14; 17
  feed->batch leads measured.
- **Bands (named before computing):**
  - **Commit batch:** a gap >5 min inside the sequence splits batches.
  - **Inter-batch gap:** tight 14-16 min; drought >30 min. The day's 47 gaps are split on this
    band before any explanation is attached.
  - **Row clock:** <60 min, 60-120 min, >120 min.
  - **Return gap:** <60 min, 60-210 min, >210 min.
  - **Same-seat:** seats appearing in both wave 18 and wave 20 (git29), and in both wave 9 and
    wave 20 (git28).
- **Medians** are ordinary medians of the stated n; ranges are min-max; ratios are
  spread-to-span, computed explicitly. Spearman rho(filed order, commit order) is descriptive
  at n=5, not a tested coefficient.
- **Hub window (tier B):** the brief's 15:30:51-15:31:09Z is a hub LANDED window; the measured
  commits are 15:28:14-15:28:24Z (tier C). The 147-175 s offset sits inside the 111-184 s
  commit->LANDED bracket of waves 18/12 (111-114 s and 154-184 s,
  `studies/git29-seat-wave18-pace-1214.md` / `studies/git9-blocked-seat-recovery-wave12-1214.md`,
  2026-12-14), wave 5 (139-181 s, `studies/git46-wave5-seat-latency-1214.md`) and wave 9
  (156-162 s, `studies/git28-seat-wave9-pace-1214.md`). Per-row note lag is unscanned.

## Results

### Per-seat wave-20 pace (n=5, UTC 2026-12-14, ordered by commit time)

| Seat | Commit | Sha | Row id (D) | Filed (D) | Filed->commit (min) | Previous landing (C) | Return gap (min) | Row type |
|---|---|---|---:|---:|---:|---|---:|---|
| git30 | 15:28:14 | `fd10910` | `t_261214121355923ad0` | 12:13:55 | **194.32** | 11:58:31 `e223182` | **209.72** | GOAL study |
| git29 | 15:28:16 | `4ad3eac` | `t_261214145109d1f6ae` | 14:51:09 | **37.12** | 14:43:07 `b725b74` | **45.15** | GOAL study |
| git26 | 15:28:19 | `e2be85b` | `t_261214121354d945c7` | 12:13:54 | **194.42** | 11:58:35 `547a293` | **209.73** | GOAL study |
| git28 | 15:28:22 | `b44780f` | `t_261214124238911e41` | 12:42:38 | **165.73** | 12:28:14 `e5d4fb5` | **180.13** | GOAL study |
| git23 | 15:28:24 | `3869654` | `t_261214121350674b10` | 12:13:50 | **194.57** | 11:58:42 `d5c86de` | **209.70** | GOAL study |

### The single batch (n + medians)

| Batch | Commit window (UTC) | n | Span | Filed->commit median (range) | Return-gap median (range) | Row types |
|---|---|---:|---:|---|---|---|
| **W20** | 15:28:14-15:28:24 | **5** | **10 s** | **194.32 (37.12-194.57)** | **209.70 (45.15-209.73)** | GOAL x5 |

Deciding shape: **all 5 landings fall inside one 10 s sweep** - the wave span is the batch.
Filed->commit spans 37.12-194.57 min (5.24x) and return gaps 45.15-209.73 min (4.64x) across
the 5 seats; per-seat, the row clock is 223-1167x and the return gap 271-1258x the 10 s span.
Between-seat variance on both clocks is 2-3 orders of magnitude above the batch span, so no
seat trait survives the sweep: the row filed at 14:51:09Z (git29, 37.12 min) lands 2 s after
the row filed at 12:13:55Z (git30, 194.32 min), and the row filed 4 s earlier (git23,
12:13:50Z) lands last.

### Filing cohort / row type does NOT map to the batch (3/3 cohorts merge)

| Filing cohort | n | Seats | Filed->commit median (min) | Lands in batch |
|---:|---:|---|---:|---|
| 12:13:50-55Z | 3 | git23, git26, git30 | 194.42 | W20 |
| 12:42:38Z | 1 | git28 | 165.73 | W20 |
| 14:51:09Z | 1 | git29 | 37.12 | W20 |

All 3 filing cohorts - spanning 12:13:50Z to 14:51:09Z, a 2h37m window - land in the same 10 s
batch (3/3 merge), the same shape as wave 9 (4/4, 18 s) and wave 8 (5/5, 26 s). Spearman
rho(filed order, commit order) = **-0.500 (n=5)**: weakly negative, not monotone. git23 filed
1st (12:13:50Z) commits 5th (15:28:24Z); git29 filed last (14:51:09Z) commits 2nd
(15:28:16Z); git30 filed 2nd (12:13:55Z) commits 1st (15:28:14Z). The sweep collects; it does
not sort by age.

### Return-gap bands (seat clock)

| Band | n | Seats | Return-gap median (min) | Spread (min) | Previous landing |
|---:|---:|---|---:|---:|---|
| <60 | 1 | git29 | 45.15 | 0 | 14:43:07Z (wave 18's last commit) |
| 60-210 | 1 | git28 | 180.13 | 0 | 12:28:14Z (wave 9) |
| >210 | 3 | git23, git26, git30 | 209.72 | 0.02 | 11:58:31-42Z |

The 4.64x return-gap spread collapses into 10 s. The two seats that also appear in an earlier
wave show why the seat clock is cadence: **git29's 45.15 min return is the wave-20 drought
itself to within 5 s** (its previous landing was wave 18's last commit, 14:43:07Z; the drought
measures 45.07 min from 14:43:10Z to 15:28:14Z), the same passenger-of-the-pulse shape git7
showed between waves 8 and 9 (14.73 min return vs the 14.50 min inter-wave gap,
`studies/git28-seat-wave9-pace-1214.md`, 2026-12-14); git28's 180.13 min return spans 12 tight
slots. Neither number predicts a landing slot.

### The wave clock: the day's 48 batches, and wave-20 three slots late

Day frame (tier C, `git log --all`, measured this run): **48 seat-attributed batches, 289
commits, 50 seats** on 2026-12-14; batch size 1-25 (median 4); span 0-593 s (median 12 s);
40/48 batches (83%) are multi-seat. The afternoon phase from 11:58:01Z holds 22 batches and
**21 inter-batch gaps: 16 tight gaps 14.40-15.42 min (median 14.842, mean 14.827)** plus 5
off-cadence gaps (45.07, 29.97, 59.77, 5.03, 10.03 min). Day-wide, the tight band is n=27
gaps, 14.17-15.48 min, median 14.75. Cross-check: the 11 gaps from 11:58:01Z to 14:43:07Z
reproduce the wave-18 study's B01-B12 exactly (14.40-15.12 min, median 14.82, spread 0.72,
`studies/git29-seat-wave18-pace-1214.md`, 2026-12-14).

| Landing batch | Window (UTC) | n | Span | Inter-batch gap (min) | Seats | Row clock median (range, min) |
|---|---|---:|---:|---:|---|---:|
| 11:58 | 11:58:01-11:58:48 | 15 | 47 s | 11.27 | 14 seats (git6 twice) | - |
| 12:28 (wave 9) | 12:28:08-12:28:26 | 6 | 18 s | 14.50 | git19,22,28,25,7,6 | 53.63 (20.52-188.65) |
| 13:28 (wave 13) | 13:28:26-13:28:34 | 4 | 8 s | 14.88 | git7,3,32,4 | 133.24 (20.35-248.97) |
| 14:13 (wave 16) | 14:13:04-14:13:16 | 6 | 12 s | 14.82 | git11,13,33,35,44,48 | 148.85 (22.68-255.03) |
| 14:28 (wave 17) | 14:28:05-14:28:06 | 2 | 1 s | 14.82 | git18,43 | - |
| 14:43 (wave 18) | 14:43:07-14:43:10 | 2 | 3 s | 15.02 | git29,9 | 112.41 (82.47-142.35) |
| **15:28 (wave 20)** | **15:28:14-15:28:24** | **5** | **10 s** | **45.07** | **git30,29,26,28,23** | **194.32 (37.12-194.57)** |
| 15:43 | 15:43:16-15:43:24 | 3 | 8 s | 14.87 | git21,22,38 | - |
| 16:13 | 16:13:22-16:13:32 | 4 | 10 s | 29.97 | git12,13,14,25 | - |
| 16:28 | 16:28:12-16:28:15 | 3 | 3 s | 14.67 | git15,19,20 | - |
| 16:43 | 16:43:40 | 1 | 0 s | 15.42 | git16 | - |
| 16:58 | 16:58:34 | 1 | 0 s | 14.90 | git6 | - |
| 17:58 | 17:58:20-17:58:36 | 4 | 16 s | 59.77 | git5,6,18,24 | - |
| 18:13 | 18:13:21-18:13:34 | 8 | 13 s | 14.75 | git11,20,24,26,32,43,46,49 | - |

Wave-20's 45.07 min gap from wave 18's last commit (14:43:10Z) is **3.0 slots at the 14.82 min
median** - the slots at ~14:58 and ~15:13 opened no landing batch. It is the second-largest gap
of the afternoon (after 59.77 min), and the batch that follows it (15:43:16Z, +14.87 min) is
back on cadence, so wave-20 is a late opening, not a clock change.

### The drought is a no-Feed drought, and the cohort carries the longest row clocks

| Gap >30 min (12-14) | From->to (UTC) | Length (min) | Feed commits inside | Feed->batch lead (min) |
|---|---|---:|---:|---:|
| 04:56->05:57 | 05:06:40-05:57:42 | 44.08 | 1 (05:22:50) | 34.87 |
| 09:30->09:57 | 09:32:01-09:57:56 | 30.28 | 1 (09:52:41) | 5.25 |
| 11:13->11:45 | 11:13:07-11:45:03 | 31.93 | **0** | - |
| **14:43->15:28 (wave 20)** | **14:43:10-15:28:14** | **45.07** | **0** | **-** |
| 16:58->17:58 | 16:58:34-17:58:20 | 59.77 | 1 (17:08:42) | 49.63 |

Deciding shape: **three of the day's five droughts hold a `Feed:` commit (leads 5.08-49.63);
the two that do not are the 31.93 min morning gap and wave-20's 45.07 - and wave-20's is the
only afternoon drought >30 min with no Feed inside.** The Feed->batch lead is a single-slot
indicator: of the 17 feed->batch pairs on 2026-12-14, 14 single-slot leads run 3.80-6.97 min
(median 5.26) and only the three multi-slot cases (20.73, 34.87, 49.63) span longer gaps.
Wave-20's drought cannot be read as "waiting for new rows" - nothing was fed - and the cohort
explains it: wave-20 carries the longest row clocks measured in any wave cohort to date
(median 194.32 min, vs 53.63 wave 9, 133.24 wave 13, 148.85 wave 16, 112.41 wave 18);
3 of its 5 rows are fill23-cycle396 rows, whose 14-row cohort then trickled across seven
further afternoon waves (15:43, 16:13, 16:28, 16:43, 17:58, 18:13, 18:29Z) - git24's row
(filed 12:13:52Z) landed 17:58:36Z at a 344.73 min row clock, so wave-20 was the fill23
cohort's first landing wave, not its ceiling (tier C, `45e2f55`).

### Hub window reconciliation (tier B vs tier C)

| Wave | Hub LANDED window | Commits | Lead (s) |
|---|---|---|---:|
| wave 5 (10:15Z batch) | - | - | 139-181 |
| wave 9 (12:28Z batch) | 12:30:50-12:31:02Z | 12:28:08-12:28:26Z | 156-162 |
| wave 12 (13:13Z batch) | 13:15:50-13:16:37Z | 13:13:16-13:13:33Z | 154-184 |
| wave 18 (14:43Z batch) | 14:45:01Z | 14:43:07-14:43:10Z | 111-114 |
| **wave 20 (15:28Z batch)** | **15:30:51-15:31:09Z** | **15:28:14-15:28:24Z** | **147-175** |

All five waves sit inside a 111-184 s commit->LANDED bracket, so the brief's hub window and the
measured commits are the same cohort; the 18 s hub-window width is not decomposed (L4).

## Findings

**F1. Wave-20 is one 10 s sweep, not five seat paces.** All 5 commits fall in
15:28:14-15:28:24Z; the wave span is the batch. A lead reading wave-20 as five independent
paces is measuring five points inside one opening: filed->commit 37.12-194.57 min (5.24x) and
return gaps 45.15-209.73 min (4.64x) collapse into 10 s.

**F2. The pulse decides the landing; wave-20 ran on its third slot.** The day's 48 batches hold
47 inter-batch gaps with a tight band of n=27 at 14.17-15.48 min (median 14.75); wave-20 opened
45.07 min (3.0 slots) after wave 18, with no landing batch at all in the two skipped slots, and
the next batch followed 14.87 min later. The rows' own clocks are consistent with that
opening: 4 of 5 row clocks run 165.73-194.57 min and end at the 15:28 sweep. Whether the seats
were still working or the sweep was late cannot be split on this data (claim/READY instants
NIC, L1), but either way the batch, not the seat clocks, sets the landing: 5 rows spanning
5.24x landed in one 10 s sweep.

**F3. A no-Feed drought is a row-clock drought.** Wave-20's 45.07 min gap is the afternoon's
only drought >30 min with zero `Feed:` commits inside it (the 59.77 min evening drought holds
the 17:08:42Z Feed at a 49.63 min lead; single-slot feed->batch leads run 3.80-6.97 min,
median 5.26, n=14). Reading the drought: the 5 wave-20 seats held rows filed 12:13:50-12:42:38Z
(4 seats) or 14:51:09Z (1 seat) with row clocks of 165.73-194.57 min for 4 of 5 seats - the
longest cohort clocks measured - while the same fill's git24 row ran 344.73 min and landed
17:58:36Z. The drought marks long rows, not a dead engine.

**F4. The seat clock is cadence, not a seat trait.** git29's 45.15 min return matches the
drought to within 5 s (previous landing = wave 18's last commit, the same
passenger-of-the-pulse shape as git7 between waves 8 and 9); git28's 180.13 min return spans
12 tight slots; the three 11:58Z seats return at 209.70-209.73 min. A 4.64x return spread
lands in one 10 s sweep.

**F5. Age does not order the sweep.** Spearman rho(filed order, commit order) = -0.500 (n=5):
the oldest row (git23, 12:13:50Z) commits last, the newest (git29, 14:51:09Z) commits 2nd, and
the two 12:13:54/55Z rows commit 3rd and 1st. The batch collects, it does not sort by age.

## Ranked recipe: judging a seat's wave pace (first = do first)

| Rank | Rule | Deciding numbers |
|---|---|---|
| 1 (WINNER) | **Budget a seat's landing from the day's pulse and the batch, never from its own clocks. Expect a sweep every ~14.7-14.9 min and landings inside a seconds-wide batch; wave-20 put 5 seats whose row clocks span 5.24x and return gaps 4.64x (223-1258x the span) into one 10 s sweep.** | Tight band n=27 gaps 14.17-15.48 min, median 14.75; all 5 in one 10 s batch; row clock 37.12-194.57 min; return gap 45.15-209.73 min. |
| 2 | **When no batch opens for more than one slot, budget up to 3 slots (~45 min) before any slow-call - and read which drought it is: a Feed inside the drought means waiting on new rows (feed->batch lead 3.80-6.97 min, n=14); a no-Feed drought means the held rows are long (wave-20: median row clock 194.32 min, the longest cohort measured).** | Wave-20 gap 45.07 min, 0 Feeds inside; the afternoon's only other >30 min drought (59.77 min) holds a Feed (17:08:42Z, lead 49.63); git24 same-fill row clock 344.73 min. |
| 3 | **Inside a wave, do not rank attention by filing age; the sweep order is non-monotone.** | Spearman -0.500 (n=5); git23 filed 12:13:50Z commits 15:28:24Z (last); git29 filed 14:51:09Z commits 15:28:16Z (2nd). |
| 4 | **Quote the slot with its n and span, never a per-seat time: counts and spans are per-sweep readings (today n=1-25, spans 0-593 s); only the period repeats.** | Day frame: 48 batches, 289 commits, 50 seats; wave 9 n=6/18 s, wave 13 n=4/8 s, wave 16 n=6/12 s, wave 18 n=2/3 s, wave 20 n=5/10 s. |
| 5 (REJECTED) | **Predict a seat's wave-20 pace from its previous landing or seat identity (a long-rested seat is slow).** | Return gaps 45.15 vs 209.73 min (4.64x) land in the same 10 s; git29 (shortest return, 45.15) commits 2nd, the 11:58Z seats (longest, ~209.7) commit 1st/3rd/5th. |
| 6 (REJECTED) | **Treat the 45.07 min drought as a dead seat or a stalled engine and re-route inside it.** | All 5 seats landed in wave-20 itself (proofs PASS per the brief); the drought holds no Feed, so the "waiting for new rows" reading does not apply; the next batch followed on cadence (+14.87 min). Any re-route issued inside the drought that then lands in wave-20 counts as a false slow-call against the rule. |

Winner: rule 1. It is the only rule the three clocks support: the same 10 s batch holds a
5.24x row-clock spread and a 4.64x return-gap spread, so neither the seat nor its row's filing
cohort can be the deciding clock - the pulse is. Rule 2 turns the 45.07 min reading into a
budget with a cause (no Feed + long rows), which is the number this study adds to wave 9's
~14.5 min and wave 18's 14.40-15.12 min: a wave can be three slots late, and the drought type
says why. Rules 3-4 keep attention honest inside the sweep; rules 5-6 are rejected on this
cohort's own spreads and on the drought's zero-Feed reading, not on taste.

Measurable check for the winner (follow-up row): at the next no-Feed drought of >=2 slots, if
the wave opens within 3 slots (<=~45 min) and collapses >=5 seats whose row clocks span >=5x
into one <60 s sweep, rules 1-2 hold. Record any re-route issued inside a drought that then
lands in that wave as a false slow-call against rule 6.

## Limits / unscanned scope (stated honestly)

- **L1. Primary n=5, one wave, one day.** The single-batch shape, medians and ranges describe
  this cohort; they are not fleet rates. The day frame (48 batches, 47 gaps) is one clone's
  2026-12-14; the 14.17-15.48 min tight band is that phase's reading, not a constant - the day
  also holds 44.08/30.28/31.93/59.77 min droughts.
- **L2. Claim/SEEN/READY instants are NIC.** `burst/supervisor.py:102-106` drops note `at`
  (re-read 2026-12-14), so filed->commit is an upper bound on seat work; the true work leg is
  shorter by the unknown claim delay. No claim->landed point is reported, and the split of the
  194-min row clocks between work, claim delay and FIX rounds is unscanned - the "long rows"
  reading of the drought is an upper bound from filing, not measured work.
- **L3. Hub window vs commit window.** The brief's 15:30:51-15:31:09Z is tier B (hub LANDED);
  the measured commits are 15:28:14-15:28:24Z (tier C). The 147-175 s lead sits inside the
  111-184 s bracket of waves 18/12/5/9 (cited per wave in Method); per-row note lag and the
  18 s window width are not decomposed.
- **L4. Batch boundaries are commit-time clusters**, not hub states. The >5 min split groups
  the 48 batches; hub LANDED order inside a wave window is not assigned, and whether the
  14:58/15:13 slots held any non-seat-attributed event is unscanned.
- **L5. Recovery commits are excluded from the batch frame.** 18 "left these changes
  uncommitted" commits on 2026-12-14 after 11:58Z (e.g. `a05d18d` 15:26:33Z, inside the
  drought) carry no seat attribution and are not batched; including `a05d18d` would split the
  drought with a non-landing commit. Batch counts are seat-attributed commit counts.
- **L6. Row types are commit-subject strings**, not hub states. All 5 wave-20 rows are
  SL-GOAL studies, whose row clocks include study-writing time and may run longer than other
  row types; the collapse conclusion holds on the two measured clocks, not on the label.
- **L7. Sibling wave-20 files are other seats' allocations** in fill5 cycle417
  (`studies/git23-verdict-wave20-ordering-1214.md`,
  `studies/git26-squash-share-wave20-1214.md`,
  `studies/git29-fix-to-landed-wave20-1214.md`,
  `studies/git30-fix-landed-recovery-wave20-1214.md`); they are cited gap-only. Verdict
  ordering, squash/share, FIX->READY->LANDED paths and FIX->LANDED recovery are their
  questions, not re-derived here.
- **L8. Spearman is descriptive at n=5** (rho -0.500); it shows the absence of a monotone
  filed->commit mapping, not a tested coefficient.
- **L9. Not duplicated.** Wave-9 pace (`studies/git28-seat-wave9-pace-1214.md`), wave-18 pace
  and the 12-batch series (`studies/git29-seat-wave18-pace-1214.md`), wave-6/8 pace
  (`studies/git29-seat-wave6-pace-1214.md`, `studies/git29-seat-wave8-pace-1214.md`), the
  three-clock trap (`studies/git4-claim-to-landed-wave-1214.md`), the row-id decode
  (`studies/git32-pulse-claim-lag-1214.md`), the wave-5 latency
  (`studies/git46-wave5-seat-latency-1214.md`), the wave-12 hub bracket
  (`studies/git9-blocked-seat-recovery-wave12-1214.md`) and the NIC note limit
  (`burst/supervisor.py`) are cited gap-only; the tie-back cross-check (my 11 afternoon gaps
  reproduce theirs) is stated, not re-derived.

## Dated sources (reference date 2026-12-14; tool sources within 60 d)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's brief (t_26121415403875aac0): 5 seats git23/26/28/29/30, hub LANDED 15:30:51-15:31:09Z, proofs PASS, zero-open git23,26,28,29,30, scoped landed >=1764, sibling allocations | 2026-12-14 | tool (60 d) | Cohort, hub window, proof context |
| S2 | `git log --all` measured this run: the 5 wave-20 commits and shas (15:28:14-24Z); each seat's previous landing; the day's 48 batches / 289 commits / 50 seats and 47 gaps; the 18 Feed commits and 17 leads; Spearman -0.500 | 2026-12-14 | tool (60 d) | All tier-C times, batches, return gaps, pulse series |
| S3 | `studies/git28-seat-wave9-pace-1214.md` (landed `b44780f` 15:28:22Z): wave 9 = one 18 s sweep, n=6, row clock 20.52-188.65 min, inter-batch 14.40/14.50 min, commit->LANDED 156-162 s, git7 passenger case | 2026-12-14 | tool (60 d) | Prior-wave contrast, pulse precedent, hub bracket |
| S4 | `studies/git29-seat-wave18-pace-1214.md` (landed `4ad3eac` 15:28:16Z): afternoon B01-B12, 11 gaps 14.40-15.12 min, median 14.82; hub 14:45:01Z lead 111-114 s | 2026-12-14 | tool (60 d) | Series this study extends (cross-checked), hub bracket |
| S5 | `studies/git32-pulse-claim-lag-1214.md` (2026-12-14): tier-D row-id filed decode (t_YYMMDDHHMMSS) | 2026-12-14 | tool (60 d) | Filed-time decode method |
| S6 | `studies/git9-blocked-seat-recovery-wave12-1214.md` (landed `d80040d` 14:43:10Z): hub window 13:15:50-13:16:37Z over commits 13:13:16-33Z, 154-184 s lead | 2026-12-14 | tool (60 d) | Hub-clock lead bracket |
| S7 | `studies/git46-wave5-seat-latency-1214.md` (2026-12-14): wave-5 10:15Z batch commit->LANDED bracket 139-181 s | 2026-12-14 | tool (60 d) | Hub-clock lead bracket |
| S8 | `studies/git4-claim-to-landed-wave-1214.md` (2026-12-14): three-clock trap; age does not predict the landing pass | 2026-12-14 | tool (60 d) | Clock discipline, rejected rules |
| S9 | `burst/supervisor.py:102-106` (read 2026-12-14): `notes_of` drops event `at`; claim/SEEN/READY seconds are not in this clone | 2026-12-14 | tool (60 d) | Why claim instants are NIC |

In-threshold tally: 9 dated sources, all 2026-12-14 (all within 60 days for tool rows).

## CHECK

Brief CHECK: `test -f studies/git28-seat-wave20-pace-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git28-seat-wave20-pace-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git28-seat-wave20-pace-1214.md --today 2026-12-14` (expect exit 0, no STALE line).

Scope: `git status --porcelain` shows only `studies/git28-seat-wave20-pace-1214.md` added
(the pre-existing harness `opencode.json` edit is never staged).

## FILES

studies/git28-seat-wave20-pace-1214.md (new, this file only)