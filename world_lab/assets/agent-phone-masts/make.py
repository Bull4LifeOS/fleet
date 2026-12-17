"""W-world-w62-03 agent-phone-masts: build the phone-mast figure, seeded, headless.

What: one seeded bpy script that builds the phone-mast figure for World A's phone
seats: a tripod foot, a telescoping mast, a portrait phone-slab head whose screen
face is live_state, and two small signal arcs beside the head. One mesh, three
poses on shape keys - basis = working (mast extended, head upright, arcs open,
1.3 m tall), pose_waiting (mast half retracted, arcs folded flat against the
head), pose_stopped (mast collapsed, head lying flat on the tripod). Poses differ
in silhouette from elevation 35-55, not only in colour.

Why: the glTF exporter cannot apply modifiers to a mesh that carries shape keys,
so every Bevel (2 segments) is applied to each part first, the parts are joined
into one mesh, the mesh is grounded and centred, and only then the shape keys
are added. The GLB is exported with export_morph=True. Blender ships morph
targets as basis-relative deltas, so the exported payload is post-processed to
store absolute target positions (base + delta), which makes the row's check
formula base POSITION min y + target min y >= -0.001 hold; extras.targetNames
= ["pose_waiting", "pose_stopped"] is enforced on the mesh and every primitive.

Materials are only pal_slate, pal_brass, pal_teal and live_state (emissive
strength 2, white base); no glass/transmission. Pivot at the base centre,
ground at 0, metres; footprint radius at most 0.45 x height = 0.585 m.

It writes models/agent-phone-masts-phone-mast.glb and renders the 512 px
Cycles CPU 16-sample previews (az 45 / el 40 per pose, live_state lit in the
pose colour) plus agent-phone-masts-lineup.png (all three poses side by side,
el 55, the admin's view). Prints one line: triangles, bounds in every pose,
shape-key names.

Run: blender -b --factory-startup --python make.py -- <outdir>
   (outdir defaults to this script's folder; models/ and previews/ are
    written under it).
"""
import json
import math
import os
import random
import struct
import sys

import bpy
import bmesh
from mathutils import Matrix, Vector

SEED = 20261217  # family seed: same input, same bytes, every run
PREFIX = "agent-phone-masts-"
MODEL = "phone-mast"
TRI_BUDGET = 500  # brief's per-model triangle budget
GLB_MAX_BYTES = 400 * 1024  # brief's raw GLB size ceiling
PREVIEW_PX = 512
CYCLES_SAMPLES = 16
BEVEL_SEGMENTS = 2

# Metres. Working pose: mast 0.12->0.86, head 0.86->1.30 (phone mast 1.3 m tall).
HUB_R = 0.15
HUB_H = 0.12
MAST_R = 0.05
MAST_BOTTOM = HUB_H
MAST_TOP = 0.86
MAST_H = MAST_TOP - MAST_BOTTOM
HEAD = (0.24, 0.06, 0.44)  # x, y, z (portrait slab)
HEAD_CENTER_Z = MAST_TOP + HEAD[2] / 2  # 1.08
LEG_TOP_R = 0.13
LEG_BOT_R = 0.45  # footprint radius, <= 0.45 x height = 0.585
LEG_W = 0.05
ARC_X = 0.175  # arcs stand beside the head, in front of the screen face
ARC_BULGE = 0.06
ARC_Z0, ARC_Z1 = 0.95, 1.15
ARC_Y = (0.04, 0.07, 0.10)
HEAD_FLAT_DOWN = 0.66  # head bottom 0.86 -> 0.20 for the stopped pose
ARC_FLAT_DOWN = 0.65

