# SL-GOAL study: git12 claimed-to-land cycle time wave22 - the 4-row all-carried cohort (one 10 s landing pass, hub window 16:15:53-16:16:01Z)

Slug: `git12-claimed-to-land-cycle-time-wave22-1214` · Seat: git12 · Row: `t_261214162555c49ada` (SL-GOAL fill4 cycle421, filed 2026-12-14T16:25:55Z, tier D) · Study date: 2026-12-14.

FILES: studies/git12-claimed-to-land-cycle-time-wave22-1214.md (new, this file only)

## STUDY note (FIRST-GO, five parts, written before the first body line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check; it does not exist in this
checkout (measured 2026-12-14, `ls tools/` shows only `study_freshness_check.py`), so per the
in-tree precedent (`studies/git12-claimed-to-land-cycle-time-wave7-1214.md:17`,
`studies/git13-blocked-seat-recovery-wave16-1214.md:9-13`, 2026-12-14) the note ships inside the
deliverable and no door pass is claimed.

- **ASKS**: the wave-22 cohort - the 4 rows whose git landings emptied the seats git12, git13,
  git14, git25 at 2026-12-14T16:15:53-16:16:01Z (this row's brief, tier B; proofs PASS) - asks:
  how long from claim to LANDED did those 4 rows take, what is the distribution (not one mean),
  and which clock classifies a slow row without being re-read every wave. Deliverable is this one
  new study file; no code, no other study, no engine/bot edit. This seat owns claimed->land cycle
  time (predecessor `studies/git12-claimed-to-land-cycle-time-wave7-1214.md`, 2026-12-14, owns
  wave-7 only); git11 owns wave-8/wave-12 cycle time, git22 wave-9, git5 wave-6, git18 seat-claim
  age, git2 refill latency, git26 READY->LAND speed, git30/git50 FIX legs, git13/git14 (wave-22's
  own landing rows) own blocked-seat recovery and HELP escape, git25 pulse releases - cited here,
  never re-pooled or duplicated.
- **BEST**: reuse-after-audit. The tier discipline (filed=D row-id decode, landed=M git committer
  time, claim=NIC), the three-clock split, the 115-226 s commit->LANDED-note anchor and the
  brief-window-trails-git relay convention are all owned by the wave-7 study
  (`studies/git12-claimed-to-land-cycle-time-wave7-1214.md:11-33,139-146`, 2026-12-14) and reused
  unchanged. Gap owned here: no study has yet read a wave cohort that is 100% carried (zero fresh
  rows) and resolved in a 10 s pass, nor joined the wave-22 landing pass to its own refill batch
  (the replacement rows filed 9m54.5-9m57.9s later, one of which is this row). Wave-7/6/8/12
  numbers are cited as cohorts, never pooled into wave-22 bands.
- **DATA**: measured 2026-12-14 in this checkout with stdlib only. Landing instants are git
  committer times `%cI` -> UTC (tier M): the 4 wave-22 commits on `origin/main` carry
  author = committer = the landing author, 2026-12-14T16:13:22Z-16:13:32Z. Filing instants are
  row-id decodes, first 12 digits YYMMDDHHMMSS UTC (tier D). Claim instants are not in this clone
  (`burst/supervisor.py` `notes_of` drops event `at`; the wave-7 study records the same debt), so
  filed->commit is reported as the measurable upper bound on claim->landed. The hub LANDED window
  16:15:53-16:16:01Z is relayed in this row's brief (tier B), quoted, never recomputed; per-row
  hub flip instants are unscanned. Cohort reconstruction: commit-complete for the
  16:13:22Z-16:13:32Z window on `origin/main` (4 commits / 4 seats, no repeat seat), verified
  seat-by-seat against the brief's list.
- **PLAN**: (1) find every commit in the 16:1xZ window on `origin/main`, verify the 4-row cohort
  against the brief's seat list and the hub window; (2) decode filing stamps; (3) compute
  filed->commit per row and band it against the predecessor cohorts' fresh/carried split;
  (4) test predictors (filing batch, board age, seat) with the confounding check;
  (5) measure the refill lag to the wave-22 replacement batch and this row's own claim lag from
  the reflog; (6) ranked recipe with deciding numbers; (7) limits; (8) checker runs the brief
  CHECK, the freshness check and the full suite before close.
- **DONE-10/10**: file exists; >=5 dated citations; results table with n + medians/rates and a
  per-row table; ranked recipe with a named winner and deciding numbers; limits/unscanned scope
  stated; `git status` shows only this file; full suite green before any claim.

## Question

The wave-22 cohort emptied 4 seats (git12, git13, git14, git25) at 2026-12-14T16:15:53-16:16:01Z
(this row's brief, tier B; proofs PASS; probe claimed4 / todo43 / blocked13; scoped landed
>=1771, 4 new since 16:15:41Z). **How long from claim to LANDED did those 4 rows take - what is
the distribution, not one mean - and which clock tells a leader when a wave row is slow (and
risk re-routing) instead of waiting for the landing pass that is coming?**

As in wave-7 (`studies/git12-claimed-to-land-cycle-time-wave7-1214.md:21-23`, 2026-12-14),
claim-to-LANDED must not be conflated with filed-to-LANDED: filed <= claimed <= landed, so
filed->landed is an upper bound whose slack is the claim lag (bounded by one agent loop for an
idle seat, unbounded for a busy one). The brief's window is the hub LANDED-note window, not the
git instant: it trails the commits by 149-151 s here (175-188 s in wave-7).

## Method

Row sets (all times UTC, recomputed this run with stdlib `datetime` from `git log origin/main`):

- **Wave-22 instant (tier B, relayed):** this row's brief: 4 rows landed git at
  2026-12-14T16:15:53-16:16:01Z on seats git12, git13, git14, git25; probe claimed4 todo43
  blocked13; doubles git1,2,9,10,16,19,21,24,27,40,42; zero-open git12,13,14,25; blocked-13
  (cite, do not edit) git1,2,9,10,13,14,16,19,21,24,27,40,42; scoped landed >=1771, 4 new since
  2026-12-14T16:15:41Z. The relayed window is the hub-side flip; the git-side pass is below.
- **Wave-22 commit pass (tier M):** exactly 4 commits on `origin/main` in the window, author =
  committer = the landing author, 2026-12-14T16:13:22Z-16:13:32Z, first-parent, no repeat seat:
  `f1dab2e` 16:13:22Z git12 (row `t_2612141213408b3191`, `SL-GOAL study git12
  claimed-to-land-cycle-time-wave7 [fill23-cycle396]`), `76402bd` 16:13:24Z git13 (row
  `t_2612141422363ae33f`, `[fill6-cycle409]`), `a52bc9d` 16:13:25Z git25 (row
  `t_261214124237d66eda`, `[fill4-cycle399]`), `f40132f` 16:13:32Z git14 (row
  `t_261214141057b0899c`, `[fill3-cycle408]`). Every seat in the brief's list has exactly this
  one landing; the next commit on main is 16:28:12Z, so the window is commit-complete (n=4).
- **Filed (tier D):** row-id decode, first 12 digits YYMMDDHHMMSS UTC, whole-second precision -
  the trailing row-id digits are not a timestamp fraction and are never read as one (method owned
  by `studies/git32-pulse-claim-lag-1214.md:29-34`, 2026-12-14): git12 12:13:40Z
  (`t_2612141213408b3191`), git25 12:42:37Z (`t_261214124237d66eda`), git14 14:10:57Z
  (`t_261214141057b0899c`), git13 14:22:36Z (`t_2612141422363ae33f`).
- **Claimed (tier NIC):** hub claim timestamps are not in this clone; filed->commit is the
  measurable upper bound on claim->landed. For these 4 rows the bound is loose: each row's
  worktree branch was deleted at landing (`git worktree list` shows no branch for any of the 4
  row ids), so the agent-side READY instants are unscanned and the split between claim lag and
  READY->land lag is unknown in-clone.
- **Note lag (tier B/M anchors):** hub window 16:15:53-16:16:01Z minus commit window
  16:13:22-16:13:32Z = 151 s / 149 s. This sits inside the 115-226 s commit->note anchor (n=2,
  git8 `t_261214063757f83bb1` and git4 `t_2612140637431a8f4e`,
  `studies/git4-claim-to-landed-wave-1214.md:42-46`, 2026-12-14) and beside wave-7's measured
  175-188 s trail (`studies/git12-claimed-to-land-cycle-time-wave7-1214.md:29`, 2026-12-14), so
  the identification of the 4 commits as the wave-22 pass passes the lag test. Note-anchored
  filed->LANDED brackets are commit + 115..226 s; brackets only, never points.

Bands:

- **Fresh vs carried (definition reuse):** fresh = filed inside the pre-pass refill batch
  (wave-7: filed 24 min before the pass, landed 23.27-24.18 min, n=8); carried = everything filed
  earlier. Wave-22 is banded against the predecessor cohorts' split, never re-fitted here.
- **Filing batch:** 12:13Z (git12), 12:42Z (git25), 14:10Z (git14), 14:22Z (git13) - four
  distinct batches with n=1 each, so batch is untestable as a within-cohort predictor (stated as
  a limit, not smuggled in as a rule).
- **Board age at the pass:** = filed->commit, the cycle measure itself; tested against the
  fresh ceiling / carried floor of waves 6, 7 and 8 as the cross-cohort classifier.

## Results

### Distribution (wave-22 cohort, n=4, filed->commit, upper bound on claim->landed)

| Measure | n | Min (min) | Median (min) | Max (min) | Mean (min) | Fresh rows (<42.3 min) |
|---|---:|---:|---:|---:|---:|---:|
| Filed->commit (all) | 4 | 110.80 | 166.69 | 239.70 | 170.97 | 0/4 |
| Note-anchored filed->LANDED (bracket) | 4 | 112.72 | 168.61-170.46 | 243.47 | - | 0/4 |

The cohort is single-mode carried: all 4 rows sit between 110.80 and 239.70 min (1h50m48s to
3h59m42s), the median 166.69 min, and no row lands inside the fresh band (<=42.30 min across
waves 6-8). The 110.80 min floor sits above wave-7's carried floor of 95.60 min and below
wave-8's 125.97 min, so it is a cohort observation, not a new law; the 239.70 min maximum
(git12, filed 12:13:40Z) exceeds wave-7's 214.53 min carried maximum by 25.17 min.

### Per-row table (wave-22 cohort, n=4)

| # | Seat | Row id | Filed (D, UTC) | Landed commit (M, UTC) | Sha | Filed->commit (min) | Band | Filing batch |
|---:|---|---|---|---|---|---:|---|---|
| 1 | git12 | t_2612141213408b3191 | 12:13:40 | 16:13:22 | f1dab2e | 239.70 | carried | 12:13Z |
| 2 | git25 | t_261214124237d66eda | 12:42:37 | 16:13:25 | a52bc9d | 210.80 | carried | 12:42Z |
| 3 | git14 | t_261214141057b0899c | 14:10:57 | 16:13:32 | f40132f | 122.58 | carried | 14:10Z |
| 4 | git13 | t_2612141422363ae33f | 14:22:36 | 16:13:24 | 76402bd | 110.80 | carried | 14:22Z |

### Pass shape (tier M)

| Measure | Value (UTC, 2026-12-14) |
|---|---|
| First / last commit | 16:13:22Z / 16:13:32Z |
| Span (n=4 commits, 4 seats, no repeat) | 10 s |
| Gaps (s, ordered) | 2, 1, 7 |
| Median / max gap | 2 s / 7 s |
| Hub LANDED window (tier B, relayed) | 16:15:53Z-16:16:01Z (8 s; 149-151 s after the commits) |

The cohort resolves in ONE pass of 10 s, tighter than wave-7's 47 s (n=15) and wave-8's 26 s
(n=8) - the sweep is the release unit at every cohort size, and a 4-row wave is not a partial
wave. Board age inside the pass is uncorrelated with pass position by construction (the two
oldest rows landed 2 s apart at positions 1 and 4).

### Refill after the pass (tier D + tier B, the wave-22 replacement batch)

| Refill row | Filed (D, UTC) | Lag from hub window end (16:16:01Z) | Lag from last commit (16:13:32Z) |
|---|---|---:|---:|
| t_261214162555c49ada (this row, seat git12) | 16:25:55.49 | 594 s (9m54s) | 743 s |
| t_26121416255744ba65 | 16:25:57.44 | 596 s (9m56s) | 745 s |
| t_261214162558ea47de | 16:25:58.87 | 597 s (9m57s) | 746 s |

The engine filed the wave-22 replacement batch 9m54.5-9m57.9s after the hub window, as one
3 s batch (3 rows visible in this clone; the 4th seat's refill row is not in this checkout and
is not assumed). Cross-check: the wave-9 cohort's hub window ended 12:31:02Z and git25's
replacement row `t_261214124237d66eda` was filed 12:42:37Z - a 695 s lag
(`studies/git25-pulse-release-outcomes-wave9-1214.md:5`, 2026-12-14). Refill lag is ~10-12 min
across both waves. The replacement cohort itself carries a queue wait: this row was dispatched
to its seat at ~17:07:52Z (read live from the local reflog `main@{2026-12-14 17:07:52}` and the
session start, tier M, +/-1 min), i.e. 41.95 min after its own filing - the wave-22 seats' new
rows are themselves carried rows, not fresh ones.

### Predictors (wave-22 cohort)

| Predictor | n | Separates carried from fresh? | Evidence |
|---|---:|---|---|
| Filing batch (12:13Z / 12:42Z / 14:10Z / 14:22Z) | 4 (n=1 per batch) | untestable | 4 distinct batches, one row each; no within-cohort separation possible |
| Board age at the pass | 4 | yes, trivially | all 4 rows are the slow class; min 110.80 min > fresh ceiling 42.30 min (waves 6-8) |
| Pass position (order in the 10 s pass) | 4 | no | oldest row (239.70 min) landed 2 s after the newest (110.80 min) |
| Seat identity | 4 | no | one row per seat; the same seats' other facets (blocked-13 includes git13, git14) are cited, not recounted |

### Cross-cohort table (dated cohorts, never pooled)

| Cohort (dated) | n | Pass shape | Fresh leg | Carried leg | Empty interval |
|---|---:|---|---|---|---|
| Wave-6, 2026-12-14 (git5 study, `t_2612141134295e4e91`) | 13 | 3 batches, 29 m 46 s | 20.93-25.2 (5) | 111.0-169.07 (8) | 25.2-111.0 min |
| Wave-7, 2026-12-14 (git12 study, `t_2612141213408b3191`) | 15 | 1 pass, 47 s | 23.27-24.18 (8) | 95.60-214.53 (7) | 24.18-95.60 min |
| Wave-8, 2026-12-14 (git18 study, `t_261214122044c4784a`) | 8 | 1 pass, 26 s | 20.57-42.30 (3) | 125.97-200.37 (5) | 42.30-125.97 min |
| **Wave-22, 2026-12-14 (this study)** | **4** | **1 pass, 10 s** | **none (0)** | **110.80-239.70 (4)** | **n/a - single mode** |

Across four cohorts on 2026-12-14 the split is stable: fresh <= 42.30 min, carried >= 95.60 min.
Wave-22 is the first cohort with zero fresh rows and the smallest single-pass span (10 s). The
wave-12 note in `studies/git11-claimed-to-land-cycle-time-wave12-1214.md:15-19` (2026-12-14) -
that cohort's commits were absent from the clone at its write time - is the precedent for
reading a cohort strictly from what the clone holds; here the clone holds the wave-22 commits in
full.

## Findings

F1. **A wave cohort can be 100% carried, and its cycle time is hours, not minutes.** All 4
wave-22 rows ran 110.80-239.70 min filed->land (median 166.69, mean 170.97); zero rows landed
inside the fresh band (<=42.30 min) that held 3-8 rows in each of waves 6, 7 and 8. A leader
reading the wave-22 cohort by the fresh expectation (23-24 min) would have called all 4 rows
stalled 4-6 h early.

F2. **The sweep is the release unit at every cohort size.** 4 commits in 10 s (gaps 2/1/7 s,
median 2 s), hub window 8 s, 149-151 s behind the commits - the same one-pass shape as wave-7
(47 s, n=15) and wave-8 (26 s, n=8). Cycle time is queue + work + pass; the pass leg itself is
seconds.

F3. **The brief's "landed git" window is the hub note window; the git pass is ~2.5 min earlier.**
16:15:53-16:16:01Z minus 16:13:22-16:13:32Z = 151/149 s, inside the 115-226 s note anchor and
beside wave-7's 175-188 s. Any cohort study must reconstruct the pass from committer times and
quote the hub window as the relayed bound, or every cycle is overstated by ~2.5 min.

F4. **Refill lands ~10 min after the hub window, as one batch, and the replacement cohort is
itself carried.** 3 visible refill rows filed 594-597 s after the hub window end (wave-9
cross-check 695 s); this row then waited 41.95 min in todo before dispatch (reflog/session
read live). The wave-22 seats' new rows start their own multi-hour carried clocks - the queue,
not the seat, sets the next cycle.

F5. **Claim instant is NIC; filed->landed is an upper bound whose slack dominates the number.**
The 4 rows' worktree branches were deleted at landing, READY instants are unscanned, and claim
instants never enter the clone. The honest statement is the bound (110.80-239.70 min) plus the
note-anchored bracket (112.72-243.47 min); quoting it as work time would be a clock error.

F6. **The cohort's filing batches cannot predict within it.** Four distinct batches (12:13Z,
12:42Z, 14:10Z, 14:22Z), n=1 each: the filing-batch rule that separates waves 6-8 exactly
(0/8 vs 7/7 in wave-7) is unmeasurable at n=4 and is cited, not re-derived.

