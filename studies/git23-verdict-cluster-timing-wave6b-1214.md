# git23 verdict-cluster-timing-wave6b 1214: verdict cluster timing inside the wave-6 batches (10:43:21-11:13:07Z git clock)

Study date: 2026-12-14

Slug: `git23-verdict-cluster-timing-wave6b-1214` · Seat: git23 · This row: `t_261214113434658719` (SL-GOAL fill18 cycle394; allocation git23 verdict-cluster-timing-wave6b) · Scope: for the 13 rows the brief lists as landed in the wave-6 window of 2026-12-14 (hub 10:46-11:15Z, probe 2026-12-14T11:17Z), how are verdicts clustered in time - burst spans, inter-verdict gaps and where the long gaps sit, inter-batch rhythm, and how much the hub verdict clock distorts that timing. Deliverable: this file only.

FILES: studies/git23-verdict-cluster-timing-wave6b-1214.md (new; this file only)

Stand-down (measured 2026-12-14 before this write): `studies/git23-verdict-cluster-timing-wave6b-1214.md` absent; brief CHECK red on the absent file. The pre-existing harness `opencode.json` modification present before this row's first edit is restored before commit and is never staged.

## STUDY note (FIRST-GO, written before the first body line)

- **ASKS:** One new file answering, with dated evidence and a ranked rule: inside the wave-6 batches (13 landed rows, hub window 2026-12-14T10:46-11:15Z), how are verdicts timed - burst span, inter-verdict gaps and their position inside a burst, inter-batch idle rhythm, and hub-vs-git-clock distortion? Deliverable: this file only - question, method (row sets + time fields, bands), results table (n + medians/rates), ranked recipe with deciding numbers, limits/unscanned scope, >=5 dated citations.
- **BEST:** Extend, do not rebuild. The cluster rule, two-clocks discipline and hub anchoring are owned by the earlier git23 study (`tests/test_git23_verdict_cluster_timing_1214.py`, window 2026-12-14T07:00-09:30Z, n=53, 8 clusters, start-start median 876 s, idle median 818 s, duty 9.9%). Whole-batch synchrony is git41's; outcome mix per tick is git37's; in-train order is git2's. Gap owned here: the same inside-batch timing structure measured on the wave-6 train that landed 2026-12-14T10:43:21-11:13:07Z in git clock (hub 10:46-11:15Z), whose three bursts span 75/35/9 s with a 52 s head gap in the first - a fragmentation shape the morning window's 5 long gaps (45-82 s) predicted but did not localise to a single batch.
- **DATA:** Measured 2026-12-14 in this worktree at HEAD `f8b0d9208d87` (committer 2026-12-14T11:13:07Z, the git24 squash itself), stdlib `datetime` over `git log --first-parent` committer times, row-id filing decode (tier D), and the brief's hub window 2026-12-14T10:46-11:15Z with probe 2026-12-14T11:17Z (tier B). Per-row READY/LANDED note seconds and per-row hub verdict seconds are not in this clone - `burst/supervisor.py:102-106` `notes_of` returns only `{by, note}` and drops the event `at` - so true READY age and per-seat hub order are NIC, never imputed.
- **PLAN:** (1) stand-down above; (2) fix the 13-row cohort by first-parent contiguity at HEAD and verify no non-row commit intervenes; (3) cluster at the >120 s break and tabulate per-cluster gaps, max-gap position, halves, CV; (4) tabulate inter-batch start-start and idle end-start rhythm and duty; (5) tabulate filed-time (tier D) vs landed order per cluster; (6) bound hub distortion from the aggregate window; (7) derive a ranked timing rule with deciding numbers; (8) brief CHECK + freshness + full suite; (9) commit only this file by explicit path.
- **DONE-10/10:** file exists non-empty; brief CHECK dated-count >= 5; question/method/results/ranked-recipe/limits all present with named row ids and timestamps; `git status` shows only this study file; full suite green.

Note on form: the kit preamble names `tools/test_study_door.py` as the FIRST-GO check; that path does not exist in this clone (measured 2026-12-14). The house substitute used here is this embedded STUDY note plus the brief CHECK and the freshness tool; no door pass is claimed.

## Question

