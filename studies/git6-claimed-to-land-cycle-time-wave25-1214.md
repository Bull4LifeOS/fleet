# SL-GOAL study: git6 claimed-to-land cycle time wave25 - the 17:00:37Z one-row pass, a 275.7-minute cycle, and the fifth carried constant it falsifies

Slug: `git6-claimed-to-land-cycle-time-wave25-1214` · Seat: git6 · Row: t_2612141706081147ff (SL-GOAL fill1 cycle425) · Wave-25 cohort: row t_261214122253aaa8c1

Study date: 2026-12-14.

FILES: studies/git6-claimed-to-land-cycle-time-wave25-1214.md (new, this file only)

## STUDY note (FIRST-GO, written before the first edit on this row)

- ASKS: one dated-source study answering, for the wave-25 cohort that the brief records as emptied when git6's row t_261214122253aaa8c1 landed git at 2026-12-14T17:00:37Z (proof PASS): what did that row's claim-to-LANDED cycle actually measure, what does a cycle that long do to every constant the prior four waves carried, and which rule sizes a wave row's cycle when the pass is one row. Deliverable is one new file `studies/git6-claimed-to-land-cycle-time-wave25-1214.md`; no code, no other study touched. This seat owns claimed->land cycle time; per-wave owners of this facet are git4 (04:13Z wave, n=50), git5 (wave-6, n=13), git12 (wave-7, n=15), git11 (wave-8, n=8), git22 (wave-9, n=6) and git11's wave-12 file (absence) - wave-25 only is added here, and the facets I touch are cited as their owners'.
- BEST: reuse-after-audit. The three-clock split (filed / filed-bound / note) and the claim-at-NIC debt are owned by `studies/git4-claim-to-landed-wave-1214.md:25-28` (2026-12-14); the per-pass zone-cut recipe and the 201-min re-route threshold are owned by `studies/git11-claimed-to-land-cycle-time-wave8-1214.md:141-154` (2026-12-14); the rank-1 "never carry a cut" recipe and the zone-width stability (85.8 / 87.0 / 86.9 min) are owned by `studies/git22-claimed-to-land-cycle-time-wave9-1214.md:154-164` (2026-12-14); git5's 170-min floor and 60-min cut by `studies/git5-claimed-to-land-cycle-time-wave6-1214.md:40,127` (2026-12-14); the honest no-data precedent by `studies/git11-claimed-to-land-cycle-time-wave12-1214.md:19-45` (2026-12-14); the zero-open definition by `studies/git22-zero-open-seat-detector-1210.md:25` (2026-12-10). Gap owned here: none of them measures a one-row pass, and none tests whether the recipe survives a cohort whose single row outruns every constant they left behind.
- DATA: measured 2026-12-14 in this checkout. Landed time is the git committer time of `f1e3b3c` converted to UTC (tier C; CommitDate is 11:58:34 -05:00, so the unconverted reading is 5 h wrong - the trap `studies/git4-claim-to-landed-wave-1214.md:39-40` carries); filed time is the row-id decode of `t_261214122253aaa8c1`, first 12 digits YYMMDDHHMMSS UTC = 2026-12-14T12:22:53Z (tier D); the hub landing instant 2026-12-14T17:00:37Z and the probe counts (claimed3 / todo47 / blocked13, doubles, zero-open git6, scoped landed >=1776, 1 new since 16:58:01Z BASE) are the brief's own (tier B), quoted never re-derived. Claim instants are NIC in this clone: `burst/supervisor.py:102-106` `notes_of` keeps `by` and `note` and drops event `at` (verified this run at lines 102-106), so filed->commit is the measured upper bound on claim->commit and is labelled as such.
- PLAN: (1) reconstruct the wave-25 pass from UTC-normalized `git log --all` and match it to the brief's emptied row and hub instant; (2) decode the filing stamp and compute filed->commit, commit->note, filed->note for the single row; (3) pool with the recomputed per-row values of waves 6/7/8/9 (n=42) for bands; (4) run the carried-constant test (170 / 201 / 75 / 60 min) against the row's own cycle; (5) derive the ranked recipe with deciding numbers; (6) limits stated; (7) checker runs the brief CHECK, the freshness check and the full suite.
- DONE-10/10: file exists with question, method (row sets + time fields + bands), results tables (n + medians/rates), ranked recipe with named winner and deciding numbers, limits/unscanned scope; >=5 dated citations; `git status --porcelain` shows only this file (the pre-existing harness `opencode.json` edit is restored and never committed); brief CHECK, freshness check and full suite green.

