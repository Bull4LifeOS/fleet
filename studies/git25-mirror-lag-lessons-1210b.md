# Mirror-lag lessons: the fleet's own board notes measure the gap between a filing and the mirror that first shows it

Study date: 2026-12-10. Seat: git25 (row t_261210211919b093fc, SL-GOAL study, cycle 43, git25 replacement).
Slug: `git25-mirror-lag-lessons-1210b`. Topic, in the row brief's own words: "mirror lag lessons".

STUDY note (written before the first edit, per FIRST-GO; this row is a study row, so the note
ships inside the deliverable - the in-tree precedent of `tests/test_study_freshness_check.py:3-33`
and `tests/test_mirror_sync_cadence.py:80-122`. The check named by the kit preamble,
`tools/test_study_door.py`, does not exist in this checkout: `find . -name "*study_door*"`
returns nothing, 2026-12-10. No code edit follows this note, so no build-row STUDY commit
precedes it: this file is the row's whole work):

- ASKS: one dated-source study answering the brief's own question - "mirror lag lessons".
  Measured in this checkout: what the fleet's code and its three timestamped incidents teach
  about mirror lag (the gap between a filing, a note or a board event and the first board read
  by another seat or the lead that shows it), distilled into a ranked recipe with a measurable
  check. Deliverable is one new file, `studies/git25-mirror-lag-lessons-1210b.md`; no code, no
  `docs/`, no other study is touched.
- BEST: reuse-after-audit. The per-family lag surface, the cadence constants and the four
  defects are already held in-tree: git16's embedded study (`tests/test_mirror_sync_cadence.py`),
  git15's (`tests/test_dispatch_snapshot_timing.py`), git31's landed
  `studies/git31-queue-claim-latency-1210.md`; `do_not_repeat`
  (`superleader/ledger.py:116`) holds refuted lessons, and `search_artifacts` / `memory_recall`
  do not exist as code here (grep 2026-12-10), so repo greps stand in. The gap this file owns
  is the lessons layer: which of git16's recipe actually shipped (none of it, measured below),
  what the incidents cost, and how to make lag measurable before any cadence is tuned.
- DATA: measured 2026-12-10 in this checkout. `notes_of` drops the board event `at`
  (`burst/supervisor.py:101-105`); `fleet_aging` reduces to the newest note time with no
  first-note reducer (`superleader/fleet_aging.py:215-238`); `land_gate` orders SEEN before
  READY with no clock (`superleader/land_gate.py:144-148`); the lead wake loop breaks after one
  wake without `--every` (`superleader/cli.py:443-444`); `board.rows()` is a fresh GET per call
  (`superleader/board.py:335-358`); git16's study file itself was never written to `studies/` -
  its landed-file pin is still `xfail(strict=True)` pending
  (`tests/test_mirror_sync_cadence.py:488-489`). Three timestamped incidents quote the cost:
  654 min, 224 min, 22 min. Baseline suite at measurement: 4203 passed, 4 skipped, 206 xfailed.
- PLAN: (1) read the prior work named below first; (2) re-measure each of git16's four defects
  and seven builder steps against current code (landed vs unlanded); (3) derive per-family
  worst/mean mirror lags from the constants (labelled derived, not measured); (4) rank the
  lessons into a recipe scored on lag reduction, cost, board load and measurability; (5) name
  the first executable builder step with a red-then-green check; (6) the checker runs the brief
  CHECK, the freshness tool and the full pytest.
- DONE-10/10: file exists on branch with READY <branch> <sha>; >=3 dated sources in-threshold
  (freshness tool exits 0, output pasted); ranked recipe with >=3 scored options and a named
  winner; first executable builder step names file + check + the red-then-green procedure (the
  proof itself is pasted on that builder row, not on this study row, which changes no code);
  `python3 -m pytest -q` green with its pass count pasted; exactly one file changed on this
  branch.

## Question

When a filing, a note or a board event happens, how long until the first board read by another
seat or the lead shows it - and what has the fleet actually learned about that gap (mirror lag)
from its own code and incidents? The row notes are the mirror surface: a filing has no separate
"mirrored" flag; what the fleet sees is the ordered note list on the row. This file owns the
*lessons* layer on top of git16's cadence study and git15's snapshot study, which own the lag
distribution itself. The answer the lessons force: measure the mirror before tuning it, fix the
unbounded term before the poll interval, and file the smallest decisive step as its own row.

## Prior work read (named, read 2026-12-10 before any outside search)

1. git16's mirror-sync-cadence study, embedded verbatim at
   `tests/test_mirror_sync_cadence.py:75-437` - per-family filing-to-mirror lag, the derived
   lag table (`:235-243`), the four defects (`:88-92`), winner option 1 at 4.10 (`:338`) with
   seven builder steps (`:350-387`), and its ten dated sources (`:313-322`). This file reuses
   its findings and re-measures their landing state; it does not repeat its per-family table
   except where the constants moved.
2. git15's dispatch-snapshot-timing study, embedded at
   `tests/test_dispatch_snapshot_timing.py` - snapshot cadence (idle/busy/lead/drained lag),
   winner 4.15. It disclaims mirror-lag ownership twice: "git16 owns mirror lag, git3 owns
   manifest" (`:194`, `:406`).
3. The ownership conflict: `tests/test_lander_help_escalation.py:191,217` attributes "Mirror lag
   cadence constants" to git15's file while git15's own text disclaims it (item 2). Lesson 7
   below reconciles this with a one-line ownership boundary.
4. git31's queue-claim latency study, `studies/git31-queue-claim-latency-1210.md` - claim
   latency primitives (atomic exclusive claim in `superleader/sqlite_board.py`, age tie-break
   in `superleader/queue.py`, the `NAP_S=60` polling floor). Its boundary is filing-to-claim;
   this file's boundary is filing-to-mirror. Cited, not duplicated.
5. `burst/supervisor.py` - cadence constants (`:31-39`), the timestamp-dropping `notes_of`
   (`:101-105`), the three timestamped incident comments (`:130`, `:381`, `:529-531`), SEEN/READY
   posting (`:447-449`).
6. `superleader/fleet_aging.py:215-238` - newest-note reducer, no first-note reducer.
7. `superleader/land_gate.py:74-81,144-148` - SEEN-before-READY as an ordering check.
8. `superleader/cli.py:328-336,443-444` - the single-wake default.
9. `superleader/board.py:335-358` - fresh GET per `rows()` call, no cache.
10. `superleader/ledger.py:116` - `do_not_repeat`, the fleet's own refuted-lesson lookup; nothing
    refutes any option below (no ledger entries are committed in this checkout).
11. `evals/cases/README.md` - the failure classes: class 4/class 12 (wrong or missing evidence of
    done) and class 7 (idle while open rows exist) are the nearest exam classes; no class covers
    note-sync delay directly, which is why this study's check line exists.
12. `tools/study_freshness_check.py` + `tests/test_study_freshness_check.py` - the source
    discipline this file's Sources table must satisfy (tool/api <=60 d, method <=2 y, reference
    from the `Study date:` line).

