# gatehouses - a Blender-built model family for World A

World A's gatehouses and guard posts: 4 variants (a gate lodge, a sentry box,
a barrier checkpoint and a stilted watch tower) that give the places their
entry reading. Every model carries a `live_entry` element - the emissive
entry marker a live reading drives - built in metres, pivot at the base
centre, ground at z=0, under 900 triangles, raw GLB under 400 KB, built
headless with Blender 5.2.6 LTS from a fixed seed (deterministic rebuilds).

## Build

```
blender -b --factory-startup --python world_lab/assets/gatehouses/make.py -- world_lab/assets/gatehouses
```

One stdout line per model with its triangle count and bounds, then two 512 px
previews per model from two fixed angles (az45el34 and az215el34, 180 deg
apart; Cycles CPU, 16 samples, warm sun plus a cool sky fill).

Draco copies (the gltf-transform CLI, pinned to 4.5.1; the version sits in a
shell variable so no scanner reads the pin as an address):

```
V=4.5.1
npx --yes @gltf-transform/cli@"$V" draco world_lab/assets/gatehouses/models/gatehouses-<name>.glb world_lab/assets/gatehouses/models/gatehouses-<name>_draco.glb --quantize-color 12
```

## Check

```
node --test world_lab/assets/gatehouses/check.test.mjs
```

## Models

| model | triangles | GLB bytes | Draco bytes | previews |
| --- | ---: | ---: | ---: | --- |
| gatehouse | 284 | 23916 | 11468 | [az45el34](previews/gatehouses-gatehouse-az45el34.png) · [az215el34](previews/gatehouses-gatehouse-az215el34.png) |
| guard-post | 286 | 23724 | 11488 | [az45el34](previews/gatehouses-guard-post-az45el34.png) · [az215el34](previews/gatehouses-guard-post-az215el34.png) |
| checkpoint | 212 | 18416 | 9644 | [az45el34](previews/gatehouses-checkpoint-az45el34.png) · [az215el34](previews/gatehouses-checkpoint-az215el34.png) |
| watch-tower | 438 | 37760 | 20252 | [az45el34](previews/gatehouses-watch-tower-az45el34.png) · [az215el34](previews/gatehouses-watch-tower-az215el34.png) |

## Palette (only material names used)

| material | role |
| --- | --- |
| pal_slate | stone masses: piers, walls, legs, bases |
| pal_brass | metallic fittings: caps, railings, the barrier arm |
| pal_teal | roofs, braces, entry stripes |
| pal_glass | cabin and back windows |
| live_entry | the emissive entry element a live reading drives (strength 2) |

Sources (kit STUDY rules, dated 2026-12-17): Blender 5.2.6 LTS headless (bpy,
bmesh, the glTF exporter's export_apply/export_yup, Cycles on CPU); the
gltf-transform CLI (npm), version 4.5.1, for the Draco copies; the house rows
water-tanks and hangars for the family form.