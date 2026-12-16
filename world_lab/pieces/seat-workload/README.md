# piece: seat-workload — the seat workload board, open quests per seat

The workload view the world shows for its seats: given the board-shaped input (the landed
quests/snapshot shapes), one row per seat carrying that seat's **open quests by stage**, the
**oldest open quest age** at a pinned read time, and an **idle** flag (zero open quests,
listed and counted). A stage-change delta rebuilds only the affected seat's row and leaves
every other row byte-identical. Pure aggregation: reads the shapes, invents no timestamp, no
seat and no count.

## STUDY note (FIRST-GO, five parts, written before the first code line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check; measured in this
checkout on 2026-12-16 that path does not exist (`tools/` holds only
`study_freshness_check.py`), the same absence the landed seat-health/coverage pieces record
(`pieces/seat-health/README.md:12-18`). Per that precedent the note ships inside the
deliverable (this file) and the operative checks are the row CHECK, the full `node --test`
suite and `python3 -m pytest -q`; no claim is made that the named door test passes.

- **ASKS:** Build `world_lab/pieces/seat-workload/` and `world_lab/test/seat-workload.test.mjs`
  and nothing else: the seat workload board (G-35) from the board-shaped input — open quests
  by stage per seat, oldest open quest age per seat, seats with zero open quests listed idle
  and counted, the busiest seat named by the stated rule, and a stage-change delta that
  updates only the affected seat's row. Done when the six DONE-WHEN lines hold: per-seat stage
  counts sum exactly to the input's open quests per stage on a planted fixture and on the real
  snapshot with idle seats listed at zero; the oldest-open age is exact at a pinned read time
  with undated quests counted and never aged 0; the busiest rule tie-breaks deterministically
  by seat id on a planted tie; one delta rewrites only the affected seat (other rows
  byte-identical); `node pieces/seat-workload/bench.mjs` prints one JSON line with seats, open
  quests, idle seats, busiest seat id and ms; and the world_lab node suite plus
  `python3 -m pytest -q` pass with no edit outside FILES.
- **BEST:** Follow the landed siblings, never redo them. Open stages derive from the contract
  enum, not a literal list of my own: `QUEST_STATUS` minus the terminal two
  (`src/feed/contract.js:29`, the same derivation `pieces/world-summary/world-summary.mjs:34`
  documents). Seat kinds reuse the world-summary precedent — contract `UNIT_KINDS` minus
  `lead`/`runner`/`server` (`pieces/world-summary/world-summary.mjs:31`) — because that piece
  already settled which units are the seats the world counts. The seat join is the landed one:
  `quests[].assignee === units[].id` (`pieces/seat-card/seat-card.mjs:120`). Quest ages follow
  the landed age rule: a quest's own timestamp wins, else `age_h` is its age at the cut so it
  was born at `snapshot.at - age_h`, and the age at a pinned read time is that born time
  clamped at 0 (`pieces/world-summary/world-summary.mjs:100-136`; the same projection
  `pieces/quest-card/quest-card.mjs:296-306` prints). Deltas are the contract's
  `{schema, at, seq, ops}` (`src/feed/contract.js:46-47`) applied with the engine's own
  reference `src/feed/apply.js:12-35` so merge/refusal semantics are never re-invented, the
  same reuse `pieces/region-scoreboard/region-scoreboard.mjs:29,438` chose; the store then
  rebuilds only the rows the ops can touch and reuses untouched row objects by reference, the
  "changed ids only" discipline of `pieces/machine-cards/machine-cards.mjs:299-375`. Pure
  `snapshot -> report` plus a bound store, frozen rows, no DOM/IO/clock — the universal piece
  shape. No external library or web source: the repo's contract, snapshot and sibling pieces
  (read 2026-12-16) are the deciding sources, so no freshness window applies beyond them.
