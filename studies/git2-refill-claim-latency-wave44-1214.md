# SL-GOAL study: wave-44 refill claim latency — wave-44 is a 9-row drain train (0/9 same-cycle, 9/9 older fill refills); refill latency stays pickup (−13.26 + 16.01 × idx, R2 = 0.9971, n = 9); the blocked-HELP residual does not reproduce a third time (−1.22 min, n = 2; pooled waves 32/38/44 +3.43 min, n = 8); the emptying→refill filing leg grew to 821–834 s (median 828 s, n = 9), the slowest in the series, yet still under one train — so pickup, not filing, is the whole latency, and the cycle460 batch landed 8/8 past the one-train budget (median 106.55 min) (git2, fill9-cycle460)

Slug: `git2-refill-claim-latency-wave44-1214`. Seat: git2. Row: `t_2612142312368eee68`. Cycle: 460 fill9. Study date: 2026-12-14.
Freeze: 2026-12-15T01:43:42Z — `0497e03` (git28, fill25-cycle470), the newest seat commit in `git log --all` when this file's numbers were read. The fleet is live; every later commit is context, never re-read into a table below.

FILES: studies/git2-refill-claim-latency-wave44-1214.md (new, this file only)

## STUDY note (FIRST-GO, written before the first body line of this file)

The kit preamble names `tools/test_study_door.py` as this note's check; that path does not exist in this checkout (measured 2026-12-14 before the first edit: `tools/` holds only `study_freshness_check.py`), so per in-tree precedent (`studies/git2-refill-claim-latency-wave38-1214.md:8-10`, 2026-12-14) the note ships inside the deliverable and no door pass is claimed.

