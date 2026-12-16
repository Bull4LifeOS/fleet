# piece: inventory-r3 — the R3 THE SUITE AND THE SITE inventory panel

One panel per call: every entity of region R3 present in the snapshot (units, jobs,
meters, machines, quests), each reading carrying the source and read time of the
collection that fed it, that region's fires, and its move names as data only. Plain
text rendering, no DOM, so a Suite port is a copy.

## STUDY note (FIRST-GO, five parts, written before the first code line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check; measured in
this checkout on 2026-12-16: `find tools -name test_study_door.py` -> absent (the
`tools/` folder holds only `study_freshness_check.py`), the same absence the landed
fires piece records (`world_lab/pieces/fires/README.md:7-11`). Per that precedent the
note ships inside the deliverable (this file) and the operative checks are the row
CHECK, the full `node --test` suite and `python3 -m pytest -q`; no claim is made that
the named door test passes.

- **ASKS:** Build the R3 inventory panel as its own piece in
  `world_lab/pieces/inventory-r3/`: export `panelData(snapshot, regionId)` ->
  `{region, readings, fires, moves}` where readings are one entry per
  unit/job/meter/machine/quest of the region present in the snapshot, each
  `{name, value, source, at}` with source/at from `snapshot.sources` (never a number
  without its source; a collection with no source flags `missing-source`);
  `fires` = `firesFrom(snapshot)` filtered to this region; `moves` = the move names
  the plan section 2 lists for this region, as data only (this piece executes
  nothing). Export `renderText(panel)` -> one line per reading,
  `"<name> = <value> [<source> @ <at>]"`, plain text, no DOM. Tests for every rule in
  `world_lab/test/inventory-r3.test.mjs`, a bench printing one JSON line
  `{"piece": "inventory-r3", ...}` with this region's reading count and the ms to
  build all ten regions' panels, and this README. No edit outside the row's FILES
  (`world_lab/pieces/inventory-r3/`, `world_lab/test/inventory-r3.test.mjs`); a
  contract change becomes a CONTRACT ASK below, never an edit to `src/feed/`.
- **BEST:** Reuse, never rebuild. Regions, collections and the fire floor come from
  the engine's contract (`REGIONS`/`REGION_IDS`/`COLLECTIONS`/`firesFrom`,
  `world_lab/src/feed/contract.js:13-30,102-119`; "a piece may show fires better,
  never find fewer" at `contract.js:97-98`); region filtering follows the inline
  idiom of `world_lab/pieces/fires/fires.mjs` (`f.region === r.id`). Source handling
  follows `world_lab/pieces/hud/format.js` (`sourceOf`: sources keyed by collection,
  a missing entry flagged, never guessed) — strengthened here to the brief's literal
  `missing-source` flag. Conventions (role-named module `panel.mjs`, bench one JSON
  line with `piece` first, `node:test` + `node:assert/strict` tests, real snapshot at
  module top) copy the landed pieces and the sibling inventory pieces probed
  2026-12-16 (`pieces/inventory-r2`, `pieces/inventory-r4` on sibling branches).
  Searched 2026-12-16: no `inventory` piece exists on this branch and no `MOVES`
  token exists anywhere in the tree.
- **DATA:** Measured 2026-12-16 from the real snapshot
  (`world_lab/data/snapshot/world.json`, cut 2026-12-15T19:34:26Z; 77 units /
  239 jobs / 76 meters / 5 machines / 100 quests): R3 ("The Suite and the site",
  `contract.js:16`) has exactly 86 entities — 2 units (`site` lead/working,
  `site2` paid_seat/stopped), 79 jobs (first `burn_meter`, last `app_errors`),
  4 meters (`broadcast` null/AMBER, `guides_fresh` 433/GREEN, `dead_links` 0/GREEN,
  `release_share` null/GREEN), 0 machines (all five machines are R7), 1 quest
  (`t_261215155733e37dfb`, todo). No id repeats across collections within R3
  (measured). `snapshot.sources` names all five collections; `jobs` names
  "job table" with an empty `at` (kept faithfully, never filled in). R3 fires by
  the reference rule: exactly 2 (`meter:broadcast` AMBER, `unit:site2` stopped).
  Move names: the plan (`hub engine/current/plan/world-master-plan.md`, cited at
  `contract.js:2`) is NOT vendored in this clone and `REGIONS` carries only
  id/key/name, so no verbatim R3 list can be read here — DECIDED (see CONTRACT ASK
  1): ship a frozen data-only R3 list grounded in the operations the snapshot
  itself names for R3 (`site_land`, the `*_publish` jobs, `suite_mirror`,
  `suite_walk`) and put the verbatim-names confirmation to engine there.