- **DATA:** Measured 2026-12-16 from the real snapshot (`world_lab/data/snapshot/world.json`,
  cut 2026-12-15, `at` 2026-12-15T19:34:26Z, node v22.23.5): 100 quests, every one open
  (`tools/snapshot.py:167` keeps only `todo`/`claimed`/`blocked`), `todo` 67 / `claimed` 33 /
  `blocked` 0; 57 carry a non-empty `assignee` over 16 distinct units, all of them
  paid/free/phone seats, 43 carry `assignee: ""` (every one a `todo`); seat kinds are
  free_seat 9 + paid_seat 12 + phone_seat 3 = 24 of the 77 units, so 16 seats are busy and 8
  idle; busiest `phone_honor` with 18, then `phone_s23` 11 and `phone_s7` 10; every quest
  carries a finite `age_h` (min 0.1, max 297.9, no null in this cut) and none carries a
  `created_at`; no assignee names a unit outside the units collection. So the board is
  24 rows, 57 assigned open quests, 43 unassigned, 0 undated — the numbers the bench guard
  must reproduce from an independent recount.
- **PLAN:** (1) GATES.md with one runnable gate per DONE-WHEN line. (2) The test file first
  (red): planted fixtures for stage sums, idle seats, pinned ages with undated quests, the
  planted busiest tie, the one-delta isolation, refusal of bad pins/deltas, purity, and the
  real-snapshot oracle; then the bench one-line test. (3) `seat-workload.mjs`: `SEAT_KINDS`,
  `OPEN_STAGES`, `seatWorkload(snapshot, opts)` (pure report) and `createSeatWorkload`
  (store with `board()`, `seat(id)`, `busiest()`, `totals()`, `idle()`, `applyDelta(delta)`).
  (4) `bench.mjs` with guard-then-timing, one JSON line. (5) README numbers from the real run,
  checker + reviewer sub-agents, then commit.
- **DONE-10/10:** (1) per-seat stage counts + the unassigned bucket equal the input's open
  quests per stage exactly, on the planted fixture and on the real snapshot; (2) idle seats
  are rows, listed with all-zero stage counts and counted; (3) busiest = highest open count,
  ties to the smallest seat id, null when no seat holds an open quest; (4) oldest-open age is
  exact in seconds at a pinned read time and a read time in the future clamps to 0; (5)
  undated quests are counted per seat and never aged 0 and never picked as oldest; (6) one
  delta rewrites only the seats its ops can touch and every other row is byte-identical;
  (7) a refused delta (schema, seq, op, record) changes nothing and throws; (8) pins:
  `at`/`sourceAt` accept ISO string, epoch ms and Date; an explicit unparseable pin is a
  TypeError, never a silent fallback; no pin means the snapshot's own `at`, never the wall
  clock; (9) the input snapshot is never mutated and repeat calls are identical; (10) bench
  prints exactly one JSON line with seats, open quests, idle seats, busiest seat id and ms,
  and its guard reproduces every headline number from an independent recount.

DECIDED rules (the brief left these open; each is stated, tested and owned by this piece):

- **DECIDED: a seat is a unit whose kind is in `SEAT_KINDS`** (paid_seat, free_seat,
  phone_seat) — the world-summary precedent, so lead and runner units are not seats. On the
  real cut no quest names a lead or a runner unit, so nothing falls off the board for this
  reason; the rule is still stated so the count means one thing.
- **DECIDED: open = `OPEN_STAGES`, derived from the contract's `QUEST_STATUS`** (todo,
  claimed, blocked — everything except the terminal `done`/`void`), never a literal list of
  my own.
- **DECIDED: an open quest whose assignee is empty or names no seat unit lands in the
  `unassigned` bucket**, counted by stage and reported, never dropped. Per-seat counts plus
  `unassigned` equal the input's open quests per stage exactly (57 + 43 = 100 on the cut), so
  the sum the brief names is checkable rather than silently lossy.
- **DECIDED: busiest seat = the highest open-quest count, ties to the smallest seat id**
  (code-unit order). No age, region or kind enters the tie-break, and the seat with no open
  quest at all is never busiest. With no seat holding an open quest, busiest is null.
- **DECIDED: idle = a seat row with zero open quests**, listed as a row with all-zero stage
  counts and counted in `idle_seats` (8 on the real cut).
- **DECIDED: oldest-open age per seat projects `age_h` from the cut (`snapshot.at`, or
  `opts.sourceAt`) to the pinned read time (`opts.at`)**; a quest's own `created_at`-family
  timestamp wins over a derived born time when it has one. Undated quests are counted per
  seat (`undated`) and never aged 0.
