#!/usr/bin/env python3
"""Build the drones-carts model family for World A (engine's world).

Headless Blender script. Usage:

    blender -b --factory-startup --python world_lab/assets/drones-carts/make.py -- <outdir>

For each model in the family (scout-drone, cargo-cart, shuttle-pod, service-cart,
hauler-drone) it builds a seeded, stylised, non-primitive model from boxes with
panel seams and small details, applies a Bevel modifier (2 segments) to the main
body edges so silhouettes read from a high camera, shade-flats all faces, paints
only with the World A palette (pal_slate, pal_brass, pal_teal, pal_glass,
live_status), exports one GLB per model (modifiers and transforms applied, glTF
+Y up) into <outdir>/models/, and renders two 512 px Cycles CPU previews (16
samples, warm sun and cool sky fill) from fixed angles into <outdir>/previews/.
Prints one line per model with its triangle count and bounds. Every number
derives from the row-id seed so rebuilds are deterministic.

Blender is Z-up and every model stands with its base at z = 0, so the exported
Y-up GLB lands with its floor contact at y = 0. Pivot = base centre, units =
metres.
"""

import math
import os
import random
import sys

import bpy
import mathutils

SEED = 26121713223323  # row id: every number below is deterministic
random.seed(SEED)

FAMILY = "drones-carts"
MODELS = ("scout-drone", "cargo-cart", "shuttle-pod", "service-cart", "hauler-drone")

BEVEL_SEGMENTS = 2
BEVEL_WIDTH = 0.04

# name: (base color, kind, metallic, transmission, roughness); "live" kinds are
# emissive with strength 2 and drive a live reading in the Suite.
PALETTE = {
    "pal_slate":    ((0.16, 0.19, 0.24), "surface", 0.00, 0.0, 0.65),
    "pal_brass":    ((0.78, 0.60, 0.30), "surface", 0.80, 0.0, 0.35),
    "pal_teal":     ((0.10, 0.62, 0.60), "surface", 0.00, 0.0, 0.65),
    "pal_glass":    ((0.55, 0.75, 0.95), "glass", 0.00, 0.6, 0.04),
    "live_status":  ((0.20, 0.85, 0.95), "live", 0.00, 0.0, 0.70),
}

PREVIEW_ANGLES = (("high", 70.0, 0.0), ("side", 35.0, 90.0))  # (tag, elevation, azimuth)


def material(name):
    """Create a World A palette material. Emissive live_status uses strength 2
    so a live reading can drive it in the Suite."""
    color, kind, metallic, transmission, roughness = PALETTE[name]
    mat = bpy.data.materials.new(name)
    mat.use_nodes = True
    bsdf = mat.node_tree.nodes["Principled BSDF"]
    r, g, b = color
    bsdf.inputs["Base Color"].default_value = (r, g, b, 1.0)
    bsdf.inputs["Metallic"].default_value = metallic
    bsdf.inputs["Roughness"].default_value = roughness
    if kind == "glass":
        bsdf.inputs["IOR"].default_value = 1.45
        key = "Transmission Weight" if "Transmission Weight" in bsdf.inputs else "Transmission"
        bsdf.inputs[key].default_value = transmission
    elif kind == "live":
        bsdf.inputs["Emission Color"].default_value = (r, g, b, 1.0)
        bsdf.inputs["Emission Strength"].default_value = 2.0
        bsdf.inputs["Base Color"].default_value = (r * 0.25, g * 0.25, b * 0.25, 1.0)
    return mat


def cube(size, location=(0.0, 0.0, 0.0), rotation=(0.0, 0.0, 0.0)):
    """Unit cube scaled to `size` (metres), all transforms baked into the mesh
    so the object sits at the origin and local space == world space."""
    bpy.ops.mesh.primitive_cube_add(size=1.0, location=location, rotation=rotation)
    obj = bpy.context.active_object
    obj.scale = mathutils.Vector(size)
    bpy.ops.object.transform_apply(scale=True, rotation=True)
    obj.location = (0.0, 0.0, 0.0)
    bpy.ops.object.transform_apply(location=True)
    return obj


