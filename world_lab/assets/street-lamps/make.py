"""W-world-w4-04: street lamps & lights 3D family.

What: builds the family's 4 Blender models — civic-post (bent arm, one lantern), twin-arm (a mast
with twin arms meeting at one head), bollard (low walkway light) and flood-arm (a broad head
aimed at the ground) — as GLB in our palette (pal_slate, pal_brass, pal_teal, pal_glass,
live_light) with a Draco copy and two 512 px Cycles previews per model, seeded so two builds
agree byte for byte.

Why: World A's admin-rated look is 1/10 because props read as primitives and no place marks the
hours. A street lamp is the prop that does both: a silhouette you read at 100 m and a light you
read at night. Each model carries one emissive core: an object named `live_light` with a material
named `live_light`, so a live reading in the Suite finds it by name and drives it.

Conventions inherited from the sibling families (world_lab/assets/*): primitives with applied
bevels and baked transforms (the GLB then carries world bounds), one object per part so a reader
can address named parts, the raw GLB under 400 KB, at most 500 triangles per model, pivot at base
centre, ground at z=0, metres.

Run: blender -b --factory-startup --python world_lab/assets/street-lamps/make.py -- <outdir>
(outdir defaults to this script's folder.)
"""

import math
import os
import random
import sys

SEED = 20261217
PREFIX = "street-lamps-"
TRI_BUDGET = 500              # the brief's per-model triangle ceiling
GLB_MAX_BYTES = 400 * 1024    # the brief's raw GLB ceiling
CYCLES_SAMPLES = 16           # the brief's preview sample count
PREVIEW_PX = 512              # the brief's preview size
ANGLE_A = (45.0, 34.0)        # two fixed preview angles (azimuth, elevation in degrees)
ANGLE_B = (215.0, 34.0)

# The palette, in linear RGB floats, exactly as the sibling families define it. live_light is the
# emissive one: warm amber like a sodium lamp, strength 2, so the emissive core reads at night.
PALETTE = {
    "pal_slate": dict(color=(0.16, 0.19, 0.24), metallic=0.0, roughness=0.55),
    "pal_brass": dict(color=(0.78, 0.60, 0.30), metallic=0.8, roughness=0.35),
    "pal_teal": dict(color=(0.10, 0.62, 0.60), metallic=0.0, roughness=0.42),
    "pal_glass": dict(color=(0.62, 0.80, 0.94), metallic=0.0, roughness=0.12, transmission=0.6, ior=1.45),
    "live_light": dict(color=(1.00, 0.80, 0.45), metallic=0.0, roughness=0.4,
                       emission=(1.00, 0.78, 0.40), emission_strength=2.0),
}

# The emissive part of every model: one object, one node name, driven by a live reading.
LIVE_NODE = "live_light"

BEVEL_SEGMENTS = 2


def log(msg):
    print(msg, flush=True)


def outdir_from_argv():
    """The outdir argument after `--`, or this script's folder when none is given."""
    argv = sys.argv
    if "--" in argv:
        rest = argv[argv.index("--") + 1:]
        if rest and rest[0].strip():
            return rest[0]
    return os.path.dirname(os.path.abspath(__file__))


def wipe_scene():
    """Start every model from an empty scene, so a build never inherits the last one's parts."""
    import bpy
    bpy.ops.object.select_all(action="SELECT")
    bpy.ops.object.delete(use_global=False)
    for collection in (bpy.data.meshes, bpy.data.materials, bpy.data.curves,
                       bpy.data.cameras, bpy.data.lights):
        for block in list(collection):
            collection.remove(block)


def set_input(principled, names, value):
    """Set the first input of `names` the running Blender has (4.x renamed several of them)."""
    for name in names:
        if name in principled.inputs:
            principled.inputs[name].default_value = value
            return
    raise KeyError(f"no principled input among {list(names)}")


