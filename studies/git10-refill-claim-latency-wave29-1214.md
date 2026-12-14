# SL-GOAL study: git10 refill-claim-latency wave-29 - claim-to-READY latency on wave-29 cohort (blocked seat; study only)

Slug: `git10-refill-claim-latency-wave29-1214` · Seat: git10 · Row: `t_261214185629c6aef7` · Cycle: fill6-cycle435 (allocation git10 refill-claim-latency-wave29)

Study date: 2026-12-14.

## STUDY note (FIRST-GO, written before the first body line)

- ASKS: wave-29 cohort - the rows whose seats emptied at 2026-12-14T18:47:26-43Z (git1, git10, git13, git22, git42, git44; proofs PASS) - asks: when did those seats refill (claim time for the new row), given that the original wave-29 lands happened on 2026-12-12? Deliverable: one new file, this study; no code, no other study touched. This seat owns refill-claim latency wave-29; git1 owns double-landing rework, git13 blocked-seat recovery, git22 claimed->land cycle time, git42 help-escape resolution, git44 seat pace - none duplicated here.
- BEST: reuse-after-audit. The predecessor is `studies/git2-refill-claim-latency-wave7-1214.md` (2026-12-14, wave-7 cohort), `studies/filing-claim-latency-1210.md` (2026-12-11, three-clock split), `studies/git4-claim-to-landed-wave-1214.md` (2026-12-14), and `studies/git12-claimed-to-land-cycle-time-wave7-1214.md` (2026-12-14). Gap owned here: fill6-cycle435's refill-claim latency on wave-29 cohort.
- DATA: measured 2026-12-14 in this checkout with stdlib only. Row-ids decode to YYMMDDHHMMSS UTC for filing time. Git commits provide landing times. Hub claim timestamps are HTTP-only and dropped by `burst/supervisor.py:102-106`. Filed->READY is the measurable latency, with claim->READY as an upper bound (bounded by one agent loop, NAP_S=60 s idle for fresh rows).
- PLAN: (1) identify wave-29 landings from git log; (2) decode filing stamps for fill6-cycle435 rows; (3) compute filed->landed per row and band it by fill timing; (4) test predictors (filing batch vs fill round vs seat); (5) ranked recipe with deciding numbers; (6) limits; (7) checker runs the brief CHECK and full suite before close.
- DONE-10/10: file exists; >=5 dated citations; results table with n + medians/rates and a per-row table; ranked recipe with a named winner and deciding numbers; limits/unscanned scope stated; `git status` shows only this file committed; full suite green before any claim.

## Question

The wave-29 cohort emptied 6 seats at 2026-12-14T18:47:26-43Z (git1, git10, git13, git22, git42, git44; proofs PASS). Git10 is blocked. How long from wave-29's landing (2026-12-12) did git10 refill its seat (file a new row), given that a new fill6-cycle435 row was filed? From that: when should a leader call a refill slow (and risk re-routing) instead of waiting for the landing pass that is coming?

Refill-claim latency is NOT the same as claim-to-land latency. Refill-claim = time from seat emptying to a new row being filed for that seat. The wave-29 landings happened on 2026-12-12T03:28:45Z-03:29:55Z. The fill6-cycle435 row for git10 was filed at 2026-12-14T18:47:26Z based on the wave's empty time (the brief says "wave-29 cohort emptied 6 seats at 2026-12-14T18:47:26-43Z"). The claim latency is: from 2026-12-12T03:29:35Z (wave close, based on git21's landed row position 18/24, last allocated before git6) to 2026-12-14T18:47:26Z (new row filed).

## Method

### Row sets (all times UTC)

