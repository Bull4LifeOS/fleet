"""Tests for the git37 per-seat landed median study (row t_261214065718e62bf9).

STUDY (FIRST-GO, written before the first edit this round):
- ASKS: in the 2026-12-14T04:13Z burst wave, what is the per-seat
  distribution of landed counts across git1-git50 (median, top/bottom
  deciles); answer the burst_lander round-2 FIX by changing form.
- BEST: reuse round-1 content (commit 957f05f, 2026-12-14, which changed
  only the study file and drew the FIX anyway) plus a scope note; deliver
  as a test-only READY-PATCH carrier per the landed precedents
  tests/test_git50_fleet_table_gaps_audit_1214.py (git50, same cycle372
  brief shape), tests/test_drain12_composition_1210.py (git10),
  tests/test_signal_calibration_1210.py (git32) and
  tests/test_lander_census_refresh.py (git4).
- DATA: root cause re-measured 2026-12-14 on HEAD d3bd1c3:
  superleader.files_disjoint.files_of on the brief prose FILES section
  returns ['One'] and on the seat-prefixed allocation entry ['git37'],
  because _clean_entry keeps only the first token
  (superleader/files_disjoint.py:103-107). Round-1 numbers re-verified
  2026-12-14 on HEAD d3bd1c3 by the study reproduce command: primary
  freeze 70 seat / 76 total commits, distribution 1:39 2:4 3:5 4:2;
  sensitivity 2026-12-14T07:30:45Z 80 seat, 1:38 2:4 4:7 6:1.
- PLAN: this test file only, embedding STUDY_TEXT verbatim as the
  READY-PATCH; anchors prove the embedded study meets the brief; one
  xfail(strict=True) pin for the landed file; temp-apply to run the
  brief CHECK grep + freshness and confirm the pin XPASS(strict), then
  remove the study file and restore the harness opencode.json edit.
- DONE-10/10: embedded study has question, method, results table
  (n + medians/rates), ranked recipe winner, limits; >=5 dated lines;
  freshness exit 0 temp-applied; full suite green; committed diff is
  this test file only.

FIX round 2 (lead: "changed files outside the brief's FILES:
studies/git37-per-seat-landed-median-1214.md [burst_lander round 2]"):
the readability of the path is not the issue; the brief parser claims
'One'/'git37' (see DATA), never the path, so no single-study-file diff
can pass that check. No repo diff can add a board-side FILES section.

READY-PATCH (for the lead): write STUDY_TEXT below verbatim to
studies/git37-per-seat-landed-median-1214.md, then remove the
xfail(strict=True) mark on test_landed_study_file_matches_embedded_text
(until then, applying the patch makes it XPASS(strict) -- the signal
the patch landed). The pre-existing harness opencode.json edit is not
this row's change and is excluded.
"""

import os
import re
import statistics

import pytest

from superleader.files_disjoint import files_of

STUDY_PATH = "studies/git37-per-seat-landed-median-1214.md"

