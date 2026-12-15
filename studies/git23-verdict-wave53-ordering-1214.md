# git23 verdict-wave53-ordering 1214: verdict ordering inside the wave-53 landing batch (git train 2026-12-15T01:28:40-01:28:53Z, hub window 2026-12-15T01:30:59-01:31:17Z, 8 rows)

Study date: 2026-12-15

Slug: `git23-verdict-wave53-ordering-1214` · Seat: git23 · This row: `t_261215013729ddce68` (SL-GOAL fill8 cycle472; allocation git23 verdict-wave53-ordering; filed 2026-12-15T01:37:29Z by row-id decode, tier D) · Scope: for the 8 rows whose seats emptied when they landed (git21, git22, git23, git24, git25, git26, git29, git30; tier B brief), analyze the ordering inside the wave-53 batch: what predicts a row's landed position - builder-tip (carrier arrival) time, true READY age, filed time, seat, or dispatch cohort - and which reporting rule keeps a queue position from being read as a seat-speed verdict. Deliverable: this file only - question, method (row sets + time fields, bands), results table (n + medians/rates), ranked recipe with deciding numbers, limits/unscanned scope, >=5 dated citations.

FILES: studies/git23-verdict-wave53-ordering-1214.md (new; this file only)

Stand-down (measured 2026-12-15 before this write): `test -e studies/git23-verdict-wave53-ordering-1214.md` -> ABSENT; `git log --all --oneline -- studies/git23-verdict-wave53-ordering-1214.md` -> 0 lines; `git log --all --grep=wave53` and `--grep=wave-53` (case-insensitive) -> 0 lines (measured 2026-12-15); no file in `studies/` carries the slug `verdict-wave53-ordering` (the cycle472 sibling wave-53 studies for git21, git22, git24, git25, git26, git29, git30 are separate allocations, cited not duplicated). The pre-existing harness `opencode.json` modification (present before this row's first edit, measured 2026-12-15) is outside this brief, is restored before commit, and is never staged.

## STUDY note (FIRST-GO, written before the first body line)

- **ASKS:** One new file answering, with dated evidence and a ranked rule: inside the wave-53 batch (8 rows; seats git21, git22, git23, git24, git25, git26, git29, git30 emptied at landing, tier B; git train measured 2026-12-15T01:28:40Z-01:28:53Z, tier M; hub window relayed 2026-12-15T01:30:59Z-01:31:17Z, tier B), what orders a row's landed position - builder-tip arrival, true READY age, filed time, seat, or dispatch cohort - and how must the fleet report that order so a queue slot is never quoted as a seat verdict? Deliverable: this file only - question, method (row sets + time fields, bands), results table (n + medians/rates), ranked recipe with deciding numbers, limits/unscanned scope, >=5 dated citations.
- **BEST:** Extend, do not rebuild. Method, clock tiers and cross-wave null discipline are owned by this seat's predecessors `studies/git23-verdict-wave50-ordering-1214.md` (2026-12-15; wave-50 n=10 train 00:43:57-00:44:16Z, filed +0.111 / age-asc +0.091 / seat -0.378, tips NIC 10/10, no hub window relayed), `studies/git23-verdict-wave45-ordering-1214.md` (2026-12-15; wave-45 n=12, filed +0.242 / age-asc -0.121 / seat +0.182), `studies/git23-verdict-wave30-ordering-1214.md` (2026-12-14; wave-30 n=7, filed +0.444 / age-asc -0.238 / seat -0.333), `studies/git23-verdict-wave7-ordering-1214.md` (2026-12-14; wave-7 n=15: filed +0.058, seat +0.058) and `studies/git23-verdict-wave20-ordering-1214.md` (2026-12-14; wave-20 n=5: filed -0.200, seat 0.000), with carrier-tip readings from `studies/git17-verdict-cluster-timing-wave49-1214.md` (2026-12-15; wave-49 tips readable 10/13, tip order == land order). Gap owned here: wave-53 is the first wave in this series with builder tips readable 8/8 AND a hub window relayed, so tip-FIFO can be tested directly instead of inferred - and it holds exactly (tip tau +1.000, below).
- **DATA:** Measured 2026-12-15 in this worktree at HEAD `a9c39d3` (committer 2026-12-15T01:28:53Z; `origin/main` == HEAD, local `main` stale at `a2009ec` 2026-12-15T01:00:15Z): first-parent `git log` gives 8 contiguous row-commits 01:28:40-01:28:53Z whose seats are exactly the brief's 8 (tier M); author time == committer time 8/8 (tier M); builder branch tips readable 8/8 (`burst/t_<row>` refs exist for all 8, tier M); filed times decode from row ids (tier D); hub window 01:30:59-01:31:17Z, probe claimed11/todo33/blocked15, scoped landed >=1951 (8 new since 2026-12-15T01:22:23Z) are tier B (this row's brief, cycle472). Per-row READY/FIX/LANDED note seconds are NIC (`burst/supervisor.py:102-106` `notes_of` drops the event `at`).
- **PLAN:** (1) stand-down above; (2) fix the batch as the 8 contiguous first-parent row-commits at 01:28:40-01:28:53Z and verify seat-set match against the brief's emptied-seat list and isolation before; (3) tabulate per-row filed (D), builder tip (M), commit (M), proxy age, seat, cohort; (4) concordance of tip-asc / filed-asc / proxy-age-asc / seat-asc against committer order plus cohort contiguity, halves and drop-extremes sensitivity; (5) hub leg bracket from the relayed window, permutation-invariant, never per-row hub order; (6) measure the two intervening land clusters (00:58:43 and 01:13:43 trains) as computed comparators and the cycle472 refill train (tier D) as the separate dispatch clock; (7) reconcile against waves 2/7/20/28/30/32/34/45/49/50; (8) ranked recipe by deciding numbers; (9) brief CHECK + freshness + full suite via checker sub-agent; (10) commit only this file by explicit path, harness `opencode.json` restored and never staged.
- **DONE-10/10:** (1) file exists with question, method (row sets + time fields, bands), results table (n + medians/rates), ranked recipe with deciding numbers, limits/unscanned scope; (2) >=5 dated citations, all 2026-12-11..2026-12-15 inside the 60-day tool threshold at reference date 2026-12-15; (3) the committed diff is this one new study file only - `git status --porcelain` before restore lists it plus the pre-existing harness `opencode.json` modification, which is restored before commit and never staged; (4) brief CHECK exit 0 and `python3 -m pytest -q` green with its last line recorded; (5) every number traces to a named commit sha + committer time, a row id + decode, or a dated cited source - nothing imputed.

