# git49 verdict-cluster-timing-wave27 1214: verdict cluster timing inside the wave-27 batch (hub 18:16:10-31Z, git clock 18:13:21-34Z)

Study date: 2026-12-14

Slug: `git49-verdict-cluster-timing-wave27-1214` · Seat: git49 · This row: `t_261214182124cd53b3` (SL-GOAL fill8 cycle432; allocation git49 verdict-cluster-timing-wave27) · Scope: for the lander pass this brief names as the wave-27 window (hub 2026-12-14T18:16:10-31Z, 21 s, the eight landings that emptied seats git11, git20, git24, git26, git32, git43, git46, git49; proofs PASS) - git46 `t_2612141214002419f6`, git24 `t_2612141213522ba007`, git26 `t_2612141540377b13bb`, git11 `t_2612141422306a73d6`, git49 `t_261214131120813b49`, git32 `t_26121413403841392c`, git43 `t_261214144037d55930`, git20 `t_26121416354964cd14` - how are the verdicts clustered in time: burst span, inter-verdict gaps and their positions inside the burst, sub-batch structure, inter-pass rhythm on either side, the builder-tip clock that fed the burst, the cohort's filed/fill composition, and how far the hub clock distorts all of it. Deliverable: this file only - question, method (row sets + time fields, bands), results table (n + medians/rates), ranked recipe with deciding numbers, limits/unscanned scope, >=5 dated citations.

FILES: studies/git49-verdict-cluster-timing-wave27-1214.md (new; this file only)

