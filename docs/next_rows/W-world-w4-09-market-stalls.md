# W-world-w4-09: market stalls & kiosks 3D family

## INTENT

World A's admin-rated look is 1/10 because buildings and props read as primitives (cones, boxes, rings) and the places have no market traffic reading. Blender 5.2.6 LTS runs headless on the laptop and on any Linux runner. This wave builds the 3D library World A draws from. This row is the market stalls and kiosks family: 4 variants with a live_stall reading that a live reading can drive, each under 700 triangles, exported as GLB in our palette (pal_slate, pal_brass, pal_teal, pal_glass, live_stall) with a Draco copy and two 512 px previews. Runner parts go in world_lab/assets/market-stalls/; nothing else.

## OPEN ROWS

No other open row writes world_lab/assets/market-stalls/. Hero buildings (10 per place) are made by engine's sub-agent on the laptop (tmp/heroes_1217); no runner makes a hero. ART-HEROES, ART-UI and ART-LIGHT do not write world_lab/assets/.

## HOW A RUNNER GETS BLENDER (Linux)

`curl -sSfL -o b.tar.xz https://mirrors.ocf.berkeley.edu/blender/release/Blender5.2/blender-5.2.6-linux-x64.tar.xz` (or
download.blender.org/release/Blender5.2/), check it against blender-5.2.6.sha256 from the same folder, `tar xf`; if it fails
on a missing library, `sudo apt-get install -y libxi6 libxxf86vm1 libxfixes3 libxrender1 libgl1 libxkbcommon0 libsm6`.
Never commit Blender itself, only the outputs (each GLB under 400 KB raw).

## DONE WHEN

1. `blender -b --factory-startup --python world_lab/assets/market-stalls/make.py -- <outdir>` builds all 4 variants, seeded, printing one line per model with triangles and bounds.
2. Each model: a GLB (export_apply=True), a Draco copy (`npx --yes @gltf-transform/cli@4.5.1 draco in out --quantize-color 12`), a 512 px preview from 2 fixed angles (Cycles CPU, 16 samples, warm sun + cool sky fill); triangles <= 700 per model; pivot at base centre, ground at z=0, metres; materials named pal_slate, pal_brass, pal_teal, pal_glass or live_stall.
3. `node --test world_lab/assets/market-stalls/check.test.mjs` passes: parses each GLB's JSON chunk (12-byte header, then JSON chunk), checks triangle budget, bounds' min y >= -0.001, material names.
4. README.md in the folder: family, models, triangles and bytes per model, 2 previews linked.

## FILES

- world_lab/assets/market-stalls/make.py (new)
- world_lab/assets/market-stalls/check.test.mjs (new)
- world_lab/assets/market-stalls/README.md (new)
- world_lab/assets/market-stalls/models/ (new: each model's market-stalls-<name>.glb and market-stalls-<name>_draco.glb)
- world_lab/assets/market-stalls/previews/ (new: each model's two market-stalls-<name>-<angle>.png)
