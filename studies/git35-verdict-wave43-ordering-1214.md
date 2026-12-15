# git35 verdict-wave43-ordering 1214: verdict ordering inside the wave-43 batch (15 landings, commits 22:44:21-22:45:23Z in 62 s, every whole-batch key null)

Study date: 2026-12-14

Slug: `git35-verdict-wave43-ordering-1214` · Seat: git35 · This row: `t_261214225405cc1633`
(SL-GOAL fill15 cycle458; allocation git35 verdict-wave43-ordering; filed 2026-12-14T22:54:05Z
by row-id decode, tier D) · Scope: for the 15 board rows that landed `git` at hub
2026-12-14T22:47:40-48:12Z (tier B, proofs PASS) and emptied seats git1, git3, git4, git8, git10,
git11, git18, git20, git21, git26, git30, git35, git39, git45, git48 - **what orders a row's
verdict position inside the batch**: filed time, proxy age (filed->commit), dispatch fill
(number/cycle), seat/brief listing, filed cluster, age band, commit-clock slice, or the pre-batch
seat stratum? Deliverable: this file only - question, method (row sets + time fields, bands),
results table (n + medians/rates), ranked recipe with deciding numbers, limits/unscanned scope,
>=5 dated citations.

FILES: studies/git35-verdict-wave43-ordering-1214.md (new; this file only)

## STUDY note (FIRST-GO, five parts, written before the first body line)

Form note: the kit names `tools/test_study_door.py` as this note's check; measured this run
2026-12-14, `ls tools/` lists only `study_freshness_check.py`, so no door pass is claimed and
FIRST-GO is discharged by this embedded note, as in `studies/git35-verdict-wave28-ordering-1214.md:19-23`
and `studies/git18-seat-claim-age-distribution-wave43-1214.md:11` (both 2026-12-14).

- **ASKS:** One new file answering, with dated evidence and a ranked rule: inside the wave-43
  batch (hub 2026-12-14T22:47:40-48:12Z, tier B; commits 22:44:21-22:45:23Z, tier M), which key
  if any predicts verdict position - filed oldest-first, proxy age either way, fill number/cycle,
  seat or brief listing, filed cluster, probe-age band, sub-batch slice, or the emptied-seat
  stratum that defined the wave-28 result? Deliverable: this one new study file only.
- **BEST:** Extend, do not rebuild. The ordering method (committer order as a labelled proxy for
  landed order, filed as a row-id decode, proxy age as an upper bound never labelled READY age,
  `hub order: unassigned` when the pairing width exceeds the commit train) is owned by
  `tests/test_git2_batch_landed_order_1214.py` (2026-12-14) and carried by this seat's
  `studies/git35-verdict-wave28-ordering-1214.md` (n=16, whole-batch keys null, refill-later
  stratum +0.500) and `studies/git43-verdict-wave34-ordering-1214.md` (n=3, filed -1.000,
  pooled null). The wave-43 cohort facts (15 commits, 62 s, filed clusters, age bands, hub
  bracket [137, 231] s) are owned by the in-pass sibling
  `studies/git18-seat-claim-age-distribution-wave43-1214.md` (2026-12-14) and are cited, never
  duplicated as that sibling's question. **Gap owned here:** no prior file computes any ordering
  key for wave-43; wave-43 is also the first large batch where the wave-28 stratum attribute is
  constant (15/15 rows are emptied-seat rows by cohort definition), so the wave-28 headline test
  is degenerate here and must be said, not silently dropped.
- **DATA:** Tier B = this row's brief (2026-12-14): hub window 22:47:40-48:12Z, proofs PASS,
  claimed13/todo22/blocked15, doubles git2,9,10,13,14,16,19,24,27,34,40,42, zero-open the 15
  seats above, scoped landed >=1863 (15 new since 2026-12-14T22:41:48Z). Tier M = in-clone
  measurement at this worktree's HEAD `9f8ddf0` (committer 2026-12-14T19:29:08-05:00) with
  stdlib-only Python over `git log`, 2026-12-14. Tier D = row-id filed decode (chars 2-13,
  YYMMDDHHMMSS UTC). Tier NIC = not in this clone: per-row READY/FIX/LANDED seconds and hub
  `claimed_at` (`burst/supervisor.py:102-106` drops the event `at`).
- **PLAN:** (1) stand-down (slug free); (2) fix the wave-43 cohort from the brief's seat list and
  verify it at HEAD (first-parent contiguity, author/committer, files, builder-tip grep);
  (3) tabulate per-row seat/row/filed/commit/proxy age/fill/cluster/band; (4) whole-batch tau
  for filed, proxy age, seat, brief listing, fill number, fill cycle plus adjacent
  monotonicity; (5) fix bands before stratified taus (filed clusters >300 s, probe-age bands on
  board constants, commit slices at gap >5 s) and recompute inside each stratum, groups always
  sorted by position; (6) hub-order bound from the tier-B window only; (7) boundary sensitivity
  with the excluded git6 commit; (8) reconcile signs against the day's ordering trains; (9)
  ranked recipe with deciding numbers and a named winner; (10) limits/unscanned scope;
  (11) checker sub-agent runs the brief CHECK + freshness + full suite; (12) commit only this
  file by explicit path.
