"""W-world-w4-08 watch towers: build the family's 4 Blender models, seeded, headless.

What: one seeded bpy script that builds watch towers and beacons for World A's
places - tower (tall watchtower with lantern), bastion (octagonal crenellated
fort), mast (cross-armed signal mast), cresset (brazier post). Each model
carries a live_beacon part: an emissive light whose strength a live reading
drives through beacon_emission()/live_reading(), so a place's watch marker can
burn brighter or dimmer from the Suite at runtime with the same mapping. For
each model it writes <outdir>/models/watch-towers-<name>.glb (export_apply,
+Y up), renders two 512 px Cycles previews from two fixed angles into
<outdir>/previews/, and prints one line per model with its triangles and
bounds. Palette: pal_slate, pal_brass, pal_teal, pal_glass, live_beacon
(emissive, strength from the reading).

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
PREFIX = "watch-towers-"
TRI_BUDGET = 900  # the brief's per-model triangle budget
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
    # the live beacon light: warm amber glow, strength set per model from the
    # reading (see beacon_emission) so a live reading can drive it.
    "live_beacon": dict(base=(0.05, 0.14, 0.13), metallic=0.0, roughness=0.5,
                        emission=(1.0, 0.62, 0.15), emission_strength=2.5),
}

MODELS = ("tower", "bastion", "mast", "cresset")


# ---------------------------------------------------------------------------
# pure helpers (no bpy, no mathutils: tests import this file without Blender)
# ---------------------------------------------------------------------------

def log(msg):
    """Print a build line immediately (Blender buffers stdout otherwise)."""
    print(msg, flush=True)


def outdir_from_argv():
    """outdir is the first argv entry after '--', else this script's folder.

    Blender passes script args after a literal '--'; keeping the same contract
    as every other family lets the row run with the documented command line.
    """
    argv = sys.argv
    if "--" in argv:
        rest = argv[argv.index("--") + 1:]
        if rest and rest[0].strip():
            return os.path.abspath(rest[0])
    return os.path.dirname(os.path.abspath(__file__))


def angle_tag(az_el):
    """Tag a fixed preview angle the way the family names its previews."""
    az, el = az_el
    return f"az{int(round(az))}el{int(round(el))}"


def glb_path(outdir, name):
    """Path of a model's raw GLB inside the family folder."""
    return os.path.join(outdir, "models", f"{PREFIX}{name}.glb")


def draco_path(outdir, name):
    """Path of a model's Draco copy inside the family folder."""
    return os.path.join(outdir, "models", f"{PREFIX}{name}_draco.glb")


def preview_path(outdir, name, tag):
    """Path of one of a model's two preview PNGs inside the family folder."""
    return os.path.join(outdir, "previews", f"{PREFIX}{name}-{tag}.png")


def beacon_emission(level):
    """Map a live reading (0..1) to the exported emission strength.

    A dark beacon still glows (strength 1.5 at reading 0) and a bright one caps
    at 4.0; readings outside the range clamp to those ends, so a bad live value
    can never invert the mapping.
    """
    clamped = min(1.0, max(0.0, float(level)))
    return round(1.5 + 2.5 * clamped, 3)


def live_reading(name):
    """The reading that drives variant <name>'s beacon, from the family seed.

    Deterministic across runs and machines, so the shipped GLBs always carry
    the same glow and the Suite can reproduce it at runtime.
    """
    rng = random.Random(f"{SEED}:{name}")
    return round(rng.random(), 3)


def model_line(name, tris, minv, maxv, nbytes):
    """The one line per model DONE WHEN 1 asks for: triangles and bounds."""
    return (
        f"model {PREFIX}{name} tris={tris} "
        f"min=({minv[0]:.3f},{minv[1]:.3f},{minv[2]:.3f}) "
        f"max=({maxv[0]:.3f},{maxv[1]:.3f},{maxv[2]:.3f}) bytes={nbytes}"
    )


# ---------------------------------------------------------------------------
# Blender-side helpers (bpy is imported inside each function so the pure half
# above stays importable by tests on machines without Blender)
# ---------------------------------------------------------------------------

def wipe_scene():
    """Start each model from an empty scene, no leftover data blocks."""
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
    """Set a Principled input by trying every name Blender ever gave it."""
    for name in names:
        if name in principled.inputs:
            principled.inputs[name].default_value = value
            return
    raise KeyError(f"no Principled input among {names}")


