# W-world-w62-01: agent-worker-bots - seat agents as figures in three poses for World A

## INTENT

World A is the lead's (engine's) command map of every system it leads, in the admin's B4L Suite app (three.js 0.186):
every agent a unit, every row a quest, every fault a fire. On 12-17 he rated it 3/10: walls of text and no charts, rockets
as an ugly mass, agents idle while rows wait and he cannot see it, a laggy app, and no sight of how the world helps the
lead lead. The lead's new Suite console is landing now and is not this row; this wave builds the world's own parts.

This row: the WORKER BOT family, one figure per desktop or laptop seat (paid and free seats: 21 of the 77 agents in
the last snapshot). Two models, each at most 600 triangles, each in three poses:
- `worker-paid`: brass shoulder plates and a brass backpack; `worker-free`: teal shoulder plates, no backpack.
- working: upright, both arms forward on a small console, head up. waiting: arms hanging, head bowed, shoulders
  dropped. stopped: kneeling folded, head down, about 60 % of full height.
- the live_state lamp sits on the chest and on the crown of the head, so it reads from above.

World A fault it fixes: the rockets read as an ugly mass and idle agents are invisible. A seat becomes a figure whose
pose and lamp say working, waiting or stopped at a glance.

## FIGURE RULES (shared by W-world-w62-01..04)

- Three states on ONE mesh per model: the base shape is the working pose; shape keys `pose_waiting` and `pose_stopped`
  (same topology) export as glTF morph targets, so W-world-w62-06 (agent-crowd) poses each copy with
  `InstancedMesh.setMorphAt`, one draw call per model.
- Trap: the glTF exporter cannot apply modifiers to a mesh with shape keys. Apply every modifier (Bevel 2 segments)
  first, then add the keys; export with `export_morph=True`.
- `live_state` (emissive strength 2, white base) is the state light the crowd tints: working teal #00d4aa, waiting
  amber #ff8c42, stopped grey #8a8f98, idle while rows wait red #ff4d4d.
- From the admin's high camera (elevation 35-55 degrees) each pose differs in SILHOUETTE, not only in colour.
- Metres: worker 1.0 tall, runner drone 0.45 (pad 1.1 across), phone mast 1.3, lead 1.9; footprint radius at most
  0.45 x height; pivot at the base centre, ground at 0 in every pose.
- Materials only pal_slate (0.16,0.19,0.24), pal_brass (0.78,0.6,0.3, metallic 0.8), pal_teal (0.1,0.62,0.6) and
  live_state. No glass: transmission costs three.js a second scene pass per frame.
- Premium stylized low-poly, bevelled, flat shaded; a preview that reads as a capsule, a box or a cone fails. Reader
  sub-agents before you build, a checker after.

## OPEN ROWS

- W-world-w62-01..04 each own one family folder; W-world-w62-05 (agent-formation) places the figures, W-world-w62-06
  (agent-crowd) draws them. None writes another's folder.
- The landed `units` piece draws agents as boxes; the crowd replaces that look, not its data. engine's ART-HEROES,
  ART-UI and ART-LIGHT rows never write world_lab/assets/.
- No open or landed family makes agent figures; W3-08 drones-carts is traffic, not agents.

## HOW A RUNNER GETS BLENDER (Linux)

`curl -sSfL -o b.tar.xz https://mirrors.ocf.berkeley.edu/blender/release/Blender5.2/blender-5.2.6-linux-x64.tar.xz` (or
download.blender.org/release/Blender5.2/), check it against blender-5.2.6.sha256 from the same folder, `tar xf`; if it fails
on a missing library, `sudo apt-get install -y libxi6 libxxf86vm1 libxfixes3 libxrender1 libgl1 libxkbcommon0 libsm6`.
Never commit Blender itself, only the outputs (each GLB under 400 KB raw).

## DONE WHEN

- `blender -b --factory-startup --python world_lab/assets/agent-worker-bots/make.py -- <outdir>` builds every model, seeded, and
  prints one line per model: triangles, bounds in every pose, shape-key names.
- each model: a GLB (`export_apply=True`, `export_morph=True`) and a meshopt copy
  (`GT=4.5.1; npx --yes "@gltf-transform/cli@$GT" meshopt in out --level medium`; Draco cannot carry morph
  targets; the version sits in a variable because the lander's email scan reads a package and its version joined by @ as an address);
  triangles at most 600 per model; only the materials above.
- previews, 512 px, Cycles CPU 16 samples, warm sun and cool sky fill: per model and pose one image (azimuth 45,
  elevation 40, live_state lit in that pose's colour for the preview only), plus `agent-worker-bots-lineup.png`: every model in
  all three poses side by side from elevation 55, the admin's view. Look at them before you push.
- `node --test world_lab/assets/agent-worker-bots/check.test.mjs` passes: it parses each GLB's JSON chunk with no package and
  checks the triangle budget (index counts / 3), one mesh per model, every primitive with exactly 2 morph targets and `extras.targetNames` equal to pose_waiting and pose_stopped, the lowest point of every pose
  (base POSITION min y plus the target's min y) at or above -0.001, the material names, and EXT_meshopt_compression
  on each meshopt copy.
- README.md: each model's triangles, bytes (GLB and meshopt) and shape keys, every preview and the lineup linked.

## FILES

- world_lab/assets/agent-worker-bots/make.py (new)
- world_lab/assets/agent-worker-bots/check.test.mjs (new)
- world_lab/assets/agent-worker-bots/README.md (new)
- world_lab/assets/agent-worker-bots/models/ (new: each model's agent-worker-bots-<model>.glb and agent-worker-bots-<model>_meshopt.glb)
- world_lab/assets/agent-worker-bots/previews/ (new: agent-worker-bots-<model>-<pose>.png per model and pose and agent-worker-bots-lineup.png)
