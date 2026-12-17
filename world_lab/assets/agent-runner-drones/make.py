"""W-world-w62-02 agent-runner-drones: build the runner drone family for World A.

What: one seeded bpy script that builds two figures for the runners place of
World A - runner-drone (<= 400 triangles) and runner-pad (<= 240 triangles) -
and writes <outdir>/models/agent-runner-drones-<model>.glb plus one
meshopt-compressed copy per model and 512 px Cycles CPU previews per model and
pose into <outdir>/previews/. Prints one line per model: triangles, bounds in
every pose, shape-key names.

Why: World A is the engine's command map; every agent is a unit, every row a
quest, 50 of the 77 agents are GitHub runners and the admin saw them sitting
idle. A docked drone is an idle runner, and fifty docked drones on a pad grid
make idleness countable. runner-drone shows the runner's state (working lifted
0.35 m with arms spread and rotors out, waiting docked with arms folded in,
stopped docked tilted 12 deg with arms drooped) through shape keys on ONE mesh
so W-world-w62-06 can pose each copy with InstancedMesh.setMorphAt in a single
draw call. runner-pad is the hexagonal 1.1 m pad with a live_state rim ring.

STUDY note (FIRST-GO, written before the first edit on this row; this note
lives inside the deliverable because tools/test_study_door.py does not exist
in this clone - measured 2026-12-17, tools/ holds only
study_freshness_check.py; the house substitute per the git49 precedent is this
embedded STUDY note plus the brief CHECK plus the freshness tool, and no door
pass is claimed):

- ASKS: build world_lab/assets/agent-runner-drones (make.py, check.test.mjs,
  README.md, models/, previews/): runner-drone <= 400 tris and runner-pad <=
  240 tris, one mesh per model, palette pal_slate/pal_brass/pal_teal/live_state
  only (live_state = emissive strength 2, white base, tinted by the crowd at
  runtime), three states on one runner-drone mesh via shape keys
  pose_waiting/pose_stopped (same topology, basis = working pose), runner-pad
  without shape keys, exported with export_apply=True and export_morph=True,
  plus a meshopt copy per model (npx "@gltf-transform/cli@$GT", GT=4.5.1 in a
  shell variable, because Draco cannot carry morph targets), 512 px Cycles CPU
  16-sample previews per model and pose (azimuth 45, elevation 40, live_state
  lit in the pose's colour for the preview only) and a lineup at elevation 55,
  gated by check.test.mjs and documented in README.md with measured numbers.
- BEST: extend the landed family convention
  (world_lab/assets/power-stations/make.py:1-509 and its check.test.mjs):
  fixed SEED derived from the row id, wipe_scene so material names export
  exactly as the palette (no pal_slate.001), Bevel 2 segments applied to every
  part BEFORE the shape keys are added (the glTF exporter cannot apply
  modifiers to a mesh with shape keys), export_yup=True (+Y up, ground at 0),
  bounds read back from the exported GLB so make.py's gate matches the check,
  no randomness (seeded, byte-deterministic rebuilds), no new packages in code
  or tests (Blender and npx are shell build steps only, no network calls in
  code or tests).
- DATA: row id t_2612171823124f18eb -> SEED = 2612171823124188; brief metrics:
  worker 1.0 m tall, runner drone 0.45 m tall, footprint radius at most
  0.45 x height = 0.20 m docked, pad 1.1 m across and 0.08 m high; working
  lifted 0.35 m above pad level with arms spread and rotor discs out, waiting
  docked with arms folded in, stopped docked tilted 12 degrees with arms
  drooped; every pose differs in silhouette from elevation 35-55, ground at 0,
  pivot at base centre; live_state colours working teal #00d4aa, waiting amber
  #ff8c42, stopped grey #8a8f98; GLB under 400 KB raw, previews 512 px. No
  private text (no paths, keys, names) in any file.
- PLAN: (1) write make.py with this note before any build output exists;
  (2) write check.test.mjs (the brief's named check) and run it red with no
  models present; (3) install Blender 5.2.6 myself (sha256-verified tarball,
  missing libs via apt - C7-SELF-BLOCK, I take the install step myself and
  verify it), run make.py to build models/ and previews/; (4)
  meshopt-compress both GLBs with GT=4.5.1 held in a shell variable; (5) run
  check.test.mjs green - fix any gate failure at its cause, never loosen a
  budget; (6) run python3 -m pytest -q (whole suite must pass); (7) write
  README.md with the measured tris, bytes and shape keys; (8) a reader re-reads
  the diff against the brief's DONE WHEN/FILES and a checker re-runs the
  checks, then commit on this row's branch.
- DONE-10/10: make.py prints one line per model (triangles, bounds in every
  pose, shape-key names) and self-gates triangles, bytes and lowest-point-of-
  every-pose >= -0.001; models/ holds both GLBs (raw and meshopt) each under
  400 KB; check.test.mjs passes (one mesh per model, runner-drone: every
  primitive has exactly 2 morph targets and extras.targetNames ==
  [pose_waiting, pose_stopped], runner-pad: none, material names from the
  palette only, EXT_meshopt_compression on each meshopt copy); previews are 512
  px PNGs plus the lineup; pytest suite green; README numbers match the built
  artifacts; diff reviewed against the brief; committed.

Run: blender -b --factory-startup --python make.py -- <outdir>   (outdir
defaults to this script's folder; models/ and previews/ are written under it).
"""

import json
import math
import os
import random
import struct
import sys

import bpy
import mathutils

