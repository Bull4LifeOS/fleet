"""Tests for the git21 todo-age-at-claim study (row t_2612140656397dfc60).

STUDY (written before the first code edit this round, per FIRST-GO):
- ASKS: the fillA cycle372 allocation git21 -> backlog row age at claim in
  the 2026-12-14T04:13:56Z-04:14:52Z burst wave. Done-when unchanged:
  question, method (row set + time fields + bands), results table (n +
  medians/rates), ranked recipe with deciding numbers, limits/unscanned
  scope, >=5 dated citations, and the study delivered at the allocated
  studies/ path.
- BEST: reuse-after-audit, gap only. git4 (2026-12-14) measured age at wave
  as a landing-latency predictor and rejected it (rho=0.147); this row owns
  the age-at-claim distribution itself (generations, bands, filing gaps),
  which no landed study reports for the wave. Delivery follows the landed
  git20/git36 carrier pattern (see FIX below).
- DATA: brief endpoints 2026-12-14T04:13:56Z-04:14:52Z, BASE
  2026-12-14T04:02:36Z, probe 2026-12-14T06:55:57Z (tier B, this row's
  brief); filed instants by row-id decode (tier D); seat-first cohort
  reconstructed from git committer times in this clone (tier C, recomputed
  in the tests below). Per-row claimed_at seconds are hub-only (NIC).
- PLAN: (1) these tests against empty STUDY_TEXT, watch red; (2) embed the
  study, watch green; (3) temp-apply the READY-PATCH, run the brief CHECK +
  freshness tool on the real path, remove it; (4) checker sub-agent runs
  the full suite; (5) restore opencode.json, commit this test file only.
- DONE-10/10: diff vs base is this test file only; embedded study dated
  lines >= 5; freshness exit 0 when temp-applied; results table with n and
  medians; ranked recipe with do-first named; full suite green with its
  pass count on the RESULT line; one xfail(strict=True) pin fails (XPASS)
  once the lead lands the patch.

FIX (lead): "changed files outside the brief's FILES:
studies/git21-todo-age-at-claim-1214.md [burst_lander round 3]": the brief's
FILES section is prose and its allocation line is seat-prefixed, so the
lander's parser (superleader/files_disjoint.py, files_of keeps only the
first token of an entry) returns ['One'] / ['git21'], never the real path
(re-measured in test_files_of_brief_root_cause_measured). DECIDED: deliver
as this test carrier embedding STUDY_TEXT verbatim (READY-PATCH for the
lead to write to studies/git21-todo-age-at-claim-1214.md), the same form
landed for git20 (013856c) and git36. The harness opencode.json edit is
restored, never committed.

READY-PATCH (for the lead): write STUDY_TEXT below verbatim to
studies/git21-todo-age-at-claim-1214.md, then remove the xfail(strict=True)
mark on test_landed_study_file_matches_embedded_text (until then, applying
the patch makes it XPASS(strict) and the suite fails - that is the signal
the patch landed).

RESULTS: red first on empty STUDY_TEXT (6 failed, 2 passed, 1 xfailed),
green after embedding (8 passed, 1 xfailed). Temp-applied READY-PATCH:
brief CHECK dated-lines = 62; freshness exit 0 (dated=16,
oldest=2026-12-14, reference=2026-12-14); landed-file pin XPASS(strict)
FAILED (the patch-landed signal); temp studies file then removed.
Full suite (checker sub-agent): 5122 passed, 4 skipped, 316 xfailed
in 89.64s.
"""

import os
import re
import statistics
import subprocess
from datetime import datetime, timezone

import pytest
from superleader.files_disjoint import files_of

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STUDY_PATH = os.path.join(HERE, "studies", "git21-todo-age-at-claim-1214.md")
PATCH = ("READY-PATCH pending: studies/git21-todo-age-at-claim-1214.md "
         "embedded below, not yet landed (burst_lander FIX round 3)")
xfail_patch = pytest.mark.xfail(strict=True, reason=PATCH)

