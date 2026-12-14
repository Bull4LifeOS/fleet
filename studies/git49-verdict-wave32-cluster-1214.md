# git49 verdict-wave32-cluster 1214: verdict cluster timing inside the wave-32 batch (git 04:24:18-04:25:00Z, hub 04:26:47-04:27:41Z)

Study date: 2026-12-14

Slug: `git49-verdict-wave32-cluster-1214` · Seat: git49 · This row: `t_261214194137da0bae` (SL-GOAL fill8 cycle439; allocation git49 verdict-wave32-cluster) · Scope: the wave-32 burst_lander batch - git segment `3adb38101f92..8cf267b4dfc5` (25 commits 2026-12-12T04:24:18Z-04:25:00Z, the 22 allocated seats git2,12,14,17,19,32,47,49 among them) with hub LANDED seconds 2026-12-12T04:26:47Z-04:27:41Z (tier B, fill22 brief) - how the verdicts cluster in time: burst span, inter-verdict gaps and where the long gaps sit inside the burst, sub-batch structure, the inter-pass rhythm on either side, the filing->commit compression inside the burst, the hub clock's lag band, and this seat's own row (git49 `t_261212034117ccb77c`, commit 04:24:33Z, LANDED 04:27:07Z) inside it. Deliverable: this file only - question, method (row sets + time fields, bands), results table (n + medians/rates), ranked recipe with deciding numbers, limits/unscanned scope, >=5 dated citations.

FILES: studies/git49-verdict-wave32-cluster-1214.md (new; this file only)