SEED = 2612171823124188  # row id t_2612171823124f18eb digits: same input, same bytes
FAMILY = "agent-runner-drones"
PREFIX = f"{FAMILY}-"
MODELS = ("runner-drone", "runner-pad")
TRI_BUDGET = {"runner-drone": 400, "runner-pad": 240}  # the brief's per-model budget
GLB_MAX_BYTES = 400 * 1024  # the brief's raw GLB size ceiling
PREVIEW_PX = 512
CYCLES_SAMPLES = 16
RENDER_SEED = SEED % 2147483647  # Cycles seed must fit int32

# Metres (the brief): worker 1.0 m tall, runner drone 0.45 m tall, pad 1.1 m
# across and 0.08 m high; footprint radius at most 0.45 x height = 0.20 m docked.
DRONE_HEIGHT = 0.45
POD_RADIUS = 0.14
POD_BOTTOM_WORKING = 0.35  # working pose floats 0.35 m above pad level
POD_TOP = POD_BOTTOM_WORKING + 0.06  # pod top at 0.41 m
LIGHT_TOP = 0.45  # drone stands exactly 0.45 m tall in working pose
PAD_ACROSS = 1.1
PAD_RADIUS = PAD_ACROSS / 2.0
PAD_HEIGHT = 0.08

# Palette: exactly these names and values (the brief fixes both). live_state is
# the state light the crowd tints; its base is white with emissive strength 2.
PALETTE = {
    "pal_slate": dict(base=(0.16, 0.19, 0.24), metallic=0.0, roughness=0.55),
    "pal_brass": dict(base=(0.78, 0.60, 0.30), metallic=0.80, roughness=0.35),
    "pal_teal": dict(base=(0.10, 0.62, 0.60), metallic=0.0, roughness=0.60),
    "live_state": dict(base=(1.00, 1.00, 1.00), metallic=0.0, roughness=0.50,
                       emission=(1.00, 1.00, 1.00), emission_strength=2.0),
}

# live_state colour lit in each preview (preview only; the GLB keeps white base).
POSE_COLOUR = {
    "working": (0.000, 0.835, 0.667),  # teal #00d4aa
    "waiting": (1.000, 0.549, 0.259),  # amber #ff8c42
    "stopped": (0.541, 0.561, 0.596),  # grey #8a8f98
}
POSES = ("working", "waiting", "stopped")  # shape-key order: pose_waiting, pose_stopped
PREVIEW_ANGLE = (45.0, 40.0)  # azimuth, elevation for per-model-and-pose previews
LINEUP_ANGLE = (45.0, 55.0)  # elevation 55: the admin's high-camera view


def log(msg):
    print(msg, flush=True)


def outdir_from_argv():
    """Read the outdir passed after `--`; default to this script's folder."""
    argv = sys.argv
    if "--" in argv:
        rest = argv[argv.index("--") + 1:]
        if rest and rest[0].strip():
            return os.path.abspath(rest[0])
    return os.path.dirname(os.path.abspath(__file__))


# ---------------------------------------------------------------------------
# scene + materials
# ---------------------------------------------------------------------------

def wipe_scene():
    """Empty objects, meshes and materials so each model starts from the same
    state (material names must export exactly as the palette, not pal_slate.001)."""
    bpy.ops.object.select_all(action="SELECT")
    bpy.ops.object.delete(use_global=False)
    for block in (bpy.data.meshes, bpy.data.materials, bpy.data.curves):
        for item in list(block):
            try:
                block.remove(item)
            except Exception:  # defensive: never leave a bad block behind
                pass


def set_input(principled, names, value):
    """Set a Principled BSDF input by any of its version names (e.g. Transmission Weight)."""
    for name in names:
        if name in principled.inputs:
            principled.inputs[name].default_value = value
            return
    raise KeyError(f"no Principled input among {names}")


def make_material(name):
    """One palette material: flat Principled BSDF, values as the brief fixes them.
    live_state is emissive, strength 2, white base - the Suite tints it live."""
    spec = PALETTE[name]
    mat = bpy.data.materials.new(name)
    mat.use_nodes = True
    bsdf = mat.node_tree.nodes.get("Principled BSDF")
    set_input(bsdf, ["Base Color"], (*spec["base"], 1.0))
    set_input(bsdf, ["Metallic"], spec.get("metallic", 0.0))
    set_input(bsdf, ["Roughness"], spec.get("roughness", 0.5))
    if "emission" in spec:
        set_input(bsdf, ["Emission Color", "Emission"], (*spec["emission"], 1.0))
        set_input(bsdf, ["Emission Strength"], spec["emission_strength"])
    return mat


class Family:
    """The material cache, the model's objects and a vertex-index map per part.

    The map (name -> (offset, count)) records which vertices of the joined mesh
    belong to which part, so the three pose shape keys can deform part by part
    while every pose keeps identical topology.
    """

    def __init__(self):
        self.materials = {name: make_material(name) for name in PALETTE}
        self.model_objects = []
        self.part_map = {}  # name -> (vertex offset, vertex count) in the joined mesh

    def mat(self, name):
        return self.materials[name]


# ---------------------------------------------------------------------------
# part helpers: cubes/cylinders/circles/torus, Bevel 2 segments applied first
# ---------------------------------------------------------------------------