Form note: the kit preamble names `tools/test_study_door.py` as the FIRST-GO check; that path does not exist in this clone (measured 2026-12-15: `tools/` holds `study_freshness_check.py` only, as at wave-50), so no door pass is claimed and FIRST-GO is discharged by this embedded note, as in the seat's landed wave-50 study (2026-12-15).

## Question

For the 8 rows the brief lists as emptied seats git21, git22, git23, git24, git25, git26, git29, git30 in the wave-53 batch (landed at hub 2026-12-15T01:30:59Z-01:31:17Z, proofs PASS, tier B; probe claimed11/todo33/blocked15, scoped landed >=1951 with 8 new since 2026-12-15T01:22:23Z, all tier B, 2026-12-15) - what predicts a row's position inside the batch: builder-tip arrival (the carrier commit that reached the branch before landing), a verdict signal (true READY age, oldest first?), filed time, seat, or dispatch cohort? A "verdict" here is the kit's own note vocabulary - READY/FIX at the gate, LANDED at the hub (`superleader/ready_note.py:96-103`, re-read 2026-12-15); a git commit exists iff the row LANDED, so the git clock times LANDED verdicts only. Bands, fixed before results (2026-12-14/15, predecessor bands): dispatch cohort (fill cohort from each landing subject; filed cohort from row-id decode), age bands (fresh <20 min, carried 20-60 min, old 1-5 h, ancient >5 h), cluster = maximal run with successive gaps <=120 s (`studies/lander-wave-batching-1210.md` rule via `studies/git17-verdict-cluster-timing-wave49-1214.md:25`, 2026-12-15).

## Method

Five clocks plus two bounds, never conflated (all UTC; tier M = measured in-clone git, tier B = brief/hub relayed, tier D = row-id decode, tier NIC = not in clone):

- **Batch definition (tier M + B):** the 8 contiguous first-parent row-commits 2026-12-15T01:28:40-01:28:53Z at HEAD `a9c39d3` (HEAD == `origin/main`, measured 2026-12-15; local `main` still stale at `a2009ec`) whose seats are exactly the brief's emptied list (git21, git22, git23, git24, git25, git26, git29, git30). Named wave-53 by that seat-set match plus the brief's allocation and relayed hub window, never by train position alone (the wave-49 discipline, `studies/git17-verdict-cluster-timing-wave49-1214.md:31-33`, 2026-12-15). Isolation before: previous first-parent commit `5cd2387` (git35) 01:14:04Z, 876 s before the train. Isolation after: NIC at this HEAD - the wave-53 train's last commit `a9c39d3` is HEAD itself, so no next first-parent commit exists in this clone to bracket the right side (censored, not asserted infinite).
- **Committer order (tier M, primary):** first-parent committer time of the 8 squashes. The only measured per-row landed order in-clone; used as a proxy for landed (judge) order, labelled as such - the git2 discipline (`tests/test_git2_batch_landed_order_1214.py:128-134`, 2026-12-14, via `studies/git23-verdict-wave50-ordering-1214.md:30`, 2026-12-15). Author time == committer time 8/8, so the committer clock is the lander's squash time, not a builder clock.
- **Builder-branch tip time (Clock B):** committer time of the final non-squash branch-tip commit naming the row (`git log --all --grep=<row>`; the `burst/t_<row>` ref tip). Readable 8/8 for wave-53 - the first wave in this series where no row's tip is NIC (wave-50 was 0/10, `studies/git23-verdict-wave50-ordering-1214.md:33,160`, 2026-12-15). Tip time is a carrier-arrival proxy, never a READY-note second.
- **Filed time (tier D):** row-id decode, chars 2-13 as YYMMDDHHMMSS UTC. Corroborated by the fill tag in every landing subject (fill10-cycle469, 8/8).
- **Proxy age (Clock P):** `filed->commit` seconds per row. An upper bound for true READY age (it contains claim+build+tip legs), never labelled READY age itself. Construction-confounded inside a tight train: age = commit - filed, so its ordering is arithmetic on the other two clocks, not an independent signal (deciding section below).
- **True READY->LANDED (Clock A):** NIC for this batch - per-row READY and LANDED note seconds are not in this clone (`burst/supervisor.py:102-106` drops the event `at`, re-read 2026-12-15). Hub LANDED exists only as the aggregate relayed window (tier B); per-row hub seconds and per-row hub order are NIC.
- **Order measure:** pairwise concordance inside the set (earlier-landed should carry the smaller key for tip/filed/age/seat asc). At n=8 there are 28 pairs; tau = (conc-disc)/(conc+disc), plus adjacent-pair monotonicity, position halves, and drop-extremes sensitivity.
- **Relay bound:** posting leg = [last land -> first verdict, first land -> last verdict] (the wave-49 bracket definition, `studies/git17-verdict-cluster-timing-wave49-1214.md:38,85`, 2026-12-15). Any land<->verdict pairing falls inside the bracket, so it is exact without per-row hub seconds; it never assigns a per-row hub second or order.
- **Dispatch clock:** filed times (D) of the cycle472 replacement rows that refilled the emptied seats (this row filed 01:37:29Z; sibling row ids read from local branch names), measured as the only ordering clock fully readable for the refill side of wave-53.