- **ASKS**: refill claim latency on wave-44 — for the 9 rows that emptied the 9 seats this row's batch refills (git2,22,29,36,37,38,42,43,50; brief: emptied by routing-out/lease-expiry with no git landing since BASE, limit100-verified, 2026-12-14), how long from each row's filing (tier D row-id decode) to its landing (tier M commit), split carried/fresh and by whether the seat holds a HELP-blocked original; whether wave-44 reproduces the pickup-index law and the wave-32 blocked-seat residual for a third wave; what the emptying→refill filing leg measured this cycle; how the fill9-cycle460 batch itself landed; and which rule cuts the latency. Deliverable is one new file `studies/git2-refill-claim-latency-wave44-1214.md`; no engine/bot code, no other study touched.
- **BEST**: reuse-after-audit, then measure the new wave. The filed→landed form, the carried/fresh split, the bands and the tier discipline are owned by `studies/git2-refill-claim-latency-wave38-1214.md` (2026-12-14, this seat's wave-38 row) and `studies/git2-refill-claim-latency-wave32-1214.md` (2026-12-14); the wave-44 cohort identification, train window and per-row board ages by `studies/git22-claimed-to-land-cycle-time-wave44-1214.md` (2026-12-14, claim-to-land facet — cited, never duplicated); the blocked-seat overlap {git2, git42} by `studies/git42-help-escape-resolution-rate-wave44-1214.md` (2026-12-14); the pickup-index law by `studies/git42-refill-claim-latency-wave7-1214.md` (2026-12-14). Gaps only this file fills: (1) no wave-44 refill-latency measurement exists (stand-down checked: `ls studies/git2-refill*` returns only wave6/wave32/wave38 before the first edit); (2) the blocked residual has never been read on a third wave; (3) the cycle460 filing leg has never been measured from the wave-44 commit close for all 9 siblings; (4) the cycle460 batch's own landed lags (8/8 siblings, measured in-clone at this freeze — where the git22 wave-44 study at its earlier scan clock had 0/9) have never been priced against the one-train budget.
- **DATA**: measured 2026-12-14/2026-12-15 in this checkout from `git log --all` (committer stamps → UTC, tier M) and row-id decodes `t_YYMMDDHHMMSS` = filed second UTC (tier D), recomputed this run with stdlib arithmetic. Hub facts (wave-44 probe claimed27/todo20/blocked15; zero-open git2,22,29,36,37,38,42,43,50 — exactly the refilled seats; doubles git1,3,4,8,9,10,11,13,14,16,19,21,24,27,34,40; blocked15/14-seat HELP originals git1,2,9,10,13,14,16,19,21,24,27,34,40,42; scoped landed ≥1869) are brief-stated (tier B). Per-row `claimed_at`, SEEN and READY note instants are not in this clone (`burst/supervisor.py:102-106` drops the note event `at`; the claim POST at :93-94 stamps nothing), so claim latency is censored at filing and filed→landed is its upper bound. Wave identity: DECIDED — the 2026-12-14T22:58:34-55Z cluster is wave-44 by exact seat-set match to the brief (9/9, one commit per seat), the method git22 validated on wave-43 (15/15) and wave-46 (11/11) (`studies/git22-claimed-to-land-cycle-time-wave44-1214.md:11,27`, 2026-12-14).
- **PLAN**: (1) read the prior work named below; (2) define the wave-44 landing cohort, its time fields and bands; (3) measure filed→landed for the 9 cohort rows, split carried/fresh and blocked/clean; (4) refit the pickup-index law on the cohort and re-test the blocked residual a third time; (5) read the emptying→refill pipeline legs (filing leg for all 9 cycle460 rows, cadence); (6) read the cycle460 batch's landed legs at the freeze; (7) name the winning rule with deciding numbers; (8) state limits/unscanned scope; (9) checker runs the brief CHECK, the freshness tool and the full suite.
- **DONE-10/10**: file exists; ≥5 dated citations; results tables with n + medians/rates and a regression with its R2; ranked recipe with named winner and deciding numbers; limits/unscanned stated; `git status` shows only this file (the pre-existing unstaged harness `opencode.json` edit is not row work and is never staged); full suite green.

## Question

At the wave-44 probe (2026-12-14, brief-stated: claimed27/todo20/blocked15; zero-open git2,22,29,36,37,38,42,43,50) the engine filed fill9-cycle460, one replacement row per emptied seat, this row among them. **Refill claim latency** for a row = filed (tier D) → landed (tier M), the upper bound on claim latency because a row cannot land before it is claimed. This study measures, on the wave-44 cohort — the 9 rows that emptied the refilled seats:

1. the filed→landed distribution of the 9 wave-44 landings (median, range, sum seat-minutes) and its carried/fresh and blocked/clean splits;
2. whether the wave-44 train carried any same-cycle refill (the drain composition), and what the landed rows were;
3. whether the wave-44 landings reproduce the pickup-index law measured pooled on wave-7 (`lag = −14.35 + 15.69 × pickup_idx`, R2 = 0.989, n = 58, 2026-12-14) and whether the wave-32 blocked-HELP residual (+11.61 min mean, n=3) reproduces a third time;
4. the emptying→refill pipeline legs (filing leg for all 9 cycle460 rows, cadence) against their measured precedents;
5. the state of the fill9-cycle460 batch itself at the freeze (8/9 siblings landed in-clone; this row censored);
6. which rule cuts the latency, with the deciding numbers.

Claim time itself is hub data (NIC); filed→landed is the measurable upper bound and is never pooled with a hub clock.

## Prior work read (named, read 2026-12-14/2026-12-15 before writing)

1. `studies/git2-refill-claim-latency-wave38-1214.md` (cycle449 fill5, 2026-12-14) — this seat's wave-38 row: the direct precedent (same metric, same tiers, same bands). Wave-38 cohort median 7 524 s = 125.40 min (n=5); cohort fit 10.51 + 14.28 × idx, R2 = 0.9865 (n=5); blocked residual −1.64 min (n=3) vs clean +2.46; filing leg 471 s; delivery: fill5 batch 5/5 past the one-train budget, median 72.43 min at pickup idx 3–4. Reused as the form, the bands, the blocked cross-cut and the alarm baseline. This run's train method reproduces wave-38's pickup indices exactly (git3 6, git2 6, git4 10, git1 8, git10 9 — measured 2026-12-15), which validates the proxy before it is applied to wave-44.
2. `studies/git2-refill-claim-latency-wave32-1214.md` (cycle439 fill8, 2026-12-14) — this seat's wave-32 row: cohort median 6 263 s = 104.38 min (n=8); cohort fit −22.02 + 20.33 × idx, R2 = 0.9892 (n=8); blocked-HELP-original residual +11.61 min mean (n=3) vs clean −7.17; landing→filing leg 712 s. Reused as the residual under third test.
3. `studies/git22-claimed-to-land-cycle-time-wave44-1214.md` (cycle460 fill9, 2026-12-14) — sibling wave-44 study (claimed→land facet): wave-44 train identified by seat set (2026-12-14T22:58:34-55Z, 21 s, n=9, shas ab90245…a57b216), median board age 205.05 min, 1/9 fast (≤60 min); at its scan clock (2026-12-15T00:13:48Z) 0/9 cycle460 rows were in any commit. Its 9 per-row ages are independently recomputed and matched exactly here (R1); its facet is cited, never duplicated.
4. `studies/git42-help-escape-resolution-rate-wave44-1214.md:33` (cycle460 fill9, 2026-12-14) — blocked overlap for the cross-cut: B15 ∩ train = {git2, git42}; neither seat's replacement landing is a blocked original's resolution. Reused for the blocked set, never re-judged.
5. `studies/git42-refill-claim-latency-wave7-1214.md` (2026-12-14, via `studies/git2-refill-claim-latency-wave38-1214.md:102,230`) — pooled OLS `lag (min) = −14.35 + 15.69 × pickup_idx`, R2 = 0.989 (n = 58); train = seat-commit cluster separated by > 300 s. Reused as the law under test.
6. `studies/git2-refill-claim-latency-wave6-1214.md:77-78,81` (2026-12-14) — refill median 1 484 s (24.7 min, n=5) vs stale 6 675 s (111.3 min, n=8), 4.5x. Reused as the fast-leg baseline.
7. `burst/supervisor.py:93-94,102-106` (re-read 2026-12-14) — `notes_of` keeps only `{by, note}` and drops the event `at`; the claim path is a bare POST with no client-side timestamp. Reused as the NIC boundary for every claim/SEEN/READY instant.
8. `tests/test_git48_landed_seat_refill_lag_1214.py:222-223` (2026-12-14) — the tier-D decode wording ("first 12 digits of `t_…` are `YYMMDDHHMMSS` UTC, the filing second"). Reused for the decode method.

## Method

Tiers: **M** = measured in git this run (committer stamps → UTC); **D** = row-id decode (first 12 digits of `t_…` are `YYMMDDHHMMSS` UTC, the filing second); **B** = brief/hub-stated, not re-measurable in clone; **NIC** = not in clone.

- **Row set (wave-44 cohort, n=9):** the 9 landing commits in the single train 2026-12-14T22:58:34-55Z (span 21 s), seats git43, git42, git29, git50, git37, git36, git2, git38, git22 — exactly the brief's zero-open list (tier B), one commit per seat. A "seat commit" is a landing commit whose subject carries `(burst agent gitN, row t_…)`; this definition and the > 300 s train split reproduce wave-38's pickup indices exactly (validated this run, Prior work item 1) and wave-44's per-row ages exactly as published by git22 (2026-12-14). No hub LANDED window for wave-44 is carried in this brief, so no commit→hub bracket is quoted for this cohort.
- **Filed stamps (tier D):** row-id decode per row, listed in R1.
- **Landed stamps (tier M):** committer date → UTC per commit, listed in R1.
- **Metric:** refill claim latency = landed (M) − filed (D), seconds and minutes per row; reported as an upper bound on claim latency because claim ∈ [filed, landed] by construction.
- **Bands (kept identical to waves 32/38 for comparability):** fresh = filed→landed ≤ 6 000 s (100 min); carried = > 6 000 s. Fast = ≤ 1 800 s (30 min), the wave-6 fast-leg definition.
- **Blocked cross-cut:** a seat is *blocked-original* if the brief's blocked list (HELP originals, tier B) names it: git2 and git42 of the 9 (`studies/git42-help-escape-resolution-rate-wave44-1214.md:33`, 2026-12-14). The originals are cited, never re-judged.
- **Pickup index (proxy):** for a row, the number of landing-train starts s with filed ≤ s ≤ landed, where a train is a cluster of seat commits separated by > 300 s (git42's definition, kept identical).
- **Pooled fill-row set (n=260 this run):** every distinct seat commit landed on 2026-12-14 (UTC) whose subject carries `[fill<k>-cycle<c>]` — every engine fill-batch row that landed that day (59 batches, cycles 354–462). Each row contributes (pickup index, lag). Context only, never pooled with the cohort fit.
- **Statistics:** median (middle value for odd n, mean of the two middles for even n), min/max, sum seat-minutes (Σ lag / 60), rates, and ordinary least squares of lag on pickup index with its R2, all computed this run with stdlib arithmetic; landing commits deduplicated by sha.
- **Freeze:** 2026-12-15T01:43:42Z (`0497e03`, newest seat commit in `git log --all` at computation). Rows without a commit by the freeze are censored lower bounds, never points.

## Results

### R1 — Wave-44 filed→landed distribution (n=9, tier D→M)

| Seat / row | Batch (subject) | Filed (D) | Landed (M) | Lag (s) | Lag (min) | Pickup idx | HELP original |
|---|---|---|---|---|---:|---:|---|
| git43 `t_261214201152e2fc7c` | fill2-cycle442 refill | 2026-12-14T20:11:52Z | 2026-12-14T22:58:34Z (`ab90245`) | 10 002 | 166.70 | 11 | no |
| git42 `t_261214185634a2649a` | fill6-cycle435 refill | 2026-12-14T18:56:34Z | 2026-12-14T22:58:36Z (`76d44b7`) | 14 522 | 242.03 | 16 | **yes** |
| git29 `t_2612141933353ecb27` | fill9-cycle438 refill | 2026-12-14T19:33:35Z | 2026-12-14T22:58:38Z (`320f550`) | 12 303 | 205.05 | 13 | no |
| git50 `t_2612141843450a7883` | fill8-cycle434 refill | 2026-12-14T18:43:45Z | 2026-12-14T22:58:40Z (`f58f86b`) | 15 295 | 254.92 | 17 | no |
| git37 `t_261214184339f200a1` | fill8-cycle434 refill | 2026-12-14T18:43:39Z | 2026-12-14T22:58:42Z (`4a7237b`) | 15 303 | 255.05 | 17 | no |
| git36 `t_261214215146076a12` | fill4-cycle452 refill | 2026-12-14T21:51:46Z | 2026-12-14T22:58:44Z (`510d8fe`) | 4 018 | 66.97 | 5 | no |
| git2 `t_2612142121409a366f` | fill5-cycle449 refill (wave-38 batch) | 2026-12-14T21:21:40Z | 2026-12-14T22:58:47Z (`fe25e2b`) | 5 827 | 97.12 | 7 | **yes** |
| git38 `t_261214221153bbac95` | fill3-cycle454 refill | 2026-12-14T22:11:53Z | 2026-12-14T22:58:52Z (`c6df5cc`) | 2 819 | 46.98 | 4 | no |
| git22 `t_26121418563361f354` | fill6-cycle435 refill | 2026-12-14T18:56:33Z | 2026-12-14T22:58:55Z (`a57b216`) | 14 542 | 242.37 | 16 | no |
| **All (n=9)** | — | — | — | **median 12 303 = 205.05 min** | min 2 819, max 15 303 | median 13 | 2 yes / 7 no |

Sum 94 631 s = 1 577.2 seat-min; mean 175.24 min. **Every one of the 9 landings is itself an engine fill-batch refill for an older wave (cycles 434–454, six to twenty-six cycles back); 0/9 is a same-cycle refill — wave-44 is a drain wave, the third consecutive in this seat's series after waves 32 and 38.** The freshest cohort row was filed 2026-12-14T22:11:53Z (git38) and still took 46.98 min at pickup idx 4. Per-row ages match git22's independent wave-44 table exactly (`studies/git22-claimed-to-land-cycle-time-wave44-1214.md:51-59`, 2026-12-14).

### R2 — Subset splits (tier D→M)

| Subset | n | Seats | min (min) | median (min) | max (min) | Sum seat-min | Fast (≤30 min) |
|---|---:|---|---:|---:|---:|---:|---:|
| Fresh (≤6 000 s) | 3 | git38, git36, git2 | 46.98 | **66.97** | 97.12 | 211.1 | 0/3 |
| Carried (>6 000 s) | 6 | git43, git29, git42, git22, git50, git37 | 166.70 | **242.20** | 255.05 | 1 366.1 | 0/6 |
| **All wave-44** | **9** | — | 46.98 | **205.05** | 255.05 | 1 577.2 | 0/9 (0%) |
| Blocked-original seats | 2 | git2, git42 | 97.12 | **169.58** | 242.03 | 339.2 | 0/2 |
| Clean seats | 7 | git38, git36, git43, git29, git22, git50, git37 | 46.98 | **205.05** | 255.05 | 1 238.0 | 0/7 |
| ≤60 min | 1 | git38 | 46.98 | 46.98 | 46.98 | 47.0 | — |

Deciding ratios: carried/fresh = 242.20 / 66.97 = **3.62x** — the split widens again (wave-32: 3.02x; wave-38: 1.42x at a knife-edge band). The band is not knife-edge this wave: the slowest fresh row (git2, 5 827 s) sits 173 s under the line and the fastest carried row (git43, 10 002 s) 4 002 s over it. Carried rows hold 1 366.1 of the cohort's 1 577.2 seat-minutes (**86.6%**; wave-38: 84.9%), so the all-9 median (205.05 min) is a blend of two populations — re-baseline per subset. Blocked/clean median = 169.58 / 205.05 = **0.83x** — no blocked premium on raw medians either (F4).

### R3 — Refill latency is a linear function of trains survived (cohort n=9, tier D→M)

| Pickup idx | n | Seat | Measured lag (min) | Fitted (min) | Residual (min) |
|---:|---:|---|---:|---:|---|
| 4 | 1 | git38 | 46.98 | 50.75 | −3.77 |
| 5 | 1 | git36 | 66.97 | 66.76 | +0.20 |
| 7 | 1 | git2 | 97.12 | 98.77 | −1.66 |
| 11 | 1 | git43 | 166.70 | 162.79 | +3.91 |
| 13 | 1 | git29 | 205.05 | 194.80 | +10.25 |
| 16 | 2 | git42, git22 | 242.03, 242.37 | 242.82 | −0.79, −0.45 |
| 17 | 2 | git50, git37 | 254.92, 255.05 | 258.83 | −3.91, −3.78 |

Ordinary least squares over all 9 rows: **lag (min) = −13.26 + 16.01 × pickup_idx, R2 = 0.9971**. This is the tightest cohort fit in the series. The slope reproduces the standing references:

| Fit | Slope (min/train) | Intercept | R2 | n |
|---|---:|---|---:|---:|
| This study, wave-44 cohort (2026-12-14) | 16.01 | −13.26 | 0.9971 | 9 |
| This study, wave-38 cohort (`studies/git2-refill-claim-latency-wave38-1214.md`, 2026-12-14) | 14.28 | 10.51 | 0.9865 | 5 |
| This study, wave-32 cohort (`studies/git2-refill-claim-latency-wave32-1214.md`, 2026-12-14) | 20.33 | −22.02 | 0.9892 | 8 |
| git42 pooled (2026-12-14) | 15.69 | −14.35 | 0.989 | 58 |
| This run, fill rows landed 2026-12-14 | 16.11 | 10.21 | 0.8038 | 260 |
| This run, fill rows landed ≥ 18:00Z 2026-12-14 | 18.27 | −11.67 | 0.9229 | 123 |

Residual structure by the blocked cross-cut: the two blocked-original seats sit at **−1.66 (git2) / −0.79 (git42)** min (mean **−1.22**), the seven clean seats at a mean of **+0.35** min. Gap between the means: **−1.57 min** (blocked below clean). The third reading therefore agrees with wave-38 (−1.64, n=3), not wave-32 (+11.61, n=3). Pooled across the three waves the blocked residual is **+3.43 min (n=8**: (3×11.61 + 3×(−1.64) + 2×(−1.22)) / 8) — not separable from zero at these n. Every extra train survived costs one train period; the median measured gap between train starts on 2026-12-14 is 15.02 min (n=68 gaps, this run).

### R4 — Cadence and pipeline legs (tier M/D, measured this run)

| Measure | Value | n |
|---|---|---:|
| Median gap between train starts, 2026-12-14 | 15.02 min (≥18:00Z: 15.00 min, range 14.07–30.03) | 68 gaps (29 evening) |
| Wave-43 cluster close 22:45:23Z → wave-44 open 22:58:34Z | 13.18 min | 1 |
| Wave-44 train span (9 seats) | 21 s (22:58:34–55Z) | 1 |
| Wave-44 close 22:58:55Z → wave-45 cluster open 23:13:45Z | 14.83 min (890 s) | 1 |
| Wave-44 close → cycle460 filings (tier D) | **821–834 s, median 828 s** (this row 821 s at 23:12:36Z; siblings 823–834 s at 23:12:38–49Z) | 9 |
| Wave-44 open → cycle460 filings | 842–855 s, median 849 s | 9 |
| Filing leg vs competitors | this leg 828 s (median) is the **slowest** in the series: 471 s (wave-38/fill5-cycle449), 473 s (fill2-cycle446), 419 s (fill6-cycle397), 668 s (fill6-cycle435), 712 s (wave-32/fill8-cycle439) | 6 batches |
| Commit→hub relay (wave-44) | NIC — no hub window in this brief; neighbour brackets [137, 231] s (wave-43) and [152, 208] s (wave-46) are context only (`studies/git22-claimed-to-land-cycle-time-wave44-1214.md:83`, 2026-12-14) | 0 |

The 828-s filing leg is 1.76x wave-38's 471 s and the slowest measured — the probe→filing pipeline drifted back up (F6). It is still under one train period (median gap 15.02 min = 901 s), so it explains at most ~1 pickup index of a 47–255 min spread. Probe→filing for wave-44 is NIC (no probe instant or hub window in the brief); the leg above is commit-close→filing, a different anchor, never pooled with probe→filing brackets.

### R5 — The fill9-cycle460 batch at the freeze 2026-12-15T01:43:42Z (tier D + tier M)

All 8 sibling rows have landed in this checkout by the freeze (their commits are ancestors of HEAD `0497e03`); this row (git2) is censored by construction — its own landing is this file's commit.

| Seat / row | Filed (D) | Landed commit (M) | Lag (s) | Lag (min) | Pickup idx | Filing leg from wave-44 close (s) |
|---|---|---|---:|---:|---:|---:|
| git22 `t_2612142312380b352f` | 2026-12-14T23:12:38Z | 2026-12-15T00:44:03Z (`b71d36c`) | 5 485 | 91.42 | 7 | 823 |
| git29 `t_261214231240511a6f` | 2026-12-14T23:12:40Z | 2026-12-15T00:44:05Z (`020435b`) | 5 485 | 91.42 | 7 | 825 |
| git43 `t_261214231248a7133f` | 2026-12-14T23:12:48Z | 2026-12-15T00:59:16Z (`c869ea9`) | 6 388 | 106.47 | 8 | 833 |
| git42 `t_2612142312465fcfab` | 2026-12-14T23:12:46Z | 2026-12-15T00:59:18Z (`750f24c`) | 6 392 | 106.53 | 8 | 831 |
| git50 `t_261214231249dd17e0` | 2026-12-14T23:12:49Z | 2026-12-15T00:59:23Z (`80eb215`) | 6 394 | 106.57 | 8 | 834 |
| git37 `t_261214231243ec37b8` | 2026-12-14T23:12:43Z | 2026-12-15T01:13:43Z (`596ae72`) | 7 260 | 121.00 | 9 | 828 |
| git38 `t_261214231245a70338` | 2026-12-14T23:12:45Z | 2026-12-15T01:13:55Z (`a83ba85`) | 7 270 | 121.17 | 9 | 830 |
| git36 `t_261214231241be4854` | 2026-12-14T23:12:41Z | 2026-12-15T01:14:01Z (`ade2861`) | 7 280 | 121.33 | 9 | 826 |
| git2 (this row) `t_2612142312368eee68` | 2026-12-14T23:12:36Z | censored at freeze | ≥ 9 066 | ≥ 151.10 | ≥ 11 | 821 |

Sibling median **6 393 s = 106.55 min** (n=8), range 91.42–121.33 min, all at pickup idx 7–9; sum 812.9 seat-min. Against the wave-44 cohort fit the residuals are −7.36 (idx 7 ×2), −8.21…−8.31 (idx 8 ×3), −9.45…−9.78 (idx 9 ×3) — the batch landed ~5–10 min *under* both the cohort fit and git42's pooled line (−4.06…−5.86), yet every sibling sat through 7–9 trains, so **8/8 are past the one-train budget** (idx-2 pooled median 23.77 min, n=21, R6) by 67–97 min, and **0/8 is fast** (≤60 min). This row at the freeze is already 151.10 min old at idx ≥ 11 — past the budget line before its own commit exists, by construction of the study-row landing. Contrast with git22's scan at 2026-12-15T00:13:48Z (0/9 landed): the batch's landings all fall after that clock, in three clusters (00:44:03–05Z, 00:59:16–23Z, 01:13:43–01:14:01Z) riding trains 7–9 — the drain pattern, delivered on schedule rather than broken.

### R6 — Pooled fill-row context (n=260 landed 2026-12-14, tier D→M, measured this run)

Every distinct seat commit landed on 2026-12-14 whose subject carries `[fill<k>-cycle<c>]`: n = 260 across 59 batches (cycles 354–462). Per-idx median lag (selected cells):

| Pickup idx | n | Median lag (min) | min–max (min) |
|---:|---:|---:|---|
| 1 | 15 | 121.85 | 25.08–271.33 |
| 2 | 21 | 23.77 | 20.93–145.87 |
| 3 | 15 | 38.67 | 36.62–150.95 |
| 4 | 22 | 53.05 | 46.98–97.75 |
| 5 | 17 | 67.53 | 60.52–113.33 |
| 6 | 27 | 82.47 | 74.12–123.18 |
| 7 | 14 | 97.42 | 83.95–157.88 |
| 8 | 11 | 111.27 | 107.20–197.77 |
| 9 | 8 | 142.81 | 123.98–212.92 |
| 10 | 13 | 158.63 | 142.35–230.93 |
| 11–18 | 87 | 190.11–272.75 | 149.35–359.50 |
| 19–20 | 8 | 375.26–381.13 | 292.88–390.65 |

The idx-1 cell (median 121.85 min, n=15) remains the long-gap tax, unchanged from wave-38's reading. The wave-44 cohort's idx-4/5/7 rows sit on their pooled cells (46.98 vs 53.05; 66.97 vs 67.53; 97.12 vs 97.42) and its idx-11–17 rows bracket theirs; the cycle460 batch's idx-7/8/9 rows (91.42/106.5/121.2 min) sit under their cells' medians (97.42/111.27/142.81) — faster than the pooled day, still 4–5x the idx-2 line.

## Findings

- **F1. Wave-44 is a drain wave, third consecutive in this seat's series (waves 32, 38, 44).** Nine seats emptied; all 9 landings were themselves fill-batch refills for cycles 434–454, and **0/9 was a same-cycle refill** — the freshest cohort row (git38, filed 22:11:53Z) still took 46.98 min at pickup idx 4. A fleet reading the all-9 median (205.05 min) as "the refill latency" prices a carried-debt population: 6/9 rows are carried (>6 000 s) holding 86.6% of seat-minutes, and the only sub-100-min rows are the 3 fresh ones (46.98–97.12 min).
- **F2. On wave-44's own cohort, refill claim latency is pickup — the tightest fit yet.** lag = −13.26 + 16.01 × pickup_idx, R2 = 0.9971 (n=9). idx 4 lands in 46.98 min, idx 17 in ~255 min — a 5.4x spread inside one 21-s train. The slope sits between wave-38's 14.28 (n=5) and the recent refit 18.27 (n=123, R2 = 0.9229), and on git42's pooled 15.69 (n=58) and this run's all-day 16.11 (n=260). Filing age is a proxy for pickup index in this fleet, not the cause.
- **F3. The carried/fresh split persists and widens.** Carried median 242.20 min (n=6) vs fresh 66.97 min (n=3) = 3.62x (wave-32: 3.02x; wave-38: 1.42x knife-edge). Fast leg (≤30 min): 0/9 in both this cohort and the cycle460 batch (0/17 rows measured here). The split itself never failed across waves 6/7/32/38/44; its magnitude tracks how much old debt the train is sweeping.
- **F4. The wave-32 blocked-HELP-original residual does not reproduce — third reading.** Wave-32: +11.61 min (n=3); wave-38: −1.64 min (n=3); wave-44: −1.22 min (n=2, git2 −1.66 / git42 −0.79) vs clean +0.35 (n=7). Pooled +3.43 min (n=8) — not separable from zero. The blocked-seat escalation stays demoted from rule to monitor, now with three waves of evidence: priced as unpriced, not disproven. Raw medians agree (blocked 169.58 vs clean 205.05 min).
- **F5. All nine seats emptied by the measured train; the emptying mechanism per seat is NIC.** The train seats match the brief's zero-open list 9/9 (tier B/M) and every commit is an ancestor of HEAD. Whether each seat emptied by LANDED, routing-out or lease-expiry (the brief's attribution) cannot be discriminated in-clone; hub event ids are NIC. The 2 HELP originals (git2, git42) are cited per the brief, not edited and not re-judged. This wave the cohort ∩ doubles is empty (0/9): no cohort seat is on the brief's doubles list — unlike wave-38's git10.
- **F6. The filing leg grew to its slowest measured (828 s median) — and still does not explain the spread.** Wave-44 close → cycle460 filings: 821–834 s (n=9, tier D), 1.76x wave-38's 471 s and above every prior leg in the series (419/471/473/668/712 s). At the measured 15.02-min cadence the leg is < 1 train (901 s), so filing freshness bounds the spread at ~1 index while pickup spans idx 4–17 (cohort) and idx 7–9 (batch). The leg is worth an alert (drift), not the lever.
- **F7. The cycle460 batch landed 8/8 past the one-train budget — the pickup guarantee did not operate, third batch running.** Fill8-cycle439 (wave-32): 7/8 past at its freeze. Fill5-cycle449 (wave-38): 5/5 past on delivery, median 72.43 min. Fill9-cycle460 (wave-44): 8/8 siblings landed at idx 7–9, median 106.55 min vs the idx-2 pooled median 23.77 min (n=21) — 4.5x past the line, 0/8 fast. The batch did land *under* the cohort/pickup predictions (residuals −7…−10 min), so the trains are carrying refills sooner than the wave-44 debt law prices — but "sooner than a 255-min debt law" is not the one-train budget. This row itself is censored at ≥151.10 min / idx ≥11 at the freeze.
- **F8. Claim instants remain NIC; every number here is filed→landed.** `burst/supervisor.py:102-106` drops the note event `at` and the claim POST (:93-94) stamps nothing (re-read 2026-12-14). Hub LANDED instants are NIC and never pooled with the git clock; committer order is never quoted as hub order. Wave-44 carries no hub window in the brief, so no relay bracket is claimed for this cohort.

## Ranked recipe (winner named; deciding numbers cited)

Weights: refill claim latency 0.40, measurability 0.25, no-duplicate safety 0.20, simplicity 0.15 (git42's rubric, kept for comparability across waves 32/38/44). Scores 1-5.

| Rank | Rule | Latency | Meas. | No-dup | Simple | Weighted |
|---|---|---|---|---|---|---:|
| 1 (WINNER) | **Pickup-guaranteed refill: file at the free event in the same cycle AND escalate a refill row past its one-train budget — re-file to a live seat or push it to the queue head.** Deciding numbers: cohort fit −13.26 + 16.01 × idx, R2 = 0.9971 (n=9, 2026-12-14); idx-2 pooled median 23.77 min (n=21) vs idx-17 cohort rows at 254.92–255.05 min — 10.7x; cycle460 batch 8/8 past the line (median 106.55 min, idx 7–9); train gap median 15.02 min (n=68); filing leg 828 s < 1 train (901 s) so pickup is the whole spread. Every extra train survived costs ~16 min, so the escalation threshold is one train (~24 min). | 5 | 5 | 4 | 4 | **4.65** |
| 2 | **Stamp the emptying class per seat from hub events (LANDED / routed-out / lease-expiry) before the fill decision, with the hub event id.** Deciding numbers for: the mechanism per seat is NIC (F5) — the brief's routing-out/lease-expiry attribution cannot be verified or priced in-clone; stamping lets the blocked residual (F4, pooled +3.43 min, n=8) be priced or cleared. Against as a latency lever: it changes no pickup term. | 2 | 5 | 5 | 4 | **3.65** |
| 3 | **Keep the filing leg ≤ 481 s (wave-38's level) and alert on drift.** Deciding numbers: the leg series 419/471/473/668/712 s → **828 s median (821–834 s, n=9)** this cycle, the slowest measured; at the 15.02-min cadence it is still < 1 train, so it is hygiene with a live alert, not the lever. | 2 | 4 | 5 | 5 | **3.55** |
| 4 | **Re-baseline per cohort, never quote the all-wave median.** Deciding numbers: the all-9 median 205.05 min blends 46.98-min and 255.05-min rows; 86.6% of seat-minutes sit in 6 carried rows; carried/fresh = 3.62x. Cheap and prevents the wrong price (F1, F3). | 2 | 4 | 4 | 5 | **3.35** |
| 5 | **Watch doubled-and-emptied seats before filing their refill.** Deciding numbers against urgency this wave: cohort ∩ doubles = **0/9** (no wave-44 seat is doubled) — the wave-38 git10 live example did not recur. Cheap to keep as a probe-time check; no measured cost this wave. | 1 | 4 | 5 | 5 | **3.10** |
| 6 (REJECTED) | **Escalate blocked-HELP-original seats' rows on a separate clock.** Deciding numbers against: third reading −1.22 min (n=2) vs wave-32's +11.61; pooled +3.43 min (n=8), not separable from zero (F4). | 1 | 3 | 3 | 4 | **2.55** |
| 7 (REJECTED) | **Wait for the next train tick / periodic-only fill.** Deciding numbers against: cycle460's 8/8 siblings waited 7–9 trains (91.42–121.33 min) with no escalation; the idx-1 pooled cell median is 121.85 min (n=15, the long-gap tax); a wait rule has no upper bound in the measured data. | 1 | 3 | 2 | 5 | **2.30** |

Arithmetic: rank 1 = 5×.40 + 5×.25 + 4×.20 + 4×.15 = 4.65; rank 2 = 2×.40 + 5×.25 + 5×.20 + 4×.15 = 3.65; rank 3 = 2×.40 + 4×.25 + 5×.20 + 5×.15 = 3.55; rank 4 = 2×.40 + 4×.25 + 4×.20 + 5×.15 = 3.35; rank 5 = 1×.40 + 4×.25 + 5×.20 + 5×.15 = 3.10; rank 6 = 1×.40 + 3×.25 + 3×.20 + 4×.15 = 2.55; rank 7 = 1×.40 + 3×.25 + 2×.20 + 5×.15 = 2.30.

**Winner: Option 1 — pickup-guaranteed refill.** Wave-44 confirms both halves, and the filing half now needs its alert (option 3). Filing at the free event ran 821–834 s after the wave-44 close (F6) — the slowest leg in a six-batch series, yet still under one train, so filing freshness explains ≤ 1 pickup index of a 47–255 min spread. The load-bearing half is again the pickup guarantee, now priced three ways on one wave: the cohort law (−13.26 + 16.01 × idx, R2 = 0.9971, n=9), the pooled day (16.11 min/train, n=260), and the batch's own delivery (8/8 siblings past the ~24-min line at idx 7–9, median 106.55 min — the third consecutive measured batch to miss it: fill8 7/8, fill5 5/5, fill9 8/8). Option 2 is sequenced with it (without stamped emptying classes the blocked residual in F4 stays unpriced for a fourth wave).

### Winner recipe (first step first)

1. **Instrument the claim instant** (the NIC debt that censors every wave): keep `at` in `notes_of` (`burst/supervisor.py:102-106`) and log first claim per row beside the fleet-aging reducer, so refill claim latency stops being filed→landed upper bounds. Red first: a fixture row with two notes carrying distinct `at` values must fail today and pass after.
2. **Trigger on the free event, same cycle**: a LANDED / routed-out / lease-expiry flip for a seat starts that seat's refill immediately — recount, then file. Keep the filing leg ≤ 481 s; alert on the 419/471/473/668/712/828-s series drift (F6).
3. **Add the pickup guarantee, threshold one train.** When a refill row is past its predicted idx-2 lag (~24 min at the 15.02-min cadence; idx-2 pooled median 23.77 min, n=21) unclaimed, escalate: re-file to a live seat or push it to the queue head. Measured cost of skipping this, third batch running: 8/8 cycle460 siblings at 91.42–121.33 min (F7).
4. **Stamp the emptying class per seat at the probe** (seat, class, hub event id, probe clock) so attribution is read from hub events, never inferred from a scan window (F5).
5. **Publish at each freeze:** refill rows landed at pickup idx ≤ 2 (rate), refill rows past one train (count), blocked-HELP seats' residual vs the fitted line, carried share of seat-minutes, and the latest filing-leg value.

### Measurable check (next cycle, against 2026-12-14 baselines)

- Same-cycle refill share of a landing wave ≥ 50% (wave-44 baseline 0/9; wave-38 baseline 0/5; wave-32 baseline 0/8).
- Refill rows landed at pickup idx ≤ 2 within 30 min: ≥ 90% (pooled idx-2 median 23.77 min, n=21, R6).
- Refill rows unclaimed past their one-train budget (~24 min): 0 (cycle460 baseline: 8/8 siblings past, median 106.55 min; fill5-cycle449 baseline 5/5 past, median 72.43 min). Three consecutive batches missed the line, so the check stands as the next cycle's target with the measured cost priced at ~16 min per train survived.
- Filing leg (commit-close → refill filing) ≤ 481 s median (baseline 828 s, n=9, this cycle; series 419–828 s).
- Blocked-HELP seats' residual vs the fitted pickup line within ±10 min mean (baseline +3.43 pooled, n=8; wave-44 −1.22, n=2).
- Per-wave slope refit within 10% of 16.01 min/train with R2 ≥ 0.98 on n ≥ 9 (wave-44 baseline: 16.01, R2 = 0.9971, n=9).

## Limits / unscanned scope (stated honestly)

- **Claim time is NIC.** Per-row `claimed_at`, SEEN and READY instants are not in this clone (`burst/supervisor.py:102-106` drops the note event `at`; the claim POST at :93-94 stamps nothing, re-read 2026-12-14). Every latency here is filed→landed, an upper bound on claim latency; the gap between claim and land is unseparated.
- **Hub clocks are NIC and never pooled with the git clock.** No wave-44 hub window is carried in this brief, so no commit→hub relay bracket is quoted for this cohort; neighbour brackets are context only. Committer order is never quoted as hub order.
- **Wave identity is an inference, labelled DECIDED.** The 22:58:34–55Z cluster is identified by exact seat-set match to the brief's zero-open list (9/9), validated by the same method on wave-43 (15/15) and wave-46 (11/11) in git22's wave-44 study (2026-12-14). If the hub's wave-44 window later surfaces with different seats, the seat-match reading stands as the git-side pass and the hub join is unscanned here.
- **The emptying mechanism per seat is unresolved.** Two readings survive the record (F5); the hub event log that discriminates is NIC. The 2 HELP originals (git2, git42) are cited per the brief, not edited and not re-judged. Whether "no git landing since BASE" is vacuous for any seat (as it was in wave-32, `studies/git2-refill-claim-latency-wave32-1214.md:165`, 2026-12-14) cannot be checked without BASE's hub-side meaning in-clone.
- **This row is censored.** git2's cycle460 row has no landing commit at the freeze (its landing is this file's commit); reported as a lower bound (≥151.10 min, idx ≥11), never as a point. Its pickup index at landing will be ≥11 plus any trains before its commit merges.
- **Pickup index is a committer-train proxy, not a hub claim event** (train = seat-commit cluster with > 300 s gaps). A row filed 2 min before a train start still counts that train. The proxy is validated by exact replication of wave-38's indices this run, but it remains a proxy.
- **Small-n cells.** Cohort n=9; blocked n=2; fresh n=3. Medians there are descriptive. The load-bearing comparisons are the regression (n=9, R2 = 0.9971), the pooled context (n=260; n=123 recent) and the cadence (68 gaps) — all measurable in-clone.
- **Unscanned:** per-row claim/SEEN/READY stamps and hub event ids (NIC); the 15 blocked HELP originals and 16 doubled seats (cited per brief, not re-judged); per-row work durations within filed→landed; engine `Feed:` attribution for the cycle460 filing; probe→filing for wave-44 (no probe instant in the brief — only the commit-close→filing leg is measured); the ≥1869 scoped landed rows (cited, not re-counted); sibling cycle460 facets — git22 claimed-to-land wave44, git29/git50 FIX→landed wave44/44b, git36 FIX recovery wave44, git37 verdict timing wave44, git38/git43 verdict ordering wave44/44b, git42 HELP escape wave44 — cited where they touch this question, not re-measured, not duplicated.
- **Freeze:** 2026-12-15T01:43:42Z (`0497e03`, newest seat commit in `git log --all` at computation; the fleet is live and trains after the freeze are context). The pooled set is landed-on-2026-12-14 commits only; rows landed 2026-12-15 (including all 8 cycle460 siblings) are outside it and reported in R5 instead.

## Sources (dated; ≥5 required)

| # | Source | Date | Tier | Used for |
|---|---|---|---|---|
| S1 | Brief of row `t_2612142312368eee68` (fill9-cycle460; wave-44 probe claimed27/todo20/blocked15; zero-open git2,22,29,36,37,38,42,43,50 emptied with no git landing since BASE, limit100-verified; doubles git1,3,4,8,9,10,11,13,14,16,19,21,24,27,34,40; blocked15/14-seat HELP originals git1,2,9,10,13,14,16,19,21,24,27,34,40,42; scoped landed ≥1869) | 2026-12-14 | B | Row set, probe mix, cross-cuts, allocation |
| S2 | `git log --all` wave-44 train commits, committer 2026-12-14T22:58:34-55Z, shas ab90245, 76d44b7, 320f550, f58f86b, 4a7237b, 510d8fe, fe25e2b, c6df5cc, a57b216; freeze seat commit `0497e03` 2026-12-15T01:43:42Z | 2026-12-14 | M | Landed stamps, R1/R2/R4, F5 |
| S3 | Row-id decodes: the 9 cohort ids (filed 2026-12-14T18:43:39Z–22:11:53Z); the 9 cycle460 ids (filed 2026-12-14T23:12:36–49Z, incl. this row `t_2612142312368eee68` = 23:12:36Z) | 2026-12-14 | D | Filed stamps, filing legs, R1/R5 |
| S4 | `git log --all` seat commits and trains 2026-12-14: train-start gaps median 15.02 min (n=68; ≥18:00Z n=29, 14.07–30.03); wave-43 close 22:45:23Z, wave-45 open 23:13:45Z, wave-46 open 23:28:52Z; cycle460 sibling landings 2026-12-15T00:44:03Z–01:14:01Z (shas b71d36c, 020435b, c869ea9, 750f24c, 80eb215, 596ae72, a83ba85, ade2861) | 2026-12-15 | M | Cadence, pickup index, R4/R5, F7 |
| S5 | Pooled fill-row measurement, 2026-12-14: n=260 landed rows over 59 batches (cycles 354–462); per-idx medians and the two regressions in R3/R6 | 2026-12-14 | M+D | Pooled law, idx cells, R6 |
| S6 | `studies/git2-refill-claim-latency-wave38-1214.md` (fill5-cycle449, 2026-12-14): wave-38 cohort median 7 524 s (125.40 min, n=5); cohort fit 10.51 + 14.28 × idx, R2 = 0.9865 (n=5); blocked residual −1.64 min (n=3); filing leg 471 s; fill5 delivery 5/5 past budget, median 72.43 min | 2026-12-14 | P | Precedent form, bands, blocked cross-cut retest, alarm baseline |
| S7 | `studies/git2-refill-claim-latency-wave32-1214.md` (fill8-cycle439, 2026-12-14): wave-32 cohort median 6 263 s (104.38 min, n=8); cohort fit −22.02 + 20.33 × idx, R2 = 0.9892 (n=8); blocked residual +11.61 min mean (n=3) vs clean −7.17; filing leg 712 s | 2026-12-14 | P | Residual under third test, filing-leg series |
| S8 | `studies/git22-claimed-to-land-cycle-time-wave44-1214.md` (fill9-cycle460, 2026-12-14): wave-44 seat-set identification (9/9, validated 15/15 wave-43 and 11/11 wave-46); per-row ages matching R1; 0/9 cycle460 at its 2026-12-15T00:13:48Z scan | 2026-12-14 | P | Cohort identity, age cross-check, batch earlier censoring |
| S9 | `studies/git42-help-escape-resolution-rate-wave44-1214.md:33` (fill9-cycle460, 2026-12-14): B15 ∩ train = {git2, git42}; replacement landings are not blocked-original resolutions | 2026-12-14 | P | Blocked cross-cut set |
| S10 | `studies/git42-refill-claim-latency-wave7-1214.md` (2026-12-14, via wave-38 study): pooled law −14.35 + 15.69 × idx, R2 = 0.989 (n=58); > 300 s train definition | 2026-12-14 | P | Law under test, pickup definition |
| S11 | `studies/git2-refill-claim-latency-wave6-1214.md:77-78,81` (2026-12-14): refill median 1 484 s (24.7 min, n=5) vs stale 6 675 s (111.3 min, n=8), 4.5x | 2026-12-14 | P | Fast-leg baseline |
| S12 | `burst/supervisor.py:93-94,102-106` (re-read 2026-12-14): `notes_of` drops the event `at`; claim POST stamps nothing | 2026-12-14 | code | NIC boundary, F8 |
| S13 | `tests/test_git48_landed_seat_refill_lag_1214.py:222-223` (2026-12-14): tier-D decode wording | 2026-12-14 | P/M carrier | Decode method |

Dated sources inside their class: 13. All are dated 2026-12-14/2026-12-15, inside the 60-day tool / 2-year method thresholds of the 2026-12-14 reference date. OLS arithmetic (slope, intercept, R2) is proven math on measured pairs, flagged here and excluded from the count.

## FILES

- studies/git2-refill-claim-latency-wave44-1214.md (new, only changed file)

## CHECK

`test -f studies/git2-refill-claim-latency-wave44-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git2-refill-claim-latency-wave44-1214.md) -ge 5 && python3 -m pytest -q`

CHECK output (measured, not claimed; from the checker sub-agent run, 2026-12-15, on this working tree — numbers only):

- Brief CHECK `test -f studies/git2-refill-claim-latency-wave44-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git2-refill-claim-latency-wave44-1214.md) -ge 5 && python3 -m pytest -q` -> exit 0; date gate **75** date lines; suite: `5727 passed, 4 skipped, 409 xfailed, 4 warnings in 143.35s` (first run hit the 120 s shell timeout at ~82%; rerun with a 900 s timeout completed exit 0 — same summary).
- Freshness: `python3 tools/study_freshness_check.py --today 2026-12-14 studies/git2-refill-claim-latency-wave44-1214.md` -> exit 0, `dated=32 oldest=2026-12-14 reference=2026-12-14`, no STALE line.
- `git status --porcelain` at checker time: ` M opencode.json` (pre-existing harness edit, not row work, never staged) and `?? studies/git2-refill-claim-latency-wave44-1214.md` (this file).

## READY note (for row t_2612142312368eee68; post with the pushed tip sha from `git rev-parse HEAD`)

`READY burst/t_2612142312368eee68 <sha>` — the study file `studies/git2-refill-claim-latency-wave44-1214.md` added on this branch (one file changed; the pre-existing harness `opencode.json` edit is not row work and was never staged). Stand-down check (done-when 0): the file did not exist on this base (`ls studies/git2-refill*` returned only wave6/wave32/wave38 before the first edit), so no sibling row's landing stands this row down.

## Row handoff note (for row t_2612142312368eee68)

- STUDY (FIRST-GO): ASKS refill claim latency on wave-44 → the 9-row landing cohort, its splits, the pickup-law refit, the blocked-residual third test, the cycle460 filing legs and the batch's landed state. BEST reuse-after-audit (git2 wave-32/38 form and bands, git22 wave-44 cohort identity, git42 wave-44 blocked overlap, git42 pickup law); gaps owned here: the wave-44 cohort measurement, the third blocked-residual reading, the 821–834 s filing-leg series point, and the cycle460 batch's 8/8 past-budget delivery. DATA: wave-44 train 22:58:34–55Z (n=9, tier M); cohort median 12 303 s = 205.05 min; carried/fresh 3.62x; cohort fit −13.26 + 16.01 × idx, R2 = 0.9971 (n=9); blocked residual −1.22 min (n=2), pooled +3.43 (n=8); filing leg median 828 s (n=9); cycle460 siblings 8/8 landed past budget, median 106.55 min at freeze 2026-12-15T01:43:42Z. PLAN: evidence tables → splits → regression refit → pipeline legs → batch state → ranked rules → checker. DONE-10/10: this file only, ≥5 dated in-class sources, scored ranking with winner, first executable step, stand-down checked on base.
- Prior work reused: git2-wave32 (residual baseline), git2-wave38 (form + bands + delivery), git2-wave6 (fast leg), git42-wave7 (pickup law + train definition), git22-wave44 (cohort identity + ages), git42-wave44 (blocked overlap), git48 test (decode). Gap researched: wave-44's drain composition (0/9 same-cycle, 9/9 older refills), the blocked residual's third reading, the slowest filing leg, and the cycle460 batch measured after git22's 0/9 scan.
- First executable step: keep `at` in `notes_of` (`burst/supervisor.py:102-106`) and log first claim per row, so claim latency stops being censored at filing; red first — a fixture row with two notes carrying distinct `at` values must fail today and pass after. Check: `python3 -m pytest -q` green plus a wave report reproducing R1's nine filed→landed deltas from a hub export.
- CHECK outputs: filled from the checker sub-agent run before commit (see CHECK section).
- Only file changed: `studies/git2-refill-claim-latency-wave44-1214.md` (new).