def at(obj, point):
    """Translate the mesh so its local origin lands at world `point`."""
    delta = mathutils.Vector(point) - mathutils.Vector((0.0, 0.0, 0.0))
    obj.location += delta
    bpy.ops.object.transform_apply(location=True)


def sit(obj, local_point, world_point):
    """Translate the mesh so local `local_point` lands at world `world_point`
    (used to put an angled part's end on a mount)."""
    world = obj.matrix_world @ mathutils.Vector(local_point)
    obj.location += mathutils.Vector(world_point) - world
    bpy.ops.object.transform_apply(location=True)


def bevel(obj, width=BEVEL_WIDTH):
    """Bevel modifier, 2 segments, applied to every edge."""
    mod = obj.modifiers.new("Bevel", "BEVEL")
    mod.segments = BEVEL_SEGMENTS
    mod.width = width
    mod.limit_method = "NONE"
    bpy.ops.object.modifier_apply(modifier="Bevel")


def paint(obj, name):
    obj.data.materials.append(bpy.data.materials[name])


def clear_scene():
    bpy.ops.object.select_all(action="SELECT")
    bpy.ops.object.delete()
    for collection in (bpy.data.meshes, bpy.data.materials, bpy.data.textures,
                       bpy.data.images, bpy.data.cameras, bpy.data.lights,
                       bpy.data.worlds):
        for block in list(collection):
            collection.remove(block)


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


def assemble(parts, name):
    """Join the parts into one object at the origin, flatshade, keep per-face
    materials, name it, and ground its base centre so the pivot sits at the
    base centre with the ground at z = 0 (metres)."""
    bpy.ops.object.select_all(action="DESELECT")
    for p in parts:
        p.select_set(True)
    bpy.context.view_layer.objects.active = parts[-1]
    bpy.ops.object.join()
    obj = bpy.context.active_object
    obj.name = f"{FAMILY}-{name}"
    bpy.ops.object.shade_flat()
    ground(obj)
    return obj


def stats(obj):
    deps = bpy.context.evaluated_depsgraph_get()
    eval_obj = obj.evaluated_get(deps)
    me = eval_obj.to_mesh()
    try:
        me.calc_loop_triangles()
        tris = len(me.loop_triangles)
        xs = [c.co.x for c in me.vertices]
        ys = [c.co.y for c in me.vertices]
        zs = [c.co.z for c in me.vertices]
        bounds = ((min(xs), min(ys), min(zs)), (max(xs), max(ys), max(zs)))
    finally:
        eval_obj.to_mesh_clear()
    return tris, bounds


def export_glb(obj, path):
    bpy.ops.object.select_all(action="DESELECT")
    obj.select_set(True)
    bpy.context.view_layer.objects.active = obj
    bpy.ops.export_scene.gltf(
        filepath=path,
        export_format="GLB",
        export_apply=True,
        use_selection=True,
    )


def preview_world():
    w = bpy.data.worlds.new("World")
    w.use_nodes = True
    bg = w.node_tree.nodes["Background"]
    bg.inputs["Color"].default_value = (0.45, 0.60, 0.80, 1.0)  # cool sky fill
    bg.inputs["Strength"].default_value = 0.35
    bpy.context.scene.world = w
    bpy.ops.object.light_add(type="SUN", location=(0.0, 0.0, 6.0))
    sun = bpy.context.active_object
    sun.data.color = (1.00, 0.86, 0.72)  # warm sun
    sun.data.energy = 4.0
    sun.rotation_euler = (0.7, -0.5, 0.4)
    scene = bpy.context.scene
    scene.render.engine = "CYCLES"
    scene.cycles.samples = 16
    scene.cycles.device = "CPU"
    scene.render.resolution_x = 512
    scene.render.resolution_y = 512


def place_camera(elev_deg, azim_deg, radius, target):
    cam_data = bpy.data.cameras.new("Camera")
    cam = bpy.data.objects.new("Camera", cam_data)
    bpy.context.collection.objects.link(cam)
    bpy.context.scene.camera = cam
    e = math.radians(elev_deg)
    a = math.radians(azim_deg)
    ce = math.cos(e)
    cam.location = mathutils.Vector((
        radius * ce * math.cos(a),
        radius * ce * math.sin(a),
        radius * math.sin(e),
    ))
    direction = mathutils.Vector(target) - cam.location
    cam.rotation_euler = direction.to_track_quat("-Z", "Y").to_euler()
    return cam


