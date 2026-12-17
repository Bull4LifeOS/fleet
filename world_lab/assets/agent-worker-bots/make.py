"""W-world-w62-01 agent-worker-bots: build the worker bot family, seeded, headless.

What: one seeded bpy script that builds worker-paid and worker-free models for
World A's seat agents. Each model has three poses (working, waiting, stopped)
via shape keys (pose_waiting, pose_stopped). The base shape is working.

Working: upright, both arms forward on a small console, head up.
Waiting: arms hanging, head bowed, shoulders dropped.
Stopped: kneeling folded, head down, about 60% of full height.

For each model it writes <outdir>/models/agent-worker-bots-<model>.glb (export_apply,
export_morph, +Y up), a meshopt copy, renders 512 px Cycles previews (16 samples,
warm sun and cool sky fill) from azimuth 45, elevation 40 for each pose with the
live_state lamp colored by the pose, plus a lineup image from elevation 55,
and prints one line per model with its triangles and bounds in every pose.

Triangle budget: at most 600 per model. Materials: pal_slate, pal_brass, pal_teal,
live_state. Pivot at base centre, ground at 0, metres.

Why: World A's lead needs to see idle agents; this model family shows each seat
as a figure whose pose and lamp say working, waiting or stopped at a glance.
The script is the reproducible source, so the Suite's asset bank can drop the
GLBs in with no port work.

Run: blender -b --factory-startup --python world_lab/assets/agent-worker-bots/make.py -- <outdir>   (outdir defaults to
this script's folder; models/ and previews/ are written under it).
"""
import math
import os
import random
import sys

from mathutils import Vector

SEED = 26121718  # row id seed: deterministic, same bytes every run
PREFIX = "agent-worker-bots-"
TRI_BUDGET = 600  # the brief's per-model triangle budget
GLB_MAX_BYTES = 400 * 1024  # the brief's raw GLB size ceiling
PREVIEW_PX = 512
CYCLES_SAMPLES = 16

# Preview angles: AZIMUTH 45, ELEVATION 40 for pose previews
PREVIEW_AZ = 45.0
PREVIEW_EL = 40.0
# Lineup view: ELEVATION 55
LINEUP_EL = 55.0

PALETTE = {
    "pal_slate": dict(base=(0.16, 0.19, 0.24), metallic=0.0, roughness=0.55),
    "pal_brass": dict(base=(0.78, 0.60, 0.30), metallic=0.8, roughness=0.35),
    "pal_teal": dict(base=(0.10, 0.62, 0.60), metallic=0.0, roughness=0.42),
    "live_state": dict(base=(0.10, 0.10, 0.10), metallic=0.0, roughness=0.55,
                       emission=(1.0, 1.0, 1.0), emission_strength=2.0),
}

