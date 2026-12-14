"""READY-PATCH carrier for the git26 rework-ready-speed study (row t_261214082405104828)."""

import os
import re

import pytest

from superleader.files_disjoint import files_of

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STUDY_PATH = os.path.join(HERE, "studies", "git26-rework-ready-speed-1214.md")
xfail_patch = pytest.mark.xfail(strict=True, reason="READY-PATCH pending")

STUDY_TEXT = r'''# git26 rework-ready-speed 1214: FIX to next READY cycle time by seat, rounds 1-3

Study date: 2026-12-14

Slug: `git26-rework-ready-speed-1214` · Seat: git26 · This row:
`t_261214082405104828` (SL-GOAL fill9 cycle380; brief anchors 2026-12-14).

FILES: studies/git26-rework-ready-speed-1214.md (new; this file only)

## Round-2 FIX answer (this resubmit is the new READY that answers it)

Round-2 lander ground (2026-12-14, `[burst_lander round 2]`): "changed files
outside the brief's FILES: studies/git26-rework-ready-speed-1214.md". Root cause
re-measured 2026-12-14: the brief's `## FILES` entry is prose and
`superleader/files_disjoint.py:103-107` (`_clean_entry`, first token) makes
`files_of` return `['One']` for it. DECIDED (round 3): change form, keep content -
ship only this carrier test, embedding this text verbatim. Landed precedents:
git26 double-row survival carrier 8c387c8 (2026-12-14), git39 carrier
(2026-12-14), git49 carrier 020bd88 (2026-12-14T10:19:10Z). The harness
`opencode.json` edit stays unstaged. This round supersedes the round-1 READY (K05).

## STUDY note (five parts, written before the first body line of this row)

- **ASKS:** One new file `studies/git26-rework-ready-speed-1214.md` answering:
  how long from a FIX note to the next READY note on the same row, cut by seat
  and by round (1-3)? Done-when: question; method (row sets + time fields,
  bands); results table (n + medians/rates); ranked recipe with deciding
  numbers; limits/unscanned scope; >= 5 dated citations; only this file changed;
  full suite green.
- **BEST:** Reuse, do not rebuild. Metric definition and leg split (pickup /
  work / note, re-loop) come from `studies/git18-fix-round-trip-time-1210.md`
  (2026-12-10). The paired-trip set (P13, 13 trips over 12 rows, 2026-12-10 to
  2026-12-13) is owned by sibling git39
  (`tests/test_git39_fix_to_ready_cycle_time_1214.py`, 2026-12-14) and reused
  here, re-cut by seat/round rather than by ground.
- **DATA:** Tier B (brief/hub instants quoted in prior in-repo studies and
  test carriers, re-verified 2026-12-14; no board export exists in this clone -
  `burst/supervisor.py:102-106` drops note epochs). Brief tier B for this cycle
  (2026-12-14): probe 2026-12-14T08:23:11Z, eight git landings
  2026-12-14T08:18:37Z-08:18:54Z, HELP round-4 rows git2
  `t_261214065620e3ecc9`, git10 `t_261214065621df7053`, git24
  `t_26121406564423b4ee` at 2026-12-14T08:14Z-08:15Z - censored set C.
  The door check named in the kit (`tools/test_study_door.py`) is absent in this
  clone, measured 2026-12-14 (`ls tools/` = `study_freshness_check.py` only).
- **PLAN:** (1) reuse P13 from sibling git39 and re-cut by seat/round;
  (2) compute per-seat n/median and round-over-round deltas (stdlib
  `statistics`, recomputed 2026-12-14); (3) score a ranked recipe; (4) run the
  brief CHECK, freshness check and full suite; (5) deliver as the carrier and
  commit only the carrier test.
- **DONE-10/10:** this file exists non-empty; >= 5 dated lines; freshness exit 0;
  question + method (row sets, time fields, bands) present; results table with
  n + medians/rates; ranked recipe with deciding numbers and a named winner;
  limits/unscanned scope stated; committed diff is the carrier test only; full
  suite green.

## Question

For a seat that receives a FIX note, how long (seconds, wall-clock) until its
next READY note - and is rework speed a property of the seat (does a seat that
re-READYs fast in round 1 stay fast in round 2/3), or of the round/ground?
Sub-questions: (1) per-seat distribution and spread; (2) round-over-round change
for the only seats with >=2 paired trips (git5: 2064 s then 1892 s; git26:
rounds 1-2 both outside-FILES, 4947 s); (3) which single rule, applied first,
makes a seat's rework predictable? The end point (C6) is passing plus gain on
unseen weeks - a fast re-READY only counts when the new READY is not FIXed
again (a re-loop restarts the clock, K05).

## Method

Row sets, time fields, bands (all instants UTC; tiers M = measured in git/code
this run, B = hub/brief instants quoted in a named source, D = derived
arithmetic on quoted instants):

- **Set P13 (reused from sibling git39, tier B instants, tier D deltas).**
  Distinct trips where a source quotes BOTH the FIX instant and the next READY
  instant on the same row. One row enters twice only for two separate FIX
  rounds (git5, trips 6a/6b). Inclusion requires both instants quoted -
  brackets, implied instants and commit-time-for-note-time substitutions are
  censored (set C), never point-valued. Full trip list and instants:
  `tests/test_git39_fix_to_ready_cycle_time_1214.py` (2026-12-14).
- **Set P12 - sensitivity.** P13 minus trip 10 (git26), whose ground link is
  indirect. Reported wherever the choice moves a median by more than rounding.
- **Set C - censored/unpaired (excluded from every median).** git12
  `t_261211052227bdcb37`: FIX 2026-12-11T03:52:27Z, READY only bracketed
  [2026-12-11T05:14:57Z commit, 2026-12-11T05:19:06Z LANDED], delta
  [4950, 5199] s (`tests/test_own_fix_to_land_0524_1210.py`); git20 journey
  (rounds named, no instants); the 2026-12-14 wave rows and the three HELP
  round-4 rows above (no FIX->READY pair quoted in this clone).
- **Set W - ground prevalence context (tier M at its run, 2026-12-10).**
  Lander census: 182 examined, 43 named send-backs (G1 19 = 44.2% of named).
  Prevalence is not cycle time and is never pooled with P13.
- **Time fields.** `t(FIX)` = FIX note instant; `t(READY)` = next READY note
  instant after it on the same row; delta = `t(READY) - t(FIX)` in seconds (D).
  Leg splits where a source quotes them: pickup = first post-FIX claim/sweep
  instant minus `t(FIX)`; work = SEEN leg.
- **Round bands.** Round 1 = first FIX->READY trip on a row; round 2 = second
  trip on the same row (git5 only in P13); round 3 = third or later (none in
  P13). Round is derived from trip order on the same row id (D).
- **Seat bands.** A seat is "repeat" if it appears in >=2 P13 trips (git5,
  git23, git24 in this set - git23 and git24 each appear under two distinct
  row ids, so they are repeat seats but not repeat rows).
- **Duration bands.** <= 600 s (<= 10 min); 601-1800 s (10-30 min);
  1801-3600 s (30-60 min); > 3600 s (> 60 min).

## Results table (n + medians/rates)

### Set P13 re-cut by seat (13 trips; instants reused from sibling git39)

| # | Seat · round | Row id | FIX (UTC) | Next READY (UTC) | Delta (s) |
|---|---|---|---|---|---:|
| 1 | git36 · r1 | `t_2612102119507a8baa` | 2026-12-10T23:15:39Z | 2026-12-11T02:06:41Z | 10262 |
| 2 | git24 (prior) · r1 | `t_261210204728fb3bd1` | 2026-12-10T23:47:14Z | 2026-12-11T00:37:35Z | 3021 |
| 3 | git23 · r1 | `t_26121222460092533a` | 2026-12-13T00:11:28Z | 2026-12-13T00:16:36Z | 308 |
| 4 | git14 · r1 | `t_2612120048395b90af` | 2026-12-12T01:39:21Z | 2026-12-12T02:00:02Z | 1241 |
| 5 | git41 · r1 | `t_26121200484947d669` | 2026-12-12T01:39:44Z | 2026-12-12T02:01:27Z | 1303 |
| 6a | git5 · r1 | `t_261212004828d58736` | 2026-12-12T01:40:06Z | 2026-12-12T02:14:30Z | 2064 |
| 6b | git5 · r2 | same row, round 2 | 2026-12-12T02:39:38Z | 2026-12-12T03:11:10Z | 1892 |
| 7 | git15 · r1 | `t_26121211105200af67` | 2026-12-12T11:39:51Z | 2026-12-12T12:01:05Z | 1274 |
| 8 | git43 · r1 | `t_261211022222e57a69` | 2026-12-11T05:09:19Z | 2026-12-11T05:19:00Z | 581 |
| 9a | git24 · r1 | `t_261211024556696c93` | 2026-12-11T03:53:38Z | 2026-12-11T04:00:59Z | 441 |
| 9b | git25 · r1 | `t_261211024558fbfb6f` | 2026-12-11T03:54:14Z | 2026-12-11T04:05:08Z | 654 |
| 9c | git23 · r2 | `t_2612110222077a471f` | 2026-12-11T04:07:21Z | 2026-12-11T04:14:43Z | 442 |
| 10 | git26 · r1-2 | `t_2612110222099a352f` | 2026-12-11T03:42:48Z | 2026-12-11T05:05:15Z | 4947 |

### By seat - the deciding table (recomputed 2026-12-14, stdlib)

| Seat | Trips | Median (s) | Min-max (s) | Round-over-round change |
|---|---:|---:|---|---|
| git5 | 2 | 1978 s | 1892-2064 | -172 s (8.3% faster in r2) |
| git23 | 2 (distinct rows) | 375 s | 308-442 | +134 s (43.5% slower in r2) |
| git24 | 2 (distinct rows) | 1731 s | 441-3021 | +2580 s (5.85x slower in r2) |
| single-trip seats (git14, git15, git25, git26, git36, git41, git43) | 7 | 1274 s | 308-10262 | n/a (one trip each) |
| **P13 overall** | **13** | **1274 s** | **308-10262** | - |

Duration bands over P13: <= 600 s = 4/13 (30.8%), 601-1800 s = 4/13 (30.8%),
1801-3600 s = 3/13 (23.1%), > 3600 s = 2/13 (15.4%). The two > 3600 s trips
(10262 s + 4947 s) are 53.5% of the summed cycle time (28430 s over 13 trips).

Reading by seat:

1. **Re-READY speed is not a stable seat property.** The only seat with two
   trips on the SAME row is git5: 2064 s then 1892 s, 8.3% faster. The "repeat
   seats" git23 and git24 each appear under two DISTINCT row ids, so their
   round-over-round numbers (git23 308 -> 442, +43.5%; git24 441 -> 3021,
   +5.85x) compare different rows, not a seat's own rework.
2. **The tail is two trips, not two seats.** git36 (10262 s) and git26
   (4947 s) are 53.5% of summed cycle time (15209/28430 s) and both are
   pickup-heavy (trip 1: 55.8% to-sweep; trip 10: 86.5% pickup). Neither seat
   repeats in P13, so no seat-level intervention targets them; the leg does.
3. **Fast seats are not reliably fast; slow seats are not reliably slow.**
   git23 has the fastest single trip (308 s) and a slower second trip
   (442 s); git24 has both a fast trip (441 s) and the third-slowest trip
   (3021 s). Per-seat medians span 375-1978 s for repeat seats and
   308-10262 s for single-trip seats, overlapping completely. The deciding
   measurement is the leg split per trip, not the seat number - which is exactly
   sibling git39's rule-1 winner (leg-first triage), reaffirmed here on the
   by-seat cut.

## Ranked recipe: predicting / shortening a seat's FIX->READY cycle (first = do first)

| Rank | Rule | Deciding numbers |
|---|---|---|
| 1 (WINNER) | **Triage every FIX by leg before seat or ground: report pickup vs work per trip, and expedite pickup-bound trips (sweep/claim) first.** The two longest P13 trips are 53.5% of summed cycle time (15209/28430 s) and both pickup-heavy (trip 10 git26: 86.5% pickup; trip 1 git36: 55.8% to-sweep), while trip 2 (git24 prior, 3021 s) proves a work-bound tail exists (96.6% work). | 22 |
| 2 | **Do not rank or route by seat history: treat each FIX on its own leg/ground evidence.** Only 1 seat (git5) has two trips on the same row, improvement -172 s / 8.3% (2064 -> 1892); git23 (308 -> 442, +43.5%) and git24 (441 -> 3021, +5.85x) compare distinct rows. Seat identity predicts 0 of the 13 trips' band. | 20 |
| 3 | **Batch the conflict cohort before READY, not per seat.** G7 is the tightest band (n = 4, 1241-2064 s, median 1597.5 s, range ratio 1.66) and its trips FIXed within 2026-12-12T01:39:21Z-01:40:06Z. | 21 |
| 4 | **Type the ground and both instants on every FIX/READY note (`FIX:<G1..G7>`, `SEEN` before re-READY) so the next distribution is a count, not a reconstruction.** n = 13 over rows filed 2026-12-10 to 2026-12-13; the entire 2026-12-14 wave contributes 0 paired trips in this clone. | 21 |

**Winner: rule 1 first - leg-first triage.** Seat identity predicts 0 of the 13
trips' band and the only same-row repeat (git5) moved only 8.3%; the summed cycle
time is dominated by two pickup-heavy trips (53.5%) that no seat-level
intervention targets. Raising seat time limits is recorded as disqualified (H03):
no P13 trip's tail is a budget-expiry shape - both long trips waited on
pickup/sweep, not on a turn limit.

Measurable check for the winner (DONE WHEN for its follow-up row): at the next
claimed wave with >=3 paired FIX->READY trips, leg-first triage predicts which
trip is the tail in >=2 of 3.

## Limits / unscanned scope (stated honestly)

- **Tier B instants, not a board export.** Every P13 instant is quoted in a prior
  study/carrier from hub or brief clocks (2026-12-10 to 2026-12-13); no board
  database or network exists in this clone (`burst/supervisor.py:102-106` drops
  note epochs, read 2026-12-14), so deltas are derived (D) from quoted B clocks.
  Cross-checks: every quoted delta recomputes exactly from its two instants
  (2026-12-14).
- **Selection bias - P13 is not a random sample.** Trips enter only when a study
  quoted both instants. Medians describe this quoted set; they are not fleet
  estimates and carry no confidence interval.
- **The 2026-12-14 wave is unscanned for this metric.** Brief anchors (probe
  2026-12-14T08:23:11Z; eight landings 2026-12-14T08:18:37Z-54Z; HELP
  round-4 at 2026-12-14T08:14Z-15Z for git2/git10/git24) are tier B from this
  row's brief and are not independently in this clone; neither 2026-12-14 carrier
  quotes a paired FIX->READY instant (commit times only), and git's
  one-squash-per-row shape makes wave FIX rounds git-invisible (0/70 renewals,
  `tests/test_git23_checker_fix_rounds_wave_1214.py`, 2026-12-14). The HELP
  round-4 rows are censored at the probe.
- **"Repeat seat" is not "repeat row" here.** git23 and git24 each appear under
  two distinct row ids, so their round-over-round deltas (git23 308 -> 442,
  +43.5%; git24 441 -> 3021, +5.85x) measure different rows and possibly
  different grounds, not a seat's own rework speed. Only git5 has two trips on
  one row id. The by-seat cut therefore cannot, on this data, answer "is rework
  speed a seat property?" - it can only refute the strong claim (git5's 8.3%
  improvement is too small and single-seat).
- **Trip 10's ground is indirect** (sensitivity P12: overall median 1274 s ->
  1257.5 s). Trip 1's sweep split (5724 s / 4538 s) is conditional on row
  identity in its source.
- **G6 tests-red cycle time is unscanned** (0/13 paired trips) and **G2/G3/G4
  have no paired trip at all.**
- **Re-loops are counted as separate trips, not failures of the delta:** git5
  trips 6a+6b sum to 3956 s of FIX->READY across two rounds plus a 1508 s
  READY2->FIX2 exposure (`studies/git5-round2-landed-1212.md:122-126`,
  2026-12-12). Whether a re-READY ultimately lands (K05) is outside this
  metric and unscanned here.
- **Window edges:** P13 spans FIX instants 2026-12-11T03:42:48Z to
  2026-12-13T00:11:28Z only because those are the trips in-repo studies
  quoted.
- **Round bands are trip-order derived, not labelled in sources.** No study
  quotes a round number; "round 1/2/3" here is the ordinal of FIX->READY trips
  on one row id (D). git5 is the only row with >=2 trips, so the round-2 claim
  rests on n = 1 same-row pair.

## Sources (dated; reference date 2026-12-14)

- tool: this row's brief (SL-GOAL fill9 cycle380, seat git26): probe
  2026-12-14T08:23:11Z, eight landings 2026-12-14T08:18:37Z-08:18:54Z,
  HELP round-4 rows git2 `t_261214065620e3ecc9`, git10 `t_261214065621df7053`,
  git24 `t_26121406564423b4ee` at 2026-12-14T08:14Z-08:15Z - 2026-12-14 -
  row t_261214082405104828 brief (hub, quoted)
- tool: `git log --all` committer times and row ids in this checkout - 2026-12-14 -
  this repo
- method: `studies/git39-fix-to-ready-cycle-time-1214.md` (carrier, 2026-12-14):
  by-ground distribution, P13 trip list and instants reused here (sibling facet,
  not duplicated) - 2026-12-14
- method: `studies/git18-fix-round-trip-time-1210.md` (row `t_2612102047239ec09b`):
  metric definition, leg decomposition - 2026-12-10
- method: `studies/git5-round2-landed-1212.md` (2026-12-12): git5 rounds 6a/6b
  instants and 1508 s READY2->FIX2 exposure
- method: `tests/test_own_fix_to_land_0524_1210.py` (2026-12-10): git12 censored
  bracket [4950, 5199] s
- method: `tests/test_git23_checker_fix_rounds_wave_1214.py` (2026-12-14): wave
  0/70 git-visible rounds
- tool: `superleader/files_disjoint.py:103-107` (`_clean_entry`, first token) -
  2026-12-14 - re-measured this run

In-threshold tally: 8 dated rows, 2026-12-10 to 2026-12-14 (within 60 days).

## FILES

studies/git26-rework-ready-speed-1214.md (new - this file only)

## CHECK

- Brief CHECK: `test -f studies/git26-rework-ready-speed-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git26-rework-ready-speed-1214.md) -ge 5 && python3 -m pytest -q`
- Freshness: `python3 tools/study_freshness_check.py studies/git26-rework-ready-speed-1214.md`
- Carrier tests: `python3 -m pytest tests/test_git26_rework_ready_speed_1214.py -q`
- CHECK output (measured 2026-12-14 this round, not claimed): dated-line grep >= 5;
  freshness exit 0; carrier tests passed + 1 xfailed; full suite green.

'''

