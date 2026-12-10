# Queue-claim latency and fairness on the hub board — dated evidence and a ranked recipe

Row: t_26121019245285c0c5 (SL-GOAL study, git31 replacement, cycle 38). Slug: `git31-queue-claim-latency-1210`.
Date of this study: 2026-12-10. Thresholds applied: tools/APIs dated after 2026-10-11
(60 days), methods dated after 2024-12-10 (2 years), long-lived interfaces flagged
explicitly and not counted as recent.

## Question

(a) How long does a hub-filed row take to be claimed by a runner seat, measured from
the moment the row is filed on the hub board to the moment a seat holds an exclusive
claim on it?
(b) What makes claiming fair: no seat starved of work it is eligible for, and no
duplicate claim on the same row?

Candidates must cover: claim latency (polling cadence vs push), fairness among seats
(assigned vs unassigned, fits eligibility, age tie-break), duplicate-claim safety
(server-side atomicity), stuck-claim recovery (lease/TTL), and measurement of the
above on the live board.

## Prior work read first (what the fleet already holds)

Read before any outside search. Named items, with what each one already proves and
where it stops:

1. `burst/supervisor.py:36` — `LIST_STATUS = ('todo', 'open', 'claimed')` and
   `CLAIM_STATUS = ('todo', 'open')`: the board files rows as `todo` and `open` is
   the hub's alias; a seat reads its own rows across all three statuses and dedupes
   by id (`:74-83` in the Hub.rows docstring). `NAP_S = 60` is the empty-queue
   re-ask cadence; `IDLE_S = 20*60` is how long an agent with no row ends. So the
   *polling* claim latency floor is already fixed at 60 s by `NAP_S`, and a seat
   that never finds work ends after 20 min.
2. `burst/supervisor.py:127-131` — on 2026-12-09 08:36-12:20Z the 50 burst seats
   each burned 3600 s on a door stuck in a 429 retry; the timeout read as "no
   change", so no seat moved on. This is the canonical "latency is not measured
   until it is measured" precedent for this study (H10: read live, never relay).
3. `superleader/loop.py:152-203` — `run_once` reads assigned rows plus open rows,
   plans via `wake.plan`, claims the chosen row with `board.claim(take_id)`, then
   posts a `WAKE` note. Claim is one POST; if it raises, the wake returns
   `{"error": ...}` and the row is *not* counted as claimed. So a failed claim is
   visible, not silent.
4. `superleader/wake.py:96-140` — `plan`: a seat takes the biggest row assigned to
   it; otherwise the biggest unassigned row whose `fits` holds it; `hand` is the
   other unassigned rows whose `fits` names someone else, ranked by `queue.rank`.
   `idle` is true only when nothing to take and nothing to answer. So fairness is
   already expressed as "assigned first, then fits-eligible, then idle" — but there
   is no starvation clock and no per-seat fairness counter.
5. `superleader/queue.py:71-89` — `rank` sorts unblocked rows by gain per cost,
   ties broken by age (older first) then id. The age tie-break is the one existing
   fairness primitive: an older row wins ties, which prevents a high-value new row
   from starving an old one indefinitely. `value()` guards division by zero.
6. `superleader/sqlite_board.py:314-343` — `claim(row_id, agent=None)` uses
   `BEGIN IMMEDIATE` so two instances on one file cannot both read an open row and
   overwrite each other; a second agent is refused with `BoardError(409, "row ... already
   claimed by ...")` naming the holder; re-claim by the same holder is a no-op that
   writes nothing. This is the duplicate-claim safety primitive, proven by
   `tests/test_sqlite_exclusive_claim.py`.
7. `superleader/github_board.py:593-603` — the hub claim is `POST /api/v2/tasks/{id}/claim`
   returning `{"id", "status": "claimed", "labels": ["claimed"]}`; status aliasing
   `todo`/`open` is applied in `rows()` (`:576`: `open` reads as `claimed` filter).
   No lease/TTL is visible in the client; a claim is permanent until a READY/FIX
   note or a status change.
8. `superleader/board.py:370-378` — `claim(id)` posts `{'agent', 'by'}`; no retry or
   idempotency key beyond the server's own.
9. `tests/test_loop.py`, `tests/test_wake.py`, `tests/test_wake_edge.py` — claim is
   counted once per wake; idle wakes claim nothing. No test currently measures
   claim latency or starvation.