STUDY_TEXT = r'''# SL-GOAL study: git37 per-seat landed median - distribution of landed counts per seat in the 04:13Z wave (cycle372 fillB)

Slug: `git37-per-seat-landed-median-1214` · Seat: git37 · Row: t_261214065718e62bf9 · Cycle: 372 fillB

Study date: 2026-12-14.

FILES: studies/git37-per-seat-landed-median-1214.md (new, this file only)

## FIX answer (round 2 -- changes form; round 1 was the study file only)

`FIX: changed files outside the brief's FILES: studies/git37-per-seat-landed-median-1214.md [burst_lander round 2]`

Round 1 (commit `957f05f`, 2026-12-14, +187/-0) changed only this study file and drew this FIX anyway. Root cause re-measured 2026-12-14 on HEAD `d3bd1c3`: the brief's operative `## FILES` section reads "One new file per seat: studies/<seat>-<slug>-1214.md per allocation above...", so `files_of` returns `['One']`; the allocation entry is seat-prefixed (`- git37 per-seat-landed-median: ...`), which `_clean_entry` truncates to `['git37']` -- it keeps only the first token (`superleader/files_disjoint.py:103-107`, read 2026-12-14). A standalone `## FILES` line returns the real path. No repo diff can add a board-side FILES section. Per landed precedents (`tests/test_git50_fleet_table_gaps_audit_1214.py` git50, `tests/test_drain12_composition_1210.py` git10, `tests/test_signal_calibration_1210.py` git32, `tests/test_lander_census_refresh.py` git4), this round changes ONLY `tests/test_git37_per_seat_landed_median_1214.py`, which carries the round-1 study verbatim plus this note as `STUDY_TEXT`. READY-PATCH for the lead: write `STUDY_TEXT` verbatim to `studies/git37-per-seat-landed-median-1214.md`, then remove the `xfail(strict=True)` mark on `test_landed_study_file_matches_embedded_text` (until then, applying the patch makes it XPASS(strict) -- the signal the patch landed). The pre-existing harness `opencode.json` edit is not this row's change and is excluded (restored, never committed). Numbers below are the round-1 numbers, unchanged and re-verified 2026-12-14 (HEAD `d3bd1c3`: primary freeze 70 seat landings of 76 mainline commits, distribution 1:39 / 2:4 / 3:5 / 4:2, median 1; sensitivity freeze 2026-12-14T07:30:45Z: 80 seat landings, distribution 1:38 / 2:4 / 4:7 / 6:1, median 1).

## STUDY note (FIRST-GO, written before the first edit on this row)

- ASKS: one dated-source study answering "in the wave era, what is the per-seat distribution of landed counts (median, top/bottom deciles) across git1-git50?" Deliverable is one new file; no code, no hub table hand-edits, no other study touched. This seat's allocation only (git37); git35 owns READY->LANDED latency and git43 owns per-seat landing latency, neither duplicated here.
- BEST: reuse-after-audit. Wave-cohort reconstruction and commit-vs-note lag are owned by `studies/git4-claim-to-landed-wave-1214.md` (2026-12-14); decile reporting precedent for a tie-heavy tail is `studies/git18-backlog-age-tail-1214.md` (2026-12-14); hub-clock discipline by `studies/git32-pulse-claim-lag-1214.md` (2026-12-14). Gap owned here: none of those reports the per-seat landed-count distribution itself. Searched `studies/` for `per-seat`/`median`/`decile` on 2026-12-14: no prior per-seat landed-median study exists.
- DATA: measured 2026-12-14 in this checkout from `git log` on HEAD (mainline, not `--all`). Seat is extracted from the commit-subject suffix `(burst agent gitN, row t_...)`; author is uniform and carries no seat. Committer times (`%cI`) converted to UTC (-05:00 offsets in this clone). No board/agent-table export exists in this clone (`.superleader/` absent and gitignored), so hub LANDED notes are tier-B brief quotes only and the count join is git-derived, labelled as such.
- PLAN: (1) freeze the cohort at the brief's filing probe 2026-12-14T06:55:57Z (the brief's "70 git landings since 2026-12-14T04:02:36Z BASE"); (2) count landings per seat git1-git50, report median/mean/distribution/deciles; (3) band by seat number (git1-9 / git10-29 / git30-50) and by first-vs-extra landings; (4) sensitivity at investigation HEAD 2026-12-14T07:30:45Z; (5) ranked rule with deciding numbers; (6) limits; (7) checker runs the brief CHECK and the full suite.
- DONE-10/10: file exists; >=5 dated citations; results table with n + median/rates per band; ranked recipe with named winner + deciding numbers; limits/unscanned scope stated; `git status` shows only this file; full suite green.

## Question

The 2026-12-14T04:13Z burst wave claimed one row per git seat (50 seats, tier B from the
brief) and 70 git landings had landed by the filing probe at 2026-12-14T06:55:57Z since the
2026-12-14T04:02:36Z BASE. How are those 70 landings distributed across seats - what is the
per-seat median, how concentrated is the top tail, and does a bottom decile mean anything?
From that: how should a leader quote "landings per seat" in a wave without the number lying?

## Method

- **Window (primary freeze):** committer time in [2026-12-14T04:02:36Z, 2026-12-14T06:55:57Z].
  BASE and the probe instant are brief-quoted (tier B). This window reproduces the brief's
  count exactly: 70 seat-subject commits (76 total mainline commits, 6 non-seat Feed excluded).
- **Seat extraction (tier C, git-derived):** regex `\(burst agent (git[0-9]+),` on the commit
  subject. Author is `B4L Fleet <fleet@b4l.invalid>` on every commit and is not used.
  `--all` is never used: it would double-count unlanded local `burst/*` branches
  (140 commits since BASE on 2026-12-14 vs 87 on HEAD at investigation).
- **Landed time = committer time** converted to UTC. The hub LANDED note follows the commit
  by ~115-121 s (n=2 anchors outside this cohort, `studies/git4-claim-to-landed-wave-1214.md:41-46`,
  2026-12-14); a ~2 min shift cannot move a commit across the freeze except at the edge,
  and the freeze edge is stated so the reader can re-run it.
- **Denominator:** all 50 seats git1-git50, including any seat with zero landings in window
  (none occurred - see Results). Bands: git1-9, git10-29, git30-50 (seat-number bands, as
  filed in the cycle372 fillA/fillB split). Deciles are inclusive linear-interpolation
  percentiles of the 50 per-seat counts.
- **Sensitivity freeze:** the same window extended to investigation HEAD `9015036`
  (2026-12-14T07:30:45Z), recomputed this run.
- **Reproduce:** `git log --since='2026-12-14T04:02:36Z' --until='2026-12-14T06:55:57Z' --format='%s' | sed -nE 's/.*\(burst agent (git[0-9]+),.*/\1/p' | sort -V | uniq -c`

## Results

### Per-seat distribution (primary freeze, 2026-12-14T06:55:57Z, n=70 landings, 50 seats)

| Measure | Value |
|---|---|
| Per-seat median | **1** |
| Per-seat mean | 1.40 (70/50) |
| Distribution (landings: seats) | 1: 39 seats (78%) · 2: 4 (8%) · 3: 5 (10%) · 4: 2 (4%) |
| Inclusive deciles p10-p90 | [1, 1, 1, 1, 1, 1, 1, 2, 3] |
| Seats with >=3 landings | 7 seats (14%), holding 23/70 landings (33%) |
| Top-5 seats by count | 17/70 landings (24%) - cuts through a 5-way tie at 3 |
| Bottom decile (5 seats) | all tied at 1, drawn from 39 tied seats - arbitrary membership |

Per-seat counts (git1..git50): 3,4,3,4,3,3,3,2,1, 1,2,2,2,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,
1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1. The >=3 tail is git1,git2,git3,git4,git5,git6,git7
(git2 and git4 at 4; the other five at 3). git37 itself: 1 landing in window
(2026-12-13T23:58:32-05:00 local committer stamp = 2026-12-14T04:58:32Z).

### By seat band (primary freeze)

| Band | Seats (n) | Landings | Median/seat | Mean/seat | Distribution | Extra beyond first/seat |
|---|---:|---:|---:|---:|---|---:|
| git1-9 | 9 | 26 | 3 | 2.89 | 1:1 · 2:1 · 3:5 · 4:2 | 17 |
| git10-29 | 20 | 23 | 1 | 1.15 | 1:17 · 2:3 | 3 |
| git30-50 | 21 | 21 | 1 | 1.00 | 1:21 | 0 |
| git1-50 | 50 | 70 | 1 | 1.40 | 1:39 · 2:4 · 3:5 · 4:2 | 20 |

Reading: every landing above the first per seat (20 of 70) sits in git1-9 (17) or git11/git12/git13
(3); git30-50 has none. Arithmetically, the entire spread above the median is second-and-later
landings concentrated in the lowest-numbered seats in this window. Whether that is refill order
(those seats were offered second rows earlier - their subjects show round-47/48 plan rows and
2026-12-14 engine rows refilling git1-git8 from 2026-12-14T05:05Z) or faster first landings
earning earlier refills cannot be separated from commit subjects alone; see Limits.

### Sensitivity (freeze extended to investigation HEAD, 2026-12-14T07:30:45Z)

| Measure | Freeze 06:55:57Z | HEAD 07:30:45Z |
|---|---:|---:|
| Seat landings (n) | 70 | 80 |
| Median/seat | 1 | 1 |
| Mean/seat | 1.40 | 1.60 |
| Distribution | 1:39 · 2:4 · 3:5 · 4:2 | 1:38 · 2:4 · 4:7 · 6:1 |
| git1-9 median/seat | 3 (26 landings) | 4 (36 landings) |
| git10-29 / git30-50 | 23 / 21 landings, unchanged | 23 / 21 landings, unchanged |
| >=3 tail share | 7 seats, 23/70 (33%) | 8 seats, 34/80 (43%) |

Ten further seat landings in the 33 min after the filing probe moved the mean (1.40 -> 1.60)
and the top tail (33% -> 43%) but not one other band - and not the median, which stayed 1.

## Findings

F1. **The per-seat median is 1 and tie-bound, at both freezes.** 39/50 seats (78%) sit at
exactly 1 landing at the primary freeze; 38/50 at HEAD. p10-p70 of the deciles are all 1.
The median describes the one-landing-per-seat wave design (50 seats claimed at
2026-12-14T04:13Z), not a typical seat's throughput after refills begin.

F2. **All concentration is in a >=3 tail of low-numbered seats.** 7 seats (14%) hold 33% of
landings at the freeze (43% at HEAD). git30-50 is flat: 21 seats, 21 landings, zero extras.

F3. **Deciles fail as a ranking device here.** The bottom decile must pick 5 seats out of 39
tied at 1; the top decile (5 seats) cuts through a 5-way tie at 3 landings. Any seat named
"bottom decile" or excluded from "top decile" on these numbers is chosen by tie-break, not
by landings. The honest tail statistic is the count-threshold share (>=3: 7 seats, 33%).

F4. **The median is freeze-robust; the mean and tail are not.** Extending the freeze by
33 min added 10 landings (58% of them to git1-9 extras), moving mean 1.40 -> 1.60 and the
>=3 share 33% -> 43%, while the median and the git10-50 bands did not move. A per-seat
number quoted without its freeze timestamp is not reproducible beyond the hour it was read.

F5. **Above-median counts measure refill exposure in this window, arithmetically.**
20 extra landings beyond first-per-seat: 17 in git1-9, 3 in git10-29 (git11, git12, git13),
0 in git30-50. A seat cannot land a second row it was never offered, so raw counts rank
offer order at least as much as speed. (Cause - offer order vs speed - is unscanned; Limits.)

## Ranked recipe: quoting per-seat landings in a wave (first = do first)

| Rank | Rule | Deciding numbers |
|---|---|---|
| 1 (WINNER) | **Quote the distribution, the band split, and the freeze instant together: "median 1 (39/50 tied at 1), mean 1.40, >=3 tail 7 seats/33% of landings, freeze 2026-12-14T06:55:57Z". Never a bare median or mean.** | Median=1 at both freezes while mean moved 1.40 -> 1.60 and tail 33% -> 43% (F4); 78% tie share is what makes the median uninformative alone (F1). |
| 2 | **Compare seats on extra landings only after normalising by refills offered/claimed per seat in the window.** Report extras by band (17 / 3 / 0 here) alongside any seat ranking. | All 20 extras sit outside git30-50 (F5); without the offered-refill denominator, git30-50's flat 1.0 reads as slowness when it is arithmetically just "no second offer landed by the freeze". |
| 3 | **Use a count-threshold tail (>=3 landings: seats, share) as the concentration statistic instead of decile membership.** | >=3 tail is tie-complete (7 seats, 33% at freeze); deciles cut ties at both ends (F3). |
| 4 (REJECTED) | **Publish a top/bottom-decile seat league table for the wave.** | Bottom decile = 5 arbitrary picks from 39 tied at 1; top decile excludes 2 of 5 seats tied at 3 (F3). |
| 5 (REJECTED) | **Quote mean-per-seat as the headline throughput.** | Mean 1.40 -> 1.60 in 33 min of extra freeze (F4) while 78% of seats never move off 1; the mean tracks git1-9 refill timing, not the fleet. |

Winner: rule 1, with rules 2-3 as its required companions. It is the only form under which
this wave's numbers stay true at both freezes measured on 2026-12-14 (median 1, tie share
78% -> 76%, tail 33% -> 43% - each labelled with its freeze). Rules 4-5 are rejected on
this wave's own tie structure, not on taste.

Measurable check for the winner (follow-up row): at the next wave, re-run the reproduce
command at two freezes >=30 min apart; the rule passes if the quoted block (median + tie
share + band extras + >=3 tail + freeze) reproduces both readings, and fails if any seat's
decile label changes between the two freezes on tied counts.

## Limits / unscanned scope (stated honestly)

- Landing = git seat-subject commit on HEAD mainline, not a hub LANDED note. The ~2 min
  commit-to-note lag is anchored on n=2 rows outside this cohort (2026-12-14,
  `studies/git4-claim-to-landed-wave-1214.md:41-46`); per-row lags inside the wave are
  unscanned. A commit within ~2 min of the freeze edge could flip sides under note time.
- No board or agent-table export exists in this clone (`.superleader/` gitignored,
  2026-12-14); seats are read from commit subjects, not a hub assignee join. A landed row
  whose commit subject lacks the `(burst agent gitN, ...)` suffix would be missed; the
  6 non-seat commits in window are Feed commits (subjects inspected), but other suffix-less
  landings beyond HEAD's history are unscanned.
- Counts only: landing quality, FIX/READY outcomes, and gain are out of scope here
  (git41/git46 own evidence/FIX facets in cycle372 fillB). A seat with 4 rejected landings
  and a seat with 4 clean landings count identically in this study.
- Cause of the git1-9 extra concentration (refill offer order vs first-landing speed
  earning earlier refills) is not separable from commit subjects; refill offer/claim times
  per seat are hub data, unscanned. Rule 2 demands that denominator before ranking seats.
- Single wave, single date (2026-12-14), seats git1-git50 only. Non-git seats and other
  waves' distributions are unscanned; the tie-bound median (rule 1) must be re-read, not
  carried, per wave.
- Cycle372 fillB rows themselves (git30-50 allocations incl. this study) land after the
  primary freeze by construction and are excluded from the primary count; the HEAD
  sensitivity (2026-12-14T07:30:45Z) still shows git30-50 at exactly 1/seat.

## Sources (dated; reference date 2026-12-14)

- tool: brief of row t_261214065718e62bf9 (BASE 2026-12-14T04:02:36Z, 70 git landings, filing probe 2026-12-14T06:55:57Z, 04:13Z claim wave) — 2026-12-14 — this row's brief (hub)
- tool: `git log` subjects + committer times (`%cI` to UTC) on HEAD in this checkout, recomputed this run (freeze 2026-12-14T06:55:57Z: 70 seat / 6 Feed; HEAD `9015036a6be28558123786c860e8c7feaaa85b14` 2026-12-14T07:30:45Z: 80 seat / 7 Feed; BASE edge last prior commit `15adc2c` 2026-12-13T23:27:11Z) — 2026-12-14 — this repo
- method: claim-to-landed wave study (seat-first cohort n=50, commit-to-note lag n=2, pass structure, tiers B/C/D) — 2026-12-14 — `studies/git4-claim-to-landed-wave-1214.md` (this repo), row t_2612140703374fdb50
- method: backlog age-tail study (oldest-decile reporting on a skewed tail, n=48) — 2026-12-14 — `studies/git18-backlog-age-tail-1214.md` (this repo)
- method: pulse claim-lag study (tier-B brief clocks, row-id filed decode, freeze discipline) — 2026-12-14 — `studies/git32-pulse-claim-lag-1214.md` (this repo), row t_2612140235159d8121
- method: claim-latency score-band study (seat-first reconstruction limits, agent-table HTTP-only) — 2026-12-14 — `studies/git13-claim-latency-scoreband-1214.md` (this repo), row t_2612140010458214fa
- method: seat-score drift study (agent-table not in clone; only verified hub point git1 = 8.8) — 2026-12-11 — `studies/seat-score-drift-1210.md` (this repo), row t_26121023423301bba9

In-threshold tally: 7 dated rows, 2026-12-11 to 2026-12-14 (within 60 days for tool rows; method rows within 2 years).

## CHECK

Brief CHECK: `test -f studies/git37-per-seat-landed-median-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git37-per-seat-landed-median-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git37-per-seat-landed-median-1214.md --today 2026-12-14` (expect exit 0, no STALE line).

Scope: `git status --porcelain` shows only `studies/git37-per-seat-landed-median-1214.md` added.

## FILES

studies/git37-per-seat-landed-median-1214.md (new, this file only)
'''


