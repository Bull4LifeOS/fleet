"""W-world-w4-11 planters & shrubbery: build the family's 6 Blender models, seeded, headless.

What: six planter and shrub models for World A's props - trough, urn, pot,
wall-box, shrub-clump, topiary. Each is built by the seeded functions below,
exported as one GLB (export_apply=True, +Y up) and rendered as two 512 px Cycles
CPU previews from two fixed angles (warm sun over a cool sky).

Why: World A's admin-rated look is 1/10 because props read as bare primitives;
a planters/shrubbery family with real silhouettes, palette materials and a
checked contract is what the world draws from.

Run: blender -b --factory-startup --python world_lab/assets/planters/make.py -- <outdir>   (outdir
defaults to this file's folder). The Draco copies are a separate pinned step:
npx --yes @gltf-transform/cli@4.5.1 draco in out --quantize-color 12
"""
import math
import os
import random
import sys

from mathutils import Vector

SEED = 20261217
PREFIX = "planters-"
TRI_BUDGET = 500
GLB_MAX_BYTES = 400 * 1024

ANGLE_A = (45.0, 34.0)
ANGLE_B = (215.0, 34.0)
PREVIEW_PX = 512
CYCLES_SAMPLES = 16

PALETTE = {
    "pal_slate": dict(base=(0.16, 0.19, 0.24), metallic=0.0, roughness=0.55),
    "pal_brass": dict(base=(0.78, 0.60, 0.30), metallic=0.8, roughness=0.35),
    "pal_teal": dict(base=(0.10, 0.62, 0.60), metallic=0.0, roughness=0.42),
    "pal_glass": dict(base=(0.62, 0.80, 0.94), metallic=0.0, roughness=0.12,
                      transmission=0.6, ior=1.45),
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
    return mat


class Family:
    def __init__(self):
        import bpy
        self.materials = {name: make_material(name) for name in PALETTE}
        self.model_objects = []

    def mat(self, name):
        return self.materials[name]


def _finish(obj, family, material, bevel_width, name, smooth=False):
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
    bpy.context.view_layer.objects.active = obj
    obj.select_set(True)
    if smooth:
        bpy.ops.object.shade_smooth()
    else:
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


def cylinder(family, name, radius, depth, loc, material, vertices=5, bevel=None, rot=None):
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
    import bpy
    bpy.ops.mesh.primitive_torus_add(major_radius=major, minor_radius=minor,
                                     major_segments=major_seg, minor_segments=minor_seg)
    obj = bpy.context.active_object
    if rot is not None:
        obj.rotation_euler = rot
        bpy.ops.object.transform_apply(location=False, rotation=True, scale=False)
    obj.location = loc
    return _finish(obj, family, material, 0.0, name)


def blob(family, name, dims, loc, material, vertices=8, rings=4, rot=None):
    """A squashed UV sphere: the shrubbery leaf mass. Smooth-shaded, bevelled
    never - leaf clumps read as volumes, not faceted boxes."""
    import bpy
    bpy.ops.mesh.primitive_uv_sphere_add(radius=1.0, segments=vertices, ring_count=rings)
    obj = bpy.context.active_object
    obj.dimensions = dims
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    if rot is not None:
        obj.rotation_euler = rot
        bpy.ops.object.transform_apply(location=False, rotation=True, scale=False)
    obj.location = loc
    return _finish(obj, family, material, 0.0, name, smooth=True)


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
    """Export only the model objects: GLB, export_apply, +Y up (glTF convention)."""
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
    """Warm sun + cool sky fill: the fixed preview light of the whole asset wave."""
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


def build_trough(family, rng):
    """Rectangular trough on brass feet with a clipped hedge on top."""
    box(family, "trough-body", (1.10, 0.36, 0.30), (0.0, 0.0, 0.21), "pal_slate", bevel=True)
    box(family, "trough-rim", (1.14, 0.40, 0.07), (0.0, 0.0, 0.375), "pal_brass", bevel=True)
    for sx in (-1, 1):
        box(family, f"trough-foot{sx}", (0.08, 0.34, 0.06), (0.44 * sx, 0.0, 0.03),
            "pal_brass", bevel=False)
        box(family, f"trough-strap{sx}", (0.05, 0.34, 0.20), (0.52 * sx, 0.0, 0.23),
            "pal_brass", bevel=False)
    hedge = ((0.62, 0.30, 0.22, 0.0), (0.40, 0.30, 0.18, -0.18), (0.36, 0.26, 0.16, 0.24))
    for i, (dx, dy, dz, x) in enumerate(hedge):
        blob(family, f"trough-hedge{i}", (dx, dy, dz),
             (x + rng.uniform(-0.01, 0.01), rng.uniform(-0.01, 0.01),
              0.48 + i * 0.055 + rng.uniform(-0.01, 0.01)),
             "pal_teal", rot=(rng.uniform(-0.6, 0.6), rng.uniform(-0.6, 0.6), 0.0))


def build_urn(family, rng):
    """Classical urn: foot, swelling body, neck, brass band and rim, one shrub."""
    cylinder(family, "urn-foot", 0.15, 0.07, (0.0, 0.0, 0.035), "pal_slate",
             vertices=8, bevel=False)
    cylinder(family, "urn-body", 0.24, 0.42, (0.0, 0.0, 0.295), "pal_slate",
             vertices=12, bevel=True)
    cylinder(family, "urn-neck", 0.14, 0.10, (0.0, 0.0, 0.545), "pal_slate",
             vertices=8, bevel=False)
    cylinder(family, "urn-rim", 0.16, 0.05, (0.0, 0.0, 0.595), "pal_brass",
             vertices=10, bevel=False)
    ring(family, "urn-band", 0.245, 0.018, (0.0, 0.0, 0.34), "pal_brass")
    blob(family, "urn-shrub0", (0.34, 0.34, 0.26), (0.0, 0.0, 0.72), "pal_teal")
    blob(family, "urn-shrub1", (0.22, 0.22, 0.16),
         (0.12 + rng.uniform(-0.01, 0.01), -0.05, 0.82 + rng.uniform(-0.01, 0.01)),
         "pal_teal")


def build_pot(family, rng):
    """Glass pot with a brass rim: a bush inside reads through the wall."""
    cylinder(family, "pot-body", 0.24, 0.40, (0.0, 0.0, 0.20), "pal_glass",
             vertices=12, bevel=True)
    cylinder(family, "pot-footring", 0.20, 0.05, (0.0, 0.0, 0.025), "pal_brass",
             vertices=10, bevel=False)
    cylinder(family, "pot-rim", 0.26, 0.05, (0.0, 0.0, 0.415), "pal_brass",
             vertices=12, bevel=False)
    blob(family, "pot-bush0", (0.34, 0.34, 0.28), (0.0, 0.0, 0.55), "pal_teal")
    blob(family, "pot-bush1", (0.22, 0.22, 0.18),
         (-0.11, 0.08, 0.50 + rng.uniform(-0.01, 0.01)), "pal_teal")
    blob(family, "pot-bush2", (0.18, 0.18, 0.14),
         (0.10, -0.09, 0.49 + rng.uniform(-0.01, 0.01)), "pal_teal")


def build_wall_box(family, rng):
    """Wall-mounted window box, brass brackets, foliage trailing over the lip."""
    box(family, "wallbox-body", (0.70, 0.26, 0.24), (0.0, 0.0, 0.12), "pal_slate", bevel=True)
    box(family, "wallbox-lip", (0.74, 0.06, 0.05), (0.0, -0.10, 0.245), "pal_brass",
        bevel=True)
    for sx in (-1, 1):
        box(family, f"wallbox-bracket{sx}", (0.05, 0.05, 0.34), (0.26 * sx, 0.08, 0.12),
            "pal_brass", bevel=False)
    blob(family, "wallbox-foliage0", (0.56, 0.26, 0.20), (0.0, 0.0, 0.34), "pal_teal")
    blob(family, "wallbox-foliage1", (0.40, 0.24, 0.16),
         (-0.14, -0.03, 0.44 + rng.uniform(-0.01, 0.01)), "pal_teal",
         rot=(0.0, rng.uniform(-0.6, 0.6), rng.uniform(-0.6, 0.6)))
    blob(family, "wallbox-foliage2", (0.30, 0.22, 0.14),
         (0.20, -0.02, 0.30), "pal_teal")


def build_shrub_clump(family, rng):
    """Pure shrubbery, no planter: a clump of teal masses with slate stones."""
    clumps = ((0.40, 0.40, 0.34, 0.0, 0.0), (0.26, 0.26, 0.24, 0.20, 0.12),
              (0.24, 0.24, 0.22, -0.18, 0.14), (0.22, 0.22, 0.18, 0.06, -0.22))
    for i, (dx, dy, dz, x, y) in enumerate(clumps):
        blob(family, f"clump-mass{i}", (dx, dy, dz),
             (x + rng.uniform(-0.01, 0.01), y + rng.uniform(-0.01, 0.01),
              0.17 + i * 0.07 + rng.uniform(-0.01, 0.01)),
             "pal_teal")
    for i, x in enumerate((-0.26, 0.28)):
        cylinder(family, f"clump-stone{i}", 0.07, 0.10, (x, -0.16, 0.05), "pal_slate",
                 vertices=6, bevel=False)


def build_topiary(family, rng):
    """Topiary: a clipped ball on a stem in a slate pot with a brass rim."""
    cylinder(family, "topiary-pot", 0.22, 0.36, (0.0, 0.0, 0.18), "pal_slate",
             vertices=12, bevel=True)
    ring(family, "topiary-rim", 0.225, 0.02, (0.0, 0.0, 0.365), "pal_brass")
    cylinder(family, "topiary-stem", 0.035, 0.30, (0.0, 0.0, 0.51), "pal_teal",
             vertices=6, bevel=False)
    blob(family, "topiary-ball", (0.36, 0.36, 0.36), (0.0, 0.0, 0.83), "pal_teal",
         vertices=8, rings=4)
    blob(family, "topiary-puff", (0.16, 0.16, 0.12),
         (0.16 + rng.uniform(-0.01, 0.01), 0.10, 0.72 + rng.uniform(-0.01, 0.01)),
         "pal_teal")


BUILDERS = {
    "trough": build_trough,
    "urn": build_urn,
    "pot": build_pot,
    "wall-box": build_wall_box,
    "shrub-clump": build_shrub_clump,
    "topiary": build_topiary,
}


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