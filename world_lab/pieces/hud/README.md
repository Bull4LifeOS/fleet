# HUD text layer + region panel (world_lab/pieces/hud)

Pure formatting functions (`format.js`) that turn a meter, a machine or a quest of the real
snapshot (`data/snapshot/world.json`, schema `b4l-world/1`) into the short strings the HUD
shows — always with the source name and how old the reading is — plus the region panel itself
(`Hud.svelte`, Svelte 5.57 runes) rendered server-side (`server.mjs`): its units, fires, quests
and meters, every number with its source and age. No I/O in the formatting layer, no globals, no
mutation of the snapshot. The Suite ports this piece by copy.

## STUDY note (FIRST-GO, five parts, written before the first code line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check; measured in this checkout on 2026-12-16:
`ls tools/` shows only `study_freshness_check.py` — the named door test is absent, as the sibling
`pieces/fires/README.md:7-11` (2026-12-16) records. Per that precedent the note ships inside the deliverable
(this file) and the operative checks are the row CHECK, the full `node --test` suite and `python3 -m pytest -q`;
no door pass is claimed.

- **ASKS:** (2026-12-15 brief, row `t_261215234702929d9e`) The region HUD panel as a Svelte 5 component, rendered
  server-side in the test: for the selected region its units (alive, model, rating, power), its fires, its quests
  (counts, sitting) and its meters — and for EVERY number its source and age from `snapshot.sources`. Svelte 5.57
  runes, no CSS framework; readable at 1707x960. Tests for every rule, a bench printing server render ms per
  region, this README. Files only: `world_lab/pieces/hud/` and `world_lab/test/hud.test.mjs`; never edit
  `src/feed/` or `data/` — a contract need goes under CONTRACT ASK.
- **BEST:** Reuse the engine's own shapes, never rebuild them: `firesFrom` (`src/feed/contract.js:102-119`, dated
  2026-12-15) is the fire floor ("a piece may show fires better, never find fewer", `contract.js:97-98`); this
  piece's proven text layer `format.js` (`ageLabel`, `sourceOf`, `compact`) already names every number's source
  and age — the component calls those instead of re-formatting. Svelte 5.57.1 server render (library docs of the
  pinned version, accessed 2026-12-16): `compile(src, {generate:'server'})` from `svelte/compiler` —
  result `{js, css, warnings, metadata}` — and `await render(Cmp, {props})` from `svelte/server` returning
  `{body, head}`; compiled output imports bare `svelte/internal/server`, so it must be written to a temp `.mjs`
  inside the package tree (a data URL cannot resolve bare specifiers) and deleted after import. Completion is
  measured by the row's five DONE WHEN lines themselves, not by shipping.
