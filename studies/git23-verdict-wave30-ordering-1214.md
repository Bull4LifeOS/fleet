# git23 verdict-wave30-ordering 1214: verdict ordering inside the wave-30 landing batch (git train 18:58:45-59:07Z, hub 19:01:43-03Z, 7 rows)

Study date: 2026-12-14

Slug: `git23-verdict-wave30-ordering-1214` · Seat: git23 · This row: `t_2612141906501108b4` (SL-GOAL fill7 cycle436; allocation git23 verdict-wave30-ordering) · Scope: for the 7 rows the brief lists as landed git in the wave-30 batch on 2026-12-14 (hub 2026-12-14T19:01:43Z-19:02:03Z, seats git15,16,17,23,26,33,36, proofs PASS), analyze the ordering inside the batch: what predicts a row's landed position - true READY age, filed time, seat, or dispatch cohort - and which reporting rule keeps a queue position from being read as a seat-speed verdict. Deliverable: this file only - question, method (row sets + time fields, bands), results table (n + medians/rates), ranked recipe with deciding numbers, limits/unscanned scope, >=5 dated citations.

FILES: studies/git23-verdict-wave30-ordering-1214.md (new; this file only)

Stand-down (measured 2026-12-14 before this write): `test -e studies/git23-verdict-wave30-ordering-1214.md` -> ABSENT; `git log --all --oneline -- studies/git23-verdict-wave30-ordering-1214.md` -> 0 lines; no file in `studies/`, `tools/` or `tests/` carries the slug `verdict-wave30-ordering`. The pre-existing harness `opencode.json` modification (present before this row's first edit, measured 2026-12-14) is outside this brief, is restored before commit, and is never staged.

## STUDY note (FIRST-GO, written before the first body line)

- **ASKS:** One new file answering, with dated evidence and a ranked rule: inside the wave-30 batch (7 rows; hub 2026-12-14T19:01:43Z-19:02:03Z tier B; seats git15,16,17,23,26,33,36; proofs PASS), what orders a row's landed position - true READY age, filed time, seat, or dispatch cohort - and how must the fleet report that order so a queue slot is never quoted as a seat verdict? Deliverable: this file only - question, method (row sets + time fields, bands), results table (n + medians/rates), ranked recipe with deciding numbers, limits/unscanned scope, >=5 dated citations.
- **BEST:** Extend, do not rebuild. The method, the clock tiers and the cross-wave null discipline are owned by this seat's predecessors `studies/git23-verdict-wave7-ordering-1214.md` (2026-12-14; wave-7 n=15: filed +0.058, proxy-age-asc +0.165, seat +0.058) and `studies/git23-verdict-wave20-ordering-1214.md` (2026-12-14; wave-20 n=5: filed -0.200, age -0.200/-0.600, seat 0.000, hub-bound rule), with the wave-2 numbers from `tests/test_git2_batch_landed_order_1214.py` (2026-12-14; n=14: filed -0.209, age-desc -0.511, cohort age-desc -0.508, seat +0.055) and the cluster rule (maximal run, gaps <=120 s) from `studies/lander-wave-batching-1210.md` (2026-12-11) via `studies/git17-verdict-cluster-timing-wave7-1214.md`. Gap owned here: the wave-30 batch measured in-clone - the 7 squashes are the 18:58:45-18:59:07Z train, which sits ~3 min BEFORE the relayed hub window (the wave-7/wave-20 relay offset), a bracket no wave-30 sibling measured (git17 bracketed the window only; git26 read n=0 at its freeze).
- **DATA:** Measured 2026-12-14 in this worktree at HEAD `606b1c1` (committer 2026-12-14T21:29:23Z; `git fsck --unreachable` 0 unreachable commits in this worktree): first-parent `git log` gives 7 contiguous row-commits 18:58:45-18:59:07Z whose seats are exactly the brief's 7 (tier M); `git log --all` shows no commit inside 19:01:43-19:02:03Z (nearest 18:59:07Z before, 19:08:22Z after - tier M); filed times decode from row ids (tier D); the hub window, seats, proofs PASS, probe mix and scoped-landed count are tier B (this row's brief). Per-row READY/FIX/LANDED note seconds are NIC (`burst/supervisor.py:102-106` `notes_of` drops the event `at`); builder tips are NIC 7/7 (`git log --all --grep=<row>` finds exactly one commit per row - its squash).
- **PLAN:** (1) stand-down above; (2) fix the batch as the 7 contiguous first-parent row-commits at 18:58:45-59:07Z and verify seat match, isolation and the empty hub window; (3) tabulate per-row filed (D), commit (M), proxy age, seat, fill cohort; (4) concordance of filed-asc / proxy-age-asc / seat-asc against committer order plus cohort contiguity; (5) bound hub order from the relay band; (6) measure the refill train (tier D) as the separate dispatch clock; (7) reconcile against waves 2/7/20 and the wave-30 siblings; (8) ranked recipe by deciding numbers; (9) brief CHECK + freshness + full suite via checker; (10) commit only this file by explicit path.
- **DONE-10/10:** (1) file exists with question, method (row sets + time fields, bands), results table (n + medians/rates), ranked recipe with deciding numbers, limits/unscanned scope; (2) >=5 dated citations in the Sources table, all 2026-12-14 (plus one 2026-12-12 method citation), inside the 60-day tool threshold at reference date 2026-12-14; (3) the committed diff is this one new study file only - `git status --porcelain` before restore lists it plus the pre-existing harness `opencode.json` modification, which is restored before commit and never staged; (4) brief CHECK exit 0 and `python3 -m pytest -q` green with its last line recorded; (5) every number traces to a named commit sha + committer time, a row id + decode, or a dated cited source - nothing imputed.

