"""W-world-w3-12 power-stations: build the family's 4 Blender models, seeded, headless.

What: one seeded bpy script that builds solar-array, battery-bank, substation and
power-station for World A's machines place; for each model it writes
<outdir>/models/power-stations-<name>.glb (export_apply, +Y up), renders two 512 px
Cycles previews from two fixed angles into <outdir>/previews/, and prints one line
per model with its triangles and bounds. palette: pal_slate, pal_brass, pal_teal,
pal_glass, live_charge (emissive, strength 2 - a live charge reading drives it later).

Why: the world's 3D library is built, not bought; this script is the reproducible
source of the family (SEED fixed, no randomness across runs), so the Suite's asset
bank can drop the GLBs in with no port work and the row's check.test.mjs can gate them.

Run: blender -b --factory-startup --python make.py -- <outdir>   (outdir defaults to
this script's folder; models/ and previews/ are written under it).
"""
import math
import os
import random
import sys

import bpy
from bpy.props import FloatProperty, EnumProperty  # noqa: F401  (kept: exporter/ops sanity)
from mathutils import Vector

SEED = 20261217  # the family's seed: same input, same bytes, every run
PREFIX = "power-stations-"
TRI_BUDGET = 1200  # the brief's per-model triangle budget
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
    "live_charge": dict(base=(0.05, 0.14, 0.13), metallic=0.0, roughness=0.5,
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


# ---------------------------------------------------------------------------
# scene + materials
# ---------------------------------------------------------------------------

def wipe_scene():
    """Empty objects, meshes and materials so each model starts from the same state
    (material names must export exactly as the palette, not as pal_slate.001)."""
    bpy.ops.object.select_all(action="SELECT")
    bpy.ops.object.delete(use_global=False)
    for block in (bpy.data.meshes, bpy.data.materials, bpy.data.curves):
        for item in list(block):
            try:
                block.remove(item)
            except Exception:  # pragma: no cover - defensive, never leaves a bad block
                pass


def set_input(principled, names, value):
    """Set a Principled BSDF input by any of its version names (e.g. Transmission Weight)."""
    for name in names:
        if name in principled.inputs:
            principled.inputs[name].default_value = value
            return
    raise KeyError(f"no Principled input among {names}")


def make_material(name):
    """One palette material: flat Principled BSDF, values as the brief fixes them."""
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
    """The material cache plus the model-object list for one model build."""

    def __init__(self):
        self.materials = {name: make_material(name) for name in PALETTE}
        self.model_objects = []

    def mat(self, name):
        return self.materials[name]


# ---------------------------------------------------------------------------
# part helpers: cubes/cylinders/tori, Bevel modifier (2 segments) applied
# ---------------------------------------------------------------------------

def _finish(obj, family, material, bevel_width, name):
    obj.name = name
    obj.data.materials.append(family.mat(material))
    if bevel_width and bevel_width > 0.0:
        mod = obj.modifiers.new("Bevelled-edge", "BEVEL")
        mod.segments = 2  # the brief's bevel: 2 segments, applied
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
    """A box part: unit cube scaled to dims (metres), Bevel 2 segments applied when
    bevel is True (width derived from the smallest dimension), optionally rotated."""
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
    """A low-poly cylinder part (posts, bushings, stacks), Bevel 2 segments applied when bevel is True."""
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
    """A small torus ring (coil, vent collar). Cheap at 8x3 and reads as machined."""
    bpy.ops.mesh.primitive_torus_add(major_radius=major, minor_radius=minor,
                                      major_segments=major_seg, minor_segments=minor_seg)
    obj = bpy.context.active_object
    if rot is not None:
        obj.rotation_euler = rot
        bpy.ops.object.transform_apply(location=False, rotation=True, scale=False)
    obj.location = loc
    return _finish(obj, family, material, 0.0, name)


# ---------------------------------------------------------------------------
# model builders (silhouettes readable from a high camera)
# ---------------------------------------------------------------------------

def build_solar_array(family, rng):
    """A tilted panel field: 4 panels in 2 rows on tilted brass rails and slate legs,
    teal cell seams, a live_charge strip along each row's top rail, a junction box."""
    tilt = math.radians(32.0 + rng.uniform(-0.6, 0.6))
    rows = [-0.46, 0.46]          # row centres along Y
    cols = [-0.42, 0.42]          # panel centres along X
    pw, ph, pt = 0.78, 0.52, 0.035
    for ri, ry in enumerate(rows):
        # the row's tilted rail + legs
        box(family, f"rail-{ri}", (1.86, 0.09, 0.09), (0.0, ry, 0.52),
            "pal_brass", bevel=True, rot=(tilt, 0.0, 0.0))
        for cx in (-0.80, 0.80):
            box(family, f"leg-{ri}-{cx:+.2f}", (0.10, 0.10, 0.50),
                (cx + rng.uniform(-0.01, 0.01), ry, 0.25), "pal_slate", bevel=False)
            box(family, f"foot-{ri}-{cx:+.2f}", (0.20, 0.20, 0.05),
                (cx, ry, 0.025), "pal_brass", bevel=False)
        for ci, cx in enumerate(cols):
            box(family, f"panel-{ri}-{ci}", (pw, ph, pt),
                (cx, ry, 0.64), "pal_slate", bevel=True, rot=(tilt, 0.0, 0.0))
            # two cell seams lying ON the tilted panel face: h along the panel's
            # local normal maps to (-h*sin, h*cos) in world (y, z) for a tilt about X
            h = pt / 2.0 + 0.006
            for si in (-0.15, 0.15):
                box(family, f"seam-{ri}-{ci}-{si:+.2f}", (0.030, ph - 0.06, 0.012),
                    (cx + si, ry - h * math.sin(tilt), 0.64 + h * math.cos(tilt)),
                    "pal_teal", rot=(tilt, 0.0, 0.0))
        # the row's live_charge strip, riding the rail's top edge
        box(family, f"live-{ri}", (1.80, 0.055, 0.055), (0.0, ry, 0.585),
            "live_charge", rot=(tilt, 0.0, 0.0))
    # the junction box under the array
    box(family, "junction", (0.34, 0.26, 0.22), (0.62, 0.0, 0.11), "pal_slate", bevel=False)
    box(family, "junction-cap", (0.36, 0.28, 0.03), (0.62, 0.0, 0.235), "pal_brass", bevel=True)


def build_battery_bank(family, rng):
    """Three cabinets on a shared plinth: slate bodies, brass corner posts, teal status
    plates, a glass window on the middle cabinet, a live_charge strip across the top."""
    box(family, "plinth", (2.02, 0.92, 0.12), (0.0, 0.0, 0.06), "pal_brass", bevel=True)
    for i, x in enumerate((-0.62, 0.0, 0.62)):
        w = 0.60
        box(family, f"cabinet-{i}", (w, 0.78, 0.92), (x, 0.0, 0.58), "pal_slate", bevel=True)
        for px in (x - w / 2 + 0.05, x + w / 2 - 0.05):
            for py in (-0.34, 0.34):
                box(family, f"post-{i}-{px:+.2f}-{py}", (0.05, 0.05, 0.94),
                    (px, py, 0.59), "pal_brass", bevel=False)
        box(family, f"plate-{i}", (w - 0.16, 0.30, 0.02), (x, -0.40, 0.74),
            "pal_teal", bevel=False)
        box(family, f"vent-{i}", (0.20, 0.02, 0.16), (x + 0.14, 0.395, 0.52),
            "pal_brass", bevel=False)
    # the middle cabinet's glass window
    box(family, "window", (0.40, 0.03, 0.24), (0.0, 0.395, 0.72), "pal_glass", bevel=True)
    # one live_charge strip across all three cabinets
    box(family, "live", (1.94, 0.07, 0.07), (0.0, 0.0, 1.075), "live_charge", bevel=True)


def build_substation(family, rng):
    """A transformer yard: tank on a pad, brass radiator fins, three bushings, a teal
    coil ring, a live_charge strip on the pad edge."""
    box(family, "pad", (1.62, 1.20, 0.10), (0.0, 0.0, 0.05), "pal_slate", bevel=True)
    box(family, "tank", (1.00, 0.78, 0.62), (-0.06, 0.02, 0.41), "pal_slate", bevel=True)
    for i in range(5):
        box(family, f"fin-{i}", (0.045, 0.72, 0.44),
            (0.56 - i * 0.055, 0.02 + rng.uniform(-0.005, 0.005), 0.44),
            "pal_brass", bevel=False)
    for i, x in enumerate((-0.30, -0.06, 0.18)):
        cylinder(family, f"bushing-{i}", 0.045, 0.46, (x, 0.02, 0.90),
                 "pal_brass", vertices=8, bevel=True)
        box(family, f"bushing-cap-{i}", (0.10, 0.10, 0.05), (x, 0.02, 1.15),
            "pal_teal", bevel=False)
    ring(family, "coil", 0.20, 0.045, (-0.06, 0.42, 0.52), "pal_teal",
         major_seg=8, minor_seg=3, rot=(math.radians(90), 0.0, 0.0))
    box(family, "live", (1.40, 0.06, 0.06), (0.0, -0.50, 0.11), "live_charge", bevel=False)
    for px, py in ((-0.74, -0.50), (0.74, -0.50), (-0.74, 0.50), (0.74, 0.50)):
        box(family, f"fence-{px:+.2f}-{py}", (0.05, 0.05, 0.30), (px, py, 0.25),
            "pal_slate", bevel=False)


def build_power_station(family, rng):
    """The station hall: wide slate body on a plinth, brass trim and door, a glass
    control window, a teal roof edge with a rooftop solar plate, and a brass vent
    stack; a live_charge strip along the front base and the roof edge."""
    box(family, "plinth", (1.92, 1.66, 0.10), (0.0, 0.0, 0.05), "pal_brass", bevel=True)
    box(family, "hall", (1.70, 1.44, 1.02), (0.0, 0.0, 0.61), "pal_slate", bevel=True)
    for px in (-0.82, 0.82):
        for py in (-0.70, 0.70):
            box(family, f"corner-{px:+.2f}-{py:+.2f}", (0.07, 0.07, 1.06),
                (px, py, 0.62), "pal_brass", bevel=False)
    box(family, "roof", (1.86, 1.60, 0.09), (0.0, 0.0, 1.165), "pal_slate", bevel=True)
    box(family, "roof-edge", (1.80, 0.10, 0.10), (0.0, -0.66, 1.24), "pal_teal", bevel=False)
    # the glass control window across the front face
    box(family, "window", (1.20, 0.04, 0.34), (0.0, -0.729, 0.82), "pal_glass", bevel=True)
    box(family, "door", (0.34, 0.04, 0.50), (-0.56, -0.729, 0.35), "pal_brass", bevel=True)
    # the rooftop solar plate (the family's badge), brass-framed
    box(family, "roof-panel", (0.80, 0.56, 0.035), (0.28, 0.10, 1.29),
        "pal_slate", bevel=True, rot=(math.radians(-14.0), 0.0, 0.0))
    box(family, "roof-panel-frame", (0.86, 0.62, 0.02), (0.28, 0.10, 1.245),
        "pal_brass", bevel=True, rot=(math.radians(-14.0), 0.0, 0.0))
    # the vent stack with two collars
    cylinder(family, "stack", 0.09, 0.42, (-0.62, 0.44, 1.42), "pal_brass",
             vertices=8, bevel=False)
    ring(family, "collar-low", 0.115, 0.03, (-0.62, 0.44, 1.28), "pal_brass",
         major_seg=8, minor_seg=3)
    ring(family, "collar-high", 0.10, 0.03, (-0.62, 0.44, 1.56), "pal_brass",
         major_seg=8, minor_seg=3)
    # live charge strips: front base and roof edge
    box(family, "live-base", (1.66, 0.07, 0.07), (0.0, -0.79, 0.105), "live_charge",
        bevel=False)
    box(family, "live-roof", (1.60, 0.06, 0.06), (0.0, 0.72, 1.215), "live_charge",
        bevel=False)


BUILDERS = {
    "solar-array": build_solar_array,
    "battery-bank": build_battery_bank,
    "substation": build_substation,
    "power-station": build_power_station,
}


# ---------------------------------------------------------------------------
# export, preview, measure
# ---------------------------------------------------------------------------

def recentre(family):
    """Ground the model at z=0 and put the pivot at the base centre (x,y centred)."""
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
    """Triangles of the model as exported (modifiers already applied)."""
    total = 0
    for obj in family.model_objects:
        mesh = obj.to_mesh()
        mesh.calc_loop_triangles()
        total += len(mesh.loop_triangles)
        obj.to_mesh_clear()
    return total


def export_glb(family, path):
    """Export only the model objects: GLB, export_apply, +Y up (glTF convention)."""
    if not hasattr(bpy.ops.export_scene, "gltf"):
        import addon_utils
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
    """Warm sun + cool sky fill, shared by every preview of the family."""
    world = bpy.data.worlds[0] if bpy.data.worlds else bpy.data.worlds.new("World")
    scene.world = world
    world.use_nodes = True
    bg = world.node_tree.nodes.get("Background")
    bg.inputs[0].default_value = (0.32, 0.48, 0.80, 1.0)   # cool sky
    bg.inputs[1].default_value = 0.85
    if "Sun" not in bpy.data.objects:
        data = bpy.data.lights.new("Sun", "SUN")
        data.energy = 3.2
        data.color = (1.0, 0.72, 0.45)                      # warm sun
        data.angle = 0.05
        sun = bpy.data.objects.new("Sun", data)
        scene.collection.objects.link(sun)
        sun.rotation_euler = (math.radians(38.0), 0.0, math.radians(35.0))


def add_preview_ground(scene):
    """A ground plane for the previews only - never selected, so never exported."""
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
    """One fixed-angle 512 px Cycles CPU preview: 16 samples, sun + sky."""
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
    """Cycles CPU, 16 samples, 512 px - the brief's preview recipe."""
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
    data = bpy.data.cameras.new("preview-camera")
    data.lens = 45
    data.sensor_fit = "VERTICAL"   # the framing math below uses the vertical fov
    data.sensor_height = 40.0      # wide-enough vertical fov for the family framing
    cam = bpy.data.objects.new("preview-camera", data)
    scene.collection.objects.link(cam)
    return cam


def build_one(name, outdir, seed):
    """Build one model end to end: parts, recentre, GLB, two previews; return the
    printed line's facts (triangles, bounds, bytes)."""
    rng = random.Random(seed)  # the family seed keeps every jitter reproducible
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
    seeds = {name: rng.randrange(1 << 30) for name in BUILDERS}  # one seed per model, from SEED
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


# Blender runs scripts with __name__ == "__main__"; the guard keeps the module
# importable (for measurement scripts) without building anything.
if __name__ == "__main__":
    main()