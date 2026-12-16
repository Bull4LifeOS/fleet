# piece: inventory-r10 — the R10 HQ - ENGINE ITSELF inventory panel

Every reading of region R10 (HQ: engine itself) in the world snapshot, with its source and the time
that source was read, as plain data a Suite port can copy: no DOM, no renderer. R10 is the panel the
engine reads first — its own unit, its own jobs (the superleader loop, its measures, its memory lint)
and its own meters (memory use, memory health, retro age).

**Fixed (phone review, row t_261216081234767eb8):** a reading's `name` is now always a string — the
record id, or the visible `MISSING_NAME` flag, never `undefined` for a region-matching record with no id
and never a non-string name for a non-string id.

## STUDY note (FIRST-GO, five parts, written before the first code line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check; measured in this checkout on
2026-12-16: `ls tools/test_study_door.py` -> No such file or directory, the same absence the r9 piece
records (`pieces/inventory-r9/README.md:9-13`). Per that precedent the note ships inside the
deliverable (this file) and the operative checks are the row CHECK, the full `node --test` suite and
`python3 -m pytest -q`; no claim is made that the named door test passes.

- **ASKS:** Build the R10 inventory panel as its own piece in `world_lab/pieces/inventory-r10/`: export
  `panelData(snapshot, regionId)` returning `{region, readings, fires, moves}` — readings = one entry per
  unit/job/meter/machine/quest of the region present in the snapshot, each `{name, value, source, at}`
  with source/at from `snapshot.sources` (never invented); fires = `firesFrom(snapshot)` filtered to the
  region; moves = the move names the plan section 2 lists for this region, as data only (this piece
  executes nothing). Export `renderText(panel)` returning one `<name> = <value> [<source> @ <at>]` line
  per reading. Tests for every rule in `world_lab/test/inventory-r10.test.mjs`, a bench printing one JSON
  line, and this README. No edit outside the row's FILES; a contract change becomes a CONTRACT ASK below.