- **PLAN:** TDD, one rule at a time, each test watched red first, in
  `world_lab/test/inventory-r3.test.mjs`. (1) `panelData(snapshot, regionId)` over
  the five contract collections in contract order: one reading per entity of the
  region, `name` = record id, `value` = the record's headline field copied as-is
  per collection (units `alive`, jobs `enabled`, meters `value`, machines `state`,
  quests `status` — `null` stays `null`, never computed), `source`/`at` verbatim
  from `snapshot.sources[collection]`; an absent or nameless source entry yields
  `source: 'missing-source', at: null`. (2) `region` = a copy of the region record
  `{id, key, name}` (snapshot's, else the contract's); unknown id -> `RangeError`.
  (3) `fires` = `firesFrom(snapshot)` filtered to the region, exactly; `moves` =
  the region's frozen data-only names copied per call (R3: the grounded list above;
  other regions: `[]` until their own piece/contract names them). (4) `renderText`
  joins one formatted line per reading. (5) bench: build all ten regions' panels
  repeatedly on the real snapshot, guard on the total reading count, print readings
  (R3) and ms per all-ten build. (6) this README's measured numbers, full suites,
  commit.
- **DONE-10/10:** (1) R3 panel lists exactly the 86 R3 entities and no others,
  counts cross-checked against the snapshot in the test — gate G1. (2) Every
  reading's source/at equals `snapshot.sources` for its collection; a synthetic
  no-source collection reads `missing-source`/`null`, never a made-up source;
  the jobs empty `at` kept faithful — gates G2/G3. (3) `fires` deep-equals
  `firesFrom(snapshot)` filtered to R3; `moves` are strings only, fresh per call,
  nothing executed, snapshot unmutated — gates G4/G5. (4) `renderText` emits one
  `"<name> = <value> [<source> @ <at>]"` line per reading, exact-line tests —
  gate G6. (5) `node pieces/inventory-r3/bench.mjs` prints one JSON line with R3
  readings and ms to build all ten panels — gate G7. (6) whole
  `node --test "test/*.test.mjs"` suite and `python3 -m pytest -q` pass with no
  edit outside FILES — gate G8. (7) this STUDY note (all five parts) in this
  README — gate G9. (8) README API/Bench/Tests/CONTRACT ASK with measured numbers
  — gate G9. (9) committed on the row branch, FILES only — gate G10.

## API

`world_lab/pieces/inventory-r3/panel.mjs`:

- `panelData(snapshot, regionId)` -> `{region, readings, fires, moves}`:
  - `region` — a copy of the region record `{id, key, name}` (from `snapshot.regions` when
    present, else the contract's `REGIONS`); R3 is
    `{id: 'R3', key: 'suite', name: 'The Suite and the site'}`. An unknown `regionId` throws
    `RangeError`; a missing/non-object snapshot throws `TypeError`.
  - `readings` — one entry per unit/job/meter/machine/quest of this region present in the
    snapshot, in contract collection order (`units, jobs, meters, machines, quests`), snapshot
    order within a collection. Each reading is exactly `{name, value, source, at}`: `name` is
    the record id (unique within its collection by the contract validator; no id repeats across
    collections within R3 in this snapshot), `value` is the record's headline field copied as-is
    (`alive` for units, `enabled` for jobs, `value` for meters, `state` for machines, `status`
    for quests — `null` stays `null`, never computed), and `source`/`at` are
    `snapshot.sources[collection].name` / `.at` verbatim. A collection whose source entry is
    absent or has no name yields `source: 'missing-source'`, `at: null` — flagged, never
    invented (an empty `at` with a named source, as the snapshot's jobs feed, is kept empty; a
    named entry with no `at` reads `at: null`, never the snapshot's own time). `MISSING_SOURCE`
    exports the flag string.
  - `fires` — `firesFrom(snapshot)` filtered to this region, exactly. For R3 on this snapshot:
    `meter:broadcast` (AMBER) and `unit:site2` (stopped).
  - `moves` — the region's move names as plain strings, data only; nothing is executed. R3 ships
    the frozen `REGION_MOVES.R3` list (`publish site`, `land site change`, `mirror suite`,
    `walk suite` — see CONTRACT ASK 1 for provenance); other regions return `[]` until their
    own piece/contract names theirs. A fresh array is returned per call.
- `renderText(panel)` -> one line per reading, `"<name> = <value> [<source> @ <at>]"`, joined
  with `\n` (no trailing newline; an empty panel renders `""`). Plain text, no DOM, no renderer.
  A panel without a readings array throws `TypeError`.
- `REGION_MOVES` — the frozen moves-by-region data the panels copy from; `MISSING_SOURCE` — the
  flag string.

The piece never edits the engine's contract or snapshot, never mutates the snapshot it reads,
and executes nothing.

## Bench (measured 2026-12-16, run in world_lab/ with `node pieces/inventory-r3/bench.mjs`)

```
{"piece":"inventory-r3","readings":86,"regions":10,"iterations":2000,"ms_all_regions":0.161,"readings_all_regions":497,"snapshot":{"units":77,"jobs":239,"meters":76,"machines":5,"quests":100}}
```

At the snapshot size (the real world cut 2026-12-15: 77 units, 239 jobs, 76 meters, 5 machines,
100 quests = 497 entities): the R3 panel carries 86 readings (2 units + 79 jobs + 4 meters +
0 machines + 1 quest), and building all ten regions' panels takes ~0.16 ms per all-region build
(2000 timed iterations; a repeat run measured 0.13 ms, so read the number as 0.13–0.16 ms). The
bench's guard refuses to print a rate unless the ten panels together inventory every entity
exactly once (497) and R3 carries exactly the snapshot's 86 R3 entities.

## Tests

Every rule above has a test in `world_lab/test/inventory-r3.test.mjs` (node --test, the repo's
convention): R3 counts cross-checked against the snapshot (86 = 2+79+4+0+1) and no entity from
another region, the counts cross-check for all ten regions, the region record copy, the
four-field reading shape with headline-value and source/at equality per collection, the named
R3 values (`site` working, `site2` stopped, `broadcast` null, `guides_fresh` 433, the quest
`todo`), the jobs feed's empty `at` kept faithful, `missing-source` flagging on synthetic
snapshots (absent entry, nameless entry, no sources at all, named entry without `at`), fires
exactly the filtered reference rule (`meter:broadcast`, `unit:site2`), moves strings-only,
frozen/fresh per call, and each R3 move name grounded in a real R3 job id (`site_land`,
`suite_mirror`, `suite_walk`, a `*_publish` job), a synthetic machine reading (`state`, since
R3 has no real machines), exact render lines and the line shape, unknown-region and bad-input
errors, purity over the input snapshot, a snapshot without a `regions` array, and an
empty-region panel.

## CONTRACT ASK

1. **Move names (plan section 2 not vendored in this clone).** The plan file
   (`hub engine/current/plan/world-master-plan.md`, cited at `src/feed/contract.js:2`) lives
   outside this repo, and `REGIONS` carries only `id`/`key`/`name`, so the verbatim R3 move
   names cannot be read here. `REGION_MOVES.R3` in `panel.mjs` ships the piece's best data-only
   list, each name grounded in an operation the snapshot itself lists for R3: `publish site`
   (the `strategies_publish` / `updates_publish` / `fleet_live_publish` / `build_files_publish`
   jobs), `land site change` (`site_land`), `mirror suite` (`suite_mirror`), `walk suite`
   (`suite_walk`). Engine: confirm or replace this one frozen array with plan section 2's
   verbatim names — panels copy it verbatim and execute nothing, so the swap is a one-line piece
   change per region, not a contract change. Regions other than R3 return `moves: []` until
   their own inventory piece lands its names.
2. **The jobs source names no read time.** `sources.jobs.at` is `""` in the cut
   (`world_lab/tools/snapshot.py:207`); the 79 R3 job readings therefore honestly read
   `[job table @ ]`. If the feed can name when the job table was read, every panel inherits it
   for free.
3. **`firesFrom` forces machine fires to R7** (`src/feed/contract.js:112`) instead of the machine
   record's own `region`. This piece inherits the reference rule exactly (DONE-WHEN 3), so no
   machine fire can appear in an R3 panel's fires (R3 has no machines in this snapshot in any
   case); unifying them is an engine change.
