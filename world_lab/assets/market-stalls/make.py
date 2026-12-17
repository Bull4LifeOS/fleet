"""W-world-w4-09 market-stalls: build the family's 4 Blender models, seeded, headless.

What: one seeded bpy script that builds fruit-stall, flower-stall, news-kiosk and
snack-kiosk - the market stalls and kiosks of World A's places. Each model carries
a live_stall reading: one flat emissive board (material live_stall, strength 2)
whose object is named live_stall, so a live reading (a stall's queue, a day's
take) can drive its emission in the Suite. For each model this writes
<outdir>/models/market-stalls-<name>.glb (export_apply, +Y up), renders two 512 px
Cycles previews from two fixed angles into <outdir>/previews/, and prints one line
per model with its triangles and bounds. Palette: pal_slate, pal_brass, pal_teal,
pal_glass, live_stall.

Why: the world's 3D library is built, not bought; this script is the reproducible
source of the family (SEED fixed, no randomness across runs), so the Suite's asset
bank can drop the GLBs in with no port work and the row's check.test.mjs can gate
them. Market traffic reads on a place only when its stalls are real objects with a
lit board a live reading can move.

Run: blender -b --factory-startup --python make.py -- <outdir>   (outdir defaults to
this script's folder; models/ and previews/ are written under it).
"""
import math
import os
import random
import sys

from mathutils import Vector

SEED = 20261217  # the family's seed: same input, same bytes, every run
PREFIX = "market-stalls-"
TRI_BUDGET = 700  # the brief's per-model triangle budget
GLB_MAX_BYTES = 400 * 1024  # the brief's raw GLB size ceiling

# Two fixed preview angles, shared by the whole family: A is the 3/4 hero view,
# B the opposite 3/4. Filenames encode the angle so the framing language is explicit.
ANGLE_A = (45.0, 34.0)   # azimuth deg, elevation deg
ANGLE_B = (215.0, 34.0)
PREVIEW_PX = 512
CYCLES_SAMPLES = 16

# The palette, exactly the names and values the brief fixes.
PALETTE = {
    "pal_slate": dict(base=(0.16, 0.19, 0.24), metallic=0.0, roughness=0.55),
    "pal_brass": dict(base=(0.78, 0.60, 0.30), metallic=0.8, roughness=0.35),
    "pal_teal": dict(base=(0.10, 0.62, 0.60), metallic=0.0, roughness=0.42),
    "pal_glass": dict(base=(0.62, 0.80, 0.94), metallic=0.0, roughness=0.12,
                      transmission=0.6, ior=1.45),
    "live_stall": dict(base=(0.05, 0.14, 0.13), metallic=0.0, roughness=0.5,
                       emission=(0.25, 0.95, 0.85), emission_strength=2.0),
}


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


def wipe_scene():
    """Empty objects, meshes and materials so each model starts from the same state
    (material names must export exactly as the palette, not as pal_slate.001)."""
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
    """The materials of the palette plus the objects of the model being built."""

    def __init__(self):
        import bpy
        self.materials = {name: make_material(name) for name in PALETTE}
        self.model_objects = []

    def mat(self, name):
        return self.materials[name]


def _finish(obj, family, material, bevel_width, name, segments=2):
    """Name the object, paint it, bevel and flat-shade it, keep it for export.

    Naming is part of the contract: the object named live_stall is the face a
    live reading drives, and its name exports as the GLB node name. Bevel
    segments are a budget lever, not a look: 2 on a model's hero slabs, 1 on the
    small parts, 0 on trim and fittings (a 1-segment cube is 44 triangles where
    a 2-segment cube is 108, and the 700-triangle budget is the row's contract).
    """
    import bpy
    obj.name = name
    obj.data.materials.append(family.mat(material))
    if bevel_width and bevel_width > 0.0:
        mod = obj.modifiers.new("Bevelled-edge", "BEVEL")
        mod.segments = max(1, int(segments))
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


def _bevel_width(bevel, dims=None, radius=None):
    if bevel is True:
        base = min(dims) if dims is not None else radius
        return min(0.045, max(0.006, base * 0.16))
    if isinstance(bevel, (int, float)) and bevel:
        return float(bevel)
    return 0.0


def box(family, name, dims, loc, material, bevel=None, rot=None, segments=2):
    import bpy
    bpy.ops.mesh.primitive_cube_add(size=1.0)
    obj = bpy.context.active_object
    obj.dimensions = dims
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    if rot is not None:
        obj.rotation_euler = rot
        bpy.ops.object.transform_apply(location=False, rotation=True, scale=False)
    obj.location = loc
    return _finish(obj, family, material, _bevel_width(bevel, dims=dims), name,
                   segments=segments)


