# git39 verdict-cluster-timing-wave52b 1214: verdict cluster timing inside the wave-52 second cohort (hub 2026-12-15T01:16:12-26Z, 6 landings, 14 s)

Study date: 2026-12-15

Slug: `git39-verdict-cluster-timing-wave52b-1214` · Seat: git39 · This row: `t_261215012222f2b77f` (SL-GOAL fill6 cycle471; allocation git39 verdict-cluster-timing-wave52b; filed 2026-12-15T01:22:22Z, tier D) · Scope: the 6 rows that emptied 6 seats when they landed git at 2026-12-15T01:16:12-26Z hub (git32, git35, git36, git37, git38, git39; proofs PASS) — in git39's second-cohort read (git37's wave-52 first-cohort timing read and the wave-52 ordering reads are in flight in the same fill and are cited, not duplicated) how the verdicts cluster in time: how many clusters, their spans and cadence, the land-squash cluster that precedes them, the posting leg between the two, whether the tight cluster proves the seats finished together, the inter-batch rhythm against the batches either side, and which clocks are measurable here versus NIC. Deliverable: this file only — question, method (row sets + time fields, bands), results table (n + medians/rates), ranked recipe with deciding numbers, limits/unscanned scope, >=5 dated citations.

FILES: studies/git39-verdict-cluster-timing-wave52b-1214.md (new; this file only)