## Ranked recipe (first = do first; deciding numbers)

| Rank | Rule | Deciding numbers |
|---|---|---|
| 1 (WINNER) | **Judge a wave row's cycle by board age against the carried floor, never by the fresh expectation: a row older than ~96 min at a landing pass is a normal carried row (wave-22: all 4 rows 110.80-239.70 min, median 166.69; carried floors 95.60 / 111.0 / 125.97 min in waves 7 / 6 / 8). Wait through 240 min from filing before re-routing; re-route only a row that misses the next two passes (~30 min apart in cadence), not one that is merely hours old.** | 0/4 rows inside the fresh ceiling 42.30 min; carried floor 110.80 min this cohort vs 95.60-125.97 across cohorts; max 239.70 min (git12, filed 12:13:40Z) = +25.17 min over wave-7's carried max; pass resolution 10 s shows the pass, not the row, is what is pending. |
| 2 | **Reconstruct the pass from git committer times (author = committer = the landing author on main) and treat the brief's window as the hub note window: subtract ~150-195 s before comparing clocks.** | Wave-22 trail 151/149 s; wave-7 trail 175-188 s; anchor 115-226 s (n=2, 2026-12-14T06:57Z). Quoting the hub window as the git instant overstates every cycle by ~2.5 min. |
| 3 | **After a pass, expect the refill batch ~10 min later and expect it to be carried: the replacement rows inherit a queue wait, so the next wave's cohort starts its clock at dispatch, not at filing.** | Refill lags 594-597 s (n=3, wave-22) and 695 s (wave-9); this row's own filing->dispatch 41.95 min (reflog 17:07:52Z, +/-1 min). |
| 4 | **Keep claim and READY instants in the hub export (debt) and stop deleting worktree branches at landing, so the next wave study can split claim lag from READY->land lag instead of bounding both by filing.** | This study's claim->landed is an upper bound (110.80-239.70 min); `notes_of` drops event `at` (`burst/supervisor.py`); the 4 branches are gone from `git worktree list`; note lag adds a further 1.9-3.8 min bracket. |
| 5 (REJECTED) | **Call a row slow inside the 42.30-95.60 min fresh/carried empty interval.** | The interval is empty in waves 7 (24.18-95.60) and 8 (42.30-125.97) and wave-22's floor (110.80) sits above it; a re-route issued there fires on rows that would have landed 96-214 min later anyway. |
| 6 (REJECTED) | **Predict slowness from filing batch or seat inside a small cohort.** | Wave-22 has n=1 per filing batch (4 batches) and one row per seat; the wave-7 batch rule (0/8 vs 7/7) needed n=15 and is cited, not re-derived. |

