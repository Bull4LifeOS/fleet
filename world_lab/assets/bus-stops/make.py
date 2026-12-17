"""Bus stops & shelters: the 3D family World A draws from.

what: four curbside transit models - a pole flag, a full glass shelter, a lean-to
canopy and the bus itself - each carrying a live_bus surface whose emission a live
readout drives, exported as GLB (metres, pivot at the base centre, ground at z=0)
plus two Cycles previews from two fixed angles.
why: World A's transit places read as primitives with nowhere to wait; this family
gives every street edge a stop, a shelter and a bus whose live_bus face can show
what a live reading says, all under an 800-triangle budget per model.
run: blender -b --factory-startup --python world_lab/assets/bus-stops/make.py -- <outdir>
     (outdir defaults to this script's folder; models/ and previews/ go under it)
notes: the Draco copy is a separate shell step, not this script - see README.md.
The bounds are baked into the mesh (no node transforms) so check.test.mjs can read
them straight from the accessor min/max.
"""

import math
import os
import random
import sys

SEED = 20261217
FAMILY = "bus-stops"
PREFIX = FAMILY + "-"
TRI_BUDGET = 800
GLB_MAX_BYTES = 400 * 1024
CYCLES_SAMPLES = 16
PREVIEW_PX = 512
ANGLE_A = (45.0, 34.0)
ANGLE_B = (215.0, 34.0)

