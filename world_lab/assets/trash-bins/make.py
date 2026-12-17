"""W-world-w4-12 trash bins & receptacles: build the family's 4 Blender models, seeded, headless.

What: one seeded bpy script that builds four street-furniture receptacles for
World A's places - a park bin, a recycling station (twin bins on a frame), a
big-belly container with a side service door, and a slatted basket bin. Each
model carries the World A palette only (pal_slate bodies, pal_brass rims,
frames and doors, pal_teal bands, hoods and liners), so the places read as
street furniture instead of primitives. For each model it writes
<outdir>/models/trash-bins-<name>.glb (export_apply=True, +Y up), renders two
512 px Cycles previews from two fixed angles into <outdir>/previews/, and
prints one line per model with its triangles and bounds.

Why: the world's 3D library is built, not bought; this script is the
reproducible source of the family (SEED fixed, no randomness across runs), so
the Suite's asset bank can drop the GLBs in with no port work and the row's
check.test.mjs can gate them.

Run: blender -b --factory-startup --python make.py -- <outdir>   (outdir
defaults to this script's folder; models/ and previews/ are written under it).
"""
import math
import os
import random
import sys

SEED = 20261217  # the family's seed: same input, same bytes, every run
PREFIX = "trash-bins-"
TRI_BUDGET = 400  # the brief's per-model triangle budget
GLB_MAX_BYTES = 400 * 1024  # the brief's raw GLB size ceiling

# Two fixed preview angles, shared by the whole family.
ANGLE_A = (45.0, 34.0)   # azimuth deg, elevation deg
ANGLE_B = (215.0, 34.0)
PREVIEW_PX = 512
CYCLES_SAMPLES = 16

# The World A palette. This family uses only these three materials.
PALETTE = {
    "pal_slate": dict(base=(0.16, 0.19, 0.24), metallic=0.0, roughness=0.55),
    "pal_brass": dict(base=(0.78, 0.60, 0.30), metallic=0.8, roughness=0.35),
    "pal_teal": dict(base=(0.10, 0.62, 0.60), metallic=0.0, roughness=0.42),
}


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
    import bpy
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
    import bpy
    spec = PALETTE[name]
    mat = bpy.data.materials.new(name)
    bsdf = mat.node_tree.nodes.get("Principled BSDF")
    set_input(bsdf, ["Base Color"], (*spec["base"], 1.0))
    set_input(bsdf, ["Metallic"], spec.get("metallic", 0.0))
    set_input(bsdf, ["Roughness"], spec.get("roughness", 0.5))
    return mat


class Family:
    def __init__(self):
        self.materials = {name: make_material(name) for name in PALETTE}
        self.model_objects = []

    def mat(self, name):
        return self.materials[name]


def _bevel_width(ob, bevel, ref):
    """Bevel width in metres; None/False/0 keeps the edge crisp (saves tris)."""
    if bevel is True:
        return min(0.04, max(0.006, ref * 0.30))
    if isinstance(bevel, (int, float)) and bevel > 0.0:
        return float(bevel)
    return 0.0


def _finish(obj, family, material, bevel_width, name):
    import bpy
    obj.name = name
    obj.data.materials.append(family.mat(material))
    if bevel_width > 0.0:
        mod = obj.modifiers.new("Bevelled-edge", "BEVEL")
        # One segment: this family runs a 400-triangle budget (measured: a
        # 2-segment bevel alone costs 108 tris on a plate and 204 on a body),
        # so the chamfer is one segment and stays angle-limited to hard edges.
        mod.segments = 1
        mod.width = bevel_width
        mod.limit_method = "ANGLE"
        mod.angle_limit = math.radians(30.0)
        bpy.context.view_layer.objects.active = obj
        obj.select_set(True)
        bpy.ops.object.modifier_apply(modifier=mod.name)
        obj.select_set(False)
    # flat-shaded faces: hard-surface look, no smooth gradients on primitives
    bpy.context.view_layer.objects.active = obj
    obj.select_set(True)
    bpy.ops.object.shade_flat()
    obj.select_set(False)
    family.model_objects.append(obj)
    return obj


