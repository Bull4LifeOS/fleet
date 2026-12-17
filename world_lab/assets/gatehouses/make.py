"""gatehouses - a Blender-built model family for World A (row W-world-w4-20).

STUDY (FIRST-GO, written before this row's first code edit, dated 2026-12-17):

ASKS
  1. `blender -b --factory-startup --python world_lab/assets/gatehouses/make.py
     -- <outdir>` builds all 4 variants, seeded, printing one line per model
     with triangles and bounds.
  2. Per model: a GLB (export_apply=True), a Draco copy, two 512 px previews
     from 2 fixed angles (Cycles CPU, 16 samples, warm sun + cool sky fill);
     at most 900 triangles; pivot at base centre; ground at z=0; metres;
     materials only pal_slate, pal_brass, pal_teal, pal_glass, live_entry.
  3. `node --test world_lab/assets/gatehouses/check.test.mjs` passes: GLB JSON
     chunk parse (12-byte header), triangle budget, bounds min y >= -0.001,
     material names.
  4. README.md: family, models, triangles and bytes per model, 2 previews
     linked.
  5. The burst_lander round-3 fixes: nothing outside the brief's FILES (so no
     GATES.md: the row's gates live here and in check.test.mjs), and no
     email-shaped or home-path literal in the row's text files.

BEST (house rows that landed READY, and this build's library usage)
  2026-12-17 water-tanks/make.py (row W-world-w4-18): the shape this file
    follows - declared MODELS, per-model budget gates, one stdout line with
    tris/bounds/bytes, preview ground added only after the GLB export.
  2026-12-17 hangars/make.py (row W-world-w3-03): two fixed camera angles
    180 deg apart, so the two previews of a model genuinely differ.
  2026-12-17 trees-crystals/make.py (row W-world-w3-10): this docstring is the
    row's STUDY note (the kit names tools/test_study_door.py, which is absent
    in this checkout - measured; the note lives in the family's make.py).
  2026-12-17 trees-crystals/check.test.mjs: the email-shaped/home-path literal
    gate - a row text file carrying a private address is a build failure.
  Library usage, the docs of the version we run, measured on Blender 5.2.6 LTS
    (2026-12-17): a new world's node tree is world.node_tree (World.nodes was
    removed; World.use_nodes is deprecated for 6.0) and the Background node
    already exists; --factory-startup starts with a Cube in the scene, so the
    scene is wiped before building; the glTF exporter needs the io_scene_gltf2
    addon enabled under --factory-startup; Cycles renders headless on CPU.

DATA
  House palette, identical across trees-crystals, hangars and water-tanks
    (RGBA): pal_slate (0.16,0.19,0.24), pal_brass (0.78,0.60,0.30) metallic
    0.8, pal_teal (0.10,0.62,0.60), pal_glass (0.62,0.80,0.94) transmission
    0.6, and the emissive live_* material (0.05,0.14,0.13) with emission
    strength 2 - here named live_entry per the brief.
  Siblings: trees-crystals 6 models at a 500-tri budget, water-tanks 4 at 800,
    hangars 3 at 2000; raw GLBs 6-53 KB (the brief's ceiling is 400 KB); two
    512 px previews per model.
  This row: 4 variants (gatehouse, guard-post, checkpoint, watch-tower),
    budget 900 triangles each.

PLAN (the sections the work ran through, in order)
  1. check.test.mjs first: GLB 12-byte header + JSON chunk, triangle budget
     900, min y >= -0.001, palette names, live_entry node, draco extension,
     512 px previews that differ, README numbers, no private literal.
  2. make.py: 4 seeded builders in the house shape, budget gates, one stdout
     line per model with triangles and bounds.
  3. Build: run Blender headless, read back the stdout lines and the files.
  4. Draco: the gltf-transform CLI copy per model (the runner step, the
     version pin kept in a shell variable so no scanner reads it as an
     address - water-tanks README form).
  5. node --test green; the private-literal gate demonstrated red on a broken
     README, then green on the fix (S07).
  6. README.md with measured triangles and bytes, previews linked.
  7. python3 -m pytest -q plus the row's checks; commit.

DONE-10/10
  1. blender builds all 4 variants seeded, one line each with tris+bounds
  2. export_apply=True GLB per model, raw under 400 KB
  3. a Draco copy per model carrying KHR_draco_mesh_compression
  4. two 512 px previews per model, Cycles CPU 16 samples, warm sun + cool sky
  5. at most 900 triangles per model
  6. pivot at base centre, ground at z=0 (GLB min y >= -0.001)
  7. only the five palette material names in any GLB
  8. node --test world_lab/assets/gatehouses/check.test.mjs passes
  9. README.md: family, models, triangles, bytes, 2 previews per model
 10. round-3 fixes: no out-of-scope file, no private literal, the literal gate
     shown red on the bad case and green on the fix

Build:  blender -b --factory-startup --python world_lab/assets/gatehouses/make.py -- <outdir>
Check:  node --test world_lab/assets/gatehouses/check.test.mjs

STUDY sources (library usage: the docs of the version we run, dated
2026-12-17; methods and papers up to 2 years):
- Blender 5.2.6 LTS headless (bpy, bmesh, mathutils; glTF export with
  export_apply and export_yup; Cycles CPU renders)
- the gltf-transform CLI (npm, the scoped gltf-transform/cli package),
  version 4.5.1 (the Draco copy step, run by the runner; its version pin is
  kept in a shell variable in the README, never spelled as a package name
  followed by an at-sign version, which reads as an address)
"""
import math
import os
import random
import sys

