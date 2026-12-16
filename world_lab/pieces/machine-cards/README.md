# piece: machine-cards — one card per machine from the machines shape (G-27)

STUDY-QUALITY 12-10 (stale info is poison). Sources dated; anything outside its window sits under History.

## STUDY note (FIRST-GO, five parts, written before the first code line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check; measured in this checkout on
2026-12-16 it is absent (same absence sibling pieces record), so per that precedent the note ships inside
the deliverable and the operative checks are the row CHECK, the full `node --test` suite and
`python3 -m pytest -q`; no claim is made that the named door test passes.

- **ASKS:** Build ONE piece, `world_lab/pieces/machine-cards/` + `world_lab/test/machine-cards.test.mjs`:
  one pure view-model card per machine from the contract machines shape — id as the shape carries it,
  cpu/mem fields exactly as present, region where mapped — every field carrying its source + age. A field
  the shape lacks on a machine reads exactly `no reader yet` and is counted per card and in total; an
  unparseable reading is a counted gap on that field, never shown as 0. A one-machine delta changes only
  that machine's card (other cards byte-identical). Bench (`node pieces/machine-cards/bench.mjs` in
  `world_lab/`) prints ONE JSON line `{"piece":"machine-cards",...}` with machines carded, fields per
  card, no-reader total and ms to build all cards from the snapshot, and its counts reconcile with the
  snapshot fixture exactly (no invented fields, no dropped machines). Only `world_lab/package.json`
  packages; never edit `src/feed/` or `data/` (a contract need becomes a CONTRACT ASK).
- **BEST:** Build on the landed pieces, never redo them: provenance copying (`missing-source` + null age
  when unnamed, age = snapshot.at − sources.machines.at clamped ≥ 0) from `pieces/weather`
  (`weather.mjs:94-103`, itself the `pieces/inventory-r7` rule at `inventory.mjs:52-59`); missing
  components named, never averaged/shown as zero, reported 0 stays 0 (`weather.mjs:130-137`);
  changed-only updates with atomic refusal before any write, following `pieces/units` `apply()`;
  delta op shape `{op, coll, id, value}` and merge rule `{...old, ...value, id}` from
  `src/feed/apply.js:23-29`; validate-before-write discipline from `pieces/weather` `recordsOf`
  (`weather.mjs:309-327`). No three.js: cards are view-models for a panel, not a scene layer, so the
  module needs no renderer and the Suite port is one file copy. No DOM either — a `renderCards` text
  projection is included so the Suite port can bind it the same way as `pieces/inventory-r7` renders.
- **DATA:** Measured from the real snapshot (`world_lab/data/snapshot/world.json`, cut
  2026-12-15T19:34:26Z) on 2026-12-16: 5 machines, all region R7 (`The machines`, `contract.js:20`) —
  laptop, desktop, box, phones_4, runners_5. Machine shape is exactly 10 fields
  (`contract.js:38-39`): `id, region, kind, state, cpu_pct, ram_free_gb, ram_total_gb, disk_free_gb,
  gpu_pct, why`; telemetry numbers are `number|null`, null means not reported (runners_5 all five null;
  box gpu null; phones_4 disk+gpu null — 8 null cells of 50). Provenance is collection-level only:
  `sources.machines = {name:"machines feed", at:"2026-12-10T22:09:52Z"}` (`world.json:13-16`), i.e.
  422674 s (4.9 days) older than the snapshot; there is no per-machine source/time/name field
  (`name` does not exist on Machine — `id` is the carried identifier). Validator checks only 6 of the
  10 fields (`contract.js:61`); `kind/ram_total_gb/disk_free_gb/why` are typed but unvalidated, so this
  piece reads them defensively. Node v22.23.5; no new packages needed at all.
