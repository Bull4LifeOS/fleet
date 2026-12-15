# git43 verdict-wave51-ordering 1214: verdict ordering inside the wave-51 landing batch (git train 2026-12-15T00:58:43-01:00:15Z, hub window 01:02:25-01:03:16Z, 25 rows)

Study date: 2026-12-15

Slug: `git43-verdict-wave51-ordering-1214` · Seat: git43 · This row: `t_2612150112367097f5` (SL-GOAL fill25 cycle470; allocation git43 verdict-wave51-ordering; filed 2026-12-15T01:12:36Z by row-id decode, tier D) · Scope: for the 25 rows whose seats the brief lists as emptied at probe (git9, git11, git12, git13, git14, git16, git17, git18, git19, git20, git28, git31, git33, git34, git40, git41, git42, git43, git44, git45, git46, git47, git48, git49, git50; 23 landed at hub plus git11, git28 routing-out, proofs PASS), analyze the ordering inside the wave-51 batch: what predicts a row's landed position - true READY age, filed time, seat, or dispatch cohort - and which reporting rule keeps a queue position from being read as a seat-speed verdict. Deliverable: this file only - question, method (row sets + time fields, bands), results table (n + medians/rates), ranked recipe with deciding numbers, limits/unscanned scope, >=5 dated citations.

FILES: studies/git43-verdict-wave51-ordering-1214.md (new; this file only)

Stand-down (measured 2026-12-15 before this write): `test -e studies/git43-verdict-wave51-ordering-1214.md` -> ABSENT; no file in `studies/` carried the slug `verdict-wave51-ordering` except this seat's predecessor waves (the cycle470 sibling wave-51 studies for git17/git31 cluster timing and git47/git49 verdict timing are separate allocations, cited not duplicated). The pre-existing harness `opencode.json` modification (present before this row's first edit, measured 2026-12-15) is outside this brief, is restored before commit, and is never staged.

## STUDY note (FIRST-GO, written before the first body line)

- **ASKS:** One new file answering, with dated evidence and a ranked rule: inside the wave-51 batch (25 rows; seats git9,11,12,13,14,16,17,18,19,20,28,31,33,34,40,41,42,43,44,45,46,47,48,49,50 emptied at probe, tier B; git train measured 2026-12-15T00:58:43-01:00:15Z, tier M; hub window 2026-12-15T01:02:25-01:03:16Z, tier B), what orders a row's landed position - true READY age, filed time, seat, or dispatch cohort - and how must the fleet report that order so a queue slot is never quoted as a seat verdict? Deliverable: this file only - question, method (row sets + time fields, bands), results table (n + medians/rates), ranked recipe with deciding numbers, limits/unscanned scope, >=5 dated citations.
- **BEST:** Extend, do not rebuild. The method, clock tiers and cross-wave null discipline are owned by `studies/git23-verdict-wave50-ordering-1214.md` (2026-12-15; wave-50 n=10 train 00:43:57-00:44:16Z, filed +0.111 / age-asc +0.091 / seat -0.378, hub window not relayed) and this seat's `studies/git43-verdict-wave44b-ordering-1214.md` (2026-12-15; wave-44b n=9, filed +0.111, seat -0.444 in-batch but +0.052 pooled); the wave-51 train itself is priced in `studies/git28-seat-claim-age-distribution-wave51b-1214.md` (2026-12-15; 25 commits 00:58:43-01:00:15Z, hub bracket [130,273] s, landed-23 subset). Gaps owned here: the first ordering read of wave-51 - whole-batch taus that look like a law (age-asc +0.498) decomposed into inter-cycle, intra-cycle, halves and carried-only parts, where the apparent law collapses; the hub window is relayed this wave (unlike wave-50), so a permutation-invariant bracket is computable and still leaves hub order unassigned.
- **DATA:** Measured 2026-12-15 in this worktree at HEAD `0497e03` (committer 2026-12-15): first-parent `git log f6dfc33^..a2009ec` gives 25 contiguous row-commits 00:58:43-01:00:15Z on 2026-12-15 whose seats are exactly the brief's 25 (tier M); author time == committer time 25/25 (tier M); filed times decode from row ids (tier D); hub window 01:02:25-01:03:16Z, probe mix claimed19/todo8/blocked15, doubles list, zero-open seat list and scoped landed >=1937 are tier B (this row's brief, cycle470). Per-row READY/FIX/LANDED note seconds are NIC (`burst/supervisor.py:102-106` `notes_of` drops the event `at`).
- **PLAN:** (1) stand-down above; (2) fix the batch as the 25 contiguous first-parent row-commits 00:58:43-01:00:15Z and verify seat-set match against the brief's zero-open list and isolation on both sides; (3) tabulate per-row filed (D), commit (M), proxy age, seat, fill cycle; (4) concordance of filed-asc / proxy-age-asc / seat-asc / cycle-asc against committer order, plus cohort contiguity, halves, landed-23 sensitivity, inter-cycle-only and carried-only decompositions; (5) state the hub relay bound [130,273] s and why hub order stays unassigned; (6) measure the local refill refs as the separate dispatch clock; (7) reconcile against waves 45/49/50; (8) ranked recipe by deciding numbers; (9) brief CHECK + freshness + full suite via checker sub-agent; (10) commit only this file by explicit path, harness `opencode.json` restored and never staged.
- **DONE-10/10:** (1) file exists with question, method (row sets + time fields, bands), results table (n + medians/rates), ranked recipe with deciding numbers, limits/unscanned scope; (2) >=5 dated citations, all 2026-12-14/15 inside the 60-day tool threshold at reference date 2026-12-15; (3) the committed diff is this one new study file only; (4) brief CHECK exit 0 and `python3 -m pytest -q` green with its last line recorded; (5) every number traces to a named commit sha + committer time, a row id + decode, or a dated cited source - nothing imputed.

