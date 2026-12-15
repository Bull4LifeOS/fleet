# git31 verdict-cluster-timing-wave57b 1214: verdict cluster timing inside the wave-57 second cohort (hub 2026-12-15T02:33:53-02:35:56Z, 25 landings, 123 s)

Study date: 2026-12-15

Slug: `git31-verdict-cluster-timing-wave57b-1214` · Seat: git31 · This row: `t_261215023731b0ead8` (SL-GOAL fill11 cycle478; allocation git31 verdict-cluster-timing-wave57b; filed 2026-12-15T02:37:31Z, tier D) · Scope: the 25 rows that emptied seats when they landed git at hub 2026-12-15T02:33:53-02:35:56Z (git2, git3x2, git12, git14, git15, git16, git17, git18, git21, git22, git23, git25, git26, git28, git29, git30, git31, git33, git36, git37, git38, git41, git44, git48; proofs PASS) — in git31's second-cohort read (git17's wave-57 first-cohort read and git37's wave-57 third-cohort read are sibling allocations in the same fill and are cited, not duplicated) how the verdicts cluster in time: how many clusters, their spans and cadence, the land-squash train that precedes them, the posting leg between the two, whether the cluster proves the seats finished together, the inter-batch rhythm against the preceding measured trains, and which clocks are measurable here versus NIC. Deliverable: this file only — question, method (row sets + time fields, bands), results table (n + medians/rates), ranked recipe with deciding numbers, limits/unscanned scope, >=5 dated citations.

FILES: studies/git31-verdict-cluster-timing-wave57b-1214.md (new; this file only)

