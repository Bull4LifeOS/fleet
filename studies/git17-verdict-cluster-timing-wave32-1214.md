# git17 verdict-cluster-timing-wave32 1214: verdict cluster timing inside the wave-32 batch (git clock 04:24:18-25:00Z, hub 04:26:47-27:41Z)

Study date: 2026-12-14

Slug: `git17-verdict-cluster-timing-wave32-1214` · Seat: git17 · This row: `t_26121419413127e7bd` (SL-GOAL fill8 cycle439; allocation git17 verdict-cluster-timing-wave32) · Scope: inside the wave-32 burst_lander batch - 25 contiguous commits `3adb38101f92..8cf267b4dfc5` on the git clock 2026-12-12T04:24:18Z-04:25:00Z, 22 allocated seats with hub LANDED seconds 2026-12-12T04:26:47Z-04:27:41Z plus 3 unallocated interleaves (git8 SL-PLAN, git2 wave30, git9 SL-PLAN) - how are the verdicts clustered in time: burst span, inter-verdict gaps and where the long gaps sit, sub-batch structure at coarser break rules, inter-batch rhythm around the batch, and how much the hub verdict clock displaces the burst. Deliverable: this file only.

FILES: studies/git17-verdict-cluster-timing-wave32-1214.md (new; this file only)

Stand-down (measured 2026-12-14 before this write): `studies/git17-verdict-cluster-timing-wave32-1214.md` absent; brief CHECK red on the absent file. The pre-existing harness `opencode.json` modification present before this row's first edit is never staged and is not part of this commit.

## STUDY note (FIRST-GO, written before the first body line)

- **ASKS:** One new file answering, with dated evidence and a ranked rule: inside the wave-32 batch (25 commits, git clock 2026-12-12T04:24:18-04:25:00Z, brief hub window 2026-12-12T04:26:47-04:27:41Z) how are the verdicts timed - burst span, inter-verdict gaps and their positions, sub-batch structure at coarser break rules, inter-batch rhythm and duty around the batch, and how far the hub verdict clock displaces and dilates the burst. Deliverable: this file only - question, method (row sets + time fields, bands), results table (n + medians/rates), ranked recipe with deciding numbers, limits/unscanned scope, >=5 dated citations.
- **BEST:** Extend, do not rebuild. The cluster rule (maximal run, successive gaps <=120 s), the two-clocks discipline, duty, CV and max-gap position are owned by the landed carrier `studies/git23-verdict-cluster-timing-wave6b-1214.md` (2026-12-14; wave-6 cohort n=13 in three bursts, duty 6.66%, max gaps 52/21/7 s at positions 0.00/0.50/1.00) and this seat's own predecessor `studies/git17-verdict-cluster-timing-wave7-1214.md` (2026-12-14; wave-7 = one train of 15 verdicts in 47 s, max gap 10 s at positions 0.154/0.308, hub displaces git by 175-188 s). The wave-32 segment itself is already replayed by the landed siblings `studies/git49-wave32-landing-1212.md` (22-row cohort table, lag ramp 149 s -> 161 s) and `studies/git32-fix-landed-recovery-wave32-1214.md` (committed same cycle, 0/25 FIX evidence). Gap owned here: wave-32 resolves as ONE single train (25 verdicts in 42 s, max gap 3 s) so the timing facets - sub-batch cuts below 120 s, burst rate, where pauses sit, hub/git displacement - are measurable on the git clock, while per-row hub verdict seconds remain NIC (`burst/supervisor.py:102-106` `notes_of` drops event `at`).
- **DATA:** Measured 2026-12-14 in this worktree at HEAD `16813e3de236` (committer 2026-12-14T17:28:38Z), stdlib `datetime` arithmetic over `git log --first-parent` committer times `%cI` converted to UTC (offset -05:00; an unconverted reading is 5 h wrong). Cohort: the 25 contiguous first-parent row-commits in 2026-12-12T04:24:18-04:25:00Z, isolated by the base commit 3adb38101f92 (04:14:26Z) before and the next commit 6600cf9 (04:39:18Z) after; 22 allocated seats with brief hub LANDED seconds plus 3 unallocated interleaves (git8 SL-PLAN 04:24:37Z, git2 wave30 04:24:40Z, git9 SL-PLAN 04:24:41Z) with hub seconds NIC. Tier D = row-id filing decode (chars 2-14 as YYMMDDHHMMSS UTC); this row `t_26121419413127e7bd` decodes to 2026-12-14T19:41:31Z. Tier NIC: per-row hub verdict seconds, true READY->LANDED, builder tips, claim stamps, per-burst hub spans. Not imputed anywhere.
- **PLAN:** (1) stand-down above; (2) fix the 25-row block by first-parent contiguity and verify isolation and the 22/3 allocated/unallocated split; (3) compute the gap list, median/mean/max + position/CV, and the sub-batch cuts at >5 s, >30 s, >120 s; (4) measure inter-batch rhythm (nearest commits before/after, idle, duty); (5) bound hub/git displacement from the aggregate window and the lag ramp; (6) reconcile against wave-7 and wave-6; (7) derive a ranked timing rule with deciding numbers; (8) brief CHECK + freshness + full suite; (9) commit only this file by explicit path.
- **DONE-10/10:** file exists non-empty; brief CHECK dated-count >= 5; question/method (row sets + time fields + bands)/results table (n + medians/rates)/ranked recipe with deciding numbers/limits + unscanned scope all present with named row ids and timestamps; `git status` shows only this study file; full suite green with its pass count carried on the RESULT line.

