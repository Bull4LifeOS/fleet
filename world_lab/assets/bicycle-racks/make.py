"""W-world-w4-13 bicycle racks & carts: build the family's 5 Blender models, seeded, headless.

What: one seeded bpy script that builds five variants of World A's bicycle
furniture - three racks (hoop-rack, grid-rack, wall-rack) and two carts
(hand-cart, platform-cart). Each variant carries a live_cart element: an
emissive panel/tag whose colour and strength a live reading drives (rack
occupancy, cart status), so the places read as furnished with working street
furniture instead of primitives. For each model it writes
<outdir>/models/bicycle-racks-<name>.glb (export_apply, +Y up), renders two
512 px Cycles previews from two fixed angles into <outdir>/previews/, and
prints one line per model with its triangles and bounds.

Why: the world's 3D library is built, not bought; this script is the
reproducible source of the family (SEED fixed, same bytes every run), so the
Suite's asset bank can drop the GLBs in with no port work and the row's
check.test.mjs can gate them.

Run: blender -b --factory-startup --python world_lab/assets/bicycle-racks/make.py -- <outdir>
(outdir defaults to this script's folder; models/ and previews/ are written
under it). Every model is metrically scaled (metres), sits on the ground at
z=0 and is pivoted at its base centre.
"""
import math
import os
import random
import sys

from mathutils import Vector

SEED = 20261217  # the family's seed: same input, same bytes, every run
PREFIX = "bicycle-racks-"
TRI_BUDGET = 300  # the brief's per-model triangle budget
GLB_MAX_BYTES = 400 * 1024  # the brief's raw GLB size ceiling

# Two fixed preview angles, shared by the whole family.
ANGLE_A = (45.0, 34.0)   # azimuth deg, elevation deg
ANGLE_B = (215.0, 34.0)
PREVIEW_PX = 512
CYCLES_SAMPLES = 16

# World A palette, this family's slice: the only material names a model may use.
PALETTE = {
    "pal_slate": dict(base=(0.16, 0.19, 0.24), metallic=0.0, roughness=0.55),
    "pal_brass": dict(base=(0.78, 0.60, 0.30), metallic=0.8, roughness=0.35),
    "pal_teal": dict(base=(0.10, 0.62, 0.60), metallic=0.0, roughness=0.42),
    # live_cart: the live reading's face. Emissive so a live reading drives
    # both its colour and its strength in the Suite.
    "live_cart": dict(base=(0.05, 0.14, 0.13), metallic=0.0, roughness=0.5,
                      emission=(0.10, 0.95, 0.85), emission_strength=3.0),
}


def log(msg):
    print(msg, flush=True)


def outdir_from_argv():
    """Read the output directory from `blender ... -- make.py -- <outdir>`.

    Blender passes everything after `--` to the script in sys.argv; the first
    token is the outdir. With none given the script's own folder is used, so a
    bare run still builds in place next to models/ and previews/.
    """
    argv = sys.argv
    if "--" in argv:
        rest = argv[argv.index("--") + 1:]
        if rest and rest[0].strip():
            return os.path.abspath(rest[0])
    return os.path.dirname(os.path.abspath(__file__))


def wipe_scene():
    """Empty the scene of objects and datablocks.

    Why: each model is built in a clean scene so nothing from the previous
    variant leaks into the export, and the per-model build is repeatable.
    """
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
    """Set the first Principled BSDF input present among `names`.

    Why: Blender renames these inputs between versions (Transmission Weight
    vs Transmission, Emission Color vs Emission); trying the candidates keeps
    the script portable across Blender builds.
    """
    for name in names:
        if name in principled.inputs:
            principled.inputs[name].default_value = value
            return
    raise KeyError(f"no Principled input among {names}")


def make_material(name):
    """Create one palette material on the default Principled BSDF node tree.

    Why: the palette is a small closed set of named materials so the Suite can
    style or drive every family by material name, and the row's check can gate
    the names a model uses.
    """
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
    """The materials of the family plus the objects of the model being built."""

    def __init__(self):
        import bpy
        self.materials = {name: make_material(name) for name in PALETTE}
        self.model_objects = []

    def mat(self, name):
        return self.materials[name]


