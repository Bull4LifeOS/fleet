# git49 verdict-wave60-cluster-b 1214: verdict cluster timing inside the wave-60 second cohort, third-freeze re-read (git train 2026-12-15T02:58:55-02:59:52Z, hub 2026-12-15T03:02:19-03:03:18Z, 25 landings, 59 s; freeze HEAD `535812e` 2026-12-15T03:44:05Z)

Study date: 2026-12-15

Slug: `git49-verdict-wave60-cluster-b-1214` · Seat: git49 · This row: `t_26121503084989e397` (SL-GOAL fill25 cycle481; allocation git49 verdict-wave60-cluster-b; filed 2026-12-15T03:08:49Z, tier D) · Scope: the 25 rows that emptied seats when they landed git at hub 2026-12-15T03:02:19-03:03:18Z (git2, git3, git8, git10, git11, git12, git13, git14, git15, git16, git17, git18, git19, git20, git36, git39, git41, git42, git43, git44, git45, git46, git47, git49, git50; proofs PASS) — in git49's second-cohort (-b) read: a third-freeze re-pricing after git17's first read and git39's second read of the same wave (both now landed in this clone, cited not duplicated; git47's wave-60 cluster read and git43's wave-60 ordering read are sibling allocations in the same fill and are cited gap-only, not duplicated) — how the verdicts cluster in time, what the carrier-tip readability decay across freezes does to any synchrony claim, how filed cohorts map to land positions, and which clocks are measurable here versus NIC. Deliverable: this file only — question, method (row sets + time fields, bands), results table (n + medians/rates), ranked recipe with deciding numbers, limits/unscanned scope, >=5 dated citations.

FILES: studies/git49-verdict-wave60-cluster-b-1214.md (new; this file only)

