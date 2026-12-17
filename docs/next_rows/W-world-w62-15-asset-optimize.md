# W-world-w62-15: asset-optimize - every world model cheaper to load and to draw, with a report

## INTENT

World A is the lead's (engine's) command map of every system it leads, in the admin's B4L Suite app (three.js 0.186):
every agent a unit, every row a quest, every fault a fire. On 12-17 he rated it 3/10: walls of text and no charts, rockets
as an ugly mass, agents idle while rows wait and he cannot see it, a laggy app, and no sight of how the world helps the
lead lead. The lead's new Suite console is landing now and is not this row; this wave builds the world's own parts.

This row: the ASSET OPTIMIZER, one script over every family in world_lab/assets/ that makes each model cheaper to load
and to draw, and a report that proves it. Measured on fleet main on 12-17: `power-stations-solar-array.glb` is 26
primitives (26 draw calls for 984 triangles), `power-stations-power-station.glb` 17, `beacons-signs-beacon.glb` 8,
`pipes-conduits-straight.glb` 6, and two families carry KHR_materials_transmission glass, which makes three.js
render the scene a second time per frame. Every copy of a prop pays that, and the world places hundreds.
- `node world_lab/assets/_optimize/optimize.mjs <outdir>` takes every `world_lab/assets/<family>/models/*.glb` except
  `*_draco.glb`, `*_meshopt.glb` and folders whose name starts with `_`, and runs
  `npx --yes "@gltf-transform/cli@$GT" optimize in out --compress meshopt --simplify false` with GT=4.5.1 (join,
  flatten, weld and instance stay on: primitives that share a material become one; triangles never change; the version sits in a variable because the lander's email scan reads a package and its version joined by @ as an address). Add
  `--texture-compress webp` only for a model with textures (none has one today).
- palette (`--palette`): keep it only if every `live_*` material and `pal_glass` keeps its name afterwards (the Suite
  drives live_* by name); measure both settings and say which won in the README.
- `--glass alpha` (on by default): replace KHR_materials_transmission with alpha blending (opacity 0.35, same colour
  and roughness), done on the GLB's JSON chunk before optimize (no package needed) and counted in the report.
- outputs go to `world_lab/assets/_optimize/out/<family>/<model>.glb` and are committed (meshopt GLBs are small).
- `report.json` and the README table, per model: bytes before and after, draw calls before and after (per node with
  a mesh, its primitives; a node with EXT_mesh_gpu_instancing counts its primitives once), triangles before and after
  (equal), materials, live_* names kept, transmission before and after; totals at the foot.

World A fault it fixes: the app lags. Fewer bytes to load, fewer draw calls per prop, no second scene pass for glass.

## OPEN ROWS

- Every family folder (W3, W4 and W-world-w62-01..04) stays its owner's: this row only READS world_lab/assets/*/models/
  and writes its own folder. Families that land later are picked up by a rerun (README gives the line).
- W-world-w62-16 (prop-instancer) and W-world-w62-17 (frame-budget) are the other speed rows; W-world-a-look-build L6
  (world_look, blocked) budgets the planet scene, not these files.

## DONE WHEN

- the script ran on fleet main's families and its outputs and report.json are committed.
- `node --test world_lab/assets/_optimize/check.test.mjs` passes. It parses every output GLB's JSON chunk with no
  package and checks: triangles equal the source's; every live_* material kept by name; draw calls after at most the
  source's material count; bytes after below bytes before; EXT_meshopt_compression declared; no
  KHR_materials_transmission left; report.json lists every source GLB present on main (recounted in the test).
- README.md: the table, the totals (bytes and draw calls saved), and the four lines the Suite needs to load meshopt:
  `GLTFLoader.setMeshoptDecoder(MeshoptDecoder)` with MeshoptDecoder from
  three/addons/libs/meshopt_decoder.module.js (in three 0.186: no new package and no decoder folder to serve, unlike Draco).

## FILES

- world_lab/assets/_optimize/optimize.mjs (new)
- world_lab/assets/_optimize/check.test.mjs (new)
- world_lab/assets/_optimize/report.json (new)
- world_lab/assets/_optimize/README.md (new)
- world_lab/assets/_optimize/out/ (new: one <family>/<model>.glb per source model)
