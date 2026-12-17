# assets/server-racks — server-racks family (World A, wave-3 row w3-01)

Four seeded Blender-built rack/cabinet models for the B4L Suite asset bank: server-rack-42u,
server-rack-24u, gpu-cabinet and blade-chassis. Each carries fan grilles (brass frame, teal bars),
door seams (proud door panel with a real gap to the side panels), cable trays and a live_load
emissive strip. Palette materials only: pal_slate, pal_brass, pal_teal, pal_glass, live_load.
Triangle budget: at most 1,500 per model. Pivot at the base centre, ground at y = 0, metres,
+Y up as glTF wants.

## STUDY note (FIRST-GO, 2026-12-17, written before the first edit of this round)

- **ASKS:** Land this row: (a) the lander sent round 2 back for a scanner read of an email address at
  README.md:23 — the pinned npx spec `@gltf-transform/cli@4.5.1` matches a `word@word.word` pattern;
  (b) four seeded Blender 5.2.6 builds, each ≤ 1,500 triangles, with a GLB (export_apply=True,
  +Y up), a Draco copy and two 512 px Cycles previews; (c) `node --test check.test.mjs` green;
  (d) README with triangles and bytes and the previews linked. The brief's look bar is the real
  ask: previews must read as premium racks, never grey boxes.
- **BEST:** Reuse, do not rebuild. The family layout, geometry and check come from this row's
  round-2 commit 942beee4 (2026-12-17), which the lander passed line-for-line except line 23; the
  scanner workaround is the sibling families' proven pattern (beacons-signs README.md:19-25,
  2026-12-17: hold the CLI pin in a shell variable so no scanner reads it as an address). Palette
  values, bevel settings and the Cycles preview recipe are the sibling canonical pattern
  (world_lab/assets/beacons-signs/make.py:37-45, 2026-12-17). The gap owned here is the look: the
  round-2 previews measured 2026-12-17 read as dark slabs floating in a near-black void — no ground
  plane, sky fill at (0.04, 0.10, 0.20) strength 0.5, slate roughness 0.80, unreadable accents.
- **DATA:** Measured 2026-12-17 in this worktree: round-2 GLBs 33 nodes, 780 tris (42u) and
  696 tris (blade-chassis) over the 1,500 budget; Blender 5.2.6 LTS downloaded from the OCF mirror
  and sha256-verified 2026-12-17 (cb46b4a3…); round-2 previews viewed 2026-12-17; sibling palettes
  and preview recipes read from world_lab/assets/*/make.py 2026-12-17.
- **PLAN:** (1) land the scanner fix (shell-variable pin); (2) rebuild make.py: preview ground
  plane (non-exported), cool sky at sibling strength, satin slate, readable grille/live strip,
  baked world transforms; (3) rebuild all GLBs and previews fresh with Blender 5.2.6; (4) Draco
  copies with the pinned gltf-transform CLI; (5) `node --test`; (6) view all eight previews against
  the bar; (7) README numbers from the fresh build; (8) commit this folder only.
- **DONE-10/10:** blender run prints one line per model with triangles and bounds; 4 GLBs + 4 Draco
  copies + 8 previews on disk; check.test.mjs green; tris ≤ 1,500, world min y ≥ -0.001, palette-only
  material names; previews read as racks with ground contact and readable accents; README numbers
  match the build; no address, name, token or private word anywhere in the folder; only this folder
  committed.

## Build

```
blender -b --factory-startup --python world_lab/assets/server-racks/make.py -- <outdir>
```

Builds all four models from a fixed LCG seed (261217131743, row id w3-01), prints one line per
model with triangles and bounds, then exits 0. For each model it writes `<outdir>/<model>.glb`
(`export_apply=True`, +Y up) and `<outdir>/previews/<model>_{front,rear}.png` (512 px, Cycles CPU,
16 samples, warm sun and cool sky fill, fixed front and rear high angles). A Draco copy of each
GLB is made with (the CLI pin is held in a variable so no scanner reads it as an address):

```
V=4.5.1
npx --yes "@gltf-transform/cli@$V" draco <model>.glb <model>_draco.glb --quantize-color 12
```

Python stdlib only; no network in code or tests.

## Models

| Model | Triangles | GLB bytes | Draco bytes |
|---|---:|---:|---:|
| server-rack-42u | — | — | — |
| server-rack-24u | — | — | — |
| gpu-cabinet | — | — | — |
| blade-chassis | — | — | — |

## Previews

- server-rack-42u: [front](previews/server-rack-42u_front.png) · [rear](previews/server-rack-42u_rear.png)
- server-rack-24u: [front](previews/server-rack-24u_front.png) · [rear](previews/server-rack-24u_rear.png)
- gpu-cabinet: [front](previews/gpu-cabinet_front.png) · [rear](previews/gpu-cabinet_rear.png)
- blade-chassis: [front](previews/blade-chassis_front.png) · [rear](previews/blade-chassis_rear.png)

## Check

```
node --test world_lab/assets/server-racks/check.test.mjs
```