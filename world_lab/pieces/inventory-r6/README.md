# inventory-r6 — the R6 THE GITHUB RUNNERS inventory panel

One panel for region R6 (the GitHub runners lane): every unit, job, meter, machine and quest of R6
present in a snapshot, as readings that carry their source and read time, plus the region's fires and
its move names as data only. Pure functions, no DOM, no renderer, no I/O: a Suite port is a copy.

## STUDY note (FIRST-GO, five parts, written before the first code line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check; measured in this checkout on
2026-12-16: reading that path fails (file not found), the same absence the sibling `fires` piece records
(`pieces/fires/README.md:7-11`). Per that precedent the note ships inside the deliverable (this file) and
the operative checks are the row CHECK, the full `node --test` suite and `python3 -m pytest -q`; no claim
is made that the named door test passes.

- **ASKS:** Build the inventory panel MODULE for R6 in `world_lab/pieces/inventory-r6/`. Export
  `panelData(snapshot, regionId)` returning `{region, readings, fires, moves}`: readings = one entry per
  unit/job/meter/machine/quest of the region in the snapshot, each `{"name", "value", "source", "at"}`
  with source/at from `snapshot.sources` (never invented; a collection with no source is flagged
  `missing-source`); fires = `firesFrom(snapshot)` filtered to the region; moves = move names as data
  only, nothing executed. Export `renderText(panel)` returning one line per reading:
  `"<name> = <value> [<source> @ <at>]"`. Tests for every rule in `world_lab/test/inventory-r6.test.mjs`,
  a bench printing one JSON line `{"piece": "inventory-r6", ...}` with this region's reading count and
  the ms to build all ten regions' panels, and this README. No edit outside the row's FILES; a contract
  change becomes a CONTRACT ASK below, never an edit to `src/feed/` or `data/`.
- **BEST:** Reuse the engine's contract, never re-derive it: region membership is the record's own
  `region` field (`src/feed/contract.js:30,33-41`), fires are `firesFrom` filtered
  (`src/feed/contract.js:102-119`, "a piece may show fires better, never find fewer"), sources are keyed
  by collection (`snapshot.sources[coll]`, `contract.js:42-44,85`). Conventions from the four landed
  sibling pieces (read 2026-12-16): role-named module not `index` (`pieces/hud/format.js`,
  `pieces/fires/fires.mjs`), bench loads the snapshot with `new URL(...)` and prints exactly one JSON
  line with `piece` first, tests are flat `node:test` cases over the real snapshot at module top.
  The hud piece's `sourceOf` fallback shape (`pieces/hud/format.js:96-103`: named source or an honest
  unknown) is the model for the missing-source flag, with this row's word `missing-source`.
- **DATA:** Measured 2026-12-16 from the real snapshot (`world_lab/data/snapshot/world.json`, cut
  2026-12-15T19:34:26Z): top-level collections units 77, jobs 239, meters 76, machines 5, quests 100
  (497 entities). R6 (`contract.js:19`, snapshot regions[5]) holds units 50 (`git1`..`git50`, all
  `alive: "waiting"`), jobs 3 (`screen_runner` disabled, `burst_feeder` disabled, `burst_lander`
  enabled), meters 1 (`runner_lane`, value null, GREEN), machines 0 (every machine record is R7),
  quests 2 (both `todo`) — 56 readings. Sources: units `agent table` @ 2026-12-15T19:31:27Z, jobs
  `job table` @ `` (empty read time, as cut), meters `vitals` @ 2026-12-15T18:43:52Z, machines
  `machines feed` @ 2026-12-10T22:09:52Z, quests `board (open rows)` @ 2026-12-15T19:34:26Z.
  R6 fires in the cut snapshot: none (no stopped R6 unit, the one R6 meter is GREEN, no blocked R6
  quest, and machine fires are forced to R7 by `contract.js:113`). The ten regions partition all 497
  entities (R1 73, R2 6, R3 86, R4 47, R5 10, R6 56, R7 34, R8 170, R9 8, R10 7). Environment: node
  v22.23.5, npm 10.9.9 (measured 2026-12-16).
- **DECIDED (moves source):** the plan the brief cites (section 2 move names per region) is not in this
  clone — `contract.js:2` points at a hub path (`engine/current/plan/world-master-plan.md`) that does
  not exist here, and a repo-wide search for it and for the region title finds only the contract and
  snapshot-tool pointers (`contract.js:2,12`, `tools/snapshot.py:53`). DECIDED: never invent move names
  and label them the plan's; `moves` is the region's real commands as evidenced in the snapshot — the
  ids of its jobs, in snapshot order, strings only — and CONTRACT ASK 1 below asks engine to confirm or
  replace them with the plan section 2 names when this piece is ported. The shape the brief fixes
  (strings only, data only, nothing executed) holds either way.
- **PLAN:** TDD, one rule at a time, each test watched red first. (1) `panelData(snapshot, regionId)`
  walks `COLLECTIONS` in contract order, keeps records with `region === regionId`, and emits
  `{name: rec.id, value: <headline field>, source, at}` where the headline field per collection is
  units `alive`, jobs `enabled`, meters `value`, machines `state`, quests `status` (null stays null,
  false/0 stay as cut); source/at come from `snapshot.sources[coll]`, and a collection whose entry
  names no source yields `source: "missing-source"`, `at: null`. Unknown region ids throw a
  `RangeError`. (2) fires = `firesFrom(snapshot)` filtered to the region, moves = the region's job ids.
  (3) `renderText(panel)` joins one `"<name> = <value> [<source> @ <at>]"` line per reading with
  newlines (empty panel -> empty string; null value/at print as `null`, never a guessed number).
  (4) bench: build all ten regions' panels repeatedly, guard that R6 readings and the ten-region
  partition match the snapshot counts, print one JSON line. (5) this README with measured numbers,
  then the commit.