def make_material(name):
    """One palette material, named exactly as the palette names it (the check reads these)."""
    import bpy
    spec = PALETTE[name]
    mat = bpy.data.materials.new(name)
    if not mat.use_nodes:
        mat.use_nodes = True
    bsdf = mat.node_tree.nodes["Principled BSDF"]
    set_input(bsdf, ("Base Color",), (*spec["color"], 1.0))
    set_input(bsdf, ("Metallic",), spec.get("metallic", 0.0))
    set_input(bsdf, ("Roughness",), spec.get("roughness", 0.5))
    if "transmission" in spec:
        set_input(bsdf, ("Transmission Weight", "Transmission"), spec["transmission"])
    if "ior" in spec:
        set_input(bsdf, ("IOR",), spec["ior"])
    if "emission" in spec:
        set_input(bsdf, ("Emission Color",), (*spec["emission"], 1.0))
        set_input(bsdf, ("Emission Strength",), spec.get("emission_strength", 2.0))
    return mat


def _activate(obj):
    """Make `obj` the one active, selected object, so object ops act on it alone."""
    import bpy
    bpy.ops.object.select_all(action="DESELECT")
    obj.select_set(True)
    bpy.context.view_layer.objects.active = obj


class Family:
    """One model: its materials and its parts (one object per part, in build order)."""

    def __init__(self):
        import bpy  # noqa: F401  (materials need bpy; the family is only built under Blender)
        self.materials = {name: make_material(name) for name in PALETTE}
        self.model_objects = []

    def mat(self, name):
        return self.materials[name]


def _finish(obj, family, material, bevel_width, name, smooth=False):
    """Name the part, give it its material, bevel it if asked, shade it, remember it."""
    import bpy
    obj.name = name
    obj.data.name = name
    obj.data.materials.append(family.mat(material))
    if bevel_width > 0:
        mod = obj.modifiers.new("Bevelled-edge", "BEVEL")
        mod.segments = BEVEL_SEGMENTS
        mod.width = bevel_width
    _activate(obj)
    if smooth:
        bpy.ops.object.shade_smooth()
    else:
        bpy.ops.object.shade_flat()
    family.model_objects.append(obj)
    return obj


def box(family, name, dims, loc, material, bevel=None, rot=None, smooth=False):
    """A cuboid. dims/loc are (x, y, z) in metres; rot is Euler radians applied then baked."""
    import bpy
    bpy.ops.mesh.primitive_cube_add(size=1)
    obj = bpy.context.active_object
    obj.dimensions = dims
    if rot is not None:
        obj.rotation_euler = rot
    bpy.ops.object.transform_apply(location=False, rotation=rot is not None, scale=True)
    obj.location = loc
    width = min(0.03, max(0.006, min(dims) * 0.12)) if bevel is True else (bevel or 0.0)
    return _finish(obj, family, material, width, name, smooth)


def cylinder(family, name, radius, depth, loc, material, vertices=8, bevel=None, rot=None,
             smooth=False, radius2=None):
    """A column or a post. radius2 makes it a tapered column (a frustum: wide at the base)."""
    import bpy
    if radius2 is None:
        bpy.ops.mesh.primitive_cylinder_add(vertices=vertices, radius=radius, depth=depth)
    else:
        bpy.ops.mesh.primitive_cone_add(vertices=vertices, radius1=radius, radius2=radius2,
                                        depth=depth)
    obj = bpy.context.active_object
    if rot is not None:
        obj.rotation_euler = rot
    bpy.ops.object.transform_apply(location=False, rotation=rot is not None, scale=True)
    obj.location = loc
    width = min(0.025, max(0.004, radius * 0.35)) if bevel is True else (bevel or 0.0)
    return _finish(obj, family, material, width, name, smooth)


def ring(family, name, major, minor, loc, material, major_seg=8, minor_seg=3, rot=None):
    """A flat collar torus: the brass ring where an arm meets a column."""
    import bpy
    bpy.ops.mesh.primitive_torus_add(major_segments=major_seg, minor_segments=minor_seg,
                                     major_radius=major, minor_radius=minor)
    obj = bpy.context.active_object
    if rot is not None:
        obj.rotation_euler = rot
    bpy.ops.object.transform_apply(location=False, rotation=rot is not None, scale=True)
    obj.location = loc
    return _finish(obj, family, material, 0.0, name)


def dome(family, name, radius, loc, material, scale_z=1.0, segments=8, rings=6, rot=None):
    """A UV sphere, squashed by scale_z: a glass dome or a lamp globe."""
    import bpy
    bpy.ops.mesh.primitive_uv_sphere_add(segments=segments, ring_count=rings, radius=radius)
    obj = bpy.context.active_object
    obj.scale = (1.0, 1.0, scale_z)
    if rot is not None:
        obj.rotation_euler = rot
    bpy.ops.object.transform_apply(location=False, rotation=rot is not None, scale=True)
    obj.location = loc
    return _finish(obj, family, material, 0.0, name, smooth=True)