def box(family, name, dims, loc, material, bevel=None, rot=None):
    import bpy
    bpy.ops.mesh.primitive_cube_add(size=1.0)
    obj = bpy.context.active_object
    obj.dimensions = dims
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    w = 0.0
    if bevel is True:
        w = min(0.045, max(0.006, min(dims) * 0.16))
    elif isinstance(bevel, (int, float)):
        w = float(bevel)
    if rot is not None:
        obj.rotation_euler = rot
        bpy.ops.object.transform_apply(location=False, rotation=True, scale=False)
    obj.location = loc
    return _finish(obj, family, material, w, name)


def cylinder(family, name, radius, depth, loc, material, vertices=10, bevel=None, rot=None):
    import bpy
    bpy.ops.mesh.primitive_cylinder_add(vertices=vertices, radius=radius, depth=depth,
                                        end_fill_type="NGON")
    obj = bpy.context.active_object
    if rot is not None:
        obj.rotation_euler = rot
        bpy.ops.object.transform_apply(location=False, rotation=True, scale=False)
    obj.location = loc
    return _finish(obj, family, material, _bevel_width(obj, bevel, radius), name)


def cone(family, name, radius1, radius2, depth, loc, material, vertices=10, bevel=None):
    import bpy
    bpy.ops.mesh.primitive_cone_add(vertices=vertices, radius1=radius1, radius2=radius2,
                                    depth=depth, end_fill_type="NGON")
    obj = bpy.context.active_object
    obj.location = loc
    return _finish(obj, family, material, _bevel_width(obj, bevel, radius1), name)


def ring(family, name, major, minor, loc, material, major_seg=10, minor_seg=3):
    import bpy
    bpy.ops.mesh.primitive_torus_add(major_radius=major, minor_radius=minor,
                                      major_segments=major_seg,
                                      minor_segments=minor_seg)
    obj = bpy.context.active_object
    obj.location = loc
    return _finish(obj, family, material, 0.0, name)


# ---------------------------------------------------------------------------
# model builders
# ---------------------------------------------------------------------------

def build_park_bin(family, rng):
    """Park bin: pedestal litter bin - brass base, chamfered slate body, teal band, brass cap."""
    cylinder(family, "base", 0.22, 0.06, (0.0, 0.0, 0.03), "pal_brass", vertices=10)
    cylinder(family, "body", 0.18, 0.60, (0.0, 0.0, 0.38), "pal_slate", vertices=12, bevel=True)
    cylinder(family, "band", 0.185, 0.07, (0.0, 0.0, 0.71), "pal_teal", vertices=12)
    cylinder(family, "rim", 0.20, 0.04, (0.0, 0.0, 0.765), "pal_brass", vertices=12)
    cone(family, "cap", 0.19, 0.0, 0.10, (0.0, 0.0, 0.835), "pal_brass", vertices=12)
    cylinder(family, "finial", 0.025, 0.07, (0.0, 0.0, 0.92), "pal_teal", vertices=8)


def build_recycling_station(family, rng):
    """Recycling station: twin bins on a shared brass frame - slate left, teal right."""
    box(family, "plinth", (0.92, 0.40, 0.08), (0.0, 0.0, 0.04), "pal_slate")
    box(family, "post-left", (0.07, 0.07, 1.06), (-0.40, 0.0, 0.61), "pal_brass")
    box(family, "post-right", (0.07, 0.07, 1.06), (0.40, 0.0, 0.61), "pal_brass")
    box(family, "beam", (0.90, 0.09, 0.09), (0.0, 0.0, 1.16), "pal_brass", bevel=True)
    cylinder(family, "body-left", 0.155, 0.80, (-0.21, 0.0, 0.48), "pal_slate",
             vertices=10, bevel=True)
    cylinder(family, "body-right", 0.155, 0.80, (0.21, 0.0, 0.48), "pal_teal",
             vertices=10, bevel=True)
    cone(family, "hood-left", 0.175, 0.045, 0.16, (-0.21, 0.0, 0.96), "pal_brass", vertices=8)
    cone(family, "hood-right", 0.175, 0.045, 0.16, (0.21, 0.0, 0.96), "pal_brass", vertices=8)


