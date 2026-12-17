# piece: seat-assigner — seat assignment suggester by workload and stage

Given board-shaped quests (stage, region, age) and seat-shaped workloads (open counts,
alive state), this piece suggests the seat for each new quest: the **alive** seat with the
**least open claimed+READY load**, ties broken by **seat id in code-unit order**. Seats with
no workload input read `no reader yet` and are never suggested. An empty quest input yields an
explicit `null` seat with a reason, never a guessed seat. Every suggestion is a pure function
of the two inputs and carries its reasons as data — the winner's counts and load beside the
runner-up's, the tie set, and the excluded/no-reader seats.

**Fixed (row t_2612162351118658a0):** the module's `fail()` diagnostics built their message by interpolating `JSON.stringify(value)`, so a count (or seat id, alive, stage, region, age, id) that JSON cannot serialize threw the engine's unprefixed "Do not know how to serialize a BigInt" `TypeError` before `fail()` ran, losing the `seat-assigner:` prefix and the seat/key names; every diagnostic now renders its value through a never-throwing `show()` so the promised prefixed `TypeError` always names its field.

## STUDY note (FIRST-GO, five parts, written before the first code line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check; measured in this
checkout on 2026-12-16 that path does not exist (`tools/` holds only
`study_freshness_check.py`), the same absence the landed seat-workload, route-planner and
seat-health pieces record. Per that precedent the note ships inside the deliverable (this
file) and the operative checks are the row CHECK, the full `node --test` suite and
`python3 -m pytest -q`; no claim is made that the named door test passes.

- **ASKS:** Build `world_lab/pieces/seat-assigner/` and `world_lab/test/seat-assigner.test.mjs`
  and nothing else: G-42, the seat assignment suggester over board-shaped quests (stage,
  region, age) and seat-shaped workloads (open counts, alive state). Suggest the seat for a new
  quest by one stated rule — least open claimed+READY load among alive seats, tie-break by seat
  id — with reasons (winner counts vs runner-up) as data. Seats with no workload input are
  `no reader yet` and never suggested; a single-seat input suggests it with runner-up null;
  empty quest input yields an explicit null seat and reason, never a guessed seat. Done when
  the six DONE-WHEN lines hold: planted fixtures incl. exact tie by id and all-idle first id;
  no-reader never suggested and counted in the bench; reasons carry winner/runner-up counts;
  empty quest input null+reason; `node pieces/seat-assigner/bench.mjs` prints one JSON line
  `{"piece":"seat-assigner", ...}` with seats considered, suggestions made, no-reader seats
  and ms per 1,000 suggestions; the full world_lab node suite and `python3 -m pytest -q` pass
  with no edit outside FILES. Never edit `world_lab/src/feed/` or `world_lab/data/`; a
  contract need goes below as CONTRACT ASK.
