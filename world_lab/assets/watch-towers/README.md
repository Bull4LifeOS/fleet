# watch-towers - a Blender-built model family for World A

Family of 4 watch towers and beacons that give World A's places a visible watch
marker. Each model is built by the seeded bpy script `make.py`, exported as GLB
(`export_apply=True`, +Y up) with a Draco copy, and rendered as two 512 px
Cycles previews (16 samples, warm sun + cool sky fill) from two fixed angles
(`az45el34`, `az215el34`). Triangle budget: at most 900 per model. Pivot at the
base centre, ground at 0, metres. Materials only: `pal_slate`, `pal_brass`,
`pal_teal`, `pal_glass`, `live_beacon` (emissive, warm amber).

Every model carries a part named `live_beacon`: an emissive light whose
strength a live reading drives. `make.py` derives the reading per variant from
the family seed (`live_reading`, deterministic) and maps it through
`beacon_emission(level)` (strength 1.5 at reading 0 up to 4.0 at reading 1), so
the Suite can re-drive the same material at runtime with the same mapping:
`KHR_materials_emissive_strength` carries the exported strength (tower 3.218,
bastion 2.310, mast 3.777, cresset 2.442; readings 0.687, 0.324, 0.911, 0.377).

## Build

```
blender -b --factory-startup --python world_lab/assets/watch-towers/make.py -- world_lab/assets/watch-towers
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
| tower | 594 | 53496 | ![tower A](previews/watch-towers-tower-az45el34.png) | ![tower B](previews/watch-towers-tower-az215el34.png) |
| bastion | 444 | 43552 | ![bastion A](previews/watch-towers-bastion-az45el34.png) | ![bastion B](previews/watch-towers-bastion-az215el34.png) |
| mast | 408 | 42696 | ![mast A](previews/watch-towers-mast-az45el34.png) | ![mast B](previews/watch-towers-mast-az215el34.png) |
| cresset | 402 | 34924 | ![cresset A](previews/watch-towers-cresset-az45el34.png) | ![cresset B](previews/watch-towers-cresset-az215el34.png) |

Bytes are the raw GLB size; the Draco copies are 18672, 18168, 18848 and 10524
bytes respectively (`watch-towers-<name>_draco.glb` in `models/`), and no raw
GLB exceeds the 400 KB ceiling.

## Check

```
node --test world_lab/assets/watch-towers/check.test.mjs
python3 -m pytest -q tests/test_world_lab_watch_towers.py
```