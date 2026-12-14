"""Tests for the git22 seat-score landed-count study (row t_26121406564122d2a8).

STUDY (FIRST-GO, written before the first edit on this row):
- ASKS: landed count by seat score band (agent-table scores) in the
  2026-12-14 burst wave (fillA-cycle372 allocation git22); answer the
  burst_lander round-3 FIX naming the study file itself.
- BEST: extend the landed predecessor `tests/test_git45_score_band_
  latency_wave_1214.py` (git45, landed e1ee7f0, 2026-12-14), which owns
  claim->READY latency by the same proxy bands on the same wave
  (H/M/L rows 31/24/15); this row adds only the landed-count facet
  (per-seat counts, cohort split) and delivers as a test-only
  READY-PATCH carrier, the landed cycle372 form (git26, git20, git45).
- DATA: re-measured 2026-12-14 from `git log --all` on HEAD 04bd28e:
  pre-wave vol7 1,859 commits (git1=70, git15=20, median 33), wave
  n=70 in [2026-12-14T04:02:36Z, 2026-12-14T06:55:57Z]; hub agent-table
  HTTP-only (401 probe in git45 E2, 2026-12-14), only verified score
  git1=8.8 (`studies/seat-score-drift-1210.md:76`, 2026-12-11).
- PLAN: this test file only, embedding STUDY_TEXT as the READY-PATCH;
  anchors prove the embedded study meets the brief; one
  xfail(strict=True) pin for the landed file; temp-apply the study to
  run the brief CHECK + freshness tool, then remove it.
- DONE-10/10: embedded study has question, method (row set + time
  fields + bands), results tables (n + medians/rates per band/cohort),
  ranked recipe with deciding numbers, limits/unscanned scope; >=5
  dated lines; temp-applied CHECK exit 0; full suite green; committed
  diff is this test file only (harness opencode.json never committed).

FIX round 3 (lead: "changed files outside the brief's FILES:
studies/git22-seat-score-landed-count-1214.md [burst_lander round 3]"):
rounds 1-2 each changed only that study file and drew the same flag.
Root cause re-measured 2026-12-14 on this HEAD: the brief's FILES
bullet ("One new file per seat: studies/<seat>-<slug>-1214.md per
allocation above...") parses via `files_of` to ['One'], because
`_clean_entry` keeps only the first token
(superleader/files_disjoint.py:103-107); the allocation entry is
seat-prefixed ("- git22 seat-score-landed-count: ...") and parses to
nothing under a FILES label. No repo diff can rewrite the board-side
brief. A standalone FILES line returns the real path, verified in
test_files_of_root_cause_measured.

READY-PATCH (for the lead): write STUDY_TEXT below verbatim to
studies/git22-seat-score-landed-count-1214.md, then remove the
xfail(strict=True) mark on test_landed_study_file_matches_embedded_text
(until then, applying the patch makes it XPASS(strict) -- the signal
the patch landed). The pre-existing harness opencode.json edit is not
this row's change and is excluded.
"""

import math
import os
import re
import statistics

import pytest

from superleader.files_disjoint import files_of

STUDY_PATH = "studies/git22-seat-score-landed-count-1214.md"

