# SL-GOAL study: git25 seat wave-28 pace — one 16-seat 52 s train emptied 8 seats; zero of the 8 returned inside 3 h; seat-age clock, not row age, ranks a refill

Slug: `git25-seat-wave28-pace-1214` · Seat: git25 · Row: `t_2612141843334fbcda` · Cycle: fill8-cycle434 · Study date: 2026-12-14 · Freeze (newest commit in `git log` read this run): `606b1c1` 2026-12-14T21:29:23Z.

FILES: studies/git25-seat-wave28-pace-1214.md (new, this file only)

Scope note: `opencode.json` carries a pre-existing unstaged harness edit present before this row's first edit (made by the harness to configure this session). It is not row work, is never staged, and is never committed by this row (same handling as `studies/git41-seat-wave19-pace-1214.md`, 2026-12-14).

## STUDY note (FIRST-GO, written before the first body line)

- **ASKS:** one 15-60 min study for seat git25 in fill8-cycle434. Wave-28 emptied the 8 seats this row's batch refills (git25,31,35,37,39,40,48,50; brief-stated probe: claimed20/todo26/blocked13, scoped landed >=1786, zero-open on all 8). Question: what was each emptied seat's pace — filed→landed lag (row clock), gap from its own previous landing (seat clock) and position in the landing train (wave clock) — is wave-28 one sweep or 8 independent paces, what did the brief's "routing-out / lease expiry" attribution actually show in git, and which single rule decides when a zero-open seat should be re-filled (by queue order, by claim, or by route-out) with the deciding numbers. Deliverable is this one file: question, method (row sets + time fields, bands), results table (n + medians/rates), ranked recipe with deciding numbers, limits/unscanned scope, >=5 dated citations. No engine/bot code, no other file.
- **BEST:** reuse-after-audit, then measure this wave. The three-clock split and the filed→landed form are owned by `studies/git4-claim-to-landed-wave-1214.md` (2026-12-14) and `studies/git2-refill-claim-latency-wave32-1214.md` (2026-12-14); the pickup-index law `lag = -14.35 + 15.69 x idx`, R2 = 0.989 (n = 58) by `studies/git42-refill-claim-latency-wave7-1214.md` (2026-12-14); the train-detection rule (clusters separated by > 300 s) is git42's, kept identical for comparability; the wave-numbering key (a batch's zero-open list equals the train's seat set) and the commit→hub bracket [136, 212] s by `studies/git15-seat-claim-age-distribution-wave30-1214.md` (2026-12-14); routed-vs-queued deciding numbers by `studies/git19-wave286-routing-tail-1214.md` (2026-12-14); tier-D row-id decode by `tests/test_git48_landed_seat_refill_lag_1214.py` (2026-12-14). Gaps only this file fills: (1) no wave-28 cohort file exists; (2) wave-28 is the largest landing train measured on 2026-12-14 (n = 16) and the first train big enough to fit the pickup law inside one cohort rather than across waves; (3) the brief's routing-out/lease-expiry attribution is read against git for the first time (git2 named it unscanned at its freeze); (4) no study has priced the return latency of a batch's own 8 refill rows (the seats that got this row) against the non-batch 8 that landed a pre-existing plan/kit row.
- **DATA:** measured 2026-12-14 in this worktree from `git log` (committer stamps → UTC, tier M; committer offsets are -05:00, so an unconverted reading is 5 h wrong — the trap carried by `studies/git4-claim-to-landed-wave-1214.md:39-40`, re-verified this run) and row-id decodes `t_YYMMDDHHMMSS` = filing second UTC (tier D). HEAD `606b1c1`; all 16 wave-28 commits verified ancestors of HEAD this run. Hub facts (wave-28 probe counts, the zero-open list, the emptying attribution routing-out/lease-expiry, scoped landed >=1786) are brief-stated tier B. Per-row claimed/SEEN/READY instants are not in this clone (`burst/supervisor.py:102-106` drops the note event `at`; the claim POST stamps nothing), so filed→landed is reported as the upper bound on claim→landed and never as a claim point.
- **PLAN:** (1) freeze the wave-28 cohort from the brief's 8 zero-open seats + the measured train and verify cohort completeness and the wave-numbering key; (2) decode filing stamps and compute per-row row clock, seat clock, pickup index; (3) fit lag on pickup index (OLS, R2) and compare with git42's pooled law and git2's wave-32 fit; (4) read the routing-out/lease-expiry attribution against git (ownership check: does any of the 8 rows land under another seat?); (5) measure the batch's own 8 refill rows' return latency to the freeze, against the non-batch 8; (6) name the winning rule with deciding numbers; (7) state limits/unscanned scope; (8) checker runs the brief CHECK, the freshness tool and the full suite; (9) commit only this file by explicit path.
- **DONE-10/10:** file exists non-empty; brief CHECK dated count >= 5; question, method (row sets + time fields + bands), results tables (n + medians/rates), ranked recipe with named winner and deciding numbers, limits/unscanned scope all present; only this file staged and committed (the harness `opencode.json` edit never staged); brief CHECK, freshness tool (exit 0) and full suite green.