def cylinder(family, name, radius, depth, loc, material, vertices=8, bevel=None, rot=None,
             segments=2):
    import bpy
    bpy.ops.mesh.primitive_cylinder_add(vertices=vertices, radius=radius, depth=depth,
                                        end_fill_type="NGON")
    obj = bpy.context.active_object
    if rot is not None:
        obj.rotation_euler = rot
        bpy.ops.object.transform_apply(location=False, rotation=True, scale=False)
    obj.location = loc
    return _finish(obj, family, material, _bevel_width(bevel, radius=radius), name,
                   segments=segments)


def cone(family, name, r1, r2, depth, loc, material, vertices=8, bevel=None, rot=None,
         segments=2):
    """A low-poly cone/frustum: awning caps and tiered stall trays."""
    import bpy
    bpy.ops.mesh.primitive_cone_add(vertices=vertices, radius1=r1, radius2=r2,
                                    depth=depth, end_fill_type="NGON")
    obj = bpy.context.active_object
    if rot is not None:
        obj.rotation_euler = rot
        bpy.ops.object.transform_apply(location=False, rotation=True, scale=False)
    obj.location = loc
    return _finish(obj, family, material, _bevel_width(bevel, radius=max(r1, r2)), name,
                   segments=segments)


# ---------------------------------------------------------------------------
# shared stall vocabulary
# ---------------------------------------------------------------------------

def legs(family, tag, half_w, half_d, height, top_z, material="pal_slate",
         section=0.09):
    """Four legs of a stall counter at the corners of its footprint."""
    for sx in (-1.0, 1.0):
        for sy in (-1.0, 1.0):
            box(family, f"{tag}-leg", (section, section, height),
                (sx * (half_w - section), sy * (half_d - section), top_z - 0.5 * height),
                material, bevel=False)


def awning(family, half_w, half_d, top_z, slope=0.22, material="pal_teal"):
    """A market awning: one slab tilted up towards the back, brass valance, two props.

    The tilt is about the X axis by atan(slope / depth) so the front edge lands on
    top_z and the back edge rises by `slope` - a shed that reads as sun-shade.
    """
    tilt = math.atan(slope / half_d)
    centre_z = top_z + 0.5 * slope - 0.025
    box(family, "awning-slab", (2.0 * half_w + 0.06, 2.0 * half_d + 0.06, 0.05),
        (0.0, -0.5 * slope, centre_z), material, bevel=True, segments=1,
        rot=(tilt, 0.0, 0.0))
    box(family, "awning-valance", (2.0 * half_w + 0.06, 0.05, 0.16),
        (0.0, half_d + 0.02, top_z + 0.5 * slope - 0.02), "pal_brass", bevel=False)
    for sx in (-1.0, 1.0):
        box(family, "awning-prop", (0.05, 0.05, 0.34),
            (sx * half_w, half_d, top_z + slope - 0.13), "pal_brass", bevel=False)


def live_board(family, dims, loc, name="live_stall"):
    """The one flat emissive board per model: a live reading drives its strength."""
    box(family, name, dims, loc, "live_stall", bevel=False)


# ---------------------------------------------------------------------------
# model builders
# ---------------------------------------------------------------------------

def build_fruit_stall(family, rng):
    """Fruit stall: crate stack under a striped awning, price board on the front."""
    half_w, half_d = 0.95, 0.50
    legs(family, "stall", half_w, half_d, 0.90, 0.90)
    box(family, "counter", (2.0 * half_w, 2.0 * half_d, 0.06), (0.0, 0.0, 0.93),
        "pal_slate", bevel=True, segments=1)
    box(family, "counter-trim", (2.0 * half_w + 0.04, 2.0 * half_d + 0.04, 0.03),
        (0.0, 0.0, 0.87), "pal_brass", bevel=False)
    box(family, "shelf", (2.0 * half_w - 0.08, 0.06, 0.34), (0.0, -0.12, 1.06),
        "pal_slate", bevel=False)
    awning(family, half_w, half_d, 1.32)
    # crate stack: three crates, teal trays on brass frames
    for i, (sx, sy, sc) in enumerate(((-0.58, 0.10, 0.34), (0.58, 0.12, 0.30),
                                      (-0.10, -0.22, 0.28))):
        box(family, f"crate-{i}", (sc, sc, 0.20), (sx, sy, 1.16), "pal_brass",
            bevel=True, segments=1)
        box(family, f"crate-fruit-{i}", (sc - 0.05, sc - 0.05, 0.14),
            (sx, sy, 1.30), "pal_teal", bevel=False)
    # hanging scale + the live price board
    box(family, "scale-hook", (0.05, 0.05, 0.10), (0.30, 0.34, 1.44), "pal_brass",
        bevel=False)
    cylinder(family, "scale-dial", 0.07, 0.04, (0.30, 0.34, 1.36), "pal_glass",
             vertices=10, bevel=False, rot=(math.radians(90.0), 0.0, 0.0))
    live_board(family, (0.46, 0.03, 0.26), (-0.05, half_d + 0.04, 0.70))
    box(family, "skid", (2.0 * half_w + 0.06, 2.0 * half_d + 0.06, 0.05),
        (0.0, 0.0, 0.025), "pal_slate", bevel=False)


