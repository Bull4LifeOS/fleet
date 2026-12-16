# piece: camera — steer grammar (keyboard, wheel, focus a region)

## STUDY note (FIRST-GO, five parts)

- **ASKS:** The admin steers the world like a strategy game. Build `world_lab/pieces/camera/camera.mjs` as pure math:
  pan, zoom limits, orbit limits, `focus(region)` with an eased path of N steps, a keyboard map (WASD/arrows,
  `+`/`-`, `1`-`0` = regions R1-R10), and wheel zoom about the cursor point. Render only during a move; the end
  of a move stops frames. Ship `bench.mjs`, this README (measured numbers, one bench JSON line), `GATES.md`, and
  `world_lab/test/camera.test.mjs`. Keep every existing piece, `src/feed/`, `data/` and test untouched.
- **BEST:** Build on the pieces already here, never redo them (probed 2026-12-16): framing math from picking's
  `cameraFor` (fov 50, margin 1.15, tilt off vertical, fit distance from bounding sphere —
  `pieces/picking/picking.js:188-228`); region rects from layout (`pieces/layout/layout.mjs:225-284`, rects
  `{id,x,y,w,h}` tiling a 1200x800 canvas); render-on-demand from rest (`invalidate()` for a one-frame move,
  `setAnimating()` for a finite tween — `pieces/rest/rest.js:168-194`); validation idiom (`TypeError` for wrong
  type, `RangeError` for out of range — `pieces/picking/picking.js:32-43`). No OrbitControls exists in this repo
  and none is added: the pure core owns spherical-orbit state and math, the three.js part `applyToCamera` takes a
  camera passed in (duck-typed, as picking duck-types cameras), headless like the sibling tests. A wheel/pan/key
  move cancels an in-flight focus plan and replans from the current interpolated state.
- **DATA:** Real snapshot `data/snapshot/world.json` (schema `b4l-world/1`, cut 2026-12-15T19:34:26Z, probed
  2026-12-16): 10 regions R1-R10, 77 units, 239 jobs, 76 meters, 5 machines, 100 quests. The contract carries
  region ids only, no geometry (`src/feed/contract.js:13-25`), and units carry no positions
  (`src/feed/contract.js:33-35`), so rects come from the layout piece (same width/height/seed as the renderer)
  and the layout rect's `y` maps to the ground plane's `z` (documented in the API) — see CONTRACT ASK. Node
  v22.23.5, three 0.186.1 (pinned in `world_lab/package.json`), `npm ci --ignore-scripts` clean 2026-12-16.
