# piece: inventory-r4 — the R4 THE FREE FLEET SEATS inventory panel

One panel per call: every entity of region R4 present in the snapshot (units, jobs,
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

- **ASKS:** Build the R4 inventory panel as its own piece in
  `world_lab/pieces/inventory-r4/`, exporting `panelData(snapshot, regionId)` ->
  `{region, readings, fires, moves}` and `renderText(panel)` -> one
  `"<name> = <value> [<source> @ <at>]"` line per reading. Readings: exactly one per
  unit/job/meter/machine/quest of the region in the snapshot, each
  `{name, value, source, at}` with source/at from `snapshot.sources` (never invented);
  a collection with no source yields readings flagged `missing-source`. Fires:
  `firesFrom(snapshot)` filtered to the region, exactly. Moves: the region's move
  names as strings only, executing nothing. Tests for every rule in
  `world_lab/test/inventory-r4.test.mjs`, a bench printing one JSON line
  `{"piece": "inventory-r4", ...}` with this region's reading count and the ms to
  build all ten regions' panels, and this README. No edit outside the row's FILES;
  a contract change becomes a CONTRACT ASK below, never an edit to `src/feed/`.
- **BEST:** Reuse, never rebuild. The fire floor is the engine's own `firesFrom`
  (`world_lab/src/feed/contract.js:102-119`, and "never find fewer" at
  `contract.js:97-98`); region filtering follows the inline idiom of
  `world_lab/pieces/fires/fires.mjs:174-178` (`f.region === r.id`, every region
  present even at zero). Source handling follows
  `world_lab/pieces/hud/format.js:83-103` (`sourceOf`: a missing entry yields
  `unknown`, never an invented source) — strengthened here to the brief's literal
  `missing-source` flag. Bench idiom follows `world_lab/pieces/hud/bench.mjs:1-20`
  (one JSON line, `piece` first, snapshot via `new URL(...)`, `performance.now()`).
  Module naming follows the sibling pieces (role-named, no index barrel):
  `panel.mjs`. Searched 2026-12-16: no `inventory` piece exists anywhere in
  `world_lab/` (grep, zero hits) and no sibling branch carries one, so the folder
  starts fresh on the conventions above.
- **DATA:** Measured 2026-12-16 from the real snapshot
  (`world_lab/data/snapshot/world.json`, cut 2026-12-15T19:34:26Z; node v22.23.5,
  npm 10.9.9): every entity carries a direct `region` field (`contract.js:74`
  validates it against R1..R10). R4 counts cross-checked two ways (a snapshot
  walk and a `"region": "R4"` count, both 47): units 20, jobs 13, meters 11,
  machines 0, quests 3. Sources by collection (`world.json:4-25`): units
  `agent table` @ 2026-12-15T19:31:27Z, meters `vitals` @ 2026-12-15T18:43:52Z,
  machines `machines feed` @ 2026-12-10T22:09:52Z, jobs `job table` @ `` (empty
  read time — carried verbatim, never replaced by the snapshot time), quests
  `board (open rows)` @ 2026-12-15T19:34:26Z. R4 fires by the reference rule: 8
  (meters `strength_gap` RED, `free_power` RED, `seat_effort`/`roster`/
  `expert_skills` AMBER; stopped units `engine_standin`, `free_engine`, `mira`;
  0 blocked quests; machine fires are forced to R7 at `contract.js:112`, so R4
  has none). Ids are not unique across collections (`strength_gap` is both an
  R4 job and an R4 meter), so a reading's name carries its collection.
  Move names: the plan (`hub engine/current/plan/world-master-plan.md`,
  plan section 2) is NOT vendored in this clone — measured 2026-12-16, the only
  in-repo pointers are `contract.js:2` and `tools/snapshot.py:53`, and no file
  lists move names. DECIDED: hardcode no guess into a claim — ship the R4 move
  names as a frozen data-only array in this piece (grounded in the R4 jobs the
  snapshot itself lists, e.g. `fleet_queue_reseat`, `seat_stop`) and put the
  verbatim-names confirmation to engine as a CONTRACT ASK below.
- **PLAN:** TDD, one rule at a time, each test watched red first, in
  `world_lab/test/inventory-r4.test.mjs`. (1) `panelData(snap, 'R4')` lists
  exactly the snapshot's R4 entities (counts cross-checked in the test against
  the snapshot itself) and no other region's; readings carry exactly
  `{name, value, source, at}`, name = `<collection>/<id>`, source/at copied from
  `snapshot.sources[collection]`. (2) A collection whose source entry is absent
  or nameless yields `source: 'missing-source', at: null`; the real snapshot's
  jobs reading keeps `job table` @ `` verbatim. (3) Fires deep-equal
  `firesFrom(snap)` filtered to the region; moves are frozen strings, copied per
  call, and the call executes nothing (input snapshot byte-identical after).
  (4) `renderText` emits one `"<name> = <value> [<source> @ <at>]"` line per
  reading, empty panel -> empty string. (5) Bench builds all ten regions'
  panels repeatedly and prints readings (R4) and ms. (6) This README's Bench
  numbers from the measured run, gates checked, commit.
