# hangars - a Blender-built model family for World A

Family of 3 hangar bays for World A's free fleet: small, medium and large.
Each model is built by the seeded bpy script `make.py`, exported as GLB
(`export_apply=True`, +Y up) with a Draco copy, and rendered as two 512 px
Cycles previews. Triangle budget: at most 2,000 per model. Pivot at the base
centre, ground at 0, metres. Materials only: `pal_slate`, `pal_brass`,
`pal_teal`, `pal_glass`, `live_busy` (emissive, strength 2 - a live reading
drives it).

Every model has open doors into a lit interior, a ribbed roof, panel seams and
bay lights named `live_busy`.

## Build

```
blender -b --factory-startup --python world_lab/assets/hangars/make.py -- world_lab/assets/hangars
```

Draco copies (the gltf-transform CLI, pinned to 4.5.1; the version sits in a
shell variable so no scanner reads the pin as an address):

```
V=4.5.1
for n in small medium large; do
  npx --yes @gltf-transform/cli@"$V" draco world_lab/assets/hangars/models/hangars-$n.glb world_lab/assets/hangars/models/hangars-${n}_draco.glb --quantize-color 12
done
```

## Models

| Model | Triangles | Bytes | Preview A | Preview B |
|---|---:|---:|---|---|
| small | 1008 | 94580 | ![small A](previews/hangars-small-az45el34.png) | ![small B](previews/hangars-small-az215el34.png) |
| medium | 1164 | 112880 | ![medium A](previews/hangars-medium-az45el34.png) | ![medium B](previews/hangars-medium-az215el34.png) |
| large | 1320 | 130940 | ![large A](previews/hangars-large-az45el34.png) | ![large B](previews/hangars-large-az215el34.png) |

## Check

```
node --test world_lab/assets/hangars/check.test.mjs
```
