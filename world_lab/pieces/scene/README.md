# piece: scene — layout+units+fires+quests composed in ONE scene, drawn only on change

The composed world view: region rects from `pieces/layout`, agent units from `pieces/units`, faults from
`pieces/fires` and the quest board from `pieces/quests`, mounted terrain-free (a flat ground plane, no
heightmap) in one `THREE.Scene` with one render-on-change loop (the `pieces/rest` controller). A contract
delta (`src/feed/apply.js`) moves the snapshot first; only the parts that delta can touch are marked dirty,
and the single frame that draws them is scheduled by one `invalidate()` — at rest nothing is scheduled and
nothing is drawn.

## STUDY note (FIRST-GO, five parts, written before the first code line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check; measured in this checkout on
2026-12-16 it is absent (the same absence the sibling pieces record). Per that precedent the note ships
inside this deliverable and the operative checks are the row CHECK, the full `node --test` suite,
`python3 -m pytest -q` and the gates in `GATES.md`; no claim is made that the named door test passes.

- **ASKS:** Build `world_lab/pieces/scene/` composing layout+units+fires+quests into one `THREE.Scene`
  with ONE draw loop: one `invalidate()` schedules a single frame; applying a `Delta` marks only the
  touched parts dirty. Bench: frames for (a) 60 s at rest (must be 0), (b) 100 deltas (frames <= deltas),
  (c) cost per frame. Tests: no frame without a change; a delta to one unit redraws once; `dispose()`
  frees every geometry/material (count before/after). No edit outside `world_lab/pieces/scene/` and
  `world_lab/test/scene.test.mjs`; a contract change goes under CONTRACT ASK below.
- **BEST:** Build on the pieces, invent no second source (measured 2026-12-16 by reading them):
  `layout(snapshot, opts)` gives region rects + unit slots on a 2D canvas (`pieces/layout/layout.mjs:225`);
  `createUnitLayer(THREE, units, positions)` is the one-instanced-mesh unit layer whose `.apply(delta)`
  rewrites only touched instances (`pieces/units/units.mjs:122,368`) and whose mesh identity is stable
  across appends, so the scene adds it once; `fireState().update(snapshot)` ages the contract's own
  `firesFrom` set (`pieces/fires/fires.mjs:130,143`, `src/feed/contract.js:102`); `questBoard(snapshot)`
  is the pure per-region board (`pieces/quests/quests.mjs:63`); `createRenderLoop`/`createManualClock`
  (`pieces/rest/rest.js:33,222`) is the coalescing zero-at-rest scheduler every scene uses. No existing
  piece composes them (zero `THREE.Scene` mounts of layout+units+fires+quests in `world_lab/`), so the
  composition — canvas-to-ground mapping, fire placement inside a region rect, the per-region quest
  marker, dirty-part marking and all disposal — is this piece's own work. DECIDED: layout dirty-marking
  is by collection (units/quests/meters/jobs can move region weights; machines cannot, they are not
  holds; a stopped unit, a non-GREEN meter, a bad machine or a blocked quest can move fires), because
  fires and layout are derived from the whole snapshot and have no delta collection of their own.
- **DATA:** Real snapshot `world_lab/data/snapshot/world.json` (cut 2026-12-15T19:34:26Z): 10 regions,
  77 units, 239 jobs, 76 meters, 5 machines, 100 quests; derived fires 24 (18 meter + 4 stopped unit +
  2 machine + 0 blocked quest). Scale bridge measured from the pieces: layout slot spacing is
  2*8+4 = 20 canvas units (`layout.mjs:236`) while a unit box is ~1 ground unit (`sizeForUnit` 0.6–1.4,
  `units.mjs:49-56`), so ground coordinates divide canvas coordinates by `UNIT_RADIUS` (8): slot spacing
  2.5, region rects 150x100 at the default 1200x800 canvas. The contract `Unit` has no position field
  (`contract.js:33-35`), so positions stay caller layout: the scene is the layout owner and moves units
  through the units piece's delta `position` override. three 0.186.1 is the pinned version
  (`world_lab/package.json:19`) and imports headless in Node; no GPU frame rate is claimed anywhere —
  bench numbers are CPU-side frame cost with a counting fake renderer.
- **PLAN:** TDD, one rule at a time, each test watched red first. (1) Pure `plan.mjs` (no THREE, no DOM):
  `dirtyPartsForDelta(delta)` collection->parts table, `groundPoint`/`groundRect` canvas->ground affine,
  `unitGroundPositions`, `firePlacements` (deterministic slots inside each fire's region rect, visual
  scale clamped — the fires piece's `size` itself stays uncapped), `questMarkers` (one marker per
  region: scale from open quests, heat from blocked/sitting), `regionColorFor`. (2) `scene.mjs`:
  `createWorldScene({snapshot, renderer, camera?, scene?, THREE?, clock?, loopEnv?, layout opts})`
  mounts four named groups (regions instanced planes, the units layer's two meshes, fires instanced
  cones, quests instanced markers) into the passed-or-created `THREE.Scene`; one `invalidate()` delegates
  to the rest loop; `applyDelta(delta)` runs the reference `applyDelta` first (a refusal changes nothing,
  schedules nothing), marks only the touched parts dirty, accumulates unit ops, and invalidates once;
  the frame flush rewrites only dirty parts (layout signature gates the fire/quest placement cascade).
  (3) `dispose()` destroys the loop, removes the groups and disposes every scene-owned
  geometry/material/instanced-mesh exactly once, idempotently; the caller's renderer and camera are
  never disposed (caller-owned). (4) `bench.mjs` on the real snapshot with a manual clock + counting
  renderer. (5) This README's measured numbers, `GATES.md`, the commit.