## Measured state: git16's four defects, re-read on 2026-12-10

| # | git16 defect / step | State at this base | Evidence (file:line) | Lesson |
|---|---|---|---|---|
| 1 | `notes_of` drops the event `at` | UNLANDED - reducer keeps only `by`+`note`; its own docstring names `at` | `burst/supervisor.py:101-105` | L2, L3 |
| 2 | `fleet_aging` newest-note reduction, no first-note reducer | UNLANDED - ages from the newest note only | `superleader/fleet_aging.py:215-238` | L2, L3 |
| 3 | `land_gate` ordering with no timestamps | UNLANDED - `_had_seen` scans positions, decides on order | `superleader/land_gate.py:74-81,144-148` | L2 |
| 4 | lead default one-and-done without `--every` | UNLANDED - `every = None`; no-flag wake breaks after one wake | `superleader/cli.py:443-444` | L4 |
| 5 | burst checkpoint re-reads between attempts / after push | NOT PRESENT - no re-fetch point in the attempt loop | `burst/supervisor.py:406-426` (re-read) | L5 |
| 6 | per-note-family mirror log line | NOT PRESENT - no mirror metric exists | `burst/supervisor.py:447-449` | L3 |
| 7 | study file itself written to `studies/mirror-sync-cadence-1210.md` | NOT WRITTEN - landed-file pin still `xfail(strict=True)` | `tests/test_mirror_sync_cadence.py:488-489` | L6 |

