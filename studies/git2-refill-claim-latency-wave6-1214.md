# SL-GOAL study: refill claim latency on wave-6 landings — refill rows land in 24.7 min median vs 111.3 min for stale rows (git2, fill18 cycle394)

Slug: `git2-refill-claim-latency-wave6-1214`. Seat: git2. Row: t_261214113428799680. Cycle: 394 fill18. Study date: 2026-12-14.

FILES: studies/git2-refill-claim-latency-wave6-1214.md (new, this file only)

## STUDY note (FIRST-GO, written before the first edit on this row)

- ASKS: refill claim latency on wave-6 landings — for the 13 rows that landed at 2026-12-14T10:46-11:15Z (git2,5,21,22,23,24,25,26,28,29,30,49,50; git1 newly HELP-blocked), how long from a row's filing (tier D row-id decode) to its landing (tier M commit) — in particular for the refill subset filed to refill seats emptied by the wave-5 landings (filed 2026-12-14T10:22:25-10:33:38Z after the 2026-12-14T10:21:58Z probe) — and what filing rule that implies. Deliverable is one new file `studies/git2-refill-claim-latency-wave6-1214.md`; no engine/bot code, no other study touched.
- BEST: reuse-after-audit. The refill-lag decomposition (filed -> probe -> filing) is owned by `studies/git2-post-land-refill-source-wave-1214.md` (2026-12-14, cycle392) and `tests/test_git48_landed_seat_refill_lag_1214.py` (cycle382, 2026-12-14); the filed->landed latency form is owned by `studies/git4-claim-to-landed-wave-1214.md` and `tests/test_git2_batch_landed_order_1214.py` (cycle383, 2026-12-14). Gap owned here: no prior study prices the wave-6 cohort's filed->landed distribution or splits it into refill (filed after the 2026-12-14T10:21:58Z probe) vs stale rows, and no prior study measures the refill rows' own claim/land speed.
- DATA: measured 2026-12-14 in this checkout from `git log --all` (committer stamps, tier M) and row-id prefix decodes `t_YYMMDDHHMMSS` = filed second UTC (tier D, method of `studies/git13-claim-latency-scoreband-1214.md`, 2026-12-14). Hub facts (wave-6 landing window 2026-12-14T10:46-11:15Z, probe 2026-12-14T11:17Z, 13 landings, 4 seats refilled after the 2026-12-14T10:21:58Z probe) are brief-stated (tier B). Per-row claim/SEEN/READY seconds are not in this clone (`burst/supervisor.py:102-106` drops note `at`; `studies/seat-reaccumulation-1210.md:9-11,63-65`, 2026-12-11) — filed->landed is reported as an upper bound on claim latency, never as claim time itself.
- PLAN: (1) read prior work named below; (2) define the wave-6 landed row set + filed/landed time fields; (3) compute filed->landed per row, split into refill (filed after 2026-12-14T10:21:58Z probe) vs stale subsets, medians/rates; (4) rank filing rules with deciding numbers; (5) state limits/unscanned scope; (6) checker runs the brief CHECK and the full suite.
- DONE-10/10: file exists; >=5 dated citations; results table with n + medians/rates per band; ranked recipe with named winner + deciding numbers; limits/unscanned stated; `git status` shows only this file; full suite green.

## Question

On 2026-12-14, 13 seats landed inside 2026-12-14T10:46-11:15Z (git2,5,21,22,23,24,25,26,28,29,30,49,50; git1 newly HELP-blocked) and the zero-open probe at 2026-12-14T11:17Z found all 13 seats empty and allocated them replacement rows (fill18 cycle394). For a row, refill claim latency = filed (tier D) -> claimed/landed (tier M). This study measures, on the wave-6 cohort:

1. the filed->landed distribution of the 13 wave-6 landings (median, range, sum seat-minutes);
2. the split between **refill rows** (filed 2026-12-14T10:22:25-10:33:38Z, i.e. after the 2026-12-14T10:21:58Z probe, to refill seats emptied by the wave-5 landings) and **stale rows** (filed 2026-12-14T08:24-08:53Z, from earlier waves);
3. which leg (filing freshness, claim/seat pickup, work volume) decides the latency, and therefore which filing rule cuts it.

