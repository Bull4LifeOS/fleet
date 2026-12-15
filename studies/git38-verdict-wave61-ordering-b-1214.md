# git38 verdict-wave61-ordering-b 1214: verdict ordering inside the wave-61 second cohort (15-row train 2026-12-15T03:13:53-03:14:20Z tier M; no hub window relayed in this brief; filed tau +0.295 / seat tau +0.352 whole-train but first-half -0.048/+0.048 and pooled night +0.047/+0.070)

Study date: 2026-12-15

Slug: `git38-verdict-wave61-ordering-b-1214` · Seat: git38 · This row: `t_261215032806916499` (SL-GOAL fill15 cycle483; allocation git38 verdict-wave61-ordering-b; filed 2026-12-15T03:28:06Z by row-id decode, tier D) · Scope: for the 15 rows whose seats emptied when they landed (tier B zero-open multiset git1, git4, git5, git6, git7, git9, git31, git32, git33, git34, git35, git37, git38, git40, git48), analyze verdict ordering inside the wave-61 batch in this second-cohort read (after git35's first-cohort wave61 ordering read): what predicts a row's landed position - builder-tip arrival, true READY age, filed time, seat, or dispatch cohort/cycle - and which reporting rule keeps a queue position from being read as a seat-speed verdict. Deliverable: this file only - question, method (row sets + time fields, bands), results table (n + medians/rates), ranked recipe with deciding numbers, limits/unscanned scope, >=5 dated citations.

FILES: studies/git38-verdict-wave61-ordering-b-1214.md (new; this file only)

Stand-down (measured 2026-12-15 before this write): `studies/git38-verdict-wave61-ordering-b-1214.md` absent; no `studies/*wave61*` file exists in this clone at HEAD `535812ecd`; `git log --all --oneline --grep=wave61` and `--grep=wave-61` -> 0 lines each (measured 2026-12-15). The first-cohort sibling `studies/git35-verdict-wave61-ordering-1214.md` (allocation git35 verdict-wave61-ordering, same fill15 cycle483) is likewise absent in this clone at this freeze: git35's first-cohort read is cited by allocation only, never quoted, duplicated or contradicted. The pre-existing harness `opencode.json` modification (present before this row's first edit, measured 2026-12-15: `git status --porcelain` -> ` M opencode.json`) is outside this brief, is restored before commit, and is never staged.

DECIDED: the batch is named wave-61 by seat-set match (the 15 first-parent row-commits below carry exactly this brief's zero-open seat list, one row per seat) plus the brief's allocation, never by train position or grep alone. This brief relays **no** aggregate landed window, so the hub leg is NIC here - no window is quoted, imputed from a comparator band, or merged into a per-row time; per-row hub order is unassigned 15/15. The second-cohort (`-b`) form re-reads the same event as git35's first-cohort read at its own later freeze (HEAD `535812ecd`, committer 2026-12-15T03:44:05Z) and adds only its own gap: the split-half read, the pooled-night placement, drop-extremes sensitivity and the tip re-scan at this freeze (the wave-52b second-cohort precedent form).

## STUDY note (FIRST-GO, written before the first body line)

- **ASKS:** One new file answering, with dated evidence and a ranked rule: inside the wave-61 batch (15 rows landed per brief, zero-open seats git1,4,5,6,7,9,31,32,33,34,35,37,38,40,48 tier B; probe claimed32/todo9/blocked15; scoped landed >=2043 tier B, 2026-12-15), what orders a row's landed position in git38's second-cohort read - builder-tip arrival, true READY age, filed time, seat, or dispatch cohort/cycle - given that all 15 commits are in-clone (tier M) but no per-row hub second and no aggregate hub window are relayed? And how must a second-cohort read report the batch so its halves, its pooled sign and its readable-n carry the verdict instead of a single whole-train tau? Deliverable: this file only - question, method (row sets + time fields, bands), results table (n + medians/rates), ranked recipe with deciding numbers, limits/unscanned scope, >=5 dated citations.
- **BEST:** Extend, do not rebuild. The five-clock method (hub window B, filed D, committer M, proxy P, true READY age A), tau concordance and NIC discipline are owned by this seat's `studies/git38-verdict-wave57-ordering-1214.md` (2026-12-15; wave-57 n=25, halves flip on every untagged key, tips NIC 0/25) and by the second-cohort form in `studies/git38-verdict-wave52b-ordering-1214.md` (2026-12-15; wave-52b n=6, split-half flip read, pooled-night placement, relay band from a relayed aggregate window). Gap owned here: wave-61 is a 15-row train (105 pairs) with **no hub window relayed at all** (wave-52b could bracket [128,163] s; here the leg is NIC 15/15), builder tips readable 0/15 at this later freeze, two filed cohorts whose proxy-age ranges are disjoint, and whole-train filed/seat taus (+0.295/+0.352) whose first half reads null (-0.048/+0.048 on 21 pairs) - a second-cohort-only fact (halves + pool) that a first-cohort whole-train tau cannot show.
- **DATA:** Measured 2026-12-15 in this worktree at HEAD `535812ecdc74853fb1996a017eeeeb08b82291d9` (committer 2026-12-15T03:44:05Z): first-parent `git log` gives 15 contiguous row-commits 03:13:53-03:14:20Z whose seat set is exactly the brief's zero-open list (tier M); author time == committer time 15/15 (tier M); each commit changes exactly 1 file 15/15 (tier M); builder tips readable 0/15 (`git log --all --grep=<row>` returns the squash only and no `burst/t_<row>` ref exists for every row, tier M at this freeze, ~30 min after the train); filed times decode from row ids (tier D); cycle/fill tags readable 15/15 from subjects (tier M). Brief-relayed (tier B, this row's brief, cycle483): probe claimed32/todo9/blocked15, zero-open seats as above, doubles git2,10,13,14,16,17,18,19,20,21,24,27,36,39,42, blocked15 rows / 14 seats cited not edited, scoped landed >=2043, limit100-verified; **no aggregate landed window relayed**. Per-row READY/FIX/LANDED note seconds are NIC (`burst/supervisor.py:102-106` `notes_of` drops the event `at`, re-read 2026-12-15).
- **PLAN:** (1) stand-down above; (2) fix the batch as the 15 contiguous first-parent row-commits 03:13:53-03:14:20Z and verify seat-set match against the brief and isolation; (3) tabulate per-row filed (D), commit (M), proxy age, seat, cohort; (4) check builder-tip readability per row by both ref methods; (5) concordance of filed-asc / seat-asc / proxy-age / cycle-asc vs committer order on the whole train, both halves (pos 1-7 / 8-15), and drop-extremes; (6) cohort contiguity; (7) pooled-night placement under the SL-GOAL filter, incl./excl. wave-61; (8) hub leg stated NIC (no window relayed), never bracketed from imputation; (9) measure the local refill branch train; (10) recompute the census in predecessor form; (11) brief CHECK + freshness + full suite via checker sub-agent; (12) commit only this file by explicit path, harness `opencode.json` restored and never staged.
- **DONE-10/10:** (1) file exists with question, method (row sets + time fields, bands), results table (n + medians/rates), ranked recipe with deciding numbers, limits/unscanned scope; (2) >=5 dated citations, all 2026-12-11..2026-12-15 inside the 60-day tool threshold at reference date 2026-12-15; (3) `git status` shows only this one new study file (harness `opencode.json` restored, never staged); (4) brief CHECK exit 0 and `python3 -m pytest -q` green with its last line recorded; (5) every number traces to a named commit sha + committer time, a row id + decode, a brief-relayed value labelled tier B, or a dated cited source - nothing imputed.