Form note: the kit preamble names `tools/test_study_door.py` as the FIRST-GO check; that path does not exist in this clone (measured 2026-12-15: `tools/` holds `study_freshness_check.py` only), so no door pass is claimed and FIRST-GO is discharged by this embedded note, as in the landed wave-50 ordering study (2026-12-15).

## Question

For the 25 rows the brief lists as having emptied seats git9, git11, git12, git13, git14, git16, git17, git18, git19, git20, git28, git31, git33, git34, git40, git41, git42, git43, git44, git45, git46, git47, git48, git49, git50 in the wave-51 batch (zero-open at probe, tier B; probe claimed19/todo8/blocked15, scoped landed >=1937, all tier B, 2026-12-15) - what predicts a row's position inside the batch: a verdict signal (true READY age, oldest first?), filed time, seat, or dispatch cohort? A "verdict" here is the kit's own note vocabulary - READY/FIX at the gate, LANDED at the hub (`superleader/ready_note.py:96-103`, READY/LANDED parsed with branch+sha at :107,:122-128, read 2026-12-15); a git commit exists iff the row landed in git, so the git clock times landed verdicts only. Bands, fixed before results (2026-12-14/15, predecessor bands): dispatch cohort = fill cycle stamped in the landing subject (cycle454-462, 466, 467 here); age bands (fresh <20 min by proxy age, carried 20-60 min, old 1-5 h, ancient >5 h); cluster = maximal run with successive gaps <=120 s (`studies/lander-wave-batching-1210.md` rule via `studies/git17-verdict-cluster-timing-wave49-1214.md:25`, 2026-12-15).

## Method

Five clocks plus two bounds, never conflated (all UTC; tier M = measured in-clone git, tier B = brief/hub relayed, tier D = row-id decode, tier NIC = not in clone):

- **Batch definition (tier M + B):** the 25 contiguous first-parent row-commits 2026-12-15T00:58:43-01:00:15Z (`f6dfc33^..a2009ec`, at ancestor `a2009ec` of HEAD `0497e03`) whose seats are exactly the brief's 25 zero-open seats. Named wave-51 by that seat-set match plus the brief's allocation, never by train position alone. Isolation: previous first-parent commit `34dee8a` (git6, last wave-50 land) 00:44:16Z (867 s before), next first-parent commit `596ae72` (git37) 01:13:43Z (808 s after the train). The landed-23 subset (brief: 23 hub-landed plus git11, git28 routing-out) is priced as a sensitivity throughout: both git11 (`f6dfc33`, position 1) and git28 (`58b0371`, position 2) carry train commits in-clone (`studies/git28-seat-claim-age-distribution-wave51b-1214.md:29,53-56`, 2026-12-15).
- **Committer order (tier M, primary):** first-parent committer time of the 25 squashes. The only measured per-row order in-clone; used as a proxy for landed (judge) order, labelled as such. Author time == committer time 25/25, so the committer clock is the lander's squash time, not a builder clock.
- **Filed time (tier D):** row-id decode, chars 2-13 as YYMMDDHHMMSS UTC. Corroborated by the fill tags in the landing subjects (fill3-cycle454 through fill13-cycle467).
- **Proxy age (Clock P):** `filed->commit` seconds per row. An upper bound for true READY age (it contains claim+build legs), never labelled READY age itself. Inside a 92 s train whose filed span is 8744 s, proxy-age order is almost filed-descending order by construction, and inside one filing cluster (filed within seconds) proxy-age order is position order by construction - both confounds are priced below, not hidden.
- **Builder-branch tip time (Clock B):** NIC for this batch in this clone (per-row READY seconds are NIC, below); not separately measured.
- **True READY->LANDED (Clock A):** NIC for this batch - per-row READY and LANDED note seconds are not in this clone (`burst/supervisor.py:102-106` drops the event `at`, re-read 2026-12-15).
- **Order measure:** pairwise concordance inside the set (earlier-landed should carry the smaller key for filed/age/seat/cycle asc). At n=25 there are 300 pairs; tau = (conc-disc)/(conc+disc), plus adjacent-pair monotonicity, position halves, subset sensitivities, inter-cycle-only pairs, and carried-only/fresh-only splits.
- **Relay bound:** hub window 2026-12-15T01:02:25-01:03:16Z (tier B, this wave relayed - unlike wave-50). Permutation-invariant extrema: min leg = window start minus last commit = 130 s; max leg = window end minus first commit = 273 s; bracket width 143 s > train span 92 s, so no per-row hub order is assignable.
- **Dispatch clock:** filed times (D) of the local cycle470 refill branch refs, measured as the only ordering clock fully readable for the refill side of wave-51.