def _finish(obj, family, material, bevel_width, name):
    """Name, material, optionally bevel and flat-shade the object.

    Why: a 2-segment bevel catches a highlight on every hard edge so boxes and
    tubes read as machined furniture; flat shading keeps the triangle count
    low and the hard-surface look the world's palette wants.
    """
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
    # flat-shaded faces: Hard-surface look, no smooth gradients on primitives
    bpy.context.view_layer.objects.active = obj
    obj.select_set(True)
    bpy.ops.object.shade_flat()
    obj.select_set(False)
    family.model_objects.append(obj)
    return obj


def box(family, name, dims, loc, material, bevel=None, rot=None):
    """Add an axis-aligned box, optionally bevelled and/or rotated first.

    Why: every plate, wall and panel of the family is a box with an applied
    scale (so the exported mesh carries its real size, not a node transform).
    """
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
    """Add an n-sided cylinder (a tube or a wheel), optionally bevelled/rotated.

    Why: tubes as 6-sided prisms read as bent steel street furniture at a
    fraction of the triangles a smooth cylinder costs - the family budget is
    300 triangles per model.
    """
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


def tube(family, name, radius, length, loc, material, axis="z", vertices=6):
    """Add a tube lying along a chosen axis.

    Why: bars, axles and rails are all the same primitive at different
    orientations; naming the axis keeps the builders readable.
    """
    rot = {"z": None,
           "x": (0.0, math.radians(90.0), 0.0),
           "y": (math.radians(90.0), 0.0, 0.0)}[axis]
    return cylinder(family, name, radius, length, loc, material,
                    vertices=vertices, bevel=False, rot=rot)


# ---------------------------------------------------------------------------
# model builders
# ---------------------------------------------------------------------------

def build_hoop_rack(family, rng):
    """Hoop rack: the classic inverted-U staple with two bike positions.

    Triangle ledger: 108 (bevelled base plate) + 2x20 (legs) + 2x12 (collars)
    + 12 (rail) + 12 (cap) + 12 (live tag) = 208 of the 300 budget.
    """
    spread = rng.choice((1.00, 1.14))  # the seed fixes which width this run builds
    box(family, "base-plate", (spread + 0.10, 0.36, 0.07), (0.0, 0.0, 0.035),
        "pal_slate", bevel=True)
    for i, x in enumerate((-0.5 * spread, 0.5 * spread)):
        cylinder(family, f"leg-{i}", 0.04, 0.72, (x, 0.0, 0.395), "pal_brass",
                 vertices=6, bevel=False)
        box(family, f"collar-{i}", (0.13, 0.13, 0.11), (x, 0.0, 0.66),
            "pal_brass", bevel=False)
    box(family, "top-rail", (spread + 0.06, 0.09, 0.09), (0.0, 0.0, 0.75),
        "pal_slate", bevel=False)
    box(family, "rail-cap", (0.86, 0.05, 0.05), (0.0, 0.0, 0.82), "pal_teal",
        bevel=False)
    box(family, "live_cart-tag", (0.30, 0.035, 0.20), (0.0, 0.20, 0.58),
        "live_cart", bevel=False)


def build_grid_rack(family, rng):
    """Grid rack: a double rail with vertical wheel slots between two end posts.

    Triangle ledger: 2x12 (feet) + 2x20 (posts) + 3x20 (rails) + 108 (crown
    beam) + 12..16 (slots) + 12 (live panel) = 272..292 of the 300 budget.
    """
    span = rng.choice((2.40, 2.70))
    slots = rng.choice((3, 4))
    for i, x in enumerate((-0.5 * span, 0.5 * span)):
        box(family, f"foot-{i}", (0.40, 0.40, 0.08), (x, 0.0, 0.04),
            "pal_brass", bevel=False)
        cylinder(family, f"post-{i}", 0.045, 0.90, (x, 0.0, 0.53),
                 "pal_slate", vertices=6, bevel=False)
    for i, z in enumerate((0.42, 0.70, 0.98)):
        tube(family, f"rail-{i}", 0.030, span - 0.20, (0.0, 0.0, z),
             "pal_brass", axis="x")
    for i in range(slots):
        x = (i - (slots - 1) / 2.0) * (span / slots)
        box(family, f"slot-{i}", (0.05, 0.34, 0.72), (x, 0.0, 0.55),
            "pal_teal", bevel=False)
    box(family, "crown-beam", (span - 0.20, 0.09, 0.09), (0.0, 0.0, 0.99),
        "pal_slate", bevel=True)
    box(family, "live_cart-panel", (0.50, 0.03, 0.20), (0.0, 0.18, 0.70),
        "live_cart", bevel=False)