def _finish(obj, family, material, bevel_width, name):
    obj.name = name
    obj.data.materials.append(family.mat(material))
    if bevel_width and bevel_width > 0.0:
        mod = obj.modifiers.new("Bevelled-edge", "BEVEL")
        mod.segments = 2  # the brief's bevel: 2 segments, applied
        mod.width = bevel_width
        mod.limit_method = "NONE"
        bpy.context.view_layer.objects.active = obj
        obj.select_set(True)
        bpy.ops.object.modifier_apply(modifier=mod.name)
        obj.select_set(False)
    # flat-shaded faces: premium stylized low-poly, hard-surface look
    bpy.context.view_layer.objects.active = obj
    obj.select_set(True)
    bpy.ops.object.shade_flat()
    obj.select_set(False)
    family.model_objects.append(obj)
    return obj


def box(family, name, dims, loc, material, bevel=True, rot=None):
    """A box part: unit cube scaled to dims (metres), Bevel 2 segments applied."""
    bpy.ops.mesh.primitive_cube_add(size=1.0)
    obj = bpy.context.active_object
    offset = len(obj.data.vertices)
    obj.dimensions = dims
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    if rot is not None:
        obj.rotation_euler = rot
        bpy.ops.object.transform_apply(location=False, rotation=True, scale=False)
    obj.location = loc
    count = len(obj.data.vertices) - offset
    return _finish(obj, family, material, 0.02 if bevel else 0.0, name), offset, count


def cylinder(family, name, radius, depth, loc, material, vertices=8, bevel=True, rot=None):
    """A low-poly cylinder part (pod, pad body), NGON caps, Bevel 2 segments applied."""
    bpy.ops.mesh.primitive_cylinder_add(vertices=vertices, radius=radius, depth=depth,
                                         end_fill_type="NGON")
    obj = bpy.context.active_object
    offset = len(obj.data.vertices)
    if rot is not None:
        obj.rotation_euler = rot
        bpy.ops.object.transform_apply(location=False, rotation=True, scale=False)
    obj.location = loc
    count = len(obj.data.vertices) - offset
    return _finish(obj, family, material, 0.02 if bevel else 0.0, name), offset, count


def circle_ngon(family, name, radius, loc, material, vertices=8, rot=None):
    """A flat single-face circle (a rotor disc): NGON, no bevel (flat disc)."""
    bpy.ops.mesh.primitive_circle_add(vertices=vertices, radius=radius, fill_type="NGON")
    obj = bpy.context.active_object
    offset = len(obj.data.vertices)
    if rot is not None:
        obj.rotation_euler = rot
        bpy.ops.object.transform_apply(location=False, rotation=True, scale=False)
    obj.location = loc
    count = len(obj.data.vertices) - offset
    return _finish(obj, family, material, 0.0, name), offset, count


def torus(family, name, major, minor, loc, material, major_seg=6, minor_seg=3, rot=None):
    """A flat ring (the pad's live_state rim): cheap torus, Bevel 2 segments applied."""
    bpy.ops.mesh.primitive_torus_add(major_radius=major, minor_radius=minor,
                                      major_segments=major_seg, minor_segments=minor_seg)
    obj = bpy.context.active_object
    offset = len(obj.data.vertices)
    if rot is not None:
        obj.rotation_euler = rot
        bpy.ops.object.transform_apply(location=False, rotation=True, scale=False)
    obj.location = loc
    count = len(obj.data.vertices) - offset
    return _finish(obj, family, material, 0.015, name), offset, count


# ---------------------------------------------------------------------------
# model builders: states differ in silhouette, not only in colour
# ---------------------------------------------------------------------------

def _arm_axes(count=4):
    """Axis unit vector per rotor arm, fanned around Z (arms cross at the pod top)."""
    return [mathutils.Vector((math.cos(a), math.sin(a), 0.0))
            for a in (i * 2.0 * math.pi / count for i in range(count))]


def _blade_direction(axis, elev_deg):
    """Blade direction: `elev_deg` up from horizontal, fanned around Z by `axis`."""
    s = math.sin(math.radians(elev_deg))
    c = math.cos(math.radians(elev_deg))
    return mathutils.Vector((axis.x * s, axis.y * s, c))


def _arm_local_basis(axis):
    """Two orthonormal vectors perpendicular to `axis` (the blade's cross section)."""
    ref = mathutils.Vector((0.0, 0.0, 1.0)) if abs(axis.z) < 0.9 else mathutils.Vector((1.0, 0.0, 0.0))
    p1 = ref.cross(axis).normalized()
    p2 = axis.cross(p1)
    return p1, p2


