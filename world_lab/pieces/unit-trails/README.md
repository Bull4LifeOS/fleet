# unit-trails: each unit's recent path from replay deltas

Every unit that moves between regions leaves a short path behind it. This piece reads that path
from the replay journal's deltas — one region-change event sequence per unit id, in seq order,
ending at the unit's current region — and hands the scene pure data to draw: ordered points
`{region, seq, atMs}` plus, at any pinned read time, their ages and fading opacities. The piece
owns the trail computation only: no renderer, no timers, no wall clock. A unit with no journal
history has an empty trail, and that emptiness is counted, never hidden.

## STUDY note (FIRST-GO, five parts, written before the first code line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check; measured in this checkout
2026-12-16: that file is absent (`tools/` holds other checks), the same absence sibling rows
record. Per that precedent the note ships inside this deliverable and the operative checks are the
row CHECK, the full `node --test` suite, `python3 -m pytest -q` and the gates in `GATES.md`.

- **ASKS:** Build `world_lab/pieces/unit-trails/` + `world_lab/test/unit-trails.test.mjs` only.
  Each unit's trail is its region-change events from the landed replay journal's deltas in seq
  order (fake journal fixture), ending at its current region; other units' events never leak in.
  Trail length is capped at a stated maximum (oldest dropped, counted); aging/fading values are
  pure functions of event age at a pinned read time. A unit with no history yields an empty trail
  and increments the no-history count (the bench prints it). Applying one new delta extends only
  that unit's trail; a no-change delta changes none. `node pieces/unit-trails/bench.mjs` prints
  one JSON line `{"piece":"unit-trails",...}` with units trailed, total points, no-history count
  and ms to build all trails from a scripted journal. Extend the landed replay/units shapes;
  never edit their folders or break their APIs/tests; never edit `src/feed/` or `data/`.