- **PLAN:** TDD, each test watched red first (module-not-found, then rule fixes). (1) Pure:
  `MACHINE_FIELDS` (the 10 contract fields, frozen, in contract order), `NO_READER_YET`,
  `NUMERIC_FIELDS`/`STRING_FIELDS` partition, `machineField` per-field parse, `provenanceOf(snapshot)`,
  `machineCard(machine, provenance?)` (each field
  `{name, value, display, status, reason, source, at, age_s}`; present numeric/string kept exactly,
  absent/null → display `no reader yet` status `no-reader`, wrong-type/non-finite → display
  `no reader yet` status `unparseable` counted in the no-reader total, never coerced to 0),
  `buildCards(snapshot)` (totals: machines_carded, fields_per_card, no_reader_total,
  unparseable_total). (2) Stateful: `createMachineCards(snapshot)` — `cards()/card(id)/ids()/
  indexOfId(id)/totals()`, `applySnapshot(snapshot)` rewriting only JSON-changed cards, and
  `applyDelta(delta)` for contract-shaped one-machine ops (atomic validate-first, provenance frozen so
  untouched cards stay byte-identical), returning deduped changed ids. (3) Text: `renderCards(cards)`.
  (4) Bench over the real snapshot with independent recount guards throwing rather than printing a
  lying total. (5) This README with measured numbers, GATES.md, full suites, commit.
- **DONE-10/10:** (1) one card per machine, 10 fields each with source+age, missing →
  `no reader yet` counted per card + total — tests + gate G1/G2. (2) bench counts reconcile with the
  snapshot exactly, recount guard — test + gate G3. (3) one-machine delta changes only that card,
  others byte-identical (JSON equality), returned changed ids exactly `[id]` — test + gate G4.
  (4) unparseable reading (string/NaN/Infinity/bool/object in a numeric field, non-string in a string
  field) is a counted gap, display `no reader yet`, value null, never 0 — test + gate G5.
  (5) bench one JSON line `{"piece":"machine-cards", machines_carded, fields_per_card,
  no_reader_total, ms}` — gate G6. (6) full node suite + bench + `python3 -m pytest -q`, no edit
  outside FILES — gates G7–G10. This STUDY note is gate G11; the commit itself is verified by G10.

## DECIDED

- DECIDED: the card fields are **exactly the ten contract Machine fields** (`contract.js:38-39`) in
  contract order — no derived `load_pct`/`ram_used_pct` (weather derives those; cards carry raw fields
  exactly as present) and no invented `temp_c`/`uptime` display fields. A field the shape lacks *on a
  machine* (absent key, or explicit null) is the gap; inventing always-empty display fields would break
  the bench/fixture reconciliation the brief demands.
- DECIDED: three field states. `present` (finite number for a numeric field, string for a string
  field — empty string included, matching the contract's `isStr`), `no-reader` (absent key →
  reason `missing`; explicit null → reason `null`), and `unparseable` (wrong type or non-finite:
  string/NaN/Infinity/boolean/object/array where a number belongs, non-string where a string belongs).
  Every non-present field displays exactly `no reader yet` with value `null` and counts in the card
  and total no-reader counts; unparseable additionally counts in `unparseable_count(s)`. Null
  telemetry is the contract's valid "not reported" (`number|null`, `contract.js:52`), so it is a
  no-reader gap, not junk — the real snapshot's unparseable total is honestly 0.
- DECIDED: values are **never clamped or coerced**. The contract sets no ranges on machine telemetry,
  so `-5` or `150` for `cpu_pct` is carried exactly as present (weather clamps because it derives a
  0–100 load band; a card must not silently rewrite the reading it displays). A reported `0` is a
  real reading: present, displayed `0`, counted nowhere.
- DECIDED: provenance is the weather/inventory-r7 rule copied verbatim (`provenanceOf`): named only
  when `sources.machines` has both a non-empty name and `at`; otherwise `missing-source` with the
  `at` string still copied when present and `age_s: null`. Age is snapshot.at − source.at clamped
  ≥ 0. Copied rather than imported from `pieces/weather` so the Suite port is this one file.
- DECIDED: on the **delta path provenance is frozen** at the store's snapshot values. A contract
  Delta carries `at` but no `sources` (`contract.js:47`), so recomputing ages from it would either
  invent provenance the feed never sent or rewrite every card's age — breaking the byte-identical
  guarantee for untouched machines on a one-machine delta. `applySnapshot` is the refresh path; a new
  source age there legitimately rewrites every card (asserted in tests). `seq` is not re-checked
  here (the feed client owns ordering/resync, `pieces/feed-client`); `schema`, when present, must
  match `b4l-world/1`.