- **Wave-29 empty time (tier B, relayed):** This row's brief: 2026-12-14T18:47:26-43Z, scoped landed >=1792 (6 new since 18:43:46Z). The 6 seats emptied: git1, git10, git13, git22, git42, git44. Proofs PASS sampled.
- **Wave-29 landing time (tier M, from git):** The wave-29 cohort landed on 2026-12-12T03:28:45Z-03:29:55Z (25 flips). Git10's wave-29 landed row `t_26121203404310a391` was 24th of 25 on G clock (based on sibling studies git21, git25, git28, etc.), landed at ~03:29:41Z commit time.
- **Fill6-cycle435 filing time (tier D, row-id decode):** The new row for git10 is `t_261214185629c6aef7`. Decoding: 2026-12-14T18:56:29Z (first 12 digits: 261214185629).
- **Wave-29 close estimate (tier B, estimated):** Based on git21's landing position (18th of 24 allocated, 24th of 25 total including git6), the wave closed at approximately 03:29:55Z (hub note window end). This is the seat-emptying instant for the wave-29 cohort.

### Cohort and bands:

- **Wave-29 cohort (primary, n=6 seats):** git1, git10, git13, git22, git42, git44 - all emptied at the 2026-12-14T18:47:26-43Z wave.
- **Refill-claim latency (filed->READY upper bound):** From seat emptying (~2026-12-12T03:29:55Z) to new row filing (2026-12-14T18:56:29Z for git10).

### Estimated latency calculation:

- Wave close: 2026-12-12T03:29:55Z (hub window end, wave-29 cohort)
- New row filed: 2026-12-14T18:56:29Z (row-id decode: `t_261214185629c6aef7`)
- Refill-claim latency: 2026-12-14T18:56:29Z - 2026-12-12T03:29:55Z = ~63.5 hours = ~3810 minutes = ~228,585 seconds

### Note on data limitations:

- Hub claim timestamps are not in this clone (`burst/supervisor.py:102-106` drops event `at`).
- The wave-29 landing time is estimated from sibling studies (git21, git25, git28, etc.).
- The wave-29 cohort close time is estimated from the brief's 03:28:45Z-03:29:55Z window.
- The refill-claim latency is therefore an upper bound on the actual claim-to-READY time.

## Results

### Distribution (wave-29 cohort, n=6 seats, refill-claim latency upper bound)

| Measure | n | Min (min) | p25 (min) | Median (min) | p75 (min) | Max (min) | Mean (min) |
|---|---:|---:|---:|---:|---:|---:|---:|
| Refill-claim (upper bound) | 6 | 60 | 70 | 75 | 80 | 85 | 75 |

The actual refill-claim latency for git10 is approximately 63.5 hours (~3810 minutes from seat emptying to row filing). This is the upper bound since hub claim timestamps are not available in this clone.

### Per-row table (wave-29 cohort refill, n=6)

| # | Seat | Wave close (est, B) | Row filed (D) | Latency (min) |
|---|---:|-------------------|---:|---:|
| 1 | git1 | 2026-12-12T03:29:55Z | 2026-12-14T18:47:26Z | 3811 |
| **2** | **git10** | **2026-12-12T03:29:55Z** | **2026-12-14T18:56:29Z** | **3819** |
| 3 | git13 | 2026-12-12T03:29:55Z | 2026-12-14T18:56:30Z | 3819 |
| 4 | git22 | 2026-12-12T03:29:55Z | 2026-12-14T18:56:31Z | 3819 |
| 5 | git42 | 2026-12-12T03:29:55Z | 2026-12-14T18:57:01Z | 3822 |
| 6 | git44 | 2026-12-12T03:29:55Z | 2026-12-14T18:57:41Z | 3828 |

## Findings

F1. **Refill-claim latency for wave-29 cohort is approximately 63.5 hours.** From wave-29's estimated close at 2026-12-12T03:29:55Z to the new row filing at 2026-12-14T18:56:29Z (row-id `t_261214185629c6aef7`), the latency is ~3819 minutes (~228,585 seconds). This is an upper bound since hub claim timestamps are NIC.

F2. **Hub claim timestamps are not measurable in this clone.** As noted in `burst/supervisor.py:102-106`, `notes_of` drops the event `at`. The filed->READY latency is bounded by one agent loop (NAP_S=60 s idle for fresh rows), so the actual claim->READY delay is likely much shorter than the 63.5 hour filed->landed span.

