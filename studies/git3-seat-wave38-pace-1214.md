# SL-GOAL study: git3 seat wave-38 pace and the zero-open refill decision (fill5 cycle449)

Study date: 2026-12-14
Seat: git3 · Row: `t_261214212142decc8b` · Slug: `git3-seat-wave38-pace-1214` · This row: `t_261214212142decc8b` (SL-GOAL fill5 cycle449; allocation git3 seat-wave38-pace) · Filed (tier D, row-id prefix decode `t_261214212142`): 2026-12-14T21:21:42Z
Scope: git3's measured landing pace across the burst era (landings/day, inter-landing gaps, filed-to-land latency), the wave-38 five-seat landing batch (git push 2026-12-14T21:13:37-49Z; hub LANDED 21:16:10-20Z), the seat's zero-open state at probe 21:21:42Z, and the ranked rule deciding whether the engine refills the seat now or holds it. Deliverable: this file only — question, method (row sets + time fields, bands), results table (n + medians/rates), ranked recipe with deciding numbers, limits/unscanned scope, >= 5 dated citations.

FILES: studies/git3-seat-wave38-pace-1214.md (new; this file only)

Stand-down (measured 2026-12-14 before this write): `studies/git3-seat-wave38-pace-1214.md` absent; `git log --all --oneline -- studies/git3-seat-wave38-pace-1214.md` = 0 lines. No `studies/git3-seat-*` file exists (9 `*-seat-wave*-pace-1214.md` files exist for other seats; none for git3). The pre-existing harness `opencode.json` modification (present before this row's first edit) is outside this brief, is restored before commit, and is never staged.

## STUDY note (FIRST-GO, written before the first body line)

- **ASKS:** One dated-source study answering, for seat git3 at wave 38 (fill5 cycle449): (a) what is git3's measured landing pace — landings per day, inter-landing gaps (median/bands), filed-to-commit latency — across the burst era Dec 6-14 2026, (b) what did the wave-38 five-seat landing batch actually look like on each clock (git push 21:13:37-49Z vs hub LANDED 21:16:10-20Z) given git3 landed one leg of it (`03df352`, row `t_2612141933265891fb`, fill9 cycle438), and (c) which single ranked rule decides whether the engine refills the now zero-open git3 seat immediately or holds it, with deciding numbers. Deliverable: this file only.
- **BEST:** Extend, do not rebuild. The seat-pace form and the 2x-median-gap stall trigger are owned by `studies/git41-seat-wave19-pace-1214.md` (2026-12-14); the wave-13 seat-pace cohort form by `studies/git4-seat-wave13-pace-1214.md` (2026-12-14); the push-batch caveat on filed-to-commit legs by `studies/git8-prefill-row-outcomes-1214.md` (2026-12-14); hub-legs NIC evidence by `burst/supervisor.py` `notes_of` (drops event `at`, last changed 2026-12-12). Git3's newest landed row and its wave-31-rework path are owned by `studies/git3-double-landing-wave31-rework-1214.md` (2026-12-14) and its 897 s double-return by `studies/git3-double-landing-wave13-rework-1214.md` (2026-12-14). The only gap this file fills: git3's own era-long seat pace plus the zero-open refill decision at wave 38 — no predecessor tables git3's per-day counts, its filed-to-commit latency distribution, or a refill-vs-hold rule keyed to them.
- **DATA:** Measured 2026-12-14 in this worktree at HEAD `606b1c1` (committer 2026-12-14T21:29:23Z; 2458 commits on this lineage, 0 merges; `--all` 2971). Cohort P = every landed commit whose subject names seat git3 exactly (`(burst agent git3,` boundary match, so git30-git39 are excluded), n = 77, 2026-12-06T21:35:37Z -> 2026-12-14T21:13:37Z. Commit clocks are committer dates carrying a `-05:00` offset, converted to UTC (tier M); `filed_at` is the row-id prefix decode, first 12 digits as YYMMDDHHMMSS (tier D). Hub LANDED/probe facts are brief-relayed (tier B): 5 rows landed 21:16:10-20Z (git1,2,3,4,10; proofs PASS), zero-open git1,2,3,4,10, fleet claimed 17 / todo 29 / blocked 15, scoped landed >= 1836 with 5 new since 21:13:28Z. Per-row hub claim/READY/SEEN seconds are NOT in this clone (`burst/supervisor.py:102-106` `notes_of` keeps only `{by, note}`), so every hub leg is marked NIC and never interpolated.
- **PLAN:** (1) stand-down/collision check above; (2) fix cohort P from git with the exact-agent boundary and convert clocks to UTC; (3) compute per-day counts, active-window (Dec 10-14) inter-landing gaps with quartiles and bands, Dec-14 per-hour detail; (4) compute filed-to-commit latency distribution and the fill-era slice (cycles 364-438, n = 4); (5) fix the wave-38 batch (n = 5 seats) and its git-to-hub lag; (6) derive the ranked recipe with deciding numbers (2x-median-gap trigger vs idle at probe and at write); (7) state limits/unscanned scope; (8) checker runs the brief CHECK, the freshness tool, and the full suite; (9) commit only this file by explicit path (harness `opencode.json` restored, never staged).
- **DONE-10/10:** file exists non-empty; brief CHECK dated-line count >= 5; question/method/results/ranked-recipe/limits all present with named row ids and UTC timestamps; results tables carry n + medians/rates; every rate states its denominator; `git status` shows only this study file (the restored harness edit aside); full suite green; freshness exit 0.

## Question

At probe 2026-12-14T21:21:42Z (this row's filing) git3's seat is zero-open, 8.1 min after landing its wave-31-rework row as one leg of the wave-38 five-seat batch. What is git3's measured landing pace — landings per day, inter-landing gaps, filed-to-commit latency — across the burst era, what did the wave-38 batch look like on each clock, and which single ranked rule decides whether the engine refills the zero-open git3 seat now or holds it?

## Method

Row sets and time fields (all UTC; tier M = measured in-clone git, tier B = brief/hub-relayed, tier D = row-id decode, tier NIC = not in clone):

- **Pace cohort P (tier M, primary):** all 77 landed commits naming seat git3 exactly, 2026-12-06T21:35:37Z -> 2026-12-14T21:13:37Z. Active window Dec 10-14: n = 61 landings (60 inter-landing gaps). Pre-active Dec 6-9: n = 16.
- **Wave-38 batch B (tier M + tier B):** the five `fill5 cycle449` sibling seats' landing commits in the 21:13Z push batch — git3 `03df352` 21:13:37Z, git2 `edd0755` 21:13:40Z, git4 `2dfc7c6` 21:13:43Z, git1 `5a2961e` 21:13:46Z, git10 `2d36206` 21:13:49Z — against the brief-stated hub LANDED window 21:16:10-20Z. n = 5 legs.
- **Fill-era slice (tier M + tier D):** the 4 git3 rows in cycles 364-438 whose subjects carry a `[fillN-cycleM]` marker — cycle364 `t_26121402422960e617`, cycle385 `t_261214091935d7df1d`, cycle405 `t_26121413403343b279`, cycle438 `t_2612141933265891fb`. Their filed-to-commit legs are the requested latency measured end-to-end (claim instant is NIC, so this bounds it from above).
- **Time fields:** `commit_at` = committer date converted from `-05:00` to UTC (tier M); `filed_at` = row-id first-12-digits decode (tier D); hub LANDED and probe state = tier B. Claim/SEEN/READY instants per row are NIC and never substituted with commit time.
- **Bands:** per-day (UTC) counts; per-hour on 2026-12-14; inter-landing gap bands (<30 min, 30 min-2 h, 2-4 h, >4 h); filed-to-commit latency bands (<15 min, 15-60 min, 1-2 h, >2 h). Every rate states its denominator; n < 5 is a point, never a headline.

## Results

### Pace cohort P — git3 landings (tier M, `git log --all`, HEAD `606b1c1`)

| Metric | Value | n | Basis |
|---|---|---:|---|
| Total git3 landings | 77 | 77 | exact-seat commits, 2026-12-06T21:35:37Z -> 2026-12-14T21:13:37Z |
| Per-day counts (Dec 6,7,8,9,10,11,12,13,14 UTC) | 3, 0, 1, 12, 6, 13, 18, 14, 10 | 9 days | UTC date of each commit; peak day Dec 12 (18); zero day Dec 7 |
| Active window Dec 10-14 landings | 61 | 61 | UTC days Dec 10-14 |
| Median inter-landing gap, Dec 10-14 | 3669 s (61.1 min) | 60 gaps | between consecutive landings |
| Mean inter-landing gap, Dec 10-14 | 6257 s (104.3 min) | 60 gaps | pulled up by the overnight gap |
| Gap quartiles (p25 / p75) | 1753 s (29.2 min) / 7296 s (121.6 min) | 60 gaps | quartiles of the same series |
| Max inter-landing gap | 64200 s (17.8 h) | 1 | overnight 2026-12-13T11:13:51Z -> 2026-12-14T05:03:51Z |
| Min inter-landing gap | 79 s | 1 | 2026-12-13T11:12:32Z -> 11:13:51Z |
| Gap bands (<30 m / 30 m-2 h / 2-4 h / >4 h) | 17 (28.3%) / 26 (43.3%) / 11 (18.3%) / 6 (10.0%) | 60 gaps | of the 6 gaps >4 h: 5 daytime (240.8-366.9 min), 1 overnight (1070 min) |
| Longest daytime gap (ex-overnight) | 366.9 min (6.1 h) | 1 | 2026-12-11T05:23:46Z -> 11:30:42Z |
| Landings in the 24 h before probe | 10 | 10 | tier M; 2 in the 4 h before probe |
| 2x median gap (stall trigger) | 7338 s (122.3 min) | — | 2 x 3669 s |

### 2026-12-14 detail (tier M)

| Metric | Value | n | Basis |
|---|---|---:|---|
| Dec 14 landings | 10 | 10 | 05:03:51, 05:13:26, 06:12:40, 07:28:12, 09:13:04, 12:13:12, 13:13:33, 13:28:30, 19:14:09, 21:13:37 |
| Hourly counts (UTC) | 05:2, 06:1, 07:1, 09:1, 12:1, 13:2, 19:1, 21:1 | 10 | zero landings in hours 14-18 (5 h); longest intra-day gap 13:28:30Z -> 19:14:09Z = 345.6 min (5.8 h) |
| Dec 14 gaps (s, chronological, incl. overnight carry-in) | 64200, 575, 3554, 4532, 6292, 10808, 3621, 897, 20739, 7168 | 10 gaps | median 5412 s (90.2 min); intra-day median excl. carry-in 4532 s (75.5 min) |
| Last landing commit | 21:13:37Z | 1 | row `t_2612141933265891fb`, fill9 cycle438 (tier M) |
| Idle at probe (this row filed 21:21:42Z) | 485 s (8.1 min) | 1 | 21:13:37Z -> 21:21:42Z |
| Idle at this study's write (22:16Z) | 3743 s (62.4 min) | 1 | still below the 122.3 min trigger |
| Probe seat state | zero-open git3 | — | tier B, brief-stated (also zero-open git1,2,4,10) |
| Probe fleet state | claimed 17 / todo 29 / blocked 15 | — | tier B, brief-stated |

### Filed-to-commit latency, cohort P (tier D -> tier M)

| Metric | Value | n | Basis |
|---|---|---:|---|
| Median filed-to-commit | 5861 s (97.7 min) | 77 | row-id decode -> commit clock |
| p90 filed-to-commit | 20016 s (333.6 min) | 77 | 90th percentile of the same series |
| Max filed-to-commit | 102274 s (28.4 h) | 1 | longest filed-to-commit leg in the era |
| Latency bands (<15 m / 15-60 m / 1-2 h / >2 h) | 4 (5.2%) / 22 (28.6%) / 22 (28.6%) / 29 (37.7%) | 77 | every filed row landed; no censored legs |
| Fill-era slice, cycles 364-438 (min) | 150.9, 234.0, 333.6, 100.2 | 4 | median 192.5 min; newest (cycle438) 100.2 min, inside the era's 1-2 h band |
| Wave-38 leg (cycle438) latency | 100.2 min | 1 | filed 19:33:26Z -> commit 21:13:37Z, row `t_2612141933265891fb` |

### Wave-38 batch B (tier M git + tier B hub)

| Metric | Value | n | Basis |
|---|---|---:|---|
| Batch commits (git3, git2, git4, git1, git10) | 21:13:37 / :40 / :43 / :46 / :49Z | 5 | `03df352`, `edd0755`, `2dfc7c6`, `5a2961e`, `2d36206` |
| Batch span (git clock) | 12 s | 5 | one push batch, five independent seats |
| Hub LANDED window | 21:16:10-20Z | 5 | tier B, brief-stated ("proofs PASS") |
| Git-to-hub lag | 151-153 s (~2.5 min) | 5 | last git commit 21:13:49Z -> earliest hub 21:16:10Z; first git 21:13:37Z -> latest hub 21:16:20Z |
| Scoped-landed watermark check | +9 s | 1 | brief: "5 new since 21:13:28Z"; batch's first commit 21:13:37Z is 9 s after the watermark (tier B/M agree) |

## Findings

F1. **git3's seat pace is steady, not spiky.** 77 landings across Dec 6-14 with an active-window median inter-landing gap of 3669 s (61.1 min); 61.7% of gaps (37/60) fall inside 30 min-4 h and 90.0% (54/60) are under 4 h, and the seat landed 10 rows in the 24 h before probe. The only >4 h outlier of a different kind is the overnight 17.8 h gap (Dec 13 11:13:51Z -> Dec 14 05:03:51Z); the 5 daytime >4 h gaps (240.8-366.9 min) show a quiet-shift shape, not a stall.

F2. **The wave-38 batch is one push leg on five seats, not five paces.** All five seats' rows landed in git inside 12 s (21:13:37-49Z) and the hub recorded LANDED 151-153 s later (21:16:10-20Z). Reading each leg as an independent landing overstates wave-38 throughput fivefold and understates the per-leg wait by the git-to-hub lag.

F3. **Zero-open at probe is a post-batch state, not a stall.** git3's idle at probe was 485 s (8.1 min) against the 2x-median-gap trigger of 7338 s (122.3 min); at this study's write (22:16Z) it is 3743 s (62.4 min), still half the trigger. Nothing in the measured pace licenses a hold at this point.

F4. **A refilled git3 row lands in ~98 min at the median.** Filed-to-commit median 5861 s (97.7 min, n = 77) with p90 20016 s (333.6 min); the fill-era slice (n = 4, cycles 364-438) brackets it at 100.2-333.6 min. The binding wait is queue time between a seat emptying and its next claim (claim instant NIC), not work time.

F5. **Hub legs are NIC and are not faked.** No board DB and no network in this clone; `notes_of` drops event `at` (`burst/supervisor.py:102-106`). The batch's hub LANDED window and the probe state are cited tier-B facts, and the 2.5 min git-to-hub lag is measured on the batch (n = 5), never generalized per row.

## Ranked recipe (winner first; deciding numbers)

| Rank | Rule | Deciding numbers |
|---|---|---|
| 1 (WINNER) | **Refill a zero-open study seat immediately when its idle is under 2x its median active-window gap — for git3 that trigger is 7338 s (122.3 min); no hold, no throttle.** | Idle 485 s at probe and 3743 s at write, both far under 7338 s; seat pace healthy: 61 landings in 5 days, median gap 61.1 min, 10 landings in the last 24 h; a refilled row lands in 5861 s median / 20016 s p90. |
| 2 | **Hold-and-inspect only when idle > 2x median gap AND the seat has no landing in 4 h AND fleet todo (29) exceeds what the seat's demonstrated fill rate clears; match the quiet-shift shape (the 6.1 h daytime max of Dec 11) before calling any stall.** | Only the overnight gap (64200 s) exceeds the trigger in the era; daytime max 366.9 min is itself above 2x median — so idle alone never fires; trigger plus the 4 h no-landing condition separates quiet shift from stall. |
| 3 | **Read a multi-seat landing burst as one push-batch leg, not N independent paces; price wave throughput by the hub LANDED window, and never book a seat's pace from a batch leg.** | 5 legs in 12 s of git clock; hub LANDED 151-153 s later; booked as 5 "pace events" the batch would claim a 12 s median gap against the seat's true 3669 s median — a 300x distortion. |

Winner: rule 1. It spends no hold where the seat's own measured pace (median gap 61.1 min, 10 landings/24 h, idle 62.4 min at write vs a 122.3 min trigger) says the next row lands in ~98 min median, and the pair todo 29 / claimed 17 says work exists. Rule 2 exists only to stop a nighttime quiet shift (the 6.1 h daytime max, the 17.8 h overnight gap) from being misread as a dead seat; rule 3 stops the wave-38 batch's 12 s span from being misread as the seat's pace.

## Limits / unscanned scope (stated honestly)

- **Hub legs NIC per row.** No board DB, no network; `notes_of` drops event `at` (`burst/supervisor.py:102-106`, last changed 2026-12-12). Claim/SEEN/READY instants, the actual claim-to-work wait, and the real per-row LANDED seconds are unscanned; the batch's 2.5 min git-to-hub lag is n = 5 on one window, not a per-row constant.
- **Commit time is not LANDED time, and filed-to-commit is not claim-to-work.** Filed-to-commit includes queue wait before the session starts, so it bounds the work latency from above; 4 of 77 legs are already <15 min, so some rows were claimed fast and the true work leg is shorter than the median suggests.
- **Single seat, single era, study-heavy tail.** All 77 legs describe git3 on 2026-12-06 to 2026-12-14 UTC; the 14 `[fillN-cycleM]` markers only appear in the Dec 13-14 study era, so the fill-era slice (n = 4) is a point, not a trend. The portable items are the trigger form (2x median gap + 4 h no-landing) and the batch-reading rule, not the medians.
- **Mixed row kinds.** Cohort P mixes SL-GOAL study rows with SL-A/SL-PLAN/SL-X/SL-C/SL-F rows (e.g. 2026-12-14T09:13:04Z SL-C, 13:28:30Z SL-PLAN); the pace is the seat's pace across all landed rows, not a studies-only rate.
- **Fleet state is brief-relayed, not re-measured.** claimed 17 / todo 29 / blocked 15, the doubles list (git9,10,13,14,16,19,21,24,27,34,40,41,42), zero-open git1,2,3,4,10, and scoped landed >= 1836 are tier B; the blocked-15 rows' HELP originals are cited by the sibling seats' rows, not edited here.
- **No code changed.** This row adds one study file only; any refill automation, the `notes_of` `at`-dropping debt, and hub-clock capture are out of scope.

## Sources (dated; reference date 2026-12-14)

Age classes per `tools/study_freshness_check.py`: tool/model/API sources within 60 days (after 2026-10-15); method sources within 2 years (after 2024-12-14). All dated citations below fall inside the windows.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's brief (SL-GOAL fill5 cycle449): 5 rows landed git 2026-12-14T21:16:10-20Z (git1,2,3,4,10; proofs PASS); probe zero-open git1,2,3,4,10; fleet claimed 17 / todo 29 / blocked 15; doubles git9,10,13,14,16,19,21,24,27,34,40,41,42; scoped landed >= 1836 (5 new since 21:13:28Z); row `t_261214212142decc8b` filed 2026-12-14T21:21:42Z | 2026-12-14 | tool (row brief, hub-relayed) | probe frame, batch hub window, tier-B fleet facts |
| S2 | `git log --all` seat-git3 commits recomputed this run at HEAD `606b1c1` (committer 2026-12-14T21:29:23Z; 2458 commits this lineage): 77 landings 2026-12-06T21:35:37Z -> 2026-12-14T21:13:37Z; per-day counts; active-window gap median/quartiles/bands; Dec-14 hourly; filed-to-commit distribution; fill-era slice; batch SHAs and span | 2026-12-14 | tool (git measurement) | all tier-M pace numbers |
| S3 | `burst/supervisor.py:102-106` `notes_of` keeps only `{by, note}` (drops event `at`); last changed 2026-12-12 (commit `d5cdeba`) | 2026-12-12 | tool | hub-legs NIC evidence |
| S4 | `studies/git41-seat-wave19-pace-1214.md` (2026-12-14): seat-pace form, 2x-median-gap stall trigger, NIC honesty, hub-vs-commit bracketing | 2026-12-14 | method | study form, trigger rule |
| S5 | `studies/git4-seat-wave13-pace-1214.md` (2026-12-14): wave-13 seat-pace cohort form | 2026-12-14 | method | per-day/gap band shape |
| S6 | `studies/git8-prefill-row-outcomes-1214.md` (2026-12-14): push-batch caveat on filed-to-commit legs; NIC-not-0% rule | 2026-12-14 | method | batch reading rule, latency caveat |
| S7 | `studies/git3-double-landing-wave31-rework-1214.md` (2026-12-14): git3's newest landed row `t_2612141933265891fb`, commit `03df352` 21:13:37Z, fill9 cycle438 | 2026-12-14 | method | newest-leg identity, no duplication |
| S8 | `studies/git3-double-landing-wave13-rework-1214.md` (2026-12-14): git3's 897 s double-return (13:13:33Z -> 13:28:30Z) as the seat's min-gap precedent | 2026-12-14 | method | intra-day fast-return shape |
| S9 | `tools/study_freshness_check.py` (60-day tool / 2-year method thresholds; reference date from `Study date:` line) | 2026-12-14 | tool | freshness gate for this file |

Dated tally: S1-S9 = 9 dated sources, all 2026-12-12 to 2026-12-14, inside the 60-day tool threshold and 2-year method threshold at reference date 2026-12-14.

## CHECK

Brief CHECK: `test -f studies/git3-seat-wave38-pace-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git3-seat-wave38-pace-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git3-seat-wave38-pace-1214.md --today 2026-12-14` (expect exit 0, no STALE line).

Scope: this row's committed diff is only `studies/git3-seat-wave38-pace-1214.md`; the harness `opencode.json` edit is restored and never staged.

## FILES

studies/git3-seat-wave38-pace-1214.md (new, this file only)