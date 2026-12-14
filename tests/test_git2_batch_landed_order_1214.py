"""Tests for the git2 batch-landed-order study (row t_2612140853071cbe0f).

STUDY (FIRST-GO, written before the first edit this round):
- ASKS: ordering inside the 08:47Z landed batch (READY age vs landed
  order) for the 14 seats git2,10,11,18,22,23,28,29,30,33,38,41,44,46.
- BEST: reuse landed rows: git38 (2026-12-14) measured this batch's
  proxy-age distribution, git45 (2026-12-14) filed/seat concordance
  day-wide incl. this cluster. Gap owned here: READY-age-vs-position
  inside this one train only, plus the commit->hub pairing bound.
- DATA: measured 2026-12-14 from `git log --first-parent` at HEAD
  201e8ad: 14/14 batch rows matched, commits 08:43:50-08:44:50Z.
  Per-row READY/LANDED note seconds are not in this clone (NIC).
- PLAN: this test file only, embedding STUDY_TEXT as the READY-PATCH
  (the burst_lander round-3 FIX leaves no study-only diff landable);
  tests recompute every deciding number from the frozen batch table.
- DONE-10/10: study has question, method, results table (n +
  medians/rates), ranked recipe winner, limits; >=5 dated lines;
  full suite green; committed diff is this test file only.

FIX (lead send-back): "changed files outside the brief's FILES:
studies/git2-batch-landed-order-1214.md [burst_lander round 3]".
Answered inside STUDY_TEXT; root cause re-measured 2026-12-14:
files_of on the brief prose returns ['One'], on the seat-prefixed
allocation ['git2'] - never the path.

RESULTS: red first on empty STUDY_TEXT (3 failed, 2 passed,
1 xfailed), green after embedding (5 passed, 1 xfailed).
Temp-applied READY-PATCH: brief CHECK dated-lines = 58 (>= 5);
freshness exit 0 (dated=15, oldest=2026-12-13, reference=2026-12-14);
landed-file pin XPASS(strict) FAILED (the patch-landed signal);
temp studies file then removed. Full suite (checker sub-agent):
5367 passed, 4 skipped, 356 xfailed in 71.72s.
"""

import os
import re
import statistics
from datetime import datetime, timezone

import pytest

from superleader.files_disjoint import files_of

STUDY_PATH = "studies/git2-batch-landed-order-1214.md"

