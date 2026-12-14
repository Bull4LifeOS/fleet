# SL-GOAL study: git18 seat claim age distribution - the wave-26 probe (fill2-cycle431)

Slug: `git18-seat-claim-age-distribution-wave26-1214` . Seat: git18 . Row: `t_2612141811385daa06` . Cycle: 431 fill2.

Study date: 2026-12-14.

FILES: studies/git18-seat-claim-age-distribution-wave26-1214.md (new, this file only)

## STUDY note (FIRST-GO, written before the first edit on this row)

- ASKS: one dated-source study answering, for the wave-26 emptying cohort the brief records as the two seats emptied when 2 rows landed git at 2026-12-14T18:00:13-15Z (git18 `t_2612141440358ee9f0`, git6 `t_2612141706081147ff`; proofs PASS) at a probe reading claimed47 / todo6 / blocked13 with zero-open git6, git18: how old are the claims those seats held, what shape does the claim-age distribution have at this probe, and what should a lead do per age band - when per-row claim instants are not readable in this clone. Deliverable is one new file `studies/git18-seat-claim-age-distribution-wave26-1214.md`; no code, no other study touched. My seat's allocation only; git6 owns claimed->land cycle time for the same cohort (the companion row of this brief), the refill-claim-latency family owns probe->filing timing, and git15's wave-23 study already owns the 17:58Z batch and the 59.77-min metronome exception - all cited gap-only, none duplicated.
- BEST: extend, do not rebuild. The bound-not-point discipline, the five-band keying to board constants (IDLE_S / 30-min READY-wait / AGENT_S), the tier vocabulary and the sweep-locked law come from the same-facet family: wave-17 (`studies/git18-seat-claim-age-distribution-wave17-1214.md`, 2026-12-14), wave-12 and wave-8 (same seat, 2026-12-14), wave-23 and wave-30 (`studies/git15-*`, 2026-12-14), wave-6 (`studies/git22-*`, 2026-12-14), with `studies/git18-backlog-age-tail-1214.md` (2026-12-14) as the band-design ancestor. Gaps only this file fills: (1) no prior file reads the wave-26 probe - its emptying cohort n=2, its claimed47/todo6 reading and its non-closing mix; (2) the first family probe whose brief names no hub probe window, so the probe instant is a bracket [landing-window end 18:00:15Z tier B, this row's filed decode 18:11:38Z tier D] 11.38 min wide - wide enough to move one row across a band edge, which no earlier wave's 2-50 s window could do; (3) the day's probe-mix table extended through W25 (git6, n=1) and W26, showing the claimed pool's re-inflation after W23/W25's inversion; (4) the metronome's 19-gap reading through the 18:13Z sweep, confirming wave-17's core median while its exceptions grow to three.
- DATA: measured 2026-12-14 in this checkout from `git log` committer times converted to UTC (tier C; the clone offset is -05:00, an unconverted reading is 5 h wrong) at HEAD `606b1c1` (committer 2026-12-14T21:29:23Z) and row-id filed decodes (tier D, first 12 digits YYMMDDHHMMSS UTC). The landing window 2026-12-14T18:00:13-15Z, the probe reading (claimed47 / todo6 / blocked13), the doubles list and the zero-open list are this row's brief (tier B), quoted never re-derived. Claim instants are NIC: `burst/supervisor.py:102-106` `notes_of` keeps `{by, note}` and drops event `at`, no board export, no JSONL (`.superleader/` absent), so every age below is probe-minus-filed or filed->commit - a bound on claim age, never a claim point. Medians, bands, spans, brackets recomputed with stdlib `datetime`/`statistics` this run (tier M).
- PLAN: (1) freeze the wave-26 cohort (git18, git6) and its commits; (2) fix the probe bracket, since the brief names no probe window; (3) compute per-row ages at both bracket ends, band them, split fresh/carried by missed sweeps; (4) tabulate the day's probes (W6-W26) and the probe-mix closure; (5) extend the metronome to 19 gaps through the 18:13Z sweep; (6) measure the commit->hub bracket and the refill-lag left edge; (7) rank the lead's per-band rules with deciding numbers, additive to wave-17/23's recipe; (8) hand CHECK, freshness and the full suite to the checker sub-agent.
- DONE-10/10: file exists; brief CHECK `test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git18-seat-claim-age-distribution-wave26-1214.md) -ge 5` passes on 15 dated source rows; results tables carry n + medians + rates with row ids and timestamps; ranked recipe names a winner with deciding numbers; limits/unscanned scope stated; claim instants labelled NIC, no invented claim age; the commit carries only this file; full suite green.

## Question

At the wave-26 probe (after the 2026-12-14T18:00:13-15Z hub landing window, this row's brief, tier B) the board reads claimed47 / todo6 / blocked13 with doubles git1,2,9,10,13,14,16,19,21,24,27,40,41,42 and zero-open git6, git18 - the two seats just emptied by the wave-26 landings (proofs PASS). **How old are the claims those seats held, what shape does the claim-age distribution have across the day's probes, and what should a lead do per age band - when per-row claim instants are not readable in this clone?** Sub-questions: (a) what is measurable given claim instants are NIC; (b) at what ages did the emptying cohort's claims resolve - bands, medians, fresh vs carried; (c) does the distribution change wave over wave (W6 -> W8 -> W12 -> W17 -> W23 -> W25 -> W26), and what does a probe bracket wide enough to cross a band edge do to the reporting; (d) what sets the age a lead should chase - the claim's own age, the metronome, or the sweep; (e) what is explicitly not measurable and must not be invented.

## Method

Row sets (all measured or quoted 2026-12-14 in this checkout):

- **W26 emptying cohort (primary, n=2):** exactly the 2 seats the brief names as landing at 18:00:13-15Z - git18 `t_2612141440358ee9f0` (commit `f013951` 17:58:21Z) and git6 `t_2612141706081147ff` (commit `9243f0c` 17:58:23Z). This is the only cohort whose claims were still held at the probe instant and whose resolution is dated in this clone.
- **Batch context (not cohort):** the third commit in the same 3-s batch - git5 `t_261214122253c477cb` (`78cfe80` 17:58:20Z, an SL-PLAN docs row). The brief counts exactly 2 landed rows in the window; under the batch's own commit->hub bracket (110-114 s, below) git5's implied hub instant is 18:00:12-14Z, one second outside the window start, so it is context, never a cohort member.
- **Prior-wave comparators:** the emptying cohorts of waves 6, 8, 12, 17, 23 and 25 at their own probes - their stable tier-B probes and tier-D filed stamps are tabulated in `studies/git18-seat-claim-age-distribution-wave17-1214.md` (wave-12 binning corrected there, C1), `studies/git15-seat-claim-age-distribution-wave23-1214.md` (wave-23, wave-mix table) and `studies/git6-claimed-to-land-cycle-time-wave25-1214.md` (wave-25, n=1), all 2026-12-14; ages at probe recomputed this run from those stable stamps (tier M).
- **Unbounded right edge:** the two unlanded 06:56Z-fill rows with branch evidence (`t_261214065620e3ecc9`, `t_2612140656397dfc60`), re-read live at this run's HEAD: 0 hits in `git log --all` subjects across 164 `origin/burst/*` refs - carried from `studies/git15-seat-claim-age-distribution-wave23-1214.md` (2026-12-14), not re-derived.

Time fields (all UTC; never pooled across clocks):

- **Probe instant (tier B/D, a bracket - new this wave):** the brief names no hub probe window (wave-8 named a 50 s window, wave-17 a 2 s one). The probe is bracketed below by the landing-window end 18:00:15Z (B; the reading reports git6/git18 zero-open, so the probe follows the landings) and above by this row's filed decode 18:11:38Z (D; the brief's at-time, the backlog study's at-time method). The bracket is 11.38 min wide. Ages are computed at both ends; a row whose band differs across the bracket is reported per end, never averaged into a point.
- **Filed (tier D):** row-id decode, first 12 digits as YYMMDDHHMMSS UTC. git18's cohort row 14:40:35Z; git6's 17:06:08Z; git5's context row 12:22:53Z; this row 18:11:38Z.
- **Commit / resolution (tier C):** git committer time `%cI` converted to UTC, HEAD `606b1c1`. `f013951` 17:58:21Z, `9243f0c` 17:58:23Z, `78cfe80` 17:58:20Z. Hub LANDED instants are tier B (the 18:00:13-15Z window) and lag commits by 110-114 s here (measured below), so age math is done on commits, not hub readings.
- **Claim (NIC):** `burst/supervisor.py:102-106` drops event `at`; `superleader/status.py:20-23` carries `claimed_at` only as vocabulary no clone row fills. Row age (probe - filed) is therefore an upper bound on claim age (a claim follows filing), and filed->commit is the measured bound on claim->landed.

Bands (keyed to the board's own constants, no new cap): Band 0: age <= 20 min (`IDLE_S`, `burst/supervisor.py:32`); Band 1: 20-60 min (between IDLE_S and the 30-min READY-wait default, `superleader/fleet_waiting.py:24-31`); Band 2: 60-120 min (one agent turn, `AGENT_S` = 60 min, `burst/supervisor.py:34`); Band 3: 120-180 min; Band 4: > 180 min. Cohort labels: **fresh** = filed inside the fill immediately preceding the resolving sweep (0 missed sweeps); **carried** = filed at least one sweep earlier (>= 1 missed sweep), with the batch sequence split on a > 5 min gap (wave-17's rule) and fill tags read from the commit subjects (`fill2-cycle411` for git18's row, `fill1-cycle425` for git6's).

## Results

### Per-row legs (measured 2026-12-14, UTC; ages at both probe-bracket ends)

| Seat / row | Filed (D) | Commit (C) | Filed->commit (min) | Missed sweeps | Age @ 18:00:15Z (min) | Age @ 18:11:38Z (min) | Band (lo end) | Band (hi end) | Cohort |
|---|---|---|---:|---:|---:|---:|---|---|---|
| git18 `t_2612141440358ee9f0` | 14:40:35 | `f013951` 17:58:21 | 197.77 | 7 | **199.67** | **211.05** | B4 >180 | B4 >180 | carried (fill2-cycle411) |
| git6 `t_2612141706081147ff` | 17:06:08 | `9243f0c` 17:58:23 | 52.25 | 0 | **54.12** | **65.50** | B1 20-60 | B2 60-120 | fresh (fill1-cycle425) |
| **Median (n=2)** | - | - | 125.01 | - | **126.89** | **138.28** | B3 | B3 | fresh 1/2, carried 1/2 |

git18's row sat through 7 missed sweeps (14:43Z, 15:28Z, 15:43Z, 16:13Z, 16:28Z, 16:43Z, 16:58Z) before the 17:58Z batch; git6's row was filed 7 min 34 s after the 16:58Z sweep and landed at its very next sweep with 0 missed. Spread is 145.55 min at both bracket ends. Hub-window order inside 18:00:13-15Z is unassigned; the constant-lag reading (112-114 s) puts git18 at 18:00:13Z and git6 at 18:00:15Z, matching the window and the commit order - labelled an inference, not a reading.

### Bands at the wave-26 probe (n=2), and the day's emptying-cohort medians

| Band | W6 (n=13, 11:17:00Z) | W8 (n=8, 12:16:44Z) | W12 (n=10, 13:16:37Z) | W17 (n=2, 14:30:27-29Z) | W23 (n=3, 16:30:22Z) | W25 (n=1, 17:06:08Z) | **W26 (n=2, 18:00:15-18:11:38Z)** |
|---|---|---|---|---|---|---|---|
| <= 20 min (IDLE_S) | 0/13 | 0/8 | 4/10 - 13.60-13.68 | 0/2 | 0/3 | 0/1 | 0/2 |
| 20-60 min | 5/13 - 43.37-54.58 | 3/8 - 23.80-42.30 | 0/10 | 0/2 | 0/3 | 0/1 | **1/2 (54.12, lo end) / 0/2 (hi end)** |
| 60-120 min | 0/13 | 0/8 | 4/10 - 78.10-113.30 | 2/2 - 69.68-100.32 | 0/3 | 0/1 | **0/2 (lo) / 1/2 (65.50, hi end)** |
| 120-180 min | 8/13 - 143.67-172.95 | 4/8 - 129.22-173.42 | 1/10 - 173.30 | 0/2 | 0/3 | 0/1 | 0/2 (median sits here: 126.89-138.28) |
| > 180 min | 0/13 | 1/8 - 203.53 | 1/10 - 222.18 | 0/2 | 3/3 - 227.82-256.67 | 1/1 - 283.25 | **1/2 - 199.67-211.05** |
| median / range | 143.68 / 43.37-172.95 | 129.22 / 23.80-203.53 | 78.11 / 13.60-222.18 | 85.00 / 69.68-100.32 | 256.58 / 227.82-256.67 | 283.25 / point | **126.89-138.28 / 54.12-211.05** |
| fresh share | 5/13 (38%) | 3/8 (38%) | 4/10 (40%) | 0/2 (0%) | 0/3 (0%) | 0/1 (0%) | **1/2 (50%)** |

W6-W23 columns are the stable tier-B probes and tier-D filed stamps tabulated by the wave-6/8/12/17 studies (wave-12 binning corrected by wave-17, C1) and wave-23's study, cited; W25 is recomputed this run from its stable stamps (filed 12:22:53Z, probe 17:06:08Z; git6's file prints the commit-filed board age 275.68 min, same row, different basis - both in Band 4). W26 is measured this run. Reading: the emptying cohort's median is non-monotone across the day (143.68 -> 129.22 -> 78.11 -> 85.00 -> 256.58 -> 283.25 -> 126.89-138.28): the distribution sat in the carried tail at W23/W25 and re-migrated into Band 3 at W26, with the fresh share rebounding to 1/2 - the first fresh emptier since W12. The middle bands stay thin: 60-120 holds the fresh row only at the bracket's upper end, and 120-180 holds no row at any wave since W17 except as W26's median.

### Probe mix and rates: the claimed pool re-inflates at wave-26

| Probe | claimed | todo | blocked | open rows | slots (seats + doubles) | claimed share | claimed:todo |
|---|---:|---:|---:|---:|---:|---:|---:|
| wave-8 12:16:44Z | 31 | 14 | 12 | 62 | 60 | 50.0% | 2.2:1 |
| wave-12 13:16:37Z | 41 | 9 | 12 | 62 | 60 | 66.1% | 4.6:1 |
| wave-17 14:30:27-29Z | 16 | 35 | 13 | 64 | 64 | 25.0% | 1:2.2 |
| wave-23 16:30:22-27Z | 4 | 44 | 13 | 61 | 59 | 6.6% | 1:11 |
| wave-25 17:06:08Z | 3 | 47 | 13 | 63 | 63 | 4.8% | 1:15.7 |
| **wave-26 18:00:15-18:11:38Z** | **47** | **6** | **13** | **66** | **64** | **71.2%** | **7.8:1** |

All tier B (briefs); slots = 50 seats + each brief's doubles list (wave-26's list holds 14 seats = the blocked-13 set plus git41). At wave-26 the mix does **not** close: 47+6+13 = 66 rows vs 50 + 14 = 64 slots, so at least 2 rows are unaccounted (some seats likely hold 3+ rows) - the same non-closure as wave-23's (61 vs 59); the reading does close at claimed=45, quoted as tier B as given and never corrected here. Wave-26's claimed share (71.2%, 7.8:1 claimed:todo) reverses W23/W25's inversion (6.6% / 4.8%, 1:11 / 1:15.7): by 18:0xZ the evening refill had most seats working again, and the todo backlog that owned the lead's attention at W23 was down to 6 rows. The cohort numbers above do not depend on the pool size - only the emptying cohort is measured.

