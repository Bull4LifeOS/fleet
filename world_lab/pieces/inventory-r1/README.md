# piece: inventory-r1 — the R1 ENGINE AND HUNTS inventory panel

The inventory panel for one region of the world: every entity of the region present in a snapshot as one
reading with its source and the time that source was read, the region's fires, and the region's move names as
data only. Built for R1 (`Engine and hunts`, the engine lane) but generic over the region id, so the bench
builds all ten regions' panels with the same function and the Suite port is a copy. Plain text render, no DOM,
no renderer, nothing executed.

## STUDY note (FIRST-GO, five parts, written before the first code line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check; measured in this checkout on
2026-12-16: `ls tools/test_study_door.py` -> No such file or directory, the same absence the sibling fires
piece records (`world_lab/pieces/fires/README.md:7-11`). Per that precedent the note ships inside the
deliverable (this file) and the operative checks are the row CHECK, the full `node --test` suite and
`python3 -m pytest -q`; no claim is made that the named door test passes.

- **ASKS:** Build the R1 inventory panel as its own piece in `world_lab/pieces/inventory-r1/`: export
  `panelData(snapshot, regionId)` returning `{region, readings, fires, moves}` — readings one per
  unit/job/meter/machine/quest of the region, each `{name, value, source, at}` with source/at from
  `snapshot.sources`; fires `firesFrom(snapshot)` filtered to the region; moves the region's move names as
  data only. Export `renderText(panel)` returning one `<name> = <value> [<source> @ <at>]` line per reading.
  Tests for every rule in `world_lab/test/inventory-r1.test.mjs`, a bench printing one JSON line, and this
  README. No edit outside the row's FILES; a contract change becomes a CONTRACT ASK below, never an edit to
  `src/feed/` or `data/`.
- **BEST:** Reuse the engine's own shapes, never rebuild them: the region list and the five collections are
  `REGIONS`/`COLLECTIONS` (`world_lab/src/feed/contract.js:13-30`), a source is `{name, at}` keyed by
  collection (`contract.js:42-44`), and the fire floor is `firesFrom` (`contract.js:102-119`, "a piece may
  show fires better, never find fewer" at `:97-98`). Conventions come from the sibling pieces probed
  2026-12-16: role-named module with ESM named exports (`pieces/hud/format.js`), bench prints exactly one
  JSON line with `piece` first (`pieces/hud/bench.mjs:19-20`, `pieces/fires/bench.mjs:54`), tests load the
  real snapshot at module top with `node:test` + `node:assert/strict` (`test/hud.test.mjs:1-6`,
  `test/fires.test.mjs:3-9`). The hud piece's missing-source precedent (`format.js:83,96-103`: an unnamed
  source yields an explicit unknown sentinel, never an invented one) is followed here with this row's own
  flag word, `missing-source`.
- **DATA:** Measured from the real snapshot (`world_lab/data/snapshot/world.json`, cut
  2026-12-15T19:34:26Z, 77 units + 239 jobs + 76 meters + 5 machines + 100 quests = 497 entities) on
  2026-12-16: R1 holds 0 units, 19 jobs, 16 meters, 0 machines, 38 quests = 73 readings, every record
  carrying an explicit `region` field. Sources are per collection: units `agent table`
  @2026-12-15T19:31:27Z, meters `vitals` @2026-12-15T18:43:52Z, machines `machines feed`
  @2026-12-10T22:09:52Z, jobs `job table` @"" (named, but no read time), quests `board (open rows)`
  @2026-12-15T19:34:26Z. R1 fires by the reference rule are exactly 2 of the snapshot's 24: meter
  `card_parity` RED and meter `hlev_swap` AMBER; no R1 unit is stopped and no R1 quest is blocked. The
  per-region move names of the world plan's section 2 are nowhere in this repo (probed 2026-12-16: the only
  pointer is `contract.js:2` to a hub plan file outside the repo; no moves export exists in `contract.js`),
  so R1's move names are defined once as data in this piece and flagged under CONTRACT ASK. Environment
  measured 2026-12-16: node v22.23.5, npm 10.9.9, python3 3.14.4.
- **PLAN:** Test-driven, one rule at a time, each watched red first. (1) `panelData(snapshot, regionId)`
  validates the id against the contract's `REGIONS` (unknown id throws `RangeError`), then walks the five
  contract collections in order, keeping records whose own `region` field equals the id: `name` is the
  record `id`, `value` is the record's headline field per collection (unit `alive`, job `enabled`, meter
  `value`, machine `state`, quest `status`, missing field reads as null), `source`/`at` come from
  `snapshot.sources[collection]` (`{name, at}`), and a collection with no named source yields
  `source: 'missing-source'`, `at: null`. `fires` is `firesFrom` on a collection-normalized snapshot,
  filtered to `fire.region === regionId`. `moves` is a frozen R1 string list returned as a copy, empty for
  regions this piece does not name. (2) `renderText(panel)` joins one `<name> = <value> [<source> @ <at>]`
  line per reading with newlines, no trailing newline, a null/absent `at` printing empty and a null value
  printing `null` (never 0, never invented). (3) Bench: guard the R1 count against an independent count
  from the snapshot, then time building all ten regions' panels over repeated reps and print one JSON line.
  (4) This README with measured numbers, gates in `GATES.md`, then the commit.
- **DONE-10/10:** (1) R1 counts cross-checked against the snapshot in the test — gate G1. (2) Every reading
  carries its collection source (real snapshot) and a missing collection source is flagged, never invented
  (synthetic) — gates G2/G3. (3) Fires are exactly the region's `firesFrom` fires and moves are strings
  only — gates G4/G5. (4) `renderText` shape, one line per reading — gate G6. (5) Bench one JSON line with
  R1 readings and ms for all ten regions — gate G7. (6) Full node suite and pytest green, no edit outside
  the row's files, STUDY note and README sections present, committed under the row id — gates G8-G12.

