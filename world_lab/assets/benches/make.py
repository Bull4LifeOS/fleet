"""W-world-w4-02 benches & seating: build the family's 4 Blender models, seeded, headless.

What: one seeded bpy script that builds park-bench, plinth-bench, stool and
lounger seating for World A's places - the places had no place to sit. Each
model is hard-surface furniture in the World A palette (pal_slate structure,
pal_brass warm members, pal_teal accent inlay, pal_glass where a seat or a
side reads as glass). For each model it writes
<outdir>/models/benches-<name>.glb (export_apply, +Y up), renders two 512 px
Cycles previews from two fixed angles into <outdir>/previews/, and prints one
line per model with its triangles and bounds. The Draco copy of each GLB is
made afterwards with the gltf-transform CLI (see README.md), so this script
stays a single deterministic Blender pass.

Why: the world's 3D library is built, not bought; this script is the
reproducible source of the family (SEED fixed, no randomness across runs),
so the Suite's asset bank can drop the GLBs in with no port work and the
row's check.test.mjs can gate them.

Run: blender -b --factory-startup --python make.py -- <outdir>   (outdir
defaults to this script's folder; models/ and previews/ are written under it).
"""
import math
import os
import random
import sys

from mathutils import Vector

SEED = 20261217  # the family's seed: same input, same bytes, every run
PREFIX = "benches-"
TRI_BUDGET = 500  # the brief's per-model triangle budget
GLB_MAX_BYTES = 400 * 1024  # the brief's raw GLB size ceiling

# Two fixed preview angles, shared by the whole family.
ANGLE_A = (45.0, 34.0)   # azimuth deg, elevation deg
ANGLE_B = (215.0, 34.0)
PREVIEW_PX = 512
CYCLES_SAMPLES = 16