### Sweep structure: the wave-26 batch and the metronome's 19-gap reading

| Batch | Window (UTC) | Commits | Span | Gap from prev (min) | Seats / rows |
|---|---|---:|---:|---:|---|
| 16:43Z | 16:43:40 | 1 | 0 s | 15.42 | git16 (cited, W23) |
| 16:58Z | 16:58:34 | 1 | 0 s | 14.90 | git6 SL-PLAN (cited, W23/W25) |
| **17:58Z (wave-26)** | **17:58:20-23** | **3** | **3 s** | **59.77** | git5 (context), git18 + git6 (cohort); hub window 18:00:13-15Z |
| 18:13Z | 18:13:21-34 | 8 | 13 s | 14.97 | the next sweep after the probe (cited, W27) |

- The wave-26 batch's 3-s span lands carried 199.67 and fresh 54.12 min bounds in the same batch - the sweep-locked law holds at n=2 with the widest age spread in the family's cohorts (145.55 min).
- Inter-batch gaps 11:58:01Z -> 18:13:34Z (n=19): median 14.88, mean 19.59, range 14.40-59.77. The core (<= 20 min, n=16) is median 14.88, range 14.40-15.42 - reproducing wave-17's core reading (median 14.87-14.88, range 14.40-15.42) on its 17 gaps, now with a third exception: 59.77 min (16:58Z -> 17:58Z), after 45.07 and 29.97. The two new gaps (59.77, 14.97) reproduce wave-17's mean exactly: (17 x 17.50 + 59.77 + 14.97) / 19 = 19.59.
- **The metronome stretched and took a fresh row's wait with it:** git6's row was filed 17:06:08Z and could not enter a sweep before 17:58:23Z because the sweep cycle itself ran 59.77 min late; its 52.25 min filed->commit leg is ~3.5 core metronome intervals with 0 missed sweeps of its own. A fresh row's wait is set by the cadence, not by its own state.
- Commit->hub-land bracket for wave-26: window start 18:00:13Z minus first commit 17:58:21Z = 112 s; window end 18:00:15Z minus last commit 17:58:23Z = 112 s; per row, git18 [112,114] s and git6 [110,112] s, so **[110,114] s** - tight, and inside W18's [111,114] s and W23's [130,132] s.

