# Queue claim latency follow-up: measuring filed-to-claimed from the timestamps the fleet already holds

Slug: `git31-queue-claim-latency-follow-up-1210b` · Row: `t_26121021194514c3be`
Date: 2026-12-11
Thresholds applied: tools/APIs dated after 2026-10-12 (60 days before 2026-12-11),
methods dated after 2024-12-11 (2 years), proven math flagged and not counted as recent.
Measurements below were made in this worktree at HEAD `2804a73cff3aabfea746eddb63b5c56f3bd81571`
on 2026-12-11 (UTC).

## (a) Question

Follow-up to `studies/git31-queue-claim-latency-1210.md` (cycle 38): that study ranked a
recipe whose first step was a claim-latency JSONL log plus a starvation clock, with targets
median ≤ 1.0 min and p95 ≤ 5.0 min. This follow-up asks the narrower measurement question
that must be answered before any of those targets can be judged:

1. What can be measured *today*, from timestamps the board and the event log already
   carry, about filed-to-claimed latency `L = claimed_at - filed_at`?
2. Where does a naive median over claimed rows lie — specifically the rows still
   unclaimed at window end (right-censored), rows missing one stamp, and the conflation
   of poll wait, busy-seat wait, and claim-POST time inside one delta?
3. What is the smallest staged recipe (passive recompute first, one stamp second, one
   log third) with a measurable check a follow-up builder row can run red-then-green?

Out of scope, kept separate so nothing is double counted: starvation *detector* design
(`studies/git26-pickup-starvation-detector-1210b.md`), expired-claim handling
(`studies/git30-stale-claim-expiry-handling-1210.md`), cross-seat same-tick order
(`studies/git2-burst-claim-fairness-refresh-1210b.md`), and scheduler policy
(`studies/git35-queue-schedulers-refresh-1210b.md`). This file is the measurement layer
those four presuppose.

## STUDY note (5 parts, before the first edit, per FIRST-GO)

- ASKS: one new dated-source study on queue claim latency *follow-up measurement*:
  what the predecessor proposed, what actually landed since, what is measurable now,
  and a ranked recipe with a measurable check. One new file only; no code changed.
  Brief CHECK (`test -s` + `grep -c "202"`) plus the repo freshness checker must pass.
- BEST: reuse-after-audit. The predecessor's measurement model (filed_at/claimed_at,
  median/p95/starve/duplicate/CV); the landed timestamp vocabularies
  (`superleader/fleet_aging.py` row-time keys, `superleader/events.py` start events,
  the `claimed_at -> done_at` duration shape in `tests/test_row_yield_report.py`);
  `superleader/sqlite_board.py` atomic claim. Research only the gap: censoring,
  decomposition, and coverage — nothing in-tree measures any of them.
