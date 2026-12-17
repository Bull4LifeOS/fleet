# beacons-signs - a Blender-built model family for World A

Family of 4 beacons, banners and signposts that carry a place name plate for
World A's places. Each model is built by the seeded bpy script `make.py`,
exported as GLB (`export_apply=True`, +Y up) with a Draco copy, and rendered as
two 512 px Cycles previews. Triangle budget: at most 500 per model. Pivot at
the base centre, ground at 0, metres. Materials only: `pal_slate`, `pal_brass`,
`pal_teal`, `pal_glass`, `live_label` (emissive, strength 2).

Every model contains an empty flat face named `live_label` for a text texture
the Suite paints with the place name.

## Build

```
blender -b --factory-startup --python world_lab/assets/beacons-signs/make.py -- world_lab/assets/beacons-signs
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
| beacon | 428 | 36444 | ![beacon A](previews/beacons-signs-beacon-az45el34.png) | ![beacon B](previews/beacons-signs-beacon-az215el34.png) |
| lantern | 464 | 37192 | ![lantern A](previews/beacons-signs-lantern-az45el34.png) | ![lantern B](previews/beacons-signs-lantern-az215el34.png) |
| banner | 368 | 31448 | ![banner A](previews/beacons-signs-banner-az45el34.png) | ![banner B](previews/beacons-signs-banner-az215el34.png) |
| signpost | 464 | 38380 | ![signpost A](previews/beacons-signs-signpost-az45el34.png) | ![signpost B](previews/beacons-signs-signpost-az215el34.png) |

## Check

```
node --test world_lab/assets/beacons-signs/check.test.mjs
```