### The left edge: the refill lag, not zero

git18's emptied seat was refilled by this row, filed 18:11:38Z - 11.38 min after the window end, inside the probe bracket's upper end (comparators: W23 5.32 min, W12 4.93, W6 5.10-9.13, W17 10.13 min). git6's companion row in this same fill (claimed-to-land-cycle-time-wave26, my brief's other allocation) has no commit and no ref in this clone through HEAD `606b1c1` (committer 21:29:23Z) - in flight, cited not measured. So at the wave-26 probe the youngest in-pool claims were minutes old at the left edge while the right edge held the two unlanded 06:56Z-fill rows at 663.60-675.30 min (live re-read: still 0 landing hits). The claimed47's per-row ages inside that bracket are unscanned.

## Findings

F1. **Claim age at the wave-26 probe is bracketed twice over - by NIC claim instants and by an 11.38-min probe bracket.** Claim instants are NIC (`burst/supervisor.py:102-106`, re-read 2026-12-14) and the brief names no hub probe window, so the probe instant lives in [18:00:15Z (B), 18:11:38Z (D)] and row ages are probe-minus-filed upper bounds on claim age: git18 199.67-211.05 min, git6 54.12-65.50 min. The bracket is wide enough to move a row across a band edge - git6's row is Band 1 at the lower end and Band 2 at the upper - the first such case in the family (W17's window was 2 s). The cohort median (126.89 / 138.28 min) stays in Band 3 at both ends, so the median's band is the stable statistic; per-row bands are not. Any point claim age, or a point probe instant, would be invented (exam class 4).

