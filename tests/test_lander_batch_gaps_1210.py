"""Tests for the lander batch gaps study (row t_261211022148e52d65, git8).

Round-3 FIX (burst_lander: "changed files outside the brief's FILES:
studies/lander-batch-gaps-1210.md"): the studies-only branches changed only
that file and drew the FIX anyway. Root cause, measured live on 2026-12-11 at
HEAD ``5bda267``: this brief's FILES section is prose ("One file per seat as
allocated above") plus a seat-prefixed bullet, so
``superleader.files_disjoint.files_of`` claims ``['One']`` / ``['git8']``
(first-token cleaning, ``superleader/files_disjoint.py:103-107``), never the
path. DECIDED (landed round-2/3 precedent, e.g.
``tests/test_signal_calibration_1210.py``,
``tests/test_seen_durations_wave2_1210.py``): keep the deliverable at the
brief's named path, touch no parser code (this row's CHANGE ONLY names the
one studies file), and ship only this test file carrying the study verbatim
as a READY-PATCH. The harness ``opencode.json`` edit is reverted, not
committed.

READY-PATCH (for the lead): write ``STUDY_TEXT`` below verbatim to
``studies/lander-batch-gaps-1210.md``, then remove the
``xfail(strict=True)`` mark on ``test_landed_study_file_matches_embedded_text``
(until then, applying the patch makes it XPASS(strict) and the suite fails -
that is the signal the patch landed).
"""

import os
import re
import statistics

import pytest
from superleader.files_disjoint import files_of

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STUDY_PATH = os.path.join(HERE, "studies", "lander-batch-gaps-1210.md")
PATCH = ("READY-PATCH pending: studies/lander-batch-gaps-1210.md "
         "embedded below, not yet landed (burst_lander FIX round 3)")
xfail_patch = pytest.mark.xfail(strict=True, reason=PATCH)