## Results

### Batch rows in committer order (tier M/D, measured 2026-12-15)

| Pos | Seat | Row | Filed (D) | Commit (M, UTC) | Proxy age (s) | Cycle |
|---:|---|---|---|---|---:|---:|
| 1 | git11 | t_2612150037185f5859 | 2026-12-15T00:37:18Z | 00:58:43Z `f6dfc33` | 1285 | 467 |
| 2 | git28 | t_261215002723052c7a | 2026-12-15T00:27:23Z | 00:58:47Z `58b0371` | 1884 | 466 |
| 3 | git13 | t_2612150037211745cf | 2026-12-15T00:37:21Z | 00:58:50Z `48f8ac5` | 1289 | 467 |
| 4 | git14 | t_2612150037238b1c81 | 2026-12-15T00:37:23Z | 00:58:53Z `5ec2126` | 1290 | 467 |
| 5 | git19 | t_261215003731adebea | 2026-12-15T00:37:31Z | 00:58:58Z `d6922bf` | 1287 | 467 |
| 6 | git17 | t_261215003728e7ed1c | 2026-12-15T00:37:28Z | 00:59:01Z `85cc970` | 1293 | 467 |
| 7 | git18 | t_2612150037290b1199 | 2026-12-15T00:37:29Z | 00:59:04Z `c7e7b33` | 1295 | 467 |
| 8 | git16 | t_261215003726e4f76a | 2026-12-15T00:37:26Z | 00:59:06Z `8f2214c` | 1300 | 467 |
| 9 | git20 | t_261215003732687676 | 2026-12-15T00:37:32Z | 00:59:07Z `aca5cf2` | 1295 | 467 |
| 10 | git47 | t_26121423271997031f | 2026-12-14T23:27:19Z | 00:59:09Z `745d7ce` | 5510 | 461 |
| 11 | git41 | t_2612142241469b245b | 2026-12-14T22:41:46Z | 00:59:11Z `f3b4461` | 8245 | 457 |
| 12 | git44 | t_2612150027280b9d1c | 2026-12-15T00:27:28Z | 00:59:13Z `339b88a` | 1905 | 466 |
| 13 | git43 | t_261214231248a7133f | 2026-12-14T23:12:48Z | 00:59:16Z `c869ea9` | 6388 | 460 |
| 14 | git42 | t_2612142312465fcfab | 2026-12-14T23:12:46Z | 00:59:18Z `750f24c` | 6392 | 460 |
| 15 | git45 | t_26121422540849c5fb | 2026-12-14T22:54:08Z | 00:59:20Z `0ebc5e6` | 7512 | 458 |
| 16 | git50 | t_261214231249dd17e0 | 2026-12-14T23:12:49Z | 00:59:23Z `80eb215` | 6394 | 460 |
| 17 | git46 | t_26121422414833a36f | 2026-12-14T22:41:48Z | 00:59:40Z `75501aa` | 8272 | 457 |
| 18 | git31 | t_261215003734384648 | 2026-12-15T00:37:34Z | 00:59:51Z `f742805` | 1337 | 467 |
| 19 | git48 | t_261214225409896a34 | 2026-12-14T22:54:09Z | 00:59:58Z `bbac840` | 7549 | 458 |
| 20 | git49 | t_261214232721c470ef | 2026-12-14T23:27:21Z | 01:00:01Z `1b2efb3` | 5560 | 461 |
| 21 | git12 | t_2612150037191f1c4d | 2026-12-15T00:37:19Z | 01:00:06Z `0649f6c` | 1367 | 467 |
| 22 | git9 | t_261214221150cf6670 | 2026-12-14T22:11:50Z | 01:00:08Z `4156c46` | 10098 | 454 |
| 23 | git34 | t_2612150027278d565b | 2026-12-15T00:27:27Z | 01:00:10Z `69fdced` | 1963 | 466 |
| 24 | git40 | t_261214232718df9c3b | 2026-12-14T23:27:18Z | 01:00:13Z `615dfcf` | 5575 | 461 |
| 25 | git33 | t_261214233702a798a0 | 2026-12-14T23:37:02Z | 01:00:15Z `a2009ec` | 4993 | 462 |

