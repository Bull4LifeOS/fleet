"""W-world-w4-17 clock-tower: build the family's 4 Blender models, seeded, headless.

What: one seeded bpy script that builds campanile, belfry, cupola and turret for
World A's places. Each tower carries one live_clock face - an emissive disc with
a brass bezel, twelve hour ticks and two hands - and the two hands are exported as
their own nodes with the transform left live (their pivot is the dial centre), so
a live reading drives the tower's time: set the node's rotation about the dial
normal and the hands move. For each model it writes
<outdir>/models/clock-tower-<name>.glb (export_apply, +Y up), renders two 512 px
Cycles previews from two fixed angles into <outdir>/previews/, and prints one
line per model with its triangles and bounds. Palette: pal_slate, pal_brass,
pal_teal, pal_glass, live_clock (emissive, strength 2 - a live reading drives it).

Why: the world's 3D library is built, not bought; this script is the reproducible
source of the family (SEED fixed, no randomness across runs), so the Suite's asset
bank can drop the GLBs in with no port work and the row's check.test.mjs can gate
them. World A's places carried no time reading at all: these towers put one in
every place, under 1,000 triangles each, with the reading still live in the file.

Run: blender -b --factory-startup --python make.py -- <outdir>   (outdir defaults to
this script's folder; models/ and previews/ are written under it).
"""
import math
import os
import random
import sys

from mathutils import Vector

SEED = 20261217  # the family's seed: same input, same bytes, every run
PREFIX = "clock-tower-"
TRI_BUDGET = 1000  # the brief's per-model triangle budget
GLB_MAX_BYTES = 400 * 1024  # the brief's raw GLB size ceiling

# Two fixed preview angles, shared by the whole family.
ANGLE_A = (45.0, 34.0)   # azimuth deg, elevation deg
ANGLE_B = (215.0, 34.0)
PREVIEW_PX = 512
CYCLES_SAMPLES = 16

# The reading the hands show in the previews: the classic watch-photo pose, which
# also proves the hands are two independent transforms. A live reading replaces
# it at runtime; nothing here is baked into the vertices.
READING_HOUR = 10
READING_MINUTE = 10

