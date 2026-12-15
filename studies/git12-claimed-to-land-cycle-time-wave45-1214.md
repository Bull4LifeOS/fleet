# SL-GOAL study: git12 claimed-to-land cycle time wave-45 — one 61-second pass absorbed a 272.42-minute spread; 10 of 12 rows were carried 203–293 minutes, and the same 19:06 filing minute measured 22.83 min in wave-32 and 246.92 min here (fill11 cycle461)

Slug: `git12-claimed-to-land-cycle-time-wave45-1214` · Seat: git12 · Row: `t_26121423270418cd67` (SL-GOAL fill11 cycle461; filed 2026-12-14T23:27:04Z by row-id decode, tier D)
Study date: 2026-12-14.

FILES: studies/git12-claimed-to-land-cycle-time-wave45-1214.md (new, this file only)

## STUDY note (FIRST-GO, written before the first edit on this row)

The kit preamble names `tools/test_study_door.py` as this note's check; measured in this checkout: `ls tools/` holds only `study_freshness_check.py` (2026-12-14), so the door path does not exist here, per in-tree precedent (`studies/git12-claimed-to-land-cycle-time-wave32-1214.md:10`, 2026-12-14). The note ships inside the deliverable; no door pass is claimed.

- **ASKS**: one dated-source study answering the fill11-cycle461 git12 allocation: the claimed->land cycle-time distribution of the wave-45 cohort — the 12 rows that landed git at the brief's hub window 2026-12-14T23:17:13-45Z on seats git11,12,13,14,15,16,23,24,25,40,47,49 (git11 excluded from replacements, "still covered" per the brief) — and which clock classifies a wave row's cycle without being re-read at every wave. Deliverable is one new file `studies/git12-claimed-to-land-cycle-time-wave45-1214.md`; no engine/bot code, no other study touched. This seat owns claimed->land cycle time on wave-45 only; the other ten fill11 allocations own their own facets on the same cohort (git13/git16/git40 blocked-seat recovery, git14 HELP-escape rate, git15 claim-age distribution, git23 verdict ordering, git24 READY->land speed, git25 seat pace, git47/git49 verdict clusters) — cited gap-only, never duplicated.
- **BEST**: reuse-after-audit. Method is already owned: tier-D filed decode / tier-C commit plus the -05:00 offset trap by `studies/git4-claim-to-landed-wave-1214.md:25-28,39-40` (2026-12-14); claim-at-NIC and `notes_of` dropping event `at` by `studies/git13-claim-latency-scoreband-1214.md:38,86,95` (2026-12-14); the no-land-zone / clock-test method by `studies/git11-claimed-to-land-cycle-time-wave16-1214.md` and this seat's `studies/git12-claimed-to-land-cycle-time-wave32-1214.md` (both 2026-12-14), extended here to wave-45 with gap-only deltas. Gap owned here: no claimed->land file exists for wave-45; wave-45's widest empty interval (132.57 min) sits between a fresh singleton and the carried cluster, unlike wave-32's between mid cluster and outlier, so no carried zone position or width applies.
- **DATA**: measured 2026-12-14 in this checkout. Landed times are git committer times converted to UTC (tier C, `%cI`); offsets are -05:00. Filing times are row-id decodes (tier D). The 12 wave-45 carrier commits form the only train in the 18:13-18:14 local minutes (count = 12, `git log --all`), one per brief seat, each the unique `--grep` hit for its row id (1 hit per id), all 12 ancestors of HEAD `67b8b52` (committer 2026-12-14T19:08:21-05:00 = 2026-12-15T00:08:21Z). Hub facts (probe claimed27/todo17/blocked15, doubles list, zero-open git12,13,14,15,16,23,24,25,40,47,49, scoped landed >= 1881 with 12 new since 23:12:50Z, hub LANDED window 23:17:13-45Z) are brief-stated (tier B). Claim instants are NIC in this clone (`burst/supervisor.py:93-94,102-106`), so filed->commit is the measured upper bound on claim->commit.
- **PLAN**: (1) stand-down, confirm slug free; (2) fix the wave-45 cohort from the 12 carrier commits and match seats; (3) decode filings, compute filed->commit per row; (4) band by filing batch, hour, board-age gaps; (5) cross-cohort clock test vs wave-6/8/16/32; (6) read commit->hub window against the [136, 212] s bracket; (7) ranked recipe with deciding numbers; (8) limits/unscanned; (9) brief CHECK + freshness + full suite via checker; (10) commit only this file.
- **DONE-10/10**: file exists with question, method (row sets + time fields + bands), results tables (n + medians/rates/spreads/gaps), ranked recipe with named winner and deciding numbers, limits/unscanned scope; >= 5 dated citations (reference date 2026-12-14); brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5; `python3 tools/study_freshness_check.py` exits 0 with no STALE line; `git status --porcelain` shows only this file added (pre-existing harness `opencode.json` edit restored, never committed); full suite green with pass count on the RESULT line.

Stand-down: `studies/git12-claimed-to-land-cycle-time-wave45-1214.md` did not exist before this round; slug search (`grep -rl 'claimed-to-land-cycle-time-wave45' studies/` = 0 hits, this run) is clean. This seat's prior files own earlier waves only: wave-7 (`studies/git12-claimed-to-land-cycle-time-wave7-1214.md`, 2026-12-14), wave-22 and wave-32 (`studies/git12-claimed-to-land-cycle-time-wave32-1214.md:207`, 2026-12-14).

## Question

The brief records that 12 rows landed git at 2026-12-14T23:17:13-45Z on seats git11,12,13,14,15,16,23,24,25,40,47,49 (proofs PASS; git11 still covered, so 11 replacement studies were filed, this row among them). **Claim-to-landed** = claimed -> LANDED, the true cycle. Claim instants are hub-side and NIC in this clone, so this study measures **filed->commit** (tier D -> tier C), the measured upper bound on claim->commit, and reports its distribution — not one mean. **What did the 12 rows' cycles actually measure (n + medians/rates), which clock classifies a wave row's cycle without being re-read at every wave, and what rule should a lead apply at the next pass?**