- **DONE-10/10:** (1) no frame without a change — 60 s at rest renders 0 (test + bench gate);
  (2) a delta to one unit redraws once and touches no quest part (test); (3) `dispose()` frees every
  geometry/material exactly once, counted before/after (test); (4) bench prints one JSON line with the
  rest-frame count, the 100-delta frame count and the per-frame CPU cost (gate); (5) full `node --test`
  suite and `python3 -m pytest -q` pass, no file outside FILES touched (gates).

## API

Pure planning (`plan.mjs`, no THREE, no DOM — unit-tested directly):

- `dirtyPartsForDelta(delta)` -> the scene parts a contract delta can touch, in canonical
  `PARTS = ['layout','units','fires','quests']` order. By collection: units -> layout+units+fires,
  quests -> layout+fires+quests, meters -> layout+fires, jobs -> layout only, machines -> fires only
  (layout weights count units+jobs+meters+quests; fires are derived, never sent). Empty ops -> `[]`;
  a malformed delta or unknown collection throws.
- `groundPoint(x, y, opts)` / `groundRect(rect, opts)` -> canvas (y-down, centred) to flat ground
  (`{x, z}` / `{cx, cz, w, d}`), canvas size defaulting to the layout default 1200x800 and the divisor
  to `DEFAULT_GROUND_SCALE` (= layout `UNIT_RADIUS` 8, so the 20-unit slot spacing reads as 2.5).
- `unitGroundPositions(layoutResult, opts)` -> `Map<id, [x, z]>` in layout order.
- `firePlacements(fires, layoutResult, opts)` -> one `{id, region, level, x, y: 0, z, scale}` per
  fire, in input order, at deterministic grid slots strictly inside the fire's region rect. A fire
  whose region has no rect throws — a fire is never silently dropped. `fireScaleFor(size)` is the
  visual clamp (`FIRE_SCALE_MAX` 3, floor 0.4); the fires piece's `size` data stays uncapped.
- `questMarkers(board, layoutResult, opts)` -> one `{region, x, y: 0, z, open, blocked,
  sittingCount, scale, heat}` per layout region: bottom-centre of the rect, scale from open quests,
  `heat` 2/1/0.5/0 for blocked/sitting/open/empty.
- `regionColorFor(regionId, index)` -> deterministic ground colour (`REGION_PALETTE`, by contract
  index, cycled).

Composition (`scene.mjs`):

```js
import { createWorldScene } from './scene.mjs';
import { createManualClock } from '../rest/rest.js'; // headless; browsers use the rAF default

const world = createWorldScene({
  snapshot,                 // contract snapshot (required)
  renderer,                 // anything with render(scene, camera); caller-owned, never disposed
  clock,                    // optional manual clock (or loopEnv for the rest loop's env)
  camera,                   // optional; a centred-above-ground perspective camera is the default
  scene,                    // optional THREE.Scene to mount into; one is created by default
  layout: { width: 1200, height: 800, seed: 0 },  // forwarded to the layout piece
  scale: 8,                 // optional canvas-per-ground divisor
});
world.invalidate();                    // the ONE invalidate: schedules the single frame
const { seq, dirty } = world.applyDelta(delta);  // reference apply, then mark touched parts dirty
world.stats();                         // {framesRendered, invalidations, coalesced, flushes, dirty}
world.dispose();                       // frees every owned geometry/material/mesh exactly once
```

- **Mounting draws nothing.** Construction builds all four groups (`regions` instanced planes,
  `units` = the unit layer's box+ring InstancedMeshes, `fires` instanced cones, `quests` instanced
  markers) into the passed-or-created scene and schedules no frame; call `invalidate()` once for the
  first draw. The loop env is validated (a host with no rAF and no injected clock/env is refused)
  and pure derivations that can refuse (layout capacity, a fire region with no rect, duplicate unit
  ids) run before any THREE object exists; groups are added to the scene last, so a refused
  construction never touches the caller's scene.
