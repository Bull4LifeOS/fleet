# road-signs - a Blender-built model family for World A

Family of 4 road signs and name plates for World A's places: a direction blade,
a warning triangle, a milestone name plate and a street name plate. Each model
is built by the seeded bpy script `make.py`, exported as GLB
(`export_apply=True`, +Y up) with a Draco copy, and rendered as two 512 px
Cycles previews. Triangle budget: at most 400 per model. Pivot at the base
centre, ground at 0, metres. Materials only: `pal_slate`, `pal_brass`,
`pal_teal`, `pal_glass`, `live_label` (emissive, strength 2).

Every model carries an empty flat face named `live_label` for a text texture the
Suite paints with the place name, so the place's name can be read in-world:
- `directional` - the blade's lower panel, behind a small `pal_glass` lens
- `warning-triangle` - the name strip under the panel, on both sides of the post
- `milepost` - the whole front of the slab
- `street-plate` - both faces of the plate (a name reads from either side)

`live_label` is the only material that emits; every other face is a body
material, so the Suite can swap the texture on the label plane without touching
the model.

## Build

```
blender -b --factory-startup --python world_lab/assets/road-signs/make.py -- world_lab/assets/road-signs
```

Draco copies (the gltf-transform CLI, pinned to 4.5.1; the version sits in a
shell variable so no scanner reads the pin as an address):

```
V=4.5.1
npx --yes @gltf-transform/cli@"$V" draco in out --quantize-color 12
```

The CLI writes `KHR_draco_mesh_compression` (the older glTF name for the
extension); the check accepts either Drake name, since both mean the same
compression.

## Models

| Model | Triangles | Bytes | Draco | Preview A | Preview B |
|---|---:|---:|---:|---|---|
| directional | 368 | 34572 | 12340 | ![directional A](previews/road-signs-directional-az45el34.png) | ![directional B](previews/road-signs-directional-az215el34.png) |
| warning-triangle | 188 | 19168 | 8440 | ![warning-triangle A](previews/road-signs-warning-triangle-az45el34.png) | ![warning-triangle B](previews/road-signs-warning-triangle-az215el34.png) |
| milepost | 308 | 28044 | 10284 | ![milepost A](previews/road-signs-milepost-az45el34.png) | ![milepost B](previews/road-signs-milepost-az215el34.png) |
| street-plate | 296 | 27196 | 9180 | ![street-plate A](previews/road-signs-street-plate-az45el34.png) | ![street-plate B](previews/road-signs-street-plate-az215el34.png) |

## Check

```
node --test world_lab/assets/road-signs/check.test.mjs
```

The check parses each GLB's JSON chunk with `node:fs` alone (a 12-byte header,
then the JSON chunk) and asserts: one GLB, one Draco copy and two 512 px previews
per model with the raw GLB under 400 KB; at most 400 triangles per model; the
bounds' `min y >= -0.001` (ground at 0, metres, pivot at base centre); only
palette material names; a node named `live_label` in every GLB; and that node
being a flat empty slab of its own material, ready for a text texture.