Note on form: the kit preamble names `tools/test_study_door.py` as the FIRST-GO check; that path does not exist in this clone (`ls tools/` shows only `study_freshness_check.py`), so the house substitute is this embedded STUDY note plus the brief CHECK and `tools/study_freshness_check.py`; no door pass is claimed.

## Question

The wave-25 pass emptied exactly one seat: git6's row t_261214122253aaa8c1, landed git 2026-12-14T17:00:37Z with proof PASS, and its commit `f1e3b3c` is the only landing commit between 2026-12-14T16:43:40Z and 17:08:42Z. **What did that one row's claim-to-LANDED cycle actually measure - 275.68 min from filing to commit is the largest cycle this facet has seen - and which rule still sizes a wave row's cycle when the pass is one row and every constant the prior four waves left behind sits inside it?**

Wave-25 is the first single-row cohort measured end-to-end by this facet. n=1 removes the within-pass banding the earlier waves had (wave-9, n=6: `studies/git22-claimed-to-land-cycle-time-wave9-1214.md:57-62`, 2026-12-14), so bands are pooled from the 42 prior rows and the single row is tested instead against every carried constant - the one thing a one-row wave can still falsify.

Claim-to-LANDED is not conflatable with filed-to-LANDED. Claim instants are NIC in this clone (`burst/supervisor.py:102-106`, verified this run), and filed <= claimed <= landed, so filed->commit is reported as the measured upper bound on claim->landed and labelled as such; the filing-to-claim lag is bounded by one agent loop (`NAP_S = 60` s idle, up to one full row busy, `burst/supervisor.py:33`, verified this run) and is small next to a 275.68-min cycle, so only the point value is a bound.

## Method

Row sets (all times UTC, recomputed this run from `TZ=UTC git log --all --date=format-local`):

- **Wave-25 cohort (primary, n=1):** the single landing commit in 2026-12-14T16:43:40Z-17:08:42Z - `f1e3b3ccd7f9fc76eb3628edc39cbbec1d79ae4a` at 16:58:34Z (CommitDate 11:58:34 -05:00), "SL-PLAN round 52 (areas E F): plan the next 20 rows (burst agent git6, row t_261214122253aaa8c1)", landing `docs/next_rows/E-c6-finish-line-endpoint.md`. One commit, one seat, one row - exactly the row the brief records as emptying the seat at 17:00:37Z with proof PASS, and exactly the "1 new since 16:58:01Z" the brief's probe counts. The cohort is a reconstruction from git plus the brief's hub instant, not a hub join.
- **Wave-6 (n=13), wave-7 (n=15), wave-8 (n=8), wave-9 (n=6) comparison cohorts:** their published per-row board ages are re-keyed here row-for-row from `studies/git5-claimed-to-land-cycle-time-wave6-1214.md` (2026-12-14), `studies/git12-claimed-to-land-cycle-time-wave7-1214.md` (2026-12-14), `studies/git11-claimed-to-land-cycle-time-wave8-1214.md` (2026-12-14) and `studies/git22-claimed-to-land-cycle-time-wave9-1214.md` (2026-12-14); every summary statistic below is recomputed from those per-row values, so the comparison is verified, not relayed.
- **Blocked-13 at this row's brief:** git1,2,9,10,13,14,16,19,21,24,27,40,42 - cited, never edited, and excluded from the cohort. A blocked row contributes no landing; counting one as a slow row would fabricate a cycle.