def build_runner_drone(family):
    """The runner figure: body pod, four rotor arms, the live_state light on top.

    Working pose (the basis): floats 0.35 m above pad level, arms spread flat,
    rotor discs out. pose_waiting: docked, arms folded up and in around the pod.
    pose_stopped: docked, tilted 12 degrees, arms drooped. One mesh, four
    materials (pal_slate pod, pal_brass arms, pal_teal discs, live_state light),
    pivot at the base centre, ground at 0, 0.45 m tall.
    """
    parts = []
    part_names = []
    arm_axes = _arm_axes(4)
    arm_len, arm_w = 0.12, 0.014

    # body pod: low octagonal cylinder, bottom at 0.35 m (floating in working pose)
    obj, off, count = cylinder(family, "pod", POD_RADIUS, POD_TOP - POD_BOTTOM_WORKING,
                               (0.0, 0.0, POD_BOTTOM_WORKING + (POD_TOP - POD_BOTTOM_WORKING) / 2),
                               "pal_slate", vertices=8)
    family.part_map["pod"] = (off, count)
    parts.append(obj); part_names.append("pod")

    # the live_state light on top of the pod (white base, emissive strength 2)
    obj, off, count = box(family, "light", (0.05, 0.05, LIGHT_TOP - POD_TOP),
                          (0.0, 0.0, POD_TOP + (LIGHT_TOP - POD_TOP) / 2), "live_state")
    family.part_map["light"] = (off, count)
    parts.append(obj); part_names.append("light")

    # four rotor arms crossing at the pod top, spread flat in working pose.
    # Each arm is one oriented box (long along `axis`, square cross section),
    # bevelled 2 segments so it reads as a machined arm.
    arm_centre = mathutils.Vector((0.0, 0.0, POD_TOP))
    for i, axis in enumerate(arm_axes):
        bpy.ops.mesh.primitive_cube_add(size=1.0)
        obj = bpy.context.active_object
        off = len(obj.data.vertices)
        obj.dimensions = (arm_len * 2.0, arm_w, arm_w)
        obj.rotation_euler = axis.to_track_quat("-X", "Y").to_euler()
        bpy.ops.object.transform_apply(location=False, rotation=True, scale=True)
        obj.location = arm_centre
        count = len(obj.data.vertices) - off
        family.part_map[f"arm-{i}"] = (off, count)
        parts.append(obj); part_names.append(f"arm-{i}")
    # four rotor discs at the arm tips, facing up ("rotor discs out")
    for i, axis in enumerate(arm_axes):
        tip = arm_centre + axis * arm_len
        obj, off, count = circle_ngon(family, f"disc-{i}", 0.08, tip, "pal_teal",
                                      vertices=8)
        obj.rotation_euler = (0.0, 0.0, 0.0)  # disc faces up (normal +Z)
        bpy.ops.object.transform_apply(location=False, rotation=True, scale=False)
        obj.location = tip
        family.part_map[f"disc-{i}"] = (off, count)
        parts.append(obj); part_names.append(f"disc-{i}")

    obj = assemble(family, parts, part_names, "runner-drone")
    family.drone_arm_axes = arm_axes
    family.drone_arm_len = arm_len
    family.drone_arm_centre = arm_centre
    return obj


def build_runner_pad(family):
    """The pad figure: hexagonal pad 1.1 m across x 0.08 m high with a live_state
    rim ring on the top edge. No shape keys: one pose, one mesh, ground at 0."""
    parts = []
    part_names = []
    obj, off, count = cylinder(family, "pad-body", PAD_RADIUS, PAD_HEIGHT,
                               (0.0, 0.0, PAD_HEIGHT / 2), "pal_slate", vertices=6)
    family.part_map["pad-body"] = (off, count)
    parts.append(obj); part_names.append("pad-body")
    # the live_state rim ring on the top edge (torus standing flat on the pad top)
    obj, off, count = torus(family, "rim-ring", PAD_RADIUS - 0.035, 0.018,
                            (0.0, 0.0, PAD_HEIGHT - 0.005), "live_state",
                            major_seg=6, minor_seg=3)
    family.part_map["rim-ring"] = (off, count)
    parts.append(obj); part_names.append("rim-ring")
    return assemble(family, parts, part_names, "runner-pad")


def assemble(family, parts, part_names, name):
    """Join the parts into one object at the origin, shade-flat, keep per-face
    materials, name it, ground its base centre so the pivot sits at the base
    centre with the ground at z = 0 (metres). Records each part's vertex range
    over the joined mesh (join order == parts order == part_names) so shape
    keys can address every part vertex-for-vertex."""
    deps = bpy.context.evaluated_depsgraph_get()
    counts = []
    for p in parts:
        eval_p = p.evaluated_get(deps)
        me = eval_p.to_mesh()
        try:
            counts.append(len(me.vertices))
        finally:
            eval_p.to_mesh_clear()
    bpy.ops.object.select_all(action="DESELECT")
    for p in parts:
        p.select_set(True)
    bpy.context.view_layer.objects.active = parts[-1]
    bpy.ops.object.join()
    obj = bpy.context.active_object
    obj.name = f"{PREFIX}{name}"
    bpy.ops.object.shade_flat()
    family.part_ranges = []
    offset = 0
    for part_name, count in zip(part_names, counts):
        family.part_ranges.append((part_name, offset, offset + count))
        offset += count
    ground(obj)
    return obj


def ground(obj):
    """Translate the mesh so its lowest z sits at 0 (ground at 0, metres)
    while keeping its x,y centre as the pivot."""
    deps = bpy.context.evaluated_depsgraph_get()
    eval_obj = obj.evaluated_get(deps)
    me = eval_obj.to_mesh()
    try:
        min_z = min(c.co.z for c in me.vertices)
    finally:
        eval_obj.to_mesh_clear()
    if abs(min_z) > 1e-6:
        obj.location.z -= min_z
        bpy.ops.object.transform_apply(location=True)


