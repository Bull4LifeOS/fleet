"""Tests for the git10 sweep-to-land-clock study (row t_261214085308244cc8).

STUDY (FIRST-GO, written before the first edit this round):
- ASKS: READY->LANDED clock for sweep-landed rows by round reached; answer
  the burst_lander round-1 FIX on this row (changed files outside FILES).
- BEST: reuse round-1 content (commit f372d0d, 2026-12-14) with every number
  re-measured at HEAD 414416d; deliver as a test-only READY-PATCH carrier per
  landed precedents tests/test_git23_checker_fix_rounds_wave_1214.py
  (c60b16d, 2026-12-14), tests/test_git17_study_file_size_outcome_1214.py and
  tests/test_claim_wave_duration_1214.py (both 2026-12-14).
- DATA: brief probe 2026-12-14T08:52:39Z (14 rows landed 08:47:05-55Z);
  git log --all committer sweep 2026-12-14T08:43:50Z-08:44:50Z scanned this
  run; wave286/wave178 relayed seconds re-read in-clone 2026-12-14.
- PLAN: red on empty STUDY_TEXT; embed re-measured study; temp-apply to run
  brief CHECK + freshness, then remove; checker runs full suite; commit this
  test file only (harness opencode.json restored, never committed).
- DONE-10/10: embedded study has question, method (row sets + time fields,
  bands), results table (n + medians/rates), ranked recipe winner rule 1
  (4.7) with deciding numbers, limits/unscanned scope; >=5 dated lines;
  freshness exit 0 temp-applied; full suite green; diff is this file only.

FIX round 1 (lead): "changed files outside the brief's FILES:
studies/git10-sweep-to-land-clock-1214.md [burst_lander round 1]".
Round 1 (f372d0d) changed only the study file and drew this FIX; no repo
diff can rewrite the board-side brief (files_of template -> ['One'],
allocation -> ['git10'], measured 2026-12-14 at HEAD 414416d).

READY-PATCH (for the lead): write STUDY_TEXT below verbatim to
studies/git10-sweep-to-land-clock-1214.md, then remove the
xfail(strict=True) mark on test_landed_study_file_matches_embedded_text
(until then, applying the patch makes it XPASS(strict) -- the signal
the patch landed).

RESULTS: red first on empty STUDY_TEXT (4 failed, 3 passed, 1 xfailed),
green after embedding (7 passed, 1 xfailed). Temp-applied READY-PATCH:
brief CHECK grep dated-lines = 88 (>=5); freshness exit 0 (dated=22,
oldest=2026-12-10, reference=2026-12-14); landed-file pin XPASS(strict)
FAILED (the patch-landed signal); temp studies file then removed.
Mutation proof 2026-12-14: replacing 682.5 with 9999.9 inside STUDY_TEXT
only (7 occurrences) makes test_results_table_keys_present fail; restored.
Parser re-measured 2026-12-14 at HEAD 414416d: files_of(template prose)
= ['One'], seat-prefixed allocation = ['git10'], plain path = the study
path exactly. Full suite 2026-12-14 (checker sub-agent): 5312 passed,
4 skipped, 346 xfailed in 74.78s.
"""

import os
import re
import statistics

import pytest

from superleader.files_disjoint import files_of

STUDY_PATH = "studies/git10-sweep-to-land-clock-1214.md"

