# minimap: a second orthographic view of the same scene, rendered on change

A small overview the admin keeps in a corner: the same scene through a top-down
orthographic camera into a small canvas, re-rendered only when the scene changes
or the main camera frame moves. The main camera's frame is drawn as a rectangle,
and clicking the minimap answers a world focus target. No second copy of the
scene's geometry is ever built: the view renders the caller's scene object.

## FIX answer (burst_lander round 1)

Scope note (answers the burst_lander FIX, round 1, "changed files outside the
brief's FILES: world_lab/pieces/minimap/GATES.md, world_lab/pieces/minimap/README.md,
world_lab/pieces/minimap/bench.mjs, world_lab/pieces/minimap/minimap.mjs,
world_lab/pieces/minimap/view.mjs, world_lab/test/minimap.test.mjs" [burst_lander round 1]):

Why the lander sees an empty allowlist — root cause, not a scope violation:
(a) this row's brief has no `FILES:` section — it carries `## CHANGE ONLY` —
and a brief with parts but no FILES section claims no files
(`superleader/files_disjoint.py:284-286` returns `[]`); recomputed live on a
CHANGE-ONLY-shaped brief text, `files_of` returns `[]`, while the same paths
under a plain `## FILES` heading parse to the exact paths. (b) The brief's
CHANGE ONLY line names exactly this folder plus the one test file, resolved
literally in the `## FILES` block at the end of this README — those six files
and no others are this row's diff. DECIDED: keep the deliverable at those exact
CHANGE ONLY paths, touch no other file, and exclude the harness `opencode.json`
edit (left uncommitted). A test pins this note and the literal FILES block so
the answer cannot silently rot.

## FIX (phone review): `frameFromOrtho` zoomed an asymmetric frustum about the wrong point

FIXED in one line: `frameFromOrtho` divided left/right/top/bottom each by `zoom` about the
origin, so with `zoom != 1` and an asymmetric frustum — exactly what a host gets when it
copies its main camera's planes, zoom and target (the example below) — the frame rectangle
came out shifted; it now divides the frustum's half-extents by `zoom` about the frustum's
centre, the same math `THREE.OrthographicCamera.updateProjectionMatrix` applies. Test
`frameFromOrtho scales an asymmetric frustum about its centre, as THREE.OrthographicCamera
zoom does` is red on the old line and green on this one; every symmetric case (all earlier
tests and the bench) is unchanged, because a symmetric frustum has its centre on both.

## STUDY note (FIRST-GO, five parts, written before the first code line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check; measured in this checkout on
2026-12-16: `tools/` holds only `study_freshness_check.py`, so that door file is absent — the same
absence recorded by the sibling pieces (`world_lab/pieces/layout/README.md`, `world_lab/pieces/rest/README.md`).
Per that precedent the note ships inside this deliverable and the operative checks are the row CHECK,
the full `node --test` suite, `python3 -m pytest -q` and the gates in `GATES.md`; no claim is made
that the named door test passes.

- **ASKS:** Build one piece in `world_lab/pieces/minimap/` plus `world_lab/test/minimap.test.mjs`:
  pure logic (bounds, a uniform-scale projection between world XZ and minimap pixels, the camera-frame
  rectangle, click-to-focus target math, a change tracker for scene version + camera frame) in its own
  module testable with `node --test` and no DOM; a three.js view that takes the scene and the minimap
  renderer passed in, builds one top-down `OrthographicCamera` aligned to the pure projection, draws
  the frame rectangle as a line in its own annotation scene (the shared scene is never mutated), and
  renders only when something changed (dirty consumed before render, so a change raised during render
  re-dirties). Clicks bind through a duck-typed element and answer a clamped focus target. A bench
  proving minimap frames at rest = 0 on the rest piece's manual clock, wired through the rest loop.
  No edit outside the row's FILES; a contract change goes under CONTRACT ASK below, never into
  `src/feed/` or `data/`.
- **BEST:** Measured first (2026-12-16, readers over every sibling piece): no minimap, no orthographic
  camera factory, no focus/pan state and no `unproject` code exists in `world_lab/` — the only camera
  factory is `cameraFor` (perspective, `pieces/picking/picking.js:188-228`) and the only orthographic
  camera is a raw constructor call in a picking test (`test/picking.test.mjs:274-276`). The reusable
  substrates are the rest piece's render-on-change loop (`invalidate()` on a delta or camera move,
  `pieces/rest/rest.js:168-179`), picking's pixel convention (`ndcFromPixels`, pixels top-left/y-down,
  `pieces/picking/picking.js:144-150`), and the layout piece's region/unit positions as one possible
  bounds source. Two constructions for the second view were weighed for three 0.186.1: (A) one renderer,
  two scissored viewport passes over the same scene (the documented multiple-views pattern, so one GPU
  upload and one update-range consumption); (B) a second renderer on the small minimap canvas rendering
  the identical scene object (JS geometry shared once, uploaded once per WebGL context). The brief
  says "into a small canvas" kept in a corner — a separate DOM canvas — so B is the piece's shape, with
  the renderer passed in by the host so a Suite port that wants A can reuse the same pure projection
  and tracker with its own passes. A 2D-canvas redraw of layout rects was rejected: it would duplicate
  the scene's drawing logic and diverge from the real scene (fires, rings, units) instead of viewing it.
  Alignment is by construction plus proof: the orthographic frustum is derived from the same uniform
  scale the pure projection uses, the camera up is set to (0,0,-1) before `lookAt` (the canonical
  top-down pattern; the default up is parallel to a straight-down view), and a test projects world
  points through the real camera and requires the same pixels the pure math predicts.