- **BEST:** Follow the landed siblings, never redo them. Seats are the contract's seat kinds —
  `UNIT_KINDS` minus `lead`/`runner`/`server` = `paid_seat`, `free_seat`, `phone_seat`
  (`pieces/world-summary/world-summary.mjs:31`, `pieces/seat-workload/README.md:85-88`); the
  contract's `Quest.status` enum is the board stage (`src/feed/contract.js:29,40-41`), and the
  piece accepts `stage` (the brief's word) with `status` as the board-shape alias. The
  workload input is seat-shaped: seat id, contract `alive` state (`working`/`waiting`/`stopped`,
  `contract.js:27`), and open counts for the two load stages `claimed` and `READY`; `stopped`
  seats are not alive and never suggested (`working`/`waiting` are eligible). `no reader yet`
  is the exact sibling marker (`pieces/seat-card/seat-card.mjs:9`): absent open counts or
  absent alive state is a reader gap, counted and never guessed zero. Pure frozen output, no
  I/O/clock/mutation, deterministic code-unit id tie-break, explicit results for empty/no
  candidate — the universal piece shape (`pieces/seat-workload/README.md:76-106`,
  `pieces/route-planner/README.md:108-147`). No external library or web source: the repo's
  contract, snapshot and sibling pieces (read 2026-12-16) are the deciding sources, so no
  freshness window applies beyond them.
- **DATA:** Measured 2026-12-16 from the real snapshot (`world_lab/data/snapshot/world.json`,
  cut 2026-12-15, `at` 2026-12-15T19:34:26Z, node v22.23.5): 77 units, 239 jobs, 76 meters,
  5 machines, 100 quests. Seat kinds: 9 free_seat + 12 paid_seat + 3 phone_seat = **24
  seats**; alive among seats **working 15 / waiting 5 / stopped 4** (the cut's 17 working
  includes 2 lead units). Quests: 100 open — 67 todo / 33 claimed / 0 blocked; 57 assigned
  over 16 seats, 43 unassigned; per-seat claimed counts (the only claimed+READY stage the cut
  carries; READY-stage rows are 0 because the contract status enum has no READY) run from 0 to
  `phone_honor` 10 (`phone_s23` 3, `vega` 3, `deneb`/`engine_helper`/`forge`/`phone_s7` 2,
  eleven seats 1, eight seats 0). So the real derived workload fixture has 24 seats: 23 with
  reader counts, 1 planted no-reader probe (last alive seat by id with zero claimed rows,
  `sirius`) to exercise the no-reader path honest to the cut; 19 eligible (15 working + 4
  waiting), 4 stopped ineligible. Least load is 0, tied between `atlas`, `gemini_paid` and
  `nous1`, so the id tie-break picks `atlas` and names `gemini_paid` runner-up. The board and
  its quests carry no per-seat `open`/`READY` field, so the workload input is the caller's
  contract, supplied by the landed seat-workload piece or the Suite; bench derives the counts
  it can from the snapshot's real `claimed` quests and states the rest.
- **PLAN:** (1) `GATES.md` with one runnable gate per DONE-WHEN line. (2) Tests first in
  `world_lab/test/seat-assigner.test.mjs` (red): planted winner with stopped excluded, exact
  tie by id, all-idle first id, no-reader never suggested/counted, single-seat runner-up null,
  empty quest input null+reason, READY counted in load, malformed refusals, purity/frozen
  outputs, batch/real-snapshot oracle and the one-JSON-line bench test. (3)
  `seat-assigner.mjs`: `suggestSeat(quest, workloads)` single pure suggestion,
  `suggestAssignments(quests, workloads)` batch over board-shaped quests, constants
  `NO_READER_YET`, `RULE`, `TIE_BREAK`. (4) `bench.mjs` guard-then-time on the real snapshot,
  one JSON line. (5) README measured numbers, checker + reviewer sub-agents, commit only in
  FILES.
- **DONE-10/10:** (1) suggested seat is the rule's winner on planted fixtures including an
  exact tie asserted by id and the all-idle first id; (2) a seat with no workload input is
  never suggested and counted no-reader in the bench output; (3) the suggestion carries the
  winner's and runner-up's counts as data, and single-seat input has runner-up null; (4)
  empty quest input yields explicit null seat + reason, never a guessed seat; (5) bench prints
  one JSON line `{"piece":"seat-assigner", ...}` with seats considered, suggestions made,
  no-reader seats and ms per 1,000 suggestions; (6) full `node --test "test/*.test.mjs"` and
  `python3 -m pytest -q` pass with no edit outside FILES; (7) stopped seats excluded, waiting
  eligible, READY counts in load; (8) workloads with missing `open` or missing `alive` are
  `no reader yet` and never guessed zero; (9) inputs never mutated, outputs frozen, repeat
  calls identical; (10) malformed inputs refused with `seat-assigner:` TypeError, and the
  README + GATES carry measured numbers and real check output.

## API

Module: `world_lab/pieces/seat-assigner/seat-assigner.mjs` (ESM, named exports, no I/O, no
clock, no DOM — a Suite port is a copy).

| Export | Signature | What |
|---|---|---|
| `NO_READER_YET` | `'no reader yet'` | exact marker for a seat with no workload input |
| `RULE` | `'least-open-claimed+READY'` | the rule code carried by every suggestion |
| `TIE_BREAK` | `'seat-id'` | the tie-break code carried in reasons |
| `suggestSeat` | `(quest, workloads) => suggestion` | pure suggestion for one board-shaped quest |
| `suggestAssignments` | `(quests, workloads) => result` | pure batch over a list of board-shaped quests |

**Workload record** (seat-shaped input array):
`{ seat, alive, open: { claimed, READY } }` — `seat` (alias `id`) is a non-empty string;
`alive` (alias `state`) is one of the contract's `working` / `waiting` / `stopped`; `open`
(alias `open_counts` or `counts`) holds non-negative finite counts for the two load stages,
`claimed` and `READY` (lowercase `ready` accepted; an omitted stage count is 0 when the other
is present). A record with no `open` object or no `alive` state is **`no reader yet`** —
counted, never suggested, never treated as zero load. A `stopped` seat with reader counts is
ineligible (not alive) and listed separately. Duplicate seat ids and malformed fields throw a
`seat-assigner:` `TypeError`.

**Quest record** (board-shaped input): `{ id?, stage, region, age_h? }` — `stage` accepts the
brief's field name and the board's `status` alias (`todo`/`claimed`/`blocked`/…); `region` is
a string; age is `age_h` (alias `age`) or null. Stage, region and age are carried into the
suggestion and its reasons; the ranking rule itself is the stated workload rule only (the
brief names no stage/region/age filter or weight). Null, `undefined`, `{}`, `[]`, or a record
with none of stage/region/age is empty quest input -> explicit null suggestion + reason.

**Suggestion** (frozen):

```
{ seat: 'atlas' | null,
  winner: { seat, alive, counts: { claimed, READY }, load } | null,
  runner_up: { seat, alive, counts: { claimed, READY }, load } | null,
  reason: 'least-open-claimed+READY' | 'no-quest' | 'no-eligible-seat',
  quest: { id, stage, region, age_h } | null,
  reasons: {
    rule: 'least-open-claimed+READY', tie_break: 'seat-id',
    quest, winner, runner_up,
    winner_counts: { claimed, READY } | null,
    runner_up_counts: { claimed, READY } | null,
    load_gap: number | null,            // runner_up.load - winner.load
    tied_with_winner: [seat id, ...],   // eligible seats at the min load, id order
    tie_break_applied: boolean,
    seats_considered, eligible_seats, ineligible_seats, no_reader_seats,
    no_reader: [seat id, ...],
    detail: string
  } }
```

`load = claimed + READY`. Eligible seats are alive (`working` or `waiting`) with workload
reader counts; ranking is ascending `(load, seat id)` in code-unit order, so the winner is
the least-load eligible seat and an exact tie goes to the smaller id. `runner_up` is the next
ranked eligible seat, or `null` when fewer than two eligible seats exist. `suggestAssignments`
returns `{ suggestions, suggestion, seat, reason, reasons, suggestions_made,
seats_considered, eligible_seats, ineligible_seats, no_reader_seats, no_reader }`; with an
empty quest list it returns `suggestions: []`, `suggestion: null`, `reason: 'no-quests'`.

## Bench

To be measured on the real snapshot after the build.

## Tests

`world_lab/test/seat-assigner.test.mjs` covers every rule of the brief (planted winner, exact
tie by id, all-idle first id, no-reader never suggested and counted, single-seat runner-up
null, empty quest input null+reason, READY counted in load, stopped vs waiting, malformed
refusals, purity/frozen outputs, the real-snapshot oracle, and the one-JSON-line bench with
its required keys).

## CONTRACT ASK

1. The snapshot's Quest carries `status` (`todo`/`claimed`/`blocked`/`done`/`void`) and no
   `READY` stage or per-seat open-count workload field. This piece therefore takes the
   seat-shaped workload input from its caller (the landed seat-workload piece or the Suite)
   and accepts `stage` or the board's `status`; if the feed adds a READY stage or a workload
   collection, a Suite port reads it directly with no rule change.
2. A seat with no workload input cannot be told from an idle seat by the snapshot alone; the
   workload record's absent/null `open` or `alive` is the explicit `no reader yet` gap. If the
   feed wants the bench's real no-reader probes driven by live data, it needs a per-seat
   workload reader field rather than a piece guess.