def render_preview(cam, path):
    bpy.context.scene.camera = cam
    bpy.context.scene.render.filepath = path
    bpy.ops.render.render(write_still=True)


def read_glb(path):
    """Parse the GLB container: 12-byte header, then 8-byte chunk headers +
    chunk data. Returns (json, bin_bytes). No packages."""
    with open(path, "rb") as f:
        data = f.read()
    if data[:4] != b"glTF":
        raise ValueError(f"{path}: not a GLB (bad magic)")
    import struct
    version, length = struct.unpack_from("<II", data, 4)
    if version != 2:
        raise ValueError(f"{path}: unsupported glTF version {version}")
    json_bytes = b""
    bin_bytes = b""
    offset = 12
    while offset < length:
        chunk_len, chunk_type = struct.unpack_from("<II", data, offset)
        chunk = data[offset + 8: offset + 8 + chunk_len]
        if chunk_type == 0x4E4F534A:  # "JSON"
            json_bytes = chunk
        elif chunk_type == 0x004E4942:  # "BIN"
            bin_bytes = chunk
        offset += 8 + chunk_len
    import json as _json
    return _json.loads(json_bytes.decode("utf-8")), bin_bytes, data


def glb_file_bounds_min_y(path):
    json, bin_bytes, _ = read_glb(path)
    if not bin_bytes:
        return 0.0
    comp_size = {5120: 1, 5121: 1, 5122: 2, 5123: 2, 5125: 4, 5126: 4}
    type_count = {"SCALAR": 1, "VEC2": 2, "VEC3": 3, "VEC4": 4}
    import struct as _struct
    min_y = float("inf")
    for mesh in json["meshes"]:
        for prim in mesh["primitives"]:
            if "POSITION" not in prim.get("attributes", {}):
                continue
            acc = json["accessors"][prim["attributes"]["POSITION"]]
            bv = json["bufferViews"][acc["bufferView"]]
            buf = json["buffers"][bv["buffer"]]
            start = buf.get("byteOffset", 0) + bv.get("byteOffset", 0) + acc.get("byteOffset", 0)
            stride = bv.get("byteStride") or comp_size[acc["componentType"]] * type_count[acc["type"]]
            csize = comp_size[acc["componentType"]]
            count = acc["count"]
            base = 8 + 12  # skip header: positions live in the BIN chunk data
            view = bin_bytes
            for i in range(count):
                voff = start + i * stride + 1 * csize  # Y component
                (y,) = _struct.unpack_from("<f" if csize == 4 else "<e", view, voff)
                if y < min_y:
                    min_y = y
    return min_y if min_y != float("inf") else 0.0


# ---------------------------------------------------------------- models

def build_scout_drone():
    """Small quadcopter drone: a bevelled body and dome, four thin arms with
    rotor caps, and one live_status beacon on top. Reads from above as a cross
    with a light."""
    parts = []
    # body, bottom on the ground
    p = cube((0.80, 0.80, 0.28))
    sit(p, (-0.40, -0.40, 0.0), (0.0, 0.0, 0.0))
    bevel(p); paint(p, "pal_slate"); parts.append(p)
    # dome on the body
    p = cube((0.50, 0.50, 0.30))
    sit(p, (-0.25, -0.25, 0.28), (0.0, 0.0, 0.28))
    bevel(p); paint(p, "pal_slate"); parts.append(p)
    # four arms radiating from the body sides (unbeveled detail boxes)
    for sx, sy in ((0.50, 0.0), (-0.50, 0.0), (0.0, 0.50), (0.0, -0.50)):
        p = cube((0.07, 0.48, 0.03))
        at(p, (sx, sy, 0.15))
        paint(p, "pal_brass"); parts.append(p)
        # rotor cap at arm end
        p = cube((0.14, 0.14, 0.03))
        at(p, (sx * 1.06, sy * 1.06, 0.15))
        paint(p, "pal_slate"); parts.append(p)
    # live_status beacon on top of the dome
    p = cube((0.14, 0.14, 0.12))
    at(p, (0.0, 0.0, 0.58))
    paint(p, "live_status"); parts.append(p)
    return assemble(parts, "scout-drone")