Batch shape (2026-12-15): a single 92 s train, 00:58:43-01:00:15Z, adjacent gaps 4,3,3,5,3,3,2,1,2,2,2,3,2,2,3,17,11,7,3,5,2,2,3,2 s (median 3.0 s, mean 3.83 s, max 17 s); one cluster at the <=120 s rule, so no straggler leg. The train is isolated by 867 s before and 808 s after.

Proxy ages (2026-12-15): median 1963 s (32.7 min), range 1285-10098 s (7.86x). Age bands: fresh <20 min 10/25 (the cycle467 rows, 1285-1367 s), carried 20-60 min 3/25 (cycle466, 1884-1963 s), old 1-5 h 12/25, ancient 0/25. Filed times span 8744 s (2026-12-14T22:11:50Z-2026-12-15T00:37:34Z, 145.7 min) against a 92 s train. The head of the train is a fresh block: positions 1-9 are eight cycle467 rows plus git28 (cycle466) at position 2; the two remaining cycle467 rows stray to positions 18 (git31) and 21 (git12, the second-earliest filed of its cohort). The oldest row (git9, 10098 s) sits at position 22; the last position is git33 (4993 s).

### Cohort blocks: 0 of 6 multi-row cohorts contiguous (2026-12-15)

| Cohort (cycle) | n | Rows | Landed positions | Median proxy age (s) | Contiguous? |
|---|---:|---|---:|---:|---|
| 454 | 1 | git9 | 22 | 10098 (point) | - |
| 457 | 2 | git41, git46 | 11, 17 | 8258.5 | no |
| 458 | 2 | git45, git48 | 15, 19 | 7530.5 | no |
| 460 | 3 | git43, git42, git50 | 13, 14, 16 | 6392 | no (span 4) |
| 461 | 3 | git47, git49, git40 | 10, 20, 24 | 5560 | no (span 15) |
| 462 | 1 | git33 | 25 | 4993 (point) | - |
| 466 | 3 | git28, git44, git34 | 2, 12, 23 | 1905 | no (span 22) |
| 467 | 10 | git11, git13, git14, git19, git17, git18, git16, git20, git31, git12 | 1, 3-9, 18, 21 | 1294 | no (span 21) |
| **All** | **25** | - | 1-25 | **1963** | **0/6 multi-row cohorts** |

Proxy ages cluster by cohort (cycle467: 1285-1367 s, spread 82 s; cycle466: 1884-1963 s, spread 79 s; cycle460: 6388-6394 s, spread 6 s; cycle457: 8245-8272 s; cycle458: 7512-7549 s; cycle461: 5510-5575 s) because each cohort was filed within seconds and all commits fall in 92 s - proxy age here is filed-cohort arithmetic, not a per-row READY signal. No multi-row cohort lands as a block; the cycle467 head block (positions 1, 3-9) is broken by git28 at position 2 and leaks two rows to positions 18 and 21.

### Concordance: does any key predict position? (2026-12-15, measured this run)

| Key (earlier-landed should...) | Set | Pairs | Conc | Disc | Tie | Tau | Adjacent |
|---|---|---:|---:|---:|---:|---:|---:|
| Filed asc | wave-51 n=25 | 300 | 111 | 189 | 0 | **-0.260** | 12/24 |
| Proxy age asc | wave-51 n=25 | 300 | 224 | 75 | 1 | **+0.498** | 14/24 |
| Seat asc | wave-51 n=25 | 300 | 196 | 104 | 0 | +0.307 | 13/24 |
| Cycle asc | wave-51 n=25 | 300 | 72 | 172 | 56 | -0.410 | - |
| Filed asc | landed-23 subset | 253 | 91 | 162 | 0 | -0.281 | 11/22 |
| Proxy age asc | landed-23 subset | 253 | 186 | 66 | 1 | +0.476 | 13/22 |
| Seat asc | landed-23 subset | 253 | 159 | 94 | 0 | +0.257 | 12/22 |

Read whole-batch, this is the first wave in the series where one key looks like a law: proxy-age-asc +0.498 (younger lands earlier) with filed-asc -0.260. The decomposition below is the deciding evidence that it is not a portable law: it is a between-cohort effect (the fresh head block) plus a within-cohort construction artifact, and it flips inside the same train.

### Decomposition: where the +0.498 lives (2026-12-15, measured this run)

| Slice | n | Filed tau | Age-asc tau | Seat tau | Reading |
|---|---:|---:|---:|---:|---|
| All inter-cycle pairs only | 25 (244 pairs) | -0.410 (72/172) | +0.410 (172/72) | +0.287 (157/87) | Younger cycles land earlier, between cohorts |
| Carried only (excl. cycle467) | 15 | -0.010 | +0.143 | -0.048 | **Null** |
| 2026-12-14 rows only (cycle<=462) | 12 | +0.152 | 0.000 | -0.121 | **Null** |
| Fresh cycle467 only | 10 | +0.422 | +0.864 (1 tie) | +0.422 | Mechanical: filed within 16 s, so age order ~= position order |
| Positions 1-13 (first half) | 13 | -0.128 | +0.662 | +0.590 | Fresh head drives the whole-batch reading |
| Positions 14-25 (second half) | 12 | +0.212 | **-0.152** | -0.273 | **Signs flip inside the same 92 s train** |
| Drop git9 (oldest, pos 22) | 24 | -0.217 | +0.476 | +0.399 | Age/seat hold; filed weakens |
| Drop git11 (youngest proxy age) | 24 | -0.261 | +0.455 | +0.254 | Stable |
| Drop both age extremes (git9+git11) | 23 | -0.217 | +0.429 | +0.344 | Stable, weaker |

