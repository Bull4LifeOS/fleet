"""W-world-w4-03 fences: build the family's 4 Blender models, seeded, headless.

What: one seeded bpy script that builds the fences and walls family for World A
- an open picket fence, a solid stone wall, a 90-degree wall corner and a
chainlink boundary. Each model carries the family identity in its silhouette -
slate structure, brass fittings, a teal band - so a place's regions read as
enclosed (defined) instead of blending into each other. For each model it writes
<outdir>/models/fences-<name>.glb (export_apply, +Y up), renders two 512 px
Cycles previews from two fixed angles into <outdir>/previews/, and prints one
line per model with its triangles and bounds.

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

from mathutils import Vector

SEED = 20261217  # the family's seed: same input, same bytes, every run
PREFIX = "fences-"
TRI_BUDGET = 600  # the brief's per-model triangle budget
GLB_MAX_BYTES = 400 * 1024  # the brief's raw GLB size ceiling

# Two fixed preview angles, shared by the whole family.
ANGLE_A = (45.0, 34.0)   # azimuth deg, elevation deg
ANGLE_B = (215.0, 34.0)
PREVIEW_PX = 512
CYCLES_SAMPLES = 16

# The brief fixes the family palette to these three names; the family identity
# is slate structure + brass fittings + a teal band, so every model uses all 3.
PALETTE = {
    "pal_slate": dict(base=(0.16, 0.19, 0.24), metallic=0.0, roughness=0.55),
    "pal_brass": dict(base=(0.78, 0.60, 0.30), metallic=0.8, roughness=0.35),
    "pal_teal": dict(base=(0.10, 0.62, 0.60), metallic=0.0, roughness=0.42),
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


def ring(family, name, major, minor, loc, material, major_seg=6, minor_seg=3, rot=None):
    """A small metal ring: the post finial on top of a fence post."""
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
# family pieces
# ---------------------------------------------------------------------------

def fence_post(family, name, x, y, height, finial=True):
    """A slate post with a brass cap plate and a brass finial ring on top."""
    box(family, name, (0.09, 0.09, height), (x, y, 0.5 * height), "pal_slate")
    box(family, f"{name}-cap", (0.14, 0.14, 0.035), (x, y, height + 0.0175), "pal_brass")
    if finial:
        ring(family, f"{name}-finial", 0.048, 0.015, (x, y, height + 0.05), "pal_brass")


def course_panels(count, shift):
    """One course's panels as (offset in pitches, width fraction) pairs.

    An unshifted course lays `count` panels; a shifted course drops one full
    panel and fills both ends with narrow ones, so no course ever runs past the
    run's ends (a running bond, not a corbel).
    """
    if shift <= 0.0:
        return [(i + 0.5, 0.86) for i in range(count)]
    out = [(i + 1.0, 0.86) for i in range(count - 1)]
    out += [(0.25, 0.40), (count - 0.25, 0.40)]
    return out


def wall_run(family, tag, along, start, length, depth, height, count=4, courses=3,
             plinth=True, coping="cap"):
    """One straight wall run along 'x' or 'y' from start.

    A teal plinth band with a brass top edge, `courses` slate courses of panels
    with a half-panel bond on the middle course, and a beveled brass coping
    course (the family's crisp top edge, named `coping`) with teal seam plates.
    Returns the run's centre so a corner can join two runs.
    """
    axis = 0 if along == "x" else 1
    centre = start + 0.5 * length

    def at(off, z):
        loc = [0.0, 0.0, z]
        loc[axis] = off
        return tuple(loc)

    def span(along_len, cross_len, z):
        # a box that runs along_len along the run and cross_len across it
        d = [cross_len, cross_len, z]
        d[axis] = along_len
        return tuple(d)

    if plinth:
        box(family, f"{tag}-plinth", span(length, depth, 0.10), at(centre, 0.05),
            "pal_teal")
        box(family, f"{tag}-plinth-edge", span(length, depth + 0.03, 0.02),
            at(centre, 0.11), "pal_brass")
    # the middle course is offset half a panel so the wall reads as coursed
    # stone instead of one stacked box
    panel_h = (height - 0.20) / courses
    pitch = length / count
    for ci in range(courses):
        shift = 0.5 if (courses > 1 and ci == courses // 2) else 0.0
        z0 = 0.10 + ci * panel_h
        for i, (off, frac) in enumerate(course_panels(count, shift)):
            box(family, f"{tag}-panel-{ci}-{i}", span(pitch * frac, depth - 0.06,
                                                      panel_h - 0.02),
                at(start + off * pitch, z0 + 0.5 * panel_h), "pal_slate")
    cap_thick = 0.10
    box(family, coping, span(length + 0.02, depth + 0.04, cap_thick),
        at(centre, height - 0.5 * cap_thick), "pal_brass", bevel=True)
    seams = 3 if length >= 2.0 else 2
    for i in range(seams):
        box(family, f"{tag}-seam-{i}", span(0.04, depth + 0.06, cap_thick + 0.02),
            at(start + (i + 1) * length / (seams + 1), height - 0.5 * cap_thick),
            "pal_teal")
    return centre


# ---------------------------------------------------------------------------
# model builders
# ---------------------------------------------------------------------------

def build_picket_fence(family, rng):
    """Open picket fence: two slate posts, brass capping rail and finials,
    two slate mid rails and nine teal pales on a 2 m run."""
    fence_post(family, "post-a", -0.95, 0.0, 1.05)
    fence_post(family, "post-b", 0.95, 0.0, 1.05)
    box(family, "cap", (2.0, 0.055, 0.05), (0.0, 0.0, 1.03), "pal_brass", bevel=True)
    box(family, "rail-high", (2.0, 0.045, 0.045), (0.0, 0.0, 0.74), "pal_slate")
    box(family, "rail-low", (2.0, 0.045, 0.045), (0.0, 0.0, 0.42), "pal_slate")
    for i in range(9):
        x = -0.85 + i * 0.2125
        box(family, f"pale-{i}", (0.05, 0.022, 0.92), (x, 0.0, 0.52), "pal_teal")


def build_stone_wall(family, rng):
    """Solid stone wall: teal plinth band, three coursed slate panel runs and
    a brass coping course (cap) with teal seam plates."""
    wall_run(family, "wall", "x", -1.0, 2.0, 0.36, 1.40, plinth=True)
    box(family, "cap-end-a", (0.06, 0.40, 0.14), (-0.97, 0.0, 1.36), "pal_brass")
    box(family, "cap-end-b", (0.06, 0.40, 0.14), (0.97, 0.0, 1.36), "pal_brass")
    for i, x in enumerate((-0.32, 0.32)):
        box(family, f"tie-{i}", (0.10, 0.05, 0.50), (x, 0.0, 0.86), "pal_brass")


def build_wall_corner(family, rng):
    """Wall corner: the stone-wall language turned 90 degrees around an inner
    pier, so two wall runs join and regions close."""
    box(family, "pier", (0.78, 0.78, 1.42), (0.0, 0.0, 0.71), "pal_slate")
    # each run starts inside the pier (no gap at the joint) and runs 1.5 m out;
    # their copings keep their own names while the pier cap is the family cap
    for tag, along in (("run-a", "x"), ("run-b", "y")):
        wall_run(family, tag, along, 0.34, 1.5, 0.34, 1.42, count=3, courses=2,
                 plinth=True, coping=f"{tag}-cap")
    box(family, "cap", (0.86, 0.86, 0.12), (0.0, 0.0, 1.38), "pal_brass")
    box(family, "pier-band", (0.92, 0.92, 0.06), (0.0, 0.0, 0.72), "pal_teal")
    box(family, "tie-a", (0.10, 0.05, 0.46), (1.75, 0.0, 0.88), "pal_brass")
    box(family, "tie-b", (0.05, 0.10, 0.46), (0.0, 1.75, 0.88), "pal_brass")


def build_chainlink_fence(family, rng):
    """Chainlink boundary: three slate posts with brass caps and tensioners, a
    brass top rail (cap), slate rails and a teal wire weave between them."""
    for i, x in enumerate((-1.2, 0.0, 1.2)):
        cylinder(family, f"post-{i}", 0.05, 1.25, (x, 0.0, 0.625), "pal_slate", vertices=6)
        box(family, f"post-{i}-cap", (0.14, 0.14, 0.035), (x, 0.0, 1.2675), "pal_brass")
        box(family, f"post-{i}-tensioner", (0.07, 0.07, 0.16), (x, 0.0, 0.08), "pal_brass")
    ring(family, "finial", 0.05, 0.016, (0.0, 0.0, 1.30), "pal_brass")
    box(family, "cap", (2.40, 0.05, 0.05), (0.0, 0.0, 1.235), "pal_brass", bevel=True)
    box(family, "rail-mid", (2.40, 0.04, 0.03), (0.0, 0.0, 0.74), "pal_slate")
    box(family, "rail-low", (2.40, 0.04, 0.03), (0.0, 0.0, 0.20), "pal_slate")
    for i in range(9):
        x = -1.15 + i * 0.2875
        box(family, f"mesh-up-{i}", (0.013, 0.013, 1.00), (x, 0.0, 0.65), "pal_teal")
    for i, z in enumerate((0.20, 0.53, 0.86, 1.15)):
        box(family, f"mesh-across-{i}", (2.40, 0.013, 0.013), (0.0, 0.0, z), "pal_teal")
    for i, tilt in enumerate((21.0, -21.0)):
        box(family, f"mesh-diag-{i}", (2.47, 0.013, 0.013), (0.0, 0.0, 0.65),
            "pal_teal", rot=(0.0, 0.0, math.radians(tilt)))


BUILDERS = {
    "picket-fence": build_picket_fence,
    "stone-wall": build_stone_wall,
    "wall-corner": build_wall_corner,
    "chainlink-fence": build_chainlink_fence,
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
        line = (f"model {PREFIX}{name} tris={tris} "
                f"min=({minv.x:.3f},{minv.y:.3f},{minv.z:.3f}) "
                f"max=({maxv.x:.3f},{maxv.y:.3f},{maxv.z:.3f}) bytes={nbytes}")
        lines.append(line)
        log(line)
    log(f"built {len(lines)} model(s) in {outdir}")


if __name__ == "__main__":
    main()