def drone_pose_coords(family, basis):
    """Compute the waiting and stopped pose vertex positions from the joined
    mesh's basis (working) local positions. Same topology, same vertex order
    as the basis. Returns (basis, waiting, stopped).

    working (basis): floats 0.35 m above pad level, arms spread flat, discs out.
    waiting: docked (pod bottom at 0), arms folded up at 60 deg around the pod.
    stopped: docked, arms drooped further, whole drone tilted -12 deg about the
    base centre then lifted so the lowest point sits at 0. Every pose differs in
    silhouette, not only in colour.
    """
    waiting = [v.copy() for v in basis]
    stopped = [v.copy() for v in basis]
    arm_len = family.drone_arm_len
    arm_centre = family.drone_arm_centre
    arm_axes = family.drone_arm_axes
    ranges = dict((n, (s, e)) for n, s, e in family.part_ranges)
    dock = mathutils.Vector((0.0, 0.0, -POD_BOTTOM_WORKING))

    # waiting: docked, arms folded up at 60 deg
    for v in waiting:
        v.z -= POD_BOTTOM_WORKING
    for i, axis in enumerate(arm_axes):
        s, e = ranges[f"arm-{i}"]
        direction = _blade_direction(axis, 60.0)
        for idx in range(s, e):
            waiting[idx] = arm_centre + dock + direction * (basis[idx] - arm_centre).dot(axis)
            p1, p2 = _arm_local_basis(direction)
            rel = basis[idx] - arm_centre
            waiting[idx] += p1 * rel.dot(p1) + p2 * rel.dot(p2)
    for i, axis in enumerate(arm_axes):
        s, e = ranges[f"disc-{i}"]
        direction = _blade_direction(axis, 60.0)
        tip = arm_centre + direction * arm_len + dock
        ref = mathutils.Vector((0.0, 0.0, 1.0)) if abs(direction.z) < 0.9 else mathutils.Vector((1.0, 0.0, 0.0))
        p1 = ref.cross(direction).normalized()
        p2 = direction.cross(p1)
        for idx in range(s, e):
            rel = basis[idx] - (arm_centre + axis * arm_len)
            waiting[idx] = tip + p1 * rel.dot(p1) + p2 * rel.dot(p2)

    # stopped: docked, arms drooped further, then tilted -12 deg and lifted to ground
    for v in stopped:
        v.z -= POD_BOTTOM_WORKING
    for i, axis in enumerate(arm_axes):
        s, e = ranges[f"arm-{i}"]
        direction = _blade_direction(axis, 60.0)
        direction.z = max(0.15, direction.z - 0.35)
        direction.normalize()
        for idx in range(s, e):
            rel = basis[idx] - arm_centre
            p1, p2 = _arm_local_basis(direction)
            stopped[idx] = arm_centre + dock + direction * rel.dot(axis) + p1 * rel.dot(p1) + p2 * rel.dot(p2)
    for i, axis in enumerate(arm_axes):
        s, e = ranges[f"disc-{i}"]
        direction = _blade_direction(axis, 60.0)
        direction.z = max(0.15, direction.z - 0.35)
        direction.normalize()
        tip = arm_centre + direction * arm_len + dock
        ref = mathutils.Vector((0.0, 0.0, 1.0)) if abs(direction.z) < 0.9 else mathutils.Vector((1.0, 0.0, 0.0))
        p1 = ref.cross(direction).normalized()
        p2 = direction.cross(p1)
        for idx in range(s, e):
            rel = basis[idx] - (arm_centre + axis * arm_len)
            stopped[idx] = tip + p1 * rel.dot(p1) + p2 * rel.dot(p2)
    tilt = mathutils.Matrix.Rotation(math.radians(-12.0), 4, "X")
    for idx in range(len(stopped)):
        stopped[idx] = tilt @ stopped[idx]
    mins = min(v.z for v in stopped)
    for idx in range(len(stopped)):
        stopped[idx].z -= mins
    return basis, waiting, stopped


# ---------------------------------------------------------------------------
# shape keys: modifiers applied first, then the keys (exporter trap)
# ---------------------------------------------------------------------------

def add_shape_keys(obj, family):
    """Basis = working pose; shape keys pose_waiting and pose_stopped deform the
    same joined mesh vertex-for-vertex (identical topology, no modifiers left)."""
    me = obj.data
    basis = [v.co.copy() for v in me.vertices]
    basis, waiting, stopped = drone_pose_coords(family, basis)
    obj.shape_key_add(name="Basis")  # initialise the shape key block on the basis mesh
    key_waiting = obj.shape_key_add(name="pose_waiting")
    key_stopped = obj.shape_key_add(name="pose_stopped")
    for i in range(len(basis)):
        key_waiting.data[i].co = waiting[i]
        key_stopped.data[i].co = stopped[i]
    obj.data.shape_keys.key_blocks["Basis"].value = 1.0
    obj.data.shape_keys.key_blocks["pose_waiting"].value = 0.0
    obj.data.shape_keys.key_blocks["pose_stopped"].value = 0.0
    return ["pose_waiting", "pose_stopped"]


# ---------------------------------------------------------------------------
# export, preview, measure
# ---------------------------------------------------------------------------

def read_glb(path):
    """Parse the GLB container: 12-byte header, then 8-byte chunk headers +
    chunk data. Returns (gltf_json, bin_bytes, raw_bytes). No packages."""
    with open(path, "rb") as f:
        raw = f.read()
    if raw[:4] != b"glTF":
        raise ValueError(f"{path}: not a GLB (bad magic)")
    version, length = struct.unpack_from("<II", raw, 4)
    if version != 2:
        raise ValueError(f"{path}: unsupported glTF version {version}")
    json_bytes = b""
    bin_bytes = b""
    offset = 12
    while offset < length:
        chunk_len, chunk_type = struct.unpack_from("<II", raw, offset)
        chunk = raw[offset + 8: offset + 8 + chunk_len]
        if chunk_type == 0x4E4F534A:  # "JSON"
            json_bytes = chunk
        elif chunk_type == 0x004E4942:  # "BIN"
            bin_bytes = chunk
        offset += 8 + chunk_len
    return json.loads(json_bytes.decode("utf-8")), bin_bytes, raw


