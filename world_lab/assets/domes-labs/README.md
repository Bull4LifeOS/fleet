# domes-labs — World A model family

Blender-built family of domes, labs and observatories for the study places of
World A (the engine's command map in the B4L Suite). Three premium, flat-shaded
models with `pal_glass` panels in `pal_brass` frames, each under the 1,800
triangle budget, pivot at base centre, ground at 0, metres, exported as GLB
(+Y up) with a Draco copy and two 512 px previews. The Suite drops the GLBs
into its asset bank with no port work.

## Models

| Model | Triangles | Bytes | Draco copy | Previews |
| --- | ---: | ---: | --- | --- |
| domes-labs-dome | 336 | 22,980 | `models/domes-labs-dome_draco.glb` | [az45el34](previews/domes-labs-dome-az45el34.png) · [az215el34](previews/domes-labs-dome-az215el34.png) |
| domes-labs-lab | 1,188 | 62,592 | `models/domes-labs-lab_draco.glb` | [az45el34](previews/domes-labs-lab-az45el34.png) · [az215el34](previews/domes-labs-lab-az215el34.png) |
| domes-labs-observatory | 1,308 | 74,408 | `models/domes-labs-observatory_draco.glb` | [az45el34](previews/domes-labs-observatory-az45el34.png) · [az215el34](previews/domes-labs-observatory-az215el34.png) |

## Materials

Only the World A palette materials are used:

- `pal_slate` — dark blue-grey (0.16, 0.19, 0.24), the base building material
- `pal_brass` — metallic accent (0.78, 0.60, 0.30, metallic 0.8), frames and trim
- `pal_teal` — accent (0.10, 0.62, 0.60)
- `pal_glass` — light blue transmission (0.60), window panels
- `live_dome`, `live_labs`, `live_observatory` — emissive accents (strength 2),
  each driven by a live reading

Each model is flat-shaded with bevelled edges (Bevel modifier, 2 segments,
applied), panel seams and small emissive accents where they read. Previews are
rendered with Cycles CPU (16 samples) under a warm sun and cool sky fill from
two fixed angles (az 45°/el 34° and az 215°/el 34°).

## Build

```
blender -b --factory-startup --python world_lab/assets/domes-labs/make.py -- <outdir>
```

Builds every model of the family, seeded, and prints one line per model with
its triangles and bounds. Outputs go to `<outdir>/models/` and
`<outdir>/previews/`.

## Checks

```
node --test world_lab/assets/domes-labs/check.test.mjs
```

Parses each GLB's JSON chunk and verifies the 1,800 triangle budget, bounds min
y >= -0.001 (ground at 0), and the material names.

## How a runner gets Blender

`curl -sSfL -o b.tar.xz https://mirrors.ocf.berkeley.edu/blender/release/Blender5.2/blender-5.2.6-linux-x64.tar.xz`
(or download.blender.org/release/Blender5.2/), check it against
`blender-5.2.6.sha256` from the same folder, `tar xf`; if it fails on a
missing library, `sudo apt-get install -y libxi6 libxxf86vm1 libxfixes3
libxrender1 libgl1 libxkbcommon0 libsm6`. Blender itself is never committed;
only the outputs are (each GLB under 400 KB raw).