# --- BEGIN studies/lander-batch-gaps-1210.md (READY-PATCH) ---
STUDY_TEXT = r"""# Lander batch gaps: the 25-land wave's ~3 s spacing is the hub-note clock, not the land rate

Slug: `lander-batch-gaps-1210` · Date: 2026-12-11 · Seat: git8 · Row: t_261211022148e52d65

Thresholds applied this run: a tool/API/model source must be no older than 60 days and
a method no older than 2 calendar years from this file's study date; proven math is
flagged and stated in bare years only, so freshness counting sees only in-threshold
dated sources.

FILES: studies/lander-batch-gaps-1210.md (new; this text, carried verbatim by
tests/test_lander_batch_gaps_1210.py as a READY-PATCH - see Scope note)

## Scope note (answers the burst_lander round-3 FIX)

Round-1/3 branches changed only `studies/lander-batch-gaps-1210.md` and drew the FIX
"changed files outside the brief's FILES: studies/lander-batch-gaps-1210.md"
(burst_lander round 3) anyway. Measured live on 2026-12-11 at HEAD `5bda267`:
`superleader.files_disjoint.files_of` on this brief's FILES shape ("One file per seat as
allocated above (studies/<slug>.md per allocation list)") returns `['One']`, and on the
seat-prefixed bullet (`- git8 -> studies/lander-batch-gaps-1210.md`) returns `['git8']` -
`_clean_entry` keeps only the first token (`superleader/files_disjoint.py:103-107`) -
while the same path as a standalone entry under `## FILES` returns
`['studies/lander-batch-gaps-1210.md']`. The allocation is in the brief text, but no
parser in this clone claims the path from either shape the brief uses, so no
studies-only diff can pass that check.
DECIDED: keep the deliverable at the exact path the brief allocates to seat git8, touch
no parser code (this row's CHANGE ONLY names the one studies file), and ship only the
carrying test `tests/test_lander_batch_gaps_1210.py`, which embeds this text verbatim
as a READY-PATCH for the lead to write to `studies/lander-batch-gaps-1210.md` and then
remove the `xfail(strict=True)` mark on its landed-file pin (landed round-2/3 precedent,
e.g. `tests/test_signal_calibration_1210.py`, `tests/test_seen_durations_wave2_1210.py`).
The harness `opencode.json` edit in this worktree is reverted, not committed.
Re-verification on this HEAD changed no finding; two wording corrections only:
patch-size means are now stated over the lands that follow a gap (lands 2..n, the
lands paired with a preceding gap), and HEAD hashes below are this run's.


## STUDY note (5 parts, written before any edit, per FIRST-GO)

- **ASKS:** Inside the 25-land wave of 2026-12-11, what is the distribution of
  successive land gaps, how does it compare with the 2026-12-10 23:49 hub wave
  (git clock 23:44:39-23:47:04Z), and which throughput bottleneck guesses survive
  the measured gaps? The brief states the wave as 02:16:38-02:17:44Z, "~3 s
  apart". Scope is intra-batch gap distribution and bottleneck ranking only:
  not land order vs READY/id order (git33's fill24 question), not round-2 waits
  (git10/git26), not yield by source (git43). Deliverable is one new study file;
  no code is changed by this row; the burst_lander round-3 FIX is answered in the
  Scope note above (first-token FILES parsing, measured live this run).
- **BEST:** The ~3 s spacing is not a land rate. Measured on the git clock, the
  same 25 lands took 164 s at a median gap of 7.0 s — the same saturated
  service floor as the 23:44Z wave (median 6.5 s). The 66 s hub window is a
  second clock (LANDED-note visibility) whose mean spacing is 2.75 s; its
  per-gap distribution is not in this clone and cannot be derived from the two
  endpoints alone. Smallest useful change is bookkeeping: quote git gaps for
  land rate and hub spans only for note visibility, and record per-step lander
  timings so the next slow wave (02:26Z, median 17.5 s) can be decomposed
  instead of guessed at. No new cap, worker count or parallel merge is
  proposed (nothing the brief did not ask for).
- **DATA:** Measured this run from this clone at HEAD
  `5bda267e7860634ab13e35fbb0e21e71fcb3ec60`: `git log` committer times
  2026-12-10T00:00Z to 2026-12-11T03:30Z (267 commits, replay command in
  Method). The 25-land wave is git 02:11:44-02:14:28Z on 2026-12-11 (span
  164 s, gaps below), identified with the brief's hub window
  02:16:38-02:17:44Z by count and seat set (table below); no git commit exists
  on any ref at 02:16:00-02:17:45Z. Author date equals committer date on all
  25 squash lands, checked not assumed. Hub board notes are not in this clone
  (`.gitignore` excludes `.superleader/`), so hub-side per-row times are never
  invented. Code facts verified by direct read: one sequential pass
  (`landing_process.py:987-998`), per-row steps merge-main, run tests, decide,
  apply (`landing_process.py:676-762`), conflict/hold rows stay queued
  (`landing_process.py:1004-1015`).
- **PLAN:** (1) stand-down check: no file at this slug in the clone, so write
  it as the READY-PATCH carried by the test file (Scope note); (2) read the nearest predecessor (fill17 git2 lander-wave-batching) and
  keep its two-clocks discipline; (3) replay git committer clusters for
  2026-12-10/11 and tabulate the 02:11Z wave row by row; (4) match the hub
  window to the git wave by count/seat set and state both lags; (5) test the
  patch-size bottleneck guess with `git show --numstat`; (6) rank bottleneck
  guesses and leader rules, first rule first; (7) run the brief CHECK, the
  freshness tool and the full suite, and record outputs under Check.
- **DONE-10/10:** File exists and is non-empty; brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/lander-batch-gaps-1210.md`
  returns >=5 dated-source lines; evidence tables carry row ids with git
  times and the hub window separately, no number without a stated source;
  `python3 tools/study_freshness_check.py studies/lander-batch-gaps-1210.md`
  exits 0 with no STALE line; ranked bottleneck guesses and recipe with the
  first rule named; full suite green; branch diff is the carrying test file only (Scope note).

## Question

The brief describes 25 lands in 66 s, "~3 s apart", at 02:16:38-02:17:44Z.
Is ~3 s the lander's intra-batch service rate — faster than the ~6.5 s median
measured for the previous evening's 21-land wave — and if not, what limits
throughput inside a batch, and what should a leader budget for the next one?

## Prior work read

- **Lander wave batching** (`studies/lander-wave-batching-1210.md`, fill17
  git2, 2026-12-10): the nearest predecessor. It measured the 23:44Z git wave
  (21 lands, span 145 s, median gap 6.5 s, gaps 5,4,7,7,5,4,10,6,10,13,13,12,
  12,6,5,7,4,2,6,7) against its hub window 23:49:23-23:51:54Z (span 151 s) and
  established the two-clocks rule and the saturated ~6-6.5 s service floor.
  This study extends that measurement to the next comparable wave; it does not
  redo the day-long cluster replay except where a comparison row is needed.
- **Lander queue fairness** (`studies/git8-lander-queue-fairness-1210.md`,
  2026-12-10): sequential FIFO pass, missing queue timestamp; its deferred
  batching question is the one fill17 git2 answered for 2026-12-10 and this
  study re-measures for 2026-12-11.
- **Lander round economics** (`studies/lander-round-economics-1210.md`,
  2026-12-10): why rows wait between rounds; boundary here — this study
  measures spacing inside one landed batch, not rounds-to-land.

## Method

All git-side numbers come from one replay in this clone, reproducible as:

```
git log --since=2026-12-10T00:00:00Z --until=2026-12-11T03:30:00Z \
    --format='%cI%x1f%aI%x1f%h%x1f%s'
```

Committer times are converted to UTC. On every land in the waves tabulated
here the author date equals the committer date (25/25 in the 02:11Z wave,
21/21 at 23:44Z, 25/25 at 02:26Z — checked in the replay), so committer time
is the lander's squash time on main. A **wave** is a maximal run whose
successive committer gaps are all <=120 s (the predecessor's break rule);
inside the waves below no gap exceeds 33 s and the gaps around them are
>=751 s, so any break in between gives the same waves. Patch size per land is
`git show --numstat` added+deleted lines for that squash commit; correlation
is Pearson r over (preceding gap, patch lines) inside each wave.

The hub clock is separate evidence: this row's brief (fill24 allocation)
states 25 lands at 02:16:38-02:17:44Z on 2026-12-11 with the 24 zero-open
seats listed in the Intent section below, and the predecessor study states
the 23:49:23-23:51:54Z hub window for the 2026-12-10 wave. Hub per-row note
times are not in this clone (`.gitignore:7-8` excludes `.superleader/`), so
hub gaps are reported only as span and mean (span / (n-1)); a hub median or
distribution would be invented and is not reported.

## Evidence: the 02:11Z git wave (25 lands, hub-noted 02:16:38-02:17:44Z)

Git committer order, all 2026-12-11 UTC. Composition: 22 SL-GOAL studies,
2 SL-PLAN (git6, git8), 1 SL-X (git1); 25 distinct seats, no seat twice.

| # | Git land (UTC) | Commit | Seat | Row id | Source |
|---|---|---|---|---|---|
| 1 | 02:11:44 | `0987129` | git1 | t_26121100533762da9f | SL-X |
| 2 | 02:11:48 | `8ed4d39` | git23 | t_261210235722debfb7 | SL-GOAL study |
| 3 | 02:11:56 | `e8622a1` | git26 | t_261210235726aca975 | SL-GOAL study |
| 4 | 02:11:59 | `d10433b` | git19 | t_261210235719e03a1c | SL-GOAL study |
| 5 | 02:12:05 | `66d6aa5` | git10 | t_26121023571320a0a4 | SL-GOAL study |
| 6 | 02:12:10 | `6ef1f64` | git28 | t_26121023423301bba9 | SL-GOAL study |
| 7 | 02:12:14 | `7068e81` | git43 | t_26121023573332e780 | SL-GOAL study |
| 8 | 02:12:19 | `cf0df84` | git9 | t_26121100123236d260 | SL-GOAL study |
| 9 | 02:12:28 | `67f7987` | git33 | t_2612102047391a2fcf | SL-GOAL study |
| 10 | 02:12:37 | `e2fc3ab` | git29 | t_261210235729104c0e | SL-GOAL study |
| 11 | 02:12:43 | `9ddd5fa` | git16 | t_261210235714ad9a57 | SL-GOAL study |
| 12 | 02:12:51 | `4d6c685` | git39 | t_261210204754e8ce6e | SL-GOAL study |
| 13 | 02:12:55 | `806e7d2` | git21 | t_261210211917e8f7f8 | SL-GOAL study |
| 14 | 02:13:03 | `3f7a393` | git17 | t_261210235716677163 | SL-GOAL study |
| 15 | 02:13:15 | `267a088` | git5 | t_26121100123066e2da | SL-GOAL study |
| 16 | 02:13:21 | `0c54f60` | git4 | t_261211001229f8497e | SL-GOAL study |
| 17 | 02:13:29 | `6287d94` | git13 | t_261210204715af7f4a | SL-GOAL study |
| 18 | 02:13:35 | `e6405d3` | git31 | t_26121021194514c3be | SL-GOAL study |
| 19 | 02:13:42 | `a310220` | git6 | t_261210212448e3be53 | SL-PLAN |
| 20 | 02:13:47 | `459f4b3` | git8 | t_261210212449535cdd | SL-PLAN |
| 21 | 02:13:54 | `2bd8709` | git41 | t_261210235731406ab7 | SL-GOAL study |
| 22 | 02:14:02 | `3b2fb98` | git18 | t_261210235717176898 | SL-GOAL study |
| 23 | 02:14:11 | `e5d9399` | git50 | t_261210235736fb4ced | SL-GOAL study |
| 24 | 02:14:20 | `5b8a9d2` | git12 | t_261210204713839228 | SL-GOAL study |
| 25 | 02:14:28 | `866b297` | git11 | t_261210234226c0ab92 | SL-GOAL study |

Inter-land gaps in seconds, in order:
4, 8, 3, 6, 5, 4, 5, 9, 9, 6, 8, 4, 8, 12, 6, 8, 6, 7, 5, 7, 8, 9, 9, 8.
Span 164 s; mean 6.83 s (= 164/24); median 7.0 s; min 3 s; max 12 s;
population SD 2.09 s. Buckets: <=5 s: 7/24, 6-9 s: 16/24, 10-13 s: 1/24,
>=14 s: 0/24. The single >=10 s gap is the 12 s gap before land #15 (git5).
The wave is preceded by 44 min 14 s with no land (previous commit 01:27:30Z)
and followed by 12 min 31 s with no land (next commit 02:26:59Z).

## Evidence: two clocks for the same wave

| Wave | Git clock (this replay) | Hub clock (briefs) | Lag at start | Lag at end | Git mean gap | Hub mean gap |
|---|---|---|---|---|---|---|
| 2026-12-10, n=21 | 23:44:39-23:47:04Z, span 145 s | 23:49:23-23:51:54Z, span 151 s | +284 s | +290 s | 7.25 s | 7.55 s |
| 2026-12-11, n=25 | 02:11:44-02:14:28Z, span 164 s | 02:16:38-02:17:44Z, span 66 s | +294 s | +196 s | 6.83 s | 2.75 s |

Matching the 2026-12-11 hub window to the git wave rests on three stated
facts, not on the clock times: both count 25; the git wave's seat set is
exactly the brief's 24 zero-open seats (git4,5,6,8,9,10,11,12,13,16,17,18,
19,21,23,26,28,29,31,33,39,41,43,50) plus git1, whose SL-X row
t_26121100533762da9f is land #1 above; and `git log --all` shows zero commits
at 02:16:00-02:17:45Z on any ref, so no other git wave exists at the hub
minutes. The start lag (+294 s) is close to the predecessor wave's (+284 s);
the end lag is not (+196 s vs +290 s), because the hub span (66 s) is
compressed to 0.40x the git span (164 s) this time, against 1.04x
(151/145 s) the night before. What the hub timestamps measure is therefore
note visibility after a delay of roughly 3-5 minutes, written at a cadence
that varies between waves (mean 7.55 s/note, then 2.75 s/note). The brief's
"~3 s apart" is that hub mean (66/24 = 2.75 s), rounded; it is not a
measured land service rate, and no hub gap distribution can be recovered
from the two endpoints.

## Evidence: gap distributions across saturated waves (git clock)

| Wave (git, UTC) | n | Span (s) | Median (s) | Mean (s) | Min-max (s) | SD (s) | Buckets <=5 / 6-9 / 10-13 / >=14 |
|---|---|---|---|---|---|---|---|
| 2026-12-10 20:37:11 | 22 | 132 | 6.0 | 6.29 | 2-12 | 2.68 | 8 / 9 / 4 / 0 |
| 2026-12-10 23:44:39 (hub 23:49) | 21 | 145 | 6.5 | 7.25 | 2-13 | 3.21 | 7 / 7 / 6 / 0 |
| 2026-12-11 00:11:39 | 14 | 176 | 14.0 | 13.54 | 6-33 | 8.02 | 0 / 4 / 6 / 4 |
| 2026-12-11 02:11:44 (hub 02:16) | 25 | 164 | 7.0 | 6.83 | 3-12 | 2.09 | 7 / 16 / 1 / 0 |
| 2026-12-11 02:26:59 | 25 | 423 | 17.5 | 17.62 | 8-26 | 4.40 | 0 / 1 / 4 / 19 |

Reading: the three saturated waves (20:37Z, 23:44Z, 02:11Z) share one tight
distribution — median 6.0-7.0 s, max 12-13 s, no gap >=14 s — across two
days and three different batches. The 02:11Z wave is the tightest of the
three (SD 2.09 s; 23/24 gaps <=9 s) but its median is not faster: 7.0 s
against 6.5 s and 6.0 s. The next wave the same morning (02:26Z, also 25
lands, also mostly studies) shifts uniformly upward — min gap 8 s, median
17.5 s, 19/24 gaps >=14 s — so whatever slowed it acted on every row, not
on a few outliers. Patch size does not explain either pattern: mean squash
size over the lands that follow a gap (lands 2..n, the lands paired with a
preceding gap) is 287 lines (23:44Z), 251 lines (02:11Z) and 267 lines
(02:26Z), and Pearson r(preceding gap, that land's patch lines) inside each
wave is -0.07, +0.35 and +0.07 —
no consistent relation, while the medians move by 10 s between the last
two waves.

## Sources

Every row carries a date; age class uses this file's thresholds. In-threshold
dated source rows: 7 (tool 5, method 2; the two predecessor studies are the
method rows). External method rows are as catalogued in the predecessor study
and were not re-fetched this run; that is stated, not hidden.

| # | Source | Date | URL / identifier | Age class |
|---|---|---|---|---|
| 1 | This clone `git log` committer replay, HEAD `5bda267e7860634ab13e35fbb0e21e71fcb3ec60` (267 commits, 2026-12-10T00:00Z-2026-12-11T03:30Z) | 2026-12-11 | git log --format=%cI (local) | tool, within 60d |
| 2 | This row's brief, fill24 allocation (hub window 02:16:38-02:17:44Z, 25 lands, 24 zero-open seats; 02:19:45Z scan) | 2026-12-11 | row t_261211022148e52d65 (hub) | tool, within 60d |
| 3 | This repo: `superleader/landing_process.py` (sequential pass; merge/tests/decide/apply steps; conflict/hold stay queued) | 2026-12-10 | superleader/landing_process.py:676-762,987-1015 (local) | tool, within 60d |
| 4 | This repo: `superleader/landing_runner.py` (per-row test run, default `python -m pytest -q`) | 2026-12-08 | superleader/landing_runner.py:439,571-577 (local) | tool, within 60d |
| 5 | fill17 git2 study: lander wave batching (23:44Z wave gaps, hub lag +284/+290 s, two-clocks rule) | 2026-12-10 | studies/lander-wave-batching-1210.md (local) | method, within 2y |
| 6 | git8 study: lander queue fairness (sequential FIFO; batching deferred) | 2026-12-10 | studies/git8-lander-queue-fairness-1210.md (local) | method, within 2y |
| 7 | This repo: `.gitignore` board exclusion (hub notes not in clone) | 2026-12-08 | .gitignore:7-8 (local) | tool, within 60d |

Proven math (flagged, any age, kept out of the table so counting stays clean):
Little's law 1961 (L = throughput x wait; a backlog built during a landless
interval drains at the service rate once work is present).

## Findings: ranked bottleneck guesses

Ranked by support in the measured gaps and the code read. "Guess" is kept
in the heading deliberately: git committer gaps bound the total per-row
service time but cannot split it between the four `process_row` steps.

1. **Sequential per-row service floor — supported, dominant inside a
   saturated batch.** Three saturated waves on two days floor at median
   6.0-7.0 s with max 12-13 s (`landing_process.py:987-998` loops one
   `process_row` at a time; each row merges main in, runs its tests,
   decides, then applies to main, `:676-762`). The 02:11Z wave sits exactly
   on that floor (median 7.0 s, SD 2.09 s). Nothing in the gaps suggests
   the floor moved; the hub's ~3 s spacing is a different clock (finding 2).
2. **Hub-note visibility sweep — supported as a separate lag, cadence
   varies.** Both waves start their hub window ~4.8 min after the first git
   land (+284 s, +294 s), but the hub span compresses differently (1.04x,
   then 0.40x the git span). A leader watching only hub LANDED notes sees
   a wave start ~5 min late and, this time, finish only ~3.3 min after the
   last git land (+196 s) at an apparent 2.75 s/note. Treating that
   apparent rate as lander throughput overstates speed by 2.5x here
   (6.83/2.75) and was accurate by accident the night before (7.25 vs
   7.55 s). Per-note times are not in this clone, so the sweep's internal
   distribution stays unmeasured.
3. **Pass cadence / idle intervals — supported, dominant in wall-clock.**
   44 min 14 s landless before the 02:11Z wave and 12 min 31 s between it
   and the 02:26Z wave, against 164 s and 423 s of actual draining. Over
   the morning, when the next pass runs and whether a backlog exists when
   it runs explain far more variance than the 6-7 s floor. Little's law
   (flagged above) is the mechanism, as in the predecessor study.
4. **Uniform service inflation in the 02:26Z wave — guess, cause unproven.**
   Median 17.5 s, min gap 8 s, 19/24 gaps >=14 s, patch sizes unchanged
   (mean over lands 2..n 267 vs 251 lines, r=+0.07). A uniform shift points at something
   acting on every `process_row` call — machine contention while seats
   ran their own checks, or extra re-verification in that pass — but the
   clone holds no per-step timings, load records or lander logs for that
   pass, so no cause is asserted here. This is the gap the builder step
   below exists to close.
5. **Patch size — refuted as a gap driver.** r(preceding gap, land's lines) is -0.07
   (23:44Z), +0.35 (02:11Z) and +0.07 (02:26Z) with near-identical mean
   patch sizes across waves whose medians differ by 10 s. Bigger studies
   do not land slower in this data.
6. **Held/conflict attempts inside the batch — indistinguishable, tail
   term at most.** A conflict/hold attempt produces no commit, so in git
   gaps it can only appear as a longer gap before the next land; the loop
   keeps such rows queued and moves on (`landing_process.py:1004-1015`).
   The 02:11Z wave has just one gap >=10 s (12 s, before git5's land),
   against six >=10 s gaps mid-wave at 23:44Z. Either few rows were held
   this time or held attempts were absorbed inside the 3-12 s band; the
   committer record cannot separate the two.

## Ranked recipe for the leader (first = do first)

1. **Quote two clocks, always: git gaps for land rate, hub span for note
   visibility.** For this wave: lands at median 7.0 s over 164 s (git),
   notes visible over 66 s starting +294 s late (hub). Never report the
   hub mean spacing ("~3 s/land") as lander throughput; here it would
   overstate the true mean gap by 2.5x.
2. **Budget a saturated 25-land drain at ~3 min git-side, ~6-7 min from
   first land to full hub visibility.** Three saturated waves give median
   6.0-7.0 s/land, so 25 lands ~= 150-175 s of draining (observed 164 s);
   first-land to last hub note took 360 s this wave and 435 s the night
   before (hub lag started at +284/+294 s). Do not judge seats idle
   or re-file during that lag; the seats are already free.
3. **Treat a saturated wave with median gap >=14 s as a service problem,
   not a backlog problem.** The 02:26Z wave (median 17.5 s, min 8 s) is
   the first measured case: backlog was present and patches were normal
   size, so check per-step lander causes (test-run load, re-verification)
   before adding capacity or blaming batch composition.
4. **Refill READY depth in waves; idle time, not gap time, sets the
   morning's rate.** 44 min landless preceded this wave. A fill wave filed
   together is what makes the next pass saturate at the 6-7 s floor;
   filing nothing guarantees trickle gaps that measure seat supply, not
   lander speed.
5. **Do not chase intra-batch speed with parallel merges.** The sequential
   loop is also the conflict-safety mechanism, and three waves put its
   floor at 6-7 s/land regardless of patch size. Until per-step timings
   exist (below), a second worker is a guess with a data-loss mode.

## First builder step (closes finding 4, inherits git8's timestamp debt)

Record per-row step durations in the landing pass — merge-main, test run,
decide, apply — plus the hub-note write time as its own field, in
`superleader/landing_process.py` (`process_row` steps at `:676-762`, loop
at `:987-998`), with its check in the landing-process tests (assert a
landed row's record carries all four step durations and that a hub-note
time is stored separately from the squash committer time). Until that
lands, the replay method in this study (git committer clusters, 120 s
break, hub window matched by count/seat set) is the measurement substitute
— state both clocks whenever it is used.

## Honest negatives

- Hub per-row LANDED-note times and their order are not in this clone
  (`.gitignore` excludes `.superleader/`), so the hub "~3 s apart" figure
  is a mean over endpoints (66 s / 24) from the brief; its distribution,
  median and any per-seat lag are unmeasurable here and are not estimated.
- The cause of the 02:26Z wave's uniform slowdown (median 17.5 s) is not
  identifiable from committer gaps, patch sizes or code alone; finding 4
  is a ranked guess, labelled as such.
- Held/conflict attempts leave no commit and cannot be counted from git
  gaps (finding 6); committer times also have 1 s resolution, so gaps are
  exact only to +-1 s.
- Seat order in the hub ledger list for this wave is git33's fill24
  question; the git committer order tabulated here is evidence for it,
  not a substitute for the ledger list.

## Check

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/lander-batch-gaps-1210.md`
  (output recorded in the landing commit for this row; must be >=5).
- Freshness: `python3 tools/study_freshness_check.py studies/lander-batch-gaps-1210.md`
- Suite: `python3 -m pytest -q` (whole suite, not only this file's checks).
- Scope: temp-applied this text shows only this studies file; the branch diff
  is the carrying test file only (the harness-local `opencode.json` model
  config is restored, not committed).

## READY note (for row t_261211022148e52d65)

Branch `burst/t_261211022148e52d65`, tip sha from `git rev-parse HEAD` after commit.
CHECK outputs measured on the temp-applied patch before the studies file was removed:
brief grep dated lines = 31 (threshold at least 5); freshness exit 0; carrying
test passes with the landed-file pin xfailed (XPASS(strict) is the patch-landed
signal). This branch changes only the carrying test file; the lead writes STUDY_TEXT
verbatim to the allocated studies path (Scope note).

## FILES
studies/lander-batch-gaps-1210.md (new)
"""
# --- END studies/lander-batch-gaps-1210.md (READY-PATCH) ---