Note on form: the kit preamble names `tools/test_study_door.py` as the FIRST-GO check; that path does not exist in this clone (measured 2026-12-14: `tools/` holds only `study_freshness_check.py`), so per in-tree precedent (`studies/git17-verdict-cluster-timing-wave7-1214.md:19`) this embedded STUDY note plus the brief CHECK and `tools/study_freshness_check.py` are the operative checks; no door pass is claimed.

## Question

For the wave-32 burst_lander batch - the 25 contiguous commits `3adb38101f92..8cf267b4dfc5` on the git clock 2026-12-12T04:24:18Z-04:25:00Z, of which 22 allocated seats carry brief hub LANDED seconds 2026-12-12T04:26:47Z-04:27:41Z (seats git32,28,45,38,31,39,13,43,49,50,44,26,11,40,30,27,46,25,35,29,12,23) and 3 are unallocated interleaves (git8 SL-PLAN, git2 wave30, git9 SL-PLAN, hub seconds NIC) - how are the verdicts clustered in time: burst span, inter-verdict gaps and where the long gaps sit inside the burst, sub-batch structure at coarser break rules, inter-batch rhythm and duty around the batch, and how much does the hub verdict clock displace and dilate that timing? A "verdict" here is the kit's own note vocabulary - READY/FIX at the gate, LANDED at the hub (`superleader/ready_note.py:96-103`, READY/LANDED parsed with branch+sha at :122-128, read 2026-12-14); a git commit exists iff the row LANDED, so this clock times LANDED verdicts only. git17's own row is not one of the 22 landed seats; this study measures the batch as an external observer on the git clock.

Bands, fixed before results (2026-12-14): cluster = maximal run with successive gaps <=120 s (the `studies/lander-wave-batching-1210.md` rule, 2026-12-11); big clusters = n>=3 rows; inter-batch idle = previous cluster end to next cluster start; sub-batch cuts reported at >5 s and >30 s as sensitivity; condensation = span / (n-1) seconds per verdict; duty = busy span over the interval being reported.

## Method

Row sets (all times UTC, recomputed this run with stdlib only):

