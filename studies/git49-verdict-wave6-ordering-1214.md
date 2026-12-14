# git49 verdict-wave6-ordering 1214: verdict ordering inside the wave-6 sweep (three sub-batches, one hub window)

Study date: 2026-12-14

Slug: `git49-verdict-wave6-ordering-1214` · Seat: git49 · This row: `t_261214113447eaf66a` (SL-GOAL fill18 cycle394; allocation git49 verdict-wave6-ordering) · Scope: for the 13 rows the brief lists as landed in the wave-6 sweep of 2026-12-14 (hub 10:46-11:15Z, tier B), does any clock available in this clone - true READY age, filed time, proxy age (filed->commit), builder-branch tip time, seat, or refill-fill cohort - predict their landed order inside each sub-batch, and which reporting rule stops the sweep from being read as a READY-age verdict?

FILES: studies/git49-verdict-wave6-ordering-1214.md (new; this file only)

Stand-down (measured 2026-12-14 before this write): `studies/git49-verdict-wave6-ordering-1214.md` absent; brief CHECK red on the absent file. The pre-existing harness `opencode.json` modification (present before this row's first edit, measured 2026-12-14) is outside this brief, is restored before commit, and is never staged.

## STUDY note (FIRST-GO, written before the first body line)

- **ASKS:** One new file answering, with dated evidence and a ranked rule: inside the wave-6 sweep (13 rows landed 2026-12-14 in git clock 10:43:21-11:13:07Z, hub window 10:46-11:15Z), what orders a row's landed position - true READY age, filed, proxy age, builder tip, seat, or refill cohort - separately inside each of the three sub-batches and across the sweep. Deliverable: this file only - question, method (row sets + time fields, bands), results table (n + medians/rates), ranked recipe with deciding numbers, limits/unscanned scope, >=5 dated citations.
- **BEST:** Extend, do not rebuild. Method, clock tiers, tau concordance and the hub-order bound are owned by `tests/test_git2_batch_landed_order_1214.py` (2026-12-14; 08:47Z train n=14, filed tau -0.209, proxy-age-desc -0.511, cohort age-desc -0.508, seat tau +0.055, asserts at :387-391) and by the wave-5 predecessor `studies/git49-verdict-wave5-ordering-1214.md` (2026-12-14; wave-5 train n=4, filed +0.667, age-desc +0.667, seat-desc +1.000, pairing width 41 s vs 13 s train). Gap owned here: wave-6 is not a 13 s train but a ragged sweep - three sub-batches (75 s, 35 s, 9 s) split by 815 s and 852 s silences, five filed cohorts - so for the first time within-batch order and cross-cohort drain order are separately measurable, and the same-cohort age sign can be tested against a same-day, same-size comparator (wave-5's 4-row fill4 train vs wave-6's 4-row fill4 sub-batch).
- **DATA:** Measured 2026-12-14 in this worktree at HEAD `f8b0d9208d87` (committer 2026-12-14T11:13:07Z), stdlib arithmetic over `git log --first-parent HEAD~13..HEAD` committer times (13 contiguous squash commits, no intervening commit; previous first-parent commit `16a877b465f0` at 2026-12-14T10:28:26Z, 895 s before the train), `git log --all --grep=<row>` (builder tips: NIC 13/13), and row-id filing decode (tier D). Hub batch window 10:46-11:15Z and probe 2026-12-14T11:17Z are tier B (this row's brief). Per-row READY/FIX/LANDED note seconds are not in this clone - `burst/supervisor.py:101-106` `notes_of` returns only `{by, note}` and drops the event `at` - so true READY age is NIC for 0/13 rows, never imputed.
- **PLAN:** (1) stand-down above; (2) fix the 13-row sweep by first-parent contiguity at HEAD and verify isolation; (3) tabulate per-row filed (D), commit (M), proxy age, builder tip (NIC this clone); (4) concordance of each key vs committer order, whole sweep and inside each sub-batch and cohort block; (5) bound hub order from the commit->hub offset range; (6) reconcile against git2 and the wave-5 predecessor, especially the age sign on same-size fill4 cohorts; (7) ranked recipe by deciding numbers; (8) brief CHECK + freshness + full suite via checker; (9) commit only this file by explicit path.
- **DONE-10/10:** file exists non-empty; brief CHECK dated-count >= 5; question/method/results/ranked-recipe/limits all present with named row ids and timestamps; `git status` shows only this study file; full suite green.

Note on form: the kit preamble names `tools/test_study_door.py` as the FIRST-GO check; that path does not exist in this clone (measured 2026-12-14). The house substitute used here and by the sibling 1214 studies is this embedded STUDY note plus the brief CHECK and the freshness tool; no door pass is claimed.

## Question

For the 13 rows the brief (probe 2026-12-14T11:17Z) lists as landed in the wave-6 sweep - git2 `t_2612141022257c61cc`, git22 `t_26121408531338fad3`, git28 `t_261214085317a77f0c`, git29 `t_261214085319f31ad4`, git23 `t_261214085315b8029f`, git30 `t_261214085320635994`, git50 `t_261214103338b66d52`, git25 `t_261214103334806a91`, git49 `t_261214103336025625`, git5 `t_2612141033327b169c`, git26 `t_261214082405104828`, git21 `t_261214084339ebdc58`, git24 `t_261214082403818f8c` - what predicts a row's position inside the train: a verdict signal (true READY age, oldest first?), filed time, proxy age, builder-tip time, seat, or the refill-fill cohort that dispatched it? A "verdict" here is the kit's own note vocabulary - READY/FIX at the gate, LANDED at the hub (`superleader/ready_note.py:98-99,107`, READY/LANDED parsed with branch+sha at :122-128, read 2026-12-14). Bands, fixed before results (2026-12-14, predecessor bands): filed cohort (08:24Z pair, 08:43Z single, 08:53Z block of five, 10:22Z single, 10:33Z block of four, tier D), sub-batch (three git-clock trains inside one hub window), seat band (git1-9 / git21-30 / git49-50 as points).

## Method

Four clocks plus two bounds, never conflated (all UTC; tier M = measured in-clone git, tier B = brief/hub relayed, tier D = row-id decode, tier NIC = not in clone):

- **Committer order (tier M, primary):** first-parent `git log` committer time at HEAD `f8b0d9208d87` (2026-12-14T11:13:07Z). The only measured per-row order in-clone; used as proxy for landed (judge) order, labelled as such - the git2 discipline (`tests/test_git2_batch_landed_order_1214.py:128-134`, 2026-12-14).
- **Filed time (tier D):** row-id decode, chars 2-14 as YYMMDDHHMMSS UTC.
- **Proxy age (Clock P):** `filed->commit` seconds per row. An upper bound for true READY age (it contains claim+build legs), never labelled READY age itself.
- **Builder-tip time (Clock B):** committer time of the final branch-tip commit naming the row (`git log --all --grep=<row>`). NIC for 13/13 rows at this HEAD: for every row the only object naming it is its own squash. Even the wave-5 study's three tip objects (`3ededb50cceb`, `020bd88a51fe`, `bd9874057122`, cited in `studies/git49-verdict-wave5-ordering-1214.md` at 2026-12-14) do not resolve here - measured 2026-12-14 - so Clock B is unavailable in this clone outright and its wave-5 readings are cited as relayed, never re-measured.
- **True READY->LANDED (Clock A):** NIC for this sweep - per-row READY and LANDED note seconds are not in this clone (`burst/supervisor.py:101-106`, measured 2026-12-14). Hub LANDED exists only as the aggregate window 10:46-11:15Z (tier B, brief probe 2026-12-14T11:17Z).
- **Order measure:** pairwise concordance inside each set (earlier-landed should carry the smaller key for filed/seat/tip-asc, the larger proxy age for age-desc), tau = (conc-disc)/(conc+disc), plus adjacent-pair monotonicity. At n=13 there are 78 pairs; per sub-batch n=6/4/3 give 15/6/3 pairs, so every sub-batch tau is a point reading and the claim strength comes from the joint reading with git2 (n=14) and the wave-5 train (n=4), all 2026-12-14.
- **Cohort:** the 13 squash commits are first-parent positions HEAD-12..HEAD at `f8b0d9208d87`, contiguous with no intervening commit (measured 2026-12-14); the previous first-parent commit (`16a877b465f0`, 2026-12-14T10:28:26Z) sits 895 s before position 1, so the sweep is isolated.

## Results

### Sweep rows in committer order (tier M/D, measured 2026-12-14, HEAD `f8b0d9208d87`)

| Pos | Seat | Row | Filed (D) | Commit (M, UTC) | Proxy age (s) | Builder tip (M) | Sub-batch / fill |
|---:|---|---|---|---|---:|---|---|
| 1 | git2 | t_2612141022257c61cc | 2026-12-14T10:22:25Z | 10:43:21Z `b1dcd766ad12` | 1256 | NIC | S1 / fill4 cycle392 |
| 2 | git22 | t_26121408531338fad3 | 08:53:13Z | 10:44:13Z `30ae4afbb9c0` | 6660 | NIC | S1 / fill15 cycle383 |
| 3 | git28 | t_261214085317a77f0c | 08:53:17Z | 10:44:21Z `75acc2a3082a` | 6664 | NIC | S1 / fill15 cycle383 |
| 4 | git29 | t_261214085319f31ad4 | 08:53:19Z | 10:44:23Z `39f6daebcb72` | 6664 | NIC | S1 / fill15 cycle383 |
| 5 | git23 | t_261214085315b8029f | 08:53:15Z | 10:44:29Z `d1028e0aa378` | 6674 | NIC | S1 / fill15 cycle383 |
| 6 | git30 | t_261214085320635994 | 08:53:20Z | 10:44:36Z `59bf04ec1792` | 6676 | NIC | S1 / fill15 cycle383 |
| 7 | git50 | t_261214103338b66d52 | 10:33:38Z | 10:58:11Z `931e4d539fdb` | 1473 | NIC | S2 / fill4 cycle393 |
| 8 | git25 | t_261214103334806a91 | 10:33:34Z | 10:58:18Z `5fd90f15e2ce` | 1484 | NIC | S2 / fill4 cycle393 |
| 9 | git49 | t_261214103336025625 | 10:33:36Z | 10:58:39Z `23378e787e59` | 1503 | NIC | S2 / fill4 cycle393 |
| 10 | git5 | t_2612141033327b169c | 10:33:32Z | 10:58:46Z `e6829070dbd4` | 1514 | NIC | S2 / fill4 cycle393 |
| 11 | git26 | t_261214082405104828 | 08:24:05Z | 11:12:58Z `2298e59a8b2b` | 10133 | NIC | S3 / fill9 cycle380 |
| 12 | git21 | t_261214084339ebdc58 | 08:43:39Z | 11:13:00Z `52ce7112596e` | 8961 | NIC | S3 / fill9 cycle382 |
| 13 | git24 | t_261214082403818f8c | 08:24:03Z | 11:13:07Z `f8b0d9208d87` | 10144 | NIC | S3 / fill9 cycle380 |

Sweep shape (2026-12-14): git-clock span 1786 s (29 m46 s) in three sub-batches with two long silences - S1 10:43:21-10:44:36Z (75 s, gaps 52/8/2/6/7 s), 815 s silence, S2 10:58:11-10:58:46Z (35 s, gaps 7/21/7 s), 852 s silence, S3 11:12:58-11:13:07Z (9 s, gaps 2/7 s). Hub window 10:46-11:15Z (tier B) covers all three. The brief's listing order (git2,5,21,22,23,24,25,26,28,29,30,49,50) is alphabetical, not land order; per-row hub seconds are NIC, so the listing is not hub flip order (see Hub bound).

### Concordance: does any key predict position? (2026-12-14)

| Key (earlier-landed should...) | Set | Pairs | Conc | Disc | Tau | Adjacent |
|---|---|---:|---:|---:|---:|---:|
| Filed asc | whole sweep n=13 | 78 | 34 | 44 | -0.128 | 6/12 |
| Proxy age desc (oldest first) | whole sweep n=13 | 77 (1 tie) | 21 | 56 | -0.455 | 2/11 |
| Proxy age asc (youngest first) | whole sweep n=13 | 77 (1 tie) | 56 | 21 | +0.455 | 9/11 |
| Seat asc | whole sweep n=13 | 78 | 42 | 36 | +0.077 | 4/12 |
| Seat desc | whole sweep n=13 | 78 | 36 | 42 | -0.077 | 4/12 |
| Filed asc, cross-cohort only | 61 | 61 | 25 | 36 | -0.180 | - |
| Filed asc, inside cohort | 17 | 17 | 9 | 8 | +0.059 | - |
| Proxy age asc | S1 n=6 | 15 (1 tie) | 14 | 0 | +1.000 | 4/4 |
| Proxy age asc | S2 n=4 | 6 | 6 | 0 | +1.000 | 3/3 |
| Proxy age asc | S3 n=3 | 3 | 2 | 1 | +0.333 | 1/2 |
| Seat desc | S2 n=4 | 6 | 5 | 1 | +0.667 | 2/3 |
| Builder tip asc | all 13 | - | - | - | NIC | - |

No key predicts the whole sweep. Two structural readings survive: cohort blocks, and an within-sub-batch age ordering whose sign is the opposite of wave-5's.

### Cohort blocks: drain order, not age order (2026-12-14)

| Cohort (filed, D) | n | Rows | Landed positions | Median proxy age (s) | Age band (s) |
|---|---:|---|---|---|---:|
| 08:24Z | 2 | git24, git26 | 13, 11 | 10138.5 | 10133-10144 |
| 08:43Z | 1 | git21 | 12 | 8961 (point) | - |
| 08:53Z | 5 | git22, git23, git28, git29, git30 | 2-6 | 6664 | 6660-6676 |
| 10:22Z | 1 | git2 | 1 | 1256 (point) | - |
| 10:33Z | 4 | git5, git25, git49, git50 | 7-10 | 1493.5 | 1473-1514 |
| All | 13 | - | 1-13 | 6664 | 1256-10144 (8.08x) |

The sweep is a cohort drain: the 08:53Z block holds positions 2-6 and the 10:33Z block positions 7-10, each contiguous with no interleaving; only the 08:43Z single splits the 08:24Z pair. Cohort order is not age order - cross-cohort filed-asc is 25/61 (tau -0.180), the youngest cohort (10:33Z, median 1493.5 s) drains second and the oldest (08:24Z, 10138.5 s) drains last, with git2 (10:22Z, 1256 s) leading the whole sweep. Sub-batch equals dispatch cohort: S1 = fill15 cycle383 (five 08:53Z rows) plus git2's fill4 cycle392, S2 = the four fill4 cycle393 rows, S3 = the three fill9 cycle380/382 rows - land order follows refill wave, not filed time.

### Within-sub-batch order: proxy age ascends (2026-12-14)

Inside S1 the six rows land in strictly ascending proxy age (1256, 6660, 6664, 6664, 6674, 6676 s; tau +1.000, 14/14 non-tie pairs, adjacent 4/4); inside S2 the four rows likewise ascend (1473, 1484, 1503, 1514 s; tau +1.000, 6/6, adjacent 3/3); S3's three rows ascend on 2/3 (tau +0.333). Proxy-age-desc - the oldest-READY-first reading - is contradicted at tau -1.000 in both the two cohorts large enough to test (0/14 and 0/6 concordant). The two tight age bands are one build cycle wide (08:53Z: 16 s; 10:33Z: 41 s), so within a cohort age-asc and filed-asc nearly coincide; the sub-batch readings say nothing about which, and neither is READY age (Clock A NIC).

### The same-day sign flip on same-size cohorts (2026-12-14)

wave-6's S2 (four fill4 cycle393 rows) and wave-5's whole train (four fill4 rows, `studies/git49-verdict-wave5-ordering-1214.md`, 2026-12-14) are same-day, same-size, same-source-cohort trains. wave-5: ages descend 7445, 7439, 4783, 4128 s (age-desc tau +0.667, filed +0.667, seat-desc +1.000). wave-6 S2: ages ascend 1473, 1484, 1503, 1514 s (age-desc tau -1.000, filed-asc tau -0.667). Opposite signs on both keys across two same-size trains of the same refill family is the signature of stored-queue order with no portable key - and at n=4 (6 pairs) each flipped pair moves tau by 0.333.

### Seat (2026-12-14)

Whole-sweep seat-asc tau +0.077 (42/78) - a second independent null beside git2's 08:47Z train seat-asc +0.055 (48/91, `tests/test_git2_batch_landed_order_1214.py:391`, 2026-12-14). Seat-desc's +0.667 in S2 (and +1.000 in wave-5's n=4 train) is the confound trap: in both trains the seat-desc order is also the reverse-filed order, and the day's 169 pairs (git2 n=14 + this n=13... union 91+78) read null. Seat is not a drain rule.

### Hub order bound (2026-12-14)

Per-row commit->hub-flip offset lies in [-1627 s, +1899 s] (hub window 10:46:00-11:15:00Z tier B minus git committer range 10:43:21-11:13:07Z tier M): the window opens 159 s before the sweep's last commit and closes 1899 s after its first. That 3526 s feasible width is 1.97x the whole 1786 s sweep, so hub LANDED order is unassigned from in-clone records: any permutation consistent with the window is possible, and committer order must never be quoted as hub order. This is the same shape as the git2 bound (110 s width vs 60 s train, `tests/test_git2_batch_landed_order_1214.py:212-220`, 2026-12-14) and the wave-5 bound (41 s vs 13 s), scaled up.

## Findings

1. **No clock available in-clone is a verdict for this sweep.** True READY age is NIC for 0/13 rows (2026-12-14); filed (tier D) reads tau -0.128 whole-sweep and -0.180 cross-cohort; builder tips are NIC 13/13 in this clone. The sweep's order is cohort drain order, and nothing measured explains a row's slot inside its sub-batch.
2. **Within a sub-batch, proxy age ascends - and that sign is not portable.** S1 tau +1.000 (14/14), S2 +1.000 (6/6), S3 +0.333 (2/3); age-desc anti-predicts at -1.000 in the two testable sub-batches (2026-12-14). But wave-5's same-day, same-size fill4 train reads age-desc +0.667, and git2's 08:47Z train (n=14) reads age-desc -0.511 (`tests/test_git2_batch_landed_order_1214.py:389`, 2026-12-14). Three same-day trains, signs +, -, -: the ascending reading is this sweep's stored-queue shape, never a youngest-READY-first rule.
3. **Sub-batch equals refill dispatch cohort.** S1 = fill15 cycle383 + git2's fill4 cycle392, S2 = fill4 cycle393 x4, S3 = fill9 cycle380/382 x3 (2026-12-14). The 815 s and 852 s silences are dispatch boundaries, and cohort blocks are contiguous (08:53Z at 2-6, 10:33Z at 7-10) - the only interleave is the single 08:43Z row at position 12.
4. **Seat is a null across the day.** Seat-asc +0.077 here (42/78) and +0.055 at git2 (48/91), both 2026-12-14; seat-desc's +0.667 in S2 is confounded with reverse-filed order. No seat rule is carried out of this sweep.
5. **Hub order remains unassigned, by a wider margin than either predecessor.** Feasible offset width 3526 s vs 1786 s sweep (1.97x; 2026-12-14), vs 41 s vs 13 s in wave-5 and 110 s vs 60 s at git2. Per-row hub seconds are NIC, so the 10:46-11:15Z window cannot order these 13 rows and the probe (2026-12-14T11:17Z, 120 s after the window end) adds no per-row seconds.

## Ranked recipe (first = do first; deciding numbers)

| Rank | Rule | Deciding numbers |
|---|---|---|
| 1 (WINNER) | **Read a sweep as cohort-drain blocks, never as an age-ordered train. Report cohort blocks and clock labels; make order auditable by stamping READY/LANDED seconds + pass id per row at judge time.** Every retro line for a sweep prints: n, sub-batch spans and silences, hub window, pairing width, filed-cohort blocks, per-cohort age bands, and `hub order: unassigned` whenever pairing width exceeds sweep span. | Cohort blocks contiguous (08:53Z at 2-6, 10:33Z at 7-10, 2026-12-14); cross-cohort filed tau -0.180 (25/61); true READY readable 0/13 (2026-12-14); pairing width 3526 s vs 1786 s sweep. |
| 2 | **Judge at sub-batch level, not position level.** A whole sub-batch late vs its dispatch cohort is actionable; a row's slot inside a 9-75 s sub-batch is not. | Three sub-batches (75 s, 35 s, 9 s) split by 815 s/852 s silences; 9/13 rows sit inside two contiguous cohort blocks; sub-batch = refill cohort (fill15/383, fill4/393, fill9/380). |
| 3 | **Quote the builder-tip clock as NIC where objects are absent, never impute, and never merge proxy age into READY age.** | Tips NIC 13/13 at HEAD `f8b0d9208d87` (2026-12-14); wave-5's three tip objects also unresolvable here - its tip readings are relayed citations only; proxy-age bands inside cohorts are one build cycle wide (16 s, 41 s). |
| 4 (REJECTED) | **Predict or enforce oldest-READY-first, youngest-first, or seat drain order inside a sweep.** | Oldest-first (proxy): age-desc tau -0.455 whole sweep, -1.000 in S1 and S2. Youngest-first: +1.000 in S1/S2 but -0.667 in wave-5's same-day same-size fill4 train and -0.511 at git2 (n=14) - sign flip kills the rule. Seat-asc: +0.077 here vs +0.055 at git2; seat-desc +1.000 at n=4 is the confound trap. All anti- or null-predict on the joint evidence. |

Winner: rule 1. It is the only reading consistent with every measured key on all three same-day sweeps (filed -0.128 here at n=13, +0.667 at wave-5 n=4, -0.209 at git2 n=14, 2026-12-14), with the wild within-cohort age signs (+1.000 here vs +0.667 desc at wave-5), and with the in-repo queue code, which appends and pops from the front with no sort (`superleader/landing_queue.py` enqueue :371, dequeue `pop(0)` :480, read 2026-12-14) - stored order, not age order. Rules 2-3 cost one reporting line each; rule 4 is rejected on deciding numbers above.

Measurable check for the winner (DONE WHEN for its follow-up): at the next sweep freeze, the lander/retro output prints per sweep `n, sub-batch spans, silences, hub window, pairing width, cohort blocks, per-cohort age bands, READY-age readable x/n`, flags `hub order: unassigned` when width > span, and a recomputation from git at that HEAD reproduces the committer table exactly (as positions 1-13 reproduce here at `f8b0d9208d87`, 2026-12-14).

## Limits / unscanned scope

- **True READY->LANDED per row is NIC for this sweep.** Per-row READY/FIX/LANDED note seconds are not in this clone (no board export; `burst/supervisor.py:101-106` drops event `at`, measured 2026-12-14), so Clock A order and true READY-age order are untested here - filed (tier D), proxy age (Clock P, construction-confounded: age embeds the commit time itself) are the only clocks measured, and the ascending age reading is explicitly not a READY-age claim.
- **Hub LANDED order is unassigned.** Only the aggregate window 10:46-11:15Z (tier B, brief probe 2026-12-14T11:17Z) plus the [-1627 s, +1899 s] offset bound (2026-12-14). Committer order is a proxy for judge order; a READY judged but held leaves no in-clone trace. The window's negative lower bound shows it is a relayed aggregate with tolerance, not a per-row envelope.
- **Builder-tip clock is 0/13.** No branch-tip object naming any of the 13 rows exists in this clone at HEAD `f8b0d9208d87` (measured 2026-12-14); whether tips were never pushed under row-naming subjects or were garbage-collected is unscanned. wave-5's tip readings are cited as relayed from `studies/git49-verdict-wave5-ordering-1214.md` (2026-12-14), not re-measured.
- **n=13 is one sweep on one day (2026-12-14).** Sub-batch taus rest on 15/6/3 pairs (one flip = 0.333/0.200/0.333 tau); the claim is the joint null across clocks plus the sign flip against wave-5 and git2, never the +1.000 readings alone.
- **Filed decode is tier D.** Ages inherit any row-id decode error; the cohort split is corroborated by the fill ids in the landing subjects themselves (fill15 cycle383, fill4 cycle392/393, fill9 cycle380/382, measured 2026-12-14), but per-row decode is not independently hub-verified in-clone.
- **Cycle394 wave-6 audit siblings unscanned.** The brief names prior fills in flight and instructs cite-don't-duplicate (git5 claimed-to-land-cycle-time-wave6, git23 verdict-cluster-timing-wave6b, git26 ready-to-land-speed-wave6, git50 fix-to-landed-wave6, git21 blocked-seat-recovery-wave6, git24 help-escape-resolution-rate-wave6, git30 fix-landed-recovery-wave6, git2 refill-claim-latency-wave6 and the other wave-6 slugs). No file by those slugs exists in this worktree at HEAD `f8b0d9208d87` (measured 2026-12-14), so their evidence legs are neither duplicated nor relied on; if they land after this freeze their window/proof lines are a later study's input, not this one's.
- **External lander unscanned.** The burst_lander implementation is not in this repo (searched 2026-12-14, following git2); queue citations describe the in-repo pass only. Whether the external lander sorts by a key this clone cannot see is unscanned.

## Sources (dated; reference date 2026-12-14)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's brief (fill18 cycle394, allocation git49 verdict-wave6-ordering): probe 2026-12-14T11:17Z; 13 landings git 10:46-11:15Z (git2,5,21,22,23,24,25,26,28,29,30,49,50) plus git1 newly blocked; named wave-6 audit siblings in flight (cite, do not duplicate) | 2026-12-14 | tool (row brief) | Sweep definition, hub window, probe, in-flight list |
| S2 | `git log --first-parent HEAD~13..HEAD` + `git log --all --grep=<row>` recomputed this run at HEAD `f8b0d9208d87` (committer 2026-12-14T11:13:07Z; 13 contiguous squashes 10:43:21-11:13:07Z, sub-batches 75 s/35 s/9 s with 815 s/852 s silences, isolation gap 895 s to `16a877b465f0`; builder tips NIC 13/13; fill ids per subject) | 2026-12-14 | tool (git measurement) | All tier-M times, sub-batches, concordance, cohort blocks, bands |
| S3 | `tests/test_git2_batch_landed_order_1214.py` (git2 batch-landed-order, 2026-12-14; 08:47Z train n=14: filed -0.209 (36 conc/55 disc), age-desc -0.511 (22/68/1 tie), cohort age-desc -0.508 (16/49/1 tie), seat +0.055 (48/91); asserts :387-391; committer-proxy label :128-134; hub bound :212-220) | 2026-12-14 | method | Cross-train comparator, hub-bound method |
| S4 | `studies/git49-verdict-wave5-ordering-1214.md` (wave-5 predecessor, landed `23378e787e59` 2026-12-14T10:58:39Z; train n=4, filed +0.667, age-desc +0.667, seat-desc +1.000, pairing width 41 s vs 13 s train, tips 3/4 relayed) | 2026-12-14 | method | Same-size same-day comparator, sign-flip evidence, form |
| S5 | `burst/supervisor.py` (`notes_of` drops event `at`, :101-106) and `superleader/ready_note.py` (READY/FIX/LANDED kinds :98-99, `parse` fills branch+sha for READY/LANDED :107,:122-128), read 2026-12-14 | 2026-12-14 | tool | Why true READY/LANDED seconds are NIC; verdict vocabulary |
| S6 | `superleader/landing_queue.py` (enqueue appends :371, dequeue `pop(0)` :480, no sort in module), read 2026-12-14 | 2026-12-14 | tool | Stored-order mechanism behind rule 1 |
| S7 | `studies/git13-batch-evidence-signature-1214.md` (2026-12-14; sampled-proofs legs, tier discipline, STUDY-note form for 1214 fills) | 2026-12-14 | method | Format, tier/NIC discipline |
| S8 | `studies/git2-post-land-refill-source-wave-1214.md` (position-1 row, landed `b1dcd766ad12` 2026-12-14T10:43:21Z; row `t_2612141022257c61cc` in its header) | 2026-12-14 | tool (git measurement) | Position-1 row identity, refill-source context |
| S9 | `studies/git25-pulse-release-outcomes-1214.md` (wave-5 sibling in this sweep, landed `5fd90f15e2ce` 2026-12-14T10:58:18Z; its header names row `t_261214103334806a91`) | 2026-12-14 | tool (git measurement) | Position-8 row identity and form |
| S10 | wave-5 position-2/4 rows as landed: git49 own predecessor carrier `23378e787e59` (2026-12-14T10:58:39Z, position 9 here) and git5 `e6829070dbd4` (2026-12-14T10:58:46Z, position 10 here) - fill4 cycle393 cohort | 2026-12-14 | tool (git measurement) | S2 cohort identity |

Dated tally: S1-S10 = 10 dated sources, all 2026-12-14, inside the 60-day tool threshold at reference date 2026-12-14.

## CHECK

Brief CHECK: `test -f studies/git49-verdict-wave6-ordering-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git49-verdict-wave6-ordering-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git49-verdict-wave6-ordering-1214.md --today 2026-12-14` (expect exit 0, no STALE line).

Scope: this row's committed diff is only `studies/git49-verdict-wave6-ordering-1214.md`; the harness `opencode.json` edit is restored and never staged.

## FILES

studies/git49-verdict-wave6-ordering-1214.md (new, this file only)