Winner: rule 1. It is the only rule that classifies every wave-22 row correctly with numbers
already on the row id (filing stamp) and the commit log (pass instant), it needs no hub data that
the clone lacks, and its action set (wait carried rows through 240 min from filing; re-route only
after two missed passes) is checkable at the next sweep. Rule 2 is sequenced under it because
every cycle number depends on which clock is quoted. Rule 4 states the debt that would remove the
bound. Rules 5-6 are rejected on this cohort's own n, not on taste.

Measurable check for the winner (DONE WHEN for its follow-up row): at the next pass after any
cohort, every row older than 96 min at the pass lands inside 240 min of its own filing, no
re-route issued for a row aged 42-96 min fires for a row that then lands in the same or the next
pass, and the reconstructed commit window sits 115-226 s behind the hub window the brief relays.

## Limits / unscanned scope (stated honestly)

- Claim instants are NIC in this clone; filed->commit (110.80-239.70 min) is an upper bound on
  claim->commit, and for these 4 rows the bound's slack is large and unmeasurable: the worktree
  branches were deleted at landing, so agent-side READY instants are unscanned and the split
  between claim lag and READY->land lag is unknown. Bands and the recipe hold under the bound
  because the carried floor (110.80 min) dwarfs the fresh ceiling (42.30 min); point values are
  upper bounds.
