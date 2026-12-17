# planters - a Blender-built planter & shrubbery family for World A

STUDY note (FIRST-GO, written 2026-12-17 before the first line of production code;
the family tables and preview links below are filled with measured numbers after
the seeded build, never estimated).

### ASKS

1. Six planter/shrub variants, each under 500 triangles, seeded, built by one
   headless Blender run: `blender -b --factory-startup --python world_lab/assets/planters/make.py -- <outdir>`,
   one stdout line per model with triangles and bounds.
2. Per model: a GLB (`export_apply=True`), a Draco copy
   (`npx --yes @gltf-transform/cli@4.5.1 draco in out --quantize-color 12`),
   two 512 px Cycles CPU previews at two fixed angles (16 samples, warm sun +
   cool sky fill); pivot at the base centre, ground at z=0, metres; materials
   named `pal_slate`, `pal_brass`, `pal_teal` or `pal_glass`.
3. `node --test world_lab/assets/planters/check.test.mjs` passes: parses each
   GLB's JSON chunk (12-byte header, then the JSON chunk), checks the triangle
   budget, bounds' min y >= -0.001, material names.
4. This README: family, models, triangles and bytes per model, 2 previews
   linked. Runner parts only in `world_lab/assets/planters/`.

### BEST

The repo already holds five sibling families; the row reuses their proven
conventions instead of inventing new ones:

- `world_lab/assets/power-stations/make.py` (newest family, W-world-w3-12) is the
  template: seeded per-model RNG, one GLB exporter block (`export_apply=True`,
  `export_yup=True`, 12 kwargs), Cycles CPU 16 samples, sun (1.0, 0.72, 0.45)
  energy 3.2 over a cool sky (0.32, 0.48, 0.80) strength 0.85, preview tags
  `az45el34` / `az215el34`, GLB byte gate, and the stdout line format
  `model <prefix><name> tris=... min=(...) max=(...) bytes=...`
  (power-stations/make.py:497-500).
- `world_lab/assets/power-stations/check.test.mjs` is the strictest existing
  check and is copied in shape: hand-parsed GLB (12-byte header + JSON chunk),
  triangles from index accessor counts, world bounds via node matrices,
  palette-name gate, PNG dimension checks. The draco-extension test follows
  `world_lab/assets/beacons-signs/check.test.mjs:146`.
- `world_lab/assets/pipes-conduits/README.md:20-25` pins the Draco step
  (gltf-transform CLI 4.5.1, `--quantize-color 12`); this README keeps the same
  build/README shape as its siblings.
- Rejected alternatives: `rocks-cliffs` (bmesh + `hash()` seeding is not
  reproducible across processes, no previews at all); `signal-boxes` (no
  check.test.mjs and no README - it cannot gate this row); `cranes-gantries`
  (cube-only, bevel-per-part join, its own sun recipe). Using any of them would
  lose the gates or the reproducibility this row is judged on.

### DATA

Measured live on this machine, 2026-12-17:

- Blender 5.2.6 LTS, hash 7ff2de0bb2c1, built 2026-12-15, runs headless with
  `--factory-startup` and exports glTF 2 GLB (verified with
  `blender --version` and a `--python-expr` probe: `hasattr(bpy.ops.export_scene,
  "gltf")` is True). The LTS tarball is the brief's pinned engine, so no other
  source decides geometry behaviour.
- Node v22.24.0 (`node --test` runs the family check with zero packages, same as
  the sibling checks); Python 3.14.4 for the repo suite.
- Repo baseline before this row: `python3 -m pytest -q` -> 6163 passed, 4
  skipped, 868 xfailed. world_lab is outside pytest's testpaths, so the family
  files never land in the pytest run; the row's gate is the node check plus the
  fresh Blender build.
- Palette values are the four newest families' shared constants
  (e.g. power-stations/make.py:40-44): `pal_slate` (0.16, 0.19, 0.24),
  `pal_brass` (0.78, 0.60, 0.30, metallic 0.8), `pal_teal` (0.10, 0.62, 0.60),
  `pal_glass` (0.62, 0.80, 0.94, transmission 0.6, IOR 1.45). The row uses these
  values unchanged so the asset bank keeps one meaning per name. Unlike the
  sibling families this row carries no `live_*` material: the brief fixes the
  material names to the four palette entries, and a planter has no live reading
  to drive.
- Six variants, two planter geometries each pair sharing one silhouette family:
  `trough` (slate trough, brass feet, teal hedge), `urn` (slate urn, brass band,
  teal shrub), `pot` (glass pot, brass rim, teal bush), `wall-box` (slate window
  box, brass brackets, teal trailing foliage), `shrub-clump` (teal shrubbery
  blobs with slate stones, no planter), `topiary` (slate pot, brass rim, teal
  ball on a stem). Teal is the foliage colour in every model, so the shrubbery
  reads as one plant language across the family while the planters differentiate.

