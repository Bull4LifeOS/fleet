# trash-bins — World A model family

## STUDY note (FIRST-GO, five parts, written before the first production code line of this row)

- **ASKS:** Build World A's trash bins & receptacles 3D family (row SL-X W-world-w4-12): 4 variants, each under 400 triangles, exported as GLB in the World A palette (pal_slate, pal_brass, pal_teal) with a Draco copy and two 512 px previews, all in `world_lab/assets/trash-bins/` and nothing else. DONE WHEN: (1) `blender -b --factory-startup --python world_lab/assets/trash-bins/make.py -- <outdir>` builds all 4 variants, seeded, printing one line per model with triangles and bounds; (2) each model has a GLB (export_apply=True), a Draco copy, a 512 px preview from 2 fixed angles (Cycles CPU, 16 samples, warm sun + cool sky fill), tris <= 400, pivot at base centre, ground at z=0, metres, materials named pal_slate/pal_brass/pal_teal; (3) `node --test world_lab/assets/trash-bins/check.test.mjs` passes: parses each GLB's JSON chunk (12-byte header, then JSON chunk), checks triangle budget, bounds' min y >= -0.001, material names; (4) this README: family, models, triangles and bytes per model, 2 previews linked.
- **BEST:** reuse-after-audit. The six existing families (beacons-signs, cranes-gantries, pipes-conduits, power-stations, rocks-cliffs, signal-boxes) already fix this exact pattern: one seeded bpy script per family, shared preview recipe (Cycles CPU, 16 samples, 512 px, fixed angles az45el34/az215el34, warm sun + cool sky fill, preview ground), the World A palette values, recentre-and-bake so accessor bounds carry world z>=0, the print line format, the Draco copy as a post-build `npx @gltf-transform/cli@4.5.1 draco` step, and a per-family `check.test.mjs` gating GLB + draco copies. This family reuses that pattern verbatim and changes only what the row names: 4 trash-bin variants, the 400-triangle budget and the three-material palette.
- **DATA:** measured 2026-12-17 in this worktree. Blender 5.2.6 LTS linux-x64 downloaded from the mirror named in the brief and sha256-verified (Blender itself is never committed). Prior families' make.py audited: signal-boxes/make.py:294-371 (lighting, camera, Cycles setup), beacons-signs/make.py:31-34 (angles), rocks-cliffs/check.test.mjs:13-24 (palette list, budget, ground) and :55 (GLB + draco per model), power-stations/check.test.mjs:29 (GLB under 400 KB raw). No trash-bins/receptacle work exists in the repo (audited: zero hits for trash/receptacle across the tree).
- **PLAN:** (1) write this README with the STUDY note; (2) write make.py — 4 seeded builders (park bin, recycling station, big-belly container, slat basket), palette of three materials only, bevel+flat-shade, recentre/bake, GLB export (export_apply=True, +Y up), two 512 px Cycles previews per model, one print line per model with tris and bounds; (3) build with local Blender into world_lab/assets/trash-bins/{models,previews}; (4) make the Draco copies with the brief's npx command; (5) write check.test.mjs (12-byte header then JSON chunk; budget 400; min y >= -0.001; palette names; draco copy + two 512 px previews per model) and run it; (6) fill the model table below with measured triangles and bytes; (7) run the full `python3 -m pytest -q` and commit.
- **DONE-10/10:** all 4 GLBs + 4 draco copies + 8 previews exist under the row's folders only; every model prints tris < 400 and bounds with min component >= -0.001; `node --test world_lab/assets/trash-bins/check.test.mjs` green with fresh quoted output; every GLB under 400 KB raw; README table lists triangles and bytes per model with 2 previews linked each; full pytest suite green; only files under world_lab/assets/trash-bins/ changed.

Blender-built family of trash bins and receptacles for World A (the engine's command map in
the B4L Suite). Four street-furniture variants in the World A palette, each under the 400
triangle budget, pivot at base centre, ground at 0, metres, exported as GLB (+Y up) with a
Draco copy and two 512 px Cycles previews.

## Models

| Model | Triangles | Bytes | Draco copy | Previews |
| --- | ---: | ---: | --- | --- |
| trash-bins-park-bin | 282 | 23,160 | `models/trash-bins-park-bin_draco.glb` | [az45el34](previews/trash-bins-park-bin-az45el34.png) · [az215el34](previews/trash-bins-park-bin-az215el34.png) |
| trash-bins-recycling-station | 368 | 31,732 | `models/trash-bins-recycling-station_draco.glb` | [az45el34](previews/trash-bins-recycling-station-az45el34.png) · [az215el34](previews/trash-bins-recycling-station-az215el34.png) |
| trash-bins-big-belly | 320 | 24,496 | `models/trash-bins-big-belly_draco.glb` | [az45el34](previews/trash-bins-big-belly-az45el34.png) · [az215el34](previews/trash-bins-big-belly-az215el34.png) |
| trash-bins-slat-bin | 256 | 25,540 | `models/trash-bins-slat-bin_draco.glb` | [az45el34](previews/trash-bins-slat-bin-az45el34.png) · [az215el34](previews/trash-bins-slat-bin-az215el34.png) |

## Materials

Only the World A palette materials are used:

- `pal_slate` — dark blue-grey (0.16, 0.19, 0.24), the body/material of bins
- `pal_brass` — metallic accent (0.78, 0.60, 0.30, metallic 0.8), rims, frames, doors
- `pal_teal` — accent (0.10, 0.62, 0.60), bands and hoods

Each model is flat-shaded, with a 1-segment angle-limited bevel applied on its hero
edges (plates and body chamfers): the 400-triangle budget rules out 2-segment bevels
(measured: 108 tris for a bevelled plate at 1 segment, and 204 for a chamfered body).

## Build

```
blender -b --factory-startup --python world_lab/assets/trash-bins/make.py -- <outdir>
```

Builds every model of the family, seeded, and prints one line per model with its triangles
and bounds. Writes `<outdir>/models/trash-bins-<name>.glb` and two
`<outdir>/previews/trash-bins-<name>-<angle>.png` (Cycles CPU, 16 samples, 512 px, warm
sun + cool sky fill, fixed angles az45el34 and az215el34). The Draco copy is a post-build
step:

```
npx --yes @gltf-transform/cli@4.5.1 draco in out --quantize-color 12
```

## Checks

```
node --test world_lab/assets/trash-bins/check.test.mjs
```

Parses each GLB's JSON chunk (12-byte header, then the JSON chunk) and verifies the 400
triangle budget, bounds min y >= -0.001 (ground at 0), the three palette material names,
the Draco copy, and the two 512 px previews per model.

## How a runner gets Blender

`curl -sSfL -o b.tar.xz https://mirrors.ocf.berkeley.edu/blender/release/Blender5.2/blender-5.2.6-linux-x64.tar.xz`
(or download.blender.org/release/Blender5.2/), check it against
`blender-5.2.6.sha256` from the same folder, `tar xf`; if it fails on a missing library,
`sudo apt-get install -y libxi6 libxxf86vm1 libxfixes3 libxrender1 libgl1 libxkbcommon0
libsm6`. Blender itself is never committed; only the outputs are (each GLB under 400 KB
raw).