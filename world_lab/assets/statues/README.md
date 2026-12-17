# statues & monuments — World A model family

A Blender-built family of statues and monuments for World A's places. Four variants:
an obelisk, a standing statue, a triumphal arch and a cenotaph. Each ships a GLB, a
Draco copy and two 512 px previews. Palette: `pal_slate`, `pal_brass`, `pal_teal`.

Built by `make.py` (seeded `bpy` script, Blender 5.2.6 LTS headless), exported as GLB
(modifiers and transforms applied, glTF +Y up), Draco-compressed, with two fixed-angle
Cycles CPU previews per model.

## Models

| Model | Triangles | Raw GLB | Draco GLB | Previews |
|-------|-----------|---------|-----------|----------|
| obelisk | 518 | `models/statues-obelisk.glb` (39.64 KB) | `models/statues-obelisk_draco.glb` (8.40 KB) | `previews/statues-obelisk-az45el34.png`, `previews/statues-obelisk-az215el34.png` |
| standing-statue | 660 | `models/statues-standing-statue.glb` (51.72 KB) | `models/statues-standing-statue_draco.glb` (13.17 KB) | `previews/statues-standing-statue-az45el34.png`, `previews/statues-standing-statue-az215el34.png` |
| triumphal-arch | 468 | `models/statues-triumphal-arch.glb` (37.96 KB) | `models/statues-triumphal-arch_draco.glb` (8.86 KB) | `previews/statues-triumphal-arch-az45el34.png`, `previews/statues-triumphal-arch-az215el34.png` |
| cenotaph | 414 | `models/statues-cenotaph.glb` (33.26 KB) | `models/statues-cenotaph_draco.glb` (8.86 KB) | `previews/statues-cenotaph-az45el34.png`, `previews/statues-cenotaph-az215el34.png` |

Triangle counts, bytes and bounds are printed by `make.py` per model and verified by
`check.test.mjs`. Budget: at most 800 triangles per model, each GLB under 400 KB raw,
pivot at base centre, ground at 0, metres.

## Palette

Only these material names are used: `pal_slate`, `pal_brass`, `pal_teal`. Bevel
modifier (2 segments, applied), shade-flat faces, panel seams and small details.

### obelisk
![obelisk az45](previews/statues-obelisk-az45el34.png)
![obelisk az215](previews/statues-obelisk-az215el34.png)

### standing-statue
![standing-statue az45](previews/statues-standing-statue-az45el34.png)
![standing-statue az215](previews/statues-standing-statue-az215el34.png)

### triumphal-arch
![triumphal-arch az45](previews/statues-triumphal-arch-az45el34.png)
![triumphal-arch az215](previews/statues-triumphal-arch-az215el34.png)

### cenotaph
![cenotaph az45](previews/statues-cenotaph-az45el34.png)
![cenotaph az215](previews/statues-cenotaph-az215el34.png)

## Build

```
blender -b --factory-startup --python world_lab/assets/statues/make.py -- world_lab/assets/statues
```

Builds every model of the family, seeded, and prints one line per model with its
triangles and bounds.

## Draco

```
npx --yes @gltf-transform/cli@4.5.1 draco models/statues-<name>.glb models/statues-<name>_draco.glb --quantize-color 12
```

Run once per model.

## Check

```
node --test world_lab/assets/statues/check.test.mjs
```

Parses each GLB's JSON chunk with no package (12-byte header, then the JSON chunk) and
checks the triangle budget (index accessor counts / 3), the bounds' min y >= -0.001
and the material names; also verifies the two 512 px PNG previews per model, the
Draco copies and the 400 KB raw GLB cap.