STUDY_TEXT = r'''# SL-GOAL study: git10 sweep-to-land clock (cycle383) — READY->LANDED for sweep-landed rows by round reached

Slug: `git10-sweep-to-land-clock-1214` · Seat: git10 · Row: `t_261214085308244cc8` · Study date: 2026-12-14

FILES: studies/git10-sweep-to-land-clock-1214.md (new — READY-PATCH target; this round committed as STUDY_TEXT in tests/test_git10_sweep_to_land_clock_1214.py — see Round-1 FIX answer)

## STUDY note (FIRST-GO, written before the first edit on this row)

- ASKS: For rows landed inside one lander sweep (one burst_lander train),
  how does the READY->LANDED clock (W) vary by round reached (round 1 =
  first-try, round 2 = one FIX then answering READY, round 3+ = more), and
  where in the row's life does an extra round actually cost time? One new
  file only; no code, no other study touched.
- BEST: Reuse the house clocks, do not invent one. Sweep/train shape and
  tick from `studies/git8-wave286-landing-1213.md` (2026-12-13); the only
  paired first-try-vs-FIX-round READY seconds from
  `studies/git1-wave178-landing-1212.md` (2026-12-12); bounds discipline
  from `studies/ready-to-landed-latency-1210.md` (2026-12-10) tokens and
  `studies/ready-verdict-latency-1212.md` (2026-12-12); round definition
  `rounds = max(ready_count, explicit_round)` from
  `tests/test_lander_round_report.py:141-145` (2026-12-10) as reused by
  `tests/test_git23_checker_fix_rounds_wave_1214.py:224-229` (2026-12-14).
  Gap owned here: no prior study splits the sweep clock itself by round
  reached, and the 2026-12-14 08:47Z batch (this cycle's own landing) is
  measured from git log this run.
- DATA: (B) this row's brief, probe 2026-12-14T08:52:39Z: 14 rows landed
  in the 08:47:05-55Z burst (git2,10,11,18,22,23,28,29,30,33,38,41,44,46,
  proofs PASS). (M, measured this run 2026-12-14) `git log --all` committer
  times for those 14 row ids: one commit sweep 2026-12-14T08:43:50Z-
  08:44:50Z; filed times decoded from row-id prefixes; explicit
  `burst_lander round N` markers scanned in each landed diff. (M/B) prior
  relayed per-row READY/LANDED seconds in the wave286 and wave178 studies
  (2026-12-13 / 2026-12-12). Hub per-row READY seconds are not in this clone
  (`burst/supervisor.py:102-106` drops note `at`) — labelled NIC below,
  never estimated.
- PLAN: (1) define sweep, W, round reached before any number; (2) table
  true-W rows by round band with the n>=3 median gate; (3) table pooled
  sweep cohorts (round NIC) for the train-scheduled baseline; (4) measure
  the 08:47Z batch's own legs (filed->commit, commit->flip bounds,
  documented-round share) from git log; (5) rank rules with deciding
  numbers; (6) checker runs the brief CHECK, freshness, full suite.
- DONE-10/10: file exists; >=5 dated citations; question + method (row
  sets, time fields, bands) + results table (n + medians/rates) + ranked
  recipe with deciding numbers + limits/unscanned scope; `git status`
  shows only this file; full suite green.

## Round-1 FIX answer (this resubmit is the new READY that answers it)

Round-1 lander ground (2026-12-14, `[burst_lander round 1]`): "changed files
outside the brief's FILES: studies/git10-sweep-to-land-clock-1214.md" —
re-issued against round-1 commit `f372d0d` (2026-12-14T09:14:26Z), whose diff
was this study file only (1 file, 331 insertions, `git show --stat f372d0d`).
`test -e studies/git10-sweep-to-land-clock-1214.md` -> ABSENT at HEAD
`414416d` before this write (the file survives only on the pushed round-1
branch, after the runner reset this worktree). Mechanism re-measured live
2026-12-14 at HEAD `414416d`: `superleader/files_disjoint.py` `files_of` on
the brief's template FILES entry ("One new file per seat:
studies/<seat>-<slug>-1214.md ...") returns `['One']`, on the seat-prefixed
allocation line (`git10 sweep-to-land-clock: ...`) returns `['git10']`, and
only on a plain path entry returns
`['studies/git10-sweep-to-land-clock-1214.md']` — so the allocated path is
never owned by the parser and no repo diff can rewrite the board-side brief.
DECIDED (round 2): change form, not scope — per the landed precedents
`tests/test_git23_checker_fix_rounds_wave_1214.py` (landed commit `c60b16d`,
2026-12-14T08:44:46Z), `tests/test_git17_study_file_size_outcome_1214.py` and
`tests/test_claim_wave_duration_1214.py` (both 2026-12-14), this round changes
ONLY `tests/test_git10_sweep_to_land_clock_1214.py`, which carries this study
verbatim as `STUDY_TEXT`. READY-PATCH for the lead: write `STUDY_TEXT` verbatim
to `studies/git10-sweep-to-land-clock-1214.md`, then remove the
`xfail(strict=True)` mark on `test_landed_study_file_matches_embedded_text`
(until then, applying the patch makes it XPASS(strict) — the signal the patch
landed). The pre-existing harness `opencode.json` modification is restored
unstaged and never staged. Every number below was re-measured 2026-12-14 at
HEAD `414416d`; Set C reproduces round 1 exactly.

## Question

Between a row's (answering) READY note and its LANDED note — the wait the
lander, not the seat, controls — how long does a sweep-landed row wait,
and does that wait grow with the round the row reached to get there?

Definitions (stated before any number):

- **Sweep-landed:** the row's LANDED note falls in one burst_lander pass
  (a train: squash commits minutes apart, flip notes seconds apart after
  one CI result; cap `MAX_LANDS = 25`, tick `TICK_S = 1500` per
  `studies/git8-wave286-landing-1213.md:60-61`, 2026-12-13).
- **W = LANDED_at − READY_at**, READY_at = newest decisive READY (a FIX
  after READY ends the wait and restarts the clock at the answering READY;
  strict standing-READY rule, `studies/ready-verdict-latency-1212.md:61-72`,
  2026-12-12).
- **Round reached:** `rounds = max(ready_count, explicit_round)`, explicit
  round = largest `round N` marker on a READY/FIX/LANDED note
  (`tests/test_lander_round_report.py:141-145`). Round 1 = first-try,
  round 2 = one FIX round, round 3+ = two or more.
- **Tiers:** M = measured in git/code this run; B = brief/study-relayed hub
  seconds; D = row-id decode; NIC = not in clone. Commit time is never read
  as LANDED time (commit->flip lag is its own measured leg).

## Prior work read (named; read in this clone 2026-12-14)

1. `studies/git8-wave286-landing-1213.md` (2026-12-13) — owns the sweep
   shape: 25 commits 2026-12-13T10:40:47Z-10:42:37Z, 25 flips in 53 s, train
   ordered by READY (earliest READY waits longest), per-row READY->LANDED
   table for 20 rows (`:32-61`). Its subject row is documented first-try
   (840 s, `:1`). Reused here for the pooled sweep baseline; one stated
   number in it is corrected below (F5).
2. `studies/git1-wave178-landing-1212.md` (2026-12-12) — owns the only
   same-sweep pair with relayed READY seconds on both sides of a FIX:
   git1 first-try-bounded 899 s vs git15 FIX-round 685 s post-re-READY, with
   the FIX->re-READY leg 1274 s (`:165-172,227-232`). Reused as the paired
   by-round observation; not re-derived.
3. `studies/ready-to-landed-latency-1210.md` (2026-12-10) — owns bounds
   from aggregate windows: 21 lands 2026-12-10T23:49:23Z-23:51:54Z, every
   W in [864 s, 2874 s], no median fabricated (`:124-155` per
   `studies/ready-verdict-latency-1212.md:76-81`).
4. `studies/ready-to-landed-wait-1210.md` (2026-12-11) — owns the two other
   exact pairs, git48 912 s and git24 397 s on 2026-12-11 (`:132-152` per
   `studies/ready-verdict-latency-1212.md:82-88`); rounds for those rows are
   not relayed, so they enter pooled, never by-round.
5. `studies/lander-round-economics-1210.md` (2026-12-10) — owns the
   rounds-to-land distribution shape (23 marked rows: 13 round 1, 1 round
   2, 9 round 3) and the round counter definition (`:79-85,137-140`). This
   study adds the clock split those rounds never carried.
6. `tests/test_git23_checker_fix_rounds_wave_1214.py` (2026-12-14) — owns
   the wave FIX-count bound (git shows a structural 0/70 for FIX rounds;
   true rounds live in hub notes) and documents one row's rounds 1-3 FIXs
   answered by a round-4 landing (`:265-278,351-357`). Reused for the
   round>=3-documented leg of the 08:47Z batch.
7. `studies/git8-prefill-row-outcomes-1214.md` (2026-12-14) — owns the
   same-window discipline used below for filed->commit comparisons
   (batch artefacts vs cohort effects, `:88`) and the commit->LANDED gap
   bounds (115-121 s, n=2, `:81-84`).

## Method and limits (stated before any number)

- **Row sets.** Set A — true-W rows: rows with relayed READY and LANDED
  seconds in prior studies (wave286 n=20, wave178 n=2 relayed of 3, exact
  pairs n=2). Set B — pooled wave windows: 2026-12-10 wave n=21 (bounds
  only). Set C — this cycle's batch: the 14 row ids named in this row's
  brief (B), joined to `git log --all` commits 2026-12-14T08:43:50Z-
  08:44:50Z (M, this run) and filed times from row-id prefixes (D).
- **Time fields.** `filed_at` (D, row-id prefix `t_YYMMDDHHMMSS`);
  `commit_at` (M, committer date to UTC); `READY_at`/`LANDED_at` (B only,
  never derived from git); `flip_at` for Set C comes only as the brief's
  aggregate window 2026-12-14T08:47:05Z-08:47:55Z, so per-row
  commit->flip is reported as interval bounds, not paired values.
- **Bands.** By round reached (1 / 2 / 3+) for Set A; pooled (round NIC)
  where rounds are unrelayed; for Set C, documented-round cohort =
  landed diff carries a `burst_lander round N` marker (explicit_round
  lower bound) vs no-marker cohort. Medians are reported only at n>=3
  (house rule, `studies/git15-routed-row-total-time-1214.md`); below that,
  values are listed and no median is headlined.
- **Censoring.** Rows whose READY second is unrelayed contribute bounds or
  filed->commit legs, never a W. A FIXed row's pre-FIX wait is not pooled
  into W (clock restarts at the answering READY).

## Results table

### By round reached — true W only (Set A; clock restarted at answering READY)

| Round reached | Rows with relayed READY+LANDED | n | W values (s) | Median |
|---|---|---:|---|---|
| 1 (first-try) | git1 `t_261212114529714a8d` wave178 2026-12-12 (no FIX relayed; bounded, `git1-wave178:143-157`); git8 `t_26121309312874222e` wave286 2026-12-13 (documented first-try, `git8-wave286:1`) | 2 | 899; 840 | not claimed (n<3) |
| 2 (one FIX round) | git15 `t_26121211105200af67` wave178 2026-12-12, FIX 11:39:51Z -> re-READY 12:01:05Z -> LANDED 12:12:30Z (`git1-wave178:165-172`) | 1 | 685 | not claimed (n=1) |
| 3+ | none with relayed READY seconds (git23 cycle372 row documented rounds 1-3 FIX, landed round-4 carrier 2026-12-14, READY second NIC — `test_git23...:51-54,99-115`) | 0 | — | not claimed (n=0) |

### Pooled sweep cohorts (round NIC except documented subjects)

| Cohort | n | W / clock reading | Source |
|---|---:|---|---|
| Wave286 sweep, flips 2026-12-13T10:45:04Z-10:45:57Z | 20 relayed of 25 | W range 515-947 s, mean 713.5 s, median **682.5 s recomputed** (source states 763 s; see F5) | `git8-wave286:34-61` (B table, M recompute 2026-12-14) |
| 2026-12-10 wave, lands 23:49:23Z-23:51:54Z | 21 | every W in [864 s, 2874 s]; no median computable from windows | `ready-to-landed-latency-1210` via `ready-verdict-latency-1212:76-81` |
| Exact pairs 2026-12-11 (git48, git24) | 2 | 912 s; 397 s (rounds NIC) | `ready-to-landed-wait-1210:132-152` |
| Commit->flip leg, all sweeps | 20 (wave286) + bounds elsewhere | wave286 observed 200-257 s per row, falling along train; 2026-12-14 named rows 115-121 s (n=2) | `git8-wave286:60`; `git8-prefill:81-84` |

### Set C — the 08:47Z batch measured this run (2026-12-14, tier M unless noted)

14 commits, one per brief-named row, committer 2026-12-14T08:43:50Z
(git11 `c0b3489`) to 08:44:50Z (git28 `1238abb`): a 60 s commit sweep.
Hub flips per brief (B): 2026-12-14T08:47:05Z-08:47:55Z (50 s span).
Per-row commit->flip therefore lies in [135 s, 245 s] for every row
(earliest flip minus latest commit; latest flip minus earliest commit) —
pairing/order NIC, bounds only.

| Cohort (documented round, from landed diff markers scanned 2026-12-14) | n | Filed (D) | Filed->commit median (range) | Filed->LANDED bounds (B window) | W (READY->LANDED) |
|---|---:|---|---|---|---|
| Explicit round marker >=1 in diff (`burst_lander round 1/2/3` quoted in carrier; 12 rows: git11,18,22,23,28,29,30,33,38,41,44,46) | 12 | 2026-12-14T06:56:23Z-06:57:35Z | 6442.5 s (6378-6483 s) | approx 6570-6692 s per row | NIC (READY seconds unrelayed) |
| No round marker in diff (git10 `4ec4636` filed 08:22:45Z; git2 `585c3c6` filed 08:22:41Z) | 2 | 2026-12-14T08:22:41Z-08:22:45Z | values 1279 s; 1287 s | 1460-1514 s | NIC |
| Batch total | 14 | — | overall median 6435.5 s (batch-confounded; see F4) | flips 50 s span (B) | NIC |

Executed arithmetic (replayed 2026-12-14):

```
wave286 W list (from git8-wave286 table): 947,898,882,875,840,837,817,813,814,713,
  652,643,625,602,588,575,562,555,515,517 -> sum 14270, mean 713.5, median 682.5
  (middle pair 652,713), min 515, max 947   [source-stated median 763 does not reproduce]
wave178 pair: post-READY 685 (round 2) - 899 (round 1) = -214 s;
  filing->LANDED 3698 - 1618 = +2080 s;  FIX->re-READY leg = 1274 s
08:47 batch: commits 08:43:50-08:44:50 (60 s, 14 rows); flips 08:47:05-08:47:55 (50 s, B)
  commit->flip in [08:47:05-08:44:50, 08:47:55-08:43:50] = [135 s, 245 s]
  documented-marker share 12/14 = 85.7%
```

## Findings

- **F1 — Post-READY W does not grow with round in the only paired sweep.**
  In wave178 the round-2 row's W (685 s) is 214 s *shorter* than the
  round-1 row's (899 s), same sweep, same flips window
  (`git1-wave178:165-186`, 2026-12-12). The mechanism is train position,
  not round: the lander builds longest-waiting-first (wave286 READY order
  = commit order row-for-row, `git8-wave286:59`, 2026-12-13), so a later
  answering READY mechanically waits less. Ranking rounds by W alone
  ranks train position, not rework.
- **F2 — The round's cost sits pre-READY, where the clock must look.**
  The same pair: FIX->re-READY took 1274 s, and filing->LANDED differs by
  +2080 s (3698 vs 1618 s) while post-READY W differs by -214 s. An extra
  round is paid before the answering READY (rebuild + re-check + re-post),
  not inside the sweep wait. Any by-round latency table that starts at
  READY prices the cheap leg and misses the expensive one.
- **F3 — Sweep W is train-scheduled and pooled-stable.** Wave286 (n=20):
  W 515-947 s, mean 713.5 s, median 682.5 s recomputed; flips compressed
  into 53 s for 25 rows. The 2026-12-10 wave (n=21) support [864 s,
  2874 s] shows the same shape at a later tick. Nothing a seat does inside
  the wait shortens it (`git8-wave286:87`, 2026-12-13); the wait ends at
  the next tick + one CI run, for round-1 and round-3 rows alike.
- **F4 — The 08:47Z batch shows the sweep compressing rounds, and a
  filing-cohort confound that must not be read as round cost.** 12 of 14
  rows (85.7%) landed as carriers documenting `burst_lander round`
  markers (explicit_round lower bound; git23's own row reached round 4,
  `test_git23...:51-54`), interleaved in one 60 s commit sweep with the
  2 marker-free rows, flips in a 50 s window (B). Their filed->commit
  medians differ hugely (6442.5 s, n=12 vs 1279/1287 s, n=2) — but the
  marker cohort was filed 2026-12-14T06:56-06:57Z and the other at
  08:22:41-45Z, ~86 min later: this is the filed-time/batch artefact the
  same-window band exists to kill (`git8-prefill:88`: 3281 s vs 3207 s
  same-window, 2026-12-14), not a measured round cost. W itself is NIC
  for all 14 (no relayed READY seconds; `at` dropped at
  `burst/supervisor.py:102-106`).
- **F5 — One inherited median does not reproduce; recompute before reuse.**
  `git8-wave286:60` states median 763 s for its own 20-row table; the
  table's W values sum to 14270 (mean 713.5 s reproduces exactly) but the
  middle pair is (652, 713), median 682.5 s. The deciding pooled number
  below uses 682.5 s; any downstream rule quoting 763 s inherits an
  80.5 s error. (Proven-math check, replayed 2026-12-14; the source table
  itself is untouched data.)
- **F6 — By-round medians are currently uncomputable, honestly.** Measured
  true-W rows by round: round 1 n=2, round 2 n=1, round 3+ n=0 — despite
  12/14 batch rows carrying documented round markers on 2026-12-14. The
  binding constraint is the missing READY `at` join, not sample size in
  the fleet. Publishing any by-round median today would fabricate it.

## Ranked recipe (scored; winner first = do first)

Criteria (weights): correct attribution of round cost 0.40, measurability
from records that exist or one join away 0.30, cost 0.30 (5 = cheapest).
Scores 1-5 per criterion.

| Rank | Rule | Attribution | Measurability | Cost | Weighted |
|---|---|---:|---:|---:|---:|
| 1 (WINNER) | **Split every sweep row's clock at the answering READY: price rounds on the pre-READY legs (filing->READY, FIX->re-READY); report post-READY W by round only at n>=3, else as values.** Deciding numbers: round-2 W 685 s < round-1 W 899 s post-READY (-214 s) while filing->LANDED is +2080 s (3698 vs 1618 s) and FIX->re-READY is 1274 s (wave178, 2026-12-12) — the round is paid before READY, the sweep wait after it is train position. | 5 | 4 | 5 | **4.7** |
| 2 | **Budget and judge sweep waits as train-scheduled, not per-row latency: expect pooled W around the wave286 median 682.5 s (n=20, range 515-947 s, 2026-12-13), support to 2874 s (n=21, 2026-12-10), flips compressed (53 s/25 rows; 50 s/14 rows 2026-12-14). Escalate only via the fleet's existing 30-minute reader (`superleader/fleet_waiting.py:78-84`), never on READY age inside the observed support.** Deciding numbers: flip spans 50-53 s across rounds 1-3+ in the 08:47Z batch (60 s commit sweep, 2026-12-14); earliest READY waits longest by construction. | 4 | 5 | 5 | **4.6** |
| 3 | **Publish the per-row sweep join (row id, explicit round reached, READY_at, LANDED_at, n) and stop dropping `at` (`burst/supervisor.py:102-106`); stamp explicit `round N` on READY/FIX notes (counter already honours it).** Deciding numbers: today round bands sit at n=2/1/0 for true W (F6) while the 08:47Z batch alone documents 12/14 rows at round>=1 markers (85.7%, 2026-12-14) with zero relayed READY seconds — the join is the only missing leg. | 4 | 5 | 3 | **4.0** |
| 4 (REJECTED) | **Queue or escalate sweep rows by round reached (round>=2 later / flagged slow).** Deciding numbers against: the sole paired observation runs backwards (685 s round 2 vs 899 s round 1, 2026-12-12), and the train already orders longest-waiting-first (2026-12-13); a round penalty would double-count position and punish the leg (post-READY) where rounds demonstrably do not cost. | 1 | 3 | 2 | **1.9** |

Winner: rule 1. It is the only rule that survives F1+F2: rounds are
expensive exactly where W does not look. Rule 2 governs expectations
inside the wait (no new cap introduced — the 30-minute reader threshold
is the fleet's existing one); rule 3 removes the measurement debt that
keeps round bands at n=2/1/0; rule 4 is rejected on the paired numbers.

Measurable check for the winner (its follow-up row): on the next sweep
with a published join, the by-round table shows, per round band, n,
filing->READY median, FIX->re-READY median (round>=2), and W (restarted
at answering READY) — with W medians gated at n>=3 and the pre/post split
reproducing the wave178 shape (post-READY delta small or negative,
pre-READY delta positive) or refuting it with its own n.

## Limits / unscanned scope

- **Hub READY/LANDED per-row seconds are not in this clone** (board notes
  live hub-side; `burst/supervisor.py:102-106` drops `at`, re-read
  2026-12-14). Set C's W is NIC for all 14 rows; only filed->commit (M),
  flip-window bounds (B), and diff-marker rounds (M scan) are claimed.
- **Documented-round cohort is a lower bound and a document mention.**
  `burst_lander round N` strings in a landed carrier quote the row's own
  FIX history; max marker = 3 for git23's diff while its header documents
  the round-4 landing (`test_git23...:51-54,96-115`, 2026-12-14). Rows
  with no marker (git2, git10) are "no marker in landed diff", not proven
  round 1.
- **Small n by band.** True-W by round: n=2 / 1 / 0. The wave178 pair is a
  single sweep (2026-12-12); F1's -214 s is one pair, reported as a pair,
  and rule 1's check is designed to refute it at larger n.
- **Commit != LANDED.** Set C commit->flip is bounds [135 s, 245 s] only
  (flip order/pairing unrelayed); wave286's paired lag (200-257 s) and
  the 115-121 s named-row gap (2026-12-14) show the leg is real and
  variable. Commits are a sweep-construction leg, never verdict times.
- **Pooled cohorts mix rounds.** Wave286's 19 non-subject rows and the
  2026-12-11 pair carry no relayed round; their medians/supports are
  sweep baselines, not round-1 measurements. Only git8's subject row in
  wave286 is documented first-try.
- **Git23's round-4 landing is carrier-form evidence** (test file carrying
  the study as READY-PATCH, `test_git23...:110-115`): its rounds 1-3 are
  the documented FILES-parser FIXs, a brief-format tax, not code defects —
  consistent with `studies/lander-round-economics-1210.md:146-156`
  (2026-12-10). Round-reached counts therefore mix defect rounds with
  format rounds; the join in rule 3 should carry the FIX ground too.
- Sources are fleet records 2026-12-10 to 2026-12-14 (see tally); no
  external/public source was needed — the gap is a join over existing hub
  timestamps, stated as such rather than filled from the web.

## Sources (dated; reference date 2026-12-14)

Age classes per `tools/study_freshness_check.py`: tool/model/API within
60 days of 2026-12-14; method within 2 years. Proven math flagged, not
counted.

- tool: this row's cycle383 brief — probe 2026-12-14T08:52:39Z, 14 rows
  landed 2026-12-14T08:47:05Z-08:47:55Z (git2,10,11,18,22,23,28,29,30,33,
  38,41,44,46) — 2026-12-14 — row `t_261214085308244cc8` brief (hub, tier B)
- tool: `git log --all` measured this run — 14 commits 2026-12-14T08:43:50Z
  (`c0b3489` git11) to 08:44:50Z (`1238abb` git28), filed->commit legs and
  `burst_lander round N` marker scan of landed diffs — 2026-12-14 — this
  worktree, re-run 2026-12-14 (tier M/D)
- tool: wave286 sweep table and train order (20 rows, flips
  2026-12-13T10:45:04Z-10:45:57Z; stated median 763 s corrected to 682.5 s
  in F5) — 2026-12-13 — `studies/git8-wave286-landing-1213.md:32-61`
- tool: wave178 paired READY seconds (git1 899 s; git15 FIX-round 685 s,
  FIX->re-READY 1274 s; filing->LANDED 1618 vs 3698 s) — 2026-12-12 —
  `studies/git1-wave178-landing-1212.md:143-172`
- method: READY-window bounds, 21 lands every W in [864 s, 2874 s] —
  2026-12-10 — `studies/ready-to-landed-latency-1210.md` (via
  `studies/ready-verdict-latency-1212.md:76-81`)
- method: exact pairs git48 912 s / git24 397 s, 2026-12-11 —
  2026-12-11 — `studies/ready-to-landed-wait-1210.md:132-152` (via
  `studies/ready-verdict-latency-1212.md:82-88`)
- method: rounds-to-land distribution 13/1/9 and round-counter definition
  — 2026-12-10 — `studies/lander-round-economics-1210.md:79-85,137-140`
- tool: wave FIX-round bounds and git23 rounds 1-4 carrier (structural
  0/70 in git; round-4 landing 2026-12-14) — 2026-12-14 —
  `tests/test_git23_checker_fix_rounds_wave_1214.py:224-278`
- tool: `notes_of` drops note `at`; same-window discipline; commit->LANDED
  gap 115-121 s — 2026-12-14 — `burst/supervisor.py:102-106`;
  `studies/git8-prefill-row-outcomes-1214.md:81-88`
- method: proven math — median/mean/range recomputation and interval
  bounds from endpoints (any age, excluded from tally) — replayed
  2026-12-14 in Results.

- tool: files_of parser measurement and landed carrier precedents (template -> `['One']`, allocation -> `['git10']`, plain path -> the study path; git23 carrier landed `c60b16d` 2026-12-14T08:44:46Z) — 2026-12-14 — `superleader/files_disjoint.py:79-107,405`; `tests/test_git23_checker_fix_rounds_wave_1214.py:96-120`

In-threshold tally: 10 dated rows (2026-12-10 to 2026-12-14), all inside
60 days as tool/data; proven-math row excluded per house rule.

## CHECK

Brief CHECK (temp-applied STUDY_TEXT on the real path, then removed; the committed diff this round is the carrier test file only): `test -f studies/git10-sweep-to-land-clock-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git10-sweep-to-land-clock-1214.md) -ge 5 && python3 -m pytest -q`. Measured outputs are recorded in the carrier test file's docstring (RESULTS).

Freshness: `python3 tools/study_freshness_check.py studies/git10-sweep-to-land-clock-1214.md --today 2026-12-14` (expect exit 0, no STALE line).

## FILES

- studies/git10-sweep-to-land-clock-1214.md (new — READY-PATCH target; the committed diff this round is the carrier test file tests/test_git10_sweep_to_land_clock_1214.py only)
'''


