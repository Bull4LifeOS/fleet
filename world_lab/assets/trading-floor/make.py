"""W-world-w3-05 trading-floor: build the family's 4 Blender models, seeded, headless.

What: one seeded bpy script that builds World A's trading floor for the bot
place - live_ticker (a ticker band on a post), kiosk (a small glazed booth),
vault_door (a heavy door in a frame with a wheel) and quote_pillar (a tall
pillar carrying a sign face). live_tick is the family's emissive material
(strength 2): the ticker tape on the live_ticker and the status dot on the
quote pillar's sign face are meshes the Suite drives with a live reading.
For each model it writes <outdir>/models/trading-floor-<name>.glb
(export_apply=True, +Y up), renders two 512 px Cycles previews from two fixed
angles into <outdir>/previews/, and prints one line per model with its
triangles and bounds. Palette: pal_slate, pal_brass, pal_teal, pal_glass,
live_tick.

Why: World A's bot place reads as primitives (cones, boxes, rings) and the
admin rated its look 1/10. This family gives the trading floor readable,
bevelled silhouettes with panel seams and small details, flat-shaded faces and
a few emissive accents. The script is the reproducible source of the family
(SEED fixed), so the Suite's asset bank can drop the GLBs in with no port
work and the row's check.test.mjs can gate them.

Run: blender -b --factory-startup --python make.py -- <outdir>   (outdir
defaults to this script's folder; models/ and previews/ are written under it).
"""
import math
import os
import random
import sys

from mathutils import Vector

SEED = 20261217  # the family's seed: same input, same bytes, every run
PREFIX = "trading-floor-"
TRI_BUDGET = 1500  # the brief's per-model triangle budget
GLB_MAX_BYTES = 400 * 1024  # the brief's raw GLB size ceiling

# Two fixed preview angles, shared by the whole family.
ANGLE_A = (45.0, 34.0)    # azimuth deg, elevation deg
ANGLE_B = (215.0, 34.0)
PREVIEW_PX = 512
CYCLES_SAMPLES = 16