def glb_triangles(gltf):
    """Triangle count of a GLB: index accessor counts / 3 (post-export, applied)."""
    total = 0
    for mesh in gltf["meshes"]:
        for prim in mesh["primitives"]:
            if "indices" in prim:
                total += gltf["accessors"][prim["indices"]]["count"] // 3
    return total


def accessor_y_range(gltf, bin_bytes, accessor_index):
    """Min/max Y of a POSITION accessor read straight from the BIN chunk."""
    acc = gltf["accessors"][accessor_index]
    bv = gltf["bufferViews"][acc["bufferView"]]
    buffer = gltf["buffers"][bv["buffer"]]
    start = (buffer.get("byteOffset", 0) + bv.get("byteOffset", 0)
             + acc.get("byteOffset", 0))
    comp_size = {5120: 1, 5121: 1, 5122: 2, 5123: 2, 5125: 4, 5126: 4}[acc["componentType"]]
    type_count = {"SCALAR": 1, "VEC2": 2, "VEC3": 3, "VEC4": 4}[acc["type"]]
    stride = bv.get("byteStride") or comp_size * type_count
    min_y = math.inf
    max_y = -math.inf
    for i in range(acc["count"]):
        voff = start + i * stride + comp_size  # Y component
        (y,) = struct.unpack_from("<f" if comp_size == 4 else "<e", bin_bytes, voff)
        if y < min_y:
            min_y = y
        if y > max_y:
            max_y = y
    return min_y, max_y


def pose_bounds(gltf, bin_bytes, target_index=None):
    """Lowest/highest Y of one pose: base POSITION plus the target's POSITION
    (target_index None = the basis / working pose). Returns (min_y, max_y)."""
    mesh = gltf["meshes"][0]
    min_y, max_y = math.inf, -math.inf
    for prim in mesh["primitives"]:
        if "POSITION" not in prim.get("attributes", {}):
            continue
        lo, hi = accessor_y_range(gltf, bin_bytes, prim["attributes"]["POSITION"])
        min_y, max_y = min(min_y, lo), max(max_y, hi)
        if target_index is not None:
            tlo, thi = accessor_y_range(gltf, bin_bytes, mesh["primitives"][0]["targets"][target_index]["POSITION"])
            min_y, max_y = min(min_y, base_target_sum(lo, tlo)), max(max_y, base_target_sum(hi, thi))
    return min_y, max_y


def base_target_sum(base_y, target_y):
    """Morph target coordinates are relative to the basis in the exported file?"""
    return base_y + target_y


def export_glb(obj, path):
    """Export the model: GLB, modifiers and transforms applied, +Y up, with
    morph targets (shape keys). No cameras, animations, skins or lights."""
    if not hasattr(bpy.ops.export_scene, "gltf"):
        import addon_utils
        addon_utils.enable("io_scene_gltf2", default_set=False, persistent=True)
    bpy.ops.object.select_all(action="DESELECT")
    obj.select_set(True)
    bpy.context.view_layer.objects.active = obj
    bpy.ops.export_scene.gltf(
        filepath=path,
        export_format="GLB",
        export_apply=True,
        export_yup=True,
        use_selection=True,
        export_cameras=False,
        export_animations=False,
        export_skins=False,
        export_morph=True,
        export_lights=False,
        export_extras=True,
        export_image_format="AUTO",
    )


def ensure_target_names(path, expected):
    """Post-export guarantee: every primitive of the drone carries
    extras.targetNames == expected ([pose_waiting, pose_stopped]); the pad
    carries none. Rewrites the GLB JSON chunk only when something is missing
    (the Blender exporter does not guarantee targetNames on every build)."""
    gltf, bin_bytes, raw = read_glb(path)
    changed = False
    for mesh in gltf["meshes"]:
        for prim in mesh["primitives"]:
            has_targets = "targets" in prim and len(prim["targets"]) > 0
            extras = prim.setdefault("extras", {})
            if has_targets:
                if extras.get("targetNames") != expected:
                    extras["targetNames"] = expected
                    changed = True
            elif "targetNames" in extras:
                del extras["targetNames"]
                changed = True
    if not changed:
        return
    json_bytes = json.dumps(gltf, separators=(",", ":")).encode("utf-8")
    pad = (-len(json_bytes)) % 4
    json_bytes += b" " * pad
    header = struct.pack("<4sII", b"glTF", 2, 12 + 8 + len(json_bytes) + 8 + len(bin_bytes))
    chunk_json = struct.pack("<II", len(json_bytes), 0x4E4F534A) + json_bytes
    chunk_bin = struct.pack("<II", len(bin_bytes), 0x004E4942) + bin_bytes
    with open(path, "wb") as f:
        f.write(header + chunk_json + chunk_bin)


def setup_lighting(scene):
    """Warm sun + cool sky fill, shared by every preview of the family."""
    world = bpy.data.worlds[0] if bpy.data.worlds else bpy.data.worlds.new("World")
    scene.world = world
    world.use_nodes = True
    bg = world.node_tree.nodes.get("Background")
    bg.inputs[0].default_value = (0.32, 0.48, 0.80, 1.0)   # cool sky
    bg.inputs[1].default_value = 0.85
    if "Sun" not in bpy.data.objects:
        data = bpy.data.lights.new("Sun", "SUN")
        data.energy = 3.2
        data.color = (1.0, 0.72, 0.45)                      # warm sun
        data.angle = 0.05
        sun = bpy.data.objects.new("Sun", data)
        scene.collection.objects.link(sun)
        sun.rotation_euler = (math.radians(38.0), 0.0, math.radians(35.0))


