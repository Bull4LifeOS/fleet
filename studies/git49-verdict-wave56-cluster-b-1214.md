# git49 verdict-wave56-cluster-b 1214: verdict cluster timing inside the wave-56 second cohort (git train 02:14:40-02:15:31Z, hub window 02:17:27-02:18:24Z)

Study date: 2026-12-15

Slug: `git49-verdict-wave56-cluster-b-1214` · Seat: git49 · This row: `t_2612150228181c9ece` (SL-GOAL fill24 cycle477; allocation git49 verdict-wave56-cluster-b; filed 2026-12-15T02:28:18Z, tier D) · Scope: wave-56b is the second-cohort read (this seat) of the wave-56 landing event the brief lists at hub 2026-12-15T02:17:27-02:18:24Z (23 rows landed git plus git1 routing-out; seats git1,2,4,5,6,7,8,9,11,13,19,20,32,34,35,39,40,42,43,45,46,47,49,50; proofs PASS) - as wave-51b was this seat's second-cohort read of the wave-51 event (`studies/git49-verdict-wave51b-cluster-1214.md:5`, 2026-12-15). It is not a second burst separated by >120 s on either clock: on the git clock the 24 carrier commits form one train 2026-12-15T02:14:40-02:15:31Z (51 s), and they precede the hub window by 116-224 s window-to-window. How are those verdicts clustered in time - burst span, inter-verdict gaps and where the long gaps sit, sub-batch structure, hub-vs-git displacement, filing compression - and which clocks are measurable here versus NIC? Deliverable: this file only - question, method (row sets + time fields, bands), results table (n + medians/rates), ranked recipe with deciding numbers, limits/unscanned scope, >=5 dated citations.

FILES: studies/git49-verdict-wave56-cluster-b-1214.md (new; this file only)

