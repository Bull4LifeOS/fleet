# git17 verdict-cluster-timing-wave65 1214: verdict cluster timing inside the wave-65 batch (land train 2026-12-15T04:43:58-04:44:57Z, n=24, 59 s; brief hub window 2026-12-15T04:47:57-04:48:14Z, n=8, 17 s tier B; full-cohort leg NIC — n mismatch 8 != 24, conditional bracket [180,256] s only)

Study date: 2026-12-15

Slug: `git17-verdict-cluster-timing-wave65-1214` · Seat: git17 · This row: `t_26121504583873d302` (SL-GOAL fill24 cycle492; allocation git17 verdict-cluster-timing-wave65; filed 2026-12-15T04:58:38Z, tier D) · Scope: the 24 seats emptied at probe (git2, git3, git5, git6, git11, git12, git13, git14, git15, git16, git17, git18, git20, git23, git24, git26, git30, git41, git44, git45, git46, git47, git49, git50; 8 git landings at 2026-12-15T04:47:57-04:48:14Z, rest routing-out/lease-expiry, proofs PASS; probe git claimed32/todo0/blocked15, doubles git1, git4, git7, git8, git9, git10, git19, git21, git27, git34, git40, git42; scoped landed >=2100, 8 new since 2026-12-15T04:47:54Z) — how the verdicts cluster in time: one cluster or several on each clock, spans and cadence, the leg between land and hub, whether the cluster proves the seats finished together, the inter-batch rhythm, and which clocks are measurable versus NIC. Sibling wave-65 allocations in the same brief (git23 verdict-wave65-ordering, git47 verdict-wave65-cluster, git49 verdict-wave65-cluster-b) are in-flight and gap-only here, cited not duplicated. Deliverable: this file only — question, method (row sets + time fields, bands), results table (n + medians/rates), ranked recipe with deciding numbers, limits/unscanned scope, >=5 dated citations.

FILES: studies/git17-verdict-cluster-timing-wave65-1214.md (new; this file only)

