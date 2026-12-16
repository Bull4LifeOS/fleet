# piece: picking — click picking of a unit on the instanced layer

STUDY-QUALITY 12-10 (stale info is poison). Sources dated; anything outside its window sits under History.

## STUDY note (FIRST-GO, five parts, written before the first code line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check; measured in this checkout on 2026-12-16:
`ls tools/test_study_door.py` -> absent, the same absence the fires piece records
(`world_lab/pieces/fires/README.md:7-11`). Per that precedent the note ships inside the deliverable (this file) and
the operative checks are the row CHECK, the full `node --test` suite and `python3 -m pytest -q`; no claim is made
that the named door test passes.

- **ASKS:** Build click picking as its own piece in `world_lab/pieces/picking/`: given a camera and a screen point,
  return the unit id under it, via three's Raycaster against the InstancedMesh (`instanceId`), no WebGL in the test.
  Then a cheaper path for 1,000+ units (a 2D grid or BVH over unit positions — this piece: a 2D grid over the ground
  plane with an exact ray-vs-box test per candidate) and compare both. Export `pick(scene, camera, x, y)` and
  `makePicker(positions)`. Tests for every rule in `world_lab/test/picking.test.mjs`, a bench printing one JSON line
  `{"piece": "picking", ...}` with picks per ms (raycast vs fast) at 77 and 1,000 units, and this README. No edit
  outside the row's FILES (the piece folder and its test file); a contract change becomes a CONTRACT ASK below.
- **BEST:** Reuse the pinned three (0.186.1, `world_lab/package.json:19`) exactly as the Suite would: `Raycaster.
  setFromCamera(Vector2 NDC, camera)`, `intersectObject(instancedMesh)`, nearest hit's `instanceId` — the upstream
  `webgl_instancing_raycast` flow, verified headless on 2026-12-16 (camera at (0,0,5) looking at origin, unit box at
  origin: NDC (0,0) hits instance 1 at distance 4.5; Context7 `/mrdoob/three.js` queried the same day confirms
  `setFromCamera`, `computeBoundingSphere` after `setMatrixAt`, and that InstancedMesh.raycast stamps `instanceId`).
  Sibling-piece conventions from `pieces/fires|hud|replay` (probed 2026-12-16): role-named module not index, one
  JSON bench line with `piece` first, real snapshot read via `new URL(...)`, bench guard that refuses a shrunk
  workload, README with API / Bench measured / Tests / CONTRACT ASK. The fast path mirrors the raycast geometry
  exactly (axis-aligned boxes, same half extents, nearest entry distance wins) so the two pickers can only agree;
  a sphere shortcut would disagree on edge grazes and is rejected.
- **DATA:** Real snapshot `world_lab/data/snapshot/world.json` (cut 2026-12-15T19:34:26Z, probed 2026-12-16): 77
  units with string `id` and `region`, and NO position field anywhere in the contract (`src/feed/contract.js:33-35`
  Unit typedef has no coordinates), so the piece owns its layout: `layoutForUnits` sorts units by id onto a square
  ground grid (spacing 2, box size 1, so neighbours never touch). Region counts are skewed (R6 50, R4 20; measured
  2026-12-16), which is why the layout is a flat sorted grid, not per-region blocks. Environment measured 2026-12-16:
  node v22.23.5, npm 10.9.9, `npm ci --ignore-scripts` exit 0; three 0.186.1 imports headless in node (no DOM/WebGL).
