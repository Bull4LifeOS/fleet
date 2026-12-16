# piece: inventory-r8 — the R8 THE BOARD AND THE PLAN inventory panel

The board region as a plain-text inventory: every reading of R8 in the snapshot
(units, jobs, meters, machines, quests) with its source and source time, the
region's fires, and the region's move names as data only — never executed.
`panelData` builds the panel, `renderText` prints one line per reading, so a
Suite port is a copy. No DOM, no renderer, no I/O, no mutation of the snapshot.

Fixed: `panelData` now reads an explicitly null/undefined collection in a partial snapshot as empty when deriving fires, instead of spreading the null over the empty-array default and crashing.

## STUDY note (FIRST-GO, five parts, written before the first production code line of this row)

Measured in this checkout on 2026-12-16: `tools/test_study_door.py` is absent
(`ls` -> No such file or directory), the same absence recorded by the sibling
fires piece (`world_lab/pieces/fires/README.md:7-11`). Per that precedent the
note ships inside this deliverable and the operative checks are the row CHECK,
the full `node --test` suite and `python3 -m pytest -q`; no claim is made that
the named door test passes.

- **ASKS:** Build the R8 inventory panel as its own piece: export
  `panelData(snapshot, regionId)` -> `{region, readings, fires, moves}` where
  readings are one `{name, value, source, at}` per unit/job/meter/machine/quest
  of the region in the snapshot (source/at copied from `snapshot.sources`),
  fires are `firesFrom(snapshot)` filtered to the region, and moves are the
  move names for the region as data only; export `renderText(panel)` -> one
  `"<name> = <value> [<source> @ <at>]"` line per reading. Tests for every rule
  in `world_lab/test/inventory-r8.test.mjs`, a bench printing one JSON line
  with the R8 reading count and the ms to build all ten regions' panels, and
  this README with measured numbers. No edit outside FILES
  (`world_lab/pieces/inventory-r8/`, `world_lab/test/inventory-r8.test.mjs`);
  a contract change goes below as CONTRACT ASK, never an edit to `src/feed/`.
- **BEST:** Reuse the contract, never rebuild it: regions/collections/fire rule
  come from `src/feed/contract.js` (`REGIONS:13-24`, `COLLECTIONS:30`,
  `firesFrom:102-119` — "a piece may show fires better, never find fewer").
  Conventions from the four sibling pieces: role-named ESM module, named
  exports only (`pieces/hud/format.js`, `pieces/fires/fires.mjs`), tests with
  `node:test` + `node:assert/strict` on the real snapshot at module top, bench
  printing one JSON line with `piece` first. Sources are keyed by collection,
  not region (`pieces/hud/README.md:94-100`), so readings take their source
  from the collection that fed the record. Nothing already provides
  `panelData`/`renderText` (repo-wide grep, 2026-12-16: zero hits in
  `world_lab/`); the piece starts fresh in its own folder.
- **DATA:** Measured from the real snapshot (`world_lab/data/snapshot/world.json`,
  cut 2026-12-15T19:34:26Z) on 2026-12-16: R8 = `{id:'R8', key:'board',
  name:'The board and the plan'}` (`contract.js:21`); per collection R8/
  total = units 0/77, jobs 96/239, meters 23/76, machines 0/5, quests 51/100
  (total 170 of 497). Sources: `units` agent table @2026-12-15T19:31:27Z,
  `meters` vitals @2026-12-15T18:43:52Z, `machines` machines feed
  @2026-12-10T22:09:52Z, `jobs` job table @'' (name present, no read time),
  `quests` board (open rows) @2026-12-15T19:34:26Z. R8 fires by the contract
  rule: 5, all meter fires (bridges, master_reds, workflow_yield, one_place,
  blocked_orphans — AMBER); 0 blocked R8 quests. Four R8 meters carry a null
  value (round, closed_lanes, repo_identity, card_share). The plan file itself
  (`world-master-plan.md`, referenced at `contract.js:2`) is NOT in this
  checkout — repo-wide search finds no section-2 move list, so no move name
  can be quoted from it here; see CONTRACT ASK.
- **PLAN:** TDD, one rule at a time, each test watched red first. (1)
  `panelData` validates `regionId` against the contract's `REGION_IDS`
  (RangeError otherwise, TypeError on a missing snapshot), then walks
  `COLLECTIONS` in contract order keeping snapshot order within a collection:
  one reading per record of the region, `name` = record id, `value` = the
  record's primary field (unit `alive`, job `enabled`, meter `value`,
  machine `state`, quest `status`), `source`/`at` copied from
  `snapshot.sources[collection]`; a collection with no usable source entry
  yields `source:'missing-source'`, `at` copied if present else null — never
  an invented source. (2) `fires` = `firesFrom` on a collection-normalised
  copy (missing collections read as empty, so a partial snapshot cannot crash
  the fire rule), filtered to the region. (3) `moves` is a copy of the frozen
  `MOVES_BY_REGION` table (R8 board-transition names, strings only; other
  regions `[]` in this piece — see CONTRACT ASK). (4) `renderText` joins one
  literal `"<name> = <value> [<source> @ <at>]"` line per reading with `\n`,
  no trailing newline. (5) Bench: guard the R8 count against the snapshot,
  time building all ten regions' panels, print one JSON line. (6) This README
  with measured numbers, then the commit.