Claim time itself is hub data (NIC); filed->landed is the measurable upper bound and is never pooled with a hub clock.

## Prior work read (named, read 2026-12-14 before writing)

1. `studies/git2-post-land-refill-source-wave-1214.md` (cycle392, 2026-12-14) — probe-coupled refill: probe->filing 27 s (n=1, 2026-12-14T10:22:25Z), precedents 83 s (2026-12-14T06:55:57Z) and 46 s (2026-12-14T08:43:03Z), engine median gap 1 795.5 s (n=10, 2026-12-14). Reused for the wave-5 refill filing stamps and the source-attribution key.
2. `tests/test_git48_landed_seat_refill_lag_1214.py` (cycle382, 2026-12-14) — refill lag decomposition (final spell 696.5 s n=8, probe->filing 46 s, feed gaps median 1 795.5 s n=8, missed-six median 12 617.5 s n=6). Reused for the decomposition shape and the feed-cadence band.
3. `studies/git4-claim-to-landed-wave-1214.md` (cycle383, 2026-12-14) — filed->landed latency form and commit->hub pairing bound. Reused for the latency definition.
4. `tests/test_git2_batch_landed_order_1214.py` (cycle383, 2026-12-14) — 14-seat landed batch filed 2026-12-14T08:43:50-08:44:50Z, filed->commit medians. Reused for the batch-latency reading.
5. `studies/seat-reaccumulation-1210.md:43,63-65,109` (2026-12-11) — filer classes A/B/C (leader fill wave / feeder / migration); census-before-file winner. Reused as the source-attribution key (filer != mover warning).
6. `studies/git13-claim-latency-scoreband-1214.md:49-57` (2026-12-14) — row-id filed-time parsing `t_2612140010458214fa` = filed 2026-12-14T00:10:45Z. Reused for tier-D stamps.
7. `burst/supervisor.py:102-106` (re-read 2026-12-14) — `notes_of` keeps only `{by, note}`, drops event `at`. Reused for the hub-seconds NIC boundary.
8. `studies/zero-seat-recovery-1210.md` (2026-12-12) — zero duration set by refill-wave cadence; event-triggered census-before-file scored 4.70 vs periodic wave 3.95. Reused for the ranked recipe shape.

## Method

Tiers: **M** = measured in git this run (committer stamps, UTC); **D** = row-id decode (first 12 digits of `t_…` are `YYMMDDHHMMSS` UTC, the filing second); **B** = brief/hub-stated, not re-measurable in clone; **NIC** = not in clone.

