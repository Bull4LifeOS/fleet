# piece: layout — the 10 regions and every unit inside its own

Fix (t_2612160713030bfd75, 2026-12-16): extreme-aspect canvases such as 5e-324 x 1e308 now positively tile instead of returning NaN-width, zero-height rects.

## STUDY note for this fix row (FIRST-GO, five parts, written before the first code edit on this row)

The kit preamble names `tools/test_study_door.py` as this note's check; as recorded below at lines 7-11 in this
file's original note, that file was already absent in this checkout on 2026-12-16, so the operative checks are
the row CHECK (`cd world_lab && npm ci --ignore-scripts && node --test "test/*.test.mjs"`), this layout test
file, and `python3 -m pytest -q`; no claim is made that the named door test passes.

- **ASKS:** Fix only the quoted defect: `layout({units: []}, {width: 5e-324, height: 1e308})` returns
  NaN-width, zero-height region rects instead of positively tiling the canvas; the quoted line is the area
  computation at `pieces/layout/layout.mjs:145`. Change only `world_lab/pieces/layout/` and
  `world_lab/test/layout.test.mjs`; every other test and piece stays as-is.
- **BEST:** Considered on 2026-12-16: (a) area-first reordering `(cells/total) * (width*height)` alone —
  rejected, because the strip quotients at `layout.mjs:120-136` still yield zero-width rects once squarify's
  `side*side` at `layout.mjs:94` underflows to 0; (b) refusing extreme-aspect canvases — rejected, because the
  row asks for positively tiling rects, not a new refusal; (c) chosen: carry integer cells through squarify,
  compare worst-aspect in log2 space, and size strips/items as cell-fractions of a canvas dimension
  (`(rowCells/remCells)*side`, `(itemCells/rowCells)*other`), which never forms `width*height` per item,
  `side*side`, or an area quotient, and matches the old squarified result on normal canvases within test
  tolerances.
- **DATA:** Reproduced 2026-12-16 with node importing `pieces/layout/layout.mjs`: the empty-units snapshot at
  5e-324 x 1e308 returned 10 regions (default R1-R10, each 1 cell) all with `w` NaN and `h` 0; the swapped
  canvas returned overlapping zero-height rects. Cause chain measured in the same session: `(1/10)*5e-324`
  underflows to 0 at `layout.mjs:145`, `worstAspect` at `layout.mjs:85-95` becomes NaN, and `0/0` at
  `layout.mjs:132` poisons widths. Existing coverage (`test/layout.test.mjs:96-115,163-188`) never combined
  empty units with extreme dimensions.
- **PLAN:** TDD: add one node test asserting finite, positive, on-canvas, cell-proportional tiling rects for
  the quoted canvas and its transpose; watch it fail on the current piece; rework `worstAspect`, `squarify`
  and `regionRects` to the cells/log/ratio form in BEST (c), keeping the public API, ordering, slot logic and
  error paths unchanged; run the layout file, the full world_lab suite and `python3 -m pytest -q`.
- **DONE-10/10:** (1) defect reproduced red before the fix; (2) new test fails on the old line and passes on
  the fix; (3) quoted canvas yields finite positive rects; (4) rects lie on the canvas and tile it (areas sum
  to width*height); (5) areas stay proportional to cells; (6) transposed extreme canvas also tiles positively;
  (7) all pre-existing layout tests unchanged and green; (8) full `node --test "test/*.test.mjs"` green;
  (9) `python3 -m pytest -q` green; (10) diff confined to `world_lab/pieces/layout/` and
  `world_lab/test/layout.test.mjs`, with this README's one-line fix note above.

STUDY-QUALITY 12-10 (stale info is poison). Sources dated; anything outside its window sits under History.

## STUDY note (FIRST-GO, five parts, written before the first code line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check; measured in this checkout on 2026-12-16:
`tools/` holds only `study_freshness_check.py` (same absence the sibling fires piece records at
`pieces/fires/README.md:7-11`). Per that precedent the note ships inside the deliverable (this file) and the
operative checks are the row CHECK, the full `node --test` suite and `python3 -m pytest -q`; no claim is made
that the named door test passes.

- **ASKS:** Build a deterministic layout piece in `world_lab/pieces/layout/`: the 10 regions as areas on a 2D
  plane (hex, treemap or force — pick by the numbers), each sized by what it holds (units + jobs + meters +
  quests), every unit placed inside its own region without overlap. Export
  `layout(snapshot, {width, height, seed}) -> {regions: [{id, x, y, w, h | polygon}], units: [{id, x, y}]}`,
  same input + seed = same output, and a delta adding one unit moves no more than its region's units (brief
  DONE WHEN 1-4). Tests for every rule, a bench printing one JSON line with the layout ms for the snapshot
  and for a 500-unit synthetic copy, and this README. No edit outside the row's FILES; a contract change
  becomes a CONTRACT ASK below, never an edit to `src/feed/` or `data/`.
