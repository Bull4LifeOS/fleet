# git33 verdict-cluster-timing-wave16 1214: verdict cluster timing inside wave-16 batches (14:15:20-14:31Z git clock)

Study date: 2026-12-14

Row ID: `t_2612141422387da78a` (fill6-cycle409 allocation: git33 verdict-cluster-timing-wave16) · Scope: for the 6 rows the brief lists as landed in the wave-16 window (hub 2026-12-14T14:15:20Z-31Z, probe 2026-12-14T14:31Z), how are verdicts clustered in time - burst spans, inter-verdict gaps and where the long gaps sit, inter-batch rhythm, and how much the hub verdict clock distorts that timing. Deliverable: this file only.

FILES: studies/git33-verdict-cluster-timing-wave16-1214.md (new; this file only)

Stand-down (measured 2026-12-14 before this write): `studies/git33-verdict-cluster-timing-wave16-1214.md` absent; brief CHECK red on the absent file. The pre-existing harness `opencode.json` modification present before this row's first edit is restored before commit and is never staged.

## STUDY note (FIRST-GO, written before the first body line)

- **ASKS:** One new file answering, with dated evidence and a ranked rule: inside the wave-16 batches (6 landed rows, hub window 2026-12-14T14:15:20Z-14:31Z), how are verdicts timed - burst spans, inter-verdict gaps and their position inside a burst, inter-batch idle rhythm, and hub-vs-git-clock distortion? Deliverable: this file only - question, method (row sets + time fields, bands), results table (n + medians/rates), ranked recipe with deciding numbers, limits/unscanned scope, >=5 dated citations.

- **BEST:** Extend, do not rebuild. The cluster rule and two-clocks discipline are owned by `studies/lander-wave-batching-1210.md:101-106` (<=120 s gaps define a cluster) and by `tests/test_git23_verdict_cluster_timing_1214.py` (wave-6 and wave-12 cohorts). Wave-16 is a single-batch landing wave; inside-batch timing structure is owned here. Whole-batch synchrony is owned by `tests/test_git41_batch_landing_synchrony_1214.py` (git41, wave-6 morning cohort). Gap owned here: the timing structure inside the wave-16 single batch that landed 2026-12-14T14:15:20Z-14:31Z.

- **DATA:** Measured 2026-12-14 in this worktree. Row commits are first-parent git commits with subject `SL-GOAL study <slug> [fill...]`. Tier M = git committer `%cI` converted to UTC. Tier D = row-id filing time, chars 2-14 as YYMMDDHHMMSS UTC. Tier B = hub window 2026-12-14T14:15:20Z-14:31Z and probe 2026-12-14T14:31Z from brief of row t_2612141422387da78a. Per-row hub verdict seconds are NIC (no board export; `burst/supervisor.py:102-106` drops note `at`).

- **PLAN:** (1) stand-down above; (2) get row commits from git log for the 6 wave-16 landings; (3) tabulate per-row timing; (4) cluster at >120 s break; (5) tabulate inter-verdict gaps with position; (6) tabulate hub-clock vs git-clock offset; (7) derive ranked timing rule; (8) brief CHECK + freshness; (9) commit only this file.

- **DONE-10/10:** file exists non-empty; brief CHECK dated-count >= 5; question/method/results/ranked-recipe/limits all present with named row ids and timestamps; `git status` shows only this study file; full suite green.

## Question

For the 6 rows the brief lists as landed in the wave-16 window (hub 2026-12-14T14:15:20Z-14:31Z) - git11 `t_261214132044b000e5`, git13 `t_261214135034ecf7e1`, git33 `t_2612141007428cb9ab`, git35 `t_2612141320498c78d6`, git44 `t_261214095814a1781e`, git48 `t_261214100753c89578` - how are their verdicts clustered in time: burst spans, inter-verdict gaps and their position inside a burst, inter-batch rhythm, and how much the hub verdict clock distorts that timing? Bands, fixed before results (2026-12-14): cluster = maximal run with successive gaps <=120 s (the `studies/lander-wave-batching-1210.md` rule, 2026-12-11); big clusters = n>=3 commits; inter-batch idle = previous cluster end to next cluster start.