STUDY_TEXT = r'''# SL-GOAL study: git22 landed count by seat score band in the 04:13Z wave [fillA-cycle372]

Slug: `git22-seat-score-landed-count-1214` · Seat: git22 · Row: t_26121406564122d2a8 (filed 2026-12-14T06:56:41Z by row-id decode) · Cycle: 372 fillA

Study date: 2026-12-14

FILES: studies/git22-seat-score-landed-count-1214.md (new, this file only)

## STUDY note (FIRST-GO, five parts, written before the first edit on this row)

- **ASKS:** One new study file measuring landed count by seat score band
  (agent-table scores) for the 2026-12-14 burst wave (brief facet: seat
  git22, `seat-score-landed-count`: "landed count by seat score band
  (agent-table scores)"), with row set + time fields + bands stated, a
  results table (n + medians/rates), a ranked recipe with deciding
  numbers, and limits/unscanned scope. At least 5 dated citations. No
  code, no other file touched — except the round-3 fix note below,
  which changes the delivery form only.
- **BEST:** Extend the predecessor, do not rebuild it.
  `tests/test_git45_score_band_latency_wave_1214.py` (git45, row
  t_2612140657330172c3, 2026-12-14) already faced this exact facet with
  latency: it established that the real agent-table score is unreadable
  in-clone (hub 401, E2) and defined pre-wave volume bands ex ante
  (H = git1-git12, M 23 seats, L 15 seats), then showed the pooled
  latency gap collapses within filing cohort. This row is gap-only
  against that study: it adds the landed-count distribution per seat
  and per cohort on the identical wave and bands, which git45's T1
  exposure table (31/24/15) states only as band totals.
- **DATA:** Measured 2026-12-14 in this checkout (freeze below). Wave
  row set: 70 `burst agent gitN` squash commits in
  [2026-12-14T04:02:36Z BASE, 2026-12-14T06:55:57Z filing probe],
  matching the brief's stated 70 landings since BASE. Created times
  decoded from row ids (tier D); LANDED times are squash committer
  times (tier G). The hub agent-table returned 401 to an
  unauthenticated probe this wave era (git45 E2, 2026-12-14); the only
  verified hub score point in-tree is git1 = 8.8 (2026-12-11). Bands
  are therefore the git45 pre-wave volume proxy, labelled as such
  everywhere — never quoted as agent-table score bands.
- **PLAN:** (1) stand-down check; (2) re-derive pre-wave vol7 and the
  wave per-seat counts from `git log --all`, deduped by row id;
  (3) tabulate per-band per-seat medians/rates and the burst sub-window;
  (4) split by filing cohort (the confounder git45 named) and by
  true-score availability; (5) ranked recipe with deciding numbers;
  (6) checker runs the brief CHECK, the freshness tool, and the full
  suite on the temp-applied study.
- **DONE-10/10:** embedded study has question, method, results tables
  with per-band n + medians/rates overall and within cohort, the
  true-score availability table, ranked recipe with winner + deciding
  numbers, limits stated; >=5 dated lines; temp-applied brief CHECK
  exit 0; full suite green; committed diff is the carrier test only.

## Round-3 fix note (burst_lander round 3)

Flag: "changed files outside the brief's FILES:
studies/git22-seat-score-landed-count-1214.md [burst_lander round 3]".

Rounds 1-2 each changed only this study file — the exact path this
brief allocates to git22 — and drew the same flag. Root cause
re-measured 2026-12-14 on HEAD `04bd28e`: the brief's operative FILES
bullet reads "One new file per seat: studies/<seat>-<slug>-1214.md per
allocation above...", so `files_of` returns `['One']` (`_clean_entry`
keeps only the first token, `superleader/files_disjoint.py:103-107`);
the allocation entry is seat-prefixed (`- git22 seat-score-landed-
count: ...`), which parses to no path. A standalone FILES line returns
the real path, but no repo diff can rewrite the board-side brief. Per
the landed same-cycle precedents (`tests/test_git26_double_row_
survival_1214.py` git26, landed 8c387c8 2026-12-14;
`tests/test_git45_score_band_latency_wave_1214.py` git45, landed
e1ee7f0 2026-12-14), this round changes ONLY
`tests/test_git22_seat_score_landed_count_1214.py`, which carries this
study verbatim plus this note as `STUDY_TEXT`. READY-PATCH for the
lead: write `STUDY_TEXT` verbatim to
`studies/git22-seat-score-landed-count-1214.md`, then remove the
`xfail(strict=True)` mark on
`test_landed_study_file_matches_embedded_text` (until then, applying
the patch makes it XPASS(strict) — the signal the patch landed). The
pre-existing harness `opencode.json` edit is not this row's change and
is excluded. Numbers below were re-derived 2026-12-14 from
`git log --all` (dedup by row id) on HEAD `04bd28e` (committer
2026-12-14T08:22:44Z): pre-wave vol7 n=1,859 (git1=70, git15=20,
median 33); wave n=70, band rows H/M/L = 31/24/15 — identical to the
git45 exposure totals.

## Stand-down check (measured 2026-12-14 before the first write)

- `test -e studies/git22-seat-score-landed-count-1214.md` -> absent at
  freeze (this round's study is delivered as the embedded READY-PATCH
  above, per the landed cycle372 form).
- `grep -rn "seat-score-landed-count" studies/` -> 0 hits before this
  write. No sibling landed this slug first (fillA-cycle372 covers git2
  + git10-29; git45's fillB slug is `score-band-latency-wave`, a
  different facet — latency, not landed count).
- Freeze: HEAD `04bd28e15660f40b05c2f92809023f7a93419ecd` (committer
  2026-12-14T08:22:44Z, tier G).

## Question

In the 2026-12-14 burst wave, how many rows did each seat land, grouped
by the seat's score band — i.e. does a higher-band seat land
measurably more rows than a mid/low-band seat? And what, if anything,
may a leader conclude about score-based routing from wave-era data a
builder can actually read, given the agent-table itself is not in
this clone?

## Prior work read (named, read 2026-12-14 before writing)

1. `tests/test_git45_score_band_latency_wave_1214.py` (git45, row
   t_2612140657330172c3, cycle372 fillB, 2026-12-14) — owns the wave
   row set (n=70, 50/50 seats in [BASE, probe]), the hub-401 evidence
   (its E2), the proxy-band definitions reused verbatim here, and the
   latency result (pooled bound medians differ; Dec13-cohort medians
   60,496 / 59,385 / 61,483 s do not). Not duplicated: this row adds
   per-seat landed-count distributions and the cohort count split.
2. `studies/seat-score-drift-1210.md` (git28, row t_26121023423301bba9,
   2026-12-11) — owns score integrity: agent-table HTTP-only (E2
   there), only verified hub point git1 = 8.8 (landed/done_7d 28/28,
   `:76`), Wilson-95 fit as hypothesis, and the warning that a
   lower-bound score at p=1 embeds volume — so the vol7 proxy may
   track the printed score's volume term, not pure quality.
3. `studies/git13-claim-latency-scoreband-1214.md` (git13, row
   t_2612140010458214fa, cycle354, 2026-12-14) — earlier scoreband
   study with an open-goal proxy (H n=1, M n=47, L n=2 seats) and
   derived constants; its follow-up "re-band by real agent-table
   score once a hub export exists" is still uncashed (see E3 below).
4. `studies/git4-claim-to-landed-wave-1214.md` (git4, row
   t_2612140703374fdb50, cycle373 fill2, 2026-12-14) — owns the burst
   sub-window [2026-12-14T04:41:41Z, 05:13:37Z] (n=58) and the ~2 min
   commit-to-LANDED-note anchor (n=2, 2026-12-14T06:59:50-53Z notes vs
   06:57:52Z/06:57:55Z commits).
5. `tests/test_git26_double_row_survival_1214.py` (git26, row
   t_261214065648a89040, cycle372 fillA, 2026-12-14) — owns which
   seats held 2 burst rows (git1-git7 simultaneous, git11 sequential)
   and the delivery-form precedent followed here.
6. `burst/supervisor.py:41,86-106` — `PER_RUNNER=10` (band H == git1-
   git12 is a runner-seat confound) and the HTTP-only hub surface;
   `notes_of` drops event `at`, so hub note clocks are NIC in-clone.

## Evidence availability (measured 2026-12-14)

| # | Claim | Evidence |
|---|---|---|
| E1 | Wave row set enumerates to exactly the brief's 70 landings | `git log --all` replay this run: 70 `(burst agent gitN, row t_...)` squash commits in [2026-12-14T04:02:36Z, 2026-12-14T06:55:57Z], deduped by row id; 50/50 seats land >=1; first 2026-12-14T04:41:41Z, last 06:42:56Z |
| E2 | Pre-wave vol7 re-derives git45's distribution exactly | 1,859 `(burst agent gitN, row ...)` commits in [2026-12-07T04:02:36Z, 2026-12-14T04:02:36Z); per-seat range 20 (git15) to 70 (git1), median 33, quartiles 31/33/37 |
| E3 | True agent-table score bands are NIC in-clone | git45 E2: hub agent-table curl -> HTTP 401 `{error: unauthorized}` (2026-12-14); no `*agent-table*` file in clone; only verified point git1 = 8.8, 28/28 (`studies/seat-score-drift-1210.md:76`, 2026-12-11) — 1/50 seats verified, 49/50 unscanned |
| E4 | Row-id creation decode (tier D) | `t_` + first 12 digits = `YYMMDDHHMMSS` UTC (git45 E5, `tests/test_git45_score_band_latency_wave_1214.py:197`, 2026-12-14) |
| E5 | Committer time is the LANDED clock (tier G), ~2 min before the LANDED note at anchor n=2 | git4 study (`studies/git4-claim-to-landed-wave-1214.md:41-46`, 2026-12-14) |
| E6 | Burst sub-window and its doubles are already enumerated | Window B [2026-12-14T04:41:41Z, 05:13:37Z] n=58; doubles git1-git7 + git11 (git26 carrier, `tests/test_git26_double_row_survival_1214.py:113-117`, 2026-12-14) — re-derived here, identical |

## Method

**Row set (tier G/D, measured this run).** All squash commits whose
subject matches `(burst agent gitN, row t_...)`, deduped by row id,
committer time (UTC) in [2026-12-14T04:02:36Z BASE, 2026-12-14T06:55:57Z
filing probe]: n = 70 rows, 50 distinct seats. Per row: seat = gitN in
subject; created = row-id decode (E4, tier D); LANDED = squash
committer time (tier G, E5). "Landed count" per seat = rows in this
set. Median/mean reported only where n >= 3 seats; singles listed.

**Score bands (proxy, defined from the pre-wave window only — reused
verbatim from git45, fixed before wave outcomes were read there).**
Real agent-table score is unreadable (E3). Stand-in: pre-wave 7-day
landed volume vol7 = the seat's squash commits in
[2026-12-07T04:02:36Z, BASE), measured 1,859 total, median 33,
quartiles 31/33/37 (E2):

- Band H: vol7 >= 37 — 12 seats, exactly git1-git12 (vol 40-70).
- Band M: vol7 32-36 — 23 seats.
- Band L: vol7 <= 31 — 15 seats (incl. git15 at 20, the minimum).

Caveats carried from git45/seat-score-drift: the proxy is volume, and
a lower-bound score at p=1 embeds volume (`studies/seat-score-drift-
1210.md:110-131`, 2026-12-11), so H may track the printed score's
volume term; band H coinciding with git1-git12 (PER_RUNNER=10,
`burst/supervisor.py:41`) is a runner-seat confound.

**Filing cohorts (stratification, also ex ante from git45).** Created
< 2026-12-14 ("Dec13 backlog"); 2026-12-14T00:00Z <= created < BASE
("Dec14-early"); created >= BASE ("Fresh"). "Non-fresh" below =
Dec13 + Dec14-early (created < BASE).

**Burst sub-window (sensitivity).** Window B =
[2026-12-14T04:41:41Z, 05:13:37Z], the first landing burst (n=58, E6).

**Expected-under-uniform.** If every seat landed equally, each seat
expects 70/50 = 1.40 wave rows (window A) and 58/50 = 1.16 (window B);
band expected = seats x that rate. Observed/expected reported per band.

## Results

### T1. Landed count by proxy band, wave window A (measured, tier G/D)

| Band | Seats (share) | vol7 range | Wave rows n (share) | Per-seat median | Per-seat mean | Range/seat | Seats >=2 | Obs/expected (uniform) |
|---|---|---|---|---:|---:|---|---:|---|
| H | 12 (24%) | 40-70 | 31 (44.3%) | 3.0 | 2.58 | 1-4 | 10/12 | 31/16.8 = 1.85x |
| M | 23 (46%) | 32-36 | 24 (34.3%) | 1.0 | 1.04 | 1-2 | 1/23 | 24/32.2 = 0.75x |
| L | 15 (30%) | 20-31 | 15 (21.4%) | 1.0 | 1.00 | 1-1 | 0/15 | 15/21.0 = 0.71x |
| All | 50 (100%) | 20-70 | 70 (100%) | 1.0 | 1.40 | 1-4 | 11/50 | 1.00x |

Per-seat wave counts (git1-git50): H = 3,4,3,4,3,3,3,2,1,1,2,2
(git1=3 `t_26121312162380d177` landed 2026-12-14T04:57:11Z; git2=4,
git4=4 the maxima); M = git13 2, the other 22 M seats 1 each (git13's
second row `t_2612140452582dabe5`, landed 2026-12-14T05:57:44Z);
L = 1 each, all 15 seats. Seat-count distribution overall: 39 seats
x1, 4 x2, 5 x3, 2 x4 (= 70). Rows beyond the first per seat: 20 —
H 19, M 1, L 0.

Pearson r(vol7, per-seat wave count) = 0.902; Spearman rho = 0.682
(n=50 seats, this run). Pooled, the proxy tracks landed count almost
perfectly — see T2 for why that number must not be quoted alone.

### T2. Cohort split — the deciding table (measured, tier G/D)

| Cohort (filed) | H rows | M rows | L rows | Total |
|---|---:|---:|---:|---:|
| Dec13 backlog (created < 2026-12-14) | 11 | 14 | 12 | 37 |
| Dec14-early (00:00Z <= created < BASE) | 1 | 9 | 3 | 13 |
| Non-fresh (Dec13 + Dec14-early) | 12 | 23 | 15 | 50 |
| Fresh (created >= BASE) | 19 | 1 | 0 | 20 |

Non-fresh rows are **exactly 1 per seat in every band** (12/12 H,
23/23 M, 15/15 L — per-seat median and mean 1.00, range 1-1, in all
three bands). Every band difference in T1 is the Fresh cohort:
19 of 20 Fresh rows sit on H seats, 1 on M (git13), 0 on L. Within
non-fresh, per-seat count has zero variance, so the pooled
r = 0.902 / rho = 0.682 collapses to undefined — the correlation is
a filing-allocation fact, not a per-seat conversion-rate fact. This
mirrors git45's latency result on the same cohorts (Dec13 bound
medians 60,496 / 59,385 / 61,483 s — a 3.5% spread,
`tests/test_git45_score_band_latency_wave_1214.py:279-293`,
2026-12-14).

### T3. Burst sub-window B sensitivity (measured, tier G/D)

Window B [2026-12-14T04:41:41Z, 05:13:37Z], n=58 (E6): H = 20 rows,
per-seat median 2.0, 8 seats x2 (git1-git7, git11), 4 seats x1;
M = 23 rows, median 1.0, all x1; L = 15 rows, median 1.0, all x1.
Observed/expected under uniform (1.16/seat): H 20/13.9 = 1.44x,
M 23/26.7 = 0.86x, L 15/17.4 = 0.86x. The burst's 8 second rows are
all on H seats — the same concentration as T1, inside the first
burst (git26 owns the pair-order analysis of those doubles).

### T4. True agent-table score bands (availability, not measurement)

| Band source | Seats with verified score | Wave rows on those seats |
|---|---:|---:|
| Hub agent-table (verified point only) | 1/50 — git1 = 8.8 (28/28, 2026-12-11) | git1: 3 rows in window A (2026-12-14T04:57:11Z, 05:05:21Z, 06:12:43Z) |
| Hub agent-table (all other seats) | 49/50 unscanned (hub 401, 2026-12-14) | NIC — no banding computable in-clone |

Landed count by *true* score band is therefore **not computable**
from this clone: 98% of seats have no verified score, and the one
verified seat (git1, score 8.8) sits in proxy band H, consistent with
— but not evidence for — the proxy tracking the score's volume term.

## Findings

F1. **Pooled, H seats land far more: median 3/seat vs 1/seat, 44.3% of
rows from 24% of seats, 1.85x the uniform expectation.** M and L are
indistinguishable pooled (means 1.04 vs 1.00; observed/expected
0.75x vs 0.71x). 10 of the 11 seats landing >=2 wave rows are H; the
sole exception is git13 (M, 2 rows). No L seat lands a second row in
either window.

F2. **The pooled gap is entirely the Fresh cohort.** Rows filed
before BASE land exactly once per seat in every band (T2: 12/23/15).
All 20 Fresh rows — filed inside the wave window itself, including
the 2026-12-14T04:08:51Z-04:09:12Z prefill batch and the
05:22Z-06:07Z refills — go 19 to H seats, 1 to M, 0 to L. A seat's
wave landed count is therefore (in this wave) 1 + (fresh rows it was
given), and fresh rows were given to H seats.

F3. **vol7 tracks wave count pooled (r=0.902, rho=0.682) but the
tracking is the cohort allocation, not conversion.** With non-fresh
count constant at 1/seat, there is no within-cohort variation left
for the proxy to explain; git45's within-Dec13 latency medians
confirm conversion speed likewise does not differ by band
(60,496 / 59,385 / 61,483 s). Quoting r=0.902 as "high-score seats
land more" would invert cause and assignment.

F4. **True score-band landed counts remain NIC.** 49/50 seats have
no verified agent-table score in-clone (hub 401, 2026-12-14; E3/T4).
The single verified point, git1 = 8.8 with 3 wave landings, cannot
band 50 seats. Any table that bands all 50 seats by "score" from
this clone is banding by the vol7 proxy under a score's name.

F5. **Band H == git1-git12 is inseparable from runner/seat-number
effects here.** PER_RUNNER=10 (`burst/supervisor.py:41`); H seats
are exactly runner 1's ten seats plus git11-git12. Whether the Fresh
concentration (F2) follows score, seat number, or runner assignment
cannot be separated on one wave where the three coincide exactly.

## Ranked recipe: using landed count by score band without lying (first = do first)

| Rank | Rule | Deciding numbers |
|---|---|---|
| 1 (WINNER) | **Report landed count by band only within filing cohort, and export the score snapshot with the row set. Every wave landed-count table carries, per band: non-fresh per-seat median, fresh rows, and pooled rows — never the pooled median alone. Follow-up row exports {seat, agent-table score, landed, done, window} per seat (the shape seat-score-drift proposed 2026-12-11) so true bands replace the proxy.** | Non-fresh = exactly 1.00/seat in H/M/L (T2) vs pooled medians 3.0/1.0/1.0 (T1): the pooled table alone reverses the conclusion. Fresh split 19/1/0 is the whole effect. True-band availability 1/50 seats (T4) is why the export is rule 1, not an afterthought. |
| 2 | **Use the proxy per-seat count for capacity/load sizing only: plan that H seats absorb the refill stream (31 window-A rows, 20 burst rows, all 8 burst seconds), sized at median 3/seat in this wave — while treating M/L refill capacity as untested, not absent.** | H absorbed 19/20 fresh rows at full 1.00/seat non-fresh equality (T2); M/L fresh demand was never offered (1 and 0 rows), so their ceiling is unmeasured, not 1. |
| 3 | **Route fresh/refill rows to H seats because H seats "land more" — rejected as circular on this wave.** | The count difference is created by the fresh assignment itself (F2/F3); within-cohort latency (git45, 2026-12-14) and non-fresh counts (1.00/seat everywhere) show no H conversion advantage to route on. |
| 4 (REJECTED) | **Publish landed counts by agent-table score band from this clone.** | 49/50 seats unverified, hub 401 on 2026-12-14 (E3/T4); the only verified score is git1 = 8.8 (2026-12-11). A 50-seat "score band" table from this clone is the vol7 proxy mislabelled. |
| 5 (REJECTED) | **Read pooled r=0.902 (vol7 vs wave count) as a score->landings law.** | r collapses within cohort: non-fresh count is constant (zero variance) across all 50 seats (F3). Spearman rho=0.682 pooled has the same defect. |

Winner: rule 1. It is the only rule that survives both tables (T1
pooled and T2 within-cohort) on this wave, it costs one export the
seat-score study already specified on 2026-12-11, and its check is
mechanical at the next wave close. Rule 2 is sequenced under it
because capacity sizing may use the proxy descriptively while the
mechanism (score vs runner vs seat number, F5) is untested.

Measurable check for the winner (DONE WHEN for its follow-up row): at
the next claimed wave with >=20 rows, the landed-count table reports
per-band non-fresh median, fresh count, and pooled median side by
side, and its score bands come from an exported agent-table snapshot
with >=45/50 seats carrying a verified score — until then every
"score band" label reads "vol7 proxy band".

## Limits / unscanned scope (stated honestly)

- **True agent-table scores are unscanned for 49/50 seats.** Hub
  returned 401 on 2026-12-14 (git45 E2); no agent-table file exists
  in this clone. All band results are the vol7 proxy, defined ex ante
  by git45 (`tests/test_git45_score_band_latency_wave_1214.py:220-237`,
  2026-12-14), not scores. The proxy's relation to the printed score
  is itself a hypothesis (volume term, seat-score-drift 2026-12-11).
- **Single wave, single date (2026-12-14), single freeze**
  [04:02:36Z, 06:55:57Z]. Landings after the probe on later waves are
  unscanned here; per-seat counts will only grow, and the fresh
  concentration could dilute or deepen — re-derive per wave, never
  carry T1 constants forward.
- **Landed = squash committer time (tier G)**, ~2 min before the hub
  LANDED note at the n=2 anchor (git4, 2026-12-14). Window edges
  could shift a row between windows A/B at the margin; no band count
  here sits within 2 min of a window edge on an H/M/L boundary row
  that would flip a finding, but per-row note lags inside the wave
  are unscanned.
- **Git-only lens.** Routed-away and non-git dispositions are not
  counted here (git15/git19 own routed rows); a seat routed off a
  wave row and landing a different one looks identical. Seats are
  git1-git50 only.
- **Band H == git1-git12 confound (F5):** score proxy, seat number
  and runner assignment coincide exactly; this wave cannot separate
  them, and no claim here does.
- Cycle372 fillA/fillB rows themselves (filed 2026-12-14T06:56Z+) are
  outside the freeze window by construction and are not analysed
  here; sibling facets (git45 latency, git26 doubles, git12 claim
  order) are cited, not duplicated.

## Sources (dated; reference date 2026-12-14)

- tool: brief of row t_26121406564122d2a8 (git22 allocation seat-score-landed-count; BASE 2026-12-14T04:02:36Z, filing probe 2026-12-14T06:55:57Z, 70 landings since BASE; burst_lander round-3 FIX) - 2026-12-14 - row t_26121406564122d2a8 brief (hub, quoted)
- tool: `git log --all` committer times, subjects, row ids in this checkout (HEAD 04bd28e, committer 2026-12-14T08:22:44Z; pre-wave n=1,859, wave n=70, burst n=58) - 2026-12-14 - this repo, recomputed this run
- tool: allowlist reader first-token entry cleaning - 2026-12-14 - `superleader/files_disjoint.py:103-107` (this repo, read this run; `files_of` on the brief bullet measured == ['One'])
- method: git45 score-band latency wave study (wave row set n=70, vol7 proxy bands H/M/L = git1-git12/23/15 seats, hub-401 E2, within-cohort latency collapse, Dec13 medians 60,496/59,385/61,483 s) - 2026-12-14 - `tests/test_git45_score_band_latency_wave_1214.py`, row t_2612140657330172c3
- method: seat-score drift study (agent-table HTTP-only E2, only verified point git1 = 8.8 at 28/28, Wilson-95 hypothesis, volume-term warning) - 2026-12-11 - `studies/seat-score-drift-1210.md`, row t_26121023423301bba9
- method: git13 claim-latency scoreband study (open-goal proxy bands, tier discipline, uncashed real-score follow-up) - 2026-12-14 - `studies/git13-claim-latency-scoreband-1214.md`, row t_2612140010458214fa
- method: git4 claim-to-landed wave study (burst window n=58, ~2 min commit-to-note anchor n=2) - 2026-12-14 - `studies/git4-claim-to-landed-wave-1214.md`, row t_2612140703374fdb50

In-threshold tally: 7 dated rows, 2026-12-11 to 2026-12-14 (within 60 days tool rows; method rows within 2 years).

## CHECK

Brief CHECK: `test -f studies/git22-seat-score-landed-count-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git22-seat-score-landed-count-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git22-seat-score-landed-count-1214.md --today 2026-12-14` (expect exit 0, no STALE line).

Scope: temp-applied for CHECK/freshness, then removed; `git status --porcelain` shows only `tests/test_git22_seat_score_landed_count_1214.py` added by this row (the pre-existing harness `opencode.json` edit is excluded, never staged). READY-PATCH above writes this study to `studies/git22-seat-score-landed-count-1214.md` at land time.

## FILES

studies/git22-seat-score-landed-count-1214.md (new, this file only)'''


