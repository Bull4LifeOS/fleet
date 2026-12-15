# git23 verdict-wave65-ordering 1214: verdict ordering inside the wave-65 landing batch (24-row SL-GOAL train 2026-12-15T04:43:58-04:44:57Z tier M at main tip `ba43b44b3`; brief-relayed 8 git landings 04:47:57-04:48:14Z tier B, identities NIC; filed tau +0.116 / seat tau +0.036 whole-train but first-half filed +0.030, second-half seat -0.455, pooled night excl. wave-65 +0.063/+0.071; tips NIC 0/24)

Study date: 2026-12-15

Slug: `git23-verdict-wave65-ordering-1214` · Seat: git23 · This row: `t_261215045843324abb` (SL-GOAL fill24 cycle492; allocation git23 verdict-wave65-ordering; filed 2026-12-15T04:58:43Z by row-id decode, tier D) · Scope: for the 24 rows whose seats emptied at probe (`t_261215045843324abb` brief, tier B: seats git2, git3, git5, git6, git11, git12, git13, git14, git15, git16, git17, git18, git20, git23, git24, git26, git30, git41, git44, git45, git46, git47, git49, git50; 8 git landings at 2026-12-15T04:47:57-04:48:14Z, rest routing-out/lease-expiry, proofs PASS; probe claimed32/todo0/blocked15, scoped landed >=2100 with 8 new since 2026-12-15T04:47:54Z, tier B), analyze verdict ordering inside the wave-65 batch: what predicts a row's landed position - builder-tip arrival, true READY age, filed time, seat, or dispatch cohort/cycle - and which reporting rule keeps a queue position from being read as a seat-speed verdict. Deliverable: this file only - question, method (row sets + time fields, bands), results table (n + medians/rates), ranked recipe with deciding numbers, limits/unscanned scope, >=5 dated citations.

FILES: studies/git23-verdict-wave65-ordering-1214.md (new; this file only)