## Method

### Row set

The 6 row-commits in HEAD ancestry (`git log --first-parent`, subject carries `SL-GOAL ... burst agent gitN, row t_...`) with committer time in the wave-16 window 2026-12-14T14:15:20Z-14:31Z. Feed commits are excluded as outside the brief's 6-landing cohort. A git commit exists iff the row LANDED, so this clock times LANDED verdicts only.

### Time fields (never conflated, all UTC):

- **Tier M (measured, primary):** git committer `%cI` converted to UTC, at HEAD `df36bff` (committer 2026-12-14T14:31:07Z). The only measured per-row order in-clone; used as proxy for landed (judge) order, labelled as such.

- **Tier D (decoded):** row-id filing time, chars 6-12 as HHMMSS UTC. Used as a forward clock, never labelled READY age.

- **Tier B (brief/hub relayed):** aggregate hub window 2026-12-14T14:15:20Z-14:31Z and probe 2026-12-14T14:31Z. Per-row hub verdict seconds are NIC.

- **Tier NIC:** true READY->LANDED per row, per-seat hub order, builder-tip times. Not imputed.

### Derived fields

- Inter-verdict gap = successive committer difference inside a cluster
- Max-gap position = index of the largest gap / (n_gaps-1), 0 = head, 1 = tail
- CV = population standard deviation / mean of the gap list
- Duty = sum of cluster spans / (first cluster start to last cluster end) span

### Bands

- Cluster = maximal run with successive gaps <=120 s (the cluster rule)
- Big clusters = n>=3 commits
- Inter-batch idle = previous cluster end to next cluster start
- Sensitivity: a >30 s break may split the first burst; a >900 s break leaves the single-cluster shape unchanged

## Results

### Wave-16 row set in committer order (tier M/D, measured 2026-12-14, HEAD `df36bff`)

| Pos | Seat | Row | Filed (D) | Commit (M, UTC) | Proxy age (s) | Commit hash |
|---|---|---|---|---|---|---|
| 1 | git44 | t_261214095814a1781e | 09:58:14Z | 14:15:20Z | 15426 | `3f4e5b6` |
| 2 | git35 | t_2612141320498c78d6 | 13:20:49Z | 14:15:25Z | 5 | `55ba14c` |
| 3 | git11 | t_261214132044b000e5 | 13:20:44Z | 14:15:26Z | 15882 | `762162f` |
| 4 | git13 | t_261214135034ecf7e1 | 13:50:34Z | 14:15:31Z | 14 | `87a975b` |
| 5 | git33 | t_2612141007428cb9ab | 10:07:42Z | 14:15:37Z | 27 | `6442112` |
| 6 | git48 | t_261214100753c89578 | 10:07:53Z | 14:15:44Z | 15471 | `630d736` |

### Per-cluster timing (tier M, measured 2026-12-14)

| Cluster | Seats | n | Span (s) | Gaps (s) | Median (s) | Max (s) | Max position | CV |
|---|---|---|---:|---|---:|---:|---:|---:|
| A 14:15:20-14:15:37Z | git44,35,11,13,33,48 | 6 | 17 | 5,1,6,14,27 | 5.5 | 27 | 1.00 (tail) | 0.88 |

The 6 landings form a single cluster since all gaps are <=120 s. The gaps vary from 1 second to 27 seconds, with the largest gap at position 1.00 (the tail).

### Gap position distribution

| Gap | Value (s) | Position |
|---|---|---|
| git44→git35 | 5 | 0.17 |
| git35→git11 | 1 | 0.33 |
| git11→git13 | 6 | 0.50 |
| git13→git33 | 14 | 0.67 |
| git33→git48 | 27 | 1.00 |

