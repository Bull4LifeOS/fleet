# SL-GOAL study: git6 claimed-to-land cycle time wave-41 — 3 rows in the 22:13:38-48Z UTC pass, median filed->commit 152.1 min, claim leg NIC

Slug: `git6-claimed-to-land-cycle-time-wave41-1214` · Seat: git6 · Row: t_261214222143426246 (SL-GOAL fill3 cycle455)

Study date: 2026-12-14.

FILES: studies/git6-claimed-to-land-cycle-time-wave41-1214.md (new, only changed file)

## STUDY note (FIRST-GO, written before the first edit on this row)

The kit names `tools/test_study_door.py` as this note's check; it does not exist in this checkout (measured this run: `ls tools/` shows only `study_freshness_check.py`), so per in-tree precedent (`studies/git6-claimed-to-land-cycle-time-wave26-1214.md:9`, 2026-12-14) the note ships inside the deliverable and no door pass is claimed.

- **ASKS**: one dated-source study answering the fill3 cycle455 git6 allocation: the claimed->land cycle-time distribution of the wave-41 cohort — the 3 rows the brief records as landing git 2026-12-14T22:16:00-05Z (hub band "22:16:00-05Z") on seats git6, git32, git34, proofs PASS, the 3 new landings since 2026-12-14T22:11:54Z (scoped landed >= 1846) — and which clock sizes a wave row's cycle without being re-read every wave. Deliverable is one new file `studies/git6-claimed-to-land-cycle-time-wave41-1214.md`; no code, no other study touched. This seat owns claimed->land cycle time per wave: wave-25 (n=1, 275.68 min, this tree) and wave-26 (data absent, this tree) are mine; git11 owns wave-8/wave-16, git5 owns wave-6, git22 owns wave-9. Wave-41 (n=3) is added here; the other two wave-41 facets on the same 3-seat block (git32's FIX->LANDED recovery, git34's HELP escape resolution rate) are their siblings' files on origin/main — cited as scope context, never duplicated, never pooled for numbers.
- **BEST**: reuse-after-audit. The three-clock split (filed / filed-bound / note) and the claim-at-NIC debt are owned by `studies/git4-claim-to-landed-wave-1214.md:25-28` (2026-12-14) and `studies/git13-claim-latency-scoreband-1214.md:38,86,95` (2026-12-14); the per-pass "read the cut off the pass's own max, never carry a constant" recipe and the carried-constant rejections (170/201/75/60 min) are owned by `studies/git11-claimed-to-land-cycle-time-wave16-1214.md` (2026-12-14), `studies/git5-claimed-to-land-cycle-time-wave6-1214.md:40,127` (2026-12-14) and `studies/git11-claimed-to-land-cycle-time-wave8-1214.md:141-154` (2026-12-14); the filing->claim lag bound is `NAP_S = 60` s idle at `burst/supervisor.py:33` (verified this run). Gap owned here: wave-41's 3 commits exist in this branch (unlike wave-26, which was absent) and are measured here, and every carried constant is tested against the 3 measured rows.
- **DATA**: measured 2026-12-14 in this checkout. The 3 wave-41 landings exist in this branch as commits `2f05501` (git6), `946ee44` (git32), `83d5ce8` (git34), committer stamps 17:13:38-48-05:00 = 22:13:38-48Z UTC (offsets -05:00 converted with `TZ=UTC`; an unconverted reading is 5 h wrong, git4's trap at `studies/git4-claim-to-landed-wave-1214.md:39-40`), single-parent each, one per row id; each row id names exactly 2 commits in `git log --all` (its earlier study carrier + this landing, re-measured this run). Row-id decodes (tier D, first 12 digits as YYMMDDHHMMSS UTC): git6 `t_261214181136b61a3e` filed 18:11:36Z; git32 `t_26121419413441d81d` filed 19:41:34Z; git34 `t_26121420231543a08b` filed 20:23:15Z. Ages filed->commit: 14532 s (242.2 min), 9124 s (152.1 min), 6629 s (110.5 min). Hub band 2026-12-14T22:16:00Z ("22:16:00-05Z", tier B, this row's brief) — the commits precede it by 132-142 s; per-row commit->note lags are unscanned. Claim instants are NIC in this clone (`burst/supervisor.py:102-106` `notes_of` keeps `by`/`note` and drops event `at`, verified this run), so filed->commit is the measured upper bound on claim->commit and is labelled as such; the filing->claim lag is bounded by one agent loop (`NAP_S = 60` s, verified this run) and is small next to 110-242 min cycles, so the banding holds and only the point values are bounds.
- **PLAN**: (1) stand-down, confirm the slug is free (measured: 0 hits); (2) reconstruct wave-41 from UTC-normalized `git log` and match seats + row ids to the brief's 3 landings; (3) decode filing stamps and compute filed->commit per row with median/min/max/mean/spread; (4) band by filing cohort and board age at the pass; (5) test every carried constant (60/75/170/201 min) against the 3 measured rows; (6) derive the ranked recipe with deciding numbers; (7) state limits honestly, including where a sibling's cited values do not recompute; (8) checker runs the brief CHECK, the freshness check and the full suite; (9) commit only this file by explicit path.
- **DONE-10/10**: file exists with question, method (row sets + time fields + bands), results tables (n + medians/rates), ranked recipe with named winner and deciding numbers, limits/unscanned scope; >= 5 dated citations (all 2026-12-10 to 2026-12-14, in threshold); brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5; `python3 tools/study_freshness_check.py --today 2026-12-14` exit 0, no STALE line; `git status --porcelain` shows only this file added (the pre-existing harness `opencode.json` edit restored, never committed); full suite green with its last line on the RESULT line.

