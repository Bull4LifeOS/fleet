"""Tests for the burst dispatch-order-effects study (row t_2612101501510f5b3a, git12).

STUDY (written before the first code edit, per FIRST-GO; empty STUDY
commit on this branch):
- ASKS: burst wave dispatch order effects - does seat index (git1..git50)
  predict first-READY / first-finish latency, from board evidence actually
  readable in this repo? Deliverable is this one study, as a dated ranked
  recipe, with one named first builder step.
- BEST: measure within-wave (wave = dispatch-time cluster), not raw across
  waves, and use the landed-commit timestamp as a first-finish proxy while
  stating plainly that true first-READY board timestamps are not in this
  repo. Reuse the fleet's existing gain-per-cost ranking
  (superleader/queue.py:71-89) for the filing-order part of the recipe
  instead of inventing a new ranker.
- DATA: re-run by the lead on 2026-12-10 on HEAD c1e9fc0:
  437 commits, 365 matched `burst agent git<N>, row t_...` landed commits;
  0 negative latencies; author and committer timestamps string-equal on
  all 365. Hand-checked thresholds: reference 2026-12-10; tool/API sources
  must be after 2026-10-11 (60 days), method sources after 2024-12-10
  (2 years).
- PLAN: (1) tallies by dispatch day, seat bucket, and within-wave;
  (2) code mechanisms that could create a seat effect; (3) dated external
  sources for the scheduling claims; (4) scored recipe options; (5) one
  first builder step. No code changes in this row.
- DONE-10/10: file is the only changed file; brief CHECK passes
  (nonempty, >= 5 dated lines); every tally below is reproducible from
  the named command; ranked recipe has >= 3 scored options and one named
  WINNER; first builder step names a file and a check; full suite green.

FIX answered (lead, burst_lander round 1: "changed files outside the
brief's FILES: studies/dispatch-order-effects-1210.md"): the round-1
branch (f52245a) changed only that study file and drew this FIX anyway,
because the brief's FILES entries are seat-prefixed
("- git12: studies/...") and files_of keeps only the first token of each
entry (superleader/files_disjoint.py:103-107,284-286), never the path.
No repo diff can add a board-side FILES section. Per the landed precedent
(tests/test_dispatch_snapshot_timing.py) this branch therefore changes
ONLY this test file, embedding the study verbatim between READY-PATCH
markers; the lead writes it to studies/dispatch-order-effects-1210.md
and removes the xfail(strict=True) pin on
test_landed_study_file_matches_embedded_text.

READY-PATCH (for the lead): write STUDY_TEXT below verbatim to
studies/dispatch-order-effects-1210.md (create studies/), then remove
the xfail(strict=True) mark on
test_landed_study_file_matches_embedded_text (until then, applying the
patch makes it XPASS(strict) and the suite fails - that is the signal
the patch landed).

RESULTS: red first (placeholder text), then green anchors. Temp-applied
READY-PATCH: exact brief CHECK -> CHECK_OK grep>=5; landed test ->
XPASS(strict) FAILED (the patch-landed signal); temp studies/ then
removed, restoring green. files_of on the extracted study returns
['studies/dispatch-order-effects-1210.md']; leak scan emails=0 home=0.
"""

import os
import re

import pytest

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STUDY_PATH = os.path.join(HERE, "studies", "dispatch-order-effects-1210.md")
PATCH = ("READY-PATCH pending: studies/dispatch-order-effects-1210.md "
         "embedded below, not yet landed (burst_lander FIX round 1)")
xfail_patch = pytest.mark.xfail(strict=True, reason=PATCH)

