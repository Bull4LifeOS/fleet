# SL-GOAL study: git45 seat wave-34 pace - one 4-second sweep, a 600-minute row clock, and the one-slot refill that makes clock-alone routing a false slow-call

Study date: 2026-12-14
Seat: git45 · Row: `t_2612142011549cf91a` · Slug: `git45-seat-wave34-pace-1214` · This row: `t_2612142011549cf91a` (SL-GOAL fill2 cycle442; allocation git45 seat-wave34-pace) · Filed (tier D row-id decode): 2026-12-14T20:11:54Z

Scope: the seats' measured landing pace in the wave-34 cohort - the hub landing window 2026-12-14T20:00:28-37Z (this row's brief, tier B; proofs PASS) whose commits ran 19:58:27-31Z (tier M): git43 `5e2c2f8` row `t_261214182120534999`, git41 `74b66c4` row `t_261214151331651345`, git45 `158c30f` row `t_26121409581504286a`. Two seats emptied (git43, git45, tier B zero-open); git41 landed in the same sweep and kept working. Deliverable: this file only - question, method (row sets + time fields, bands), results table (n + medians/rates), ranked recipe with deciding numbers, limits/unscanned scope, >=5 dated citations.

FILES: studies/git45-seat-wave34-pace-1214.md (new; this file only)

Stand-down (measured 2026-12-14 before this write): `studies/git45-seat-wave34-pace-1214.md` absent; `git log --all --oneline -- studies/git45-seat-wave34-pace-1214.md` = 0 lines. The pre-existing harness `opencode.json` modification (present before this row's first edit) is outside this brief, is restored before commit, and is never staged.

## STUDY note (FIRST-GO, written before the first body line)

- **ASKS:** One dated-source study answering, for the wave-34 cohort (hub window 2026-12-14T20:00:28-37Z): (a) what was each seated row's pace - row clock (filed->commit), return gap (seat's previous landing->this landing), era pace (landings per day, inter-landing gap medians) - for the two seats that emptied (git43, git45) and the seat that landed and stayed open (git41); (b) is wave-34 one sweep or three independent seat paces, and which clock decides the landing; (c) which single ranked rule decides whether a long-held seat row is routed out or kept in-seat, with deciding numbers. Deliverable: this file only - question, method (row sets + time fields, bands), results table (n + medians/rates), ranked recipe with deciding numbers, limits/unscanned scope, >=5 dated citations.

- **BEST:** Extend, do not rebuild. The three-clock discipline and the 10 s sweep shape come from `studies/git28-seat-wave20-pace-1214.md` (2026-12-14: wave 20 = one 10 s sweep, row clocks 37.12-194.57 min = 5.24x, return gaps 45.15-209.73 min = 4.64x, tight band 14.17-15.48 min). The stall-trigger recipe this study prices comes from `studies/git41-seat-wave7-pace-1214.md` and its sibling `studies/git41-seat-wave19-pace-1214.md` (2x median inter-landing gap trigger = 11084 s, ~3.08 h; routed-out 66.7% vs queued 0/71). Tier-D row-id filed decode follows `studies/git32-pulse-claim-lag-1214.md` (2026-12-14). Gap this file fills: git45's 600.27-min row clock landing at wave-34 - the oldest row clock measured in a wave cohort to date - and the refill clock (feed->batch lead) that decides whether an emptied seat needs a routed row at all. No engine/bot code, keys, or account ids.