- **BEST:** Reuse the engine's contract, never re-derive it: region identity and `firesFrom` come from
  `src/feed/contract.js` (R10 at line 23 — `{id: 'R10', key: 'hq', name: 'HQ: engine itself'}` —
  `firesFrom` at line 102 — "a piece may show fires better, never find fewer"), imported the sibling way.
  Conventions from the nine landed sibling inventory pieces: role-named module (never `index.*`), ESM
  with explicit extensions, tests load the real snapshot at module top
  (`new URL('../data/snapshot/world.json', import.meta.url)`), bench prints one JSON line with `piece`
  first and guards against a shrunken count before printing a rate. The latest sibling (r9) is the
  template for structure; where siblings diverge (value semantics, region shape, missing-source) the
  DECIDED choices below follow the majority/last-landed precedent and are pinned by tests.
  DECIDED: value is the record's raw headline field (unit `alive`, job `enabled`, meter `value`,
  machine `state`, quest `status`) — the majority mapping (r1/r2/r3/r5/r6/r7/r8), untransformed, so a
  Suite port reads the same numbers the feed sent. DECIDED: `region` is the region object from the
  snapshot's own `regions` list (contract `REGIONS` fallback, `null` for an unknown id), as r9 landed.
  DECIDED: a source component that is absent or empty (including the real snapshot's jobs `at: ""`)
  is flagged `missing-source` in its own field, as r9 landed — never an invented name or time.
- **DATA:** Measured from the real snapshot (`world_lab/data/snapshot/world.json`, cut
  2026-12-15T19:34:26Z) on 2026-12-16: 497 region-bearing entities (77 units, 239 jobs, 76 meters,
  5 machines, 100 quests). R10 has exactly 7: 1 unit (`engine`, alive `working`), 3 jobs
  (`superleader` enabled, `sl_measures` enabled, `memory_lint_feed` disabled), 3 meters
  (`memory_use` 71 AMBER, `memory_health` 308 AMBER, `retro_age` 1.7 GREEN), 0 machines (all machines
  are R7), 0 quests. `snapshot.sources` carries `{name, at}` per collection (units `agent table` @
  2026-12-15T19:31:27Z, meters `vitals` @ 2026-12-15T18:43:52Z, machines `machines feed`, jobs
  `job table` with `at` empty, quests `board (open rows)`) — so the jobs readings carry a source name
  but no read time: the real-snapshot case of DONE-WHEN 2's missing-source flag. R10 fires in the cut:
  2 (the two AMBER meters). No R10 move names exist anywhere in this repo (measured by search: the
  plan, `engine/current/plan/world-master-plan.md`, is on the hub, not in this checkout, and the moves
  registry piece seeds no R10 move) — DECIDED: `moves` is `[]` here and the list is a CONTRACT ASK,
  never invented names.
- **PLAN:** TDD, one rule at a time, each test watched red first. (1) `panelData(snapshot, regionId = 'R10')`:
  region from the snapshot's own `regions` (falling back to the contract's `REGIONS`), readings in
  contract collection order (units, jobs, meters, machines, quests), snapshot order within a collection,
  filtered on `record.region === regionId`; `name` = record id; `value` = the record's own headline field
  (see BEST). (2) Source rule: `source`/`at` are `snapshot.sources[collection].name`/`.at`; a component
  that is missing or empty is flagged `missing-source` in its own field — never a made-up name or time.
  (3) `fires` = `firesFrom(snapshot)` filtered to the region; `moves` = strings only (empty until the
  contract carries plan section 2's list). (4) `renderText(panel)`: one line per reading,
  `<name> = <value> [<source> @ <at>]`, joined with `\n`. (5) bench: cross-check the R10 count against a
  direct filter of the snapshot and the ten-panel partition, then time building all ten regions' panels
  over repeated rounds. (6) This README with measured numbers, then the commit.
- **DONE-10/10:** (1) every R10 entity listed, none from other regions, counts cross-checked in the test —
  gate G1. (2) every reading carries source/at from `snapshot.sources`; no-source collections flagged
  `missing-source` (real jobs empty-`at` case + synthetic absent-entry case) — gate G2. (3) fires exactly
  `firesFrom` filtered to R10; moves strings only, nothing executed — gate G3. (4) `renderText` line shape
  — gate G4. (5) bench one JSON line with R10 readings + ms for all ten panels — gate G5. (6) full
  `node --test` suite and `python3 -m pytest -q` pass, no edit outside FILES — gates G6/G7/G10. Remaining
  gates: G8 this STUDY note, G9 this README's sections and measured numbers.

## API

`world_lab/pieces/inventory-r10/inventory-r10.mjs`:

- `panelData(snapshot, regionId = 'R10')` -> `{region, readings, fires, moves}`:
  - `region`: the region object `{id, key, name}` from the snapshot's own `regions` list (the contract's
    `REGIONS` is the fallback; `null` for an unknown id — never an invented region).
  - `readings`: one `{name, value, source, at}` per entity of the region, in contract collection order
    (units, jobs, meters, machines, quests) and snapshot order within a collection. `name` is the record
    id when that is a non-empty string; an id that is absent, null or not a non-empty string reads the
    `MISSING_NAME` flag, so a reading's name is always a string. `value` is the record's raw headline
    field, copied untransformed: a unit's `alive`, a job's
    `enabled` (boolean), a meter's numeric `value` (`null` stays `null`), a machine's `state`, a quest's
    `status`. (A record missing its headline field reads `null` for jobs/meters, `''` for
    units/machines/quests — the contract requires the field, so a valid snapshot never hits this.)
  - `source` / `at`: `snapshot.sources[collection].name` / `.at`, verbatim when present. A component
    that is absent or empty is flagged `missing-source` in its own field (on the real snapshot the jobs
    readings read `[job table @ missing-source]`: the jobs feed names no read time), so no reading ever
    carries an invented source or time.
  - `fires`: exactly `firesFrom(snapshot)` filtered to this region.
  - `moves`: the region's move names as strings only — data a later piece executes elsewhere; this piece
    executes nothing. Empty until the contract carries plan section 2's list (see CONTRACT ASK).
  - An unknown region id yields `{region: null, readings: [], fires: [], moves: []}`. The snapshot is
    never mutated.
- `renderText(panel)` -> one line per reading, `<name> = <value> [<source> @ <at>]`, joined with `\n`
  (no trailing newline; an empty panel renders as `''`). Plain text, no DOM, no renderer.
- `MISSING_SOURCE` (`'missing-source'`): the flag a reading carries in place of a source name or read
  time the snapshot does not have.
