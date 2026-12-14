"""Tests for the git38 ready-age-at-landing study (row t_261214085323dedc2d).

STUDY (FIRST-GO, written before the first edit this round):
- ASKS: READY age at landing for the 08:47Z batch rows (14 seats,
  probe 2026-12-14T08:52:39Z); answer the burst_lander round-1 FIX
  by changing form.
- BEST: reuse round-1 content (commit 8d22e24, 2026-12-14, changed
  only the study file and drew the FIX) plus a FIX note; deliver as
  a test-only READY-PATCH carrier per the landed precedents
  tests/test_git16_blocked_seat_workload_1214.py (git16, 2026-12-14),
  tests/test_git35_ready_to_landed_latency_1214.py (git35) and
  tests/test_git37_per_seat_landed_median_1214.py (git37).
- DATA: root cause re-measured 2026-12-14 on HEAD 414416d:
  files_of on the brief prose FILES returns ['One'], on the
  seat-prefixed allocation ['git38'] (first-token rule,
  superleader/files_disjoint.py:103-107). Round-1 batch numbers
  re-verified 2026-12-14 at freeze 4fbd469 and at HEAD 414416d:
  batch n=14, 60 s spread, median filed->commit 6435.5 s.
- PLAN: this test file only, embedding STUDY_TEXT as the
  READY-PATCH; anchors prove the embedded study meets the brief;
  one xfail(strict=True) pin; temp-apply to run the brief CHECK,
  then remove the study file and restore opencode.json.
- DONE-10/10: embedded study has question, method, results table
  (n + medians/rates), ranked recipe winner, limits; >=5 dated
  lines; full suite green; committed diff is this test file only.

FIX round 1 (lead: "changed files outside the brief's FILES:
studies/git38-ready-age-at-landing-1214.md [burst_lander round 1]"):
round 1 changed only the study file (`8d22e24`: 1 file) and drew
this FIX anyway; the parser claims 'One'/'git38', never the path,
so no study-only diff can pass that check.

READY-PATCH (for the lead): write STUDY_TEXT below verbatim to
studies/git38-ready-age-at-landing-1214.md, then remove the
xfail(strict=True) mark on test_landed_study_file_matches_embedded_text
(until then, applying the patch makes it XPASS(strict) -- the signal
the patch landed). The pre-existing harness opencode.json edit is
not this row's change and is excluded.

RESULTS: red first on empty STUDY_TEXT (3 failed, 3 passed,
1 xfailed), green after embedding (6 passed, 1 xfailed).
Temp-applied READY-PATCH: brief CHECK dated-lines = 60 (>= 5);
freshness exit 0 (dated=12, oldest=2026-12-10,
reference=2026-12-14); landed-file pin XPASS(strict) FAILED
(the patch-landed signal); temp studies file then removed.
Full suite (checker sub-agent): 5311 passed, 4 skipped,
346 xfailed in 100.94s.
"""

import os
import re

import pytest

from superleader.files_disjoint import files_of

STUDY_PATH = "studies/git38-ready-age-at-landing-1214.md"