PALETTE = {
    "pal_slate": dict(base=(0.16, 0.19, 0.24), metallic=0.0, roughness=0.55),
    "pal_brass": dict(base=(0.78, 0.60, 0.30), metallic=0.8, roughness=0.35),
    "pal_teal": dict(base=(0.10, 0.62, 0.60), metallic=0.0, roughness=0.42),
    "pal_glass": dict(base=(0.62, 0.80, 0.94), metallic=0.0, roughness=0.12,
                      transmission=0.6, ior=1.45),
    "live_clock": dict(base=(0.05, 0.14, 0.13), metallic=0.0, roughness=0.5,
                       emission=(0.95, 0.88, 0.62), emission_strength=2.0),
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
    """The palette materials plus the objects of one model, in two lists.

    model_objects have their transforms baked into the mesh before export, so the
    GLB's accessors carry world bounds (ground at 0, pivot at the base centre).
    driven_objects keep their transform: the clock hands carry a live rotation
    whose pivot is the dial centre, so a live reading sets it at runtime.
    """

    def __init__(self):
        import bpy
        self.materials = {name: make_material(name) for name in PALETTE}
        self.model_objects = []
        self.driven_objects = []

    def mat(self, name):
        return self.materials[name]

    def objects(self):
        return self.model_objects + self.driven_objects


def _finish(obj, family, material, bevel_width, name, driven=False):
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
    if driven:
        family.driven_objects.append(obj)
    else:
        family.model_objects.append(obj)
    return obj


def _apply_location(obj):
    """Bake only the object's location into its mesh: the vertices move, the
    origin stays where the mesh now starts (a hand's pivot)."""
    import bpy
    bpy.ops.object.select_all(action="DESELECT")
    obj.select_set(True)
    bpy.context.view_layer.objects.active = obj
    bpy.ops.object.transform_apply(location=True, rotation=False, scale=False)
    obj.select_set(False)


def box(family, name, dims, loc, material, bevel=None, rot=None, driven=False):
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
    return _finish(obj, family, material, w, name, driven=driven)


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


def ring(family, name, major, minor, loc, material, major_seg=12, minor_seg=3, rot=None):
    import bpy
    bpy.ops.mesh.primitive_torus_add(major_radius=major, minor_radius=minor,
                                      major_segments=major_seg, minor_segments=minor_seg)
    obj = bpy.context.active_object
    if rot is not None:
        obj.rotation_euler = rot
        bpy.ops.object.transform_apply(location=False, rotation=True, scale=False)
    obj.location = loc
    return _finish(obj, family, material, 0.0, name)


def cone(family, name, radius, depth, loc, material, vertices=8, rot=None):
    import bpy
    bpy.ops.mesh.primitive_cone_add(vertices=vertices, radius1=radius, radius2=0.0,
                                    depth=depth, end_fill_type="NGON")
    obj = bpy.context.active_object
    if rot is not None:
        obj.rotation_euler = rot
        bpy.ops.object.transform_apply(location=False, rotation=True, scale=False)
    obj.location = loc
    return _finish(obj, family, material, 0.0, name)


def ico(family, name, radius, loc, material, subdivisions=1, rot=None):
    import bpy
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=subdivisions, radius=radius)
    obj = bpy.context.active_object
    if rot is not None:
        obj.rotation_euler = rot
        bpy.ops.object.transform_apply(location=False, rotation=True, scale=False)
    obj.location = loc
    return _finish(obj, family, material, 0.0, name)


# ---------------------------------------------------------------------------
# the live clock face
# ---------------------------------------------------------------------------

# A face normal of +y: the dial's disc and bezel lie in the plane whose normal
# points out of the tower's front wall.
FACE_ROT = (math.radians(-90.0), 0.0, 0.0)


def hand(family, name, length, thickness, clock_angle, centre):
    """One clock hand, built so a live reading can move it.

    What and why: the needle's mesh starts at the object's origin (the dial
    centre) and the object's transform is NOT baked at export, so the GLB carries
    a node whose translation is the dial centre and whose rotation is the reading.
    A live reading sets that rotation about the dial normal; a hand baked into the
    vertices could never move. clock_angle is the hand's angle in clock terms
    (0 = 12 o'clock, clockwise), so the previews show a real reading.
    """
    obj = box(family, name, (thickness, thickness, length), (0.0, 0.0, 0.5 * length),
              "pal_brass", driven=True)
    _apply_location(obj)
    obj.rotation_euler = (0.0, -clock_angle, 0.0)
    obj.location = centre
    return obj


def dial(family, centre, radius, hour=READING_HOUR, minute=READING_MINUTE):
    """One live clock face on a wall whose normal is +y.

    What and why: the face a live reading drives - an emissive live_clock plate
    (the Suite paints the time on it), a brass bezel, twelve hour ticks, and the
    two hands as driven nodes. Everything but the hands is baked; the hands keep
    their transform so the reading stays live in the file.
    """
    cx, cy, cz = centre
    cylinder(family, "live_clock", radius, 0.035, (cx, cy, cz), "live_clock",
             vertices=12, rot=FACE_ROT)
    ring(family, "clock-bezel", radius + 0.045, 0.035, (cx, cy, cz), "pal_brass",
         major_seg=12, minor_seg=3, rot=FACE_ROT)
    # twelve hour ticks, long axis pointing at the centre, just inside the bezel
    for i in range(12):
        ang = i * math.tau / 12.0
        r = radius - 0.05
        box(family, f"clock-tick-{i:02d}", (0.018, 0.010, 0.05),
            (cx + r * math.sin(ang), cy, cz + r * math.cos(ang)), "pal_brass",
            rot=(0.0, ang + math.pi, 0.0))
    hour_angle = ((hour % 12) + minute / 60.0) / 12.0 * math.tau
    minute_angle = minute / 60.0 * math.tau
    hand(family, "hand-hour", radius * 0.55, 0.026, hour_angle, (cx, cy + 0.014, cz))
    hand(family, "hand-minute", radius * 0.86, 0.018, minute_angle, (cx, cy + 0.022, cz))
    cylinder(family, "hand-hub", 0.034, 0.05, (cx, cy + 0.028, cz), "pal_brass",
             vertices=6, rot=FACE_ROT)