PALETTE = {
    "pal_slate": dict(base=(0.16, 0.19, 0.24), metallic=0.0, roughness=0.55),
    "pal_brass": dict(base=(0.78, 0.60, 0.30), metallic=0.8, roughness=0.35),
    "pal_teal": dict(base=(0.10, 0.62, 0.60), metallic=0.0, roughness=0.42),
    "pal_glass": dict(base=(0.62, 0.80, 0.94), metallic=0.0, roughness=0.12,
                      transmission=0.6, ior=1.45),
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
    if "transmission" in spec:
        set_input(bsdf, ["Transmission Weight", "Transmission"], spec["transmission"])
    if "ior" in spec:
        set_input(bsdf, ["IOR"], spec["ior"])
    if "emission" in spec:
        set_input(bsdf, ["Emission Color", "Emission"], (*spec["emission"], 1.0))
        set_input(bsdf, ["Emission Strength"], spec["emission_strength"])
    return mat


class Family:
    def __init__(self):
        import bpy
        self.materials = {name: make_material(name) for name in PALETTE}
        self.model_objects = []

    def mat(self, name):
        return self.materials[name]


def _finish(obj, family, material, bevel_width, name):
    import bpy
    obj.name = name
    obj.data.materials.append(family.mat(material))
    if bevel_width and bevel_width > 0.0:
        mod = obj.modifiers.new("Bevelled-edge", "BEVEL")
        mod.segments = 2
        mod.width = bevel_width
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


def cylinder(family, name, radius, depth, loc, material, vertices=8, bevel=None, rot=None):
    import bpy
    bpy.ops.mesh.primitive_cylinder_add(vertices=vertices, radius=radius, depth=depth,
                                         end_fill_type="NGON")
    obj = bpy.context.active_object
    if rot is not None:
        obj.rotation_euler = rot
        bpy.ops.object.transform_apply(location=False, rotation=True, scale=False)
    obj.location = loc
    w = 0.0
    if bevel is True:
        w = min(0.04, max(0.006, radius * 0.30))
    elif isinstance(bevel, (int, float)):
        w = float(bevel)
    return _finish(obj, family, material, w, name)


def ring(family, name, major, minor, loc, material, major_seg=8, minor_seg=3, rot=None):
    import bpy
    bpy.ops.mesh.primitive_torus_add(major_radius=major, minor_radius=minor,
                                     major_segments=major_seg, minor_segments=minor_seg)
    obj = bpy.context.active_object
    if rot is not None:
        obj.rotation_euler = rot
        bpy.ops.object.transform_apply(location=False, rotation=True, scale=False)
    obj.location = loc
    return _finish(obj, family, material, 0.0, name)


# ---------------------------------------------------------------------------
# model builders
# ---------------------------------------------------------------------------

def build_park_bench(family, rng):
    """Park bench: slate four-leg frame, brass slats, teal seat-edge inlay."""
    for sx in (-0.66, 0.66):
        for sy in (-0.27, 0.27):
            cylinder(family, f"leg-{sx}-{sy}", 0.030, 0.44, (sx, sy, 0.22),
                     "pal_slate", vertices=10, bevel=False)
    for sy in (-0.27, 0.27):
        box(family, f"rail-side-{sy}", (1.38, 0.055, 0.055), (0.0, sy, 0.42),
            "pal_slate", bevel=True)
    for sy in (-0.16, 0.0, 0.16):
        box(family, f"slat-seat-{sy}", (1.44, 0.115, 0.04), (0.0, sy, 0.462),
            "pal_brass", bevel=False)
    for sx in (-0.66, 0.66):
        box(family, f"post-back-{sx}", (0.05, 0.05, 0.52), (sx, 0.27, 0.53),
            "pal_slate", bevel=False)
    for z, sy in ((0.62, 0.255), (0.76, 0.285)):
        box(family, f"slat-back-{z}", (1.38, 0.10, 0.04), (0.0, sy, z),
            "pal_brass", bevel=False, rot=(math.radians(10.0), 0.0, 0.0))
    box(family, "inlay-seat-edge", (1.46, 0.03, 0.012), (0.0, -0.215, 0.474),
        "pal_teal", bevel=False)


def build_plinth_bench(family, rng):
    """Plinth bench: a solid slate seat block on brass feet, glass seat top."""
    box(family, "plinth", (1.30, 0.46, 0.40), (0.0, 0.0, 0.20), "pal_slate", bevel=True)
    box(family, "back", (1.30, 0.10, 0.28), (0.0, 0.19, 0.54), "pal_slate", bevel=False)
    box(family, "seat-glass", (1.26, 0.40, 0.02), (0.0, -0.01, 0.41), "pal_glass", bevel=False)
    for sx in (-0.50, 0.50):
        box(family, f"foot-{sx}", (0.36, 0.30, 0.05), (sx, 0.0, 0.025),
            "pal_brass", bevel=False)
    box(family, "inlay-front", (1.28, 0.02, 0.05), (0.0, -0.225, 0.22), "pal_teal", bevel=False)
    for sx in (-0.52, 0.52):
        cylinder(family, f"stud-{sx}", 0.022, 0.024, (sx, -0.235, 0.22),
                 "pal_brass", vertices=8, bevel=False,
                 rot=(0.0, math.radians(90.0), 0.0))


def build_stool(family, rng):
    """Stool: a backless three-leg seat - glass top, slate splayed legs."""
    cylinder(family, "seat", 0.19, 0.045, (0.0, 0.0, 0.46), "pal_glass",
             vertices=12, bevel=False)
    # three legs, splayed 7 degrees outward from their foot circle
    legs = (
        ("leg-front", (0.0, 0.115, 0.24), (math.radians(-7.0), 0.0, 0.0)),
        ("leg-left", (-0.0996, -0.0575, 0.24), (math.radians(3.52), math.radians(-6.10), 0.0)),
        ("leg-right", (0.0996, -0.0575, 0.24), (math.radians(3.52), math.radians(6.10), 0.0)),
    )
    for name, loc, rot in legs:
        cylinder(family, name, 0.024, 0.48, loc, "pal_slate", vertices=10,
                 bevel=False, rot=rot)
    ring(family, "foot-ring", 0.135, 0.012, (0.0, 0.0, 0.05), "pal_brass",
         major_seg=12, minor_seg=3)
    cylinder(family, "inlay-seat", 0.12, 0.008, (0.0, 0.0, 0.487), "pal_teal",
             vertices=12, bevel=False)


def build_lounger(family, rng):
    """Lounger: a reclined deck seat - brass panels, glass side blades."""
    box(family, "seat-panel", (0.56, 1.30, 0.05), (0.0, 0.0, 0.30), "pal_brass",
        bevel=True, rot=(0.0, math.radians(-14.0), 0.0))
    box(family, "back-panel", (0.56, 0.62, 0.05), (-0.32, 0.0, 0.44), "pal_brass",
        bevel=True, rot=(0.0, math.radians(-58.0), 0.0))
    box(family, "head-cushion", (0.50, 0.14, 0.10), (-0.55, 0.0, 0.60), "pal_teal",
        bevel=False)
    for sx in (-0.28, 0.28):
        box(family, f"blade-glass-{sx}", (0.02, 1.10, 0.26), (sx, 0.0, 0.26),
            "pal_glass", bevel=False, rot=(0.0, math.radians(-14.0), 0.0))
    for sx in (-0.72, -0.24, 0.30, 0.76):
        for sy in (-0.24, 0.24):
            box(family, f"leg-{sx}-{sy}", (0.05, 0.05, 0.42), (sx, sy, 0.16),
                "pal_slate", bevel=False,
                rot=(math.radians(2.0 if sx < 0 else -2.0), math.radians(3.0), 0.0))
    for sy in (-0.26, 0.26):
        box(family, f"armrest-{sy}", (0.05, 0.62, 0.05), (0.0, sy, 0.40),
            "pal_brass", bevel=False, rot=(0.0, math.radians(-14.0), 0.0))


BUILDERS = {
    "park-bench": build_park_bench,
    "plinth-bench": build_plinth_bench,
    "stool": build_stool,
    "lounger": build_lounger,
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
    import bpy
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
    bg.inputs[0].default_value = (0.20, 0.30, 0.55, 1.0)  # cool sky fill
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