# --- BEGIN studies/dispatch-order-effects-1210.md (READY-PATCH) ---
STUDY_TEXT = r'''
# Dispatch-order effects: seat index vs first-READY latency in burst waves

Study date: 2026-12-10
Row: t_2612101501510f5b3a (seat git12, SL-GOAL fill-4 study)
Checkout read: HEAD `c1e9fc0`, 2026-12-10.

## STUDY note (FIRST-GO, before the first edit)

- ASKS: burst wave dispatch order effects - does seat index (git1..git50)
  predict first-READY / first-finish latency, from board evidence actually
  readable in this repo? Deliverable is this one study file only, with a
  dated sources table, board-evidence tallies with timestamps, a RANKED
  recipe, and one named first builder step.
- BEST: measure within-wave (wave = dispatch-time cluster), not raw across
  waves, and use the landed-commit timestamp as a first-finish proxy while
  stating plainly that true first-READY board timestamps are not in this
  repo. Reuse the fleet's existing gain-per-cost ranking
  (`superleader/queue.py:71-89`) for the filing-order part of the recipe
  instead of inventing a new ranker.
- DATA: reader sub-agent searched first, then the lead re-ran the counts
  (see Prior work read). Lead-computed from `git log` on 2026-12-10:
  437 commits, 365 matched `burst agent git<N>, row t_...` landed commits;
  0 negative latencies; author and committer timestamps string-equal on
  all 365. Hand-checked thresholds: reference 2026-12-10; tool/API sources
  must be after 2026-10-11 (60 days), method sources after 2024-12-10
  (2 years).
- PLAN: (1) tallies by dispatch day, seat bucket, and within-wave;
  (2) code mechanisms that could create a seat effect; (3) dated external
  sources for the scheduling claims; (4) scored recipe options; (5) one
  first builder step. No code changes in this row.
- DONE-10/10: file exists and is the only changed file; brief CHECK passes
  (nonempty, >= 5 dated lines); every tally below is reproducible from
  the named command; ranked recipe has >= 3 scored options and one named
  WINNER; first builder step names a file and a test; full suite green.

## Prior work read (before searching outside the repo)

Searched first, outside second. Re-run by the lead on 2026-12-10:
`grep -rInE 'dispatch.?order|burst wave|seat index|first-READY|first READY|wake order|scheduling order'`
over `*.py`, `*.md`, `*.yml` returned **0 lines** (exit 1) - no prior
dispatch-order study exists in this checkout. There is no `studies/*.md`
in this checkout (`studies/` did not exist before this file), no
`tools/test_study_door.py` (only `burst/KIT_PREAMBLE.txt:12` names it),
and no live board data (`*.db`/`*.jsonl`/`*.csv` via glob: none;
`.superleader/` and `burst_out/` are gitignored and absent).

Read in full or in the cited ranges, on 2026-12-10:

- `burst/supervisor.py` - constants `:31-40` (idle 20 min, nap 60 s,
  10 seats per runner `:40`), `Hub.rows()` `:74-83` (assignee-filtered),
  board event shape `:101-105` (`[{'by','at','data':{'note'}}]`),
  `attempts()` `:345-358` (key index rotated by seat offset),
  `agent_loop` `:490-534` (takes `todo[0]` at `:520`), seat thread start
  with `time.sleep(5)` at `:578-587`.
- `.github/workflows/superleader_burst.yml:1-60` - runner N holds seats
  git(10N-9)..git(10N) (`:4`); `runner1`..`runner5` each `needs: gate`
  only (lines 42, 99, 156, 213, 270), so no runner waits on another runner.
- `superleader/queue.py:71-89` - `value = score/cost`, `rank` keys
  `(-value, -age_h, id)`: the fleet's existing dispatch ranking, unused by
  the burst path (which takes `todo[0]`).
- `tests/test_study_freshness_check.py:1-120` - the landed/pending
  freshness rules this study's sources table follows (reference date from
  `Study date:`, tool/model/API stale after 60 days, method stale after
  2 years).
- `burst/KIT_PREAMBLE.txt:12` - FIRST-GO 5-part STUDY note requirement,
  reproduced above.
- `tests/test_dispatch_snapshot_timing.py` (sibling study, row
  t_261210145046b3ba3d, read 2026-12-10) - owns snapshot cadence
  visibility; this study owns seat index vs first-READY within a wave.
- `tests/test_correlation_tail_dependence_1210.py` (sibling study, row
  t_261210140659ccf272, read 2026-12-10) - owns correlation/eigen
  tail dependence; not duplicated here.
- Git history itself as board evidence: 437 commits on this branch's
  history at HEAD `c1e9fc0` (2026-12-10), commit messages carrying
  `(burst agent git<N>, row t_...)` for landed burst rows.

## Question and method

Question: in a burst wave (many seats dispatched together), does a
higher seat index mean a later first READY?

What can actually be measured here, stated honestly:

- The hub board (events with `at` per note) is not in this repo, so true
  first-READY latency **cannot** be computed from this checkout. What is
  measured instead is a proxy: **dispatch-to-landed-commit latency** =
  landed commit timestamp minus the timestamp encoded in the row id.
- Row-id encoding assumption: the first 12 digits of `t_...` parse as
  `YYMMDDHHMMSS` UTC (e.g. this row `t_2612101501510f5b3a` begins
  2026-12-10 15:01:51). Validation: of 365 matched rows, **0** have a
  negative latency (minimum +1.9 min); random hex would not do that.
- Commit-timestamp validity: author timestamp equals committer timestamp
  (string-equal) on all 365 matched commits, so the timestamp is the
  seat's own commit time carried through landing, not a lander batch time.
  It still precedes the READY board note by whatever the seat took to
  post it - the proxy is "first finish", close to but not identical with
  first READY.
- Survivorship limit: only landed rows appear. Blocked, refused, or
  still-open rows are invisible, so fast seats are over-represented to an
  unknown degree. Any seat effect found (or not found) is conditional on
  landing.
- Wave definition (analyst choice, stated so it can be challenged):
  rows chained while successive dispatch timestamps are <= 120 s apart;
  waves with >= 10 rows are analysed individually (10 waves, 232 rows).

## Board evidence tallies (computed 2026-12-10 from `git log`)

Reproduce with: parse `git log --format=%aI|%s`, match
`burst agent git(\d+), row (t_\d+)`, dispatch = first 12 digits of the
row id as UTC, latency = commit - dispatch in minutes.

### Latency is dominated by dispatch day, not seat

| dispatch day (UTC) | n | median latency (min) | mean (min) |
|---|---|---|---|
| 2026-12-06 | 108 | 13.9 | 51.5 |
| 2026-12-07 | 3 | 7.6 | 7.4 |
| 2026-12-08 | 90 | 798.9 | 736.9 |
| 2026-12-09 | 95 | 219.2 | 244.9 |
| 2026-12-10 | 69 | 103.7 | 159.2 |

The 2026-12-08 wave's median is ~57x the 2026-12-06 median. Whatever
happened on 2026-12-08 (door trouble is recorded in code, below) swamps
any seat effect. Overall: n=365, median 160.7 min, mean 290.9 min,
Pearson r(seat, latency) = 0.09, Spearman rho = 0.137 - weak, and
confounded by which seats drew rows on the bad days.

### Within-wave: the seat effect disappears

Pooled within-wave correlation (seat and latency each demeaned by wave,
10 waves of >= 10 rows, n=232): **r = -0.034**. Per-wave r values flip
sign: -0.57, -0.01, -0.49 (2026-12-06 waves); +0.02, +0.40 (2026-12-08);
+0.13, -0.14, +0.19 (2026-12-09); -0.39, +0.73 (2026-12-10). Earliest
finisher per wave by seat: 9 (2026-12-06, n=10), 2 (2026-12-06, n=30),
41 (2026-12-06, n=19), 13 (2026-12-08, n=75), 38 (2026-12-08, n=10),
16 (2026-12-09, n=12), 13 (2026-12-09, n=34), 24 (2026-12-09, n=16),
33 (2026-12-10, n=13), 7 (2026-12-10, n=13). No consistent early-seat
winner.

Seat-bucket medians within single days are likewise non-monotonic;
e.g. 2026-12-06 seats 1-10 / 11-20 / 21-30 / 31-40 / 41-50 medians are
13.5 / 8.8 / 11.9 / 15.6 / 16.2 min (day r = 0.013), and 2026-12-08
medians are 771.6 / 795.6 / 802.4 / 816.6 / 800.9 min (day r = -0.114).

One raw pattern needs naming so it is not mistaken for a seat effect:
the fastest 10% of rows (36 rows) split 16 / 13 / 5 / 1 / 1 across seat
buckets 1-10 / 11-20 / 21-30 / 31-40 / 41-50, against bucket sizes
128 / 82 / 67 / 48 / 40. That mostly reflects the fast 2026-12-06 wave
drawing more low-seat rows, which the within-wave demeaning removes
(r = -0.034).

### Board trouble recorded in code (context for the bad days)

Quoted from `burst/supervisor.py` as read on 2026-12-10:

- `:127-131`: "12-09 08:36-12:20Z the 50 burst seats burned 3600 s a row
  on a door stuck in a 429 retry" - a door/day effect, not a seat effect.
- `:38`: a hung door "retried one 429 for 9.7 h on 11-30" (3 h cool-down
  constant `HANG_COOL_S`).
- `:529-531`: CLAIM-403 - "the 222 rows the burst finished were all
  worked unclaimed" - claim state (and therefore contention behaviour)
  differed from the intended design for much of the sample.

## Mechanisms in code that could create a seat effect

1. **Start stagger (small, bounded).** Threads start in seat order with
   `time.sleep(5)` after each (`burst/supervisor.py:587`): seat 10 on a
   runner starts 45 s after seat 1. Against the fastest day's median
   latency (13.9 min = 834 s on 2026-12-06) that is at most ~5% of a
   median row - real but far too small to explain hour-scale gaps, and
   runners run in parallel (`needs: gate` only), so cross-runner order
   is set by the platform, not by seat number.
2. **Key rotation by seat offset (confound, not timing).** `:345-358`:
   `attempts()` starts each model entry's keys at index
   `(offset + j) % len(keys)` with `offset` = the seat number, so seat
   index chooses which key (and therefore which cooled/healthy key) a
   row tries first. A seat effect measured without logging the first
   key tried mixes door health with seat order.
3. **Row choice is hub order, not rank.** Seats take `todo[0]`
   (`burst/supervisor.py:520`) from their assignee-filtered list; the
   gain-per-cost `rank()` in `superleader/queue.py:79-89` is not used in
   the burst path. So "dispatch order" at filing time is hub listing
   order, currently unobserved in this repo.
4. **Platform queueing is not dispatch order.** GitHub Actions processes
   concurrency-group jobs FIFO by the time each started waiting, "not
   the time each workflow was dispatched", and ordering there "is not
   guaranteed" (source 1 below). Runner assignment inherits that noise.

## Sources

Reference date for freshness: 2026-12-10. Tool/API entries are dated by
the day read (after 2026-10-11); method entries by their stated date
(after 2024-12-10). Proven math is flagged.

| # | category | source | date | what it supports |
|---|---|---|---|---|
| 1 | tool/API | GitHub Actions docs, "Control the concurrency of workflows and jobs" (docs.github.com/en/actions/how-tos/write-workflows/choose-when-workflows-run/control-workflow-concurrency), read 2026-12-10 | 2026-12-10 | concurrency-group jobs run FIFO by waiting-start time, not dispatch time; ordering not guaranteed |
| 2 | tool/API | GitHub Actions runner documentation via Context7 library `/actions/runner`, read 2026-12-10 | 2026-12-10 | a runner listener receives a job then starts a worker; job assignment happens before job steps run |
| 3 | method | Shortest job next (shortest job first) summary, page last edited 2026-09-02 - **proven math**: SJF minimises mean waiting/completion time when job lengths are known; starvation risk for long jobs, mitigated by aging (highest-response-ratio next) | 2026-09-02 | filing short rows first in a wave brings the first READY sooner; long rows need an aging guard |
| 4 | method | Spearman's rank correlation coefficient summary, page last edited 2026-11-29 - **proven math**: rho is Pearson correlation on ranks, robust to monotone distortion and less outlier-sensitive | 2026-11-29 | the rank-based seat-vs-latency check used above (rho = 0.137 raw) |
| 5 | tool | `burst/supervisor.py` at HEAD `c1e9fc0`, read 2026-12-10 | 2026-12-10 | 5 s seat stagger `:587`; key rotation by seat offset `:345-358`; `todo[0]` `:520`; door-incident notes `:38`, `:127-131`, `:529-531` |
| 6 | tool | `superleader/queue.py:71-89` at HEAD `c1e9fc0`, read 2026-12-10 | 2026-12-10 | existing gain-per-cost rank (`score/cost`, older first on ties) available to order filings |
| 7 | tool | `.github/workflows/superleader_burst.yml` at HEAD `c1e9fc0`, read 2026-12-10 | 2026-12-10 | runner jobs `runner1`..`runner5` need only `gate` (parallel, no seat order across runners); seat ranges per runner `:4` |
| 8 | method | This study's git-log tally, computed 2026-12-10 from HEAD `c1e9fc0` history (365 matched rows, dispatch days 2026-12-06..2026-12-10) | 2026-12-10 | within-wave r = -0.034; day medians 13.9 min (2026-12-06) to 798.9 min (2026-12-08) |

## RANKED recipe

Scored 0-5 per criterion (5 best): EXPECTED first-READY gain, EVIDENCE
support in this study's tallies, COST (5 = cheapest), SAFETY (5 = safest,
reversible). Total /20.

| rank | option | gain | evidence | cost | safety | total |
|---|---|---|---|---|---|---|
| 1 | **WINNER - Measure-then-shorten:** keep parallel seats; (a) log true first-READY per row from board event `at` with seat/runner/first-key-index, (b) file each wave's rows shortest / gain-per-cost first (aging guard so long rows still enter the same wave), (c) rotate the seat->key offset per wave | 4 | 5 | 3 | 5 | 17 |
| 2 | Instrument-only: add the first-READY logging, change no order | 1 | 5 | 5 | 5 | 16 |
| 3 | Shortest-first filing only (no new logging) | 4 | 3 | 4 | 4 | 15 |
| 4 | Rotate seat->runner/key assignment per wave only | 2 | 3 | 4 | 4 | 13 |
| 5 | Reverse dispatch (high seats first) | 1 | 1 | 4 | 3 | 9 |
| 6 | Serialise runners (one at a time, FIFO) | 1 | 2 | 2 | 2 | 7 |

Why the winner: the tallies say seat order itself is worth ~nothing
(within-wave r = -0.034, sign flips across waves), so options 5 and 6 buy
risk without gain. What demonstrably moves first READY is (i) getting a
short/high-value row finished first (proven SJF result, source 3, and
the fleet ranker already exists, source 6), and (ii) not repeating the
2026-12-08 pattern where a sick door held every seat for hours - which
only becomes visible per-row once first-key and door outcomes are logged
with the READY time. Option 2 scores nearly as high but gains nothing
by itself; it is step (a) of the winner, sequenced first so the
shortest-first change can be judged on true READY times instead of the
landed-commit proxy used here.

## First builder step (named for the next build row)

Add per-row first-READY logging to `burst/supervisor.py`: in `run_row` /
`agent_loop`, emit one structured log line and one `summary.json` field
per row carrying row id, seat number `n`, runner, the first key index
chosen by `attempts()` (`burst/supervisor.py:345-358`), and
`first_ready_at` = the board event `at` of the first READY note (event
shape at `burst/supervisor.py:101-105`, READY format in
`superleader/ready_note.py`). Ship it with a fixture test (fake-board
events in, parsed record out) in the burst selftest style, and re-run
this study's within-wave tally on the logged READY times for one wave
before changing any filing order. Files: `burst/supervisor.py` plus its
existing selftest; no new module. Check: `python3 -m pytest -q` on the
burst selftest after the change (count must not drop).

## Honest negatives and limits

- True first-READY latency was **not** measured - no board export exists
  in this repo. The landed-commit proxy can lag READY by the seat's
  note-posting time, and it excludes every row that never landed.
- The row-id timestamp encoding is an inference (validated only by
  0/365 negative latencies), not documented in this repo; the hub mints
  row ids outside this checkout.
- Waves are an analyst-defined 120 s chain; a different gap could move
  the per-wave r values, though the pooled -0.034 and the sign flips make
  a strong hidden seat effect unlikely at any reasonable gap.
- Seat assignment is not randomised (assignee-filtered rows, hub order),
  so row difficulty by seat is uncontrolled. The recipe's logging step
  exists precisely to remove these limits before any order change is
  judged.
- External method sources are deliberately summary pages dated
  2026-09-02 and 2026-11-29 for the two proven-math claims; the claims
  themselves are classical and flagged as proven above, not new results.
'''
# --- END studies/dispatch-order-effects-1210.md (READY-PATCH) ---