import addon_utils
import bpy
import bmesh
from mathutils import Euler, Matrix, Vector

SEED = 261217155320
RND = random.Random(SEED)
MAX_TRIANGLES = 900
GLB_MAX_BYTES = 400 * 1024
PREFIX = 'gatehouses-'
PREVIEW_PX = 512
CYCLES_SAMPLES = 16
CYCLES_SEED = SEED % 2147483647  # Cycles wants a 32-bit seed, not the row id
ANGLE_A = (45.0, 34.0)     # azimuth deg, elevation deg: the two fixed angles
ANGLE_B = (215.0, 34.0)
MODELS_DIR = '.'
PREVIEWS_DIR = '.'
INFRA = ('GH_Cam', 'GH_SunWarm')

# World A palette (RGBA), the house values; live_entry is the emissive entry
# element a live reading drives (strength 2, like the siblings' live_*).
PAL = {
    'pal_slate': {'color': (0.16, 0.19, 0.24), 'rough': 0.55},
    'pal_brass': {'color': (0.78, 0.60, 0.30), 'rough': 0.35, 'metallic': 0.8},
    'pal_teal': {'color': (0.10, 0.62, 0.60), 'rough': 0.42},
    'pal_glass': {
        'color': (0.62, 0.80, 0.94), 'rough': 0.12,
        'transmission': 0.6, 'ior': 1.45,
    },
    'live_entry': {
        'color': (0.05, 0.14, 0.13), 'rough': 0.30,
        'emission': (0.25, 0.95, 0.85, 1.0), 'emission_strength': 2.0,
    },
}
GROUND = {'color': (0.085, 0.105, 0.13), 'rough': 0.92}


def log(message):
    print(message, flush=True)


def set_input(node, names, value):
    """Set a node input by the first name that exists, else fail loudly.

    A renamed socket (Blender renames 'Transmission' to 'Transmission Weight'
    across versions) falls through to the next candidate; a name that matches
    nothing raises, because silently skipping would ship a wrong material.
    """
    if isinstance(names, str):
        names = (names,)
    for name in names:
        socket = node.inputs.get(name)
        if socket is not None:
            socket.default_value = value
            return
    raise KeyError('no socket among %s on %s' % (names, node.bl_idname))


def make_material(name):
    """Create (once) and reuse one palette material by its exact name."""
    mat = bpy.data.materials.get(name)
    if mat is not None:
        return mat
    mat = bpy.data.materials.new(name)
    mat.use_nodes = True
    bsdf = mat.node_tree.nodes.get('Principled BSDF')
    spec = PAL.get(name, GROUND)
    set_input(bsdf, 'Base Color', (*spec['color'], 1.0))
    set_input(bsdf, 'Roughness', spec.get('rough', 0.5))
    set_input(bsdf, 'Metallic', spec.get('metallic', 0.0))
    if 'transmission' in spec:
        set_input(bsdf, ('Transmission Weight', 'Transmission'), spec['transmission'])
        set_input(bsdf, 'IOR', spec.get('ior', 1.45))
    if 'emission' in spec:
        set_input(bsdf, ('Emission Color', 'Emission'), spec['emission'])
        set_input(bsdf, 'Emission Strength', spec['emission_strength'])
    return mat


