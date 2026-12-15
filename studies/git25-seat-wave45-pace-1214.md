# SL-GOAL study: git25 seat wave-45 pace — one 12-seat 61 s train at 23:13:45Z emptied 11 seats (git11 still covered); lag is pickup-index linear at R2 = 0.9976 (n = 12); git25's 284.68 min seat gap is wave-bound, not a stall

Slug: `git25-seat-wave45-pace-1214` · Seat: git25 · Row: `t_261214232716bba754` · Cycle: fill11-cycle461 · Study date: 2026-12-14 · Freeze (HEAD in `git log` read this run): `6a29207` 2026-12-14T19:13:48-05:00 = 2026-12-15T00:13:48Z.

FILES: studies/git25-seat-wave45-pace-1214.md (new, this file only)

Scope note: `opencode.json` carries a pre-existing unstaged harness edit present before this row's first edit (made by the harness to configure this session). It is not row work, is never staged, and is never committed by this row (same handling as `studies/git25-seat-wave28-pace-1214.md`, 2026-12-14).

## STUDY note (FIRST-GO, written before the first body line)

- **ASKS:** one 15-60 min study for seat git25 in fill11-cycle461. Wave-45 emptied git25 among 11 zero-open seats (git12,13,14,15,16,23,24,25,40,47,49; git11 still covered; brief-stated hub window 2026-12-14T23:17:13-45Z, probe claimed27/todo17/blocked15, scoped landed >=1881). Question: what was each emptied seat's pace — filed→landed lag (row clock), gap since its own previous landing (seat clock), refill leg (filed minus previous landing), and position in the landing train (wave clock) — is wave-45 one sweep or 12 independent paces, what did the ~3 min hub-vs-commit offset show, what is git25's own pace on the same clocks, and which single rule decides when a zero-open seat should be filled (by queue order priced by pickup index, by its seat clock, or by routing out) with the deciding numbers. Deliverable is this one file: question, method (row sets + time fields, bands), results table (n + medians/rates), ranked recipe with deciding numbers, limits/unscanned scope, >=5 dated citations. No engine/bot code, no other file.
- **BEST:** reuse-after-audit, then measure this wave. The three-clock split is owned by `studies/git4-claim-to-landed-wave-1214.md` (2026-12-14) and, on this same seat, by `studies/git25-seat-wave28-pace-1214.md` (2026-12-14); the train definition (clusters of seat commits separated by >300 s) and the pickup-index law are git42's (`studies/git42-refill-claim-latency-wave7-1214.md`, 2026-12-14), the fresh/carried bands and a single-wave fit are git2's (`studies/git2-refill-claim-latency-wave32-1214.md`, 2026-12-14), the commit→hub bracket [136, 212] s and the wave-numbering key are git15's (`studies/git15-seat-claim-age-distribution-wave30-1214.md`, 2026-12-14), the tier-D row-id decode is `tests/test_git48_landed_seat_refill_lag_1214.py` (2026-12-14), and the censored-bracket discipline for a landing commit absent at freeze is the adjacent wave-46 study's (`studies/git44-seat-wave46-pace-1214.md`, 2026-12-14). Gaps only this file fills: (1) no wave-45 pace file exists (slug searched free at filing; no `*wave45*` study in this tree at freeze); (2) unlike wave-46, whose landing commits were absent at its freeze, the wave-45 train is fully measurable in HEAD ancestors, so its three clocks can be priced as points; (3) the 11-zero-open-plus-git11-still-covered split prices the covered seat as the fast control (pre-filed row) against the 11 that needed new refill rows; (4) git25's own wave-45 row is the wave-28 pace study's row, so this seat's stall trigger can be re-read after a seat gap that exceeds it.
- **DATA:** measured 2026-12-14 in this worktree from `git log` at HEAD `6a29207` (2538 commits reachable; committer stamps converted -05:00 → UTC, tier M — an unconverted reading is 5 h wrong) and row-id decodes `t_YYMMDDHHMMSS` = filing second UTC (tier D). All 12 wave-45 commit shas verified ancestors of HEAD this run. Hub facts (2026-12-14T23:17:13-45Z window, probe counts claimed27/todo17/blocked15, doubles list, zero-open list, scoped landed >=1881) are brief-stated tier B, quoted never recomputed. Per-row claimed/SEEN/READY/LANDED instants are not in this clone (`burst/supervisor.py:102-106` drops the note event `at`; the claim POST stamps nothing), so filed→landed is the upper bound on claim→landed and never a claim point. Sibling fill11-cycle461 wave-45 studies in flight beyond the freeze (other facets: claimed-to-land, blocked-seat recovery, verdict ordering/cluster) are gap-only vs this file and are not pooled here.
- **PLAN:** (1) freeze HEAD and verify the 12-seat train in git (one train, 12 distinct seats, each naming its own row); (2) decode filings and compute per-row row clock, seat clock, refill leg and pickup index for the 12; (3) fit lag on pickup index (OLS, R2) for the 12 and for the zero-open 11, against the Dec 14 train cadence and the git42/git2/wave-28 references; (4) bracket the hub window against the commit window; (5) price git25's own history (all-era and Dec 10-14 gaps, 2x stall trigger) and the cohort's post-wave returns to the freeze, censored where no commit exists; (6) name the winning rule with deciding numbers; (7) state limits/unscanned scope; (8) checker runs the brief CHECK, the freshness tool and the full suite; (9) commit only this file by explicit path (the harness `opencode.json` edit is never staged).
- **DONE-10/10:** file exists non-empty; brief CHECK dated count >= 5; question, method (row sets + time fields + bands), results tables (n + medians/rates), ranked recipe with named winner and deciding numbers, limits/unscanned scope all present; only this file staged and committed; brief CHECK, freshness tool (exit 0) and full suite green.

