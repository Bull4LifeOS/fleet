# git39 verdict-cluster-timing-wave60b 1214: verdict cluster timing inside the wave-60 second cohort (git train 2026-12-15T02:58:55-02:59:52Z, hub 2026-12-15T03:02:19-03:03:18Z, 25 landings, 59 s)

Study date: 2026-12-15

Slug: `git39-verdict-cluster-timing-wave60b-1214` · Seat: git39 · This row: `t_2612150308363ccbed` (SL-GOAL fill25 cycle481; allocation git39 verdict-cluster-timing-wave60b; filed 2026-12-15T03:08:36Z, tier D) · Scope: the 25 rows that emptied seats when they landed git at hub 2026-12-15T03:02:19-03:03:18Z (git2, git3, git8, git10, git11, git12, git13, git14, git15, git16, git17, git18, git19, git20, git36, git39, git41, git42, git43, git44, git45, git46, git47, git49, git50; proofs PASS) — in git39's second-cohort read (git17's wave-60 first-cohort timing read, git43's wave-60 ordering read, git47's and git49's wave-60 cluster reads are sibling allocations in the same fill and are cited, not duplicated) — how the verdicts cluster in time: how many clusters, spans and cadence, the land-squash train before them, the posting leg between the two, whether the cluster proves the seats finished together, the inter-batch rhythm, and which clocks are measurable here versus NIC. Deliverable: this file only — question, method (row sets + time fields, bands), results table (n + medians/rates), ranked recipe with deciding numbers, limits/unscanned scope, >=5 dated citations.

FILES: studies/git39-verdict-cluster-timing-wave60b-1214.md (new; this file only)