## The board's own goal (quoted, not rewritten by this file)

> "Done means: a new user, with only Python and git, points the kit at their own repository and their own agents, and a lead agent plans, hands out, checks and lands work without a person in the loop**, using only free infrastructure." — `docs/MASTER_GOAL.md:3-5`, read 2026-12-14.

This study serves that goal through the cycle-time rule: a lead who prices a wave row's wait from the wrong clock (filing hour, a carried constant, seat identity) mis-states the wait and mis-routes rows the next pass would have landed.

## Prior work read (named, read 2026-12-14 before writing)

1. `studies/git12-claimed-to-land-cycle-time-wave32-1214.md` (git12, 2026-12-14) — direct template and predecessor: n=8, ages 22.83-378.15 min, median 104.38, widest empty interval 194.78 min, second 72.53 min, batch spread <= 0.02 min. Its constants are tested against wave-45 here, not assumed.
2. `studies/git11-claimed-to-land-cycle-time-wave16-1214.md` (git11, 2026-12-14) — n=6, zone 192.97 min, 12.2x filing-hour disagreement, board-age clock.
3. `studies/git5-claimed-to-land-cycle-time-wave6-1214.md` (git5, 2026-12-14) — n=13, 20.9-169.1 min, zone 85.8 min, 170-min re-route constant (tested here, F6).
4. `studies/git11-claimed-to-land-cycle-time-wave8-1214.md` (git11, 2026-12-14) — n=8, 20.6-200.4 min, zone 87.0 min, 201-min threshold (tested here, F6).
5. `studies/git11-claimed-to-land-cycle-time-wave43-1214.md` (git11, 2026-12-14) — the NO DATA precedent: at its freeze no wave-43 commit existed in-clone. Wave-45 differs: its 12 commits are in-clone and HEAD ancestors (E3), so this file measures instead of declaring absence.
6. `studies/git4-claim-to-landed-wave-1214.md:25-28,39-40` (git4, 2026-12-14) — three-clock split; -05:00 committer-offset trap.
7. `studies/git13-claim-latency-scoreband-1214.md:38,86,95` (git13, 2026-12-14) — claim instant NIC; `notes_of` drops event `at`.
8. `studies/git15-seat-claim-age-distribution-wave30-1214.md` (git15, 2026-12-14) — commit->hub bracket [136, 212] s (wave-8) with prior points 139-181 s (wave 5), 159 s (wave 6), 175-188 s (wave 7).
9. `studies/git23-verdict-wave7-ordering-1214.md:102,110` (2026-12-14) — committer order is never quoted as hub order; the commit->hub delay is a relay offset, never a per-row clock.
10. `studies/git46-wave5-seat-latency-1214.md:86-89,105` (git46, 2026-12-14) — pass-plus-lag slow call; rejected age-orders-pass rule.
11. `tests/test_git48_landed_seat_refill_lag_1214.py` (2026-12-14) — tier-D decode wording: "first 12 digits of `t_…` are `YYMMDDHHMMSS` UTC".
12. `burst/supervisor.py:93-94,102-106` (re-read 2026-12-14) — claim POST stamps nothing; `notes_of` keeps only `{by, note}`, drops event `at`.

## Evidence availability (measured 2026-12-14)

| # | Claim | Evidence |
|---|---|---|
| E1 | Board rows (`claimed_at`, per-row SEEN/READY/LANDED notes) are hub-side, not exported to this clone | `burst/supervisor.py:102-106` `notes_of` keeps `by`/`note`, drops event `at`; claim POST at `:93-94` stamps nothing (verified this run) |
| E2 | Wave-45 landing: 12 rows landed git 2026-12-14T23:17:13-45Z on seats git11,12,13,14,15,16,23,24,25,40,47,49, proofs PASS, git11 still covered; at-probe claimed27/todo17/blocked15; zero-open git12,13,14,15,16,23,24,25,40,47,49; doubles git1,2,3,4,8,9,10,19,21,27,34,42; scoped landed >= 1881 (12 new since 23:12:50Z) | brief of row `t_26121423270418cd67` (fill11 cycle461, 2026-12-14), tier B |
| E3 | The 12 wave-45 carrier commits: 510e0d8 (git23) 18:13:45-05:00, 82125c1 (git14) 18:13:49, 7755b45 (git25) 18:13:52, 43fccae (git11) 18:13:55, 666d5a3 (git13) 18:13:58, 44bee34 (git40) 18:14:04, 71abc32 (git24) 18:14:08, ca43a47 (git12) 18:14:15, 8a26d5f (git49) 18:14:21, b36861f (git16) 18:14:31, 973f009 (git15) 18:14:44, 8c1347a (git47) 18:14:46 (= 23:13:45Z-23:14:46Z UTC), 61 s span, exactly 12 commits in the 18:13+18:14 local minutes (`git log --all --format='%cI'` count = 12), each the unique `--grep` hit for its row id (1 hit per id), all 12 ancestors of HEAD `67b8b52` | `git log --all` + `git merge-base --is-ancestor`, measured 2026-12-14 in-clone, tier C |
| E4 | Row-id filing decodes (tier D): git24 18:21:15Z; git25 18:43:33Z; git40 18:43:42Z; git13 18:56:31Z; git23 19:06:50Z; git12 19:41:28Z; git14 19:41:29Z; git47 19:41:36Z; git49 19:41:37Z; git15 19:51:25Z; git16 20:41:29Z; git11 22:53:27Z (all 2026-12-14) | row-id decode, measured 2026-12-14 |
| E5 | Per-row filed->commit deltas (this run, tier D->C): git11 1 228 s / 20.47 min; git16 9 182 s / 153.03; git15 12 199 s / 203.32; git14 12 740 s / 212.33; git49 12 764 s / 212.73; git12 12 767 s / 212.78; git47 12 790 s / 213.17; git23 14 815 s / 246.92; git13 15 447 s / 257.45; git25 16 219 s / 270.32; git40 16 222 s / 270.37; git24 17 573 s / 292.88; median 12 778.5 s = 212.98 min (mean of the two middle rows, git12 and git47) | derived this run from E3+E4 |
| E6 | Commit->hub window: git train 23:13:45-23:14:46Z, hub window (tier B) 23:17:13-23:17:45Z; window-to-window offsets 147-240 s; endpoint lags under an order-preservation assumption (unproven, item 9 above) are 208 s (first commit -> hub start) and 179 s (last commit -> hub end), inside the [136, 212] s bracket | E2+E3 vs `studies/git15-seat-claim-age-distribution-wave30-1214.md` bracket (2026-12-14) |
| E7 | No other landing commit exists in this clone inside the wave-45 train: exactly 12 commits in the two local minutes, one per cohort seat, so wave-45 has no double-landing and no extra seat inside the pass | `git log --all --format='%cI'` count = 12, measured 2026-12-14, tier C |
| E8 | This row's own filing stamp is 23:27:04Z (tier D decode of `t_26121423270418cd67`) — git12's fill11-cycle461 replacement row, filed after the wave-45 train emptied git12's seat at 23:14:15Z; not landed in this clone, not a cycle-time observation | row-id decode, measured 2026-12-14 |