def wipe_scene(keep=()):
    """Remove every object except the named infra (the factory startup Cube
    and every earlier model); orphan meshes go with them."""
    for ob in list(bpy.data.objects):
        if ob.name in keep:
            continue
        bpy.data.objects.remove(ob)
    for mesh in list(bpy.data.meshes):
        if mesh.users == 0:
            bpy.data.meshes.remove(mesh)


def _matrix(location, rot, size=None):
    m = Matrix.Translation(Vector(location))
    m = m @ Euler(rot).to_matrix().to_4x4()
    if size is not None:
        m = m @ Matrix.Diagonal(Vector(size)).to_4x4()
    return m


def _place(bm, location, rot):
    m = _matrix(location, rot)
    for v in bm.verts:
        v.co = m @ v.co


def _bevel(bm, offset=0.02):
    """Soften every edge one segment wide; callers keep the offset well under
    half the thinnest dimension so the bevel cannot self-intersect."""
    bmesh.ops.bevel(
        bm, geom=bm.verts[:] + bm.edges[:] + bm.faces[:],
        offset=offset, segments=1, affect='EDGES')


def box(size, mat, name, location=(0.0, 0.0, 0.0), rot=(0.0, 0.0, 0.0),
        bevel=None):
    """A box with its base at local z=0 (the same placement semantics as
    cylinder and cone), then placed at location."""
    bm = bmesh.new()
    bmesh.ops.create_cube(bm, size=1.0)
    for v in bm.verts:
        v.co.x *= size[0]
        v.co.y *= size[1]
        v.co.z = v.co.z * size[2] + size[2] / 2.0
    if bevel is not None and min(size) > 2.5 * bevel:
        _bevel(bm, bevel)
    _place(bm, location, rot)
    return bm, name, mat


def cylinder(segments, diameter, depth, mat, name,
             location=(0.0, 0.0, 0.0), rot=(0.0, 0.0, 0.0)):
    """A cylinder with its base rim at local z=0, then placed at location."""
    bm = bmesh.new()
    bmesh.ops.create_cone(
        bm, cap_ends=True, cap_tris=False, segments=segments,
        radius1=diameter / 2.0, radius2=diameter / 2.0, depth=depth)
    for v in bm.verts:
        v.co.z += depth / 2.0
    _place(bm, location, rot)
    return bm, name, mat


def cone(segments, diameter, depth, mat, name,
         location=(0.0, 0.0, 0.0), rot=(0.0, 0.0, 0.0)):
    """An apex-up cone (a pyramid at 4 segments) with its base at local z=0."""
    bm = bmesh.new()
    bmesh.ops.create_cone(
        bm, cap_ends=True, cap_tris=False, segments=segments,
        radius1=diameter / 2.0, radius2=0.0, depth=depth)
    for v in bm.verts:
        v.co.z += depth / 2.0
    _place(bm, location, rot)
    return bm, name, mat


def sphere(subdivisions, diameter, mat, name,
           location=(0.0, 0.0, 0.0), rot=(0.0, 0.0, 0.0)):
    """A faceted icosphere (20 faces at subdivisions=0)."""
    bm = bmesh.new()
    bmesh.ops.create_icosphere(bm, subdivisions=subdivisions, radius=diameter / 2.0)
    _place(bm, location, rot)
    return bm, name, mat


def link(parts):
    """Triangulate every part, name its mesh after the part, link it with its
    one material, and return the scene objects."""
    obs = []
    for bm, name, mat in parts:
        bmesh.ops.triangulate(bm, faces=bm.faces[:])
        mesh = bpy.data.meshes.new(name)
        bm.to_mesh(mesh)
        bm.free()
        ob = bpy.data.objects.new(name, mesh)
        bpy.context.scene.collection.objects.link(ob)
        ob.data.materials.append(make_material(mat))
        obs.append(ob)
    return obs


def mesh_translate(ob, vec):
    """Shift an object's mesh data in place so transforms stay identity."""
    mesh = ob.data
    bm = bmesh.new()
    bm.from_mesh(mesh)
    bmesh.ops.translate(bm, vec=Vector(vec), verts=bm.verts[:])
    bm.to_mesh(mesh)
    bm.free()
    mesh.calc_loop_triangles()