- **DATA:** Real snapshot `world_lab/data/snapshot/world.json` (schema `b4l-world/1`, cut
  2026-12-15T19:34:26Z), counted in this checkout 2026-12-16: 10 regions, 77 units, 239 jobs, 76 meters,
  5 machines, 100 quests. The contract carries no positions or bounds (`src/feed/contract.js:13-44`),
  so bounds are the host scene's own (here: `boundsOf` over the layout piece positions, `{x, z}` with
  z from layout y). Packages: only `world_lab/package.json` (three 0.186.1 at `:19`). three API checked
  2026-12-16 via Context7 against `/mrdoob/three.js` (no 0.186.1 index is served there — current docs
  were returned; the constructor, `lookAt`/up, `render(scene, camera)` and position-attribute
  `needsUpdate` usages are also pinned by the real-three tests in this piece, which run on the pinned
  0.186.1). Known unverified point, stated in the API notes: with two WebGL contexts the units piece's
  queued buffer update ranges are consumed by whichever renderer uploads first — untested in-repo, so
  the README carries it as a host note rather than a claim.
- **PLAN:** TDD, one rule at a time, each test watched red first. (1) Pure `minimap.mjs`: `boundsOf`,
  `makeProjection` (uniform scale, letterboxed, optional pixel padding), `worldToMinimap` /
  `minimapToWorld` (exact inverses), `frameToMinimapRect`, `frameFromOrtho` (a top-down ortho spec to a
  world frame rect), `focusFromClick` (clamped by default), `sameFrame`, and
  `createChangeTracker` (scene version by reference/inequality — the apply.js boundary — plus cloned
  camera frame; starts dirty, coalesces, clones its inputs). (2) View `view.mjs`:
  `createMinimapView(THREE, {scene, renderer, bounds, size, ...})` with the injected-THREE validation
  pattern of the units piece; top-down ortho camera aligned to the projection; frame line in a separate
  annotation scene rendered second with `autoClear` restored; `setSceneVersion` / `setCameraFrame` /
  `update` / `invalidate` / `flush` (no-op returning false at rest), optional rest-loop binding,
  `focusAt` + `bindClick`, `resize`. (3) Bench on the rest manual clock with a counting fake renderer:
  scripted idle/change/coalesced/same-frame stretches, projection timing over the real snapshot units,
  one JSON line, guards throwing on any wrong count. (4) README numbers from the measured bench run,
  GATES.md, full suites, commit.
