# wells - a Blender-built model family for World A

Family of 4 wells and water models that give World A's places a readable water
reading: a windlass well, a hand pump, a covered draw-well and a drinking
trough. Each model is built by the seeded bpy script `make.py`, exported as GLB
(`export_apply=True`, +Y up) with a Draco copy, and rendered as two 512 px
Cycles previews. Triangle budget: at most 600 per model. Pivot at the base
centre, ground at 0, metres. Materials only: `pal_slate`, `pal_brass`,
`pal_teal`, `pal_glass`, `live_water` (emissive, strength 2.0).

Every model contains a node named `live_water` carrying the `live_water`
material - an emissive water surface (disc, column or plane) whose level a live
reading drives.

## Build

```
blender -b --factory-startup --python world_lab/assets/wells/make.py -- world_lab/assets/wells
```

Builds every model of the family, seeded, and prints one line per model with
its triangles and bounds.

Draco copies (the gltf-transform CLI, pinned to 4.5.1):

```
V=4.5.1
npx --yes @gltf-transform/cli@"$V" draco world_lab/assets/wells/models/wells-<name>.glb world_lab/assets/wells/models/wells-<name>_draco.glb --quantize-color 12
```

## Models

| Model | Triangles | Bytes (GLB) | Bytes (Draco) | Preview A | Preview B |
|---|---:|---:|---:|---|---|
| windlass | 340 | 31,392 | 12,088 | ![windlass A](previews/wells-windlass-az45el34.png) | ![windlass B](previews/wells-windlass-az215el34.png) |
| pump | 380 | 33,152 | 13,056 | ![pump A](previews/wells-pump-az45el34.png) | ![pump B](previews/wells-pump-az215el34.png) |
| drawwell | 396 | 37,120 | 14,176 | ![drawwell A](previews/wells-drawwell-az45el34.png) | ![drawwell B](previews/wells-drawwell-az215el34.png) |
| trough | 448 | 41,380 | 16,920 | ![trough A](previews/wells-trough-az45el34.png) | ![trough B](previews/wells-trough-az215el34.png) |

## Check

```
node --test world_lab/assets/wells/check.test.mjs
```

Parses each GLB's JSON chunk (12-byte header, then the JSON chunk) and
verifies the 600 triangle budget, bounds min y >= -0.001 (ground at 0, pivot
at base), the material names, the 512x512 previews, the Draco extension on the
copies, and the `live_water` node in every GLB.

## How a runner gets Blender

`curl -sSfL -o b.tar.xz https://mirrors.ocf.berkeley.edu/blender/release/Blender5.2/blender-5.2.6-linux-x64.tar.xz`
(or download.blender.org/release/Blender5.2/), check it against
`blender-5.2.6.sha256` from the same folder, `tar xf`; if it fails on a missing
library, `sudo apt-get install -y libxi6 libxxf86vm1 libxfixes3 libxrender1
libgl1 libxkbcommon0 libsm6`. Blender itself is never committed; only the
outputs are (each GLB under 400 KB raw).