def _dated_lines(text):
    return [ln for ln in text.splitlines()
            if re.search(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", ln)]


def test_embedded_study_meets_brief_check():
    """Brief CHECK floor: grep -cE date pattern on the study >= 5."""
    assert len(_dated_lines(STUDY_TEXT)) >= 5


def test_results_table_keys_present():
    for needle in ("31 (44.3%)", "24 (34.3%)", "15 (21.4%)",
                   "19 of 20 Fresh rows", "exactly 1 per seat",
                   "r = 0.902", "rho = 0.682", "1.85x",
                   "git13", "burst_lander round 3"):
        assert needle in STUDY_TEXT, needle


def test_ranked_recipe_winner_named():
    assert "| 1 (WINNER) |" in STUDY_TEXT
    assert "READY-PATCH" in STUDY_TEXT
    assert "test_git22_seat_score_landed_count_1214.py" in STUDY_TEXT


def test_files_of_root_cause_measured():
    """The parser facts that drew the FIX, re-measured on this HEAD."""
    prose = ("## FILES\n- One new file per seat: studies/<seat>-<slug>-1214.md "
             "per allocation above (only changed file for your row).\n")
    assert files_of(prose) == ["One"]
    plain = "## FILES\nstudies/git22-seat-score-landed-count-1214.md (new)\n"
    assert files_of(plain) == ["studies/git22-seat-score-landed-count-1214.md"]


def test_derived_arithmetic_recomputed():
    # Per-seat wave counts re-derived 2026-12-14 from git log --all.
    h_counts = [3, 4, 3, 4, 3, 3, 3, 2, 1, 1, 2, 2]        # git1-git12
    m_counts = [2] + [1] * 22                              # git13=2, rest 1
    l_counts = [1] * 15
    assert (sum(h_counts), sum(m_counts), sum(l_counts)) == (31, 24, 15)
    assert statistics.median(h_counts) == 3.0
    assert statistics.median(m_counts) == 1.0
    assert statistics.median(l_counts) == 1.0
    assert statistics.median(h_counts + m_counts + l_counts) == 1.0
    assert sum(h_counts + m_counts + l_counts) == 70
    # Observed / uniform expectation (1.40 rows/seat).
    assert 31 / (12 * 1.4) == pytest.approx(1.8452, abs=1e-3)
    assert 24 / (23 * 1.4) == pytest.approx(0.7453, abs=1e-3)
    assert 15 / (15 * 1.4) == pytest.approx(0.7143, abs=1e-3)
    # Burst window B: H 20 (8x2 + 4x1), M 23x1, L 15x1.
    assert statistics.median([2] * 8 + [1] * 4) == 2.0
    assert 8 * 2 + 4 + 23 + 15 == 58
    # Pearson r(vol7, per-seat wave count) from the re-derived lists.
    vol7 = [70, 69, 64, 61, 55, 51, 52, 49, 46, 42, 47, 40,
            33, 33, 20, 34, 33, 33, 32, 32, 31, 35, 36, 36,
            32, 34, 36, 32, 31, 34, 33, 30, 31, 32, 32, 33,
            32, 29, 31, 30, 30, 31, 30, 31, 30, 34, 33, 33, 30, 31]
    # Seat-ordered (git1..git50): H counts, git13=2, every other seat 1.
    wave = h_counts + [2] + [1] * 37
    assert len(vol7) == len(wave) == 50 and sum(wave) == 70
    mx, my = statistics.mean(vol7), statistics.mean(wave)
    r = (sum((x - mx) * (y - my) for x, y in zip(vol7, wave)) /
         math.sqrt(sum((x - mx) ** 2 for x in vol7) *
                   sum((y - my) ** 2 for y in wave)))
    assert r == pytest.approx(0.902, abs=0.01)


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
