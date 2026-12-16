# piece: inventory-r7 — the R7 THE MACHINES inventory panel

One reading per entity of a region, each with its source and age: `panelData(snapshot, regionId)` returns
`{region, readings, fires, moves}`, and `renderText(panel)` prints one plain-text line per reading. No DOM, no
renderer, no execution — a Suite port is a copy. Generic over the ten regions (the bench builds all ten); R7 is the
region this row ships and tests against the real snapshot.

## STUDY note (FIRST-GO, five parts, written before the first code line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check; measured in this checkout on 2026-12-16 it is
absent (`tools/` holds only `study_freshness_check.py`), the same absence the sibling `pieces/fires/README.md` records.
Per that precedent the note ships inside the deliverable (this file) and the operative checks are the row CHECK, the
full `node --test` suite and `python3 -m pytest -q`; no claim is made that the named door test passes.

- **ASKS:** Build the R7 inventory panel as its own piece: export `panelData(snapshot, regionId)` returning
  `{region, readings, fires, moves}` — readings one per unit/job/meter/machine/quest of the region in the snapshot,
  each `{name, value, source, at}` with source/at from `snapshot.sources` (never invented; a collection with no
  source yields a reading flagged `missing-source`); fires exactly `firesFrom(snapshot)` filtered to the region;
  moves the plan section 2 names for the region, as data only, executing nothing. Export `renderText(panel)` giving
  one line per reading, `"<name> = <value> [<source> @ <at>]"`. Tests for every rule, a bench printing one JSON
  line, and this README. Only `world_lab/pieces/inventory-r7/` and `world_lab/test/inventory-r7.test.mjs`; only the
  packages in `world_lab/package.json`.
- **BEST:** Reuse the engine's contract, never rebuild it: `REGIONS`/`COLLECTIONS` (`src/feed/contract.js:13-30`) and
  `firesFrom` (`contract.js:102-119`) are imported, so region names, collection order and the fire rule stay the
  board's own. Conventions from the landed sibling pieces: role-named module (`pieces/hud/format.js`,
  `pieces/fires/fires.mjs`), `node:test` + `node:assert/strict` with the real snapshot at module top
  (`test/fires.test.mjs`), bench loads the snapshot with `new URL(...)` and prints one JSON line with `piece` first
  and a guard that throws rather than print a lying rate (`pieces/fires/bench.mjs`). No inventory piece exists to
  copy (measured 2026-12-16: no `inventory*` file in the repo), so the folder starts fresh on those conventions.
- **DATA:** Measured from the real snapshot (`world_lab/data/snapshot/world.json`, cut 2026-12-15T19:34:26Z) on
  2026-12-16: collections units 77, jobs 239, meters 76, machines 5, quests 100. R7 holds 0 units, 12 jobs,
  14 meters, 5 machines (all of them) and 3 quests = 34 readings. Sources: units "agent table" 19:31:27Z, meters
  "vitals" 18:43:52Z, machines "machines feed" 2026-12-10T22:09:52Z, quests "board (open rows)" 19:34:26Z — but
  jobs names "job table" with `at: ""`, no read time at all. Reference fires: 24 in total, 4 in R7 (meters
  `laptop_load`, `census`; machines `box`, `phones_4`). The plan section 2 move names are **not in this repo**:
  `contract.js:1-2` points at a hub path `engine/current/plan/world-master-plan.md` that no file in the checkout
  matches (repo-wide search: the only hit is that pointer), and `world_lab/README.md:7-8` defines moves generically
  with no per-region list. Environment measured 2026-12-16: node v22.23.5, npm 10.9.9.
- **PLAN:** TDD, each test watched red first. (1) `panelData(snapshot, regionId)`: resolve `region` from the
  contract's `REGIONS` (an unknown id throws, never invents a region); readings in `COLLECTIONS` order and snapshot
  order within a collection, `name` = `"<collection>:<id>"`, `value` = the entity's primary raw field — units
  `alive`, jobs `enabled`, meters `value`, quests `status`, machines a summary string of its raw telemetry fields
  (see DECIDED below). (2) Source rule: copy `snapshot.sources[coll].name/at` only when both are non-empty
  strings; otherwise `source` is exactly `"missing-source"` and `at` is the recorded string or `""` — never a
  guessed time. (3) `fires` = `firesFrom(snapshot).filter(f => f.region === regionId)`. (4) `moves` = a fresh copy
  of the region's rows from one `MOVES_BY_REGION` table (empty today, DECIDED below); strings only, nothing runs.
  (5) `renderText(panel)` joins `"<name> = <value> [<source> @ <at>]"` lines with `\n`. (6) Bench: repeated builds
  of all ten regions' panels on the real snapshot, guarded on the R7 count cross-check. (7) This README with
  measured numbers, then the commit.
- **DONE-10/10:** (1) R7 panel lists exactly the 34 R7 entities and none from other regions — test computes the
  expected set from the snapshot itself + gate G1. (2) Every reading's source/at equals its collection's entry in
  `snapshot.sources`, and a source-less collection yields `missing-source` readings — tests + gate G2. (3) Fires
  equal the filtered reference rule; moves are strings only and nothing is executed (pure function, snapshot
  unmutated) — tests + gate G3. (4) `renderText` line shape per reading — test + gate G4. (5) Bench prints one JSON
  line `{"piece":"inventory-r7",...}` with the R7 reading count and ms to build all ten panels — gate G5.
  (6) `npm ci --ignore-scripts && node --test "test/*.test.mjs"` and `python3 -m pytest -q` pass, no edit outside
  FILES — gates G6/G7. Remaining: G8 this README's measured numbers, G9 the commit scope.