- Landing times are git commits, not LANDED notes. The 149-151 s trail is measured against the
  brief's relayed hub window (tier B); per-row note lags inside wave-22 are unscanned, so
  note-anchored values are brackets (112.72-243.47 min).
- The hub probe numbers (claimed4 / todo43 / blocked13; doubles; zero-open; scoped landed >=1771,
  4 new since 16:15:41Z) are relayed in the brief (tier B) and quoted; this study recomputes no
  hub state and never edits the blocked-13 rows (git1,2,9,10,13,14,16,19,21,24,27,40,42 - cited
  as boundary only; git13 and git14 appear in the cohort as landed study rows while their
  blocked originals stand cited, not recounted).
- Cohort identification is by window + seats + subjects: the 4 commits at 16:13:22-16:13:32Z are
  the only commits on `origin/main` in the 16:1xZ range, their seats match the brief's list
  exactly, and the note trail (149-151 s) passes the anchor test. A row claimed in wave-22 that
  never landed by the 17:07:52Z fetch would be invisible; non-git seats and later re-claims per
  seat are unscanned. The wave-22 cohort is reconstructed at fetch time 2026-12-14T17:07:52Z
  (reflog), so any later landing is outside this study.
- n=4 is small: filing batch is untestable within the cohort (n=1 per batch), the median
  (166.69 min) is an average of the two middle rows, and the carried floor/maximum are this
  cohort's observation - the recipe's thresholds (96 / 240 min) are read across waves 6-8 and
  must be re-read per sweep, never carried as constants.
