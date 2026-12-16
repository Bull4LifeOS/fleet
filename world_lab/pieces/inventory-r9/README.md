# piece: inventory-r9 — the R9 MODELS AND KEYS inventory panel

Every reading of region R9 (Models and keys (names only)) in the world snapshot, with its source and
the time that source was read, as plain data a Suite port can copy: no DOM, no renderer, and no key
value ever (model names only, as the region's own name in `src/feed/contract.js` says).

## STUDY note (FIRST-GO, five parts, written before the first code line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check; measured in this checkout on
2026-12-16: `ls tools/test_study_door.py` -> No such file or directory, the same absence the fires piece
records (`pieces/fires/README.md:7-11`). Per that precedent the note ships inside the deliverable (this
file) and the operative checks are the row CHECK, the full `node --test` suite and `python3 -m pytest -q`;
no claim is made that the named door test passes.

- **ASKS:** Build the R9 inventory panel as its own piece in `world_lab/pieces/inventory-r9/`: export
  `panelData(snapshot, regionId)` returning `{region, readings, fires, moves}` — readings = one entry per
  unit/job/meter/machine/quest of the region present in the snapshot, each `{name, value, source, at}`
  with source/at from `snapshot.sources` (never invented); fires = `firesFrom(snapshot)` filtered to the
  region; moves = the move names the plan section 2 lists for this region, as data only (this piece
  executes nothing). Export `renderText(panel)` returning one `<name> = <value> [<source> @ <at>]` line
  per reading. Tests for every rule in `world_lab/test/inventory-r9.test.mjs`, a bench printing one JSON
  line, and this README. No edit outside the row's FILES; a contract change becomes a CONTRACT ASK below.
- **BEST:** Reuse the engine's contract, never re-derive it: region identity and `firesFrom` come from
  `src/feed/contract.js` (R9 at line 22, `firesFrom` at line 102 — "a piece may show fires better, never
  find fewer"), imported the sibling way (`pieces/fires/fires.mjs:14`). Conventions from the four sibling
  pieces: role-named module (never `index.*`), ESM with explicit extensions, tests load the real snapshot
  at module top (`new URL('../data/snapshot/world.json', import.meta.url)`), bench prints one JSON line
  with `piece` first and guards against a shrunken count before printing a rate. No inventory piece
  exists yet in this checkout (measured: `pieces/` holds only feed, fires, hud, replay), so the folder
  starts fresh but the conventions above are the contract.
- **DATA:** Measured from the real snapshot (`world_lab/data/snapshot/world.json`, cut
  2026-12-15T19:34:26Z) on 2026-12-16: 497 region-bearing entities (77 units, 239 jobs, 76 meters,
  5 machines, 100 quests). R9 has exactly 8: 0 units, 5 jobs (`rate_count`, `strategies_weekly`,
  `provider_balance`, `seat_model_sync`, `vault_curate`), 1 meter (`model_rows`, value 0, GREEN),
  0 machines, 2 quests. `snapshot.sources` carries `{name, at}` per collection (units `agent table`,
  meters `vitals`, machines `machines feed`, jobs `job table`, quests `board (open rows)`) — and jobs'
  `at` is empty, so a jobs reading has a source name but no read time: that is the real-snapshot case of
  DONE-WHEN 2's missing-source flag. R9 fires in the cut: 0 (its only meter is GREEN, its quests are not
  blocked). No R9 move names exist anywhere in this repo (measured by search: the plan,
  `engine/current/plan/world-master-plan.md`, is on the hub, not in this checkout; only the hard-line
  refusals are named, `world_lab/README.md:7-8`) — so `moves` is `[]` here and the list is a CONTRACT ASK,
  never invented names.
- **PLAN:** TDD, one rule at a time, each test watched red first. (1) `panelData(snapshot, regionId = 'R9')`:
  region from the snapshot's own `regions` (falling back to the contract's `REGIONS`), readings in
  contract collection order (units, jobs, meters, machines, quests), snapshot order within a collection,
  filtered on `record.region === regionId`; `name` = record id; `value` = the record's own headline field
  (unit: model name; job: `enabled`/`disabled`; meter: its numeric value; machine: state; quest: status).
  (2) Source rule: `source`/`at` are `snapshot.sources[collection].name`/`.at`; a component that is
  missing or empty is flagged `missing-source` in its own field — never a made-up name or time.
  (3) `fires` = `firesFrom(snapshot)` filtered to the region; `moves` = strings only (empty until the
  contract carries plan section 2's list). (4) `renderText(panel)`: one line per reading,
  `<name> = <value> [<source> @ <at>]`, joined with `\n`. (5) bench: cross-check the R9 count against a
  direct filter of the snapshot, then time building all ten regions' panels over repeated rounds.
  (6) This README with measured numbers, then the commit.
- **DONE-10/10:** (1) every R9 entity listed, none from other regions, counts cross-checked in the test —
  gate G1. (2) every reading carries source/at from `snapshot.sources`; no-source collections flagged
  `missing-source` (real jobs empty-`at` case + synthetic absent-entry case) — gate G2. (3) fires exactly
  `firesFrom` filtered to R9; moves strings only, nothing executed — gate G3. (4) `renderText` line shape
  — gate G4. (5) bench one JSON line with R9 readings + ms for all ten panels — gate G5. (6) full
  `node --test` suite and `python3 -m pytest -q` pass, no edit outside FILES — gates G6/G7/G10. Remaining
  gates: G8 this STUDY note, G9 this README's sections and measured numbers.

## API

`world_lab/pieces/inventory-r9/inventory-r9.mjs`:

- `panelData(snapshot, regionId = 'R9')` -> `{region, readings, fires, moves}`:
  - `region`: the region object `{id, key, name}` from the snapshot's own `regions` list (the contract's
    `REGIONS` is the fallback; `null` for an unknown id — never an invented region).
  - `readings`: one `{name, value, source, at}` per entity of the region, in contract collection order
    (units, jobs, meters, machines, quests) and snapshot order within a collection. `name` is the record
    id. `value` is the record's headline field: a unit's model name (names only — no key value exists in
    the snapshot and none is ever shown), a job's `enabled`/`disabled`, a meter's numeric value, a
    machine's state, a quest's status.
  - `source` / `at`: `snapshot.sources[collection].name` / `.at`, verbatim. A component that is absent or
    empty is flagged `missing-source` in its own field (on the real snapshot the jobs readings read
    `[job table @ missing-source]`: the jobs feed names no read time), so no reading ever carries an
    invented source or time.
  - `fires`: exactly `firesFrom(snapshot)` filtered to this region.
  - `moves`: the region's move names as strings only — data a later piece executes elsewhere; this piece
    executes nothing. Empty until the contract carries plan section 2's list (see CONTRACT ASK).
  - An unknown region id yields `{region: null, readings: [], fires: [], moves: []}`. The snapshot is
    never mutated.
