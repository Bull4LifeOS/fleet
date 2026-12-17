# W-world-w3-04: cranes-gantries - a Blender-built model family for World A

## INTENT

The lead (engine) is building its own WORLD: World A, a command map in the admin's B4L Suite app (three.js 0.186) where it leads
every system of this fleet: 10 places, every agent a unit, every row a quest, every fault a fire. The admin rated its look 1/10
because its buildings and props read as primitives (cones, boxes, rings). This wave (charter: engine/current/plan/world-wave3-brief.md)
builds the 3D LIBRARY the world draws from, with Blender 5.2.6 LTS headless on the runner. Each row is ONE family of models built by
a seeded bpy script, exported as GLB in our palette under a triangle budget, with previews and a test. The Suite drops the GLBs into
its asset bank with no port work.

This row's family: cranes and gantries for the build places (landing pads, the lander): 3 variants, a tower crane, a portal gantry and a dock arm. Budget: at most 1,500 triangles per model.

The bar is a premium stylized look, never primitives: readable silhouettes from a high camera, bevelled edges (Bevel modifier, 2
segments, applied), panel seams and small details where they read, flat-shaded faces with a few emissive accents. Look at the
previews before you push: a preview that reads as a grey box fails this row. Use only the materials pal_slate (dark blue-grey
0.16,0.19,0.24), pal_brass (0.78,0.6,0.3, metallic 0.8), pal_teal (0.1,0.62,0.6), pal_glass (light blue, transmission 0.6), and live_<what>
(emissive, strength 2, a live reading will drive it). Send reader sub-agents before you build and a checker after; full power.

## OPEN ROWS

W-world-w3-01..12 each own one family folder under world_lab/assets/; no other open row writes this row's folder. engine's own
agents make the 10 hero buildings on the laptop and place models in the Suite: no runner makes a hero, and none edits
world_lab/pieces/, world_lab/src/ or world_lab/data/.

## HOW A RUNNER GETS BLENDER (Linux)

`curl -sSfL -o b.tar.xz https://mirrors.ocf.berkeley.edu/blender/release/Blender5.2/blender-5.2.6-linux-x64.tar.xz` (or
download.blender.org/release/Blender5.2/), check it against blender-5.2.6.sha256 from the same folder, `tar xf`; if it fails
on a missing library, `sudo apt-get install -y libxi6 libxxf86vm1 libxfixes3 libxrender1 libgl1 libxkbcommon0 libsm6`.
Never commit Blender itself, only the outputs (each GLB under 400 KB raw).

## DONE WHEN

1. `blender -b --factory-startup --python world_lab/assets/cranes-gantries/make.py -- <outdir>` builds every model of the family, seeded,
   and prints one line per model with its triangles and bounds.
2. each model: a GLB (export_apply=True, +Y up as glTF wants), a Draco copy (`npx --yes @gltf-transform/cli@4.5.1 draco in out
   --quantize-color 12`), and a 512 px preview from 2 fixed angles (Cycles CPU, 16 samples, warm sun and cool sky fill) under
   previews/; triangles at most 1,500; pivot at the base centre, ground at 0, metres; only the material names above.
3. `node --test world_lab/assets/cranes-gantries/check.test.mjs` passes: it parses each GLB's JSON chunk with no package (12-byte header,
   then the JSON chunk), and checks the triangle budget (index accessor counts / 3), the bounds' min y >= -0.001 and the material names.
4. README.md in the folder: the family, each model with its triangles and bytes, and the previews linked.

## FILES

- world_lab/assets/cranes-gantries/make.py (new)
- world_lab/assets/cranes-gantries/check.test.mjs (new)
- world_lab/assets/cranes-gantries/README.md (new)
- world_lab/assets/cranes-gantries/models/ (new: each model's cranes-gantries-<name>.glb and cranes-gantries-<name>_draco.glb)
- world_lab/assets/cranes-gantries/previews/ (new: each model's two cranes-gantries-<name>-<angle>.png)