- DATA: read live at HEAD `2804a73` on 2026-12-11: grep for
  `claim_latency|latency_s|starvation_count|T_starve` over `superleader/`, `burst/`,
  `tests/`, `tools/` → 0 hits (the predecessor's logger, clock and test never landed);
  target file absent (red first: brief CHECK exits 1 before this file exists);
  `sqlite_board.claim` writes `status`+`claimed_by` only, no timestamp
  (`superleader/sqlite_board.py:341-343`, `_save` dumps the row as-is at `:192-204`);
  polling floor `NAP_S = 60`, busy-seat budget `AGENT_S = 3600`
  (`burst/supervisor.py:32-33`); claim-then-start-event in
  `superleader/loop.py:186-189`; local interpreter Python 3.14.4, sqlite3 library
  3.46.1 (both behind the current releases in Sources S1-S2);
  `pytest -q tests/test_sqlite_exclusive_claim.py tests/test_fleet_aging.py
  tests/test_row_yield_report.py` → 33 passed, 12 xfailed; synthetic fixture
  hand-computed this session (see Findings F4).
- PLAN: (1) re-read the predecessor and its four sibling studies; (2) verify every
  code claim with grep/file:line at this HEAD; (3) verify ≥3 external dated sources
  live; (4) score five measurement options on stated criteria; (5) name a staged
  winner with numeric targets, validity gates, and one red-first builder step;
  (6) checker re-runs brief CHECK, freshness and the full suite.
- DONE-10/10: this file exists non-empty; brief CHECK exits 0 with a `202` count ≥ 3;
  `tools/study_freshness_check.py` exits 0 with no STALE line; ≥3 dated sources inside
  thresholds; ≥3 scored options with a named winner; measurable check with baseline,
  targets and validity gates; prior work, gap, first step and limits named; only this
  slug added; READY line carries branch and sha.

## Prior work read first (what the fleet already holds)

| Prior work | What it settles / where this follow-up adds |
|---|---|
| `studies/git31-queue-claim-latency-1210.md:149-233` | The measurement model and targets: `L = claimed_at - filed_at`, median/p95/starvation/duplicate/CV, median ≤ 1.0 min, p95 ≤ 5.0 min, 60 s poll floor vs 3600 s busy-seat term, winner Option A (poll + atomic claim + age tie-break + latency log + starvation clock). It stops at proposal: no logger, no clock, no test landed (re-verified below). |
| `studies/git26-pickup-starvation-detector-1210b.md:17-24` | Detector primitives already in tree (`fleet_aging`, `fleet_orphans`, `zombie.gate`, `queue.rank`, `events.append`); no starvation *measurement* module. This follow-up supplies the latency input such a detector would read. |
| `studies/git30-stale-claim-expiry-handling-1210.md:15-23` | Expired-claim handling gap: stale set exists (`status.py`), no release predicate. A claimed row's age needs claimed_at; follow-up F1 shows the sqlite backend does not write one. |
| `studies/git2-burst-claim-fairness-refresh-1210b.md:36-65` | Same-tick cross-seat order; row-side latency explicitly left to git31. Follow-up keeps that split. |
| `superleader/sqlite_board.py:314-348` | Atomic exclusive claim (`BEGIN IMMEDIATE`, named 409, holder re-claim no-op) — duplicate safety proven. Writes no `claimed_at`: the single missing stamp this follow-up prices. |
| `superleader/loop.py:148-204` | Claim path: `board.claim(take_id)` at `:186`, then best-effort `start` event at `:189` (never blocks the wake, `:140-145`). The event's `t` is a claimed_at proxy when `events_path` is set. |
| `superleader/fleet_aging.py:9-15,34-35` | Timestamp vocabulary already shared: newest note time, else `updated_at`/`created_at`/`claimed_at` in that order — the passive-recompute key order in recipe step 1. |
| `superleader/events.py:74-99` | `append(path, kind, agent, row, t)` writes `{"t", "agent", "kind", "row"}` JSONL; `t` defaults to `time.time()`. An offline claimed_at source that needs no board change. |
| `burst/supervisor.py:31-37,514-525` | `NAP_S = 60` empty-queue re-ask, `IDLE_S = 20*60`, `AGENT_S = 3600` per-turn budget, claim only in `CLAIM_STATUS`. Defines the decomposition bounds in F3. |
| `tests/test_row_yield_report.py:63-69` | A different `median_task_min`: duration is `claimed_at -> done_at` (work time), **not** filed-to-claimed (wait time). Reusing that number as claim latency would be an endpoint error; F2 names it so the follow-up row does not. Its rows-without-duration-are-excluded rule is the precedent for the coverage gate. |
| `superleader/ledger.py` (`do_not_repeat`) | The EXISTING check searched first: no ledger entry covers claim-latency measurement; the gap below is the researched part. `tools/test_study_door.py` (named by FIRST-GO) does not exist in this clone — `tools/study_freshness_check.py` is the landed checker, as prior studies record. |

Negative results (this tree, this HEAD, before going outside): grep for
`claim_latency`, `latency_s`, `starvation_count`, `T_starve` in `superleader/`,
`burst/`, `tests/`, `tools/` → 0 hits; `tests/test_claim_latency.py` (proposed at
predecessor `:252-259`) does not exist; no `claimed_at` write anywhere in
`superleader/sqlite_board.py`. The predecessor recipe is unlanded, which is exactly
why a *follow-up measurement* row exists.

## Sources

All dates verified live on 2026-12-11. Age class per the thresholds at the top:
tool after 2026-10-12, method after 2024-12-11.

| # | Source | Date | Identifier | Age class |
|---|---|---|---|---|
| S1 | SQLite 3.55.0 release (the WAL/`BEGIN IMMEDIATE` line the atomic board claim relies on; local library is 3.46.1) | 2026-12-07 | https://www.sqlite.org/changes.html | tool (4d) |
| S2 | Python 3.15.3 release (stdlib `sqlite3`/`statistics`/`time` line; local interpreter is 3.14.4) | 2026-12-08 | https://www.python.org/downloads/release/python-3153/ | tool (3d) |
| S3 | pueue v4.0.5 release (persistent local queue with groups/priority; the non-hub queue shape compared in predecessor S4, re-verified still latest line) | 2026-11-18 | https://github.com/Nukesor/pueue/releases/tag/v4.0.5 | tool (23d) |
| S4 | This repo: `superleader/sqlite_board.py` claim writes no timestamp; `_save` as-is dump | 2026-12-11 | superleader/sqlite_board.py:192-204,314-348 (local) | method (0d) |
| S5 | This repo: `superleader/fleet_aging.py` shared timestamp keys + `superleader/events.py` start-event `t` | 2026-12-11 | superleader/fleet_aging.py:34-35; superleader/events.py:74-99 (local) | method (0d) |
| S6 | This repo: `burst/supervisor.py` `NAP_S`/`AGENT_S`/`IDLE_S` cadence bounds; `superleader/loop.py` claim-then-event order | 2026-12-11 | burst/supervisor.py:31-37; superleader/loop.py:186-189 (local) | method (0d) |
| S7 | Little's law `L = lambda * W` and nearest-rank percentile (proven math, any age; flagged, not counted) | proven | elementary queueing / order statistics | proven math (any age) |

In-threshold dated sources in this table: S1-S6 = 6 (3 external tools, 3 local
methods). S7 is proven math, flagged, and excluded from that count. (The freshness
checker also counts the two threshold dates in the paragraph above this table,
so its `dated=` tally runs higher than the table row count; exit 0, no STALE.)

## Findings

### F1. The predecessor's logger never landed, so L is not recomputable from the sqlite board alone

Verified at HEAD `2804a73`: zero hits for the logger/clock vocabulary, no
`tests/test_claim_latency.py`, and `sqlite_board.claim` persists only
`status="claimed"` plus `claimed_by` (`:341-343`); `_save` serialises the row dict
unchanged (`:192-204`), so no `claimed_at` appears unless the caller put one there —
no caller does. Consequences: on a local sqlite board, `claimed_at - created_at` is
undefined for every row. On hub rows the stamps may exist (the fleet-aging key order
at `fleet_aging.py:34-35` assumes `created_at`/`claimed_at`/`updated_at` can be
present), and where `loop.run_once` ran with an `events_path`, the `start` event's
`t` (`events.py:93-99`, appended after the claim at `loop.py:189`) is a defensible
claimed_at proxy. Measurement today is therefore *source-dependent*: coverage must
be reported per source, never pooled silently.

### F2. Two different `median_task_min` shapes already exist; only one is claim latency

`tools/row_yield_report` semantics (pinned in `tests/test_row_yield_report.py:63-69`)
measure claimed-to-done — how long work *took*, with rows lacking a duration excluded
from the median but counted in sent/landed. Predecessor git31's `median_task_min`
measures filed-to-claimed — how long work *waited*. Same name, different endpoints,
different owners (wait is the fleet's latency; duration is the seat's throughput).
A follow-up report that prints one number under that name without naming its
endpoints will be read both ways and believed neither. Recipe step 1 therefore
requires the report line to spell both stamps: `wait_median_min(filed->claimed)`.

### F3. One delta hides three terms with different bounds and different owners

Decompose `L = poll_wait + busy_wait + claim_post`:

- `poll_wait` ≤ `NAP_S = 60` s when a seat is idle (`burst/supervisor.py:32,518`):
  the floor the predecessor targeted with median ≤ 1.0 min.
- `busy_wait`: a seat busy on a row does not poll until its turn ends
  (`AGENT_S = 3600` s, `:33`), so while all eligible seats are busy, L grows to
  ≤ 3600 s through no fault of the claim path. This is the dominant term and it is
  a *capacity* signal, not a claim-path defect.
- `claim_post`: one hub POST (or one sqlite transaction); the only term a logger
  wrapped around `board.claim` in `loop.py:186` would time directly.

Today no stamp separates the three: there is no first-seen stamp, and the start
event fires after the claim. Any single-number L therefore cannot attribute a breach
of p95 ≤ 5.0 min to polling, capacity, or the POST — the recipe adds the attribution
fields instead of a faster guess.

### F4. Dropping unclaimed rows biases the mean catastrophically and p95 silently (synthetic fixture, hand-computed)

Synthetic-but-labelled fixture computed this session (not board data): eight claimed
rows with filed→claimed minutes `[0.5, 1, 1, 2, 3, 5, 10, 20]`, plus two rows still
unclaimed at window end, censored at 45 and 90 min (true L > those values).

- Claimed-only: median 2.5 min, mean 5.3125 min, nearest-rank p95 = 20 min
  (ceil(0.95 × 8) = 8th value — with n = 8 the "p95" is just the maximum).
- True latency is ≥ the censored values, so the honest lower-bound mean including
  them is (42.5 + 45 + 90) / 10 = 17.75 min — 3.3× the claimed-only mean.
- The median survives: with the two censored rows placed after 20, the median of
  all ten is (3 + 5) / 2 = 4.0 min as a lower bound, still finite and ordered.

Rules that follow: (i) never report a mean over claimed-only rows; (ii) report
`n_claimed`, `n_censored`, and the window end with every median/p95; (iii) treat
p95 as uninterpretable below n ≈ 20 claimed rows (report the max and say so);
(iv) Little's-law cross-check `L_mean = lambda × W_mean` (S7) only on uncensored
windows — with λ = 10 rows/h and W = 6 min it predicts 1.0 row waiting on average,
a sanity bound a lead can compare against the board at a glance. This is the
measurement-validity layer the predecessor's model lacked: its targets (median ≤ 1.0,
p95 ≤ 5.0) are meaningless until n, censoring and coverage travel with them.

