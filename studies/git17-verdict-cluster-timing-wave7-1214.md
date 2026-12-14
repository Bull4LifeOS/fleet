# git17 verdict-cluster-timing-wave7 1214: verdict cluster timing inside the wave-7 batch (git clock 11:58:01-48Z, hub 12:01:09-43Z)

Study date: 2026-12-14

Slug: `git17-verdict-cluster-timing-wave7-1214` · Seat: git17 · This row: `t_261214121345d41c53` (SL-GOAL fill23 cycle396; allocation git17 verdict-cluster-timing-wave7) · Scope: for the 15 rows the brief lists as landed in the wave-7 sweep of 2026-12-14, how are their verdicts timed inside the batch - burst span, inter-verdict gaps and where the long ones sit, sub-batch structure under coarser break rules, inter-batch rhythm around the batch, duty, batch condensation across the day, and how much the hub verdict clock distorts that timing. Deliverable: this file only.

FILES: studies/git17-verdict-cluster-timing-wave7-1214.md (new; this file only)

Stand-down (measured 2026-12-14 before this write): `studies/git17-verdict-cluster-timing-wave7-1214.md` absent; brief CHECK red on the absent file. The pre-existing harness `opencode.json` modification present before this row's first edit is restored before commit and is never staged.

## STUDY note (FIRST-GO, written before the first body line)