def build_cargo_cart():
    """Wheeled cargo cart: bevelled chassis and bed, four wheels, a side seam,
    and one live_status beacon on a pole at the front. Reads as a cart from the
    side and from above."""
    parts = []
    # chassis, bottom on the ground
    p = cube((1.50, 0.70, 0.28))
    sit(p, (-0.75, -0.35, 0.0), (0.0, 0.0, 0.0))
    bevel(p); paint(p, "pal_slate"); parts.append(p)
    # bed sides
    p = cube((1.30, 0.50, 0.55))
    sit(p, (-0.65, -0.25, 0.28), (0.0, 0.0, 0.56))
    bevel(p); paint(p, "pal_teal"); parts.append(p)
    # panel seam along the bed side (slate)
    p = cube((1.34, 0.04, 0.45))
    at(p, (0.0, 0.27, 0.56))
    paint(p, "pal_slate"); parts.append(p)
    # four wheels at the corners
    for sx, sy in ((0.60, 0.28), (-0.60, 0.28), (0.60, -0.28), (-0.60, -0.28)):
        p = cube((0.20, 0.20, 0.38))
        at(p, (sx, sy, 0.19))
        paint(p, "pal_brass"); parts.append(p)
    # live_status beacon on a pole at the front
    p = cube((0.08, 0.08, 0.50))
    at(p, (0.0, -0.72, 0.55))
    paint(p, "pal_brass"); parts.append(p)
    p = cube((0.16, 0.16, 0.12))
    at(p, (0.0, -0.84, 0.80))
    paint(p, "live_status"); parts.append(p)
    return assemble(parts, "cargo-cart")


def build_shuttle_pod():
    """Small shuttle: bevelled fuselage and swept wings, tail fin, cockpit
    glass, and one live_status beacon on the nose. Reads as a pod from above
    and from the side."""
    parts = []
    # fuselage, bottom on the ground
    p = cube((0.50, 0.50, 2.00))
    sit(p, (-0.25, -0.25, 0.0), (0.0, 0.0, 0.0))
    bevel(p); paint(p, "pal_slate"); parts.append(p)
    # swept wings across the mid fuselage
    p = cube((1.50, 1.50, 0.06))
    sit(p, (-0.75, -0.75, 0.90), (0.0, 0.0, 0.95))
    bevel(p); paint(p, "pal_teal"); parts.append(p)
    # tail fin at the back
    p = cube((0.08, 0.50, 0.50))
    sit(p, (-0.04, -0.25, 1.40), (0.0, 0.0, 1.65))
    paint(p, "pal_slate"); parts.append(p)
    # cockpit glass on the front/top of the fuselage
    p = cube((0.40, 0.07, 0.50))
    at(p, (0.42, 0.0, 1.70))
    paint(p, "pal_glass"); parts.append(p)
    # live_status beacon on the nose tip
    p = cube((0.14, 0.14, 0.14))
    at(p, (0.60, 0.0, 1.00))
    paint(p, "live_status"); parts.append(p)
    return assemble(parts, "shuttle-pod")


def build_service_cart():
    """Service cart: bevelled flatbed and side rail, handle bar, four wheels,
    and one live_status beacon on a pole at the front. Reads as a cart from
    every angle."""
    parts = []
    # flatbed, bottom on the ground
    p = cube((1.25, 0.65, 0.22))
    sit(p, (-0.625, -0.325, 0.0), (0.0, 0.0, 0.0))
    bevel(p); paint(p, "pal_slate"); parts.append(p)
    # side rail
    p = cube((1.20, 0.60, 0.25))
    sit(p, (-0.60, -0.30, 0.22), (0.0, 0.0, 0.34))
    bevel(p); paint(p, "pal_teal"); parts.append(p)
    # handle bar at the back
    p = cube((0.05, 0.05, 0.60))
    at(p, (0.0, -0.68, 0.58))
    paint(p, "pal_brass"); parts.append(p)
    p = cube((0.28, 0.05, 0.05))
    at(p, (0.0, -0.88, 0.89))
    paint(p, "pal_brass"); parts.append(p)
    # four wheels at the corners
    for sx, sy in ((0.54, 0.26), (-0.54, 0.26), (0.54, -0.26), (-0.54, -0.26)):
        p = cube((0.19, 0.19, 0.35))
        at(p, (sx, sy, 0.175))
        paint(p, "pal_brass"); parts.append(p)
    # live_status beacon on a pole at the front
    p = cube((0.08, 0.08, 0.45))
    at(p, (0.0, 0.72, 0.50))
    paint(p, "pal_brass"); parts.append(p)
    p = cube((0.16, 0.16, 0.10))
    at(p, (0.0, 0.84, 0.73))
    paint(p, "live_status"); parts.append(p)
    return assemble(parts, "service-cart")


