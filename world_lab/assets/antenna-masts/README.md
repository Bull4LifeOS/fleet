# antenna-masts - a Blender-built model family for World A

Family of 4 antenna masts, dishes and relay towers for World A's phones place:
tube-mast and lattice-mast (tube and lattice masts), dish and relay-tower. Each
model is built by the seeded bpy script `make.py`, exported as GLB
(`export_apply=True`, +Y up) with a Draco copy, and rendered as two 512 px Cycles
previews. Triangle budget: at most 1,200 per model. Pivot at the base centre,
ground at 0, metres. Materials only: `pal_slate`, `pal_brass`, `pal_teal`,
`pal_glass`, `live_signal` (emissive, strength 2 - a live reading drives it).

Every model is topped with an emissive `live_signal` light at its highest point,
and every edge that reads is bevelled (Bevel modifier, 2 segments, applied) with
flat-shaded faces.

## Build

```
blender -b --factory-startup --python world_lab/assets/antenna-masts/make.py -- world_lab/assets/antenna-masts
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
| tube-mast | 312 | 26284 | ![tube-mast A](previews/antenna-masts-tube-mast-az45el34.png) | ![tube-mast B](previews/antenna-masts-tube-mast-az215el34.png) |
| lattice-mast | 548 | 55936 | ![lattice-mast A](previews/antenna-masts-lattice-mast-az45el34.png) | ![lattice-mast B](previews/antenna-masts-lattice-mast-az215el34.png) |
| dish | 540 | 38516 | ![dish A](previews/antenna-masts-dish-az45el34.png) | ![dish B](previews/antenna-masts-dish-az215el34.png) |
| relay-tower | 312 | 28960 | ![relay-tower A](previews/antenna-masts-relay-tower-az45el34.png) | ![relay-tower B](previews/antenna-masts-relay-tower-az215el34.png) |

## Check

```
node --test world_lab/assets/antenna-masts/check.test.mjs
```
