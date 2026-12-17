"""Build the domes-labs model family for World A.

Seeded bpy script. Builds three study-place models (a glass dome, a
laboratory, an observatory tower) with pal_glass panels in pal_brass frames,
in the World A palette. Each model is assembled from bevelled, flat-shaded
parts (one material per part), exported as a single GLB (+Y up, metres,
pivot at base centre, ground at 0). Renders two 512 px Cycles CPU previews
per model (warm sun, cool sky fill, 16 samples) under previews/ and makes a
Draco copy of each GLB under models/.

Usage:
    blender -b --factory-startup --python make.py -- <outdir>

Only pal_slate, pal_brass, pal_teal, pal_glass and live_* materials are used.
Every model keeps at most 1,800 triangles.

## STUDY note (FIRST-GO, written before the first code edit)

- ASKS: Build one Blender-seeded model family (domes, labs, observatories) for
  World A: 3 variants with pal_glass panels in pal_brass frames, each under
  1,800 triangles, pivot at base centre, ground at 0, metres, exported as GLB,
  with a Draco copy and two 512 px previews, plus check.test.mjs and README.
- BEST: Reuse the landed rocks-cliffs and signal-boxes family pattern
  (same repo, world_lab/assets/*/make.py) for bmesh building, per-part bevel,
  flat shading, GLB export, preview rendering and the check.test.mjs gate;
  adapt materials to the domes-labs palette and the 1,800 triangle budget.
- DATA: rocks-cliffs make.py / check.test.mjs / README (origin/burst/
  t_261217132236cf3757) and signal-boxes make.py (origin/burst/
  t_26121715531594fdbf) — both landed families, same Blender 5.2.6 LTS.
- PLAN: write make.py with 3 seeded part-based builders + bevel + material +
  export + preview render + draco; write check.test.mjs (parses GLB JSON
  chunk, checks <=1800 tris, min y >= -0.001, palette material names); write
  README with triangles/bytes/preview links; run blender, then node --test,
  then pytest, then commit.
- DONE-10/10: make.py builds and prints one line per model (tris + bounds);
  each model has .glb + _draco.glb + two 512 px previews; check.test.mjs
  passes; README lists every model with triangles and bytes; suite passes.
"""

import bpy
import bmesh
import math
import os
import subprocess
import sys

import mathutils

# ---------------------------------------------------------------------------
# Palette (World A). These are the only material names used.
# ---------------------------------------------------------------------------
PAL_SLATE = (0.16, 0.19, 0.24)
PAL_BRASS = (0.78, 0.60, 0.30)
PAL_TEAL = (0.10, 0.62, 0.60)
PAL_GLASS = (0.50, 0.75, 0.95)

MAT_SLATE = "pal_slate"
MAT_BRASS = "pal_brass"
MAT_TEAL = "pal_teal"
MAT_GLASS = "pal_glass"

TRIANGLE_BUDGET = 1800
BEVEL_SEGMENTS = 2
BEVEL_WIDTH = 0.05
BEVEL_ANGLE = math.radians(30.0)

# Two fixed preview angles (azimuth deg, elevation deg), shared by the family.
ANGLE_A = (45.0, 34.0)
ANGLE_B = (215.0, 34.0)
PREVIEW_PX = 512
CYCLES_SAMPLES = 16

GLB_MAX_BYTES = 400 * 1024  # the brief's raw GLB size ceiling
SEED = 20261217  # family seed: same input, same bytes, every run

# ---------------------------------------------------------------------------
# argv / outdir
# ---------------------------------------------------------------------------


def outdir_from_argv():
    argv = sys.argv
    if "--" in argv:
        rest = argv[argv.index("--") + 1:]
        if rest and rest[0].strip():
            return os.path.abspath(rest[0])
    return os.path.dirname(os.path.abspath(__file__))


# ---------------------------------------------------------------------------
# Scene / materials
# ---------------------------------------------------------------------------


_MATERIAL_CACHE = {}


def clear_scene():
    bpy.ops.object.select_all(action="SELECT")
    bpy.ops.object.delete(use_global=False)
    for block in list(bpy.data.meshes):
        bpy.data.meshes.remove(block)
    for block in list(bpy.data.materials):
        bpy.data.materials.remove(block)
    for block in list(bpy.data.textures):
        bpy.data.textures.remove(block)
    for block in list(bpy.data.images):
        bpy.data.images.remove(block)
    for block in list(bpy.data.lights):
        bpy.data.lights.remove(block)
    for block in list(bpy.data.cameras):
        bpy.data.cameras.remove(block)
    _MATERIAL_CACHE.clear()