- `renderText(panel)` -> one line per reading, `<name> = <value> [<source> @ <at>]`, joined with `\n`
  (no trailing newline; an empty panel renders as `''`). Plain text, no DOM, no renderer.

The piece never edits the engine's contract or snapshot; it adds nothing outside
`pieces/inventory-r9/` and its test file.

## Bench (measured 2026-12-16, run in world_lab/ with `node pieces/inventory-r9/bench.mjs`, node v22.23.5)

```
{"piece":"inventory-r9","region":"R9","readings":8,"counts":{"units":0,"jobs":5,"meters":1,"machines":0,"quests":2},"fires":0,"moves":0,"regions":10,"rounds":200,"ms_all_ten_regions":0.295,"ms_per_panel":0.03,"snapshot":{"units":77,"jobs":239,"meters":76,"machines":5,"quests":100}}
```

At the snapshot size (77 units, 239 jobs, 76 meters, 5 machines, 100 quests): building all ten regions'
panels takes roughly 0.3 ms per set (0.22–0.48 ms observed across runs on this machine; 0.295 ms
recorded above), i.e. about 0.03 ms per
panel — the panel is a filter and a copy per record, with no per-record work beyond the source lookup
the collection shares. The bench cross-checks the R9 count against a direct filter of the snapshot and
the ten panels against the snapshot's 497 entities before printing, so the timing cannot describe a
shrunken panel. `renderText(panelData(snapshot, 'R9'))` on the real snapshot is exactly:

```
rate_count = disabled [job table @ missing-source]
strategies_weekly = disabled [job table @ missing-source]
provider_balance = enabled [job table @ missing-source]
seat_model_sync = enabled [job table @ missing-source]
vault_curate = enabled [job table @ missing-source]
model_rows = 0 [vitals @ 2026-12-15T18:43:52Z]
t_261215093326069a56 = claimed [board (open rows) @ 2026-12-15T19:34:26Z]
t_261215165655fdc2b5 = todo [board (open rows) @ 2026-12-15T19:34:26Z]
```

The five jobs lines carry the `missing-source` flag because the snapshot's jobs feed names no read
time (CONTRACT ASK 2 below); every other R9 reading carries its collection's real source and time.

## Tests

Every rule of the brief has a test in `world_lab/test/inventory-r9.test.mjs` (node --test, the repo's
convention): R9 counts cross-checked against the real snapshot with no foreign region, source/at carried
verbatim from `snapshot.sources`, the missing-source flag (real jobs case and synthetic absent/stripped
sources), fires exactly the filtered `firesFrom` set (real and synthetic, plus the machine-fire pin: a
non-ok R9 machine reads in R9 while its fire lands in the R7 panel per CONTRACT ASK 3), moves strings
only, the exact four-field reading shape, per-collection value semantics (including a unit's model name
and a null-valued meter reading `null`), `renderText`'s
line shape and empty case, all-ten-regions behaviour with the R9 default, and purity over the input
snapshot.

## CONTRACT ASK

1. **The R9 move names.** The brief takes `moves` from plan section 2, but the plan
   (`engine/current/plan/world-master-plan.md`, named at `src/feed/contract.js:2`) lives on the hub and no
   move list exists in this repo — measured by search on 2026-12-16. This piece therefore returns
   `moves: []` rather than inventing names. Engine: carry the per-region move lists in the contract (e.g.
   a `MOVES` map keyed by region id next to `REGIONS`), and this piece returns `MOVES[regionId] ?? []`
   unchanged.
2. **`snapshot.sources.jobs.at` is empty.** The jobs collection names its source (`job table`) but no
   read time, so every jobs reading in every region panel is flagged `@ missing-source`. If the cut can
   stamp the jobs read time, the flag clears itself; until then the panel shows the hole instead of
   hiding it.
3. **`firesFrom` hardcodes a machine fire's region to `R7`** (`src/feed/contract.js:112`) instead of the
   machine record's own `region` (already asked by `pieces/fires/README.md:98-99`); an inventory panel
   trusted to list "every reading of the region" inherits that hardcode for machine fires. Unifying them
   is an engine change.