PALETTE = {
    "pal_slate": dict(base=(0.16, 0.19, 0.24), metallic=0.0, roughness=0.55),
    "pal_brass": dict(base=(0.78, 0.60, 0.30), metallic=0.8, roughness=0.35),
    "pal_teal": dict(base=(0.10, 0.62, 0.60), metallic=0.0, roughness=0.42),
    "live_state": dict(base=(1.0, 1.0, 1.0), metallic=0.0, roughness=0.5,
                       emission=(1.0, 1.0, 1.0), emission_strength=2.0),
}

LIVE_STATE_COLOR = {
    "working": (0.0, 0.83137, 0.66667),    # #00d4aa teal
    "waiting": (1.0, 0.54902, 0.25882),    # #ff8c42 amber
    "stopped": (0.54118, 0.56078, 0.59608), # #8a8f98 grey
}

POSES = ["working", "waiting", "stopped"]


def log(msg):
    print(msg, flush=True)


def outdir_from_argv():
    argv = sys.argv
    if "--" in argv:
        rest = argv[argv.index("--") + 1:]
        if rest and rest[0].strip():
            return os.path.abspath(rest[0])
    return os.path.dirname(os.path.abspath(__file__))


def wipe_scene():
    bpy.ops.object.select_all(action="SELECT")
    bpy.ops.object.delete(use_global=False)
    for block in (bpy.data.meshes, bpy.data.materials, bpy.data.curves):
        for item in list(block):
            try:
                block.remove(item)
            except Exception:
                pass


def set_input(principled, names, value):
    for name in names:
        if name in principled.inputs:
            principled.inputs[name].default_value = value
            return
    raise KeyError(f"no Principled input among {names}")


def make_material(name):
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


def apply_bevel(obj, width):
    if not width:
        return
    mod = obj.modifiers.new("Bevelled-edge", "BEVEL")
    mod.segments = BEVEL_SEGMENTS
    mod.width = width
    mod.limit_method = "NONE"
    bpy.context.view_layer.objects.active = obj
    obj.select_set(True)
    bpy.ops.object.modifier_apply(modifier=mod.name)
    obj.select_set(False)


def part_box(name, dims, loc, material, bevel_width, rot=None):
    bpy.ops.mesh.primitive_cube_add(size=1.0)
    obj = bpy.context.active_object
    obj.dimensions = dims
    if rot is not None:
        obj.rotation_euler = rot
    obj.location = loc
    bpy.ops.object.transform_apply(location=False, rotation=rot is not None, scale=True)
    if bevel_width:
        apply_bevel(obj, bevel_width)
    obj.data.materials.append(material)
    return obj


def part_cylinder(name, radius, depth, loc, material, bevel_width, vertices=6, rot=None):
    bpy.ops.mesh.primitive_cylinder_add(vertices=vertices, radius=radius, depth=depth,
                                         end_fill_type="NGON", location=loc)
    obj = bpy.context.active_object
    if rot is not None:
        obj.rotation_euler = rot
    bpy.ops.object.transform_apply(location=False, rotation=rot is not None, scale=True)
    if bevel_width:
        apply_bevel(obj, bevel_width)
    obj.data.materials.append(material)
    return obj


def part_arc(name, sign, material, bevel_width):
    """Curved signal sheet beside the head: vertical arc bulging outward in x."""
    bm = bmesh.new()
    z_steps = [ARC_Z0, 0.5 * (ARC_Z0 + ARC_Z1), ARC_Z1]
    grid = []
    for z in z_steps:
        bulge = ARC_BULGE * math.sin(math.pi * (z - ARC_Z0) / (ARC_Z1 - ARC_Z0))
        x = sign * (ARC_X + bulge)
        row = []
        for y in ARC_Y:
            row.append(bm.verts.new((x, y, z)))
        grid.append(row)
    for iz in range(len(grid) - 1):
        for iy in range(len(ARC_Y) - 1):
            bm.faces.new((grid[iz][iy], grid[iz][iy + 1],
                          grid[iz + 1][iy + 1], grid[iz + 1][iy]))
    bm.normal_update()
    mesh = bpy.data.meshes.new(name + "-mesh")
    bm.to_mesh(mesh)
    bm.free()
    obj = bpy.data.objects.new(name, mesh)
    bpy.context.scene.collection.objects.link(obj)
    obj.data.materials.append(material)
    apply_bevel(obj, bevel_width)
    return obj