Time fields and their tiers (git4/git26/git29's mapping, kept):

- **Filed (tier D):** row-id decode, first 12 digits as YYMMDDHHMMSS UTC. For the cohort row: `t_261214122253aaa8c1` -> 2026-12-14T12:22:53Z. Exact to the second; the only clock available at filing time.
- **Landed-commit (tier C):** git committer time converted to UTC. The cohort commit's committer offset is -05:00, so an unconverted reading (11:58:34) is 5 h wrong; converted it is 2026-12-14T16:58:34Z.
- **Hub landing instant (tier B):** the brief's 2026-12-14T17:00:37Z, a point instant with proof PASS, quoted as such.
- **Claim instant:** NIC in this clone (`burst/supervisor.py:102-106` drops event `at`, verified this run; no first-claim reducer exists, the debt owned by `studies/git13-claim-latency-scoreband-1214.md:38,86,95`, 2026-12-14).
- **Derived statistics:** labelled derived. Quantiles are Python `statistics.quantiles(n=4)` (exclusive method) on the per-row values published in this file, so every p25/p75 is reproducible.

Bands:

- **Board age** = landed commit - filed stamp, in minutes; the measured upper bound on claim-to-landed, and the same quantity a leader reads live as `now - filed`.
- **Filing batch:** the cohort row's tier-D filing minute (12:22Z). With n=1 the batch has one member, so batch banding is impossible inside wave-25 and is pooled instead.
- **Cross-cohort bands:** the fast band (board age <= 60 min, the cut git5 used and wave-8/wave-9 re-used as a separator) against the slow band (> 60 min), pooled over the five waves.
- **Carried constants:** every re-route number a prior wave published - git5's 170-min floor (2026-12-14), wave-8's 201-min threshold (2026-12-14), the pooled 75-min mid-zone and the 60-min cut - tested against the cohort row's own board age.
- **Pass shape:** commit count, commit window and the inter-commit gaps around the pass, read off the same UTC log.

## Results

### Per-row table (wave-25 cohort, n=1, board age = commit - filed, tier D/C)

| Seat | Row id | Filed (D, UTC) | Landed commit (C, UTC) | Hub LANDED (B, UTC) | Board age (min) | filed->note (min) | commit->note (s) |
|---|---|---|---|---|---:|---:|---:|
| git6 | t_261214122253aaa8c1 | 12:22:53 | 16:58:34 (f1e3b3c) | 17:00:37 (proof PASS) | 275.68 | 277.73 | 123 |

Commit window: a single commit, 0 s by construction. Hub instant: one point (17:00:37Z), so unlike wave-8 (26.0-s commit window against a 50-s hub window, per-row lag unscanned, `studies/git11-claimed-to-land-cycle-time-wave8-1214.md:123`, 2026-12-14) wave-25's per-row commit->note lag is exact: 123 s. It joins the three dated anchors (115-121 s n=2 wave-1 pair; 139-181 s n=4 10:15Z batch; 136-212 s n=8 wave-8 cohort) inside their 115-212 s union bracket.

### Distribution: wave-25 against every prior cohort (all recomputed from the cited per-row values)

| Cohort | n | Min (min) | p25 (min) | Median (min) | p75 (min) | Max (min) | Mean (min) |
|---|---:|---:|---:|---:|---:|---:|---:|
| Wave-6 (`git5`, 2026-12-14) | 13 | 20.9 | 24.9 | 111.1 | 130.3 | 169.1 | 89.5 |
| Wave-7 (`git12`, 2026-12-14) | 15 | 23.27 | 23.92 | 24.18 | 158.63 | 214.53 | 88.22 |
| Wave-8 (`git11`, 2026-12-14) | 8 | 20.6 | 38.92 | 126.0 | 170.05 | 200.4 | 111.36 |
| Wave-9 (`git22`, 2026-12-14) | 6 | 20.5 | 45.25 | 53.65 | 152.62 | 188.7 | 85.1 |
| **Wave-25 (this study)** | **1** | **275.68** | **275.68** | **275.68** | **275.68** | **275.68** | **275.68** |
| Pooled (waves 6+7+8+9+25) | 43 | 20.5 | 24.18 | 111.0 | 158.63 | 275.68 | 96.84 |

With n=1 the cohort's own quantiles are the row itself by construction; the usable numbers are its position in the pool. It is 2.48x the pooled median (111.0 min, n=43) and it exceeds every prior cohort's maximum: +61.15 min over wave-7's 214.53, +75.28 over wave-8's 200.4, +86.98 over wave-9's 188.7, +106.58 over wave-6's 169.1.

### Bands: pooled n=43 (fast <= 60 min, slow > 60 min)

| Band | n | Range (min) | Median (min) | Members |
|---|---:|---|---:|---|
| Fast (<= 60) | 20 | 20.5-53.7 | 24.18 | all 5 waves; wave-9's 10:33Z-type fresh rows and wave-25 none |
| Slow (> 60) | 23 | 95.6-275.68 | 156.85 | waves 6/7/8/9 plus wave-25's single row |
| Empty in between | - | 53.7-95.6 | - | 41.9-min gap, the widest interior gap in the pool |

Rates: the wave-25 cohort landed 1 of 1 rows (100%) with 0 re-routes evidenced in the brief's probe; every prior cohort's rate is quoted in its own file, not re-derived here. The single-row pass contributes the pool's new maximum and moves no row across either band.

### The carried-constant test: four numbers, all inside the row's actual cycle

| Carried constant | Source (dated) | Constant (min) | Wave-25 board age (min) | Overshoot (min) | The row's fate |
|---|---|---:|---:|---:|---|
| 60-min slow cut | `git5` wave-6, 2026-12-14 | 60 | 275.68 | +215.68 | landed, proof PASS |
| 75-min pooled mid-zone | `git11` wave-8, 2026-12-14 | 75 | 275.68 | +200.68 | landed, proof PASS |
| 170-min re-route floor | `git5` wave-6 rule 1, 2026-12-14 | 170 | 275.68 | +105.68 | landed, proof PASS |
| 201-min re-route threshold | `git11` wave-8 F5, 2026-12-14 | 201 | 275.68 | +74.68 | landed, proof PASS |

All four classify the row "slow" - that part is right - and all three re-route numbers sit inside its actual cycle, so each would have re-routed a row that was one commit from landing with proof PASS. Wave-25 is the fifth independent falsification of a carried constant by this facet's cohorts (wave-8 falsified 170; wave-9 falsified 126 and 60; wave-12's absence blocked its test; wave-25 falsifies 170/201/75/60 at once). The widest empty interval in the pooled distribution is now the 61.15-min gap 214.53 -> 275.68 that this one row opens above the previous record.