PALETTE = {
    "pal_slate": dict(base=(0.16, 0.19, 0.24), metallic=0.0, roughness=0.55),
    "pal_brass": dict(base=(0.78, 0.60, 0.30), metallic=0.8, roughness=0.35),
    "pal_teal": dict(base=(0.10, 0.62, 0.60), metallic=0.0, roughness=0.42),
    "pal_glass": dict(base=(0.62, 0.80, 0.94), metallic=0.0, roughness=0.12,
                      transmission=0.6, ior=1.45),
    "live_tick": dict(base=(0.06, 0.05, 0.04), metallic=0.0, roughness=0.5,
                      emission=(1.00, 0.82, 0.40), emission_strength=2.0),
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


def cone(family, name, radius_bottom, radius_top, depth, loc, material, vertices=16, rot=None):
    """A truncated cone (hopper, roof, cap): radius_bottom at z=-depth/2."""
    import bpy
    bpy.ops.mesh.primitive_cone_add(vertices=vertices, radius1=radius_bottom,
                                    radius2=radius_top, depth=depth,
                                    end_fill_type="NGON")
    obj = bpy.context.active_object
    if rot is not None:
        obj.rotation_euler = rot
        bpy.ops.object.transform_apply(location=False, rotation=True, scale=False)
    obj.location = loc
    return _finish(obj, family, material, 0.0, name)


# ---------------------------------------------------------------------------
# model builders
# ---------------------------------------------------------------------------

def build_live_ticker(family, rng):
    """Ticker band: a slender post carries a wide band head with a glass face
    and an emissive live tape (live_tick) the Suite drives with a live
    reading. Brass cap and fascia trim, slate post and head."""
    cylinder(family, "post", 0.12, 3.6, (0.0, 0.0, 1.8), "pal_slate",
             vertices=8, bevel=0.012)
    box(family, "post-cap", (0.34, 0.34, 0.08), (0.0, 0.0, 3.74), "pal_brass", bevel=True)
    box(family, "head", (2.35, 0.55, 0.30), (0.0, 0.0, 3.22), "pal_slate", bevel=True)
    box(family, "cheek-l", (0.05, 0.55, 0.30), (-1.175, 0.0, 3.22), "pal_slate", bevel=True)
    box(family, "cheek-r", (0.05, 0.55, 0.30), (1.175, 0.0, 3.22), "pal_slate", bevel=True)
    box(family, "fascia", (2.45, 0.07, 0.05), (0.0, 0.0, 3.435), "pal_brass", bevel=0.005)
    box(family, "glass-face", (2.25, 0.45, 0.02), (0.0, 0.0, 3.355), "pal_glass")
    box(family, "live_tick", (2.21, 0.39, 0.01), (0.0, 0.0, 3.365), "live_tick")


def build_kiosk(family, rng):
    """Kiosk: a small glazed booth - a slab plinth, back wall, two side walls,
    two open front pillars, a hipped roof with a teal cornice band, a brass
    countertop, and a lantern on the roof. Glass window on the back wall."""
    box(family, "plinth", (2.6, 2.0, 0.35), (0.0, 0.0, 0.175), "pal_slate", bevel=True)
    box(family, "back-wall", (2.6, 0.12, 2.4), (0.0, -0.94, 1.2), "pal_slate", bevel=True)
    box(family, "side-wall-l", (0.12, 1.76, 2.4), (-1.24, 0.0, 1.2), "pal_slate", bevel=True)
    box(family, "side-wall-r", (0.12, 1.76, 2.4), (1.24, 0.0, 1.2), "pal_slate", bevel=True)
    box(family, "pillar-l", (0.16, 0.16, 2.2), (-0.85, -0.06, 1.1), "pal_slate", bevel=True)
    box(family, "pillar-r", (0.16, 0.16, 2.2), (0.85, -0.06, 1.1), "pal_slate", bevel=True)
    box(family, "roof", (2.8, 2.2, 0.3), (0.0, 0.0, 2.55), "pal_brass", bevel=True)
    box(family, "cornice", (2.72, 2.12, 0.05), (0.0, 0.0, 2.42), "pal_teal")
    box(family, "counter", (1.8, 0.4, 0.85), (0.0, -0.06, 0.425), "pal_slate", bevel=True)
    box(family, "counter-top", (1.86, 0.46, 0.05), (0.0, -0.06, 0.875), "pal_brass")
    box(family, "window", (1.9, 0.02, 1.5), (0.0, -0.931, 1.2), "pal_glass")
    cylinder(family, "lantern", 0.10, 0.35, (0.0, 0.0, 2.78), "pal_brass",
             vertices=8, bevel=0.01)


def build_vault_door(family, rng):
    """Vault door: a heavy door slab set in a frame with a big wheel and a
    crank handle, stud panels and rivets around the door. Slate door and
    frame, brass wheel, handle, panels, studs and rivets."""
    box(family, "frame-header", (2.4, 0.22, 0.12), (0.0, 0.0, 1.15), "pal_slate", bevel=True)
    box(family, "frame-sill", (2.4, 0.22, 0.12), (0.0, 0.0, 0.11), "pal_slate", bevel=True)
    box(family, "frame-jamb-l", (0.12, 0.22, 2.2), (-1.14, 0.0, 1.15), "pal_slate", bevel=True)
    box(family, "frame-jamb-r", (0.12, 0.22, 2.2), (1.14, 0.0, 1.15), "pal_slate", bevel=True)
    box(family, "door", (1.75, 2.1, 0.14), (0.0, 0.02, 0.25), "pal_slate", bevel=True)
    cylinder(family, "wheel", 0.30, 0.09, (0.0, 0.025, 0.99), "pal_brass",
             vertices=8)
    cylinder(family, "hub", 0.10, 0.10, (0.0, 0.025, 0.99), "pal_brass",
             vertices=8)
    box(family, "crank", (0.40, 0.07, 0.04), (0.305, 0.025, 0.99), "pal_brass",
        rot=(0.0, 0.0, math.radians(20.0)))
    box(family, "stud-top", (0.55, 0.95, 0.02), (0.0, 0.025, 0.72), "pal_brass")
    box(family, "stud-bottom", (0.55, 0.95, 0.02), (0.0, 0.025, 0.40), "pal_brass")
    for (lx, ly) in ((-0.8, -0.95), (-0.8, 0.95), (0.0, -0.95), (0.0, 0.95),
                     (0.8, -0.95), (0.8, 0.95)):
        box(family, f"rivet-{lx}-{ly}", (0.04, 0.04, 0.02),
            (lx, 0.045, ly), "pal_brass")


def build_quote_pillar(family, rng):
    """Quote pillar: a tall square pillar on a plinth with a brass capital, a
    teal cove and accent band, a sign face and its brass frame, and an
   -emissive live dot (live_tick) the Suite drives with a live reading."""
    box(family, "plinth", (1.0, 1.0, 0.4), (0.0, 0.0, 0.2), "pal_slate", bevel=True)
    box(family, "shaft", (0.42, 0.42, 3.0), (0.0, 0.0, 1.7), "pal_slate", bevel=True)
    box(family, "capital", (0.6, 0.6, 0.18), (0.0, 0.0, 3.25), "pal_brass", bevel=True)
    box(family, "cove", (0.52, 0.52, 0.06), (0.0, 0.0, 3.35), "pal_teal")
    box(family, "band", (0.46, 0.46, 0.05), (0.0, 0.0, 1.15), "pal_teal")
    box(family, "sign-face", (1.1, 0.03, 0.7), (0.0, 0.415, 2.45), "pal_slate", bevel=True)
    # live-dot: the emissive reading mesh (material live_tick, strength 2)
    box(family, "sign-frame-top", (1.16, 0.04, 0.04), (0.0, 0.417, 2.82), "pal_brass", bevel=0.003)
    box(family, "sign-frame-bot", (1.16, 0.04, 0.04), (0.0, 0.417, 2.08), "pal_brass", bevel=0.003)
    box(family, "sign-frame-left", (0.04, 0.04, 0.76), (-0.58, 0.417, 2.45), "pal_brass", bevel=0.003)
    box(family, "sign-frame-right", (0.04, 0.04, 0.76), (0.58, 0.417, 2.45), "pal_brass", bevel=0.003)
    cylinder(family, "live_tick", 0.025, 0.015, (0.0, 0.428, 2.45), "live_tick",
             vertices=8)


BUILDERS = {
    "live_ticker": build_live_ticker,
    "kiosk": build_kiosk,
    "vault_door": build_vault_door,
    "quote_pillar": build_quote_pillar,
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
    for name in BUILDERS:
        tris, minv, maxv, nbytes = build_one(name, outdir, seeds[name])
        log(
            f"model {PREFIX}{name} tris={tris} "
            f"min=({minv.x:.3f},{minv.y:.3f},{minv.z:.3f}) "
            f"max=({maxv.x:.3f},{maxv.y:.3f},{maxv.z:.3f}) bytes={nbytes}"
        )
    log(f"built {len(BUILDERS)} model(s) in {outdir}")


if __name__ == "__main__":
    main()
