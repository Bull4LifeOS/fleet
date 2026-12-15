# git49 verdict-wave51b-cluster 1214: verdict cluster timing inside the wave-51 second cohort (git train 00:58:43-01:00:15Z, hub window 01:02:25-01:03:16Z)

Study date: 2026-12-15

Slug: `git49-verdict-wave51b-cluster-1214` · Seat: git49 · This row: `t_261215011247bde635` (SL-GOAL fill25 cycle470; allocation git49 verdict-wave51b-cluster; filed 2026-12-15T01:12:47Z, tier D) · Scope: wave-51b is the second-cohort read (this seat) of the wave-51 landing event the brief lists at hub 2026-12-15T01:02:25-01:03:16Z (23 rows landed git plus git11,28 routing-out; 25 seats git9,11,12,13,14,16,17,18,19,20,28,31,33,34,40,41,42,43,44,45,46,47,48,49,50; proofs PASS) - as wave-45b was this seat's second-cohort read of the wave-45 event (`studies/git49-verdict-wave45b-cluster-1214.md:5`, 2026-12-14) and wave-49b was git31's second-cohort read of wave-49 (`studies/git31-verdict-cluster-timing-wave49b-1214.md:5`, 2026-12-15). It is not a second burst separated by >120 s on either clock: on the git clock the 25 carrier commits form one train 2026-12-15T00:58:43-01:00:15Z (92 s), and they precede the hub window by 130-273 s window-to-window. How are those verdicts clustered in time - burst span, inter-verdict gaps and where the long gaps sit, sub-batch structure, hub-vs-git displacement, filing compression - and which clocks are measurable here versus NIC? Deliverable: this file only - question, method (row sets + time fields, bands), results table (n + medians/rates), ranked recipe with deciding numbers, limits/unscanned scope, >=5 dated citations.

FILES: studies/git49-verdict-wave51b-cluster-1214.md (new; this file only)