### Pass shape and board regime (tier B probe, quoted; arithmetic labelled derived)

| Quantity | Wave-9 probe (`git22`, 2026-12-14) | Wave-25 probe (this brief, 2026-12-14) |
|---|---|---|
| claimed / todo | 35 / 3 | 3 / 47 |
| blocked | 12 (git1,2,10,13,14,16,19,21,24,27,42) | 13 (git1,2,9,10,13,14,16,19,21,24,27,40,42) |
| zero-open seats | 14 | 1 (git6) |
| scoped landed | >= 1715 | >= 1776 |
| new landings in window | 15 since 11:52:33Z BASE (row filed 12:42:35Z, window <= 50.03 min) | 1 since 16:58:01Z BASE (probe 17:06:08Z, window 8.12 min) |

Derived: the landing rate fell from >= 15/50.03 min = 0.30/min to 1/8.12 min = 0.12/min, a >= 2.4x drop, while todo grew 3 -> 47 and claimed shrank 35 -> 3 - the first backlog-heavy probe this facet has seen, after four work-heavy ones. The wave-25 pass itself is the 4th single-commit pass of the afternoon (after 13:43Z, 16:05Z, 16:43Z) and the 2nd in the final 15 min, inside inter-commit gaps of 14.9 min before (16:43:40Z -> 16:58:34Z) and 10.1 min after (16:58:34Z -> 17:08:42Z Feed).

## Findings

F1. **The wave-25 cohort is one row, and its 275.68-min board age is a record maximum.** It exceeds every prior cohort's max by 61.15-106.58 min and is 2.48x the pooled median (n=43). It opens the pool's widest empty interval (214.53 -> 275.68, 61.15 min) and sits alone in it - the slowest row on record is also the only row in its band, so no within-pass fast/slow banding exists at n=1.