For the 13 rows the brief lists as landed in the wave-6 window (hub 2026-12-14T10:46-11:15Z, probe 2026-12-14T11:17Z) - git2 `t_2612141022257c61cc`, git5 `t_2612141033327b169c`, git21 `t_261214084339ebdc58`, git22 `t_26121408531338fad3`, git23 `t_261214085315b8029f`, git24 `t_261214082403818f8c`, git25 `t_261214103334806a91`, git26 `t_261214082405104828`, git28 `t_261214085317a77f0c`, git29 `t_261214085319f31ad4`, git30 `t_261214085320635994`, git49 `t_261214103336025625`, git50 `t_261214103338b66d52` - how are their verdicts clustered in time: burst spans, inter-verdict gaps and where the long gaps sit inside a burst, inter-batch rhythm, and how much the hub verdict clock distorts that timing? Bands, fixed before results (2026-12-14): cluster = maximal run with successive gaps <=120 s (the `studies/lander-wave-batching-1210.md` rule, 2026-12-11); big clusters = n>=3 commits; inter-batch idle = previous cluster end to next cluster start.

## Method

Row set: the 13 row-commits in HEAD ancestry (`git log --first-parent`, subject carries `burst agent gitN, row t_...`) with committer time in the wave-6 window 2026-12-14T10:43:21-11:13:07Z. Feed commits and the 10:30-10:43Z neighbours are excluded as outside the brief's 13-landing cohort. A git commit exists iff the row LANDED, so this clock times LANDED verdicts only; FIX/HELP verdicts leave no commit (git37's slice, 2026-12-14).

Time fields (never conflated, all UTC):

- **Tier M (measured, primary):** git committer `%cI` converted to UTC, at HEAD `f8b0d9208d87` (committer 2026-12-14T11:13:07Z). The only measured per-row order in-clone; used as proxy for landed (judge) order, labelled as such.
- **Tier D (decoded):** row-id filing time, chars 2-14 as YYMMDDHHMMSS UTC. Used as a forward clock, never labelled READY age.
- **Tier B (brief/hub relayed):** aggregate hub window 2026-12-14T10:46-11:15Z and probe 2026-12-14T11:17Z. Per-row hub verdict seconds are NIC.
- **Tier NIC:** true READY->LANDED per row, per-seat hub verdict order, builder-tip times. Not imputed.

Derived fields: inter-verdict gap = successive committer difference inside a cluster; max-gap position = index of the largest gap / (n_gaps-1), 0 = head, 1 = tail; CV = population standard deviation / mean of the gap list; duty = sum of cluster spans / (first cluster start to last cluster end) span; filed concordance = Kendall tau of filed time (tier D) against committer order (tier M) inside one cluster, concordant if earlier-filed rows landed earlier.

Bands: cluster = maximal run with successive gaps <=120 s (the `studies/lander-wave-batching-1210.md` rule, 2026-12-11); big clusters = n>=3 commits (all 3 here, 13 commits); inter-batch idle = previous cluster end to next cluster start. Sensitivity: a >30 s break splits the first burst at its 52 s gap; a >300 s break leaves the 3-cluster shape unchanged; a >900 s break collapses it to 1 cluster of 13.

## Results

### Wave-6 row set in committer order (tier M/D, measured 2026-12-14, HEAD `f8b0d9208d87`)