Three facts decide the reading. (1) Between filing cohorts, younger lands earlier (inter-cycle age +0.410 / filed -0.410, exact mirrors) - this is the fresh head block at positions 1-9 plus the cycle466 rows at 2 and 12. (2) Within the carried rows there is no order at all (n=15: filed -0.010, age +0.143, seat -0.048; the 2026-12-14 subset reads age exactly 0.000) - so the effect is "the newest fill drained first", not "rows land in age order". (3) The fresh-only +0.864 is construction: cycle467 rows were filed inside 16 s (00:37:18-34Z), so their proxy ages (1285-1367 s) rank almost exactly by commit position itself; quoting it as an age law would be circular. The second half flips every sign (age -0.152, seat -0.273), so no whole-batch tau survives a halved re-read either. At n=25 one pair flip moves tau by 0.007 (2/300), so the whole-batch numbers are stable to single rows (drop-one range above) - instability is structural (slice), not outlier-driven.

### Sign comparison across waves (2026-12-14/15, cited)

| Batch | n | Filed tau | Proxy-age tau | Seat tau | Source |
|---|---:|---:|---:|---:|---|
| wave-44b | 9 | +0.111 | -0.667/+0.200 by half | -0.444 in-batch | `studies/git43-verdict-wave44b-ordering-1214.md` (2026-12-15) |
| wave-45 | 12 | +0.242 | -0.121 (asc) | +0.182 | `studies/git23-verdict-wave45-ordering-1214.md` (2026-12-15) |
| wave-49 | 13 | -0.308 | +0.462 (asc) | +0.077 | computed in `studies/git23-verdict-wave50-ordering-1214.md:99` (2026-12-15) |
| wave-50 | 10 | +0.111 | +0.091 (asc) | -0.378 | `studies/git23-verdict-wave50-ordering-1214.md:77-81` (2026-12-15) |
| **wave-51** | **25** | **-0.260** | **+0.498 (asc)** | **+0.307** | **this study, 2026-12-15** |

Wave-51's age-asc +0.498 is the largest whole-batch |tau| in the table - and it does not survive decomposition (carried-only +0.143, second half -0.152). Seat flips from wave-50's -0.378 to wave-51's +0.307 on adjacent trains (~870 s cadence); filed flips from +0.111 (wave-50) to -0.260 (wave-51). Every key still flips sign across waves or across halves of one wave; no portable ordering law survives. What is new at wave-51 is the shape of the null: a fresh head block (positions 1-9) over an unordered carried tail, in a drain train that emptied eight fills at once (`studies/git28-seat-claim-age-distribution-wave51b-1214.md:82`, 2026-12-15).

### Hub pairing bound (2026-12-15): window relayed, order unassigned

| Measure | Value | Tier |
|---|---|---|
| Hub window | 2026-12-15T01:02:25-01:03:16Z (51 s, 23 landed flips) | B (brief) |
| Commit train | 00:58:43-01:00:15Z (92 s span) | M (this run) |
| Permutation-invariant leg bracket | **[130, 273] s** (window-start minus last commit; window-end minus first commit) | M vs B |
| Bracket width | 143 s > train span 92 s | computed |
| Per-row hub order | **unassigned** | - |

Unlike wave-50 (no window relayed, relay NIC), wave-51 relays a window, so a same-order leg cannot be computed but permutation-invariant extrema can: every row's commit->hub leg lies in [130,273] s regardless of pairing. Because the bracket (143 s) is wider than the train (92 s), at least the middle of the train could have flipped hub-side without leaving the window - committer order must never be quoted as hub order. The bracket is wider than the family union [124,212] s (waves to 2026-12-14) only because train span plus hub window widen it (`studies/git28-seat-claim-age-distribution-wave51b-1214.md:67`, 2026-12-15).

### Refill train: the separate dispatch clock (tier D/M, measured 2026-12-15)

Ten local cycle470 branch refs exist in this clone at HEAD `0497e03` (each tip = `0497e03`, committer 2026-12-15, so no seat subject is readable from any tip):

