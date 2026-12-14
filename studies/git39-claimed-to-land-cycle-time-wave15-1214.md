# SL-GOAL study: git39 claimed-to-land cycle time wave15 - the 13:58Z pass, 3 rows on 3 seats, and the filing-cohort split that survives a 6-pass test

Slug: `git39-claimed-to-land-cycle-time-wave15-1214` · Seat: git39 · Row: t_261214141059608313 (SL-GOAL fill3, cycle408)
Study date: 2026-12-14. Censor clocks: hub probe 2026-12-14T14:00:22Z-14:00:26Z (the 3-row landing wave) and the wave-12 probe 2026-12-14T13:15:50Z-13:16:37Z used as the comparison cohort.

FILES: studies/git39-claimed-to-land-cycle-time-wave15-1214.md (new, this file only)

## STUDY note (FIRST-GO, written before the first edit on this row)

The kit names `tools/test_study_door.py` as this note's check; it does not exist in this checkout (measured 2026-12-14, `ls tools/test_study_door.py` = no such file), so per the in-tree precedent (`studies/git14-help-escape-resolution-rate-wave15-1214.md:8-13`, 2026-12-14) the note ships inside the deliverable and no door pass is claimed.

- **ASKS**: one dated-source study answering the git39 cycle408 allocation: the claimed->land cycle time on the wave-15 cohort — the 3 rows that landed git 2026-12-14T14:00:22Z-14:00:26Z (git14 t_261214122042e5a165, git39 t_261214100748254e1e, git40 t_26121413205236d85e; proofs PASS). What is the distribution (not one mean), which clock classifies a wave row's cycle without being re-read from scratch at every wave, and what ranked rule follows. Deliverable is this one new study file; no code, no other study touched.
- **BEST**: reuse-after-audit, gap only. The facet owns waves 6, 7, 8, 9 and 12 (`studies/git11-claimed-to-land-cycle-time-wave8-1214.md:165`, 2026-12-14) and nobody has measured wave-15. The second gap owned here: the wave-12 cohort's own file is BLOCKED on a false reading — `studies/git11-claimed-to-land-cycle-time-wave12-1214.md:19,30-33` (2026-12-14) claims "no git commits exist for wave-12" at 13:54Z, but seven seat-attributed squashes at 2026-12-14T13:13:16Z-13:13:33Z are in this clone (measured this run, tier M), so the first cycle-time measurement of the wave-12 cohort ships here as the comparison cohort.
- **DATA**: measured 2026-12-14 in this worktree at HEAD `bc4c772`. Tier M = git-log commit instants (`%cI` -> UTC; clone offset -05:00, an unconverted reading is 5 h wrong, `studies/git11-claimed-to-land-cycle-time-wave8-1214.md:35-38`). Tier D = row-id filed decode (first 12 digits YYMMDDHHMMSS UTC). Tier B = brief hub readings (probe 14:00:22Z-14:00:26Z; claimed20/todo30/blocked13; landed row ids; proofs PASS) and the wave-12 hub window 13:15:50Z-13:16:37Z via `studies/git35-verdict-wave12-ordering-1214.md:43-49`. Board `claimed_at` and per-row LANDED-note instants are NIC (`burst/supervisor.py:102-106` drops the event `at`), so every value here is filed->commit, the measured upper bound on claim->landed.
- **PLAN**: (1) pin the wave-15 cohort from the brief and the wave-12 cohort from git subjects; (2) compute filed->commit legs, distributions (inclusive of quartiles), pass shape and commit->hub lags; (3) classify by filing cohort (fresh vs carried) and test the empty-interval rule across six passes; (4) results tables with n + medians/rates; (5) ranked recipe with deciding numbers; (6) limits/unscanned scope; (7) checker passes run the brief CHECK, the freshness check and the full suite.
- **DONE-10/10**: this file exists; question, method (row sets + time fields + bands), results tables (n + medians/rates), ranked recipe with deciding numbers, limits/unscanned scope all present; >=5 dated citations; `git status` shows only this file; full suite green.

## Question

The brief records 3 rows that landed git 2026-12-14T14:00:22Z-14:00:26Z on seats git14, git39, git40 (proofs PASS). What did those 3 rows' claim-to-LANDED cycles actually measure — what is the distribution, not one mean — and which clock classifies a wave row's cycle without being re-read from scratch at every wave? Sub-questions: (a) is the wave-15 cohort's 5.9x spread (2241-13817 s) noise, or does one clock separate it exactly? (b) the wave-12 cohort landed 19 minutes earlier (commits 13:13:16Z-13:13:33Z, hub 13:15:50Z-13:16:37Z, n=7) and its own cycle-time file is BLOCKED on a false "no commits" reading — what do its cycles measure, now that the commits are read live? (c) two filing batches straddle both passes (fill14-cycle390's 10:07Z batch, fill6-cycle397's 12:20Z batch) — does filing batch set the cycle, or does pass membership? (d) what ranked rule follows for a leader deciding when to call a row slow?