- DECIDED: the pure listing (`buildCards`) cards **every** record as listed — null entries, duplicate
  ids, id-less machines included (each with gaps counted) — because DONE-WHEN 1/2 forbid dropped
  machines. The stateful store additionally refuses duplicate *string* ids (its addressing key),
  atomically, following the weather overlay; an id-less machine is carded but unreachable by delta
  (delta ids are non-empty strings). Region mapping comes from the contract `REGIONS` table: an
  unknown-but-present region string shows as carried with `region_name: null`; a missing region is
  gapped like any field.

## API

`world_lab/pieces/machine-cards/machine-cards.mjs` (no imports beyond `../../src/feed/contract.js`;
no three.js, no DOM, no clock — the Suite port is a copy of this file):

- `NO_READER_YET` (`'no reader yet'`) — the exact display of every gap.
- `MACHINE_FIELDS` — frozen ten contract fields in contract order; `NUMERIC_FIELDS` / `STRING_FIELDS`
  — the frozen numeric/string subsets.
- `provenanceOf(snapshot)` -> `{source, at, age_s}` for `sources.machines` (see DECIDED).
- `machineField(machine, fieldName, provenance?)` -> one field
  `{name, value, display, status ('present'|'no-reader'|'unparseable'), reason
  ('present'|'missing'|'null'|'unparseable'), source, at, age_s}`. Throws `unknown machine field <name>`.
- `machineCard(machine, provenance?)` -> `{id, region, region_name, fields[10], fields_per_card,
  no_reader_count, unparseable_count, missing[], source, at, age_s}`. `id`/`region` mirror the parsed
  fields (null when gapped); `region_name` is the contract region name or null. Pure.
- `buildCards(snapshot)` -> `{cards[], machines_carded, fields_per_card, field_names[],
  no_reader_total, unparseable_total, source, at, age_s, snapshot_at}` — one card per machines record,
  snapshot order, nothing dropped. A missing/non-array machines list cards nothing.
- `createMachineCards(snapshot)` -> a store: `.cards()` / `.card(id)` (fresh copies; mutating them
  cannot reach the store), `.ids()`, `.indexOfId(id)`, `.totals()`, getters `.machineCount`,
  `.fields_per_card`, `.no_reader_total`, `.unparseable_total`.
  - `.applyDelta(delta)` -> deduped changed machine ids in op order. Accepts a contract Delta
    `{schema?, at?, seq?, ops}`, a single op, or an array of ops; machines upserts merge
    `{...stored, ...value, id}` (`src/feed/apply.js:26`), removes splice, other collections skip.
    Every machines op is validated before any write (other collections are skipped unvalidated,
    the units-piece rule) — a refused delta (bad schema, missing/empty id,
    non-object upsert value, unknown op/collection) mutates nothing. Same-value upserts and removes
    of unknown ids report nothing.
  - `.applySnapshot(snapshot)` -> changed machine ids. Same id sequence: only JSON-changed cards
    rewrite (identical snapshot reports `[]`); id-sequence change (append/remove/reorder): every
    live id plus removed ids is reported, as in `pieces/weather`. Refused snapshots (non-object,
    non-array machines, duplicate string ids) mutate nothing.
- `renderCards(cards)` -> deterministic text: per card a header
  `<id> [<region> <region_name>] [<source> @ <at>, age_s=<age_s>]` then one `  <field>: <display>`
  line per field (gaps read `no reader yet`, never `0`). Throws on a non-array argument.

## Bench (measured 2026-12-16, run in world_lab/ with `node pieces/machine-cards/bench.mjs`)

```
{"piece":"machine-cards","machines_carded":5,"machines":5,"fields_per_card":10,"field_names":["id","region","kind","state","cpu_pct","ram_free_gb","ram_total_gb","disk_free_gb","gpu_pct","why"],"no_reader_total":8,"unparseable_total":0,"builds":2000,"ms":0.0206,"total_ms":41.2172,"source":"machines feed","at":"2026-12-10T22:09:52Z","age_s":422674,"snapshot_at":"2026-12-15T19:34:26Z","delta_changed":["laptop"],"snapshot":{"units":77,"jobs":239,"meters":76,"machines":5,"quests":100}}
```