Note on form: the kit preamble names `tools/test_study_door.py` as the FIRST-GO check; `find . -name "*study_door*"` returns nothing in this checkout (measured this run before the first edit; `tools/` holds `study_freshness_check.py` only), so per in-tree precedent (`studies/git25-seat-wave28-pace-1214.md`, 2026-12-14) the note ships inside the deliverable plus the brief CHECK and the freshness tool; no door pass is claimed.

## Question

The wave-45 landing train emptied git25 (this seat) among 11 zero-open seats at the 2026-12-14 probe (hub window 23:17:13-45Z, tier B; git11 landed in the same batch but stayed covered). In git the batch is one train of 12 seat commits at 23:13:45-23:14:46Z (tier M, measured this run). For that cohort: what was each seat's pace on the three clocks (filed→landed, gap since its own previous landing, position in the train) plus the refill leg between them, is wave-45 one sweep or 12 independent paces, what does git25's own pace history say about its wave-45 leg, and which single rule decides how a zero-open seat is filled rather than left to the queue or routed out?

## Method

Tiers: **M** = measured in git this run (committer stamps → UTC); **D** = row-id decode (`t_` + first 12 digits are `YYMMDDHHMMSS` UTC, the filing second); **B** = brief/hub-stated, not re-measurable in clone; **NIC** = not in clone.