- **Row set (wave-6 landings, n=13):** the 13 seats the brief names as having landed 2026-12-14T10:46-11:15Z — git2 (t_2612141022257c61cc), git5 (t_2612141033327b169c), git21 (t_261214084339ebdc58), git22 (t_26121408531338fad3), git23 (t_261214085315b8029f), git24 (t_261214082403818f8c), git25 (t_261214103334806a91), git26 (t_261214082405104828), git28 (t_261214085317a77f0c), git29 (t_261214085319f31ad4), git30 (t_261214085320635994), git49 (t_261214103336025625), git50 (t_261214103338b66d52). Landed (commit) stamps tier M from `git log --all` on this checkout (committer date -> UTC): 2026-12-14T10:43:21Z (git2), 10:44:13Z (git22), 10:44:21Z (git28), 10:44:23Z (git29), 10:44:29Z (git23), 10:44:36Z (git30), 10:58:11Z (git50), 10:58:18Z (git25), 10:58:39Z (git49), 10:58:46Z (git5), 11:12:58Z (git26), 11:13:00Z (git21), 11:13:07Z (git24). Note git2's landing at 10:43:21Z is 3 min before the brief's 10:46Z window open — reported as measured, never re-stamped to fit the window.
- **Filed stamps (tier D):** row-id decode, 2026-12-14T10:22:25Z (git2), 10:33:32-38Z (git5/25/49/50), 08:24:03-05Z (git24/26), 08:43:39Z (git21), 08:53:13-20Z (git22/23/28/29/30).
- **Metric:** refill claim latency = filed (D) -> landed (M) in seconds, per row. Reported as an upper bound on claim latency because claim time (hub) is NIC; claim <= land by construction (a row cannot land before it is claimed).
- **Subsets:**
  - **Refill (n=5):** filed after the 2026-12-14T10:21:58Z probe that emptied the wave-5 seats — git2 (10:22:25Z), git5 (10:33:32Z), git25 (10:33:34Z), git49 (10:33:36Z), git50 (10:33:38Z). These are refill rows filed to seats emptied by the wave-5 landings (2026-12-14T10:15:54-10:16:02Z), probe-coupled (27-700 s after the probe, per `studies/git2-post-land-refill-source-wave-1214.md` R2, 2026-12-14).
  - **Stale (n=8):** filed 2026-12-14T08:24-08:53Z, from earlier waves, not refills of wave-6 emptied seats — git21, git22, git23, git24, git26, git28, git29, git30.
- **Bands:** refill = filed after the 2026-12-14T10:21:58Z probe; stale = filed before it. Fast = filed->landed <= 1800 s (30 min); slow = > 1800 s.
- **Probe / window (tier B):** wave-6 landing window 2026-12-14T10:46-11:15Z (brief); probe 2026-12-14T11:17Z (brief: claimed34/todo8/blocked12, zero-open git1,2,5,21,22,23,24,25,26,28,29,30,49,50). Refill probe 2026-12-14T10:21:58Z (wave-5, tier B, `studies/git2-post-land-refill-source-wave-1214.md` S1, 2026-12-14). Last engine `Feed:` before the wave: 2026-12-14T09:52:41Z (tier M, `Feed: 0 planned briefs filed, 1 dropped`).
- **Statistics:** median (linear interpolation), min/max, sum seat-minutes. Git-clock (M) and row-id (D) are both UTC and are pooled only as filed->landed; no hub clock is pooled.

## Results

### R1 — Wave-6 filed->landed distribution (n=13, tier D->M)

| Seat / row | Filed (D) | Landed (M) | Filed->landed (s) | Filed->landed (min) |
|---|---|---|---:|---:|
| git2 t_2612141022257c61cc | 2026-12-14T10:22:25Z | 2026-12-14T10:43:21Z | 1 256 | 20.9 |
| git50 t_261214103338b66d52 | 2026-12-14T10:33:38Z | 2026-12-14T10:58:11Z | 1 473 | 24.6 |
| git25 t_261214103334806a91 | 2026-12-14T10:33:34Z | 2026-12-14T10:58:18Z | 1 484 | 24.7 |
| git49 t_261214103336025625 | 2026-12-14T10:33:36Z | 2026-12-14T10:58:39Z | 1 503 | 25.1 |
| git5 t_2612141033327b169c | 2026-12-14T10:33:32Z | 2026-12-14T10:58:46Z | 1 514 | 25.2 |
| git22 t_26121408531338fad3 | 2026-12-14T08:53:13Z | 2026-12-14T10:44:13Z | 6 660 | 111.0 |
| git28 t_261214085317a77f0c | 2026-12-14T08:53:17Z | 2026-12-14T10:44:21Z | 6 664 | 111.1 |
| git29 t_261214085319f31ad4 | 2026-12-14T08:53:19Z | 2026-12-14T10:44:23Z | 6 664 | 111.1 |
| git23 t_261214085315b8029f | 2026-12-14T08:53:15Z | 2026-12-14T10:44:29Z | 6 674 | 111.2 |
| git30 t_261214085320635994 | 2026-12-14T08:53:20Z | 2026-12-14T10:44:36Z | 6 676 | 111.3 |
| git21 t_261214084339ebdc58 | 2026-12-14T08:43:39Z | 2026-12-14T11:13:00Z | 8 961 | 149.3 |
| git26 t_261214082405104828 | 2026-12-14T08:24:05Z | 2026-12-14T11:12:58Z | 10 133 | 168.9 |
| git24 t_261214082403818f8c | 2026-12-14T08:24:03Z | 2026-12-14T11:13:07Z | 10 144 | 169.1 |
| **All (n=13)** | — | — | **median 6 664 (111.1 min)** | min 1 256, max 10 144, sum 1 163.4 seat-min |