MATERIAL_DEFS = {
    MAT_SLATE: dict(color=PAL_SLATE, metallic=0.0, roughness=0.75),
    MAT_BRASS: dict(color=PAL_BRASS, metallic=0.8, roughness=0.4),
    MAT_TEAL: dict(color=PAL_TEAL, metallic=0.0, roughness=0.6),
    MAT_GLASS: dict(color=PAL_GLASS, metallic=0.0, roughness=0.05,
                    transmission=0.6),
}


def live_spec(model):
    name = "live_" + model.split("-", 1)[1]
    return name, dict(color=(1.00, 0.85, 0.20), emissive=True, strength=2.0)


def palette_material(name, spec=None):
    if name in _MATERIAL_CACHE:
        return _MATERIAL_CACHE[name]
    if spec is None:
        if name in MATERIAL_DEFS:
            spec = MATERIAL_DEFS[name]
        else:
            # live_* emissive accent material (strength 2).
            spec = dict(color=(1.00, 0.85, 0.20), emissive=True, strength=2.0)
    mat = bpy.data.materials.new(name)
    mat.use_nodes = True
    nt = mat.node_tree
    for n in list(nt.nodes):
        nt.nodes.remove(n)
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    bsdf = nt.nodes.new("ShaderNodeBsdfPrincipled")
    bsdf.inputs["Base Color"].default_value = (*spec["color"], 1.0)
    bsdf.inputs["Metallic"].default_value = spec.get("metallic", 0.0)
    bsdf.inputs["Roughness"].default_value = spec.get("roughness", 0.5)
    bsdf.inputs["Transmission Weight"].default_value = spec.get("transmission", 0.0)
    if spec.get("emissive"):
        bsdf.inputs["Emission Color"].default_value = (*spec["color"], 1.0)
        bsdf.inputs["Emission Strength"].default_value = spec.get("strength", 2.0)
    nt.links.new(bsdf.outputs["BSDF"], out.inputs["Surface"])
    _MATERIAL_CACHE[name] = mat
    return mat


def face_center(me, poly):
    c = mathutils.Vector((0.0, 0.0, 0.0))
    for vi in poly.vertices:
        c += me.vertices[vi].co
    return c / len(poly.vertices)


def triangle_count(me):
    return len(me.loop_triangles)


def bounds(me):
    xs = [v.co.x for v in me.vertices]
    ys = [v.co.y for v in me.vertices]
    zs = [v.co.z for v in me.vertices]
    return (min(xs), max(xs), min(ys), max(ys), min(zs), max(zs))


def seat_at_ground(me):
    """Shift the mesh so its lowest vertex sits at z = 0 and the pivot
    (object origin) is at the centre of the base in x/y."""
    min_z = min(v.co.z for v in me.vertices)
    min_x = min(v.co.x for v in me.vertices)
    max_x = max(v.co.x for v in me.vertices)
    min_y = min(v.co.y for v in me.vertices)
    max_y = max(v.co.y for v in me.vertices)
    cx = 0.5 * (min_x + max_x)
    cy = 0.5 * (min_y + max_y)
    for v in me.vertices:
        v.co.x -= cx
        v.co.y -= cy
        v.co.z -= min_z
    me.update()


def part_object(name, bm, material_name):
    """Turn one bmesh part into a flat-shaded, bevelled object carrying a
    single palette material. Bevel is applied now so joined parts keep it."""
    bm.normal_update()
    me = bpy.data.meshes.new(name)
    bm.to_mesh(me)
    bm.free()
    me.materials.append(palette_material(material_name))
    for p in me.polygons:
        p.material_index = 0
        p.use_smooth = False
    me.update()
    ob = bpy.data.objects.new(name, me)
    bpy.context.collection.objects.link(ob)
    apply_bevel(ob)
    return ob


def apply_bevel(ob):
    mod = ob.modifiers.new("Bevel", "BEVEL")
    mod.width = BEVEL_WIDTH
    mod.segments = BEVEL_SEGMENTS
    mod.limit_method = "ANGLE"
    mod.angle_limit = BEVEL_ANGLE
    bpy.context.view_layer.objects.active = ob
    bpy.ops.object.modifier_apply(modifier="Bevel")


