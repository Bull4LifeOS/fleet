# agent-phone-masts - phone mast figures for World A's phone seats

One figure (`phone-mast`) per phone seat for World A: a tripod foot, a
telescoping mast, a portrait phone-slab head whose screen face is `live_state`,
and two small signal arcs beside the head. Built by the seeded bpy script
`make.py`, exported as GLB (`export_apply=True`, `export_morph=True`, +Y up)
with a meshopt-compressed copy, and rendered as 512 px Cycles previews.
Triangle budget: at most 500 per model. Pivot at the base centre, ground at 0,
metres; phone mast 1.3 m tall, footprint radius 0.45 m (= 0.45 x height).

Three poses on ONE mesh via shape keys: `pose_waiting` (mast half retracted,
arcs folded flat against the head) and `pose_stopped` (mast collapsed, head
lying flat on the tripod); the basis is the working pose. From the admin's high
camera (elevation 35-55 degrees) each pose differs in silhouette, not only in
colour.

Materials only: `pal_slate`, `pal_brass`, `pal_teal` and `live_state` (emissive
strength 2, white base - the state light the crowd tints). No glass or
transmission.

## Build

```
blender -b --factory-startup --python world_lab/assets/agent-phone-masts/make.py -- world_lab/assets/agent-phone-masts
```

Meshopt copy (the gltf-transform CLI, pinned to 4.5.1; the version sits in a
shell variable so no scanner reads the pin as an address):

```
GT=4.5.1
npx --yes "@gltf-transform/cli@$GT" meshopt world_lab/assets/agent-phone-masts/models/agent-phone-masts-phone-mast.glb world_lab/assets/agent-phone-masts/models/agent-phone-masts-phone-mast_meshopt.glb --level medium
```

Draco is deliberately not used: meshopt targets cannot carry morph targets.

## Models

| Model | Triangles | GLB bytes | Meshopt bytes | Shape keys | Preview |
|---|---:|---:|---:|---|---|
| phone-mast | 488 | 124664 | 38480 | Basis, pose_waiting, pose_stopped | ![phone-mast](previews/agent-phone-masts-phone-mast-working.png) |

Lineup - every pose side by side from elevation 55, the admin's view:

![lineup](previews/agent-phone-masts-lineup.png)

Per-pose previews (azimuth 45, elevation 40; `live_state` lit in the pose colour
for the preview only):

![waiting](previews/agent-phone-masts-phone-mast-waiting.png)
![working](previews/agent-phone-masts-phone-mast-working.png)
![stopped](previews/agent-phone-masts-phone-mast-stopped.png)

## Check

```
node --test world_lab/assets/agent-phone-masts/check.test.mjs
```