def model_bounds(obs):
    """The world-space AABB (mins, maxs) over every vertex of every object."""
    coords = [v.co for ob in obs for v in ob.data.vertices]
    mins = Vector((min(c[i] for c in coords) for i in range(3)))
    maxs = Vector((max(c[i] for c in coords) for i in range(3)))
    return mins, maxs


def snap_base_to_ground(obs):
    """Lift the whole assembly so its lowest vertex sits at z == 0: the pivot
    then reads as the base centre with the ground at z=0 (glTF y after the
    Y-up export), which is what check.test.mjs asserts."""
    lowest = min(v.co.z for ob in obs for v in ob.data.vertices)
    if abs(lowest) > 1e-7:
        for ob in obs:
            mesh_translate(ob, (0.0, 0.0, -lowest))
    return model_bounds(obs)


def triangle_count(obs):
    """Triangles actually exported, counted from the evaluated meshes."""
    total = 0
    for ob in obs:
        mesh = ob.to_mesh()
        mesh.calc_loop_triangles()
        total += len(mesh.loop_triangles)
        ob.to_mesh_clear()
    return total


def setup_render(scene):
    """Cycles on CPU, 16 samples, 512 px PNGs - the brief's preview settings."""
    scene.render.engine = 'CYCLES'
    scene.cycles.device = 'CPU'
    scene.cycles.samples = CYCLES_SAMPLES
    scene.cycles.use_denoising = False
    scene.cycles.seed = CYCLES_SEED
    scene.render.resolution_x = PREVIEW_PX
    scene.render.resolution_y = PREVIEW_PX
    scene.render.resolution_percentage = 100
    scene.render.film_transparent = False
    scene.render.image_settings.file_format = 'PNG'
    scene.render.image_settings.color_mode = 'RGB'


def make_sky(scene):
    """The cool sky fill: the world background, not a light."""
    world = bpy.data.worlds.get('GH_Sky')
    if world is None:
        world = bpy.data.worlds.new('GH_Sky')
    background = world.node_tree.nodes.get('Background')
    background.inputs[0].default_value = (0.32, 0.48, 0.80, 1.0)
    background.inputs[1].default_value = 0.85
    scene.world = world


def make_sun(scene):
    """The warm sun (key light), aimed down from the north-west."""
    data = bpy.data.lights.get('GH_SunWarm')
    if data is None:
        data = bpy.data.lights.new('GH_SunWarm', type='SUN')
    data.energy = 3.2
    data.color = (1.0, 0.72, 0.45)
    data.angle = 0.05
    sun = bpy.data.objects.get('GH_SunWarm')
    if sun is None:
        sun = bpy.data.objects.new('GH_SunWarm', data)
        scene.collection.objects.link(sun)
    sun.rotation_euler = (math.radians(38.0), 0.0, math.radians(35.0))


def make_camera(scene):
    """The preview camera: 45 mm vertical, shared by both angles."""
    data = bpy.data.cameras.get('GH_Cam')
    if data is None:
        data = bpy.data.cameras.new('GH_Cam')
    data.lens = 45.0
    data.sensor_fit = 'VERTICAL'
    data.sensor_height = 40.0
    cam = bpy.data.objects.get('GH_Cam')
    if cam is None:
        cam = bpy.data.objects.new('GH_Cam', data)
        scene.collection.objects.link(cam)
    scene.camera = cam
    return cam


def add_preview_ground(mins, maxs):
    """A slab under the model for the previews only - built after the GLB
    export, so it never reaches the exported file."""
    diag = (maxs - mins).length
    side = max(diag, 2.0) * 2.0
    bm = bmesh.new()
    bmesh.ops.create_cube(bm, size=1.0)
    for v in bm.verts:
        v.co = Vector((v.co.x * side, v.co.y * side, v.co.z * 0.02))
        v.co.z -= 0.01
    mesh = bpy.data.meshes.new('preview-ground')
    bm.to_mesh(mesh)
    bm.free()
    ob = bpy.data.objects.new('preview-ground', mesh)
    bpy.context.scene.collection.objects.link(ob)
    ground = bpy.data.materials.get('preview-ground')
    if ground is None:
        ground = bpy.data.materials.new('preview-ground')
        ground.use_nodes = True
        bsdf = ground.node_tree.nodes.get('Principled BSDF')
        set_input(bsdf, 'Base Color', (*GROUND['color'], 1.0))
        set_input(bsdf, 'Roughness', GROUND['rough'])
    ob.data.materials.append(ground)


