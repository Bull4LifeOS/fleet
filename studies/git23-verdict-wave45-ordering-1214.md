# git23 verdict-wave45-ordering 1214: verdict ordering inside the wave-45 landing batch (git train 23:13:45-14:46Z, hub 23:17:13-45Z, 12 rows)

Study date: 2026-12-15

Slug: `git23-verdict-wave45-ordering-1214` · Seat: git23 · This row: `t_261214232713c7d0ea` (SL-GOAL fill11 cycle461; allocation git23 verdict-wave45-ordering; filed 2026-12-14T23:27:13Z by row-id decode, tier D) · Scope: for the 12 rows the brief lists as landed git at 2026-12-14T23:17:13Z-23:17:45Z (seats git11,12,13,14,15,16,23,24,25,40,47,49; proofs PASS), analyze the ordering inside the batch: what predicts a row's landed position - true READY age, filed time, seat, or dispatch cohort - and which reporting rule keeps a queue position from being read as a seat-speed verdict. Deliverable: this file only - question, method (row sets + time fields, bands), results table (n + medians/rates), ranked recipe with deciding numbers, limits/unscanned scope, >=5 dated citations.

FILES: studies/git23-verdict-wave45-ordering-1214.md (new; this file only)

Stand-down (measured 2026-12-15 before this write): `test -e studies/git23-verdict-wave45-ordering-1214.md` -> ABSENT; `git log --all --oneline -- studies/git23-verdict-wave45-ordering-1214.md` -> 0 lines; no file in `studies/` carries the slug `verdict-wave45-ordering` (the wave-45 cluster siblings git47/git49 and the cycle-time/claim-age siblings are separate allocations of fill11-cycle461, cited not duplicated). The pre-existing harness `opencode.json` modification (present before this row's first edit, measured 2026-12-15) is outside this brief, is restored before commit, and is never staged.

## STUDY note (FIRST-GO, written before the first body line)

- **ASKS:** One new file answering, with dated evidence and a ranked rule: inside the wave-45 batch (12 rows; hub 2026-12-14T23:17:13Z-23:17:45Z tier B; seats git11,12,13,14,15,16,23,24,25,40,47,49; proofs PASS; git11 still covered), what orders a row's landed position - true READY age, filed time, seat, or dispatch cohort - and how must the fleet report that order so a queue slot is never quoted as a seat verdict? Deliverable: this file only - question, method (row sets + time fields, bands), results table (n + medians/rates), ranked recipe with deciding numbers, limits/unscanned scope, >=5 dated citations.
- **BEST:** Extend, do not rebuild. The method, clock tiers and cross-wave null discipline are owned by this seat's predecessors `studies/git23-verdict-wave7-ordering-1214.md` (2026-12-14; wave-7 n=15: filed +0.058, seat +0.058), `studies/git23-verdict-wave20-ordering-1214.md` (2026-12-14; wave-20 n=5: filed -0.200, seat 0.000) and `studies/git23-verdict-wave30-ordering-1214.md` (2026-12-14; wave-30 n=7 train 18:58:45-59:07Z, hub 19:01:43-03Z, relay 176-178 s, filed +0.444 / age-asc -0.238 / seat -0.333), with comparators `studies/git35-verdict-wave28-ordering-1214.md` (2026-12-14; wave-28 n=16: filed +0.083, seat +0.333), `studies/git47-verdict-wave32-ordering-1214.md` (2026-12-14; wave-32 n=8: filed +0.643, seat +0.143) and `studies/git43-verdict-wave34-ordering-1214.md` (2026-12-14; wave-34 n=3: filed -1.000 on 3 pairs). Gap owned here: the wave-45 batch measured in-clone - 12 first-parent squashes at 23:13:45-23:14:46Z, ~3 min BEFORE the relayed hub window (the wave-30 relay offset again, now 179-208 s), a bracket a window-only read misses (0 commits inside 23:17:13-45Z in this clone).
- **DATA:** Measured 2026-12-15 in this worktree at HEAD `6a29207` (committer 2026-12-15T00:13:48Z, from 2026-12-14T19:13:48-05:00): first-parent `git log` gives 12 contiguous row-commits 23:13:45-23:14:46Z on 2026-12-14 whose seats are exactly the brief's 12 (tier M); `git log --all` shows 0 commits inside 23:17:13-45Z (tier M); filed times decode from row ids (tier D); hub window, seats, proofs PASS, probe mix (claimed27/todo17/blocked15), zero-open list, scoped landed >=1881 (12 new since 23:12:50Z) and "git11 still covered" are tier B (this row's brief). Per-row READY/FIX/LANDED note seconds are NIC (`burst/supervisor.py:102` `notes_of` drops the event `at`); builder tips are NIC 12/12 (`git log --all --grep=<row>` finds exactly one commit per row - its squash).
- **PLAN:** (1) stand-down above; (2) fix the batch as the 12 contiguous first-parent row-commits at 23:13:45-23:14:46Z and verify seat match, isolation and the empty hub window; (3) tabulate per-row filed (D), commit (M), proxy age, seat, fill cohort; (4) concordance of filed-asc / proxy-age-asc / seat-asc / cycle-asc against committer order plus cohort contiguity, halves and outlier sensitivity; (5) bound hub order from the relay band; (6) measure the refill train (tier D/M branch names) as the separate dispatch clock; (7) reconcile against waves 2/7/20/28/30/32/34; (8) ranked recipe by deciding numbers; (9) brief CHECK + freshness + full suite via checker sub-agent; (10) commit only this file by explicit path, harness `opencode.json` restored and never staged.
- **DONE-10/10:** (1) file exists with question, method (row sets + time fields, bands), results table (n + medians/rates), ranked recipe with deciding numbers, limits/unscanned scope; (2) >=5 dated citations, all 2026-12-14/15, inside the 60-day tool threshold at reference date 2026-12-15; (3) the committed diff is this one new study file only - `git status --porcelain` before restore lists it plus the pre-existing harness `opencode.json` modification, which is restored before commit and never staged; (4) brief CHECK exit 0 and `python3 -m pytest -q` green with its last line recorded; (5) every number traces to a named commit sha + committer time, a row id + decode, or a dated cited source - nothing imputed.