def build_big_belly(family, rng):
    """Big-belly container: tall slate body, teal rim, brass side door and grab handle."""
    cylinder(family, "base", 0.30, 0.05, (0.0, 0.0, 0.025), "pal_slate", vertices=12)
    cylinder(family, "body", 0.26, 1.12, (0.0, 0.0, 0.61), "pal_slate", vertices=14, bevel=True)
    cylinder(family, "rim", 0.28, 0.06, (0.0, 0.0, 1.215), "pal_teal", vertices=14)
    cone(family, "dome", 0.24, 0.06, 0.16, (0.0, 0.0, 1.325), "pal_slate", vertices=14)
    cylinder(family, "door", 0.17, 0.06, (0.265, 0.0, 0.58), "pal_brass", vertices=14,
             rot=(0.0, math.pi / 2.0, 0.0))
    box(family, "handle", (0.04, 0.12, 0.035), (0.30, 0.0, 0.60), "pal_brass")


def build_slat_bin(family, rng):
    """Slat bin: brass foot and slats round a slate base ring, teal liner, brass top ring."""
    cylinder(family, "foot", 0.07, 0.06, (0.0, 0.0, 0.03), "pal_brass", vertices=8)
    cylinder(family, "base-ring", 0.235, 0.05, (0.0, 0.0, 0.065), "pal_slate",
             vertices=10)
    for i in range(8):
        ang = i * math.pi / 4.0
        box(family, f"slat-{i}", (0.028, 0.028, 0.44),
            (0.205 * math.cos(ang), 0.205 * math.sin(ang), 0.31), "pal_brass")
    cylinder(family, "liner", 0.185, 0.025, (0.0, 0.0, 0.53), "pal_teal", vertices=10)
    ring(family, "top-ring", 0.205, 0.018, (0.0, 0.0, 0.535), "pal_brass",
         major_seg=10, minor_seg=3)


BUILDERS = {
    "park-bin": build_park_bin,
    "recycling-station": build_recycling_station,
    "big-belly": build_big_belly,
    "slat-bin": build_slat_bin,
}


def recentre(family):
    import bpy
    from mathutils import Vector
    mins = Vector((1e9, 1e9, 1e9))
    maxs = Vector((-1e9, -1e9, -1e9))
    for obj in family.model_objects:
        for corner in obj.bound_box:
            w = obj.matrix_world @ Vector(corner)
            mins = Vector((min(mins[i], w[i]) for i in range(3)))
            maxs = Vector((max(maxs[i], w[i]) for i in range(3)))
    shift = Vector((-0.5 * (mins.x + maxs.x), -0.5 * (mins.y + maxs.y), -mins.z))
    for obj in family.model_objects:
        obj.location += shift
    # Bake the world transform into the mesh data so the GLB's accessors carry
    # world bounds (ground at 0) instead of per-object local boxes; the row's
    # check.test.mjs reads bounds from accessor min/max with no node transform.
    bpy.ops.object.select_all(action="DESELECT")
    for obj in family.model_objects:
        obj.select_set(True)
        bpy.context.view_layer.objects.active = obj
        bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)
        obj.select_set(False)
    return mins + shift, maxs + shift


def triangles_of(family):
    total = 0
    for obj in family.model_objects:
        mesh = obj.to_mesh()
        mesh.calc_loop_triangles()
        total += len(mesh.loop_triangles)
        obj.to_mesh_clear()
    return total