- **DATA:** Measured 2026-12-14 in this worktree over `git log --all` (2972 commits reachable; committer dates converted to UTC, tier M). Wave-34 batch: 3 seat-attributed commits at 19:58:27-31Z. Era cohorts deduped by (seat, row id) keeping the first committer time: git45 n=35, git43 n=38, git41 n=39 landings Dec 6-14. Day frame: 59 seat-attributed batches, 340 seat-attributed commits, 50 distinct seats, 58 inter-batch gaps. Row clocks from row-id prefix decode (tier D). Hub per-row claim/SEEN/READY instants are NOT in this clone (`burst/supervisor.py:102-106` `notes_of` drops event `at`, re-read 2026-12-14), so filed->commit is an upper bound on seat work. Tier B (this row's brief, 2026-12-14): hub window 20:00:28-37Z, proofs PASS, zero-open git43/git45, probe roster claimed24/todo27/blocked15, scoped landed >=1824.

- **PLAN:** (1) stand-down/collision check above; (2) fix the wave-34 cohort from the brief and confirm it is one commit batch; (3) build the per-seat filed/return/type table; (4) build the day's 59-batch frame and the 58 inter-batch gaps; (5) price git45's row clock against the day's own distribution and its career; (6) measure the refill clock (feed->batch leads) and the post-wave-34 cadence; (7) derive the ranked recipe with deciding numbers; (8) state limits/unscanned scope; (9) checker runs the brief CHECK, the freshness tool, and the full suite; (10) commit only this file by explicit path (harness `opencode.json` restored, never staged).

- **DONE-10/10:** file exists non-empty; brief CHECK dated-count >= 5; question/method/results/ranked-recipe/limits all present with named row ids and timestamps; `git status` shows only this study file (plus restored harness edit); full suite green; freshness exit 0.

## Question

At the wave-34 hub window (2026-12-14T20:00:28-37Z, brief tier B, proofs PASS) two seats emptied - git43 (row `t_261214182120534999`) and git45 (row `t_26121409581504286a`) - and git41 (row `t_261214151331651345`) landed in the same sweep while keeping other work. **What was each seat's wave-34 pace, is wave-34 one sweep or three independent seat paces, which clock decides the landing - and which single ranked rule decides whether a long-held seat row is routed out or kept in-seat?**

Pace is defined on three clocks, never pooled: (a) **row clock** - filed->commit; (b) **seat clock** - the same seat's previous landing->this landing (return gap); (c) **wave clock** - the commit batch and the inter-batch period it joins. Claim->commit is not reported as a point because claim instants are NIC in this clone (`burst/supervisor.py:102-106`, re-read 2026-12-14); filed->commit is an upper bound on it.

## Method

Row sets and time fields (all UTC; tier M = measured in-clone git, tier B = brief/hub-relayed, tier D = row-id decode, tier NIC = not in clone):

- **W34 cohort (primary, n=3):** exactly the brief's landing window. Each seat has exactly one wave-34 commit. Commits: git43 `5e2c2f8` 19:58:27Z, git41 `74b66c4` 19:58:29Z, git45 `158c30f` 19:58:31Z (tier M, `git log --all`, measured this run). The brief's named rows git43 `t_261214182120534999` / git45 `t_26121409581504286a` match the two commits' rows; git41's row `t_261214151331651345` is the same batch's third seat (tier M).

- **Filed (tier D):** first 12 digits of the row id as YYMMDDHHMMSS, the decode discipline of `studies/git32-pulse-claim-lag-1214.md` (2026-12-14). git43 `t_261214182120534999` -> 18:21:20Z; git41 `t_261214151331651345` -> 15:13:31Z; git45 `t_26121409581504286a` -> 09:58:15Z.

- **Previous landing (tier M):** the latest other commit attributed to that seat ("burst agent gitNN") before its wave-34 commit, from the same `git log --all`. Return gap = wave-34 commit - previous landing. Era cohorts dedupe by (seat, row id) keeping the first committer time, so a carried row counts once.

- **Day frame (tier M):** every seat-attributed commit on 2026-12-14, batched on a >5 min internal-gap split: 59 batches, 340 commits, 50 distinct seats. Non-seat commits are excluded from the frame: 21 `Feed:` commits, 1 `carrier:`, 1 `study:`, 1 `kit for 0 slug(s)`, 4 recovery ("the agent left these changes uncommitted") and 16 carried (`t_...: <subject>` subjects) on 2026-12-14 (384 commits total, of which 340 seat-attributed).

- **Time fields:** `filed_at` = row-id prefix decode (tier D); `commit_at` = committer date UTC (tier M); hub LANDED window = brief-stated 20:00:28-37Z (tier B). The clone leg is filed->commit; the hub leg is commit->LANDED. These clocks are bounded against each other, never pooled.

- **Bands (named before computing):**
  - **Commit batch:** a gap >5 min inside the sequence splits batches.
  - **Inter-batch gap:** tight 14-16 min; drought >30 min; the day's 58 gaps are split on this band before any explanation is attached.
  - **Row clock:** <60 min, 60-120 min, 120-300 min, >300 min (the day's distribution adds >600).
  - **Return gap:** <60 min, 60-210 min, >210 min.
  - **Same-seat:** seats appearing in an earlier wave-34-class frame (git43 also at 18:13Z; git41 also at 11:58Z, 20:13Z, 21:29Z, 21:43Z).
- **Medians** are ordinary medians of the stated n; ranges are min-max; ratios are spread-to-span, computed explicitly. n < 5 is a point, never a headline.

## Results

### Per-seat wave-34 pace (n=3, UTC 2026-12-14, ordered by commit time)

| Seat | Commit | Sha | Row id (D) | Filed (D) | Row clock (min) | Previous landing (M) | Return gap (min) | Row type |
|---|---|---|---|---:|---:|---|---:|---|
| git43 | 19:58:27 | `5e2c2f8` | `t_261214182120534999` | 18:21:20 | **97.12** | 18:13:32 `97e3067` (row `t_261214144037d55930`, clock 212.92) | **104.92** | GOAL study (verdict-wave27-ordering, fill8-cycle432) |
| git41 | 19:58:29 | `74b66c4` | `t_261214151331651345` | 15:13:31 | **284.97** | 11:58:04 `423cf9b` (row `t_2612141022289f38e1`, clock 95.60) | **480.42** | GOAL study (seat-wave19-pace, fill1-cycle414) |
| git45 | 19:58:31 | `158c30f` | `t_26121409581504286a` | 09:58:15 | **600.27** | 09:44:10 `a8b4c52` (row `t_2612140824091f8e9f`, clock 80.02) | **614.35** | GOAL study (batch-pytest-variance-wave4, fill7-cycle389) |

### The single batch (n + medians)

| Batch | Commit window (UTC) | n | Span | Row clock median (range, min) | Return-gap median (range, min) | Fill cycles |
|---|---|---:|---:|---|---|---|
| **W34** | 19:58:27-19:58:31 | **3** | **4 s** | **284.97 (97.12-600.27)** | **480.42 (104.92-614.35)** | fill8-cycle432, fill1-cycle414, fill7-cycle389 |

Deciding shape: **all 3 landings fall inside one 4 s sweep** - the wave span is the batch. Row clocks span 97.12-600.27 min (6.18x) and return gaps 104.92-614.35 min (5.85x) across the 3 seats; per seat, the row clock is 1457-9004x and the return gap 1574-9215x the 4 s span. Between-seat variance on both clocks is 3-4 orders of magnitude above the batch span, so no seat trait survives the sweep: the row filed at 18:21:20Z (git43, 97.12 min) lands 4 s before the row filed 9 h 23 m earlier (git45, 600.27 min), and the row filed 4 s earlier than git41's (15:13:31Z) is not distinguishable in the sweep. The batch collects; it does not sort by age.

### Era pace of the wave-34 seats (tier M, deduped, Dec 6-14 2026)

| Seat | Landings n | Per-day counts (Dec 6,8,9,10,11,12,13,14) | Inter-landing gap median (all) | Active-gap median (<6 h) | Row-clock median (career) | Wave-34 row clock vs career median |
|---|---:|---|---:|---:|---:|---:|
| git45 | 35 | 1, 1, 1, 1, 5, 11, 11, 4 | 7242 s (120.70 min) | 5310 s (88.50 min) | 80.0 min (n=35) | **7.50x** |
| git43 | 38 | 1, 1, 1, 3, 3, 13, 9, 7 | 7200 s (120.00 min) | 6301 s (105.02 min) | 97.5 min (n=38) | 1.00x (97.12 vs 97.5) |
| git41 | 39 | 1, 1, 1, 3, 4, 11, 10, 8 | 5922 s (98.71 min) | 5286 s (88.10 min) | 95.6 min (n=39) | 2.98x (284.97 vs 95.6) |

Cross-check (tier M against a dated census): git41's Dec 6-13 per-day counts reproduce `studies/git41-seat-wave7-pace-1214.md` (2026-12-14) exactly (1, 1, 1, 3, 4, 11, 10); Dec 14 is extended 4 -> 8 by the evening landings (19:58:29Z, 20:13:30Z `268e3a1`, 21:29:23Z `606b1c1`, 21:43:55Z `e8233c3`), the same census shape continued, not a different count.

git45's wave-34 row clock (600.27 min) is the 4th-longest of its own 35 career row clocks: 992.6 min (12-14 04:43:27Z, row `t_261213121051c9bc2e`), 763.2 min (12-11), 681.5 min (12-09), then 600.3 min (wave-34 itself). Long legs are this seat's shape, not a new fault.

### The day's pulse frame and wave-34's place (tier M, `git log --all`, measured 2026-12-14 ~22:15Z)

Day frame: **59 seat-attributed batches, 340 commits, 50 distinct seats** on 2026-12-14; batch size 1-25 (median 4); span 0-593 s. The 58 inter-batch gaps: **median 14.783 min, min 5.22, max 59.77**; the tight band 14-16 min holds **n=37 gaps at 14.17-15.57 min**, so 50/58 (86.2%) opened on cadence. Off-cadence gaps >16 min, largest first: 59.77 (17:58:20Z), 45.07 (15:28:14Z), 44.08 (05:57:42Z), 31.93 (11:45:03Z), 30.28 (07:28:12Z), 29.97 (16:13:22Z), 29.95 (21:13:37Z), 16.03 (09:30:15Z).

| Landing batch | Window (UTC) | n | Span | Inter-batch gap (min) | Seats | Note |
|---|---|---:|---:|---:|---|---|
| 19:29 (wave 33) | 19:29:15-19:29:38 | 8 | 23 s | 14.82 | git12,14,17,19,2,32,47,49 | on cadence |
| 19:43 | 19:43:30-19:43:39 | 4 | 9 s | 13.87 | git15,16,20,33 | on cadence |
| **19:58 (wave 34)** | **19:58:27-19:58:31** | **3** | **4 s** | **14.80** | **git43,41,45** | **on cadence, 0 Feed inside the gap** |
| 20:13 | 20:13:30-20:13:33 | 3 | 3 s | 14.98 | git34,41,5 | on cadence |
| 20:28 | 20:28:49-20:28:49 | 1 | 0 s | 15.27 | git16 | on cadence |
| 20:43 | 20:43:35-20:43:40 | 3 | 5 s | 14.77 | git1,26,8 | on cadence |

Wave-34 opened **on cadence** - a 14.80 min gap, inside the day's tight band - and the next three batches followed at 14.98, 15.27, 14.77 min. Cross-check (tier M against a dated census): the afternoon gap series reproduces `studies/git28-seat-wave20-pace-1214.md`'s B01-B12 (14.40-15.12 min, median 14.82) exactly; that study's frame was measured earlier in the day (48 batches / 289 commits through 18:28Z), so my 59-batch frame extends, not re-derives, it (L4).

The 14.80 min gap that opened wave-34 (19:43:39 -> 19:58:27Z) holds **0 Feed commits** - all 3 wave-34 rows were filed before the gap began (09:58:15Z, 15:13:31Z, 18:21:20Z), so the sweep collected an aged cohort rather than waiting for new rows. The day's 21 `Feed:` commits each led the next batch by a median 5.33 min, with 17/21 (81.0%) in a 3.80-6.97 min single-slot lead - so a seat emptied by a sweep is refilled within about one pulse slot (L3).

### Row-clock frame: the day's own distribution (tier M, deduped seat rows, n=340)

| Metric | Value | n | Basis |
|---|---|---:|---|
| Day row-clock median | 107.46 min | 340 | UTC date 2026-12-14 rows |
| p25 / p75 | 55.55 / 228.30 min | 340 | quartiles of the same set |
| Rows >300 min | 59 (17.4%) | 59/340 | long-clock tail |
| Rows >600 min | 37 (10.9%) | 37/340 | very-long tail |
| Day max row clock | 1092.23 min | 1 | git40 `baeacb5` 05:00:31Z, row `t_2612131048174ce412` (fill19g, overnight) |
| git45 wave-34 clock | 600.27 min (~p89) | 1 | 37 of 340 day rows ran longer; 7.50x its career median 80.0 min |

### Hub window reconciliation (tier B vs tier M)

| Wave | Hub LANDED window | Commits | Lead (s) |
|---|---|---|---|
| wave 5 (10:15Z batch) | - | - | 139-181 (cited) |
| wave 9 (12:28Z batch) | 12:30:50-12:31:02Z | 12:28:08-12:28:26Z | 156-162 (cited) |
| wave 12 (13:13Z batch) | 13:15:50-13:16:37Z | 13:13:16-13:13:33Z | 154-184 (cited) |
| wave 18 (14:43Z batch) | 14:45:01Z | 14:43:07-14:43:10Z | 111-114 (cited) |
| wave 20 (15:28Z batch) | 15:30:51-15:31:09Z | 15:28:14-15:28:24Z | 147-175 (cited) |
| **wave 34 (19:58Z batch)** | **20:00:28-20:00:37Z** | **19:58:27-19:58:31Z** | **117-130** |

All waves sit inside a 111-184 s commit->LANDED bracket, so the brief's hub window and the measured commits are the same cohort; per-row hub note lag is unscanned (L3).

## Findings

**F1. Wave-34 is one 4-second sweep, not three seat paces.** All 3 commits fall in 19:58:27-31Z; the wave span is the batch. A lead reading wave-34 as three independent paces is measuring three points inside one opening: row clocks 97.12-600.27 min (6.18x) and return gaps 104.92-614.35 min (5.85x) collapse into 4 s - the same shape as wave 20 (5 rows, 10 s, 5.24x/4.64x spreads, `studies/git28-seat-wave20-pace-1214.md`, 2026-12-14), one wave and one cohort size earlier.

**F2. Wave-34 opened on cadence; the seats' own clocks did not decide the landing.** The 14.80 min gap from the 19:43:30Z batch sits inside the day's tight band (14.17-15.57 min, n=37, median 14.783), and the next three batches ran 14.98, 15.27, 14.77 min. The cohort carried mixed ages - fill8-cycle432 (97.12 min), fill1-cycle414 (284.97 min), fill7-cycle389 (600.27 min) - and a 5.85x return-gap spread (git43 rested 104.92 min; git45 rested 614.35 min) that the sweep ignored. The batch, not the seat clocks, sets the landing.

**F3. git45's wave-34 row clock is the oldest measured in a wave cohort to date - and it is the day's normal tail, not a stall.** 600.27 min (filed 09:58:15Z, landed 19:58:31Z, row `t_26121409581504286a`, fill7-cycle389) tops the wave-20 cohort's longest row clock (344.73 min, git24, cited) by 1.74x and wave-20's cohort median (194.32 min) by 3.09x. But 59 of the day's 340 rows (17.4%) ran >300 min and 37 (10.9%) ran >600 min (day median 107.46, max 1092.23 min, git40 `baeacb5`), and git45's own career holds four longer clocks (992.6, 763.2, 681.5, 600.3 min). The clock is ~p89 of the day and 7.50x the seat's career median (80.0 min): an outlier of its seat, ordinary for the day.

**F4. The clock-alone stall trigger would have fired on git45 6 h 13 m before its in-seat landing.** The 2x-median-gap route-out trigger (`studies/git41-seat-wave7-pace-1214.md`, 2026-12-14) priced on git45's era gap median (120.70 min) is 241.40 min: it fired at 13:45:34Z (09:44:10Z landing + 241.40 min); on the active-gap median (88.50 min) it fires at 12:41:10Z. The row landed in-seat at 19:58:31Z - 372.95 min after the era trigger fired - on cadence, proofs PASS (brief, tier B). On this cohort the trigger is a false slow-call: routing the row out would have spent a destination seat on a row that landed in-seat, the wave-20 study's rejected rule 6 repeated on a bigger clock.

**F5. The refill clock makes routed replacement unnecessary for an emptied seat.** The day's 21 `Feed:` commits each led the next batch by a median 5.33 min, 17/21 (81.0%) in 3.80-6.97 min; after wave-34 the next batches ran at 14.98/15.27/14.77 min and 50/58 day gaps sat on the 14.17-15.57 band. git43 and git45's emptied seats (tier B zero-open) therefore refill within about one pulse slot from the next Feed - the fleet's own cadence, not a route-out, is the fill mechanism.

**F6. A seat inside a sweep is not an empty seat.** git41 landed in wave-34 and kept three more landings the same evening: 20:13:30Z `268e3a1` (row `t_261214120752c98074`), 21:29:23Z `606b1c1` (row `t_261214121357522275`, fill23-cycle396 seat-wave7-pace), 21:43:55Z `e8233c3` (row `t_261214120749c7d6f7`). The hub's zero-open list at the wave-34 window was git43,45 only (tier B). Loading a seat because it appears in a sweep would collide with its queue.

**F7. The engine's row supply, not the seats, set the cohort's shape.** Wave-34's 14.80 min opening gap held 0 Feed commits and its 3 rows were 97-600 min old at landing; the brief's probe roster (claimed24, todo27, blocked15, scoped landed >=1824, tier B) shows the population an emptied seat refills from. Seats do not choose to be empty; the sweep collects whatever the last feeds filed.

## Ranked recipe (winner first; deciding numbers)

| Rank | Rule | Deciding numbers |
|---|---|---|
| 1 (WINNER) | **Budget a seat's wave-34-class landing from the day's pulse, and fill an emptied seat from the next Feed's single-slot lead - never from the seat's own clocks. Route out only when the pulse itself misses (a gap >2 slots, >30 min, with no Feed inside it).** | 50/58 day gaps on the 14.17-15.57 band (median 14.783); wave-34 put 3 rows spanning 6.18x row clocks and 5.85x return gaps into one 4 s sweep; feed->batch lead median 5.33 min, 17/21 (81.0%) in 3.80-6.97 min, so an emptied seat refills in ~1 slot; post-wave-34 batches at 14.98/15.27/14.77 min. |
| 2 | **Price a long row clock against the day's own distribution before calling it a stall: route out only when the clock is an outlier of BOTH the day frame (>=p95) and the seat career (>3x career median), not on a 2x-median-gap trigger alone.** | Day frame n=340: median 107.46, p75 228.30, >300 min 17.4%, >600 min 10.9%, max 1092.23; git45's 600.27 is ~p89 of the day and 7.50x its career median 80.0 - but 37 of 340 day rows ran longer, so the day frame does not mark it. |
| 3 | **When routing IS used (a pulse miss), route to a destination with a clean verify record and require a LANDED - not claimed - outcome before calling the route a win.** | Cited wave286 (2026-12-14): routed-off rows landed 4/6 = 66.7% vs git-assigned queued 0/71 = 0% in window; 1 of 4 landed routed rows failed verify (rigel-type destination barred); git19 claimed by forge but not landed by filing - claim is not a land. |
| 4 (REJECTED) | **Route out git45's wave-34 row at the 2x-median-gap stall trigger (git41 wave-7/wave-19 pace recipe).** | Era trigger 241.40 min fired 13:45:34Z (active-median variant 177.00 min fired 12:41:10Z); the row landed in-seat 372.95 min later at 19:58:31Z, on cadence (14.80 min gap), proofs PASS; 37 of 340 day rows ran >600 min and git45's career holds four longer clocks. A route-out would have spent a destination seat on a row that was going to land - a false slow-call, the wave-20 study's rejected rule 6 on a 1.74x bigger clock. |
| 5 (REJECTED) | **Read git45's 614.35 min return gap as a dead seat and re-route inside it.** | The seat landed in the very next on-cadence sweep (14.80 min gap); era gap median 120.70 min hides a career with four >600-min row clocks (992.6, 763.2, 681.5, 600.3 min); the emptied-seat refill is one slot (feed lead 3.80-6.97 min, n=17 of 21). |

Winner: rule 1. It is the only rule the three clocks support: the same 4 s batch holds a 6.18x row-clock spread and a 5.85x return-gap spread, so neither the seat nor its row's filing cohort can be the deciding clock - the pulse is, and the pulse refills an emptied seat within one slot. Rule 2 turns a long clock into an evidence test (day frame + career), which is the number this study adds to the wave-20 pace study's ~14.5-14.9 min budget and the wave-7/19 pace study's 2x trigger: a 600-minute row clock is the day's normal tail (~p89), so a clock-only stall call is a false slow-call. Rule 3 keeps the routing path - when a pulse miss justifies it - pointed at a clean-verify destination with a LANDED outcome. Rules 4-5 are rejected on this cohort's own numbers, not on taste.

Measurable check for the winner (follow-up row): at the next wave opening on cadence (gap 14-16 min, 0 Feeds inside) that carries >=3 rows whose row clocks span >=4x, if all rows land inside a <60 s sweep and the emptied seats each take a new row from the next Feed within 8 min, rules 1-2 hold. Record any route-out issued inside an on-cadence gap on a row whose clock is <day p95 as a false slow-call against rule 4.

## Limits / unscanned scope

- **L1. Primary n=3, one wave, one day.** The single-batch shape, medians and ranges describe this cohort; they are not fleet rates. The day frame (59 batches, 340 commits, 50 seats, 58 gaps) is one clone's 2026-12-14 measured ~22:15Z; the 14.17-15.57 min tight band is that phase's reading, not a constant - the day also holds the 59.77/45.07/44.08/31.93/30.28/29.97/29.95/16.03 min off-cadence gaps.

- **L2. Claim/SEEN/READY instants are NIC.** `burst/supervisor.py:102-106` drops note `at` (re-read 2026-12-14), so filed->commit is an upper bound on seat work; the true work leg is shorter by the unknown claim delay. No claim->landed point is reported, and the split of git45's 600.27 min between work, queue wait and FIX rounds is unscanned - whether the seat was working or idle is not decidable in this clone, and the "aged cohort" reading is an upper bound from filing, not measured work.

- **L3. Hub window vs commit window.** The brief's 20:00:28-37Z is tier B (hub LANDED); the measured commits are 19:58:27-31Z (tier M). The 117-130 s lead sits inside the 111-184 s bracket of waves 20/18/12/9/5 (cited per wave in Results); per-row note lag and the 9 s window width are not decomposed.

- **L4. Batch boundaries are commit-time clusters**, not hub states. The >5 min split groups the 59 batches; hub LANDED order inside a wave window is not assigned. Census difference stated, not resolved: `studies/git28-seat-wave20-pace-1214.md` measured 48 batches / 289 commits through 18:28Z earlier in the day; my frame holds 47 batches / 308 seat commits through the same instant, a +6.6% count difference from subject-classification of carried and recovery commits (my frame excludes 21 Feed, 1 carrier, 1 study, 1 kit, 4 recovery and 16 carried commits on 2026-12-14). The afternoon gap series itself reproduces theirs exactly.

- **L5. Era cohorts dedupe by (seat, row id)**, keeping the first committer time, so a carried row counts once; the dedup cross-check against git41's dated per-day census is exact for Dec 6-13 and extended for Dec 14 (4 -> 8 landings). git45 n=35 and git43 n=38 landings are deduped counts from `git log --all`; rows landed by a non-owner seat under a carrier commit would be missed by the subject pattern and are unscanned.

- **L6. Row types are commit-subject strings**, not hub states. All 3 wave-34 rows are SL-GOAL studies, whose row clocks include study-writing time; a 600-min study clock is not evidence about non-study rows, and the day-frame percentile (n=340) mixes row types.

- **L7. Routing evidence is cited, not re-derived.** The 66.7%-vs-0% routed-vs-queued numbers are the wave286 comparison (n=6 routed, n=71 queued) from `studies/git19-wave286-routing-tail-1214.md` (2026-12-14), small-n and brief-scoped; this study reuses them only to price rule 3, never as a wave-34 rate. Outbound route-out commits for git43/git45 in wave-34 itself are NIC in-clone (no route marker in the 3 commits).

- **L8. Not duplicated.** Sibling allocation `studies/git43-verdict-wave34-ordering-1214.md` (fill2 cycle442, other seat's question - verdict ordering inside the wave-34 batches) is gap-only, not re-derived. `studies/git28-seat-wave20-pace-1214.md` (the 10 s sweep, 45.07 min three-slot-late opening, false slow-call rule), `studies/git41-seat-wave7-pace-1214.md` / `studies/git41-seat-wave19-pace-1214.md` (the 2x-median-gap trigger this study prices; the latter is the row that landed inside this very sweep), `studies/git4-claim-to-landed-wave-1214.md` (three-clock trap), `studies/git32-pulse-claim-lag-1214.md` (row-id decode), `studies/git19-wave286-routing-tail-1214.md` (routed-vs-queued precedent) and the hub-bracket waves (`studies/git46-wave5-seat-latency-1214.md`, `studies/git9-blocked-seat-recovery-wave12-1214.md`, `studies/git29-seat-wave18-pace-1214.md`) are cited gap-only. An in-flight `study git41 seat wave-39 pace` commit (tier M, `60ca67a` 22:13:52Z, "batch is the wait, not the train") covers a later wave-39 cohort and is noted for direction, not re-derived.

- **L9. No code changed.** This row adds one study file only; the `notes_of` `at`-dropping debt, feed-timing automation and any route-out policy are out of scope.

## Sources (dated; reference date 2026-12-14)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's brief (row `t_2612142011549cf91a`, SL-GOAL fill2 cycle442): hub window 2026-12-14T20:00:28-37Z, git43 row `t_261214182120534999` / git45 row `t_26121409581504286a`, proofs PASS, zero-open git43/45, probe roster claimed24/todo27/blocked15, scoped landed >=1824, sibling allocation git43 verdict-wave34-ordering | 2026-12-14 | tool (row brief, hub-relayed) | cohort, hub window, proof context |
| S2 | `git log --all` measured this run (2026-12-14 ~22:15Z): the 3 wave-34 commits and shas (19:58:27-31Z); each seat's previous landing; the day's 59 batches / 340 commits / 50 seats and 58 gaps; the 21 Feed commits and their leads; deduped era cohorts (git45 n=35, git43 n=38, git41 n=39); the day row-clock distribution (n=340, median 107.46) | 2026-12-14 | tool (git measurement) | all tier-M times, batches, return gaps, pulse series, row clocks |
| S3 | `studies/git28-seat-wave20-pace-1214.md` (2026-12-14): wave 20 = one 10 s sweep, n=5, row clocks 37.12-194.57 min (5.24x), return gaps 45.15-209.73 (4.64x), tight band n=27 14.17-15.48 (median 14.75), hub lead bracket 111-184 s, 45.07 min three-slot-late opening, false slow-call rule, git24 344.73 min | 2026-12-14 | tool (60 d) | prior-wave contrast, sweep shape, rejected-rule precedent |
| S4 | `studies/git41-seat-wave7-pace-1214.md` (2026-12-14): 2x median inter-landing gap route-out trigger = 11084 s (~3.08 h); git-log commit census method; git41 per-day census Dec 6-13 (cross-checked here) | 2026-12-14 | tool (60 d) | the stall trigger this study prices; census cross-check |
| S5 | `studies/git41-seat-wave19-pace-1214.md` (2026-12-14): wave286 routed 4/6 = 66.7% landed vs git-assigned queued 0/71 = 0% in window; rigel verify-fail; claim is not a land | 2026-12-14 | tool (60 d) | routing rule 3's deciding numbers; sibling row inside wave-34 |
| S6 | `studies/git32-pulse-claim-lag-1214.md` (2026-12-14): tier-D row-id filed decode (t_YYMMDDHHMMSS) | 2026-12-14 | tool (60 d) | filed-time decode method |
| S7 | `burst/supervisor.py` `notes_of` drops event `at` (keeps only `{by, note}`), re-read 2026-12-14 | 2026-12-14 | tool (60 d) | why claim/READY instants are NIC (L2) |
| S8 | `studies/git4-claim-to-landed-wave-1214.md` (2026-12-14): three-clock discipline; age does not order the landing pass | 2026-12-14 | tool (60 d) | clock discipline, non-sorting finding |
| S9 | Hub-lead bracket waves: `studies/git46-wave5-seat-latency-1214.md` (139-181 s), `studies/git9-blocked-seat-recovery-wave12-1214.md` (154-184 s), `studies/git29-seat-wave18-pace-1214.md` (111-114 s), all 2026-12-14 | 2026-12-14 | tool (60 d) | commit->LANDED lead bracket 111-184 s |

Dated tally: S1-S9 = 9 dated sources, all 2026-12-14, inside the 60-day tool threshold at reference date 2026-12-14.

## CHECK

Brief CHECK: `test -f studies/git45-seat-wave34-pace-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git45-seat-wave34-pace-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git45-seat-wave34-pace-1214.md --today 2026-12-14` (expect exit 0, no STALE line).

Scope: `git status --porcelain` shows only `studies/git45-seat-wave34-pace-1214.md` added (the pre-existing harness `opencode.json` edit is restored and never staged).

## FILES

studies/git45-seat-wave34-pace-1214.md (new, this file only)