- **`applyDelta(delta)`** runs the reference `src/feed/apply.js` first, then pre-checks the two
  things that reference accepts but the unit layer refuses (an empty unit id, a non-object upsert
  value) — before anything commits, so they can never explode at flush time after the snapshot
  moved. A refusal (bad schema, seq gap, layout overflow, a fire with no rect, a malformed unit
  op) changes nothing — snapshot reference, dirty set and flush counts are untouched — and
  schedules nothing. A stray `id` inside a unit upsert value is stripped: the contract forces the
  op id, and the unit layer sees the same forced id. On success it marks only
  `dirtyPartsForDelta(delta)` dirty, accumulates the delta's unit ops, and invalidates once
  (any number of deltas before the frame coalesce into one). An empty delta advances `seq`
  but schedules no frame. The frame flush computes first and writes only dirty parts from the
  current snapshot: units (the accumulated ops through the unit layer's ranged writes, plus
  position overrides for units whose ground slot moved — and a height-only reseat when a
  rating/score delta resized a box), layout (region planes), fires (the fires piece aged on the
  new snapshot), quests (the board recomputed). Fires/quests placements cascade from a layout
  flush only when the layout signature actually changed, and the dirty set clears only when the
  flush lands.
  `stats().flushes` counts rewrites per part; `stats().dirty` lists parts still pending.
- **`dispose()`** destroys the loop, removes the four groups from the scene and disposes every
  scene-owned geometry, material and InstancedMesh exactly once; it is idempotent, and one
  throwing dispose does not stop the others. The caller's renderer, camera and scene object are
  never disposed. After disposal `invalidate()` returns false and `applyDelta` throws.
  (Buffers replaced by capacity growth inside a mesh follow the units piece: left for the
  renderer's attribute cache; `dispose()` frees the live buffers.)
- **Resync is a new scene, deliberately.** There is no `setSnapshot`: a seq gap means the caller
  fetches a fresh snapshot (the feed's rule) and builds a new world scene, disposing the old one.
- Handles exposed for tests and the Suite port: `scene`, `camera`, `renderer`, `groups`,
  `unitLayer`, `regionMesh`, `fireMesh`, `questMesh`, `snapshot` (current reference),
  `framesRendered`, `disposed`, `loopPending()`.

## Bench (measured 2026-12-16, run in world_lab/ with `node pieces/scene/bench.mjs`, node v22.23.5)

```
{"piece":"scene","units":77,"regions":10,"fires":24,"simulated_rest_ms":60000,"frames_rest_60s":0,"deltas":100,"frames_for_deltas":100,"construction_ms":19.51,"cost_per_frame_ms":1.939}
```

(a) 60 s at rest drew **0 frames** (nothing was ever scheduled). (b) 100 one-unit deltas, each
flushed by its own frame, drew **100 frames** (<= deltas; coalesced delivery draws fewer — the test
suite proves 5 deltas before one frame draw 1). (c) The CPU cost of that frame path — reference
delta apply, layout recompute, unit ranged writes, fires refresh, fake draw — was
**1.9–2.3 ms/frame** across three runs (construction 19–27 ms paid once). The renderer is a counting
fake, so this is CPU-side frame cost, never a GPU rate. The bench refuses to print if rest draws
anything, if 100 deltas draw more than 100 frames, or if the scene does not hold the whole
snapshot's units and derived fires.

## Tests

`world_lab/test/scene.test.mjs` (node:test, real three objects headless + counting fake renderer +
the rest manual clock): the dirty-part table per collection (pure), canvas->ground mapping and
every unit inside its region's ground rect, fire placements kept whole/inside/clamped (and refused
without a rect), quest markers with blocked/sitting heat, deterministic region colours; construction
mounts the four named groups and draws nothing (60 s idle = 0 scheduled frames), a passed-in
scene/camera are the drawn ones, constructor refusals (including no frame source, leaving a
passed scene untouched); five invalidations coalesce to one frame;
a one-unit delta redraws exactly once and rewrites no quest part; five deltas coalesce to one
frame; a quest delta rewrites quests+fires but no unit bodies; a refused delta (seq gap, unknown
collection) changes/shows nothing; an empty delta advances seq with no frame; a jobs delta that
moves the layout resizes region planes and repositions markers; malformed unit ops (empty id,
non-object value) refused at apply time without poisoning the next frame, a stray upsert `id`
stripped per the contract, a rating delta reseating the box height, unit remove+add end to end;
the real snapshot composes whole
(77 units, 10 regions, 24 fires); `dispose()` counts every geometry/material/instanced-mesh
dispose exactly once before/after, removes the groups, never touches the caller's renderer, and is
idempotent.

## CONTRACT ASK

1. Seq-on-snapshot / resync: the snapshot file carries no `seq`, so — exactly like the units piece —
   this scene inherits `applyDelta`'s baseline (`snap.seq ?? 0`, first live delta must be seq 1
   against a feed-stamped snapshot). The scene deliberately has no in-place `setSnapshot`: a fresh
   snapshot means a new scene. If engine wants one canonical resync entry point shared by every
   piece, that is a feed/contract decision.
2. Positions stay presentation layout (inherits the units piece's ask): the contract `Unit` has no
   position field, so the scene — as layout owner — moves units through the units piece's delta
   `position` override only. A canonical feed position, if engine ever wants one shared by every
   piece, would retire the override.
3. Quest placement is per-region, not per-quest: a quest carries no position, and many open quests
   are unassigned, so the board renders as one marker per region. If engine wants quest pins
   anchored at the assignee unit's ground slot, that anchor rule (assignee existence is not
   validated today) is a contract decision worth naming.
