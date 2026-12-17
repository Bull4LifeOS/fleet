# drones-carts — World A model family

A Blender-built family of small drones, carts and shuttles for the traffic
places of World A (landing pads, the lander routes). Five variants: a scout
drone, a cargo cart, a shuttle pod, a service cart and a hauler drone. Each
model carries one `live_status` emissive light (strength 2) readable from a
high camera, driven by a live reading in the Suite.

Built by `make.py` (seeded `bpy` script, Blender 5.2.6 LTS headless), exported
as GLB (modifiers and transforms applied, glTF +Y up), Draco-compressed, with
two fixed-angle Cycles CPU previews per model.

## Models

| Model | Triangles | Raw GLB | Draco GLB | Previews |
|-------|-----------|---------|-----------|----------|
| scout-drone | 324 | `models/drones-carts-scout-drone.glb` (25.4 KB) | `models/drones-carts-scout-drone_draco.glb` (5.01 KB) | `previews/drones-carts-scout-drone-high.png`, `previews/drones-carts-scout-drone-side.png` |
| cargo-cart | 300 | `models/drones-carts-cargo-cart.glb` (24.6 KB) | `models/drones-carts-cargo-cart_draco.glb` (5.74 KB) | `previews/drones-carts-cargo-cart-high.png`, `previews/drones-carts-cargo-cart-side.png` |
| shuttle-pod | 252 | `models/drones-carts-shuttle-pod.glb` (20.9 KB) | `models/drones-carts-shuttle-pod_draco.glb` (5.50 KB) | `previews/drones-carts-shuttle-pod-high.png`, `previews/drones-carts-shuttle-pod-side.png` |
| service-cart | 312 | `models/drones-carts-service-cart.glb` (24.6 KB) | `models/drones-carts-service-cart_draco.glb` (5.81 KB) | `previews/drones-carts-service-cart-high.png`, `previews/drones-carts-service-cart-side.png` |
| hauler-drone | 372 | `models/drones-carts-hauler-drone.glb` (29.6 KB) | `models/drones-carts-hauler-drone_draco.glb` (6.28 KB) | `previews/drones-carts-hauler-drone-high.png`, `previews/drones-carts-hauler-drone-side.png` |

Triangle counts, bytes and bounds are printed by `make.py` per model and
verified by `check.test.mjs`. Budget: at most 400 triangles per model, each
GLB under 400 KB raw, pivot at base centre, ground at 0, metres.

## Palette

Only these material names are used: `pal_slate`, `pal_brass`, `pal_teal`,
`pal_glass`, `live_status`. Bevelled edges (Bevel modifier, 2 segments,
applied), shade-flat faces, panel seams and small details; `live_status` is
emissive, strength 2, driven by a live reading in the Suite.

## Build

```
blender -b --factory-startup --python world_lab/assets/drones-carts/make.py -- world_lab/assets/drones-carts
```

Builds every model of the family, seeded, and prints one line per model with
its triangles and bounds.

## Check

```
node --test world_lab/assets/drones-carts/check.test.mjs
```

Parses each GLB's JSON chunk with no package (12-byte header, then the JSON
chunk) and checks the triangle budget (index accessor counts / 3), the bounds'
min y >= -0.001 and the material names; also verifies the two 512 px PNG
previews per model and the 400 KB raw GLB cap.
