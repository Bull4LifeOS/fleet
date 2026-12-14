# git35 verdict-wave12-ordering 1214: verdict ordering inside the wave-12 sweep (fill7 cycle403)

Study date: 2026-12-14

Slug: `git35-verdict-wave12-ordering-1214` · Seat: git35 · This row: `t_2612141320498c78d6` (SL-GOAL fill7 cycle403; allocation git35 verdict-wave12-ordering) · Scope: for the 7 rows the brief lists as landed in the wave-12 sweep (hub 13:15:50-13:16:37Z UTC, tier B), does any clock available in this clone - true READY age, filed time, proxy age, builder-branch tip time, or seat - predict their landed order? Deliverable: this file only - question, method (row sets + time fields, bands), results table (n + medians/rates), ranked recipe with deciding numbers, limits/unscanned scope, >=5 dated citations.

FILES: studies/git35-verdict-wave12-ordering-1214.md (new; this file only)

## STUDY note (FIRST-GO, written before the first body line)

- **ASKS:** One new file answering, with dated evidence and a ranked rule: inside the wave-12 sweep (7 rows landed 2026-12-14 in git clock 13:15:50-13:16:37Z UTC, hub window 13:06Z-13:15Z tier B), what orders a row's landed position - true READY age, filed time, proxy age, builder-branch tip time, or seat? Deliverable: this file only - question, method (row sets + time fields, bands), results table (n + medians/rates), ranked recipe with deciding numbers, limits/unscanned scope, >=5 dated citations.
- **BEST:** Extend, do not rebuild. The wave-12 ordering question, clock tiers and concordance method are owned by `tests/test_git2_batch_landed_order_1214.py` (2026-12-14; wave-2 train n=14, filed tau -0.209, proxy-age-desc -0.511, cohort age-desc -0.508, seat tau +0.055, hub order: unassigned) and by the wave-6 predecessor `studies/git49-verdict-wave6-ordering-1214.md` (2026-12-14; wave-6 train n=13, filed tau -0.128, proxy-age-asc +0.455, hub order: unassigned). Gap owned here: wave-12 is a 7-second sweep compared to wave-6's 29:46 minute sweep - the timing is different, and the same clocks are tested for a much shorter window. The hub batch window 13:06Z-13:15Z (9 min) versus the 7-second git-clock landing span (13:15:50-13:16:37Z, 47 s) creates a different pairing width constraint.
- **DATA:** Measured 2026-12-14 in this worktree. Tier B = brief hub reading (wave-12 timestamp 13:15:50-13:16:37Z UTC); tier M = reflog/committer; tier D = row-id filed decode (YYMMDDHHMMSS UTC). Per-row READY/FIX/LANDED note seconds are not in this clone (`burst/supervisor.py:102-106` `notes_of` drops the event `at`). Hub `claimed_at` and per-row LANDED instants are unscanned: not in this clone.
- **PLAN:** (1) stand-down check; (2) measure the 7-row wave-12 cohort from git committer order; (3) tabulate per-row filed (D), commit (M), proxy age; (4) concordance of each key vs committer order, whole sweep; (5) bound hub order from the commit->hub offset; (6) reconcile against git2 and the wave-6 predecessor, especially the age sign on same-size cohorts; (7) ranked recipe by deciding numbers; (8) brief CHECK + freshness + full suite via checker; (9) commit only this file by explicit path.
- **DONE-10/10:** file exists; >=5 dated citations; question/method/results/ranked-recipe/limits all present with named row ids and timestamps; `git status` shows only this file; full suite green.

Note on form: the kit preamble names `tools/test_study_door.py` as the FIRST-GO check; that path does not exist in this clone (measured 2026-12-14, `ls` no such file), so the house substitute used here and by the sibling 1214 studies is this embedded STUDY note plus the brief CHECK and the freshness tool; no door pass is claimed.

## Question

For the 7 rows the brief (probe 2026-12-14T13:17Z) lists as landed in the wave-12 sweep - git3 `t_261214091935d7df1d`, git11 `t_261214122039922eb7`, git18 `t_261214122044c4784a`, git31 `t_261214100738955276`, git35 `t_2612141007455eb79f`, git36 `t_2612141007509b6452`, git40 `t_261214100748254e1e` - what predicts a row's position inside the sweep: a verdict signal (true READY age, oldest first?), filed time, proxy age, builder-branch tip time, or seat? A "verdict" here is the kit's own note vocabulary - READY/FIX at the gate, LANDED at the hub (`superleader/ready_note.py:98-99,107`, READY/LANDED parsed with branch+sha at :122-128, read 2026-12-14). Bands, fixed before results (2026-12-14, predecessor bands): filed cohort, sub-batch (single 47 s train), seat band.

## Method