Form note: the kit preamble names `tools/test_study_door.py` as the FIRST-GO check; that path does not exist in this clone (measured 2026-12-15: `tools/` holds `study_freshness_check.py` only), so no door pass is claimed and FIRST-GO is discharged by this embedded note, as in the landed wave-57 study (`studies/git38-verdict-wave57-ordering-1214.md:21`, 2026-12-15).

## Question

For the 15 rows the brief lists (seats git1, git4, git5, git6, git7, git9, git31, git32, git33, git34, git35, git37, git38, git40, git48; zero-open at probe, tier B, 2026-12-15; probe claimed32/todo9/blocked15, scoped landed >=2043, tier B) - what predicts a row's position inside the batch in this second-cohort read: builder-tip arrival (the carrier commit that reached the branch before landing), a verdict signal (true READY age, oldest first?), filed time, seat, or dispatch cohort/cycle? A "verdict" here is the kit's own note vocabulary - READY/FIX at the gate, LANDED at the hub (`superleader/ready_note.py:96-103`, re-read 2026-12-15); a git commit exists iff the row LANDED, so the git clock times LANDED verdicts only. Bands, fixed before results (predecessor bands, 2026-12-14/15): age bands (fresh <20 min, carried 20-60 min, old 1-5 h, ancient >5 h); cluster = maximal run with successive gaps <=120 s (`studies/lander-wave-batching-1210.md` rule via `studies/git17-verdict-cluster-timing-wave60-1214.md:25`, 2026-12-15); halves = landed positions 1-7 and 8-15 (21 and 28 pairs; the wave-52b/wave-57 split read, `studies/git38-verdict-wave52b-ordering-1214.md:76-79`, 2026-12-15); night pool = SL-GOAL-study first-parent trains starting at or after 2026-12-15T00:00Z at the same HEAD and filter.

## Method

Five clocks plus bounds, never conflated (all UTC; tier M = measured in-clone git, tier B = brief/hub relayed, tier D = row-id decode, tier NIC = not in clone):

- **Batch definition (tier M + B):** the 15 contiguous first-parent row-commits 2026-12-15T03:13:53-03:14:20Z at HEAD `535812ecd` (measured 2026-12-15) whose seat set is exactly the brief's zero-open list (one row per seat, 15 distinct seats). Isolation before: previous first-parent commit is the non-row Feed `4379a4c81` at 03:09:05Z (288 s before the train); previous SL-GOAL row-commit is `0e65fc7b4` (git8, wave-60 train tail) at 02:59:52Z (841 s before the train start). Isolation after: next first-parent commit `7245f39de` at 03:28:55Z (875 s after the train end); next SL-GOAL row-commit `a9327df5c` at 03:28:58Z (878 s after the end). Both isolations are quoted; neither is silently chosen.
- **Committer order (tier M, primary):** first-parent committer time of the 15 squashes. The only measured per-row landed order in-clone; used as a proxy for landed (judge) order, labelled as such (the git2 discipline, `tests/test_git2_batch_landed_order_1214.py:128-134`, 2026-12-14, via `studies/git38-verdict-wave57-ordering-1214.md:32`, 2026-12-15). Author time == committer time 15/15, so the committer clock is the lander's squash time, not a builder clock. Each commit changes exactly 1 file (15/15, tier M).
- **Builder-branch tip time (Clock B):** committer time of the final non-squash branch-tip commit naming the row. Readable **0/15** for wave-61 at HEAD `535812ecd` (measured 2026-12-15) by both methods: `git log --all --grep=<row>` returns the squash only for every row and no `refs/heads/burst/t_<row>` ref exists for any of the 15. Tip tau is therefore NIC for this batch - printed as NIC, never filled in from predecessors.
- **Filed time (tier D):** row-id decode, chars 2-13 as YYMMDDHHMMSS UTC (`tests/test_fill23_claim_to_land_1210.py:147-149`, 2026-12-11, via `studies/git38-verdict-wave52b-ordering-1214.md:32`, 2026-12-15).
- **Proxy age (Clock P):** `filed->commit` seconds per row. An upper bound for true READY age (it contains claim+build+tip legs), never labelled READY age itself. Construction-confounded inside a tight train: age = commit - filed (wave-55/wave-57 mechanism, `studies/git23-verdict-wave55-ordering-1214.md:84`, 2026-12-15, via `studies/git38-verdict-wave57-ordering-1214.md:35`, 2026-12-15).
- **True READY->LANDED (Clock A):** NIC for this batch - per-row READY and LANDED note seconds are not in this clone (`burst/supervisor.py:102-106` drops the event `at`, re-read 2026-12-15).
- **Hub leg (tier B needed, absent):** this brief relays no aggregate landed window, so no permutation-invariant bracket is computable and the leg is NIC 15/15. Unlike wave-52b (window relayed, band [128,163] s), no bracket is asserted here and no comparator band is substituted for a measurement.
- **Cycle/fill keys (tier M):** parsed from the `[fillN-cycleCCC]` subject tag; readable 15/15. Two cohorts only: fill24-cycle477 (10 rows) and fill11-cycle478 (5 rows). Fill asc is the exact reverse of cycle asc on this two-tag set (fill11 < fill24 while cycle477 < cycle478), so its tau is cycle's negated with the same 55 tie pairs - printed once, not double-counted as independent evidence.
- **Order measure:** pairwise concordance inside the set (earlier-landed should carry the smaller key for asc keys, the larger for proxy-age desc) - tau = (conc-disc)/(conc+disc), ties excluded from the denominator (`tests/test_git2_batch_landed_order_1214.py:349`, 2026-12-14). At n=15 there are 105 pairs; halves carry 21 and 28 pairs. Adjacent-pair monotonicity, both halves, drop-extremes sensitivity and the pooled-night placement accompany every whole-train tau.
- **Dispatch clock:** filed times (D) of the cycle483 replacement branch refs visible in this clone (this row filed 03:28:06Z), measured as the only ordering clock fully readable for the refill side of wave-61. Seat attribution is brief-readable only for this row (git38); the other refill seats are in other worktrees and are unscanned here.

## Results

### Batch rows in committer order (tier M/D, measured 2026-12-15, HEAD `535812ecd`)