- **Wave-32 batch (tier M, primary, n=25 commits / 22 allocated verdicts + 3 unallocated interleaves):** the 25 contiguous first-parent commits of segment `3adb38101f92..8cf267b4dfc5` 2026-12-12T04:24:18Z (`eef03fdcb580`, git32) to 04:25:00Z (`8cf267b4dfc5`, git23). Commit-complete for the window: `git rev-list --count` = 25, one commit per each of the 25 row ids across all refs, `git fsck --unreachable` = 0 commits, no non-row commit intervenes inside the segment. The 3 interleaved commits carry no hub LANDED second (git8 SL-PLAN `f3920975ff9d` 04:24:37Z at git-side position 11, git2 wave30 `cf2d564018d6` 04:24:40Z at position 13, git9 SL-PLAN `ab61862c2769` 04:24:41Z at position 14); the 22 allocated commits match the brief's 22 enumerated LANDED seconds one-for-one and order agrees on both clocks for the 22 enumerated rows (22/22).
- **Neighbour commits (tier M):** nearest commit before the segment 3adb38101f92 (hygiene sweep, 04:14:26Z) and nearest commit after the tip 6600cf9 (git1 wave27b-landing, 04:39:18Z), across all refs; nothing dated between base and first segment commit or between tip and next commit outside the segment.
- **Hub window (tier B, brief-relayed):** aggregate hub window 2026-12-12T04:26:47Z-04:27:41Z (54 s), n=22 allocated LANDED seconds. Quoted, never recomputed; per-row hub verdict order and per-burst hub spans are NIC in this clone.

Time fields (never conflated, all UTC):

- **Tier M (measured, primary):** git committer `%cI` converted to UTC, at HEAD `16813e3de236`. The only measured per-row order in-clone; used as proxy for landed (judge) order, labelled as such (the git2 discipline).
- **Tier D (decoded):** row-id filing time, chars 2-14 as YYMMDDHHMMSS UTC. A forward clock that embeds the claim leg; never labelled READY age or claim time.
- **Tier B (brief/hub relayed):** aggregate hub window 2026-12-12T04:26:47Z-04:27:41Z and the 22 LANDED seconds.
- **Tier NIC:** per-row hub verdict seconds, true READY->LANDED per row, builder-tip times, per-row claim stamps, per-burst hub spans. Not imputed anywhere.

Derived fields: inter-verdict gap = successive committer difference inside the cluster; max-gap position = argmax index / (n_gaps-1), 0 = head, 1 = tail; CV = population standard deviation / mean of the gap list; condensation = span / (n-1); duty = busy span / reported interval; filed concordance = Kendall tau of filed time (tier D) against committer order (tier M).

## Results

### Wave-32 row set in committer order (tier M/D/B, measured 2026-12-14, HEAD `16813e3de236`)

`*` = unallocated commit, hub LANDED second and lag not present (n/p).

| Pos | Seat | Row | Commit (M, UTC 2026-12-12) | Hub LANDED (B) | Lag s (D) | Gap to prev (s) |
|---:|---|---|---|---|---|---:|
| 1 | git32 | `t_261212034058a4668c` | 04:24:18Z | 04:26:47Z | 149 | - |
| 2 | git28 | `t_2612120340551d629f` | 04:24:20Z | 04:26:49Z | 149 | 2 |
| 3 | git45 | `t_261212031639b09eeb` | 04:24:23Z | 04:26:52Z | 149 | 3 |
| 4 | git38 | `t_261212034109382733` | 04:24:25Z | 04:26:54Z | 149 | 2 |
| 5 | git31 | `t_261212032350e26cd6` | 04:24:27Z | 04:26:57Z | 150 | 2 |
| 6 | git39 | `t_261212034110b27b45` | 04:24:28Z | 04:26:59Z | 151 | 1 |
| 7 | git13 | `t_2612120340424554d2` | 04:24:30Z | 04:27:01Z | 151 | 2 |
| 8 | git43 | `t_261212034114dec1d1` | 04:24:31Z | 04:27:03Z | 152 | 1 |
| 9 | git49 | `t_261212034117ccb77c` | 04:24:33Z | 04:27:07Z | 154 | 2 |
| 10 | git50 | `t_2612120341191072d9` | 04:24:35Z | 04:27:09Z | 154 | 2 |
| 11 | git8* | `t_261212035314ef4d4a` | 04:24:37Z | n/p | n/p | 2 |
| 12 | git44 | `t_26121203163756b585` | 04:24:38Z | 04:27:14Z | 156 | 1 |
| 13 | git2* | `t_2612120351486f3969` | 04:24:40Z | n/p | n/p | 2 |
| 14 | git9* | `t_261212035314a0cd39` | 04:24:41Z | n/p | n/p | 1 |
| 15 | git26 | `t_26121203405299e613` | 04:24:43Z | 04:27:20Z | 157 | 2 |
| 16 | git11 | `t_26121203162220a405` | 04:24:45Z | 04:27:22Z | 157 | 2 |
| 17 | git40 | `t_26121203411262ee7d` | 04:24:46Z | 04:27:25Z | 159 | 1 |
| 18 | git30 | `t_26121203405700a6ce` | 04:24:48Z | 04:27:27Z | 159 | 2 |
| 19 | git27 | `t_261212034054ccbf4f` | 04:24:50Z | 04:27:29Z | 159 | 2 |
| 20 | git46 | `t_26121203411518712e` | 04:24:52Z | 04:27:31Z | 159 | 2 |
| 21 | git25 | `t_261212034050ff8ec3` | 04:24:53Z | 04:27:33Z | 160 | 1 |
| 22 | git35 | `t_2612120341036bbef7` | 04:24:55Z | 04:27:35Z | 160 | 2 |
| 23 | git29 | `t_261212035155d89d48` | 04:24:56Z | 04:27:37Z | 161 | 1 |
| 24 | git12 | `t_2612120316244d1f68` | 04:24:58Z | 04:27:39Z | 161 | 2 |
| 25 | git23 | `t_261212034046e95c76` | 04:25:00Z | 04:27:41Z | 161 | 2 |