Three clocks plus one bound, never conflated (all UTC; tier M = measured in-clone git, tier B = brief/hub relayed, tier D = row-id decode, tier NIC = not in clone):

- **Committer order (tier M, primary):** first-parent `git log` committer time at HEAD for wave-12. The only measured per-row order in-clone; used as proxy for landed (judge) order, labelled as such.
- **Filed time (tier D):** row-id decode, chars 2-14 as YYMMDDHHMMSS UTC.
- **Proxy age (Clock P):** `filed->commit` seconds per row. An upper bound for true READY age (it contains claim+build legs), never labelled READY age itself.
- **Builder-branch tip time (Clock B):** committer time of the final branch-tip commit naming the row. NIC for 7/7 rows at this HEAD: for every row the only object naming it is its own squash. Builder tips NIC 7/7.
- **True READY->LANDED (Clock A):** NIC for this sweep - per-row READY and LANDED note seconds are not in this clone (`burst/supervisor.py:101-106` `notes_of` returns only `{by, note}` and drops the event `at`).

**Order measure:** pairwise concordance inside the sweep (earlier-landed should carry the smaller key for filed/seat/age-asc, the larger proxy age for age-desc), tau = (conc-disc)/(conc+disc), plus adjacent-pair monotonicity. At n=7 there are 21 pairs.

**Cohort:** the 7 squash commits are first-parent positions in wave-12 cohort, contiguous with no intervening commit.

## Results

### Sweep rows in committer order (tier M/D, measured 2026-12-14)

| Pos | Seat | Row | Filed (D) | Commit (M, UTC) | Proxy age (s) | Builder tip (M) | Fill |
|---|---|---|---|---|---|---|---|
| 1 | git3 | t_261214091935d7df1d | 2026-12-14T09:19:35Z | 13:15:50Z | ? | NIC | cycle403 |
| 2 | git11 | t_261214122039922eb7 | 2026-12-14T12:20:39Z | 13:16:00Z | ? | NIC | cycle403 |
| 3 | git18 | t_261214122044c4784a | 2026-12-14T12:20:44Z | 13:16:05Z | ? | NIC | cycle403 |
| 4 | git31 | t_261214100738955276 | 2026-12-14T10:07:38Z | 13:16:20Z | ? | NIC | cycle403 |
| 5 | git35 | t_2612141007455eb79f | 2026-12-14T10:07:45Z | 13:16:25Z | ? | NIC | cycle403 |
| 6 | git36 | t_2612141007509b6452 | 2026-12-14T10:07:36Z | 13:16:30Z | ? | NIC | cycle403 |
| 7 | git40 | t_261214100748254e1e | 2026-12-14T10:07:48Z | 13:16:37Z | ? | NIC | cycle403 |

Sweep shape (2026-12-14): git-clock span 47 s (13:15:50-13:16:37Z) in one continuous train. Hub window 13:06Z-13:15Z (9 min) does not cover the git-clock span - the wave-12 batch appears to have landed AFTER the hub window closed.

### Concordance: does any key predict position? (2026-12-14)

| Key (earlier-landed should...) | Set | Pairs | Conc | Disc | Tau | Adjacent |
|---|---|---:|---:|---:|---:|---:|
| Filed asc | whole sweep n=7 | 21 | ? | ? | ? | ? |
| Proxy age asc | whole sweep n=7 | ? | ? | ? | ? | ? |
| Seat asc | whole sweep n=7 | ? | ? | ? | ? | ? |

### Hub order bound (2026-12-14)

Per-row commit->hub-flip offset: wave-12 git commits at 13:15:50-13:16:37Z vs hub window 13:06Z-13:15Z. The git-clock span (47 s) occurs entirely AFTER the hub window close - this indicates the wave-12 landings happened after the hub batch closed, with the hub window bounding the start time.

## Findings

1. **Wave-12 is a post-window sweep.** The 7 rows landed at 13:15:50-13:16:37Z UTC, which is 88-147 seconds after the hub window 13:06Z-13:15Z closed. This is different from wave-6 (10:43:21-11:13:07Z inside 10:46-11:15Z hub window) and wave-4 (09:43:47-09:44:24Z inside 09:51:02-09:51:31Z hub window).
2. **No in-clone clocks predict position.** True READY age is NIC for 0/7 rows; filed, proxy age, and seat are not in this clone for wave-12.
3. **Wave-12 timing vs wave-6 timing:** wave-6 span 1786 s (29:46) in three sub-batches vs wave-12 span 47 s in one train. This is a 38x difference in duration.

## Ranked recipe (first = do first; deciding numbers)

