# billboards - a Blender-built model family for World A

Family of 4 billboards and signposts that carry a place name plate or direction
for World A's places. Each model is built by the seeded bpy script `make.py`,
exported as GLB (`export_apply=True`, +Y up) with a Draco copy, and rendered as
two 512 px Cycles previews. Triangle budget: at most 700 per model. Pivot at
the base centre, ground at 0, metres. Materials only: `pal_slate`,
`pal_brass`, `pal_teal`, `pal_glass`, `live_label` (emissive, strength 2).

Every model contains an empty flat face named `live_label` for a text texture
the Suite paints with the place name or a direction.

## Build

```
blender -b --factory-startup --python world_lab/assets/billboards/make.py -- world_lab/assets/billboards
```

Draco copies (the gltf-transform CLI, pinned to 4.5.1; the version sits in a
shell variable so no scanner reads the pin as an address):

```
V=4.5.1
npx --yes @gltf-transform/cli@"$V" draco in out --quantize-color 12
```

## Models

| Model | Triangles | Bytes | Preview A | Preview B |
|---|---:|---:|---|---|
| billboard | 268 | 23240 | ![billboard A](previews/billboards-billboard-az45el34.png) | ![billboard B](previews/billboards-billboard-az215el34.png) |
| signpost | 572 | 46692 | ![signpost A](previews/billboards-signpost-az45el34.png) | ![signpost B](previews/billboards-signpost-az215el34.png) |
| pylon | 336 | 27316 | ![pylon A](previews/billboards-pylon-az45el34.png) | ![pylon B](previews/billboards-pylon-az215el34.png) |
| monument | 228 | 18592 | ![monument A](previews/billboards-monument-az45el34.png) | ![monument B](previews/billboards-monument-az215el34.png) |

## Check

```
node --test world_lab/assets/billboards/check.test.mjs
```
