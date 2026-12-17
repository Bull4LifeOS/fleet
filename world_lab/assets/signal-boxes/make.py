"""W-world-w4-19 signal boxes: build the family's 4 Blender models, seeded, headless.

What: one seeded bpy script that builds post, dwarf, gantry and cantilever
signals for World A's places. Each model carries a live_signal face - an
emissive aspect plate whose colour/strength a live signal reading drives,
so the places read as traffic control instead of primitives. For each model
it writes <outdir>/models/signal-boxes-<name>.glb (export_apply, +Y up),
renders two 512 px Cycles previews from two fixed angles into
<outdir>/previews/, and prints one line per model with its triangles and
bounds. Palette: pal_slate, pal_brass, pal_teal, pal_glass, live_signal
(emissive, strength 2.5 - the live reading drives it).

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
PREFIX = "signal-boxes-"
TRI_BUDGET = 600  # the brief's per-model triangle budget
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
    "live_signal": dict(base=(0.05, 0.14, 0.13), metallic=0.0, roughness=0.5,
                        emission=(0.95, 0.20, 0.05), emission_strength=2.5),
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

def build_post(family, rng):
    """Post signal: brass base, slate pole and head, brass visor, live_signal aspect."""
    box(family, "base", (0.44, 0.44, 0.08), (0.0, 0.0, 0.04), "pal_brass", bevel=True)
    cylinder(family, "pole", 0.06, 1.40, (0.0, 0.0, 0.76), "pal_slate", vertices=6, bevel=False)
    box(family, "head", (0.24, 0.10, 0.32), (0.0, 0.0, 1.62), "pal_slate", bevel=True)
    box(family, "visor", (0.28, 0.14, 0.06), (0.0, 0.0, 1.80), "pal_brass", bevel=False)
    box(family, "live_signal", (0.17, 0.02, 0.15), (0.04, 0.0, 1.64), "live_signal", bevel=False)


def build_dwarf(family, rng):
    """Low shunting signal: short post with a teal head and a live_signal aspect."""
    box(family, "base", (0.38, 0.38, 0.10), (0.0, 0.0, 0.05), "pal_brass", bevel=True)
    box(family, "post", (0.10, 0.10, 0.70), (0.0, 0.0, 0.45), "pal_slate", bevel=False)
    box(family, "head", (0.18, 0.08, 0.22), (0.0, 0.0, 0.96), "pal_teal", bevel=True)
    box(family, "visor", (0.22, 0.10, 0.05), (0.0, 0.0, 1.08), "pal_brass", bevel=False)
    box(family, "live_signal", (0.13, 0.02, 0.11), (0.02, 0.0, 0.97), "live_signal", bevel=False)


def build_gantry(family, rng):
    """Overhead gantry: two posts, a beam, a hanging head with a live_signal aspect."""
    box(family, "base-left", (0.50, 0.50, 0.10), (-1.45, 0.0, 0.05), "pal_brass", bevel=True)
    box(family, "base-right", (0.50, 0.50, 0.10), (1.45, 0.0, 0.05), "pal_brass", bevel=True)
    cylinder(family, "post-left", 0.07, 2.50, (-1.45, 0.0, 1.30), "pal_slate", vertices=6, bevel=False)
    cylinder(family, "post-right", 0.07, 2.50, (1.45, 0.0, 1.30), "pal_slate", vertices=6, bevel=False)
    box(family, "beam", (3.00, 0.10, 0.10), (0.0, 0.0, 2.62), "pal_brass", bevel=True)
    box(family, "head", (0.22, 0.09, 0.28), (0.0, -0.22, 2.94), "pal_slate", bevel=True)
    box(family, "visor", (0.26, 0.13, 0.06), (0.0, -0.22, 3.10), "pal_brass", bevel=False)
    box(family, "live_signal", (0.16, 0.02, 0.13), (0.03, -0.22, 2.96), "live_signal", bevel=False)


def build_cantilever(family, rng):
    """Cantilever signal: one post with a side arm carrying the head at its end."""
    box(family, "base", (0.52, 0.52, 0.10), (0.0, 0.0, 0.05), "pal_brass", bevel=True)
    cylinder(family, "post", 0.07, 2.10, (0.0, 0.0, 1.10), "pal_slate", vertices=6, bevel=False)
    box(family, "arm", (1.80, 0.10, 0.10), (0.95, 0.0, 2.20), "pal_brass", bevel=True)
    box(family, "head", (0.22, 0.09, 0.28), (1.90, 0.0, 2.20), "pal_slate", bevel=True,
        rot=(0.0, math.radians(10.0), 0.0))
    box(family, "visor", (0.26, 0.13, 0.06), (2.00, 0.0, 2.34), "pal_brass", bevel=False,
        rot=(0.0, math.radians(10.0), 0.0))
    box(family, "live_signal", (0.16, 0.02, 0.13), (1.93, 0.0, 2.22), "live_signal", bevel=False,
        rot=(0.0, math.radians(10.0), 0.0))


BUILDERS = {
    "post": build_post,
    "dwarf": build_dwarf,
    "gantry": build_gantry,
    "cantilever": build_cantilever,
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
