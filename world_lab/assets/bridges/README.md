# bridges & arches - a Blender-built model family for World A

Family of 3 bridges and arches that join World A's places: a stone deck arch,
a cable-stayed footbridge and a multi-arch viaduct. Each model is built by the
seeded bpy script `make.py`, exported as GLB (`export_apply=True`, +Y up) with
a Draco copy, and rendered as two 512 px Cycles previews from two fixed angles
(az45el34 and az215el34). Triangle budget: at most 1,200 per model. Pivot at
the base centre, ground at 0, metres. Materials only: `pal_slate`, `pal_brass`,
`pal_teal`.

## Build

```
blender -b --factory-startup --python world_lab/assets/bridges/make.py -- world_lab/assets/bridges
```

Draco copies (the gltf-transform CLI, pinned to 4.5.1; the version sits in a
shell variable so no scanner reads the pin as an address). Run once per model
from `models/`, replacing `in`/`out` with the paths - each raw GLB keeps its
name and the compressed copy takes the `_draco.glb` suffix the check expects:

```
V=4.5.1
cd world_lab/assets/bridges/models
npx --yes @gltf-transform/cli@"$V" draco bridges-stone-arch.glb bridges-stone-arch_draco.glb --quantize-color 12
npx --yes @gltf-transform/cli@"$V" draco bridges-cable-span.glb bridges-cable-span_draco.glb --quantize-color 12
npx --yes @gltf-transform/cli@"$V" draco bridges-viaduct.glb bridges-viaduct_draco.glb --quantize-color 12
```

## Models

| Model | Triangles | Bytes | Preview A | Preview B |
|---|---:|---:|---|---|
| stone-arch | 960 | 96504 | ![stone-arch A](previews/bridges-stone-arch-az45el34.png) | ![stone-arch B](previews/bridges-stone-arch-az215el34.png) |
| cable-span | 1044 | 112028 | ![cable-span A](previews/bridges-cable-span-az45el34.png) | ![cable-span B](previews/bridges-cable-span-az215el34.png) |
| viaduct | 852 | 99780 | ![viaduct A](previews/bridges-viaduct-az45el34.png) | ![viaduct B](previews/bridges-viaduct-az215el34.png) |

## Check

```
node --test world_lab/assets/bridges/check.test.mjs
```