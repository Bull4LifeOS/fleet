# pipes-conduits - a Blender-built model family for World A

Family of 4 pipes, conduits and cable runs that join places for World A: straight,
bend, tee and junction pieces tileable on a 1 m grid for instancing. Each model
is built by the seeded bpy script `make.py`, exported as GLB (`export_apply=True`,
+Y up) with a Draco copy, and rendered as two 512 px Cycles previews. Triangle
budget: at most 300 per model. Pivot at the base centre, ground at 0, metres.
Materials only: `pal_slate`, `pal_brass`, `pal_teal`, `pal_glass`, `live_flow`
(emissive, strength 2).

Every model contains a node named `live_flow` carrying an emissive band a live
reading drives.

## Build

```
blender -b --factory-startup --python world_lab/assets/pipes-conduits/make.py -- world_lab/assets/pipes-conduits
```

Draco copies (the gltf-transform CLI, pinned to 4.5.1):

```
V=4.5.1
npx --yes @gltf-transform/cli@"$V" draco in out --quantize-color 12
```

## Models

| Model | Triangles | Bytes (GLB) | Preview A | Preview B |
|---|---:|---:|---|---|
| straight | 276 | 23632 | ![straight A](previews/pipes-conduits-straight-az45el34.png) | ![straight B](previews/pipes-conduits-straight-az215el34.png) |
| bend | 124 | 14972 | ![bend A](previews/pipes-conduits-bend-az45el34.png) | ![bend B](previews/pipes-conduits-bend-az215el34.png) |
| tee | 200 | 19536 | ![tee A](previews/pipes-conduits-tee-az45el34.png) | ![tee B](previews/pipes-conduits-tee-az215el34.png) |
| junction | 232 | 22748 | ![junction A](previews/pipes-conduits-junction-az45el34.png) | ![junction B](previews/pipes-conduits-junction-az215el34.png) |

## Check

```
node --test world_lab/assets/pipes-conduits/check.test.mjs
```