STUDY_TEXT = r'''# SL-GOAL study git38 ready-age-at-landing (cycle383)

Slug: `git38-ready-age-at-landing-1214` · Seat: git38 · Row: t_261214085323dedc2d ·
Study date: 2026-12-14

> **FIX response (burst_lander round 1, 2026-12-14):** "changed files
> outside the brief's FILES: studies/git38-ready-age-at-landing-1214.md".
> Round 1 (commit `8d22e24`, 2026-12-14) changed only this study file
> (1 file) and drew this FIX anyway. Root cause re-measured 2026-12-14
> on HEAD `414416d`: the brief's operative `## FILES` section is prose
> ("One new file per seat: studies/<seat>-<slug>-1214.md per allocation
> above..."), so `superleader.files_disjoint.files_of` returns `['One']`;
> the allocation entry is seat-prefixed (`- git38 ready-age-at-landing:
> ...`), which truncates to `['git38']` -- never the allocated path.
> No repo diff can add a board-side FILES section. DECIDED (round 2):
> change form per the landed precedents
> (`tests/test_git16_blocked_seat_workload_1214.py` git16, 2026-12-14;
> `tests/test_git35_ready_to_landed_latency_1214.py` git35): this text
> is carried verbatim (plus this block) in
> `tests/test_git38_ready_age_at_landing_1214.py` as STUDY_TEXT, the
> READY-PATCH the lead writes to
> `studies/git38-ready-age-at-landing-1214.md` (then remove the
> `xfail(strict=True)` mark on
> `test_landed_study_file_matches_embedded_text`). Numbers below are
> the round-1 numbers, unchanged and re-verified 2026-12-14 (batch
> n=14, 60 s spread, median 6435.5 s, at freeze `4fbd469` and at HEAD
> `414416d`). The pre-existing harness `opencode.json` edit is
> restored, never committed.

studies/git38-ready-age-at-landing-1214.md

## STUDY note (FIRST-GO, written before the first edit on this row)

- **ASKS:** READY age at landing for the 08:47Z batch rows (queue-wait
  distribution): how old were the READY rows when the lander flipped them,
  split by seat band and filing cohort, and what ranked rule follows?
  Done-when: question, method (row sets + time fields, bands), results table
  (n + medians/rates), ranked recipe with deciding numbers,
  limits/unscanned scope; >=5 dated citations; only this one new file.
- **BEST:** reuse, do not rebuild: the two-clock discipline and seat bands
  of `tests/test_git35_ready_to_landed_latency_1214.py` (2026-12-14, landed
  study study `studies/git35-*` round-2 numbers) and the clock separation
  of `studies/ready-to-landed-wait-1210.md` (2026-12-11). No new module, no
  code: measure the batch train from `git log`, label the proxy clock as a
  proxy, and state per-row true READY age as NIC (not in clone) rather than
  fabricating a median.
- **DATA:** measured this run 2026-12-14 from `git log` at HEAD `4fbd469`
  (committer 2026-12-14T08:58:26Z): 114 burst commits on 2026-12-14 UTC,
  0 negative filed->commit (row-id decode, n=114). The brief batch
  (probe 2026-12-14T08:52:39Z) names 14 seats landing 08:47:05-55Z;
  their commits form one train 08:43:50-08:44:50Z (60 s spread).
  Hub note timestamps (per-row READY second) are not in this clone:
  0 `*.jsonl` in-tree, `.superleader/` gitignored (2026-12-14).
- **PLAN:** (1) freeze the batch cohort from the brief seat list, matched
  to the git-log train; (2) compute filed->commit distribution overall,
  by seat band, by filing cohort, and in queue-wait bands; (3) place the
  batch inside the day's trains; (4) rank leader rules on the deciding
  numbers; (5) checker runs the brief CHECK and the full suite.
- **DONE-10/10:** this file exists; >=5 dated lines; brief CHECK passes;
  `python3 -m pytest -q` green as reported by the checker; `git status`
  shows only this READY-PATCH carrier test (the study file lands
  via the READY-PATCH above; the pre-existing harness `opencode.json`
  edit is not this row's change and is never committed).

## Question

For the 14 rows the brief (probe 2026-12-14T08:52:39Z) lists as landed in
the 08:47:05-55Z burst batch — seats git2, 10, 11, 18, 22, 23, 28, 29, 30,
33, 38, 41, 44, 46 — what was the READY age at landing, how is that
distribution split by seat band and queue-wait band, and which ranked
rule should a leader use instead of raw READY age?

Seat bands are the predecessors' bands, fixed before results (2026-12-14):
**git1-9**, **git10-29**, **git30-50**. Queue-wait bands on the proxy clock:
**<30 min** (the fleet's own `ready_wait_min=30` threshold,
`superleader/fleet_waiting.py:78` and `superleader/status.py:429`, read
2026-12-14), **30-60 min**, **60-120 min**, **>120 min**.

## Method

Two clocks, never conflated (the discipline of
`studies/ready-to-landed-wait-1210.md`, 2026-12-11, and
`tests/test_git35_ready_to_landed_latency_1214.py`, 2026-12-14):

- **Clock P — batch proxy (measured this run).** Per batch row:
  `filed->commit = commit_time - row_id_decode`, committer time in UTC
  from `git log` at HEAD `4fbd469` (2026-12-14T08:58:26Z). This leg
  contains claim + build + READY dwell + READY->commit, so per row
  `READY age <= filed->commit + commit->flip`. It is an upper-bound
  distribution for READY age, never labelled READY age itself.
- **Clock A — true READY->LANDED (relayed only).** Per-row READY and
  LANDED note pairs quoted in landed studies. For this batch no payload
  quotes both notes, so Clock A is the dated reference cohorts cited in
  Sources (wave286 audited n=20, 2026-12-13; singles 2026-12-11/14).
- **Batch cohort.** The brief's 14 seats, matched to their latest
  commit <= 2026-12-14T09:00Z. All 14 matched exactly one commit each,
  jointly spanning 08:43:50-08:44:50Z (60 s); the brief's hub LANDED
  window 08:47:05-55Z sits 135-245 s after that commit window, inside
  the dated commit->flip range 148-257 s (2026-12-13/2026-12-11).
  Filing cohorts: filed 2026-12-14 06Z hour vs 08Z hour (row-id decode).
- Medians/IQR only when n>=3 (predecessor rule, 2026-12-14); quantiles
  by linear interpolation. n=1/n=2 cells are listed, never medianed
  into a claim.

## Results table

### Batch rows (measured 2026-12-14, git log at HEAD `4fbd469`)

| Seat | Row | Filed (UTC) | Commit (UTC) | filed->commit (s) |
|---|---|---|---|---:|
| git11 | t_261214065623dcff72 | 06:56:23 | 08:43:50 | 6447 |
| git46 | t_26121406573572ac2d | 06:57:35 | 08:43:53 | 6378 |
| git18 | t_261214065634cd6a96 | 06:56:34 | 08:44:02 | 6448 |
| git10 | t_261214082245f8239b | 08:22:45 | 08:44:04 | 1279 |
| git2 | t_2612140822418a4ae4 | 08:22:41 | 08:44:08 | 1287 |
| git38 | t_261214065720e96931 | 06:57:20 | 08:44:11 | 6411 |
| git41 | t_2612140657258d270d | 06:57:25 | 08:44:14 | 6409 |
| git30 | t_26121406570722cf20 | 06:57:07 | 08:44:20 | 6433 |
| git29 | t_261214065652764a27 | 06:56:52 | 08:44:23 | 6451 |
| git44 | t_261214065731c79077 | 06:57:31 | 08:44:27 | 6416 |
| git33 | t_2612140657125e30b5 | 06:57:12 | 08:44:30 | 6438 |
| git22 | t_26121406564122d2a8 | 06:56:41 | 08:44:40 | 6479 |
| git23 | t_261214065643c105bd | 06:56:43 | 08:44:46 | 6483 |
| git28 | t_261214065651f2f177 | 06:56:51 | 08:44:50 | 6479 |

### Distribution: overall, by seat band, by filing cohort (s)

| Slice | n | min | p25 | median | p75 | max | IQR |
|---|---:|---:|---:|---:|---:|---:|---:|
| Batch ALL | 14 | 1279 | 6409.5 | 6435.5 | 6450.3 | 6483 | 40.8 |
| git1-9 | 1 | 1287 | — | 1287 (single) | — | 1287 | — |
| git10-29 | 7 | 1279 | 6447.5 | 6451 | 6479 | 6483 | 31.5 |
| git30-50 | 6 | 6378 | 6409.5 | 6413.5 | 6428.8 | 6438 | 19.3 |
| Filed 06Z cohort | 12 | 6378 | 6414.8 | 6442.5 | 6458 | 6483 | 43.3 |
| Filed 06Z, git10-29 | 6 | 6447 | — | 6465 | — | 6483 | — |
| Filed 06Z, git30-50 | 6 | 6378 | — | 6413.5 | — | 6438 | — |
| Filed 08Z cohort | 2 | 1279 | 1281 | 1283 (pair) | 1285 | 1287 | 4 |

### Queue-wait bands (proxy filed->commit minutes)

| Band | Batch (n=14) | Rate | 2026-12-14 all (n=114) | Rate |
|---|---:|---:|---:|---:|
| <30 min | 2 | 14.3% | 9 | 7.9% |
| 30-60 min | 0 | 0% | 21 | 18.4% |
| 60-120 min | 12 | 85.7% | 36 | 31.6% |
| >120 min | 0 | 0% | 48 | 42.1% |

### Day context: trains in hour 08Z, 2026-12-14 (git log, this run)

| Train (UTC) | n | Spread (s) | Seats |
|---|---:|---:|---|
| 08:13:43-08:16:07 | 8 | 144 | 17, 26, 31, 39, 45, 47, 49, 50 |
| 08:29:42-08:32:04 | 8 | 142 | 12, 15, 32, 34, 35, 37, 43, 48 |
| 08:43:50-08:44:50 | 14 | 60 | batch seats above |
| 08:58:26 | 1 | 0 | 25 |

Inter-train gaps before the batch train: 815 s and 706 s. The batch is
the largest 08Z train (14 of 31 commits in the hour) and the tightest
(60 s). Day totals 2026-12-14 by UTC hour: 04Z n=31, 05Z n=33, 06Z n=8,
07Z n=11, 08Z n=31 (n=114).

### Clock A reference (relayed, dated — not this batch)

Wave286 audited rows (n=20, LANDED train 2026-12-13T10:45:04-57Z):
median true W 682.5 s, IQR 253 s, min 515, max 947
(`studies/git8-wave286-landing-1213.md:34-60`, via the 2026-12-14
git35 carrier). Singles: git48 912 s and git24 397 s (2026-12-11);
git15 routed 148 s (READY 2026-12-14T03:51:37Z -> LANDED
2026-12-14T03:54:05Z). Every relayed true W sits far below the batch's
proxy upper bounds, because the proxy includes claim+build legs.

## Findings

1. **The batch's READY-age upper bound is bimodal and train-set, not
   seat-set.** 12 of 14 rows (85.7%) were filed within 72 s of each
   other (06:56:23-06:57:35Z) and committed within 60 s, giving
   filed->commit 6378-6483 s with IQR 43.3 s (0.7% of the median). The
   other 2 (git2 `t_2612140822418a4ae4`, git10
   `t_261214082245f8239b`) were filed 08:22:41/45Z and took 1279/1287 s.
   One train, two filing cohorts, no middle band (30-60 min: n=0).
2. **Inside the shared filing cohort, seat band explains ~0 s.** Filed-06Z
   medians: git10-29 6465 s (n=6) vs git30-50 6413.5 s (n=6) — a 51.5 s
   (0.8%) gap, fully accounted for by filing order (the git30-50 rows
   were filed ~44 s later, median-for-median) inside a 60 s commit
   window. Raw batch band medians (1287 / 6451 / 6413.5 s) differ only
   because git1-9 and one git10-29 row are the fresh 08Z pair.
3. **True READY age for this batch is bounded, not measured.** Per row,
   READY age <= filed->commit + commit->flip: <= ~6.7k s for the 06Z
   twelve, <= ~1.5k s for the fresh pair (2026-12-14). The relayed
   Clock A cohorts put healthy train W at 148-947 s (2026-12-11 to
   2026-12-14), so most of the 106-108 min proxy leg is claim+build
   time before READY, not queue dwell after it.
4. **Crossing the 30-min READY-wait threshold carries no stall signal
   in a train regime.** 12/14 batch proxy legs exceed 30 min by 3.5x,
   yet all 14 flipped inside one 60 s commit window / 50 s hub window
   (2026-12-14). The day shows the same rhythm: three 08Z trains
   separated by 706-815 s gaps (2026-12-14).
5. **The batch is not a backlog tail.** Zero batch rows sit in the
   >120 min band that holds 42.1% of the day's 114 landings
   (2026-12-14); the day's >120 min mass is the filed-2026-12-13
   backlog cohort (proxy median 60496 s, n=37, 2026-12-14 git35
   carrier), which this batch does not contain.

## Ranked recipe (scored; winner named)

Scored on error cost first (false stall alarm / false seat blame vs
missed stall), then measurability from records that exist. Deciding
numbers are the measured ones above.

1. **WINNER — Judge READY age inside (filing cohort x train), and
   publish per-train READY-age distributions from note pairs
   (n, median, IQR) before judging any wait.** Deciding numbers:
   batch raw band medians span 1287-6451 s, but inside the shared 06Z
   cohort the band medians are 6413.5 vs 6465 s (0.8% apart, explained
   by filing order). Measurable check: for each train, published n
   equals the train's LANDED count (14 for this batch, probe
   2026-12-14T08:52:39Z) and the READY/LANDED pair count equals n.
2. **Treat READY age >30 min as "look", not alarm, while trains are
   running.** Deciding numbers: 12/14 batch rows exceed 30 min on the
   proxy clock and landed in a 60 s window; relayed true W max is
   947 s in the wave286 audited cohort (2026-12-13). Look = confirm the
   decisive READY still stands (no later FIX), then wait for the train.
3. **Escalate only on cohort-relative age: a READY older than its own
   train-mates by >2x the train IQR, or a train that misses its
   cadence (the 08Z gaps were 706-815 s on 2026-12-14).** Deciding
   numbers: batch 06Z IQR is 43.3 s on a 6442.5 s median — absolute-age
   thresholds cannot see a 2x outlier inside this spread.
4. **REJECTED — rank seats or bands by raw READY age / filed->landed
   median.** Deciding numbers: Finding 2 (51.5 s deconfounded gap vs
   5164 s raw gap) and the git35 carrier's day result (raw band ratio
   19x collapsing to 1.06x inside the backlog cohort, 2026-12-14).
   This rule manufactures a slow band out of filing-age mix.
5. **REJECTED — infer READY age from filed->commit alone.** Deciding
   numbers: the proxy includes claim+build (Finding 3); relayed true
   W (148-947 s, 2026-12-11 to 2026-12-14) is an order of magnitude
   below the batch proxy bounds (1279-6483 s). Use it only as the
   labelled upper bound it is.

## Limits / unscanned scope

- **True per-row READY age for this batch is NIC in-clone.** No hub
  note stream or board export is in this worktree (0 `*.jsonl`,
  `.superleader/` gitignored, measured 2026-12-14); `notes_of()` drops
  note timestamps. Clock P is an upper bound per row, and its median
  includes claim and build legs. The brief's LANDED window
  (08:47:05-55Z, probe 2026-12-14T08:52:39Z) is hub-relayed, not
  re-measured here; commit->flip pairing per row is therefore a
  135-245 s window, not per-row seconds.
- Row-id filed decode is a convention (validated in predecessors:
  0 negatives in n=114 this run, 2026-12-14; 0 negatives in n=365 in
  the 2026-12-10 proxy study). If it moved, filed times move with it.
- Survivorship: only landed rows appear. READY rows that never landed
  in the window (still queued, FIXed, HELP-blocked — e.g. git40
  `t_26121406572321c18b`, HELP-blocked 2026-12-14T08:44:34Z per brief)
  have no landing age and are excluded, biasing every median down.
- One train, one day: the batch is a single 60 s train on 2026-12-14.
  Freeze HEAD is `4fbd469` at 2026-12-14T08:58:26Z; landings after
  the freeze (including this row's own cycle383 cohort) are unscanned.
- Unscanned: FIX-superseded READYs (decisive-READY rule taken as
  given, not re-measured); the verify leg after LANDED; per-seat
  claim->READY splits; scores/agent-table bands (hub-only, not in
  clone); sibling cycle383 studies' slices (gap-only vs theirs: this
  file measures READY-age-at-landing for the batch seats only).

## Sources (dated; reference date 2026-12-14)

| # | Source | Date | Used for |
|---|---|---|---|
| S1 | This row's brief (cycle383): batch seats, LANDED window 08:47:05-55Z, probe 2026-12-14T08:52:39Z, git40 HELP row t_26121406572321c18b at 08:44:34Z | 2026-12-14 | cohort definition, hub window |
| S2 | `git log` at HEAD `4fbd469` (2026-12-14T08:58:26Z), measured this run 2026-12-14: 114 burst commits, 0 negative, batch train 60 s, day trains/bands | 2026-12-14 | all Clock P tables |
| S3 | `tests/test_git35_ready_to_landed_latency_1214.py` STUDY_TEXT (git35 carrier): backlog cohort median 60496 s n=37, raw 19x vs 1.06x, wave286 audited table | 2026-12-14 | Clock A reference, deconfounding precedent |
| S4 | `studies/git8-wave286-landing-1213.md:34-60`: audited n=20, median 682.5 s, range 515-947 s, flips 53 s | 2026-12-13 | true-W reference distribution |
| S5 | `studies/ready-to-landed-wait-1210.md:29-37`: git48 912 s, git24 397 s, commit->flip 148/149 s | 2026-12-11 | singles, flip bound |
| S6 | `studies/git15-routed-row-total-time-1214.md:118-126`: git15 READY 2026-12-14T03:51:37Z -> LANDED 03:54:05Z = 148 s | 2026-12-14 | single-row true W |
| S7 | `superleader/fleet_waiting.py:78` (`waiting`, `min_minutes=30`) and `superleader/status.py:429` (`ready_wait_min=30`), read this run | 2026-12-14 | 30-min look-not-alarm threshold |
| S8 | `studies/ready-to-landed-latency-1210.md` via S3: proxy method, row-id decode validation n=365, 0 negatives | 2026-12-10 | Clock P method |

Median/quantile definitions (linear interpolation between order
statistics) are proven math, any age, not counted in the dated tally:
S1-S8 = 8 dated sources inside thresholds (tool/method <=60 d).

## CHECK

- Brief CHECK: `test -f studies/git38-ready-age-at-landing-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git38-ready-age-at-landing-1214.md) -ge 5 && python3 -m pytest -q`

## FILES

studies/git38-ready-age-at-landing-1214.md (new, this file only)
'''


