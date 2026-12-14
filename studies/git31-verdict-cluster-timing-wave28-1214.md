# git31 verdict-cluster-timing-wave28 1214: verdict cluster timing inside the wave-28 batch (git clock 18:28:38-29:30Z, 16 landings, 52 s)

Study date: 2026-12-14

Slug: `git31-verdict-cluster-timing-wave28-1214` · Seat: git31 · This row: `t_2612141843346b5b47` (SL-GOAL fill8 cycle434; allocation git31 verdict-cluster-timing-wave28) · Scope: for the lander pass this row's brief implies as the wave-28 window - the 16 board-row landings at 2026-12-14T18:28:38Z-18:29:30Z (tier M) that emptied seats git25, git31, git35, git37, git39, git40, git48 and git50 (each seat's last landing is in this pass, and none of the eight commits again in-clone through HEAD 20:28:49Z) - how are the verdicts clustered in time: burst span, inter-verdict gaps and where the long gaps sit inside the burst, sub-batch structure, inter-pass rhythm on either side, the builder-tip clock that fed the burst (measured: none readable, 0/16), the cohort's filed/fill composition, where the emptied seats sit inside the pass, and how far the hub verdict clock distorts that timing (this brief relays no hub window - the first wave row in this seat's family without one). Deliverable: this file only - question, method (row sets + time fields, bands), results table (n + medians/rates), ranked recipe with deciding numbers, limits/unscanned scope, >=5 dated citations.

FILES: studies/git31-verdict-cluster-timing-wave28-1214.md (new; this file only)