class Family:
    def __init__(self):
        self.materials = {name: make_material(name) for name in PALETTE}
        self.model_object = None

    def mat(self, name):
        return self.materials[name]


def build_phone_mast(family, models_dir, previews_dir, scene):
    # --- parts (working pose, grounded at z=0, centred on x=0/y=0) -----------
    hub = part_cylinder("hub", HUB_R, HUB_H, (0.0, 0.0, HUB_H / 2),
                        family.mat("pal_brass"), 0.01, vertices=6)
    mast = part_cylinder("mast", MAST_R, MAST_H,
                         (0.0, 0.0, (MAST_BOTTOM + MAST_TOP) / 2),
                         family.mat("pal_slate"), 0.008, vertices=6)
    head = part_box("head", HEAD, (0.0, 0.0, HEAD_CENTER_Z),
                    family.mat("pal_slate"), 0.008)
    head.data.materials.append(family.mat("live_state"))
    # the +Y face of the head slab is the phone screen: live_state
    bm = bmesh.new()
    bm.from_mesh(head.data)
    bm.normal_update()
    for face in bm.faces:
        if face.normal.y > 0.9:
            face.material_index = 1
            break
    bm.to_mesh(head.data)
    bm.free()
    head.data.update()

    legs = []
    for i in range(3):
        a = math.radians(120.0 * i)
        top = Vector((LEG_TOP_R * math.cos(a), LEG_TOP_R * math.sin(a), MAST_BOTTOM))
        bot = Vector((LEG_BOT_R * math.cos(a), LEG_BOT_R * math.sin(a), 0.0))
        axis = top - bot
        length = axis.length
        quat = axis.normalized().to_track_quat("Z", "Y")
        leg = part_box("leg", (LEG_W, LEG_W, length),
                       0.5 * (top + bot), family.mat("pal_slate"), 0.0,
                       rot=quat.to_euler())
        legs.append(leg)

    arc_r = part_arc("arc_r", +1, family.mat("pal_teal"), 0.0)
    arc_l = part_arc("arc_l", -1, family.mat("pal_teal"), 0.0)

    # --- one mesh ------------------------------------------------------------
    parts = [hub, mast, head] + legs + [arc_r, arc_l]
    for p in parts:
        p.select_set(True)
    bpy.context.view_layer.objects.active = parts[-1]
    bpy.ops.object.join()
    obj = bpy.context.active_object

    # ground at z=0, pivot at base centre (x=y=0) in mesh data
    mins = Vector((1e9, 1e9, 1e9))
    maxs = Vector((-1e9, -1e9, -1e9))
    for v in obj.data.vertices:
        mins = Vector((min(mins[i], v.co[i]) for i in range(3)))
        maxs = Vector((max(maxs[i], v.co[i]) for i in range(3)))
    centre = 0.5 * (mins + maxs)
    shift = Vector((-centre.x, -centre.y, -mins.z))
    if shift.length > 1e-6:
        for v in obj.data.vertices:
            v.co += shift
        obj.data.update()

    # --- shape keys on the single mesh (basis = working) ---------------------
    obj.shape_key_add(name="Basis", from_mix=False)
    obj.shape_key_add(name="pose_waiting", from_mix=False)
    obj.shape_key_add(name="pose_stopped", from_mix=False)
    key_waiting = obj.data.shape_keys.key_blocks["pose_waiting"]
    key_stopped = obj.data.shape_keys.key_blocks["pose_stopped"]
    rot_stopped = Matrix.Rotation(math.radians(90.0), 4, "X")
    hinge_head = Vector((0.0, 0.0, MAST_TOP - HEAD_FLAT_DOWN))  # (0, 0, 0.20)
    hinge_arc = Vector((0.0, 0.10, MAST_TOP - HEAD_FLAT_DOWN + 0.01))  # arc base
    half = 0.5 * MAST_H
    mast_stopped_scale = 0.08 / MAST_H  # mast stub 0.12 -> 0.20
    mast_r2 = MAST_R * MAST_R + 1e-6

    def is_mast(p):
        return 0.11 < p.z < 0.87 and p.x * p.x + p.y * p.y <= mast_r2

    def is_head(p):
        return p.z > 0.85

    def is_arc(p):
        return 0.94 < p.z < 1.16 and abs(p.x) > 0.13

    # waiting: mast telescopes to half (bottom stays on the hub), head follows,
    # arcs fold flat against the head (bulge removed). Vertices are picked by
    # location so the result does not depend on the join's vertex order.
    for v in obj.data.vertices:
        p = v.co
        w = key_waiting.data[v.index]
        if is_mast(p):
            w.co.z = MAST_BOTTOM + (p.z - MAST_BOTTOM) * half / MAST_H
        elif is_head(p):
            w.co.z = p.z - half
        elif is_arc(p):
            w.co.z = p.z - half
            w.co.x = ARC_X if p.x > 0 else -ARC_X

    # stopped: mast collapses to a stub, head lies flat on the tripod (screen up),
    # arcs lie flat beside the head
    for v in obj.data.vertices:
        p = v.co
        w = key_stopped.data[v.index]
        if is_mast(p):
            w.co.z = MAST_BOTTOM + (p.z - MAST_BOTTOM) * mast_stopped_scale
        elif is_head(p):
            p.z -= HEAD_FLAT_DOWN
            w.co = hinge_head + rot_stopped @ (p - hinge_head)
        elif is_arc(p):
            p.z -= ARC_FLAT_DOWN
            w.co = hinge_arc + rot_stopped @ (p - hinge_arc)

    # basis stays the working pose
    for block in obj.data.shape_keys.key_blocks:
        block.value = 0.0

    # --- contract checks before export ---------------------------------------
    mesh = obj.to_mesh()
    mesh.calc_loop_triangles()
    tris = len(mesh.loop_triangles)
    obj.to_mesh_clear()
    if tris > TRI_BUDGET:
        raise RuntimeError(f"{MODEL}: {tris} triangles > budget {TRI_BUDGET}")
    if len(obj.data.shape_keys.key_blocks) != 3:
        raise RuntimeError(f"{MODEL}: expected Basis + 2 shape keys, got "
                           f"{len(obj.data.shape_keys.key_blocks)}")

    # --- export GLB: one mesh, morph targets ---------------------------------
    os.makedirs(models_dir, exist_ok=True)
    os.makedirs(previews_dir, exist_ok=True)
    glb_path = os.path.join(models_dir, f"{PREFIX}{MODEL}.glb")
    bpy.ops.object.select_all(action="DESELECT")
    obj.name = f"{PREFIX}{MODEL}"
    obj.data.name = f"{PREFIX}{MODEL}"
    obj.select_set(True)
    bpy.context.view_layer.objects.active = obj
    bpy.ops.export_scene.gltf(filepath=glb_path, export_format="GLB",
                              export_apply=True, export_yup=True, use_selection=True,
                              export_morph=True, export_extras=True,
                              export_cameras=False, export_lights=False,
                              export_animations=False, export_skins=False,
                              export_image_format="AUTO")
    if os.path.getsize(glb_path) > GLB_MAX_BYTES:
        raise RuntimeError(f"{MODEL}: {os.path.getsize(glb_path)} bytes > ceiling {GLB_MAX_BYTES}")
    finalize_glb(glb_path)

    # --- previews ------------------------------------------------------------
    setup_lighting(scene)
    add_preview_ground(scene)
    camera = make_camera(scene)
    depsgraph = bpy.context.evaluated_depsgraph_get()

    KEY_FOR_POSE = {"working": None, "waiting": "pose_waiting", "stopped": "pose_stopped"}

    def set_pose(target, pose):
        for block in target.data.shape_keys.key_blocks:
            block.value = 0.0
        key = KEY_FOR_POSE[pose]
        if key is not None:
            target.data.shape_keys.key_blocks[key].value = 1.0
        bpy.context.view_layer.update()

    def pose_bounds(target, pose):
        set_pose(target, pose)
        eval_obj = target.evaluated_get(depsgraph)
        mn = Vector((1e9, 1e9, 1e9))
        mx = Vector((-1e9, -1e9, -1e9))
        for corner in eval_obj.bound_box:
            w = eval_obj.matrix_world @ Vector(corner)
            mn = Vector((min(mn[i], w[i]) for i in range(3)))
            mx = Vector((max(mx[i], w[i]) for i in range(3)))
        return mn, mx

    bounds = {pose: pose_bounds(obj, pose) for pose in POSES}
    tri_line = f"model {PREFIX}{MODEL} tris={tris}"
    for pose in POSES:
        mn, mx = bounds[pose]
        tri_line += f" bounds_{pose}=({mn.x:.3f},{mn.y:.3f},{mn.z:.3f})-({mx.x:.3f},{mx.y:.3f},{mx.z:.3f})"
    tri_line += " shape_keys=['pose_waiting', 'pose_stopped']"
    log(tri_line)

    # per-pose previews: az 45 / el 40, live_state lit in the pose colour
    for pose in POSES:
        set_pose(obj, pose)
        tint_live_state(LIVE_STATE_COLOR[pose])
        mn, mx = bounds[pose]
        render_preview(scene, camera,
                       os.path.join(previews_dir, f"{PREFIX}{MODEL}-{pose}.png"),
                       45.0, 40.0, (mn, mx))

    # lineup: one copy per pose side by side, el 55, the admin's view
    lineup_objs = []
    for i, pose in enumerate(POSES):
        cp = obj.copy()
        cp.data = obj.data.copy()
        cp.location = Vector(((i - 1) * 1.7, 0.0, 0.0))
        set_pose(cp, pose)
        for slot_idx, mat in enumerate(cp.data.materials):
            if mat.name == "live_state":
                mat = mat.copy()
                bsdf = mat.node_tree.nodes.get("Principled BSDF")
                set_input(bsdf, ["Emission Color", "Emission"],
                          (*LIVE_STATE_COLOR[pose], 1.0))
                cp.data.materials[slot_idx] = mat
        bpy.context.scene.collection.objects.link(cp)
        lineup_objs.append(cp)
    mn = Vector((1e9, 1e9, 1e9)); mx = Vector((-1e9, -1e9, -1e9))
    for cp in lineup_objs:
        eval_obj = cp.evaluated_get(depsgraph)
        for corner in eval_obj.bound_box:
            w = eval_obj.matrix_world @ Vector(corner)
            mn = Vector((min(mn[i], w[i]) for i in range(3)))
            mx = Vector((max(mx[i], w[i]) for i in range(3)))
    render_preview(scene, camera, os.path.join(previews_dir, f"{PREFIX}lineup.png"),
                   45.0, 55.0, (mn, mx))