# The family palette: the four shared prop materials plus the live_bus face a live
# reading drives (emission on the Principled BSDF, nothing exotic for the port).
PALETTE = {
    "pal_slate": dict(base=(0.16, 0.19, 0.24), metallic=0.0, roughness=0.55),
    "pal_brass": dict(base=(0.78, 0.60, 0.30), metallic=0.8, roughness=0.35),
    "pal_teal": dict(base=(0.10, 0.62, 0.60), metallic=0.0, roughness=0.42),
    "pal_glass": dict(base=(0.62, 0.80, 0.94), metallic=0.0, roughness=0.12,
                      transmission=0.6, ior=1.45),
    "live_bus": dict(base=(0.05, 0.15, 0.13), metallic=0.0, roughness=0.5,
                     emission=(0.25, 0.95, 0.70), emission_strength=3.0),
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


def wipe_scene(scene):
    """Empty the scene and purge its orphan datablocks: the build is deterministic."""
    import bpy
    bpy.ops.object.select_all(action="SELECT")
    bpy.ops.object.delete(use_global=False)
    for datablocks in (bpy.data.meshes, bpy.data.materials, bpy.data.curves):
        for block in list(datablocks):
            try:
                datablocks.remove(block)
            except RuntimeError:
                pass


def set_input(node, names, value):
    """Set a BSDF input by any of its versioned names (Blender renames them)."""
    for name in names:
        if name in node.inputs:
            node.inputs[name].default_value = value
            return
    raise KeyError(f"input not on node: {names}")


def make_material(name):
    """Build one palette material: Principled BSDF, palette spec by name."""
    import bpy
    spec = PALETTE[name]
    mat = bpy.data.materials.new(name)
    if not mat.use_nodes:
        mat.use_nodes = True
    bsdf = mat.node_tree.nodes.get("Principled BSDF")
    set_input(bsdf, ["Base Color"], (*spec["base"], 1.0))
    set_input(bsdf, ["Metallic"], spec["metallic"])
    set_input(bsdf, ["Roughness"], spec["roughness"])
    if "transmission" in spec:
        set_input(bsdf, ["Transmission Weight", "Transmission"], spec["transmission"])
        set_input(bsdf, ["IOR"], spec["ior"])
    if "emission" in spec:
        set_input(bsdf, ["Emission Color", "Emission"], (*spec["emission"], 1.0))
        set_input(bsdf, ["Emission Strength"], spec["emission_strength"])
    return mat


class Family:
    """The model under construction: its parts and its palette materials."""

    def __init__(self, scene):
        self.scene = scene
        self.objects = []
        self.materials = {name: make_material(name) for name in PALETTE}

    @property
    def model_objects(self):
        """Only the exported parts: preview-only props never enter the GLB."""
        return list(self.objects)

    def add(self, obj):
        self.objects.append(obj)
        return obj


def _apply_part(obj, dims, loc, rot=None):
    """Bake size (and optional rotation) into the mesh, then place the part."""
    import bpy
    obj.dimensions = dims
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    if rot is not None:
        obj.rotation_euler = rot
        bpy.ops.object.transform_apply(location=False, rotation=True, scale=False)
    obj.location = loc


def _finish(obj, bevel_width):
    """Bevel the part's edges (2 segments) and flat-shade it: cheap, chunky read."""
    import bpy
    if bevel_width > 0.0:
        mod = obj.modifiers.new("Bevelled-edge", "BEVEL")
        mod.segments = 2
        mod.width = bevel_width
        bpy.context.view_layer.objects.active = obj
        bpy.ops.object.modifier_apply(modifier=mod.name)
    bpy.ops.object.shade_flat()


def _assign(obj, family, material):
    """Put the part on its palette material (slot 0, no empty slot survives)."""
    mat = family.materials[material]
    if not obj.data.materials:
        obj.data.materials.append(mat)
    else:
        obj.data.materials[0] = mat
    return obj


def box(dims, loc, family, material, rot=None, bevel=True):
    """One box part: frame, panel, roof slab or bench plate in a palette material."""
    import bpy
    bpy.ops.mesh.primitive_cube_add(size=1.0)
    obj = bpy.context.active_object
    obj.name = f"part-box-{material}"
    width = min(0.045, max(0.006, min(dims) * 0.16)) if bevel else 0.0
    _apply_part(obj, dims, loc, rot)
    _assign(obj, family, material)
    family.add(obj)
    _finish(obj, width)
    return obj


def cylinder(radius, depth, loc, family, material, vertices=8, rot=None, bevel=True):
    """One cylinder part: pole, post, tyre or hub cap in a palette material."""
    import bpy
    bpy.ops.mesh.primitive_cylinder_add(vertices=vertices, radius=radius, depth=depth,
                                        end_fill_type="NGON")
    obj = bpy.context.active_object
    obj.name = f"part-cyl-{material}"
    width = min(0.04, max(0.006, radius * 0.30)) if bevel else 0.0
    _apply_part(obj, (radius * 2.0, radius * 2.0, depth), loc, rot)
    _assign(obj, family, material)
    family.add(obj)
    _finish(obj, width)
    return obj


def live_panel(dims, loc, family, rot=None):
    """The live_bus face: an emissive rectangle a live bus reading drives."""
    return box(dims, loc, family, "live_bus", rot=rot, bevel=False)


def world_bounds(objs):
    """World-space min/max corner over the given objects (meshes, no depsgraph)."""
    from mathutils import Vector
    mins = [math.inf, math.inf, math.inf]
    maxs = [-math.inf, -math.inf, -math.inf]
    for obj in objs:
        for corner in obj.bound_box:
            point = obj.matrix_world @ Vector(corner)
            for axis in range(3):
                mins[axis] = min(mins[axis], point[axis])
                maxs[axis] = max(maxs[axis], point[axis])
    return mins, maxs


def recentre(objs):
    """Move the model so its footprint is centred and its base sits on z=0.

    The shift is baked into the meshes (transform_apply), so the exported GLB
    carries the world bounds in its accessors and check.test.mjs reads min y
    from there with no node transform to resolve.
    """
    import bpy
    mins, maxs = world_bounds(objs)
    shift = (-0.5 * (mins[0] + maxs[0]),
             -0.5 * (mins[1] + maxs[1]),
             -mins[2])
    for obj in objs:
        obj.location = (obj.location[0] + shift[0],
                        obj.location[1] + shift[1],
                        obj.location[2] + shift[2])
        bpy.ops.object.select_all(action="DESELECT")
        obj.select_set(True)
        bpy.context.view_layer.objects.active = obj
        bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)
    return ([mins[axis] + shift[axis] for axis in range(3)],
            [maxs[axis] + shift[axis] for axis in range(3)])


def triangles_of(family):
    """Triangle count of the exported meshes (evaluated, modifiers already applied)."""
    total = 0
    for obj in family.model_objects:
        mesh = obj.to_mesh()
        mesh.calc_loop_triangles()
        total += len(mesh.loop_triangles)
        obj.to_mesh_clear()
    return total


def export_glb(scene, family, path):
    """Export the selected model objects as one GLB, modifiers applied."""
    import addon_utils
    import bpy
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
    """Warm sun plus a cool sky fill: the fixed light the previews read."""
    import bpy
    world = bpy.data.worlds.new("preview-world")
    world.use_nodes = True
    background = world.node_tree.nodes.get("Background")
    background.inputs["Color"].default_value = (0.20, 0.30, 0.55, 1.0)
    background.inputs["Strength"].default_value = 0.85
    scene.world = world
    if "Sun" not in bpy.data.objects:
        data = bpy.data.lights.new("Sun", type="SUN")
        data.energy = 3.2
        data.color = (1.0, 0.72, 0.45)
        data.angle = 0.05
        sun = bpy.data.objects.new("Sun", data)
        scene.collection.objects.link(sun)
        sun.rotation_euler = (math.radians(38.0), 0.0, math.radians(35.0))