| Refill # | Row (branch name) | Filed (D) |
|---:|---|---|
| 1 | t_26121501123376eb4d | 2026-12-15T01:12:33Z |
| 2 | t_261215011235a2ea5b | 01:12:35Z |
| 3 | t_2612150112367097f5 (**this row**, git43 per brief) | 01:12:36Z |
| 4 | t_26121501123827c595 | 01:12:38Z |
| 5 | t_261215011240ac4eee | 01:12:40Z |
| 6 | t_2612150112439dd9c1 | 01:12:43Z |
| 7 | t_26121501124449e1f2 | 01:12:44Z |
| 8 | t_261215011246411220 | 01:12:46Z |
| 9 | t_261215011247bde635 | 01:12:47Z |
| 10 | t_2612150112499fecbc | 01:12:49Z |

Filing gaps 2,1,2,2,3,1,2,1,2 s (median 2.0 s), span 16 s - the same dispatch-train shape as wave-50 (01:02:13-24Z, span 11 s; `studies/git23-verdict-wave50-ordering-1214.md:118-131`, 2026-12-15). Land->refill lags: first refill 01:12:33Z is 558 s after hub window end and 738 s after the last commit; this row (01:12:36Z) is 560 s / 741 s. Seat attribution for 9/10 of these rows is NIC in this clone (branch tips carry no seat subject); 15 of the 25 allocated refill seats have no local ref at this freeze - unscanned, not asserted absent. No seat-ascending rate can be computed for the wave-51 refill side.

## Findings

1. **The wave-51 batch is identifiable in-clone by seat-set match, and its hub window is relayed.** The 25 squashes at 00:58:43-01:00:15Z carry exactly the brief's 25 zero-open seats, author == committer 25/25, isolated by 867 s / 808 s. Hub window 01:02:25-01:03:16Z (tier B) gives a permutation-invariant leg bracket [130,273] s; the bracket is wider than the train, so hub order is unassigned even though the window exists.
2. **The whole-batch age reading (+0.498) is a fresh-head effect, not an age law.** Between cohorts, younger cycles land earlier (inter-cycle age +0.410, 172/244 pairs). Inside the carried rows the order vanishes (n=15 filed -0.010 / age +0.143 / seat -0.048; 2026-12-14 rows only: age 0.000). Inside the fresh cohort the +0.864 is mechanical (filings inside 16 s make proxy age a copy of position). The second half of the same train flips age to -0.152 and seat to +0.307's opposite (-0.273).
3. **No cohort lands as a block: 0/6 multi-row cohorts contiguous.** Cycle467 occupies positions 1, 3-9, 18, 21 (broken by git28 at 2, leaking git31 and git12 to 18 and 21); cycle466 spans positions 2-23; cycle461 spans 10-24. Cohort proxy ages cluster within 6-82 s because filings were within seconds and commits within 92 s - an age reading inside this train re-measures the filed cohort, never a per-row READY age.
4. **Subset choice does not save a law: landed-23 reads filed -0.281 / age +0.476 / seat +0.257**, near-identical to n=25 - the git11/git28 routing-out discrepancy that flips claim-age medians by ~50 min (`studies/git28-seat-claim-age-distribution-wave51b-1214.md:67`, 2026-12-15) moves no ordering tau by more than 0.05. Orderings are subset-robust and slice-fragile; report slices, not subsets.
5. **Dispatch and landed clocks are different clocks, and only one is seat-readable here.** The refill train (01:12:33-49Z, 10 branch names, span 16 s, median gap 2.0 s) is filed-readable but seat-NIC 9/10 in this clone; the landing train reads seat tau +0.307 whole-batch and -0.273 in its second half. Neither clock is a seat-speed signal; both are queue artifacts.
6. **Every key flips across waves 44b/45/49/50/51 or across halves of wave-51.** Filed: +0.242 (45), -0.308 (49), +0.111 (50), -0.260 (51). Seat: +0.182, +0.077, -0.378, +0.307. Age-asc: -0.121, +0.462, +0.091, +0.498 whole-batch but +0.143 carried-only and -0.152 second-half at wave-51. A position inside a 92 s train is queue order, not a verdict.

## Ranked recipe (first = do first; deciding numbers)