def build_wall_rack(family, rng):
    """Wall rack: a wall plate with horizontal bars a bike leans on.

    Triangle ledger: 108 (wall plate) + 2x20 (standoffs) + 4..5x20 (bars)
    + 12 (cap) + 12 (live plate) = 252..272 of the 300 budget.
    """
    bars = rng.choice((4, 5))
    box(family, "wall-plate", (1.60, 0.12, 0.90), (0.0, 0.0, 0.45),
        "pal_slate", bevel=True)
    for i, z in enumerate((0.12, 0.78)):
        tube(family, f"standoff-{i}", 0.035, 0.20, (0.0, 0.14, z),
             "pal_brass", axis="y")
    for i in range(bars):
        z = 0.16 + i * (0.80 / (bars - 1))
        tube(family, f"bar-{i}", 0.024, 1.30, (0.0, 0.20, z), "pal_brass",
             axis="x")
    box(family, "bar-cap", (1.34, 0.05, 0.05), (0.0, 0.20, 0.92), "pal_teal",
        bevel=False)
    box(family, "live_cart-plate", (0.44, 0.03, 0.24), (0.0, 0.22, 0.20),
        "live_cart", bevel=False)


def build_hand_cart(family, rng):
    """Hand cart: a two-wheeled service cart with a tub and a push handle.

    Triangle ledger: 12 (chassis) + 12 (floor) + 3x12 (tub walls) + 108
    (bevelled rim) + 2x20 (wheels) + 20 (axle) + 2x12 (handle posts) + 20
    (grip) + 12 (live panel) = 284 of the 300 budget.
    """
    len_y = rng.choice((0.48, 0.54))
    box(family, "chassis", (0.74, len_y, 0.07), (0.0, 0.0, 0.18),
        "pal_brass", bevel=False)
    box(family, "tub-floor", (0.68, len_y - 0.06, 0.06), (0.0, 0.0, 0.40),
        "pal_slate", bevel=False)
    box(family, "tub-front", (0.68, 0.04, 0.30), (0.0, 0.5 * (len_y - 0.06), 0.56),
        "pal_slate", bevel=False)
    for i, x in enumerate((-0.32, 0.32)):
        box(family, f"tub-side-{i}", (0.04, len_y - 0.06, 0.30), (x, 0.0, 0.56),
            "pal_slate", bevel=False)
    box(family, "tub-rim", (0.74, len_y, 0.04), (0.0, 0.0, 0.72), "pal_teal",
        bevel=True)
    for i, x in enumerate((-0.42, 0.42)):
        cylinder(family, f"wheel-{i}", 0.16, 0.05, (x, 0.0, 0.18), "pal_slate",
                 vertices=6, bevel=False,
                 rot=(math.radians(90.0), 0.0, 0.0))
    tube(family, "axle", 0.035, 0.72, (0.0, 0.0, 0.18), "pal_brass", axis="y")
    box(family, "handle-post-a", (0.05, 0.05, 0.46), (-0.14, -0.5 * len_y - 0.02, 0.46),
        "pal_brass", bevel=False)
    box(family, "handle-post-b", (0.05, 0.05, 0.46), (0.14, -0.5 * len_y - 0.02, 0.46),
        "pal_brass", bevel=False)
    tube(family, "handle-grip", 0.030, 0.34, (0.0, -0.5 * len_y - 0.02, 0.68),
         "pal_teal", axis="x")
    box(family, "live_cart-panel", (0.28, 0.03, 0.20), (0.0, 0.5 * len_y - 0.02, 0.54),
        "live_cart", bevel=False)


