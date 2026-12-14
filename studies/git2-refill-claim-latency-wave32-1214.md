# SL-GOAL study: wave-32 refill claim latency — the wave-32 train is 8 carried rows, 0/8 same-cycle; refill latency is pickup (−22.02 + 20.33 × idx, R2 = 0.9892, n = 8), and the three HELP-blocked seats carry a +11.6 min residual above the line (git2, fill8 cycle439)

Slug: `git2-refill-claim-latency-wave32-1214`. Seat: git2. Row: `t_26121419412680cdec`. Cycle: 439 fill8. Study date: 2026-12-14.
Freeze: 2026-12-14T20:41:04Z — the newest commit in `git log --all` when this file's numbers were read (`git1: double-landing wave29 rework paths and recovery cycle times (fill6-cycle435)`). The fleet is live; every later commit is context, never re-read into a table below.

FILES: studies/git2-refill-claim-latency-wave32-1214.md (new, this file only)

## STUDY note (FIRST-GO, written before the first edit on this row)

The kit preamble names `tools/test_study_door.py` as this note's check; `find . -name "*study_door*"` returns nothing in this checkout (measured 2026-12-14 before the first edit), so per in-tree precedent (`studies/git2-refill-claim-latency-wave6-1214.md:9-11`) the note ships inside the deliverable:

- **ASKS**: refill claim latency on wave-32 — for the 8 rows that landed git at 2026-12-14T19:29:15-38Z and emptied the 8 seats this row's batch refills (git2,12,14,17,19,32,47,49), how long from a row's filing (tier D row-id decode) to its landing (tier M commit), split by carried vs fresh and by whether the seat holds a HELP-blocked original; whether the wave-32 batch's own refill rows are landing inside the pickup law; and which rule cuts the latency. Deliverable is one new file `studies/git2-refill-claim-latency-wave32-1214.md`; no engine/bot code, no other study touched.
- **BEST**: reuse-after-audit, then measure the new wave. The filed→landed form, the refill/carried split and the tier discipline are owned by `studies/git2-refill-claim-latency-wave6-1214.md` (2026-12-14, this seat's wave-6 row); the pickup-index law `lag = −14.35 + 15.69 × idx`, R2 = 0.989 (n = 58) and the fill23 alarm by `studies/git42-refill-claim-latency-wave7-1214.md` (2026-12-14); the wave-30 probe, the commit→hub bracket [136, 212] s and the wave-numbering key by `studies/git15-seat-claim-age-distribution-wave30-1214.md` (2026-12-14); the tier-D decode by `tests/test_git48_landed_seat_refill_lag_1214.py` (2026-12-14). Gaps only this file fills: (1) no wave-32 cohort file exists; (2) the wave-32 train is the first measured wave with **zero** same-cycle refills among its landings; (3) the blocked-HELP-original seats' pickup residual has never been measured; (4) the fill batch's emptying attribution (routing-out/lease-expiry, brief-stated) has never been read against the measured landing train.
- **DATA**: measured 2026-12-14 in this checkout from `git log --all` (committer stamps → UTC, tier M) and row-id decodes `t_YYMMDDHHMMSS` = filed second UTC (tier D). Hub facts (wave-32 probe counts claimed16/todo30/blocked15, zero-open git2,12,14,17,19,32,47,49, doubles, blocked15/14-seat HELP originals, scoped landed ≥ 1815, emptying attribution) are brief-stated (tier B). Per-row `claimed_at`, SEEN and READY note instants are not in this clone (`burst/supervisor.py:102-106` drops the note event `at`; the claim POST at :93-94 stamps nothing), so claim latency is censored at filing and filed→landed is its upper bound. BASE = 04433be (`Feed:` at 2026-12-14T19:38:32Z, the merge-base of this branch and main).
- **PLAN**: (1) read the prior work named below; (2) define the wave-32 landing cohort, its time fields and bands; (3) measure filed→landed for the 8 cohort rows, split carried/fresh and blocked/clean; (4) refit the pickup-index law on the cohort and check it against the pooled fill-row set; (5) read the fill8-cycle439 batch against the same law at the freeze; (6) name the winning rule with deciding numbers; (7) state limits/unscanned scope; (8) checker runs the brief CHECK, the freshness tool and the full suite.
- **DONE-10/10**: file exists; ≥5 dated citations; results tables with n + medians/rates and a regression with its R2; ranked recipe with named winner and deciding numbers; limits/unscanned stated; `git status` shows only this file; full suite green.

## Question

At the wave-32 probe (2026-12-14, brief-stated: claimed16/todo30/blocked15, zero-open git2,12,14,17,19,32,47,49) the engine filed fill8-cycle439, one replacement row per emptied seat, this row among them. **Refill claim latency** for a row = filed (tier D) → landed (tier M), the upper bound on claim latency because a row cannot land before it is claimed. This study measures, on the wave-32 cohort — the 8 rows that landed git 2026-12-14T19:29:15-38Z and emptied the refilled seats:

1. the filed→landed distribution of the 8 wave-32 landings (median, range, sum seat-minutes) and its carried/fresh split;
2. whether the wave-32 train carried any same-cycle refill at all, and what the landed rows were (the drain composition);
3. whether the wave-32 landings reproduce the pickup-index law measured on wave-7 (`lag = −14.35 + 15.69 × pickup_idx`, R2 = 0.989, n = 58, 2026-12-14) and whether the blocked-HELP-original seats sit above it;
4. the state of the fill8-cycle439 batch itself against the same law at the freeze;
5. which rule cuts the latency, with the deciding numbers.

Claim time itself is hub data (NIC); filed→landed is the measurable upper bound and is never pooled with a hub clock.

## Prior work read (named, read 2026-12-14 before writing)

1. `studies/git2-refill-claim-latency-wave6-1214.md` (cycle394, 2026-12-14) — this seat's wave-6 row: refill median 1 484 s (24.7 min, n=5) vs stale 6 675 s (111.3 min, n=8), ratio 4.5x; filed→landed as the upper bound; probe→filing 27 s (n=1, 2026-12-14T10:22:25Z). Reused as the direct precedent: same metric, same tier discipline, next cohort.
2. `studies/git42-refill-claim-latency-wave7-1214.md` (cycle396, 2026-12-14) — pooled OLS `lag (min) = −14.35 + 15.69 × pickup_idx`, R2 = 0.989 over n = 58 refill rows across six fill batches; median train gap 14.98 min (n=22); the fill23 alarm (9 landed at idx 13-20, median 239.70 min; 6/15 unlanded ≥ 342 min at the 2026-12-14T18:06:54Z freeze); the pickup-guaranteed-refill winner. Reused as the law under test and the alarm baseline.
3. `studies/git15-seat-claim-age-distribution-wave30-1214.md` (cycle436, 2026-12-14) — the wave-30 probe 2026-12-14T19:01:43-19:02:03Z, claimed21/todo25/blocked14, zero-open git15,16,17,23,26,33,36; the proof that the wave-30 landing train is the 18:58:45-59:07Z commit cluster (its seats match the probe's zero-open list exactly); the commit→hub-land bracket [136, 212] s (wave 8) with prior points 139-181 s (wave 5) and 159 s (wave 6, git2). Reused as the wave-numbering key, the hub-lag bracket and the probe-mix comparison.
4. `studies/git23-verdict-wave7-ordering-1214.md:102,110` (2026-12-14) — the measured committer window vs the relayed hub window and the standing rule that committer order is never quoted as hub order; the 175-188 s commit→hub delay is a relay offset, never a per-row clock. Reused for the window-alignment prohibition.
5. `studies/git30-fix-landed-recovery-wave7-1214.md:142` (2026-12-14) — the independent cross-check form (wave-7 all-15 filed→squash median 1 451 s reproduced from raw commits). Reused as the cross-check precedent.
6. `tests/test_git48_landed_seat_refill_lag_1214.py:222-223,312,328,386-387` (2026-12-14) — the tier-D decode wording ("first 12 digits of `t_…` are `YYMMDDHHMMSS` UTC"); probe→filing 83 s (cycle372) and 46 s (cycle382); `Feed:` gaps median 1 795.5 s (n=8). Reused for the decode method and the filing-leg precedents.
7. `burst/supervisor.py:93-94,102-106` (re-read 2026-12-14) — `notes_of` keeps only `{by, note}` and drops the event `at`; the claim path is a bare POST with no client-side timestamp. Reused as the NIC boundary for every claim/SEEN/READY instant.
8. `studies/zero-seat-recovery-1210.md:263-273` (2026-12-12) — event-triggered census-before-file scored 4.70 vs periodic fill 3.95; zero spells 1 143.1-1 168.4 min. Reused as the recipe-rubric precedent and the cost-of-waiting bound.

## Method

Tiers: **M** = measured in git this run (committer stamps → UTC); **D** = row-id decode (first 12 digits of `t_…` are `YYMMDDHHMMSS` UTC, the filing second); **B** = brief/hub-stated, not re-measurable in clone; **NIC** = not in clone.

- **Row set (wave-32 cohort, n=8):** the 8 seat commits in the single train 2026-12-14T19:29:15-38Z (span 23 s), seats git2,12,14,17,19,32,47,49 — exactly the brief's zero-open list (tier B), which is the wave-numbering key: the wave-30 zero-open list matches the 18:58:45-59:07Z train the same way (`studies/git15-seat-claim-age-distribution-wave30-1214.md`, 2026-12-14), and the evening trains run at the measured 15.0-min cadence (R4). All 8 commits are ancestors of BASE 04433be (verified per-sha this run).
- **Filed stamps (tier D):** row-id decode per row, listed in R1.
- **Landed stamps (tier M):** committer date → UTC per commit, listed in R1.
- **Metric:** refill claim latency = landed (M) − filed (D), seconds and minutes per row; reported as an upper bound on claim latency because claim ∈ [filed, landed] by construction.
- **Bands:** fresh = filed→landed ≤ 6 000 s (100 min); carried = > 6 000 s. Fast = ≤ 1 800 s (30 min), the wave-6/7 fast-leg definition.
- **Blocked cross-cut:** a seat is *blocked-original* if the brief's blocked list (HELP originals, tier B) names it: git2, git14, git19 of the 8. The originals are cited, never re-judged.
- **Pickup index (proxy):** for a row, the number of landing-train starts s with filed ≤ s ≤ landed, where a train is a cluster of seat commits separated by > 300 s (git42's definition, kept identical for comparability).
- **Pooled fill-row set (n=191):** every commit on 2026-12-14 whose subject carries `[fill<k>-cycle<c>]` — every engine fill-batch row that landed today (cycles 354-438). Each row contributes (pickup index, lag).
- **Statistics:** median (linear interpolation for even n), min/max, sum seat-minutes (Σ lag / 60), rates, and ordinary least squares of lag on pickup index with its R2, all computed this run with stdlib arithmetic.
- **Freeze:** 2026-12-14T20:41:04Z (newest commit in `git log --all` when the numbers were read). Rows without a commit by the freeze are censored lower bounds, never points.

## Results

### R1 — Wave-32 filed→landed distribution (n=8, tier D→M)

| Seat / row | Batch / class | Filed (D) | Landed (M) | Lag (s) | Lag (min) | Pickup idx | HELP original |
|---|---|---|---|---:|---:|---:|---|
| git17 t_2612141906481ea685 | fill7-cycle436 refill (wave-30 seats) | 2026-12-14T19:06:48Z | 2026-12-14T19:29:38Z | 1 370 | 22.83 | 2 | no |
| git12 t_261214183943cd4db4 | SL-PLAN round 53 (areas I) | 2026-12-14T18:39:43Z | 2026-12-14T19:29:36Z | 2 993 | 49.88 | 4 | no |
| git49 t_261214182124cd53b3 | fill8-cycle432 refill (wave-27 seats) | 2026-12-14T18:21:24Z | 2026-12-14T19:29:30Z | 4 086 | 68.10 | 5 | no |
| git32 t_26121418211880e316 | fill8-cycle432 refill (wave-27 seats) | 2026-12-14T18:21:18Z | 2026-12-14T19:29:25Z | 4 087 | 68.12 | 5 | no |
| git2 t_261214170843dcea1f | SL-E kit row (E-c6) | 2026-12-14T17:08:43Z | 2026-12-14T19:29:22Z | 8 439 | 140.65 | 7 | **yes** |
| git19 t_261214163548ea22b9 | fill3-cycle422 refill (wave-23 seats) | 2026-12-14T16:35:48Z | 2026-12-14T19:29:15Z | 10 407 | 173.45 | 9 | **yes** |
| git14 t_261214162558ea47de | fill4-cycle421 refill (wave-22 seats) | 2026-12-14T16:25:58Z | 2026-12-14T19:29:20Z | 11 002 | 183.37 | 10 | **yes** |
| git47 t_2612141311192848cc | fill3-cycle402 refill (wave-11 seats) | 2026-12-14T13:11:19Z | 2026-12-14T19:29:28Z | 22 689 | 378.15 | 20 | no |
| **All (n=8)** | — | — | — | **median 6 263 = 104.38 min** | min 1 370, max 22 689 | median 6 | 3 yes / 5 no |

Sum 65 073 s = 1 084.5 seat-min. Six of the eight landings are themselves engine fill-batch refills for **older** waves (11, 22, 23, 27, 30); the other two are an SL-PLAN row and an SL-E kit row. The freshest row was filed 19:06:48Z — 23 min before its landing, and *before* wave-31 emptied (19:16:42-17:58Z by the hub-lag bracket, R4). **Wave-32 is a drain wave: 0/8 landings is a same-cycle refill.**

### R2 — Subset splits (tier D→M)

| Subset | n | Seats | min (s) | median (s / min) | max (s) | Sum seat-min | Fast (≤30 min) |
|---|---:|---|---:|---:|---:|---:|---:|
| Fresh (≤6 000 s) | 4 | git17,12,49,32 | 1 370 | **3 540 / 58.99** | 4 087 | 208.9 | 1/4 |
| Carried (>6 000 s) | 4 | git2,19,14,47 | 8 439 | **10 704 / 178.41** | 22 689 | 875.6 | 0/4 |
| **All wave-32** | **8** | — | 1 370 | **6 263 / 104.38** | 22 689 | 1 084.5 | 1/8 (12.5%) |
| Blocked-original seats | 3 | git2,14,19 | 8 439 | **10 407 / 173.45** | 11 002 | 594.1 | 0/3 |
| Clean seats | 5 | git12,17,32,47,49 | 1 370 | **4 086 / 68.10** | 22 689 | 490.4 | 1/5 |
| Fill-batch refill rows in cohort | 6 | git17,49,32,19,14,47 | 1 370 | **7 247 / 120.78** | 22 689 | 951.5 | 1/6 |
| Kit/plan rows | 2 | git12 (SL-PLAN), git2 (SL-E) | 2 993 | **5 716 / 95.27** | 8 439 | 190.5 | 0/2 |

Deciding ratios: carried/fresh = 10 704 / 3 540 = **3.02x**; blocked-original/clean = 10 407 / 4 086 = **2.55x**. The four carried rows hold 875.6 of the cohort's 1 084.5 seat-minutes (**80.7%**), so the all-8 median (104.38 min) is a blend of two populations — re-baseline per subset (`studies/git2-refill-claim-latency-wave6-1214.md` F3, 2026-12-14).

### R3 — Refill latency is a linear function of trains survived (cohort n=8, tier D→M)

| Pickup idx | n | Seat | Measured lag (min) | Fitted (min) | Residual (min) |
|---:|---:|---|---:|---:|---:|
| 2 | 1 | git17 | 22.83 | 18.65 | +4.18 |
| 4 | 1 | git12 | 49.88 | 59.32 | −9.43 |
| 5 | 2 | git49, git32 | 68.10, 68.12 | 79.65 | −11.55, −11.53 |
| 7 | 1 | git2 | 140.65 | 120.32 | **+20.33** |
| 9 | 1 | git19 | 173.45 | 160.99 | **+12.46** |
| 10 | 1 | git14 | 183.37 | 181.32 | +2.05 |
| 20 | 1 | git47 | 378.15 | 384.66 | −6.51 |

Ordinary least squares over all 8 rows: **lag (min) = −22.02 + 20.33 × pickup_idx, R2 = 0.9892**. The slope is one train period and the fit reproduces, on the wave-32 cohort alone, the three in-tree references:

| Fit | Slope (min/train) | Intercept | R2 | n |
|---|---:|---:|---:|---:|
| This study, wave-32 cohort (2026-12-14) | 20.33 | −22.02 | 0.9892 | 8 |
| git42 pooled (2026-12-14) | 15.69 | −14.35 | 0.989 | 58 |
| This run, fill rows landed ≥ 18:00Z | 19.82 | −0.95 | 0.9749 | 54 |
| This run, all fill rows landed 2026-12-14 | 16.67 | 13.17 | 0.7698 | 191 |

Residual structure by the blocked cross-cut: the three blocked-original seats (git2, git14, git19) sit **above** the line at +20.33 / +2.05 / +12.46 min (mean **+11.61**), the five clean seats at or below it (mean **−7.17**). Gap between the means: **18.78 min** (n=3 vs n=5 — descriptive, not load-bearing). Every extra train survived costs one train period; the median measured gap between landing trains today is 15.0 min (n=26, R4).

### R4 — Cadence and pipeline legs (tier M, measured this run)

| Measure | Value | n |
|---|---|---:|
| Landing trains since 12:00Z (seat commits, >300 s gaps) | 27 trains | — |
| Median gap between train starts | 15.0 min (range 14.2-15.5 in the evening run; 45.1 / 59.8-min gaps midday) | 26 gaps |
| Wave-30 train start 18:58:45Z → wave-31 19:14:05Z | 15.33 min | 1 |
| Wave-31 19:14:05Z → wave-32 first landing 19:29:15Z | 15.17 min | 1 |
| Wave-32 train span (8 seats) | 23 s (19:29:15-38Z) | 1 |
| Last wave-32 landing → BASE 04433be (19:38:32Z) | 8.9 min | 1 |
| Last wave-32 landing → fill8 filing 19:41:26Z | 11.8 min (712 s) | 1 |
| Commit→hub-land bracket (prior waves) | [136, 212] s (wave 8); 139-181 s (wave 5); 159 s (wave 6 git2); 175-188 s (wave 7) | 4 waves |

Hub-lag bracket applied to wave-32: the 8 hub flips complete by 19:33:10Z at the latest (19:29:38Z + 212 s), so the probe ∈ [19:33:10Z, 19:41:26Z] and **probe→filing ∈ [0, 496] s** (up to 595 s if the probe read seats as each flipped from 19:31:31Z). The probe clock itself is NIC — the brief gives counts, not instants.
Probe→filing precedents (tier B probe window → tier D decode): 27 s (cycle392, git2's wave-6 row), 83 s (cycle372), 46 s (cycle382), **282-290 s (cycle436, n=4: rows t_26121419064576373e/465fe7f1/481ea685/53ed1e84)**.

### R5 — The fill8-cycle439 batch at the freeze 2026-12-14T20:41:04Z (tier D + tier M)

| Item | Value | Tier |
|---|---|---|
| Seats refilled (brief) | git2,12,14,17,19,32,47,49 (n=8) | B |
| This row's filing | t_26121419412680cdec → 2026-12-14T19:41:26Z | D |
| Sibling row ids / filed stamps | not in the brief, not in this clone (hub-side) | NIC |
| fill8-cycle439 commits in `git log --all` at the freeze | **0** (no cycle439 fill row has landed) | M |
| Sibling rows' state at the freeze | censored ≥ 59.6 min (3 578 s); 4 trains survived (19:43:30, 19:58:27, 20:13:30, 20:28:49) → pickup idx ≥ 5 | M |
| Projection for the siblings at idx 5 | 64.1 min (git42 fit) / 79.6 (cohort fit) / 98.2 (recent fit) → landing ~20:45-21:20Z | derived |
| Alarm contrast | fill23 (wave-7 refills): 6/15 unlanded ≥ 342 min at idx 13-20 at its freeze; fill8's 7/8 are unlanded at 59.6 min, idx ≥ 5 — late vs the 22.8-24-min fast leg, 4-6x inside the alarm | 2026-12-14 |

One-train budget reading: the wave-7 winner escalates a refill row that survives its first train; priced at the measured cadence, a refill row past ~24 min (the idx-2 lag) has spent its budget. All 7 sibling rows crossed ~24 min at ~20:05Z at the latest.

### R6 — Pooled fill-row context (n=191 landed 2026-12-14, tier D→M, measured this run)

Every commit today whose subject carries `[fill<k>-cycle<c>]` is an engine fill-batch row; n = 191 landed across 53 batches (cycles 354-438). Per-idx median lag:

| Pickup idx | n | Median lag (min) | min-max (min) |
|---:|---:|---:|---|
| 1 | 15 | 121.85 | 25.08-271.33 |
| 2 | 20 | 23.84 | 20.93-145.87 |
| 3 | 12 | 38.78 | 36.62-150.95 |
| 4 | 17 | 53.28 | 50.92-97.75 |
| 5 | 12 | 68.46 | 60.52-113.33 |
| 6 | 20 | 80.12 | 74.12-123.18 |
| 7 | 9 | 97.55 | 83.95-157.88 |
| 10 | 9 | 165.73 | 142.35-230.93 |
| 20 | 4 | 381.13 | 345.25-390.65 |

Batch-level reads: fill8-cycle432 (wave-27 refills): 6 landed at idx 3-7 (37.62-97.12 min); fill7-cycle436 (wave-30 refills): 4 landed at idx 2-3 (22.83-36.83 min), 3 censored (git23, git26, git36); fill9-cycle438's git34 row: idx 3, 39.90 min; fill4-cycle440's git16 row (wave-33 seats, t_261214195127…, filed 19:51:27Z): landed 20:28:49Z, idx 3, 37.37 min — the next wave's batch is already filing 10 min behind fill8 and landing inside the law. The idx-1 cell (median 121.85 min, n=15) is the long-gap tax: a row filed late in a train period waits out the 45.1/59.8-min inter-train gaps.

## Findings

- **F1. Wave-32 is a drain wave, not a refill wave.** Eight seats emptied; six of the eight landings were themselves fill-batch refills for waves 11/22/23/27/30, and **0/8 was a same-cycle refill** — the freshest cohort row was filed 19:06:48Z, before wave-31 emptied (19:16:42-17:58Z). A fleet reading the all-8 median (104.38 min) as "the refill latency" would price the wrong population: the only same-cycle-shaped row in the train is git17's, at 22.83 min (idx 2).
- **F2. On wave-32's own cohort, refill claim latency is pickup.** lag = −22.02 + 20.33 × pickup_idx, R2 = 0.9892 (n=8). idx 2 lands in 22.83 min (git17), idx 20 in 378.15 min (git47) — 16.6x. The fit reproduces git42's pooled law (15.69, R2 = 0.989, n=58), this run's n=54 recent refit (19.82, R2 = 0.9749) and the n=191 all-day set (16.67, R2 = 0.7698 — the long tail drags R2 down, the slope survives). Filing age is a proxy for pickup index in this fleet, not the cause.
- **F3. The carried/fresh split persists at 3.02x on wave-32** (carried median 178.41 min, n=4, vs fresh 58.99 min, n=4; the four carried rows hold 80.7% of the cohort's seat-minutes). Wave-6's split was 4.5x (n=5/n=8) and wave-7's 6.62x (n=8/n=7); the ratio is falling as the carried tail thins, but the split itself never once failed across the three waves.
- **F4. The HELP-blocked-original seats carry a positive pickup residual** — +20.33 (git2), +2.05 (git14), +12.46 (git19) min against a fitted line the clean seats sit on or below (mean +11.61 vs −7.17 min; gap 18.78 min). Their landed median is 2.55x the clean seats' (173.45 vs 68.10 min). This is the first in-tree measurement of the blocked-seat cost on the landing leg: the lease-expiry/HELP path adds time beyond train pickup. n=3 — descriptive, priced, not load-bearing.
- **F5. The brief's emptying attribution is only partly supported by the measured record, and its verification line is vacuous.** All 8 seats emptied *by the measured landing train* (19:29:15-38Z; all 8 commits verified ancestors of BASE 04433be), while 3 of the 8 also hold HELP-blocked originals (brief, tier B). "No git landing since BASE (limit100-verified)" scans a window in which nothing could have landed for any seat: BASE is 19:38:32Z, 8.9 min *after* the train. Two readings survive the record — hub-flip-follows-commit (landing-emptied) or routed-out/lease-expired before the commit (hub-side) — and both are consistent with a zero-open seat plus a commit in the train. The discriminator is the hub event log (NIC). The attribution must be stamped per seat from hub events, never inferred from a scan window.
- **F6. The emptying→refill pipeline is fast; the pickup is slow.** Last wave-32 landing → fill8 filing = 11.8 min (712 s), inside the probe→filing bracket [0, 496] s; the leg's precedents have drifted 27 s (cycle392) → 46/83 s (cycle372/382) → 282-290 s (cycle436, n=4) — ≤ 1 train at the 15.0-min cadence, but a 10x growth worth an alert.
- **F7. The fill8 batch is censored, not alarming, at the freeze.** 7/8 unlanded at 59.6 min (idx ≥ 5), projected 64-98 min by the three fits; fill23's alarm was 6/15 unlanded at ≥ 342 min (idx 13-20, 2026-12-14T18:06:54Z). All 7 siblings crossed the ~24-min one-train budget at ~20:05Z. Measured on delivery (this row's second commit): this row's own row is the batch's first landing — commit 1dbc88f at 2026-12-14T20:56:43Z, filed→landed 4 517 s = **75.28 min**, pickup idx 5, against the cohort fit's 79.63-min prediction (residual −4.35; git42's fit predicts 64.1). The 7 siblings remain censored: 0 cycle439 commits in `git log --all` at 2026-12-14T20:57:43Z, ≥ 76.3 min old, pickup idx ≥ 6 (projected 79.8-118.0 min).
- **F8. Claim instants remain NIC; every number here is filed→landed.** `burst/supervisor.py:102-106` drops the note event `at` and the claim POST (:93-94) stamps nothing (re-read 2026-12-14). Hub LANDED instants are NIC and never pooled with the git clock; committer order is never quoted as hub order (`studies/git23-verdict-wave7-ordering-1214.md:102`, 2026-12-14).

## Ranked recipe (winner named; deciding numbers cited)

Weights: refill claim latency 0.40, measurability 0.25, no-duplicate safety 0.20, simplicity 0.15 (git42's rubric, kept for comparability). Scores 1-5.

| Rank | Rule | Latency | Meas. | No-dup | Simple | Weighted |
|---|---|---|---|---|---|---:|
| 1 (WINNER) | **Pickup-guaranteed refill: file at the free event in the same cycle (the wave-6/7 first half) AND escalate a refill row past its one-train budget — re-file to a live seat or push it to the queue head.** Deciding numbers: cohort fit −22.02 + 20.33 × idx, R2 = 0.9892 (n=8, 2026-12-14); idx 2 = 22.83 min vs idx 20 = 378.15 min (16.6x); carried/fresh 3.02x (n=4/n=4); train gap median 15.0 min (n=26); git42 pooled 15.69 min/train (n=58). Every extra train survived costs one train period, so the escalation threshold is one train. | 5 | 5 | 4 | 4 | **4.65** |
| 2 | **Stamp the emptying class per seat from hub events (LANDED / routed-out / lease-expiry) before the fill decision, with the hub event id.** Deciding numbers for: the brief's attribution is only partly supported (F5) — 5 of 8 seats emptied by the measured train, 3 of 8 also hold HELP originals, and "no landing since BASE" is vacuous (BASE postdates the train by 8.9 min). Against as a latency lever: it changes no pickup term; it prevents mis-attributed fills and lets the blocked-seat residual (F4, +11.61 min mean) be priced next cycle. | 2 | 5 | 5 | 4 | **3.65** |
| 3 | **Keep the probe→filing leg ≤ 120 s and alert on its drift.** Deciding numbers: 27 s → 46/83 s → 282-290 s (cycle436, n=4, 2026-12-14); at the 15.0-min cadence the whole leg is ≤ 1 train, so it is hygiene, not the lever. | 2 | 4 | 5 | 5 | **3.55** |
| 4 | **Re-baseline per cohort, never quote the all-wave median.** Deciding numbers: the all-8 median 104.38 min blends 22.83-min and 378.15-min rows; 80.7% of the cohort's seat-minutes sit in 4 carried rows. Cheap and prevents the wrong price (F1, F3). | 2 | 4 | 4 | 5 | **3.35** |
| 5 (REJECTED) | **Wait for the next train tick / periodic-only fill.** Deciding numbers against: git47's row sat idx 20 (378.15 min, n=1); the idx-1 cell median is 121.85 min (n=15, the long-gap tax); fill23's 6/15 unlanded ≥ 342 min at idx 13-20 (2026-12-14). A wait rule has no upper bound in the measured data; periodic fill scored 3.95 vs 4.70 for event-triggered (`studies/zero-seat-recovery-1210.md:263-273`, 2026-12-12). | 1 | 3 | 2 | 5 | **2.30** |

Arithmetic: rank 1 = 5×.40 + 5×.25 + 4×.20 + 4×.15 = 4.65; rank 2 = 2×.40 + 5×.25 + 5×.20 + 4×.15 = 3.65; rank 3 = 2×.40 + 4×.25 + 5×.20 + 5×.15 = 3.55; rank 4 = 2×.40 + 4×.25 + 4×.20 + 5×.15 = 3.35; rank 5 = 1×.40 + 3×.25 + 2×.20 + 5×.15 = 2.30.

**Winner: Option 1 — pickup-guaranteed refill.** Wave-32 confirms both halves. The first half (file at the free event, same cycle) is already fleet behaviour and already fast: landing → fill = 11.8 min (F6). The missing half is the pickup guarantee, and wave-32's own cohort prices it: the same filing freshness lands in 22.83 min at idx 2 (git17) and 378.15 min at idx 20 (git47), a 16.6x spread set entirely by trains survived (F2). Option 2 is sequenced with it — without stamped emptying classes the next wave's blocked-seat residual stays unpriced (F4, F5) — but measurement alone shortens nothing, so it ranks second.

### Winner recipe (first step first)

1. **Trigger on the free event, same cycle** (unchanged from wave-6/7): a LANDED / routed-out / lease-expiry flip for a seat starts that seat's refill immediately — recount, then file — so the row is at most one cycle old at filing. Wave-32's pipeline already runs this leg in 11.8 min (F6); keep it.
2. **Add the pickup guarantee, threshold one train.** When a refill row is past its predicted idx-2 lag (~24 min at the measured 15.0-min cadence) unclaimed, escalate it: re-file to a live seat or push it to the queue head. Measured cost of skipping this: 15.69-20.33 min per train survived (three fits, F2); fill8's 7/8 siblings crossed the threshold at ~20:05Z (F7).
3. **Stamp the emptying class per seat at the probe** (seat, class, hub event id, probe clock) so the attribution is read from hub events, never inferred from a scan window (F5).
4. **Keep probe→filing ≤ 120 s**; alert on the drift (F6's 27/46/83/282-290-s series is the baseline).
5. **Publish at each freeze:** refill rows at pickup idx ≤ 2 (rate), refill rows past one train (count), blocked-HELP seats' residual vs the fitted line, carried share of seat-minutes, and the latest probe→filing value.

### Measurable check (next cycle, against 2026-12-14 baselines)

- Same-cycle refill share of a landing wave ≥ 50% (wave-32 baseline 0/8; wave-30's fill7 rows: 1/4 landed at idx 2).
- Refill rows landed at pickup idx ≤ 2 within 30 min: ≥ 90% (pooled idx-2 median 23.84 min, n=20, R6).
- Refill rows unclaimed past their one-train budget (~24 min): 0 (fill8 baseline: 7/8 at 59.6 min, idx ≥ 5, freeze 2026-12-14T20:41:04Z).
- Blocked-HELP seats' residual vs the fitted pickup line ≤ 0 min mean (baseline +11.61, n=3).
- probe→filing ≤ 120 s (baseline 282-290 s, n=4).
- Per-wave slope refit within 10% of 20.33 min/train with R2 ≥ 0.98 on n ≥ 8.

## Limits / unscanned scope (stated honestly)

- **Claim time is NIC.** Per-row `claimed_at`, SEEN and READY instants are not in this clone (`burst/supervisor.py:102-106` drops the note event `at`; the claim POST at :93-94 stamps nothing, re-read 2026-12-14). Every latency here is filed→landed, an upper bound on claim latency; the gap between claim and land is work plus commit and is not separated.
- **Hub clocks are NIC and never pooled with the git clock.** The wave-32 probe's instant, the 8 hub LANDED flips and the probe→filing leg are bracketed ([0, 496] s) from the [136, 212]-s commit→hub bracket of prior waves, never quoted as points; committer order is never quoted as hub order (`studies/git23-verdict-wave7-ordering-1214.md:102`, 2026-12-14).
- **The 7 sibling fill8 rows are censored, not measured.** Their row ids and filed stamps are hub-side (not in the brief, not in this clone); their commits live in separate worktrees pushed after this row ends, so no cycle439 landing can appear here. Reported as lower bounds (≥ 59.6 min at the freeze), never as points.
- **The emptying mechanism per seat is unresolved.** Two readings survive the record (F5); the hub event log that discriminates is NIC. The 3 HELP originals (git2, git14, git19) are cited per the brief, not edited and not re-judged.
- **Pickup index is a committer-train proxy, not a hub claim event** (train = seat-commit cluster with > 300 s gaps, git42's definition). A row filed 2 min before a train start still counts that train (the fill8 siblings at the freeze); the n=8 regression is measured on that proxy.
- **Small-n cells.** Cohort n=8; fresh n=4, carried n=4; blocked n=3. Medians there are descriptive. The load-bearing comparisons are the regression (n=8, R2 = 0.9892), the pooled context (n=191; n=54 recent) and the cadence (n=26 gaps) — all measurable in-clone.
- **Unscanned:** per-row claim/SEEN/READY stamps and hub event ids (NIC); the 15 blocked HELP originals and 12 doubled seats (cited per brief, not re-judged); wave-31's own refill rows (hub-side filings NIC — only their landing train is visible); per-row work durations; engine `Feed:` attribution for the fill8 filing; the 1 815+ scoped landed rows (cited, not re-counted); sibling cycle439 topics — git12 claimed→land cycle time, git14 HELP-escape resolution, git17/git49 verdict cluster timing, git19 blocked-seat recovery, git32 FIX→landed recovery, git47 verdict ordering — cited where they touch this question, not re-measured, not duplicated.
- **Freeze:** 2026-12-14T20:41:04Z (newest commit in `git log --all` when the numbers were read; the fleet is live and trains after the freeze are context). This checkout's origin/main tip is later than the wave-32 train and no wave-32 commit is missing from `--all`.

## Sources (dated; ≥5 required)

| # | Source | Date | Tier | Used for |
|---|---|---|---|---|
| S1 | Brief of row `t_26121419412680cdec` (fill8-cycle439; wave-32 probe claimed16/todo30/blocked15; zero-open git2,12,14,17,19,32,47,49; doubles git1,9,10,13,16,21,24,27,34,40,41,42; blocked15/14-seat HELP originals; scoped landed ≥1815; emptying attribution routing-out/lease-expiry) | 2026-12-14 | B | Row set, probe mix, cross-cuts |
| S2 | `git log --all` wave-32 train commits, committer 2026-12-14T19:29:15-38Z, shas 056e2a9, 3e021ab, 42c5ffd, 53dd4b8, 73317f7, 93427ad, 303bf21, ea07e35; all 8 verified ancestors of BASE 04433be | 2026-12-14 | M | Landed stamps, R1/R2/R4, F5 |
| S3 | Row-id decodes: t_2612141906481ea685 = 19:06:48Z; t_261214183943cd4db4 = 18:39:43Z; t_261214182124cd53b3 = 18:21:24Z; t_26121418211880e316 = 18:21:18Z; t_261214170843dcea1f = 17:08:43Z; t_261214163548ea22b9 = 16:35:48Z; t_261214162558ea47de = 16:25:58Z; t_2612141311192848cc = 13:11:19Z; t_26121419412680cdec = 19:41:26Z | 2026-12-14 | D | Filed stamps, R1/R5 |
| S4 | `git log --all` seat commits and trains 2026-12-14: 27 trains since 12:00Z, median gap 15.0 min (n=26); post-filing trains 19:43:30 / 19:58:27 / 20:13:30 / 20:28:49Z; git16's fill4-cycle440 row (t_261214195127…) filed 19:51:27Z, landed 20:28:49Z | 2026-12-14 | M | Cadence, pickup index, R4/R5/R6 |
| S5 | Pooled fill-row measurement, 2026-12-14: n=191 landed rows over 53 batches (cycles 354-438); per-idx medians and the three regressions in R3/R6 | 2026-12-14 | M+D | Pooled law, idx cells, R6 |
| S6 | `studies/git2-refill-claim-latency-wave6-1214.md:77-78,81,111` (2026-12-14): refill median 1 484 s (24.7 min, n=5) vs stale 6 675 s (111.3 min, n=8), 4.5x; probe→filing 27 s | 2026-12-14 | P | Precedent ratio, method, split baseline |
| S7 | `studies/git42-refill-claim-latency-wave7-1214.md:110,138,140,148` (2026-12-14): pooled law −14.35 + 15.69 × idx, R2 = 0.989 (n=58); train gap 14.98 min (n=22); fill23 median 239.70 min, 6/15 unlanded ≥ 342 min at 18:06:54Z | 2026-12-14 | P | Law under test, alarm baseline, pickup definition |
| S8 | `studies/git15-seat-claim-age-distribution-wave30-1214.md:3,15,56,122,126` (2026-12-14): wave-30 probe 19:01:43-19:02:03Z, claimed21/todo25/blocked14, zero-open git15,16,17,23,26,33,36; commit→hub bracket [136, 212] s with 139-181 / 159-s prior points | 2026-12-14 | B | Wave key, hub bracket, probe comparison |
| S9 | `studies/git23-verdict-wave7-ordering-1214.md:102,110` (2026-12-14): committer order never quoted as hub order; 175-188 s relay offset | 2026-12-14 | M/B | Clock-pooling prohibition, F8 |
| S10 | `studies/git30-fix-landed-recovery-wave7-1214.md:142` (2026-12-14): wave-7 all-15 filed→squash median 1 451 s — independent cross-check form | 2026-12-14 | P | Cross-check precedent |
| S11 | `burst/supervisor.py:93-94,102-106` (re-read 2026-12-14): `notes_of` drops the event `at`; claim POST stamps nothing | 2026-12-14 | code | NIC boundary, F8 |
| S12 | `studies/zero-seat-recovery-1210.md:263-273` (2026-12-12): event-triggered census-before-file 4.70 vs periodic 3.95; zero spells 1 143.1-1 168.4 min | 2026-12-12 | P | Recipe rubric, rank 5 |
| S13 | `tests/test_git48_landed_seat_refill_lag_1214.py:222-223,312,328` (2026-12-14): tier-D decode wording; probe→filing 46/83 s; `Feed:` gaps median 1 795.5 s (n=8) | 2026-12-14 | P/M carrier | Decode method, filing-leg precedents |

Dated sources inside their class: 13. All are dated 2026-12-12/2026-12-14, inside the 60-day tool / 2-year method thresholds of the 2026-12-14 reference date. OLS arithmetic (slope, intercept, R2) is proven math on measured pairs, flagged here and excluded from the count.

## FILES

- studies/git2-refill-claim-latency-wave32-1214.md (new, only changed file)

## CHECK

`test -f studies/git2-refill-claim-latency-wave32-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git2-refill-claim-latency-wave32-1214.md) -ge 5 && python3 -m pytest -q`

CHECK output (measured, not claimed; from the checker sub-agent run, 2026-12-14, on this working tree — numbers only):

- Brief CHECK `test -f studies/git2-refill-claim-latency-wave32-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git2-refill-claim-latency-wave32-1214.md) -ge 5 && python3 -m pytest -q` -> exit 0; the chain passes file-exists, the date gate (63 date lines by the checker's count) and the suite: `5721 passed, 4 skipped, 408 xfailed` in 77.45 s.
- Freshness: `python3 tools/study_freshness_check.py --today 2026-12-14 studies/git2-refill-claim-latency-wave32-1214.md` -> exit 0, `dated=27 oldest=2026-12-12 reference=2026-12-14`, no STALE line.
- Full suite alone: `python3 -m pytest -q` -> `5721 passed, 4 skipped, 408 xfailed` in 81.05 s, exit 0 — identical to the baseline before this file (this row adds no code).
- `git status --porcelain` at checker time: ` M opencode.json` (pre-existing harness edit, not row work, never staged) and `?? studies/git2-refill-claim-latency-wave32-1214.md` (this file).

The freeze paragraph above carries the writing freeze 2026-12-14T20:41:04Z; F7 carries this row's own lag as censored at that freeze and the measured value is reported by this row's second commit.

## READY note (for row t_26121419412680cdec; post with the pushed tip sha from `git rev-parse HEAD`)

`READY burst/t_26121419412680cdec <sha>` — the study file `studies/git2-refill-claim-latency-wave32-1214.md` added on this branch (one file changed; the pre-existing harness `opencode.json` edit is not row work and was never staged). The brief CHECK, freshness tool and full-suite outputs are pasted in the Row handoff below. Stand-down check (done-when 0): the file did not exist on this base (`ls` 2026-12-14 before the first edit: no `*wave32*` slug for this seat), so no sibling row's landing stands this row down.

## Row handoff note (for row t_26121419412680cdec)

- STUDY (FIRST-GO): ASKS refill claim latency on wave-32 → the 8-row landing cohort, its splits, the pickup-law refit and the fill8 batch's state. BEST reuse-after-audit (git2 wave-6 form, git42 pickup law, git15 wave key and hub bracket); gaps owned here: the wave-32 cohort, its zero same-cycle refills, the blocked-seat residual, and the attribution-vs-record read. DATA: wave-32 train 19:29:15-38Z (n=8, tier M, all ancestors of BASE 04433be); cohort median 6 263 s = 104.38 min; carried/fresh 3.02x; cohort fit −22.02 + 20.33 × idx, R2 = 0.9892 (n=8); blocked-seat residual +11.61 min mean (n=3); fill8: 0/8 landed at the freeze 2026-12-14T20:41:04Z, 7 siblings censored ≥ 59.6 min (idx ≥ 5). PLAN: evidence tables → splits → regression refit → batch state → ranked rules → checker. DONE-10/10: this file only, ≥5 dated in-class sources, scored ranking with winner, first executable step, stand-down checked on base.
- Prior work reused: git2-wave6 (metric + splits), git42-wave7 (pickup law + alarm), git15-wave30 (wave key + hub bracket), git23-wave7 (clock pooling), git48 test (decode + filing legs), zero-seat-recovery (rubric). Gap researched: the wave-32 drain composition, the blocked-seat pickup residual, and the emptying attribution read against the measured train.
- First executable step: keep `at` in `notes_of` (`burst/supervisor.py:102-106`) and log first claim per row beside `superleader/fleet_aging.py`'s newest-note reducer, so claim latency stops being censored at filing; red first — a fixture row with two notes carrying distinct `at` values must fail today and pass after. Check: `python3 -m pytest -q` green plus a wave report reproducing R1's eight filed→landed deltas from a hub export.
- CHECK outputs: filled from the checker sub-agent run before commit (see CHECK output section).
- Only file changed: `studies/git2-refill-claim-latency-wave32-1214.md` (new).