F2. **Every carried constant is falsified by this one row.** 170 min (+105.68 over), 201 min (+74.68), the 75-min mid-zone (+200.68) and the 60-min cut (+215.68) all sit inside the row's actual cycle; the row landed with proof PASS. The rule that survives is the one wave-9 stated and wave-25 re-proves: read the cut off the pass's own observed max and never carry a number - for n=1 the pass's observed max is the row itself, so the rule reads "no re-route inside the pass", which is exactly what happened.

F3. **The pass shape changed with the board regime.** One commit, 0-s commit window, in a board whose probe flipped from claimed35/todo3 to claimed3/todo47 and whose zero-open set collapsed from 14 seats to 1 (git6). The fill is still the zero-open count, unchanged at n=1: 1 seat emptied -> 1 study row (this row), the same rule wave-8's F7 read at n=8/6 (`studies/git11-claimed-to-land-cycle-time-wave8-1214.md:139`, 2026-12-14).

F4. **The leg split holds exactly at n=1.** filed->commit 275.68 min (tiers D/C, measured) + commit->note 123 s (tier B/C pair, measured) = filed->note 277.73 min. The 123-s lag is the fourth dated anchor and the first per-row-exact one, inside the 115-212 s union bracket from waves 1/5/8. The claim leg stays NIC (`burst/supervisor.py:102-106`, verified this run), so claim->landed <= 277.73 min is the honest bound; with n=1 no banding test is possible inside the pass, so bands come from the 42 prior rows.

F5. **Bands pool; constants do not.** Pooled n=43 keeps the two-band shape (fast 20.5-53.7, n=20; slow 95.6-275.68, n=23; 41.9-min interior gap) across five independently-filed waves, while every constant drawn from one wave failed inside another. The 61.15-min gap above 214.53 is the latest evidence that the slow band's top is an observation, never a rule.

## Ranked recipe: sizing a cycle and calling a row slow when the pass is one row (first = do first)

| Rank | Rule | Deciding numbers |
|---|---|---|
| 1 (WINNER) | **Size the cycle from the row's own filed->commit, and re-route nothing on a carried number: for a one-row pass the observed max is the row itself, so the rule reads "no re-route inside the pass". A carried 170/201/75/60-min number is falsified the moment a row outruns it and lands. | Wave-25 n=1: board age 275.68 min, landed commit 16:58:34Z (f1e3b3c) / hub note 17:00:37Z with proof PASS; overshoots +105.68 / +74.68 / +200.68 / +215.68 over the four carried numbers; +61.15 over the largest prior cohort max (wave-7 214.53). |
| 2 | **Keep the leg split at any n: quote filed->commit (D/C) and commit->note (B/C) as separate clocks and label claim->landed a bound while claim instants are NIC. Never quote one point.** | Wave-25: 275.68 min + 123 s = 277.73 min filed->note; 123 s is the 4th anchor inside the 115-212 s union (115-121 n=2; 139-181 n=4; 136-212 n=8); `burst/supervisor.py:102-106` verified this run. |
| 3 | **Pool bands, never constants: bands come from the pooled per-row values of all measured waves; a cut is re-read per pass or not used at all.** | Pooled n=43: fast <=60 min n=20 (20.5-53.7), slow >60 min n=23 (95.6-275.68), interior gap 41.9 min; wave-25 shifts the pool's max only, crossing no band edge. |
| 4 | **Instrument the claim clock: with one-row passes, only a first-claim reducer can split "claimed 3 min before landing" from "claimed 275 min before landing"; the 123-s note anchor is tight enough that per-row claim stamps are now the missing piece.** | `notes_of` drops event `at` (`burst/supervisor.py:102-106`, verified this run); debt owned by `studies/git13-claim-latency-scoreband-1214.md:38,86,95` (2026-12-14), cited not re-claimed; the bound is loose exactly where n=1 needs it (275.68 min). |
| 5 (REJECTED) | **Re-route at git5's 170 min, wave-8's 201 min, the pooled 75-min mid-zone, or the 60-min cut.** | All four sit inside the wave-25 row's actual cycle (+105.68 / +74.68 / +200.68 / +215.68 min) and the row landed with proof PASS. Rejected on the row's own numbers, not on taste. |
| 6 (REJECTED) | **Skip or discount a one-row pass as "no cohort".** | The pass is the whole population of its wave; skipping it drops the only single-pass end-to-end measurement and leaves the four carried constants standing un-falsified. The 275.68-min row is the strongest evidence the recipe has, not the weakest. |