- **DONE-10/10:** (1) every R4 entity listed, none from other regions — gate G1.
  (2) every reading's source/at from `snapshot.sources`, missing-source flagged,
  never invented — gates G2/G3. (3) fires exactly the region's `firesFrom`
  entries, moves strings-only — gates G4/G5. (4) `renderText` line shape and
  count — gate G6. (5) bench JSON line with R4 readings and all-ten-regions ms —
  gate G7. (6) whole `node --test "test/*.test.mjs"` suite and
  `python3 -m pytest -q` pass, no edit outside FILES — gates G8/G9. (7) this
  STUDY note (all five parts) in this README — gate G10. (8) README API/Bench/
  Tests/CONTRACT ASK sections — gate G11. (9) committed on the row branch —
  gate G12. (10) `panelData` never mutates its snapshot — gate G13.

### Fix study (row t_2612160713043ce4b6, before first code edit)

- **ASKS:** Fix only the phone-review defect: `valueOf` for `units` collapses a
  present `false` or `0` model to `-` because that one field uses
  `rec.model || '-'` while its neighbours use `dash()`. Reproduce with a RED
  node test in `world_lab/test/inventory-r4.test.mjs`, fix that line, keep
  every other piece, `src/feed/`, `data/` and test exactly as they are.
- **BEST:** Reuse the in-scope `dash` (`panel.mjs:61`: only `null`/`undefined`/`''`
  become `-`) — it matches the doc comment at `panel.mjs:55-58` ("the boolean
  false of a real field stays 'false'") and the existing preservation of
  `full_power false`, `enabled false` and `gpu 0` in the tests. A nullish
  `?? '-'` would wrongly let `''` print as a blank hole.
- **DATA:** `valueOf` is private, reached only via `panelData` (`panel.mjs:102`);
  tests use `mini()`/`unit(..., {model:false|0})`/`readingOf(...).value`.
  Valid snapshot models are non-empty strings, so the fix is behaviour-identical
  on valid data and only preserves present falsy values off-contract, which
  `panelData` (no validation) can still be handed. The same `|| '-'` idiom
  survives for `owner`/`state`/`title` — DECIDED: leave them, the brief fixes
  this defect and nothing else.
- **PLAN:** Add one RED test (false/0 models print verbatim; null/''/undefined
  controls still print `-`), watch it fail on the old line, change only
  `rec.model || '-'` to `dash(rec.model)`, watch it pass, then run the piece
  test, the full `node --test "test/*.test.mjs"` suite and `python3 -m pytest -q`.
- **DONE-10/10:** New test fails on the old line and passes on the fix; piece
  and full world_lab suites plus pytest stay green; this README says in one
  line what was fixed (below); no file outside `pieces/inventory-r4/` and
  its test file changes.

Fixed: a present `false` or `0` units model now prints verbatim via `dash(rec.model)` instead of collapsing to `-`.

## API

`world_lab/pieces/inventory-r4/panel.mjs`:

- `panelData(snapshot, regionId)` -> `{region, readings, fires, moves}`:
  - `region` — a copy of the region record `{id, key, name}` (from
    `snapshot.regions` when present, else the contract's `REGIONS`); an unknown
    `regionId` throws `RangeError` rather than fabricating a region.
  - `readings` — one `{name, value, source, at}` per entity of this region in
    snapshot order (units, jobs, meters, machines, quests). `name` is
    `<collection>/<id>` (ids repeat across collections, e.g. the R4 job and
    meter both called `strength_gap`). `value` is a one-line summary built only
    from the record's own fields: a unit reads
    `<alive> | <kind> | <model> | rating <n|-> | full_power <bool|->`, a job
    `enabled <bool> | every_s <n|-> | owner <owner>`, a meter `<value|-> <level>`,
    a machine `<state> | cpu <n|-> | ram_free <n|-> | disk_free <n|-> | gpu <n|->`,
    a quest `<status> | <title>`. `source`/`at` are copied verbatim from
    `snapshot.sources[collection]`; when that entry is absent or has no name,
    the reading is flagged `source: 'missing-source', at: null` — never an
    invented source or time.
  - `fires` — `firesFrom(snapshot)` filtered to `regionId`, exactly.
  - `moves` — the region's move names as a fresh array of strings (see
    CONTRACT ASK 1 on their provenance). Nothing is executed.
- `renderText(panel)` -> one `"<name> = <value> [<source> @ <at>]"` line per
  reading joined by `\n` (no trailing newline; an empty panel yields `""`).
  A line break carried inside a field folds to a space when rendering, so the
  one-line-per-reading shape holds for any snapshot. Plain text, no DOM.
- `REGION_MOVES` — the frozen moves-by-region data the panels copy from.

The piece never edits the engine's contract or snapshot; it adds nothing outside
`pieces/inventory-r4/` and its test file, and never mutates the snapshot it reads.

## Bench (measured 2026-12-16, run in world_lab/ with `node pieces/inventory-r4/bench.mjs`)

```
{"piece":"inventory-r4","region":"R4","readings":47,"regions":10,"reps":200,"ms":54,"ms_per_ten_panels":0.27}
```

Three further runs the same day read `ms_per_ten_panels` 0.72, 0.37 and 0.56 on
this shared runner, so quote the panel build as roughly half a millisecond for
all ten regions at the real snapshot size (77 units, 239 jobs, 76 meters,
5 machines, 100 quests). `readings` is the R4 count (47 = 20 units + 13 jobs +
11 meters + 0 machines + 3 quests); `ms` is the timed loop of 200 ten-panel
builds after a warmup round, guarded so a shrunk panel refuses to print a rate.

## Tests

Every rule of the brief has a test in `world_lab/test/inventory-r4.test.mjs`
(node --test, the repo's convention): R4 counts cross-checked entity-by-entity
against the snapshot, none from other regions, the four-field reading shape,
source/at verbatim per collection (including the jobs source's empty read time),
the `missing-source` flag on a source-less copy, fires exactly equal to the
filtered reference rule, moves strings-only and copied per call, the
`renderText` line shape and count (including folding a line break carried in a
value), the unknown-region `RangeError`, values of null or empty fields
printing `-`, a present `false`/`0` model printing verbatim (fix row
t_2612160713043ce4b6), a whitespace-only source name counting as no source,
and purity over the input snapshot.

## CONTRACT ASK

1. **Move names (plan section 2 not vendored in this clone).** The plan file
   (`hub engine/current/plan/world-master-plan.md`) lives outside this repo, so
   the verbatim move names for R4 cannot be read here. `REGION_MOVES.R4` in
   `panel.mjs` ships the piece's best data-only list, grounded in the R4
   operations the snapshot itself names (the `fleet_queue_reseat` and
   `seat_stop` jobs, the raised-setting-at-next-start reading `seat_effort`):
   `claim row for seat`, `free seat`, `restart seat`, `reseat fleet queue`,
   `set seat model`, `set seat effort`. Engine: confirm or replace this one
   frozen array with the plan's verbatim names — panels copy it verbatim and
   execute nothing, so the swap is a one-line piece change, not a contract
   change. Regions other than R4 return `moves: []` until their own inventory
   piece lands its names.
2. **The jobs source names no read time.** `sources.jobs.at` is `""` in the cut
   (`world_lab/tools/snapshot.py:207`); job readings therefore honestly read
   `[job table @ ]`. If the feed can name when the job table was read, every
   panel inherits it for free.
3. **`firesFrom` forces machine fires to R7** (`src/feed/contract.js:112`)
   instead of the machine record's own `region`. This piece inherits the
   reference rule exactly (DONE-WHEN 3), so no machine reading can ever appear
   in an R4 panel's fires; unifying is an engine change.
