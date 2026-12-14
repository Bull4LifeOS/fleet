# git49 verdict-cluster-timing-wave11 1214: verdict cluster timing inside the wave-11 batches (hub 13:00Z, git clock 12:58:03-12:58:09Z)

Study date: 2026-12-14

Slug: `git49-verdict-cluster-timing-wave11-1214` · Seat: git49 · This row: `t_261214131120813b49` (SL-GOAL fill3 cycle402; allocation git49 verdict-cluster-timing-wave11) · Scope: for the lander pass the brief names as the wave-11 window (hub 2026-12-14T13:00:01, the three landings that emptied seats git37/git47/git49) - git37 `t_26121410074649aa7c`, git47 `t_261214095817326b21`, git49 `t_261214113447eaf66a` - how are the LANDED verdicts clustered in time: burst span, inter-verdict gaps and their positions inside the burst, what the passes either side say about the inter-pass rhythm, how non-study-row commits interleave, and how far the hub clock distorts all of it. Deliverable: this file only - question, method (row sets + time fields, bands), results table (n + medians/rates), ranked recipe with deciding numbers, limits/unscanned scope, >=5 dated citations.

FILES: studies/git49-verdict-cluster-timing-wave11-1214.md (new; this file only)

Stand-down (measured 2026-12-14 before this write): `studies/git49-verdict-cluster-timing-wave11-1214.md` absent; brief CHECK red on the absent file. The pre-existing harness `opencode.json` modification (present before this row's first edit, measured 2026-12-14) is outside this brief, is restored before commit, and is never staged.

## STUDY note (FIRST-GO, written before the first body line)

- **ASKS:** One new file answering, with dated evidence and a ranked rule: inside the wave-11 batches (the lander pass at hub 2026-12-14T13:00:01Z that landed the three rows emptying seats git37/git47/git49, git clock 2026-12-14T12:58:03-12:58:09Z), how are verdicts timed - burst span, inter-verdict gaps and their positions, inter-pass rhythm either side, non-row interleaves, hub-vs-git-clock distortion. Deliverable: this file only - question, method (row sets + time fields, bands), results table (n + medians/rates), ranked recipe with deciding numbers, limits/unscanned scope, >=5 dated citations.
- **BEST:** Extend, do not rebuild. The cluster rule (<=120 s break), the gap-position/CV/duty arithmetic and the two-clocks discipline are owned by the morning carrier `tests/test_git23_verdict_cluster_timing_1214.py` (2026-12-14; 07:00-09:30Z n=53, 8 clusters, start-start median 876 s, idle median 818 s, duty 9.9%, 45 gaps median 6 s max 82 s) and by the wave-6b predecessor `studies/git23-verdict-cluster-timing-wave6b-1214.md` (2026-12-14; n=13, three bursts 75/35/9 s, pooled median gap 7.0 s, max 52 s, duty 6.66%, start-start 890/887 s, hub offsets 113-159 s). Ordering inside the batch is git47's landed row `t_261214095817326b21` and claimed->land cycle time is git37's `t_26121410074649aa7c` (both landed in this same pass, commit `c617c3a` / `2126033`, 2026-12-14): this file quotes their carriers as dated comparators and builds no ordering or cycle-time table (gap-only). Gap owned here: the wave-11 batch is the smallest measured cohort (3 study landings, 4 row landings with git7's plan row inside the same pass) and it sits in a measured 2h15m context window of 10 consecutive passes, so the first timing questions measurable here are (a) does the ~15 min pass rhythm hold when pass payload has shrunk, (b) does a non-study-row landing inside a burst change the gap statistics, and (c) where does the wave-11 batch sit against the day's tightening span/density trend.
- **DATA:** Measured 2026-12-14 in this worktree at HEAD `bc4c772` (committer 2026-12-14T12:08:42-05:00 = 17:08:42Z), stdlib `datetime`/`statistics` over `git log --first-parent --format=%h|%cI|%an|%cn|%s HEAD -400` (committer stamps carry -05:00, converted to UTC; author==committer 47/47 in the 12:00-14:30Z window; `git rev-list --merges --since=2026-12-14T12:00:00Z` = 0), row-id filing decode (tier D), `git show --stat` per anchor commit, and the brief's hub label 2026-12-14T13:00:01 with probe facts (tier B). Per-row READY/FIX/LANDED note seconds and per-row hub verdict seconds are not in this clone - `burst/supervisor.py:101-106` `notes_of` returns only `{by, note}` and drops the event `at` - so true READY age and per-row hub order are NIC, never imputed. FIX/HELP verdicts in the pass leave no commit (git clock is LANDED-only: 0/131 FIX-subject commits on 2026-12-14, `tests/test_git37_batch_verdict_spread_1214.py`, read 2026-12-14).
- **PLAN:** (1) stand-down above; (2) fix the wave-11 pass by first-parent contiguity at HEAD and verify no merge or non-row commit interrupts the four row landings; (3) tabulate per-row seat/filed/commit/hash and the two counting sets (cohort A = 3 study rows, cohort B = 4 row landings); (4) burst statistics per set: span, gaps, median, max + position, CV, <=10 s rate, >30 s count, s/row; (5) cluster the context window 12:00-14:30Z at >120 s and tabulate inter-pass start-start/idle, duty, pass sizes, pooled gaps; (6) sensitivity at breaks 30/120/300/600/870/880/890/900/910 s; (7) bound hub distortion from the single hub label and the day's measured brackets; (8) reconcile against the morning carrier, wave-6b, wave-4 carriers and the 1212 latency study; (9) ranked recipe by deciding numbers; (10) brief CHECK + freshness + full suite via checker; (11) commit only this file by explicit path.
- **DONE-10/10:** file exists non-empty; brief CHECK dated-count >= 5; question/method/results/ranked-recipe/limits all present with named row ids and timestamps; `git status` shows only this study file; full suite green.

Note on form: the kit preamble names `tools/test_study_door.py` as the FIRST-GO check; that path does not exist in this clone (measured 2026-12-14). The house substitute used here and by the sibling 1214 studies is this embedded STUDY note plus the brief CHECK and the freshness tool; no door pass is claimed.

## Question

For the lander pass the brief names as the wave-11 window (hub 2026-12-14T13:00:01, tier B) - the three landings that emptied seats git37, git47 and git49: git37 `t_26121410074649aa7c` (`2126033`, 2026-12-14T12:58:03Z), git49 `t_261214113447eaf66a` (`15ece25`, 12:58:05Z), git47 `t_261214095817326b21` (`c617c3a`, 12:58:09Z) - plus git7's plan row `t_2612141222541f4719` (`7580c86`, 12:58:07Z) which landed inside the same pass: how are the verdicts clustered in time - burst span, inter-verdict gaps and where the long gaps sit inside the burst, inter-pass rhythm on either side, the effect of a non-study-row landing inside the burst, and how much the hub verdict clock distorts that timing? A "verdict" here is the kit's own note vocabulary - READY/FIX at the gate, LANDED at the hub (`superleader/ready_note.py:96-102`, read 2026-12-14) - and on the git clock only LANDED verdicts are visible. Bands, fixed before results (2026-12-14, predecessor bands): cluster = maximal run whose successive committer gaps are all <=120 s (the `studies/lander-wave-batching-1210.md` rule, 2026-12-11); inter-pass idle = previous pass end to next pass start; max-gap position = argmax index / (n_gaps-1), 0 = head, 1 = tail; CV = population standard deviation / mean; duty = sum of pass spans / (first pass start to last pass end); cohort A = the 3 study-row landings; cohort B = all 4 row landings in the pass; context window = all row commits 2026-12-14T12:00-14:30Z.

## Method

Row sets and clocks, never conflated (all UTC; tier M = measured in-clone git, tier B = brief/hub relayed, tier D = row-id decode, tier NIC = not in clone):

- **Cohort A (primary, n=3):** the three study-row landings the brief names as emptying seats git37/git47/git49. First-parent positions at HEAD `bc4c772`: `2126033` 12:58:03Z, `15ece25` 12:58:05Z, `c617c3a` 12:58:09Z - contiguous with exactly one intervening non-study row commit and no merge (`git rev-list --merges --since=2026-12-14T12:00:00Z HEAD` = 0, measured 2026-12-14). Each landed one file (`git show --stat`, 2026-12-14): `15ece25` studies/git49-verdict-wave6-ordering-1214.md (165 insertions), `c617c3a` tests/test_git47_verdict_wave4_ordering_1214.py (482 insertions; 481 lines on disk at HEAD), `2126033` tests/test_git37_landed_batch_synchrony_wave4_1214.py (519 insertions; 518 lines on disk).
- **Cohort B (pass set, n=4):** cohort A plus git7's SL-PLAN row `t_2612141222541f4719` (`7580c86`, 12:58:07Z; one file, docs/next_rows/G-c14-held-count-on-card.md, 34 insertions) - a LANDED verdict of a different row type inside the same 6 s pass.
- **Context set (n=43 row commits):** every first-parent row commit (subject carries `burst agent gitN, row t_...`) with committer time in 2026-12-14T12:00-14:30Z at HEAD `bc4c772`; excludes the four Feed commits in the window (12:07:54Z, 12:22:46Z, 13:08:05Z, 13:37:52Z) because they name no row.
- **Committer order (tier M, primary):** `git log --first-parent` committer time, converted to UTC, at HEAD `bc4c772` (committer 2026-12-14T12:08:42-05:00 = 17:08:42Z). The only measured per-row order in-clone; used as proxy for landed (judge) order, labelled as such (the git2 discipline, `tests/test_git2_batch_landed_order_1214.py:128-134`, 2026-12-14).
- **Filed time (tier D):** row-id decode, chars 2-14 as YYMMDDHHMMSS UTC. A forward clock for identification; the cycle-time question it feeds is git37's row, not this one.
- **Hub clock (tier B):** the single hub label 2026-12-14T13:00:01 quoted verbatim from the brief (its offset suffix included) plus the brief's probe facts. Per-row hub verdict seconds are NIC.
- **Tier NIC:** true READY->LANDED per row and FIX/HELP verdicts inside the pass (`burst/supervisor.py:101-106` drops event `at`; 0/131 FIX-subject commits on 2026-12-14 per the git37 carrier), per-row hub verdict order, builder-tip times (not queried for this cohort). Never imputed.

Derived fields: inter-verdict gap = successive committer difference inside a pass; span = last minus first; median/mean over the gap list; max-gap position = index/(n_gaps-1); CV = pstdev/mean; s/row = span/n; duty = sum spans / first-start-to-last-end. Sensitivity breaks (fixed before results): >30, >120, >300, >600, >870, >880, >890, >900, >910 s over the context set.

## Results

### Wave-11 pass rows in committer order (tier M/D, measured 2026-12-14, HEAD `bc4c772`)

| Pos | Seat | Kind | Row | Filed (D) | Commit (M, UTC) | Hash | In cohort A |
|---:|---|---|---|---|---|---|---|
| 1 | git37 | SL-GOAL study | t_26121410074649aa7c | 2026-12-14T10:07:46Z | 12:58:03Z | `2126033` | yes |
| 2 | git49 | SL-GOAL study | t_261214113447eaf66a | 2026-12-14T11:34:47Z | 12:58:05Z | `15ece25` | yes |
| 3 | git7 | SL-PLAN | t_2612141222541f4719 | 2026-12-14T12:25:41Z | 12:58:07Z | `7580c86` | no |
| 4 | git47 | SL-GOAL study | t_261214095817326b21 | 2026-12-14T09:58:17Z | 12:58:09Z | `c617c3a` | yes |

Hub label 2026-12-14T13:00:01Z (tier B, brief) minus committer time: +118, +116, +114, +112 s for positions 1-4. The brief's probe (tier B) counts this pass as "3 borderline landings at 13:00Z" - the three study rows of cohort A; the plan row of position 3 is the fourth landing in the same pass and is reported here because the git clock cannot exclude a row type from a burst.

### Burst timing, two counting sets (tier M, measured 2026-12-14)

| Set | n | Span (s) | Gaps (s) | Median (s) | Max (s) | Max position | Mean (s) | CV | <=10 s | >30 s | s/row |
|---|---:|---:|---|---:|---:|---|---:|---:|---:|---:|---:|
| Cohort A (study rows) | 3 | 6 | 2, 4 | 3.0 | 4 | 1.00 (tail) | 3.0 | 0.333 | 2/2 (100%) | 0 | 2.00 |
| Cohort B (all row landings) | 4 | 6 | 2, 2, 2 | 2.0 | 2 | 0.00/0.50/1.00 (tie) | 2.0 | 0.000 | 3/3 (100%) | 0 | 1.50 |

Both readings are the same 6 s burst. The counting set changes the gap list ([2,4] vs [2,2,2]), the median (3.0 vs 2.0 s) and the CV (0.333 vs 0.000) but never the span: git7's plan landing sits exactly inside the 4 s gap between the git49 and git47 verdicts, splitting it into 2+2 s. author==committer 47/47 in the context window (measured 2026-12-14); no merge in the window.

### Inter-pass rhythm, context set 12:00-14:30Z (tier M, measured 2026-12-14)

| Pass start (UTC) | n (row landings) | Span (s) | Gaps inside pass (s) | Median (s) | s/row |
|---|---:|---:|---|---:|---:|
| 12:13:12Z | 8 | 26 | 11, 5, 2, 2, 2, 2, 2 | 2.0 | 3.25 |
| 12:28:08Z | 6 | 18 | 2, 4, 3, 3, 6 | 3.0 | 3.00 |
| 12:43:04Z | 2 | 3 | 3 | 3.0 | 1.50 |
| **12:58:03Z (wave-11)** | **4** | **6** | **2, 2, 2** | **2.0** | **1.50** |
| 13:13:16Z | 7 | 17 | 2, 2, 3, 4, 4, 2 | 2.5 | 2.43 |
| 13:28:26Z | 4 | 8 | 4, 2, 2 | 2.0 | 2.00 |
| 13:43:12Z | 1 | 0 | - | - | - |
| 13:58:05Z | 3 | 10 | 8, 2 | 5.0 | 3.33 |
| 14:13:04Z | 6 | 12 | 5, 2, 2, 2, 1 | 2.0 | 2.00 |
| 14:28:05Z | 2 | 1 | 1 | 1.0 | 0.50 |

| Rhythm measure | Value (n=9 intervals) |
|---|---|
| Start-to-start (s) | median 899 (14.98 min), min 886, max 913 |
| Idle end-to-start (s) | median 889 (14.82 min), min 870, max 907 |
| Duty (10 passes, 12:00-14:30Z) | 101 s of 8094 s = **1.25%** |
| Pass size (row landings) | median 4, min 1, max 8; 43 landings in 10 passes |
| Pooled in-pass gaps (n=33) | median 2 s, mean 3.06 s, p25 2 s, p75 4 s, max 11 s; <=10 s 32/33 = 97.0%; <=30 s 33/33; >30 s **0/33** |

The nine start-to-start intervals in order (s): 896, 896, 899, 913, 910, 886, 893, 899, 901. The nine idle intervals (s): 870, 878, 896, 907, 893, 878, 893, 889, 889. Study-rows-only clustering of the same window gives the same shape (10 passes, start-start median 899 s range 885-916 s, idle median 889 s range 870-899 s, duty 0.93%) - the plan rows do not create or move passes.

### Cluster sensitivity over the context set (tier M, measured 2026-12-14)

| Break band | Clusters | Sizes |
|---|---:|---|
| >30 s | 10 | 8, 6, 2, 4, 7, 4, 1, 3, 6, 2 |
| >120 s (house rule) | 10 | 8, 6, 2, 4, 7, 4, 1, 3, 6, 2 |
| >300 s | 10 | 8, 6, 2, 4, 7, 4, 1, 3, 6, 2 |
| >600 s | 10 | 8, 6, 2, 4, 7, 4, 1, 3, 6, 2 |
| >870 s | 9 | 14, 2, 4, 7, 4, 1, 3, 6, 2 |
| >880 s | 7 | 16, 4, 7, 5, 3, 6, 2 |
| >890 s | 5 | 16, 4, 7, 5, 11 |
| >900 s | 2 | 20, 23 |
| >910 s | 1 | 43 |

The 10-pass shape is identical for every break band from 30 s to 870 s - a 29x stability band. Merges begin only when the break approaches the ~15 min rhythm itself (>870 s), which is the signature of periodicity: the passes are separated by the rhythm, not by fragmentation noise.

### Hub verdict clock vs git clock (tier B vs tier M, measured 2026-12-14)

| Edge | Git time (M) | Hub label (B) | Offset (s) |
|---|---|---|---:|
| Position 1 (git37) | 2026-12-14T12:58:03Z | 2026-12-14T13:00:01Z | 118 |
| Position 2 (git49) | 2026-12-14T12:58:05Z | same label | 116 |
| Position 3 (git7 plan) | 2026-12-14T12:58:07Z | same label | 114 |
| Position 4 (git47) | 2026-12-14T12:58:09Z | same label | 112 |

The hub label is quoted verbatim from the brief, offset suffix included; read as 13:00:01Z it sits 112-118 s after the git-clock commits - inside the 113-159 s band wave-6b measured (2026-12-14), just under wave-5's [132,173] s (`studies/git49-verdict-wave5-ordering-1214.md`, 2026-12-14), and at or below the fastest of the day's four band brackets [123,242]/[398,471]/[405,465]/[123,242] measured by git37's carrier (`tests/test_git37_landed_batch_synchrony_wave4_1214.py`, 2026-12-14). No reading of the suffix that puts the label 9 h from the commits is supported by any in-clone record. Per-cluster hub spans and per-seat hub order are NIC in this clone, so hub pairing stays unassigned: one minute label against a 6 s burst leaves every permutation of the four verdicts consistent with the hub record.

## Findings

F1. **Wave-11 landed as one 6 s burst of four verdicts - the joint-densest pass of the context window.** Gaps 2/2/2 s (all row landings) and 2/4 s (study rows only); median 2-3 s; max 4 s at the tail (position 1.00); CV 0.000-0.333; 1.50 s/row at n=4, level with the 12:43Z pass and ahead of every n>=3 pass of the window (2026-12-14, tier M). Only n=2 point-reading passes read denser (14:28Z, 0.5 s/row). Against the day's earlier passes this continues the density trend: 4.29 s/row at the 08:47Z band, 2.14 s/row at git37's 10:05Z 14-row batch (called "tightest pass of the day" at that freeze, 2026-12-14).
F2. **The ~15 min pass rhythm holds after the payload shrank.** Nine intervals in the context window: start-start median 899 s (range 886-913), idle median 889 s (range 870-907) - against the morning carrier's median 876 s (n=7, range 848-971) and wave-6b's 890/887 s (n=2), all measured 2026-12-14: 18 joint intervals inside 848-916 s. Duty fell 9.9% (morning, n=53) -> 6.66% (wave-6b, n=13) -> 1.25% (this window, n=43 over 10 passes) while the cadence did not move. Under 15 min of verdict silence is the normal state, not a stall.
F3. **Cluster shape is break-stable across a 29x band; the passes are periodic.** Identical 10-cluster shape for every break from 30 s to 870 s; merges only when the break approaches the rhythm itself (9 clusters at >870 s, 5 at >890 s, 1 at >910 s; 2026-12-14). A burst reported split below ~30 s would cut the 11 s head gap of the 12:13Z pass and nothing else: pooled in-pass gaps are 32/33 <=10 s, 0/33 >30 s.
F4. **In-pass gaps tightened across the day.** Pooled gap median fell 6 s (morning, n=45, max 82 s) -> 7 s (wave-6b, n=10, max 52 s) -> 2 s (this window, n=33, max 11 s); the >30 s count fell 5 -> 1 -> 0. Pass sizes fell with it (median 4 row landings here; 8 is the window max), consistent with the brief's probe (tier B, 2026-12-14): claimed29, todo21, blocked12.
F5. **A non-study-row landing inside a burst changes the gap statistics, not the span.** git7's plan row landed at 12:58:07Z, inside the largest study-row gap: cohort A reads [2,4] (median 3.0 s, CV 0.333) and cohort B reads [2,2,2] (median 2.0 s, CV 0.000), span 6 s either way. The four Feed commits of the window all sit between passes, none inside a burst. Any gap statistic must name its counting set (row commits only) or it is not reproducible.
F6. **The hub record cannot order this burst.** One minute label (13:00:01Z) against four verdicts spanning 6 s with measured offsets 112-118 s: every permutation is consistent with the hub record, so per-row hub ordering is unassigned by construction - the same conclusion wave-5, wave-6b and git37's four bands reached from bounds, here from a single label. The hub lag is not constant across the day (123-471 s brackets, git37, 2026-12-14), so a point lag must never be quoted.
F7. **The git clock times LANDED verdicts only.** FIX/HELP verdicts inside the pass would leave no commit (0/131 FIX-subject commits on 2026-12-14, `tests/test_git37_batch_verdict_spread_1214.py`, read 2026-12-14) and per-row READY seconds are NIC (`burst/supervisor.py:101-106` drops event `at`, read 2026-12-14). A quiet-looking git pass is not proof of a quiet pass. The in-repo lander queue appends and pops from the front with no sort (`superleader/landing_queue.py` enqueue :371, dequeue `pop(0)` :480, read 2026-12-14), which is the mechanism consistent with stored-order bursts; the external lander implementation is not in this repo and is unscanned.
F8 (cross-reference, not this row's question): filed-ascending order for the pass would be git47 (09:58:17Z), git37 (10:07:46Z), git49 (11:34:47Z), git7 (12:25:41Z) - the landed order git37, git49, git7, git47 agrees on 2/6 pairs (tau -0.333, tier D). Filed time is not a landed-order key here; the ordering measurement belongs to git47's row `t_261214095817326b21` and the claimed->land cycle-time measurement to git37's `t_26121410074649aa7c` (both landed in this pass, 2026-12-14); neither is duplicated here.

## Ranked recipe: verdict-cluster timing rule for the wave-11 batches (scored; winner named)

Weights: evidence strength 0.40, measurability 0.25, cost 0.20, misreading risk (5 = safest) 0.15. Scores 1-5.

| Rank | Rule | Deciding numbers | Ev | Me | Co | Ri | Weighted |
|---|---|---|---|---|---|---|---:|
| 1 (WINNER) | **Report every lander pass as ONE burst with a fixed 7-number card - start (git clock), n (row landings only, stated), span, median gap, max gap + position, count of gaps >30 s, idle since previous pass end - and read the rhythm at pass level, not verdict level.** | 10/10 passes single clusters at >120 s; start-start median 899 s, idle median 889 s (n=9, range 886-913/870-907, 2026-12-14); duty 1.25%; wave-11 card: 12:58:03Z, n=4, span 6 s, median 2.0 s, max 2 s (tie; study-row reading 4 s tail), 0 gaps >30 s, idle 899 s; joint 18 intervals 848-916 s. | 5 | 5 | 5 | 5 | **5.00** |
| 2 | **Count verdicts on row commits only, and print the counting set with every gap statistic.** | git7's plan row at 12:58:07Z splits the largest study-row gap: [2,4] median 3.0 s CV 0.333 vs [2,2,2] median 2.0 s CV 0.000, span 6 s unchanged; Feed commits only between passes (12:07:54/12:22:46/13:08:05/13:37:52Z). | 5 | 5 | 5 | 4 | **4.85** |
| 3 | **Treat <15 min of verdict silence as normal; alarm on the rhythm (two consecutive missed passes), never at a fixed sub-rhythm threshold.** | 9/9 intervals idle <=907 s and start-start <=913 s; duty 1.25% (101 s of 8094 s); morning duty 9.9% at n=53 (2026-12-14). A fixed 5-min stall flag would fire on every normal pass of this day. | 5 | 4 | 5 | 4 | **4.65** |
| 4 | **Anchor hub verdict stamps by lag band, never a point, and never order a burst from a hub minute label.** | Offsets 112-118 s here vs 113-159 s (wave-6b) and 123-471 s day brackets (git37), all 2026-12-14; one label 13:00:01Z against a 6 s burst leaves all permutations consistent. | 5 | 3 | 4 | 4 | **4.15** |
| 5 (REJECTED) | **Judge pass health by median gap alone, or by a fixed sub-rhythm stall flag.** | Pooled median 2 s while the max is 11 s and the in-burst max position moved (tail 1.00 here; 0.00/0.50/1.00 at wave-6b; five positions at the morning window). Median-only reporting hid wave-6b's 52 s gap (median 7 s) the same way. | 2 | 5 | 5 | 1 | **3.20** |
| 6 (REJECTED) | **Expect bursts to widen, or passes to merge into a stream, as the board drains.** | Spans fell across the day (morning clusters 60-153 s; wave-6b 75/35/9 s; this window 0-26 s, max gap 11 s) and the 10-pass shape is break-stable to 870 s; merging starts only when the break exceeds the rhythm itself (>870 s -> 9 clusters, >910 s -> 1). | 2 | 4 | 5 | 1 | **3.05** |

Winner: rule 1. It is the only rule that both describes the wave-11 burst exactly (card above reproduces from `git log --first-parent` at HEAD `bc4c772`, 2026-12-14) and predicts when the next verdicts can arrive (next pass start inside the measured 886-913 s band, not a fixed number). Rule 2 is its counting companion; rule 3 converts the rhythm into an alarm rule; rule 4 keeps the hub clock out of burst-level claims. Measurable check for the winner's follow-up row: at the next freeze, recompute passes at >120 s from row commits in `git log --first-parent`; the rule reproduces iff every pass prints the 7-number card with its counting set named, successive starts fall inside the joint band (report actual min/median/max, never assume 899 s), and any gap >30 s is reported split under the card.

## Limits / unscanned scope

- **n=4 verdicts in the batch (3 study rows), one day.** The wave-11 pass is the smallest measured cohort; its two-gap burst statistics are point readings, and the claim strength is the joint reading with the morning carrier (n=53), wave-6b (n=13), git37's four bands and the 1212 latency study - never the 6 s span alone.
- **Per-row hub verdict seconds and per-row READY/LANDED note seconds are NIC.** No board export in this clone; `burst/supervisor.py:101-106` drops event `at` (read 2026-12-14). All hub comparisons here are label-level (112-118 s); per-pass hub spans, per-seat hub order and per-pass lag are unscanned.
- **FIX/HELP verdicts inside the pass are invisible.** The git clock records LANDED only (0/131 FIX-subject commits on 2026-12-14, git37 carrier, read 2026-12-14); whether any pass in this window was heavy in non-LANDED verdicts is unscanned.
- **Committer order is a proxy for judge order.** It is the only measured per-row order in-clone; a verdict held at the gate leaves no in-clone trace. Builder-tip times were not queried for this cohort (unscanned).
- **Tier D filing decode** carries any row-id decode error; filed times are quoted for row identification only, and the cycle-time/ordering questions they feed belong to git37's and git47's rows (landed in this pass, 2026-12-14), cited not duplicated.
- **Tier B relay, not re-measured:** the hub label (suffix quoted verbatim), the probe counts (claimed29/todo21/blocked12, zero-open git37/47/49 limit100-verified, scoped landed >=1734, "3 borderline landings at 13:00Z", the blocked12 HELP list and the doubles list). Scope stated honestly: the context window is 12:00-14:30Z on 2026-12-14; earlier passes that day are covered by the cited carriers, not re-measured here.
- **External lander unscanned.** The burst lander implementation is not in this repo; queue citations describe the in-repo pass only (`superleader/landing_queue.py`, read 2026-12-14). Whether the external lander sorts by a key this clone cannot see is unscanned.
- **Delivery form:** this file is the only change; the pre-existing harness `opencode.json` edit is restored before commit and is never staged.

## Sources (dated; reference date 2026-12-14)

Age classes per `tools/study_freshness_check.py`: tool sources within 60 days of 2026-12-14 (after 2026-10-15); method sources within 2 years (after 2024-12-14); proven math flagged and excluded from the count.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's brief (fill3 cycle402, allocation git49 verdict-cluster-timing-wave11; row `t_261214131120813b49`): wave-11 window 2026-12-14T13:00:01 with the three seat-emptying landings git37 `t_26121410074649aa7c`, git47 `t_261214095817326b21`, git49 `t_261214113447eaf66a` (proofs PASS); probe claimed29/todo21/blocked12, zero-open git37/47/49 (limit100-verified), scoped landed >=1734, 3 borderline landings at 13:00Z | 2026-12-14 | tool (row brief) | Batch definition, hub label, probe counts |
| S2 | `git log --first-parent --format=%h|%cI|%an|%cn|%s HEAD -400` recomputed this run at HEAD `bc4c772` (committer 2026-12-14T12:08:42-05:00 = 17:08:42Z): four row landings 12:58:03-12:58:09Z; 43 row commits 12:00-14:30Z in 10 passes; author==committer 47/47; 0 merges since 12:00Z; Feed commits 12:07:54/12:22:46/13:08:05/13:37:52Z | 2026-12-14 | tool (git measurement) | All tier-M times, passes, gaps, rhythm, duty, sensitivity |
| S3 | `git show --stat` per anchor commit: `15ece25` one file (165 insertions), `c617c3a` one file (482 insertions; 481 on disk), `2126033` one file (519 insertions; 518 on disk), `7580c86` one file (34 insertions) | 2026-12-14 | tool (git measurement) | Cohort identity, one-file-per-row hygiene |
| S4 | `studies/git23-verdict-cluster-timing-wave6b-1214.md` (2026-12-14; n=13, three bursts 75/35/9 s, pooled median gap 7.0 s, max 52 s, 8/10 <=10 s, duty 6.66%, start-start 890/887 s, idle 815/852 s, hub offsets 113-159 s, max-gap positions 0.00/0.50/1.00) | 2026-12-14 | method | Cluster-timing predecessor, direct comparator |
| S5 | `tests/test_git23_verdict_cluster_timing_1214.py` (2026-12-14; morning 07:00-09:30Z n=53, 8 clusters, start-start median 876 s range 848-971 s, idle median 818 s range 706-871 s, duty 9.9%, 45 gaps median 6 s max 82 s, 68.9% <=10 s, 88.9% <=30 s, 5 gaps >30 s, per-cluster max-gap positions 1.00/0.33/0.00/0.83/0.78, spans 60-153 s; asserts :264-288) | 2026-12-14 | method | Rhythm and gap comparators, assert-level method |
| S6 | `studies/lander-wave-batching-1210.md` (study dated 2026-12-11; row t_26121023570975f1a9): cluster = maximal run gaps <=120 s; ~6-6.5 s saturated floor; hub lag ~2-5 min | 2026-12-11 | method | Cluster band, hub-lag band |
| S7 | `studies/ready-verdict-latency-1212.md` (2026-12-12; row t_26121201281402fb03): 8 hub flips in 15 s (2026-12-12T01:26:49-01:27:04Z) after >=956 s cohort silence | 2026-12-12 | method | Burst-after-silence precedent |
| S8 | `tests/test_git37_batch_verdict_spread_1214.py` (2026-12-14): git clock is LANDED-only, 0/131 FIX-subject commits on 2026-12-14 | 2026-12-14 | method | Verdict-scope limit (L1) |
| S9 | `tests/test_git37_landed_batch_synchrony_wave4_1214.py` (2026-12-14): 10:05Z batch 14 rows span 30 s median gap 2 s 2.143 s/row "tightest pass of the day" at that freeze; hub brackets [123,242]/[398,471]/[405,465]/[123,242] s | 2026-12-14 | method | Density trend comparator, hub-lag variance |
| S10 | `tests/test_git47_verdict_wave4_ordering_1214.py` (2026-12-14; row t_261214095817326b21, landed in this pass): wave-4 train span 37 s, gaps 18/2/3/3/3/3/5, median 3 s; hub bound [398,464] s width 66 s > 37 s train -> hub order unassigned | 2026-12-14 | method | Ordering sibling (cite, not duplicate) |
| S11 | `studies/git49-verdict-wave5-ordering-1214.md` (2026-12-14): train 13 s, gaps 4/5/4, pairing width 41 s vs 13 s train, offsets [132,173] s | 2026-12-14 | method | Own predecessor, hub-offset comparator |
| S12 | `burst/supervisor.py` (`notes_of` drops event `at`, :101-106) and `superleader/ready_note.py` (READY :96-97, LANDED :98-99, FIX :102), read 2026-12-14 | 2026-12-14 | tool | Why READY/LANDED seconds are NIC; verdict vocabulary |
| S13 | `superleader/landing_queue.py` (enqueue appends :371, dequeue `pop(0)` :480, no sort in module), read 2026-12-14 | 2026-12-14 | tool | Stored-order mechanism behind pass bursts |
| S14 | `tests/test_git2_batch_landed_order_1214.py` (2026-12-14; committer-proxy label :128-134, hub-bound method :212-220) | 2026-12-14 | method | Proxy-order labelling discipline |

Dated tally: S1-S14 = 14 dated sources, all 2026-12-11 to 2026-12-14 (tool rows within 60 days; method rows within 2 years). Proven math flagged and excluded: median/mean of a gap list; CV = population standard deviation / mean; max-gap position = argmax index/(n_gaps-1); s/row = span/n; duty = sum of pass spans / first-start-to-last-end; Kendall tau = (concordant-discordant)/(concordant+discordant), used only in the F8 cross-reference line.

## CHECK

Brief CHECK: `test -f studies/git49-verdict-cluster-timing-wave11-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git49-verdict-cluster-timing-wave11-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git49-verdict-cluster-timing-wave11-1214.md --today 2026-12-14` (expect exit 0, no STALE line).

Scope: this row's committed diff is only `studies/git49-verdict-cluster-timing-wave11-1214.md`; the harness `opencode.json` edit is restored and never staged.

## FILES

studies/git49-verdict-cluster-timing-wave11-1214.md (new, this file only)