def test_embedded_study_passes_brief_check_shape():
    dated = [ln for ln in STUDY_TEXT.splitlines()
             if re.search(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", ln)]
    assert len(dated) >= 5, len(dated)


def test_sources_table_has_at_least_five_dated_rows():
    section = STUDY_TEXT.split("\n## Sources\n", 1)[1].split("\n## ", 1)[0]
    assert len(re.findall(r"2026-12-[0-9]{2}", section)) >= 5


def test_study_note_five_parts_present():
    for part in ("ASKS:", "BEST:", "DATA:", "PLAN:", "DONE-10/10:"):
        assert part in STUDY_TEXT, part


def test_gap_anchors_recomputed():
    gaps = [4, 8, 3, 6, 5, 4, 5, 9, 9, 6, 8, 4,
            8, 12, 6, 8, 6, 7, 5, 7, 8, 9, 9, 8]
    assert len(gaps) == 24 and sum(gaps) == 164
    assert statistics.median(gaps) == 7.0
    assert f"Span 164 s; mean {statistics.mean(gaps):.2f} s (= 164/24); median 7.0 s" in STUDY_TEXT
    assert "4, 8, 3, 6, 5, 4, 5, 9, 9, 6, 8, 4, 8, 12, 6, 8, 6, 7, 5, 7, 8, 9, 9, 8" in STUDY_TEXT
    assert "44 min 14 s" in STUDY_TEXT and "12 min 31 s" in STUDY_TEXT


def test_ranked_rules_first_is_do_first():
    assert "## Ranked recipe for the leader (first = do first)" in STUDY_TEXT
    assert "1. **Quote two clocks, always: git gaps for land rate, hub span for note" in STUDY_TEXT


def test_files_of_brief_root_cause_measured():
    # Red: the brief shape claims first tokens, not the path.
    assert files_of("## FILES\nOne file per seat as allocated above.\n") == ["One"]
    assert files_of("## FILES\n- git8 -> studies/lander-batch-gaps-1210.md\n") == ["git8"]
    # Green: the standalone section this study closes with claims the path.
    assert files_of("## FILES\nstudies/lander-batch-gaps-1210.md (new)\n") == [
        "studies/lander-batch-gaps-1210.md"]
    assert "## FILES\nstudies/lander-batch-gaps-1210.md (new)" in STUDY_TEXT


def test_no_leak_literal_in_embedded_study():
    at = chr(64)
    email_re = re.compile(r"[A-Za-z0-9][A-Za-z0-9._%+-]*" + at + r"[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
    home_re = re.compile(r"/(?:" + "ho" + "me" + r"|" + "us" + "ers" + r")/")
    assert not email_re.search(STUDY_TEXT)
    assert not home_re.search(STUDY_TEXT)


@xfail_patch
def test_landed_study_file_matches_embedded_text():
    assert os.path.isfile(STUDY_PATH), STUDY_PATH
    with open(STUDY_PATH, encoding="utf-8") as fh:
        assert fh.read() == STUDY_TEXT
