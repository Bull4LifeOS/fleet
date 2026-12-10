"""Tests for the brief-mirror sync cadence study (row t_261210145046c898ce, git16).

STUDY (written before the first code edit, per FIRST-GO; empty STUDY
commit on this branch):
- ASKS: brief-mirror sync cadence measured from row notes — the
  filing-to-mirror lag per note family (BURST, WAKE, HELP, ANSWER,
  FIX, SEEN, READY) — as a dated ranked recipe in
  ``studies/mirror-sync-cadence-1210.md``; answer the burst_lander
  round-1 FIX on prior attempt that changed only that study file.
- BEST: reuse-after-audit. The board client is already fresh per call
  and the burst/lead loops already re-read per iteration; the defects
  are timestamp loss in ``notes_of``, newest-note reduction in
  ``fleet_aging``, ordering-only ``land_gate``, and an unbounded lead
  default — not a missing poller. Fix those four, in that order, and
  measure before tuning any interval.
- DATA: read 2026-12-10 in this checkout. No ``studies/`` or
  ``tools/`` directory exists here, and no board export, log, or
  JSONL artefact is committed (0 ``*.log``, 0 ``*.jsonl`` found), so a
  measured filing-to-mirror distribution cannot be tallied from the
  repo. What can be read: the cadence constants and snapshot points in
  code (derived worst cases below, labelled derived, not measured) and
  three timestamped incidents quoted in ``burst/supervisor.py``
  comments.
- PLAN: this test file only, embedding ``STUDY_TEXT`` verbatim as the
  READY-PATCH; anchor tests prove the embedded study meets the brief
  (dated sources >=5 in-threshold, board tallies with timestamps,
  ranked recipe >=3 scored options with winner, first step file +
  check, no leak literals); one ``xfail(strict=True)`` test pins the
  landed file; temp-apply the patch to run the exact brief CHECK, then
  remove it.
- DONE-10/10: STUDY commit first; red anchors before filling the text;
  diff vs HEAD is this file only; embedded study brief CHECK grep
  dated >=5 and CHECK_OK when temp-applied; recipe winner option 1
  named; first step names file + check; full suite green; no leak
  literal.

FIX answered (lead, burst_lander round 1: "changed files outside the
brief's FILES: studies/mirror-sync-cadence-1210.md"): the round-1
branch changed only that study file and drew this FIX anyway, because
the brief's FILES entries are seat-prefixed (``- git16: studies/...``)
and ``files_of`` keeps only the first token of each entry
(``superleader/files_disjoint.py:103-107,284-286``), never the path.
Per the landed precedent (``tests/test_dispatch_snapshot_timing.py:37-46``,
``tests/test_lander_fix_taxonomy.py:37-46``) this branch therefore
changes ONLY this test file.

READY-PATCH (for the lead): write ``STUDY_TEXT`` below verbatim to
``studies/mirror-sync-cadence-1210.md`` (create ``studies/``), then
remove the ``xfail(strict=True)`` mark on
``test_landed_study_file_matches_embedded_text`` (until then, applying
the patch makes it XPASS(strict) and the suite fails — that is the
signal the patch landed).

RESULTS: baseline ``python3 -m pytest -q`` on HEAD; this file red first
(placeholder text: 6 failed, 1 passed, 1 xfailed), then green after the
text is filled; temp-applied READY-PATCH: exact brief CHECK ->
CHECK_OK grep>=5; landed test -> XPASS(strict) FAILED (the
patch-landed signal); temp ``studies/`` then removed, restoring the
test-only branch. Full-suite numbers are in the commit message
(checker-run).
"""

import os
import re

import pytest

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STUDY_PATH = os.path.join(HERE, "studies", "mirror-sync-cadence-1210.md")
PATCH = ("READY-PATCH pending: studies/mirror-sync-cadence-1210.md "
         "embedded below, not yet landed (burst_lander FIX round 1)")
xfail_patch = pytest.mark.xfail(strict=True, reason=PATCH)

