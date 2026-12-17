# agent-worker-bots - a Blender-built model family for World A

Worker bot models for World A's seat agents. Each model shows three poses
(working, waiting, stopped) via morph targets, with a live_state lamp on the
chest and crown of the head that World A's crowd can tint by state.

## Models

| Model | Triangles | Bytes (GLB) | Bytes (meshopt) | Shape Keys | Previews |
|---|---|---:|---:|---|---|
| worker-paid | TBD | TBD | TBD | pose_waiting, pose_stopped | 3 pose PNGs + lineup |
| worker-free | TBD | TBD | TBD | pose_waiting, pose_stopped | 3 pose PNGs + lineup |

### worker-paid
Brass shoulder plates and a brass backpack. The live_state lamps are emissive
white (strength 2) that the Suite tints: working teal #00d4aa, waiting amber
#ff8c42, stopped grey #8a8f98, idle while rows wait red #ff4d4d.

### worker-free
Teal shoulder plates, no backpack. Same pose structure as worker-paid.

## Poses

- **working**: Upright, both arms forward on a small console, head up.
- **waiting**: Arms hanging, head bowed, shoulders dropped.
- **stopped**: Kneeling folded, head down, ~60% of full height.

All poses share the same mesh topology (morph targets), so the crowd can
render them with `InstancedMesh.setMorphAt` using one draw call per model.

## Build

```
blender -b --factory-startup --python world_lab/assets/agent-worker-bots/make.py -- world_lab/assets/agent-worker-bots
```

Meshopt compression (gltf-transform CLI, pinned to 4.5.1):

```
V=4.5.1
npx --yes @gltf-transform/cli@$V meshopt <model>.glb <model>_meshopt.glb --level medium
```

Draco cannot carry morph targets, so meshopt is used instead.

## Check

```
node --test world_lab/assets/agent-worker-bots/check.test.mjs
```

The check verifies: triangle budget ≤ 600, GLB < 400 KB, ground at 0,
one mesh per model, exactly 2 morph targets with correct targetNames,
palette materials only, 512x512 PNG previews, and meshopt compression.