def build_flower_stall(family, rng):
    """Flower stall: two tiered trays of buckets under a round awning."""
    half_w, half_d = 0.75, 0.45
    legs(family, "stall", half_w, half_d, 0.82, 0.82)
    box(family, "tray-low", (2.0 * half_w, 2.0 * half_d, 0.05), (0.0, 0.0, 0.84),
        "pal_slate", bevel=True, segments=1)
    box(family, "tray-high", (1.30, 0.70, 0.05), (0.0, 0.0, 1.12), "pal_slate",
        bevel=True, segments=1)
    box(family, "tier-post", (0.05, 0.05, 0.28), (-0.55, 0.0, 1.00), "pal_brass",
        bevel=False)
    box(family, "tier-post-2", (0.05, 0.05, 0.28), (0.55, 0.0, 1.00), "pal_brass",
        bevel=False)
    # buckets: brass rims, teal bloom heads
    for i, sx in enumerate((-0.50, -0.16, 0.18, 0.52)):
        cylinder(family, f"bucket-{i}", 0.10, 0.20, (sx, 0.06, 0.94), "pal_glass",
                 vertices=8, bevel=False)
        cone(family, f"bloom-{i}", 0.09, 0.02, 0.14, (sx, 0.06, 1.11), "pal_teal",
             vertices=6, bevel=False)
    cylinder(family, "bucket-tall", 0.12, 0.24, (0.0, 0.0, 1.24), "pal_glass",
             vertices=8, bevel=False)
    cone(family, "bloom-tall", 0.11, 0.02, 0.16, (0.0, 0.0, 1.42), "pal_teal",
         vertices=6, bevel=False)
    # round market umbrella
    cylinder(family, "umbrella-pole", 0.035, 1.30, (0.0, -0.10, 0.75),
             "pal_brass", vertices=6, bevel=False)
    cone(family, "umbrella-canopy", 0.85, 0.05, 0.26, (0.0, -0.10, 1.52), "pal_teal",
         vertices=10, bevel=False)
    cylinder(family, "umbrella-finial", 0.045, 0.10, (0.0, -0.10, 1.68),
             "pal_brass", vertices=6, bevel=False)
    live_board(family, (0.40, 0.03, 0.22), (0.0, half_d + 0.04, 0.60))
    box(family, "skid", (2.0 * half_w + 0.06, 2.0 * half_d + 0.06, 0.05),
        (0.0, 0.0, 0.025), "pal_slate", bevel=False)


def build_news_kiosk(family, rng):
    """News kiosk: a glass-fronted hut with a lit sign band and a brass roof."""
    half_w, half_d, height = 0.80, 0.60, 2.05
    box(family, "shell", (2.0 * half_w, 2.0 * half_d, height), (0.0, 0.0, 0.5 * height),
        "pal_slate", bevel=True)
    # glazed front and two sides; the back stays solid slate
    box(family, "window-front", (1.20, 0.04, 0.90), (0.0, half_d, 1.20),
        "pal_glass", bevel=False)
    for sx, sy in ((-1.0, 0.0), (1.0, 0.0)):
        box(family, f"window-side-{'l' if sx < 0 else 'r'}", (0.04, 1.00, 0.80),
            (sx * half_w, sy, 1.20), "pal_glass", bevel=False)
    box(family, "counter-front", (2.0 * half_w, 0.10, 0.34), (0.0, half_d + 0.02, 0.72),
        "pal_brass", bevel=True, segments=1)
    # roof: overhanging slab, brass fascia, a small chimney-style finial
    box(family, "roof", (2.0 * half_w + 0.30, 2.0 * half_d + 0.26, 0.09),
        (0.0, -0.04, height + 0.04), "pal_slate", bevel=True, segments=1)
    box(family, "roof-fascia", (2.0 * half_w + 0.30, 0.06, 0.20),
        (0.0, half_d + 0.10, height - 0.02), "pal_brass", bevel=False)
    box(family, "roof-fascia-2", (0.06, 2.0 * half_d + 0.26, 0.20),
        (0.0, 0.0, height - 0.02), "pal_brass", bevel=False)
    box(family, "sign-band", (1.30, 0.06, 0.16), (0.0, half_d + 0.06, height - 0.16),
        "pal_brass", bevel=False)
    box(family, "sign-stripe", (1.22, 0.05, 0.05), (0.0, half_d + 0.06, height - 0.26),
        "pal_teal", bevel=False)
    # the lit board a live reading drives sits over the sign band
    live_board(family, (1.16, 0.05, 0.10), (0.0, half_d + 0.07, height + 0.02))
    box(family, "skid", (2.0 * half_w + 0.06, 2.0 * half_d + 0.06, 0.05),
        (0.0, 0.0, 0.025), "pal_slate", bevel=False)


