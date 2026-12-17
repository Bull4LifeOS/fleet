"""W-world-w3-02 antenna-masts: build the family's 4 Blender models, seeded, headless.

What: one seeded bpy script that builds tube-mast, lattice-mast, dish and relay-tower
for World A's phones place: lattice or tube masts carrying dishes and relay panels,
each topped with a live_signal emissive light (strength 2) that a live reading drives.
For each model it writes <outdir>/models/antenna-masts-<name>.glb
(export_apply=True, +Y up as glTF wants) and renders two 512 px Cycles previews from
two fixed angles into <outdir>/previews/, then prints one line per model with its
triangles and bounds. A Draco copy is made after the build with the gltf-transform CLI
(`npx --yes @gltf-transform/cli@4.5.1 draco ... --quantize-color 12`).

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
PREFIX = "antenna-masts-"
TRI_BUDGET = 1200  # the brief's per-model triangle budget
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
    "live_signal": dict(base=(0.05, 0.14, 0.13), metallic=0.0, roughness=0.5,
                        emission=(1.0, 0.7, 0.2), emission_strength=2.0),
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


def dish_bowl(family, name, radius, depth, loc, material, rings=10, segs=16, rot=None):
    """Paraboloid dish bowl (open at the rim): rings of verts, bottom fan + quads.

    Why: a dish reads as a dish from a high camera only when it is a bowl, never a
    box or a sphere primitive. Built from `from_pydata` so every triangle is ours.
    """
    import bpy
    verts = [(0.0, 0.0, 0.0)]  # bottom centre
    for ri in range(1, rings + 1):
        r = radius * ri / rings
        z = depth * (ri / rings) ** 2
        for si in range(segs):
            a = 2.0 * math.pi * si / segs
            verts.append((r * math.cos(a), r * math.sin(a), z))
    faces = []
    for si in range(segs):  # bottom fan
        faces.append((0, 1 + si, 1 + (si + 1) % segs))
    for ri in range(1, rings):  # ring-to-ring quads
        for si in range(segs):
            a = 1 + (ri - 1) * segs + si
            b = 1 + (ri - 1) * segs + (si + 1) % segs
            c = 1 + ri * segs + (si + 1) % segs
            d = 1 + ri * segs + si
            faces.append((a, b, c))
            faces.append((a, c, d))
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(verts, [], faces)
    mesh.update()
    obj = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(obj)
    if rot is not None:
        obj.rotation_euler = rot
        bpy.ops.object.transform_apply(location=False, rotation=True, scale=False)
    obj.location = loc
    return _finish(obj, family, material, 0.0, name)


def brace(family, name, p1, p2, material):
    """One diagonal brace box from point p1 to point p2 (lattice mast bracing).

    Why: the box's long axis (+X) is rotated onto p2-p1 so the brace reads as a
    real diagonal member between two levels of the lattice.
    """
    import bpy
    p1 = Vector(p1)
    p2 = Vector(p2)
    delta = p2 - p1
    length = delta.length
    if length < 1e-6:
        return None
    bpy.ops.mesh.primitive_cube_add(size=1.0)
    obj = bpy.context.active_object
    obj.dimensions = (length, 0.045, 0.045)
    obj.rotation_euler = Vector((1.0, 0.0, 0.0)).rotation_difference(
        delta.normalized()).to_euler()
    obj.location = (p1 + p2) / 2.0
    bpy.ops.object.transform_apply(location=True, rotation=True)
    return _finish(obj, family, material, 0.0, name)


# ---------------------------------------------------------------------------
# model builders
# ---------------------------------------------------------------------------

def live_light(family, loc, name="live_signal"):
    """The live_signal emissive marker: small flat box at the top of the mast."""
    box(family, name, (0.10, 0.10, 0.06), loc, "live_signal", bevel=False)


def build_tube_mast(family, rng):
    """Tube mast: tapered slate pole on a brass base, brass head, live top light."""
    box(family, "base", (0.95, 0.95, 0.08), (0.0, 0.0, 0.04), "pal_brass", bevel=True)
    cylinder(family, "pole-low", 0.12, 1.1, (0.0, 0.0, 0.63), "pal_slate", vertices=8,
             bevel=False)
    cylinder(family, "pole-mid", 0.09, 1.3, (0.0, 0.0, 1.83), "pal_slate", vertices=8,
             bevel=False)
    cylinder(family, "pole-high", 0.065, 1.3, (0.0, 0.0, 3.13), "pal_slate", vertices=8,
             bevel=False)
    box(family, "head", (0.22, 0.22, 0.14), (0.0, 0.0, 3.85), "pal_brass", bevel=True)
    live_light(family, (0.0, 0.0, 3.96))


def build_lattice_mast(family, rng):
    """Lattice mast: 4 corner poles with ties and diagonals between 3 levels."""
    box(family, "base", (1.15, 1.15, 0.10), (0.0, 0.0, 0.05), "pal_brass", bevel=True)
    corners = ((-0.46, -0.46), (0.46, -0.46), (0.46, 0.46), (-0.46, 0.46))
    levels = (1.5, 2.75, 4.0)
    for cx, cy in corners:
        cylinder(family, f"pole-{cx:+.2f}{cy:+.2f}", 0.045, 4.3,
                 (cx, cy, 0.05 + 4.3 / 2), "pal_slate", vertices=6, bevel=False)
    order = (0, 1, 2, 3)  # corners around the square: panels (0,1),(1,2),(2,3),(3,0)
    panels = ((order[0], order[1]), (order[1], order[2]),
              (order[2], order[3]), (order[3], order[0]))
    for zi, z in enumerate(levels):
        for i, j in panels:
            cx, cy = corners[i]
            # horizontal tie along each face of this level
            dx = corners[j][0] - cx
            dy = corners[j][1] - cy
            if abs(dx) > abs(dy):
                box(family, f"tie-{zi}-{i}", (0.92, 0.05, 0.05),
                    ((cx + corners[j][0]) / 2, cy, z), "pal_teal", bevel=False,
                    rot=(0.0, 0.0, 0.0 if dx > 0 else math.pi))
            else:
                box(family, f"tie-{zi}-{i}", (0.05, 0.92, 0.05),
                    (cx, (cy + corners[j][1]) / 2, z), "pal_teal", bevel=False,
                    rot=(0.0, 0.0, math.pi / 2))
        if zi + 1 < len(levels):
            z2 = levels[zi + 1]
            for i, j in panels:  # diagonal braces from this level's corner to the next
                cx, cy = corners[i]
                jx, jy = corners[j]
                brace(family, f"brace-{zi}-{i}", (cx, cy, z), (jx, jy, z2), "pal_teal")
    box(family, "platform", (1.35, 1.35, 0.06), (0.0, 0.0, 4.40), "pal_teal", bevel=True)
    live_light(family, (0.0, 0.0, 4.52))


def build_dish(family, rng):
    """Dish antenna: paraboloid bowl on a pedestal with a brass rim, feed and light."""
    box(family, "base", (0.85, 0.85, 0.06), (0.0, 0.0, 0.03), "pal_brass", bevel=True)
    cylinder(family, "pedestal", 0.22, 1.5, (0.0, 0.0, 0.03 + 1.5 / 2), "pal_slate",
             vertices=12, bevel=False)
    dish_bowl(family, "bowl", 0.95, 0.5, (0.0, 0.0, 1.53), "pal_glass")
    cylinder(family, "rim", 0.97, 0.05, (0.0, 0.0, 1.53 + 0.5 + 0.025), "pal_brass",
             vertices=16, bevel=False)
    box(family, "feed", (0.13, 0.13, 0.20), (0.0, 0.0, 1.53 + 0.28), "pal_brass",
        bevel=False)
    live_light(family, (0.70, 0.0, 1.53 + 0.5 + 0.04))


def build_relay_tower(family, rng):
    """Relay tower: slate tube, teal platform, three panel antennas, live top light."""
    box(family, "base", (1.0, 1.0, 0.09), (0.0, 0.0, 0.045), "pal_brass", bevel=True)
    cylinder(family, "tube", 0.13, 3.2, (0.0, 0.0, 0.045 + 3.2 / 2), "pal_slate",
             vertices=8, bevel=False)
    box(family, "platform", (1.4, 1.4, 0.06), (0.0, 0.0, 3.275), "pal_teal", bevel=True)
    for k, ang in enumerate((0.0, math.radians(120.0), math.radians(240.0))):
        box(family, f"panel-{k}", (0.04, 0.55, 0.30),
            (0.72 * math.cos(ang), 0.72 * math.sin(ang), 3.40), "pal_teal", bevel=False,
            rot=(0.0, 0.0, ang + math.pi / 2))
    cylinder(family, "mast", 0.05, 0.8, (0.0, 0.0, 3.275 + 0.03 + 0.8 / 2), "pal_slate",
             vertices=6, bevel=False)
    live_light(family, (0.0, 0.0, 3.275 + 0.03 + 0.8 + 0.04))


BUILDERS = {
    "tube-mast": build_tube_mast,
    "lattice-mast": build_lattice_mast,
    "dish": build_dish,
    "relay-tower": build_relay_tower,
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
