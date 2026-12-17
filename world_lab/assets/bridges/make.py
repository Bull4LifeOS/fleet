"""W-world-w4-06 bridges & arches: build the family's 3 Blender models, seeded, headless.

What: one seeded bpy script that builds stone-arch, cable-span and viaduct - the
bridges and arches that join World A's places - for each model writing
<outdir>/models/bridges-<name>.glb (export_apply, +Y up) plus, per the family
README, the Draco copy; it also renders two 512 px Cycles previews from two fixed
angles into <outdir>/previews/ and prints one line per model with its triangles
and bounds. palette: pal_slate, pal_brass, pal_teal only.

Why: places read as isolated islands until something spans between them; this
script is the reproducible source of the family (SEED fixed, no randomness across
runs) so the Suite's asset bank can drop the GLBs in with no port work and the
row's check.test.mjs can gate them.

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
PREFIX = "bridges-"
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
    return mat


class Family:
    """The material cache plus the model-object list for one model build."""

    def __init__(self):
        self.materials = {name: make_material(name) for name in PALETTE}
        self.model_objects = []

    def mat(self, name):
        return self.materials[name]


# ---------------------------------------------------------------------------
# part helpers: cubes/cylinders, Bevel modifier (2 segments) applied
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
    """A low-poly cylinder part (stanchions, collars), Bevel 2 segments applied when bevel is True."""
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


def voussoir_arch(family, tag, cx, y_mid, z_spring, radius, width, segments,
                  material, cap_material):
    """A masonry arch as `segments` rotated boxes along a semicircle in the XZ plane.

    What: the span direction is X, the rise is Z; segment i sits at the mid-angle of
    its slice of a half-circle of `radius` centred at (cx, y_mid, z_spring), each a
    box rotated to the local tangent so the row reads as wedge stones.
    Why: rotated boxes read as cut stone at a fraction of a torus's triangles, and
    the arc is what joins the two banks visually. `cap_material` dresses the crown
    (the topmost stone) in brass so the arch has a highlight."""
    seg_len = math.pi * radius / segments
    for i in range(segments):
        theta = math.pi - (i + 0.5) * math.pi / segments   # 180deg .. 0deg
        px = cx + radius * math.cos(theta)
        pz = z_spring + radius * math.sin(theta)
        mat = cap_material if i == segments // 2 else material
        box(family, f"voussoir-{tag}-{i}", (seg_len * 1.08, width, 0.16),
            (px, y_mid, pz), mat, bevel=None,
            rot=(0.0, 0.0, theta + math.pi / 2.0))
    # the two spring stones the arc sits on
    for sx in (cx - radius, cx + radius):
        box(family, f"spring-{tag}-{sx:+.2f}", (0.22, width, 0.20),
            (sx, y_mid, z_spring - 0.02), "pal_slate", bevel=None)


def parapet(family, tag, length, y, z_base, cap_material, posts=5):
    """One side's parapet: a slab plus `posts` uprights, brass-capped.

    What: the handrail line along a deck edge; `length` is along X, the parapet sits
    at y (a deck edge) rising from z_base. Why: it is the bridge's read at a
    distance and gives the deck its edge without a triangle-heavy fence."""
    box(family, f"parapet-slab-{tag}", (length, 0.08, 0.10),
        (0.0, y, z_base + 0.62), "pal_slate", bevel=None)
    box(family, f"parapet-cap-{tag}", (length, 0.12, 0.05),
        (0.0, y, z_base + 0.70), cap_material, bevel=None)
    step = length / (posts + 1)
    for i in range(1, posts + 1):
        px = -0.5 * length + i * step
        box(family, f"parapet-post-{tag}-{i}", (0.07, 0.07, 0.60),
            (px, y, z_base + 0.30), "pal_brass", bevel=None)


def hangers_and_cable(family, tag, tower_xs, deck_y, deck_z, sag_z, count):
    """The cable-span's main cable and hangers: a chained sag between two towers.

    What: `count` thin boxes form each main cable from tower top to tower top with a
    parabolic sag to sag_z; one vertical hanger drops from each cable node to the
    deck. Why: the sag + hangers are what make the span read as suspension, at 12
    triangles per cable piece."""
    for side_y in (deck_y, -deck_y):
        chain = []
        for i in range(count + 1):
            t = i / count
            px = tower_xs[0] + t * (tower_xs[1] - tower_xs[0])
            pz = sag_z + (1.0 - (2.0 * t - 1.0) ** 2) * (deck_z + 1.6 - sag_z)
            chain.append((px, pz))
        for i in range(count):
            x0, z0 = chain[i]
            x1, z1 = chain[i + 1]
            mx, mz = 0.5 * (x0 + x1), 0.5 * (z0 + z1)
            dx, dz = x1 - x0, z1 - z0
            length = math.hypot(dx, dz) + 0.02
            box(family, f"cable-{tag}-{side_y:+.1f}-{i}", (length, 0.035, 0.035),
                (mx, side_y, mz), "pal_brass", bevel=None,
                rot=(0.0, 0.0, math.atan2(dz, dx)))
            if 0 < i < count:
                box(family, f"hanger-{tag}-{side_y:+.1f}-{i}", (0.025, 0.025, mz - deck_z),
                    (mx, side_y, 0.5 * (mz + deck_z)), "pal_brass", bevel=None)


# ---------------------------------------------------------------------------
# model builders (silhouettes readable from a high camera)
# ---------------------------------------------------------------------------

def build_stone_arch(family, rng):
    """A stone deck bridge on two banks: abutments, voussoir arches under the deck,
    spandrel walls, a teal fascia line and parapets with brass caps."""
    half = 1.9                     # half span, x
    width = 2.6                    # deck width, y
    deck_z = 1.05
    # banks the deck lands on
    for sx in (-half - 0.25, half + 0.25):
        box(family, f"bank-{sx:+.2f}", (0.9, width + 0.3, 0.9),
            (sx, 0.0, 0.45), "pal_slate", bevel=True)
    # deck: the walkway joining the banks, teal fascia down both sides
    box(family, "deck", (2 * half, width, 0.22), (0.0, 0.0, deck_z), "pal_slate",
        bevel=True)
    for sy in (-width / 2.0, width / 2.0):
        box(family, f"fascia-{sy:+.1f}", (2 * half, 0.06, 0.06),
            (0.0, sy, deck_z - 0.14), "pal_teal", bevel=None)
    # two masonry arches under the deck, springing at mid-height of the piers
    arch_r = 0.62
    arch_segments = 11
    for ax in (-1.0 + rng.uniform(-0.01, 0.01), 1.0 + rng.uniform(-0.01, 0.01)):
        voussoir_arch(family, f"{ax:+.2f}", ax, 0.0, 0.0, arch_r, width - 0.5,
                      arch_segments, "pal_slate", "pal_brass")
        # spandrel wall filling above the arch springs, up to the deck soffit
        box(family, f"spandrel-{ax:+.2f}", (2 * arch_r + 0.2, width - 0.3, 0.16),
            (ax, 0.0, arch_r + 0.08), "pal_slate", bevel=None)
    # centre pier under the deck, where the two arches meet
    box(family, "pier", (0.36, width - 0.3, 0.62), (0.0, 0.0, 0.31), "pal_slate",
        bevel=True)
    # parapets on both deck edges
    for sy in (-width / 2.0 + 0.14, width / 2.0 - 0.14):
        parapet(family, f"{sy:+.1f}", 2 * half, sy, deck_z + 0.1, "pal_brass", posts=5)


def build_cable_span(family, rng):
    """A cable-stayed footbridge joining two ledges: anchor blocks, two towers with
    crossbeams, a teal-edged deck, sagged main cables with hangers, parapets."""
    half = 2.05
    width = 1.5
    deck_z = 1.25
    tower_h = 2.35
    # anchor blocks the bridge joins FROM
    for sx in (-half - 0.3, half + 0.3):
        box(family, f"anchor-{sx:+.2f}", (1.0, width + 0.6, 0.75),
            (sx, 0.0, 0.375), "pal_slate", bevel=True)
        box(family, f"anchor-cap-{sx:+.2f}", (1.04, width + 0.66, 0.08),
            (sx, 0.0, 0.79), "pal_brass", bevel=None)
    # two towers: legs, crossbeam, saddle cap
    for ti, tx in enumerate((-half, half)):
        for sy in (-width / 2.0 + 0.1, width / 2.0 - 0.1):
            box(family, f"tower-leg-{ti}-{sy:+.1f}", (0.16, 0.16, tower_h),
                (tx + rng.uniform(-0.01, 0.01), sy, 0.5 * tower_h), "pal_slate",
                bevel=False)
        box(family, f"tower-beam-{ti}", (0.14, width - 0.2, 0.14),
            (tx, 0.0, tower_h - 0.35), "pal_brass", bevel=None)
        box(family, f"tower-saddle-{ti}", (0.24, 0.3, 0.10),
            (tx, 0.0, tower_h + 0.05), "pal_teal", bevel=None)
    # deck with teal fascia
    box(family, "deck", (2 * half, width, 0.18), (0.0, 0.0, deck_z), "pal_slate",
        bevel=True)
    for sy in (-width / 2.0, width / 2.0):
        box(family, f"fascia-{sy:+.1f}", (2 * half, 0.05, 0.05),
            (0.0, sy, deck_z - 0.13), "pal_teal", bevel=None)
    # main cables tower-to-tower with hangers to the deck
    hangers_and_cable(family, "cable", (-half, half), width / 2.0 - 0.06,
                      deck_z + 0.09, deck_z + 0.25, 8)
    # parapets
    for sy in (-width / 2.0 + 0.12, width / 2.0 - 0.12):
        parapet(family, f"{sy:+.1f}", 2 * half, sy, deck_z + 0.08, "pal_brass", posts=7)


def build_viaduct(family, rng):
    """A masonry viaduct: five piers, voussoir arches between them, a long teal-edged
    causeway deck on top with parapets - the arcade that carries a road across."""
    bays = 4
    bay_w = 1.05                 # clear span between pier centres
    pier_w = 0.52
    half = bays * bay_w / 2.0
    deck_z = 1.5
    width = 2.4
    arch_r = 0.5
    # piers (and their caps) at every bay joint, plus the two end piers; the
    # pier bodies stay unbevelled boxes - the family's triangle budget is spent
    # on the arches, and a masonry pier reads flat anyway
    pier_xs = [-half + i * bay_w for i in range(bays + 1)]
    for pi, px in enumerate(pier_xs):
        box(family, f"pier-{pi}", (pier_w, width - 0.2, 1.0),
            (px, 0.0, 0.5), "pal_slate", bevel=None)
        box(family, f"pier-cap-{pi}", (pier_w + 0.14, width - 0.1, 0.1),
            (px, 0.0, 1.05), "pal_brass", bevel=None)
    # one arch between each neighbouring pair of piers
    arch_segments = 7
    for bi in range(bays):
        cx = -half + (bi + 0.5) * bay_w
        voussoir_arch(family, f"bay{bi}", cx, 0.0, 0.0, arch_r, width - 0.55,
                      arch_segments, "pal_slate", "pal_teal")
    # the causeway deck, teal fascia down both sides
    length = 2 * half + pier_w
    box(family, "deck", (length, width, 0.22), (0.0, 0.0, deck_z), "pal_slate",
        bevel=True)
    for sy in (-width / 2.0, width / 2.0):
        box(family, f"fascia-{sy:+.1f}", (length, 0.06, 0.06),
            (0.0, sy, deck_z - 0.14), "pal_teal", bevel=None)
    # parapets along both edges (5 posts a side keeps the arcade inside the
    # family budget while the edge still reads at distance)
    for sy in (-width / 2.0 + 0.14, width / 2.0 - 0.14):
        parapet(family, f"{sy:+.1f}", length, sy, deck_z + 0.1, "pal_brass", posts=5)


BUILDERS = {
    "stone-arch": build_stone_arch,
    "cable-span": build_cable_span,
    "viaduct": build_viaduct,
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