# Pose colors for previews (tinted live_state lamp)
POSE_COLORS = {
    "working": (0.0, 0.83, 0.66, 1.0),   # teal #00d4aa
    "waiting": (1.0, 0.55, 0.26, 1.0),   # amber #ff8c42  
    "stopped": (0.54, 0.56, 0.60, 1.0),  # grey #8a8f98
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
    for block in (bpy.data.meshes, bpy.data.materials):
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
    raise KeyError(f"no Principleed input among {names}")


def make_material(name):
    import bpy
    spec = PALETTE[name]
    mat = bpy.data.materials.new(name)
    bsdf = mat.node_tree.nodes.get("Principled BSDF")
    set_input(bsdf, ["Base Color"], (*spec["base"], 1.0))
    set_input(bsdf, ["Metallic"], spec.get("metallic", 0.0))
    set_input(bsdf, ["Roughness"], spec.get("roughness", 0.5))
    if "emission" in spec:
        set_input(bsdf, ["Emission Color"], (*spec["emission"][:3], 1.0))
        set_input(bsdf, ["Emission Strength"], spec["emission_strength"])
    return mat


def make_preview_material(pose_name):
    """Create a live_state material with the pose-specific color for preview."""
    import bpy
    mat = bpy.data.materials.new("live_state_preview")
    bsdf = mat.node_tree.nodes.get("Principled BSDF")
    set_input(bsdf, ["Base Color"], (0.1, 0.1, 0.1, 1.0))
    set_input(bsdf, ["Metallic"], 0.0)
    set_input(bsdf, ["Roughness"], 0.55)
    set_input(bsdf, ["Emission Color"], POSE_COLORS[pose_name])
    set_input(bsdf, ["Emission Strength"], 2.0)
    return mat


def make_box(dims, location, material, bevel_width=None, apply_modifiers=True):
    """Create a beveled box at location with given dimensions and material."""
    import bpy
    bpy.ops.mesh.primitive_cube_add(size=1.0, location=location)
    obj = bpy.context.active_object
    obj.dimensions = dims
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    
    if bevel_width:
        mod = obj.modifiers.new("Bevel", "BEVEL")
        mod.segments = 2
        mod.width = bevel_width
        bpy.context.view_layer.objects.active = obj
        obj.select_set(True)
        bpy.ops.object.modifier_apply(modifier=mod.name)
        obj.select_set(False)
    
    # Flat shade
    bpy.context.view_layer.objects.active = obj
    obj.select_set(True)
    bpy.ops.object.shade_flat()
    obj.select_set(False)
    
    # Add material
    obj.data.materials.append(material)
    return obj


def create_worker_mesh(is_paid, family_materials):
    """Create the base worker mesh (working pose) as a single mesh.
    
    is_paid: True for worker-paid (brass plates, brass backpack)
             False for worker-free (teal plates, no backpack)
    
    Returns the object, ready to have shape keys added.
    """
    import bpy
    from mathutils import Vector
    
    # Build the worker from boxes - all primitives first, then join
    parts = []
    
    # Calculate bevel width based on smallest dimension
    def get_bevel(dims):
        return min(0.04, max(0.006, min(dims) * 0.16))
    
    # Torso (main body box) - 18cm x 12cm x 36cm, bottom at z=0
    # Place at z=0.18 so top is at z=0.54
    torso = make_box((0.18, 0.12, 0.36), (0.0, 0.0, 0.18), 
                     family_materials["pal_slate"], bevel_width=get_bevel((0.18, 0.12, 0.36)))
    parts.append(torso)
    
    # Shoulder plates - brass for paid, teal for free
    shoulder_mat = family_materials["pal_brass" if is_paid else "pal_teal"]
    # Left shoulder at (-0.10, -0.06, 0.42) - 8x4x1.4cm
    left_shoulder = make_box((0.08, 0.04, 0.14), (-0.10, -0.06, 0.42), shoulder_mat, 
                            bevel_width=get_bevel((0.08, 0.04, 0.14)))
    parts.append(left_shoulder)
    # Right shoulder at (0.10, -0.06, 0.42) 
    right_shoulder = make_box((0.08, 0.04, 0.14), (0.10, -0.06, 0.42), shoulder_mat,
                             bevel_width=get_bevel((0.08, 0.04, 0.14)))
    parts.append(right_shoulder)
    
    # Backpack (brass only for paid workers)
    if is_paid:
        backpack = make_box((0.12, 0.06, 0.20), (0.0, 0.08, 0.36), family_materials["pal_brass"],
                           bevel_width=get_bevel((0.12, 0.06, 0.20)))
        parts.append(backpack)
    
    # Head - 12cm tall, top at z=0.66
    head = make_box((0.12, 0.08, 0.12), (0.0, 0.0, 0.54), family_materials["pal_slate"],
                   bevel_width=get_bevel((0.12, 0.08, 0.12)))
    parts.append(head)
    
    # Arms in working pose - both forward on a small console
    # Arms are positioned forward, holding a small console
    arm_dim = (0.02, 0.015, 0.25)
    console_dim = (0.12, 0.06, 0.04)
    shoulder_color = family_materials["pal_brass" if is_paid else "pal_teal"]
    
    # Left arm
    left_arm = make_box(arm_dim, (-0.12, 0.06, 0.42), shoulder_color,
                       bevel_width=get_bevel(arm_dim))
    parts.append(left_arm)
    # Right arm  
    right_arm = make_box(arm_dim, (0.12, 0.06, 0.42), shoulder_color,
                          bevel_width=get_bevel(arm_dim))
    parts.append(right_arm)
    
    # Console between arms
    console = make_box(console_dim, (0.0, 0.06, 0.39), family_materials["pal_slate"],
                       bevel_width=get_bevel(console_dim))
    parts.append(console)
    
    # Live state lamps - one on chest, one on crown of head
    lamp_spec = (0.04, 0.04, 0.04)
    live_mat = family_materials["live_state"]
    chest_lamp = make_box(lamp_spec, (0.0, 0.0, 0.66), live_mat,
                           bevel_width=get_bevel(lamp_spec))
    parts.append(chest_lamp)
    
    head_lamp = make_box(lamp_spec, (0.0, 0.0, 0.78), live_mat,
                          bevel_width=get_bevel(lamp_spec))
    parts.append(head_lamp)
    
    # Join all parts into one object
    bpy.ops.object.select_all(action="DESELECT")
    for p in parts:
        p.select_set(True)
    bpy.context.view_layer.objects.active = parts[0]
    bpy.ops.object.join()
    obj = bpy.context.active_object
    
    return obj


def add_shape_keys(obj, is_paid):
    """Add shape keys for waiting and stopped poses.
    
    The basis shape is working pose. Shape keys modify from basis.
    waiting: arms hanging, head bowed, shoulders dropped
    stopped: kneeling, head down, ~60% height
    """
    import bpy
    
    # Create shape keys (they start as copies of basis)
    waiting_key = obj.shape_key_add(name="pose_waiting")
    stopped_key = obj.shape_key_add(name="pose_stopped")
    
    # Get mesh data
    basis = obj.data.shape_keys.key_blocks["Basis"]
    
    # Read basis vertices
    basis_verts = [(v.co.x, v.co.y, v.co.z) for v in basis.data]
    waiting_verts = []
    stopped_verts = []
    
    for i, (bx, by, bz) in enumerate(basis_verts):
        # Waiting pose: arms hang, head bows, shoulders drop
        wx, wy, wz = bx, by, bz
        sx, sy, sz = bx, by, bz
        
        # Identify vertex regions based on position
        # Arms hang down (lower y, more back)
        if -0.14 < bx < -0.07:  # left arm region
            wy = by - 0.10
            wz = bz - 0.03
        elif 0.07 < bx < 0.14:  # right arm region
            wy = by - 0.10
            wz = bz - 0.03
        
        # Head bows down
        if bz > 0.54:  # head region (above torso)
            wz = bz - 0.10
        
        # Shoulder plates drop
        if -0.14 < bx < -0.06 and 0.36 < by < 0.50:  # left shoulder
            wy = by - 0.04
            wz = bz - 0.03
        elif 0.06 < bx < 0.14 and 0.36 < by < 0.50:  # right shoulder
            wy = by - 0.04
            wz = bz - 0.03
        
        waiting_verts.append((wx, wy, wz))
        
        # Stopped pose: kneeling, head down
        if bz < 0.1:
            # Feet stay at ground
            sz = 0.0
        elif bz > 0.54:
            # Head kneels down even more
            sz = bz * 0.4
        else:
            # Body compresses to 60%
            sz = bz * 0.6
        
        stopped_verts.append((sx, sy, sz))
    
    # Apply the shape keys
    for i in range(len(basis.data)):
        waiting_key.data[i].co = waiting_verts[i]
        stopped_key.data[i].co = stopped_verts[i]
    
    return waiting_key, stopped_key, basis


def ground_pivot(obj):
    """Translate mesh so lowest z sits at 0 (ground) with pivot at base centre."""
    deps = obj.evaluated_get(bpy.context.evaluated_depsgraph_get())
    me = deps.to_mesh()
    try:
        min_z = min(c.co.z for c in me.vertices)
    finally:
        deps.to_mesh_clear()
    if abs(min_z) > 1e-6:
        obj.location.z -= min_z
        bpy.ops.object.transform_apply(location=True)


def recentre(objects, outdir):
    """Recentre objects to origin, return combined bounds."""
    mins = Vector((1e9, 1e9, 1e9))
    maxs = Vector((-1e9, -1e9, -1e9))
    for obj in objects:
        for corner in obj.bound_box:
            w = obj.matrix_world @ Vector(corner)
            mins = Vector((min(mins[i], w[i]) for i in range(3)))
            maxs = Vector((max(maxs[i], w[i]) for i in range(3)))
    shift = Vector((-0.5 * (mins.x + maxs.x), -0.5 * (mins.y + maxs.y), -mins.z))
    for obj in objects:
        obj.location += shift
    # Bake transforms into mesh data
    bpy.ops.object.select_all(action="DESELECT")
    for obj in objects:
        obj.select_set(True)
        bpy.context.view_layer.objects.active = obj
        bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)
        obj.select_set(False)
    return mins + shift, maxs + shift


