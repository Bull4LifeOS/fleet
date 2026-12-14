# git35 verdict-wave28-ordering 1214: verdict ordering inside the wave-28 batch (16 landings, 18:28:38-29:30Z, 52 s)

Study date: 2026-12-14

Slug: `git35-verdict-wave28-ordering-1214` · Seat: git35 · This row: `t_261214184337a81b1c`
(SL-GOAL fill8 cycle434; allocation git35 verdict-wave28-ordering) · Scope: for the lander pass
this row's brief implies as the wave-28 window - the 16 board-row landings at
2026-12-14T18:28:38Z-18:29:30Z (tier M) that emptied seats git25, git31, git35, git37, git39,
git40, git48 and git50 - **what orders a row's verdict position inside the batch**: filed time,
proxy age (filed→commit), dispatch-fill id (number / cycle), seat, or the sub-batch slice the
pass breaks into? Deliverable: this file only - question, method (row sets + time fields,
bands), results table (n + medians/rates), ranked recipe with deciding numbers,
limits/unscanned scope, >=5 dated citations.

FILES: studies/git35-verdict-wave28-ordering-1214.md (new; this file only)

## STUDY note (FIRST-GO, written before the first measurement line of this row)

Note on form: the kit names `tools/test_study_door.py` as this note's check; that path does not
exist in this checkout (measured 2026-12-14, `ls tools/` lists only `study_freshness_check.py`,
corroborated at `studies/git31-verdict-cluster-timing-wave28-1214.md:19`, 2026-12-14), so the
house substitute used here and by the sibling 1214 studies is this embedded note plus the brief
CHECK and the freshness tool; no door pass is claimed.

- **ASKS:** one dated-source study answering, with a ranked rule: inside the 16-landing wave-28
  pass, which key (if any) predicts a row's verdict position - filed time oldest-first or
  youngest-first, proxy age asc/desc, dispatch fill number/cycle, seat, or the sub-batch slice?
  At n=16 there are 120 pairs; the wave-27 sibling (`studies/git49-verdict-cluster-timing-wave27-1214.md`,
  2026-12-14) reported +0.500 filed concordance at n=8 and this seat's predecessor family has
  reported sign-unstable keys all day, so the question is whether wave-28 - the day's widest
  study-wave burst - breaks that pattern. Deliverable: this one new study file.
- **BEST:** extend, do not rebuild. The ordering method (committer order as a labelled proxy
  for landed order, filed as a row-id decode, proxy age as an upper bound never labelled READY
  age, `hub order: unassigned` whenever the pairing width exceeds the commit train) is owned by
  `tests/test_git2_batch_landed_order_1214.py` (2026-12-14) and carried by the same-seat trains
  `studies/git35-verdict-wave16-ordering-1214.md` (n=6, R A R A R A interleave, switch rate
  1.00) and `studies/git35-verdict-wave12-ordering-1214.md` and the sibling-mode carriers
  `tests/test_git31_batch14_verdict_order_1214.py` / `tests/test_git37_batch_verdict_spread_1214.py`
  (2026-12-14). The cluster/timing facts of wave-28 - 16 rows, 52 s, gaps
  3,2,3,2,5,6,4,3,2,3,2,2,9,3,3 s, one cluster 6-900 s, builder tips 0/16, hub window NIC - are
  owned by this row's in-pass sibling `studies/git31-verdict-cluster-timing-wave28-1214.md`
  (2026-12-14) and are cited, never re-measured. **Gap owned here:** the only wave-28 cohort
  table large enough (n=16, 120 pairs) to (a) run the full key sweep *stratified by lane and
  sub-batch slice* rather than whole-batch only, (b) test the eight refilled seats as a
  position stratum, (c) re-measure the wave-16 lane-interleave rule against a 11-lane /
  5-lane split, and (d) fix the ordering verdict with an adjacency-drift measure at a scale the
  n=6 wave-16 train could not reach.
- **DATA:** tier B = this row's brief (row `t_261214184337a81b1c`, 2026-12-14): eight seats
  emptied by routing-out/lease expiry with no git landing since BASE, zero-open on those eight,
  claimed20/todo26/blocked13, doubles git1,2,9,10,13,14,16,19,21,24,27,41,42,
  "verified limit100 at probe", scoped landed >=1786; the eight-file allocation. Tier M =
  in-clone measurement at this worktree's HEAD (first-parent `git log`, stdlib only), 2026-12-14.
  Tier D = row-id filed decode (chars 2-13, YYMMDDHHMMSS UTC). Tier NIC = not in this clone:
  per-row READY/FIX/LANDED note seconds and hub `claimed_at` (`burst/supervisor.py:102-106`
  drops the event `at`); no wave-28 hub window is relayed by this brief.
- **PLAN:** (1) stand-down (slug free); (2) fix the wave-28 cohort at this HEAD and verify it
  reproduces the sibling's measured table; (3) tabulate per-row seat/row/filed/commit/proxy
  age/dispatch fill/files; (4) whole-batch tau for filed, proxy age, seat, fill number, fill
  cycle plus adjacent monotonicity; (5) fix lane and sub-batch bands *before* stratified taus
  and recompute each key inside each stratum; (6) test the eight refilled seats as a position
  stratum (positions vs pass median, cross/within-pair taus); (7) adjacent-pair age-drift and
  tail-straggler reading; (8) hub-order bound from comparator brackets only (no wave-28 window
  exists to quote); (9) reconcile the key signs against the day's ordering trains; (10) ranked
  recipe with deciding numbers and a named winner; (11) limits/unscanned scope; (12) checker
  runs the brief CHECK + freshness + full suite; (13) commit only this file by explicit path.