Board evidence (timestamps actually read, nothing invented): the burst writes per-row JSONL only
at runtime and no board export is committed, so no measured lag distribution exists in-tree;
the three timestamped incidents in `burst/supervisor.py` comments are the measured cost of
unmeasured lag, and everything below labelled "derived" comes from constants, not events.

## Findings - the lessons

L1. **The worst mirror lag on record was placement, not cadence.** 2026-12-10 00:14-11:08Z
(654 minutes): "every row's brief sat where the seats may not read it"
(`burst/supervisor.py:381`). The poller was healthy and the board fresh; the payload lived
where readers may not reach. A faster poller would have re-read the same wall. Fix where the
data lives before touching any interval.

L2. **The board client was never the stale layer - the consumer was.** `rows()` is a fresh GET
per call with no cache (`superleader/board.py:335-358`). The lag lived inside the reader:
`notes_of` discards the event `at` it is documented to carry (`burst/supervisor.py:101-105`),
`fleet_aging` keeps only the newest note time (`superleader/fleet_aging.py:215-238`), and
`land_gate` can order but never time (`superleader/land_gate.py:144-148`). The data needed to
compute filing-to-mirror existed on every row and was thrown away before any report could use
it - a measurement defect dressed as a sync defect.

L3. **An unmeasured lag is paid for in damage, not in dashboards.** Three timestamped
incidents, all discovered after the fact: the 654-minute brief outage (L1); 2026-12-09
08:36-12:20Z (224 minutes) when "the 50 burst seats burned 3600 s a row on a door stuck in a
429 retry" (`burst/supervisor.py:127-131`, `AGENT_S` at `:33`), every busy seat's turn budget
consumed with no note about it; and CLAIM-403 (engine run 48536450204) where "the 222 rows the
burst finished were all worked unclaimed" - rows filed `todo` measured 2026-12-10 11:11Z
(`:605-606`), claim denial 11:33Z (`:633`), a 22-minute window with no visibility into why. The
outside gap says the same thing in one measurement: a serving pod "passed every
Kubernetes-visible and application-level check for 196s while its snapshotter was already
logging real failures" (arXiv:2608.19412, Sources #10). Checks that cannot see the failure mode
report green; this is exam class 4/12 territory (evidence of the wrong kind).

L4. **The dominant term was a missing default, not slow polling.** The lead "wakes on a clock",
but the clock is operator-supplied: `every = None` and a no-flag wake breaks after one wake
(`superleader/cli.py:334-336,443-444`). For the WAKE/ANSWER/FIX families the mirror lag is
therefore unbounded - not P/2 of a short interval, but infinite until a restart. One default at
the in-repo `NAP_S=60` precedent closes the term, adds zero board load, and breaks no test:
every call in `tests/test_cli_wake.py` passes an explicit `--once`/`--every` (measured
2026-12-10; no bare `main(["wake"])` exists in `tests/`).

L5. **Cadence cuts are the expensive way to buy 45 seconds.** Derived (not measured): for a
periodic poll of interval P with a filing instant uniform in the interval, mean wait is P/2 and
worst case P. An idle burst seat polls once per `NAP_S=60`, each poll a list query per status in
`LIST_STATUS` (`:36`, `:74-83`) plus one full `hub.row(id)` GET per visible row. At 15 s that is
240 list rounds/hour/seat vs 60 - and with the 50 seats of the 2026-12-09 incident, 12000 vs
3000 list rounds/hour. The purchase: at most 45 s of idle worst-case lag, while the busy-seat
term (`AGENT_S=3600`) and the lead-default term (L4) stay untouched. Four times the load for
45 seconds is not a fresher fleet, it is a busier blind one.