def make_material(name, emission_strength=None):
    """Create a World A palette material; the emissive one takes the live strength."""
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
        strength = spec["emission_strength"] if emission_strength is None else emission_strength
        set_input(bsdf, ["Emission Color", "Emission"], (*spec["emission"], 1.0))
        set_input(bsdf, ["Emission Strength"], strength)
    return mat


class Family:
    """The model under construction: its palette materials and part objects."""

    def __init__(self, emission_strength=None):
        import bpy
        self.materials = {
            name: make_material(name, emission_strength if name == "live_beacon" else None)
            for name in PALETTE
        }
        self.model_objects = []

    def mat(self, name):
        return self.materials[name]


def _finish(obj, family, material, bevel_width, name):
    """Name the part, paint it, bevel it, flat-shade it, collect it."""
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
    """A box part; bevel=True picks a width from the smallest dimension."""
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
    """An n-gon prism part; low vertex counts keep the triangle budget."""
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
    """A torus part: bands, collars, balcony decks and rails."""
    import bpy
    bpy.ops.mesh.primitive_torus_add(major_radius=major, minor_radius=minor,
                                      major_segments=major_seg, minor_segments=minor_seg)
    obj = bpy.context.active_object
    if rot is not None:
        obj.rotation_euler = rot
        bpy.ops.object.transform_apply(location=False, rotation=True, scale=False)
    obj.location = loc
    return _finish(obj, family, material, 0.0, name)


def cone(family, name, radius1, radius2, depth, loc, material, vertices=8, rot=None):
    """A cone/frustum part: roofs, caps, bowls and the beacon flame."""
    import bpy
    bpy.ops.mesh.primitive_cone_add(vertices=vertices, radius1=radius1, radius2=radius2,
                                    depth=depth, end_fill_type="NGON")
    obj = bpy.context.active_object
    if rot is not None:
        obj.rotation_euler = rot
        bpy.ops.object.transform_apply(location=False, rotation=True, scale=False)
    obj.location = loc
    return _finish(obj, family, material, 0.0, name)


def sphere(family, name, radius, loc, material, segments=8, ring_count=4):
    """A low-poly UV sphere part: the beacon orbs."""
    import bpy
    bpy.ops.mesh.primitive_uv_sphere_add(segments=segments, ring_count=ring_count,
                                          radius=radius)
    obj = bpy.context.active_object
    obj.location = loc
    return _finish(obj, family, material, 0.0, name)


# ---------------------------------------------------------------------------
# model builders: each takes (family, rng) like every other family's builders
# ---------------------------------------------------------------------------

def build_tower(family, rng):
    """Tall watchtower: stepped plinths, tapered drum shaft, railed balcony,
    glass lantern room with a live_beacon orb on top."""
    box(family, "plinth-low", (0.86, 0.86, 0.09), (0.0, 0.0, 0.045), "pal_slate", bevel=True)
    box(family, "plinth-high", (0.72, 0.72, 0.08), (0.0, 0.0, 0.13), "pal_slate")
    cylinder(family, "shaft-low", 0.30, 1.00, (0.0, 0.0, 0.63), "pal_slate", vertices=8)
    cylinder(family, "shaft-mid", 0.26, 0.95, (0.0, 0.0, 1.60), "pal_slate", vertices=8)
    cylinder(family, "shaft-high", 0.22, 0.90, (0.0, 0.0, 2.53), "pal_slate", vertices=8)
    ring(family, "band-low", 0.305, 0.022, (0.0, 0.0, 1.14), "pal_brass")
    ring(family, "band-high", 0.265, 0.020, (0.0, 0.0, 2.06), "pal_brass")
    ring(family, "balcony-deck", 0.40, 0.035, (0.0, 0.0, 3.00), "pal_brass",
         major_seg=12)
    for i, (dx, dy) in enumerate(((0.36, 0.36), (-0.36, 0.36),
                                  (-0.36, -0.36), (0.36, -0.36))):
        box(family, f"rail-post-{i}", (0.03, 0.03, 0.22), (dx, dy, 3.12), "pal_brass")
    ring(family, "balcony-rail", 0.375, 0.018, (0.0, 0.0, 3.24), "pal_brass",
         major_seg=12)
    cylinder(family, "lantern-glass", 0.17, 0.34, (0.0, 0.0, 3.32), "pal_glass", vertices=6)
    cone(family, "lantern-cap", 0.24, 0.0, 0.16, (0.0, 0.0, 3.57), "pal_brass", vertices=8)
    cylinder(family, "beacon-stem", 0.035, 0.10, (0.0, 0.0, 3.66), "pal_brass", vertices=6)
    sphere(family, "live_beacon", 0.075, (0.0, 0.0, 3.75), "live_beacon")