def lantern(family, x, z, housing_r, lens_r, height, prefix):
    """The shared head of the three upright models: brass housing, glass lens, emissive core, cap.

    Returns the top of the head. `prefix` names the parts so a reader can tell them apart; the
    emissive core is always named live_light, whatever the model.
    """
    housing_h = height * 1.25
    centre = z + housing_h * 0.5
    cylinder(family, f"{prefix}-housing", housing_r, housing_h, (x, 0.0, centre), "pal_brass",
             smooth=True)
    cylinder(family, f"{prefix}-lens", lens_r, height, (x, 0.0, centre), "pal_glass", smooth=True)
    cylinder(family, LIVE_NODE, lens_r * 0.78, height * 0.6, (x, 0.0, centre), "live_light",
             smooth=True)
    cap_h = height * 0.45
    cap_z = centre + housing_h * 0.5 + cap_h * 0.5
    cylinder(family, f"{prefix}-cap", housing_r * 1.1, cap_h, (x, 0.0, cap_z), "pal_brass",
             radius2=housing_r * 0.5, smooth=True)
    return cap_z + cap_h * 0.5


def build_civic_post(family, rng):
    """A tall post with one bent arm and a lantern: the ordinary street lamp on a lit road."""
    plinth_h, plinth_w = 0.08, 0.34
    col_depth, col_r1, col_r2 = 2.60, 0.105, 0.070
    box(family, "plinth", (plinth_w, plinth_w, plinth_h), (0.0, 0.0, plinth_h * 0.5), "pal_slate",
        bevel=0.02)
    column_top = plinth_h + col_depth
    cylinder(family, "column", col_r1, col_depth, (0.0, 0.0, plinth_h + col_depth * 0.5),
             "pal_slate", radius2=col_r2, smooth=True)
    cylinder(family, "collar", col_r1 * 1.08, 0.07, (0.0, 0.0, column_top + 0.035), "pal_brass",
             smooth=True)

    arm_deg = 38.0
    arm_len = 0.50
    a = math.radians(arm_deg)
    arm_mid = (math.sin(a) * arm_len * 0.5, 0.0, column_top + 0.07 + math.cos(a) * arm_len * 0.5)
    cylinder(family, "arm", 0.034, arm_len, arm_mid, "pal_brass",
             rot=(0.0, math.radians(-arm_deg), 0.0), smooth=True)
    end_x = math.sin(a) * arm_len
    end_z = column_top + 0.07 + math.cos(a) * arm_len
    drop_h = 0.22
    cylinder(family, "drop", 0.030, drop_h, (end_x, 0.0, end_z - drop_h * 0.5), "pal_brass",
             smooth=True)
    head_top = lantern(family, end_x, end_z - drop_h, 0.090, 0.080, 0.14, "head")

    ring(family, "arm-ring", arm_len * 0.30, 0.016, arm_mid, "pal_brass",
         rot=(0.0, math.radians(rng.choice((0.0, 11.0, 22.0))), 0.0))
    finial_h = 0.07
    cylinder(family, "finial", 0.014, finial_h,
             (end_x, 0.0, head_top + finial_h * 0.5), "pal_brass", smooth=True)