- **DONE-10/10:** (1) bounds + projection are exact inverses, uniform scale letterboxed, degenerate
  spans handled — pure tests; (2) camera-frame rectangle math from a world frame and from an ortho
  spec — pure tests; (3) click to focus target, clamped to bounds by default, unclamped on request —
  pure + view tests; (4) render count follows changes: scene-version change, frame change, force
  invalidate render once each, repeats coalesce, identical version/frame render nothing, caller-side
  mutation of a passed frame cannot dirty or corrupt the tracker — tracker + view tests; (5) the same
  scene object is rendered through the minimap's own orthographic camera, no mesh added to or copied
  from it, and real-camera projections land on the pure projection's pixels — view tests; (6) the frame
  rectangle line carries the frame's world corners at its lift, shows/hides with the frame, and the
  annotation pass restores `autoClear` — view tests; (7) at rest nothing renders: repeated `flush()`
  is a no-op and a bound rest loop over a scripted idle stretch draws 0 minimap frames — tests + bench;
  (8) bench prints one JSON line with `idle_frames: 0` — gate; (9) full `node --test "test/*.test.mjs"`
  and `python3 -m pytest -q` pass, no file outside FILES touched — gates; (10) this STUDY note, API,
  measured bench numbers, CONTRACT ASK and GATES.md ship in the piece — gates.

## API

Pure logic (`pieces/minimap/minimap.mjs`, no three, no DOM):

```js
boundsOf(points, { margin = 0 })            // [{x, z}] -> {minX, maxX, minZ, maxZ}; empty refused
makeProjection(bounds, size, { padding = 0 })
  // -> {bounds, width, height, padding, scale, offsetX, offsetY}
  // one uniform scale, centred (letterboxed); worldToMinimap/minimapToWorld are exact inverses
worldToMinimap(projection, {x, z})          // -> {px, py}
minimapToWorld(projection, {px, py})        // -> {x, z} (unclamped inverse)
focusFromClick(projection, {px, py}, { clamp = true })
  // -> {x, z} click-to-focus target, clamped into the bounds unless clamp:false
frameToMinimapRect(projection, frame)       // frame {minX, maxX, minZ, maxZ} -> {x, y, w, h} pixels, unclamped
frameFromOrtho({target, left, right, top, bottom, zoom = 1})
  // a top-down orthographic camera spec -> its world frame rectangle; zoom
  // scales the frustum's half-extents about its centre, as three.js does
sameFrame(a, b)                             // frames (or null) equal by value
createChangeTracker()                       // {dirty, sceneVersion, frame, setSceneVersion,
                                            //  setCameraFrame, update, invalidate, consume, stats}
```

The tracker compares the scene version by identity — a fresh snapshot object from `src/feed/apply.js`
(or a numeric seq) — and clones every camera frame it is handed, so caller-side mutation can neither
corrupt the stored frame nor fake a change. It starts dirty; `consume()` takes the flag before a
render runs, so a change raised during render queues the next one.

Three view (`pieces/minimap/view.mjs`, THREE/scene/renderer injected, units-piece pattern):