- **PLAN:** TDD, one rule at a time, red first. (1) This note, then `test/camera.test.mjs`: limits and clamps,
  exact focus-path endpoints, key map, wheel-about-cursor anchor invariance (checked with a real three
  PerspectiveCamera and picking's `screenPointFor`), rest-loop frame counts (N steps = N frames, then 0 at rest),
  and the real snapshot through layout rects. (2) `camera.mjs`: spherical state `{target, azimuth, polar, radius}`,
  `createCameraState`/`clampState`, pan (world and view-relative, diagonal-normalized for held keys), orbit with
  azimuth wrap and polar clamp, zoom with clamped factor, wheel zoom about the cursor on the target plane,
  eased focus plans (radius in log space, azimuth shortest arc, endpoints exact), `applyToCamera`, and
  `createCameraController` wiring moves to an injected rest loop. (3) `bench.mjs` with guards before any rate
  prints. (4) Measured numbers here, then the commit. Gates in `GATES.md` in this folder.
- **DONE-10/10:** Limits hold on every op (zoom radius, orbit polar, azimuth wrap, target bounds) — test + G1.
  A focus path ends exactly on the region at step N and starts exactly at the current pose — test + G2. The key
  map covers WASD/arrows, `+`/`-`, `1`-`0` to R1-R10 — test + G3. Wheel zoom keeps the cursor anchor's screen
  point fixed — test + G4. One focus move renders exactly its N frames through the rest loop, then 0 at rest —
  test + G5 and bench gate G6. The whole `node --test "test/*.test.mjs"` suite and `python3 -m pytest -q` pass
  with no edit outside FILES — gates G8/G9/G10.

### Fix study: `zoomAtCursor` at the exact centre ignores `planeY`

- **ASKS:** Fix only the phone-review defect: at `ndc {x:0,y:0}` with an explicit `planeY` different from the target's y, zoom must preserve the plane anchor instead of returning the target unchanged.
- **BEST:** Keep the existing anchor math (`camera.mjs` ray-to-plane intersection and clamped-radius ratio) and only guard the centre shortcut on the plane passing through the target, so the default centre case stays bit-identical.
- **DATA:** Brief case target (0,0,0), azimuth 0, polar 0.65, radius 20, factor 2, `planeY` 10: anchor (0,10,7.602044), expected target (0,5,3.801022) at radius 10; current code returns the unchanged target because the centre return runs before `planeY` is read.
- **PLAN:** Add a red node test for that case (plus explicit `planeY` equal to target y staying bit-identical and an invalid `planeY` at centre throwing), then resolve `planeY` before the centre shortcut and guard it on `planeY === target.y`; say what was fixed in one line in this README and correct the `zoomAtCursor` doc comment and API bullet.
- **DONE-10/10:** New test fails on the old line and passes on the fix; every other camera and world_lab test stays green; no file outside this piece and its test changes.

## API

`world_lab/pieces/camera/camera.mjs` imports nothing (no three, no DOM) and never mutates a
state it is handed: every operation returns a new frozen state. Validation follows the
sibling idiom — `TypeError` for a wrong type or non-finite number, `RangeError` for a value
out of its allowed range.

**State.** `{ target: {x, y, z}, azimuth, polar, radius }` — a spherical orbit around the
target. The camera sits at `target + radius * (sin(polar)*sin(azimuth), cos(polar),
sin(polar)*cos(azimuth))`; azimuth 0 is +z looking toward -z, polar is measured from
overhead. Defaults (`createCameraState()`): target origin, azimuth 0, polar 0.65, radius 20.

- `createCameraState({target, azimuth, polar, radius, limits}?)` -> clamped frozen state.
- `clampState(state, limits?)` -> azimuth wrapped to [-pi, pi), polar/radius clamped,
  target clamped into `limits.bounds` when given.
- `cloneState(state)` -> frozen copy with azimuth wrapped, numbers otherwise exact.
- `cameraPosition(state)` -> the camera's world `{x, y, z}`.
- `normalizeLimits(limits?)` -> frozen `{minRadius, maxRadius, minPolar, maxPolar, bounds}`.
  Defaults are radius [1, 10000], polar [0.15, 1.4] rad (off overhead, off the horizon),
  bounds null (unbounded). `bounds` is `{minX, maxX, minZ, maxZ}`, all four required.

**Steering.**

- `panByWorld(state, dx, dz, opts?)` — move the target on the ground plane.
- `panByView(state, {forward, right}, opts?)` — move the target relative to the view:
  forward is away from the camera along its ground heading (W), right is screen-right (D),
  both rotating with the azimuth.
- `orbitBy(state, dAzimuth, dPolar, opts?)` — azimuth wraps through +-pi; polar clamps.
- `zoomBy(state, factor, opts?)` — radius / factor, clamped to the zoom limits.
  factor > 1 zooms in.
- `zoomAtCursor(state, factor, ndc, opts?)` — zoom about a cursor point in NDC (y up, as
  picking takes). The ground point under the cursor stays under it, including when the zoom
  limit clamps the radius (the clamped ratio is used); at the exact centre on the target's
  own plane the target is returned bit-identical, while an explicit `planeY` away from the
  target anchors on that plane; if the cursor ray misses the plane `y = opts.planeY`
  (default the target's y) it falls back to zooming about the target. Options:
  `{fov = 50, aspect = 1, planeY = target.y, limits}`.
  When target bounds are set they clamp after the anchor shift and can break the anchor —
  no pose both keeps the anchor and stays in bounds.
  Fix: `zoomAtCursor` at the exact centre now honours an explicit `planeY` away from the target instead of ignoring it.
- `factorForWheel(deltaY, opts?)` / `wheelZoom(state, deltaY, ndc, opts?)` — wheel deltas
  normalized by DOM mode (0 pixels, 1 lines x16, 2 pages x800) into
  `exp(-delta * zoomSpeed)`, zoomSpeed default 0.0015; scroll up zooms in.

**Focus.**

- `poseForRegion(region, opts?)` -> `{target, radius}`. A layout rect `{x, y, w, h}` maps to
  centre `(x + w/2, 0, y + h/2)` — rect y becomes ground-plane z — with the radius fitted to
  the rect's bounding sphere (`fitRadius(radius, {fov = 50, aspect = 1, margin = 1.15})`,
  picking's formula). Explicit bounds `{minX, maxX, minZ, maxZ}` work the same way; a pose
  `{target, radius}` passes through; a region id string resolves through `opts.regions`
  (array of rects, a Map, or an object keyed by id) and refuses unknown ids.
- `planFocus(fromState, region, {steps = 30, ease, regions, fov, aspect, margin, azimuth,
  polar, limits}?)` -> a plan `{from, to, steps, at(i), next(), current(), cancel(), done,
  cancelled, index}`. `at(0)` is exactly the clamped start and `at(steps)` exactly the
  clamped goal. Radius interpolates in log space, azimuth by the shortest arc, target and
  polar linearly; the ease defaults to `easeInOutCubic` (`linear` and `easeOutCubic` are
  exported, or pass a function). The goal keeps the start's azimuth/polar unless
  `azimuth`/`polar` options (or a full goal state) say otherwise.
- `interpolateState(from, to, t, ease?)` — one pose at parameter t in [0, 1], endpoints exact.

**Keyboard.**

- `keyAction(key)` -> `{type:'pan', forward, right}` for WASD (case-insensitive) and the
  arrow keys, `{type:'zoom', factor}` for `+`/`=` (in) and `-`/`_` (out) by
  `KEY_ZOOM_FACTOR` (1.25), `{type:'focus', regionId, index}` for `1`-`9` (R1-R9) and `0`
  (R10), or null for anything else. A non-string key throws.
- `applyKey(state, key, opts?)` -> `{state, action, handled, plan?}`. Pan steps
  `PAN_STEP_FRACTION` (0.12) of the radius; a focus digit is handled only when regions are
  supplied to resolve it, and then carries the ready plan.
- `panForKeys(state, keys, opts?)` — held-key pan from any iterable of key names: components
  sum and the combined vector is normalized, so W+D is not sqrt(2)x faster than W.

**three.js adapter and controller.**

- `applyToCamera(state, camera)` — poses a camera passed in (position.set, lookAt the
  target, near/far scaled to the radius when numeric, projection and world matrices
  refreshed so picking is never stale) and returns it. It poses the state exactly as given;
  clamping happened when the state was built.
- `createCameraController(initial?, {limits, regions, renderLoop, onMove}?)` — the live
  camera: `.state`, `.position()`, `.applyTo(camera)`, `.moving`, `.plan`; discrete
  `.panByWorld/.panByView/.orbitBy/.zoomBy/.zoomAtCursor/.wheelZoom/.keys` and `.key(key)`
  commit immediately and cancel any in-flight focus (continuing from the interpolated
  pose); `.focus(region, opts?)` starts a tween plan and `.step()` advances it one frame,
  settling the plan on the last step; `.cancelFocus()` stops it where it stands. A plan
  always runs its N steps even when the goal equals the current pose — skip focusing when
  already there. With a
  rest `renderLoop` injected, a discrete move calls `invalidate()` once and a focus tween
  drives `setAnimating(true ... false)` — frames run only during the move and the end of
  the move stops them. A move that changes nothing (zoom at its limit) invalidates nothing
  and does not call `onMove`.

## Bench (measured 2026-12-16, run in world_lab/ with `node pieces/camera/bench.mjs`)

```
{"piece":"camera","regions":10,"units":77,"focus_steps":24,"frames_for_one_focus_move":24,"idle_frames_after_move":0,"moves_per_ms":12.345,"steps_per_ms":296.27}
```

One focus move through the rest loop renders exactly its 24 frames, then 0 frames over the
next simulated minute at rest (`frames_for_one_focus_move` / `idle_frames_after_move` are
guarded: the bench throws rather than print if the count or the final pose on the region
centre is wrong). Every region's focus plan is likewise guarded to end exactly on its
layout-rect centre before timing. A full focus move (plan plus 24 steps) measures about
9-12 moves/ms on this machine across runs the same day; the exact rate moves with load,
the frame counts do not.

## Tests

`world_lab/test/camera.test.mjs` covers: state defaults and limit clamping (radius, polar,
azimuth wrap, target bounds) and malformed-input refusals; the spherical position formula;
pan in world and view axes at two azimuths; held-key diagonal normalization; the full key
map including `0` forming R10 and case-insensitive WASD; `poseForRegion` for rects, poses,
bounds and id lookup (array/Map/object) plus unknown-id refusal; focus plans ending
exactly on the region, log-space radius and shortest-arc azimuth interpolation, exact
endpoints for awkward floats, and next/cancel semantics; wheel zoom about the cursor
keeping the anchor's screen point fixed (including at the zoom limit), the centre-cursor
and missed-plane cases, and wheel factor normalization; `applyToCamera` on a duck-typed
fake and on a real PerspectiveCamera; controller moves through the rest loop (one frame
per discrete move, exactly N frames per focus, 0 at rest, no frame for a no-op zoom) and
mid-focus cancellation by a discrete move; the real snapshot's 10 layout regions focusing
exactly on their rect centres; and picking agreeing with the fast picker after camera
moves.

## CONTRACT ASK

1. Region geometry is not feed truth today: the contract carries region ids, keys and names
   only (`src/feed/contract.js:13-25`) and no positions (`src/feed/contract.js:33-35`), so
   this piece focuses using layout-piece rects, which every renderer must recompute with the
   same canvas/seed or two views will focus differently. Engine decides whether the feed
   should carry region rects (with a layout version) or a layout rule, so the Suite camera,
   picking and HUD all mean the same region by the same rect.
2. Camera pose is presentation state, not world state: nothing in the feed needs it, and
   this piece keeps it local per seat. If the Suite ever wants a shared/admin-mirrored view,
   that is a feed addition engine should decide explicitly rather than pieces inventing one.