### F5. Cost/durability of the measurement surface is already right; only stamps are missing

Everything needed is stdlib and offline: `statistics.median` (S2's line),
`events.append` JSONL (S5), `BEGIN IMMEDIATE` atomicity (S1/S4), argparse CLI house
pattern. The measured gap is two stamps (`claimed_at` write, first-seen) and one
report — not a new subsystem, not a webhook receiver, not a metrics daemon. Per
predecessor's rejection of push (its Option B): a missed webhook would make L
*under*-measured exactly when the fleet is busiest.

## Options scored

Criteria (1–5, higher better), stated before scoring: **Bias honesty** (censoring/
coverage cannot silently flatter the number), **Attribution** (poll vs busy vs POST
separable), **Cost** (stdlib/offline, small diff), **Fit** (reuses landed primitives),
**Unseen-week validity** (C14: the check must mean something on a week no test saw).

| Option | Bias | Attribution | Cost | Fit | Unseen-wk | Total /25 |
|---|---|---|---|---|---|---|
| A. Staged: passive recompute from existing stamps now → `claimed_at` write in sqlite claim → best-effort JSONL log in `loop.py`; censored/coverage reported always | 5 | 4 | 5 | 5 | 5 | **24** |
| B. Predecessor verbatim: JSONL logger + starvation clock, nothing else | 3 | 3 | 4 | 4 | 3 | 17 |
| C. Webhook/push on row creation, time the claim POST only | 2 | 2 | 2 | 2 | 2 | 10 |
| D. Reuse `row_yield_report` median as the latency number | 1 | 1 | 5 | 3 | 2 | 12 |
| E. Seat self-report / survey of waits | 1 | 2 | 3 | 1 | 1 | 8 |

Why the losers lose: **B** builds the logger but never measures the rows already
filed, and still drops censored rows from its median — the F4 bias survives intact.
**C** times only the POST term, needs a receiver the fleet does not run, and a missed
push silently extends L while the metric improves. **D** is the F2 endpoint error:
claimed→done work time dressed as wait time. **E** is unmeasured testimony (H10).

**Winner: A** — staged, because step 1 needs no code landing to produce this week's
number (where hub stamps exist), step 2 closes the F1 hole at its source for one
line inside an already-atomic transaction, and step 3 is the predecessor's logger
reduced to best-effort appends beside the existing start event.

## Ranked recipe (winner A, execution order; each step carries its own measurable check)

1. **Passive recompute report (no board change).** A stdlib tool/`--selftest` report
   over a rows export: per row, `filed_at` = `created_at` (fallback: first note/event
   time), `claimed_at` = `claimed_at` (fallback: `start` event `t` for that row),
   using the `fleet_aging.py:34-35` key order — never `updated_at` as claimed_at
   (F1). Unclaimed rows at window end are emitted as censored with age-at-window-end,
   never dropped (F4). Output line:
   `wait_median_min(filed->claimed)=<x> p95=<y> n_claimed=<n> n_censored=<c>
   coverage=<pct with both stamps> window_end=<t>`.
   CHECK: on the F4 synthetic fixture the tool prints median 2.5 claimed-only **and**
   censored count 2 with lower-bound median 4.0 as the headline pair, mean suppressed;
   coverage < 90% forces the line suffix `LOW-COVERAGE` and exit 1 (a number without
   coverage does not ship). Baseline: predecessor targets median ≤ 1.0 min,
   p95 ≤ 5.0 min apply only when coverage ≥ 90% and n_claimed ≥ 20.
2. **Stamp at the source (one write).** `sqlite_board.claim` sets
   `found["claimed_at"] = <now>` in the same `BEGIN IMMEDIATE` transaction, only on
   the non-holder path (`:340-343`); holder re-claim stays byte-for-byte no-op
   (`:336-339`, pinned by `tests/test_sqlite_exclusive_claim.py`).
   CHECK: red first — `tests/test_claim_latency.py` asserts a fresh claim carries a
   parseable `claimed_at` ≥ the row's `created_at`, a second-holder claim still 409s
   naming the holder, and same-holder re-claim leaves `claimed_at` unchanged;
   green after the one-line stamp. No hub change needed for the sqlite path.
3. **Best-effort JSONL log beside the start event.** In `loop.run_once` after the
   existing `_append_event(... 'start' ...)` (`loop.py:189`), append
   `{row_id, filed_at, claimed_at, seat, latency_s, source}` to the same events
   stream (extra keys allowed by `events.py:74`), wrapped best-effort like
   `:140-145` — a log failure never fails a wake.
   CHECK: `tests/test_claim_latency.py` drives `run_once` against a fake board with
   fixed stamps and asserts exactly one record per successful claim, zero records on
   a refused claim, and a wake that still returns `claimed` when the log path is
   unwritable. `latency_s` recomputed from the two stamps must equal the fixture
   delta exactly (hand-computed, F4 rule).
4. **Decomposition fields, added only when step 3 lands.** Record `first_seen_at`
   (first poll that returned the row) when the claiming seat's poll loop exposes it,
   so `poll_wait = first_seen_at - filed_at` and `busy_wait` is the remainder before
   the POST; until then the report prints `attribution=unavailable` rather than
   inventing a split (F3).
   CHECK: fixture with filed 0, first-seen 45 s, claimed 55 s prints
   `poll_wait_s=45 claim_s=10`; a record without `first_seen_at` prints
   `attribution=unavailable` and is excluded from poll/busy medians but kept in L.
5. **Unseen-week gate (C14).** Thresholds are frozen from the first measured week;
   a "win" is claimed only on a later disjoint week whose window the threshold-setter
   did not see, with n_claimed ≥ 20, coverage ≥ 90%, censored count reported, and
   `duplicate_claim_rate = 0`, `starvation_count` (rows past p95 budget with a free
   eligible seat) = 0, seat CV ≤ 0.25 when n_claims ≥ 10 (predecessor targets,
   now with their validity conditions attached).
   CHECK: the report header prints the window and the freeze date; two windows
   overlapping in time are rejected by the tool (exit 2) so a win cannot be
   re-measured on its own training week.

Execution order matters: step 1 makes this week's number honest today, step 2 stops
the hole from widening, step 3 makes future windows self-recording, step 4 adds
attribution only with a real stamp, step 5 forbids declaring victory on the week
that set the bar.

## First executable step (for the follow-up builder row)

- FILES: `tests/test_claim_latency.py` (red first), then
  `superleader/sqlite_board.py` (step 2 stamp), then `superleader/loop.py` (step 3).
- DO: write the red tests for steps 2–3 exactly as specified (fresh claim carries
  `claimed_at`; holder re-claim unchanged; refused claim logs nothing; unwritable log
  never breaks the wake); watch them fail at this HEAD (no stamp exists — F1);
  add the one-line stamp inside the existing transaction; then the best-effort
  append beside `loop.py:189`. Do not touch `wake.plan`, `queue.rank`, the hub API,
  or the 409/no-op semantics.
- CHECK: `python3 -m pytest -q tests/test_claim_latency.py` red then green;
  `python3 -m pytest -q tests/test_sqlite_exclusive_claim.py tests/test_loop.py`
  still green (atomicity untouched); the step-1 report run on the F4 fixture prints
  the exact hand-computed pair; `python3 -m pytest -q` whole suite green.

## Row note

- Prior work reused: predecessor `studies/git31-queue-claim-latency-1210.md`
  measurement model and targets; `superleader/fleet_aging.py` timestamp keys;
  `superleader/events.py` start-event stream; `superleader/sqlite_board.py` atomic
  claim; `burst/supervisor.py` cadence bounds; `tests/test_row_yield_report.py`
  coverage precedent; sibling studies git26/git30/git2/git35 kept out of scope above.
- Gap researched: censoring/coverage validity (F4), endpoint disambiguation (F2),
  three-term decomposition (F3), and the missing `claimed_at` stamp (F1) — none of
  which the predecessor's logger-first recipe priced.
- First executable step: `tests/test_claim_latency.py` red on the missing stamp,
  then the one-line `claimed_at` write in `sqlite_board.claim`; check as above.
- No code is changed by this study row; the recipe is the next row's job.
- CHECK output on this row (run 2026-12-11 after this file was written), pasted by
  the checker re-run in the row's final verification:

```
$ test -s studies/git31-queue-claim-latency-follow-up-1210b.md && grep -c "202" studies/git31-queue-claim-latency-follow-up-1210b.md
19
$ python3 tools/study_freshness_check.py studies/git31-queue-claim-latency-follow-up-1210b.md
studies/git31-queue-claim-latency-follow-up-1210b.md: dated=9 oldest=2024-12-11 reference=2026-12-11
```

READY burst/t_26121021194514c3be 2804a73cff3aabfea746eddb63b5c56f3bd81571

## Limits

- No live board export was available in this worktree, so no real filed→claimed
  median is claimed here; F4's fixture is synthetic and labelled as such, and step 1
  is priced precisely so the first real report can replace it.
- Hub-side stamp presence (`created_at`/`claimed_at` on hub rows) is inferred from
  the fleet-aging key vocabulary, not observed on a hub row in this session; step 1's
  coverage gate exists to detect exactly that uncertainty on first use.
- `first_seen_at` (step 4) has no producer today; the recipe forbids fabricating the
  poll/busy split until a poll loop stamps it.
- The start-event proxy for claimed_at is post-claim by seconds at most on the local
  path, but on a slow hub POST it lags the true claim instant; step 3's log records
  `source` so proxy and stamped values are never pooled unlabelled.
- p95/starvation thresholds are carried from the predecessor unchanged; step 5's
  freeze-and-holdout rule, not this study, is what will validate or revise them.

## Check

`test -s studies/git31-queue-claim-latency-follow-up-1210b.md && grep -c "202" studies/git31-queue-claim-latency-follow-up-1210b.md`