## DECIDED

- DECIDED: `moves` is `[]` for every region in this piece — the plan section 2 move names live in the hub plan file
  (`src/feed/contract.js:2`), which is absent from this repo, and inventing plausible names would fabricate
  provenance against the contract's own rule ("never a guess", `contract.js:7`). This piece executes nothing either
  way; when engine publishes the list, it lands in the one `MOVES_BY_REGION` table (CONTRACT ASK 1). The R7 jobs in
  the snapshot are scheduled collectors, not moves, so they are not relabelled as moves.
- DECIDED: on the real snapshot the 12 R7 job readings are flagged `missing-source` — `sources.jobs` is
  `{name: "job table", at: ""}`, a name carrying no age. The panel never writes a read time the feed did not record.
- DECIDED: a machine's `value` is the string `"<state> cpu=<cpu_pct> ram_free_gb=<ram_free_gb>
  ram_total_gb=<ram_total_gb> disk_free_gb=<disk_free_gb> gpu_pct=<gpu_pct>"` built only from the record's raw
  fields (`null` where the snapshot carries none) — a Machine has no single `value` field as a Meter does, and its
  RAM/disk/CPU are the reading this region exists for. Heat is carried nowhere: no temperature field exists in the
  Machine shape (`contract.js:38-39`), so none is shown (CONTRACT ASK 2).
- DECIDED: `region` in the result is a fresh copy of the contract's `REGIONS` record `{id, key, name}` — one
  source for region names, the snapshot's own `regions` list being a copy of it.

## API

`world_lab/pieces/inventory-r7/inventory.mjs`:

- `panelData(snapshot, regionId)` -> `{region, readings, fires, moves}`:
  - `region` — `{id, key, name}` copied from the contract `REGIONS` (`src/feed/contract.js:13-24`). An id outside
    `REGION_IDS` throws `unknown region <id>`.
  - `readings` — one `{name, value, source, at}` per entity whose `region` equals `regionId`, in contract
    collection order (`units, jobs, meters, machines, quests`), snapshot order inside a collection. `name` is
    `"<collection>:<id>"`. `value` is the primary raw field: units `alive`, jobs `enabled`, meters `value`,
    quests `status`, machines the telemetry summary string above. `source`/`at` come from
    `snapshot.sources[collection]`; if that entry is absent or its `name`/`at` is not a non-empty string, `source`
    is `"missing-source"` and `at` is the entry's `at` when it is a string, else `""`.
  - `fires` — `firesFrom(snapshot)` filtered to `regionId`, unchanged objects and order.
  - `moves` — a fresh array copy of this region's move names from `MOVES_BY_REGION` (empty today; DECIDED above).
    Data only: the piece runs nothing.
  Pure: the snapshot is never mutated, and every call returns fresh objects.
- `renderText(panel)` -> one line per reading, `"<name> = <value> [<source> @ <at>]"`, joined by `\n` with no
  trailing newline; an empty panel renders `""`. `null` values render as `null`, booleans as `true`/`false`.

## Bench (measured 2026-12-16, run in world_lab/ with `node pieces/inventory-r7/bench.mjs`)

```
{"piece":"inventory-r7","region":"R7","readings":34,"readings_all_regions":497,"fires":4,"regions":10,"builds":1000,"ms":0.185,"ms_all_regions":0.185,"snapshot":{"units":77,"jobs":239,"meters":76,"machines":5,"quests":100}}
```

At the snapshot size (77 units, 239 jobs, 76 meters, 5 machines, 100 quests): one build of all ten regions'
panels averages 0.185 ms in the recorded run (`ms`, aliased as `ms_all_regions`; 0.18–0.48 ms across repeated
runs on this runner), i.e. the whole
497-reading inventory with its fires in well under a millisecond. `readings` is R7's count (34 = 0 units + 12 jobs
+ 14 meters + 5 machines + 3 quests) and `fires` is R7's fire count (4); the bench throws rather than print a
rate if the ten regions do not partition the snapshot or `renderText` does not emit one line per R7 reading.

## Tests

Every DONE WHEN rule has a test in `world_lab/test/inventory-r7.test.mjs`: the R7 cross-check against the snapshot
(counts per collection and the exact name set), source/at provenance per reading including the missing-source flag
on a synthetic source-less snapshot and the empty-`at` jobs entry, fires equality with the filtered reference rule,
moves as strings only, the render line shape, the unknown-region refusal, machine telemetry carried raw, and purity
(snapshot unmutated, fresh results per call).

## CONTRACT ASK

1. Publish the plan section 2 move names per region (the hub file `engine/current/plan/world-master-plan.md` named
   at `src/feed/contract.js:2` is not in this repo). With the list, `MOVES_BY_REGION` in `inventory.mjs` takes one
   row per region; until then every region's panel honestly shows no moves. Engine decides whether moves belong in
   the contract as data (`MOVES` beside `REGIONS`).
2. The snapshot carries no temperature/heat field on machines (`src/feed/contract.js:38-39`) and the jobs source
   records no read time (`sources.jobs.at` is `""` in `data/snapshot/world.json`). A `temp_c` field on Machine and a
   real `at` on the jobs source would let this panel show heat and age jobs; both are feed/contract changes for
   engine, never guesses here. Relatedly, the machines source in the cut is dated 2026-12-10 — the panel shows that
   age faithfully rather than refreshing it.