def build_hauler_drone():
    """Larger hauler drone: bevelled wide body and centre spine, six arms with
    rotor caps, and one live_status beacon on top. Reads from above as a wide
    hexagon with a light."""
    parts = []
    # wide body, bottom on the ground
    p = cube((1.15, 1.15, 0.38))
    sit(p, (-0.575, -0.575, 0.0), (0.0, 0.0, 0.0))
    bevel(p); paint(p, "pal_slate"); parts.append(p)
    # centre spine
    p = cube((0.22, 0.90, 0.45))
    sit(p, (-0.11, -0.45, 0.38), (0.0, 0.0, 0.60))
    bevel(p); paint(p, "pal_teal"); parts.append(p)
    # six arms radiating from the centre
    for k in range(6):
        ang = math.radians(k * 60.0)
        sx, sy = 0.68 * math.cos(ang), 0.68 * math.sin(ang)
        p = cube((0.09, 0.66, 0.04))
        p.rotation_euler = (0.0, 0.0, math.degrees(ang))
        bpy.ops.object.transform_apply(rotation=True)
        sit(p, (-0.33, 0.0, 0.0), (sx, sy, 0.21))
        paint(p, "pal_brass"); parts.append(p)
        # rotor cap at arm end
        p = cube((0.18, 0.18, 0.04))
        at(p, (sx * 1.06, sy * 1.06, 0.21))
        paint(p, "pal_slate"); parts.append(p)
    # live_status beacon on top of the spine
    p = cube((0.20, 0.20, 0.16))
    at(p, (0.0, 0.0, 0.83))
    paint(p, "live_status"); parts.append(p)
    return assemble(parts, "hauler-drone")


BUILDERS = {
    "scout-drone": build_scout_drone,
    "cargo-cart": build_cargo_cart,
    "shuttle-pod": build_shuttle_pod,
    "service-cart": build_service_cart,
    "hauler-drone": build_hauler_drone,
}


def run(outdir):
    models_dir = os.path.join(outdir, "models")
    previews_dir = os.path.join(outdir, "previews")
    os.makedirs(models_dir, exist_ok=True)
    os.makedirs(previews_dir, exist_ok=True)

    for name in MODELS:
        clear_scene()
        preview_world()
        for mat_name in PALETTE:
            material(mat_name)
        obj = BUILDERS[name]()

        tris, (mn, mx) = stats(obj)

        height = mx[2] - mn[2]
        target = (0.0, 0.0, mn[2] + height / 2)
        radius = max(mx[0] - mn[0], mx[1] - mn[1], height) * 1.5 + 3.0
        for tag, elev, azim in PREVIEW_ANGLES:
            cam = place_camera(elev, azim, radius, target)
            render_preview(cam, os.path.join(previews_dir, f"{FAMILY}-{name}-{tag}.png"))

        glb_path = os.path.join(models_dir, f"{FAMILY}-{name}.glb")
        export_glb(obj, glb_path)
        file_y_min = glb_file_bounds_min_y(glb_path)
        print(
            f"{FAMILY}-{name} tris={tris} "
            f"bounds=({mn[0]:.3f},{mn[1]:.3f},{mn[2]:.3f},"
            f"{mx[0]:.3f},{mx[1]:.3f},{mx[2]:.3f}) "
            f"file_y_min={file_y_min:.4f}"
        )


def main():
    argv = sys.argv[1:]
    if "--" in argv:
        argv = argv[argv.index("--") + 1:]
    outdir = argv[0] if argv else "."
    run(outdir)


if __name__ == "__main__":
    main()
