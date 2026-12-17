# bicycle-racks — World A model family

The bicycle furniture of World A's places: three ways to park a bike and two
carts to move things. Five variants — a hoop rack (the inverted-U staple, two
positions), a grid rack (a double rail with vertical wheel slots), a wall rack
(a plate of horizontal bars), a hand cart (two wheels, a tub, a push handle)
and a platform cart (four wheels, a flat deck, a push handle). Every variant
carries a `live_cart` element — an emissive panel/tag/display whose colour and
strength a live reading drives (rack occupancy, cart status), so a place reads
as furnished and working rather than as primitives.

Built by `make.py` (seeded `bpy` script, Blender 5.2.6 LTS headless), exported
as GLB (modifiers and transforms applied, glTF +Y up), Draco-compressed with
gltf-transform 4.5.1, with two fixed-angle Cycles CPU previews per model.

## Models

| Model | Triangles | Raw GLB | Draco GLB | Bounds (m) | Previews |
|-------|-----------|---------|-----------|------------|----------|
| hoop-rack | 208 | `models/bicycle-racks-hoop-rack.glb` (20.36 KB) | `models/bicycle-racks-hoop-rack_draco.glb` (8.78 KB) | x/z ±0.565, 0 → 0.845 tall | `previews/bicycle-racks-hoop-rack-az45el34.png`, `previews/bicycle-racks-hoop-rack-az215el34.png` |
| grid-rack | 280 | `models/bicycle-racks-grid-rack.glb` (27.17 KB) | `models/bicycle-racks-grid-rack_draco.glb` (12.27 KB) | x ±1.550, 0 → 1.035 tall | `previews/bicycle-racks-grid-rack-az45el34.png`, `previews/bicycle-racks-grid-rack-az215el34.png` |
| wall-rack | 252 | `models/bicycle-racks-wall-rack.glb` (23.50 KB) | `models/bicycle-racks-wall-rack_draco.glb` (10.01 KB) | x ±0.800, 0 → 0.981 tall | `previews/bicycle-racks-wall-rack-az45el34.png`, `previews/bicycle-racks-wall-rack-az215el34.png` |
| hand-cart | 284 | `models/bicycle-racks-hand-cart.glb` (28.37 KB) | `models/bicycle-racks-hand-cart_draco.glb` (13.34 KB) | x ±0.559, 0 → 0.720 tall | `previews/bicycle-racks-hand-cart-az45el34.png`, `previews/bicycle-racks-hand-cart-az215el34.png` |
| platform-cart | 288 | `models/bicycle-racks-platform-cart.glb` (27.45 KB) | `models/bicycle-racks-platform-cart_draco.glb` (12.60 KB) | x ±0.513, 0 → 0.765 tall | `previews/bicycle-racks-platform-cart-az45el34.png`, `previews/bicycle-racks-platform-cart-az215el34.png` |

Triangle counts, bytes and bounds are printed by `make.py` per model and
verified by `check.test.mjs`. Budget: at most 300 triangles per model, each
GLB under 400 KB raw, pivot at base centre, ground at z=0, metres.

## Palette

Only these material names are used: `pal_slate`, `pal_brass`, `pal_teal`,
`live_cart`. One 2-segment bevel per model (the plate, deck or rim that catches
the key light) and plain, flat-shaded faces everywhere else — that is how every
model stays inside a 300-triangle budget while still reading as machined
furniture. `live_cart` is emissive (strength 3) so a live reading drives both
its colour and its strength in the Suite; wheels are 6-sided prisms, so a
rolling cylinder costs 20 triangles instead of a hundred.

## Build

```
blender -b --factory-startup --python world_lab/assets/bicycle-racks/make.py -- world_lab/assets/bicycle-racks
```

Builds every model of the family, seeded, and prints one line per model with
its triangles and bounds. Then the Draco copy of each model (the gltf-transform
CLI, pinned to 4.5.1):

```
V=4.5.1
for f in models/bicycle-racks-*.glb; do case "$f" in *_draco.glb) continue;; esac
  npx --yes @gltf-transform/cli@"$V" draco "$f" "${f%.glb}_draco.glb" --quantize-color 12
done
```

### How a runner gets Blender (Linux)

```
curl -sSfL -o b.tar.xz https://mirrors.ocf.berkeley.edu/blender/release/Blender5.2/blender-5.2.6-linux-x64.tar.xz
tar xf b.tar.xz
```

(or the same file from `download.blender.org/release/Blender5.2/`), checked
against `blender-5.2.6.sha256` from the same folder. If Blender then fails on a
missing library: `sudo apt-get install -y libxi6 libxxf86vm1 libxfixes3
libxrender1 libgl1 libxkbcommon0 libsm6`. Blender itself is never committed —
only these outputs.

## Check

```
node --test world_lab/assets/bicycle-racks/check.test.mjs
```

Parses each GLB's JSON chunk with no package (12-byte header, then the JSON
chunk) and checks the triangle budget (index accessor counts / 3), the bounds'
min y >= -0.001 with the pivot centred on x and z, and the material names; also
verifies the emissive `live_cart` face, the Draco copy
(`KHR_draco_mesh_compression`), the two 512 px PNG previews from the two fixed
angles and the 400 KB raw GLB cap. The parser is unit-tested on GLB buffers
built in memory, and this README's own triangle counts and byte sizes are
re-checked against the files on disk.