- **DONE-10/10:** file exists and is non-empty; question, method (row sets + time fields +
  bands), results table (n + medians/rates), ranked recipe with deciding numbers and a named
  winner, limits/unscanned scope all present with named row ids and timestamps; >=5 dated
  citations in Sources; `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5;
  `python3 tools/study_freshness_check.py … --today 2026-12-14` exits 0; `git status` shows
  only this file (plus the pre-existing harness `opencode.json` delta, never staged); full
  suite green with the pass count carried on the RESULT line.

---

Stand-down (measured 2026-12-14 before this write): `studies/git35-verdict-wave43-ordering-1214.md`
was absent and `git log --all --oneline -- studies/git35-verdict-wave43-ordering-1214.md` returns
0 lines, so no earlier study owns this slug. `ls studies/*wave43*` at measurement time lists the
seven landed cycle458 siblings (git1, git4, git8, git10, git11, git18, git20; all 2026-12-14);
the verdict-cluster-timing allocation (git39) and the other seven cycle458 allocations own their
own facets and are cited gap-only, never duplicated. The pre-existing harness `opencode.json`
modification (present before this row's first edit, measured 2026-12-14) is outside this brief,
is never staged, and is restored before commit if still dirty.

## Question

For the 15 rows that landed `git` at hub 2026-12-14T22:47:40-48:12Z (tier B) - commits
2026-12-14T22:44:21Z-22:45:23Z (tier M), one per emptied seat git1,3,4,8,10,11,18,20,21,26,30,35,
39,45,48 - **what orders a row's verdict position inside the batch**: filed time
(oldest-first?), proxy age, dispatch fill (number/cycle), seat or brief listing, filed cluster,
probe-age band, commit-clock slice, or the pre-batch emptied-seat stratum? A "verdict" here is
the kit's note vocabulary - READY/FIX at the gate, LANDED at the hub
(`superleader/ready_note.py:96-103` kinds, read 2026-12-14) - and on the git clock only LANDED
verdicts are visible, so the order measured here is committer order used as a labelled proxy
for landed order (`tests/test_git2_batch_landed_order_1214.py`, 2026-12-14).

One-line answer: **no per-row key orders wave-43 either - whole-batch filed tau is +0.143
(60/45 of 105 pairs), proxy age -0.048/+0.048, seat/brief -0.124, fill keys +0.065/+0.062; the
wave-28 stratum test is degenerate here (15/15 emptied-seat rows); within filed clusters filed
reads +0.077 while the +0.692 proxy-age reading is a mechanical artefact of near-constant filed
stamps; and hub verdict order is unassigned (per-row hub seconds NIC 15/15, bracket width 94 s
> 62 s commit span).**

## Method

Row sets (all measured 2026-12-14 in this worktree unless a tier is named):

- **Wave-43 cohort W43 (n=15, primary):** the 15 first-parent-contiguous board-row commits
  2026-12-14T22:44:21Z-22:45:23Z, seats exactly the tier-B zero-open list. Verified at HEAD
  `9f8ddf0` (committer 2026-12-14T19:29:08-05:00): `git log --first-parent` over
  22:40-22:50Z returns exactly these 15 commits (0 non-row commits inside the span), 0 merges
  since 2026-12-14T00:00:00Z, author == committer 15/15, exactly 1 file per commit 15/15, and
  `git log --all --grep=<row>` returns exactly one object per row id (its own squash) 15/15.
- **Cohort B (n=14):** W43 minus the `SL-PLAN round 53` row `t_261214183944801bf3` (git21,
  position 2, no fill tag) - the counting set for dispatch-fill keys. 8 distinct fill cycles
  (431, 434, 438, 440, 442, 446, 449, 452) and 5 distinct fill numbers among the 14.
- **Boundary context (excluded, sensitivity only):** git6 `c414f469` at 22:43:16Z (row
  `t_261214181136b61a3e`, filed 18:11:36Z) - 65 s before the cohort's first commit, same batch
  by the >5 min rule, but seat git6 is not in the tier-B zero-open list
  (`studies/git18-seat-claim-age-distribution-wave43-1214.md:29,138`, 2026-12-14). Including it
  (n=16) is reported as a sensitivity, never pooled into the headline.
- **Comparator cohorts (cited, never re-measured here):** wave-2 n=14
  (`tests/test_git2_batch_landed_order_1214.py`), wave-5 n=4 / wave-6 n=13
  (`studies/git49-verdict-wave5-ordering-1214.md`, `-wave6-`), wave-7 n=15, wave-20 n=5,
  wave-28 n=16 (`studies/git35-verdict-wave28-ordering-1214.md`), wave-34 n=3
  (`studies/git43-verdict-wave34-ordering-1214.md`), and the day-wide pass-ordering null
  (`tests/test_git45_lander_pass_ordering_1214.py`), all 2026-12-14 unless stated.

Time fields, never conflated:

- **Committer order (tier M, primary):** first-parent committer time per row. The only measured
  per-row order in this clone; used as a labelled proxy for landed (verdict) order.
- **Filed time (tier D):** row-id decode, chars 2-13 as YYMMDDHHMMSS UTC.
- **Proxy age (Clock P):** `commit - filed` seconds per row. An upper bound for true READY age
  (it contains the claim, build and queue legs), never labelled READY age.
- **Builder-branch tip (Clock B):** **NIC 15/15** - measured here: `git log --all --grep=<row>`
  returns exactly one object per row (its own squash) for all 15 row ids.
- **True READY->LANDED (Clock A):** **NIC 15/15** - per-row READY and LANDED note seconds are
  not in this clone (`burst/supervisor.py:102-106` `notes_of` returns only `{by, note}` and
  drops the event `at`).
- **Hub LANDED order:** **NIC 15/15 per-row** - the brief relays only the window
  22:47:40-48:12Z (32 s, tier B); no per-row hub second and no board export is in this clone.

Bands, fixed before any tau was computed (family conventions, not fitted to this batch):

- **Filed clusters:** maximal runs of filed stamps with successive gaps <=300 s (the >5 min
  split of `studies/git18-seat-claim-age-distribution-wave43-1214.md:61-72`, 2026-12-14). Eight
  clusters; multi-seat clusters are 18:39:44-18:43:44Z (git21,35,39,48), 19:33:31-37Z
  (git11,30), 21:21:39-45Z (git1,3,4,10).
- **Probe-age bands (tier B probe end 22:48:12Z):** Band 1 <=60 min, Band 2 60-120, Band 3
  120-180, Band 4 >180 (Band 0 <=20 min empty), on the board constants of the git18 sibling
  (`burst/supervisor.py:32` `IDLE_S`, `:34` `AGENT_S`, read 2026-12-14). Bands are identical at
  the window start (32 s moves no row across an edge).
- **Commit-clock slices:** the pass's own gaps (8,3,2,3,2,5,2,6,5,5,3,5,5,8 s) force, at break
  >5 s, slices **1/7/6/1** (positions 1; 2-8; 9-14; 15), separated by the three gaps >5 s
  (8 s, 6 s, 8 s). Slice readings are descriptive: two slices are singletons.
- **Pre-batch seat stratum:** degenerate in W43 - all 15 rows belong to emptied (zero-open)
  seats by cohort definition (tier B), so no other-stratum comparator exists inside the batch.
  The wave-28 refill-later test (+0.500 at 64 cross pairs,
  `studies/git35-verdict-wave28-ordering-1214.md:267`, 2026-12-14) cannot be run here and is
  reported as such, not skipped silently.

Order measure: pairwise concordance inside the batch (earlier-landed carries the smaller key
for asc, the larger for desc), tau = (concordant - discordant)/(concordant + discordant) with
ties excluded, plus adjacent-pair monotonicity. Every stratified group is sorted by committer
position before its pairs are counted. At n=15 there are **105 pairs**; one flipped pair moves
a whole-batch tau by 2/105 = 0.019.

## Results

### Wave-43 rows in committer order (tier M/D, measured 2026-12-14 at HEAD `9f8ddf0`)

| Pos | Seat | Row | Filed (D) | Commit (M, UTC) | Proxy age (s) | Fill | Filed cluster | Probe-age band |
|---:|---|---|---|---|---:|---|---|---|
| 1 | git39 | t_2612141843406e6f24 | 18:43:40Z | 22:44:21Z | 14441 | fill8-cycle434 | 18:39-18:43Z | B4 >180 |
| 2 | git21 | t_261214183944801bf3 | 18:39:44Z | 22:44:29Z | 14685 | (plan row) | 18:39-18:43Z | B4 >180 |
| 3 | git26 | t_26121420513581de6c | 20:51:35Z | 22:44:32Z | 6777 | fill2-cycle446 | 20:51:35Z | B2 60-120 |
| 4 | git3 | t_261214212142decc8b | 21:21:42Z | 22:44:34Z | 4972 | fill5-cycle449 | 21:21:39-45Z | B2 60-120 |
| 5 | git20 | t_261214195128f5faaf | 19:51:28Z | 22:44:37Z | 10389 | fill4-cycle440 | 19:51:28Z | B3 120-180 |
| 6 | git48 | t_261214184344301343 | 18:43:44Z | 22:44:39Z | 14455 | fill8-cycle434 | 18:39-18:43Z | B4 >180 |
| 7 | git4 | t_261214212144565908 | 21:21:44Z | 22:44:44Z | 4980 | fill5-cycle449 | 21:21:39-45Z | B2 60-120 |
| 8 | git10 | t_2612142121456922b4 | 21:21:45Z | 22:44:46Z | 4981 | fill5-cycle449 | 21:21:39-45Z | B2 60-120 |
| 9 | git35 | t_261214184337a81b1c | 18:43:37Z | 22:44:52Z | 14475 | fill8-cycle434 | 18:39-18:43Z | B4 >180 |
| 10 | git8 | t_261214215143ad1644 | 21:51:43Z | 22:44:57Z | 3194 | fill4-cycle452 | 21:51:43Z | B1 20-60 |
| 11 | git18 | t_2612141811385daa06 | 18:11:38Z | 22:45:02Z | 16404 | fill2-cycle431 | 18:11:38Z | B4 >180 |
| 12 | git11 | t_261214193331716cc6 | 19:33:31Z | 22:45:05Z | 11494 | fill9-cycle438 | 19:33:31-37Z | B4 >180 |
| 13 | git45 | t_2612142011549cf91a | 20:11:54Z | 22:45:10Z | 9196 | fill2-cycle442 | 20:11:54Z | B3 120-180 |
| 14 | git30 | t_26121419333756a073 | 19:33:37Z | 22:45:15Z | 11498 | fill9-cycle438 | 19:33:31-37Z | B4 >180 |
| 15 | git1 | t_261214212139076ba1 | 21:21:39Z | 22:45:23Z | 5024 | fill5-cycle449 | 21:21:39-45Z | B2 60-120 |

This row (`t_261214225405cc1633`, seat git35, filed 22:54:05Z per tier D) is a post-wave-43
replacement on an emptied seat; it is not in the batch (no commit for it exists at measurement
time) and is not scored. Position 9 is this seat's own predecessor row (the wave-28 ordering
study, filed 18:43:37Z).

Batch shape (n=15): commit span **62 s** (22:44:21Z-22:45:23Z), gaps
8,3,2,3,2,5,2,6,5,5,3,5,5,8 s (median 5.0 s, max 8 s). Proxy-age **median 10389 s = 173.15 min**,
range **3194-16404 s (53.23-273.40 min)**, a 5.1x row-clock spread inside a 62 s span. Filed
spread 3:40:05 (18:11:38Z-21:51:43Z, 13205 s). 15 distinct seats, one row each; cohort B
(n=14) spans 8 fill cycles. Age-at-probe band counts: B1 1/15, B2 5/15, B3 2/15, B4 7/15
(median at-probe bound 176.73 min) - the git18 sibling's distribution, cited
(`studies/git18-seat-claim-age-distribution-wave43-1214.md:57`, 2026-12-14) and reproduced here
from the same filed decodes.

### Concordance: does any key predict position? (n=15, 105 pairs, measured 2026-12-14)

| Key (earlier-landed should carry...) | Set | Pairs | Conc | Disc | Ties | Tau | Adjacent |
|---|---|---|---|---|---|---:|---|
| Filed asc (oldest first) | whole batch | 105 | 60 | 45 | 0 | **+0.143** | 8/14 |
| Proxy age asc (youngest first) | whole batch | 105 | 50 | 55 | 0 | -0.048 | 7/14 |
| Proxy age desc (oldest first) | whole batch | 105 | 55 | 50 | 0 | +0.048 | 7/14 |
| Seat asc | whole batch | 105 | 46 | 59 | 0 | -0.124 | 7/14 |
| Brief listing asc | whole batch | 105 | 46 | 59 | 0 | -0.124 | 7/14 |
| Fill number asc | cohort B (n=14) | 91 | 41 | 36 | 14 | +0.065 | 5/12 |
| Fill cycle asc | cohort B (n=14) | 91 | 43 | 38 | 10 | +0.062 | 7/12 |
| Build tip asc | whole batch | - | - | - | - | **NIC 15/15** | - |
| True READY age (Clock A) | whole batch | - | - | - | - | **NIC 15/15** | - |
| Hub LANDED order | whole batch | - | - | - | - | **NIC 15/15** | - |

Reading: every per-row key sits in the null band the day-wide pass-ordering measurement owns -
filed +0.042 (454/871 concordant, 52.1%), seat -0.065 (46.8%), adjacent filed-ascending 50.5%
(55/109) (`tests/test_git45_lander_pass_ordering_1214.py`, 2026-12-14, cited via
`studies/git35-verdict-wave28-ordering-1214.md:222-224`). The brief listing is seat-ascending
(git1,3,4,...,48), so its tau is identical to the seat tau by construction; the two keys cannot
be separated on this batch. The oldest-filed row (git18, 18:11:38Z, proxy 16404 s) is position
11 of 15 and the youngest (git8, 21:51:43Z, proxy 3194 s) is position 10 - adjacent positions
in the middle of the pass, which is what +0.143 with 8/14 adjacent looks like in one batch.

### Filed-cluster stratification (bands fixed before taus; measured 2026-12-14)

Multi-seat clusters land scattered, not contiguous: 18:39-18:43Z cluster at positions
1,2,6,9; 19:33Z pair at 12,14; 21:21Z quad at 4,7,8,15. No cluster occupies consecutive
positions except the 21:21Z pair at 7,8.

| Key | Within clusters pooled (13 pairs) | Cross-cluster (92 pairs) |
|---|---|---|
| Filed asc | **+0.077** (7 conc / 6 disc) | +0.152 (53/39) |
| Seat asc | +0.077 (7/6) | -0.152 (39/53) |
| Proxy age asc | +0.692 (11/2) - **artefact, see below** | -0.152 (39/53)* |

Per cluster (position-sorted): 18:39-18:43Z (n=4) filed **0.000** (3/3), seat 0.000 (3/3);
19:33Z (n=2) filed +1.000 (1/0, one pair); 21:21Z (n=4) filed **0.000** (3/3), seat 0.000 (3/3).
The two 4-row clusters each read exactly null on filed and seat. The pooled proxy-age-asc
+0.692 is mechanical: inside the 21:21Z quad the filed stamps span only 6 s while commit times
span 49 s (positions 4-15), so proxy age (= commit - filed) orders almost exactly as commit
order does by construction - quoting it as a key would be quoting the position axis back to
itself. The 19:33Z pair reads the opposite way (proxy asc 0/1). (*Cross-cluster proxy asc is
the complement pairing of the same 92 cross pairs; stated for completeness, never headlined.)

### Probe-age band stratification (measured 2026-12-14)

| Band (at probe) | n | Positions | Filed asc | Proxy desc | Seat asc |
|---|---:|---|---|---|---|
| B1 20-60 min | 1 | 10 | n/p | n/p | n/p |
| B2 60-120 min | 5 | 3,4,7,8,15 | +0.400 (7/3) | -0.200 (4/6) | -0.400 (3/7) |
| B3 120-180 min | 2 | 5,13 | +1.000 (1/0) | +1.000 (1/0) | +1.000 (1/0) |
| B4 >180 min | 7 | 1,2,6,9,11,12,14 | +0.333 (14/7) | +0.143 (12/9) | -0.429 (6/15) |
| **Pooled within-band** | **32 pairs** | | **+0.375 (22/10)** | +0.062 (17/15) | **-0.375 (10/22)** |

Band medians (proxy age): B1 3194 s, B2 4981 s, B3 9792.5 s, B4 14455 s. The within-band filed
+0.375 is range-restricted by construction (bands are filed-age slices) and rests on 32 pairs
with opposite seat sign (-0.375); it is a descriptive stratum reading, not a per-row rule. Note
the wave-28 contrast: there the non-null key was the pre-batch stratum; here the stratum is
constant and the only pooled |tau| > 0.3 readings are these band-restricted ones.

### Commit-slice stratification (slices forced by the >5 s gaps; measured 2026-12-14)

| Slice (break >5 s) | n | Filed asc | Proxy desc | Seat asc |
|---|---:|---|---|---|
| S1 pos 1 | 1 | n/p | n/p | n/p |
| S2 pos 2-8 | 7 | +0.524 (16/5) | +0.238 (13/8) | -0.143 (9/12) |
| S3 pos 9-14 | 6 | +0.200 (9/6) | +0.067 (8/7) | +0.200 (9/6) |
| S4 pos 15 | 1 | n/p | n/p | n/p |
| **Pooled within-slice** | **36 pairs** | **+0.389 (25/11)** | +0.167 (21/15) | 0.000 (18/18) |

The head slice (S2) carries the filed reading; the tail slice is weak; two slices are
singletons. A leader quoting "oldest first" from S2 alone would be describing 21 of 105 pairs.

### Adjacent-pair age drift (n=14 steps; measured 2026-12-14)

Signed proxy-age deltas between adjacent positions: +244, -7908, -1805, +5417, +4066, -9475,
+1, +9494, -11281, +13210, -4910, -2298, +2302, -6474 s. Net **-9417 s** over the pass
(mean -673 s/step), median step -902 s, median absolute step 5163.5 s, 7/14 steps negative.
The pass oscillates at the row-clock scale while the commit clock advances a median 5 s per row.

### Boundary sensitivity (excluded git6 row; measured 2026-12-14)

Including git6 `c414f469` (22:43:16Z, filed 18:11:36Z, proxy 16300 s) as position 1 gives
n=16, 120 pairs: filed asc **+0.250** (75/45), proxy desc +0.150 (69/51), seat asc -0.033
(58/62). The exclusion decision (tier-B seat list) moves filed tau by 0.107 - stated so the
cohort boundary's effect is visible; neither reading leaves the null band's neighbourhood.

### Hub-order bound (tier B window, tier M commits; measured 2026-12-14)

Hub window 32 s (22:47:40-48:12Z, tier B) against a 62 s commit span (tier M); commit->hub
bracket **[137, 231] s** (window start minus last commit = 137 s; window end minus first
commit = 231 s), width 94 s - wider than both the window (32 s) and the commit span (62 s).
Every row's hub interval overlaps every other's, and no per-row hub second is relayed, so hub
LANDED order is **unassigned 15/15**; committer order is never quotable as hub order. The
bracket sits inside the family's measured range (126-212 s in earlier waves, cited in
`studies/git18-seat-claim-age-distribution-wave43-1214.md:57`, 2026-12-14).

### Same-day sign table for the same keys (cited, not re-measured)

| Batch | n | Filed tau | Age tau (sign shown) | Seat tau | Source |
|---|---:|---:|---|---:|---|
| wave-2 | 14 | -0.209 | -0.511 (desc) | +0.055 | `tests/test_git2_batch_landed_order_1214.py` (2026-12-14) |
| wave-5 | 4 | +0.667 | +0.667 (desc) | +1.000 (desc) | `studies/git49-verdict-wave5-ordering-1214.md` (2026-12-14) |
| wave-6 | 13 | -0.128 | +0.455 (asc) | +0.077 | `studies/git49-verdict-wave6-ordering-1214.md` (2026-12-14) |
| wave-7 | 15 | +0.058 | +0.165 (asc) | +0.058 | `studies/git23-verdict-wave7-ordering-1214.md` (2026-12-14) |
| wave-20 | 5 | -0.200 | -0.200 (asc) | 0.000 | `studies/git23-verdict-wave20-ordering-1214.md` (2026-12-14) |
| wave-28 | 16 | +0.083 | -0.050 (asc) | +0.333 (artefact) | `studies/git35-verdict-wave28-ordering-1214.md` (2026-12-14) |
| wave-34 | 3 | -1.000 | -1.000 (desc) | +0.333 | `studies/git43-verdict-wave34-ordering-1214.md` (2026-12-14) |
| **wave-43 (this study)** | **15** | **+0.143** | **-0.048 (asc)** | **-0.124** | this file, 2026-12-14 |

Filed tau flips sign across the eight same-day trains (four negative, four positive counting
wave-43); the age and seat keys are equally unstable. Wave-43 adds a large-n train whose whole
batch reads null on every key.

## Findings

F1. **No per-row clock orders a wave-43 verdict.** Filed +0.143 (60/45), proxy age
-0.048/+0.048, seat and brief listing -0.124 (identical by construction), fill number +0.065
and fill cycle +0.062 on cohort B: every value is inside the day-wide null band (filed 52.1% at
871 pairs, `tests/test_git45_lander_pass_ordering_1214.py`, 2026-12-14). At n=15 one flipped
pair moves a whole-batch tau by 0.019, so even the largest whole-batch reading (+0.143) is
eight pairs from zero.

F2. **The batch is a stored-queue drain, not a dispatch batch.** 14 study rows from 8 fill
cycles (431-452) plus one plan row, filed spread 3:40:05 and proxy ages 3194-16404 s (median
173.15 min), landed in 62 s. The in-repo lander queue is append + `pop(0)` with `sort`
excluded (`superleader/landing_queue.py:371-378,480,514-520`, read 2026-12-14), so within-pass
position is stored order - exactly the quantity no in-clone clock can see.

F3. **The wave-28 stratum signal cannot exist here, and that is a finding, not a gap.** Wave-28's
only non-null key was refill-later (+0.500, 48/64) because the batch mixed 8 emptied seats with
8 other seats. Wave-43's cohort is defined as the 15 emptied seats, so the stratum is constant:
there is no cross-stratum pair to count. Quoting a refill-later or seat-speed rule for wave-43
would be quoting the cohort definition back as a measurement. The boundary sensitivity (adding
the non-emptied git6 row) moves filed tau only to +0.250 and seat to -0.033 - still null.

F4. **Inside filed clusters, order is null on real keys and perfect on a tautological one.**
Both 4-row clusters read filed 0.000 (3/3) and seat 0.000 (3/3); pooled within-cluster filed
is +0.077 (7/6). The pooled proxy-age-asc +0.692 (11/2) is driven by the 21:21Z quad, whose
filed stamps span 6 s against a 49 s commit span - proxy age there is commit order minus a
near-constant, so its tau restates position order. Any future ordering study that reports
within-cluster proxy taus without the filed-spread control will manufacture this artefact.

F5. **Stratum-level readings exist but point in incompatible directions and rest on few pairs.**
Within probe-age bands filed reads +0.375 (22/10 of 32) while seat reads -0.375 (10/22);
within >5 s commit slices filed reads +0.389 (25/11 of 36) driven by the head slice (+0.524,
16/5 of 21) with two singleton slices. Bands are filed-age slices (range restriction) and
slices are gap-forced cuts of the same 105 pairs; neither survives as a per-row rule, and
quoting either alone would misdescribe the batch.

F6. **Every clock that would decide the question is NIC 15/15.** Builder tips (measured 1
object per row, its own squash), true READY/LANDED note seconds (`burst/supervisor.py:102-106`
drops the event `at`), and per-row hub verdict instants (window relayed, seconds not). The
order question is therefore answered on a labelled committer-order proxy; `hub order:
unassigned` stands, with the [137, 231] s bracket (94 s wide, wider than both spans) bounding
any lag statement without measuring one.

## Ranked recipe: verdict ordering inside a landing batch (scored; winner named)

Weights: correctness of the order reading 0.35, measurability 0.25, decision usefulness 0.25,
cost/safety 0.15. Scores 1-5, the rule set of the wave-16/wave-28 predecessors on this slug,
re-scored on wave-43's deciding numbers.

| Rank | Rule | Deciding numbers | Corr. | Meas. | Use | Cost | Weighted |
|---|---|---|---|---|---|---:|---:|
| 1 (WINNER) | **Stratify before quoting any order: report a batch's position structure at stratum level (filed cluster, probe-age band, commit slice) beside the whole-batch tau, with cluster position spans, and never quote a whole-batch per-row key as a rule.** | Whole-batch keys all null (filed +0.143, age -0.048/+0.048, seat/brief -0.124, fill +0.065/+0.062) while strata disagree with each other and with the whole (within-cluster filed +0.077, within-band filed +0.375 / seat -0.375, within-slice filed +0.389, cross-cluster filed +0.152); clusters land scattered (positions 1,2,6,9 and 4,7,8,15), never as blocks; day-wide null filed 52.1% at 871 pairs. | 5 | 5 | 5 | 5 | **5.00** |
| 2 | **Print `hub order: unassigned` whenever per-row hub seconds are NIC or the commit->hub bracket width exceeds the commit span; keep committer order labelled a proxy and bound lag only with the bracket.** | Hub NIC 15/15 (window only, tier B); bracket [137, 231] s, width 94 s > 62 s span > 32 s window, so every row's hub interval overlaps every other's. | 5 | 5 | 4 | 5 | **4.75** |
| 3 | **Treat within-pass position as stored-queue order and stop hunting a per-row key; if order must be auditable, stamp `enqueued_at` + READY/LANDED seconds + pass id at judge time and publish the pair per row.** | Queue is append + `pop(0)`, `sort` excluded (`superleader/landing_queue.py:371-378,480,520`); all 15 whole-batch keys null; adjacent age drift net -9417 s with 7/14 negative steps - no monotone clock. | 5 | 4 | 5 | 5 | **4.75** |
| 4 | **Never quote a within-cluster proxy-age tau without its filed-spread control: when filed stamps inside a cluster span seconds, proxy age is commit order in disguise.** | 21:21Z quad: filed spread 6 s, commit span 49 s, proxy-asc tau +1.000 (6/0) while filed and seat both read 0.000 (3/3); pooled artefact +0.692 (11/2) reverses on the 19:33Z pair (0/1). | 5 | 5 | 3 | 5 | **4.55** |
| 5 (REJECTED) | **Predict or enforce oldest-filed-first, youngest-first, seat-asc drain, or fill-order drain per row.** | Against: filed asc +0.143 whole, +0.077 within clusters, 0.000 inside both 4-row clusters, adjacent 8/14; oldest-filed row (git18) is position 11, youngest (git8) position 10; seat -0.124 whole but -0.375 within bands; filed tau flips sign across eight same-day trains (-0.209/+0.667/-0.128/+0.058/-0.200/+0.083/-1.000/+0.143). | 1 | 2 | 2 | 3 | **1.90** |
| 6 (REJECTED) | **Carry the wave-28 refill-later stratum rule (+0.500) or any emptied-seat speed reading into wave-43.** | Against: stratum is constant 15/15 by cohort definition (tier B zero-open list) - zero cross-stratum pairs exist to measure; the git6 sensitivity adds one other-stratum row and still reads null (filed +0.250, seat -0.033 at n=16); a constant cannot order a batch. | 1 | 3 | 1 | 4 | **2.05** |

Winner: rule 1, with rules 2 and 3 as its mandatory companions - stratification keeps
range-restricted and tautological readings (F4, F5) from being quoted as keys, the
`hub order: unassigned` print keeps committer order from being quoted as verdict order, and
the stored-queue reading stops the next row from spending an hour re-deriving a per-row key.
Rule 4 is an instrumentation guard born from this batch's quad; rules 5 and 6 are rejected
rivals, rule 6 because wave-43's cohort definition makes the wave-28 test degenerate.

Measurable check for the winner (follow-up probe): for each of the next 2-3 passes, stamp per
row the filed cluster, probe-age band, filed stamp, committer time, fill tag and - once the
hub exposes it - the true READY and LANDED seconds. Rule 1 predicts: no whole-batch per-row key
reaches |tau| > 0.35 at n>=14; every multi-row filed cluster's positions are scattered (span >
cluster size); and any within-cluster proxy tau is explained by the cluster's filed spread.
A pass in which a whole-batch per-row key passes 0.35 and survives every stratification, or a
cluster lands contiguously in filed order, refutes rule 1.

## Limits / unscanned scope (stated honestly)

- **Per-row hub verdict seconds are NIC 15/15** - only the 32 s window (22:47:40-48:12Z,
  tier B) is relayed - so hub LANDED order is unassigned and no per-row lag is quoted; the
  [137, 231] s bracket is cohort-level arithmetic on tier B/M endpoints.
- **Committer order is a labelled proxy for judge order** - the only measured per-row order in
  this clone; FIX/HELP verdicts inside the pass would leave no commit, so the batch measured
  here is the LANDED-visible subset of the pass's verdicts.
- **Builder tips are NIC 15/15** (measured: `git log --all --grep=<row>` returns only each
  row's own squash), so the one clock measured forward from the builder side is unreadable for
  this pass; whether tips were never pushed under row-naming subjects or were garbage-collected
  after the squash is unscanned.
- **Tier D filing decode** carries any row-id stamp error; proxy ages are upper bounds on
  READY age and are never labelled READY ages.
- **Tier B relay, not re-measured:** the hub window, proofs PASS, probe claimed13/todo22/
  blocked15, doubles list, zero-open list, and scoped landed >=1863 - quoted as given, with no
  board record readable in this clone to re-derive them.
- **n=15 is one 62 s pass on one day (2026-12-14).** The 105 whole-batch pairs are descriptive:
  one flipped pair moves a whole-batch tau by 0.019; the within-band (32 pairs), within-slice
  (36 pairs) and within-cluster (13 pairs) readings rest on fewer pairs, and the two
  singleton slices contribute none. No significance claim is made for any stratum reading.
- **Bands are descriptive cuts, not hub fields.** Filed clusters (>300 s), probe-age bands
  (board constants) and commit slices (>5 s gaps) are fixed family conventions stated in
  Method; the authoritative dispatch/fill cohort field is board-side and unscanned. Within-band
  filed taus are range-restricted by construction and are labelled as such wherever quoted.
- **The stratum attribute is the brief's seat list, not a measured board field.** All 15 seats
  are emptied-seat rows by cohort definition, so the wave-28 refill-later test is degenerate
  here (F3); the git6 boundary row is the only other-stratum sensitivity available in-clone.
- **Siblings cited gap-only, not duplicated.** Claim-age distribution is git18's wave-43 row
  (cited for clusters/bands/bracket); verdict-cluster *timing* is git39's wave-43 allocation,
  cycle-time is git11's, FIX paths are git4's/git30's/git48's, HELP escape is git10's/git21's -
  none of those facets is re-measured here. At measurement time only the seven landed cycle458
  siblings were in this clone (`ls studies/*wave43*`, 2026-12-14); the remaining allocations
  were in flight and are unscanned by this file.
- **Unscanned scope:** non-study (engine/bot) rows, the day's other passes, hub-side queue
  state, and any external lander re-ordering by a key no clone source exposes (the clone reads
  the land pass through its squash commits and the mirrored gate/queue code).
- **Study only:** this row changes no other file, edits no engine/bot code, and holds no keys,
  account ids or seats' row ids beyond the fifteen it measures (plus the one boundary row it
  names for sensitivity).

## Sources (dated; reference date 2026-12-14)

| # | Source | Date | Used for |
|---|---|---|---|
| S1 | This row's brief (row `t_261214225405cc1633`, SL-GOAL fill15 cycle458, allocation git35 verdict-wave43-ordering): hub 2026-12-14T22:47:40-48:12Z, proofs PASS, 15 seats git1,3,4,8,10,11,18,20,21,26,30,35,39,45,48; probe claimed13/todo22/blocked15; doubles git2,9,10,13,14,16,19,24,27,34,40,42; scoped landed >=1863 (15 new since 22:41:48Z) | 2026-12-14 | Cohort definition, hub window, probe counts |
| S2 | `git log --first-parent` / `--all` at this worktree's HEAD `9f8ddf0` (committer 2026-12-14T19:29:08-05:00), measured 2026-12-14: 15 commits 22:44:21-22:45:23Z, 0 non-row commits in 22:40-22:50Z, 0 merges since 00Z, author == committer 15/15, 1 file each 15/15, `--grep` exactly 1 object per row 15/15; boundary git6 `c414f469` 22:43:16Z | 2026-12-14 | Every tier-M second: cohort, positions, gaps, span, tips NIC |
| S3 | Row-id filed decode (tier D) per row, chars 2-13 as YYMMDDHHMMSS UTC, measured 2026-12-14; filed spread 3:40:05, proxy ages 3194-16404 s (median 10389 s), 8 fill cycles / 5 fill numbers on cohort B via `[fillN-cycleM]` in squash subjects; this row filed 22:54:05Z | 2026-12-14 | Filed, proxy age, fill keys, clusters, bands |
| S4 | Tau/cluster/band/slice/drift arithmetic recomputed this run (stdlib `datetime`/`statistics`), groups sorted by committer position before pairing; whole-batch filed +0.143 (60/45), within-cluster +0.077 (7/6), within-band filed +0.375 (22/10), within-slice +0.389 (25/11), git6 sensitivity n=16 filed +0.250 (75/45) | 2026-12-14 | All Results taus, medians, sensitivities |
| S5 | `studies/git18-seat-claim-age-distribution-wave43-1214.md` (2026-12-14, in-pass sibling at HEAD `67b8b52`): 15 commits 22:44:21-22:45:23Z with per-row table, filed clusters, age bands (median bound 176.73 min, bands 0/1/5/2/7), commit->hub bracket [137, 231] s, git6 boundary treatment | 2026-12-14 | Cohort/cluster/band/bracket facts cited, never re-derived as that sibling's question |
| S6 | `studies/git35-verdict-wave28-ordering-1214.md` (2026-12-14, this seat's predecessor on this slug): wave-28 n=16 filed +0.083, refill-later stratum +0.500 (48/64), seat +0.333 as artefact, slice/lane discipline, scoring weights re-used here; `studies/git43-verdict-wave34-ordering-1214.md` (2026-12-14): wave-34 n=3 filed -1.000, pooled null +0.144 over 201 pairs | 2026-12-14 | Method owner, stratum comparator, sign table, recipe weights |
| S7 | `tests/test_git2_batch_landed_order_1214.py` (2026-12-14): committer order is a labelled proxy; wave-2 train n=14 filed -0.209 (36/91), age-desc -0.511, seat +0.055 (48/91); winner rule "treat within-train position as stored-queue order" | 2026-12-14 | Method, proxy label, morning comparators |
| S8 | `tests/test_git45_lander_pass_ordering_1214.py` (2026-12-14): day-wide pass-ordering null - filed concordant 454/871 (52.1%, tau +0.042), seat 46.8% (tau -0.065), adjacent filed-ascending 55/109 (50.5%) | 2026-12-14 | The null band every whole-batch key is read against |
| S9 | `superleader/ready_note.py` (READY `:96-97`, LANDED `:98-99`, FIX `:102-103`), `burst/supervisor.py` (`notes_of` drops event `at` `:102-106`; `IDLE_S` `:32`, `AGENT_S` `:34`), `superleader/landing_queue.py` (enqueue append `:371-378`, `pop(0)` `:480`, `sort` excluded `:520`), all read 2026-12-14 | 2026-12-14 | Verdict vocabulary; why Clock A/hub are NIC; FIFO mechanism; band constants |
| S10 | `studies/git49-verdict-wave5-ordering-1214.md`, `studies/git49-verdict-wave6-ordering-1214.md`, `studies/git23-verdict-wave7-ordering-1214.md`, `studies/git23-verdict-wave20-ordering-1214.md` (all 2026-12-14): filed taus +0.667/-0.128/+0.058/-0.200, the seat-confound warning at small n | 2026-12-14 | Sign table rows |
| S11 | `tools/study_freshness_check.py` (`ls tools/` = this file only, measured 2026-12-14) | 2026-12-14 | Freshness gate; door-test absence |

Dated tally: S1-S11 = 11 dated sources, all 2026-12-14 (inside the tool's 60-day tool/data
class at reference date 2026-12-14; the method rows are inside the 2-year method class).
Proven math flagged and excluded from the count: Kendall tau = (concordant - discordant) /
(concordant + discordant) with ties excluded; ordinary median of a stated n; elapsed-time
arithmetic; 105 = C(15,2), 91 = C(14,2), 120 = C(16,2) pair counts; one-pair tau sensitivities
(0.019 at 105 pairs); the [137, 231] s bracket endpoints from the stated window and commits.

## CHECK

Brief CHECK: `test -f studies/git35-verdict-wave43-ordering-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git35-verdict-wave43-ordering-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git35-verdict-wave43-ordering-1214.md --today 2026-12-14` (expect exit 0, no STALE line; every dated source is 2026-12-14).

Scope: this row's committed diff is only `studies/git35-verdict-wave43-ordering-1214.md`; the
harness `opencode.json` modification present before this row's first edit is outside this
brief, is never staged, and is restored before commit if still dirty.

## FILES

studies/git35-verdict-wave43-ordering-1214.md (new, this file only)