def join_parts(parts):
    """Join several single-material objects into one, keeping each face's
    material index (material slots are concatenated in part order)."""
    bpy.ops.object.select_all(action="DESELECT")
    first = None
    for i, ob in enumerate(parts):
        ob.select_set(True)
        if first is None:
            first = ob
    bpy.context.view_layer.objects.active = first
    bpy.ops.object.join()
    return first


def export_glb(ob, path):
    bpy.ops.object.select_all(action="DESELECT")
    ob.select_set(True)
    bpy.context.view_layer.objects.active = ob
    bpy.ops.export_scene.gltf(
        filepath=path,
        export_format="GLB",
        export_apply=True,
        export_yup=True,
    )


# ---------------------------------------------------------------------------
# Lighting for previews: warm sun + cool sky fill
# ---------------------------------------------------------------------------


def setup_preview_lighting(scene):
    world = bpy.data.worlds.new("World")
    scene.world = world
    world.use_nodes = True
    bg = world.node_tree.nodes.get("Background")
    bg.inputs[0].default_value = (0.20, 0.30, 0.55, 1.0)  # cool sky fill
    bg.inputs[1].default_value = 0.85
    data = bpy.data.lights.new("Sun", "SUN")
    data.energy = 3.2
    data.color = (1.0, 0.72, 0.45)  # warm sun
    data.angle = 0.05
    sun = bpy.data.objects.new("Sun", data)
    scene.collection.objects.link(sun)
    sun.rotation_euler = (math.radians(38.0), 0.0, math.radians(35.0))


def add_preview_ground(scene):
    bpy.ops.mesh.primitive_plane_add(size=48.0, location=(0.0, 0.0, -0.004))
    obj = bpy.context.active_object
    obj.name = "preview-ground"
    mat = bpy.data.materials.new("preview-ground")
    mat.use_nodes = True
    bsdf = mat.node_tree.nodes.get("Principled BSDF")
    bsdf.inputs["Base Color"].default_value = (0.085, 0.105, 0.13, 1.0)
    bsdf.inputs["Roughness"].default_value = 0.92
    obj.data.materials.append(mat)
    return obj


def setup_render(scene):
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
    data.sensor_fit = "VERTICAL"
    data.sensor_height = 40.0
    cam = bpy.data.objects.new("preview-camera", data)
    scene.collection.objects.link(cam)
    return cam


def render_preview(scene, camera, path, az_deg, el_deg, bounds_):
    from mathutils import Vector
    minv, maxv = bounds_
    centre = Vector((0.5 * (minv.x + maxv.x), 0.5 * (minv.y + maxv.y),
                     0.5 * (minv.z + maxv.z)))
    diag = (Vector(maxv) - Vector(minv)).length or 1.0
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


# ---------------------------------------------------------------------------
# Draco copy
# ---------------------------------------------------------------------------


def draco_copy(in_path, out_path):
    """Run @gltf-transform/cli draco quantization offline if cached."""
    cmd = ["npx", "--yes", "--offline", "@gltf-transform/cli@4.5.1", "draco",
           in_path, out_path, "--quantize-color", "12"]
    try:
        subprocess.run(cmd, check=True, capture_output=True, text=True,
                       timeout=180)
    except Exception:
        cmd = ["npx", "--yes", "@gltf-transform/cli@4.5.1", "draco",
               in_path, out_path, "--quantize-color", "12"]
        subprocess.run(cmd, check=True, capture_output=True, text=True,
                       timeout=180)


# ---------------------------------------------------------------------------
# Part primitives
# ---------------------------------------------------------------------------


def cube_part(name, size, loc, material_name):
    bm = bmesh.new()
    bmesh.ops.create_cube(bm, size=1.0)
    bmesh.ops.scale(bm, vec=size, verts=bm.verts)
    bmesh.ops.translate(bm, vec=loc, verts=bm.verts)
    return bm, material_name


def cyl_part(name, radius, depth, loc, material_name, segments=10, caps=True):
    bm = bmesh.new()
    bmesh.ops.create_cone(bm, cap_ends=caps, cap_tris=caps,
                          segments=segments, radius1=radius, radius2=radius,
                          depth=depth)
    bmesh.ops.translate(bm, vec=loc, verts=bm.verts)
    return bm, material_name