def export_glb(family, path):
    import bpy
    import addon_utils
    if not hasattr(bpy.ops.export_scene, "gltf"):
        addon_utils.enable("io_scene_gltf2", default_set=False, persistent=True)
    bpy.ops.object.select_all(action="DESELECT")
    for obj in family.model_objects:
        obj.select_set(True)
    bpy.ops.export_scene.gltf(
        filepath=path,
        export_format="GLB",
        export_apply=True,
        export_yup=True,
        use_selection=True,
        export_cameras=False,
        export_animations=False,
        export_skins=False,
        export_morph=False,
        export_lights=False,
        export_extras=False,
        export_image_format="AUTO",
    )


def setup_lighting(scene):
    import bpy
    world = bpy.data.worlds[0] if bpy.data.worlds else bpy.data.worlds.new("World")
    scene.world = world
    world.use_nodes = True
    bg = world.node_tree.nodes.get("Background")
    bg.inputs[0].default_value = (0.32, 0.48, 0.80, 1.0)  # cool sky fill
    bg.inputs[1].default_value = 0.85
    if "Sun" not in bpy.data.objects:
        data = bpy.data.lights.new("Sun", "SUN")
        data.energy = 3.2
        data.color = (1.0, 0.72, 0.45)  # warm sun
        data.angle = 0.05
        sun = bpy.data.objects.new("Sun", data)
        scene.collection.objects.link(sun)
        sun.rotation_euler = (math.radians(38.0), 0.0, math.radians(35.0))


def add_preview_ground(scene):
    import bpy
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


def render_preview(scene, camera, path, az_deg, el_deg, bounds):
    import bpy
    from mathutils import Vector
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
    import bpy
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


def make_camera(scene):
    import bpy
    data = bpy.data.cameras.new("preview-camera")
    data.lens = 45
    data.sensor_fit = "VERTICAL"
    data.sensor_height = 40.0
    cam = bpy.data.objects.new("preview-camera", data)
    scene.collection.objects.link(cam)
    return cam


def build_one(name, outdir, seed):
    import bpy
    rng = random.Random(seed)
    scene = bpy.context.scene
    wipe_scene()
    setup_lighting(scene)
    family = Family()
    BUILDERS[name](family, rng)
    bounds = recentre(family)
    tris = triangles_of(family)
    if tris > TRI_BUDGET:
        raise RuntimeError(f"{name}: {tris} triangles > budget {TRI_BUDGET}")
    models_dir = os.path.join(outdir, "models")
    previews_dir = os.path.join(outdir, "previews")
    os.makedirs(models_dir, exist_ok=True)
    os.makedirs(previews_dir, exist_ok=True)
    glb = os.path.join(models_dir, f"{PREFIX}{name}.glb")
    export_glb(family, glb)
    nbytes = os.path.getsize(glb)
    if nbytes > GLB_MAX_BYTES:
        raise RuntimeError(f"{name}: {nbytes} bytes > ceiling {GLB_MAX_BYTES}")
    setup_render(scene)
    camera = make_camera(scene)
    add_preview_ground(scene)
    for az, el in (ANGLE_A, ANGLE_B):
        tag = f"az{int(round(az))}el{int(round(el))}"
        render_preview(scene, camera,
                       os.path.join(previews_dir, f"{PREFIX}{name}-{tag}.png"),
                       az, el, bounds)
    minv, maxv = bounds
    return tris, minv, maxv, nbytes


def main():
    outdir = outdir_from_argv()
    rng = random.Random(SEED)
    seeds = {name: rng.randrange(1 << 30) for name in BUILDERS}
    lines = []
    for name in BUILDERS:
        tris, minv, maxv, nbytes = build_one(name, outdir, seeds[name])
        lines.append(
            f"model {PREFIX}{name} tris={tris} "
            f"min=({minv.x:.3f},{minv.y:.3f},{minv.z:.3f}) "
            f"max=({maxv.x:.3f},{maxv.y:.3f},{maxv.z:.3f}) bytes={nbytes}"
        )
    for line in lines:
        log(line)
    log(f"built {len(lines)} model(s) in {outdir}")


if __name__ == "__main__":
    main()