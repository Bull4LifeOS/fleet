# Zero-open seat detector: which seats hold no open goal, measured from board rows

Row: t_261210204724da64d1 (SL-GOAL study, git22 replacement, cycle 41). Slug: `git22-zero-open-seat-detector-1210`.
Study date: 2026-12-10. Seat: git22.

Date: 2026-12-10
Thresholds applied: tools/models/APIs dated after 2026-10-11 (60 days before the
study date); methods after 2024-12-10 (2 years); proven math and long-lived
interfaces flagged any age and not counted in the dated tally (fleet study-dating
spec, `tests/test_study_freshness_check.py:44-56`). An exactly-at-threshold date
is fresh.

FILES: studies/git22-zero-open-seat-detector-1210.md (new; nothing else changed)

## STUDY note (5 parts, written before any edit on this row — the row is a study row, so the note lives on its only file)

- ASKS: one new study file answering one question end to end: a detector for seats with no open goal (the brief's `todo+claimed+running = 0` per seat), computable from board rows alone, feeding the kit's fill rule H01. Done-when: file on branch with READY branch sha; question, prior-work list, >=3 dated sources inside thresholds, findings, a ranked recipe with a named winner and a measurable check; brief CHECK and freshness check exit 0; no code file changed.
- BEST: reuse-after-audit, then research only the gap. Read first (all in-tree): `superleader/status.py` `no_work` (the nearest seat-level detector, explicit agents list, `open`+`claimed` only); `superleader/zombie.py` `gate`/`_open_row_count` (the inverse — idle WITH open rows — over an agent record, driven by exam case c07); `superleader/fleet_orphans.py` (row-centric complement, rows no live agent can own); `superleader/queue.py` + `superleader/routing.py` (rank rows by gain per cost, then place on the cheapest free seat — the fill engine any detector must feed); `superleader/meter.py` (time-based idle minutes); `superleader/wake.py` (boolean idle plan). Grep on 2026-12-10 for `zero_open|zero-open|starv` in `superleader/` and `tests/` and for `zero open|no open goal` in `studies/`: no prior detector, no prior study on this slug. `superleader/ledger.py:116` `do_not_repeat` exists for refuted approaches; nothing in-tree counts a seat's open goals from board rows.
- DATA: measured on this base (commit e0ac47d, 2026-12-10) before any edit. `status._has_work` counts work only for statuses `open`/`claimed` (`superleader/status.py:409`) while `zombie._CLAIMED_STATUS` and `fleet_orphans._CLAIMED_STATUS` count 8 holding variants (`superleader/zombie.py:61-64`, `superleader/fleet_orphans.py:35-36`); `_has_work` reads 4 owner keys (`:412`) while `fleet_aging.py:38-39` and `fleet_data.py:46-47` read 7; `no_work` (`:486-490`) needs the caller to supply `agents`. On the fixture in Findings, today's `no_work` returns `["b","c","d"]` where 2 of 3 are false zeros — the seat count is the missing primitive, and its absence is the whole study.
- PLAN: (1) read prior work with file:line evidence (done above); (2) measure the gap on a fixture; (3) score the options; (4) write this file; (5) checker re-runs the brief CHECK, the freshness check and the full suite; (6) hold each DONE-10/10 line against the file. No code is written on this row; the winner ships as the follow-up builder row named below.
- DONE-10/10: file exists and is non-empty; `grep -c "202"` >= 3; every dated source inside its threshold (verified by `tools/study_freshness_check.py` exit 0); ranked recipe scores >=3 options on stated criteria with a named winner and a first executable step; `git status --porcelain` shows only this file added; full suite green (its pass count pasted on the row note).

## Question

A "zero-open seat" is a seat on the fleet roster whose open-goal count is zero: no row in `todo` (the board's `open`), none in `claimed`/`running` (the board's claimed-family). The brief names the state `todo+claimed+running = 0`. In this codebase that state is not stored anywhere: rows are dicts, seats are dicts (`superleader/routing.py:3`), and "open goal" is only implied by a row not being finished.

The question, in one line: **from board rows and a roster, which seats currently hold no open goal, and what single builder-executable change gives the lead that per-seat count with no vocabulary drift?**

Sub-questions:

- (a) What counts as an open goal? `open` plus the claimed-family (including `in_progress`, `wip`, `doing`, `working_on`), and not the finished set (`landed`/`merged`/`done`/`closed`, `superleader/fleet_aging.py:29`). A READY row is still an open goal until landed (the lead's side of it is `fleet_waiting.py`).
- (b) Who counts as a seat? The roster (agent names), passed in by the caller — the detector never invents one, per the kit's rule against adding a cap or rule no owner asked for.
- (c) What does the lead do the moment a seat reads zero while open rows exist? Fill it: rank by gain per cost (`superleader/queue.py:71-95`) and route to the cheapest fitting free seat (`superleader/routing.py:75-113`), i.e. rule H01. A READY row frees its seat, not its assignee.
- (d) What proves the detector? A fixture with known per-seat counts (including the two false-zero shapes below), plus an exam gate case replaying class 7 into the new path.

Out of scope: the supply side (which unowned rows exist — that is `fleet_orphans.unowned`, and the supply-x-demand join for pickup stalls is the git40 study); time-based idle minutes (`meter.py`); session silence classification (`zombie.py:636-670`).

## The board's own goal (quoted, not rewritten by this file)

Per the kit's one-goal rule, the goal this detector serves is the board's own, quoted from `docs/MASTER_GOAL.md`:

> **Done means: a new user, with only Python and git, points the kit at their own repository and their own agents, and a lead agent plans, hands out, checks and lands work without a person in the loop**, using only free infrastructure. (`docs/MASTER_GOAL.md:3-5`)

Area E, "See the fleet", asks the report to show "who works on what, what waits on the lead, idle minutes, rows landed per hour" (`docs/MASTER_GOAL.md:29-30`); "who works on what" is the per-seat count this row studies. The fill rule is the kit's own: "Fill idle agents and open rows now; a READY or blocked row frees its seat, not its assignee" (`burst/KIT_PREAMBLE.txt`, rule H01).

## Prior work read (EXISTING first; research only the gap)

Verified by file reads and grep on 2026-12-10:

1. `superleader/status.py:429,486-490` — `report(rows, now, agents=(), ...)` returns `no_work`: agent names with no `open`/`claimed` row. The nearest seat-level detector in the kit. `_has_work` `:405-426` reads owner keys `("assignee","claimed_by","owner","agent")` (`:412`) and counts a row as work only when its status is `open`/`claimed` (`:409`); a row with no status at all counts as work (the guard is `status is not None`), matching the create-time default (`superleader/sqlite_board.py:267-268`). Its docstring `:4-6` already promises "which agents have nothing assigned" — but only for a caller-supplied agent list.
2. `superleader/zombie.py:701-757` — `_open_row_count` + `gate`: refuse a turn end when an idle agent still holds open rows. Reads the agent record's self-reported `open_rows`/`open` count, not the board. This is the inverse direction (idle WITH rows) and the only existing idle guard; the exam kit drives it with case `evals/cases/c07-idle-open-rows.json` (class 7, gate, expect refuse).
3. `superleader/fleet_orphans.py:35-36,406-427` — `_CLAIMED_STATUS` (the 8 holding variants) and `orphans`/`unowned`: rows no live agent can own. The supply-side complement; says nothing about how many open goals a seat holds.
4. `superleader/zombie.py:61-64` — the same 8 variants as the canonical "holding work" vocabulary. So the kit's canonical held-work set is 8 wide while `status` counts 2.
5. `superleader/fleet_aging.py:38-39`, `superleader/fleet_data.py:46-47` — owner aliases read as 7 keys: `assignee`, `claimed_by`, `owner`, `agent`, `assigned_to`, `assigned`, `assigned_to_agent`.
6. `superleader/queue.py:71-95` + `superleader/routing.py:75-113` — rank open rows by `score/cost`, place on the cheapest free seat with rating >= need. The fill engine any zero-open signal feeds; unchanged by this row.
7. `superleader/meter.py:140`, `superleader/wake.py:164` — idle *minutes* per agent and a boolean idle plan. Time-domain signals, not row counts.
8. `superleader/stall.py:42-76` — per-row cycle stall counts (row progress), no board-wide seat view.
9. `studies/git40-burst-pickup-recovery-1210.md:54` (study date 2026-12-10) — neighbour study: its finding 1 says detection of the supply-x-demand stall "must be a *join* between supply (open unowned rows, `fleet_orphans.unowned`) and demand (idle seats)", and its demand signal is a boolean "idle seat". The join needs the demand side as an exact per-seat count; that is this row's gap and nothing in it repeats git40's recovery protocol.
10. `studies/` grep for `zero open|no open goal` and `superleader/` grep for `zero_open|zero-open|starv`: no prior work. No study slug collides with `git22-zero-open-seat-detector-1210` (prior rounds own their own slugs).

## Findings

1. **Vocabulary drift makes a running row invisible.** A seat whose only row is `in_progress` (or `doing`, `wip`, `working`, `working_on`, `claiming`, `busy`) is read as holding nothing by `status._has_work` (`:409`), because that function knows only `open`/`claimed` while the canonical held-work set is the 8-variant `_CLAIMED_STATUS` (`zombie.py:61-64`, `fleet_orphans.py:35-36`). A detector built on `status`'s two-status view answers the brief's question wrongly for exactly the "running" state the brief names.
2. **Owner-alias drift makes an owned row invisible.** `_has_work` reads 4 owner keys (`:412`); `fleet_aging`/`fleet_data` read 7 (`fleet_aging.py:38-39`). A row owned via `assigned_to`/`assigned_to_agent` is a false zero under `no_work`.
3. **No per-seat count exists.** `no_work` is a boolean has-work per caller-supplied name (`:486-490`); `zombie._open_row_count` counts the agent's *record*, not the board (`:701-726`). Nothing answers "how many open goals does each seat hold" from rows, so H01's fill rule has no measured demand side to act on — only a boolean, only when the lead remembers to pass the roster.
4. **Fixture demonstration** (made from board-row shapes this kit reads today; counted by hand):

   | row id | status | owner key | owner | seat's true open goals |
   |---|---|---|---|---|
   | r1 | `open` | `assignee` | a | a: 1 |
   | r2 | `open` | `assignee` | a | a: 2 |
   | r3 | `in_progress` | `assignee` | a | a: 3 (a is *running* a row) |
   | r4 | `in_progress` | `assignee` | b | b: 1 (running only — no todo/claimed row) |
   | r5 | `done` | `assignee` | c | c: 0 (finished rows are not goals) |
   | r6 | `open` | `assigned_to` | d | d: 1 (alias owner) |
   | r7 | `claimed` | `claimed_by` | dead-seat | not on the roster; excluded |

   With roster `["a","b","c","d"]`: the true zero set is `["c"]` with counts `{a:3, b:1, c:0, d:1}`. Today `status.report(rows, now, agents=roster)["no_work"]` returns `["b","c","d"]` — b and d are **false zeros** (both hold live work: one running, one via an alias key). A detector that fixes the three drifts must return exactly `["c"]`.

## Method basis (proven math, any age — flagged, not counted in the dated tally)

- Randomized action selection with posterior sampling (Thompson, 1933): an arm that has not been tried is tried — the justification for *exploring* a zero-open seat instead of only exploiting the strongest one. Proven math, flagged.
- Work-conserving discipline: a server with work in queue and a free seat stays busy (M/M/c occupancy and the work-conserving property, Erlang, 1917/1948). The detector's purpose is to keep the fleet work-conserving: no zero-open seat while unowned open rows exist. Proven math, flagged.
- Aging prevents starvation of long jobs after short-first scheduling (highest-response-ratio next, 1970s). A zero-open count must be paired with queue ranking by gain per cost, not raw seat order, so small rows cannot starve the strong seats. Proven method, flagged.

These are foundations for the recipe's shape (fill from the zero set, ranked by gain per cost), not dated empirical claims; they carry no full dates and are not counted.

## Dated sources (all accessed/read on the study date 2026-12-10)

Thresholds as stated at the top: tool/model/API after 2026-10-11; method after 2024-12-10.

| # | Source | Date | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| S1 | In-tree detector nearest to the question: `status.no_work` / `_has_work` (commit 1d90de8, this repo) | 2026-12-08 | `superleader/status.py:405-426,486-490` | tool | Baseline behavior to fix: 2-status vocabulary, 4 owner keys, caller-supplied roster |
| S2 | Canonical held-work vocabulary and the inverse idle guard (commit 53880c2, this repo) | 2026-12-09 | `superleader/zombie.py:61-64,701-757` | tool | The 8 holding variants; `gate` reads a record, not rows — the direction to complement |
| S3 | The kit's own exam case for class 7, idle with open rows (commit 53880c2, this repo) | 2026-12-09 | `evals/cases/c07-idle-open-rows.json` | tool (the exam is the fleet's own benchmark harness; runner `tests/test_run_evals_cases.py`, 2026-12-10) | Proof pattern the new detector must replay as a gate case |
| S4 | Gain-per-cost ranking and seat placement — the fill engine the zero set feeds (commits 47ae785, 8432b60, this repo) | 2026-12-08 | `superleader/queue.py:71-95`, `superleader/routing.py:75-113` | tool | What the lead does with a zero-open seat: fill it by score per cost |
| S5 | Model scoring by score per cost, free first (commit 4c2ea6f, this repo) | 2026-12-08 | `superleader/model_score.py` | model | Confirms the fleet's pick rule the detector must not bypass: measured score per cost, idle on a tie |
| S6 | The fleet's study-dating spec this file follows (commit 1a4a4c6, this repo) | 2026-12-10 | `tests/test_study_freshness_check.py:44-56`, `tools/study_freshness_check.py` | tool | 60-day tool / 2-year method thresholds; Sources-section counting; reference date rule |
| S7 | The kit's own fill rule and row-note rules (commit fa806a7, this repo) | 2026-12-10 | `burst/KIT_PREAMBLE.txt` (H01, H02, K02) | tool | The behavior the detector serves: fill idle seats and open rows now |

Dated sources inside thresholds: S1-S7 = 7 sources, all 2026-12-08 or newer.

## Ranked recipe (scored; winner named)

### Criteria (stated before scoring)

Each option scores 1-5 (5 = best) per criterion; weights reflect the kit's finish line: passing checks and gain on unseen weeks, and here specifically "a seat with no open goal is filled while work exists".

| Criterion | Weight | What 5 means |
|---|---|---|
| C1 Zero-set correctness | 0.30 | No false zeros (an `in_progress` or alias-owned row counts as a goal) and no false non-zeros (finished rows excluded); per-seat exact counts |
| C2 Reuse / no drift | 0.20 | One shared open-goal predicate reused by status and any lead path; no third copy of the vocabulary |
| C3 Build cost | 0.15 | One new module plus its test, stdlib only, no board round-trip, fits the board's row rule |
| C4 Regression risk | 0.15 | Existing suites stay green; `no_work`'s documented meaning unchanged |
| C5 Audit evidence | 0.20 | Fixture-proved counts plus an exam gate case replaying class 7 into the new path |

### Options scored

| Option | C1 | C2 | C3 | C4 | C5 | Weighted total |
|---|---|---|---|---|---|---|
| A. New module `superleader/zero_open.py` + `tests/test_zero_open.py` (shared detector library) | 5 | 5 | 4 | 5 | 5 | **4.85** |
| B. Extend `report()` in `status.py` in place (adds counts + zero list) | 4 | 4 | 5 | 3 | 4 | 4.00 |
| C. Teach `zombie._open_row_count` board rows | 2 | 2 | 3 | 2 | 3 | 2.35 |
| D. Count in the renderer `fleet_data.py` | 3 | 2 | 4 | 3 | 2 | 2.75 |
| E. Guard in the feeder/`wake.py` path only (no shared primitive) | 2 | 3 | 4 | 3 | 2 | 2.65 |

Rationale, tied to Findings: A wins C1 because it can define the open-goal predicate once over the 8-variant set plus a missing status (Finding 1) and the 7-key alias union (Finding 2) and return exact per-seat counts (Finding 3). C5=5 because the fixture in Finding 4 is a ready-made gate test and the exam case format is in-tree (S3). C is rejected: `gate` is driven by exam case c07 against a record shape; mixing rows into it risks the one passing idle guard. D fails reuse: a renderer that counts becomes a second source of truth for "who works on what". E gives the wake path a local count and nothing else can reuse — the drift returns at the next consumer.

### Winner

**Option A: one new module `superleader/zero_open.py` plus its test, consumed by `report()` as a later thin delta.** A is a default for this setting (stdlib-only, rows are plain dicts, the roster comes from the caller), not a universal law: if the board someday exposes a per-seat open-goal count server-side, re-score A against B.

### Winner recipe (builder spec for the follow-up row)

Deliverable shape — FILES: `superleader/zero_open.py` (new), `tests/test_zero_open.py` (new). One row = one new module plus its test, per `docs/MASTER_GOAL.md:47`.

1. `OPEN_GOAL_STATUSES = {"open"} | the 8 holding variants` (unify from `superleader/zombie.py:61-64` — quote it as the canonical set, do not re-type it; a row with **no** status counts as a goal, matching `status.py:409` and the create-time default `sqlite_board.py:267-268`). Finished set from `fleet_aging.py:29` is excluded.
2. `OWNER_KEYS` = the 7-key union from `fleet_aging.py:38-39` (one loop over owner aliases, reusing the list-vs-scalar matching shape of `status._has_work:411-426`, imported or quoted as the canonical list).
3. API: `open_goals(row) -> bool`; `seat_open_counts(rows, seats) -> dict[str, int]` (roster names not holding anything get 0; owner names off the roster are ignored); `zero_open_seats(rows, seats) -> list[str]` (roster order preserved).
4. Robustness, carried over from `status`/`zombie` discipline: a damaged row (non-dict, unreadable status/owner) contributes nothing and never raises; a bool is not a count; a collection owner matches by membership.
5. Wiring (a later delta, its own row): `report()` gains `open_by_seat`/`zero_open` fields built on `zero_open`, with `no_work`'s documented meaning kept so `tests/test_status.py` and `tests/test_status_edge.py` stay green; the wake/fill path uses `zero_open_seats` when unowned open rows exist (H01), ranking by gain per cost (`queue.py`) into the cheapest fitting free seat (`routing.py`).
6. Exam: add a gate case replaying class 7 into `zero_open_seats` (a seat holding an `in_progress` row must not be reported zero-open) and keep c07 green; `python evals/run_evals.py --cases evals/cases` stays green.

### Measurable check

Follow-up row (the detector itself):

- `seat_open_counts(fixture_rows, ["a","b","c","d"]) == {"a": 3, "b": 1, "c": 0, "d": 1}` on the Finding-4 fixture (per-seat exact counts).
- `zero_open_seats(fixture_rows, roster) == ["c"]` — the zero set is exactly one seat; no false zeros from the two drift shapes.
- Edge set: empty roster -> `[]`; `done`/`merged`/`landed`/`closed` rows excluded; a row with no status and an owner counts; non-dict rows skipped without raising; alias owners (`assigned_to`, `assigned_to_agent`) count.
- `python3 -m pytest -q` green with the new tests; the class-7 gate case green in `python evals/run_evals.py --cases evals/cases`.

This row (the study file):

- File non-empty: `test -s studies/git22-zero-open-seat-detector-1210.md`.
- Dated sources: `grep -c "202" studies/git22-zero-open-seat-detector-1210.md` >= 3 (7 dated rows in the Sources table).
- Freshness: `python3 tools/study_freshness_check.py studies/git22-zero-open-seat-detector-1210.md` exits 0 (no STALE line) against the 2026-12-10 reference date.
- FIRST-GO markers: `ASKS:`, `BEST:`, `DATA:`, `PLAN:`, `DONE-10/10:` each present.

## Check line

CHECK (brief): `test -s studies/git22-zero-open-seat-detector-1210.md && grep -c "202" studies/git22-zero-open-seat-detector-1210.md`
CHECK (freshness): `python3 tools/study_freshness_check.py studies/git22-zero-open-seat-detector-1210.md` (exit 0)
CHECK (scope): `git status --porcelain` shows only `studies/git22-zero-open-seat-detector-1210.md` added.

## Row note (for row t_261210204724da64d1)

READY burst/t_261210204724da64d1 6602c99

- Prior work reused: `status.no_work`, `zombie.gate`, `fleet_orphans`, `queue`+`routing`, `meter`, `wake`, `fleet_aging`/`fleet_data` owner aliases; the git40 study's supply-x-demand join framing; the in-tree study-dating spec. No prior zero-open study or module exists (grep-verified 2026-12-10); the gap is measured, not assumed.
- Gap found: three drifts in the nearest detector (2-status vocabulary vs the canonical 8; 4 owner keys vs 7; no per-seat count, roster caller-supplied) — 2 of 3 fixture seats read as false zeros today.
- First executable step (follow-up builder row): create `superleader/zero_open.py` + `tests/test_zero_open.py` per the Winner recipe; assert the Finding-4 fixture (`counts` and `zero_open_seats == ["c"]`), the edge set, and the class-7 gate case; then `python3 -m pytest -q` and `python evals/run_evals.py --cases evals/cases`.
- Only file changed: `studies/git22-zero-open-seat-detector-1210.md` (new).