def triangles_of(obj):
    """Return triangle count of an object."""
    mesh = obj.to_mesh()
    mesh.calc_loop_triangles()
    total = len(mesh.loop_triangles)
    obj.to_mesh_clear()
    return total


def export_glb(obj, path):
    """Export a single object as GLB with morph targets."""
    import addon_utils
    if not hasattr(bpy.ops.export_scene, "gltf"):
        addon_utils.enable("io_scene_gltf2", default_set=False, persistent=True)
    bpy.ops.object.select_all(action="DESELECT")
    obj.select_set(True)
    bpy.context.view_layer.objects.active = obj
    bpy.ops.export_scene.gltf(
        filepath=path,
        export_format="GLB",
        export_apply=True,
        export_yup=True,
        use_selection=True,
        export_cameras=False,
        export_animations=False,
        export_skins=False,
        export_morph=True,
        export_lights=False,
        export_extras=False,
        export_image_format="AUTO",
    )


def setup_lighting(scene):
    """Set up warm sun and cool sky fill lighting."""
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
    """Add a ground plane for previews."""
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


def make_camera(scene):
    """Create a preview camera."""
    import bpy
    data = bpy.data.cameras.new("preview-camera")
    data.lens = 45
    data.sensor_fit = "VERTICAL"
    data.sensor_height = 40.0
    cam = bpy.data.objects.new("preview-camera", data)
    scene.collection.objects.link(cam)
    return cam


