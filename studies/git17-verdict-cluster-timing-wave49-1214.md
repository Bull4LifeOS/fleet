# git17 verdict-cluster-timing-wave49 1214: verdict cluster timing inside the wave-49 batch (hub 2026-12-15T00:31:16-43Z, 13 landings, 27 s)

Study date: 2026-12-15

Slug: `git17-verdict-cluster-timing-wave49-1214` · Seat: git17 · This row: `t_261215003728e7ed1c` (SL-GOAL fill13 cycle467; allocation git17 verdict-cluster-timing-wave49; filed 2026-12-15T00:37:28Z, tier D) · Scope: the 13 rows that emptied 13 seats when they landed git at 2026-12-15T00:31:16-43Z hub (git1, git8, git11, git12, git13, git14, git15, git16, git17, git18, git19, git20, git31; proofs PASS) — how the wave-49 verdicts cluster in time: how many clusters, their spans and cadence, the land-squash cluster that precedes them, the post-leg between the two, whether the tight cluster means the seats finished together, the inter-batch rhythm, and which clocks are measurable here versus NIC. Deliverable: this file only — question, method (row sets + time fields, bands), results table (n + medians/rates), ranked recipe with deciding numbers, limits/unscanned scope, >=5 dated citations.

FILES: studies/git17-verdict-cluster-timing-wave49-1214.md (new; this file only)

