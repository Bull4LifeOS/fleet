# rocks-cliffs — World A model family

Blender-built family of rocks, cliff pieces and terrace edges for World A (the
engine's command map in the B4L Suite). Six chiselled, flat-shaded models in
the World A palette, each under the 600 triangle budget, pivot at base centre,
ground at 0, metres, exported as GLB (+Y up).

## Models

| Model | Triangles | Bytes | Draco copy | Previews |
| --- | ---: | ---: | --- | --- |
| rocks-cliffs-boulder | 260 | 16,576 | `models/rocks-cliffs-boulder_draco.glb` | [north-east](previews/rocks-cliffs-boulder-north-east.png) · [south-east](previews/rocks-cliffs-boulder-south-east.png) |
| rocks-cliffs-cliff-wall | 134 | 9,412 | `models/rocks-cliffs-cliff-wall_draco.glb` | [north-east](previews/rocks-cliffs-cliff-wall-north-east.png) · [south-east](previews/rocks-cliffs-cliff-wall-south-east.png) |
| rocks-cliffs-cliff-corner | 108 | 8,624 | `models/rocks-cliffs-cliff-corner_draco.glb` | [north-east](previews/rocks-cliffs-cliff-corner-north-east.png) · [south-east](previews/rocks-cliffs-cliff-corner-south-east.png) |
| rocks-cliffs-terrace-edge | 108 | 8,728 | `models/rocks-cliffs-terrace-edge_draco.glb` | [north-east](previews/rocks-cliffs-terrace-edge-north-east.png) · [south-east](previews/rocks-cliffs-terrace-edge-south-east.png) |
| rocks-cliffs-terrace-step | 108 | 8,664 | `models/rocks-cliffs-terrace-step_draco.glb` | [north-east](previews/rocks-cliffs-terrace-step-north-east.png) · [south-east](previews/rocks-cliffs-terrace-step-south-east.png) |
| rocks-cliffs-cliff-ledge | 108 | 8,644 | `models/rocks-cliffs-cliff-ledge_draco.glb` | [north-east](previews/rocks-cliffs-cliff-ledge-north-east.png) · [south-east](previews/rocks-cliffs-cliff-ledge-south-east.png) |

## Materials

Only the World A palette materials are used:

- `pal_slate` — dark blue-grey (0.16, 0.19, 0.24), the base rock/cliff material
- `pal_brass` — metallic accent (0.78, 0.60, 0.30, metallic 0.8), panel seams
- `pal_teal` — accent (0.10, 0.62, 0.60)
- `pal_glass` — light blue transmission (0.60)
- `live_accent` — emissive accent (strength 2), driven by a live reading

Each model is flat-shaded with bevelled edges (Bevel modifier, 2 segments,
applied), panel seams and small emissive accents where they read.

## Build

```
blender -b --factory-startup --python world_lab/assets/rocks-cliffs/make.py -- <outdir>
```

Builds every model of the family, seeded, and prints one line per model with
its triangles and bounds. Outputs go to `<outdir>/<model>.glb`.

## Checks

```
node --test world_lab/assets/rocks-cliffs/check.test.mjs
```

Parses each GLB's JSON chunk and verifies the 600 triangle budget, bounds min
y >= -0.001 (ground at 0), and the material names.

## How a runner gets Blender

`curl -sSfL -o b.tar.xz https://mirrors.ocf.berkeley.edu/blender/release/Blender5.2/blender-5.2.6-linux-x64.tar.xz`
(or download.blender.org/release/Blender5.2/), check it against
`blender-5.2.6.sha256` from the same folder, `tar xf`; if it fails on a
missing library, `sudo apt-get install -y libxi6 libxxf86vm1 libxfixes3
libxrender1 libgl1 libxkbcommon0 libsm6`. Blender itself is never committed;
only the outputs are (each GLB under 400 KB raw).