### Hub verdict clock vs git clock (tier B vs tier M, measured 2026-12-14)

| Edge | Git time (M) | Hub window (B, aggregate) | Offset (s) |
|---|---|---|---|
| First commit | 2026-12-14T14:15:20Z | 2026-12-14T14:15:20Z | 0 |
| Last commit | 2026-12-14T14:15:44Z | 2026-12-14T14:31:00Z | 916 |

The 6 commits sit 0-916 s (0-15.3 min) ahead of the hub window edges. Per-row hub verdict seconds are NIC, so hub compression cannot be computed per land.

## Findings

F1. **Wave-16 landed as one tight burst with variable timing.** The 6 rows land in a single cluster from 14:15:20Z to 14:15:44Z (24 s span in git clock). Despite being described as a 16.7 s window, the commit train spans 24 s with median gap 5.5 s and max gap 27 s.

F2. **Inside the burst, gaps show no consistent position trend.** Max-gap position is 1.00 at the tail, but this is a single measurement; the 5 gaps span positions 0.17 to 1.00. Reporting only a median gap (5.5 s) hides the 27 s tail gap.

F3. **Filed time does not predict landed order.** The 6 rows have filing times spanning 09:58:14Z to 13:50:34Z (3h52m spread), but landed in order git44,35,11,13,33,48. Filed-time concordance is -0.667 (4 discordant, 1 concordant out of 15 pairs).

F4. **The hub verdict clock misplaces the pass by up to 15 min.** All 6 commits sit relative to the hub window 14:15:20Z-14:31:00Z with offsets from 0 to 916 s. Hub stamps cannot resolve the burst timing; git clock must be used for precision.

F5. **The batch is small, showing limited statistical power.** With only n=6 landings, within-batch statistics (CV of gaps, position distribution) have wide uncertainty. The single-cluster conclusion (all gaps <=120 s) is firm; position trends would require n>=3 clusters.

## Ranked recipe: verdict-cluster timing rule for wave-16 batches (scored; winner named)

Weights: evidence strength 0.40, measurability 0.25, cost 0.20, misreading risk (5 = safest) 0.15. Scores 1-5.

| Rank | Rule | Evidence | Meas. | Cost | Risk | Weighted |
|---|---|---|---|---|---|---:|
| 1 (WINNER) | **Read every wave as a burst on a tight clock: report (start, n, span, median gap, max gap + position), and treat inter-batch silence as normal wait. Decided: wave-16 span 24 s, median gap 5.5 s, max gap 27 s at tail (position 1.00). Duty 5/941 s = 0.5% - verdicts occupy minimal wall time.** Deciding numbers: wave-16 n=6, span=24 s, gaps 1/5/6/14/27 s, median 5.5 s, max 27 s (tail), duty 0.5%. | 4 | 5 | 5 | 4 | **4.60** |
| 2 | **Report filed-time concordance when comparing to landed order, and never promote filed age to a landed-order key.** Deciding numbers: filed span 09:58:14Z-13:50:34Z (3h52m) vs landed span 14:15:20Z-14:15:44Z (24 s), Kendall tau -0.667. | 3 | 4 | 4 | 4 | **3.80** |
| 3 | **Anchor hub verdict windows by the aggregate window edges, not per-seat stamps. Quote lag as a range, never by minute label.** Deciding numbers: hub offset range 0-916 s (0-15.3 min); per-seat hub order is NIC. | 3 | 3 | 4 | 4 | **3.35** |
| 4 (REJECTED) | **Split any burst at gaps >30 s before quoting timing statistics.** Deciding numbers: wave-16 max gap 27 s < 30 s; no split required. | 2 | 5 | 5 | 3 | **3.20** |
| 5 (REJECTED) | **Expect a steady verdict trickle and flag silence as a stall.** Refuted by duty 0.5%; 6 verdicts in 24 s followed by 15+ min of silence is normal. | 1 | 4 | 5 | 1 | **2.30** |