def build_platform_cart(family, rng):
    """Platform cart: a four-wheeled flat-deck cart with a push handle.

    Triangle ledger: 108 (bevelled deck) + 12 (deck lip) + 4x20 (wheels)
    + 2x20 (axles) + 2x12 (handle posts) + 12 (handle bar) + 12 (live
    display) = 288 of the 300 budget.
    """
    deck = rng.choice((0.94, 1.08))
    box(family, "deck", (deck, 0.62, 0.07), (0.0, 0.0, 0.56), "pal_slate",
        bevel=True)
    box(family, "deck-lip", (deck - 0.08, 0.55, 0.03), (0.0, 0.30, 0.58),
        "pal_teal", bevel=False)
    for i, (x, y) in enumerate(((-0.40, -0.24), (-0.40, 0.24),
                                (0.40, -0.24), (0.40, 0.24))):
        cylinder(family, f"wheel-{i}", 0.13, 0.05, (x, y, 0.13), "pal_slate",
                 vertices=6, bevel=False,
                 rot=(math.radians(90.0), 0.0, 0.0))
    tube(family, "axle-front", 0.030, 0.44, (0.0, -0.24, 0.13), "pal_brass",
         axis="y")
    tube(family, "axle-back", 0.030, 0.44, (0.0, 0.24, 0.13), "pal_brass",
         axis="y")
    for i, x in enumerate((-0.18, 0.18)):
        box(family, f"post-{i}", (0.05, 0.05, 0.60), (x, -0.31, 0.44),
            "pal_brass", bevel=False)
    box(family, "handle-bar", (0.44, 0.05, 0.05), (0.0, -0.31, 0.74),
        "pal_teal", bevel=False)
    box(family, "live_cart-display", (0.34, 0.03, 0.22), (0.0, 0.34, 0.56),
        "live_cart", bevel=False)


BUILDERS = {
    "hoop-rack": build_hoop_rack,
    "grid-rack": build_grid_rack,
    "wall-rack": build_wall_rack,
    "hand-cart": build_hand_cart,
    "platform-cart": build_platform_cart,
}


def recentre(family):
    """Centre the model on X/Y, drop its lowest point to z=0, bake transforms.

    Why: the asset bank drops these models straight into a place, so every one
    must stand on the ground plane and pivot at its base centre. Baking the
    transforms makes the GLB's accessors carry world bounds (ground at 0)
    instead of per-object local boxes, so the row's check.test.mjs reads bounds
    from the accessor min/max with no node transforms to walk.
    """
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
    bpy.ops.object.select_all(action="DESELECT")
    for obj in family.model_objects:
        obj.select_set(True)
        bpy.context.view_layer.objects.active = obj
        bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)
        obj.select_set(False)
    return mins + shift, maxs + shift


def triangles_of(family):
    """Count the evaluated mesh triangles of every object in the family."""
    total = 0
    for obj in family.model_objects:
        mesh = obj.to_mesh()
        mesh.calc_loop_triangles()
        total += len(mesh.loop_triangles)
        obj.to_mesh_clear()
    return total


def export_glb(family, path):
    """Export the family's objects as a GLB with modifiers and transforms applied.

    Why: export_apply=True keeps the modifiers that were never applied in the
    final file, +Y up matches glTF, and everything but the model (cameras,
    lights, animations) is dropped so the file is exactly the asset.
    """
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
    """Warm key sun over a cool sky fill, mirrored from the other families.

    Why: the family's previews must read the same as every other World A
    family's previews, so the Suite's asset browser shows one lighting rig.
    """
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
    """Add the dark ground disc the previews sit on.

    Why: a model on nothing reads as a floating primitive; a matte ground
    plane gives the preview depth and a horizon for the sun/sky to catch.
    """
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
    """Point the camera at the model's bounds from one fixed angle and render.

    Why: framing the model by its own diagonal keeps every variant at the same
    apparent size in the previews, so two fixed angles show the same family
    layout the asset browser expects.
    """
    import bpy
    from mathutils import Vector
    minv, maxv = bounds
    # The model is base-centred, so its own centre is the framing target.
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
    """Cycles on the CPU, 16 samples, no denoise, 512 px square.

    Why: 16 Cycles samples on the CPU is the cheapest honest preview that still
    shows the bevels and the emissive live_cart face; every family in the wave
    uses the same settings so previews are comparable.
    """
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
    """Add the preview camera (45 mm lens, vertical sensor fit)."""
    import bpy
    data = bpy.data.cameras.new("preview-camera")
    data.lens = 45
    data.sensor_fit = "VERTICAL"
    data.sensor_height = 40.0
    cam = bpy.data.objects.new("preview-camera", data)
    scene.collection.objects.link(cam)
    return cam


def build_one(name, outdir, seed):
    """Build, export, preview and gate one variant of the family.

    Why: a single driver per model keeps the triangle budget and the GLB size
    ceiling checked at build time, so a model that would break the row's check
    never reaches disk.
    """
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
    """Build every variant of the family and print one line per model."""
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