# ---------------------------------------------------------------------------
# shared wall furniture
# ---------------------------------------------------------------------------

def panel(family, name, centre, width, height, material, face="y", depth=0.05):
    """A proud panel on a wall: a door on the back wall, a glazed slit on a side.

    What and why: it straddles the wall surface it is put on (the panel's centre
    is that surface), so a flat panel reads on both a flat wall and a curved drum.
    face="y" puts it on a front/back wall (normal +/-y), face="x" on a side wall.
    """
    if face == "y":
        dims = (width, depth, height)
    elif face == "x":
        dims = (depth, width, height)
    else:
        raise ValueError(f"face must be 'y' or 'x', not {face!r}")
    box(family, name, dims, centre, material)


def door(family, centre, width, height, material="pal_teal"):
    """A doorway on the tower's back wall (normal -y)."""
    panel(family, "door", centre, width, height, material, face="y")


def window(family, centre, width, height, material="pal_glass"):
    """A glazed slit on a side wall (normal +x)."""
    panel(family, "window", centre, width, height, material, face="x")


# ---------------------------------------------------------------------------
# model builders
# ---------------------------------------------------------------------------

def build_campanile(family, rng):
    """Tall square stone bell tower: stepped plinth, tapering shaft, open belfry
    under a pyramidal roof, the clock on the front wall."""
    box(family, "plinth", (1.30, 1.30, 0.22), (0.0, 0.0, 0.11), "pal_slate", bevel=True)
    box(family, "plinth-step", (1.10, 1.10, 0.18), (0.0, 0.0, 0.31), "pal_slate")
    box(family, "shaft-lower", (0.94, 0.94, 1.10), (0.0, 0.0, 0.95), "pal_slate", bevel=True)
    box(family, "shaft-upper", (0.86, 0.86, 1.05), (0.0, 0.0, 2.03), "pal_slate", bevel=True)
    box(family, "string-course", (0.98, 0.98, 0.10), (0.0, 0.0, 3.11), "pal_brass")
    box(family, "belfry", (0.78, 0.78, 0.80), (0.0, 0.0, 3.56), "pal_slate", bevel=True)
    # four corner posts leave the belfry open to the bell
    for i, (sx, sy) in enumerate(((0.32, 0.32), (-0.32, 0.32), (-0.32, -0.32), (0.32, -0.32))):
        box(family, f"belfry-post-{i}", (0.09, 0.09, 0.80), (sx, sy, 3.56), "pal_brass")
    box(family, "belfry-cornice", (0.94, 0.94, 0.10), (0.0, 0.0, 4.01), "pal_brass", bevel=True)
    cone(family, "roof", 0.74, 0.62, (0.0, 0.0, 4.37), "pal_teal", vertices=8)
    cylinder(family, "finial", 0.05, 0.26, (0.0, 0.0, 4.99), "pal_brass", vertices=6)
    ico(family, "finial-ball", 0.09, (0.0, 0.0, 5.14), "pal_brass")
    window(family, (0.0, 0.47, 1.35), (0.34, 0.46))
    door(family, 0.62, 0.34, (0.0, -0.47, 0.31), material="pal_teal")
    # the clock on the front wall, above the entrance and below the belfry
    dial(family, (0.0, 0.43, 2.42), 0.30)


