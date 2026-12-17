"""W-world-w4-18 water-tanks: build the family's 4 Blender models, seeded, headless.

What: one seeded bpy script that builds World A's water tanks and reservoirs -
tower (steel elevated tank on a trestle), standpipe (tall ground tank on a
concrete plinth), reservoir (open embanked basin) and cistern (roofed bolted
panel tank). Every model carries a water column named live_level (material
live_level, emissive strength 2) that a live reading drives: on the closed
tanks it stands inside a pal_glass sight gauge on the tank wall, on the open
reservoir it is the water surface itself. For each model it writes
<outdir>/models/water-tanks-<name>.glb (export_apply, +Y up), renders two
512 px Cycles previews from two fixed angles into <outdir>/previews/, and
prints one line per model with its triangles and bounds. Palette: pal_slate,
pal_brass, pal_teal, pal_glass, live_level.

Why: World A's places carry no capacity reading - the admin-rated look is 1/10
because buildings read as primitives; this family makes the water storage of a
place legible at a glance and gives the gauge a mesh to drive. The script is the
reproducible source of the family (SEED fixed, no randomness across runs), so
the Suite's asset bank can drop the GLBs in with no port work and the row's
check.test.mjs can gate them.

Run: blender -b --factory-startup --python make.py -- <outdir>   (outdir defaults to
this script's folder; models/ and previews/ are written under it).
"""
import math
import os
import random
import sys

from mathutils import Vector

SEED = 20261217  # the family's seed: same input, same bytes, every run
PREFIX = "water-tanks-"
TRI_BUDGET = 800  # the brief's per-model triangle budget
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
    "live_level": dict(base=(0.05, 0.14, 0.13), metallic=0.0, roughness=0.5,
                       emission=(0.25, 0.95, 0.85), emission_strength=2.0),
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


def cone(family, name, radius_bottom, radius_top, depth, loc, material, vertices=16, rot=None):
    """A truncated cone (hopper, roof, cap): radius_bottom at z=-depth/2."""
    import bpy
    bpy.ops.mesh.primitive_cone_add(vertices=vertices, radius1=radius_bottom,
                                    radius2=radius_top, depth=depth,
                                    end_fill_type="NGON")
    obj = bpy.context.active_object
    if rot is not None:
        obj.rotation_euler = rot
        bpy.ops.object.transform_apply(location=False, rotation=True, scale=False)
    obj.location = loc
    return _finish(obj, family, material, 0.0, name)


def gauge(family, tag, x, y, z_bot, z_top, shard):
    """A sight gauge on a tank wall: a pal_glass tube with the live_level
    water column inside it (z span in metres from the tank floor up). The Suite
    scales/moves the live_level column with the live reading."""
    h = z_top - z_bot
    mid = 0.5 * (z_bot + z_top)
    cylinder(family, f"gauge-{tag}", 0.10, h, (x, y, mid), "pal_glass", vertices=12)
    level_h = max(0.2, h * shard)
    level_mid = z_bot + 0.5 * level_h
    cylinder(family, "live_level", 0.055, level_h, (x, y, level_mid), "live_level",
             vertices=12)


# ---------------------------------------------------------------------------
# model builders
# ---------------------------------------------------------------------------

def build_tower(family, rng):
    """Elevated steel water tower: trestle legs, deck, shell, funnel bottom,
    vented conical roof, ladder and a sight gauge on the shell wall."""
    for (lx, ly, tag) in ((1.25, 1.25, "a"), (-1.25, 1.25, "b"),
                          (1.25, -1.25, "c"), (-1.25, -1.25, "d")):
        cylinder(family, f"leg-{tag}", 0.10, 4.2, (lx, ly, 2.10), "pal_slate", vertices=8)
    box(family, "tie-x-front", (2.70, 0.09, 0.09), (0.0, 1.25, 2.10), "pal_brass")
    box(family, "tie-x-back", (2.70, 0.09, 0.09), (0.0, -1.25, 2.10), "pal_brass")
    box(family, "tie-y-left", (0.09, 2.70, 0.09), (1.25, 0.0, 2.10), "pal_brass")
    box(family, "tie-y-right", (0.09, 2.70, 0.09), (-1.25, 0.0, 2.10), "pal_brass")
    cylinder(family, "deck", 1.90, 0.14, (0.0, 0.0, 4.27), "pal_slate", vertices=16)
    cylinder(family, "shell", 2.00, 2.60, (0.0, 0.0, 5.64), "pal_slate", vertices=16)
    cone(family, "funnel", 2.00, 0.35, 0.90, (0.0, 0.0, 3.89), "pal_slate", vertices=16)
    cone(family, "roof", 2.15, 0.15, 0.80, (0.0, 0.0, 7.34), "pal_teal", vertices=16)
    cylinder(family, "vent", 0.13, 0.50, (0.0, 0.0, 7.90), "pal_brass", vertices=8)
    cone(family, "vent-cap", 0.20, 0.02, 0.14, (0.0, 0.0, 8.21), "pal_brass", vertices=8)
    gauge(family, "shell", 2.02, 0.0, 4.60, 7.00, 0.55)
    # ladder up the -y wall
    cylinder(family, "ladder-rail-l", 0.025, 4.60, (-0.28, -1.98, 6.30),
             "pal_brass", vertices=8)
    cylinder(family, "ladder-rail-r", 0.025, 4.60, (0.28, -1.98, 6.30),
             "pal_brass", vertices=8)
    for i, rz in enumerate((5.00, 5.75, 6.50, 7.25)):
        box(family, f"ladder-rung-{i}", (0.58, 0.05, 0.05), (0.0, -1.98, rz), "pal_brass")