def build_bastion(family, rng):
    """Octagonal crenellated fort roundel: three-drum octagonal wall, brass
    cornice, eight merlons, a brazier under a glass chimney whose live_beacon
    flame is the fort's light."""
    box(family, "footing", (0.94, 0.94, 0.10), (0.0, 0.0, 0.05), "pal_slate", bevel=True)
    cylinder(family, "wall-low", 0.38, 0.80, (0.0, 0.0, 0.50), "pal_slate", vertices=8)
    cylinder(family, "wall-mid", 0.34, 0.75, (0.0, 0.0, 1.27), "pal_slate", vertices=8)
    cylinder(family, "parapet", 0.40, 0.18, (0.0, 0.0, 1.74), "pal_slate", vertices=8)
    ring(family, "cornice", 0.405, 0.03, (0.0, 0.0, 1.86), "pal_brass")
    for i in range(8):
        angle = 2.0 * math.pi * i / 8.0
        box(family, f"merlon-{i}", (0.10, 0.10, 0.12),
            (0.40 * math.cos(angle), 0.40 * math.sin(angle), 1.95), "pal_slate",
            rot=(0.0, 0.0, angle))
    cone(family, "brazier-bowl", 0.16, 0.05, 0.10, (0.0, 0.0, 2.06), "pal_brass", vertices=8)
    cylinder(family, "brazier-glass", 0.13, 0.26, (0.0, 0.0, 2.24), "pal_glass", vertices=6)
    cone(family, "brazier-cap", 0.17, 0.02, 0.07, (0.0, 0.0, 2.40), "pal_brass", vertices=8)
    sphere(family, "live_beacon", 0.06, (0.0, 0.0, 2.24), "live_beacon",
           segments=8, ring_count=3)


def build_mast(family, rng):
    """Signal mast: brass anchor, tapered slate pylon, teal cross-arms on four
    diagonal braces, a railed platform with a lamp and a live_beacon orb."""
    box(family, "anchor", (0.5, 0.5, 0.08), (0.0, 0.0, 0.04), "pal_brass", bevel=True)
    cylinder(family, "pylon-low", 0.075, 1.05, (0.0, 0.0, 0.60), "pal_slate", vertices=6)
    cylinder(family, "pylon-high", 0.055, 1.00, (0.0, 0.0, 1.62), "pal_slate", vertices=6)
    box(family, "arm-low", (0.62, 0.05, 0.045), (0.0, 0.0, 2.06), "pal_teal")
    box(family, "arm-low-cross", (0.05, 0.62, 0.045), (0.0, 0.0, 2.06), "pal_teal")
    brace = math.radians(39.0)
    box(family, "brace-low-a", (0.30, 0.04, 0.04), (0.14, 0.0, 1.96), "pal_brass",
        rot=(0.0, -brace, 0.0))
    box(family, "brace-low-b", (0.30, 0.04, 0.04), (-0.14, 0.0, 1.96), "pal_brass",
        rot=(0.0, brace, 0.0))
    box(family, "brace-low-c", (0.30, 0.04, 0.04), (0.0, 0.14, 1.96), "pal_brass",
        rot=(brace, 0.0, 0.0))
    box(family, "brace-low-d", (0.30, 0.04, 0.04), (0.0, -0.14, 1.96), "pal_brass",
        rot=(-brace, 0.0, 0.0))
    box(family, "platform", (0.30, 0.30, 0.04), (0.0, 0.0, 2.14), "pal_brass")
    for i, (dx, dy) in enumerate(((0.13, 0.13), (-0.13, 0.13),
                                  (-0.13, -0.13), (0.13, -0.13))):
        box(family, f"mast-rail-post-{i}", (0.025, 0.025, 0.14), (dx, dy, 2.23), "pal_brass")
    ring(family, "mast-rail", 0.145, 0.012, (0.0, 0.0, 2.30), "pal_brass")
    cylinder(family, "lamp-glass", 0.085, 0.20, (0.0, 0.0, 2.26), "pal_glass", vertices=6)
    cone(family, "lamp-cap", 0.12, 0.02, 0.07, (0.0, 0.0, 2.40), "pal_brass", vertices=8)
    sphere(family, "live_beacon", 0.055, (0.0, 0.0, 2.26), "live_beacon",
           segments=8, ring_count=3)