Stand-down (measured 2026-12-14 before this write): `studies/git31-verdict-cluster-timing-wave28-1214.md` absent; brief CHECK red on the absent file. Slug searched free at filing (no `git31-verdict-cluster-timing-wave28` in `studies/` or `tests/`). The pre-existing harness `opencode.json` modification (present before this row's first edit, measured 2026-12-14) is outside this brief, is restored before commit, and is never staged.

## STUDY note (FIRST-GO, written before the first body line)

- **ASKS:** One new file answering, with dated evidence and a ranked rule: inside the wave-28 batch (the 16 landings that emptied seats git25,31,35,37,39,40,48,50 at 2026-12-14T18:28:38Z-18:29:30Z), how are the verdicts timed - burst span, inter-verdict gaps and where the long gaps sit, sub-batch structure, inter-pass rhythm, the builder-tip clock, the cohort's filed/fill composition, the emptied seats' positions in the pass, and hub-clock distortion. Deliverable: this file only - question, method (row sets + time fields, bands), results table (n + medians/rates), ranked recipe with deciding numbers, limits/unscanned scope, >=5 dated citations.
- **BEST:** Extend, do not rebuild. The cluster rule (maximal run, gaps <=120 s), the 10-number pass card, the two-clocks discipline, the pairing-width method and the `hub order: unassigned` bound are owned by `studies/lander-wave-batching-1210.md:104-108` (2026-12-11) and by this seat's direct predecessor `studies/git31-verdict-cluster-timing-wave12-1214.md` (2026-12-14), its carriers `tests/test_git31_batch14_verdict_order_1214.py` (2026-12-14) and `tests/test_git2_batch_landed_order_1214.py` (2026-12-14), and by the wave-27/wave-7/wave-6b siblings (`studies/git49-verdict-cluster-timing-wave27-1214.md`, `studies/git17-verdict-cluster-timing-wave7-1214.md`, `studies/git23-verdict-cluster-timing-wave6b-1214.md`, all 2026-12-14). Gaps owned here: wave-28 is the largest pass since the day's two 25-land morning passes (16 landings in 52 s) and the first pass whose brief relays **no** hub window, so it is the first wave in this family measured with hub `NIC` rather than a bracket; it is also the first pass whose builder-tip clock reads **0/16** (no pre-squash object naming any of the 16 rows is reachable in this clone), against wave-27's 4/8; and it is the pass whose tail holds all eight seats this fill refills - a seat-level fact no sibling study measures.
- **DATA:** Measured 2026-12-14 in this worktree at HEAD `0c06987476aad44e225b686c2ef69da8f5500cf0` (committer 2026-12-14T15:28:49-05:00 = 20:28:49Z): stdlib `datetime`/`statistics` over `git log --first-parent --format=%H|%h|%cI|%aI|%an|%s` (500-commit read; `-05:00` offset converted to UTC) giving 326 board-row commits 2026-12-14T04:41:41Z-20:28:49Z clustered at a >120 s break into 54 passes; the wave-28 pass = 16 first-parent-contiguous row landings 18:28:38Z-18:29:30Z with no Feed and no non-row commit inside; `git show --stat` per row; `git merge-base --is-ancestor` against `main` and `origin/main` (16/16 both); `git rev-list --merges --since=2026-12-14T00:00:00Z HEAD` = 0; author==committer 16/16; row-id filing decode (tier D). Brief facts (tier B, probe 2026-12-14T~18:43Z): claimed20 / todo26 / blocked13, doubles git1,2,9,10,13,14,16,19,21,24,27,41,42, zero-open git25,31,35,37,39,40,48,50, "verified limit100 at probe", scoped landed >=1786, and the eight-seat allocation. Per-row READY/FIX/LANDED note seconds and per-row hub verdict instants are not in this clone (`burst/supervisor.py:102-106` `notes_of` returns only `{by, note}` and drops the event `at`, read 2026-12-14), so true READY age and per-row hub order are NIC, never imputed. A wave-28 hub window is not relayed by this brief, so every hub figure here is NIC or a comparator citation.
- **PLAN:** (1) stand-down above; (2) fix the wave-28 pass by first-parent contiguity around 18:28Z and prove no merge/Feed/non-row commit interrupts the 16 landings, and prove each of the 8 allocation seats' last landing sits in it (post-pass seat scan); (3) tabulate per-row seat/row/filed/commit/hash/proxy age/fill/files; (4) burst statistics for both counting sets (A = 16 board rows incl. the SL-PLAN head row, B = 15 SL-GOAL study rows) and the sub-cluster split at break bands 2-900 s; (5) day census and pass cards at this HEAD, cross-checked by reproducing the wave-27 study's 04:41:41-18:13:34Z census exactly (270 rows, 45 passes); (6) inter-pass rhythm either side (idle, start-to-start) and the mid-idle Feed commit; (7) read the builder-tip clock for all 16 rows (measured 0/16); (8) bound hub distortion from dated comparator brackets only, with no wave-28 window quoted; (9) the 8 emptied seats' pass positions and tau cross-reference; (10) ranked recipe by deciding numbers; (11) brief CHECK + freshness + full suite via the checker sub-agent; (12) commit only this file by explicit path.
- **DONE-10/10:** file exists non-empty; brief CHECK dated-count >= 5; question/method/results/ranked-recipe/limits all present with named row ids and measured timestamps; `git status` shows only this study file; full suite green with pass count on the RESULT line.

Note on form: the kit preamble names `tools/test_study_door.py` as the FIRST-GO check; that path does not exist in this clone (measured 2026-12-14: `ls tools/` lists only `study_freshness_check.py`, corroborated at `studies/git49-verdict-cluster-timing-wave27-1214.md:19`), so the house substitute used here and by the sibling 1214 studies is this embedded STUDY note plus the brief CHECK and `tools/study_freshness_check.py`; no door pass is claimed.

## Question

For the lander pass that emptied the eight seats this fill refills (git25, git31, git35, git37, git39, git40, git48, git50; tier B probe facts claimed20/todo26/blocked13, zero-open on those eight, 2026-12-14 ~18:43Z) - the 16 board-row landings measured on this clone's git clock at 2026-12-14T18:28:38Z-18:29:30Z - how are the verdicts clustered in time: one burst or several, how wide, how long between verdicts and where do the long gaps sit, what rhythm separates it from the passes either side, what does the builder-tip clock say the lander had waiting (measured: nothing is readable), how are the cohort's filed times and dispatch fills distributed across a 52 s span, where inside the pass do the eight emptied seats land, and how much does the hub verdict clock distort all of it? A "verdict" here is the kit's own note vocabulary - READY/FIX at the gate, LANDED at the hub (`superleader/ready_note.py:96-103` kinds, `parse` returns kind/branch/sha/text at `:130`, read 2026-12-14) - and on the git clock only LANDED verdicts are visible. Bands, fixed before results (2026-12-14, predecessor bands): cluster = maximal run whose successive committer gaps are all <=120 s (the `studies/lander-wave-batching-1210.md:104-108` rule, 2026-12-11); cohort A = all 16 board-row landings in the span; cohort B = the 15 `SL-GOAL study` rows (the `SL-PLAN round 52` head row excluded); inter-pass idle = previous pass end to next pass start; max-gap position = argmax index / (n_gaps-1), 0 = head, 1 = tail; CV = population standard deviation / mean; s/row = span / n; duty = sum of pass spans / (first to last row commit of the reported window); context set = every board-row commit of 2026-12-14Z in this clone.

## Method

Row sets and clocks, never conflated (all UTC; tier M = measured in-clone git, tier B = brief/hub relayed, tier D = row-id decode, tier NIC = not in clone):

- **Cohort A (primary, n=16):** the 16 board-row landings the pass contains. First-parent positions at HEAD `0c06987476a`: `51fb1f8` 18:28:38Z, `74b0814` 18:28:41Z, `9d63638` 18:28:43Z, `7786e4f` 18:28:46Z, `fcf0b93` 18:28:48Z, `ecca11e` 18:28:53Z, `beb2b85` 18:28:59Z, `8785635` 18:29:03Z, `edd74de` 18:29:06Z, `d0e3856` 18:29:08Z, `4f5bc34` 18:29:11Z, `6c2254c` 18:29:13Z, `7835cc3` 18:29:15Z, `2c82f97` 18:29:24Z, `3e755ce` 18:29:27Z, `c84ab13` 18:29:30Z - contiguous, no merge and no Feed or non-row commit inside the span.
- **Cohort B (n=15):** cohort A minus the `SL-PLAN round 52 (areas I)` row `t_2612141222537eb7cb` at position 1 (a plan row, 2 files, no fill tag) - the study-row counting set, matching what a study-wave brief allocates.
- **Committer order (tier M, primary):** `git log --first-parent` committer time, `-05:00` converted to UTC, at HEAD `0c06987476a` (committer 20:28:49Z). The only measured per-row order in-clone; used as proxy for landed (judge) order, labelled as such (the git2 discipline, `tests/test_git2_batch_landed_order_1214.py:128-134`, 2026-12-14).
- **Filed time (tier D):** row-id decode, chars 2-13 as YYMMDDHHMMSS UTC. A forward identification clock; proxy age (Clock P) = filed -> commit seconds per row, an upper bound on true READY age (contains claim+build+queue legs), never labelled READY age.
- **Builder-tip clock (Clock B):** pre-squash object naming the row (`git log --all --grep=<row>` across all refs, plus `git branch -a --contains` on the squash). Measured 2026-12-14: **0/16 readable** - no object other than each row's own squash names any of the 16 rows.
- **Hub clock (tier B/NIC):** this brief relays probe facts but **no wave-28 hub window**, and no board export is in this clone, so per-row hub seconds, the window width and the per-row relay lag are NIC for 16/16. Hub statements here are always comparator citations with dates, never wave-28 measurements.
- **Tier NIC:** true READY->LANDED per row, FIX/HELP verdicts inside the pass (the git clock records LANDED only: 0/131 FIX-subject commits on 2026-12-14, `tests/test_git37_batch_verdict_spread_1214.py:204`, 2026-12-14), and 16/16 builder tips.

Derived fields: inter-verdict gap = successive committer difference inside a pass; span = last minus first; max-gap position = index/(n_gaps-1); CV = pstdev/mean; s/row = span/n; duty = sum of pass spans / reported window; Kendall tau = (concordant-discordant)/(concordant+discordant), used only in the F7 cross-reference line. Sensitivity breaks fixed before results: 2, 3, 4, 5, 6, 10, 30, 60, 120, 300, 600, 900 s.

## Results

### Wave-28 pass rows in committer order (tier M/D, measured 2026-12-14, HEAD `0c06987476a`)

| Pos | Seat | Row | Study slug (from subject) | Filed (D) | Commit (M, UTC) | Hash | Proxy age (s) | Dispatch fill | Files (ins) |
|---:|---|---|---|---|---|---|---:|---|---|
| 1 | git2 | t_2612141222537eb7cb | SL-PLAN round 52 (areas I) | 12:22:53Z | 18:28:38Z | `51fb1f8` | 21945 | (plan row, no fill tag) | 2 (68) |
| 2 | git4 | t_26121413403512e445 | seat-wave13-pace | 13:40:35Z | 18:28:41Z | `74b0814` | 17286 | fill4-cycle405 | 1 (319) |
| 3 | git21 | t_26121415505090ad03 | help-escape-resolution-rate-wave21 | 15:50:50Z | 18:28:43Z | `9d63638` | 9473 | fill3-cycle418 | 1 (470) |
| 4 | git37 | t_2612141311176c78d6 | claimed-to-land-cycle-time-wave11 | 13:11:17Z | 18:28:46Z | `7786e4f` | 19049 | fill3-cycle402 | 1 (169) |
| 5 | git12 | t_261214162555c49ada | claimed-to-land-cycle-time-wave22 | 16:25:55Z | 18:28:48Z | `fcf0b93` | 7373 | fill4-cycle421 | 1 (325) |
| 6 | git40 | t_261214141100335d2d | blocked-seat-recovery-wave15 | 14:11:00Z | 18:28:53Z | `ecca11e` | 15473 | fill3-cycle408 | 1 (217) |
| 7 | git35 | t_26121414223901a1cf | verdict-wave16-ordering | 14:22:39Z | 18:28:59Z | `beb2b85` | 14780 | fill6-cycle409 | 1 (414) |
| 8 | git17 | t_261214121345d41c53 | verdict-cluster-timing-wave7 | 12:13:45Z | 18:29:03Z | `8785635` | 22518 | fill23-cycle396 | 1 (198) |
| 9 | git15 | t_2612141635468ee333 | seat-claim-age-distribution-wave23 | 16:35:46Z | 18:29:06Z | `edd74de` | 6800 | fill3-cycle422 | 1 (215) |
| 10 | git8 | t_2612141213382acc93 | double-landing-wave7-rework | 12:13:38Z | 18:29:08Z | `d0e3856` | 22530 | fill23-cycle396 | 1 (152) |
| 11 | git25 | t_261214162600f57636 | pulse-release-outcomes-wave22 | 16:26:00Z | 18:29:11Z | `4f5bc34` | 7391 | fill4-cycle421 | 1 (468) |
| 12 | git48 | t_261214142244e54f2e | fix-landed-recovery-wave16 | 14:22:44Z | 18:29:13Z | `6c2254c` | 14789 | fill6-cycle409 | 1 (365) |
| 13 | git50 | t_261214121402f077e5 | fix-to-landed-wave7b | 12:14:02Z | 18:29:15Z | `7835cc3` | 22513 | fill23-cycle396 | 1 (377) |
| 14 | git16 | t_2612141658011777b0 | blocked-seat-recovery-wave24 | 16:58:01Z | 18:29:24Z | `2c82f97` | 5483 | fill1-cycle424 | 1 (241) |
| 15 | git39 | t_261214141059608313 | claimed-to-land-cycle-time-wave15 | 14:10:59Z | 18:29:27Z | `3e755ce` | 15508 | fill3-cycle408 | 1 (231) |
| 16 | git31 | t_261214132047922b22 | verdict-cluster-timing-wave12 | 12:20:47Z | 18:29:30Z | `c84ab13` | 18523 | fill7-cycle403 | 1 (164) |

Seat column is the `burst agent gitNN` in the squash subject itself. Author time == committer time 16/16; all 16 are ancestors of both `main` and `origin/main` in this clone, so their seconds are immutable here, not re-commit artefacts; 0 merges since 2026-12-14T00:00:00Z. Positions 4, 6, 7, 11, 12, 13, 15 and 16 are the eight seats this fill refills - and position 16 (the pass's last row) is this seat's own wave-12 cluster-timing predecessor, filed 12:20:47Z (tier D), 844 s before this row's filing 18:43:34Z.

### Burst card, both counting sets (tier M, measured 2026-12-14)

| Set | n | Start (UTC) | Span (s) | Gaps (s) | Median (s) | Mean (s) | Max (s) | Max position | CV | <=10 s | >30 s | s/row |
|---|---:|---|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Cohort A (all board rows) | 16 | 18:28:38Z | 52 | 3,2,3,2,5,6,4,3,2,3,2,2,9,3,3 | 3.0 | 3.467 | 9 | 0.857 | 0.536 | 15/15 (100%) | 0 | 3.250 |
| Cohort B (study rows only) | 15 | 18:28:41Z | 49 | 2,3,2,5,6,4,3,2,3,2,2,9,3,3 | 3.0 | 3.500 | 9 | 0.846 | 0.548 | 14/14 (100%) | 0 | 3.267 |

The counting-set caveat moves n by one row and every second statistic by under 3.5% - the `SL-PLAN round 52` head row is the only difference, and the cluster conclusion is identical in both sets. (Proven arithmetic, excluded from the dated-source tally.)

### Sub-batch structure inside the burst (tier M, measured 2026-12-14)

| Break band | Clusters | Sizes |
|---|---:|---|
| >2 s | 11 | 1, 2, 2, 1, 1, 1, 2, 3, 1, 1, 1 |
| >3 s | 5 | 5, 1, 1, 6, 3 |
| >4 s | 4 | 5, 1, 7, 3 |
| >5 s | 3 | 6, 7, 3 |
| >6 s | 2 | 13, 3 |
| >10 s to >900 s | 1 | 16 |

The burst is **one cluster for every break band from 6 s to 900 s** (a >150x stability band, against wave-27's >300x band anchored at 3 s) and splits exactly twice: at brk>5 s into 6/7/3 and at brk>6 s into 13/3, both separated by the burst's two widest gaps (the 6 s gap at position 5/14 = 0.357 and the 9 s gap at 12/14 = 0.857):

| Sub-cluster | Rows (seats) | Span (s) | Gaps (s) | Filed median (D) | Proxy-age median (s) |
|---|---|---|---:|---|---|
| A 18:28:38-53Z | git2, git4, git21, git37, git12, git40 | 15 | 3, 2, 3, 2, 5 | 13:55:47Z | 16380 |
| B 18:28:59-29:15Z | git35, git17, git15, git8, git25, git48, git50 | 16 | 4, 3, 2, 3, 2, 2 | 14:22:39Z | 14789 |
| C 18:29:24-30Z | git16, git39, git31 | 6 | 3, 3 | 14:10:59Z | 15508 |

Both brk>5 splits leave a 6-row and a 7-row half; the 3-row tail (C) after the only 9 s gap holds two of the eight refilled seats plus git16, and its last row is this seat's own predecessor. The three slices are near-identical in age (filed medians 13:55:47Z, 14:22:39Z and 14:10:59Z against a 4:44:23 spread) - unlike wave-27's halves, where the older-filed half plainly drained first, wave-28's split is a shape split, not an age split.

### Day flip census and pass cards (tier M, measured 2026-12-14, HEAD `0c06987476a`; 326 row commits)

| Measure | Value |
|---|---|
| Flip passes (row commits clustered at gap >120 s) | 54 |
| Passes with n=1 / n=2 | 7 / 6 |
| Median pass size | 4.0 (sizes 1..25) |
| Passes with n>=8 | 16 |
| Pass sizes n>=8 | 25, 25, 16, 15, 14, 14, 11, 11, 8, 8, 8, 8, 8, 8, 8, 8 |
| Median commit span, passes n>=8 | 51.0 s |
| Start-to-start (s), n=53 | median 902.0, min 778, max 3586 |
| Idle end-to-start (s), n=53 | median 888.0, min 367, max 3586 |
| Idle intervals <=907 s | 43/53 = 81.1% |
| Duty (2350 s of 56828 s) | 4.135% |
| Pooled in-pass gaps (n=272) | median 4.0 s, mean 8.64 s, max 96 s |
| Gaps >30 s | 16/272 = 5.9% |

Cross-check, not a re-measurement: the wave-27 study's own window (04:41:41Z-18:13:34Z) recomputed at this HEAD returns 270 row commits, 45 passes, start-to-start median 901.5 s, idle median 882.5 s, duty 4.379%, pooled gaps median 5.0 s / max 96 s / 15 gaps >30 s - identical to `studies/git49-verdict-cluster-timing-wave27-1214.md` (2026-12-14). The extended window (04:41:41Z-20:28:49Z) adds 56 rows and 9 passes and tightens the pooled gap median from 5.0 s to 4.0 s: the afternoon density trend the wave-27 study reported (2 h bands falling to a 2.0 s median) continues through wave-28.

Wave-28's rank reads by size-aware measures:

| Rank read | Passes n>=6, best to worst (top 5) |
|---|---|
| s/row (density) | 18:13:21 **1.625** (n=8) · 05:57:42 1.833 (n=6) · 14:13:04 2.000 (n=6) · 09:57:56 2.143 (n=14) · 13:13:16 2.429 (n=7) |
| max in-pass gap | 18:13:21 **3 s** (n=8) · 05:57:42 4 s (n=6) · 09:57:56 5 s (n=14) · 12:28:08 6 s (n=6) · 10:43:21 12 s (n=6) |
| n (largest passes) | 04:41:41 25 · 04:56:47 25 · **18:28:38 16** · 11:58:01 15 · 08:43:50 14 · 09:57:56 14 |

Wave-28 is the day's **third-largest pass and the largest since the 04:56 morning pass** (n=16 vs the next afternoon best 15), but it is not its densest (3.250 s/row vs wave-27's 1.625) and not its flattest (max gap 9 s vs wave-27's 3 s): size and shape rank differently, and n alone would have called it the day's outlier.

### Inter-pass rhythm either side of wave-28 (tier M, measured 2026-12-14)

| Pass start (UTC) | n | Span (s) | Gaps inside pass (s) |
|---|---:|---:|---|
| 18:13:21Z (wave-27) | 8 | 13 | 1, 2, 2, 3, 1, 2, 2 |
| **18:28:38Z (wave-28)** | **16** | **52** | **3,2,3,2,5,6,4,3,2,3,2,2,9,3,3** |
| 18:43:57Z | 6 | 83 | 41, 6, 17, 10, 9 |

| Interval | Seconds | Minutes |
|---|---:|---:|
| Idle end-to-start into wave-28 (18:13:34Z -> 18:28:38Z) | 904 | 15.07 |
| Start-to-start into wave-28 (18:13:21Z -> 18:28:38Z) | 917 | 15.28 |
| Idle end-to-start out of wave-28 (18:29:30Z -> 18:43:57Z) | 867 | 14.45 |
| Start-to-start out of wave-28 (18:28:38Z -> 18:43:57Z) | 919 | 15.32 |

Every interval sits inside the day's normal cadence (start-to-start median 902.0 s, idle median 888.0 s, 43/53 idles <=907 s, min 778 s). A non-row `Feed: 2 planned briefs filed as board rows, 0 dropped` commit (18:39:35Z, tier M) sits inside the 867 s idle - the engine's own refill heartbeat ran on schedule between the two passes. Wave-28 arrived on cadence, 15.1 min after wave-27 ended, and did not stall the next pass (14.5 min idle out).

### Builder-tip clock feeding the burst (tier M, measured 2026-12-14)

| Row (seat) | Pre-squash object naming the row | Lag to squash | Reachable from |
|---|---|---:|---|
| all 16 rows (cohort A) | none | NIC | only the row's own squash names it (16/16) |
| comparator: wave-27 (`studies/git49-...wave27`, 2026-12-14) | 4/8 readable | 398/608/1036/6527 s, median 822 s | `burst/t_<row>` branch tips, e.g. `23de405` 18:06:54Z |

Wave-28's builder-tip clock reads **0/16**: `git log --all --grep=<row>` returns only each row's own squash for all 16 row ids, and no `burst/t_<row>` branch in this clone carries a pre-squash object for any of them. The lander's "waiting room" is therefore unmeasurable in-clone for this pass - whether the 16 tips were never pushed under row-naming subjects or were garbage-collected after the squash is unscanned. This is a strict regression against wave-27 (4/8 readable, three tips committed inside the 17 min before its burst) and marks a NIC that is structural at this HEAD, not a "not yet created".

### Hub verdict clock vs git clock (tier B/NIC, measured 2026-12-14)

| Edge | Git time (M) | Hub window | Offset |
|---|---|---|---|
| Whole burst, wave-28 | 18:28:38Z-18:29:30Z (span 52 s) | **not relayed by this brief** | NIC (16/16 per-row) |

No wave-28 hub window exists in this brief (contrast the wave-27 brief's 18:16:10-31Z and wave-7's 34 s window), no board export is in this clone, and `burst/supervisor.py:102-106` drops the event `at`, so the window width, the pairing width (window + span) and per-row hub order are NIC. The dated comparator brackets bound any lag statement without measuring one: wave-6b offsets 113-159 s (2026-12-14), wave-7 displacement 175-188 s with the hub compressing a 47 s git span to a 34 s window (27.7%, 2026-12-14), wave-27 band [156, 190] s (2026-12-14), and batch14's 435 s pairing (2026-12-14). If - and only if - the wave-27 displacement held, wave-28's hub window would fall around 18:31:14Z-18:32:48Z; that is an inference from a comparator, labelled as such, and no wave-28 hub second is quoted anywhere in this file.

### Cohort composition (tier M/D, measured 2026-12-14)

| Measure | Value |
|---|---|
| Rows in burst | 16 (15 `SL-GOAL study` + 1 `SL-PLAN`; no Feed row inside) |
| Distinct seats | 16, one row each |
| Distinct dispatch fills | 10 among the 15 study rows; 11 labels with the plan row |
| Filed spread | 4:44:23 (12:13:38Z -> 16:58:01Z, 17063 s) |
| Proxy ages (s) | 5483, 6800, 7373, 7391, 9473, 14780, 14789, 15473, 15508, 17286, 18523, 19049, 21945, 22513, 22518, 22530; median 15490.5 (4.30 h) |
| One file per row | 15/16 (the plan row carries 2 files) |
| author == committer | 16/16; merges on the day: 0 |
| The 8 refilled seats' positions | 4, 6, 7, 11, 12, 13, 15, 16 (median 11.5 of 16) |

## Findings

F1. **Wave-28 is the largest pass since the morning pair and the widest study-wave burst this seat has measured - one 52 s cluster of 16 verdicts.** Gaps 3,2,3,2,5,6,4,3,2,3,2,2,9,3,3 s: median 3.0 s, mean 3.467 s, max 9 s at position 0.857, CV 0.536, 100% of gaps <=10 s, 0 gaps >30 s, 3.250 s/row. One cluster at every break band from 6 s to 900 s (>150x stability). Against the day's 54 passes it is n=16 - third-largest, largest since 04:56Z - but its density (3.250 s/row) is half of wave-27's (1.625 s/row) and its flattest gap (9 s) is 3x wave-27's (3 s): the fleet's afternoon passes are wider and looser than its 18:13Z peak, not tighter (2026-12-14, tier M, HEAD `0c06987476a`).

F2. **The burst's long gaps sit at its TAIL, not its head and not its midpoint.** The only gaps above 5 s are the 6 s gap at relative position 0.357 and the 9 s gap at 0.857; at brk>6 s the pass splits 13+3 with the 3-row tail (git16, git39, git31 - two refilled seats plus this seat's own predecessor). Wave-27 put its widest gap at the exact midpoint (3 s @ 0.50), wave-7 put its two 10 s gaps at 0.154/0.308 (head/mid-head), and wave-6b had found no reliable straggler slot. Measured here, a wide pass leaves its stragglers at the tail - the head of wave-28 is tight (3, 2, 3, 2 s) and the back third is where the pass slows down.

F3. **The burst is a queue drain of a day-long backlog, not a dispatch batch.** 15 study rows from 10 distinct dispatch fills (plus one plan row) with a 4:44:23 filed spread and proxy ages 5483-22530 s (median 15490.5 s = 4.30 h) landed inside 52 s, one file per row. Reading "16 verdicts in 52 s" as one batch misstates the build history by nearly 5 hours; the oldest work (filed 12:13:38Z, proxy age 22530 s) waited 6 h 16 min for this pass.

F4. **The builder-tip clock reads 0/16 - this pass's waiting room is unmeasurable in-clone.** No pre-squash object naming any of the 16 rows is reachable at this HEAD (`git log --all --grep=<row>` returns only each row's squash). Wave-27's burst could be read 4/8 with lags 398/608/1036/6527 s and three tips inside its final 17 min; wave-28's cannot be read at all. The lander's release trigger for this pass (stored-order drain of the FIFO queue is the in-repo mechanism, `superleader/landing_queue.py:371-378,480,520`, read 2026-12-14) is consistent with the pass, but what it drained is visible only through proxy ages, not tips.

F5. **Wave-28 is the first wave in this seat's family with no relayed hub window - hub timing is NIC by construction, not by oversight.** This brief relays probe facts (claimed20/todo26/blocked13, doubles ..., zero-open git25,31,35,37,39,40,48,50, "verified limit100 at probe", scoped landed >=1786) but no flip window; with no board export in-clone (`burst/supervisor.py:102-106` drops the event `at`), per-row hub order is unassigned and no point lag is quotable. The comparator brackets (113-159 s wave-6b, 175-188 s wave-7, [156,190] s wave-27, all 2026-12-14) bound any inference, and wave-7's measured compression (47 s git span -> 34 s hub window) warns that a 52 s burst does not appear as 52 s on the hub clock even when a window exists.

F6. **The burst arrived on cadence and left the cadence intact.** Idle into wave-28 904 s, start-to-start 917 s, idle out 867 s, start-to-start out 919 s - every interval inside the day's median band (start-to-start median 902.0 s, idle median 888.0 s, 43/53 idles <=907 s). A Feed commit (2 briefs filed, 0 dropped) ran mid-idle at 18:39:35Z. Alarm logic keys on the rhythm (two consecutive missed passes), never on a quiet-looking 52 s window or on sub-rhythm silence.

F7. **The eight refilled seats are the pass's tail, and seat order - not filing order - is the stronger (still weak) inside-pass signal.** Positions 4, 6, 7, 11, 12, 13, 15, 16 (median 11.5 of 16); five of the pass's last eight positions are refilled seats, and the last row is this seat's own predecessor. Cross-reference only (ordering is git35's row `t_26121414223901a1cf` and cycle time is git37's `t_2612141311176c78d6`, both landed in this pass, cited not duplicated): inside the pass, seat-ascending tau is +0.333 (80 concordant, 40 discordant, 120 pairs; adjacent 8/15) while filed-ascending is +0.083 (65/55; adjacent 7/15) and proxy-age-descending +0.05 - at n=16 all are near-noise, and the wave-27 sibling's +0.500 filed concordance at n=8 does not reproduce here. The pass drains roughly older-work-first only in aggregate; no in-clone key orders its 16 verdicts.

F8. **The git clock times LANDED verdicts only, and this pass's aftermath is still open.** FIX/HELP verdicts inside the pass would leave no commit (0/131 FIX-subject commits on 2026-12-14, `tests/test_git37_batch_verdict_spread_1214.py:204`, 2026-12-14) and per-row READY seconds are NIC. Verified at this HEAD: zero commits from the eight refilled seats between the pass end (18:29:30Z) and HEAD (20:28:49Z) across 40 intervening row commits - the seats this fill refills were empty when it probed, and stayed empty through the freeze. This row itself filed 844 s (14.1 min) after the pass end (tier D), against git25's measured refill bands (leader batches 146-384 s, commit->hub bracket 465-698 s, feed-soon median 588 s, `studies/git25-refill-lag-wave-1214.md:110-113`, 2026-12-14): a replacement row filed by a fill outranks those leader-batch bands, which is expected and stated rather than smoothed over.

## Ranked recipe: verdict-cluster timing rule for the wave-28 batches (scored; winner named)

Weights: evidence strength 0.40, measurability 0.25, cost 0.20, misreading risk (5 = safest) 0.15. Scores 1-5.

| Rank | Rule | Deciding numbers | Ev | Me | Co | Ri | Weighted |
|---|---|---|---|---|---|---|---:|
| 1 (WINNER) | **Report every lander pass as ONE burst with the fixed card - start (git clock), n with the counting set named, span, median gap, max gap + position, gaps >30 s count, idle since previous pass end, hub window width or NIC, filed spread - and split only by a break band the pass's own gaps force.** | Wave-28 card: 18:28:38Z, n=16 (A) / 15 (B), span 52 s, median 3.0 s, max 9 s @ 0.857, 0 gaps >30 s, idle in 904 s, hub window NIC (not relayed), filed spread 4:44:23. One cluster at every break from 6 s to 900 s (>150x stability); the only splits (brk>5 s: 6/7/3; brk>6 s: 13/3) are forced by the 6 s and 9 s gaps (2026-12-14, HEAD `0c06987476a`). | 5 | 5 | 5 | 5 | **5.00** |
| 2 | **When a brief relays no hub window, mark hub NIC and bound lag statements with dated comparator brackets; never borrow another wave's window.** | No wave-28 window in this brief; NIC 16/16 per-row hub seconds; comparator brackets 113-159 s (wave-6b), 175-188 s + 27.7% compression (wave-7), [156,190] s (wave-27), all 2026-12-14; a 52 s span inherits no anchor. | 5 | 5 | 5 | 4 | **4.80** |
| 3 | **Report the cohort as a queue drain: distinct fills, filed spread and proxy-age median ride on the card; state how long the lander held the work.** | 15 study rows / 10 fills / 1 plan label, filed spread 4:44:23, proxy ages 5483-22530 s median 15490.5 s (4.30 h) inside a 52 s span; builder tips 0/16 NIC (wave-27 comparator 4/8, median lag 822 s). | 5 | 5 | 4 | 5 | **4.80** |
| 4 | **Rank pass health by density and gap shape, never by n alone: s/row, max gap, max-gap position, gaps >30 s, counting set named.** | Wave-28 is the day's third-largest pass (n=16, since 04:56Z) but only mid-dense (3.250 s/row vs wave-27 1.625) and loose at the tail (max 9 s vs 3 s); 16 passes have n>=8 with median span 51 s, so n=8+ alone says nothing (2026-12-14). | 5 | 4 | 4 | 5 | **4.55** |
| 5 | **Treat sub-rhythm silence and tail gaps as normal; alarm on the rhythm - two consecutive missed passes, never a fixed threshold.** | Idle in 904 s, start-to-start 917 s, idle out 867 s, start-to-start out 919 s vs day medians 888.0/902.0 s (n=53, 43/53 <=907 s); a Feed commit ran mid-idle at 18:39:35Z; duty 4.135% day-wide (2026-12-14). | 5 | 4 | 5 | 4 | **4.65** |
| 6 (REJECTED) | **Quote a per-row hub lag or hub order for wave-28.** | No window relayed, no board export in-clone, `notes_of` drops `at` (16/16 NIC); the only dated hub figures for this pass are comparator brackets from other waves. | 5 | 1 | 4 | 1 | **2.05** |
| 7 (REJECTED) | **Split a >150x-stable pass into sub-batches by default, or read its tail gap as a stall.** | One cluster at every break band 6-900 s; the 9 s tail gap is 0.30x the 30 s alarm band and the next pass followed 867 s later, on cadence (day idle median 888 s). | 4 | 5 | 5 | 1 | **3.20** |

Winner: rule 1, with rules 2 and 3 as its mandatory companions - the card is printable from `git log --first-parent` alone, and the two companions keep hub timing honest and the cohort's age visible. Measurable check for the winner's follow-up row: at the next freeze, recompute passes at >120 s from board-row commits; the rule reproduces iff every pass prints the card with its counting set named, hub fields print `NIC` when no window is relayed (never a borrowed one), and a recomputation at that HEAD reproduces wave-28's committer table exactly (as the 16-row table reproduces here at `0c06987476a`, 2026-12-14).

## Limits / unscanned scope

- **Per-row hub verdict seconds are NIC for 16/16.** No board export in this clone; `burst/supervisor.py:102-106` drops the event `at`; this brief relays no wave-28 hub window. All hub comparisons here are comparator citations; per-pass hub spans, per-seat hub order and per-pass lag for wave-28 are unscanned.
- **Builder tips are NIC for 16/16** (no pre-squash object reachable at this HEAD). Whether the 16 tips were never pushed under row-naming subjects or were garbage-collected after the squash is unscanned; wave-27's 4/8 readability is a comparator, not a wave-28 measurement.
- **Committer order is a proxy for judge order**, the only measured per-row order in-clone; FIX/HELP verdicts inside the pass are invisible (0/131 FIX-subject commits on 2026-12-14, git37 carrier, 2026-12-14).
- **Tier D filing decode** carries any row-id decode error; proxy ages are upper bounds on READY age and are never labelled READY ages.
- **Tier B relay, not re-measured:** the probe facts (claimed20/todo26/blocked13, doubles git1,2,9,10,13,14,16,19,21,24,27,41,42, zero-open git25,31,35,37,39,40,48,50, "verified limit100 at probe", scoped landed >=1786) and the eight-seat allocation. The phrase "emptied by routing-out/lease expiry" is quoted verbatim and not re-derived: the in-clone emptying event for all eight seats is the wave-28 landing itself, and no routing-out or lease-expiry record for them is readable here.
- **The census counts git-clock trains, not hub flip batches.** Clustering row commits at a gap >120 s splits a hub batch that internal-silences into several passes (an upper count of hub flips); 54 is therefore an upper count at this HEAD, over the stated window 2026-12-14T04:41:41Z-20:28:49Z. The 04:41:41Z-18:13:34Z overlap reproduces the wave-27 study's census exactly (270 rows, 45 passes, medians identical), which bounds that upper count against an independent freeze.
- **n=16 in one pass, one clone, one day (2026-12-14).** The 120 tau pairs and the 9 s tail gap are descriptive, not statistical; one more 52 s pass could move every median. The day census and rhythm vector come from the same single day.
- **The pass's aftermath is unscanned by construction.** The pass sits 2 h before HEAD at write time; whether any of the 16 rows was later re-landed, reworked or FIXed - and what the refill of these eight seats (including this row) produced - is after this freeze. Verified at this HEAD only: no commit from the eight seats between 18:29:30Z and 20:28:49Z.
- **External lander unscanned.** The burst lander implementation is not in this repo; queue citations describe the in-repo pass only (`superleader/landing_queue.py:371-378,480,520`, read 2026-12-14).
- **Sibling rows cited, not duplicated.** Wave-28 ordering inside the pass is git35's row `t_26121414223901a1cf` (position 7); claimed->land cycle time is git37's `t_2612141311176c78d6` (position 4) and git39's `t_261214141059608313` (position 15); FIX->LANDED recovery is git48's `t_261214142244e54f2e` (position 12); FIX->READY->LANDED paths are git50's `t_261214121402f077e5` (position 13); seat pace is git25's `t_261214162600f57636` (position 11); blocked-seat recovery is git40's `t_261214141100335d2d` (position 6) and git37's; my own predecessor `t_261214132047922b22` (wave-12 cluster timing, position 16) and git17's wave-7 row `t_261214121345d41c53` (position 8, the wave-7 companion study whose own burst it measured at 11:58Z) supply the method and the compression comparator. No other row's measurement is recomputed here beyond the shared committer table and the overlap cross-check.
- **Delivery form:** this file is the only change; the pre-existing harness `opencode.json` edit is restored before commit and is never staged.

## Sources (dated; reference date 2026-12-14)

Age classes per `tools/study_freshness_check.py` (60-day tool/data class, 2-year method class; `:30,65-77,191-197`, read 2026-12-14): tool rows within 60 days of 2026-12-14 (after 2026-10-15); method rows within 2 years (after 2024-12-14); proven math flagged and excluded from the count.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's brief (fill8 cycle434, allocation git31 verdict-cluster-timing-wave28; row `t_2612141843346b5b47`): eight seats git25,31,35,37,39,40,48,50 emptied with "no git landing since BASE", "verified limit100 at probe"; probe claimed20/todo26/blocked13, doubles git1,2,9,10,13,14,16,19,21,24,27,41,42, zero-open git25,31,35,37,39,40,48,50, scoped landed >=1786 | 2026-12-14 | tool (row brief) | Cohort definition, probe counts, no-window fact |
| S2 | `git log --first-parent --format=%H\|%h\|%cI\|%aI\|%an\|%s` at HEAD `0c06987476aad44e225b686c2ef69da8f5500cf0` (committer 2026-12-14T15:28:49-05:00 = 20:28:49Z), measured 2026-12-14: 326 board-row commits 04:41:41Z-20:28:49Z, 54 passes at gap >120 s, 16 contiguous wave-28 row landings 18:28:38-29:30Z, 0 merges since 00Z, author==committer 16/16, start-to-start median 902.0 s (n=53), idle median 888.0 s (n=53), duty 4.135% (2350/56828 s), pooled gaps n=272 median 4.0 s max 96 s | 2026-12-14 | tool (git measurement) | Every tier-M second, burst card, census, rhythm, sensitivity |
| S3 | `git show --stat` per wave-28 commit (one file each, 152-470 insertions; the plan row 2 files) and `git merge-base --is-ancestor` against `main` and `origin/main` (16/16 both), measured 2026-12-14 | 2026-12-14 | tool (git measurement) | Cohort identity, immutability of seconds, one-file hygiene |
| S4 | `git log --all --grep=<row>` and `git branch -a --contains` for the 16 wave-28 row ids, measured 2026-12-14: no pre-squash object reachable for any row (0/16); post-pass seat scan: 0 of 8 seats commit again through 20:28:49Z | 2026-12-14 | tool (git measurement) | Builder-tip clock 0/16; zero-open verification of the 8 seats |
| S5 | `studies/git31-verdict-cluster-timing-wave12-1214.md` (2026-12-14): this seat's direct predecessor - 17 s train + 2672 s straggler, relayed-clock offsets +154..+177/-2488 s, 3/7 relayed seats wrong | 2026-12-14 | method | Same-seat method continuity, relayed-clock distrust |
| S6 | `studies/git49-verdict-cluster-timing-wave27-1214.md` (2026-12-14): wave-27 card 8 rows 18:13:21-34Z, hub 18:16:10-31Z, median gap 2.0 s, max 3 s @ 0.50, idle 898 s, pairing width 34 s, filed spread 4:21:57, builder tips 4/8 lags 398/608/1036/6527 s, day census 270 rows/45 passes | 2026-12-14 | method | Direct comparator; overlap cross-check reproduced exactly |
| S7 | `studies/git17-verdict-cluster-timing-wave7-1214.md` (2026-12-14): n=15 train 11:58:01-48Z, span 47 s, gaps median 2.0 s max 10 s @ 0.154/0.308, hub displaces git 188/175 s and compresses 47 s to 34 s (27.7%); its row `t_261214121345d41c53` is wave-28 position 8 | 2026-12-14 | method | Head-gap comparator, compression effect, cross-landed sibling |
| S8 | `studies/git23-verdict-cluster-timing-wave6b-1214.md` (2026-12-14): n=13 in three bursts 75/35/9 s, pooled median gap 7.0 s max 52 s, duty 6.66%, start-start 890/887 s, hub offsets 113-159 s | 2026-12-14 | method | Hub-lag bracket, multi-burst comparator |
| S9 | `tests/test_git31_batch14_verdict_order_1214.py` (2026-12-14): batch14 train n=14, 30 s span, 2 s metronome, hub/commit span ratio 1.00, pairing width 60 s > 30 s span, `hub order: unassigned` rule `:243` | 2026-12-14 | method | Same-seat pacing carrier, pairing-width discipline |
| S10 | `tests/test_git2_batch_landed_order_1214.py` (2026-12-14): committer-proxy label `:128-134`, hub-bound/pairing-width method `:212-220`, day-batch tau values | 2026-12-14 | method | Proxy labelling, hub-bound method |
| S11 | `tests/test_git37_batch_verdict_spread_1214.py` (2026-12-14): git clock is LANDED-only, 0/131 FIX-subject commits on 2026-12-14 `:204`; break thresholds 120/300/900 s `:157-158` | 2026-12-14 | method | Verdict-scope limit, sensitivity bands |
| S12 | `studies/git25-refill-lag-wave-1214.md` (2026-12-14): leader recent-batch refill lag 259 s (146-384 s) `:113`, feed-soon median 588 s (n=16) `:110`, commit->hub bracket 465-698 s `:91` | 2026-12-14 | method | Refill-lag comparator for this row's 844 s filing leg |
| S13 | `superleader/ready_note.py` (kinds READY :96-97, LANDED :98-99, FIX :102-103; `parse` returns kind/branch/sha/text :130; READY format :65) and `burst/supervisor.py` (`notes_of` drops the event `at` :104; IDLE_S :32, NAP_S :33, CLAIM_STATUS :38), read 2026-12-14 | 2026-12-14 | tool | Verdict vocabulary; why hub/READY seconds are NIC |
| S14 | `superleader/landing_queue.py` (enqueue appends :371-378, dequeue `pop(0)` :480, `sort` stripped at :520 - no reorder in module), read 2026-12-14 | 2026-12-14 | tool | Stored-order mechanism behind a drain burst |
| S15 | `studies/lander-wave-batching-1210.md` (2026-12-11): cluster = maximal run gaps <=120 s :104-108; break rule :164 | 2026-12-11 | method | Cluster band |
| S16 | `tools/study_freshness_check.py` (60-day tool / 2-year method classes :30,65-77; CLI :191-197; `tools/test_study_door.py` absent, `ls tools/` this run), read 2026-12-14 | 2026-12-14 | tool | Dated-source discipline, form note |

Dated tally: S1-S16 = 16 dated sources, 2026-12-11 to 2026-12-14 (tool rows inside the 60-day class; method rows inside the 2-year class at reference date 2026-12-14). Proven math flagged and excluded from the count: median/mean of a gap list; CV = population standard deviation / mean; max-gap position = argmax index/(n_gaps-1); s/row = span/n; duty = sum of pass spans / reported window; Kendall tau = (concordant-discordant)/(concordant+discordant), used only in the F7 cross-reference; the counting-set deltas between cohort A and B; and the row-id filing decodes.

## CHECK

Brief CHECK: `test -f studies/git31-verdict-cluster-timing-wave28-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git31-verdict-cluster-timing-wave28-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git31-verdict-cluster-timing-wave28-1214.md --today 2026-12-14` (expect exit 0, no STALE line).

Suite: `python3 -m pytest -q` in this worktree at HEAD `0c06987476a`, measured before this write by the checker sub-agent - pass count carried on this row's RESULT line.

Scope: this row's committed diff is only `studies/git31-verdict-cluster-timing-wave28-1214.md`; the harness `opencode.json` modification present before this row's first edit is outside this brief, is restored before commit, and is never staged.

## FILES

studies/git31-verdict-cluster-timing-wave28-1214.md (new, this file only)

---

*Study conducted 2026-12-14, reference date 2026-12-14.*