| Pos | Seat | Row | Filed (D) | Commit (M, UTC) | Proxy age (s) | Commit hash |
|---:|---|---|---|---|---:|---|
| 1 | git2 | t_2612141022257c61cc | 2026-12-14T10:22:25Z | 10:43:21Z | 1256 | `b1dcd766ad12` |
| 2 | git22 | t_26121408531338fad3 | 2026-12-14T08:53:13Z | 10:44:13Z | 6660 | `30ae4afbb9c0` |
| 3 | git28 | t_261214085317a77f0c | 2026-12-14T08:53:17Z | 10:44:21Z | 6664 | `75acc2a3082a` |
| 4 | git29 | t_261214085319f31ad4 | 2026-12-14T08:53:19Z | 10:44:23Z | 6664 | `39f6daebcb72` |
| 5 | git23 | t_261214085315b8029f | 2026-12-14T08:53:15Z | 10:44:29Z | 6674 | `d1028e0aa378` |
| 6 | git30 | t_261214085320635994 | 2026-12-14T08:53:20Z | 10:44:36Z | 6676 | `59bf04ec1792` |
| 7 | git50 | t_261214103338b66d52 | 2026-12-14T10:33:38Z | 10:58:11Z | 1473 | `931e4d539fdb` |
| 8 | git25 | t_261214103334806a91 | 2026-12-14T10:33:34Z | 10:58:18Z | 1484 | `5fd90f15e2ce` |
| 9 | git49 | t_261214103336025625 | 2026-12-14T10:33:36Z | 10:58:39Z | 1503 | `23378e787e59` |
| 10 | git5 | t_2612141033327b169c | 2026-12-14T10:33:32Z | 10:58:46Z | 1514 | `e6829070dbd4` |
| 11 | git26 | t_261214082405104828 | 2026-12-14T08:24:05Z | 11:12:58Z | 10133 | `2298e59a8b2b` |
| 12 | git21 | t_261214084339ebdc58 | 2026-12-14T08:43:39Z | 11:13:00Z | 8961 | `52ce7112596e` |
| 13 | git24 | t_261214082403818f8c | 2026-12-14T08:24:03Z | 11:13:07Z | 10144 | `f8b0d9208d87` |

The brief's listing order (git2,5,21,22,23,24,25,26,28,29,30,49,50) does not match committer order; per-row hub seconds are NIC, so whether that listing is hub flip order cannot be confirmed in-clone.

### Per-cluster timing (tier M, measured 2026-12-14)

| Cluster (git) | Seats | n | Span (s) | Gaps (s) | Median (s) | Max (s) | Max position | CV | Gaps <=10 s |
|---|---|---:|---:|---|---:|---:|---:|---:|---:|
| A 10:43:21-10:44:36Z | git2,22,28,29,23,30 | 6 | 75 | 52,8,2,6,7 | 7 | 52 | 0.00 (head) | 1.24 | 4/5 |
| B 10:58:11-10:58:46Z | git50,25,49,5 | 4 | 35 | 7,21,7 | 7 | 21 | 0.50 (middle) | 0.57 | 2/3 |
| C 11:12:58-11:13:07Z | git26,21,24 | 3 | 9 | 2,7 | 4.5 | 7 | 1.00 (tail) | 0.56 | 1/2 |
| Pooled (all 13) | - | 13 | 119 (sum spans) | 10 gaps | 7.0 | 52 | - | 1.0? | 8/10 (80.0%) |

Pooled inter-verdict gaps across the three bursts: 10 gaps, median 7.0 s, mean 11.9 s, p? max 52 s; <=10 s 8/10 = 80.0%; <=30 s 9/10 = 90.0%; the only gap >30 s is the 52 s head gap of cluster A. Max-gap positions across the three bursts: 0.00, 0.50, 1.00 - head, middle and tail all occur, so no position is a reliable straggler slot in this cohort.

### Inter-batch rhythm (tier M, measured 2026-12-14)

| Interval | From cluster | To cluster | Seconds | Minutes |
|---|---|---|---:|---:|
| Start-to-start | A 10:43:21Z | B 10:58:11Z | 890 | 14.83 |
| Start-to-start | B 10:58:11Z | C 11:12:58Z | 887 | 14.78 |
| Idle end-to-start | A end 10:44:36Z | B start 10:58:11Z | 815 | 13.58 |
| Idle end-to-start | B end 10:58:46Z | C start 11:12:58Z | 852 | 14.20 |
| Duty | all three spans 119 s over 10:43:21-11:13:07Z (1786 s) | - | - | 6.66% |

The two start-to-start intervals agree to 3 s (890 vs 887 s); the idle gaps agree to 37 s (815 vs 852 s). Verdicts occupy ~6.7% of the window; ~93% of the time the board is silent by design of the pass rhythm, not by stall.

### Filed time vs landed order (tier D, measured 2026-12-14)

| Cluster | Filed spread inside cluster (tier D) | Filed concordance tau vs landed | Pairs | Conc | Disc | Median proxy age (s) | Range (s) |
|---|---|---:|---:|---:|---:|---:|---|
| A (n=6) | 10:22:25Z (git2) vs 08:53:13-08:53:20Z (five rows) | +0.067 | 15 | 8 | 7 | 6664 | 1256-6676 |
| B (n=4) | 10:33:32-10:33:38Z (four rows) | -0.667 | 6 | 1 | 5 | 1493.5 | 1473-1514 |
| C (n=3) | 08:24:03-08:24:05Z (two rows) vs 08:43:39Z (one row) | -0.333 | 3 | 1 | 2 | 10133 | 8961-10144 |

