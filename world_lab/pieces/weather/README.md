# piece: weather — machine load and heat overlay for the machines region (R7)

STUDY-QUALITY 12-10 (stale info is poison). Sources dated; anything outside its window sits under History.

## STUDY note (FIRST-GO, five parts, written before the first code line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check; measured in this checkout on
2026-12-16 it is absent (`tools/` holds only `study_freshness_check.py`), the same absence the sibling
pieces record (`pieces/layout/README.md:7-11`). Per that precedent the note ships inside the deliverable
(this file) and the operative checks are the row CHECK, the full `node --test` suite and
`python3 -m pytest -q`; no claim is made that the named door test passes.

- **ASKS:** Build ONE piece, `world_lab/pieces/weather/` + `world_lab/test/weather.test.mjs`: from the
  snapshot machines (CPU, RAM, GPU duty, heat where present) a per-region overlay for the machines
  region R7 — cloud density = load, tint = heat — with thresholds named in one table, source and age
  carried for every value, and a missing machine value shown as a visible "no reading" state, never a
  zero. Pure logic testable with `node --test` (no DOM); the three.js part takes a scene-provided
  THREE/renderer pattern like `pieces/units`; at rest it draws NOTHING (no rAF loop without a pending
  change, proved in the bench); only the packages in `world_lab/package.json`; never edit
  `src/feed/` or `data/` (a contract need becomes a CONTRACT ASK). Bench prints one JSON line with the
  overlay update cost; README states API + measured numbers; GATES.md maps each rule to its test.
- **BEST:** Build on the landed pieces, never redo them: region rects and canvas transform from
  `pieces/layout` (`layout.mjs:225`, R7 rect by id), the injected-THREE one-InstancedMesh layer,
  stable mesh identity, capacity growth and ranged partial uploads from `pieces/units`
  (`units.mjs:122,191,217,259`), the 0-frames-at-rest scheduler from `pieces/rest` (`rest.js:33` —
  the overlay invalidates it on change and owns no loop), provenance copying incl. the
  `missing-source` flag from `pieces/inventory-r7` (`inventory.mjs:52-59`), and the contract shapes
  from `src/feed/contract.js:38-39` (Machine) / `:42-44` (sources). Density/tint split follows the
  brief literally: puff count+scale carry load, colour carries heat only, so a machine can be busy
  with unknown heat (grey puffs, no ring) or calm and hot — two facts, two channels.
- **DATA:** Measured from the real snapshot (`world_lab/data/snapshot/world.json`, cut
  2026-12-15T19:34:26Z) on 2026-12-16: 5 machines, all R7 — laptop (cpu 86.7, gpu 16.4, RAM used
  71.0%), desktop (86.8, 100.0, 50.3%), box (40.1, gpu null, 52.6%), phones_4 (12.9, gpu null,
  56.5%), runners_5 (every telemetry field null). **No temperature field exists** on Machine
  (`contract.js:38-39`; the `tools/snapshot.py` allowlist builder reads only `gpu.util_pct`), so on
  the real snapshot every heat band is `no-reading` and the tint is grey — shown, never invented; the
  only heat mention in the cut is free text in a meter's `why` ("peak 67 C", `gpu_duty` meter), not a
  numeric field this piece may read as data. Machines source: "machines feed" at
  2026-12-10T22:09:52Z, i.e. 422674 s (4.9 days) older than the snapshot — carried as the age on every
  reading. R7 holds machines but 0 units, so the overlay anchors to the layout **rect**, never to
  unit slots. Node v22.23.5; three 0.186.1 pinned (`package.json:19`).