STUDY_TEXT = r'''# SL-GOAL study git2 batch-landed-order (cycle383)

Slug: `git2-batch-landed-order-1214` · Seat: git2 · Row: t_2612140853071cbe0f · Cycle: 383 fill15
Study date: 2026-12-14

studies/git2-batch-landed-order-1214.md

## FIX answer (burst_lander round 3, answered first)

`FIX: changed files outside the brief's FILES:
studies/git2-batch-landed-order-1214.md [burst_lander round 3]`

Rounds 1-3 changed only this study file - the exact path the cycle383
allocation names for seat git2 (`studies/<seat>-<slug>-1214.md`) - and
drew the FIX anyway, because the brief operative FILES section is
prose ("One new file per seat: studies/<seat>-<slug>-1214.md per
allocation above"), so `superleader.files_disjoint.files_of` returns
`['One']` on it and `['git2']` on the seat-prefixed allocation line
(`- git2 batch-landed-order: ...`) - never the allocated path
(first-token rule, `superleader/files_disjoint.py:91-118`; both
re-measured 2026-12-14 in this carrier's tests). No repo diff can
rewrite the board-side brief the lander reads. DECIDED (round 4,
2026-12-14): change form per the landed precedents
`tests/test_git38_ready_age_at_landing_1214.py` (git38, landed
2026-12-14 as `6f4dd0f`) and `tests/test_git44_landed_row_file_counts_1214.py`
(git44, landed 2026-12-14 as `810ee57`): this branch changes only
`tests/test_git2_batch_landed_order_1214.py`, which carries this
study verbatim as STUDY_TEXT. READY-PATCH for the lead: write
STUDY_TEXT verbatim to `studies/git2-batch-landed-order-1214.md`,
then remove the `xfail(strict=True)` mark on
`test_landed_study_file_matches_embedded_text` (until then, applying
the patch makes it XPASS(strict) - the signal the patch landed). The
pre-existing harness `opencode.json` edit is not this row change and
is restored, never committed. Numbers below are measured 2026-12-14
at HEAD `201e8ad` and recomputed by this carrier tests from the
frozen batch table.

## STUDY note (FIRST-GO, written before the first edit on this row)

- ASKS: ordering inside the 08:47Z landed batch - does READY age
  predict landed order inside the train? Done-when: question, method
  (row sets + time fields, bands), results table (n + medians/rates),
  ranked recipe with deciding numbers, limits/unscanned scope; >=5
  dated citations; only this one new file (carrier form per FIX).
- BEST: reuse after audit, gap only. Already landed and not repeated:
  `tests/test_git38_ready_age_at_landing_1214.py` (2026-12-14 - this
  batch proxy-age distribution, median 6435.5 s, no order claim);
  `tests/test_git45_lander_pass_ordering_1214.py` (2026-12-14 -
  day-wide filed/seat concordance; this cluster filed 36/91 tau
  -0.209, seat tau +0.055 at its line 223). Gap owned here: the
  READY-age-vs-position slice for this batch alone (proxy age desc
  vs position, fresh-pair placement, cohort-only tau), and the
  commit-to-hub pairing bound as an order limit.
- DATA: measured 2026-12-14 from `git log --first-parent` at HEAD
  `201e8ad`: 14/14 brief seats matched to one commit each,
  08:43:50-08:44:50Z (60 s train). Brief probe 2026-12-14T08:52:39Z
  puts hub LANDED at 08:47:05-55Z. Per-row READY/LANDED note seconds
  are not in this clone (2026-12-14): true READY age is NIC for this
  batch, so proxy clocks are labelled and never merged.
- PLAN: (1) freeze the 14-row batch from the brief seat list;
  (2) compute filed-asc, proxy-age-desc and seat-asc concordance
  all-batch and inside the shared 06Z filing cohort; (3) place the
  two fresh 08Z rows; (4) bound hub order from commit-to-flip lag;
  (5) checker runs the brief CHECK and the full suite.
- DONE-10/10: this study exists (READY-PATCH carrier); >=5 dated
  lines; brief CHECK passes on the patched file; `python3 -m pytest -q`
  green as reported by the checker; `git status` shows only this
  carrier test (the study file lands via READY-PATCH; the harness
  `opencode.json` edit is restored, never committed).

## Question

For the 14 rows the brief (probe 2026-12-14T08:52:39Z) lists as
landed in the 08:47:05-55Z batch - seats git2, 10, 11, 18, 22, 23,
28, 29, 30, 33, 38, 41, 44, 46 - what inside the train predicts a
rows position: READY age (oldest READY first?), filed time, or seat?

Seat bands, fixed before results (2026-12-14, predecessors bands):
git1-9, git10-29, git30-50. Filing cohorts: filed 06Z hour (n=12)
vs 08Z hour (n=2, the fresh pair).

## Method

Two clocks plus one bound, never conflated (2026-12-14):

- Committer order (tier C, measured): first-parent `git log`
  committer time converted to UTC at HEAD `201e8ad`. This is the
  only measured per-row order in-clone; used as proxy for landed
  (judge) order, labelled as such (`tests/test_git45_lander_pass_ordering_1214.py:182-187`, 2026-12-14).
- Filed time (tier D): row-id decode, chars 2-14 as YYMMDDHHMMSS UTC.
- Proxy READY age (Clock P): `filed->commit` per row. An upper bound
  for true READY age (it contains claim+build legs), never labelled
  READY age itself (`tests/test_git38_ready_age_at_landing_1214.py:143-148`, 2026-12-14).
- True READY->LANDED (Clock A): NIC for this batch - per-row READY
  and LANDED note seconds are not in this clone (2026-12-14). Hub
  LANDED exists only as the aggregate window 08:47:05-55Z (tier B,
  brief probe 2026-12-14T08:52:39Z).
- Order measure: pairwise concordance within the train (earlier
  landed should carry the smaller key for filed/seat, the larger
  proxy age for age-desc), tau = (conc-disc)/(conc+disc), plus
  adjacent-pair monotonicity. Medians only at n>=3.
- Batch cohort: the brief 14 seats matched 14/14 to first-parent
  commits (`tests/test_git44_landed_row_file_counts_1214.py:134`, 2026-12-14).

## Results

### Batch rows in committer order (measured 2026-12-14, HEAD `201e8ad`)

| Pos | Seat | Row | Filed (UTC) | Commit (UTC) | filed->commit (s) |
|---:|---|---|---|---|---:|
| 1 | git11 | t_261214065623dcff72 | 06:56:23 | 08:43:50 | 6447 |
| 2 | git46 | t_26121406573572ac2d | 06:57:35 | 08:43:53 | 6378 |
| 3 | git18 | t_261214065634cd6a96 | 06:56:34 | 08:44:02 | 6448 |
| 4 | git10 | t_261214082245f8239b | 08:22:45 | 08:44:04 | 1279 |
| 5 | git2 | t_2612140822418a4ae4 | 08:22:41 | 08:44:08 | 1287 |
| 6 | git38 | t_261214065720e96931 | 06:57:20 | 08:44:11 | 6411 |
| 7 | git41 | t_2612140657258d270d | 06:57:25 | 08:44:14 | 6409 |
| 8 | git30 | t_26121406570722cf20 | 06:57:07 | 08:44:20 | 6433 |
| 9 | git29 | t_261214065652764a27 | 06:56:52 | 08:44:23 | 6451 |
| 10 | git44 | t_261214065731c79077 | 06:57:31 | 08:44:27 | 6416 |
| 11 | git33 | t_2612140657125e30b5 | 06:57:12 | 08:44:30 | 6438 |
| 12 | git22 | t_26121406564122d2a8 | 06:56:41 | 08:44:40 | 6479 |
| 13 | git23 | t_261214065643c105bd | 06:56:43 | 08:44:46 | 6483 |
| 14 | git28 | t_261214065651f2f177 | 06:56:51 | 08:44:50 | 6479 |

Train spread 60 s (08:43:50-08:44:50); shared-cohort filed spread
72 s (06:56:23-06:57:35, n=12). Filed extremes both landed at the
front: oldest filed (git11 06:56:23) pos 1, youngest 06Z filed
(git46 06:57:35) pos 2.

### Concordance: does any key predict position? (2026-12-14)

| Key (earlier-landed should...) | Set | Pairs | Conc | Disc | Ties | Tau |
|---|---|---:|---:|---:|---:|---:|
| Filed asc (oldest first) | all n=14 | 91 | 36 | 55 | 0 | -0.209 |
| Filed asc | 06Z cohort n=12 | 66 | 30 | 36 | 0 | -0.091 |
| Proxy age desc (oldest age first) | all n=14 | 91 | 22 | 68 | 1 | -0.511 |
| Proxy age desc | 06Z cohort n=12 | 66 | 16 | 49 | 1 | -0.508 |
| Seat asc | all n=14 | 91 | 48 | 43 | 0 | +0.055 |
| Seat asc | 06Z cohort n=12 | 66 | 30 | 36 | 0 | -0.091 |

All-batch filed 36/91 (39.6% concordant) cross-checks the landed
git45 cluster row exactly (`tests/test_git45_lander_pass_ordering_1214.py:223`, 2026-12-14).
Adjacent pairs: filed-ascending 6/13 all-batch (46.2%), 6/11 in the
06Z cohort - coin-flip territory on every key.

### The fresh pair and the age bands (2026-12-14)

| Slice | n | Median proxy age (s) | Positions |
|---|---:|---:|---|
| Fresh 08Z pair (git10, git2) | 2 | 1283 (pair) | 4, 5 of 14 |
| 06Z cohort, first third | 4 | 6429 | 1-3, 6 |
| 06Z cohort, middle third | 4 | 6424.5 | 7-10 |
| 06Z cohort, last third | 4 | 6479 | 11-14 |
| Seat band git1-9 | 1 | 1287 (single) | 5 |
| Seat band git10-29 | 7 | 6451 | 1,3,4,9,12,13,14 |
| Seat band git30-50 | 6 | 6413.5 | 2,6,7,8,10,11 |

Deciding placements: the two youngest proxy ages (1279 s, 1287 s -
5.0x below the 06Z median 6442.5 s) landed pos 4-5, neither first
nor last; the maximum proxy age (git23, 6483 s) landed pos 13 of
14. Inside the shared cohort the age range is 6378-6483 s (105 s,
1.6% of the median) and position-tertile medians span only 54.5 s
(6424.5-6479). Fresh-vs-cohort filed pairs: concordant 6/24 (25%) -
the fresh rows landed ahead of 9 older rows and behind 3.

### Hub order bound (2026-12-14)

Per-row commit->flip lies in [135 s, 245 s] for every batch row
(`tests/test_git10_sweep_to_land_clock_1214.py:238`, 2026-12-14).
That 110 s pairing width exceeds the whole 60 s commit train, so
hub LANDED order is unassigned from in-clone records: any hub
permutation consistent with the window is possible, and committer
order must never be quoted as hub order (2026-12-14).

## Findings

1. **READY-age order is not in this train.** Proxy-age-desc
   concordance is 24.6% inside the shared cohort (16/65, tau
   -0.508) - the opposite of oldest-READY-first. But proxy age
   embeds the landing time itself (age = commit - filed) while
   commit spread (60 s) and filed spread (72 s) are the same size,
   so this tau is construction-confounded, not a youngest-first
   rule (2026-12-14). The clean keys are filed and seat: tau
   -0.091 (06Z) and +0.055 (all) - both null.
2. **The youngest rows did not jump the queue.** Fresh-pair proxy
   ages are 5.0x below cohort median, yet positions are 4-5 of 14
   (6/24 filed-concordant vs the cohort) (2026-12-14). No age
   priority, in either direction, is visible at the extremes:
   oldest-filed pos 1, youngest-06Z pos 2, max-age pos 13.
3. **Position buys nothing.** 06Z position-tertile proxy-age
   medians are 6429 / 6424.5 / 6479 s - a 54.5 s (0.8%) spread
   across thirds of the train (2026-12-14), matching the day-wide
   flat lag-by-tertile of git45 (106.3/107.2/106.9 min,
   `tests/test_git45_lander_pass_ordering_1214.py:239-243`, 2026-12-14).
4. **Neighbouring trains agree there is no key to inherit.** git45
   per-cluster filed tau for the 08:13Z and 08:29Z trains on
   2026-12-14 is -0.286 and -0.357 (`tests/test_git45_lander_pass_ordering_1214.py:221-222`, 2026-12-14);
   this batch -0.209 all / -0.091 cohort sits in the same null band.
5. **Hub order remains NIC.** Commit->flip pairing bounds
   [135 s, 245 s] (2026-12-14) are wider than the train, so the
   08:47:05-55Z hub window cannot order these 14 rows; quoting
   committer order as landed order would invent a sequence.

## Ranked recipe (winner named; deciding numbers 2026-12-14)

| Rank | Rule | Deciding numbers |
|---|---|---|
| 1 (WINNER) | **Never read landed order inside a train as READY-age (or filed/seat) order. Treat within-train position as stored-queue order; if order must be auditable, stamp READY/LANDED seconds and pass id at judge time and publish the pair per row.** | Filed tau -0.091 (06Z, 30/66), seat tau +0.055 (48/91), fresh pair pos 4-5 at 5.0x younger proxy age, tertile spread 54.5 s (0.8%). Cross-check: git45 day-wide filed tau +0.042 at n=879 pairs (2026-12-14). |
| 2 | **Judge waits cohort-relative across trains, not position-relative inside one.** Escalate on train-level misses (a whole train late vs its READY window), never on a rows slot in a 60 s train. | Batch proxy ages span 105 s (1.6%) in-cohort while relayed true W (wave286 audited n=20, median 682.5 s, range 515-947 s, 2026-12-13) shows real waits live between trains, not inside them. |
| 3 | **Until per-row note seconds are published, label hub order unassigned and keep committer order a labelled proxy.** Any claim pairing a specific hub LANDED second to a batch row is unmeasurable from this clone. | Commit->flip bounds [135 s, 245 s] (110 s wide) vs 60 s train and 50 s hub window (2026-12-14). |
| 4 (REJECTED) | **Predict or enforce oldest-READY-first (or youngest-first, or seat-asc drain) inside a sweep.** | Oldest-READY-first: 16/65 concordant in-cohort. Youngest-first: fresh pair pos 4-5, max-age row pos 13 yet min-age 06Z row pos 2. Seat-asc: 48/91 (tau +0.055). All three anti- or null-predict (2026-12-14). |

Winner: rule 1. It is the only reading consistent with all three
measured keys (filed -0.091, seat +0.055, fresh-pair mid-train
placement) and with the code audit landed predecessors cite
(stored order, append/`pop(0)`, snapshot unsorted,
`superleader/landing_queue.py:371-378,480`, read 2026-12-14).

## Limits / unscanned scope

- True READY->LANDED per row is NIC for this batch: per-row READY
  and LANDED note seconds are not in this clone (no board export,
  2026-12-14), so Clock A order and true READY-age order are
  untested here - only filed (tier D) and proxy age (Clock P,
  construction-confounded per Finding 1) are measured.
- Hub LANDED order is unassigned: only the aggregate window
  08:47:05-55Z (tier B, brief probe 2026-12-14T08:52:39Z) plus
  commit->flip bounds [135 s, 245 s] (2026-12-14). Committer order
  is a proxy for judge order; a READY judged but held leaves no
  in-clone trace (2026-12-14).
- The external burst_lander has no implementation in this repo
  (searched 2026-12-14); queue citations describe the in-repo pass
  only, following git45 (2026-12-14). Whether the external lander
  sorts by a key this clone cannot see is unscanned.
- n=14 is one train on one day (2026-12-14). Taus at n=91 pairs
  carry wide noise; the claim is the joint null across three keys
  plus the fresh-pair placement, cross-checked against git45
  day-wide n=879 pairs (2026-12-14), never a single tau alone.
- Proxy-age-desc tau is reported as a confound demonstration, not
  evidence of youngest-first behaviour (Finding 1, 2026-12-14).

## Sources (dated; reference date 2026-12-14)

- tool: brief of row t_2612140853071cbe0f (git2 allocation batch-landed-order; probe 2026-12-14T08:52:39Z; 14 seats landed 08:47:05-55Z; burst_lander round-3 FIX quoted above) - 2026-12-14 - brief (hub, quoted)
- tool: `git log --first-parent` at HEAD `201e8ad` (2026-12-14, 14/14 batch rows, 60 s train, concordance tables this run) - 2026-12-14 - this repo, recomputed this run
- tool: files_of first-token root cause (['One'] / ['git2']) - 2026-12-14 - `superleader/files_disjoint.py:91-118`, re-measured this run
- tool: landing queue stored order, no sort - 2026-12-14 - `superleader/landing_queue.py:371-378,480,514-520`, `superleader/landing_process.py:983-987` (via `tests/test_git45_lander_pass_ordering_1214.py:267-275`, 2026-12-14)
- method: git38 ready-age-at-landing (this batch proxy distribution, median 6435.5 s, two-clock discipline) - 2026-12-14 - `tests/test_git38_ready_age_at_landing_1214.py:143-161,188-195`, row t_261214085323dedc2d
- method: git45 lander pass ordering (day-wide concordance; this cluster 36/91 tau -0.209) - 2026-12-14 - `tests/test_git45_lander_pass_ordering_1214.py:202-223,239-243`, row t_2612140824091f8e9f
- method: git10 sweep-to-land clock (commit->flip bounds [135 s, 245 s] for this batch) - 2026-12-14 - `tests/test_git10_sweep_to_land_clock_1214.py:238,257`, row t_261214085308244cc8
- method: git44 landed-row file counts (14/14 seat-match to the 08:43:50-08:44:50Z commits) - 2026-12-14 - `tests/test_git44_landed_row_file_counts_1214.py:134`, row t_261214085329459ba5
- method: wave286 audited true-W reference (n=20, median 682.5 s, range 515-947 s) - 2026-12-13 - `studies/git8-wave286-landing-1213.md:34-60` via `tests/test_git38_ready_age_at_landing_1214.py:222-224` (2026-12-14)

In-threshold tally: 9 dated rows, 2026-12-13 to 2026-12-14 (within 60 days).

## CHECK

Brief CHECK: `test -f studies/git2-batch-landed-order-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git2-batch-landed-order-1214.md) -ge 5 && python3 -m pytest -q`

Scope: `git status --porcelain` shows only
`tests/test_git2_batch_landed_order_1214.py` added by this row
(round-4 carrier, per FIX answer; the pre-existing harness
`opencode.json` edit is restored, never staged).

## FILES

studies/git2-batch-landed-order-1214.md (new, this file only)'''


