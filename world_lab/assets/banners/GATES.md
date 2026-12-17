# GATES - t_2612171552352b7526 SL-X W-world-w4-10: banners & flags 3D family

One row, four gates (the brief's DONE WHEN), each with a runnable CHECK and an EXPECT substring that must
appear in the check's own output. Evidence lines hold the deciding lines of that output.

## g1 build script builds all 4 variants, seeded, one line per model with triangles and bounds

- CHECK: `cd /home/runner/work/fleet/burst_work/t_2612171552352b7526 && /tmp/blender-5.2.6-linux-x64/blender -b --factory-startup --python world_lab/assets/banners/make.py -- world_lab/assets/banners 2>&1 | tail -12`
- EXPECT: `built 4 model(s) in`

## g2 each model ships GLB (export_apply) + Draco copy + two 512px previews; <=400 tris; palette materials; pivot at base centre, ground at z=0

- CHECK: `cd /home/runner/work/fleet/burst_work/t_2612171552352b7526 && node --test world_lab/assets/banners/check.test.mjs 2>&1 | tail -15`
- EXPECT: `# pass 11`

## g3 the draco copies are really draco-compressed by gltf-transform 4.5.1

- CHECK: `cd /home/runner/work/fleet/burst_work/t_2612171552352b7526 && node --test world_lab/assets/banners/check.test.mjs 2>&1 | grep -c "KHR_draco_geometry_compression"`
- EXPECT: `2`

## g4 README.md in the folder: family, models, triangles and bytes per model, 2 previews linked

- CHECK: `cd /home/runner/work/fleet/burst_work/t_2612171552352b7526 && grep -c "previews/banners-" world_lab/assets/banners/README.md && grep -c "^| " world_lab/assets/banners/README.md`
- EXPECT: `8`

## g5 the repo suite still passes (the row must not break anything else)

- CHECK: `cd /home/runner/work/fleet/burst_work/t_2612171552352b7526 && python3 -m pytest -q 2>&1 | tail -2`
- EXPECT: `6163 passed`