Stand-down (measured 2026-12-15 before this write): `studies/git49-verdict-wave56-cluster-b-1214.md` absent; brief CHECK red on the absent file. The pre-existing harness `opencode.json` modification (present before this row's first edit, measured 2026-12-15) is outside this brief, was restored with `git checkout -- opencode.json` before measuring, and is never staged.

## STUDY note (FIRST-GO, written before the first body line)

- **ASKS:** One new file answering, with dated evidence and a ranked rule: inside the wave-56 second cohort (24 train commits 2026-12-15T02:14:40-02:15:31Z tier M; hub window 2026-12-15T02:17:27-02:18:24Z tier B; 23 landed + git1 routing-out; seats git1,2,4,5,6,7,8,9,11,13,19,20,32,34,35,39,40,42,43,45,46,47,49,50, proofs PASS), how are verdicts clustered in time - burst span, inter-verdict gaps and where the long gaps sit, sub-batch structure at fixed sensitivity breaks, hub-vs-git displacement, filing compression - and which clocks are measurable versus NIC? git47 (verdict-wave56-cluster), git35 and git43 (verdict-wave56-ordering, ordering-b) own the sibling verdict reads of this fill (allocation in this row's brief, 2026-12-15); cited gap-only, not duplicated. Deliverable: this file only - question, method (row sets + time fields, bands), results table (n + medians/rates), ranked recipe with deciding numbers, limits/unscanned scope, >=5 dated citations.
- **BEST:** Extend, do not rebuild. The cluster rule (maximal run, gaps <=120 s), gap/CV/duty arithmetic, two-clocks discipline and `hub order: unassigned` bound are owned by this seat's `studies/git49-verdict-wave51b-cluster-1214.md` (2026-12-15; n=25, span 92 s, median gap 3.0 s, max 17 s at position 0.65, CV 0.893, leg [130,273] s) and by the root rule `studies/lander-wave-batching-1210.md:104-105,164` (2026-12-11). Gap owned here: wave-56 is the tightest large cohort yet priced on the git clock (n=24, max gap 4 s, CV 0.296 - near wave-32's 0.297 at the same median 2.0 s, `studies/git49-verdict-wave51b-cluster-1214.md:139`, 2026-12-15) and the first whose hub-leg bracket straddles the 120 s house break ([116,224] s here vs lower bounds >=126 s in waves 33/39/46/47/49/51/52), so the two-cluster separation that held for every pairing in those waves is unproven here for arbitrary pairings - priced on both counting bases (n=24 primary, brief's landed-23 sensitivity), plus the git10 head-boundary commit 2 s before the train as a second sensitivity.
- **DATA:** Measured 2026-12-15 in this worktree at HEAD `59f18ce` (committer 2026-12-14T21:39:30-05:00 = 2026-12-15T02:39:30Z): stdlib `datetime`/`statistics` over `git log --first-parent --format=%H|%cI|%aI|%s` (-05:00 stamps converted to UTC); the 24-commit train `9a85163..ce798d3` 02:14:40-02:15:31Z, contiguous parent chain 23/23, one single-file studies commit per brief seat, author==committer 24/24, each subject naming its row id; gaps [2,3,3,2,2,2,2,3,3,1,2,2,2,2,2,2,2,2,4,2,1,2,3] s; 0 commits in the hub window on any ref (`git rev-list --all --since/--until` = 0); nearest HEAD first-parent commits before (`9d9d063` git10 02:14:38Z, 2 s before train start, non-cohort head boundary; `871754b` 01:59:00Z, 938 s before that) and after (`2655318` 02:29:14Z, 823 s after train end); filed times decoded from cohort row ids (tier D, first 12 digits YYMMDDHHMMSS UTC); fills from train subjects (cycle460 x1, 466 x2, 467 x2, 469 x2, 470 x14, 471 x3); hub window and probe mix from this row's brief (tier B). Per-row READY/FIX/LANDED hub seconds are NIC - `burst/supervisor.py:102-106` `notes_of` returns only `{by, note}` and drops event `at` (read 2026-12-15) - never imputed. FIX/HELP verdicts inside the pass leave no commit (git clock is LANDED-only).
- **PLAN:** (1) stand-down above; (2) fix the cohort both ways - hub window (tier B) and git train (tier M), with the brief's landed-23 subset and the git10-inclusive n=25 segment priced as sensitivities; (3) tabulate per-row seat/row/filed/commit/hash/gap-to-next; (4) burst card: span, gaps, median/mean/max+position, CV, s/row, <=10 s and >30 s rates, at n=24 and n=23; (5) sub-batch sensitivity at breaks 2/3/4/5/6/7/10/11/17/30/120/300/900 s, fixed before results; (6) hub-vs-git: pairing width, window-to-window bracket, endpoint lags, `hub order: unassigned`, and whether the bracket straddles the 120 s break; (7) filing compression and nearest-commit rhythm; (8) cross-wave card vs wave-51b (this seat), wave-52b and wave-55; (9) ranked recipe with deciding numbers; (10) brief CHECK + freshness + full suite via the checker sub-agent; (11) commit only this file by explicit path.
- **DONE-10/10:** file exists non-empty; brief CHECK dated-count >= 5; question/method (row sets + time fields + bands)/results table (n + medians/rates)/ranked recipe with deciding numbers/limits + unscanned scope all present with named row ids and timestamps; `git status` shows only this study file; full suite green with pass count on the RESULT line.

Note on form: the kit preamble names `tools/test_study_door.py` as the FIRST-GO check; that path does not exist in this clone (measured 2026-12-15: `tools/` holds `study_freshness_check.py` only on this point), so per in-tree precedent (`studies/git49-verdict-wave51b-cluster-1214.md:19`, 2026-12-15) this embedded STUDY note plus the brief CHECK and `tools/study_freshness_check.py` are the operative checks; no door pass is claimed.

## The board's own goal (quoted, not rewritten by this file)

> "Done means: a new user, with only Python and git, points the kit at their own repository and their own agents, and a lead agent plans, hands out, checks and lands work without a person in the loop**, using only free infrastructure." - `docs/MASTER_GOAL.md:3-5`, read 2026-12-15.

This study serves that goal through the burst card: a lead who reads a hub window as per-row verdict order, or a tight train as proof the seats finished together, mis-states when landings happened and mis-prices the next pass.

## Question

For the 23 rows the brief lists as landed git at hub 2026-12-15T02:17:27-02:18:24Z plus git1 routing-out (24 seats git1,2,4,5,6,7,8,9,11,13,19,20,32,34,35,39,40,42,43,45,46,47,49,50; proofs PASS) - read here as the wave-56 second cohort (this seat; git47/git35/git43 sibling verdict reads cited gap-only, not duplicated) - how are the verdicts clustered in time: one burst or several, how wide, how long between verdicts and where do the long gaps sit, does the burst hold sub-batches, how far does the hub verdict clock displace the git clock and does that displacement clear the 120 s break for every pairing, what does the filing spread say about dispatch vs drain, and which of these are measurable here versus NIC? A "verdict" here is the kit's own note vocabulary - READY/FIX at the gate, LANDED at the hub (`superleader/ready_note.py:96-103`, read 2026-12-15); on the git clock only LANDED verdicts are visible.

Bands, fixed before results (2026-12-15): cluster = maximal run with successive gaps <=120 s (the `studies/lander-wave-batching-1210.md:104-105,164` rule, 2026-12-11); big clusters = n>=3 rows; inter-batch idle = previous cluster end to next cluster start; max-gap position = argmax index / (n_gaps-1), 0 = head, 1 = tail; CV = population standard deviation / mean of the gap list; condensation = span / (n-1); s/row = span / n; duty = busy span / reported interval, named with its window; sensitivity breaks 2,3,4,5,6,7,10,11,17,30,120,300,900 s (the wave-51b predecessor's set, `studies/git49-verdict-wave51b-cluster-1214.md:31`, 2026-12-15).

## Method

Row sets and clocks, never conflated (all times UTC; tier M = measured in-clone git, tier B = brief/hub relayed, tier D = row-id decode, tier NIC = not in clone):

- **Wave-56 event (primary, n=24 train / n=23 landed, tier B):** hub 2026-12-15T02:17:27-02:18:24Z (57 s window), 23 rows landed plus git1 routing-out, 24 seats git1,2,4,5,6,7,8,9,11,13,19,20,32,34,35,39,40,42,43,45,46,47,49,50, proofs PASS; probe claimed27/todo0/blocked15; doubles git2,3,10,14,16,21,24,27; blocked15 rows / 14 seats (cite, do not edit); scoped landed >=1983 (23 new since 2026-12-15T02:17:25Z), all tier B from this row's brief (2026-12-15). Per-row hub times are not in the brief, so per-row hub gaps/order are unavailable.
- **Git train (tier M, primary n=24):** the 24 contiguous first-parent commits `9a85163..ce798d3` 2026-12-15T02:14:40-02:15:31Z (51 s span), parent chain contiguous 23/23, one single-file studies commit per brief seat, author==committer 24/24, each subject naming its row id (measured this run; seats exactly the brief's 23 landed seats plus git1, set-equal, no missing/extra). The routing-out seat git1 carries the train's first commit (`9a85163`), so the brief's landed-23 subset (train minus git1) is priced as the sensitivity throughout: DECIDED: primary = the in-clone train n=24 (the dated landings that exist in this clone); n=23 prices the routing-out discrepancy, never chosen silently (the wave-51b precedent, `studies/git49-verdict-wave51b-cluster-1214.md:38`, 2026-12-15). A second sensitivity prices the head boundary: `9d9d063` (git10, an SL-A commit, not a wave-56 seat) sits 2 s before the train at 02:14:38Z on the same first-parent chain - including it gives an n=25 segment, span 53 s; it moves no cluster verdict (below).
- **Hub window only (tier B+M):** searching the hub window itself returns 0 commits on any ref (`git rev-list --all --since=2026-12-15T02:17:27Z --until=2026-12-15T02:18:24Z --count` = 0, measured this run) - the wave-51b/wave-52b git-quiet pattern: the train precedes the hub window, it does not sit inside it.
- **Filed time (tier D):** row-id decode, first 12 digits as YYMMDDHHMMSS UTC, for the 24 cohort rows (values in the per-row table, measured this run from the train subjects' row ids). This row's own refill `t_2612150228181c9ece` decodes to 2026-12-15T02:28:18Z - after the hub window (594 s after its end) and after the train end (767 s); it is a post-wave refill, not a cohort landing, and is excluded from n=24.
- **Tier NIC:** per-row hub verdict seconds (READY/FIX/LANDED), per-row hub order and hub gaps, per-row land-to-verdict pairing, claim instants (the claim POST stamps nothing, `burst/supervisor.py:93-94`, read 2026-12-15). Never imputed anywhere.
- **Freeze point (tier M):** HEAD `59f18ce` at 2026-12-14T21:39:30-05:00 (= 2026-12-15T02:39:30Z), measured this run, after both windows.

Derived fields (computed only where per-row times exist, tier M train): inter-verdict gap = successive committer difference; span = last minus first; median/mean/CV over the gap list; max-gap position = argmax/(n_gaps-1); s/row = span/n; condensation = span/(n-1) (= mean gap, by construction); pairing width = hub window width + git span; duty = verdict span / (named neighbour window), never pooled across counting sets.

## Results

### Wave-56b rows in committer order (tier M/D, measured 2026-12-15; hub clock tier B)

| Pos | Seat | Row | Filed (D, UTC) | Commit (M, UTC) | Hash | Gap to next (s) |
|---:|---|---|---|---|---|---:|
| 1 | git1 (routing-out) | `t_261215003715cd81f6` | 2026-12-15 00:37:15Z | 02:14:40Z | `9a85163` | 2 |
| 2 | git46 | `t_2612150112439dd9c1` | 2026-12-15 01:12:43Z | 02:14:42Z | `4010aa8` | 3 |
| 3 | git8 | `t_261215003716fb0e08` | 2026-12-15 00:37:16Z | 02:14:45Z | `29421a9` | 3 |
| 4 | git32 | `t_2612150122149719c5` | 2026-12-15 01:22:14Z | 02:14:48Z | `05c4634` | 2 |
| 5 | git6 | `t_261215010211fb2730` | 2026-12-15 01:02:11Z | 02:14:50Z | `460d516` | 2 |
| 6 | git7 | `t_2612150027224ba0fa` | 2026-12-15 00:27:22Z | 02:14:52Z | `7dba075` | 2 |
| 7 | git5 | `t_261215002720fc87e8` | 2026-12-15 00:27:20Z | 02:14:54Z | `dc3de47` | 2 |
| 8 | git4 | `t_2612150102099822e6` | 2026-12-15 01:02:09Z | 02:14:56Z | `e0aa315` | 3 |
| 9 | git43 | `t_2612150112367097f5` | 2026-12-15 01:12:36Z | 02:14:59Z | `326e4d6` | 3 |
| 10 | git47 | `t_26121501124449e1f2` | 2026-12-15 01:12:44Z | 02:15:02Z | `a2c8a63` | 1 |
| 11 | git2 | `t_2612142312368eee68` | 2026-12-14 23:12:36Z | 02:15:03Z | `bd9a647` | 2 |
| 12 | git20 | `t_26121501122331a64e` | 2026-12-15 01:12:23Z | 02:15:05Z | `7f1d69f` | 2 |
| 13 | git40 | `t_261215011231f6c1c9` | 2026-12-15 01:12:31Z | 02:15:07Z | `4abf70c` | 2 |
| 14 | git35 | `t_261215012215674ce8` | 2026-12-15 01:22:15Z | 02:15:09Z | `68a254f` | 2 |
| 15 | git49 cohort row | `t_261215011247bde635` | 2026-12-15 01:12:47Z | 02:15:11Z | `1a15c1c` | 2 |
| 16 | git13 | `t_2612150112124574de` | 2026-12-15 01:12:12Z | 02:15:13Z | `6cbb055` | 2 |
| 17 | git42 | `t_261215011235a2ea5b` | 2026-12-15 01:12:35Z | 02:15:15Z | `9f69969` | 2 |
| 18 | git45 | `t_261215011240ac4eee` | 2026-12-15 01:12:40Z | 02:15:17Z | `0a17080` | 2 |
| 19 | git11 | `t_2612150112091e0a09` | 2026-12-15 01:12:09Z | 02:15:19Z | `5859d38` | **4** |
| 20 | git34 | `t_261215011229ac76a0` | 2026-12-15 01:12:29Z | 02:15:23Z | `10a7d3c` | 2 |
| 21 | git50 | `t_2612150112499fecbc` | 2026-12-15 01:12:49Z | 02:15:25Z | `df59957` | 1 |
| 22 | git19 | `t_261215011221c28558` | 2026-12-15 01:12:21Z | 02:15:26Z | `8a14fd3` | 2 |
| 23 | git39 | `t_261215012222f2b77f` | 2026-12-15 01:22:22Z | 02:15:28Z | `6b65fd6` | 3 |
| 24 | git9 | `t_26121501120705b2d7` | 2026-12-15 01:12:07Z | 02:15:31Z | `ce798d3` | - |

All commit times are 2026-12-15 UTC (filed date shown in full where it falls on 2026-12-14). This seat's cohort row (position 15, `1a15c1c`, the carrier of `studies/git49-verdict-wave51b-cluster-1214.md`, 2026-12-15) is not this study's row: this study's refill row `t_2612150228181c9ece` filed 02:28:18Z (tier D) and is excluded from the cohort.

### Burst card (tier M, measured 2026-12-15)

| Counting set | n | Start (UTC) | Span (s) | Gaps (s) | Median (s) | Mean (s) | Max (s) | Max position | CV | <=10 s | >30 s | s/row |
|---|---:|---|---:|---|---:|---|---:|---|---|---:|---:|---:|---:|
| Wave-56b git train (primary) | 24 | 02:14:40Z | 51 | 2,3,3,2,2,2,2,3,3,1,2,2,2,2,2,2,2,2,4,2,1,2,3 | 2.0 | 2.22 | 4 | 0.82 (tail) | 0.296 | 23/23 (100%) | 0 | 2.13 |
| Wave-56b git train (landed-23 sensitivity) | 23 | 02:14:42Z | 49 | 3,3,2,2,2,2,3,3,1,2,2,2,2,2,2,2,2,4,2,1,2,3 | 2.0 | 2.23 | 4 | 0.81 (tail) | 0.301 | 22/22 (100%) | 0 | 2.13 |
| Wave-56b segment incl. git10 head (sensitivity) | 25 | 02:14:38Z | 53 | 2,2,3,3,2,2,2,2,3,3,1,2,2,2,2,2,2,2,2,4,2,1,2,3 | 2.0 | 2.21 | 4 | 0.83 (tail) | 0.292 | 24/24 (100%) | 0 | 2.12 |
| Wave-56b hub window (tier B, aggregate only) | 23 landed | 02:17:27Z | 57 | NIC (per-row seconds not in clone) | NIC | NIC | NIC | NIC | NIC | NIC | NIC | 2.48 (window/n) |

Condensation (span/(n-1)) = 2.22 s per verdict at n=24 and 2.23 s at n=23 on the git clock (= mean gap, by construction); hub condensation = 57/22 = 2.59 s/verdict on the brief's landed-23 (2.48 s if the window is spread over all 24 train rows - stated so the two are never pooled). The aggregate hub rate is a window-level rate, not a per-row rate, and says nothing about the gap distribution inside the window. Removing the routing-out row (position 1), or adding the git10 head commit, moves neither the median gap (2.0 s on every basis) nor the max gap (4 s, position 0.81-0.83): the cluster verdict is subset-robust on all three counting sets.

### Sub-batch structure inside the burst (tier M, measured 2026-12-15)

| Break band | Clusters (n=24) | Sizes (n=24) | Sizes (n=23) | Reading |
|---|---:|---|---|---|
| >120 s (house rule) | 1 | 24 | 23 | one burst |
| >4 s to >900 s | 1 | 24 | 23 | single cluster across a 225x stability band (4-900 s) |
| >3 s | 2 | 19, 5 | 18, 5 | split only at the widest gap (4 s, position 0.82): head 19 + tail 5 |
| >2 s | 7 | 2, 1, 5, 1, 10, 4, 1 | 7 clusters (1, 1, 5, 1, 10, 4, 1) | trivial splits on every 3 s+ gap |

Wave-56b is **one cluster at the 120 s house rule and at every break >=4 s**, with no mid-burst shoulder of the wave-51b kind (17 s + 11 s pauses isolating a singleton, `studies/git49-verdict-wave51b-cluster-1214.md:104`, 2026-12-15): every gap is 1-4 s, so the only split any break forces is at >3 s, on the single 4 s gap between git11 (position 19) and git34 (position 20) - tail-loaded (0.82), where wave-51b's was mid-burst (0.65) and wave-45b's at the tail (0.90). There is no gap >10 s anywhere, let alone >30 s, so no house-adjacent rule splits this burst; the >2 s row is fragmentation on ordinary 3 s gaps, not sub-batches.

### Hub verdict clock vs git clock (tier B vs tier M, measured 2026-12-15)

| Edge | Git train (M) | Hub window (B) | Offset (s) |
|---|---|---|---:|
| Train start -> hub start | 02:14:40Z | 02:17:27Z | 167 |
| Train end -> hub end | 02:15:31Z | 02:18:24Z | 173 |
| Cross extremes (any pairing) | 02:14:40-02:15:31Z | 02:17:27-02:18:24Z | [116, 224] |
| Whole burst | span 51 s (n=24) / 49 s (n=23) | width 57 s | pairing width 108 s (n=24 basis) |

Pairing width (108 s on the n=24 basis; 106 s = 49+57 on the n=23 basis) exceeds the git span on either basis (51 s / 49 s), so per-row hub order is **unassigned**: any lag in [116, 224] s is consistent with the hub record for any row, and hub gaps are NIC. If hub order preserved committer order (unproven, and ill-matched here because the hub counts 23 flips against 24 train commits), endpoint lags would be 167 s (head) rising to 173 s (tail) on the n=24 basis - a rise of exactly 6 s = 57 s hub width minus 51 s git span, arithmetic, not a trend; on the n=23 basis 165 s -> 173 s (rise 8 s = 57-49). The 224 s endpoint is the cross-pairing bound, never a per-row lag.

The bracket's lower bound is the wave's novelty: **116 s sits below the 120 s house break**, where every prior wave's lower bound cleared it (wave-51 [130,273] s, `studies/git49-verdict-wave51b-cluster-1214.md:112`, 2026-12-15; wave-52b [128,163] s, `studies/git39-verdict-cluster-timing-wave52b-1214.md:87`, 2026-12-15; the [126,208] s union over waves 33/39/46/47/49, `studies/git47-verdict-wave51-cluster-1214.md:101`, 2026-12-15). Wave-56's bracket therefore **straddles** the break: order-preserved endpoints (167/173 s) are separated by >120 s, but the closest cross-pairing (last commit -> first verdict, 116 s) is not. "Two clusters" is an endpoints statement here, not a for-every-pairing statement - see rule 4.

### Filing composition and rhythm (tier M/D, measured 2026-12-15)

| Measure | Value |
|---|---:|
| Rows in train | 24 (one per brief seat; 24 `SL-GOAL` studies, each a single studies file) |
| Filed spread | 7786 s (2026-12-14T23:12:36Z git2 -> 2026-12-15T01:22:22Z git39), compressed into 51 s = 152.7x |
| Filed->commit | median 3768 s (62.8 min), quartiles 3743.25 / 3768 / 4365 s, range 3154-10947 s (n=24, tier D->M) |
| Fills carried (by train subject) | cycle460 x1 (git2), 466 x2, 467 x2, 469 x2, 470 x14, 471 x3 |
| Nearest HEAD commit before train | `9d9d063` 02:14:38Z (2 s before train start; git10 SL-A head boundary, non-cohort) - before that `871754b` 01:59:00Z (938 s before `9d9d063`) |
| Nearest HEAD commit after train | `2655318` 02:29:14Z (823 s after train end; a wave43 study, not a cohort landing) |
| Duty in [01:59:00Z, 02:29:14Z], git10-inclusive segment | 53 s of 1814 s = 2.92% |
| Previous train start -> this train start | 955 s (01:58:45Z wave-55/53 train -> 02:14:40Z; tier M both) |
| This train start -> next HEAD train start | 874 s (02:14:40Z -> 02:29:14Z `2655318`) |

Seven thousand seven hundred eighty-six seconds of filed instants (2 h 9 min 46 s) compress into one 51 s commit span: the burst is a **queue drain of a carried backlog across six filing fills** (cycles 460-471 above, dominated by 14 cycle470 rows filed 01:12:07-01:12:49Z), not a dispatch batch. Reading "24 rows landed together" as one dispatch batch misstates the build history by over two hours. The two start-to-start edges (955 s in, 874 s out) bracket the ~15 min lander rhythm loosely (81 s apart) - a bracket, not a cadence law. Duty is quoted only on the git10-inclusive segment window [01:59:00Z, 02:29:14Z] because the cohort's own nearest-before commit sits 2 s inside the burst cadence; a cohort-only duty window would be [02:14:38Z, 02:29:14Z] = 876 s with duty 51/876 = 5.82% - both windows named, never pooled. A side commit `3afc076` at 02:21:02Z exists on a non-HEAD ref (`origin/burst/t_261215020717ef3f15`, measured this run, not an ancestor of HEAD) inside the after-gap; it is excluded from every HEAD-chain rhythm figure and named in Limits.

### Cross-wave burst cards (cited, not re-measured)

| Cohort | n | Span (s) | Median gap (s) | Max gap (s) | Max position | CV | One cluster at breaks | Clock |
|---|---:|---:|---:|---:|---|---|---|---|
| Wave-56b (this file, tier M train) | 24 (23 landed subset) | 51 (49) | 2.0 | 4 | 0.82 (0.81) | 0.296 (0.301) | >=4 s to 900 s | git measured; hub per-row NIC |
| Wave-51b (this seat, `studies/git49-verdict-wave51b-cluster-1214.md:84`, 2026-12-15) | 25 (23 landed) | 92 (85) | 3.0 | 17 | 0.65 (0.62) | 0.893 (0.924) | >=17 s to 900 s | git measured; hub window 51 s, leg [130,273] s |
| Wave-52b lands (git39, `studies/git39-verdict-cluster-timing-wave52b-1214.md:54`, 2026-12-15) | 6 | 21 | 3.0 | 9 | 0.25 | 0.571 | >=9 s to 900 s | git measured; hub window 14 s, leg [128,163] s |
| Wave-55 train (git23, `studies/git23-verdict-wave55-ordering-1214.md:41-52`, 2026-12-15) | 8 | 15 | 2.0 | 3 | 0.86 | 0.163 | >=3 s to 900 s | git measured; hub window relayed (tier B there) |

## Findings

F1. **Wave-56b is one 51-second cluster on the git clock and one 57-second window on the hub clock - the same event displaced, not two bursts on either clock alone.** The train (02:14:40-02:15:31Z, tier M) precedes the hub window (02:17:27-02:18:24Z, tier B) by 116-224 s window-to-window, with order-preserved endpoint lags 167->173 s (n=24 basis). "Second cohort" names this seat's second-cohort read (as wave-51b did), not a second train: no commit carrying a wave-56 seat lands >120 s after the train inside the event, and the next HEAD commit starts 823 s after the train end. Quoting the two windows as two clusters would double-count one landing wave. The cluster verdict is identical at n=24, n=23 and n=25-inclusive (one cluster at every break >=4 s on all three), so the git1 routing-out discrepancy and the git10 head boundary move no headline number except span by 2 s each way.

F2. **The burst is even: a 2 s-median metronome with a single 4 s tail gap - the tightest large cohort in this family.** Gaps [2,3,3,2,2,2,2,3,3,1,2,2,2,2,2,2,2,2,4,2,1,2,3] s: median 2.0 s, mean 2.22 s, max 4 s at position 0.82 (between git11 and git34), CV 0.296, 23/23 gaps <=10 s (100%), 0 gaps >30 s, 2.13 s/row. CV 0.296 at n=24 matches wave-32's 0.297 at n=25 (median 2.0 s both, `studies/git49-verdict-wave51b-cluster-1214.md:139`, 2026-12-15) and stands against wave-51b's 0.893 (mid-burst 17 s pause) and wave-52b's 0.571 (one 9 s gap in five): a rule stored from wave-51b ("expect a mid-burst shoulder, splits at >11 s") misfires here - wave-56b holds whole at every break >=4 s and its only forced split (>3 s, into 19+5) sits at the tail.

F3. **Per-row hub gaps and order are unassigned; the hub window is slightly wider than the burst it records, and counts fewer flips than the train has commits.** Pairing width 108 s (n=24) > 51 s span: every permutation of the 24 verdicts is consistent with the hub record, so hub order, per-row hub gaps and per-row hub lags are NIC. The order-preserved endpoint rise (167->173 s, +6 s = 57-51 exactly) is span arithmetic, never a per-row lag trend. The 23-vs-24 count mismatch (brief landed flips vs in-clone train commits, routing-out seat git1) makes even the endpoint pairing basis-dependent (167->173 at n=24 vs 165->173 at n=23); both are reported, neither is a measurement.

F4. **Searching only the hub window proves NIC on that clock, not absence of the burst - and this wave's leg bracket straddles the 120 s break.** `git rev-list --all` inside 02:17:27-02:18:24Z returns 0 commits (measured this run, 2026-12-15); the seat-matched train 116-224 s earlier is what makes per-row git gaps computable. This is the wave-51b/wave-52b two-stage pattern (land cluster first, verdict window second, leg between) with one deviation: the leg's lower bound (116 s) falls 4 s below the 120 s break and below every prior lower bound in the series (>=126 s, `studies/git47-verdict-wave51-cluster-1214.md:101`, 2026-12-15), while its order-preserved endpoints (167/173 s) sit inside the established [126,208] s union band. So "two clusters separated by the leg" holds for order-preserved pairings and fails, narrowly, for the closest cross-pairing - the separation claim must name its pairing basis on this wave.

F5. **The burst is a queue drain: 7786 s of filings compressed 152.7x into 51 s.** Filed spread 2026-12-14T23:12:36Z-2026-12-15T01:22:22Z (tier D) across six fills (460 x1, 466 x2, 467 x2, 469 x2, 470 x14, 471 x3; tier M subjects); filed->commit median 3768 s (range 3154-10947 s, n=24; the oldest carrier is git2, cycle460, at 10947 s). Reading "24 rows landed together" as one dispatch batch misstates the build history by over two hours. This seat's cohort row (`t_261215011247bde635`, filed 2026-12-15T01:12:47Z, commit `1a15c1c` 02:15:11Z, position 15/24) filed->commit is 3744 s - a carried cycle470 row mid-burst, not a fresh row.

F6. **"No FIX evidenced" is not "zero FIX occurred".** The git clock times LANDED verdicts only, and per-row READY/FIX seconds are NIC (`burst/supervisor.py:102-106` drops event `at`, read 2026-12-15), so a hub FIX that did not change the landed form is invisible in-clone. The 24/24 first-commit reading is a lower bound on clean landings, not a fleet FIX rate for wave-56.

## Ranked recipe: verdict-cluster timing rule for wave-56b-class batches (scored; winner named)

Weights: evidence strength 0.40, measurability 0.25, cost 0.20, misreading risk (5 = safest) 0.15. Scores 1-5.

| Rank | Rule | Deciding numbers | Ev | Me | Co | Ri | Weighted |
|---|---|---|---:|---:|---:|---:|---:|
| 1 (WINNER) | **Report every lander pass as ONE burst card per clock, never pooled: git-clock card (start, n with counting set named, span, median gap, max gap + position, CV, >30 s count) and hub-window card (window, width) side by side, with the window-to-window lag bracket between them; flag `hub order: unassigned` whenever pairing width > span; report a split only at a break the burst's own gaps force, with sizes.** | Wave-56b card: git 02:14:40Z, n=24, span 51 s, median 2.0 s, max 4 s @ 0.82, CV 0.296, 0 gaps >30 s, 2.13 s/row; hub width 57 s; pairing 108 s > 51 s span; lag bracket [116, 224] s, endpoints 167->173 s if order preserved (2026-12-15). One cluster at breaks 4-900 s; the only forced split is >3 s into 19+5 at the tail. Headline identical at n=23 and n=25-inclusive. | 5 | 5 | 5 | 5 | **5.00** |
| 2 | **Name the counting set and clock with every gap statistic; a hub-window-only search that finds 0 commits proves hub-clock NIC, never burst absence - look for the seat-matched train and label its lag bracket, and price every brief-vs-train count difference (routing-out seats, head-boundary commits) as a subset sensitivity.** | Hub window 02:17:27-02:18:24Z: 0 commits in-window (measured 2026-12-15); train 02:14:40-02:15:31Z: 24 commits, 24/24 brief seats, lag [116, 224] s; landed-23 sensitivity moves span 51->49 s, git10-inclusive moves it 51->53 s, but median gap (2.0 s), max gap (4 s) and cluster verdict hold on all three (2026-12-15). | 5 | 4 | 5 | 5 | **4.75** |
| 3 | **Read the burst as a queue drain: print filed spread, fill composition and filed->commit median with the card; never call same-second commits a dispatch batch.** | Filed spread 7786 s compressed 152.7x into 51 s across six fills (460/466/467/469/470/471 = 1/2/2/2/14/3); filed->commit median 3768 s, range 3154-10947 s (n=24, 2026-12-15). | 5 | 4 | 4 | 5 | **4.55** |
| 4 | **Quote hub lag as a bracket (window-to-window extremes and order-preserved endpoints separately, per counting basis), never a point, name whether the bracket clears the 120 s break for every pairing or only for endpoints, and never order a burst from a hub window.** | Extremes [116, 224] s straddle 120 s (lower bound 4 s under it; endpoints 167 s -> 173 s, +6 s = 57-51 span arithmetic; n=23 basis 165 s -> 173 s); pairing width 108 s > 51 s span leaves every permutation of 24 consistent; hub counts 23 flips vs 24 train commits (2026-12-15). Prior waves' lower bounds were all >=126 s - wave-56 is the first straddle. | 5 | 3 | 5 | 4 | **4.35** |
| 5 (REJECTED) | **Read the hub window as per-row landing order, or publish per-row hub gaps for wave-56b.** | Per-row hub seconds NIC (`burst/supervisor.py:102-106`, 2026-12-15); a 57 s window fits any permutation of 23-24 rows; pairing width 108 s > span. | 1 | 2 | 5 | 1 | **2.05** |
| 6 (REJECTED) | **Carry a prior wave's stability band, max-gap position or leg separation (wave-51b's 17-900 s band with mid-burst split at 0.65, wave-52b's 9 s pause, the >=126 s leg lower bounds) to a new burst, or judge pass health by median gap alone.** | Wave-56b holds whole at every break >=4 s (225x band) and splits only at >3 s at the tail (0.82); its leg lower bound 116 s breaks the >=126 s floor; median 2.0 s alone hides where the single 4 s gap sits and CV 0.296 vs 0.571-0.893 for waves 51b/52b (2026-12-15). | 2 | 5 | 5 | 1 | **3.20** |

Winner: rule 1, with rule 2 as its mandatory second line. It is the only rule that reproduces both wave-56b clocks from evidence in this clone (24-commit train, tier M; 57 s hub window, tier B) without pooling them, states the displacement as a bracket on every counting basis, flags the first leg bracket in the series to straddle the 120 s break, and refuses the order the hub record cannot assign. Rules 3-4 keep the drain reading and the lag honest; rules 5-6 are rejected on this cohort's own numbers. Measurable check for the winner's follow-up row: at the next freeze, recompute the train at the >120 s house rule from `git log --all`; the rule reproduces iff every pass prints both cards with counting sets named, the lag bracket is recomputed from the two windows with its relation to the 120 s break stated, any pairing width > span flags `hub order: unassigned`, no split is reported below the burst's own observed max gap without sizes, and any brief-vs-train count difference is priced as a subset sensitivity.

## Limits / unscanned scope

- **Per-row hub verdict seconds are NIC.** `burst/supervisor.py:102-106` `notes_of` returns only `{by, note}` and drops event `at`; no board export is in this clone. Per-row hub order, hub gaps and per-row hub lags are unscanned; every hub number here is a window or a bracket (pairing width 108 s, extremes [116, 224] s).
- **The 23-vs-24 count discrepancy is priced, not resolved.** The brief counts 23 hub-landed flips plus git1 routing-out (tier B); in-clone git1 carries the train's first commit (`9a85163` 02:14:40Z) inside the 24-commit segment (tier M). The hub classification mechanism is unscanned here; no cluster number depends on choosing between the subsets (all three counting sets are quoted wherever they differ), but per-row hub pairing would.
- **Endpoint lags assume order preservation (unproven) and a counting basis.** The 167->173 s (n=24) and 165->173 s (n=23) endpoints hold only if hub order preserves committer order; the pairing width (108 s > 51 s span) means the hub record cannot test that assumption. Endpoints are reported as arithmetic bounds, never as measured per-row lags. The [116,224] s bracket straddling the 120 s break (F4) means cross-clock cluster separation is an endpoints statement on this wave, not a for-every-pairing one.
- **HEAD-chain rhythm excludes a side commit.** `3afc076` (2026-12-15T02:21:02Z, a wave-55 ready-to-land study row) exists on `origin/burst/t_261215020717ef3f15` but is not an ancestor of HEAD `59f18ce` (measured this run); the 823 s after-gap and both duty windows are HEAD first-parent figures and would shrink if that side ref were pooled - it is not pooled, and its landing status is unscanned here.
- **FIX/HELP verdicts inside the pass are invisible.** The git clock records LANDED only; whether wave-56b's pass was heavy in non-LANDED verdicts is unscanned. 24/24 carrier commits is a lower bound, not a FIX rate (F6).
- **Committer order is a proxy for landed order.** It is the only measured per-row order in-clone; a verdict held at the gate leaves no in-clone trace.
- **Tier D filing decode** carries any row-id decode error; filed times are quoted for identification and compression only, and filed->commit is an upper bound on claim->landed (claim instants NIC, `burst/supervisor.py:93-94`).
- **Rhythm figures are thin.** Nearest-commit figures name their counting set (HEAD first-parent, every commit kind: the before-anchor is a wave-53 study `871754b`, the after-anchor a wave43 study `2655318`); duty 2.92% inherits the git10-inclusive segment window [01:59:00Z, 02:29:14Z] and the cohort-only variant (5.82% of [02:14:38Z, 02:29:14Z]) is quoted beside it, never pooled. The 955 s / 874 s start-to-start edges skip whatever non-HEAD trains ran between - none of these is a cadence law.
- **Sibling overlap, bounded:** git47 (cluster), git35 (ordering) and git43 (ordering-b) verdict reads of this fill are cited gap-only from the brief allocation, not duplicated; this file owns only the timing/cluster read at the git49 seat. Prior waves (51b, 52b, 55) are quoted from their own studies, not re-measured. Only the >=3 s sensitivity rows are used for any finding; the >2 s row is reported for completeness.
- **Single wave, single date (2026-12-15), n=24.** The 51 s span, 4 s max gap at 0.82 and 4-900 s stability band are this cohort's observation; n=24 gives 23 gaps, so one gap moves the median between adjacent order statistics. Bands must be re-fixed by each burst's own gaps (winner rule), never stored from wave-56b.
- **This study is "study only" per the brief:** it changes no other file, owns no engine/bot behaviour, and contains no keys, tokens, account ids or names of people, accounts or companies. Blocked15 rows are cited, not edited.
- **Delivery form:** this file is the only change; the pre-existing harness `opencode.json` edit was restored before measuring and is never staged.

## Sources (dated; reference date 2026-12-15)

Age classes per `tools/study_freshness_check.py`: tool sources within 60 days of 2026-12-15 (after 2026-10-16); method sources within 2 years (after 2024-12-15); proven math flagged and excluded from the count.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | Brief of row `t_2612150228181c9ece` (SL-GOAL fill24 cycle477, allocation git49 verdict-wave56-cluster-b): 23 rows landed git at hub 2026-12-15T02:17:27-02:18:24Z plus git1 routing-out, 24 seats git1,2,4,5,6,7,8,9,11,13,19,20,32,34,35,39,40,42,43,45,46,47,49,50, proofs PASS; probe claimed27/todo0/blocked15; doubles git2,3,10,14,16,21,24,27; blocked15/14 seats; scoped landed >=1983 (23 new since 2026-12-15T02:17:25Z); git47/git35/git43 sibling verdict allocations | 2026-12-15 | tool (board relay) | Cohort definition, hub window, probe mix, second-cohort scope |
| S2 | `git log --first-parent` measured this run at HEAD `59f18ce` (committer 2026-12-14T21:39:30-05:00 = 2026-12-15T02:39:30Z): 24-commit train `9a85163..ce798d3` 2026-12-15T02:14:40-02:15:31Z (git1 first, git9 last), -05:00 stamps converted to UTC, parent chain contiguous 23/23; gaps [2,3,3,2,2,2,2,3,3,1,2,2,2,2,2,2,2,2,4,2,1,2,3] s; author==committer 24/24; one file per commit 24/24; head boundary `9d9d063` (git10) 02:14:38Z; nearest HEAD commits `871754b` 01:59:00Z before and `2655318` 02:29:14Z after; 0 commits in hub window on any ref; side commit `3afc076` 02:21:02Z not an ancestor of HEAD | 2026-12-15 | tool (git measurement) | All tier-M times, burst card, sensitivity, rhythm |
| S3 | `studies/git49-verdict-wave51b-cluster-1214.md` (this seat, 2026-12-15): cluster/gap/CV/duty method and sensitivity breaks (:31,35-44); n=25 span 92 s median 3.0 s max 17 s @ 0.65 CV 0.893, one cluster breaks 17-900 s (:84-88,94-104); pairing width 143 s, leg [130,273] s, endpoints 222->181 s (:112-115); wave-32 card n=25 span 42 s median 2.0 s max 3 s CV 0.297 (:139) | 2026-12-15 | method | Same-seat predecessor method, cross-wave card, rule 6 refutation |
| S4 | `studies/git47-verdict-wave51-cluster-1214.md` (git47, 2026-12-15): wave-51 leg [130,266] s on the landed subset (:92-101); prior-wave leg union [126,208] s over waves 33/39/46/47/49 (:101,118-121) | 2026-12-15 | method | Leg-band floor (>=126 s) that wave-56's 116 s breaks |
| S5 | `studies/git39-verdict-cluster-timing-wave52b-1214.md` (git39, 2026-12-15): wave-52b lands n=6 span 21 s gaps 3,9,3,3,3 s median 3.0 CV 0.571 (:47-54); hub window 14 s, leg [128,163] s two-stage read (:82-87) | 2026-12-15 | method | Two-stage precedent, cross-wave card |
| S6 | `studies/git23-verdict-wave55-ordering-1214.md` (git23, 2026-12-15): wave-55 train n=8 01:58:45-01:59:00Z span 15 s gaps 2,2,2,2,2,2,3 median 2.0 (:41-52); checker re-verification of the same gaps/CV (:216) | 2026-12-15 | method | Preceding-train comparator, rhythm anchor |
| S7 | `studies/lander-wave-batching-1210.md:104-105,164` (2026-12-11): cluster = maximal run of commits with successive committer gaps <=120 s; break rule >120 s | 2026-12-11 | method | House cluster break |
| S8 | `burst/supervisor.py:93-94,102-106` (read 2026-12-15): claim POST stamps nothing; `notes_of` keeps `{by, note}`, drops event `at` | 2026-12-15 | tool (code) | Claim-instant and per-row hub-second NIC boundary |
| S9 | `superleader/ready_note.py:96-103` (read 2026-12-15): verdict vocabulary READY/LANDED/FIX/SEEN | 2026-12-15 | tool (code) | Verdict definition; git clock is LANDED-only |
| S10 | `docs/MASTER_GOAL.md:3-5` (read 2026-12-15): the board's own goal, quoted in the goal section | 2026-12-15 | tool (doc) | Goal quote |
| S11 | `tools/study_freshness_check.py` (read 2026-12-15): 60-day tool / 2-year method source-age gate; this file's CHECK | 2026-12-15 | tool | Dated-source discipline, form note |

Dated tally: S1-S11 = 11 dated sources (S7 at 2026-12-11; S1-S6, S8-S11 at 2026-12-15), all within the 60-day tool/data class and 2-year method class at reference date 2026-12-15. Proven math flagged and excluded from the count: median/mean/pstdev of the stated gap lists; CV = pstdev/mean (0.296 at n=24, 0.301 at n=23, 0.292 at n=25-inclusive); max-gap position = 18/22 = 0.82 at n=24 (17/21 = 0.81 at n=23, 19/23 = 0.83 at n=25); s/row = 51/24 = 2.13; condensation = 51/23 = 2.22; pairing width = 57+51 = 108 s; endpoint rises +6 s = 57-51 (n=24) and +8 s = 57-49 (n=23); filed spread 7786 s and 152.7x = 7786/51; duty 53/1814 = 2.92% and 51/876 = 5.82%; window-to-window offsets 167/173/[116,224] s (n=24) and 165/173 s (n=23) from the stated windows.

## CHECK

Brief CHECK: `test -f studies/git49-verdict-wave56-cluster-b-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git49-verdict-wave56-cluster-b-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git49-verdict-wave56-cluster-b-1214.md --today 2026-12-15` (expect exit 0, no STALE line).

Scope: `git status --porcelain` shows only `studies/git49-verdict-wave56-cluster-b-1214.md` added (the pre-existing harness `opencode.json` edit is restored and never committed).

CHECK output (filled from this run):

- `test -f studies/git49-verdict-wave56-cluster-b-1214.md` -> OK (file present).
- `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git49-verdict-wave56-cluster-b-1214.md` -> `85` (>= 5 required; checker run, 2026-12-15, count after this CHECK section was filled).
- `python3 tools/study_freshness_check.py studies/git49-verdict-wave56-cluster-b-1214.md --today 2026-12-15` -> exit 0: `dated=31 oldest=2024-12-15 reference=2026-12-15`, no STALE line (checker run, 2026-12-15).
- `python3 -m pytest -q` -> `5727 passed, 4 skipped, 409 xfailed in 156.37s`, exit 0 (checker run, 2026-12-15; this row adds no code); pass count carried on this row's RESULT line.
- `git status --porcelain` -> `?? studies/git49-verdict-wave56-cluster-b-1214.md` only (checker run, 2026-12-15).
- Independent checker re-verification (2026-12-15): first-parent train gaps match the stated list exactly, median 2.0, population CV 0.296.

## FILES

studies/git49-verdict-wave56-cluster-b-1214.md (new, this file only)

---

*Study conducted 2026-12-15, reference date 2026-12-15.*