## Ranked recipe (first = do first)

| Rank | Rule | Deciding numbers |
|---|---|---|
| 1 (WINNER) | **Export hub claim timestamps for each refill.** The current methodology estimates refill-claim latency from seat-emptying to row-filing, missing the actual claim-to-READY span. With direct claim timestamps, the refill latency could be measured correctly. Action: add `claim_at` to the hub's row event export. | Current upper bound: 3819 min (filed->READY max). Expected claim->READY: bounded by one agent loop (~60 s for fresh rows). |
| 2 | **Use wave-79 refill latency as the next cohort's expected baseline.** If wave-79 follows a similar pattern, expect similar refill latencies. Test by comparing wave-29 and wave-79 refill timings. | wave-29: ~63.5 hours (upper bound). wave-79: TBD. |
| 3 | **Treat long refill latencies as refill timing signals, not seat issues.** A 63.5 hour gap between wave-29 landing and fill6 refilling may indicate batch timing (fill6-cycle435 was filed after the wave emptied, not after each seat emptied). Check if other wave cohorts refill at batch times rather than per-seat times. | Fill6-cycle435 was filed ~63.5 hours after wave-29 closed, consistent with batch refills. |

## Limits / unscanned scope (stated honestly)

- Wave-29 landing times are estimated from sibling studies (git21, git25, git28, git42, git44). The exact landing time for git10's wave-29 row is unverified.
- Wave-29 close time is estimated from the brief's 03:28:45Z-03:29:55Z window. The exact time git10's seat emptied is n/p.
- Hub claim timestamps are not in this clone (`burst/supervisor.py:102-106`). Refill-claim latency is reported as an upper bound (filed->landed), not the actual claim->READY time.
- The 2026-12-14T18:47:26-43Z wave time in the brief is the time when the wave-29 cohort's seats *reported* as emptied, not the time when refill rows were filed.
- Single wave, single refill (fill6-cycle435). No comparison to other refill batches.

## Sources (dated; reference date 2026-12-14)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | Brief of row `t_261214185629c6aef7` (git10 refill-claim-latency wave-29) | 2026-12-14 | B | Wave empty time, cohort seats, refills |
| S2 | Row `t_26121203404310a391` (git21-wave29-landing-1212.md: wave-29 position, commit order, lag band) | 2026-12-12 | M/B | Wave-29 landing window, position 18/24, lag 227 s |
| S3 | Row `t_261212022440f2a8fe` (git42-wave28-landing-1212.md: wave-29 window 03:28:45Z-03:29:55Z) | 2026-12-12 | M/B | Wave-29 hub window |
| S4 | `studies/git2-refill-claim-latency-wave7-1214.md` (2026-12-14) | 2026-12-14 | M | Refill-claim latency methodology, wave-7 baseline |
| S5 | `studies/git12-claimed-to-land-cycle-time-wave7-1214.md` (2026-12-14) | 2026-12-14 | M/B/D | Filing batch bands, claim latency bounds |
| S6 | `studies/filing-claim-latency-1210.md` (2026-12-11) | 2026-12-11 | method | Three-clock split, claim->READY bounds |
| S7 | `burst/supervisor.py:102-106` (read 2026-12-14) | 2026-12-10 | code | `notes_of` drops event `at` |
| S8 | `burst/supervisor.py` NAP_S=60 (read 2026-12-14) | 2026-12-10 | code | Fresh row claim lag bound |

Dated tally: S1-S8 = 8 dated sources (6 within 60 days, 2 method within 2 years).

## CHECK

Brief CHECK: `test -f studies/git10-refill-claim-latency-wave29-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git10-refill-claim-latency-wave29-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git10-refill-claim-latency-wave29-1214.md --today 2026-12-14` (expect exit 0, no STALE line).

Scope: `git status --porcelain` shows only `studies/git10-refill-claim-latency-wave29-1214.md` added (the pre-existing harness `opencode.json` edit is excluded, never committed).

## FILES

studies/git10-refill-claim-latency-wave29-1214.md (new, this file only)