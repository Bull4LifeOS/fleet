# W-world-w62-06: agent-crowd - up to 80 agent figures by state, one draw call per model

## INTENT

World A is the lead's (engine's) command map of every system it leads, in the admin's B4L Suite app (three.js 0.186):
every agent a unit, every row a quest, every fault a fire. On 12-17 he rated it 3/10: walls of text and no charts, rockets
as an ugly mass, agents idle while rows wait and he cannot see it, a laggy app, and no sight of how the world helps the
lead lead. The lead's new Suite console is landing now and is not this row; this wave builds the world's own parts.

This row: the CROWD piece that draws the agent figures in three.js 0.186 with instancing. `createCrowd(THREE, models,
opts)` returns `{set(slots), apply(changedSlots), update(), idAt(model, instanceId), stats(), dispose()}`; slots come
from W-world-w62-05 (agent-formation); `models` maps a model name to a loaded glTF scene of W-world-w62-01..04.
- merge per model: every primitive of a figure becomes ONE BufferGeometry with a `color` attribute baked from its
  material's base colour and a `stateMask` attribute (1 on live_state vertices, 0 elsewhere), morph attributes kept
  (`mergeGeometries` from three/addons/utils/BufferGeometryUtils.js), and ONE MeshStandardMaterial (vertexColors,
  flatShading) patched in `onBeforeCompile` so the instance colour tints and lights only where stateMask is 1.
- one InstancedMesh per model; per instance: matrix from the slot, colour by state (working #00d4aa, waiting #ff8c42,
  stopped #8a8f98, idleWithWork #ff4d4d), pose by `setMorphAt` (working [0,0], waiting [1,0], stopped [0,1]) with
  `morphTexture.needsUpdate`. Runner pads: one InstancedMesh of their own.
- a model not landed yet draws a placeholder per family (a bevelled column at the family's height), named in stats(),
  so the crowd works before every family lands and swaps when its GLB arrives.

World A fault it fixes: the rockets read as an ugly mass and the app lags. 80 figures cost at most one draw call per
model (8 models: 2 workers, drone, pad, mast and 3 leads), never one per agent.

## OPEN ROWS

- W-world-w62-01..04 make the models (one mesh each, live_state, shape keys pose_waiting and pose_stopped); W-world-w62-05
  makes the slots. Read their briefs; edit none of their folders.
- Build on the landed pieces, never edit them: `pieces/units` (its update-range idea and `idAt` for picking),
  `pieces/rest/rest.js` (0 frames at rest), `pieces/picking`. W-world-a-look-build L3 (rockets) is being dropped.

## DONE WHEN

- `cd world_lab && npm ci --ignore-scripts && node --test pieces/agent-crowd/crowd.test.mjs` passes, a test per rule,
  each watched failing first. The tests build synthetic figures in node (no GPU): BufferGeometries with two groups
  (body and live_state) and two morph targets.
- 80 slots over the 8 models: stats().drawCalls equals the number of models present, and instance counts per model match.
- per instance the colour and the morphTexture row match the slot's state and pose (read back from the buffers).
- apply() of a one-unit change rewrites only that instance (updateRanges on instanceColor and instanceMatrix, one
  morphTexture row), update() returns true once, then false: 0 frames at rest.
- the onBeforeCompile patch applied to `THREE.ShaderLib.standard` sources replaces `#include <color_vertex>` once and
  adds the stateMask lines (asserted on the strings).
- `idAt(model, instanceId)` gives back each unit id; dispose() frees every geometry and material once (counted).
- `node world_lab/pieces/agent-crowd/bench.mjs` prints one JSON line: figures, models, draw calls, ms for set() of 80
  and for one apply().
- README.md: the API, how the Suite loads the GLBs (GLTFLoader with MeshoptDecoder from
  three/addons/libs/meshopt_decoder.module.js), and the measured numbers.

## FILES

- world_lab/pieces/agent-crowd/crowd.mjs (new)
- world_lab/pieces/agent-crowd/crowd.test.mjs (new)
- world_lab/pieces/agent-crowd/bench.mjs (new)
- world_lab/pieces/agent-crowd/README.md (new)
