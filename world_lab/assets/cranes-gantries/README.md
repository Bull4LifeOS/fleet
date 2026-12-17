# cranes-gantries — World A model family

A Blender-built family of cranes and gantries for the build places of World A
(landing pads, the lander). Three variants: a tower crane, a portal gantry and
a dock arm.

Built by `make.py` (seeded `bpy` script, Blender 5.2.6 LTS headless), exported
as GLB (modifiers and transforms applied, glTF +Y up), Draco-compressed, with
two fixed-angle Cycles CPU previews per model.

## Models

| Model | Triangles | Raw GLB | Draco GLB | Previews |
|-------|-----------|---------|-----------|----------|
| tower-crane | 1,404 | `models/cranes-gantries-tower-crane.glb` (102 KB) | `models/cranes-gantries-tower-crane_draco.glb` (12 KB) | `previews/cranes-gantries-tower-crane-ne.png`, `previews/cranes-gantries-tower-crane-sw.png` |
| portal-gantry | 1,188 | `models/cranes-gantries-portal-gantry.glb` (86 KB) | `models/cranes-gantries-portal-gantry_draco.glb` (9.59 KB) | `previews/cranes-gantries-portal-gantry-ne.png`, `previews/cranes-gantries-portal-gantry-sw.png` |
| dock-arm | 1,080 | `models/cranes-gantries-dock-arm.glb` (79 KB) | `models/cranes-gantries-dock-arm_draco.glb` (9.43 KB) | `previews/cranes-gantries-dock-arm-ne.png`, `previews/cranes-gantries-dock-arm-sw.png` |

Triangle counts, bytes and bounds are printed by `make.py` per model and
verified by `check.test.mjs`. Budget: at most 1,500 triangles per model, each
GLB under 400 KB raw, pivot at base centre, ground at 0, metres.

## Palette

Only these material names are used: `pal_slate`, `pal_brass`, `pal_teal`,
`pal_glass`, `live_signal`, `live_beacon`. Bevel modifier (2 segments, applied),
shade-flat faces, panel seams and small details; `live_*` materials are
emissive, strength 2, driven by a live reading in the Suite.

## Build

```
blender -b --factory-startup --python world_lab/assets/cranes-gantries/make.py -- world_lab/assets/cranes-gantries
```

Builds every model of the family, seeded, and prints one line per model with
its triangles and bounds.

## Check

```
node --test world_lab/assets/cranes-gantries/check.test.mjs
```

Parses each GLB's JSON chunk with no package (12-byte header, then the JSON
chunk) and checks the triangle budget (index accessor counts / 3), the bounds'
min y >= -0.001 and the material names; also verifies the two 512 px PNG
previews per model and the 400 KB raw GLB cap.