Stand-down (measured 2026-12-15 before this write): target file absent; `ls studies/*wave65*` returns nothing and `git log --all --grep=wave65` returns 0 commits, so no wave-65 study has landed or been pushed in this clone. The pre-existing harness `opencode.json` modification (present before this row's first edit, measured 2026-12-15) is outside this brief, is restored before commit, and is never staged.

## STUDY note (FIRST-GO, written before the first body line)

- **ASKS:** One new file answering, with dated evidence and a ranked rule: inside the wave-65 batch (24 seats emptied at probe; 8 git landings at 2026-12-15T04:47:57-04:48:14Z, rest routing-out/lease-expiry, proofs PASS, scoped landed >=2100), how are the verdicts clustered in time — how many clusters, spans and cadence on each measurable clock, the leg between the land train and the hub window if it can be formed, cluster stability under fixed breaks, whether the cluster proves the seats finished together, the inter-batch rhythm, and which clocks are measurable versus NIC? Deliverable: this file only — question, method (row sets + time fields, bands), results table (n + medians/rates), ranked recipe with deciding numbers, limits/unscanned scope, >=5 dated citations.
- **BEST:** Extend, do not rebuild. The cluster rule (maximal run, gaps <=120 s) and the two-clocks discipline are owned by `studies/lander-wave-batching-1210.md:104-108` (2026-12-11); the two-stage read (land squashes, then hub verdicts, leg bracket between) was last priced with both stages and matching n at wave-64 (`studies/git31-verdict-cluster-timing-wave64-1214.md` on branch commit `e353a66`, 2026-12-15: land 04:29:44-04:30:56Z n=25 span 72 s -> hub 04:32:45-04:33:46Z n=25 span 61 s, leg [109,242] s). Gap owned here: wave-65's brief relays a hub window again, but at n=8 against a 24-seat emptied list whose matching land train is complete in-clone (HEAD `f513fbc`, 2026-12-15T05:08:57Z) — so the test is whether the leg can be formed at all, and whether the conditional bracket breaks the dated leg-lower-bound envelope (152, 143, 128, 130, 128, 116, 148, 147, 109 s on waves 46/47/49/51/52/56/57/60/64, all 2026-12-15). This file is gap-only against the in-flight same-fill siblings (git23 ordering, git47/git49 cluster; brief allocations, tier B); ordering is not re-measured here.
- **DATA:** Measured 2026-12-15 in this worktree at HEAD `f513fbc` (committer 2026-12-15T05:08:57Z on the Feed singleton; -05:00 stamps converted to UTC before every subtraction). Tier M: `git log --first-parent` gives a contiguous 24-commit run 2026-12-15T04:43:58-04:44:57Z (`68f3e75` git3 through `ba43b44` git15), seat set identical to the brief's 24 zero-open seats 24/24 (24 distinct seats, one row per seat), author==committer timestamp 24/24, row id in the subject 24/24, one file per commit 24/24; previous first-parent commit `e4d1030` (Feed) at 04:38:49Z (309 s before the run), next `c30206e` at 04:58:55Z (838 s after its end). `git rev-list --all` over the land window returns exactly these 24 objects; over the brief hub window 04:47:57-04:48:14Z it returns 0. Tier B: seat list, the 8-landing window, proofs PASS, probe claimed32/todo0/blocked15, doubles, blocked15 rows/14 seats cited not edited, scoped landed >=2100 (8 new since 2026-12-15T04:47:54Z) from this brief. Tier M carrier tips: `burst/<rowid>` / `origin/burst/<rowid>` present for 0/24 rows at this freeze and `--all --grep=<rowid>` returns exactly 1 object (the squash) for all 24. Tier D: row-id filing decode (chars 2-14 as YYMMDDHHMMSS UTC). Tier NIC: per-row hub seconds, the hub window's seat roster (which 8 of the 24, if any), per-row land<->verdict pairing, all 24 carrier tips, any board export (none in clone).
- **PLAN:** (1) stand-down above; (2) fix the wave-65 land set as the contiguous first-parent segment matching the brief seat set, primary n=24, head-drop n=23 as sensitivity; (3) tabulate land rows (seat, hash, row id, filed, land, proxy age); (4) burst stats + sub-batch sensitivity at fixed breaks, reported beside, never pooled; (5) price the tier-B hub window (n=8, span, condensation, conditional bounds) and decide the leg under the n-match rule; (6) carrier-tip recheck at this freeze; (7) inter-batch rhythm against wave-64 before and the 04:58:55Z train after, and close wave-63's truncated-train follow-up; (8) cross-wave condensation/leg comparison against waves 46-64 on the dated series; (9) ranked recipe with deciding numbers; (10) brief CHECK + freshness + full suite via the checker; (11) commit only this file by explicit path, restoring `opencode.json` first.
- **DONE-10/10:** file exists non-empty; brief CHECK dated-count >= 5; question / method (row sets + time fields + bands) / results table (n + medians/rates) / ranked recipe with deciding numbers / limits + unscanned scope all present with named seats and measured timestamps; `git status` shows only this study file; full suite green with pass count on the RESULT line.

Note on form: the kit preamble names `tools/test_study_door.py` as the FIRST-GO check; that path does not exist in this clone (measured 2026-12-15: `tools/` holds only `study_freshness_check.py`), so per in-tree precedent (`studies/git17-verdict-cluster-timing-wave63-1214.md:19`, 2026-12-15) the embedded STUDY note plus the brief CHECK and `tools/study_freshness_check.py` are the operative checks; no door pass is claimed.

DECIDED: primary land set is n=24 (brief zero-open set and in-clone train seat sets identical measured 2026-12-15 — the cohort identification is the seat-set match, not the slug). DECIDED: the brief window 2026-12-15T04:47:57-04:48:14Z is priced as a tier-B hub-side landing window of n=8 rows, never as git squash times — measured 2026-12-15, `git rev-list --all` over that window returns 0 objects and the tier-M land train ends 180 s before it opens. DECIDED: because hub n=8 != land n=24 and the hub seat roster is unnamed, the full-cohort posting leg is NIC as the primary quote; the bracket [180,256] s is reported only as a conditional subset bracket (valid iff the hub 8 are a subset of the land 24), never pooled with the same-n legs of waves 46-64.

## Question

For the twenty-four seats the brief lists as emptied at probe (git2, git3, git5, git6, git11, git12, git13, git14, git15, git16, git17, git18, git20, git23, git24, git26, git30, git41, git44, git45, git46, git47, git49, git50; 8 git landings at hub-side 2026-12-15T04:47:57-04:48:14Z, rest routing-out/lease-expiry, proofs PASS, scoped landed >=2100, 8 new since 2026-12-15T04:47:54Z) — how are wave-65's verdicts clustered in time: one cluster or several on each clock, how wide, how fast per item, what leg separates the land train from the hub window, does the cluster prove the seats finished together, and what rhythm separates wave-65 from the trains before and after it? A "verdict" here is the kit's own note vocabulary — READY/FIX at the gate, LANDED at the hub (`superleader/ready_note.py:84-103`, read 2026-12-15). Unlike wave-64, the two stages relay different n, so wave-65 is read as two clusters on their own clocks with the leg gated on the n-match (DECIDED above). All times UTC.

Bands, fixed before results (2026-12-15): cluster = maximal run whose successive gaps are all <=120 s (the `studies/lander-wave-batching-1210.md:104-108` rule, 2026-12-11); big cluster = n>=3; land cluster = maximal run of land-squash commits on HEAD with gaps <=120 s; verdict cluster = the tier-B hub landing window as labelled in DECIDED; posting leg = last land -> first verdict (lower bound) and first land -> last verdict (upper bound), formable as a primary quote only when hub n == land n and seat sets match, because per-row pairing is NIC; condensation = span/(n-1) seconds per item, denominator basis always named; rate = n/span; CV = population standard deviation / mean of the gap list (land clock only, where per-row times exist); inter-batch idle = previous commit end -> this batch start; sensitivity breaks fixed before results: 1, 2, 3, 4, 5, 10, 120 s (a gap strictly greater than the break splits).

## Method

Row sets and clocks, never conflated (all UTC; tier M = measured in-clone git, tier B = brief/hub relayed, tier D = row-id decode, tier NIC = not in clone):

- **Wave-65 cohort identification (tier B seats + tier M train, primary n=24):** the brief lists the 24 zero-open seats, probe claimed32/todo0/blocked15, doubles git1, git4, git7, git8, git9, git10, git19, git21, git27, git34, git40, git42, blocked15 rows/14 seats cited not edited, scoped landed >=2100 — all tier B from this row's brief (2026-12-15). The only contiguous first-parent land run in this clone whose seat set matches that list seat-for-seat is the 24-commit train 04:43:58-04:44:57Z (`68f3e75` git3 through `ba43b44` git15). That seat match is the identification evidence for the land stage; it is a land-train match, not a hub roster (Limits).
- **Wave-65 hub window (tier B, n=8):** the brief relays "8 git landings at 2026-12-15T04:47:57-04:48:14Z (…; proofs PASS)", rest routing-out/lease-expiry. Under DECIDED this window is priced as a hub-side landing window: endpoints and n=8 are tier B exact, so span (17 s), condensation (17/7 = 2.429 s/verdict) and rate are formable; per-row hub seconds and the seat roster are not relayed, so hub median gap, hub CV, max-gap position and per-row order are NIC. Measured support for the labelling: `git rev-list --all` over 04:47:57-04:48:14Z returns 0 objects (2026-12-15), while the land train ends at 04:44:57Z, 180 s before the window opens.
- **Wave-65 land set (tier M, primary n=24):** on first-parent, a contiguous 24-commit run 04:43:58-04:44:57Z (`68f3e75` git3 through `ba43b44` git15), one commit per brief seat (seat set measured identical to the brief list, 24 distinct seats, 2026-12-15), row id in the subject 24/24, author==committer timestamp 24/24, one file per commit 24/24. The previous first-parent commit (`e4d1030`, Feed) sits 309 s before the run and the next (`c30206e`, SL-PLAN round 56) 838 s after its end, so on HEAD the run is isolated by >120 s breaks on both sides. `git rev-list --all` over 04:43:58-04:44:57Z returns exactly these 24 objects: no boundary or non-HEAD commit sits inside the land window.
- **Head-drop sensitivity (tier M, n=23):** the same train minus pos-1 git3 (`68f3e75`, 04:43:58Z). Priced beside the primary, never carried from a prior wave's shape (wave-64's head-drop moved CV 0.385 -> 0.381, branch commit `e353a66`, 2026-12-15).
- **Neighbour batches (tier M):** before — the wave-64 train 04:29:44-04:30:56Z (`2a16876`..`49630dc`, n=25, hub 04:32:45-04:33:46Z, leg [109,242] s, `e353a66` 2026-12-15) and the truncated-at-its-freeze wave-63 segment 03:43:52-03:44:05Z (`4b5b490`..`535812e`, n=7, `studies/git17-verdict-cluster-timing-wave63-1214.md:86-98`, 2026-12-15); after — the 04:58:55-04:59:12Z SL-PLAN train (`c30206e` git9 through `b4799aa` git4, n=6, span 17 s) and the Feed singleton `f513fbc` at 05:08:57Z (HEAD). Used only for inter-batch rhythm; neither neighbour's hub window is claimed here.
- **Carrier-tip set (tier M, 0/24 readable):** for each of the 24 train row ids, `burst/<rowid>` and `origin/burst/<rowid>` refs are absent at HEAD `f513fbc` (2026-12-15T05:08:57Z, ~24 min after the train end), and `git log --all --grep=<rowid>` returns exactly 1 object (the squash) for all 24. No carrier tip is reachable in this clone, so tip spread over the cohort is NIC in full.
- **Filed time (tier D):** row-id decode, chars 2-14 as YYMMDDHHMMSS UTC, for the 24 train rows and for this row (`t_26121504583873d302` -> 2026-12-15T04:58:38Z). Proxy age = filed -> land seconds, an upper bound on true READY age, never labelled READY age. Used for composition only, not for a cycle-time claim (sibling allocations own those).
- **Tier NIC:** per-row hub verdict seconds and hub gap statistics beyond endpoints (`burst/supervisor.py:102-106` `notes_of` returns only `{by, note}` and drops the event `at`, re-read 2026-12-15); the hub window's 8-seat roster; per-row land<->verdict pairing; the scoped-landed filter behind >=2100; 24/24 carrier tips; any board export (none in clone); the final n of the 04:58:55Z train beyond its in-clone n=6 (its next first-parent commit is the 05:08:57Z Feed singleton, 585 s after its end, so n=6 is complete on this chain).

