"""W-world-w4-05 statues & monuments: build the family's 4 Blender models, seeded, headless.

What: one seeded bpy script that builds obelisk, standing-statue, triumphal-arch
and cenotaph for World A's places; for each model it writes
<outdir>/models/statues-<name>.glb (export_apply, +Y up), renders two 512 px
Cycles previews from two fixed angles into <outdir>/previews/, and prints one line
per model with its triangles and bounds. Palette: pal_slate, pal_brass, pal_teal.

Why: the world's 3D library is built, not bought; this script is the reproducible
source of the family (SEED fixed, no randomness across runs), so the Suite's asset
bank can drop the GLBs in with no port work and the row's check.test.mjs can gate
them.

Run: blender -b --factory-startup --python make.py -- <outdir>   (outdir defaults
to this script's folder; models/ and previews/ are written under it).
"""
import math
import os
import random
import sys

import bpy
from mathutils import Vector

SEED = 2612171552172  # the row id: same input, same bytes, every run
PREFIX = "statues-"
TRI_BUDGET = 800  # the brief's per-model triangle ceiling
GLB_MAX_BYTES = 400 * 1024  # the brief's raw GLB size ceiling

# Two fixed preview angles, shared by the whole family.
ANGLE_A = (45.0, 34.0)   # azimuth deg, elevation deg
ANGLE_B = (215.0, 34.0)
PREVIEW_PX = 512
CYCLES_SAMPLES = 16