| Rank | Rule | Deciding numbers |
|---|---|---|
| 1 (WINNER) | **Name a batch by seat-set match + isolation, then report order decomposed - whole-batch tau, inter/intra-cycle split, halves, carried-only - never a single key as a law.** For a brief zero-open seat list, scan first-parent git for the contiguous train whose seats match exactly, and print the decomposition. Wave-51: train 00:58:43-01:00:15Z (M), n=25, 92 s, gaps median 3.0 s max 17 s, seats = brief's 25, isolation 867 s / 808 s; whole age +0.498 collapses to carried-only +0.143 and second-half -0.152 - the decomposition is the finding. |
| 2 | **Read a drain train as head-block + unordered tail: check whether the newest fill heads the train before quoting any age/filed tau.** | Positions 1-9 = 8x cycle467 + git28 (466); inter-cycle age +0.410 (172/244); carried-only null (filed -0.010, age +0.143, n=15); 2026-12-14-only age exactly 0.000 (n=12); 0/6 cohorts contiguous (2026-12-15). |
| 3 | **Quote hub landed order as unassigned; bound it with the permutation-invariant bracket [window-start - last commit, window-end - first commit], and never align per-row hub seconds when bracket width exceeds train span.** | Wave-51: bracket [130,273] s, width 143 s > span 92 s (2026-12-15); committer order is a labelled proxy, never hub order. |
| 4 | **Keep dispatch and landed clocks separate; stamp each row with its fill cohort and report cohort contiguity, never a position as a seat verdict.** | Refill train 01:12:33-49Z: 10 local refs, gaps 2,1,2,2,3,1,2,1,2 s, span 16 s, seat attribution NIC 9/10; landed seat tau +0.307 whole / -0.273 second half; land->refill lag 558 s from window end (2026-12-15). |
| 5 (REJECTED) | **Enforce youngest-first (or oldest-first / seat-drain), merge proxy age into READY age, or quote the fresh-cohort age tau as evidence.** | Carried-only age +0.143 and 2026-12-14-only 0.000 refute a within-tail age law; fresh-only +0.864 is mechanical (filed span 16 s); second half flips age to -0.152; true READY seconds NIC (`burst/supervisor.py:102-106`); seat flips -0.378 (wave-50) to +0.307 (wave-51) one train apart. |

Winner: rule 1. It is the only reading consistent with all slices of this train: a whole-batch reading (+0.498) that no slice reproduces (carried +0.143, fresh mechanical +0.864, halves +0.662/-0.152) is a composition artifact, and only the decomposed report shows it. Rules 2-4 are its reporting discipline.

Measurable check for the winner (DONE WHEN for its follow-up): at the next brief zero-open seat list, the lander/retro output scans first-parent git for the contiguous train whose seats match the list exactly, prints per train `n, span, gaps, median gap, cohort stamps, contiguity x/n, whole-batch taus, inter-cycle taus, carried-only taus, half taus, hub bracket or NIC, READY-age readable x/n`, flags `hub order: unassigned`, and a recomputation from git at that HEAD reproduces the committer table exactly.

## Limits / unscanned scope

- **True READY->LANDED per row is NIC for this batch.** Per-row READY/FIX/LANDED note seconds are not in this clone (`burst/supervisor.py:102-106` drops the event `at`, re-read 2026-12-15), so Clock A order and true READY-age order are untested. Filed (tier D) and proxy age (Clock P, construction-confounded) are the only per-row clocks measured.
- **Hub order inside the window is unassigned.** The 51 s hub window carries no per-row instants; the [130,273] s bracket is permutation-invariant and 143 s wide against a 92 s train. Commit order is a proxy, never quoted as hub order.
- **Git11/git28 routing-out discrepancy, stated not resolved.** The brief counts 23 hub-landed flips plus git11,28 routing-out (tier B); in-clone both carry train commits (`f6dfc33` position 1, `58b0371` position 2). Both subsets are quoted wherever they differ (n=25 vs n=23 taus differ by <=0.05); the hub classification mechanism is unscanned here (`studies/git28-seat-claim-age-distribution-wave51b-1214.md:153`, 2026-12-15).
- **Fresh-only age tau is mechanical, flagged not used.** Cycle467 filed inside 16 s, so proxy-age order inside the cohort copies commit order; the +0.864 is reported only to mark it unusable as evidence.
- **Refill train is partial and seat-NIC: 10/25 allocated visible.** Ten cycle470 branch names filed 01:12:33Z-01:12:49Z exist locally (tips all = HEAD `0497e03`, no seat subject); seat attribution is readable only for this row (git43, from the brief). The remaining allocated seats have no local ref at this freeze - unscanned, not asserted absent, late, or seat-ordered.
- **Builder-tip clock not measured.** No per-row builder tip was read for this batch; a tip whose subject carries neither the row id nor a ref in this clone would be missed; unscanned.
- **n=25 is one drain train on one morning (2026-12-15).** The claim is the decomposition (head-block + unordered tail) and the cross-wave sign flips, not any individual tau. Wave-51 drained eight fills (cycles 454-462, 466, 467) - a single-fill train could show a different head shape; unscanned.
- **Filed decode is tier D.** Ages inherit any row-id decode error; the cohort split is corroborated by the fill tags in the landing subjects themselves, but per-row decode is not independently hub-verified in-clone.
- **Sibling readings are separate allocations, cited not duplicated.** The other cycle470 wave-51 studies (git9/13/16/19/40 recovery, git14/34/42 HELP escape, git11/12 cycle time, git17/31 cluster timing, git20 pulse, git33/46/48/50 FIX paths, git41/44/45 pace, git47/49 verdict timing) measure their own clocks; this file measures ordering only. The git28 wave-51b claim-age file is the train source, cited above, not duplicated.
- **No claim, no READY, no seat score.** The clone carries no claim clock, READY second, or seat-score field (`burst/supervisor.py:102-106`), so a seat-speed versus queue-position comparison cannot be tested; rules 1-4 are reporting discipline, not a proven speed law.
- **No code changed.** This row ships one study file; the `notes_of` `at`-dropping debt is carried in ranked rule 5, not fixed here. Fleet repo only; no engine/bot code, keys or account ids.

