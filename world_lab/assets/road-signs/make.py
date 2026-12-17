"""W-world-w4-01 road-signs: build the family's 4 Blender models, seeded, headless.

What: one seeded bpy script that builds the road-sign and name-plate family for
World A's places: a direction blade, a warning triangle, a milestone name plate
and a street name plate. Each carries an empty flat face named live_label that
the Suite will paint with a text texture later, so a place's name can be read.
For each model it writes <outdir>/models/road-signs-<name>.glb (export_apply,
+Y up), renders two 512 px Cycles previews from two fixed angles into
<outdir>/previews/, and prints one line per model with its triangles and bounds.
Palette: pal_slate, pal_brass, pal_teal, pal_glass, live_label.

Why: the world's 3D library is built, not bought; this script is the reproducible
source of the family (SEED fixed, no randomness across runs), so the Suite's asset
bank can drop the GLBs in with no port work and the row's check.test.mjs can gate
them.

Run: blender -b --factory-startup --python make.py -- <outdir>   (outdir defaults to
this script's folder; models/ and previews/ are written under it).
"""
import math
import os
import random
import sys

from mathutils import Vector

SEED = 20261217  # the family's seed: same input, same bytes, every run
PREFIX = "road-signs-"
TRI_BUDGET = 400  # the brief's per-model triangle budget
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
    "live_label": dict(base=(0.05, 0.14, 0.13), metallic=0.0, roughness=0.5,
                       emission=(0.25, 0.95, 0.85), emission_strength=2.0),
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


def triangle_plate(family, name, size, depth, loc, material, rot=None):
    """A triangular sign plate: an apex-up prism `size` around, `depth` thick.

    What: a 3-sided sign plate built from its own mesh data, with the apex up
    (+Z) and the thickness along Y, so the panel and its border face the camera
    exactly like the box-built signs in this family.

    Why: a 3-vertex cylinder would need an Euler that is easy to get wrong and
    hard to read (Blender's 3-gon starts at angle 0, so it points sideways), and
    this family's whole point is a readable road-sign silhouette. Six vertices
    and five faces (2 caps + 3 sides = 8 triangles) is also the cheapest way to
    spend the 400-triangle budget. Face winding is counter-clockwise seen from
    outside, so the caps carry the right normals for Cycles.
    """
    import bpy
    from mathutils import Vector
    apex = float(size)
    half = 0.5 * float(depth)
    arm = apex * 0.8660254037844386  # sqrt(3)/2: equilateral, apex to base 1.5*apex
    # 0,1,2 on +Y (the front face), 3,4,5 on -Y, 0/3 the apex, 1/4 left, 2/5 right
    verts = [
        (0.0, half, apex), (-arm, half, -0.5 * apex), (arm, half, -0.5 * apex),
        (0.0, -half, apex), (-arm, -half, -0.5 * apex), (arm, -half, -0.5 * apex),
    ]
    faces = [(0, 2, 1), (3, 4, 5), (0, 1, 4, 3), (2, 0, 3, 5), (1, 2, 5, 4)]
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(verts, [], faces)
    mesh.update()
    obj = bpy.data.objects.new(name, mesh)
    bpy.context.scene.collection.objects.link(obj)
    obj.location = Vector(loc)
    return _finish(obj, family, material, 0.0, name)


# ---------------------------------------------------------------------------
# model builders
# ---------------------------------------------------------------------------

def build_directional(family, rng):
    """Road direction blade: post, arrow chevrons, a glass cover and a name plate.

    Everything that reads from the front of the blade sits proud of the +Y face
    (the blade is 0.07 thick, so +Y is at 0.035); a part buried inside the panel
    would never show in the GLB.
    """
    box(family, "base", (0.52, 0.52, 0.10), (0.0, 0.0, 0.05), "pal_brass", bevel=True)
    box(family, "base-step", (0.36, 0.36, 0.06), (0.0, 0.0, 0.13), "pal_slate", bevel=False)
    cylinder(family, "post", 0.055, 2.30, (0.0, 0.0, 1.21), "pal_slate", vertices=6, bevel=False)
    ring(family, "collar", 0.085, 0.030, (0.0, 0.0, 2.36), "pal_brass", major_seg=8, minor_seg=3)
    box(family, "blade", (1.50, 0.07, 0.50), (0.0, 0.0, 2.60), "pal_slate", bevel=True)
    box(family, "blade-cap", (1.30, 0.09, 0.05), (0.0, 0.0, 2.885), "pal_brass", bevel=False)
    box(family, "arrow-stem", (1.04, 0.04, 0.07), (0.0, 0.045, 2.68), "pal_brass", bevel=False)
    box(family, "arrow-left", (0.34, 0.04, 0.13), (0.42, 0.045, 2.68), "pal_brass", bevel=False)
    box(family, "arrow-right", (0.34, 0.04, 0.13), (-0.42, 0.045, 2.68), "pal_brass", bevel=False)
    box(family, "live_label", (1.16, 0.02, 0.22), (0.0, 0.045, 2.48), "live_label", bevel=False)
    box(family, "lens", (1.16, 0.012, 0.22), (0.0, 0.061, 2.48), "pal_glass", bevel=False)