def ring_part(name, radius, depth, loc, material_name, segments=12):
    bm = bmesh.new()
    bmesh.ops.create_cone(bm, cap_ends=False, cap_tris=False,
                          segments=segments, radius1=radius, radius2=radius,
                          depth=depth)
    bmesh.ops.translate(bm, vec=loc, verts=bm.verts)
    return bm, material_name


def icosphere_half_part(name, radius, loc, material_name, subdivisions=2):
    """Upper half of an icosphere, base at loc.z (sphere centre at loc.z)."""
    bm = bmesh.new()
    bmesh.ops.create_icosphere(bm, subdivisions=subdivisions, radius=radius)
    keep = [v for v in bm.verts if v.co.z >= 0]
    keep_idx = {v.index: v for v in keep}
    faces = [f for f in bm.faces if all(v.index in keep_idx for v in f.verts)]
    del_faces = [f for f in bm.faces if f not in faces]
    if del_faces:
        bmesh.ops.delete(bm, geom=del_faces)
    refd = set()
    for f in bm.faces:
        for v in f.verts:
            refd.add(v.index)
    for v in list(bm.verts):
        if v.index not in refd:
            bm.verts.remove(v)
    bmesh.ops.translate(bm, vec=loc, verts=bm.verts)
    return bm, material_name


# ---------------------------------------------------------------------------
# Model part builders
# ---------------------------------------------------------------------------


def dome_parts(seed=71):
    """Glass observatory dome in a brass frame ring on a slate plinth,
    live_dome emissive cap at the apex."""
    parts = []
    # Slate plinth, base at z = 0.
    parts.append(cube_part("plinth", (1.6, 1.6, 0.4), (0.0, 0.0, 0.2),
                           MAT_SLATE))
    # Brass frame ring at the dome base.
    parts.append(ring_part("ring", 0.82, 0.12, (0.0, 0.0, 0.4), MAT_BRASS,
                           segments=12))
    # Glass dome: hemisphere, base at z = 0.4.
    parts.append(icosphere_half_part("dome", 0.78, (0.0, 0.0, 0.4),
                                     MAT_GLASS, subdivisions=2))
    # live_dome emissive cap at apex.
    parts.append(cube_part("live_dome", (0.16, 0.16, 0.12),
                           (0.0, 0.0, 0.4 + 0.78 + 0.06), "live_dome"))
    return parts


def lab_parts(seed=72):
    """Laboratory: slate block with pal_glass panels in pal_brass frames,
    brass cornice, live_labs emissive panel in a window."""
    parts = []
    parts.append(cube_part("block", (2.0, 1.6, 2.0), (0.0, 0.0, 1.0),
                           MAT_SLATE))
    parts.append(cube_part("cornice", (2.1, 1.7, 0.14), (0.0, 0.0, 2.07),
                           MAT_BRASS))
    base_z = 0.7
    win_h = 0.9
    # Front / back glass panes in brass frames.
    for y_off in (0.81, -0.81):
        parts.append(cube_part("frame_fb", (0.62, 0.06, win_h),
                               (0.0, y_off, base_z + win_h / 2), MAT_BRASS))
        parts.append(cube_part("pane_fb", (0.58, 0.02, win_h - 0.04),
                               (0.0, y_off, base_z + win_h / 2 + 0.02),
                               MAT_GLASS))
    # Side glass panes in brass frames.
    for x_off in (1.01, -1.01):
        parts.append(cube_part("frame_lr", (0.06, 0.62, win_h),
                               (x_off, 0.0, base_z + win_h / 2), MAT_BRASS))
        parts.append(cube_part("pane_lr", (0.02, 0.58, win_h - 0.04),
                               (x_off, 0.0, base_z + win_h / 2 + 0.02),
                               MAT_GLASS))
    # live_labs emissive panel (front centre, high).
    parts.append(cube_part("live_labs", (0.5, 0.02, 0.5),
                           (0.0, 0.815, 1.6), "live_labs"))
    return parts