def add_preview_ground(scene):
    """A ground plane for the previews only - never selected, so never exported."""
    bpy.ops.mesh.primitive_plane_add(size=48.0, location=(0.0, 0.0, -0.004))
    obj = bpy.context.active_object
    obj.name = "preview-ground"
    mat = bpy.data.materials.new("preview-ground")
    mat.use_nodes = True
    bsdf = mat.node_tree.nodes.get("Principled BSDF")
    set_input(bsdf, ["Base Color"], (0.085, 0.105, 0.13, 1.0))
    set_input(bsdf, ["Roughness"], 0.92)
    obj.data.materials.append(mat)
    return obj


def setup_render(scene):
    """Cycles CPU, 16 samples, 512 px - the brief's preview recipe."""
    scene.render.engine = "CYCLES"
    scene.cycles.device = "CPU"
    scene.cycles.samples = CYCLES_SAMPLES
    scene.cycles.use_denoising = False
    scene.cycles.seed = RENDER_SEED
    scene.render.resolution_x = PREVIEW_PX
    scene.render.resolution_y = PREVIEW_PX
    scene.render.resolution_percentage = 100
    scene.render.film_transparent = False
    scene.render.image_settings.file_format = "PNG"
    scene.render.image_settings.color_mode = "RGB"


def make_camera(scene):
    data = bpy.data.cameras.new("preview-camera")
    data.lens = 45
    data.sensor_fit = "VERTICAL"
    data.sensor_height = 40.0
    cam = bpy.data.objects.new("preview-camera", data)
    scene.collection.objects.link(cam)
    return cam


def frame_camera(camera, target, dist, az_deg, el_deg):
    az, el = math.radians(az_deg), math.radians(el_deg)
    camera.location = mathutils.Vector((
        target.x + dist * math.cos(el) * math.cos(az),
        target.y + dist * math.cos(el) * math.sin(az),
        target.z + dist * math.sin(el),
    ))
    direction = mathutils.Vector(target) - camera.location
    camera.rotation_euler = direction.to_track_quat("-Z", "Y").to_euler()


def render_preview(scene, camera, path, bounds, az_deg, el_deg):
    """One fixed-angle 512 px Cycles CPU preview: 16 samples, sun + sky."""
    minv, maxv = bounds
    centre = mathutils.Vector(((minv.x + maxv.x) / 2, (minv.y + maxv.y) / 2,
                               (minv.z + maxv.z) / 2))
    diag = (mathutils.Vector(maxv) - mathutils.Vector(minv)).length
    vfov = 2.0 * math.atan(camera.data.sensor_height / (2.0 * camera.data.lens))
    dist = max(1.0, (0.60 * diag) / math.tan(vfov / 2.0))
    frame_camera(camera, centre, dist, az_deg, el_deg)
    scene.render.filepath = path
    scene.camera = camera
    bpy.ops.render.render(write_still=True)


def live_state_emission(color):
    """Set the live_state material's emission color (preview-only tinting)."""
    bpy.data.materials["live_state"].node_tree.nodes.get("Principled BSDF").inputs[
        "Emission Color"].default_value = (*color, 1.0)


def object_pose_bounds(obj):
    """World bounds (Blender Z-up) of the evaluated object in its current pose."""
    deps = bpy.context.evaluated_depsgraph_get()
    eval_obj = obj.evaluated_get(deps)
    me = eval_obj.to_mesh()
    try:
        mins = mathutils.Vector((1e9, 1e9, 1e9))
        maxs = mathutils.Vector((-1e9, -1e9, -1e9))
        mw = eval_obj.matrix_world
        for c in me.vertices:
            w = mw @ c.co
            mins = mathutils.Vector((min(mins[i], w[i]) for i in range(3)))
            maxs = mathutils.Vector((max(maxs[i], w[i]) for i in range(3)))
    finally:
        eval_obj.to_mesh_clear()
    return mins, maxs


def set_shape(obj, which):
    """Set the drone's shape key to one pose (working = all zero = the basis)."""
    kb = obj.data.shape_keys
    for name in POSES:
        if name == "working":
            continue  # "working" is the basis: all pose keys at zero
        kb.key_blocks[name].value = 1.0 if name == which else 0.0


def lineup_live_colours(objects, colours):
    """Give each lineup figure its own live_state material copy tinted to its pose
    colour (shared material slots would tint every figure at once)."""
    for obj, color in zip(objects, colours):
        for slot in obj.data.materials:
            if slot.name == "live_state":
                mat = slot.copy()
                mat.inputs.get("Emission Color").default_value = (*color, 1.0)
                idx = obj.data.materials.find("live_state")
                obj.data.materials[idx] = mat