Derived fields: land-cluster gap = successive squash difference; span = last minus first; condensation = span/(n-1) with basis named; rate = n/span; CV = pstdev/mean (land clock only); posting leg = [last land -> first verdict, first land -> last verdict] (primary only under the n-match rule in DECIDED); bracket width = land span + hub span (identity, checked on the conditional bracket: 256-180 = 76 = 59+17 s). Bands are applied only where per-row times exist (the land clock); the hub window contributes span/condensation/rate from its relayed endpoints and n, and no gap statistics.

## Results

### Wave-65 land cluster, n=24 (tier M, measured 2026-12-15, HEAD `f513fbc`)

| Pos | Seat | Hash | Row id | Land squash (UTC) | Filed (tier D) | Proxy age filed->land (s) |
|---:|---|---|---|---|---|---:|
| 1 | git3 | `68f3e75` | `t_2612150338485e8d3f` | 2026-12-15T04:43:58Z | 2026-12-15T03:38:48Z | 3910 |
| 2 | git6 | `29031a0` | `t_2612150327518a50ba` | 2026-12-15T04:44:01Z | 2026-12-15T03:27:51Z | 4570 |
| 3 | git23 | `333dbb6` | `t_261215024749956edf` | 2026-12-15T04:44:03Z | 2026-12-15T02:47:49Z | 6974 |
| 4 | git16 | `8614985` | `t_26121503390149ad52` | 2026-12-15T04:44:05Z | 2026-12-15T03:39:01Z | 3904 |
| 5 | git47 | `0305890` | `t_261215030847b31b41` | 2026-12-15T04:44:07Z | 2026-12-15T03:08:47Z | 5720 |
| 6 | git44 | `9514807` | `t_261215030842ab1e08` | 2026-12-15T04:44:10Z | 2026-12-15T03:08:42Z | 5728 |
| 7 | git46 | `d28875a` | `t_2612150308463c6a32` | 2026-12-15T04:44:13Z | 2026-12-15T03:08:46Z | 5727 |
| 8 | git14 | `3a1f630` | `t_261215033858dfba68` | 2026-12-15T04:44:16Z | 2026-12-15T03:38:58Z | 3918 |
| 9 | git5 | `824b8dd` | `t_2612150327498fbf0d` | 2026-12-15T04:44:21Z | 2026-12-15T03:27:49Z | 4592 |
| 10 | git2 | `7e6a2b5` | `t_26121503384747d3c4` | 2026-12-15T04:44:24Z | 2026-12-15T03:38:47Z | 3937 |
| 11 | git18 | `4d25a69` | `t_261215035758d3373c` | 2026-12-15T04:44:27Z | 2026-12-15T03:57:58Z | 2789 |
| 12 | git26 | `c414a2f` | `t_26121502475283a997` | 2026-12-15T04:44:30Z | 2026-12-15T02:47:52Z | 6998 |
| 13 | git45 | `4603e5c` | `t_261215030844124889` | 2026-12-15T04:44:32Z | 2026-12-15T03:08:44Z | 5748 |
| 14 | git50 | `238da3b` | `t_2612150308515f91fc` | 2026-12-15T04:44:34Z | 2026-12-15T03:08:51Z | 5743 |
| 15 | git30 | `0ce167a` | `t_261215024757fa3e2b` | 2026-12-15T04:44:36Z | 2026-12-15T02:47:57Z | 6999 |
| 16 | git20 | `2610a9e` | `t_2612150358011d3f5c` | 2026-12-15T04:44:38Z | 2026-12-15T03:58:01Z | 2797 |
| 17 | git13 | `806bdc7` | `t_26121503385665da88` | 2026-12-15T04:44:40Z | 2026-12-15T03:38:56Z | 3944 |
| 18 | git49 | `9bc9d2f` | `t_26121503084989e397` | 2026-12-15T04:44:42Z | 2026-12-15T03:08:49Z | 5753 |
| 19 | git24 | `7cf8044` | `t_261215025746462ff2` | 2026-12-15T04:44:44Z | 2026-12-15T02:57:46Z | 6418 |
| 20 | git11 | `d67c860` | `t_26121503385379d4ae` | 2026-12-15T04:44:46Z | 2026-12-15T03:38:53Z | 3953 |
| 21 | git41 | `6c8924f` | `t_2612150308386c9d3d` | 2026-12-15T04:44:48Z | 2026-12-15T03:08:38Z | 5770 |
| 22 | git17 | `aab4168` | `t_261215035756b4514a` | 2026-12-15T04:44:51Z | 2026-12-15T03:57:56Z | 2815 |
| 23 | git12 | `e3ac96b` | `t_261215033855bd7c6c` | 2026-12-15T04:44:53Z | 2026-12-15T03:38:55Z | 3958 |
| 24 | git15 | `ba43b44` | `t_2612150339003d1a63` | 2026-12-15T04:44:57Z | 2026-12-15T03:39:00Z | 3957 |