## Question

For the 7 rows the brief lists as landed git in the wave-30 batch on 2026-12-14 - hub 2026-12-14T19:01:43Z-19:02:03Z (tier B), seats git15, git16, git17, git23, git26, git33, git36, proofs PASS - what predicts a row's position inside the batch: a verdict signal (true READY age, oldest first?), filed time, seat, or dispatch cohort? A "verdict" here is the kit's own note vocabulary - READY/FIX at the gate, LANDED at the hub (`superleader/ready_note.py:96-99`, READY/LANDED parsed with branch+sha at :107,:122-128, read 2026-12-14); a git commit exists iff the row LANDED, so the git clock times LANDED verdicts only. Bands, fixed before results (2026-12-14, predecessor bands): dispatch cohort (fill cohort from each landing subject; filed cohort from row-id decode), age bands (fresh <20 min, carried 20-60 min, old 1-5 h, ancient >5 h), cluster = maximal run with successive gaps <=120 s (`studies/lander-wave-batching-1210.md` rule via `studies/git17-verdict-cluster-timing-wave7-1214.md:31`, 2026-12-14).

## Method

Five clocks plus two bounds, never conflated (all UTC; tier M = measured in-clone git, tier B = brief/hub relayed, tier D = row-id decode, tier NIC = not in clone):

- **Batch definition (tier M + B):** the 7 contiguous first-parent row-commits 2026-12-14T18:58:45-18:59:07Z at HEAD `606b1c1` whose seats are exactly the brief's zero-open list (git15,16,17,23,26,33,36). Isolation: previous row-land `05412e1` 18:45:20Z (805 s before), next row-land `47474ed` 19:14:05Z (898 s after the train). The brief's probe instant 18:56:37Z ("7 new since 18:56:37Z") sits inside the pre-train gap.
- **Committer order (tier M, primary):** first-parent committer time of the 7 squashes. The only measured per-row order in-clone; used as a proxy for landed (judge) order, labelled as such - the git2 discipline (`tests/test_git2_batch_landed_order_1214.py:128-134`, 2026-12-14).
- **Filed time (tier D):** row-id decode, chars 2-14 as YYMMDDHHMMSS UTC. Corroborated by the fill ids in the landing subjects (fill5-cycle417, fill6-cycle409, fill7-cycle403, fill8-cycle432, SL-PLAN round 53 filed 18:39:44Z).
- **Proxy age (Clock P):** `filed->commit` seconds per row. An upper bound for true READY age (it contains claim+build legs), never labelled READY age itself.
- **Builder-branch tip time (Clock B):** committer time of the final branch-tip commit naming the row (`git log --all --grep=<row>`). NIC for 7/7 rows: for every row the only object naming it is its own squash (measured 2026-12-14).
- **True READY->LANDED (Clock A):** NIC for this batch - per-row READY and LANDED note seconds are not in this clone (`burst/supervisor.py:102-106` drops the event `at`, re-read 2026-12-14). Hub LANDED exists only as the aggregate window 19:01:43-19:02:03Z (tier B, brief).
- **Order measure:** pairwise concordance inside the set (earlier-landed should carry the smaller key for filed/age/seat asc). At n=7 there are 21 pairs; tau = (conc-disc)/(conc+disc), plus adjacent-pair monotonicity.
- **Relay bound:** align the hub window (B) against the commit train (M): same-order delay band vs permutation-invariant extrema; hub span vs commit span.
- **Dispatch clock:** filed times (D) of the replacement rows the 6 cited seats drew from fill7-cycle436 (gate 19:02:03Z -> file 19:06:45-53Z), measured as the only ordering clock that is fully readable for wave-30.