- **PLAN:** TDD, each test watched red first (module-not-found, then arithmetic/provenance fixes
  watched fail before the code changed). (1) Pure: `THRESHOLDS` (one frozen table: load_pct bands at
  30/60/85, heat_c at 55/70/85, ram_used_pct at 70/85), `loadBand`/`heatBand`/`ramBand`,
  `provenanceOf(snapshot)` (source/at/age_s, `missing-source` + null age when unnamed),
  `machineWeather(machine, provenance)` (load = mean of present cpu/gpu/ram-used clamped 0-100,
  heat from the first finite numeric temperature field, missing components named, no load component
  => `no_reading` with null load/density/puffs and label `no reading`), `regionWeather(snapshot,
  regionId='R7')` (mean load, hottest-machine heat) and `weatherByRegion(snapshot)`. (2) Three:
  `createWeatherOverlay(THREE, snapshot, {rect, canvas?, altitude?, scale?, seed?,
  puffsPerMachine?, renderLoop?})` — one puff `InstancedMesh` (6 puffs/machine, visible count =
  density, colour = heat tint; a no-reading machine shows exactly one grey ghost puff), one flat
  tint plane over the rect (region heat tint, hidden when the region has no machines), one ring
  `InstancedMesh` at machine indices (non-zero scale iff no load reading — the units ring pattern)
  — all in one returned `group`, mesh identity stable across capacity growth. `update(snapshot)`
  rewrites only machines whose visual signature changed on the same id sequence (ranged uploads),
  rewrites every live instance when the id sequence changes (cells depend on count and order),
  invalidates an optional rest loop once per rewriting update, and refuses a bad snapshot
  atomically. `destroy()` disposes owned resources once. (3) Bench: overlay
  update cost over 2,000 updates on the real layout R7 rect + a manual-clock idle minute proving 0
  frames. (4) This README with measured numbers, GATES.md, then the commit.
- **DONE-10/10:** (1) thresholds in one named table, boundaries pinned — test + gate G1. (2) a
  missing load is `no-reading` (nulls + label), a reported 0 stays 0/calm — test + gate G2. (3)
  source+age pass through every reading and are never invented when the source is unnamed — tests +
  gate G3. (4) real-snapshot R7 aggregate: 5 machines, 4 reporting, `runners_5` no-reading, heat
  `no-reading`, load 54.52 busy — test + gate G4. (5) three layer: density made visible, heat tint
  on puffs+tint plane, no-reading ghost puff + ring, rect/canvas placement — tests + gate G5. (6)
  update touches only changed instances (exact update ranges), append/remove stable — tests + gate
  G6. (7) 0 frames at rest through pieces/rest, one frame per change — test + gate G7. (8) bench one
  JSON line with update ms + idle proof — gate G8. (9) full node suite + `python3 -m pytest -q`, no
  edit outside FILES — gates G9/G10/G11. Remaining: G12 this STUDY note, G13 the commit.

## DECIDED

- DECIDED: load is the **mean of the present components** (cpu_pct, gpu_pct, ram_used_pct), each
  clamped to 0-100 — not the max. A machine at cpu 100 / gpu 0 is half-loaded, not saturated; the
  mean is the honest single number, and which components were present is named in `missing`. RAM
  enters as used percentage derived from `ram_free_gb`/`ram_total_gb` (both present or the component
  is missing); no free-GB floor is invented, because the floor in a machine `why` string is prose,
  not contract data.
- DECIDED: region heat is the **hottest** reporting machine. The tint is an at-a-glance alarm
  channel; averaging would let one critical machine hide behind cool ones.
- DECIDED: "no reading" (ring + one ghost puff) is reserved for **no load component at all** — the
  `runners_5` case. A machine with load but no heat shows grey puffs (heat unknown) with no ring:
  the ring means "we know nothing about this machine's load", the grey means "heat unknown". The
  ghost puff itself is always grey, even when the machine reports heat (its reading still carries
  the heat tint for the panel). A reported load of exactly 0 shows zero puffs and no ring — clear
  sky is a reading. Partial telemetry (some load components missing) is named per-field in
  `missing[]`; the ring marks only total load absence, because that is the state a glance must catch.
- DECIDED: heat is read from the first finite numeric field among `heat_c`, `temp_c`,
  `gpu_temp_c`, `temperature_c`. Strings, NaN and booleans are not readings. The contract carries
  none of them today, so the real snapshot is honestly all-grey until engine adds one (CONTRACT ASK).
- DECIDED: `age_s` exists only for a **named** source (non-empty name + at) with a parseable
  snapshot time; an unnamed entry copies its `at` string but reports `age_s: null`. An age computed
  for an unattributed entry would lend it provenance it does not have (the inventory-r7 rule).