def build_snack_kiosk(family, rng):
    """Snack kiosk: a brass counter with a glass display case and a warm lamp."""
    half_w, half_d = 0.70, 0.50
    legs(family, "kiosk", half_w, half_d, 0.92, 0.92)
    box(family, "counter", (2.0 * half_w, 2.0 * half_d, 0.06), (0.0, 0.0, 0.95),
        "pal_teal", bevel=True, segments=1)
    box(family, "counter-trim", (2.0 * half_w + 0.04, 2.0 * half_d + 0.04, 0.03),
        (0.0, 0.0, 0.89), "pal_brass", bevel=False)
    # display case: glass box on a brass frame with a serving hatch
    box(family, "case-frame-l", (0.05, 0.34, 0.40), (-0.30, -0.06, 1.16),
        "pal_brass", bevel=False)
    box(family, "case-frame-r", (0.05, 0.34, 0.40), (0.30, -0.06, 1.16),
        "pal_brass", bevel=False)
    box(family, "case-frame-top", (0.65, 0.34, 0.05), (0.0, -0.06, 1.36),
        "pal_brass", bevel=True, segments=1)
    box(family, "case-glass-front", (0.60, 0.03, 0.36), (0.0, 0.11, 1.16),
        "pal_glass", bevel=False)
    box(family, "case-glass-top", (0.60, 0.30, 0.03), (0.0, -0.06, 1.36),
        "pal_glass", bevel=False)
    box(family, "case-tray", (0.56, 0.30, 0.04), (0.0, -0.06, 1.04), "pal_teal",
        bevel=True, segments=1)
    # warm lamp on a brass arm above the case
    box(family, "lamp-arm", (0.05, 0.05, 0.46), (0.30, -0.24, 1.42), "pal_brass",
        bevel=False)
    cone(family, "lamp-shade", 0.14, 0.05, 0.14, (0.30, -0.24, 1.66), "pal_brass",
         vertices=8, bevel=False)
    cylinder(family, "lamp-bulb", 0.045, 0.06, (0.30, -0.24, 1.56), "live_stall",
             vertices=8, bevel=False)
    # menu strip and the live queue board
    live_board(family, (0.50, 0.03, 0.22), (-0.02, half_d + 0.04, 0.66))
    box(family, "menu-strip", (0.56, 0.03, 0.08), (-0.02, half_d + 0.04, 0.86),
        "pal_brass", bevel=False)
    box(family, "stool", (0.26, 0.26, 0.05), (0.30, 0.36, 0.78), "pal_teal",
        bevel=True, segments=1)
    cylinder(family, "stool-leg", 0.03, 0.72, (0.30, 0.36, 0.38), "pal_slate",
             vertices=6, bevel=False)
    box(family, "skid", (2.0 * half_w + 0.06, 2.0 * half_d + 0.06, 0.05),
        (0.0, 0.0, 0.025), "pal_slate", bevel=False)


BUILDERS = {
    "fruit-stall": build_fruit_stall,
    "flower-stall": build_flower_stall,
    "news-kiosk": build_news_kiosk,
    "snack-kiosk": build_snack_kiosk,
}


def recentre(family):
    """Move the model so its bounds' centre sits over the origin and its base on z=0,
    then bake transforms so the GLB accessors carry world bounds (ground at 0)."""
    import bpy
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
    """Warm sun plus a cool sky fill, the family's fixed preview light."""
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
    """A dark ground plane so a stall reads as standing on the place, not in a void."""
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
    """Build one model end to end: geometry, GLB, two previews; return its facts."""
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
    if not any(obj.name == "live_stall" for obj in family.model_objects):
        raise RuntimeError(f"{name}: no object named live_stall (the live reading face)")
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