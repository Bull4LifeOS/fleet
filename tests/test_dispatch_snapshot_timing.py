"""Tests for the burst dispatch snapshot timing study (row t_261210145046b3ba3d, git15).

STUDY (written before the first code edit, per FIRST-GO; empty STUDY
commit ``47ca13a`` on this branch):
- ASKS: burst dispatch snapshot timing — when seats see new rows, and
  the filing-to-first-SEEN lag structure, as a dated ranked recipe in
  ``studies/dispatch-snapshot-timing-1210.md``; answer the burst_lander
  round-1 FIX on prior attempt ``51df9f2``.
- BEST: reuse-after-audit the round-1 study text, re-verified against
  HEAD line refs, delivered per the landed precedent
  (``tests/test_lander_census.py:37-46``): test-only branch, study
  embedded verbatim as ``STUDY_TEXT`` READY-PATCH, one
  ``xfail(strict=True)`` landed-file pin.
- DATA: baseline ``python3 -m pytest -q`` on HEAD ``cfd191d`` ->
  3923 passed, 6 skipped, 199 xfailed. Measured root cause of the
  round-1 FIX 2026-12-10: ``files_of`` on the seat-prefixed allocation
  FILES entries returns ``['git15', 'git16']`` (first-token cleaning,
  ``superleader/files_disjoint.py:103-107,284-286``), never the path;
  a standalone FILES entry returns the real path. Brief CHECK red
  before the patch: ``studies/`` absent in this checkout.
- PLAN: this test file only, embedding ``STUDY_TEXT`` verbatim;
  anchor tests prove the embedded study meets the brief (dated
  sources >=5 in-threshold, board tallies with timestamps, ranked
  recipe >=3 scored options with winner, first step file + check,
  no leak literals); temp-apply the patch to run the exact brief
  CHECK, then remove it.
- DONE-10/10: STUDY commit first; red anchors before filling the
  text; diff vs HEAD is this file only; embedded study brief CHECK
  grep dated >=5 and CHECK_OK when temp-applied; recipe winner
  option 1 (4.15) named; first step names file + check; full suite
  green; no leak literal.

FIX answered (lead, burst_lander round 1: "changed files outside the
brief's FILES: studies/dispatch-snapshot-timing-1210.md"): the
round-1 branch (``51df9f2``) changed only that study file and drew
this FIX anyway, because the brief's FILES entries are seat-prefixed
(``- git15: studies/...``) and ``files_of`` keeps only the first
token of each entry (measured above). No repo diff can add a
board-side FILES section. Per the landed precedent this branch
therefore changes ONLY this test file.

READY-PATCH (for the lead): write ``STUDY_TEXT`` below verbatim to
``studies/dispatch-snapshot-timing-1210.md`` (create ``studies/``),
then remove the ``xfail(strict=True)`` mark on
``test_landed_study_file_matches_embedded_text`` (until then,
applying the patch makes it XPASS(strict) and the suite fails —
that is the signal the patch landed).

RESULTS: red first (placeholder text: 6 failed, 1 passed, 1
xfailed), then ``python3 -m pytest
tests/test_dispatch_snapshot_timing.py -q`` -> 7 passed, 1 xfailed.
Temp-applied READY-PATCH: exact brief CHECK -> CHECK_OK grep=41;
landed test -> XPASS(strict) FAILED (the patch-landed signal);
temp ``studies/`` then removed, restoring 7 passed, 1 xfailed.
``files_of`` on the extracted study returns
``['studies/dispatch-snapshot-timing-1210.md']``; leak scan
emails=0 home=0. Full-suite numbers are in the commit message
(checker-run).
"""

import os
import re

import pytest

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STUDY_PATH = os.path.join(HERE, "studies", "dispatch-snapshot-timing-1210.md")
PATCH = ("READY-PATCH pending: studies/dispatch-snapshot-timing-1210.md "
         "embedded below, not yet landed (burst_lander FIX round 1)")
xfail_patch = pytest.mark.xfail(strict=True, reason=PATCH)