def observatory_parts(seed=73):
    """Observatory: slate cylinder tower with brass trim bands, glass
    observation windows and a glass dome roof, live_observatory beacon atop."""
    parts = []
    parts.append(cyl_part("tower", 0.55, 2.2, (0.0, 0.0, 1.1), MAT_SLATE,
                          segments=10))
    parts.append(ring_part("trim_low", 0.58, 0.10, (0.0, 0.0, 0.62),
                           MAT_BRASS, segments=10))
    parts.append(ring_part("trim_high", 0.58, 0.10, (0.0, 0.0, 1.60),
                           MAT_BRASS, segments=10))
    # Glass observation windows: vertical strips set in the cylinder.
    for k, ang in enumerate((0.0, math.radians(72), math.radians(144),
                             math.radians(216), math.radians(288))):
        bm = bmesh.new()
        bmesh.ops.create_cube(bm, size=1.0)
        bmesh.ops.scale(bm, vec=(0.12, 0.16, 0.7), verts=bm.verts)
        x = 0.60 * math.cos(ang)
        y = 0.60 * math.sin(ang)
        bmesh.ops.translate(bm, vec=(x, y, 1.1 + 0.35), verts=bm.verts)
        for v in bm.verts:
            ox, oy = v.co.x, v.co.y
            v.co.x = ox * math.cos(ang) - oy * math.sin(ang)
            v.co.y = ox * math.sin(ang) + oy * math.cos(ang)
        parts.append((bm, MAT_GLASS))
    # Glass dome roof: hemisphere, base at z = 2.2.
    parts.append(icosphere_half_part("roof", 0.60, (0.0, 0.0, 2.2),
                                     MAT_GLASS, subdivisions=1))
    # live_observatory beacon at apex.
    parts.append(cube_part("live_observatory", (0.16, 0.16, 0.14),
                           (0.0, 0.0, 2.2 + 0.60 + 0.08), "live_observatory"))
    return parts


MODELS = [
    ("domes-labs-dome", dome_parts),
    ("domes-labs-lab", lab_parts),
    ("domes-labs-observatory", observatory_parts),
]


# ---------------------------------------------------------------------------
# Per-model build + export
# ---------------------------------------------------------------------------


def build_and_export(name, parts_fn, outdir):
    clear_scene()
    parts = parts_fn()
    objs = []
    for i, (bm, material_name) in enumerate(parts):
        objs.append(part_object(f"{name}-p{i}", bm, material_name))
    ob = join_parts(objs)
    me = ob.data
    seat_at_ground(me)
    tris = triangle_count(me)
    bnds = bounds(me)
    models_dir = os.path.join(outdir, "models")
    previews_dir = os.path.join(outdir, "previews")
    os.makedirs(models_dir, exist_ok=True)
    os.makedirs(previews_dir, exist_ok=True)
    glb = os.path.join(models_dir, name + ".glb")
    export_glb(ob, glb)
    nbytes = os.path.getsize(glb)
    if nbytes > GLB_MAX_BYTES:
        raise SystemExit(f"{name}: {nbytes} bytes > ceiling {GLB_MAX_BYTES}")
    if tris > TRIANGLE_BUDGET:
        raise SystemExit(
            f"{name} exceeds the triangle budget: {tris} > {TRIANGLE_BUDGET}"
        )
    draco_copy(glb, os.path.join(models_dir, name + "_draco.glb"))

    # Previews from two fixed angles.
    scene = bpy.context.scene
    setup_preview_lighting(scene)
    setup_render(scene)
    camera = make_camera(scene)
    add_preview_ground(scene)
    minv = mathutils.Vector((bnds[0], bnds[2], bnds[4]))
    maxv = mathutils.Vector((bnds[1], bnds[3], bnds[5]))
    for az, el in (ANGLE_A, ANGLE_B):
        tag = f"az{int(round(az))}el{int(round(el))}"
        render_preview(scene, camera,
                       os.path.join(previews_dir, f"{name}-{tag}.png"),
                       az, el, (minv, maxv))

    print(f"{name}: tris={tris} bounds=({bnds[0]:.3f},{bnds[1]:.3f},"
          f"{bnds[2]:.3f},{bnds[3]:.3f},{bnds[4]:.3f},{bnds[5]:.3f}) "
          f"bytes={nbytes}")
    return tris, bnds, nbytes


def main():
    outdir = outdir_from_argv()
    os.makedirs(outdir, exist_ok=True)
    for name, parts_fn in MODELS:
        build_and_export(name, parts_fn, outdir)


if __name__ == "__main__":
    main()