Burst card (land, n=24): span 59 s, gaps 3, 2, 2, 2, 3, 3, 3, 5, 3, 3, 3, 2, 2, 2, 2, 2, 2, 2, 2, 2, 3, 2, 4 s, median 2.0 s, mean 2.565 s, max 5 s (the git14->git5 gap, pos 8->9, 0-based index 7/22 = 0.318), min 2 s, CV 0.300, condensation 2.565 s/commit, rate 0.407 commits/s. One cluster (<120 s). The 24 rows were filed across 4212 s (2026-12-15T02:47:49Z git23 to 2026-12-15T03:58:01Z git20; proxy ages 2789-6999 s, median 4581 s): compression 4212/59 = 71.4x into the land span — a multi-fill drain, deeper than wave-64's 4706 s filed spread at n=25 condensed 65.4x into 72 s (branch commit `e353a66`, 2026-12-15). Gap counts: 2 s x13, 3 s x8, 4 s x1, 5 s x1 (proven math over the gap list).

Filed cohorts (tier D, filed times clustered at the same <=120 s rule): n=3 at 02:47:49-02:47:57Z git23, git26, git30 (ages 6974-6999 s, median 6998 s); n=1 at 02:57:46Z git24 (6418 s); n=7 at 03:08:38-03:08:51Z git41, git44, git45, git46, git47, git49, git50 (ages 5720-5770 s, median 5743 s); n=2 at 03:27:49-03:27:51Z git5, git6 (4592, 4570 s, median 4581 s); n=8 at 03:38:47-03:39:01Z git2, git3, git11, git12, git13, git14, git15, git16 (ages 3904-3958 s, median 3940.5 s); n=3 at 03:57:56-03:58:01Z git17, git18, git20 (ages 2789-2815 s, median 2797 s). The overall proxy-age median (4581 s) is exactly the n=2 cohort's median — a cohort-mixture artefact of these six filing groups, not seat work.

### Head-drop and sub-batch sensitivities (tier M, bands fixed before results, n=24)

| Basis / break | n | Span | Condensation | Median gap | CV | Clusters |
|---|---:|---:|---:|---:|---:|---|
| Primary train | 24 | 59 s | 2.565 s/commit | 2.0 s | 0.300 | 1 at every break >=5 s |
| Head-drop (minus pos-1 git3) | 23 | 56 s | 2.545 s/commit | 2.0 s | 0.307 | 1 at every break >=5 s |
| Drop-last (minus pos-24 git15) | 23 | 55 s | 2.500 s/commit | 2.0 s | 0.289 | 1 at every break >=5 s |
| Break >4 s | 24 | — | — | — | — | 2 clusters: 8, 16 |
| Break >3 s | 24 | — | — | — | — | 3 clusters: 8, 15, 1 |
| Break >2 s | 24 | — | — | — | — | 11 clusters: 1, 4, 1, 1, 1, 1, 1, 1, 10, 2, 1 |
| Break >1 s | 24 | — | — | — | — | 24 clusters (minimum gap is 2 s) |