def add_preview_ground(scene):
    """A dark ground plane so the model reads as standing on something (never exported)."""
    import bpy
    bpy.ops.mesh.primitive_plane_add(size=48.0, location=(0.0, 0.0, -0.004))
    ground = bpy.context.active_object
    ground.name = "preview-ground"
    mat = bpy.data.materials.new("preview-ground")
    if not mat.use_nodes:
        mat.use_nodes = True
    bsdf = mat.node_tree.nodes.get("Principled BSDF")
    set_input(bsdf, ["Base Color"], (0.085, 0.105, 0.13, 1.0))
    set_input(bsdf, ["Roughness"], 0.92)
    if not ground.data.materials:
        ground.data.materials.append(mat)
    else:
        ground.data.materials[0] = mat


def make_camera(scene):
    """The preview camera: 45 mm vertical-frame lens, like every sibling family."""
    import bpy
    data = bpy.data.cameras.new("preview-camera")
    data.lens = 45
    data.sensor_fit = "VERTICAL"
    data.sensor_height = 40.0
    camera = bpy.data.objects.new("preview-camera", data)
    scene.collection.objects.link(camera)
    scene.camera = camera
    return camera


def setup_render(scene):
    """Cycles CPU, 16 samples, 512 px square: the row's preview recipe."""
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


def render_preview(scene, camera, filepath, az, el, bounds):
    """Place the camera at the fixed azimuth/elevation and write the still."""
    from mathutils import Vector
    import bpy
    centre = Vector((0.5 * (bounds[0][0] + bounds[1][0]),
                     0.5 * (bounds[0][1] + bounds[1][1]),
                     0.5 * (bounds[0][2] + bounds[1][2])))
    diagonal = Vector((bounds[1][0] - bounds[0][0],
                       bounds[1][1] - bounds[0][1],
                       bounds[1][2] - bounds[0][2])).length
    vfov = 2.0 * math.atan(camera.data.sensor_height / (2.0 * camera.data.lens))
    dist = (0.60 * diagonal) / math.tan(vfov / 2.0)
    azimuth, elevation = math.radians(az), math.radians(el)
    camera.location = (centre.x + dist * math.cos(elevation) * math.cos(azimuth),
                      centre.y + dist * math.cos(elevation) * math.sin(azimuth),
                      centre.z + dist * math.sin(elevation))
    direction = centre - camera.location
    camera.rotation_euler = direction.to_track_quat("-Z", "Y").to_euler()
    scene.render.filepath = filepath
    bpy.ops.render.render(write_still=True)


def build_flag(family, rng):
    """The bare curbside stop: pole, route board and a live next-bus panel."""
    cylinder(0.16, 0.05, (0.0, 0.0, 0.025), family, "pal_brass", bevel=False)
    cylinder(0.035, 2.55, (0.0, 0.0, 1.325), family, "pal_teal", bevel=False)
    cylinder(0.05, 0.06, (0.0, 0.0, 2.63), family, "pal_brass", bevel=False)
    box((0.78, 0.06, 0.42), (0.0, 0.0, 2.24), family, "pal_slate", rot=(0.0, 0.0, math.radians(6.0)))
    box((0.70, 0.02, 0.34), (0.0, 0.04, 2.24), family, "pal_teal", rot=(0.0, 0.0, math.radians(6.0)))
    live_panel((0.42, 0.015, 0.10), (-0.06, 0.036, 2.24), family, rot=(0.0, 0.0, math.radians(6.0)))


def build_shelter(family, rng):
    """The full shelter: four posts, glass side, back panel, bench, live display."""
    for sx in (-0.75, 0.75):
        for sy in (-0.45, 0.45):
            cylinder(0.045, 2.35, (sx, sy, 1.175), family, "pal_slate", bevel=False)
    box((1.72, 1.06, 0.10), (0.0, 0.0, 2.40), family, "pal_slate")
    box((1.76, 0.06, 0.14), (0.0, 0.50, 2.30), family, "pal_brass", bevel=False)
    box((1.62, 0.05, 1.00), (0.0, -0.45, 1.85), family, "pal_slate")
    live_panel((0.44, 0.03, 0.20), (-0.30, -0.42, 1.80), family)
    box((1.62, 0.03, 0.80), (0.0, 0.45, 1.55), family, "pal_glass", bevel=False)
    box((1.10, 0.42, 0.06), (0.0, -0.10, 0.46), family, "pal_brass")
    for sx in (-0.46, 0.46):
        box((0.06, 0.36, 0.44), (sx, -0.10, 0.22), family, "pal_slate", bevel=False)