Lag ramp rises monotonically 149 s -> 161 s (+12 s) across the 22 allocated rows, never decreasing; the identity lag-end minus lag-start = hub span minus git span holds exactly (161 - 149 = 12 = 54 - 42). The 3 interleaves sit at git-side positions 11, 13, 14, all after enumerated position 10 (git50, 04:24:35Z), so git49 holds position 9 on both bases.

### Cluster shape and gap timing (tier M, measured 2026-12-14)

| Basis | n | Span (s) | Gaps (s) | Median (s) | Mean (s) | Max (s) | Max position | CV | Gaps >30 s | Gaps <=10 s |
|---|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|
| Full segment (25 commits) | 25 | 42 | `2,3,2,2,1,2,1,2,2,2,1,2,1,2,2,1,2,2,2,1,2,1,2,2` | 2.0 | 1.75 | 3.0 | 0.043 (head) | 0.297 | 0 | 24/24 |
| Allocated verdicts only (22) | 22 | 42 | `2,3,2,2,1,2,1,2,2,3,5,2,1,2,2,2,1,2,1,2,2` | 2.0 | 2.00 | 5.0 | 0.50 (mid) | 0.436 | 0 | 21/21 |

Gap list in landed order (full segment): `2, 3, 2, 2, 1, 2, 1, 2, 2, 2, 1, 2, 1, 2, 2, 1, 2, 2, 2, 1, 2, 1, 2, 2` s. n_gaps=24, median 2.0 s, mean 1.75 s, max 3.0 s once at the head (between git28 04:24:20Z and git45 04:24:23Z, normalised position 0.043), CV 0.297. Every gap is 1-3 s, so no coarser cut (>5 s, >30 s, >120 s) splits the train: it is a single cluster of n=25 spanning 42 s at every break rule. The allocated-only view shows a 5 s gap at position 0.50 (git44 04:24:38Z -> git26 04:24:43Z), but that gap contains the two non-verdict interleaves git2 (04:24:40Z) and git9 (04:24:41Z); on the raw git clock every successive commit is still <=3 s apart.

Condensation: 42 s / 24 gaps = 1.75 s per verdict across the full segment; 42 s / 21 gaps = 2.00 s per verdict across the 22 allocated verdicts. Whole-train rate: 25 verdicts / 42 busy s = 59.5 verdicts per 100 busy s, one verdict per 1.68 s.

### Inter-batch rhythm (tier M, measured 2026-12-14; all refs)