- **DECIDED: the read time is never the wall clock.** With no pin the snapshot's own `at`
  stands, so the same input at the same pinned time renders an identical board.

## API

Module: `world_lab/pieces/seat-workload/seat-workload.mjs` (role-named module, not index.mjs).

| Export | Signature | What |
|---|---|---|
| `SEAT_KINDS` | `readonly string[]` | the seat kinds (`paid_seat`, `free_seat`, `phone_seat`) |
| `OPEN_STAGES` | `readonly string[]` | the open quest stages, derived from the contract enum |
| `seatWorkload` | `(snapshot, opts?) => report` | the pure board: one row per seat, the unassigned bucket, totals and the busiest seat |
| `createSeatWorkload` | `(snapshot, opts?) => store` | a bound store whose `applyDelta` updates only the affected seat's rows |

`report`:

```
{ at, source_at, read_at_ms, source_at_ms,
  stages: ['todo','claimed','blocked'],
  seats: 24,                       // seat rows listed
  rows: [ { seat, kind, region, by_stage: {todo, claimed, blocked}, open,
            oldest_open_age_s, oldest_open_age_h, oldest_open_quest_id, undated, idle } ],
  unassigned: { by_stage, open, undated },
  totals: { by_stage, open, assigned, unassigned, undated, idle_seats, busy_seats, seats },
  busiest: { seat, open, by_stage, oldest_open_age_h, oldest_open_quest_id } | null,
  idle: [seat id, ...]             // sorted, every seat with zero open quests
}
```

`opts`: `{ at, sourceAt }` — the pinned read time and the cut time; ISO string, epoch ms or
Date. `store`: `board()`, `seat(id)`, `busiest()`, `totals()`, `idle()`, `applyDelta(delta)`,
`snapshot()`, `at()`, `seq()`. `applyDelta` returns `{ changed: [seat id, ...], board }`.

The piece never edits the engine's contract or snapshot; it adds nothing outside
`pieces/seat-workload/` and its test file.

## Bench (measured 2026-12-16, run in `world_lab/` with `node pieces/seat-workload/bench.mjs`)

```
{"piece":"seat-workload","seats":24,"busy_seats":16,"idle_seats":8,"open_quests":100,"assigned":57,"unassigned":43,"undated":0,"busiest_seat":"phone_honor","busiest_open":18,"stages":{"todo":67,"claimed":33,"blocked":0},"reps":2000,"ms":0.16,"ms_per_build":0.16,"total_ms":312.4,"snapshot":{"units":77,"jobs":239,"meters":76,"machines":5,"quests":100}}
```

(ms varies per run; the counts are exact for the 2026-12-15 cut.)

## Tests

`world_lab/test/seat-workload.test.mjs` (node:test, real snapshot at module top plus planted
fixtures): stage sums reconcile on the planted fixture and the real snapshot; idle seats are
listed and counted; the oldest-open age is exact at a pinned read time (and in the future);
undated quests are counted and never aged 0; the busiest rule with a planted tie; one delta
rewrites only the affected seat with every other row byte-identical and a refused delta
changes nothing; pins in three forms, a bad pin refused, no pin means the snapshot's own time;
the input is never mutated; and the bench prints exactly one JSON line with the required keys.

## CONTRACT ASK

1. The Quest shape carries `age_h` but no `created_at`, so a quest's born time is derived
   (`snapshot.at - age_h`). The landed world-summary piece prefers a record's own timestamp
   when one exists; if the board cut ever adds `created_at` to quests, this piece reads it
   first with no code change needed beyond that field arriving.
2. An open quest with no assignee cannot be attributed to any seat. This piece reports it in
   an explicit `unassigned` bucket rather than forcing it onto a seat. If the engine wants the
   board to carry an owner field distinct from `assignee` (a lead accountable for unowned
   rows), that is a contract change, not a piece change.
3. Seats are the paid/free/phone unit kinds. Nothing in the snapshot names the seat a lead or
   a runner unit owns quests through, so if leads should carry a workload row, the board needs
   a seat field beyond `assignee`.