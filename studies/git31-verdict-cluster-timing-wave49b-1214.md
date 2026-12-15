# git31 verdict-cluster-timing-wave49b 1214: verdict cluster timing inside the wave-49 second cohort (hub 2026-12-15T00:31:16-43Z, 13 landings, 27 s)

Study date: 2026-12-15

Slug: `git31-verdict-cluster-timing-wave49b-1214` · Seat: git31 · This row: `t_261215003734384648` (SL-GOAL fill13 cycle467; allocation git31 verdict-cluster-timing-wave49b; filed 2026-12-15T00:37:34Z, tier D) · Scope: the 13 rows that emptied 13 seats when they landed git at 2026-12-15T00:31:16-43Z hub (git1, git8, git11, git12, git13, git14, git15, git16, git17, git18, git19, git20, git31; proofs PASS) — in git31's second-cohort read (git17's wave-49 first-cohort read is in flight in the same fill and is cited, not duplicated) how the verdicts cluster in time: how many clusters, their spans and cadence, the land-squash cluster that precedes them, the posting leg between the two, whether the tight cluster proves the seats finished together, the inter-batch rhythm against wave-47, and which clocks are measurable here versus NIC. Deliverable: this file only — question, method (row sets + time fields, bands), results table (n + medians/rates), ranked recipe with deciding numbers, limits/unscanned scope, >=5 dated citations.

FILES: studies/git31-verdict-cluster-timing-wave49b-1214.md (new; this file only)

