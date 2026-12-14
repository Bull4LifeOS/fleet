# SL-GOAL study: wave-38 refill claim latency — wave-38 is a 5-row drain train (0/5 same-cycle); refill latency stays pickup (10.51 + 14.28 × idx, R2 = 0.9865, n = 5); the wave-32 blocked-HELP residual (+11.61 min) did not reproduce (−1.64 min, n = 3); the emptying→refill filing leg fell to 471 s (fastest since cycle397), so pickup is now the whole latency (git2, fill5 cycle449)

Slug: `git2-refill-claim-latency-wave38-1214`. Seat: git2. Row: `t_2612142121409a366f`. Cycle: 449 fill5. Study date: 2026-12-14.
Freeze: 2026-12-14T21:43:58Z — the newest commit in `git log --all` when this file's numbers were read (`985c78b` git31, fill8-cycle434). The fleet is live; every later commit is context, never re-read into a table below.

FILES: studies/git2-refill-claim-latency-wave38-1214.md (new, this file only)

## STUDY note (FIRST-GO, written before the first body line of this file)

The kit preamble names `tools/test_study_door.py` as this note's check; `find . -name "*study_door*"` returns nothing in this checkout (measured 2026-12-14 before the first edit: `tools/` holds only `study_freshness_check.py`), so per in-tree precedent (`studies/git2-refill-claim-latency-wave6-1214.md:9-11`, 2026-12-14) the note ships inside the deliverable:

- **ASKS**: refill claim latency on wave-38 — for the 5 rows that emptied the 5 seats this row's batch refills (git1,2,3,4,10; brief: landed git 2026-12-14T21:16:10-20Z, proofs PASS), how long from each row's filing (tier D row-id decode) to its landing (tier M commit), split carried/fresh and by whether the seat holds a HELP-blocked original; whether wave-38 reproduces the pickup-index law and the wave-32 blocked-seat residual; and which rule cuts the latency. Deliverable is one new file `studies/git2-refill-claim-latency-wave38-1214.md`; no engine/bot code, no other study touched.
- **BEST**: reuse-after-audit, then measure the new wave. The filed→landed form, the refill/carried split, the bands and the tier discipline are owned by `studies/git2-refill-claim-latency-wave32-1214.md` (2026-12-14, this seat's wave-32 row) and `studies/git2-refill-claim-latency-wave6-1214.md` (2026-12-14); the pickup-index law `lag = −14.35 + 15.69 × idx`, R2 = 0.989 (n = 58) and the fill23 alarm by `studies/git42-refill-claim-latency-wave7-1214.md` (2026-12-14); the wave-numbering key, the commit→hub bracket [136, 212] s and the probe-mix comparison by `studies/git15-seat-claim-age-distribution-wave30-1214.md` (2026-12-14); the tier-D decode by `tests/test_git48_landed_seat_refill_lag_1214.py:222-223` (2026-12-14). Gaps only this file fills: (1) no wave-38 cohort file exists (stand-down checked: `ls studies/ | grep git2-refill-claim-latency-wave38` empty before the first edit); (2) the wave-32 blocked-HELP-original pickup residual (+11.61 min mean, n=3) has never been re-measured on a second wave; (3) the emptying→refill filing leg has never been measured below 419 s — the 471 s leg here is the series' third point and its fastest since cycle397; (4) the batch's own state at its freeze has never been reported *before* the one-train budget line (fill8-cycle439 was already past it at its freeze).
- **DATA**: measured 2026-12-14 in this checkout from `git log --all` (committer stamps → UTC, tier M) and row-id decodes `t_YYMMDDHHMMSS` = filed second UTC (tier D). Hub facts (wave-38 probe claimed17/todo29/blocked15; zero-open git1,2,3,4,10; doubles git9,10,13,14,16,19,21,24,27,34,40,41,42; blocked15/14-seat HELP originals; hub landing window 21:16:10-20Z; scoped landed ≥1836, 5 new since 21:13:28Z) are brief-stated (tier B). Per-row `claimed_at`, SEEN and READY note instants are not in this clone (`burst/supervisor.py:93-94,102-106` drops the note event `at`; the claim POST at :93-94 stamps nothing), so claim latency is censored at filing and filed→landed is its upper bound. BASE = 606b1c1 (`SL-GOAL study git41 seat-wave7-pace [fill23-cycle396]` at 2026-12-14T21:29:23Z, the merge-base of this branch and main).
- **PLAN**: (1) read the prior work named below; (2) define the wave-38 landing cohort, its time fields and bands; (3) measure filed→landed for the 5 cohort rows, split carried/fresh and blocked/clean; (4) refit the pickup-index law on the cohort and re-test the wave-32 blocked residual; (5) read the emptying→refill pipeline legs (filing leg, relay); (6) read the fill5-cycle449 batch against the same law at the freeze; (7) name the winning rule with deciding numbers; (8) state limits/unscanned scope; (9) checker runs the brief CHECK, the freshness tool and the full suite.
- **DONE-10/10**: file exists; ≥5 dated citations; results tables with n + medians/rates and a regression with its R2; ranked recipe with named winner and deciding numbers; limits/unscanned stated; `git status` shows only this file (the pre-existing unstaged harness `opencode.json` edit is not row work and is never staged); full suite green.

## Question

At the wave-38 probe (2026-12-14, brief-stated: claimed17/todo29/blocked15; zero-open git1,2,3,4,10) the engine filed fill5-cycle449, one replacement row per emptied seat, this row among them. **Refill claim latency** for a row = filed (tier D) → landed (tier M), the upper bound on claim latency because a row cannot land before it is claimed. This study measures, on the wave-38 cohort — the 5 rows that emptied the refilled seats:

1. the filed→landed distribution of the 5 wave-38 landings (median, range, sum seat-minutes) and its carried/fresh and blocked/clean splits;
2. whether the wave-38 train carried any same-cycle refill (the drain composition), and what the landed rows were;
3. whether the wave-38 landings reproduce the pickup-index law measured on wave-7 (`lag = −14.35 + 15.69 × pickup_idx`, R2 = 0.989, n = 58, 2026-12-14) and whether the wave-32 blocked-HELP-original residual (+11.61 min mean, n=3) reproduces;
4. the emptying→refill pipeline legs (filing leg, commit→hub relay) against their measured precedents;
5. the state of the fill5-cycle449 batch itself against the same law at the freeze;
6. which rule cuts the latency, with the deciding numbers.

Claim time itself is hub data (NIC); filed→landed is the measurable upper bound and is never pooled with a hub clock.

## Prior work read (named, read 2026-12-14 before writing)

1. `studies/git2-refill-claim-latency-wave32-1214.md` (cycle439 fill8, 2026-12-14) — this seat's wave-32 row: the direct precedent (same metric, same tiers, same bands). Wave-32 cohort median 6 263 s = 104.38 min (n=8); carried/fresh 3.02x; cohort fit −22.02 + 20.33 × idx, R2 = 0.9892 (n=8); blocked-HELP-original residual +11.61 min mean (n=3) vs clean −7.17; landing→filing leg 712 s; fill8's 7/8 siblings censored at 59.6 min, idx ≥ 5. Reused as the form, the bands, the blocked cross-cut and the alarm baseline.
2. `studies/git2-refill-claim-latency-wave6-1214.md:77-78,81,91,111` (cycle394, 2026-12-14) — this seat's wave-6 row: refill median 1 484 s (24.7 min, n=5) vs stale 6 675 s (111.3 min, n=8), 4.5x; probe→filing 27 s (n=1, 2026-12-14T10:22:25Z). Reused as the fast-leg definition (≤ 1 800 s) and the refill/stale split baseline.
3. `studies/git42-refill-claim-latency-wave7-1214.md:110,138,140,142,158` (cycle396 fill23, 2026-12-14) — pooled OLS `lag (min) = −14.35 + 15.69 × pickup_idx`, R2 = 0.989 over n = 58 refill rows; median train gap 14.98 min (n=22); the fill23 alarm (9 landed at idx 13-20, median 239.70 min; 6/15 unlanded ≥ 342 min at the 2026-12-14T18:06:54Z freeze); the pickup-guaranteed-refill winner; the > 300 s train definition, kept identical here. Reused as the law under test and the alarm baseline.
4. `studies/git15-seat-claim-age-distribution-wave30-1214.md:3,126,140` (cycle436 fill7, 2026-12-14) — the wave-numbering key (the zero-open seat list matches the landing train; wave-30 = the 18:58:45Z train), the commit→hub-land bracket [136, 212] s (wave 8) with prior points 139-181 s (wave 5) and 159 s (wave 6 git2), and the hub-lags-~2-3.5-min finding. Reused for the wave key, the relay bracket and the clock-alignment method.
5. `studies/git8-double-landing-wave37-rework-1214.md:11,28,45,81` (cycle446 fill2, 2026-12-14; commit `17cd0ff`, read via `git show` since this file is not in this checkout) — wave-37 = the 3-seat train 20:43:35-40Z (git8, git26, git1) with hub window 20:46:21-27Z, relay bracket [161, 172] s; the fill-batch filing-leg series 419 s (fill6-cycle397) and 473 s (fill2-cycle446) vs 668 s (fill6-cycle435); git8's per-seat leg 478 s the fastest measured refill-filing lag. Reused as the adjacent-wave anchor (wave-37 → wave-38), the relay point and the filing-leg series.
6. `studies/git23-verdict-wave7-ordering-1214.md:102,111` (2026-12-14) — committer order is never quoted as hub order; the 175-188 s commit→hub delay is a relay offset, never a per-row clock. Reused for the window-alignment prohibition.
7. `burst/supervisor.py:93-94,102-106` (re-read 2026-12-14) — `notes_of` keeps only `{by, note}` and drops the event `at`; the claim path is a bare POST with no client-side timestamp. Reused as the NIC boundary for every claim/SEEN/READY instant.
8. `studies/zero-seat-recovery-1210.md:263-273` (2026-12-12) — event-triggered census-before-file scored 4.70 vs periodic fill 3.95; zero spells 1 143.1-1 168.4 min. Reused as the recipe-rubric precedent and the cost-of-waiting bound.
9. `tests/test_git48_landed_seat_refill_lag_1214.py:222-223` (2026-12-14) — the tier-D decode wording ("first 12 digits of `t_…` are `YYMMDDHHMMSS` UTC, the filing second"). Reused for the decode method.

## Method

Tiers: **M** = measured in git this run (committer stamps → UTC); **D** = row-id decode (first 12 digits of `t_…` are `YYMMDDHHMMSS` UTC, the filing second); **B** = brief/hub-stated, not re-measurable in clone; **NIC** = not in clone.

- **Row set (wave-38 cohort, n=5):** the 5 landing commits in the single train 2026-12-14T21:13:37-49Z (span 12 s), seats git1, git2, git3, git4, git10 — exactly the brief's zero-open list (tier B). A "seat commit" is a landing commit whose subject carries `(burst agent gitN, row t_…)`; this definition reproduces the wave-32 train exactly (the same 8 shas as `studies/git2-refill-claim-latency-wave32-1214.md` S2, 2026-12-14). Wave-numbering key: the brief's hub window 21:16:10-20Z follows the commit train by the measured relay (~141 s at the window's open), the adjacent wave-37 train (20:43:35-40Z, seats git8, git26, git1) is anchored by `studies/git8-double-landing-wave37-rework-1214.md:28` (2026-12-14) whose hub window 20:46:21-27Z gives relay [161, 172] s, and the evening trains run at the measured 15.0-min cadence. All 5 commits are ancestors of BASE 606b1c1 (verified per-sha this run).
- **Filed stamps (tier D):** row-id decode per row, listed in R1.
- **Landed stamps (tier M):** committer date → UTC per commit, listed in R1. The brief's hub-landing window (tier B) is quoted as a window, never as a per-row landed instant.
- **Metric:** refill claim latency = landed (M) − filed (D), seconds and minutes per row; reported as an upper bound on claim latency because claim ∈ [filed, landed] by construction.
- **Bands (kept identical for comparability):** fresh = filed→landed ≤ 6 000 s (100 min); carried = > 6 000 s. Fast = ≤ 1 800 s (30 min), the wave-6 fast-leg definition.
- **Blocked cross-cut:** a seat is *blocked-original* if the brief's blocked list (HELP originals, tier B) names it: git1, git2, git10 of the 5. The originals are cited, never re-judged.
- **Pickup index (proxy):** for a row, the number of landing-train starts s with filed ≤ s ≤ landed, where a train is a cluster of seat commits separated by > 300 s (git42's definition, kept identical).
- **Pooled fill-row set (n=201):** every distinct landing commit on 2026-12-14 whose subject carries `[fill<k>-cycle<c>]` — every engine fill-batch row that landed today (cycles 354-446, 49 batches). Each row contributes (pickup index, lag).
- **Statistics:** median (middle value for odd n, mean of the two middles for even n), min/max, sum seat-minutes (Σ lag / 60), rates, and ordinary least squares of lag on pickup index with its R2, all computed this run with stdlib arithmetic; landing commits deduplicated by sha.
- **Freeze:** 2026-12-14T21:43:58Z (newest commit in `git log --all` when the numbers were read). Rows without a commit by the freeze are censored lower bounds, never points.

## Results

### R1 — Wave-38 filed→landed distribution (n=5, tier D→M)

| Seat / row | Batch / class | Filed (D) | Landed (M) | Lag (s) | Lag (min) | Pickup idx | HELP original |
|---|---|---|---|---|---:|---:|---|
| git3 `t_2612141933265891fb` | fill9-cycle438 refill (wave-31 seats) | 2026-12-14T19:33:26Z | 2026-12-14T21:13:37Z | 6 011 | 100.18 | 6 | no |
| git2 `t_26121419412680cdec` | fill8-cycle439 refill (wave-32 seats) | 2026-12-14T19:41:26Z | 2026-12-14T21:13:40Z | 5 534 | 92.23 | 6 | **yes** |
| git4 `t_261214183932e1e93b` | SL-X kit row (I-s03-unready-brief) | 2026-12-14T18:39:32Z | 2026-12-14T21:13:43Z | 9 251 | 154.18 | 10 | no |
| git1 `t_261214190822a4d2c9` | SL-A kit row (A-c12-free-model-price-check) | 2026-12-14T19:08:22Z | 2026-12-14T21:13:46Z | 7 524 | 125.40 | 8 | **yes** |
| git10 `t_261214185629c6aef7` | fill6-cycle435 refill (wave-29 seats) | 2026-12-14T18:56:29Z | 2026-12-14T21:13:49Z | 8 240 | 137.33 | 9 | **yes** |
| **All (n=5)** | — | — | — | **median 7 524 = 125.40 min** | min 5 534, max 9 251 | median 8 | 3 yes / 2 no |

Commits: `03df352` (git3), `edd0755` (git2), `2dfc7c6` (git4), `5a2961e` (git1), `2d36206` (git10); all 5 verified ancestors of BASE 606b1c1 this run. Sum 36 560 s = 609.3 seat-min. Three of the five landings are themselves engine fill-batch refills for **older** waves (29, 31, 32 — six to nine waves back); the other two are kit rows (SL-A, SL-X). The freshest row was filed 19:41:26Z — 62.2 min before wave-37's train (20:43:35Z) and 92.23 min before its own landing. **Wave-38 is a drain wave: 0/5 landings is a same-cycle refill.**

### R2 — Subset splits (tier D→M)

| Subset | n | Seats | min (min) | median (min) | max (min) | Sum seat-min | Fast (≤30 min) |
|---|---:|---|---:|---:|---:|---:|---:|
| Fresh (≤6 000 s) | 1 | git2 | 92.23 | **92.23** | 92.23 | 92.2 | 0/1 |
| Carried (>6 000 s) | 4 | git3, git1, git10, git4 | 100.18 | **131.37** | 154.18 | 517.1 | 0/4 |
| **All wave-38** | **5** | — | 92.23 | **125.40** | 154.18 | 609.3 | 0/5 (0%) |
| Blocked-original seats | 3 | git2, git1, git10 | 92.23 | **125.40** | 137.33 | 355.0 | 0/3 |
| Clean seats | 2 | git3, git4 | 100.18 | **127.18** | 154.18 | 254.4 | 0/2 |
| Fill-batch refill rows in cohort | 3 | git3, git2, git10 | 92.23 | **100.18** | 137.33 | 329.8 | 0/3 |
| Kit/plan rows | 2 | git4 (SL-X), git1 (SL-A) | 125.40 | **139.79** | 154.18 | 279.6 | 0/2 |

Deciding ratios: carried/fresh = 131.37 / 92.23 = **1.42x** — the band is knife-edge: the only fresh row is git2's at 5 534 s, and the fastest carried row (git3) crossed the 6 000-s line by **11 s** (6 011 s). Blocked-original/clean = 125.40 / 127.18 = **0.99x** — the wave-32 blocked premium is gone this wave (F4). The four carried rows hold 517.1 of the cohort's 609.3 seat-minutes (**84.9%**, up from wave-32's 80.7%), so the all-5 median (125.40 min) is a blend of two populations — re-baseline per subset (`studies/git2-refill-claim-latency-wave6-1214.md` F3, 2026-12-14).

### R3 — Refill latency is a linear function of trains survived (cohort n=5, tier D→M)

| Pickup idx | n | Seat | Measured lag (min) | Fitted (min) | Residual (min) |
|---:|---:|---|---:|---:|---:|
| 6 | 2 | git3, git2 | 100.18, 92.23 | 96.17 | +4.01, −3.94 |
| 8 | 1 | git1 | 125.40 | 124.72 | +0.68 |
| 9 | 1 | git10 | 137.33 | 139.00 | −1.66 |
| 10 | 1 | git4 | 154.18 | 153.27 | +0.91 |

Ordinary least squares over all 5 rows: **lag (min) = 10.51 + 14.28 × pickup_idx, R2 = 0.9865**. The slope is one train period and the fit reproduces, on the wave-38 cohort alone, the three in-tree references:

| Fit | Slope (min/train) | Intercept | R2 | n |
|---|---:|---:|---:|---:|
| This study, wave-38 cohort (2026-12-14) | 14.28 | 10.51 | 0.9865 | 5 |
| This study, wave-32 cohort (`studies/git2-refill-claim-latency-wave32-1214.md`, 2026-12-14) | 20.33 | −22.02 | 0.9892 | 8 |
| git42 pooled (2026-12-14) | 15.69 | −14.35 | 0.989 | 58 |
| This run, fill rows landed ≥ 18:00Z | 19.83 | −6.31 | 0.9693 | 64 |
| This run, all fill rows landed 2026-12-14 | 16.84 | 10.97 | 0.7869 | 201 |

Residual structure by the blocked cross-cut: the three blocked-original seats (git1, git2, git10) sit at **+0.68 / −3.94 / −1.66** min (mean **−1.64**), the two clean seats at **+4.01 / +0.91** (mean **+2.46**). Gap between the means: **−4.10 min** (blocked below clean) — the wave-32 reading was +18.78 min (blocked above clean, n=3 vs n=5). Every extra train survived costs one train period; the median measured gap between train starts today is 15.03 min (n=58, R4).

### R4 — Cadence and pipeline legs (tier M, measured this run)

| Measure | Value | n |
|---|---|---:|
| Landing trains 2026-12-14 | 59 trains (32 since 12:00Z) | — |
| Median gap between train starts | 15.03 min (since 12:00Z: 15.03, range 14.25-59.77; evening ≥ 18:00Z: 15.17, range 14.25-30.03) | 58 gaps |
| Long gaps ≥ 30 min today | 7 (30.0, 30.1, 30.3, 32.1, 44.9, 45.1, 59.8 min) — the idx-1 tax | 7 |
| Wave-37 train (git8, git26, git1) end 20:43:40Z → wave-38 first landing 21:13:37Z | 29.95 min | 1 |
| Wave-38 train span (5 seats) | 12 s (21:13:37-49Z) | 1 |
| Last wave-38 landing 21:13:49Z → BASE 606b1c1 21:29:23Z | 15.57 min | 1 |
| Commit→hub relay (wave-38) | hub window 21:16:10-20Z opens 141 s after the train's last commit (21:13:49Z) | 1 |
| Commit→hub bracket (prior waves) | [136, 212] s (wave 8); 139-181 s (wave 5); 159 s (wave 6 git2); 175-188 s (wave 7); [161, 172] s (wave 37) | 5 waves |
| Last wave-38 commit 21:13:49Z → fill5-cycle449 filing 21:21:40Z | **471 s = 7.85 min** | 1 |
| Probe→filing bracket (wave-38) | hub window closes 21:16:20Z; filing 21:21:40Z → probe→filing ∈ **[0, 320] s** | 1 |
| Fill-batch filing-leg series | 419 s (fill6-cycle397); 473 s (fill2-cycle446); **471 s (fill5-cycle449)**; 668 s (fill6-cycle435); 712 s (fill8-cycle439) | 5 batches |

The 471-s filing leg is the third-fastest measured and the fastest since cycle397: the emptying→refill pipeline is no longer the bottleneck (F6). Probe→filing precedents (tier B probe window → tier D decode): 27 s (cycle392, git2's wave-6 row), 46 s / 83 s (cycles 372/382), 282-290 s (cycle436, n=4), then the brief's [0, 320]-s bracket here — ≤ 1 train at the 15.03-min cadence, but the leg has grown ~10x from its 27-s floor and the bracket is the honest form.

### R5 — The fill5-cycle449 batch at the freeze 2026-12-14T21:43:58Z (tier D + tier M)

| Item | Value | Tier |
|---|---|---|
| Seats refilled (brief) | git1,2,3,4,10 (n=5) | B |
| This row's filing | t_2612142121409a366f → 2026-12-14T21:21:40Z | D |
| Sibling row ids / filed stamps | not in the brief, not in this clone (hub-side) | NIC |
| fill5-cycle449 commits in `git log --all` at the freeze | **0** (no cycle449 fill row has landed) | M |
| This row's age at the freeze | 22.30 min; trains survived since filing: 2 (21:29:23Z, 21:43:50Z) → pickup idx 2 (censored) | M |
| Projection for the batch at idx 2 | 17.03 min (git42 fit) / 33.35 (recent fit) / 39.07 (cohort fit) → landing ~21:38:43-22:00:46Z | derived |
| One-train budget line | idx-2 pooled median 23.84 min (n=20, R6); this row is 22.30 min old at the freeze — inside the fast leg, **not yet past the line**; censored, not proven | M+derived |
| Alarm contrast | fill8-cycle439 (wave-32 batch) at its freeze: 7/8 unlanded at 59.6 min, idx ≥ 5 — past the line. wave-38's batch is the first measured batch still **inside** the budget line at its freeze | 2026-12-14 |
| Doubles watch item | git10 is both a wave-38 emptied seat and on the brief's doubles list; its cohort row is the batch's slowest fill row (idx 9, 137.33 min) — a second claim on a just-refilled seat re-opens the wave-32 pattern | B |

### R6 — Pooled fill-row context (n=201 landed 2026-12-14, tier D→M, measured this run)

Every distinct landing commit today whose subject carries `[fill<k>-cycle<c>]` is an engine fill-batch row; n = 201 across 49 batches (cycles 354-446). Per-idx median lag:

| Pickup idx | n | Median lag (min) | min-max (min) |
|---:|---:|---:|---|
| 1 | 15 | 121.85 | 25.08-271.33 |
| 2 | 20 | 23.84 | 20.93-145.87 |
| 3 | 14 | 38.78 | 36.62-150.95 |
| 4 | 17 | 53.28 | 50.92-97.75 |
| 5 | 12 | 68.46 | 60.52-113.33 |
| 6 | 22 | 81.30 | 74.12-123.18 |
| 7 | 10 | 97.33 | 83.95-157.88 |
| 8 | 10 | 111.25 | 107.20-197.77 |
| 9 | 6 | 138.94 | 123.98-212.92 |
| 10 | 10 | 162.38 | 142.35-230.93 |
| 11-20 | 52 | 188.65-381.13 | 149.35-390.65 |
| 30-33 | 2 | 555.43-600.27 | — |

Batch-level reads: fill7-cycle436 (wave-30 refills): 6 landed at idx 2-10 (22.83-156.92 min); fill9-cycle438: git34 idx 3 (39.90 min), git3 idx 6 (100.18); fill8-cycle439: git2 idx 6 (92.23); fill4-cycle440: git16 idx 3 (37.37); fill2-cycle446: git8 idx 3 (52.33); fill8-cycle434: git31 idx 12 (180.40). The idx-1 cell (median 121.85 min, n=15) remains the long-gap tax: 7 gaps ≥ 30 min today (R4), and a row filed late in a train period waits out one of them. The cohort's idx-6 rows (100.18, 92.23 min) sit above the pooled idx-6 median (81.30, n=22); its idx-8/9/10 rows bracket theirs (125.40 vs 111.25; 137.33 vs 138.94; 154.18 vs 162.38).

## Findings

- **F1. Wave-38 is a drain wave, second consecutive after wave-32 — and every wave since wave-29 in this seat's series.** Five seats emptied; three of the five landings were themselves fill-batch refills for waves 29/31/32 (six to nine waves back), and **0/5 was a same-cycle refill** — the freshest cohort row was filed 62.2 min before wave-37 emptied and 92.23 min before its own landing. A fleet reading the all-5 median (125.40 min) as "the refill latency" prices the wrong population: the only fresh row (≤ 6 000 s) is git2's, at 92.23 min — and git2's seat is HELP-blocked; git3 crossed the 6 000-s band by 11 s.
- **F2. On wave-38's own cohort, refill claim latency is pickup.** lag = 10.51 + 14.28 × pickup_idx, R2 = 0.9865 (n=5). idx 6 lands in 92.23-100.18 min, idx 10 in 154.18 min. The slope sits between git42's pooled 15.69 (n=58) and this run's recent refit 19.83 (n=64, R2 = 0.9693); the all-day set (16.84, n=201, R2 = 0.7869) keeps the slope while the long tail drags R2 down. Filing age is a proxy for pickup index in this fleet, not the cause.
- **F3. The carried/fresh split persists, at a knife-edge band.** Carried median 131.37 min (n=4) vs fresh 92.23 min (n=1) = 1.42x; the fastest carried row (git3) crossed the 6 000-s line by 11 s (6 011 s); carried rows hold 84.9% of the cohort's seat-minutes (wave-32: 80.7%). Fast leg (≤ 30 min): 0/5. The split itself never failed across waves 6/7/32/38; its magnitude falls as the carried tail thins.
- **F4. The wave-32 blocked-HELP-original residual did not reproduce.** Wave-32: blocked seats +11.61 min mean above the line (n=3) vs clean −7.17, gap +18.78 min. Wave-38: blocked −1.64 min (n=3) vs clean +2.46 (n=2), gap −4.10 min. Pooled across the two waves the blocked residual is **+4.99 min (n=6)** — not separable from zero at these n. The blocked-seat escalation is demoted from rule to monitor; it is priced as unpriced, not disproven.
- **F5. All five seats emptied by the measured train; the relay is inside its bracket.** All 5 commits are ancestors of BASE 606b1c1, and the brief's hub window 21:16:10-20Z opens 141 s after the train's last commit — inside the standing [136, 212]-s bracket and next to wave-37's [161, 172] s. The emptying mechanism per seat (landing-emptied vs routed-out/lease-expired) is not resolvable in-clone; the hub event log that discriminates is NIC. The 3 HELP originals (git1, git2, git10) are cited per the brief, not edited and not re-judged.
- **F6. The emptying→refill pipeline is at its fastest measured; pickup is now the whole latency.** Last wave-38 commit → fill5 filing = 471 s (7.85 min), third point of the series 419/473/471 s and below cycle439's 712 s by 34%; probe→filing ∈ [0, 320] s. Since filing takes ≤ 8 min and each train survived costs 14.28-19.83 min (F2), the entire spread of refill claim latency is pickup, not filing freshness and not the probe.
- **F7. The batch at the freeze was inside its budget line — censored at the freeze, and the delivery read (second commit, below) closed it: the batch did NOT keep to the line.** 0/5 landed at the freeze; this row 22.30 min old with 2 trains survived (pickup idx 2), projected 17.03-39.07 min by the three fits against the idx-2 pooled median of 23.84 min (n=20). Delivery, measured on this row's second commit: all 5 rows landed past the one-train budget — landing merges/branch commits 22:28:59-22:36:46Z, pickup idx 3-4, lags 67.28-75.10 min (median 72.43 min, n=5, delivery note below). Contrast: fill8-cycle439's 7/8 siblings were past the ~24-min line at 59.6 min (idx ≥ 5) at its freeze; wave-38's batch joined them one cycle later rather than breaking the pattern.
- **F8. Claim instants remain NIC; every number here is filed→landed.** `burst/supervisor.py:102-106` drops the note event `at` and the claim POST (:93-94) stamps nothing (re-read 2026-12-14). Hub LANDED instants are NIC and never pooled with the git clock; committer order is never quoted as hub order (`studies/git23-verdict-wave7-ordering-1214.md:111`, 2026-12-14). git10 is the batch's doubles watch item: emptied at wave-38, doubled per the brief, and carrying the cohort's slowest fill row.

## Ranked recipe (winner named; deciding numbers cited)

Weights: refill claim latency 0.40, measurability 0.25, no-duplicate safety 0.20, simplicity 0.15 (git42's rubric, kept for comparability). Scores 1-5.

| Rank | Rule | Latency | Meas. | No-dup | Simple | Weighted |
|---|---|---|---|---|---|---:|
| 1 (WINNER) | **Pickup-guaranteed refill: file at the free event in the same cycle (the wave-6 rule, now the fastest measured leg) AND escalate a refill row past its one-train budget — re-file to a live seat or push it to the queue head.** Deciding numbers: cohort fit 10.51 + 14.28 × idx, R2 = 0.9865 (n=5, 2026-12-14); idx-2 pooled median 23.84 min (n=20) vs idx-20 381.13 min (n=4) — 16.0x; train gap median 15.03 min (n=58); filing leg 471 s (F6) so pickup is the whole spread; recent refit 19.83 min/train (n=64, R2 = 0.9693). Every extra train survived costs one train period, so the escalation threshold is one train (~24 min). | 5 | 5 | 4 | 4 | **4.65** |
| 2 | **Stamp the emptying class per seat from hub events (LANDED / routed-out / lease-expiry) before the fill decision, with the hub event id.** Deciding numbers for: the relay is inside its bracket (141 s, F5) but the mechanism per seat is NIC — two readings survive the record; stamping prevents mis-attributed fills and lets the blocked-seat residual (F4, +4.99 pooled, n=6) be priced or cleared next cycle. Against as a latency lever: it changes no pickup term. | 2 | 5 | 5 | 4 | **3.65** |
| 3 | **Keep probe→filing ≤ 120 s and alert on its drift.** Deciding numbers: 27 s → 46/83 s → 282-290 s → [0, 320] s bracket; filing legs 419/473/471/668/712 s. At the 15.03-min cadence the whole leg is ≤ 1 train, so it is hygiene, not the lever. | 2 | 4 | 5 | 5 | **3.55** |
| 4 | **Watch doubled seats that also just emptied (git10 this wave) before filing their refill.** Deciding numbers: git10 is on the brief's doubles list AND emptied at wave-38, and its cohort row is the batch's slowest fill row (idx 9, 137.33 min vs cohort median 125.40). A second claim on a just-refilled seat re-opens the wave-32 blocked pattern (F4). Cheap, and it is the only cross-cut with a live example this wave. | 2 | 4 | 5 | 5 | **3.55** |
| 5 | **Re-baseline per cohort, never quote the all-wave median.** Deciding numbers: the all-5 median 125.40 min blends 92.23-min and 154.18-min rows; 84.9% of the cohort's seat-minutes sit in 4 carried rows; the fresh/carried band is knife-edge (git3 at 6 011 s). Cheap and prevents the wrong price (F1, F3). | 2 | 4 | 4 | 5 | **3.35** |
| 6 (REJECTED) | **Escalate blocked-HELP-original seats' rows on a separate clock.** Deciding numbers against: the wave-32 premium (+11.61 min mean, n=3) read −1.64 min (n=3) on wave-38; pooled +4.99 (n=6), not separable from zero. A separate clock prices a signal that did not reproduce. | 1 | 3 | 3 | 4 | **2.55** |
| 7 (REJECTED) | **Wait for the next train tick / periodic-only fill.** Deciding numbers against: git47's row sat idx 20 (378.15 min, n=1) and git45's idx 33 (600.27 min, n=1); the idx-1 cell median is 121.85 min (n=15, the long-gap tax; 7 gaps ≥ 30 min today); fill23's 6/15 unlanded ≥ 342 min (2026-12-14T18:06:54Z). A wait rule has no upper bound in the measured data; periodic fill scored 3.95 vs 4.70 for event-triggered (`studies/zero-seat-recovery-1210.md:263-273`, 2026-12-12). | 1 | 3 | 2 | 5 | **2.30** |

Arithmetic: rank 1 = 5×.40 + 5×.25 + 4×.20 + 4×.15 = 4.65; rank 2 = 2×.40 + 5×.25 + 5×.20 + 4×.15 = 3.65; rank 3 = 2×.40 + 4×.25 + 5×.20 + 5×.15 = 3.55; rank 4 = 2×.40 + 4×.25 + 5×.20 + 5×.15 = 3.55; rank 5 = 2×.40 + 4×.25 + 4×.20 + 5×.15 = 3.35; rank 6 = 1×.40 + 3×.25 + 3×.20 + 4×.15 = 2.55; rank 7 = 1×.40 + 3×.25 + 2×.20 + 5×.15 = 2.30.

**Winner: Option 1 — pickup-guaranteed refill.** Wave-38 confirms both halves with one change of emphasis. The first half (file at the free event, same cycle) is fleet behaviour and is now at its fastest measured leg: landing → filing = 471 s (F6), in the 419-473-s fast group, so filing freshness no longer explains any of the spread. The load-bearing half is the pickup guarantee, priced by wave-38's own cohort: the same filing freshness lands in 92.23 min at idx 6 (git2) and 154.18 min at idx 10 (git4) — a 1.67x spread inside one cohort — and the pooled series extends it to 16.0x (idx 2 vs idx 20). Wave-38's batch is the first measured still inside the one-train budget line at its freeze (22.30 min, idx 2; F7) — the check of whether the rule was applied lands next cycle. Option 2 is sequenced with it (without stamped emptying classes the blocked residual stays unpriced, F4/F5), and option 4 is this wave's live example (git10).

### Winner recipe (first step first)

1. **Trigger on the free event, same cycle** (unchanged from wave-6): a LANDED / routed-out / lease-expiry flip for a seat starts that seat's refill immediately — recount, then file — so the row is at most one cycle old at filing. Wave-38's pipeline runs this leg in 471 s (F6); keep it.
2. **Add the pickup guarantee, threshold one train.** When a refill row is past its predicted idx-2 lag (~24 min at the measured 15.03-min cadence; idx-2 pooled median 23.84 min, n=20) unclaimed, escalate it: re-file to a live seat or push it to the queue head. Measured cost of skipping this: 14.28-19.83 min per train survived (three fits, F2); fill8-cycle439's 7/8 siblings crossed the threshold at ~20:05Z (F7 contrast). Wave-38's batch stands at 22.30 min / idx 2 at the freeze — the first batch measured before the line.
3. **Check doubled-and-emptied seats before filing their refill** (git10 this wave): a seat that just emptied and still holds a second open row gets its refill filed first or its double queued behind it, so a just-refilled seat cannot immediately re-open (F4 pattern, option 4).
4. **Stamp the emptying class per seat at the probe** (seat, class, hub event id, probe clock) so the attribution is read from hub events, never inferred from a scan window (F5).
5. **Keep probe→filing ≤ 120 s**; alert on the drift (F6's 419/473/471/668/712-s series is the baseline).
6. **Publish at each freeze:** refill rows at pickup idx ≤ 2 (rate), refill rows past one train (count), blocked-HELP seats' residual vs the fitted line, carried share of seat-minutes, and the latest probe→filing value.

### Measurable check (next cycle, against 2026-12-14 baselines)

- Same-cycle refill share of a landing wave ≥ 50% (wave-38 baseline 0/5; wave-32 baseline 0/8).
- Refill rows landed at pickup idx ≤ 2 within 30 min: ≥ 90% (pooled idx-2 median 23.84 min, n=20, R6).
- Refill rows unclaimed past their one-train budget (~24 min): 0 (wave-38 baseline, measured on delivery: **5/5 past** — median 72.43 min, idx 3-4; fill8-cycle439 baseline 7/8 past at 59.6 min). Two consecutive batches missed the line, so the check stands as the next cycle's target with the measured cost now priced.
- Blocked-HELP seats' residual vs the fitted pickup line within ±10 min mean (baseline +4.99 pooled, n=6; wave-38 −1.64, n=3).
- probe→filing ≤ 120 s (baseline [0, 320] s bracket; 471-s filing leg).
- Per-wave slope refit within 10% of 14.28 min/train with R2 ≥ 0.98 on n ≥ 5.

## Limits / unscanned scope (stated honestly)

- **Claim time is NIC.** Per-row `claimed_at`, SEEN and READY instants are not in this clone (`burst/supervisor.py:102-106` drops the note event `at`; the claim POST at :93-94 stamps nothing, re-read 2026-12-14). Every latency here is filed→landed, an upper bound on claim latency; the gap between claim and land is work plus commit and is not separated.
- **Hub clocks are NIC and never pooled with the git clock.** The wave-38 probe's instant, the 5 hub LANDED flips and the probe→filing leg are bracketed ([0, 320] s) from the measured relay (141 s, against the [136, 212]-s bracket of prior waves), never quoted as points; committer order is never quoted as hub order (`studies/git23-verdict-wave7-ordering-1214.md:111`, 2026-12-14).
- **The 4 sibling fill5 rows are censored, not measured.** Their row ids and filed stamps are hub-side (not in the brief, not in this clone); their commits live in separate worktrees pushed after this row ends, so no cycle449 landing can appear here. Reported as lower bounds (0/5 landed at the freeze; this row 22.30 min old, pickup idx 2), never as points.
- **The emptying mechanism per seat is unresolved.** Two readings survive the record (F5); the hub event log that discriminates is NIC. The 3 HELP originals (git1, git2, git10) are cited per the brief, not edited and not re-judged.
- **Pickup index is a committer-train proxy, not a hub claim event** (train = seat-commit cluster with > 300 s gaps, git42's definition). A row filed 2 min before a train start still counts that train; the n=5 regression is measured on that proxy.
- **Small-n cells.** Cohort n=5; blocked n=3; clean n=2; fresh n=1. Medians there are descriptive. The load-bearing comparisons are the regression (n=5, R2 = 0.9865), the pooled context (n=201; n=64 recent) and the cadence (58 gaps) — all measurable in-clone.
- **Unscanned:** per-row claim/SEEN/READY stamps and hub event ids (NIC); the 15 blocked HELP originals and 13 doubled seats (cited per brief, not re-judged); the 4 sibling cycle449 rows' topics and states (hub-side); per-row work durations; engine `Feed:` attribution for the fill5 filing; the 1 836+ scoped landed rows (cited, not re-counted); sibling cycle449 topics — git1 double-landing wave38 rework, git3 seat wave38 pace, git4 FIX→landed wave38, git10 HELP-escape resolution rate wave38 — cited where they touch this question, not re-measured, not duplicated; waves 33-36's landing trains (context for cadence only, their row sets not re-measured).
- **Freeze:** 2026-12-14T21:43:58Z (newest commit in `git log --all` when the numbers were read; the fleet is live and trains after the freeze are context). This checkout's main tip (BASE 606b1c1, 21:29:23Z) precedes the freeze; the wave-38 train's 5 commits are all ancestors of BASE and none is missing from `--all`.

## Sources (dated; ≥5 required)

| # | Source | Date | Tier | Used for |
|---|---|---|---|---|
| S1 | Brief of row `t_2612142121409a366f` (fill5-cycle449; wave-38 probe claimed17/todo29/blocked15; zero-open git1,2,3,4,10; hub landing window 2026-12-14T21:16:10-20Z; doubles git9,10,13,14,16,19,21,24,27,34,40,41,42; blocked15/14-seat HELP originals git1,2,9,10,13,14,16,19,21,24,27,34,40,42; scoped landed ≥1836, 5 new since 21:13:28Z) | 2026-12-14 | B | Row set, probe mix, cross-cuts, doubles watch item |
| S2 | `git log --all` wave-38 train commits, committer 2026-12-14T21:13:37-49Z, shas 03df352, edd0755, 2dfc7c6, 5a2961e, 2d36206; all 5 verified ancestors of BASE 606b1c1 (2026-12-14T21:29:23Z) | 2026-12-14 | M | Landed stamps, R1/R2/R4, F5 |
| S3 | Row-id decodes: t_2612141933265891fb = 19:33:26Z; t_26121419412680cdec = 19:41:26Z; t_261214183932e1e93b = 18:39:32Z; t_261214190822a4d2c9 = 19:08:22Z; t_261214185629c6aef7 = 18:56:29Z; t_2612142121409a366f = 21:21:40Z | 2026-12-14 | D | Filed stamps, R1/R5 |
| S4 | `git log --all` seat commits and trains 2026-12-14: 59 trains (32 since 12:00Z), train-start gaps median 15.03 min (n=58; since-12:00Z n=31, 14.25-59.77; evening n=13, 14.25-30.03), 7 gaps ≥ 30 min; wave-37 train 20:43:35-40Z (git8, git26, git1); post-filing trains 21:29:23Z / 21:43:50Z | 2026-12-14 | M | Cadence, pickup index, R4/R5 |
| S5 | Pooled fill-row measurement, 2026-12-14: n=201 landed rows over 49 batches (cycles 354-446); per-idx medians and the two regressions in R3/R6 | 2026-12-14 | M+D | Pooled law, idx cells, R6 |
| S6 | `studies/git2-refill-claim-latency-wave32-1214.md` (fill8-cycle439, 2026-12-14): wave-32 cohort median 6 263 s (104.38 min, n=8); cohort fit −22.02 + 20.33 × idx, R2 = 0.9892 (n=8); blocked residual +11.61 min (n=3) vs clean −7.17; filing leg 712 s; fill8's 7/8 censored at 59.6 min, idx ≥ 5 | 2026-12-14 | P | Precedent form, bands, blocked cross-cut, alarm baseline |
| S7 | `studies/git2-refill-claim-latency-wave6-1214.md:77-78,81,91,111` (2026-12-14): refill median 1 484 s (24.7 min, n=5) vs stale 6 675 s (111.3 min, n=8), 4.5x; probe→filing 27 s | 2026-12-14 | P | Fast-leg definition, split baseline |
| S8 | `studies/git42-refill-claim-latency-wave7-1214.md:110,138,140,142,158` (2026-12-14): pooled law −14.35 + 15.69 × idx, R2 = 0.989 (n=58); train gap 14.98 min (n=22); fill23 median 239.70 min, 6/15 unlanded ≥ 342 min at 18:06:54Z; > 300 s train definition | 2026-12-14 | P | Law under test, alarm baseline, pickup definition |
| S9 | `studies/git15-seat-claim-age-distribution-wave30-1214.md:3,126,140` (2026-12-14): wave-numbering key; commit→hub bracket [136, 212] s with 139-181 / 159-s prior points; hub lags ~2-3.5 min | 2026-12-14 | P | Wave key, relay bracket, clock alignment |
| S10 | `studies/git8-double-landing-wave37-rework-1214.md:11,28,45,81` (fill2-cycle446, 2026-12-14; commit 17cd0ff, read via `git show`, not in this checkout): wave-37 = 3-seat train 20:43:35-40Z, hub window 20:46:21-27Z, relay [161, 172] s; filing-leg series 419/473 s vs 668 s | 2026-12-14 | P | Adjacent-wave anchor, relay point, filing-leg series |
| S11 | `studies/git23-verdict-wave7-ordering-1214.md:102,111` (2026-12-14): committer order never quoted as hub order; 175-188 s relay offset | 2026-12-14 | M/B | Clock-pooling prohibition, F8 |
| S12 | `burst/supervisor.py:93-94,102-106` (re-read 2026-12-14): `notes_of` drops the event `at`; claim POST stamps nothing | 2026-12-14 | code | NIC boundary, F8 |
| S13 | `studies/zero-seat-recovery-1210.md:263-273` (2026-12-12): event-triggered census-before-file 4.70 vs periodic 3.95; zero spells 1 143.1-1 168.4 min | 2026-12-12 | P | Recipe rubric, rank 7 |
| S14 | `tests/test_git48_landed_seat_refill_lag_1214.py:222-223` (2026-12-14): tier-D decode wording | 2026-12-14 | P/M carrier | Decode method |

Dated sources inside their class: 14. All are dated 2026-12-12/2026-12-14, inside the 60-day tool / 2-year method thresholds of the 2026-12-14 reference date. OLS arithmetic (slope, intercept, R2) is proven math on measured pairs, flagged here and excluded from the count.

## FILES

- studies/git2-refill-claim-latency-wave38-1214.md (new, only changed file)

## CHECK

`test -f studies/git2-refill-claim-latency-wave38-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git2-refill-claim-latency-wave38-1214.md) -ge 5 && python3 -m pytest -q`

CHECK output (measured, not claimed; from the checker sub-agent run, 2026-12-14, on this working tree — numbers only):

- Brief CHECK `test -f studies/git2-refill-claim-latency-wave38-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git2-refill-claim-latency-wave38-1214.md) -ge 5 && python3 -m pytest -q` -> exit 0 (re-run fresh on the final tree, this row's second commit); the chain passes file-exists, the date gate (**68** date lines by the same regex; the freshness tool counts 31) and the suite: `5727 passed, 4 skipped, 409 xfailed` in 83.25 s.
- Freshness: `python3 tools/study_freshness_check.py --today 2026-12-14 studies/git2-refill-claim-latency-wave38-1214.md` -> exit 0, `dated=31 oldest=2026-12-12 reference=2026-12-14`, no STALE line.
- Full suite alone: `python3 -m pytest -q` -> `5727 passed, 4 skipped, 409 xfailed` in 113.14 s (first run) and 83.25 s (final re-run), exit 0 both — identical summary to the chain runs (this row adds no code).
- `git status --porcelain` at checker time: ` M opencode.json` (pre-existing harness edit, not row work, never staged) and `?? studies/git2-refill-claim-latency-wave38-1214.md` (this file).
- Context at check time (not re-read into any table above; the freeze 2026-12-14T21:43:58Z stands): the newest commit in `git log --all` was `9204fd8` at 2026-12-14T22:28:59Z — git3's sibling fill5-cycle449 row (`t_261214212142decc8b`), the batch's first landing, reported in the delivery note below.

## Delivery note (measured on this row's second commit; the freeze tables above are unchanged)

Read live from `git log --all` at 2026-12-14T22:37Z (tier M stamps, tier D decodes), the fill5-cycle449 batch's five rows all landed past the one-train budget as one 7.6-min cluster — the rows sat through the trains at 21:29:23Z, 21:43:50Z and 22:28:59Z and were carried at pickup idx 3-4:

| Seat / row | Filed (D) | Landed / branch commit (M) | Lag (s) | Lag (min) | Pickup idx | Residual vs fits (min) |
|---|---|---|---:|---:|---:|---|
| git3 `t_261214212142decc8b` | 2026-12-14T21:21:42Z | 22:28:59Z (`9204fd8`, landing merge) | 4 037 | 67.28 | 3 | +13.93 cohort / +14.10 recent |
| git4 `t_261214212144565908` | 2026-12-14T21:21:44Z | 22:34:09Z (`b08234b`, branch commit) | 4 345 | 72.42 | 3 | +19.07 cohort / +19.24 recent |
| git10 `t_2612142121456922b4` | 2026-12-14T21:21:45Z | 22:34:11Z (`ca53eac`, landing merge) | 4 346 | 72.43 | 4 | +4.80 cohort / −0.58 recent |
| git1 `t_261214212139076ba1` | 2026-12-14T21:21:39Z | 22:36:06Z (`1285eb8`, branch commit) | 4 467 | 74.45 | 4 | +6.82 cohort / +1.44 recent |
| git2 (this row) `t_2612142121409a366f` | 2026-12-14T21:21:40Z | 22:36:46Z (`efe7ae2`, branch commit) | 4 506 | 75.10 | 4 | +7.47 cohort / +2.09 recent |

Median 4 346 s = 72.43 min (n=5), sum 21 701 s = 361.7 seat-min. The three fits at idx 3 predicted 53.35 (cohort), 53.18 (recent), 32.72 (git42 pooled); at idx 4, 67.63 / 73.01 / 48.41 — the two idx-3 rows sit above the in-day fits (+13.93 to +19.24 min) and the three idx-4 rows on them (−0.58 to +7.47). This closes F7's open question against the winner's second half: the pickup guarantee did not operate this batch (5/5 rows past the ~24-min line), so the escalation threshold stays the first executable step, now priced at the measured 72.43-min batch median against the 23.84-min idx-2 median (n=20). Branch commits are worktree instants; the hub LANDED flips for git4, git1 and this row follow by the measured relay and can add one further train (~15-min cadence), so their pickup indices are lower bounds. Sibling rows' topics (git10 HELP-escape resolution, git4 FIX→landed, git1 double-landing rework) are cited, not re-measured here.

## READY note (for row t_2612142121409a366f; post with the pushed tip sha from `git rev-parse HEAD`)

`READY burst/t_2612142121409a366f <sha>` — the study file `studies/git2-refill-claim-latency-wave38-1214.md` added on this branch (one file changed; the pre-existing harness `opencode.json` edit is not row work and was never staged). The brief CHECK, freshness tool and full-suite outputs are pasted in the Row handoff below. Stand-down check (done-when 0): the file did not exist on this base (`ls studies/ | grep git2-refill-claim-latency-wave38` empty before the first edit), so no sibling row's landing stands this row down.

## Row handoff note (for row t_2612142121409a366f)

- STUDY (FIRST-GO): ASKS refill claim latency on wave-38 → the 5-row landing cohort, its splits, the pickup-law refit, the blocked-residual re-test and the batch's state. BEST reuse-after-audit (git2 wave-32 form, git2 wave-6 bands, git42 pickup law, git15 wave key and relay bracket, git8 wave-37 anchor); gaps owned here: the wave-38 cohort, the second measurement of the blocked residual, the filing-leg series' third point, and the first batch reported inside its budget line. DATA: wave-38 train 21:13:37-49Z (n=5, tier M, all ancestors of BASE 606b1c1); cohort median 7 524 s = 125.40 min; carried/fresh 1.42x (knife-edge); cohort fit 10.51 + 14.28 × idx, R2 = 0.9865 (n=5); blocked residual −1.64 min (n=3) vs wave-32's +11.61; filing leg 471 s; fill5: 0/5 landed at the freeze 2026-12-14T21:43:58Z, this row 22.30 min old, idx 2. PLAN: evidence tables → splits → regression refit → pipeline legs → batch state → ranked rules → checker. DONE-10/10: this file only, ≥5 dated in-class sources, scored ranking with winner, first executable step, stand-down checked on base.
- Prior work reused: git2-wave32 (form + bands + blocked cross-cut), git2-wave6 (fast leg + refill/stale split), git42-wave7 (pickup law + alarm + train definition), git15-wave30 (wave key + relay bracket), git8-wave37 (adjacent-wave anchor + filing-leg series), git23-wave7 (clock pooling), zero-seat-recovery (rubric), git48 test (decode). Gap researched: wave-38's drain composition, the blocked residual's second measurement, and the batch's inside-the-line censored state.
- First executable step: keep `at` in `notes_of` (`burst/supervisor.py:102-106`) and log first claim per row beside `superleader/fleet_aging.py`'s newest-note reducer, so claim latency stops being censored at filing; red first — a fixture row with two notes carrying distinct `at` values must fail today and pass after. Check: `python3 -m pytest -q` green plus a wave report reproducing R1's five filed→landed deltas from a hub export.
- Delivery (second commit `efe7ae2`): the fill5 batch's 5 rows landed 22:28:59-22:36:46Z at pickup idx 3-4, median 72.43 min — all past the one-train budget; the pickup-guarantee escalation did not operate this cycle (F7, delivery note above).
- CHECK outputs: filled from the checker sub-agent run before commit (see CHECK output section).
- Only file changed: `studies/git2-refill-claim-latency-wave38-1214.md` (new).