- **DONE-10/10:** (1) every R8 entity listed, none from other regions — test +
  G1. (2) source/at from `snapshot.sources`, missing-source flag — tests + G2.
  (3) fires exactly `firesFrom` filtered, moves strings only — tests + G3.
  (4) renderText shape, one line per reading — tests + G4. (5) bench JSON line
  with readings + ms for all ten panels — G5. (6) full node suite + pytest
  green, no edit outside FILES — G6. (7) README API + measured numbers +
  CONTRACT ASK — G7. (8) this STUDY note before code — G8. (9) every exported
  function tested, snapshot never mutated — tests in G1–G4 file. (10) the
  commit lands only FILES paths.

## API

`world_lab/pieces/inventory-r8/panel.js`:

- `panelData(snapshot, regionId)` -> `{region, readings, fires, moves}`:
  - `region` — the region id string (the contract's own spelling:
    `Fire.region` and every record's `region` are id strings,
    `contract.js:33-49`). Unknown id throws `RangeError`; a missing/non-object
    snapshot throws `TypeError`.
  - `readings` — one `{name, value, source, at}` per unit/job/meter/machine/
    quest of the region, in contract collection order (units, jobs, meters,
    machines, quests) and snapshot order within a collection. `name` is the
    record id; `value` is its primary field: unit `alive`, job `enabled`,
    meter `value`, machine `state`, quest `status` (raw, never transformed;
    a null meter value stays null). `source`/`at` are copied from
    `snapshot.sources[collection]` (keys are collections, never regions).
    If a collection has no source entry with a non-empty name, `source` is
    `'missing-source'` (the flag) and `at` is the entry's `at` if one was
    recorded, else `null` — never an invented source or time. The real
    snapshot's jobs source is `{name:'job table', at:''}`: copied verbatim,
    so R8 job readings carry `at:''`.
  - `fires` — `firesFrom(snapshot)` filtered to `region`, exactly on a complete
    snapshot (machine fires keep the contract's hard-coded R7 region,
    `contract.js:112`); a partial snapshot's missing collections read as empty
    instead of throwing, as documented on `panelData`.
  - `moves` — a copy of `MOVES_BY_REGION[region]`, strings only, data only:
    nothing in this piece executes a move. Mutating the returned array does
    not affect later calls.
- `renderText(panel)` -> one line per reading, joined with `\n`, no trailing
  newline: `"<name> = <value> [<source> @ <at>]"` by literal substitution
  (null prints as `null`, an empty `at` prints empty). An empty panel renders
  `''`. A panel without a readings array throws `TypeError`.
- `MOVES_BY_REGION` — the frozen move-name table (`panel.js`): R8 lists the
  board-transition names `spawn_quest`, `claim_quest`, `release_quest`,
  `assign_quest`, `block_quest`, `unblock_quest`, `complete_quest`,
  `void_quest`, derived from the quest lifecycle `QUEST_STATUS` names
  (`contract.js:29`) plus the status-less board operations spawn/assign;
  every other region is `[]` in this
  piece. See CONTRACT ASK for the plan text this table waits on.

The piece never edits the contract or the snapshot; it adds nothing outside
`pieces/inventory-r8/` and its test file.

## Bench (measured 2026-12-16, run in world_lab/ with `node pieces/inventory-r8/bench.mjs`)

```
{"piece":"inventory-r8","readings":170,"regions":10,"reps":200,"ms":0.622}
```

At the snapshot size (the real world cut 2026-12-15: 77 units, 239 jobs, 76
meters, 5 machines, 100 quests): R8 carries 170 readings (0 units + 96 jobs +
23 meters + 0 machines + 51 quests, cross-checked in the bench against the
snapshot itself before any timing prints). Building all ten regions' panels
once — 497 readings plus ten filtered `firesFrom` passes — takes 0.622 ms
mean over 200 reps on this machine (node v22.23.5); further runs of the same
bench measured 0.335–0.676 ms, so expect a few tenths of a millisecond,
varying with load. `ms` is the
mean per all-ten build, `reps` the timed repetitions.

## Tests

Every rule of the brief has a test in `world_lab/test/inventory-r8.test.mjs`
(node --test): R8 counts cross-checked against the snapshot per collection
and none from other regions, source/at copied from `snapshot.sources`
(including the jobs source with an empty `at`), the missing-source flag on
synthetic snapshots, fires exactly `firesFrom` filtered to R8, moves strings
only and copy-isolated, renderText's one-line-per-reading shape with pinned
first/last real lines, unknown-region and bad-input refusals, and purity over
the input snapshot.

## CONTRACT ASK

1. **The plan's move names are not in this checkout.** `contract.js:2` cites
   `hub engine/current/plan/world-master-plan.md` (sections 1–5), and the
   brief asks for "the move names the plan section 2 lists for this region";
   measured 2026-12-16, that file and any section-2 move list are absent from
   this repository (repo-wide grep: only `contract.js:12` "plan section 2"
   naming the region list). `MOVES_BY_REGION.R8` therefore carries provisional
   board-transition names in the snapshot's snake_case id style, derived from
   `QUEST_STATUS` transitions, and this piece executes none of them. Engine:
   supply the exact per-region move names (ideally as a contract export, e.g.
   `MOVES_BY_REGION` in `src/feed/contract.js`) and the R8 row becomes a
   one-table replacement. Until then, other regions return `moves: []` rather
   than invented names.
2. **Sources are per-collection, not per-region** (same finding as
   `pieces/hud/README.md:94-100`): there is no `sources.R8`. Readings take the
   source of the collection that fed the record. If engine later names
   per-region sources, `panelData`'s source lookup is the one place to change.
3. **`firesFrom` hard-codes a machine fire's region to R7**
   (`contract.js:112`) instead of the machine's own `region` (sibling pieces
   inherit this; see `pieces/fires/README.md:98-99`). A machine recorded in
   R8 would still fire in R7 here. Unifying them is an engine change.