- **PLAN:** TDD, one rule at a time, each test watched red first. (1) `world_lab/test/picking.test.mjs`: exports;
  200 seeded random clicks over the real 77-unit layout agree between both pickers (and hit the projected unit);
  empty ground -> null from both; nearest-wins; pixel-mode clicks; validation (bad positions, duplicate ids);
  layout/camera/screen-point helpers; grid correctness with a cell size smaller than a box. (2) `picking.js`:
  `buildInstancedMesh(positions)` (unit boxes, matrices set, `needsUpdate`, bounding sphere computed, ids on
  `userData`), `pick`/`pickHit` (NDC or `{width, height}` pixel mode, scene-or-mesh, id or instanceId fallback),
  `makePicker(positions, {size, cellSize, near, far})` -> `{pick, pickRay, size, ids}` with a XZ grid (each unit in
  every cell its footprint overlaps; ray walked cell by cell in XZ with an exact slab test per candidate and early
  exit past the best hit), `layoutForUnits`, `cameraFor`, `screenPointFor`, `ndcFromPixels`. (3) `bench.mjs`: guard
  (agreement on generated clicks at both sizes), warmup, then timed picks per ms for raycast vs fast at 77 (real
  snapshot) and 1,000 (synthetic ids on the same layout rule). (4) This README with the measured bench line, then
  the commit. Gates in `GATES.md` in this folder.
- **DONE-10/10:** (1) Both pickers return the same id on 200 random clicks over the real snapshot layout — gate G1.
  (2) A click on empty ground returns null from both — gate G2. (3) The fast picker is at least 5x faster at 1,000
  units, or this README says why not with the numbers — gate G3. (4) `node pieces/picking/bench.mjs` (in world_lab/)
  prints one JSON line `{"piece": "picking", ...}` with picks per ms, raycast vs fast, at 77 and 1,000 — gate G4.
  (5) `npm ci --ignore-scripts && node --test "test/*.test.mjs"` passes and `python3 -m pytest -q` passes with no
  edit outside FILES — gates G6/G7/G8. Remaining gates: G5 the piece test file, G9/G10 this README, G11 the commit.

## API

Coordinates: `x, y` are normalized device coordinates (NDC, -1..1, y up) — the input three's
`Raycaster.setFromCamera` takes. Pass `{ width, height }` as the optional fifth argument to `pick` /
fourth argument to `picker.pick` to give pixel coordinates instead (top-left origin, y down). A null result
means the click hit no unit.

`world_lab/pieces/picking/picking.js`:

- `pick(scene, camera, x, y, options?)` -> the unit id (string) under the point, or `null`. `scene` may be a
  `THREE.Scene`/group containing the instanced mesh or the `InstancedMesh` itself; the mesh built by
  `buildInstancedMesh` carries its ids, and `pick` returns `ids[instanceId]`. For a mesh without ids it returns
  the numeric `instanceId`. Options: `{ width, height }` pixel mode, `{ near, far }` forwarded to the raycaster.
- `pickHit(scene, camera, x, y, options?)` -> `{ id, instanceId, distance, point }` for the nearest hit, or `null`.
- `buildInstancedMesh(positions, options?)` -> a `THREE.InstancedMesh` of unit boxes (size 1, or
  `options.size` / `options.geometry` + `options.material`) with one instance per position, in the given order.
- `makePicker(positions, options?)` -> `{ pick(camera, x, y, options?), pickRay(origin, direction), size, ids,
  cellSize, boxSize }`: the fast picker (`size` is the unit count). `positions` is `[{ id, x, y, z }]` (finite
  numbers, unique string ids; `y`/`z` default to 0).
  Options: `{ size = 1 }` box size the slab test replicates, `{ cellSize }` grid cell (auto: sized from layout
  density — `sqrt(area / n)`, floored at half a box), `{ near = 0, far = Infinity }`. `pickRay` takes plain
  `{x, y, z}` vectors (direction need not be normalized; reported distance is along the normalized ray,
  matching three).
- `layoutForUnits(units, options?)` -> `[{ id, x, y, z }]` on a centered square ground grid, units sorted by id,
  spacing 2 (or `options.spacing`), `options.cols` override. This is the piece's snapshot layout: the contract
  carries no positions, so presentation owns them.
- `cameraFor(positions, options?)` -> a `PerspectiveCamera` above the layout centre, tilted slightly off vertical,
  framing every position (`{ fov = 50, aspect = 1, margin = 1.15 }`).
