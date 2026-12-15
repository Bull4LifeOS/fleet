# git31 verdict-cluster-timing-wave51b 1214: verdict cluster timing inside the wave-51 second cohort (hub 2026-12-15T01:02:25-01:03:16Z, 23 landings, 51 s)

Study date: 2026-12-15

Slug: `git31-verdict-cluster-timing-wave51b-1214` · Seat: git31 · This row: `t_2612150112264d6ef6` (SL-GOAL fill25 cycle470; allocation git31 verdict-cluster-timing-wave51b; filed 2026-12-15T01:12:26Z, tier D) · Scope: the 23 rows that emptied 23 seats when they landed git at hub 2026-12-15T01:02:25-01:03:16Z plus git11 and git28 routing-out (25 zero-open seats git9,11,12,13,14,16,17,18,19,20,28,31,33,34,40,41,42,43,44,45,46,47,48,49,50; proofs PASS) — in git31's second-cohort read (git17's wave-51 first-cohort read is in flight in the same fill and is cited, not duplicated) how the verdicts cluster in time: how many clusters, their spans and cadence, the land-squash train that precedes them, the posting leg between the two, whether the tight cluster proves the seats finished together, the inter-batch rhythm against waves 49/50, and which clocks are measurable here versus NIC. Deliverable: this file only — question, method (row sets + time fields, bands), results table (n + medians/rates), ranked recipe with deciding numbers, limits/unscanned scope, >=5 dated citations.

FILES: studies/git31-verdict-cluster-timing-wave51b-1214.md (new; this file only)