def build_cresset(family, rng):
    """Brazier post: slate step and column, brass collar and bracket, teal
    band, glass chimney with a live_beacon flame inside."""
    box(family, "step", (0.42, 0.42, 0.07), (0.0, 0.0, 0.035), "pal_slate", bevel=True)
    cylinder(family, "column", 0.10, 0.62, (0.0, 0.0, 0.38), "pal_slate", vertices=8)
    ring(family, "teal-band", 0.105, 0.018, (0.0, 0.0, 0.60), "pal_teal")
    ring(family, "collar", 0.115, 0.025, (0.0, 0.0, 0.70), "pal_brass")
    box(family, "bracket", (0.17, 0.07, 0.07), (0.0, 0.0, 0.78), "pal_brass", bevel=True)
    cylinder(family, "chimney-glass", 0.09, 0.42, (0.0, 0.0, 1.03), "pal_glass", vertices=6)
    cone(family, "chimney-cap", 0.13, 0.02, 0.08, (0.0, 0.0, 1.28), "pal_brass", vertices=8)
    cone(family, "live_beacon", 0.05, 0.0, 0.16, (0.0, 0.0, 1.03), "live_beacon", vertices=8)


BUILDERS = {
    "tower": build_tower,
    "bastion": build_bastion,
    "mast": build_mast,
    "cresset": build_cresset,
}


def recentre(family):
    """Ground the model at z=0 and pivot it at the base centre, baked into the
    mesh data so the GLB's accessors carry world bounds (ground at 0) instead
    of per-object local boxes; the row's check.test.mjs reads bounds from
    accessor min/max with no node transform."""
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
    """Total triangles of the model as Blender will tessellate and export it."""
    total = 0
    for obj in family.model_objects:
        mesh = obj.to_mesh()
        mesh.calc_loop_triangles()
        total += len(mesh.loop_triangles)
        obj.to_mesh_clear()
    return total


def export_glb(family, path):
    """Export the model as one GLB (export_apply=True, +Y up), selection only."""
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
    """Warm sun plus a cool sky fill, the family's preview lighting."""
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
    """A dark ground plane under the model: never selected, never exported."""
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
    """Render one preview from a fixed (azimuth, elevation) angle."""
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
    """Cycles on CPU at 16 samples, 512 px, PNG - the brief's preview bar."""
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
    """The family's fixed preview camera (45 mm, vertical sensor fit)."""
    import bpy
    data = bpy.data.cameras.new("preview-camera")
    data.lens = 45
    data.sensor_fit = "VERTICAL"
    data.sensor_height = 40.0
    cam = bpy.data.objects.new("preview-camera", data)
    scene.collection.objects.link(cam)
    return cam


def build_one(name, outdir, seed):
    """Build, export and preview one variant; returns (tris, mins, maxs, bytes)."""
    import bpy
    rng = random.Random(seed)
    scene = bpy.context.scene
    wipe_scene()
    setup_lighting(scene)
    # the live reading drives the exported beacon glow for this variant
    family = Family(beacon_emission(live_reading(name)))
    BUILDERS[name](family, rng)
    bounds = recentre(family)
    tris = triangles_of(family)
    if tris > TRI_BUDGET:
        raise RuntimeError(f"{name}: {tris} triangles > budget {TRI_BUDGET}")
    models_dir = os.path.join(outdir, "models")
    previews_dir = os.path.join(outdir, "previews")
    os.makedirs(models_dir, exist_ok=True)
    os.makedirs(previews_dir, exist_ok=True)
    glb = glb_path(outdir, name)
    export_glb(family, glb)
    nbytes = os.path.getsize(glb)
    if nbytes > GLB_MAX_BYTES:
        raise RuntimeError(f"{name}: {nbytes} bytes > ceiling {GLB_MAX_BYTES}")
    setup_render(scene)
    camera = make_camera(scene)
    add_preview_ground(scene)
    for az, el in (ANGLE_A, ANGLE_B):
        tag = angle_tag((az, el))
        render_preview(scene, camera, preview_path(outdir, name, tag), az, el, bounds)
    minv, maxv = bounds
    return tris, minv, maxv, nbytes


def main():
    """Build every variant in the family folder (or the argv outdir)."""
    outdir = outdir_from_argv()
    rng = random.Random(SEED)
    seeds = {name: rng.randrange(1 << 30) for name in BUILDERS}
    lines = []
    for name in BUILDERS:
        tris, minv, maxv, nbytes = build_one(name, outdir, seeds[name])
        lines.append(model_line(name, tris, minv, maxv, nbytes))
    for line in lines:
        log(line)
    log(f"built {len(lines)} model(s) in {outdir}")


if __name__ == "__main__":
    main()