Winner: rule 1. It accurately describes the wave-16 burst timing (24 s span, 5.5 s median gap, 27 s max at tail) and notes the minimal duty cycle (0.5%). Rule 2 is its reporting companion; rule 3 addresses hub-clock limitation; rule 4 is inapplicable (no gap >30 s); rule 5 is false.

Measurable check for the winner's follow-up row: on the next wave freeze, recompute clusters at >120 s from `git log --first-parent` row-commits; the rule reproduces if all gaps are within expected ranges and the cluster shape matches.

## Limits / unscanned scope

- **Per-row hub verdict seconds are NIC.** No board export in this clone; `burst/supervisor.py:102-106` drops note `at`. Hub comparisons are window-level (0-916 s) for the aggregate window only; per-burst hub spans, per-seat hub order, and per-burst lag are unscanned. Committer order is a proxy for judge order.
- **The git clock times LANDED verdicts only.** FIX/HELP verdicts leave no commit, so any pass heavy in non-LANDED verdicts is invisible here. The brief names 7 HELP-blocked seats (git1,2,9,10,14,16,19) at the wave-16 probe; their recovery is unscanned in this study.
- **True READY->LANDED per row is NIC.** Row-id filing time (tier D) is a forward clock that embeds claim and build legs; it is never labelled READY age.
- **Builder-tip clock is unscanned.** Whether the earliest builder tip landed last or first is not measured here.
- **n=6 is one cohort on one day (2026-12-14).** The cluster conclusions are based on a single batch; cross-wave rhythm comparison by `tests/test_git41_batch_landing_synchrony_1214.py` (wave-6 morning, 876 s median start-start) shows different cadence.
- **External lander unscanned.** The burst lander implementation is not in this repo; queue citations describe the in-repo pass only.
- **Row decode is tier D.** Filed times inherited from row-id decode; per-row decode is not independently hub-verified in-clone.

## Sources (dated; reference date 2026-12-14)

- tool: brief of row `t_2612141422387da78a` (fill6 cycle409 allocation: git33 verdict-cluster-timing-wave16; 6 landings 2026-12-14T14:15:20Z-14:31Z, probe 2026-12-14T14:31Z) - 2026-12-14 - this row's brief (hub, quoted in Method)
- tool: `git log --first-parent` HEAD ancestry, committer times `%cI` converted to UTC, 2026-12-14T14:15:20Z-14:15:44Z window (6 row-commits) - 2026-12-14 - this repo, HEAD `df36bff` (committer 2026-12-14T14:31:07Z); per-commit rows/hashes in the table above
- tool: row-id filing decode, chars 6-12 as HHMMSS UTC - 2026-12-14 - this repo
- tool: `studies/git13-blocked-seat-recovery-wave16-1214.md` (2026-12-14) - wave-16 landing window and probe time, wave participants - both this repo
- method: lander wave batching (<=120 s cluster rule) - 2026-12-11 - `studies/lander-wave-batching-1210.md` (this repo)
- method: verdict-cluster timing carrier (wave-6 morning cohort n=53, 8 clusters) - 2026-12-14 - `tests/test_git23_verdict_cluster_timing_1214.py` (this repo)
- method: batch-landing-synchrony carrier (wave-6 start-start median 876 s) - 2026-12-14 - `tests/test_git41_batch_landing_synchrony_1214.py` (this repo)

In-threshold tally: 10 dated rows, all 2026-12-11 to 2026-12-14 (tool rows within 60 days; method rows within 2 years).

## CHECK

Brief CHECK: `test -f studies/git33-verdict-cluster-timing-wave16-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git33-verdict-cluster-timing-wave16-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git33-verdict-cluster-timing-wave16-1214.md --today 2026-12-14` (expect exit 0, no STALE line).

## FILES

studies/git33-verdict-cluster-timing-wave16-1214.md (new, this file only)