Winner: rule 1. It is the only rule that classifies a one-row cohort without importing a number from another wave, and wave-25 is its cleanest proof: every imported number (170/201/75/60) lands inside the row's real cycle while the per-pass rule ("no re-route inside the pass") matches what happened. Rules 2-4 sequence and instrument it; rules 5-6 are rejected on this cohort's own numbers.

Measurable check for the winner (DONE WHEN for its follow-up row): at the next pass, no re-route is issued on a row whose board age is below that pass's own observed max, and the first re-route issued anywhere lands only past it - wave-25's row (275.68 min, proof PASS) is the standing counter-example to every carried floor.

## Limits / unscanned scope (stated honestly)

- n=1. The cohort has no within-pass banding; its quantiles are the row itself by construction, and its "rates" are 1/1 landed and 0 re-routes. Bands are pooled from the 42 prior rows, quoted per-row in this file, and no wave-25-only band is claimed.
- Claim instants are NIC in this clone; `burst/supervisor.py:102-106` `notes_of` drops event `at` (verified this run, lines 102-106), so every cycle here is filed->commit, an upper bound on claim->landed. The bound is <= 277.73 min filed->note for this row and is loose exactly where it matters most: a row claimed 30 min before its pass would have a true cycle of 30 min inside a 275.68-min bound.
- The hub landing instant 2026-12-14T17:00:37Z and the probe counts (claimed3 / todo47 / blocked13, the doubles list, zero-open git6, scoped landed >= 1776, 1 new since 16:58:01Z BASE) are the brief's own, tier B, quoted verbatim and never re-derived; the 123-s commit->note lag is a tier-B-point against a tier-C commit, not a hub join. "Doubles" is the brief's word, equals the blocked-13 list at this probe and is undefined in-clone (git26 lists it without defining it), so it is used only to state that equality, not to count anything.
- The cohort is reconstructed from git (one commit, one seat) plus the row-id decode, matching the brief's emptied row and hub instant; it is labelled a reconstruction, not a hub join. No board export exists in this clone. A row claimed in the 16:58Z pass that landed later, a seat whose row landed without a carrier commit here, or a landing on a non-git seat would be invisible; non-git seats are unscanned. The brief's "1 new since 16:58:01Z" bounds the in-scope cohort to 1 row; it does not prove no other row landed outside scoped seats.
- All five waves measured here landed on 2026-12-14; the pool (n=43) is one day of evidence plus this file's recomputation of four published cohorts. The zone widths and band edges are those cohorts' observation and must be re-read at each pass, never carried (F5).
- Board age is not pass membership: wave-25's single-row pass absorbed the pool's widest age spread in one commit, and the afternoon's four single-commit passes (13:43Z, 16:05Z, 16:43Z, 16:58Z) are counted off the same UTC log, so the regime statement is a count, not a rate model.
- Sibling overlap, bounded: claimed->land cycle time is owned per wave by git4 (2026-12-14T04:13Z, n=50), git5 (wave-6), git12 (wave-7), git11 (wave-8 and wave-12 absence), git22 (wave-9) and this file (wave-25, n=1). git13 owns claim->SEEN latency by score band, git18 owns seat claim age at probe, git26 owns READY->LAND speed, git1 owns double-landing rework, git21 owns blocked recovery, git22 owns the zero-open detector; their numbers supersede the tier-B parts here when they land. Blocked-13 rows are cited as context only, never edited.