Stand-down (measured 2026-12-15 before this write): `studies/git17-verdict-cluster-timing-wave49-1214.md` absent; exact-slug search over `studies/` returns no `git17-verdict-cluster-timing-wave49` file, and no wave-48 or wave-49 study file exists in this clone. The pre-existing harness `opencode.json` modification (present before this row's first edit) is outside this brief, is restored before commit, and is never staged.

## STUDY note (FIRST-GO, written before the first body line)

- **ASKS:** One new file answering, with dated evidence and a ranked rule: inside the wave-49 batch (13 landings that emptied seats git1,8,11,12,13,14,15,16,17,18,19,20,31 at hub 2026-12-15T00:31:16-43Z), how are the verdicts clustered in time — how many clusters, spans, cadence, the land cluster before them, the leg between, whether the tight cluster proves seats finished together, the inter-batch rhythm, and which clocks are measurable versus NIC? Deliverable: this file only — question, method (row sets + time fields, bands), results table (n + medians/rates), ranked recipe with deciding numbers, limits/unscanned scope, >=5 dated citations.
- **BEST:** Extend, do not rebuild. The cluster rule (maximal run, gaps <=120 s) is owned by `studies/lander-wave-batching-1210.md:104-108` (2026-12-11); the two-cluster read (land squashes, then hub verdicts, with the posting leg between) was priced on wave-47 as leg [143,167] s and replicated on wave-46 at [152,208] s in `studies/git31-verdict-cluster-timing-wave47-1214.md:66-73,111-112` (2026-12-15), superseding this seat's wave-46 hub-only read (`studies/git17-verdict-cluster-timing-wave46-1214.md`, 2026-12-14). Gap owned here: wave-49 is the largest batch yet with both stages measurable in-clone (n=13), and the first where the carrier tips are readable for 10/13 rows, so the seat-synchrony question can be priced on a median, not a pair. Wave-47 and wave-46 are cited and re-measured only as brackets, gap-only; their studies are not duplicated.
- **DATA:** Measured 2026-12-15 in this worktree at HEAD `9f8ddf0` (2026-12-15T00:29:08Z, itself the git11 wave-49 land squash; 282 refs). Tier M: `git log --all` + `git merge-base --is-ancestor` + first-parent chain. The wave-49 land set is the 13 consecutive first-parent main commits `49b5c05` git31 00:28:39Z through `9f8ddf0` git11 00:29:08Z, one per brief seat, row id in the subject 13/13, ancestors of HEAD 13/13, author time == committer time 13/13. Zero commit objects (all refs) carry a committer time inside the hub window 00:31:16-43Z. Carrier tips (branch heads `burst/t_<row>`): readable 10/13, 00:14:42Z-00:20:30Z. Tier B: hub window and n from this brief. Tier D: row-id filing decode (chars 2-14 as YYMMDDHHMMSS UTC). Tier NIC: per-row hub seconds, per-row land↔verdict pairing, 3/13 carrier tips, the intervening batch's hub window.
- **PLAN:** (1) stand-down above; (2) fix the wave-49 land set by row id + ancestry + first-parent consecutiveness and prove no commit inside the hub window; (3) tabulate land cluster rows (seat, hash, row id, filed, land) and burst stats; (4) compute the hub verdict window stats and conditional gap bounds; (5) compute the posting-leg bracket and check it against waves 33/39/46/47; (6) measure carrier tips (10/13) and the tip spread; (7) inter-batch rhythm on both clocks, including the intervening first-parent batch measured here; (8) ranked recipe with deciding numbers; (9) brief CHECK + freshness + full suite via the checker; (10) commit only this file by explicit path, restoring `opencode.json` first.
- **DONE-10/10:** file exists non-empty; brief CHECK dated-count >= 5; question / method (row sets + time fields + bands) / results table (n + medians/rates) / ranked recipe with deciding numbers / limits + unscanned scope all present with named seats and measured timestamps; `git status` shows only this study file; full suite green with pass count on the RESULT line.

Note on form: the kit preamble names `tools/test_study_door.py` as the FIRST-GO check; that path does not exist in this clone (measured 2026-12-15: `tools/` holds only `study_freshness_check.py`), so per in-tree precedent the embedded STUDY note plus the brief CHECK and `tools/study_freshness_check.py` are the operative checks; no door pass is claimed.

## Question

For the 13 rows the brief lists as landed git in the wave-49 window (hub 2026-12-15T00:31:16-43Z; seats git1, git8, git11, git12, git13, git14, git15, git16, git17, git18, git19, git20, git31; proofs PASS) — how are those verdicts clustered in time: one cluster or several, how wide, how fast per verdict, what precedes and follows them, what leg separates the land from the verdict, does the tight cluster prove the thirteen seats finished together, and what rhythm separates wave-49 from wave-47? A "verdict" here is the kit's own note vocabulary — READY/FIX at the gate, LANDED at the hub (`superleader/ready_note.py:96-103`, read 2026-12-15). The hub LANDED window is relayed (tier B); the git clock carries the land-squash commits (tier M), so wave-49 is read as two stages. All times UTC.

Bands, fixed before results (2026-12-15): cluster = maximal run whose successive gaps are all <=120 s (the `studies/lander-wave-batching-1210.md:104-108` rule, 2026-12-11); big cluster = n>=3; land cluster = maximal run of land-squash commits on main with gaps <=120 s; verdict cluster = the hub LANDED window; posting leg = last land -> first verdict (lower bound) and first land -> last verdict (upper bound), because per-row pairing is NIC; condensation = span/(n-1) seconds per item; rate = n/span; CV = population standard deviation / mean of the gap list (land cluster only, where per-row times exist); inter-batch idle = previous cluster end -> this cluster start.

## Method

Row sets and clocks, never conflated (all UTC; tier M = measured in-clone git, tier B = brief/hub relayed, tier D = row-id decode, tier NIC = not in clone):

- **Wave-49 verdict window (tier B):** hub 2026-12-15T00:31:16Z-00:31:43Z, n=13, seats git1, git8, git11, git12, git13, git14, git15, git16, git17, git18, git19, git20, git31, proofs PASS. Span 27 s. Per-row hub second and per-row hub order are NIC. Probe context from the brief (2026-12-15): claimed15/todo24/blocked15, zero-open seats exactly the 13 above, scoped landed >=1914 (13 new since 2026-12-15T00:27:29Z).
- **Wave-49 land set (tier M):** the 13 land-squash commits on main whose subjects carry each brief seat's row id, each an ancestor of HEAD, author time == committer time 13/13 (so the commit time is the lander's squash time, the `studies/lander-wave-batching-1210.md:100-104` caveat checked, not assumed). On the first-parent chain of HEAD they are consecutive: `49b5c05` git31 00:28:39Z (`t_261215000738f1d130`), `1c0e005` git1 00:28:40Z (`t_261215000822106624`), `c860111` git15 00:28:42Z (`t_2612142327095ec8a2`), `0238d4d` git8 00:28:44Z (`t_2612150007331cb6c9`), `25462c9` git13 00:28:47Z (`t_2612142327065fc6da`), `539a19d` git17 00:28:50Z (`t_261214233655ec6815`), `fd426d9` git18 00:28:52Z (`t_2612142253567dea26`), `0602af3` git16 00:28:54Z (`t_261214232711e51207`), `077e89b` git14 00:28:55Z (`t_2612142327087f052b`), `03b1ba0` git19 00:28:57Z (`t_261215000737ad46b6`), `9dbed18` git12 00:29:00Z (`t_26121423270418cd67`), `a765c03` git20 00:29:02Z (`t_2612142253582cc638`), `9f8ddf0` git11 00:29:08Z (`t_2612150007351f4250`, = HEAD). Span 29 s. No commit object exists inside the hub window: 0 of all `git log --all` committer times fall in [00:31:16Z, 00:31:43Z] (measured 2026-12-15), so the two stages cannot be the same commits. Non-main commits inside the land span/gaps (e.g. the git30 carrier tip at 00:28:44Z) are excluded by the ancestor + first-parent criterion, not by time.
- **Intervening batch (tier M land only):** the 7 first-parent main commits immediately before the wave-49 segment, 00:13:39Z-00:13:48Z (git5 `474225f`, git7 `fa459ea`, git28 `83635f8`, git1 `9998f5b` on a different row, git32 `c624a33`, git44 `15098ca`, git34 `6a29207`), preceded on main by the 00:08:21Z Feed commit `67b8b52`. No study file names this batch (no `wave48` file or subject in-clone, measured 2026-12-15) and its hub verdict window is not in this brief, so it is used only for land-clock rhythm and never named a wave here.
- **Carrier-tip set (tier M, 10/13 readable):** branch heads `burst/t_<row>` for the wave-49 rows: git15 `40c45a0` 00:14:42Z, git13 `cdaea68` 00:15:26Z, git17 `c22bc00` 00:16:14Z, git18 `697d382` 00:16:22Z, git16 `6b6db58` 00:17:10Z, git14 `36843eb` 00:17:58Z, git19 `d1461fa` 00:18:30Z, git12 `be76c64` 00:19:10Z, git20 `2003615` 00:19:25Z, git11 `a1cd119` 00:20:30Z. None is an ancestor of HEAD (they are pre-squash tips). git1, git8 and git31 have no `burst/t_<row>` ref in this clone.
- **Filed time (tier D):** row-id decode, chars 2-14 as YYMMDDHHMMSS UTC. Used only for batch composition, not for a cycle-time claim (that is git11/git12's allocation). My own row `t_261215003728e7ed1c` decodes to 2026-12-15T00:37:28Z — a post-wave-49 refill, excluded from the n=13 cohort.
- **Tier NIC:** per-row hub verdict seconds (`burst/supervisor.py:102-106` `notes_of` returns only `{by, note}` and drops the event `at`, re-read 2026-12-15); per-row land↔verdict pairing; carrier tips for git1, git8, git31; the intervening batch's hub window; any board export (none in clone).

Derived fields: land-cluster gap = successive squash difference; span = last minus first; condensation = span/(n-1); rate = n/span; CV = pstdev/mean; posting leg = [last land -> first verdict, first land -> last verdict]; tip→verdict leg = tip -> hub window bracket. Bands are applied only where per-row times exist; the hub window gets n + span + condensation plus conditional gap bounds (proven math over 12 non-negative gaps summing to 27 s: mean exactly 2.25 s, median in [0, 27/7] s, max gap in [2.25, 27] s).

## Results

### Wave-49 land cluster (tier M, measured 2026-12-15, HEAD `9f8ddf0`)

| Seat | Hash | Row id | Filed (tier D, UTC) | Land squash (UTC) |
|---|---|---|---|---|
| git31 | `49b5c05` | `t_261215000738f1d130` | 2026-12-15T00:07:38Z | 2026-12-15T00:28:39Z |
| git1 | `1c0e005` | `t_261215000822106624` | 2026-12-15T00:08:22Z | 2026-12-15T00:28:40Z |
| git15 | `c860111` | `t_2612142327095ec8a2` | 2026-12-14T23:27:09Z | 2026-12-15T00:28:42Z |
| git8 | `0238d4d` | `t_2612150007331cb6c9` | 2026-12-15T00:07:33Z | 2026-12-15T00:28:44Z |
| git13 | `25462c9` | `t_2612142327065fc6da` | 2026-12-14T23:27:06Z | 2026-12-15T00:28:47Z |
| git17 | `539a19d` | `t_261214233655ec6815` | 2026-12-14T23:36:55Z | 2026-12-15T00:28:50Z |
| git18 | `fd426d9` | `t_2612142253567dea26` | 2026-12-14T22:53:56Z | 2026-12-15T00:28:52Z |
| git16 | `0602af3` | `t_261214232711e51207` | 2026-12-14T23:27:11Z | 2026-12-15T00:28:54Z |
| git14 | `077e89b` | `t_2612142327087f052b` | 2026-12-14T23:27:08Z | 2026-12-15T00:28:55Z |
| git19 | `03b1ba0` | `t_261215000737ad46b6` | 2026-12-15T00:07:37Z | 2026-12-15T00:28:57Z |
| git12 | `9dbed18` | `t_26121423270418cd67` | 2026-12-14T23:27:04Z | 2026-12-15T00:29:00Z |
| git20 | `a765c03` | `t_2612142253582cc638` | 2026-12-14T22:53:58Z | 2026-12-15T00:29:02Z |
| git11 | `9f8ddf0` | `t_2612150007351f4250` | 2026-12-15T00:07:35Z | 2026-12-15T00:29:08Z |

Burst card: n=13, span 29 s, gaps 1, 2, 2, 3, 3, 2, 2, 1, 2, 3, 2, 6 s, median 2.0 s, mean 2.42 s, max 6 s (last gap, between git20 and git11), CV 0.520, condensation 2.42 s/commit, rate 0.448 commits/s. One cluster (<120 s). The thirteen land squashes are 29 s wide although the thirteen rows were filed across 74.43 min (2026-12-14T22:53:56Z-2026-12-15T00:08:22Z): the land cluster is the lander's cadence, not the seats' filing order. The git1 squash subject reads "SL-C CHECK" rather than a study title; it is included on row-id-in-subject + ancestry + first-parent consecutiveness, not on subject form.

### Wave-49 verdict window (tier B, brief-relayed)

| Field | Value | Tier |
|---|---|---|
| n (rows) | 13 | B |
| Hub window | 2026-12-15T00:31:16Z-00:31:43Z | B |
| Span | 27 s | B |
| Condensation span/(n-1) | 2.25 s/verdict | B(derived) |
| Rate | 0.481 verdicts/s | B(derived) |
| Clusters at >120 s rule | 1 cluster, n=13, span 27 s | B+inference |
| Mean gap (conditional on window = first-to-last) | 2.25 s exactly | proven math |
| Median gap (conditional bound) | in [0, 3.86] s | proven math |
| Max gap (conditional bound) | in [2.25, 27] s | proven math |
| Max-gap position, CV | NIC | - |

### The posting leg between the two clusters (derived, no per-row pairing)

| Wave | Land cluster | Verdict cluster | Posting leg |
|---|---|---|---:|
| wave-49 | 00:28:39-00:29:08Z (n=13, 29 s) | 00:31:16-00:31:43Z (n=13, 27 s) | **128-184 s** |
| wave-47 | 23:58:39-23:58:54Z (n=5, 15 s) | 00:01:17-00:01:26Z (n=5, 9 s) | **143-167 s** |
| wave-46 (replicate) | 23:28:52-23:29:23Z (n=11, 31 s) | 23:31:55-23:32:20Z (n=11, 25 s) | **152-208 s** |

For wave-49 the lower bound is last land 00:29:08Z -> first verdict 00:31:16Z = 128 s; the upper is first land 00:28:39Z -> last verdict 00:31:43Z = 184 s. Any land↔verdict pairing falls inside [128,184] s, so the bracket is exact without per-row hub seconds. The leg exceeds the 120 s break, so at the cluster rule wave-49 is **two** clusters, not one — the third consecutive wave (46, 47, 49) with this structure, and its bracket sits inside the [126,208] s band spanned by waves 33/39/46/47 (`studies/git31-verdict-cluster-timing-wave47-1214.md:133,161-162`, 2026-12-15).

### Carrier tips and the arrival spread (tier M, 10/13 readable)

| Seat | Carrier tip | Tip time | Land squash | Tip -> land (s) | Tip -> verdict (s) |
|---|---|---|---:|---:|---:|
| git15 | `40c45a0` | 2026-12-15T00:14:42Z | `c860111` 00:28:42Z | 840 | 994-1021 |
| git13 | `cdaea68` | 2026-12-15T00:15:26Z | `25462c9` 00:28:47Z | 801 | 950-977 |
| git17 | `c22bc00` | 2026-12-15T00:16:14Z | `539a19d` 00:28:50Z | 756 | 902-929 |
| git18 | `697d382` | 2026-12-15T00:16:22Z | `fd426d9` 00:28:52Z | 750 | 894-921 |
| git16 | `6b6db58` | 2026-12-15T00:17:10Z | `0602af3` 00:28:54Z | 704 | 846-873 |
| git14 | `36843eb` | 2026-12-15T00:17:58Z | `077e89b` 00:28:55Z | 657 | 798-825 |
| git19 | `d1461fa` | 2026-12-15T00:18:30Z | `03b1ba0` 00:28:57Z | 627 | 766-793 |
| git12 | `be76c64` | 2026-12-15T00:19:10Z | `9dbed18` 00:29:00Z | 590 | 726-753 |
| git20 | `2003615` | 2026-12-15T00:19:25Z | `a765c03` 00:29:02Z | 577 | 711-738 |
| git11 | `a1cd119` | 2026-12-15T00:20:30Z | `9f8ddf0` 00:29:08Z | 518 | 646-673 |

The ten readable carrier tips are 348 s (5.80 min) apart, while their land squashes span 26 s within the wave (00:28:42-00:29:08Z) and their verdicts fall inside 27 s. Tip→land spans 518-840 s (median 680.5 s, mean 682.0 s, n=10, max/min 1.62x). The tight 27 s verdict cluster therefore conceals at least a 5.80 min arrival spread across the rows it contains; cluster width is not a measure of seat finishing synchrony. Tips for git1, git8 and git31 are NIC (3/13), so the full spread is a lower bound — though on wave-47 the same exercise found a 31.88 min spread on only 2 readable tips, so the bound can be loose in either direction.

### Cross-wave hub condensation (dated comparators)

| Wave | n | Hub span | span/(n-1) | Source |
|---|---:|---:|---:|---|
| wave-28 | 16 | 52 s | 3.467 s/verdict | `studies/git31-verdict-cluster-timing-wave28-1214.md:68` |
| wave-30 | 7 | 20 s | 3.333 s/verdict | `studies/git17-verdict-cluster-timing-wave30-1214.md:52-56` |
| wave-39 | 4 | 8 s | 2.667 s/verdict | `studies/git31-verdict-cluster-timing-wave39-1214.md:55,112` |
| wave-46 | 11 | 25 s | 2.500 s/verdict | `studies/git31-verdict-cluster-timing-wave46b-1214.md:57` |
| wave-47 | 5 | 9 s | 2.250 s/verdict | `studies/git31-verdict-cluster-timing-wave47-1214.md:86-92` |
| wave-49 | 13 | 27 s | **2.250 s/verdict** | this file |

The six dated waves span 2.25-3.47 s/verdict, all well under the 120 s break. Wave-49 **ties** wave-47 as tightest — the monotone fall hypothesised on wave-47 (3.47 → 3.33 → 2.67 → 2.50 → 2.25) does not continue: at n=13 the same 2.25 s/verdict recurs. Plateau at 2.25 s/verdict, on a much larger n, is the updated read; with mixed tiers per wave this still is not a proven trend in either direction.

### Inter-batch rhythm (tier B/M)

| Edge | Value |
|---|---:|
| wave-47 land end (23:58:54Z) -> intervening batch land start (00:13:39Z) | 885 s |
| intervening batch land end (00:13:48Z) -> wave-49 land start (00:28:39Z) | 891 s |
| wave-47 land end -> wave-49 land start (total, land clock) | 1785 s (29.75 min) |
| wave-47 verdict end (00:01:26Z) -> wave-49 verdict start (00:31:16Z) | 1790 s (29.83 min) |

The intervening batch is 7 first-parent commits in 9 s (gaps 1, 2, 1, 1, 3, 1 s; median 1.0 s, condensation 1.5 s/commit), so the ~29.8 min wave-47→wave-49 interval is two ~888 s land-clock steps, not one idle gap. The two clocks agree on the total within 5 s (1785 s land vs 1790 s verdict) even though they disagree by 128-184 s on the within-batch posting leg. The intervening batch's own hub window is NIC, so no verdict-clock edge through it is stateable.

## Findings

F1. **Wave-49 is one verdict cluster of 13 in 27 s, at 2.25 s/verdict.** The hub window 00:31:16-43Z is well under the 120 s break, so at the cluster rule it is a single cluster. Per-row hub seconds, median/max gap (point values), max-gap position and CV are NIC on the hub clock; only n, span, the derived cadence and the conditional bounds are stateable (tier B + proven math).

F2. **The verdict cluster is the second of two clusters, separated by a 128-184 s posting leg.** The thirteen land squashes on main run 00:28:39-29:08Z (n=13, 29 s, gaps 1-6 s, median 2.0 s, mean 2.42 s, CV 0.520, max gap 6 s at the tail); the thirteen hub verdicts run 00:31:16-43Z (27 s). The leg is [128,184] s for any pairing, above the 120 s break, so wave-49 is two clusters. This is the third wave in a row (46: [152,208] s, 47: [143,167] s, 49: [128,184] s) where both stages are measurable in-clone, and wave-49's bracket nests inside the established [126,208] s band.

F3. **Unlike wave-47, the land-set mapping here is row-id named, not inferred.** Each land squash subject carries its row id (13/13), each is an ancestor of HEAD (13/13), and the 13 are consecutive on the first-parent chain with no other main commit interleaved. Off-main carrier tips falling inside the span (git30 at 00:28:44Z) are excluded by ancestry, which is checkable — the wave-47 "latest squash per seat" inference and its priced counter-case do not arise here. The one form caveat is git1's subject ("SL-C CHECK"), included on row id, not title.

F4. **A tight verdict cluster does not mean the seats finished together.** Filed times span 74.43 min; the 10 readable carrier tips span 348 s (5.80 min) while their land squashes span 26 s and their verdicts 27 s; tip→land is 518-840 s (median 680.5 s, n=10). The 27 s cluster is manufactured by the lander's posting loop, not by synchronized seat completion. With 3/13 tips NIC the true arrival spread is >=5.80 min.

F5. **Hub condensation has plateaued at 2.25 s/verdict.** Wave-49 (n=13, 27 s) exactly ties wave-47 (n=5, 9 s) as the tightest dated wave, breaking the strict monotone fall hypothesised after wave-47. Six dated waves span 2.25-3.47 s/verdict. Any claim of continued tightening needs a wave below 2.25 s/verdict at comparable n and tier; none exists yet.

F6. **Batch rhythm is ~888 s per land step, ~29.8 min over two steps.** Wave-47→intervening is 885 s and intervening→wave-49 is 891 s on the land clock (6 s apart); the summed land interval (1785 s) and the verdict interval (1790 s) agree within 5 s. The intervening 7-commit batch (00:13:39-48Z, 9 s wide) has no study and no hub window in this brief, so it is evidence for the rhythm and a limit on any verdict-clock claim through it.

F7. **Carrier-tip readability improved to 10/13 (wave-47: 2/5).** The method changed as much as the wave: tips are read from `burst/t_<row>` branch heads, which catches git13's tip (`cdaea68`) whose subject carries no row id. Readability is a clone/refs property, not a wave property; git1, git8 and git31 tips remain NIC here.

## Ranked recipe: verdict-cluster timing rule for two-stage waves

Weights: evidence strength 0.40, measurability 0.25, cost 0.20, misreading risk (5 = safest) 0.15. Scores 1-5.

| Rank | Rule | Evidence | Meas. | Cost | Risk | Weighted |
|---|---|---|---|---|---|---:|
| 1 (WINNER) | **Read a wave as two clusters: land squashes, then hub verdicts, with the leg between.** Fix the land set by row id in subject + ancestor of HEAD + first-parent consecutiveness, and search the git log from at least 4 min before the hub window, not only inside it. Deciding numbers: wave-49 land 00:28:39-29:08Z (n=13, 29 s) -> verdict 00:31:16-43Z (n=13, 27 s), leg [128,184] s; wave-47 leg [143,167] s; wave-46 leg [152,208] s (all measured 2026-12-15). | 5 | 5 | 5 | 4 | **4.85** |
| 2 | **Quote the verdict cluster as n + span + span/(n-1) plus conditional gap bounds only when per-row hub seconds are NIC.** Deciding numbers: wave-49 13 verdicts in 27 s = 2.25 s/verdict; mean gap exactly 2.25 s, median in [0, 3.86] s, max gap in [2.25, 27] s (12 gaps summing to 27 s, proven math); point median/CV NIC because `notes_of` drops the event `at`. | 4 | 5 | 5 | 4 | **4.45** |
| 3 | **Never infer seat synchrony from a tight verdict cluster; report the filed spread and carrier-tip spread where readable.** Deciding numbers: filed spread 74.43 min and tip spread 348 s (10/13 readable) vs 27 s verdict span; tip→land median 680.5 s, range 518-840 s (2026-12-15). | 5 | 3 | 4 | 5 | **4.30** |
| 4 (REJECTED) | **Treat the git clock as quiet because no commit sits inside the hub window.** Refuted: three waves running (46/47/49) carry a land cluster 128-208 s before the hub window; wave-49 has exactly 0 commits inside [00:31:16Z, 00:31:43Z] and a full 13-commit land cluster ending 128 s before it. The empty window is the posting leg, not an absent land. | 1 | 5 | 5 | 2 | **2.95** |
| 5 (REJECTED) | **Publish per-row hub gaps, a land↔verdict pairing, or a continued-tightening trend.** Refuted: per-row hub seconds NIC, so only the [128,184] s bracket is exact; and wave-49 ties wave-47 at 2.25 s/verdict rather than falling below it. | 1 | 1 | 5 | 1 | **1.80** |

Winner: rule 1. It is the only rule that reads both measurable stages and names the leg between them; rules 2-3 are its reporting companions. Measurable check for a follow-up row: on the next wave, search `git log --all` from 5 min before the hub window to 1 min after, form land clusters on the first-parent chain at the 120 s rule, and re-check the leg bracket against [126,208] s observed across waves 33/39/46/47/49; if a wave shows a leg whose bracket lies wholly above 208 s or below 126 s, re-price rule 1. Also re-check the ~888 s land-step rhythm (885 s and 891 s here) against the next two land clusters.

## Limits / unscanned scope

- **Per-row hub verdict seconds are NIC.** `burst/supervisor.py:102-106` `notes_of` returns only `{by, note}` and drops the event `at`; no board export is in this clone. Median/max gap point values, max-gap position, CV and per-row hub order are unscanned; only n, span, derived cadence and conditional bounds are stated.
- **Per-row land↔verdict pairing is NIC.** The [128,184] s leg is an exact bracket for any pairing, not per-row values. A row could pair across the bracket; the bound still holds.
- **Carrier tips are 10/13.** git1, git8 and git31 have no `burst/t_<row>` ref in this clone; their tip→land legs are unscanned, so the 348 s spread and the 680.5 s median are bounds over the readable subset, not the cohort.
- **The intervening batch is land-clock only.** The 7 commits at 00:13:39-48Z are measured on main, but their hub verdict window is not in this brief and no wave-48 study exists in-clone; whether the lander posted them as one verdict cluster, and when, is unscanned. It is never named "wave-48" in this file for exactly that reason.
- **Land-cluster membership uses ancestry, not time alone.** Off-main commits sit inside the land span (git30 tip at 00:28:44Z, same second as the git8 squash) and just after it (git23 00:29:16Z, git22 00:29:27Z, neither an ancestor of HEAD). A time-window-only read of `git log --all` would mix tips into the cluster; the stats here are for the 13 ancestor squashes only.
- **Conditional bounds assume the brief window is first-to-last.** Mean/median/max-gap intervals assume 00:31:16Z and 00:31:43Z are the first and last verdict times. If the window is a rounded hub label instead, only the aggregate rate (0.481 verdicts/s) and the single-cluster inference survive.
- **Single morning, three batches.** Wave-49 is one 13-row batch; waves 46/47 are replicates from the same night (2026-12-14/15), and the cross-wave condensation series mixes tiers (git per-row on 28/39, hub aggregate on 30/46/47/49) and n, so neither the 2.25 s/verdict plateau nor the ~888 s rhythm is a proven constant.
- **External lander unscanned.** The burst lander implementation is not in this repo; queue citations describe the in-repo pass only.
- **Delivery form:** this file is the only change; the pre-existing harness `opencode.json` edit is restored before commit and is never staged.

## Sources (dated; reference date 2026-12-15)

Age classes per `tools/study_freshness_check.py` (60-day tool/data class, 2-year method class): tool rows within 60 days of 2026-12-15; method rows within 2 years; proven math flagged and excluded from the count.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | Brief of row `t_261215003728e7ed1c` (SL-GOAL fill13 cycle467, allocation git17 verdict-cluster-timing-wave49): 13 rows landed git at 2026-12-15T00:31:16-43Z, seats git1,8,11,12,13,14,15,16,17,18,19,20,31, proofs PASS; probe claimed15/todo24/blocked15, zero-open seats = the 13; scoped landed >=1914 (13 new since 2026-12-15T00:27:29Z) | 2026-12-15 | tool (board relay) | Batch definition, hub window, n, proofs |
| S2 | `git log --all` + `git merge-base --is-ancestor` + first-parent chain at HEAD `9f8ddf0` (2026-12-15T00:29:08Z), 282 refs, measured 2026-12-15: wave-49 land squashes `49b5c05` 00:28:39Z … `9f8ddf0` 00:29:08Z (table above); ancestors of HEAD 13/13; row id in subject 13/13; author time == committer time 13/13; consecutive on first-parent | 2026-12-15 | tool (git measurement) | Land cluster rows, gaps, span, CV, condensation |
| S3 | All-refs commit-time scan measured 2026-12-15: 0 commit objects with committer time in [2026-12-15T00:31:16Z, 2026-12-15T00:31:43Z]; `git fsck --unreachable` = 0 lines | 2026-12-15 | tool (git measurement) | No commit in the hub verdict window; two-stage separation |
| S4 | First-parent chain before the wave-49 segment, measured 2026-12-15: intervening batch `474225f` 00:13:39Z … `6a29207` 00:13:48Z (n=7, 9 s), preceded by Feed `67b8b52` 00:08:21Z; no `wave48` subject or study file in-clone | 2026-12-15 | tool (git measurement) | Intervening batch, ~888 s land-step rhythm |
| S5 | Branch heads `burst/t_<row>` measured 2026-12-15: 10/13 readable — `40c45a0` git15 00:14:42Z, `cdaea68` git13 00:15:26Z, `c22bc00` git17 00:16:14Z, `697d382` git18 00:16:22Z, `6b6db58` git16 00:17:10Z, `36843eb` git14 00:17:58Z, `d1461fa` git19 00:18:30Z, `be76c64` git12 00:19:10Z, `2003615` git20 00:19:25Z, `a1cd119` git11 00:20:30Z; git1/git8/git31 no ref | 2026-12-15 | tool (git measurement) | Carrier-tip spread 10/13, tip→land median |
| S6 | `studies/git31-verdict-cluster-timing-wave47-1214.md:66-73,86-92,111-112,133` (wave-47 two-cluster leg [143,167] s, wave-46 replicate [152,208] s, condensation 2.250 s/verdict, carrier spread 1913 s on 2/5 tips), 2026-12-15 | 2026-12-15 | method | Two-cluster precedent, leg band, condensation comparator |
| S7 | `studies/git17-verdict-cluster-timing-wave46-1214.md` (this seat's wave-46 read: hub-only 25 s window, conditional gap bounds method, clone-scoped quiet spans), 2026-12-14 | 2026-12-14 | method | Conditional-bounds method, same-seat precedent |
| S8 | `studies/git31-verdict-cluster-timing-wave39-1214.md:55,112` (wave-39 4 landings, hub span 8 s, 2.667 s/verdict) and `studies/git31-verdict-cluster-timing-wave28-1214.md:68` (wave-28 16 landings, 52 s, 3.467 s/verdict), 2026-12-14 | 2026-12-14 | method | Cross-wave condensation series |
| S9 | `studies/git17-verdict-cluster-timing-wave30-1214.md:52-56` (wave-30 n=7, hub span 20 s, 3.333 s/verdict, per-row NIC), 2026-12-14 | 2026-12-14 | method | Cross-wave condensation, NIC comparator |
| S10 | `studies/lander-wave-batching-1210.md:100-108` (cluster = maximal run gaps <=120 s; author==committer squash caveat checked), 2026-12-11 | 2026-12-11 | method | Cluster bands, committer-time caveat |
| S11 | `superleader/ready_note.py:96-103` (READY/LANDED/FIX kinds; branch+sha only for READY/LANDED, `parse` at 122-128) and `burst/supervisor.py:102-106` (`notes_of` drops event `at`), read 2026-12-15 | 2026-12-15 | tool (code) | Verdict vocabulary; why per-row hub seconds are NIC |
| S12 | `tools/study_freshness_check.py` (60-day tool / 2-year method classes; CLI; `tools/test_study_door.py` absent, `ls tools/` this run), read 2026-12-15 | 2026-12-15 | tool | Dated-source discipline, form note |

Dated tally: S1-S12 = 12 dated sources, 2026-12-11 to 2026-12-15, all inside the 60-day tool class and 2-year method class at reference date 2026-12-15. Proven math flagged and excluded from the count: medians/means of gap lists; CV = population standard deviation / mean; condensation = span/(n-1); rate = n/span; posting-leg bracket arithmetic; conditional median bound 27/7 s; tip→land arithmetic; and percentage/ratio conversions.

## CHECK

Brief CHECK: `test -f studies/git17-verdict-cluster-timing-wave49-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git17-verdict-cluster-timing-wave49-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git17-verdict-cluster-timing-wave49-1214.md --today 2026-12-15` (expect exit 0, no STALE line).

Suite: `python3 -m pytest -q` in this worktree, measured by the checker sub-agent — pass count carried on this row's RESULT line.

Scope: this row's committed diff is only `studies/git17-verdict-cluster-timing-wave49-1214.md`; the pre-existing harness `opencode.json` modification is restored before commit and is never staged.

## FILES

studies/git17-verdict-cluster-timing-wave49-1214.md (new, only changed file)

---

*Study conducted 2026-12-15, reference date 2026-12-15.*