Stand-down (measured 2026-12-15 before this write): `studies/git39-verdict-cluster-timing-wave60b-1214.md` absent; glob `studies/*wave60*` returns nothing in this clone, so no wave-60 study has landed here yet. The pre-existing harness `opencode.json` modification (present before this row's first edit) was restored with `git checkout -- opencode.json` before measuring, is outside this brief, and is never staged.

## STUDY note (FIRST-GO, written before the first body line)

- **ASKS:** One new file answering, with dated evidence and a ranked rule: inside the wave-60 second cohort (25 landings that emptied seats git2,3,8,10,11,12,13,14,15,16,17,18,19,20,36,39,41,42,43,44,45,46,47,49,50 at hub 2026-12-15T03:02:19-03:03:18Z, proofs PASS), how are the verdicts clustered in time — how many clusters, spans, cadence, the land train before them, the leg between, whether the cluster proves seats finished together, the inter-batch rhythm, and which clocks are measurable versus NIC? Deliverable: this file only — question, method (row sets + time fields, bands), results table (n + medians/rates), ranked recipe with deciding numbers, limits/unscanned scope, >=5 dated citations.
- **BEST:** Extend, do not rebuild. The cluster rule (maximal run, gaps <=120 s) and the two-clocks discipline are owned by `studies/lander-wave-batching-1210.md:104-108,164` (2026-12-11); the two-stage read (land squashes, then hub verdicts, leg between) was extended to wave-56 at n=23 (`studies/git39-verdict-cluster-timing-wave56-1214.md:112,120-122`, 2026-12-15: leg [116,222] s, lower bound first straddling the 120 s break) and to the second-cohort form at wave-57b (`studies/git31-verdict-cluster-timing-wave57b-1214.md:14,21,81-97,126,194`, 2026-12-15: head-gap sensitivity, leg [148,402] s, hub 5.125 s/verdict outside the 2.25-3.47 band, with the stated follow-up test "a further wave near 2.3 at comparable n would re-price F1/F6 as a one-wave widening"). Gap owned here: wave-60 is the first measured wave after wave-57 that can run that test — hub n=25 and train n=25 seat sets identical (measured 2026-12-15, no routing-out subset on either clock), yet the land head is uniform (eleven straight 2 s gaps, so the wave-57b head-gap sensitivity is a negative control here) and the leg lower bound returns above 120 s. This file is gap-only against the in-flight same-fill siblings (git17 wave-60 timing, git43 wave-60 ordering, git47/git49 wave-60 cluster; brief allocation, tier B), cited not duplicated; ordering is not re-measured here.
- **DATA:** Measured 2026-12-15 in this worktree at HEAD `6c150cb6684565099ecff67e4e8d9b992e1912ab` (committer 2026-12-15T03:14:20Z; -05:00 stamps converted to UTC before every subtraction). Tier M: `git log --first-parent` gives a contiguous 25-commit run 2026-12-15T02:58:55-02:59:52Z (`3af8cc1` git16 through `0e65fc7` git8), seat multiset identical to the brief's 25 seats 25/25, author==committer timestamp 25/25, row id in the subject 25/25, one file per commit 23/25 (the two SL-PLAN round-55 commits `3af8cc1` git16 and `ad1f013` git12 carry 2 files each); previous first-parent commit `00e5b8f` at 02:43:45Z (910 s before the run), next `4379a4c` (Feed) at 03:09:05Z (553 s after), next train start `1437729` at 03:13:53Z. `git log --all` 02:58:55-03:03:18Z returns exactly these 25 objects; `git rev-list --all --since=2026-12-15T03:02:19Z --until=2026-12-15T03:03:18Z --count` = 0. Tier B: hub window, n=25, seat list and proofs PASS from this brief. Tier M carrier tips: `burst/<rowid>` or `origin/burst/<rowid>` verifies for 2/25 rows at this later freeze (git36 `d518143` 2026-12-15T02:50:15Z, git39 `225ab09` 2026-12-15T02:50:32Z); `--all --grep=<rowid>` returns 2 objects for those 2 rows (carrier + squash) and exactly 1 (the squash) for the other 23. Tier D: row-id filing decode (chars 2-14 as YYMMDDHHMMSS UTC). Tier NIC: per-row hub seconds, per-row land↔verdict pairing, and 23/25 carrier tips.
- **PLAN:** (1) stand-down above; (2) fix the wave-60 land set as the contiguous HEAD chain segment, primary n=25 (brief and train agree), head-drop n=24 as sensitivity; (3) tabulate land rows (seat, hash, row id, filed, commit); (4) burst stats + sub-batch sensitivity at fixed breaks, reported beside, never pooled; (5) hub window stats and posting-leg bracket on both bases; (6) carrier-tip recheck at this freeze; (7) inter-batch rhythm on the git clock against the wave-57 train before and the 03:13:53Z train after; (8) cross-wave condensation/leg comparison against waves 56 and 57 on the dated series; (9) ranked recipe with deciding numbers; (10) brief CHECK + freshness + full suite via the checker; (11) commit only this file by explicit path.
- **DONE-10/10:** file exists non-empty; brief CHECK dated-count >= 5; question / method (row sets + time fields + bands) / results table (n + medians/rates) / ranked recipe with deciding numbers / limits + unscanned scope all present with named seats and measured timestamps; `git status` shows only this study file; full suite green with pass count on the RESULT line.

Note on form: the kit preamble names `tools/test_study_door.py` as the FIRST-GO check; that path does not exist in this clone (measured 2026-12-15: `tools/` holds only `study_freshness_check.py`), so per in-tree precedent (`studies/git31-verdict-cluster-timing-wave57b-1214.md:19`, 2026-12-15) the embedded STUDY note plus the brief CHECK and `tools/study_freshness_check.py` are the operative checks; no door pass is claimed.

DECIDED: primary set is n=25 on both clocks (brief hub n=25 and in-clone train n=25, seat lists identical measured 2026-12-15 — no subset discrepancy this wave, unlike wave-56's n=23 vs 25); head-drop sensitivity = train minus pos-1 git16 `3af8cc1` (n=24) — quoting both wherever they differ, following the wave-57b second-cohort convention (`studies/git31-verdict-cluster-timing-wave57b-1214.md:21,35`, 2026-12-15).

## Question

For the twenty-five rows the brief lists as landed git in the wave-60 window (hub 2026-12-15T03:02:19-03:03:18Z; seats git2, git3, git8, git10, git11, git12, git13, git14, git15, git16, git17, git18, git19, git20, git36, git39, git41, git42, git43, git44, git45, git46, git47, git49, git50; proofs PASS) — how are those verdicts clustered in time in this second-cohort read: one cluster or several, how wide, how fast per verdict, what precedes and follows them, what leg separates the land from the verdict, does the cluster prove the twenty-five seats finished together, and what rhythm separates wave-60 from the trains before and after it? A "verdict" here is the kit's own note vocabulary — READY/FIX at the gate, LANDED at the hub (`superleader/ready_note.py:96-103`, read 2026-12-15). The hub LANDED window is relayed (tier B); the git clock carries the land-squash commits (tier M), so wave-60 is read as two stages, exactly as waves 46/47/49/51/52/56/57 were. "Second cohort" names this seat's read of the one wave-60 event, not a second burst (the wave-56b/wave-57b form, `studies/git49-verdict-wave56-cluster-b-1214.md:5,13-15`, 2026-12-15). All times UTC.

Bands, fixed before results (2026-12-15): cluster = maximal run whose successive gaps are all <=120 s (the `studies/lander-wave-batching-1210.md:104-108,164` rule, 2026-12-11); big cluster = n>=3; land cluster = maximal run of land-squash commits on HEAD with gaps <=120 s; verdict cluster = the hub LANDED window; posting leg = last land -> first verdict (lower bound) and first land -> last verdict (upper bound), because per-row pairing is NIC; condensation = span/(n-1) seconds per item; rate = n/span; CV = population standard deviation / mean of the gap list (land cluster only, where per-row times exist); inter-batch idle = previous commit end -> this batch start; sensitivity breaks fixed before results: 1, 2, 3, 4, 5, 10, 30, 60, 120, 300, 600, 900 s.

## Method

Row sets and clocks, never conflated (all UTC; tier M = measured in-clone git, tier B = brief/hub relayed, tier D = row-id decode, tier NIC = not in clone):

- **Wave-60 verdict window (tier B, primary n=25):** hub 2026-12-15T03:02:19Z-03:03:18Z, n=25, seats as in the Scope line, proofs PASS. Span 59 s. Probe at filing: claimed16 todo9 blocked15, doubles git1,9,10,21,24,27,34,40, zero-open = exactly the 25 brief seats, blocked15 rows/14 seats cited not edited, scoped landed >=2034 (25 new since 2026-12-15T02:57:46Z) — all tier B from this row's brief (2026-12-15). Per-row hub second and per-row hub order are NIC.
- **Wave-60 land set (tier M, primary n=25):** on first-parent, a contiguous 25-commit run 02:58:55-02:59:52Z (`3af8cc1` git16 through `0e65fc7` git8), one commit per brief seat (seat set measured identical to the brief list, 25 distinct seats, 2026-12-15), row id in the subject 25/25, author==committer timestamp 25/25, one file per commit 23/25 (exceptions: `3af8cc1` git16 SL-PLAN round 55 areas E F and `ad1f013` git12 SL-PLAN round 55 areas I, 2 files each — plan commits land 2 docs, so commit time is still the lander's squash time; the `lander-wave-batching-1210.md` caveat is checked, not assumed). The previous first-parent commit (`00e5b8f`, git24) sits 910 s before the run and the next (`4379a4c`, Feed) 553 s after its end, so on HEAD the run is isolated by >120 s breaks on both sides. `git log --all` over 02:58:55-03:03:18Z returns exactly these 25 objects, all HEAD ancestors (0 non-HEAD): no boundary commit sits inside or beside the land window. No commit object exists inside the hub window on any ref: `git rev-list --all --since=2026-12-15T03:02:19Z --until=2026-12-15T03:03:18Z --count` = 0, so the two stages cannot be the same commits.
- **Head-drop sensitivity (tier M, n=24):** the same train minus pos-1 git16 (`3af8cc1`, 02:58:55Z). Priced because the wave-57b second-cohort form owns a head-gap sensitivity (`studies/git31-verdict-cluster-timing-wave57b-1214.md:35`, 2026-12-15); here it is a negative control — the head gap is 2 s, so dropping pos-1 should move nothing (see Results).
- **Neighbour batches (tier M):** before — the wave-57 train 02:29:14-02:31:25Z (`2655318`..`64c3f6b`, n=25, 131 s, `studies/git31-verdict-cluster-timing-wave57b-1214.md:49-73`, 2026-12-15) and the single intervening HEAD commit `00e5b8f` (git24) at 02:43:45Z; after — Feed `4379a4c` at 03:09:05Z and the next train head `1437729` (git5) at 03:13:53Z (15 commits 03:13:53-03:14:20Z to HEAD `6c150cb`; used only as the right-hand rhythm edge, truncated at HEAD, its own hub window NIC). Used only for inter-batch rhythm.
- **Carrier-tip set (tier M, 2/25 readable):** for each of the 25 train row ids, `git rev-parse --verify` on `burst/<rowid>` and `origin/burst/<rowid>` (correct form per `studies/git31-verdict-cluster-timing-wave57b-1214.md:37`, 2026-12-15) verifies for 2 rows only: git36 `t_2612150237357d5348` (`d518143`, 2026-12-15T02:50:15Z) and git39 `t_261215022806dcb2e1` (`225ab09`, 2026-12-15T02:50:32Z); `--all --grep=<rowid>` returns exactly those carrier commits plus the squash (2 objects) for those 2 rows, and exactly 1 object (the squash) for the other 23 (measured 2026-12-15 at HEAD `6c150cb`). No other carrier tip is reachable in this clone, so tip spread over the cohort is NIC in full; the 2 readable tips price a 2-row pair only (Results).
- **Filed time (tier D):** row-id decode, chars 2-14 as YYMMDDHHMMSS UTC, for the 25 train rows and for this row (`t_2612150308363ccbed` -> 2026-12-15T03:08:36Z). Proxy age = filed -> land seconds, an upper bound on true READY age, never labelled READY age. Used for composition only, not for a cycle-time claim (sibling allocations own those).
- **Tier NIC:** per-row hub verdict seconds (`burst/supervisor.py:102-106` `notes_of` returns only `{by, note}` and drops the event `at`, re-read 2026-12-15); per-row land↔verdict pairing; 23/25 carrier tips; any board export (none in clone).

Derived fields: land-cluster gap = successive squash difference; span = last minus first; condensation = span/(n-1); rate = n/span; CV = pstdev/mean; posting leg = [last land -> first verdict, first land -> last verdict]; bracket width = land span + hub span (identity). Bands are applied only where per-row times exist; the hub window gets n + span + condensation plus conditional gap bounds (proven math over n-1 non-negative gaps summing to the span).

## Results

### Wave-60 land cluster, n=25 (tier M, measured 2026-12-15, HEAD `6c150cb`)

| Pos | Seat | Hash | Row id | Land squash (UTC) | Filed (tier D) | Proxy age filed->land (s) |
|---:|---|---|---|---|---|---:|
| 1 | git16 | `3af8cc1` | `t_2612150239384ee0dc` | 2026-12-15T02:58:55Z | 2026-12-15T02:39:38Z | 1157 |
| 2 | git15 | `85feb51` | `t_2612150239388a75ae` | 2026-12-15T02:58:57Z | 2026-12-15T02:39:38Z | 1159 |
| 3 | git3 | `2577c95` | `t_2612150239305f73ae` | 2026-12-15T02:58:59Z | 2026-12-15T02:39:30Z | 1169 |
| 4 | git44 | `3d432af` | `t_2612150237416312ca` | 2026-12-15T02:59:01Z | 2026-12-15T02:37:41Z | 1280 |
| 5 | git12 | `ad1f013` | `t_261215023938ae5103` | 2026-12-15T02:59:03Z | 2026-12-15T02:39:38Z | 1165 |
| 6 | git42 | `bb0586e` | `t_261215022809b5f3d7` | 2026-12-15T02:59:05Z | 2026-12-15T02:28:09Z | 1856 |
| 7 | git46 | `f303fb7` | `t_2612150228144b5a2f` | 2026-12-15T02:59:07Z | 2026-12-15T02:28:14Z | 1853 |
| 8 | git14 | `1e2e758` | `t_261215023938290f53` | 2026-12-15T02:59:09Z | 2026-12-15T02:39:38Z | 1171 |
| 9 | git18 | `fbcbc57` | `t_261215023730a46fb6` | 2026-12-15T02:59:11Z | 2026-12-15T02:37:30Z | 1301 |
| 10 | git50 | `af0de0c` | `t_2612150228190babe6` | 2026-12-15T02:59:13Z | 2026-12-15T02:28:19Z | 1854 |
| 11 | git19 | `f47c565` | `t_261215022758605fce` | 2026-12-15T02:59:15Z | 2026-12-15T02:27:58Z | 1877 |
| 12 | git41 | `d0254eb` | `t_261215023739e2897b` | 2026-12-15T02:59:17Z | 2026-12-15T02:37:39Z | 1298 |
| 13 | git17 | `d4af0fe` | `t_261215023728ca0145` | 2026-12-15T02:59:20Z | 2026-12-15T02:37:28Z | 1312 |
| 14 | git20 | `de27ec4` | `t_261215022759743647` | 2026-12-15T02:59:21Z | 2026-12-15T02:27:59Z | 1882 |
| 15 | git13 | `4ebe252` | `t_2612150227566b452b` | 2026-12-15T02:59:24Z | 2026-12-15T02:27:56Z | 1888 |
| 16 | git2 | `4dfb0bc` | `t_26121502282182e377` | 2026-12-15T02:59:27Z | 2026-12-15T02:28:21Z | 1866 |
| 17 | git49 | `2345feb` | `t_2612150228181c9ece` | 2026-12-15T02:59:29Z | 2026-12-15T02:28:18Z | 1871 |
| 18 | git43 | `70a259c` | `t_2612150228113f7f8c` | 2026-12-15T02:59:31Z | 2026-12-15T02:28:11Z | 1880 |
| 19 | git45 | `4fe8394` | `t_261215022813b1dca0` | 2026-12-15T02:59:34Z | 2026-12-15T02:28:13Z | 1881 |
| 20 | git47 | `c667011` | `t_261215022816c53fc5` | 2026-12-15T02:59:38Z | 2026-12-15T02:28:16Z | 1882 |
| 21 | git36 | `f044345` | `t_2612150237357d5348` | 2026-12-15T02:59:41Z | 2026-12-15T02:37:35Z | 1326 |
| 22 | git11 | `6b6ad51` | `t_2612150227545efdd7` | 2026-12-15T02:59:44Z | 2026-12-15T02:27:54Z | 1910 |
| 23 | git39 | `535ed6b` | `t_261215022806dcb2e1` | 2026-12-15T02:59:47Z | 2026-12-15T02:28:06Z | 1901 |
| 24 | git10 | `4bbb66f` | `t_2612150237262135b4` | 2026-12-15T02:59:49Z | 2026-12-15T02:37:26Z | 1343 |
| 25 | git8 | `0e65fc7` | `t_261215022751cfc6cb` | 2026-12-15T02:59:52Z | 2026-12-15T02:27:51Z | 1921 |

Burst card (n=25): span 57 s, gaps 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 3, 1, 3, 3, 2, 2, 3, 4, 3, 3, 3, 2, 3 s, median 2.0 s, mean 2.375 s, max 4 s (the git45->git47 gap, 0-based index 18/23 = 0.783), CV 0.267, condensation 2.375 s/commit, rate 0.439 commits/s, span/n 2.280 s/row. One cluster (<120 s). The 25 land squashes are 57 s wide; the 25 rows were filed across only 707 s (2026-12-15T02:27:51Z git8 to 2026-12-15T02:39:38Z git16/git15/git12/git14; proxy ages 1157-1921 s, median 1854 s): compression 707/57 = 12.4x — a fresh two-fill drain (cycle477 rows filed 02:27:51-02:28:21Z, cycle478 rows and round-55 plans filed 02:37:26-02:39:38Z), not the multi-hour backlog of wave-56 (7786 s, `studies/git39-verdict-cluster-timing-wave56-1214.md:71`, 2026-12-15) or wave-57 (11637 s, `studies/git31-verdict-cluster-timing-wave57b-1214.md:75`, 2026-12-15). Gap counts: one 1 s, fourteen 2 s, eight 3 s, one 4 s (proven math over the gap list).

### Head-drop and sub-batch sensitivities (tier M, bands fixed before results, n=25)

| Basis / break | n | Span | Condensation | Median gap | CV | Clusters |
|---|---:|---:|---:|---:|---:|---|
| Primary train | 25 | 57 s | 2.375 s/commit | 2.0 s | 0.267 | 1 at every break >=4 s |
| Head-drop (minus pos-1 git16) | 24 | 55 s | 2.391 s/commit | 2.0 s | 0.268 | 1 at every break >=4 s |
| Break >3 s | 25 | — | — | — | — | 2 clusters: 19, 6 |
| Break >2 s | 25 | — | — | — | — | 10 clusters: 12, 2, 1, 3, 1, 1, 1, 1, 2, 1 |

The head-drop moves nothing (span -2 s, CV 0.267 -> 0.268, median unchanged) — the exact negative of wave-57b, where dropping the head commit before the 40 s gap moved CV 1.395 -> 0.639 (`studies/git31-verdict-cluster-timing-wave57b-1214.md:82,86`, 2026-12-15). Wave-60's only forced split is at any break in (3, 4): the single 4 s gap (git45 `4fe8394` 02:59:34Z -> git47 `c667011` 02:59:38Z, position 0.783) divides a head nineteen from a tail six; without that one gap CV moves only 0.267 -> 0.237 (proven math). The pass is **one cluster for every break band from 4 s to 900 s** (225x stability), with no head pause and no mid-train shoulder.

### Wave-60 verdict window (tier B, brief-relayed)

| Field | Value | Tier |
|---|---|---|
| n (rows) | 25 | B |
| Hub window | 2026-12-15T03:02:19Z-03:03:18Z | B |
| Span | 59 s | B |
| Condensation span/(n-1) | 2.458 s/verdict | B(derived) |
| Rate | 0.424 verdicts/s | B(derived) |
| Clusters at >120 s rule | 1 cluster, n=25, span 59 s | B+inference |
| Mean gap (conditional on window = first-to-last) | 2.458 s exactly | proven math |
| Median gap (conditional bound) | in [0, 4.917] s | proven math |
| Max gap (conditional bound) | in [2.458, 59] s | proven math |
| CV, max-gap position, per-row order | NIC | - |

### The posting leg between the two clusters (derived, no per-row pairing)

| Wave | Land cluster | Verdict cluster | Posting leg |
|---|---|---|---:|
| wave-60 (this file, primary) | 02:58:55-02:59:52Z (n=25, 57 s) | 03:02:19-03:03:18Z (n=25, 59 s) | **[147, 263] s** |
| wave-60 head-drop sensitivity | 02:58:57-02:59:52Z (n=24, 55 s) | 03:02:19-03:03:18Z (n=25 window) | **[147, 261] s** |
| wave-57 | 02:29:14-02:31:25Z (n=25, 131 s) | 02:33:53-02:35:56Z (n=25, 123 s) | **148-402 s** |
| wave-56 matched | 02:14:42-02:15:31Z (n=23, 49 s) | 02:17:27-02:18:24Z (n=23, 57 s) | **116-222 s** |
| wave-51 landed subset | 00:58:50-01:00:15Z (n=23, 85 s) | 01:02:25-01:03:16Z (n=23, 51 s) | **130-266 s** |
| wave-49 | 00:28:39-00:29:08Z (n=13, 29 s) | 00:31:16-00:31:43Z (n=13, 27 s) | **128-184 s** |
| wave-47 | 23:58:39-23:58:54Z (n=5, 15 s) | 00:01:17-00:01:26Z (n=5, 9 s) | **143-167 s** |
| wave-46 (replicate) | 23:28:52-23:29:23Z (n=11, 31 s) | 23:31:55-23:32:20Z (n=11, 25 s) | **152-208 s** |

For wave-60 the lower bound is last land 02:59:52Z -> first verdict 03:02:19Z = 147 s; the upper is first land 02:58:55Z -> last verdict 03:03:18Z = 263 s. Any land↔verdict pairing falls inside [147,263] s, so the bracket is exact without per-row hub seconds. Bracket width = 57 + 59 = 116 s (proven-math identity). Edge-to-edge offsets (order-preserved inference only, not per-row measurement): start-start +204 s, end-end +206 s (rise 2 s = 59-57 exactly); the hub window (59 s) is 2 s wider than the git span (57 s), a 3.5% window-width expansion. Unlike wave-56, whose lower bound 116 s straddled the 120 s break (`studies/git39-verdict-cluster-timing-wave56-1214.md:122,168`, 2026-12-15), wave-60's lower bound 147 s clears the break by 27 s and sits inside the [128,152] s lower-bound family of waves 46/47/49/51/57 (152/143/128/130/148 s): the two-stage separation is bracket-proven again on this wave.

### Carrier tips (tier M, 2/25 readable at this freeze)

| Field | Value |
|---|---|
| Rows with a verifiable `burst/<rowid>` or `origin/burst/<rowid>` tip | 2/25 (git36, git39) |
| Readable tip commits | git36 `d518143` 2026-12-15T02:50:15Z; git39 `225ab09` 2026-12-15T02:50:32Z (17 s apart) |
| Tip -> land squash (the 2 rows) | git36: 566 s (02:50:15Z -> 02:59:41Z); git39: 555 s (02:50:32Z -> 02:59:47Z) |
| Tip spread, tip->land, tip->verdict for the other 23 rows | NIC (no tip reachable) |

Wave-60 contrasts with wave-56 (0/23, `studies/git39-verdict-cluster-timing-wave56-1214.md:128-132`, 2026-12-15) and wave-57 (0/25, `studies/git31-verdict-cluster-timing-wave57b-1214.md:132-135`, 2026-12-15) only in part: at this later freeze (HEAD `6c150cb`, 2026-12-15T03:14:20Z) exactly two carrier refs survive in-clone, both for cycle478 rows whose tips sit ~9 min before their squashes. Two readable tips cannot price a 25-row arrival spread, and the 17 s tip gap between the pair is a 2-row fact, not a synchrony measure (see Limits). Readability remains a clone/refs property, not a wave property.

### Inter-batch rhythm (tier M, git clock)

| Edge | Value |
|---|---:|
| Idle in: previous HEAD commit `00e5b8f` 02:43:45Z -> wave-60 start 02:58:55Z | 910 s (15.17 min) |
| Start-to-start: wave-57 train start 02:29:14Z -> wave-60 start 02:58:55Z (two steps; the 02:43:45Z commit is the lone intervening HEAD commit) | 1781 s, i.e. 890.5 s/step |
| Idle out: wave-60 end 02:59:52Z -> Feed `4379a4c` 03:09:05Z | 553 s |
| Start-to-start out: wave-60 start 02:58:55Z -> next train start `1437729` 03:13:53Z | 898 s (14.97 min) |
| Duty: span 57 s / window [`00e5b8f` 02:43:45Z -> `4379a4c` 03:09:05Z = 1520 s] | 3.8% |

The rhythm edges hold the ~15 min cadence on the git clock: 890.5 s/step across the two steps into wave-60 and 898 s/step out, bracketing 900 s within 10 s on the out-step — agreeing with the 876-953 s steps measured into wave-57 (`studies/git31-verdict-cluster-timing-wave57b-1214.md:156-164`, 2026-12-15) and hitting wave-52's near-exact tick (900/897 s) far closer than wave-56's off-tick pair (953/872 s, matched basis, `studies/git39-verdict-cluster-timing-wave56-1214.md:139-143`, 2026-12-15). Unlike wave-57's train, whose preceding step was shortened by its tight predecessor, wave-60's in-step carries one thin intervening pass (the single `00e5b8f` commit at 02:43:45Z, ~14.6 min before the wave-60 start on the previous tick) — a pass with n=1 on HEAD, not a missed ~15 min tick. This row itself filed 2026-12-15T03:08:36Z (tier D), 318 s after the wave-60 hub window end and 524 s after its land end — a post-wave-60 refill, not a wave-60 landing, excluded from the n=25.

### Cross-wave hub condensation (dated comparators)

| Wave | n (hub) | Hub span | span/(n-1) | Source |
|---|---:|---:|---:|---|
| wave-28 | 16 | 52 s | 3.467 s/verdict | `studies/git31-verdict-cluster-timing-wave57b-1214.md:141` (2026-12-15) |
| wave-39 | 4 | 8 s | 2.667 s/verdict | `studies/git31-verdict-cluster-timing-wave57b-1214.md:142` (2026-12-15) |
| wave-46 | 11 | 25 s | 2.500 s/verdict | `studies/git31-verdict-cluster-timing-wave57b-1214.md:143` (2026-12-15) |
| wave-47 | 5 | 9 s | 2.250 s/verdict | `studies/git31-verdict-cluster-timing-wave57b-1214.md:144` (2026-12-15) |
| wave-49 | 13 | 27 s | 2.250 s/verdict | `studies/git31-verdict-cluster-timing-wave57b-1214.md:145` (2026-12-15) |
| wave-51 | 23 | 51 s | 2.318 s/verdict | `studies/git31-verdict-cluster-timing-wave57b-1214.md:146` (2026-12-15) |
| wave-56 | 23 | 57 s | 2.591 s/verdict | `studies/git39-verdict-cluster-timing-wave56-1214.md:160` (2026-12-15) |
| wave-57 | 25 | 123 s | 5.125 s/verdict | `studies/git31-verdict-cluster-timing-wave57b-1214.md:148` (2026-12-15) |
| wave-60 (this file) | 25 | 59 s | **2.458 s/verdict** | this file (tier B span, tier M n match) |

Wave-60 runs the follow-up test wave-57b stated (`studies/git31-verdict-cluster-timing-wave57b-1214.md:194`, 2026-12-15): at the same hub n=25, condensation falls 5.125 -> 2.458 s/verdict (-52.0%) and returns inside the dated 2.25-3.47 band (waves 28-56), corroborated on the land clock measured per-row (2.375 s/commit at n=25 vs wave-57's 5.458 whole-train, `studies/git31-verdict-cluster-timing-wave57b-1214.md:81`, 2026-12-15). The n-basis is verified, not assumed: brief seat list and train seat list are identical (25 distinct seats, measured 2026-12-15), so no denominator artefact of the wave-51 kind is available in either direction (wrong n=24 would read 59/23 = 2.565 s/verdict; wrong n=23 would read 59/22 = 2.682 s/verdict — both rejected, F5). One tight wave does not restore a floor: waves 56 (2.591 at n=23) and 60 (2.458 at n=25) sit above the wave-51/47/49 plateau figures (2.250-2.318) at comparable-or-larger n.

## Findings

F1. **Wave-60 is one verdict cluster of 25 in 59 s, at 2.458 s/verdict (n=25, verified seat-set match) — back inside the dated 2.25-3.47 band.** The hub window 03:02:19-03:03:18Z at n=25 sits between wave-56 (2.591 at n=23) and the wave-47/49 figures (2.250), and the land clock corroborates it per-row (2.375 s/commit, median gap 2.0 s). Per-row hub seconds, median/max gap point values, max-gap position and CV are NIC; only n, span, the derived cadence and the conditional bounds are stateable (tier B + proven math).

F2. **The verdict cluster is the second of two distinct event stages, bracket-proven again: leg [147,263] s.** Matched leg [147,263] s (head-drop [147,261] s; width 116 s = 57+59 s): lower bound 147 s clears the 120 s break by 27 s and sits inside the [128,152] s lower-bound family (waves 46/47/49/51/57 lowers 152/143/128/130/148 s; wave-60's own 147 s). Wave-56's straddle (lower bound 116 s, `studies/git39-verdict-cluster-timing-wave56-1214.md:168`, 2026-12-15) does not repeat: at the 120 s rule wave-60 is two clusters on either pairing basis, and the separation rests on the bracket as well as on event structure (0 commits in the hub window on any ref, measured 2026-12-15).

F3. **Wave-57's loosening was a one-wave widening, not a new cadence — wave-60 re-prices it.** At fixed hub n=25 condensation moves 5.125 (2026-12-15T02:33:53Z, wave-57) -> 2.458 s/verdict (2026-12-15T03:02:19Z, wave-60), -52.0%, with both clones' land clocks moving the same way (5.458 whole-train -> 2.375 s/commit; main-body 3.957 -> 2.375 s/commit). This is the exact follow-up wave-57b pre-registered (`studies/git31-verdict-cluster-timing-wave57b-1214.md:194`, 2026-12-15). It is still one wave pair on one day: neither a restored ~2.3 floor nor a trend is claimed (Limits).

F4. **The land cluster is uniform where wave-57's was head-loaded: eleven straight 2 s gaps, one 4 s max gap at position 0.783.** Gaps are {1 s x1, 2 s x14, 3 s x8, 4 s x1}; the head-drop sensitivity that drove wave-57b (CV 1.395 -> 0.639) moves nothing here (CV 0.267 -> 0.268 on n=24, median 2.0 s unchanged), and the only split the gaps force is at any break in (3, 4), into 19+6 at the tail gap (git45->git47). One cluster at every break 4-900 s (225x stability); removing the single 4 s gap moves CV only 0.267 -> 0.237. A rule stored from wave-57 ("expect a head pause; price the main-body subset") misfires on wave-60 — the subset sensitivity must be re-run per wave, not carried.

F5. **Wave-60 has no denominator trap: hub n=25 and train n=25 agree seat-for-seat (measured), so 2.458 s/verdict is not an artefact in either direction.** Brief and train seat multisets are identical (25 distinct seats, sorted lists equal, 2026-12-15). Dividing the 59 s hub span by 24 (head-drop body) would give 2.565 s/verdict and by 23 would give 2.682 — both REJECTED for the hub denominator, because the hub counted 25 flips over the same 25 seats the train carries (the mirror of wave-51b's fake record and wave-57b's verified break, `studies/git31-verdict-cluster-timing-wave57b-1214.md:176`, 2026-12-15). The head-drop subset is quoted on the land clock only, where it changes no headline (F4).

F6. **No cohort synchrony reading is possible: carrier tips are 2/25 readable, and the readable pair prices only itself.** The 2 surviving tips (git36 02:50:15Z, git39 02:50:32Z) sit 555-566 s before their squashes and 17 s apart — a 2-row fact. With 23/25 tips NIC, the arrival spread hidden inside the 57 s land cluster and 59 s verdict cluster is unscanned in full; the clusters are the lander's cadence, not proof the seats finished together. The filed spread refutes a dispatch-batch reading in the other direction: 707 s of filings (ages 1157-1921 s, median 1854 s) compressed 12.4x into 57 s — a queue drain of two fresh fills (cycle477 filed 02:27:51-02:28:21Z; cycle478 + round-55 plans filed 02:37:26-02:39:38Z), shallower than wave-56's 7786 s / 152.7x and wave-57's 11637 s spreads (`studies/git49-verdict-wave56-cluster-b-1214.md:119,149`, 2026-12-15; `studies/git31-verdict-cluster-timing-wave57b-1214.md:75`, 2026-12-15).

F7. **Batch rhythm holds at ~15 min on the git clock, near-exact on the out-step.** Start-to-start 890.5 s/step into wave-60 (two steps, 1781 s total, over one thin n=1 intervening pass at 02:43:45Z) and 898 s out to the 03:13:53Z train start; idle-in from that single commit is 910 s. A 57 s pass inside a ~15 min rhythm (duty 3.8% on the named window) is a pass, not a stall; alarm logic keys on missed passes, never on a quiet-looking window (2026-12-15, tier M).

## Ranked recipe: verdict-cluster timing rule for two-stage waves (wave-60b read)

Weights: evidence strength 0.40, measurability 0.25, cost 0.20, misreading risk (5 = safest) 0.15. Scores 1-5.

| Rank | Rule | Evidence | Meas. | Cost | Risk | Weighted |
|---|---|---|---|---|---|---:|
| 1 (WINNER) | **Read a wave as two event stages: land squashes, then hub verdicts, with the leg bracket between — and quote the leg's LOWER bound as the comparable scalar, flagging any bracket that straddles the 120 s break.** Search the git log at least 4 min before the hub window, not only inside it; take the contiguous chain whose seats match the brief (primary n), print counting-set sensitivities beside it (head-boundary commits are sensitivity, never pooled). Deciding numbers: wave-60 land 02:58:55-02:59:52Z (n=25, 57 s) -> verdict 03:02:19-03:03:18Z (n=25, 59 s), leg [147,263] s — lower bound 147 s back inside the [128,152] s family and clear of the 120 s break (wave-56's 116 s straddle, 2026-12-15, does not repeat); the upper bound is span-contaminated (width 116 s = 57+59 s). | 5 | 5 | 5 | 4 | **4.85** |
| 2 | **Quote the verdict cluster as n + span + span/(n-1) plus conditional gap bounds, naming the n-basis (brief landed count vs train seats) every time, after verifying the two seat lists match — and quote the gap list beside any CV.** Deciding numbers: wave-60 verified n=25 gives 2.458 s/verdict (mean gap exactly 2.458 s, median in [0, 4.917] s, max gap in [2.458, 59] s, 24 gaps summing to 59 s, proven math); the rejected n=24/n=23 denominators give 2.565/2.682 s/verdict; land CV 0.267 -> 0.237 without its single 4 s gap, and the head-drop moves CV 0.267 -> 0.268 (no head pause here, contra wave-57's 1.395 -> 0.639). | 5 | 5 | 5 | 4 | **4.85** |
| 3 | **Check carrier-tip readability at the current freeze before any synchrony claim; report the readable count (0/N or partial) as NIC for the unscanned remainder, never as synchrony — a partial pair prices only itself.** Deciding numbers: wave-60 tips 2/25 readable at HEAD `6c150cb` 2026-12-15T03:14:20Z (git36 lag 566 s, git39 lag 555 s, tips 17 s apart) vs wave-56 0/23 and wave-57 0/25 at their freezes; filed spread 707 s vs 57 s land span refutes a dispatch-batch reading without any tip at all. | 5 | 3 | 4 | 5 | **4.30** |
| 4 (REJECTED) | **Read the brief's single hub window as a single cluster and stop there, or carry a prior wave's shape (wave-57's head pause and 5.125 s/verdict cadence, wave-56's 116 s straddle) to the next wave without re-pricing.** Refuted on wave-60's own numbers: a 25-commit land train sits 147-263 s before the window with exactly 0 commits inside it (second stage, bracket-proven); condensation at fixed n=25 fell 5.125 -> 2.458 s/verdict in one step; and the head-gap sensitivity is inert here (F4). | 2 | 5 | 5 | 2 | **3.40** |
| 5 (REJECTED) | **Publish per-row hub gaps, a land↔verdict pairing, a synchrony claim, or a trend/floor for condensation from the 57 s / 59 s tightness.** Refuted: per-row hub seconds NIC, tips 2/25 (pair only), and the condensation series (2.25-3.47 s/verdict at n=4-23, plus wave-57's 5.125 outlier at n=25 and wave-60's 2.458 return) supports no trend and no floor; only the [147,263] s bracket and the n/span cadence are exact. | 1 | 1 | 5 | 1 | **1.80** |

Winner: rule 1, with rules 2-3 as its reporting companions (tied at 4.85 with rule 2; rule 1 ranks first because it is the only rule that reads both measurable stages, names the leg between them, and carries the straddle flag wave-56 forced and wave-60 cleared). Measurable check for a follow-up row: on the next wave, search `git log HEAD` from 5 min before the hub window to 1 min after (and census to the next train start), form land clusters at the 120 s rule from the contiguous tip chain, verify seat-multiset agreement between brief and train before quoting condensation, re-check the leg bracket against the unconditional envelope now spanning lowers [116,152] s and uppers [167,402] s (wave-56 low, wave-57 high), run the head-drop and >3 s/>10 s sensitivities, and recheck carrier-tip readability at that freeze; if a wave's bracket lies wholly below 116 s or condensation at n>=23 again exceeds ~3.5 s/verdict, re-price rules 1-2. Separately, hold n=25 and tier B fixed to test whether condensation near 2.458 s/verdict repeats or the wave-57 widening recurs.

## Limits / unscanned scope

- **Per-row hub verdict seconds are NIC.** `burst/supervisor.py:102-106` `notes_of` returns only `{by, note}` and drops the event `at`; no board export is in this clone. Median/max gap point values, max-gap position, CV and per-row hub order are unscanned; only n, span, derived cadence and conditional bounds are stated.
- **Per-row land↔verdict pairing is NIC.** The [147,263] s leg is an exact bracket for any pairing, not per-row values. Start-start (+204 s) and end-end (+206 s) offsets are order-preserved inferences, labelled as such.
- **Carrier tips are 2/25 readable at this freeze — the other 23 are NIC.** The 2 readable tips (git36, git39) price a 2-row pair (tips 17 s apart, lags 566/555 s) and nothing cohort-wide; tip spread and tip→verdict over the cohort are unscanned, so seat synchrony is NIC (F6). "2/25" is an in-clone, at-freeze (`6c150cb`, 2026-12-15T03:14:20Z) count: readability differed by freeze on earlier waves (0/23 wave-56, 0/25 wave-57) and a later fetch could change it without changing F1-F5 or F7.
- **The 03:13:53Z next train is truncated at HEAD.** It carries 15 commits (03:13:53-03:14:20Z) to HEAD `6c150cb` and is used only as the right-hand rhythm edge (start-to-start 898 s); its full size, span and hub window are unscanned here, and no claim is made that it is a complete batch.
- **The intervening pass at 02:43:45Z is n=1 on HEAD.** `00e5b8f` (git24) is the lone HEAD commit between the wave-57 train end (02:31:25Z) and the wave-60 start (02:58:55Z), besides Feed `59f18ce` at 02:39:30Z. Whether sibling commits of that tick landed off-HEAD is unscanned; the two-step 890.5 s/step figure is therefore a start-to-start average over a thin tick, not two measured full batches.
- **n=25, 24 gaps, one wave, one day for the new numbers.** The land median gap (2.0 s) rests on fourteen 2 s gaps and the CV on the full gap list including one 4 s gap (F4); the condensation return (F3) is one wave step at fixed n=25. The leg-clearance conclusion (F2) rests on wave-60's own bracket plus the cited unconditional series.
- **In-flight siblings are tier B here, not landed evidence.** Git17's wave-60 timing read, git43's wave-60 ordering read and git47's/git49's wave-60 cluster reads are allocations in this same fill25 cycle481 (brief, tier B); no `studies/*wave60*` file exists in this clone (glob measured 2026-12-15). This file is gap-only against them and does not recompute their facets; if a sibling lands with different row-set facts, this file's tier-B window is the brief's, not the sibling's.
- **Ordering is not measured here.** Which key predicts position inside the pass is the git43 ordering facet, cited not duplicated; the timing fact here is only that filings spanning 707 s collapsed into one 57 s burst (F6).
- **Cross-wave condensation mixes tiers and n.** Wave-60's hub span is tier B while several comparators carry per-row git gaps, and n ranges 4-25; the return to 2.458 s/verdict (F3) is a single-wave-pair observation at fixed n=25, not a trend or a restored floor.
- **The `--all` census covers 02:58:55-03:03:18Z only** (plus the named rhythm neighbours). Outside that window, non-HEAD refs were not censused for wave-60; the empty extra-sensitivity statement (Method) is a statement about the land window and its immediate surroundings, where a boundary commit could actually move the card. The rhythm's right edge is the next train's head (`1437729`, 03:13:53Z); that batch's remainder is unscanned here.
- **Tier D filing decode** carries any row-id decode error; proxy ages are upper bounds on READY age and are never labelled READY ages.
- **External lander unscanned.** The burst lander implementation is not in this repo; queue citations describe the in-repo pass only.
- **Delivery form:** this file is the only change; the pre-existing harness `opencode.json` edit was restored before measuring and is never staged.

## Sources (dated; reference date 2026-12-15)

Age classes per `tools/study_freshness_check.py` (60-day tool/data class, 2-year method class): tool rows within 60 days of 2026-12-15; method rows within 2 years; proven math flagged and excluded from the count.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | Brief of row `t_2612150308363ccbed` (SL-GOAL fill25 cycle481, allocation git39 verdict-cluster-timing-wave60b): 25 rows landed git at 2026-12-15T03:02:19-03:03:18Z, seats git2,3,8,10,11,12,13,14,15,16,17,18,19,20,36,39,41,42,43,44,45,46,47,49,50, proofs PASS; probe claimed16/todo9/blocked15, doubles git1,9,10,21,24,27,34,40, zero-open = the 25 seats; blocked15 rows/14 seats cited not edited; scoped landed >=2034 (25 new since 2026-12-15T02:57:46Z); git17/git43/git47/git49 sibling allocations | 2026-12-15 | tool (board relay) | Batch definition, hub window, n, proofs, probe mix, second-cohort framing |
| S2 | `git log --first-parent` at HEAD `6c150cb6684565099ecff67e4e8d9b992e1912ab` (2026-12-15T03:14:20Z), measured 2026-12-15: contiguous 25-commit run 02:58:55-02:59:52Z (`3af8cc1` git16 … `0e65fc7` git8), seat set identical to brief 25/25, author==committer timestamp 25/25, one file per commit 23/25 (2-file exceptions `3af8cc1`, `ad1f013`), row id in subject 25/25; previous commit `00e5b8f` 02:43:45Z (910 s before), next `4379a4c` 03:09:05Z (553 s after), next train head `1437729` 03:13:53Z (898 s start-to-start) | 2026-12-15 | tool (git measurement) | Land cluster rows, gaps, span, CV, condensation, rhythm |
| S3 | `git log --all --since=2026-12-15T02:58:55Z --until=2026-12-15T03:03:18Z` = exactly the 25 train objects, all HEAD ancestors; `git rev-list --all --since=2026-12-15T03:02:19Z --until=2026-12-15T03:03:18Z --count` = 0, measured 2026-12-15 | 2026-12-15 | tool (git measurement) | No commit in the hub window on any ref; no non-HEAD boundary commit; two-stage separation |
| S4 | `git rev-parse --verify` on `burst/<rowid>` and `origin/burst/<rowid>` for all 25 wave-60 row ids, plus `git log --all --grep=<rowid>`, measured 2026-12-15 at HEAD `6c150cb`: 2/25 verify (git36 `d518143` 02:50:15Z, git39 `225ab09` 02:50:32Z; grep = 2 objects for those rows, 1 for the other 23) | 2026-12-15 | tool (git measurement) | Carrier-tip readability 2/25; synchrony NIC for 23 rows |
| S5 | Row-id decodes (tier D) this run: cohort filed 2026-12-15T02:27:51Z (git8 `t_261215022751cfc6cb`) through 2026-12-15T02:39:38Z (git16 `t_2612150239384ee0dc` et al.); this row `t_2612150308363ccbed` filed 2026-12-15T03:08:36Z | 2026-12-15 | tool (tier D) | Filed instants, filed spread 707 s, proxy ages |
| S6 | `studies/git31-verdict-cluster-timing-wave57b-1214.md:14,21,35,37,49-97,126,132-135,141-148,156-164,176,194` (wave-57b second-cohort form: head-gap sensitivity CV 1.395->0.639, leg [148,402] s, hub 5.125 s/verdict at n=25 outside the 2.25-3.47 band, tips 0/25, rhythm 876-953 s, pre-registered follow-up test), 2026-12-15 | 2026-12-15 | method | Second-cohort template; comparators this file re-prices (F3, F4) |
| S7 | `studies/git39-verdict-cluster-timing-wave56-1214.md:71,112,120-122,128-132,139-143,160,168` (wave-56 leg [116,222] s straddling the 120 s break, tips 0/23, filed spread 7786 s, condensation 2.591 s/verdict at n=23, rhythm 953/872 s), 2026-12-15 | 2026-12-15 | method | Leg-straddle precedent wave-60 clears; filed-spread and rhythm contrast |
| S8 | `studies/git49-verdict-wave56-cluster-b-1214.md:5,13-15,119,149` (second-cohort naming, filed spread 7786 s compressed 152.7x, six-fill drain), 2026-12-15 | 2026-12-15 | method | Second-cohort definition; drain-reading comparator |
| S9 | `studies/lander-wave-batching-1210.md:104-108,164` (cluster = maximal run gaps <=120 s; break rule >120 s; squash caveat), 2026-12-11 | 2026-12-11 | method | Cluster bands, author==committer caveat |
| S10 | `superleader/ready_note.py:96-103` (READY/LANDED/FIX kinds) and `burst/supervisor.py:102-106` (`notes_of` drops event `at`), read 2026-12-15 | 2026-12-15 | tool (code) | Verdict vocabulary; why per-row hub seconds are NIC |
| S11 | `tools/study_freshness_check.py` (60-day tool / 2-year method classes; CLI; `tools/test_study_door.py` absent, `ls tools/` this run), read 2026-12-15 | 2026-12-15 | tool | Dated-source discipline, form note |

Dated tally: S1-S11 = 11 dated sources, 2026-12-11 to 2026-12-15, all inside the 60-day tool class and 2-year method class at reference date 2026-12-15. Proven math flagged and excluded from the count: medians/means of gap lists; CV = population standard deviation / mean; condensation = span/(n-1); rate = n/span; posting-leg bracket arithmetic and width identity (land span + hub span); conditional gap bounds over n-1 gaps summing to the span; inter-batch subtraction; the 910 s / 553 s neighbour gaps and 1781 s two-step rhythm; filed-span, compression-ratio and percentage conversions.

## CHECK

Brief CHECK: `test -f studies/git39-verdict-cluster-timing-wave60b-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git39-verdict-cluster-timing-wave60b-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git39-verdict-cluster-timing-wave60b-1214.md --today 2026-12-15` (expect exit 0, no STALE line).

Suite: `python3 -m pytest -q` in this worktree, measured by the checker sub-agent — pass count carried on this row's RESULT line.

Scope: this row's committed diff is only `studies/git39-verdict-cluster-timing-wave60b-1214.md`; the pre-existing harness `opencode.json` modification was restored before measuring and is never staged.

## FILES

studies/git39-verdict-cluster-timing-wave60b-1214.md (new, only changed file)

---

*Study conducted 2026-12-15, reference date 2026-12-15.*
