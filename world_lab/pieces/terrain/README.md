# piece: terrain — hex ground for the 10 regions, borders, and roads between regions that share work

STUDY-QUALITY 12-10 (stale info is poison). Sources dated; anything outside its window sits under History.

## STUDY note (FIRST-GO, five parts, written before the first code line of this row)

- **ASKS:** Build ONE piece in `world_lab/pieces/terrain/` (+ `world_lab/test/terrain.test.mjs`): a
  deterministic hex terrain per region from `pieces/layout` positions (same input → same mesh,
  seeded), region borders, and roads between regions that share work (edges from the snapshot: rows
  whose owner sits in one region and whose subject sits in another; none → no road). One
  InstancedMesh (or merged BufferGeometry) for all hexes; bench target 1–3 draw calls and build
  under 50 ms on the snapshot. At rest the piece draws NOTHING (no rAF loop without a pending
  change), proved in the bench. Pure logic testable with `node --test` and no DOM; the three.js
  part takes its dependencies (THREE, and optionally a scene) passed in. Never edit `src/feed/` or
  `data/`; a needed contract change goes below as CONTRACT ASK. Every existing piece/test stays green.
- **BEST:** Picked by the numbers (measured here 2026-12-16 against the sibling pieces, which this
  piece builds on rather than redoing). (a) *Hex count*: the DONE WHEN pins it to the unit count —
  `max(7, 3 × units)` — over filling each rect at a fixed hex size, which would size ground by
  holds instead: R8 holds the most (170) but has 0 units, so fixed-size filling makes the emptiest
  region the largest ground, and the count stops being a function of units at all. The 7 floor
  (centre + six neighbours) is the minimum patch that still satisfies "every region has a patch"
  for the four zero-unit regions. (b) *Meshes*: one InstancedMesh for all hexes (the `units`
  piece's pattern: one mesh = one draw call, buffers readable headless), one hand-built merged
  ribbon BufferGeometry for all roads, one LineSegments for all borders = 3 draw calls total.
  Per-hex meshes would be one draw call each; a displaced PlaneGeometry heightfield is not hex
  tiles and has no precedent here; line roads are 1px debug strokes in WebGL. (c) *Roads*: the
  snapshot has no subject-region field, so edges come from the only two joins it supports —
  job owner → unit region vs job region, quest assignee → unit region vs quest region (see DATA).
- **DATA:** Measured from the real snapshot (`world_lab/data/snapshot/world.json`, cut
  2026-12-15T19:34:26Z) on 2026-12-16: 77 units, 239 jobs, 76 meters, 5 machines, 100 quests.
  Units per region: R1 0, R2 1, R3 2, R4 20, R5 3, R6 50, R7 0, R8 0, R9 0, R10 1 — so the patch
  sizes are 7, 7, 7, 60, 9, 150, 7, 7, 7, 7 = 268 hexes. Cross-region rows: 161 of 239 jobs (owner
  region ≠ job region) and 57 of 100 quests (assignee region ≠ quest region; the other 43 quests
  are unassigned), joining 18 distinct region pairs with 218 shared rows in total (heaviest
  R10–R8 with 81). Region rects/positions are NOT in the snapshot or contract — they come from
  `pieces/layout/layout.mjs` (quantised-holds treemap + hex unit slots), which this piece calls
  instead of re-deriving. Contract regions R1–R10 are fixed at `src/feed/contract.js:13-24`;
  `Job.owner` and `Quest.assignee` name unit ids (`contract.js:36,40-41`). Environment measured
  2026-12-16: node v22.x, three 0.186.1 pinned in `world_lab/package.json`.
- **PLAN:** TDD, tests watched red first (module-not-found), then: (1) pure `buildTerrain(snapshot,
  {width, height, seed, hexRadius, unitRadius})` in `terrain.mjs` — layout rects, per-region patch
  (centre-out pointy-top lattice, radius shrunk 0.85× until the desired count fits the rect,
  seeded-integer elevations), borders from the rects, roads from the two joins above with exact
  shared-row weights. (2) `createTerrainLayer(THREE, terrain, {scene?, roadWidth?})` — injected
  THREE (the `units` piece's pattern), one InstancedMesh of hexagonal prisms, one merged road
  ribbon mesh, one border LineSegments; returns meshes + `count`/`drawCalls`/`dispose`, accepts an
  optional scene to add them to, and owns no loop (the host redraws via `pieces/rest`). (3) Bench:
  pure build + layer construction ms, structural draw calls and tris from a headless Scene, and a
  counting `requestAnimationFrame` proving 0 frames scheduled at rest. (4) This README with the
  measured numbers, GATES.md, full suite green, commit.
- **DONE-10/10:** (1) determinism — two builds deep-equal, different seed changes elevations
  (tests + G1). (2) every region has a patch inside its own rect (test + G2). (3) roads only
  between regions sharing a row, exact jobs/quests/shared weights against an independent test-side
  oracle, and no shared row → no road (tests + G3). (4) hex count per region from its unit count,
  exact formula incl. the zero-unit floor (test + G4). (5) one InstancedMesh for all hexes, ≤3
  draw calls (test + G5). (6) bench one JSON line, construction < 50 ms (G6). (7) at rest: no loop,
  0 frames scheduled (test + bench, G7). (8) borders: 4 edges per region matching the rect
  (test + G8). (9) full `node --test` suite + `python3 -m pytest -q` green, nothing outside the
  row's files changed (G9–G12). (10) this STUDY note + commit (G13/G14).

## What it builds on

- `pieces/layout/layout.mjs` — region rects (quantised-holds treemap) and the seeded-determinism
  convention; terrain never re-derives positions, it lays hexes inside layout's rects.
- `pieces/units/units.mjs` — the injected-THREE layer pattern (buffers without a renderer),
  white material + instanceColor, scratch compose objects.
- `pieces/rest/rest.js` — the host-side redraw loop this piece deliberately does NOT own:
  static terrain is built once and redrawn only when the host invalidates.
- `src/feed/contract.js` — region ids and the Unit/Job/Quest shapes (read-only; see CONTRACT ASK).

## API

`world_lab/pieces/terrain/terrain.mjs`:

- `buildTerrain(snapshot, options?)` — pure, no DOM, no three:
  - `options`: `{width = 1200, height = 800, seed = 0, hexRadius = DEFAULT_HEX_RADIUS (28),
    unitRadius}`. `width`/`height`/`seed`/`unitRadius` forward to `layout()` (`unitRadius` is
    layout's `radius`); `hexRadius` caps the starting hex size before per-region shrink-to-fit.
  - `regions`: one entry per layout region, in layout order — the layout rect (`id, x, y, w, h,
    weight, cells`) plus `units` (unit count in the region), `hexes`/`hexCount` (patch size =
    `hexCountForUnitCount(units)`), `hexRadius` (the radius that fit) and `centre` (patch centre,
    the mean of its hex centres; road endpoints).
  - `hexes`: `{id, region, x, y, row, col, radius, elevation, height, kind}` in region order,
    centre-out within a region. `elevation` ∈ [0, 1) from the seeded hash; `height` = 0.5 +
    elevation × 7.5; `kind` is `low`/`mid`/`high` by elevation band. Centres are inset one radius
    from every rect border, so a whole hex sits inside its region.
  - `roads`: `{a, b, shared, jobs, quests, from, to, heightFrom, heightTo}`, sorted by region
    order (`a` before `b` in snapshot region order). Only pairs a row actually crosses appear:
    a job crosses when its owner's unit region differs from the job's region, a quest when its
    assignee's unit region differs from the quest's region. Empty/unknown owner or assignee and
    same-region rows draw no road. `from`/`to` are the two
    patch centres; `heightFrom`/`heightTo` are the ground heights of the nearest hexes there.
  - `borders`: four `{region, x1, y1, x2, y2}` edges per region matching its rect, closing at
    the four corners.
  - Unknown region on any counted record, a bad canvas, a non-positive `hexRadius`, an absurd
    hex lattice (tiny `hexRadius` on a big canvas, estimated before generation), or a
    non-array `jobs`/`quests` throws naming the cause; a region whose rect cannot fit its patch
    even shrunk throws instead of spilling into a neighbour.
- `hexCountForUnitCount(unitCount)` -> `max(MIN_PATCH_HEXES, unitCount * HEXES_PER_UNIT)`;
  throws on a negative or non-integer count.
- `createTerrainLayer(THREE, terrain, options?)` — the three.js part; buffers only, no renderer,
  no loop:
  - `options`: `{scene, roadWidth = ROAD_WIDTH (4)}`. When `scene` is passed it must have `add`
    and receives every built object; otherwise the caller adds `mesh`/`roads`/`borders`.
  - returns `{mesh, roads, borders, objects, count, drawCalls, dispose}`: `mesh` is the ONE
    InstancedMesh holding every hex (hexagonal prism, per-instance scale/colour; null when there
    are no hexes), `roads` the ONE merged ribbon Mesh (6 vertices per road, vertex-coloured by
    shared weight, lifted above the end hexes; null when there are no roads), `borders` the ONE
    LineSegments at ground level (null when there are no borders). `drawCalls` counts those
    renderable objects. 2D terrain `(x, y)` maps to 3D `(x, height, y)`. `dispose()` releases
    the built geometries/materials and is idempotent. The host owns scheduling (pieces/rest):
    this layer never schedules a frame, so at rest it draws nothing.
- Constants: `HEXES_PER_UNIT` (3), `MIN_PATCH_HEXES` (7), `DEFAULT_HEX_RADIUS` (28),
  `TERRAIN_COLORS` (kind → hex colour, frozen), `ROAD_WIDTH` (4).

## Bench (measured 2026-12-16, run in world_lab/ with `node pieces/terrain/bench.mjs`)

```
{"piece":"terrain","canvas":[1600,1200],"seed":7,"regions":10,"hexes":268,"roads":18,"borders":40,"draw_calls":3,"tris":6468,"iterations":20,"build_ms":1.772,"layer_ms":1.147,"construction_ms":2.919,"frames_scheduled":0,"snapshot":{"units":77,"jobs":239,"meters":76,"machines":5,"quests":100}}
```

`build_ms`/`layer_ms`/`construction_ms` are means over 20 fresh pure builds + layer builds at a
1600×1200 canvas, seed 7 (three consecutive runs on this shared runner: construction 2.8–2.9 ms,
far under the 50 ms target). `draw_calls` is structural, counted by traversing a headless
`THREE.Scene`: 1 InstancedMesh (268 hexes) + 1 merged road mesh (18 roads) + 1 border
LineSegments (40 edges) = 3, inside the 1–3 target; `tris` counts the instanced prism triangles
plus the road ribbons (6,468). `frames_scheduled` is measured with a counting
`requestAnimationFrame` installed during construction: 0 — the piece owns no loop and a renderer
is never invoked, so at rest it draws nothing (the host redraws on invalidation via pieces/rest).
The bench throws rather than print if two builds differ, if counts disagree, or if draw calls
leave the 1–3 range.

## Tests

Every rule above has a test in `world_lab/test/terrain.test.mjs` (`node --test`, the repo
convention): determinism and seed sensitivity, a patch in every region inside its rect, the exact
hex-count-from-unit-count formula (including the zero-unit floor), roads against an independent
snapshot oracle plus the no-shared-row case, borders closing on the rect corners, minimal-snapshot
and error paths, the one-InstancedMesh/merged-roads/borders layer with scene-traversal draw-call
agreement, prism orientation, the no-frame-scheduled at-rest proof, and the optional-scene handoff.

## CONTRACT ASK

1. Roads are derived here by joining `Job.owner` / `Quest.assignee` unit ids to units and
   comparing regions, because no row carries a subject region (`src/feed/contract.js:36,40-41`).
   If the feed carried an explicit subject region per row, roads would not depend on the join
   surviving a snapshot cut (an owner id that no longer resolves silently draws no road — correct
   today, but a guess tomorrow). Engine decides.
2. Terrain inherits layout's canvas/seed: the feed names no canonical layout version, so a Suite
   port must pin the same `{width, height, seed, unitRadius}` for terrain, units and roads or the
   ground and the units standing on it can silently disagree. (Same ask as pieces/layout; engine
   decides.)

## History

- Fixed: `createTerrainLayer` crashed with a RangeError on about one million roads (phone-review
  row t_261216081230920b48) because the road-weight normaliser spread every road's shared count as
  `Math.max` arguments, which hits the engine's call-argument limit past ~125k-200k roads
  (measured) and killed the whole layer; it now folds the same maximum in a loop, so the
  heaviest-count normalisation is bit-identical and any road count builds its ribbons.
- 2026-12-16 v1 (row t_261216031557536967, fleet main c4b1d6aa732d): the piece as first built —
  seeded hex terrain per region, region borders and roads between regions that share work, with
  the measured numbers in STUDY note, Bench and Tests above.
