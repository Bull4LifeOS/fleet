# W-world-w62-16: prop-instancer - hundreds of world props for a few draw calls

## INTENT

World A is the lead's (engine's) command map of every system it leads, in the admin's B4L Suite app (three.js 0.186):
every agent a unit, every row a quest, every fault a fire. On 12-17 he rated it 3/10: walls of text and no charts, rockets
as an ugly mass, agents idle while rows wait and he cannot see it, a laggy app, and no sight of how the world helps the
lead lead. The lead's new Suite console is landing now and is not this row; this wave builds the world's own parts.

This row: the PROP INSTANCER, the piece that turns "every placed prop pays all its draw calls" into "every model pays
its materials once". Measured on fleet main: one `power-stations-solar-array.glb` is 26 draw calls; 300 placed props
of the landed families cost thousands of calls a frame, the lag the admin feels.
- `createProps(THREE, models, opts)` returns `{set(placements), apply(changed), update(), stats(), dispose()}`; a
  placement is `{id, model, x, z, rotY, scale, live}` where `live` maps a live_* material name to a value 0..1.
- per model: flatten the glTF node transforms into the geometry and merge primitives that share a material, then ONE
  InstancedMesh per (model, material). 300 placements of 12 models cost at most 12 x materials draw calls.
- live_* materials: per-instance glow by instanceColor on that material's InstancedMesh (value 0..1 scales the colour),
  so a live reading drives each copy without a new material.
- a change touches only its instances (updateRanges); update() returns true once, then false: 0 frames at rest.
- `stats()` gives drawCalls, instances, perModel, and naiveDrawCalls (what one mesh per placement would cost).

World A fault it fixes: the app lags. The props stay; their draw calls drop by an order of magnitude.

## OPEN ROWS

- W-world-w62-06 (agent-crowd) instances the agent figures with poses; this piece instances static props. W-world-w62-15
  (asset-optimize) shrinks the files; W-world-w62-17 (frame-budget) holds the line. None writes another's folder.
- engine's ART-HEROES row places bank models in the Suite: this is the tested instancer it can port. W-world-a-look-build
  L6 (world_look, blocked) budgets the planet scene, not this. Build on landed `pieces/rest` and `pieces/units`
  (update ranges); edit none.

## DONE WHEN

- `cd world_lab && npm ci --ignore-scripts && node --test pieces/prop-instancer/instancer.test.mjs` passes, a test per
  rule, each watched failing first. Tests build synthetic models in node (no GPU): a node tree of 17 primitives over
  3 materials with nested transforms.
- 300 placements of 12 such models: stats().drawCalls is 36 and naiveDrawCalls 5,100.
- world-space vertex positions of instance i equal the naive per-placement mesh's within 1e-5 (transforms are right).
- a live value change writes only that instance's colour range; a moved prop only its matrix range.
- update() returns false at rest; dispose() frees every geometry and material once (counted).
- `node world_lab/pieces/prop-instancer/bench.mjs` prints one JSON line: placements, models, draw calls, naive draw
  calls, ms for set() of 1,000 and for one apply().
- README.md: the API, how to feed it GLBs from world_lab/assets/ (GLTFLoader, MeshoptDecoder for meshopt files), the
  measured numbers.

## FILES

- world_lab/pieces/prop-instancer/instancer.mjs (new)
- world_lab/pieces/prop-instancer/instancer.test.mjs (new)
- world_lab/pieces/prop-instancer/bench.mjs (new)
- world_lab/pieces/prop-instancer/README.md (new)
