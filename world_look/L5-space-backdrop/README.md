# L5 · space backdrop and the golden post-processing grade

Standalone three.js r186 (WebGL2) module for the engine's world look. Renders a
procedural starfield and a warm nebula skybox, and applies a golden
post-processing grade (bloom, AgX tone mapping, exposure, warm tint, vignette,
FXAA) through an EffectComposer.

## Files
- `index.html` — demo: the piece alone on a lit plain sphere.
- `space-backdrop.js` — the module.
- `check.mjs` — headless check.
- `still.png` — 1707x960 screenshot after 5 s.
- `README.md` — this file.

## API
```js
import { addPiece, createOnDemandLoop, latLonToUnit } from './space-backdrop.js';
const piece = addPiece(scene, camera, {
  renderer,            // optional: enables the grade/composer
  data,                // optional initial settings object
  lite: false,
  onInvalidate: () => loop.invalidate(),
});
// piece: { setData(data), update(dt), dispose(), setMotion(on), setLite(flag),
//          getLite(), invalidate(), getStats(), composer, render() }
```

## Data shape
`setData(data)` accepts a settings object (or `{ data|settings|backdrop|grade|config }`
wrapper, or an array whose first element is used):
- `stars` (number): alias for `starCount`.
- `starCount` (number): number of stars (default 4000).
- `nebulaDensity` (number): nebula opacity (default 0.35).
- `nebulaColor`: RGB array or `{r,g,b}` (warm gold default).
- `exposure` / `toneMappingExposure` (number): tone-map exposure (default 1.15).
- `tint`: RGB array or `{r,g,b}` (warm golden default).
- `vignette` (number): corner darkening 0..1 (default 0.45).
- `bloom` / `bloomStrength` (number): bloom intensity (default 1.0).
- `bloomRadius`, `bloomThreshold` (numbers).
- `lite` (boolean), `motion` (boolean).

## Measured (headless Chromium, SwiftShader/WebGL2, 1707x960)
- ms per frame over 300 moving frames: 0.297 ms/frame (89.2 ms / 300).
- triangles: 3976; draw calls: 2.
- frames at rest over 10 s: 0.
- still.png: 1707x960, 109155 bytes.

## Study recipe
Follows `studies/world-a-a6-space-post-r2.md` §5 (the ONE recommended
approach) and §4 Recipe #1 (starfield + nebula skybox), Recipe #2 (selective
bloom via UnrealBloomPass + render layers, high threshold), Recipe #3 (AgX tone
mapping at exposure 1.15 + warm golden tint + vignette). Credits: mrdoob/three.js
r186 (MIT, released 2026-09-24) for Points-as-stars, UnrealBloomPass,
LuminosityHighPassShader, EffectComposer, RenderPass, ShaderPass, FXAAShader and
the tonemapping/colorspace chunks; the nebula, vignette and grade GLSL are
written for this study.