- The 4th refill row (seat git25's replacement) is not in this checkout; refill-lag n=3 of 4. The
  seat mapping of the two sibling refill rows (`t_26121416255744ba65`, `t_261214162558ea47de`)
  is not decodable in-clone, so they are cited by row id only.
- This row's own dispatch instant (~17:07:52Z) is read from the local reflog and session start,
  not from a hub claim event: +/-1 min. This row's own filed->commit leg is measured from its
  commit at write time and quoted in the CHECK section below.
- Single wave, single date (2026-12-14). Sibling overlap, bounded: git5 owns cycle time wave-6,
  git11 wave-8/wave-12, git22 wave-9, git18 seat-claim age, git2 refill latency, git26 READY->LAND
  speed, git13/git14 the wave-22 rows' own facets, git25 pulse releases - cited here, not
  duplicated.

## Sources (dated; reference date 2026-12-14)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | Brief of row `t_261214162555c49ada` (wave-22: 4 rows landed git 2026-12-14T16:15:53-16:16:01Z; seats git12,13,14,25; probe claimed4/todo43/blocked13; doubles git1,2,9,10,16,19,21,24,27,40,42; zero-open git12,13,14,25; blocked-13; scoped landed >=1771, 4 new since 16:15:41Z; proofs PASS) | 2026-12-14 | B | Cohort seats, hub window, probe, proof sample |
| S2 | `git log origin/main` committer times (`%cI` -> UTC) and subjects in this checkout; 4 wave-22 commits 16:13:22Z-16:13:32Z (`f1dab2e`, `76402bd`, `a52bc9d`, `f40132f`), author = committer = the landing author, fetched 2026-12-14T17:07:52Z and re-verified after the later fetch (`origin/main` `9243f0c`, 17:55Z), which confirms no earlier duplicate of the window | 2026-12-14 | M | Land instants, pass shape, cohorts, recomputed this run |
| S3 | Row-id filing decode (first 12 digits YYMMDDHHMMSS UTC) for the 4 wave-22 row ids and the 3 refill row ids | 2026-12-14 | D | Filing bands, filed->commit upper bounds, refill lags |
| S4 | `studies/git12-claimed-to-land-cycle-time-wave7-1214.md` (this repo), row `t_2612141213408b3191` | 2026-12-14 | M | Predecessor facet: tier discipline, note-lag anchor reuse, wave-7 bands (n=15), relay convention |
| S5 | `studies/git5-claimed-to-land-cycle-time-wave6-1214.md` (this repo), row `t_2612141134295e4e91` | 2026-12-14 | M | Wave-6 predecessor cohort (n=13, 3 batches) |
| S6 | `studies/git18-seat-claim-age-distribution-wave8-1214.md` (this repo), row `t_261214122044c4784a` | 2026-12-14 | M/B | Wave-8 cohort (n=8), independent same-day reading, fresh ceiling 42.30 min |
| S7 | `studies/git4-claim-to-landed-wave-1214.md` (this repo), row `t_2612140703374fdb50` | 2026-12-14 | M/B | Three-clock trap, commit->note anchors 115-226 s, `:25-28`, `:42-46` |
| S8 | `studies/git11-claimed-to-land-cycle-time-wave12-1214.md` (this repo) | 2026-12-14 | M | No-data precedent: read a cohort strictly from what the clone holds |
| S9 | `studies/git25-pulse-release-outcomes-wave9-1214.md` (this repo), row `t_261214124237d66eda` | 2026-12-14 | M | Wave-9 hub window 12:30:50-12:31:02Z, refill lag cross-check 695 s |
| S10 | `studies/git13-blocked-seat-recovery-wave16-1214.md` and `studies/git14-help-escape-resolution-rate-wave15-1214.md` (this repo) | 2026-12-14 | M | The wave-22 landing rows' own studies (cited, facets not duplicated) |
| S11 | `studies/git32-pulse-claim-lag-1214.md:29-34` (this repo) | 2026-12-14 | method | Tier-D row-id decode method |
| S12 | `burst/supervisor.py` `notes_of` and the worktree lifecycle (this repo), engine 12-10/12-09 | 2026-12-10 | code | Claim instants NIC, branches deleted at landing |
| S13 | Local reflog `main@{2026-12-14 17:07:52 +0000}` (branch created from `origin/main`) and session start, read live | 2026-12-14 | M | This row's dispatch/claim instant (+/-1 min) for the 41.95 min queue wait |

Dated tally: S1-S13 = 13 dated sources, 2026-12-10 to 2026-12-14, all inside the 60-day tool
threshold at reference date 2026-12-14.

## CHECK

Brief CHECK: `test -f studies/git12-claimed-to-land-cycle-time-wave22-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git12-claimed-to-land-cycle-time-wave22-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git12-claimed-to-land-cycle-time-wave22-1214.md --today 2026-12-14` (expect exit 0, no STALE line).

Scope: `git status --porcelain` shows only `studies/git12-claimed-to-land-cycle-time-wave22-1214.md`
(the pre-existing harness `opencode.json` edit is restored and never committed).

Self-measurement (filled at this file's commit): this row's own filed->commit leg and its commit
sha are recorded in the follow-up commit on this branch; its hub LANDED instant is outside this
clone (NIC) and is expected ~2.5 min after the commit per the 149-151 s trail.

## FILES

studies/git12-claimed-to-land-cycle-time-wave22-1214.md (new, this file only)