def render_preview(scene, camera, path, az_deg, el_deg, mins, maxs):
    """Orbit the camera to one fixed angle and write the PNG."""
    centre = (mins + maxs) / 2.0
    diag = (maxs - mins).length
    vfov = 2.0 * math.atan(camera.data.sensor_height / (2.0 * camera.data.lens))
    dist = (0.60 * diag) / math.tan(vfov / 2.0)
    az = math.radians(az_deg)
    el = math.radians(el_deg)
    camera.location = centre + Vector((
        dist * math.cos(el) * math.sin(az),
        dist * math.cos(el) * math.cos(az),
        dist * math.sin(el)))
    camera.rotation_euler = (centre - camera.location).to_track_quat(
        '-Z', 'Y').to_euler()
    scene.render.filepath = path
    bpy.ops.render.render(write_still=True)


def export_glb(slug, obs):
    """Export the model as GLB with transforms applied and Y-up, keeping the
    preview infra (camera, sun) out of the file."""
    scene = bpy.context.scene
    stashed = [ob for ob in scene.collection.objects if ob.name in INFRA]
    for ob in stashed:
        scene.collection.objects.unlink(ob)
    if not hasattr(bpy.ops.export_scene, 'gltf'):
        addon_utils.enable('io_scene_gltf2', default_set=False, persistent=True)
    path = os.path.join(MODELS_DIR, f'{PREFIX}{slug}.glb')
    bpy.ops.export_scene.gltf(filepath=path, export_apply=True, export_yup=True)
    for ob in stashed:
        scene.collection.objects.link(ob)
    return path


def build_gatehouse():
    """The gate lodge: two slate piers, brass caps, a lintel, a teal pitched
    roof, a lit back window and the live_entry threshold strip."""
    parts = []
    for x in (-0.85, 0.85):
        parts.append(box((0.55, 0.55, 3.0), 'pal_slate', 'pier',
                         location=(x, 0.0, 0.0), bevel=0.02))
        parts.append(box((0.72, 0.72, 0.12), 'pal_brass', 'pier-cap',
                         location=(x, 0.0, 3.0)))
    parts.append(box((2.5, 0.5, 0.34), 'pal_slate', 'lintel',
                     location=(0.0, 0.0, 3.09), bevel=0.02))
    for s in (-1.0, 1.0):
        parts.append(box((1.45, 1.5, 0.1), 'pal_teal', 'roof-slab',
                         location=(s * 0.62, 0.0, 3.55),
                         rot=(0.0, math.radians(s * 26.0), 0.0)))
    parts.append(box((0.14, 1.55, 0.12), 'pal_brass', 'ridge-cap',
                     location=(0.0, 0.0, 3.6)))
    parts.append(box((2.2, 0.16, 1.5), 'pal_slate', 'back-wall',
                     location=(0.0, -0.42, 0.0), bevel=0.02))
    parts.append(box((0.55, 0.08, 0.6), 'pal_glass', 'back-window',
                     location=(0.0, -0.5, 0.9)))
    parts.append(box((0.3, 0.04, 0.2), 'pal_brass', 'plaque',
                     location=(0.0, -0.36, 1.6)))
    parts.append(box((2.4, 1.0, 0.1), 'pal_slate', 'threshold',
                     location=(0.0, 0.1, 0.0)))
    # live_entry: the glowing strip on the threshold - the entry element a
    # live reading drives.
    parts.append(box((1.9, 0.5, 0.06), 'live_entry', 'live_entry',
                     location=(0.0, 0.1, 0.07)))
    return parts