- `screenPointFor(camera, position)` -> `{ x, y }` NDC of a world position (for tests, benches and previews).
- `ndcFromPixels(x, y, width, height)` -> `{ x, y }` NDC.

The fast picker replicates translation-only axis-aligned box instances (what `buildInstancedMesh` builds) and a
camera outside the boxes; rotated/scaled instances stay on the `pick` raycast path.

## Bench (measured 2026-12-16, run in world_lab/ with `node pieces/picking/bench.mjs`)

```
{"piece":"picking","sizes":{"77":{"units":77,"raycast_picks_per_ms":76.895,"fast_picks_per_ms":692.829,"speedup":9.01,"agree_clicks":400,"guard_hits":218},"1000":{"units":1000,"raycast_picks_per_ms":4.423,"fast_picks_per_ms":322.355,"speedup":72.877,"agree_clicks":400,"guard_hits":222}}}
```

At the snapshot size (77 units, real layout) the fast picker measured 9.0x the raycast pick rate; at 1,000
units 72.9x — both far past the row's 5x line (three more runs the same day measured 55x–71x at 1,000 and
6.7x–12x at 77, so the exact rate moves with machine load but the order of the gap does not). The bench refuses
to print a rate unless both pickers agree on all 400 generated clicks at that size first (218 and 222 of them
hit a unit). Why the gap grows with size: `InstancedMesh.raycast` builds a world matrix and runs the shared
geometry's 12 triangle tests for every instance on every click, so it pays per unit; the grid picker walks
only the XZ cells the ray crosses and stops past its first (nearest) hit, so it pays per cell crossed —
roughly constant as units are added at fixed density.

## Fix (phone review, 2026-12-16)

`pick`/`pickHit` refresh the found mesh node's whole ancestor chain before raycasting, so a unit under a moved
ancestor group is picked where the group put it instead of at its un-grouped local position (a click aimed at the
moved world position used to miss or pick the wrong unit).

## Tests

`world_lab/test/picking.test.mjs` covers: both pickers agreeing on 200 seeded random clicks over the real
77-unit snapshot layout (each click projected from a unit centre, plus random screen points), agreement at
1,000 units, under orbited cameras over units at varied heights, for larger boxes and an orthographic camera,
empty ground returning null from both, nearest unit winning along a ray, pixel-mode clicks, `pickHit` fields,
the instanceId fallback for meshes without ids, grid correctness when cells are smaller than a box, near/far
clipping, the layout/camera/screen-point helpers, input validation, and a unit under a moved (and a nested
moved) ancestor group being picked at its moved world position.

## CONTRACT ASK

1. The contract carries no unit positions (`src/feed/contract.js:33-35`): the world renderer needs a position
   per unit (or a layout rule) from the feed, or every consumer derives its own layout and clicks in one view
   would not mean the same unit in another. This piece derives `layoutForUnits` locally; engine decides whether
   position is feed truth. Until then `pick` and `makePicker` take positions from the caller, never from the
   snapshot.
2. `pick` returns a bare unit id; the contract notes ids are unique only per collection
   (`src/feed/contract.js:86-90`). If the Suite ever picks across collections (units, machines, quests on one
   layer), the id needs a collection prefix like the fires' `unit:<id>` form. Engine decides.

## History

- Phone review of this piece's whole diff named one defect (verified against the pinned three 0.186.1 build in
  node the same day): `pickHit` refreshed only the found mesh node's `matrixWorld`, so a unit under a group that
  moved was picked at its un-grouped local position. Fixed by refreshing the mesh's whole ancestor chain root
  first (`refreshWorldChain`), covered by two new tests that are red on the old line.
- three.js Raycaster/InstancedMesh docs via Context7 `/mrdoob/three.js` (dev-branch docs; no indexed 0.186.1 docs),
  queried 2026-12-16 — inside the FAST window (library usage: the docs of the version we run, confirmed empirically
  against the pinned 0.186.1 build in node the same day).