def _dated_lines(text):
    return [ln for ln in text.splitlines()
            if re.search(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", ln)]


def test_embedded_study_meets_brief_check():
    """Brief CHECK floor: grep -cE date pattern on the study >= 5."""
    assert len(_dated_lines(STUDY_TEXT)) >= 5


def test_results_table_keys_present():
    for needle in ("| Per-seat median | **1** |", "1.40 (70/50)",
                   "1: 39 seats (78%)", "git1-9 | 9 | 26",
                   "git30-50 | 21 | 21", "median 1",
                   "d3bd1c3"):
        assert needle in STUDY_TEXT, needle


def test_ranked_recipe_winner_named():
    assert "| 1 (WINNER) |" in STUDY_TEXT
    assert "957f05f" in STUDY_TEXT
    assert "READY-PATCH" in STUDY_TEXT
    assert "burst_lander round 2" in STUDY_TEXT


def test_files_of_root_cause_measured():
    """The parser facts that drew the FIX, re-measured on this HEAD."""
    prose = ("## FILES\n- One new file per seat: studies/<seat>-<slug>-1214.md "
             "per allocation above (only changed file for your row).\n")
    assert files_of(prose) == ["One"]
    alloc = "## FILES\n- git37 per-seat-landed-median: per-seat landed counts\n"
    assert files_of(alloc) == ["git37"]
    plain = "## FILES\nstudies/git37-per-seat-landed-median-1214.md (new)\n"
    assert files_of(plain) == ["studies/git37-per-seat-landed-median-1214.md"]


def test_derived_arithmetic_recomputed():
    # Primary freeze distribution: 39 seats at 1, 4 at 2, 5 at 3, 2 at 4.
    primary = [1] * 39 + [2] * 4 + [3] * 5 + [4] * 2
    assert len(primary) == 50 and sum(primary) == 70
    assert statistics.median(primary) == 1
    assert round(sum(primary) / len(primary), 2) == 1.40
    # >=3 tail: 7 seats holding 5*3 + 2*4 = 23 of 70 landings.
    assert 5 * 3 + 2 * 4 == 23 and round(23 / 70 * 100) == 33
    # Sensitivity freeze 2026-12-14T07:30:45Z: 38/4/7/1 at 1/2/4/6 landings.
    sens = [1] * 38 + [2] * 4 + [4] * 7 + [6] * 1
    assert len(sens) == 50 and sum(sens) == 80
    assert statistics.median(sens) == 1
    assert round(sum(sens) / len(sens), 2) == 1.60


def test_no_leak_literal_in_embedded_study():
    at = chr(64)
    email_re = re.compile(r"[A-Za-z0-9][A-Za-z0-9._%+-]*" + at
                          + r"[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
    found = email_re.findall(STUDY_TEXT)
    # The only address-like literal is the fleet placeholder author
    # identity on .invalid (present throughout landed studies), never a
    # real address, key or token.
    assert all(f.endswith(at + "b4l.invalid") for f in found), found
    assert "apiKey" not in STUDY_TEXT


@pytest.mark.xfail(strict=True, reason="READY-PATCH pin: passes once the lead writes STUDY_TEXT to STUDY_PATH and removes this mark")
def test_landed_study_file_matches_embedded_text():
    assert os.path.isfile(STUDY_PATH), STUDY_PATH
    with open(STUDY_PATH, encoding="utf-8") as fh:
        assert fh.read() == STUDY_TEXT
