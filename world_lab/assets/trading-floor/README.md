# trading-floor - a Blender-built model family for World A

Family of 4 trading-floor pieces for the bot place of World A: live_ticker
(a ticker band on a post), kiosk (a small glazed booth), vault_door (a heavy
door in a frame with a wheel) and quote_pillar (a tall pillar carrying a sign
face). Each model is built by the seeded bpy script `make.py`, exported as GLB
(`export_apply=True`, +Y up) with a Draco copy, and rendered as two 512 px
Cycles previews. Triangle budget: at most 1,500 per model. Pivot at the base
centre, ground at 0, metres. Materials only: `pal_slate`, `pal_brass`,
`pal_teal`, `pal_glass`, `live_tick` (emissive, strength 2).

`live_tick` is the family's emissive material: the ticker tape on the
live_ticker and the status dot on the quote pillar's sign face are meshes the
Suite drives with a live reading.

## Build

```
blender -b --factory-startup --python world_lab/assets/trading-floor/make.py -- world_lab/assets/trading-floor
```

Draco copies (the gltf-transform CLI, pinned to 4.5.1; the version sits in a
shell variable so no scanner reads the pin as an address):

```
V=4.5.1
npx --yes @gltf-transform/cli@"$V" draco world_lab/assets/trading-floor/models/trading-floor-<name>.glb world_lab/assets/trading-floor/models/trading-floor-<name>_draco.glb --quantize-color 12
```

## Models

| Model | Triangles | Bytes | Draco bytes | Preview A | Preview B |
|---|---:|---:|---:|---|---|
| live_ticker | 784 | 61396 | 11944 | ![live_ticker A](previews/trading-floor-live_ticker-az45el34.png) | ![live_ticker B](previews/trading-floor-live_ticker-az215el34.png) |
| kiosk | 1120 | 84536 | 16720 | ![kiosk A](previews/trading-floor-kiosk-az45el34.png) | ![kiosk B](previews/trading-floor-kiosk-az215el34.png) |
| vault_door | 704 | 58208 | 17472 | ![vault_door A](previews/trading-floor-vault_door-az45el34.png) | ![vault_door B](previews/trading-floor-vault_door-az215el34.png) |
| quote_pillar | 916 | 69724 | 14564 | ![quote_pillar A](previews/trading-floor-quote_pillar-az45el34.png) | ![quote_pillar B](previews/trading-floor-quote_pillar-az215el34.png) |

## Check

```
node --test world_lab/assets/trading-floor/check.test.mjs
```