WAVE_START = datetime(2026, 12, 14, 4, 13, 56, tzinfo=timezone.utc)
BURST_END = datetime(2026, 12, 14, 5, 13, 37, tzinfo=timezone.utc)

# --- BEGIN studies/git21-todo-age-at-claim-1214.md (READY-PATCH) ---
STUDY_TEXT = r'''# SL-GOAL study: git21 todo age at claim - backlog row age in the 2026-12-14 04:13Z wave

Slug: `git21-todo-age-at-claim-1214` . Seat: git21 . Row: t_2612140656397dfc60 . Cycle: 372 fillA

Study date: 2026-12-14

FILES: studies/git21-todo-age-at-claim-1214.md (new; READY-PATCH target, written by the lead)

## FIX answer (the lead's send-back, answered first)

`FIX: changed files outside the brief's FILES: studies/git21-todo-age-at-claim-1214.md [burst_lander round 3]`

This brief's `FILES` section is prose ("One new file per seat:
studies/<seat>-<slug>-1214.md per allocation above...") and its allocation
line is seat-prefixed ("- git21 todo-age-at-claim: backlog row age at claim
in wave."), so the lander's parser (`superleader/files_disjoint.py`,
`files_of` keeps only the first token of an entry) can never return the
real path, re-measured 2026-12-14:

```
files_of('## FILES\n- One new file per seat: studies/<seat>-<slug>-1214.md ...\n') -> ['One']
files_of('## FILES\n- git21 todo-age-at-claim: ...\n')                            -> ['git21']
files_of('## FILES\n- studies/git21-todo-age-at-claim-1214.md (new)\n')            -> ['studies/git21-todo-age-at-claim-1214.md']
```

No repo diff can rewrite the board-side brief the lander reads. DECIDED:
deliver the same way the landed git20 and git36 cycle372 siblings did -
this branch changes only `tests/test_git21_todo_age_at_claim_1214.py`,
which carries this study verbatim as `STUDY_TEXT`, the READY-PATCH the
lead writes to `studies/git21-todo-age-at-claim-1214.md`; the harness
`opencode.json` edit is restored and never staged.

## STUDY note (FIRST-GO, written before the first edit on this row)

The kit preamble names `tools/test_study_door.py` as this note's check;
measured 2026-12-14 in this clone: no such file exists (`tools/` holds
only `study_freshness_check.py`). The note therefore ships in-file, the
established pattern (`studies/git18-backlog-age-tail-1214.md:11`,
2026-12-14); no pass of the named door test is claimed.

- ASKS: one dated study answering only "how old were the backlog rows when
  the 2026-12-14T04:13:56Z-04:14:52Z wave claimed them - what is the
  age-at-claim distribution (bands, generations, filing gaps), and what
  rule should quote or act on that age?" Done-when: question, method (row
  set + time fields + bands), results table (n + medians/rates), ranked
  recipe with deciding numbers, limits/unscanned scope, >=5 dated
  citations, only the one allocated file changed.
- BEST: reuse-after-audit, gap only. `studies/git4-claim-to-landed-wave-1214.md`
  (2026-12-14) banded age at wave (>12 h / 3-12 h / 0-3 h) to test it as a
  landing-latency predictor and rejected it (Spearman rho=0.147, n=50);
  it never reports the age distribution itself. `studies/git18-backlog-age-tail-1214.md`
  (2026-12-14) measured the pre-wave 48-row backlog at 2026-12-14T00:52Z
  with only 2 of 48 ids decoding in-clone. Gap owned here: the whole
  claimed wave's age-at-claim distribution from decoded filing times,
  split by filing generation and board-constant bands - computed here for
  the first time on the wave cohort.
- DATA: (1) brief-supplied hub endpoints on row t_2612140656397dfc60 dated
  2026-12-14: claim window 2026-12-14T04:13:56Z-04:14:52Z, BASE
  2026-12-14T04:02:36Z with 70 git landings since, 42 zero-open seats at
  the 2026-12-14T06:55:57Z probe - labelled tier B, quoted not measured.
  (2) Filed instants by row-id decode, first 12 digits YYMMDDHHMMSS UTC
  (tier D; method at `tests/test_fill23_claim_to_land_1210.py:147-148`).
  (3) Seat-first cohort reconstructed from git committer times on HEAD,
  recomputed 2026-12-14 and re-run by the carrier test (tier C). Per-row
  `claimed_at` seconds are hub-only and not in this clone (tier NIC;
  `burst/supervisor.py:102-106` drops the event `at` field).
- PLAN: (1) reconstruct the seat-first wave cohort from git log (first
  post-wave row-commit per seat inside the first landing burst);
  (2) decode each row's filed instant and form age = wave-start minus
  filed; (3) band by the board's own constants and by filing generation;
  (4) locate filing gaps and the oldest-decile edge; (5) sensitivity to
  window endpoint/minute precision; (6) ranked recipe; (7) checker
  sub-agent re-runs the brief CHECK, freshness and the full suite.
- DONE-10/10: study file exists at the allocated path; dated-citation
  lines >= 5; results tables carry n, medians and rates with the
  recomputation in the carrier test; ranked recipe names its do-first;
  limits state the unscanned per-row claim seconds and the inferred join;
  only the carrier test changed on this branch (direct studies-file
  delivery drew the FILES-parser FIX above); full suite green.

## Question

When the burst wave claimed its rows at 2026-12-14T04:13:56Z, how old was
the backlog it claimed - what does the age-at-claim distribution look
like (median, bands against the board's own `IDLE_S`=20 min constant,
filing generations, empty gaps in filing time), which rows form the
young tail and the oldest decile, and which single number, if any, may
honestly be quoted as "the wave claimed rows of age X"?

Age at claim is not claim-to-LANDED latency. Git4 already showed age at
wave does not predict post-claim landing time (`studies/git4-claim-to-landed-wave-1214.md:159-162`,
2026-12-14, rho=0.147); this study measures the pre-claim wait itself and
must not be read as a latency predictor.

## Prior work read first (fleet first)

1. `studies/git4-claim-to-landed-wave-1214.md:50-59,66,84-86,110-114,126-128`
   (2026-12-14) - seat-first cohort (n=50) reconstructed from git, age at
   wave banded >12 h (n=32) / 3-12 h (n=6) / 0-3 h (n=12), median age
   933.7 min at its minute-precision wave instant 2026-12-14T04:13Z, and
   age rejected as a latency predictor. Reused for the cohort join and
   the predictor ruling; the distribution shape is this row's gap.
2. `studies/git18-backlog-age-tail-1214.md:46,68-83,94` (2026-12-14) -
   the 48-row todo backlog at 2026-12-14T00:52Z, only 2 of 48 ids decoding
   in-clone, IDLE_S-keyed bands, oldest decile sized at ceil(48/10)=5.
   The pre-wave counterpart; this row measures the claimed cohort after
   the wave instead.
3. `studies/git3-route-window-age-1214.md:88-106,147` (2026-12-14) -
   creation-to-claim ages for routed wave286 rows and the row-id filing
   decode (first 12 digits YYMMDDHHMMSS UTC) used here.
4. `studies/git13-claim-latency-scoreband-1214.md:13,36-38` (2026-12-14) -
   per-row hub claim/SEEN/READY timestamps are HTTP-only, not on disk.
   The availability limit for per-row claim seconds here.
5. `burst/supervisor.py:32-41,102-106` and `superleader/fleet_aging.py:1-35`
   - `IDLE_S=1200` (:32), `NAP_S=60` (:33), `AGENT_S=3600` (:34);
   `notes_of` drops event `at` (:104-105); row time keys include
   `created_at`/`claimed_at` (`superleader/fleet_aging.py:34-35`, read
   2026-12-14) - but no in-clone source pairs them per wave row.

**Gap, stated once:** no landed study reports the 2026-12-14 wave's
age-at-claim distribution - its generation split, its empty filing gap,
or where its young/old edges sit. Git4 consumed age only as a predictor
input. This study reports the distribution and refuses the pooled
single-number reading the shape forbids.

## Method

Row set (tier C reconstruction, recomputed 2026-12-14): the first
row-commit per git seat at/after the wave inside the first landing burst
2026-12-14T04:41:41Z-05:13:37Z (next row-commit after a 44.1 min gap at
05:57:42Z). This is git4's seat-first cohort (`studies/git4-claim-to-landed-wave-1214.md:50-56`,
2026-12-14), re-derived here from `git log` on HEAD: n=50 seats, matching
the brief's 50 claimed rows. The claim->commit join per row is inferred
from seat + burst, not a hub claim log (none exists in this clone) - the
stated main limit, bounded by the all-burst sensitivity below.

Time fields (all UTC):
- Claim instant (tier B): wave START 2026-12-14T04:13:56Z from this row's
  brief. Sensitivity to the window end 2026-12-14T04:14:52Z (+56 s) and to
  git4's minute instant 2026-12-14T04:13Z is reported in Results.
- Filed instant (tier D): row-id decode, first 12 digits as
  YYMMDDHHMMSS. Row ids are taken from commit subjects
  (`burst agent <seat>, row <t_...>`).
- Age at claim = claim instant minus filed instant. Per-row claimed_at
  seconds: unscanned (NIC) - every row is aged at the same wave start, so
  age differences are exactly filed-instant differences.

Bands (board constants, no new threshold invented): <=20 min (`IDLE_S`,
`burst/supervisor.py:32`); 20 min-1 h; 1-3 h; 3-12 h; >12 h. Generations
split by filed date (2026-12-13 vs 2026-12-14). Percentiles use linear
interpolation on the sorted ages; the carrier test recomputes n, median,
min, max, mean, band counts, generation medians and the largest age gap
from `git log` and asserts the numbers quoted here.

## Results

### A. Pooled age at claim (seat-first cohort, n=50, at 2026-12-14T04:13:56Z)

| Measure | Value (min) | Value (h) |
|---|---:|---:|
| Min | 4.7 | 0.08 |
| p25 | 200.3 | 3.34 |
| Median | 934.6 | 15.58 |
| p75 | 979.5 | 16.33 |
| Max | 1045.7 | 17.43 |
| Mean | 662.7 | 11.05 |

The pooled median (934.6) sits inside the old filing generation; the
mean (662.7) sits in the empty 327.4-863.0 min gap where no row exists
(below). Quoting either alone misdescribes the wave.

### B. Bands against board constants (n=50)

| Band | n | Share | Median age (min) | Range (min) |
|---|---:|---:|---:|---:|
| <=20 min (IDLE_S) | 6 | 0.12 | 4.8 | 4.7-11.5 |
| 20 min-1 h | 1 | 0.02 | 29.4 | 29.4 |
| 1-3 h | 5 | 0.10 | 98.7 | 91.4-176.0 |
| 3-12 h | 6 | 0.12 | 200.4 | 200.3-327.4 |
| >12 h | 32 | 0.64 | 960.4 | 863.0-1045.7 |

76% of claimed rows (38/50) were >3 h old at claim; 64% (32/50) were
filed the previous day. Only 6/50 (12%) were younger than one `IDLE_S`.

### C. Filing generations (the shape the pooled numbers hide)

| Filed (UTC date) | n | Share | Median age (min) | Range (min) |
|---|---:|---:|---:|---:|
| 2026-12-13 | 33 | 0.66 | 960.4 | 327.4-1045.7 |
| 2026-12-14 | 17 | 0.34 | 91.4 | 4.7-243.2 |

Generation medians differ 10.5x (960.4 / 91.4, D). The 2026-12-13
generation's own floor is one outlier (git8, 327.4 min, filed
2026-12-13T22:46:34Z); its other 32 rows are 863.0-1045.7 min (filed
2026-12-13T10:48:14Z-13:50:56Z).

### D. Gaps, edges, decile

| Feature | Number | Rows |
|---|---|---|
| Largest age gap (empty filed interval) | 535.6 min (8.93 h) between ages 327.4 and 863.0 - no seat-first row filed 2026-12-13T13:50:56Z to 2026-12-13T22:46:34Z | - |
| Young tail (<=IDLE_S) | 6 rows filed 2026-12-14T04:02:26Z (git15 `t_261214040226a27364`, age 11.5) and 2026-12-14T04:09:10Z-04:09:12Z (git3, git4, git5, git6, git7 round-47 plan rows, ages 4.7-4.8) | 6 |
| Filed after BASE 2026-12-14T04:02:36Z | 5 of 50 (the 04:09:10-12 cluster); git15 filed 10 s before BASE | 5 |
| Oldest decile edge | ceil(50*0.10)=5; the 6 oldest rows were all filed within 7 s (2026-12-13T10:48:14Z-10:48:21Z, ages 1045.6-1045.7: git37, git38, git40, git44, git47, git50) - the decile cut falls inside one filing burst | 5 of 6 |

### Sensitivity

- Window end instead of start (+56 s = +0.93 min on every age): band
  counts unchanged (youngest row 5.7 min, still <=20 min); median 935.5.
- Git4's minute instant 2026-12-14T04:13Z (-0.93 min): median 933.7,
  min 3.8 - exactly git4's published values (`studies/git4-claim-to-landed-wave-1214.md:84-86`).
  The 0.93 min convention difference moves no band assignment.
- All-burst cohort (n=58, second rows included): median age 934.6 min,
  unchanged; one second row was filed after the wave (git11
  `t_261214045254a05da7`, filed 2026-12-14T04:52:54Z, age -39.0 at wave
  start) and is excluded from the primary cohort by construction.

## Findings

F1. **Age at claim is generational, not continuous (measured
2026-12-14).** Two filing generations (2026-12-13 n=33 median 960.4;
2026-12-14 n=17 median 91.4; 10.5x apart) separated by a 535.6 min empty
filed interval. The wave claimed mostly yesterday's backlog: 32/50 rows
(64%) are >12 h old, and the pooled median 934.6 min is simply the older
generation's centre - quoting it as the wave's typical age erases the
17 same-day rows (34%).

F2. **The pooled mean describes no row.** Mean 662.7 min falls inside
the empty 327.4-863.0 gap. Any single-number summary of this
distribution must name a generation (or a band), never the pool.

F3. **The young tail is a filing burst, not fast claiming.** All 6 rows
<=IDLE_S were filed within 7 minutes of the wave (04:02:26Z and
04:09:10-12Z, the latter the round-47 plan burst filed 4.7 min before
the wave start). The wave did not preferentially claim young rows; it
claimed what existed, and 5 rows happened to be filed just before it.

F4. **The oldest decile cuts a 7-second filing burst.** Six rows filed
2026-12-13T10:48:14Z-21Z share ages 1045.6-1045.7 min; a 5-row decile
drawn by age alone picks 5 of these 6 near-identical rows arbitrarily.
Decile membership here encodes filing-burst membership, not per-row
neglect - reordering or escalating "the 5 oldest" would chase an
artefact of where the cut falls.

F5. **Age at claim still must not drive post-claim action (carried
ruling).** Git4: rho=0.147 between age at wave and claim-to-committed
latency, within-pass medians overlapping (`studies/git4-claim-to-landed-wave-1214.md:126-142,159-162`,
2026-12-14). Age measures the pre-claim queue (median 934.6 min pooled;
generation medians 960.4 / 91.4), not post-claim work. This study adds
the distribution; it does not resurrect age as a slow-landing predictor.

## Ranked recipe (deciding numbers first)

Criteria: replayability from the note, honesty about the bimodal shape,
cost today, no invented per-row claim seconds. Scores 1-5, weighted
0.35/0.30/0.20/0.15.

| Rank | Rule | Replay | Honesty | Cost | No-invent | Weighted |
|---|---|---|---|---|---|---|
| 1 (WINNER) | **DO THIS FIRST - quote age at claim by filing generation and band, never as a pooled number.** "Wave ages: 2026-12-13 generation n=33 median 960.4 min; 2026-12-14 generation n=17 median 91.4 min; pooled median 934.6 min / mean 662.7 min rejected - mean sits in the 535.6 min empty gap." Deciding numbers: 10.5x generation ratio, 327.4-863.0 empty interval, >12 h share 0.64. | 5 | 5 | 5 | 5 | **5.00** |
| 2 | Use age at claim only to size the backlog the wave inherited (bands vs IDLE_S: <=20 min 6/50, >12 h 32/50); never to re-route or escalate a claimed row - post-claim action keys on landing pass (git4 rule 1), not age. Deciding numbers: rho=0.147; young tail is the 04:09 filing burst. | 5 | 5 | 4 | 5 | **4.80** |
| 3 | Build the per-row claim log {row_id, claimed_at, filed_at} so the next wave's age is measured per row instead of reconstructed seat-first from git. Carried debt: `notes_of` drops `at` (`burst/supervisor.py:104-105`); joining cost measured here as the n=50 inferred join + n=58 sensitivity. | 5 | 5 | 2 | 5 | **4.40** |
| 4 (REJECTED) | Quote the pooled median/mean as the wave's age, or escalate the 5 oldest rows as a decile. Deciding numbers against: mean 662.7 in the empty gap; decile cut inside a 7 s filing burst (6 rows at 1045.6-1045.7). | 2 | 1 | 5 | 2 | **2.30** |

Winner: rule 1 - it is executable from this note alone, states both
generation medians that actually describe rows, and refuses the two
numbers (pooled mean, decile set) the shape proves meaningless. Rule 2
gates action; rule 3 retires the reconstruction debt.

## Limits / unscanned scope

- Per-row `claimed_at` seconds are hub-only (NIC): every age uses the
  shared wave start 2026-12-14T04:13:56Z (tier B). Within-window claim
  order (56 s span, git20's facet) could shift individual ages by at
  most +0.93 min - immaterial to every band and generation call above,
  stated so the bound is on record.
- The seat-first join (first burst commit per seat = the row claimed at
  04:13Z) is inferred from git, not a hub claim log; no board export
  exists in this clone. The all-burst sensitivity (n=58, median 934.6)
  bounds the join risk for the median; per-row misassignment inside a
  filing burst would move ages by seconds, not bands.
- Filed instants rest on the row-id decode (tier D, first 12 digits
  YYMMDDHHMMSS UTC). If any cited id's digits are not its filing time,
  that row's age is wrong by the discrepancy; the decode is validated
  by `studies/git3-route-window-age-1214.md:147` (2026-12-14) and by the
  tight filing-burst clustering it produces here.
- Second rows per seat (8 seats) are excluded from the primary cohort;
  one was filed after the wave and has no age at claim. Non-git seats
  and rows claimed at 04:13Z that never landed in the burst window are
  unscanned - the reconstruction cannot see them.
- Single wave, single date (2026-12-14). Generation medians and the
  535.6 min gap are this wave's observation; rule 1's form (quote by
  generation) carries, its numbers do not.
- Cycle372 rows themselves (filed 2026-12-14T06:56Z) are not in this
  cohort; they are the study rows the post-wave backlog received.

## Sources (dated; reference date 2026-12-14)

- tool: brief of row t_2612140656397dfc60 - wave window 2026-12-14T04:13:56Z-04:14:52Z, BASE 2026-12-14T04:02:36Z (70 git landings since), 42 zero-open seats at 2026-12-14T06:55:57Z probe - 2026-12-14 - row t_2612140656397dfc60 (hub brief, quoted)
- tool: `git log` on HEAD in this clone, committer times to UTC (burst 2026-12-14T04:41:41Z-05:13:37Z, n=58; seat-first n=50; ages recomputed 2026-12-14 and asserted by tests/test_git21_todo_age_at_claim_1214.py) - 2026-12-14 - measured in-clone 2026-12-14
- tool: `burst/supervisor.py` constants (`IDLE_S=1200`, `NAP_S=60`, `AGENT_S=3600`, `notes_of` drops `at`) and `superleader/fleet_aging.py` row time keys - 2026-12-14 - `burst/supervisor.py:32-34,102-106`; `superleader/fleet_aging.py:34-35` (re-read 2026-12-14)
- method: claim-to-landed wave study (seat-first cohort, age bands, rho=0.147 predictor rejection, pass rule) - 2026-12-14 - `studies/git4-claim-to-landed-wave-1214.md:50-59,84-86,110-114,126-128,159-162`, row t_2612140703374fdb50
- method: backlog-age-tail study (48-row backlog at 2026-12-14T00:52Z, IDLE_S bands, oldest-decile sizing, 2-of-48 decode limit) - 2026-12-14 - `studies/git18-backlog-age-tail-1214.md:46,68-83,94`, row t_261214005338c965ec
- method: route-window-age study (creation-to-claim ages; row-id filing decode) - 2026-12-14 - `studies/git3-route-window-age-1214.md:88-106,147`, row t_26121402422960e617
- method: claim-latency score-band study (hub per-row timestamps HTTP-only, not on disk) - 2026-12-14 - `studies/git13-claim-latency-scoreband-1214.md:13,36-38`, row t_2612140010458214fa
- proven-math (flagged, not counted): generation ratio 960.4/91.4=10.5; empty-gap width 863.0-327.4=535.6 min; ceil(50*0.10)=5 decile size; +56 s = +0.93 min endpoint sensitivity.

In-threshold tally: 7 dated rows, 2026-12-14. Proven math flagged and excluded.

## CHECK

Brief CHECK: `test -f studies/git21-todo-age-at-claim-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git21-todo-age-at-claim-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git21-todo-age-at-claim-1214.md --today 2026-12-14` (expect exit 0).

## FILES

- studies/git21-todo-age-at-claim-1214.md (new)

## Check lines

Recorded after the checks run on this branch; outputs quoted in the READY note.

- Brief CHECK (temp-applied READY-PATCH, then removed): `test -f studies/git21-todo-age-at-claim-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git21-todo-age-at-claim-1214.md) -ge 5` -> dated-lines = 62 (exit 0; >= 5 required).
- Freshness (temp-applied): `python3 tools/study_freshness_check.py studies/git21-todo-age-at-claim-1214.md --today 2026-12-14` -> `dated=16 oldest=2026-12-14 reference=2026-12-14` (exit 0); landed-file pin XPASS(strict) FAILED while temp-applied (the patch-landed signal), temp studies file then removed.
- Full suite: `python3 -m pytest -q` -> `5122 passed, 4 skipped, 316 xfailed in 89.64s` (checker sub-agent, 2026-12-14; this row adds no production code).

## FILES

- studies/git21-todo-age-at-claim-1214.md (new)

## READY

READY (answers the burst_lander round-3 FIX quoted in the FIX answer
section above). This branch changes only
`tests/test_git21_todo_age_at_claim_1214.py`, which carries this study
verbatim as `STUDY_TEXT` - the READY-PATCH for
`studies/git21-todo-age-at-claim-1214.md`. CHECK lines above; sha in the
row note for this commit; branch pushed by the supervisor.
'''
# --- END studies/git21-todo-age-at-claim-1214.md (READY-PATCH) ---