def build_belfry(family, rng):
    """Squat open belfry: a wide stone base with the clock on its wall, four
    posts, tie beams and a hipped roof."""
    box(family, "base-plinth", (1.50, 1.50, 0.18), (0.0, 0.0, 0.09), "pal_slate", bevel=True)
    box(family, "base-block", (1.26, 1.26, 0.58), (0.0, 0.0, 0.47), "pal_slate", bevel=True)
    box(family, "base-cornice", (1.38, 1.38, 0.10), (0.0, 0.0, 0.81), "pal_brass", bevel=True)
    box(family, "base-cornice-2", (1.46, 1.46, 0.06), (0.0, 0.0, 0.89), "pal_slate")
    for i, (sx, sy) in enumerate(((0.50, 0.50), (-0.50, 0.50), (-0.50, -0.50), (0.50, -0.50))):
        box(family, f"post-{i}", (0.14, 0.14, 1.10), (sx, sy, 1.47), "pal_brass")
    for i, rot in enumerate(((0.0, 0.0), (0.0, math.radians(90.0)))):
        box(family, f"tie-beam-{i}", (1.12, 0.09, 0.09), (0.0, 0.0, 1.47), "pal_teal",
            rot=(rot[0], rot[1], 0.0))
    box(family, "bell", (0.34, 0.34, 0.30), (0.0, 0.0, 1.92), "pal_brass", bevel=True)
    ico(family, "bell-band", 0.20, (0.0, 0.0, 1.98), "pal_teal")
    box(family, "bell-beam", (0.10, 0.10, 0.16), (0.0, 0.0, 2.10), "pal_slate")
    cone(family, "roof", 0.86, 0.30, (0.0, 0.0, 2.25), "pal_teal", vertices=4)
    cylinder(family, "finial", 0.045, 0.22, (0.0, 0.0, 2.50), "pal_brass", vertices=6)
    door(family, 0.70, 0.38, (0.0, -0.63, 0.29), material="pal_teal")
    # the clock on the base's front wall, where a passer-by reads it
    dial(family, (0.0, 0.63, 0.50), 0.28)


def build_cupola(family, rng):
    """Round drum tower: a low wide drum under a domed cupola with a lantern,
    the clock in a case that stands off the curved wall."""
    box(family, "plinth", (1.20, 1.20, 0.20), (0.0, 0.0, 0.10), "pal_slate", bevel=True)
    box(family, "plinth-step", (1.00, 1.00, 0.16), (0.0, 0.0, 0.28), "pal_slate")
    cylinder(family, "drum", 0.62, 1.55, (0.0, 0.0, 1.135), "pal_slate", vertices=12)
    ring(family, "drum-band-lower", 0.65, 0.05, (0.0, 0.0, 0.72), "pal_brass",
         major_seg=12, minor_seg=3)
    ring(family, "drum-band-upper", 0.66, 0.06, (0.0, 0.0, 1.72), "pal_brass",
         major_seg=12, minor_seg=3)
    ico(family, "dome", 0.64, (0.0, 0.0, 2.02), "pal_teal")
    cylinder(family, "drum-collar", 0.60, 0.34, (0.0, 0.0, 1.98), "pal_slate", vertices=12)
    cylinder(family, "lantern", 0.28, 0.42, (0.0, 0.0, 2.42), "pal_glass", vertices=8)
    cone(family, "lantern-roof", 0.30, 0.26, (0.0, 0.0, 2.76), "pal_teal", vertices=8)
    cylinder(family, "finial", 0.04, 0.20, (0.0, 0.0, 2.99), "pal_brass", vertices=6)
    ico(family, "finial-ball", 0.08, (0.0, 0.0, 3.12), "pal_brass")
    door(family, 0.72, 0.36, (0.0, -0.60, 0.36), material="pal_teal")
    window(family, (0.60, 0.0, 1.05), (0.30, 0.40))
    # a flat clock case standing off the curved wall, so the dial reads square
    box(family, "clock-case", (0.76, 0.22, 0.76), (0.0, 0.62, 1.05), "pal_slate", bevel=True)
    dial(family, (0.0, 0.73, 1.05), 0.30)