### PLAN

1. `check.test.mjs` first (TDD): the contract as a node test - files exist,
   GLB parses, triangles <= 500, min y >= -0.001, footprint centred, only the
   four palette names, draco extension present, previews 512x512 and the two
   angles differ. Watch it red with the folder empty.
2. `make.py`: one seeded script, six builders, the sibling toolkit (box,
   cylinder, ring, bevel, recentre, exporter, Cycles preview suite). Per-model
   seeds from SEED via `random.Random(SEED)`; micro-jitter from the per-model
   RNG so the build is reproducible byte for byte.
3. Build into a scratch outdir, then Draco-copy the six GLBs with the pinned
   CLI, then render previews and copy the family into the repo folder.
4. Green: `node --test world_lab/assets/planters/check.test.mjs`, then a second
   fresh build compared byte for byte (seeded reproducibility), then the repo
   suite `python3 -m pytest -q` against the 6163-passed baseline.
5. This README last: family tables filled from the build's own stdout lines
   (triangles, GLB bytes, Draco bytes) and the preview links, never estimates.

### DONE-10/10

1. `blender -b --factory-startup --python world_lab/assets/planters/make.py -- <outdir>` runs clean and prints one `model planters-<name> tris=... min=... max=... bytes=...` line per variant - 6 lines.
2. Every model's GLB exists with `export_apply=True` baked transforms.
3. Every model has `planters-<name>_draco.glb` built by the pinned gltf-transform Draco step.
4. Every model has two 512 px previews at the fixed angles az45/el34 and az215/el34 (Cycles CPU, 16 samples, warm sun + cool sky).
5. Triangles <= 500 per model, read from the GLB's own index accessors.
6. Bounds' min y >= -0.001, max y > 0.2, footprint centred on x/z within 1 mm.
7. Materials named only `pal_slate`, `pal_brass`, `pal_teal`, `pal_glass`.
8. Raw GLB under 400 KB per model; each under 400 KB after Draco too.
9. `node --test world_lab/assets/planters/check.test.mjs` exits 0.
10. `python3 -m pytest -q` still passes at the 6163 baseline.

---

# planters - a Blender-built planter & shrubbery family for World A

Family of 6 planters and shrubs for World A's props: a trough, an urn, a glass
pot, a wall box, a shrubbery clump and a topiary. Each model is built by the
seeded bpy script `make.py`, exported as GLB (`export_apply=True`, +Y up) with
a Draco copy, and rendered as two 512 px Cycles CPU previews from two fixed
angles (warm sun, cool sky fill). Triangle budget: at most 500 per model. Pivot
at the base centre, ground at 0, metres. Materials only: `pal_slate`,
`pal_brass`, `pal_teal`, `pal_glass` - four shared palette entries, one material
name per object. Teal is the foliage colour of the whole family, so shrubbery
reads as one plant language while each planter body differentiates.

## Build

```
blender -b --factory-startup --python world_lab/assets/planters/make.py -- world_lab/assets/planters
```

Draco copies (the gltf-transform CLI, pinned to 4.5.1):

```
V=4.5.1
npx --yes @gltf-transform/cli@"$V" draco in out --quantize-color 12
```

## Models

| model | triangles | bytes (GLB) | bytes (Draco) |
|---|---:|---:|---:|
| trough | 408 | 30132 | 10512 |
| urn | 440 | 32152 | 9416 |
| pot | 428 | 29312 | 8684 |
| wall-box | 384 | 27268 | 8740 |
| shrub-clump | 232 | 14360 | 7072 |
| topiary | 304 | 22100 | 6816 |

## Previews

### trough
![trough az45](previews/planters-trough-az45el34.png)
![trough az215](previews/planters-trough-az215el34.png)

### urn
![urn az45](previews/planters-urn-az45el34.png)
![urn az215](previews/planters-urn-az215el34.png)

### pot
![pot az45](previews/planters-pot-az45el34.png)
![pot az215](previews/planters-pot-az215el34.png)

### wall-box
![wall-box az45](previews/planters-wall-box-az45el34.png)
![wall-box az215](previews/planters-wall-box-az215el34.png)

### shrub-clump
![shrub-clump az45](previews/planters-shrub-clump-az45el34.png)
![shrub-clump az215](previews/planters-shrub-clump-az215el34.png)

### topiary
![topiary az45](previews/planters-topiary-az45el34.png)
![topiary az215](previews/planters-topiary-az215el34.png)

## Check

```
node --test world_lab/assets/planters/check.test.mjs
```