## API

`world_lab/pieces/inventory-r1/panel.js` (ESM named exports, no I/O, no DOM, snapshot never mutated):

- `panelData(snapshot, regionId)` -> `{region, readings, fires, moves}`:
  - `region` is the region id string passed in (`fire.region` and record `region` are ids in the
    contract, so the panel speaks id here too). An id outside the contract's `REGIONS` (or a non-string)
    throws `RangeError`.
  - `readings` is one entry per unit/job/meter/machine/quest whose own `region` field equals the id, in
    contract collection order, each exactly `{name, value, source, at}`: `name` is the record `id`;
    `value` is the record's headline field per collection — unit `alive`, job `enabled`, meter `value`,
    machine `state`, quest `status` (a missing field reads as null, a null meter value stays null).
    For R1 that is the 19 engine jobs as `enabled` (burning/idle), the 16 meters as their values, and
    the 38 quests as their statuses: 73 readings, 0 units and 0 machines being R1 in this snapshot.
  - `source`/`at` come from `snapshot.sources[collection]` (`{name, at}`): meters `vitals`, jobs
    `job table`, quests `board (open rows)`, units `agent table`, machines `machines feed`. A
    collection with no named source (no entry, or a blank name) yields `source: 'missing-source'`,
    `at: null` — flagged, never invented. A named source keeps its `at` byte for byte, so the jobs feed
    (named, no read time in the snapshot) carries `at: ""`, and a non-string `at` on a named source reads
    as null. Missing collections read as empty and non-object entries are skipped.
  - `fires` is `firesFrom(snapshot)` filtered to `fire.region === regionId` — for R1 exactly the two
    meter fires `card_parity` (RED) and `hlev_swap` (AMBER). The contract hardcodes every machine fire
    to R7 (`contract.js:112`), so a machine fire from a record of any other region would appear in R7's
    panel, not its own; R1 has no machines in this snapshot and this piece inherits the rule as written.
  - `moves` is a copy of the region's move names as strings only, nothing executed. This piece names
    only R1's, exported frozen as `R1_MOVES` (`start_hunt`, `pause_hunt`, `resume_hunt`, `stop_hunt`);
    every other region returns `[]` until the contract names its moves (CONTRACT ASK 1 below).
- `renderText(panel)` -> one `<name> = <value> [<source> @ <at>]` line per reading, joined with `\n`,
  no trailing newline, `''` for an empty panel. A null value prints `null`; a null/absent `at` prints
  empty after the `@`. Example lines from the real snapshot:
  `live_loop_feed = false [job table @ ]`,
  `card_parity = 64 [vitals @ 2026-12-15T18:43:52Z]`,
  `confirm_twin_share = null [vitals @ 2026-12-15T18:43:52Z]`,
  `t_261215173525c2b784 = todo [board (open rows) @ 2026-12-15T19:34:26Z]`.

## Bench

`node pieces/inventory-r1/bench.mjs` (from `world_lab/`) re-derives the R1 count and the all-region total
from the snapshot's own region fields, refuses to print on a mismatch, then builds all ten regions'
panels 200 times and prints one JSON line. Measured 2026-12-16 on this runner (node v22.23.5), three
runs:

```
{"piece":"inventory-r1","region":"R1","readings":73,"fires":2,"regions":10,"reps":200,"ms_build_all_ten_regions":0.361,"readings_all_regions":497}
{"piece":"inventory-r1","region":"R1","readings":73,"fires":2,"regions":10,"reps":200,"ms_build_all_ten_regions":0.343,"readings_all_regions":497}
{"piece":"inventory-r1","region":"R1","readings":73,"fires":2,"regions":10,"reps":200,"ms_build_all_ten_regions":0.514,"readings_all_regions":497}
```

At the snapshot size (497 entities), building all ten regions' panels — one `panelData` per region, each
walking all five collections and deriving its fires — costs roughly 0.34-0.51 ms per build-all-ten
(mean over 200 reps); R1's own panel holds 73 readings and 2 fires. Re-run it for your own numbers;
expect ms to vary with load.

## Tests

`world_lab/test/inventory-r1.test.mjs` (node --test, real snapshot at module top, 11 tests): R1 counts and
names cross-checked against an independent count over the snapshot's region fields, source/at and the
headline value of every R1 reading, the missing-source flag on synthetic snapshots (missing entry, blank
name, no sources object), fires exactly `firesFrom` filtered, moves hand-pinned string literals,
strings-only and copy-isolated with no executor exported, `renderText` one line per reading with
hand-written exact lines, unknown region `RangeError`, all ten regions partitioning the 497 entities,
missing collections as an empty panel, malformed entries and source edges staying total, and snapshot
purity.

## CONTRACT ASK

1. Move names: the world plan's section 2 names per region are not in this repo (see the STUDY note), so
   R1's moves are this piece's provisional data (`R1_MOVES`). Engine: publish the section-2 move names in
   the contract (e.g. one frozen map by region id) and this piece swaps its constant for the contract's.
2. The jobs source names no read time (`at: ""` in the snapshot): readings faithfully carry that empty
   `at`. If engine wants an empty/absent read time flagged like a missing source, the flag rule belongs in
   the contract's source shape; this piece flags only a collection with no named source.
3. A reading carries only `{name, value, source, at}` by design, so which headline field counts as an
   entity's value is this piece's documented choice per collection (see API). If the Suite port wants the
   second field (a job's cadence, a unit's score), the contract should name a per-collection value field
   and this piece reads it instead.