Building all cards from the snapshot costs **0.021 ms** per build in the recorded run (0.0205–0.0206 ms
across two consecutive runs on this runner; `ms` is the mean over `builds: 2000`, `total_ms` the sum).
The bench throws rather than print a lying total: before printing it independently recounts the
no-reader/unparseable cells straight from the fixture records, checks the field list against the
contract shape, card ids against fixture order, and proves a one-machine delta (`laptop` cpu → 5)
changes exactly that card with every other card byte-identical. Real-snapshot reconciliation:
5 machines × 10 fields = 50 cells, **8 no-reader gaps** (box `gpu_pct`; phones_4 `disk_free_gb`,
`gpu_pct`; runners_5 all five telemetry fields), 0 unparseable, age 422674 s on every field.

## Tests

Every rule above has a test in `world_lab/test/machine-cards.test.mjs` (`node --test`, repo convention;
12 tests): exactly-one-card per machine with all ten fields, source+age per field and region mapping;
missing/null gaps counted per card and in total against an independent recount of the real fixture
(total 8), including sparse/id-less/null records; bench-count reconciliation; one-machine delta
isolation (others byte-identical by JSON string), no-op upserts/removes, other-collection skips,
add/remove by delta; refused deltas mutate nothing (incl. a good op before a bad op — atomic);
unparseable matrix (string/NaN/±Infinity/boolean/object/array never coerced, never shown as `0`),
reported-0 stays present, no clamping, unknown-region honesty; provenance pass-through incl.
missing-source and delta-age freeze; applySnapshot changed-only/reorder/append/provenance-refresh;
duplicate-id and non-array refusals; renderCards projection (incl. gapped header); input purity and
copy isolation; and the bench script itself spawned once, asserting exactly one JSON line with the
required counts.
Mutation-checked 2026-12-16: flipping the unparseable display to `'0'` turns the gap test red
(11 pass / 1 fail of 12), restoring the file returns 12/12.

## CONTRACT ASK

1. **Per-machine source time.** Every field carries the *collection's* source/at
   (`sources.machines`, 4.9 days old in the cut) because that is all the contract records; machines
   refreshed at different times share one age. A per-machine `at` on Machine would let each card
   datestamp its own fields (same ask as `pieces/weather` CONTRACT ASK 2).
2. **Validator gap on Machine.** `kind`, `ram_total_gb`, `disk_free_gb`, `why` are in the typedef
   (`contract.js:38-39`) but absent from `FIELDS.machines` (`contract.js:61`), and percentages have
   no range. This piece reads all ten fields defensively by type; engine may want the validator to
   cover what cards display.
3. **No temperature/load fields — deliberately not invented here.** Cards carry the ten shape fields
   only. If engine adds e.g. `temp_c: number|null` to Machine (the weather piece's CONTRACT ASK 1),
   it becomes an eleventh carded field by contract change, and the bench recount follows the shape.
4. **Deltas carry no sources** (`contract.js:47`). Live cards therefore freeze provenance on the
   delta path until the next snapshot frame/fetches refresh it (same note as
   `pieces/feed`/`feed-client` READMEs). DECIDED on this row; engine decides if sources should ride deltas.
5. **No `name` field on Machine.** The brief's "name/id as the shape carries it" resolves to `id`
   only — there is no separate name to display, and none is synthesized from `kind`.

## History

- Sources read 2026-12-16: `world_lab/src/feed/contract.js` (Machine :38-39, validator :61, regions
  :13-24), `world_lab/src/feed/apply.js` (:23-29 delta merge), `world_lab/pieces/weather/weather.mjs`
  (:57-59 no temperature field, :94-103 provenance, :115-162 missing-never-zero reading),
  `world_lab/pieces/inventory-r7/inventory.mjs` (:30-32 raw machine value, :52-59 provenance),
  `world_lab/data/snapshot/world.json` (cut 2026-12-15T19:34:26Z). No external/library research was
  needed: the piece uses only the Node standard library and the repo's own contract, so no
  freshness-window source applies.