def build_twin_arm(family, rng):
    """A mast whose twin arms meet at one crossbar and one head: a junction lamp, seen from afar."""
    plinth_h, plinth_w = 0.09, 0.38
    col_depth, col_r1, col_r2 = 2.50, 0.120, 0.075
    box(family, "plinth", (plinth_w, plinth_w, plinth_h), (0.0, 0.0, plinth_h * 0.5), "pal_slate",
        bevel=0.022)
    column_top = plinth_h + col_depth
    cylinder(family, "column", col_r1, col_depth, (0.0, 0.0, plinth_h + col_depth * 0.5),
             "pal_slate", radius2=col_r2, smooth=True)
    cylinder(family, "collar", col_r1 * 1.08, 0.08, (0.0, 0.0, column_top + 0.04), "pal_brass",
             smooth=True)

    arm_deg, arm_len = 28.0, 0.44
    a = math.radians(arm_deg)
    reach = math.sin(a) * arm_len          # how far out from the mast each arm swings
    rise = math.cos(a) * arm_len            # how far up
    for side, rot_y in ((-1.0, arm_deg), (1.0, -arm_deg)):
        mid = (side * reach * 0.5, 0.0, column_top + 0.08 + rise * 0.5)
        cylinder(family, f"arm-{'l' if side < 0 else 'r'}", 0.032, arm_len, mid, "pal_brass",
                 rot=(0.0, math.radians(rot_y), 0.0), smooth=True)
    cross_z = column_top + 0.08 + rise
    cylinder(family, "crossbar", 0.022, reach * 2.0, (0.0, 0.0, cross_z), "pal_brass",
             rot=(0.0, math.radians(90.0), 0.0), smooth=True)
    drop_h = 0.18
    cylinder(family, "drop", 0.026, drop_h, (0.0, 0.0, cross_z - drop_h * 0.5), "pal_brass",
             smooth=True)
    head_top = lantern(family, 0.0, cross_z - drop_h, 0.095, 0.085, 0.15, "head")
    ring(family, "collar-ring", col_r1 * 1.1, 0.017, (0.0, 0.0, column_top + 0.12), "pal_brass",
         rot=(0.0, math.radians(rng.choice((0.0, 14.0, 28.0))), 0.0))
    finial_h = 0.06
    cylinder(family, "finial", 0.013, finial_h, (0.0, 0.0, head_top + finial_h * 0.5), "pal_brass",
             smooth=True)


def build_bollard(family, rng):
    """A low walkway light: a heavy tapered base, an emissive band and a glass dome."""
    base_r1, base_r2, base_h = 0.240, 0.180, 0.14
    cylinder(family, "base", base_r1, base_h, (0.0, 0.0, base_h * 0.5), "pal_slate",
             radius2=base_r2, bevel=0.03)
    body_h = 0.62
    body_bottom = base_h
    cylinder(family, "body", base_r2 * 0.75, body_h,
             (0.0, 0.0, body_bottom + body_h * 0.5), "pal_slate", smooth=True)
    band_h = 0.20
    band_z = body_bottom + body_h - band_h * 0.5
    cylinder(family, LIVE_NODE, base_r2 * 0.64, band_h, (0.0, 0.0, band_z), "live_light",
             smooth=True)
    ring(family, "band-collar", base_r2 * 0.78, 0.018, (0.0, 0.0, band_z + band_h * 0.5),
         "pal_brass", rot=(0.0, math.radians(rng.choice((0.0, 18.0, 36.0))), 0.0))
    dome_r = base_r2 * 0.82
    dome_z = body_bottom + body_h
    dome(family, "dome", dome_r, (0.0, 0.0, dome_z + dome_r * 0.18), "pal_glass", scale_z=0.55)
    cap_h = 0.05
    cylinder(family, "cap", dome_r * 0.7, cap_h,
             (0.0, 0.0, dome_z + dome_r * 1.05 + cap_h * 0.5), "pal_brass", radius2=dome_r * 0.3,
             smooth=True)