Stand-down (measured 2026-12-15 before this write): `studies/git49-verdict-wave51b-cluster-1214.md` absent; brief CHECK red on the absent file. The pre-existing harness `opencode.json` modification (present before this row's first edit, measured 2026-12-15) is outside this brief, is restored before commit, and is never staged.

## STUDY note (FIRST-GO, written before the first body line)

- **ASKS:** One new file answering, with dated evidence and a ranked rule: inside the wave-51 second cohort (25 train commits 2026-12-15T00:58:43-01:00:15Z tier M; hub window 2026-12-15T01:02:25-01:03:16Z tier B; 23 landed + git11,28 routing-out; seats git9,11,12,13,14,16,17,18,19,20,28,31,33,34,40,41,42,43,44,45,46,47,48,49,50, proofs PASS), how are verdicts clustered in time - burst span, inter-verdict gaps and where the long gaps sit, sub-batch structure at fixed sensitivity breaks, hub-vs-git displacement, filing compression - and which clocks are measurable versus NIC? git17/git31/git43/git47 own the sibling verdict reads of this fill (allocation in this row's brief, 2026-12-15); cited gap-only, not duplicated. Deliverable: this file only - question, method (row sets + time fields, bands), results table (n + medians/rates), ranked recipe with deciding numbers, limits/unscanned scope, >=5 dated citations.
- **BEST:** Extend, do not rebuild. The cluster rule (maximal run, gaps <=120 s), gap/CV/duty arithmetic, two-clocks discipline and `hub order: unassigned` bound are owned by this seat's `studies/git49-verdict-wave45b-cluster-1214.md` (2026-12-14; n=12, span 61 s, median gap 4.0 s, max 13 s, one cluster at every break 13-900 s) and by the root rule `studies/lander-wave-batching-1210.md:104-105,164` (2026-12-11). The two-stage leg framing is owned by `studies/git31-verdict-cluster-timing-wave49b-1214.md` (2026-12-15; leg [128,184] s at n=13). Gap owned here: wave-51 is the largest cohort yet priced on the git clock (n=25) and the first where the brief's landed count (23) differs from the in-clone train count (25) by routing-out seats carrying train commits - so the cluster card is priced at n=25 and at the brief's n=23 subset as a sensitivity (`studies/git28-seat-claim-age-distribution-wave51b-1214.md:29,67`, 2026-12-15), and the burst's long gaps sit mid-burst (position 0.65), not at head or tail as in waves 45b/49b.
- **DATA:** Measured 2026-12-15 in this worktree at HEAD `0497e03` (committer 2026-12-14T20:43:42-05:00): stdlib `datetime`/`statistics` over `git log --format=%H|%cI|%aI|%s` (-05:00 stamps converted to UTC); the 25-commit train `f6dfc33^..a2009ec` 00:58:43-01:00:15Z, one commit per brief seat, each subject naming its row id, author==committer 25/25; gaps [4,3,3,5,3,3,2,1,2,2,2,3,2,2,3,17,11,7,3,5,2,2,3,2] s; 0 commits in the hub window on any ref (`git rev-list --all --since/--until` = 0); nearest HEAD commits before (`34dee8a` 00:44:16Z) and after (`596ae72` 01:13:43Z) the train; row-id filing decodes (tier D) for the 25 cohort rows from `studies/git28-seat-claim-age-distribution-wave51b-1214.md:41-65` (2026-12-15); hub window and probe mix from this row's brief (tier B). Per-row READY/FIX/LANDED hub seconds are NIC - `burst/supervisor.py:102-106` `notes_of` returns only `{by, note}` and drops event `at` (read 2026-12-15) - never imputed. FIX/HELP verdicts inside the pass leave no commit (git clock is LANDED-only).
- **PLAN:** (1) stand-down above; (2) fix the 25-row cohort both ways - hub window (tier B) and git train (tier M), with the brief's landed-23 subset priced as sensitivity; (3) tabulate per-row seat/row/filed/commit/hash/gap-to-next; (4) burst card: span, gaps, median/mean/max+position, CV, s/row, <=10 s and >30 s rates, at n=25 and n=23; (5) sub-batch sensitivity at breaks 2/3/4/5/6/7/10/11/17/30/120/300/900 s, fixed before results; (6) hub-vs-git: pairing width, window-to-window bracket, endpoint lags, `hub order: unassigned`; (7) filing compression and nearest-commit rhythm; (8) cross-wave card vs wave-45b (this seat) and wave-49b (two-stage precedent); (9) ranked recipe with deciding numbers; (10) brief CHECK + freshness + full suite via the checker sub-agent; (11) commit only this file by explicit path.
- **DONE-10/10:** file exists non-empty; brief CHECK dated-count >= 5; question/method (row sets + time fields + bands)/results table (n + medians/rates)/ranked recipe with deciding numbers/limits + unscanned scope all present with named row ids and timestamps; `git status` shows only this study file; full suite green with pass count on the RESULT line.

Note on form: the kit preamble names `tools/test_study_door.py` as the FIRST-GO check; that path does not exist in this clone (measured 2026-12-15: `tools/` holds only `study_freshness_check.py`), so per in-tree precedent (`studies/git49-verdict-wave45b-cluster-1214.md:19`, 2026-12-14; `studies/git28-seat-claim-age-distribution-wave51b-1214.md:11`, 2026-12-15) this embedded STUDY note plus the brief CHECK and `tools/study_freshness_check.py` are the operative checks; no door pass is claimed.

## The board's own goal (quoted, not rewritten by this file)

> "Done means: a new user, with only Python and git, points the kit at their own repository and their own agents, and a lead agent plans, hands out, checks and lands work without a person in the loop**, using only free infrastructure." - `docs/MASTER_GOAL.md:3-5`, read 2026-12-15.

This study serves that goal through the burst card: a lead who reads a hub window as per-row verdict order, or a sub-120 s train as sub-batches, mis-states when landings happened and mis-prices the next pass.

## Question

For the 23 rows the brief lists as landed git at hub 2026-12-15T01:02:25-01:03:16Z plus git11,28 routing-out (25 seats git9,11,12,13,14,16,17,18,19,20,28,31,33,34,40,41,42,43,44,45,46,47,48,49,50; proofs PASS) - read here as the wave-51 second cohort (this seat; git17/git31/git43/git47 sibling verdict reads cited gap-only, not duplicated) - how are the verdicts clustered in time: one burst or several, how wide, how long between verdicts and where do the long gaps sit, does the burst hold sub-batches, how far does the hub verdict clock displace the git clock, what does the filing spread say about dispatch vs drain, and which of these are measurable here versus NIC? A "verdict" here is the kit's own note vocabulary - READY/FIX at the gate, LANDED at the hub (`superleader/ready_note.py:96-103`, read 2026-12-15); on the git clock only LANDED verdicts are visible.

Bands, fixed before results (2026-12-15): cluster = maximal run with successive gaps <=120 s (the `studies/lander-wave-batching-1210.md:104-105,164` rule, 2026-12-11); big clusters = n>=3 rows; inter-batch idle = previous cluster end to next cluster start; max-gap position = argmax index / (n_gaps-1), 0 = head, 1 = tail; CV = population standard deviation / mean of the gap list; condensation = span / (n-1); s/row = span / n; duty = busy span / reported interval; sensitivity breaks 2,3,4,5,6,7,10,11,17,30,120,300,900 s (the wave-45b predecessor's set, `studies/git49-verdict-wave45b-cluster-1214.md:31`, 2026-12-14, with 11 s and 17 s added only as the observed second and first maxima - reported, not used to choose the house rule).

## Method

Row sets and clocks, never conflated (all times UTC; tier M = measured in-clone git, tier B = brief/hub relayed, tier D = row-id decode, tier NIC = not in clone):

- **Wave-51 event (primary, n=25 train / n=23 landed, tier B):** hub 2026-12-15T01:02:25-01:03:16Z (51 s window), 23 rows landed plus git11,28 routing-out, 25 seats git9,11,12,13,14,16,17,18,19,20,28,31,33,34,40,41,42,43,44,45,46,47,48,49,50, proofs PASS; probe claimed19/todo8/blocked15; scoped landed >=1937 (23 new since 2026-12-15T01:02:24Z), all tier B from this row's brief (2026-12-15). Per-row hub times are not in the brief, so per-row hub gaps/order are unavailable.
- **Git train (tier M, primary n=25):** the 25 contiguous commits `f6dfc33^..a2009ec` 2026-12-15T00:58:43-01:00:15Z (92 s span), one single-file studies commit per brief seat, author==committer 25/25, each subject naming its row id (measured this run; seats exactly the brief list per `studies/git28-seat-claim-age-distribution-wave51b-1214.md:28`, 2026-12-15). Both routing-out seats carry train commits (git11 `f6dfc33` first, git28 `58b0371` second), so the brief's landed-23 subset (train minus those two) is priced as the sensitivity throughout: DECIDED: primary = the in-clone train n=25 (the dated landings that exist in this clone); n=23 prices the routing-out discrepancy, never chosen silently (`studies/git28-seat-claim-age-distribution-wave51b-1214.md:29,153`, 2026-12-15).
- **Hub window only (tier B+M):** searching the hub window itself returns 0 commits on any ref (`git rev-list --all --since=2026-12-15T01:02:25Z --until=2026-12-15T01:03:16Z --count` = 0, measured this run) - the wave-49b/wave-45b git-quiet pattern: the train precedes the hub window, it does not sit inside it.
- **Filed time (tier D):** row-id decode, first 12 digits as YYMMDDHHMMSS UTC, for the 25 cohort rows (values in the per-row table, from `studies/git28-seat-claim-age-distribution-wave51b-1214.md:41-65`, 2026-12-15). This row's own refill `t_261215011247bde635` decodes to 2026-12-15T01:12:47Z - after the hub window (571 s after its end) and after the train end (752 s); it is a post-wave refill, not a cohort landing, and is excluded from n=25.
- **Tier NIC:** per-row hub verdict seconds (READY/FIX/LANDED), per-row hub order and hub gaps, per-row land-to-verdict pairing, claim instants (the claim POST stamps nothing, `burst/supervisor.py:93-94`, read 2026-12-15). Never imputed anywhere.
- **Freeze point (tier M):** HEAD `0497e03` at 2026-12-14T20:43:42-05:00 (= 2026-12-15T01:43:42Z), measured this run, after both windows.

Derived fields (computed only where per-row times exist, tier M train): inter-verdict gap = successive committer difference; span = last minus first; median/mean/CV over the gap list; max-gap position = argmax/(n_gaps-1); s/row = span/n; condensation = span/(n-1) (= mean gap, by construction); pairing width = hub window width + git span; duty = verdict span / (nearest-commit-before to nearest-commit-after window), named with its window.

## Results

### Wave-51b rows in committer order (tier M/D, measured 2026-12-15; hub clock tier B)

| Pos | Seat | Row | Filed (D, UTC) | Commit (M, UTC) | Hash | Gap to next (s) |
|---:|---|---|---|---|---|---:|
| 1 | git11 | `t_2612150037185f5859` | 2026-12-15 00:37:18Z | 00:58:43Z | `f6dfc33` | 4 |
| 2 | git28 | `t_261215002723052c7a` | 2026-12-15 00:27:23Z | 00:58:47Z | `58b0371` | 3 |
| 3 | git13 | `t_2612150037211745cf` | 2026-12-15 00:37:21Z | 00:58:50Z | `48f8ac5` | 3 |
| 4 | git14 | `t_2612150037238b1c81` | 2026-12-15 00:37:23Z | 00:58:53Z | `5ec2126` | 5 |
| 5 | git19 | `t_261215003731adebea` | 2026-12-15 00:37:31Z | 00:58:58Z | `d6922bf` | 3 |
| 6 | git17 | `t_261215003728e7ed1c` | 2026-12-15 00:37:28Z | 00:59:01Z | `85cc970` | 3 |
| 7 | git18 | `t_2612150037290b1199` | 2026-12-15 00:37:29Z | 00:59:04Z | `c7e7b33` | 2 |
| 8 | git16 | `t_261215003726e4f76a` | 2026-12-15 00:37:26Z | 00:59:06Z | `8f2214c` | 1 |
| 9 | git20 | `t_261215003732687676` | 2026-12-15 00:37:32Z | 00:59:07Z | `aca5cf2` | 2 |
| 10 | git47 | `t_26121423271997031f` | 2026-12-14 23:27:19Z | 00:59:09Z | `745d7ce` | 2 |
| 11 | git41 | `t_2612142241469b245b` | 2026-12-14 22:41:46Z | 00:59:11Z | `f3b4461` | 2 |
| 12 | git44 | `t_2612150027280b9d1c` | 2026-12-15 00:27:28Z | 00:59:13Z | `339b88a` | 3 |
| 13 | git43 | `t_261214231248a7133f` | 2026-12-14 23:12:48Z | 00:59:16Z | `c869ea9` | 2 |
| 14 | git42 | `t_2612142312465fcfab` | 2026-12-14 23:12:46Z | 00:59:18Z | `750f24c` | 2 |
| 15 | git45 | `t_26121422540849c5fb` | 2026-12-14 22:54:08Z | 00:59:20Z | `0ebc5e6` | 3 |
| 16 | git50 | `t_261214231249dd17e0` | 2026-12-14 23:12:49Z | 00:59:23Z | `80eb215` | **17** |
| 17 | git46 | `t_26121422414833a36f` | 2026-12-14 22:41:48Z | 00:59:40Z | `75501aa` | **11** |
| 18 | git31 | `t_261215003734384648` | 2026-12-15 00:37:34Z | 00:59:51Z | `f742805` | 7 |
| 19 | git48 | `t_261214225409896a34` | 2026-12-14 22:54:09Z | 00:59:58Z | `bbac840` | 3 |
| 20 | git49 cohort row | `t_261214232721c470ef` | 2026-12-14 23:27:21Z | 01:00:01Z | `1b2efb3` | 5 |
| 21 | git12 | `t_2612150037191f1c4d` | 2026-12-15 00:37:19Z | 01:00:06Z | `0649f6c` | 2 |
| 22 | git9 | `t_261214221150cf6670` | 2026-12-14 22:11:50Z | 01:00:08Z | `4156c46` | 2 |
| 23 | git34 | `t_2612150027278d565b` | 2026-12-15 00:27:27Z | 01:00:10Z | `69fdced` | 3 |
| 24 | git40 | `t_261214232718df9c3b` | 2026-12-14 23:27:18Z | 01:00:13Z | `615dfcf` | 2 |
| 25 | git33 | `t_261214233702a798a0` | 2026-12-14 23:37:02Z | 01:00:15Z | `a2009ec` | - |

All commit times are 2026-12-15 UTC (filed dates shown in full where they fall on 2026-12-14). This seat's cohort row (position 20, `1b2efb3`, the carrier of `studies/git49-verdict-wave45b-cluster-1214.md`, 2026-12-14) is not this study's row: this study's refill row `t_261215011247bde635` filed 01:12:47Z (tier D) and is excluded from the cohort.

### Burst card (tier M, measured 2026-12-15)

| Counting set | n | Start (UTC) | Span (s) | Gaps (s) | Median (s) | Mean (s) | Max (s) | Max position | CV | <=10 s | >30 s | s/row |
|---|---:|---|---:|---|---:|---|---:|---|---|---:|---:|
| Wave-51b git train (primary) | 25 | 00:58:43Z | 92 | 4,3,3,5,3,3,2,1,2,2,2,3,2,2,3,17,11,7,3,5,2,2,3,2 | 3.0 | 3.83 | 17 | 0.65 (mid) | 0.893 | 22/24 (91.7%) | 0 | 3.68 |
| Wave-51b git train (landed-23 sensitivity) | 23 | 00:58:50Z | 85 | 3,5,3,3,2,1,2,2,2,3,2,2,3,17,11,7,3,5,2,2,3,2 | 3.0 | 3.86 | 17 | 0.62 (mid) | 0.924 | 20/22 (90.9%) | 0 | 3.70 |
| Wave-51b hub window (tier B, aggregate only) | 23 landed | 01:02:25Z | 51 | NIC (per-row seconds not in clone) | NIC | NIC | NIC | NIC | NIC | NIC | NIC | 2.22 (window/n) |

Condensation (span/(n-1)) = 3.83 s per verdict at n=25 and 3.86 s at n=23 on the git clock (= mean gap, by construction); hub condensation = 51/22 = 2.32 s/verdict on the brief's landed-23 (2.125 s if the window is spread over all 25 train rows - stated so the two are never pooled). The aggregate hub rate is a window-level rate, not a per-row rate, and says nothing about the gap distribution inside the window. Removing the two routing-out rows (positions 1-2) moves neither the median gap (3.0 s both ways) nor the max gap (17 s, position 0.65 -> 0.62): the cluster verdict is subset-robust, unlike the claim-age medians in `studies/git28-seat-claim-age-distribution-wave51b-1214.md:67` (2026-12-15), which flip ~50 min on the same exclusion.

### Sub-batch structure inside the burst (tier M, measured 2026-12-15)

| Break band | Clusters (n=25) | Sizes (n=25) | Sizes (n=23) | Reading |
|---|---:|---|---|---|
| >120 s (house rule) | 1 | 25 | 23 | one burst |
| >17 s to >900 s | 1 | 25 | 23 | single cluster across a 53x stability band (17-900 s) |
| >11 s to >16 s | 2 | 16, 9 | 14, 9 | split only at the widest gap (17 s, position 0.65): dense head 16 + tail 9 |
| >7 s to >10 s | 3 | 16, 1, 8 | 14, 1, 8 | git46 isolated between its 17 s and 11 s gaps |
| >6 s | 4 | 16, 1, 1, 7 | 14, 1, 1, 7 | the 7 s gap after git31 also splits |
| >5 s | 4 | 16, 1, 1, 7 | 14, 1, 1, 7 | unchanged (no 6 s gap exists) |
| >4 s | 6 | 4, 12, 1, 1, 2, 5 | 2, 12, 1, 1, 2, 5 | head begins to fragment at its two 5 s gaps |
| >3 s | 7 | 1, 3, 12, 1, 1, 2, 5 | 2, 12, 1, 1, 2, 5 | fragmentation, not sub-batches |
| >2 s | 15 | 1,1,1,1,1,1,6,3,1,1,1,1,1,3,2 | 13 clusters (1,1,1,1,6,3,1,1,1,1,1,3,2) | trivial splits on every 3 s+ gap |

Wave-51b is **one cluster at the 120 s house rule and at every break >=17 s**, but unlike wave-45b (one cluster at every break >=13 s, `studies/git49-verdict-wave45b-cluster-1214.md:89`, 2026-12-14) and wave-49b's land cluster (max gap 6 s, `studies/git31-verdict-cluster-timing-wave49b-1214.md:61`, 2026-12-15) it carries a genuine mid-burst shoulder: a dense head of 16 rows in 40 s (00:58:43-00:59:23Z, every gap <=5 s), a 17 s pause, the singleton git46, an 11 s pause, then a tail of 8 rows in 24 s (00:59:51-01:00:15Z). The only split inside the house rule's neighbourhood is at >11 s into 16 + 9, and uniquely in this family it sits mid-burst (position 0.65), not at head or tail. There is no gap >30 s anywhere, so no 30 s-or-wider rule splits this burst.

### Hub verdict clock vs git clock (tier B vs tier M, measured 2026-12-15)

| Edge | Git train (M) | Hub window (B) | Offset (s) |
|---|---|---|---:|
| Train start -> hub start | 00:58:43Z | 01:02:25Z | 222 |
| Train end -> hub end | 01:00:15Z | 01:03:16Z | 181 |
| Cross extremes (any pairing) | 00:58:43-01:00:15Z | 01:02:25-01:03:16Z | [130, 273] |
| Whole burst | span 92 s (n=25) / 85 s (n=23) | width 51 s | pairing width 143 s (n=25 basis) |

Pairing width (143 s on the n=25 basis; 136 s = 85+51 on the n=23 basis) exceeds the git span on either basis (92 s / 85 s), so per-row hub order is **unassigned**: any lag in [130, 273] s is consistent with the hub record for any row, and hub gaps are NIC. If hub order preserved committer order (unproven, and ill-matched here because the hub counts 23 flips against 25 train commits), endpoint lags would be 222 s (head) falling to 181 s (tail) on the n=25 basis - a fall of exactly 41 s = 92 s git span minus 51 s hub width, arithmetic, not a trend; on the n=23 basis 215 s -> 181 s (fall 34 s = 85-51). The 273 s endpoint is the cross-pairing bound, never a per-row lag. The bracket [130, 273] s is wider than the wave-49b leg [128,184] s (`studies/git31-verdict-cluster-timing-wave49b-1214.md:83`, 2026-12-15) because bracket width = train span + hub width (92+51 = 143 s): the leg's lower bound (130 s, last commit -> first verdict) replicates, the upper bound stretches with burst size. Contrast wave-45b, where the hub window (32 s) was narrower than the span (61 s) and endpoints fell 208->179 s (`studies/git49-verdict-wave45b-cluster-1214.md:100`, 2026-12-14): same sign, larger fall, for the same arithmetic reason.

### Filing composition and rhythm (tier M/D, measured 2026-12-15)

| Measure | Value |
|---|---:|
| Rows in train | 25 (one per brief seat; 25 `SL-GOAL` studies, each a single studies file) |
| Filed spread | 8744 s (2026-12-14T22:11:50Z git9 -> 2026-12-15T00:37:34Z git31), compressed into 92 s = 95.0x |
| Filed->commit | median 1963 s (32.72 min, git34), range 1285-10098 s (n=25, tier D->M) |
| Nearest commit before train | `34dee8a` 00:44:16Z (867 s before train start; last commit of the preceding wave-50 train segment, `studies/git28-seat-claim-age-distribution-wave51b-1214.md:156`, 2026-12-15) |
| Nearest commit after train | `596ae72` 01:13:43Z (808 s after train end; a verdict-wave44 study, not a cohort landing) |
| Duty in [00:44:16Z, 01:13:43Z] | 92 s of 1767 s = 5.21% |
| Wave-49 hub end -> wave-51 hub start | 1842 s (30m42s; tier B both windows, `studies/git31-verdict-cluster-timing-wave49b-1214.md:31`, 2026-12-15) |
| Wave-49 land end -> wave-51 land start | 1775 s (29m35s; tier M both trains) |

Eight thousand seven hundred forty-four seconds of filed instants (2 h 25 min 44 s) compress into one 92 s commit span: the burst is a **queue drain of a carried backlog across eight filing fills** (cycles 454-467 per `studies/git28-seat-claim-age-distribution-wave51b-1214.md:82`, 2026-12-15), not a dispatch batch. The two inter-wave edges disagree by 67 s (1842 s hub vs 1775 s land), wider than wave-49b's 5 s agreement (`studies/git31-verdict-cluster-timing-wave49b-1214.md:114`, 2026-12-15) because the wave-51 leg bracket [130,273] s is wider than wave-49's [128,184] s. The wave-50 train (00:43:57-00:44:16Z) sits between the two measured waves, so 30m42s is a two-wave bracket spanning wave-50, not a single-sweep cadence (`studies/git28-seat-claim-age-distribution-wave51b-1214.md:113,156`, 2026-12-15). Nearest-commit figures name their counting set (every HEAD commit, not row landings only) and are not pooled with the row-landing card.

### Cross-wave burst cards (cited, not re-measured)

| Cohort | n | Span (s) | Median gap (s) | Max gap (s) | Max position | CV | One cluster at breaks | Clock |
|---|---:|---:|---:|---:|---|---|---|---|
| Wave-51b (this file, tier M train) | 25 (23 landed subset) | 92 (85) | 3.0 | 17 | 0.65 (0.62) | 0.893 (0.924) | >=17 s to 900 s | git measured; hub per-row NIC |
| Wave-45b (this seat, `studies/git49-verdict-wave45b-cluster-1214.md:71,89`, 2026-12-14) | 12 | 61 | 4.0 | 13 | 0.90 | 0.582 | >=13 s to 900 s | git (reconstruction); hub per-row NIC |
| Wave-49b land (git31, `studies/git31-verdict-cluster-timing-wave49b-1214.md:61`, 2026-12-15) | 13 | 29 | 2.0 | 6 | 1.00 | 0.520 | >=6 s to 900 s | git measured; hub window 27 s, leg [128,184] s |
| Wave-32 (this seat, via `studies/git49-verdict-wave45b-cluster-1214.md:121`, 2026-12-12) | 25 | 42 | 2.0 | 3 | 0.04 | 0.297 | >=3 s to 900 s | git measured; hub seconds enumerated |

## Findings

F1. **Wave-51b is one 92-second cluster on the git clock and one 51-second window on the hub clock - the same event displaced, not two bursts.** The train (00:58:43-01:00:15Z, tier M) precedes the hub window (01:02:25-01:03:16Z, tier B) by 130-273 s window-to-window, with order-preserved endpoint lags 222->181 s (n=25 basis). "Second cohort" names this seat's second-cohort read (as wave-45b and wave-49b did), not a second train: no commit carrying a wave-51 seat lands >120 s after the train inside the event, and the next HEAD commit starts 808 s after the train end. Quoting the two windows as two clusters would double-count one landing wave. The cluster verdict is identical at n=25 and n=23 (one cluster at every break >=17 s on both), so the git11/git28 routing-out discrepancy that flips claim-age medians by ~50 min (`studies/git28-seat-claim-age-distribution-wave51b-1214.md:67`, 2026-12-15) does not move this study's headline.

F2. **The burst has a dense head, a mid-burst shoulder, and a tail - and the highest CV in this family.** Gaps [4,3,3,5,3,3,2,1,2,2,2,3,2,2,3,17,11,7,3,5,2,2,3,2] s: median 3.0 s, mean 3.83 s, max 17 s at position 0.65 (between git50 and git46), CV 0.893, 22/24 gaps <=10 s (91.7%), 0 gaps >30 s, 3.68 s/row. The head (16 rows, 40 s, gaps <=5 s) and tail (8 rows, 24 s) are separated by a 17 s + 11 s double pause around the singleton git46: the only defensible sub-batch split is at >11 s into 16 + 9, mid-burst. Wave-45b's tail-loaded max (13 s at 0.90, CV 0.582) and wave-32's even stream (max 3 s, CV 0.297) do not transfer: a rule stored from either ("splits only ever sit at the tail" / "any break >=3 s keeps the burst whole") misfires here - wave-51b fragments at every break below 17 s, and its one near-house split is at 0.65, not 0.90 or 1.00.

F3. **Per-row hub gaps and order are unassigned; the hub window is narrower than the burst it records, and counts fewer flips than the train has commits.** Pairing width 143 s (n=25) > 92 s span: every permutation of the 25 verdicts is consistent with the hub record, so hub order, per-row hub gaps and per-row hub lags are NIC. The order-preserved endpoint fall (222->181 s, -41 s = 92-51 exactly) is span arithmetic, never a per-row lag trend. The 23-vs-25 count mismatch (brief landed flips vs in-clone train commits, routing-out seats git11/git28) makes even the endpoint pairing basis-dependent (222->181 at n=25 vs 215->181 at n=23); both are reported, neither is a measurement.

F4. **Searching only the hub window proves NIC on that clock, not absence of the burst.** `git rev-list --all` inside 01:02:25-01:03:16Z returns 0 commits (measured this run, 2026-12-15); the seat-matched train 130-273 s earlier is what makes per-row git gaps computable. This is the wave-49b two-stage pattern at larger n: land cluster first, verdict window second, leg between (`studies/git31-verdict-cluster-timing-wave49b-1214.md:83,120`, 2026-12-15). The leg's lower bound (130 s) replicates wave-49's (128 s); its upper bound (273 s) exceeds every prior wave's because bracket width grows with span + window (143 s here vs 56 s at wave-49) - a wider bracket is weaker evidence per row, not a slower posting leg.

F5. **The burst is a queue drain: 8744 s of filings compressed 95.0x into 92 s.** Filed spread 2026-12-14T22:11:50Z-2026-12-15T00:37:34Z (tier D) across eight fills; filed->commit median 1963 s (range 1285-10098 s, n=25). Reading "25 rows landed together" as one dispatch batch misstates the build history by 2 h 26 min. This seat's cohort row (`t_261214232721c470ef`, filed 2026-12-14T23:27:21Z, commit `1b2efb3` 01:00:01Z, position 20/25) filed->commit is 5560 s - a carried cycle461 row in the tail segment, not a fresh row.

F6. **"No FIX evidenced" is not "zero FIX occurred".** The git clock times LANDED verdicts only, and per-row READY/FIX seconds are NIC (`burst/supervisor.py:102-106` drops event `at`, read 2026-12-15), so a hub FIX that did not change the landed form is invisible in-clone. The 25/25 first-commit reading is a lower bound on clean landings, not a fleet FIX rate for wave-51.

## Ranked recipe: verdict-cluster timing rule for wave-51b-class batches (scored; winner named)

Weights: evidence strength 0.40, measurability 0.25, cost 0.20, misreading risk (5 = safest) 0.15. Scores 1-5.

| Rank | Rule | Deciding numbers | Ev | Me | Co | Ri | Weighted |
|---|---|---|---:|---:|---:|---:|---:|
| 1 (WINNER) | **Report every lander pass as ONE burst card per clock, never pooled: git-clock card (start, n with counting set named, span, median gap, max gap + position, CV, >30 s count) and hub-window card (window, width) side by side, with the window-to-window lag bracket between them; flag `hub order: unassigned` whenever pairing width > span; report a split only at a break the burst's own gaps force, with sizes.** | Wave-51b card: git 00:58:43Z, n=25, span 92 s, median 3.0 s, max 17 s @ 0.65, CV 0.893, 0 gaps >30 s, 3.68 s/row; hub width 51 s; pairing 143 s > 92 s span; lag bracket [130, 273] s, endpoints 222->181 s if order preserved (2026-12-15). One cluster at breaks 17-900 s; the only near-house split is >11 s into 16+9 mid-burst. Headline identical at n=23. | 5 | 5 | 5 | 5 | **5.00** |
| 2 | **Name the counting set and clock with every gap statistic; a hub-window-only search that finds 0 commits proves hub-clock NIC, never burst absence - look for the seat-matched train and label its lag bracket, and price the brief's landed subset against the train wherever the counts differ.** | Hub window 01:02:25-01:03:16Z: 0 commits in-window (measured 2026-12-15); train 00:58:43-01:00:15Z: 25 commits, 25/25 brief seats, lag [130, 273] s; n=23 sensitivity moves span 92->85 s but median gap (3.0 s), max gap (17 s) and cluster verdict all hold (2026-12-15). | 5 | 4 | 5 | 5 | **4.75** |
| 3 | **Read the burst as a queue drain: print filed spread and filed->commit median with the card; never call same-second commits a dispatch batch.** | Filed spread 8744 s compressed 95.0x into 92 s across eight fills; filed->commit median 1963 s, range 1285-10098 s (n=25, 2026-12-15). | 5 | 4 | 4 | 5 | **4.55** |
| 4 | **Quote hub lag as a bracket (window-to-window extremes and order-preserved endpoints separately, per counting basis), never a point, and never order a burst from a hub window.** | Extremes [130, 273] s; endpoints 222 s -> 181 s (n=25 basis, -41 s = 92-51 span arithmetic) or 215 s -> 181 s (n=23 basis); pairing width 143 s > 92 s span leaves every permutation of 25 consistent; hub counts 23 flips vs 25 train commits (2026-12-15). | 5 | 3 | 5 | 4 | **4.35** |
| 5 (REJECTED) | **Read the hub window as per-row landing order, or publish per-row hub gaps for wave-51b.** | Per-row hub seconds NIC (`burst/supervisor.py:102-106`, 2026-12-15); a 51 s window fits any permutation of 23-25 rows; pairing width 143 s > span. | 1 | 2 | 5 | 1 | **2.05** |
| 6 (REJECTED) | **Carry a prior wave's stability band or max-gap position (wave-32's 3-900 s, wave-45b's tail-at-0.90, wave-49b's 6 s land max) to a new burst, or judge pass health by median gap alone.** | Wave-51b fragments at every break <17 s (3 clusters at >10 s, 7 at >3 s); median 3.0 s hides the 17 s mid-burst gap (position 0.65) and CV 0.893 vs 0.297-0.582 for waves 32/45b/49b (2026-12-12 to 2026-12-15). | 2 | 5 | 5 | 1 | **3.20** |

Winner: rule 1, with rule 2 as its mandatory second line. It is the only rule that reproduces both wave-51b clocks from evidence in this clone (25-commit train, tier M; 51 s hub window, tier B) without pooling them, states the displacement as a bracket on both counting bases, and refuses the order the hub record cannot assign. Rules 3-4 keep the drain reading and the lag honest; rules 5-6 are rejected on this cohort's own numbers. Measurable check for the winner's follow-up row: at the next freeze, recompute the train at the >120 s house rule from `git log --all`; the rule reproduces iff every pass prints both cards with counting sets named, the lag bracket is recomputed from the two windows, any pairing width > span flags `hub order: unassigned`, no split is reported below the burst's own observed max gap without sizes, and any brief-vs-train count difference is priced as a subset sensitivity.

## Limits / unscanned scope

- **Per-row hub verdict seconds are NIC.** `burst/supervisor.py:102-106` `notes_of` returns only `{by, note}` and drops event `at`; no board export is in this clone. Per-row hub order, hub gaps and per-row hub lags are unscanned; every hub number here is a window or a bracket (pairing width 143 s, extremes [130, 273] s).
- **The 23-vs-25 count discrepancy is priced, not resolved.** The brief counts 23 hub-landed flips plus git11,28 routing-out (tier B); in-clone both seats carry train commits (`f6dfc33` 00:58:43Z, `58b0371` 00:58:47Z) inside the 25-commit segment (tier M). The hub classification mechanism is unscanned here; no cluster number depends on choosing between the subsets (both are quoted wherever they differ), but per-row hub pairing would.
- **Endpoint lags assume order preservation (unproven) and a counting basis.** The 222->181 s (n=25) and 215->181 s (n=23) endpoints hold only if hub order preserves committer order; the pairing width (143 s > 92 s span) means the hub record cannot test that assumption. Endpoints are reported as arithmetic bounds, never as measured per-row lags.
- **FIX/HELP verdicts inside the pass are invisible.** The git clock records LANDED only; whether wave-51b's pass was heavy in non-LANDED verdicts is unscanned. 25/25 carrier commits is a lower bound, not a FIX rate (F6).
- **Committer order is a proxy for landed order.** It is the only measured per-row order in-clone; a verdict held at the gate leaves no in-clone trace.
- **Tier D filing decode** carries any row-id decode error; filed times are quoted for identification and compression only, and filed->commit is an upper bound on claim->landed (claim instants NIC, `burst/supervisor.py:93-94`).
- **Rhythm figures are thin.** Nearest-commit quiet spans (867 s before, 808 s after) bracket any kind of HEAD commit, including non-landing subjects (`34dee8a` wave41 study, `596ae72` wave44 study); duty (5.21% of [00:44:16Z, 01:13:43Z]) inherits that counting set. The wave-49->wave-51 brackets (1842 s hub / 1775 s land) skip wave-50's window (not quoted in this clone's evidence). None of these is a cadence law.
- **Sibling overlap, bounded:** git17/git31/git43/git47 verdict reads of this fill are cited gap-only from the brief allocation, not duplicated; git28's wave51b claim-age read owns the filed->commit distribution and the routing-out pricing (this file cites its decodes and re-derives only the compression and gap figures it needs); git11/git12 claimed-to-land reads own their legs. Prior waves (32, 45b, 49b) are quoted from their own studies, not re-measured. Only the >=3 s sensitivity rows are used for any finding; the >2 s row is reported for completeness.
- **Single wave, single date (2026-12-15), n=25.** The 92 s span, 17 s max gap at 0.65 and 17-900 s stability band are this cohort's observation; n=25 gives 24 gaps, so one gap moves the median between adjacent order statistics. Bands must be re-fixed by each burst's own gaps (winner rule), never stored from wave-51b.
- **This study is "study only" per the brief:** it changes no other file, owns no engine/bot behaviour, and contains no keys, tokens, account ids or names of people, accounts or companies. Blocked15 rows are cited, not edited.
- **Delivery form:** this file is the only change; the pre-existing harness `opencode.json` edit is restored before commit and is never staged.

## Sources (dated; reference date 2026-12-15)

Age classes per `tools/study_freshness_check.py`: tool sources within 60 days of 2026-12-15 (after 2026-10-16); method sources within 2 years (after 2024-12-15); proven math flagged and excluded from the count.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | Brief of row `t_261215011247bde635` (SL-GOAL fill25 cycle470, allocation git49 verdict-wave51b-cluster): 23 rows landed git at hub 2026-12-15T01:02:25-01:03:16Z plus git11,28 routing-out, 25 seats git9,11,12,13,14,16,17,18,19,20,28,31,33,34,40,41,42,43,44,45,46,47,48,49,50, proofs PASS; probe claimed19/todo8/blocked15; doubles git1,2,3,10,21,24,27; blocked15/14 seats; scoped landed >=1937 (23 new since 2026-12-15T01:02:24Z); git17/31/43/47 sibling verdict allocations | 2026-12-15 | tool (board relay) | Cohort definition, hub window, probe mix, second-cohort scope |
| S2 | `git log` measured this run at HEAD `0497e03` (committer 2026-12-14T20:43:42-05:00): 25-commit train `f6dfc33^..a2009ec` 2026-12-15T00:58:43-01:00:15Z (`f6dfc33` git11 first, `58b0371` git28 second, `a2009ec` git33 last), -05:00 stamps converted to UTC; gaps [4,3,3,5,3,3,2,1,2,2,2,3,2,2,3,17,11,7,3,5,2,2,3,2] s; author==committer 25/25; nearest commits before `34dee8a` 00:44:16Z and after `596ae72` 01:13:43Z; 0 commits in hub window on any ref | 2026-12-15 | tool (git measurement) | All tier-M times, burst card, sensitivity, rhythm |
| S3 | `studies/git28-seat-claim-age-distribution-wave51b-1214.md` (git28, 2026-12-15): train match n=25 and landed-23 sensitivity (:28-29), per-row filed decodes (:41-65), commit->hub bracket [130,273] s (:67,112), eight filing fills (:82,71-80), routing-out discrepancy (:153), wave-49->wave-51 bracket (:113,156) | 2026-12-15 | method | Cohort match, filing decodes, bracket, subset pricing |
| S4 | `studies/git31-verdict-cluster-timing-wave49b-1214.md` (git31, 2026-12-15): wave-49 land cluster n=13 span 29 s gaps 1-6 s median 2.0 CV 0.520 (:61); hub window 27 s leg [128,184] s two-stage read (:31-32,79-83,120); rhythm agreement within 5 s (:114) | 2026-12-15 | method | Two-stage precedent, leg and rhythm comparators |
| S5 | `studies/git49-verdict-wave45b-cluster-1214.md` (this seat, 2026-12-14): cluster/gap/CV/duty method and sensitivity breaks (:31,35); n=12 span 61 s median 4.0 s max 13 s @ 0.90 CV 0.582, one cluster breaks 13-900 s (:71,89); pairing width 93 s, endpoints 208->179 s (:98-100); wave-32 card n=25 span 42 s median 2.0 s max 3 s (:121) | 2026-12-14 | method | Same-seat predecessor method, cross-wave card, rule 6 refutation |
| S6 | `studies/lander-wave-batching-1210.md:104-105,164` (2026-12-11): cluster = maximal run of commits with successive committer gaps <=120 s; break rule >120 s | 2026-12-11 | method | House cluster break |
| S7 | `burst/supervisor.py:93-94,102-106` (read 2026-12-15): claim POST stamps nothing; `notes_of` keeps `{by, note}`, drops event `at` | 2026-12-15 | tool (code) | Claim-instant and per-row hub-second NIC boundary |
| S8 | `superleader/ready_note.py:96-103` (read 2026-12-15): verdict vocabulary READY/LANDED/FIX/SEEN | 2026-12-15 | tool (code) | Verdict definition; git clock is LANDED-only |
| S9 | `docs/MASTER_GOAL.md:3-5` (read 2026-12-15): the board's own goal, quoted in the goal section | 2026-12-15 | tool (doc) | Goal quote |
| S10 | `tools/study_freshness_check.py` (read 2026-12-15): 60-day tool / 2-year method source-age gate; this file's CHECK; `ls tools/` = this file only | 2026-12-15 | tool | Dated-source discipline, form note |

Dated tally: S1-S10 = 10 dated sources (S6 at 2026-12-11; S1-S4, S7-S10 at 2026-12-15; S5 at 2026-12-14), all within the 60-day tool/data class and 2-year method class at reference date 2026-12-15. Proven math flagged and excluded from the count: median/mean/pstdev of the stated gap lists; CV = pstdev/mean (0.893 at n=25, 0.924 at n=23); max-gap position = 15/23 = 0.65 at n=25 (13/21 = 0.62 at n=23, argmax/(n_gaps-1)); s/row = 92/25 = 3.68; condensation = 92/24 = 3.83; pairing width = 51+92 = 143 s; endpoint falls -41 s = 51-92 (n=25) and -34 s = 51-85 (n=23); filed spread 8744 s and 95.0x = 8744/92; duty 92/1767 = 5.21%; window-to-window offsets 222/181/[130,273] s (n=25) and 215/181 s (n=23) from the stated windows.

## CHECK

Brief CHECK: `test -f studies/git49-verdict-wave51b-cluster-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git49-verdict-wave51b-cluster-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git49-verdict-wave51b-cluster-1214.md --today 2026-12-15` (expect exit 0, no STALE line).

Scope: `git status --porcelain` shows only `studies/git49-verdict-wave51b-cluster-1214.md` added (the pre-existing harness `opencode.json` edit is restored and never committed).

CHECK output (filled from this run):

- `test -f studies/git49-verdict-wave51b-cluster-1214.md` -> OK (file present).
- `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git49-verdict-wave51b-cluster-1214.md` -> `84` (>= 5 required; checker run, 2026-12-15).
- `python3 tools/study_freshness_check.py studies/git49-verdict-wave51b-cluster-1214.md --today 2026-12-15` -> exit 0: `dated=29 oldest=2024-12-15 reference=2026-12-15`, no STALE line (checker run, 2026-12-15).
- `python3 -m pytest -q` -> `5727 passed, 4 skipped, 409 xfailed in 227.93s`, exit 0 (checker run, 2026-12-15; this row adds no code); pass count carried on this row's RESULT line.
- `git status --porcelain` -> `?? studies/git49-verdict-wave51b-cluster-1214.md` only after restoring the pre-existing harness `opencode.json` edit (checker run, 2026-12-15).

## FILES

studies/git49-verdict-wave51b-cluster-1214.md (new, this file only)

---

*Study conducted 2026-12-15, reference date 2026-12-15.*