| Pos | Seat | Row | Filed (D) | Commit (M, UTC) | Proxy age (s) | Cohort / slug |
|---:|---|---|---|---|---:|---|
| 1 | git5 | t_261215022746784fc2 | 2026-12-15T02:27:46Z | 03:13:53Z `1437729e9` | 2767 | fill24-cycle477 / claimed-to-land-cycle-time-wave56 |
| 2 | git48 | t_2612150237433c1d29 | 02:37:43Z | 03:13:55Z `90ce72da7` | 2172 | fill11-cycle478 / fix-to-landed-wave57b |
| 3 | git7 | t_2612150227498a52d0 | 02:27:49Z | 03:13:57Z `d129f04cc` | 2768 | fill24-cycle477 / claimed-to-land-cycle-time-wave56c |
| 4 | git6 | t_26121502274722b968 | 02:27:47Z | 03:13:59Z `749622687` | 2772 | fill24-cycle477 / claimed-to-land-cycle-time-wave56b |
| 5 | git31 | t_261215023731b0ead8 | 02:37:31Z | 03:14:01Z `5775dcfee` | 2190 | fill11-cycle478 / verdict-cluster-timing-wave57b |
| 6 | git1 | t_261215022743fe67e5 | 02:27:43Z | 03:14:03Z `f94c3c8e6` | 2780 | fill24-cycle477 / double-landing-wave56-rework |
| 7 | git40 | t_261215022808775cfb | 02:28:08Z | 03:14:05Z `50d1acaac` | 2757 | fill24-cycle477 / blocked-seat-recovery-wave56d |
| 8 | git4 | t_261215022744d85a38 | 02:27:44Z | 03:14:07Z `05782faab` | 2783 | fill24-cycle477 / fix-to-landed-wave56 |
| 9 | git9 | t_261215022753a8ce55 | 02:27:53Z | 03:14:09Z `60bf05a1c` | 2776 | fill24-cycle477 / blocked-seat-recovery-wave56 |
| 10 | git32 | t_261215022801771c45 | 02:28:01Z | 03:14:11Z `e9817816c` | 2770 | fill24-cycle477 / fix-landed-recovery-wave56 |
| 11 | git33 | t_261215023733547f75 | 02:37:33Z | 03:14:13Z `df8e8be34` | 2200 | fill11-cycle478 / fix-landed-recovery-wave57 |
| 12 | git37 | t_2612150237360966dd | 02:37:36Z | 03:14:15Z `b006d89b8` | 2199 | fill11-cycle478 / verdict-cluster-timing-wave57c |
| 13 | git34 | t_2612150228034a8cad | 02:28:03Z | 03:14:16Z `1061ad0d5` | 2773 | fill24-cycle477 / help-escape-resolution-rate-wave56 |
| 14 | git38 | t_26121502373893a8ea | 02:37:38Z | 03:14:18Z `aa96b53da` | 2200 | fill11-cycle478 / verdict-wave57-ordering |
| 15 | git35 | t_26121502280483e331 | 02:28:04Z | 03:14:20Z `6c150cb66` | 2776 | fill24-cycle477 / verdict-wave56-ordering |