def build_flood_arm(family, rng):
    """A flood head on a bracket and a strut: the lamp that lights a yard, not a road."""
    plinth_h, plinth_w = 0.08, 0.34
    col_depth, col_r1, col_r2 = 2.40, 0.100, 0.065
    box(family, "plinth", (plinth_w, plinth_w, plinth_h), (0.0, 0.0, plinth_h * 0.5), "pal_slate",
        bevel=0.02)
    column_top = plinth_h + col_depth
    cylinder(family, "column", col_r1, col_depth, (0.0, 0.0, plinth_h + col_depth * 0.5),
             "pal_slate", radius2=col_r2, smooth=True)

    arm_len, arm_z = 0.55, column_top + 0.02
    cylinder(family, "arm", 0.030, arm_len, (arm_len * 0.5, 0.0, arm_z), "pal_brass",
             rot=(0.0, math.radians(90.0), 0.0), smooth=True)
    strut_len = 0.36
    s = math.radians(52.0)
    strut_mid = (math.cos(s) * strut_len * 0.5, 0.0, arm_z - math.sin(s) * strut_len * 0.5)
    cylinder(family, "strut", 0.022, strut_len, strut_mid, "pal_brass",
             rot=(0.0, math.radians(52.0), 0.0), smooth=True)

    head_x, head_z = arm_len + 0.12, arm_z - 0.16
    housing_w, housing_h, housing_d = 0.34, 0.20, 0.30
    box(family, "housing", (housing_w, housing_d, housing_h), (head_x, 0.0, head_z), "pal_slate",
        bevel=0.02)
    lens_w, lens_h, lens_d = 0.28, 0.04, 0.22
    box(family, LIVE_NODE, (lens_w, lens_d, lens_h),
        (head_x, 0.0, head_z - housing_h * 0.5 - lens_h * 0.5), "live_light")
    box(family, "visor", (housing_w + 0.04, housing_d + 0.02, 0.035),
        (head_x, 0.0, head_z + housing_h * 0.5 + 0.018), "pal_brass", bevel=0.006)
    ring(family, "collar-ring", col_r1 * 1.1, 0.017, (0.0, 0.0, column_top - 0.10), "pal_brass",
         rot=(0.0, math.radians(rng.choice((0.0, 20.0, 40.0))), 0.0))


BUILDERS = {
    "civic-post": build_civic_post,
    "twin-arm": build_twin_arm,
    "bollard": build_bollard,
    "flood-arm": build_flood_arm,
}


def recentre(family):
    """Move the model so the pivot sits at the base centre and the ground is z=0, then bake it.

    Baking (transform_apply) is what puts the world bounds into the accessors, so a reader that
    only reads the JSON chunk — check.test.mjs, the Suite — sees the real bounds with no node walk.
    """
    import bpy
    from mathutils import Vector
    mins, maxs = Vector((1e30, 1e30, 1e30)), Vector((-1e30, -1e30, -1e30))
    for obj in family.model_objects:
        for corner in obj.bound_box:
            world = obj.matrix_world @ Vector(corner)
            for i in range(3):
                mins[i] = min(mins[i], world[i])
                maxs[i] = max(maxs[i], world[i])
    shift = (-0.5 * (mins.x + maxs.x), -0.5 * (mins.y + maxs.y), -mins.z)
    for obj in family.model_objects:
        obj.location = obj.location + Vector(shift)
    for obj in family.model_objects:
        _activate(obj)
        bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)
    return (mins + Vector(shift), maxs + Vector(shift))


def triangles_of(family):
    """The model's triangle count, evaluated with its bevel modifiers, from Blender itself."""
    import bpy
    tris = 0
    depsgraph = bpy.context.evaluated_depsgraph_get()
    for obj in family.model_objects:
        evaluated = obj.evaluated_get(depsgraph)
        mesh = evaluated.to_mesh()
        mesh.calc_loop_triangles()
        tris += len(mesh.loop_triangles)
        evaluated.to_mesh_clear()
    return tris


def export_glb(family, path):
    """Export the model's parts (never the preview ground or camera) as one GLB, transforms applied."""
    import bpy
    import addon_utils
    if not hasattr(bpy.ops, "export_scene") or not hasattr(bpy.ops.export_scene, "gltf"):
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
    """A warm sun and a cool sky fill, so the previews mark the hour instead of flattening to grey."""
    import bpy
    world = bpy.data.worlds.new("preview-world")
    world.use_nodes = True
    bg = world.node_tree.nodes["Background"]
    bg.inputs[0].default_value = (0.32, 0.48, 0.80, 1.0)   # cool sky
    bg.inputs[1].default_value = 0.85
    scene.world = world
    data = bpy.data.lights.new("Sun", "SUN")
    data.energy = 3.2
    data.color = (1.0, 0.72, 0.45)                        # warm sun
    data.angle = 0.05
    sun = bpy.data.objects.new("preview-sun", data)
    scene.collection.objects.link(sun)
    sun.rotation_euler = (math.radians(38.0), 0.0, math.radians(35.0))