F2. **The emptying cohort is the first since W12 to hold a fresh claim, and the day's median re-migrates into Band 3.** Fresh 1/2 (git6, 54.12-65.50 min, 0 missed sweeps) and carried 1/2 (git18, 199.67-211.05 min, 7 missed sweeps); median 126.89-138.28 after W23's 256.58 and W25's 283.25; the fresh share rebounds 0% -> 0% -> 0% -> 50% (W17 -> W23 -> W25 -> W26). The 145.55-min spread is resolved inside one 3-s commit batch (17:58:20-23Z, hub 18:00:13-15Z): age did not order or predict the pass.

F3. **A fresh row's wait is set by the metronome, not by the row.** git6's row was filed 7 min 34 s after the 16:58Z sweep and landed 52.25 min later at the next sweep, because the sweep cycle ran 59.77 min late - the metronome's third exception (after 45.07 and 29.97 min) and its longest. The core median (14.88 min, n=16 of 19 gaps <= 20 min, range 14.40-15.42) is unchanged. A lead waiting on "the next sweep" must budget one core interval normally and two or more near a long gap - the same budget rule W23 carried, now with its longest case.

F4. **The claimed pool re-inflates at wave-26, and the mix stops closing.** claimed47 / todo6 / blocked13 = 66 rows vs 50 seats + 14 doubles = 64 slots (off by 2, as W23's was; the reading closes at claimed=45). The claimed share returns to 71.2% and claimed:todo to 7.8:1 after two probes of inversion (6.6% and 4.8%; 1:11 and 1:15.7). Quoted as tier B as given: the pool-size reading is context for where the lead's attention sits, and no number in this study depends on it.

F5. **The hub clock lags the commit clock by under 2 min at wave-26, and the bracket is tight.** Commit->hub-land [110,114] s (git6 110-112, git18 112-114), against W18 [111,114] s, W23 [130,132] s, W17 [141,144] s. The 18:00:13-15Z window, the commit order (f013951 then 9243f0c) and a constant 112-113 s lag agree, so per-row hub instants are an inference (git18 18:00:13Z, git6 18:00:15Z), never a reading - and age math stays on the commit clock.

F6. **The right edge of the distribution grew past 11 h and still shows no stall signal this clone can read.** The two unlanded 06:56Z-fill rows (branch evidence, 164 `origin/burst/*` refs, 0 landing hits re-read live at HEAD `606b1c1`) sit at 663.60-675.30 min at the wave-26 probe, past every resolved maximum in the family (W17 345.25, W25 283.25 at-probe basis, this batch's context row 337.37-348.75). Their resolution clock, not their age, is what a lead can watch.

## Ranked recipe: reading a claim-age distribution at a probe (first = do first)

| Rank | Rule | Deciding numbers |
|---|---|---|
| 1 (WINNER) | **Band the claimed pool by the row-age bound (probe - filed) and treat 60-120 min as the working band: chase a carried claim only after it outlives its cohort's observed leg by one full metronome interval, and reap never on an age threshold.** | W26: git18's carried claim (bound 199.67-211.05 min, 7 missed sweeps) and git6's fresh claim (bound 54.12-65.50 min, 0 missed) resolved inside one 3-s batch - age predicted neither order nor pass. Metronome core 14.88 min (n=16, range 14.40-15.42) with exceptions 45.07 / 29.97 / 59.77 min, so the chase budget is cadence-relative, never a fixed cap. Empty-middle history: 60-120 min holds 0/13, 0/8, 4/10, 2/2, 0/3, 0/1 across W6-W26's cohorts. |
| 2 | **Quote ages as brackets and the probe instant as a bracket when the brief names no hub window; report per-row bands at both bracket ends and the median's band as the stable statistic.** | W26 bracket [18:00:15Z (B), 18:11:38Z (D)] = 11.38 min - the first family bracket > 1 min (W17: 2 s, W8: 50 s). git6's row crosses the 60-min edge (B1 54.12 -> B2 65.50) while the median stays B3 (126.89 / 138.28). A point reading would mislabel the fresh row's band. |
| 3 | **Split fresh vs carried by missed sweeps from the tier-C batch sequence (> 5 min gap = new batch), not by a fixed age.** | W26: git6 fresh with 0 missed sweeps (filed 7 min 34 s after the 16:58Z sweep) vs git18 carried with 7 (14:43Z-16:58Z); the age boundary between them (54.12-65.50 vs 199.67-211.05) holds no sweep. Both landed in the same 3-s batch. |
| 4 | **Read the claimed share before spending chase time: per-band chasing is only worth the cohort that holds claims.** | Claimed share by probe: 50.0% (W8) -> 66.1% (W12) -> 25.0% (W17) -> 6.6% (W23) -> 4.8% (W25) -> 71.2% (W26); claimed:todo 2.2:1 -> 4.6:1 -> 1:2.2 -> 1:11 -> 1:15.7 -> 7.8:1. W26's 47 claimed rows re-open the chase workload W23/W25 had inverted into the todo backlog - and the mix's non-closure (66 vs 64) is stated, not silently repaired. |
| 5 (REJECTED) | **Quote per-row claim ages, or a claimed47 age distribution, from filed ages alone.** | Claim instants are NIC (`burst/supervisor.py:102-106`); `superleader/status.py:20-23` defines `claimed_at` but no clone row carries it. A point claim age would be invented - exam class 4. |
| 6 (REJECTED) | **Reap a claim at a fixed age cap (IDLE_S 20 min, the 30-min READY-wait, any constant).** | A +20 min reap would have hit git6's fresh row at ~17:26Z, 32 min before it landed normally at 17:58:23Z (the sweep itself ran 59.77 min late); git18's carried row resolved 197.77 min after filing. No fixed cap separates these two rows - both landed in the same 3-s batch. IDLE_S ends an idle seat with no workable row (`burst/supervisor.py:32`), not a claimed one; a new cap is exam class 11. |
| 7 (REJECTED) | **Predict a row's pass from its age, or carry W23/W25's all-Band-4 expectation forward.** | W26's cohort spans 54.12-211.05 min of age and landed in 3 s; the fresh share rebounded to 1/2 and the median fell 283.25 -> 126.89-138.28 min in one sweep. The distribution re-migrated from the carried tail back into Band 3. |

Winner: rule 1. It is the only rule consistent with this probe's own shape (a 3-s batch resolving a 145.55-min age spread, a fresh row whose wait was set by a 59.77-min metronome stretch, and a carried row that outlived 7 sweeps and still landed in that same batch) and with the family's five prior probes. Rule 2 fixes the reporting discipline the wide bracket forces; rule 3 sequences attention without a new cap; rule 4 sizes the workload honestly; rules 5-7 are rejected on this probe's numbers.

Measurable check for the winner (DONE WHEN for its follow-up row): at the next probe with a named emptying cohort, rows that commit inside the cohort batch's span count as on-time; any reap or re-route issued on a fixed age cap for a row that then lands in its cohort's batch counts as a false slow call; and if the core metronome median leaves 14.40-15.42 min for two consecutive probes, the chase budget (rule 1) is re-derived from the new cadence.

## Limits / unscanned scope (stated honestly)

- **Claim instants NIC in-clone.** `burst/supervisor.py:102-106` drops event `at`; no board export, no JSONL (`.superleader/` absent). Every age is probe-minus-filed or filed->commit - a bound on claim age. The claimed47 pool's per-row ages are unscanned; only the emptying cohort (n=2) is measured.
- **The probe instant is a bracket, not a point.** The brief names no hub probe window: the bracket is [landing-window end 18:00:15Z (B), this row's filed decode 18:11:38Z (D)], 11.38 min wide. git6's row's band differs across it (B1 -> B2). The median's band (B3) is stable at both ends; per-row bands are not.
- **Hub order inside 18:00:13-15Z unassigned.** The 2-s window with the batch's 110-114 s lag is consistent with a constant-lag reading (git18 18:00:13Z, git6 18:00:15Z) - labelled an inference. Commit order is a proxy.
- **n=2, one batch, one day.** W26's readings (3-s batch, [110,114] s lag, 54.12-211.05 min bounds) are this probe's. The fresh/carried split is 1 vs 1; the metronome's 19 gaps span 6 h 15 m.
- **The third commit is context, not cohort.** git5's SL-PLAN row `t_261214122253c477cb` (`78cfe80` 17:58:20Z, bound 337.37-348.75 min) shares the batch; the brief counts exactly 2 landed rows in the window and its implied hub instant sits 1 s outside the window start.
- **Siblings cited gap-only, not re-measured.** The 17:58Z batch, the 59.77-min metronome exception, the four open-at-W23 rows' resolutions and the two unlanded 06:56Z rows are `studies/git15-seat-claim-age-distribution-wave23-1214.md` (2026-12-14); the wave-25 cohort and cycle-time facet are git6's row (the companion allocation of this brief); refill probe->filing timing is the refill-claim-latency family's (git2's rows). This file's gap is the wave-26 probe's own distribution, its wide bracket, the day's mix table and the 19-gap metronome.
- **The probe mix does not close.** 47+6+13 = 66 rows vs 50 + 14 doubles = 64 slots; the reading closes at claimed=45. Quoted as tier B as given; no cohort number depends on it.
- **The companion row is in flight, not measured.** git6's claimed-to-land-cycle-time-wave26 row has no commit and no ref in this clone through HEAD `606b1c1` (21:29:23Z); its row id is not in my brief.
- **No code changed.** This row ships one study file; the `notes_of` `at`-dropping debt is carried in ranked rule 2, not fixed here.

## Sources (dated; reference date 2026-12-14)

Age classes per `tools/study_freshness_check.py`: tool sources within 60 days of 2026-12-14 (after 2026-10-15); method sources within 2 years (after 2024-12-14).

- tool: this row's brief t_2612141811385daa06 (landing window 2026-12-14T18:00:13-15Z, claimed47/todo6/blocked13, doubles list, zero-open git6,18, proofs PASS) - 2026-12-14 - row t_2612141811385daa06 brief (tier B, quoted in Method/Results)
- tool: `git log` commits `f013951` 17:58:21Z, `9243f0c` 17:58:23Z, `78cfe80` 17:58:20Z at HEAD `606b1c1` (committer 21:29:23Z), committer offset -05:00 (tier C, recomputed this run) - 2026-12-14 - this repo
- tool: row-id filed decodes t_2612141440358ee9f0 = 14:40:35Z, t_2612141706081147ff = 17:06:08Z, t_261214122253c477cb = 12:22:53Z, t_261214122253aaa8c1 = 12:22:53Z, t_2612141811385daa06 = 18:11:38Z (tier D, YYMMDDHHMMSS UTC) - 2026-12-14 - this repo
- tool: `git log --all` + 164 `origin/burst/*` refs re-read live: the two 06:56Z-fill rows (t_261214065620e3ecc9, t_2612140656397dfc60) carry 0 landing-subject hits at HEAD `606b1c1` - 2026-12-14 - this repo
- tool: `burst/supervisor.py:102-106` `notes_of` drops event `at` (NIC proof), `:32-38` IDLE_S / NAP_S / AGENT_S / CLAIM_STATUS (band edges) - 2026-12-14 - this repo, re-read this run
- tool: `superleader/status.py:20-23` (`claimed_at` vocabulary only), `superleader/fleet_waiting.py:24-31` (30-min READY-wait default) - 2026-12-14 - this repo, re-read this run
- method: wave-17 same-facet study (four-probe band table, wave-12 binning corrected C1, 17-gap metronome core 14.87-14.88 min, brackets, probe-mix table) - 2026-12-14 - `studies/git18-seat-claim-age-distribution-wave17-1214.md`
- method: wave-12 / wave-8 same-facet studies (per-row filed/age tables, sweep-locked law) - 2026-12-14 - `studies/git18-seat-claim-age-distribution-wave12-1214.md`, `studies/git18-seat-claim-age-distribution-wave8-1214.md`
- method: wave-23 same-facet study (probe-mix table, the 17:58Z batch and 59.77-min exception, the four open-at-probe resolutions, the two unlanded 06:56Z rows, refill-lag comparators) - 2026-12-14 - `studies/git15-seat-claim-age-distribution-wave23-1214.md`
- method: wave-30 same-facet study (wave-7 band column, 2026-12-14 probe mix comparator) - 2026-12-14 - `studies/git15-seat-claim-age-distribution-wave30-1214.md`
- method: wave-25 cycle-time sibling (cohort n=1, board age 275.68 min on the commit-filed basis, probe 17:06:08Z) - 2026-12-14 - `studies/git6-claimed-to-land-cycle-time-wave25-1214.md`
- method: wave-6 same-facet study (earliest same-day comparator, probe 11:17Z) - 2026-12-14 - `studies/git22-seat-claim-age-distribution-wave6-1214.md`
- method: backlog-age-tail study (band-keyed-to-constants method, tier discipline, STUDY-note pattern) - 2026-12-14 - `studies/git18-backlog-age-tail-1214.md`
- method: wave-7 cycle-time study (11:58Z cohort, hub-window relay discipline, 175-188 s relay lag) - 2026-12-14 - `studies/git12-claimed-to-land-cycle-time-wave7-1214.md`

In-threshold tally: 15 dated source rows, all 2026-12-14 (tool rows within 60 days; method rows within 2 years).

## CHECK

Brief CHECK: `test -f studies/git18-seat-claim-age-distribution-wave26-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git18-seat-claim-age-distribution-wave26-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git18-seat-claim-age-distribution-wave26-1214.md --today 2026-12-14` (expect exit 0, no STALE line).

Scope: `git status --porcelain` shows only `studies/git18-seat-claim-age-distribution-wave26-1214.md` added by this row; the harness-injected `opencode.json` edit pre-dates this row's first command, is not this row's work and is never staged or committed here.

## FILES

studies/git18-seat-claim-age-distribution-wave26-1214.md (new, this file only)