Stand-down (measured 2026-12-15 before this write): `studies/git23-verdict-wave65-ordering-1214.md` absent; no `studies/*wave65*` file exists in this clone; `git log --all --oneline --grep=wave65` and `--grep=wave-65` -> 0 lines each (measured 2026-12-15). The sibling wave-65 allocations (git17 verdict-cluster-timing-wave65, git47 verdict-wave65-cluster, git49 verdict-wave65-cluster-b; brief allocation list, 2026-12-15) are likewise not landed in this clone at this freeze: their reads are cited by allocation only, never quoted, duplicated or contradicted. The pre-existing harness `opencode.json` modification (present before this row's first edit, measured 2026-12-15: `git status --porcelain` -> ` M opencode.json`) is outside this brief, is restored before commit, and is never staged.

DECIDED: the batch is named wave-65 by seat-set match (the 24 SL-GOAL first-parent row-commits below carry exactly this brief's 24 emptied seats, one row per seat) plus the brief's allocation, never by train position or grep alone. This brief does **not** relay a full-batch aggregate hub window: it relays 8 git landings at 2026-12-15T04:47:57-04:48:14Z (tier B) with the other emptied seats exiting by routing-out/lease-expiry, and it does not name which of the 24 commits those 8 are. Per-row hub seconds are therefore NIC 24/24, hub order is unassigned, and no batch hub-leg bracket is claimed (the conditional arithmetic is printed in the hub section and labelled unclaimed). Committer order is a labelled proxy only. One untagged SL-PLAN commit (`7404248d3`, git10, 2026-12-15T04:44:40Z) sits inside the same 59 s all-commits train; it is excluded from the headline brief24 set by the SL-GOAL filter and carried as the all25 sensitivity form - the wave-64 study24 discipline inverted (`studies/git43-verdict-wave64-ordering-c-1214.md`, commit `990fb452`, 2026-12-15, read in-clone).

## STUDY note (FIRST-GO, written before the first body line)

- **ASKS:** One new file answering, with dated evidence and a ranked rule: inside the wave-65 batch (24 seats emptied at probe per brief, tier B; 8 git landings 2026-12-15T04:47:57-04:48:14Z tier B, rest routing-out/lease-expiry; probe claimed32/todo0/blocked15, scoped landed >=2100, 8 new since 2026-12-15T04:47:54Z tier B), what orders a row's landed position in git23's read - builder-tip arrival, true READY age, filed time, seat, or dispatch cohort/cycle - given that the 24 squashes are in-clone at main tip `ba43b44b3` (tier M) but no per-row hub second, no full-batch hub window and no named landing subset is relayed? And how must this read report the batch so its halves, its between/within decomposition, its pooled sign and its readable-n carry the verdict instead of a single whole-train tau? Deliverable: this file only - question, method (row sets + time fields, bands), results table (n + medians/rates), ranked recipe with deciding numbers, limits/unscanned scope, >=5 dated citations.
- **BEST:** Extend, do not rebuild. The five-clock method (hub B, filed D, committer M, proxy P, true READY age A), tau concordance and NIC discipline are owned by this seat's `studies/git23-verdict-wave58-ordering-1214.md` (2026-12-15; wave-58 n=1 reconstructible, exact leg 124 s, proxy age 2188 s, tips NIC) and `studies/git23-verdict-wave61-ordering-1214.md` lineage via `studies/git35-verdict-wave61-ordering-1214.md` (2026-12-15; wave-61 n=15, filed +0.295 / seat +0.352 whole but halves filed -0.048/+0.643, seat +0.048/+0.786, no hub window relayed, tips NIC 0/15) and the latest ordering read `studies/git43-verdict-wave64-ordering-c-1214.md` (2026-12-15; wave-64 brief25 filed +0.213, second half +0.077, cross-half seat -0.038, tips NIC 0/25, hub leg [109,242] s). Gap owned here: wave-65 is the next 24-row drain (six filed cohorts, filed spread 4212 s, inside a 59 s train) whose brief relays only an 8-row landing subset window, not a batch window - so the honest hub-leg answer is NIC/unclaimed here, unlike wave-64; and its halves flip the other way from wave-64 (first half null on filed, second half strongly negative on seat), which a whole-train tau hides.
- **DATA:** Measured 2026-12-15 in this worktree: main tip `ba43b44b33f242bb412f486836773e9cba5d0e5a` (committer 2026-12-15T04:44:57Z) ends the train; first-parent `git log` at main gives 24 contiguous SL-GOAL row-commits 04:43:58-04:44:57Z whose seat set is exactly the brief's emptied list (tier M); author time == committer time 24/24 (tier M); each commit changes exactly 1 file 24/24 (tier M); builder tips readable 0/24 (`git log --all --grep=<row>` returns the squash only and no `refs/heads/burst/t_<row>` ref exists for every row, tier M at this freeze); filed times decode from row ids (tier D); cycle/fill tags readable 24/24 from subjects (tier M). Brief-relayed (tier B, this row's brief, cycle492): 8 git landings 04:47:57-04:48:14Z with proofs PASS, rest routing-out/lease-expiry, probe claimed32/todo0/blocked15, doubles git1,4,7,8,9,10,19,21,27,34,40,42, blocked15 rows / 14 seats cited not edited (git1,2,9,10,13,14,16,19,21,24,27,34,40,42 HELP originals), scoped landed >=2100 (8 new since 04:47:54Z). Per-row READY/FIX/LANDED note seconds are NIC (`burst/supervisor.py:102-106` `notes_of` drops the event `at`, re-read 2026-12-15).
- **PLAN:** (1) stand-down above; (2) fix the batch as the 24 SL-GOAL first-parent row-commits 04:43:58-04:44:57Z at main tip and verify seat-set match against the brief, isolation under both any-commit and SL-GOAL filters; (3) tabulate per-row filed (D), commit (M), proxy age, seat, cohort; (4) check builder-tip readability per row by both ref methods; (5) concordance of filed-asc / seat-asc / proxy-age / cycle-asc vs committer order on the whole train, both halves (pos 1-12 / 13-24), drop-extremes, the all25 sensitivity (plus the untagged interleaved SL-PLAN row) and the between/within-cohort decomposition; (6) cohort contiguity; (7) pooled-night placement under the SL-GOAL filter, incl./excl. wave-65; (8) hub timing reported only as brief-relayed tier B with per-row hub order unassigned and no batch leg claimed; (9) measure the local refill branch refs; (10) recompute the census in predecessor form; (11) brief CHECK + freshness + full suite via checker sub-agent; (12) commit only this file by explicit path, harness `opencode.json` restored and never staged.
- **DONE-10/10:** (1) file exists with question, method (row sets + time fields, bands), results table (n + medians/rates), ranked recipe with deciding numbers, limits/unscanned scope; (2) >=5 dated citations, all 2026-12-11..2026-12-15 inside the 60-day tool threshold at reference date 2026-12-15; (3) `git status` shows only this one new study file (harness `opencode.json` restored, never staged); (4) brief CHECK exit 0 and `python3 -m pytest -q` green with its last line recorded; (5) every number traces to a named commit sha + committer time, a row id + decode, a brief-relayed value labelled tier B, or a dated cited source - nothing imputed.

Form note: the kit preamble names `tools/test_study_door.py` as the FIRST-GO check; that path does not exist in this clone (measured 2026-12-15: `tools/` holds `study_freshness_check.py` only), so no door pass is claimed and FIRST-GO is discharged by this embedded note, as in the landed wave-58 study (`studies/git23-verdict-wave58-ordering-1214.md:13-21`, 2026-12-15).

## Question

For the 24 rows the brief lists (seats git2, git3, git5, git6, git11, git12, git13, git14, git15, git16, git17, git18, git20, git23, git24, git26, git30, git41, git44, git45, git46, git47, git49, git50; seats emptied at probe with 8 git landings at 2026-12-15T04:47:57-04:48:14Z and the rest routing-out/lease-expiry, proofs PASS, tier B; probe claimed32/todo0/blocked15, scoped landed >=2100 tier B) - what predicts a row's position inside the batch: builder-tip arrival (the carrier commit that reached the branch before landing), a verdict signal (true READY age, oldest first?), filed time, seat, or dispatch cohort/cycle? A "verdict" here is the kit's own note vocabulary - READY/FIX at the gate, LANDED at the hub (`superleader/ready_note.py:96-103`, re-read 2026-12-15); a git commit exists iff the row LANDED, so the git clock times LANDED verdicts only. Bands, fixed before results (predecessor bands, 2026-12-14/15): age bands (fresh <20 min, carried 20-60 min, old 1-5 h, ancient >5 h); cluster = maximal run with successive gaps <=120 s; halves = landed positions 1-12 and 13-24 (66 pairs each); row-set forms = brief24 (headline, SL-GOAL filter) and all25 (brief24 plus the interleaved untagged SL-PLAN row at all-train pos17); night pool = SL-GOAL-study first-parent trains starting at or after 2026-12-15T00:00Z at the same main tip and filter.

## Method

Five clocks plus bounds, never conflated (all UTC; tier M = measured in-clone git, tier B = brief/hub relayed, tier D = row-id decode, tier NIC = not in clone):

- **Batch definition (tier M + B):** the 24 contiguous SL-GOAL first-parent row-commits 2026-12-15T04:43:58-04:44:57Z at main tip `ba43b44b3` (measured 2026-12-15) whose seat set is exactly the brief's emptied list (one row per seat, 24 distinct seats). Isolation under the SL-GOAL filter: previous SL-GOAL row-commit is `49630dc54` (git37, wave-64 train tail) at 04:30:56Z (782 s before the train); next SL-GOAL row-commit is `1f0e1a63c` (git10) at 04:58:57Z (840 s after the train end, readable at `--all` refs in this clone). Isolation under any-commit: previous commit `d5893e170` (SL-PLAN round 56) at 04:43:23Z (35 s before); next commit `1e875fafb` (SL-GOAL non-study row) at 04:45:50Z (53 s after). Both isolations are quoted; neither is silently chosen. One non-SL-GOAL commit (`7404248d3`, git10 SL-PLAN round 56, 04:44:40Z) interleaves inside the all-commits train at the same second as brief pos17 (git13); it is the all25 sensitivity row, never in the headline set.
- **Committer order (tier M, primary):** first-parent committer time of the 24 squashes. The only measured per-row landed order in-clone; used as a proxy for landed (judge) order, labelled as such (the git2 discipline, `tests/test_git2_batch_landed_order_1214.py:128-134`, 2026-12-14, via `studies/git38-verdict-wave61-ordering-b-1214.md:32`, 2026-12-15). Author time == committer time 24/24, so the committer clock is the lander's squash time, not a builder clock. Each commit changes exactly 1 file (24/24, tier M).
- **Builder-branch tip time (Clock B):** committer time of the final non-squash branch-tip commit naming the row. Readable **0/24** for wave-65 at this freeze (measured 2026-12-15) by both methods: `git log --all --grep=<row>` returns the squash only for every row and no `refs/heads/burst/t_<row>` ref exists for any of the 24. Tip tau is therefore NIC for this batch - printed as NIC, never filled in from predecessors.
- **Filed time (tier D):** row-id decode, chars 2-13 as YYMMDDHHMMSS UTC (`tests/test_fill23_claim_to_land_1210.py:147-149`, 2026-12-11, via `studies/git38-verdict-wave61-ordering-b-1214.md:34`, 2026-12-15).
- **Proxy age (Clock P):** `filed->commit` seconds per row. An upper bound for true READY age (it contains claim+build+tip legs), never labelled READY age itself. Construction-confounded inside a tight train: age = commit - filed (wave-55/wave-57 mechanism, via `studies/git38-verdict-wave61-ordering-b-1214.md:35`, 2026-12-15).
- **True READY->LANDED (Clock A):** NIC for this batch - per-row READY and LANDED note seconds are not in this clone (`burst/supervisor.py:102-106` drops the event `at`, re-read 2026-12-15).
- **Hub timing (tier B relayed, partial):** aggregate relay only - 8 git landings at 2026-12-15T04:47:57-04:48:14Z (17 s span), proofs PASS, the rest of the 24 seats routing-out/lease-expiry (brief, 2026-12-15). The 8 identities are not named, so no permutation-invariant batch leg is computable and none is claimed; per-row hub seconds are NIC 24/24 and hub order is unassigned 24/24. The conditional arithmetic (if those 8 are a subset of this train and the window is their hub window: [04:47:57-04:44:57, 04:48:14-04:43:58] = [180, 256] s) is printed in the hub section labelled unclaimed - it asserts no alignment.
- **Cycle/fill keys (tier M):** parsed from the `[fillN-cycleCCC]` subject tag; readable 24/24. Six cohorts (fill7-cycle479, fill1-cycle480, fill25-cycle481, fill15-cycle483, fill10-cycle484, fill6-cycle486). Cycle asc is **not** the reverse of fill asc on this tag set (cycle479 carries fill7 while cycle481 carries fill25), so the two taus differ and are printed separately.
- **Order measure:** pairwise concordance inside the set (earlier-landed should carry the smaller key for asc keys, the larger for proxy-age desc) - tau = (conc-disc)/(conc+disc), ties excluded from the denominator (`tests/test_git2_batch_landed_order_1214.py:349`, 2026-12-14, via `studies/git38-verdict-wave61-ordering-b-1214.md:39`, 2026-12-15). At n=24 there are 276 pairs; halves carry 66 pairs each. Adjacent-pair monotonicity, both halves, drop-extremes sensitivity, the all25 sensitivity, the between/within-cohort decomposition and the pooled-night placement accompany every whole-train tau.
- **Dispatch clock:** filed times (D) of the cycle492 refill branch refs visible in this clone (this row filed 04:58:43Z), measured as the only ordering clock fully readable for the refill side of wave-65. Seat attribution is brief-readable only for this row (git23); the other refill seats are in other worktrees and are unscanned here.

## Results

### Batch rows in committer order (tier M/D, measured 2026-12-15, main tip `ba43b44b3`)

| Pos | Seat | Row | Filed (D) | Commit (M, UTC) | Proxy age (s) | Cohort / slug |
|---:|---|---|---|---|---:|---|
| 1 | git3 | t_2612150338485e8d3f | 2026-12-15T03:38:48Z | 04:43:58Z `68f3e759f` | 3910 | fill10-cycle484 / seat-wave62-pace |
| 2 | git6 | t_2612150327518a50ba | 03:27:51Z | 04:44:01Z `29031a06a` | 4570 | fill15-cycle483 / claimed-to-land-cycle-time-wave61b |
| 3 | git23 | t_261215024749956edf | 02:47:49Z | 04:44:03Z `333dbb612` | 6974 | fill7-cycle479 / verdict-wave58-ordering (**this seat's earlier row**) |
| 4 | git16 | t_26121503390149ad52 | 03:39:01Z | 04:44:05Z `861498539` | 3904 | fill10-cycle484 / blocked-seat-recovery-wave62b |
| 5 | git47 | t_261215030847b31b41 | 03:08:47Z | 04:44:07Z `0305890a0` | 5720 | fill25-cycle481 / verdict-wave60-cluster |
| 6 | git44 | t_261215030842ab1e08 | 03:08:42Z | 04:44:10Z `9514807eb` | 5728 | fill25-cycle481 / seat-wave60b-pace |
| 7 | git46 | t_2612150308463c6a32 | 03:08:46Z | 04:44:13Z `d28875a09` | 5727 | fill25-cycle481 / fix-to-landed-wave60b |
| 8 | git14 | t_261215033858dfba68 | 03:38:58Z | 04:44:16Z `3a1f63015` | 3918 | fill10-cycle484 / help-escape-resolution-rate-wave62b |
| 9 | git5 | t_2612150327498fbf0d | 03:27:49Z | 04:44:21Z `824b8ddca` | 4592 | fill15-cycle483 / claimed-to-land-cycle-time-wave61 |
| 10 | git2 | t_26121503384747d3c4 | 03:38:47Z | 04:44:24Z `7e6a2b5f0` | 3937 | fill10-cycle484 / refill-claim-latency-wave62 |
| 11 | git18 | t_261215035758d3373c | 03:57:58Z | 04:44:27Z `4d25a69ff` | 2789 | fill6-cycle486 / seat-claim-age-distribution-wave63 |
| 12 | git26 | t_26121502475283a997 | 02:47:52Z | 04:44:30Z `c414a2f34` | 6998 | fill7-cycle479 / squash-share-wave58 |
| 13 | git45 | t_261215030844124889 | 03:08:44Z | 04:44:32Z `4603e5c23` | 5748 | fill25-cycle481 / seat-wave60c-pace |
| 14 | git50 | t_2612150308515f91fc | 03:08:51Z | 04:44:34Z `238da3b45` | 5743 | fill25-cycle481 / fix-to-landed-wave60c |
| 15 | git30 | t_261215024757fa3e2b | 02:47:57Z | 04:44:36Z `0ce167a88` | 6999 | fill7-cycle479 / fix-landed-recovery-wave58 |
| 16 | git20 | t_2612150358011d3f5c | 03:58:01Z | 04:44:38Z `2610a9e3e` | 2797 | fill6-cycle486 / pulse-release-outcomes-wave63 |
| 17 | git13 | t_26121503385665da88 | 03:38:56Z | 04:44:40Z `806bdc7af` | 3944 | fill10-cycle484 / blocked-seat-recovery-wave62 |
| 18 | git49 | t_26121503084989e397 | 03:08:49Z | 04:44:42Z `9bc9d2ffe` | 5753 | fill25-cycle481 / verdict-wave60-cluster-b |
| 19 | git24 | t_261215025746462ff2 | 02:57:46Z | 04:44:44Z `7cf80441e` | 6418 | fill1-cycle480 / ready-to-land-speed-wave59 |
| 20 | git11 | t_26121503385379d4ae | 03:38:53Z | 04:44:46Z `d67c86008` | 3953 | fill10-cycle484 / claimed-to-land-cycle-time-wave62 |
| 21 | git41 | t_2612150308386c9d3d | 03:08:38Z | 04:44:48Z `6c8924f30` | 5770 | fill25-cycle481 / seat-wave60-pace |
| 22 | git17 | t_261215035756b4514a | 03:57:56Z | 04:44:51Z `aab416869` | 2815 | fill6-cycle486 / verdict-cluster-timing-wave63 |
| 23 | git12 | t_261215033855bd7c6c | 03:38:55Z | 04:44:53Z `e3ac96b83` | 3958 | fill10-cycle484 / claimed-to-land-cycle-time-wave62b |
| 24 | git15 | t_2612150339003d1a63 | 03:39:00Z | 04:44:57Z `ba43b44b3` | 3957 | fill10-cycle484 / seat-claim-age-distribution-wave62 |

All25 sensitivity row (excluded from headline): pos17 of the all-commits train, git10 `t_261215043858723628` (filed 2026-12-15T04:38:58Z tier D, commit 04:44:40Z `7404248d3`, proxy age 342 s, untagged SL-PLAN round 56) - the same second as brief pos17 git13.

Batch shape (2026-12-15): a single 59 s train (brief24), 04:43:58-04:44:57Z, adjacent gaps in brief24 order read 3,2,2,2,3,3,3,5,3,3,3,2,2,2,2,2,2,2,2,2,3,2,4 (eight 3 s, thirteen 2 s, one 5 s, one 4 s) - median 2.0 s, mean 2.57 s, condensation 59/23 = 2.57 s/commit; one cluster at the <=120 s rule (max gap 5 s), so no straggler leg. This is a **backlog drain, not a single dispatch wave**: six filed generations (cycles 479, 480, 481, 483, 484, 486) land interleaved in one 59 s train, 13 min after the previous SL-GOAL train (782 s).

Proxy ages (2026-12-15): median 4581 s (76.4 min), mean 4859.25 s, range 2789-6999 s. Age bands: old 1-5 h **21/24**, carried 20-60 min **3/24** (all cycle486), fresh 0/24, ancient 0/24. Filed times span 4212 s (2026-12-15T02:47:49Z git23 to 03:58:01Z git20) against a 59 s train. The youngest proxy age is git18 (pos11, 2789 s); the oldest is git30 (pos15, 6999 s).

### Builder tips: readable 0/24 at this freeze - the FIFO clock is NIC (2026-12-15)

| Measure | Value (n=24) |
|---|---|
| Tip-asc tau vs committer order | **NIC (0/24 readable; `git log --all --grep=<row>` returns the squash only and no `burst/t_<row>` ref exists for every row)** |
| Tip span / filed->tip / tip->commit | NIC 24/24 |

Tip readings in this series are clone-state properties, not wave properties: wave-61 read 0/15 at ~30 min (`studies/git38-verdict-wave61-ordering-b-1214.md:75`, 2026-12-15), wave-64 read 0/25 at ~14 min (`studies/git43-verdict-wave64-ordering-c-1214.md`, 2026-12-15), and wave-65 reads 0/24 at this freeze - the fourth consecutive NIC read in the latest lineage. The in-repo stored-order mechanism still stands - enqueue appends (`superleader/landing_queue.py:376`, re-read 2026-12-15) and dequeue is `pop(0)` FIFO (`superleader/landing_queue.py:480`, re-read 2026-12-15) - but with readable-n = 0 this batch adds **no** tip evidence for or against FIFO, and any wave-65 tip claim would be imputation.

### Concordance: whole-train keys are near-null; the halves disagree on every key (2026-12-15)

| Key (earlier-landed should...) | Set | Pairs | Conc | Disc | Tie | Tau | Adjacent |
|---|---|---:|---:|---:|---:|---:|---:|
| Filed asc | wave-65 brief24 | 276 | 154 | 122 | 0 | +0.116 | 11/23 |
| Seat asc | wave-65 brief24 | 276 | 143 | 133 | 0 | +0.036 | 11/23 |
| Proxy age desc (oldest first) | wave-65 brief24 | 276 | 129 | 147 | 0 | -0.065 | 11/23 |
| Proxy age asc | wave-65 brief24 | 276 | 147 | 129 | 0 | +0.065 | 12/23 |
| Cycle asc | wave-65 brief24 | 276 | 125 | 95 | 56 | +0.136 | 8/19 non-tie |
| Fill asc | wave-65 brief24 | 276 | 92 | 128 | 56 | -0.164 | 11/19 non-tie |
| Filed asc, first half (pos 1-12) | n=12 | 66 | 34 | 32 | 0 | +0.030 | 5/11 |
| Filed asc, second half (pos 13-24) | n=12 | 66 | 41 | 25 | 0 | +0.242 | 5/11 |
| Seat asc, first half | n=12 | 66 | 35 | 31 | 0 | +0.061 | 6/11 |
| Seat asc, second half | n=12 | 66 | 18 | 48 | 0 | -0.455 | 4/11 |
| Proxy age desc, first half | n=12 | 66 | 32 | 34 | 0 | -0.030 | 5/11 |
| Proxy age desc, second half | n=12 | 66 | 37 | 29 | 0 | +0.121 | 5/11 |
| Filed asc, all25 (incl. untagged git10) | n=25 | 300 | 170 | 130 | 0 | +0.133 | 12/24 |
| Seat asc, all25 | n=25 | 300 | 155 | 145 | 0 | +0.033 | 12/24 |
| Proxy age desc, all25 | n=25 | 300 | 145 | 155 | 0 | -0.033 | 12/24 |
| Builder tip asc | wave-65 | - | - | - | - | NIC (0/24) | NIC |

Three structural facts decide this table:

1. **No whole-train key survives its own halves.** Filed reads +0.030 (34/32, two pairs from zero) in positions 1-12 and +0.242 (41/25) in positions 13-24; seat reads +0.061 (35/31) against **-0.455** (18/48) - the second half lands in strongly *descending* seat order while the whole train (+0.036, 143/133) and the cross-half reading (+0.250, 90/54) are positive, because the late seats git41/git49/git50/git45 sit in the second half while git44/git46/git47 sit in the first. Proxy-age desc flips too (-0.030 / +0.121). A law fitted to the whole train would mispredict 48/66 of the second half's seat pairs. Which half is null flips against wave-61 (first half null there, `studies/git38-verdict-wave61-ordering-b-1214.md:99`, 2026-12-15) and against wave-64 (second half null there): no half is privileged either.
2. **Proxy age is a cohort label here, in its purest form in the series.** The six cohort proxy-age ranges are pairwise disjoint (cycle486 2789-2815 s; cycle484 3904-3958 s; cycle483 4570-4592 s; cycle481 5720-5770 s; cycle480 6418 s; cycle479 6974-6999 s) because the cohorts were filed in disjoint sprays 2-14 s wide, 4212 s end to end, and all commits fall in 59 s. Proxy-age ordering therefore re-measures cohort membership, never a per-row READY signal, and proxy-age desc (-0.065 whole; -0.030/+0.121 halves) is cohort interleaving noise. True READY age is NIC (`burst/supervisor.py:102-106`).
3. **Within every multi-row cohort, filed order is seat order - but that key is null inside cohorts here.** Each cohort was dispatched in ascending seat order (cycle484 filed seats git2,3,11,12,13,14,15,16; cycle481 git41,44,45,46,47,49,50; cycle479 git23,26,30; cycle483 git5,6; cycle486 git17,18,20 - all strictly ascending in filed time, tier D/M 2026-12-15). Filed-asc and seat-asc are therefore the *same key* inside cohorts (pooled-within conc/disc identical, 29/27, below), and their global filed-vs-seat concordance is **-0.080** (127/149) - negative here, against +0.313 at wave-64 - so quoting filed and seat as two independent confirmations double-counts one dispatch order whose sign itself flips between waves.

Sensitivity (2026-12-15): drop the oldest git30 (pos15, age 6999 s) -> filed +0.130 (143/110), seat +0.043 (132/121), age-desc -0.051 (120/133). Drop the youngest git18 (pos11, age 2789 s) -> filed +0.130 (143/110), seat +0.020 (129/124), age-desc -0.059 (119/134). Drop both extremes -> filed +0.143 (132/99), seat +0.030 (119/112), age-desc -0.048 (110/121). Filed/seat signs survive drops but stay near-null on every cut, and no drop removes the second-half seat flip (-0.455 on 66 pairs). Drop-stable is not law-stable (the wave-57 lesson, via `studies/git38-verdict-wave61-ordering-b-1214.md:103`, 2026-12-15). The all25 form (adding the untagged git10 row, age 342 s at all-pos17) moves filed +0.116 -> +0.133, seat +0.036 -> +0.033, age-desc -0.065 -> -0.033: the set definition moves the answer less than the halves do.

### Set sensitivity and cohort decomposition: brief24 vs all25, between vs within (2026-12-15)

| Decomposition | Pairs | Filed asc conc/disc | Filed tau | Seat tau | Proxy-asc tau |
|---|---:|---|---|---|---|
| Brief24 whole | 276 | 154/122 | +0.116 | +0.036 | +0.065 |
| All25 whole (incl. untagged git10) | 300 | 170/130 | +0.133 | +0.033 | +0.033 |
| Brief24 between-cohort | 220 | 125/95 | +0.136 | +0.036 | -0.136 |
| Brief24 pooled-within-cohort | 56 | 29/27 | +0.036 | +0.036 | +0.857 (52/4) |

Within-cohort pooled filed/seat (+0.036, 29/27) is itself a mix: cycle479 reads 3/0 (+1.000, 3 pairs), cycle484 15/13 (+0.071, 28 pairs), cycle481 10/11 (-0.048, 21 pairs), cycle486 1/2 (-0.333, 3 pairs), cycle483 0/1 (-1.000, 1 pair) - all on filed and seat alike, because the two keys coincide inside cohorts. Within-cohort proxy-asc (+0.857, 52/4) is mechanical: within a cohort filed inside 2-14 s, proxy age = commit - filed is commit order minus seconds-scale jitter, so it re-measures landed position itself. Between-cohort proxy-asc is the negated filed between-cohort reading by construction inside a 59 s train (proxy ~= const - filed at cohort level).

### Cohort blocks: 0/5 multi-row cohorts contiguous (2026-12-15)

| Cohort (fill tag in subject) | n | Rows | Landed positions (brief24) | Filed span (s) | Median proxy age (s) | Contiguous? |
|---|---:|---|---|---:|---:|---|
| fill10-cycle484 | 8 | git3, git16, git14, git2, git13, git11, git12, git15 | 1, 4, 8, 10, 17, 20, 23, 24 | 14 | 3940.5 | no (span 24) |
| fill15-cycle483 | 2 | git6, git5 | 2, 9 | 2 | 4581 | no |
| fill7-cycle479 | 3 | git23, git26, git30 | 3, 12, 15 | 8 | 6998 | no |
| fill25-cycle481 | 7 | git47, git44, git46, git45, git50, git49, git41 | 5, 6, 7, 13, 14, 18, 21 | 13 | 5743 | no |
| fill6-cycle486 | 3 | git18, git20, git17 | 11, 16, 22 | 5 | 2797 | no |
| fill1-cycle480 | 1 | git24 | 19 | 0 | 6418 | trivially (n=1) |
| **All** | **24** | - | 1-24 | **4212** | **4581** | **0/5 multi-row cohorts** |

The landed sequence interleaves the six generations from the head: 484, 483, 479, 484, 481 x3, 484, 483, 484, 486, 479, 481 x2, 479, 486, 484, 481, 480, 484, 481, 486, 484 x2. No cohort lands as a block. Proxy ages cluster by filed cohort with disjoint ranges (above) - proxy age inside this train re-measures the filed cohort, never a per-row READY signal (the wave-50/wave-52b construction confound, via `studies/git38-verdict-wave61-ordering-b-1214.md:113`, 2026-12-15). Brief-stated (tier B): one train seat (git24, pos19) appears in this brief's blocked15 seat list at probe time, and one (git10, the all25 sensitivity row, not a brief24 seat) appears in its doubles list, so probe-time seat counts for those seats must not be read as one row per seat.

### Sign comparison across waves (2026-12-14/15, cited not re-measured)

| Batch | n | Filed tau | Proxy-age tau | Seat tau | Tip tau | Source |
|---|---:|---:|---:|---:|---:|---|
| wave-57 | 25 | +0.267 | +0.137 (desc) | -0.130 | NIC 0/25 | `studies/git38-verdict-wave57-ordering-1214.md:108,133-138` (2026-12-15) |
| wave-60 | 25 | -0.469 (halves -0.467/-0.154) | +0.639 (asc) | -0.013 | NIC 0/25 | `studies/git43-verdict-wave60-ordering-1214.md:91-102` (2026-12-15) |
| wave-61 | 15 | +0.295 (halves -0.048/+0.643) | -0.126 (desc) | +0.352 | NIC 0/15 | `studies/git38-verdict-wave61-ordering-b-1214.md:81-92` (2026-12-15) |
| wave-64 brief25 | 25 | +0.213 (halves +0.424/+0.077) | -0.128 (desc) | +0.100 | NIC 0/25 | `studies/git43-verdict-wave64-ordering-c-1214.md` (2026-12-15) |
| **wave-65 brief24** | **24** | **+0.116** (halves +0.030/+0.242) | **-0.065 (desc)** | **+0.036** (halves +0.061/-0.455) | **NIC 0/24** | **this study, 2026-12-15 (276 pairs; all25 filed +0.133 / seat +0.033)** |

Filed flips sign across the table (-0.469 at wave-60 -> +0.295 at wave-61 -> +0.213 at wave-64 -> +0.116 here) while seat flips back and forth (+0.352 -> +0.100 -> +0.036, with a -0.455 half inside this batch) and proxy-age desc moves with whichever cohort mix a train drains; no filed/age/seat law survives the table, and wave-65's own first-half filed (+0.030, 34/32) and second-half seat (-0.455, 18/48) refuse its whole-train reading inside the batch itself. Tip-asc remains NIC in waves 57/60/61/64/65 at their freezes - tip survival is selective and decreasing with time to measurement, so the FIFO claim's readable base does not grow from this batch either.

### Pooled night placement (2026-12-15, tier M, SL-GOAL filter, same tau)

Recomputed at this freeze over SL-GOAL-study first-parent trains (gap >=60 s break) starting at or after 2026-12-15T00:00Z at main tip `ba43b44b3`: 17 trains / 223 rows including wave-65 (the SL-GOAL filter reads wave-64 as its 24 study rows since its git21 SL-PLAN row is not an SL-GOAL study commit; train sizes differ from hub-wave sizes where non-SL-GOAL rows are excluded, e.g. the 02:59 train reads n=20 here against hub wave-60's n=25 in `studies/git43-verdict-wave60-ordering-1214.md:11`, 2026-12-15); pooled readings are filter-relative, never hub claims.

| Key | Pool incl. wave-65 (1933 pairs) | Pool excl. wave-65 (1657 pairs) | Wave-65 brief24 alone (276 pairs) |
|---|---|---|---|
| Filed asc | +0.071 (1035/898) | +0.063 (881/776) | +0.116 (154/122) |
| Seat asc | +0.066 (1030/903) | +0.071 (887/770) | +0.036 (143/133) |
| Proxy age desc | -0.190 (777/1142, 14 ties) | -0.211 (648/995, 14 ties) | -0.065 (129/147) |
| Cycle asc | +0.096 (683/563, 687 ties) | +0.088 (558/468, 631 ties) | +0.136 (125/95, 56 ties) |

Wave-65's whole-train filed/seat readings (+0.116/+0.036) face a pooled night reading of the same sign but near-null magnitude (+0.071/+0.066 including wave-65 itself; +0.063/+0.071 excluding it), and including wave-65 moves the pooled filed tau by only +0.008. The batch's filed key is the pool's null key amplified inside one 59 s train - the same refutation shape as wave-61 and wave-64 (`studies/git43-verdict-wave64-ordering-c-1214.md`, 2026-12-15). Proxy-age desc is the one key whose pooled sign (-0.190) matches wave-65's sign (-0.065), and it is still cohort arithmetic in both places (see fact 2 above).

### Hub timing: 8-row subset relayed (tier B); batch leg NIC - unclaimed (2026-12-15)

| Measure | Value | Tier |
|---|---|---|
| Relayed landings (brief, proofs PASS) | 8 git landings 2026-12-15T04:47:57-04:48:14Z (17 s span); rest routing-out/lease-expiry | B (this brief) |
| Commit train (brief24) | 04:43:58-04:44:57Z (59 s span) | M (this worktree) |
| Batch posting leg | **NIC - not claimed** (8 identities unnamed; no full-batch window relayed) | - |
| Conditional arithmetic (unclaimed) | [180, 256] s *only if* the relayed 8 are a subset of this train and the window is their hub window | B+M, unclaimed |
| Per-row hub seconds / hub order | NIC 24/24, unassigned | - |

Unlike wave-64, where the brief relayed a full-batch window and the leg bracketed at [109, 242] s (`studies/git43-verdict-wave64-ordering-c-1214.md`, 2026-12-15), wave-65's brief relays only an 8-row subset timing, so the batch leg is NIC here: the [180, 256] s arithmetic is printed for completeness and asserts no alignment, no identity and no subset membership. Scoped landed >=2100 (8 new since 2026-12-15T04:47:54Z, tier B) is consistent with the relayed subset count and is not a per-row clock. Per-row hub seconds remain NIC in-clone (`burst/supervisor.py:102-106`); tip-FIFO hub-order prediction is untestable here (tips 0/24).

### Refill train: the separate dispatch clock (tier D/M, measured 2026-12-15)

Four local `burst/t_2612150458*` branch refs exist in this clone at this freeze (this row plus three siblings, all at main tip `ba43b44b3`):

| Refill # | Row (branch name) | Filed (D) |
|---:|---|---|
| 1 | t_261215045843324abb (**this row**, git23 per brief) | 2026-12-15T04:58:43Z |
| 2 | t_2612150458443ded20 | 04:58:44Z |
| 3 | t_261215045846f1b621 | 04:58:46Z |
| 4 | t_261215045847d52504 | 04:58:47Z |

Filing gaps 1, 2, 1 s, span 4 s - the same dispatch-train shape as wave-64's refill (3 s span; `studies/git43-verdict-wave64-ordering-c-1214.md`, 2026-12-15). Lag: last git commit 04:44:57Z -> first local refill 04:58:43Z = 826 s; relayed landing-subset window end 04:48:14Z (tier B) -> first local refill = 629 s. Only 4 of the 24 cycle492 refill seats are visible as branches in this clone; the other 20 refill seats' rows are in other worktrees (unscanned here), and seat attribution is readable only for this row (git23, refill #1 of 4 locally, from the brief).

### Census through the main-tip freeze (tier M, predecessor form, at main tip `ba43b44b3`)

The predecessor census form (first-parent `SL-GOAL study` commits since 2026-12-11T00:03:33Z, gap >=60 s), recomputed at main tip `ba43b44b3` (2026-12-15T04:44:57Z) - identical to the wave-64 freeze because main tip is the same commit (`studies/git43-verdict-wave64-ordering-c-1214.md`, 2026-12-15):

| Measure | Wave-64 freeze (04:44:57Z) | This row (same main tip) |
|---|---:|---:|
| Row commits (`SL-GOAL study`, first-parent, since 2026-12-11T00:03:33Z) | 1722 | 1722 |
| Flip trains (gap >= 60 s) | 212 | 212 |
| n=1 / n=2 | 37 / 20 | 37 / 20 |
| n<=2 share | 57/212 = **26.89%** | 57/212 = **26.89%** |
| Median train size | 5 | 5 |
| Multi-row trains | 175 | 175 |
| Median span (multi-row) | 43 s | 43 s |
| Min / max span | 1 s / 407 s | 1 s / 407 s |
| Multi-row trains with span <= 3 s | 7/175 = 4.00% | 7/175 = 4.00% |

Wave-65 (n=24 study-filter) sits above the median train size 5, not in the readability tail; its 276 brief pairs are computable but one pair flip is 0.007 of whole-train tau and 0.030 of a half tau, which is why this read leads with halves, decomposition and pool rather than the point taus. The census is unchanged since the wave-64 freeze (same main tip), so wave-65's shape is a train property, not a population drift.

## Findings

1. **The wave-65 batch is identifiable in-clone by seat-set match, but its hub leg is NIC - only an unnamed 8-row timing is relayed.** The 24 squashes at 04:43:58-04:44:57Z carry exactly the brief's 24 emptied seats (one row per seat), author == committer 24/24, 1 file each 24/24, isolated 782 s before / 840 s after under the SL-GOAL filter (35 s / 53 s any-commit). The brief relays 8 git landings at 04:47:57-04:48:14Z (tier B) without identities, so per-row hub order is unassigned 24/24, no batch leg is claimed (conditional [180, 256] s printed unclaimed), and committer order must never be quoted as hub order.
2. **No key orders landed position across the whole batch - the first half is null on filed, the second half is strongly negative on seat, and the pool is near-null.** Filed +0.116 (154/122) whole but halves +0.030 (34/32) / +0.242 (41/25); seat +0.036 (143/133) whole with halves +0.061 (35/31) / -0.455 (18/48) and cross-half +0.250 (90/54); pooled night excl. wave-65 filed +0.063 (881/776) / seat +0.071 (887/770). The whole-train signs are between-half artifacts, refuted inside the batch's own halves at 66 readable pairs each - not a small-n excuse. Which half is null/negative flips against both wave-61 and wave-64, so no half is privileged either.
3. **Proxy age is pure cohort arithmetic in wave-65: all six cohort age ranges are disjoint.** Cycle486 2789-2815 s, cycle484 3904-3958 s, cycle483 4570-4592 s, cycle481 5720-5770 s, cycle480 6418 s, cycle479 6974-6999 s - because the cohorts were filed in disjoint sprays (2-14 s wide) across a 4212 s filed spread inside a 59 s train. Proxy-age desc (-0.065 whole, -0.030/+0.121 halves) re-measures cohort interleaving, and pooled-within proxy-asc (+0.857, 52/4) is commit order minus filed jitter by construction. True READY age is NIC (`burst/supervisor.py:102-106`).
4. **Within-cohort filed order is seat order, so filed and seat are one key, not two - and that key is null within cohorts and negative globally here.** Every multi-row cohort was dispatched in strictly ascending seat order (tier D/M), making pooled-within filed and seat conc/disc identical (29/27, +0.036), while the global filed-vs-seat concordance is -0.080 (127/149) - the opposite sign from wave-64's +0.313. Between cohorts, filed is +0.136 (125/95) and seat +0.036 (114/106); quoting filed and seat as two independent confirmations double-counts one dispatch order.
5. **Composition is publishable where order is not, and wave-65's composition is a six-generation backlog drain.** 24 rows from 6 filed cohorts (4212 s filed spread; within-cohort sprays 2-14 s) drained inside a 59 s train (gaps median 2.0 s, max 5 s; condensation 2.57 s/commit); proxy-age median 4581 s, bands old 21/24, carried 3/24, fresh/ancient 0/24; 0/5 multi-row cohorts contiguous; the oldest cohort (cycle479, filed 02:47:49-57Z) lands scattered at pos 3, 12, 15 and the youngest (cycle486, filed 03:57:56-58:01Z) at pos 11, 16, 22 - neither end lands as a block. "A 24-row, six-generation backlog drain, 0/5 cohorts contiguous, second half descending on seat" is a per-batch fact; "oldest first" (-0.065 desc) and "seats ascend" (+0.036) are not laws.
6. **The tip clock - the only key ever exact in this series - is NIC 0/24 here, at the fourth consecutive NIC freeze in the latest lineage.** Tip-FIFO was batch-exact at wave-53 (8/8) and subset-exact at wave-49 (10/13) and wave-55 (6/8); waves 60, 61, 64 and 65 read 0/25, 0/15, 0/25 and 0/24 at their freezes. Wave-65 therefore neither confirms nor refutes FIFO; it proves tip readability is a clone-state property that can be zero at n=24 well after the train, so every future ordering claim must print readable-n at measurement time.
7. **Dispatch and landed clocks remain different clocks, and only the local refill slice is seat-readable here.** The 4 visible cycle492 refill branches (04:58:43-04:58:47Z, span 4 s, gaps 1/2/1 s) follow the git train end by 826 s and the relayed landing-subset window end by 629 s (tier B window end); seat attribution is NIC for the other refill seats in this clone (20 of 24 unscanned). Neither clock is a seat-speed signal; both are queue artifacts. The census is unchanged since the wave-64 freeze (same main tip `ba43b44b3`, n<=2 share 26.89% at 212 trains, median size 5 and median span 43 s), so wave-65's shape is a train property, not a population drift.

## Ranked recipe (first = do first; deciding numbers)

| Rank | Rule | Deciding numbers (2026-12-15) |
|---:|---|---|
| 1 | **Report halves and the cross-half reading before any whole-train tau; a key whose halves disagree in sign is null for the batch, whatever the whole says.** | Wave-65 whole filed +0.116 / seat +0.036, but filed halves +0.030 (34/32) / +0.242 (41/25) and seat halves +0.061 (35/31) / -0.455 (18/48); cross-half seat +0.250 (90/54). The null/negative half flips wave to wave (wave-61 first-half null, wave-64 second-half filed +0.077, wave-65 first-half filed +0.030 and second-half seat -0.455). |
| 2 | **Never read proxy age as READY age inside a tight train; print cohort age ranges and check disjointness first.** | Six disjoint ranges (2789-2815 s to 6974-6999 s) over a 4212 s filed spread inside a 59 s train; within-cohort proxy-asc +0.857 (52/4) is mechanical. True READY age NIC (`burst/supervisor.py:102-106`, 2026-12-15). |
| 3 | **Treat filed and seat as one dispatch key, not two confirmations; print their global concordance.** | Within-cohort filed == seat order in 5/5 multi-row cohorts (pooled-within identical 29/27); global filed-vs-seat -0.080 (127/149) here against +0.313 at wave-64 (2026-12-15). |
| 4 | **Place the batch in the pooled night before quoting its point taus.** | Pool excl. wave-65 (1657 pairs): filed +0.063 (881/776), seat +0.071 (887/770); wave-65 moves pooled filed by +0.008. Batch +0.116/+0.036 is the pool's null amplified. |
| 5 | **Print tip readable-n at measurement time; NIC is a measurement result, never a zero or a confirmation.** | Tips 0/24 here; waves 60/61/64 also 0 at their freezes (2026-12-15 lineage). FIFO stands in-repo (`superleader/landing_queue.py:376,480`, 2026-12-15) but this batch adds no tip evidence either way. |
| 6 | **Claim a hub leg only from a relayed full-batch window; an unnamed subset timing yields no leg.** | Brief relays 8 landings 04:47:57-04:48:14Z tier B (2026-12-15), identities NIC; conditional [180, 256] s printed unclaimed. Wave-64's [109, 242] s needed a named full window. |
| 7 | **Publish composition (cohorts, bands, contiguity, train shape) where order is not publishable.** | 24 rows / 6 cohorts / 4212 s filed spread / 59 s train / median age 4581 s / bands old 21, carried 3 / 0/5 cohorts contiguous (2026-12-15, tier M/D). |

Winner: rules 1+4 together - halves first, pool as the prior. Wave-65's filed key (+0.116 whole, +0.030 first half, +0.242 second half, +0.063 pooled excl.) is the pool's near-null amplified in one half of one train; its seat key (+0.036 whole, -0.455 second half) refutes itself inside the batch. No filed/seat/age law is reportable for wave-65; the publishable verdict is composition plus per-half nulls.

DONE-WHEN check (measurable, next ordering row): the filed tau printed for the batch **and** both halves (pos 1-half and 2-half, conc/disc counts, not taus alone) **and** the pooled-night tau excl. the batch, with tip readable-n printed; if any half's |conc-disc| <= 6 on its 66 pairs (wave-65 first-half filed: 34/32) or a half tau flips sign against the whole (wave-65 second-half seat: -0.455 vs +0.036 whole), the batch verdict line must read "no ordering law - composition only" and may not state a filed/seat/age direction.

## Limits / unscanned scope

- Per-row READY/FIX/LANDED note seconds, true READY ages and builder-tip times are NIC in this clone (`burst/supervisor.py:102-106`, re-read 2026-12-15); hub order and the identity of the 8 relayed landings (04:47:57-04:48:14Z, tier B) are unassigned 24/24. No batch hub leg is claimed.
- Committer order is a proxy for landed (judge) order, validated only by the git2 discipline cited in Method (2026-12-14); author == committer 24/24 makes it the lander's squash clock, not a builder clock.
- The brief24 set is filter-relative: the SL-GOAL filter excludes the interleaved untagged SL-PLAN commit `7404248d3` (git10, age 342 s); the all25 sensitivity is printed and moves filed by +0.017, seat by -0.003, age-desc by +0.032 (2026-12-15).
- Pooled-night and census readings are computed at main tip `ba43b44b3` under the SL-GOAL first-parent filter (gap >=60 s); train sizes differ from hub-wave sizes where non-SL-GOAL rows are excluded (wave-60 reads n=20 here against n=25 hub, `studies/git43-verdict-wave60-ordering-1214.md:11`, 2026-12-15). Scoped landed >=2100 and probe counts are tier B brief relays, not re-measured in-clone.
- Unscanned: the other 20 cycle492 refill seats' branches/rows (other worktrees), the hub board/DB (no export in clone), remote-only refs beyond `--all` as fetched, and the sibling wave-65 cluster reads (git17/git47/git49 allocations, not landed in this clone at this freeze). Tip readability is a clone-state property at measurement time and will decay; a later re-scan can only lower readable-n, never raise the evidentiary value of the NIC printed here.

## Sources (dated; reference date 2026-12-15)

| # | Source | Date | Class | Used for |
|---:|---|---|---|---|
| 1 | This row's brief (`t_261215045843324abb`, fill24 cycle492): 24 emptied seats, 8 git landings 04:47:57-04:48:14Z, probe claimed32/todo0/blocked15, scoped >=2100 | 2026-12-15 | B (brief relay) | Batch identity, hub subset timing, probe counts |
| 2 | Main-tip first-parent git log at `ba43b44b3..49630dc54` (24 squashes 04:43:58-04:44:57Z, 1 file each, author==committer) | 2026-12-15 | M (git) | Batch rows, committer order, cohorts, isolation, census/pool |
| 3 | `studies/git43-verdict-wave64-ordering-c-1214.md` (commit `990fb452`) | 2026-12-15 | M (landed study) | Wave-64 predecessor: filed +0.213, halves +0.424/+0.077, leg [109,242] s, tips NIC 0/25 |
| 4 | `studies/git38-verdict-wave61-ordering-b-1214.md` | 2026-12-15 | M (landed study) | Wave-61 halves flip, proxy-age confound, tau/tip discipline |
| 5 | `studies/git43-verdict-wave60-ordering-1214.md` | 2026-12-15 | M (landed study) | Wave-60 filed -0.469, cohort decomposition, hub leg [147,263] s |
| 6 | `studies/git23-verdict-wave58-ordering-1214.md` | 2026-12-15 | M (landed study) | This seat's lineage; singleton wave-58, exact leg 124 s |
| 7 | `studies/git38-verdict-wave57-ordering-1214.md` | 2026-12-15 | M (landed study) | Wave-57 filed +0.267 / seat -0.130 sign-table row |
| 8 | `burst/supervisor.py:102-106` (`notes_of` drops event `at`) | 2026-12-15 (re-read) | M (code) | True READY/LANDED seconds NIC |
| 9 | `superleader/landing_queue.py:376,480` (enqueue append, dequeue `pop(0)`) | 2026-12-15 (re-read) | M (code) | FIFO mechanism stands, untested by this batch |
| 10 | `superleader/ready_note.py:96-103` (READY/LANDED/SEEN/FIX vocabulary) | 2026-12-15 (re-read) | M (code) | Verdict vocabulary definition |
| 11 | `tests/test_git2_batch_landed_order_1214.py:128-134,349` | 2026-12-14 | M (test) | Committer-order proxy discipline, tau definition |

## CHECK

Measured 2026-12-15 (checker sub-agent run in this worktree, then builder re-verified file/grep/freshness):

```
$ test -f studies/git23-verdict-wave65-ordering-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git23-verdict-wave65-ordering-1214.md) -ge 5 && python3 -m pytest -q
5727 passed, 4 skipped, 409 xfailed in 115.43s (0:01:55)
$ grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git23-verdict-wave65-ordering-1214.md
73
$ python3 tools/study_freshness_check.py studies/git23-verdict-wave65-ordering-1214.md
studies/git23-verdict-wave65-ordering-1214.md: dated=11 oldest=2026-12-14 reference=2026-12-15
$ git status --porcelain   (before restore; opencode.json is the pre-existing harness mod, restored before commit and never staged)
 M opencode.json
?? studies/git23-verdict-wave65-ordering-1214.md
```

Brief CHECK exit 0 (file exists, 73 dated lines >= 5, full suite green). After restoring `opencode.json`, `git status --porcelain` shows only `?? studies/git23-verdict-wave65-ordering-1214.md`.

## FILES

- studies/git23-verdict-wave65-ordering-1214.md (new; this file only)

*Study conducted 2026-12-15 at main tip `ba43b44b3` (2026-12-15T04:44:57Z); tip re-scan and refill refs measured 2026-12-15 in this worktree.*