```js
import * as THREE from 'three';
import { createMinimapView } from './view.mjs';
import { createRenderLoop, browserEnv } from '../rest/rest.js';

const minimapRenderer = new THREE.WebGLRenderer({ canvas: minimapCanvas });
minimapRenderer.setSize(240, 160, false);   // the host sizes its renderer to `size`
let view;
const loop = createRenderLoop({
  render: () => { mainRenderer.render(scene, mainCamera); view.flush(); },
  ...browserEnv({ element: mainCanvas }),
});
view = createMinimapView(THREE, {
  scene,                       // the host's scene object, rendered as-is — never cloned or mutated
  renderer: minimapRenderer,
  bounds: boundsOf(layoutPoints),
  size: { width: 240, height: 160 },
  padding: 8,
  loop,                        // optional rest loop: dirty-raising calls invalidate it
  onFocus: (t) => mainTarget.set(t.x, 0, t.z),   // move the main camera here
  // frameLift,               // rectangle height above ground (default max(0.5, 1% of span))
});
view.invalidate();                                  // request the first draw
view.update({ sceneVersion: nextSnapshot });        // a delta landed (identity change)
view.setCameraFrame(frameFromOrtho({                // the main camera moved
  target: { x: mainTarget.x, z: mainTarget.z },
  left: mainCamera.left, right: mainCamera.right,
  top: mainCamera.top, bottom: mainCamera.bottom, zoom: mainCamera.zoom,
}));
view.bindClick(minimapCanvas);                      // returns the detach function
view.resize({ width: 320, height: 200 });           // rebuilds projection + frustum, one redraw
view.flush();        // draw if changed (false at rest — touches nothing)
view.renders; view.dirty; view.frame; view.sceneVersion; view.projection; view.stats();
view.camera; view.frameLine;   // the ortho camera; restyle the rectangle via frameLine.material
```

Guarantees and host notes:

- **No second copy of the scene.** The view stores the passed scene and calls
  `renderer.render(scene, camera)` on that identical object through its own top-down
  `OrthographicCamera` (up set to (0,0,-1) before `lookAt`, frustum derived from the pure
  projection's scale). A test proves the main scene's children are unchanged and that world
  points projected through the real camera land on the pure projection's pixels. The frame
  rectangle is a `LineLoop` in the view's own annotation scene, rendered second in the same
  pass with `autoClear` held off and restored — the shared scene is never mutated, so the
  main view can never show the rectangle.
- **Rendered only on change.** Initial dirty, a scene-version change, a camera-frame change,
  a resize, and explicit `invalidate()` each queue a redraw; repeats of the same version or
  frame values queue nothing, and any burst before a flush coalesces into one render (plus
  the frame pass when a frame is set). Bound to a rest loop, the scheduling is the loop's:
  idle time draws zero minimap frames (bench below). A click alone does not redraw — the
  host moves its main camera and reports the new frame, which is the change that redraws.
  "Scene change" is contractual: the host reports a new version (snapshot identity or seq)
  after its delta; mutating the shared scene in place under the same version does not dirty
  the minimap unless the host also calls `setSceneVersion`/`update` with a new version or
  `invalidate()`. Construction does not notify a bound loop — the host asks for the first
  draw with `invalidate()` (as in the example), so a bound loop stays at zero frames until
  then, exactly like an unbound view stays clean after its first flush.
- **Click to focus.** `focusAt(px, py)` / `bindClick(element)` answer the clamped world
  target and report it to `onFocus`. `bindClick` accepts any element with
  `addEventListener`/`removeEventListener`/`getBoundingClientRect` and maps client
  coordinates through the element rect into canvas pixels, so CSS size may differ from
  canvas size.
- **Ownership.** The host creates the small canvas, sizes its minimap renderer to `size`,
  positions the canvas in the corner, and owns the main camera. The view owns only its
  ortho camera, annotation scene, tracker and line geometry.
- **Tilted main cameras are schematic.** `frameFromOrtho` is exact for a top-down ortho
  main camera (centre ± frustum extents, where the centre is the target's {x, z} plus the
  frustum centre and zoom shrinks the extents about it — see the FIX note above). For a
  tilted perspective main camera the true ground footprint is a projected quadrilateral,
  not a rectangle; pass the schematic
  centre-and-extents rect (or compute your own four corners and pass their bounds) — the
  minimap draws whatever frame rect it is given, honestly labelled as that rect.
- **Two WebGL contexts (host note, unverified in-repo).** With a second renderer the JS
  scene objects are still shared once, but each GL context uploads its own GPU buffers,
  and the units piece's queued buffer update ranges are consumed by the first context to
  upload — an interaction no in-repo test exercises with a real GL context (the bench and
  tests use a counting fake renderer and real headless three cameras/geometry; no
  `WebGLRenderer` is instantiated anywhere in `world_lab/`). A Suite port that wants a
  single GL context can reuse this piece's pure projection and tracker with scissored
  viewport passes on its main renderer instead; the view's renderer seam is exactly that
  `render(scene, camera)` call.

## Bench (measured)

`bench.mjs` lays the real snapshot out with the layout piece (77 units), derives bounds with
`boundsOf`, times the pure projection over those units (2000 reps), then drives the view
through a real rest loop on the manual clock with a counting fake renderer in a scripted
60 s scenario: 20 s idle, initial draw, 10 s idle, one coalesced burst (scene version,
camera frame, scene version), identical repeats, a centre click whose focus moves the
frame, idle to exactly 60 s. Measured 2026-12-16 (node v22, this runner; the timing field
varies run to run, the counts are exact):

```
{"piece":"minimap","idle_frames":0,"frames_rendered":3,"renders":3,"renderer_passes":5,"simulated_ms":60000,"scene_changes":2,"frame_changes":2,"units":77,"projection_ms_per_1000_points":0.148,"focus":{"x":707.614,"z":428.874}}
```

3 renders in 60 s: the initial draw, the one coalesced burst, and the focus frame move.
5 renderer passes = those three scene passes plus the two frame-rectangle passes (the
initial draw had no frame set). The other ~60 s, including every idle stretch, drew
nothing. Projection timing is the pure math over real points: about 0.15 ms per 1000
point projections in the measured run above (0.477 ms on the first runner; the field
varies run to run, the counts are exact).

## Tests

`world_lab/test/minimap.test.mjs` (node:test, real three headless, counting fake renderer,
real rest loop on the manual clock, real snapshot through the layout piece): bounds and
margin; projection hand numbers, exact inverse round-trips, degenerate point/line bounds,
refusals; frame rectangle and ortho-spec math; click-to-focus clamping on/off; tracker
start-dirty, version/frame change detection, input cloning, atomic refused updates;
the view rendering the identical scene object through its own ortho camera with no
added children; real-camera projections matching the pure pixels; flush-at-rest no-op;
render counts following changes and coalescing; frame-line geometry, lift, visibility
and re-upload; annotation pass order, `autoClear` restore including on annotation-pass
failure, a change raised during render not lost; `focusAt`/`onFocus`/
`bindClick` (rect-ratio scaling, detach); resize rebuilding projection and frustum;
a bound rest loop drawing 0 frames over 60 s idle and one per change; constructor
refusals; a throwing renderer propagating with the dirty flag consumed; refused frames
keeping prior state; every real layout unit projecting inside a 240x160 minimap; and
(round 2) the burst_lander round 1 FIX scope note with its literal FILES block.

## CONTRACT ASK

None. The piece needs no feed change: world bounds and positions are the host scene's
own (an input here, derived in the bench/tests from the layout piece, since the contract
carries no positions), the focus target and camera frame are view-local, and "the scene
changed" reuses the existing snapshot-identity/`seq` boundary from `src/feed/apply.js`.
If engine later puts canonical world bounds in the contract, hosts can pass those bounds
in unchanged — no minimap code change would be needed.

## FILES

world_lab/pieces/minimap/minimap.mjs
world_lab/pieces/minimap/view.mjs
world_lab/pieces/minimap/bench.mjs
world_lab/pieces/minimap/README.md
world_lab/pieces/minimap/GATES.md
world_lab/test/minimap.test.mjs