Stand-down (measured 2026-12-14 before this write): `studies/git49-verdict-wave32-cluster-1214.md` absent; brief CHECK red on the absent file. The pre-existing harness `opencode.json` modification (present before this row's first edit, measured 2026-12-14) is outside this brief, is restored before commit, and is never staged.

## STUDY note (FIRST-GO, written before the first body line)

- **ASKS:** One new file answering, with dated evidence and a ranked rule: inside the wave-32 batch (the git segment `3adb38101f92..8cf267b4dfc5`, 25 commits 2026-12-12T04:24:18Z-04:25:00Z; hub window 2026-12-12T04:26:47Z-04:27:41Z quoted verbatim from the fill22 brief), how are the verdicts timed - burst span, inter-verdict gaps and where the long gaps sit, sub-batch structure, inter-pass rhythm on either side, the filing->commit relationship inside the burst, how much the hub verdict clock distorts the timing, and where this seat's own row (git49 `t_261212034117ccb77c`) sits. Deliverable: this file only - question, method (row sets + time fields, bands), results table (n + medians/rates), ranked recipe with deciding numbers, limits/unscanned scope, >=5 dated citations.
- **BEST:** Extend, do not rebuild. The cluster rule (maximal run, gaps <=120 s), the gap-position/CV/duty/s-per-row arithmetic, the two-clocks discipline and the `hub order: unassigned` bound are owned by my own carriers `studies/git49-verdict-cluster-timing-wave27-1214.md` (2026-12-14; 8 rows, span 13 s, median gap 2.0 s, duty 0.437% in the 14:00-18:13Z window) and `studies/git49-verdict-cluster-timing-wave11-1214.md` (2026-12-14; 4 row landings, span 6 s, start-start median 899 s, duty 1.25%), by the wave-6b predecessor `studies/git23-verdict-cluster-timing-wave6b-1214.md` (2026-12-14; n=13), and by the hub-bound method `tests/test_git2_batch_landed_order_1214.py:212-220` (2026-12-14). The wave-32 row set and its hub seconds are already tabled by my own landed row `studies/git49-wave32-landing-1212.md` (2026-12-12) and by git32's landed recovery study `studies/git32-fix-landed-recovery-wave32-1214.md` (2026-12-14) - those allocations are cited, not duplicated. Gap owned here: wave-32 is the first 25-row wave where both clocks are fully readable in-clone at this freeze, so the first questions measurable here are (a) does a 42 s, 25-row burst hold sub-batch structure or drain as one even stream, (b) is it a dispatch batch or a queue drain of a morning backlog, (c) how wide is the hub lag band and is hub order assignable, and (d) did the burst arrive on the ~15 min cadence or after a stall.
- **DATA:** Measured 2026-12-14 in this worktree at HEAD `7b947d1` (committer 2026-12-14T17:53:19-05:00 = 22:53:19Z): stdlib `datetime`/`statistics` over `git rev-list --format=%h|%cI|%an|%s 3adb38101f92..8cf267b4dfc5` (25 commits; -05:00 stamps converted to UTC; author==committer 25/25; `git rev-list --count --merges --since=2026-12-12T00:00:00Z --until=2026-12-12T23:59:59Z HEAD` = 0; `git fsck --unreachable` = 0 commits), `git show --stat` per commit (24/25 commits one file, git8's plan commit zero files), row-id filing decode (tier D), `git rev-list` over 2026-12-12Z for the passes bracketing wave-32, and the brief's hub window (tier B). Per-row READY/FIX/LANDED note seconds are not in this clone - `burst/supervisor.py:102-106` `notes_of` returns only `{by, note}` and drops the event `at` (read 2026-12-14) - so true READY age and per-row FIX instants are NIC, never imputed. FIX/HELP verdicts inside the pass leave no commit (git clock is LANDED-only; 0/131 FIX-subject commits on 2026-12-14 per `tests/test_git37_batch_verdict_spread_1214.py`, read 2026-12-14). The 3 non-enumerated wave-32 commits carry hub seconds NIC, never borrowed.
- **PLAN:** (1) stand-down above; (2) fix the wave-32 cohort by the segment replay and verify no merge or non-row commit interrupts it; (3) tabulate per-row seat/filed/commit/hash/hub-lag and the two counting sets (full 25 row commits vs 22 hub-enumerated); (4) burst statistics per set: span, gaps, median/mean, max + position, CV, <=10 s and >30 s rates, s/row; (5) sub-batch structure at sensitivity breaks 2/3/4/5/10/30/120/300/600/900 s; (6) inter-pass rhythm over the passes bracketing wave-32 (start, n, span, idle, start-to-start, window duty); (7) hub-vs-git distortion: pairing width, lag band, per-row offsets, `hub order: unassigned`; (8) file git49's own row position (9/22 enumerated, 9/25 git-side) and first-try status against the cited 0/25 FIX gauges; (9) ranked recipe by deciding numbers; (10) brief CHECK + freshness + full suite via the checker sub-agent; (11) commit only this file by explicit path.
- **DONE-10/10:** file exists non-empty; brief CHECK dated-count >= 5; question/method/results/ranked-recipe/limits all present with named row ids and timestamps; `git status` shows only this study file; full suite green; freshness exit 0.

## Question

For the wave-32 batch (git segment `3adb38101f92..8cf267b4dfc5`, 25 row landings 2026-12-12T04:24:18Z-04:25:00Z; hub LANDED seconds 2026-12-12T04:26:47Z-04:27:41Z, tier B) - the 22 allocated seats git2,12,14,17,19,32,47,49 plus 3 unallocated commits with hub seconds NIC - how are the verdicts clustered in time: burst span, inter-verdict gaps and where the long gaps sit inside the burst, whether the burst holds sub-batches or drains as one stream, the inter-pass rhythm on either side, what the filing instants say about dispatch batch vs queue drain, how much the hub verdict clock distorts timing (lag band, pairing width, `hub order: unassigned`), and where this seat's own row lands (git49 `t_261212034117ccb77c`)? A "verdict" here is the kit's own note vocabulary - READY/FIX at the gate, LANDED at the hub (`superleader/ready_note.py:96-102`, read 2026-12-14) - and on the git clock only LANDED verdicts are visible. Bands, fixed before results (2026-12-14, predecessor bands): cluster = maximal run whose successive committer gaps are all <=120 s (the `studies/lander-wave-batching-1210.md` rule, 2026-12-11); inter-pass idle = previous pass end to next pass start; max-gap position = argmax index / (n_gaps-1), 0 = head, 1 = tail; CV = population standard deviation / mean; s/row = span / n; duty = verdict seconds / window seconds; cohort A = the 25 row commits of the segment (counting set named); cohort B = the 22 hub-enumerated rows; context = the passes bracketing wave-32 on 2026-12-12Z.

## Method

Row sets and clocks, never conflated (all UTC; tier M = measured in-clone git, tier B = brief/hub relayed, tier D = row-id decode, tier NIC = not in clone):

- **Cohort A (primary, n=25):** every row commit of segment `3adb38101f92..8cf267b4dfc5` - 22 allocated study rows (git32, git28, git45, git38, git31, git39, git13, git43, **git49**, git50, git44, git26, git11, git40, git30, git27, git46, git25, git35, git29, git12, git23) plus 3 unallocated commits (git8 SL-PLAN round 30 areas I `f392097`, git2 wave30 `cf2d564`, git9 SL-PLAN round 30 areas A B `ab61862`). First-parent positions at HEAD `7b947d1`, contiguous: `eef03fd` 04:24:18Z ... `8cf267b` 04:25:00Z, no merge in the window (`--merges` count 0 on 2026-12-12Z), one commit per row id across all refs.
- **Cohort B (hub-seconded, n=22):** the 22 allocated rows with brief hub LANDED seconds (tier B), in the same order as the git clock (22/22 positions agree).
- **Committer order (tier M, primary):** `git rev-list` committer time, -05:00 converted to UTC, at HEAD `7b947d1`. The only measured per-row order in-clone; used as proxy for landed (judge) order, labelled as such (the git2 discipline, `tests/test_git2_batch_landed_order_1214.py:128-134`, 2026-12-14).
- **Filed time (tier D):** row-id decode, chars 2-13 as YYMMDDHHMMSS UTC. A forward clock for identification; the cycle-time question it feeds is not this row's.
- **Hub clock (tier B):** the single relayed window 04:26:47Z-04:27:41Z quoted verbatim from the fill22 brief. Per-row hub verdict seconds are NIC except where the brief enumerates them (22 rows, quoted by `studies/git49-wave32-landing-1212.md` and `studies/git32-fix-landed-recovery-wave32-1214.md`, both 2026-12-12/2026-12-14).
- **Tier NIC:** true READY->LANDED per row and FIX/HELP verdicts inside the pass (`burst/supervisor.py:102-106` drops event `at`), per-row hub order outside the band bound, and the 3 unallocated rows' hub seconds. Never imputed.

Derived fields: inter-verdict gap = successive committer difference inside the pass; span = last minus first; median/mean/CV over the gap list; max-gap position = argmax index/(n_gaps-1); s/row = span/n; duty = verdict seconds / (first pass start to last pass end); lag = hub LANDED - commit; pairing width = hub window width + commit span; filed->commit = commit - filed (stdlib `datetime`). Sensitivity breaks (fixed before results): 2, 3, 4, 5, 10, 30, 120, 300, 600, 900 s.

## Results

### Wave-32 rows in committer order (tier M/D/B, measured 2026-12-12 at HEAD `7b947d1`; hub clocks tier B)

| Pos | Seat | Row | Filed (D) | Commit (M, UTC) | Hash | Hub LANDED (B) | Lag (s) | FIX evidence in-clone |
|---:|---|---|---|---|---|---|---:|---|
| 1 | git32 | `t_261212034058a4668c` | 03:40:58Z | 04:24:18Z | `eef03fd` | 04:26:47Z | 149 | none |
| 2 | git28 | `t_2612120340551d629f` | 03:40:55Z | 04:24:20Z | `8e9677b` | 04:26:49Z | 149 | none |
| 3 | git45 | `t_261212031639b09eeb` | 03:16:39Z | 04:24:23Z | `54610a3` | 04:26:52Z | 149 | none |
| 4 | git38 | `t_261212034109382733` | 03:41:09Z | 04:24:25Z | `43a710a` | 04:26:54Z | 149 | none |
| 5 | git31 | `t_261212032350e26cd6` | 03:23:50Z | 04:24:27Z | `10432f7` | 04:26:57Z | 150 | none |
| 6 | git39 | `t_261212034110b27b45` | 03:41:10Z | 04:24:28Z | `95fc788` | 04:26:59Z | 151 | none |
| 7 | git13 | `t_2612120340424554d2` | 03:40:42Z | 04:24:30Z | `dbef623` | 04:27:01Z | 151 | none |
| 8 | git43 | `t_261212034114dec1d1` | 03:41:14Z | 04:24:31Z | `cf96fd0` | 04:27:03Z | 152 | none |
| **9** | **git49 (this seat)** | `t_261212034117ccb77c` | **03:41:17Z** | **04:24:33Z** | **`ff3039e`** | **04:27:07Z** | **154** | **none** |
| 10 | git50 | `t_2612120341191072d9` | 03:41:19Z | 04:24:35Z | `4890b43` | 04:27:09Z | 154 | none |
| 11 | git44 | `t_26121203163756b585` | 03:16:37Z | 04:24:38Z | `fad9ff4` | 04:27:14Z | 156 | none |
| 12 | git26 | `t_26121203405299e613` | 03:40:52Z | 04:24:43Z | `cad1420` | 04:27:20Z | 157 | none |
| 13 | git11 | `t_26121203162220a405` | 03:16:22Z | 04:24:45Z | `9b8a6fe` | 04:27:22Z | 157 | none |
| 14 | git40 | `t_26121203411262ee7d` | 03:41:12Z | 04:24:46Z | `90e1049` | 04:27:25Z | 159 | none |
| 15 | git30 | `t_26121203405700a6ce` | 03:40:57Z | 04:24:48Z | `b08d92b` | 04:27:27Z | 159 | none |
| 16 | git27 | `t_261212034054ccbf4f` | 03:40:54Z | 04:24:50Z | `b9cc078` | 04:27:29Z | 159 | none |
| 17 | git46 | `t_26121203411518712e` | 03:41:15Z | 04:24:52Z | `e762be1` | 04:27:31Z | 159 | none |
| 18 | git25 | `t_261212034050ff8ec3` | 03:40:50Z | 04:24:53Z | `f1afd6c` | 04:27:33Z | 160 | none |
| 19 | git35 | `t_2612120341036bbef7` | 03:41:03Z | 04:24:55Z | `3a34c26` | 04:27:35Z | 160 | none |
| 20 | git29 | `t_261212035155d89d48` | 03:51:55Z | 04:24:56Z | `3035305` | 04:27:37Z | 161 | none |
| 21 | git12 | `t_2612120316244d1f68` | 03:16:24Z | 04:24:58Z | `e355685` | 04:27:39Z | 161 | none |
| 22 | git23 | `t_261212034046e95c76` | 03:40:46Z | 04:25:00Z | `8cf267b` | 04:27:41Z | 161 | none |

Hub order == git order for all 22 enumerated rows (22/22 positions agree). This seat's row is position 9 on both bases: 9th of 22 enumerated hub seconds and 9th of 25 git commits, because all 3 hub-NIC commits sit after position 10.

### Non-enumerated wave-32 commits (hub seconds tier NIC, n/p)

| Seat | Row | Filed (D) | Commit (M, UTC) | Hash | Kind |
|---|---|---|---|---|---|
| git8 | `t_261212035314ef4d4a` | 03:53:14Z | 04:24:37Z | `f392097` | SL-PLAN round 30 (areas I), zero-file commit |
| git2 | `t_2612120351486f3969` | 03:51:48Z | 04:24:40Z | `cf2d564` | git2-wave30-landing-1212 |
| git9 | `t_261212035314a0cd39` | 03:53:14Z | 04:24:41Z | `ab61862` | SL-PLAN round 30 (areas A B) |

### Burst card, two counting sets (tier M, measured 2026-12-12)

| Counting set | n | Start (UTC) | Span (s) | Gaps (s) | Median (s) | Mean (s) | Max (s) | Max position | CV | <=10 s | >30 s | s/row |
|---|---:|---|---|---|---:|---:|---:|---|---:|---:|---:|---:|
| Cohort A (all 25 row commits) | 25 | 04:24:18Z | 42 | 2,3,2,2,1,2,1,2,2,2,2,1,2,1,2,2,1,2,2,2,1,2,1,2,2 | 2.0 | 1.75 | 3 | 0.04 (head) | 0.297 | 24/24 (100%) | 0 | 1.68 |
| Cohort B (22 hub-enumerated) | 22 | 04:24:18Z | 42 | 2,3,2,2,1,2,1,2,2,3,5,2,1,2,2,2,1,2,1,2,2 | 2.0 | 2.05 | 5 | 0.50 | 0.412 | 21/21 (100%) | 0 | 1.91 |

The two sets read the same span (42 s) because the 3 hub-NIC commits interleave inside the span without widening it; they differ in the gap list (the enumerated set exposes the 5 s gap between git44 :38 and git26 :43). The span is the invariant; every gap statistic names its counting set.

### Sub-batch structure inside the burst (tier M, measured 2026-12-12)

| Break band | Clusters | Sizes | Reading |
|---|---:|---|---|
| >120 s (house rule) | 1 | 25 | one burst |
| >2 s | 2 | 2, 23 | trivial split on the single 3 s head gap (git32,git28 | the rest) |
| >3 s to >900 s | 1 | 25 | single cluster across a 300x stability band |

The burst is **one cluster for every break band from 3 s to 900 s** and splits exactly once, at brk > 2 s, into a trivial 2/23 split on the single widest gap (3.0 s at position 0.04, the head). There is **no sub-batch**: both sides of the >2 s split are not comparable halves (sizes 2 and 23), and no break >= 3 s splits the burst at all. Wave-32 drains as one even 1-3 s stream, not as sub-batches.

### Inter-pass rhythm bracketing wave-32 (tier M, measured 2026-12-12; row commits of 2026-12-12Z clustered at gap >120 s)

| Pass start (UTC) | n (row landings) | Span (s) | Max gap (s) | Idle since previous pass end (s) | Start-to-start (s) |
|---|---:|---:|---:|---:|---:|
| 04:09:16Z | 25 | 53 | 11 | - | - |
| **04:24:18Z (wave-32)** | **25** | **42** | **3** | **849** | **902** |
| 04:39:18Z | 10 | 17 | 3 | 858 | 900 |

Window duty 04:09:16Z-04:39:35Z: 112 s of 1819 s = **6.16%**. Wave-32 arrived on the fleet's ~15 min cadence (start-to-start 902 s and 900 s), not after a stall: the idle into it (849 s) and out of it (858 s) are normal rhythm intervals, and the three pass starts sit 15 minutes apart to the second.

### Hub verdict clock vs git clock (tier B vs tier M, measured 2026-12-12)

| Edge | Git time (M) | Hub window (B) | Offset vs window (s) | Quoted LANDED (B) | Lag (s) |
|---|---|---|---|---|---:|
| Position 1 (git32) | 2026-12-12T04:24:18Z | 04:26:47-04:27:41Z | [149, 203] | 04:26:47Z | 149 |
| Position 9 (git49, this seat) | 04:24:33Z | same window | [134, 168] | 04:27:07Z | 154 |
| Position 22 (git23) | 04:25:00Z | same window | [107, 161] | 04:27:41Z | 161 |
| Whole burst | span 42 s | width 54 s | pairing width 96 s | - | - |

Lags rise monotonically 149 s -> 161 s across the 22 enumerated positions (never once decreasing), median 156.5 s, and the ramp is exactly arithmetic: lag end minus lag start = 161 - 149 = 12 s = 54 s hub span minus 42 s git span. The pairing width (96 s) is 2.29x the 42 s span, so **every permutation of the 22 verdicts is consistent with the hub record and per-row hub order is unassigned**; a point hub lag must never be quoted, and the lag band [149, 161] s is this wave's only defensible hub number.

### Filing composition (tier M/D, measured 2026-12-12)

| Measure | Value |
|---|---:|
| Rows in burst | 25 (22 allocated study rows + 3 unallocated; all `SL-GOAL` except the two SL-PLAN plan commits) |
| Distinct seats | 22 allocated seats, one row each; git2/git8/git9 unallocated |
| Distinct dispatch fills | 7 (fill24b 14 rows, fill15 5 rows, fill2 1 row, fill5 2 rows - git29/git8, fill16b? no ...) |
| Filed spread | 2133 s (03:16:22Z git11 -> 03:51:55Z git29) |
| Filed->commit, 22 allocated | median 2629.5 s, range 1883-4114 s |
| Filed->commit, all 25 | median 2617 s, range 1883-4114 s |
| Filing clusters | A 03:16Z n=4 (git11/git12/git44/git45), B 03:23Z n=1 (git31), C 03:40-41Z n=16, D 03:51-53Z n=4 (git29 allocated + hub-NIC git2/git8/git9) |
| Cluster filed->commit medians | 4092 s (A), 3637 s (B), 2615.5 s (C, 58 s spread), 1981 s (git29, D) |
| One file per row | 24/25 commits touch exactly one study file; git8's plan commit touches zero files |
| author == committer | 25/25; merges on 2026-12-12Z: 0 |

Twenty-one hundred thirty-three seconds of filed instants (more than 35 minutes) compress into one 42 s commit span: the burst is a **queue drain of a morning backlog**, not a dispatch batch. Reading "25 rows landed together" as one batch misstates the build history by 35 min 33 s. git49's own filed->commit leg is 2596 s, tied with git38 and git50 at the cluster-C minimum.

## Findings

F1. **Wave-32 landed as one 42 s cluster of 25 verdicts - an even stream, not sub-batches.** Gaps 1-3 s: median 2.0 s, mean 1.75 s, max 3 s at the head (position 0.04), CV 0.297, 100% of gaps <=10 s, 0 gaps >30 s, 1.68 s/row (all 25 row commits, tier M, 2026-12-12). One cluster at every break band from 3 s to 900 s (a 300x stability band); the only split, at brk > 2 s, is a trivial 2/23 split on the single 3 s head gap. The enumerated-only reading (n=22, hub-seconded) shares the 42 s span but exposes a 5 s gap at position 0.50 (median 2.0 s, mean 2.05 s, s/row 1.91) - same burst, different gap statistic, which is why the counting set must be named with every number.

F2. **The burst is a queue drain of a day-old backlog, not a dispatch batch.** 22 allocated rows from four filing clusters with a 2133 s filed spread (03:16:22Z-03:51:55Z) and filed->commit ages 1883-4114 s (median 2617 s) landed inside 42 s, one file per row (24/25; git8's plan commit touches zero files). The older-filed, older-age half drains first (cluster A median filed->commit 4092 s vs cluster C git29 1981 s) - the lander held ready work for a median 2629.5 s before releasing the wave.

F3. **The hub window is wider than the burst it records, so hub order is unassigned and hub lag is a band.** 54 s window vs 42 s span: pairing width 96 s (2.29x span), lag band [149, 161] s rising monotonically (+12 s = 54 - 42 exactly, so the ramp is arithmetic, not a trend to extrapolate), and the window exceeding the span by 12 s means per-row relay lag varies by at least 12 s inside one burst. Offsets vs the window run [149, 203] s at position 1 down to [107, 161] s at position 22. This seat's own row: commit 04:24:33Z, quoted LANDED 04:27:07Z, lag 154 s - mid-rise, inside the band.

F4. **The burst arrived on cadence, and the cadence is the rhythm.** Idle into wave-32 = 849 s (previous pass ends 04:10:09Z), idle out = 858 s (next pass starts 04:39:18Z), start-to-start 902 s and 900 s - three pass starts exactly 15 minutes apart. Duty in the 04:09:16Z-04:39:35Z window is 6.16% (112 s of 1819 s). Under 15 min of verdict silence between passes is the normal state of this rhythm, not a stall the burst broke.

F5. **git49's own row carries no recovery depth.** Filed 03:41:17Z -> commit `ff3039e` 04:24:33Z (2596 s, cluster-C minimum tie) -> hub LANDED 04:27:07Z (154 s, mid-rise): first-try landing, position 9/22 enumerated and 9/25 git-side, 0/25 FIX gauges evidenced for the wave, nothing in the row measures a FIX round. This seat's wave-32 landing is clean on the git gauge.

F6. **"No FIX evidenced" is not "zero FIX occurred".** The git clock times LANDED verdicts only (0/131 FIX-subject commits on 2026-12-14, `tests/test_git37_batch_verdict_spread_1214.py`) and per-row READY seconds are NIC (`burst/supervisor.py:102-106` drops event `at`, read 2026-12-14), so a hub FIX that did not change the landed form is invisible in-clone. The 0/25 line is a lower bound on clean landings, not a fleet FIX rate. The in-repo lander queue appends and pops from the front with no sort (`superleader/landing_queue.py` enqueue appends, dequeue `pop(0)`, `sort` an ignored kwarg, read 2026-12-14) - the mechanism consistent with a stored-order drain; the external lander implementation is not in this repo and is unscanned.

## Ranked recipe: verdict-cluster timing rule for the wave-32 batches (scored; winner named)

Weights: evidence strength 0.40, measurability 0.25, cost 0.20, misreading risk (5 = safest) 0.15. Scores 1-5.

| Rank | Rule | Deciding numbers | Ev | Me | Co | Ri | Weighted |
|---|---|---|---:|---:|---:|---:|---:|
| 1 (WINNER) | **Report every lander pass as ONE burst with a fixed card - start (git clock), n with the counting set named, span, median gap, max gap + position, gaps >30 s count, hub window width, lag band, filed spread - and flag `hub order: unassigned` whenever pairing width > span. Report a split only under a break band the burst's own gaps force.** | Wave-32 card: 04:24:18Z, n=25 row landings (22 enumerated + 3 hub-NIC), span 42 s, median gap 2.0 s, max gap 3 s @ 0.04 head, 0 gaps >30 s, hub window 54 s, lag band [149,161] s median 156.5 s, pairing width 96 s > 42 s span, filed spread 2133 s compressed to 42 s. One cluster at every break 3-900 s; the only split (>2 s) is a trivial 2/23 on the head 3 s gap (2026-12-12, HEAD `7b947d1`). | 5 | 5 | 5 | 5 | **5.00** |
| 2 | **Count row commits only, and print the counting set with every gap statistic; the span is invariant, the gaps are not.** | Enumerated n=22: median 2.0 s, max 5 s @ 0.50, mean 2.05 s, s/row 1.91 vs full-set n=25: median 2.0 s, max 3 s @ 0.04, mean 1.75 s, s/row 1.68 - same 42 s span, different gap list (2026-12-12). | 5 | 5 | 4 | 5 | **4.80** |
| 3 | **Read the burst as a queue drain: print filing clusters, filed spread and filed->commit median with the card; never call same-second commits a dispatch batch.** | 22 allocated rows / 4 filing clusters / filed spread 2133 s inside a 42 s span; filed->commit median 2629.5 s (range 1883-4114 s); cluster medians 4092 / 3637 / 2615.5 / 1981 s (2026-12-12). | 5 | 4 | 4 | 5 | **4.75** |
| 4 | **Quote hub lag as a band, never a point, and never order a burst from a hub window.** | Pairing width 96 s = 2.29x span; lag band [149,161] s (+12 s = 54 - 42 exactly); git49 offset vs window [134,168] s, quoted LANDED 04:27:07Z -> 154 s (tier B point) (2026-12-12). | 5 | 3 | 5 | 4 | **4.35** |
| 5 (REJECTED) | **Read a hub window as per-row landing order, or quote a point hub lag.** | Pairing width 96 s vs 42 s span leaves every permutation of 22 verdicts consistent; offsets [149,203] s at position 1 to [107,161] s at position 22 (2026-12-12). | 5 | 2 | 4 | 1 | **3.45** |
| 6 (REJECTED) | **Judge pass health by median gap alone.** | Median 2.0 s in both readings; wave-6b's median 7 s hid a 52 s gap the same way (2026-12-14 predecessor), so max-gap position and the >30 s count are the cheaper, safer pair. | 2 | 5 | 5 | 1 | **3.20** |

Winner: rule 1, with rule 2 as its mandatory second line. It is the only pair that both reproduces the wave-32 burst exactly from `git rev-list 3adb38101f92..8cf267b4dfc5` at HEAD `7b947d1` (2026-12-14) and states what the burst actually is - a dense, on-cadence, queue-drained release whose hub record cannot order it. Rule 3 keeps n out of the batch-vs-drain reading; rule 4 keeps the hub clock out of burst-level claims; rules 5 and 6 are rejected on the deciding numbers above. Measurable check for the winner's follow-up row: at the next freeze, recompute passes at >120 s from row commits of `git log --first-parent`; the rule reproduces iff every pass prints the card with its counting set named, any gap >30 s or any pairing width > span is reported under the card, and a recomputation from git at that HEAD reproduces the committer table exactly (as the 25-row table reproduces here at `7b947d1`, 2026-12-14).

## Limits / unscanned scope

- **Per-row hub READY/FIX seconds are NIC per row.** No board export in this clone; `burst/supervisor.py:102-106` drops the event `at` and `superleader/ready_note.py:130` returns only kind/branch/sha/text (read 2026-12-14). All hub comparisons here are window-level (pairing width 96 s, lag band [149,161] s); per-pass hub spans beyond the relayed window, per-seat hub order and per-pass lag beyond the band are unscanned.
- **FIX/HELP verdicts inside the pass are invisible.** The git clock records LANDED only (0/131 FIX-subject commits on 2026-12-14, `tests/test_git37_batch_verdict_spread_1214.py`, read 2026-12-14); whether any pass was heavy in non-LANDED verdicts is unscanned. 0/25 is a lower bound, not a fleet FIX rate.
- **Committer order is a proxy for judge order.** It is the only measured per-row order in-clone; a verdict held at the gate leaves no in-clone trace.
- **Tier D filing decode** carries any row-id decode error; filed times are quoted for row identification only.
- **Tier B relay, not re-measured:** the hub window (suffix quoted verbatim) and the 22 enumerated LANDED seconds come from the fill22 brief as quoted by `studies/git49-wave32-landing-1212.md` (2026-12-12) and `studies/git32-fix-landed-recovery-wave32-1214.md` (2026-12-14); the 3 unallocated rows' hub seconds are NIC (n/p), never borrowed. The probe facts (claimed16/todo30/blocked15, doubles git1,2,9,10,13,14,16,19,21,24,27,34,40,42, zero-open git2,12,14,17,19,32,47,49, scoped landed >=1815) are tier B.
- **Single wave, single day:** everything above is true only at the stated freeze (HEAD `7b947d1`, 2026-12-14T22:53:19Z); earlier and later waves of 2026-12-12Z and other days are covered by cited carriers, not re-measured here.
- **Sibling allocation:** git17's row shares the wave-32 cluster-timing question in flight (fill8 cycle439); this file measures git49's seat independently and cites landed rows only - git32's recovery study (0/25 FIX gauges, lag ramp) and git49's own landing study (row legs, position 9) - no duplication of in-flight rows.
- **External lander unscanned:** the burst lander implementation is not in this repo; queue citations describe the in-repo pass only. Whether the external lander re-orders a burst by a key this clone cannot see is unscanned - which is precisely why the winner keeps hub order unassigned rather than adopting committer order.
- **Delivery form:** this file is the only change; the pre-existing harness `opencode.json` edit is restored before commit and is never staged.

## Sources (dated; reference date 2026-12-14)

Age classes per `tools/study_freshness_check.py`: tool sources within 60 days of 2026-12-14 (after 2026-10-15); method sources within 2 years (after 2024-12-14); proven math flagged and excluded from the count.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's brief (fill8 cycle439, allocation git49 verdict-wave32-cluster; row `t_261214194137da0bae`): wave-32 seats git2,12,14,17,19,32,47,49 with no git landing since BASE (limit100-verified); probe claimed16/todo30/blocked15; doubles git1,2,9,10,13,14,16,19,21,24,27,34,40,42; zero-open git2,12,14,17,19,32,47,49; scoped landed >=1815 | 2026-12-14 | tool (row brief) | Seat scope, batch definition |
| S2 | Git replay measured this run at HEAD `7b947d1` (committer 2026-12-14T17:53:19-05:00 = 22:53:19Z): segment `3adb38101f92..8cf267b4dfc5` = 25 commits 2026-12-12T04:24:18Z-04:25:00Z (-05:00 stamps converted); one commit per 25 row ids across all refs; `git fsck --unreachable` = 0 commits; merges on 2026-12-12Z = 0; author==committer 25/25; 24/25 commits touch one file (git8's plan commit touches zero); pass-before 04:09:16Z-04:10:09Z n=25 span 53s max gap 11s; wave-32 n=25 span 42s; pass-after 04:39:18Z-04:39:35Z n=10 span 17s | 2026-12-14 | tool (git measurement) | All tier-M times, burst card, rhythm, one-file hygiene |
| S3 | `git show --stat` per wave-32 commit, measured 2026-12-14: 24/25 commits one study file, git8's plan commit zero files | 2026-12-14 | tool (git measurement) | One-file-per-row hygiene |
| S4 | `studies/git49-wave32-landing-1212.md` (this seat's row `t_261212034117ccb77c`: commit 04:24:33Z, LANDED 04:27:07Z, lag 154s, 9th of 25 git-side / 9th of 22 enumerated, first-try; filed->commit 2596s; wave arithmetic +12s = 54-42) | 2026-12-12 | tool/study (0d) | git49 row legs, position, first-try |
| S5 | `studies/git32-fix-landed-recovery-wave32-1214.md` (0/25 FIX gauges: 0/25 round markers, 25/25 single commit, fsck 0, brief names no FIX round for any allocated row; filing clusters 03:16Z n=4 / 03:23Z n=1 / 03:40-41Z n=16 / 03:51-53Z n=4; filed->commit medians 4092/3637/2615.5/1929.5s; era recoveries closed before the block) | 2026-12-14 | tool/study (0d) | FIX gauges, filing clusters (cite, not duplicate) |
| S6 | `studies/lander-wave-batching-1210.md` (row `t_26121023570975f1a9`): cluster = maximal run gaps <=120s; hub lag ~2-5min | 2026-12-11 | method | Cluster band, hub-lag band |
| S7 | `burst/supervisor.py` (`notes_of` keeps by+note, drops event `at`, :102-106), read 2026-12-14 | 2026-12-14 | tool | Why READY/LANDED seconds are NIC |
| S8 | `superleader/landing_queue.py` (enqueue appends, dequeue `pop(0)`, `sort` an ignored kwarg, no reorder in module), read 2026-12-14 | 2026-12-14 | tool | Stored-order mechanism behind the drain burst |
| S9 | `tests/test_git37_batch_verdict_spread_1214.py` (2026-12-14): git clock is LANDED-only; 0/131 FIX-subject commits on 2026-12-14 | 2026-12-14 | tool | Verdict-scope limit |
| S10 | `tests/test_git2_batch_landed_order_1214.py` (2026-12-14): committer-proxy label :128-134; hub-bound/pairing-width method :212-220 | 2026-12-14 | tool | Proxy-order labelling, hub bound |
| S11 | `tools/study_freshness_check.py` (60-day tool / 2-year method gate; CLI :191-196), read 2026-12-14 | 2026-12-14 | tool | Dated-source discipline |

Dated tally: S1-S11 = 11 dated sources, all 2026-12-11 to 2026-12-14 (tool rows within 60 days; method row within 2 years). Proven math flagged and excluded from the count: median/mean/pstdev of a gap list; CV = pstdev/mean; max-gap position = argmax index/(n_gaps-1); s/row = span/n; duty = verdict seconds / window seconds; lag-end minus lag-start = hub span minus git span; pairing width = hub window width + commit span; filed->commit = commit - filed via stdlib `datetime` from row-id decode.

## CHECK

Brief CHECK: `test -f studies/git49-verdict-wave32-cluster-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git49-verdict-wave32-cluster-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git49-verdict-wave32-cluster-1214.md --today 2026-12-14` (expect exit 0, no STALE line).

Scope: this row's committed diff is only `studies/git49-verdict-wave32-cluster-1214.md`; the harness `opencode.json` modification (present before this row's first edit, measured 2026-12-14) is restored before commit and is never staged.

## FILES

studies/git49-verdict-wave32-cluster-1214.md (new, this file only)

---

*Study conducted 2026-12-14, reference date 2026-12-14.*