## Results

### Batch rows in committer order (tier M/D, measured 2026-12-14, HEAD `606b1c1`)

| Pos | Seat | Row | Filed (D) | Commit (M, UTC) | Proxy age (s) | Cohort / lane |
|---:|---|---|---|---|---:|---|
| 1 | git36 | t_261214132051ac293f | 2026-12-14T13:20:51Z | 18:58:45Z `e8bb1de` | 20274 | fill7-cycle403 / fix-landed-recovery-wave12 |
| 2 | git23 | t_261214154035e7d6d7 | 15:40:35Z | 18:58:48Z `f67f825` | 11893 | fill5-cycle417 / verdict-wave20-ordering |
| 3 | git26 | t_261214182116d6bc7a | 18:21:16Z | 18:58:53Z `13f732f` | 2257 | fill8-cycle432 / squash-share-wave27 |
| 4 | git16 | t_26121418394418ae1f | 18:39:44Z | 18:59:00Z `697b6d1` | 1156 | SL-PLAN round 53 / areas C D |
| 5 | git17 | t_261214183944adcb6a | 18:39:44Z | 18:59:03Z `faa56be` | 1159 | SL-PLAN round 53 / areas E F |
| 6 | git15 | t_261214183944ba4737 | 18:39:44Z | 18:59:05Z `372b425` | 1161 | SL-PLAN round 53 / areas A B |
| 7 | git33 | t_2612141422387da78a | 14:22:38Z | 18:59:07Z `864ae1d` | 16589 | fill6-cycle409 / verdict-cluster-timing-wave16 |

Batch shape (2026-12-14): a single 22 s train, 18:58:45-18:59:07Z, adjacent gaps 3,5,7,3,2,2 s (median 3.0 s, mean 3.67 s); one cluster at the <=120 s rule (max gap 7 s), so no straggler leg. The brief's hub window 19:01:43-19:02:03Z (20 s, tier B) contains no commit in this clone (tier M).

### Cohort blocks: one contiguous cohort, four singletons (2026-12-14)

| Cohort (filed, D) | n | Rows | Landed positions | Median proxy age (s) | Age band (s) |
|---|---:|---|---:|---:|---|
| 13:20:51Z | 1 | git36 | 1 | 20274 (point) | ancient |
| 14:22:38Z | 1 | git33 | 7 | 16589 (point) | old |
| 15:40:35Z | 1 | git23 | 2 | 11893 (point) | old |
| 18:21:16Z | 1 | git26 | 3 | 2257 (point) | carried |
| 18:39:44Z | 3 | git16, git17, git15 | 4,5,6 | 1159 | 1156-1161 (fresh) |
| **All** | **7** | - | 1-7 | **2257** | **1156-20274 (17.5x)** |

The sole multi-row cohort (18:39:44Z, n=3) lands **contiguously** at positions 4-6 (3/3 = 100%), and inside its filed tie the landed order is row-id lexicographic (`...18ae1f` -> `...adcb6a` -> `...ba4737`, 3/3; a coin would match 1/6, so n=3 carries no weight). The four singleton cohorts occupy positions 1, 2, 3, 7 - interleaved around the block, not drained before or after it.