Terms, as the tree defines them: the measured quantity is **board age = landing commit - filed stamp**, reported as the upper bound on claim->landed because filed <= claimed <= landed (the filing-to-claim lag is bounded by one agent loop, `NAP_S = 60` s idle up to one full row busy, `studies/git5-claimed-to-land-cycle-time-wave6-1214.md:13,23`, 2026-12-14). "Fresh" = the cohort rows from the most recent fill batch that contributed rows to the cohort before that pass; "carried" = everything older. A blocked row contributes no landing and is excluded (counting one as a slow row would fabricate a cycle).

One-line answer: **the wave-15 cohort's filed->commit cycles are 2241 / 5853 / 13817 s (n=3, median 5853 s = 1h37m33s), and the spread is filing-cohort-shaped, not noise: the one fresh row (fill7-cycle403) landed in 37.35 min while the two carried rows took 97.55 and 230.28 min. The same split holds 3/3 vs 6/6 pooled with the wave-12 cohort (n=10) measured here for the first time — its own file is BLOCKED on a "no commits" reading that the live git log refutes — across a 44.68 min empty interval. The family record max is now 233.97 min (git3, wave-12). Rule: classify by filing cohort at pass close and never re-route inside that pass's own fresh->carried empty interval.**

## Method

Row sets (all dates 2026-12-14; B = brief/hub reading, M = git-log measured in clone, D = row-id filed decode):

- **Wave-15 cohort C15** (this allocation): git39 (row t_261214100748254e1e), git40 (t_26121413205236d85e), git14 (t_261214122042e5a165). n=3, tier B seat+row ids from the brief, verified tier M: commits f9f7f59 (13:58:05Z), 8c6a891 (13:58:13Z), 877bc5c (13:58:15Z); hub LANDED window 2026-12-14T14:00:22Z-14:00:26Z tier B.
- **Wave-12 cohort C12** (gap owned here): the seven seat-attributed squashes in the commit window 2026-12-14T13:13:16Z-13:13:33Z — git36 (t_2612141007455eb79f, 0641f4b), git31 (t_261214100738955276, 29e1bcd), git40 (t_2612141007509b6452, 8e7694f), git18 (t_261214122044c4784a, f46cf2c), git35 (t_261214095807138085, b487cda), git11 (t_261214122039922eb7, ee1bc44), git3 (t_261214091935d7df1d, 30de340). n=7, tier M (subjects carry seat+row id), hub window 13:15:50Z-13:16:37Z tier B via `studies/git35-verdict-wave12-ordering-1214.md:43-49`.
- **Probe context** (tier B, not in any denominator): claimed20/todo30/blocked13 at the 14:00:22Z probe; scoped landed >=1749 (3 new since 14:00:16Z).
- **Blocked set at probe** (tier B, cited not edited): git1,2,9,10,13,14,16,19,21,24,27,40,42 — excluded from both cohorts; git14 and git40 are landing seats whose blocked rows stand (their own cycle rows here are new rows, not the blocked ones).

Time fields: filed (D) -> commit (M) -> hub LANDED window (B). Claim instants and per-row note instants are NIC (`burst/supervisor.py:102-106`), so no claim->land point is claimed anywhere; the filed->commit leg is the bound and the commit->hub-start offset is the note-lag bracket. Quartiles use Python `statistics.quantiles(n=4)` (exclusive method), the family method (`studies/git11-claimed-to-land-cycle-time-wave8-1214.md:35-41`).

Bands:

