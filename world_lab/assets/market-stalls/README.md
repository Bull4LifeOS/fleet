# market-stalls — World A model family

Family of 4 market stalls and kiosks for World A's places: fruit stall, flower
stall, news kiosk and snack kiosk. Each model is built by the seeded bpy script
`make.py`, exported as a GLB (`export_apply=True`, +Y up) with a Draco copy, and
rendered as two 512 px Cycles previews from two fixed angles (azimuth 45° /
elevation 34°, and azimuth 215° / elevation 34°). Triangle budget: at most 700
per model. Pivot at base centre, ground at z=0, metres.

Materials: `pal_slate`, `pal_brass`, `pal_teal`, `pal_glass` and `live_stall`
(emissive, strength 2). Every model also exports one flat board whose **object
and node is named `live_stall`** — the live market reading (a stall's queue, a
day's take) drives its emissive strength in the Suite, which is what makes a
place's market traffic read as live rather than as painted props.

## Build

```
blender -b --factory-startup --python world_lab/assets/market-stalls/make.py -- <outdir>
```

Builds all 4 variants, seeded (SEED 20261217: same input, same bytes), and prints
one line per model with triangles and bounds. `<outdir>` defaults to this folder
(`models/` and `previews/` are written under it). Blender itself is never
committed, only the outputs.

Draco copies (the gltf-transform CLI, pinned to 4.5.1):

```
V=4.5.1
for f in models/market-stalls-*.glb; do case "$f" in *_draco.glb) continue;; esac
  npx --yes @gltf-transform/cli@"$V" draco "$f" "${f%.glb}_draco.glb" --quantize-color 12
done
```

## Checks

```
node --test world_lab/assets/market-stalls/check.test.mjs
```

Parses each GLB's JSON chunk by hand (12-byte header, then the JSON chunk) and
verifies the 700 triangle budget, bounds' min y >= -0.001 (ground at 0, pivot at
base centre), the palette material names, the `live_stall` node, the Draco
extension on every primitive of each Draco copy, and two distinct 512 px
previews per model.

## Models

| Model | Triangles | Bytes (GLB) | Bytes (Draco) | Preview A | Preview B |
|---|---:|---:|---:|---|---|
| market-stalls-fruit-stall | 436 | 45,720 | 21,464 | [az45el34](previews/market-stalls-fruit-stall-az45el34.png) | [az215el34](previews/market-stalls-fruit-stall-az215el34.png) |
| market-stalls-flower-stall | 500 | 48,376 | 24,004 | [az45el34](previews/market-stalls-flower-stall-az45el34.png) | [az215el34](previews/market-stalls-flower-stall-az215el34.png) |
| market-stalls-news-kiosk | 304 | 30,884 | 13,108 | [az45el34](previews/market-stalls-news-kiosk-az45el34.png) | [az215el34](previews/market-stalls-news-kiosk-az215el34.png) |
| market-stalls-snack-kiosk | 408 | 42,548 | 20,552 | [az45el34](previews/market-stalls-snack-kiosk-az45el34.png) | [az215el34](previews/market-stalls-snack-kiosk-az215el34.png) |

## Previews

### fruit-stall
![fruit-stall az45](previews/market-stalls-fruit-stall-az45el34.png)
![fruit-stall az215](previews/market-stalls-fruit-stall-az215el34.png)

### flower-stall
![flower-stall az45](previews/market-stalls-flower-stall-az45el34.png)
![flower-stall az215](previews/market-stalls-flower-stall-az215el34.png)

### news-kiosk
![news-kiosk az45](previews/market-stalls-news-kiosk-az45el34.png)
![news-kiosk az215](previews/market-stalls-news-kiosk-az215el34.png)

### snack-kiosk
![snack-kiosk az45](previews/market-stalls-snack-kiosk-az45el34.png)
![snack-kiosk az215](previews/market-stalls-snack-kiosk-az215el34.png)

## How a runner gets Blender

`curl -sSfL -o b.tar.xz https://mirrors.ocf.berkeley.edu/blender/release/Blender5.2/blender-5.2.6-linux-x64.tar.xz`
(or download.blender.org/release/Blender5.2/), check it against
`blender-5.2.6.sha256` from the same folder, `tar xf`; if it fails on a missing
library, `sudo apt-get install -y libxi6 libxxf86vm1 libxfixes3 libxrender1
libgl1 libxkbcommon0 libsm6`. Blender itself is never committed; only the
outputs are (each GLB under 400 KB raw).