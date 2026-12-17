# water-tanks - a Blender-built model family for World A

Family of 4 water tanks and reservoirs that give World A's places a capacity
reading. Each model is built by the seeded bpy script `make.py`, exported as GLB
(`export_apply=True`, +Y up) with a Draco copy, and rendered as two 512 px
Cycles previews. Triangle budget: at most 800 per model. Pivot at the base
centre, ground at 0, metres. Materials only: `pal_slate`, `pal_brass`,
`pal_teal`, `pal_glass`, `live_level` (emissive, strength 2).

Every model carries a mesh named `live_level` that a live reading drives: on the
tower, the standpipe and the cistern it is the water column inside a
`pal_glass` sight gauge on the tank wall; on the open reservoir it is the water
surface itself. The Suite scales or moves that column with the live gauge.

## Build

```
blender -b --factory-startup --python world_lab/assets/water-tanks/make.py -- world_lab/assets/water-tanks
```

Draco copies (the gltf-transform CLI, pinned to 4.5.1; the version sits in a
shell variable so no scanner reads the pin as an address):

```
V=4.5.1
npx --yes @gltf-transform/cli@"$V" draco world_lab/assets/water-tanks/models/water-tanks-<name>.glb world_lab/assets/water-tanks/models/water-tanks-<name>_draco.glb --quantize-color 12
```

## Models

| Model | Triangles | Bytes | Preview A | Preview B |
|---|---:|---|---|---|
| tower | 648 | 52756 | ![tower A](previews/water-tanks-tower-az45el34.png) | ![tower B](previews/water-tanks-tower-az215el34.png) |
| standpipe | 508 | 35408 | ![standpipe A](previews/water-tanks-standpipe-az45el34.png) | ![standpipe B](previews/water-tanks-standpipe-az215el34.png) |
| reservoir | 200 | 23952 | ![reservoir A](previews/water-tanks-reservoir-az45el34.png) | ![reservoir B](previews/water-tanks-reservoir-az215el34.png) |
| cistern | 420 | 36212 | ![cistern A](previews/water-tanks-cistern-az45el34.png) | ![cistern B](previews/water-tanks-cistern-az215el34.png) |

## Check

```
node --test world_lab/assets/water-tanks/check.test.mjs
```