def build_standpipe(family, rng):
    """Standpipe: a tall cylindrical ground tank on a stepped concrete plinth,
    banded shell, conical roof with a stack, and a full-height sight gauge."""
    cylinder(family, "plinth-step", 2.30, 0.35, (0.0, 0.0, 0.625), "pal_slate", vertices=16)
    cylinder(family, "plinth", 2.70, 0.45, (0.0, 0.0, 0.225), "pal_slate", vertices=20)
    cylinder(family, "band-low", 2.03, 0.12, (0.0, 0.0, 1.60), "pal_brass", vertices=16)
    cylinder(family, "shell", 2.00, 6.00, (0.0, 0.0, 3.80), "pal_slate", vertices=20)
    cylinder(family, "band-high", 2.03, 0.12, (0.0, 0.0, 6.00), "pal_brass", vertices=16)
    cone(family, "roof", 2.05, 0.12, 0.85, (0.0, 0.0, 7.22), "pal_teal", vertices=16)
    cylinder(family, "stack", 0.40, 0.50, (0.0, 0.0, 7.90), "pal_brass", vertices=8)
    gauge(family, "shell", 2.05, 0.0, 1.10, 6.50, 0.65)


def build_reservoir(family, rng):
    """Open service reservoir: a concrete box basin with coping, sloped
    embankments on the long sides, inlet and outlet pipes, and the water
    surface itself as live_level."""
    box(family, "floor", (7.40, 5.40, 0.30), (0.0, 0.0, 0.15), "pal_slate")
    box(family, "wall-north", (7.40, 0.60, 1.30), (0.0, 2.40, 0.95), "pal_slate")
    box(family, "wall-south", (7.40, 0.60, 1.30), (0.0, -2.40, 0.95), "pal_slate")
    box(family, "wall-east", (0.60, 5.40, 1.30), (3.40, 0.0, 0.95), "pal_slate")
    box(family, "wall-west", (0.60, 5.40, 1.30), (-3.40, 0.0, 0.95), "pal_slate")
    box(family, "coping-north", (7.90, 0.72, 0.07), (0.0, 2.40, 1.625), "pal_brass")
    box(family, "coping-south", (7.90, 0.72, 0.07), (0.0, -2.40, 1.625), "pal_brass")
    box(family, "coping-east", (0.72, 6.00, 0.07), (3.40, 0.0, 1.625), "pal_brass")
    box(family, "coping-west", (0.72, 6.00, 0.07), (-3.40, 0.0, 1.625), "pal_brass")
    box(family, "bank-north", (7.40, 2.10, 0.24), (0.0, 3.70, 0.60), "pal_teal",
        rot=(math.radians(-11.0), 0.0, 0.0))
    box(family, "bank-south", (7.40, 2.10, 0.24), (0.0, -3.70, 0.60), "pal_teal",
        rot=(math.radians(11.0), 0.0, 0.0))
    box(family, "live_level", (6.40, 4.40, 1.05), (0.0, 0.0, 0.825), "live_level")
    cylinder(family, "pipe-inlet", 0.16, 0.60, (0.0, 2.72, 1.00), "pal_brass",
             vertices=8, rot=(math.radians(90.0), 0.0, 0.0))
    cylinder(family, "pipe-outlet", 0.14, 0.60, (-3.72, 0.0, 0.80), "pal_brass",
             vertices=8, rot=(0.0, math.radians(90.0), 0.0))


def build_cistern(family, rng):
    """Cistern: a roofed bolted panel tank - slate box with brass panel seams,
    skirt, roof and hatch, a drain pipe, and a sight gauge at one corner."""
    box(family, "body", (3.60, 3.60, 2.40), (0.0, 0.0, 1.20), "pal_slate", bevel=True)
    box(family, "seam-north", (3.66, 0.045, 2.46), (0.0, 1.806, 1.20), "pal_brass")
    box(family, "seam-south", (3.66, 0.045, 2.46), (0.0, -1.806, 1.20), "pal_brass")
    box(family, "seam-east", (0.045, 3.66, 2.46), (1.806, 0.0, 1.20), "pal_brass")
    box(family, "seam-west", (0.045, 3.66, 2.46), (-1.806, 0.0, 1.20), "pal_brass")
    box(family, "skirt", (3.80, 3.80, 0.12), (0.0, 0.0, 0.06), "pal_brass")
    box(family, "roof", (3.80, 3.80, 0.14), (0.0, 0.0, 2.37), "pal_brass", bevel=True)
    cylinder(family, "hatch", 0.50, 0.16, (0.60, 0.60, 2.52), "pal_teal", vertices=8)
    cylinder(family, "pipe-drain", 0.14, 0.50, (0.0, -2.02, 0.40), "pal_brass",
             vertices=8, rot=(math.radians(90.0), 0.0, 0.0))
    gauge(family, "corner", 1.98, 1.42, 0.10, 2.60, 0.62)


BUILDERS = {
    "tower": build_tower,
    "standpipe": build_standpipe,
    "reservoir": build_reservoir,
    "cistern": build_cistern,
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
    for name in BUILDERS:
        tris, minv, maxv, nbytes = build_one(name, outdir, seeds[name])
        log(
            f"model {PREFIX}{name} tris={tris} "
            f"min=({minv.x:.3f},{minv.y:.3f},{minv.z:.3f}) "
            f"max=({maxv.x:.3f},{maxv.y:.3f},{maxv.z:.3f}) bytes={nbytes}"
        )
    log(f"built {len(BUILDERS)} model(s) in {outdir}")


if __name__ == "__main__":
    main()