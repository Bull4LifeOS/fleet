# SL-GOAL study: wave-7 refill claim latency — after the next sweep, each extra sweep costs 15.69 min (R2=0.989, n=58); refill rows land in 23.95 min median vs 158.63 for carried (git42, fill23 cycle396)

Slug: `git42-refill-claim-latency-wave7-1214`. Seat: git42. Row: `t_2612141213597ee03c`. Cycle: 396 fill23. Study date: 2026-12-14. Freeze: 2026-12-14T18:06:54Z (last commit in this checkout, measured below).

FILES: studies/git42-refill-claim-latency-wave7-1214.md (new, this file only)

## STUDY note (FIRST-GO, written before the first edit on this row)

- **ASKS**: refill claim latency on wave-7 landings — for the 15 rows that landed git at 2026-12-14T11:58:01-48Z (seats git2,5,6x2,8,9,15,17,21,23,24,26,30,41,50; 8 of them wave-6 refills), how long from a row's filing (tier D row-id decode) to its landing (tier M commit), split by whether the row is a same-cycle refill or a carried stale row; and what the latency is actually a function of (freshness, seat pickup, or work), so the filing rule that cuts it can be named.
- **BEST**: no prior study prices the pickup-index→latency relationship that the wave-7 data makes visible, and none covers the wave-7 cohort. The refill-vs-stale split and the filed→landed form are owned by `studies/git2-refill-claim-latency-wave6-1214.md` (2026-12-14); the tier-D decode method and the engine-feed band by `tests/test_git48_landed_seat_refill_lag_1214.py` (2026-12-14); the hub-seconds NIC boundary by `burst/supervisor.py:102-106` (re-read 2026-12-14); the wave-7 row set and probe mix by this row's brief plus `studies/git15-seat-claim-age-distribution-wave7-1214.md` (2026-12-14). Gap owned here: no prior study measures 58 refill rows across six fill batches against the number of landing sweeps each row survived, so no prior study can say whether refill latency is set by filing age, by pickup, or by work.
- **DATA**: measured 2026-12-14 in this checkout from `git log --all` (committer stamps → UTC, tier M) and row-id prefix decodes `t_YYMMDDHHMMSS` = filed second UTC (tier D). Hub facts (wave-7 landing window 12:01:09-43Z, probe mix claimed35/todo3/blocked12, blocked12 seat list) are brief-stated (tier B). Per-row `claimed_at`, SEEN and READY note instants are not in this clone (`burst/supervisor.py:102-106` drops the note event `at`), so claim latency is censored at filing and filed→landed is its upper bound.
- **PLAN**: (1) read the prior work named below; (2) define the wave-7 row set, the filed/landed time fields, and the "landing sweep" partition; (3) measure filed→landed for the 15 wave-7 rows and for six fill batches (n=58 refill rows); (4) regress lag on sweeps survived and split the cohort refill vs carried; (5) name the winning rule with deciding numbers; (6) state limits/unscanned scope; (7) checker runs the brief CHECK and the full suite.
- **DONE-10/10**: file exists; ≥5 dated citations; results tables with n + medians/rates and a regression with its R2; ranked recipe with named winner and deciding numbers; limits/unscanned stated; `git status` shows only this file; full suite green.

## Question