def add_preview_ground(scene):
    """A dark matte ground plane below z=0 that catches the shadow; never exported."""
    import bpy
    bpy.ops.mesh.primitive_plane_add(size=48, location=(0, 0, -0.004))
    plane = bpy.context.active_object
    plane.name = "preview-ground"
    mat = bpy.data.materials.new("preview-ground")
    if not mat.use_nodes:
        mat.use_nodes = True
    bsdf = mat.node_tree.nodes["Principled BSDF"]
    set_input(bsdf, ("Base Color",), (0.09, 0.10, 0.12, 1.0))
    set_input(bsdf, ("Roughness",), 0.92)
    plane.data.materials.append(mat)


def make_camera(scene):
    """The preview camera: a 45 mm lens on a 40 mm vertical sensor, like the sibling families."""
    import bpy
    data = bpy.data.cameras.new("preview-camera")
    data.lens = 45
    data.sensor_fit = "VERTICAL"
    data.sensor_height = 40.0
    cam = bpy.data.objects.new("preview-camera", data)
    scene.collection.objects.link(cam)
    scene.camera = cam
    return cam


def render_preview(scene, camera, path, az_deg, el_deg, bounds):
    """One preview from a fixed azimuth/elevation, framed on the model's bounds."""
    import bpy
    from mathutils import Vector
    centre = (bounds[0] + bounds[1]) * 0.5
    diag = (bounds[1] - bounds[0]).length
    vfov = 2 * math.atan(camera.data.sensor_height / (2 * camera.data.lens))
    dist = (0.60 * diag) / math.tan(vfov * 0.5)
    az, el = math.radians(az_deg), math.radians(el_deg)
    offset = Vector((math.cos(el) * math.sin(az), -math.cos(el) * math.cos(az),
                     math.sin(el))) * dist
    camera.location = centre + offset
    direction = (centre - camera.location).to_track_quat("-Z", "Y")
    camera.rotation_euler = direction.to_euler()
    scene.render.filepath = path
    bpy.ops.render.render(write_still=True)


def setup_render(scene):
    """Cycles on the CPU, the brief's 16 samples, 512 px, fixed seed: the same build, the same image."""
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


def build_one(name, outdir, seed):
    """Build, export, budget-check and preview one model. Returns the printed line's numbers."""
    import bpy
    wipe_scene()
    rng = random.Random(seed)
    family = Family()
    BUILDERS[name](family, rng)
    mins, maxs = recentre(family)
    tris = triangles_of(family)
    if tris > TRI_BUDGET:
        raise RuntimeError(f"{name}: {tris} triangles over the {TRI_BUDGET} budget")
    models_dir = os.path.join(outdir, "models")
    previews_dir = os.path.join(outdir, "previews")
    os.makedirs(models_dir, exist_ok=True)
    os.makedirs(previews_dir, exist_ok=True)
    glb_path = os.path.join(models_dir, f"{PREFIX}{name}.glb")
    export_glb(family, glb_path)
    nbytes = os.path.getsize(glb_path)
    if nbytes > GLB_MAX_BYTES:
        raise RuntimeError(f"{name}: raw GLB {nbytes} B over the {GLB_MAX_BYTES} B ceiling")

    scene = bpy.context.scene
    setup_render(scene)
    setup_lighting(scene)
    camera = make_camera(scene)
    add_preview_ground(scene)          # added after the export so it is never part of the GLB
    for (az, el) in (ANGLE_A, ANGLE_B):
        tag = f"az{int(round(az))}el{int(round(el))}"
        render_preview(scene, camera, os.path.join(previews_dir, f"{PREFIX}{name}-{tag}.png"),
                       az, el, (mins, maxs))
    return tris, mins, maxs, nbytes


def main():
    """Build every variant of the family, seeded, and print one line per model."""
    outdir = outdir_from_argv()
    rng = random.Random(SEED)
    seeds = {name: rng.randrange(1 << 30) for name in BUILDERS}
    lines = []
    for name in BUILDERS:
        tris, mins, maxs, nbytes = build_one(name, outdir, seeds[name])
        lines.append(
            f"model {PREFIX}{name} tris={tris} "
            f"min=({mins.x:.3f},{mins.y:.3f},{mins.z:.3f}) "
            f"max=({maxs.x:.3f},{maxs.y:.3f},{maxs.z:.3f}) bytes={nbytes}"
        )
    for line in lines:
        log(line)
    log(f"built {len(lines)} model(s) in {outdir}")


if __name__ == "__main__":
    main()