- **ASKS:** One new file answering, with dated evidence and a ranked rule: inside the wave-7 batch (15 row-commits, git clock 2026-12-14T11:58:01-11:58:48Z, brief hub window 2026-12-14T12:01:09-43Z) how are the verdicts timed - burst span, inter-verdict gaps and their positions, sub-batch structure at coarser break rules, inter-batch rhythm and duty around the batch, batch condensation across the same day, and how far the hub verdict clock displaces and compresses the burst. Deliverable: this file only - question, method (row sets + time fields, bands), results table (n + medians/rates), ranked recipe with deciding numbers, limits/unscanned scope, >=5 dated citations.
- **BEST:** Extend, do not rebuild. The cluster rule (maximal run, successive gaps <=120 s), the two-clocks discipline, duty, CV and max-gap position are owned by the landed carrier `studies/git23-verdict-cluster-timing-wave6b-1214.md` (2026-12-14; wave-6 cohort n=13 in three bursts, duty 6.66%, max gaps 52/21/7 s at positions 0.00/0.50/1.00) and by its own predecessors `tests/test_git23_verdict_cluster_timing_1214.py` (morning window, n=53, 8 clusters, start-start median 876 s, idle median 818 s, duty 9.9%). Inside-batch *ordering* by age/filed/seat is git23's wave-7 facet (`studies/git23-verdict-wave7-ordering-1214.md`, 2026-12-14); claimed->land cycle time is git12's; squash form/evidence share is git26's. Gap owned here: wave-7 is the first measured cohort that resolves as ONE single train (15 verdicts in 47 s, no gap >10 s) instead of a multi-burst pass, so the timing facets that wave-6 could only bound - sub-batch cuts below 120 s, burst rate, where the pauses sit, day-wide batch condensation - become measurable, and the day context (27 multi-batches, 2026-12-14) turns "is 47 s a burst or a stream" into a measured comparison.
- **DATA:** Measured 2026-12-14 in this worktree at HEAD `f1e3b3ccd7f9fc76eb3628edc39cbbec1d79ae4a` (committer 2026-12-14T16:58:34Z), stdlib `datetime` arithmetic over `git log --first-parent` committer times `%cI` converted to UTC (offset -05:00; an unconverted reading is 5 h wrong, caught by the wave-6 study's anchor rows). Cohort: the 15 contiguous first-parent row-commits in 2026-12-14T11:58:01-11:58:48Z, isolated by feed commits at 11:52:56Z (-305 s) and 12:07:54Z (+306 s); seats git2,5,6 (twice),8,9,15,17,21,23,24,26,30,41,50 = 15 rows / 14 seats, matching the brief's seat list and git50 `a05660b`. Day context: all 208 first-parent commits in 2026-12-14T06:00-17:30Z. Tier D = row-id filing decode (chars 2-14 as YYMMDDHHMMSS UTC). Tier B = the brief's hub window and probe counts. Tier NIC: per-row hub verdict seconds, per-row READY->LANDED, builder tips, claim stamps, and per-burst hub spans are not in this clone (`burst/supervisor.py:102-106` `notes_of` returns only `{by, note}` and drops the event `at`); none is imputed.
- **PLAN:** (1) stand-down above; (2) fix the 15-row block by first-parent contiguity and verify isolation and the seat/fill tally; (3) compute the gap list, median/mean/max + position/CV, halves, and the sub-batch cuts at >5 s, >30 s, >120 s; (4) measure the day context at the >120 s rule: multi-batch sizes, start-to-start and idle medians, duty, and condensation (span per verdict) before/after the 08:43Z step; (5) bound hub displacement and compression from the brief window; (6) reconcile against wave-6 and the morning carrier; (7) derive a ranked timing rule with deciding numbers; (8) brief CHECK + freshness + full suite; (9) commit only this file by explicit path.
- **DONE-10/10:** file exists non-empty; brief CHECK dated-count >= 5; question/method (row sets + time fields + bands)/results table (n + medians/rates)/ranked recipe with deciding numbers/limits + unscanned scope all present with named row ids and timestamps; `git status` shows only this study file; full suite green with its pass count carried on the RESULT line.

Note on form: the kit preamble names `tools/test_study_door.py` as the FIRST-GO check; that path does not exist in this clone (measured 2026-12-14), so the house substitute used here and by the sibling 1214 studies is this embedded STUDY note plus the brief CHECK and `tools/study_freshness_check.py`; no door pass is claimed.

## Question

For the 15 rows the brief lists as landed in the wave-7 sweep (git clock 2026-12-14T11:58:01-11:58:48Z, brief hub window 2026-12-14T12:01:09-43Z, probe 2026-12-14T~12:01Z claimed35/todo3/blocked12) - git2 `t_261214113428799680`, git5 `t_2612141134295e4e91`, git6 `t_261214091939141a65` and `t_261214092333d1b88a` (two rows), git8 `t_261214091943e44c84`, git9 `t_26121409233367b5c8`, git15 `t_2612140843380624d6`, git17 `t_26121408240197b49c`, git21 `t_261214113431eb534f`, git23 `t_261214113434658719`, git24 `t_26121411343729bf0d`, git26 `t_26121411344015f7f8`, git30 `t_26121411344549c20c`, git41 `t_2612141022289f38e1`, git50 `t_261214113449509e6b` - how are those verdicts clustered in time: burst span, inter-verdict gaps and where the long gaps sit inside the burst, sub-batch structure at coarser break rules, inter-batch rhythm and duty around the batch, and how much does the hub verdict clock distort that timing? A "verdict" here is the kit's own note vocabulary - READY/FIX at the gate, LANDED at the hub (`superleader/ready_note.py:96-103`, READY/LANDED parsed with branch+sha at :122-128, read 2026-12-14); a git commit exists iff the row LANDED, so this clock times LANDED verdicts only.

Bands, fixed before results (2026-12-14): cluster = maximal run with successive gaps <=120 s (the `studies/lander-wave-batching-1210.md` rule, 2026-12-11); big clusters = n>=3 rows; inter-batch idle = previous cluster end to next cluster start; sub-batch cuts reported at >5 s and >30 s as sensitivity; condensation = span / (n-1) seconds per verdict; duty = busy span over the interval being reported.

## Method

Row sets (all times UTC, recomputed this run with stdlib only):

- **Wave-7 batch (tier M, primary, n=15 rows / 14 seats):** the 15 contiguous first-parent row-commits 2026-12-14T11:58:01Z `23bcb00` (git9) to 11:58:48Z `9634ba6` (git24). Commit-complete for the window: every seat in the brief's list has exactly the one commit below, git6 has two (11:58:17Z, 11:58:37Z), and no non-row commit intervenes. Verified against the brief: 15 landings git at 2026-12-14T12:01:09-43Z, seats git2,5,6x2,8,9,15,17,21,23,24,26,30,41,50, 8 fill18 rows, git50 `a05660b` sampled proof.
- **Neighbour batches (tier M):** the adjacent clusters at the >120 s rule in the same first-parent history: 11:45:03-11:46:45Z (n=7), a single feed commit 11:52:56Z, the wave-7 train 11:58:01-48Z, a single feed commit 12:07:54Z, 12:13:12-12:13:38Z (n=8).
- **Day context (tier M):** all 208 first-parent commits in 2026-12-14T06:00-17:30Z, clustered at >120 s: 52 clusters, 27 with n>=3. Used for the rhythm, duty, size and condensation comparisons only; wave-6 numbers are quoted from the landed carrier, never re-pooled into wave-7 statistics.
- **Hub window (tier B, relayed):** this row's brief - 15 landings at 2026-12-14T12:01:09-43Z. Quoted, never recomputed; per-row hub verdict order and per-burst hub spans are NIC in this clone.

Time fields (never conflated, all UTC):

- **Tier M (measured, primary):** git committer `%cI` converted to UTC, at HEAD `f1e3b3ccd7f9`. The only measured per-row order in-clone; used as proxy for landed (judge) order, labelled as such (the git2 discipline, `tests/test_git2_batch_landed_order_1214.py`, 2026-12-14).
- **Tier D (decoded):** row-id filing time, chars 2-14 as YYMMDDHHMMSS UTC. A forward clock that embeds the claim leg; never labelled READY age or claim time.
- **Tier B (brief/hub relayed):** aggregate hub window 2026-12-14T12:01:09-43Z and probe counts.
- **Tier NIC:** per-row hub verdict seconds, true READY->LANDED, builder-branch tips (15/15 NIC at this HEAD too, as the wave-7 siblings found), per-row claim stamps, and per-burst hub spans. Not imputed anywhere.

Derived fields: inter-verdict gap = successive committer difference inside the cluster; max-gap position = argmax index / (n_gaps-1), 0 = head, 1 = tail; CV = population standard deviation / mean of the gap list; condensation = span / (n-1); duty = busy span / reported interval; tau = (concordant - discordant) / (concordant + discordant) pairwise.

## Results

### Wave-7 row set in committer order (tier M/D, measured 2026-12-14, HEAD `f1e3b3ccd7f9`)

| Pos | Seat | Row | Filed (D) | Commit (M, UTC) | Gap to prev (s) | Proxy age (s) | Hash |
|---:|---|---|---|---|---:|---:|---|
| 1 | git9 | t_26121409233367b5c8 | 09:23:33Z | 11:58:01Z | - | 9268 | `23bcb00debc8` |
| 2 | git41 | t_2612141022289f38e1 | 10:22:28Z | 11:58:04Z | 3 | 5736 | `423cf9beec67` |
| 3 | git50 | t_261214113449509e6b | 11:34:49Z | 11:58:05Z | 1 | 1396 | `a05660b00b38` |
| 4 | git5 | t_2612141134295e4e91 | 11:34:29Z | 11:58:15Z | 10 | 1426 | `f7e85c23798b` |
| 5 | git6 | t_261214091939141a65 | 09:19:39Z | 11:58:17Z | 2 | 9518 | `9ce90073c7f6` |
| 6 | git2 | t_261214113428799680 | 11:34:28Z | 11:58:27Z | 10 | 1439 | `dbbd9a9c0bd2` |
| 7 | git15 | t_2612140843380624d6 | 08:43:38Z | 11:58:29Z | 2 | 11691 | `664e676fb88f` |
| 8 | git30 | t_26121411344549c20c | 11:34:45Z | 11:58:31Z | 2 | 1426 | `e2231824f68f` |
| 9 | git17 | t_26121408240197b49c | 08:24:01Z | 11:58:33Z | 2 | 12872 | `5b9d88692e59` |
| 10 | git26 | t_26121411344015f7f8 | 11:34:40Z | 11:58:35Z | 2 | 1435 | `547a293f3084` |
| 11 | git6 | t_261214092333d1b88a | 09:23:33Z | 11:58:37Z | 2 | 9304 | `02c982eef44b` |
| 12 | git21 | t_261214113431eb534f | 11:34:31Z | 11:58:39Z | 2 | 1448 | `4c2386002023` |
| 13 | git23 | t_261214113434658719 | 11:34:34Z | 11:58:42Z | 3 | 1448 | `d5c86de78dab` |
| 14 | git8 | t_261214091943e44c84 | 09:19:43Z | 11:58:45Z | 3 | 9542 | `06362ae6c67e` |
| 15 | git24 | t_26121411343729bf0d | 11:34:37Z | 11:58:48Z | 3 | 1451 | `9634ba6f3930` |

Proxy ages span 1396-12872 s (23.3 min - 3.6 h): 8 fresh `fill18-cycle394` refill rows filed 11:34:28-11:34:49Z (median 1435 s) and 7 accumulated rows filed 08:24-10:22Z (median 9304 s). git6 is the only repeated seat (two rows 20 s apart).

### Cluster shape and gap timing (tier M, measured 2026-12-14)

| Cut | Clusters | n per cluster | Span (s) | Median gap (s) | Mean (s) | Max (s) | Max position | Gaps >30 s | Gaps <=10 s |
|---|---|---:|---|---:|---:|---:|---|---:|---:|
| >5 s (sensitivity) | 3 | 3 / 2 / 10 | 47 total | 2.0 | 3.357 | 10 | 0.154, 0.308 | 0 | 14 |
| >30 s (house rule) | 1 | 15 | 47 | 2.0 | 3.357 | 10 | 0.154, 0.308 | 0 | 14 |
| >120 s (cluster rule) | 1 | 15 | 47 | 2.0 | 3.357 | 10 | 0.154, 0.308 | 0 | 14 |

Gap list in landed order: `3, 1, 10, 2, 10, 2, 2, 2, 2, 2, 2, 3, 3, 3` s. n_gaps=14, median 2.0 s, mean 3.357 s, max 10.0 s (twice), CV 0.824. Both 10 s pauses sit in the first 17 s of the train, at normalised positions 0.154 (between positions 3 and 4) and 0.308 (between positions 5 and 6) - head and mid-head. First half (7 gaps) median 2.0 s, second half (7 gaps) median 2.0 s: the train is a metronome from position 6 on, 10 verdicts in 21 s at 2-3 s spacing.

| Sub-batch (>5 s cut) | Positions | Seats | Verdicts | Span (s) | Rate |
|---|---|---|---:|---:|---:|
| S1 | 1-3 | git9, git41, git50 | 3 | 4 | one per 2.0 s |
| S2 | 4-5 | git5, git6 | 2 | 2 | one per 2.0 s |
| S3 | 6-15 | git2, git15, git30, git17, git26, git6, git21, git23, git8, git24 | 10 | 21 | one per 2.3 s |

Whole-train rate: 15 verdicts / 47 s = 31.9 verdicts per 100 busy s, one verdict per 3.36 s. Duty over the interval to the next big batch start (911 s): 47/911 = 5.16%.

### Inter-batch rhythm (tier M, measured 2026-12-14; day window 06:00-17:30Z, 208 commits)

| Interval | From | To | Seconds |
|---|---|---|---:|
| Multi-batch end -> wave-7 start | 11:46:45Z (n=7) | 11:58:01Z (n=15) | 676 |
| Wave-7 start -> next multi-batch start | 11:58:01Z | 12:13:12Z (n=8) | 911 |
| Day start-to-start median (n=26 intervals, 27 big batches) | - | - | 910.5 (min 778, max 4534) |
| Day idle end->start median (n=26) | - | - | 890.5 (min 676, max 4529) |
| Wave-7 duty | 47 s busy of 911 s | - | 5.16% |
| Day duty | 1274 s busy of 39053 s | - | 3.26% |

Multi-batch sizes in landed order (n>=3, 27 batches): 15 (wave-7), 14, 14, 11, 11, 8, 8, 8, 8, 7, 7, 6, 6, 6, 5, 4, 4, 4, 4, 4, 4, 4, 3, 3, 3, 3, 3 - median 6, mean 6.56, and wave-7 is the largest (3 batches reach 14-15).

### Batch condensation on the same day (tier M, measured 2026-12-14; batches with n>=4)

| Regime window | Batches | Span per verdict (s) | Max gap (s) | Verdicts |
|---|---:|---|---|---:|
| 07:28:12-08:32:04Z | 3 (all n=8) | median 20.57 (20.29-21.86) | median 77 (52-82) | 24 |
| 08:43:50-16:13:32Z | 19 (n=4-14) | median 3.71 (2.00-35.33); 13/19 <=5 s (68.4%) | median 10 (2-96) | 122 |

Per-batch condensation for the neighbours and the wave-7 train: 07:28 n=8 21.86 s/verdict (max gap 82), 08:13 n=8 20.57 (52), 08:29 n=8 20.29 (77), 08:43 n=14 4.62 (10), 09:57 n=14 2.31 (5), 11:45 n=7 17.00 (41), **11:58 wave-7 n=15 3.36 (10)**, 12:13 n=8 3.71 (11), 13:13 n=7 2.83 (4), 14:13 n=6 2.40 (5).

### Hub verdict clock vs git clock (tier B vs tier M, measured 2026-12-14)

| Edge | Git time (M) | Hub window (B, brief) | Lag (s) |
|---|---|---|---:|
| First verdict -> window start | 2026-12-14T11:58:01Z | 2026-12-14T12:01:09Z | 188 |
| Last verdict -> window end | 2026-12-14T11:58:48Z | 2026-12-14T12:01:43Z | 175 |
| Window span | 47 s (git) | 34 s (hub) | hub compresses by 13 s (27.7%) |

### Filed time vs landed position (tier D cross-check; ordering is git23's facet, 2026-12-14)

Whole train: 105 pairs, 55 concordant / 49 discordant, tau +0.058; proxy-age descending: 43 / 60, tau -0.165. Neither filed order nor proxy age orders the train, consistent with git23's wave-7 ordering result; kept here only to show filed age is not a timing key either.

## Findings

F1. **Wave-7 is one train, not a multi-burst pass.** At the house >120 s cluster rule the whole cohort is a single cluster: 15 verdicts, span 47 s, maximum gap 10 s, 0 gaps >30 s (2026-12-14, tier M). The wave-6 cohort resolved as three bursts over 1786 s (spans 75/35/9 s, max gaps 52/21/7 s, duty 6.66%; `studies/git23-verdict-cluster-timing-wave6b-1214.md`, 2026-12-14). The cluster rule that split wave 6 into three does not split wave 7 at all, and no coarser cut (>5 s, >30 s) exposes a straggler leg: nothing in this batch needed a rescue.

F2. **Inside the train the shape is a head pause then a metronome.** Gaps `3,1,10,2,10,2,2,2,2,2,2,3,3,3` s: median 2.0 s, mean 3.357 s, max 10.0 s twice, CV 0.824. Both 10 s pauses are at normalised positions 0.154 and 0.308 - the first 17 s of the train - and the last 10 verdicts land at 2-3 s spacing (one per 2.3 s). First- and second-half medians are both 2.0 s, so there is no "straggler tail" in this batch: the pauses sit at the head, the tail is the tightest part.

F3. **The useful cut below 120 s is >5 s.** That cut splits the train into 3 / 2 / 10 verdicts (positions 1-3, 4-5, 6-15), spans 4 / 2 / 21 s. The >30 s and >120 s cuts leave it whole. Reporting the batch as "15 rows landed" without the sub-batch cut hides the two head pauses; reporting it as a single median (2.0 s) hides nothing here but would have hidden 52-82 s gaps on the 07:28-08:29 batches.

F4. **The ~15 min rhythm is unchanged, and wave-7 sat inside it.** Day start-to-start median 910.5 s (n=26, min 778, max 4534) and idle median 890.5 s (n=26, min 676, max 4529) on 2026-12-14; wave-7's own neighbours are 676 s idle before and 911 s start-to-start after. Its duty is 5.16% and the day-wide duty is 3.26%. Verdict silence is the normal state, not a stall: 95-97% of the clock carries no verdict.

F5. **Wave-7 is the largest and one of the tightest batches of the day.** Sizes at n>=3: wave-7 n=15 (median batch n=6, mean 6.56, 27 big batches), the only 15; the next largest are two n=14 (08:43 and 09:57). Per verdict it runs 3.36 s, against a post-08:43 day median of 3.71 s and a pre-08:43 median of 20.57 s.

F6. **Batch condensation stepped at 08:43Z, before wave-7.** Three n=8 batches in 07:28-08:29 span 20.29-21.86 s per verdict with 52-82 s max gaps; 19 n>=4 batches from 08:43 on span a median 3.71 s per verdict with a 10 s median max gap (13/19 at <=5 s = 68.4%). Wave-7 is the largest sample of the condensed regime and is at its floor. Batch size grew (8 -> 14/15) while span per verdict fell ~6x, so the day's landing pressure rose without lengthening a pass.

F7. **The hub verdict clock displaces the burst by ~3 min and compresses it.** Brief hub 12:01:09-43Z vs git 11:58:01-11:58:48Z: head lag 188 s, tail lag 175 s (matching the sibling's 175-188 s reading), and the hub window is 34 s against a 47 s git span - 13 s (27.7%) shorter. The 2-3 s gaps inside the train, and the 3-4 s sub-batch structure, are an order of magnitude below that displacement, so hub stamps cannot order or even separate the sub-batches; per-burst hub spans are NIC in this clone.

F8. **A batch is not seat-unique: 15 rows / 14 seats.** git6 lands two rows in the same train, 20 s apart (11:58:17Z `9ce9007`, 11:58:37Z `02c982eef44b`). On the same day 3 of 27 big batches (11.1%) repeat a seat (09:12 git1, 09:43 git10, 11:58 git6). Counting seats instead of rows misreads a 15-row sweep as a 14-row one and double-counts git6's pace.

F9. **Filed time and proxy age do not order the train, so neither times it.** tau +0.058 (55/49 of 105 pairs) for filed-ascending and tau -0.165 (43/60) for proxy-age-descending. Proxy ages inside one 47 s train span 1396-12872 s (23.3 min - 3.6 h), a 9.2x spread with no ordering (git23's ordering facet, 2026-12-14).

## Ranked recipe: verdict-cluster timing rule for wave-7 batches (scored; winner named)

Weights: evidence strength 0.40, measurability 0.25, cost 0.20, misreading risk (5 = safest) 0.15. Scores 1-5.

| Rank | Rule | Evidence | Meas. | Cost | Risk | Weighted |
|---|---|---|---|---|---|---:|
| 1 (WINNER) | **Read a pass as one burst and time it in git seconds: report (n, span, verdict rate, median + max gap and its position, gaps >30 s), and quote the batch whole - never a median gap alone.** Deciding numbers: wave-7 = 15 verdicts in 47 s (one per 3.36 s; 31.9 per 100 busy s), max gap 10 s at positions 0.154/0.308, 0 gaps >30 s, 14/14 gaps <=10 s (2026-12-14, tier M); the wave-6 predecessor needed three clusters and a 52 s max gap for the same shape. | 5 | 5 | 5 | 4 | **4.85** |
| 2 | **Read the ~15 min silence between bursts as the rhythm, not a stall: predict the next pass at prev start + ~890-910 s and never page on quiet.** Deciding numbers: day start-to-start median 910.5 s and idle median 890.5 s (n=26 each, 2026-12-14); wave-7 duty 5.16%, day duty 3.26%; the morning carrier's 876 s / 818 s on the same rule. | 5 | 4 | 5 | 4 | **4.60** |
| 3 | **Cut every burst at >5 s before reading its structure, and report the pieces, not the mean.** Deciding numbers: the >5 s cut of wave-7 gives 3 / 2 / 10 verdicts (spans 4 / 2 / 21 s) with both 10 s pauses at the head; the >30 s and >120 s cuts leave it whole; on 07:28-08:29 batches the same cut exposes 52-82 s gaps that a median hides. | 4 | 5 | 5 | 4 | **4.45** |
| 4 | **Count rows, not seats, when reading a burst: one seat may land twice inside it.** Deciding numbers: wave-7 = 15 rows / 14 seats (git6 at 11:58:17Z and 11:58:37Z, 20 s apart); 3 of 27 big batches on the day repeat a seat (11.1%); batch median n=6 but 3 batches reach 14-15. | 4 | 5 | 5 | 3 | **4.30** |
| 5 | **Track batch condensation (span per verdict) as the pass-health metric, not batch size alone.** Deciding numbers: pre-08:43 median 20.57 s/verdict with a 77 s median max gap vs post-08:43 median 3.71 s/verdict with a 10 s median max gap (n=3 vs n=19, 2026-12-14); wave-7 runs 3.36 s/verdict at n=15, the largest batch of the day. | 4 | 4 | 4 | 4 | **4.00** |
| 6 (REJECTED) | **Judge a burst by median gap.** Deciding numbers: wave-7's median is 2.0 s while both pauses (10 s) sit at the head (positions 0.154/0.308); the same statistic on the 07:28 batch hides an 82 s max gap and on the 11:45 batch a 41 s one. | 2 | 5 | 5 | 1 | **3.20** |
| 7 (REJECTED) | **Quote the hub minute label as the batch time and treat the hub window as the burst.** Deciding numbers: hub 12:01:09-43Z displaces git 11:58:01-11:58:48Z by 175-188 s and compresses the 47 s span to 34 s; per-burst hub spans are NIC in this clone. | 1 | 3 | 4 | 1 | **2.10** |

Winner: rule 1. It is the only rule that describes wave-7 honestly and predicts what the next pass looks like - one train, ~3.4 s per verdict, pauses at the head - and it is what makes rules 2-5 checkable: the rhythm prediction is stated in the same git clock, the >5 s cut and the condensation metric are computed on the fields rule 1 requires. Measurable follow-up: on the next wave freeze, recompute the burst at the >120 s rule from `git log --first-parent` row-commits; rule 1 reproduces iff the reported (n, span, rate, max gap + position, gaps >30 s) matches a fresh measurement and every pause >5 s is reported at its position, never averaged. On this cohort it reproduces exactly as tabled above (15 verdicts, 47 s, 3.36 s/verdict, max 10 s at 0.154/0.308, 0 gaps >30 s).

## Limits / unscanned scope

- **Per-row hub verdict seconds are NIC.** No board export in this clone; `burst/supervisor.py:102-106` drops note `at`. Hub comparisons here are window-level (175-188 s lag, 34 s vs 47 s span) for the aggregate window only; per-burst hub spans, per-seat hub order and per-burst hub lag are unscanned. Committer order is a proxy for judge order.
- **The git clock times LANDED verdicts only.** READY/FIX/HELP verdicts leave no commit, so a pass heavy in non-LANDED verdicts is invisible on this clock, and a quiet git cluster is not a quiet pass (`tests/test_git37_batch_verdict_spread_1214.py`, 2026-12-14). The brief names 12 blocked rows at probe time; whether any of them held a verdict inside the 11:58Z train is unscanned.
- **True READY->LANDED per row is NIC.** Claim stamps are HTTP-only; row-id filing (tier D) is a forward clock containing the claim leg, so proxy ages (1396-12872 s) are upper bounds, never claim ages.
- **Builder-branch tip times are NIC (15/15).** At this HEAD every row's only object is its squash, as the wave-7 siblings measured; the tip clock is unscanned.
- **One day, one wave-7 cluster.** The headline shape rests on a single 47 s train; its weight comes from the same-day 27-batch context and the wave-6/morning carriers, not from multi-day repetition. The 08:43Z condensation step is one step on one day.
- **Condensation is confounded by composition.** The 19 post-08:43 batches mix goals and sizes (n=4-14); the regime change may reflect queue shape or lander scheduling, not a code change, and no lander code is in this repo to read.
- **Tier D filing decode.** Ages and taus inherit any row-id decode error; the cohort split is corroborated by the brief's seat list and git50 `a05660b` (2026-12-14) but per-row decode is not hub-verified in-clone.
- **Measurement freeze is later than the wave.** HEAD is `f1e3b3ccd7f9` (committer 2026-12-14T16:58:34Z), which already contains rows that landed after wave-7; the wave-7 block itself is fixed, contiguous and isolated (-305 s / +306 s), and the day window is stated explicitly. Only the 11:58:01-48Z block is treated as the cohort.
- **Delivery form:** this file is the only change; the pre-existing harness `opencode.json` edit was restored before writing and is never staged.

## Sources (dated; reference date 2026-12-14)

Age classes per `tools/study_freshness_check.py`: tool sources within 60 days of 2026-12-14 (after 2026-10-15); method sources within 2 years (after 2024-12-14); proven math flagged and excluded from the count.

- tool: brief of row `t_261214121345d41c53` (SL-GOAL fill23 cycle396, allocation git17 verdict-cluster-timing-wave7): 15 landings git at 2026-12-14T12:01:09-43Z, seats git2,5,6x2,8,9,15,17,21,23,24,26,30,41,50 incl. 8 fill18 rows, git50 `a05660b` sampled proof PASS, probe claimed35/todo3/blocked12, scoped landed >=1715 - 2026-12-14 - this row's brief (hub, quoted in Method)
- tool: `git log --first-parent` at HEAD `f1e3b3ccd7f9` (committer 2026-12-14T16:58:34Z), committer `%cI` converted to UTC: the 15 contiguous row-commits 2026-12-14T11:58:01-11:58:48Z, isolated by feed commits 11:52:56Z and 12:07:54Z, and 208 commits in the 06:00-17:30Z day window (52 clusters at >120 s, 27 with n>=3) - 2026-12-14 - this repo
- tool: `superleader/ready_note.py:96-103,122-128` (`_kind_of` recognises READY/LANDED/SEEN/FIX; `parse` fills branch+sha for READY and LANDED only - a commit exists iff the row LANDED) - 2026-12-14 - this repo
- tool: `burst/supervisor.py:102-106` `notes_of` returns only `{by, note}` and drops the event `at` (why hub per-row verdict seconds are NIC) - 2026-12-14 - this repo
- tool: `tools/study_freshness_check.py` (source-age classes; this file's CHECK) - 2026-12-14 - this repo
- method: lander wave batching (maximal-run <=120 s cluster rule, hub lag 2-5 min) - 2026-12-11 - `studies/lander-wave-batching-1210.md` (this repo), row t_26121023570975f1a9
- method: verdict-cluster timing carrier, wave-6 cohort n=13 in three bursts (spans 75/35/9 s, max gaps 52/21/7 s at positions 0.00/0.50/1.00, duty 6.66%, start-start 890/887 s) - 2026-12-14 - `studies/git23-verdict-cluster-timing-wave6b-1214.md` (this repo), row t_261214113434658719
- method: verdict-cluster timing carrier, morning window 2026-12-14T07:00-09:30Z, n=53, 8 clusters, start-start median 876 s, idle median 818 s, duty 9.9%, max gaps 45-82 s - 2026-12-14 - `tests/test_git23_verdict_cluster_timing_1214.py` (this repo), row t_261214085315b8029f
- method: batch-verdict-spread carrier (git clock is LANDED-only; FIX/HELP leave no commit) - 2026-12-14 - `tests/test_git37_batch_verdict_spread_1214.py` (this repo), row t_26121408434657d164
- method: wave-7 ordering facet (filed-age and proxy-age ordering inside the same 15-row train; ordering conclusions owned there) - 2026-12-14 - `studies/git23-verdict-wave7-ordering-1214.md` (this repo), row t_261214121350674b10
- method: wave-2/squash carriers (14 rows in 60 s at 2026-12-14T08:43:50-08:44:50Z; 70/70 squash-only at wave-1) - 2026-12-14 - `tests/test_git28_squash_share_wave2_1214.py` and `studies/git26-squash-share-wave7-1214.md` (this repo), rows t_261214065651f2f177 and t_261214121354d945c7
- method: READY-to-verdict latency (8 hub flips in 15 s at 2026-12-12T01:26:49-01:27:04Z after >=956 s silence) - 2026-12-12 - `studies/ready-verdict-latency-1212.md` (this repo), row t_26121201281402fb03
- method: filed-to-landed note lag anchor 115-226 s (hub window vs commit clock) - 2026-12-14 - `studies/git4-claim-to-landed-wave-1214.md` (this repo), row t_2612140703374fdb50
- proven-math (flagged, not counted): median and mean of a gap list; CV = population standard deviation / mean; max-gap position = argmax index/(n-1); condensation = span/(n-1); duty = busy span/reported interval; Kendall tau = (conc-disc)/(conc+disc).

In-threshold tally: 12 dated source rows, all 2026-12-11 to 2026-12-14 (tool rows within 60 days; method rows within 2 years). Proven math flagged and excluded.

## CHECK

Brief CHECK: `test -f studies/git17-verdict-cluster-timing-wave7-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git17-verdict-cluster-timing-wave7-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git17-verdict-cluster-timing-wave7-1214.md --today 2026-12-14` (expect exit 0, no STALE line).

## FILES

studies/git17-verdict-cluster-timing-wave7-1214.md (new, this file only)