# The palette, exactly the names the brief fixes (no glass, no live_* here).
PALETTE = {
    "pal_slate": dict(base=(0.16, 0.19, 0.24), metallic=0.0, roughness=0.55),
    "pal_brass": dict(base=(0.78, 0.60, 0.30), metallic=0.80, roughness=0.35),
    "pal_teal": dict(base=(0.10, 0.62, 0.60), metallic=0.0, roughness=0.42),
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
    """Empty objects and meshes so each model starts from the same state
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
    """Set a Principled BSDF input by any of its version names."""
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
    """A low-poly cylinder part (posts, urn body), Bevel 2 segments applied when bevel is True."""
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


def cone(family, name, radius, depth, loc, material, vertices=8, bevel=None, rot=None):
    """A low-poly cone part (obelisk pyramidion, urn lid)."""
    bpy.ops.mesh.primitive_cone_add(vertices=vertices, radius1=radius, radius2=0.0,
                                     depth=depth, end_fill_type="NGON")
    obj = bpy.context.active_object
    if rot is not None:
        obj.rotation_euler = rot
        bpy.ops.object.transform_apply(location=False, rotation=True, scale=False)
    obj.location = loc
    return _finish(obj, family, material, 0.0, name)


def ring(family, name, major, minor, loc, material, major_seg=8, minor_seg=3, rot=None):
    """A small torus ring (collar, band). Cheap at 8x3 and reads as machined."""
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

def build_obelisk(family, rng):
    """A tapering four-sided monument on a square plinth, brass pyramidion cap and
    a teal band around the shaft."""
    # square plinth, bottom on the ground
    box(family, "plinth", (2.2, 2.2, 0.5), (0.0, 0.0, 0.25), "pal_slate", bevel=True)
    # tapering shaft: three stacked sections getting narrower toward the top
    box(family, "shaft-low", (1.4, 1.4, 2.2), (0.0, 0.0, 1.35), "pal_slate", bevel=True)
    box(family, "shaft-mid", (1.05, 1.05, 2.0), (0.0, 0.0, 3.55), "pal_slate", bevel=True)
    box(family, "shaft-high", (0.72, 0.72, 1.8), (0.0, 0.0, 5.25), "pal_slate", bevel=True)
    # teal band at the shaft's base
    ring(family, "band", 0.80, 0.045, (0.0, 0.0, 2.45), "pal_teal",
         major_seg=12, minor_seg=3, rot=(math.radians(90), 0.0, 0.0))
    # brass pyramidion cap on the top section
    cone(family, "pyramidion", 0.62, 1.5, (0.0, 0.0, 6.55), "pal_brass",
         vertices=8, rot=(0.0, 0.0, 0.0))


def build_standing_statue(family, rng):
    """A robed figure on a tall stepped plinth, brass collar and a teal sash."""
    # stepped plinth
    box(family, "plinth-low", (2.0, 1.4, 0.45), (0.0, 0.0, 0.225), "pal_slate", bevel=True)
    box(family, "plinth-high", (1.35, 0.95, 1.0), (0.0, 0.0, 0.725), "pal_slate", bevel=True)
    # figure base
    box(family, "base", (0.75, 0.55, 0.9), (0.0, 0.0, 1.45), "pal_slate", bevel=True)
    # torso
    box(family, "torso", (0.5, 0.35, 1.15), (0.0, 0.0, 2.25), "pal_slate", bevel=True)
    # head
    box(family, "head", (0.34, 0.34, 0.4), (0.0, 0.0, 3.10), "pal_slate", bevel=True)
    # arms
    box(family, "arm-l", (0.12, 0.12, 0.75), (-0.42, 0.0, 2.55), "pal_slate", bevel=False)
    box(family, "arm-r", (0.12, 0.12, 0.75), (0.42, 0.0, 2.55), "pal_slate", bevel=False)
    # legs
    box(family, "leg-l", (0.26, 0.26, 0.95), (-0.13, 0.0, 1.0), "pal_slate", bevel=False)
    box(family, "leg-r", (0.26, 0.26, 0.95), (0.13, 0.0, 1.0), "pal_slate", bevel=False)
    # brass collar at the neck
    ring(family, "collar", 0.20, 0.025, (0.0, 0.0, 2.95), "pal_brass",
         major_seg=10, minor_seg=3, rot=(math.radians(90), 0.0, 0.0))
    # teal sash across the torso
    box(family, "sash", (0.56, 0.045, 0.6), (0.0, 0.20, 2.45), "pal_teal", bevel=False)


def build_triumphal_arch(family, rng):
    """A triumphal arch: two pillars, a lintel and an attic storey, brass trim."""
    # two pillars
    box(family, "pillar-l", (0.75, 0.75, 4.2), (-1.35, 0.0, 2.1), "pal_slate", bevel=True)
    box(family, "pillar-r", (0.75, 0.75, 4.2), (1.35, 0.0, 2.1), "pal_slate", bevel=True)
    # lintel spanning the pillars
    box(family, "lintel", (3.6, 0.85, 0.85), (0.0, 0.0, 4.65), "pal_slate", bevel=True)
    # attic storey above the lintel
    box(family, "attic", (3.9, 1.0, 1.15), (0.0, 0.0, 5.95), "pal_slate", bevel=True)
    # brass trim bands at pillar tops and lintel edges
    box(family, "trim-top-l", (0.83, 0.83, 0.14), (-1.35, 0.0, 4.3), "pal_brass", bevel=False)
    box(family, "trim-top-r", (0.83, 0.83, 0.14), (1.35, 0.0, 4.3), "pal_brass", bevel=False)
    # teal plaque on the attic front face
    box(family, "plaque", (1.6, 0.05, 0.7), (0.0, -0.56, 6.25), "pal_teal", bevel=False)


def build_cenotaph(family, rng):
    """A tomb monument: plinth, sarcophagus with lid, and a brass urn on top."""
    # plinth
    box(family, "plinth", (2.0, 1.5, 0.4), (0.0, 0.0, 0.2), "pal_slate", bevel=True)
    # sarcophagus body
    box(family, "sarcophagus", (1.6, 0.95, 0.55), (0.0, 0.0, 0.75), "pal_slate", bevel=True)
    # sarcophagus lid
    box(family, "lid", (1.72, 1.07, 0.14), (0.0, 0.0, 1.35), "pal_slate", bevel=True)
    # teal plaque on the front face
    box(family, "plaque", (0.9, 0.045, 0.5), (0.0, -0.505, 0.85), "pal_teal", bevel=False)
    # brass urn body on the lid
    cylinder(family, "urn-body", 0.22, 0.5, (0.0, 0.0, 1.95), "pal_brass",
             vertices=10, bevel=False)
    # brass urn neck
    cylinder(family, "urn-neck", 0.14, 0.22, (0.0, 0.0, 2.38), "pal_brass",
             vertices=8, bevel=False)
    # brass urn lid
    cone(family, "urn-lid", 0.16, 0.16, (0.0, 0.0, 2.62), "pal_brass",
         vertices=8)


BUILDERS = {
    "obelisk": build_obelisk,
    "standing-statue": build_standing_statue,
    "triumphal-arch": build_triumphal_arch,
    "cenotaph": build_cenotaph,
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
    bg.inputs[0].default_value = (0.45, 0.60, 0.80, 1.0)   # cool sky fill
    bg.inputs[1].default_value = 0.35
    if "Sun" not in bpy.data.objects:
        data = bpy.data.lights.new("Sun", "SUN")
        data.energy = 4.0
        data.color = (1.00, 0.86, 0.72)                     # warm sun
        data.angle = 0.05
        sun = bpy.data.objects.new("Sun", data)
        scene.collection.objects.link(sun)
        sun.rotation_euler = (0.7, -0.5, 0.4)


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
    # Cycles' seed is int32; keep the family seed's determinism inside range.
    scene.cycles.seed = int(SEED) % 2147483647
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