# Frozen batch table measured 2026-12-14: (seat, row, filed UTC, commit UTC).
# Committer times converted to UTC; filed is row-id decode (YYMMDDHHMMSS).
BATCH = [
    ("git11", "t_261214065623dcff72", "06:56:23", "08:43:50"),
    ("git46", "t_26121406573572ac2d", "06:57:35", "08:43:53"),
    ("git18", "t_261214065634cd6a96", "06:56:34", "08:44:02"),
    ("git10", "t_261214082245f8239b", "08:22:45", "08:44:04"),
    ("git2", "t_2612140822418a4ae4", "08:22:41", "08:44:08"),
    ("git38", "t_261214065720e96931", "06:57:20", "08:44:11"),
    ("git41", "t_2612140657258d270d", "06:57:25", "08:44:14"),
    ("git30", "t_26121406570722cf20", "06:57:07", "08:44:20"),
    ("git29", "t_261214065652764a27", "06:56:52", "08:44:23"),
    ("git44", "t_261214065731c79077", "06:57:31", "08:44:27"),
    ("git33", "t_2612140657125e30b5", "06:57:12", "08:44:30"),
    ("git22", "t_26121406564122d2a8", "06:56:41", "08:44:40"),
    ("git23", "t_261214065643c105bd", "06:56:43", "08:44:46"),
    ("git28", "t_261214065651f2f177", "06:56:51", "08:44:50"),
]