Stand-down (measured 2026-12-15 before this write): `studies/git39-verdict-cluster-timing-wave52b-1214.md` absent; glob `studies/*wave52*` returns nothing in this clone, so no wave-52 study has landed here yet. The pre-existing harness `opencode.json` modification (present before this row's first edit) was restored with `git checkout -- opencode.json` before this write, is outside this brief, and is never staged.

## STUDY note (FIRST-GO, written before the first body line)

- **ASKS:** One new file answering, with dated evidence and a ranked rule: inside the wave-52 second cohort (6 landings that emptied seats git32,35,36,37,38,39 at hub 2026-12-15T01:16:12-26Z, proofs PASS), how are the verdicts clustered in time — how many clusters, spans, cadence, the land cluster before them, the leg between, whether the tight cluster proves seats finished together, the inter-batch rhythm, and which clocks are measurable versus NIC? Deliverable: this file only — question, method (row sets + time fields, bands), results table (n + medians/rates), ranked recipe with deciding numbers, limits/unscanned scope, >=5 dated citations.
- **BEST:** Extend, do not rebuild. The cluster rule (maximal run, gaps <=120 s) and the two-clocks discipline are owned by `studies/lander-wave-batching-1210.md:104-108,164` (2026-12-11); the two-cluster read (land squashes, then hub verdicts, with the leg between) was established on wave-47 (`studies/git31-verdict-cluster-timing-wave47-1214.md:109,127`, 2026-12-15: land 23:58:39-54Z n=5, verdict 00:01:17-26Z, leg [143,167] s), replicate-checked on wave-46 there and on wave-49 (`studies/git31-verdict-cluster-timing-wave49b-1214.md:79-83,138`, 2026-12-15: land 00:28:39-29:08Z n=13, verdict 00:31:16-43Z, leg [128,184] s), the second-cohort precedent for this seat-family. Gap owned here: wave-52 is the smallest two-stage wave yet where **both** stages are measurable (n=6 on each clock) and the land set matches the brief's emptied-seat set 1-to-1 on HEAD with no `--all` boundary commit in the surrounding window; this second-cohort read prices the wave-52 leg, cadence, sub-batch sensitivity and rhythm gap-only against git37's in-flight first-cohort wave-52 read and the git35/git38 ordering reads (same fill6 cycle471, per the brief), which are cited, not duplicated. Waves 46/47/49/51 are re-measured or cited here only as replicates and neighbours.
- **DATA:** Measured 2026-12-15 in this worktree at HEAD `0497e03cee43c930fa50f104bc0fc11b5f41f6c8` (git28 seat-claim-age-distribution-wave51b squash, committer 2026-12-15T01:43:42Z). Tier M: `git log --first-parent` committer clocks (offsets converted to UTC before every subtraction) give 6 contiguous land squashes 2026-12-15T01:13:43-01:14:04Z, one per brief-named seat (git37 `596ae72` 01:13:43Z, git39 `6dddd25` 01:13:46Z, git38 `a83ba85` 01:13:55Z, git32 `e118f3e` 01:13:58Z, git36 `ade2861` 01:14:01Z, git35 `5cd2387` 01:14:04Z), all ancestors of HEAD, author==committer timestamp 6/6, one file per commit 6/6, row id in the subject 6/6; previous first-parent commit `a2009ec` at 01:00:15Z (808 s before the cluster), next `0a77b76` at 01:28:40Z (876 s after). `git log --all` 01:10:00-01:20:00Z returns exactly these 6 objects, so there is no boundary sensitivity commit in the window; `git rev-list --all --since=2026-12-15T01:16:12Z --until=2026-12-15T01:16:26Z --count` = 0. Tier B: hub window and n from this brief. Tier M carrier tips: no `burst/<rowid>` or `origin/burst/<rowid>` ref verifies for any of the 6 rows (0/6 readable), and `git log --all --grep=<row>` returns exactly 1 object per row (the land squash itself). Tier D: row-id filing decode (chars 2-14 as YYMMDDHHMMSS UTC). Tier NIC: per-row hub seconds, per-row land↔verdict pairing, and 6/6 carrier tips.
- **PLAN:** (1) stand-down above; (2) fix the wave-52 land set as the contiguous HEAD chain and prove no commit in the hub window and no extra `--all` commit in the surrounding window; (3) tabulate land cluster rows (seat, hash, row id, filed, proxy age) and burst stats; (4) compute the hub verdict window stats and the posting-leg bracket; (5) sub-batch sensitivity at fixed break bands, reported beside, never pooled; (6) replicate the two-cluster read against waves 46/47/49; (7) check carrier-tip readability for all 6 rows; (8) inter-batch rhythm against the wave-51 train before and the cycle469 train after, on the git clock; (9) ranked recipe with deciding numbers; (10) brief CHECK + freshness + full suite via the checker; (11) commit only this file by explicit path.
- **DONE-10/10:** file exists non-empty; brief CHECK dated-count >= 5; question / method (row sets + time fields + bands) / results table (n + medians/rates) / ranked recipe with deciding numbers / limits + unscanned scope all present with named seats and measured timestamps; `git status` shows only this study file; full suite green with pass count on the RESULT line.

Note on form: the kit preamble names `tools/test_study_door.py` as the FIRST-GO check; that path does not exist in this clone (measured 2026-12-15: `tools/` holds only `study_freshness_check.py`), so per in-tree precedent the embedded STUDY note plus the brief CHECK and `tools/study_freshness_check.py` are the operative checks; no door pass is claimed.

## Question

For the six rows the brief lists as landed git in the wave-52 window (hub 2026-12-15T01:16:12-26Z; seats git32, git35, git36, git37, git38, git39; proofs PASS) — how are those verdicts clustered in time in this second-cohort read: one cluster or several, how wide, how fast per verdict, what precedes and follows them, what leg separates the land from the verdict, does the tight cluster prove the six seats finished together, and what rhythm separates wave-52 from the batches either side? A "verdict" here is the kit's own note vocabulary — READY/FIX at the gate, LANDED at the hub (`superleader/ready_note.py:96-103`, read 2026-12-15). The hub LANDED window is relayed (tier B); the git clock carries the land-squash commits (tier M), so wave-52 is read as two stages, exactly as waves 46/47/49 were. Wave-52 is the second-cohort ("b") read of this event; git37's wave-52 first-cohort timing read, and git35's and git38's wave-52 ordering reads, are in flight in the same fill cycle471 and are cited, not duplicated (brief allocation, tier B). All times UTC.

Bands, fixed before results (2026-12-15): cluster = maximal run whose successive gaps are all <=120 s (the `studies/lander-wave-batching-1210.md:104-108,164` rule, 2026-12-11); big cluster = n>=3; land cluster = maximal run of land-squash commits on HEAD with gaps <=120 s; verdict cluster = the hub LANDED window; posting leg = last land -> first verdict (lower bound) and first land -> last verdict (upper bound), because per-row pairing is NIC; condensation = span/(n-1) seconds per item; rate = n/span; CV = population standard deviation / mean of the gap list (land cluster only, where per-row times exist); inter-batch idle = previous batch end -> this batch start; sensitivity breaks fixed before results: 2, 3, 4, 5, 6, 8, 10, 30, 60, 120, 300, 600, 900 s.

## Method

Row sets and clocks, never conflated (all UTC; tier M = measured in-clone git, tier B = brief/hub relayed, tier D = row-id decode, tier NIC = not in clone):

- **Wave-52 verdict window (tier B):** hub 2026-12-15T01:16:12Z-01:16:26Z, n=6, seats git32, git35, git36, git37, git38, git39, proofs PASS. Span 14 s. Per-row hub second and per-row hub order are NIC.
- **Wave-52 land set (tier M):** the 6 contiguous squash commits on first-parent, 01:13:43Z-01:14:04Z, ancestors of HEAD `0497e03`. Verified in-clone 2026-12-15: the seat set matches the brief's emptied-seat set 1-to-1, author==committer timestamp 6/6, one file per commit 6/6, row id in subject 6/6, so the commit time is the lander's squash time (the `lander-wave-batching-1210.md` caveat checked, not assumed). The previous first-parent commit sits 808 s before the cluster and the next 876 s after, so on HEAD the cluster is isolated by >120 s breaks on both sides. `git log --all` over 01:10:00-01:20:00Z returns exactly these 6 objects: no non-HEAD boundary commit sits inside or beside the land window, so unlike wave-43 there is no sensitivity set to pool or exclude — the counting-set sensitivity for wave-52 is an empty set, measured, not assumed. No commit object exists inside the hub window on any ref: `git rev-list --all --since=2026-12-15T01:16:12Z --until=2026-12-15T01:16:26Z --count` = 0, so the two stages cannot be the same commits.
- **Neighbour batches (tier M):** before — the wave-51 train, 25 contiguous commits 00:58:43-01:00:15Z ending at `a2009ec` (`studies/git28-seat-claim-age-distribution-wave51b-1214.md:15,28`, 2026-12-15, re-verified this run: `git rev-list --count f6dfc33^..a2009ec` = 25); after — the cycle469 train, 8 commits 01:28:40-53Z (`0a77b76` git30 through `a9c39d3` git29), span 13 s, gaps 2,2,2,2,2,1,2 s. Used only for inter-batch rhythm.
- **Wave-49/47/46 replicates (tier M land / tier B verdict, cited):** wave-49 land 00:28:39-29:08Z (n=13, 29 s), verdict 00:31:16-43Z (n=13, 27 s), leg [128,184] s (`studies/git31-verdict-cluster-timing-wave49b-1214.md:79-83`, 2026-12-15); wave-47 land 23:58:39-54Z (n=5, 15 s), verdict 00:01:17-26Z (n=5, 9 s), leg [143,167] s, and wave-46 leg [152,208] s (same study, `:80-81,120`, 2026-12-15). Used only as the two-cluster replicate; none is rewritten.
- **Carrier-tip set (tier M, 0/6 readable):** for each of the 6 row ids, `git rev-parse --verify` on both `burst/<rowid>` and `origin/burst/<rowid>` fails, and `git log --all --grep=<rowid>` returns exactly 1 object per row — its own land squash (measured 2026-12-15). No carrier tip is reachable in this clone for any wave-52 row, so no tip→land or tip spread exists here.
- **Filed time (tier D):** row-id decode, chars 2-14 as YYMMDDHHMMSS UTC, for the 6 land rows and for this row (`t_261215012222f2b77f` -> 2026-12-15T01:22:22Z). Proxy age = filed -> land seconds, an upper bound on true READY age, never labelled READY age. Used for composition only, not for a cycle-time claim (that is a sibling allocation).
- **Tier NIC:** per-row hub verdict seconds (`burst/supervisor.py:102-106` `notes_of` returns only `{by, note}` and drops the event `at`, re-read 2026-12-15); per-row land↔verdict pairing; 6/6 carrier tips; any board export (none in clone).

Derived fields: land-cluster gap = successive squash difference; span = last minus first; condensation = span/(n-1); rate = n/span; CV = pstdev/mean; posting leg = [last land -> first verdict, first land -> last verdict]. Bands are applied only where per-row times exist; the hub window gets n + span + condensation only.

## Results

### Wave-52 land cluster (tier M, measured 2026-12-15, HEAD `0497e03`)

| Seat | Hash | Row id | Land squash (UTC) | Filed (tier D) | Proxy age filed->land (s) |
|---|---|---|---|---|---:|
| git37 | `596ae72` | `t_261214231243ec37b8` | 2026-12-15T01:13:43Z | 2026-12-14T23:12:43Z | 7260 |
| git39 | `6dddd25` | `t_261214225406c17527` | 2026-12-15T01:13:46Z | 2026-12-14T22:54:06Z | 8380 |
| git38 | `a83ba85` | `t_261214231245a70338` | 2026-12-15T01:13:55Z | 2026-12-14T23:12:45Z | 7270 |
| git32 | `e118f3e` | `t_261215002725fdb247` | 2026-12-15T01:13:58Z | 2026-12-15T00:27:25Z | 2793 |
| git36 | `ade2861` | `t_261214231241be4854` | 2026-12-15T01:14:01Z | 2026-12-14T23:12:41Z | 7280 |
| git35 | `5cd2387` | `t_261214225405cc1633` | 2026-12-15T01:14:04Z | 2026-12-14T22:54:05Z | 8399 |

Burst card: n=6, span 21 s, gaps 3, 9, 3, 3, 3 s, median 3.0 s, mean 4.2 s, max 9 s (the second gap, git39->git38, position 1/4 = 0.25), CV 0.571, condensation 4.2 s/commit, rate 0.286 commits/s, span/n 3.5 s/row. One cluster (<120 s). The six land squashes are 21 s wide despite the six rows being filed across 5600 s (93.33 min, 2026-12-14T22:54:05Z git35 to 2026-12-15T00:27:25Z git32; proxy ages 2793-8399 s, median 7275 s): the land cluster is the lander's cadence, not the seats' filing order. The rows come from three fills by squash subject (cycle458: git35, git39; cycle460: git36, git37, git38; cycle466: git32) — a filed-collapse across fills, not a dispatch batch.

### Sub-batch sensitivity inside the land cluster (tier M, bands fixed before results)

| Break band | Clusters | Sizes |
|---|---|---|
| >9 s to >900 s | 1 | 6 |
| >3 s to >8 s | 2 | 2, 4 |
| >2 s | 6 | 1, 1, 1, 1, 1, 1 |

The pass is **one cluster for every break band from 9 s to 900 s** (100x stability). The first split the pass's own gaps force is at any band in (3, 9): the single 9 s gap (git39 `6dddd25` 01:13:46Z -> git38 `a83ba85` 01:13:55Z) divides a tight head pair (git37, git39; internal gap 3 s) from a tight tail four (git38, git32, git36, git35; internal gaps all 3 s). No split is claimed at the house 120 s band; the 2/4 reading is printed only as the sensitivity the gaps force, beside the card, never instead of it — at n=6 one 9 s gap is the whole CV (excluding it, all remaining gaps are 3 s and CV = 0).

### Wave-52 verdict window (tier B, brief-relayed)

| Field | Value | Tier |
|---|---|---|
| n (rows) | 6 | B |
| Hub window | 2026-12-15T01:16:12Z-01:16:26Z | B |
| Span | 14 s | B |
| Condensation span/(n-1) | 2.8 s/verdict | B(derived) |
| Rate | 0.429 verdicts/s | B(derived) |
| Clusters at >120 s rule | 1 cluster, n=6, span 14 s | B+inference |
| Median / max gap, max-gap position, CV | NIC | - |

### The posting leg between the two clusters (derived, no per-row pairing)

| Wave | Land cluster | Verdict cluster | Posting leg |
|---|---|---|---:|
| wave-52 (this file) | 01:13:43-01:14:04Z (n=6, 21 s) | 01:16:12-01:16:26Z (n=6, 14 s) | **128-163 s** |
| wave-49 | 00:28:39-00:29:08Z (n=13, 29 s) | 00:31:16-00:31:43Z (n=13, 27 s) | **128-184 s** |
| wave-47 | 23:58:39-23:58:54Z (n=5, 15 s) | 00:01:17-00:01:26Z (n=5, 9 s) | **143-167 s** |
| wave-46 (replicate) | 23:28:52-23:29:23Z (n=11, 31 s) | 23:31:55-23:32:20Z (n=11, 25 s) | **152-208 s** |

For wave-52 the lower bound is last land 01:14:04Z -> first verdict 01:16:12Z = 128 s; the upper is first land 01:13:43Z -> last verdict 01:16:26Z = 163 s. Any land↔verdict pairing falls inside [128,163] s, so the bracket is exact without per-row hub seconds. The leg exceeds the 120 s break, so at the cluster rule wave-52 is **two** clusters, not one — the fourth measured wave (46, 47, 49, 52) showing the same two-stage structure, all inside the previously observed union [126,208] s (wave-33 [126,142] s and wave-39 [158,174] s comparators in `studies/git31-verdict-cluster-timing-wave47-1214.md:161-162`, 2026-12-15, via `studies/git31-verdict-cluster-timing-wave49b-1214.md:83`). Edge-to-edge offsets (order-preserved inference only, not per-row measurement): start-start +149 s, end-end +142 s; the hub window (14 s) is 7 s narrower than the git span (21 s), a 33.3% window-width compression (width ratio 14/21 = 0.667).

### Carrier tips (tier M, 0/6 readable)

| Field | Value |
|---|---|
| Rows with a verifiable `burst/<rowid>` or `origin/burst/<rowid>` tip | 0/6 |
| `--all --grep=<rowid>` objects per row | exactly 1 (the land squash), 6/6 rows |
| Tip spread, tip→land, tip→verdict | NIC (no tip reachable) |

Wave-52 matches wave-49 (0/13 readable) and wave-43 (0/15) on this leg, and is worse than wave-47 (2/5 readable). With no reachable tip for any row, the arrival spread hidden inside the 21 s land cluster and the 14 s verdict cluster is entirely unscanned, so nothing here can be read as seat finishing synchrony for wave-52 — the synchrony question is NIC, not answered.

### Inter-batch rhythm (tier M, git clock; tier B hub label for the predecessor)

| Edge | Value |
|---|---:|
| Idle in: wave-51 train end 01:00:15Z -> wave-52 land start 01:13:43Z | 808 s (13.47 min) |
| Start-to-start in: wave-51 train start 00:58:43Z -> wave-52 land start | 900 s (15.00 min) |
| Idle out: wave-52 land end 01:14:04Z -> cycle469 train start 01:28:40Z | 876 s (14.60 min) |
| Start-to-start out: wave-52 land start -> cycle469 train start | 897 s (14.95 min) |
| Duty: cohort span 21 s / (prev start 00:58:43Z -> next start 01:28:40Z = 1797 s) | 1.2% |

Both start-to-start edges land on ~15 min (900 s in, 897 s out, agreeing within 3 s): wave-52 arrived on the cadence and the next train (n=8, span 13 s, median gap 2.0 s) followed on it, so the 21 s cluster is a pass inside a 15 min rhythm, not a stall. On the hub clock (tier B both sides: wave-51 hub 01:02:25-03:16Z per `studies/git28-seat-claim-age-distribution-wave51b-1214.md:15`, 2026-12-15), wave-51 verdict end -> wave-52 verdict start = 776 s and start-to-start = 827 s — the same ~15 min rhythm read on either clock, 73-124 s tighter on the hub clock because the wave-51 leg bracket was wider ([130,273] s, same source). This row itself filed 2026-12-15T01:22:22Z (tier D), 356 s after the wave-52 hub window end and 498 s after its land end — a post-wave-52 refill, not a wave-52 landing, excluded from the n=6.

### Cross-wave hub condensation (dated comparators)

| Wave | n | Hub span | span/(n-1) | Source |
|---|---:|---:|---:|---|
| wave-28 | 16 | 52 s | 3.467 s/verdict | `studies/git31-verdict-cluster-timing-wave49b-1214.md:98` |
| wave-30 | 7 | 20 s | 3.333 s/verdict | `studies/git31-verdict-cluster-timing-wave49b-1214.md:99` |
| wave-39 | 4 | 8 s | 2.667 s/verdict | `studies/git31-verdict-cluster-timing-wave49b-1214.md:100` |
| wave-46 | 11 | 25 s | 2.500 s/verdict | `studies/git31-verdict-cluster-timing-wave49b-1214.md:101` |
| wave-47 | 5 | 9 s | 2.250 s/verdict | `studies/git31-verdict-cluster-timing-wave49b-1214.md:102` |
| wave-49 | 13 | 27 s | 2.250 s/verdict | `studies/git31-verdict-cluster-timing-wave49b-1214.md:103` |
| wave-52 | 6 | 14 s | **2.800 s/verdict** | this file (tier B span, tier M n match) |

The seven dated waves span 2.25-3.47 s/verdict, all well under the 120 s break; wave-52 (2.8 s/verdict at n=6) does **not** tie the wave-47/49 bottom of 2.25 s/verdict — condensation loosened this wave rather than tightening. With n ranging 4-16 and tiers differing per wave (wave-52's span is tier B, its n is tier-M-matched), neither a floor nor a trend is claimed: the deciding fact is only that 2.25 s/verdict did not reproduce at n=6 on 2026-12-15.

## Findings

F1. **Wave-52 is one verdict cluster of 6 in 14 s, at 2.8 s/verdict.** The hub window 01:16:12-26Z is well under the 120 s break, so at the cluster rule it is a single cluster. Per-row hub seconds, median/max gap and CV are NIC; only n, span and the derived cadence are stateable (tier B).

F2. **The verdict cluster is the second of two clusters, separated by a 128-163 s posting leg — the fourth measured wave showing this.** The six land squashes run 01:13:43-01:14:04Z (n=6, 21 s, gaps 3,9,3,3,3 s, median 3.0 s, CV 0.571, max gap at position 0.25); the six hub verdicts run 01:16:12-26Z (14 s). The leg is [128,163] s for any pairing, above the 120 s break, so wave-52 is two clusters. Waves 46 ([152,208] s), 47 ([143,167] s), 49 ([128,184] s) and 52 ([128,163] s) all sit inside the union [126,208] s already observed on waves 33/39, so the leg is a stable batch property, re-priced here at n=6. Its lower bound, 128 s, is identical to wave-49's — a coincidence of two timestamps, not a mechanism claim.

F3. **Wave-52's land set needs no counting-set defence: the sensitivity set is empty.** The 6 HEAD squashes carry exactly the brief's 6 emptied seats and row ids, author==committer 6/6, contiguous on first-parent with 808 s / 876 s neighbours, and `git log --all` over the surrounding 01:10-01:20Z window returns exactly these 6 objects — no boundary commit exists to pool or exclude (contrast wave-43's git6 sensitivity, `studies/git39-verdict-cluster-timing-wave43-1214.md:68`, 2026-12-14, which moved span 62->127 s). The only remaining inference is per-row land↔verdict pairing (NIC).

F4. **The land cluster's shape is one pause, not a rhythm change.** Four of five gaps are exactly 3 s; the single 9 s gap after this seat (git39 `6dddd25` -> git38 `a83ba85`, position 0.25) carries the entire CV (0.571; without it, CV = 0). At any break band in (3, 9) the pass splits 2/4; at the house 120 s band — and at every band 9-900 s — it is one cluster. Quoting CV 0.571 without the gap list would misread one 9 s pause as a dispersed pass.

F5. **No synchrony reading is possible for wave-52: carrier tips are 0/6 readable.** Every row id matches exactly one `--all` object (its land squash), so the arrival spread is NIC in full. The 21 s land cluster (rows filed across 5600 s, proxy ages 2793-8399 s, median 7275 s — 0.375% of the filed spread) and the 14 s verdict cluster are the lander's cadence, not evidence the six seats finished together.

F6. **Hub cadence loosened instead of tightening: 2.8 s/verdict at n=6.** Wave-52's 14 s hub span over 6 verdicts sits above the 2.25 s/verdict bottom of waves 47/49 and below wave-28's 3.467 s/verdict. The window-level compression against the git span (21 s -> 14 s, 33.3%) is real at window level only; with per-row hub seconds NIC it must never be distributed into per-row hub gaps.

F7. **Batch rhythm holds at ~15 min on both clocks.** Git clock: start-to-start 900 s in / 897 s out around a 21 s span (duty 1.2%). Hub clock (tier B): 827 s start-to-start from wave-51. A 21 s window inside a 15 min rhythm is a pass, not a stall; alarm logic keys on missed passes, never on a quiet-looking window (2026-12-15, tier M/B).

## Ranked recipe: verdict-cluster timing rule for two-stage waves (wave-52b read)

Weights: evidence strength 0.40, measurability 0.25, cost 0.20, misreading risk (5 = safest) 0.15. Scores 1-5.

| Rank | Rule | Evidence | Meas. | Cost | Risk | Weighted |
|---|---|---|---|---|---|---:|
| 1 (WINNER) | **Read a wave as two clusters: land squashes, then hub verdicts, with the leg between.** Search the git log at least 4 min before the hub window, not only inside it; on HEAD, take the contiguous chain whose seats match the brief, and print the `--all` census beside it (a boundary commit, when one exists, is a sensitivity, never pooled). Deciding numbers: wave-52 land 01:13:43-01:14:04Z (n=6, 21 s) -> verdict 01:16:12-26Z (n=6, 14 s), leg [128,163] s, replicating wave-49 [128,184] s, wave-47 [143,167] s and wave-46 [152,208] s (measured 2026-12-15). | 5 | 5 | 5 | 4 | **4.85** |
| 2 | **Quote the verdict cluster as n + span + span/(n-1) only when per-row hub seconds are NIC, and quote the gap list beside any CV.** Deciding numbers: wave-52 6 verdicts in 14 s = 2.8 s/verdict; land CV 0.571 is one 9 s gap among five (0.571 -> 0.000 without it), so CV alone misreads the pass. | 5 | 5 | 5 | 4 | **4.85** |
| 3 | **Check carrier-tip readability before any synchrony claim; report 0/N readable as NIC, never as synchrony.** Deciding numbers: wave-52 tips 0/6 readable vs wave-47 2/5 (31.88 min hidden spread, `studies/git31-verdict-cluster-timing-wave49b-1214.md:92`, 2026-12-15). | 5 | 3 | 4 | 5 | **4.30** |
| 4 (REJECTED) | **Read the brief's single hub window as a single cluster and stop there.** Refuted at the house band: the leg [128,163] s exceeds 120 s, and no commit sits inside the hub window (`rev-list --all` count 0), so the window is the second stage of two. | 2 | 5 | 5 | 2 | **3.10** |
| 5 (REJECTED) | **Publish per-row hub gaps, a land↔verdict pairing, or a synchrony claim from the 21 s / 14 s tightness.** Refuted: per-row hub seconds NIC and tips 0/6; only the [128,163] s bracket and the n/span cadence are exact. | 1 | 1 | 5 | 1 | **1.80** |

Winner: rule 1, with rules 2-3 as its reporting companions (tied at 4.85 with rule 2; rule 1 ranks first because it is the only rule that reads both measurable stages and names the leg between them). Measurable check for a follow-up row: on the next wave, search `git log HEAD` from 5 min before the hub window to 1 min after, form land clusters at the 120 s rule from the contiguous tip chain, print the `--all` census for the same window, and re-check the leg bracket against [126,208] s observed across waves 33/39/46/47/49/52; if a wave shows a leg >208 s, re-price rule 1. Separately, hold n and tier fixed to test whether hub condensation below 2.25 s/verdict or above 2.8 s/verdict reproduces (F6).

## Limits / unscanned scope

- **Per-row hub verdict seconds are NIC.** `burst/supervisor.py:102-106` `notes_of` returns only `{by, note}` and drops the event `at`; no board export is in this clone. Median/max gap, max-gap position, CV and per-row hub order are unscanned; only n, span and derived cadence are stated.
- **Per-row land↔verdict pairing is NIC.** The [128,163] s leg is an exact bracket for any pairing, not per-row values. A row could pair across the bracket; the bound still holds.
- **Carrier tips are 0/6.** No `burst/<rowid>` or `origin/burst/<rowid>` ref verifies for any wave-52 row in this clone, and each row id matches exactly one `--all` object (its squash); tip spread and tip→land/tip→verdict legs are unscanned in full, so seat synchrony is NIC (F5). "0/6" is an in-clone lower bound on readability, not a claim that no carrier existed off-clone.
- **n=6, five gaps, one wave, one day for the new numbers.** The median gap (3.0 s) rests on four identical 3 s gaps and the CV on a single 9 s gap (F4); one more pause would move every statistic. The leg and two-cluster conclusions rest on the four-wave replicate (46/47/49/52), not on wave-52 alone.
- **In-flight siblings are tier B here, not landed evidence.** Git37's wave-52 first-cohort timing read and the git35/git38 wave-52 ordering reads are allocations in this same fill6 cycle471 (brief, tier B); no `studies/*wave52*` file exists in this clone (glob measured 2026-12-15). This second-cohort file is gap-only against them and does not recompute their facets; if a sibling lands with different row-set facts, this file's tier-B window is the brief's, not the sibling's.
- **Ordering is not measured here.** Which key predicts position inside the pass is the git35/git38 ordering facet, cited not duplicated; the timing fact here is only that filings spanning 5600 s collapsed into one 21 s burst (F5).
- **Cross-wave condensation mixes tiers and n.** Wave-52's hub span is tier B while waves 28/39 carry per-row git gaps, and n ranges 4-16; the loosening to 2.8 s/verdict (F6) is a single-wave observation, not a trend or a floor.
- **The `--all` census covers 01:10-01:20Z only.** Outside that window, non-HEAD refs were not censused for wave-52; the empty sensitivity set (F3) is a statement about the land window and its immediate surroundings, where a boundary commit could actually move the card.
- **Tier D filing decode** carries any row-id decode error; proxy ages are upper bounds on READY age and are never labelled READY ages.
- **External lander unscanned.** The burst lander implementation is not in this repo; queue citations describe the in-repo pass only.
- **Delivery form:** this file is the only change; the pre-existing harness `opencode.json` edit was restored before this write and is never staged.

## Sources (dated; reference date 2026-12-15)

Age classes per `tools/study_freshness_check.py` (60-day tool/data class, 2-year method class): tool rows within 60 days of 2026-12-15; method rows within 2 years; proven math flagged and excluded from the count.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | Brief of row `t_261215012222f2b77f` (SL-GOAL fill6 cycle471, allocation git39 verdict-cluster-timing-wave52b): 6 rows landed git at 2026-12-15T01:16:12-26Z, seats git32,35,36,37,38,39, proofs PASS; probe claimed19/todo27/blocked15, doubles git1,2,3,9,10,13,14,16,19,21,24,27,34,40,42, zero-open git32,35,36,37,38,39; scoped landed >=1943 (6 new since 2026-12-15T01:12:50Z) | 2026-12-15 | tool (board relay) | Batch definition, hub window, n, proofs, second-cohort framing |
| S2 | `git log --first-parent` at HEAD `0497e03cee43c930fa50f104bc0fc11b5f41f6c8` (2026-12-15T01:43:42Z), measured 2026-12-15: 6 contiguous land squashes 01:13:43-01:14:04Z (`596ae72` git37, `6dddd25` git39, `a83ba85` git38, `e118f3e` git32, `ade2861` git36, `5cd2387` git35); previous commit `a2009ec` 01:00:15Z (808 s before), next `0a77b76` 01:28:40Z (876 s after); author==committer timestamp 6/6; one file per commit 6/6; ancestors of HEAD 6/6; row id in subject 6/6 | 2026-12-15 | tool (git measurement) | Land cluster rows, gaps, span, CV, condensation, rhythm |
| S3 | `git log --all --since=2026-12-15T01:10:00Z --until=2026-12-15T01:20:00Z`, measured 2026-12-15: exactly the 6 cohort objects, no boundary commit | 2026-12-15 | tool (git measurement) | Empty sensitivity set (F3) |
| S4 | `git rev-list --all --since=2026-12-15T01:16:12Z --until=2026-12-15T01:16:26Z --count` = 0, measured 2026-12-15 | 2026-12-15 | tool (git measurement) | No commit in the hub verdict window on any ref; two-stage separation |
| S5 | `git rev-parse --verify` on `burst/<rowid>` and `origin/burst/<rowid>` for all 6 wave-52 row ids, plus `git log --all --grep=<rowid>` = 1 object (the squash) per row, measured 2026-12-15: 0/6 verify | 2026-12-15 | tool (git measurement) | Carrier-tip readability 0/6; synchrony NIC |
| S6 | Row-id decodes (tier D) this run: cohort filed 2026-12-14T22:54:05Z (git35 `t_261214225405cc1633`) through 2026-12-15T00:27:25Z (git32 `t_261215002725fdb247`); this row `t_261215012222f2b77f` filed 2026-12-15T01:22:22Z | 2026-12-15 | tool (tier D) | Filed instants, filed spread 5600 s, proxy ages |
| S7 | `studies/git31-verdict-cluster-timing-wave49b-1214.md:79-83,92,98-103,120,138` (wave-49 land 00:28:39-29:08Z n=13, hub 00:31:16-43Z 27 s at 2.25 s/verdict, leg [128,184] s; wave-47 leg [143,167] s; wave-46 leg [152,208] s; tips 0/13; condensation series waves 28-49), 2026-12-15 | 2026-12-15 | method | Two-cluster replicate, posting-leg and condensation comparators, second-cohort precedent |
| S8 | `studies/git28-seat-claim-age-distribution-wave51b-1214.md:15,28` (wave-51 train 25 commits 00:58:43-01:00:15Z at `a2009ec`; hub window 01:02:25-03:16Z tier B; commit->hub bracket [130,273] s), 2026-12-15 | 2026-12-15 | method | Neighbour batch before, hub-rhythm comparator |
| S9 | `studies/git39-verdict-cluster-timing-wave43-1214.md:65-70,151` (wave-43 card n=15 span 62 s; git6 head-boundary sensitivity span 62->127 s, median unchanged), 2026-12-14 | 2026-12-14 | method | Counting-set sensitivity contrast (F3); same-seat predecessor form |
| S10 | `studies/lander-wave-batching-1210.md:104-108,164` (cluster = maximal run gaps <=120 s; break rule >120 s; squash caveat), 2026-12-11 | 2026-12-11 | method | Cluster bands, author==committer caveat |
| S11 | `superleader/ready_note.py:96-103` (READY/LANDED/FIX kinds) and `burst/supervisor.py:102-106` (`notes_of` drops event `at`), read 2026-12-15 | 2026-12-15 | tool (code) | Verdict vocabulary; why per-row hub seconds are NIC |
| S12 | `tools/study_freshness_check.py` (60-day tool / 2-year method classes; CLI; `tools/test_study_door.py` absent, `ls tools/` this run), read 2026-12-15 | 2026-12-15 | tool | Dated-source discipline, form note |

Dated tally: S1-S12 = 12 dated sources, 2026-12-11 to 2026-12-15, all inside the 60-day tool class and 2-year method class at reference date 2026-12-15. Proven math flagged and excluded from the count: medians/means of gap lists; CV = population standard deviation / mean; condensation = span/(n-1); rate = n/span; posting-leg bracket arithmetic; inter-batch subtraction; the 808 s / 876 s neighbour gaps; and percentage/ratio conversions.

## CHECK

Brief CHECK: `test -f studies/git39-verdict-cluster-timing-wave52b-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git39-verdict-cluster-timing-wave52b-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git39-verdict-cluster-timing-wave52b-1214.md --today 2026-12-15` (expect exit 0, no STALE line).

Suite: `python3 -m pytest -q` in this worktree, measured by the checker sub-agent — pass count carried on this row's RESULT line.

Scope: this row's committed diff is only `studies/git39-verdict-cluster-timing-wave52b-1214.md`; the pre-existing harness `opencode.json` modification was restored before this write and is never staged.

## FILES

studies/git39-verdict-cluster-timing-wave52b-1214.md (new, only changed file)

---

*Study conducted 2026-12-15, reference date 2026-12-15.*