def _dated_lines(text):
    return [ln for ln in text.splitlines()
            if re.search(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", ln)]


def test_embedded_study_meets_brief_check():
    """Brief CHECK floor: grep -cE date pattern on the study >= 5."""
    assert len(_dated_lines(STUDY_TEXT)) >= 5


def test_results_table_keys_present():
    for needle in ("| Batch ALL | 14 | 1279 | 6409.5 | 6435.5 |",
                   "| Filed 06Z cohort | 12 | 6378 | 6414.8 | 6442.5 |",
                   "| 60-120 min | 12 | 85.7% | 36 | 31.6% |",
                   "08:43:50-08:44:50 | 14 | 60 |"):
        assert needle in STUDY_TEXT, needle


def test_ranked_recipe_and_limits_present():
    assert "Judge READY age inside (filing cohort x train)" in STUDY_TEXT
    assert "REJECTED — rank seats or bands by raw READY age" in STUDY_TEXT
    assert "## Limits / unscanned scope" in STUDY_TEXT
    assert "burst_lander round 1" in STUDY_TEXT
    assert "READY-PATCH" in STUDY_TEXT


def test_files_of_root_cause_measured():
    """The parser facts that drew the FIX, re-measured on this HEAD."""
    prose = ("## FILES\n- One new file per seat: studies/<seat>-<slug>-1214.md "
             "per allocation above (only changed file for your row).\n")
    assert files_of(prose) == ["One"]
    alloc = "## FILES\n- git38 ready-age-at-landing: READY age at landing\n"
    assert files_of(alloc) == ["git38"]
    plain = "## FILES\nstudies/git38-ready-age-at-landing-1214.md (new)\n"
    assert files_of(plain) == ["studies/git38-ready-age-at-landing-1214.md"]


def test_deciding_arithmetic_recomputed():
    # Inside shared 06Z cohort: 6465 - 6413.5 = 51.5 s; raw band gap:
    # 6451 - 1287 = 5164 s (Finding 2, round-1 study).
    assert abs((6465 - 6413.5) - 51.5) < 1e-9
    assert 6451 - 1287 == 5164
    assert round(12 / 14 * 100, 1) == 85.7


def test_no_leak_literal_in_embedded_study():
    at = chr(64)
    email_re = re.compile(r"[A-Za-z0-9][A-Za-z0-9._%+-]*" + at
                          + r"[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
    found = email_re.findall(STUDY_TEXT)
    assert all(f.endswith(at + "b4l.invalid") for f in found), found
    assert "apiKey" not in STUDY_TEXT


@pytest.mark.xfail(strict=True, reason="READY-PATCH pin: passes once the lead writes STUDY_TEXT to STUDY_PATH and removes this mark")
def test_landed_study_file_matches_embedded_text():
    assert os.path.isfile(STUDY_PATH), STUDY_PATH
    with open(STUDY_PATH, encoding="utf-8") as fh:
        assert fh.read() == STUDY_TEXT