| Interval | From | To | Seconds |
|---|---|---|---:|
| Previous commit -> wave-32 start | 3adb38101f92 04:14:26Z | `eef03fdcb580` 04:24:18Z | 592 |
| Wave-32 start -> next commit start | 04:24:18Z | 6600cf9 04:39:18Z | 900 |
| Wave-32 tip -> next commit | 04:25:00Z | 6600cf9 04:39:18Z | 858 |

The git clock is quiet across the wave-32 span's brackets: nothing dated between 04:14:26Z and 04:24:18Z or between 04:25:00Z and 04:39:18Z across all refs. Verdict silence (~10-15 min) is the normal state between passes, not a stall.

### Hub verdict clock vs git clock (tier B vs tier M, measured 2026-12-14)

| Edge | Git time (M) | Hub window (B, brief) | Lag (s) |
|---|---|---|---:|
| First commit -> window start | 2026-12-12T04:24:18Z | 2026-12-12T04:26:47Z | 149 |
| Last commit -> window end | 2026-12-12T04:25:00Z | 2026-12-12T04:27:41Z | 161 |
| Window span | 42 s (git) | 54 s (hub) | hub runs 12 s wider (+28.6%) |

The hub window displaces the burst by 149-161 s (~2.5-2.7 min) and, unlike wave-7 (where the hub window was shorter than the git span), here the hub window runs WIDER than the git span (54 s vs 42 s), which is exactly why the lag ramp rises 149 -> 161 s. The 1-3 s gaps inside the train, and the 1.75 s/verdict condensation, are an order of magnitude below that 149-161 s displacement, so hub stamps cannot order or separate anything inside the burst; per-burst hub spans are NIC in this clone. Committer order is a proxy for landed order.

### Filed time vs landed position (tier D cross-check)

Filed times span 2026-12-12T03:16:22Z (git11) to 03:53:14Z (git8/git9) = 2212 s (~37 min), while the landings compress into one 42 s git window. Filed concordance vs landed order: tau +0.022 (231 pairs, 118 concordant / 113 discordant) over the 22 allocated rows, and tau +0.017 (299 pairs) over the full 25 - essentially zero, so filed time does not order the train. Concrete inversions: git11 filed first (03:16:22Z) lands 16th, while git45 filed 03:16:39Z lands 3rd. Proxy age is not a timing key here either.

## Findings

F1. **Wave-32 is one train, not a multi-burst pass.** At the house >120 s cluster rule the whole cohort is a single cluster: 25 verdicts, span 42 s, maximum gap 3 s, 0 gaps >30 s (2026-12-12, tier M). The wave-7 predecessor resolved as one train too (15 verdicts in 47 s, max gap 10 s; `studies/git17-verdict-cluster-timing-wave7-1214.md`, 2026-12-14), while wave-6 resolved as three bursts over 1786 s (spans 75/35/9 s, max gaps 52/21/7 s; `studies/git23-verdict-cluster-timing-wave6b-1214.md`, 2026-12-14). Wave-32 is tighter than both: every gap <=3 s and no cut below 120 s exposes a straggler leg.

F2. **Inside the train the shape is a metronome with a single 3 s head gap.** Gaps `2,3,2,2,1,2,1,2,2,2,1,2,1,2,2,1,2,2,2,1,2,1,2,2` s: median 2.0 s, mean 1.75 s, max 3.0 s once at normalised position 0.043 (the head), CV 0.297. There is no tail straggler: the last 10 verdicts (positions 16-25) land at 1-2 s spacing. Condensation is 1.75 s/verdict (full segment) or 2.00 s/verdict (22 allocated).

F3. **No sub-batch cut below 120 s splits the train.** The >5 s, >30 s and >120 s cuts all leave one cluster of 25 spanning 42 s, because the largest gap is 3 s. Reporting the batch as "25 rows landed" with a single median gap (2.0 s) is honest here, unlike the 07:28-08:29 batches on 2026-12-14 where a median hid 52-82 s gaps; the allocated-only 5 s gap at position 0.50 is an artifact of removing the two non-verdict interleaves (git2, git9), not a real pause.