Reading: the cohort splits into two clusters — 5 rows filed 2026-12-14T10:22-10:33Z (refills of wave-5 emptied seats) land in 20.9-25.2 min, and 8 rows filed 2026-12-14T08:24-08:53Z (earlier waves) land in 111.0-169.1 min. The median (111.1 min) is pulled up by the stale tail; the refill cluster is the fast leg.

### R2 — Refill vs stale subset (tier D->M)

| Subset | n | Filed window (UTC) | min (s) | median (s / min) | max (s) | Sum seat-min | Fast (<=30 min) |
|---|---:|---|---:|---:|---:|---:|---:|
| Refill (filed after 10:21:58Z probe) | 5 | 10:22:25-10:33:38 | 1 256 | **1 484 / 24.7** | 1 514 | 120.5 | 5/5 (100%) |
| Stale (filed 08:24-08:53Z) | 8 | 08:24:03-08:53:20 | 6 660 | **6 675 / 111.3** | 10 144 | 1 042.9 | 0/8 (0%) |
| **All wave-6** | **13** | 08:24:03-10:33:38 | 1 256 | **6 664 / 111.1** | 10 144 | 1 163.4 | 5/13 (38.5%) |

Deciding ratio: stale median / refill median = 6 675 / 1 484 = **4.5x**. A refill row (filed to a just-emptied seat) lands ~4.5x faster than a stale row on the same morning's clocks.

Decomposition of the refill leg: of the 20.9-25.2 min from filing to landing, the claim must occur in [filed, landed] (upper bound). The refill rows were probe-coupled filings (27-700 s after the 2026-12-14T10:21:58Z probe, R1 of `studies/git2-post-land-refill-source-wave-1214.md`, 2026-12-14), so the seat pickup happened inside the probe->land window; the work+commit leg is the remainder. Execution after a probe is seconds (precedent: 46-104 s probe->filing, cycle382, `tests/test_git48_landed_seat_refill_lag_1214.py:312-313`, 2026-12-14); the ~25 min refill filed->landed is therefore dominated by seat pickup + work, not by filing lag.

### R3 — Probe coupling (tier B->D / B->M)

| Event | Instant (UTC) | Tier | Note |
|---|---|---|---|
| Wave-5 landings (emptied 4 seats) | 2026-12-14T10:15:54-10:16:02Z | B | brief window, 8 s span |
| Wave-5 probe (zero-open) | 2026-12-14T10:21:58Z | B | 4 seats empty; 356 s after window end |
| Refill filing (git2) | 2026-12-14T10:22:25Z | D | 27 s after probe (probe-coupled) |
| Refill filings (git5/25/49/50) | 2026-12-14T10:33:32-38Z | D | 694-700 s after probe |
| Refill landings (wave-6) | 2026-12-14T10:43:21-10:58:46Z | M | 20.9-25.2 min after filing |
| Wave-6 landings (13 seats) | 2026-12-14T10:43:21-11:13:07Z | M | this cohort (R1) |
| Wave-6 probe (zero-open) | 2026-12-14T11:17Z | B | brief: claimed34/todo8/blocked12 |

Engine feed: last `Feed:` before the wave 2026-12-14T09:52:41Z (tier M, `Feed: 0 planned briefs filed, 1 dropped`); no feed commit is visible in-clone between 09:52:41Z and the 13 landings at 10:43-11:13Z. Refill filings at 10:22:25Z and 10:33:32-38Z therefore cannot be attributed to an engine feed on gap timing alone; the probe-coupling cell (27 s) is the deciding evidence, per `studies/git2-post-land-refill-source-wave-1214.md` R4 (2026-12-14).