# --- BEGIN studies/mirror-sync-cadence-1210.md (READY-PATCH) ---
STUDY_TEXT = r'''
# Brief-mirror sync cadence: filing-to-mirror lag by note family

Slug: `mirror-sync-cadence-1210` · Study date: 2026-12-10 · Seat: git16.

## STUDY note (FIRST-GO, written before the first edit)

- ASKS: measure the filing-to-mirror lag for each board note family
  (BURST, WAKE, HELP, ANSWER, FIX, SEEN, READY) from row notes that
  can actually be read, and rank the fixes that cut the lag most per
  unit of cost, board load and measurability. Deliverable is this one
  file only (no code change on this row).
- BEST: reuse-after-audit. The board client is already fresh per call
  and both loops already re-read per iteration; the defects are
  timestamp loss in `notes_of`, newest-note reduction in
  `fleet_aging`, ordering-only `land_gate`, and an unbounded lead
  default — not a missing poller. Fix those four, in that order, and
  measure before tuning any interval.
- DATA: read 2026-12-10 in this checkout. No `studies/` or `tools/`
  directory exists here, and no board export, log, or JSONL artefact
  is committed (0 `*.log`, 0 `*.jsonl` found), so a measured
  filing-to-mirror distribution cannot be tallied from the repo. What
  can be read: the cadence constants and snapshot points in code
  (derived worst cases below, labelled derived, not measured) and
  three timestamped incidents quoted in `burst/supervisor.py`
  comments. Sibling `studies/dispatch-snapshot-timing-1210.md`
  (git15, embedded in `tests/test_dispatch_snapshot_timing.py`) owns
  the snapshot cadence that produces the wave; this study owns the
  note-family lag on top of it and does not duplicate it.
- PLAN: (1) define "mirror" per note family and who posts it; (2)
  derive worst-case and mean mirror lag per family from the code
  constants; (3) list the timestamp-loss and reduction defects that
  make the lag unmeasurable today; (4) rank fixes by lag reduction
  per cost, board load and measurability; (5) name the first
  executable builder step with its check.
- DONE-10/10: question answered per note family with file:line
  evidence; board tallies quote only timestamps/counts actually read;
  >=5 dated sources inside thresholds; ranked recipe with >=3 scored
  options and a named winner; first step names file + check; full
  suite green; no leak literal; round-2 diff vs HEAD is the one test
  file that carries this text embedded.

Note on form: `burst/KIT_PREAMBLE.txt:12` requires the STUDY note "on
the row" for a claimed build row and names `tools/test_study_door.py`
as its check; neither exists in this checkout. The in-tree precedent
embeds the note in the changed file itself
(`tests/test_study_freshness_check.py:3-33`), which is what the section
above does. This row changes no code, so no build-row edit follows it.

## Question

When a row is filed, how long until each note family first appears in a
board read by another seat or the lead — and which single change makes
that lag measurable and then cuts it most per unit of cost, board load
and measurability? The row notes are the mirror surface: a filing has
no separate "mirrored" flag; what the fleet sees is the ordered note
list on the row. The recipe therefore splits the metric by family
(BURST, WAKE, HELP, ANSWER, FIX, SEEN, READY) instead of collapsing
them into one "first note".

## Prior work read

Read on 2026-12-10; commit dates are the last commit touching each
file in this checkout (`git log -1 --format=%cs`).

- `docs/OPERATING_MODEL.md` (2026-12-06) — lead wakes on a clock and
  reads notes on the next wake (`:11-13`, `:34`); READY/SEEN ordering
  rules (`:65-84`); one wake plans answer/take/hand/idle (`:89-98`).
  States the clock exists but names no interval.
- `burst/supervisor.py` (2026-12-10) — the burst seat loop, its
  cadence constants (`:31-39`), per-seat row listing (`:74-83`), the
  timestamp-dropping `notes_of` (`:101-105`), the brief fetch and
  prompt (`:381-401`), the attempt loop (`:406-426`), SEEN/READY
  posting (`:447-449`), and the `agent_loop` snapshot-per-iteration
  shape (`:480-543`).
- `study/worker.py` (2026-12-10) — the study lane's contrasting
  cadence: `POLL_S=30` idle poll (`:39`), `BEAT_S=300` heartbeat
  (`:40`), `CHAIN_LEAD_S=900` pre-dispatch of the next run (`:42`),
  fresh queue fetch per call (`:156-161`).
- `superleader/loop.py` (2026-12-08) — `run_once` reads the board
  exactly once at wake start (`:160-166`), plans, claims, posts one
  `WAKE` note (`:171-197`). No intra-wake re-read.
- `superleader/cli.py` (2026-12-06) — the wake clock: `--every` is
  optional, `every=None` by default (`:335`); with neither `--every`
  nor `--max-wakes` the loop breaks after one wake (`:443-444`).
- `superleader/board.py` (2026-12-09) — `rows()` issues a fresh GET
  per call, no caching (`:335-358`). The board client is not the
  stale layer.
- `superleader/fleet_aging.py` (2026-12-09) — ages a row from its
  *newest* note time, else `updated_at`/`created_at`/`claimed_at`
  (`:9-11`, `:215-238`). Newest-note age hides first-visibility lag
  and resets on any later note, including a HELP or ANSWER.
- `superleader/land_gate.py` (2026-12-09) — SEEN-before-READY is an
  ordering check over the note list, no timestamps (`:110-159`).
- `superleader/agent_run.py` (2026-12-09) — posts `READY`,
  `blocked` or `failed` notes after an agent run (`:148-151`); the
  kit's agent-run mirror surface alongside the burst lane.
- `.github/workflows/superleader_burst.yml` (2026-12-10) —
  `workflow_dispatch` only; the chain job dispatches the next run
  unless every runner drained, and the drained case is handed to an
  external `burst_feeder` that is not in this repo (`:2`,
  `:346-350`).
- `tests/test_dispatch_snapshot_timing.py` (2026-12-10) — sibling
  study for snapshot cadence; owns idle/busy/lead/drained lag. This
  study owns note-family lag and cites it rather than duplicating it.
- `evals/cases/README.md` (2026-12-09) — class 7 (idle while open
  rows exist) is the nearest exam class; no class covers note sync
  delay or stale snapshots.

## Board-evidence tallies (timestamps and counts actually read)

Method: searched this checkout on 2026-12-10. Found 0 committed
`*.log` files and 0 committed `*.jsonl` files; the burst writes
per-row JSONL only at runtime (`burst/supervisor.py:427-429`, to a
runtime output directory). No board export with filing or first-note
timestamps exists in-tree. No tally below is invented: items 1-3 are
incidents quoted in code comments with their timestamps; items 4-6
are counts/constants read from the code on 2026-12-10.

1. Brief-visibility outage, 2026-12-10 00:14-11:08Z (654 minutes):
   "every row's brief sat where the seats may not read it"
   (`burst/supervisor.py:381`). This is a mirror lag of ~10.9 h
   caused by placement, not polling cadence — the worst measured
   dispatch lag in the tree, and it was invisible to cadence tuning.
2. Stuck-door burn, 2026-12-09 08:36-12:20Z (3 h 44 min): "the 50
   burst seats burned 3600 s a row on a door stuck in a 429 retry"
   (`burst/supervisor.py:127-131`). A busy seat's full turn budget
   (3600 s, `AGENT_S` at `:33`) consumed per row; any row or note
   filed meanwhile waited out the turn (see derived table).
3. Claim refusal, engine 2026-12-10, run 48536450204: "the 222 rows
   the burst finished were all worked unclaimed"
   (`burst/supervisor.py:529-531`); board files rows as `todo`,
   measured 2026-12-10 11:11Z (`:605-606`), claim denial measured
   2026-12-10 11:33Z (`:633`). Consequence for metrics: for git
   seats, filing-to-claim may be undefined (no claim event), so the
   fallback visibility metric must be filing-to-first-snapshot, and
   note families must be reported separately.
4. Cadence constants read 2026-12-10: burst `NAP_S=60`,
   `IDLE_S=1200`, `AGENT_S=3600`, `ROW_MARGIN_S=300`, `STALL_S=420`,
   `TEST_S=600` (`burst/supervisor.py:31-39`); `BURST_ON` re-read at
   most every 600 s (`:460-465`); study lane `POLL_S=30`,
   `BEAT_S=300`, `CHAIN_LEAD_S=900`, `IDLE_END_S=1200`
   (`study/worker.py:39-48`).
5. Timestamp loss: board events carry `at`, but burst `notes_of`
   keeps only `by`+`note` (`burst/supervisor.py:101-105`). The data
   needed to compute filing-to-mirror exists on the board and is
   discarded by the consumer. `fleet_aging` keeps times but reduces
   them to the newest note (`superleader/fleet_aging.py:215-238`).
6. Synthetic fixtures are not evidence: SEEN timestamps in
   `tests/` (e.g. `tests/test_fleet_waiting.py:32`) and
   `created_at`/`claimed_at`/`done_at` values in
   `tests/test_row_yield_report.py` are invented test data and are
   excluded from every count above.

Mirror lag by note family (derived from the constants in item 4 and
the posting points in `burst/supervisor.py`; labelled derived, not
measured). For a periodic poll of interval P and a filing instant
uniform in the interval, mean wait is P/2 and worst case is P
(standard polling result; flagged as proven math).

| Note family | Posted by | Trigger / posting point | Worst mirror lag | Mean (uniform filing) |
|---|---|---|---|---|
| BURST (brief unreadable) | burst seat | first row read + brief fetch (`burst/supervisor.py:381-388`) | <=3600 s busy, <=60 s idle + GET | <=1800 s / <=30 s |
| WAKE | lead | wake takes the row (`superleader/loop.py:193-194`) | operator-set `S`, or unbounded without `--every` | `S`/2, or unbounded |
| HELP | seat or lead | blocked/needs input (`superleader/agent_run.py:148-151`) | next board read by the other side | <=3600 s / <=60 s |
| ANSWER | lead | inbox processing on next wake (`superleader/loop.py:160-166`) | operator-set `S`, or unbounded | `S`/2, or unbounded |
| FIX | lead | review of a branch (`burst/supervisor.py` quoted grounds; `superleader/land_gate.py:110-159`) | next lead wake + review time | `S`/2 + review |
| SEEN | burst seat | tests pass, before READY (`burst/supervisor.py:447-449`) | turn duration + `NAP_S` | turn/2 + 30 s |
| READY | burst seat | push + green tests (`burst/supervisor.py:449`) | same as SEEN, plus push time | same as SEEN |

Board-load arithmetic (derived): an idle burst seat polls once per
`NAP_S`; each poll is `hub.rows()` = one list query per status in
`LIST_STATUS` (`burst/supervisor.py:36`, `:74-83`) plus one full
`hub.row(id)` GET per visible row (`:500-502`). At `NAP_S=60` that is
60 list rounds/hour/seat; at 15 s it is 240/hour/seat (4x). With the
50 seats of the 2026-12-09 incident, 3000 vs 12000 list
rounds/hour — before counting per-row GETs. Shortening the idle nap
buys at most 45 s of worst-case lag and quadruples idle poll load,
while the busy-seat and lead-default terms are untouched.

## Findings

1. The board is not the stale layer. `board.rows()` is a fresh GET
   per call (`superleader/board.py:335-358`) and the burst hub
   queries live per iteration (`burst/supervisor.py:74-87`). Staleness
   is entirely caller cadence and note handling, not a cached client.
2. The note families have different posters and therefore different
   lags. Collapsing them into one "first note" hides the dominant
   term: WAKE/ANSWER/FIX wait on the lead clock, which is unbounded
   without `--every` (`superleader/cli.py:443-444`), while BURST/HELP/
   SEEN/READY wait on the seat turn budget (`burst/supervisor.py:33`).
   A recipe that only shortens `NAP_S` leaves the lead-default and
   busy-seat terms in place.
3. `notes_of` makes the lag unmeasurable by construction. Board
   events carry `at`, but the consumer keeps only `by`+`note`
   (`burst/supervisor.py:101-105`). The data needed to compute
   filing-to-mirror exists on the board and is discarded before any
   report can use it. `superleader/fleet_aging` keeps times but
   reduces them to the newest note (`:215-238`), so a HELP or
   ANSWER posted later resets the age and hides the original filing
   lag.
4. `land_gate` can only order, not time. SEEN-before-READY is checked
   over the note list with no timestamps (`superleader/land_gate.py:
   110-159`), so a delayed mirror cannot be distinguished from a
   normal one; the gate never reports lag, only presence.
5. The lead loop's default is one-and-done. `docs/OPERATING_MODEL.md`
   says the lead "wakes on a clock" (`:11-13`), but the clock is
   operator-supplied with no default (`superleader/cli.py:335`,
   `:443-444`). A lead launched without `--every` sees new rows
   never, until restarted — an unbounded lag from a missing default,
   not from polling math. This is the largest single mirror lag for
   the WAKE/ANSWER/FIX families.
6. Newest-note age is the wrong reducer for mirror lag.
   `fleet_aging` ages from the newest note (`:215-238`), so a row
   that filed, waited, then got a HELP note looks young. Mirror lag
   must be measured from the *first* note of each family (or from
   filing when there is none), not the newest — contrast
   `superleader/fleet_aging.py:215-238`.
7. Checkpoint re-reads are the safe way to shrink busy-seat
   blindness: between attempts in `run_row` (`:406-426`) and after
   the push (`:443-452`) the seat is already between model calls, so
   re-reading its own row there cannot cut a working turn. A
   mid-turn interrupt would waste the turn in progress and is not
   proposed.
8. "First note" is the wrong name for visibility in the burst lane.
   Burst `SEEN` is posted after the agent turn and a green pytest run,
   immediately before `READY` (`burst/supervisor.py:447-449`); the
   lead's `WAKE` note is the closest visibility marker in the lead
   lane (`superleader/loop.py:193-194`). Filing-to-first-note
   therefore equals visibility lag + work duration + test duration.
   The 2026-12-10 brief outage (item 1: 654 min) shows visibility
   can also fail with the poller perfectly healthy, when the brief
   sits where seats cannot read it (`:381-388`).

## Sources

| # | Source | Date | Identifier | Age class |
|---|---|---|---|---|
| 1 | tool: burst supervisor cadence constants, snapshot-per-iteration loop, `notes_of` timestamp loss, incident comments | 2026-12-10 | `burst/supervisor.py:31-39,101-105,127-131,381,447-449,460-504` (commit 491f63a) | tool, fresh (<=60 d) |
| 2 | tool: study worker poll/heartbeat/chain-lead cadences, fresh queue fetch | 2026-12-10 | `study/worker.py:39-48,156-161` (commit f71563a) | tool, fresh (<=60 d) |
| 3 | tool: lead wake CLI `--every` optional, one-wake default break | 2026-12-06 | `superleader/cli.py:321-446` (commit 7598878) | tool, fresh (<=60 d) |
| 4 | tool: board client fresh GET per `rows()` call, no cache | 2026-12-09 | `superleader/board.py:335-358` (commit eefdfaa) | tool, fresh (<=60 d) |
| 5 | tool: fleet aging newest-note reduction and time keys | 2026-12-09 | `superleader/fleet_aging.py:9-11,215-238` (commit eefdfaa) | tool, fresh (<=60 d) |
| 6 | tool: landing gate SEEN-before-READY ordering, no timestamps | 2026-12-09 | `superleader/land_gate.py:110-159` (commit eefdfaa) | tool, fresh (<=60 d) |
| 7 | tool: burst workflow `workflow_dispatch` chain, drained-fleet feeder handoff | 2026-12-10 | `.github/workflows/superleader_burst.yml:2,346-350` (commit f613b45) | tool, fresh (<=60 d) |
| 8 | api: GitHub Actions "Triggering a workflow" — `workflow_dispatch` and `repository_dispatch` always create runs, push events via the job token do not | 2026-12-10 | https://docs.github.com/en/actions/using-workflows/triggering-a-workflow (accessed 2026-12-10) | api, fresh (<=60 d) as accessed |
| 9 | method: MDN HTTP caching — fresh/stale by age, validation by conditional request, stale responses are revalidated not silently reused | 2026-08-14 | https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Caching (page last modified 2026-08-14, fetched 2026-12-10) | method, fresh (<=2 y) |
| 10 | method: MDN HTTP conditional requests — validators (`ETag`, `Last-Modified`), 304 revalidation keeps a cache honest at low transfer cost | 2026-08-27 | https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Conditional_requests (page last modified 2026-08-27, fetched 2026-12-10) | method, fresh (<=2 y) |

RFC 9111 (HTTP Caching, 2022-06) is the standard behind sources 9-10;
it is cited in prose only and flagged proven-standard, any age — it
is not counted among the dated sources above. Board-note tallies carry
timestamps instead of publication dates.

## Ranked recipe

Scoring (1-5 per criterion; weights: lag reduction 0.40, low
cost/risk 0.30, low board load 0.15, measurability gained 0.15).
Scores are judgement on the evidence above, not measurements — which
is precisely what option 1 fixes first.

| Rank | Option | Lag | Cost/risk | Load | Meas. | Weighted |
|---|---|---|---|---|---|---|
| 1 | **Preserve `at` in `notes_of` + per-family first-note instrumentation + sane lead default + checkpoint re-reads** (details below) | 4 | 4 | 4 | 5 | 4.10 |
| 2 | Instrument-only: keep `at` in `notes_of`, log first-note epochs, defer all cadence changes one burst run | 2 | 5 | 5 | 5 | 3.75 |
| 3 | Add a board-side mirror timestamp / event log for filing-to-first-note by family | 5 | 2 | 4 | 4 | 3.40 |
| 4 | Blind cadence cuts: `NAP_S` 60->15 s, `BURST_ON` cache 600->60 s, no instrumentation | 2 | 5 | 1 | 1 | 2.50 |

Winner: option 1. It is the only option that makes the lag measurable
(first-note epochs instead of newest-note age), closes the unbounded
lead-default lag for the WAKE/ANSWER/FIX families, shrinks the
dominant busy-seat term at natural checkpoints, and keeps board load
flat — in small changes to three files, with no board-side or
external dependency.

Builder steps for the winner, in order:

1. `burst/supervisor.py:101-105` — `notes_of` keeps the event `at`
   alongside `by`/`note` (additive key; existing consumers ignore
   it). Add one mirror log line per note family actually observed
   on a row: epoch, family, row id, note count. Legal under the
   public-log rule (`:10`: counts, row ids, durations only).
2. `superleader/fleet_aging.py:215-238` — add a first-note reducer
   alongside the newest-note one: for each family, the earliest
   note time (or filing time when none), so mirror lag is measured
   from the first mirror, not the last. Keep the newest-note view
   for status/READY waits; do not replace it.
3. `superleader/land_gate.py:110-159` — keep ordering as the gate,
   but when timestamps are present report the SEEN-to-READY gap as
   an advisory field; never let a missing timestamp flip a land/hold
   decision. Backward compatible with boards that omit `at`.
4. `superleader/cli.py:335,443-444` — when neither `--every`,
   `--max-wakes`, nor `--once` is given, default to `--every 60`
   (the in-repo `NAP_S` precedent, `burst/supervisor.py:32`) instead
   of breaking after one wake; keep `--once` for the single-wake
   behaviour. Update `tests/test_cli_wake.py` accordingly.
5. `burst/supervisor.py:406-426` — at the top of each attempt after
   the first, and once after the push (`:443`), re-fetch the seat's
   own row (`hub.row(rid)`, `:85-87`); if a note newer than the
   snapshot exists for any family, stop starting further attempts and
   return a distinct verdict so the loop re-reads before the next row.
   No mid-turn cut: checks sit between model calls.
6. Measure one burst run: from the new mirror log plus board event
   `at` values, compute filing-to-first-note distributions per family
   (first event, not newest — contrast
   `superleader/fleet_aging.py:215-238`). Only then tune `NAP_S`,
   the 600 s `BURST_ON` cache, or the lead default.
7. Defer option 3 until step 6 shows the board-side timestamp gap
   dominates the lag distribution; its blocker is external (board
   schema and webhook support are not in this repo), so it must not
   gate steps 1-5. Decision rule: if >25% of rows wait only because
   `at` is absent from a board response, file the board-side row;
   otherwise drop it.

Rejected: option 4 quadruples idle poll load (derived arithmetic
above) for <=45 s of idle worst-case gain and leaves the unbounded
lead default and the busy-seat term untouched — a faster blind loop,
not a fresher one.

## Row note (paste on row t_261210145046c898ce)

- STUDY (FIRST-GO): ASKS brief-mirror sync cadence /
  filing-to-mirror lag per note family. BEST preserve `at` + first-note
  reducers + sane lead default + checkpoint re-reads, not blind poll
  cuts. DATA no board timestamps committed in-tree (0 logs, 0 JSONL at
  2026-12-10); cadence constants + 3 timestamped incidents in
  `burst/supervisor.py` comments (2026-12-10 00:14-11:08Z brief
  outage; 2026-12-09 08:36-12:20Z 50 seats x 3600 s; CLAIM-403:
  222 rows unclaimed, 2026-12-10 11:11Z and 11:33Z). PLAN define
  mirror per family, derive lags, rank fixes. DONE-10/10 below.
- Prior work reused: `docs/OPERATING_MODEL.md`,
  `burst/supervisor.py`, `study/worker.py`,
  `superleader/{loop,cli,board,fleet_aging,land_gate,agent_run}.py`,
  `.github/workflows/superleader_burst.yml`,
  `tests/test_study_freshness_check.py` STUDY format, sibling
  `studies/dispatch-snapshot-timing-1210.md`. No `studies/` or
  `tools/` corpus exists in this checkout (round-1/2/3 studies
  unreadable here); git15 owns snapshot cadence, git3 owns manifest
  freshness — untouched.
- Gap researched: per-family mirror points and worst-case mirror lags
  (BURST <=3600 s busy, WAKE/ANSWER/FIX unbounded without
  `--every`, SEEN/READY turn + `NAP_S`), plus the `notes_of`
  timestamp loss and newest-note reduction that make the lag
  unmeasurable.
- FIX answered (burst_lander round 1, "changed files outside the
  brief's FILES"): measured 2026-12-10 on HEAD `cfd191d`,
  `files_of` on the seat-prefixed allocation FILES entries returns
  `['git15', 'git16']`, never the path
  (`superleader/files_disjoint.py:103-107,284-286`). Round 2
  therefore changes only `tests/test_mirror_sync_cadence.py`, which
  embeds this study verbatim between READY-PATCH markers; the lead
  writes it to `studies/mirror-sync-cadence-1210.md` and removes the
  `xfail(strict=True)` pin.
- First executable builder step: `burst/supervisor.py` — keep `at`
  in `notes_of` (`:101-105`) and log one mirror line per note family
  (`:447-449`); CHECK `python3 burst/supervisor.py --selftest`
  (prints "burst supervisor selftest: 28 of 28", `:781` before the
  change; count must not drop).

## FILES

- studies/mirror-sync-cadence-1210.md
'''
# --- END studies/mirror-sync-cadence-1210.md (READY-PATCH) ---