- **BEST:** Picked by the numbers (measured here 2026-12-16, no layout code exists in the repo to reuse —
  searched `world_lab/` for treemap/hex/force/packing: nothing; no d3 in `package.json:14-21`, only the
  Suite's svelte/three/vite versions, which this piece does not need). Force-directed guarantees neither
  no-overlap (a soft equilibrium can end still overlapping at a border) nor append-stability (one new unit
  perturbs every unit). A pure count-proportional treemap sizes regions by holds but violates DONE WHEN 4:
  adding one unit re-areas every region, so units in other regions move. The winner is a **quantised weighted
  treemap + fixed hex slots**: holds are bucketed into cells of 16 (`ceil(weight/16)`, min 1), so region area
  is proportional to holds in 16-hold steps; on the real snapshot no region's weight is a multiple of 16
  (weights 73, 6, 86, 47, 10, 56, 29, 170, 8, 7), so adding any single unit changes no cell count, no rect,
  no slot — other regions' units are bit-identical (the quantum boundary is documented under Algorithm).
  Hex slots beat a square grid on capacity (packing density pi/(2*sqrt(3)) = 0.907 vs pi/4 = 0.785, ~15%
  more units per rect) and give organic rows; slots are precomputed from the rect alone (never from the unit
  count) and assigned in input order, which is what makes append-stability exact. Conventions follow the
  sibling pieces (role-named ESM module, bench one JSON line with `piece` first, `node:test` tests loading
  the real snapshot at module top — `pieces/fires/fires.mjs`, `pieces/fires/bench.mjs:54-68`,
  `test/fires.test.mjs`, all dated 12-15/12-16).
- **DATA:** Measured from the real snapshot (`world_lab/data/snapshot/world.json`, cut 2026-12-15T19:34:26Z)
  on 2026-12-16: 77 units, 239 jobs, 76 meters, 5 machines, 100 quests; per-region holds
  (units+jobs+meters+quests) and units: R1 73/0, R2 6/1, R3 86/2, R4 20 units of 47 holds, R5 10/3,
  R6 56 holds with 50 of the 77 units, R7 29/0, R8 170/0, R9 8/0, R10 7/1. The contract
  (`src/feed/contract.js:12-25`, 12-15) fixes the 10 region ids R1-R10 and every record's `region` field;
  `Unit` (`contract.js:33-35`) carries **no radius or position** — the radius is this piece's to declare
  (default 8, exported as `UNIT_RADIUS`, also on every output unit as `r`). Region weights are heavily
  skewed (R8 170 vs R2 6 holds; R6 units 50 vs R1 0), which is exactly why a min area per region and a
  capacity error (instead of silent overlap) are needed. Environment measured 2026-12-16: node v22.23.5,
  npm 10.9.9.
- **PLAN:** TDD, each test watched red first. (1) `layout(snapshot, {width, height, seed, radius})` —
  weights by holds per region (`regionWeights` exported), cells = `max(1, ceil(weight/16))`, rects from a
  squarified treemap over cells on the canvas (output in region order). (2) Per region, hex slots:
  spacing `2*radius+4`, row pitch `spacing*sqrt(3)/2`, alternate rows offset half a spacing, centres inset
  `radius+1.25` from every border, sorted centre-out by (distance to rect centre, row, col), each slot
  jittered by at most 1.25px per axis from a seeded integer hash of (seed, region, row, col) — the bounds
  prove no two units (same or neighbouring region) come closer than `2*radius`. (3) Assign the i-th unit
  of a region (input order) to slot i; overflow or an unknown region throws naming the region. (4) Bench:
  layout ms for the real snapshot and for a deterministic 500-unit synthetic copy (units replicated
  cyclically with renamed ids, region mix preserved), one JSON line. (5) This README with measured
  numbers, then the commit.
- **DONE-10/10:** (1) every unit inside its own region — test + gate G1. (2) no two units overlap
  (min pairwise distance >= radius sum, all pairs, not just within a region; the jitter bound proves it
  for every seed and a 20-seed sweep test pins it) — tests + gate G2. (3) same
  snapshot + seed twice = identical layout, and a different seed moves units — tests + gate G3. (4) a
  delta adding one unit (tried for every region of the real snapshot, whose weights provably cross no
  16-hold quantum; the boundary case is documented under Algorithm) moves no unit outside that
  region — test + gate G4.
  (5) bench prints one JSON line `{"piece":"layout",...}` with both ms numbers — gate G5. (6) region areas
  proportional to quantised holds and tiling the canvas — test + gate G6. (7) errors: unknown region,
  bad canvas, capacity overflow — tests + gate G7. (8) `npm ci --ignore-scripts && node --test
  "test/*.test.mjs"` passes and `python3 -m pytest -q` passes with no edit outside FILES — gates
  G8/G9a/G9b/G10/G11. Remaining: G12 this STUDY note, G13 commit.

## API

`world_lab/pieces/layout/layout.mjs`:

- `layout(snapshot, options?)` -> `{regions, units}`:
  - `options`: `{width = 1200, height = 800, seed = 0, radius = UNIT_RADIUS (8)}`. `seed` may be a number
    or a string; it only drives the per-slot jitter hash.
  - `regions`: one `{id, x, y, w, h, weight, cells}` per snapshot region, in snapshot region order (the
    contract's R1-R10 when the snapshot names none). `weight` is units+jobs+meters+quests in that region;
    `cells = max(1, ceil(weight / HOLDS_PER_CELL))`; the rects tile the canvas and each rect's area is
    proportional to its cells.
  - `units`: one `{id, region, x, y, r}` per snapshot unit, in snapshot order, `r` the radius used.
- `regionWeights(snapshot, regionIds?)` -> `Map(regionId -> holds)` counting units+jobs+meters+quests;
  exported so benches and tests measure the same sizing rule the layout uses.
- Constants: `UNIT_RADIUS` (default unit radius, 8), `HOLDS_PER_CELL` (16), `SLOT_GAP` (4, extra spacing
  beyond `2*radius` between slot neighbours), `SLOT_JITTER` (1.25, max per-axis jitter).

A region whose rect cannot fit its units at the given radius/canvas throws instead of overlapping:
enlarge `width`/`height` or pass a smaller `radius`. An unknown region id on any counted record throws.
A canvas whose lattice would exceed 4,000,000 slots also throws (shrink the canvas or enlarge the
radius) rather than generating slots without bound; `options: null` means the defaults.

## Algorithm (why the guarantees hold)

1. **Sizing.** Region area is proportional to its quantised holds: `cells = max(1, ceil(weight/16))`, laid
   out by a squarified treemap (deterministic: descending cells, ties by region order). Exact proportionality
   to the raw weight is traded for DONE WHEN 4: a raw treemap re-areas every region when one unit arrives.
   The quantum is `HOLDS_PER_CELL = 16` holds. Adding one unit changes a region's cells only if its weight
   was a positive exact multiple of 16; the real snapshot's weights (73, 6, 86, 47, 10, 56, 29, 170, 8, 7) contain
   no multiple of 16, so on the real snapshot any single-unit delta provably leaves every rect unchanged —
   the test for DONE WHEN 4 tries an added unit in all ten regions. When a delta does cross the quantum,
   that region gains a cell and the treemap rebalances (documented behaviour, not silent drift).
2. **Slots.** Per region, a hex lattice is generated from the rect alone (count-independent): neighbour
   spacing `s = 2r + 4`, row pitch `s·√3/2`, alternate rows offset `s/2`, centres inset `r + 1.25` from
   every border, sorted centre-out. Jitter per slot is bounded by 1.25px per axis, hashed from
   (seed, region, row, col) with integer ops (FNV-1a + a mulberry step — identical on every engine, no
   `Math.random`). The i-th unit of a region in input order takes slot i, so appending a unit never
   renumbers the slots of units already placed (the engine's `apply.js` appends records, so input order is
   arrival order).
3. **No overlap.** Same region: neighbours are at least `s − 2·√2·1.25 = 2r + 0.46 > 2r` apart (two jitters can shrink a
   neighbour distance by at most `2·√2·jitter` = 3.54 < the 4px gap, in any direction). Different regions: every centre stays at least `r` from its
   own rect's borders after jitter (inset `r + 1.25` minus at most 1.25), so centres across a shared border
   are at least `2r` apart, and diagonal regions are farther still. Containment is the same inset: the whole
   disc lies inside its rect.

## Bench (measured 2026-12-16, run in world_lab/ with `node pieces/layout/bench.mjs`)

```
{"piece":"layout","canvas":[1600,1200],"seed":7,"units":77,"iterations":100,"ms":1.647,"synthetic_units":500,"synthetic_ms":2.845,"snapshot":{"units":77,"jobs":239,"meters":76,"machines":5,"quests":100}}
```

`ms` and `synthetic_ms` are mean layout times over 100 layouts at a 1600x1200 canvas, seed 7 (three
consecutive runs on this shared runner: 1.6-2.5 ms for the 77-unit snapshot and 2.3-2.8 ms for the
500-unit synthetic copy). The synthetic copy replicates the snapshot's units cyclically with renamed ids
(`<id>#<copy>`), so its region mix is the snapshot's own — R6 carries ~325 of the 500. A 500-unit layout
also fits a 1200x800 canvas at the default radius (verified 2026-12-16); smaller canvases throw the
capacity error instead of overlapping.

## Tests

Every rule above has a test in `world_lab/test/layout.test.mjs` (`node --test`, the repo convention):
containment on the real snapshot, all-pairs no-overlap, determinism and seed sensitivity, single-unit
delta stability for all ten regions, area proportionality and canvas tiling, the exported sizing rule,
minimal-snapshot defaults, the radius option, and the three error paths (unknown region, bad canvas,
capacity overflow).

## CONTRACT ASK

1. The contract carries no unit radius or size (`src/feed/contract.js:33-35`), so this piece declares
   `UNIT_RADIUS = 8` and also returns it per unit as `r`. If the Suite port wants per-kind sizes, the feed
   should carry a `radius` (or the contract a kind->radius table) so every piece reads the same number
   instead of declaring its own. Engine decides.
2. Region rects are derived here from holds, but a ported Suite view may want the feed to name a layout
   version/seed per snapshot so a saved view and a fresh layout cannot silently disagree. Engine decides.