Form note: the kit preamble names `tools/test_study_door.py` as the FIRST-GO check; that path does not exist in this clone (`tools/` holds `study_freshness_check.py` only, measured 2026-12-15), so no door pass is claimed and FIRST-GO is discharged by this embedded note, as in the seat's landed wave-30 study (2026-12-14).

## Question

For the 12 rows the brief lists as landed git in the wave-45 batch on 2026-12-14 - hub 2026-12-14T23:17:13Z-23:17:45Z (tier B), seats git11, git12, git13, git14, git15, git16, git23, git24, git25, git40, git47, git49, proofs PASS - what predicts a row's position inside the batch: a verdict signal (true READY age, oldest first?), filed time, seat, or dispatch cohort? A "verdict" here is the kit's own note vocabulary - READY/FIX at the gate, LANDED at the hub (`superleader/ready_note.py:96-99`, READY/LANDED parsed with branch+sha at :107,:122-128, read 2026-12-15); a git commit exists iff the row LANDED, so the git clock times LANDED verdicts only. Bands, fixed before results (2026-12-14/15, predecessor bands): dispatch cohort (fill cohort from each landing subject; filed cohort from row-id decode), age bands (fresh <20 min, carried 20-60 min, old 1-5 h, ancient >5 h), cluster = maximal run with successive gaps <=120 s (`studies/lander-wave-batching-1210.md` rule via `studies/git17-verdict-cluster-timing-wave7-1214.md`, 2026-12-14).

## Method

Five clocks plus two bounds, never conflated (all UTC; tier M = measured in-clone git, tier B = brief/hub relayed, tier D = row-id decode, tier NIC = not in clone):