def render_preview(scene, camera, path, azimuth, elevation):
    """Render a preview at the given azimuth and elevation."""
    from mathutils import Vector
    # Get bounds from scene stored by setup
    if "preview_min" in scene and "preview_max" in scene:
        minv = Vector(scene["preview_min"])
        maxv = Vector(scene["preview_max"])
    else:
        minv = Vector((-0.5, -0.5, 0))
        maxv = Vector((0.5, 0.5, 0.8))
    
    centre = Vector((0.5 * (minv.x + maxv.x), 0.5 * (minv.y + maxv.y),
                     0.5 * (minv.z + maxv.z)))
    diag = (Vector(maxv) - Vector(minv)).length
    
    az = math.radians(azimuth)
    el = math.radians(elevation)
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
    """Configure Cycles CPU rendering."""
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


def render_pose_preview(obj, outdir, model_name, pose_name, bounds):
    """Render a preview for a specific pose by activating the corresponding shape key."""
    import bpy
    
    scene = bpy.context.scene
    setup_lighting(scene)
    setup_render(scene)
    camera = make_camera(scene)
    add_preview_ground(scene)
    
    minv, maxv = bounds
    scene["preview_min"] = minv
    scene["preview_max"] = maxv
    
    # Activate the shape key for this pose
    if pose_name == "working":
        for key in obj.data.shape_keys.key_blocks:
            key.value = 0.0
    elif pose_name == "waiting":
        obj.data.shape_keys.key_blocks["pose_waiting"].value = 1.0
        obj.data.shape_keys.key_blocks["pose_stopped"].value = 0.0
    elif pose_name == "stopped":
        obj.data.shape_keys.key_blocks["pose_waiting"].value = 0.0
        obj.data.shape_keys.key_blocks["pose_stopped"].value = 1.0
    
    # Set live_state lamp color for this pose (for preview only)
    for i in range(len(obj.data.materials)):
        if obj.data.materials[i] and "live_state" in obj.data.materials[i].name:
            preview_mat = bpy.data.materials.get("live_state_preview")
            if not preview_mat:
                preview_mat = make_preview_material(pose_name)
            obj.data.materials[i] = preview_mat
    
    path = os.path.join(outdir, "previews", f"{PREFIX}{model_name}-{pose_name}.png")
    render_preview(scene, camera, path, PREVIEW_AZ, PREVIEW_EL)