## Stand-down (Done-when 0)

Measured this run: `studies/git6-claimed-to-land-cycle-time-wave41-1214.md` is absent and `git log --all --oneline -- studies/git6-claimed-to-land-cycle-time-wave41-1214.md` returns 0 hits, so no same-file landing stands this row down. The row proceeds.

## Question

The brief records wave-41 as 3 rows landed git in the 2026-12-14T22:16:00-05Z hub band (seats git6, git32, git34, proofs PASS — the 3 new landings since 2026-12-14T22:11:54Z, scoped landed >= 1846). **What did those 3 rows' claim-to-LANDED cycles actually measure — what is the distribution, not one mean — and which clock sizes a wave row's cycle without being re-read every wave?**

Claim-to-LANDED is not conflatable with filed-to-LANDED: filed <= claimed <= landed, so filed->commit is the measured upper bound on claim->commit, labelled as such. With n=3 the median is an actual row (git32's) and no quantile band or no-land zone is claimed from this cohort alone.

## Prior work read (named, read 2026-12-14 before writing)

1. `studies/git6-claimed-to-land-cycle-time-wave25-1214.md` (git6, 2026-12-14) — this seat's direct predecessor: n=1, board age 275.68 min, the carried-constant test that falsifies 170/201/75/60 at once; the structural template this file extends.
2. `studies/git6-claimed-to-land-cycle-time-wave26-1214.md` (git6, 2026-12-14) — this seat's wave-26 file: data absent at 2026-12-14T22:04:51Z; wave-41 is the first measurement for this facet with data present.
3. `studies/git11-claimed-to-land-cycle-time-wave16-1214.md` (git11, 2026-12-14) — wave-16 n=6, median 148.85, range 22.68-255.03, no-land zone 192.97 min, pooled 75-min cut with 0 misclassified rows over n=27, carried constants 170/201 refuted on wave-16's own numbers; the direct comparison cohort and the recipe this file re-tests on wave-41.
4. `studies/git11-claimed-to-land-cycle-time-wave8-1214.md` (git11, 2026-12-14) — wave-8 n=8, median 126.0, range 20.6-200.4.
5. `studies/git5-claimed-to-land-cycle-time-wave6-1214.md` (git5, 2026-12-14) — wave-6 n=13, median 111.1, range 20.9-169.1, the 170-min re-route floor and the 60-min cut.
6. `studies/git13-claim-latency-scoreband-1214.md` (git13, 2026-12-14) — claim instant NIC; `notes_of` drops event `at`; first-claim reducer debt (cited, not re-claimed).
7. `studies/git22-zero-open-seat-detector-1210.md:25` (2026-12-10) — "open" = todo+claimed+running; used to read the brief's zero-open list (git6/32/34) at the wave-41 probe.
8. `burst/supervisor.py:33,102-106` (this repo, verified this run: `NAP_S = 60` at line 33; `notes_of` keeps `by`/`note`, drops event `at` at 102-106) — claim-lag bound and the NIC boundary for hub seconds.
9. `studies/git32-fix-landed-recovery-wave41-1214.md` (git32's wave-41 study, origin/main, ahead of this branch): FIX->LANDED recovery on the same 3-seat block — 0/3 own-row FIX markers, round-1 clean — cited as scope allocation only; its numbers are not pooled here.
10. `studies/git34-help-escape-resolution-rate-wave41-1214.md` (git34's wave-41 study, origin/main): HELP escape resolution rate on the same block — cited as scope allocation only; not duplicated.

## Evidence availability (measured 2026-12-14)

| # | Claim | Evidence |
|---|---|---|
| E1 | Wave-41 allocation: 3 rows landed git in the 2026-12-14T22:16:00Z band ("22:16:00-05Z") on seats git6, git32, git34, proofs PASS; scoped landed >= 1846 with 3 new since 2026-12-14T22:11:54Z; at-probe claimed45/todo2/blocked15; blocked15 rows on seats git1,2,9,10,13,14,16,19,21,24,27,34,40,42 (cite, do not edit); zero-open git6,32,34 — exactly the 3 landed seats | this row's brief (tier B), quoted verbatim, never re-derived |
| E2 | The 3 wave-41 landing commits: `2f05501` 22:13:48Z UTC (git6, row `t_261214181136b61a3e`), `946ee44` 22:13:38Z UTC (git32, row `t_26121419413441d81d`), `83d5ce8` 22:13:44Z UTC (git34, row `t_26121420231543a08b`), local stamps 17:13:38-48-05:00 converted to UTC, single-parent each, all on this branch, each row id naming exactly 2 commits in `git log --all` | `git log --all --date=iso-strict` + `git log --all --grep=<row id>`, measured this run in-clone, tier C (E3/E4) |
| E3 | Row-id filing decodes (tier D): git6 18:11:36Z; git32 19:41:34Z; git34 20:23:15Z; this row `t_261214222143426246` filed 22:21:43Z; sibling replacement rows decode to git32 22:21:45Z (`t_261214222145b02f86`) and git34 22:21:46Z (`t_26121422214607d5c5`) — all filed after the wave | row-id decode, measured this run; the 3 replacement rows' board ages are not yet measurable and are not reported |
| E4 | Claim instants NIC: `burst/supervisor.py:102-106` `notes_of` drops event `at` (verified this run); no first-claim reducer exists in-clone | tier M/NIC; every cycle here is filed->commit, an upper bound on claim->commit |
| E5 | Comparison cohorts quoted per-row from their own studies in this tree, not re-measured: wave-6 n=13 median 111.1 (range 20.9-169.1), wave-8 n=8 median 126.0 (range 20.6-200.4), wave-16 n=6 median 148.85 (range 22.68-255.03), wave-25 n=1 (275.68, this seat's wave-25 file) | `studies/git5-...wave6-1214.md`, `studies/git11-...wave8-1214.md`, `studies/git11-...wave16-1214.md`, `studies/git6-...wave25-1214.md`, all 2026-12-14 |
| E6 | The wave-41 label exists in exactly 2 commits, both on origin/main ahead of this branch (`864317b`, `96ea727`, the git32/git34 sibling rows); no commit on this branch carries the label, and the 3 landing commits carry their sibling waves' study titles (wave-26/wave-32/wave-35) | `git log --all --grep="wave-41"` = 2 hits, both origin/main; commit subjects read this run — the cohort is fixed by row id + seat + time window matched to the brief's allocation, never by commit subject |
| E7 | "Doubles" is the brief's word (the blocked15 seat list at this probe); it is undefined in-clone and is not counted; git34 is a blocked seat holding a HELP original, so its fill is study-only (its sibling study) and no blocked row is edited here | brief (tier B) + sibling scope, cited not edited |

## Method

Row sets (all times UTC, recomputed this run with `TZ=UTC`):

- **Wave-41 cohort (primary, n=3 rows / 3 seats, 2026-12-14):** the 3 landing commits in the git committer window 22:13:38Z-22:13:48Z UTC, one per seat, exactly the brief's 3 seats (E1/E2): git32 `946ee44` 22:13:38Z, git34 `83d5ce8` 22:13:44Z, git6 `2f05501` 22:13:48Z. Each commit single-parent (re-measured this run). Landing order on main is git32, git34, git6 — which matches neither filing order nor age order (below), so the pass is age-blind and filing-blind.
- **Comparison cohorts (cited, quoted per-row, not re-measured):** wave-6 (n=13), wave-8 (n=8), wave-16 (n=6), wave-25 (n=1, this seat). Their per-row values are copied from their own studies; every summary below that touches them is recomputed from those published values.
- **Replacement rows (outside the cohort):** the 3 fill rows filed after the wave — this row at 22:21:43Z (D), git32's at 22:21:45Z (D), git34's at 22:21:46Z (D). They are what the cycle produced, not cycle-time observations.

Time fields and their tiers:

- **Filed (tier D):** row-id decode, first 12 digits as YYMMDDHHMMSS UTC. Exact to the second; the only clock available at filing time.
- **Landed-commit (tier C):** git committer time `%cI` converted to UTC. Committer offsets in this clone are -05:00, so an unconverted reading is 5 h wrong (git4's trap, verified this run).
- **Hub landing band (tier B):** the brief's 2026-12-14T22:16:00Z ("22:16:00-05Z"), second-precision band quoted as such; commits precede it by 132-142 s.
- **Claim instant:** NIC in this clone (E4); `burst/supervisor.py:102-106` drops event `at` and no first-claim reducer exists, the debt owned by `studies/git13-claim-latency-scoreband-1214.md:38,86,95` (2026-12-14).
- **Derived statistics:** labelled derived. Arithmetic is `stdlib` `datetime` interval subtraction; the median of n=3 is the middle value.

Bands:

- **Board age** = landing commit - filed stamp, in minutes; the measured upper bound on claim-to-landed, and the same quantity a leader reads live at any instant as `now - filed`.
- **Filing cohort:** one row per filing cohort minute — git6 18:11Z, git32 19:41Z, git34 20:23Z (3 cohorts ~42-89 min apart).
- **Age band at the pass (n=3, points, no quantile band claimed):** git34 110.5 min (youngest filing), git32 152.1 min, git6 242.2 min (oldest filing) — age falls as filing gets later, so board age is the wait-to-sweep clock, not a claim-speed clock.
- **Inter-age gaps:** 41.6 min (110.5 -> 152.1) and 90.1 min (152.1 -> 242.2); no no-land zone is claimed at n=3.
- **Fast/slow bands:** pooled from the cited cohorts (waves 6/8/9+25 per this seat's wave-25 table: fast <= 60 min, n=20, range 20.5-53.7; slow > 60 min). Wave-41 has 0/3 rows in the fast band (all 3 exceed 110 min), so no prior-wave fast/slow cut classifies this cohort.
- **Cross-cohort bands:** board-age bands (same age band in every cohort) against filing-hour bands (same clock hour in every cohort) — the test that decides which clock sizes a wave row's cycle, now applied to wave-41 against 4 cited cohorts.

Censoring: all 3 cohort rows landed inside the studied window, so no landing censoring applies; claim legs are censored at filing (upper bounds only, E4) and commit->note per-row lags are unscanned (E2/E4). No row moves across any candidate cut under the 132-142 s commit->hub shift.

## Results

### Per-row table (wave-41 cohort, n=3; board age = commit - filed, tier C/D)

| Seat | Row id | Filed (D, UTC) | Landed commit (C, UTC) | Board age (min) | Filing cohort | Landed |
|---|---|---|---|---:|---|---|
| git34 | `t_26121420231543a08b` | 20:23:15 | `83d5ce8` 22:13:44 | 110.5 | 20:23Z | 2nd |
| git32 | `t_26121419413441d81d` | 19:41:34 | `946ee44` 22:13:38 | 152.1 | 19:41Z | 1st |
| git6 | `t_261214181136b61a3e` | 18:11:36 | `2f05501` 22:13:48 | 242.2 | 18:11Z | 3rd |

Commit window 10.0 s (22:13:38Z-22:13:48Z); filing span 7899 s (131.7 min, 18:11:36Z-20:23:15Z).

### Distribution (wave-41, n=3; comparison cohorts quoted)

| Cohort | n | Min (min) | Median (min) | Max (min) | Mean (min) | Spread (min) |
|---|---:|---:|---:|---:|---:|---:|
| Wave-41 board age (upper bound on claim->landed) | 3 | 110.5 | 152.1 | 242.2 | 168.3 | 131.7 |
| Wave-16 (`git11`, 2026-12-14) | 6 | 22.68 | 148.85 | 255.03 | 145.53 | 232.35 |
| Wave-8 (`git11`, 2026-12-14) | 8 | 20.6 | 126.0 | 200.4 | 111.3 | 179.8 |
| Wave-6 (`git5`, 2026-12-14) | 13 | 20.9 | 111.1 | 169.1 | 89.5 | 148.2 |
| Wave-25 (this seat, 2026-12-14) | 1 | 275.68 | 275.68 | 275.68 | 275.68 | 0.0 |

Wave-41's median (152.1 min) is git32's row — an actual row, unlike wave-16's 148.85 which describes zero rows. Wave-41's slowest row (242.2 min) is slower than anything in waves 6/8 but 12.8 min faster than wave-16's slowest; its fastest row (110.5 min) is slower than every prior fast-band row (pooled fast <= 60 min, n=20, max 53.7). Wave-41 passed no fast row and no extreme tail: an all-aged cohort whose 3 points span 131.7 min.

### Carried-constant test: 4 numbers, all misfire on wave-41

| Carried constant | Source (dated) | Value (min) | Misfires on wave-41 |
|---|---|---:|---|
| 60-min slow cut | `git5` wave-6, 2026-12-14 | 60 | 3/3: flags all 3 rows slow; wrongly re-routes git32 (152.1) 92.1 min and git34 (110.5) 50.5 min before their landings |
| Pooled 75-min mid-zone | `git11` wave-8, 2026-12-14 | 75 | 3/3: re-routes git34 35.5 min early, git32 77.1 min early, git6 167.2 min early — all 3 landed later |
| 170-min re-route floor | `git5` wave-6 rule, 2026-12-14 | 170 | 1/3: only git6 (242.2), fired 72.2 min before its landing |
| 201-min threshold | `git11` wave-8, 2026-12-14 | 201 | 1/3: only git6, fired 41.2 min before its landing |
| First constant with 0 misfires | — | > 242.2 | re-routes nothing; useless as a rule |

Every carried constant misfires on 1-3 of 3 rows; the first zero-misfire constant exceeds this pass's observed max and re-routes nothing. This is wave-41's own falsification of carried constants, complementing wave-25's (one row falsified all 4 at once).

### Commit-to-hub band (bracket, tier B/C)

| Pair | Span | Reading |
|---|---|---|
| Commit window | 22:13:38Z-22:13:48Z | 10.0 s |
| Hub landing band (brief) | ~22:16:00Z ("22:16:00-05Z") | tier B band, no per-row stamps |
| Commit -> hub band | 132-142 s (2m12s-2m22s) | a uniform per-row shift; note-anchored ages become git34 112.7-112.9 min, git32 154.3-154.4 min, git6 244.4-244.6 min — no row crosses any candidate cut |

## Findings

F1. **Wave-41 is one 10-second pass, 3 seats, all proofs PASS, and its distribution is 3 points, not one mean.** Filed->commit ages 110.5-242.2 min, median 152.1 min (git32's row, an actual row at n=3), mean 168.3 min, spread 131.7 min. Like every prior pass, the pass swallows whatever is READY: age does not choose the pass (wave-16's F1, re-tested here).

F2. **Board age tracks wait-since-filing, not claim speed.** Ages strictly decrease with later filing (git6 18:11Z -> 242.2 min; git32 19:41Z -> 152.1 min; git34 20:23Z -> 110.5 min), while landing order (git32, git34, git6) matches neither filing order nor age order. The pass is age-blind and filing-blind.

F3. **No carried constant classifies wave-41.** The 60-min cut, the 75-min mid-zone, the 170-min floor and the 201-min threshold misfire on 3/3/1/1 rows respectively, and the first zero-misfire constant (> 242.2 min) re-routes nothing. Read the cut off this pass's own observed max (242.2 min) or not at all.

F4. **Wave-41 passed no fast row: 0/3 rows in any prior wave's fast band (<= 60 min, pooled n=20, max 53.7).** All 3 wave-41 rows exceed 110 min, so a fast/slow cut drawn from waves 6-16 misclassifies every wave-41 row — the same lesson wave-16 drew (its fast band 20.6-52.37 min, n=11), now on a cohort with zero fast rows.

F5. **The claim leg stays NIC and only the banding survives it.** Claim->commit <= filed->commit per row (<= 242.2 min git6, <= 152.1 min git32, <= 110.5 min git34; median <= 152.1 min). Filing->claim lag is bounded by one loop (NAP_S = 60 s) and is small next to the cycle, so banding is unaffected but slow point values are loose bounds (a git6 row claimed 60 min pre-pass could have a true ~60-min cycle inside a 242.2-min bound).

## Ranked recipe: sizing a wave row's cycle and calling it slow (first = do first)

Criteria, stated before ranking, each scored 1-5 (5 best): **G** = moves the goal (passing + gain on unseen weeks, C6); **M** = measurable next wave; **D** = decidable from records today; **C** = cost (5 = smallest); **N** = not an unchanged repeat (S02). Ties break on G.

| Rank | Rule | G | M | D | C | N | Total /25 |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 (WINNER) | **Size each row's claim->landed bound from its own board age (landing commit minus the row's filed stamp); re-route nothing inside the pass on a carried number; read the cut off this pass's own observed max or not at all; label claim instants NIC and quote the bound, never a point.** Deciding numbers: wave-41 n=3, ages 110.5/152.1/242.2 min (median 152.1, spread 131.7), commit window 10.0 s, filing span 131.7 min; carried 60/75/170/201 cuts misfire on 3/3/1/1 rows (the 75-min cut re-routes git34 35.5 min and git32 77.1 min before landing; 170/201 re-route git6 72.2/41.2 min early); 0/3 wave-41 rows sit in the pooled fast band (<= 60 min, n=20) so no prior-wave cut classifies this cohort; the first zero-misfire constant is > 242.2 min and re-routes nothing. | 5 | 5 | 5 | 4 | 5 | 24 |
| 2 | **Never carry a constant from another wave: re-read the cut per pass from that pass's own observed max, and treat the previous wave's zone/threshold as context only.** Deciding numbers: wave-41 max 242.2 vs carried 170/201/75/60 — every carried number misfires (F3); wave-25's single row at 275.68 min already falsified all 4 at once (2026-12-14). | 5 | 5 | 5 | 4 | 5 | 24 |
| 3 | **Split the legs when reporting: quote filed->commit (measured D/C, upper bound on claim->commit: <= 242.2 / 152.1 / 110.5 min) and commit->hub-note separately as its own bracket (132-142 s vs the ~22:16:00Z band), with filing->claim bounded by one loop (NAP_S = 60 s). Never quote one point.** Deciding numbers: bound tightness git34 <= 110.5 min vs git6 <= 242.2 min; the 132-142 s commit->hub shift moves no row across any candidate cut. | 5 | 5 | 5 | 4 | 5 | 24 |
| 4 | **Instrument the claim clock: a first-claim reducer plus `notes_of` keeping event `at` — the debt `studies/git13-claim-latency-scoreband-1214.md:38,86,95` (2026-12-14) carries — routed as a builder row; this study only measures the bound.** Direct clocks would replace the <= 242.2-min slow bound with a point and the unscanned per-row note lag with a stamp. | 5 | 4 | 5 | 3 | 5 | 22 |
| 5 (REJECTED) | **Classify by filing clock hour, filing batch, or seat identity.** Deciding numbers against: filing order git6/git32/git34 vs landing order git32/git34/git6 — neither predicts the pass; 3 filing cohorts (18:11Z/19:41Z/20:23Z, ~42-89 min apart) land in one 10.0 s window at 3 different ages (242.2/152.1/110.5 min), so the filing hour explains nothing beyond wait-since-filing. | 1 | 5 | 5 | 5 | 1 | 17 |
| 6 (REJECTED) | **Carry wave-6's 170-min floor, wave-8's 201-min threshold, the pooled 75-min mid-zone, or the 60-min cut.** Deciding numbers against: see F3's table — 3/3/1/1 misfires, first zero-misfire constant > 242.2 min re-routes nothing. Rejected on wave-41's own numbers, not on taste. | 1 | 2 | 5 | 5 | 1 | 14 |

Winner: rule 1. It is the only rule that sizes this cohort on a clock fixed at filing and measurable in-clone (board age), and it is the rule every carried constant fails on wave-41's own numbers. Rules 2-4 sequence and instrument it; rules 5-6 are rejected on this cohort's numbers.

**Measurable check for the winner:** at the next pass, no re-route is issued inside the pass on a row whose board age at filing is below that pass's own observed max; the first re-route issued anywhere lands only past it; wave-41's observed max 242.2 min (git6's row) stands as the bound until the next pass re-measures; and no filing-hour estimate is quoted as a cycle estimate at any probe.

## Limits / unscanned scope (stated honestly)

- Claim instants are NIC in this clone; `burst/supervisor.py:102-106` `notes_of` drops event `at` (verified this run), so every cycle here is filed->commit, an upper bound on claim->commit. Bound tightness differs by row: git34 <= 110.5 min (tight enough to classify), git6 <= 242.2 min (loose — a git6 row claimed 60 min pre-pass could run a true ~60-min cycle inside a 242.2-min bound). Only the banding, not the slow point values, survives the missing claim leg.
- Landing times are git commits, not LANDED notes. The hub band ~22:16:00Z is tier B, not per-row stamps; commit->hub-note is the 132-142 s bracket above, uniform across the 3 rows, and per-row note lags inside wave-41 are unscanned. Note-anchored ages (git34 112.7-112.9, git32 154.3-154.4, git6 244.4-244.6 min) shift every row by the same adder, so no row crosses any candidate cut.
- The cohort is reconstructed from git (3 commits, one per seat, each row id naming exactly 2 commits) plus the row-id decodes, matched to the brief's 3 seats and window. It is labelled a reconstruction, not a hub join. No board export exists in this clone; a row claimed in the pass that landed later, or a landing on a non-git seat, would be invisible; non-git seats are unscanned. Commit subjects carry their sibling waves' study titles (wave-26/wave-32/wave-35) because each commit is also that wave's study landing — the wave-41 label itself exists only on the 2 sibling study commits ahead of this branch (`864317b`, `96ea727` on origin/main), so the cohort is fixed by row id + seat + time window, never by subject.
- One wave, one date (2026-12-14), n=3. The 131.7-min spread, the 110.5-242.2 min band and the 152.1-min median are this cohort's observation; n=3 supports no quantile band and no no-land zone (inter-age gaps 41.6 min and 90.1 min are observations only), and nothing here is fleet prevalence.
- Comparison cohorts (wave-6 n=13, wave-8 n=8, wave-16 n=6, wave-25 n=1) are quoted per-row from their own studies, not re-measured here; their numbers inherit those files' clocks and limits. A sibling recompute note: git32's wave-41 sibling study (origin/main) cites git32 10904 s / 181.7 min and git34 5429 s / 90.5 min; those values do not recompute from this clone's row-id decodes (19:41:34Z / 20:23:15Z) and commit stamps (22:13:38Z / 22:13:44Z), which give 9124 s / 152.1 min and 6629 s / 110.5 min. This file reports its own recomputation and cites the sibling only for scope allocation, never for its numbers.
- Sibling overlap, bounded: claimed->land cycle time on wave-41 is owned by this file (git6's seat); git32's wave-41 study owns FIX->LANDED recovery (0/3 own-row FIX markers, round-1 clean) and git34's owns HELP escape resolution rate — both on origin/main, cited as scope context, never duplicated or pooled here. Blocked rows (blocked15, seats git1,2,9,10,13,14,16,19,21,24,27,34,40,42 per the brief) are cited, never edited; none of them is a wave-41 landing (git6/32/34 were zero-open at probe, E1).
- This study is "study only" per the brief: it changes no other file and owns no engine/bot behaviour. The 3 replacement rows' board ages (filed 22:21:43Z-46Z) are not yet measurable in this branch and are not reported.

## Sources (dated; reference date 2026-12-14)

Age classes per `tools/study_freshness_check.py`: tool sources within 60 days of 2026-12-14; method sources within 2 years; proven math flagged and excluded.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | Brief of row t_261214222143426246 (SL-GOAL fill3 cycle455): wave-41, 3 rows landed git in the 2026-12-14T22:16:00Z band ("22:16:00-05Z") on seats git6/git32/git34, proofs PASS; scoped landed >= 1846 with 3 new since 2026-12-14T22:11:54Z; at-probe claimed45/todo2/blocked15; blocked15 rows on seats git1,2,9,10,13,14,16,19,21,24,27,34,40,42; zero-open git6,32,34 | 2026-12-14 | tool | Cohort definition, hub band, probe state, zero-open seats (E1/E7) |
| S2 | `git log --all --date=iso-strict` / `git log --all --grep=<row id>` measured in this branch: commits `2f05501` 22:13:48Z / `946ee44` 22:13:38Z / `83d5ce8` 22:13:44Z UTC (local stamps 17:13:38-48-05:00 converted), single-parent each, one per row id, each row id naming exactly 2 commits, all on this branch | 2026-12-14 | tool | Tier-M commit instants, commit window 10.0 s, ancestry (E2/E6) |
| S3 | Row-id decode (`stdlib` `datetime`, YYMMDDHHMMSS UTC): git6 `t_261214181136b61a3e` filed 18:11:36Z; git32 `t_26121419413441d81d` filed 19:41:34Z; git34 `t_26121420231543a08b` filed 20:23:15Z; this row `t_261214222143426246` filed 22:21:43Z; sibling replacements git32 22:21:45Z / git34 22:21:46Z | 2026-12-14 | tool | Filing stamps (tier D), filed->commit ages (E3) |
| S4 | Supervisor claim loop and note reader, re-read verbatim this run: `NAP_S = 60` at line 33; `notes_of` keeps `by`/`note`, drops event `at` at 102-106 | 2026-12-14 | tool | Filing->claim lag bound; NIC boundary for claim instants (E4) |
| S5 | Claimed-to-land cycle time wave-25 (n=1, 275.68 min; falsifies 170/201/75/60 at once) — `studies/git6-claimed-to-land-cycle-time-wave25-1214.md` (this tree, landed `f1e3b3c`) | 2026-12-14 | method | Series predecessor; comparison cohort; carried-constant template |
| S6 | Claimed-to-land cycle time wave-26 (data absent at 2026-12-14T22:04:51Z) — `studies/git6-claimed-to-land-cycle-time-wave26-1214.md` (this tree, landed `2f05501`) | 2026-12-14 | method | Series progression: absence -> wave-41 presence |
| S7 | Claimed-to-land cycle time wave-16 (n=6, median 148.85, range 22.68-255.03, zone 192.97, pooled 75-min cut 0 misclassified over n=27, carried constants 170/201 refuted) — `studies/git11-claimed-to-land-cycle-time-wave16-1214.md` (this tree) | 2026-12-14 | method | Comparison cohort; the carried-constant test and recipe re-tested on wave-41 |
| S8 | Claimed-to-land cycle time wave-8 (n=8, median 126.0, range 20.6-200.4) — `studies/git11-claimed-to-land-cycle-time-wave8-1214.md` (this tree) | 2026-12-14 | method | Comparison cohort |
| S9 | Claimed-to-land cycle time wave-6 (n=13, median 111.1, range 20.9-169.1; 170-min floor, 60-min cut) — `studies/git5-claimed-to-land-cycle-time-wave6-1214.md` (this tree) | 2026-12-14 | method | Comparison cohort; carried constants S1/S4 of the test table |
| S10 | Claim-latency scoreband (claim instant NIC; `notes_of` drops event `at`; first-claim reducer debt) — `studies/git13-claim-latency-scoreband-1214.md:38,86,95` (this tree) | 2026-12-14 | method | Instrumentation rule 4; claim-leg limit |
| S11 | Zero-open seat detector ("open" = todo+claimed+running) — `studies/git22-zero-open-seat-detector-1210.md:25` | 2026-12-10 | tool | Zero-open reading of the wave-41 probe (git6/32/34) |
| S12 | Wave-41 FIX recovery sibling (origin/main, ahead of this branch): 0/3 own-row FIX markers, round-1 clean — scope context only, not pooled for numbers | 2026-12-14 | tool | Sibling allocation (E6) |
| S13 | Wave-41 HELP escape sibling (origin/main, ahead of this branch) — scope context only, not duplicated | 2026-12-14 | tool | Sibling allocation (E6) |

In-threshold tally: 13 dated sources, oldest 2026-12-10, newest 2026-12-14, every one inside the 60-day tool threshold at the 2026-12-14 reference date (S11 at 4 days); no method source outside 2 years. Proven math (flagged, not counted): elapsed time is subtraction of instants on one clock; median of n=3 is the middle value; mean and spread are stated-arithmetic subtractions; 7903 s = 14532 - 6629; 132-142 s = 22:16:00Z - 22:13:48Z/38Z; 12.8 min = 255.03 - 242.2; 3.3 min = 152.1 - 148.85; per-row misfire minutes are plain subtractions of the ages above from each carried constant.

## CHECK

Brief CHECK (measured this run on the file, before commit):

- `test -f studies/git6-claimed-to-land-cycle-time-wave41-1214.md` -> pass
- `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git6-claimed-to-land-cycle-time-wave41-1214.md` -> **50** (>= 5 satisfied)
- `python3 -m pytest -q` -> **5727 passed, 4 skipped, 409 xfailed in 81.03s (0:01:21)**, exit 0 (identical to baseline; one markdown study file changes nothing in test collection)

Freshness: `python3 tools/study_freshness_check.py studies/git6-claimed-to-land-cycle-time-wave41-1214.md --today 2026-12-14` -> **exit 0, no STALE line; summary `studies/git6-claimed-to-land-cycle-time-wave41-1214.md: dated=20 oldest=2026-12-10 reference=2026-12-14`**

Scope: `git status --porcelain` shows only `studies/git6-claimed-to-land-cycle-time-wave41-1214.md` added (the pre-existing harness `opencode.json` edit is restored and never committed).

## FILES

studies/git6-claimed-to-land-cycle-time-wave41-1214.md (new, this file only)