F4. **The ~15 min inter-batch rhythm holds, and wave-32 sat inside it.** Previous commit 04:14:26Z, wave-32 start 04:24:18Z (idle 592 s), next commit 04:39:18Z (start-to-start 900 s, idle after tip 858 s) on 2026-12-12. The wave-6 cohort measured start-start 890/887 s and idle 815/852 s on 2026-12-14; the wave-32 brackets (592 s before, 858 s after, 900 s start-to-start) are the same order of magnitude. Silence of ~10-15 min between passes is the normal state.

F5. **The hub verdict clock displaces the burst by ~2.5-2.7 min and runs wider than git.** Brief hub 04:26:47-04:27:41Z vs git 04:24:18-04:25:00Z: head lag 149 s, tail lag 161 s, and the hub window is 54 s against a 42 s git span - 12 s (28.6%) wider. The lag ramp rises monotonically 149 -> 161 s exactly because hub span minus git span = +12 s. The internal gaps (1-3 s) are an order of magnitude below that displacement, so hub stamps cannot order or separate the sub-structure; per-burst hub spans are NIC in this clone.

F6. **Filed time and proxy age do not order the train, so neither times it.** tau +0.022 (allocated) / +0.017 (full) - near zero; filed spread 2212 s compresses into a 42 s commit window. git11 filed first but lands 16th; git45 filed 03:16:39Z lands 3rd. Counting seats instead of rows would misread a 25-commit sweep as a 22-verdict one unless the 3 unallocated interleaves (git8/git2/git9 plan docs) are stated separately; git49 holds position 9 on both bases only because all 3 interleaves sit after position 10.

## Ranked recipe: verdict-cluster timing rule for wave-32 batches (scored; winner named)

Weights: evidence strength 0.40, measurability 0.25, cost 0.20, misreading risk (5 = safest) 0.15. Scores 1-5.

| Rank | Rule | Evidence | Meas. | Cost | Risk | Weighted |
|---|---|---|---|---|---|---:|
| 1 (WINNER) | **Read a pass as one burst and time it in git seconds: report (n, span, verdict rate, median + max gap and its position, gaps >30 s), and quote the batch whole - never a median gap alone.** Deciding numbers: wave-32 = 25 commits in 42 s (one per 1.68 s; 59.5 per 100 busy s), max gap 3.0 s at head position 0.043, CV 0.297, 0 gaps >30 s, single cluster at >120 s (and at >5 s, >30 s); the 3 interleaved non-verdict commits sit inside the span and change none of it (2026-12-12, tier M). | 5 | 5 | 5 | 4 | **4.85** |
| 2 | **Read the ~15 min silence between passes as the rhythm, not a stall: predict the next pass at prev start + ~850-900 s and never page on quiet.** Deciding numbers: wave-32 brackets idle 592 s before (prev commit 04:14:26Z) and 858 s after (tip 04:25:00Z -> next commit 04:39:18Z), start-to-start 900 s; wave-6 start-start 890/887 s and idle 815/852 s on the same rule (2026-12-12 / 2026-12-14). | 5 | 4 | 5 | 4 | **4.60** |
| 3 | **Cut every burst at >5 s before reading its structure, and report the pieces; here every cut leaves it whole.** Deciding numbers: the >5 s / >30 s / >120 s cuts of wave-32 all give one cluster of 25 spanning 42 s because the max gap is 3 s; the allocated-only 5 s gap at position 0.50 is explained by two non-verdict interleaves (git2, git9), not a pause. | 4 | 5 | 5 | 4 | **4.45** |
| 4 | **State the commit basis: 25 commits = 22 allocated verdicts + 3 unallocated interleaves; count rows, not seats, and never borrow a hub second for an interleaved commit.** Deciding numbers: wave-32 = 25 git commits, 22 with brief hub LANDED seconds, 3 interleaves (git8 SL-PLAN 04:24:37Z, git2 wave30 04:24:40Z, git9 SL-PLAN 04:24:41Z) with hub seconds n/p; git49 is 9th of 22 enumerated and 9th of 25 git-side because all 3 interleaves sit after position 10. | 4 | 5 | 5 | 4 | **4.45** |
| 5 | **Bound hub/git displacement at window level and quote the lag ramp, never a single median lag.** Deciding numbers: hub 04:26:47-04:27:41Z displaces git 04:24:18-04:25:00Z by 149-161 s and runs 12 s wider (+28.6%); the ramp rises monotonically 149 -> 161 s (161-149 = 54-42 exactly); per-burst hub spans are NIC. | 5 | 3 | 4 | 4 | **4.15** |
| 6 (REJECTED) | **Judge a burst by median gap alone.** Deciding numbers: wave-32's median is 2.0 s with max gap 3.0 s at the head (position 0.043) - the median is harmless here, but the same statistic on the wave-6 07:28-08:29 batches hid 52-82 s gaps, so the rule is unsafe as a general practice. | 2 | 5 | 5 | 1 | **3.20** |
| 7 (REJECTED) | **Quote the hub minute label as the batch time and treat the hub window as the burst.** Deciding numbers: hub 04:26:47-04:27:41Z displaces git 04:24:18-04:25:00Z by 149-161 s and runs 54 s vs 42 s; per-burst hub spans are NIC in this clone. | 1 | 3 | 4 | 1 | **2.10** |