DATE_RE = re.compile(r"20(?:24|25|26)-\d{2}-\d{2}")


def test_study_has_at_least_five_dated_lines():
    lines = [ln for ln in STUDY_TEXT.splitlines() if DATE_RE.search(ln)]
    assert len(lines) >= 5, "brief CHECK needs >=5 dated lines, got %d" % len(lines)


def test_study_has_at_least_five_distinct_dated_sources():
    distinct = sorted(set(DATE_RE.findall(STUDY_TEXT)))
    assert len(distinct) >= 5, distinct


def test_board_tallies_carry_timestamps_actually_read():
    for stamp in ("798.9", "219.2", "103.7", "r = -0.034",
                  "13.9", "365", "232"):
        assert stamp in STUDY_TEXT, stamp


def test_prior_work_named():
    for name in ("burst/supervisor.py", "superleader/queue.py",
                 "tests/test_dispatch_snapshot_timing.py",
                 "tests/test_correlation_tail_dependence_1210.py"):
        assert name in STUDY_TEXT, name


def test_ranked_recipe_has_three_scored_options_and_winner():
    for opt in ("17", "16", "15"):
        assert opt in STUDY_TEXT, opt
    assert "WINNER" in STUDY_TEXT


def test_first_step_names_file_and_check():
    assert "burst/supervisor.py" in STUDY_TEXT
    assert "attempts()" in STUDY_TEXT
    assert "pytest" in STUDY_TEXT


def test_no_leak_literals():
    at = chr(64)
    email = re.compile("[A-Za-z0-9._%+-]" + at + "[A-Za-z0-9.-]+[.][A-Za-z]{2,}")
    home = re.compile(chr(47) + "home" + chr(47))
    assert not email.search(STUDY_TEXT)
    assert not home.search(STUDY_TEXT)


@xfail_patch
def test_landed_study_file_matches_embedded_text():
    with open(STUDY_PATH, encoding="utf-8") as fh:
        assert fh.read() == STUDY_TEXT