- `MISSING_NAME` (`'missing-name'`): the flag a reading carries in place of a record id the snapshot
  does not carry (absent, null, empty or not a string), so the documented `{name: string}` reading shape
  holds for every record the panel lists.

The piece never edits the engine's contract or snapshot; it adds nothing outside
`pieces/inventory-r10/` and its test file.

## Bench (measured 2026-12-16, run in world_lab/ with `node pieces/inventory-r10/bench.mjs`)

```
{"piece":"inventory-r10","region":"R10","readings":7,"counts":{"units":1,"jobs":3,"meters":3,"machines":0,"quests":0},"fires":2,"moves":0,"regions":10,"rounds":200,"ms_all_ten_regions":0.175,"ms_per_panel":0.017,"snapshot":{"units":77,"jobs":239,"meters":76,"machines":5,"quests":100}}
```

At the snapshot size (77 units, 239 jobs, 76 meters, 5 machines, 100 quests): building all ten regions'
panels takes roughly 0.2 ms per set (0.175–0.322 ms observed across three runs on this machine, 0.175 ms
recorded above), i.e. about 0.02 ms per panel — the panel is a filter and a copy per record, with no
per-record work beyond the source lookup the collection shares. The bench cross-checks the R10 count
against a direct filter of the snapshot and the ten panels against the snapshot's 497 entities before
printing, so the timing cannot describe a shrunken panel. `renderText(panelData(snapshot, 'R10'))` on
the real snapshot is exactly:

```
engine = working [agent table @ 2026-12-15T19:31:27Z]
superleader = true [job table @ missing-source]
sl_measures = true [job table @ missing-source]
memory_lint_feed = false [job table @ missing-source]
memory_use = 71 [vitals @ 2026-12-15T18:43:52Z]
memory_health = 308 [vitals @ 2026-12-15T18:43:52Z]
retro_age = 1.7 [vitals @ 2026-12-15T18:43:52Z]
```

The three jobs lines carry the `missing-source` time flag because the snapshot's jobs feed names no
read time (CONTRACT ASK 2 below); every other R10 reading carries its collection's real source and
time. R10's fires on the real snapshot are the two AMBER meters: `meter:memory_use` and
`meter:memory_health`.

## Tests

Every rule of the brief has a test in `world_lab/test/inventory-r10.test.mjs` (node --test, the repo's
convention): R10 counts cross-checked against the real snapshot with no foreign region, source/at carried
verbatim from `snapshot.sources`, the missing-source flag (real jobs case and synthetic absent/stripped
sources), fires exactly the filtered `firesFrom` set (real and synthetic, plus the machine-fire pin: a
non-ok R10 machine reads in R10 while its fire lands in the R7 panel per CONTRACT ASK 3), moves strings
only, the exact four-field reading shape, per-collection raw headline values (including a null-valued
meter reading `null`), `renderText`'s line shape and empty case, all-ten-regions behaviour with the R10
default, and purity over the input snapshot. Two tests pin the phone-review fix: a region-matching
record with an absent, null or empty id reads the `missing-name` flag (never `undefined`) and a
non-string id reads the same flag, while a real id passes through verbatim.

## CONTRACT ASK

1. **The R10 move names.** The brief takes `moves` from plan section 2, but the plan
   (`engine/current/plan/world-master-plan.md`, named at `src/feed/contract.js:2`) lives on the hub and no
   move list exists in this repo — measured by search on 2026-12-16 (the moves registry piece seeds moves
   for R1/R3/R4/R5/R6/R7/R8 only, none for R10). This piece therefore returns `moves: []` rather than
   inventing names. Engine: carry the per-region move lists in the contract (e.g. a `MOVES` map keyed by
   region id next to `REGIONS`), and this piece returns `MOVES[regionId] ?? []` unchanged.
2. **`snapshot.sources.jobs.at` is empty.** The jobs collection names its source (`job table`) but no
   read time, so every jobs reading in every region panel is flagged `@ missing-source`. If the cut can
   stamp the jobs read time, the flag clears itself; until then the panel shows the hole instead of
   hiding it.
3. **`firesFrom` hardcodes a machine fire's region to `R7`** (`src/feed/contract.js:112`) instead of the
   machine record's own `region` (already asked by `pieces/fires/README.md` and the r9 piece); an
   inventory panel trusted to list "every reading of the region" inherits that hardcode for machine
   fires. Unifying them is an engine change.
