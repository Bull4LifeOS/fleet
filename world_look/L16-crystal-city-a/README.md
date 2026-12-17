# L16 — the Crystal city

Standalone three.js r186 (WebGL2) module for the world look: a crystal cluster
with **one facet per page**, where a facet glows while its page is fresh and dims,
cracked, once the page is stale. Demo: the piece alone on a plain sphere, with
buttons that change the page data.

## STUDY note (FIRST-GO, written before the first code edit)

- **ASKS:** Build the L16 look piece — the Crystal city, one crystal facet per page —
  as a standalone three.js r186 WebGL2 module with the API
  `addPiece(scene, camera, opts) -> { setData(data), update(dt), dispose() }`, a demo
  on a plain sphere with buttons that change the data, a headless-Chrome `check.mjs`
  at 1707x960, a committed `still.png`, and a README with measured numbers and the
  study recipe it follows. Data shape `[{page, ageMin, limitMin}]`: a facet glows
  while fresh (`ageMin < limitMin`) and dims, cracked, once stale (`ageMin >= limitMin`).
- **BEST:** Follow `studies/world-a-a8-landmarks-code-r2.md` §4 Recipe #1 and §5
  (code-built crystal shards from primitives, baked once, one draw call, per-facet
  state instead of GLB models; three.js r186 MIT) and
  `studies/world-a-a5-ring-moons-beacons-r2.md` §4 Recipe #3 (crystal spire shards
  with an emissive fresnel shader, tune `uGlow` first; three.js r186 MIT). Place the
  cluster on the sphere normal per `studies/world-a-a8-landmarks-code-r1.md` §4
  Recipe #2 (`position = normal * radius`, `lookAt` centre, baked once). Colour the
  fresh glow with the warm golden key-art rim of `studies/world-a-a9-showcase-refs-r1.md`
  §4 Recipe #2 (StarKnightt/tiny-planet, MIT). Drive the loop with the held
  render-on-demand discipline of `studies/world-a-a7-perf-lite-r1.md` §2 Recipe 1
  (`world_lab/pieces/rest/rest.js`; 0 frames at rest).
- **DATA:** Read first: `studies/world-a-a8-landmarks-code-r1.md` §3 #1/#4 and
  §4 Recipes #1-2; `studies/world-a-a8-landmarks-code-r2.md` §3 #1/#3/#4/#10 and
  §4 Recipes #1-2; `studies/world-a-a5-ring-moons-beacons-r1.md` lines 19-20/31 and
  `studies/world-a-a5-ring-moons-beacons-r2.md` §4 Recipe #3; `studies/world-a-a9-showcase-refs-r1.md`
  §4 Recipe #2; `studies/world-a-a9-showcase-refs-r2.md` §4 Recipe 1 (fresnel glow);
  `studies/world-a-a7-perf-lite-r1.md` §2 Recipe 1; `studies/hunt-world-a1-runner.md`
  (three.js r186 on WebGL2, 0 frames at rest, cap pixel ratio); the held
  `world_lab/pieces/rest/README.md` and `world_lab/package.json` (`three 0.186.1`);
  first-wave pieces `world_look/L1-clouds-storms/` and `world_look/L7-belt-moons-beacons/`
  (API, demo hooks, check shape). A function-first search of `world_lab/ superleader/ tools/`
  found no crystal/facet or age-freshness piece to extend; the demo plants its own
  synthetic page list (no hub data).
- **PLAN:** (1) write this STUDY note first; (2) build `crystal-city.js` with
  `addPiece`, `createOnDemandLoop`, `parsePageRow`, `isFresh`, `freshnessOf`, and
  `latLonToUnit`; one merged, non-indexed crystal-cluster geometry (base rock +
  one hexagonal shard/facet per page, flat normals, seeded phyllotaxis layout) in
  one `ShaderMaterial` and one draw call, with a per-page `DataTexture` state row
  (fresh, remaining freshness, seed) so fresh facets glow and stale facets dim
  with procedural cracks; (3) build `index.html` with the CDN importmap for
  three.js 0.186.1, a plain golden-lit sphere at a three-quarter angle framed on
  the piece, three preset buttons that change the data, HUD, and `__worldLook`
  test hooks; (4) build `check.mjs` with Playwright headless Chromium at 1707x960:
  page errors, 5 s `still.png`, two data changes with >0.5 % pixel diff each,
  0 frames over 10 s at rest, 300 moving frames ms/frame, plus API self-checks;
  (5) write README measured numbers and run the full pytest suite.
- **DONE-10/10:** (1) `node world_look/L16-crystal-city-a/check.mjs` exits 0 with
  no page error, still.png after 5 s, two data changes each differing by >0.5 %
  pixels, 0 frames over 10 s at rest, 300 moving frames timed; (2) still.png is
  1707x960 and committed; (3) README gives API, data shape, what each number looks
  like on screen, measured ms/frame and GL, triangles/draw calls, rest frames,
  recipe file+section and credits; (4) only `world_look/L16-crystal-city-a/` changed
  (five files); (5) `python3 -m pytest -q` passes.