## API

`world_lab/pieces/weather/weather.mjs`:

- `THRESHOLDS` — the frozen threshold table: `load_pct` bands calm/busy/heavy/saturated below
  30/60/85/∞, `heat_c` bands cool/warm/hot/critical below 55/70/85/∞, `ram_used_pct` bands
  comfortable/pressured/critical below 70/85/∞. A value on a boundary falls in the harder band.
- `HEAT_COLORS` — frozen tint hex per heat band plus `no-reading` grey (0x8a8f98).
  `PUFFS_PER_MACHINE` (6), `NO_READING` ('no-reading').
- `loadBand(v)` / `heatBand(v)` / `ramBand(v)` — band name, or `no-reading` for a non-finite value.
- `provenanceOf(snapshot)` -> `{source, at, age_s}` for `sources.machines` (see DECIDED).
- `machineWeather(machine, provenance?)` -> one reading `{id, region, state, cpu_pct, gpu_pct,
  ram_used_pct, ram_band, load_pct, load_band, cloud_density, cloud_puffs, heat_c, heat_band, tint,
  reading ('complete'|'partial'|'no-reading'), no_reading, label, missing[], source, at, age_s}`.
  `cloud_puffs` is `round(density * PUFFS_PER_MACHINE)` clamped to at least 1 for any positive
  density, 0 for a real 0, and **null** when there is no load reading. Pure; never mutates input.
- `regionWeather(snapshot, regionId = 'R7')` -> `{region, machines[], machines_total,
  machines_reporting_load, machines_reporting_heat, no_reading_machines[], load_pct, load_band,
  cloud_density, heat_c, heat_band, tint, source, at, age_s}`. Throws `unknown region <id>`.
- `weatherByRegion(snapshot)` -> one `regionWeather` per region holding at least one machine, in
  contract region order.
- `createWeatherOverlay(THREE, snapshot, options)` -> a layer (see PLAN for the three parts):
  - `.group` — add this to the scene; `.mesh` puff InstancedMesh (6 per machine, colour = heat
    tint, visible count = density, one grey ghost puff for a no-reading machine); `.tintMesh` flat
    plane over the rect in the region heat tint (hidden when no machines); `.markerMesh` ring
    InstancedMesh (non-zero iff the machine has no load reading) — the same ring pattern as
    `pieces/units`. All three keep their identity for the layer's life (growth swaps buffers in
    underneath, as in units).
  - `.machineCount`, `.capacity`.
  - `.update(snapshot)` -> rewritten machine ids. On the same id sequence it rewrites only
    machines whose visual signature changed, registering exactly their puff/marker slices (a
    provenance-only refresh updates `weather()` but rewrites and schedules nothing). When the id
    sequence changes — append, remove or pure reorder — every live instance is rewritten and
    reported, since cells depend on count and order. A refused snapshot (machines present but not
    an array, duplicate/missing id) mutates nothing. Invalidates `options.renderLoop` once when
    anything was rewritten; construction itself never invalidates (the scene's first frame draws
    the initial state, as with `pieces/units`).
  - `.weather()` / `.readings()` — fresh copies of the current region weather / machine readings.
  - `.machine(id)` -> a copy of the stored record or undefined; `.ids()`; `.idAt(puffInstance)` ->
    owning machine id or null; `.indexOfId(id)` -> machine index or -1.
  - `.destroy()` — disposes owned geometries/materials/meshes exactly once (idempotent); `update`
    after destroy throws.
  - Options: `{rect (required, from pieces/layout), canvas? {width,height} (centred-ground
    transform), regionId='R7', puffsPerMachine=6, altitude? (default 18% of the rect's smaller
    scaled side), scale=1, seed=0 (puff jitter), renderLoop? (pieces/rest loop)}`. The piece owns
    no rAF loop and no renderer; the caller draws `group` with its own loop (pieces/rest +
    `invalidate()` on update — the layer does that for you when `renderLoop` is passed).

## Bench (measured 2026-12-16, run in world_lab/ with `node pieces/weather/bench.mjs`)