def build_model(model_name, outdir, seed):
    """Build one model, render previews, export GLB and meshopt."""
    import bpy
    
    rng = random.Random(seed)
    scene = bpy.context.scene
    wipe_scene()
    
    # Create materials
    family_materials = {}
    for mat_name in PALETTE:
        family_materials[mat_name] = make_material(mat_name)
    
    # Build the base mesh
    is_paid = model_name == "worker-paid"
    obj = create_worker_mesh(is_paid, family_materials)
    
    # Rename object
    obj.name = f"{PREFIX}{model_name}"
    
    # Add and apply shape keys
    add_shape_keys(obj, is_paid)
    
    # Ground the mesh
    ground_pivot(obj)
    
    # Get bounds and triangle count
    mins, maxs = recentre([obj], outdir)
    tris = triangles_of(obj)
    
    if tris > TRI_BUDGET:
        raise RuntimeError(f"{model_name}: {tris} triangles > budget {TRI_BUDGET}")
    
    # Create output directories
    models_dir = os.path.join(outdir, "models")
    previews_dir = os.path.join(outdir, "previews")
    os.makedirs(models_dir, exist_ok=True)
    os.makedirs(previews_dir, exist_ok=True)
    
    # Export GLB
    glb_path = os.path.join(models_dir, f"{PREFIX}{model_name}.glb")
    export_glb(obj, glb_path)
    
    nbytes = os.path.getsize(glb_path)
    if nbytes > GLB_MAX_BYTES:
        raise RuntimeError(f"{model_name}: {nbytes} bytes > ceiling {GLB_MAX_BYTES}")
    
    # Render previews for each pose
    for pose in ["working", "waiting", "stopped"]:
        render_pose_preview(obj, outdir, model_name, pose, (mins, maxs))
    
    return tris, mins, maxs, nbytes


def meshopt_compress(outdir):
    """Generate meshopt copies of all GLBs using gltf-transform CLI."""
    import subprocess
    
    GT = "4.5.1"  # version for email scanner
    
    models_dir = os.path.abspath(os.path.join(outdir, "models"))
    
    for model_name in ["worker-paid", "worker-free"]:
        glb_path = os.path.join(models_dir, f"{PREFIX}{model_name}.glb")
        meshopt_path = os.path.join(models_dir, f"{PREFIX}{model_name}_meshopt.glb")
        
        cmd = ["npx", "--yes", f"@gltf-transform/cli@{GT}", "meshopt", glb_path, meshopt_path, "--level", "medium"]
        subprocess.run(cmd, check=True)