- **By pass**: wave-15 (commits 13:58:05Z-13:58:15Z, hub 14:00:22Z-14:00:26Z, n=3); wave-12 (commits 13:13:16Z-13:13:33Z, hub 13:15:50Z-13:16:37Z, n=7). No other landing pass exists between them (measured: the only seat-attributed squashes in 13:20:00Z-13:55:00Z are none).
- **By filing cohort**: fresh = rows of the latest contributing fill batch before the pass (wave-15: fill7-cycle403's 13:20:49Z-13:20:52Z batch -> git40 n=1; wave-12: fill6-cycle397's 12:20:39Z-12:20:46Z batch -> git11, git18, n=2); carried = all older fills (fill14-cycle390's 10:07Z batch, fill7-cycle389 09:58Z, fill10-cycle385 09:19Z).
- **By age bucket** (pooled n=10): fast <60 min; mid 60-120 min; slow >=120 min.
- **Pass shape**: commit window width, ordered gaps, commit->hub-start offsets (note-lag bracket), filing window width.

## Results

### Table 1 — wave-15 cohort per-row (n=3; commit order)

| Seat | Row id | Fill | Filed (D) | Commit (M) | sha | Board age s | Board age min | Cohort | Lag to hub start s |
|---|---|---|---|---|---|---:|---:|---|---:|
| git39 | t_261214100748254e1e | fill14-cycle390 | 10:07:48Z | 13:58:05Z | f9f7f59 | 13817 | 230.28 | carried | 137 |
| git40 | t_26121413205236d85e | fill7-cycle403 | 13:20:52Z | 13:58:13Z | 8c6a891 | 2241 | 37.35 | fresh | 129 |
| git14 | t_261214122042e5a165 | fill6-cycle397 | 12:20:42Z | 13:58:15Z | 877bc5c | 5853 | 97.55 | carried | 127 |

Cross-check (arithmetic on the two tiers): filed + lag = the brief-tier filed->hub legs quoted in `studies/git14-help-escape-resolution-rate-wave15-1214.md:201` — 5853+127 = 5980 s, 13817+137 = 13954 s, 2241+129 = 2370 s (2026-12-14). The two independent readings agree to the second.

### Table 2 — wave-15 distribution (n=3)

| Stat | s | min |
|---|---:|---:|
| min | 2241 | 37.35 |
| p25 | 2241 | 37.35 |
| median | 5853 | 97.55 |
| p75 | 13817 | 230.28 |
| max | 13817 | 230.28 |
| mean | 7303.7 | 121.73 |

Median = git14's row. Spread max/min = 13817/2241 = 6.17x, with wave-12's 14038/3159 = 4.44x the two tightest ratios in the family's record (wave-6 169.1/20.9 = 8.1x, wave-7 214.53/23.27 = 9.2x, wave-8 200.4/20.6 = 9.7x, wave-9 188.7/20.5 = 9.2x): both passes mix one fresh pair/single with a tight carried cluster, so a small train is narrow in ratio even though its absolute max sets a family record.

### Table 3 — wave-12 cohort per-row (n=7; commit order; first cycle-time measurement of this cohort)

| Seat | Row id | Fill | Filed (D) | Commit (M) | sha | Board age s | Board age min | Cohort | Lag to hub start s |
|---|---|---|---|---|---|---:|---:|---|---:|
| git36 | t_2612141007455eb79f | fill14-cycle390 | 10:07:45Z | 13:13:16Z | 0641f4b | 11131 | 185.52 | carried | 154 |
| git31 | t_261214100738955276 | fill14-cycle390 | 10:07:38Z | 13:13:18Z | 29e1bcd | 11140 | 185.67 | carried | 152 |
| git40 | t_2612141007509b6452 | fill14-cycle390 | 10:07:50Z | 13:13:20Z | 8e7694f | 11130 | 185.50 | carried | 150 |
| git18 | t_261214122044c4784a | fill6-cycle397 | 12:20:44Z | 13:13:23Z | f46cf2c | 3159 | 52.65 | fresh | 147 |
| git35 | t_261214095807138085 | fill7-cycle389 | 09:58:07Z | 13:13:27Z | b487cda | 11720 | 195.33 | carried | 143 |
| git11 | t_261214122039922eb7 | fill6-cycle397 | 12:20:39Z | 13:13:31Z | ee1bc44 | 3172 | 52.87 | fresh | 139 |
| git3 | t_261214091935d7df1d | fill10-cycle385 | 09:19:35Z | 13:13:33Z | 30de340 | 14038 | **233.97** | carried | 137 |

git3's row is the new family-wide maximum cycle, beating wave-7's 214.53 min (`studies/git12-claimed-to-land-cycle-time-wave7-1214.md:56-72`, 2026-12-14) by 19.44 min.

### Table 4 — wave-12 distribution and pooled (n=7; pooled n=10)

| Cohort | n | min | p25 | median | p75 | max | mean |
|---|---:|---:|---:|---:|---:|---:|---:|
| wave-12 (s) | 7 | 3159 | 3172 | 11131 | 11720 | 14038 | 9355.7 |
| wave-12 (min) | 7 | 52.65 | 52.87 | 185.52 | 195.33 | 233.97 | 155.93 |
| pooled (s) | 10 | 2241 | 3169 | 11130 | 12244 | 14038 | 8740.1 |
| pooled (min) | 10 | 37.35 | 52.81 | 185.51 | 204.07 | 233.97 | 145.67 |

Pooled age buckets: fast <60 min n=3 (2241, 3159, 3172 s); mid 60-120 min n=1 (5853 s); slow >=120 min n=6 (11130-14038 s). 6 of 10 measured rows carried more than 3h05m.

### Table 5 — filing-cohort split (fresh vs carried) and the empty interval, per pass

| Pass | n | Fresh rows (s) | Carried rows (s) | Empty interval s | Width min | Separation |
|---|---:|---|---|---|---:|---|
| wave-15 | 3 | 2241 (n=1) | 5853, 13817 (n=2, median 9835) | 2241 -> 5853 | 60.20 | 1/1 vs 2/2 |
| wave-12 | 7 | 3159, 3172 (n=2, median 3166) | 11130, 11131, 11140, 11720, 14038 (n=5, median 11140) | 3172 -> 11130 | 132.63 | 2/2 vs 5/5 |
| pooled | 10 | 2241, 3159, 3172 (n=3) | 5853, 11130, 11131, 11140, 11720, 13817, 14038 (n=6) | 3172 -> 5853 | 44.68 | 3/3 vs 6/6 |

Rates: fresh = 1/3 (33.3%) of wave-15 and 2/7 (28.6%) of wave-12; every fresh row in both passes is fast (3/3 < 53 min) and every carried row is slow (6/6 > 97 min). Pooled mid-zone cut = (3172+5853)/2 = 4512.5 s = 75.21 min.

### Table 6 — fresh/carried empty intervals across the family (six passes; waves 6-9 cited, 12+15 measured here)

| Pass | n | Fresh band (min) | Carried band (min) | Interval (min) | Width min |
|---|---:|---|---|---|---:|
| wave-6 | 13 | 20.9-25.2 (n=5) | 111.0-169.1 (n=8) | 25.2 -> 111.0 | 85.8 |
| wave-7 | 15 | 23.27-24.18 (n=8) | 95.60-214.53 (n=7) | 24.18 -> 95.60 | 71.42 |
| wave-8 | 8 | 20.57-42.30 (n=3) | 125.97-200.37 (n=5) | 42.30 -> 125.97 | 83.67 |
| wave-9 | 6 | 53.5-53.7 (n=3) | 140.6-188.7 (n=3) | 53.7 -> 140.6 | 86.9 |
| wave-12 | 7 | 52.65-52.87 (n=2) | 185.50-233.97 (n=5) | 52.87 -> 185.50 | 132.63 |
| wave-15 | 3 | 37.35 (n=1) | 97.55-230.28 (n=2) | 37.35 -> 97.55 | 60.20 |

The fresh edge sequence is 25.2 -> 24.18 -> 42.30 -> 53.7 -> 52.87 -> 37.35 min: it is not monotone, and wave-9's prediction that it "climbs ~14 min per wave" (`studies/git22-claimed-to-land-cycle-time-wave9-1214.md:110,157`, 2026-12-14) is refuted twice (52.87 at wave-12, 37.35 at wave-15), while the carried floor wanders 95.6-185.5 min across the six passes. The interval width (60.2-132.6 min across six passes) is not a constant either.

### Table 7 — pass shape and note-lag bracket (family record)

| Pass | n | Commit window s | Ordered gaps s | Hub window s | Commit->hub start s |
|---|---:|---:|---|---|---:|
| wave-7 | 15 | 47 | 3,1,10,2,10,2,2,2,2,2,2,3,3,3 (median 2, max 10) | 34 | 175-188 |
| wave-8 | 8 | 26.0 | — | 50 | 136-212 (162-186 ordered) |
| wave-9 | 6 | 18.0 | — | 12 | 144-174 |
| wave-12 | 7 | 17 | 2,2,3,4,4,2 (median 2, max 4) | 47 | 137-154 |
| wave-15 | 3 | 10 | 8,2 (median 5, max 8) | 4 | 127-137 |

Wave-15's commit window (10 s) is the family's narrowest and its hub window (4 s) is narrower than the commit window — only the second pass where that happens (wave-9: 12 s vs 18 s) — so per-row note anchoring is impossible from the brief alone and no per-row note lag is claimed. The 127-137 s bracket sits inside the family union 115-226 s (`studies/git11-claimed-to-land-cycle-time-wave8-1214.md:123`; `studies/git29-seat-wave18-pace-1214.md:258-262`, 2026-12-14). Exception worth naming: the 09:58Z batch's hub window trails its commits by 435 s (`tests/test_git39_batch14_pytest_variance_1214.py:16,133-137`, 2026-12-14), so the note lag is a bracket, not a constant.

### Table 8 — one filing batch straddles two passes

| Fill batch | Rows in wave-12 | Rows in wave-15 | Within-pass spread s | Cross-pass delta s |
|---|---|---|---|---:|
| fill14-cycle390 (10:07:35Z-10:07:50Z) | git31 11140, git36 11131, git40 11130 | git39 13817 | 10 | +2677-2687 |
| fill6-cycle397 (12:20:39Z-12:20:46Z) | git11 3172, git18 3159 | git14 5853 | 13 | +2681-2694 |

Inside one pass a batch spreads by <=13 s here (the family record for batch spread is 0.7 min, `studies/git11-claimed-to-land-cycle-time-wave8-1214.md:92`, 2026-12-14). Across the wave-12 -> wave-15 pass gap the same batch spreads by ~44.8 min, i.e. exactly one pass interval: the pass-to-pass cadence measured this run is 2672 s (13:13:33Z -> 13:58:05Z) = 44.53 min, and the hub-to-hub gap 13:16:37Z -> 14:00:26Z = 2629 s = 43.82 min. The cadence classes across the day are ~14.4-14.5 min (wave-7->8, 8->9) and ~44.5-44.9 min (wave-6->7, 9->12, 12->15).

### Deciding numbers (recomputed 2026-12-14)

- **Filing cohort separates the pooled cohort exactly: 3/3 fresh fast (<53 min) vs 6/6 carried slow (>97 min), across a 2681 s (44.68 min) empty interval, mid-zone 75.21 min.** Per pass the same split holds with n=1 and n=2 on the wave-15 side; the rule is not an artifact of pooling.
- **The two passes disagree on where the interval sits and how wide it is** (60.20 vs 132.63 min; fresh edge 37.35 vs 52.87 min), so any carried constant is already falsified: wave-9's "edge climbs ~14 min/wave" prediction fails twice and the carried floor wanders 95.6-140.6 min.
- **Batch spread is pass-scoped, not batch-scoped**: within a pass <=13 s, across two passes ~2690 s (~one pass interval). 2 of the 7 rows from the two straddling batches waited one extra pass.
- **Land order carries no age signal**: wave-15 lands slowest-first (git39 230.28 -> git40 37.35 -> git14 97.55, 0/3 monotone) and wave-12 lands carried-first with the fresh rows 4th and 6th of 7 (git36,31,40,18,35,11,3), agreeing with `studies/git35-verdict-wave12-ordering-1214.md:67-69` (2026-12-14) that no in-clone clock predicts position.
- **The wave-12 file's BLOCKED claim is refuted live**: seven seat-attributed squashes exist at 13:13:16Z-13:13:33Z (tier M, this run). Its absence proof (`studies/git11-claimed-to-land-cycle-time-wave12-1214.md:30-33`) grepped for 13:15:/13:16: commit minutes — the hub-window minutes — while the commits are at 13:13Z; the reading anchored the commit window to the hub window.

## Findings

F1. **The wave-15 cohort's cycles are 2241 / 5853 / 13817 s (n=3, median 5853 s = 1h37m33s), and the 6.17x spread is explained by filing cohort, not luck.** The single fresh row (git40, fill7-cycle403, filed 13:20:52Z) waited 37.35 min; the two carried rows — git14's (fill6-cycle397, filed 12:20:42Z) 97.55 min and git39's (fill14-cycle390, filed 10:07:48Z) 230.28 min — scale with their filing age. 1/1 vs 2/2 on this pass alone.

F2. **This study measures the wave-12 cohort for the first time (n=7: 3159, 3172, 11130, 11131, 11140, 11720, 14038 s; median 11131 s = 3h05m31s).** Its own cycle-time file is BLOCKED on a reading error (it looked for commit minutes in the hub window); the commits are real. The cohort splits 2/2 fresh vs 5/5 carried across a 132.63 min empty interval — the widest interval in the six-pass record — and holds the new family maximum (git3, 233.97 min).

F3. **The filing-cohort rule holds across six passes now.** Pooled over waves 12+15 (n=10): 3/3 fresh < 53 min, 6/6 carried > 97 min, empty interval 2681 s. Adding these two passes to the cited four (n=42) makes the split 6 passes, 52 rows, 0 known misclassification on the fresh/carried side. The rule's input needs no hub data beyond the filing stamp already in the row id.

F4. **The interval's position and width move every pass, so the cut must be re-read per pass.** Fresh edge 25.2 / 24.18 / 42.30 / 53.7 / 52.87 / 37.35 min and widths 85.8 / 71.42 / 83.67 / 86.9 / 132.63 / 60.20 min across waves 6-15. Wave-9's forward prediction (a fast row at 54-68 min at the next pass; the edge climbing ~14 min/wave) is refuted at waves 12 and 15, where fresh rows land at 52.87 and 37.35 min. The carried 60-minute constant has never misclassified a landing (every fresh row in the record landed at <=53.7 min), but its margin to the observed fresh maximum fell to 6.4 min at wave-9 and it now sits inside wave-15's own empty interval (37.35-97.55 min), where an age is evidence neither way. No constant survives the six passes.

F5. **A batch's rows can straddle passes, and the straddle costs about one pass interval.** fill14-cycle390's 10:07Z batch: three rows land in wave-12 at 11130-11140 s (10 s spread) and one (git39) in wave-15 at 13817 s (+2687 s); fill6-cycle397's 12:20Z batch: two in wave-12 at 3159/3172 s and one (git14) in wave-15 at 5853 s (+2681 s). Pass-to-pass cadence measures 2672 s (commit windows) / 2629 s (hub windows). So "which pass carried the row" moves a cycle by ~44.5 min while "which batch filed it" moves it by <=13 s — the pass, not the batch, is the operative clock for straddling rows, and the batch remains the operative clock for rows that land in the same pass.

F6. **The wave-15 pass is the narrowest train in the record.** 3 commits in 10 s (gaps 8, 2 s), hub window 4 s, commit->hub-start 127-137 s, and the smallest cohort (n=3) since wave-5's n=4. The commit-window sequence continues to narrow (47 -> 26 -> 18 -> 17 -> 10 s across waves 7-15), and wave-9's reading that the hub-window offset is the note lag, not a second pass (`studies/git22-claimed-to-land-cycle-time-wave9-1214.md:31`, 2026-12-14), holds again here: a 4 s hub window cannot hold three 10 s commits with per-row order.

F7. **git39's own landed row is the cohort's #2 family cycle (13817 s = 230.28 min).** It was the fill14-cycle390 refill filed 10:07:48Z, 57 s after the probe that emptied git39's seat at the 09:58Z landing (`tests/test_git48_refill_lag_wave4_1214.py:192,223`, 2026-12-14), and it waited 3h50m17s for the 13:58Z train. A refill row is not a fresh row by filing time alone: it was fresh relative to the 10:06Z engine feed, but carried relative to the pass that landed it. That is exactly why the cohort definition ("latest fill batch contributing rows to the cohort") matters: treating any refill as fresh would misprice the 2/3 of this cohort that is carried.

## Ranked recipe: the wave-15 cycle-time rule (scored; winner named)

Weights: row-level correctness 0.30, seat utilisation 0.25, measurability 0.20, cost/safety 0.15, falsifiability 0.10. Scores 1-5.

| Rank | Rule | Row-corr | Util | Meas | Cost | Fals | Weighted |
|---|---|---|---|---|---|---|---:|
| 1 (WINNER) | **Filing-cohort classification with a per-pass empty interval. At pass close, split the landed cohort into fresh (rows of the latest fill batch contributing to this cohort) and carried (older fills). Expect fresh < ~60 min and carried > ~95 min; never re-route, duplicate or re-plan a carried row inside that pass's own fresh->carried empty interval. Deciding numbers: pooled n=10 separation 3/3 fresh (37.35-52.87 min) vs 6/6 carried (97.55-233.97 min) across a 2681 s (44.68 min) empty interval, mid-zone 75.21 min; wave-12 2/2 vs 5/5 (132.63 min interval); wave-15 1/1 vs 2/2 (60.20 min interval); the same split cited for waves 6-9 (n=42), 0 known misclassifications over 6 passes.** | 5 | 4 | 5 | 4 | 5 | **4.60** |
| 2 | **Re-read the cut each pass; carry no constant.** The interval's position and width move every pass (fresh edge 25.2/24.18/42.30/53.7/52.87/37.35 min; widths 60.2-132.6 min), and wave-9's "climbs ~14 min/wave" prediction is refuted at waves 12 and 15. Adopted as rule 1's standing step: derive the cut from the pass's own landed rows, then apply it. Deciding numbers: two refuted predictions; carried floor wandering 95.6-185.5 min; the 60-min constant's margin to the observed fresh maximum is 6.4 min at its narrowest (wave-9) and it sits inside wave-15's interval. | 5 | 4 | 4 | 5 | 5 | **4.55** |
| 3 | **Judge straddling rows by pass membership, not by filing batch.** One batch can split across two passes with a ~44.5 min extra wait (fill14: 11130-11140 s in wave-12 vs 13817 s in wave-15; fill6: 3159/3172 vs 5853), while within one pass the same batch spreads <=13 s. So a row's cycle is set by the pass that carried it; when a batch splits, expect the later-pass rows at first-pass values plus one pass interval (2672 s commit-window cadence, 2629 s hub-window). Deciding numbers: 2 of 7 rows from the two straddling batches waited the extra pass; +2677/+2687/+2681/+2694 s deltas vs 2672 s cadence; within-pass spreads 10 s and 13 s. | 5 | 4 | 4 | 4 | 4 | **4.30** |
| 4 | **Instrumentation: keep per-row claim and LANDED-note clocks in the hub export.** Every value in this family is filed->commit because `burst/supervisor.py:102-106` drops the event `at` and no first-claim reducer exists; the note lag is a 111-226 s bracket that one 435 s exception (batch14) already shows is not constant. Adopted as rule 1's upgrade: the bound is tight for fresh rows (one agent loop, NAP_S 60 s) and loose for carried rows, so claim clocks are the only thing that can tighten the carried side. | 3 | 3 | 5 | 4 | 4 | **3.65** |
| 5 (REJECTED) | **Carry a fixed slow cut (60 min, or wave-6's 170 min).** Against: the fresh edge falls to 37.35 min at wave-15 and 52.87 at wave-12 while the carried floor wanders 95.6-185.5 min; the 60-min cut has never misclassified a landing but its margin to the observed fresh maximum is 6.4 min at its narrowest and it sits inside wave-15's interval (37.35-97.55 min), where an age is evidence neither way; wave-6's 170-min cut sits above wave-15's carried edge (97.55 min) and would defer a demonstrably-carried row by up to 72.45 min. | 2 | 3 | 3 | 3 | 2 | **2.60** |
| 6 (REJECTED) | **Predict slow from land order or seat identity.** Against: wave-15 lands slowest-first (0/3 monotone) and wave-12 lands its carried rows first with fresh rows 4th and 6th; `studies/git35-verdict-wave12-ordering-1214.md:67-69` finds no in-clone clock predicts position on wave-12 either. | 1 | 3 | 3 | 3 | 2 | **2.30** |

Winner: rule 1, with rule 2 as its per-pass re-read step, rule 3 for straddling batches, and rule 4 as the instrumentation upgrade. It is the only rule consistent with all six dated readings: waves 6-9's cited splits (fresh 20.9-53.7 vs carried 95.6-214.5 min, n=42), wave-12's 2/2 vs 5/5 (n=7) and wave-15's 1/1 vs 2/2 (n=3) measured here.

DECIDED: rule 1. At the next pass, split the landed cohort by filing cohort, read the interval off that pass's own rows, and hold a carried row through the interval before any re-route; when a batch straddles passes, price the later-pass rows at first-pass value plus one pass interval (~44.5 min); record the per-pass interval in this file's lineage so the six-pass table stays re-checkable.

Measurable check (falsifier for the next pass): recompute the same two cohorts' fields for the pass after 13:58Z (post-probe here, unscanned). Rule 1 predicts: (a) fresh rows land below the pass's fresh edge observed so far (< 53 min), carried rows land above the pass's carried floor (> 95 min), with no row inside the interval; (b) any batch that straddles the next two passes splits by ~2672 s (one pass interval); (c) the interval's position and width keep moving, so any fixed cut fails. Two falsifiers: a carried row landing inside its pass's empty interval is a mechanism (an explicit sweep/escape), not a rule loss — record it as a new mechanism row; a fresh row older than 60 min at commit refutes the fresh bound directly.

## Limits / unscanned scope

- **Claim instants NIC.** `burst/supervisor.py:102-106` keeps `by`+`note` and drops the event `at`; no first-claim reducer exists and no board export is committed. Every value here is filed->commit, the upper bound on claim->landed: tight for fresh rows (one agent loop, `NAP_S = 60` s idle up to one full row busy) and loose for carried rows (hours of claim-side time are invisible).
- **Landing times are commits, not LANDED notes.** Wave-15's hub window (4 s) is narrower than its commit window (10 s), and wave-9's (12 s vs 18 s) likewise, so per-row note anchoring is impossible from the brief alone; every note-anchored number here is a bracket. The commit->hub-start lags (wave-15 127-137 s, wave-12 137-154 s) sit inside the family union 115-226 s, with batch14's 435 s as the known exception.
- **Reconstruction, not a hub join.** Rows claimed in a pass that never landed, seats landing without a carrier commit here, and non-git seats are invisible. The 13:58Z and 13:13Z cohorts are complete for git seats because every hub-window row has a commit in the window (seat-first = full cohort).
- **Wave-12 row ids in the ordering file are unreliable.** `studies/git35-verdict-wave12-ordering-1214.md:43-49` lists t_261214100748254e1e as a wave-12 landing (it is git39's fill14 row, committed 13:58:05Z in wave-15) and assigns git40's wave-12 row id to git36, and its own row id postdates the pass it describes. Ground truth here is the commit subjects (tier M) plus row-id decode (tier D), verified this run; the ordering file is cited only for its hub window and its no-clock-predicts-position finding.
- **The wave-11 cycle-time file's BLOCKED claim is refuted, not repaired here.** This study does not edit it (one new file only, per the brief); its method lines remain its owners' debt. The correction is the measurement above, not a rewrite.
- **Small n, one date.** n=3 and n=7, both on 2026-12-14; quartiles are exclusive-method on tiny samples; the pooled n=10 is two passes, not six independent replications (waves 6-9 are cited from their own files, not re-measured here).
- **Post-probe passes unscanned.** Landings after the 14:00:22Z probe (including the 14:28Z and 14:43Z commits visible in this clone) are outside this row's censor clock; the wave-15 cohort is a probe-instant reading.
- **Wave numbering is the brief's.** Waves 12 and 15 are the hub windows the brief and the cited files name; the 12:58Z pass (3 commits) carries a wave number owned by other facets' rows and is not adjudicated here.
- **Probe mix is context only.** claimed20/todo30/blocked13 and scoped landed >=1749 are tier B and never enter a cycle-time denominator.
- **Out of scope.** Engine/bot code, keys, account ids, network untouched. Fleet repo only; one new study file. No cap, limit or rule beyond the ranked recipe this row was asked for.

## Sources (dated; reference date 2026-12-14)

Age classes per `tools/study_freshness_check.py` (read 2026-12-14): tool sources within 60 days of 2026-12-14; method sources within 2 years; proven math any age.

| # | Source | Date | Use |
|---|---|---|---|
| S1 | This row's brief (t_261214141059608313): wave-15 landed row ids git14 t_261214122042e5a165, git39 t_261214100748254e1e, git40 t_26121413205236d85e; hub LANDED 2026-12-14T14:00:22Z-14:00:26Z; proofs PASS; probe claimed20/todo30/blocked13; scoped landed >=1749 | 2026-12-14 | Tier-B cohort, probe, landing window |
| S2 | `git log` in this worktree at HEAD `bc4c772`: commits f9f7f59 (13:58:05Z), 8c6a891 (13:58:13Z), 877bc5c (13:58:15Z) and the seven wave-12 squashes 0641f4b/29e1bcd/8e7694f/f46cf2c/b487cda/ee1bc44/30de340 (13:13:16Z-13:13:33Z), committer instants converted from -05:00 | 2026-12-14 | Tier-M landing instants, shas, seat+row attribution |
| S3 | `studies/git14-help-escape-resolution-rate-wave15-1214.md:87-89,192-201`: L3 tier-B rows, tier-M shas, filed->hub legs 5980/13954/2370 s, zero-open Z = {git14, git39, git40} | 2026-12-14 | Cohort cross-check; note-lag arithmetic |
| S4 | `studies/git35-verdict-wave12-ordering-1214.md:21,43-49,67-69`: wave-12 hub window 13:15:50Z-13:16:37Z (47 s one train), no in-clone clock predicts position | 2026-12-14 | Wave-12 hub window; order finding |
| S5 | `studies/git11-claimed-to-land-cycle-time-wave12-1214.md:19,30-33`: BLOCKED "no git commits exist for wave-12" at 13:54Z, absence proof grepping 13:15:/13:16: commit minutes | 2026-12-14 | The gap this study closes; the refuted reading |
| S6 | `studies/git11-claimed-to-land-cycle-time-wave8-1214.md:35-41,65,92,123,152,165`: tier definitions (filed D, landed-commit C, hub window B, claim NIC), quartile method, 10/10 batch spreads <=0.7 min, lag union 115-212 s, ownership ledger | 2026-12-14 | Method contract; family lag and batch-spread records |
| S7 | `studies/git12-claimed-to-land-cycle-time-wave7-1214.md:21,46-50,56-72,105-111`: wave-7 n=15, fresh 23.27-24.18 vs carried 95.60-214.53, 71.42 min interval, 47 s pass, cadence 44.9/14.4 min | 2026-12-14 | Prior-pass comparison; prior family max 214.53 min |
| S8 | `studies/git22-claimed-to-land-cycle-time-wave9-1214.md:31,56-62,83-88,110,157`: wave-9 n=6, fresh 53.5-53.7, narrowest hub window (12 s), "edge climbs ~14 min/wave" prediction | 2026-12-14 | Prior-pass comparison; the prediction refuted here |
| S9 | `studies/git5-claimed-to-land-cycle-time-wave6-1214.md:13,23,46-49,73-79`: wave-6 n=13, fresh 20.9-25.2 vs carried 111.0-169.1, 85.8 min interval, three-cluster pass | 2026-12-14 | Prior-pass comparison; upper-bound wording |
| S10 | `tests/test_git39_batch14_pytest_variance_1214.py:16,77,80,133-137`: git39's own landed row t_261214100748254e1e (fill14-cycle390, filed 10:07:48Z); batch14 14 squashes 09:57:56Z-09:58:26Z, hub 10:05:11Z-10:05:41Z, commit->hub 435 s | 2026-12-14 | Own-row provenance; note-lag exception |
| S11 | `tests/test_git48_refill_lag_wave4_1214.py:192,223-240`: fill14-cycle390 is the post-landing refill, probe->filed 57 s, window-end->filed 127 s | 2026-12-14 | Refill-row provenance for git39's cycle |
| S12 | `burst/supervisor.py:102-106` (`notes_of` keeps `by`+`note`, drops the event `at`); `studies/git13-claim-latency-scoreband-1214.md:38,86,95` (first-claim reducer debt) | 2026-12-14 (read) | Why claim instants are NIC |
| S13 | `studies/git29-seat-wave18-pace-1214.md:137,258-262,273`: B09 pass record 13:58:05Z-13:58:15Z (3 rows, 10 s) and 111-184 s commit->hub brackets | 2026-12-14 | Pass-shape corroboration; lag bracket |
| S14 | `tools/study_freshness_check.py:30,73-78`: age classes (tool 60 d, method 2 y) | 2026-12-10 | Dating rules |

Proven math (flagged, not counted): row-id filed decode as YYMMDDHHMMSS UTC; interval arithmetic (13817, 5853, 2241, 3159, 3172, 11130, 11131, 11140, 11720, 14038, 7303.7, 9355.7, 8740.1, 2681, 3612, 7958, 2672, 2629, 2677-2694 s); exclusive-method quartiles on stated n; median of a stated n; ratios (6.17x); censoring as lower bound (filed <= claimed <= landed).

In-threshold tally: 14 dated sources, 2026-12-10 to 2026-12-14 (all within 60 days for tool rows; method rows within 2 years).

## CHECK

```sh
test -f studies/git39-claimed-to-land-cycle-time-wave15-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git39-claimed-to-land-cycle-time-wave15-1214.md) -ge 5 && python3 -m pytest -q
```

Freshness: `python3 tools/study_freshness_check.py studies/git39-claimed-to-land-cycle-time-wave15-1214.md --today 2026-12-14` (expect exit 0, no STALE line).

Scope: `git status --porcelain` shows only this study file added by this row; the pre-existing harness `opencode.json` edit is not staged and not committed.

## FILES

studies/git39-claimed-to-land-cycle-time-wave15-1214.md (new, this file only)