On 2026-12-14, 15 rows landed git at 11:58:01-48Z (47 s train; the brief relays the same 15 rows' hub window as 12:01:09-43Z, tier B) and emptied 14 seats (git6 twice). Eight of the 15 are same-cycle refills (fill18, filed 2026-12-14T11:34:26-49Z); the other seven are carried rows filed 08:24-10:22Z from earlier waves. For a row, **refill claim latency** = filed (tier D) → landed (tier M), the upper bound on claim latency because a row cannot land before it is claimed. This study measures, on the wave-7 cohort and on a pooled n=58 refill-row set:

1. the filed→landed distribution of the 15 wave-7 landings (median, range, sum seat-minutes) and its refill/carried split;
2. whether that latency is set by filing age, by how many landing sweeps the row survived until pickup, or by work volume;
3. which filing/pickup rule cuts it, with the deciding numbers.

Claim time itself is hub data (NIC); filed→landed is reported as an upper bound and is never pooled with a hub clock.

## Prior work read (named, read 2026-12-14 before writing)

1. `studies/git2-refill-claim-latency-wave6-1214.md` (2026-12-14) — wave-6 cohort: 5 refill rows filed→landed median 1 484 s (24.7 min) vs 8 stale rows 6 675 s (111.3 min), ratio 4.5x; conclusion that the refill leg is phase, not execution. Reused as the direct precedent: this study re-runs the same form on the next cohort and extends it to the pickup-index axis.
2. `tests/test_git48_landed_seat_refill_lag_1214.py:222-223,269-274,309-314,323-328` (2026-12-14) — the tier-D decode wording ("first 12 digits of `t_…` are `YYMMDDHHMMSS` UTC"), cycle372 zero-seat final spell median 7 121.5 s (n=42) vs cycle382 case batch 696.5 s (n=8), probe→filing 46-83 s, `Feed:` gaps median 1 795.5 s (n=8). Reused for the decode method, the decomposition shape and the feed band.
3. `burst/supervisor.py:102-106` (re-read 2026-12-14) — `notes_of` keeps only `{by, note}` and drops the event `at`; the claim path (:93-94) is a bare POST with no client-side timestamp. Reused as the NIC boundary for every claim/SEEN/READY instant.
4. `studies/git15-seat-claim-age-distribution-wave7-1214.md:3,132,140` (2026-12-14) — the wave-7 probe 2026-12-14T12:01:00-12:02:00Z, claimed35/todo3/blocked12; claim age is bracketed, instants NIC; commit→hub bracket [132, 239] s. Reused for the wave-7 row set and probe mix.
5. `studies/git23-verdict-wave7-ordering-1214.md:96-106` (2026-12-14) — measured git committer window for the same 15 rows is 11:58:01-48Z against a 12:01:09-43Z hub window (tier B), giving a commit→hub delay of 175-188 s, and the standing warning that committer order must never be quoted as hub order. Reused for the window alignment and for the prohibition on pooling the two clocks.
6. `studies/git30-fix-landed-recovery-wave7-1214.md:142` (2026-12-14) — wave-7 all-15 filed→squash median 1 451 s (24.2 min), range 1 396-12 872 s. Reused as an independent cross-check of the wave-7 lag distribution (this study reproduces the same median and range from the raw commits).
7. `studies/zero-seat-recovery-1210.md` (2026-12-12) — event-triggered census-before-file scored 4.70 vs periodic wave 3.95; zero durations set by refill-wave cadence. Reused as the recipe rubric precedent.
8. `studies/git2-post-land-refill-source-wave-1214.md:71-89` (2026-12-14) — probe→filing 27 s (n=1), precedents 46-83 s; `Feed:` gaps median 1 795.5 s (n=10), range 901-3 642 s. Reused for the source-attribution comparison.
9. `studies/git13-claim-latency-scoreband-1214.md:44-59` (2026-12-14) — score bands by open-goal count and the censoring rule ("where a leg is not yet observed it is reported as a lower bound, never as a point"). Reused for the censoring wording.

## Method

Tiers: **M** = measured in git this run (committer stamps → UTC); **D** = row-id decode (first 12 digits of `t_…` are `YYMMDDHHMMSS` UTC, the filing second); **B** = brief/hub-stated, not re-measurable in clone; **NIC** = not in clone.

- **Row set (wave-7 cohort, n=15):** the 15 commits in the single train 2026-12-14T11:58:01-48Z, seats git2,5,6x2,8,9,15,17,21,23,24,26,30,41,50 (tier M), matching the seats the brief names as landed. A train boundary is a committer gap > 300 s; the 15-row train has an internal span of 47 s and is separated from the previous train (11:45:03-11:46:45Z, n=7) by 686 s.
- **Filed stamps (tier D):** row-id decode per row, listed in R1.
- **Landed stamps (tier M):** committer date → UTC per commit, listed in R1.
- **Metric:** refill claim latency = landed (M) − filed (D), seconds and minutes per row. Reported as an upper bound on claim latency because claim ∈ [filed, landed] by construction.
- **Refill vs carried split:** a wave-7 row is a **refill** if its fill batch was filed after the probe that emptied its seat (fill18 rows filed 11:34:26-49Z, i.e. after the 2026-12-14T11:17Z wave-6 probe, tier B); otherwise it is **carried** (fill4/9/10 batches and one untagged SL-PLAN row, filed 08:24-10:22Z).
- **Pickup index (this study's new axis):** for a row, the number of landing-train starts s with filed ≤ s ≤ landed. Index 2 means the row survived the first train after filing and was picked up by the second; the pooled set spans index 2-20.
- **Pooled refill set (n=58):** every commit in this checkout whose subject carries `[fill<k>-cycle<…>]` for the six batches fill15/cycle383, fill14/cycle390, fill4/cycle392, fill4/cycle393, fill18/cycle394, fill23/cycle396 — i.e. every row filed inside one of the six fill batches that has since landed. Each row contributes (pickup index, lag).
- **Bands:** fast = filed→landed ≤ 1 800 s (30 min); slow = > 1 800 s. Filed-age bands 0-30 / 30-120 / 120-180 / 180-240 min at landing.
- **Statistics:** median (linear interpolation for even n), min/max, sum seat-minutes (Σ lag / 60), rates, and an ordinary least-squares fit of lag on pickup index with its R2. Git-clock (M) and row-id (D) are both UTC and are pooled only as filed→landed; no hub clock is pooled.
- **Freeze:** 2026-12-14T18:06:54Z (last commit in this checkout, measured). Rows filed after 12:14Z without a commit by the freeze are reported as censored, never as points.

## Results

### R1 — Wave-7 filed→landed distribution (n=15, tier D→M)

| Seat / row | Filed (D) | Landed (M) | Lag (s) | Lag (min) | Pickup idx | Class |
|---|---|---|---:|---:|---:|---|
| git9 t_26121409233367b5c8 | 2026-12-14T09:23:33Z | 2026-12-14T11:58:01Z | 9 268 | 154.47 | 11 | carried |
| git41 t_2612141022289f38e1 | 2026-12-14T10:22:28Z | 2026-12-14T11:58:04Z | 5 736 | 95.60 | 7 | carried |
| git50 t_261214113449509e6b | 2026-12-14T11:34:49Z | 2026-12-14T11:58:05Z | 1 396 | 23.27 | 2 | refill |
| git5 t_2612141134295e4e91 | 2026-12-14T11:34:29Z | 2026-12-14T11:58:15Z | 1 426 | 23.77 | 2 | refill |
| git6 t_261214091939141a65 | 2026-12-14T09:19:39Z | 2026-12-14T11:58:17Z | 9 518 | 158.63 | 11 | carried |
| git2 t_261214113428799680 | 2026-12-14T11:34:28Z | 2026-12-14T11:58:27Z | 1 439 | 23.98 | 2 | refill |
| git15 t_2612140843380624d6 | 2026-12-14T08:43:38Z | 2026-12-14T11:58:29Z | 11 691 | 194.85 | 14 | carried |
| git30 t_26121411344549c20c | 2026-12-14T11:34:45Z | 2026-12-14T11:58:31Z | 1 426 | 23.77 | 2 | refill |
| git17 t_26121408240197b49c | 2026-12-14T08:24:01Z | 2026-12-14T11:58:33Z | 12 872 | 214.53 | 14 | carried |
| git26 t_26121411344015f7f8 | 2026-12-14T11:34:40Z | 2026-12-14T11:58:35Z | 1 435 | 23.92 | 2 | refill |
| git6 t_261214092333d1b88a | 2026-12-14T09:23:33Z | 2026-12-14T11:58:37Z | 9 304 | 155.07 | 11 | carried |
| git21 t_261214113431eb534f | 2026-12-14T11:34:31Z | 2026-12-14T11:58:39Z | 1 448 | 24.13 | 2 | refill |
| git23 t_261214113434658719 | 2026-12-14T11:34:34Z | 2026-12-14T11:58:42Z | 1 448 | 24.13 | 2 | refill |
| git8 t_261214091943e44c84 | 2026-12-14T09:19:43Z | 2026-12-14T11:58:45Z | 9 542 | 159.03 | 11 | carried |
| git24 t_26121411343729bf0d | 2026-12-14T11:34:37Z | 2026-12-14T11:58:48Z | 1 451 | 24.18 | 2 | refill |
| **All (n=15)** | — | — | **median 1 451 (24.18 min)** | min 1 396, max 12 872 | median 11 | 8 refill / 7 carried |

Cross-check: the R1 median (1 451 s) and range (1 396-12 872 s) reproduce `studies/git30-fix-landed-recovery-wave7-1214.md:142` (2026-12-14) exactly from the raw commits — the wave-7 lag distribution is now measured twice, independently.

### R2 — Refill vs carried subset (tier D→M)

| Subset | n | Filed window (UTC) | min (s) | median (s / min) | max (s) | Sum seat-min | Fast (≤30 min) | Pickup idx |
|---|---:|---|---:|---:|---:|---:|---:|---:|
| Refill (fill18) | 8 | 11:34:28-11:34:49 | 1 396 | **1 437 / 23.95** | 1 451 | 191.2 | 8/8 (100%) | 2 (all 8) |
| Carried | 7 | 08:24:01-10:22:28 | 5 736 | **9 518 / 158.63** | 12 872 | 1 132.2 | 0/7 (0%) | 7, 11×4, 14×2 |
| **All wave-7** | **15** | 08:24:01-11:34:49 | 1 396 | **1 451 / 24.18** | 12 872 | 1 323.3 | 8/15 (53.3%) | median 11 |

Deciding ratio: carried median / refill median = 9 518 / 1 437 = **6.62x** (wave-6's was 4.5x, 6 675 / 1 484, n=8 vs n=5 — the gap widened, it did not close). The split is clean: no refill row is slower than 24.18 min and no carried row is faster than 95.60 min.

Decomposition of the refill leg: of the 23.27-24.18 min from filing to landing, the claim lies in [filed, landed]. The 8 refill rows all survived exactly 2 trains, so the pickup happened at the second train after filing (11:58Z); the filing itself is probe/event-coupled (fill18 filed 11:34:26-49Z against the 11:17Z wave-6 probe, tier B), leaving the ~23 min as train cadence plus work and commit, not filing lag.

### R3 — Refill latency is a linear function of trains survived (pooled n=58, tier D→M)

| Pickup idx | n | median lag (min) | min–max (min) | batches present |
|---:|---:|---:|---|---|
| 2 | 8 | 23.95 | 23.27-24.18 | fill18 |
| 3 | 7 | 25.05 | 20.93-38.95 | fill4/392, fill4/393, fill18 |
| 4 | 6 | 52.26 | 50.92-53.65 | fill15, fill18 |
| 5 | 2 | 64.78 | 64.73-64.82 | fill15 |
| 6 | 6 | 81.36 | 79.57-83.30 | fill4/392, fill15, fill18 |
| 7 | 1 | 95.60 | 95.60 | fill4/392 |
| 9 | 7 | 111.23 | 111.00-126.02 | fill14, fill15 |
| 10 | 1 | 140.55 | — | fill14 |
| 11 | 1 | 155.22 | — | fill14 |
| 12 | 2 | 171.85 | 170.28-173.42 | fill14, fill15 |
| 13 | 6 | 189.99 | 185.50-194.57 | fill14, fill23 |
| 14 | 3 | 200.87 | 200.37-209.45 | fill14, fill15, fill23 |
| 16 | 2 | 234.99 | 230.28-239.70 | fill14, fill23 |
| 17 | 4 | 249.96 | 245.33-254.52 | fill14, fill23 |
| 18 | 1 | 269.93 | — | fill23 |
| 20 | 1 | 342.08 | — | fill23 |

Ordinary least squares over all 58 rows: **lag (min) = −14.35 + 15.69 × pickup_idx, R2 = 0.989**. The intercept is negative and the slope is essentially one train period: the measured median gap between consecutive landing trains after 11:00Z is 14.98 min (n=22 gaps, range 6.8-32.1 min). A refill row that is picked up at the first train after filing costs ~9 min; every extra train it survives costs one full train period, ~15.7 min.

Reading: refill latency is **almost entirely pickup**, not filing freshness and not work. Filing age and pickup index are strongly correlated in this fleet (a row filed inside a fill batch tends to be young), but the regression shows the operative variable is the number of trains survived: the same 1-day filing lag can land at 24 min (idx 2) or 342 min (idx 20).

### R4 — Wave-7 filed-age bands (tier D→M)

| Filed age at landing (min) | n | Median filed→landed (min) | Pickup idx |
|---|---:|---:|---:|
| 0-30 (refill, filed 11:34Z) | 8 | 23.95 | 2 |
| 60-120 (git41, carried) | 1 | 95.60 | 7 |
| 120-180 (git6×2, git8, git9) | 4 | 156.85 | 11 |
| 180-240 (git15, git17) | 2 | 204.69 | 14 |

Same shape as wave-6 (R4 of `studies/git2-refill-claim-latency-wave6-1214.md`, 2026-12-14): the older the row at landing, the longer it took, and the age is carried by the pickup index, not by the work.

### R5 — The wave-7 refill batch itself (fill23, n=15 rows, censored at the freeze)

| Seat | Row filed (D) | Landed (M) | Lag (min) | Pickup idx |
|---|---|---|---:|---:|
| git30 t_261214121355923ad0 | 2026-12-14T12:13:55Z | 2026-12-14T15:28:14Z | 194.32 | 13 |
| git26 t_261214121354d945c7 | 2026-12-14T12:13:54Z | 2026-12-14T15:28:19Z | 194.42 | 13 |
| git23 t_261214121350674b10 | 2026-12-14T12:13:50Z | 2026-12-14T15:28:24Z | 194.57 | 13 |
| git21 t_261214121349b39b52 | 2026-12-14T12:13:49Z | 2026-12-14T15:43:16Z | 209.45 | 14 |
| git12 t_2612141213408b3191 | 2026-12-14T12:13:40Z | 2026-12-14T16:13:22Z | 239.70 | 16 |
| git15 t_2612141213426e949f | 2026-12-14T12:13:42Z | 2026-12-14T16:28:13Z | 254.52 | 17 |
| git20 t_261214121347a500d6 | 2026-12-14T12:13:47Z | 2026-12-14T16:28:15Z | 254.47 | 17 |
| git16 t_2612141213441df426 | 2026-12-14T12:13:44Z | 2026-12-14T16:43:40Z | 269.93 | 18 |
| git46 t_2612141214002419f6 | 2026-12-14T12:14:00Z | 2026-12-14T17:56:05Z | 342.08 | 20 |
| git8, git17, git24, git41, git42, git50 | 12:13:40-12:14:00 | **no commit by the freeze** | **censored > 342** | ≥ 20 |

Of the 9 landed fill23 rows, min 194.32, median 239.70, max 342.08, sum 2 153.4 seat-min. Six of the 15 seats' rows have **no commit at all** at the freeze 2026-12-14T18:06:54Z, i.e. ≥ 342 min after filing. This is the strongest single number in the study: the wave-7 refill batch is currently landing at a median of **239.70 min**, not the 23.95 min the fill18 refills achieved three hours earlier. For each of the 9 landed fill23 rows the seat's previous landing is 11:45Z or 11:58Z with **zero intervening landings** (measured: intervening landings = 0 for all 9) — the seats were idle with an open row for the whole wait.

The fill18 vs fill23 contrast isolates the cause. Both batches were filed inside a 23-20 s window (fill18 11:34:26-49Z, n=14; fill23 12:13:40-14:00, n=15). fill18 landed 8/14 at pickup idx 2 (median 23.27-24.18 min) and the whole batch inside 83.30 min. fill23 has landed 9/15 at pickup idx 13-20 (median 239.70 min) and 6/15 not at all. Same filing freshness, same window width, 10x difference in outcome — the difference is how many trains each row survived before its seat took it.

### R6 — Train cadence and capacity (tier M)

| Measure | Value | n |
|---|---|---:|
| Median gap between landing trains, 11:00-18:06Z | 14.98 min | 22 gaps (range 6.8-32.1) |
| Train sizes, 11:00-18:06Z | median 3, max 15 | 25 trains |
| Train that carried the wave-7 cohort | 15 rows in 47 s | 1 |
| fill18→first train after filing | 10.23-10.62 min | 14 rows |
| fill23→first train after filing | 14.13-14.47 min | 15 rows |

A train can carry 15 rows (the wave-7 train did), so capacity is not the binding constraint at these volumes; the binding constraint is whether a given row's seat is on a train in a given sweep.

## Findings

- **F1. Refill claim latency is set by pickup, not by filing.** Pooled over 58 refill rows across six fill batches, lag = −14.35 + 15.69 × pickup_idx with R2 = 0.989 (R3). Filing age is a proxy for pickup index in this fleet, not the cause.
- **F2. Wave-7 refills land 6.62x faster than carried rows.** Refill (fill18) n=8, filed→landed median 1 437 s (23.95 min), 8/8 within 30 min; carried n=7, median 9 518 s (158.63 min), 0/7 within 30 min. No overlap between the two subsets (max refill 24.18 min < min carried 95.60 min). The ratio widened from wave-6's 4.5x to 6.62x.
- **F3. The wave-7 refill batch is not yet refilled — it is the study's own alarm.** fill23's 9 landed rows sit at pickup idx 13-20 (194.32-342.08 min, median 239.70, sum 2 153.4 seat-min) and 6 of 15 rows have no commit at the 2026-12-14T18:06:54Z freeze; all 9 landed rows' seats show zero intervening landings, so the wait is a claim/pickup gap, not work (R5). Under the F1 line, those 6 rows are projected at ≥ 352 min.
- **F4. Filing freshness is not sufficient, and the study says so against its own wave.** The wave-6 winner (file the refill in the same cycle as the emptying event) held for wave-7's fill18 rows (23.95 min median) and failed for wave-7's fill23 rows (239.70 min median, 6/15 unlanded) — with equally fresh filing in both cases (R5). The missing half of the rule is a pickup guarantee.
- **F5. Claim time is NIC; every latency here is an upper bound.** `burst/supervisor.py:102-106` drops the note event `at` (re-read 2026-12-14), and the claim path (:93-94) stamps nothing client-side, so per-row `claimed_at`, SEEN and READY instants cannot be read from this clone. filed→landed is reported as the upper bound and is never pooled with a hub clock; the hub landing window (12:01:09-43Z, tier B) and the git committer window (11:58:01-48Z, tier M) are never mixed, per `studies/git23-verdict-wave7-ordering-1214.md:102` (2026-12-14).
- **F6. The wave-7 cohort median hides the pickup structure.** All-15 median 1 451 s (24.18 min) is only fast because 8 of the 15 rows are same-cycle refills at pickup idx 2; the other 7 sit at idx 7-14 and contribute 1 132.2 of the cohort's 1 323.3 seat-minutes (85.6%). Re-baseline per subset per `studies/git2-refill-claim-latency-wave6-1214.md` F3 (2026-12-14).

## Ranked recipe (winner named; deciding numbers cited)

Weights: refill claim latency 0.40, measurability 0.25, no-duplicate safety 0.20, simplicity 0.15. Scores 1-5.

| Rank | Rule | Latency | Meas. | No-dup | Simple | Weighted |
|---|---|---|---|---|---|---:|
| 1 (WINNER) | **Pickup-guaranteed refill: file the refill in the same cycle as the emptying event (the wave-6 rule) and guarantee pickup — a refill row unclaimed after the first train after filing is escalated (re-filed to a live seat, or pushed to the head of the queue) so it never survives more than one train.** Deciding numbers: pooled refill lag = −14.35 + 15.69 × pickup_idx, R2 = 0.989 (n=58, 2026-12-14); pickup idx 2 median 23.95 min (n=8, fill18) vs idx 13-20 median 239.70 min (n=9 landed, fill23) and 6/15 fill23 rows with no commit at 342+ min (2026-12-14T18:06:54Z freeze); wave-7 refill n=8 all at idx 2 vs carried n=7 at idx 7-14, ratio 6.62x. Every extra train survived costs one train period (median 14.98 min, n=22). | 5 | 5 | 4 | 4 | **4.60** |
| 2 | **Filing-freshness refill only (the wave-6 winner, re-run on wave-7).** Deciding numbers for: wave-7 refill rows land in 23.95 min median (n=8) vs 158.63 for carried (n=7) — the lever is real and it held for fill18. Deciding numbers against: fill23 was filed equally fresh (12:13:40-14:00Z, a 20 s window) and lands at 239.70 min median with 6/15 unlanded, so freshness alone does not bound the latency. Keep as the necessary first half, never as the whole rule. | 3 | 5 | 5 | 5 | **4.25** |
| 3 | **Train-capacity expansion (land more rows per train).** Deciding numbers against: the wave-7 train carried 15 rows in 47 s and train sizes run to 15 with a median of only 3 (n=25 trains, 2026-12-14), so a train can absorb 5x its median load; the binding constraint is which rows are on a train, not how many a train can take. | 2 | 4 | 3 | 3 | **2.95** |
| 4 (REJECTED) | **File refills on the engine `Feed:` cadence instead of on the emptying event.** Deciding numbers against: `Feed:` gaps median 1 795.5 s (29.9 min, n=10, 2026-12-14, `tests/test_git48_landed_seat_refill_lag_1214.py:323-328`) vs probe/event-coupled filing at 27-83 s (n=3 precedents, 2026-12-14); and the wave-7 rows show the cost is per train survived (15.69 min, R3), so a 30-min feed cadence adds 2 trains — ~31 min — to every refill it touches. | 1 | 5 | 3 | 4 | **2.90** |
| 5 (REJECTED) | **Wait for the next train tick.** Deciding numbers against: 6/15 fill23 rows had no commit after 20+ trains at the 2026-12-14T18:06:54Z freeze; under the F1 line each of them is projected ≥ 352 min. A wait rule has no upper bound in the measured data. | 1 | 3 | 2 | 5 | **2.45** |

Arithmetic: rank 1 = 5*.40 + 5*.25 + 4*.20 + 4*.15 = 4.60; rank 2 = 3*.40 + 5*.25 + 5*.20 + 5*.15 = 4.25; rank 3 = 2*.40 + 4*.25 + 3*.20 + 3*.15 = 2.95; rank 4 = 1*.40 + 5*.25 + 3*.20 + 4*.15 = 2.90; rank 5 = 1*.40 + 3*.25 + 2*.20 + 5*.15 = 2.45.

**Winner: Option 1 — pickup-guaranteed refill.** The wave-6 winner's first half (file at the free event, ranked by gain per cost, one row per emptied seat) is confirmed by wave-7's fill18 rows: 8/8 landed within 30 min at pickup idx 2. Its missing second half is a pickup guarantee, and wave-7's fill23 batch is the evidence: same-freshness filing, 10x worse latency (239.70 min median, 6/15 unlanded ≥ 342 min) because the rows survived 13-20 trains while their seats sat idle with zero intervening landings. Since each extra train costs a measured 15.69 min (R3), the escalation threshold is one train: a refill row unclaimed after the first train following its filing has already spent its budget.

### Winner recipe (first step first)

1. **Trigger on the free event, same cycle** (unchanged from wave-6): a LANDED note for a seat starts that seat's refill immediately — recount, then file — so the row is at most one cycle old at filing.
2. **Add the pickup guarantee, threshold one train.** When a refill row survives the first landing train after its filing unclaimed, escalate it: re-file to a live seat or push it to the head of the queue. Measured cost of skipping this: 15.69 min per train survived (n=58, R2 0.989); measured cost of the gap at the freeze: 239.70 min median and 6/15 rows unlanded (R5).
3. **Keep the train as the unit, not the tick.** A train can carry 15 rows in 47 s (wave-7), so capacity is not the constraint; the rule targets which rows are on the next train, not how many it takes (R6).
4. **Stamp every refill filing with the emptying event it answers** (seat, event instant, filing instant) so pickup index is computable per row next cycle — this study had to reconstruct it from committer trains (R3).
5. **Publish the two headline numbers at each freeze:** refill rows landed at pickup idx ≤ 2 (rate) and refill rows unclaimed after one train (count). Both are readable from the same records this study used.

### Measurable check (next cycle, against 2026-12-14 baselines)

- Refill rows landed at pickup idx ≤ 2: ≥ 90% of a fill batch within 30 min of filing (fill18 baseline 8/14 = 57.1% at idx 2, all 14 within 83.30 min).
- Refill rows unclaimed after one train: 0 (fill23 baseline 6/15 unclaimed at ≥ 342 min, 2026-12-14T18:06:54Z freeze).
- Median fill-batch filed→landed ≤ 30 min (fill18 baseline 24.16 min, n=14; fill23 baseline 239.70 min, n=9 landed, censored).
- Slope refit: lag = a + b × pickup_idx with R2 ≥ 0.98 and b within 10% of 15.69 min (n≥58).
- No refill row older than one train at claim time: filed→landed for refill rows ≤ one train period after the first (baseline max 24.18 min, n=8).

## Limits / unscanned scope (stated honestly)

- **Claim time is NIC.** Per-row `claimed_at`, SEEN and READY instants are not in this clone (`burst/supervisor.py:102-106` drops the note event `at`, and the claim path at :93-94 is a bare POST, re-read 2026-12-14). Every latency here is filed→landed, an upper bound on claim latency; the gap between claim and land is work plus commit and is not separated.
- **Hub LANDED instants are NIC and never pooled with the git clock.** The brief's hub window 12:01:09-43Z (34 s) and the measured committer window 11:58:01-48Z (47 s) describe the same 15 rows with a 175-188 s commit→hub delay (`studies/git23-verdict-wave7-ordering-1214.md:102`, 2026-12-14). Both are quoted with their tier and never mixed; committer order is never quoted as hub order.
- **Pickup index is a proxy built from committer trains, not a hub claim event.** A "train" is a committer cluster separated by > 300 s; a row's pickup index counts train starts in [filed, landed]. If a seat claimed a row and then sat on it for a long turn, the proxy still counts the train that finally carried the commit. The F1 regression is therefore a statement about observable landing latency, and its R2 (0.989, n=58) is measured on that proxy.
- **Censored cells.** The 6 unlanded fill23 rows (seats git8, git17, git24, git41, git42, git50) have no commit at the 2026-12-14T18:06:54Z freeze and are reported as censored lower bounds (≥ 342 min), never as points; the 9 landed fill23 rows are the only fill23 rows that can enter the regression. If those 6 land later the pooled slope should be refit, not assumed.
- **Small-n cells.** Wave-7 refill n=8, carried n=7; several pooled pickup-index cells have n=1-2. Medians there are descriptive. The load-bearing comparisons (refill n=8 vs carried n=7 on one day's clocks; pooled regression n=58; fill18 vs fill23 same-freshness contrast) are all measurable.
- **Unscanned:** per-row claim/SEEN/READY stamps and per-row HELP/verdict note instants (NIC); the 12 HELP-blocked originals (cited per brief, not edited or re-judged); whether the 6 unlanded fill23 rows are blocked, unclaimed or mid-turn (hub-only); engine `Feed:` attribution for the fill23 filing (this study measures filing instants and train pickup, not filer identity); sibling cycle396 topics — claimed→land cycle time (git12), seat claim age distribution (git15), blocked-seat recovery (git16, git21), verdict cluster timing and ordering (git17, git23), READY→land speed (git24), squash share (git26), FIX→landed recovery (git30), seat pace (git41), FIX→READY→LANDED paths (git46, git50), double-landing rework (git8) — cited where they touch this question, not re-measured, not duplicated.
- **Freeze:** all counts as of 2026-12-14T18:06:54Z by the last commit in this checkout; this checkout's origin/main tip at the time of the run is later than the wave-7 train, and no wave-7 commit is missing from `--all`.

## Sources (dated; ≥5 required)

| # | Source | Date | Tier | Used for |
|---|---|---|---|---|
| S1 | Brief of row `t_2612141213597ee03c` (15 wave-7 landings at 12:01:09-43Z, seat list git2,5,6x2,8,9,15,17,21,23,24,26,30,41,50 incl. 8 fill18 rows; probe mix claimed35/todo3/blocked12; blocked12 seat list) | 2026-12-14 | B | Row set, windows, probes, allocation |
| S2 | `git log --all` commits for the 15 wave-7 rows, committer 11:58:01-48Z (47 s train) | 2026-12-14 | M | Landed stamps, R1/R2/R6 |
| S3 | Row-id decodes: t_261214113428799680/29e4e91/449509e6b/4549c20c/44015f7f8/431eb534f/434658719/43729bf0d = filed 2026-12-14T11:34:28-49Z; t_2612140843380624d6 = 08:43:38Z; t_26121408240197b49c = 08:24:01Z; t_261214091939141a65 = 09:19:39Z; t_261214091943e44c84 = 09:19:43Z; t_261214092333d1b88a/67b5c8 = 09:23:33Z; t_2612141022289f38e1 = 10:22:28Z; fill23 rows t_26121412134xxxxxx/4002419f6 = 12:13:40-12:14:00Z | 2026-12-14 | D | Filed stamps, R1/R5 |
| S4 | `studies/git2-refill-claim-latency-wave6-1214.md` (2026-12-14): wave-6 refill median 1 484 s (24.7 min, n=5) vs stale 6 675 s (111.3 min, n=8), ratio 4.5x | 2026-12-14 | P | Precedent ratio, cohort re-baseline rule |
| S5 | `tests/test_git48_landed_seat_refill_lag_1214.py:222-223,269-274,309-314,323-328` (2026-12-14): tier-D decode wording; probe→filing 46-83 s; `Feed:` gaps median 1 795.5 s (n=8) | 2026-12-14 | P/M carrier | Decode method, feed band, recipe rank 4 |
| S6 | `burst/supervisor.py:93-94,102-106` (re-read 2026-12-14): claim POST stamps nothing; `notes_of` drops the event `at` | 2026-12-14 | code | NIC boundary for claim time, F5 |
| S7 | `studies/git15-seat-claim-age-distribution-wave7-1214.md:3,132,140` (2026-12-14): wave-7 probe 2026-12-14T12:01:00-12:02:00Z, claimed35/todo3/blocked12; commit→hub bracket [132, 239] s | 2026-12-14 | B | Row set, probe mix |
| S8 | `studies/git23-verdict-wave7-ordering-1214.md:96-106` (2026-12-14): committer window 11:58:01-48Z vs hub window 12:01:09-43Z, commit→hub 175-188 s; hub order unassigned | 2026-12-14 | M/B | Window alignment, clock-pooling prohibition |
| S9 | `studies/git30-fix-landed-recovery-wave7-1214.md:142` (2026-12-14): wave-7 all-15 filed→squash median 1 451 s (24.2 min), range 1 396-12 872 s | 2026-12-14 | P | Independent cross-check, R1 |
| S10 | `studies/git2-post-land-refill-source-wave-1214.md:71-89` (2026-12-14): probe→filing 27 s (n=1), precedents 46-83 s; `Feed:` gaps median 1 795.5 s (n=10), range 901-3 642 s | 2026-12-14 | B/M | Source attribution, recipe rank 4 |
| S11 | `studies/zero-seat-recovery-1210.md` (2026-12-12): event-triggered census-before-file 4.70 vs periodic wave 3.95 | 2026-12-12 | P | Recipe rubric precedent |
| S12 | `studies/git13-claim-latency-scoreband-1214.md:44-59` (2026-12-14): censoring rule — an unobserved leg is a lower bound, never a point | 2026-12-14 | D method | Censoring wording, R5 |

## FILES

- studies/git42-refill-claim-latency-wave7-1214.md (new, only changed file)

## CHECK

`test -f studies/git42-refill-claim-latency-wave7-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git42-refill-claim-latency-wave7-1214.md) -ge 5 && python3 -m pytest -q`