## Results

### Batch rows in committer order (tier M/D, measured 2026-12-15, HEAD `a9c39d3`)

| Pos | Seat | Row | Filed (D) | Builder tip (M) | Commit (M, UTC) | Proxy age (s) | Cohort / lane |
|---:|---|---|---|---|---|---:|---|
| 1 | git30 | t_2612150102243aa2ad | 2026-12-15T01:02:24Z | 01:15:59Z `2b56345` | 01:28:40Z `0a77b76` | 1576 | fill10-cycle469 / fix-landed-recovery-wave50 |
| 2 | git26 | t_2612150102218ddbab | 01:02:21Z | 01:16:14Z `44a4529` | 01:28:42Z `c63519b` | 1581 | fill10-cycle469 / squash-share-wave50 |
| 3 | git25 | t_261215010219e94a17 | 01:02:19Z | 01:17:28Z `0e355e7` | 01:28:44Z `80d9e47` | 1585 | fill10-cycle469 / seat-wave50-pace |
| 4 | git22 | t_261215010214971df4 | 01:02:14Z | 01:17:36Z `18fce11` | 01:28:46Z `612dd89` | 1592 | fill10-cycle469 / claimed-to-land-cycle-time-wave50b |
| 5 | git24 | t_261215010217b5b165 | 01:02:17Z | 01:17:50Z `467e4dd` | 01:28:48Z `e1bb5ef` | 1591 | fill10-cycle469 / ready-to-land-speed-wave50 |
| 6 | git21 | t_261215010213d1f1dc | 01:02:13Z | 01:19:05Z `14e806f` | 01:28:50Z `69d7328` | 1597 | fill10-cycle469 / blocked-seat-recovery-wave50 |
| 7 | git23 | t_261215010216738059 | 01:02:16Z | 01:19:50Z `d3c5886` | 01:28:51Z `9d99ba0` | 1595 | fill10-cycle469 / verdict-wave50-ordering |
| 8 | git29 | t_26121501022264f4da | 01:02:22Z | 01:20:05Z `3eb5d5a` | 01:28:53Z `a9c39d3` | 1591 | fill10-cycle469 / fix-to-landed-wave50b |

