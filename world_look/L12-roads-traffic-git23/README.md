# L12 — roads and traffic between places

Standalone three.js r186 (WebGL2) module for the world look: great-circle roads
between `{lat, lon}` places with instanced small vehicles moving along them. Each
road's vehicle density is its `perHour` (capped at 40), and a road with `perHour: 0`
is drawn faint. Demo: the piece alone on a plain sphere at a three-quarter angle in
warm golden key light, with buttons that change the data.

Meaning in the app: the roads are the **links between the ten regions** — every road
shows how much work moved between two places in the last hour as the number of light
pods on it, so a busy corridor reads as a bright stream and a silent link reads as a
faint trace. Nothing here is hub data: the demo plants its own small list of neutral
places near lat 18, lon 52.

## API

`addPiece(scene, camera, opts) -> { setData(data), update(dt) -> bool, dispose(),
getStats(), setMotion(on), invalidate() }`

- `opts`: `{ lat, lon, scale, radius, onInvalidate }` (degrees; scale default 1;
  radius default 1). The piece sits at that point on a unit-radius sphere, stands
  along the surface normal, and is about 0.10 planet radii across times scale.
- `setData(data)`: data is `[{ from: {lat, lon}, to: {lat, lon}, perHour: n }, ...]`.
- `update(dt)`: returns true while vehicles move (motion on and at least one
  vehicle); false at rest so the app can rest at 0 frames.
- `getStats()`: `{ roads, vehicles, motion, motionLeft, triangles, drawCalls,
  destroyed }`.
- Pure helpers exported: `normalizeRoads`, `vehicleCountFor`, `greatCircleAxis`,
  `latLonToUnit`, `createOnDemandLoop`, plus `MAX_ROAD_VEHICLES` (40),
  `MAX_VEHICLES` (400), `ROAD_SAMPLES` (32), `ROAD_ALTITUDE`, `ROAD_HALF_WIDTH`.

## Data shape

`[{ from: {lat, lon}, to: {lat, lon}, perHour: n }]`

- `from`, `to`: surface points in degrees.
- `perHour`: handoffs per hour between the two places. A road's vehicle count is
  `vehicleCountFor(perHour) = perHour > 0 ? clamp(round(perHour), 1, 40) : 0`.
- `perHour: 0`: the road is still drawn, faint (low opacity, dim colour).

## What each number looks like on screen

- `perHour` / vehicle count: the number of light pods travelling that road; a busy
  corridor reads as a bright stream of pods, a silent link as a faint trace.
- Road brightness and opacity follow the capped vehicle count (0 -> faint dim
  trace; 40 -> bright gold stream).
- Each unique place gets a small pad and a glowing light (hub node).
- `motion`: vehicles animate only while `setMotion(true)`; frozen otherwise, so the
  scene can rest at 0 frames.

## Measured performance

- ms per frame over 300 moving frames: **3.22 ms/frame** (headless Chromium).
- GL that ran headless: WebGL 2.0 (OpenGL ES 3.0 Chromium), ANGLE SwiftShader
  (Vulkan 1.3.0, SwiftShader Device).
- Triangles: 1232. Draw calls: 8.
- Frames at rest over 10 s: 0.

## Study recipe

Follows `studies/world-a-a4-rockets-trails-r1.md` §4 Recipe 2 (great-circle arc via
`Quaternion.setFromAxisAngle` between two lat/lon unit vectors, MIT, three.js r186
`src/math/Quaternion.js` + `src/math/Vector3.js`), `studies/world-a-a8-landmarks-code-r1.md`
§4 (code-built instanced landmark parts, MIT), and `studies/world-a-a7-perf-lite-r1.md`
§2 (render-on-demand loop, 0 frames at rest). Roads are ribbons sampled along the
arc; vehicles are one `InstancedMesh` with per-instance matrices updated from arc
progress. Credits: three.js r186 (MIT, https://github.com/mrdoob/three.js).
