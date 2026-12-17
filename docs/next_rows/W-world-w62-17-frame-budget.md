# W-world-w62-17: frame-budget - a scene budget test that fails before the admin feels lag

## INTENT

World A is the lead's (engine's) command map of every system it leads, in the admin's B4L Suite app (three.js 0.186):
every agent a unit, every row a quest, every fault a fire. On 12-17 he rated it 3/10: walls of text and no charts, rockets
as an ugly mass, agents idle while rows wait and he cannot see it, a laggy app, and no sight of how the world helps the
lead lead. The lead's new Suite console is landing now and is not this row; this wave builds the world's own parts.

This row: the FRAME BUDGET, a test that fails the moment a piece pushes the world over its draw budget, before the admin
feels the lag. Pure counting, no GPU, so it runs on every runner:
- `census(scene, opts)` walks a THREE.Scene and returns: drawCalls (each visible Mesh, Line or Points: its material
  groups or 1; an InstancedMesh the same, whatever its count), triangles (index or position count / 3, times the
  instance count), materials, programs (distinct material type plus defines), transmissive materials (each one adds a
  full scene pass in three.js), shadow-casting lights, lights, and texture bytes (w x h x 4 x 1.33 for mipmaps).
- `checkBudget(census, budget)` returns the breaches `[{key, value, limit}]`; `budget.json` holds the lead's starting
  line in one file: drawCalls 150, triangles 1,000,000, programs 24, transmissive 0, shadowLights 1, textureMB 96.
- `watch(renderer, budget)` reads `renderer.info` (render.calls, render.triangles, programs.length) after each frame,
  keeps the worst, and returns the breaches: the runtime truth the Suite can show beside the landed perf-hud.

World A fault it fixes: the app lags. Speed stops being a complaint and becomes a red test on the branch that caused it.

## OPEN ROWS

- W-world-w62-15 (asset-optimize) and W-world-w62-16 (prop-instancer) cut the cost; this row measures and gates it.
- Build on the landed pieces, never edit them: `pieces/scene/scene.mjs` (`createWorldScene`), `pieces/rest/rest.js`,
  `pieces/perf-hud` (frame time; this adds calls and triangles). W-world-a-look-build L6 (world_look, blocked) owns
  the planet scene's budget; this gates the world_lab scenes.

## DONE WHEN

- `cd world_lab && npm ci --ignore-scripts && node --test pieces/frame-budget/budget.test.mjs` passes, a test per rule,
  each watched failing first:
- the landed scene (createWorldScene over world_lab/data/snapshot/world.json, a stub renderer) is under budget, and its
  census numbers equal an independent count made in the test (if it is over, that is a finding: put the breach on the
  row as a HELP note; never raise budget.json to pass);
- a planted world of 300 separate meshes of a 17-group prop FAILS drawCalls (5,100), and the same 300 as one
  InstancedMesh per group passes (17);
- one MeshPhysicalMaterial with transmission above 0 fails `transmissive`; census never changes the scene it reads;
- `watch` over a fake renderer.info sequence keeps the worst frame and names each breach.
- optional: when a Chromium is present (`npx playwright-core install chromium`), one real render of the planted
  scenes shows renderer.info.render.calls equal to census drawCalls; with no browser the test is skipped with its reason.
- README.md: the census rules, budget.json and how to change it, the landed scene's numbers.

## FILES

- world_lab/pieces/frame-budget/budget.mjs (new)
- world_lab/pieces/frame-budget/budget.json (new)
- world_lab/pieces/frame-budget/budget.test.mjs (new)
- world_lab/pieces/frame-budget/README.md (new)