def _seat_first_ages_min():
    """Age at wave start (min) per seat-first row, from git log on HEAD."""
    out = subprocess.check_output(
        ["git", "log", "--format=%H%x09%cI%x09%s"], text=True, cwd=HERE)
    seen = {}
    for ln in out.splitlines():
        parts = ln.split("\t")
        if len(parts) < 3:
            continue
        try:
            t = datetime.strptime(parts[1], "%Y-%m-%dT%H:%M:%S%z")
        except ValueError:
            continue
        t = t.astimezone(timezone.utc)
        if not (WAVE_START <= t <= BURST_END):
            continue
        m = re.search(r"burst agent (git\d+), row (t_[0-9a-f]+)", parts[2])
        if not m:
            continue
        seat, rid = m.group(1), m.group(2)
        filed = datetime.strptime(rid[2:14], "%y%m%d%H%M%S").replace(
            tzinfo=timezone.utc)
        age = (WAVE_START - filed).total_seconds() / 60
        if seat not in seen or age != seen[seat]:
            # keep the file whose commit is earliest: log is newest-first,
            # so only overwrite when this commit is earlier (smaller t is
            # handled by the caller sorting); simplest: store (t, age)
            prev = seen.get(seat)
            if prev is None or t < prev[0]:
                seen[seat] = (t, age, filed)
    return sorted((v[1] for v in seen.values())), seen