def build_turret(family, rng):
    """Slender round turret: a tall thin shaft with a balcony, a belfry and a
    spire, the clock high on its wall."""
    box(family, "plinth", (1.10, 1.10, 0.18), (0.0, 0.0, 0.09), "pal_slate", bevel=True)
    box(family, "plinth-step", (0.90, 0.90, 0.14), (0.0, 0.0, 0.25), "pal_slate")
    cylinder(family, "shaft-lower", 0.44, 1.15, (0.0, 0.0, 0.895), "pal_slate", vertices=10)
    cylinder(family, "shaft-upper", 0.38, 1.25, (0.0, 0.0, 2.095), "pal_slate", vertices=10)
    ring(family, "shaft-band", 0.46, 0.04, (0.0, 0.0, 1.30), "pal_brass",
         major_seg=10, minor_seg=3)
    ring(family, "cornice", 0.50, 0.055, (0.0, 0.0, 2.745), "pal_brass",
         major_seg=12, minor_seg=3)
    box(family, "balcony-deck", (1.06, 1.06, 0.07), (0.0, 0.0, 2.79), "pal_brass")
    for i, (sx, sy) in enumerate(((0.48, 0.48), (-0.48, 0.48), (-0.48, -0.48), (0.48, -0.48))):
        cylinder(family, f"balcony-post-{i}", 0.022, 0.44, (sx, sy, 3.04), "pal_brass", vertices=6)
    cylinder(family, "belfry", 0.36, 0.60, (0.0, 0.0, 3.16), "pal_slate", vertices=10)
    ring(family, "belfry-cornice", 0.42, 0.045, (0.0, 0.0, 3.47), "pal_brass",
         major_seg=10, minor_seg=3)
    cone(family, "spire", 0.42, 0.90, (0.0, 0.0, 4.14), "pal_teal", vertices=10)
    cylinder(family, "finial", 0.035, 0.24, (0.0, 0.0, 4.68), "pal_brass", vertices=6)
    door(family, 0.74, 0.34, (0.0, -0.42, 0.37), material="pal_teal")
    window(family, (0.44, 0.0, 1.05), (0.26, 0.40))
    box(family, "clock-case", (0.72, 0.20, 0.72), (0.0, 0.38, 2.10), "pal_slate", bevel=True)
    dial(family, (0.0, 0.48, 2.10), 0.29)


BUILDERS = {
    "campanile": build_campanile,
    "belfry": build_belfry,
    "cupola": build_cupola,
    "turret": build_turret,
}


def recentre(family):
    """Move the tower so it stands on the origin and bake what can be baked.

    What and why: the tower's base centre lands on the origin with the ground at
    z=0, then every model object's transform is baked into its mesh so the GLB's
    accessors carry world bounds (the row's check.test.mjs reads bounds from the
    accessors with no node transform). The driven hands are shifted but never
    baked: their transform is the live reading.
    """
    import bpy
    mins = Vector((1e9, 1e9, 1e9))
    maxs = Vector((-1e9, -1e9, -1e9))
    for obj in family.objects():
        for corner in obj.bound_box:
            w = obj.matrix_world @ Vector(corner)
            mins = Vector((min(mins[i], w[i]) for i in range(3)))
            maxs = Vector((max(maxs[i], w[i]) for i in range(3)))
    shift = Vector((-0.5 * (mins.x + maxs.x), -0.5 * (mins.y + maxs.y), -mins.z))
    for obj in family.objects():
        obj.location += shift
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
    for obj in family.objects():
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
    for obj in family.objects():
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