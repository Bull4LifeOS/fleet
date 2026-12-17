# street-lamps - a Blender-built model family for World A

World A's street lamps and lights: 4 variants, from the ordinary road lamp to a bollard that marks a
walkway edge and a flood head that lights a yard. Each one is built by the seeded bpy script
`make.py`, exported as GLB (`export_apply=True`, +Y up) with a Draco copy, and rendered as two
512 px Cycles previews (warm sun, cool sky fill, 16 samples, CPU).

Triangle budget: at most 500 per model (measured 408, 464, 432, 468). Pivot at the base centre,
ground at 0, metres. Materials only: `pal_slate`, `pal_brass`, `pal_teal`, `pal_glass` and
`live_light` (emissive, strength 2).

`live_light` is the live reading this family exists to carry: every model has one emissive core,
an object named `live_light` with the material `live_light` — a brass housing and a glass lens
around it, so a live reading in the Suite finds the node by name and drives the lamp (drive
`material.live_light`'s emission strength, or the `live_light` node's emissive part). Nothing else
in a model is emissive, so nothing else moves when the reading changes.

## Build

```
blender -b --factory-startup --python world_lab/assets/street-lamps/make.py -- world_lab/assets/street-lamps
```

Builds every model of the family, seeded (seed `20261217`, one derived seed per model), and prints
one line per model with its triangles, bounds and raw GLB bytes, then a summary:

```
model street-lamps-civic-post tris=408 min=(-0.288,-0.170,0.000) max=(0.288,0.170,3.232) bytes=29956
model street-lamps-twin-arm tris=464 min=(-0.235,-0.190,0.000) max=(0.235,0.190,3.193) bytes=33512
model street-lamps-bollard tris=432 min=(-0.224,-0.224,0.000) max=(0.224,0.224,0.965) bytes=30260
model street-lamps-flood-arm tris=468 min=(-0.515,-0.170,0.000) max=(0.515,0.170,2.530) bytes=36648
built 4 model(s) in world_lab/assets/street-lamps
```

Outputs go to `<outdir>/models/` and `<outdir>/previews/`; `<outdir>` defaults to this folder. The
build is deterministic — the same seed gives the same GLB bytes on a second run.

Draco copies (the gltf-transform CLI, pinned to 4.5.1):

```
V=4.5.1
npx --yes @gltf-transform/cli@"$V" draco models/street-lamps-civic-post.glb models/street-lamps-civic-post_draco.glb --quantize-color 12
```

## Models

| Model | Triangles | Bytes | Preview A | Preview B |
|---|--:|--:|---|---|
| civic-post | 408 | 29956 | ![civic-post A](previews/street-lamps-civic-post-az45el34.png) | ![civic-post B](previews/street-lamps-civic-post-az215el34.png) |
| twin-arm | 464 | 33512 | ![twin-arm A](previews/street-lamps-twin-arm-az45el34.png) | ![twin-arm B](previews/street-lamps-twin-arm-az215el34.png) |
| bollard | 432 | 30260 | ![bollard A](previews/street-lamps-bollard-az45el34.png) | ![bollard B](previews/street-lamps-bollard-az215el34.png) |
| flood-arm | 468 | 36648 | ![flood-arm A](previews/street-lamps-flood-arm-az45el34.png) | ![flood-arm B](previews/street-lamps-flood-arm-az215el34.png) |

Draco copies ship beside each GLB as `models/street-lamps-<model>_draco.glb` (13.0, 15.1, 9.0 and
10.1 KB) and carry `KHR_draco_mesh_compression` on every primitive.

## Check

```
node --test world_lab/assets/street-lamps/check.test.mjs
```

Parses each GLB's JSON chunk with no package (12-byte header, then the JSON chunk) and checks the
triangle budget (index accessor counts / 3), the bounds' min y >= -0.001 with the pivot centred on
x and z, the material names, the `live_light` node, the Draco copies and the two 512 px PNG
previews per model, and the 400 KB raw GLB ceiling.

## How a runner gets Blender

```
curl -sSfL -o b.tar.xz https://mirrors.ocf.berkeley.edu/blender/release/Blender5.2/blender-5.2.6-linux-x64.tar.xz
curl -sSfL -o blender-5.2.6.sha256 https://mirrors.ocf.berkeley.edu/blender/release/Blender5.2/blender-5.2.6.sha256
sha256sum -c blender-5.2.6.sha256 --ignore-missing
tar xf b.tar.xz
# if it fails on a missing library:
sudo apt-get install -y libxi6 libxxf86vm1 libxfixes3 libxrender1 libgl1 libxkbcommon0 libsm6
```

Blender itself is never committed; only the outputs are (each GLB under 400 KB raw).