## Method

Row sets (all times UTC; tiers: M = measured in git this run, D = row-id decode, B = brief/hub-stated, NIC = not in clone):

- **Wave-45 cohort (primary, n=12):** the 12 carrier commits in the single train 2026-12-14T23:13:45-23:14:46Z, one per seat, on exactly the brief's landed seats git11,12,13,14,15,16,23,24,25,40,47,49 (E2/E3). The seat match plus the hub-window lag check (E6) is the cohort reconstruction: git committer times precede the hub LANDED window by 147-240 s window-to-window, the same pass-then-hub pattern as wave-8 (commit 12:13:12-38Z, hub 12:15:54-12:16:44Z, `studies/git11-claimed-to-land-cycle-time-wave43-1214.md:73-75`, 2026-12-14). Labelled a reconstruction, not a hub join. No seat has two commits in the window, so no double-landing inside the pass (E7).
- **Comparison cohorts (cited, not duplicated):** wave-32 (n=8, 22.83-378.15 min, median 104.38), wave-16 (n=6, 22.68-255.03), wave-8 (n=8, 20.6-200.4), wave-6 (n=13, 20.9-169.1) — all 2026-12-14, sources in Prior work. Their per-row values are quoted from their own studies; the cross-cohort clock test re-uses them without re-measuring.
- **Replacement rows (outside the cohort):** the fill11-cycle461 rows, one per emptied seat except git11 (11 rows, this row at 23:27:04Z, E8). They are the fill this cycle produced, not observations; their ages are not measurable in-clone and are not reported.