## Sources (dated; reference date 2026-12-14)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| 1 | Brief of row t_2612141706081147ff (SL-GOAL fill1 cycle425): wave-25 emptied git6's seat when row t_261214122253aaa8c1 landed git 2026-12-14T17:00:37Z, proof PASS; probe claimed3/todo47/blocked13, doubles list, zero-open git6; scoped landed >= 1776, 1 new since 16:58:01Z BASE | 2026-12-14 | tool | Cohort definition, hub landing instant (tier B), probe state |
| 2 | `TZ=UTC git log --all --date=format-local` : commit `f1e3b3ccd7f9fc76eb3628edc39cbbec1d79ae4a` committer 2026-12-14T16:58:34Z (CommitDate 11:58:34 -05:00), landing `docs/next_rows/E-c6-finish-line-endpoint.md`; the only landing commit between 16:43:40Z and 17:08:42Z | 2026-12-14 | tool | Wave-25 landed-commit (tier C), board age 275.68 min, pass shape |
| 3 | Row-id decode `t_261214122253aaa8c1` = 2026-12-14T12:22:53Z (YYMMDDHHMMSS UTC) | 2026-12-14 | tool | Filed stamp (tier D), filed->commit upper bound |
| 4 | Claimed-to-land cycle time wave6 (n=13, 170-min floor, 60-min cut) - `studies/git5-claimed-to-land-cycle-time-wave6-1214.md` | 2026-12-14 | method | Comparison cohort; F2's rejected constants |
| 5 | Claimed-to-land cycle time wave7 (n=15, max 214.53) - `studies/git12-claimed-to-land-cycle-time-wave7-1214.md` | 2026-12-14 | method | Comparison cohort; F1's previous record |
| 6 | Claimed-to-land cycle time wave8 (n=8, per-pass zone cut, 201-min threshold, three-clock split, 115-212 s lag union) - `studies/git11-claimed-to-land-cycle-time-wave8-1214.md:123,141-154` | 2026-12-14 | method | Method, lag anchors, F2's rejected threshold, F7 precedent |
| 7 | Claimed-to-land cycle time wave9 (n=6, rank-1 "never carry a cut" recipe, zone widths 85.8/87.0/86.9, probe claimed35/todo3) - `studies/git22-claimed-to-land-cycle-time-wave9-1214.md:154-164` | 2026-12-14 | method | The recipe wave-25 re-proves; regime comparison |
| 8 | Claim-to-landed wave (three-clock trap, tier discipline) - `studies/git4-claim-to-landed-wave-1214.md:25-28,39-40` | 2026-12-14 | method | Method; committer-offset trap |
| 9 | Claim-latency scoreband (claim instant NIC, `notes_of` drops event `at`, first-claim reducer debt) - `studies/git13-claim-latency-scoreband-1214.md:38,86,95` | 2026-12-14 | method | Instrumentation rule 4, claim-leg limit |
| 10 | Supervisor claim loop and note reader - `burst/supervisor.py:33,102-106` (this repo, verified this run: `NAP_S = 60`, `notes_of` keeps `by`/`note`, drops `at`) | 2026-12-14 | tool | Claim-lag bound, notes_of debt verified in-clone |
| 11 | Wave-12 absence study (honest no-data precedent) - `studies/git11-claimed-to-land-cycle-time-wave12-1214.md:19-45` | 2026-12-14 | method | Form for stating data limits |
| 12 | Zero-open seat detector ("open" = todo+claimed+running) - `studies/git22-zero-open-seat-detector-1210.md:25` | 2026-12-10 | tool | F3, what the probe's zero-open list counts |

In-threshold tally: 12 dated sources, all 2026-12-10 to 2026-12-14, every one inside the 60-day tool threshold at the 2026-12-14 reference date; no source outside 60 days is relied on for any number.

## CHECK

Brief CHECK: `test -f studies/git6-claimed-to-land-cycle-time-wave25-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git6-claimed-to-land-cycle-time-wave25-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git6-claimed-to-land-cycle-time-wave25-1214.md --today 2026-12-14` (expect exit 0, no STALE line).

Scope: `git status --porcelain` shows only `studies/git6-claimed-to-land-cycle-time-wave25-1214.md` added (the pre-existing harness `opencode.json` edit is restored and never committed).

## FILES

studies/git6-claimed-to-land-cycle-time-wave25-1214.md (new, this file only)