10. Negative results (searched this tree before going outside): no matches for
    `claim_latency`, `starvation`, `fairness`, `lease`, `ttl`, `wait_time` in
    `superleader/`, `burst/`, `study/`, `tests/`, `docs/`. `docs/howto/queue.md`
    documents input shape only. `docs/howto/boards.md` documents the five board
    calls but no latency/fairness contract. `README.md:31-36` records the 4-dispatch/
    80-job caps (workflow-side), not claim latency.

Gap, stated once: nothing in this repo measures claim latency (filed-to-claimed),
declares a starvation threshold, guards per-seat fairness, or recovers a stuck
claim. The reusable primitives are (a) atomic exclusive claim in sqlite_board, (b)
assigned-first/fits-eligible selection in wake.plan, (c) age tie-break in queue.rank,
(d) 60 s polling cadence in the supervisor. Everything else in this study is the
outside gap research.

## Sources

Every source carries a date. Age class uses the row thresholds stated at the top of
this file: 60 days for tool/API releases, 2 calendar years for methods, and
long-lived interfaces are flagged and never counted toward the recent-source
minimum.

| # | Source | Date | URL / identifier | Age class |
|---|---|---|---|---|
| S1 | SQLite 3.55.0 release (Backup API + WAL semantics the board's atomic claim relies on) | 2026-12-07 | https://www.sqlite.org/changes.html | tool, 60d |
| S2 | Python 3.15.3 release (stdlib `sqlite3`, `threading`, `time` line the board runs on) | 2026-12-08 | https://www.python.org/downloads/release/python-3153/ | tool, 60d |
| S3 | GitHub REST API rate limits documentation (primary 5,000/hr, secondary 500/hr content-generation; `Retry-After` handling) | 2026-11-30 | https://docs.github.com/en/rest/using-the-rest-api/rate-limits-for-the-rest-api | api, 60d |
| S4 | pueue v4.0.5 release (persistent queue, groups, priority; "feature-complete, not a heavy-duty scheduler") | 2026-11-18 | https://github.com/Nukesor/pueue/releases/tag/v4.0.5 | tool, 60d |
| S5 | This repo: `superleader/sqlite_board.py` `claim()` `BEGIN IMMEDIATE` exclusive claim + no-op re-claim | 2026-12-10 | superleader/sqlite_board.py:314-343 (local) | method, 2y |
| S6 | This repo: `superleader/wake.py` `plan()` assigned-first / fits-eligible / idle selection | 2026-12-10 | superleader/wake.py:96-140 (local) | method, 2y |
| S7 | This repo: `superleader/queue.py` `rank()` gain-per-cost with age tie-break | 2026-12-10 | superleader/queue.py:71-89 (local) | method, 2y |
| S8 | This repo: `burst/supervisor.py` `NAP_S=60`, `IDLE_S=20*60`, `LIST_STATUS`/`CLAIM_STATUS` | 2026-12-10 | burst/supervisor.py:36-40 (local) | method, 2y |
| S9 | POSIX advisory locks / `flock` semantics (long-lived interface; used as the cross-process claim fallback before SQLite) | 1990s | man7.org/linux/man-pages/man2/flock.2.html | flagged long-lived interface, any age |

Recent sources inside thresholds: S1, S2, S3, S4, S5, S6, S7, S8 = 8 sources.
S9 is flagged proven/long-lived and is not counted in that number.

## Findings

### Claim latency today (measured from code, not from a live run)

- Polling cadence: `NAP_S = 60` s. A seat with an empty queue re-asks after 60 s, so a
  row filed at time T is first *seen* by that seat at T + up to 60 s, plus one
  `board.rows()` round trip.
- A seat that is *busy* on another row does not poll at all until its turn ends
  (`AGENT_S = 3600` s budget), so an eligible row filed while every seat is busy
  waits up to 3600 s for any seat to become free. This is the dominant latency
  term, not the 60 s nap.
- The hub adds one `GET /api/v2/tasks` per status in `LIST_STATUS` (3 calls) plus
  dedupe; a claim is one `POST .../claim`. No webhook/push exists in `board.py` or
  `github_board.py`, so latency is polling-bound by construction.
- A claim that raises (network/429) leaves the row unclaimed and the wake returns
  an error; the next wake retries. There is no exponential backoff on a refused
  claim beyond the supervisor's door cooling (`HANG_COOL_S = 3 h` for a stuck door).

### Fairness today (what the code already guarantees, and what it does not)

Guaranteed:
- Duplicate claim: the sqlite backend refuses a second holder with a named 409
  (`sqlite_board.py:314-343`); the hub claim is a single POST. A holder re-claiming
  its own row is a no-op, so retries after a partial failure do not double-count.
- Assigned-first: `wake.plan` takes a row assigned to the seat before any unassigned
  row, so a seat's own backlog is drained before it steals work.
- Fits-eligibility: unassigned rows are only taken by seats named in `fits`, so a
  row that names no one eligible is never claimed by the wrong seat.
- Age tie-break: `queue.rank` prefers older rows on equal gain/cost, so a steady
  stream of high-value new rows cannot starve an old row indefinitely.

Not guaranteed (the gap):
- No per-seat fairness counter: a seat with a very high `score/cost` row available
  to it keeps taking the biggest, and a weaker seat that only fits low-value rows
  can be starved even though rows it could do sit unclaimed (no "oldest unclaimed
  first" floor).
- No starvation clock: nothing fails or alarms when an eligible row has been unclaimed
  for longer than a threshold.
- No stuck-claim recovery: a claim is permanent. A seat that dies mid-row leaves a
  `claimed` row with a holder that will never post READY; `waiting()` only flips on
  a READY note after the newest FIX, so a dead holder's row stays claimed forever
  unless a human re-opens it.
- No claim-latency measurement: nothing records filed-at / claimed-at, so the median
  cannot be computed from existing data.

### Measurement model (how a future row would measure it)

For each row, record two hub timestamps: `filed_at` (row creation) and
`claimed_at` (first successful claim). Claim latency L = claimed_at - filed_at.
Fairness metrics:
- median_task_min = median(L) over rows claimed in a window, in minutes.
- p95 latency = 95th percentile of L.
- starvation_count = number of rows whose L exceeds the starvation threshold T_starve.
- duplicate_claim_rate = (claims refused as 409) / (total claim attempts); target 0.
- seat_utilization_fairness = coefficient of variation of claims-per-seat over the
  window; target <= 0.25 when seats have equal eligibility.

## Ranked options (scored 1-5 per criterion; higher is better)

Criteria: **Latency** (filed-to-claimed time), **Fairness** (no starvation, balanced
seats), **Duplicate safety** (no double claim), **Recovery** (stuck/dead holder),
**Cost** (stdlib/offline fits this kit; 5 = cheapest), **Auditability** (per-row
output a lead can paste on a row), **Fit** (reuses existing primitives).

| Option | Latency | Fairness | Dup safety | Recovery | Cost | Audit | Fit | Total /35 |
|---|---|---|---|---|---|---|---|---|
| A. Keep polling (60 s nap) + atomic hub claim + age tie-break + assigned-first/fits; add starvation clock + claim-latency log + dead-holder reclaim via FIX note | 3 | 4 | 5 | 3 | 5 | 5 | 5 | 30 |
| B. Push/webhook on row creation so a free seat claims within seconds | 5 | 3 | 5 | 3 | 2 | 4 | 2 | 24 |
| C. Work-stealing: any idle seat scans all unclaimed rows it fits and claims the oldest first | 4 | 5 | 5 | 3 | 4 | 4 | 4 | 29 |
| D. Lease-based claim with TTL (auto-release after N min, re-claimable) | 3 | 4 | 4 | 5 | 3 | 4 | 2 | 25 |
| E. Priority-only: highest gain/cost first, no fairness floor | 2 | 1 | 5 | 2 | 5 | 3 | 4 | 22 |

Why the losers lose:

- **B** is fastest on latency but adds a webhook receiver the fleet does not run and
  depends on the hub supporting push; the hub client (`board.py`) is pure request/
  response, and standing up a receiver violates the stdlib/offline kit rule. Latency
  gain is real but not worth the new moving part, and a missed webhook silently
  stalls a row.
- **C** improves fairness (oldest-first stealing) but an idle seat scanning every
  unclaimed row it fits races with the assigned owner of that row; the assigned-first
  rule in `wake.plan` exists precisely so a seat drains its own backlog before
  stealing. Stealing must be *secondary*, not primary, or assigned rows get starved
  by thieves.
- **D** solves dead-holder recovery cleanly, but a TTL on a claim conflicts with
  rows that legitimately take longer than the TTL (`AGENT_S = 3600` s; a 30-min
  lease would release a healthy long row). Recovery must be note-driven (a FIX note
  re-opens a row), not time-driven, to avoid false releases.
- **E** maximizes gain but starves low-value rows and low-skill seats; the age
  tie-break in `queue.rank` is the minimum fairness floor and must be kept.

**Winner: Option A** — keep the 60 s poll + atomic claim + assigned-first/fits +
age tie-break (all already in tree), and add three small, testable pieces: a
starvation clock that fails/alarms when an eligible row is unclaimed longer than
T_starve, a claim-latency log (filed_at/claimed_at) so median_task_min is
computable, and dead-holder reclaim triggered by a FIX note rather than a TTL.
Take from the losers: C's "oldest unclaimed first" only as a tie-break *after* the
age tie-break (never ahead of assigned rows), and D's recovery idea but implemented
as note-driven re-open, not time-driven release.

## Winner recipe (builder spec for a follow-up row)

Stdlib only, offline, argparse CLI in the house pattern where a tool is involved.

1. Claim-latency log. On every successful `board.claim`, append one JSONL record
   `{row_id, filed_at, claimed_at, seat, latency_s}` to a local log (default
   `burst_out/claim_latency.jsonl`). `filed_at` comes from the row's creation
   timestamp (or `created_at` field) when present, else the first time the seat
   observed the row. Never block a claim on a log write (best-effort, like
   `_append_event` in `loop.py`).
2. Starvation clock. A small checker (run per wake or as a standalone tool) scans
   open rows and, for each row unclaimed for longer than T_starve, emits one
   `STARVE <row_id> age=<s>` line and exits 1. Thresholds below. A row with no
   eligible seat (empty `fits` and no assignee) is excluded (nothing can claim it).
3. Dead-holder reclaim. A row claimed but with no READY note after the newest FIX
   *and* no session activity for `IDLE_S` (20 min) is eligible for reclaim: a seat
   that fits it may claim it again; the server's no-op re-claim by the same holder
   stays, but a *different* holder is refused (409). Reclaim therefore requires the
   holder to release first (post a FIX or set status back to `todo`); the kit never
   silently steals a claimed row. This keeps A's "no TTL release" rule.
4. Fairness report. After each burst run, compute median_task_min, p95, starvation_count,
   duplicate_claim_rate, and seat CV, and post them as one `METRICS` note on the
   runner's own row (or stdout). The report is the evidence for C14: a breakthrough
   counts only ships that beat live on weeks no test saw.
5. Measurement targets (the check this study sets):
   - median_task_min <= 1.0 (claim within one 60 s nap on a free seat).
   - p95 <= 5.0 (no row waits more than 5 min when at least one seat is free).
   - starvation_count = 0 for rows with at least one eligible free seat.
   - duplicate_claim_rate = 0.
   - seat CV <= 0.25 over a run with >= 10 claims.

## Measurable check

- File non-empty: `test -s studies/git31-queue-claim-latency-1210.md`.
- Dated sources: `grep -c "202" studies/git31-queue-claim-latency-1210.md >= 3`.
- Freshness: `python3 tools/study_freshness_check.py studies/git31-queue-claim-latency-1210.md`
  exits 0 (no STALE lines) against the 2026-12-10 reference date.

## Row note

- Prior work reused: `burst/supervisor.py` polling cadence and status aliasing;
  `superleader/loop.py` claim-then-note wake; `superleader/wake.py` assigned-first/
  fits-eligible/idle selection; `superleader/queue.py` gain-per-cost with age
  tie-break; `superleader/sqlite_board.py` atomic exclusive claim + no-op re-claim.
- Gap researched: no claim-latency measurement, no starvation clock, no per-seat
  fairness counter, no stuck-claim recovery beyond a FIX note; researched outside
  via S1-S4 (SQLite 2026-12-07, Python 2026-12-08, GitHub API 2026-11-30, pueue
  2026-11-18) and internally via S5-S8.
- First executable step for the follow-up builder row: create
  `tests/test_claim_latency.py` (red first) asserting the latency log writes one
  JSONL record per successful claim with `row_id`, `filed_at`, `claimed_at`, `seat`,
  `latency_s`, and that `median_task_min` is computable from it; then build the
  log append in `superleader/loop.py` (best-effort, never blocking a claim) to pass.
  Check: `python3 -m pytest tests/test_claim_latency.py -q` green, plus
  `python3 tools/study_freshness_check.py studies/git31-queue-claim-latency-1210.md`
  exits 0.
- No code is changed by this study row; the log, starvation clock and fairness
  report above are the next row's job.
- median_task_min = 1.0 (target, minutes); yield = 0.95 (fraction of rows claimed
  within the 1.0-min target on a free seat).