def build_canopy(family, rng):
    """The lean-to: two brass foot plates, two posts, one roof, screen, bench, live panel."""
    for sx in (-0.80, 0.80):
        cylinder(0.13, 0.04, (sx, 0.0, 0.02), family, "pal_brass", bevel=False)
        cylinder(0.05, 2.30, (sx, 0.0, 1.17), family, "pal_slate", bevel=False)
    box((1.90, 1.00, 0.09), (0.0, 0.0, 2.36), family, "pal_slate")
    box((1.94, 0.05, 0.16), (0.0, -0.47, 2.24), family, "pal_brass", bevel=False)
    box((0.05, 0.90, 0.72), (0.92, -0.25, 1.76), family, "pal_glass", bevel=False)
    box((1.15, 0.40, 0.06), (0.0, 0.0, 0.45), family, "pal_teal")
    for sx in (-0.48, 0.48):
        box((0.06, 0.34, 0.45), (sx, 0.0, 0.225), family, "pal_slate", bevel=False)
    live_panel((0.40, 0.03, 0.18), (0.0, -0.42, 1.74), family)


def build_bus(family, rng):
    """The bus: body, roof pod, glass, brass stripe, four wheels, live destination."""
    box((2.50, 9.60, 2.15), (0.0, 0.0, 1.325), family, "pal_slate")
    box((2.10, 1.60, 0.34), (0.0, -2.60, 2.47), family, "pal_slate")
    for sx in (-1.26, 1.26):
        box((0.04, 7.20, 0.72), (sx, -0.20, 1.85), family, "pal_glass", bevel=False)
    box((2.30, 0.05, 0.85), (0.0, 4.78, 1.82), family, "pal_glass", bevel=False)
    box((1.50, 0.06, 0.34), (0.0, 4.74, 2.34), family, "live_bus", bevel=False)
    box((2.56, 9.00, 0.14), (0.0, 0.0, 0.92), family, "pal_brass", bevel=False)
    wheel_rot = (0.0, math.pi / 2.0, 0.0)
    for sx in (-1.20, 1.20):
        for sy in (-3.10, 3.10):
            cylinder(0.46, 0.32, (sx, sy, 0.46), family, "pal_slate", vertices=10,
                     rot=wheel_rot, bevel=False)
            cylinder(0.22, 0.34, (sx, sy, 0.46), family, "pal_brass", vertices=8,
                     rot=wheel_rot, bevel=False)


BUILDERS = {
    "flag": build_flag,
    "shelter": build_shelter,
    "canopy": build_canopy,
    "bus": build_bus,
}


def build_one(scene, name, seed, outdir):
    """Build one model: geometry, recentre, gates, GLB, then the two previews."""
    wipe_scene(scene)
    rng = random.Random(seed)
    family = Family(scene)
    BUILDERS[name](family, rng)
    minimum, maximum = recentre(family.model_objects)
    tris = triangles_of(family)
    if tris > TRI_BUDGET:
        raise RuntimeError(f"{PREFIX}{name}: {tris} triangles over budget {TRI_BUDGET}")
    models_dir = os.path.join(outdir, "models")
    previews_dir = os.path.join(outdir, "previews")
    os.makedirs(models_dir, exist_ok=True)
    os.makedirs(previews_dir, exist_ok=True)
    path = os.path.join(models_dir, f"{PREFIX}{name}.glb")
    export_glb(scene, family, path)
    nbytes = os.path.getsize(path)
    if nbytes > GLB_MAX_BYTES:
        raise RuntimeError(f"{PREFIX}{name}: {nbytes} bytes over budget {GLB_MAX_BYTES}")

    setup_lighting(scene)
    add_preview_ground(scene)
    setup_render(scene)
    camera = make_camera(scene)
    for az, el in (ANGLE_A, ANGLE_B):
        tag = f"az{int(round(az))}el{int(round(el))}"
        render_preview(scene, camera,
                       os.path.join(previews_dir, f"{PREFIX}{name}-{tag}.png"),
                       az, el, (minimum, maximum))
    log(
        f"model {PREFIX}{name} tris={tris} "
        f"min=({minimum[0]:.3f},{minimum[1]:.3f},{minimum[2]:.3f}) "
        f"max=({maximum[0]:.3f},{maximum[1]:.3f},{maximum[2]:.3f}) bytes={nbytes}"
    )
    return nbytes


def main():
    import bpy
    outdir = outdir_from_argv()
    rng = random.Random(SEED)
    seeds = {name: rng.randrange(1 << 30) for name in BUILDERS}
    scene = bpy.context.scene
    for name in BUILDERS:
        build_one(scene, name, seeds[name], outdir)
    log(f"built {len(BUILDERS)} model(s) in {outdir}")


main()