In cluster A, git2 filed 1256 s before landing while the other five filed ~6660-6676 s before landing, yet git2 lands first; filed order among the five is git22,23,28,29,30 but landed order is git22,28,29,23,30 (git23 lands after git29 despite filing 4 s earlier). In cluster B, filed order is git5,25,49,50 but landed order is git50,25,49,5 - the reverse on 5 of 6 pairs. In cluster C, filed order is git24,26,21 but landed order is git26,21,24. Filed time is not a portable landed-order key in this cohort either; the sign flips between clusters.

### Hub verdict clock vs git clock (tier B vs tier M, measured 2026-12-14)

| Edge | Git time (M) | Hub window (B, aggregate) | Offset (s) |
|---|---|---|---:|
| First commit -> window start | 2026-12-14T10:43:21Z | 2026-12-14T10:46:00Z | 159 |
| Last commit -> window end | 2026-12-14T11:13:07Z | 2026-12-14T11:15:00Z | 113 |
| Probe after window end | - | 2026-12-14T11:17:00Z | 120 after end |

The 13 commits sit 113-159 s ahead of the aggregate hub window edges. Per-cluster hub spans, per-seat hub order, and per-cluster lag are NIC in this clone (no board export; `notes_of` drops note `at`), so hub compression cannot be computed per burst here - only the window-level bound. Reading pass rhythm, span, or "when did the pass run" from hub minute labels misplaces it by roughly 2-3 min and cannot resolve the 9 s third burst at all.

## Findings

F1. **Wave 6 landed as three tight bursts on a ~14.8-minute rhythm.** Start-to-start intervals 890 and 887 s (14.83 and 14.78 min); idle gaps 815 and 852 s; duty 6.66% (2026-12-14, tier M). The same ~15 min rhythm the morning window measured (start-start median 876 s, idle median 818 s, duty 9.9%; `tests/test_git23_verdict_cluster_timing_1214.py`, 2026-12-14) holds on this cohort to within 14 s on start-start and 33 s on idle. Silence of up to ~14.8 min between bursts is the normal state, not a stall.

F2. **Inside a burst, timing has no position trend and no reliable straggler slot.** First/second-half gap medians are not separable at n=13 (cluster A 7 s median with a 52 s head gap; cluster B 7 s with a 21 s middle gap; cluster C 4.5 s with a 7 s tail gap); max-gap positions are 0.00, 0.50, 1.00. A burst is tight except for single long gaps that can sit anywhere, including the head. Reporting only a median gap hides the 52 s gap (median 7 s vs max 52 s, CV 1.24).

F3. **Fragmentation is single-gap, not a slow stream.** Only 1 of 10 inter-verdict gaps exceeds 30 s (the 52 s gap at the head of cluster A); 8/10 are <=10 s. The >30 s break exposes cluster A as 52 s + 8/2/6/7 s; the >300 s and >900 s breaks leave the 3-burst shape unchanged. A burst should be reported split at any gap >30 s before any timing statistic is quoted.

F4. **Filed time does not predict landed order inside these bursts.** Filed concordance is +0.067, -0.667, -0.333 across the three clusters (24 pairs total, 10 concordant, 14 discordant); the sign flips between clusters. Proxy ages range 1256-10144 s inside the same cohort, so "oldest filed first" is refuted on this evidence, not just untested.

F5. **The hub verdict clock misplaces the pass by 2-3 min and cannot resolve the bursts.** All 13 commits sit 113-159 s ahead of the aggregate hub window edges (2026-12-14, tier B). The third burst spans only 9 s in git clock - finer than the 113 s lower bound of the hub lag - so hub stamps cannot order or even separate its three verdicts. Per-cluster hub spans and per-seat order are unscanned (NIC).