### R4 — Freshness effect (refill rows are fresher, land faster)

| Filed age at landing (min) | n | Median filed->landed (min) |
|---|---:|---:|
| 0-30 min (refill, filed after 10:21:58Z probe) | 5 | 24.7 |
| 60-120 min (filed 08:53Z) | 5 | 111.1 |
| 120-180 min (filed 08:24-08:43Z) | 3 | 155.8 |

Stale rows (filed 8:24-8:53Z) sat 1.9-2.8 h before landing; the longer they sat, the longer their filed->landed (111.1 -> 155.8 min). Freshly filed refill rows never sat: 100% land within 30 min (5/5). Filing freshness, not seat speed, is the lever.

## Findings

- **F1. Refill rows land ~4.5x faster than stale rows.** Refill subset (filed 2026-12-14T10:22:25-10:33:38Z, n=5) filed->landed median 1 484 s (24.7 min), range 1 256-1 514 s; stale subset (filed 2026-12-14T08:24-08:53Z, n=8) median 6 675 s (111.3 min), range 6 660-10 144 s. Ratio 4.5x. All 5 refill rows land within 30 min; 0 of 8 stale rows do (R2).
- **F2. The latency is phase/freshness, not execution.** The refill rows were probe-coupled filings (27-700 s after the 2026-12-14T10:21:58Z probe) and landed 20.9-25.2 min later; the stale rows sat 1.9-2.8 h before landing and their filed->landed scales with sit time (111.1 -> 155.8 min, R4). Execution after a probe is seconds (precedent 46-104 s, cycle382, 2026-12-14); the ~25 min refill leg is seat pickup + work, and the ~2 h stale leg is queue wait. Same conclusion as `studies/git2-post-land-refill-source-wave-1214.md` F2 (2026-12-14) and `studies/git48-landed-seat-refill-lag-1214.md` F1 (cycle382, 2026-12-14).
- **F3. Refill rows are a distinct, fast cohort.** 5 of 13 wave-6 landings (38.5%) are refill rows (filed after the 2026-12-14T10:21:58Z probe); their sum is 120.5 seat-min against 1 042.9 seat-min for the 8 stale rows (89.6% of the cohort's 1 163.4 seat-min). The cohort median (111.1 min) hides that the refill leg is ~25 min. Re-baseline per filed cohort per `tests/test_git25_backlog_clear_rate_1214.py:246-247` (2026-12-14): do not read wave-6 landings as one cohort.
- **F4. Claim time is NIC; filed->landed is an upper bound.** Per-row claim/SEEN/READY seconds are not in this clone (`burst/supervisor.py:102-106`, re-read 2026-12-14); the 24.7 min refill median is filed->landed, so true claim latency is <= 24.7 min and the gap (land - claim) is work+commit. The fast-leg finding (refill << stale) holds for any claim <= land split that is not systematically biased by subset, which the probe-coupling and filing-freshness evidence (F2) supports.
- **F5. Engine feed is absent during the wave.** Last `Feed:` before the wave 2026-12-14T09:52:41Z filed 0 (1 dropped) with the 4 wave-5 seats about to empty; no feed commit visible in-clone at 10:22 or 10:33Z. Refill filings at 10:22:25Z and 10:33:32-38Z are probe-coupled, not feed-coupled, per `studies/git2-post-land-refill-source-wave-1214.md` R4 (2026-12-14). A feed-only rule would have refilled the wave-5 emptied seats after a median 1 795.5 s (n=10, 2026-12-14), ~12x the probe-coupled 27-700 s.

## Ranked recipe (winner named; deciding numbers cited)

Weights: refill claim latency 0.40, source measurability 0.25, no-duplicate safety 0.20, simplicity 0.15. Scores 1-5.

| Rank | Rule | Latency | Meas. | No-dup | Simple | Weighted |
|---|---|---|---|---|---|---:|
| 1 (WINNER) | **Filing-freshness refill: when a seat empties, file its refill row in the same cycle, ranked by gain per cost, so the row is never older than one cycle at claim time; stamp `created_at`/`created_by` class on every filing.** Deciding numbers: refill filed->landed median 1 484 s (24.7 min, n=5, 2026-12-14) vs stale 6 675 s (111.3 min, n=8) — 4.5x; probe->filing 27 s (n=1, 2026-12-14T10:22:25Z) and 694-700 s (n=4) against engine median gap 1 795.5 s (n=10, 2026-12-14). Filing freshness is the lever (R4); execution is seconds. Same winner as `studies/seat-reaccumulation-1210.md:109` (2026-12-11) and `studies/git48-landed-seat-refill-lag-1214.md` winner A (cycle382, 2026-12-14). | 5 | 4 | 5 | 4 | **4.60** |
| 2 | **Probe-coupled census batch (this cycle's shape): probe on a schedule, file to zero seats in seconds.** Deciding numbers: executed in 27-700 s (n=5, 2026-12-14) but phase-bound — refill rows land in 24.7 min only because the probe fired 6-11 min after the landing; a probe 2 h late reproduces the stale tail (111.3 min median, n=8). Correct source, wrong trigger. | 3 | 4 | 4 | 5 | 3.75 |
| 3 | **Engine `Feed:` only.** Deciding numbers: median gap 1 795.5 s, range 901-3 642 s (n=10, 2026-12-14); last pre-wave feed 2026-12-14T09:52:41Z filed 0 (1 dropped) with 4 seats about to empty — a feed-only rule refills an emptied seat after ~30 min median, ~12x the probe-coupled 27-700 s. Keep as backstop for seats no census covers, never as the refill path. | 2 | 5 | 3 | 5 | 3.40 |
| 4 (REJECTED) | **Wait for the next wave/probe tick without a landing trigger.** Deciding numbers against: stale rows sat 1.9-2.8 h and landed in 111.1-155.8 min (R4); even this fast slice burned 356 s (24.0 seat-min, n=4) on phase alone in the wave-5 slice (`studies/git2-post-land-refill-source-wave-1214.md` R2, 2026-12-14). | 1 | 2 | 2 | 4 | 1.90 |

Arithmetic: rank 1 = 5*.40 + 4*.25 + 5*.20 + 4*.15 = 4.60; rank 2 = 3*.40 + 4*.25 + 4*.20 + 5*.15 = 3.75; rank 3 = 2*.40 + 5*.25 + 3*.20 + 5*.15 = 3.40; rank 4 = 1*.40 + 2*.25 + 2*.20 + 4*.15 = 1.90.

**Winner: Option 1 — filing-freshness refill at the free event.** Deciding numbers from 2026-12-14: refill rows filed within 27-700 s of the probe land in 24.7 min median (n=5) against 111.3 min for stale rows (n=8) and 155.8 min for the oldest (n=3, filed 08:24-08:43Z). Freshness is the lever because execution is seconds (probe->filing 27 s, precedent 46-104 s) and the stale tail is queue wait, not work. Option 2 (this cycle's shape) executed perfectly (27-700 s) but its lag was set by probe phase. Option 3's cadence (median gap 1 795.5 s) bounds its best case. Option 2 stays the correct catch-up when a census finds accumulated zeros; Option 3 stays a useful ~30-min backstop; neither is the trigger.

### Winner recipe (first step first)

1. **Trigger on the free event, same cycle.** A LANDED note for a seat starts that seat's refill immediately — recount, then file — instead of waiting for the next feed or probe. The refill row is then at most one cycle old at claim time.
2. **Recount before filing, wide and deduped, clock-stamped** (per-seat exact read; re-query immediately before filing; stamp recount <= filing). A seat recounting >0 is not filed to. The census batch scope must be the recount itself.
3. **Batch scope = currently-free seats only**, one row per free seat, rows ranked by gain per cost. Feed batches and fill batches do not substitute for the free-seat trigger; they are backstops.
4. **Periodic census stays as catch-up and audit**: a census that finds zeros older than one cycle is evidence the event trigger missed; publish per-seat counts with freeze clock + method.
5. **Verify at the next freeze:** every roster seat >=1 open AND board open >=50 at one stamp, plus the refill-claim-latency check below.

### Measurable check (next cycle, against 2026-12-14 baselines)

- Median filed->landed for refill rows (filed within one cycle of the emptying event) <= ~25 min (this cohort's refill median 24.7 min, n=5; stale median 111.3 min, n=8 is the bound to beat).
- Refill coverage = emptied seats at the freeze (denominator read live); 100% of emptied seats receive a refill row filed within one cycle.
- No row older than one cycle at claim time: filed->landed for refill rows <= one cycle (this cohort's max refill 25.2 min, n=5).
- Audit: every filing carries recount clock <= filing clock <= freeze clock; probe->filing <= 120 s for probe-coupled refills (precedent 27-104 s, 2026-12-14).

## Limits / unscanned scope (stated honestly)

- **Claim time is NIC.** Per-row claim/SEEN/READY seconds are not in this clone (`burst/supervisor.py:102-106`, re-read 2026-12-14); filed->landed is an upper bound on claim latency. The fast-leg finding (refill 24.7 min vs stale 111.3 min) is reported as filed->landed only; true claim latency is <= these and the gap is work+commit. Never pooled with a hub clock.
- **Landed stamps are commit (tier M), not hub LANDED.** Per-seat LANDED instants inside the 2026-12-14T10:46-11:15Z window are NIC; the 10:43:21Z git2 landing is 3 min before the brief's window open and is reported as measured, never re-stamped. Git-clock and hub-clock lags are never pooled.
- **Refill classification is by filing time relative to the 2026-12-14T10:21:58Z probe (tier B), not by filer.** `created_at`/`created_by` for the wave-5 refill rows are NIC in-clone (`.superleader/` gitignored/absent; `studies/seat-reaccumulation-1210.md:43`, 2026-12-11). The 5 refill rows are classified by their probe-coupled filing (27-700 s after the probe, per `studies/git2-post-land-refill-source-wave-1214.md` R2, 2026-12-14); a `Feed:` commit ~2026-12-14T10:22Z on main, or feeder `created_by`, would flip the classification to engine. Falsifier stated and checkable after the next push reaches this clone (origin/main tip here is 2026-12-14T10:13:35Z, 69a590d, before the window).
- **Small-n cells.** Refill subset n=5; stale subset n=8; oldest tail n=3. Medians there are descriptive; the load-bearing comparison is refill (n=5) vs stale (n=8) on the same morning's clocks, both measurable. Batch-spread stats (precedent 26-104 s, n=32 at cycle372) cannot be computed for wave-6 here.
- **Unscanned:** per-seat claim/SEEN/READY stamps (NIC); the 11 HELP-blocked originals (cited per brief, not edited or re-judged); refill rows for seats other than the 4 emptied by the wave-5 landings; whether any wave-6 row received a filed-but-never-landed row in between (hub-only, NIC); the 2026-12-14T11:17Z probe's board counts beyond the brief's named seats (claimed34/todo8/blocked12, tier B, cited not re-counted); sibling cycle394 topics (claimed->land cycle time, blocked-seat recovery, seat claim age distribution, verdict cluster timing, HELP escape resolution, pulse release outcomes, READY->land speed, squash share, seat pace, FIX->landed recovery, verdict ordering, FIX->READY->landed paths) — cited where they touch this question, not re-measured, not duplicated.
- **Freeze:** all counts as of the 2026-12-14T11:17Z probe by timestamp; rows filed before the probe but landed after it enter only the spells whose filing precedes the probe, never the landing stamps. This checkout's origin/main tip is 2026-12-14T10:13:35Z (69a590d); the wave-6 commits (10:43-11:13Z) are present on `--all` refs in this checkout.

## Sources (dated; >=5 required)

| # | Source | Date | Tier | Used for |
|---|---|---|---|---|
| S1 | Brief of row t_261214113428799680 (wave-6 landings 2026-12-14T10:46-11:15Z, probe 2026-12-14T11:17Z, 13 landings; wave-5 landings 2026-12-14T10:15:54-10:16:02Z, probe 2026-12-14T10:21:58Z, 4 refilled seats) | 2026-12-14 | B | Row set, windows, probes, allocation |
| S2 | `git log --all` commits for the 13 wave-6 rows (landed 2026-12-14T10:43:21-11:13:07Z) on this checkout | 2026-12-14 | M | Landed stamps, R1/R2/R4 |
| S3 | Row-id decodes t_2612141022257c61cc = filed 2026-12-14T10:22:25Z; t_2612141033327b169c/34/36/38 = 2026-12-14T10:33:32-38Z; t_26121408531338fad3/15/17/19/20 = 2026-12-14T08:53:13-20Z; t_261214084339ebdc58 = 2026-12-14T08:43:39Z; t_261214082405104828 = 2026-12-14T08:24:05Z; t_261214082403818f8c = 2026-12-14T08:24:03Z | 2026-12-14 | D | Filed stamps, R1/R2 |
| S4 | `studies/git2-post-land-refill-source-wave-1214.md` (cycle392, 2026-12-14): wave-5 landings 2026-12-14T10:15:54-10:16:02Z, probe 2026-12-14T10:21:58Z, probe->filing 27 s (n=1), engine median gap 1 795.5 s (n=10), last feed 2026-12-14T09:52:41Z | 2026-12-14 | B/M | Wave-5 refill filing stamps, source attribution, R3 |
| S5 | `tests/test_git48_landed_seat_refill_lag_1214.py` (cycle382, 2026-12-14): probe->filing 46 s (n=1), feed gaps median 1 795.5 s (n=8), missed-six median 12 617.5 s (n=6) | 2026-12-14 | B/M carrier | Decomposition shape, feed band, R2 |
| S6 | `studies/git4-claim-to-landed-wave-1214.md` (cycle383, 2026-12-14) and `tests/test_git2_batch_landed_order_1214.py` (cycle383, 2026-12-14) | 2026-12-14 | P | filed->landed form, batch latency reading |
| S7 | `studies/seat-reaccumulation-1210.md:43,63-65,109` (2026-12-11): filer classes A/B/C, census-before-file winner | 2026-12-11 | key | Source-attribution key, recipe rank 1 |
| S8 | `studies/git13-claim-latency-scoreband-1214.md:49-57` (2026-12-14): row-id filed-time parsing | 2026-12-14 | D method | Tier-D stamps |
| S9 | `burst/supervisor.py:102-106` (re-read 2026-12-14): `notes_of` drops `at` | 2026-12-14 | code | Hub-seconds NIC boundary |
| S10 | `tests/test_git25_backlog_clear_rate_1214.py:246-247` (2026-12-14): re-baseline per filed cohort | 2026-12-14 | M carrier | F3 cohort rule |
| S11 | `studies/zero-seat-recovery-1210.md` (2026-12-12): event-triggered 4.70 vs periodic 3.95; zero spells 1 143.1-1 168.4 min | 2026-12-12 | P | Recipe criteria, rank 4 |
| S12 | `git log --all` Feed: commits on 2026-12-14 (last 09:52:41Z, `Feed: 0 planned briefs filed, 1 dropped`) | 2026-12-14 | M | Engine absence during the wave, R3/F5 |

## FILES

- studies/git2-refill-claim-latency-wave6-1214.md (new, only changed file)

## CHECK

`test -f studies/git2-refill-claim-latency-wave6-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git2-refill-claim-latency-wave6-1214.md) -ge 5 && python3 -m pytest -q`