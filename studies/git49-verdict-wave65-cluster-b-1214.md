# git49 verdict-wave65-cluster-b 1214: verdict cluster timing inside the wave-65 second cohort (git train 2026-12-15T04:43:58-04:44:57Z, 24 landings, 59 s; hub batch 2026-12-15T04:47:57-04:48:14Z, 8 verdicts, 17 s; freeze HEAD `f513fbc` 2026-12-15T05:08:57Z)

Study date: 2026-12-15

Slug: `git49-verdict-wave65-cluster-b-1214` · Seat: git49 · This row: `t_261215045857c610ce` (SL-GOAL fill24 cycle492; allocation git49 verdict-wave65-cluster-b; filed 2026-12-15T04:58:57Z, tier D) · Scope: the 24 seats emptied at probe (git2, git3, git5, git6, git11, git12, git13, git14, git15, git16, git17, git18, git20, git23, git24, git26, git30, git41, git44, git45, git46, git47, git49, git50; 8 git landings at hub 2026-12-15T04:47:57-04:48:14Z, rest routing-out/lease-expiry; proofs PASS) — in git49's second-cohort (-b) read: a later-freeze re-read of the one wave-65 event (git47's wave-65 cluster read and git17's wave-65 cluster-timing read are sibling allocations in the same fill, absent in this clone and cited gap-only, not duplicated; git23's wave-65 ordering facet likewise) — how the verdicts cluster in time, what the 8-verdict hub batch does to any condensation or leg claim, how filed cohorts map to land positions, and which clocks are measurable here versus NIC. Deliverable: this file only — question, method (row sets + time fields, bands), results table (n + medians/rates), ranked recipe with deciding numbers, limits/unscanned scope, >=5 dated citations.

FILES: studies/git49-verdict-wave65-cluster-b-1214.md (new; this file only)