Batch shape (2026-12-15): a single 13 s train, 01:28:40-01:28:53Z, adjacent gaps 2,2,2,2,2,1,2 s (median 2.0 s, mean 1.86 s, condensation 13/7 = 1.86 s/commit); one cluster at the <=120 s rule (max gap 2 s), so no straggler leg. The train is isolated by 876 s before (previous `5cd2387` git35 at 01:14:04Z); isolation after is censored at HEAD (the train's last commit is HEAD itself).

Proxy ages (2026-12-15): median 1591.0 s (26.5 min), mean 1588.5 s, range 1576-1597 s - a spread of only 21 s (1.013x). Age bands: carried 20-60 min 8/8, fresh 0/8, old 0/8, ancient 0/8. Filed times span only 11 s (01:02:13-01:02:24Z, 1.6 s/row) against a 13 s train and a 246 s tip spread - filed, tip and commit clocks run on three different scales in this batch, which is what makes their concordances separable here (and what makes proxy age, a difference of two of them, construction-determined).

### Builder tips: arrival order == landed order, exactly (2026-12-15)

| Measure | Value (n=8) |
|---|---|
| Tip-asc tau vs committer order | **+1.000 (28 conc / 0 disc / 0 tie), adjacent 7/7** |
| Tip span (first to last tip) | 246 s (01:15:59-01:20:05Z), gaps 15,74,8,14,75,45,15 s |
| Filed->tip (build/arrival leg) | 815-1063 s, median 927.5 s, strictly increasing with landed position |
| Tip->commit (queue wait proxy) | 528-761 s, median 664.0 s, ratio 1.44x, strictly decreasing with landed position (tau -1.000 for asc) |
| Subset robustness | tip tau stays +1.000 in both halves and under drop-extremes (any subsequence of a strictly monotonic sequence is monotonic) |

Wave-53 is the first batch in this series where the tip clock is readable for every row, and the lander drained the queue in exact tip-arrival (FIFO) order: the earliest tip (git30, 01:15:59Z) squashed first (01:28:40Z) after the longest wait (761 s), and the latest tip (git29, 01:20:05Z) squashed last (01:28:53Z) after the shortest wait (528 s). This is the in-repo stored-order mechanism made visible: enqueue appends (`superleader/landing_queue.py:371`, read 2026-12-15) and dequeue is `pop(0)` FIFO (`superleader/landing_queue.py:480`, read 2026-12-15). The same tip-order == land-order equality holds in the two other recent batches where tips survive: wave-49 readable tips 10/13 in exact land order (`studies/git17-verdict-cluster-timing-wave49-1214.md:87-102`, 2026-12-15) and the intervening 01:13:43 train readable tips 4/6, tau +1.000 on 6 pairs (computed here, tier M, 2026-12-15). Tip readability is selective - wave-50 tips were 0/10 and the intervening 00:58:43 train's are 0/25 (refs pruned by 2026-12-15) - so the FIFO claim rests on 8 + 10 + 4 = 22 readable rows across three batches, not on the full census.

### Concordance: filed and seat are the same key here; proxy age is arithmetic (2026-12-15)

| Key (earlier-landed should...) | Set | Pairs | Conc | Disc | Tie | Tau | Adjacent |
|---|---|---:|---:|---:|---:|---:|---:|
| Builder tip asc | wave-53 n=8 | 28 | 28 | 0 | 0 | **+1.000** | 7/7 |
| Filed asc | wave-53 n=8 | 28 | 9 | 19 | 0 | -0.357 | 3/7 |
| Seat asc | wave-53 n=8 | 28 | 9 | 19 | 0 | -0.357 | 3/7 |
| Proxy age asc | wave-53 n=8 | 28 | 22 | 5 | 1 | +0.630 | 4/7 |
| Proxy age desc | wave-53 n=8 | 28 | 5 | 22 | 1 | -0.630 | 3/7 |
| Cycle asc | wave-53 n=8 | 28 | 0 | 0 | 28 | undefined | - |

Two structural facts decide this table before any tau is read:

1. **Filed-asc and seat-asc are identical permutations in this cohort.** The cycle469 refill dispatch filed the seats in seat order (git21 01:02:13Z, git22 :14, git23 :16, git24 :17, git25 :19, git26 :21, git29 :22, git30 :24 - seat rank == filed rank 8/8), so no statistic on this batch can separate a filed-time effect from a seat effect. Their shared tau is -0.357 with adjacent rate 3/7 - a mild reverse lean, well inside one-pair-flip noise at n=8 (one flip moves tau by 2/28 = 0.071; the reading is 5 flips from 0).
2. **Proxy-age-asc (+0.630, the largest whole-batch age tau in this series) is construction, not a READY-age signal.** Age = commit - filed. Commits increase with position (+13 s across the train) while filed times decrease with position (filed tau -0.357, latest filed at position 1), so age differences (spread 21 s) inherit both trends and must rise with position for most pairs. The age clock adds no information beyond the filed and commit clocks it is subtracted from; true READY age remains NIC (`burst/supervisor.py:102-106`). Cross-checks: age tau flips inside this same train (halves below), and its sign flips across waves (wave-45 -0.121, wave-30 -0.238; see comparison table).

Sensitivity (2026-12-15): drop the youngest git30 (pos 1, age 1576 s) -> filed/seat -0.143, age-asc +0.500, tip +1.000 (n=7, 21 pairs). Drop the oldest git21 (pos 6, age 1597 s) -> identical filed/seat -0.143, age-asc +0.500, tip +1.000. Drop both extremes -> filed/seat -0.067, age-asc +0.571, tip +1.000 (n=6, 15 pairs). Position halves: positions 1-4 filed -1.000 (0/6), age-asc +1.000 (6/6), seat -1.000, tip +1.000; positions 5-8 filed +0.333 (4/6), age-asc -0.200 (2 conc / 3 disc / 1 tie), seat +0.333, tip +1.000. Tip-asc is the only key with the same sign in both halves, under both drop-extremes, and on every adjacent pair; filed/seat flip sign between halves and age-asc flips between halves. Cycle-asc is undefined here: all 8 rows are fill10-cycle469 (28/28 pairs tie on cycle), so the wave-50 cycle key (+0.053 there) cannot even be computed for a single-cohort batch.

### Cohort blocks: one cohort, contiguity trivial (2026-12-15)

| Cohort (fill tag in subject) | n | Rows | Landed positions | Median proxy age (s) | Contiguous? |
|---|---:|---|---:|---:|---|
| fill10-cycle469 | 8 | git21, git22, git23, git24, git25, git26, git29, git30 | 1-8 | 1591.0 | yes (only cohort) |

Unlike wave-50 (three multi-row cohorts interleaved, 1/3 contiguous; `studies/git23-verdict-wave50-ordering-1214.md:60-71`, 2026-12-15), wave-53 is a single dispatch cohort filed within 11 s, so cohort contiguity carries no information here and the cycle key ties on every pair. The discriminating structure in this batch is entirely within-cohort: tip arrival (246 s spread) vs filed second (11 s spread).

### Sign comparison across waves (2026-12-14/15)

| Batch | n | Filed tau | Proxy-age tau | Seat tau | Tip tau | Source |
|---|---:|---:|---:|---:|---:|---|
| wave-2 (08:47Z class) | 14 | -0.209 | -0.511 (desc) | +0.055 | NIC | `tests/test_git2_batch_landed_order_1214.py:387-391` (2026-12-14) |
| wave-7 | 15 | +0.058 | +0.165 (asc) | +0.058 | NIC | `studies/git23-verdict-wave7-ordering-1214.md` (2026-12-14) |
| wave-20 | 5 | -0.200 | -0.200 (asc) | 0.000 | NIC | `studies/git23-verdict-wave20-ordering-1214.md` (2026-12-14) |
| wave-28 | 16 | +0.083 | -0.050 (asc) | +0.333 | NIC | `studies/git35-verdict-wave28-ordering-1214.md` (2026-12-14) |
| wave-30 | 7 | +0.444 | -0.238 (asc) | -0.333 | NIC | `studies/git23-verdict-wave30-ordering-1214.md:70-72` (2026-12-14) |
| wave-32 | 8 | +0.643 | -0.643 (asc) | +0.143 | NIC | `studies/git47-verdict-wave32-ordering-1214.md` (2026-12-14) |
| wave-34 | 3 | -1.000 | -1.000 (desc) | (3 pairs) | NIC | `studies/git43-verdict-wave34-ordering-1214.md` (2026-12-14) |
| wave-45 | 12 | +0.242 | -0.121 (asc) | +0.182 | NIC | `studies/git23-verdict-wave45-ordering-1214.md:80-86` (2026-12-15) |
| wave-49 | 13 | -0.308 | +0.462 (asc) | +0.077 | +1.000 (10/13 readable) | filed/age/seat via `studies/git23-verdict-wave50-ordering-1214.md:99` (2026-12-15); tip order from the land table at `studies/git17-verdict-cluster-timing-wave49-1214.md:87-102` (2026-12-15) |
| wave-50 | 10 | +0.111 | +0.091 (asc) | -0.378 | NIC 0/10 | `studies/git23-verdict-wave50-ordering-1214.md:75-81` (2026-12-15) |
| intervening train 00:58:43Z | 25 | -0.260 | +0.498 (asc) | +0.307 | NIC 0/25 | computed here 2026-12-15 from first-parent git at HEAD `a9c39d3` (tier M/D); not hub-named in this file |
| intervening train 01:13:43Z | 6 | -0.200 | +0.333 (asc) | -0.467 | +1.000 (4/6 readable) | computed here 2026-12-15 from first-parent git at HEAD `a9c39d3` (tier M/D); not hub-named in this file |
| **wave-53** | **8** | **-0.357** | **+0.630 (asc)** | **-0.357** | **+1.000 (8/8 readable)** | **this study, 2026-12-15** |

Filed and seat flip sign across every adjacent pair of waves in the table (wave-49 filed -0.308 -> wave-50 +0.111 -> intervening25 -0.260 -> wave-53 -0.357 on filed alone), and proxy-age-asc flips across the longer series (wave-30 -0.238, wave-32 -0.643 vs wave-49 +0.462, wave-53 +0.630) - no filed/age/seat law survives. The two intervening trains are labelled by their land-clock start only: no hub window for either is relayed in this brief, no `wave51`/`wave52` ordering study exists in-clone (measured 2026-12-15: no `studies/*wave51*` or `*wave52*` file), and naming them wave-51/52 here would assert a hub numbering this clone cannot check - so their taus are comparators computed in this file, filling the gap without duplicating a named study. Tip-asc, by contrast, is +1.000 in all three batches where tips survive (wave-49 10/13, intervening-01:13 4/6, wave-53 8/8) - the only key in the table with no counter-reading, on the explicit caveat that tip survival is selective (0/10 at wave-50, 0/25 at intervening-00:58) and therefore the batches that can refute it are exactly the batches whose refs were pruned.

### Hub pairing bound (2026-12-15): leg bracket computable, hub order unassigned

| Measure | Value | Tier |
|---|---|---|
| Hub window | 2026-12-15T01:30:59Z-01:31:17Z (18 s span, n=8, proofs PASS) | B (brief) |
| Commit train | 01:28:40-01:28:53Z (13 s span) | M (this worktree) |
| Posting leg (permutation-invariant) | **[126,157] s** (last land 01:28:53Z -> first verdict 01:30:59Z = 126 s; first land 01:28:40Z -> last verdict 01:31:17Z = 157 s) | B+M |
| Hub condensation | 18/7 = 2.571 s/verdict, rate 0.444 verdicts/s | B(derived) |
| Dated-wave leg band (comparator only) | [126,208] s across waves 33/39/46/47/49 | `studies/git17-verdict-cluster-timing-wave49-1214.md:85` (2026-12-15) |

Any land<->verdict pairing for wave-53 falls inside [126,157] s, so the bracket is exact without per-row hub seconds (the wave-49 method). Its lower edge (126 s) coincides with the floor of the dated [126,208] s band - wave-53's posting leg is the joint-tightest bracket lower bound in the series - but the bracket sits on a relayed window, so this is a comparator reading, not a new hub measurement. Per-row hub order is unassigned twice over: per-row hub seconds are NIC in-clone (`burst/supervisor.py:102-106`) and the brief relays only the aggregate window. Tip-FIFO predicts hub order == tip order == commit order if the hub drains in the same order, but that prediction is untested here and must not be quoted as measured hub order. Committer order is a labelled proxy only, never hub order. Land-clock rhythm into this train continues the ~880 s cadence: wave-50 train end 00:44:16Z -> intervening25 start 00:58:43Z = 867 s; intervening25 end 01:00:15Z -> intervening6 start 01:13:43Z = 808 s; intervening6 end 01:14:04Z -> wave-53 start 01:28:40Z = 876 s (tier M, 2026-12-15).

### Refill train: the separate dispatch clock (tier D/M, measured 2026-12-15)

The 8 emptied seats were refilled by fill8-cycle472 (this row's brief allocates 8 replacement studies, tier B). Eight local `burst/t_2612150137*` branch refs exist in this clone at HEAD `a9c39d3` (each tip = `a9c39d3`, so no seat subject is readable from any tip):

| Refill # | Row (branch name) | Filed (D) |
|---:|---|---|
| 1 | t_26121501372532a024 | 2026-12-15T01:37:25Z |
| 2 | t_2612150137274a5731 | 01:37:27Z |
| 3 | t_261215013729ddce68 (**this row**, git23 per brief) | 01:37:29Z |
| 4 | t_261215013731550fdf | 01:37:31Z |
| 5 | t_261215013732856a23 | 01:37:32Z |
| 6 | t_261215013734eb367e | 01:37:34Z |
| 7 | t_26121501373620bdb1 | 01:37:36Z |
| 8 | t_26121501373738e144 | 01:37:37Z |

Filing gaps 2,2,2,1,2,2,1 s (median 2.0 s), span 12 s - the same dispatch-train shape as wave-50's refill (11 s span, median gap 2.0 s; `studies/git23-verdict-wave50-ordering-1214.md:116-131`, 2026-12-15). Land->refill lag: last commit 01:28:53Z -> first refill 01:37:25Z = 512 s (hub-end -> first refill = 368 s), roughly half the wave-50 land->refill lag of 1077 s. Seat attribution for 7/8 of these rows is NIC in this clone (branch tips carry no seat subject), so, as at wave-50, no seat-ascending rate is claimed for the refill side; only this row's seat (git23, refill #3 of 8) is brief-attributed.

## Findings

1. **The wave-53 batch is identifiable in-clone by seat-set match, and its hub leg is bracketed.** The 8 squashes at 01:28:40-01:28:53Z carry exactly the brief's 8 emptied seats, author == committer 8/8, isolated by 876 s before and censored after at HEAD. The brief relays the hub window (01:30:59-01:31:17Z, 18 s, proofs PASS), giving an exact permutation-invariant posting leg of [126,157] s - but per-row hub order remains NIC, so committer order must never be quoted as hub order.
2. **Builder-tip arrival is the ordering clock for this batch - the first exact reading in the series.** Tip-asc tau +1.000 (28/28 pairs, adjacent 7/7, both halves, both drop-extremes), tips spread over 246 s while commits span 13 s, and tip->commit waits strictly decrease 761 s -> 528 s across positions 1-8. The lander drained this queue FIFO by carrier arrival (`superleader/landing_queue.py:371,480`, enqueue-append / `pop(0)`, read 2026-12-15). The same equality holds on every other batch where tips survive (wave-49 10/13, intervening-01:13 4/6), with selective-survival caveats in Limits.
3. **Filed and seat cannot be separated in this cohort, and neither predicts position.** Seat rank == filed rank 8/8 in the cycle469 dispatch, so their taus are the same number (-0.357, adjacent 3/7) and flip sign between halves (-1.000 then +0.333). Any wave-53 claim of the form "earlier-filed/seat-ordered rows landed earlier" is refuted by its own first half.
4. **Proxy-age-asc +0.630 is the strongest age reading in the series and it is still arithmetic.** Age spread is 21 s (1.013x, all 8 rows in the carried band, median 1591 s); age = commit - filed inherits the commit trend (+13 s) and the reverse filed trend, so it must rise with position here. It flips sign in the second half (-0.200) and across waves (wave-30/32 negative, wave-49/53 positive). True READY age is NIC; proxy age must never be merged into it.
5. **A single-cohort batch removes two keys entirely.** All 8 rows are fill10-cycle469: cycle-asc ties on 28/28 pairs (undefined tau) and cohort contiguity is trivially 1/1. Wave-50's interleaved multi-cohort structure, which made cohort a readable variable there, is absent here by construction.
6. **Dispatch and landed clocks remain different clocks, and only one is seat-readable here.** The refill train (01:37:25-37Z, 8 branch names, span 12 s, median gap 2.0 s) is filed-readable but seat-NIC 7/8; the landed train is seat-readable but follows tip arrival, not seat. Land->refill lag shortened to 512 s at wave-53 (vs 1077 s at wave-50). Neither clock is a seat-speed signal; both are queue artifacts.

## Ranked recipe (first = do first; deciding numbers)

| Rank | Rule | Deciding numbers |
|---|---|---|
| 1 (WINNER) | **Read landed position as builder-tip FIFO wherever tips survive, and print tip readability n/n alongside every ordering claim.** Scan `burst/t_<row>` tips before filed/seat/age; if tip-asc matches committer order, report the batch as an arrival-ordered queue drain with tip span and tip->commit waits, never as a seat verdict. | Wave-53: tip tau +1.000 (28/28, adj 7/7, both halves, drop-extremes), tip span 246 s vs train span 13 s, waits 761->528 s strictly decreasing; holds at wave-49 (10/13) and intervening-01:13 (4/6); mechanism `superleader/landing_queue.py:371,480` (2026-12-15). |
| 2 | **Name a batch by seat-set match + isolation, then bracket the hub leg permutation-invariantly; quote hub order as unassigned.** | Wave-53: seats = brief's 8 exactly, isolation 876 s before / censored after at HEAD `a9c39d3`; leg [126,157] s from relayed window 01:30:59-01:31:17Z (B) x train 01:28:40-53Z (M); per-row hub seconds NIC (`burst/supervisor.py:102-106`, 2026-12-15). |
| 3 | **Report filed/seat/age keys as a joint null with halves and drop-extremes, and flag key-collinearity when seat rank == filed rank.** | Wave-53: filed == seat -0.357 (identical permutations, dispatch filed in seat order 8/8); age-asc +0.630 on a 21 s spread (1.013x) with halves +1.000 / -0.200; filed halves -1.000 / +0.333; signs flip across waves 2/7/20/28/30/32/34/45/49/50 + two computed intervening trains (2026-12-14/15). |
| 4 | **Keep dispatch and landed clocks separate; stamp each row with its fill cohort and report tip readability, never a position as a seat verdict.** | Refill train 01:37:25-37Z: 8 branch refs, gaps 2,2,2,1,2,2,1 s, span 12 s, seat attribution NIC 7/8 (tips = HEAD `a9c39d3`); land->refill lag 512 s (hub-end 368 s); single cohort fill10-cycle469 8/8, cycle key ties 28/28 (2026-12-15). |
| 5 (REJECTED) | **Enforce oldest-first / youngest-first / seat-drain order, merge proxy age into READY age, or quote committer order as hub order.** | Filed/seat -0.357 with first-half -1.000; age extremes adjacent-ish (youngest git30 pos 1 at 1576 s, oldest git21 pos 6 at 1597 s - 21 s apart, so age bands cannot order this train); true READY seconds NIC (`burst/supervisor.py:102-106`); per-row hub order NIC despite relayed window; tip-FIFO already explains position exactly. |

Winner: rule 1. It is the only reading that predicts every landed position in this batch (28/28 pairs, 7/7 adjacent) from a clock measurable in-clone, it replicates on the other two tip-readable batches, and it matches the queue mechanism in the repo. Rules 2-4 are its reporting discipline; rule 5 is rejected on this batch's own numbers.

Measurable check for the winner (DONE WHEN for its follow-up): at the next brief emptied-seat list, the lander/retro output scans first-parent git for the contiguous train whose seats match the list exactly, prints per train `n, span, gaps, median gap, tip readable x/n, tip tau + adjacent x/(n-1), tip span, tip->commit median/range, hub window relayed y/n, leg bracket or NIC, READY-age readable x/n`, flags `hub order: unassigned`, and a recomputation from git at that HEAD reproduces the committer + tip tables exactly. If tip tau ever reads < +1.000 on a fully readable batch, rule 1 falls back to rule 3's joint-null reporting for that batch.

## Limits / unscanned scope

- **True READY->LANDED per row is NIC for this batch.** Per-row READY/FIX/LANDED note seconds are not in this clone (`burst/supervisor.py:102-106` drops the event `at`, re-read 2026-12-15), so Clock A order and true READY-age order are untested. Filed (tier D), proxy age (Clock P, construction-confounded) and builder tip (Clock B, carrier-arrival proxy) are the only per-row clocks measured. Tip time is not a READY second: it is the builder branch tip's committer time.
- **Hub LANDED order is NIC; only the aggregate window is relayed.** The brief relays the window and proofs PASS (tier B) but no per-row hub second, so the [126,157] s bracket is exact as a pairing bound and nothing stronger. Whether the hub drained in tip order (as FIFO predicts) is untested and unscanned.
- **Tip readability is selective, and the refuting batches are the pruned ones.** Tips survive 8/8 at wave-53, 10/13 at wave-49, 4/6 at intervening-01:13, but 0/10 at wave-50 and 0/25 at intervening-00:58:43 (measured 2026-12-15). Rule 1 therefore rests on 22 readable rows; a batch whose tips were pruned could in principle have drained non-FIFO without leaving evidence. The claim is stated with its readable-n, never as a census.
- **Isolation after the wave-53 train is censored.** The train's last commit `a9c39d3` is HEAD in this clone, so the right-hand isolation gap is unmeasurable here; the next train's start is unscanned, not asserted.
- **Refill train is seat-NIC 7/8.** Eight cycle472 branch names filed 01:37:25Z-01:37:37Z exist locally (tips all = HEAD `a9c39d3`, no seat subject); seat attribution is readable only for this row (git23, #3, from the brief). No seat-ascending rate is claimed for wave-53 refill.
- **The two intervening-train comparator rows are computed here, tier M/D, lands only.** Their taus derive from first-parent git at HEAD `a9c39d3` (2026-12-15) plus row-id decode; neither train is hub-named in this file and no wave-51/52 ordering study exists in-clone to duplicate (measured 2026-12-15). If a sibling allocation later measures those trains against relayed hub windows by another clock, that reading supersedes these comparator rows only.
- **n=8 is one train on one morning (2026-12-15).** Filed/age/seat taus rest on 28 pairs; one flip moves a tau by 0.071. The tip reading (28/28, adjacent 7/7) is the only whole-batch claim; every other tau is reported as a null with its halves.
- **Filed decode is tier D.** Ages inherit any row-id decode error; the cohort is corroborated by the fill tag in the landing subjects themselves, but per-row decode is not independently hub-verified in-clone.
- **Sibling readings are separate allocations, cited not duplicated.** The other seven cycle472 wave-53 studies (git21, git22, git24, git25, git26, git29, git30) measure their own clocks (recovery, cycle time, READY speed, pace, squash share, FIX paths); this file measures ordering only.
- **Wave slice only.** No lineage, day or era re-census was run (allocation: gap-only, wave slice only). The brief's do_not_repeat note records no veto.
- **No wave-53 lander unscanned.** The burst lander implementation is not in this repo; `superleader/landing_queue.py` (enqueue appends :371, dequeue `pop(0)` :480, no sort in module) is the in-repo stored-order mechanism only, read 2026-12-15. Whether the external lander sorts by a key this clone cannot see is unscanned - tip-FIFO is the observed drain order, whatever mechanism produces it.
- **No claim, no READY, no seat score.** The clone carries no claim clock, READY second, or seat-score field (`burst/supervisor.py:102-106`), so a seat-speed versus queue-position comparison cannot be tested; rules 1-4 are reporting discipline, not a proven speed law.

## Sources (dated; reference date 2026-12-15)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's brief (fill8 cycle472, allocation git23 verdict-wave53-ordering): 8 rows landed (git21,22,23,24,25,26,29,30) at hub 2026-12-15T01:30:59Z-01:31:17Z, proofs PASS; probe claimed11/todo33/blocked15; doubles git1,2,3,9,10,13,14,16,19,27,34,40,42; scoped landed >=1951 (8 new since 2026-12-15T01:22:23Z) | 2026-12-15 | tool (row brief) | Batch seat list, hub window, probe |
| S2 | `git log --first-parent` at HEAD `a9c39d3` (committer 2026-12-15T01:28:53Z; HEAD == `origin/main`, local `main` stale at `a2009ec` 2026-12-15T01:00:15Z): 8 contiguous row-commits 01:28:40-01:28:53Z (`0a77b76`,`c63519b`,`80d9e47`,`612dd89`,`e1bb5ef`,`69d7328`,`9d99ba0`,`a9c39d3`), author==committer 8/8, isolation before 876 s (`5cd2387` 01:14:04Z), censored after at HEAD | 2026-12-15 | tool (git measurement) | All tier-M times, gaps, cohort |
| S3 | `git log --all` at HEAD `a9c39d3`: `git log --all --grep=wave53` / `--grep=wave-53` (case-insensitive) -> 0 lines; `git log --all --grep=<row>` for all 8 row ids -> exactly 2 commits each (builder tip + squash), tips readable 8/8 (e.g. git30 tip `2b56345` 01:15:59Z); local refill refs `burst/t_26121501372532a024`, `...0137274a5731`, `...013729ddce68`, `...013731550fdf`, `...013732856a23`, `...013734eb367e`, `...01373620bdb1`, `...01373738e144` all pointing at `a9c39d3` | 2026-12-15 | tool (git measurement) | Tip clock, no hub-window subject, refill scope |
| S4 | Row-id decode for the 8 batch rows and the 8 cycle472 refill branch names (tier D; e.g. `t_261215013729ddce68` -> 2026-12-15T01:37:29Z) | 2026-12-15 | tool (decode) | Filed times, proxy ages, refill train |
| S5 | `studies/git23-verdict-wave50-ordering-1214.md` (2026-12-15; wave-50 n=10 train 00:43:57-00:44:16Z, taus :75-81, cohort blocks :60-71, refill train :116-131, tips NIC 10/10 :33,160) and `studies/git23-verdict-wave45-ordering-1214.md` (2026-12-15; wave-45 n=12, taus :80-86) and `studies/git23-verdict-wave30-ordering-1214.md` (2026-12-14; wave-30 n=7, taus :70-72) | 2026-12-15 | method | Predecessor method, cross-wave comparators |
| S6 | `studies/git17-verdict-cluster-timing-wave49-1214.md` (2026-12-15; cluster/bracket definitions :25,38,85, wave-49 land table :44-58, carrier tips 10/13 :87-102, leg band [126,208] s :85, naming discipline :31-33) | 2026-12-15 | method | Wave-49 tip/land comparator, leg bracket method, rhythm |
| S7 | `studies/git23-verdict-wave7-ordering-1214.md` / `studies/git23-verdict-wave20-ordering-1214.md` (both 2026-12-14) and `studies/git35-verdict-wave28-ordering-1214.md` (2026-12-14; wave-28 n=16, filed +0.083, seat +0.333) and `studies/git47-verdict-wave32-ordering-1214.md` (2026-12-14; wave-32 n=8, filed +0.643, seat +0.143) and `studies/git43-verdict-wave34-ordering-1214.md` (2026-12-14; wave-34 n=3, filed -1.000) | 2026-12-14 | method | Cross-wave comparators |
| S8 | `tests/test_git2_batch_landed_order_1214.py` (2026-12-14; wave-2 train n=14: filed -0.209, age-desc -0.511, seat tau +0.055, asserts :387-391; proxy discipline :128-134) | 2026-12-14 | method | Cross-wave comparator, tau formula, proxy-label discipline |
| S9 | `burst/supervisor.py` (`notes_of` drops event `at`, :102-106) and `superleader/ready_note.py` (READY :96-97, LANDED :98-99, FIX :102-103), read 2026-12-15; `superleader/landing_queue.py` (enqueue :371, dequeue `pop(0)` :480), read 2026-12-15 | 2026-12-15 | tool | Why true READY/LANDED seconds are NIC; verdict vocabulary; FIFO mechanism |
| S10 | `tools/study_freshness_check.py` (60-day tool / 2-year method classes; present in `tools/`, `tools/test_study_door.py` absent, measured 2026-12-15) | 2026-12-15 | tool | Dated-source discipline, form note |
| S11 | Intervening land clusters computed here 2026-12-15 from first-parent git at HEAD `a9c39d3` (tier M/D): train 00:58:43-01:00:15Z n=25 (filed -0.260, age-asc +0.498, seat +0.307, tips 0/25 readable) and train 01:13:43-01:14:04Z n=6 (filed -0.200, age-asc +0.333, seat -0.467, tips 4/6 tau +1.000) | 2026-12-15 | tool (git measurement) | Gap comparators between wave-50 and wave-53 |

Dated tally: S1-S11 = 11 dated sources; 3 dated 2026-12-14 (S7, S8, and the wave-30 file inside S5) and the rest dated 2026-12-15 - all inside the 60-day tool threshold at reference date 2026-12-15. The cluster rule itself originates in `studies/lander-wave-batching-1210.md` (2026-12-11) via S6, also inside threshold.

## CHECK

Brief CHECK: `test -f studies/git23-verdict-wave53-ordering-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git23-verdict-wave53-ordering-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git23-verdict-wave53-ordering-1214.md --today 2026-12-15` (expect exit 0, no STALE line).

Scope: this row's committed diff is only `studies/git23-verdict-wave53-ordering-1214.md`; the harness `opencode.json` edit is restored and never staged.

CHECK output (measured, not claimed; checker sub-agent run, 2026-12-15, in this worktree):

- Brief CHECK: exit 0; dated-line count 73 at the checker run (checker sub-agent run, 2026-12-15); `python3 -m pytest -q` last line `5727 passed, 4 skipped, 409 xfailed in 134.94s (0:02:14)`.
- Freshness: exit 0; output `studies/git23-verdict-wave53-ordering-1214.md: dated=33 oldest=2026-12-11 reference=2026-12-15`, no STALE line (oldest date is the 2026-12-11 `studies/lander-wave-batching-1210.md` citation inside the dated tally, inside the 60-day tool threshold).
- Independent git re-verification at HEAD `a9c39d3` (checker sub-agent, same run): 8 first-parent row-commits 01:28:40-01:28:53Z with seats git30, git26, git25, git22, git24, git21, git23, git29 in that order and exactly this study's shas; span 13 s, gaps 2,2,2,2,2,1,2 (median 2, mean 1.857); isolation before `5cd2387` 01:14:04Z (876 s), after censored at HEAD; 2 commits per row id for all 8 ids (tip + squash, tips readable 8/8, tip order == commit order); author == committer 8/8; `wave53`/`wave-53` subject grep 0 lines.
- `git status --porcelain` before restore, verbatim: ` M opencode.json` (pre-existing harness session config, present before this row's first edit) and `?? studies/git23-verdict-wave53-ordering-1214.md`; `opencode.json` is restored before commit and never staged, so the committed diff is this study file only.

## FILES

studies/git23-verdict-wave53-ordering-1214.md (new, only changed file)

---

*Study conducted 2026-12-15 on the 2026-12-15 wave-53 batch, reference date 2026-12-15.*
