# L11 · cliffs and waterfalls

Standalone three.js r186 (WebGL2) look piece: a code-built mesa whose stratified
cliff face meets the plain, with two waterfalls (animated flow shader plus a spray
of particles), a plateau pond, streams and a base pool. No global state, no
network I/O, no hub data: every visible number comes from `setData(data)`.

## API

```js
import { addPiece } from './cliffs-waterfalls.js';
const piece = addPiece(scene, camera, { lat, lon, scale });
// piece: { setData(data), update(dt) -> boolean, dispose(), getStats(), setMotion(on) }
```

`opts = { lat, lon, scale, radius, onInvalidate }` (degrees, default 0; scale
default 1; radius default 1). The piece is placed at that point on a unit-radius
sphere, stands along the surface normal and is about 0.09 planet radii across at
scale 1 (never wider than its region).

## Data shape

```js
{ flow: 0..1 }   // rows moving per hour, normalised
```

- `flow` drives the waterfall opacity, width, brightness and speed, the spray,
  the pool/pond ripples and the wetness of the rock face.
- `flow = 0` leaves a dry rock face: no water, no spray, dry pools.

## What each number looks like on screen

- `flow` 0..1: waterfalls appear and widen/brighten; streams and spray switch on;
  the base pool and plateau pond change from dry brown rock to rippling water;
  the cliff face darkens and cools as it gets wet.
- `flow` 0: dry rock face only (no water, no spray).

## Measured performance (headless Chromium, SwiftShader, 1707x960)

- ms per frame over 300 moving frames: ~0.05 ms/frame (15.0 ms total).
- GL: WebGL 2.0 (OpenGL ES 3.0 Chromium), ANGLE SwiftShader (headless).
- Triangles: 3020. Draw calls: 6.
- Frames at rest over 10 s: 0.

## Study recipe

Follows `studies/world-a-a8-landmarks-code-r1.md` / `r2.md` (code-built landmarks,
MIT, three.js r186) for the code-built mesa and landmark placement, and
`studies/world-a-a4-rockets-trails-r1.md` (MIT, three.js r186) for the particle
spray recipe; water flow shader and on-demand rest loop follow
`studies/world-a-a7-perf-lite-r1.md` (MIT, three.js r186). Credits: three.js
r186 (MIT). Licences: MIT only.