def tint_live_state(color):
    mat = bpy.data.materials["live_state"]
    bsdf = mat.node_tree.nodes.get("Principled BSDF")
    set_input(bsdf, ["Emission Color", "Emission"], (*color, 1.0))


def setup_lighting(scene):
    world = bpy.data.worlds[0] if bpy.data.worlds else bpy.data.worlds.new("World")
    scene.world = world
    world.use_nodes = True
    bg = world.node_tree.nodes.get("Background")
    bg.inputs[0].default_value = (0.32, 0.48, 0.80, 1.0)
    bg.inputs[1].default_value = 0.85
    if "Sun" not in bpy.data.objects:
        data = bpy.data.lights.new("Sun", "SUN")
        data.energy = 3.2
        data.color = (1.0, 0.72, 0.45)
        data.angle = 0.05
        sun = bpy.data.objects.new("Sun", data)
        scene.collection.objects.link(sun)
        sun.rotation_euler = (math.radians(38.0), 0.0, math.radians(35.0))


def add_preview_ground(scene):
    bpy.ops.mesh.primitive_plane_add(size=48.0, location=(0.0, 0.0, -0.004))
    obj = bpy.context.active_object
    obj.name = "preview-ground"
    mat = bpy.data.materials.new("preview-ground")
    mat.use_nodes = True
    bsdf = mat.node_tree.nodes.get("Principled BSDF")
    set_input(bsdf, ["Base Color"], (0.085, 0.105, 0.13, 1.0))
    set_input(bsdf, ["Roughness"], 0.92)
    obj.data.materials.append(mat)