Stand-down (measured 2026-12-15 before this write): `studies/git49-verdict-wave65-cluster-b-1214.md`, `studies/git47-verdict-wave65-cluster-1214.md`, `studies/git17-verdict-cluster-timing-wave65-1214.md` and `studies/git23-verdict-wave65-ordering-1214.md` are all absent in this clone, so those sibling facets remain allocation-only here. The pre-existing harness `opencode.json` modification (present before this row's first edit, measured 2026-12-15) was restored with `git checkout -- opencode.json` before measuring, is outside this brief, and is never staged.

## STUDY note (FIRST-GO, written before the first body line)

- **ASKS:** One new file answering, with dated evidence and a ranked rule: inside the wave-65 second cohort (24 seats emptied at probe; 8 git landings at hub 2026-12-15T04:47:57-04:48:14Z, rest routing-out/lease-expiry, proofs PASS), how are the verdicts clustered in time — clusters, spans, cadence, the land train before them, the leg between, whether an 8-verdict hub window can be read as the whole wave's verdict cluster, whether the cluster proves seats finished together, the inter-batch rhythm, and which clocks are measurable versus NIC? Deliverable: this file only — question, method (row sets + time fields, bands), results table (n + medians/rates), ranked recipe with deciding numbers, limits/unscanned scope, >=5 dated citations.
- **BEST:** Extend, do not rebuild. The cluster rule (maximal run, gaps <=120 s) is owned by `studies/lander-wave-batching-1210.md:100-108` (2026-12-11); the two-clocks read (land squashes, then hub verdicts, leg bracket between) and the second-cohort (-b) form were priced on wave-60 by this seat (`studies/git49-verdict-wave60-cluster-b-1214.md:14-21,27,111,195-201`, 2026-12-15: leg [147,263] s, hub 2.458 s/verdict at verified n=25, tips decaying 10/25 -> 2/25 -> 0/25) and on the post-wave-60 beats by git17 (`studies/git17-verdict-cluster-timing-wave63-1214.md:31-38,110,124`, 2026-12-15: provisional wave labels by rhythm + seat-set + scoped-delta checks; leg-lower series 152, 143, 128, 130, 128, 116, 148, 147 s). Gap owned here, and only here: (a) wave-65 is the first wave whose relayed hub window (n=8) demonstrably does NOT carry the land train's n (n=24, seat set identical to the brief's zero-open list, measured here), so the denominator-basis guard of wave-60-b must be priced with the two n's priced separately, never pooled into one condensation; (b) the git49-seat break set (2,3,4,5,6,7,10,11,17,30,120,300,900 s, fixed before results, from `studies/git49-verdict-wave60-cluster-b-1214.md:27`, 2026-12-15) is run on wave-65 for the first time; (c) filed-cohort x land-position mapping is priced here (Spearman +0.181, non-monotonic cohort medians — contra wave-60's -0.623), not in either sibling allocation. Ordering is not re-measured here (git23's facet, gap-only).
- **DATA:** Measured 2026-12-15 in this worktree at HEAD `f513fbcdb3783ec332d24a3f837fc1298d2e426f` (committer 2026-12-15T00:08:57-05:00 = 2026-12-15T05:08:57Z; -05:00 stamps converted to UTC before every subtraction). Tier M: `git log --first-parent` gives a contiguous 24-commit run 2026-12-15T04:43:58-04:44:57Z (`68f3e75` git3 through `ba43b44` git15), seat multiset identical to the brief's 24 zero-open seats 24/24, author==committer timestamp 24/24, row id in the subject 24/24, one file per commit 24/24; previous first-parent commit `e4d1030` (Feed) at 04:38:49Z (309 s before the run), next `c30206e` (git9 SL-PLAN) at 04:58:55Z (838 s after the run end). `git log --all` over 04:43:58-04:48:14Z returns 27 objects: the 24 train squashes plus 3 off-train objects (04:44:40Z, 04:45:50Z, 04:45:53Z; SL-PLAN round-56 / C14 rows filed 2026-12-15T04:38Z, no burst-agent squash tag); over the hub window 04:47:57-04:48:14Z `--all` and `rev-list --all` both return 0. Tier M carrier tips at this freeze: 0/24 by `rev-parse --verify` on `burst/<rowid>`, on `origin/burst/<rowid>` and on `refs/heads/burst/<rowid>` alike, and `--all --grep=<rowid>` returns exactly 1 object (the squash) for all 24 rows. Tier B: hub batch n=8 in 04:47:57-04:48:14Z, probe claimed32/todo0/blocked15, doubles list, zero-open 24, 8-new-since-04:47:54Z scoped >=2100, proofs PASS — from this brief. Tier D: row-id filing decode (chars 2-14 as YYMMDDHHMMSS UTC). Tier NIC: per-row hub seconds, the seats/order of the 8 hub verdicts, the total hub n for wave-65 (whether more verdicts posted after the batch), per-row land<->verdict pairing, and all 24 carrier tips at this freeze.
- **PLAN:** (1) stand-down above; (2) identify the wave-65 land train by three named checks (seat-set equality, leg plausibility against the [116,152] s lower-bound family, the 8-new scoped count matching the hub batch); (3) tabulate land rows (seat, hash, row id, filed, land, gap) and burst stats; (4) sensitivity at the git49-seat break set, plus gap-list-deletion vs commit-drop kept distinct; (5) hub batch stats with conditional gap bounds and the two wrong-basis denominators priced and rejected; (6) posting-leg bracket with the subset caveat stated; (7) carrier-tip recheck at this freeze by three ref methods + grep; (8) filed-cohort x land-position table and rank correlation; (9) inter-batch rhythm through the completed 03:43:52Z segment and the 04:29:44Z train; (10) ranked recipe with deciding numbers; (11) brief CHECK + freshness + full suite via the checker; (12) commit only this file by explicit path.
- **DONE-10/10:** file exists non-empty; brief CHECK dated-count >= 5; question / method (row sets + time fields + bands) / results table (n + medians/rates) / ranked recipe with deciding numbers / limits + unscanned scope all present with named seats and measured timestamps; `git status` shows only this study file; full suite green with pass count on the RESULT line.

Note on form: the kit preamble names `tools/test_study_door.py` as the FIRST-GO check; that path does not exist in this clone (measured 2026-12-15: `tools/` holds only `study_freshness_check.py`), so per in-tree precedent the embedded STUDY note plus the brief CHECK and `tools/study_freshness_check.py` are the operative checks; no door pass is claimed.

DECIDED: primary land set is n=24 commits / 24 distinct seats (tier M train, seat set measured identical to the brief's 24 zero-open seats, 2026-12-15); the hub window is priced as a batch of n=8 (tier B), total wave-65 hub n NIC — the two n's are never pooled into one condensation. Sensitivities are head-drop (minus pos-1 git3 `68f3e75`), tail-drop (minus pos-24 git15 `ba43b44`), gap-list deletion of the single max gap, and commit-drop beside the max gap — four distinct operations, quoted separately wherever they differ, never pooled. DECIDED: "second cohort" here names this seat's -b read of the one wave-65 event at freeze HEAD `f513fbc`, following the wave-56b/wave-60b form (`studies/git49-verdict-wave60-cluster-b-1214.md:21`, 2026-12-15; `studies/git39-verdict-cluster-timing-wave63b-1214.md:5`, 2026-12-15), not a second burst and not a disjoint row set — the brief relays no second row set, and the land train's seats are the single zero-open 24.

## Question

For the twenty-four seats the brief lists as emptied at probe (git2, git3, git5, git6, git11, git12, git13, git14, git15, git16, git17, git18, git20, git23, git24, git26, git30, git41, git44, git45, git46, git47, git49, git50; 8 git landings at hub 2026-12-15T04:47:57-04:48:14Z, rest routing-out/lease-expiry; proofs PASS) — how are those verdicts clustered in time in this second-cohort read: one cluster or several, how wide, how fast per verdict, what leg separates the land from the verdict, does an 8-verdict hub window price the whole wave, does the cluster prove the twenty-four seats finished together, how do the filed cohorts map onto land positions, and what rhythm separates wave-65 from the trains before and after it? A "verdict" here is the kit's own note vocabulary — READY/FIX at the gate, LANDED at the hub (`superleader/ready_note.py:96-103`, read 2026-12-15). The hub LANDED batch is relayed (tier B); the git clock carries the land-squash commits (tier M), so wave-65 is read as two stages, exactly as waves 46/47/49/51/52/56/57/60 were. All times UTC.

Bands, fixed before results (2026-12-15): cluster = maximal run whose successive gaps are all <=120 s (the `studies/lander-wave-batching-1210.md:100-108` rule, 2026-12-11); big cluster = n>=3; land cluster = maximal run of land-squash commits on HEAD with gaps <=120 s; verdict cluster = the hub LANDED window (priced here as the relayed batch, n=8); posting leg = last land -> first verdict (lower bound) and first land -> last verdict (upper bound), because per-row pairing is NIC; condensation = span/(n-1) seconds per item, computed only on a clock's own n; rate = n/span; CV = population standard deviation / mean of the gap list (land cluster only, where per-row times exist); inter-batch idle = previous commit end -> this batch start; sensitivity breaks fixed before results (git49-seat set): 2, 3, 4, 5, 6, 7, 10, 11, 17, 30, 120, 300, 900 s.

## Method

Row sets and clocks, never conflated (all UTC; tier M = measured in-clone git, tier B = brief/hub relayed, tier D = row-id decode, tier NIC = not in clone):

- **Wave-65 identification (tier M+B, DECIDED):** three independent checks concur that the 04:43:58-04:44:57Z first-parent train is wave-65-land: (i) its 24 distinct seats equal the brief's zero-open 24 exactly (set equality 24/24, measured 2026-12-15); (ii) it ends 180 s before the relayed hub batch opens (04:44:57Z -> 04:47:57Z) — a posting leg in the dated family (Results), while no other train start sits in the preceding 10 min; (iii) the brief's scoped count rose by exactly the batch size (8 new since 2026-12-15T04:47:54Z, >=2100 at probe) inside the same 17 s window. If a fuller clone or a relayed per-row hub list contradicts any check, the label is withdrawn and the train keeps its timestamps.
- **Wave-65 hub batch (tier B, n=8 only):** hub 2026-12-15T04:47:57Z-04:48:14Z, n=8 git landings relayed, span 17 s. Probe at filing (`t_261215045857c610ce`, 2026-12-15T04:58:57Z tier D): claimed32 todo0 blocked15, doubles git1, git4, git7, git8, git9, git10, git19, git21, git27, git34, git40, git42, zero-open = exactly the 24 brief seats, blocked15 rows/14 seats cited not edited, scoped landed >=2100 (8 new since 2026-12-15T04:47:54Z) — all tier B from this row's brief (2026-12-15). Which 8 of the 24 train seats the batch carries, in which order, and whether further wave-65 verdicts posted after 04:48:14Z are NIC.
- **Wave-65 land set (tier M, primary n=24):** on first-parent, a contiguous 24-commit run 04:43:58-04:44:57Z (`68f3e75` git3 through `ba43b44` git15), one commit per brief seat (seat set measured identical, 24 distinct seats, 2026-12-15), row id in the subject 24/24, author==committer timestamp 24/24, one file per commit 24/24. The previous first-parent commit (`e4d1030`, Feed) sits 309 s before the run and the next (`c30206e`, git9 SL-PLAN round 56 areas E F) 838 s after its end, so on HEAD the run is isolated by >120 s breaks on both sides. `git log --all` over 04:43:58-04:48:14Z returns 27 objects: the 24 train squashes (all HEAD ancestors) plus 3 off-train objects at 04:44:40Z (`7404248`), 04:45:50Z (`1e875fa`) and 04:45:53Z (`7b32c0e`) carrying SL-PLAN round-56 / C14-held-breakthrough subjects for rows filed 2026-12-15T04:38Z, without the burst-agent squash tag — carrier/work commits in the same minutes, excluded from the train by tag and by first-parent consecutiveness. No commit object exists inside the hub batch window on any ref: `git rev-list --all --since=2026-12-15T04:47:57Z --until=2026-12-15T04:48:14Z --count` = 0, so the two stages cannot be the same commits.
- **Sensitivities (tier M, n=23 unless stated):** head-drop = train minus pos-1 git3 (`68f3e75`, 04:43:58Z); tail-drop = train minus pos-24 git15 (`ba43b44`, 04:44:57Z); gap-list deletion = the 23-gap list minus its single 5 s entry (22 gaps, an operation on the gap list, not a commit subset); commit-drop = train minus either commit beside the max gap (git14 pos-8 or git5 pos-9), which merges the neighbouring gaps into one 8 s gap. The last two are distinct operations and are never quoted as one number.
- **Neighbour batches (tier M):** before — the completed 03:43:52-03:44:05Z segment (n=7, 6 distinct seats, wave-63 head at the earlier freeze, `studies/git17-verdict-cluster-timing-wave63-1214.md:86-98`, 2026-12-15), the 04:29:44-04:30:56Z train (n=25, span 72 s) and the Feed singleton `e4d1030` at 04:38:49Z inside the idle after it; after — the 04:58:55-04:59:12Z segment (n=6, span 17 s, SL-PLAN round-56 landings) closed on the right by Feed `f513fbc` at 05:08:57Z. No in-clone brief names the 04:29 train a wave number and no hub window for it or for the 04:58 segment is relayed here, so they contribute land-clock rhythm only.
- **Carrier-tip set (tier M, 0/24 readable at this freeze):** for each of the 24 train row ids, `rev-parse --verify` on `burst/<rowid>`, `origin/burst/<rowid>` and `refs/heads/burst/<rowid>` verifies for 0 rows; `--all --grep=<rowid>` returns exactly 1 object (the squash) for all 24 rows (measured 2026-12-15 at HEAD `f513fbc`, 1440 s after the train end). Tip spread and tip legs over the cohort are therefore NIC in full at this freeze.
- **Filed time (tier D):** row-id decode, chars 2-14 as YYMMDDHHMMSS UTC, for the 24 train rows and for this row (`t_261215045857c610ce` -> 2026-12-15T04:58:57Z, 643 s after the hub batch end — a post-wave-65 refill, not a wave-65 landing, excluded from the n=24). Proxy age = filed -> land seconds, an upper bound on true READY age, never labelled READY age. Filed cohorts are the maximal groups separated by >60 s filed gaps; cohort x land-position uses the train position (1..24) of each member.
- **Tier NIC:** per-row hub verdict seconds (`burst/supervisor.py:102-106` `notes_of` returns only `{by, note}` and drops the event `at`, re-read 2026-12-15); seats and order of the 8 batch verdicts; total wave-65 hub n; per-row land<->verdict pairing; 24/24 carrier tips at this freeze; any board export (none in clone).

Derived fields: land-cluster gap = successive squash difference; span = last minus first; condensation = span/(n-1) on the clock's own n; rate = n/span; CV = pstdev/mean; posting leg = [last land -> first verdict, first land -> last verdict]; bracket width = land span + hub span (identity, algebraic on the four window endpoints regardless of pairing). Bands are applied only where per-row times exist; the hub batch gets n + span + condensation plus conditional gap bounds (proven math over n-1 non-negative gaps summing to the span). Rank correlation = Spearman coefficient between filed rank (ties averaged) and land position (unique ranks 1..24), proven math over the two rank lists.

## Results

### Wave-65 land cluster, n=24 (tier M, measured 2026-12-15, HEAD `f513fbc`)

| Pos | Seat | Hash | Row id | Land squash (UTC) | Filed (tier D) | Gap from prev (s) | Proxy age filed->land (s) |
|---:|---|---|---|---|---|---:|---:|
| 1 | git3 | `68f3e75` | `t_2612150338485e8d3f` | 2026-12-15T04:43:58Z | 2026-12-15T03:38:48Z | — | 3910 |
| 2 | git6 | `29031a0` | `t_2612150327518a50ba` | 2026-12-15T04:44:01Z | 2026-12-15T03:27:51Z | 3 | 4570 |
| 3 | git23 | `333dbb6` | `t_261215024749956edf` | 2026-12-15T04:44:03Z | 2026-12-15T02:47:49Z | 2 | 6974 |
| 4 | git16 | `8614985` | `t_26121503390149ad52` | 2026-12-15T04:44:05Z | 2026-12-15T03:39:01Z | 2 | 3904 |
| 5 | git47 | `0305890` | `t_261215030847b31b41` | 2026-12-15T04:44:07Z | 2026-12-15T03:08:47Z | 2 | 5720 |
| 6 | git44 | `9514807` | `t_261215030842ab1e08` | 2026-12-15T04:44:10Z | 2026-12-15T03:08:42Z | 3 | 5728 |
| 7 | git46 | `d28875a` | `t_2612150308463c6a32` | 2026-12-15T04:44:13Z | 2026-12-15T03:08:46Z | 3 | 5727 |
| 8 | git14 | `3a1f630` | `t_261215033858dfba68` | 2026-12-15T04:44:16Z | 2026-12-15T03:38:58Z | 3 | 3918 |
| 9 | git5 | `824b8dd` | `t_2612150327498fbf0d` | 2026-12-15T04:44:21Z | 2026-12-15T03:27:49Z | 5 | 4592 |
| 10 | git2 | `7e6a2b5` | `t_26121503384747d3c4` | 2026-12-15T04:44:24Z | 2026-12-15T03:38:47Z | 3 | 3937 |
| 11 | git18 | `4d25a69` | `t_261215035758d3373c` | 2026-12-15T04:44:27Z | 2026-12-15T03:57:58Z | 3 | 2789 |
| 12 | git26 | `c414a2f` | `t_26121502475283a997` | 2026-12-15T04:44:30Z | 2026-12-15T02:47:52Z | 3 | 6998 |
| 13 | git45 | `4603e5c` | `t_261215030844124889` | 2026-12-15T04:44:32Z | 2026-12-15T03:08:44Z | 2 | 5748 |
| 14 | git50 | `238da3b` | `t_2612150308515f91fc` | 2026-12-15T04:44:34Z | 2026-12-15T03:08:51Z | 2 | 5743 |
| 15 | git30 | `0ce167a` | `t_261215024757fa3e2b` | 2026-12-15T04:44:36Z | 2026-12-15T02:47:57Z | 2 | 6999 |
| 16 | git20 | `2610a9e` | `t_2612150358011d3f5c` | 2026-12-15T04:44:38Z | 2026-12-15T03:58:01Z | 2 | 2797 |
| 17 | git13 | `806bdc7` | `t_26121503385665da88` | 2026-12-15T04:44:40Z | 2026-12-15T03:38:56Z | 2 | 3944 |
| 18 | git49 | `9bc9d2f` | `t_26121503084989e397` | 2026-12-15T04:44:42Z | 2026-12-15T03:08:49Z | 2 | 5753 |
| 19 | git24 | `7cf8044` | `t_261215025746462ff2` | 2026-12-15T04:44:44Z | 2026-12-15T02:57:46Z | 2 | 6418 |
| 20 | git11 | `d67c860` | `t_26121503385379d4ae` | 2026-12-15T04:44:46Z | 2026-12-15T03:38:53Z | 2 | 3953 |
| 21 | git41 | `6c8924f` | `t_2612150308386c9d3d` | 2026-12-15T04:44:48Z | 2026-12-15T03:08:38Z | 2 | 5770 |
| 22 | git17 | `aab4168` | `t_261215035756b4514a` | 2026-12-15T04:44:51Z | 2026-12-15T03:57:56Z | 3 | 2815 |
| 23 | git12 | `e3ac96b` | `t_261215033855bd7c6c` | 2026-12-15T04:44:53Z | 2026-12-15T03:38:55Z | 2 | 3958 |
| 24 | git15 | `ba43b44` | `t_2612150339003d1a63` | 2026-12-15T04:44:57Z | 2026-12-15T03:39:00Z | 4 | 3957 |

Burst card (n=24): span 59 s, gaps 3, 2, 2, 2, 3, 3, 3, 5, 3, 3, 3, 2, 2, 2, 2, 2, 2, 2, 2, 2, 3, 2, 4 s, median 2.0 s, mean 2.565 s, max 5 s — the 8th gap (1-based; 0-based gap index 7, position 7/23 = 0.304), git14 `3a1f630` 04:44:16Z -> git5 `824b8dd` 04:44:21Z, measured 2026-12-15. CV 0.300, condensation 2.565 s/commit, rate 0.407 commits/s, span/n 2.458 s/row. Gap counts: thirteen 2 s, eight 3 s, one 4 s, one 5 s (proven math over the gap list). Proxy ages filed->land: 2789-6999 s, median 4581 s, over a 4212 s filed spread (2026-12-15T02:47:49Z git23 to 03:58:01Z git20): compression 4212/59 = 71.4x.

### Sensitivities: git49-seat break set and the four distinct subset operations (tier M, bands fixed before results, n=24)

| Basis / break | n | Span | Condensation | Median gap | CV | Clusters |
|---|---:|---:|---:|---:|---:|---|
| Primary train | 24 | 59 s | 2.565 s/commit | 2.0 s | 0.300 | 1 at every break >=5 s |
| Break 2 s | 24 | — | — | — | — | 11 clusters: 1, 4, 1, 1, 1, 1, 1, 1, 10, 2, 1 |
| Break 3 s | 24 | — | — | — | — | 3 clusters: 8, 15, 1 |
| Break 4 s | 24 | — | — | — | — | 2 clusters: 8, 16 |
| Breaks 5, 6, 7, 10, 11, 17, 30, 120, 300, 900 s | 24 | — | — | — | — | 1 cluster of 24 at each |
| Head-drop (minus pos-1 git3) | 23 | 56 s | 2.545 s/commit | 2.0 s | 0.307 | 1 at every break >=5 s |
| Tail-drop (minus pos-24 git15) | 23 | 55 s | 2.500 s/commit | 2.0 s | 0.289 | 1 at every break >=5 s |
| Gap-list deletion (drop the single 5 s gap; 22 gaps) | — | 54 s of gaps | — | 2.0 s | 0.237 | n/a (gap-list operation) |
| Commit-drop beside max gap (minus git14 or minus git5) | 23 | 59 s | 2.682 s/commit | 2.0 s | 0.482 | 1 at break >=8 s; the merged gap is 8 s |

The owned 120 s rule sits inside a 10-break plateau: one cluster for every break from 5 s to 900 s (900/5 = 180x stability, proven math). The forced splits are at any break in (4, 5) into 8+16 at the max gap, and in (3, 4) into 8+15+1 (the 4 s final gap then isolates git15). Head-drop moves CV 0.300 -> 0.307 and tail-drop -> 0.289 (both inert, <=0.011 — no boundary commit carries this wave, contra wave-57b's 1.395 -> 0.639 head sensitivity, `studies/git49-verdict-wave60-cluster-b-1214.md:90`, 2026-12-15). Gap-list deletion (CV 0.300 -> 0.237) and commit-drop (CV 0.300 -> 0.482, because the 3 s + 5 s neighbour gaps merge into 8 s while the span stays 59 s) are different operations with opposite-signed CV moves; quoting either number without naming its operation is a misread waiting to happen.

### Wave-65 hub batch (tier B, brief-relayed; total hub n NIC)

| Field | Value | Tier |
|---|---|---|
| n (batch verdicts relayed) | 8 | B |
| Hub batch window | 2026-12-15T04:47:57Z-04:48:14Z | B |
| Span | 17 s | B |
| Condensation span/(n-1) on batch n=8 | 2.429 s/verdict | B(derived) |
| Rate | 0.471 verdicts/s | B(derived) |
| Clusters at >120 s rule | 1 cluster, n=8, span 17 s (guaranteed: span <= 120 s) | B+proven math |
| Mean gap (conditional on window = first-to-last of the batch) | 2.429 s exactly | proven math |
| Median gap (conditional bound) | in [0, 4.857] s | proven math |
| Max gap (conditional bound) | in [2.429, 17] s | proven math |
| Total wave-65 hub n, batch seats/order, CV, max-gap position | NIC | - |
| REJECTED pooled denominators | 17/(24-1) = 0.739 s/verdict (hub span over land n); 59/(8-1) = 8.429 s/commit (land span over hub n) | proven math, rejected F2 |

### The posting leg between the two clusters (derived, no per-row pairing)

| Wave | Land cluster | Verdict cluster | Posting leg |
|---|---|---|---:|
| wave-65 (this file, primary) | 04:43:58-04:44:57Z (n=24, 59 s) | 04:47:57-04:48:14Z (n=8 batch, 17 s) | **[180, 256] s** |
| wave-65 head-drop sensitivity | 04:44:01-04:44:57Z (n=23, 56 s) | 04:47:57-04:48:14Z (n=8 batch) | **[180, 253] s** |
| wave-65 tail-drop sensitivity | 04:43:58-04:44:53Z (n=23, 55 s) | 04:47:57-04:48:14Z (n=8 batch) | **[184, 256] s** |
| wave-60 | 02:58:55-02:59:52Z (n=25, 57 s) | 03:02:19-03:03:18Z (n=25, 59 s) | **147-263 s** |
| wave-57 | 02:29:14-02:31:25Z (n=25, 131 s) | 02:33:53-02:35:56Z (n=25, 123 s) | **148-402 s** |
| wave-56 matched | 02:14:42-02:15:31Z (n=23, 49 s) | 02:17:27-02:18:24Z (n=23, 57 s) | **116-222 s** |

For wave-65 the lower bound is last land 04:44:57Z -> first batch verdict 04:47:57Z = 180 s; the upper is first land 04:43:58Z -> last batch verdict 04:48:14Z = 256 s. Because the 8 batch seats are NIC, this bracket is a global bound for whichever 8 pairings occurred (any paired verdict is >= 04:47:57Z and any paired land <= 04:44:57Z, so every leg is >= 180 s; symmetrically every leg is <= 256 s) — the bracket is exact for the batch without per-row hub seconds, but it is NOT a bracket for the other 16 train rows, whose verdicts (if posted) are unrelayed. Bracket width = 59 + 17 = 76 s (proven-math identity on the endpoints). Window offsets (not per-row measurements): window-start to window-start +239 s, train-end to batch-end +197 s. The lower bound 180 s clears the 120 s break by 60 s and exceeds every earlier priced lower bound (series 152, 143, 128, 130, 128, 116, 148, 147 s on waves 46/47/49/51/52/56/57/60, `studies/git17-verdict-cluster-timing-wave63-1214.md:110`, 2026-12-15) by 28 s over the previous maximum (152 s); neither sensitivity moves it across the break (head-drop 180 s, tail-drop 184 s). The separation of the stages also rests on event structure (0 commits in the hub window on any ref, measured 2026-12-15).

### Carrier-tip readability at this freeze (tier M)

0/24 train rows have a verifiable `burst/<rowid>`, `origin/burst/<rowid>` or `refs/heads/burst/<rowid>` ref at HEAD `f513fbc` (2026-12-15T05:08:57Z, 1440 s after the train end), and `--all --grep=<rowid>` returns exactly 1 object (the squash) for all 24 rows (measured 2026-12-15). For comparison at their own freezes: wave-63's beats read 0/37 (`studies/git17-verdict-cluster-timing-wave63-1214.md:34,114`, 2026-12-15) and wave-60's same cohort decayed 10/25 -> 2/25 -> 0/25 across three freezes (`studies/git49-verdict-wave60-cluster-b-1214.md:123-131`, 2026-12-15). Tip spread and tip->land legs are therefore NIC in full here; no synchrony claim in this file rests on tips.

### Filed cohorts x land positions (tier D filed, tier M land positions, measured 2026-12-15)

| Filed cohort (>60 s filed-gap split) | n | Filed window (UTC) | Land positions (1..24) | Median land pos | Median proxy age (s) |
|---|---:|---|---|---:|---:|
| C1 | 3 | 02:47:49-02:47:57Z (8 s) | 3, 12, 15 | 12 | 6998 |
| C2 | 1 | 02:57:46Z | 19 | 19 | 6418 |
| C3 | 7 | 03:08:38-03:08:51Z (13 s) | 5, 6, 7, 13, 14, 18, 21 | 13 | 5743 |
| C4 | 2 | 03:27:49-03:27:51Z (2 s) | 2, 9 | 5.5 | 4581 |
| C5 | 8 | 03:38:47-03:39:01Z (14 s) | 1, 4, 8, 10, 17, 20, 23, 24 | 13.5 | 3940.5 |
| C6 | 3 | 03:57:56-03:58:01Z (5 s) | 11, 16, 22 | 16 | 2797 |

Median land position does not fall monotonically across filing cohorts here: 12, 19, 13, 5.5, 13.5, 16 for C1..C6, and the Spearman rank correlation between filed rank and land position is +0.181 over n=24 (proven math, no filed ties at second resolution among the 24 beyond cohort clustering) — essentially no monotonic drain order on this wave, contra wave-60's -0.623 over n=25 (`studies/git49-verdict-wave60-cluster-b-1214.md:133-141`, 2026-12-15). The cohorts interleave across the whole train (C5 members sit at positions 1, 4, 8, 10, 17, 20, 23, 24), so this is a statement about one lander's drain inside one 59 s train fed by six filing cohorts over 4212 s — not a dispatch batch, and not seat finish times, which remain NIC without per-row READY seconds.

### Inter-batch rhythm (tier M, git clock, trains only; Feed commits are furniture)

| Edge | Value |
|---|---:|
| Start-to-start: 03:43:52Z segment (n=7) -> 04:29:44Z train (n=25) | 2752 s |
| End-to-start idle: 03:44:05Z -> 04:29:44Z | 2739 s |
| Start-to-start: 04:29:44Z train -> wave-65 start 04:43:58Z | 854 s |
| End-to-start idle: 04:30:56Z -> 04:43:58Z (Feed `e4d1030` at 04:38:49Z inside it: 473 s after the train end, 309 s before wave-65) | 782 s |
| Start-to-start: wave-65 start 04:43:58Z -> next segment start `c30206e` 04:58:55Z | 897 s |
| Idle out of wave-65: train end 04:44:57Z -> `c30206e` 04:58:55Z | 838 s |
| Next segment (n=6, 04:58:55-04:59:12Z, span 17 s) closed on the right by Feed `f513fbc` 05:08:57Z | 585 s after its end |
| Duty: wave-65 span 59 s / window [Feed `e4d1030` 04:38:49Z -> next train start 04:58:55Z = 1206 s] | 4.9% |

The ~899 s start-start rhythm of the wave-60/61/62 beats (`studies/git17-verdict-cluster-timing-wave63-1214.md:118-124`, 2026-12-15) does not run unbroken into wave-65: a single 2752 s start-start gap (03:43:52Z -> 04:29:44Z, 3.06x the 898 s wave-60 step) precedes two near-rhythm steps (854, 897 s; mean 875.5 s). Whether the long gap was missed passes or simply no READY rows landing is unscanned here — the 04:29 train and wave-65 together carry rows filed 2026-12-15T02:47Z-03:58Z (tier D), i.e. backlog filed well before the gap closed. This row itself filed 2026-12-15T04:58:57Z (tier D), 643 s after the hub batch end and 2 s after the next segment's first commit — a post-wave-65 refill, excluded from the n=24.

### Cross-wave condensation (dated comparators)

| Wave | Clock / n | Span | span/(n-1) | Source |
|---|---|---:|---:|---|
| wave-60 hub | n=25 (verified seat match) | 59 s | 2.458 s/verdict | `studies/git49-verdict-wave60-cluster-b-1214.md:94-100`, 2026-12-15 |
| wave-60 land | n=25 | 57 s | 2.375 s/commit | `studies/git49-verdict-wave60-cluster-b-1214.md:75`, 2026-12-15 |
| wave-65 land (this file) | n=24 | 59 s | **2.565 s/commit** | this file (tier M) |
| wave-65 hub batch (this file) | n=8 batch (total NIC) | 17 s | **2.429 s/verdict** | this file (tier B span, batch n) |
| wave-57 hub | n=25 | 123 s | 5.125 s/verdict | `studies/git49-verdict-wave60-cluster-b-1214.md:168`, 2026-12-15 |

Wave-65's batch condensation (2.429 s/verdict at n=8) sits 0.029 s below wave-60's full-window figure (2.458 at n=25), and its land condensation (2.565 at n=24) sits 0.190 s above wave-60's land figure (2.375 at n=25) — both inside the dated neighbourhood, neither a floor claim: the batch figure rests on 7 gaps of unknown distribution (median bound [0, 4.857] s) and a possibly selected subset of 8, so the near-equality with wave-60 is a coincidence-grade observation until a second full-window wave at n>=23 prices beside it.

## Findings

F1. **Wave-65 is two distinct event stages with the longest priced posting leg yet: land [04:43:58, 04:44:57]Z -> hub batch [04:47:57, 04:48:14]Z, leg [180,256] s.** The lower bound 180 s clears the 120 s break by 60 s, exceeds the previous maximum lower bound (152 s, wave-46) by 28 s, and is insensitive to both boundary sensitivities (180/184 s). As a global bound it holds for whichever 8 seats the batch carries; it does not price the other 16 train rows' verdicts (NIC). The stages are also event-distinct (0 commits in the hub window on any ref, measured 2026-12-15).

F2. **The hub window is a batch, not the wave's verdict cluster: n=8 priced, total hub n NIC, and the two n's must never be pooled.** The batch (17 s, 2.429 s/verdict at n=8, one cluster guaranteed since span <= 120 s) is priced on its own n; the rejected pooled figures are 0.739 s/verdict (17/23) and 8.429 s/commit (59/7). Wave-60's guard was "verify the seat lists match, then divide" (n=25 = n=25 there); wave-65 inverts it — the lists provably do not match in count (24 land seats measured vs 8 batch verdicts relayed), so each clock keeps its own denominator and the unrelayed remainder is stated, not filled.

F3. **The land cluster is one cluster across a 10-break plateau (every break 5-900 s), with four distinct sensitivity operations that must not be pooled.** Gaps are {2 s x13, 3 s x8, 4 s x1, 5 s x1}; the only forced split at break (4,5) is into 8+16 at the max gap (git14->git5, gap #8, 0-based index 7, position 0.304). Head-drop moves CV 0.300 -> 0.307 and tail-drop -> 0.289 (both inert); gap-list deletion of the max gap gives CV 0.237 while commit-drop beside it gives CV 0.482 (merged 8 s gap, span unchanged at 59 s). A rule stored from wave-57 ("expect a head pause") misfires here too — the subset sensitivity must be re-run per wave with its operation named.

F4. **No synchrony reading is possible, and the filed-cohort shape prices no drain order this wave.** Carrier evidence at this freeze is 0/24. Filed times span 4212 s in six cohorts (C1 02:47:49Z n=3 through C6 03:57:56Z n=3), compressed 71.4x into the 59 s land train; cohort median land positions run 12, 19, 13, 5.5, 13.5, 16 (non-monotonic) and the filed-rank vs land-position Spearman correlation is +0.181 (n=24) — contra wave-60's -0.623. The cluster is the lander's drain cadence over accumulated backlog, not proof the seats finished together (4212 s of filings refute dispatch synchrony in the other direction).

F5. **The ~899 s rhythm breaks once, then resumes: a 2752 s start-start gap into the 04:29:44Z train, then steps of 854 and 897 s into and out of wave-65.** The 2752 s gap is 3.06x the wave-60 step; the train after it and wave-65 carry backlog filed from 02:47Z onward, so the gap reads as a landing pause over queued rows, not as rows filed inside it. A 59 s pass inside a ~15 min rhythm (duty 4.9% on the named window) is a pass, not a stall; alarm logic keys on missed passes, never on a quiet-looking window (2026-12-15, tier M). Whether passes were missed or merely empty is unscanned (Limits).

F6. **Wave-65's identification rests on three concordant checks, any one falsifiable.** Seat-set equality (train 24 = brief zero-open 24, measured), leg plausibility (train end 180 s before the batch opens, inside the dated family albeit at its new maximum), and the scoped count (+8 since 04:47:54Z = the batch size, tier B). The scoped delta from wave-63's brief (>=2064) to this brief (>=2100) is 36, which equals neither the 04:29 train (25) nor wave-65 (24) nor their sum (49) — scoped landed is a filtered hub count whose filter is unscanned here, so it corroborates the batch size only, never the train census.

## Ranked recipe: verdict-cluster timing rule for two-stage waves with a batch hub window (wave-65 cluster-b read)

Weights: evidence strength 0.40, measurability 0.25, cost 0.20, misreading risk (5 = safest) 0.15. Scores 1-5.

| Rank | Rule | Evidence | Meas. | Cost | Risk | Weighted |
|---|---|---|---|---|---|---:|
| 1 (WINNER) | **Read a wave as two event stages — land squashes, then hub verdicts, leg bracket between — freeze-stamped, with the leg's LOWER bound as the comparable scalar, each clock condensed on its own n, and per-wave sensitivities re-run at that freeze.** Search the git log at least 4 min before the hub window, not only inside it; take the contiguous chain whose seats match the brief (primary n); price the hub window as relayed (batch n, total NIC) beside it. Deciding numbers: wave-65 land 04:43:58-04:44:57Z (n=24, 59 s) -> hub batch 04:47:57-04:48:14Z (n=8, 17 s), leg [180,256] s — lower bound 180 s clear of the 120 s break on primary, head-drop (180 s) and tail-drop (184 s) bases alike; one land cluster at every break 5-900 s (180x plateau) at this freeze. | 5 | 5 | 5 | 4 | **4.85** |
| 2 | **Span-guard both clocks separately: name each clock's n beside every condensation, and treat a hub window smaller than the land train as a batch (total NIC), never as the wave's verdict cluster.** Deciding numbers: wave-65 land 59/23 = 2.565 s/commit at n=24; hub batch 17/7 = 2.429 s/verdict at n=8 (mean gap exactly 2.429 s, median in [0, 4.857] s, max gap in [2.429, 17] s, proven math); the pooled denominators 17/23 = 0.739 and 59/7 = 8.429 are rejected. Wave-60's verified-equal-n guard (25 = 25) is the special case where the two quotes coincide. | 5 | 4 | 5 | 5 | **4.75** |
| 3 | **Name the operation in every CV sensitivity: head-drop, tail-drop, gap-list deletion and commit-drop are four different numbers.** Deciding numbers on wave-65: primary CV 0.300 (median gap 2.0 s, mean 2.565 s); head-drop 0.307, tail-drop 0.289 (both inert — no boundary commit carries this wave); gap-list deletion of the single 5 s max gap 0.237; commit-drop beside that gap 0.482 (neighbour gaps merge to 8 s, span stays 59 s). Quoting "CV without the outlier" without its operation misstates the wave by up to 0.25 in either direction. | 4 | 5 | 5 | 4 | **4.50** |
| 4 | **Check carrier-tip readability at the current freeze before any synchrony claim; report the readable count with its freeze stamp, treat zero readability as NIC for the remainder, and price the filed-cohort x land-position shape instead.** Deciding numbers: wave-65 reads 0/24 at HEAD `f513fbc` 2026-12-15T05:08:57Z (1440 s after the train end), as wave-63 read 0/37 at its freeze; filed spread 4212 s with cohort land-position medians 12, 19, 13, 5.5, 13.5, 16 and Spearman +0.181 prices "no monotonic drain order" with no tip evidence at all. | 5 | 3 | 4 | 5 | **4.30** |
| 5 (REJECTED) | **Carry a prior wave's or prior freeze's shape to the next read: wave-60's verified-equal n=25 denominators, its -0.623 drain ordering, wave-57's head pause, or wave-63's unbroken ~899 s rhythm.** Refuted on wave-65's own numbers: hub n=8 batch vs land n=24 (pooling rejected, F2); Spearman +0.181 vs -0.623 (F4); head sensitivity inert (CV +0.007, F3); one 2752 s start-start gap before two near-899 s steps (F5). Each shape must be re-priced per wave and re-stamped per freeze. | 2 | 4 | 5 | 2 | **3.10** |

Winner: rule 1, with rules 2-4 as its reporting companions (rule 1 ranks first because it is the only rule that reads both measurable stages, names the leg between them, and carries the freeze stamp wave-65's batch structure forced). Measurable check for a follow-up row: on the next wave, search `git log HEAD` from 5 min before the hub window to 1 min after (and census to the next train start), form land clusters at the 120 s rule from the contiguous tip chain, verify each clock's n separately before quoting condensation (if hub n < land n, price a batch and state total NIC), re-check the leg bracket against the unconditional envelope now spanning lowers [116,180] s and uppers [167,402] s (wave-56 low, wave-65 low-side high, wave-57 high), run the head-drop, tail-drop, gap-deletion and commit-drop sensitivities as four named operations, re-price carrier-tip readability at that freeze (expect decay; record x/n + HEAD), and re-price the filed-cohort x land-position shape; if a wave's bracket lies wholly below 116 s, if its lower bound again exceeds 180 s, if a hub batch's seats are ever relayed with a total n, or if a sensitivity operation moves CV by >0.1, re-price rules 1-3. Separately, hold the batch-vs-full question open: relayed per-row hub order for wave-65 (or the next wave) would test whether the first batch is a land-order prefix (positions 1-8, land window 04:43:58-04:44:16Z, would price a batch leg of [221, 256] s by the same endpoint arithmetic — labelled a prediction here, not a measurement).

## Limits / unscanned scope

- **Per-row hub verdict seconds are NIC.** `burst/supervisor.py:102-106` `notes_of` returns only `{by, note}` and drops the event `at`; no board export is in this clone. Median/max gap point values, max-gap position, CV and per-row hub order are unscanned for the batch; only n, span, derived cadence and conditional bounds are stated.
- **The batch's seats and the wave's total hub n are NIC.** The brief relays 8 git landings in the window; which 8 of the 24 train seats they are, their order, and whether the remaining 16 posted before or after the probe (filing 2026-12-15T04:58:57Z) are unscanned. The [180,256] s leg is therefore a global bound for the batch's 8 pairings only, and no batch condensation is quoted as the wave's full verdict condensation.
- **Per-row land<->verdict pairing is NIC.** Window offsets (+239 s start-to-start, +197 s end-to-end) are endpoint arithmetic, not per-row measurements, and are labelled as such; the follow-up prediction in the Ranked recipe (prefix leg [221,256] s) is a testable prediction, not a result.
- **Carrier tips are 0/24 readable at this freeze.** Whether the refs were pruned by the supervisor, by a fetch, or by clone-local cleanup is unscanned; the priced fact is the dated count at HEAD `f513fbc` (2026-12-15T05:08:57Z) and `--all --grep` = 1 object for all 24 rows.
- **The filed-cohort shape is one wave, descriptive.** Spearman +0.181 rests on 24 rows in six cohorts; it prices wave-65's drain order only (none monotonic). No claim is made that drain order is absent as a lander property, and no per-seat finish-time inference is drawn from it.
- **The 2752 s rhythm gap is unpriced as to cause.** No in-clone evidence prices whether the lander missed passes or had nothing READY to land between 2026-12-15T03:44:05Z and 04:29:44Z; the backlog filed times (from 02:47:49Z) are tier D and do not by themselves prove the rows were READY before the gap.
- **Sibling facets git47 (wave-65 cluster), git17 (wave-65 cluster timing) and git23 (wave-65 ordering) are absent in this clone.** All are allocations in this same fill24 cycle492 (brief, tier B); no file for any exists at HEAD `f513fbc` (measured 2026-12-15). Ordering inside the pass is not measured here; if a sibling lands with different row-set facts, this file's tier-B batch is the brief's, not the sibling's.
- **The 04:29:44Z train and the 04:58:55Z segment are rhythm-only.** Their shapes are tier M at this freeze (n=25 span 72 s; n=6 span 17 s, the latter closed on the right by Feed at 05:08:57Z after 585 s), but no hub windows for them are relayed in clone, so no legs or verdict condensations are priced through them, and no wave number is assigned to either here.
- **Scoped-landed arithmetic is a filtered count.** Scoped >=2100 (brief, tier B) minus wave-63's >=2064 is 36, matching neither intervening train; the scoped filter itself is unscanned, so the count corroborates only the +8 batch (8 new since 04:47:54Z), never a train census (F6).
- **n=24, 23 gaps, one wave, one day for the new numbers.** The land median gap (2.0 s) rests on thirteen 2 s gaps and the CV on the full gap list including one 5 s and one 4 s gap (F3); the batch condensation rests on 7 gaps of unknown distribution; the tip reading is one freeze of one cohort in one clone.
- **Conditional bounds assume the brief window is first-to-last of the batch.** Mean/median/max-gap intervals assume 04:47:57Z and 04:48:14Z are the first and last verdict times of the relayed 8. If the window is a rounded hub label instead, only the aggregate rate (0.471 verdicts/s at n=8) survives intact.
- **Cross-wave condensation mixes tiers and n.** Wave-65's hub span is tier B at batch n=8 while wave-60's is tier B at verified n=25 and several land comparators carry per-row git gaps; the 2.429 vs 2.458 near-equality is a single-pair observation, not a restored floor.
- **The `--all` census covers 04:43:58-04:48:14Z only** (plus the named rhythm neighbours). Outside that window, non-HEAD refs were not censused for wave-65; the off-train statement (3 objects) is a statement about the land+hub window and its immediate surroundings, where a boundary commit could actually move the card.
- **Tier D filing decode** carries any row-id decode error; proxy ages are upper bounds on READY age and are never labelled READY ages.
- **External lander unscanned.** The burst lander implementation is not in this repo; queue citations describe the in-repo pass only.
- **Delivery form:** this file is the only change; the pre-existing harness `opencode.json` edit was restored before measuring and is never staged.

## Sources (dated; reference date 2026-12-15)

Age classes per `tools/study_freshness_check.py` (60-day tool/data class, 2-year method class): tool rows within 60 days of 2026-12-15; method rows within 2 years; proven math flagged and excluded from the count.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | Brief of row `t_261215045857c610ce` (SL-GOAL fill24 cycle492, allocation git49 verdict-wave65-cluster-b): 24 seats emptied at probe (git2,3,5,6,11,12,13,14,15,16,17,18,20,23,24,26,30,41,44,45,46,47,49,50), 8 git landings at hub 2026-12-15T04:47:57-04:48:14Z, rest routing-out/lease-expiry, proofs PASS; probe claimed32/todo0/blocked15, doubles git1,4,7,8,9,10,19,21,27,34,40,42, zero-open = the 24 seats; blocked15 rows/14 seats cited not edited; scoped landed >=2100 (8 new since 2026-12-15T04:47:54Z); git17/git47/git23 sibling allocations | 2026-12-15 | tool (board relay) | Batch definition, hub window, n-baseline, proofs, probe mix, second-cohort framing |
| S2 | `git log --first-parent` at HEAD `f513fbcdb3783ec332d24a3f837fc1298d2e426f` (2026-12-15T05:08:57Z), measured 2026-12-15: contiguous 24-commit run 04:43:58-04:44:57Z (`68f3e75` git3 … `ba43b44` git15), seat set identical to brief 24/24, author==committer timestamp 24/24, one file per commit 24/24, row id in subject 24/24; previous commit `e4d1030` (Feed) 04:38:49Z (309 s before), next `c30206e` (git9) 04:58:55Z (838 s after); preceding trains 03:43:52Z n=7, 04:29:44Z n=25 span 72 s; following segment 04:58:55Z n=6 span 17 s closed by `f513fbc` 05:08:57Z (585 s) | 2026-12-15 | tool (git measurement) | Land cluster rows, gaps, span, CV, condensation, rhythm |
| S3 | `git log --all --since=2026-12-15T04:43:58Z --until=2026-12-15T04:48:14Z` = 27 objects (24 train squashes + `7404248` 04:44:40Z, `1e875fa` 04:45:50Z, `7b32c0e` 04:45:53Z off-train); `git rev-list --all --since=2026-12-15T04:47:57Z --until=2026-12-15T04:48:14Z --count` = 0, measured 2026-12-15 | 2026-12-15 | tool (git measurement) | No commit in the hub window on any ref; off-train census; two-stage separation |
| S4 | Carrier-tip scan at HEAD `f513fbc`, measured 2026-12-15: `rev-parse --verify` on `burst/<rowid>`, `origin/burst/<rowid>`, `refs/heads/burst/<rowid>` = 0/24 for all 24 wave-65 row ids; `--all --grep=<rowid>` = 1 object (squash) for all 24 | 2026-12-15 | tool (git measurement) | Carrier-tip readability 0/24 at this freeze |
| S5 | Row-id decodes (tier D) this run: cohort filed 2026-12-15T02:47:49Z (git23 `t_261215024749956edf`) through 2026-12-15T03:58:01Z (git20 `t_2612150358011d3f5c`); cohorts C1 n=3 02:47:49-02:47:57Z, C2 n=1 02:57:46Z, C3 n=7 03:08:38-03:08:51Z, C4 n=2 03:27:49-03:27:51Z, C5 n=8 03:38:47-03:39:01Z, C6 n=3 03:57:56-03:58:01Z; this row `t_261215045857c610ce` filed 2026-12-15T04:58:57Z | 2026-12-15 | tool (tier D) | Filed instants, filed spread 4212 s, proxy ages, cohort x land-position |
| S6 | `studies/git49-verdict-wave60-cluster-b-1214.md:14-21,27,75,90,94-100,111,123-141,168,195-201` (wave-60 second-cohort form, leg [147,263] s, hub 2.458 s/verdict at verified n=25, land CV 0.267, tips 10/25 -> 2/25 -> 0/25, Spearman -0.623, winner rule), 2026-12-15 | 2026-12-15 | method | This seat's template; break set; leg and condensation comparators; ordering precedent priced against |
| S7 | `studies/git17-verdict-cluster-timing-wave63-1214.md:31-38,86-98,110,118-124` (provisional-label checks by rhythm + seat set + scoped delta; wave-63 beats A/B/C-head; leg-lower series 152, 143, 128, 130, 128, 116, 148, 147 s; tips 0/37), 2026-12-15 | 2026-12-15 | method | Wave identification precedent; leg series ceiling; rhythm precedent |
| S8 | `studies/git39-verdict-cluster-timing-wave63b-1214.md:5,14-19` (second-cohort -b read of one event; commits-vs-seats denominator discipline; no-hub-window form), 2026-12-15 | 2026-12-15 | method | Second-cohort framing; denominator-basis discipline |
| S9 | `studies/lander-wave-batching-1210.md:100-108` (cluster = maximal run gaps <=120 s; author==committer squash caveat; committer times converted to UTC), 2026-12-11 | 2026-12-11 | method | Cluster bands, committer-time caveat |
| S10 | `superleader/ready_note.py:96-103` (READY/LANDED/FIX kinds) and `burst/supervisor.py:102-106` (`notes_of` drops event `at`), read 2026-12-15 | 2026-12-15 | tool (code) | Verdict vocabulary; why per-row hub seconds are NIC |
| S11 | `tools/study_freshness_check.py` (60-day tool / 2-year method classes; CLI; `tools/test_study_door.py` absent, `ls tools/` this run), read 2026-12-15 | 2026-12-15 | tool | Dated-source discipline, form note |

Dated tally: S1-S11 = 11 dated sources, 2026-12-11 to 2026-12-15, all inside the 60-day tool class and 2-year method class at reference date 2026-12-15. Proven math flagged and excluded from the count: medians/means of gap lists; CV = population standard deviation / mean; condensation = span/(n-1) on each clock's own n; rate = n/span; posting-leg bracket arithmetic and width identity (land span + hub span); conditional gap bounds over n-1 gaps summing to the span; the rejected pooled denominators 17/23 and 59/7; inter-batch subtraction and step means; filed-span, compression-ratio and percentage conversions; the 10-break plateau width (900/5); cohort position medians and the Spearman rank correlation over filed ranks; set-equality checks.

## CHECK

Brief CHECK: `test -f studies/git49-verdict-wave65-cluster-b-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git49-verdict-wave65-cluster-b-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git49-verdict-wave65-cluster-b-1214.md --today 2026-12-15` (expect exit 0, no STALE line).

Suite: `python3 -m pytest -q` in this worktree, measured by the checker sub-agent — pass count carried on this row's RESULT line.

Scope: this row's committed diff is only `studies/git49-verdict-wave65-cluster-b-1214.md`; the pre-existing harness `opencode.json` modification was restored before measuring and is never staged.

## FILES

studies/git49-verdict-wave65-cluster-b-1214.md (new, only changed file)

---

*Study conducted 2026-12-15, reference date 2026-12-15.*