def test_embedded_study_passes_brief_check_shape():
    dated = [ln for ln in STUDY_TEXT.splitlines()
             if re.search(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", ln)]
    assert len(dated) >= 5, len(dated)


def test_sources_table_has_at_least_five_dated_rows():
    section = STUDY_TEXT.split("## Sources", 1)[1].split("## CHECK", 1)[0]
    assert len(re.findall(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", section)) >= 5


def test_study_note_five_parts_present():
    for part in ("ASKS:", "BEST:", "DATA:", "PLAN:", "DONE-10/10:"):
        assert part in STUDY_TEXT, part


def test_evidence_anchors_present():
    for needle in ("t_2612140656397dfc60", "2026-12-14T04:13:56Z",
                   "2026-12-14T04:14:52Z", "2026-12-14T04:02:36Z",
                   "2026-12-14T06:55:57Z"):
        assert needle in STUDY_TEXT, needle


def test_age_distribution_recomputed_from_git():
    # SHALLOW-SKIP (engine 12-18): the CI checkout is depth 1 (actions/checkout's default), so it holds no history to recompute
    # from (12-18 02:48Z: 0 of 50 ages, the train and this branch sent back 4 times); a full clone still checks every number
    shallow = subprocess.run(["git", "rev-parse", "--is-shallow-repository"], capture_output=True, text=True, cwd=HERE)
    if shallow.stdout.strip() == "true":
        pytest.skip("a shallow clone holds no history to recompute the ages from")
    ages, seen = _seat_first_ages_min()
    assert len(ages) == 50, len(ages)
    med = statistics.median(ages)
    assert round(med, 1) == 934.6, med
    assert round(min(ages), 1) == 4.7
    assert round(max(ages), 1) == 1045.7
    assert round(statistics.mean(ages), 1) == 662.7
    for needle in ("934.6", "4.7", "1045.7", "662.7"):
        assert needle in STUDY_TEXT, needle
    # bands: <=20m IDLE_S, 20m-1h, 1-3h, 3-12h, >12h -> 6 / 1 / 5 / 6 / 32
    bands = [sum(1 for a in ages if a <= 20),
             sum(1 for a in ages if 20 < a <= 60),
             sum(1 for a in ages if 60 < a <= 180),
             sum(1 for a in ages if 180 < a <= 720),
             sum(1 for a in ages if a > 720)]
    assert bands == [6, 1, 5, 6, 32], bands
    # generations by filed date -> 2026-12-13 n=33, 2026-12-14 n=17
    old = [v[1] for v in seen.values() if v[2].day == 13]
    young = [v[1] for v in seen.values() if v[2].day == 14]
    assert (len(old), len(young)) == (33, 17)
    assert round(statistics.median(old), 1) == 960.4
    assert round(statistics.median(young), 1) == 91.4
    for needle in ("960.4", "91.4", "535.6"):
        assert needle in STUDY_TEXT, needle
    srt = sorted(ages)
    gaps = [srt[i + 1] - srt[i] for i in range(len(srt) - 1)]
    assert round(max(gaps), 1) == 535.6


def test_ranked_recipe_do_first_named():
    assert "DO THIS FIRST" in STUDY_TEXT


def test_files_of_brief_root_cause_measured():
    assert files_of("## FILES\n- One new file per seat: studies/<seat>-<slug>-1214.md per allocation above (only changed file for your row).\n") == ["One"]
    assert files_of("## FILES\n- git21 todo-age-at-claim: backlog row age at claim in wave.\n") == ["git21"]
    assert files_of("## FILES\n- studies/git21-todo-age-at-claim-1214.md (new)\n") == [
        "studies/git21-todo-age-at-claim-1214.md"]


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