Winner: rule 1. It is the only rule that describes wave-32 honestly and predicts what the next pass looks like - one train, ~1.7 s per verdict, max gap 3 s at the head - and it is what makes rules 2-5 checkable: the rhythm prediction is stated in the same git clock, the >5 s cut and the condensation metric are computed on the fields rule 1 requires, and the hub displacement is bounded at window level. Measurable follow-up: on the next wave freeze, recompute the burst at the >120 s rule from `git log --first-parent` row-commits; rule 1 reproduces iff the reported (n, span, rate, max gap + position, gaps >30 s) matches a fresh measurement and every pause >5 s is reported at its position, never averaged. On this cohort it reproduces exactly as tabled above (25 verdicts, 42 s, 1.75 s/verdict, max 3 s at 0.043, 0 gaps >30 s).

## Limits / unscanned scope

- **Per-row hub verdict seconds are NIC.** No board export in this clone; `burst/supervisor.py:102-106` `notes_of` returns only `{by, note}` and drops the event `at`. Hub comparisons here are window-level (149-161 s lag, 42 s vs 54 s span) for the aggregate window only; per-burst hub spans, per-seat hub order and per-burst hub lag are unscanned. Committer order is a proxy for judge order.
- **The git clock times LANDED verdicts only.** READY/FIX/HELP verdicts leave no commit, so a pass heavy in non-LANDED verdicts is invisible on this clock, and a quiet git cluster is not a quiet pass. Whether any blocked row held a verdict inside the 04:24Z train is unscanned.
- **True READY->LANDED per row is NIC.** Row-id filing (tier D) is a forward clock embedding the claim leg, so proxy ages and filed times are upper bounds, never claim ages.
- **Builder-branch tip times are unscanned.** No tip objects were queried for this cohort.
- **One wave, one date.** The headline shape rests on a single 42 s train on 2026-12-12; its weight comes from the same-day wave-6/wave-7 comparators and the inter-batch brackets, not from multi-day repetition.
- **Tier D filing decode.** Filed times and taus inherit any row-id decode error; the cohort split is corroborated by the brief's 22-seat list and the one-for-one commit->LANDED match, but per-row decode is not hub-verified in-clone.
- **Measurement freeze is later than the wave.** HEAD `16813e3de236` (committer 2026-12-14T17:28:38Z) already contains rows that landed after wave-32; the wave-32 block itself is fixed, contiguous and isolated (04:14:26Z before, 04:39:18Z after), and the window is stated explicitly. Only the 04:24:18-04:25:00Z block is treated as the cohort.
- **Delivery form:** this file is the only change; the pre-existing harness `opencode.json` edit is not mine, is never staged, and is not part of this commit.

## Sources (dated; reference date 2026-12-14)

Age classes per `tools/study_freshness_check.py`: tool/data sources within 60 days of 2026-12-14 (after 2026-10-15); method sources within 2 years (after 2024-12-14); proven math flagged and excluded from the count.