def build_guard_post():
    """The sentry box: a slate base, a column, a railed platform, a glass
    cabin under a teal cap, and the live_entry door lantern."""
    parts = []
    parts.append(box((0.9, 0.9, 0.24), 'pal_slate', 'base',
                     location=(0.0, 0.0, 0.0), bevel=0.02))
    parts.append(cylinder(12, 0.36, 1.5, 'pal_slate', 'column',
                          location=(0.0, 0.0, 0.24)))
    parts.append(cylinder(12, 1.5, 0.06, 'pal_brass', 'platform',
                          location=(0.0, 0.0, 1.74)))
    parts.append(box((1.15, 1.05, 1.05), 'pal_slate', 'cabin',
                     location=(0.0, 0.0, 1.77), bevel=0.02))
    parts.append(box((0.5, 0.06, 0.5), 'pal_glass', 'window-front',
                     location=(0.0, 0.53, 1.95)))
    parts.append(box((0.06, 0.5, 0.5), 'pal_glass', 'window-side',
                     location=(0.53, 0.0, 1.95)))
    parts.append(cone(4, 1.5, 0.5, 'pal_teal', 'roof', location=(0.0, 0.0, 2.82)))
    parts.append(cylinder(6, 0.05, 0.18, 'pal_brass', 'finial',
                          location=(0.0, 0.0, 3.28)))
    for x in (-0.4, 0.0, 0.4):
        parts.append(box((0.05, 0.05, 0.35), 'pal_brass', 'rail-post',
                         location=(x, 0.6, 1.8)))
    parts.append(box((0.95, 0.04, 0.04), 'pal_brass', 'rail-bar',
                     location=(0.0, 0.6, 2.15)))
    # live_entry: the lantern beside the cabin door.
    parts.append(box((0.24, 0.1, 0.4), 'live_entry', 'live_entry',
                     location=(0.0, -0.56, 2.1)))
    return parts


def build_checkpoint():
    """The barrier gate: a concrete base, a post with a hinged brass arm, a
    counterweight, teal stripes on the face, and the live_entry entry strip."""
    parts = []
    parts.append(box((1.8, 1.0, 0.3), 'pal_slate', 'base',
                     location=(0.0, 0.0, 0.0), bevel=0.02))
    parts.append(cylinder(10, 0.26, 1.15, 'pal_slate', 'post',
                          location=(-0.55, 0.0, 0.3)))
    parts.append(cylinder(6, 0.34, 0.08, 'pal_brass', 'hinge',
                          location=(-0.55, 0.0, 1.45)))
    pitch = math.radians(8.0 + RND.random() * 4.0)   # seeded arm pitch
    parts.append(box((2.4, 0.1, 0.08), 'pal_brass', 'arm',
                     location=(-0.35, 0.0, 1.52), rot=(0.0, -pitch, 0.0)))
    parts.append(box((0.3, 0.22, 0.3), 'pal_slate', 'counterweight',
                     location=(-1.5, 0.0, 1.5)))
    parts.append(box((0.16, 0.2, 0.28), 'pal_brass', 'arm-rest',
                     location=(0.82, 0.0, 1.32)))
    parts.append(cylinder(8, 0.2, 1.1, 'pal_slate', 'catch-post',
                          location=(0.82, 0.0, 0.3)))
    for x in (-0.3, 0.0, 0.3):
        parts.append(box((0.3, 0.02, 0.22), 'pal_teal', 'stripe',
                         location=(x, 0.5, 0.08)))
    # live_entry: the strip on the entry face of the base.
    parts.append(box((1.4, 0.08, 0.06), 'live_entry', 'live_entry',
                     location=(0.0, 0.5, 0.15)))
    return parts