def _dated_lines(s):
    return [ln for ln in s.splitlines()
            if re.search(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", ln)]


def test_embedded_study_meets_brief_check():
    """Brief CHECK floor: grep -cE date pattern on the study >= 5."""
    assert len(_dated_lines(STUDY_TEXT)) >= 5


def test_study_sections_present():
    for needle in ("## Question", "## Method", "## Results table",
                   "## Ranked recipe", "Limits / unscanned scope",
                   "ASKS:", "BEST:", "DATA:", "PLAN:", "DONE-10/10:"):
        assert needle in STUDY_TEXT, needle


def test_results_table_keys_present():
    for needle in ("682.5", "763", "685", "899", "1274", "2080",
                   "135", "245", "6442.5", "85.7%", "414416d", "f372d0d"):
        assert needle in STUDY_TEXT, needle


def test_ranked_recipe_winner_named():
    assert "| 1 (WINNER) |" in STUDY_TEXT
    assert "**4.7**" in STUDY_TEXT
    assert "READY-PATCH" in STUDY_TEXT
    assert "burst_lander round 1" in STUDY_TEXT


def test_files_of_root_cause_measured():
    """The parser facts that drew the FIX, re-measured on this HEAD."""
    prose = ("## FILES\n- One new file per seat: studies/<seat>-<slug>-1214.md "
             "per allocation above (only changed file for your row).\n")
    assert files_of(prose) == ["One"]
    alloc = "## FILES\n- git10 sweep-to-land-clock: READY->LANDED clock.\n"
    assert files_of(alloc) == ["git10"]
    plain = "## FILES\n- studies/git10-sweep-to-land-clock-1214.md\n"
    assert files_of(plain) == ["studies/git10-sweep-to-land-clock-1214.md"]


def test_derived_arithmetic_recomputed():
    # Wave286 W table (git8-wave286:36-55): source states median 763 s.
    wave286 = [947, 898, 882, 875, 840, 837, 817, 813, 814, 713,
               652, 643, 625, 602, 588, 575, 562, 555, 515, 517]
    assert sum(wave286) == 14270
    assert statistics.mean(wave286) == 713.5
    assert statistics.median(wave286) == 682.5
    # Wave178 pair: round-2 W minus round-1 W; filing->LANDED delta.
    assert 685 - 899 == -214
    assert 3698 - 1618 == 2080
    # Set C filed->commit medians and marker share (git log re-scan).
    marker_legs = [6447, 6378, 6448, 6411, 6409, 6433,
                   6451, 6416, 6438, 6479, 6483, 6479]
    assert statistics.median(marker_legs) == 6442.5
    assert round(12 / 14 * 100, 1) == 85.7
    # Recipe weights: 0.40 attribution, 0.30 measurability, 0.30 cost.
    assert round(5 * 0.4 + 4 * 0.3 + 5 * 0.3, 1) == 4.7
    assert round(4 * 0.4 + 5 * 0.3 + 5 * 0.3, 1) == 4.6
    assert round(4 * 0.4 + 5 * 0.3 + 3 * 0.3, 1) == 4.0
    assert round(1 * 0.4 + 3 * 0.3 + 2 * 0.3, 1) == 1.9


def test_no_leak_literal_in_embedded_study():
    at = chr(64)
    email_re = re.compile(r"[A-Za-z0-9][A-Za-z0-9._%+-]*" + at
                          + r"[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
    assert not email_re.search(STUDY_TEXT)
    assert "apiKey" not in STUDY_TEXT


@pytest.mark.xfail(strict=True, reason="READY-PATCH pin: passes once the lead writes STUDY_TEXT to STUDY_PATH and removes this mark")
def test_landed_study_file_matches_embedded_text():
    assert os.path.isfile(STUDY_PATH), STUDY_PATH
    with open(STUDY_PATH, encoding="utf-8") as fh:
        assert fh.read() == STUDY_TEXT