### Concordance: does any key predict position? (2026-12-14)

| Key (earlier-landed should...) | Set | Pairs | Conc | Disc | Tie | Tau | Adjacent |
|---|---|---:|---:|---:|---:|---:|---:|
| Filed asc | wave-30 n=7 | 21 | 13 | 5 | 3 | +0.444 | 3/4 |
| Proxy age asc | wave-30 n=7 | 21 | 8 | 13 | 0 | -0.238 | 2/6 |
| Seat asc | wave-30 n=7 | 21 | 7 | 14 | 0 | -0.333 | 2/6 |

No key predicts the batch - and the same 7 rows read **+0.444 on filed, -0.238 on age, -0.333 on seat**. The sign depends on the clock and the tie-break (the 18:39:44Z cohort is concordant-by-tie under filed but youngest-under-age), not on the rows. At n=7 one pair flip moves a 21-pair tau by 0.095.

### Sign comparison across waves (2026-12-14)

| Batch | n | Filed tau | Proxy-age tau | Seat tau | Source |
|---|---:|---:|---:|---:|---|
| wave-2 (08:47Z) | 14 | -0.209 | -0.511 (desc) | +0.055 | `tests/test_git2_batch_landed_order_1214.py:387-391` |
| wave-7 (11:58Z) | 15 | +0.058 | +0.165 (asc) | +0.058 | `studies/git23-verdict-wave7-ordering-1214.md:77-80` |
| wave-20 (15:28Z) | 5 | -0.200 | -0.200 (asc) / -0.600 (desc) | 0.000 | `studies/git23-verdict-wave20-ordering-1214.md:64-68` |
| wave-30 (18:58Z) | 7 | +0.444 | -0.238 (asc) | -0.333 | this study, 2026-12-14 |

Every key flips sign across waves; no portable ordering law survives four measured batches. The joint null across keys and waves is the evidence, not any individual reading.

### Hub pairing bound (2026-12-14)

| Measure | Value | Tier |
|---|---|---|
| Hub window | 19:01:43-19:02:03Z (20 s span) | B (brief) |
| Commit train | 18:58:45-18:59:07Z (22 s span) | M (this worktree) |
| Same-order relay delay | 176-178 s (first commit->window start, last commit->window end) | M+B |
| Permutation-invariant extrema | 156-198 s (any permutation stays inside) | M+B |
| Hub compression | 2 s (20 s vs 22 s; 9.1%) | M+B |

The relay delay band 176-178 s is the tightest yet measured (wave-7: 175-188 s, 13 s band, 27.7% compression, `studies/git17-verdict-cluster-timing-wave7-1214.md:113-115`; wave-20: 157-165 s, 8 s band, hub WIDER by 8 s). But the relay band is permutation-invariant: any ordering of the 7 hub notes still fits inside 156-198 s, so **hub LANDED order is unassigned from in-clone records**; committer order must never be quoted as hub order.

### Refill train: the separate dispatch clock (tier D, measured 2026-12-14)

