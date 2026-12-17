"""W-world-w3-03 hangars: build the family's 3 Blender models, seeded, headless.

What: one seeded bpy script that builds small, medium and large hangar bays for
World A's free fleet. Each model carries open doors with a lit interior, a
ribbed roof, panel seams and bay lights named live_busy that a live reading
drives. For each model it writes <outdir>/models/hangars-<size>.glb
(export_apply, +Y up), renders two 512 px Cycles previews from two fixed angles
into <outdir>/previews/, and prints one line per model with its triangles and
bounds. Palette: pal_slate, pal_brass, pal_teal, pal_glass, live_busy
(emissive, strength 2 - a live reading drives it).

Why: the world's 3D library is built, not bought; this script is the
reproducible source of the family (SEED fixed, same bytes every run), so the
Suite's asset bank can drop the GLBs in with no port work and the row's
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
PREFIX = "hangars-"
TRI_BUDGET = 2000  # the brief's per-model triangle budget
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
    "live_busy": dict(base=(0.05, 0.14, 0.13), metallic=0.0, roughness=0.5,
                      emission=(1.0, 0.85, 0.65), emission_strength=2.0),
}

SIZES = {
    "small":  dict(footprint=(6.0, 6.0), height=4.4, bays=1, ribs=4, lights=2),
    "medium": dict(footprint=(10.0, 10.0), height=6.6, bays=2, ribs=6, lights=4),
    "large":  dict(footprint=(16.0, 16.0), height=9.4, bays=3, ribs=8, lights=6),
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
    # flat-shaded faces: hard-surface look, panel seams read between separate boxes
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


# ---------------------------------------------------------------------------
# model builders
# ---------------------------------------------------------------------------

def _door_parts(family, cx, door_w, door_h, wall_t, fy, i):
    """One open double door in the front wall: brass frame, two swung panels,
    a transom light. Panels rotate outward around their outer edge so the
    lit interior reads through the opening."""
    # frame: lintel above the opening, sill at the floor, jambs at the sides
    box(family, f"door-lintel-{i}", (door_w + 0.30, 0.18, 0.40),
        (cx, -fy - 0.09, door_h + 0.20), "pal_brass")
    box(family, f"door-sill-{i}", (door_w + 0.30, 0.18, 0.14),
        (cx, -fy - 0.09, 0.07), "pal_brass")
    box(family, f"door-jamb-l-{i}", (0.14, 0.34, door_h),
        (cx - door_w / 2 - 0.07, -fy - 0.17, door_h / 2), "pal_brass")
    box(family, f"door-jamb-r-{i}", (0.14, 0.34, door_h),
        (cx + door_w / 2 + 0.07, -fy - 0.17, door_h / 2), "pal_brass")
    # panels: swing outward (toward -y and clear of the opening)
    box(family, f"door-panel-l-{i}", (0.12, door_w / 2, door_h),
        (cx - door_w / 2 - 0.22, -fy - 0.22, door_h / 2), "pal_brass",
        rot=(0.0, 0.0, math.radians(60.0)))
    box(family, f"door-panel-r-{i}", (0.12, door_w / 2, door_h),
        (cx + door_w / 2 + 0.22, -fy - 0.22, door_h / 2), "pal_brass",
        rot=(0.0, 0.0, math.radians(-60.0)))
    # transom light above the opening
    box(family, f"door-transom-{i}", (door_w - 0.60, 0.12, 0.55),
        (cx, -fy - 0.095, door_h + 0.42), "pal_glass", bevel=False)


def _wall(family, name, dims, loc, material):
    box(family, name, dims, loc, material, bevel=False)


def build_hangar(family, name, spec, rng):
    """One hangar bay: slate shell, brass frame and trim, open brass doors
    looking into a lit interior, ribbed slate roof, live_busy bay lights."""
    fx, fy = spec["footprint"]
    h = spec["height"]
    bays = spec["bays"]
    ribs = spec["ribs"]
    nlights = spec["lights"]
    pitch = fx / bays
    door_h = h * 0.80
    door_w = min(4.6, pitch * 0.70)
    wall_t = 0.18
    plinth_h = 0.28
    roof_t = 0.40

    # plinth at ground level
    box(family, "plinth", (fx, fy, plinth_h), (0.0, 0.0, plinth_h / 2),
        "pal_slate", bevel=True)

    # walls around the footprint; the front wall splits around each door opening
    box(family, "wall-back", (fx, wall_t, h), (0.0, fy - wall_t / 2, h / 2),
        "pal_slate")
    box(family, "wall-left", (wall_t, fy, h), (-fx + wall_t / 2, 0.0, h / 2),
        "pal_slate")
    box(family, "wall-right", (wall_t, fy, h), (fx - wall_t / 2, 0.0, h / 2),
        "pal_slate")
    prev_end = -fx
    for i in range(bays):
        cx = -fx + (i + 0.5) * pitch
        open_start = cx - door_w / 2
        if open_start > prev_end + 0.01:
            _wall(family, f"wall-front-{i}",
                  (open_start - prev_end, wall_t, h),
                  ((prev_end + open_start) / 2, -fy - wall_t / 2, h / 2),
                  "pal_slate")
        _door_parts(family, cx, door_w, door_h, wall_t, fy, i)
        prev_end = cx + door_w / 2
    if fx > prev_end + 0.01:
        _wall(family, f"wall-front-{bays}",
              (fx - prev_end, wall_t, h),
              ((prev_end + fx) / 2, -fy - wall_t / 2, h / 2), "pal_slate")

    # corner columns read as structure against the shell
    for cx in (-fx + 0.45, fx - 0.45):
        for cy in (-fy + 0.45, fy - 0.45):
            box(family, f"column-{cx:.1f}-{cy:.1f}", (0.55, 0.55, h),
                (cx, cy, h / 2), "pal_brass", bevel=True)

    # panel seams: horizontal trim on each wall face where it reads
    box(family, "seam-back", (fx - 1.2, 0.14, 0.10),
        (0.0, fy - wall_t - 0.07, h * 0.62), "pal_teal")
    box(family, "seam-left", (0.14, fy - 1.2, 0.10),
        (-fx - wall_t - 0.07, 0.0, h * 0.62), "pal_teal")
    box(family, "seam-right", (0.14, fy - 1.2, 0.10),
        (fx + wall_t + 0.07, 0.0, h * 0.62), "pal_teal")
    for i in range(bays):
        cx = -fx + (i + 0.5) * pitch
        box(family, f"seam-front-{i}", (door_w - 0.6, 0.14, 0.10),
            (cx, -fy - wall_t - 0.07, h * 0.62), "pal_teal")

    # side windows on the side walls
    box(family, "window-left", (0.14, 0.9, 1.4),
        (-fx + wall_t / 2 + 0.07, fy * 0.45, h * 0.42), "pal_glass")
    box(family, "window-right", (0.14, 0.9, 1.4),
        (fx - wall_t / 2 - 0.07, -fy * 0.45, h * 0.42), "pal_glass")

    # lit interior: back wall and floor read through the open doors
    box(family, "interior-back", (fx - 1.4, 0.10, h - 0.7),
        (0.0, fy - 0.14, (h - 0.7) / 2), "pal_slate")
    # an emissive strip on the interior back wall: the lit interior reads
    # through the open doors from both fixed preview angles
    box(family, "live_busy-strip", (fx - 2.4, 0.08, 0.16),
        (0.0, fy - 0.34, h * 0.45), "live_busy")

    # ribbed roof: a slab overhanging the shell with ribs across its width
    box(family, "roof", (fx + 1.0, fy + 1.0, roof_t),
        (0.0, 0.0, h + roof_t / 2), "pal_slate", bevel=True)
    if ribs > 1:
        span = fx - 1.2
        step = span / (ribs - 1)
        for i in range(ribs):
            rx = -fx + 0.6 + i * step
            box(family, f"roof-rib-{i}", (0.16, fy + 1.2, 0.14),
                (rx, 0.0, h + roof_t + 0.07), "pal_slate")
    else:
        box(family, "roof-rib-0", (0.16, fy + 1.2, 0.14),
            (0.0, 0.0, h + roof_t + 0.07), "pal_slate")
    # fascia trim at the roof edge
    box(family, "fascia-front", (fx + 1.0, 0.18, 0.22),
        (0.0, -(fy + 1.0) + 0.09, h + roof_t + 0.11), "pal_brass")
    box(family, "fascia-back", (fx + 1.0, 0.18, 0.22),
        (0.0, (fy + 1.0) - 0.09, h + roof_t + 0.11), "pal_brass")
    box(family, "fascia-left", (0.18, fy + 1.0, 0.22),
        (-(fx + 1.0) + 0.09, 0.0, h + roof_t + 0.11), "pal_brass")
    box(family, "fascia-right", (0.18, fy + 1.0, 0.22),
        ((fx + 1.0) - 0.09, 0.0, h + roof_t + 0.11), "pal_brass")

    # bay lights: emissive boxes under the roof, a live reading drives them
    for i in range(nlights):
        if nlights > 1:
            lx = -fx + 1.2 + i * ((fx - 2.4) / (nlights - 1))
        else:
            lx = 0.0
        ly = fy * 0.35 if i % 2 == 0 else -fy * 0.35
        tag = "live_busy" if i == 0 else f"live_busy-{i + 2}"
        box(family, tag, (0.7, 0.7, 0.14),
            (lx, ly, h - 0.42), "live_busy")


BUILDERS = {name: (lambda n: lambda family, rng: build_hangar(family, n, SIZES[n], rng))(name)
            for name in SIZES}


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
    import bpy
    total = 0
    depsgraph = bpy.context.evaluated_depsgraph_get()
    for obj in family.model_objects:
        me = obj.evaluated_get(depsgraph).to_mesh()
        me.calc_loop_triangles()
        total += len(me.loop_triangles)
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
    bg.inputs[0].default_value = (0.32, 0.48, 0.80, 1.0)  # cool sky fill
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