Stand-down (measured 2026-12-15 before this write): `studies/git31-verdict-cluster-timing-wave49b-1214.md` absent; exact-slug search over `studies/` and `tests/` returns no `git31-verdict-cluster-timing-wave49b` file and no `studies/*wave49*` file exists in this clone. The pre-existing harness `opencode.json` modification (present before this row's first edit) is outside this brief, is restored before commit, and is never staged.

## STUDY note (FIRST-GO, written before the first body line)

- **ASKS:** One new file answering, with dated evidence and a ranked rule: inside the wave-49 second cohort (13 landings that emptied seats git1,8,11,12,13,14,15,16,17,18,19,20,31 at hub 2026-12-15T00:31:16-43Z, proofs PASS), how are the verdicts clustered in time — how many clusters, spans, cadence, the land cluster before them, the leg between, whether the tight cluster proves seats finished together, the inter-batch rhythm, and which clocks are measurable versus NIC? Deliverable: this file only — question, method (row sets + time fields, bands), results table (n + medians/rates), ranked recipe with deciding numbers, limits/unscanned scope, >=5 dated citations.
- **BEST:** Extend, do not rebuild. The cluster rule (maximal run, gaps <=120 s) and the two-clocks discipline are owned by `studies/lander-wave-batching-1210.md:104-108,164` (2026-12-11); the two-cluster read (land squashes, then hub verdicts, with the leg between) was established on wave-47 (`studies/git31-verdict-cluster-timing-wave47-1214.md:109,127`, 2026-12-15: land 23:58:39-54Z n=5, verdict 00:01:17-26Z, leg [143,167] s) and replicate-checked on wave-46 there (leg [152,208] s). Gap owned here: wave-49 is the first wave with n=13 where **both** stages are measurable in-clone at that size and the land set matches the brief's emptied-seat set 1-to-1 on HEAD; this second-cohort read prices the wave-49 leg, cadence and rhythm gap-only against git17's in-flight first-cohort wave-49 read (same fill13 cycle467, per the brief), which is cited, not duplicated. Wave-47 and wave-46 are re-measured here only as replicates.
- **DATA:** Measured 2026-12-15 in this worktree at HEAD `9f8ddf0` (git11 claimed-to-land-cycle-time-wave47 squash, 2026-12-15T00:29:08Z). Tier M: `git log HEAD` contiguous chain — 13 squash commits 00:28:39-00:29:08Z, one per brief-named seat (git31 `49b5c05` 00:28:39Z, git1 `1c0e005` 00:28:40Z, git15 `c860111` 00:28:42Z, git8 `0238d4d` 00:28:44Z, git13 `25462c9` 00:28:47Z, git17 `539a19d` 00:28:50Z, git18 `fd426d9` 00:28:52Z, git16 `0602af3` 00:28:54Z, git14 `077e89b` 00:28:55Z, git19 `03b1ba0` 00:28:57Z, git12 `9dbed18` 00:29:00Z, git20 `a765c03` 00:29:02Z, git11 `9f8ddf0` 00:29:08Z), all ancestors of HEAD by construction, author==committer name and timestamp 13/13, row id in the subject 13/13. No commit object exists in the hub window: `git rev-list --all --since=2026-12-15T00:31:16Z --until=2026-12-15T00:31:43Z --count` = 0. Tier B: hub window and n from this brief. Tier M carrier tips: no `burst/<rowid>` or `origin/burst/<rowid>` ref verifies for any of the 13 rows (0/13 readable). Tier D: row-id filing decode (chars 2-14 as YYMMDDHHMMSS UTC). Tier NIC: per-row hub seconds, per-row land↔verdict pairing, and 13/13 carrier tips.
- **PLAN:** (1) stand-down above; (2) fix the wave-49 land set as the contiguous HEAD chain and prove no commit in the hub window; (3) tabulate land cluster rows (seat, hash, row id, time) and burst stats; (4) compute the hub verdict window stats and the posting-leg bracket; (5) replicate the two-cluster read against waves 46/47; (6) check carrier-tip readability for all 13 rows; (7) inter-batch rhythm wave-47→wave-49 and the cross-wave condensation series; (8) ranked recipe with deciding numbers; (9) brief CHECK + freshness + full suite via the checker; (10) commit only this file by explicit path.
- **DONE-10/10:** file exists non-empty; brief CHECK dated-count >= 5; question / method (row sets + time fields + bands) / results table (n + medians/rates) / ranked recipe with deciding numbers / limits + unscanned scope all present with named seats and measured timestamps; `git status` shows only this study file; full suite green with pass count on the RESULT line.

Note on form: the kit preamble names `tools/test_study_door.py` as the FIRST-GO check; that path does not exist in this clone (measured 2026-12-15: `tools/` holds only `study_freshness_check.py`), so per in-tree precedent the embedded STUDY note plus the brief CHECK and `tools/study_freshness_check.py` are the operative checks; no door pass is claimed.

## Question

For the thirteen rows the brief lists as landed git in the wave-49 window (hub 2026-12-15T00:31:16-43Z; seats git1, git8, git11, git12, git13, git14, git15, git16, git17, git18, git19, git20, git31; proofs PASS) — how are those verdicts clustered in time in this second-cohort read: one cluster or several, how wide, how fast per verdict, what precedes and follows them, what leg separates the land from the verdict, does the tight cluster prove the thirteen seats finished together, and what rhythm separates wave-49 from wave-47? A "verdict" here is the kit's own note vocabulary — READY/FIX at the gate, LANDED at the hub (`superleader/ready_note.py:96-103`, read 2026-12-15). The hub LANDED window is relayed (tier B); the git clock carries the land-squash commits (tier M), so wave-49 is read as two stages, exactly as waves 46/47 were. Wave-49 is the second-cohort ("b") read of this event; git17's wave-49 first-cohort read is in flight in the same fill cycle467 and is cited, not duplicated (brief allocation, tier B). All times UTC.

Bands, fixed before results (2026-12-15): cluster = maximal run whose successive gaps are all <=120 s (the `studies/lander-wave-batching-1210.md:104-108,164` rule, 2026-12-11); big cluster = n>=3; land cluster = maximal run of land-squash commits on HEAD with gaps <=120 s; verdict cluster = the hub LANDED window; posting leg = last land -> first verdict (lower bound) and first land -> last verdict (upper bound), because per-row pairing is NIC; condensation = span/(n-1) seconds per item; rate = n/span; CV = population standard deviation / mean of the gap list (land cluster only, where per-row times exist); inter-batch idle = previous verdict end -> this verdict start.

## Method

Row sets and clocks, never conflated (all UTC; tier M = measured in-clone git, tier B = brief/hub relayed, tier D = row-id decode, tier NIC = not in clone):

- **Wave-49 verdict window (tier B):** hub 2026-12-15T00:31:16Z-00:31:43Z, n=13, seats git1, git8, git11, git12, git13, git14, git15, git16, git17, git18, git19, git20, git31, proofs PASS. Span 27 s. Per-row hub second and per-row hub order are NIC.
- **Wave-49 land set (tier M):** the 13 contiguous squash commits at the tip of HEAD, 00:28:39Z-00:29:08Z. Verified in-clone 2026-12-15: `git log HEAD` shows them as an unbroken first-parent chain (previous HEAD commit `6a29207` at 00:13:48Z, a 891 s gap before the cluster), one commit per brief-named seat, subject carrying seat and row id 13/13, author==committer (name and timestamp) 13/13, so the commit time is the lander's squash time (the `lander-wave-batching-1210.md` caveat checked, not assumed). The seat set matches the brief's emptied-seat set 1-to-1, so unlike wave-47 this land set needs no "latest before window" inference: no other HEAD commit sits between the first and last of the 13. No commit object exists inside the hub window on any ref: `git rev-list --all --since=2026-12-15T00:31:16Z --until=2026-12-15T00:31:43Z --count` = 0, so the two stages cannot be the same commits.
- **Excluded same-window refs (tier M, not in the land set):** non-HEAD commits on other refs at 00:28:44Z (git30 `628ccf4`), 00:29:16Z (git23 `3721a00`), 00:29:27Z (git22 `e6018bf`) and 00:31:54Z (git29 `62bd8ef`) exist in this clone; their seats are not in the brief's wave-49 set and they are not HEAD ancestors, so they are excluded from the land cluster. They are priced in Limits, not silently merged.
- **Wave-47 replicate (tier M land / tier B verdict):** land squashes 2026-12-14T23:58:39-54Z (n=5, 15 s) and hub verdicts 2026-12-15T00:01:17-26Z (n=5, 9 s), leg [143,167] s, from `studies/git31-verdict-cluster-timing-wave47-1214.md:52,70-73` (2026-12-15). Used only as the previous measured batch and the two-cluster replicate; its study is not rewritten.
- **Carrier-tip set (tier M, 0/13 readable):** for each of the 13 row ids, `git rev-parse --verify` on both `burst/<rowid>` and `origin/burst/<rowid>` fails (measured 2026-12-15). No carrier tip is reachable in this clone for any wave-49 row, so no tip→land or tip spread exists here.
- **Filed time (tier D):** row-id decode, chars 2-14 as YYMMDDHHMMSS UTC, for the 13 land rows and for this row (`t_261215003734384648` -> 2026-12-15T00:37:34Z). Used only for batch composition, not for a cycle-time claim (that is git11/git12's allocation).
- **Tier NIC:** per-row hub verdict seconds (`burst/supervisor.py:102-106` `notes_of` returns only `{by, note}` and drops the event `at`, re-read 2026-12-15); per-row land↔verdict pairing; 13/13 carrier tips; any board export (none in clone).

Derived fields: land-cluster gap = successive squash difference; span = last minus first; condensation = span/(n-1); rate = n/span; CV = pstdev/mean; posting leg = [last land -> first verdict, first land -> last verdict]. Bands are applied only where per-row times exist; the hub window gets n + span + condensation only.

## Results

### Wave-49 land cluster (tier M, measured 2026-12-15, HEAD `9f8ddf0`)

| Seat | Hash | Row id | Land squash (UTC) | Filed (tier D) |
|---|---|---|---|---|
| git31 | `49b5c05` | `t_261215000738f1d130` | 2026-12-15T00:28:39Z | 2026-12-15T00:07:38Z |
| git1 | `1c0e005` | `t_261215000822106624` | 2026-12-15T00:28:40Z | 2026-12-15T00:08:22Z |
| git15 | `c860111` | `t_2612142327095ec8a2` | 2026-12-15T00:28:42Z | 2026-12-14T23:27:09Z |
| git8 | `0238d4d` | `t_2612150007331cb6c9` | 2026-12-15T00:28:44Z | 2026-12-15T00:07:33Z |
| git13 | `25462c9` | `t_2612142327065fc6da` | 2026-12-15T00:28:47Z | 2026-12-14T23:27:06Z |
| git17 | `539a19d` | `t_261214233655ec6815` | 2026-12-15T00:28:50Z | 2026-12-14T23:36:55Z |
| git18 | `fd426d9` | `t_2612142253567dea26` | 2026-12-15T00:28:52Z | 2026-12-14T22:53:56Z |
| git16 | `0602af3` | `t_261214232711e51207` | 2026-12-15T00:28:54Z | 2026-12-14T23:27:11Z |
| git14 | `077e89b` | `t_2612142327087f052b` | 2026-12-15T00:28:55Z | 2026-12-14T23:27:08Z |
| git19 | `03b1ba0` | `t_261215000737ad46b6` | 2026-12-15T00:28:57Z | 2026-12-15T00:07:37Z |
| git12 | `9dbed18` | `t_26121423270418cd67` | 2026-12-15T00:29:00Z | 2026-12-14T23:27:04Z |
| git20 | `a765c03` | `t_2612142253582cc638` | 2026-12-15T00:29:02Z | 2026-12-14T22:53:58Z |
| git11 | `9f8ddf0` | `t_2612150007351f4250` | 2026-12-15T00:29:08Z | 2026-12-15T00:07:35Z |

Burst card: n=13, span 29 s, gaps 1, 2, 2, 3, 3, 2, 2, 1, 2, 3, 2, 6 s, median 2.0 s, mean 2.417 s, max 6 s (the tail gap, git20->git11, position 11/11 = 1.0), CV 0.520, condensation 2.417 s/commit, rate 0.448 commits/s. One cluster (<120 s). The thirteen land squashes are 29 s wide despite the thirteen rows being filed across 4466 s (74.43 min, 2026-12-14T22:53:56Z git18 to 2026-12-15T00:08:22Z git1): the land cluster is the lander's cadence, not the seats' filing order. The previous HEAD commit sits 891 s before the cluster start, so on HEAD the cluster is isolated by the >120 s break on the left and is the tip on the right.

### Wave-49 verdict window (tier B, brief-relayed)

| Field | Value | Tier |
|---|---|---|
| n (rows) | 13 | B |
| Hub window | 2026-12-15T00:31:16Z-00:31:43Z | B |
| Span | 27 s | B |
| Condensation span/(n-1) | 2.25 s/verdict | B(derived) |
| Rate | 0.481 verdicts/s | B(derived) |
| Clusters at >120 s rule | 1 cluster, n=13, span 27 s | B+inference |
| Median / max gap, max-gap position, CV | NIC | - |

### The posting leg between the two clusters (derived, no per-row pairing)

| Wave | Land cluster | Verdict cluster | Posting leg |
|---|---|---|---:|
| wave-49 (this file) | 00:28:39-00:29:08Z (n=13, 29 s) | 00:31:16-00:31:43Z (n=13, 27 s) | **128-184 s** |
| wave-47 | 23:58:39-23:58:54Z (n=5, 15 s) | 00:01:17-00:01:26Z (n=5, 9 s) | **143-167 s** |
| wave-46 (replicate) | 23:28:52-23:29:23Z (n=11, 31 s) | 23:31:55-23:32:20Z (n=11, 25 s) | **152-208 s** |

For wave-49 the lower bound is last land 00:29:08Z -> first verdict 00:31:16Z = 128 s; the upper is first land 00:28:39Z -> last verdict 00:31:43Z = 184 s. Any land↔verdict pairing falls inside [128,184] s, so the bracket is exact without per-row hub seconds. The leg exceeds the 120 s break, so at the cluster rule wave-49 is **two** clusters, not one — the third consecutive wave (46, 47, 49) showing the same two-stage structure, all inside the previously observed union [126,208] s (wave-33 [126,142] s and wave-39 [158,174] s comparators in `studies/git31-verdict-cluster-timing-wave47-1214.md:161-162`, 2026-12-15).

### Carrier tips (tier M, 0/13 readable)

| Field | Value |
|---|---|
| Rows with a verifiable `burst/<rowid>` or `origin/burst/<rowid>` tip | 0/13 |
| Tip spread, tip→land, tip→verdict | NIC (no tip reachable) |

Wave-49 is worse than wave-47 (2/5 readable) and wave-39 (4/4 readable) on this leg: not one carrier tip survives in this clone for the thirteen rows. The arrival spread that wave-47 priced at 31.88 min from its two readable tips is entirely unscanned here, so nothing in the 27 s verdict cluster (or the 29 s land cluster) can be read as seat finishing synchrony for wave-49 — the synchrony question is NIC, not answered.

### Cross-wave hub condensation (dated comparators)

| Wave | n | Hub span | span/(n-1) | Source |
|---|---:|---:|---:|---|
| wave-28 | 16 | 52 s | 3.467 s/verdict | `studies/git31-verdict-cluster-timing-wave28-1214.md:68` |
| wave-30 | 7 | 20 s | 3.333 s/verdict | `studies/git17-verdict-cluster-timing-wave30-1214.md:52-56` |
| wave-39 | 4 | 8 s | 2.667 s/verdict | `studies/git31-verdict-cluster-timing-wave39-1214.md:55,112` |
| wave-46 | 11 | 25 s | 2.500 s/verdict | `studies/git31-verdict-cluster-timing-wave46b-1214.md:57` |
| wave-47 | 5 | 9 s | 2.250 s/verdict | `studies/git31-verdict-cluster-timing-wave47-1214.md:61` |
| wave-49 | 13 | 27 s | **2.250 s/verdict** | this file |

The six dated waves span 2.25-3.47 s/verdict, all well under the 120 s break; wave-49 ties wave-47 as the tightest observed instead of tightening further. In wall-clock order the series is now flat at the bottom (3.47 → 3.33 → 2.67 → 2.50 → 2.25 → 2.25), but n and tier differ per wave, so "condensation has plateaued at 2.25 s/verdict" is a hypothesis for a follow-up row, not a proven floor.

### Inter-batch rhythm (tier B/M)

| Edge | Value |
|---|---:|
| wave-47 verdict end (00:01:26Z) -> wave-49 verdict start (00:31:16Z) | 1790 s (29.83 min) |
| wave-47 land end (23:58:54Z) -> wave-49 land start (00:28:39Z) | 1785 s (29.75 min) |

Both edges agree within 5 s: the two batches are ~29.8 min apart whether read on the land clock or the verdict clock, reproducing the ~29 min rhythm measured wave-46→wave-47 (1737 s verdict / 1756 s land, `studies/git31-verdict-cluster-timing-wave47-1214.md:100-101`, 2026-12-15) within 53 s. Other rows landed between the two batches (e.g. HEAD commit `6a29207` at 00:13:48Z), so 29.8 min is the gap between these two measured batches, not an empty interval, and no wave-48 study exists in this clone to claim adjacency in the global wave numbering.

## Findings

F1. **Wave-49 is one verdict cluster of 13 in 27 s, at 2.25 s/verdict.** The hub window 00:31:16-43Z is well under the 120 s break, so at the cluster rule it is a single cluster. Per-row hub seconds, median/max gap and CV are NIC; only n, span and the derived cadence are stateable (tier B).

F2. **The verdict cluster is the second of two clusters, separated by a 128-184 s posting leg — the third consecutive wave showing this.** The thirteen land squashes on HEAD run 00:28:39-29:08Z (n=13, 29 s, gaps 1-6 s, median 2.0 s, CV 0.520, max gap at the tail); the thirteen hub verdicts run 00:31:16-43Z (27 s). The leg is [128,184] s for any pairing, above the 120 s break, so wave-49 is two clusters. Waves 46 ([152,208] s), 47 ([143,167] s) and 49 ([128,184] s) all sit inside the union [126,208] s already observed on waves 33/39, so the leg is a stable batch property, re-priced here at n=13.

F3. **Wave-49's land set is the cleanest yet: 1-to-1 seat match with no selection inference.** The 13 HEAD-tip squashes carry exactly the brief's 13 emptied seats and row ids, author==committer 13/13, contiguous on first-parent with an 891 s gap to the previous HEAD commit. Wave-47 needed a "latest squash per seat" inference; wave-49 does not. The only remaining inference is per-row land↔verdict pairing (NIC).

F4. **No synchrony reading is possible for wave-49: carrier tips are 0/13 readable.** Unlike wave-47 (2/5 tips, 31.88 min spread hidden inside a 9 s verdict cluster), wave-49 has no reachable tip for any row, so the arrival spread is NIC in full. The 27 s verdict cluster and 29 s land cluster are the lander's cadence (29 s of squashes for rows filed across 74.43 min), not evidence the thirteen seats finished together.

F5. **Hub cadence ties the tightest observed instead of improving: 2.25 s/verdict at n=13.** Wave-49 (13 in 27 s) matches wave-47's 2.25 s/verdict and the series 3.47 → 3.33 → 2.67 → 2.50 → 2.25 → 2.25 is flat at the bottom. With different n and tiers per wave this is a plateau hypothesis, not a proven floor; a follow-up row should hold n and tier fixed before claiming either improvement or a floor.

F6. **Batch rhythm holds at ~29.8 min on both clocks, agreeing within 5 s.** wave-47→wave-49 is 1790 s on the verdict clock and 1785 s on the land clock, against 1737/1756 s for wave-46→wave-47. The two clocks agree on inter-batch spacing even though they disagree by ~128-184 s on the within-batch posting leg. This row itself filed 2026-12-15T00:37:34Z (tier D), 351 s after the wave-49 hub window end — a post-wave-49 refill, not a wave-49 landing, excluded from the n=13.

F7. **Land-cluster shape differs from wave-47 mainly in the tail.** Wave-49 gaps run 1-6 s with median 2.0 s but CV 0.520 (wave-47: 3-5 s, median 3.5 s, CV 0.221), driven by the single 6 s tail gap (git20 `a765c03` 00:29:02Z -> git11 `9f8ddf0` 00:29:08Z, position 1.0). Excluding that one gap the mean of the remaining 11 gaps would be 2.09 s; no sub-batch split is claimed, since even the max gap is far below the 120 s break.

## Ranked recipe: verdict-cluster timing rule for two-stage waves (wave-49b read)

Weights: evidence strength 0.40, measurability 0.25, cost 0.20, misreading risk (5 = safest) 0.15. Scores 1-5.

| Rank | Rule | Evidence | Meas. | Cost | Risk | Weighted |
|---|---|---|---|---|---|---:|
| 1 (WINNER) | **Read a wave as two clusters: land squashes, then hub verdicts, with the leg between.** Search the git log at least 4 min before the hub window, not only inside it; on HEAD, take the contiguous tip chain whose seats match the brief. Deciding numbers: wave-49 land 00:28:39-29:08Z (n=13, 29 s) -> verdict 00:31:16-43Z (n=13, 27 s), leg [128,184] s, replicating wave-47 [143,167] s and wave-46 [152,208] s (measured 2026-12-15). | 5 | 5 | 5 | 4 | **4.85** |
| 2 | **Quote the verdict cluster as n + span + span/(n-1) only when per-row hub seconds are NIC.** Deciding numbers: wave-49 13 verdicts in 27 s = 2.25 s/verdict; median/max gap and CV NIC because `notes_of` drops the event `at`. | 4 | 5 | 5 | 4 | **4.45** |
| 3 | **Check carrier-tip readability before any synchrony claim; report 0/N readable as NIC, never as synchrony.** Deciding numbers: wave-49 tips 0/13 readable vs wave-47 2/5 (31.88 min hidden spread) and wave-39 4/4 (2026-12-15). | 5 | 3 | 4 | 5 | **4.30** |
| 4 (REJECTED) | **Treat the git clock as quiet because no commit sits inside the hub window.** Refuted: all three waves carry a land cluster 128-208 s before the hub window; the empty window is the posting leg, not an absent land. | 1 | 5 | 5 | 2 | **2.95** |
| 5 (REJECTED) | **Publish per-row hub gaps or a land↔verdict pairing.** Refuted: per-row hub seconds NIC, so only the [128,184] s bracket is exact. | 1 | 1 | 5 | 1 | **1.80** |

Winner: rule 1. It is the only rule that reads both measurable stages and names the leg between them; rules 2-3 are its reporting companions. Measurable check for a follow-up row: on the next wave, search `git log HEAD` from 5 min before the hub window to 1 min after, form land clusters at the 120 s rule from the contiguous tip chain, and re-check the leg bracket against [126,208] s observed across waves 33/39/46/47/49; if a wave shows a leg >208 s, re-price rule 1. Separately, hold n and tier fixed to test whether 2.25 s/verdict is a floor (F5).

## Limits / unscanned scope

- **Per-row hub verdict seconds are NIC.** `burst/supervisor.py:102-106` `notes_of` returns only `{by, note}` and drops the event `at`; no board export is in this clone. Median/max gap, max-gap position, CV and per-row hub order are unscanned; only n, span and derived cadence are stated.
- **Per-row land↔verdict pairing is NIC.** The [128,184] s leg is an exact bracket for any pairing, not per-row values. A row could pair across the bracket; the bound still holds.
- **Carrier tips are 0/13.** No `burst/<rowid>` or `origin/burst/<rowid>` ref verifies for any wave-49 row in this clone; tip spread and tip→land/tip→verdict legs are unscanned in full, so seat synchrony is NIC (F4).
- **Same-window non-HEAD refs excluded, not merged.** Commits `628ccf4` (git30, 00:28:44Z), `3721a00` (git23, 00:29:16Z), `e6018bf` (git22, 00:29:27Z) and `62bd8ef` (git29, 00:31:54Z) sit inside/around the land window and the leg on other refs; their seats are not in the brief's wave-49 set and they are not HEAD ancestors. Their hub relationship is unscanned; including them would widen the land span and is not claimed either way.
- **Wave-48 is unscanned.** No wave-48 study exists in this clone (glob measured 2026-12-15), so wave-47→wave-49 rhythm is the gap between two measured batches, not a claim of global adjacency. Other rows landed between them (e.g. `6a29207` at 00:13:48Z on HEAD).
- **Git17's wave-49 first-cohort read is in flight, not landed.** Per the brief it is a sibling allocation in fill13 cycle467 (tier B); this second-cohort file is gap-only against it and does not recompute its first-cohort angles. If git17's read lands with different row-set facts, this file's tier-B window is the brief's, not git17's.
- **Cross-wave condensation mixes tiers and n.** Waves 28/39 carry per-row git gaps, waves 30/46/47/49 carry hub aggregates only, and n ranges 4-16; the flat 2.25 s/verdict bottom (F5) is a hypothesis, not a trend or a floor.
- **Single wave, single day for the new numbers.** Wave-49 is one 13-row batch on 2026-12-15; the leg and cadence conclusions rest on the three-wave replicate (46/47/49), not on wave-49 alone.
- **External lander unscanned.** The burst lander implementation is not in this repo; queue citations describe the in-repo pass only.
- **Delivery form:** this file is the only change; the pre-existing harness `opencode.json` edit is restored before commit and is never staged.

## Sources (dated; reference date 2026-12-15)

Age classes per `tools/study_freshness_check.py` (60-day tool/data class, 2-year method class): tool rows within 60 days of 2026-12-15; method rows within 2 years; proven math flagged and excluded from the count.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | Brief of row `t_261215003734384648` (SL-GOAL fill13 cycle467, allocation git31 verdict-cluster-timing-wave49b): 13 rows landed git at 2026-12-15T00:31:16-43Z, seats git1,8,11,12,13,14,15,16,17,18,19,20,31, proofs PASS; probe claimed15/todo24/blocked15; scoped landed >=1914 (13 new since 00:27:29Z) | 2026-12-15 | tool (board relay) | Batch definition, hub window, n, proofs, second-cohort framing |
| S2 | `git log HEAD` first-parent chain at HEAD `9f8ddf0` (2026-12-15T00:29:08Z), measured 2026-12-15: 13 contiguous land squashes 00:28:39-29:08Z (`49b5c05` git31, `1c0e005` git1, `c860111` git15, `0238d4d` git8, `25462c9` git13, `539a19d` git17, `fd426d9` git18, `0602af3` git16, `077e89b` git14, `03b1ba0` git19, `9dbed18` git12, `a765c03` git20, `9f8ddf0` git11); previous HEAD commit `6a29207` 00:13:48Z (891 s before cluster); author==committer 13/13; row id in subject 13/13 | 2026-12-15 | tool (git measurement) | Land cluster rows, gaps, span, CV, condensation |
| S3 | `git rev-list --all --since=2026-12-15T00:31:16Z --until=2026-12-15T00:31:43Z --count` = 0, measured 2026-12-15 | 2026-12-15 | tool (git measurement) | No commit in the hub verdict window on any ref; two-stage separation |
| S4 | `git rev-parse --verify` on `burst/<rowid>` and `origin/burst/<rowid>` for all 13 wave-49 row ids, measured 2026-12-15: 0/13 verify | 2026-12-15 | tool (git measurement) | Carrier-tip readability 0/13; synchrony NIC |
| S5 | `git log --all` 2026-12-15T00:28:00-00:33:00Z, measured 2026-12-15: non-HEAD commits `628ccf4` git30 00:28:44Z, `3721a00` git23 00:29:16Z, `e6018bf` git22 00:29:27Z, `62bd8ef` git29 00:31:54Z | 2026-12-15 | tool (git measurement) | Excluded same-window refs; all-refs quiet span around the hub window |
| S6 | `studies/git31-verdict-cluster-timing-wave47-1214.md:52,61,70-73,100-101,109,127` (wave-47 land 23:58:39-54Z n=5, hub 00:01:17-26Z 9 s at 2.25 s/verdict, leg [143,167] s, rhythm 1737/1756 s; wave-46 leg [152,208] s), 2026-12-15 | 2026-12-15 | method | Two-cluster replicate, posting-leg and rhythm comparators, prior same-seat read |
| S7 | `studies/git31-verdict-cluster-timing-wave46b-1214.md:53-59` (wave-46 hub window 23:31:55-32:20Z, n=11, span 25 s, 2.500 s/verdict; per-row NIC), 2026-12-14 | 2026-12-14 | method | Cross-wave condensation; second-cohort precedent for this seat |
| S8 | `studies/git31-verdict-cluster-timing-wave39-1214.md:55,112` (wave-39 4 landings, git 21:43:50-58Z, hub 21:46:36-44Z, span 8 s, gaps 3/2/3, 2.667 s/row), 2026-12-14 | 2026-12-14 | method | Cross-wave condensation, per-row gap comparator |
| S9 | `studies/git31-verdict-cluster-timing-wave28-1214.md:68` (wave-28 16 landings, 52 s, gaps measurable, 3.467 s/row), 2026-12-14 | 2026-12-14 | method | Cross-wave condensation, per-row gap comparator |
| S10 | `studies/git17-verdict-cluster-timing-wave30-1214.md:52-56` (wave-30 n=7, hub 19:01:43-19:02:03Z, span 20 s, per-row NIC), 2026-12-14 | 2026-12-14 | method | Cross-wave condensation, NIC comparator |
| S11 | `studies/git36-fix-to-landed-wave39-1214.md:103-104,201-203` (merge→hub bracket 158-174 s), 2026-12-14 | 2026-12-14 | method | Posting-leg comparator [158,174] s |
| S12 | `studies/git33-fix-landed-recovery-wave33-1214.md:81,137-138` (commit→LANDED bracket 126-142 s, n=4), 2026-12-14 | 2026-12-14 | method | Posting-leg comparator [126,142] s |
| S13 | `studies/lander-wave-batching-1210.md:104-108,164` (cluster = maximal run gaps <=120 s; break rule >120 s; squash caveat), 2026-12-11 | 2026-12-11 | method | Cluster bands, author==committer caveat |
| S14 | `superleader/ready_note.py:96-103` (READY/LANDED/FIX kinds) and `burst/supervisor.py:102-106` (`notes_of` drops event `at`), read 2026-12-15 | 2026-12-15 | tool (code) | Verdict vocabulary; why per-row hub seconds are NIC |
| S15 | `tools/study_freshness_check.py` (60-day tool / 2-year method classes; CLI; `tools/test_study_door.py` absent, `ls tools/` this run), read 2026-12-15 | 2026-12-15 | tool | Dated-source discipline, form note |

Dated tally: S1-S15 = 15 dated sources, 2026-12-11 to 2026-12-15, all inside the 60-day tool class and 2-year method class at reference date 2026-12-15. Proven math flagged and excluded from the count: medians/means of gap lists; CV = population standard deviation / mean; condensation = span/(n-1); rate = n/span; posting-leg bracket arithmetic; inter-batch subtraction; the 891 s pre-cluster gap; and percentage/ratio conversions.

## CHECK

Brief CHECK: `test -f studies/git31-verdict-cluster-timing-wave49b-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git31-verdict-cluster-timing-wave49b-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git31-verdict-cluster-timing-wave49b-1214.md --today 2026-12-15` (expect exit 0, no STALE line).

Suite: `python3 -m pytest -q` in this worktree, measured by the checker sub-agent — pass count carried on this row's RESULT line.

Scope: this row's committed diff is only `studies/git31-verdict-cluster-timing-wave49b-1214.md`; the pre-existing harness `opencode.json` modification is restored before commit and is never staged.

## FILES

studies/git31-verdict-cluster-timing-wave49b-1214.md (new, only changed file)

---

*Study conducted 2026-12-15, reference date 2026-12-15.*