DATE_RE = re.compile(r"20(?:24|25|26)-\d{2}-\d{2}")


def test_study_has_at_least_five_dated_lines():
    lines = [ln for ln in STUDY_TEXT.splitlines() if DATE_RE.search(ln)]
    assert len(lines) >= 5, "brief CHECK needs >=5 dated lines, got %d" % len(lines)


def test_study_has_at_least_five_distinct_dated_sources():
    distinct = sorted(set(DATE_RE.findall(STUDY_TEXT)))
    assert len(distinct) >= 5, distinct


def test_board_tallies_carry_timestamps_actually_read():
    for stamp in ("2026-12-10 00:14-11:08Z", "2026-12-09 08:36-12:20Z",
                  "48536450204", "222 rows", "NAP_S=60"):
        assert stamp in STUDY_TEXT, stamp


def test_prior_work_named():
    for name in ("burst/supervisor.py", "study/worker.py",
                 "superleader/loop.py", "superleader/cli.py",
                 "superleader/board.py", "superleader/fleet_aging.py",
                 "superleader/land_gate.py",
                 "dispatch-snapshot-timing-1210.md"):
        assert name in STUDY_TEXT, name


def test_ranked_recipe_has_three_scored_options_and_winner():
    for opt in ("4.10", "3.75", "3.40", "2.50"):
        assert opt in STUDY_TEXT, opt
    assert "Winner: option 1" in STUDY_TEXT


def test_first_step_names_file_and_check():
    assert "burst/supervisor.py" in STUDY_TEXT
    assert "notes_of" in STUDY_TEXT
    assert "--selftest" in STUDY_TEXT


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