Time fields and their tiers (git4's mapping, re-verified this run):

- **Filed (tier D):** row-id decode, first 12 digits as YYMMDDHHMMSS UTC. Exact to the second.
- **Landed-commit (tier C):** git committer time `%cI` converted to UTC. Offsets here are -05:00, so an unconverted reading is 5 h wrong (git4:39-40, verified this run).
- **Hub landing instant (tier B):** relayed as a window only (23:17:13-45Z); per-row hub instants are NIC. Never pooled with the git clock.
- **Claim instant:** NIC in this clone (E1); filed->commit is reported as the measured upper bound on claim->commit, labelled as such. Commit->hub lag is a window bracket (E6), never a per-row point.
- **Derived statistics:** labelled derived. Quantiles are Python `statistics.quantiles(n=4)` (exclusive method), the wave-16/wave-32 method, reproducible from the per-row table below.

Bands:

- **Board age** = landing commit - filed stamp, minutes; the measured upper bound on claim->landed.
- **Filing batch:** rows grouped by tier-D filing minute. Wave-45 has 8 batches (18:21Z n=1, 18:43Z n=2, 18:56Z n=1, 19:06Z n=1, 19:41Z n=4, 19:51Z n=1, 20:41Z n=1, 22:53Z n=1).
- **Age bands (wave-45's gaps):** sorted ages 20.47, 153.03, 203.32, 212.33, 212.73, 212.78, 213.17, 246.92, 257.45, 270.32, 270.37, 292.88 min. Empty intervals: 132.57, 50.28, 9.02, 0.40, 0.05, 0.38, 33.75, 10.53, 12.87, 0.05, 22.52 min. Widest empty interval (no-land zone) is 20.47-153.03 min (132.57 min wide); second is 153.03-203.32 (50.28 min). Clusters: fresh singleton 20.47 (n=1, git11), mid singleton 153.03 (n=1, git16), carried cluster 203.32-292.88 (n=10).
- **Filing clock hour:** rows grouped by filing hour (18:xx, 19:xx, 20:xx, 22:xx) — the clock the test rejects.

Censoring: all 12 cohort rows landed inside the studied train, so no censoring applies to the cohort itself; claim legs stay censored at filing (bound, E1), never counted as zero. Board age is not pass membership: the pass is age-blind (F4), so this study claims only cycle length inside the pass a row actually entered.

## Results

### Per-row table (wave-45 cohort, n=12, board age = commit - filed, tier C/D, sorted by board age)

| Seat | Row id | Filed (D, UTC) | Landed commit (C, UTC) | Board age (min) | Filing batch | Seat in brief blocked15 list at probe (B) |
|---|---|---|---|---:|---|---|
| git11 | `t_26121422532797e30e` | 22:53:27 | 23:13:55 (43fccae) | 20.47 | 22:53Z | no |
| git16 | `t_261214204129ef27d0` | 20:41:29 | 23:14:31 (b36861f) | 153.03 | 20:41Z | yes |
| git15 | `t_2612141951252bee66` | 19:51:25 | 23:14:44 (973f009) | 203.32 | 19:51Z | no |
| git14 | `t_2612141941297fc0a5` | 19:41:29 | 23:13:49 (82125c1) | 212.33 | 19:41Z | yes |
| git49 | `t_261214194137da0bae` | 19:41:37 | 23:14:21 (8a26d5f) | 212.73 | 19:41Z | no |
| git12 | `t_2612141941287a2a84` | 19:41:28 | 23:14:15 (ca43a47) | 212.78 | 19:41Z | no |
| git47 | `t_261214194136f32f7f` | 19:41:36 | 23:14:46 (8c1347a) | 213.17 | 19:41Z | no |
| git23 | `t_2612141906501108b4` | 19:06:50 | 23:13:45 (510e0d8) | 246.92 | 19:06Z | no |
| git13 | `t_261214185631a6c92e` | 18:56:31 | 23:13:58 (666d5a3) | 257.45 | 18:56Z | yes |
| git25 | `t_2612141843334fbcda` | 18:43:33 | 23:13:52 (7755b45) | 270.32 | 18:43Z | no |
| git40 | `t_261214184342966aea` | 18:43:42 | 23:14:04 (44bee34) | 270.37 | 18:43Z | yes |
| git24 | `t_261214182115983cf9` | 18:21:15 | 23:14:08 (71abc32) | 292.88 | 18:21Z | yes |

Commit window 61 s (23:13:45Z-23:14:46Z); hub window 32 s (23:17:13-45Z, tier B); filing window 4 h 32 min 12 s (18:21:15Z-22:53:27Z). The blocked15 column is the brief's at-probe seat list (tier B, E2) — it does not claim these cohort rows were HELP originals; those seats' blocked rows at probe are their next rows.

### Distribution (wave-45, n=12; comparison cohorts quoted)

| Cohort | n | Min (min) | p25 (min) | Median (min) | p75 (min) | Max (min) | Mean (min) | Spread (min) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Wave-45 board age (upper bound on claim->landed) | 12 | 20.47 | 205.57 | 212.98 | 267.10 | 292.88 | 213.81 | 272.42 |
| Wave-32 board age (`studies/git12-...wave32-1214.md`, 2026-12-14) | 8 | 22.83 | 54.44 | 104.38 | 180.89 | 378.15 | 135.57 | 355.32 |
| Wave-8 board age (`studies/git11-...wave8-1214.md`, 2026-12-14) | 8 | 20.6 | 38.9 | 126.0 | 170.0 | 200.4 | 111.3 | 179.8 |
| Wave-6 board age (`studies/git5-...wave6-1214.md`, 2026-12-14) | 13 | 20.9 | 24.9 | 111.1 | 130.3 | 169.1 | 89.5 | 148.2 |

Wave-45's median (212.98 min) is the mean of git12's 212.78 and git47's 213.17 — it equals no row, but unlike wave-32 (median 104.38, inside an empty interval) it falls inside the dense 19:41Z cluster's range (212.33-213.17). Rates: fresh (< 60 min) 1/12 = 8.3%; mid (60-200 min) 1/12 = 8.3%; carried (>= 200 min) 10/12 = 83.3%.

### Filing batch sets the cycle to within 0.84 min (all 8 batches)

| Cohort | Filing batch | n | Board ages (min) | Median (min) | Within-batch spread (min) |
|---|---|---:|---|---:|---:|
| Wave-45 | 18:21Z | 1 | 292.88 | 292.88 | 0.00 |
| Wave-45 | 18:43Z | 2 | 270.32, 270.37 | 270.35 | 0.05 |
| Wave-45 | 18:56Z | 1 | 257.45 | 257.45 | 0.00 |
| Wave-45 | 19:06Z | 1 | 246.92 | 246.92 | 0.00 |
| Wave-45 | 19:41Z | 4 | 212.33, 212.73, 212.78, 213.17 | 212.76 | 0.84 |
| Wave-45 | 19:51Z | 1 | 203.32 | 203.32 | 0.00 |
| Wave-45 | 20:41Z | 1 | 153.03 | 153.03 | 0.00 |
| Wave-45 | 22:53Z | 1 | 20.47 | 20.47 | 0.00 |

Rates: the two dense batches (18:43Z n=2, 19:41Z n=4; 6/12 rows = 50%) have spread <= 0.84 min — the 19:41Z batch filed within 9 s (19:41:28-37Z) and landed 212.33-213.17 min despite commit times 57 s apart. The cohort's entire 272.42-min spread is between-batch except <= 0.84 min within-batch — wave-16's invariance (0.0-0.12 min) and wave-32's (<= 0.02 min) hold on wave-45's 8 batches at a looser bound, because the pass itself is 61 s wide here, not 12-23 s.

### Empty intervals: widest zone (132.57 min) separates the fresh singleton from the carried cluster

| Gap (sorted board ages) | Width (min) | Reading |
|---|---:|---|
| 20.47 -> 153.03 | 132.57 | **widest empty interval (no-land zone)** — between fresh git11 and mid git16 |
| 153.03 -> 203.32 | 50.28 | between mid git16 and the carried cluster's bottom |
| 213.17 -> 246.92 | 33.75 | inside the carried cluster |
| all other gaps | <= 22.52 | inside clusters |

Bands: fresh 20.47 (n=1: git11); mid 153.03 (n=1: git16); carried 203.32-292.88 (n=10). Unlike wave-32 (widest zone between mid cluster and outlier, second zone between fast and mid), wave-45's widest zone sits at the fresh edge — a row filed ~2.5 h before the pass (git16's filing hour is 20:xx; no row's age falls in 20.47-153.03) would have landed in an empty band. Zone widths across waves: 85.8 (wave-6) -> 87.0 (wave-8) -> 192.97 (wave-16) -> 194.78 (wave-32) -> 132.57 (wave-45): positions and widths both move, so no zone carries.

### Cross-cohort test: filing hour fails by 10.8x on the same filing minute

| Clock class | Band | Wave-45 (n=12) | Verdict |
|---|---|---|---|
| Filing clock hour | 18:xx | 257.45-292.88 (n=4) | 35.43-min spread inside one hour |
| Filing clock hour | 19:xx | 203.32-246.92 (n=6) | 43.60-min spread inside one hour |
| Filing clock hour | 20:xx | 153.03 (n=1) | |
| Filing clock hour | 22:xx | 20.47 (n=1) | 20.47-292.88 across the filing day |
| Board age at the pass | each row's own age | 20.47-292.88 | age fixes the cycle at filing |

Deciding pair: git17 in wave-32 filed 19:06:48Z and landed at board age 22.83 min (`studies/git12-claimed-to-land-cycle-time-wave32-1214.md:90`, 2026-12-14); git23 in wave-45 filed 19:06:50Z — 2 s later on the clock the same day — and landed at 246.92 min (E5). Same filing minute-of-day, 10.8x cycle ratio. Across waves the same 10:xx hour already disagreed 12.2x (`studies/git11-claimed-to-land-cycle-time-wave16-1214.md`, 2026-12-14). No filing-hour rule classifies a cycle; board age does.

### Commit-to-hub lag, window bracket (tier B/C)

| Anchor | n | Lag (s) | Lag (min) | Source |
|---|---:|---:|---:|---|
| Wave-5 single-pass batch | 4 | 139-181 | 2.32-3.02 | `studies/git46-wave5-seat-latency-1214.md:89`, 2026-12-14 |
| Wave-6 (git2) | 1 | 159 | 2.65 | `studies/git15-seat-claim-age-distribution-wave30-1214.md`, 2026-12-14 |
| Wave-7 | — | 175-188 | 2.92-3.13 | `studies/git15-seat-claim-age-distribution-wave30-1214.md`, 2026-12-14 |
| Wave-8 cohort | 8 | 136-212 | 2.27-3.53 | `studies/git11-claimed-to-land-cycle-time-wave16-1214.md`, 2026-12-14 |
| Wave-45 application (this run) | 12 | 147-240 window-to-window; 179-208 endpoint lags if order preserved | 2.45-4.00; 2.98-3.47 | E6: hub window 23:17:13-45Z (tier B) vs git train 23:13:45-23:14:46Z (tier C) |

Union evidence: 136-212 s over four waves. Wave-45's window-to-window bracket (147-240 s) mostly corroborates it; the 240 s endpoint is the cross-pairing bound (hub end minus first commit), not a per-row lag — if hub order preserves commit order, endpoint lags are 179-208 s, inside the bracket. Per-row hub lags are NIC; every hub-anchored value here is a bracket. Note-anchored ages shift +2.98-4.00 min with no row crossing any band edge (band edges are gaps >= 9.02 min wide except inside the 19:41Z cluster, whose rows shift together).

### The pass is age-blind (n=12)

Commit order inside the 61 s window: git23 (246.92), git14 (212.33), git25 (270.32), git11 (20.47), git13 (257.45), git40 (270.37), git24 (292.88), git12 (212.78), git49 (212.73), git16 (153.03), git15 (203.32), git47 (213.17). Youngest row (git11, 20.47) landed 4th of 12; oldest (git24, 292.88) landed 7th. Spearman rho between filing order and commit order = +0.392 (n=12, this run, derived) — weak, not monotone. Age at filing did not order the pass (observed order only; mechanism unscanned, E1). Consistent with wave-32's non-monotone order and wave-7's filing-vs-land Spearman rho +0.101 (n=15, cited via `studies/git29-fix-to-landed-wave20-1214.md:154`, 2026-12-14).

## Findings

F1. **Wave-45 is one 61-second pass, and it absorbed a 272.42-minute board-age spread.** 12 commits in 61.0 s absorbed ages 20.47-292.88 min (4.47 min of age per second of pass). Wave-32 absorbed 355.32 min in 23.0 s (15.45 min/s) and wave-16 232.35 min in 12.0 s (19.4 min/s), so wave-45's pass is wider and less age-dense; the pass swallows whatever is READY and age does not choose the pass.

F2. **Inside the pass, filing batch still sets the cycle to within 0.84 min.** The dense 19:41Z batch (n=4, filed within 9 s) lands at 212.33-213.17 min though its commits span 57 s; the 18:43Z batch (n=2, filed 9 s apart) lands 270.32/270.37 min. The cohort's 272.42-min spread is between-batch except <= 0.84 min (wave-16's and wave-32's invariance held at 0.12 and 0.02 min on narrower passes).

F3. **The classifying clock is board age at the pass; filing hour fails by 10.8x on a single deciding pair.** git17 filed 19:06:48Z in wave-32 -> 22.83 min; git23 filed 19:06:50Z in wave-45 -> 246.92 min. Within wave-45, 18:xx spans 35.43 min and 19:xx spans 43.60 min. Board age fixes each row's cycle at filing and is measurable in-clone; filing hour is not.

F4. **The pass is age-blind.** Youngest row git11 (20.47) landed 4th of 12, oldest git24 (292.88) 7th; filing-vs-commit Spearman rho = +0.392 (n=12). Age predicted nothing about order inside the pass.

F5. **Wave-45's no-land zone is at the fresh edge, and carried widths do not transfer.** Widest empty interval 20.47-153.03 min (132.57 min), second 153.03-203.32 (50.28 min). Zone widths across waves 85.8 / 87.0 / 192.97 / 194.78 / 132.57 min, at different positions each wave — no zone width or position is stored. Clusters: fresh n=1 (20.47), mid n=1 (153.03), carried n=10 (203.32-292.88).

F6. **Both carried slow constants misfire on 10 of 12 wave-45 rows.** Wave-6's 170-min constant fires on every carried row (10/12 = 83.3%), 33.32-122.88 min before they landed in the same 61-s pass. Wave-8's 201-min threshold fires on the same 10/12, 2.32-91.88 min early. The first constant with zero re-routes is > 292.88 min, a number this row recommends not storing (F5).

F7. **The claim leg stays NIC; the bound is tight only for the fresh singleton.** git11's cycle is <= 20.47 min (tight); the carried rows' bounds are <= 203.32-292.88 min (loose — a row claimed minutes before the pass has a minutes-long true cycle inside a ~270-min bound). Only the banding survives the missing claim leg. Commit->hub: window bracket 147-240 s (E6), endpoint lags 179-208 s if order preserved — inside the four-wave union [136, 212] s.

F8. **The fill was 11 of 12 seats.** All cohort seats except git11 read zero-open at this row's probe (E2: "git11 still covered"), each getting a replacement study row (this row filed 23:27:04Z, E8) — a landing wave empties exactly the seats that landed, minus any seat still covered. This row is git12's own replacement row; it is not landed in this clone and is not a cycle observation.

## Ranked recipe: sizing a wave row's cycle and calling it slow (first = do first)

| Rank | Rule | Deciding numbers |
|---|---|---|
| 1 (WINNER) | **Size the expected wait from the row's board age at the pass (landing commit minus the row's filed stamp), read the slow cut off that pass's own widest empty interval, and never carry a number from the previous wave. A row at board age inside an empty interval is not stuck: expect it at that pass's observed max (292.88 min in wave-45), not at a constant. Re-route only after the pass closes plus its commit->hub lag plus one more pass interval, and only past the pass's own observed max.** | Wave-45 n=12: median 212.98 min (equals no row), min 20.47 (git11), max 292.88 (git24), spread 272.42 min, widest empty interval 20.47-153.03 = 132.57 min, second 50.28 min, batch spread <= 0.84 min (19:41Z, n=4). Zone widths 85.8 (wave-6) -> 87.0 (wave-8) -> 192.97 (wave-16) -> 194.78 (wave-32) -> 132.57 (wave-45) prove no width carries; filing minute 19:06 gave 22.83 min (wave-32) vs 246.92 min (wave-45), 10.8x, so no hour rule classifies. |
| 2 | **Split the legs when reporting: quote filed->commit (measured, tier D/C) and commit->hub separately as their own clocks, and label claim->landed a bound while claim instants are NIC. Never quote one point.** | Every number here is filed->commit. Bound tightness: fresh <= 20.47 min (git11, n=1), mid <= 153.03 (git16), carried <= 203.32-292.88 (n=10). Commit->hub window bracket 147-240 s (endpoints 179-208 s if order preserved); per-row hub lags are unscanned and every hub-anchored value is a bracket. |
| 3 | **Read each pass's own gaps; call a row slow only past the pass's own observed max, after the pass closes plus lag plus one pass interval. Age does not predict pass membership.** | Youngest git11 (20.47) landed 4th of 12, oldest git24 (292.88) 7th; Spearman rho = +0.392, not monotone (F4). Wave-45's carried cluster (n=10, 203.32-292.88) all entered the same pass as the 20.47-min fresh row. Re-route past the zone, never inside it. |
| 4 | **Keep the claim clock and the per-row hub clock in the hub export: stop dropping event `at` in `notes_of`, and add a first-claim reducer.** | `burst/supervisor.py:102-106` drops event `at` (verified this run); the claim POST (:93-94) stamps nothing. Existing debt owned by `studies/git13-claim-latency-scoreband-1214.md:38,86,95` (2026-12-14), cited not re-claimed. Direct clocks would replace the <= 292.88-min slow bound with a point and the 147-240 s window bracket with per-row lags. |
| 5 (REJECTED) | **Classify by filing clock hour/minute (carry any wave's batch rule verbatim) or carry a slow constant (170 min from wave-6, 201 min from wave-8) or classify by seat identity.** | Rejected on this cohort's numbers: filing minute 19:06 = 22.83 min (wave-32) vs 246.92 min (wave-45), 10.8x; 170 min re-routes 10/12 rows 33.32-122.88 min before they landed in the same pass; 201 min re-routes the same 10/12, 2.32-91.88 min early; first zero-re-route constant > 292.88 min; commit order is not monotone in age (youngest 4th, oldest 7th), so seat adds nothing beyond the filing stamp. |

Winner: rule 1. It is the only rule that sizes this cohort on the clock fixed at filing and measurable in-clone (board age, n=12: 20.47-292.88), reads the slow cut off the pass's own widest empty interval (132.57 min), and carries nothing from wave-6/wave-8/wave-16/wave-32 (their zones 85.8/87.0/192.97/194.78 min all differ from wave-45's 132.57, at different positions). Rules 2-4 sequence and instrument it; rule 5 is rejected on this cohort's own numbers.

### Measurable check (falsifier for the next wave)

Run the same method on the next landing wave and record per row: row id, filed (D), carrier commit (M), board age, filing batch, gap to the next-older row, commit order vs age. Rule 1 predicts: (a) rows whose board age falls inside the pass's widest empty interval are still open at the pass with no re-route issued inside the zone; (b) the first re-route past the zone lands only on rows whose board age exceeds that pass's observed max; (c) no filing-hour rule is quoted as a cycle estimate at any probe; (d) commit order is not monotone in board age (age-blind pass). Three falsifiers: (a) a re-route issued inside a zone for a row that later lands in that pass — the rule misfired; (b) a filing-hour rule quoted as a cycle estimate — refuted by F3's 10.8x; (c) commit order monotone in age — the age-blind reading fails and the mechanism must be re-read (E1, unscanned).

## Limits / unscanned scope (stated honestly)

- **Claim instants are NIC.** Per-row `claimed_at`, SEEN and READY instants are not in this clone (`burst/supervisor.py:102-106` drops the event `at`; the claim POST at :93-94 stamps nothing, re-read 2026-12-14). Every cycle here is filed->commit, an upper bound on claim->commit. For git11 the bound is <= 20.47 min and the classification is unaffected; for the carried rows the bounds are <= 203.32-292.88 min and true claim->commit could be far shorter. Only the banding, not the slow point values, survives the missing claim leg.
- **Landing times are git commits, not hub LANDED notes.** Per-row hub instants are NIC; the hub window is tier B (23:17:13-45Z) and the commit->hub lag is a window bracket (147-240 s, E6). Endpoint lags 179-208 s assume hub order preserves commit order — unproven (Prior work item 9) — so per-row lags are unscanned and every hub-anchored value is a bracket.
- **The wave-45 cohort is reconstructed from git** (12 commits, one per seat, each the unique carry commit for its row id, all ancestors of HEAD `67b8b52`) and matches the brief's 12 seats; the git train (23:13:45-23:14:46Z) precedes the brief's hub window (23:17:13-45Z) by a window lag consistent with the four-wave [136, 212] s bracket's endpoint reading. Labelled a reconstruction, not a hub join. No board export exists in this clone. A row claimed in the 23:14Z pass that landed later, or a seat whose row landed without a carrier commit here, would be invisible; non-git seats are unscanned.
- **Comparison cohorts (wave-6 n=13, wave-8 n=8, wave-16 n=6, wave-32 n=8) are quoted from their own studies, not re-measured here;** their per-row values inherit those files' own clocks and limits. Wave-46 files landed in this clone after the wave-45 window (e.g. git7/git5 claimed->land wave-46 studies, 2026-12-14) are a later wave and are not pooled into wave-45's tables.
- **One wave, one date (2026-12-14), n=12.** The 132.57-min widest interval, the 203.32-292.88 carried cluster (n=10) and the 20.47 fresh singleton are this cohort's observation; n=12 bands are descriptive, and even the gap-width reading must be re-tested at the next pass rather than stored (F5).
- **Board age is not pass membership** (F4): this study claims only cycle length inside the pass a row actually entered; git46's rejected rule that age orders the pass (2026-12-14) is cited and not revived.
- **The probe counts (claimed27/todo17/blocked15, doubles git1,2,3,4,8,9,10,19,21,27,34,42, zero-open git12,13,14,15,16,23,24,25,40,47,49, scoped landed >= 1881 with 12 new since 23:12:50Z) are this row's brief's own, quoted verbatim and never re-derived; "doubles" is undefined in-clone and is not counted.** The blocked15 seat list (git1,2,9,10,13,14,16,19,21,24,27,34,40,42) is cited, not edited, and the per-row table's column using it is an at-probe seat list, not a HELP-original marking. Seat-level second rows belong to other facets and are not analysed here.
- **The emptying mechanism per seat (why git11 was "still covered") is unresolved in-clone;** the hub event log that discriminates is NIC. Seat score is unmeasurable in-clone (git4's debt, cited); no score predictor is claimed.
- **Sibling overlap, bounded:** claimed->land cycle time is owned per wave by git5 (wave-6, n=13), git11 (wave-8, n=8; wave-16, n=6; wave-43 NO DATA), this seat (wave-7, wave-22, wave-32, and here wave-45, n=12); this file adds wave-45's n=12 distribution, its fresh-edge widest zone (132.57 min), and its 19:06 filing-minute cross-wave test (10.8x). The other ten fill11-cycle461 studies land their own facets on their own rows — cited as context, never duplicated; their landed numbers supersede tier-B parts here when they land.
- **This study is "study only" per the brief:** it changes no other file, owns no engine/bot behaviour, and contains no keys, tokens, account ids or names of people, accounts or companies. The 11 replacement rows' own board ages (filed after 23:14:46Z, this row at 23:27:04Z) are not yet measurable in this clone and are not reported.

## Sources (dated; reference date 2026-12-14)

Age classes per `tools/study_freshness_check.py:73-77` (read 2026-12-14): tool sources within 60 days of 2026-12-14; method sources within 2 years; proven math flagged and excluded.

| # | Source | Date | Tier | Used for |
|---|---|---|---|---|
| S1 | Brief of row `t_26121423270418cd67` (fill11 cycle461; wave-45 probe claimed27/todo17/blocked15; zero-open git12,13,14,15,16,23,24,25,40,47,49; doubles git1,2,3,4,8,9,10,19,21,27,34,42; blocked15/14-seat HELP originals; scoped landed >= 1881, 12 new since 23:12:50Z; hub LANDED window 23:17:13-45Z on git11,12,13,14,15,16,23,24,25,40,47,49, git11 still covered) | 2026-12-14 | B | Row set, probe mix, hub window |
| S2 | `git log --all` wave-45 train commits: 510e0d8 18:13:45-05:00 (git23), 82125c1 18:13:49 (git14), 7755b45 18:13:52 (git25), 43fccae 18:13:55 (git11), 666d5a3 18:13:58 (git13), 44bee34 18:14:04 (git40), 71abc32 18:14:08 (git24), ca43a47 18:14:15 (git12), 8a26d5f 18:14:21 (git49), b36861f 18:14:31 (git16), 973f009 18:14:44 (git15), 8c1347a 18:14:46 (git47); count in 18:13+18:14 minutes = 12; all ancestors of HEAD 67b8b52 (committer 19:08:21-05:00); each row id a unique `--grep` hit | 2026-12-14 | M | Landed stamps, per-row table, train span |
| S3 | Row-id decodes: t_261214182115983cf9 = 18:21:15Z; t_2612141843334fbcda = 18:43:33Z; t_261214184342966aea = 18:43:42Z; t_261214185631a6c92e = 18:56:31Z; t_2612141906501108b4 = 19:06:50Z; t_2612141941287a2a84 = 19:41:28Z; t_2612141941297fc0a5 = 19:41:29Z; t_261214194136f32f7f = 19:41:36Z; t_261214194137da0bae = 19:41:37Z; t_2612141951252bee66 = 19:51:25Z; t_261214204129ef27d0 = 20:41:29Z; t_26121422532797e30e = 22:53:27Z; t_26121423270418cd67 = 23:27:04Z | 2026-12-14 | D | Filed stamps, batches, E8 |
| S4 | `studies/git12-claimed-to-land-cycle-time-wave32-1214.md` (git12, 2026-12-14): n=8, ages 22.83-378.15 min, median 104.38, widest empty interval 194.78 min, batch spread <= 0.02 min; git17 filed 19:06:48Z, age 22.83 min — the wave-32 half of F3's deciding pair | 2026-12-14 | P | Method template, zone comparison, F3 pair |
| S5 | `studies/git11-claimed-to-land-cycle-time-wave16-1214.md` (git11, 2026-12-14): n=6, ages 22.68-255.03 min, zone 192.97 min, batch spread <= 0.12 min, 12.2x filing-hour disagreement, quantile method `statistics.quantiles(n=4)` exclusive | 2026-12-14 | P | Method template, clock test |
| S6 | `studies/git5-claimed-to-land-cycle-time-wave6-1214.md` (git5, 2026-12-14): n=13, ages 20.9-169.1 min, zone 85.8 min, 170-min re-route constant | 2026-12-14 | P | Comparison cohort, carried-constant test |
| S7 | `studies/git11-claimed-to-land-cycle-time-wave8-1214.md` (git11, 2026-12-14): n=8, ages 20.6-200.4 min, zone 87.0 min, 201-min threshold; commit->hub lag 136-212 s, hub window 12:15:54-12:16:44Z after commit window 12:13:12-38Z | 2026-12-14 | P | Comparison cohort, carried-constant test, hub-pattern precedent |
| S8 | `studies/git11-claimed-to-land-cycle-time-wave43-1214.md` (git11, 2026-12-14): wave-43 NO DATA at its freeze (no in-clone commits); wave-16/wave-8 commit-vs-hub windows quoted — the contrast case showing wave-45's commits are present where wave-43's were not | 2026-12-14 | P | Absence-precedent contrast, hub-pattern citation |
| S9 | `studies/git4-claim-to-landed-wave-1214.md:25-28,39-40` (git4, 2026-12-14): three-clock split; -05:00 committer-offset trap (5 h if unconverted) | 2026-12-14 | P | Time-field tiers, offset trap |
| S10 | `studies/git13-claim-latency-scoreband-1214.md:38,86,95` (git13, 2026-12-14): claim instant NIC; `notes_of` drops event `at`; first-claim reducer debt | 2026-12-14 | P | Claim-leg NIC boundary, rule 4 |
| S11 | `studies/git15-seat-claim-age-distribution-wave30-1214.md` (git15, 2026-12-14): commit->hub bracket [136, 212] s with prior points 139-181 s (wave 5), 159 s (wave 6), 175-188 s (wave 7) | 2026-12-14 | P | Lag bracket, E6 application |
| S12 | `studies/git23-verdict-wave7-ordering-1214.md:102,110` (2026-12-14): committer order never quoted as hub order; relay offset never a per-row clock | 2026-12-14 | P | Clock-pooling prohibition, E6 assumption flag |
| S13 | `studies/git46-wave5-seat-latency-1214.md:86-89,105` (git46, 2026-12-14): pass-plus-lag slow call; rejected age-orders-pass rule; wave-5 lag 139-181 s | 2026-12-14 | P | Lag anchor, pass mechanics |
| S14 | `studies/git29-fix-to-landed-wave20-1214.md:154` citing `studies/git23-verdict-wave7-ordering-1214.md` (2026-12-14): Spearman rho +0.101 filing vs land order (n=15), pass age-blindness | 2026-12-14 | P | F4 age-blind corroboration |
| S15 | `burst/supervisor.py:93-94,102-106` (re-read 2026-12-14): `notes_of` keeps `{by, note}`, drops event `at`; claim POST stamps nothing | 2026-12-14 | code | NIC boundary, rule 4 |
| S16 | `tests/test_git48_landed_seat_refill_lag_1214.py` (2026-12-14): tier-D decode wording, "first 12 digits of `t_…` are `YYMMDDHHMMSS` UTC" | 2026-12-14 | P | Decode method |
| S17 | `docs/MASTER_GOAL.md:3-5` (read 2026-12-14): the board's own goal | 2026-12-14 | B | Goal quote |

Dated sources inside their class: S1-S17, all dated 2026-12-14, inside the 60-day tool / 2-year method thresholds at the 2026-12-14 reference date. Proven math (flagged, not counted): ordinary median of stated n; exclusive quantiles (`statistics.quantiles(n=4)`); Spearman rho on stated ranks (+0.392, n=12); elapsed-time arithmetic against stated bounds; per-row ages 20.47/153.03/203.32/212.33/212.73/212.78/213.17/246.92/257.45/270.32/270.37/292.88 min; 272.42 = 292.88 - 20.47; 132.57 = 153.03 - 20.47; 50.28 = 203.32 - 153.03; 212.98 = 12 778.5 s / 60; 10.8x = 246.92 / 22.83; flow arithmetic (a stock changes only by entries minus exits).

## CHECK

Brief CHECK: `test -f studies/git12-claimed-to-land-cycle-time-wave45-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git12-claimed-to-land-cycle-time-wave45-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git12-claimed-to-land-cycle-time-wave45-1214.md --today 2026-12-14` (expect exit 0, no STALE line).

Scope: `git status --porcelain` shows only `studies/git12-claimed-to-land-cycle-time-wave45-1214.md` added (the pre-existing harness `opencode.json` edit is restored and never committed).

CHECK output (filled from this run):

- `test -f studies/git12-claimed-to-land-cycle-time-wave45-1214.md` → OK (file present).
- `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git12-claimed-to-land-cycle-time-wave45-1214.md` → `68` (>= 5 required).
- `python3 tools/study_freshness_check.py studies/git12-claimed-to-land-cycle-time-wave45-1214.md --today 2026-12-14` → exit 0: `studies/git12-claimed-to-land-cycle-time-wave45-1214.md: dated=35 oldest=2026-12-14 reference=2026-12-14`, no STALE line.
- `python3 -m pytest -q` → `5727 passed, 4 skipped, 409 xfailed in 138.17s (0:02:18)`, exit 0 (checker run, this row adds no code).
- `git status --porcelain` → `?? studies/git12-claimed-to-land-cycle-time-wave45-1214.md` only (the pre-existing harness `opencode.json` edit was restored and is never committed).

## FILES

studies/git12-claimed-to-land-cycle-time-wave45-1214.md (new, this file only)