Note on form: the kit preamble names `tools/test_study_door.py` as the FIRST-GO check; `find . -name "*study_door*"` returns nothing in this checkout (measured this run before the first edit), so per in-tree precedent (`studies/git2-refill-claim-latency-wave32-1214.md`, 2026-12-14) the note ships inside the deliverable plus the brief CHECK and the freshness tool; no door pass is claimed.

## Question

The wave-28 landing train of 2026-12-14T18:28:38-30Z emptied 16 seats, 8 of which (git25,31,35,37,39,40,48,50) were zero-open at this row's probe and were refilled by the fill8-cycle434 batch — this row is one of those 8. For that cohort: what was each row's pace on the three clocks (filed→landed, gap since the seat's own previous landing, and position in the train), is wave-28 one sweep or 8 independent paces, what does the brief's routing-out/lease-expiry attribution show when read against git, and which single rule decides when a zero-open seat should be filled rather than left for the queue or routed out?

## Method

Tiers: **M** = measured in git this run (committer stamps → UTC); **D** = row-id decode (`t_` + first 12 digits are `YYMMDDHHMMSS` UTC, the filing second); **B** = brief/hub-stated, not re-measurable in clone; **NIC** = not in clone.

- **Row set (wave-28 cohort, n=16 seats, tier M + D):** the single landing train at 2026-12-14T18:28:38-30Z — the 16 seat commits whose committer stamps fall inside that window. A train is a cluster of seat commits separated by > 300 s (git42's definition, kept identical for comparability). Cohort verified complete: the 16 commits are 16 distinct seats (no seat twice), each names its own row id, and each is an ancestor of HEAD `606b1c1` (checked per sha this run).
- **Wave-numbering key (tier B, method from git15):** the brief's 8 zero-open seats are a subset of the 16 train seats, exactly — so the wave-28 zero-open list and the wave-28 train denote the same event from two sides. The other 8 train seats (git2,4,8,12,15,16,17,21) already held a row and were not zero-open at probe.
- **Time fields:** `filed` = row-id decode (D); `landed` = committer stamp → UTC (M); `seat gap` = landed minus this seat's own previous landing (M). `hub LANDED` is NIC per row; the commit→hub bracket [136, 212] s (git15, wave-8 measured) is used only to place the hub window, never to quote a hub second.
- **Bands:** fresh <= 100 min, carried > 100 min (git2's wave-6/7 fast-leg definition); train = cluster of seat commits separated by > 300 s; pickup index = for a row, the number of train starts s with `filed <= s <= landed` (git42's definition, kept identical).
- **Statistics:** median (linear interpolation for even n), p25/p75 by index, OLS of lag on pickup index with its R2, all computed this run with stdlib arithmetic; no library beyond stdlib.
- **Freeze / censoring:** `606b1c1` at 2026-12-14T21:29:23Z is the newest commit read. The 8 refill rows filed by fill8-cycle434 at 2026-12-14T18:43:3xZ (tier D, this row among them) have no commit at the freeze, so every refill-latency number for them is a censored lower bound at the freeze, never a point.

## Results

### R1 — wave-28 cohort, the 16 seat commits in one train (tier M stamps, tier D filing)

| idx | Seat | Row | Filed (D) | Landed (M) | Lag (min) | Seat gap (min) | Pickup idx | Fill tag | Zero-open at probe (B) |
|---:|---|---|---|---|---:|---:|---:|---|---|
| 0 | git2 | `t_2612141222537eb7cb` | 12:22:53Z | 18:28:38Z | 365.75 | 390.2 | 19 | no-fill-tag | no |
| 1 | git4 | `t_26121413403512e445` | 13:40:35Z | 18:28:41Z | 288.10 | 300.1 | 14 | fill4-cycle405 | no |
| 2 | git21 | `t_26121415505090ad03` | 15:50:50Z | 18:28:43Z | 157.88 | 165.4 | 7 | fill3-cycle418 | no |
| 3 | git37 | `t_2612141311176c78d6` | 13:11:17Z | 18:28:46Z | 317.48 | 330.7 | 16 | fill3-cycle402 | **yes** |
| 4 | git12 | `t_261214162555c49ada` | 16:25:55Z | 18:28:48Z | 122.88 | 135.4 | 6 | fill4-cycle421 | no |
| 5 | git40 | `t_261214141100335d2d` | 14:11:00Z | 18:28:53Z | 257.88 | 270.7 | 12 | fill3-cycle408 | **yes** |
| 6 | git35 | `t_26121414223901a1cf` | 14:22:39Z | 18:28:59Z | 246.33 | 255.8 | 11 | fill6-cycle409 | **yes** |
| 7 | git17 | `t_261214121345d41c53` | 12:13:45Z | 18:29:03Z | 375.30 | 390.5 | 19 | fill23-cycle396 | no |
| 8 | git15 | `t_2612141635468ee333` | 16:35:46Z | 18:29:06Z | 113.33 | 120.9 | 5 | fill3-cycle422 | no |
| 9 | git8 | `t_2612141213382acc93` | 12:13:38Z | 18:29:08Z | 375.50 | 390.4 | 19 | fill23-cycle396 | no |
| 10 | **git25** | **`t_261214162600f57636`** | **16:26:00Z** | **18:29:11Z** | **123.18** | **135.8** | **6** | **fill4-cycle421** | **yes** |
| 11 | git48 | `t_261214142244e54f2e` | 14:22:44Z | 18:29:13Z | 246.48 | 256.0 | 11 | fill6-cycle409 | **yes** |
| 12 | git50 | `t_261214121402f077e5` | 12:14:02Z | 18:29:15Z | 375.22 | 391.2 | 19 | fill23-cycle396 | **yes** |
| 13 | git16 | `t_2612141658011777b0` | 16:58:01Z | 18:29:24Z | 91.38 | 105.7 | 4 | fill1-cycle424 | no |
| 14 | git39 | `t_261214141059608313` | 14:10:59Z | 18:29:27Z | 258.47 | 271.4 | 12 | fill3-cycle408 | **yes** |
| 15 | git31 | `t_261214132047922b22` | 13:20:47Z | 18:29:30Z | 308.72 | 316.2 | 15 | fill7-cycle403 | **yes** |

Filing cohorts: 4 rows filed at 12:1x-12:2xZ, 3 at 13:1x-13:4xZ, 4 at 14:1x-14:2xZ, 1 at 15:5xZ, 4 at 16:2x-16:5xZ. No row in the train was filed after 16:58:01Z — the freshest row preceded the train by 90.6 min.

### R2 — clock distributions (n=16, tier D→M)

| Clock | n | min | p25 | median | p75 | max |
|---|---:|---:|---:|---:|---:|---:|
| Row clock, filed→landed (min) | 16 | 91.38 | 157.88 | **258.17** | 365.75 | 375.50 |
| Seat clock, gap from own previous landing (min) | 16 | 105.73 | 165.45 | **271.02** | 390.18 | 391.17 |
| Pickup index (train starts survived) | 16 | 4 | 6 | **12** | 19 | 19 |
| Train internals: 15 inter-landing gaps (s) | 15 | 2 | 3 | **3** | 4 | 9 |
| Brief's 8 (zero-open) row clock (min) | 8 | 123.18 | 246.48 | 258.17 | 317.48 | 375.22 |
| Non-brief 8 row clock (min) | 8 | 91.38 | 113.33 | 222.99 | 375.30 | 375.50 |

Subset rates: fresh (<= 100 min) 1/16 = 6.25% (git16, 91.38 min); carried 15/16 = 93.75%. Cohort seat-minutes 4023.90 = 67.06 seat-hours; the brief's 8 carry 2133.77 = 52.4% of it.

### R3 — one sweep, not 8 independent paces

All 16 landings fall in one 52 s window (18:28:38Z to 18:29:30Z) with inter-landing gaps of 2-9 s (median 3 s): the wave clock is the same for all 16 seats. The seat clock is not: its span is 105.73-391.17 min (3.70x spread) and the row clock's is 91.38-375.50 min (4.11x). Applied to the brief's 8, the row clock still spreads 123.18-375.22 min (3.04x), so a per-seat pace reading of the batch would disagree on ordering by up to 252 min, while the wave clock orders all 16 identically. The train is the largest measured on 2026-12-14 (57 trains that day; the next largest is 15), and the day's all-train cadence is a 15.04 min median (n=56 gaps).

### R4 — lag is a linear function of trains survived, inside one wave (n=16, R2 = 0.9906)

| Fit | Slope (min/train) | Intercept | R2 | n |
|---|---:|---:|---:|---:|
| **This study, wave-28 cohort (2026-12-14)** | **18.74** | **23.15** | **0.9906** | **16** |
| This study, brief's 8 seats only | 18.51 | 30.66 | 0.9778 | 8 |
| git2, wave-32 cohort (2026-12-14) | 20.33 | -22.02 | 0.9892 | 8 |
| git42 pooled fill rows (2026-12-14) | 16.88 | 11.08 | 0.7878 | 198 |
| git42 pooled reference (2026-12-14) | 15.69 | -14.35 | 0.989 | 58 |

The pooled fill-row set on 2026-12-14 recomputed this run: `lag = 11.08 + 16.88 x pickup_idx`, R2 = 0.7878, n = 198. Wave-28's cohort fit (18.74 min/train, R2 = 0.9906) reproduces git42's slope scale and git2's wave-32 R2 from a single wave rather than a pooled day. The slope (18.74) is larger than the observed 15.04 min train cadence, which is the sign of the pickup index counting train *starts* (a row filed mid-interval waits a partial interval): the correct spend rule is the pickup index, not elapsed minutes.

### R5 — the brief's routing-out / lease-expiry attribution, read against git

- **Ownership check (tier M):** of the 16 rows in the train, **0** landed under a seat other than the one naming them in the subject; each of the 8 zero-open seats landed its own row in this train. There is no git evidence of a routing-out for any of the 8 — a routed row would show as a landing under a different seat, and none does.
- **Consequence:** the seats emptied because *their own rows landed in one 52 s train*, not because work was routed out or a lease expired. The brief's attribution (tier B, "routing-out/lease expiry") is not supported by the in-clone record; it remains a hub claim read nowhere else (git2 named this attribution unscanned at its freeze, 2026-12-14T20:41:04Z).
- **What routing evidence exists, and it is not about these seats (tier M):** the 8 seats' pace says nothing about routed outcomes. The nearest dated routed evidence, cited not re-derived: routed-off rows land 4/6 = 66.7% vs 0/71 = 0% for rows left queued on git seats, with 1 of 4 landed routed rows (25%) then failing verify (`studies/git19-wave286-routing-tail-1214.md`, 2026-12-14); route→first-downstream median 450 s (n=3) and route→landed median 521 s (n=2), both small-n (`studies/git14-route-latency-1214.md`, 2026-12-14); blocked HELP seats escape by land 2/13 = 15.4% and resolve 0/13 (`studies/git40-blocked-seat-recovery-wave15-1214.md`, 2026-12-14).
- **Refill return latency (tier M + censor at 606b1c1, 21:29:23Z):** the 8 seats that were *not* in the brief's zero-open list landed a row filed 17:08:43Z-18:39:44Z after the train: return gaps 29.6, 30.0, 30.0, 60.7, 60.8, 134.4, 165.0 min, median 60.7 (n=7 measured; git21's return is censored). The 8 refill rows of the fill8-cycle434 batch (filed 18:43:3xZ, this row among them) have **0 landings at the freeze** — a censored lower bound of 165.8 min and counting at the freeze (18:43:3xZ → 21:29:23Z), versus 30-165 min for the non-batch 8. Sum of the batch's censored wait: 8 x 165.8 min = 1327 seat-min (a bound, never a point).

### R6 — git25's own seat pace (tier M, all burst-era git25 landings)

| Metric | Value | n | Basis |
|---|---|---:|---|
| git25 landings, burst era | 41 | 41 | seat-git25 commits, 2026-12-06T22:21:54Z → 2026-12-14T18:29:11Z |
| Active window Dec 10-14 landings | 36 | 36 | UTC days Dec 10, 11, 12, 13, 14 |
| Per-day counts (Dec 6, 8, 9, 10, 11, 12, 13, 14 UTC) | 2, 2, 1, 3, 4, 11, 11, 7 | 8 days | peak day Dec 12 (11) |
| All-era inter-landing gap, median | 5872 s (~97.9 min) | 40 gaps | consecutive landings |
| All-era min / max gap | 872 s / 154249 s | 1 each | min 14.5 min; max ~42.9 h |
| Active-window gap, median (Dec 10-14) | 5759 s (~96.0 min) | 35 gaps | consecutive landings |
| Active-window min / max gap | 872 s / 59962 s | 1 each | min ~14.5 min; max ~16.7 h |
| Last landing before this row | 2026-12-14T18:29:11Z | 1 | tier M, row `t_261214162600f57636` |
| 2x median-gap stall trigger (active window) | 11518 s (~191.97 min) | — | 2 x 5759 s |
| Wave-28 row clock (git25's own) | 123.18 min | 1 | filed 16:26:00Z → committed 18:29:11Z |
| Wave-28 seat gap (git25's own) | 135.8 min | 1 | previous git25 landing 16:13:25Z |
| Return from wave-28 landing to this row's landing | censored at 165.8 min+ | 1 | freeze 21:29:23Z |

git25's wave-28 row is the 4th-fastest of the 16 (123.18 min behind git16's 91.38, git15's 113.33 and git12's 122.88) and its seat gap (135.8 min) is 1.42x its own active-window median — a normal pace, not a stall, on the seat's own clock.

## Findings

F1. **Wave-28 is one sweep and its clock ranks every row.** 16 landings in 52 s with gaps of 2-9 s (median 3 s). The row clocks disagree by up to 284 min (91.38-375.50) and the seat clocks by 285 min (105.73-391.17), but the wave clock is identical for all 16 seats. The largest train measured on 2026-12-14 (57 trains that day; next largest 15) and the day's cadence is a 15.04 min median (n=56).

F2. **Refill latency inside this wave is pickup-index linear at R2 = 0.9906 (n=16).** `lag = 23.15 + 18.74 x pickup_idx` on the 16-row cohort; the brief's 8 alone give 18.51, R2 = 0.9778. The slope exceeds the 15.04 min train cadence because the pickup index counts train starts, so a row filed mid-interval waits a partial interval: spend from the index, never from elapsed minutes. A row's rank in a wave is fixed by how many trains it survived, which the row's filing second already determines.

F3. **The seats emptied by their own landing, not by routing-out.** 0 of 16 rows landed under another seat and all 8 zero-open seats landed their own row in this train. The brief's routing-out/lease-expiry attribution has no git support in this clone; it stays a tier-B hub claim. Routing evidence that exists (66.7% routed vs 0% queued; 25% verify-fail of landed) belongs to other rows and other seats and is cited, not re-derived.

F4. **The batch's own refill rows are the slowest returns of the wave.** The 8 seats outside the brief's zero-open list landed rows filed 17:08:43Z-18:39:44Z after the train in 29.6-165.0 min (median 60.7, n=7 measured). The fill8-cycle434 batch's 8 rows (filed 18:43:3xZ, this row among them) have 0 landings at the freeze, a censored >= 165.8 min — 0.8 min past the slowest non-batch return (165.0), so the batch is at or beyond the observed frontier rather than clearly past it, and the 8 censored waits sum to >= 1327 seat-min. The difference is provenance: the fast 8 landed pre-existing rows, the slow 8 needed new rows written first.

F5. **git25's pace is normal, not stalling.** 41 landings across the burst era, 36 in the Dec 10-14 window, median inter-landing gap 5759 s (~96.0 min), peak day 11 (Dec 12). git25's wave-28 row clock (123.18 min) is the 4th-fastest of 16 and its seat gap (135.8 min) is 1.42x its own median — inside the healthy band, nowhere near the 2x-median stall trigger (11518 s).

## Ranked recipe (winner first; deciding numbers)

| Rank | Rule | Deciding numbers |
|---|---|---|
| 1 (WINNER) | **Fill a zero-open seat by queue order at the next train boundary, priced by pickup index (trains survived), never by a routing-out and never by the seat's own row clock.** | Wave-28's 16-row cohort: lag = 23.15 + 18.74 x idx, R2 = 0.9906; 8/8 zero-open seats landed their own row in one 52 s train with 0 routings-out (tier M); the day's train cadence is 15.04 min (n=56), so a row filed before a train boundary survives that train. |
| 2 | **Budget a batch's own refill rows at one train-boundary-write + one pickup, not at the pre-existing-row return.** | Non-batch 8 returned in 29.6-165.0 min (median 60.7, n=7); the fill8-cycle434 batch's 8 rows have 0 landings at >= 165.8 min (freeze 21:29:23Z), at the slowest observed non-batch return rather than clearly past it, and >= 1327 censored seat-min across 8 seats. |
| 3 | **Treat routing-out as a blocked-seat tool only, and only past the 2x-median-gap stall trigger.** | Routing pays on blocked rows: 4/6 = 66.7% landed vs 0/71 = 0% left queued, and 1/4 landed routed rows (25%) then failed verify; git25's own gap is 1.42x its 96.0 min median against a 2x trigger of 191.97 min — no route-out is due. |

Winner: rule 1. It spends the fill from the one clock that ordered all 16 wave-28 rows identically (the train clock, 2-9 s gaps), priced by the pickup index that fits the cohort at R2 = 0.9906, and it refuses the two wrong moves the brief's language invites: no routing-out (0/16 rows show one, and routing's 25% verify-fail rate is a real cost) and no seat-clock re-ordering (the 8 seats' row clocks disagree by up to 252 min inside one batch). Rule 2 prices the batch's own rows honestly against the freeze instead of assuming the fast returns. Rule 3 keeps routing for the case it actually wins, and names the trigger that says git25 is not there.

## Limits / unscanned scope (stated honestly)

- **Hub legs NIC per row.** No board DB and no network in this clone; per-row claim, SEEN, READY, FIX and LANDED instants are not stored (`burst/supervisor.py:102-106` drops the note event `at`; the claim POST stamps nothing), so filed→landed is the upper bound on claim→landed and the hub window for wave-28 is bracketed by the commit→hub [136, 212] s (git15, wave-8) rather than quoted.
- **Routing-out attribution is unread, not disproven.** 0 of 16 rows landed under another seat is in-clone evidence that none of these 8 was routed out; it cannot see a routing that landed no row at all, nor a route that landed on a branch outside this clone's history. The attribution stays tier B and is honestly reported as unsupported rather than refuted.
- **The batch's refill return latency is censored, not measured.** At the freeze `606b1c1` (2026-12-14T21:29:23Z) the fill8-cycle434 batch's 8 rows have 0 landings; 165.8 min is a lower bound per row and 1327 seat-min a lower bound for the batch. git21's non-batch return is censored the same way, so the non-batch figures rest on n=7 of 8.
- **One wave, one seat, one day.** Wave-28 is a single train on 2026-12-14; its pickup slope (18.74) is one point against git42's pooled 16.88 (n=198) and git2's 20.33 (n=8), and the cadence (15.04 min) is this day's. The portable items are the pickup-index form and the train-boundary rule; the medians are descriptive for 2026-12-14, not fleet rates.
- **Unscanned scope.** Hub claim ages and the probe's counts are brief-stated and were not re-read from a live board this run. Non-batch-8 return rows are priced only where a commit exists at the freeze. The wave-27/wave-29 trains (17:58:20Z, 18:43:57Z) were not fitted as separate cohorts; only their positions and the cadence gaps are quoted. No engine, bot, or other module was touched.
- **No code changed.** This row adds one study file only; the `notes_of` `at`-dropping debt and any claim-age reducer remain out of scope.

## Sources (dated; reference date 2026-12-14)

Age classes per `tools/study_freshness_check.py`: tool/model/API sources within 60 days (after 2026-10-15); method sources within 2 years (after 2024-12-14). All dated citations below fall inside the windows.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's brief (SL-GOAL fill8-cycle434): wave-28 seats git25,31,35,37,39,40,48,50; claimed20/todo26/blocked13; zero-open on all 8; scoped landed >=1786; emptying attribution routing-out/lease-expiry; row `t_2612141843334fbcda` | 2026-12-14 | tool (row brief, hub-relayed) | cohort seats, probe mix, tier-B attribution |
| S2 | `git log` measured this run at HEAD `606b1c1` (2458 commits reachable; the 16-row wave-28 train 2026-12-14T18:28:38-30Z; 57 trains that day; per-seat row/seat clocks and pickup indices; 41 git25 landings; ownership check 0/16) | 2026-12-14 | tool (git measurement) | all tier-M numbers |
| S3 | `studies/git2-refill-claim-latency-wave32-1214.md` (2026-12-14): pickup-index law `lag = -22.02 + 20.33 x idx`, R2 = 0.9892 (n=8); fresh/carried bands; BASE/freeze convention; names the routing-out attribution unscanned | 2026-12-14 | method | pickup law reference, bands, attribution gap |
| S4 | `studies/git42-refill-claim-latency-wave7-1214.md` (2026-12-14, cited via S3): pooled fill-row set and slope 15.69, R2 = 0.989 (n=58); train definition (clusters separated by > 300 s) | 2026-12-14 | method | train definition, pooled law |
| S5 | `studies/git15-seat-claim-age-distribution-wave30-1214.md` (2026-12-14): commit→hub-land bracket [136, 212] s; wave-numbering key (a batch's zero-open list equals the train's seat set); claim instants NIC | 2026-12-14 | method | hub bracket, wave numbering |
| S6 | `studies/git19-wave286-routing-tail-1214.md` (2026-12-14): routed 4/6 = 66.7% landed, 0/71 = 0% queued, 1 of 4 landed routed rows (25%) CODEX-VERIFY FAIL, forge 11 s second acceptance | 2026-12-14 | method | routing-out deciding numbers |
| S7 | `studies/git14-route-latency-1214.md` (2026-12-14): route→first-downstream median 450 s (n=3), route→landed median 521 s (n=2), 1 of 3 VERIFY-FIX | 2026-12-14 | method | routing latency scale |
| S8 | `studies/git40-blocked-seat-recovery-wave15-1214.md` (2026-12-14): blocked HELP seats escape by land 2/13 = 15.4%, resolve 0/13 | 2026-12-14 | method | blocked-seat recovery framing |
| S9 | `burst/supervisor.py:102-106` `notes_of` keeps `{by, note}` and drops the event `at` (re-read this run) | 2026-12-10 | tool | hub-legs NIC evidence |
| S10 | `tests/test_git48_landed_seat_refill_lag_1214.py` (2026-12-14, read this run): tier-D row-id decode `t_YYMMDDHHMMSS` as filing second UTC | 2026-12-14 | method | decode method |
| S11 | `studies/git41-seat-wave19-pace-1214.md` (2026-12-14) and `studies/git28-seat-wave20-pace-1214.md` (2026-12-14): seat-pace study form (three clocks, three-clock split, tier discipline) and the `opencode.json` handling precedent | 2026-12-14 | method | study form, scope-note precedent |

Dated tally: S1-S11 = 11 dated sources, all 2026-12-10 to 2026-12-14, inside the 60-day tool threshold and 2-year method threshold at reference date 2026-12-14.

## CHECK

Brief CHECK: `test -f studies/git25-seat-wave28-pace-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git25-seat-wave28-pace-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git25-seat-wave28-pace-1214.md --today 2026-12-14` (expect exit 0, no STALE line).

Scope: `git status --porcelain` shows only `studies/git25-seat-wave28-pace-1214.md` added; the pre-existing harness `opencode.json` edit is left untouched and never staged.

## FILES

studies/git25-seat-wave28-pace-1214.md (new, this file only)