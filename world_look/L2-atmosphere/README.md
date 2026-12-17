# L2 · atmosphere rim, sun and the night side

Standalone three.js r186 (WebGL2) module for the engine's world look. Adds an
atmosphere rim glow, a sun glow, and warm city lights that only burn on the
night side of the planet.

## Files
- `index.html` — demo: the piece alone on a lit plain sphere.
- `atmosphere.js` — the module.
- `check.mjs` — headless check.
- `still.png` — 1707x960 screenshot after 5 s.
- `README.md` — this file.

## API
```js
import { addPiece, createOnDemandLoop, latLonToUnit } from './atmosphere.js';
const piece = addPiece(scene, camera, {
  sun: { x, y, z },   // optional, normalized internally; default warm key direction
  cities: [{ lat, lon, brightness }], // optional, defaults to 8 cities
  scale: 1,
  lite: false,
  onInvalidate: () => loop.invalidate(),
});
// piece: { setData(data), update(dt), dispose(), setMotion(on), setLite(flag), ... }
```

## Data shape
`setData(data)` accepts:
- an array of `{ lat, lon, brightness }` (0..1), or
- `{ cities: [ { lat, lon, brightness } ] }`, or
- `{ lights: [...] }` / `{ data: [...] }`.

`brightness` drives the warm city-light intensity on the night side. City lights
only render where the surface faces away from the sun.

## Measured (headless Chromium, SwiftShader/WebGL2, 1707x960)
- ms per frame over 300 moving frames: 0.151 ms/frame (45.2 ms / 300).
- triangles: 3888; draw calls: 11.
- frames at rest over 10 s: 0.
- still.png: 1707x960, 118129 bytes.

## Study recipe
Follows `studies/world-a-a2-atmosphere-light-r2.md` §5 (the ONE recommended
approach) and §6 recipe #1 (limb shell), plus the night-side emission gate of
recipe #2. Credits: oscar-green/planetory (MIT, pushed 2026-12-15) for the
analytic per-ray limb air, the `nightSide` gate and city-light emission;
mrdoob/three.js r186 (MIT, released 2026-09-24) for the `Sky`/tonemapping and
colorspace chunk pattern; wwwtyro/glsl-atmosphere (Unlicense) for the phase
terms.