The head-drop and drop-last sensitivities move nothing material (span -3/-4 s, CV 0.300 -> 0.307/0.289, median unchanged) — no head pause and no tail pause carries the read. The only split the gaps force below 5 s is at break in (4, 5]: the single 5 s gap (git14 `3a1f630` 04:44:16Z -> git5 `824b8dd` 04:44:21Z) divides a head eight from a tail sixteen; the single 4 s gap sits at the tail (git12->git15, pos 23->24). The pass is **one cluster for every break band from 5 s to 900 s** (180x stability), with the median (2.0 s) exposing that more than half the gaps (13/23) sit at the 2 s floor while the mean (2.565 s) is pulled up by the eight 3 s gaps and the two tail pauses.

### Wave-65 hub window (tier B, brief-relayed, n=8)

| Field | Value | Tier |
|---|---|---|
| n (rows) | 8 | B |
| Hub window | 2026-12-15T04:47:57Z-04:48:14Z | B |
| Span | 17 s | B |
| Condensation span/(n-1) | 2.429 s/verdict | B(derived) |
| Rate | 0.471 verdicts/s | B(derived) |
| Clusters at >120 s rule | 1 cluster, n=8, span 17 s (span-guaranteed: max possible gap <= span 17 s < 120 s) | B+proven math |
| Mean gap (conditional on window = first-to-last) | 2.429 s exactly | proven math |
| Median gap (conditional bound) | in [0, 4.857] s | proven math |
| Max gap (conditional bound) | in [2.429, 17] s | proven math |
| CV, max-gap position, per-row order, seat roster | NIC | — |

The hub condensation 2.429 s/verdict sits inside the dated hub neighbourhood excluding the wave-57 outlier (waves 46/47/49/51/56/60/64: 2.500, 2.250, 2.250, 2.318, 2.591, 2.458, 2.542 s/verdict, all 2026-12-15, `studies/git39-verdict-cluster-timing-wave60b-1214.md:145-153` and branch commit `e353a66` 2026-12-15) — but it is priced on a different denominator basis (n=8 relayed) than the land train (n=24), so the two condensations are reported beside, never pooled.

### The posting leg between the two clusters (DECIDED: NIC primary, conditional bracket only)

| Basis | Land cluster | Hub cluster | Posting leg |
|---|---|---|---:|
| Primary (same-n rule, DECIDED) | 04:43:58-04:44:57Z (n=24, 59 s) | 04:47:57-04:48:14Z (n=8, 17 s) | **NIC** (n mismatch 8 != 24; hub roster unnamed) |
| Conditional subset bracket (hub 8 subset of land 24, unverified) | 04:43:58-04:44:57Z (n=24, 59 s) | 04:47:57-04:48:14Z (n=8, 17 s) | **[180, 256] s** |
| wave-64 (same-n precedent) | 04:29:44-04:30:56Z (n=25, 72 s) | 04:32:45-04:33:46Z (n=25, 61 s) | [109, 242] s |
| wave-60 (same-n precedent) | 02:58:55-02:59:52Z (n=25, 57 s) | 03:02:19-03:03:18Z (n=25, 59 s) | [147, 263] s |

The conditional lower bound 180 s exceeds every same-n leg lower bound in the dated series (152, 143, 128, 130, 128, 116, 148, 147, 109 s on waves 46/47/49/51/52/56/57/60/64) by 28 s above the series maximum; either the posting leg stretched past its envelope this wave, or the hub 8 are not a subset of this train. The data in-clone cannot separate those two reads — which is exactly why the primary quote is NIC and the bracket is labelled conditional (DECIDED).

### Carrier tips and the arrival spread (tier M, 0/24 readable)

0/24 train rows have a `burst/t_<row>` ref in this clone (for-each-ref set, 2026-12-15 at HEAD `f513fbc` 05:08:57Z, ~24 min after the train end); `git log --all --grep=<row>` hits exactly 1 commit (the squash) for all 24. Against wave-64's 0/25 at ~14 min (branch commit `e353a66`, 2026-12-15) and wave-63's 0/37, readability remains a clone-state property, so no tip spread is priced and the synchrony read rests on filed times for all 24 rows.

### Inter-batch rhythm (tier M land clock)

| Edge | End->start idle | Start->start |
|---|---:|---:|
| wave-63 segment (03:43:52-03:44:05Z) -> wave-64 start (04:29:44Z) | 2739 s | 2752 s |
| wave-64 train (04:29:44-04:30:56Z) -> wave-65 start (04:43:58Z) | 782 s | 854 s |
| wave-65 train (04:43:58-04:44:57Z) -> SL-PLAN train start (04:58:55Z) | 838 s | 897 s |

The wave-64 -> wave-65 start-start step (854 s) is 45 s below wave-63's 899 s mean (steps 898/902/897 s, `studies/git17-verdict-cluster-timing-wave63-1214.md:120-124`, 2026-12-15); the wave-65 -> next-train step (897 s) is back on that rhythm. End->start idles (782, 838 s) bracket the 826-875 s wave-63 range. The 2739 s idle before wave-64 is ~3 missing beats at the 899 s rhythm — the lander did not run a train between 03:44:05Z and 04:29:44Z on this chain. The non-row Feed commits `e4d1030` (04:38:49Z, 309 s before the wave-65 start) and `f513fbc` (05:08:57Z, HEAD) sit off-beat; they carry no row id and no hub window is relayed for them, so they are rhythm furniture only.

Follow-up closure (wave-63 study, `studies/git17-verdict-cluster-timing-wave63-1214.md:153`, 2026-12-15): its check (a) asked for beat C's final n/span on a fuller clone. On this chain the next first-parent commit after `535812e` (03:44:05Z) is `2a16876` at 04:29:44Z, 2739 s later — so the wave-63 segment is complete at n=7, span 13 s in-clone; its head stats (median 2.0 s, mean 2.167 s, CV 0.172) are its final stats, not a start transient. Its check (b) leg test remains open for wave-63 itself (hub window still NIC there); wave-65's conditional bracket is the new leg data point, and it fails the same-n envelope test as priced above.