- **BEST:** No trail code exists to extend (measured 2026-12-16 by four reader sub-agents: zero
  `trail`/`fade`/`maxLength` implementation hits in `world_lab/`; only an unrelated job id).
  So compose the landed precedents: consume contract Deltas (`src/feed/contract.js:47`,
  `{schema, at, seq, ops}`) through the reference `applyDelta` (`src/feed/apply.js:12-29` —
  seq must be previous + 1, upserts merge partially, input never mutated), and derive each
  delta's region sequence against the evolving pre-image exactly as `roadflow` does
  (`pieces/roadflow/roadflow.mjs:186-201`: sequential ops read the region earlier ops left,
  consecutive repeats collapse). Age purely at a pinned time, the house pattern of roadflow's
  `positionAt` (`roadflow.mjs:359-363`, "a pure query") and fires' clamped `sizeOf`: the reader
  passes `atMs`, nobody reads a wall clock. Cap per unit with an explicit dropped counter
  (replay `maxDeltas` ring, `pieces/replay/replay.js:61-70`; feed-client's counted drops).
  Reference-identity no-change semantics follow `apply.js:1-3` copy-on-touch: only the touched
  unit's trail array is replaced, every other trail keeps `===`.
- **DATA:** Real snapshot `world_lab/data/snapshot/world.json` (schema `b4l-world/1`,
  `contract.js:10`): 10 regions R1–R10 (`contract.js:13-25`), 77 units (`world.json:78-1619`).
  A Unit's current region is the scalar `unit.region` (`contract.js:33-35`); there is no
  position and no per-unit timestamp anywhere in the contract, so a point's time comes from the
  enclosing delta's `at` (`contract.js:47` — ops carry no time), and a snapshot's units are last
  observed at `snapshot.at`. The on-disk snapshot carries no `seq`, so it is seq 0
  (`apply.js:14`). The replay piece keeps its journal private (no public delta iterator,
  `pieces/replay/replay.js:99-261`), so this piece ingests Delta objects itself, push-style —
  the same objects `ReplayBuffer.push` accepts. Bench builds all trails from a scripted journal
  over the real snapshot units so its numbers are comparable run to run.
- **PLAN:** TDD, tests red first, one rule at a time. (1) `unit-trails.mjs`: pure helpers
  `opacityAt(point, atMs, fadeMs)` / `agedPoints(points, atMs, fadeMs)` (age clamped >= 0,
  opacity `1 - age/fadeMs` clamped to [0,1]); `createUnitTrails(snapshot, {maxPoints=16,
  fadeMs=300000})` seeding each unit's current region at seq `snapshot.seq ?? 0` / `snapshot.at`
  with an empty trail; `applyDelta(delta)` validating through reference `applyDelta` first, then
  staging roadflow-style region changes per `units` op (insert registers with no point — an
  insertion is not a region change; a first move prepends the origin point stamped with the
  unit's last-observed seq/at; remove deregisters), capping per unit with dropped counted,
  committing atomically (a refused delta changes nothing, refs included); `trail`, `trailAt`,
  `trailInfo`, `currentRegion`, `ids`, `stats` (`{seq, deltas, units, units_trailed,
  no_history, points, dropped}`); `buildTrails(snapshot, journal, options)` =
  create + applyJournal in seq order. (2) `bench.mjs`: scripted journal over the real 77 units,
  timed build, one JSON line. (3) This README's measured numbers, `GATES.md`, full checks,
  checker + reviewer sub-agents, commit only FILES.
- **DONE-10/10:** (1) seq-ordered region-change trails ending at current region, no cross-unit
  leak — tests + gate; (2) cap at the stated maximum, oldest dropped and counted, and aging a
  pure function of event age at a pinned time — tests + gate; (3) no-history unit = empty trail
  counted in stats and printed by the bench — tests + gate; (4) one delta extends only its unit
  (reference-checked), a no-change delta changes none — tests + gate; (5) bench prints one JSON
  line with units trailed, total points, no-history, ms — gate; (6) full
  `node --test "test/*.test.mjs"`, `python3 -m pytest -q`, no edit outside FILES — gates.

## API

- **What a trail is.** The seed snapshot registers each unit's current region as
  last-observed at `(snapshot.seq ?? 0, snapshot.at)` with an empty trail — a snapshot is not
  journal history, so every unit starts in the no-history count. A region-changing upsert
  appends the destination point at the delta's seq/`at`; the first move also prepends the
  origin point stamped with the unit's last-observed seq/`at`, so a trail always reads as a
  path ending at the current region. Same-region upserts append nothing but re-stamp the
  last-observed marker. Sequential ops on one unit inside one delta evolve step by step
  (the `roadflow` rule), each step a point stamped with that delta's seq/`at`.
- **Inserts and removes.** An insert is not a region change: the unit registers with an
  empty trail (its first later move prepends the insert point). A `remove` deregisters the
  unit and clears its trail. `applyDelta`'s frozen `{seq, changed}` names the units whose
  *trail array* changed — for insert-then-remove of a point-less unit that is nobody.
- **Cap and counting.** Each trail is capped at `maxPoints` (default `DEFAULT_MAX_POINTS`
  = 16): oldest points drop and are counted per unit (`trailInfo().dropped`) and summed in
  `stats().dropped` over *currently registered* units — a removed unit's dropped count
  leaves the total with it. `stats().no_history` counts registered units whose trail is
  empty; `units_trailed` counts the rest. Unknown ids read the shared frozen empty trail
  but are never counted.
- **Aging is pure.** `trailAt(id, atMs, fadeMs?)` and `agedPoints`/`opacityAt` never read a
  wall clock and never mutate the store: `ageMs = max(0, atMs - point.atMs)`,
  `opacity = clamp(1 - ageMs/fadeMs, 0, 1)`, with the tracker's `fadeMs` (default
  `DEFAULT_FADE_MS` = 300000) when no override is given. Times accept epoch ms, a `Date`,
  or a time string; anything else throws `TypeError`.
- **Refusals are whole-delta.** Every delta passes the reference `applyDelta` first (seq
  chain and merged-record validity, `src/feed/apply.js`), then the parseable/non-backwards
  time check; staging commits only after both, so a refused delta changes nothing — trail
  references included. `applyJournal` is per-delta atomic, not whole-journal. The seed
  snapshot is treated as immutable feed state (the `apply.js` convention); only its
  `units`, `at`, `seq` and (when present) `schema` are read, and every unit's region must
  be a contract region with no duplicate ids.

```js
import { createUnitTrails, buildTrails, agedPoints, opacityAt,
         DEFAULT_MAX_POINTS, DEFAULT_FADE_MS } from './unit-trails.mjs';

const trails = createUnitTrails(snapshot, { maxPoints: 16, fadeMs: 300_000 });
trails.applyDelta(delta);            // {seq, changed:[unitId...]}; changed trails only
trails.applyJournal([d1, d2]);       // apply in given (seq) order, per-delta atomic
trails.trail(unitId);                // frozen [{region, seq, atMs}]; shared frozen [] if none
trails.trailAt(unitId, atMs);        // frozen [{region, seq, atMs, ageMs, opacity}] (pure read)
trails.trailInfo(unitId);            // {id, currentRegion, points, dropped, hasHistory}
trails.currentRegion(unitId);        // region string or undefined
trails.ids();                        // registered unit ids, snapshot/insert order
trails.stats();                      // {seq, deltas, units, units_trailed, no_history, points, dropped}
buildTrails(snapshot, journal, options); // create + applyJournal, returns the tracker
agedPoints(points, atMs, fadeMs);    // pure aged copies, frozen
opacityAt(point, atMs, fadeMs);      // 1 at/before its time, 0 at age >= fadeMs
```

## Bench (measured)

Run: `node pieces/unit-trails/bench.mjs` (from `world_lab/`). It scripts a 59-delta journal
over the real snapshot's 77 units — the first 30 units move one minute apart, the first 10
move again, and the very first unit moves 21 times in all (past the 16-point cap); the other
47 never move — then times `buildTrails` over it (generation excluded) and guards every count
before printing. Measured 2026-12-16:

```
{"piece":"unit-trails","units":77,"deltas":59,"units_trailed":30,"total_points":83,"no_history":47,"dropped":6,"ms":14.07}
```

Counts are exact and invariant (30 trailed = 16 capped points for the first unit + 9 units
with 3 points + 20 units with 2 points = 83; 6 dropped from the first unit's 22 raw points;
47 untouched). `ms` is wall time and varies run to run (3.8 to 18.08 observed across repeated
runs on this runner the same day); the bench throws rather than print a line whose counts
disagree with the scripted journal.

Fix (t_2612160732347b4bc7): the bench now anchors its journal at `(snap.seq ?? 0) + 1`, so a snapshot carrying seq 41 journals from seq 42 and still prints the line above (the on-disk snapshot carries no `seq`, so its numbers are unchanged).

## Tests

`world_lab/test/unit-trails.test.mjs` (node:test, 21 tests): fake-journal trails in seq order
ending at the current region with no cross-unit leak; the stated cap (oldest dropped and
counted, a one-point maximum, an exact fit dropping nothing, one delta overflowing);
pure aging at pinned times (opacity boundaries, pre-event clamping, reads never mutating the
store); the no-history empty trail and its count (including unknown ids never counting);
one delta extending only its unit by reference and a no-change delta changing none;
`buildTrails` equalling stepwise application; sequential ops in one delta; insert/remove
registration semantics including insert-then-remove and remove-then-reinsert in one delta;
atomic refusals (seq gap, unknown region, backwards time, unparseable time, bad options,
snapshots and read times); frozen trails and the shared empty array; the real snapshot
seeding 77 units untouched until a real region change; and the bench printing one JSON line
for a snapshot carrying seq 41.

## CONTRACT ASK

None required: journal deltas plus `snapshot.at` suffice, and no feed field is missing. One
proposal for engine, not required: the `replay` piece keeps its journal private (no public
delta iterator), so a Suite caller must retain the Delta objects it already feeds the buffer
to build trails here. Exposing the stored deltas from `ReplayBuffer` would let the scene
build trails straight from the buffer; until then this piece ingests deltas itself,
push-style, exactly the objects `ReplayBuffer.push` accepts.