def build_warning_triangle(family, rng):
    """Triangular warning sign: brass border, slate panel, chevron, name strip.

    The 3-gon prism's apex points up and its thickness runs along Y, so the
    panel faces the camera at azimuth 45 just like the box-built signs.
    """
    box(family, "base", (0.54, 0.54, 0.10), (0.0, 0.0, 0.05), "pal_brass", bevel=True)
    cylinder(family, "post", 0.050, 1.70, (0.0, 0.0, 0.90), "pal_slate", vertices=6, bevel=False)
    box(family, "gusset", (0.32, 0.14, 0.30), (0.0, -0.04, 1.78), "pal_slate", bevel=False)
    box(family, "name-strip", (0.44, 0.05, 0.14), (0.0, 0.0, 1.48), "pal_slate", bevel=False)
    box(family, "live_label", (0.36, 0.02, 0.10), (0.0, 0.035, 1.48), "live_label", bevel=False)
    triangle_plate(family, "border", 0.70, 0.055, (0.0, 0.0, 2.18), "pal_brass")
    triangle_plate(family, "face", 0.60, 0.060, (0.0, 0.0, 2.18), "pal_slate")
    triangle_plate(family, "chevron", 0.22, 0.070, (0.0, 0.0, 2.16), "pal_teal")


def build_milepost(family, rng):
    """Milestone name plate: a tall slate slab with a brass cap and finial."""
    box(family, "base", (0.58, 0.58, 0.12), (0.0, 0.0, 0.06), "pal_brass", bevel=True)
    box(family, "base-step", (0.38, 0.38, 0.08), (0.0, 0.0, 0.16), "pal_slate", bevel=False)
    cylinder(family, "post", 0.050, 1.80, (0.0, 0.0, 1.00), "pal_slate", vertices=6, bevel=False)
    box(family, "slab", (0.48, 0.11, 1.10), (0.0, 0.0, 1.98), "pal_slate", bevel=True)
    box(family, "slab-band", (0.52, 0.13, 0.05), (0.0, 0.0, 2.44), "pal_brass", bevel=False)
    box(family, "slab-cap", (0.56, 0.15, 0.09), (0.0, 0.0, 2.51), "pal_brass", bevel=False)
    box(family, "finial", (0.09, 0.09, 0.11), (0.0, 0.0, 2.61), "pal_teal", bevel=False)
    box(family, "slab-foot", (0.44, 0.07, 0.06), (0.0, 0.0, 1.51), "pal_teal", bevel=False)
    box(family, "live_label", (0.38, 0.02, 0.74), (0.0, 0.065, 1.98), "live_label", bevel=False)


def build_street_plate(family, rng):
    """Street name plate: a low double-sided plate on a short post.

    The name reads from both sides, so the label plate sits proud of each face.
    """
    box(family, "base", (0.46, 0.46, 0.10), (0.0, 0.0, 0.05), "pal_brass", bevel=True)
    cylinder(family, "post", 0.045, 1.10, (0.0, 0.0, 0.60), "pal_slate", vertices=6, bevel=False)
    box(family, "collar", (0.18, 0.18, 0.06), (0.0, 0.0, 1.13), "pal_brass", bevel=False)
    box(family, "plate", (0.92, 0.06, 0.30), (0.0, 0.0, 1.33), "pal_slate", bevel=True)
    box(family, "plate-top", (0.86, 0.08, 0.04), (0.0, 0.0, 1.50), "pal_brass", bevel=False)
    box(family, "plate-bottom", (0.86, 0.08, 0.04), (0.0, 0.0, 1.16), "pal_brass", bevel=False)
    box(family, "live_label", (0.80, 0.02, 0.18), (0.0, 0.040, 1.33), "live_label", bevel=False)
    box(family, "live_label-back", (0.80, 0.02, 0.18), (0.0, -0.040, 1.33), "live_label",
        bevel=False)


BUILDERS = {
    "directional": build_directional,
    "warning-triangle": build_warning_triangle,
    "milepost": build_milepost,
    "street-plate": build_street_plate,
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
    bg.inputs[0].default_value = (0.32, 0.48, 0.80, 1.0)   # cool sky fill
    bg.inputs[1].default_value = 0.85
    if "Sun" not in bpy.data.objects:
        data = bpy.data.lights.new("Sun", "SUN")
        data.energy = 3.2                                    # warm sun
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