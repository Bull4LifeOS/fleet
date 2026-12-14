# SL-GOAL study: git22 claimed-to-land cycle time wave9 - the 12:28Z pass, 6 rows on 6 seats, and the no-land zone that keeps its width while its position climbs

Slug: `git22-claimed-to-land-cycle-time-wave9-1214` · Seat: git22 · Row: t_261214124235a79d47 · Cycle: fill4 cycle399

Study date: 2026-12-14.

FILES: studies/git22-claimed-to-land-cycle-time-wave9-1214.md (new, this file only)

## STUDY note (FIRST-GO, written before the first edit on this row)

- ASKS: one dated-source study answering, for the wave-9 cohort that the brief records as 6 rows landed git 2026-12-14T12:30:50-12:31:02Z on seats git6, git7, git19, git22, git25, git28: what is the claim-to-LANDED cycle-time distribution, and which clock classifies it without being re-read every wave. Deliverable is one new file `studies/git22-claimed-to-land-cycle-time-wave9-1214.md`; no code, no other study touched. This seat owns claimed->land cycle time on the wave-9 cohort (same facet as `studies/git5-claimed-to-land-cycle-time-wave6-1214.md`, wave-6 only, and `studies/git11-claimed-to-land-cycle-time-wave8-1214.md`, wave-8 only); git26 owns READY->LAND speed, git30/git50 own FIX legs, git23/git49 own verdict timing, git28 owns squash share, git22's other rows own claim-age distribution, git21/git13 own blocked recovery, git24 owns HELP escape, git25 owns pulse releases, git2 owns refill-claim latency, git1 owns double-landing rework, git46 owns single-pass batches, git18 owns claim age at probe, git48 owns refill lag - none of those are duplicated here, and the facets this file touches are cited as their owners'.
- BEST: reuse-after-audit. Claim-at-NIC debt and the filed/filed-bound/note three-clock split are owned by `studies/git4-claim-to-landed-wave-1214.md:25-28` (2026-12-14) and `studies/git13-claim-latency-scoreband-1214.md:38,86,95` (2026-12-14); the pass-plus-lag slow-call and the bound-quoting discipline are owned by `studies/git46-wave5-seat-latency-1214.md:86-89,105` (2026-12-14); filing-claim censoring by `studies/filing-claim-latency-1210.md` (2026-12-11); zero-open definition by `studies/git22-zero-open-seat-detector-1210.md:25` (2026-12-10). Gap owned here: the wave-9 cohort is unmeasured, and the wave-8 study's two-cohort no-land zone (n=21) is untested against a third independently-filed wave. This file adds a third cohort and tests whether a cut carried across waves still holds.
- DATA: measured 2026-12-14 in this checkout. Landed times are git committer times converted to UTC (tier C, `%ct` -> `datetime.fromtimestamp(..., timezone.utc)`; the clone's commit offset is -05:00, so an unconverted reading is 5 h wrong); filing times are row-id decoded (tier D, first 12 digits YYMMDDHHMMSS UTC); the hub landing window and the probe counts are the brief's own (tier B). Claim instants are NIC in this clone (hub-only; `burst/supervisor.py:102-106` `notes_of` keeps `by` and `note` and drops event `at`, verified this run at lines 102-106), so filed->commit is reported as the measured upper bound on claim->commit and labelled as such, and the commit->note lag is carried as a bracket (tier B), never a point.
- PLAN: (1) reconstruct the wave-9 pass from git committer times and match it to the brief's 6 seats; (2) decode filing stamps and compute filed->commit per row; (3) band by filing batch and by board age; (4) recompute the wave-6 (n=13) and wave-8 (n=8) cohorts from git rather than relay them, then pool the three (n=27); (5) test the no-land zone's width and position across three waves and the carried 60-min cut; (6) derive the ranked recipe with deciding numbers; (7) state limits/unscanned scope; (8) checker runs the brief CHECK, the freshness check and the full suite.
- DONE-10/10: file exists with question, method (row sets + time fields + bands), results tables (n + medians/rates/spreads), ranked recipe with named winner and deciding numbers, limits/unscanned scope; >=5 dated citations; `git status --porcelain` shows only this file (the pre-existing harness `opencode.json` edit restored and never committed); brief CHECK, freshness check and full suite green.

Note on form: the kit preamble names `tools/test_study_door.py` as the FIRST-GO check; that path does not exist in this clone (`ls tools/` shows only `study_freshness_check.py`), so the house substitute is this embedded STUDY note plus the brief CHECK and `tools/study_freshness_check.py`; no door pass is claimed.

## Question

The brief records 6 rows landed git 2026-12-14T12:30:50-12:31:02Z on seats git6, git7, git19, git22, git25, git28 (proofs PASS, scoped landed >= 1729, 6 new since 12:30:12Z). What did those 6 rows' claim-to-LANDED cycles actually measure - what is the distribution, not one mean - and which clock classifies a wave row's cycle without being re-read from scratch at every wave?

Claim-to-LANDED is not conflatable with filed-to-LANDED. A row filed at 09:19:41Z and landed at 12:28:20Z may have been claimed anywhere in between (the three-clock trap, `studies/git4-claim-to-landed-wave-1214.md:25-28`, 2026-12-14). Filed-to-commit is reported as the measured upper bound on claim-to-commit, because filed <= claimed <= landed; the filing-to-claim lag is bounded by one agent loop (`NAP_S = 60` s idle, up to one full row busy, `burst/supervisor.py:33`, verified this run) and is small next to the 20.5-188.7 min spread, so the banding holds and only the point values are bounds.

Wave-9 is small (n=6) but it is the third independently-filed wave on record and it sits 15 min after wave-8, which makes it the cheapest test yet of whether the wave-8 rule survives the next pass. The brief's hub window (12:30:50-12:31:02Z) and the git commit window (12:28:08-12:28:26Z) differ by 144-174 s - the same commit-to-note lag class wave-8 measured at 136-212 s - so the cohort is the 6 commits at 12:28:08-12:28:26Z on exactly the brief's 6 seats, not a different pass.

## Method

Row sets (all times UTC, recomputed this run from `git log --all --format='%ct|%h|%s'` with stdlib `datetime`):

- **Wave-9 cohort (primary, n=6):** the 6 landing commits in 2026-12-14T12:28:08Z-12:28:26Z, one per seat, on git6, git7, git19, git22, git25, git28 - exactly the brief's 6 seats. No seat has two commits in the window, so wave-9 has no double-landing inside the pass. The 144-174 s offset to the brief's hub window is the note lag (bracket below), not a second pass.
- **Wave-8 cohort (comparison, n=8):** the 2026-12-14T12:13:12Z-12:13:38Z burst, recomputed from its commits and row ids in this same run; its per-row values are identical, row for row, to the published table in `studies/git11-claimed-to-land-cycle-time-wave8-1214.md` (2026-12-14). The reconstruction is verified, not relayed.
- **Wave-6 cohort (comparison, n=13):** the 2026-12-14T10:43:21Z-11:13:07Z burst, recomputed here; identical to the published table in `studies/git5-claimed-to-land-cycle-time-wave6-1214.md` (2026-12-14), verified not relayed.
- **Blocked-12 at this row's brief:** git1,2,10,13,14,16,19,21,24,27,40,42 - cited, never edited, and excluded from any landing count. A blocked row contributes no landing; counting one as a slow row would fabricate a cycle. The brief lists git19 both in its zero-open set (git19,22,25,28) and in its blocked-12 HELP originals; this study measures git19's wave-9 landing regardless and does not adjudicate the seat's later state (see Limits).

Time fields and their tiers (wave-8's mapping; git5 relabels commits tier M, a divergence noted not copied):

- **Filed (tier D):** row-id decode, first 12 digits as YYMMDDHHMMSS UTC. Exact to the second; the only clock available at filing time.
- **Landed-commit (tier C):** git committer time, unix `%ct` converted to UTC. The clone's commit offset is -05:00, so an unconverted reading is 5 h wrong.
- **Hub landing window (tier B):** the brief's 2026-12-14T12:30:50-12:31:02Z, 12 s wide, quoted as a bracket.
- **Claim instant:** NIC in this clone. `burst/supervisor.py:102-106` keeps `by` and `note` from each event but drops `at` (verified this run), and no first-claim reducer exists, the debt owned by `studies/git13-claim-latency-scoreband-1214.md:38,86,95` (2026-12-14).
- **Derived statistics:** labelled derived. Quantiles are Python `statistics.quantiles(n=4, method='exclusive')` on the values below, so the p25/p75 are reproducible from the published per-row table.

Bands:

- **Board age** = landing commit - filed stamp, in minutes; the measured upper bound on claim-to-landed. That is the same quantity a leader can read live at any instant as `now - filed`.
- **Filing batch:** rows grouped by their tier-D filing stamp minute.
- **Cross-wave bands:** the same filing batch seen in two waves (does it predict?), against the same board-age band seen in every wave (does it classify?).
- **No-land zone:** the widest empty interval of board age inside a cohort. "Slow" is read off each pass's own zone, never carried as a constant (`studies/git46-wave5-seat-latency-1214.md:105` rule 5, 2026-12-14).

## Results

### Per-row table (wave-9 cohort, n=6, board age = commit - filed, tier C/D)

| Seat | Row id | Filed (D, UTC) | Landed commit (C, UTC) | Board age (min) | Filing batch |
|---|---|---|---|---:|---|
| git19 | t_2612141007356dca42 | 10:07:35 | 12:28:08 (fced390) | 140.6 | 10:07Z |
| git22 | t_261214113433dc7df1 | 11:34:33 | 12:28:10 (b9a59e6) | 53.6 | 11:34Z |
| git28 | t_261214113442de2a4b | 11:34:42 | 12:28:14 (e5d4fb5) | 53.5 | 11:34Z |
| git25 | t_2612141134388f450a | 11:34:38 | 12:28:17 (8152fe0) | 53.7 | 11:34Z |
| git7 | t_2612140919417f90a2 | 09:19:41 | 12:28:20 (a2210d8) | 188.7 | 09:19Z |
| git6 | t_2612141207556e773d | 12:07:55 | 12:28:26 (9dc98a1) | 20.5 | 12:07Z |

Commit window 18.0 s (12:28:08Z-12:28:26Z); filing window 2 h 48 min 50 s (09:19:41Z-12:07:55Z).

### Distribution (wave-9, and the recomputed wave-6 / wave-8 cohorts)

| Cohort | n | Min (min) | p25 (min) | Median (min) | p75 (min) | Max (min) | Mean (min) |
|---|---:|---:|---:|---:|---:|---:|---:|
| Wave-9 board age (upper bound on claim->landed) | 6 | 20.5 | 45.3 | 53.6 | 152.6 | 188.7 | 85.1 |
| Wave-8 board age (recomputed) | 8 | 20.6 | 38.9 | 126.0 | 170.0 | 200.4 | 111.3 |
| Wave-6 board age (recomputed) | 13 | 20.9 | 24.9 | 111.1 | 130.3 | 169.1 | 89.5 |
| Pooled (all three cohorts) | 27 | 20.5 | 25.2 | 111.1 | 149.4 | 200.4 | 95.0 |

Wave-9's median (53.6 min) is a real, populated value - three of its six rows sit in a 53.5-53.7 min cluster - unlike wave-8's 126.0 and wave-6's 111.1, which fall in (or exactly at the edge of) the empty interval. With n=6 the median can be a band member; with n=8 or 13 it can just as easily be a gap. Cohort medians are still not the planning number; band medians are.

### Filing batch sets the cycle to within a minute - inside one wave only

Within-wave multi-row batches (all three cohorts): 7 groups with n>=2, within-batch spread 0.05-0.68 min (3-41 s). Wave-9's one multi-row batch is the tightest witness: 11:34Z, n=3, ages 53.53 / 53.62 / 53.65 min, spread 0.12 min (7 s) across rows filed 9 s apart.

Across waves, the same filing batch lands at a different age - so filing batch is not a cross-wave clock:

| Filing batch | Wave-6 age (min) | Wave-8 age (min) | Wave-9 age (min) | Cross-wave spread |
|---|---|---|---|---|
| 08:53Z | 111.0-111.3 (n=5) | 200.4 (n=1) | - | 1.80x |
| 10:07Z | - | 126.0-126.0 (n=2) | 140.6 (n=1) | 1.12x |
| 11:34Z | - | 38.9-39.0 (n=2) | 53.5-53.7 (n=3) | 1.38x |
| 09:19-09:23Z | - | 169.9-170.1 (n=2) | 188.7 (n=1) | 1.11x |

The 11:34Z batch is decisive because it appears in two adjacent waves with no ambiguity: 38.90-38.95 min at wave-8, 53.53-53.65 min at wave-9, a 1.38x shift for the same filing minute. Any rule that carried "11:34Z filings land in ~39 min" into wave-9 would have called all three wave-9 rows 14.6 min late.

### The no-land zone: same width, climbing position (three cohorts)

| Cohort | n | Fast band (min) | No-land zone (min) | Zone width (min) | Slow band (min) |
|---|---:|---|---|---:|---|
| Wave-6 | 13 | 20.9-25.2 (n=5) | 25.2-111.0 | 85.8 | 111.0-169.1 (n=8) |
| Wave-8 | 8 | 20.6-39.0 (n=3) | 39.0-126.0 | 87.0 | 126.0-200.4 (n=5) |
| Wave-9 | 6 | 20.5-53.7 (n=4) | 53.7-140.6 | 86.9 | 140.6-188.7 (n=2) |
| Pooled | 27 | 20.5-53.7 (n=12) | 53.7-111.0 | 57.3 | 111.0-200.4 (n=15) |

The zone *width* is 85.8 / 87.0 / 86.9 min across the three waves - a 1.2-min range over three independent passes. Its *position* climbs: the fast edge (largest fast-row age) rose 25.2 -> 39.0 -> 53.7 min and the slow floor rose 111.0 -> 126.0 -> 140.6 min, both by 13.7-15.0 min per observed wave step. The pooled zone is narrower (57.3 min) than any single wave's because wave-9's fast rows reach 53.7 min while wave-6's slow floor is still 111.0 min: pooling sees the *union* of the fast bands, not a constant gap.

### The carried 60-min cut still works at wave-9, by 6.4 minutes

| Cut | Wave-6 margin | Wave-8 margin | Wave-9 margin | Verdict |
|---|---:|---:|---:|---|
| 60 min (git5's wave-6 slow cut) | 34.8 min above fast max | 21.0 min | 6.4 min | still separates wave-9; one ~14-min step from failing |
| 75 min (wave-8's pooled mid-zone) | - | - | 21.3 min below slow floor, 36.0 min above fast max | separates all 27 |

Margin = cut minus the cohort's fast-band max (60 - 25.2 = 34.8; 60 - 39.0 = 21.0; 60 - 53.7 = 6.4). The 60-min constant is not yet wrong on wave-9, but the fast edge is climbing ~14 min per wave, so a carried 60-min cut misclassifies a fast row whose age is between 54 and 68 min at the next wave. That is a prediction, testable on wave-10.

### Cross-wave test: board age classifies, filing batch and seat do not (n=27)

| Clock class | Wave-6 | Wave-8 | Wave-9 | Verdict |
|---|---|---|---|---|
| Filing batch 08:53Z | 111.0-111.3 (n=5) | 200.4 (n=1) | - | 1.80x for the same minute |
| Filing batch 11:34Z | - | 38.9-39.0 (n=2) | 53.5-53.7 (n=3) | 1.38x for the same minute |
| Seat git7 | - | 170.0 | 188.7 | 1.11x for the same seat |
| Seat git25 | 24.7 | - | 53.7 | 2.17x for the same seat |
| Board age, fast (<= fast max of its wave) | 20.9-25.2 (n=5) | 20.6-39.0 (n=3) | 20.5-53.7 (n=4) | disjoint from slow in every wave |
| Board age, slow (>= slow floor of its wave) | 111.0-169.1 (n=8) | 126.0-200.4 (n=5) | 140.6-188.7 (n=2) | disjoint from fast in every wave |

This is the deciding table. Rows filed in the same minute land 1.38-1.80x apart across waves, and the same seat lands 1.11-2.17x apart, so neither filing batch nor seat identity classifies. Board age is disjoint fast-vs-slow in all three waves (12 fast, 15 slow, nothing in the 53.7-111.0 pooled zone), so it does.

### Commit-to-note lag (bracket, tier B/C)

| Anchor | n | Lag (s) | Source |
|---|---:|---:|---|
| Wave-1 pair (06:57:52Z/06:57:55Z commits -> 06:59:50-53Z notes) | 2 | 115-121 | `studies/git4-claim-to-landed-wave-1214.md:42-46`, 2026-12-14 |
| 10:15Z single-pass batch | 4 | 139-181 | `studies/git46-wave5-seat-latency-1214.md:89`, 2026-12-14 |
| Wave-8 cohort (commits 12:13:12-12:13:38Z vs brief window 12:15:54-12:16:44Z) | 8 | 136-212 | `studies/git11-claimed-to-land-cycle-time-wave8-1214.md`, 2026-12-14 |
| Wave-9 cohort (commits 12:28:08-12:28:26Z vs brief window 12:30:50-12:31:02Z) | 6 | 144-174 | this run, recomputed |

Union evidence: 115-212 s = 1.9-3.5 min. Wave-9's commit window is 18.0 s while its hub window is 12 s, so per-row note anchoring is impossible from the brief alone and no per-row note lag is claimed; every note-anchored number in this file is a bracket.

## Findings

F1. **Wave-9 is one 18-second pass, and it absorbs a 2 h 48 min filing spread.** 6 commits in 18.0 s carried board ages 20.5-188.7 min (168.2 min spread). The pass takes whatever is READY; filing age does not choose the pass. This repeats wave-8's shape (26.0 s pass, 179.8-min spread) at a third independent filing wave.

F2. **The no-land zone keeps its width while its position climbs.** Width 85.8 / 87.0 / 86.9 min across wave-6/8/9 (range 1.2 min over three passes). Position: fast edge 25.2 -> 39.0 -> 53.7 min, slow floor 111.0 -> 126.0 -> 140.6 min, both +13.7-15.0 min per wave step. The zone is a stable *width* at a moving *position*: a row inside it is not stuck, but the cut must be re-read per pass.

F3. **The classifying clock is board age at the pass, not filing batch or seat.** The same 11:34Z filing batch lands 38.9-39.0 min at wave-8 and 53.5-53.7 min at wave-9 (1.38x); the same 08:53Z batch lands 111.0-111.3 min at wave-6 and 200.4 min at wave-8 (1.80x); seat git25 lands 24.7 min at wave-6 and 53.7 min at wave-9 (2.17x). Board age separates fast from slow in every wave with nothing in the pooled 53.7-111.0 min zone (n=27: 12 fast, 15 slow).

F4. **Wave-9's median is a real value; wave-6's and wave-8's were gap values.** 53.6 min sits inside wave-9's 53.5-53.7 fast cluster (3 of 6 rows); wave-8's 126.0 sits at the edge of its 39.0-126.0 zone and wave-6's 111.1 at its slow floor. The median's meaning flips with which cluster happens to straddle it, which is why the recipe uses band medians, not cohort medians.

F5. **The wave-6 60-min slow cut has 6.4 min of margin left.** Margin above the fast edge: 34.8 min (wave-6) -> 21.0 (wave-8) -> 6.4 (wave-9). The fast edge climbs ~14 min per wave step, so the constant 60-min cut will misclassify a 54-68 min fast row at the next wave. The per-pass mid-zone cut (75 min on the n=27 pooled zone: 21.3 min below the slow floor, 36.0 above the fast max) survives wave-9; the carried constant does not survive much longer.

F6. **Filing batch predicts order inside one pass, never across passes.** Within-wave multi-row batches (7 groups, n>=2) land with a 0.05-0.68 min spread - tight enough to sequence rows in one pass - but the same batch moves 1.38-1.80x between waves. Use the filing stamp to order a pass; use board age to call a row slow.

F7. **The claim leg stays NIC; the note window bounds it from the other side.** `burst/supervisor.py:102-106` drops event `at`, so filed->commit is the upper bound. Wave-9's commit window (18 s) vs hub window (12 s) yields a 144-174 s note lag, inside the 115-212 s union, so the cohort reconstruction is sound but every point above 53.7 min remains a bound, not a true claim->landed.

## Ranked recipe: sizing a wave row's cycle and calling it slow (first = do first)

| Rank | Rule | Deciding numbers |
|---|---|---|
| 1 (WINNER) | **Size the expected wait from the row's board age at the pass (landing commit minus the row's filed stamp), read the slow cut off that pass's own empty interval (its mid-zone), and never carry a cut from the previous wave. A row inside the zone is not stuck: expect it to land in the next pass that has a READY slot, i.e. at the next band above the zone. Re-route only after the pass's hub window plus the observed commit-to-note lag closes with no landing, and only past the pass's own observed max.** | Zone width 85.8 / 87.0 / 86.9 min across wave-6/8/9 (1.2-min range); fast edge climbing 25.2 -> 39.0 -> 53.7; slow floor 111.0 -> 126.0 -> 140.6. Wave-9's own slow cut is 140.6-188.7 min, not wave-6's 60 min and not wave-8's 126.0. |
| 2 | **Re-read the cut each wave; do not carry 60 min (or any constant). The 60-min cut is not yet wrong on wave-9, but its margin to the fast edge is down to 6.4 min and the edge climbs ~14 min per wave, so it fails within one step.** | 60-min margin: 34.8 -> 21.0 -> 6.4 min. A fast row aged 54-68 min at the next pass is the predicted misclassification; test it on wave-10. |
| 3 | **Split the legs when reporting: quote filed->commit (measured, tier D/C) and commit->note separately as their own clocks, and label claim->landed a bound while claim instants are NIC. Never quote one point.** | Wave-9: filed->commit 20.5-188.7 min (n=6, measured upper bound); commit->note 144-174 s (tier B/C), inside the 115-212 s union. Wave-9's commit window is 18 s against a 12-s hub window, so no per-row note stamp is recoverable. |
| 4 | **Use the filing stamp only to order rows inside one pass, never to predict a cross-wave wait.** | 7 within-wave multi-row batches, spread 0.05-0.68 min; the same 11:34Z batch moves 38.9-39.0 -> 53.5-53.7 min (1.38x) and 08:53Z moves 111.0-111.3 -> 200.4 (1.80x) between waves. |
| 5 (REJECTED) | **Carry wave-6's 60-min slow cut as a permanent constant.** | Margin 34.8 -> 21.0 -> 6.4 min across three waves; fast edge advances ~14 min per wave. It still separates wave-9 by 6.4 min; it is one step from calling a 54-68 min fast row slow. |
| 6 (REJECTED) | **Classify by filing batch, seat identity, or seat score.** | Filing batch: 08:53Z 1.80x, 11:34Z 1.38x across waves. Seat: git25 2.17x, git7 1.11x across waves. Seat score is unmeasurable in-clone (git4's debt, cited). None of the three is disjoint fast-vs-slow across waves; board age is (n=27). |
| 7 (REJECTED) | **Plan from the cohort median as the expected wait.** | Wave-6 median 111.1 and wave-8 median 126.0 sit at/inside their empty zones; wave-9 median 53.6 is a real cluster member. The median's meaning flips with which cluster straddles it; use band medians (fast 20.5-53.7, slow 111.0-200.4). |

Winner: rule 1. It is the only rule that classifies all 27 rows of three independently-filed waves on the one clock fixed at filing and readable in-clone, with an empty zone that survives at a width stable to 1.2 min across the three passes. Rules 2-4 sequence and instrument it; rules 5-7 are rejected on this cohort's own numbers.

Measurable check for the winner (DONE WHEN for its follow-up row): at wave-10, rows whose board age at their landing commit falls inside that pass's empty interval are not re-routed inside the zone, and the first re-route issued past the zone lands only on rows whose board age exceeds that pass's observed max. Additionally, any row with board age 54-68 min at the pass either lands as fast (proving the 60-min constant wrong) or is correctly re-routed by the per-pass zone (proving rule 1 right); record which.

## Limits / unscanned scope (stated honestly)

- Claim instants are NIC in this clone; `burst/supervisor.py:102-106` `notes_of` drops event `at` (verified this run, lines 102-106), so every cycle here is filed->commit, an upper bound on claim->commit. For the fast rows the bound is tight (wave-9 fast max 53.7 min); for the slow rows it is loose (wave-9 slow 140.6-188.7 min), and a slow row claimed 30 min before its pass would have a true cycle of ~110-160 min inside that bound. Only the banding, not the slow point values, survives the missing claim leg.
- Landing times are git commits, not LANDED notes. The commit-to-note lag is a bracket from four dated anchors (115-121 s n=2; 139-181 s n=4; 136-212 s n=8; 144-174 s n=6). Wave-9's hub window is 12 s against an 18.0 s commit window, so per-row note lags inside wave-9 are unscanned and every note-anchored value is a bracket.
- The wave-9 cohort is reconstructed from git (6 commits, one per seat) and matches the brief's 6 seats. It is labelled a reconstruction, not a hub join. No board export exists in this clone. A row claimed in the 12:28Z pass that landed later, or a seat whose row landed in the pass without a carrier commit here, would be invisible; non-git seats are unscanned.
- The brief lists git19 both in its zero-open set (git19,22,25,28) and in its blocked-12 HELP originals. This study measures git19's wave-9 landing as a landing and does not adjudicate whether the seat was zero-open at the probe; the blocked-12 set is cited, never edited.
- Only 4 of the 6 wave-9 seats (git19, git22, git25, git28) are allocated replacement studies; git6 and git7 are not, matching the brief's zero-open set of 4. The landing count (6) is not the fill count (4), corroborating the wave-8 fill-size finding (`studies/git11-claimed-to-land-cycle-time-wave8-1214.md`, 2026-12-14); this file cites it and does not re-claim the fill-sizing facet.
- Wave numbering and the hub window are taken from the brief (tier B). The git pass is identified by matching the 6 seats to the window and the 144-174 s note lag; if the hub recorded a different pass under the same window, this study would mislabel it, but the seat match and lag class make that unlikely.

## Sources (dated; reference date 2026-12-14)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| 1 | This checkout: `git log --all --format='%ct|%h|%s'`, wave-9 commits 12:28:08-12:28:26Z on git6,7,19,22,25,28 | 2026-12-14 | tool | Per-row landed commits and row ids |
| 2 | Brief of row t_261214124235a79d47: hub window 2026-12-14T12:30:50-12:31:02Z, seats git6,7,19,22,25,28, proofs PASS | 2026-12-14 | tool | Cohort definition and note-lag bracket |
| 3 | `studies/git11-claimed-to-land-cycle-time-wave8-1214.md` | 2026-12-14 | method | Wave-8 reconstruction, two-cohort zone, lag anchors |
| 4 | `studies/git5-claimed-to-land-cycle-time-wave6-1214.md` | 2026-12-14 | method | Wave-6 reconstruction and the 60-min cut |
| 5 | `studies/git4-claim-to-landed-wave-1214.md:25-28` | 2026-12-14 | method | Three-clock trap; failed-to-claim censoring |
| 6 | `studies/git13-claim-latency-scoreband-1214.md:38,86,95` | 2026-12-14 | method | Claim instant NIC; three clocks to keep |
| 7 | `studies/git46-wave5-seat-latency-1214.md:86-89,105` | 2026-12-14 | method | Pass-plus-lag slow call; per-pass cut discipline |
| 8 | `studies/git22-zero-open-seat-detector-1210.md:25` | 2026-12-10 | method | Zero-open definition used in the fill-size cross-check |
| 9 | `burst/supervisor.py:33` (`NAP_S = 60`) and `:102-106` (`notes_of` drops `at`) | 2026-12-14 | tool | Claim-lag bound and claim-leg NIC |

In-threshold tally: 9 dated sources, all 2026-12-10 or later, within the 60-day tool threshold.

## CHECK

Brief CHECK: `test -f studies/git22-claimed-to-land-cycle-time-wave9-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git22-claimed-to-land-cycle-time-wave9-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git22-claimed-to-land-cycle-time-wave9-1214.md --today 2026-12-14` (expect exit 0, no STALE line).

Scope: `git status --porcelain` shows only `studies/git22-claimed-to-land-cycle-time-wave9-1214.md` added (the pre-existing harness `opencode.json` edit is restored and never committed).

## FILES

studies/git22-claimed-to-land-cycle-time-wave9-1214.md (new, this file only)
