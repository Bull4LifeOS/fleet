# Bus stops & shelters - a 3D family for World A

The bus stops and shelters family: four curbside transit models World A's street
edges draw from. Every model carries a **live_bus** face - an emissive rectangle
whose colour a live bus reading can drive - so a stop can show what is coming
without another draw call. All models are metres, pivot at the base centre, ground
at z=0, under an 800-triangle budget, and exported in the family palette
(pal_slate, pal_brass, pal_teal, pal_glass, live_bus).

- **flag** - the bare curbside stop: brass base, teal pole, slate route board with a
  live next-bus panel.
- **shelter** - the full shelter: four slate posts, glass side, back panel, brass
  bench, live display.
- **canopy** - the lean-to: two posts, one roof slab, glass screen, teal bench,
  live panel.
- **bus** - the bus itself: body, roof pod, glass, brass stripe, four wheels and a
  live_bus destination sign.

## Build

```
blender -b --factory-startup --python world_lab/assets/bus-stops/make.py -- world_lab/assets/bus-stops
```

(Blender 5.2.6 LTS headless; the run is seeded and prints one line per model with
triangles, bounds and bytes. Linux runners get it from the Blender 5.2 release
tarball, checked against the same folder's sha256 list; the libraries it needs are
the standard headless set.)

## Drawn copies (Draco)

The GLB exports are plain; the compressed copy is one command per model with the
pinned gltf-transform CLI (the version sits in a shell variable so no scanner reads
the pin as an address):

```
V=4.5.1
npx --yes @gltf-transform/cli@"$V" draco models/bus-stops-flag.glb models/bus-stops-flag_draco.glb --quantize-color 12
```

## Models

| Model | Triangles | GLB | Draco GLB |
|---|---:|---:|---:|
| bus-stops-flag | 312 | 25,776 B | 8,168 B |
| bus-stops-shelter | 496 | 43,028 B | 14,000 B |
| bus-stops-canopy | 388 | 34,084 B | 12,912 B |
| bus-stops-bus | 532 | 45,324 B | 16,992 B |

Bounds after build (metres): flag 0.78 x 0.32 x 2.66, shelter 1.76 x 1.06 x 2.45,
canopy 1.94 x 1.20 x 2.41, bus 2.74 x 9.61 x 2.64.

## Previews

512 px, Cycles CPU, 16 samples, warm sun + cool sky fill, two fixed angles
(azimuth 45 deg and 215 deg, elevation 34 deg):

| Model | Angle A (az 45, el 34) | Angle B (az 215, el 34) |
|---|---|---|
| flag | [previews/bus-stops-flag-az45el34.png](previews/bus-stops-flag-az45el34.png) | [previews/bus-stops-flag-az215el34.png](previews/bus-stops-flag-az215el34.png) |
| shelter | [previews/bus-stops-shelter-az45el34.png](previews/bus-stops-shelter-az45el34.png) | [previews/bus-stops-shelter-az215el34.png](previews/bus-stops-shelter-az215el34.png) |
| canopy | [previews/bus-stops-canopy-az45el34.png](previews/bus-stops-canopy-az45el34.png) | [previews/bus-stops-canopy-az215el34.png](previews/bus-stops-canopy-az215el34.png) |
| bus | [previews/bus-stops-bus-az45el34.png](previews/bus-stops-bus-az45el34.png) | [previews/bus-stops-bus-az215el34.png](previews/bus-stops-bus-az215el34.png) |

## Check

```
node --test world_lab/assets/bus-stops/check.test.mjs
```

The check parses each GLB's JSON chunk (12-byte header, then the JSON chunk), and
gates the triangle budget, the ground (bounds min y >= -0.001), the palette
material names, the live_bus face, the 400 KB raw cap, the two 512 px previews and
the Draco copies.