## Findings

F1. **The wave-65 land cluster is one tight cluster; the hub cluster is one tight window; the leg between them is not formable as a primary quote.** Land: n=24, span 59 s, median gap 2.0 s, mean 2.565 s, CV 0.300, max gap 5 s — one cluster at every break >=5 s. Hub (tier B): n=8, span 17 s, condensation 2.429 s/verdict — one cluster span-guaranteed. But hub n=8 != land n=24 and the hub roster is unnamed, so the same-n leg rule that priced waves 46-64 does not fire; the conditional subset bracket is [180, 256] s, whose lower bound (180 s) breaks the dated envelope maximum (152 s) by 28 s. Quoting [180,256] s as "the wave-65 leg" without the subset condition would be a draft, not a measurement.

F2. **The n mismatch is itself the wave-65 event, and the scoped arithmetic does not close at n=24.** Brief: 8 git landings in the hub window, rest routing-out/lease-expiry; scoped landed >=2100, 8 new since 04:47:54Z (2026-12-15). Wave-64's brief (>=2089 at 04:40:01Z filing) to wave-65's >=2100 is a >=11 delta on relayed bounds — it does not equal the 24-seat train, unlike wave-63 where the delta closed exactly at 30 = 15+15 (`studies/git17-verdict-cluster-timing-wave63-1214.md:138`, 2026-12-15). Only 8 of the 24 emptied seats are relayed as git landings in the window; the other 16 seats' squashes are on main (04:43:58-04:44:57Z) but their hub-side disposition at probe is routing-out/lease-expiry per the brief. The scoped filter behind >=2100 is NIC, so no count is forced to close.

F3. **A tight train does not mean seats finished together — filed spread is 71.4x the land span.** Filed spread 4212 s (02:47:49Z git23 to 03:58:01Z git20) compressed into a 59 s land span; six filing cohorts (n=3/1/7/2/8/3) with cohort proxy-age medians 6998, 6418, 5743, 4581, 3940.5, 2797 s. The overall proxy median (4581 s) is the n=2 cohort's median verbatim — a mixture artefact. The cluster is manufactured by the lander's beat schedule, not by seat finish times. Carrier tips corroborate nothing this wave (0/24 readable).

F4. **The rhythm bent once and recovered: 854 s into wave-65, 897 s out of it.** Start-start steps: wave-63 segment -> wave-64 = 2752 s (2739 s idle, ~3 missing beats); wave-64 -> wave-65 = 854 s (45 s under the 899 s wave-63 mean); wave-65 -> SL-PLAN train = 897 s (on rhythm). End->start idles (782, 838 s) sit inside wave-63's 826-875 s range. A single 854 s step does not re-price the rhythm; it is one step, spread now 43 s over the last two steps (854, 897).

F5. **Wave-63's truncated train is now complete at n=7 — the follow-up check (a) closes, its leg check (b) does not.** Next first-parent commit after the segment end `535812e` (03:44:05Z) is 2739 s later, so final n=7, span 13 s, median 2.0 s, mean 2.167 s, CV 0.172 stand as final (tier M, 2026-12-15). No hub window for wave-63 is relayed in this clone either, so its leg remains NIC; wave-65 inherits the open leg question in conditional form.

F6. **Both clocks' condensations sit in their dated neighbourhoods — on different bases.** Land condensation 2.565 s/commit (n=24) against wave-64's 3.000 (n=25) and wave-60's 2.375 (n=25); hub condensation 2.429 s/verdict (n=8) against the 2.250-2.591 s/verdict neighbourhood of waves 46/47/49/51/56/60/64 (wave-57's 5.125 the outlier). Neither number may be quoted as the other's basis: 2.429 is an 8-row hub cadence, 2.565 a 24-commit land cadence, and the 0.136 s/commit gap between them is basis difference plus leg, not a measured acceleration.

## Ranked recipe: verdict-cluster timing rule for waves whose hub n does not match the land n

Weights: evidence strength 0.40, measurability 0.25, cost 0.20, misreading risk (5 = safest) 0.15. Scores 1-5.