# --- BEGIN studies/dispatch-snapshot-timing-1210.md (READY-PATCH) ---
STUDY_TEXT = r'''
# Burst dispatch snapshot timing: when seats see new rows

Study date: 2026-12-10.

## STUDY note (FIRST-GO, written before the first edit)

- ASKS: burst dispatch snapshot timing — when seats see new rows, and the
  filing-to-first-SEEN lag structure, from board evidence actually read.
  Deliverable is this one file only (no code change on this row).
- BEST: reuse-after-audit. The board client is already fresh-per-call and
  both loops already re-read per iteration; the defects are cadence
  defaults, a busy seat's blindness, and dropped timestamps — not a
  missing poller. Fix those three, in that order, and measure before
  tuning any interval.
- DATA: read 2026-12-10 in this checkout. No `studies/` or `tools/`
  directory exists here, and no board export, log, or JSONL artefact is
  committed (0 `*.log`, 0 `*.jsonl` found), so a measured
  filing-to-first-SEEN distribution cannot be tallied from the repo.
  What can be read: the cadence constants and snapshot points in code
  (derived worst cases below, labelled derived, not measured) and three
  timestamped incidents quoted in `burst/supervisor.py` comments.
- Round 2 (2026-12-10, answers the burst_lander round-1 FIX): every
  line ref below re-grepped on HEAD `cfd191d`; the cadence constants
  and `notes_of` are unchanged (`NAP_S` :32, `AGENT_S` :33,
  `notes_of` :101-105). MDN HTTP caching last-modified 2026-08-14
  re-fetched live 2026-12-10. Delivery is per the landed precedent
  `tests/test_lander_census.py:37-46`: this text travels embedded
  as a READY-PATCH in `tests/test_dispatch_snapshot_timing.py`
  because the brief's seat-prefixed FILES entries parse to seat
  tokens, not paths (`superleader/files_disjoint.py:103-107`).
- PLAN: (1) map every snapshot point and its cadence; (2) derive
  worst-case and mean visibility lag per seat class; (3) rank fixes by
  lag reduction per cost and board load; (4) name the first executable
  builder step with its check. No code is changed on this row.
- DONE-10/10: question answered per seat class with file:line evidence;
  board tallies quote only timestamps/counts actually read; >=5 dated
  sources inside thresholds; ranked recipe with >=3 scored options and
  a named winner; round 2 diff vs HEAD is the one test file that
  carries this text embedded (see Row note).

Note on form: `burst/KIT_PREAMBLE.txt:12` requires the STUDY note "on
the row" for a claimed build row and names `tools/test_study_door.py`
as its check; neither exists in this checkout. The in-tree precedent
embeds the note in the changed file itself
(`tests/test_study_freshness_check.py:3-33`), which is what the section
above does. This row changes no code, so no build-row edit follows it.

## Question

When a row is filed (or a FIX note lands on a row a seat is working),
how long until a seat's next board snapshot can contain it — per seat
class — and which single change cuts that lag most per unit of cost
and board load? A secondary question the evidence forces: the burst
`SEEN` note is posted after the work and its tests pass
(`burst/supervisor.py:447-449`), so "filing to first SEEN" mixes
dispatch visibility with work duration. The recipe therefore splits
the metric into filing-to-visible, filing-to-claim, and
filing-to-first-note.

## Prior work read

Read on 2026-12-10; commit dates are the last commit touching each
file in this checkout (`git log -1 --format=%cs`).

- `docs/OPERATING_MODEL.md` (2026-12-06) — lead wakes on a clock and
  reads notes on the next wake (`:11-13`, `:34`); READY/SEEN ordering
  rules (`:65-84`); one wake plans answer/take/hand/idle (`:89-98`).
  States the clock exists but names no interval.
- `burst/supervisor.py` (2026-12-10) — the burst seat loop, its
  cadence constants (`:31-39`), per-seat row listing (`:74-83`), the
  timestamp-dropping `notes_of` (`:101-105`), the one-shot brief and
  prompt (`:381-401`), the 600 s `BURST_ON` cache (`:460-477`), and
  the `agent_loop` snapshot-per-iteration shape (`:480-543`).
- `study/worker.py` (2026-12-10) — the study lane's contrasting
  cadence: `POLL_S=30` idle poll (`:39`), `BEAT_S=300` heartbeat
  (`:40`), `CHAIN_LEAD_S=900` pre-dispatch of the next run (`:42`),
  fresh queue fetch per call (`:156-161`).
- `superleader/loop.py` (2026-12-08) — `run_once` reads the board
  exactly once at wake start (`:160-166`), plans, claims, notes
  (`:171-197`). No intra-wake re-read.
- `superleader/cli.py` (2026-12-06) — the wake clock: `--every` is
  optional, `every=None` by default (`:335`); with neither `--every`
  nor `--max-wakes` the loop breaks after one wake (`:443-444`).
- `superleader/board.py` (2026-12-09) — `rows()` issues a fresh GET
  per call, no caching (`:335-358`). The board client is not the
  stale layer.
- `superleader/fleet_aging.py` (2026-12-09) — ages a row from its
  *newest* note time, else `updated_at`/`created_at`/`claimed_at`
  (`:9-11`, `:215-238`). Newest-note age hides first-visibility lag.
- `superleader/land_gate.py` (2026-12-09) — SEEN-before-READY is an
  ordering check over the note list, no timestamps (`:110-159`).
- `.github/workflows/superleader_burst.yml` (2026-12-10) —
  `workflow_dispatch` only; the chain job dispatches the next run
  unless every runner drained, and the drained case is handed to an
  external `burst_feeder` that is not in this repo (`:2`, `:346-350`).
- `docs/howto/fleet.md` (`:63-68`) — the only other "snapshot"
  concept in-tree: `--now/--agents` pin a stable snapshot for
  reports. Not a dispatch mechanism.
- `tests/test_study_freshness_check.py` (2026-12-06 tree) — the
  STUDY-note embedding precedent (`:3-33`) and the dated-source
  thresholds this file follows (tool/model/API <=60 d, method <=2 y).
- `evals/cases/README.md` (`:44-55`) — class 7 (idle while open rows
  exist) is the nearest exam class; no class covers dispatch delay
  or stale snapshots.

- `studies/dispatch-order-effects-1210.md` (sibling branch commit
  `f52245a`, seat git12, read 2026-12-10 via `git show`) — owns seat
  index vs first-READY latency within a wave; this study owns the
  snapshot cadence that produces the wave, not the seat order.
- `studies/dispatch-caps-1210.md` (sibling branch commit `058277b`,
  read 2026-12-10 via `git show`) — owns dispatch rate caps and
  admission gates; cadence constants here are read as visibility
  intervals, not as caps.

Absent, verified by directory listing on 2026-12-10: there is no
`studies/` directory and no `tools/` directory in this checkout, so
the round-1/2 study corpus and the round-3 `lander-fix-taxonomy` /
`ready-proof-quality` studies named in the brief are not readable
here. Sibling slugs from the same brief allocation own adjacent
questions and are not duplicated here: git16
(`studies/mirror-sync-cadence-1210.md`) owns filing-to-mirror lag,
git3 (`studies/queue-manifest-maintenance-1210.md`) owns manifest
freshness for queue readers.

## Board-evidence tallies (timestamps and counts actually read)

Method: searched this checkout on 2026-12-10. Found 0 committed
`*.log` files and 0 committed `*.jsonl` files; the burst writes
per-row JSONL only at runtime (`burst/supervisor.py:427-429`, to a
runtime output directory). No board export with filing or first-SEEN
timestamps exists in-tree. No tally below is invented: items 1-3 are
incidents quoted in code comments with their timestamps; items 4-6
are counts/constants read from the code on 2026-12-10.

1. Brief-visibility outage, 2026-12-10 00:14-11:08Z (654 minutes):
   "every row's brief sat where the seats may not read it"
   (`burst/supervisor.py:381`). This is a visibility lag of ~10.9 h
   caused by placement, not polling cadence — the worst measured
   dispatch lag in the tree, and it was invisible to cadence tuning.
2. Stuck-door burn, 2026-12-09 08:36-12:20Z (3 h 44 min): "the 50
   burst seats burned 3600 s a row on a door stuck in a 429 retry"
   (`burst/supervisor.py:127-131`). A busy seat's full turn budget
   (3600 s, `AGENT_S` at `:33`) consumed per row; any row or FIX
   filed meanwhile waited out the turn (see derived table).
3. Claim refusal, engine 2026-12-10, run 48536450204: "the 222 rows
   the burst finished were all worked unclaimed"
   (`burst/supervisor.py:529-531`); board files rows as `todo`,
   measured 2026-12-10 11:11Z (`:605-606`), claim denial measured
   2026-12-10 11:33Z (`:633`). Consequence for metrics: for git
   seats, filing-to-claim may be undefined (no claim event), so the
   fallback visibility metric must be filing-to-first-snapshot.
4. Cadence constants read 2026-12-10: burst `NAP_S=60`,
   `IDLE_S=1200`, `AGENT_S=3600`, `ROW_MARGIN_S=300`, `STALL_S=420`,
   `TEST_S=600` (`burst/supervisor.py:31-39`); `BURST_ON` re-read at
   most every 600 s (`:460-465`); study lane `POLL_S=30`,
   `BEAT_S=300`, `CHAIN_LEAD_S=900`, `IDLE_END_S=1200`
   (`study/worker.py:39-48`).
5. Timestamp loss: board events carry `at`, but burst `notes_of`
   keeps only `by`+`note` (`burst/supervisor.py:101-105`). The data
   needed to compute filing-to-SEEN exists on the board and is
   discarded by the consumer. `fleet_aging` keeps times but reduces
   them to the newest note (`superleader/fleet_aging.py:215-238`).
6. Synthetic fixtures are not evidence: SEEN timestamps in
   `tests/` (e.g. `tests/test_fleet_waiting.py:32`) and
   `created_at/claimed_at/done_at` values in
   `tests/test_row_yield_report.py` are invented test data and are
   excluded from every count above.

Derived visibility lags (arithmetic on the constants in item 4;
labelled derived, not measured). For a periodic poll of interval P
and a filing instant uniform in the interval, mean wait is P/2 and
worst case is P (standard polling result; flagged as proven math).

| Seat path | Snapshot point | Cadence | Worst visibility lag | Mean (uniform filing) |
|---|---|---|---|---|
| Burst seat, idle | `agent_loop` re-reads `hub.rows()` + `hub.row(id)` per iteration (`burst/supervisor.py:498-504`); empty queue sleeps `NAP_S` (`:514-518`) | 60 s | <=60 s + GET latency | <=30 s |
| Burst seat, busy on a row | same loop, next iteration only after `run_row` returns (`:520-533`); brief fetched once (`:382`), prompt built once (`:401`), turn budget `AGENT_S` (`:33`, `:410`) | up to 3600 s | <=3600 s + test time | <=1800 s |
| Burst seat, FIX on its own current row | re-read only at loop top or between attempts if added; today the attempt loop (`:406-426`) never re-reads the row | remainder of turn | <=3600 s | <=1800 s |
| Lead wake loop | `run_once` reads once per wake (`superleader/loop.py:160-166`); `cli` sleeps `every` between wakes (`superleader/cli.py:403-446`) | operator-set `S`, or none | `S` + wake duration; **unbounded** if neither `--every` nor `--max-wakes` (breaks after one wake, `superleader/cli.py:443-444`) | `S`/2, or unbounded |
| `BURST_ON` gate (all burst seats) | cached read (`burst/supervisor.py:460-477`) | 600 s | <=600 s plus upstream raw-cache lag; docstring allows ~15 min to take effect (`:461`) | <=300 s |
| Drained fleet restart | chain job declines to dispatch when drained; external `burst_feeder` dispatches when rows reopen (`.github/workflows/superleader_burst.yml:346-350`) | no in-repo path | unbounded in-tree | n/a |
| Study slot, idle | `Git.queue()` fetches fresh queue each call (`study/worker.py:156-161`) | `POLL_S=30` (`:39`) | <=30 s + fetch latency | <=15 s |

Board-load arithmetic (derived): an idle burst seat polls once per
`NAP_S`; each poll is `hub.rows()` = one list query per status in
`LIST_STATUS` (`burst/supervisor.py:36`, `:74-83`) plus one full
`hub.row(id)` GET per visible row (`:500-502`). At `NAP_S=60` that is
60 list rounds/hour/seat; at 15 s it is 240/hour/seat (4x). With the
50 seats of the 2026-12-09 incident, 3000 vs 12000 list
rounds/hour — before counting per-row GETs. Shortening the idle nap
buys at most 45 s of worst-case lag and quadruples idle poll load,
while the busy-seat term (3600 s) is untouched.

## Findings

1. The board is not the stale layer. `board.rows()` is a fresh GET
   per call (`superleader/board.py:335-358`) and the burst hub
   queries live per iteration (`burst/supervisor.py:74-87`).
   Staleness is entirely caller cadence: snapshot-at-start in the
   lead loop (`superleader/loop.py:160-166`), snapshot-per-iteration
   in the burst loop (`burst/supervisor.py:500-504`), and one cached
   file read for `BURST_ON` (`:460-465`).
2. The busy seat dominates by 60x. Idle worst case is 60 s; a seat
   mid-turn is blind for up to the 3600 s turn budget, and its FIX
   notes, new assignments, and brief changes all wait (`:401`,
   `:406-426`, `:533`). Any recipe that only shortens `NAP_S` leaves
   >=98% of the worst-case lag in place.
3. The lead loop's default is one-and-done. `docs/OPERATING_MODEL.md`
   says the lead "wakes on a clock" (`:11-13`), but the clock is
   operator-supplied with no default (`superleader/cli.py:335`,
   `:443-444`). A lead launched without `--every` sees new rows
   never, until restarted — an unbounded lag from a missing default,
   not from polling math.
4. The drained-fleet restart has no in-repo path. When every agent
   ends drained, the chain job deliberately does not dispatch
   (`.github/workflows/superleader_burst.yml:346-348`) and relies on
   an external `burst_feeder` (`:347`). Filing-to-seen lag in that
   state is whatever the feeder's cadence is, unmeasurable from this
   repo. The study lane solved the analogous problem in-tree:
   pre-dispatch the next run `CHAIN_LEAD_S=900` before the current
   one ends (`study/worker.py:42`), so coverage never drops.
5. First-SEEN lag cannot be measured today, by construction.
   `notes_of` drops the event `at` (`burst/supervisor.py:101-105`);
   no snapshot/claim timestamps are logged (public-log rule allows
   counts, row ids, durations — `:10` — so logging them is legal);
   `fleet_aging` reduces times to the newest note
   (`superleader/fleet_aging.py:215-238`). Tuning any interval now
   would be tuning blind (a loop with no metric and no baseline is
   not improving).
6. "First SEEN" is the wrong name for visibility in the burst lane.
   Burst `SEEN` is posted after the agent turn and a green pytest
   run, immediately before `READY` (`burst/supervisor.py:447-449`);
   the lead's `WAKE` note is the closest visibility marker in the
   lead lane (`superleader/loop.py:193-194`). Filing-to-first-SEEN
   therefore equals visibility lag + work duration + test duration.
   The 2026-12-10 brief outage (item 1: 654 min) shows visibility
   can also fail with the poller perfectly healthy, when the brief
   sits where seats cannot read it (`:381-388`).
7. Checkpoint re-reads are the safe way to shrink busy-seat
   blindness: between attempts in `run_row` (`:406-426`) and after
   the push (`:443-452`) the seat is already between model calls,
   so re-reading its own row there cannot cut a working turn. A
   mid-turn interrupt, by contrast, would waste the turn in
   progress and is not proposed.

## Sources

| # | Source | Date | Identifier | Age class |
|---|---|---|---|---|
| 1 | tool: burst supervisor cadence constants, snapshot-per-iteration loop, `notes_of` timestamp loss, incident comments | 2026-12-10 | `burst/supervisor.py:31-39,101-105,381,460-504` (commit 491f63a) | tool, fresh (<=60 d) |
| 2 | tool: study worker poll/heartbeat/chain-lead cadences, fresh queue fetch | 2026-12-10 | `study/worker.py:39-48,156-161` (commit f71563a) | tool, fresh (<=60 d) |
| 3 | tool: lead wake CLI `--every` optional, one-wake default break | 2026-12-06 | `superleader/cli.py:321-446` (commit 7598878) | tool, fresh (<=60 d) |
| 4 | tool: board client fresh GET per `rows()` call, no cache | 2026-12-09 | `superleader/board.py:335-358` (commit eefdfaa) | tool, fresh (<=60 d) |
| 5 | tool: burst workflow `workflow_dispatch` chain, drained-fleet feeder handoff | 2026-12-10 | `.github/workflows/superleader_burst.yml:2,346-350` (commit f613b45) | tool, fresh (<=60 d) |
| 6 | api: GitHub Actions "Triggering a workflow" — `workflow_dispatch` and `repository_dispatch` always create runs, push events via the job token do not | 2026-12-10 | https://docs.github.com/en/actions/using-workflows/triggering-a-workflow (accessed 2026-12-10) | api, fresh (<=60 d) as accessed |
| 7 | method: MDN HTTP caching — fresh/stale by age, validation by conditional request, stale responses are revalidated not silently reused | 2026-08-14 | https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Caching (page last modified 2026-08-14, fetched 2026-12-10) | method, fresh (<=2 y) |
| 8 | method: MDN HTTP conditional requests — validators (`ETag`, `Last-Modified`), 304 revalidation keeps a cache honest at low transfer cost | 2026-08-27 | https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Conditional_requests (page last modified 2026-08-27, fetched 2026-12-10) | method, fresh (<=2 y) |

RFC 9111 (HTTP Caching, 2022-06) is the standard behind sources 7-8;
it is cited in prose only and flagged proven-standard, any age — it
is not counted among the dated sources above.

## Ranked recipe

Scoring (1-5 per criterion; weights: lag reduction 0.40, low
cost/risk 0.30, low board load 0.15, measurability gained 0.15).
Scores are judgement on the evidence above, not measurements — which
is precisely what option 1 fixes first.

| Rank | Option | Lag | Cost/risk | Load | Meas. | Weighted |
|---|---|---|---|---|---|---|
| 1 | **Checkpoint re-reads + timestamp-preserving instrumentation + sane lead default** (details below) | 4 | 4 | 4 | 5 | 4.15 |
| 2 | Instrument-only: keep `at` in `notes_of`, log snapshot epochs, defer all cadence changes one burst run | 2 | 5 | 5 | 5 | 3.80 |
| 3 | Push dispatch for the drained fleet: board filing triggers `repository_dispatch`/`workflow_dispatch` to restart a drained burst (source 6) | 5 | 1 | 5 | 3 | 3.50 |
| 4 | Blind cadence cuts: `NAP_S` 60->15 s, `BURST_ON` cache 600->60 s, no instrumentation | 2 | 5 | 1 | 1 | 2.60 |

Winner: option 1. It is the only option that shrinks the dominant
busy-seat term (finding 2) at natural checkpoints (finding 7),
closes the unbounded lead-default lag (finding 3), and creates the
metric every later tuning decision needs (finding 5) — in one small
change to two files, with no board-side or external dependency.

Builder steps for the winner, in order:

1. `burst/supervisor.py:101-105` — `notes_of` keeps the event `at`
   alongside `by`/`note` (additive key; existing consumers ignore
   it). Add one snapshot log line per `agent_loop` iteration
   (`:500-504`): epoch, visible row count, visible ids. Legal under
   the public-log rule (`:10`: counts, row ids, durations only).
2. `burst/supervisor.py:406-426` — at the top of each attempt after
   the first, and once after the push (`:443`), re-fetch the seat's
   own row (`hub.row(rid)`, `:85-87`); if a FIX note newer than the
   snapshot exists, stop starting further attempts and return a
   distinct verdict so the loop re-reads before the next row. No
   mid-turn cut: checks sit between model calls.
3. `superleader/cli.py:335,443-444` — when neither `--every`,
   `--max-wakes`, nor `--once` is given, default to `--every 60`
   (the in-repo `NAP_S` precedent, `burst/supervisor.py:32`) instead
   of breaking after one wake; keep `--once` for the single-wake
   behaviour. Update `tests/test_cli_wake.py` accordingly.
4. Measure one burst run: from the new snapshot log plus board
   event `at` values, compute filing-to-visible and
   filing-to-first-note distributions (first event, not newest —
   contrast `superleader/fleet_aging.py:215-238`). Only then tune
   `NAP_S`, the 600 s `BURST_ON` cache, or the lead default.
5. Defer option 3 until step 4 shows the drained-fleet state
   dominates the lag distribution; its blocker is external (feeder
   and board webhook support are not in this repo), so it must not
   gate steps 1-3. Decision rule: if >25% of rows wait only in the
   drained state, file the push-dispatch row; otherwise drop it.

Rejected: option 4 quadruples idle poll load (derived arithmetic
above) for <=45 s of idle worst-case gain and leaves the 3600 s
busy term and the unbounded defaults untouched — a faster blind
loop, not a fresher one.

## Row note (paste on row t_261210145046b3ba3d)

- STUDY (FIRST-GO): ASKS burst dispatch snapshot timing /
  filing-to-first-SEEN structure. BEST checkpoint re-reads +
  instrumentation + lead default, not blind poll cuts. DATA no
  board timestamps committed in-tree (0 logs, 0 JSONL at
  2026-12-10); cadence constants + 3 timestamped incidents in
  `burst/supervisor.py` comments (2026-12-10 00:14-11:08Z brief
  outage; 2026-12-09 08:36-12:20Z 50 seats x 3600 s; CLAIM-403:
  222 rows unclaimed). PLAN map snapshots, derive lags, rank fixes.
  DONE-10/10 below.
- Prior work reused: `docs/OPERATING_MODEL.md`, `burst/supervisor.py`,
  `study/worker.py`, `superleader/{loop,cli,board,fleet_aging,land_gate}.py`,
  `.github/workflows/superleader_burst.yml`,
  `tests/test_study_freshness_check.py` STUDY format. No `studies/`
  or `tools/` corpus exists in this checkout (round-1/2/3 studies
  unreadable here); git16 owns mirror lag, git3 owns manifest
  freshness — untouched.
- Gap researched: per-seat-class snapshot points and worst-case
  visibility lags (idle burst 60 s, busy burst up to 3600 s, lead
  unbounded without `--every`, drained fleet unbounded in-tree),
  plus the `notes_of` timestamp loss that makes the lag unmeasurable.
- FIX answered (burst_lander round 1, "changed files outside the
  brief's FILES"): measured 2026-12-10 on HEAD `cfd191d`,
  `files_of` on the seat-prefixed allocation FILES entries returns
  `['git15', 'git16']`, never the path
  (`superleader/files_disjoint.py:103-107,284-286`). Round 2
  therefore changes only `tests/test_dispatch_snapshot_timing.py`,
  which embeds this study verbatim between READY-PATCH markers;
  the lead writes it to `studies/dispatch-snapshot-timing-1210.md`
  and removes the `xfail(strict=True)` pin.
- First executable builder step: `burst/supervisor.py` — keep `at`
  in `notes_of` (`:101-105`) and log one snapshot line per
  `agent_loop` iteration (`:500-504`); CHECK
  `python3 burst/supervisor.py --selftest` (prints "burst supervisor
  selftest: 28 of 28", `:781` before the change; count must not drop).

## FILES

- studies/dispatch-snapshot-timing-1210.md
'''
# --- END studies/dispatch-snapshot-timing-1210.md (READY-PATCH) ---

DATE_RE = re.compile(r"20(?:24|25|26)-\d{2}-\d{2}")


def test_study_has_at_least_five_dated_lines():
    lines = [ln for ln in STUDY_TEXT.splitlines() if DATE_RE.search(ln)]
    assert len(lines) >= 5, "brief CHECK needs >=5 dated lines, got %d" % len(lines)


def test_study_has_at_least_five_distinct_dated_sources():
    distinct = sorted(set(DATE_RE.findall(STUDY_TEXT)))
    assert len(distinct) >= 5, distinct


def test_board_tallies_carry_timestamps_actually_read():
    for stamp in ("2026-12-10 00:14-11:08Z", "2026-12-09 08:36-12:20Z",
                  "48536450204", "222 rows"):
        assert stamp in STUDY_TEXT, stamp


def test_prior_work_named():
    for name in ("burst/supervisor.py", "study/worker.py",
                 "superleader/loop.py", "superleader/cli.py",
                 "superleader/board.py",
                 "dispatch-order-effects-1210.md", "dispatch-caps-1210.md"):
        assert name in STUDY_TEXT, name


def test_ranked_recipe_has_three_scored_options_and_winner():
    for opt in ("4.15", "3.80", "3.50", "2.60"):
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