- tool: this row's brief (SL-GOAL fill8 cycle439, allocation git17 verdict-cluster-timing-wave32; row-id digits `261214194131` decode to 2026-12-14T19:41:31Z): wave-32 batch named by the fill22/cycle138 brief, 22 allocated seats with hub LANDED 2026-12-12T04:26:47Z-04:27:41Z - 2026-12-14 - this row's brief (hub, quoted in Method)
- tool: `git log --first-parent` at HEAD `16813e3de236` (committer 2026-12-14T17:28:38Z), committer `%cI` converted to UTC: the 25 contiguous row-commits 2026-12-12T04:24:18Z-04:25:00Z (`3adb38101f92..8cf267b4dfc5`, count 25), one commit per each of the 25 row ids across all refs, `git fsck --unreachable` = 0 commits, nearest commits before/after 3adb38101f92 04:14:26Z and 6600cf9 04:39:18Z - 2026-12-12 (measured this run 2026-12-14) - this repo
- tool: `superleader/ready_note.py:96-103,122-128` (`_kind_of` recognises READY/LANDED/SEEN/FIX; `parse` fills branch+sha for READY and LANDED only - a commit exists iff the row LANDED) - 2026-12-14 - this repo
- tool: `burst/supervisor.py:102-106` `notes_of` returns only `{by, note}` and drops the event `at` (why per-row hub verdict seconds are NIC) - 2026-12-14 - this repo
- tool: `studies/git49-wave32-landing-1212.md` (22-row cohort table; lag ramp 149 s -> 161 s; span identity +12 s = 54 - 42; git49 position 9 on both bases; 0/25 quoted round marker) - 2026-12-12 - this repo
- tool: `studies/git32-fix-landed-recovery-wave32-1214.md` (same wave-32 segment re-measured 2026-12-14: 25 commits, one commit per row id, 0 unreachable objects, 0/25 `burst_lander round` markers) - 2026-12-14 - this repo
- method: lander wave batching (maximal-run <=120 s cluster rule, hub lag 2-5 min) - 2026-12-11 - `studies/lander-wave-batching-1210.md` (this repo), row t_26121023570975f1a9
- method: verdict-cluster timing carrier, wave-7 predecessor same seat/type (15 verdicts in 47 s, max gap 10 s at positions 0.154/0.308, hub displaces git by 175-188 s) - 2026-12-14 - `studies/git17-verdict-cluster-timing-wave7-1214.md` (this repo), row t_261214121345d41c53
- method: verdict-cluster timing carrier, wave-6 cohort n=13 in three bursts (spans 75/35/9 s, max gaps 52/21/7 s at positions 0.00/0.50/1.00, duty 6.66%) - 2026-12-14 - `studies/git23-verdict-cluster-timing-wave6b-1214.md` (this repo), row t_261214113434658719
- method: batch-verdict-spread carrier (git clock is LANDED-only; FIX/HELP leave no commit) - 2026-12-14 - `tests/test_git37_batch_verdict_spread_1214.py` (this repo), row t_26121408434657d164
- tools/study_freshness_check.py (source-age classes; this file's CHECK) - 2026-12-14 - this repo
- proven-math (flagged, not counted): median and mean of a gap list; CV = population standard deviation / mean; max-gap position = argmax index/(n-1); condensation = span/(n-1); duty = busy span/reported interval; Kendall tau = (conc-disc)/(conc+disc); span-difference identity 161-149 = 54-42.

In-threshold tally: 11 dated source rows, all 2026-12-11 to 2026-12-14 (tool rows within 60 days; method rows within 2 years) at reference date 2026-12-14. Proven math flagged and excluded.

## CHECK

Brief CHECK: `test -f studies/git17-verdict-cluster-timing-wave32-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git17-verdict-cluster-timing-wave32-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git17-verdict-cluster-timing-wave32-1214.md --today 2026-12-14` (expect exit 0, no STALE line).

## FILES

studies/git17-verdict-cluster-timing-wave32-1214.md (new, this file only)

---
*Study conducted 2026-12-14, reference date 2026-12-14.*