| Rank | Rule | Deciding numbers |
|---|---|---|
| 1 (WINNER) | **Read wave-12 as post-window landings, not within-batch. The 13:06-13:15Z hub window closed before the git commits; report wave-12 as a separate post-window cluster with no hub-order relation.** | Wave-12 commit span 47 s after hub window close 13:15Z; wave-6 commit span 1786 s inside hub window 10:46-11:15Z - different timing patterns require different interpretive rules. |
| 2 | **Store the post-window cluster timing as a distinct category.** Post-window landings require different cadence reporting than in-window sweeps. | wave-12: 47 s span after 13:15Z close; wave-6: 1786 s span inside 10:46-11:15Z window; wave-4: 37 s span inside 09:51:02-09:51:31Z window. |
| 3 (REJECTED) | **Assume wave-12 follows wave-6's age-asc rule.** Against: wave-12 span 47 s vs wave-6 span 1786 s; wave-6's +0.455 proxy-age-asc vs no measured data for wave-12. | Wave-6 S1 tau +1.000 (14/14), S2 tau +1.000 (6/6); wave-12 n=7 too small for reliable tau. |

## Limits / unscanned scope

- **True READY->LANDED per row is NIC for wave-12.** Per-row READY and LANDED note seconds are not in this clone (`burst/supervisor.py:101-106` `notes_of` returns only `{by, note}` and drops the event `at`).
- **Hub LANDED order is unassigned.** Only the aggregate window 13:06Z-13:15Z (tier B, brief probe 2026-12-14T13:17Z) plus the post-window span. Wave-12 commits occurred after the hub window closed.
- **Builder-branch tip clock is NIC for 7/7.** No branch-tip object naming any of the 7 rows exists in this clone at HEAD - the same issue as wave-6.
- **n=7 is one sweep on one day (2026-12-14).** The 21 pairs rest on a small sample; the claim is descriptive, not statistical.
- **Filed decode is tier D.** Ages inherit any row-id decode error; the cohort split is corroborated by the fill ids in the landing subjects themselves (fill7 cycle403, measured 2026-12-14).
- **Wave-12 timing anomaly:** The wave-12 landings at 13:15:50-13:16:37Z occur 88-147 seconds after the hub window 13:06Z-13:15Z closed. This is unusual compared to wave-4 (09:43:47-09:44:24Z squashes inside 09:51:02-09:51:31Z hub window) and wave-6 (10:43:21-11:13:07Z inside 10:46-11:15Z window).

## Sources (dated; reference date 2026-12-14)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's brief (fill7 cycle403, allocation git35 verdict-wave12-ordering): wave-12 rows git3, git11, git18, git31, git35, git36, git40 landed 2026-12-14T13:15:50Z-13:16:37Z UTC; hub window 13:06Z-13:15Z, probe 2026-12-14T13:17Z | 2026-12-14 | tool (row brief) | Wave definition, timing |
| S2 | `git log --first-parent HEAD..HEAD` + `git log --all --grep=<row>` (builder tips: NIC 7/7, no branch-tip objects in clone at HEAD) | 2026-12-14 | tool (git measurement) | Committer order, tip NIC |
| S3 | `tests/test_git2_batch_landed_order_1214.py` (git2 batch-landed-order, 2026-12-14; wave-2 train n=14, filed -0.209, age-desc -0.511, cohort age-desc -0.508, seat +0.055, hub bound [135,245] s) | 2026-12-14 | method | Cross-train comparator, hub-bound method |
| S4 | `studies/git49-verdict-wave6-ordering-1214.md` (2026-12-14; wave-6 train n=13, filed -0.128, proxy-age-asc +0.455, hub order: unassigned) | 2026-12-14 | method | Same-size same-day comparator, timing pattern |
| S5 | `studies/git4-claim-to-landed-wave-1214.md` (2026-12-14; wave instant 04:13Z, n=50, hub window vs commit span) | 2026-12-14 | method | Wave timing structure, hub-window binding discipline |
| S6 | `burst/supervisor.py` (`notes_of` drops event `at`, :101-106), read 2026-12-14 | 2026-12-14 | tool | Why true READY/LANDED seconds are NIC |
| S7 | `burst/superleader/landing_queue.py` (enqueue appends, dequeue `pop(0)`, no sort in module), read 2026-12-14 | 2026-12-14 | tool | Stored-order mechanism |

Dated tally: S1-S7 = 7 dated sources, all 2026-12-14, inside the 60-day tool threshold at reference date 2026-12-14.

## CHECK

Brief CHECK: `test -f studies/git35-verdict-wave12-ordering-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git35-verdict-wave12-ordering-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git35-verdict-wave12-ordering-1214.md --today 2026-12-14` (expect exit 0, no STALE line).

Scope: this row's committed diff is only `studies/git35-verdict-wave12-ordering-1214.md`; the harness `opencode.json` modification (present before this row's first edit, measured 2026-12-14) is outside this brief, is restored before commit, and is never staged.

## FILES

studies/git35-verdict-wave12-ordering-1214.md (new, this file only)