Stand-down (measured 2026-12-15 before this write): `studies/git31-verdict-cluster-timing-wave51b-1214.md` absent; glob `studies/*wave51*` returns only `studies/git28-seat-claim-age-distribution-wave51b-1214.md` (the same-fill second-cohort claim-age facet, cited below, not duplicated). The pre-existing harness `opencode.json` modification (present before this row's first edit) is outside this brief, is restored before commit, and is never staged.

## STUDY note (FIRST-GO, written before the first body line)

- **ASKS:** One new file answering, with dated evidence and a ranked rule: inside the wave-51 second cohort (23 hub landings at 2026-12-15T01:02:25-01:03:16Z plus git11,28 routing-out, 25 zero-open seats, proofs PASS), how are the verdicts clustered in time — how many clusters, spans, cadence, the land train before them, the leg between, whether the tight cluster proves seats finished together, the inter-batch rhythm, and which clocks are measurable versus NIC? Deliverable: this file only — question, method (row sets + time fields, bands), results table (n + medians/rates), ranked recipe with deciding numbers, limits/unscanned scope, >=5 dated citations.
- **BEST:** Extend, do not rebuild. The cluster rule (maximal run, gaps <=120 s) and the two-clocks discipline are owned by `studies/lander-wave-batching-1210.md:104-108,164` (2026-12-11); the two-cluster read (land squashes, then hub verdicts, leg between) was established on wave-47 (`studies/git31-verdict-cluster-timing-wave47-1214.md:109,127`, 2026-12-15: land 23:58:39-54Z n=5, verdict 00:01:17-26Z, leg [143,167] s) and priced at n=13 on wave-49 in both cohort reads (`studies/git31-verdict-cluster-timing-wave49b-1214.md:61,75-83`, 2026-12-15; `studies/git17-verdict-cluster-timing-wave49-1214.md:60,85,102`, 2026-12-15, carrier tips 10/13). Gap owned here: wave-51 is the largest train yet (n=25 in-clone vs n=23 hub), the first where the land train's internal cadence is visibly non-uniform at the 120 s rule (max gap 17 s mid-train, CV 0.893), and the first cohort where the hub denominator (n=23) differs from the in-clone train (n=25) — so this second-cohort read prices the wave-51 leg, the subset sensitivity, the sub-batch sensitivity and the wave-49→50→51 rhythm gap-only against git17's in-flight first-cohort wave-51 read and git28's landed wave-51b claim-age read (`studies/git28-seat-claim-age-distribution-wave51b-1214.md:15,67`, 2026-12-15), which are cited, not duplicated. Waves 49/50 are re-measured here only as replicates.
- **DATA:** Measured 2026-12-15 in this worktree at HEAD `0497e03` (git28 wave51b squash, 2026-12-15T01:43:42Z). Tier M: `git log HEAD` contiguous chain — 25 squash commits 00:58:43-01:00:15Z (`f6dfc33^..a2009ec`), one per brief-named zero-open seat, all ancestors of HEAD, author==committer timestamp 25/25, row id in the subject 25/25; previous HEAD commit `34dee8a` (wave-50 last) 00:44:16Z, 867 s before; next HEAD commit `596ae72` 01:13:43Z, 808 s after. No commit object exists in the hub window: `git rev-list --all --since=2026-12-15T01:02:25Z --until=2026-12-15T01:03:16Z --count` = 0, and all 25 unique all-refs commits in 00:58-01:05Z are HEAD ancestors (0 non-HEAD). Tier B: hub window, n=23 landed flips plus git11,28 routing-out, probe claimed19/todo8/blocked15, scoped landed >=1937, from this brief. Tier M carrier tips (correct form `burst/t_<rowid>` and `origin/burst/t_<rowid>`): 0/25 readable in this clone. Tier D: row-id filing decode (chars 2-14 as YYMMDDHHMMSS UTC). Tier NIC: per-row hub seconds, per-row land↔verdict pairing, and 25/25 carrier tips.
- **PLAN:** (1) stand-down above; (2) fix the wave-51 land train as the contiguous HEAD segment `f6dfc33^..a2009ec` and prove no commit in the hub window and no non-HEAD commit in the land window; (3) tabulate land train rows (seat, hash, row id, filed, commit) for n=25 and the landed-23 sensitivity; (4) compute land gaps/median/CV/condensation and sub-batch sensitivity at >5 s and >10 s breaks; (5) compute the hub verdict window stats at the tier-B denominator n=23 and the posting-leg brackets on both subsets; (6) check carrier-tip readability in the correct ref form for all 25 rows; (7) inter-batch rhythm wave-49→wave-50→wave-51 on the land clock and the wave-49→wave-51 hub edge; (8) ranked recipe with deciding numbers; (9) brief CHECK + freshness + full suite via the checker sub-agent; (10) commit only this file by explicit path, restoring `opencode.json` first.
- **DONE-10/10:** file exists non-empty; brief CHECK dated-count >= 5; question / method (row sets + time fields + bands) / results table (n + medians/rates) / ranked recipe with deciding numbers / limits + unscanned scope all present with named seats and measured timestamps; `git status` shows only this study file (harness `opencode.json` restored, temp gates file deleted); full suite green with pass count on the RESULT line.

Note on form: the kit preamble names `tools/test_study_door.py` as the FIRST-GO check; that path does not exist in this clone (measured 2026-12-15: `tools/` holds only `study_freshness_check.py`), so per in-tree precedent the embedded STUDY note plus the brief CHECK and `tools/study_freshness_check.py` are the operative checks; no door pass is claimed.

DECIDED: primary land-clock set = in-clone train n=25; hub-pairing sensitivity = brief landed subset n=23 (train minus git11, git28) — following the same-fill second-cohort convention in `studies/git28-seat-claim-age-distribution-wave51b-1214.md:29` (2026-12-15) so the two wave51b files stay comparable, and quoting both wherever they differ.

## Question

For the twenty-three rows the brief lists as landed git in the wave-51 window (hub 2026-12-15T01:02:25-01:03:16Z; 25 zero-open seats git9,11,12,13,14,16,17,18,19,20,28,31,33,34,40,41,42,43,44,45,46,47,48,49,50 counting git11,28 routing-out; proofs PASS) — how are those verdicts clustered in time in this second-cohort read: one cluster or several, how wide, how fast per verdict, what precedes and follows them, what leg separates the land from the verdict, does the tight cluster prove the twenty-five seats finished together, and what rhythm separates wave-51 from waves 49 and 50? A "verdict" here is the kit's own note vocabulary — READY/FIX at the gate, LANDED at the hub (`superleader/ready_note.py:96-103`, read 2026-12-15). The hub LANDED window is relayed (tier B); the git clock carries the land-squash commits (tier M), so wave-51 is read as two stages, exactly as waves 46/47/49 were. Wave-51 is the second-cohort ("b") read of this event; git17's wave-51 first-cohort read is in flight in the same fill cycle470 and is cited, not duplicated (brief allocation, tier B). All times UTC.

Bands, fixed before results (2026-12-15): cluster = maximal run whose successive gaps are all <=120 s (the `studies/lander-wave-batching-1210.md:104-108,164` rule, 2026-12-11); big cluster = n>=3; land cluster = maximal run of land-squash commits on HEAD with gaps <=120 s; verdict cluster = the hub LANDED window; posting leg = last land -> first verdict (lower bound) and first land -> last verdict (upper bound), because per-row pairing is NIC; condensation = span/(n-1) seconds per item; rate = n/span; CV = population standard deviation / mean of the gap list (land train only, where per-row times exist); inter-batch idle = previous cluster end -> this cluster start. Sensitivity breaks >5 s and >10 s are reported alongside the primary 120 s rule, never used to redefine it.

## Method

Row sets and clocks, never conflated (all UTC; tier M = measured in-clone git, tier B = brief/hub relayed, tier D = row-id decode, tier NIC = not in clone):

- **Wave-51 verdict window (tier B):** hub 2026-12-15T01:02:25Z-01:03:16Z, n=23 landed flips, 25 zero-open seats (23 landed plus git11,28 routing-out), proofs PASS; probe claimed19/todo8/blocked15, doubles git1,2,3,10,21,24,27, blocked15 rows/14 seats, scoped landed >=1937 (23 new since 2026-12-15T01:02:24Z). Span 51 s. Per-row hub second and per-row hub order are NIC.
- **Wave-51 land train (tier M, primary n=25):** the 25 contiguous squash commits `f6dfc33^..a2009ec` on the first-parent chain of HEAD `0497e03`, 00:58:43Z-01:00:15Z (92 s), one commit per brief-named zero-open seat, row id in the subject 25/25, author==committer (name and timestamp) 25/25, so the commit time is the lander's squash time (the `lander-wave-batching-1210.md` caveat checked, not assumed). Isolated on HEAD by 867 s before (previous commit `34dee8a`, wave-50 last, 00:44:16Z) and 808 s after (next commit `596ae72`, 01:13:43Z). No commit object exists inside the hub window on any ref: `git rev-list --all --since=2026-12-15T01:02:25Z --until=2026-12-15T01:03:16Z --count` = 0, so the two stages cannot be the same commits. All 25 unique all-refs commits in 00:58-01:05Z are HEAD ancestors (0 non-HEAD), so unlike wave-49 no same-window non-HEAD commit needs excluding.
- **Wave-51 landed subset (tier B honoured as sensitivity, n=23):** the same train minus git11 (`f6dfc33`, first commit) and git28 (`58b0371`, second commit), the two seats the brief counts routing-out with no hub-landed flip. Both seats nevertheless carry train commits in-clone (tier M), so the subset difference is priced, not assumed: land stats are quoted at n=25 and at n=23, and the hub leg bracket likewise ([130,273] s vs [130,266] s). The hub classification mechanism behind the discrepancy is NIC here (see Limits; priced as a discrepancy by `studies/git28-seat-claim-age-distribution-wave51b-1214.md:129`, 2026-12-15, cited not re-litigated).
- **Wave-50 replicate (tier M land / tier B absent hub):** land squashes 2026-12-15T00:43:57-00:44:16Z (n=10, 19 s) and no hub window relayed in its brief, from `studies/git23-verdict-wave50-ordering-1214.md:56,104-114` (2026-12-15), re-measured here from git this run (gaps 4,2,2,2,2,2,2,1,2 s). Used only as the previous measured batch and the land-clock rhythm step; its study is not rewritten.
- **Wave-49 replicate (tier M land / tier B verdict):** land squashes 2026-12-15T00:28:39-00:29:08Z (n=13, 29 s) and hub verdicts 00:31:16-00:31:43Z (n=13, 27 s), leg [128,184] s, from `studies/git31-verdict-cluster-timing-wave49b-1214.md:61,79-83` and `studies/git17-verdict-cluster-timing-wave49-1214.md:60,81-85` (2026-12-15). Used only as the two-steps-back batch.
- **Carrier-tip set (tier M, 0/25 readable):** for each of the 25 train row ids, `git rev-parse --verify` on `burst/<rowid>` (i.e. `burst/t_…`) and `origin/burst/<rowid>` fails, and neither id appears in `git show-ref` (measured 2026-12-15). The ref form is the corrected one established on wave-49 (`studies/git17-verdict-cluster-timing-wave49-1214.md:34,87-102`, 2026-12-15); the bare `burst/<digits>` form that produced a false 0/13 on wave-49b (`studies/git31-verdict-cluster-timing-wave49b-1214.md:35,85-92`, 2026-12-15) is not used here. No carrier tip is reachable in this clone for any wave-51 row, so no tip→land or tip spread exists here.
- **Filed time (tier D):** row-id decode, chars 2-14 as YYMMDDHHMMSS UTC, for the 25 train rows and for this row (`t_2612150112264d6ef6` -> 2026-12-15T01:12:26Z). Used only for batch composition (filed span), not for a cycle-time or claim-age claim (those are git11/git12's and git18/git28's allocations).
- **Tier NIC:** per-row hub verdict seconds (`burst/supervisor.py:102-106` `notes_of` returns only `{by, note}` and drops the event `at`, re-read 2026-12-15); per-row land↔verdict pairing; 25/25 carrier tips; wave-50's hub window; any board export (none in clone).

Derived fields: land-train gap = successive squash difference; span = last minus first; condensation = span/(n-1); rate = n/span; CV = pstdev/mean; posting leg = [last land -> first verdict, first land -> last verdict]. Bands are applied only where per-row times exist; the hub window gets n + span + condensation at its tier-B denominator, plus conditional proven-math bounds on its gap median/max (22 non-negative gaps summing to 51 s: mean exactly 2.318 s, median in [0, 51/12] s, max gap in [2.318, 51] s — the wave-49 bounding form at `studies/git17-verdict-cluster-timing-wave49-1214.md:38,72-74`, 2026-12-15, applied to n=23).

## Results

### Wave-51 land train (tier M, measured 2026-12-15, HEAD `0497e03`; commit order)

| Pos | Seat | Hash | Row id | Commit (UTC) | Filed (tier D) |
|---:|---|---|---|---|---|
| 1 | git11* | `f6dfc33` | `t_2612150037185f5859` | 2026-12-15T00:58:43Z | 2026-12-15T00:37:18Z |
| 2 | git28* | `58b0371` | `t_261215002723052c7a` | 2026-12-15T00:58:47Z | 2026-12-15T00:27:23Z |
| 3 | git13 | `48f8ac5` | `t_2612150037211745cf` | 2026-12-15T00:58:50Z | 2026-12-15T00:37:21Z |
| 4 | git14 | `5ec2126` | `t_2612150037238b1c81` | 2026-12-15T00:58:53Z | 2026-12-15T00:37:23Z |
| 5 | git19 | `d6922bf` | `t_261215003731adebea` | 2026-12-15T00:58:58Z | 2026-12-15T00:37:31Z |
| 6 | git17 | `85cc970` | `t_261215003728e7ed1c` | 2026-12-15T00:59:01Z | 2026-12-15T00:37:28Z |
| 7 | git18 | `c7e7b33` | `t_2612150037290b1199` | 2026-12-15T00:59:04Z | 2026-12-15T00:37:29Z |
| 8 | git16 | `8f2214c` | `t_261215003726e4f76a` | 2026-12-15T00:59:06Z | 2026-12-15T00:37:26Z |
| 9 | git20 | `aca5cf2` | `t_261215003732687676` | 2026-12-15T00:59:07Z | 2026-12-15T00:37:32Z |
| 10 | git47 | `745d7ce` | `t_26121423271997031f` | 2026-12-15T00:59:09Z | 2026-12-14T23:27:19Z |
| 11 | git41 | `f3b4461` | `t_2612142241469b245b` | 2026-12-15T00:59:11Z | 2026-12-14T22:41:46Z |
| 12 | git44 | `339b88a` | `t_2612150027280b9d1c` | 2026-12-15T00:59:13Z | 2026-12-15T00:27:28Z |
| 13 | git43 | `c869ea9` | `t_261214231248a7133f` | 2026-12-15T00:59:16Z | 2026-12-14T23:12:48Z |
| 14 | git42 | `750f24c` | `t_2612142312465fcfab` | 2026-12-15T00:59:18Z | 2026-12-14T23:12:46Z |
| 15 | git45 | `0ebc5e6` | `t_26121422540849c5fb` | 2026-12-15T00:59:20Z | 2026-12-14T22:54:08Z |
| 16 | git50 | `80eb215` | `t_261214231249dd17e0` | 2026-12-15T00:59:23Z | 2026-12-14T23:12:49Z |
| 17 | git46 | `75501aa` | `t_26121422414833a36f` | 2026-12-15T00:59:40Z | 2026-12-14T22:41:48Z |
| 18 | git31 | `f742805` | `t_261215003734384648` | 2026-12-15T00:59:51Z | 2026-12-15T00:37:34Z |
| 19 | git48 | `bbac840` | `t_261214225409896a34` | 2026-12-15T00:59:58Z | 2026-12-14T22:54:09Z |
| 20 | git49 | `1b2efb3` | `t_261214232721c470ef` | 2026-12-15T01:00:01Z | 2026-12-14T23:27:21Z |
| 21 | git12 | `0649f6c` | `t_2612150037191f1c4d` | 2026-12-15T01:00:06Z | 2026-12-15T00:37:19Z |
| 22 | git9 | `4156c46` | `t_261214221150cf6670` | 2026-12-15T01:00:08Z | 2026-12-14T22:11:50Z |
| 23 | git34 | `69fdced` | `t_2612150027278d565b` | 2026-12-15T01:00:10Z | 2026-12-15T00:27:27Z |
| 24 | git40 | `615dfcf` | `t_261214232718df9c3b` | 2026-12-15T01:00:13Z | 2026-12-14T23:27:18Z |
| 25 | git33 | `a2009ec` | `t_261214233702a798a0` | 2026-12-15T01:00:15Z | 2026-12-14T23:37:02Z |

*git11 and git28 are the brief's two routing-out seats (tier B): train rows 1-2 in-clone, no hub-landed flip counted. Filed span (both subsets, neither excluded row is an extreme): 8744 s = 145.73 min, 2026-12-14T22:11:50Z (git9) to 2026-12-15T00:37:34Z (git31, the previous git31 row, not this one) — the filing span priced by git28 (`studies/git28-seat-claim-age-distribution-wave51b-1214.md:67,82`, 2026-12-15) and cited here only as the composition clock.

Burst cards (tier M, measured 2026-12-15):

| Set | n | Span | Gaps (s) | Median | Mean | Max (position) | CV | Condensation | Rate |
|---|---:|---:|---|---:|---:|---|---:|---:|---:|
| Train n=25 (primary) | 25 | 92 s | 4,3,3,5,3,3,2,1,2,2,2,3,2,2,3,17,11,7,3,5,2,2,3,2 | 3.0 s | 3.833 s | 17 s (16/24, git50→git46) | 0.893 | 3.833 s/commit | 0.272/s |
| Landed subset n=23 | 23 | 85 s | 3,5,3,3,2,1,2,2,2,3,2,2,3,17,11,7,3,5,2,2,3,2 | 3.0 s | 3.864 s | 17 s (14/22, git50→git46) | 0.924 | 3.864 s/commit | 0.271/s |
| wave-50 train (replicate) | 10 | 19 s | 4,2,2,2,2,2,2,1,2 | 2.0 s | 2.111 s | 4 s (1/9) | 0.349 | 2.111 s/commit | 0.526/s |
| wave-49 train (replicate) | 13 | 29 s | 1,2,2,3,3,2,2,1,2,3,2,6 | 2.0 s | 2.417 s | 6 s (12/12, tail) | 0.520 | 2.417 s/commit | 0.448/s |

One cluster at the primary <=120 s rule on both subsets (max gap 17 s << 120 s). But wave-51's train is the first measured train whose cadence is non-uniform inside the cluster: three consecutive mid-train gaps (17, 11, 7 s at positions 16-18/24) hold 35 s = 38.0% of the 92 s span, driving CV to 0.893 (wave-49: 0.520, wave-50: 0.349). Excluding those three gaps, the remaining 21 gaps have mean 2.714 s and median 3.0 s. The 92 s train resolves rows filed across 145.73 min: the land cluster is the lander's cadence, not filing order and not (see carrier tips) seat finishing synchrony.

Sub-batch sensitivity (same trains, tighter breaks; reported, not primary):

| Break | n=25 clusters (sizes, spans) | n=23 clusters (sizes, spans) |
|---|---|---|
| >120 s (primary) | 1 cluster: [25], 92 s | 1 cluster: [23], 85 s |
| >10 s | 3 clusters: [16] 40 s (git11→git50), [1] 0 s (git46), [8] 24 s (git31→git33) | 3 clusters: [14] 33 s, [1] 0 s, [8] 24 s |
| >5 s | 4 clusters: [16] 40 s, [1] 0 s (git46), [1] 0 s (git31), [7] 17 s (git48→git33) | 4 clusters: [14] 33 s, [1], [1], [7] 17 s |

The head segment (first 16 commits, git11→git50) condenses at 40/15 = 2.667 s/commit — close to wave-49's 2.417 s/commit — while the whole-train figure is 3.833 s/commit. The loosening is localised in the three mid-train gaps, not spread evenly; no sub-batch split is claimed at the primary rule, since even the max gap (17 s) is far below 120 s.

### Wave-51 verdict window (tier B, brief-relayed)

| Field | Value | Tier |
|---|---|---|
| n (rows, landed flips) | 23 | B |
| Hub window | 2026-12-15T01:02:25Z-01:03:16Z | B |
| Span | 51 s | B |
| Condensation span/(n-1) at n=23 | 2.318 s/verdict | B(derived) |
| Rate | 0.451 verdicts/s | B(derived) |
| Clusters at >120 s rule | 1 cluster, n=23, span 51 s | B+inference |
| Mean gap (conditional on window = first-to-last) | 2.318 s exactly | proven math |
| Median gap (conditional bound) | in [0, 4.25] s | proven math |
| Max gap (conditional bound) | in [2.318, 51] s | proven math |
| Max-gap position, CV, per-row order | NIC | - |
| Condensation at wrong denominator n=25 | 2.125 s/verdict — REJECTED (see F5) | arithmetic |

### The posting leg between the two clusters (derived, no per-row pairing)

| Wave | Land cluster | Verdict cluster | Posting leg |
|---|---|---|---|
| wave-51 train n=25 (primary land clock) | 00:58:43-01:00:15Z (n=25, 92 s) | 01:02:25-01:03:16Z (n=23, 51 s) | **130-273 s** |
| wave-51 landed subset n=23 | 00:58:50-01:00:15Z (n=23, 85 s) | 01:02:25-01:03:16Z (n=23, 51 s) | **130-266 s** |
| wave-49 | 00:28:39-00:29:08Z (n=13, 29 s) | 00:31:16-00:31:43Z (n=13, 27 s) | **128-184 s** |
| wave-47 | 23:58:39-23:58:54Z (n=5, 15 s) | 00:01:17-00:01:26Z (n=5, 9 s) | **143-167 s** |
| wave-46 (replicate) | 23:28:52-23:29:23Z (n=11, 31 s) | 23:31:55-23:32:20Z (n=11, 25 s) | **152-208 s** |

For the landed subset the lower bound is last land 01:00:15Z -> first verdict 01:02:25Z = 130 s; the upper is first landed-subset land 00:58:50Z -> last verdict 01:03:16Z = 266 s. On the primary n=25 train the upper is 00:58:43Z -> 01:03:16Z = 273 s. Any land↔verdict pairing falls inside its bracket, so both brackets are exact without per-row hub seconds. The lower bound (130 s) exceeds the 120 s break, so at the cluster rule wave-51 is **two** clusters, not one — the fourth consecutive wave with both stages measurable (46, 47, 49, 51) showing the same two-stage structure. The upper bound (266/273 s) exceeds the previously observed family union [126,208] s (waves 33/39/46/47/49, 2026-12-15) — but the bracket width is exactly land span + hub span (85+51 = 136 s on the subset; 92+51 = 143 s on the train), so the wider bracket is the arithmetic shadow of the two widest measured clusters, not evidence of a slower per-row leg: the lower bound 130 s sits inside the old union. Git28 priced the same [130,273] s train bracket from the brief window (`studies/git28-seat-claim-age-distribution-wave51b-1214.md:67`, 2026-12-15); the landed-subset [130,266] s refinement is this file's verdict-facet addition.

### Carrier tips (tier M, 0/25 readable)

| Field | Value |
|---|---|
| Rows with a verifiable `burst/t_<rowid>` or `origin/burst/t_<rowid>` tip | 0/25 (0/23 on the landed subset) |
| Tip spread, tip→land, tip→verdict | NIC (no tip reachable) |

Wave-51 is worse than wave-49 (10/13 readable in git17's clone, 348 s spread, `studies/git17-verdict-cluster-timing-wave49-1214.md:87-102`, 2026-12-15) and matches wave-50 (0/10, `studies/git23-verdict-wave50-ordering-1214.md:15,33`, 2026-12-15) on this leg: not one carrier tip survives in this clone for the twenty-five rows. Readability is a clone/refs property (refs present when git17 read wave-49 are gone here), not a wave property. The arrival spread hidden inside a tight verdict cluster on wave-49 was 348 s on 10 readable tips and 31.88 min on wave-47's two readable tips (`studies/git31-verdict-cluster-timing-wave47-1214.md` via `studies/git31-verdict-cluster-timing-wave49b-1214.md:92`, 2026-12-15); for wave-51 that spread is entirely unscanned, so nothing in the 51 s verdict cluster (or the 92 s land train) can be read as seat finishing synchrony — the synchrony question is NIC, not answered.

### Cross-wave condensation (dated comparators)

| Wave | n (hub) | Hub span | span/(n-1) | Land condensation | Source |
|---|---:|---:|---:|---:|---|
| wave-28 | 16 | 52 s | 3.467 s/verdict | (per-row gaps) | `studies/git31-verdict-cluster-timing-wave28-1214.md:68` (via wave-49b) |
| wave-30 | 7 | 20 s | 3.333 s/verdict | NIC hub-only | `studies/git17-verdict-cluster-timing-wave30-1214.md:52-56` (via wave-49b) |
| wave-39 | 4 | 8 s | 2.667 s/verdict | — | `studies/git31-verdict-cluster-timing-wave39-1214.md:55,112` (via wave-49b) |
| wave-46 | 11 | 25 s | 2.500 s/verdict | 31 s/10 = 3.100 | `studies/git31-verdict-cluster-timing-wave46b-1214.md:57`; land via wave-49b table |
| wave-47 | 5 | 9 s | 2.250 s/verdict | 15 s/4 = 3.750 | `studies/git31-verdict-cluster-timing-wave47-1214.md:61` (via wave-49b) |
| wave-49 | 13 | 27 s | 2.250 s/verdict | 2.417 s/commit | `studies/git31-verdict-cluster-timing-wave49b-1214.md:61,103`; `studies/git17-verdict-cluster-timing-wave49-1214.md:60,113` |
| wave-50 | NIC (no hub window) | 19 s land | NIC | 2.111 s/commit | `studies/git23-verdict-wave50-ordering-1214.md:56,104-114` |
| wave-51 (this file) | 23 | 51 s | **2.318 s/verdict** | **3.833 s/commit (n=25) / 3.864 (n=23)** | this file, tier B+M |

The dated hub series (3.47 → 3.33 → 2.67 → 2.50 → 2.25 → 2.25 → 2.318) no longer ties at the bottom: wave-51 at n=23 is 0.068 s/verdict (3.0%) looser than the wave-47/49 plateau of 2.25 s/verdict, while remaining inside the 2.25-3.47 band. On the land clock the three consecutive trains step 2.417 (wave-49) → 2.111 (wave-50) → 3.833 (wave-51, n=25): the wave-51 loosening is entirely the three mid-train gaps (head segment 2.667 s/commit). With n and tier differing per wave, "condensation has plateaued" remains a hypothesis for a follow-up row, not a proven floor — and wave-51 shows the bottom can move up as well as down.

### Inter-batch rhythm (tier B/M)

| Edge | Value |
|---|---:|
| wave-49 land end (00:29:08Z) -> wave-50 land start (00:43:57Z) | 889 s (14.82 min) |
| wave-50 land end (00:44:16Z) -> wave-51 land start (00:58:43Z) | 867 s (14.45 min) |
| wave-49 verdict end (00:31:43Z) -> wave-51 verdict start (01:02:25Z) | 1842 s (30.70 min) |
| wave-47 land end -> intervening batch start (comparator) | 885 s |
| intervening batch end -> wave-49 land start (comparator) | 891 s |

The two land-clock steps into wave-51 (889 s, 867 s) agree within 22 s (2.5% of their ~878 s mean) and extend the ~880 s land-step rhythm measured wave-47→intervening→wave-49 (885 s, 891 s; `studies/git17-verdict-cluster-timing-wave49-1214.md:119-126`, 2026-12-15; restated `studies/git23-verdict-wave50-ordering-1214.md:56`, 2026-12-15): four consecutive land steps now span only 867-891 s (24 s range). Wave-50's hub window is NIC, so no verdict-clock edge through wave-50 is stateable; the wave-49→wave-51 hub edge (1842 s) spans it and is not a single-step cadence. This row itself filed 2026-12-15T01:12:26Z (tier D), 550 s after the wave-51 hub window end — a post-wave-51 refill, not a wave-51 landing, excluded from both n.

## Findings

F1. **Wave-51 is one verdict cluster of 23 in 51 s, at 2.318 s/verdict.** The hub window 01:02:25-01:03:16Z is well under the 120 s break, so at the cluster rule it is a single cluster. Per-row hub seconds, median/max gap (point values), max-gap position and CV are NIC; only n, span, the derived cadence at the tier-B denominator and the conditional proven-math bounds are stateable (tier B).

F2. **The verdict cluster is the second of two clusters, separated by a 130-266 s posting leg (landed subset; 130-273 s on the n=25 train) — the fourth consecutive wave showing this.** The land train runs 00:58:43-01:00:15Z (n=25, 92 s); the hub verdicts run 01:02:25-01:03:16Z (n=23, 51 s). The lower bound 130 s exceeds the 120 s break, so wave-51 is two clusters. Waves 46 ([152,208] s), 47 ([143,167] s), 49 ([128,184] s) and 51 ([130,266] s) share a lower bound inside [126,208] s; wave-51's upper bound exceeds the old union only because its bracket width (land span + hub span = 136 s on the subset) is the widest yet — cluster widths, not a proven slower leg.

F3. **Wave-51's land train is internally non-uniform in a way no prior train is: one 120 s cluster hiding three mid-train pauses.** Gaps 1-5 s for the first 16 commits (40 s, 2.667 s/commit), then 17, 11, 7 s (git50→git46→git31→git48, positions 16-18/24), holding 38.0% of the span; CV 0.893 vs wave-49's 0.520 and wave-50's 0.349 (max gap 4 s). At the primary rule this is still one cluster (max 17 s << 120 s), but whole-train condensation (3.833 s/commit) misdescribes both ends: the head segment matches wave-49's cadence (2.667 vs 2.417 s/commit) and the last 8 commits span 24 s (3.429 s/commit). Any "the lander posts at ~2.4 s/commit" rule needs the sensitivity breaks (rule 3) before it is quoted over this train.

F4. **No synchrony reading is possible for wave-51: carrier tips are 0/25 readable.** Unlike wave-49 (10/13 tips, 348 s hidden spread) this clone holds no `burst/t_<rowid>` ref for any wave-51 row, in either ref form checked this run. The 51 s verdict cluster and 92 s land train are the lander's cadence (rows filed across 145.73 min resolved inside 92 s), not evidence the twenty-five seats finished together. The synchrony question is NIC, not answered — and readability itself is a refs property that changed between the wave-49 and wave-51 clones.

F5. **The subset discrepancy is load-bearing for the headline cadence: n=23 gives 2.318 s/verdict, the wrong n=25 denominator gives a fake new record of 2.125 s/verdict.** The brief counts 23 hub-landed flips (tier B) while the in-clone train carries 25 commits including git11 and git28 routing-out (tier M). Dividing the 51 s hub span by 24 instead of 22 manufactures the tightest hub condensation ever observed (below the 2.25 plateau) from a denominator the hub never claimed. Correctly denominatored, wave-51 (2.318) breaks the wave-47/49 exact tie at 2.25 upward by 3.0% — the plateau hypothesis survives only as a band (2.25-3.47), not a floor. The same file must name both subsets wherever a number depends on the choice (land condensation 3.833 vs 3.864 s/commit barely moves; hub condensation and the leg upper bound move materially).

F6. **Land-step rhythm holds at ~880 s for a fourth consecutive step.** wave-49→wave-50 is 889 s and wave-50→wave-51 is 867 s on the land clock (22 s apart), against 885/891 s for wave-47→intervening→wave-49. Four steps span 867-891 s. The two clocks still disagree by the ~130-266 s posting leg inside a batch while agreeing on batch spacing to within one leg-width over two steps (wave-49 verdict end -> wave-51 verdict start = 1842 s over the intervening wave-50 train whose hub window is NIC).

F7. **Wave-51's two-stage separation is the cleanest yet on the exclusion side: zero non-HEAD commits anywhere in the land+hub window.** All 25 unique all-refs commits in 00:58-01:05Z are HEAD ancestors and the hub window itself holds 0 commits on any ref. Wave-49 needed three same-window non-HEAD commits excluded by ancestry (`studies/git31-verdict-cluster-timing-wave49b-1214.md:33,151`, 2026-12-15); wave-51 needs none. The only remaining inferences are per-row land↔verdict pairing (NIC) and the git11/git28 routing-out mechanism (NIC, F5).

## Ranked recipe: verdict-cluster timing rule for two-stage waves (wave-51b read)

Weights: evidence strength 0.40, measurability 0.25, cost 0.20, misreading risk (5 = safest) 0.15. Scores 1-5.

| Rank | Rule | Evidence | Meas. | Cost | Risk | Weighted |
|---|---|---|---|---|---|---:|
| 1 (WINNER) | **Read a wave as two clusters: land squashes, then hub verdicts, with the leg between — and name the subset on each clock.** Search the git log at least 4 min before the hub window, not only inside it; fix the land train by row id in subject + ancestor of HEAD + first-parent consecutiveness; state the land-clock n and the hub-clock n separately whenever they differ. Deciding numbers: wave-51 land 00:58:43-01:00:15Z (n=25 train, 92 s; n=23 subset from 00:58:50Z, 85 s) -> verdict 01:02:25-01:03:16Z (n=23, 51 s), leg [130,266] s subset / [130,273] s train, replicating wave-49 [128,184] s and wave-47 [143,167] s lower bounds (measured 2026-12-15). | 5 | 5 | 5 | 4 | **4.85** |
| 2 | **Quote the verdict cluster as n + span + span/(n-1) only, at the tier-B hub denominator, when per-row hub seconds are NIC.** Deciding numbers: wave-51 23 verdicts in 51 s = 2.318 s/verdict; the n=25 denominator gives 2.125 s/verdict, a fake record below the 2.25 plateau (F5); median/max gap and CV NIC because `notes_of` drops the event `at`. | 4 | 5 | 5 | 5 | **4.60** |
| 3 | **Run sub-batch sensitivity breaks (5 s, 10 s) inside any 120 s cluster before quoting a uniform cadence.** Deciding numbers: wave-51 whole-train condensation 3.833 s/commit vs head segment 2.667 s/commit; three mid gaps 17/11/7 s hold 38.0% of span; CV 0.893 vs wave-50's 0.349 (all measured 2026-12-15). | 5 | 4 | 4 | 5 | **4.55** |
| 4 | **Check carrier-tip readability in the correct ref form (`burst/t_<rowid>`) before any synchrony claim; report 0/N readable as NIC, never as synchrony.** Deciding numbers: wave-51 tips 0/25 readable vs wave-49 10/13 (348 s hidden spread) and wave-50 0/10 (2026-12-15). | 5 | 3 | 4 | 5 | **4.30** |
| 5 (REJECTED) | **Treat a tight verdict cluster as seats finishing together, or publish per-row hub gaps / a land↔verdict pairing.** Refuted: per-row hub seconds NIC (only the [130,266] s bracket is exact), tips 0/25 here, and on wave-49 a 27 s cluster hid a >=348 s arrival spread. | 1 | 1 | 5 | 1 | **1.80** |

Winner: rule 1. It is the only rule that reads both measurable stages, names the leg between them, and forces the subset naming that F5 shows is load-bearing (2.318 vs fake-record 2.125 s/verdict); rules 2-4 are its reporting companions. Measurable check for a follow-up row: on the next wave, search `git log HEAD` from 5 min before the hub window to 1 min after, form land clusters at the 120 s rule from the contiguous tip chain, re-check the leg lower bound against the [126,208] s family band and the bracket width against land span + hub span, run the 5 s/10 s sensitivity, and hold n and tier fixed to test whether 2.25 s/verdict is a floor — wave-51 already moved it up 3.0% at n=23, so a further wave at 2.25 or below at comparable n would re-price F5's plateau reading.

## Limits / unscanned scope

- **Per-row hub verdict seconds are NIC.** `burst/supervisor.py:102-106` `notes_of` returns only `{by, note}` and drops the event `at`; no board export is in this clone. Median/max gap (point values), max-gap position, CV and per-row hub order are unscanned; only n, span, derived cadence at n=23 and conditional proven-math bounds are stated.
- **Per-row land↔verdict pairing is NIC.** The [130,266] s (subset) / [130,273] s (train) legs are exact brackets for any pairing, not per-row values. The bracket width equals land span + hub span, so upper-bound growth across waves must not be read as per-row slowing.
- **Carrier tips are 0/25.** No `burst/t_<rowid>` or `origin/burst/t_<rowid>` ref verifies for any wave-51 row in this clone (measured 2026-12-15, correct ref form); tip spread and tip→land/tip→verdict legs are unscanned in full, so seat synchrony is NIC (F4). Tip readability differed in git17's wave-49 clone (10/13): a refs-availability property, not a wave property — a future clone with the refs fetched could price wave-51 synchrony and would supersede F4's NIC, not F1-F3.
- **Git11/git28 routing-out mechanism is NIC.** The brief counts 23 hub-landed flips plus git11,28 routing-out (tier B); in-clone both seats carry the first two train commits (`f6dfc33` 00:58:43Z, `58b0371` 00:58:47Z, tier M). Both subsets are quoted wherever they differ; no finding depends on choosing between them, but why the hub counted 23 flips over a 25-commit train is unscanned here (priced as a discrepancy by `studies/git28-seat-claim-age-distribution-wave51b-1214.md:129,153`, 2026-12-15).
- **Wave-50's hub window is NIC.** No hub window for wave-50 is relayed in this clone's evidence (`studies/git23-verdict-wave50-ordering-1214.md:104-114`, 2026-12-15), so the wave-49→wave-51 hub edge (1842 s) spans an unmeasured batch and the rhythm claim rests on the land clock (889 s, 867 s steps).
- **Git17's wave-51 first-cohort read is in flight, not landed.** Per the brief it is a sibling allocation in fill25 cycle470 (tier B); glob measured 2026-12-15 shows no `studies/git17-verdict-cluster-timing-wave51-1214.md` in this clone. This second-cohort file is gap-only against it and prices only the subset/sensitivity/rhythm angles above; if git17's read lands with different row-set facts, this file's tier-B window is the brief's, not git17's. Sibling verdict facets git43/git47/git49 in the same fill are likewise cited gap-only, not duplicated.
- **Cross-wave condensation mixes tiers and n.** Waves 28/39 carry per-row git gaps, waves 30/46/47/49/51 carry hub aggregates only, wave-50's hub is NIC, and n ranges 4-23; the 2.25 s/verdict plateau (F5) is a hypothesis, not a trend or a floor.
- **Sensitivity breaks are diagnostic, not clusters.** The >5 s / >10 s splits describe where the 92 s train pauses; at the primary 120 s rule wave-51 remains one land cluster and one verdict cluster. No seat-level claim is made about git46/git31 (the isolated singletons at >10 s) beyond their positions in the train.
- **Single wave, single day for the new numbers.** Wave-51 is one 25-row train on 2026-12-15; the leg and cadence conclusions rest on the four-wave replicate (46/47/49/51), not on wave-51 alone.
- **External lander unscanned.** The burst lander implementation is not in this repo; queue citations describe the in-repo pass only.
- **Delivery form:** this file is the only change; the pre-existing harness `opencode.json` edit is restored before commit and is never staged.

## Sources (dated; reference date 2026-12-15)

Age classes per `tools/study_freshness_check.py` (60-day tool/data class, 2-year method class): tool rows within 60 days of 2026-12-15; method rows within 2 years; proven math flagged and excluded from the count.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | Brief of row `t_2612150112264d6ef6` (SL-GOAL fill25 cycle470, allocation git31 verdict-cluster-timing-wave51b): 23 rows landed git at hub 2026-12-15T01:02:25-01:03:16Z plus git11,28 routing-out, 25 zero-open seats git9,11,12,13,14,16,17,18,19,20,28,31,33,34,40,41,42,43,44,45,46,47,48,49,50, proofs PASS; probe claimed19/todo8/blocked15; doubles git1,2,3,10,21,24,27; blocked15/14 seats; scoped landed >=1937 (23 new since 01:02:24Z) | 2026-12-15 | tool (board relay) | Batch definition, hub window, n=23 hub denominator, proofs, second-cohort framing |
| S2 | `git log HEAD` at HEAD `0497e03` (2026-12-15T01:43:42Z), measured 2026-12-15: 25 contiguous land squashes `f6dfc33^..a2009ec` 00:58:43-01:00:15Z, one per brief-named seat, row id in subject 25/25, author==committer 25/25; previous HEAD commit `34dee8a` 00:44:16Z (867 s before); next HEAD commit `596ae72` 01:13:43Z (808 s after) | 2026-12-15 | tool (git measurement) | Land train rows, gaps, span, CV, condensation, sensitivity splits |
| S3 | `git rev-list --all --since=2026-12-15T01:02:25Z --until=2026-12-15T01:03:16Z --count` = 0 and all-refs log 00:58-01:05Z = 25 unique commits, all HEAD ancestors, measured 2026-12-15 | 2026-12-15 | tool (git measurement) | No commit in hub window on any ref; no non-HEAD exclusion needed |
| S4 | `git rev-parse --verify` on `burst/t_<rowid>` and `origin/burst/t_<rowid>` for all 25 wave-51 row ids, plus `git show-ref` absence, measured 2026-12-15: 0/25 verify | 2026-12-15 | tool (git measurement) | Carrier-tip readability 0/25; synchrony NIC |
| S5 | `studies/git28-seat-claim-age-distribution-wave51b-1214.md:15,29,67,129,153` (wave-51 train n=25 priced on both bases at main tip `a2009ec`, landed-23 subset sensitivity, commit->hub bracket [130,273] s, routing-out discrepancy stated), 2026-12-15 | 2026-12-15 | tool (peer study) | Same-fill second-cohort precedent; subset convention; train cross-check |
| S6 | `studies/git31-verdict-cluster-timing-wave49b-1214.md:25,61,79-83,98-105,111-114` (wave-49 land 00:28:39-29:08Z n=13 gaps/CV, hub 00:31:16-43Z 27 s at 2.250 s/verdict, leg [128,184] s, rhythm 1790/1785 s, cross-wave series), 2026-12-15 | 2026-12-15 | method | Two-cluster replicate, leg and condensation comparators, prior same-seat read |
| S7 | `studies/git17-verdict-cluster-timing-wave49-1214.md:34,38,60,72-74,81-85,87-102,119-126` (wave-49 tips 10/13 in correct `burst/t_<row>` form, 348 s spread, conditional hub gap bounds, land steps 885/891 s), 2026-12-15 | 2026-12-15 | method | Carrier-tip form and synchrony comparator; conditional-bounds form; rhythm comparator |
| S8 | `studies/git23-verdict-wave50-ordering-1214.md:15,29,33,56,104-114` (wave-50 train 00:43:57-00:44:16Z n=10 gaps 4,2,2,2,2,2,2,1,2, isolation 889/867 s, tips 0/10, hub window not relayed), 2026-12-15 | 2026-12-15 | tool (peer study) | Previous batch; land-clock rhythm step; hub-NIC precedent |
| S9 | `studies/git31-verdict-cluster-timing-wave47-1214.md:52,61,70-73,100-101` via S6 (wave-47 land 23:58:39-54Z n=5, hub 00:01:17-26Z 9 s at 2.250 s/verdict, leg [143,167] s; wave-46 leg [152,208] s), 2026-12-15 | 2026-12-15 | method | Posting-leg replicate; plateau origin |
| S10 | `studies/lander-wave-batching-1210.md:104-108,164` (cluster = maximal run gaps <=120 s; break rule >120 s; squash caveat), 2026-12-11 | 2026-12-11 | method | Cluster bands, author==committer caveat |
| S11 | `superleader/ready_note.py:96-103` (READY/LANDED/FIX kinds) and `burst/supervisor.py:102-106` (`notes_of` drops event `at`), read 2026-12-15 | 2026-12-15 | tool (code) | Verdict vocabulary; why per-row hub seconds are NIC |
| S12 | `tools/study_freshness_check.py` (60-day tool / 2-year method classes; CLI; `tools/test_study_door.py` absent, `ls tools/` this run), read 2026-12-15 | 2026-12-15 | tool | Dated-source discipline, form note |

Dated tally: S1-S12 = 12 dated sources, 2026-12-11 to 2026-12-15, all inside the 60-day tool class and 2-year method class at reference date 2026-12-15. Proven math flagged and excluded from the count: medians/means of gap lists; CV = population standard deviation / mean; condensation = span/(n-1); rate = n/span; posting-leg bracket arithmetic (including bracket width = land span + hub span); conditional hub-gap bounds (mean exact, median in [0, 51/12] s, max in [2.318, 51] s over 22 non-negative gaps summing to 51 s); inter-batch subtraction; the 867 s / 808 s isolation gaps; and percentage/ratio conversions.

## CHECK

Brief CHECK: `test -f studies/git31-verdict-cluster-timing-wave51b-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git31-verdict-cluster-timing-wave51b-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git31-verdict-cluster-timing-wave51b-1214.md --today 2026-12-15` (expect exit 0, no STALE line).

Suite: `python3 -m pytest -q` in this worktree, measured by the checker sub-agent — pass count carried on this row's RESULT line.

Scope: this row's committed diff is only `studies/git31-verdict-cluster-timing-wave51b-1214.md`; the pre-existing harness `opencode.json` modification is restored before commit and is never staged.

## FILES

studies/git31-verdict-cluster-timing-wave51b-1214.md (new, only changed file)

---

*Study conducted 2026-12-15, reference date 2026-12-15.*