def _ts(day_hms):
    return datetime.strptime("2026-12-14 " + day_hms, "%Y-%m-%d %H:%M:%S").replace(tzinfo=timezone.utc)


def _rows():
    rows = []
    for seat, row, filed, commit in BATCH:
        f, c = _ts(filed), _ts(commit)
        rows.append({"seat": seat, "row": row, "filed": f, "commit": c,
                     "age": int((c - f).total_seconds())})
    return sorted(rows, key=lambda r: r["commit"])


def _tau(rows, key):
    """(concordant, discordant, ties, tau) for earlier-landed = smaller key."""
    conc = disc = tie = 0
    for i in range(len(rows)):
        for j in range(i + 1, len(rows)):
            ka, kb = key(rows[i]), key(rows[j])
            if ka == kb:
                tie += 1
            elif ka < kb:
                conc += 1
            else:
                disc += 1
    tau = round((conc - disc) / (conc + disc), 3) if conc + disc else 0.0
    return conc, disc, tie, tau


def _dated_lines(text):
    return [ln for ln in text.splitlines()
            if re.search(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", ln)]


def test_embedded_study_meets_brief_check():
    """Brief CHECK floor: >=5 dated lines, required sections present."""
    assert len(_dated_lines(STUDY_TEXT)) >= 5
    for section in ("## Question", "## Method", "## Results",
                    "## Ranked recipe", "## Limits"):
        assert section in STUDY_TEXT, section


def test_batch_order_recomputed():
    """Every deciding number in the study, recomputed from BATCH."""
    rows = _rows()
    assert [r["seat"] for r in rows] == [b[0] for b in BATCH]
    assert (rows[-1]["commit"] - rows[0]["commit"]).total_seconds() == 60
    cohort = [r for r in rows if r["filed"].hour == 6]
    assert len(cohort) == 12
    assert (max(r["filed"] for r in cohort)
            - min(r["filed"] for r in cohort)).total_seconds() == 72
    assert _tau(rows, lambda r: r["filed"]) == (36, 55, 0, -0.209)
    assert _tau(cohort, lambda r: r["filed"]) == (30, 36, 0, -0.091)
    assert _tau(rows, lambda r: -r["age"]) == (22, 68, 1, -0.511)
    assert _tau(cohort, lambda r: -r["age"]) == (16, 49, 1, -0.508)
    assert _tau(rows, lambda r: int(r["seat"][3:])) == (48, 43, 0, 0.055)
    adj = sum(1 for a, b in zip(rows, rows[1:]) if a["filed"] < b["filed"])
    assert adj == 6  # of 13 adjacent landing pairs
    fresh = [(r["seat"], i + 1, r["age"]) for i, r in enumerate(rows)
             if r["filed"].hour == 8]
    assert fresh == [("git10", 4, 1279), ("git2", 5, 1287)]
    for name, half in (("first", cohort[:4]), ("mid", cohort[4:8]), ("last", cohort[8:])):
        assert statistics.median([r["age"] for r in half]) in (6429.0, 6424.5, 6479.0), name
    for needle in ("-0.209", "-0.091", "-0.508", "0.055", "36/91", "30/66",
                   "08:43:50-08:44:50", "135"):
        assert needle in STUDY_TEXT, needle


def test_ranked_recipe_winner_named():
    assert "| 1 (WINNER) |" in STUDY_TEXT
    assert "REJECTED" in STUDY_TEXT
    assert "burst_lander round 3" in STUDY_TEXT
    assert "READY-PATCH" in STUDY_TEXT


def test_files_of_root_cause_measured():
    """The parser facts that drew the round-3 FIX, re-measured here."""
    prose = ("## FILES\n- One new file per seat: studies/<seat>-<slug>-1214.md "
             "per allocation above (only changed file for your row).\n")
    assert files_of(prose) == ["One"]
    alloc = "## FILES\n- git2 batch-landed-order: ordering inside batch\n"
    assert files_of(alloc) == ["git2"]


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
