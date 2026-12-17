# trees-crystals — World A 3D library family (row W-world-w3-10)

Stylized low-poly trees, shrubs and crystal clusters for World A, the engine's
command map in the B4L Suite (three.js 0.186). Six variants: 2 trees, 2
shrubs, 2 crystal clusters, all in the World A palette. Built headless with a
seeded bpy script under Blender 5.2.6 LTS, exported as GLB under a
500-triangle budget per model, then compressed with the gltf-transform
CLI (npm, the gltf-transform/cli scoped package), version 4.5.1
(Draco, `--quantize-color 12`). Previews are
512 px Cycles CPU renders at 16 samples from two fixed high angles
(front = azimuth 0°, side = azimuth 90°, elevation 45°, warm sun and cool
sky fill). The Suite drops the GLBs into its asset bank with no port work.

## Build and check

```
blender -b --factory-startup --python world_lab/assets/trees-crystals/make.py -- world_lab/assets/trees-crystals
node --test world_lab/assets/trees-crystals/check.test.mjs
```

Each GLB is then compressed by the runner with the gltf-transform CLI
(npm, version 4.5.1): `npx --yes <cli-package> draco
models/trees-crystals-<name>.glb models/trees-crystals-<name>_draco.glb
--quantize-color 12`.

`make.py` seeds its procedural placements (seed 261217132238), asserts the
500-triangle budget per model, snaps every base to y == 0 (pivot at base
centre, metres) and prints one line per model with its triangles and bounds.

## Family (6 variants)

| model | kind | triangles | GLB bytes | Draco bytes | previews |
| --- | --- | --- | --- | --- | --- |
| trees-crystals-broad-tree | tree | 348 | 20,056 | 4,384 | [front](previews/trees-crystals-broad-tree-front.png) · [side](previews/trees-crystals-broad-tree-side.png) |
| trees-crystals-tier-tree | tree | 468 | 25,248 | 4,004 | [front](previews/trees-crystals-tier-tree-front.png) · [side](previews/trees-crystals-tier-tree-side.png) |
| trees-crystals-cushion-shrub | shrub | 60 | 6,532 | 2,948 | [front](previews/trees-crystals-cushion-shrub-front.png) · [side](previews/trees-crystals-cushion-shrub-side.png) |
| trees-crystals-mound-shrub | shrub | 40 | 4,560 | 2,120 | [front](previews/trees-crystals-mound-shrub-front.png) · [side](previews/trees-crystals-mound-shrub-side.png) |
| trees-crystals-quartz-cluster | crystal cluster | 136 | 13,216 | 7,040 | [front](previews/trees-crystals-quartz-cluster-front.png) · [side](previews/trees-crystals-quartz-cluster-side.png) |
| trees-crystals-geode-cluster | crystal cluster | 156 | 14,624 | 6,748 | [front](previews/trees-crystals-geode-cluster-front.png) · [side](previews/trees-crystals-geode-cluster-side.png) |

Every model is at most 500 triangles, has its pivot at the base centre with
the ground at y == 0, and uses only the palette materials below. Each GLB has
a `_draco.glb` companion under `models/` and two 512 px previews under
`previews/`.

## Palette (only material names used)

| material | role | color |
| --- | --- | --- |
| pal_slate | trunks, rocks | 0.16, 0.19, 0.24 (dark blue-grey) |
| pal_brass | seams, bands | 0.78, 0.60, 0.30, metallic 0.8 |
| pal_teal | foliage, crystal bodies | 0.10, 0.62, 0.60 |
| pal_glass | crystal tips, shards | light blue, transmission 0.6 |
| live_crystal | crystal cores | emissive, strength 2 (live reading drives it) |

Edges are bevelled (2 segments, applied in-mesh at build time: the
geometry an applied Bevel modifier yields) with flat-shaded faces and
small details (trunk collar, crystal tips) where they read. Look at
the previews before shipping: a preview that reads as a grey box fails this
row.

## Sources (kit STUDY rules, dated 2026-12-17)

- Blender 5.2.6 LTS — bpy and glTF export (`export_apply`, `export_yup`); tool version used for this row, 2026-12-17.
- the gltf-transform CLI (npm, the gltf-transform/cli scoped package), version 4.5.1 — Draco copy step run by the runner, 2026-12-17.