## Sources (dated; reference date 2026-12-15)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's brief (SL-GOAL fill25 cycle470, allocation git43 verdict-wave51-ordering; row `t_2612150112367097f5`): 23 rows landed git 2026-12-15T01:02:25-01:03:16Z plus git11,28 routing-out (proofs PASS); 25 seats git9,11,12,13,14,16,17,18,19,20,28,31,33,34,40,41,42,43,44,45,46,47,48,49,50; probe claimed19/todo8/blocked15; scoped landed >=1937 (23 new since 2026-12-15T01:02:24Z) | 2026-12-15 | tool (row brief, tier B) | Batch seat list, hub window, probe |
| S2 | `git log --first-parent f6dfc33^..a2009ec` measured this run at HEAD `0497e03`: 25 contiguous row-commits 2026-12-15T00:58:43-01:00:15Z (`f6dfc33` git11 first, `a2009ec` git33 last), author==committer 25/25, isolation 867 s (`34dee8a` 00:44:16Z) / 808 s (`596ae72` 01:13:43Z) | 2026-12-15 | tool (git measurement, tier M) | All tier-M times, gaps, cohort stamps |
| S3 | Row-id decodes (tier D) this run: cohort filed 2026-12-14T22:11:50Z (git9) through 2026-12-15T00:37:34Z (git31); this row `t_2612150112367097f5` filed 2026-12-15T01:12:36Z; 10 local refill refs `burst/t_26121501123376eb4d` .. `burst/t_2612150112499fecbc` filed 01:12:33-49Z, all tips `0497e03` | 2026-12-15 | tool (git + decode) | Filed times, proxy ages, refill train |
| S4 | Concordance recomputed this run (stdlib `datetime`, pairwise brute force): n=25 filed -0.260 / age +0.498 / seat +0.307 / cycle -0.410 (300 pairs); landed-23 -0.281 / +0.476 / +0.257; inter-cycle age +0.410 (172/244); carried-only n=15 filed -0.010 / age +0.143; halves age +0.662 / -0.152; drop-one ranges | 2026-12-15 | tool (tier M computation) | All Results taus |
| S5 | `studies/git28-seat-claim-age-distribution-wave51b-1214.md` (2026-12-15; wave-51 train n=25, per-row filed/commit table :39-65, hub bracket [130,273] s :67, landed-23 subset :29, eight fills :82) | 2026-12-15 | tool (peer study) | Train identification and cross-check, hub bracket, subset discipline |
| S6 | `studies/git23-verdict-wave50-ordering-1214.md` (2026-12-15; wave-50 n=10 taus :77-81, sign table :89-100, refill train :118-131, hub NIC discipline :104-114) | 2026-12-15 | method | Predecessor method, cross-wave comparator |
| S7 | `studies/git43-verdict-wave44b-ordering-1214.md` (2026-12-15; wave-44b n=9 filed +0.111, seat -0.444 in-batch, split-half flip :61-76) and `studies/git17-verdict-cluster-timing-wave49-1214.md` (2026-12-15; wave-49 land table, leg [128,184] s, <=120 s cluster rule) | 2026-12-15 | method | Seat precedent, wave-49 comparator, cluster rule |
| S8 | `burst/supervisor.py:102-106` (`notes_of` drops event `at`), re-read this run; `superleader/ready_note.py:96-103,107,122-128` (READY/LANDED/FIX vocabulary), re-read 2026-12-15 | 2026-12-15 | tool | True READY/LANDED seconds NIC proof; verdict vocabulary |
| S9 | `tools/study_freshness_check.py` (60-day tool / 2-year method classes); `ls tools/` this run = `study_freshness_check.py` only, `tools/test_study_door.py` absent | 2026-12-15 | tool | Dated-source discipline, form note |

Dated tally: S1-S9 = 9 dated sources, all 2026-12-15 - inside the 60-day tool threshold at reference date 2026-12-15. Tau arithmetic is ordinary stdlib computation on the stated rows (proven math, flagged, not counted).

## CHECK

Brief CHECK: `test -f studies/git43-verdict-wave51-ordering-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git43-verdict-wave51-ordering-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git43-verdict-wave51-ordering-1214.md --today 2026-12-15` (expect exit 0, no STALE line).

Scope: `git status --porcelain` shows only `studies/git43-verdict-wave51-ordering-1214.md` added by this row; the harness-injected `opencode.json` edit pre-dates this row's first command, is restored before commit and never staged.

## FILES

studies/git43-verdict-wave51-ordering-1214.md (new, this file only)

## READY line

READY burst/t_2612150112367097f5 — branch above; sha and CHECK output on the board note for this row (t_2612150112367097f5).