Batch shape (2026-12-15): a single 27 s train, 03:13:53-03:14:20Z, adjacent gaps thirteen 2 s and one 1 s (pos12->13, git37 `b006d89b8` -> git34 `1061ad0d5`) - median 2.0 s, mean 1.93 s, condensation 27/14 = 1.93 s/commit; one cluster at the <=120 s rule (max gap 2 s), so no straggler leg. The train is isolated by 841 s from the previous SL-GOAL row-commit (288 s from the intervening non-row Feed commit) and 878 s before the next SL-GOAL row-commit - the same ~880 s rhythm as the neighbouring trains. This is the tightest large train in the series by gap uniformity: no gap above 2 s at n=15 (wave-60's n=25 train had max gap 4 s, CV 0.267, `studies/git17-verdict-cluster-timing-wave60-1214.md:72`, 2026-12-15).

Proxy ages (2026-12-15): median 2768 s (46.1 min), mean 2578.87 s, range 2172-2783 s. Age bands: carried 20-60 min **15/15**, fresh 0/15, old 0/15, ancient 0/15. Filed times span only 600 s (2026-12-15T02:27:43Z git1 to 02:37:43Z git48) against a 27 s train - filed, commit and age clocks run on three different scales, which is what makes their concordances separable here (and what makes proxy age, a difference of two of them, construction-determined). The filed spread is two tight cohort filings 557 s apart in filed time: cycle477 filed 02:27:43-02:28:08Z (25 s wide, 10 rows) and cycle478 filed 02:37:31-02:37:43Z (12 s wide, 5 rows).

### Builder tips: readable 0/15 at this freeze - the FIFO clock is NIC (2026-12-15)

| Measure | Value (n=15) |
|---|---|
| Tip-asc tau vs committer order | **NIC (0/15 readable; `git log --all --grep=<row>` returns the squash only and no `burst/t_<row>` ref exists for every row)** |
| Tip span / filed->tip / tip->commit | NIC 15/15 |

This freeze is ~30 min after the train ended (last commit 03:14:20Z -> HEAD committer 03:44:05Z = 1785 s, measured 2026-12-15). Tip readings in this series are clone-state properties, not wave properties: wave-60 read 10/25 at ~15 min after its train (`studies/git17-verdict-cluster-timing-wave60-1214.md:34,106-108`, 2026-12-15), wave-57 read 0/25 at ~8 min (`studies/git38-verdict-wave57-ordering-1214.md:78-85`, 2026-12-15), and wave-61 reads 0/15 at ~30 min. The in-repo stored-order mechanism still stands - enqueue appends (`superleader/landing_queue.py:371,376`, re-read 2026-12-15) and dequeue is `pop(0)` FIFO (`superleader/landing_queue.py:480`, re-read 2026-12-15) - but with readable-n = 0 this batch adds **no** tip evidence for or against FIFO, and any wave-61 tip claim would be imputation.

### Concordance: whole-train keys are positive, and the first half is null (2026-12-15)

| Key (earlier-landed should...) | Set | Pairs | Conc | Disc | Tie | Tau | Adjacent |
|---|---|---:|---:|---:|---:|---:|---:|
| Filed asc | wave-61 n=15 | 105 | 68 | 37 | 0 | +0.295 | 8/14 |
| Seat asc | wave-61 n=15 | 105 | 71 | 34 | 0 | +0.352 | 8/14 |
| Proxy age desc (oldest first) | wave-61 n=15 | 105 | 45 | 58 | 2 | -0.126 | 8/14 |
| Proxy age asc | wave-61 n=15 | 105 | 58 | 45 | 2 | +0.126 | 6/14 |
| Cycle asc | wave-61 n=15 | 105 | 29 | 21 | 55 | +0.160 | 4/8 non-tie |
| Fill asc | wave-61 n=15 | 105 | 21 | 29 | 55 | -0.160 | 4/8 non-tie |
| Builder tip asc | wave-61 n=15 | - | - | - | - | NIC (0/15) | NIC |
| Filed asc, first half (pos 1-7) | n=7 | 21 | 10 | 11 | 0 | -0.048 | 3/6 |
| Filed asc, second half (pos 8-15) | n=8 | 28 | 23 | 5 | 0 | +0.643 | 5/7 |
| Seat asc, first half | n=7 | 21 | 11 | 10 | 0 | +0.048 | 3/6 |
| Seat asc, second half | n=8 | 28 | 25 | 3 | 0 | +0.786 | 5/7 |
| Proxy age desc, first half | n=7 | 21 | 8 | 13 | 0 | -0.238 | 3/6 |
| Proxy age desc, second half | n=8 | 28 | 17 | 9 | 2 | +0.308 | 5/7 |
| Cycle asc, first half | n=7 | 21 | 4 | 6 | 11 | -0.200 | 2/4 non-tie |
| Cycle asc, second half | n=8 | 28 | 10 | 5 | 13 | +0.333 | 2/4 non-tie |

Three structural facts decide this table:

1. **The first half is null on filed and seat; the whole-train signal lives in the second half and between halves.** Filed asc reads -0.048 in positions 1-7 (10/11, one pair from zero) and +0.643 in positions 8-15 (23/5); seat asc reads +0.048 (11/10) against +0.786 (25/3). The whole-train readings (+0.295 / +0.352) are therefore not within-batch drains a reader can enforce at every position - the wave-57 mechanism (`studies/git38-verdict-wave57-ordering-1214.md:108`, 2026-12-15), here with the first half at readable 21 pairs (one flip = 0.095 of tau) rather than a sign flip into strong opposition. A law fitted to the whole train (+0.295 filed) would mispredict half of the first half's pairs (11/21 discordant).
2. **Proxy age is cohort arithmetic here, in its purest form in the series.** Cycle477 proxy ages span 2757-2783 s (26 s wide, median 2772.5 s); cycle478 proxy ages span 2172-2200 s (28 s wide, median 2199 s). The two ranges are **disjoint**, separated by 557 s: every cycle477 age exceeds every cycle478 age, because the cohorts were filed 557-600 s apart and all commits fall in 27 s. Proxy-age ordering therefore re-measures cohort membership, never a per-row READY signal, and proxy-age desc (-0.126 whole; -0.238 first half, +0.308 second half) flips sign across halves on cohort interleaving alone. True READY age is NIC (`burst/supervisor.py:102-106`).
3. **Cycle asc (+0.160) is tie mass, not a drain.** 55/105 pairs tie (the C(10,2)=45 cycle477 pairs plus C(5,2)=10 cycle478 pairs); non-tie adjacent pairs split 4/8, and the halves disagree (-0.200 first, +0.333 second). Cycle records dispatch generation - cohorts filed together landed interleaved near each other (see cohort table) - not a per-row order a reader can enforce. Fill asc (-0.160) is the identical reading with the sign negated by the two-tag construction (see Method); it is not a second signal.

Sensitivity (2026-12-15): drop the youngest git48 (pos2, age 2172 s, cycle478) -> filed +0.473 (67/24), seat +0.538 (70/21), age-desc -0.011 (44/45, 2 ties), cycle +0.400 (28/12, 51 ties). Drop the oldest git4 (pos8, age 2783 s, cycle477) -> filed +0.319 (60/31), seat +0.385 (63/28), age-desc -0.146 (38/51, 2 ties), cycle +0.156 (26/19, 46 ties). Drop both extremes -> filed +0.513 (59/19), seat +0.590 (62/16), age-desc -0.026 (37/39, 2 ties), cycle +0.389 (25/11, 42 ties). Filed/seat/cycle whole-train signs survive (and strengthen under) drop-extremes - but proxy-age desc collapses to null (-0.011 / -0.026) the moment the youngest row is dropped, so its whole-train -0.126 is a one-row (git48) property; and filed/seat signs that survive drops are still refuted as within-batch laws by the null first half. Drop-stable is not law-stable (the wave-57 lesson, `studies/git38-verdict-wave57-ordering-1214.md:112`, 2026-12-15).

### Cohort blocks: 0/2 multi-row cohorts contiguous (2026-12-15)

| Cohort (fill tag in subject) | n | Rows | Landed positions | Median proxy age (s) | Contiguous? |
|---|---:|---|---:|---:|---|
| fill24-cycle477 | 10 | git5, git7, git6, git1, git40, git4, git9, git32, git34, git35 | 1,3,4,6,7,8,9,10,13,15 | 2772.5 | no (span 15) |
| fill11-cycle478 | 5 | git48, git31, git33, git37, git38 | 2,5,11,12,14 | 2199 | no (span 13) |
| **All** | **15** | - | 1-15 | **2768** | **0/2 multi-row cohorts** |

The landed sequence interleaves the two cohorts at every boundary: 477, 478, 477, 477, 478, 477 x5, 478 x2, 477, 478, 477. Proxy ages cluster by filed cohort with disjoint ranges (above) because each cohort was filed within 12-25 s and all commits fall in 27 s - proxy age inside this train re-measures the filed cohort, never a per-row READY signal (the wave-50/wave-52b construction confound, `studies/git38-verdict-wave52b-ordering-1214.md:64`, 2026-12-15). Brief-stated (tier B): none of the 15 train seats appears in this brief's doubles list (git2,10,13,14,16,17,18,19,20,21,24,27,36,39,42), so no double-seat confound attaches to any row of this train; four train seats (git1, git9, git34, git40) do appear in the brief's blocked15 seat list at probe time, so probe-time seat counts for those seats must not be read as one row per seat.

### Sign comparison across waves (2026-12-14/15, cited not re-measured)

| Batch | n | Filed tau | Proxy-age tau | Seat tau | Tip tau | Source |
|---|---:|---:|---:|---:|---:|---|
| wave-49 | 13 | -0.308 | +0.462 (asc) | +0.077 | +1.000 (10/13 readable) | `studies/git38-verdict-wave57-ordering-1214.md:134` (2026-12-15) |
| wave-53 | 8 | -0.357 | +0.630 (asc) | -0.357 | +1.000 (8/8 readable) | `studies/git38-verdict-wave57-ordering-1214.md:137` (2026-12-15) |
| wave-55 | 8 | +0.143 | +0.704 (asc) | +0.143 | +1.000 subset (6/8 readable) | `studies/git38-verdict-wave57-ordering-1214.md:138` (2026-12-15) |
| wave-57 | 25 | +0.267 | +0.137 (desc) | -0.130 | NIC 0/25 | `studies/git38-verdict-wave57-ordering-1214.md:139` (2026-12-15) |
| **wave-61** | **15** | **+0.295** | **-0.126 (desc) / +0.126 (asc)** | **+0.352** | **NIC 0/15** | **this study, 2026-12-15** |

Filed keeps the wave-55/57 positive whole-train sign at wave-61 (+0.143 -> +0.267 -> +0.295) while seat flips back (-0.130 at wave-57 -> +0.352 here) and proxy-age desc flips again (+0.137 -> -0.126); no filed/age/seat law survives the table, and wave-61's own halves (first-half filed -0.048 / seat +0.048) refuse the whole-train reading inside the batch itself. Tip-asc remains +1.000 in every batch where tips survive (wave-49, wave-53, wave-55 subset) and NIC in wave-57 and wave-61 - tip survival is selective and decreasing with time to measurement, so the FIFO claim's readable base does not grow from this batch either.

### Pooled night placement (2026-12-15, tier M, SL-GOAL filter, same tau)

The second-cohort addition from wave-52b, recomputed at this freeze over SL-GOAL-study first-parent trains (gap >=60 s break) starting at or after 2026-12-15T00:00Z: 15 trains / 175 rows including wave-61 (two of those trains start after this row's filed instant 03:28:06Z - 03:28:58Z n=10 and 03:43:52Z n=6 - readable only because measurement ran at HEAD `535812ecd`; they are inside the pool and labelled here). Under this filter, train sizes differ from hub-wave sizes where non-SL-GOAL rows are excluded (e.g. the 02:29 train reads n=23 here against hub wave-57's n=25 in `studies/git38-verdict-wave57-ordering-1214.md:5`, 2026-12-15); pooled readings are filter-relative, never hub claims.

| Key | Pool incl. wave-61 (1381 pairs) | Pool excl. wave-61 (1276 pairs) | Wave-61 alone (105 pairs) |
|---|---|---|---|
| Filed asc | +0.047 (723/658) | +0.027 (655/621) | +0.295 (68/37) |
| Seat asc | +0.070 (739/642) | +0.047 (668/608) | +0.352 (71/34) |
| Proxy age desc | -0.208 (543/828, 10 ties) | -0.215 (498/770, 8 ties) | -0.126 (45/58, 2 ties) |
| Cycle asc | +0.092 (458/381, 542 ties) | +0.087 (429/360, 487 ties) | +0.160 (29/21, 55 ties) |

Wave-61's whole-train filed/seat readings (+0.295/+0.352) face a pooled night reading of the same sign but near-null magnitude (+0.047/+0.070 including wave-61 itself; +0.027/+0.047 excluding it), and including wave-61 moves the pooled filed tau by only +0.020. The batch's strongest keys are the pool's null keys amplified inside one 27 s train - the same refutation shape as wave-52b's seat reading (`studies/git38-verdict-wave52b-ordering-1214.md:101`, 2026-12-15). Proxy-age desc is the one key whose pooled sign (-0.208) matches wave-61's whole-train sign (-0.126), and it is still cohort arithmetic in both places (see fact 2 above).

### Hub leg: NIC - no window relayed, no bracket computable (2026-12-15)

| Measure | Value | Tier |
|---|---|---|
| Hub window (brief relay) | **not relayed in this brief** | B (absent) |
| Commit train | 03:13:53-03:14:20Z (27 s span) | M (this worktree) |
| Posting leg (permutation-invariant) | **NIC** (no aggregate window to bracket against) | - |
| Per-row hub seconds / hub order | NIC 15/15, unassigned | - |

Unlike wave-52b, where the brief relayed an aggregate window and the band [128,163] s was computable from its endpoints (`studies/git38-verdict-wave52b-ordering-1214.md:109`, 2026-12-15), wave-61's brief relays only the seat list and probe counts. No leg is asserted, no same-order alignment is quoted, and no dated comparator band ([126,208] s, `studies/git17-verdict-cluster-timing-wave49-1214.md:85`, 2026-12-15, via `studies/git38-verdict-wave57-ordering-1214.md:151`) is substituted for a wave-61 measurement. Committer order is a labelled proxy only, never hub order. Per-row hub seconds remain NIC in-clone (`burst/supervisor.py:102-106`); tip-FIFO hub-order prediction is untestable here (tips 0/15).

### Refill train: the separate dispatch clock (tier D/M, measured 2026-12-15)

Eight local `burst/t_2612150327*` / `burst/t_2612150328*` branch refs exist in this clone at HEAD `535812ecd`:

| Refill # | Row (branch name) | Filed (D) |
|---:|---|---|
| 1 | t_2612150327561da363 | 2026-12-15T03:27:56Z |
| 2 | t_261215032758485796 | 03:27:58Z |
| 3 | t_261215032759242fe0 | 03:27:59Z |
| 4 | t_261215032801750762 | 03:28:01Z |
| 5 | t_261215032802f018df | 03:28:02Z |
| 6 | t_261215032804ee78ff | 03:28:04Z |
| 7 | t_261215032806916499 (**this row**, git38 per brief) | 03:28:06Z |
| 8 | t_261215032807aaa942 | 03:28:07Z |

Filing gaps 2,1,2,1,2,2,1 s (median 2.0 s), span 11 s - the same dispatch-train shape as wave-57's refill (7 s span; `studies/git38-verdict-wave57-ordering-1214.md:163`, 2026-12-15). Lag: last git commit 03:14:20Z -> first local refill 03:27:56Z = 816 s; no hub-window end is relayed, so no hub-side lag is computable. Only 8 of the 15 cycle483 refill seats are visible as branches in this clone; the other seven seats' rows are in other worktrees (unscanned here), and seat attribution is readable only for this row (git38, refill #7 of 8 locally, from the brief).

### Census through the HEAD freeze (tier M, predecessor form, at HEAD `535812ecd`)

The predecessor census form (first-parent `SL-GOAL study` commits since 2026-12-11T00:03:33Z, gap >=60 s), extended from the wave-52b freeze (`studies/git38-verdict-wave52b-ordering-1214.md:130-140`, 2026-12-15):

| Measure | Wave-52b freeze (01:43:42Z) | This row (03:44:05Z freeze) |
|---|---:|---:|
| Row commits (`SL-GOAL study`, first-parent, since 2026-12-11T00:03:33Z) | 1567 | 1674 |
| Flip trains (gap >= 60 s) | 202 | 210 |
| n=1 / n=2 | 36 / 20 | 37 / 20 |
| n<=2 share | 56/202 = **27.72%** | 57/210 = **27.14%** |
| Median train size | 5 | 5 |
| Multi-row trains | 166 | 173 |
| Median span (multi-row) | 43 s | 43 s |
| Min / max span | 1 s / 407 s | 1 s / 407 s |
| Multi-row trains with span <= 3 s | 7/166 = 4.22% | 7/173 = 4.05% |

The 107 row commits after the wave-52b freeze land in 8 trains, and the day-level n<=2 share moves 27.72% -> 27.14% - flat. Wave-61 (n=15) sits above the median train size 5, not in the readability tail; its 105 pairs are computable but one pair flip is 0.019 of whole-train tau and 0.095/0.071 of a half tau, which is why this second-cohort read leads with halves and pool rather than the point taus.

## Findings

1. **The wave-61 batch is identifiable in-clone by seat-set match, and its hub leg is NIC.** The 15 squashes at 03:13:53-03:14:20Z carry exactly the brief's 15 zero-open seats (one row per seat), author == committer 15/15, 1 file each 15/15, isolated 841 s (SL-GOAL) / 288 s (any first-parent) before and 878 s (SL-GOAL) after at HEAD `535812ecd`. This brief relays no aggregate landed window, so - unlike wave-52b - no posting-leg bracket is computable; per-row hub order is unassigned 15/15 and committer order must never be quoted as hub order.
2. **No key orders landed position across the whole batch - the first half is null and the pool is near-null.** Filed +0.295 (68/37) and seat +0.352 (71/34) whole-train, but first-half filed -0.048 (10/11) and seat +0.048 (11/10) against second-half +0.643 (23/5) and +0.786 (25/3); pooled night incl. wave-61 filed +0.047 (723/658) / seat +0.070 (739/642), excl. +0.027/+0.047. The whole-train signs are between-half and within-one-train artifacts, refuted inside the batch's own first half at 21 readable pairs - not a small-n excuse.
3. **Proxy age is pure cohort arithmetic in wave-61: the two cohort age ranges are disjoint.** Cycle477 ages 2757-2783 s (median 2772.5 s) and cycle478 ages 2172-2200 s (median 2199 s) do not overlap (557 s gap), because the cohorts were filed 557-600 s apart inside a 27 s train. Proxy-age desc (-0.126 whole, -0.238/+0.308 halves) re-measures cohort interleaving, and it collapses to -0.011 when the single youngest row (git48, pos2) is dropped. True READY age is NIC (`burst/supervisor.py:102-106`).
4. **Cycle asc (+0.160) is tie mass: 55/105 pairs tie, non-tie adjacent pairs split 4/8, halves disagree (-0.200/+0.333), and 0/2 cohorts are contiguous** (cycle477 lands at 1,3,4,6,7,8,9,10,13,15; cycle478 at 2,5,11,12,14). Fill asc (-0.160) is the same reading negated by construction on a two-tag set. A cohort-block or cycle-block landing rule would have mispredicted positions 2, 5, 11, 12 and 14 in this very train.
5. **Composition is publishable where order is not, and wave-61's composition is extreme in its tightness.** 15 rows from 2 filed cohorts (600 s filed spread, filed within 25 s and 12 s) drained inside a 27 s train (gaps thirteen 2 s, one 1 s; median gap 2.0 s, condensation 1.93 s/commit - the tightest large train in the series); proxy-age median 2768 s, bands carried 15/15, fresh/old/ancient 0/15; no train seat in the brief's doubles list. "A 15-row backlog drain, 0/2 cohorts contiguous, first half null on filed/seat" is a per-batch fact; "oldest first" (-0.126 desc) and "seats ascend" (+0.352) are not laws.
6. **The tip clock - the only key ever exact in this series - is NIC 0/15 here, at a later freeze than any predecessor.** Tip-FIFO was batch-exact at wave-53 (8/8) and subset-exact at wave-49 (10/13) and wave-55 (6/8); wave-57 read 0/25 at ~8 min, wave-60 read 10/25 at ~15 min, and wave-61 reads 0/15 by both ref methods at ~30 min after its train. Wave-61 therefore neither confirms nor refutes FIFO; it proves tip readability is a clone-state property that can be zero at n=15 half an hour out, so every future ordering claim must print readable-n at measurement time.
7. **Dispatch and landed clocks remain different clocks, and only the local refill slice is seat-readable here.** The 8 visible cycle483 refill branches (03:27:56-03:28:07Z, span 11 s, median gap 2.0 s) follow the git train end by 816 s; seat attribution is NIC for the other refill seats in this clone (7 of 15 unscanned). Neither clock is a seat-speed signal; both are queue artifacts. The census is flat since the wave-52b freeze (n<=2 share 27.72% -> 27.14% at 210 trains, median size 5 and median span 43 s unchanged), so wave-61's tightness is a train property, not a population drift.

## Ranked recipe (first = do first; deciding numbers)

| Rank | Rule | Deciding numbers |
|---|---|---|
| 1 (WINNER) | **Report every batch at batch level with readable-n printed for every clock (tips x/n, true READY x/n, hub per-row x/n and hub window relayed y/n), publish whole-train taus only beside their halves, drop-extremes and pooled sign, and flag `per-row hub order: unassigned` whenever per-row hub seconds are NIC.** Scan tips first where they survive; where readable-n = 0 (wave-61: 0/15) state the tip verdict as NIC, never imputed from a prior wave; where no hub window is relayed (wave-61) state the leg as NIC, never bracketed from a comparator band. | Wave-61: n=15, span 27 s (gaps median 2.0 s), isolation 841 s / 878 s (SL-GOAL) at HEAD `535812ecd`; filed +0.295 whole vs halves -0.048/+0.643, seat +0.352 vs +0.048/+0.786, age-desc -0.126 vs -0.238/+0.308 (105 pairs whole, 21/28 per half, tier M/D 2026-12-15); pooled incl. filed +0.047 / seat +0.070; tips NIC 0/15, true READY NIC 15/15 (`burst/supervisor.py:102-106`), hub window relayed 0/1, hub order unassigned 15/15 - rule 1 is the only reading consistent with all of these. |
| 2 | **Name a batch by seat-set match + isolation (quote both the any-commit and SL-GOAL isolations when a non-row commit intervenes), and keep tier-B relayed values beside tier-M measured values (never merged); where no window is relayed, print the leg NIC instead of a band.** | Wave-61: seat set = brief's 15 zero-open seats exactly (one row per seat), isolation 288 s before (Feed `4379a4c81`) / 841 s (prev SL-GOAL `0e65fc7b4`), 875 s / 878 s after; hub window not relayed (tier B absent) vs wave-52b's relayed window giving [128,163] s (`studies/git38-verdict-wave52b-ordering-1214.md:109`, 2026-12-15) - the contrast is the rule: a band exists only where a window was relayed. |
| 3 | **Report filed/seat/age/cycle as a joint null with conc/disc, ties, halves, drop-extremes and the pooled sign; flag key-collinearity (here: disjoint cohort proxy-age ranges) and cycle tie mass before quoting any tau.** | Wave-61: filed +0.295 (68/37), seat +0.352 (71/34), age-desc -0.126 (45/58, 2 ties; -0.011 on drop-youngest), cycle +0.160 on 105 pairs with 55 ties and adjacent 4/8; drop-both filed +0.513 / seat +0.590 (signs drop-stable, half-refuted); pooled excl. wave-61 filed +0.027 / seat +0.047; signs flip across waves 49/53/55/57 (2026-12-14/15). |
| 4 | **Stamp per-row READY/LANDED seconds and the pass id where the note is published, and relay per-row seconds plus the aggregate window (not only the seat list) in every refill brief - the only fix for the ordering question; hub rows already carry READY/FIX/LANDED timestamps (brief), so publish them into the clone at flip time.** Keep dispatch and landed clocks separate; stamp each row with its fill cohort and report tip readability at measurement time, never a position as a seat verdict. | `notes_of` drops the event `at` (`burst/supervisor.py:102-106`, read 2026-12-15); Clock A NIC 15/15, Clock B NIC 15/15 (0 refs name any wave-61 row id), hub window relayed 0/1 in this brief; local refill train 03:27:56-03:28:07Z (8 refs visible, gaps 2,1,2,1,2,2,1 s, span 11 s, seat attribution NIC except this row git38 #7 locally; lag 816 s from git-train end; 7 of 15 refill seats unscanned, 2026-12-15). |
| 5 (REJECTED) | **Enforce oldest-filed-first, seat-ascend drain, cohort-block or cycle-block landing order; merge proxy age into READY age; bracket a hub leg from a comparator band when no window was relayed; or quote committer order as hub order.** | Filed/seat first halves are null (-0.048/+0.048 on 21 pairs) against whole-train +0.295/+0.352; pooled night excl. wave-61 filed +0.027 / seat +0.047; proxy-age ranges are disjoint by cohort (2772.5 vs 2199 s medians) so age order is cohort order; cycle478 lands at pos2 before nine cycle477 rows (0/2 cohorts contiguous, 55/105 cycle pairs tie); tips NIC 0/15 so no FIFO shortcut exists for this batch either; hub window relayed 0/1 so any leg number would be invented. |

Winner: rule 1. It is the only rule that survives wave-61 intact: tips are NIC here (whereas they decided waves 49/53/55), no hub window was relayed (whereas wave-52b could bracket), and the batch's own first half plus the pooled night refuse its whole-train taus - so the batch can only be reported as a queue drain with its halves, its cohort composition (0/2 contiguous, disjoint age ranges) and its readable-n printed, predicting no row's position from filed, seat, age or cycle. Rules 2-4 are its reporting discipline; rule 5 is rejected on this batch's own halves and pool.

Measurable check for the winner (DONE WHEN for its follow-up): at the next brief emptied-seat list, the lander/retro output scans first-parent git for the contiguous train whose seat set matches the list exactly, prints per train `n, span, gaps, median gap, tip readable x/n (both methods), tip tau + readable-adjacent x/(x-1) or NIC, filed/seat/age/cycle conc/disc/tau whole + halves + drop-extremes, cohort contiguity x/n, hub window relayed y/n (verbatim) with leg bracket or NIC, pooled-night sign incl./excl., READY-age readable x/n`, flags `hub order: unassigned` whenever per-row hub seconds are NIC, and a recomputation from git at that HEAD reproduces the committer table exactly. If tips ever read < +1.000 on a fully readable batch, the tip-FIFO branch of rule 1 falls back to rule 3's joint-null reporting for that batch (as here, at readable-n = 0).

## Limits / unscanned scope

- **True READY->LANDED per row is NIC for this batch, and no hub window was relayed at all.** Per-row READY/FIX/LANDED note seconds are not in this clone (`burst/supervisor.py:102-106` drops the event `at`, re-read 2026-12-15), so Clock A order and true READY-age order are untested; and this brief relays no aggregate window, so even the permutation-invariant bracket that wave-52b and wave-57 could compute is NIC here. Filed (tier D), proxy age (Clock P, construction-confounded) and cycle (tagged 15/15) are the only per-row clocks measured. Proxy age is not a READY second.
- **All 15 builder tips are NIC at this freeze, and tip survival is a clone-state property.** Tips were readable 10/25 at wave-60's freeze (~15 min, `studies/git17-verdict-cluster-timing-wave60-1214.md:106-108`, 2026-12-15) and 0/25 at wave-57's (~8 min), but 0/15 here at ~30 min by both methods (measured 2026-12-15). Rule 1's tip branch therefore rests on prior waves' readable subsets (24 rows across waves 49/53/55, `studies/git38-verdict-wave57-ordering-1214.md:195`, 2026-12-15), and this batch adds zero tip rows to that base - selective survival may hide exactly the batches that could refute FIFO.
- **The first-cohort sibling read is absent in this clone.** `studies/git35-verdict-wave61-ordering-1214.md` has no file and no commit at HEAD `535812ecd` (measured 2026-12-15) and is in flight in a parallel cycle483 seat; any hub window relayed in git35's brief, and git35's first-cohort taus, are NIC here and are neither quoted nor contradicted. If git35's brief relayed a window, this second-cohort read's hub-leg NIC is a brief-asymmetry fact, stated as such, not a claim that no window exists on the hub.
- **Isolation before is quoted two ways because a non-row commit intervenes.** Previous first-parent commit is the Feed `4379a4c81` at 03:09:05Z (288 s before the train); previous SL-GOAL row-commit is 841 s before. A reader quoting only the 288 s figure would understate SL-GOAL isolation; both are printed wherever isolation is used.
- **Halves are 21 and 28 pairs.** At n=15 (105 pairs) one pair flip moves a whole-train tau by 0.019 and a half tau by 0.095 (first) / 0.071 (second); the first-half null readings (-0.048/+0.048, each one pair from zero) are reported as conc/disc and used to *reject* whole-train claims, never promoted to half-train laws.
- **Refill seats are mostly unscanned in this clone.** Eight of fifteen cycle483 branch refs are visible locally (03:27:56-03:28:07Z); the other seven refill rows live in other worktrees, and seat attribution is brief-readable only for this row (git38). No seat-ascending rate is claimed for wave-61 refill.
- **Doubles and blocked confounds at probe time (tier B).** No wave-61 seat appears in this brief's doubles list, but four train seats (git1, git9, git34, git40) appear in its blocked15 seat list; probe claimed32/todo9/blocked15 and scoped landed >=2043 are floors/relays at probe, and no seat-level speed arithmetic is done on them in this file. The blocked15 rows themselves are cited, not edited.
- **Post-filing trains sit inside the pooled night.** The 03:28:58Z (n=10) and 03:43:52Z (n=6) SL-GOAL trains start after this row's filed instant (03:28:06Z, tier D) and are readable only because measurement ran at HEAD `535812ecd`; they are labelled in the pool statement. Excluding wave-61 from the pool moves filed +0.047 -> +0.027 and seat +0.070 -> +0.047, no sign change.
- **n=15 is one train on one morning (2026-12-15).** No lineage, day or era re-census was run (allocation: gap-only, wave slice only). The brief's do_not_repeat note records no veto.
- **Filed decode is tier D; ages inherit any row-id decode error.** All 15 decodes are for rows named in git commit subjects, so no decode is inferred for any unrelayed row.
- **Sibling readings are separate allocations, cited not duplicated.** The other fourteen cycle483 studies (git1, git4, git5, git6, git7, git9, git31, git32, git33, git34, git35, git37, git40, git48) measure their own clocks over this and neighbouring trains; this file measures ordering only. Prior fills in flight (wave-60 and earlier) are cited, not re-measured.
- **No wave-61 lander unscanned.** The burst lander implementation is not in this repo; `superleader/landing_queue.py` (enqueue appends :371,376, dequeue `pop(0)` :480, no sort in module) is the in-repo stored-order mechanism only, re-read 2026-12-15. Whether the external lander sorts by a key this clone cannot see is unscanned - and with tips NIC 0/15 and no hub window relayed, even the observed drain order cannot be attributed here.
- **No claim, no READY, no seat score.** The clone carries no claim clock, READY second, or seat-score field (`burst/supervisor.py:102-106`), so a seat-speed versus queue-position comparison cannot be tested; rules 1-4 are reporting discipline, not a proven speed law.
- **Census is git-clock trains, not hub flips.** Clustering row commits at gap >=60 s splits hub batches that fall silent longer and merges flips closer than 60 s, so 210 is a context measure, not a hub-flip count.

## Sources (dated; reference date 2026-12-15)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's brief (fill15 cycle483, allocation git38 verdict-wave61-ordering-b): 15 replacement studies for seats emptied by routing-out/lease-expiry with no git landing since BASE (git1,4,5,6,7,9,31,32,33,34,35,37,38,40,48; limit100-verified); probe claimed32/todo9/blocked15; doubles git2,10,13,14,16,17,18,19,20,21,24,27,36,39,42; blocked15 rows / 14 seats cited not edited (git1,2,9,10,13,14,16,19,21,24,27,34,40,42 HELP originals); scoped landed >=2043; prior fills in flight, gap-only vs theirs; **no aggregate landed window relayed** | 2026-12-15 | tool (row brief) | Batch seat set, probe, doubles, blocked list, hub-leg NIC |
| S2 | `git log --first-parent` at HEAD `535812ecd` (committer 2026-12-15T03:44:05Z): 15 contiguous row-commits 03:13:53-03:14:20Z (`1437729e9`..`6c150cb66`), author==committer 15/15, gaps thirteen 2 s + one 1 s, isolation before 288 s (Feed `4379a4c81` 03:09:05Z) / 841 s (prev SL-GOAL `0e65fc7b4` 02:59:52Z), after 875 s (`7245f39de` 03:28:55Z) / 878 s (next SL-GOAL `a9327df5c` 03:28:58Z); `git show --name-only` per commit: exactly 1 file 15/15; census 1674 SL-GOAL commits since 2026-12-11T00:03:33Z / 210 trains / n<=2 57/210 / median size 5 / median multi span 43 s / max 407 s; night pool 15 trains / 175 rows incl. wave-61 | 2026-12-15 | tool (git measurement) | All tier-M times, gaps, cohorts, taus, census, pool |
| S3 | `git log --all --grep=<row>` + `git for-each-ref refs/heads/burst/t_<row>` for all 15 row ids at HEAD `535812ecd` -> squash only, no ref, tips readable 0/15 by both methods; `git log --all --grep=wave61` / `--grep=wave-61` -> 0 lines; local refill refs `burst/t_2612150327561da363`, `...032758485796`, `...032759242fe0`, `...032801750762`, `...032802f018df`, `...032804ee78ff`, `...032806916499` (this row), `...032807aaa942` | 2026-12-15 | tool (git measurement) | Tip NIC, slug-free, refill scope |
| S4 | Row-id decode for the 15 batch rows and the local refill branch names (tier D; e.g. `t_261215032806916499` -> 2026-12-15T03:28:06Z; method `tests/test_fill23_claim_to_land_1210.py:147-149`, 2026-12-11) | 2026-12-15 | tool (decode) | Filed times, proxy ages, refill train |
| S5 | `studies/git38-verdict-wave57-ordering-1214.md` (2026-12-15; wave-57 n=25 train 02:29:14-02:31:25Z, tip table :78-85, concordance+halves :89-104, cohort confound :35, drop lesson :112, sign table :131-139, refill form :155-167, readable-base count :195) and `studies/git38-verdict-wave52b-ordering-1214.md` (2026-12-15; second-cohort form, halves :76-79, pool refutation :101, relay band [128,163] s :109, census baseline :130-140) | 2026-12-15 | method | Predecessor method, second-cohort form, cross-wave comparators |
| S6 | `studies/git17-verdict-cluster-timing-wave60-1214.md` (2026-12-15; cluster rule :25, land-train CV/gaps :72, carrier tips 10/25 both methods :34,106-108, neighbouring trains incl. the following 03:13:53Z train :33) and `studies/git17-verdict-cluster-timing-wave49-1214.md` (2026-12-15; dated leg band [126,208] s :85) via `studies/lander-wave-batching-1210.md` (2026-12-11) | 2026-12-15 | method | Cluster rule, tip-survival comparators, leg-band contrast |
| S7 | `tests/test_git2_batch_landed_order_1214.py` (2026-12-14; tau formula :349, proxy discipline :128-134) | 2026-12-14 | method | Tau formula, proxy-label discipline |
| S8 | `burst/supervisor.py` (`notes_of` drops event `at`, :102-106) and `superleader/ready_note.py` (READY :96-97, LANDED :98-99, FIX :102-103), re-read 2026-12-15; `superleader/landing_queue.py` (enqueue :371, append :376, dequeue `pop(0)` :480), re-read 2026-12-15 | 2026-12-15 | tool | Why true READY/LANDED seconds are NIC; verdict vocabulary; FIFO mechanism |
| S9 | `tools/study_freshness_check.py` (60-day tool / 2-year method classes; present in `tools/`, `tools/test_study_door.py` absent, measured 2026-12-15) | 2026-12-15 | tool | Dated-source discipline, form note |
| S10 | `datetime` stdlib - leg decomposition, gap, span and tau arithmetic | 2026-12-15 | proven math (any age, named and excluded from the tally) | Order arithmetic |

Dated tally: S1-S9 = 9 dated sources; 1 dated 2026-12-14 (S7) and 1 dated 2026-12-11 via S6, the rest dated 2026-12-15 - all inside the 60-day tool threshold at reference date 2026-12-15.

## CHECK

Brief CHECK: `test -f studies/git38-verdict-wave61-ordering-b-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git38-verdict-wave61-ordering-b-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git38-verdict-wave61-ordering-b-1214.md --today 2026-12-15` (expect exit 0, no STALE line).

Scope: this row's committed diff is only `studies/git38-verdict-wave61-ordering-b-1214.md`; the harness `opencode.json` edit is restored and never staged.

CHECK output (measured, not claimed; checker sub-agent run, 2026-12-15, in this worktree):

- Brief CHECK: exit 0 (`BRIEF_OK`); dated-line count 69 at the checker run (checker sub-agent run, 2026-12-15); `python3 -m pytest -q` last line `5727 passed, 4 skipped, 409 xfailed in 130.20s (0:02:10)`.
- Freshness: exit 0; output `studies/git38-verdict-wave61-ordering-b-1214.md: dated=27 oldest=2026-12-11 reference=2026-12-15`, no STALE line (oldest date is the 2026-12-11 `studies/lander-wave-batching-1210.md` citation via S6, inside the 60-day tool threshold).
- Independent git re-verification at HEAD `535812ecd` (checker sub-agent, same run): 15 first-parent row-commits 03:13:53-03:14:20Z with seats git5, git48, git7, git6, git31, git1, git40, git4, git9, git32, git33, git37, git34, git38, git35 in that order and exactly this study's shas (15/15 match); filed tau +0.295 (68/37) and seat tau +0.352 (71/34) recomputed; per-row `git log --all --grep=<row>` count 1 (the squash itself) for all 15 rows - tips readable 0/15.
- `git status --porcelain` before restore, verbatim: ` M opencode.json` (pre-existing harness session config, present before this row's first edit) and `?? studies/git38-verdict-wave61-ordering-b-1214.md`; `opencode.json` is restored before commit and never staged, so the committed diff is this study file only.

## FILES

studies/git38-verdict-wave61-ordering-b-1214.md (new, only changed file)

---

*Study conducted 2026-12-15 on the 2026-12-15 wave-61 batch, reference date 2026-12-15.*