| Rank | Rule | Evidence | Meas. | Cost | Risk | Weighted |
|---|---|---|---|---|---|---:|
| 1 (WINNER) | **Gate the posting leg on the n-match: price land and hub clusters on their own clocks always, but form the leg as a primary quote only when hub n == land n and the seat sets match; when n mismatches, the leg is NIC and any bracket is labelled conditional-subset.** Deciding numbers: wave-64 same-n (25=25) priced leg [109,242] s (branch commit `e353a66`, 2026-12-15); wave-65 mismatched (8 != 24, roster unnamed) — conditional bracket [180,256] s whose lower bound breaks the 109-152 s dated envelope by 28 s, so the subset condition, not the arithmetic, is what fails. | 5 | 5 | 5 | 5 | **5.00** |
| 2 | **Identify the cohort by seat-set match between the brief's zero-open list and the contiguous train, and label the hub window by disjointness (0 git objects inside it), never by the slug.** Deciding numbers: seat sets identical 24/24 (tier B x tier M, 2026-12-15); `git rev-list --all` over 04:47:57-04:48:14Z = 0 objects while over the land window = exactly the 24; train ends 180 s before the hub window opens. | 4 | 5 | 4 | 4 | **4.25** |
| 3 | **Span-guard and clock-guard the hub read: assert a hub cluster count only from the relayed span (one cluster free iff span <= 120 s; conditional bounds mean-gap S/(n-1), median in [0, 2S/(n-1)]); on the land clock the 120 s rule is priced per beat from the max gap.** Deciding numbers: hub span 17 s at n=8 guarantees one cluster with median bound [0,4.857] s; land max gap 5 s passes the 120 s rule trivially; neither transfers to the other clock. | 5 | 4 | 5 | 4 | **4.60** |
| 4 | **Never infer seat synchrony from a tight train; report filed spread and filed->land cohort medians per beat, and carrier-tip spread only on its readable subset with readable x/n stated.** Deciding numbers: filed spread 4212 s (71.4x the 59 s land span), six cohorts with medians 6998/6418/5743/4581/3940.5/2797 s, overall median 4581 s = the n=2 cohort median; tips 0/24 readable (2026-12-15). | 5 | 4 | 5 | 5 | **4.75** |
| 5 | **Report the land train's median gap beside its mean, with break sensitivities when any gap exceeds the median.** Deciding numbers: median 2.0 s vs mean 2.565 s, CV 0.300, max 5 s; splits [8,16] at >4 s (the single 5 s gap at position 0.318) and [8,15,1] at >3 s; head-drop/drop-last move CV only to 0.307/0.289. | 4 | 5 | 5 | 4 | **4.45** |
| 6 (REJECTED) | **Quote the conditional bracket [180,256] s as the wave-65 leg, or the hub condensation 2.429 s/verdict (n=8) as the 24-row cohort cadence.** Refuted: hub roster is unnamed (subset unverified), the relayed emptying causes say only 8 of 24 seats landed git in the window (rest routing-out/lease-expiry, brief 2026-12-15), and the scoped delta (>=2089 -> >=2100) does not close at n=24 — a pooled quote would average an 8-row hub window with a 24-commit train and call the mixture a leg. | 1 | 5 | 5 | 1 | **2.80** |

Winner: rule 1 (5.00), with rule 4 (4.75) as its synchrony guard. Measurable check for a follow-up row: on the next clone that relays wave-65's full hub roster (the 8 seats, or the remaining 16 hub dispositions), (a) test the subset condition directly — if the 8 are a subset of the land 24, the conditional bracket [180,256] s becomes the priced leg and its lower bound 180 s re-prices the envelope (28 s above the 152 s series maximum, 71 s above wave-64's 109 s); if they are not, the bracket is withdrawn and the leg stays NIC; (b) price the remaining 16 seats' emptying causes (routing-out vs lease-expiry timestamps) against the leg window 04:44:57-04:48:14Z; (c) test the rhythm's next start-start step (SL-PLAN train start 04:58:55Z) against 899 s — a step outside [854,897] s widens the spread past 43 s and re-prices rule 2's neighbour edge; (d) record carrier-tip readability at measurement time (here 0/24) so rule 4 knows which synchrony clock it has.

## Limits / unscanned scope