```
{"piece":"weather","region":"R7","machines":5,"puffs_per_machine":6,"puff_instances":30,"updates":2000,"changed_per_update":4,"ms":0.0455,"construction_ms":6.61,"rest_frames":1,"idle_frames":0,"simulated_ms":60000,"snapshot":{"units":77,"jobs":239,"meters":76,"machines":5,"quests":100}}
```

One overlay `update()` over the real snapshot's 5 machines (4 changed per update, 2,000 updates)
costs **0.046 ms** in the recorded run (0.039–0.049 ms across three consecutive runs on this shared
runner; 0.15–0.22 ms when the runner was loaded by parallel checks);
construction (overlay over the layout R7 rect: 30 puff writes + rings + tint) is ~4–7 ms, paid
once. The rest proof is
in the same run: the 2,000 invalidations coalesce through a pieces/rest loop on a manual clock into
exactly 1 settled frame (`rest_frames`), and a scripted idle minute after it renders **0 frames**
(`idle_frames: 0`, `simulated_ms: 60000`). The bench throws rather than print a rate if the machine
count, puff count, changed count or no-reading set is wrong.

Real-snapshot weather (measured 2026-12-16): region load 54.52 (`busy`), heat `no-reading` (grey
tint), age 422674 s. Per machine: laptop 58.03 busy / 3 puffs, desktop 79.03 heavy / 5 puffs, box
46.33 busy / 3 puffs, phones_4 34.69 busy / 2 puffs, runners_5 `no reading` (ghost puff + ring).

## Tests

Every rule above has a test in `world_lab/test/weather.test.mjs` (`node --test`, the repo
convention): the threshold table and every band boundary, complete/partial/no-reading/zero
readings, heat field acceptance and rejection, provenance pass-through incl. missing-source and age
clamping, the real-snapshot R7 aggregate recomputed independently in the test, hottest-machine tint,
unknown-region refusal, input purity, and the three layer against real three.js buffers (puff
counts/colours, tint plane geometry/position, canvas-centred placement, exact update ranges on a
one-machine change, append/remove and pure-reorder with stable mesh identity, `puffsPerMachine`
at 2, 12 and 64 with puffs inside the rect, a grey ghost on a hot-but-unreadable machine, rings only
for no-reading, destroy semantics, invalid-input refusals) plus the 0-frames-at-rest behaviour
through the real pieces/rest loop on a manual clock, the constant exported under its full
spelling `PUFFS_PER_MACHINE` sizing the default puffs and the overlay instance stride (fix row
t_2612160752335be5f4), and the line-level pin that `weatherSrc` is a declared module-scope
string, which adjudicates the phone-review's `ReferenceError` claim false (row
t_261216110522a54d58). 23 tests.

## CONTRACT ASK

1. **A temperature field on Machine.** Heat is `no-reading` on every machine in the cut because the
   contract shape (`src/feed/contract.js:38-39`) and the snapshot builder allowlist
   (`world_lab/tools/snapshot.py`, machine fields) carry no temperature — only `gpu.util_pct` is
   read from the upstream GPU block. Engine: add e.g. `temp_c: number|null` to the Machine typedef,
   validator (`contract.js:61`) and builder; this piece already reads `heat_c`/`temp_c`/
   `gpu_temp_c`/`temperature_c` defensively, but one canonical name would let the tolerant fallback
   go. Until then the tint channel is honestly grey.
2. **Per-machine source time.** Every machine reading carries the *collection's* source/at
   (`sources.machines`), because that is all the contract records. The cut's machines source is
   4.9 days old while individual machines clearly refreshed at different times (desktop's reading is
   minutes-fresh in prose). A per-machine `at` would let each puff datestamp itself; engine decides
   whether provenance stays collection-level (current rule, `contract.js:6-8`).
3. **Layout rects are caller-supplied.** The overlay takes the R7 rect (and canvas) from
   `pieces/layout` as options, because the contract has no position/rect field (same gap as
   `pieces/units` CONTRACT ASK 1). If engine wants one canonical layout version per snapshot so a
   saved view and a fresh overlay cannot silently disagree, that is a contract decision.

## STUDY note (fix row t_2612160752335be5f4, before first code edit, 2026-12-16)