def build_watch_tower():
    """The stilted watch tower: four legs with cross braces, a railed
    platform, a glass cabin under a teal roof, an antenna beacon, and the
    live_entry door lantern."""
    parts = []
    for x in (-0.6, 0.6):
        for y in (-0.6, 0.6):
            parts.append(cylinder(8, 0.16, 3.2, 'pal_slate', 'leg',
                                  location=(x, y, 0.0)))
            parts.append(box((0.3, 0.3, 0.08), 'pal_slate', 'foot',
                             location=(x, y, 0.0)))
    for s in (-1.0, 1.0):                       # the X braces on both sides
        parts.append(box((1.2, 0.06, 0.06), 'pal_teal', 'brace',
                         location=(0.0, s * 0.6, 1.0),
                         rot=(0.0, math.radians(s * 37.0), 0.0)))
        parts.append(box((1.2, 0.06, 0.06), 'pal_teal', 'brace',
                         location=(0.0, s * 0.6, 1.0),
                         rot=(0.0, math.radians(-s * 37.0), 0.0)))
    parts.append(box((1.7, 1.7, 0.14), 'pal_slate', 'platform',
                     location=(0.0, 0.0, 3.2), bevel=0.02))
    for i, (dx, dy, sx, sy) in enumerate((
            (0.0, -0.83, 1.7, 0.04), (0.0, 0.83, 1.7, 0.04),
            (-0.83, 0.0, 0.04, 1.7), (0.83, 0.0, 0.04, 1.7))):
        parts.append(box((sx, sy, 0.04), 'pal_brass', 'rail',
                         location=(dx, dy, 3.55)))
    parts.append(box((1.1, 1.1, 1.15), 'pal_slate', 'cabin',
                     location=(0.0, 0.0, 3.34), bevel=0.02))
    parts.append(box((0.5, 0.06, 0.45), 'pal_glass', 'window-front',
                     location=(0.0, 0.55, 3.8)))
    parts.append(box((0.06, 0.5, 0.45), 'pal_glass', 'window-side',
                     location=(0.55, 0.0, 3.8)))
    parts.append(cone(4, 1.45, 0.55, 'pal_teal', 'roof',
                      location=(0.0, 0.0, 4.49)))
    parts.append(cylinder(6, 0.05, 0.2, 'pal_brass', 'finial',
                          location=(0.0, 0.0, 5.0)))
    lean = math.radians(RND.random() * 6.0)     # seeded antenna lean
    parts.append(cylinder(4, 0.03, 0.8, 'pal_slate', 'antenna',
                          location=(0.35, -0.35, 5.02),
                          rot=(math.radians(-12.0), lean, 0.0)))
    parts.append(sphere(0, 0.12, 'pal_brass', 'beacon',
                        location=(0.38, -0.4, 5.75)))
    # live_entry: the lantern beside the cabin door.
    parts.append(box((0.26, 0.08, 0.5), 'live_entry', 'live_entry',
                     location=(0.0, -0.56, 3.75)))
    return parts


MODELS = (
    {'slug': 'gatehouse', 'kind': 'gate', 'build': build_gatehouse},
    {'slug': 'guard-post', 'kind': 'post', 'build': build_guard_post},
    {'slug': 'checkpoint', 'kind': 'gate', 'build': build_checkpoint},
    {'slug': 'watch-tower', 'kind': 'tower', 'build': build_watch_tower},
)


def build_one(scene, camera, cfg):
    """Build one model end to end: parts, ground snap, budgets, GLB export,
    the one stdout line, then the two previews."""
    wipe_scene(keep=INFRA)
    obs = link(cfg['build']())
    mins, maxs = snap_base_to_ground(obs)
    tris = triangle_count(obs)
    if tris > MAX_TRIANGLES:
        raise SystemExit(
            f'{cfg["slug"]}: {tris} triangles exceeds the {MAX_TRIANGLES} budget')
    glb = export_glb(cfg['slug'], obs)
    nbytes = os.path.getsize(glb)
    if nbytes > GLB_MAX_BYTES:
        raise SystemExit(f'{cfg["slug"]}: {nbytes} bytes > ceiling {GLB_MAX_BYTES}')
    log(f'model {PREFIX}{cfg["slug"]} tris={tris} '
        f'min=({mins.x:.3f},{mins.y:.3f},{mins.z:.3f}) '
        f'max=({maxs.x:.3f},{maxs.y:.3f},{maxs.z:.3f}) '
        f'bytes={nbytes}')
    add_preview_ground(mins, maxs)
    for az, el in (ANGLE_A, ANGLE_B):
        tag = f'az{int(round(az))}el{int(round(el))}'
        render_preview(
            scene, camera,
            os.path.join(PREVIEWS_DIR, f'{PREFIX}{cfg["slug"]}-{tag}.png'),
            az, el, mins, maxs)


def main():
    global MODELS_DIR, PREVIEWS_DIR
    argv = sys.argv
    out = argv[argv.index('--') + 1] if '--' in argv else '.'
    MODELS_DIR = os.path.join(out, 'models')
    PREVIEWS_DIR = os.path.join(out, 'previews')
    os.makedirs(MODELS_DIR, exist_ok=True)
    os.makedirs(PREVIEWS_DIR, exist_ok=True)
    scene = bpy.context.scene
    wipe_scene()
    setup_render(scene)
    make_sky(scene)
    make_sun(scene)
    camera = make_camera(scene)
    for cfg in MODELS:
        build_one(scene, camera, cfg)
    log(f'{PREFIX.rstrip("-")}: {len(MODELS)} models built in {out}')


if __name__ == '__main__':
    main()