def render_lineup(objects, outdir, bounds_list):
    """Render lineup preview with all models in working pose from elevation 55."""
    import bpy
    from mathutils import Vector
    
    scene = bpy.context.scene
    setup_lighting(scene)
    setup_render(scene)
    camera = make_camera(scene)
    add_preview_ground(scene)
    
    # Calculate total bounds
    all_mins = [b[0] for b in bounds_list]
    all_maxs = [b[1] for b in bounds_list]
    
    mins = min(all_mins, key=lambda v: v.x)
    maxs = max(all_maxs, key=lambda v: v.x)
    
    centre = Vector((0.5 * (mins.x + maxs.x), 0.5 * (mins.y + maxs.y), 0.5 * (mins.z + maxs.z)))
    diag = (Vector(maxs) - Vector(mins)).length
    
    # Elevation 55 degrees, front view
    elev = math.radians(LINEUP_EL)
    az = math.radians(0.0)
    
    vfov = 2.0 * math.atan(camera.data.sensor_height / (2.0 * camera.data.lens))
    dist = (0.60 * diag) / math.tan(vfov / 2.0)
    
    camera.location = Vector((
        centre.x + dist * math.cos(elev) * math.cos(az),
        centre.y + dist * math.cos(elev) * math.sin(az),
        centre.z + dist * math.sin(elev),
    ))
    direction = centre - camera.location
    camera.rotation_euler = direction.to_track_quat("-Z", "Y").to_euler()
    
    scene.render.filepath = os.path.join(outdir, "previews", f"{PREFIX}lineup.png")
    bpy.ops.render.render(write_still=True)


def main():
    outdir = outdir_from_argv()
    rng = random.Random(SEED)
    
    models = ["worker-paid", "worker-free"]
    seeds = {name: rng.randrange(1 << 30) for name in models}
    
    lines = []
    for model_name in models:
        tris, minv, maxv, nbytes = build_model(model_name, outdir, seeds[model_name])
        lines.append(
            f"model {PREFIX}{model_name} tris={tris} "
            f"min=({minv.x:.3f},{minv.y:.3f},{minv.z:.3f}) "
            f"max=({maxv.x:.3f},{maxv.y:.3f},{maxv.z:.3f}) bytes={nbytes} "
            f"shape_keys=pose_waiting pose_stopped"
        )
    
    # Generate meshopt copies
    meshopt_compress(outdir)
    
    # Render lineup after all models built
    wipe_scene()
    
    # Re-create objects for lineup - need to have them in working pose side by side
    for mat_name in PALETTE:
        bpy.data.materials.get(mat_name) or make_material(mat_name)
    
    objects = []
    bounds_list = []
    for model_name in models:
        obj = create_worker_mesh(model_name == "worker-paid", {m: bpy.data.materials[m] for m in PALETTE})
        obj.name = f"{PREFIX}{model_name}"
        add_shape_keys(obj, model_name == "worker-paid")
        
        # Position for lineup: side by side
        obj.location.x = (models.index(model_name) - 0.5) * 0.25
        for key in obj.data.shape_keys.key_blocks:
            key.value = 0.0  # working pose for lineup
        
        obj.select_set(True)
        bpy.context.view_layer.objects.active = obj
        objects.append(obj)
    
    # Ground all and join
    bpy.ops.object.select_all(action="DESELECT")
    for i, obj in enumerate(objects):
        obj.select_set(True)
        if i == 0:
            bpy.context.view_layer.objects.active = obj
    
    bpy.ops.object.join()
    lineup_obj = bpy.context.active_object
    lineup_obj.name = f"{PREFIX}lineup"
    
    # Ground and recenter
    deps = bpy.context.evaluated_depsgraph_get()
    eval_obj = lineup_obj.evaluated_get(deps)
    me = eval_obj.to_mesh()
    try:
        min_z = min(c.co.z for c in me.vertices)
        lineup_obj.location.z -= min_z
        bpy.ops.object.transform_apply(location=True)
    finally:
        eval_obj.to_mesh_clear()
    
    # Get bounds for lineup render
    bounds = recentre([lineup_obj], outdir)
    
    # Render lineup
    setup_lighting(bpy.context.scene)
    setup_render(bpy.context.scene)
    camera = make_camera(bpy.context.scene)
    add_preview_ground(bpy.context.scene)
    
    bpy.context.scene["preview_min"] = bounds[0]
    bpy.context.scene["preview_max"] = bounds[1]
    
    render_preview(bpy.context.scene, camera,
                   os.path.join(outdir, "previews", f"{PREFIX}lineup.png"),
                   0.0, LINEUP_EL)
    
    for line in lines:
        log(line)
    log(f"built {len(lines)} model(s) in {outdir}")


if __name__ == "__main__":
    main()