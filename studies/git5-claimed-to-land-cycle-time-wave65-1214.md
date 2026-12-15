# SL-GOAL study: git5 claimed-to-land cycle time wave-65 — 24 rows in a 59-second train, median filed->commit 76.35 min (n=24, 3/24 fast); seat git5 is the upper median row at 76.53 min, priced 107.57 -> 46.12 -> absent -> 76.53 min across waves 56/61/64/65 (fill24 cycle492)

Slug: `git5-claimed-to-land-cycle-time-wave65-1214` · Seat: git5 · Row: `t_261215045824b93daf` (SL-GOAL fill24 cycle492; filed 2026-12-15T04:58:24Z by row-id decode, tier D)

Study date: 2026-12-15.

FILES: studies/git5-claimed-to-land-cycle-time-wave65-1214.md (new, this file only)

Scope note: `opencode.json` carries a pre-existing unstaged harness edit in this worktree (present before this row's first edit, measured 2026-12-15). It is not row work and is never staged by this row; this file is committed by explicit path only.

## STUDY note (FIRST-GO, five parts, written before the first body line)

- **ASKS:** one dated-source study answering the fill24-cycle492 git5 allocation: claimed->land cycle time on the wave-65 cohort — the 24 seats emptied at probe (git2,3,5,6,11,12,13,14,15,16,17,18,20,23,24,26,30,41,44,45,46,47,49,50; 8 git landings at 2026-12-15T04:47:57-48:14Z, rest routing-out/lease-expiry, proofs PASS; at probe git claimed32/todo0/blocked15, doubles git1,4,7,8,9,10,19,21,27,34,40,42, scoped landed >=2100 with 8 new since 2026-12-15T04:47:54Z; blocked15 rows cite, do not edit). **Operational first-cohort slice, fixed here:** this is the no-suffix `wave65` read. The sibling reads git11 `wave65c` and git12 `wave65d` landed in-clone on 2026-12-15 (commits `4d0fe28`, `99ef8a4`) and are cited, never duplicated; the git6 `wave65b` read was absent in-clone at scan (measured 2026-12-15, unscanned scope below). Gap owned here: the git5-seat longitudinal chain across waves 56/61/64/65, the identity of the two median rows, and the sat-through trains this seat's wave-65 row passed before landing (DECIDED: primary = full train n=24; git5-seat chain and episode decomposition as named sensitivities).
- **BEST:** reuse-after-audit. This seat's wave-61 form owns the bound-not-point discipline, the A-E bins (A<20, B 20-60, C 60-120, D 120-200, E>=200 min), filing batches, widest-empty-interval read and carried-constant test (`studies/git5-claimed-to-land-cycle-time-wave61-1214.md`, 2026-12-15); the landed wave-65c/d siblings own the full train pricing (`studies/git11-claimed-to-land-cycle-time-wave65c-1214.md`, `studies/git12-claimed-to-land-cycle-time-wave65d-1214.md`, both 2026-12-15). Claim-at NIC is owned by `burst/supervisor.py:93-94,102-106` (re-read 2026-12-15). Gap owned here: no git5-seat wave-64/65 chain leg exists in-clone — wave-64 has no git5 row at all, and git5's wave-65 row is one of the two rows that form the train median.
- **DATA:** measured 2026-12-15 in this checkout, stdlib `datetime`/`statistics` only, no network. The 24 wave-65 carrier commits are the contiguous first-parent segment landing 2026-12-15T04:43:58-04:44:57Z (59 s span, tier C committer times converted from -05:00 to UTC), exactly the brief's 24 zero-open seats, one per seat, each subject carrying its row id (tier M via `git log --first-parent`, re-measured this run). Filing times are tier-D row-id decodes (`t_YYMMDDHHMMSS...` UTC). Hub facts (window 2026-12-15T04:47:57-48:14Z, 8 git landings, claimed32/todo0/blocked15, doubles and blocked seats as above) are brief-stated (tier B). Claim instants are NIC in this clone (`burst/supervisor.py:93-94` claim POST stamps nothing; `:102-106` `notes_of` keeps only `{by, note}` and drops the event `at`), so filed->commit is the measured upper bound on claim->commit, labelled as such everywhere.
- **PLAN:** (1) confirm slug free and brief CHECK red on the absent file; (2) fix the wave-65 cohort from the brief (primary = full train n=24 = zero-open set, exact seat match); (3) decode filings, compute filed->commit per row; (4) band A-E and <1h/1-4h/>4h, filing episodes, empty intervals; (5) git5-seat chain waves 56/61/64/65 and sat-through test; (6) carried-constant test (60/75/170/201); (7) commit->hub any-pairing bracket from the tier-B window; (8) ranked recipe with deciding numbers; (9) limits/unscanned scope; (10) checker sub-agent runs the brief CHECK + freshness + full suite; commit only this file by explicit path.
- **DONE-10/10:** file exists with question, method (row sets + time fields + bands), results tables (n + medians/rates/spreads/gaps), ranked recipe with deciding numbers, limits/unscanned scope; >= 5 dated citations (reference date 2026-12-15); brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5; `python3 tools/study_freshness_check.py` exits 0 with no STALE line; `git status --porcelain` shows only this file added (`opencode.json` harness edit never staged); full suite green with pass count on the RESULT line.

Stand-down: `studies/git5-claimed-to-land-cycle-time-wave65-1214.md` did not exist before this round (measured 2026-12-15), so no first-cohort wave-65 claimed-to-land predecessor exists in this clone to duplicate. This seat's prior files own waves 6/35/46/48/56/61 only.

## Question

The brief records that at probe 24 seats stood emptied — 8 git landings posted hub-side at 2026-12-15T04:47:57-48:14Z, the rest routing-out/lease-expiry (proofs PASS) — triggering this fill24 cycle492 refill; at probe the board read claimed32/todo0/blocked15 and the zero-open seats were exactly those 24. **Claim-to-landed** = claimed -> LANDED, the true cycle. Claim instants are hub-side and NIC in this clone, so this study measures **filed->commit** (tier D -> tier C), the measured upper bound on claim->commit, and brackets **filed->hub** (tier D -> tier B window) — not one mean. **What did the wave-65 rows' cycles actually measure (n + medians/rates), what is this seat's own row in that distribution and across the waves this seat has priced before, and what rule should a lead apply at the next pass?**

## The board's own goal (quoted, not rewritten by this file)

> "Done means: a new user, with only Python and git, points the kit at their own repository and their own agents, and a lead agent plans, hands out, checks and lands work without a person in the loop**, using only free infrastructure." — `docs/MASTER_GOAL.md:3-5`, read 2026-12-15.

## Prior work read (named, read 2026-12-15 before writing)

1. `studies/git11-claimed-to-land-cycle-time-wave65c-1214.md` (git11, 2026-12-15, landed commit `4d0fe28` committer 2026-12-15T05:29:35Z) — third-cohort sibling on this same train: n=24, median filed->commit 76.35 min, six filing episodes. Cited for shared train facts; not duplicated.
2. `studies/git12-claimed-to-land-cycle-time-wave65d-1214.md` (git12, 2026-12-15, landed commit `99ef8a4` committer 2026-12-15T05:29:48Z) — fourth-cohort sibling: filing-cycle decomposition, commit->hub bracket [180, 256] s, order-preserved filed->hub median bracket [80.12, 80.40] min. Cited for shared train facts; not duplicated.
3. `studies/git5-claimed-to-land-cycle-time-wave61-1214.md` (this seat, 2026-12-15) — direct predecessor: n=15 train 2026-12-15T03:13:53-03:14:20Z, median 46.13 min, seat git5 at 46.12 min (row `t_261215022746784fc2`, commit `1437729`), wave-56 leg 107.57 min quoted at `:156`.
4. `studies/git5-claimed-to-land-cycle-time-wave56-1214.md` (this seat, 2026-12-15) — wave-56 leg of the seat chain: seat git5 priced 107.57 min there (via item 3, `:156`).
5. `studies/git22-claimed-to-land-cycle-time-wave64-1214.md` (git22, 2026-12-15) — intervening train: n=25, median filed->commit 62.35 min (recomputed this run, Results/cross-wave). This seat has no row in that train (measured 2026-12-15).
6. `burst/supervisor.py:93-94,102-106` (read 2026-12-15) — claim POST stamps nothing; `notes_of` drops event `at`. Root cause of claim-instant NIC.

Falsifier owed by this file: the in-flight git6 `wave65b` read and any later wave-65 re-read must reproduce this file's per-row filed->commit ages (Results table) from the same tier-C/D fields; a mismatch on any row refutes the table, not the method.

## Evidence availability (measured 2026-12-15)

| # | Evidence | State |
|---|---|---|
| E1 | Per-row claim instants | NIC in-clone (`burst/supervisor.py:93-94,102-106`, item 6) |
| E2 | Brief probe facts (window, counts, seat lists) | tier B, brief-stated 2026-12-15 |
| E3 | Wave-65 train commits (24, seat + row id per subject) | tier M, `git log --first-parent`, 2026-12-15T04:43:58-04:44:57Z |
| E4 | Filing times | tier D, row-id decode `t_YYMMDDHHMMSS` UTC |
| E5 | Per-row filed->commit (this run) | tier D->C, n=24, median 76.35 min |
| E6 | Per-row hub seconds | NIC; only the 8-landing tier-B window 2026-12-15T04:47:57-48:14Z, seats unnamed |
| E7 | Git6 `wave65b` sibling | absent in-clone at scan 2026-12-15 (in flight or unscanned, Limits) |

## Method

- **Row sets:** brief zero-open seats (24, E2) matched seat-first against the first-parent train landing 2026-12-15T04:43:58-04:44:57Z (E3): exact set equality, one row per seat, n=24. Primary = full train. Sensitivities: fast-3 (<=60 min) / slow-21, six filing episodes, and this seat's own row.
- **Time fields:** filed = tier-D row-id decode; landed-commit = tier-C committer time (`-05:00` converted to UTC). Cycle = filed->commit per row, the measured upper bound on claim->commit (E1). Commit->hub leg bracketed any-pairing from the tier-B hub window (E6). No per-row hub point is quoted.
- **Bands (fixed before results, house bins):** A <20, B 20-60, C 60-120, D 120-200, E >=200 min; fast <=60 min; filing-age <1h / 1-4h / >4h. Quantiles: `statistics.quantiles(n=4, method='exclusive')`. Filing episodes: successive filings >300 s apart split episodes.
- **Censoring:** none on the primary set — all 24 train rows have both fields. Rows filed but not in the train are out of scope (not censored here).
- **Cross-wave comparators (this run, same fields):** wave-61 train 2026-12-15T03:13:53-03:14:20Z (n=15); wave-64 train 2026-12-15T04:29:44-04:30:56Z (n=25). Wave-56 leg quoted from item 4 via item 3 (tier B for this file).

## Results

### Per-row filed->commit (n=24, train 2026-12-15T04:43:58-04:44:57Z, this run)

| # | Seat | Row id | Filed (UTC) | Commit (UTC, short hash) | Filed->commit (min) | Band |
|---:|---|---|---|---|---:|---|
| 1 | git3 | t_2612150338485e8d3f | 2026-12-15 03:38:48 | 04:43:58Z, 68f3e75 | 65.17 | C |
| 2 | git6 | t_2612150327518a50ba | 2026-12-15 03:27:51 | 04:44:01Z, 29031a0 | 76.17 | C |
| 3 | git23 | t_261215024749956edf | 2026-12-15 02:47:49 | 04:44:03Z, 333dbb6 | 116.23 | C |
| 4 | git16 | t_26121503390149ad52 | 2026-12-15 03:39:01 | 04:44:05Z, 8614985 | 65.07 | C |
| 5 | git47 | t_261215030847b31b41 | 2026-12-15 03:08:47 | 04:44:07Z, 0305890 | 95.33 | C |
| 6 | git44 | t_261215030842ab1e08 | 2026-12-15 03:08:42 | 04:44:10Z, 9514807 | 95.47 | C |
| 7 | git46 | t_2612150308463c6a32 | 2026-12-15 03:08:46 | 04:44:13Z, d28875a | 95.45 | C |
| 8 | git14 | t_261215033858dfba68 | 2026-12-15 03:38:58 | 04:44:16Z, 3a1f630 | 65.30 | C |
| 9 | **git5** | **t_2612150327498fbf0d** | **2026-12-15 03:27:49** | **04:44:21Z, 824b8dd** | **76.53** | **C** |
| 10 | git2 | t_26121503384747d3c4 | 2026-12-15 03:38:47 | 04:44:24Z, 7e6a2b5 | 65.62 | C |
| 11 | git18 | t_261215035758d3373c | 2026-12-15 03:57:58 | 04:44:27Z, 4d25a69 | 46.48 | B |
| 12 | git26 | t_26121502475283a997 | 2026-12-15 02:47:52 | 04:44:30Z, c414a2f | 116.63 | C |
| 13 | git45 | t_261215030844124889 | 2026-12-15 03:08:44 | 04:44:32Z, 4603e5c | 95.80 | C |
| 14 | git50 | t_2612150308515f91fc | 2026-12-15 03:08:51 | 04:44:34Z, 238da3b | 95.72 | C |
| 15 | git30 | t_261215024757fa3e2b | 2026-12-15 02:47:57 | 04:44:36Z, 0ce167a | 116.65 | C |
| 16 | git20 | t_2612150358011d3f5c | 2026-12-15 03:58:01 | 04:44:38Z, 2610a9e | 46.62 | B |
| 17 | git13 | t_26121503385665da88 | 2026-12-15 03:38:56 | 04:44:40Z, 806bdc7 | 65.73 | C |
| 18 | git49 | t_26121503084989e397 | 2026-12-15 03:08:49 | 04:44:42Z, 9bc9d2f | 95.88 | C |
| 19 | git24 | t_261215025746462ff2 | 2026-12-15 02:57:46 | 04:44:44Z, 7cf8044 | 106.97 | C |
| 20 | git11 | t_26121503385379d4ae | 2026-12-15 03:38:53 | 04:44:46Z, d67c860 | 65.88 | C |
| 21 | git41 | t_2612150308386c9d3d | 2026-12-15 03:08:38 | 04:44:48Z, 6c8924f | 96.17 | C |
| 22 | git17 | t_261215035756b4514a | 2026-12-15 03:57:56 | 04:44:51Z, aab4168 | 46.92 | B |
| 23 | git12 | t_261215033855bd7c6c | 2026-12-15 03:38:55 | 04:44:53Z, e3ac96b | 65.97 | C |
| 24 | git15 | t_2612150339003d1a63 | 2026-12-15 03:39:00 | 04:44:57Z, ba43b44 | 65.95 | C |

Distribution (commit clock, this run): n=24, median **76.35 min**, mean 80.99 min, p25 65.38, p75 95.86, min 46.48 (git18), max 116.65 (git30), spread 70.17 min. Fast (<=60 min) 3/24 = 12.5%. Bands A/B/C/D/E = 0/3/21/0/0. Filing-age rates: <1h 3/24 (12.5%), 1-4h 21/24 (87.5%), >4h 0/24. This reproduces the landed siblings' headline pricing exactly (items 1-2, 2026-12-15) — the shared train arithmetic is not re-derived as a new finding here.

### The median rows are this seat's episode (git5 + git6, 2026-12-15)

Sorted ages put git6 (76.17) 12th and **git5 (76.53) 13th** of 24, so the train median 76.35 min is the mean of those two rows — both filed 2 s apart on 2026-12-15T03:27:49/51Z (cycle483 fill15 allocations, wave-61 carriers). Removing or re-timing this 2-row episode moves the median to the neighbouring episodes (65.97 below, 95.33 above): the median prices *which pass drained the train*, not a fleet-wide cycle. Git5's own row committed 9th of 24 (04:44:21Z, `824b8dd`).

### Filing episodes (300 s split, this run)

| Episode start (UTC, 2026-12-15) | n | Seats | Median (min) | Within-spread (min) |
|---|---:|---|---:|---:|
| 02:47:49 | 3 | git23, git26, git30 | 116.63 | 0.42 |
| 02:57:46 | 1 | git24 | 106.97 | 0.00 |
| 03:08:38 | 7 | git41, git44, git45, git46, git47, git49, git50 | 95.72 | 0.83 |
| **03:27:49** | **2** | **git5, git6** | **76.35** | **0.37** |
| 03:38:47 | 8 | git2, git3, git11, git12, git13, git14, git15, git16 | 65.67 | 0.90 |
| 03:57:56 | 3 | git17, git18, git20 | 46.62 | 0.43 |

Every episode spread <=0.90 min against a 70.17-min total spread: inside one pass, age is the filing stamp re-expressed (the bound is the 59 s train width plus each episode's filing window). Episode end->start filing silences: 589 s, 652 s, **1138 s** (03:08:51->03:27:49Z), 656 s, **1135 s** (03:39:01->03:57:56Z) on 2026-12-15.

### Empty intervals (sorted ages, this run)

Widest gaps: **18.80 min** (76.53 -> 95.33) and **18.15 min** (46.92 -> 65.07), then 10.80 min (96.17 -> 106.97). The first two mirror the two longest filing silences above (1138 s = 18.97 min, 1135 s = 18.92 min, each minus the <=59 s train-width slop). Both gaps sit exactly on episode boundaries, so neither is adopted as a capacity zone: the house adoption test (>=2 fast rows inside the zone + a second pass + not a filing gap) fails on the filing-gap leg for both. The 10.80-min gap is the single-row episode boundary (git24 alone at 106.97).

### Sat-through trains for this seat's row (this run)

Git5's wave-65 row `t_2612150327498fbf0d` occurs exactly once in the first-parent log (its landing commit `824b8dd`, committer 2026-12-14T23:44:21-05:00 = 2026-12-15T04:44:21Z, measured 2026-12-15). Between its filing (2026-12-15T03:27:49Z) and its landing, three multi-row landing clusters closed without it: 03:28:55-03:30:06Z (n=15, opened 66 s after filing), 03:43:52-03:44:05Z (n=7), and 04:29:44-04:30:56Z (n=25, the wave-64 train). At the first of those opens its board age was 66 s; it landed at 76.53 min. No age or filing rule at those probes separates it from the rows that did land — the pass that took it was 2026-12-15T04:43:58Z, the first train after the wave-64 cluster to include its episode.

### Cross-wave comparators (this run, same tier-D->C fields)

| Train (UTC, 2026-12-15) | n | Median (min) | Mean (min) | Min-max (min) | Fast <=60 | Seat git5 row |
|---|---:|---:|---:|---|---:|---|
| Wave-61, 03:13:53-03:14:20 | 15 | 46.13 | 42.98 | 36.20-46.38 | 15/15 | 46.12 (t_261215022746784fc2, 1437729) |
| Wave-64, 04:29:44-04:30:56 | 25 | 62.35 | 67.76 | 32.22-110.08 | 5/25 | absent (no git5 commit in window) |
| **Wave-65, 04:43:58-04:44:57** | **24** | **76.35** | **80.99** | **46.48-116.65** | **3/24** | **76.53 (t_2612150327498fbf0d, 824b8dd)** |

Seat git5 longitudinal chain: wave-56 **107.57** (item 4 via item 3, 2026-12-15) -> wave-61 **46.12** (-61.45) -> wave-64 **absent** (row filed 03:27:49Z sat through the 04:29:44Z train) -> wave-65 **76.53** (+30.41 vs wave-61). One seat, four readings, 61.45-min swing down and 30.41-min swing up: the seat carries no portable cycle; the pass that drains its episode does.

### Carried constants (this run)

| Constant (min) | Fires >= (of 24) | Reading |
|---:|---:|---|
| 60 | 21/24 | every non-fast row that landed in this train anyway |
| 75 | 13/24 | episodes 02:47/02:57/03:08 plus this seat's episode (13 rows) |
| 170 | 0/24 | max age 116.65 is 53.35 min below |
| 201 | 0/24 | max age 116.65 is 84.35 min below |

Re-routing at the 60- or 75-min constant would have pulled 21/24 (resp. 13/24) of a cohort that all landed within the same 59 s train on 2026-12-15. A constant fitted just above this train's max (>116.65) fires 0/24 here by construction and is refuted next wave by construction too (sibling item 2, 2026-12-15).

### Commit->hub leg (tier B/C bracket, this run)

Any-pairing bracket from train (2026-12-15T04:43:58-04:44:57Z) to hub window (2026-12-15T04:47:57-48:14Z): **[180, 256] s** (180 = latest commit to earliest hub posting; 256 = earliest commit to latest; width 76 s = 59 s train + 17 s hub window). Filed->hub median any-pairing bracket: [79.35, 80.62] min (76.35 + [3.00, 4.27]). The order-preserved pairing in sibling item 2 (2026-12-15) brackets it tighter at [80.12, 80.40] min; both readings keep the fast count at 3/24. Hub-clock bands bracket between commit bands 0/3/21/0/0 and 0/3/18/3/0 (the three 02:47-episode rows cross the 120-min C/D edge on the hub clock). Per-row hub lags and the identity of the 8 hub-window landings are NIC (E6) — the 24-row hub median is a bracket, never a point.

### Pass order (this run)

Spearman rho between filing order (oldest first) and commit order = **+0.181** (n=24), reproducing sibling item 2 (2026-12-15). Oldest-filed git23 commits 3rd; youngest-filed git20 commits 16th; this seat's row commits 9th. No ordering rule is claimed from one train (mechanism unscanned, Limits).

## Findings

- **F1. Wave-65 is a 24-row backlog drain, not a burst:** one 59 s train (2026-12-15T04:43:58-04:44:57Z) absorbed a 70.17-min board-age spread across six filing episodes filed 2026-12-15T02:47:49-03:58:01Z; every episode spread <=0.90 min. Median 76.35 min, fast 3/24 (12.5%), bands 0/3/21/0/0 on the commit clock.
- **F2. The median is this seat's episode:** the two middle rows are git6 (76.17) and git5 (76.53), filed 2 s apart at 2026-12-15T03:27:49/51Z. The train median prices the 03:27 episode's position between the 03:08 and 03:38 episodes, not a per-seat cycle.
- **F3. Seat git5 has no portable cycle:** 107.57 (wave-56) -> 46.12 (wave-61) -> absent (wave-64) -> 76.53 (wave-65) min, all tier-D->C except the wave-56 leg (item 4). The classifying variable is board age at the pass (which trains the row sat through), never seat identity.
- **F4. The empty intervals are filing silences:** widest gaps 18.80 and 18.15 min mirror measured silences of 1138 s and 1135 s on 2026-12-15 and sit on episode boundaries; neither passes the zone-adoption test.
- **F5. Carried constants mislead on a drain train:** 60 fires 21/24 and 75 fires 13/24 on rows that all landed together; 170/201 fire 0/24 with >=53.35 min margin. No constant survives in either direction.
- **F6. The claim leg stays NIC:** claim instants are dropped at `burst/supervisor.py:102-106` (read 2026-12-15), so every cycle here is a filed->commit bound; the commit->hub leg is bracketed [180, 256] s, never a per-row point.

## Ranked recipe: pricing a wave row's cycle and calling it slow (first = do first)

| # | Rule | Deciding numbers (this file, 2026-12-15) |
|---:|---|---|
| 1 | **Price by filing episode / board age at the pass, never by seat.** Quote the episode median and the pass time; a seat's last cycle is not its next cycle. | Within-episode spread <=0.90 min vs 70.17-min total; git5 chain 107.57 -> 46.12 -> absent -> 76.53 min (F1-F3) |
| 2 | **Never re-route on the 60/75-min constants during a drain.** If a whole train lands in one pass, ages at that pass are composition, not slowness. | 21/24 >=60 and 13/24 >=75 all landed in the same 59 s train (F5) |
| 3 | **Read an empty interval as a filing silence until >=2 fast rows + a second pass say otherwise.** Check the silence in seconds before naming a zone. | Widest gaps 18.80/18.15 min = silences 1138/1135 s on episode boundaries (F4) |
| 4 | **Export `claimed_at` per row so claim->commit becomes measurable.** Until then quote filed->commit as a bound and filed->hub as a bracket only. | Claim POST/notes drop `at` (`burst/supervisor.py:93-94,102-106`); hub leg bracketed [180, 256] s, per-row hub NIC (F6) |

Winner: rule 1. Measurable check: at the next wave's pass, recompute per-episode medians from tier-D->C fields — if any episode spread exceeds the train width + its filing window by >1 min, rule 1 fails and episode pricing is dropped. Falsifier for rule 4: publish per-row `claimed_at` for one full train; if claim->commit medians differ from the filed->commit bound by more than the train width, every bound quoted here understates the claim leg by that amount and must be re-issued.

## Limits / unscanned scope (stated honestly)

- Claim instants and per-row hub seconds are NIC in this clone (E1, E6); all cycles are filed->commit bounds (tier D->C) and the hub leg is a bracket (tier B->C). True claimed->LANDED points do not exist in-repo.
- The tier-B hub window counts 8 landings with seats unnamed; which of the 24 train rows posted in that window is NIC, so no 24-row hub point estimate is claimed.
- The git6 `wave65b` sibling was absent in-clone at scan (2026-12-15, E7); whether it landed after scan is unscanned here. The wave-56 leg of the seat chain is quoted from item 3/item 4 (tier B for this file), not recomputed.
- Mechanism of commit/hub ordering inside the 59 s train is unscanned; rho +0.181 is descriptive only (n=24).
- Cross-wave trains were priced by clock window on first-parent commits (2026-12-15); seats/counts not in those windows are out of scope, and no fleet-wide claim beyond these three trains (n=15/25/24) is made.
- `opencode.json` harness edit and all other seats' rows (blocked15, doubles) are cited from the brief only, never edited or re-priced here.

## Sources (dated; reference date 2026-12-15)

| # | Source | Date |
|---|---|---|
| S1 | This run: `git log --first-parent` wave-65 train, 24 commits 2026-12-15T04:43:58-04:44:57Z, row-id decodes and `statistics` (per-row table) | 2026-12-15 |
| S2 | Brief (fill24 cycle492): hub window 2026-12-15T04:47:57-48:14Z, claimed32/todo0/blocked15, 24 zero-open seats, scoped landed >=2100 | 2026-12-15 |
| S3 | `studies/git11-claimed-to-land-cycle-time-wave65c-1214.md` (landed commit 4d0fe28, 2026-12-15T05:29:35Z) | 2026-12-15 |
| S4 | `studies/git12-claimed-to-land-cycle-time-wave65d-1214.md` (landed commit 99ef8a4, 2026-12-15T05:29:48Z) | 2026-12-15 |
| S5 | `studies/git5-claimed-to-land-cycle-time-wave61-1214.md` (wave-61 train 2026-12-15T03:13:53-03:14:20Z; seat git5 46.12 min; wave-56 leg 107.57 min at :156) | 2026-12-15 |
| S6 | `studies/git5-claimed-to-land-cycle-time-wave56-1214.md` (seat git5 wave-56 leg 107.57 min) | 2026-12-15 |
| S7 | `studies/git22-claimed-to-land-cycle-time-wave64-1214.md` (wave-64 train; median 62.35 min recomputed this run from tier-C/D fields) | 2026-12-15 |
| S8 | `burst/supervisor.py:93-94,102-106` (claim POST stamps nothing; `notes_of` drops event `at`) | 2026-12-15 |
| S9 | `docs/MASTER_GOAL.md:3-5` (board goal quoted in Question) | 2026-12-15 |
| S10 | Git5 wave-65 carrier commit 824b8dd, committer 2026-12-14T23:44:21-05:00 (2026-12-15T04:44:21Z), single occurrence of row t_2612150327498fbf0d in first-parent log | 2026-12-15 |
| S11 | Intervening landing clusters 2026-12-15T03:28:55-03:30:06Z (n=15), 03:43:52-03:44:05Z (n=7), 04:29:44-04:30:56Z (n=25), first-parent log this run | 2026-12-15 |

## CHECK

`test -f studies/git5-claimed-to-land-cycle-time-wave65-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git5-claimed-to-land-cycle-time-wave65-1214.md) -ge 5 && python3 -m pytest -q`

## FILES

- studies/git5-claimed-to-land-cycle-time-wave65-1214.md (new, only changed file)
