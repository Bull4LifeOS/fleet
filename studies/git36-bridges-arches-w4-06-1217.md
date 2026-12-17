# STUDY note - bridges & arches 3D family (W-world-w4-06)

- Slug: bridges-arches-w4-06
- Date: 2026-12-17
- Row: t_2612171552216175e3
- FILES: world_lab/assets/bridges/{make.py,check.test.mjs,README.md}, world_lab/assets/bridges/models/, world_lab/assets/bridges/previews/

## STUDY note (FIRST-GO, five parts)

**ASKS:** World A's look is 1/10: places read as isolated islands. This row builds the
bridges & arches family for the World A 3D library: 3 variants that JOIN places, each
<= 1,200 triangles, exported as GLB (export_apply=True) in our palette (pal_slate,
pal_brass, pal_teal) with a Draco copy, two 512 px previews from 2 fixed angles
(Cycles CPU, 16 samples, warm sun + cool sky fill). Runner parts go only in
world_lab/assets/bridges/; nothing else. DONE WHEN: (1) `blender -b --factory-startup
--python make.py -- <outdir>` builds all 3 seeded, one line per model with triangles
and bounds; (2) each model ships GLB + Draco (`npx --yes @gltf-transform/cli@4.5.1
draco in out --quantize-color 12`) + 2 previews, tris <= 1,200, pivot at base centre,
ground at z=0, metres, palette materials; (3) `node --test check.test.mjs` passes
(GL JSON-chunk parse, tri budget, min y >= -0.001, material names); (4) README.md
with family, per-model tris/bytes, 2 previews linked.

**BEST:** The repo's own landed families are the precedent to extend, not to rewrite:
power-stations/make.py (module-level imports, GLB_MAX_BYTES 400 KB, TRI_BUDGET 1200 -
the same budget this row's brief sets) and beacons-signs (pal_slate/pal_brass/pal_teal/
pal_glass identical values; preview recipe az45el34/az215el34). Their shared core:
Family helper + _finish (name, paint, 2-seg bevel, shade_flat), box/cylinder/ring, a
recentre() that bakes transforms so the GLB accessors carry world bounds (ground 0),
export_glb with export_apply=True + export_yup=True, setup_lighting (cool sky bg
strength 0.85 + one warm SUN energy 3.2), setup_render (Cycles CPU 16 samples seed=SEED
512 px), make_camera (lens 45, sensor VERTICAL 40), add_preview_ground (48 m plane at
z=-0.004), render_preview framed on the bounds diagonal. Bridges differ only in
BUILDERS: deck + railing + piers, arches as half-torus ring segments, cable stays,
all kept under the 1,200-tri cap with 8-gon cylinders and 2-seg bevels.

**DATA:** Repo evidence (2026-12-17): world_lab/assets/ holds 6 landed families
(beacons-signs, cranes-gantries, pipes-conduits, power-stations, rocks-cliffs,
signal-boxes); their check.test.mjs files enforce GLB <= 400 KB, a per-family tri
budget (300-1500), min y >= -0.001, palette-only material names, a _draco.glb per
model with KHR_draco_geometry_compression, and 512x512 PNG previews from two fixed
angles. Palette values are identical across families (pal_slate (0.16,0.19,0.24),
pal_brass (0.78,0.60,0.30) metallic 0.8, pal_teal (0.10,0.62,0.60)); world_look never
references world_lab/assets GLBs yet, so family-internal consistency is the only
consumer contract. Blender 5.2.6 LTS runs headless on this Linux machine (tarball
verified against blender-5.2.6.sha256 from mirrors.ocf.berkeley.edu, 2026-12-17); no
pytest test covers world_lab/assets, the gate is each family's own node --test.
No prior art for bridges/arches in repo (grep 2026-12-17: absent).

**PLAN:** (1) make.py from the power-stations/beacons-signs core verbatim where
conventions are shared, with SEED=20261217, PREFIX "bridges-", TRI_BUDGET=1200, three
BUILDERS: arch (stone deck on piers + 2 arches), span (cantilever/suspension deck
with cable stays + towers), viaduct (multi-arch arcade). Materials: pal_slate stone,
pal_brass fittings, pal_teal accents - only these three (no live_* this family). (2)
Build with Blender 5.2.6 headless, one line per model with tris+bounds+bytes; assert
tris <= 1200 and bytes <= 400 KB inside build_one so a bad model fails the build, not
the check. (3) check.test.mjs per family convention: 12-byte GLB header + JSON chunk
parse, tri budget, min y >= -0.001, palette material names, draco extension, 512x512
previews that differ per angle. (4) Draco copies via npx gltf-transform 4.5.1
pinned. (5) README.md: family, models table (tris/bytes), 2 previews linked per model.

**DONE-10/10:** all 3 variants built by the seeded make.py with printed tri/bounds
lines; each has GLB + _draco.glb + 2 previews; node --test passes; README complete;
full pytest suite green (this row adds no python tests); every function in make.py
and check.test.mjs exercised by the 3-model build + the node check output.