- **Row set (wave-45 cohort, n = 12 seats, tier M + D):** the single landing train at 2026-12-14T23:13:45-46Z — the 12 seat commits whose committer stamps fall inside that window, seats git23,14,25,11,13,40,24,12,49,16,15,47 in train order. A train is a cluster of seat commits (subjects naming `(burst agent gitXX, row t_…)`) separated by >300 s (git42's definition, kept identical). Cohort verified complete: 12 distinct seats (none twice), each names its own row id, each sha an ancestor of HEAD `6a29207`, and the seat set is exactly the brief's 12 landed seats (tier B list vs tier M train agree). On 2026-12-14 there are 67 such trains (403 seat commits); wave-45 is the 64th of 67 trains by start order (0-based index 63), preceded by the 63rd at 22:58:34Z and followed by the 65th at 23:28:52Z (the wave-46 batch, 11 seats, `studies/git44-seat-wave46-pace-1214.md`, 2026-12-14).
- **Wave-numbering key (tier B, method from git15):** the brief's 11 zero-open seats are the 12 train seats minus git11 (still covered) — so the wave-45 zero-open list and the wave-45 train denote the same event from two sides, as in wave-28.
- **Time fields:** `filed` = row-id decode (D); `landed_commit` = committer stamp → UTC (M); `seat gap` = landed_commit minus this seat's own previous landing commit (M); `refill leg` = filed minus previous landing commit (D − M, so seat gap = refill leg + row clock exactly); `hub LANDED` is NIC per row — the hub window is tier B only, bracketed against the commit window below, never quoted per seat.
- **Bands:** fresh <= 100 min, carried > 100 min (git2's fast-leg definition); train = cluster separated by >300 s; pickup index = for a row, the number of Dec 14 train starts `s` with `filed <= s <= landed_commit` (git42's definition, kept identical; all 12 rows were filed on 2026-12-14, so the count is within-day complete).
- **Statistics:** median (statistics.median), p25/p75 by linear interpolation between closest ranks, OLS of lag on pickup index with its R2, computed this run with stdlib arithmetic on unrounded seconds; table values rounded to 2 dp after fitting.
- **Freeze / censoring:** HEAD `6a29207` at 2026-12-14T19:13:48-05:00 = 2026-12-15T00:13:48Z is the newest commit read. A seat with no further landing commit by the freeze is reported as censored at `freeze − landed_commit`, never as a point. This row `t_261214232716bba754` filed 23:27:16Z (D) is unlanded at the freeze, so its own refill-landed leg is censored at 2792 s.

## Results

### R1 — wave-45 cohort, the 12 seat commits in one train (tier M stamps, tier D filings)

| idx | Seat | Row | Filed (D) | Landed commit (M) | Lag (min) | Seat gap (min) | Refill leg (min) | Pickup idx | Fill tag | Zero-open at probe (B) |
|---:|---|---|---|---|---:|---:|---:|---:|---|---|
| 0 | git23 | `t_2612141906501108b4` | 19:06:50Z | 23:13:45Z | 246.92 | 254.95 | 8.03 | 16 | fill7-cycle436 | **yes** |
| 1 | git14 | `t_2612141941297fc0a5` | 19:41:29Z | 23:13:49Z | 212.33 | 224.48 | 12.15 | 14 | fill8-cycle439 | **yes** |
| 2 | **git25** | **`t_2612141843334fbcda`** | **18:43:33Z** | **23:13:52Z** | **270.32** | **284.68** | **14.36** | **18** | **fill8-cycle434** | **yes** |
| 3 | git11 | `t_26121422532797e30e` | 22:53:27Z | 23:13:55Z | 20.47 | 28.83 | 8.36 | 2 | SL-PLAN round 54 | no (still covered) |
| 4 | git13 | `t_261214185631a6c92e` | 18:56:31Z | 23:13:58Z | 257.45 | 270.02 | 12.57 | 17 | fill6-cycle435 | **yes** |
| 5 | git40 | `t_261214184342966aea` | 18:43:42Z | 23:14:04Z | 270.37 | 285.18 | 14.81 | 18 | fill8-cycle434 | **yes** |
| 6 | git24 | `t_261214182115983cf9` | 18:21:15Z | 23:14:08Z | 292.88 | 300.77 | 7.89 | 19 | fill8-cycle432 | **yes** |
| 7 | git12 | `t_2612141941287a2a84` | 19:41:28Z | 23:14:15Z | 212.78 | 224.65 | 11.87 | 14 | fill8-cycle439 | **yes** |
| 8 | git49 | `t_261214194137da0bae` | 19:41:37Z | 23:14:21Z | 212.73 | 224.85 | 12.12 | 14 | fill8-cycle439 | **yes** |
| 9 | git16 | `t_261214204129ef27d0` | 20:41:29Z | 23:14:31Z | 153.03 | 165.70 | 12.67 | 10 | fill1-cycle445 | **yes** |
| 10 | git15 | `t_2612141951252bee66` | 19:51:25Z | 23:14:44Z | 203.32 | 211.18 | 7.86 | 13 | fill4-cycle440 | **yes** |
| 11 | git47 | `t_261214194136f32f7f` | 19:41:36Z | 23:14:46Z | 213.17 | 225.30 | 12.13 | 14 | fill8-cycle439 | **yes** |

Filing cohorts: 1 row filed 18:21-18:56Z in the fill8-cycle432/434/435 group (git24, git25, git40, git13 = 4 rows), 5 rows filed 19:06-19:51Z around the fill8-cycle439 batch (git23, git14, git12, git49, git47, git15 — 6 rows), 1 at 20:41Z (git16), and git11 at 22:53:27Z, 20.5 min before the train. No zero-open row was filed after 20:41:29Z — the freshest zero-open row preceded the train by 152.37 min; only the still-covered git11 was fresh.

### R2 — clock distributions (n = 12, tier D→M)

| Clock | n | min | p25 | median | p75 | max |
|---|---:|---:|---:|---:|---:|---:|
| Row clock, filed→landed commit (min) | 12 | 20.47 | 210.08 | **212.98** | 260.67 | 292.88 |
| Seat clock, gap from own previous landing (min) | 12 | 28.83 | 221.15 | **225.08** | 273.69 | 300.77 |
| Refill leg, filed − previous landing (min) | 12 | 7.86 | 8.28 | **12.13** | 12.60 | 14.81 |
| Pickup index (Dec 14 train starts survived) | 12 | 2 | 13.75 | **14** | 17.25 | 19 |
| Train internals: 11 inter-landing gaps (s) | 11 | 2 | 3 | **4** | 7 | 13 |
| Zero-open 11, row clock (min) | 11 | 153.03 | 212.73 | 213.17 | 257.45 | 292.88 |
| Zero-open 11, seat clock (min) | 11 | 165.70 | 224.65 | 225.30 | 270.02 | 300.77 |

Subset rates: fresh (<= 100 min) 1/12 = 8.3% (git11, 20.47 min, the still-covered seat); carried 11/12 = 91.7%. Cohort row-clock seat-minutes sum to 2565.77 min = 42.76 seat-hours; the zero-open 11 carry 2545.30 min (99.2% of it). Excluding git11 the row clock still spreads 153.03-292.88 min (1.91x) and the seat clock 165.70-300.77 min (1.82x), while the wave clock is one 61 s window for all 12.

### R3 — hub window vs commit window, and the day's cadence

- **Commit window (M):** 23:13:45Z (`510e0d8b9`, git23) to 23:14:46Z (`8c1347a6f`, git47) = 61 s span, 11 internal gaps of 2-13 s (median 4 s): one sweep.
- **Hub window (B, this row's brief):** 23:17:13-45Z, a 32 s span. First-to-first offset commit→hub = 208 s; last-to-last = 179 s. Both offsets sit inside git15's wave-8 commit→hub bracket [136, 212] s (`studies/git15-seat-claim-age-distribution-wave30-1214.md`, 2026-12-14, cited). Per-seat hub order inside the 32 s window is NIC, so no per-seat hub lag is quoted and the two clocks are never pooled.
- **Day cadence (M, 2026-12-14):** 67 trains, 66 inter-train-start gaps, median 902 s = 15.03 min (min 778 s, max 3586 s). Wave-45's preceding gap (63rd train start 22:58:34Z → 64th start 23:13:45Z) is 911 s; the following gap (64th → 65th at 23:28:52Z) is 907 s — both within 1% of the day median, so wave-45 landed on an ordinary cadence boundary, not an early or late sweep.

### R4 — lag is a linear function of trains survived, inside one wave (n = 12, R2 = 0.9976)

| Fit | Slope (min/train) | Intercept (min) | R2 | n |
|---|---:|---:|---:|---:|
| **This study, wave-45 cohort (2026-12-14)** | **15.67** | **-6.87** | **0.9976** | **12** |
| This study, zero-open 11 only | 14.93 | 4.67 | 0.9952 | 11 |
| git42 pooled reference, fill rows (2026-12-14) | 15.69 | -14.35 | 0.989 | 58 |
| git25 wave-28 cohort, same seat (2026-12-14) | 18.74 | 23.15 | 0.9906 | 16 |
| git2, wave-32 cohort (2026-12-14) | 20.33 | -22.02 | 0.9892 | 8 |

Wave-45's slope (15.67 min/train) reproduces git42's pooled reference slope (15.69) to 0.02 min/train from a single 12-row train, and sits on the day's 15.03 min cadence. The intercept is near zero because a row filed just before a train (git11, pickup 2, lag 20.47 min; predicted 24.47 min) waits only for those trains. git25 itself: pickup 18 predicts 275.19 min vs measured 270.32 min (deviation -4.87 min, 1.8% of its lag) — its long row clock is fully priced by trains survived, not by seat behaviour.

### R5 — git25's own seat pace (tier M, all burst-era git25 landings to the freeze)

| Metric | Value | n | Basis |
|---|---|---:|---|
| git25 landings, burst era | 42 | 42 | seat-git25 commits, 2026-12-06T22:21:54Z → 2026-12-14T23:13:52Z |
| Active window Dec 10-14 landings | 37 | 37 | UTC days Dec 10, 11, 12, 13, 14 |
| Per-day counts (Dec 6, 8, 9, 10, 11, 12, 13, 14 UTC) | 2, 2, 1, 3, 4, 11, 11, 8 | 8 days | peak days Dec 12/13 (11 each) |
| All-era inter-landing gap, median | 5939 s (~98.98 min) | 41 gaps | consecutive landings |
| All-era min / max gap | 872 s / 154249 s | 1 each | min 14.5 min; max ~42.8 h |
| Active-window gap, median (Dec 10-14) | 5849 s (~97.48 min) | 36 gaps | consecutive landings |
| Active-window min / max gap | 872 s / 59962 s | 1 each | min ~14.5 min; max ~16.7 h |
| 2x median-gap stall trigger (active window) | 11698 s (~194.97 min) | — | 2 x 5849 s |
| Wave-45 row clock (git25's own) | 270.32 min | 1 | filed 18:43:33Z → committed 23:13:52Z (`7755b45b4`) |
| Wave-45 seat gap (git25's own) | 284.68 min = 17081 s | 1 | previous git25 landing 18:29:11Z (`4f5bc34e7`, the wave-28 train) |
| Decomposition of that seat gap | 862 s refill + 16219 s row clock = 17081 s | 1 | 0 s deviation (identity) |
| Return after wave-45 landing | censored at 59.93 min+ | 1 | freeze 2026-12-15T00:13:48Z |

Read against its own trigger, git25's wave-45 seat gap (284.68 min) is 2.92x its active-window median and 1.46x past the 190+ min 2x trigger — yet only 862 s (14.36 min) of it is refill (seat sitting with no row filed), and the pickup fit prices the 270.32 min row clock to within 4.87 min. The over-trigger gap is wave-bound, not a seat stall: git25 picked up its next row 14.36 min after landing in wave-28, then that row survived 18 train starts. This is the wave-28 study's own row (`t_2612141843334fbcda`, landed as `7755b45b4` in the wave-45 train), so the same seat that read "normal pace" in wave-28 (`studies/git25-seat-wave28-pace-1214.md`, 2026-12-14: row clock 123.18 min, seat gap 135.8 min = 1.42x median then) reads over-trigger in wave-45 purely because its row was filed earlier in the day relative to train boundaries (pickup 18 vs 6).

### R6 — returns after wave-45, to the freeze (tier M + censor at 2026-12-15T00:13:48Z)

- **git11 (still covered) returned:** next landing 23:58:42Z (`4da38c031`, row `t_2612142253556454ad` filed 22:53:55Z, its own lag 64.78 min), a return gap of 44.78 min from its wave-45 landing. It already held that row before the train landed, so no refill-filing lag was in its path.
- **The zero-open 11 did not return by the freeze:** 0/11 landings in the 59.03-60.05 min after their wave-45 commits; each is censored at >59-60 min, summing to >= 655.57 censored seat-min (a lower bound, never a point). This row for git25 was filed 23:27:16Z — 571 s after the hub window end 23:17:45Z (750 s after the commit window end) — and is itself unlanded at the freeze (>2792 s from filing).

## Findings

F1. **Wave-45 is one sweep and its clock ranks every row.** 12 landings in 61 s with gaps of 2-13 s (median 4 s), on an ordinary cadence boundary (907-911 s to the neighbouring train starts vs a 902 s day median, n = 66). The row clocks disagree by up to 272 min (20.47-292.88) and, excluding the still-covered git11, by 140 min (153.03-292.88); the wave clock is identical for all 12 seats.

F2. **Lag is pickup-index linear inside the wave at R2 = 0.9976 (n = 12).** `lag = -6.87 + 15.67 x pickup_idx`; the zero-open 11 alone fit at 14.93, R2 = 0.9952. The slope matches git42's pooled reference (15.69, n = 58) and the day's cadence (15.03 min): a row's rank in wave-45 was fixed by how many train starts it survived, which its filing second already determined. git11's fresh 20.47 min leg (pickup 2) and git24's carried 292.88 min leg (pickup 19) are the same law at its two ends.

F3. **Refill legs are short and tight; the row clock is the whole seat gap.** Refill legs span 7.86-14.81 min (median 12.13, n = 12): every seat had its wave-45 row filed within ~15 min of its previous landing. So seat gap = refill (minutes) + row clock (the variance), and a seat-pace reading that ignores the split attributes train-waiting to the seat.

F4. **git25's over-trigger seat gap is wave-bound, not a stall.** Seat gap 284.68 min = 1.46x past its own 2x trigger (11698 s), but decomposed as 862 s refill + 16219 s row clock, with the pickup fit predicting the row clock to 4.87 min. The same seat read 1.42x median in wave-28 with pickup 6; wave-45's pickup 18, not slower work, makes the gap. A 2x-median seat-gap trigger, read alone, false-flags exactly this case.

F5. **Covered seats return on pre-filed rows; zero-open seats wait for new rows.** git11 (still covered) returned in 44.78 min on a row filed before the train; the 11 zero-open seats have 0 returns at >= 59.03 min (censored, >= 655.57 seat-min in total). The refill batch's own rows (this row filed hub-end + 571 s) are the slow returns of the wave, as in wave-28 — provenance, not pace, separates them.

## Ranked recipe (winner first; deciding numbers)

| Rank | Rule | Deciding numbers |
|---|---|---|
| 1 (WINNER) | **Fill a zero-open seat by queue order at the next train boundary, priced by pickup index (trains survived) — never by the seat clock or a 2x-median gap alone, and never by routing out a seat that holds a live row.** | Wave-45 cohort: `lag = -6.87 + 15.67 x idx`, R2 = 0.9976 (n = 12); zero-open 11: R2 = 0.9952; day cadence 902 s median (n = 66); git25 seat gap 284.68 min = 2.92x its 97.48 min active median yet pickup-predicted to 4.87 min (862 s refill + 16219 s row clock), so the seat clock alone mis-ranks the batch's own seat. |
| 2 | **Budget a batch's own refill rows as censored waits, priced from the hub-end filing lag plus pickup — not at the covered-seat return.** | git11 returned in 44.78 min on a pre-filed row; the zero-open 11 have 0 returns at >= 59.03 min (>= 655.57 censored seat-min, freeze 2026-12-15T00:13:48Z); this row filed hub-end + 571 s and is unlanded > 2792 s. |
| 3 | **Keep routing-out for blocked/HELP seats past a stall trigger, verified per-row — it is not a pace tool for seats holding live rows.** Cited, not re-derived: routed rows landed 4/6 = 66.7% vs 0/71 = 0% queued, with 1/4 landed routed rows (25%) then failing verify (`studies/git25-seat-wave28-pace-1214.md` S6, 2026-12-14, citing `studies/git19-wave286-routing-tail-1214.md`, 2026-12-14); in wave-45 all 12 seats landed their own rows (0 routings-out, tier M). | 0/12 rows landed under another seat; git25 holds a live row (this one), so no route is due under rule 1's pricing. |
| 4 (REJECTED) | **Rank or stall-flag a seat by its seat-gap ratio to its own median (fast seat / slow seat).** One seat, two waves: git25 at 1.42x median in wave-28 (pickup 6) and 2.92x in wave-45 (pickup 18), same refill scale (14.36 min this wave). The ratio tracks trains survived, not the seat. | 135.8 min (wave-28) vs 284.68 min (wave-45) seat gaps on git25; refill legs 14.36 min of the latter. |

Winner: rule 1. It spends the fill from the one clock that ordered all 12 wave-45 rows identically (the train clock, 2-13 s gaps, 61 s span), priced by the pickup index that fits the cohort at R2 = 0.9976 with a slope equal to both the day cadence and git42's pooled law. It refuses the two wrong moves this wave invites: no stall-flagging git25 on its 2.92x seat gap (the decomposition and the fit show a wave-bound row, F3/F4), and no routing-out (0/12 rows show one, tier M). Rule 2 prices the batch's own refill rows honestly against the freeze instead of borrowing git11's covered-seat return. Rule 3 keeps routing for the blocked-seat case it actually wins, with its verify-fail cost named.

## Limits / unscanned scope (stated honestly)

- **Hub legs NIC per row.** No board DB and no network in this clone; per-row claim, SEEN, READY, FIX and hub-LANDED instants are not stored (`burst/supervisor.py:102-106` drops the note event `at`; the claim POST stamps nothing), so filed→landed commit is the upper bound on claim→landed and the wave-45 hub window is tier B bracketed by the 179-208 s commit→hub offsets (R3) rather than quoted per seat. The [136, 212] s bracket is git15's wave-8 measurement, cited, not re-derived.
- **Probe counts are tier B.** claimed27/todo17/blocked15, the doubles list (git1,2,3,4,8,9,10,19,21,27,34,42), zero-open list and scoped landed >=1881 are from this row's brief (2026-12-14) and were not re-read from a live board this run; the in-clone check is only that the 12 train seats match the brief's landed list exactly.
- **Returns are censored at the freeze, not measured.** Freeze `6a29207` (2026-12-15T00:13:48Z) is ~60 min after the train: the zero-open 11's returns are lower bounds (>= 59.03 min each, >= 655.57 seat-min total), git25's included, and this row's own refill leg is censored at >2792 s. Only git11's 44.78 min return is a point.
- **Sibling fill11-cycle461 wave-45 facets are in flight beyond the freeze** (other seats own claimed-to-land, blocked-seat recovery, HELP-escape, claim-age, verdict ordering/cluster and READY→land studies of this wave). Their numbers are not pooled or duplicated here; this file owns only the pace facet (three clocks, pickup fit, hub bracket, git25 history). Overlap is limited to the shared cohort train, which each facet re-measures from git.
- **One wave, one day, n = 12.** The pickup slope (15.67) and cadence (15.03 min) are 2026-12-14 readings; the portable items are the pickup-index form, the refill/row-clock decomposition and the fill-by-queue-order-at-train-boundary rule, not the medians as fleet rates. The OLS rests on 12 points with one fresh leverage point (git11, pickup 2); the zero-open-11 fit (R2 = 0.9952) is reported alongside so the law does not rest on git11 alone.
- **Unscanned scope.** Trains before 2026-12-14 and the Dec 15 trains after the freeze were not fitted as cohorts; pickup indices for rows filed before Dec 14 do not arise here (all 12 filed 2026-12-14). git25's pre-Dec 10 gaps enter only the all-era median. No engine, bot, or other module was touched.
- **No code changed.** This row adds one study file only; the `notes_of` `at`-dropping debt and any claim-age reducer remain out of scope.

## Sources (dated; reference date 2026-12-14)

Age classes per `tools/study_freshness_check.py`: tool sources within 60 days (after 2026-10-15); method sources within 2 years (after 2024-12-14). All dated citations below fall inside the windows.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's brief (SL-GOAL fill11-cycle461): 12 rows landed git 2026-12-14T23:17:13-45Z (git11,12,13,14,15,16,23,24,25,40,47,49; proofs PASS; git11 still covered); probe claimed27/todo17/blocked15; doubles git1,2,3,4,8,9,10,19,21,27,34,42; zero-open git12,13,14,15,16,23,24,25,40,47,49; scoped landed >=1881 (12 new since 23:12:50Z); row `t_261214232716bba754` | 2026-12-14 | tool (row brief, hub-relayed) | cohort seats, hub window, probe mix, zero-open split |
| S2 | `git log` measured this run at HEAD `6a29207` (2538 commits reachable; 403 seat commits on 2026-12-14 in 67 trains; the 12-row wave-45 train 2026-12-14T23:13:45-46Z, all 12 shas ancestors of HEAD; per-seat row/seat clocks, refill legs and pickup indices; 42 git25 landings; ownership check 0/12) | 2026-12-14 | tool (git measurement) | all tier-M numbers |
| S3 | `studies/git25-seat-wave28-pace-1214.md` (2026-12-14): same-seat three-clock form; wave-28 fit `lag = 23.15 + 18.74 x idx`, R2 = 0.9906 (n = 16); git25 then: row clock 123.18 min, seat gap 135.8 min, active median 5759 s; `opencode.json` scope-note precedent | 2026-12-14 | method | study form, same-seat predecessor, fit reference |
| S4 | `studies/git42-refill-claim-latency-wave7-1214.md` (2026-12-14, cited via S3): train definition (clusters separated by >300 s); pickup-index definition; pooled reference `lag = -14.35 + 15.69 x idx`, R2 = 0.989 (n = 58) | 2026-12-14 | method | train definition, pickup law, pooled slope |
| S5 | `studies/git2-refill-claim-latency-wave32-1214.md` (2026-12-14): fresh <=100 min / carried bands; wave-32 fit 20.33 slope, R2 = 0.9892 (n = 8) | 2026-12-14 | method | bands, single-wave fit reference |
| S6 | `studies/git15-seat-claim-age-distribution-wave30-1214.md` (2026-12-14): commit→hub-land bracket [136, 212] s (wave-8 measured); wave-numbering key (a batch's zero-open list equals the train's seat set) | 2026-12-14 | method | hub bracket, wave numbering |
| S7 | `studies/git4-claim-to-landed-wave-1214.md` (2026-12-14): three-clock discipline (row, seat, wave clocks never pooled; claim instants NIC) | 2026-12-14 | method | clock discipline |
| S8 | `studies/git44-seat-wave46-pace-1214.md` (2026-12-14): adjacent 65th train (wave-46, 23:28:52Z) censored-bracket discipline; decomposition `return = row clock + refill lag` at 0 s deviation | 2026-12-14 | method | censor discipline, neighbouring-train context |
| S9 | `tests/test_git48_landed_seat_refill_lag_1214.py` (2026-12-14, read this run): tier-D row-id decode `t_YYMMDDHHMMSS` as filing second UTC | 2026-12-14 | method | decode method |
| S10 | `burst/supervisor.py:102-106` `notes_of` keeps `{by, note}` and drops the event `at` (re-read this run) | 2026-12-14 | tool | hub-legs NIC evidence |
| S11 | `studies/git19-wave286-routing-tail-1214.md` (2026-12-14, via S3): routed 4/6 = 66.7% landed, 0/71 = 0% queued, 1 of 4 landed routed rows (25%) verify-fail | 2026-12-14 | method | routing-out deciding numbers (cited) |
| S12 | `tools/study_freshness_check.py` (read this run): dated-source definition, `TOOL_LIMIT_DAYS = 60`, 2-year method class | 2026-12-14 | tool | source classing and the CHECK's freshness line |

Dated tally: S1-S12 = 12 dated sources, all 2026-12-14, inside the 60-day tool threshold and 2-year method threshold at reference date 2026-12-14.

## CHECK

Brief CHECK: `test -f studies/git25-seat-wave45-pace-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git25-seat-wave45-pace-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git25-seat-wave45-pace-1214.md --today 2026-12-14` (expect exit 0, no STALE line).

Scope: `git status --porcelain` shows only `studies/git25-seat-wave45-pace-1214.md` as row work; the pre-existing harness `opencode.json` edit is left untouched and never staged.

## FILES

studies/git25-seat-wave45-pace-1214.md (new, this file only)