The 7 emptied seats were refilled by fill7-cycle436; 6 replacement row ids are cited in this clone (git36's is not - unscanned):

| Refill # | Seat | Row | Filed (D) |
|---:|---|---|---|
| 1 | git15 | t_26121419064576373e | 19:06:45Z |
| 2 | git16 | t_2612141906465fe7f1 | 19:06:46Z |
| 3 | git17 | t_2612141906481ea685 | 19:06:48Z |
| 4 | git23 | t_2612141906501108b4 | 19:06:50Z |
| 5 | git26 | t_261214190651cf79de | 19:06:51Z |
| 6 | git33 | t_261214190653ed1e84 | 19:06:53Z |

Filing gaps 1,2,2,1,2 s (five gaps), span 8 s, seat order ascending **6/6 = 100%**. Land->refill lag: last commit 18:59:07Z -> first refill 19:06:45Z = 458 s; hub end 19:02:03Z -> first refill = 282 s, -> last cited refill = 290 s. At this row's freeze (HEAD `606b1c1`, 21:29:23Z) 5 of the 7 fill7-cycle436 replacement rows have landed: `53dd4b8` (git17) 19:29:38Z, `4c225bf` (git33) 19:43:30Z, `3877e40` (git15) 19:43:33Z, `42d770e` (git26) 19:43:37Z, `50e1d8d` (git16) 19:43:40Z; open: git23 (this row) and git36.

## Findings

1. **The wave-30 batch is measurable in-clone despite the empty hub window.** The 7 squashes at 18:58:45-18:59:07Z carry exactly the brief's 7 seats, and the hub window trails them by 176-178 s - the same relay offset as wave-7 (175-188 s). The window-only brackets the wave-30 siblings used miss the batch: git17 measured nearest commits 19:00:56Z/19:02:41Z (~105 s quiet span) and git26 measured n=0 in 19:01:43-19:02:03Z at its freeze - both true of the window, both silent about the ~3 min before it. (This worktree's own bracket: quiet 18:59:07Z -> 19:08:22Z, 555 s.)
2. **No clock orders the batch; the joint null is the finding.** Filed +0.444, proxy-age +0.238 in the other direction, seat -0.333 - three clocks, three signs, one batch. Across waves 2/7/20/30 every key flips sign at least once. A position inside a 22 s train is queue order, not a verdict.
3. **Cohort is the only structure.** The sole multi-row cohort (18:39:44Z, n=3) lands contiguously (3/3) at positions 4-6; the four singleton cohorts interleave at 1, 2, 3, 7. The age spread is 17.5x (1156-20274 s) with the oldest row at position 1 and the second-oldest at position 7 - no age law can survive that pair alone.
4. **Hub order is unassigned; the relay is a constant.** Same-order delays 176-178 s vs permutation-invariant extrema 156-198 s. The hub compresses the train by 9.1% (wave-7 compressed 27.7%; wave-20's hub was wider). Hub stamps cannot order or separate anything inside the window.
5. **Dispatch order and landed order are different clocks of the same 7 seats.** The refill train (19:06:45-53Z, gaps 1,2,2,1,2 s) drains seats in ascending order 6/6; the landing train reads seat tau -0.333. Neither is a seat-speed signal; both are queue artifacts.
6. **Freeze time decides the reading, so bracket the relay before declaring a gap.** git26's wave-30 study read n=0 landings at its 19:09:50Z freeze; this study measures the same clone lineage at HEAD `606b1c1` (21:29:23Z) and finds the 7-commit train trailing the hub window by 176-178 s (train start 18:58:45Z vs window start 19:01:43Z). The corroborating read sits in `studies/git2-refill-claim-latency-wave32-1214.md:45` (2026-12-14): "the wave-30 zero-open list matches the 18:58:45-59:07Z train".

## Ranked recipe (first = do first; deciding numbers)

| Rank | Rule | Deciding numbers |
|---|---|---|
| 1 (WINNER) | **Bracket the relay offset, then read the train: for a relayed hub window W, scan git for the row-commit train ~150-210 s before W and report its n, span, gaps, cohort stamps and contiguity - never a window-only bracket.** Wave-30: hub 19:01:43-03Z (B) -> train 18:58:45-59:07Z (M), n=7, 22 s, gaps 3,5,7,3,2,2 (median 3.0 s), seats = brief's 7 exactly, relay 176-178 s; a window-only bracket reads n=0 (git26) or ~105 s quiet (git17). |
| 2 | **Report order keys as a joint null across clocks and waves, never as a per-key law.** | Wave-30: filed +0.444 / age-asc -0.238 / seat -0.333 on the same 7 rows (21 pairs each); signs flip across waves 2/7/20/30; one flip moves a 21-pair tau by 0.095 (2026-12-14). |
| 3 | **Quote hub landed order as unassigned, bounded only by the permutation-invariant relay band; committer order is a labelled proxy, never hub order.** | Same-order 176-178 s vs extrema 156-198 s; hub span 20 s < commit span 22 s (compression 9.1%); relay band is invariant to every permutation (2026-12-14). |
| 4 | **Keep dispatch and landed clocks separate; stamp each row with its fill cohort and report lane sequence and contiguity, never a position as a seat verdict.** | Refill train 19:06:45-53Z: gaps 1,2,2,1,2 s, span 8 s, seat-ascending 6/6; landed train seat tau -0.333; land->refill lag 282-458 s; sole multi-row cohort contiguous 3/3 at positions 4-6 (2026-12-14). |
| 5 (REJECTED) | **Enforce oldest-first / youngest-first / seat-drain order, or merge proxy age into READY age.** | Ages 1156-20274 s (17.5x) with oldest at position 1 and second-oldest at position 7; filed +0.444 vs age -0.238 in one batch; true READY seconds NIC (`burst/supervisor.py:102-106`); proxy age contains claim+build legs, construction-confounded. |

Winner: rule 1. It is the only reading that recovers the batch the hub reports, and it converts the sibling n=0 / quiet-span readings into a bounded measurement. Rules 2-4 are its reporting discipline.

Measurable check for the winner (DONE WHEN for its follow-up): at the next hub window W, the lander/retro output scans W-210 s..W-150 s for the train, prints per train `n, span, gaps, median gap, cohort stamps, contiguity x/n, relay band (same-order vs permutation extrema), READY-age readable x/n`, flags `hub order: unassigned`, and a recomputation from git at that HEAD reproduces the committer table exactly.

## Limits / unscanned scope

- **True READY->LANDED per row is NIC for this batch.** Per-row READY/FIX/LANDED note seconds are not in this clone (`burst/supervisor.py:102-106` drops the event `at`, re-read 2026-12-14), so Clock A order and true READY-age order are untested. Filed (tier D) and proxy age (Clock P, construction-confounded) are the only per-row clocks measured.
- **Hub LANDED order is unassigned.** The relayed 20 s window (tier B) vs the measured 22 s train (tier M) leaves a permutation-invariant relay band of 156-198 s; the 176-178 s same-order reading is the tightest measured but does not exclude a permutation. Committer order is quoted only as a labelled proxy.
- **Builder-tip clock is 0/7.** `git log --all --grep=<row>` finds exactly one commit per row - its squash - so no pre-landing builder tip exists for any wave-30 row in this clone (measured 2026-12-14).
- **git36's refill row id is not cited in this clone** (searched `studies/` for fill7-cycle436 ids; only git15/16/17/23/26/33 appear), so the refill train is measured for 6/7 seats and git36's filed time is unscanned. git36's wave-30 study file (`studies/git36-fix-to-landed-wave30-1214.md`) is also absent at this freeze.
- **Ref states diverge across sibling worktrees.** git17's bracket (nearest 19:00:56Z `310e2d1`, 19:02:41Z `b3a2203`) uses shas that are not in this worktree's object DB (`git cat-file -t` -> not a valid object name, measured 2026-12-14; this worktree: `git fsck --unreachable` 0 unreachable, 2967 commit objects at this row's write and a reachable `--all` count of 2971 at the checker's run 40 min later as sibling worktrees land). Both clones agree no commit falls inside 19:01:43-19:02:03Z; every tier-M bracket in this file is from this worktree only.
- **n=7 is one train on one day (2026-12-14).** Cohort taus rest on 21 pairs; one flip moves a tau by 0.095. The claim is the joint null across keys and waves, not any individual reading.
- **Filed decode is tier D.** Ages inherit any row-id decode error; the cohort split is corroborated by the fill ids in the landing subjects themselves and by `studies/git2-refill-claim-latency-wave32-1214.md:45`, but per-row decode is not independently hub-verified in-clone.
- **Sibling readings are cited, not edited.** git26's wave-30 study read n=0 landings at its 19:09:50Z freeze (window-only bracket) and git2's wave-32 study's batch read "fill7-cycle436 (wave-30 refills): 4 landed at idx 2-3 (22.83-36.83 min), 3 censored (git23, git26, git36)" (`:157`) cannot be reconciled to the minute with this freeze's 5/7 landed by 19:43:40Z (git26's fill7 row landed 19:43:37Z) - both stand as cited; neither is this row's to fix.
- **Wave slice only.** No lineage, day or era re-census was run (allocation: gap-only, wave slice only). The name collides with 1212-dated `*-wave30-*` studies of the older era's 2026-12-12T03:39-03:41Z wave (fill5, seats git2/5/7/8/29; e.g. `studies/git29-wave30-landing-1212.md:8-10`); this file's wave-30 is the 2026-12-14 cycle436 train, and the brief's do_not_repeat note records no veto.
- **No wave-30 lander unscanned.** The burst lander implementation is not in this repo (searched 2026-12-14, following git2); `superleader/landing_queue.py` (enqueue appends :371, dequeue `pop(0)` :480, no sort in module) is the in-repo stored-order mechanism only. Whether the external lander sorts by a key this clone cannot see is unscanned.
- **No claim, no READY, no seat score.** The clone carries no claim clock, READY second, or seat-score field (`burst/supervisor.py:102-106`), so a seat-speed versus queue-position comparison cannot be tested; rules 1-4 are reporting discipline, not a proven speed law.

## Sources (dated; reference date 2026-12-14)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's brief (fill7 cycle436, allocation git23 verdict-wave30-ordering): 7 rows landed git at 2026-12-14T19:01:43Z-19:02:03Z, seats git15,16,17,23,26,33,36, proofs PASS; probe mix claimed21/todo25/blocked14; zero-open seat list; scoped landed >=1799 (7 new since 18:56:37Z) | 2026-12-14 | tool (row brief) | Batch definition, seats, hub window, probe |
| S2 | `git log --first-parent` at HEAD `606b1c1` (committer 2026-12-14T21:29:23Z): 7 contiguous row-commits 18:58:45-18:59:07Z (`e8bb1de`,`f67f825`,`13f732f`,`697b6d1`,`faa56be`,`372b425`,`864ae1d`), isolation gaps 805 s / 898 s | 2026-12-14 | tool (git measurement) | All tier-M times, gaps, cohort split |
| S3 | `git log --all` at HEAD `606b1c1` (`git fsck --unreachable` 0 unreachable; 2967 commit objects in this worktree at this row's write, measured 2026-12-14 - the reachable `--all` count rises as sibling worktrees land): no commit inside 19:01:43-19:02:03Z; quiet 18:59:07Z->19:08:22Z (555 s) | 2026-12-14 | tool (git measurement) | Hub-window emptiness, ref-state scope |
| S4 | `git log --all --grep=<row>` for all 7 row ids (exactly one commit each - the squash; measured 2026-12-14) | 2026-12-14 | tool (git measurement) | Builder-tip NIC 7/7 |
| S5 | Row-id decode for the 7 batch rows and the 6 cited fill7-cycle436 replacement rows (tier D; e.g. `t_2612141906501108b4` -> 2026-12-14T19:06:50Z) | 2026-12-14 | tool (decode) | Filed times, refill train |
| S6 | `studies/git23-verdict-wave7-ordering-1214.md` (2026-12-14; wave-7 n=15 table :43-57, taus :77-80, hub bound :102) | 2026-12-14 | method | Predecessor method, wave-7 comparator, hub-bound rule |
| S7 | `studies/git23-verdict-wave20-ordering-1214.md` (2026-12-14; wave-20 n=5, filed -0.200, age -0.200/-0.600, seat 0.000, tables :41-45,:64-68,:91) | 2026-12-14 | method | Same-seat predecessor, clock tiers, cross-wave table |
| S8 | `tests/test_git2_batch_landed_order_1214.py` (2026-12-14; wave-2 train n=14: filed -0.209, age-desc -0.511, cohort age-desc -0.508, seat tau +0.055, asserts :387-391; proxy discipline :128-134) | 2026-12-14 | method | Cross-wave comparator, tau formula, hub-bound method |
| S9 | `studies/git17-verdict-cluster-timing-wave7-1214.md` (2026-12-14; cluster rule <=120 s :31; wave-7 15 verdicts, span 47 s, max gap 10 s at 0.154/0.308; hub displacement 175-188 s :113-115) and `studies/lander-wave-batching-1210.md` (2026-12-11) | 2026-12-14 | method | Cluster band, relay comparator |
| S10 | `studies/git2-refill-claim-latency-wave32-1214.md` (2026-12-14; :45 "the wave-30 zero-open list matches the 18:58:45-59:07Z train"; :157 fill7-cycle436 batch read; :62 git17 fill7 row landed 19:29:38Z, lag 1370 s, idx 2; :51 pickup-index definition) | 2026-12-14 | method | Independent batch corroboration, refill cohort outcome |
| S11 | `burst/supervisor.py` (`notes_of` drops event `at`, :102-106) and `superleader/ready_note.py` (READY :96-97, LANDED :98-99, `parse` fills branch+sha :107,:122-128), read 2026-12-14 | 2026-12-14 | tool | Why true READY/LANDED seconds are NIC; verdict vocabulary |
| S12 | `superleader/landing_queue.py` (enqueue appends :371, dequeue `pop(0)` :480, no sort in module), read 2026-12-14 | 2026-12-14 | tool | Stored-order mechanism behind rules 2 and 4 |
| S13 | `studies/git26-squash-share-wave30-1214.md` (2026-12-14; n=0 reading at freeze `274efa9` 19:09:50Z, window-only bracket) and `studies/git15-seat-claim-age-distribution-wave30-1214.md:3` (2026-12-14; wave-30 probe and zero-open seats, tier B) | 2026-12-14 | method | Sibling readings this file supersedes/cites; freeze-time dependence |
| S14 | `studies/git29-wave30-landing-1212.md:8-10` (2026-12-12; older era's 2026-12-12T03:39-03:41Z wave-30, fill5, seats git2/5/7/8/29) | 2026-12-12 | method | Name-collision scope for the wave-30 slug |

Dated tally: S1-S14 = 14 dated sources; 13 dated 2026-12-14 (inside the 60-day tool threshold at reference date 2026-12-14) and 1 dated 2026-12-12 (also inside threshold).

## CHECK

Brief CHECK: `test -f studies/git23-verdict-wave30-ordering-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git23-verdict-wave30-ordering-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git23-verdict-wave30-ordering-1214.md --today 2026-12-14` (expect exit 0, no STALE line).

Scope: this row's committed diff is only `studies/git23-verdict-wave30-ordering-1214.md`; the harness `opencode.json` edit is restored and never staged.

CHECK output (measured, not claimed; checker sub-agent run, 2026-12-14, in this worktree):

- Brief CHECK: exit 0; dated-line count 51 (>= 5); `python3 -m pytest -q` last line `5727 passed, 4 skipped, 409 xfailed in 77.77s (0:01:17)` (checker sub-agent run, 2026-12-14; the same suite read `5727 passed, 4 skipped, 409 xfailed` at this row's pre-write baseline 2026-12-14).
- Freshness: exit 0; output `studies/git23-verdict-wave30-ordering-1214.md: dated=34 oldest=2026-12-11 reference=2026-12-14`, no STALE line (oldest date is the 2026-12-11 `studies/lander-wave-batching-1210.md` citation inside S9, 3 days old at reference, inside the 60-day tool threshold).
- Independent git re-verification at HEAD `606b1c1` (checker sub-agent, 2026-12-14): 7 first-parent row-commits 18:58:45-18:59:07Z with seats git36, git23, git26, git16, git17, git15, git33 in that order and exactly this study's shas; isolation `05412e1` 18:45:20Z (805 s) and `47474ed` 19:14:05Z (898 s); 0 commits inside 19:01:43-19:02:03Z across all refs; 1 commit per row id for all 7 ids (tips NIC 7/7); `git rev-parse HEAD` = `606b1c1` unchanged.
- `git status --porcelain` before restore, verbatim: ` M opencode.json` (pre-existing harness session config, present before this row's first edit) and `?? studies/git23-verdict-wave30-ordering-1214.md`; `opencode.json` is restored before commit and never staged, so the committed diff is this study file only.

## FILES

studies/git23-verdict-wave30-ordering-1214.md (new, only changed file)

---

*Study conducted 2026-12-14, reference date 2026-12-14.*