- **ASKS**: Fix the phone-review defect in this landed piece and nothing else: the exported constant
  is misspelled `PUFS_PER_MACHINE` where the piece's own vocabulary says `PUFFS_PER_MACHINE`
  (the option `puffsPerMachine`, the private `puffsForDensity`, the field `cloud_puffs`), so a
  caller importing `PUFFS_PER_MACHINE` fails to link. Reproduce it with a RED node test in
  `world_lab/test/weather.test.mjs`, fix it, keep every other test green, and say in one line
  here what was fixed. Changes only inside `pieces/weather/` and `test/weather.test.mjs`.
- **BEST**: An ESM export binds by exact name at link time, so the only honest fix is one total
  rename — declaration and every use in the same change set, with no intermediate state that breaks
  a caller. No legacy alias: it would keep the typo importable and add a name the brief did not
  ask for. The value 6 is untouched (the Suite port reads the same numbers; the bench line
  `puffs_per_machine: 6`, `puff_instances: 30` stays), so the piece's behaviour and its published
  measurements do not move.
- **DATA**: 21 use sites, all inside this row's FILES: `weather.mjs` 46 (export), 82 (the default
  parameter named in the quote), 244 (jsdoc), 274 (option default); `bench.mjs` 14, 32, 76, 77;
  `weather.test.mjs` 10, 49, 50, 247, 271, 288, 305, 306, 307, 330, 337. `PUFFS_PER_MACHINE` has
  zero occurrences anywhere in the worktree (grep, 2026-12-16), so today nothing fails to link —
  the typo is self-consistent, which is why no test and no reviewer-of-code caught it. Other pieces
  import this module's functions only (`machineWeather`, `loadBand`, `regionWeather`,
  `weatherByRegion`), so they are unaffected by the rename; no Python test references `world_lab`
  (grep, 2026-12-16), so `python3 -m pytest -q` is untouched.
- **PLAN**: (1) import `PUFFS_PER_MACHINE` in the weather test file and add one test pinning the
  name, the value 6, the default-size path (`cloud_puffs` recomputed through the constant; overlay
  `mesh.count == 5 * PUFFS_PER_MACHINE`; the `idAt` stride) and the absence of the misspelled name
  in the piece source; (2) run `node --test test/weather.test.mjs` against the unmodified piece and
  record RED — the file fails to link, the caller failing to link exactly as reported; (3) rename
  the four sites in `weather.mjs`, four in `bench.mjs`, eleven in the test; (4) verify the weather
  file GREEN, then `npm ci --ignore-scripts` + `node --test "test/*.test.mjs"` + the bench +
  `python3 -m pytest -q`; (5) README: rename the two API mentions, the test count and list; GATES.md
  gets one gate pinned to the new test's name.
- **DONE-10/10**: every claim above is verified with fresh output quoted in this commit: RED on the
  old line (link failure naming the export), GREEN after the rename (the weather file, then the full
  `node --test "test/*.test.mjs"` suite, then the bench, then pytest), the one-line fix recorded
  under History, and `git status` shows no file outside the brief's FILES.

## History

- Adjudicated the phone-review defect as not real: `weatherSrc` is a declared module-scope
  `const` at `test/weather.test.mjs:17` (the piece source text three passing source-scan
  assertions already read), so the quoted line resolves and the suite runs green; a new test
  pins the declaration and goes RED if it is removed or the misspelled export name returns —
  no piece code changed (row t_261216110522a54d58).
- Fixed the exported constant's spelling: `PUFS_PER_MACHINE` is now `PUFFS_PER_MACHINE`
  (one F -> two, matching `puffsForDensity` / `puffsPerMachine` / `cloud_puffs`), so a caller
  importing `PUFFS_PER_MACHINE` links; the value (6) and every behaviour are unchanged
  (fix row t_2612160752335be5f4).
- three 0.186.1 (the Suite's pinned version, `world_lab/package.json:19`) used as in `pieces/units`:
  injected module object, `InstancedMesh.setColorAt` lazily creating `instanceColor`,
  `BufferAttribute.addUpdateRange` element ranges + `needsUpdate` version bump. No renderer is
  created anywhere in this piece, so construction/buffer behaviour is exactly what the tests read.