- **DONE-10/10:** (1) every R6 entity listed, none from other regions, counts cross-checked against
  the snapshot in the test — gate G1. (2) every reading carries source/at from `snapshot.sources`;
  a sourceless collection is flagged `missing-source` — gate G2. (3) fires are exactly the region
  fires of `firesFrom`; moves are strings only, nothing executed — gate G3. (4) `renderText` emits one
  line per reading in the brief's shape — gate G4. (5) bench prints one JSON line with the R6 reading
  count and ms for all ten panels — gate G5. (6) `npm ci --ignore-scripts && node --test
  "test/*.test.mjs"` in world_lab and `python3 -m pytest -q` pass with no edit outside FILES — gates
  G6/G7. (7) STUDY note and README sections — gate G8. (8) the whole piece test file — gate G9.
  (9) commits on the row branch — gate G10. (10) re-read of the finished piece against every DONE WHEN
  line by an independent checker before finishing.

## API

`world_lab/pieces/inventory-r6/panel.mjs`:

- `panelData(snapshot, regionId)` -> `{region, readings, fires, moves}`:
  - `region` is the region id string as passed (an unknown id throws `RangeError`).
  - `readings` is one `{name, value, source, at}` per record of the region, in contract collection
    order (units, jobs, meters, machines, quests) and snapshot order within a collection. `name` is
    the record id. `value` is the record's headline field for its collection: units `alive`, jobs
    `enabled`, meters `value`, machines `state`, quests `status`, exactly as cut (null stays null).
    `source`/`at` are `snapshot.sources[collection].name` and `.at` (missing `at` reads as null);
    a collection with no named source yields `source: "missing-source"`, `at: null` — never an
    invented source or time.
  - `fires` is `firesFrom(snapshot)` filtered to this region, in `firesFrom` order.
  - `moves` is the region's job ids in snapshot order (strings only, data only; see DECIDED above).
  The snapshot is never mutated.
- `renderText(panel)` -> one string: one `"<name> = <value> [<source> @ <at>]"` line per reading,
  joined with `\n` and no trailing newline; an empty panel renders as the empty string. Null or
  missing values and read times print as `null`; a jobs reading in the cut snapshot prints its source's empty
  read time (`[job table @ ]`) because that is what the snapshot carries.

## Bench (measured 2026-12-16, run in world_lab/ with `node pieces/inventory-r6/bench.mjs`)

```
{"piece":"inventory-r6","region":"R6","readings":56,"fires":0,"moves":3,"regions":10,"readings_all_regions":497,"rounds":200,"ms_all_ten_regions":0.185}
```

At the cut snapshot size (77 units, 239 jobs, 76 meters, 5 machines, 100 quests): R6 carries 56
readings and no fires, and building all ten regions' panels takes 0.19 ms on average (three
consecutive runs measured 0.185, 0.201 and 0.191 ms per all-ten build over 200 rounds each). The
bench guard refuses to print a rate unless the R6 readings equal the snapshot's own R6 entity count
and the ten panels partition all 497 entities exactly once, so the timing always measures the real
panel sizes.

## Tests

Every rule of the brief has a test in `world_lab/test/inventory-r6.test.mjs` (node --test, flat
cases over the real snapshot): the R6 count cross-check with none from another region, source/at
from `snapshot.sources` per collection reading, the missing-source flag (deleted source, nameless
source, timeless source, and a sourceless synthetic snapshot), fires exactly the contract's region
fires (including a synthetic stopped unit, AMBER meter and blocked quest, plus an R4 fire that must
not leak in), moves as strings only equal to the region's job ids and fresh per call, renderText
one line per reading with exact cut lines, per-collection headline values (machines proven on the
R7 panel, since R6 has no machine), the ten-region partition of all 497 entities, unknown-region
refusal, snapshot purity, the exact reading/panel shapes, and the empty snapshot.

## CONTRACT ASK

1. **Move names.** DECIDED above: plan section 2 lives on the hub (`src/feed/contract.js:2` points at
   `engine/current/plan/world-master-plan.md`), which is not in this clone, so its R6 move names could
   not be transcribed. `moves` therefore carries the region's real job ids from the snapshot
   (`screen_runner`, `burst_feeder`, `burst_lander` for R6 in the cut) as strings-only data. Ask:
   engine confirms these against plan section 2 or supplies the plan names; swapping the list inside
   `panelData` is the only change needed, and the brief's strings-only, executes-nothing rule already
   holds.
2. **The jobs source names no read time.** The cut snapshot carries `sources.jobs.at === ""`
   (`data/snapshot/world.json`, generated at `tools/snapshot.py:207`), so job readings carry an empty
   `at`. This piece prints what the snapshot carries and invents no time; a real read time for the job
   table belongs in the snapshot tool. Engine decides.
3. **Machine fires are forced to R7.** `firesFrom` hardcodes a machine fire's region to `R7`
   (`src/feed/contract.js:113`) instead of the machine record's own `region`, so no machine record can
   ever burn in R6 (today all five machine records are R7 anyway). This piece inherits the contract's
   filtered result unchanged — panels show exactly the region's `firesFrom` fires, never fewer. Engine
   decides whether the contract should use the record's region.