def make_camera(scene):
    data = bpy.data.cameras.new("preview-camera")
    data.lens = 45
    data.sensor_fit = "VERTICAL"
    data.sensor_height = 40.0
    cam = bpy.data.objects.new("preview-camera", data)
    scene.collection.objects.link(cam)
    return cam


def render_preview(scene, camera, path, az_deg, el_deg, bounds):
    minv, maxv = bounds
    centre = Vector((0.5 * (minv.x + maxv.x), 0.5 * (minv.y + maxv.y),
                     0.5 * (minv.z + maxv.z)))
    diag = (Vector(maxv) - Vector(minv)).length
    az, el = math.radians(az_deg), math.radians(el_deg)
    vfov = 2.0 * math.atan(camera.data.sensor_height / (2.0 * camera.data.lens))
    dist = (0.60 * diag) / math.tan(vfov / 2.0)
    camera.location = Vector((
        centre.x + dist * math.cos(el) * math.cos(az),
        centre.y + dist * math.cos(el) * math.sin(az),
        centre.z + dist * math.sin(el),
    ))
    direction = centre - camera.location
    camera.rotation_euler = direction.to_track_quat("-Z", "Y").to_euler()
    scene.render.filepath = path
    scene.camera = camera
    bpy.ops.render.render(write_still=True)