def build_one(name, outdir):
    """Build one model end to end: parts, shape keys, GLB, per-pose previews;
    return (obj, tris, nbytes). Self-gates the brief's budgets. Geometry is
    deterministic from the family SEED; no per-model randomness is used."""
    scene = bpy.context.scene
    wipe_scene()
    setup_lighting(scene)
    family = Family()
    if name == "runner-drone":
        obj = build_runner_drone(family)
        add_shape_keys(obj, family)  # basis + pose_waiting + pose_stopped, same topology
    else:
        obj = build_runner_pad(family)
    bounds_working = object_pose_bounds(obj)

    models_dir = os.path.join(outdir, "models")
    previews_dir = os.path.join(outdir, "previews")
    os.makedirs(models_dir, exist_ok=True)
    os.makedirs(previews_dir, exist_ok=True)

    # per-model-and-pose previews: azimuth 45, elevation 40, live_state tinted
    setup_render(scene)
    camera = make_camera(scene)
    ground = add_preview_ground(scene)
    for pose in POSES if name == "runner-drone" else ("working",):
        set_shape(obj, pose) if name == "runner-drone" else None
        bounds = object_pose_bounds(obj)
        live_state_emission(POSE_COLOUR[pose] if name == "runner-drone" else POSE_COLOUR["working"])
        tag = pose if name == "runner-drone" else ""
        suffix = f"-{tag}" if tag else ""
        render_preview(scene, camera,
                       os.path.join(previews_dir, f"{PREFIX}{name}{suffix}.png"),
                       bounds, *PREVIEW_ANGLE)

    # restore the working pose and the white live_state base before export
    set_shape(obj, "working") if name == "runner-drone" else None
    live_state_emission(PALETTE["live_state"]["emission"])

    glb_path = os.path.join(models_dir, f"{PREFIX}{name}.glb")
    export_glb(obj, glb_path)
    gltf, bin_bytes, _ = read_glb(glb_path)
    tris = glb_triangles(gltf)
    if tris > TRI_BUDGET[name]:
        raise RuntimeError(f"{name}: {tris} triangles > budget {TRI_BUDGET[name]}")
    nbytes = os.path.getsize(glb_path)
    if nbytes > GLB_MAX_BYTES:
        raise RuntimeError(f"{name}: {nbytes} bytes > ceiling {GLB_MAX_BYTES}")
    # bounds in every pose read back from the exported GLB (Y-up, matches the check)
    expected_names = ["pose_waiting", "pose_stopped"] if name == "runner-drone" else []
    ensure_target_names(glb_path, expected_names)
    gltf, bin_bytes, _ = read_glb(glb_path)
    pose_lines = []
    pose_mins = []
    for t in range(-1, len(expected_names)):
        lo, hi = pose_bounds(gltf, bin_bytes, None if t < 0 else t)
        pose_mins.append(lo)
        label = "working" if t < 0 else expected_names[t]
        pose_lines.append(f"{label}=({lo:.3f}..{hi:.3f})")
    if min(pose_mins) < -0.001:
        raise RuntimeError(f"{name}: a pose dips below ground: min y {min(pose_mins)}")
    # one mesh per model
    if len(gltf["meshes"]) != 1:
        raise RuntimeError(f"{name}: {len(gltf['meshes'])} meshes, expected one")
    # material names from the palette only
    for mat in gltf.get("materials", []):
        if mat["name"] not in PALETTE:
            raise RuntimeError(f"{name}: unknown material {mat['name']}")
    print(
        f"{PREFIX}{name} tris={tris} "
        f"bounds={' '.join(pose_lines)} "
        f"shape_keys={','.join(expected_names) if expected_names else 'none'} "
        f"bytes={nbytes}"
    )
    return obj, tris, nbytes


def render_lineup(outdir):
    """One lineup image: every model in all three poses side by side from
    elevation 55 (the admin's high-camera view). Both models are rebuilt fresh
    in one scene so the three drone poses and the pad sit side by side, each
    figure keeping its own tinted live_state material."""
    scene = bpy.context.scene
    wipe_scene()
    setup_lighting(scene)
    setup_render(scene)
    camera = make_camera(scene)
    add_preview_ground(scene)

    previews_dir = os.path.join(outdir, "previews")
    figures = []
    colours = []
    for i, pose in enumerate(POSES):
        family = Family()
        obj = build_runner_drone(family)
        obj.location = mathutils.Vector((-1.6 + i * 1.6, 0.0, 0.0))
        set_shape(obj, pose)
        bpy.context.collection.objects.link(obj)
        figures.append(obj)
        colours.append(POSE_COLOUR[pose])
    family = Family()
    obj = build_runner_pad(family)
    obj.location = mathutils.Vector((1.6, 0.0, 0.0))
    bpy.context.collection.objects.link(obj)
    figures.append(obj)
    colours.append(POSE_COLOUR["working"])
    lineup_live_colours(figures, colours)

    all_mins = mathutils.Vector((1e9, 1e9, 1e9))
    all_maxs = mathutils.Vector((-1e9, -1e9, -1e9))
    for o in figures:
        lo, hi = object_pose_bounds(o)
        all_mins = mathutils.Vector((min(all_mins[i], lo[i]) for i in range(3)))
        all_maxs = mathutils.Vector((max(all_maxs[i], hi[i]) for i in range(3)))
    render_preview(scene, camera,
                   os.path.join(previews_dir, f"{PREFIX}lineup.png"),
                   (all_mins, all_maxs), *LINEUP_ANGLE)


def main():
    outdir = outdir_from_argv()
    models_dir = os.path.join(outdir, "models")
    previews_dir = os.path.join(outdir, "previews")
    os.makedirs(models_dir, exist_ok=True)
    os.makedirs(previews_dir, exist_ok=True)
    for name in MODELS:
        obj, tris, nbytes = build_one(name, outdir)
        log(f"model {PREFIX}{name} built: tris={tris} bytes={nbytes}")
    render_lineup(outdir)
    log(f"built {len(MODELS)} model(s) in {outdir}")


if __name__ == "__main__":
    main()