- **Batch definition (tier M + B):** the 12 contiguous first-parent row-commits 2026-12-14T23:13:45-23:14:46Z at HEAD `6a29207` whose seats are exactly the brief's 12 (git11,12,13,14,15,16,23,24,25,40,47,49). Isolation: previous first-parent commit `a57b216` 22:58:55Z (890 s before), next `681d812` 23:23:22Z (516 s after the train). The brief's probe baseline 23:12:50Z ("12 new since 23:12:50Z") sits ~55 s before the train start, inside the pre-train gap.
- **Committer order (tier M, primary):** first-parent committer time of the 12 squashes. The only measured per-row order in-clone; used as a proxy for landed (judge) order, labelled as such - the git2 discipline (`tests/test_git2_batch_landed_order_1214.py:128-134`, 2026-12-14).
- **Filed time (tier D):** row-id decode, chars 2-13 as YYMMDDHHMMSS UTC. Corroborated by the fill tags in the landing subjects (fill1-cycle445, fill4-cycle440, fill6-cycle435, fill7-cycle436, fill8-cycle432/434/439; git11's SL-PLAN round-54 row carries no fill tag).
- **Proxy age (Clock P):** `filed->commit` seconds per row. An upper bound for true READY age (it contains claim+build legs), never labelled READY age itself.
- **Builder-branch tip time (Clock B):** committer time of the final branch-tip commit naming the row (`git log --all --grep=<row>`). NIC for 12/12 rows: for every row the only object naming it is its own squash (measured 2026-12-15).
- **True READY->LANDED (Clock A):** NIC for this batch - per-row READY and LANDED note seconds are not in this clone (`burst/supervisor.py:102-106` drops the event `at`, re-read 2026-12-15). Hub LANDED exists only as the aggregate window 23:17:13-23:17:45Z (tier B, brief).
- **Order measure:** pairwise concordance inside the set (earlier-landed should carry the smaller key for filed/age/seat/cycle asc). At n=12 there are 66 pairs; tau = (conc-disc)/(conc+disc), plus adjacent-pair monotonicity, position halves, and drop-outlier sensitivity.
- **Relay bound:** align the hub window (B) against the commit train (M): same-order delay band vs permutation-invariant extrema; hub span vs commit span.
- **Dispatch clock:** filed times (D) of the fill11-cycle461 replacement rows that refilled the emptied seats (this row filed 23:27:13Z; sibling row ids read from branch names / tip subjects in `--all`), measured as the only ordering clock fully readable for the refill side of wave-45.

## Results

### Batch rows in committer order (tier M/D, measured 2026-12-15, HEAD `6a29207`)

| Pos | Seat | Row | Filed (D) | Commit (M, UTC) | Proxy age (s) | Cohort / lane |
|---:|---|---|---|---|---:|---|
| 1 | git23 | t_2612141906501108b4 | 2026-12-14T19:06:50Z | 23:13:45Z `510e0d8` | 14815 | fill7-cycle436 / verdict-wave30-ordering |
| 2 | git14 | t_2612141941297fc0a5 | 19:41:29Z | 23:13:49Z `82125c1` | 12740 | fill8-cycle439 / help-escape-wave32 |
| 3 | git25 | t_2612141843334fbcda | 18:43:33Z | 23:13:52Z `7755b45` | 16219 | fill8-cycle434 / seat-wave28-pace |
| 4 | git11 | t_26121422532797e30e | 22:53:27Z | 23:13:55Z `43fccae` | 1228 | (none) / SL-PLAN round 54 G H |
| 5 | git13 | t_261214185631a6c92e | 18:56:31Z | 23:13:58Z `666d5a3` | 15447 | fill6-cycle435 / blocked-wave29 |
| 6 | git40 | t_261214184342966aea | 18:43:42Z | 23:14:04Z `44bee34` | 16222 | fill8-cycle434 / blocked-wave28 |
| 7 | git24 | t_261214182115983cf9 | 18:21:15Z | 23:14:08Z `71abc32` | 17573 | fill8-cycle432 / ready-to-land-wave27 |
| 8 | git12 | t_2612141941287a2a84 | 19:41:28Z | 23:14:15Z `ca43a47` | 12767 | fill8-cycle439 / claimed-to-land-wave32 |
| 9 | git49 | t_261214194137da0bae | 19:41:37Z | 23:14:21Z `8a26d5f` | 12764 | fill8-cycle439 / verdict-wave32-cluster |
| 10 | git16 | t_261214204129ef27d0 | 20:41:29Z | 23:14:31Z `b36861f` | 9182 | fill1-cycle445 / blocked-wave36 |
| 11 | git15 | t_2612141951252bee66 | 19:51:25Z | 23:14:44Z `973f009` | 12199 | fill4-cycle440 / seat-claim-age-wave33 |
| 12 | git47 | t_261214194136f32f7f | 19:41:36Z | 23:14:46Z `8c1347a` | 12790 | fill8-cycle439 / verdict-wave32-ordering |

Batch shape (2026-12-14): a single 61 s train, 23:13:45-23:14:46Z, adjacent gaps 4,3,3,3,6,4,7,6,10,13,2 s (median 4.0 s, mean 5.55 s); one cluster at the <=120 s rule (max gap 13 s), so no straggler leg. The brief's hub window 23:17:13-23:17:45Z (32 s, tier B) contains no commit in this clone (tier M, 0 hits in `--all`).

Proxy ages (2026-12-14): median 12778.5 s (212.98 min), range 1228-17573 s (14.3x). Age bands: old 1-5 h 11/12, carried 20-60 min 1/12 (git11, 1228 s, just over the 20 min line), fresh 0/12, ancient 0/12. The youngest row (git11, pos 4) and the oldest row (git24, 17573 s, pos 7) both sit mid-train.

### Cohort blocks: no multi-row cohort lands contiguously (2026-12-14)

| Cohort (fill tag in subject) | n | Rows | Landed positions | Median proxy age (s) | Contiguous? |
|---|---:|---|---:|---:|---|
| fill7-cycle436 | 1 | git23 | 1 | 14815 (point) | - |
| fill8-cycle439 | 4 | git14, git12, git49, git47 | 2, 8, 9, 12 | 12765.5 | no (span 11) |
| fill8-cycle434 | 2 | git25, git40 | 3, 6 | 16220.5 | no |
| fill6-cycle435 | 1 | git13 | 5 | 15447 (point) | - |
| fill8-cycle432 | 1 | git24 | 7 | 17573 (point) | - |
| fill1-cycle445 | 1 | git16 | 10 | 9182 (point) | - |
| fill4-cycle440 | 1 | git15 | 11 | 12199 (point) | - |
| (SL-PLAN, no tag) | 1 | git11 | 4 | 1228 (point) | - |
| **All** | **12** | - | 1-12 | **12778.5** | **0/2 multi-row cohorts** |

Every filed-second cohort is a singleton (12 distinct filed seconds, 18:21:15Z-22:53:27Z, spread 4h32m12s), so filed-cohort contiguity is undefined - itself the finding: this train drains eight dispatch cohorts plus a plan row, interleaved. Unlike wave-30 (sole multi-row cohort contiguous 3/3), neither multi-row fill cohort here lands as a block.

### Concordance: does any key predict position? (2026-12-14)

| Key (earlier-landed should...) | Set | Pairs | Conc | Disc | Tie | Tau | Adjacent |
|---|---|---:|---:|---:|---:|---:|---:|
| Filed asc | wave-45 n=12 | 66 | 41 | 25 | 0 | +0.242 | 5/11 |
| Proxy age asc | wave-45 n=12 | 66 | 29 | 37 | 0 | -0.121 | 6/11 |
| Proxy age desc | wave-45 n=12 | 66 | 37 | 29 | 0 | +0.121 | 5/11 |
| Seat asc | wave-45 n=12 | 66 | 39 | 27 | 0 | +0.182 | 5/11 |
| Cycle asc (excl. plan row) | n=11 subset | 55 | 33 | 15 | 7 | +0.375 | - |

No key predicts the batch - and the same 12 rows read **+0.242 on filed, -0.121 on age-asc, +0.182 on seat**. Filed-asc and age-desc nearly mirror each other by construction (all commits fall in 61 s, so filed order is almost proxy-age-reverse), yet they differ on 4 pairs - the train's own gaps reorder them. At n=12 one pair flip moves tau by 0.030 (2/66).

Sensitivity (2026-12-14): drop the youngest outlier git11 (pos 4, age 1228 s vs >=9182 s for all others) -> filed +0.382, age-asc -0.236, seat +0.127 (n=11, 55 pairs). Drop both extremes (git11 + oldest git24) -> filed +0.467, age-asc -0.289, seat +0.156 (n=10, 45 pairs). Position halves flip filed's sign inside the batch: positions 1-6 filed -0.200 (6/15) vs positions 7-12 filed +0.467 (11/15); seat reads +0.067 in both halves. A key whose sign flips between halves of one 61 s train is not an ordering law.

### Sign comparison across waves (2026-12-14)

| Batch | n | Filed tau | Proxy-age tau | Seat tau | Source |
|---|---:|---:|---:|---:|---|
| wave-2 (08:47Z) | 14 | -0.209 | -0.511 (desc) | +0.055 | `tests/test_git2_batch_landed_order_1214.py:387-391` |
| wave-7 (11:58Z) | 15 | +0.058 | +0.165 (asc) | +0.058 | `studies/git23-verdict-wave7-ordering-1214.md` |
| wave-20 (15:28Z) | 5 | -0.200 | -0.200 (asc) | 0.000 | `studies/git23-verdict-wave20-ordering-1214.md` |
| wave-28 (18:28Z) | 16 | +0.083 | -0.050 (asc) | +0.333 | `studies/git35-verdict-wave28-ordering-1214.md` (2026-12-14) |
| wave-30 (18:58Z) | 7 | +0.444 | -0.238 (asc) | -0.333 | `studies/git23-verdict-wave30-ordering-1214.md:70-72` |
| wave-32 (19:29Z) | 8 | +0.643 | -0.643 (asc) | +0.143 | `studies/git47-verdict-wave32-ordering-1214.md` (2026-12-14) |
| wave-34 (19:58Z) | 3 | -1.000 | -1.000 (desc) | (3 pairs) | `studies/git43-verdict-wave34-ordering-1214.md` (2026-12-14) |
| wave-45 (23:13Z) | 12 | +0.242 | -0.121 (asc) | +0.182 | this study, 2026-12-14 |

Every key flips sign across waves; no portable ordering law survives eight measured batches. The joint null across keys and waves is the evidence, not any individual reading. Wave-45 adds the largest same-train n since wave-28 (12) and still reads |tau| <= 0.242 on every whole-batch key.

### Hub pairing bound (2026-12-14)

| Measure | Value | Tier |
|---|---|---|
| Hub window | 23:17:13-23:17:45Z (32 s span) | B (brief) |
| Commit train | 23:13:45-23:14:46Z (61 s span) | M (this worktree) |
| Same-order relay delay | 208 s first pair, 179 s last pair | M+B |
| Permutation-invariant extrema | 147-240 s (any permutation stays inside) | M+B |
| Hub compression | 29 s (32 s vs 61 s; 47.5%) | M+B |

The same-order readings (208 s, 179 s) bracket the wave-30 relay (176-178 s, `studies/git23-verdict-wave30-ordering-1214.md:93`, 2026-12-14) from above. But the relay band is permutation-invariant: any ordering of the 12 hub notes still fits inside 147-240 s, so **hub LANDED order is unassigned from in-clone records**; committer order must never be quoted as hub order. The hub window is also the widest relative compression yet (47.5% vs wave-30's 9.1%): hub stamps cannot separate rows inside this batch at all.

### Refill train: the separate dispatch clock (tier D/M, measured 2026-12-15)

The 12 emptied seats were refilled by fill11-cycle461; the brief allocates 11 replacement studies (git11 still covered, tier B, so no git11 refill is claimed here). Six replacement row ids are identified in this clone (branch name + tip subject in `--all`); two further `burst/t_2612142327*` branch names filed 23:27:15Z/23:27:16Z exist locally with no seat subject readable at this freeze:

| Refill # | Seat | Row | Filed (D) |
|---:|---|---|---|
| 1 | git12 | t_26121423270418cd67 | 2026-12-14T23:27:04Z |
| 2 | git13 | t_2612142327065fc6da | 23:27:06Z |
| 3 | git14 | t_2612142327087f052b | 23:27:08Z |
| 4 | git15 | t_2612142327095ec8a2 | 23:27:09Z |
| 5 | git16 | t_261214232711e51207 | 23:27:11Z |
| 6 | git23 | t_261214232713c7d0ea (this row) | 23:27:13Z |

Filing gaps 2,2,1,2,2 s (five gaps), span 9 s, seat order ascending **6/6 = 100%** among identified seats. Land->refill lag: last commit 23:14:46Z -> first refill 23:27:04Z = 738 s; hub end 23:17:45Z -> first refill = 559 s, -> last identified refill = 568 s. The remaining allocated seats (git24, git25, git40, git47, git49) have no row id readable in this clone at this freeze - unscanned, not asserted absent.

## Findings

1. **The wave-45 batch is measurable in-clone despite the empty hub window.** The 12 squashes at 23:13:45-23:14:46Z carry exactly the brief's 12 seats, and the hub window trails them by 179-208 s - the same relay offset as wave-30 (176-178 s). A window-only bracket reads n=0 (0 commits in 23:17:13-45Z, tier M) and misses the batch entirely; the train sits ~3-3.5 min before the window, as at wave-30.
2. **No clock orders the batch; the joint null is the finding.** Filed +0.242, proxy-age-asc -0.121, seat +0.182 - three clocks, near-zero readings of mixed sign on 66 pairs, adjacent rates 5/11, 6/11, 5/11. Across waves 2/7/20/28/30/32/34/45 every key flips sign at least once. A position inside a 61 s train is queue order, not a verdict.
3. **Cohort structure is weaker than wave-30's.** Wave-30's sole multi-row cohort landed contiguously (3/3); wave-45's two multi-row cohorts (fill439 n=4 at positions 2,8,9,12; fill434 n=2 at 3,6) are both non-contiguous (0/2), and all 12 filed-second cohorts are singletons. The age spread is 14.3x (1228-17573 s) with the youngest at position 4 and the oldest at position 7 - no age law survives that pair alone.
4. **Hub order is unassigned; the relay widened.** Same-order delays 179-208 s vs permutation-invariant extrema 147-240 s (93 s band > 61 s train span). The hub compresses this train by 47.5% (32 s vs 61 s), the strongest compression measured. Hub stamps cannot order or separate anything inside the window.
5. **Dispatch order and landed order are different clocks of the same seats.** The identified refill train (23:27:04-13Z, gaps 2,2,1,2,2 s) drains seats in ascending order 6/6; the landing train reads seat tau +0.182 with adjacent 5/11. Neither is a seat-speed signal; both are queue artifacts. Land->refill lag is 559-738 s depending on the clock (hub vs commit).
6. **Halves and outliers decide the reading, so report them, not a point tau.** Filed tau is -0.200 in positions 1-6 and +0.467 in positions 7-12 of the same train; dropping the two age extremes moves filed from +0.242 to +0.467 while seat stays <= +0.182. Any single-number order claim for wave-45 is an artifact of which rows are kept.

## Ranked recipe (first = do first; deciding numbers)

| Rank | Rule | Deciding numbers |
|---|---|---|
| 1 (WINNER) | **Bracket the relay offset, then read the train: for a relayed hub window W, scan git for the row-commit train ~140-250 s before W and report its n, span, gaps, cohort stamps and contiguity - never a window-only bracket.** Wave-45: hub 23:17:13-45Z (B) -> train 23:13:45-14:46Z (M), n=12, 61 s, gaps 4,3,3,3,6,4,7,6,10,13,2 (median 4.0 s), seats = brief's 12 exactly, relay 179-208 s; a window-only bracket reads n=0 (0 commits in W). |
| 2 | **Report order keys as a joint null across clocks and waves, with halves and outlier sensitivity, never as a per-key law.** | Wave-45: filed +0.242 / age-asc -0.121 / seat +0.182 on the same 12 rows (66 pairs each); halves filed -0.200 vs +0.467; drop-extremes filed +0.467 / seat +0.156; signs flip across waves 2/7/20/28/30/32/34/45; one flip moves a 66-pair tau by 0.030 (2026-12-14). |
| 3 | **Quote hub landed order as unassigned, bounded only by the permutation-invariant relay band; committer order is a labelled proxy, never hub order.** | Same-order 179-208 s vs extrema 147-240 s; hub span 32 s < commit span 61 s (compression 47.5%); relay band is invariant to every permutation (2026-12-14). |
| 4 | **Keep dispatch and landed clocks separate; stamp each row with its fill cohort and report cohort contiguity, never a position as a seat verdict.** | Refill train 23:27:04-13Z: gaps 2,2,1,2,2 s, span 9 s, seat-ascending 6/6 (identified seats); landed train seat tau +0.182, adjacent 5/11; land->refill lag 559 s (hub) / 738 s (commit); multi-row cohorts contiguous 0/2 (2026-12-14/15). |
| 5 (REJECTED) | **Enforce oldest-first / youngest-first / seat-drain order, or merge proxy age into READY age.** | Ages 1228-17573 s (14.3x) with youngest at position 4 and oldest at position 7; filed +0.242 vs age-asc -0.121 in one batch; true READY seconds NIC (`burst/supervisor.py:102-106`); proxy age contains claim+build legs, construction-confounded. |

Winner: rule 1. It is the only reading that recovers the batch the hub reports, and it converts the window-only n=0 reading into a bounded measurement. Rules 2-4 are its reporting discipline.

Measurable check for the winner (DONE WHEN for its follow-up): at the next hub window W, the lander/retro output scans W-250 s..W-140 s for the train, prints per train `n, span, gaps, median gap, cohort stamps, contiguity x/n, relay band (same-order vs permutation extrema), READY-age readable x/n`, flags `hub order: unassigned`, and a recomputation from git at that HEAD reproduces the committer table exactly.

## Limits / unscanned scope

- **True READY->LANDED per row is NIC for this batch.** Per-row READY/FIX/LANDED note seconds are not in this clone (`burst/supervisor.py:102-106` drops the event `at`, re-read 2026-12-15), so Clock A order and true READY-age order are untested. Filed (tier D) and proxy age (Clock P, construction-confounded) are the only per-row clocks measured.
- **Hub LANDED order is unassigned.** The relayed 32 s window (tier B) vs the measured 61 s train (tier M) leaves a permutation-invariant relay band of 147-240 s; the 179-208 s same-order reading does not exclude a permutation. Committer order is quoted only as a labelled proxy.
- **Builder-tip clock is 0/12.** `git log --all --grep=<row>` finds exactly one commit per row - its squash - so no pre-landing builder tip exists for any wave-45 row in this clone (measured 2026-12-15).
- **Refill train is partial: 6/11 allocated seats identified.** Sibling row ids for git24, git25, git40, git47, git49 are not readable in this clone at this freeze (two seat-less `burst/t_261214232715*` / `...232716*` branch names exist; which seats they name is unscanned). The seat-ascending 6/6 rate is over identified seats only. git11's refill is not claimed (brief: still covered, tier B).
- **n=12 is one train on one day (2026-12-14).** Cohort taus rest on 66 pairs; one flip moves a tau by 0.030. The claim is the joint null across keys and waves, not any individual reading.
- **Filed decode is tier D.** Ages inherit any row-id decode error; the cohort split is corroborated by the fill tags in the landing subjects themselves, but per-row decode is not independently hub-verified in-clone.
- **Cycle-asc tau crosses fill generations.** The +0.375 cycle reading (n=11 subset, 7 ties) compares cycle numbers across different fillN generations (fill1-cycle445 vs fill8-cycle432); it is reported as a predecessor-form key, not as a dispatch law, and the plan row (git11) is excluded from it.
- **Sibling readings are separate allocations, cited not duplicated.** Wave-45 cluster timing is allocated to git47 (first cohort) and git49 (second cohort) in fill11-cycle461; claimed-to-land cycle time to git12; seat claim-age to git15. This file measures ordering only and does not re-measure their clocks. Sibling builder tips visible in `--all` at this freeze (2026-12-15) are used only for refill row-id/filed identification (tier D/M branch evidence), never for their study conclusions.
- **Wave slice only.** No lineage, day or era re-census was run (allocation: gap-only, wave slice only). The brief's do_not_repeat note records no veto.
- **No wave-45 lander unscanned.** The burst lander implementation is not in this repo; `superleader/landing_queue.py` (enqueue appends :371-378, dequeue `pop(0)` :480, no sort in module) is the in-repo stored-order mechanism only. Whether the external lander sorts by a key this clone cannot see is unscanned.
- **No claim, no READY, no seat score.** The clone carries no claim clock, READY second, or seat-score field (`burst/supervisor.py:102-106`), so a seat-speed versus queue-position comparison cannot be tested; rules 1-4 are reporting discipline, not a proven speed law.

## Sources (dated; reference date 2026-12-15)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's brief (fill11 cycle461, allocation git23 verdict-wave45-ordering): 12 rows landed git at 2026-12-14T23:17:13Z-23:17:45Z, seats git11,12,13,14,15,16,23,24,25,40,47,49, proofs PASS, git11 still covered; probe mix claimed27/todo17/blocked15; zero-open seat list; scoped landed >=1881 (12 new since 23:12:50Z) | 2026-12-14 | tool (row brief) | Batch definition, seats, hub window, probe |
| S2 | `git log --first-parent` at HEAD `6a29207` (committer 2026-12-15T00:13:48Z / 2026-12-14T19:13:48-05:00): 12 contiguous row-commits 23:13:45-23:14:46Z (`510e0d8`,`82125c1`,`7755b45`,`43fccae`,`666d5a3`,`44bee34`,`71abc32`,`ca43a47`,`8a26d5f`,`b36861f`,`973f009`,`8c1347a`), isolation gaps 890 s / 516 s | 2026-12-15 | tool (git measurement) | All tier-M times, gaps, cohort split |
| S3 | `git log --all` at HEAD `6a29207`: 0 commits inside 23:17:13-23:17:45Z; refill branch names `t_26121423270418cd67` (git12 tip `be76c64`), `...2327065fc6da` (git13 `cdaea68`), `...2327087f052b` (git14 `36843eb`), `...2327095ec8a2` (git15 `40c45a0`), `...232711e51207` (git16 `6b6db58`), plus seat-less local branches `...23271513bdc6`, `...232716bba754` | 2026-12-15 | tool (git measurement) | Hub-window emptiness, refill train scope |
| S4 | `git log --all --grep=<row>` for all 12 row ids (exactly one commit each - the squash; measured 2026-12-15) | 2026-12-15 | tool (git measurement) | Builder-tip NIC 12/12 |
| S5 | Row-id decode for the 12 batch rows and the 6 identified fill11-cycle461 replacement rows (tier D; e.g. `t_261214232713c7d0ea` -> 2026-12-14T23:27:13Z) | 2026-12-14 | tool (decode) | Filed times, refill train |
| S6 | `studies/git23-verdict-wave30-ordering-1214.md` (2026-12-14; wave-30 n=7 train 18:58:45-59:07Z, relay 176-178 s :93, taus :70-72, hub band :89-97) and `studies/git23-verdict-wave7-ordering-1214.md` / `studies/git23-verdict-wave20-ordering-1214.md` (both 2026-12-14) | 2026-12-14 | method | Predecessor method, relay comparator, cross-wave table |
| S7 | `studies/git35-verdict-wave28-ordering-1214.md` (2026-12-14; wave-28 n=16, filed +0.083 :207, seat +0.333 :211) and `studies/git47-verdict-wave32-ordering-1214.md` (2026-12-14; wave-32 n=8, filed +0.643, seat +0.143 :84-94,:104-110) and `studies/git43-verdict-wave34-ordering-1214.md` (2026-12-14; wave-34 n=3, filed -1.000) | 2026-12-14 | method | Cross-wave comparators, stratification precedent |
| S8 | `tests/test_git2_batch_landed_order_1214.py` (2026-12-14; wave-2 train n=14: filed -0.209, age-desc -0.511, seat tau +0.055, asserts :387-391; proxy discipline :128-134) | 2026-12-14 | method | Cross-wave comparator, tau formula, hub-bound method |
| S9 | `studies/git17-verdict-cluster-timing-wave7-1214.md` (2026-12-14; cluster rule <=120 s) and `studies/lander-wave-batching-1210.md` (2026-12-11) | 2026-12-14 | method | Cluster band |
| S10 | `burst/supervisor.py` (`notes_of` drops event `at`, :102-106) and `superleader/ready_note.py` (READY :96-97, LANDED :98-99, `parse` fills branch+sha :107,:122-128), read 2026-12-15 | 2026-12-15 | tool | Why true READY/LANDED seconds are NIC; verdict vocabulary |
| S11 | `superleader/landing_queue.py` (enqueue appends :371-378, dequeue `pop(0)` :480, no sort in module), read 2026-12-15 | 2026-12-15 | tool | Stored-order mechanism behind rules 2 and 4 |

Dated tally: S1-S11 = 11 dated sources; 6 dated 2026-12-14 and 5 dated 2026-12-15 (all inside the 60-day tool threshold at reference date 2026-12-15), plus the 2026-12-11 method citation inside S9 (also inside threshold).

## CHECK

Brief CHECK: `test -f studies/git23-verdict-wave45-ordering-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git23-verdict-wave45-ordering-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git23-verdict-wave45-ordering-1214.md --today 2026-12-15` (expect exit 0, no STALE line).

Scope: this row's committed diff is only `studies/git23-verdict-wave45-ordering-1214.md`; the harness `opencode.json` edit is restored and never staged.

CHECK output (measured, not claimed; checker sub-agent run, 2026-12-15, in this worktree):

- Brief CHECK: exit 0; dated-line count 51 at the checker run (55 with this block added, >= 5); `python3 -m pytest -q` last line `5727 passed, 4 skipped, 409 xfailed in 87.56s (0:01:27)` (checker sub-agent run, 2026-12-15).
- Freshness: exit 0; output `studies/git23-verdict-wave45-ordering-1214.md: dated=30 oldest=2026-12-11 reference=2026-12-15`, no STALE line (oldest date is the 2026-12-11 `studies/lander-wave-batching-1210.md` citation inside S9, inside the 60-day tool threshold).
- Independent git re-verification at HEAD `6a29207` (checker sub-agent, 2026-12-15): 12 first-parent row-commits 23:13:45-23:14:46Z with seats git23, git14, git25, git11, git13, git40, git24, git12, git49, git16, git15, git47 in that order and exactly this study's shas; isolation `a57b216` 22:58:55Z (890 s) and `681d812` 23:23:22Z (516 s); 0 commits inside 23:17:13-23:17:45Z across all refs; 1 commit per row id for all 12 ids (tips NIC 12/12); median proxy age 12778.5 s.
- `git status --porcelain` before restore, verbatim: ` M opencode.json` (pre-existing harness session config, present before this row's first edit) and `?? studies/git23-verdict-wave45-ordering-1214.md`; `opencode.json` is restored before commit and never staged, so the committed diff is this study file only.

## FILES

studies/git23-verdict-wave45-ordering-1214.md (new, only changed file)

---

*Study conducted 2026-12-15 on the 2026-12-14 wave-45 batch, reference date 2026-12-15.*