- **DONE-10/10:** file exists and is non-empty; question, method (row sets + time fields +
  bands), results table (n + medians/rates), ranked recipe with deciding numbers and a named
  winner, limits/unscanned scope all present with named row ids and timestamps; >=5 dated
  citations in Sources; `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5;
  `python3 tools/study_freshness_check.py` exits 0; `git status` shows only this file;
  full suite green with the pass count carried on the RESULT line.

---

Stand-down (measured 2026-12-14 before this write, at this worktree's HEAD `606b1c1`):
`studies/git35-verdict-wave28-ordering-1214.md` was absent; `git log --all --oneline --
studies/git35-verdict-wave28-ordering-1214.md` returns 0 lines, so no earlier study owns this
slug. The in-pass siblings own their own questions and are cited, never duplicated: cluster
timing is `studies/git31-verdict-cluster-timing-wave28-1214.md` (2026-12-14), claimed->land
cycle time is git37's and git39's rows, FIX->LANDED is git48's, FIX->READY->LANDED is git50's,
seat pace is git25's, blocked-seat recovery is git40's. The pre-existing harness `opencode.json`
modification (present before this row's first edit, measured 2026-12-14) is outside this brief,
is restored before commit, and is never staged.

## Question

For the lander pass this row's brief implies as the wave-28 window - the 16 board-row landings at
2026-12-14T18:28:38Z-18:29:30Z (tier M) that emptied seats git25, git31, git35, git37, git39,
git40, git48 and git50 (tier B, "zero-open" on those eight at probe ~18:43Z, 2026-12-14) -
**what orders a row's verdict position inside the batch**: filed time (oldest-first?),
proxy age (filed->commit), the dispatch fill the row came from (number / cycle), seat, the
sub-batch slice the pass breaks into, or the pre-batch seat stratum (empty seat vs not)? A
"verdict" here is the kit's own note vocabulary - READY/FIX at the gate, LANDED at the hub
(`superleader/ready_note.py:96-103` kinds, `parse` at `:130`, read 2026-12-14) - and on the git
clock only LANDED verdicts are visible, so the order measured here is committer order used as a
labelled proxy for landed order (`tests/test_git2_batch_landed_order_1214.py:128-134`,
2026-12-14).

One-line answer: **no per-row key orders wave-28; the batch is a stored-queue drain whose only
readable structure is stratum-level - the eight pre-batch-empty ("refilled") seats hold the back
half (positions 4,6,7,11,12,13,15,16, refill-later 48/64 = 0.750 of cross pairs, tau +0.500),
the whole-batch seat tau (+0.333) is that stratum effect and reads null inside each stratum
(+0.000 / +0.286), the evening fill lane drains oldest-filed-first inside itself (+0.800) while
the afternoon lane is null (+0.055), and hub verdict order is unassigned (no window relayed,
16/16 NIC).**

## Method

Row sets (all measured 2026-12-14 in this worktree unless a tier is named):

- **Wave-28 cohort W28 (n=16, primary):** the 16 first-parent-contiguous board-row landings
  2026-12-14T18:28:38Z-18:29:30Z, isolated by clustering row commits at the >120 s break rule
  (`studies/lander-wave-batching-1210.md:104-108`, 2026-12-11) and read at this worktree's HEAD
  `606b1c1` (committer 2026-12-14T21:29:23Z). Verified in this clone: 16 row commits, 0 non-row
  commits inside the span (`git log --first-parent --since/--until` count), 0 merges since
  2026-12-14T00:00:00Z (`git rev-list --merges`), author == committer 16/16, and all 16 are
  ancestors of `main`, so their seconds are immutable here.
- **Cohort B (n=15):** W28 minus the head `SL-PLAN round 52 (areas I)` row
  `t_2612141222537eb7cb` (position 1, no fill tag) - the counting set on which dispatch-fill
  keys are computed, because the plan row has no fill id. 10 distinct fills among the 15.
- **Comparator cohorts (cited, never re-measured here):** wave-2 train n=14
  (`tests/test_git2_batch_landed_order_1214.py`), wave-5 n=4 and wave-6 n=13
  (`studies/git49-verdict-wave5-ordering-1214.md`, `-wave6-`), wave-7 n=15
  (`studies/git23-verdict-wave7-ordering-1214.md`), wave-20 n=5
  (`studies/git23-verdict-wave20-ordering-1214.md`), the day-wide pass-ordering null
  (`tests/test_git45_lander_pass_ordering_1214.py`), and the in-pass cluster-timing sibling
  (`studies/git31-verdict-cluster-timing-wave28-1214.md`), all 2026-12-14 unless stated.

Time fields, never conflated:

- **Committer order (tier M, primary):** first-parent committer time per row. The only measured
  per-row order in this clone; used as a labelled proxy for landed (verdict) order.
- **Filed time (tier D):** row-id decode, chars 2-13 as YYMMDDHHMMSS UTC.
- **Proxy age (Clock P):** `commit - filed` seconds per row. An upper bound for true READY age
  (it contains the claim, build and queue legs), never labelled READY age.
- **Builder-branch tip (Clock B):** pre-squash object naming the row. **NIC 16/16** - measured
  here: `git log --all --grep=<row>` returns exactly one object per row (its own squash) for all
  16 row ids, the same reading as the sibling's 0/16.
- **True READY->LANDED (Clock A):** **NIC 16/16** - per-row READY and LANDED note seconds are
  not in this clone (`burst/supervisor.py:102-106` `notes_of` returns only `{by, note}` and drops
  the event `at`).
- **Hub LANDED order:** **NIC 16/16** - this brief relays no wave-28 hub window and no board
  export is in this clone, so per-row hub seconds are not measurable and no window width is
  quotable for wave-28.

Bands, fixed before any tau was computed:

- **Dispatch lane (fill-recency lane):** split on the row-id filed stamp at a **15:00Z**
  boundary - lane **A** = filed < 15:00Z (the afternoon fills), lane **E** = filed >= 15:00Z
  (the evening fills). The split is robust to the exact boundary: the nearest stamps either side
  are 14:22:44Z and 15:50:50Z, a **5286 s (1h28m06s) void**, so any boundary inside that void
  yields the same two lanes.
- **Sub-batch slices (commit-clock):** the pass's own gaps force the only splits - at break >5 s
  the pass splits **6/7/3** (positions 1-6, 7-13, 14-16) and at break >6 s it splits **13/3**;
  both are separated by the pass's two widest gaps (6 s at 5/14 and 9 s at 12/14 of the gap
  list). One cluster at every break band from 6 s to 900 s is the sibling's finding, cited.
- **Pre-batch seat stratum (tier B):** the eight seats this fill refills (git25,31,35,37,39,40,
  48,50 - "emptied ... with no git landing since BASE", "zero-open" at probe) versus the other
  eight seats in the pass. This attribute is known before the batch and is the only binary key
  tested that is not derived from the row itself.

Order measure: pairwise concordance inside the batch (earlier-landed carries the smaller key for
asc, the larger for desc), tau = (concordant - discordant)/(concordant + discordant) with ties
excluded, plus adjacent-pair monotonicity. At n=16 there are **120 pairs**.

## Results

### Wave-28 rows in committer order (tier M/D, measured 2026-12-14 at HEAD `606b1c1`)

| Pos | Seat | Row | Filed (D) | Commit (M, UTC) | Proxy age (s) | Dispatch fill | Lane | Stratum | Slice (brk>5) |
|---:|---|---|---|---|---:|---|---|---|---|
| 1 | git2 | t_2612141222537eb7cb | 12:22:53Z | 18:28:38Z | 21945 | (plan row) | A | other | S1 |
| 2 | git4 | t_26121413403512e445 | 13:40:35Z | 18:28:41Z | 17286 | fill4-cycle405 | A | other | S1 |
| 3 | git21 | t_26121415505090ad03 | 15:50:50Z | 18:28:43Z | 9473 | fill3-cycle418 | E | other | S1 |
| 4 | git37 | t_2612141311176c78d6 | 13:11:17Z | 18:28:46Z | 19049 | fill3-cycle402 | A | **refill** | S1 |
| 5 | git12 | t_261214162555c49ada | 16:25:55Z | 18:28:48Z | 7373 | fill4-cycle421 | E | other | S1 |
| 6 | git40 | t_261214141100335d2d | 14:11:00Z | 18:28:53Z | 15473 | fill3-cycle408 | A | **refill** | S1 |
| 7 | git35 | t_26121414223901a1cf | 14:22:39Z | 18:28:59Z | 14780 | fill6-cycle409 | A | **refill** | S2 |
| 8 | git17 | t_261214121345d41c53 | 12:13:45Z | 18:29:03Z | 22518 | fill23-cycle396 | A | other | S2 |
| 9 | git15 | t_2612141635468ee333 | 16:35:46Z | 18:29:06Z | 6800 | fill3-cycle422 | E | other | S2 |
| 10 | git8 | t_2612141213382acc93 | 12:13:38Z | 18:29:08Z | 22530 | fill23-cycle396 | A | other | S2 |
| 11 | git25 | t_261214162600f57636 | 16:26:00Z | 18:29:11Z | 7391 | fill4-cycle421 | E | **refill** | S2 |
| 12 | git48 | t_261214142244e54f2e | 14:22:44Z | 18:29:13Z | 14789 | fill6-cycle409 | A | **refill** | S2 |
| 13 | git50 | t_261214121402f077e5 | 12:14:02Z | 18:29:15Z | 22513 | fill23-cycle396 | A | **refill** | S2 |
| 14 | git16 | t_2612141658011777b0 | 16:58:01Z | 18:29:24Z | 5483 | fill1-cycle424 | E | other | S3 |
| 15 | git39 | t_261214141059608313 | 14:10:59Z | 18:29:27Z | 15508 | fill3-cycle408 | A | **refill** | S3 |
| 16 | git31 | t_261214132047922b22 | 13:20:47Z | 18:29:30Z | 18523 | fill7-cycle403 | A | **refill** | S3 |

This table reproduces the sibling's independently measured committer table row for row (same
seats, row ids, filed stamps, proxy ages, carriers) at a later HEAD (`606b1c1`, committer
21:29:23Z, vs their `0c06987`, committer 20:28:49Z) - the seconds are immutable, not a
re-commit artefact. This row (`t_261214184337a81b1c`, seat git35, filed 18:43:37Z per tier D) is
a post-wave replacement on one of the eight emptied seats; it is not in the batch (no commit for
it exists at measurement time) and is not scored.

Batch shape (n=16): commit span **52 s** (18:28:38Z-18:29:30Z), gaps
3,2,3,2,5,6,4,3,2,3,2,2,9,3,3 s (median 3.0 s, max 9 s at gap position 12/14 = 0.857, tail) -
burst statistics are the sibling's row, cited. Proxy-age **median 15490.5 s = 4.30 h**, range
**5483-22530 s (1.52-6.26 h)**, a 4.1x row-clock spread inside a 52 s span. One file per row
15/16 (the plan row carries 2). Filed spread 4:44:23 (12:13:38Z-16:58:01Z). 16 distinct seats,
one row each; 10 distinct dispatch fills among the 15 study rows.

### Concordance: does any key predict position? (n=16, 120 pairs, measured 2026-12-14)

| Key (earlier-landed should carry...) | Set | Pairs | Conc | Disc | Ties | Tau | Adjacent |
|---|---|---:|---:|---:|---:|---:|---:|
| Filed asc (oldest first) | whole batch | 120 | 65 | 55 | 0 | **+0.083** | 7/15 |
| Filed desc (youngest first) | whole batch | 120 | 55 | 65 | 0 | -0.083 | 8/15 |
| Proxy age asc (youngest first) | whole batch | 120 | 57 | 63 | 0 | -0.050 | 8/15 |
| Proxy age desc (oldest first) | whole batch | 120 | 63 | 57 | 0 | +0.050 | 7/15 |
| Seat asc | whole batch | 120 | 80 | 40 | 0 | **+0.333** | 8/15 |
| Seat desc | whole batch | 120 | 40 | 80 | 0 | -0.333 | 7/15 |
| Fill number asc | cohort B (n=15) | 88 | 52 | 36 | 17 | +0.182 | 8/13 |
| Fill number desc | cohort B (n=15) | 88 | 36 | 52 | 17 | -0.182 | 5/13 |
| Fill cycle asc | cohort B (n=15) | 99 | 49 | 50 | 6 | -0.010 | 6/14 |
| Fill cycle desc | cohort B (n=15) | 99 | 50 | 49 | 6 | +0.010 | 8/14 |
| **Pre-batch stratum (empty-seat first = refill later)** | 64 cross pairs | 64 | **48** | 16 | 0 | **+0.500** | - |
| Builder tip asc | whole batch | - | - | - | - | **NIC 16/16** | - |
| True READY age (Clock A) | whole batch | - | - | - | - | **NIC 16/16** | - |
| Hub LANDED order | whole batch | - | - | - | - | **NIC 16/16** | - |

Reading: every per-row key is inside the null band the day-wide pass-ordering measurement owns
- filed +0.042 (454/871 concordant, 52.1%), seat -0.065 (46.8%), adjacent filed-ascending 50.5%
(55/109), lag flat by tertile (`tests/test_git45_lander_pass_ordering_1214.py`, 2026-12-14).
The only non-null whole-batch number is the stratum key (+0.500), and it is not a per-row key.

### Lane stratification (bands fixed before taus; measured 2026-12-14)

Lane sizes **A = 11** (filed 12:13:38Z-14:22:44Z), **E = 5** (filed 15:50:50Z-16:58:01Z).
Lane sequence over positions 1-16: `A A E A E A A A E A E A A E A A` - **10/15 = 0.667
adjacent lane switches** against a mean of 6.875 switches for a random 11/5 interleave
(2*11*5/16); an arrangement with >=10 switches has probability 0.0577 among the C(16,5) = 4368
interleavings, so the interleave is above chance but far from wave-16's perfect 3/3 alternation
(switch rate 1.00).

| Key | Lane A (n=11, 55 pairs) | Lane E (n=5, 10 pairs) | Cross-lane (55 pairs) |
|---|---|---|---|
| Filed asc | +0.055 (29/26) | **+0.800** (9/1) | -0.018 (27/28) |
| Proxy age asc | -0.018 (27/28) | -0.600 (2/8) | +0.018 (28/27) |
| Proxy age desc | +0.018 (28/27) | **+0.600** (8/2) | -0.018 (27/28) |
| Seat asc | +0.345 (37/18) | +0.200 (6/4) | +0.345 (37/18) |

Lane medians: A **18523 s** (5.15 h), E **7373 s** (2.05 h), ratio 2.51x. The two lanes are
different ages of work, and only the small evening lane shows an internal order (oldest-filed
first, +0.800; the youngest evening row, git16 filed 16:58:01Z, is the pass's last row).

### Sub-batch slice stratification (commit-clock slices forced by the 6 s and 9 s gaps)

| Key | S1 (pos 1-6, 15 pairs) | S2 (pos 7-13, 21 pairs) | S3 (pos 14-16, 3 pairs) |
|---|---|---|---|
| Filed asc | +0.467 (11/4) | -0.048 (10/11) | **-1.000** (0/3) |
| Proxy age asc | -0.467 (4/11) | +0.143 (12/9) | **+1.000** (3/0) |
| Seat asc | +0.733 (13/2) | +0.333 (14/7) | +0.333 (2/1) |

The head slice runs age-descending (oldest first) and the 3-row tail runs age-ascending
(youngest first) - opposite signs inside one 52 s pass, which is why no single age rule can
describe the batch. Both readings rest on 15 and 3 pairs (one flip moves +0.467 by 0.133 and
-1.000 by 0.667), so they are descriptive, never headline.

### The pre-batch seat stratum (the only non-null signal; measured 2026-12-14)

| Stratum | n | Landed positions | Position median | Filed median (D) | Proxy-age median (s) |
|---|---:|---|---:|---|---:|---:|
| Refilled seats (empty at probe, tier B) | 8 | 4, 6, 7, 11, 12, 13, 15, 16 | **11.5 of 16** | 14:10:59Z | 15490.5 |
| Other seats | 8 | 1, 2, 3, 5, 8, 9, 10, 14 | **6.5 of 16** | 14:45:42Z | 13379.5 |

- **Refill-later rate: 48/64 = 0.750 of cross-stratum pairs** (tau +0.500; U = 48 against a
  random-split mean of 32, sd 9.52, z = 1.68 - descriptive at one pass, one day).
- **The whole-batch seat tau (+0.333) is this stratum effect, not a seat effect.** Cross-stratum
  seat pairs read +0.500 (48/16), while inside each stratum every key reads null: refilled
  stratum seat asc **+0.000** (14/14), filed asc -0.071, age desc -0.143; other-seat stratum
  seat asc +0.286 (18/10), filed asc +0.286, age desc +0.286. Seat number and the refill
  attribute are near-collinear here (seven of the eight refilled seats are git25+; the other
  eight are git2,4,8,12,15,16,17,21), which is exactly the confound the wave-5 study named.
- **The stratum effect survives two controls:** inside lane A alone, refill-later is 22/28
  (tau +0.571); among rows with proxy age >= 14000 s, 22/28 (tau +0.571). Both subsets are
  nearly the same rows, so they are one control, not two, and they are stated as such.
- The refilled stratum's proxy-age median (15490.5 s) equals the whole-batch median, so the
  stratum's tail position is not an artefact of older work in the median sense.

### Adjacent-pair age drift (n=15 steps; measured 2026-12-14)

Signed age deltas between adjacent positions: -4659, -7813, +9576, -11676, +8100, -693, +7738,
-15718, +15730, -15139, +7398, +7724, -17030, +10025, +3015 s. Net **-3422 s** over the pass
(mean -228 s/step), median step +3015 s, median absolute step 8100 s, 7/15 steps negative. The
pass drifts neither monotonically older nor younger; it oscillates at the row-clock scale
(4.1x) while the commit clock advances 3 s per row.

### Post-pass seat scan at this HEAD (measured 2026-12-14, extending the sibling's freeze)

Between the pass end (18:29:30Z) and this worktree's HEAD (committer 21:29:23Z) there are **49
intervening row commits and 0 commits from the eight refilled seats** - the same reading the
sibling made at 20:28:49Z, extended by 1 h 0 min 34 s of fleet activity. The eight seats were
empty when the fill probed and stayed empty through this measurement; this row is part of the
refill, and the refill's own landing is a later batch, unscanned here.

### Same-day sign table for the same keys (cited, not re-measured)

| Batch | n | Filed tau | Age tau (sign shown) | Seat tau | Source |
|---|---:|---:|---:|---:|---|
| wave-2 | 14 | -0.209 | -0.511 (desc) | +0.055 | `tests/test_git2_batch_landed_order_1214.py` (2026-12-14) |
| wave-5 | 4 | +0.667 | +0.667 (desc) | +1.000 (desc) | `studies/git49-verdict-wave5-ordering-1214.md` (2026-12-14) |
| wave-6 | 13 | -0.128 | +0.455 (asc) | +0.077 | `studies/git49-verdict-wave6-ordering-1214.md` (2026-12-14) |
| wave-7 | 15 | +0.058 | +0.165 (asc) | +0.058 | `studies/git23-verdict-wave7-ordering-1214.md` (2026-12-14) |
| wave-20 | 5 | -0.200 | -0.200 (asc) | 0.000 | `studies/git23-verdict-wave20-ordering-1214.md` (2026-12-14) |
| **wave-28 (this study)** | **16** | **+0.083** | **-0.050 (asc)** | **+0.333 (artefact)** | this file, 2026-12-14 |

Filed tau flips sign across the six same-day trains (three negative, three positive); the age
and seat keys are equally unstable. Wave-28's seat value is the day's second-largest after
wave-5's n=4 +1.000, and this study shows it is a stratum artefact - the same confound trap
wave-5 named at 6 pairs.

### Hub-order bound (tier B/NIC, measured 2026-12-14)

This brief relays probe facts but **no wave-28 hub window**, and no board export is in this
clone, so per-row hub seconds, window width and per-row hub order are **NIC 16/16** and
`hub order: unassigned` is the only honest reading. Dated comparator brackets bound any lag
statement without measuring one: wave-20 157-165 s, wave-6b 113-159 s, wave-7 175-188 s with the
hub compressing a 47 s git span to a 34 s window (27.7%), wave-27 [156, 190] s, batch14's 435 s
pairing width (all 2026-12-14). If - and only if - wave-27's displacement held, wave-28's hub
window would fall near 18:31:14Z-18:32:48Z; that is an inference from a comparator, labelled as
such, and no wave-28 hub second is quoted anywhere in this file.

## Findings

F1. **No per-row clock orders a wave-28 verdict.** Filed +0.083, proxy age -0.050/+0.050, seat
+0.333 (an artefact, F3), fill number +0.182 with 17 ties and fill cycle +-0.010: every value is
inside the day-wide null band (filed 52.1% at n=871 pairs, seat 46.8%, adjacent 50.5%,
`tests/test_git45_lander_pass_ordering_1214.py`, 2026-12-14), and the six same-day trains have
filed taus of both signs (F6). At n=16 one flipped pair moves a whole-batch tau by 0.0167, so
even +0.333 is not a headline.

F2. **The batch is a stored-queue drain, not a dispatch batch.** 15 study rows from 10 distinct
dispatch fills with a 4:44:23 filed spread and proxy ages 5483-22530 s (median 4.30 h) landed in
52 s. The in-repo lander queue is append + `pop(0)` with `sort` excluded
(`superleader/landing_queue.py:371-378,480,514-520`, read 2026-12-14), so within-pass position is
stored order - which is exactly the quantity no in-clone clock can see. This is the mechanism
the method owner already names ("treat within-train position as stored-queue order",
`tests/test_git2_batch_landed_order_1214.py`, 2026-12-14).

F3. **The day's only non-null whole-batch key is a pre-batch stratum attribute, and the seat key
is its shadow.** The eight seats the fill refills hold positions 4,6,7,11,12,13,15,16 (median
11.5 of 16) and refill-later is 48/64 = 0.750 of cross pairs (tau +0.500, z 1.68, descriptive
at one pass). The whole-batch seat tau +0.333 decomposes into +0.500 cross-stratum and +0.000 /
+0.286 inside the two strata, so reading it as "lower-numbered seats drain first" is the
wave-5 confound trap at a larger n. The effect survives the lane control (22/28 inside lane A)
and is not a median-age artefact (the refilled stratum's age median equals the whole-batch
median).

F4. **Order lives at lane and slice level, in opposite directions.** The evening fill lane
(n=5) drains oldest-filed-first inside itself (filed asc +0.800, age desc +0.600) while the
afternoon lane (n=11) is null (+0.055 / -0.018); the pass's head slice runs age-descending
(+0.467 at n=6) and its 3-row tail runs age-ascending (+1.000 at n=3). A leader who quotes one
age direction for a batch will be right in one slice and wrong in the next.

F5. **The batch is an above-chance lane interleave, weaker than wave-16's.** 10/15 = 0.667
adjacent lane switches against a random 11/5 interleave mean of 6.875 (P(>=10 switches) = 0.0577
over 4368 arrangements); wave-16's equal 3/3 split alternated perfectly (5/5 = 1.00). The
weaker reading here is consistent with unequal lane sizes and a 11/5 split, and it is still a
lane-level fact, not a per-row one.

F6. **Every clock that would decide the question is NIC 16/16.** Builder tips (measured 0/16 in
this clone, the same reading as the sibling), true READY/LANDED note seconds
(`burst/supervisor.py:102-106` drops the event `at`), and per-row hub verdict instants (no
window relayed). The order question is therefore answered on a labelled committer-order proxy;
`hub order: unassigned` stands, and the comparator brackets (113-190 s) bound any lag statement
without measuring one.

F7. **The eight emptied seats were still empty an hour after the pass.** 0 of 8 refilled seats
commit between 18:29:30Z and this HEAD (21:29:23Z) across 49 intervening row commits, extending
the sibling's 20:28:49Z verification. The wave-28 pass is the last verdict for those seats before
this fill, which is what makes the stratum attribute in F3 a pre-batch fact rather than a
post-hoc cut.

## Ranked recipe: verdict ordering inside a landing batch (scored; winner named)

Weights: correctness of the order reading 0.35, measurability 0.25, decision usefulness 0.25,
cost/safety 0.15. Scores 1-5, the same rule set as the wave-16 predecessor on this slug,
re-scored on wave-28's deciding numbers.

| Rank | Rule | Deciding numbers | Corr. | Meas. | Use | Cost | Weighted |
|---|---|---|---:|---:|---:|---:|---:|
| 1 (WINNER) | **Stratify before quoting any order: report a batch's position structure at stratum level (dispatch lane by fill recency + pre-batch seat stratum), with the lane switch rate and the refill-later rate, and never quote a whole-batch per-row key as a rule.** | Whole-batch keys all null-or-artefact (filed +0.083, age -0.050/+0.050, seat +0.333) while the stratum key reads +0.500 (48/64 = 0.750 of cross pairs, z 1.68) and decomposes into +0.000 / +0.286 inside strata; lanes 11/5 with switch rate 10/15 = 0.667 vs a 6.875 random mean (P>=10 = 0.0577); lane E internal filed +0.800 vs lane A +0.055; day-wide null filed 52.1% at 871 pairs. | 5 | 5 | 5 | 5 | **5.00** |
| 2 | **Print `hub order: unassigned` whenever no hub window is relayed or the pairing width exceeds the commit train, keep committer order labelled a proxy, and bound lag only with dated comparator brackets.** | Hub NIC 16/16 (no window in this brief; `notes_of` drops `at`, `burst/supervisor.py:102-106`); brackets 157-165 s (wave-20), 113-159 s (wave-6b), 175-188 s + 27.7% compression (wave-7), [156,190] s (wave-27), 435 s pairing (batch14), all 2026-12-14; a 52 s span is inside wave-7's measured compression effect. | 5 | 5 | 4 | 5 | **4.75** |
| 3 | **Treat within-pass position as stored-queue order and stop hunting a per-row key; if order must be auditable, stamp `enqueued_at` + READY/LANDED seconds + pass id at judge time and publish the pair per row.** | Land queue is append + `pop(0)` with `sort` excluded (`superleader/landing_queue.py:371-378,480,514-520`); all 16 whole-batch keys inside the day-wide null; fill keys on cohort B are worse (fill-no asc +0.182 with 17 ties of 88 pairs; fill cycle -0.010/+0.010 with 6 ties); adjacent-pair age drift net -3422 s with 7/15 negative steps - no monotone clock. | 5 | 4 | 5 | 5 | **4.75** |
| 4 | **Where slices are forced by the pass's own gaps, report each slice's age sign separately and never average them.** | brk>5 forced slices 6/7/3 by the 6 s and 9 s gaps: head slice age-desc +0.467 (11/4 of 15 pairs), middle slice +0.143 (12/9 of 21), tail slice age-asc +1.000 (3/3); opposite signs inside one 52 s pass. | 4 | 4 | 3 | 5 | **3.90** |
| 5 (REJECTED) | **Predict or enforce oldest-filed-first, youngest-first, or seat-asc drain per row.** | Against: filed asc +0.083 whole, +0.055 inside lane A, -0.048 inside the middle slice, adjacent 7/15; the oldest-filed row (git8, 12:13:38Z, age 22530 s) is position 10 and the youngest (git16, 16:58:01Z, age 5483 s) is position 14; filed tau flips sign across six same-day trains (-0.209/+0.667/-0.128/+0.058/-0.200/+0.083). | 1 | 2 | 2 | 3 | **1.90** |
| 6 (REJECTED) | **Read the refilled-seat tail as a per-seat speed or fairness signal that a leader could manage.** | Against: it is a pre-batch stratum attribute (tier B, "zero-open" at probe), not a per-row key; every key inside the stratum is null (seat +0.000, filed -0.071, age desc -0.143); the queue has no stamped key to reorder by; 48/64 at z 1.68 is one pass on one day. | 2 | 3 | 2 | 4 | **2.55** |

Winner: rule 1, with rules 2 and 3 as its mandatory companions - stratification keeps the seat
artefact from being read as a seat rule, the `hub order: unassigned` print keeps committer order
from being quoted as verdict order, and the stored-queue reading stops the next row from
spending an hour re-deriving a per-row key. Rules 4 and 5 are instrumentation and a rejected
rival respectively, and rule 6 is rejected because the one real signal is a stratum bias, not a
manageable order.

Measurable check for the winner (follow-up probe): for each of the next 2-3 passes, stamp per
row the dispatch lane (fill recency), the pre-batch seat stratum, the filed stamp, the committer
time and - once the hub exposes it - the true READY and LANDED seconds. Rule 1 predicts: the
refill-later rate stays above 0.5 (0.750 observed) with the refilled stratum's median position in
the back half; the lane switch rate stays above the random mean for the pass's lane sizes; and no
whole-batch per-row key reaches |tau| > 0.35. A pass in which the refilled stratum's median
position falls in the front half, or a whole-batch per-row key passes 0.35 and survives
stratification, refutes rule 1.

## Limits / unscanned scope (stated honestly)

- **Per-row hub verdict seconds are NIC 16/16** and this brief relays no wave-28 hub window, so
  hub LANDED order is unassigned and no wave-28 lag is quoted; the 113-190 s figures are dated
  comparator brackets from other waves (2026-12-14).
- **Committer order is a labelled proxy for judge order** - the only measured per-row order in
  this clone; FIX/HELP verdicts inside the pass would leave no commit (0/131 FIX-subject commits
  on 2026-12-14, `tests/test_git37_batch_verdict_spread_1214.py:204`, 2026-12-14).
- **Builder tips are NIC 16/16** (measured here: `git log --all --grep=<row>` returns only each
  row's own squash), so the one clock measured forward from the builder side is unreadable for
  this pass; whether tips were never pushed under row-naming subjects or were garbage-collected
  after the squash is unscanned.
- **Tier D filing decode** carries any row-id stamp error; proxy ages are upper bounds on READY
  age and are never labelled READY ages.
- **Tier B relay, not re-measured:** the probe facts (claimed20/todo26/blocked13, doubles
  git1,2,9,10,13,14,16,19,21,24,27,41,42, zero-open git25,31,35,37,39,40,48,50, "verified
  limit100 at probe", scoped landed >=1786), the eight-seat allocation, and the phrase "emptied
  by routing-out/lease expiry" - quoted verbatim, with no routing-out or lease-expiry record
  readable in this clone.
- **n=16 is one 52 s pass on one day (2026-12-14).** The 120 whole-batch pairs and the 64
  cross-stratum pairs are descriptive: one flipped pair moves a whole-batch tau by 0.0167 and the
  stratum rate by 1/64; the lane-E (+0.800, 10 pairs) and tail-slice (+1.000, 3 pairs) readings
  rest on 10 and 3 pairs. The z = 1.68 stratum figure is stated as descriptive, not as a
  significance claim, and the two "controls" (lane A, age >= 14000 s) select nearly the same
  rows, so they are one control stated honestly as one.
- **The lane boundary is a fixed 15:00Z filed cut, not a hub field.** It is robust (a 5286 s
  void either side), but the authoritative dispatch/fill cohort field is board-side and
  unscanned; the lane names used here (afternoon / evening) are a filed-age reading of that
  cohort.
- **The stratum attribute is the brief's seat list, not a measured board field** - the in-clone
  emptying event for all eight seats is the wave-28 landing itself (verified: 0 of 8 commit again
  before this HEAD), so "empty at probe" rests on the tier B relay.
- **The refill aftermath is unscanned by construction.** This row (filed 18:43:37Z) is part of
  the fill8 refill; the refill's own landing is a later batch and is not measured here.
- **Unscanned scope:** non-study (engine/bot) rows, the day's other 319 passes, the wave-12 and
  wave-16 rounds on this same slug (the wave-12 table shipped as `?` placeholders, so no
  wave-12 numbers are inherited), and the wave-27 ordering sibling, whose entire cohort was
  post-freeze NIC (`studies/git43-verdict-wave27-ordering-1214.md`, 2026-12-14) - cited for the
  sign table only.
- **Study only:** this row changes no other file, edits no engine/bot code, and holds no keys,
  account ids or seats' row ids beyond the sixteen it measures.

## Sources (dated; reference date 2026-12-14)

| # | Source | Date | Used for |
|---|---|---|---|
| S1 | This row's brief (row `t_261214184337a81b1c`, SL-GOAL fill8 cycle434, allocation git35 verdict-wave28-ordering): eight seats git25,31,35,37,39,40,48,50 emptied with "no git landing since BASE", "verified limit100 at probe"; probe claimed20/todo26/blocked13, doubles git1,2,9,10,13,14,16,19,21,24,27,41,42, zero-open on the eight, scoped landed >=1786; the eight-file allocation | 2026-12-14 | Cohort definition, stratum attribute, probe counts |
| S2 | `git log --first-parent --format=%h\|%cI\|%s` at this worktree's HEAD `606b1c1` (committer 2026-12-14T21:29:23Z), measured 2026-12-14: 16 first-parent-contiguous row landings 18:28:38Z-18:29:30Z, 0 non-row commits inside the span, 0 merges since 00Z, author == committer 16/16, all 16 ancestors of `main`; the same table reproduces the sibling's measured table at their `0c06987` | 2026-12-14 | Every tier-M second: cohort, positions, gaps, span, post-pass seat scan (0 of 8 across 49 intervening rows) |
| S3 | Row-id filed decode (tier D) per row, chars 2-13 as YYMMDDHHMMSS UTC, measured 2026-12-14; filed spread 4:44:23, proxy ages 5483-22530 s (median 15490.5 s), 10 distinct dispatch fills via `[fillN-cycleM]` in the squash subjects | 2026-12-14 | Filed, proxy age, fill keys, lane split |
| S4 | `git log --all --grep=<row>` for the 16 wave-28 row ids, measured 2026-12-14: exactly one object per row (its own squash) - builder tips NIC 16/16 | 2026-12-14 | Clock B NIC for the whole batch |
| S5 | `studies/git31-verdict-cluster-timing-wave28-1214.md` (2026-12-14, in-pass sibling): 16 landings, 52 s, gaps 3,2,3,2,5,6,4,3,2,3,2,2,9,3,3, median 3.0 s max 9 s @ 0.857, one cluster 6-900 s, builder tips 0/16, hub window NIC, cohort 15 study rows / 10 fills, the 8 refilled seats at positions 4,6,7,11,12,13,15,16 | 2026-12-14 | Burst statistics and hub-NIC facts cited, never re-measured; the cross-referenced taus this row re-derives in full |
| S6 | `tests/test_git2_batch_landed_order_1214.py` (2026-12-14): committer order is a labelled proxy `:128-134`; wave-2 train n=14 filed -0.209 (36/91), age-desc -0.511, seat +0.055 (48/91); hub-bound / pairing-width method `:212-220`; the winner rule "never read landed order inside a train as READY-age (or filed/seat) order ... treat within-train position as stored-queue order" `:254` | 2026-12-14 | Method owner: proxy label, tau table, stored-queue reading |
| S7 | `tests/test_git45_lander_pass_ordering_1214.py` (2026-12-14): day-wide pass-ordering null - filed concordant 454/871 (52.1%, tau +0.042), seat 46.8% (tau -0.065), adjacent filed-ascending 55/109 (50.5%), lag flat by tertile 106.3/107.2/106.9 min; queue audit append `:371-378`, `pop(0)` `:480`, `sort` excluded `:514-520`, `landing_process.py:983-987` | 2026-12-14 | The null band every whole-batch key is read against; the FIFO mechanism |
| S8 | `studies/git35-verdict-wave16-ordering-1214.md` (2026-12-14, this seat's predecessor on this slug): wave-16 train n=6, 12 s span, R A R A R A interleave, switch rate 5/5 = 1.00 (chance 0.10 at a 3/3 split), filed -0.067, age +0.200, seat +0.467 as a lane artefact, pairing width 23 s vs an 11 s window - and the recipe weights re-used here | 2026-12-14 | Interleave comparator, artefact discipline, scoring weights |
| S9 | `studies/git23-verdict-wave7-ordering-1214.md` (2026-12-14): wave-7 train n=15, 47 s, filed +0.058, age-asc +0.165, seat +0.058, two-lane interleave 11/14 = 0.786, hub displaces git 188/175 s and compresses 47 s to 34 s (27.7%) | 2026-12-14 | Sign table, interleave and compression comparators |
| S10 | `studies/git49-verdict-wave6-ordering-1214.md` (2026-12-14): wave-6 sweep n=13, 1786 s in S1/S2/S3, filed -0.128, age-asc +0.455, seat +0.077; `studies/git49-verdict-wave5-ordering-1214.md` (2026-12-14): wave-5 n=4, filed +0.667, age-desc +0.667, seat-desc +1.000 called a confound trap at 6 pairs | 2026-12-14 | Sign table and the seat-confound warning |
| S11 | `studies/git23-verdict-wave20-ordering-1214.md` (2026-12-14): wave-20 n=5, filed -0.200, age-asc -0.200, seat 0.000, commit->hub 157-165 s, hub span 18 s wider than the 10 s commit span so a permutation fits | 2026-12-14 | Sign table, hub-lag bracket |
| S12 | `studies/git43-verdict-wave27-ordering-1214.md` (2026-12-14): wave-27's 8-row cohort entirely post-freeze NIC at that HEAD - the precedent for a cohort with no readable clock | 2026-12-14 | NIC-form precedent |
| S13 | `superleader/ready_note.py` (kinds READY `:96-97`, LANDED `:98-99`, FIX `:102-103`; READY format `:65`), `burst/supervisor.py` (`notes_of` drops the event `at` `:102-106`), `superleader/landing_queue.py` (enqueue `:371-378`, `pop(0)` `:480`, `sort` excluded `:514-520`), all read 2026-12-14 | 2026-12-14 | Verdict vocabulary; why Clock A / hub are NIC; the FIFO mechanism |
| S14 | `tests/test_git37_batch_verdict_spread_1214.py` (2026-12-14): the git clock records LANDED only - 0/131 FIX-subject commits on 2026-12-14 `:204`; break thresholds `:157-158` | 2026-12-14 | Verdict-scope limit |
| S15 | `studies/lander-wave-batching-1210.md` (2026-12-11): cluster = maximal run whose successive committer gaps are all <=120 s `:104-108` | 2026-12-11 | Pass isolation band |

Dated tally: S1-S15 = 15 dated sources, 2026-12-11 to 2026-12-14 (all inside the tool's 60-day
tool/data class at reference date 2026-12-14; the method rows are inside the 2-year method class).
Proven math flagged and excluded from the count: Kendall tau = (concordant - discordant) /
(concordant + discordant) with ties excluded; ordinary median of a stated n; elapsed-time
arithmetic; the random-interleave mean 2*nA*nE/(nA+nE) = 6.875 and its exact tail probability
0.0577 over C(16,5) = 4368 arrangements; the Mann-Whitney-style U statistic 48/64 with mean 32
and sd sqrt(n1*n2*(n+1)/12) = 9.52; 120 = C(16,2) and 64 = 8*8 pair counts; the ratios of the
stated medians (2.51x lanes, 4.1x ages); one-pair tau sensitivities (0.0167 at 120 pairs).

## CHECK

Brief CHECK: `test -f studies/git35-verdict-wave28-ordering-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git35-verdict-wave28-ordering-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git35-verdict-wave28-ordering-1214.md --today 2026-12-14` (expect exit 0, no STALE line; every dated source is 2026-12-11..2026-12-14, inside the 60-day tool class).

Numbers re-checked 2026-12-14 in one pass against the measured tables above (tau arithmetic on
120 pairs and each stratum, lane medians and switch count, the 64 cross-stratum pairs, the age
drift steps, and the day-wide sign table).

Scope: this row's committed diff is only `studies/git35-verdict-wave28-ordering-1214.md`; the
harness `opencode.json` modification present before this row's first edit is outside this brief,
is restored before commit, and is never staged.

## FILES

studies/git35-verdict-wave28-ordering-1214.md (new, this file only)