- **DATA:** Real snapshot `world_lab/data/snapshot/world.json` (cut 2026-12-15T19:34:26Z, measured 2026-12-16):
  10 regions R1–R10; 77 units (working 17, waiting 56, stopped 4; rating 4–10 or null, all 50 runners null;
  `full_power` true x4 / false x10 / null x63 — the contract's power field is `full_power`, `contract.js:34`);
  76 meters (3 RED / 15 AMBER / 58 GREEN); 100 quests (33 claimed / 67 todo / 0 blocked); 5 machines, all R7.
  Sources are per-collection (`contract.js:42-44`): units `agent table` 3m old at cut, meters `vitals` 50m,
  quests `board (open rows)` now, machines `machines feed` 4d, jobs `job table` with an empty `at` (age
  `unknown`). Fires by `firesFrom`: 24 total (R4 8, R8 5, R7 4, R1 2, R3 2, R10 2, R2 1); R5, R6 and R9 have
  none. There is no `sitting` field in contract or snapshot (grep 2026-12-16): the only stored "sitting" state
  is unit `alive:'waiting'` (56) and quest `status:'todo'` (67 unclaimed), so the panel shows both, labelled
  as those fields, never an invented field. Counts per region measured 2026-12-16: units R10 1, R2 1, R3 2,
  R4 20, R5 3, R6 50, others 0; quests R1 38, R8 51, R4 3, R7 3, R6 2, R9 2, R3 1, others 0; jobs are not in
  this brief's panel list and are omitted (noted as a proposal, not silently dropped).
- **PLAN:** TDD, one rule at a time, each watched red first. (1) Extend `test/hud.test.mjs`: compile `Hud.svelte`
  with `svelte/compiler` (`generate:'server'`, `css:'injected'` so the panel styles render), assert runes mode
  and zero warnings; load the compiled module from a temp file beside the component; render every region with
  `svelte/server`. (2) `Hud.svelte` (runes `$props`, `$derived`): region header, summary stats (each count in
  its own element with its collection's `[src <name>, <age> old]` tail), unit lines (alive · model · rating ·
  full_power label), fire lines from `firesFrom`, quest counts and lines (status counts incl. sitting-todo),
  meter lines, and — for R7 only — machine lines; a zero-fire region renders no fire line at all. (3)
  `pieces/hud/server.mjs`: the compile/load/render helpers shared by test and bench (temp file created and
  removed in the component's own directory). (4) Bench: keep the format.js line count, add server render of all
  10 regions and print one JSON line with ms per region. (5) This README with measured numbers, CONTRACT ASK
  for anything the panel needs that the feed does not carry, then the commit. Panel CSS: scoped `<style>`, no
  framework, wide-screen grid with internally scrolling lists so the whole panel fits a 1707x960 viewport.
- **DONE-10/10:** (1) HTML for each of the 10 regions names every number's source and age — test asserts, per
  region, every digit-bearing text element carries `[src <name>, <age> old]` for its collection (units /
  meters / quests / machines, fires by contributing collection) and the counts equal hand tallies from the
  snapshot. (2) A region with no fires (R5, R6, R9 in the real snapshot) shows zero fire lines and no
  placeholder fire — test. (3) The component compiles with no warnings — test on `warnings` and runes metadata.
  (4) `node pieces/hud/bench.mjs` prints one JSON line `{"piece":"hud",...}` carrying server render ms per
  region — measured, quoted in this README. (5) `cd world_lab && npm ci --ignore-scripts && node --test
  "test/*.test.mjs"` passes and `python3 -m pytest -q` passes with no edit outside FILES — both run and quoted
  before the RESULT line.

## API (`format.js`)

```js
export function ageLabel(iso, nowIso)
  // '12s', '5m', '3h', '2d' — largest whole unit, never rounds up (floor).
  // 'now' when the reading is under 1 s old (or in the future: clock skew).
  // 'unknown' when iso is missing/empty/not a date, or nowIso is not a date.
  // nowIso may be an ISO string, epoch ms, or a Date.

export function compact(n)
  // 950 -> '950', 1200 -> '1.2k', 15300 -> '15k', 2400000 -> '2.4M'
  // null / undefined / NaN / non-finite -> '-'; negatives keep the sign.
  // Under 1000 the value prints as given. Scaled (k/M/B): below 10 one decimal
  // (trailing '.0' dropped: 1000 -> '1k', 1200 -> '1.2k'); from 10 a whole
  // number (15300 -> '15k'). That is what the brief's table requires.

export function sourceOf(snapshot, region)
  // The snapshot.sources entry {name, at} that fed a collection.
  // Sources in the real data are keyed by COLLECTION (see src/feed/contract.js:
  // units, meters, machines, jobs, quests) — never by region — so the second
  // argument is a collection key ('meters' | 'machines' | 'quests' | ...).
  // A region record/key is also accepted for back-compat: a region whose key
  // is also a collection key ('machines', R7) resolves to that collection;
  // any other region key has no named per-region source and yields
  // {name:'unknown', at:null}. Never invents a source.
  // Real values: meters -> {name:'vitals', ...},
  // machines -> {name:'machines feed', ...}, quests -> {name:'board (open rows)', ...}.

export function meterLine(snapshot, meterId, nowIso)
  // '<label>  <value>  <level>  [src <name>, <age> old]'
  // label = meter id humanised: underscores to spaces, first letter upper
  // ('card_parity' -> 'Card parity'). value = compact(meter.value).
  // e.g. 'Card parity  64  RED  [src vitals, 50m old]'
  // Unknown meter id throws RangeError.

export function machineLine(snapshot, machineId, nowIso)
  // '<id>  cpu <cpu_pct>%  ram <free>/<total> GB  disk <free> GB free  [src <name>, <age> old]'
  // Any null reading prints '-' (never 0, never invented):
  // cpu null -> 'cpu -'; ram both null -> 'ram -'; one-sided -> 'ram -/X GB';
  // disk null -> 'disk -'. Numbers print as recorded (one decimal, '.0' dropped).
  // e.g. 'laptop  cpu 86.7%  ram 9.2/31.7 GB  disk 175.3 GB free  [src machines feed, 4d old]'
  // Unknown machine id throws RangeError.

export function questLine(snapshot, questId, nowIso)
  // '<status>  d<difficulty>  <assignee or ->  <title>  [age <age_h>h]'
  // Title cut to 60 chars with a trailing ellipsis when longer.
  // Empty/missing assignee prints '-'; difficulty null prints 'd-';
  // age_h null prints '[age unknown]'; age_h prints as recorded + 'h'.
  // e.g. 'todo  d2  -  [D2] AUDIT-FIX tools/land.py: 1 findings  [age 4.3h]'
  // Unknown quest id throws RangeError.
```

## Component (`Hud.svelte`, Svelte 5.57 runes)

The selected-region panel, ported into the Suite by copy (Vite compiles it there; here
`server.mjs` compiles it with `generate:'server'`). Props: `{snapshot, regionId, nowIso?}`
(`nowIso` defaults to `snapshot.at`). It renders, for the one region `regionId`:

- a stat chip per count — units (working / sitting-waiting / stopped), quests (total,
  sitting-todo, claimed, blocked, done, void), meters (total, RED/AMBER/GREEN), machines,
  fires — **each number in its own element with its collection's `[src <name>, <age> old]` tail**;
- one line per unit: id, alive, model, `rating <n|->`, power (`full power` / `not full power` /
  `power unknown` from `full_power`) with the units tail;
- one line per fire from the contract's `firesFrom` (never fewer), tailed by the collection the
  fire came from; a region with no fires renders **no fire line and no placeholder** (the Fires
  count chip is 0, tailed by all four contributing sources, since the zero is derived from all);
- one line per quest (`questLine`, which carries the record's own `[age <age_h>h]`) plus the
  quests source tail, and the sitting counts: quests sitting = `status:'todo'`, units sitting =
  `alive:'waiting'` (there is no `sitting` field in the contract — see CONTRACT ASK 3);
- one line per meter (`meterLine`) and, for R7, one line per machine (`machineLine`).

Styles are scoped `<style>`, no CSS framework: stat chips and panels in auto-fit grids whose
lists scroll internally (`max-height` + `overflow:auto`), so the panel stays readable inside a
1707x960 viewport.

## Server rendering (`server.mjs`)

```js
export function compileHudSource()
  // compile(Hud.svelte, {generate:'server', css:'injected'}) ->
  // {jsCode, cssCode, warnings:[{code,message}], runes}

export async function loadHudComponent()
  // Compiles once (cached per process), writes the compiled module to a uniquely named temp
  // .mjs beside Hud.svelte so its bare 'svelte/internal/server' import and its relative
  // imports (format.js, contract.js) resolve, imports it, deletes the temp file.
  // -> {component, warnings, runes}

export async function renderHudRegion(snapshot, regionId, nowIso?)
  // await render(component, {props}) from svelte/server -> {body, head, warnings}.
  // Throws RangeError naming the id when regionId is not in snapshot.regions.

export async function renderAllHudRegions(snapshot, nowIso?)
  // -> [{regionId, body, head}] for every region, in snapshot order.
```

## Bench (measured 2026-12-16)

`node pieces/hud/bench.mjs` (from `world_lab/`) formats every meter, machine and quest of the
real snapshot 200 times (76 + 5 + 100 = 181 lines per pass, so `200 * 181 = 36200` lines), then
server-renders the panel for all 10 regions 20 times over (200 renders) and prints one JSON line:

```
{"piece":"hud","lines":36200,"ms":34,"regions":10,"server_render_ms_per_region":0.335,"compile_ms":56.494,"warnings":0,"renders":200}
{"piece":"hud","lines":36200,"ms":40,"regions":10,"server_render_ms_per_region":0.362,"compile_ms":72.295,"warnings":0,"renders":200}
{"piece":"hud","lines":36200,"ms":36,"regions":10,"server_render_ms_per_region":0.443,"compile_ms":78.725,"warnings":0,"renders":200}
```

Measured on this runner (Node v22.23.5, npm 10.9.9), three runs on 2026-12-16: server render
0.34–0.44 ms per region (200 renders of the 10-region set), one-time compile 56–79 ms with zero
warnings, text layer 34–40 ms for 36200 lines. The bench uses the snapshot's own `at` as the
reference clock, so ages are stable run to run, and it refuses to print a rate unless every
rendered region carries its name. Re-run it to get your own numbers; expect ms to vary with load.

History: the text-layer-only bench (2026-12-15, phone/Termux Node v26.13.1) printed
`{"piece":"hud","lines":36200,"ms":263}` (263/254/250 ms over three runs).

## Tests

`world_lab/test/hud.test.mjs` (node:test, on the REAL snapshot, hand-written expected strings and
tallies; reference clock fixed at the snapshot cut `2026-12-15T19:34:26Z`): 7 text-layer tests
plus 13 component tests — compile with no warnings in runes mode; every region's HTML names every
number with its source and age (every digit-bearing line carries its `[src ..., <age> old]` tail,
per-region unit/meter/quest/fire line counts equal the tallies, every stat-chip value equals its
snapshot tally tailed by its own collection, and each unit/meter/quest/machine/fire line carries
its own collection's tail); unit alive/model/rating/power lines; zero-fire regions R5/R6/R9 show
no fire line (and a synthetic RED meter in R5, and a synthetic blocked quest in R9, each make
one); quest lines with record age and sitting counts; meter/machine lines via the text layer;
injected panel styles in `head` with no CSS framework in the source; unknown region refuses with
RangeError.

```
cd world_lab && npm ci --ignore-scripts && node --test "test/*.test.mjs"
# 71 tests, all pass (2026-12-16); hud.test.mjs alone is 20/20.
```

## CONTRACT ASK

None blocking. Two naming notes for engine, recorded so a porter does not
re-derive them:

1. **Sources are per-collection, not per-region.** `snapshot.sources` keys are
   the collection names (`units`, `meters`, `machines`, `jobs`, `quests`)
   with `{name, at}` — as the brief anticipated ("use snapshot.sources and
   region.key naming as the real data has it"). There is no per-region source
   in the snapshot: meters in R1/R4/R7/R8… are all fed by `sources.meters`
   ('vitals'), machines (all R7) by `sources.machines` ('machines feed'),
   quests by `sources.quests` ('board (open rows)'). `sourceOf` therefore
   resolves by collection and returns `{name:'unknown', at:null}` for any
   region key that is not also a collection key, rather than inventing a
   per-region name. If engine later names per-region sources, `sourceOf` is
   the one place to change.
2. **Quest ages are durations, not timestamps.** A quest carries `age_h`
   (hours at cut) and no born/cut timestamp, so `questLine` prints
   `[age <age_h>h]` from the record itself and does not re-derive an age from
   `nowIso` (the parameter is accepted for a uniform HUD signature). If a live
   feed later carries a quest `at`/born time, `questLine` can switch to
   `ageLabel` without changing its output shape for whole hours.
3. **"Sitting" is not a feed field.** The brief asks for quests "(counts, sitting)", but neither
   the contract (`src/feed/contract.js:33-41`) nor the snapshot carries a `sitting` field. The
   panel therefore shows the two stored sitting states labelled as themselves: units
   `alive:'waiting'` ("Sitting (waiting)") and quests `status:'todo'` ("Quests sitting (todo)").
   If engine wants one true sitting state (e.g. a quest nobody is claimed on, or a unit idle
   beyond a threshold), it belongs in the feed, not in a piece's guess.
4. **Power is named `full_power`, and it is often null.** The brief's "power" is the contract's
   `full_power: boolean|null` (`contract.js:34`); in the snapshot it is true x4 / false x10 /
   null x63, so the panel prints `full power` / `not full power` / `power unknown` and never
   invents a level for null. A numeric power reading, if the feed later carries one, would slot
   into the same unit line.
5. **Jobs are not in this panel.** The brief lists units, fires, quests and meters; the snapshot
   also carries 239 jobs (`sources.jobs` = 'job table' with an empty `at`, so every job age
   would read `unknown` at cut). Proposal, not built here: a Jobs panel for the region (owner,
   every_s, enabled) once the jobs feed names a real read time — engine decides whether the
   panel wants it.