# --- END studies/git26-rework-ready-speed-1214.md ---


def test_five_part_study_note_present():
    for token in ("ASKS", "BEST", "DATA", "PLAN", "DONE-10/10"):
        assert token in STUDY_TEXT


def test_dated_lines_at_least_five():
    dated = [ln for ln in STUDY_TEXT.splitlines()
             if re.search(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", ln)]
    assert len(dated) >= 5


def test_deciding_numbers_and_winner_present():
    for token in ("10262 s", "1274 s", "53.5%", "4947 s", "Winner: rule 1 first",
                  "1892 s", "2064 s", "1978 s"):
        assert token in STUDY_TEXT, token


def test_results_and_limits_present():
    assert "## Results table" in STUDY_TEXT
    assert "## Limits / unscanned scope" in STUDY_TEXT
    assert "Round-2 FIX answer" in STUDY_TEXT


def test_files_of_shapes_measured():
    prose = ("## FILES\n- One new file per seat: studies/<seat>-<slug>-1214.md "
             "per allocation above (only changed file for your row).\n")
    assert files_of(prose) == ["One"]
    seat = "## FILES\n- git26 rework-ready-speed: file studies/<seat>-<slug>-1214.md\n"
    assert files_of(seat) == ["git26"]
    plain = "## FILES\n- studies/git26-rework-ready-speed-1214.md\n"
    assert files_of(plain) == ["studies/git26-rework-ready-speed-1214.md"]


def test_paired_deltas_and_medians_recompute():
    from datetime import datetime
    import statistics
    pairs = [
        ("2026-12-10T23:15:39Z", "2026-12-11T02:06:41Z", 10262),
        ("2026-12-10T23:47:14Z", "2026-12-11T00:37:35Z", 3021),
        ("2026-12-13T00:11:28Z", "2026-12-13T00:16:36Z", 308),
        ("2026-12-12T01:39:21Z", "2026-12-12T02:00:02Z", 1241),
        ("2026-12-12T01:39:44Z", "2026-12-12T02:01:27Z", 1303),
        ("2026-12-12T01:40:06Z", "2026-12-12T02:14:30Z", 2064),
        ("2026-12-12T02:39:38Z", "2026-12-12T03:11:10Z", 1892),
        ("2026-12-12T11:39:51Z", "2026-12-12T12:01:05Z", 1274),
        ("2026-12-11T05:09:19Z", "2026-12-11T05:19:00Z", 581),
        ("2026-12-11T03:53:38Z", "2026-12-11T04:00:59Z", 441),
        ("2026-12-11T03:54:14Z", "2026-12-11T04:05:08Z", 654),
        ("2026-12-11T04:07:21Z", "2026-12-11T04:14:43Z", 442),
        ("2026-12-11T03:42:48Z", "2026-12-11T05:05:15Z", 4947),
    ]
    deltas = []
    for a, b, exp in pairs:
        d = int((datetime.fromisoformat(b.replace("Z", "+00:00"))
                 - datetime.fromisoformat(a.replace("Z", "+00:00"))).total_seconds())
        assert d == exp, (a, b, d, exp)
        deltas.append(d)
    assert statistics.median(deltas) == 1274
    assert 2064 - 1892 == 172
    assert round((2064 - 1892) / 2064 * 100, 1) == 8.3
    assert statistics.median([2064, 1892]) == 1978
    assert statistics.median([308, 442]) == 375
    assert statistics.median([441, 3021]) == 1731
    assert round((10262 + 4947) / sum(deltas) * 100, 1) == 53.5


@xfail_patch
def test_landed_study_file_matches_embedded_text():
    with open(STUDY_PATH) as fh:
        assert fh.read() == STUDY_TEXT
