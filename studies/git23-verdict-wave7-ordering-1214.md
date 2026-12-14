# git23 verdict-wave7-ordering 1214: verdict ordering inside the wave-7 batch (11:58:01-48Z, 15 rows)

Study date: 2026-12-14

Slug: `git23-verdict-wave7-ordering-1214` · Seat: git23 · This row: `t_261214121350674b10` (SL-GOAL fill23 cycle396; allocation git23 verdict-wave7-ordering) · Scope: for the 15 rows the brief lists as landed in the wave-7 sweep of 2026-12-14, what predicts a row's landed position inside the batch - true READY age, filed time, proxy age, builder-branch tip time, seat, or dispatch cohort - and which reporting rule keeps a queue position from being read as a seat-speed verdict? Deliverable: this file only - question, method (row sets + time fields, bands), results table (n + medians/rates), ranked recipe with deciding numbers, limits/unscanned scope, >=5 dated citations.

FILES: studies/git23-verdict-wave7-ordering-1214.md (new; this file only)

Stand-down (measured 2026-12-14 before this write): `studies/git23-verdict-wave7-ordering-1214.md` absent; brief CHECK red on the absent file. The pre-existing harness `opencode.json` modification (present before this row's first edit, measured 2026-12-14) is outside this brief, is restored before commit, and is never staged.

## STUDY note (FIRST-GO, written before the first body line)

- **ASKS:** One new file answering, with dated evidence and a ranked rule: inside the wave-7 sweep (15 row-commits in git clock 2026-12-14T11:58:01-11:58:48Z, brief hub window 12:01:09-43Z), what orders a row's landed position - true READY age, filed time, proxy age, builder-branch tip, seat, or dispatch cohort - and how must the fleet report that order so a queue slot is never quoted as a seat verdict? Deliverable: this file only - question, method (row sets + time fields, bands), results table (n + medians/rates), ranked recipe with deciding numbers, limits/unscanned scope, >=5 dated citations.
- **BEST:** Extend, do not rebuild. The ordering method, clock tiers, tau concordance and the hub-ordering bound are owned by `tests/test_git2_batch_landed_order_1214.py` (2026-12-14; wave-2 train n=14, filed tau -0.209, age-desc -0.511, cohort age-desc -0.508, seat tau +0.055, asserts :387-391) and by the wave-5/wave-6 predecessors `studies/git49-verdict-wave5-ordering-1214.md` and `studies/git49-verdict-wave6-ordering-1214.md` (2026-12-14). Same-seat cluster-timing form is owned by `studies/git23-verdict-cluster-timing-wave6b-1214.md` (2026-12-14). Gap owned here: wave-7 is the first measured batch that is a two-lane interleave - eight fresh fill18-cycle394 refill rows and seven accumulated backlog/plan rows land in one 47 s train - so cross-lane order and within-lane order are separately measurable, and the wave-6 "proxy age ascends inside a sub-batch" reading can be re-tested on a same-day, larger train.
- **DATA:** Measured 2026-12-14 in this worktree at HEAD `d80040de7062` (committer 2026-12-14T14:43:10Z), stdlib arithmetic over `git log --first-parent` committer times (the wave-7 block is 15 contiguous row-commits at 11:58:01-11:58:48Z, isolated by feed commits at 11:52:56Z -305 s before and 12:07:54Z +306 s after), `git log --all --grep=<row>` (builder tips: NIC 15/15), and row-id filing decode (tier D). The brief's hub window 12:01:09-43Z is tier B. Per-row READY/FIX/LANDED note seconds are not in this clone - `burst/supervisor.py:101-106` `notes_of` returns only `{by, note}` and drops the event `at` - so true READY age is NIC for 0/15 rows, never imputed.
- **PLAN:** (1) stand-down above; (2) fix the 15-row block by first-parent contiguity at HEAD and verify isolation; (3) tabulate per-row filed (D), commit (M), proxy age, seat, fill/cohort; (4) concordance of every key vs committer order, whole batch and inside each dispatch lane; (5) bound hub order from the brief window and commit span; (6) reconcile against git2, wave-5, wave-6; (7) ranked recipe by deciding numbers; (8) brief CHECK + freshness + full suite via checker; (9) commit only this file by explicit path.
- **DONE-10/10:** file exists non-empty; brief CHECK dated-count >= 5; question/method/results/ranked-recipe/limits all present with named row ids and timestamps; `git status` shows only this study file; full suite green.

Note on form: the kit preamble names `tools/test_study_door.py` as the FIRST-GO check; that path does not exist in this clone (measured 2026-12-14), so the house substitute used here and by the sibling 1214 studies is this embedded STUDY note plus the brief CHECK and the freshness tool; no door pass is claimed.

## Question

For the 15 rows the brief (fill23 cycle396) lists as landed in the wave-7 sweep - git2 `t_261214113428799680`, git5 `t_2612141134295e4e91`, git6 `t_261214091939141a65` and `t_261214092333d1b88a` (two rows), git8 `t_261214091943e44c84`, git9 `t_26121409233367b5c8`, git15 `t_2612140843380624d6`, git17 `t_26121408240197b49c`, git21 `t_261214113431eb534f`, git23 `t_261214113434658719`, git24 `t_26121411343729bf0d`, git26 `t_26121411344015f7f8`, git30 `t_26121411344549c20c`, git41 `t_2612141022289f38e1`, git50 `t_261214113449509e6b` - what predicts a row's position inside the batch: a verdict signal (true READY age, oldest first?), filed time, proxy age, builder-branch tip time, seat, or the dispatch cohort that queued it? A "verdict" here is the kit's own note vocabulary - READY/FIX at the gate, LANDED at the hub (`superleader/ready_note.py:98-99,107`, READY/LANDED parsed with branch+sha at :122-128, read 2026-12-14). Bands, fixed before results (2026-12-14, predecessor bands): dispatch cohort (fresh fill18-cycle394 refill vs accumulated backlog/plan), sub-batch (a single 47 s train here), seat band (git1-9 / git21-30 / git41-50 as points).

## Method

Four clocks plus two bounds, never conflated (all UTC; tier M = measured in-clone git, tier B = brief/hub relayed, tier D = row-id decode, tier NIC = not in clone):

- **Committer order (tier M, primary):** first-parent `git log` committer time at HEAD `d80040de7062` (2026-12-14T14:43:10Z). The only measured per-row order in-clone; used as a proxy for landed (judge) order, labelled as such - the git2 discipline (`tests/test_git2_batch_landed_order_1214.py:128-134`, 2026-12-14).
- **Filed time (tier D):** row-id decode, chars 2-14 as YYMMDDHHMMSS UTC.
- **Proxy age (Clock P):** `filed->commit` seconds per row. An upper bound for true READY age (it contains claim+build legs), never labelled READY age itself.
- **Builder-branch tip time (Clock B):** committer time of the final branch-tip commit naming the row (`git log --all --grep=<row>`). NIC for 15/15 rows at this HEAD: for every row the only object naming it is its own squash.
- **True READY->LANDED (Clock A):** NIC for this batch - per-row READY and LANDED note seconds are not in this clone (`burst/supervisor.py:101-106`, measured 2026-12-14). Hub LANDED exists only as the aggregate window 12:01:09-43Z (tier B, brief).
- **Order measure:** pairwise concordance inside each set (earlier-landed should carry the smaller key for filed/seat/age-asc, the larger proxy age for age-desc), tau = (conc-disc)/(conc+disc), plus adjacent-pair monotonicity. At n=15 there are 105 pairs; within the fresh lane n=8 gives 28 pairs and within the backlog lane n=7 gives 21, so lane taus are point readings and claim strength comes from the joint null across keys plus the cross-wave sign comparison.
- **Cohort:** dispatch lanes are read from the fill id in each landing subject. The eight `fill18-cycle394` rows are the fresh refill lane; the seven remaining rows carry `fill4-cycle392` (1), `fill9-cycle382` (1), `fill9-cycle380` (1), `fill10-cycle385` (2), or no fill tag (2 SL-PLAN rows) and are the accumulated backlog lane. The 15 commits are first-parent contiguous with no intervening commit (measured 2026-12-14).

## Results

### Batch rows in committer order (tier M/D, measured 2026-12-14, HEAD `d80040de7062`)

| Pos | Seat | Row | Filed (D) | Commit (M, UTC) | Proxy age (s) | Lane | Fill / tag |
|---:|---|---|---|---|---:|---|---|
| 1 | git9 | t_26121409233367b5c8 | 2026-12-14T09:23:33Z | 11:58:01Z `23bcb00debc8` | 9268 | backlog | SL-PLAN |
| 2 | git41 | t_2612141022289f38e1 | 10:22:28Z | 11:58:04Z `423cf9beec67` | 5736 | backlog | fill4-cycle392 |
| 3 | git50 | t_261214113449509e6b | 11:34:49Z | 11:58:05Z `a05660b00b38` | 1396 | fresh | fill18-cycle394 |
| 4 | git5 | t_2612141134295e4e91 | 11:34:29Z | 11:58:15Z `f7e85c23798b` | 1426 | fresh | fill18-cycle394 |
| 5 | git6 | t_261214091939141a65 | 09:19:39Z | 11:58:17Z `9ce90073c7f6` | 9518 | backlog | fill10-cycle385 |
| 6 | git2 | t_261214113428799680 | 11:34:28Z | 11:58:27Z `dbbd9a9c0bd2` | 1439 | fresh | fill18-cycle394 |
| 7 | git15 | t_2612140843380624d6 | 08:43:38Z | 11:58:29Z `664e676fb88f` | 11691 | backlog | fill9-cycle382 |
| 8 | git30 | t_26121411344549c20c | 11:34:45Z | 11:58:31Z `e2231824f68f` | 1426 | fresh | fill18-cycle394 |
| 9 | git17 | t_26121408240197b49c | 08:24:01Z | 11:58:33Z `5b9d88692e59` | 12872 | backlog | fill9-cycle380 |
| 10 | git26 | t_26121411344015f7f8 | 11:34:40Z | 11:58:35Z `547a293f3084` | 1435 | fresh | fill18-cycle394 |
| 11 | git6 | t_261214092333d1b88a | 09:23:33Z | 11:58:37Z `02c982eef44b` | 9304 | backlog | SL-PLAN |
| 12 | git21 | t_261214113431eb534f | 11:34:31Z | 11:58:39Z `4c2386002023` | 1448 | fresh | fill18-cycle394 |
| 13 | git23 | t_261214113434658719 | 11:34:34Z | 11:58:42Z `d5c86de78dab` | 1448 | fresh | fill18-cycle394 |
| 14 | git8 | t_261214091943e44c84 | 09:19:43Z | 11:58:45Z `06362ae6c67e` | 9542 | backlog | fill10-cycle385 |
| 15 | git24 | t_26121411343729bf0d | 11:34:37Z | 11:58:48Z `9634ba6f3930` | 1451 | fresh | fill18-cycle394 |

Batch shape (2026-12-14): a single 47 s train, 11:58:01-11:58:48Z, with adjacent gaps 3,1,10,2,10,2,2,2,2,2,2,3,3,3 s (median 2 s, mean 3.36 s). Eight rows are the fresh `fill18-cycle394` refill cohort; seven are the accumulated backlog/plan cohort. The brief's seat list (git2,5,6x2,8,9,15,17,21,23,24,26,30,41,50) and its "8 fill18 rows" tally both match this block exactly.

### The batch is a two-lane interleave, not a single queue (2026-12-14)

Landed lane sequence by position: `O O F F O F O F O F O F F O F` (O = backlog, F = fresh). Eleven of the 14 adjacent transitions switch lane (0.786); the only same-lane adjacencies are positions 1-2 (O,O), 3-4 (F,F) and 12-13 (F,F). Positions 5-12 alternate O/F for eight consecutive rows. Fresh positions are 3,4,6,8,10,12,13,15; backlog positions are 1,2,5,7,9,11,14.

| Lane | n | Landed positions | Filed span (s) | Median proxy age (s) | Fills |
|---|---:|---|---:|---:|---|
| Fresh (fill18-cycle394) | 8 | 3,4,6,8,10,12,13,15 | 21 | 1437.0 | 1 fill, 8 rows |
| Backlog (accumulated) | 7 | 1,2,5,7,9,11,14 | 7107 | 9518 | 2 plan + 3 fills |
| Whole batch | 15 | 1-15 | 7107 | 1451.0 | 2 lanes |

The fresh lane's filed window is 21 s wide (11:34:28-11:34:49Z); the whole backlog lane's filed window is 7107 s wide (08:24:01-10:22:28Z). The batch drains the two lanes in a near-round-robin, so a row's position is mostly its lane's turn, not its age.

### Concordance: does any key predict position? (2026-12-14)

| Key (earlier-landed should...) | Set | Pairs | Conc | Disc | Tie | Tau | Adjacent |
|---|---|---|---:|---:|---:|---:|---:|
| Filed asc | whole batch n=15 | 105 | 55 | 49 | 1 | +0.058 | 8/14 |
| Proxy age asc | whole batch n=15 | 105 | 60 | 43 | 2 | +0.165 | 6/14 |
| Proxy age desc | whole batch n=15 | 105 | 43 | 60 | 2 | -0.165 | - |
| Seat asc | whole batch n=15 | 105 | 55 | 49 | 1 | +0.058 | 9/14 |
| Filed asc | fresh lane n=8 | 28 | 13 | 15 | 0 | -0.071 | - |
| Proxy age asc | fresh lane n=8 | 28 | 24 | 2 | 2 | +0.846 | - |
| Filed asc | backlog lane n=7 | 21 | 7 | 13 | 1 | -0.300 | - |
| Proxy age asc | backlog lane n=7 | 21 | 15 | 6 | 0 | +0.429 | - |
| Builder tip asc | all 15 | - | - | - | - | NIC | - |

No key predicts the whole batch: filed +0.058, seat +0.058, proxy age +0.165 are all indistinguishable from a coin at these pair counts. The one large reading, proxy age asc +0.846 inside the fresh lane, is construction-confounded: age = commit - filed, the fresh lane's filed span (21 s) is half its commit span (43 s), so age-asc there mostly restates commit order and is not a READY-age verdict.

### Same-day sign comparison across waves (2026-12-14)

| Batch | n | Filed tau | Proxy-age tau | Seat tau | Source |
|---|---:|---:|---:|---:|---|
| wave-2 (08:47Z) | 14 | -0.209 | -0.511 (desc) | +0.055 | `tests/test_git2_batch_landed_order_1214.py:387-391` |
| wave-5 | 4 | +0.667 | +0.667 (desc) | -1.000 (desc) | `studies/git49-verdict-wave5-ordering-1214.md` |
| wave-6 | 13 | -0.128 | +0.455 (asc) | +0.077 | `studies/git49-verdict-wave6-ordering-1214.md` |
| wave-7 (this) | 15 | +0.058 | +0.165 (asc) | +0.058 | this study, 2026-12-14 |

Filed tau flips sign across four same-day batches (-0.209, +0.667, -0.128, +0.058) and seat stays null in every batch large enough to read (wave-2 +0.055, wave-6 +0.077, wave-7 +0.058). No portable filing or seat key survives the day.

### Hub pairing bound (2026-12-14)

The brief relays wave-7's hub window as 12:01:09-43Z (34 s, tier B); the measured git committer window for the same 15 rows is 11:58:01-48Z (47 s, tier M). Aligning the windows gives a commit->hub delay of 175-188 s. But the hub span (34 s) is narrower than the commit span (47 s), and any permutation of 15 rows can be laid into a 34 s window regardless of commit order, so hub LANDED order is unassigned from in-clone records: committer order must never be quoted as hub order. This is the same shape as the git2 bound (110 s window vs 60 s train) and the wave-6 bound (3526 s window vs 1786 s sweep), tightened to a single tight train.

## Findings

1. **No in-clone clock is a verdict for wave-7.** Whole-batch filed tau +0.058 (55/104 pairs), seat +0.058 (55/104), proxy-age asc +0.165 (60/103); true READY age is NIC 0/15 and builder tips are NIC 15/15 (2026-12-14). The batch's order is queue order, and nothing measured explains a row's slot.
2. **Wave-7 drains two dispatch lanes in a near-round-robin.** Eight fresh `fill18-cycle394` rows and seven backlog/plan rows alternate across 11/14 adjacent transitions (0.786), with positions 5-12 strictly alternating O/F. Lane is the strongest visible structure (2026-12-14).
3. **The fresh-lane age-ascending reading is not a READY-age rule.** Fresh lane proxy-age asc +0.846 (24/26 non-tie pairs) rests on an age built from commit minus filed with a 21 s filed span against a 43 s commit span; the older backlog lane reads only +0.429 (15/21) and filed-asc -0.300. Neither is a verdict clock, and the sign is not portable (wave-5 age-desc +0.667, wave-2 age-desc -0.511; 2026-12-14).
4. **Filed order and seat order are day-wide nulls.** Filed tau flips -0.209/+0.667/-0.128/+0.058 across wave-2/5/6/7; seat is +0.055/+0.077/+0.058 in the three batches large enough to read, and wave-5's -1.000 is an n=4 confound with reverse-filed order (2026-12-14). No filed-first, oldest-first or seat-drain rule is carried out.
5. **Hub landed order is unassigned, not merely noisy.** The relayed 34 s hub window (12:01:09-43Z) is narrower than the 47 s commit window (11:58:01-48Z), so any permutation fits; the 175-188 s commit->hub delay is a relay offset, never a per-row landed clock (2026-12-14).

## Ranked recipe (first = do first; deciding numbers)

| Rank | Rule | Deciding numbers |
|---|---|---|
| 1 (WINNER) | **Read a multi-lane batch as an interleaved dispatch drain, never as one age-ordered train. Stamp each landed row with its dispatch cohort (fill id) and report the lane sequence and switch rate.** A retro line for a batch prints n, span, gaps, hub window, lane sequence, switch rate, and `hub order: unassigned` whenever the relayed window is narrower than the commit span. | Wave-7: 15 rows in 47 s; fresh positions 3,4,6,8,10,12,13,15 vs backlog 1,2,5,7,9,11,14; 11/14 switches (0.786); whole-batch filed +0.058, seat +0.058 (2026-12-14). |
| 2 | **Judge at lane level, not position level.** Lane mix and drain cadence are actionable; a row's slot inside a 47 s interleave is not. | Fresh lane 8 rows, 21 s filed span, median age 1437 s; backlog lane 7 rows, 7107 s filed span, median age 9518 s; positions 5-12 strictly alternate (2026-12-14). |
| 3 | **Quote proxy age only inside a lane and label it construction-confounded; never merge it into READY age.** | Fresh lane age-asc +0.846 is dominated by commit order (filed span 21 s vs commit span 43 s); true READY->LANDED NIC 15/15; builder tips NIC 15/15 (2026-12-14). |
| 4 | **Report hub landed order as unassigned on a tight train.** A relayed hub window narrower than the commit span cannot order rows. | Hub window 34 s (12:01:09-43Z) vs commit window 47 s (11:58:01-48Z); commit->hub delay 175-188 s; any permutation fits (2026-12-14). |
| 5 (REJECTED) | **Predict or enforce filed-first / oldest-first / youngest-first / seat-drain order inside a batch.** | Filed tau flips -0.209/+0.667/-0.128/+0.058 across wave-2/5/6/7; seat +0.055/+0.077/+0.058; oldest-first (age-desc) -0.165 whole batch and -0.846 within the fresh lane; all null or sign-unstable (2026-12-14). |

Winner: rule 1. It is the only reading consistent with every measured key on all four same-day batches and with the in-repo queue code, which appends and pops from the front with no sort (`superleader/landing_queue.py` enqueue :371, dequeue `pop(0)` :480, read 2026-12-14) - stored order, not age order. The two-lane interleave adds one fact wave-6 could not show: a batch can drain two dispatch queues at once, so position is a queue slot, never a seat verdict.

Measurable check for the winner (DONE WHEN for its follow-up): at the next multi-lane batch freeze, the lander/retro output prints per batch `n, span, gaps, hub window, lane sequence by fill id, switch rate, READY-age readable x/n`, flags `hub order: unassigned` when the hub window is narrower than the commit span, and a recomputation from git at that HEAD reproduces the committer table exactly (as positions 1-15 reproduce here at `d80040de7062`, 2026-12-14).

## Limits / unscanned scope

- **True READY->LANDED per row is NIC for this batch.** Per-row READY/FIX/LANDED note seconds are not in this clone (no board export; `burst/supervisor.py:101-106` drops event `at`, measured 2026-12-14), so Clock A order and true READY-age order are untested here. Filed (tier D) and proxy age (Clock P, construction-confounded) are the only clocks measured.
- **Hub LANDED order is unassigned.** The brief relays 12:01:09-43Z (tier B) while the measured git window is 11:58:01-48Z (tier M); the 175-188 s gap is treated as a relay offset, not a per-row clock. The brief's stated window and the measured commit clock differ by ~3 minutes; whether that gap is a push/land relay or a brief transcription difference is unscanned in this clone.
- **Builder-tip clock is 0/15.** No branch-tip object naming any of the 15 rows exists in this clone at HEAD `d80040de7062` (measured 2026-12-14); each row is named by exactly one object, its own squash. Whether tips were never pushed under row-naming subjects or were garbage-collected is unscanned.
- **n=15 is one batch on one day (2026-12-14).** Lane taus rest on 28 and 21 pairs (one flip moves tau by 0.071/0.095); the claim is the joint null across keys plus the cross-wave sign flip, never the +0.846 reading alone.
- **Filed decode is tier D.** Ages inherit any row-id decode error; the lane split is corroborated by the fill ids in the landing subjects themselves (fill18-cycle394, fill4-cycle392, fill9-cycle380/382, fill10-cycle385, SL-PLAN), but per-row decode is not independently hub-verified in-clone.
- **The backlog lane is heterogeneous.** It mixes two SL-PLAN rows, two fill10-cycle385 rows, one fill4-cycle392 row and two fill9 rows (cycle380/382). Whether plan rows share a queue with study rows, and whether the five fills drain as one lane or several, is unscanned; the batch reads as two lanes at the coarse fresh-vs-accumulated level only.
- **No claim, no READY, no seat score.** The clone carries no claim clock, READY second, or seat-score field (`burst/supervisor.py:101-106`), so a seat-speed versus queue-position comparison cannot be tested; rule 1 is a reporting discipline, not a proven speed law.
- **Cycle396 wave-7 audit siblings unscanned.** The brief names prior fills in flight and instructs cite-don't-duplicate (git8 double-landing-wave7-rework, git12 claimed-to-land-cycle-time-wave7, git15 seat-claim-age-distribution-wave7, git17 verdict-cluster-timing-wave7, git21 help-escape-resolution-rate-wave7, git24 ready-to-land-speed-wave7, git26 squash-share-wave7, git30 fix-landed-recovery-wave7, git41 seat-wave7-pace, git42 refill-claim-latency-wave7, git46 fix-to-landed-wave7, git50 fix-to-landed-wave7b and the rest). No file by those slugs exists in this worktree at HEAD `d80040de7062` (measured 2026-12-14), so their evidence legs are neither duplicated nor relied on; if they land after this freeze their windows are a later study's input, not this one's.
- **External lander unscanned.** The burst_lander implementation is not in this repo (searched 2026-12-14, following git2); queue citations describe the in-repo pass only. Whether the external lander interleaves lanes by a key this clone cannot see is unscanned.

## Sources (dated; reference date 2026-12-14)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's brief (fill23 cycle396, allocation git23 verdict-wave7-ordering): 15 wave-7 rows named by seat; hub window 12:01:09-43Z; "incl. 8 fill18 rows"; probe claimed35/todo3/blocked12; named wave-7 siblings in flight (cite, do not duplicate) | 2026-12-14 | tool (row brief) | Batch definition, seats, hub window, in-flight list |
| S2 | `git log --first-parent` recomputed this run at HEAD `d80040de7062` (committer 2026-12-14T14:43:10Z): 15 contiguous row-commits 11:58:01-11:58:48Z, spans/gaps, isolation 305 s/306 s to feed commits `cb1273d8bfc3`/`52c652f53800`, fill ids per subject | 2026-12-14 | tool (git measurement) | All tier-M times, gaps, lane split, concordance |
| S3 | `git log --all --grep=<row>` for all 15 row ids (builder tips: 1 object each = own squash, NIC 15/15; measured 2026-12-14) | 2026-12-14 | tool (git measurement) | Builder-tip NIC |
| S4 | `tests/test_git2_batch_landed_order_1214.py` (git2 batch-landed-order, 2026-12-14; wave-2 train n=14: filed -0.209 (36/91), age-desc -0.511 (22/68/1), cohort age-desc -0.508, seat +0.055 (48/91); committer-proxy label :128-134; asserts :387-391) | 2026-12-14 | method | Cross-wave comparator, hub-bound method, tau formula |
| S5 | `studies/git49-verdict-wave6-ordering-1214.md` (wave-6 predecessor, 2026-12-14; n=13 train, filed +0.058-equivalent -0.128 (34/78), proxy-age-asc +0.455 (56/77), seat +0.077 (42/78), hub order unassigned, S1/S2 age-asc +1.000) | 2026-12-14 | method | Same-day comparator, sign-flip context, form |
| S6 | `studies/git49-verdict-wave5-ordering-1214.md` (wave-5 predecessor, 2026-12-14; n=4 train, filed +0.667, age-desc +0.667, seat-desc +1.000, pairing width 41 s) | 2026-12-14 | method | Same-day same-size comparator, sign-flip evidence |
| S7 | `studies/git23-verdict-cluster-timing-wave6b-1214.md` (same-seat predecessor, 2026-12-14; wave-6 burst spans 75/35/9 s, gaps/silences, tier discipline) | 2026-12-14 | method | Same-seat form, burst/gap vocabulary |
| S8 | `burst/supervisor.py` (`notes_of` drops event `at`, :101-106) and `superleader/ready_note.py` (READY/FIX/LANDED kinds :98-99, `parse` fills branch+sha for READY/LANDED :107,:122-128), read 2026-12-14 | 2026-12-14 | tool | Why true READY/LANDED seconds are NIC; verdict vocabulary |
| S9 | `superleader/landing_queue.py` (enqueue appends :371, dequeue `pop(0)` :480, no sort in module), read 2026-12-14 | 2026-12-14 | tool | Stored-order mechanism behind rule 1 |
| S10 | `tools/study_freshness_check.py` (dated-source freshness gate, read 2026-12-14) | 2026-12-14 | tool | Dated-source discipline |

Dated tally: S1-S10 = 10 dated sources, all 2026-12-14, inside the 60-day tool threshold at reference date 2026-12-14.

## CHECK

Brief CHECK: `test -f studies/git23-verdict-wave7-ordering-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git23-verdict-wave7-ordering-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git23-verdict-wave7-ordering-1214.md --today 2026-12-14` (expect exit 0, no STALE line).

Scope: this row's committed diff is only `studies/git23-verdict-wave7-ordering-1214.md`; the harness `opencode.json` edit is restored and never staged.

## FILES

studies/git23-verdict-wave7-ordering-1214.md (new, this file only)

---

*Study conducted 2026-12-14, reference date 2026-12-14.*