Stand-down (measured 2026-12-14 before this write): `studies/git49-verdict-cluster-timing-wave27-1214.md` absent; brief CHECK red on the absent file. The pre-existing harness `opencode.json` modification (present before this row's first edit, measured 2026-12-14) is outside this brief, is restored before commit, and is never staged.

## STUDY note (FIRST-GO, written before the first body line)

- **ASKS:** One new file answering, with dated evidence and a ranked rule: inside the wave-27 batch (the hub flip at 2026-12-14T18:16:10-31Z that landed the 8 study rows emptying seats git11,20,24,26,32,43,46,49, git clock 2026-12-14T18:13:21-34Z), how are the verdicts timed - burst span, inter-verdict gaps and where the long gaps sit, sub-batch structure, inter-pass rhythm on either side, the builder-tip clock that fed the burst, the cohort's filed/dispatch composition, and how much the hub verdict clock distorts that timing.
- **BEST:** Extend, do not rebuild. The cluster rule (maximal run, gaps <=120 s), the gap-position/CV/duty/s-per-row arithmetic, the two-clocks discipline and the `hub order: unassigned` bound are owned by my own carrier `tests/test_git23_verdict_cluster_timing_1214.py` (2026-12-14; 07:00-09:30Z n=53, 8 clusters, start-start median 876 s, idle median 818 s, duty 9.9%, 45 gaps median 6 s max 82 s) and by the wave-6b and wave-11 predecessors (`studies/git23-verdict-cluster-timing-wave6b-1214.md` n=13; `studies/git49-verdict-cluster-timing-wave11-1214.md` n=4, this seat's own wave-11 row, which landed inside this same burst). Ordering inside the batch is git43's landed row `t_261214144037d55930`; claimed->land cycle time is git11's `t_2612141422306a73d6`; both landed in this pass and are cited, not duplicated. Gap owned here: wave-27 is the largest all-study single burst measured at one pass with **one row per seat** (8 seats, 8 rows, 13 s), and it is the first burst where the **builder-tip clock is partly readable in-clone** (4/8 rows carry a pre-squash object naming the row) - so the first questions measurable here are (a) does a dense burst hold a sub-batch structure or drain as one even stream, (b) is the burst a dispatch batch or a queue drain of a day-long backlog, (c) what did the lander have waiting when it released 8 verdicts in 13 s, and (d) does a hub window wider than the burst span finally give a measurable bound on per-row relay lag.
- **DATA:** Measured 2026-12-14 in this worktree at HEAD `e572c23323b4a1d6bacb42c676a80880c77239b3` (committer 2026-12-14T13:13:34-05:00 = 18:13:34Z, the wave-27 burst's own last commit): stdlib `datetime`/`statistics` over `git log --first-parent --format=%H|%h|%cI|%aI|%an|%s` (500 commits; one committer offset in the window, `-05:00`, converted to UTC; the 8 wave-27 squashes are first-parent contiguous with no intervening commit; `git rev-list --merges --since=2026-12-14T00:00:00Z HEAD` = 0; author==committer 8/8 in the cohort), `git show --stat` per row (1 file each), `git log --all --grep=<row>` plus `git branch -a --contains` (pre-squash objects and branches), and row-id filing decode (tier D). Hub window 18:16:10-31Z, the probe facts (claimed7 / todo40 / blocked13, doubles git1,2,9,10,13,14,16,19,21,27,40,41,42, zero-open git11,20,24,26,32,43,46,49, scoped landed >=1786, 8 new since 18:11:38Z) and the 8-row batch definition are tier B (this row's brief). Per-row READY/FIX/LANDED note seconds and per-row hub verdict seconds are not in this clone - `burst/supervisor.py:102-106` `notes_of` returns only `{by, note}` and drops the event `at` (read 2026-12-14) - so true READY age is NIC, never imputed. FIX/HELP verdicts in the pass leave no commit (git clock is LANDED-only: 0/131 FIX-subject commits on 2026-12-14, `tests/test_git37_batch_verdict_spread_1214.py`, read 2026-12-14).
- **PLAN:** (1) stand-down above; (2) fix the wave-27 burst by first-parent contiguity at HEAD and verify no merge or non-row commit interrupts the eight row landings; (3) tabulate per-row seat/filed/commit/hash/proxy age/fill id and the per-row file count; (4) burst statistics: span, gaps, median/mean, max + position, CV, <=10 s and >30 s rates, s/row, plus the sub-cluster split at brk>2 s; (5) cluster the day 04:41-18:13Z at >120 s and tabulate the pass census, rhythm (start-start/idle), duty and pooled gaps with the >120 s break-band sensitivity of the burst; (6) read the builder-tip clock for all 8 rows (pre-squash objects, branch tips, lag to squash); (7) bound hub distortion from the relayed window, the span and the day's measured offset brackets; (8) reconcile against my wave-11 and wave-6b predecessors, the git23/git37 carriers and the git2 hub-bound method; (9) ranked recipe by deciding numbers; (10) brief CHECK + freshness + full suite via the checker sub-agent; (11) commit only this file by explicit path.
- **DONE-10/10:** file exists non-empty; brief CHECK dated-count >= 5; question/method/results/ranked-recipe/limits all present with named row ids and timestamps; `git status` shows only this study file; full suite green.

Note on form: the kit preamble names `tools/test_study_door.py` as the FIRST-GO check; that path does not exist in this clone (measured 2026-12-14: `ls tools/` lists only `study_freshness_check.py`, corroborated at `studies/git14-help-escape-resolution-rate-wave15-1214.md:10-13`), so the house substitute used here and by the sibling 1214 studies is this embedded STUDY note plus the brief CHECK and the freshness tool; no door pass is claimed.

## Question

For the lander pass the brief names as the wave-27 window (hub 2026-12-14T18:16:10-31Z, tier B) - the eight study-row landings that emptied seats git46, git24, git26, git11, git49, git32, git43 and git20 - how are the verdicts clustered in time: burst span, inter-verdict gaps and where the long gaps sit inside the burst, whether the burst holds sub-batches, the inter-pass rhythm on either side, what the builder-tip clock says the burst drained, how the cohort's filed times and dispatch fills are distributed across a 13 s span, and how much the hub verdict clock distorts that timing? A "verdict" here is the kit's own note vocabulary - READY/FIX at the gate, LANDED at the hub (`superleader/ready_note.py:96-102` kinds READY :96-97, LANDED :98-99, FIX :102-103; READY format :65, read 2026-12-14) - and on the git clock only LANDED verdicts are visible. Bands, fixed before results (2026-12-14, predecessor bands): cluster = maximal run whose successive committer gaps are all <=120 s (the `studies/lander-wave-batching-1210.md` rule, 2026-12-11); inter-pass idle = previous pass end to next pass start; max-gap position = argmax index / (n_gaps-1), 0 = head, 1 = tail; CV = population standard deviation / mean; s/row = span / n; duty = sum of pass spans / (first row commit to last row commit of the day); cohort A = the 8 study-row landings; cohort B = all row landings in the pass (identical to A here: no non-study row commit sits inside the 13 s span); context set = every first-parent row commit of 2026-12-14Z.

## Method

Row sets and clocks, never conflated (all UTC; tier M = measured in-clone git, tier B = brief/hub relayed, tier D = row-id decode, tier NIC = not in clone):

- **Cohort A (primary, n=8):** the eight study-row landings the brief names as emptying seats git11,20,24,26,32,43,46,49. First-parent positions at HEAD `e572c23323b4`: `ef1298b` 18:13:21Z, `39d7250` 18:13:22Z, `b751c51` 18:13:24Z, `425f620` 18:13:26Z, `981e4d9` 18:13:29Z, `2b3f437` 18:13:30Z, `97e3067` 18:13:32Z, `e572c23` 18:13:34Z - contiguous, each row landing exactly one file (`git show --stat`: 292/270/411/492/183/346/161/405 insertions), no merge and no Feed or non-study row commit inside the span.
- **Committer order (tier M, primary):** `git log --first-parent` committer time, `-05:00` offset converted to UTC, at HEAD `e572c23323b4` (committer 2026-12-14T13:13:34-05:00 = 18:13:34Z). The only measured per-row order in-clone; used as proxy for landed (judge) order, labelled as such (the git2 discipline, `tests/test_git2_batch_landed_order_1214.py:128-134`, 2026-12-14).
- **Filed time (tier D):** row-id decode, chars 2-13 as YYMMDDHHMMSS UTC. A forward clock for identification; the claimed->land cycle-time question it feeds is git11's row `t_2612141422306a73d6`, not this one.
- **Proxy age (Clock P):** `filed -> commit` seconds per row. An upper bound for true READY age (it contains claim+build+queue legs), never labelled READY age itself.
- **Builder-tip clock (Clock B, new here):** pre-squash object naming the row (`git log --all --grep=<row>`, branch membership via `git branch -a --contains`), its committer time, and its lag to the row's squash commit. Readable 4/8 (see Results); NIC 4/8, never imputed.
- **Hub clock (tier B):** the single relayed flip window 18:16:10-31Z (width 21 s) quoted verbatim from the brief. Per-row hub verdict seconds are NIC.
- **Tier NIC:** true READY->LANDED per row and FIX/HELP verdicts inside the pass (`burst/supervisor.py:102-106` drops event `at`; 0/131 FIX-subject commits on 2026-12-14 per the git37 carrier), per-row hub verdict order, and 4/8 builder tips. Never imputed.

Derived fields: inter-verdict gap = successive committer difference inside a pass; span = last minus first; max-gap position = index/(n_gaps-1); CV = pstdev/mean; s/row = span/n; duty = sum of pass spans / (first to last row commit of the day); pairing width = hub window width + commit span (the git2 hub-bound method, `tests/test_git2_batch_landed_order_1214.py:212-220`); Kendall tau = (concordant-discordant)/(concordant+discordant), used only in the F8 cross-reference line. Sensitivity breaks (fixed before results): 2, 3, 4, 5, 10, 30, 120, 300, 600, 900 s.

## Results

### Wave-27 pass rows in committer order (tier M/D, measured 2026-12-14, HEAD `e572c23323b4`)

| Pos | Seat | Row | Filed (D) | Commit (M, UTC) | Hash | Proxy age (s) | Dispatch fill | Files |
|---:|---|---|---|---|---|---:|---|---:|
| 1 | git46 | t_2612141214002419f6 | 2026-12-14T12:14:00Z | 18:13:21Z | `ef1298b` | 21561 | fill23-cycle396 | 1 (292 ins) |
| 2 | git24 | t_2612141213522ba007 | 12:13:52Z | 18:13:22Z | `39d7250` | 21570 | fill23-cycle396 | 1 (270 ins) |
| 3 | git26 | t_2612141540377b13bb | 15:40:37Z | 18:13:24Z | `b751c51` | 9167 | fill5-cycle417 | 1 (411 ins) |
| 4 | git11 | t_2612141422306a73d6 | 14:22:30Z | 18:13:26Z | `425f620` | 13856 | fill6-cycle409 | 1 (492 ins) |
| 5 | git49 | t_261214131120813b49 | 13:11:20Z | 18:13:29Z | `981e4d9` | 18129 | fill3-cycle402 | 1 (183 ins) |
| 6 | git32 | t_26121413403841392c | 13:40:38Z | 18:13:30Z | `2b3f437` | 16372 | fill4-cycle405 | 1 (346 ins) |
| 7 | git43 | t_261214144037d55930 | 14:40:37Z | 18:13:32Z | `97e3067` | 12775 | fill2-cycle411 | 1 (161 ins) |
| 8 | git20 | t_26121416354964cd14 | 16:35:49Z | 18:13:34Z | `e572c23` | 5865 | fill3-cycle422 | 1 (405 ins) |

Hub window 18:16:10-31Z (tier B, brief) minus committer time: +169, +168, +166, +164, +161, +160, +158, +156 s at the window's start edge, and +190, +189, +187, +185, +182, +181, +179, +177 s at its end edge. Position 5 is this seat's own wave-11 predecessor row (`t_261214131120813b49`, `981e4d9`) and position 7 is git43's wave-17 ordering row (`t_261214144037d55930`, `97e3067`) - both cited as comparators, neither re-measured here beyond this table.

### Burst card, one counting set (tier M, measured 2026-12-14)

| Set | n | Start (UTC) | Span (s) | Gaps (s) | Median (s) | Mean (s) | Max (s) | Max position | CV | <=10 s | >30 s | s/row |
|---|---:|---|---|---:|---|---:|---:|---|---:|---:|---:|---:|
| Cohort A (study rows) | 8 | 18:13:21Z | 13 | 1, 2, 2, 3, 1, 2, 2 | 2.0 | 1.857 | 3 | 0.50 | 0.344 | 7/7 (100%) | 0 | 1.625 |
| Cohort B (all row landings) | 8 | 18:13:21Z | 13 | 1, 2, 2, 3, 1, 2, 2 | 2.0 | 1.857 | 3 | 0.50 | 0.344 | 7/7 (100%) | 0 | 1.625 |

Cohort A = cohort B: no non-study row commit and no Feed commit sits inside the 13 s span, so the counting-set caveat that split wave-11's statistics (git7's plan row at 12:58:07Z) does not apply here - the two sets read identically.

### Sub-batch structure inside the burst (tier M, measured 2026-12-14)

| Break band | Clusters | Sizes |
|---|---:|---|
| >2 s | 2 | 4, 4 |
| >3 s to >900 s | 1 | 8 |

The burst is **one cluster for every break band from 3 s to 900 s** (a >300x stability band) and splits exactly once, at brk>2 s, into two four-row sub-clusters separated by the single widest gap of the burst (3.0 s, index 3/6 = position 0.50, the exact midpoint):

| Sub-cluster | Rows (seats) | Span (s) | Gaps (s) | Filed median (D) | Proxy-age median (s) |
|---|---|---:|---|---|---:|
| A 18:13:21-26Z | git46, git24, git26, git11 | 5 | 1, 2, 2 | 13:18:15Z | 17708 |
| B 18:13:29-34Z | git49, git32, git43, git20 | 5 | 1, 2, 2 | 14:10:37Z | 14574 |

Both halves are internally identical in shape (span 5 s, gaps 1/2/2); they differ only in age - sub-cluster A is the older-filed half (median filed 13:18:15Z vs 14:10:37Z) and the higher-proxy half (17708 s vs 14574 s) - and it drains first.

### Day flip census and pass cards (tier M, measured 2026-12-14, HEAD `e572c23323b4`; 270 row commits)

| Measure | Value |
|---|---:|
| Flip passes (row-commits clustered at gap >120 s) | 45 |
| Passes with n=1 / n=2 | 6 / 6 |
| Median pass size | 4.0 (sizes 1..25) |
| Passes with n==8 / n>8 | 6 / 7 |
| Multi-row passes | 39 |
| Pass sizes n>=8 | 25, 25, 8, 8, 8, 8, 14, 11, 11, 14, 15, 8, 8 (13 passes) |
| Median commit span, passes n>=8 | 60.0 s |
| Start-to-start (s), n=44 | median 901.5, min 778, max 3586 |
| Idle end-to-start (s), n=44 | median 882.5, min 367, max 3586 |
| Idle intervals <=907 s | 35/44 = 79.5% |
| Duty (2133 s of 48713 s) | 4.379% |
| Pooled in-pass gaps (n=225) | median 5.0 s, mean 9.48 s, max 96 s |
| Gaps >30 s | 15/225 = 6.7% |

Wave-27 sits at the dense end of that census by every reading that accounts for size:

| Rank read | Passes n>=6, best to worst (top 4) |
|---|---|
| s/row (density) | 18:13:21 **1.625** (n=8) · 05:57:42 1.833 (n=6) · 14:13:04 2.000 (n=6) · 13:13:16 2.429 (n=7) |
| max in-pass gap | 18:13:21 **3 s** (n=8) · 05:57:42 4 s (n=6) · 09:57:56 5 s (n=14) · 12:28:08 6 s (n=6) |
| passes with n>=6 and every gap <=3 s | 18:13:21 only (1/19) |

Only the day's small point passes read denser (14:28:05 n=2 0.500, 16:28:12 n=3 1.000, 17:58:20 n=3 1.000, 06:57:52 / 12:43:04 / 14:43:07 n=2 1.500, 12:58:03 n=4 1.500). Gap tightening continued across the day: pooled in-pass gap median by 2 h band 9.0 (04-06Z, max 88) -> 7.0 (06-08, max 82) -> 4.0 (08-10, max 96) -> 5.5 (10-12, max 52) -> 2.0 (12-14, max 11) -> 2.0 (14-16, max 5) -> 2.0 (16-18, max 7), with >30 s gaps 7, 2, 4, 2, 0, 0, 0 per band - no gap over 30 s since the 10-12Z band.

### Inter-pass rhythm either side of wave-27 (tier M, measured 2026-12-14)

| Pass start (UTC) | n | Span (s) | Gaps inside pass (s) |
|---|---:|---:|---|
| 14:13:04Z | 6 | 12 | 5, 2, 2, 2, 1 |
| 14:28:05Z | 2 | 1 | 1 |
| 14:43:07Z | 2 | 3 | 3 |
| 15:28:14Z | 5 | 10 | 2, 3, 3, 2 |
| 15:43:16Z | 3 | 8 | 3, 5 |
| 16:13:22Z | 4 | 10 | 2, 1, 7 |
| 16:28:12Z | 3 | 3 | 1, 2 |
| 16:43:40Z | 1 | 0 | - |
| 16:58:34Z | 1 | 0 | - |
| 17:58:20Z | 3 | 3 | 1, 2 |
| **18:13:21Z (wave-27)** | **8** | **13** | **1, 2, 2, 3, 1, 2, 2** |

The ten start-to-start intervals of this 14:00-18:13Z window (s): 901, 902, 2707, 902, 1806, 890, 928, 894, 3586, 901 - median 902 s against the day-wide median 901.5 s. The idle into wave-27 is 898 s (14m58s), inside the day's normal band (idle median 882.5 s, 35/44 intervals <=907 s) and just 1 s off the median. The three long start-to-start intervals of this window (2707, 1806 and 3586 s) precede the 15:28Z, 16:13Z and 17:58Z passes, not wave-27: the burst arrived on cadence, not after a stall. Window duty 14:00-18:13Z: 63 s of 14430 s = 0.437% (day-wide 4.379%).

### Builder-tip clock feeding the burst (tier M, measured 2026-12-14)

| Row (seat) | Pre-squash object | Its committer time (UTC) | Lag to squash (s) | Reachable from |
|---|---|---|---:|---|
| t_261214144037d55930 (git43) | `23de405` | 18:06:54Z | 398 | `burst/t_261214144037d55930` (re-land commit) |
| t_261214131120813b49 (git49) | `bdf1566` | 18:03:21Z | 608 | `burst/t_261214131120813b49` (branch tip) |
| t_2612141214002419f6 (git46) | `97e8953` | 17:56:05Z | 1036 | `burst/t_2612141214002419f6` (branch tip) |
| t_2612141213522ba007 (git24) | `9931dc2` | 16:24:35Z | 6527 | `remotes/origin/burst/t_2612141213522ba007` ("the agent left these changes uncommitted") |
| other 4 rows (git26, git11, git32, git20) | none | - | NIC | only the squash names the row |

Readable **4/8** (50%), median lag 822 s (398/608/1036/6527); the three short lags (398, 608, 1036 s) all come from objects committed in the 17:56:05-18:06:54Z window - inside the 17 min that immediately precede the burst. The 8 squashes form a linear single-parent chain (`ef1298b -> 39d7250 -> b751c51 -> 425f620 -> 981e4d9 -> 2b3f437 -> 97e3067 -> e572c23`, first-parent contiguous), so the burst is one sequential lander pass, not eight parallel lands.

### Hub verdict clock vs git clock (tier B vs tier M, measured 2026-12-14)

| Edge | Git time (M) | Hub window (B) | Offset (s) |
|---|---|---|---:|
| Position 1 (git46) | 2026-12-14T18:13:21Z | 18:16:10-31Z | [169, 190] |
| Position 5 (git49) | 18:13:29Z | same window | [161, 182] |
| Position 8 (git20) | 18:13:34Z | same window | [156, 177] |
| Whole burst | span 13 s | width 21 s | pairing width 34 s |

The window is quoted verbatim from the brief (offset suffix included). It is **8 s wider than the burst it records** (21 s vs 13 s), so either the per-row relay lag varies by at least 8 s inside a single burst or the flip record is coarse at second resolution; both readings forbid a point lag. The pairing width (window + span = 34 s) is 2.62x the span, so every permutation of the eight verdicts is consistent with the hub record and **per-row hub order is unassigned**. The lag band [156, 190] s sits inside git37's fastest day bracket [123, 242] s and above wave-11 (112-118 s), wave-6b (113-159 s) and wave-5 ([132, 173] s).

### Cohort composition (tier M/D, measured 2026-12-14)

| Measure | Value |
|---|---:|
| Rows in burst | 8 (all `SL-GOAL study`, no plan/Feed row inside) |
| Distinct seats | 8, one row each: git11,20,24,26,32,43,46,49 |
| Distinct dispatch fills | 7 (fill23-cycle396 twice) |
| Filed spread | 4:21:57 (12:13:52Z -> 16:35:49Z) |
| Proxy ages (s) | 5865, 9167, 12775, 13856, 16372, 18129, 21561, 21570; median 15114 |
| One file per row | 8/8 |
| author == committer | 8/8; merges on the day: 0 |

## Findings

F1. **Wave-27 landed as one 13 s burst of 8 verdicts - the densest pass of the day at every size that can be compared.** Gaps 1/2/2/3/1/2/2 s: median 2.0 s, mean 1.857 s, max 3 s at the exact midpoint (position 0.50), CV 0.344, 100% of gaps <=10 s, 0 gaps >30 s, 1.625 s/row. Against the 13 passes of n>=8 (median span 44 s) and against every pass of n>=6 it is the densest (next best 1.833 s/row at 05:57Z n=6) and the flattest (smallest max gap, 3 s vs 4 s), the only n>=6 pass of the day where every gap is <=3 s (2026-12-14, tier M). It continues the day's density trend: 2026-12-14 pooled gap median fell by 2 h band 9.0 -> 7.0 -> 4.0 -> 5.5 -> 2.0 -> 2.0 -> 2.0 s with the >30 s count 7,2,4,2,0,0,0.
F2. **The burst holds one sub-batch, and it is a double tap, not a stream.** One cluster for every break band from 3 s to 900 s (a >300x stability band, against wave-11's 29x band anchored at 30 s); the single split, at brk>2 s, gives two identical four-row halves (span 5 s, gaps 1/2/2 each) separated by the one 3 s gap at position 0.50. The two halves differ only in age: the older-filed, higher-proxy half (median filed 13:18:15Z, proxy 17708 s) drains first, the younger half (14:10:37Z, 14574 s) second.
F3. **The burst is a queue drain of a day-long backlog, not a dispatch batch.** Eight rows from seven different dispatch fills with a 4:21:57 filed spread and proxy ages 5865-21570 s (median 15114 s) landed inside 13 s, one file per row. Reading "8 rows landed together" as one batch misstates the build history by 4 h 22 min and hides that the lander held ready work for a median 822 s before releasing it.
F4. **The builder-tip clock is readable in-clone for the first time - 4/8, and it explains the burst's wait.** Pre-squash objects name git43 (`23de405`, 18:06:54Z), git49 (`bdf1566`, 18:03:21Z), git46 (`97e8953`, 17:56:05Z) and git24 (`9931dc2`, 16:24:35Z, a salvage of uncommitted work): lags to squash 398, 608, 1036 and 6527 s, median 822 s. The three short lags all sit in the 17:56:05-18:06:54Z window - the lander's 18:13:21Z release came 6-17 min after the tips it drained, and one row's work waited 1h49m more (the 16:24:35Z salvage). The wave-17 predecessor marked builder tips NIC 0/2 at its freeze; the git43 object that answers it did not exist until 18:06:54Z, after that study's HEAD - a NIC can be a "not yet created", not a structural absence.
F5. **The hub window is wider than the burst it records, so hub order is unassigned and hub lag is a band.** 21 s window vs 13 s span: pairing width 34 s (2.62x span), per-row lag band [156, 190] s, and the window exceeding the span by 8 s means per-row relay lag varies by at least 8 s inside one burst. The band is not portable across the day (wave-11 112-118 s, wave-6b 113-159 s, wave-5 [132, 173] s, git37 brackets 123-471 s, all 2026-12-14), so no point lag may ever be quoted.
F6. **The burst arrived on cadence, and the cadence is the fleet's normal state.** Idle into wave-27 = 898 s against the day's idle median 882.5 s (n=44, 35/44 <=907 s); start-to-start median 901.5 s day-wide and 902 s in the 14:00-18:13Z window. Duty fell to 0.437% in that window (63 s of 14430 s) from 4.379% day-wide and 9.9% at the morning carrier's window - under a minute of verdicts per four hours of clock is the terminal state of this rhythm, not a stall.
F7. **The git clock times LANDED verdicts only.** FIX/HELP verdicts inside the pass would leave no commit (0/131 FIX-subject commits on 2026-12-14, git37 carrier) and per-row READY seconds are NIC (`burst/supervisor.py:102-106` drops event `at`, read 2026-12-14). A quiet-looking git pass is not proof of a quiet pass. The in-repo lander queue appends and pops from the front with no sort (`superleader/landing_queue.py` enqueue appends :371-378, dequeue `pop(0)` :480, and `sort` is an explicitly ignored kwarg at :520, read 2026-12-14) - the mechanism consistent with a stored-order drain; the external lander implementation is not in this repo and is unscanned.
F8 (cross-reference, not this row's question): inside the burst, landing order is older-filed-first - filed-ascending tau +0.500 (21 concordant, 7 discordant, 28 pairs), seat-ascending tau -0.071 (13/15), and proxy-age-descending tau is the same +0.500 reading read backwards (age = commit - filed, so the two keys are one measurement, not two: proven arithmetic, not new evidence). +0.500 is the strongest filed-order concordance measured at readable size on this day (wave-2 -0.209 at n=14, wave-6 -0.128 at n=13, wave-7 +0.058 at n=15, wave-4 0.214). The ordering measurement belongs to git43's row `t_261214144037d55930` (landed in this pass); the claimed->land cycle-time measurement to git11's `t_2612141422306a73d6`; neither is duplicated here.

## Ranked recipe: verdict-cluster timing rule for the wave-27 batches (scored; winner named)

Weights: evidence strength 0.40, measurability 0.25, cost 0.20, misreading risk (5 = safest) 0.15. Scores 1-5.

| Rank | Rule | Deciding numbers | Ev | Me | Co | Ri | Weighted |
|---|---|---|---|---|---|---|---:|
| 1 (WINNER) | **Report every lander pass as ONE burst with a fixed 10-number card - start (git clock), n (row landings only, counting set named), span, median gap, max gap + position, gaps >30 s count, idle since previous pass end, hub window width, pairing width, filed spread - and flag `hub order: unassigned` whenever pairing width > span. A burst is reported split only by a break band its own gaps force.** | Wave-27 card: 18:13:21Z, n=8 (study rows only; cohort A = B), span 13 s, median 2.0 s, max 3 s @ 0.50, 0 gaps >30 s, idle 898 s, hub window 21 s, pairing width 34 s > 13 s span, filed spread 4:21:57. One cluster at every break 3-900 s; the only split (brk>2 s) is two 4-row halves (2026-12-14, HEAD `e572c23323b4`). | 5 | 5 | 5 | 5 | **5.00** |
| 2 | **Report a burst's cohort as a queue drain, never a dispatch batch: print distinct fills, filed spread and proxy-age median with the card, and state how long the lander held the ready work.** | 8 rows / 7 fills / 4:21:57 filed spread inside a 13 s span; proxy ages 5865-21570 s (median 15114); builder tips readable 4/8 with lag-to-squash median 822 s and three of the four tips committed inside 17:56:05-18:06:54Z (2026-12-14). | 5 | 5 | 4 | 5 | **4.80** |
| 3 | **Rank pass health by density and gap shape, never by n alone: s/row, max gap, max-gap position and the count of gaps >30 s, with the counting set named.** | Wave-27 is the day's densest pass at n>=6 (1.625 s/row vs 1.833 next), the flattest (max gap 3 s vs 4 s), and the only one of the 19 n>=6 passes with all gaps <=3 s; 13 passes have n>=8 and the median span of those is 60 s, so n=8 alone says nothing (2026-12-14). | 5 | 4 | 4 | 5 | **4.55** |
| 4 | **Treat sub-rhythm silence as normal and alarm on the rhythm: two consecutive missed passes, never a fixed threshold.** | Idle into wave-27 898 s vs day idle median 882.5 s (n=44, 35/44 <=907 s, max 3586 s); start-to-start median 901.5 s day-wide, 902 s in the 14:00-18:13Z window; duty 0.437% in that window vs 9.9% at the morning carrier's window (2026-12-14). | 5 | 4 | 5 | 4 | **4.65** |
| 5 (REJECTED) | **Read a hub flip as per-row landing order, or quote a point hub lag.** | Pairing width 34 s = 2.62x the 13 s span; window 8 s wider than the burst; lag band [156, 190] s vs 112-118 (wave-11), 113-159 (wave-6b), [132, 173] (wave-5), 123-471 (git37 brackets), all 2026-12-14. | 5 | 2 | 4 | 1 | **3.20** |
| 6 (REJECTED) | **Judge a burst by its median gap alone.** | Median 2.0 s hides the 3 s midpoint gap that splits the burst into two 4-row halves at brk>2 s, and wave-6b's 52 s gap hid behind a 7 s median the same way (2026-12-14). | 3 | 5 | 5 | 1 | **3.30** |

Winner: rule 1, with rule 2 as its mandatory second line. It is the only pair of rules that both reproduces the wave-27 burst exactly from `git log --first-parent` at HEAD `e572c23323b4` (2026-12-14) and states the two things the burst actually is - a dense, on-cadence, queue-drained release whose hub record cannot order it. Rule 3 keeps n out of the health reading; rule 4 keeps the rhythm out of the alarm logic; rules 5 and 6 are rejected on the deciding numbers above. Measurable check for the winner's follow-up row: at the next freeze, recompute passes at >120 s from row commits in `git log --first-parent`; the rule reproduces iff every pass prints the 10-number card with its counting set named, any gap >30 s or any pairing width > span is reported split under the card, and a recomputation from git at that HEAD reproduces the committer table exactly (as the 8-row table reproduces here at `e572c23323b4`, 2026-12-14).

## Limits / unscanned scope

- **Per-row hub verdict seconds and per-row READY/LANDED note seconds are NIC.** No board export in this clone; `burst/supervisor.py:102-106` drops the event `at` and `superleader/ready_note.py:130` returns only kind/branch/sha/text (read 2026-12-14). All hub comparisons here are window-level (pairing width 34 s, lag band [156, 190] s); per-pass hub spans, per-seat hub order and per-pass lag are unscanned.
- **FIX/HELP verdicts inside the pass are invisible.** The git clock records LANDED only (0/131 FIX-subject commits on 2026-12-14, `tests/test_git37_batch_verdict_spread_1214.py`, read 2026-12-14); whether any pass in this window was heavy in non-LANDED verdicts is unscanned.
- **Committer order is a proxy for judge order.** It is the only measured per-row order in-clone; a verdict held at the gate leaves no in-clone trace. Builder tips are readable 4/8 and NIC 4/8 (git26, git11, git32, git20 carry only their squash); whether those four tips were never pushed under row-naming subjects or were garbage-collected is unscanned.
- **Tier D filing decode** carries any row-id decode error; filed times are quoted for row identification and for the queue-drain reading, and the cycle-time question they feed belongs to git11's row `t_2612141422306a73d6` (landed in this pass), cited not duplicated.
- **Tier B relay, not re-measured:** the hub window (suffix quoted verbatim), the probe facts (claimed7/todo40/blocked13, doubles git1,2,9,10,13,14,16,19,21,27,40,41,42, zero-open git11,20,24,26,32,43,46,49, scoped landed >=1786, 8 new since 18:11:38Z). Scope stated honestly: the census is 2026-12-14Z 04:41:41-18:13:34Z (270 row commits, 45 passes) in this clone; earlier days and the morning passes of this day are covered by the cited carriers, not re-measured here.
- **The census counts git-clock trains, not hub flip batches.** Clustering row-commits at a gap >120 s splits a hub batch that internal-silences into several passes (an upper count of hub flips), and two hub flips <120 s apart would merge; 45 is therefore an upper count. Hub windows for the other 44 passes are NIC in-clone (only wave-27's is relayed at second resolution), so the pairing-width check is computed only for wave-27.
- **The burst sits at HEAD, so its aftermath is unscanned by construction.** The eight squashes are the last commits in this clone; whether any of the eight rows was later re-landed, reworked or FIXed, and what the refill of their eight seats produced, is after this freeze. This row itself filed 18:21:24Z (tier D), 293-314 s after the relayed hub window - inside the refill-lag bands measured by `studies/git25-refill-lag-wave-1214.md` (leader recent batches 259 s, 146-384 s) - and that measurement is cited here, not re-derived.
- **External lander unscanned.** The burst lander implementation is not in this repo; queue citations describe the in-repo pass only (`superleader/landing_queue.py`, read 2026-12-14). Whether the external lander re-orders a burst by a key this clone cannot see is unscanned - which is precisely why the winner keeps hub order unassigned rather than adopting committer order.
- **Sibling rows cited, not duplicated.** Wave-27's ordering question is git43's `t_261214144037d55930`; its claimed->land cycle time is git11's `t_2612141422306a73d6`; its FIX->READY->LANDED path is git46's `t_2612141214002419f6`; its READY->LAND speed is git24's `t_2612141213522ba007`; its squash/share is git26's `t_2612141540377b13bb`; its FIX->LANDED recovery is git32's `t_26121413403841392c`; its hub verdict ordering of the whole wave is git43's, already named; my own predecessor `t_261214131120813b49` (wave-11 cluster timing) and git20's `t_26121416354964cd14` (pulse-release outcomes) supply the method and the pulse reading respectively. No other row's measurement is recomputed here beyond the shared committer table.
- **Delivery form:** this file is the only change; the pre-existing harness `opencode.json` edit is restored before commit and is never staged.

## Sources (dated; reference date 2026-12-14)

Age classes per `tools/study_freshness_check.py`: tool sources within 60 days of 2026-12-14 (after 2026-10-15); method sources within 2 years (after 2024-12-14); proven math flagged and excluded from the count.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's brief (fill8 cycle432, allocation git49 verdict-cluster-timing-wave27; row `t_261214182124cd53b3`): wave-27 window 2026-12-14T18:16:10-31Z with the eight seat-emptying landings git11,20,24,26,32,43,46,49 (proofs PASS); probe claimed7/todo40/blocked13, doubles git1,2,9,10,13,14,16,19,21,27,40,41,42, zero-open git11,20,24,26,32,43,46,49, scoped landed >=1786, 8 new since 18:11:38Z | 2026-12-14 | tool (row brief) | Batch definition, hub window, probe counts |
| S2 | `git log --first-parent --format=%H\|%h\|%cI\|%aI\|%an\|%s` (500 commits) recomputed this run at HEAD `e572c23323b4a1d6bacb42c676a80880c77239b3` (committer 2026-12-14T13:13:34-05:00 = 18:13:34Z): 270 row commits 2026-12-14Z, 45 passes at gap >120 s, 8 contiguous wave-27 row landings 18:13:21-34Z, 0 merges since 2026-12-14T00:00:00Z, author==committer 8/8, median pass size 4, start-to-start median 901.5 s (n=44), idle median 882.5 s (n=44), duty 4.379% (2133/48713 s), pooled gaps n=225 median 5.0 s max 96 s | 2026-12-14 | tool (git measurement) | All tier-M times, burst card, census, rhythm, sensitivity |
| S3 | `git show --stat` per wave-27 commit: one file each, 292/270/411/492/183/346/161/405 insertions; first-parent single-parent chain through the 8 squashes | 2026-12-14 | tool (git measurement) | Cohort identity, one-file-per-row hygiene, sequential-pass proof |
| S4 | `git log --all --grep=<row>` and `git branch -a --contains` for the 8 row ids, measured 2026-12-14: pre-squash objects `23de405` 18:06:54Z, `bdf1566` 18:03:21Z, `97e8953` 17:56:05Z, `9931dc2` 16:24:35Z (lags 398/608/1036/6527 s); 4/8 rows carry only their squash | 2026-12-14 | tool (git measurement) | Builder-tip clock (Clock B), readable 4/8 |
| S5 | `studies/git49-verdict-cluster-timing-wave11-1214.md` (2026-12-14; row `t_261214131120813b49` landed in this pass): 7-number pass card rule, break-stability band 30-870 s, duty 1.25%, start-start median 899 s, hub offsets 112-118 s | 2026-12-14 | method | Own predecessor, card form, duty/rhythm comparator |
| S6 | `studies/git23-verdict-cluster-timing-wave6b-1214.md` (2026-12-14): n=13, three bursts 75/35/9 s, pooled median gap 7.0 s, max 52 s, duty 6.66%, start-start 890/887 s, hub offsets 113-159 s | 2026-12-14 | method | Cluster-timing predecessor, direct comparator |
| S7 | `tests/test_git23_verdict_cluster_timing_1214.py` (2026-12-14; morning 07:00-09:30Z n=53, 8 clusters, start-start median 876 s, idle median 818 s, duty 9.9%, 45 gaps median 6 s max 82 s) | 2026-12-14 | method | Duty and rhythm comparator, cluster method |
| S8 | `tests/test_git37_landed_batch_synchrony_wave4_1214.py` (2026-12-14): 10:05Z batch 14 rows span 30 s median gap 2 s 2.143 s/row; hub brackets [123,242]/[398,471]/[405,465]/[123,242] s | 2026-12-14 | method | Density comparator, hub-lag variance, lag-band placement |
| S9 | `tests/test_git37_batch_verdict_spread_1214.py` (2026-12-14): git clock is LANDED-only, 0/131 FIX-subject commits on 2026-12-14; gap-sensitive break thresholds | 2026-12-14 | method | Verdict-scope limit (L2) |
| S10 | `tests/test_git2_batch_landed_order_1214.py` (2026-12-14): committer-proxy label :128-134, hub-bound/pairing-width method :212-220, day-batch tau values (filed -0.209 at n=14) | 2026-12-14 | method | Hub-bound method, proxy labelling, cross-batch comparator |
| S11 | `studies/git49-verdict-wave5-ordering-1214.md` and `studies/git23-verdict-wave7-ordering-1214.md` (2026-12-14): pairing width 41 s vs 13 s train; hub window 34 s vs 47 s span, hub order unassigned | 2026-12-14 | method | Bound-shape comparators |
| S12 | `burst/supervisor.py` (`notes_of` drops the event `at`, :102-106) and `superleader/ready_note.py` (kinds READY :96-97, LANDED :98-99, FIX :102-103; parse returns kind/branch/sha/text :130; READY format :65), read 2026-12-14 | 2026-12-14 | tool | Why READY/LANDED seconds are NIC; verdict vocabulary |
| S13 | `superleader/landing_queue.py` (enqueue appends :371-378, dequeue `pop(0)` :480, `sort` ignored at :520, no reorder in module), read 2026-12-14 | 2026-12-14 | tool | Stored-order mechanism behind a drain burst |
| S14 | `studies/git25-refill-lag-wave-1214.md` + `tests/test_git48_landed_seat_refill_lag_1214.py` (2026-12-14): leader recent batches 259 s (146-384 s), feed-soon median 588 s (n=16), commit->hub bracket 465-698 s | 2026-12-14 | method | Refill-lag comparator (cited, not re-derived) |
| S15 | `studies/lander-wave-batching-1210.md` (2026-12-11): cluster = maximal run gaps <=120 s; hub lag ~2-5 min | 2026-12-11 | method | Cluster band, hub-lag band |
| S16 | `tools/study_freshness_check.py` (60-day tool / 2-year method gate; CLI :191-196; `tools/test_study_door.py` absent, `ls` this run), read 2026-12-14 | 2026-12-14 | tool | Dated-source discipline, form note |

Dated tally: S1-S16 = 16 dated sources, all 2026-12-11 to 2026-12-14 (tool rows within 60 days; method rows within 2 years). Proven math flagged and excluded from the count: median/mean of a gap list; CV = population standard deviation / mean; max-gap position = argmax index/(n_gaps-1); s/row = span/n; duty = sum of pass spans / (first to last row commit of the day); pairing width = hub window width + commit span; Kendall tau = (concordant-discordant)/(concordant+discordant), used only in the F8 cross-reference line; and the identity that makes proxy-age-descending tau the same measurement as filed-ascending tau (age = commit - filed and the commit time is the ordering key).

## CHECK

Brief CHECK: `test -f studies/git49-verdict-cluster-timing-wave27-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git49-verdict-cluster-timing-wave27-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git49-verdict-cluster-timing-wave27-1214.md --today 2026-12-14` (expect exit 0, no STALE line).

Scope: this row's committed diff is only `studies/git49-verdict-cluster-timing-wave27-1214.md`; the harness `opencode.json` modification (present before this row's first edit, measured 2026-12-14) is outside this brief, is restored before commit, and is never staged.

## FILES

studies/git49-verdict-cluster-timing-wave27-1214.md (new, this file only)

---

*Study conducted 2026-12-14, reference date 2026-12-14.*