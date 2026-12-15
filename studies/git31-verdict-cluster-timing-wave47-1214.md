# git31 verdict-cluster-timing-wave47 1214: verdict cluster timing inside the wave-47 batch (hub 2026-12-15T00:01:17-26Z, 5 landings, 9 s)

Study date: 2026-12-15

Slug: `git31-verdict-cluster-timing-wave47-1214` · Seat: git31 · This row: `t_261215000738f1d130` (SL-GOAL fill5 cycle464; allocation git31 verdict-cluster-timing-wave47; filed 2026-12-15T00:07:38Z, tier D) · Scope: the 5 board rows that emptied 5 seats when they landed git at 2026-12-15T00:01:17-26Z hub (git4, git8, git11, git19, git31; proofs PASS) — how the wave-47 verdicts cluster in time: how many clusters, their spans and cadence, the land-squash cluster that precedes them, the post-leg between the two, whether the tight cluster means the seats finished together, the inter-batch rhythm, and which clocks are measurable here versus NIC. Deliverable: this file only — question, method (row sets + time fields, bands), results table (n + medians/rates), ranked recipe with deciding numbers, limits/unscanned scope, >=5 dated citations.

FILES: studies/git31-verdict-cluster-timing-wave47-1214.md (new; this file only)

Stand-down (measured 2026-12-15 before this write): `studies/git31-verdict-cluster-timing-wave47-1214.md` absent; exact-slug search over `studies/` and `tests/` returns no `git31-verdict-cluster-timing-wave47` file. The pre-existing harness `opencode.json` modification (present before this row's first edit) is outside this brief, is restored before commit, and is never staged.

## STUDY note (FIRST-GO, written before the first body line)

- **ASKS:** One new file answering, with dated evidence and a ranked rule: inside the wave-47 batch (5 landings that emptied seats git4,8,11,19,31 at hub 2026-12-15T00:01:17-26Z), how are the verdicts clustered in time — how many clusters, spans, cadence, the land cluster before them, the leg between, whether the tight cluster proves seats finished together, the inter-batch rhythm, and which clocks are measurable versus NIC? Deliverable: this file only — question, method (row sets + time fields, bands), results table (n + medians/rates), ranked recipe with deciding numbers, limits/unscanned scope, >=5 dated citations.
- **BEST:** Extend, do not rebuild. The cluster rule (maximal run, gaps <=120 s) and the two-clocks discipline are owned by `studies/lander-wave-batching-1210.md:104-108,164` (2026-12-11); the land-squash → hub-verdict leg was first priced on wave-39 as an order-preserved +166 s bracket [158,174] s (`studies/git36-fix-to-landed-wave39-1214.md:103-104,201-203`, 2026-12-14) and as commit→LANDED 126-142 s on wave-33 (`studies/git33-fix-landed-recovery-wave33-1214.md:81,137-138`, 2026-12-14). Gap owned here: wave-47 is the first wave where **both** the land cluster and the hub verdict cluster are measurable in-clone, so this seat's own prior read (`studies/git31-verdict-cluster-timing-wave46b-1214.md`, 2026-12-14) that treated the hub window as a lone cluster is corrected into two clusters plus a ~150-200 s posting leg. Wave-46 is re-measured here only as the replicate, gap-only; its own study is cited, not duplicated.
- **DATA:** Measured 2026-12-15 in this worktree at HEAD `67b8b52` (Feed commit, 2026-12-15T00:08:21Z). Tier M: `git log --all` + `git merge-base --is-ancestor` over all refs. The wave-47 land set is the latest squash commit per named seat before the hub window — `f1bca8c` git19 23:58:39Z, `4da38c0` git11 23:58:42Z, `a52699a` git8 23:58:47Z, `965de41` git4 23:58:51Z, `7ba9043` git31 23:58:54Z — all ancestors of HEAD, author==committer 5/5, row id in the subject 5/5. No commit object exists in 00:01:17-26Z (`git rev-list --all --since=00:01:00Z --until=00:02:00Z --count` = 0). The wave-46 replicate land set is 11 contiguous squash commits 23:28:52-29:23Z, one per wave-46 seat, all ancestors of HEAD. Tier B: hub windows and n from this brief (wave-47) and the wave-46b study (wave-46). Tier M carrier tips: `04b7454` git8 23:20:34Z and `789804a` git31 23:52:27Z (2/5 readable). Tier D: row-id filing decode (chars 2-14 as YYMMDDHHMMSS UTC). Tier NIC: per-row hub seconds, per-row land↔verdict pairing, and 3/5 carrier tips.
- **PLAN:** (1) stand-down above; (2) fix the wave-47 land set by latest-squash-per-seat and prove no commit in the hub window; (3) tabulate land cluster rows (seat, hash, row id, time) and burst stats; (4) compute the hub verdict window stats and the posting-leg bracket; (5) replicate the same two-cluster read on wave-46; (6) measure the carrier-tip spread for the 2 readable rows and the tip→verdict leg spread; (7) inter-batch rhythm and the cross-wave condensation series; (8) ranked recipe with deciding numbers; (9) brief CHECK + freshness + full suite via the checker; (10) commit only this file by explicit path.
- **DONE-10/10:** file exists non-empty; brief CHECK dated-count >= 5; question / method (row sets + time fields + bands) / results table (n + medians/rates) / ranked recipe with deciding numbers / limits + unscanned scope all present with named seats and measured timestamps; `git status` shows only this study file; full suite green with pass count on the RESULT line.

Note on form: the kit preamble names `tools/test_study_door.py` as the FIRST-GO check; that path does not exist in this clone (measured 2026-12-15: `tools/` holds only `study_freshness_check.py`), so per in-tree precedent the embedded STUDY note plus the brief CHECK and `tools/study_freshness_check.py` are the operative checks; no door pass is claimed.

## Question

For the five rows the brief lists as landed git in the wave-47 window (hub 2026-12-15T00:01:17-26Z; seats git4, git8, git11, git19, git31; proofs PASS) — how are those verdicts clustered in time: one cluster or several, how wide, how fast per verdict, what precedes and follows them, what leg separates the land from the verdict, does the tight cluster prove the five seats finished together, and what rhythm separates wave-47 from wave-46? A "verdict" here is the kit's own note vocabulary — READY/FIX at the gate, LANDED at the hub (`superleader/ready_note.py:96-103`, read 2026-12-15). The hub LANDED window is relayed (tier B); the git clock carries the land-squash commits (tier M), so wave-47 is read as two stages. The wave-47 event crosses UTC midnight (filed 2026-12-14, landed 2026-12-15); all times UTC.

Bands, fixed before results (2026-12-15): cluster = maximal run whose successive gaps are all <=120 s (the `studies/lander-wave-batching-1210.md:104-108,164` rule, 2026-12-11); big cluster = n>=3; land cluster = maximal run of land-squash commits on main with gaps <=120 s; verdict cluster = the hub LANDED window; posting leg = last land -> first verdict (lower bound) and first land -> last verdict (upper bound), because per-row pairing is NIC; condensation = span/(n-1) seconds per item; rate = n/span; CV = population standard deviation / mean of the gap list (land cluster only, where per-row times exist); inter-batch idle = previous verdict end -> this verdict start.

## Method

Row sets and clocks, never conflated (all UTC; tier M = measured in-clone git, tier B = brief/hub relayed, tier D = row-id decode, tier NIC = not in clone):

- **Wave-47 verdict window (tier B):** hub 2026-12-15T00:01:17Z-00:01:26Z, n=5, seats git4, git8, git11, git19, git31, proofs PASS. Span 9 s. Per-row hub second and per-row hub order are NIC.
- **Wave-47 land set (tier M):** the latest squash commit per named seat before the hub window. `git log --all` over all refs, `git merge-base --is-ancestor` against HEAD, subject carries the seat and row id, author==committer 5/5 (so the commit time is the lander's squash time, the `lander-wave-batching-1210.md` caveat checked, not assumed): git19 `f1bca8c` 23:58:39Z (row `t_261214194132194972`), git11 `4da38c0` 23:58:42Z (`t_2612142253556454ad`), git8 `a52699a` 23:58:47Z (`t_261214225326155868`), git4 `965de41` 23:58:51Z (`t_26121422535083905d`), git31 `7ba9043` 23:58:54Z (`t_26121423365841abfc`). Span 15 s. No commit object exists inside the hub window: `git rev-list --all --since=2026-12-15T00:01:00Z --until=2026-12-15T00:02:00Z --count` = 0, so the two stages cannot be the same commits and the land set is selected by "latest squash before the hub window", labelled an inference (a seat's earlier row could in principle carry the verdict; the counter-case is priced in Limits).
- **Wave-46 replicate (tier M land / tier B verdict):** 11 contiguous squash commits 23:28:52Z-23:29:23Z, one per wave-46 seat (git1,5,7,10,17,28,31,32,33,34,44), all ancestors of HEAD, author==committer 11/11; hub verdict window 23:31:55Z-23:32:20Z, n=11, from `studies/git31-verdict-cluster-timing-wave46b-1214.md:53-59` (2026-12-14). Used only as a replicate of the two-cluster structure; the wave-46b study is not rewritten.
- **Carrier-tip set (tier M, 2/5 readable):** the branch tip reachable for a row before its land: git8 `04b7454` 23:20:34Z (tip of `origin/burst/t_261214225326155868`) and git31 `789804a` 23:52:27Z (tip of `burst/t_26121423365841abfc`). Both are supervisor "agent left these changes uncommitted" snapshots (author==committer 2/2) and neither is an ancestor of HEAD. The other 3 rows have no branch tip in this clone (only the land squash).
- **Filed time (tier D):** row-id decode, chars 2-14 as YYMMDDHHMMSS UTC. Used only for batch composition, not for a cycle-time claim (that is git11's allocation).
- **Tier NIC:** per-row hub verdict seconds (`burst/supervisor.py:102-106` `notes_of` returns only `{by, note}` and drops the event `at`, re-read 2026-12-15); per-row land↔verdict pairing; 3/5 carrier tips; any board export (none in clone).

Derived fields: land-cluster gap = successive squash difference; span = last minus first; condensation = span/(n-1); rate = n/span; CV = pstdev/mean; posting leg = [last land -> first verdict, first land -> last verdict]; tip→verdict leg = tip -> hub window bracket. Bands are applied only where per-row times exist; the hub window gets n + span + condensation only.

## Results

### Wave-47 land cluster (tier M, measured 2026-12-15, HEAD `67b8b52`)

| Seat | Hash | Row id | Land squash (UTC) | Filed (tier D) |
|---|---|---|---|---|
| git19 | `f1bca8c` | `t_261214194132194972` | 2026-12-14T23:58:39Z | 2026-12-14T19:41:32Z |
| git11 | `4da38c0` | `t_2612142253556454ad` | 2026-12-14T23:58:42Z | 2026-12-14T22:53:55Z |
| git8 | `a52699a` | `t_261214225326155868` | 2026-12-14T23:58:47Z | 2026-12-14T22:53:26Z |
| git4 | `965de41` | `t_26121422535083905d` | 2026-12-14T23:58:51Z | 2026-12-14T22:53:50Z |
| git31 | `7ba9043` | `t_26121423365841abfc` | 2026-12-14T23:58:54Z | 2026-12-14T23:36:58Z |

Burst card: n=5, span 15 s, gaps 3, 5, 4, 3 s, median 3.5 s, mean 3.75 s, max 5 s, CV 0.221, condensation 3.75 s/commit, rate 0.333 commits/s. One cluster (<120 s). The five land squashes are 15 s wide despite the five rows being filed across 4.5 h (19:41:32Z-23:36:58Z): the land cluster is the lander's cadence, not the seats' filing order.

### Wave-47 verdict window (tier B, brief-relayed)

| Field | Value | Tier |
|---|---|---|
| n (rows) | 5 | B |
| Hub window | 2026-12-15T00:01:17Z-00:01:26Z | B |
| Span | 9 s | B |
| Condensation span/(n-1) | 2.25 s/verdict | B(derived) |
| Rate | 0.556 verdicts/s | B(derived) |
| Clusters at >120 s rule | 1 cluster, n=5, span 9 s | B+inference |
| Median / max gap, max-gap position, CV | NIC | - |

### The posting leg between the two clusters (derived, no per-row pairing)

| Wave | Land cluster | Verdict cluster | Posting leg |
|---|---|---|---:|
| wave-47 | 23:58:39-23:58:54Z (n=5, 15 s) | 00:01:17-00:01:26Z (n=5, 9 s) | **143-167 s** |
| wave-46 (replicate) | 23:28:52-23:29:23Z (n=11, 31 s) | 23:31:55-23:32:20Z (n=11, 25 s) | **152-208 s** |

For wave-47 the lower bound is last land 23:58:54Z -> first verdict 00:01:17Z = 143 s; the upper is first land 23:58:39Z -> last verdict 00:01:26Z = 167 s. Any land↔verdict pairing falls inside [143,167] s, so the bracket is exact without per-row hub seconds. The leg exceeds the 120 s break, so at the cluster rule wave-47 is **two** clusters, not one. Wave-46 reproduces the structure with the same order of magnitude (152-208 s).

### Carrier tips and the arrival spread (tier M, 2/5 readable)

| Seat | Carrier tip | Tip time | Land squash | Tip -> land (s) | Tip -> verdict (s) |
|---|---|---|---:|---:|---:|
| git8 | `04b7454` | 2026-12-14T23:20:34Z | `a52699a` 23:58:47Z | 2293 | 2443-2452 |
| git31 | `789804a` | 2026-12-14T23:52:27Z | `7ba9043` 23:58:54Z | 387 | 530-539 |

The two readable carrier tips are 1913 s (31.88 min) apart, while their land squashes are 7 s apart and their verdicts fall inside 9 s. Per-row tip→verdict spans 530-539 s (git31) versus 2443-2452 s (git8), a 4.61x spread. The tight 9 s verdict cluster therefore conceals a 31.9 min arrival spread across the rows it contains; cluster width is not a measure of seat finishing synchrony.

### Cross-wave hub condensation (dated comparators)

| Wave | n | Hub span | span/(n-1) | Source |
|---|---:|---:|---:|---|
| wave-28 | 16 | 52 s | 3.467 s/verdict | `studies/git31-verdict-cluster-timing-wave28-1214.md:68` |
| wave-30 | 7 | 20 s | 3.333 s/verdict | `studies/git17-verdict-cluster-timing-wave30-1214.md:52-56` |
| wave-39 | 4 | 8 s | 2.667 s/verdict | `studies/git31-verdict-cluster-timing-wave39-1214.md:55,112` |
| wave-46 | 11 | 25 s | 2.500 s/verdict | `studies/git31-verdict-cluster-timing-wave46b-1214.md:57` |
| wave-47 | 5 | 9 s | **2.250 s/verdict** | this file |

The five dated waves span 2.25-3.47 s/verdict, all well under the 120 s break; wave-47 is the tightest observed. In wall-clock order the series is monotonically down (3.47 → 3.33 → 2.67 → 2.50 → 2.25), but n and tier differ per wave, so this is a hypothesis for a follow-up row, not a proven trend.

### Inter-batch rhythm (tier B/M)

| Edge | Value |
|---|---:|
| wave-46 verdict end (23:32:20Z) -> wave-47 verdict start (00:01:17Z) | 1737 s (28.95 min) |
| wave-46 land end (23:29:23Z) -> wave-47 land start (23:58:39Z) | 1756 s (29.27 min) |

Both edges agree within 19 s: the two batches are ~29 min apart whether read on the land clock or the verdict clock. Other rows landed between the two batches, so 29 min is the gap between these two measured batches, not an empty interval.

## Findings

F1. **Wave-47 is one verdict cluster of 5 in 9 s, at 2.25 s/verdict.** The hub window 00:01:17-26Z is well under the 120 s break, so at the cluster rule it is a single cluster. Per-row hub seconds, median/max gap and CV are NIC; only n, span and the derived cadence are stateable (tier B).

F2. **The verdict cluster is the second of two clusters, separated by a 143-167 s posting leg.** The five land squashes on main run 23:58:39-54Z (n=5, 15 s, gaps 3-5 s, median 3.5 s, CV 0.221); the five hub verdicts run 00:01:17-26Z (9 s). The leg is [143,167] s for any pairing, above the 120 s break, so wave-47 is two clusters. This is the first wave where both stages are measurable in-clone and resolves the wave-46b read: the "hub/git divergence" there was a posting leg, not a missing git clock.

F3. **The two-cluster structure replicates on wave-46.** Its land squashes are 23:28:52-29:23Z (n=11, 31 s, gaps median 3.0 s, max 7 s, CV 0.466) and its verdicts 23:31:55-32:20Z (n=11, 25 s), a 152-208 s leg. The ~2.5-3.5 min land→verdict leg is therefore a stable property of the batch, not a wave-47 quirk; it also sits inside the wave-39 [158,174] s and wave-33 126-142 s commit→LANDED brackets already in the tree.

F4. **A tight verdict cluster does not mean the seats finished together.** The two readable carrier tips are 1913 s (31.88 min) apart while their land squashes are 7 s apart and their verdicts 9 s wide; tip→verdict is 530-539 s for git31 versus 2443-2452 s for git8 (4.61x). The 9 s cluster is manufactured by the lander's posting loop, not by synchronized seat completion. Carrier tips for git4, git11 and git19 are NIC (3/5), so the full spread is a lower bound.

F5. **Hub cadence: 2.25-3.47 s/verdict across five dated waves; wave-47 is the tightest.** The wall-clock series falls monotonically (3.47 → 3.33 → 2.67 → 2.50 → 2.25), but with different n and tiers per wave this is a hypothesis, not a trend. A follow-up row should hold n and tier fixed before claiming improvement.

F6. **Batch rhythm is ~29 min on both clocks.** wave-46→wave-47 is 1737 s on the verdict clock and 1756 s on the land clock (19 s apart). The two clocks agree on inter-batch spacing even though they disagree by ~150 s on the within-batch posting leg.

F7. **Carrier-tip readability is 2/5 here versus 4/4 on wave-39.** This is a clone/refs limit, not a wave property: only two burst branches for wave-47 rows survive. Any per-row tip→land claim is bounded to those two rows.

## Ranked recipe: verdict-cluster timing rule for two-stage waves

Weights: evidence strength 0.40, measurability 0.25, cost 0.20, misreading risk (5 = safest) 0.15. Scores 1-5.

| Rank | Rule | Evidence | Meas. | Cost | Risk | Weighted |
|---|---|---|---|---|---|---:|
| 1 (WINNER) | **Read a wave as two clusters: land squashes, then hub verdicts, with the leg between.** Search the git log at least 4 min before the hub window, not only inside it. Deciding numbers: wave-47 land 23:58:39-54Z (n=5, 15 s) -> verdict 00:01:17-26Z (n=5, 9 s), leg [143,167] s; wave-46 land 23:28:52-29:23Z (n=11, 31 s) -> verdict 23:31:55-32:20Z (n=11, 25 s), leg [152,208] s (measured 2026-12-15). | 5 | 5 | 5 | 4 | **4.85** |
| 2 | **Quote the verdict cluster as n + span + span/(n-1) only when per-row hub seconds are NIC.** Deciding numbers: wave-47 5 verdicts in 9 s = 2.25 s/verdict; median/max gap and CV NIC because `notes_of` drops the event `at`. | 4 | 5 | 5 | 4 | **4.45** |
| 3 | **Never infer seat synchrony from a tight verdict cluster; report the carrier-tip spread where readable.** Deciding numbers: 31.88 min tip spread vs 9 s verdict span; tip→verdict 4.61x between git8 and git31 (2/5 readable, 2026-12-15). | 5 | 3 | 4 | 5 | **4.30** |
| 4 (REJECTED) | **Treat the git clock as quiet because no commit sits inside the hub window.** Refuted: both waves carry a land cluster 143-208 s before the hub window; the empty window is the posting leg, not an absent land. | 1 | 5 | 5 | 2 | **2.95** |
| 5 (REJECTED) | **Publish per-row hub gaps or a land↔verdict pairing.** Refuted: per-row hub seconds NIC, so only the [143,167] s bracket is exact. | 1 | 1 | 5 | 1 | **1.80** |

Winner: rule 1. It is the only rule that reads both measurable stages and names the leg between them; rules 2-3 are its reporting companions. Measurable check for a follow-up row: on the next wave, search `git log --all` from 5 min before the hub window to 1 min after, form land clusters at the 120 s rule, and re-check the leg bracket against [126,208] s observed across waves 33/39/46/47; if a wave shows a leg >208 s, re-price rule 1.

## Limits / unscanned scope

- **Per-row hub verdict seconds are NIC.** `burst/supervisor.py:102-106` `notes_of` returns only `{by, note}` and drops the event `at`; no board export is in this clone. Median/max gap, max-gap position, CV and per-row hub order are unscanned; only n, span and derived cadence are stated.
- **Per-row land↔verdict pairing is NIC.** The [143,167] s and [152,208] s legs are exact brackets for any pairing, not per-row values. A row could pair across the bracket; the bound still holds.
- **Land-set selection is an inference.** "Latest squash per named seat before the hub window" is not named by the brief. If git8's earlier study row `8a01380` (23:44:47Z, `t_26121422535231092f`) is the verdict carrier instead of `a52699a`, the git8 land leg widens to ~899-909 s, an outlier vs the 126-208 s band, so the latest-squash read is preferred but not proven. The other four seats have a single candidate each.
- **Carrier tips are 2/5.** git4, git11 and git19 have no branch tip in this clone; their tip→land legs are unscanned, so the 31.88 min spread is a lower bound.
- **Wave-46 land mapping is inferential.** The 11 commits 23:28:52-29:23Z are one per wave-46 seat and 152-208 s before its hub window, but the brief does not pair rows to commits; the replicate is structural, not per-row.
- **Single day, two batches.** Wave-47 is one 5-row batch and wave-46 one 11-row replicate; the cross-wave condensation series mixes tiers (git per-row on 28/39, hub aggregate on 30/46/47) and n, so the monotone trend is a hypothesis.
- **External lander unscanned.** The burst lander implementation is not in this repo; queue citations describe the in-repo pass only.
- **Delivery form:** this file is the only change; the pre-existing harness `opencode.json` edit is restored before commit and is never staged.

## Sources (dated; reference date 2026-12-15)

Age classes per `tools/study_freshness_check.py` (60-day tool/data class, 2-year method class): tool rows within 60 days of 2026-12-15; method rows within 2 years; proven math flagged and excluded from the count.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | Brief of row `t_261215000738f1d130` (SL-GOAL fill5 cycle464, allocation git31 verdict-cluster-timing-wave47): 5 rows landed git at 2026-12-15T00:01:17-26Z, seats git4,8,11,19,31, proofs PASS; probe claimed22/todo25/blocked15; scoped landed >=1897 (5 new since 23:48:41Z) | 2026-12-15 | tool (board relay) | Batch definition, hub window, n, proofs |
| S2 | `git log --all` + `git merge-base --is-ancestor` at HEAD `67b8b52` (2026-12-15T00:08:21Z), measured 2026-12-15: wave-47 land squashes `f1bca8c` 23:58:39Z, `4da38c0` 23:58:42Z, `a52699a` 23:58:47Z, `965de41` 23:58:51Z, `7ba9043` 23:58:54Z; ancestors of HEAD 5/5; author==committer 5/5 | 2026-12-15 | tool (git measurement) | Land cluster rows, gaps, span, CV, condensation |
| S3 | `git rev-list --all --since=2026-12-15T00:01:00Z --until=2026-12-15T00:02:00Z --count` = 0, measured 2026-12-15 | 2026-12-15 | tool (git measurement) | No commit in the hub verdict window; two-stage separation |
| S4 | `git log --all --since=2026-12-14T23:28:00Z --until=2026-12-14T23:32:30Z`, measured 2026-12-15: 11 contiguous land squashes 23:28:52-29:23Z, one per wave-46 seat, ancestors of HEAD 11/11, author==committer 11/11 | 2026-12-15 | tool (git measurement) | Wave-46 land cluster replicate |
| S5 | `git log --all --grep=<row>` + branch tips: `04b7454` git8 2026-12-14T23:20:34Z, `789804a` git31 2026-12-14T23:52:27Z, measured 2026-12-15 | 2026-12-15 | tool (git measurement) | Carrier-tip spread 2/5, tip→land legs |
| S6 | `studies/git31-verdict-cluster-timing-wave46b-1214.md:53-59` (wave-46 hub window 23:31:55-32:20Z, n=11, span 25 s; per-row NIC), 2026-12-14 | 2026-12-14 | method | Wave-46 verdict window, prior read corrected |
| S7 | `studies/git31-verdict-cluster-timing-wave39-1214.md:55,112` (wave-39 4 landings, git 21:43:50-58Z, hub 21:46:36-44Z, span 8 s, gaps 3/2/3, 2.667 s/row), 2026-12-14 | 2026-12-14 | method | Cross-wave condensation, per-row gap comparator |
| S8 | `studies/git31-verdict-cluster-timing-wave28-1214.md:68` (wave-28 16 landings, 52 s, gaps measurable, 3.467 s/row), 2026-12-14 | 2026-12-14 | method | Cross-wave condensation, per-row gap comparator |
| S9 | `studies/git17-verdict-cluster-timing-wave30-1214.md:52-56` (wave-30 n=7, hub 19:01:43-19:02:03Z, span 20 s, per-row NIC), 2026-12-14 | 2026-12-14 | method | Cross-wave condensation, NIC comparator |
| S10 | `studies/git36-fix-to-landed-wave39-1214.md:103-104,201-203` (carrier→merge 157-468 s median 197 s; merge→hub 165-166 s, bracket 158-174 s), 2026-12-14 | 2026-12-14 | method | Posting-leg comparator [158,174] s |
| S11 | `studies/git33-fix-landed-recovery-wave33-1214.md:81,137-138` (commit→LANDED bracket 126-142 s, midpoint median 134 s, n=4), 2026-12-14 | 2026-12-14 | method | Posting-leg comparator [126,142] s |
| S12 | `studies/lander-wave-batching-1210.md:104-108,164` (cluster = maximal run gaps <=120 s; break rule >120 s; squash caveat), 2026-12-11 | 2026-12-11 | method | Cluster bands, author==committer caveat |
| S13 | `superleader/ready_note.py:96-103` (READY/LANDED/FIX kinds) and `burst/supervisor.py:102-106` (`notes_of` drops event `at`), read 2026-12-15 | 2026-12-15 | tool (code) | Verdict vocabulary; why per-row hub seconds are NIC |
| S14 | `tools/study_freshness_check.py` (60-day tool / 2-year method classes; CLI; `tools/test_study_door.py` absent, `ls tools/` this run), read 2026-12-15 | 2026-12-15 | tool | Dated-source discipline, form note |

Dated tally: S1-S14 = 14 dated sources, 2026-12-11 to 2026-12-15, all inside the 60-day tool class and 2-year method class at reference date 2026-12-15. Proven math flagged and excluded from the count: medians/means of gap lists; CV = population standard deviation / mean; condensation = span/(n-1); rate = n/span; posting-leg bracket arithmetic; tip→verdict arithmetic; the 4.61x ratio; and percentage conversions.

## CHECK

Brief CHECK: `test -f studies/git31-verdict-cluster-timing-wave47-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git31-verdict-cluster-timing-wave47-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git31-verdict-cluster-timing-wave47-1214.md --today 2026-12-15` (expect exit 0, no STALE line).

Suite: `python3 -m pytest -q` in this worktree, measured by the checker sub-agent — pass count carried on this row's RESULT line.

Scope: this row's committed diff is only `studies/git31-verdict-cluster-timing-wave47-1214.md`; the pre-existing harness `opencode.json` modification is restored before commit and is never staged.

## FILES

studies/git31-verdict-cluster-timing-wave47-1214.md (new, only changed file)

---

*Study conducted 2026-12-15, reference date 2026-12-15.*