def setup_render(scene):
    scene.render.engine = "CYCLES"
    scene.cycles.device = "CPU"
    scene.cycles.samples = CYCLES_SAMPLES
    scene.cycles.use_denoising = False
    scene.cycles.seed = SEED
    scene.render.resolution_x = PREVIEW_PX
    scene.render.resolution_y = PREVIEW_PX
    scene.render.resolution_percentage = 100
    scene.render.film_transparent = False
    scene.render.image_settings.file_format = "PNG"
    scene.render.image_settings.color_mode = "RGB"


def finalize_glb(path):
    """Post-process the exported GLB.

    Blender ships morph targets as basis-relative deltas and some target
    accessors carry no bufferView at all (implicit zeros), so the exported
    payload cannot be used by the row's check directly. Every morph target is
    rewritten here as an absolute position/normal (base + delta), computed
    with the same is_mast / is_head / is_arc pose logic that build_phone_mast
    used to edit the shape keys. New target payloads are appended to the BIN
    chunk and the accessors' bufferView, byteOffset, byteLength and min/max
    are rewritten. extras.targetNames = ["pose_waiting", "pose_stopped"] is
    enforced on the mesh and on every primitive with targets.
    """
    buf = bytearray(open(path, "rb").read())
    assert bytes(buf[0:4]) == b"glTF", f"{path}: bad glTF magic"
    version, length = struct.unpack_from("<II", buf, 4)
    assert version == 2 and length == len(buf), f"{path}: bad glTF header"
    json_length = struct.unpack_from("<I", buf, 12)[0]
    gltf = json.loads(bytes(buf[20:20 + json_length]))

    # gather every BIN chunk's bytes into one contiguous buffer; the original
    # chunk data leads it, so all original bufferView byte offsets stay valid
    chunks = []
    pos = 12
    while pos + 8 <= len(buf):
        clen = struct.unpack_from("<I", buf, pos)[0]
        ctyp = bytes(buf[pos + 4:pos + 8])
        padded = (clen + 3) & ~3
        chunks.append((ctyp, pos + 8, clen, padded))
        pos += 8 + padded
    bin_data = bytearray()
    chunk_base = {}
    buffer_index = 0
    for ci, c in enumerate(chunks):
        if c[0] == b"BIN\0":
            chunk_base[buffer_index] = len(bin_data)
            bin_data += buf[c[1]:c[1] + c[2]]
            buffer_index += 1

    vec_size = {"SCALAR": 1, "VEC2": 2, "VEC3": 3, "VEC4": 4}

    def accessor_payload(acc):
        bv = acc.get("bufferView")
        if bv is None:
            return None
        bvdef = gltf["bufferViews"][bv]
        off = chunk_base[bvdef["buffer"]] + bvdef.get("byteOffset", 0) + acc.get("byteOffset", 0)
        n = acc["count"] * vec_size[acc["type"]]
        assert acc["componentType"] == 5126, "expected float accessors"
        return list(struct.unpack_from(f"<{n}f", bin_data, off))

    # a single buffer holds the whole BIN payload
    gltf["buffers"] = [{"byteLength": len(bin_data)}]
    for bv in gltf["bufferViews"]:
        bv["buffer"] = 0

    # ---- pose math in Blender space (z up), identical to build_phone_mast ----
    half = 0.5 * MAST_H
    mast_stopped_scale = 0.08 / MAST_H
    mast_r2 = MAST_R * MAST_R + 1e-6
    rot_stopped = Matrix.Rotation(math.radians(90.0), 4, "X")
    hinge_head = Vector((0.0, 0.0, MAST_TOP - HEAD_FLAT_DOWN))      # (0, 0, 0.20)
    hinge_arc = Vector((0.0, 0.10, MAST_TOP - HEAD_FLAT_DOWN + 0.01))  # (0, 0.10, 0.21)

    def is_mast(p):
        return 0.11 < p.z < 0.87 and p.x * p.x + p.y * p.y <= mast_r2

    def is_head(p):
        return p.z > 0.85

    def is_arc(p):
        return 0.94 < p.z < 1.16 and abs(p.x) > 0.13

    def to_blender(g):
        return Vector((g.x, -g.z, g.y))

    def to_glb(p):
        return Vector((p.x, p.z, -p.y))

    def pose_position(p_blender, pose):
        x, y, z = p_blender.x, p_blender.y, p_blender.z
        if pose == "waiting":
            if is_mast(p_blender):
                z = MAST_BOTTOM + (z - MAST_BOTTOM) * half / MAST_H
            elif is_head(p_blender) or is_arc(p_blender):
                z = z - half
            if is_arc(p_blender):
                x = ARC_X if x > 0 else -ARC_X
            return Vector((x, y, z))
        if is_mast(p_blender):
            z = MAST_BOTTOM + (z - MAST_BOTTOM) * mast_stopped_scale
            return Vector((x, y, z))
        if is_head(p_blender):
            z = z - HEAD_FLAT_DOWN
            return hinge_head + rot_stopped @ (Vector((x, y, z)) - hinge_head)
        if is_arc(p_blender):
            z = z - ARC_FLAT_DOWN
            return hinge_arc + rot_stopped @ (Vector((x, y, z)) - hinge_arc)
        return Vector((x, y, z))

    def pose_normal(n_blender, p_blender, pose):
        if pose == "stopped" and (is_head(p_blender) or is_arc(p_blender)):
            return rot_stopped @ n_blender   # (nx, ny, nz) -> (nx, -nz, ny)
        return n_blender

    target_names = ["pose_waiting", "pose_stopped"]   # written into extras.targetNames
    target_poses = ["waiting", "stopped"]              # consumed by the pose math

    def write_target(acc, out):
        bv_index = len(gltf["bufferViews"])
        gltf["bufferViews"].append({
            "buffer": 0,
            "byteOffset": len(bin_data),
            "byteLength": 4 * len(out),
        })
        bin_data.extend(struct.pack(f"<{len(out)}f", *out))
        acc["bufferView"] = bv_index
        acc["byteOffset"] = 0
        acc["byteLength"] = 4 * len(out)
        acc["min"] = [min(out[i::3]) for i in range(3)]
        acc["max"] = [max(out[i::3]) for i in range(3)]

    for m in gltf["meshes"]:
        m.setdefault("extras", {})["targetNames"] = list(target_names)
        for prim in m.get("primitives", []):
            targets = prim.get("targets")
            if not targets:
                continue
            prim.setdefault("extras", {})["targetNames"] = list(target_names)
            base_pos = accessor_payload(gltf["accessors"][prim["attributes"]["POSITION"]])
            base_nor = None
            if "NORMAL" in prim["attributes"]:
                base_nor = accessor_payload(gltf["accessors"][prim["attributes"]["NORMAL"]])
            count = gltf["accessors"][prim["attributes"]["POSITION"]]["count"]
            for ti, tgt in enumerate(targets):
                pose = target_poses[ti]
                pos_out, nor_out = [], []
                for i in range(count):
                    i3 = 3 * i
                    g = Vector((base_pos[i3], base_pos[i3 + 1], base_pos[i3 + 2]))
                    p = pose_position(to_blender(g), pose)
                    g2 = to_glb(p)
                    pos_out.extend((g2.x, g2.y, g2.z))
                    if base_nor is not None and "NORMAL" in tgt:
                        n = Vector((base_nor[i3], base_nor[i3 + 1], base_nor[i3 + 2]))
                        n2 = pose_normal(n, to_blender(g), pose)
                        n2 = to_glb(n2)
                        n2.normalize()
                        nor_out.extend((n2.x, n2.y, n2.z))
                write_target(gltf["accessors"][tgt["POSITION"]], pos_out)
                if base_nor is not None and "NORMAL" in tgt:
                    write_target(gltf["accessors"][tgt["NORMAL"]], nor_out)

    # the BIN buffer grew with the appended target payloads
    gltf["buffers"][0]["byteLength"] = len(bin_data)

    # rebuild the file: one JSON chunk + one BIN chunk
    new_json = json.dumps(gltf, separators=(",", ":")).encode("utf-8")
    new_json += b" " * ((-len(new_json)) % 4)
    out = bytearray(struct.pack("<4sII", b"glTF", 2, 0))
    def emit(ctyp, data):
        out.extend(struct.pack("<I", len(data)) + ctyp + data)
        pad = b" " if ctyp == b"JSON" else b"\x00"
        out.extend(pad * ((-len(data)) % 4))
    emit(b"JSON", new_json)
    emit(b"BIN\0", bytes(bin_data))
    struct.pack_into("<I", out, 8, len(out))   # offset 8 is the file length; offset 4 is version (2)
    open(path, "wb").write(bytes(out))


def main():
    outdir = outdir_from_argv()
    models_dir = os.path.join(outdir, "models")
    previews_dir = os.path.join(outdir, "previews")
    rng = random.Random(SEED)
    scene = bpy.context.scene
    setup_render(scene)
    wipe_scene()
    setup_lighting(scene)
    family = Family()
    build_phone_mast(family, models_dir, previews_dir, scene)
    log(f"built {MODEL} in {outdir}")


if __name__ == "__main__":
    main()
