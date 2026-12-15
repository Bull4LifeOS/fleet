# git17 verdict-cluster-timing-wave51 1214: verdict cluster timing inside the wave-51 batch (hub 2026-12-15T01:02:25-01:03:16Z, 23 landings, 51 s)

Study date: 2026-12-15

Slug: `git17-verdict-cluster-timing-wave51-1214` · Seat: git17 · This row: `t_2612150112170b05d4` (SL-GOAL fill25 cycle470; allocation git17 verdict-cluster-timing-wave51; filed 2026-12-15T01:12:17Z, tier D) · Scope: the 23 rows that landed git at 2026-12-15T01:02:25-01:03:16Z hub plus git11, git28 routing-out — 25 seats emptied (git9, git11, git12, git13, git14, git16, git17, git18, git19, git20, git28, git31, git33, git34, git40, git41, git42, git43, git44, git45, git46, git47, git48, git49, git50; proofs PASS) — how the wave-51 verdicts cluster in time: how many clusters, their spans and cadence, the land-squash train that precedes them, the posting leg between the two, whether the tight cluster means the seats finished together, the inter-batch rhythm, and which clocks are measurable here versus NIC. Deliverable: this file only — question, method (row sets + time fields, bands), results table (n + medians/rates), ranked recipe with deciding numbers, limits/unscanned scope, >=5 dated citations.

FILES: studies/git17-verdict-cluster-timing-wave51-1214.md (new; this file only)