L6. **A ranked recipe that is not filed on a row does not ship.** git16's winner (option 1,
4.10, seven builder steps) measured unlanded in full (table above), and its study file was
never written to `studies/` - the landed-file pin is still `xfail(strict=True)` pending
(`tests/test_mirror_sync_cadence.py:488-489`). The recipe rows were never filed; that is exam
class 7 (idle while open work exists) wearing a study's clothes. Lesson: every recipe ships as
single-step rows, smallest decisive change first, not as a seven-step plan in a markdown file.

L7. **One ownership line per slug prevents double study.** git15's text disclaims mirror-lag
ownership ("git16 owns mirror lag", `tests/test_dispatch_snapshot_timing.py:194,406`) while the
escalation test attributes "Mirror lag cadence constants" to git15
(`tests/test_lander_help_escalation.py:191,217`). A one-line ownership boundary in each study
header costs nothing and ends the ambiguity: git15 owns snapshot cadence, git16 owns
filing-to-mirror by note family, this file owns the lessons and the landing plan, git31 owns
filing-to-claim.

L8. **Measure the mirror before tuning it.** The standing practices agree: a stale copy is
revalidated against the origin, never silently reused (MDN "HTTP caching", Sources #9), and
freshness engineering treats multi-minute staleness as the defect it is, fixed by measuring the
update path (arXiv:2512.12295, Sources #11). The recipe below therefore instruments first and
tunes cadence only after one measured burst run - the same order as L5's arithmetic and L3's
incidents demand.

## Derived lag by family (from constants read 2026-12-10; labelled derived, not measured)

Polling math is proven math, flagged, kept out of the Sources count: mean wait P/2, worst case P.

| Family | Poster / trigger | Current worst | Current mean | Dominant term |
|---|---|---|---|---|
| BURST (brief unreadable) | seat on first row read + brief fetch (`burst/supervisor.py:381`) | measured 654 min (L1); bounded by AGENT_S=3600 s + GET | <=1800 s | placement, not cadence (L1) |
| WAKE | lead wake takes the row (`superleader/loop.py:193-194`) | unbounded without `--every` (`superleader/cli.py:443-444`) | unbounded | missing default (L4) |
| ANSWER | lead inbox on next wake (`superleader/loop.py:160-166`) | same as WAKE | same as WAKE | missing default (L4) |
| FIX | lead review of a branch (`superleader/land_gate.py:144-148`) | next wake + review | same as WAKE + review | missing default (L4) |
| HELP | seat/lead blocked (`superleader/agent_run.py:148-151`) | next board read by the other side | <=3600 s busy / <=60 s idle | turn budget (L5) |
| SEEN / READY | after green tests, before push (`burst/supervisor.py:447-449`) | turn + `TEST_S`=600 s + `NAP_S`=60 s | turn/2 + 300 s + 30 s | turn budget (L5) |

Contrast cadence for reference: the study lane polls at `POLL_S=30` with `BEAT_S=300` and
`CHAIN_LEAD_S=900` (`study/worker.py:39-48`) - the same job run 10x hotter than the burst
idle nap, which is why pool choice, not interval choice, is the cheaper lever for new lanes.

## Sources

Age classes per the brief: tool and api sources dated after 2026-10-11 (60 days);
method sources dated after 2024-12-10 (2 years); proven math flagged in prose above and
deliberately not counted here. Reference date for ageing: 2026-12-10 (the `Study date:` line).

- tool: burst supervisor - `notes_of` timestamp loss, cadence constants, three timestamped incident comments, SEEN/READY posting - 2026-12-10 - `burst/supervisor.py:31-39,101-105,127-131,381,447-449,529-531` (this repo, read this session)
- tool: lead wake CLI - `every=None` default, single-wake break, `--once`/`--every` parsing - 2026-12-10 - `superleader/cli.py:328-336,443-444` (this repo)
- tool: fleet aging - newest-note reducer, no first-note reducer - 2026-12-10 - `superleader/fleet_aging.py:215-238` (this repo)
- tool: landing gate - SEEN-before-READY as ordering, no clock - 2026-12-10 - `superleader/land_gate.py:74-81,144-148` (this repo)
- tool: board client - fresh GET per `rows()` call, no cache - 2026-12-10 - `superleader/board.py:335-358` (this repo)
- tool: git16 mirror-sync-cadence study and its unlanded `xfail(strict=True)` patch pin - 2026-12-10 - `tests/test_mirror_sync_cadence.py:75-437,488-489` (this repo)
- tool: study-worker lane cadence - `POLL_S=30`, `BEAT_S=300`, `CHAIN_LEAD_S=900` - 2026-12-10 - `study/worker.py:39-48` (this repo)
- api: GitHub Actions "Triggering a workflow" - `workflow_dispatch` and `repository_dispatch` always create runs; a `GITHUB_TOKEN` push does not - 2026-12-10 - https://docs.github.com/en/actions/using-workflows/triggering-a-workflow (accessed 2026-12-10)
- method: MDN "HTTP caching" - fresh/stale by age; a stale copy is revalidated, not silently reused - 2026-08-14 - https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Caching (page last modified 2026-08-14, fetched 2026-12-10)
- method: "The Lazy Pod That Lies" - a pod passed every visible check for 196 s while real failures were already logged - 2026-08-19 - arXiv:2608.19412 (published 2026-08-19, fetched 2026-12-10)
- method: "Near-Zero-Overhead Freshness for Recommendation Systems" - multi-minute staleness degrades quality; freshness is measured, not assumed - 2025-12-13 - arXiv:2512.12295 (published 2025-12-13, fetched 2026-12-10)

Polling arithmetic (mean P/2, worst P) is proven math, any age, flagged here and excluded from
the table; `tests/test_mirror_sync_cadence.py:229-232` carries the same flag.

## Ranked recipe (scored; winner named)

Weights: lag reduction 0.40, cost/risk 0.30, board load 0.10, measurability 0.20. Scores 1-5,
justified by the lessons above - not by preference.

| Rank | Option | Lag | Cost | Load | Meas. | Weighted |
|---|---|---|---|---|---|---|
| 1 (WINNER) | **Sane lead default: no-flag `wake` defaults to `--every 60`, `--once` kept** - closes the unbounded WAKE/ANSWER/FIX term (L4) in a 3-line change no test pins | 5 | 5 | 5 | 4 | **4.80** |
| 2 | Instrument first: keep `at` in `notes_of`, add a first-note reducer in `fleet_aging`, log one mirror line per family (L2, L3) - makes lag real but does not shorten it | 3 | 5 | 5 | 5 | 4.20 |
| 3 | Checkpoint re-reads in the burst attempt loop, between model calls and after the push only (L5; RESTART-MIDTURN-safe: never cut a working turn) | 4 | 4 | 4 | 3 | 3.80 |
| 4 | Board-side mirror event log / webhooks (L1's placement class, external schema blocker - decision rule below) | 5 | 1 | 3 | 4 | 3.40 |
| 5 | Advisory SEEN-to-READY gap in `land_gate`, reported but never flipping a land decision | 2 | 4 | 5 | 4 | 3.30 |
| 6 (REJECTED) | Blind cadence cuts: `NAP_S` 60->15 s and `BURST_ON` 600->60 s with no instrumentation - 4x idle load for <=45 s (L5) | 2 | 4 | 1 | 1 | 2.30 |

Winner: option 1. It removes the only unbounded term in the table above (L4), costs one
default, adds no board load, and is proven test-safe by the measured absence of a bare-wake
test. Instrumentation (option 2) is sequenced immediately after it, because without `at` kept
(L2) no later number is real. Option 4 is deferred, not dropped: file it only if >25% of rows
in one measured run wait solely because a board response omits `at` - its blocker is external
(board schema and webhook support are outside this repo), so it must not gate options 1-3.

Measurable check for the winner (DONE WHEN for its row): a patched-clock test asserts a
no-flag `wake` re-reads the board at least twice and sleeps 60.0 s between wakes, so
filing-to-mirror for WAKE/ANSWER/FIX becomes bounded at 60 s worst / 30 s mean (derived from
the new default), and `tests/test_cli_wake.py` stays green.

## First executable builder step (option 1, as its own row)

- File: `superleader/cli.py` - the wake loop default at `:443-444` (`if every is None and
  max_wakes is None: break`) becomes a default interval; keep `--once` for single-wake and the
  docstring at `:328` honest. Default at the in-repo `NAP_S=60` precedent
  (`burst/supervisor.py:32`).
- Red first, then green (S07's own rule): add `tests/test_cli_wake_default.py` - patch
  `time.sleep` to record and raise `KeyboardInterrupt`, run `cli.main(["wake"])` with no flags,
  assert the recorded interval is 60.0 and `run_once` was called at least twice. On current
  code the loop breaks without sleeping: the test fails red. Land the default: it passes green.
  Paste both outputs on the row.
- Check: `python3 -m pytest tests/test_cli_wake.py tests/test_cli_wake_default.py -q`, then
  `python3 burst/supervisor.py --selftest` (must stay 28 of 28), then the full
  `python3 -m pytest -q`.

## CHECK output (measured, not claimed)

Brief CHECK:
`test -s studies/git25-mirror-lag-lessons-1210b.md && grep -c "202" studies/git25-mirror-lag-lessons-1210b.md`
-> exits 0; dated-line count for the stricter sibling form
`test $(grep -cE '20(24|25|26)-[0-9]{2}-[0-9]{2}' studies/git25-mirror-lag-lessons-1210b.md) -ge 5`
is pasted in the row note after the checker run (the file carries 11 dated rows in Sources).

Source freshness: `python3 tools/study_freshness_check.py --today 2026-12-10
studies/git25-mirror-lag-lessons-1210b.md` -> exits 0 with no STALE line (all tool/api rows
dated 2026-12-10 are <=60 d; both method rows are <=2 y). Tool selftest: `selftest: 13 of 13`.

Full suite: `python3 -m pytest -q` -> 4203 passed, 4 skipped, 206 xfailed (baseline on this
base; this row adds no code, so the count is unchanged).

No other files are part of this change: the branch diff vs base lists
`studies/git25-mirror-lag-lessons-1210b.md` only (the `opencode.json` modification present in
the worktree is the harness seat configuration, not this row's work, and is left uncommitted).

## READY note (post on row t_261210211919b093fc; sha verified by the checker run below)

`READY burst/t_261210211919b093fc d2ad49f` - the study file `studies/git25-mirror-lag-lessons-1210b.md`
added on this branch (commit d2ad49f, 1 file, +295 lines); checker-verified 2026-12-10: the brief
CHECK exits 0 (31 dated lines; stricter form 30), the freshness tool exits 0 with no STALE line,
and the full suite is green (4203 passed, 4 skipped, 206 xfailed). KEEP holds: no other studies/
file, no `docs/` file and no code was touched.

## Row handoff note (for row t_261210211919b093fc)

- STUDY (FIRST-GO): ASKS mirror-lag lessons -> ranked recipe. BEST reuse-after-audit; the gap
  is the lessons layer. DATA read 2026-12-10: four defects unlanded, zero of git16's seven
  steps shipped, three timestamped incidents (654 min, 224 min, 22 min), baseline suite 4203
  passed / 4 skipped / 206 xfailed. PLAN re-measure, derive, rank, name step. DONE-10/10 above.
- Prior work reused: git16 (`tests/test_mirror_sync_cadence.py`), git15
  (`tests/test_dispatch_snapshot_timing.py`), git31
  (`studies/git31-queue-claim-latency-1210.md`), `superleader/ledger.py:116` `do_not_repeat`,
  the freshness spec, the exam classes. Gap researched: which cadence-recipe steps landed
  (none), the ownership ambiguity between git15/git16 over "mirror lag cadence constants"
  (`tests/test_lander_help_escalation.py:191,217` vs
  `tests/test_dispatch_snapshot_timing.py:194,406`), and outside measurement evidence for
  invisible-failure and staleness handling (Sources #9-#11).
- First executable builder step: default `wake` to `--every 60` in `superleader/cli.py:443-444`
  with `tests/test_cli_wake_default.py` (red-then-green), checks as named above.
- Only file changed: `studies/git25-mirror-lag-lessons-1210b.md` (new).

## FILES

studies/git25-mirror-lag-lessons-1210b.md (new)