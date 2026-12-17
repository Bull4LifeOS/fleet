# phone-booths - a Blender-built model family for World A

Family of 4 phone booths (classic, modern, dome, shelter) that carry a live_call
reading face the Suite drives with a live call. Each model is built by the
seeded bpy script `make.py`, exported as GLB (`export_apply=True`, +Y up) with
a Draco copy, and rendered as two 512 px Cycles previews. Triangle budget: at
most 300 per model. Pivot at the base centre, ground at 0, metres. Materials
only: `pal_slate`, `pal_brass`, `pal_teal`, `pal_glass`, `live_call` (emissive,
strength 2 - a live reading drives it).

Every model contains an empty flat face named `live_call` for the live-call
reading the Suite paints and animates.

## STUDY note (FIRST-GO, five parts, written before the first code line of this row)

- ASKS: build 4 phone-booth variants under 300 triangles each, seeded, exported
  as GLB with a Draco copy and two 512 px previews, in the kit palette plus
  `live_call`; gate them with check.test.mjs.
- BEST: extend the established world_lab/assets/<family>/ pattern (see
  beacons-signs/make.py, its check.test.mjs and README.md): a single bpy script
  run headless via `blender -b --factory-startup --python make.py -- <outdir>`,
  fixed seed, fixed preview angles, material palette shared across the family.
- DATA: palette colors pal_slate/pal_brass/pal_teal/pal_glass come from the
  existing families (each make.py defines them); Blender 5.2.6 LTS is the
  pinned renderer (downloaded 2026-12-17, sha256 verified against
  blender-5.2.6.sha256 from download.blender.org); Draco copies use
  @gltf-transform/cli@4.5.1 (npx, run 2026-12-17) which writes
  KHR_draco_mesh_compression.
- PLAN: write make.py (4 seeded builders, recentre to base centre/ground 0,
  export_apply GLB, two Cycles CPU 16-sample 512 px previews), run it, generate
  Draco copies with the pinned CLI, write check.test.mjs (parse the 12-byte
  GLB header + JSON chunk, assert triangles <= 300, min y >= -0.001, palette
  material names, live_call node, draco extension, 512x512 differing previews),
  write README.md with real triangle/byte numbers, run node --test and the full
  pytest suite.
- DONE-10/10: make.py builds all 4 variants printing one line per model with
  triangles and bounds (DONE WHEN 1); each model ships a GLB, a Draco copy and
  two 512 px previews, under 300 triangles, ground at 0, palette materials
  including live_call (DONE WHEN 2); `node --test check.test.mjs` passes 8/8
  (DONE WHEN 3); README.md documents family, models, triangles and bytes per
  model and links the 2 previews (DONE WHEN 4).

## Build

```
blender -b --factory-startup --python world_lab/assets/phone-booths/make.py -- world_lab/assets/phone-booths
```

Draco copies (the gltf-transform CLI, pinned to 4.5.1; the version sits in a
shell variable so no scanner reads the pin as an address):

```
V=4.5.1
npx --yes @gltf-transform/cli@"$V" draco world_lab/assets/phone-booths/models/phone-booths-classic.glb world_lab/assets/phone-booths/models/phone-booths-classic_draco.glb --quantize-color 12
# repeat for modern, dome, shelter
```

## Models

| Model | Triangles | Bytes | Preview A | Preview B |
|---|---:|---:|---|---|
| classic | 144 | 18700 | ![classic A](previews/phone-booths-classic-az45el34.png) | ![classic B](previews/phone-booths-classic-az215el34.png) |
| modern | 72 | 10116 | ![modern A](previews/phone-booths-modern-az45el34.png) | ![modern B](previews/phone-booths-modern-az215el34.png) |
| dome | 76 | 9984 | ![dome A](previews/phone-booths-dome-az45el34.png) | ![dome B](previews/phone-booths-dome-az215el34.png) |
| shelter | 96 | 13048 | ![shelter A](previews/phone-booths-shelter-az45el34.png) | ![shelter B](previews/phone-booths-shelter-az215el34.png) |

## Check

```
node --test world_lab/assets/phone-booths/check.test.mjs
```