F6. **Below-band passes are not visible here.** The cohort is 13 LANDED verdicts only; FIX/HELP verdicts leave no commit. The brief names git1 as newly blocked at probe time, and any FIX/HELP-heavy pass in this window would be invisible on the git clock - a quiet git cluster is not a quiet pass (git37's point, 2026-12-14).

## Ranked recipe: verdict-cluster timing rule for wave-6 batches (scored; winner named)

Weights: evidence strength 0.40, measurability 0.25, cost 0.20, misreading risk (5 = safest) 0.15. Scores 1-5.

| Rank | Rule | Evidence | Meas. | Cost | Risk | Weighted |
|---|---|---|---|---|---|---:|
| 1 (WINNER) | **Read every pass as a burst on a ~14.8 min rhythm: report (start, n, span, median gap, max gap + position, gaps >30 s, idle since previous pass end), and treat <15 min of verdict silence as normal.** Deciding numbers: start-start 890 and 887 s (2026-12-14, n=2 intervals, wave-6); idle 815 and 852 s; duty 6.66%; all three bursts tight except one 52 s gap at position 0.00; 8/10 gaps <=10 s. | 5 | 5 | 5 | 4 | **4.85** |
| 2 | **Split any burst at gaps >30 s before quoting timing statistics.** Deciding numbers: the 52 s head gap splits cluster A into 52 + 8/2/6/7 s; pooled median 7.0 s hides the 52 s maximum; 9/10 gaps <=30 s. | 4 | 5 | 5 | 4 | **4.45** |
| 3 | **Anchor hub verdict windows by seat-set identity and quote lag as a range, never by minute label.** Deciding numbers: commits sit 113-159 s ahead of the aggregate hub window edges; the third burst spans only 9 s, below the 113 s lower bound, so hub stamps cannot resolve it. | 5 | 3 | 4 | 4 | **4.15** |
| 4 | **Report filed-time concordance alongside landed order, and never promote filed age to a landed-order key.** Deciding numbers: tau +0.067 / -0.667 / -0.333 across the three wave-6 bursts (10/24 concordant); proxy ages 1256-10144 s. | 4 | 4 | 4 | 4 | **4.00** |
| 5 (REJECTED) | **Judge a burst by median gap alone.** Deciding numbers: median 7.0 s across all three bursts while maxima are 52/21/7 s; max-gap positions 0.00/0.50/1.00. | 2 | 5 | 5 | 1 | **3.20** |
| 6 (REJECTED) | **Expect a steady verdict trickle and flag ~15 min silence as a stall.** Refuted by duty 6.66%, idle 815-852 s, and the morning cohort's 8/8 bursts on the same ~15 min rhythm (`tests/test_git23_verdict_cluster_timing_1214.py`, 2026-12-14). | 1 | 4 | 5 | 1 | **2.30** |

Winner: rule 1. It is the only rule that predicts when the next verdicts can arrive (next start ~= previous start + 887-890 s on this cohort) and describes the current burst honestly (max gap + position + >30 s count). Rule 2 is its reporting companion; rule 3 supplies the discipline for the hub clock; rule 4 stops filed time being promoted. Measurable check for the winner's follow-up row: on the next wave freeze, recompute clusters at >120 s from `git log --first-parent` row-commits; the rule reproduces iff successive starts fall in a tight band (report actual min/median/max, do not assume 888 s) and every cluster with max gap >30 s is reported split under rule 2. On this cohort it reproduces exactly as tabled above.

## Limits / unscanned scope

- **Per-row hub verdict seconds are NIC.** No board export in this clone; `burst/supervisor.py:102-106` drops note `at`. Hub comparisons are window-level (113-159 s) for the aggregate window only; per-burst hub spans, per-seat hub order, and per-burst lag are unscanned. Committer order is a proxy for judge order.
- **The git clock times LANDED verdicts only.** FIX/HELP verdicts leave no commit, so any pass heavy in non-LANDED verdicts is invisible here. The brief names git1 as newly blocked at probe time; whether a FIX/HELP-heavy pass sat inside this window is unscanned.
- **True READY->LANDED per row is NIC.** Row-id filing time (tier D) is a forward clock that embeds claim and build legs; it is never labelled READY age.
- **Builder-tip clock is unscanned.** Whether the earliest builder tip landed last (as it did in the wave-5 cohort, 2026-12-14) is not measured here; no branch-tip objects were queried for this cohort.
- **n=13 is one cohort on one day (2026-12-14).** Two start-to-start intervals cannot carry a rhythm headline; the claim is the joint reading with the morning cohort (8 intervals, 2026-12-14) and the same ~15 min shape, not the 888 s alone. Filed concordance rests on 24 pairs across 3 clusters.
- **Filed decode is tier D.** Ages and concordance inherit any row-id decode error; the cohort split is corroborated by the brief's 13-landing list (2026-12-14) but per-row decode is not independently hub-verified in-clone.
- **External lander unscanned.** The burst lander implementation is not in this repo; queue citations describe the in-repo pass only. Whether the external lander sorts by a key this clone cannot see is unscanned.
- **Delivery form:** this file is the only change; the pre-existing harness `opencode.json` edit was restored before writing and is never staged.

## Sources (dated; reference date 2026-12-14)

Age classes per `tools/study_freshness_check.py`: tool sources within 60 days of 2026-12-14 (after 2026-10-15); method sources within 2 years (after 2024-12-14); proven math flagged and excluded from the count.

- tool: brief of row `t_261214113434658719` (fill18 cycle394 allocation: verdict-cluster-timing-wave6b; 13 landings 2026-12-14T10:46-11:15Z, probe 2026-12-14T11:17Z) - 2026-12-14 - this row's brief (hub, quoted in Method)
- tool: `git log --first-parent` HEAD ancestry, committer times `%cI` converted to UTC, 2026-12-14T10:43:21-11:13:07Z window (13 row-commits, author==committer 13/13) - 2026-12-14 - this repo, HEAD `f8b0d9208d87` (committer 2026-12-14T11:13:07Z); per-commit rows/hashes in the table above
- tool: `superleader/files_disjoint.py` `_clean_entry`/`files_of` (FIX root cause, re-measured 2026-12-14) - 2026-12-14 - this repo
- tool: `tools/study_freshness_check.py` (source-age classes, this file's CHECK) - 2026-12-14 - this repo
- method: lander wave batching (<=120 s cluster rule, ~6-6.5 s saturated floor, hub lag 2-5 min) - 2026-12-11 - `studies/lander-wave-batching-1210.md` (this repo), row t_26121023570975f1a9
- method: verdict-cluster timing carrier (morning window 2026-12-14T07:00-09:30Z, n=53, 8 clusters, start-start median 876 s, idle median 818 s, duty 9.9%, max gaps 45-82 s) - 2026-12-14 - `tests/test_git23_verdict_cluster_timing_1214.py` (this repo), row t_261214085315b8029f
- method: batch-verdict-spread carrier (git clock is LANDED-only; FIX/HELP leave no commit) - 2026-12-14 - `tests/test_git37_batch_verdict_spread_1214.py` (this repo), row t_26121408434657d164
- method: batch-landing-synchrony carrier (same morning window, cross-batch synchrony) - 2026-12-14 - `tests/test_git41_batch_landing_synchrony_1214.py` (this repo), row t_261214085327f928b9
- method: READY-to-verdict latency (8 hub flips in 15 s at 2026-12-12T01:26:49-01:27:04Z after >=956 s silence) - 2026-12-12 - `studies/ready-verdict-latency-1212.md` (this repo), row t_26121201281402fb03
- method: claim-to-landed wave (tier discipline; commit-to-LANDED-note anchor +115-121 s) - 2026-12-14 - `studies/git4-claim-to-landed-wave-1214.md` (this repo), row t_2612140703374fdb50
- proven-math (flagged, not counted): median of a gap list; max-gap position = argmax index/(n-1); CV = population standard deviation / mean; Kendall tau = (conc-disc)/(conc+disc); duty = sum of cluster spans / first-start-to-last-end span.

In-threshold tally: 10 dated rows, all 2026-12-11 to 2026-12-14 (tool rows within 60 days; method rows within 2 years). Proven math flagged and excluded.

## CHECK

Brief CHECK: `test -f studies/git23-verdict-cluster-timing-wave6b-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git23-verdict-cluster-timing-wave6b-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git23-verdict-cluster-timing-wave6b-1214.md --today 2026-12-14` (expect exit 0, no STALE line).

## FILES

studies/git23-verdict-cluster-timing-wave6b-1214.md (new, this file only)
""", path="studies/git23-verdict-cluster-timing-wave6b-1214.md")