Stand-down (measured 2026-12-15 before this write): `studies/git17-verdict-cluster-timing-wave51-1214.md` absent; exact-slug search over `studies/` returns no such file, and the only wave-51 study already landed in this clone is `studies/git28-seat-claim-age-distribution-wave51b-1214.md` (a different facet, cited gap-only below). The pre-existing harness `opencode.json` modification (present before this row's first edit, measured 2026-12-15) is outside this brief, is restored before commit, and is never staged.

## STUDY note (FIRST-GO, written before the first body line)

- **ASKS:** One new file answering, with dated evidence and a ranked rule: inside the wave-51 batch (23 landings plus git11, git28 routing-out, 25 seats emptied at hub 2026-12-15T01:02:25-01:03:16Z), how are the verdicts clustered in time — how many clusters, spans, cadence, the land train before them, the leg between, whether the tight cluster proves seats finished together, the inter-batch rhythm, and which clocks are measurable versus NIC? Deliverable: this file only — question, method (row sets + time fields, bands), results table (n + medians/rates), ranked recipe with deciding numbers, limits/unscanned scope, >=5 dated citations.
- **BEST:** Extend, do not rebuild. The cluster rule (maximal run, gaps <=120 s) is owned by `studies/lander-wave-batching-1210.md:104-108` (2026-12-11); the two-cluster read (land squashes, then hub verdicts, with the posting leg between) was priced on waves 46/47/49, most fully in `studies/git17-verdict-cluster-timing-wave49-1214.md:77-85,104-126` (2026-12-15; leg [128,184] s, hub condensation 2.250 s/verdict, ~888 s land-step rhythm), itself extending `studies/git31-verdict-cluster-timing-wave47-1214.md:66-73` (2026-12-15). Gap owned here: wave-51 is the largest batch yet (n=23 verdicts), the first whose leg bracket's upper bound breaches the established [126,208] s band, and the first where the brief's landed count (23) and the in-clone train count (25) disagree — so the n-basis itself decides the condensation-plateau read. `studies/git28-seat-claim-age-distribution-wave51b-1214.md` (2026-12-15) already priced the 25-vs-23 train for claim ages; this file cites it gap-only and prices only the verdict-cluster facet.
- **DATA:** Measured 2026-12-15 in this worktree at HEAD `0497e03` (2026-12-15T01:43:42Z — committer time converted from 2026-12-14T20:43:42-05:00; 257 refs). Tier M: `git log --first-parent` + `git log --all` + `git merge-base --is-ancestor`. The wave-51 land train is the 25 consecutive first-parent main commits `f6dfc33` git11 00:58:43Z through `a2009ec` git33 01:00:15Z, one per brief seat, row id in the subject 25/25, ancestors of HEAD 25/25, author time == committer time 25/25. Zero commit objects (all refs) carry a committer time inside the hub window 01:02:25-01:03:16Z. Carrier tips (`burst/t_<row>` heads): readable 0/25. Tier B: hub window, n=23 landed + git11, git28 routing-out, probe counts from this brief. Tier D: row-id filing decode (chars 2-14 as YYMMDDHHMMSS UTC). Tier NIC: per-row hub seconds, per-row land<->verdict pairing, all 25 carrier tips, wave-50's hub window.
- **PLAN:** (1) stand-down above; (2) fix the wave-51 land train by row id + ancestry + first-parent consecutiveness and prove no commit inside the hub window; (3) tabulate land train rows (seat, hash, row id, filed, land) and burst stats on both subsets (n=25 train, n=23 landed); (4) compute hub verdict window stats and conditional gap bounds on the primary n=23 with the n=25 sensitivity; (5) compute the posting-leg bracket on both bases and check it against waves 46/47/49/50 and the [126,208] s band; (6) measure carrier-tip readability (0/25) and the filed spread; (7) inter-batch rhythm on the land clock through the wave-50 train; (8) ranked recipe with deciding numbers; (9) brief CHECK + freshness + full suite via the checker; (10) commit only this file by explicit path, restoring `opencode.json` first.
- **DONE-10/10:** file exists non-empty; brief CHECK dated-count >= 5; question / method (row sets + time fields + bands) / results table (n + medians/rates) / ranked recipe with deciding numbers / limits + unscanned scope all present with named seats and measured timestamps; `git status` shows only this study file; full suite green with pass count on the RESULT line.

Note on form: the kit preamble names `tools/test_study_door.py` as the FIRST-GO check; that path does not exist in this clone (measured 2026-12-15: `tools/` holds only `study_freshness_check.py`), so per in-tree precedent the embedded STUDY note plus the brief CHECK and `tools/study_freshness_check.py` are the operative checks; no door pass is claimed.

## Question

For the 23 rows the brief lists as landed git in the wave-51 window (hub 2026-12-15T01:02:25-01:03:16Z, proofs PASS) plus git11 and git28 routing-out — 25 seats emptied — how are those verdicts clustered in time: one cluster or several, how wide, how fast per verdict, what precedes and follows them, what leg separates the land from the verdict, does the tight cluster prove the twenty-five seats finished together, and what rhythm separates wave-51 from wave-49? A "verdict" here is the kit's own note vocabulary — READY/FIX at the gate, LANDED at the hub (`superleader/ready_note.py:96-103`, read 2026-12-15). The hub LANDED window is relayed (tier B); the git clock carries the land-squash commits (tier M), so wave-51 is read as two stages. All times UTC.

Bands, fixed before results (2026-12-15): cluster = maximal run whose successive gaps are all <=120 s (the `studies/lander-wave-batching-1210.md:104-108` rule, 2026-12-11); big cluster = n>=3; land cluster = maximal run of land-squash commits on main with gaps <=120 s; verdict cluster = the hub LANDED window; posting leg = last land -> first verdict (lower bound) and first land -> last verdict (upper bound), because per-row pairing is NIC; condensation = span/(n-1) seconds per item; rate = n/span; CV = population standard deviation / mean of the gap list (land train only, where per-row times exist); inter-batch idle = previous cluster end -> this cluster start.

## Method

Row sets and clocks, never conflated (all UTC; tier M = measured in-clone git, tier B = brief/hub relayed, tier D = row-id decode, tier NIC = not in clone):

- **Wave-51 verdict window (tier B, primary n=23):** hub 2026-12-15T01:02:25Z-01:03:16Z, n=23 rows landed (proofs PASS), plus git11 and git28 routing-out with no hub-landed flip counted. Span 51 s. Per-row hub second and per-row hub order are NIC. Probe context from the brief (2026-12-15): claimed19/todo8/blocked15, doubles git1, git2, git3, git10, git21, git24, git27, zero-open seats exactly the 25 above, scoped landed >=1937 (23 new since 2026-12-15T01:02:24Z). DECIDED: the verdict-window denominator is the brief's landed count n=23, because the hub window counts LANDED verdicts and the brief counts 23 of them; the in-clone train n=25 is priced alongside as the sensitivity (Limits). This is the mirror of `studies/git28-seat-claim-age-distribution-wave51b-1214.md:29` (2026-12-15), which priced its claim-age facet on primary n=25 — each facet takes the denominator its own clock counts, and both subsets are quoted wherever they differ.
- **Wave-51 land train (tier M, n=25; landed subset n=23):** the 25 land-squash commits on main whose subjects carry each brief seat's row id, each an ancestor of HEAD, author time == committer time 25/25. On the first-parent chain of HEAD they are consecutive: `f6dfc33` git11 00:58:43Z (`t_2612150037185f5859`, routing-out) through `a2009ec` git33 01:00:15Z (`t_261214233702a798a0`); full table in Results. Span 92 s (n=25) or 85 s (n=23, train minus the first two commits git11 `f6dfc33` and git28 `58b0371`). No commit object exists inside the hub window: 0 of all `git log --all` committer times fall in [01:02:25Z, 01:03:16Z] (measured 2026-12-15), so the two stages cannot be the same commits.
- **Wave-50 train (tier M land only, for rhythm):** the 10 first-parent main commits 00:43:57-00:44:16Z (n=10, 19 s) whose seats are exactly the wave-50 brief's zero-open list (`studies/git23-verdict-wave50-ordering-1214.md:29,45-56`, 2026-12-15). Its hub verdict window was not relayed in its brief, so wave-50 contributes land-clock rhythm and an NIC leg row, never a verdict condensation.
- **Carrier-tip set (tier M, 0/25 readable):** no `burst/t_<row>` ref exists for any wave-51 row in this clone, and `git log --all` finds exactly one commit naming each row — its land squash (25/25 verified this run, 2026-12-15). The 10 `burst/` refs present are cycle470 refill rows filed 2026-12-15T01:12Z, none of them a wave-51 row. Tip->land legs are therefore entirely NIC this wave (contrast wave-49's 10/13, measured at its train tip).
- **Filed time (tier D):** row-id decode, chars 2-14 as YYMMDDHHMMSS UTC. Used only for batch composition and the synchrony spread, not for a cycle-time claim (git11/git12's allocation). My own row `t_2612150112170b05d4` decodes to 2026-12-15T01:12:17Z — a post-wave-51 refill (541 s after the hub window end), excluded from the wave-51 cohort.
- **Tier NIC:** per-row hub verdict seconds (`burst/supervisor.py:102-106` `notes_of` returns only `{by, note}` and drops the event `at`, re-read 2026-12-15); per-row land<->verdict pairing; all 25 carrier tips; wave-50's hub window; any board export (none in clone).

Derived fields: land-train gap = successive squash difference; span = last minus first; condensation = span/(n-1); rate = n/span; CV = pstdev/mean; posting leg = [last land -> first verdict, first land -> last verdict]; bracket width = land span + hub span (identity, priced below). Bands are applied only where per-row times exist; the hub window gets n + span + condensation plus conditional gap bounds (proven math over n-1 non-negative gaps summing to 51 s: for n=23, mean exactly 51/22 s, median in [0, 51/12] s, max gap in [51/22, 51] s).

## Results

### Wave-51 land train (tier M, measured 2026-12-15, HEAD `0497e03`; * = routing-out per brief, tier B)

| Seat | Hash | Row id | Filed (tier D, UTC) | Land squash (UTC) |
|---|---|---|---|---|
| git11 * | `f6dfc33` | `t_2612150037185f5859` | 2026-12-15T00:37:18Z | 2026-12-15T00:58:43Z |
| git28 * | `58b0371` | `t_261215002723052c7a` | 2026-12-15T00:27:23Z | 2026-12-15T00:58:47Z |
| git13 | `48f8ac5` | `t_2612150037211745cf` | 2026-12-15T00:37:21Z | 2026-12-15T00:58:50Z |
| git14 | `5ec2126` | `t_2612150037238b1c81` | 2026-12-15T00:37:23Z | 2026-12-15T00:58:53Z |
| git19 | `d6922bf` | `t_261215003731adebea` | 2026-12-15T00:37:31Z | 2026-12-15T00:58:58Z |
| git17 | `85cc970` | `t_261215003728e7ed1c` | 2026-12-15T00:37:28Z | 2026-12-15T00:59:01Z |
| git18 | `c7e7b33` | `t_2612150037290b1199` | 2026-12-15T00:37:29Z | 2026-12-15T00:59:04Z |
| git16 | `8f2214c` | `t_261215003726e4f76a` | 2026-12-15T00:37:26Z | 2026-12-15T00:59:06Z |
| git20 | `aca5cf2` | `t_261215003732687676` | 2026-12-15T00:37:32Z | 2026-12-15T00:59:07Z |
| git47 | `745d7ce` | `t_26121423271997031f` | 2026-12-14T23:27:19Z | 2026-12-15T00:59:09Z |
| git41 | `f3b4461` | `t_2612142241469b245b` | 2026-12-14T22:41:46Z | 2026-12-15T00:59:11Z |
| git44 | `339b88a` | `t_2612150027280b9d1c` | 2026-12-15T00:27:28Z | 2026-12-15T00:59:13Z |
| git43 | `c869ea9` | `t_261214231248a7133f` | 2026-12-14T23:12:48Z | 2026-12-15T00:59:16Z |
| git42 | `750f24c` | `t_2612142312465fcfab` | 2026-12-14T23:12:46Z | 2026-12-15T00:59:18Z |
| git45 | `0ebc5e6` | `t_26121422540849c5fb` | 2026-12-14T22:54:08Z | 2026-12-15T00:59:20Z |
| git50 | `80eb215` | `t_261214231249dd17e0` | 2026-12-14T23:12:49Z | 2026-12-15T00:59:23Z |
| git46 | `75501aa` | `t_26121422414833a36f` | 2026-12-14T22:41:48Z | 2026-12-15T00:59:40Z |
| git31 | `f742805` | `t_261215003734384648` | 2026-12-15T00:37:34Z | 2026-12-15T00:59:51Z |
| git48 | `bbac840` | `t_261214225409896a34` | 2026-12-14T22:54:09Z | 2026-12-15T00:59:58Z |
| git49 | `1b2efb3` | `t_261214232721c470ef` | 2026-12-14T23:27:21Z | 2026-12-15T01:00:01Z |
| git12 | `0649f6c` | `t_2612150037191f1c4d` | 2026-12-15T00:37:19Z | 2026-12-15T01:00:06Z |
| git9 | `4156c46` | `t_261214221150cf6670` | 2026-12-14T22:11:50Z | 2026-12-15T01:00:08Z |
| git34 | `69fdced` | `t_2612150027278d565b` | 2026-12-15T00:27:27Z | 2026-12-15T01:00:10Z |
| git40 | `615dfcf` | `t_261214232718df9c3b` | 2026-12-14T23:27:18Z | 2026-12-15T01:00:13Z |
| git33 | `a2009ec` | `t_261214233702a798a0` | 2026-12-14T23:37:02Z | 2026-12-15T01:00:15Z |

Burst card (n=25 train): span 92 s, gaps 4, 3, 3, 5, 3, 3, 2, 1, 2, 2, 2, 3, 2, 2, 3, 17, 11, 7, 3, 5, 2, 2, 3, 2 s, median 3.0 s, mean 3.83 s, max 17 s (16th gap, between git50 at 00:59:23Z and git46 at 00:59:40Z), CV 0.893, condensation 3.83 s/commit, rate 0.272 commits/s. One cluster at the <=120 s rule — and also at >30 s sensitivity (max gap 17 s). Landed subset (n=23, train minus git11/git28): span 85 s (00:58:50-01:00:15Z), gaps 3, 5, 3, 3, 2, 1, 2, 2, 2, 3, 2, 2, 3, 17, 11, 7, 3, 5, 2, 2, 3, 2 s, median 3.0 s, mean 3.86 s, CV 0.924, condensation 3.86 s/commit, rate 0.271 commits/s. At >5 s sensitivity the n=25 train splits into 4 runs (n=16 in 40 s, then singletons git46 and git31 across the 17 s and 11 s gaps, then n=7 in 17 s): the train's cadence visibly slows after its 16th commit, a shape no earlier wave priced at this n shows — but it remains one cluster under the 120 s rule. The 25 squashes are 92 s wide although the 25 rows were filed across 145.73 min (2026-12-14T22:11:50Z git9 to 2026-12-15T00:37:34Z git31): the land train is the lander's cadence, not the seats' filing order.

### Wave-51 verdict window (tier B, brief-relayed; primary n=23)

| Field | Value (n=23 landed) | Sensitivity (n=25 train seats) | Tier |
|---|---|---|---|
| n (rows) | 23 | 25 | B |
| Hub window | 2026-12-15T01:02:25Z-01:03:16Z | same | B |
| Span | 51 s | 51 s | B |
| Condensation span/(n-1) | 2.318 s/verdict | 2.125 s/verdict | B(derived) |
| Rate | 0.451 verdicts/s | 0.490 verdicts/s | B(derived) |
| Clusters at >120 s rule | 1 cluster, n=23, span 51 s | 1 cluster | B+inference |
| Mean gap (conditional on window = first-to-last) | 2.318 s exactly | 2.125 s exactly | proven math |
| Median gap (conditional bound) | in [0, 4.25] s | in [0, 3.92] s | proven math |
| Max gap (conditional bound) | in [2.318, 51] s | in [2.125, 51] s | proven math |
| Max-gap position, CV | NIC | NIC | - |

### The posting leg between the two clusters (derived, no per-row pairing)

| Wave | Land cluster | Verdict cluster | Posting leg | Lower bound |
|---|---|---|---|---:|
| wave-46 | 2026-12-14T23:28:52-29:23Z (n=11, 31 s) | 23:31:55-23:32:20Z (n=11, 25 s) | [152, 208] s | 152 s |
| wave-47 | 23:58:39-23:58:54Z (n=5, 15 s) | 2026-12-15T00:01:17-00:01:26Z (n=5, 9 s) | [143, 167] s | 143 s |
| wave-49 | 00:28:39-00:29:08Z (n=13, 29 s) | 00:31:16-00:31:43Z (n=13, 27 s) | [128, 184] s | 128 s |
| wave-50 | 00:43:57-00:44:16Z (n=10, 19 s) | NIC (no hub window relayed) | NIC | NIC |
| wave-51 (n=23) | 00:58:50-01:00:15Z (n=23, 85 s) | 01:02:25-01:03:16Z (n=23, 51 s) | **[130, 266] s** | **130 s** |
| wave-51 (n=25 sens.) | 00:58:43-01:00:15Z (n=25, 92 s) | 01:02:25-01:03:16Z | [130, 273] s | 130 s |

For wave-51 (primary n=23) the lower bound is last land 01:00:15Z -> first verdict 01:02:25Z = 130 s; the upper is first landed-subset land 00:58:50Z -> last verdict 01:03:16Z = 266 s. Any land<->verdict pairing falls inside [130,266] s, so the bracket is exact without per-row hub seconds. The leg exceeds the 120 s break, so at the cluster rule wave-51 is **two** clusters, not one — the fourth consecutive wave readable this way (46, 47, 49, 51; wave-50 NIC). Wave-51 is the first wave whose bracket **upper bound breaches** the [126,208] s band of waves 33/39/46/47/49 (by 58 s at n=23), while its lower bound (130 s) sits inside the band and inside the dated lower-bound series 152, 143, 128, 130 s. The breach is arithmetic, not a longer leg: bracket width = land span + hub span = 85 + 51 = 136 s (266-130), and wave-51's spans are the widest priced yet (85 s land vs 29-31 s on waves 46/49; 51 s hub vs 25-27 s). The wave-49 re-price trigger — a leg bracket lying *wholly* above 208 s — is **not** met (130 <= 208); what wave-51 adds is that the upper bound can no longer be quoted as a leg measurement at large n. Sources: `studies/git17-verdict-cluster-timing-wave49-1214.md:79-85` (2026-12-15) for waves 46/47/49; `studies/git23-verdict-wave50-ordering-1214.md:15,104-114` (2026-12-15) for wave-50 NIC; `studies/git28-seat-claim-age-distribution-wave51b-1214.md:32,67` (2026-12-15) for the [130,273] s n=25 bracket, replicated here.

### Carrier tips and the arrival spread (tier M, 0/25 readable)

No carrier-tip table is stateable for wave-51: 0/25 rows have a `burst/t_<row>` ref in this clone and exactly one commit in `git log --all` names each row (its squash), measured 2026-12-15 at HEAD `0497e03` (01:43:42Z), roughly 44 min after the train ended. Wave-49 measured 10/13 tips at its train tip (`studies/git17-verdict-cluster-timing-wave49-1214.md:87-102`, 2026-12-15); wave-50 measured 0/10 at six cycle469 refills' HEAD (`studies/git23-verdict-wave50-ordering-1214.md:15,33`, 2026-12-15). Tip readability is therefore a property of when and where the clone is read, not of the wave — the arrival-spread leg (tip->land, tip->verdict) is NIC for wave-51 and the filed spread below is the only synchrony evidence. Filed spread: 145.73 min across the 25 rows (2026-12-14T22:11:50Z-2026-12-15T00:37:34Z, tier D), against a 92 s land train and a 51 s verdict window.

### Cross-wave hub condensation (dated comparators)

| Wave | n | Hub span | span/(n-1) | Source |
|---|---:|---:|---:|---|
| wave-28 | 16 | 52 s | 3.467 s/verdict | `studies/git31-verdict-cluster-timing-wave28-1214.md:68` |
| wave-30 | 7 | 20 s | 3.333 s/verdict | `studies/git17-verdict-cluster-timing-wave30-1214.md:52-56` |
| wave-39 | 4 | 8 s | 2.667 s/verdict | `studies/git31-verdict-cluster-timing-wave39-1214.md:55,112` |
| wave-46 | 11 | 25 s | 2.500 s/verdict | `studies/git31-verdict-cluster-timing-wave46b-1214.md:57` |
| wave-47 | 5 | 9 s | 2.250 s/verdict | `studies/git31-verdict-cluster-timing-wave47-1214.md:86-92` |
| wave-49 | 13 | 27 s | 2.250 s/verdict | `studies/git17-verdict-cluster-timing-wave49-1214.md:106-115` |
| wave-50 | 10 | NIC | NIC (land condensation 19/9 = 2.111 s/commit, tier M, not hub) | `studies/git23-verdict-wave50-ordering-1214.md:104-114` |
| wave-51 | 23 | 51 s | **2.318 s/verdict** | this file |

Seven dated hub waves span 2.25-3.47 s/verdict, all well under the 120 s break. Wave-51 at the primary n=23 (2.318 s/verdict) sits just above the 2.250 plateau of waves 47/49 — the plateau holds, loosely. The sensitivity is the deciding trap: at n=25 the same 51 s window reads 2.125 s/verdict, *below* the plateau, and would falsely announce resumed tightening. The n-basis (brief landed count vs train seats) decides which read is true; tier-B n=23 is the count the window itself contains.

### Inter-batch rhythm (tier M land clock; tier B verdict clock where relayed)

| Edge | Value |
|---|---:|
| wave-49 land end (00:29:08Z) -> wave-50 train start (00:43:57Z) | 889 s |
| wave-50 land end (00:44:16Z) -> wave-51 train start (00:58:43Z) | 867 s |
| wave-49 land end -> wave-51 land start (total, land clock) | 1775 s (29.58 min) |
| wave-49 verdict end (00:31:43Z) -> wave-51 verdict start (01:02:25Z) | 1842 s (30.70 min, two steps, wave-50 window NIC) |

The two land-clock steps (889 s, 867 s; mean 878 s, 22 s apart) continue the ~888 s cadence priced on waves 47->intervening->49 (885 s, 891 s; `studies/git17-verdict-cluster-timing-wave49-1214.md:119-126`, 2026-12-15): four consecutive steps now read 885, 891, 889, 867 s. Wave-50 is a named batch here (seat-set match + its own study), not an anonymous intervening batch, so both edges are stateable on the land clock; the verdict-clock edge through wave-50 remains NIC because its hub window was never relayed.

## Findings

F1. **Wave-51 is one verdict cluster of 23 in 51 s, at 2.318 s/verdict (primary n=23).** The hub window 01:02:25-01:03:16Z is well under the 120 s break, so at the cluster rule it is a single cluster — the largest-n hub cluster priced in this series. Per-row hub seconds, median/max gap point values, max-gap position and CV are NIC on the hub clock; only n, span, the derived cadence and the conditional bounds are stateable (tier B + proven math).

F2. **The verdict cluster is the second of two clusters, separated by a 130-266 s posting leg whose upper bound first breaches the [126,208] s band.** The land train runs 00:58:50-01:00:15Z on the landed subset (n=23, 85 s, gaps 1-17 s, median 3.0 s, mean 3.86 s, CV 0.924); the hub verdicts run 01:02:25-01:03:16Z (51 s). Lower bound 130 s continues the dated series 152, 143, 128, 130 s; the upper bound's breach is span arithmetic (width = 85 + 51 = 136 s), not evidence the leg itself lengthened. This is the fourth wave readable as two clusters (46, 47, 49, 51; 50 NIC), and the first where quoting the upper bound as a leg length would mislead.

F3. **The n-basis decides the plateau read.** At the brief's landed n=23, wave-51 condensation is 2.318 s/verdict — just above the 2.250 s/verdict plateau of waves 47 (n=5) and 49 (n=13), so the plateau holds loosely at the largest n yet. At the train-seat n=25 it is 2.125 s/verdict, below the plateau, which would falsely claim resumed tightening. Any condensation quote that does not name its n-basis is ambiguous by exactly this margin at wave-51.

F4. **The land train is one cluster at the 120 s rule but visibly two-speed inside.** Gaps run 1-5 s for the first 16 commits (40 s, median 3.0 s, mean 2.67 s), then 17 s, 11 s, 7 s, then 2-5 s to the tail (CV 0.893 at n=25, 0.924 at n=23 — above wave-49's 0.520 and wave-7's 0.824). At >5 s sensitivity the train is 4 runs (16 / 1 / 1 / 7); at >30 s and >120 s it is one. Cluster membership at the owned 120 s rule is unchanged; the internal slowdown is a cadence detail the lander loop, not the seats, produced.

F5. **A tight verdict cluster does not mean the seats finished together — wave-51's exhibit is stronger than wave-49's.** Filed times span 145.73 min (2026-12-14T22:11:50Z git9 to 2026-12-15T00:37:34Z git31), double wave-49's 74.43 min, across eight filing fills (priced by `studies/git28-seat-claim-age-distribution-wave51b-1214.md:69-82`, 2026-12-15). Those 145.73 min collapse into a 92 s land train and a 51 s verdict window. The cluster is manufactured by the lander's posting loop; with carrier tips 0/25 readable this wave, the filed spread is the only synchrony evidence and it refutes synchrony outright.

F6. **Batch rhythm holds at ~878 s per land step, now over four consecutive steps.** Wave-49->50 is 889 s and wave-50->51 is 867 s on the land clock (mean 878 s), against 885 s and 891 s for the two steps into wave-49 (2026-12-15). All four steps lie in [867,891] s. The verdict clock cannot be priced through wave-50 (its window is NIC), so the rhythm claim is land-clock only.

F7. **Carrier-tip readability collapsed to 0/25 at this measurement.** Wave-49 read 10/13 tips at its train tip; wave-51 reads none, 44 min after its train, in a clone whose only `burst/` refs are the cycle470 refills. The tip clock is a clone-state property (which refs survive to measurement time), so a verdict-cluster read taken late must price the synchrony question on filed times alone — as here — and say so.

## Ranked recipe: verdict-cluster timing rule for two-stage waves

Weights: evidence strength 0.40, measurability 0.25, cost 0.20, misreading risk (5 = safest) 0.15. Scores 1-5.

| Rank | Rule | Evidence | Meas. | Cost | Risk | Weighted |
|---|---|---|---|---|---|---:|
| 1 (WINNER) | **Read a wave as two clusters: land train, then hub verdicts, with the leg between — and quote the leg's LOWER bound as the comparable scalar across waves.** Fix the land set by row id in subject + ancestor of HEAD + first-parent consecutiveness, and search the git log from at least 4 min before the hub window, not only inside it. Deciding numbers: wave-51 land 00:58:50-01:00:15Z (n=23, 85 s) -> verdict 01:02:25-01:03:16Z (n=23, 51 s), leg [130,266] s, lower bound 130 s continuing the series 152 (wave-46), 143 (wave-47), 128 (wave-49) s (all measured 2026-12-15); the upper bound is span-contaminated (width = land span + hub span = 136 s here) and first breached 208 s this wave. | 5 | 5 | 5 | 4 | **4.85** |
| 2 | **Quote the verdict cluster as n + span + span/(n-1) plus conditional gap bounds, naming the n-basis (brief landed count vs train seats) every time.** Deciding numbers: wave-51 primary n=23 gives 2.318 s/verdict (mean gap exactly 2.318 s, median in [0, 4.25] s, max gap in [2.318, 51] s, 22 gaps summing to 51 s, proven math); the n=25 sensitivity gives 2.125 s/verdict and flips the plateau verdict — quote the basis or the number is meaningless. Point median/CV remain NIC because `notes_of` drops the event `at`. | 5 | 5 | 5 | 4 | **4.85** |
| 3 | **Never infer seat synchrony from a tight verdict cluster; report the filed spread (and the carrier-tip spread where readable at measurement time).** Deciding numbers: filed spread 145.73 min (2026-12-15, tier D) vs 51 s verdict span and 92 s land train; carrier tips 0/25 readable this run, so the filed spread is the whole synchrony evidence and it refutes synchrony. | 5 | 4 | 5 | 5 | **4.75** |
| 4 (REJECTED) | **Treat the git clock as quiet because no commit sits inside the hub window, or quote the leg's upper bound as the leg length.** Refuted: four waves (46/47/49/51) carry a land train 128-266 s before the hub window with exactly 0 commits inside the window; and wave-51's upper bound (266 s) exceeds every prior upper bound only because its spans are widest (85 + 51 s), while its lower bound (130 s) is unremarkable in series. | 1 | 5 | 5 | 2 | **2.95** |
| 5 (REJECTED) | **Publish per-row hub gaps, a land<->verdict pairing, hub order, or a plateau-break/tightening claim on the wrong n-basis.** Refuted: per-row hub seconds NIC, so only the [130,266] s bracket is exact; and the apparent break below 2.250 s/verdict at n=25 (2.125) is a denominator artefact — at the window's own n=23 the value is 2.318 s/verdict, above the plateau. | 1 | 1 | 5 | 1 | **1.80** |

Winner: rule 1 (tied with rule 2 at 4.85; rule 1 ranks first because it is the read the others report on, and its lower-bound scalar is what survives wave-51's span growth). Measurable check for a follow-up row: on the next wave, search `git log --all` from 5 min before the hub window to 1 min after, form land clusters on the first-parent chain at the 120 s rule, and re-check (a) the leg lower bound against the series 152, 143, 128, 130 s — a lower bound outside [120,160] s re-prices rule 1; (b) the verdict condensation on the brief's landed n against the 2.250 plateau; and (c) the ~878 s land-step rhythm (867-891 s over the last four steps) against the next two land trains. Also record carrier-tip readability at measurement time, so rule 3 knows which synchrony clock it has.

## Limits / unscanned scope

- **Per-row hub verdict seconds are NIC.** `burst/supervisor.py:102-106` `notes_of` returns only `{by, note}` and drops the event `at`; no board export is in this clone. Median/max gap point values, max-gap position, CV and per-row hub order are unscanned; only n, span, derived cadence and conditional bounds are stated.
- **Per-row land<->verdict pairing is NIC.** The [130,266] s leg (primary n=23) is an exact bracket for any pairing, not per-row values. A row could pair across the bracket; the bound still holds.
- **The 23-vs-25 subset difference is priced, not resolved.** The brief counts 23 hub-landed rows plus git11, git28 routing-out (tier B); in-clone, both seats carry land-train commits (`f6dfc33` first, `58b0371` second; tier M). Verdict stats use primary n=23 (the count the hub window contains) with the n=25 sensitivity quoted wherever it differs (condensation 2.318 vs 2.125 s/verdict; leg [130,266] vs [130,273] s). The hub classification mechanism for routing-out is unscanned here — the same discrepancy `studies/git28-seat-claim-age-distribution-wave51b-1214.md:129,153` records from the claim-age facet (2026-12-15), not duplicated.
- **Carrier tips are 0/25.** No `burst/t_<row>` ref exists for any wave-51 row at measurement (HEAD `0497e03`, 2026-12-15T01:43:42Z) and `git log --all` names each row exactly once. Tip->land and tip->verdict legs, and any tip-spread bound, are unscanned this wave; F5 rests on filed times alone. Whether the refs were pruned after landing is not asserted — only their absence at measurement is.
- **Wave-50's hub window is NIC.** Its train is measured (00:43:57-00:44:16Z, n=10, 19 s) and seat-matched, but no hub window was relayed in its brief (`studies/git23-verdict-wave50-ordering-1214.md:104-114`, 2026-12-15), so wave-50 has no leg and no verdict condensation here; the verdict-clock rhythm through it is unscanned, and no window is imputed from the [126,208] s band.
- **Conditional bounds assume the brief window is first-to-last.** Mean/median/max-gap intervals assume 01:02:25Z and 01:03:16Z are the first and last verdict times. If the window is a rounded hub label instead, only the aggregate rate (0.451 verdicts/s at n=23) and the single-cluster inference survive.
- **Land-train membership uses ancestry, not time alone.** The train is fixed by row id + ancestor + first-parent consecutiveness; a time-window-only read of `git log --all` would mix in off-main commits. Stats here are for the 25 ancestor squashes (85 s span on the landed subset).
- **Single night, four readable waves.** Waves 46/47/49/51 are replicates from the night of 2026-12-14/15, and the cross-wave condensation series mixes tiers (git per-row on 28/39, hub aggregate on 30/46/47/49/51) and n, so neither the 2.250 s/verdict plateau nor the ~878 s rhythm is a proven constant.
- **External lander unscanned.** The burst lander implementation is not in this repo; queue citations describe the in-repo pass only.
- **Delivery form:** this file is the only change; the pre-existing harness `opencode.json` edit is restored before commit and is never staged.

## Sources (dated; reference date 2026-12-15)

Age classes per `tools/study_freshness_check.py` (60-day tool/data class, 2-year method class): tool rows within 60 days of 2026-12-15; method rows within 2 years; proven math flagged and excluded from the count.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | Brief of row `t_2612150112170b05d4` (SL-GOAL fill25 cycle470, allocation git17 verdict-cluster-timing-wave51): 23 rows landed git at 2026-12-15T01:02:25-01:03:16Z plus git11, git28 routing-out, 25 seats (proofs PASS); probe claimed19/todo8/blocked15, doubles git1,2,3,10,21,24,27, zero-open = the 25; scoped landed >=1937 (23 new since 2026-12-15T01:02:24Z) | 2026-12-15 | tool (board relay) | Batch definition, hub window, n=23 vs routing-out pair, proofs |
| S2 | `git log --first-parent` + `git log --all` + `git merge-base --is-ancestor` at HEAD `0497e03` (2026-12-15T01:43:42Z), 257 refs, measured 2026-12-15: wave-51 train `f6dfc33` 00:58:43Z … `a2009ec` 01:00:15Z (table above); ancestors of HEAD 25/25; row id in subject 25/25; author time == committer time 25/25; consecutive on first-parent; wave-50 train 00:43:57-00:44:16Z (n=10) | 2026-12-15 | tool (git measurement) | Land train rows, gaps, span, CV, condensation, rhythm steps |
| S3 | All-refs commit-time scan measured 2026-12-15: 0 commit objects with committer time in [2026-12-15T01:02:25Z, 2026-12-15T01:03:16Z]; `git fsck --unreachable` = 0 lines | 2026-12-15 | tool (git measurement) | No commit in the hub verdict window; two-stage separation |
| S4 | Carrier-tip scan measured 2026-12-15: no `refs/heads/burst/t_<row>` for any of the 25 wave-51 rows; `git log --all` greps each row id exactly once (its squash), 25/25; the 10 `burst/` refs present are cycle470 rows | 2026-12-15 | tool (git measurement) | Tip readability 0/25; synchrony rests on filed times |
| S5 | Row-id decodes (tier D) this run: cohort filed 2026-12-14T22:11:50Z (git9 `t_261214221150cf6670`) through 2026-12-15T00:37:34Z (git31 `t_261215003734384648`), spread 145.73 min; this row filed 2026-12-15T01:12:17Z | 2026-12-15 | tool (tier D) | Filed spread; own refill lag 541 s |
| S6 | `studies/git28-seat-claim-age-distribution-wave51b-1214.md:29,32,67,69-82,129,153` (wave-51 train n=25 priced on primary n=25 for claim ages, leg bracket [130,273] s, eight filing fills over 145.73 min, routing-out discrepancy recorded), 2026-12-15 | 2026-12-15 | tool (peer study) | Train corroboration; n=25 sensitivity leg; filing-cluster composition (gap-only, not duplicated) |
| S7 | `studies/git23-verdict-wave50-ordering-1214.md:15,29,33,45-56,104-114` (wave-50 train 00:43:57-00:44:16Z n=10, no hub window relayed, tips NIC 10/10, isolation 889 s / 867 s), 2026-12-15 | 2026-12-15 | method | Wave-50 train, NIC leg row, rhythm edges |
| S8 | `studies/git17-verdict-cluster-timing-wave49-1214.md:25,60,64-75,79-85,87-102,106-115,119-126,150-156` (wave-49 land 29 s, hub 27 s, leg [128,184] s, condensation 2.250 s/verdict, tips 10/13, rhythm 885/891 s, re-price trigger), 2026-12-15 | 2026-12-15 | method | Template; leg series; plateau; rhythm precedent |
| S9 | `studies/git31-verdict-cluster-timing-wave47-1214.md:66-73,86-92,111-112` (wave-47 leg [143,167] s, wave-46 replicate [152,208] s, condensation 2.250 s/verdict) and cross-wave rows `studies/git31-verdict-cluster-timing-wave39-1214.md:55,112`, `studies/git31-verdict-cluster-timing-wave28-1214.md:68`, `studies/git17-verdict-cluster-timing-wave30-1214.md:52-56`, 2026-12-14 to 2026-12-15 | 2026-12-15 | method | Two-cluster origin; condensation series |
| S10 | `studies/lander-wave-batching-1210.md:100-108` (cluster = maximal run gaps <=120 s; author==committer squash caveat checked), 2026-12-11 | 2026-12-11 | method | Cluster bands, committer-time caveat |
| S11 | `superleader/ready_note.py:96-103` (READY/LANDED/FIX kinds) and `burst/supervisor.py:102-106` (`notes_of` drops event `at`), read 2026-12-15 | 2026-12-15 | tool (code) | Verdict vocabulary; why per-row hub seconds are NIC |
| S12 | `tools/study_freshness_check.py` (60-day tool / 2-year method classes; CLI; `tools/test_study_door.py` absent, `ls tools/` this run), read 2026-12-15 | 2026-12-15 | tool | Dated-source discipline, form note |

Dated tally: S1-S12 = 12 dated sources, 2026-12-11 to 2026-12-15, all inside the 60-day tool class and 2-year method class at reference date 2026-12-15. Proven math flagged and excluded from the count: medians/means of gap lists; CV = population standard deviation / mean; condensation = span/(n-1); rate = n/span; posting-leg bracket arithmetic (width = land span + hub span); conditional median bounds 51/12 s (n=23) and 51/13 s (n=25); filed-span and tip-scan arithmetic; and percentage/ratio conversions.

## CHECK

Brief CHECK: `test -f studies/git17-verdict-cluster-timing-wave51-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git17-verdict-cluster-timing-wave51-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git17-verdict-cluster-timing-wave51-1214.md --today 2026-12-15` (expect exit 0, no STALE line).

Suite: `python3 -m pytest -q` in this worktree, measured by the checker sub-agent — pass count carried on this row's RESULT line.

Scope: this row's committed diff is only `studies/git17-verdict-cluster-timing-wave51-1214.md`; the pre-existing harness `opencode.json` modification is restored before commit and is never staged.

## FILES

studies/git17-verdict-cluster-timing-wave51-1214.md (new, only changed file)

---

*Study conducted 2026-12-15, reference date 2026-12-15.*