Stand-down (measured 2026-12-15 before this write): `studies/git49-verdict-wave60-cluster-b-1214.md` absent; `studies/git47-verdict-wave60-cluster-1214.md` and `studies/git43-verdict-wave60-ordering-1214.md` likewise absent in this clone, so those two sibling facets remain allocation-only here. The pre-existing harness `opencode.json` modification (present before this row's first edit, measured 2026-12-15) was restored with `git checkout -- opencode.json` before measuring, is outside this brief, and is never staged.

## STUDY note (FIRST-GO, written before the first body line)

- **ASKS:** One new file answering, with dated evidence and a ranked rule: inside the wave-60 second cohort (25 landings that emptied seats git2,3,8,10,11,12,13,14,15,16,17,18,19,20,36,39,41,42,43,44,45,46,47,49,50 at hub 2026-12-15T03:02:19-03:03:18Z, proofs PASS), how are the verdicts clustered in time and what happens to that read at a later freeze — clusters, spans, cadence, the land train before them, the leg between, whether the cluster proves seats finished together, the inter-batch rhythm, and which clocks are measurable versus NIC? Deliverable: this file only — question, method (row sets + time fields, bands), results table (n + medians/rates), ranked recipe with deciding numbers, limits/unscanned scope, >=5 dated citations.
- **BEST:** Extend, do not rebuild. The cluster rule (maximal run, gaps <=120 s) and the two-clocks discipline are owned by `studies/lander-wave-batching-1210.md:104-108,164` (2026-12-11); the two-stage read (land squashes, then hub verdicts, leg bracket between) was priced on wave-60 twice already: git17 first read (`studies/git17-verdict-cluster-timing-wave60-1214.md:14-15,72,89,104,108`, 2026-12-15: leg [147,263] s, tips 10/25) and git39 second read (`studies/git39-verdict-cluster-timing-wave60b-1214.md:14-15,37,86,116,127`, 2026-12-15: same leg, tips 2/25, head-drop inert). Gap owned here, and only here: (a) a third freeze (HEAD `535812e`, committer 2026-12-15T03:44:05Z) re-prices carrier-tip readability, which has already moved 10/25 -> 2/25 across the two landed reads of the same cohort — a freeze-decay fact neither landed read could state; (b) the git49-seat break set (2,3,4,5,6,7,10,11,17,30,120,300,900 s, fixed before results, from this seat's wave-56b precedent `studies/git49-verdict-wave56-cluster-b-1214.md:31`, 2026-12-15) is run on wave-60 for the first time; (c) filed-cohort x land-position mapping (Spearman filed-rank vs land position, cohort position medians) is priced here, not in either landed read; (d) the max-gap endpoints are re-verified (git45 `4fe8394` -> git47 `c667011`, 4 s). Ordering is not re-measured here (git43's facet, gap-only).
- **DATA:** Measured 2026-12-15 in this worktree at HEAD `535812ecdc74853fb1996a017eeeeb08b82291d9` (committer 2026-12-14T22:44:05-05:00 = 2026-12-15T03:44:05Z; -05:00 stamps converted to UTC before every subtraction). Tier M: `git log --first-parent` gives a contiguous 25-commit run 2026-12-15T02:58:55-02:59:52Z (`3af8cc1` git16 through `0e65fc7` git8), seat multiset identical to the brief's 25 seats 25/25, author==committer timestamp 25/25, row id in the subject 25/25, one file per commit 23/25 (the two SL-PLAN round-55 commits `3af8cc1` git16 and `ad1f013` git12 carry 2 files each); previous first-parent commit `00e5b8f` (git24) at 02:43:45Z (910 s before the run), next `4379a4c` (Feed) at 03:09:05Z (553 s after the run end), next train `1437729` (git5) at 03:13:53Z (n=15, span 27 s, now closed on the right by `7245f39` at 03:28:55Z, 875 s after its end). `git log --all` over 02:58:55-03:03:18Z returns exactly these 25 objects; `git rev-list --all --since=2026-12-15T03:02:19Z --until=2026-12-15T03:03:18Z --count` = 0. Tier M carrier tips at this freeze: 0/25 by `rev-parse --verify` on `burst/<rowid>`, on `origin/burst/<rowid>`, and on `refs/heads/burst/<rowid>` alike, and `--all --grep=<rowid>` returns exactly 1 object (the squash) for all 25 rows; the two tip commits git39 priced (`d518143` git36, `225ab09` git39, 2026-12-15) are not valid object names in this clone. Tier B: hub window, n=25, seat list, probe and proofs PASS from this brief. Tier D: row-id filing decode (chars 2-14 as YYMMDDHHMMSS UTC). Tier NIC: per-row hub seconds, per-row land<->verdict pairing, and all 25 carrier tips at this freeze.
- **PLAN:** (1) stand-down above; (2) fix the wave-60 land set as the contiguous HEAD chain segment, primary n=25, head-drop and tail-drop n=24 sensitivities; (3) tabulate land rows (seat, hash, row id, filed, land, gap) and burst stats; (4) sensitivity at the git49-seat break set, plus gap-list-deletion vs commit-drop CV operations kept distinct; (5) hub window stats and posting-leg bracket; (6) carrier-tip recheck at this third freeze by three ref methods + grep; (7) filed-cohort x land-position table and rank correlation; (8) inter-batch rhythm extended through the now-closed 03:13:53Z train; (9) ranked recipe with deciding numbers; (10) brief CHECK + freshness + full suite via the checker; (11) commit only this file by explicit path.
- **DONE-10/10:** file exists non-empty; brief CHECK dated-count >= 5; question / method (row sets + time fields + bands) / results table (n + medians/rates) / ranked recipe with deciding numbers / limits + unscanned scope all present with named seats and measured timestamps; `git status` shows only this study file; full suite green with pass count on the RESULT line.

Note on form: the kit preamble names `tools/test_study_door.py` as the FIRST-GO check; that path does not exist in this clone (measured 2026-12-15: `tools/` holds only `study_freshness_check.py`), so per in-tree precedent the embedded STUDY note plus the brief CHECK and `tools/study_freshness_check.py` are the operative checks; no door pass is claimed.

DECIDED: primary set is n=25 on both clocks (brief hub n=25 and in-clone train n=25, seat lists identical measured 2026-12-15); sensitivities are head-drop (minus pos-1 git16 `3af8cc1`), tail-drop (minus pos-25 git8 `0e65fc7`), gap-list deletion of the single max gap, and commit-drop beside the max gap — four distinct operations, quoted separately wherever they differ, never pooled. DECIDED: "second cohort" here names this seat's -b read of the one wave-60 event at a third freeze, following the wave-56b form (`studies/git49-verdict-wave56-cluster-b-1214.md:5,13-15`, 2026-12-15), not a second burst.

## Question

For the twenty-five rows the brief lists as landed git in the wave-60 window (hub 2026-12-15T03:02:19-03:03:18Z; seats git2, git3, git8, git10, git11, git12, git13, git14, git15, git16, git17, git18, git19, git20, git36, git39, git41, git42, git43, git44, git45, git46, git47, git49, git50; proofs PASS) — how are those verdicts clustered in time in this second-cohort, third-freeze read: one cluster or several, how wide, how fast per verdict, what leg separates the land from the verdict, does the cluster prove the twenty-five seats finished together, what does the carrier-tip readability decay (10/25 -> 2/25 -> 0/25 across three freezes of the same cohort) do to synchrony claims, how do the filed cohorts map onto land positions, and what rhythm separates wave-60 from the trains before and after it? A "verdict" here is the kit's own note vocabulary — READY/FIX at the gate, LANDED at the hub (`superleader/ready_note.py:96-103`, read 2026-12-15). The hub LANDED window is relayed (tier B); the git clock carries the land-squash commits (tier M), so wave-60 is read as two stages, exactly as waves 46/47/49/51/52/56/57 were. All times UTC.

Bands, fixed before results (2026-12-15): cluster = maximal run whose successive gaps are all <=120 s (the `studies/lander-wave-batching-1210.md:104-108,164` rule, 2026-12-11); big cluster = n>=3; land cluster = maximal run of land-squash commits on HEAD with gaps <=120 s; verdict cluster = the hub LANDED window; posting leg = last land -> first verdict (lower bound) and first land -> last verdict (upper bound), because per-row pairing is NIC; condensation = span/(n-1) seconds per item; rate = n/span; CV = population standard deviation / mean of the gap list (land cluster only, where per-row times exist); inter-batch idle = previous commit end -> this batch start; sensitivity breaks fixed before results (git49-seat set): 2, 3, 4, 5, 6, 7, 10, 11, 17, 30, 120, 300, 900 s.

## Method

Row sets and clocks, never conflated (all UTC; tier M = measured in-clone git, tier B = brief/hub relayed, tier D = row-id decode, tier NIC = not in clone):

- **Wave-60 verdict window (tier B, primary n=25):** hub 2026-12-15T03:02:19Z-03:03:18Z, n=25, seats as in the Scope line, proofs PASS. Span 59 s. Probe at filing: claimed16 todo9 blocked15, doubles git1,9,10,21,24,27,34,40, zero-open = exactly the 25 brief seats, blocked15 rows/14 seats cited not edited, scoped landed >=2034 (25 new since 2026-12-15T02:57:46Z) — all tier B from this row's brief (2026-12-15). Per-row hub second and per-row hub order are NIC.
- **Wave-60 land set (tier M, primary n=25):** on first-parent, a contiguous 25-commit run 02:58:55-02:59:52Z (`3af8cc1` git16 through `0e65fc7` git8), one commit per brief seat (seat set measured identical to the brief list, 25 distinct seats, 2026-12-15), row id in the subject 25/25, author==committer timestamp 25/25, one file per commit 23/25 (exceptions: `3af8cc1` git16 SL-PLAN round 55 areas E F and `ad1f013` git12 SL-PLAN round 55 areas I, 2 files each — plan commits land 2 docs, so commit time is still the lander's squash time; the `lander-wave-batching-1210.md` caveat is checked, not assumed). The previous first-parent commit (`00e5b8f`, git24) sits 910 s before the run and the next (`4379a4c`, Feed) 553 s after its end, so on HEAD the run is isolated by >120 s breaks on both sides. `git log --all` over 02:58:55-03:03:18Z returns exactly these 25 objects, all HEAD ancestors (0 non-HEAD): no boundary commit sits inside or beside the land window. No commit object exists inside the hub window on any ref: `git rev-list --all --since=2026-12-15T03:02:19Z --until=2026-12-15T03:03:18Z --count` = 0, so the two stages cannot be the same commits.
- **Sensitivities (tier M, n=24 unless stated):** head-drop = train minus pos-1 git16 (`3af8cc1`, 02:58:55Z); tail-drop = train minus pos-25 git8 (`0e65fc7`, 02:59:52Z); gap-list deletion = the 24-gap list minus its single 4 s entry (23 gaps, an operation on the gap list, not a commit subset); commit-drop = train minus either commit beside the max gap (git45 pos-19 or git47 pos-20), which merges the neighbouring gaps into one 7 s gap. The last two are distinct operations and are never quoted as one number.
- **Neighbour batches (tier M):** before — the wave-57 train 02:29:14-02:31:25Z (n=25, 131 s) and the single intervening HEAD commit `00e5b8f` (git24) at 02:43:45Z; after — Feed `4379a4c` at 03:09:05Z, the next train 03:13:53-03:14:20Z (`1437729` git5 through `6c150cb` git35, n=15, span 27 s at this freeze, closed on the right by `7245f39` at 03:28:55Z), used only for inter-batch rhythm. No in-clone brief names the singleton or the following trains a wave number and no hub window for them is relayed here, so they contribute land-clock rhythm only.
- **Carrier-tip set (tier M, 0/25 readable at this freeze):** for each of the 25 train row ids, `rev-parse --verify` on `burst/<rowid>`, `origin/burst/<rowid>` and `refs/heads/burst/<rowid>` verifies for 0 rows; `--all --grep=<rowid>` returns exactly 1 object (the squash) for all 25 rows (measured 2026-12-15 at HEAD `535812e`). The tip commits priced at the git39 freeze (git36 `d518143` 2026-12-15T02:50:15Z, git39 `225ab09` 2026-12-15T02:50:32Z) are not valid object names in this clone (`git cat-file -t` fails, measured 2026-12-15). Tip spread and tip legs over the cohort are therefore NIC in full at this freeze; the earlier freezes' readings are cited with their own freeze stamps, never pooled with this one.
- **Filed time (tier D):** row-id decode, chars 2-14 as YYMMDDHHMMSS UTC, for the 25 train rows and for this row (`t_26121503084989e397` -> 2026-12-15T03:08:49Z, 331 s after the hub window end — a post-wave-60 refill, not a wave-60 landing, excluded from the n=25). Proxy age = filed -> land seconds, an upper bound on true READY age, never labelled READY age. Filed cohorts are the maximal groups separated by >60 s filed gaps; cohort x land-position uses the train position (1..25) of each member.
- **Tier NIC:** per-row hub verdict seconds (`burst/supervisor.py:102-106` `notes_of` returns only `{by, note}` and drops the event `at`, re-read 2026-12-15); per-row land<->verdict pairing; 25/25 carrier tips at this freeze; any board export (none in clone).

Derived fields: land-cluster gap = successive squash difference; span = last minus first; condensation = span/(n-1); rate = n/span; CV = pstdev/mean; posting leg = [last land -> first verdict, first land -> last verdict]; bracket width = land span + hub span (identity). Bands are applied only where per-row times exist; the hub window gets n + span + condensation plus conditional gap bounds (proven math over n-1 non-negative gaps summing to the span). Rank correlation = Spearman coefficient between filed rank (ties averaged) and land position (unique ranks 1..25), proven math over the two rank lists.

## Results

### Wave-60 land cluster, n=25 (tier M, measured 2026-12-15, HEAD `535812e`)

| Pos | Seat | Hash | Row id | Land squash (UTC) | Filed (tier D) | Gap from prev (s) | Proxy age filed->land (s) |
|---:|---|---|---|---|---|---:|---:|
| 1 | git16 | `3af8cc1` | `t_2612150239384ee0dc` | 2026-12-15T02:58:55Z | 2026-12-15T02:39:38Z | — | 1157 |
| 2 | git15 | `85feb51` | `t_2612150239388a75ae` | 2026-12-15T02:58:57Z | 2026-12-15T02:39:38Z | 2 | 1159 |
| 3 | git3 | `2577c95` | `t_2612150239305f73ae` | 2026-12-15T02:58:59Z | 2026-12-15T02:39:30Z | 2 | 1169 |
| 4 | git44 | `3d432af` | `t_2612150237416312ca` | 2026-12-15T02:59:01Z | 2026-12-15T02:37:41Z | 2 | 1280 |
| 5 | git12 | `ad1f013` | `t_261215023938ae5103` | 2026-12-15T02:59:03Z | 2026-12-15T02:39:38Z | 2 | 1165 |
| 6 | git42 | `bb0586e` | `t_261215022809b5f3d7` | 2026-12-15T02:59:05Z | 2026-12-15T02:28:09Z | 2 | 1856 |
| 7 | git46 | `f303fb7` | `t_2612150228144b5a2f` | 2026-12-15T02:59:07Z | 2026-12-15T02:28:14Z | 2 | 1853 |
| 8 | git14 | `1e2e758` | `t_261215023938290f53` | 2026-12-15T02:59:09Z | 2026-12-15T02:39:38Z | 2 | 1171 |
| 9 | git18 | `fbcbc57` | `t_261215023730a46fb6` | 2026-12-15T02:59:11Z | 2026-12-15T02:37:30Z | 2 | 1301 |
| 10 | git50 | `af0de0c` | `t_2612150228190babe6` | 2026-12-15T02:59:13Z | 2026-12-15T02:28:19Z | 2 | 1854 |
| 11 | git19 | `f47c565` | `t_261215022758605fce` | 2026-12-15T02:59:15Z | 2026-12-15T02:27:58Z | 2 | 1877 |
| 12 | git41 | `d0254eb` | `t_261215023739e2897b` | 2026-12-15T02:59:17Z | 2026-12-15T02:37:39Z | 2 | 1298 |
| 13 | git17 | `d4af0fe` | `t_261215023728ca0145` | 2026-12-15T02:59:20Z | 2026-12-15T02:37:28Z | 3 | 1312 |
| 14 | git20 | `de27ec4` | `t_261215022759743647` | 2026-12-15T02:59:21Z | 2026-12-15T02:27:59Z | 1 | 1882 |
| 15 | git13 | `4ebe252` | `t_2612150227566b452b` | 2026-12-15T02:59:24Z | 2026-12-15T02:27:56Z | 3 | 1888 |
| 16 | git2 | `4dfb0bc` | `t_26121502282182e377` | 2026-12-15T02:59:27Z | 2026-12-15T02:28:21Z | 3 | 1866 |
| 17 | git49 | `2345feb` | `t_2612150228181c9ece` | 2026-12-15T02:59:29Z | 2026-12-15T02:28:18Z | 2 | 1871 |
| 18 | git43 | `70a259c` | `t_2612150228113f7f8c` | 2026-12-15T02:59:31Z | 2026-12-15T02:28:11Z | 2 | 1880 |
| 19 | git45 | `4fe8394` | `t_261215022813b1dca0` | 2026-12-15T02:59:34Z | 2026-12-15T02:28:13Z | 3 | 1881 |
| 20 | git47 | `c667011` | `t_261215022816c53fc5` | 2026-12-15T02:59:38Z | 2026-12-15T02:28:16Z | 4 | 1882 |
| 21 | git36 | `f044345` | `t_2612150237357d5348` | 2026-12-15T02:59:41Z | 2026-12-15T02:37:35Z | 3 | 1326 |
| 22 | git11 | `6b6ad51` | `t_2612150227545efdd7` | 2026-12-15T02:59:44Z | 2026-12-15T02:27:54Z | 3 | 1910 |
| 23 | git39 | `535ed6b` | `t_261215022806dcb2e1` | 2026-12-15T02:59:47Z | 2026-12-15T02:28:06Z | 3 | 1901 |
| 24 | git10 | `4bbb66f` | `t_2612150237262135b4` | 2026-12-15T02:59:49Z | 2026-12-15T02:37:26Z | 2 | 1343 |
| 25 | git8 | `0e65fc7` | `t_261215022751cfc6cb` | 2026-12-15T02:59:52Z | 2026-12-15T02:27:51Z | 3 | 1921 |

Burst card (n=25): span 57 s, gaps 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 3, 1, 3, 3, 2, 2, 3, 4, 3, 3, 3, 2, 3 s, median 2.0 s, mean 2.375 s, max 4 s — the 19th gap (1-based; 0-based gap index 18, position 18/23 = 0.783), git45 `4fe8394` 02:59:34Z -> git47 `c667011` 02:59:38Z, re-verified 2026-12-15 (the preceding 3 s gap, #18, is git43 `70a259c` -> git45; git39's card names the endpoints correctly at `studies/git39-verdict-cluster-timing-wave60b-1214.md:86`, 2026-12-15, git17's burst-card parenthetical at `studies/git17-verdict-cluster-timing-wave60-1214.md:72`, 2026-12-15, names the preceding gap). CV 0.267, condensation 2.375 s/commit, rate 0.439 commits/s, span/n 2.280 s/row. Gap counts: one 1 s, fourteen 2 s, eight 3 s, one 4 s (proven math over the gap list). Proxy ages filed->land: 1157-1921 s, median 1854 s, over a 707 s filed spread (2026-12-15T02:27:51Z git8 to 02:39:38Z git16/git15/git12/git14): compression 707/57 = 12.4x.

### Sensitivities: git49-seat break set and the four distinct subset operations (tier M, bands fixed before results, n=25)

| Basis / break | n | Span | Condensation | Median gap | CV | Clusters |
|---|---:|---:|---:|---:|---:|---|
| Primary train | 25 | 57 s | 2.375 s/commit | 2.0 s | 0.267 | 1 at every break >=4 s |
| Break 2 s | 25 | — | — | — | — | 10 clusters: 12, 2, 1, 3, 1, 1, 1, 1, 2, 1 |
| Break 3 s | 25 | — | — | — | — | 2 clusters: 19, 6 |
| Breaks 4, 5, 6, 7, 10, 11, 17, 30, 120, 300, 900 s | 25 | — | — | — | — | 1 cluster of 25 at each |
| Head-drop (minus pos-1 git16) | 24 | 55 s | 2.391 s/commit | 2.0 s | 0.268 | 1 at every break >=4 s |
| Tail-drop (minus pos-25 git8) | 24 | 54 s | 2.348 s/commit | 2.0 s | 0.270 | 1 at every break >=4 s |
| Gap-list deletion (drop the single 4 s gap; 23 gaps) | — | 53 s of gaps | — | 2.0 s | 0.237 | n/a (gap-list operation) |
| Commit-drop beside max gap (minus git45 or minus git47) | 24 | 57 s | 2.478 s/commit | 2.0 s | 0.443 | 1 at break >=7 s; the merged gap is 7 s |

The owned 120 s rule sits inside an 11-break plateau: one cluster for every break from 4 s to 900 s (900/4 = 225x stability, proven math). The only forced split is at any break in (3, 4): the single 4 s gap divides a head nineteen (pos 1-19, span 39 s) from a tail six (pos 20-25, span 14 s). Head-drop and tail-drop both move CV by <=0.003 and condensation by <=0.028 s/commit — no boundary commit carries this wave (contra wave-57b, where dropping the head commit before a 40 s gap moved CV 1.395 -> 0.639, `studies/git31-verdict-cluster-timing-wave57b-1214.md:82,86`, 2026-12-15). Gap-list deletion (CV 0.267 -> 0.237) and commit-drop (CV 0.267 -> 0.443, because the 3 s + 4 s neighbour gaps merge into 7 s while the span stays 57 s) are different operations with opposite-signed CV moves; quoting either number without naming its operation is a misread waiting to happen.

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
| wave-60 tail-drop sensitivity | 02:58:55-02:59:49Z (n=24, 54 s) | 03:02:19-03:03:18Z (n=25 window) | **[150, 263] s** |
| wave-57 | 02:29:14-02:31:25Z (n=25, 131 s) | 02:33:53-02:35:56Z (n=25, 123 s) | **148-402 s** |
| wave-56 matched | 02:14:42-02:15:31Z (n=23, 49 s) | 02:17:27-02:18:24Z (n=23, 57 s) | **116-222 s** |
| wave-51 landed subset | 00:58:50-01:00:15Z (n=23, 85 s) | 01:02:25-01:03:16Z (n=23, 51 s) | **130-266 s** |
| wave-49 | 00:28:39-00:29:08Z (n=13, 29 s) | 00:31:16-00:31:43Z (n=13, 27 s) | **128-184 s** |
| wave-47 | 23:58:39-23:58:54Z (n=5, 15 s) | 00:01:17-00:01:26Z (n=5, 9 s) | **143-167 s** |
| wave-46 (replicate) | 23:28:52-23:29:23Z (n=11, 31 s) | 23:31:55-23:32:20Z (n=11, 25 s) | **152-208 s** |

For wave-60 the lower bound is last land 02:59:52Z -> first verdict 03:02:19Z = 147 s; the upper is first land 02:58:55Z -> last verdict 03:03:18Z = 263 s. Any land<->verdict pairing falls inside [147,263] s, so the bracket is exact without per-row hub seconds. Bracket width = 57 + 59 = 116 s (proven-math identity). Edge-to-edge offsets (order-preserved inference only, not per-row measurement): start-start +204 s, end-end +206 s (rise 2 s = 59-57 exactly); the hub window (59 s) is 2 s wider than the git span (57 s), a 3.5% window-width expansion. The lower bound 147 s clears the 120 s break by 27 s and sits inside the [128,152] s lower-bound family (waves 46/47/49/51/57 lowers 152/143/128/130/148 s); neither the head-drop (lower bound unchanged, 147 s) nor the tail-drop (150 s) sensitivity moves it across the break. Wave-56's 116 s straddle (`studies/git39-verdict-cluster-timing-wave56-1214.md:122,168`, 2026-12-15) does not repeat: at the 120 s rule wave-60 is two clusters on either pairing basis, and the separation rests on the bracket as well as on event structure (0 commits in the hub window on any ref, measured 2026-12-15).

### Carrier-tip readability across three freezes of the same cohort (tier M each freeze)

| Freeze (HEAD committer, UTC) | Readable tips | Method as stated in that read | Readable tips priced |
|---|---:|---|---|
| git17 first read, HEAD `6c150cb` 2026-12-15T03:14:20Z (`studies/git17-verdict-cluster-timing-wave60-1214.md:34,108`, 2026-12-15) | 10/25 | `refs/heads/burst/t_<row>` by `rev-parse --verify` and `for-each-ref` (agree) | git16, git15, git12, git14, git18, git19, git17, git20, git13, git11; tips 02:45:52-02:52:59Z (427 s wide), tip->land median 571.5 s |
| git39 second read, same HEAD `6c150cb` (`studies/git39-verdict-cluster-timing-wave60b-1214.md:37,122-124`, 2026-12-15) | 2/25 | `burst/<rowid>` or `origin/burst/<rowid>` verify | git36 `d518143` 02:50:15Z, git39 `225ab09` 02:50:32Z; tips 17 s apart, tip->land 566/555 s |
| This read, HEAD `535812e` 2026-12-15T03:44:05Z (measured 2026-12-15) | **0/25** | `burst/<rowid>`, `origin/burst/<rowid>`, `refs/heads/burst/<rowid>` verify (all agree: none); `--all --grep` = 1 object (squash) for all 25; `d518143`/`225ab09` not valid object names in this clone | none — cohort tip spread NIC in full |

Readability of the same 25 carrier refs has read 10/25, then 2/25, then 0/25 across three dated freezes of the same cohort (wave-57 read 0/25 and wave-56 0/23 at their freezes, `studies/git31-verdict-cluster-timing-wave57b-1214.md:132-135`, 2026-12-15; `studies/git39-verdict-cluster-timing-wave56-1214.md:128-132`, 2026-12-15). The git clock did not change between freezes (the 25 squashes are ancestors of every freeze HEAD measured here); only ref/object survival in the clone changed. Any synchrony number priced from tips therefore carries its freeze stamp or it carries nothing: git17's 427 s tip spread describes git17's freeze, git39's 17 s tip gap describes git39's, and at this freeze there is no tip evidence left to price at all.

### Filed cohorts x land positions (tier D filed, tier M land positions, measured 2026-12-15)

| Filed cohort (>60 s filed-gap split) | n | Filed window (UTC) | Land positions (1..25) | Median land pos | Extracted land span (first->last member land) | Median proxy age (s) |
|---|---:|---|---|---:|---:|---:|
| C1 early | 14 | 02:27:51-02:28:21Z (30 s) | 6, 7, 10, 11, 14, 15, 16, 17, 18, 19, 20, 22, 23, 25 | 16.5 | 47 s (02:59:05-02:59:52Z) | 1880.5 |
| C2 mid | 6 | 02:37:26-02:37:41Z (15 s) | 4, 9, 12, 13, 21, 24 | 12.5 | 48 s (02:59:01-02:59:49Z) | 1306.5 |
| C3 late | 5 | 02:39:30-02:39:38Z (8 s) | 1, 2, 3, 5, 8 | 3.0 | 14 s (02:58:55-02:59:09Z) | 1165 |

Median land position falls monotonically across filing cohorts: 16.5 (filed first) -> 12.5 -> 3.0 (filed last). All five C3 members land inside the first eight positions (four of five inside the first five); no C1 member lands before position 6. The Spearman rank correlation between filed rank (four-way tie at 02:39:38Z averaged, proven math) and land position is -0.623 over n=25: later-filed rows land earlier, descriptively, on this one wave. The cohorts interleave (C2 members sit at positions 4, 9, 12, 13, 21, 24), so this is a cohort-level drain shape, not a strict reverse-filed order — and it is a statement about the lander's drain order inside one 57 s train, not about seat finish times, which remain NIC without per-row READY seconds.

### Inter-batch rhythm (tier M, git clock, extended at this freeze)

| Edge | Value |
|---|---:|
| Start-to-start: wave-57 train start 02:29:14Z -> git24 singleton `00e5b8f` 02:43:45Z | 871 s |
| Start-to-start: singleton 02:43:45Z -> wave-60 start 02:58:55Z | 910 s |
| Start-to-start: wave-60 start 02:58:55Z -> next train start `1437729` 03:13:53Z | 898 s |
| Next train (n=15, 03:13:53-03:14:20Z, span 27 s) closed on the right by `7245f39` 03:28:55Z | 875 s after its end |
| Start-to-start: next train start 03:13:53Z -> `7245f39` 03:28:55Z | 902 s |
| Idle out of wave-60: train end 02:59:52Z -> Feed `4379a4c` 03:09:05Z | 553 s |
| Duty: span 57 s / window [`00e5b8f` 02:43:45Z -> `4379a4c` 03:09:05Z = 1520 s] | 3.8% |

Four consecutive start-to-start steps into, through and out of wave-60 read 871, 910, 898, 902 s (mean 895.25 s, spread 39 s, proven math) — the ~15 min cadence holds at this freeze with the right-hand train now closed (n=15, span 27 s) instead of truncated at HEAD as at the git17/git39 freezes. This row itself filed 2026-12-15T03:08:49Z (tier D), 331 s after the wave-60 hub window end — a post-wave-60 refill, excluded from the n=25.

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

Wave-60 at fixed hub n=25 reads 2.458 s/verdict against wave-57's 5.125 (-52.0%, proven math): wave-57's widening was a one-wave excursion, and wave-60 returns inside the dated 2.25-3.47 band (waves 28-56). The n-basis is verified, not assumed: brief seat list and train seat list are identical (25 distinct seats, measured 2026-12-15), so no denominator artefact is available in either direction (wrong n=24 would read 59/23 = 2.565 s/verdict; wrong n=23 would read 59/22 = 2.682 — both rejected, F5). One tight wave does not restore a floor: waves 56 (2.591 at n=23) and 60 (2.458 at n=25) sit above the wave-47/49 plateau figures (2.250) at comparable-or-larger n.

## Findings

F1. **Wave-60 is one verdict cluster of 25 in 59 s, at 2.458 s/verdict (n=25, verified seat-set match) — back inside the dated 2.25-3.47 band.** The hub window 03:02:19-03:03:18Z at n=25 sits between wave-56 (2.591 at n=23) and the wave-47/49 figures (2.250), and the land clock corroborates it per-row (2.375 s/commit, median gap 2.0 s). Per-row hub seconds, median/max gap point values, max-gap position and CV are NIC; only n, span, the derived cadence and the conditional bounds are stateable (tier B + proven math). Unchanged from the git17/git39 reads at this third freeze, because the git clock is immutable — what changed is everything ref-survival-dependent (F3).

F2. **The verdict cluster is the second of two distinct event stages, bracket-proven again: leg [147,263] s, insensitive to both boundary sensitivities.** Matched leg [147,263] s (head-drop [147,261] s; tail-drop [150,263] s; width 116 s = 57+59 s): lower bound 147-150 s clears the 120 s break by 27-30 s and sits inside the [128,152] s lower-bound family (waves 46/47/49/51/57 lowers 152/143/128/130/148 s). Wave-56's straddle (lower bound 116 s, `studies/git39-verdict-cluster-timing-wave56-1214.md:168`, 2026-12-15) does not repeat on any basis priced here, and the separation rests on the bracket as well as on event structure (0 commits in the hub window on any ref, measured 2026-12-15).

F3. **Carrier-tip readability decays across freezes of the same cohort: 10/25 -> 2/25 -> 0/25.** The git17 read priced 10 readable tips (427 s spread, tip->land median 571.5 s) at HEAD `6c150cb`; the git39 read, at the same HEAD commit, priced 2; this read, at HEAD `535812e` (committer 2026-12-15T03:44:05Z), prices 0 by three ref methods, with the two previously priced tip objects absent from this clone. The underlying squashes never moved. A tip-based synchrony number is therefore a statement about a clone at a freeze, not about the wave — and the all-25 synchrony refutation must rest on filed times alone (F6), as it does here. Neither landed read could state the decay; it is observable only because the cohort was re-read at successive freezes.

F4. **The land cluster is one cluster across an 11-break plateau (every break 4-900 s), with four distinct sensitivity operations that must not be pooled.** Gaps are {1 s x1, 2 s x14, 3 s x8, 4 s x1}; the only forced split is at any break in (3, 4), into 19+6 at the max gap (git45->git47, gap #19, 0-based index 18, position 0.783 — re-verified here; git17's burst-card parenthetical names the preceding 3 s gap, `studies/git17-verdict-cluster-timing-wave60-1214.md:72`, 2026-12-15). Head-drop moves CV 0.267 -> 0.268 and tail-drop -> 0.270 (both inert, contra wave-57b's 1.395 -> 0.639); gap-list deletion of the max gap gives CV 0.237 while commit-drop beside it gives CV 0.443 (merged 7 s gap, span unchanged at 57 s). A rule stored from wave-57 ("expect a head pause; price the main-body subset") misfires on wave-60 — the subset sensitivity must be re-run per wave, per freeze, with its operation named.

F5. **Wave-60 has no denominator trap: hub n=25 and train n=25 agree seat-for-seat (measured), so 2.458 s/verdict is not an artefact in either direction.** Brief and train seat multisets are identical (25 distinct seats, sorted lists equal, 2026-12-15). Dividing the 59 s hub span by 24 would give 2.565 s/verdict and by 23 would give 2.682 — both REJECTED for the hub denominator, because the hub counted 25 flips over the same 25 seats the train carries. The n=24 subsets are quoted on the land clock only, where they change no headline (F4).

F6. **No cohort synchrony reading is possible, and the filed-cohort shape prices the drain instead: later-filed cohorts land earlier.** Carrier evidence at this freeze is 0/25 (F3). Filed times span 707 s in three cohorts (C1 n=14 filed 02:27:51-02:28:21Z; C2 n=6 filed 02:37:26-02:37:41Z; C3 n=5 filed 02:39:30-02:39:38Z), compressed 12.4x into the 57 s land train; median land position falls 16.5 -> 12.5 -> 3.0 across C1/C2/C3 and the filed-rank vs land-position Spearman correlation is -0.623 (n=25, ties averaged, proven math). The cluster is the lander's drain cadence — newest cohort first on this wave, interleaved thereafter — not proof the seats finished together, and not a dispatch batch (707 s of filings refute that in the other direction).

F7. **Batch rhythm holds at ~15 min on the git clock, now with the right-hand train closed.** Start-to-start steps 871, 910, 898, 902 s (mean 895.25 s, spread 39 s) run unbroken from the wave-57 train through the git24 singleton, wave-60, and the 03:13:53Z train (n=15, span 27 s, closed by `7245f39` at 03:28:55Z after an 875 s gap). A 57 s pass inside a ~15 min rhythm (duty 3.8% on the named window) is a pass, not a stall; alarm logic keys on missed passes, never on a quiet-looking window (2026-12-15, tier M).

## Ranked recipe: verdict-cluster timing rule for two-stage waves (wave-60 cluster-b read)

Weights: evidence strength 0.40, measurability 0.25, cost 0.20, misreading risk (5 = safest) 0.15. Scores 1-5.

| Rank | Rule | Evidence | Meas. | Cost | Risk | Weighted |
|---|---|---|---|---|---|---:|
| 1 (WINNER) | **Read a wave as two event stages — land squashes, then hub verdicts, leg bracket between — freeze-stamped, with the leg's LOWER bound as the comparable scalar and per-wave sensitivities re-run at that freeze.** Search the git log at least 4 min before the hub window, not only inside it; take the contiguous chain whose seats match the brief (primary n); print counting-set sensitivities beside it. Deciding numbers: wave-60 land 02:58:55-02:59:52Z (n=25, 57 s) -> verdict 03:02:19-03:03:18Z (n=25, 59 s), leg [147,263] s — lower bound 147 s inside the [128,152] s family, clear of the 120 s break on primary, head-drop (147 s) and tail-drop (150 s) bases alike; one land cluster at every break 4-900 s (225x plateau) at this freeze. | 5 | 5 | 5 | 4 | **4.85** |
| 2 | **Span-guard the hub read: quote n + span + span/(n-1) plus conditional gap bounds, naming the n-basis every time, after verifying the two seat lists match.** Deciding numbers: wave-60 verified n=25 gives 2.458 s/verdict (mean gap exactly 2.458 s, median in [0, 4.917] s, max gap in [2.458, 59] s, 24 gaps summing to 59 s, proven math); the rejected n=24/n=23 denominators give 2.565/2.682 s/verdict; wave-60's 59 s span (< 120 s break) guarantees the one-cluster inference while wave-57's 123 s span left it undecidable. | 5 | 4 | 5 | 5 | **4.75** |
| 3 | **Name the operation in every CV sensitivity: head-drop, tail-drop, gap-list deletion and commit-drop are four different numbers.** Deciding numbers on wave-60: primary CV 0.267 (median gap 2.0 s, mean 2.375 s); head-drop 0.268, tail-drop 0.270 (both inert — no boundary commit carries this wave, contra wave-57b's 1.395 -> 0.639); gap-list deletion of the single 4 s max gap 0.237; commit-drop beside that gap 0.443 (neighbour gaps merge to 7 s, span stays 57 s). Quoting "CV without the outlier" without its operation misstates the wave by up to 0.21 in either direction. | 4 | 5 | 5 | 4 | **4.50** |
| 4 | **Check carrier-tip readability at the current freeze before any synchrony claim; report the readable count with its freeze stamp, treat decayed-to-zero readability as NIC for the remainder, and price the filed-cohort x land-position shape instead.** Deciding numbers: same cohort, three freezes — 10/25 (HEAD `6c150cb` 2026-12-15T03:14:20Z, git17 read), 2/25 (same HEAD, git39 read), 0/25 (HEAD `535812e` 2026-12-15T03:44:05Z, this read); filed-spread 707 s with cohort land-position medians 16.5/12.5/3.0 and Spearman -0.623 prices the drain shape with no tip evidence at all. | 5 | 3 | 4 | 5 | **4.30** |
| 5 (REJECTED) | **Carry a prior wave's or prior freeze's shape to the next read: wave-57's head pause and 5.125 s/verdict cadence, wave-56's 116 s leg straddle, or git17-freeze tip readability (10/25, 427 s spread).** Refuted on wave-60's own numbers: condensation at fixed n=25 fell 5.125 -> 2.458 s/verdict in one step; the head sensitivity is inert here (CV +0.001); the leg lower bound clears the break on every basis (147-150 s); and tip readability decayed to 0/25 without any git-clock change. Each shape must be re-priced per wave and re-stamped per freeze. | 2 | 4 | 5 | 2 | **3.10** |

Winner: rule 1, with rules 2-4 as its reporting companions (rule 1 ranks first because it is the only rule that reads both measurable stages, names the leg between them, and carries the freeze stamp wave-60's tip decay forced). Measurable check for a follow-up row: on the next wave, search `git log HEAD` from 5 min before the hub window to 1 min after (and census to the next train start), form land clusters at the 120 s rule from the contiguous tip chain, verify seat-multiset agreement between brief and train before quoting condensation, re-check the leg bracket against the unconditional envelope now spanning lowers [116,152] s and uppers [167,402] s (wave-56 low, wave-57 high), run the head-drop, tail-drop, gap-deletion and commit-drop sensitivities as four named operations, re-price carrier-tip readability at that freeze (expect decay; record x/n + HEAD), and re-price the filed-cohort x land-position shape; if a wave's bracket lies wholly below 116 s, if condensation at n>=23 again exceeds ~3.5 s/verdict, or if a sensitivity operation moves CV by >0.1, re-price rules 1-3. Separately, hold n=25 and tier B fixed to test whether condensation near 2.458 s/verdict repeats, the wave-57 widening recurs, or the cohort-position ordering (-0.623 here) repeats.

## Limits / unscanned scope

- **Per-row hub verdict seconds are NIC.** `burst/supervisor.py:102-106` `notes_of` returns only `{by, note}` and drops the event `at`; no board export is in this clone. Median/max gap point values, max-gap position, CV and per-row hub order are unscanned; only n, span, derived cadence and conditional bounds are stated.
- **Per-row land<->verdict pairing is NIC.** The [147,263] s leg is an exact bracket for any pairing, not per-row values. Start-start (+204 s) and end-end (+206 s) offsets are order-preserved inferences, labelled as such.
- **Carrier tips are 0/25 readable at this freeze — the cohort's tip evidence is exhausted in this clone.** The decay 10/25 -> 2/25 -> 0/25 is stated across three reads whose freeze stamps are HEAD committer times; the wall-clock instants at which git17 and git39 performed their ref scans are not stated in their files and are unscanned here, so no decay rate per hour is claimed. Whether the refs were pruned by the supervisor, by a fetch, or by clone-local cleanup is unscanned; the priced facts are the three dated counts and the absence of objects `d518143`/`225ab09` in this clone (measured 2026-12-15).
- **The filed-cohort position shape is one wave, descriptive.** Spearman -0.623 rests on 25 rows with a four-way filed tie and three cohorts; it prices wave-60's drain order only. No claim is made that later-filed-first is a lander rule, and no per-seat finish-time inference is drawn from it.
- **Waves 58 and 59 are unscanned.** No wave-58 or wave-59 study exists in this clone (glob measured 2026-12-15); the leg/condensation series jumps wave-57 -> wave-60 over that gap, and nothing here prices the intervening waves.
- **Sibling facets git47 (wave-60 cluster) and git43 (wave-60 ordering) are absent in this clone.** Both are allocations in this same fill25 cycle481 (brief, tier B); no file for either exists at HEAD `535812e` (measured 2026-12-15). Ordering inside the pass is not measured here; if a sibling lands with different row-set facts, this file's tier-B window is the brief's, not the sibling's.
- **The 03:13:53Z train is rhythm-only.** Its n=15/span 27 s shape is tier M at this freeze and it is closed on the right by `7245f39` (03:28:55Z), but no hub window for it is relayed in clone, so no leg or verdict condensation is priced through it; whether it is a complete batch under its own brief is unscanned.
- **The intervening pass at 02:43:45Z is n=1 on HEAD.** `00e5b8f` (git24) is the lone HEAD commit between the wave-57 train end (02:31:25Z) and the wave-60 start (02:58:55Z), besides Feed `59f18ce` at 02:39:30Z (`studies/git39-verdict-cluster-timing-wave60b-1214.md:193`, 2026-12-15; `59f18ce` committer re-verified 2026-12-15). Whether sibling commits of that tick landed off-HEAD is unscanned; the 871 s step into it and 910 s step out are start-to-start edges over a thin tick, not two measured full batches.
- **n=25, 24 gaps, one wave, one day for the new numbers.** The land median gap (2.0 s) rests on fourteen 2 s gaps and the CV on the full gap list including one 4 s gap (F4); the condensation return is one wave step at fixed n=25; the tip-decay series is three freezes of one cohort in one clone.
- **Conditional bounds assume the brief window is first-to-last.** Mean/median/max-gap intervals assume 03:02:19Z and 03:03:18Z are the first and last verdict times. If the window is a rounded hub label instead, only the aggregate rate (0.424 verdicts/s at n=25) survives intact.
- **Cross-wave condensation mixes tiers and n.** Wave-60's hub span is tier B while several comparators carry per-row git gaps, and n ranges 4-25; the return to 2.458 s/verdict is a single-wave-pair observation at fixed n=25, not a trend or a restored floor.
- **The `--all` census covers 02:58:55-03:03:18Z only** (plus the named rhythm neighbours). Outside that window, non-HEAD refs were not censused for wave-60; the empty extra-sensitivity statement (Method) is a statement about the land window and its immediate surroundings, where a boundary commit could actually move the card.
- **Tier D filing decode** carries any row-id decode error; proxy ages are upper bounds on READY age and are never labelled READY ages.
- **External lander unscanned.** The burst lander implementation is not in this repo; queue citations describe the in-repo pass only.
- **Delivery form:** this file is the only change; the pre-existing harness `opencode.json` edit was restored before measuring and is never staged.

## Sources (dated; reference date 2026-12-15)

Age classes per `tools/study_freshness_check.py` (60-day tool/data class, 2-year method class): tool rows within 60 days of 2026-12-15; method rows within 2 years; proven math flagged and excluded from the count.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | Brief of row `t_26121503084989e397` (SL-GOAL fill25 cycle481, allocation git49 verdict-wave60-cluster-b): 25 rows landed git at 2026-12-15T03:02:19-03:03:18Z, seats git2,3,8,10,11,12,13,14,15,16,17,18,19,20,36,39,41,42,43,44,45,46,47,49,50, proofs PASS; probe claimed16/todo9/blocked15, doubles git1,9,10,21,24,27,34,40, zero-open = the 25 seats; blocked15 rows/14 seats cited not edited; scoped landed >=2034 (25 new since 2026-12-15T02:57:46Z); git17/git39/git43/git47 sibling allocations | 2026-12-15 | tool (board relay) | Batch definition, hub window, n, proofs, probe mix, second-cohort framing |
| S2 | `git log --first-parent` at HEAD `535812ecdc74853fb1996a017eeeeb08b82291d9` (2026-12-15T03:44:05Z), measured 2026-12-15: contiguous 25-commit run 02:58:55-02:59:52Z (`3af8cc1` git16 … `0e65fc7` git8), seat set identical to brief 25/25, author==committer timestamp 25/25, one file per commit 23/25 (2-file exceptions `3af8cc1`, `ad1f013`), row id in subject 25/25; previous commit `00e5b8f` 02:43:45Z (910 s before), next `4379a4c` 03:09:05Z (553 s after), next train `1437729` 03:13:53Z n=15 span 27 s closed by `7245f39` 03:28:55Z (875 s after its end; steps 871/910/898/902 s) | 2026-12-15 | tool (git measurement) | Land cluster rows, gaps, span, CV, condensation, rhythm |
| S3 | `git log --all --since=2026-12-15T02:58:55Z --until=2026-12-15T03:03:18Z` = exactly the 25 train objects, all HEAD ancestors; `git rev-list --all --since=2026-12-15T03:02:19Z --until=2026-12-15T03:03:18Z --count` = 0, measured 2026-12-15 | 2026-12-15 | tool (git measurement) | No commit in the hub window on any ref; no non-HEAD boundary commit; two-stage separation |
| S4 | Carrier-tip scan at HEAD `535812e`, measured 2026-12-15: `rev-parse --verify` on `burst/<rowid>`, `origin/burst/<rowid>`, `refs/heads/burst/<rowid>` = 0/25 for all 25 wave-60 row ids; `--all --grep=<rowid>` = 1 object (squash) for all 25; `git cat-file -t d518143` / `225ab09` fail (objects absent in this clone) | 2026-12-15 | tool (git measurement) | Carrier-tip readability 0/25 at third freeze; decay series endpoint |
| S5 | Row-id decodes (tier D) this run: cohort filed 2026-12-15T02:27:51Z (git8 `t_261215022751cfc6cb`) through 2026-12-15T02:39:38Z (git16 `t_2612150239384ee0dc` et al., four-way tie); cohorts C1 n=14 02:27:51-02:28:21Z, C2 n=6 02:37:26-02:37:41Z, C3 n=5 02:39:30-02:39:38Z; this row `t_26121503084989e397` filed 2026-12-15T03:08:49Z | 2026-12-15 | tool (tier D) | Filed instants, filed spread 707 s, proxy ages, cohort x land-position |
| S6 | `studies/git17-verdict-cluster-timing-wave60-1214.md:14-15,34,72,89,104,108` (wave-60 first read: leg [147,263] s, tips 10/25 at HEAD `6c150cb` 2026-12-15T03:14:20Z, tip spread 427 s, burst-card parenthetical naming gap #18), 2026-12-15; landed in this clone as `4c857c8` 2026-12-15T03:43:55Z | 2026-12-15 | method | First-read freeze of the decay series; max-gap endpoint correction |
| S7 | `studies/git39-verdict-cluster-timing-wave60b-1214.md:14-15,37,86,116,122-124,127` (wave-60 second read: leg [147,263] s, tips 2/25 at same HEAD `6c150cb`, max gap git45->git47, head-drop inert), 2026-12-15; landed in this clone as `4b5b490` 2026-12-15T03:43:52Z | 2026-12-15 | method | Second-read freeze of the decay series; sensitivity precedent |
| S8 | `studies/git49-verdict-wave56-cluster-b-1214.md:5,13-15,31,119,149` (second-cohort -b form, git49-seat break set 2,3,4,5,6,7,10,11,17,30,120,300,900 s, filed spread 7786 s compressed 152.7x), 2026-12-15 | 2026-12-15 | method | This seat's template; break set fixed before results |
| S9 | `studies/git31-verdict-cluster-timing-wave57b-1214.md:14,21,35,37,49-97,126,132-135,141-148,156-164,176,194` (wave-57b second-cohort form: head-gap sensitivity CV 1.395->0.639, leg [148,402] s, hub 5.125 s/verdict at n=25, tips 0/25, condensation series), 2026-12-15, and `studies/git39-verdict-cluster-timing-wave56-1214.md:71,112,120-122,128-132,139-143,160,168` (wave-56 leg [116,222] s straddling the 120 s break, tips 0/23, filed spread 7786 s), 2026-12-15 | 2026-12-15 | method | Leg-straddle and head-pause precedents wave-60 clears; condensation comparators |
| S10 | `studies/lander-wave-batching-1210.md:104-108,164` (cluster = maximal run gaps <=120 s; break rule >120 s; squash caveat), 2026-12-11 | 2026-12-11 | method | Cluster bands, author==committer caveat |
| S11 | `superleader/ready_note.py:96-103` (READY/LANDED/FIX kinds) and `burst/supervisor.py:102-106` (`notes_of` drops event `at`), read 2026-12-15 | 2026-12-15 | tool (code) | Verdict vocabulary; why per-row hub seconds are NIC |
| S12 | `tools/study_freshness_check.py` (60-day tool / 2-year method classes; CLI; `tools/test_study_door.py` absent, `ls tools/` this run), read 2026-12-15 | 2026-12-15 | tool | Dated-source discipline, form note |

Dated tally: S1-S12 = 12 dated sources, 2026-12-11 to 2026-12-15, all inside the 60-day tool class and 2-year method class at reference date 2026-12-15. Proven math flagged and excluded from the count: medians/means of gap lists; CV = population standard deviation / mean; condensation = span/(n-1); rate = n/span; posting-leg bracket arithmetic and width identity (land span + hub span); conditional gap bounds over n-1 gaps summing to the span; inter-batch subtraction and step means; filed-span, compression-ratio and percentage conversions; the 11-break plateau width (900/4); cohort position medians and the Spearman rank correlation over averaged filed ranks.

## CHECK

Brief CHECK: `test -f studies/git49-verdict-wave60-cluster-b-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git49-verdict-wave60-cluster-b-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git49-verdict-wave60-cluster-b-1214.md --today 2026-12-15` (expect exit 0, no STALE line).

Suite: `python3 -m pytest -q` in this worktree, measured by the checker sub-agent — pass count carried on this row's RESULT line.

Scope: this row's committed diff is only `studies/git49-verdict-wave60-cluster-b-1214.md`; the pre-existing harness `opencode.json` modification was restored before measuring and is never staged.

## FILES

studies/git49-verdict-wave60-cluster-b-1214.md (new, only changed file)

---

*Study conducted 2026-12-15, reference date 2026-12-15.*