Stand-down (measured 2026-12-15 before this write): `studies/git31-verdict-cluster-timing-wave57b-1214.md` absent; glob `studies/*wave57*` returns nothing (git17 first-cohort and git37 third-cohort wave-57 files likewise absent in this clone at scan, measured 2026-12-15). The pre-existing harness `opencode.json` modification (present before this row's first edit) is outside this brief, is restored before commit, and is never staged.

## STUDY note (FIRST-GO, written before the first body line)

- **ASKS:** One new file answering, with dated evidence and a ranked rule: inside the wave-57 second cohort (25 hub landings at 2026-12-15T02:33:53-02:35:56Z, seats git2, git3x2, git12,14,15,16,17,18,21,22,23,25,26,28,29,30,31,33,36,37,38,41,44,48, proofs PASS), how are the verdicts clustered in time — how many clusters, spans, cadence, the land train before them, the leg between, whether the cluster proves seats finished together, the inter-batch rhythm, and which clocks are measurable versus NIC? Deliverable: this file only — question, method (row sets + time fields, bands), results table (n + medians/rates), ranked recipe with deciding numbers, limits/unscanned scope, >=5 dated citations.
- **BEST:** Extend, do not rebuild. The cluster rule (maximal run, gaps <=120 s) and the two-clocks discipline are owned by `studies/lander-wave-batching-1210.md:104-108,164` (2026-12-11); the two-cluster read (land squashes, then hub verdicts, leg between) plus the subset-sensitivity and sub-batch-sensitivity companions are owned by the same-seat wave-51 second-cohort read (`studies/git31-verdict-cluster-timing-wave51b-1214.md:27,80-97,115-125,173`, 2026-12-15: land n=25/92 s, hub n=23/51 s at 2.318 s/verdict, leg [130,266] s, CV 0.893, tips 0/25). Gap owned here: wave-57 is the first measured wave where the brief's hub denominator (n=25) and the in-clone land train (n=25) agree exactly — no routing-out subset this time — yet both clocks are the loosest yet measured (land 131 s, hub 123 s), and the land train's non-uniformity sits at its head (a 40 s first gap, CV 1.395) rather than mid-train as on wave-51. This second-cohort read therefore prices the wave-57 leg, the head-gap (main-24) sensitivity, and the rhythm extension gap-only against git17's and git37's in-flight sibling reads named in the brief, which are cited, not duplicated. The immediately preceding train is re-measured here only as a replicate.
- **DATA:** Measured 2026-12-15 in this worktree at HEAD `59f18ce` (Feed commit, 2026-12-15T02:39:30Z). Tier M: `git log HEAD` contiguous first-parent chain — 25 squash commits 02:29:14-02:31:25Z (`2655318^..64c3f6b`), one per brief-named seat, all ancestors of HEAD, author==committer timestamp 25/25, row id in the subject 25/25; previous HEAD commit `ce798d3` 02:15:31Z, 823 s before; next HEAD commit `59f18ce` 02:39:30Z, 485 s after. No commit object exists in the hub window: `git rev-list --all --since=2026-12-15T02:33:53Z --until=2026-12-15T02:35:56Z --count` = 0, and all 25 unique all-refs commits in 02:29:14-02:35:56Z are HEAD ancestors (0 non-HEAD). Tier B: hub window, n=25 landed flips, probe claimed17/todo23/blocked15, doubles git1,2,9,10,13,14,16,19,21,24,27,34,40,42, blocked15 rows/14 seats, scoped landed >=2008 (25 new since 2026-12-15T02:28:21Z), from this brief. Tier M carrier tips (correct form `burst/t_<rowid>` and `origin/burst/t_<rowid>`): 0/25 readable in this clone. Tier D: row-id filing decode (chars 2-14 as YYMMDDHHMMSS UTC). Tier NIC: per-row hub seconds, per-row land↔verdict pairing, and 25/25 carrier tips.
- **PLAN:** (1) stand-down above; (2) fix the wave-57 land train as the contiguous HEAD segment `2655318^..64c3f6b` and prove no commit in the hub window and no non-HEAD commit in the land+hub window; (3) tabulate land train rows (seat, hash, row id, filed, commit) for n=25 and the main-24 sensitivity (drop the head commit before the 40 s gap); (4) compute land gaps/median/CV/condensation and sub-batch sensitivity at >5 s, >10 s and >30 s breaks; (5) compute the hub verdict window stats at the tier-B denominator n=25 and the posting-leg brackets on both subsets; (6) check carrier-tip readability in the correct ref form for all 25 rows; (7) inter-batch rhythm on the land clock against the preceding trains (incl. the unpublished 02:14:38Z train, hub NIC); (8) ranked recipe with deciding numbers; (9) brief CHECK + freshness + full suite via the checker sub-agent; (10) commit only this file by explicit path, restoring `opencode.json` first.
- **DONE-10/10:** file exists non-empty; brief CHECK dated-count >= 5; question / method (row sets + time fields + bands) / results table (n + medians/rates) / ranked recipe with deciding numbers / limits + unscanned scope all present with named seats and measured timestamps; `git status` shows only this study file (harness `opencode.json` restored); full suite green with pass count on the RESULT line.

Note on form: the kit preamble names `tools/test_study_door.py` as the FIRST-GO check; that path does not exist in this clone (measured 2026-12-15: `tools/` holds only `study_freshness_check.py` for this purpose), so per in-tree precedent the embedded STUDY note plus the brief CHECK and `tools/study_freshness_check.py` are the operative checks; no door pass is claimed.

DECIDED: primary sets are n=25 on both clocks (brief hub n=25 and in-clone train n=25, seat lists identical measured 2026-12-15 — no subset discrepancy this wave); head-gap sensitivity = main-24 (train minus pos-1 git3 `2655318`, before the 40 s gap) — quoting both wherever they differ, following the wave-51b second-cohort convention of naming the subset on each clock (`studies/git31-verdict-cluster-timing-wave51b-1214.md:21,35`, 2026-12-15).

## Question

For the twenty-five rows the brief lists as landed git in the wave-57 window (hub 2026-12-15T02:33:53-02:35:56Z; seats git2, git3x2, git12,14,15,16,17,18,21,22,23,25,26,28,29,30,31,33,36,37,38,41,44,48; proofs PASS) — how are those verdicts clustered in time in this second-cohort read: one cluster or several, how wide, how fast per verdict, what precedes and follows them, what leg separates the land from the verdict, does the cluster prove the twenty-five seats finished together, and what rhythm separates wave-57 from the preceding trains? A "verdict" here is the kit's own note vocabulary — READY/FIX at the gate, LANDED at the hub (`superleader/ready_note.py:96-103`, read 2026-12-15). The hub LANDED window is relayed (tier B); the git clock carries the land-squash commits (tier M), so wave-57 is read as two stages, exactly as waves 46/47/49/51 were. Wave-57 is the second-cohort ("b") read of this event; git17's wave-57 first-cohort and git37's wave-57 third-cohort reads are sibling allocations in fill11 cycle478 and are cited, not duplicated (brief allocation, tier B). All times UTC.

Bands, fixed before results (2026-12-15): cluster = maximal run whose successive gaps are all <=120 s (the `studies/lander-wave-batching-1210.md:104-108,164` rule, 2026-12-11); big cluster = n>=3; land cluster = maximal run of land-squash commits on HEAD with gaps <=120 s; verdict cluster = the hub LANDED window; posting leg = last land -> first verdict (lower bound) and first land -> last verdict (upper bound), because per-row pairing is NIC; condensation = span/(n-1) seconds per item; rate = n/span; CV = population standard deviation / mean of the gap list (land train only, where per-row times exist); inter-batch idle = previous cluster end -> this cluster start. Sensitivity breaks >5 s, >10 s and >30 s are reported alongside the primary 120 s rule, never used to redefine it.

## Method

Row sets and clocks, never conflated (all UTC; tier M = measured in-clone git, tier B = brief/hub relayed, tier D = row-id decode, tier NIC = not in clone):

- **Wave-57 verdict window (tier B):** hub 2026-12-15T02:33:53Z-02:35:56Z, n=25 landed flips, proofs PASS; probe claimed17/todo23/blocked15, doubles git1,2,9,10,13,14,16,19,21,24,27,34,40,42, blocked15 rows/14 seats, scoped landed >=2008 (25 new since 2026-12-15T02:28:21Z). Span 123 s. Per-row hub second and per-row hub order are NIC.
- **Wave-57 land train (tier M, primary n=25):** the 25 contiguous squash commits `2655318^..64c3f6b` on the first-parent chain of HEAD `59f18ce`, 02:29:14Z-02:31:25Z (131 s), one commit per brief-named seat (seat multiset measured identical to the brief list, git3 twice: sorted lists match, 2026-12-15), row id in the subject 25/25, author==committer (name and timestamp) 25/25, so the commit time is the lander's squash time (the `lander-wave-batching-1210.md` caveat checked, not assumed). Isolated on HEAD by 823 s before (previous commit `ce798d3`, 02:15:31Z) and 485 s after (next commit `59f18ce`, Feed, 02:39:30Z). No commit object exists inside the hub window on any ref: `git rev-list --all --since=2026-12-15T02:33:53Z --until=2026-12-15T02:35:56Z --count` = 0, so the two stages cannot be the same commits. All 25 unique all-refs commits in 02:29:14-02:35:56Z are HEAD ancestors (0 non-HEAD), so no same-window non-HEAD commit needs excluding.
- **Main-24 sensitivity (tier M, n=24):** the same train minus pos-1 git3 (`2655318`, 02:29:14Z), the commit separated from pos-2 by the train's 40 s head gap. Quoted wherever the whole-train figure depends on that one gap. Unlike wave-51 there is no routing-out seat to price: brief n and train n agree at 25 on both clocks (measured, see Results), so the hub denominator is not in dispute this wave.
- **Preceding train replicate (tier M land / hub NIC):** land squashes 2026-12-15T02:14:38-02:15:31Z (n=25, 53 s, measured here from git, HEAD chain `9d9d063^..ce798d3` segment) and no hub window for it is relayed in this clone's evidence (no wave-56 study in tree at scan, 2026-12-15). Used only as the previous measured batch and the land-clock rhythm step; its (absent) study is not rewritten. The train before it (01:58:45-01:59:00Z, n=8) is likewise re-measured here only for rhythm steps.
- **Carrier-tip set (tier M, 0/25 readable):** for each of the 25 train row ids, `git show-ref` holds no ref ending `/<rowid>` under `burst/` or `origin/burst/` (measured 2026-12-15; correct form `burst/t_<rowid>` per `studies/git31-verdict-cluster-timing-wave51b-1214.md:38`, 2026-12-15). No carrier tip is reachable in this clone for any wave-57 row, so no tip→land or tip spread exists here.
- **Filed time (tier D):** row-id decode, chars 2-14 as YYMMDDHHMMSS UTC, for the 25 train rows and for this row (`t_261215023731b0ead8` -> 2026-12-15T02:37:31Z). Used only for batch composition (filed span), not for a cycle-time or claim-age claim (sibling allocations own those).
- **Tier NIC:** per-row hub verdict seconds (`burst/supervisor.py:102-106` `notes_of` returns only `{by, note}` and drops the event `at`, re-read 2026-12-15); per-row land↔verdict pairing; 25/25 carrier tips; the preceding train's hub window; any board export (none in clone).

Derived fields: land-train gap = successive squash difference; span = last minus first; condensation = span/(n-1); rate = n/span; CV = pstdev/mean; posting leg = [last land -> first verdict, first land -> last verdict]. Bands are applied only where per-row times exist; the hub window gets n + span + condensation at its tier-B denominator, plus conditional proven-math bounds on its gap median/max (24 non-negative gaps summing to 123 s: mean exactly 5.125 s, median in [0, 10.25] s, max gap in [5.125, 123] s — the wave-49/51 bounding form at `studies/git31-verdict-cluster-timing-wave51b-1214.md:42,110-111`, 2026-12-15, applied to n=25).

## Results

### Wave-57 land train (tier M, measured 2026-12-15, HEAD `59f18ce`; commit order)

| Pos | Seat | Hash | Row id | Commit (UTC) | Filed (tier D) |
|---:|---|---|---|---|---|
| 1 | git3 | `2655318` | `t_2612142253489e3714` | 2026-12-15T02:29:14Z | 2026-12-14T22:53:48Z |
| 2 | git37 | `e87ca52` | `t_2612150122191e0977` | 2026-12-15T02:29:54Z | 2026-12-15T01:22:19Z |
| 3 | git44 | `5d6d829` | `t_26121501123827c595` | 2026-12-15T02:29:59Z | 2026-12-15T01:12:38Z |
| 4 | git31 | `fc3d2cc` | `t_2612150112264d6ef6` | 2026-12-15T02:30:02Z | 2026-12-15T01:12:26Z |
| 5 | git18 | `e4501e5` | `t_261215011219c291fc` | 2026-12-15T02:30:04Z | 2026-12-15T01:12:19Z |
| 6 | git38 | `91e5e85` | `t_261215012220d5fd69` | 2026-12-15T02:30:08Z | 2026-12-15T01:22:20Z |
| 7 | git36 | `d2143f6` | `t_261215012217962bf2` | 2026-12-15T02:30:15Z | 2026-12-15T01:22:17Z |
| 8 | git48 | `481282a` | `t_261215011246411220` | 2026-12-15T02:30:25Z | 2026-12-15T01:12:46Z |
| 9 | git17 | `8c665a2` | `t_2612150112170b05d4` | 2026-12-15T02:30:27Z | 2026-12-15T01:12:17Z |
| 10 | git41 | `59f9119` | `t_26121501123376eb4d` | 2026-12-15T02:30:30Z | 2026-12-15T01:12:33Z |
| 11 | git33 | `148cfad` | `t_261215011227eaeae6` | 2026-12-15T02:30:33Z | 2026-12-15T01:12:27Z |
| 12 | git12 | `1809417` | `t_2612150112118faa12` | 2026-12-15T02:30:35Z | 2026-12-15T01:12:11Z |
| 13 | git15 | `7394915` | `t_2612150037244fc508` | 2026-12-15T02:30:38Z | 2026-12-15T00:37:24Z |
| 14 | git16 | `1281a0e` | `t_261215011216d2af3d` | 2026-12-15T02:30:50Z | 2026-12-15T01:12:16Z |
| 15 | git14 | `d66f690` | `t_261215011214d60739` | 2026-12-15T02:30:56Z | 2026-12-15T01:12:14Z |
| 16 | git2 | `ccf2da1` | `t_261214233818056e2c` | 2026-12-15T02:30:58Z | 2026-12-14T23:38:18Z |
| 17 | git3 | `826887a` | `t_261214225326e2a7c1` | 2026-12-15T02:31:01Z | 2026-12-14T22:53:26Z |
| 18 | git22 | `65ad0f6` | `t_261215020712ebf4b7` | 2026-12-15T02:31:03Z | 2026-12-15T02:07:12Z |
| 19 | git21 | `9547279` | `t_261215020711a8f201` | 2026-12-15T02:31:06Z | 2026-12-15T02:07:11Z |
| 20 | git28 | `6f815c2` | `t_261215015705ee0e85` | 2026-12-15T02:31:08Z | 2026-12-15T01:57:05Z |
| 21 | git29 | `d0a9995` | `t_26121502072280e5bd` | 2026-12-15T02:31:11Z | 2026-12-15T02:07:22Z |
| 22 | git26 | `9e7d962` | `t_261215020720abf8bc` | 2026-12-15T02:31:15Z | 2026-12-15T02:07:20Z |
| 23 | git23 | `9cb017d` | `t_261215020716948f85` | 2026-12-15T02:31:18Z | 2026-12-15T02:07:16Z |
| 24 | git30 | `e4c4ec5` | `t_261215020723f7dba7` | 2026-12-15T02:31:21Z | 2026-12-15T02:07:23Z |
| 25 | git25 | `64c3f6b` | `t_261215020719d3b1f6` | 2026-12-15T02:31:25Z | 2026-12-15T02:07:19Z |

Filed span: 11637 s = 193.95 min, 2026-12-14T22:53:26Z (pos17, git3 `826887a`) to 2026-12-15T02:07:23Z (pos24, git30) — the filing span is the composition clock only (median filed->land 4656 s, measured 2026-12-15). Seats are not in filed order in the train (the oldest-filed row lands at pos17, the newest-filed at pos18/19/21-25), so train order is the lander's order, not filing order.

Burst cards (tier M, measured 2026-12-15):

| Set | n | Span | Gaps (s) | Median | Mean | Max (position) | CV | Condensation | Rate |
|---|---:|---:|---|---:|---:|---|---:|---:|---:|
| Train n=25 (primary) | 25 | 131 s | 40,5,3,2,4,7,10,2,3,3,2,3,12,6,2,3,2,3,2,3,4,3,3,4 | 3.0 s | 5.458 s | 40 s (1/24, git3→git37) | 1.395 | 5.458 s/commit | 0.191/s |
| Main-24 (sensitivity) | 24 | 91 s | 5,3,2,4,7,10,2,3,3,2,3,12,6,2,3,2,3,2,3,4,3,3,4 | 3.0 s | 3.957 s | 12 s (12/23, git15→git16) | 0.639 | 3.957 s/commit | 0.264/s |
| Preceding train 02:14:38Z (replicate) | 25 | 53 s | 2,2,3,3,2,2,2,2,3,3,1,2,2,2,2,2,2,2,2,4,2,1,2,3 | 2.0 s | 2.208 s | 4 s (20/24) | 0.295 | 2.208 s/commit | 0.472/s |
| wave-51 train (replicate, via wave51b) | 25 | 92 s | 4,3,3,5,3,3,2,1,2,2,2,3,2,2,3,17,11,7,3,5,2,2,3,2 | 3.0 s | 3.833 s | 17 s (16/24) | 0.893 | 3.833 s/commit | 0.272/s |

One cluster at the primary <=120 s rule on both subsets (max gap 40 s << 120 s). But wave-57's train is the first measured train whose largest gap is its first gap: the 40 s head gap (pos1, git3→git37) alone holds 30.5% of the 131 s span, and the three largest gaps (40, 12, 10 s) hold 47.3%. CV is 1.395 whole-train — the highest yet (wave-51: 0.893, preceding train: 0.295) — but falls to 0.639 on the main-24 segment, whose median is unchanged (3.0 s) and whose condensation (3.957 s/commit) is still the loosest segment figure in the replicate set. The loosening vs the preceding train is therefore twofold: one head pause, plus a generally slower body (main-24 mean 3.957 s vs preceding train 2.208 s, max gap 12 s vs 4 s). The 131 s train resolves rows filed across 193.95 min: the land cluster is the lander's cadence, not filing order and not (see carrier tips) seat finishing synchrony.

Sub-batch sensitivity (same trains, tighter breaks; reported, not primary):

| Break | n=25 clusters (sizes, spans) | Main-24 clusters (sizes, spans) |
|---|---|---|
| >120 s (primary) | 1 cluster: [25], 131 s | 1 cluster: [24], 91 s |
| >30 s | 2 clusters: [1] 0 s (git3 `2655318`), [24] 91 s | 1 cluster: [24], 91 s |
| >10 s | 3 clusters: [1] 0 s, [12] 44 s (git37→git15), [12] 35 s (git16→git25) | 2 clusters: [12] 44 s, [12] 35 s |
| >5 s | 6 clusters: [1], [5] 14 s, [1], [6] 13 s, [1], [11] 29 s | 5 clusters (head [1] removed) |

At >30 s the train splits exactly at its head gap; at >10 s it splits into two equal halves of 12 (44 s and 35 s) separated by the 12 s gap at pos13 (git15→git16) — the only >10 s gap inside the main body. No sub-batch split is claimed at the primary rule, since even the max gap (40 s) is far below 120 s.

### Wave-57 verdict window (tier B, brief-relayed)

| Field | Value | Tier |
|---|---|---|
| n (rows, landed flips) | 25 | B |
| Hub window | 2026-12-15T02:33:53Z-02:35:56Z | B |
| Span | 123 s | B |
| Condensation span/(n-1) at n=25 | 5.125 s/verdict | B(derived) |
| Rate | 0.203 verdicts/s | B(derived) |
| Clusters at >120 s rule | 1 cluster, n=25, span 123 s | B+inference |
| Mean gap (conditional on window = first-to-last) | 5.125 s exactly | proven math |
| Median gap (conditional bound) | in [0, 10.25] s | proven math |
| Max gap (conditional bound) | in [5.125, 123] s | proven math |
| Max-gap position, CV, per-row order | NIC | - |
| Condensation at wrong denominator n=24 or n=23 | 5.348 / 5.591 s/verdict — REJECTED (see F5) | arithmetic |

### The posting leg between the two clusters (derived, no per-row pairing)

| Wave | Land cluster | Verdict cluster | Posting leg |
|---|---|---|---|
| wave-57 train n=25 (primary land clock) | 02:29:14-02:31:25Z (n=25, 131 s) | 02:33:53-02:35:56Z (n=25, 123 s) | **148-402 s** |
| wave-57 main-24 sensitivity | 02:29:54-02:31:25Z (n=24, 91 s) | 02:33:53-02:35:56Z (n=25, 123 s) | **148-362 s** |
| wave-51 landed subset (replicate) | 00:58:50-01:00:15Z (n=23, 85 s) | 01:02:25-01:03:16Z (n=23, 51 s) | **130-266 s** |
| wave-49 (replicate) | 00:28:39-00:29:08Z (n=13, 29 s) | 00:31:16-00:31:43Z (n=13, 27 s) | **128-184 s** |
| wave-47 (replicate) | 23:58:39-23:58:54Z (n=5, 15 s) | 00:01:17-00:01:26Z (n=5, 9 s) | **143-167 s** |
| wave-46 (replicate) | 23:28:52-23:29:23Z (n=11, 31 s) | 23:31:55-23:32:20Z (n=11, 25 s) | **152-208 s** |

For wave-57 the lower bound is last land 02:31:25Z -> first verdict 02:33:53Z = 148 s; the upper is first land 02:29:14Z -> last verdict 02:35:56Z = 402 s (362 s on the main-24 segment). Any land↔verdict pairing falls inside its bracket, so both brackets are exact without per-row hub seconds. The lower bound (148 s) exceeds the 120 s break, so at the cluster rule wave-57 is **two** clusters, not one — the fifth consecutive wave with both stages measurable (46, 47, 49, 51, 57) showing the same two-stage structure. The upper bound (402 s) exceeds the previous family union [128,266] s (waves 46/47/49/51) — but the bracket width is exactly land span + hub span (131+123 = 254 s on the train; 91+123 = 214 s on main-24), so the wider bracket is the arithmetic shadow of the two widest measured clusters, not evidence of a slower per-row leg: the lower bound 148 s sits inside the old lower-bound range [128,152] s. Replicate legs via `studies/git31-verdict-cluster-timing-wave51b-1214.md:119-125` (2026-12-15).

### Carrier tips (tier M, 0/25 readable)

| Field | Value |
|---|---|
| Rows with a verifiable `burst/t_<rowid>` or `origin/burst/t_<rowid>` tip | 0/25 |
| Tip spread, tip→land, tip→verdict | NIC (no tip reachable) |

Wave-57 matches wave-51 (0/25) and wave-50 (0/10) on this leg (`studies/git31-verdict-cluster-timing-wave51b-1214.md:131-134`, 2026-12-15) and contrasts with wave-49 (10/13 readable, 348 s hidden spread, same source): not one carrier tip survives in this clone for the twenty-five rows. Readability is a clone/refs property, not a wave property. For wave-57 the arrival spread hidden inside the verdict cluster is entirely unscanned, so nothing in the 123 s verdict cluster (or the 131 s land train) can be read as seat finishing synchrony — the synchrony question is NIC, not answered.

### Cross-wave condensation (dated comparators)

| Wave | n (hub) | Hub span | span/(n-1) | Land condensation | Source |
|---|---:|---:|---:|---:|---|
| wave-28 | 16 | 52 s | 3.467 s/verdict | (per-row gaps) | `studies/git31-verdict-cluster-timing-wave51b-1214.md:140` (2026-12-15) |
| wave-39 | 4 | 8 s | 2.667 s/verdict | — | `studies/git31-verdict-cluster-timing-wave51b-1214.md:142` (2026-12-15) |
| wave-46 | 11 | 25 s | 2.500 s/verdict | 31 s/10 = 3.100 | `studies/git31-verdict-cluster-timing-wave51b-1214.md:143` (2026-12-15) |
| wave-47 | 5 | 9 s | 2.250 s/verdict | 15 s/4 = 3.750 | `studies/git31-verdict-cluster-timing-wave51b-1214.md:144` (2026-12-15) |
| wave-49 | 13 | 27 s | 2.250 s/verdict | 2.417 s/commit | `studies/git31-verdict-cluster-timing-wave51b-1214.md:145` (2026-12-15) |
| wave-51 | 23 | 51 s | 2.318 s/verdict | 3.833 s/commit (n=25) | `studies/git31-verdict-cluster-timing-wave51b-1214.md:147` (2026-12-15) |
| preceding train (02:14:38Z) | NIC | 53 s land | NIC | 2.208 s/commit | this file, tier M |
| wave-57 (this file) | 25 | 123 s | **5.125 s/verdict** | **5.458 s/commit (n=25) / 3.957 (main-24)** | this file, tier B+M |

The dated hub series (3.467 → 2.667 → 2.500 → 2.250 → 2.250 → 2.318) breaks sharply at wave-57: 5.125 s/verdict is 2.21x the wave-51 figure (2.318) and outside the whole 2.25-3.47 band, at the joint-largest n (25). Unlike wave-51's denominator artefact (F5 there), wave-57's loosening is corroborated on the land clock measured per-row (5.458 s/commit whole-train, 3.957 main-24 vs preceding train 2.208): both stages of this wave are wide, the first wave where that is true at n=25. With n and tier differing per wave, "hub condensation plateaued at ~2.3 s/verdict" is now refuted as a floor and survives only as a description of waves 46-51; a single wide wave at n=25 does not establish a new cadence (see Limits).

### Inter-batch rhythm (tier B/M)

| Edge | Value |
|---|---:|
| train 01:28:40Z start -> train 01:43:42Z start | 902 s |
| train 01:43:42Z start -> train 01:58:45Z start | 903 s |
| train 01:58:45Z start -> train 02:14:38Z start | 953 s |
| train 02:14:38Z start -> wave-57 train 02:29:14Z start | 876 s |
| preceding train end 02:15:31Z -> wave-57 start 02:29:14Z | 823 s (14.72 min) |
| train 01:59:00Z end -> train 02:14:38Z start | 938 s (comparator) |
| wave-51 -> wave-57 hub edge (spans intervening trains, hub of 02:14 train NIC) | not a single step — unscanned |

Start-to-start steps into wave-57 are 876-953 s (range 77 s, median 902 s over the four measured steps), extending the ~880-900 s land-step rhythm measured through wave-51 (`studies/git31-verdict-cluster-timing-wave51b-1214.md:155-161`, 2026-12-15: steps 889 s, 867 s into wave-51). The end-to-start step into wave-57 (823 s) is the shortest of the measured series (823-938 s) because the preceding train was the tightest yet (53 s) and wave-57's own start is its isolated head commit — on the main-24 segment start (02:29:54Z) the step is 863 s, back inside the band. This row itself filed 2026-12-15T02:37:31Z (tier D), 95 s after the wave-57 hub window end — a post-wave-57 refill, not a wave-57 landing, excluded from both n.

## Findings

F1. **Wave-57 is one verdict cluster of 25 in 123 s, at 5.125 s/verdict — the loosest hub cadence yet measured.** The hub window 02:33:53-02:35:56Z is well under the 120 s break in gap terms only if no single gap exceeded it (max gap NIC, bound [5.125,123] s); at the derived figures it is one window of 123 s at 0.203 verdicts/s. Per-row hub seconds, median/max gap (point values), max-gap position and CV are NIC; only n, span, the derived cadence at the tier-B denominator and the conditional proven-math bounds are stateable (tier B). At n=25 the 5.125 s/verdict sits outside the entire dated 2.25-3.47 band (waves 28-51).

F2. **The verdict cluster is the second of two clusters, separated by a 148-402 s posting leg (148-362 s on main-24) — the fifth consecutive wave showing this.** The land train runs 02:29:14-02:31:25Z (n=25, 131 s); the hub verdicts run 02:33:53-02:35:56Z (n=25, 123 s). The lower bound 148 s exceeds the 120 s break, so wave-57 is two clusters. Waves 46 ([152,208] s), 47 ([143,167] s), 49 ([128,184] s), 51 ([130,266] s) and 57 ([148,402] s) share a lower bound inside [128,152] s; wave-57's upper bound exceeds the old union only because its bracket width (land span + hub span = 254 s) is the widest yet — cluster widths, not a proven slower leg.

F3. **Wave-57's land train is internally non-uniform at its head, where wave-51's was non-uniform mid-train: one 40 s first gap holds 30.5% of the span.** The 40 s gap (pos1, git3 `2655318` -> git37) is the train max, at the primary rule still inside one cluster (40 s << 120 s), but it drives CV to 1.395 (wave-51: 0.893; preceding train: 0.295) and whole-train condensation to 5.458 s/commit vs 3.957 s/commit on the main-24 body (median unchanged at 3.0 s, body max 12 s). Even the body is the loosest measured segment (mean gap 3.957 s vs preceding train 2.208 s, replicate wave-51 head segment 2.667 s/commit at `studies/git31-verdict-cluster-timing-wave51b-1214.md:97`, 2026-12-15). At >30 s the train splits [1]+[24]; at >10 s [1]+[12] 44 s +[12] 35 s. Any "the lander posts at ~2.2-2.4 s/commit" rule needs the sensitivity breaks (rule 3) before it is quoted over this train.

F4. **No synchrony reading is possible for wave-57: carrier tips are 0/25 readable.** As on wave-51 (0/25) and wave-50 (0/10), this clone holds no `burst/t_<rowid>` ref for any wave-57 row. The 123 s verdict cluster and 131 s land train are the lander's cadence (rows filed across 193.95 min resolved inside 131 s), not evidence the twenty-five seats finished together. The synchrony question is NIC, not answered — the loosest cluster yet is, if anything, weaker evidence of synchrony than the tight ones, but neither direction is measurable without tips.

F5. **Wave-57 has no denominator trap: hub n=25 and train n=25 agree seat-for-seat (measured), so the loose 5.125 s/verdict is not an artefact.** The brief's seat multiset (git3 twice, 24 distinct seats) and the train's seat multiset match exactly (sorted lists equal, 2026-12-15), and both clocks carry n=25. Dividing the 123 s hub span by 24 (main-24 body) would give 5.348 s/verdict and by 23 would give 5.591 — both REJECTED, because the hub counted 25 flips over the same 25 seats the train carries. This is the mirror of wave-51b's F5, where the wrong n=25 denominator manufactured a fake record (2.125 vs true 2.318 s/verdict): here correct denominatoring makes the wave look looser, not tighter, and the cross-clock agreement (land 5.458 whole-train) corroborates it. The only subset worth quoting is the head-gap sensitivity on the land clock (F3), which does not touch the hub denominator.

F6. **Land-step rhythm holds at ~880-950 s start-to-start, but wave-57 breaks the ~2.3 s/verdict hub plateau in the same step.** Four measured start-to-start steps span 876-953 s (median 902 s), consistent with the 867-891 s steps into wave-51 (2026-12-15). The batch cadence is unchanged while both intra-batch clocks widened (land 131 s, hub 123 s at n=25, vs preceding train 53 s land). Batch spacing and intra-batch cadence are separate clocks with separate behaviour; the rhythm claim must not be read as predictability of the cluster width.

F7. **Wave-57's two-stage separation is clean on the exclusion side: zero non-HEAD commits and zero commits in the hub window.** All 25 unique all-refs commits in the land+hub window are HEAD ancestors and the hub window itself holds 0 commits on any ref (measured 2026-12-15), as on wave-51. The preceding train's hub window is NIC in this clone (no study in tree), so the cross-wave leg series cannot be extended through it; the only remaining inferences are per-row land↔verdict pairing (NIC) and whether the 40 s head gap is a lander pause or a late-arriving row (unscannable here — pos1's row `t_2612142253489e3714` was filed 2026-12-14T22:53:48Z, among the oldest in the batch, tier D).

## Ranked recipe: verdict-cluster timing rule for two-stage waves (wave-57b read)

Weights: evidence strength 0.40, measurability 0.25, cost 0.20, misreading risk (5 = safest) 0.15. Scores 1-5.

| Rank | Rule | Evidence | Meas. | Cost | Risk | Weighted |
|---|---|---|---|---|---|---:|
| 1 (WINNER) | **Read a wave as two clusters: land squashes, then hub verdicts, with the leg between — and name the subset on each clock.** Search the git log at least 4 min before the hub window, not only inside it; fix the land train by row id in subject + ancestor of HEAD + first-parent consecutiveness; state the land-clock n and the hub-clock n separately whenever they could differ. Deciding numbers: wave-57 land 02:29:14-02:31:25Z (n=25, 131 s) -> verdict 02:33:53-02:35:56Z (n=25, 123 s), leg [148,402] s, replicating wave-51 [130,266] s and wave-49 [128,184] s lower bounds (measured 2026-12-15). | 5 | 5 | 5 | 4 | **4.85** |
| 2 | **Quote the verdict cluster as n + span + span/(n-1) only, at the tier-B hub denominator, when per-row hub seconds are NIC — and verify that denominator against the train seat list before quoting a record or a break.** Deciding numbers: wave-57 25 verdicts in 123 s = 5.125 s/verdict at the verified n=25 (seat multisets match; wrong n=24 gives 5.348 s/verdict); median/max gap and CV NIC because `notes_of` drops the event `at`. | 4 | 5 | 5 | 5 | **4.60** |
| 3 | **Run sub-batch sensitivity breaks (5 s, 10 s, 30 s) inside any 120 s cluster before quoting a uniform cadence.** Deciding numbers: wave-57 whole-train condensation 5.458 s/commit vs main-24 body 3.957 s/commit; one 40 s head gap holds 30.5% of span; CV 1.395 -> 0.639 without it (all measured 2026-12-15). | 5 | 4 | 4 | 5 | **4.55** |
| 4 | **Check carrier-tip readability in the correct ref form (`burst/t_<rowid>`) before any synchrony claim; report 0/N readable as NIC, never as synchrony.** Deciding numbers: wave-57 tips 0/25 readable vs wave-49 10/13 (348 s hidden spread) and wave-51 0/25 (2026-12-15). | 5 | 3 | 4 | 5 | **4.30** |
| 5 (REJECTED) | **Treat a verdict cluster's width (tight or loose) as seats finishing together or apart, or publish per-row hub gaps / a land↔verdict pairing.** Refuted: per-row hub seconds NIC (only the [148,402] s bracket is exact), tips 0/25 here, and on wave-49 a 27 s cluster hid a >=348 s arrival spread. | 1 | 1 | 5 | 1 | **1.80** |

Winner: rule 1. It is the only rule that reads both measurable stages, names the leg between them, and forces the denominator check that F5 shows is load-bearing in both directions (wave-51's fake record at the wrong n; wave-57's real break at the verified n); rules 2-4 are its reporting companions. Measurable check for a follow-up row: on the next wave, search `git log HEAD` from 5 min before the hub window to 1 min after, form land clusters at the 120 s rule from the contiguous tip chain, verify seat-multiset agreement between brief and train before quoting condensation, re-check the leg lower bound against the [128,152] s family band and the bracket width against land span + hub span, and run the 5 s/10 s/30 s sensitivity — wave-57 at 5.125 s/verdict (n=25) refutes the ~2.3 plateau as a floor, so a further wave near 2.3 at comparable n would re-price F1/F6 as a one-wave widening.

## Limits / unscanned scope

- **Per-row hub verdict seconds are NIC.** `burst/supervisor.py:102-106` `notes_of` returns only `{by, note}` and drops the event `at`; no board export is in this clone. Median/max gap (point values), max-gap position, CV and per-row hub order are unscanned; only n, span, derived cadence at n=25 and conditional proven-math bounds are stated. Whether the 123 s hub window itself contains a >120 s internal break (i.e. two verdict clusters) cannot be excluded from the aggregate — the bound max gap <= 123 s < 2x120 s means at most one such break is possible, and none is claimed (F1).
- **Per-row land↔verdict pairing is NIC.** The [148,402] s (train) / [148,362] s (main-24) legs are exact brackets for any pairing, not per-row values. The bracket width equals land span + hub span, so upper-bound growth across waves must not be read as per-row slowing.
- **Carrier tips are 0/25.** No `burst/t_<rowid>` or `origin/burst/t_<rowid>` ref verifies for any wave-57 row in this clone (measured 2026-12-15, correct ref form); tip spread and tip→land/tip→verdict legs are unscanned in full, so seat synchrony is NIC (F4). Tip readability differed in git17's wave-49 clone (10/13): a refs-availability property, not a wave property — a future clone with the refs fetched could price wave-57 synchrony and would supersede F4's NIC, not F1-F3.
- **No routing-out discrepancy this wave (measured).** Brief seat multiset equals train seat multiset (git3 twice, 2026-12-15); both clocks n=25. This closes wave-51b's subset question for wave-57 only — if git17's or git37's sibling reads (tier B, in flight at scan) report a different hub n, this file's tier-B window is the brief's, not theirs.
- **Preceding train's hub window is NIC.** The 02:14:38-02:15:31Z train (n=25, 53 s) is measured in-clone (tier M) but no hub window for it is relayed in this clone's evidence and no wave-56 study is in tree at scan (glob `studies/*wave56*` empty, measured 2026-12-15); the wave-51→wave-57 hub edge therefore spans unmeasured batches and the rhythm claim rests on the land clock.
- **Git17/git37 wave-57 sibling reads are in flight, not landed.** Per the brief they are sibling allocations in fill11 cycle478 (tier B); glob measured 2026-12-15 shows no `studies/*wave57*` file in this clone. This second-cohort file is gap-only against them and prices only the wave-57 leg, head-gap sensitivity and rhythm angles above.
- **Cross-wave condensation mixes tiers and n.** Waves 28/39/46/47/49/51 carry hub aggregates (tier B) with land replicates of varying completeness, wave-57's hub is tier B at n=25, and n ranges 4-25; the refuted ~2.3 s/verdict plateau (F1) was a five-wave description, and wave-57 alone does not establish a new cadence — one wide wave could be a lander pause pattern (cf. the 40 s head gap) that per-row hub seconds (NIC) would be needed to resolve.
- **Sensitivity breaks are diagnostic, not clusters.** The >5 s / >10 s / >30 s splits describe where the 131 s train pauses; at the primary 120 s rule wave-57 remains one land cluster and one verdict window. No seat-level claim is made about pos1 git3 (`2655318`) beyond its position and gap.
- **Single wave, single day for the new numbers.** Wave-57 is one 25-row train on 2026-12-15; the leg and two-stage conclusions rest on the five-wave replicate (46/47/49/51/57), not on wave-57 alone.
- **External lander unscanned.** The burst lander implementation is not in this repo; queue citations describe the in-repo pass only.
- **Delivery form:** this file is the only change; the pre-existing harness `opencode.json` edit is restored before commit and is never staged.

## Sources (dated; reference date 2026-12-15)

Age classes per `tools/study_freshness_check.py` (60-day tool/data class, 2-year method class): tool rows within 60 days of 2026-12-15; method rows within 2 years; proven math flagged and excluded from the count.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | Brief of row `t_261215023731b0ead8` (SL-GOAL fill11 cycle478, allocation git31 verdict-cluster-timing-wave57b): 25 rows landed git at hub 2026-12-15T02:33:53-02:35:56Z, seats git2, git3x2, git12,14,15,16,17,18,21,22,23,25,26,28,29,30,31,33,36,37,38,41,44,48, proofs PASS; probe claimed17/todo23/blocked15; doubles git1,2,9,10,13,14,16,19,21,24,27,34,40,42; blocked15/14 seats; scoped landed >=2008 (25 new since 02:28:21Z); git17 first-cohort and git37 third-cohort sibling allocations | 2026-12-15 | tool (board relay) | Batch definition, hub window, n=25 hub denominator, proofs, second-cohort framing |
| S2 | `git log HEAD` at HEAD `59f18ce` (Feed commit, 2026-12-15T02:39:30Z), measured 2026-12-15: 25 contiguous land squashes `2655318^..64c3f6b` 02:29:14-02:31:25Z, one per brief-named seat, row id in subject 25/25, author==committer 25/25; preceding train 02:14:38-02:15:31Z n=25 as HEAD segment; previous HEAD commit `ce798d3` 02:15:31Z (823 s before); next HEAD commit `59f18ce` 02:39:30Z (485 s after) | 2026-12-15 | tool (git measurement) | Land train rows, gaps, span, CV, condensation, sensitivity splits, rhythm steps |
| S3 | `git rev-list --all --since=2026-12-15T02:33:53Z --until=2026-12-15T02:35:56Z --count` = 0 and all-refs log 02:29:14-02:35:56Z = 25 unique commits, all HEAD ancestors, measured 2026-12-15 | 2026-12-15 | tool (git measurement) | No commit in hub window on any ref; no non-HEAD exclusion needed |
| S4 | `git show-ref` scan for `burst/t_<rowid>` and `origin/burst/t_<rowid>` for all 25 wave-57 row ids, measured 2026-12-15: 0/25 verify | 2026-12-15 | tool (git measurement) | Carrier-tip readability 0/25; synchrony NIC |
| S5 | `studies/git31-verdict-cluster-timing-wave51b-1214.md:21,27,35,38,42,80-97,110-125,131-134,140-149,155-173` (wave-51 second-cohort form: subset convention, cluster bands, train n=25/92 s CV 0.893, hub n=23/51 s at 2.318 s/verdict, leg [130,266] s, tips 0/25, cross-wave condensation series, rhythm 867/889 s, denominator-trap F5), 2026-12-15 | 2026-12-15 | method | Same-seat second-cohort template; comparators for leg, condensation, rhythm, tips |
| S6 | `studies/lander-wave-batching-1210.md:104-108,164` (cluster = maximal run gaps <=120 s; break rule >120 s; squash caveat), 2026-12-11 | 2026-12-11 | method | Cluster bands, author==committer caveat |
| S7 | `superleader/ready_note.py:96-103` (READY/LANDED/FIX kinds) and `burst/supervisor.py:102-106` (`notes_of` drops event `at`), read 2026-12-15 | 2026-12-15 | tool (code) | Verdict vocabulary; why per-row hub seconds are NIC |
| S8 | `tools/study_freshness_check.py` (60-day tool / 2-year method classes; CLI; `tools/test_study_door.py` absent, `ls tools/` this run), read 2026-12-15 | 2026-12-15 | tool | Dated-source discipline, form note |

Dated tally: S1-S8 = 8 dated sources, 2026-12-11 to 2026-12-15, all inside the 60-day tool class and 2-year method class at reference date 2026-12-15. Proven math flagged and excluded from the count: medians/means of gap lists; CV = population standard deviation / mean; condensation = span/(n-1); rate = n/span; posting-leg bracket arithmetic (including bracket width = land span + hub span); conditional hub-gap bounds (mean exact, median in [0, 10.25] s, max in [5.125, 123] s over 24 non-negative gaps summing to 123 s); inter-batch subtraction; the 823 s / 485 s isolation gaps; filed-span and filed->land median conversions; percentage/ratio conversions.

## CHECK

Brief CHECK: `test -f studies/git31-verdict-cluster-timing-wave57b-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git31-verdict-cluster-timing-wave57b-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git31-verdict-cluster-timing-wave57b-1214.md --today 2026-12-15` (expect exit 0, no STALE line).

Suite: `python3 -m pytest -q` in this worktree, measured by the checker sub-agent — pass count carried on this row's RESULT line.

Scope: this row's committed diff is only `studies/git31-verdict-cluster-timing-wave57b-1214.md`; the pre-existing harness `opencode.json` modification is restored before commit and is never staged.

## FILES

studies/git31-verdict-cluster-timing-wave57b-1214.md (new, only changed file)

---

*Study conducted 2026-12-15, reference date 2026-12-15.*