- **The wave-65 full-cohort leg is NIC under the n-match rule (DECIDED).** Hub n=8 != land n=24 (brief 2026-12-15) and the hub seat roster is unnamed in this clone; per-row hub seconds are dropped by `burst/supervisor.py:102-106` (re-read 2026-12-15) and no board export is in this clone. The conditional bracket [180,256] s is priced only under the unverified subset condition and is never a primary quote. Verdict span/condensation are priced for the n=8 window only; hub median/CV/per-row order for either n are unscanned.
- **The hub window's seat roster is unknown.** Which 8 seats landed git at 04:47:57-04:48:14Z, and which 16 seats emptied by routing-out/lease-expiry, is not relayed per-seat in-clone. The land-train seat-set match (24/24) identifies the land cohort, not the hub dispositions; F2's mismatch is stated, not resolved.
- **Scoped landed >=2100 does not close arithmetically.** The scoped filter is not in this clone; the relayed delta (>=2089 at wave-64's filing to >=2100 here, 8 new since 04:47:54Z) is tier-B bound arithmetic, not a per-row count, and it does not equal the 24-seat train. No scoped claim beyond the relayed numbers is made.
- **Carrier tips are 0/24 readable.** No `burst/t_<row>` ref for any train row at measurement (HEAD `f513fbc`, 2026-12-15T05:08:57Z); tip->land and tip->verdict legs are unscanned for all 24. Synchrony reads rest on filed times alone.
- **Filed->land lags are tier-D proxies.** Row-id decode gives filing seconds, not claim/READY times; lag medians price cohort composition and beat waiting, never seat work time. The train mixes six filing cohorts spanning 02:47-03:58Z, so lag comparisons are beat-schedule statements.
- **Land-train membership uses ancestry and consecutiveness, not time alone.** The train is fixed by row id + first-parent consecutiveness at HEAD `f513fbc`; a time-window-only read of `git log --all` would mix in off-main commits (in-flight wave-64/wave-65 study branches exist in this clone's refs but carry no wave-65 train squashes).
- **Single night, many replicates, mixed tiers.** Waves 46-65 are replicates from the night of 2026-12-14/15 mixing tier-B hub windows and tier-M land clocks, so neither the 2.25-2.59 s/verdict hub neighbourhood nor the ~899 s rhythm is a proven constant; the rhythm's last two steps (854, 897 s) are two points, not a law.
- **External lander unscanned.** The burst lander implementation is not in this repo; queue citations describe the in-repo pass only.
- **Sibling wave-65 reads unscanned.** git23 ordering and git47/git49 cluster allocations are in-flight in other worktrees (0 wave-65 commits in `--all` at measurement, 2026-12-15); their hub-train identifications, if they differ, would supersede the cohort labelling here — the timestamps and per-clock stats survive either way.
- **Delivery form:** this file is the only change; the pre-existing harness `opencode.json` edit is restored before commit and is never staged.

## Sources (dated; reference date 2026-12-15)

Age classes per `tools/study_freshness_check.py` (60-day tool/data class, 2-year method class): tool rows within 60 days of 2026-12-15; method rows within 2 years; proven math flagged and excluded from the count.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | Brief of row `t_26121504583873d302` (SL-GOAL fill24 cycle492, allocation git17 verdict-cluster-timing-wave65): 24 zero-open seats git2,3,5,6,11,12,13,14,15,16,17,18,20,23,24,26,30,41,44,45,46,47,49,50; 8 git landings at 2026-12-15T04:47:57-04:48:14Z, rest routing-out/lease-expiry, proofs PASS; probe claimed32/todo0/blocked15, doubles git1,4,7,8,9,10,19,21,27,34,40,42; scoped landed >=2100, 8 new since 2026-12-15T04:47:54Z | 2026-12-15 | tool (board relay) | Probe, zero-open 24, hub window n=8, scoped delta, n-mismatch finding |
| S2 | `git log --first-parent` on main at HEAD `f513fbc` (2026-12-15T05:08:57Z), measured 2026-12-15: wave-65 train `68f3e75` 04:43:58Z ... `ba43b44` 04:44:57Z (n=24, span 59 s, gaps 3,2,2,2,3,3,3,5,3,3,3,2,2,2,2,2,2,2,2,2,3,2,4 s); wave-64 train 04:29:44-04:30:56Z (n=25); wave-63 segment 03:43:52-03:44:05Z (n=7, next commit 04:29:44Z); SL-PLAN train 04:58:55-04:59:12Z (n=6); Feed `e4d1030` 04:38:49Z, `f513fbc` 05:08:57Z; row id in subject 24/24; author==committer 24/24; one file per commit 24/24 | 2026-12-15 | tool (git measurement) | Land train, gaps, spans, CV, rhythm steps, wave-63 completion |
| S3 | Window and carrier scans measured 2026-12-15 at HEAD `f513fbc`: `git rev-list --all` over the land window = exactly 24 objects; over the hub window 04:47:57-04:48:14Z = 0 objects; `burst/t_<row>` refs present for 0/24 train rows; `git log --all --grep=<row>` = 1 hit (the squash) for all 24; `git log --all --grep=wave65` = 0 commits | 2026-12-15 | tool (git measurement) | Hub-window labelling, tip readability 0/24, sibling stand-down |
| S4 | Row-id decodes (tier D) this run: train filed 2026-12-15T02:47:49Z (git23 `t_261215024749956edf`) to 03:58:01Z (git20 `t_2612150358011d3f5c`), six cohorts at 02:47/02:57/03:08/03:27/03:38/03:57Z; this row filed 2026-12-15T04:58:38Z | 2026-12-15 | tool (tier D) | Filed spreads, cohort medians, own refill context |
| S5 | `studies/git31-verdict-cluster-timing-wave64-1214.md` at branch commit `e353a66` (wave-64 land 72 s n=25, hub 61 s n=25, leg [109,242] s, head-drop CV 0.385->0.381, tips 0/25) and `studies/git37-verdict-cluster-timing-wave64b-1214.md` at `1b93784`, 2026-12-15 | 2026-12-15 | method | Same-n leg precedent; envelope endpoint 109 s |
| S6 | `studies/git17-verdict-cluster-timing-wave63-1214.md:14-17,86-124,138,153` (beat A/B/C stats, rhythm mean 899 s spread 5 s, scoped delta closure 30=15+15, truncated-train follow-up checks a-e) and `studies/git39-verdict-cluster-timing-wave60b-1214.md:145-153` (hub condensation series), 2026-12-15 | 2026-12-15 | method | Rhythm baseline, follow-up closure, cross-wave series |
| S7 | `studies/lander-wave-batching-1210.md:104-108` (cluster = maximal run gaps <=120 s; author==committer squash caveat), 2026-12-11 | 2026-12-11 | method | Cluster bands, committer-time caveat |
| S8 | `superleader/ready_note.py:84-103` (READY/LANDED/FIX kinds) and `burst/supervisor.py:102-106` (`notes_of` drops event `at`), read 2026-12-15 | 2026-12-15 | tool (code) | Verdict vocabulary; why per-row hub seconds are NIC |
| S9 | `tools/study_freshness_check.py` (60-day tool / 2-year method classes; `tools/test_study_door.py` absent, `ls tools/` this run), read 2026-12-15 | 2026-12-15 | tool | Dated-source discipline, form note |

Dated tally: S1-S9 = 9 dated sources, 2026-12-11 to 2026-12-15, all inside the 60-day tool class and 2-year method class at reference date 2026-12-15. Proven math flagged and excluded from the count: medians/means of gap lists; CV = population standard deviation / mean; condensation = span/(n-1); rate = n/span; start-start step arithmetic; conditional hub gap bounds (mean exactly S/(n-1), median in [0, 2S/(n-1)], max in [S/(n-1), S]); conditional leg bracket arithmetic and its width identity (180/256 s, width 76 = 59+17); filed-span, cohort-median and lag arithmetic; seat-set equality checks; break-sensitivity cluster sizes over the gap list.

## CHECK

Brief CHECK: `test -f studies/git17-verdict-cluster-timing-wave65-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git17-verdict-cluster-timing-wave65-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git17-verdict-cluster-timing-wave65-1214.md --today 2026-12-15` (expect exit 0, no STALE line).

Suite: `python3 -m pytest -q` in this worktree, measured by the checker sub-agent — pass count carried on this row's RESULT line.

Scope: this row's committed diff is only `studies/git17-verdict-cluster-timing-wave65-1214.md`; the pre-existing harness `opencode.json` modification is restored before commit and is never staged.

## FILES

studies/git17-verdict-cluster-timing-wave65-1214.md (new, only changed file)

---

*Study conducted 2026-12-15, reference date 2026-12-15.*
