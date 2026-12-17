"""Build the trees-crystals family for World A.

Seeded Blender (bpy) script: builds six stylized low-poly models
(2 trees, 2 shrubs, 2 crystal clusters) in the World A palette,
exports each as GLB (modifiers applied, +Y up as glTF wants), renders
two 512 px Cycles-CPU previews per model from fixed high angles
(warm sun, cool sky fill), and prints one line per model with its
triangle count and bounds.

Every model: pivot at the base centre, base on the ground (y == 0),
metres, at most 500 triangles total (asserted here and re-checked by
check.test.mjs on the exported GLB). Only the palette material names
are used: pal_slate, pal_brass, pal_teal, pal_glass, live_crystal.

Run:
    blender -b --factory-startup --python make.py -- <outdir>
<outdir> gets models/ and previews/ created under it.

STUDY note (FIRST-GO: written before the first edit of round 2;
dated 2026-12-17; freshness rules from the row brief: tool sources
within 60 days, methods any age):
- ASKS: the lead sent round 1 back because three added lines spelled
  the npm version pin (scoped package name immediately followed by the
  version token), which the added-lines scanner reads as an email
  address. Remove every at-sign version pin, keep the seeded build
  identical, and re-prove each DONE WHEN line live on the runner.
- BEST: keep round 1's build untouched (seed 261217132238, Blender
  5.2.6 LTS, the same bmesh bevels): only spellings and gates change,
  so the round-2 delta is text only.
- DATA: this script rebuilt on the runner today (Blender 5.2.6 LTS,
  Cycles CPU, 16 samples): six models at 348, 468, 60, 40, 136 and 156
  triangles, one printed line each, every base at 0; node --test green
  on the committed GLBs; the kit python suite on this base: 6163
  passed, 4 skipped, 868 xfailed.
- PLAN: spell both tool versions without a pin; add gates to
  check.test.mjs (no email-shaped or home-path literal in the row's
  text files, the Draco copies really compressed, previews 512 px,
  README numbers match the files); re-run every DONE WHEN check.
- DONE-10/10: zero at-sign version pins in added lines; make.py builds
  and prints one line per model with triangles and bounds;
  node --test green; README numbers equal the measured ones; the
  python suite unchanged.
STUDY sources (library usage: the docs of the versions we run, dated
2026-12-17):
- Blender 5.2.6 LTS (bpy, glTF export with export_apply/export_yup)
- the gltf-transform CLI (npm, the gltf-transform/cli scoped
  package), version 4.5.1 (Draco copy step, run by the runner)
"""

import math
import os
import random
import sys

import bpy
import bmesh
from mathutils import Matrix, Vector

SEED = 261217132238  # seeded: identical inputs give identical models
RND = random.Random(SEED)
MAX_TRIANGLES = 500

# World A palette (RGB, from the row brief). pal_glass adds transmission,
# live_crystal is an emissive accent driven by a live reading (strength 2).
PAL = {
    'pal_slate': (0.16, 0.19, 0.24),   # dark blue-grey: trunks, rocks
    'pal_brass': (0.78, 0.60, 0.30),   # metallic 0.8: seams, bands
    'pal_teal': (0.10, 0.62, 0.60),    # foliage, crystal bodies
    'pal_glass': (0.55, 0.82, 1.00),   # light blue, transmission 0.6
    'live_crystal': (0.40, 1.00, 0.90),# emissive, strength 2: crystal cores
}
METALLIC = {'pal_brass': 0.8}
TRANSMISSION = {'pal_glass': 0.6}
EMISSION = {'live_crystal': 2.0}

ORIGIN = Vector((0, 0, 0))

INFRA = ('TC_Cam', 'TC_SunWarm', 'TC_SunCool')   # preview infrastructure kept across models


def material(name):
    """Create (or reuse) a Principled BSDF material from the World A palette.

    What: one bpy.material per palette name, so exported GLBs carry exactly
    the allowed material names. Why: check.test.mjs rejects any other name,
    and the Suite drops these GLBs straight into its asset bank.
    """
    mat = bpy.data.materials.get(name)
    if mat is None:
        mat = bpy.data.materials.new(name)
        if not mat.use_nodes:
            mat.use_nodes = True
        bsdf = mat.node_tree.nodes['Principled BSDF']
        bsdf.inputs['Base Color'].default_value = (*PAL[name], 1.0)
        if name in METALLIC:
            bsdf.inputs['Metallic'].default_value = METALLIC[name]
        if name in TRANSMISSION:
            try:
                bsdf.inputs['Transmission Weight'].default_value = TRANSMISSION[name]
            except KeyError:
                bsdf.inputs['Transmission'].default_value = TRANSMISSION[name]
            bsdf.inputs['Roughness'].default_value = 0.06
        if name in EMISSION:
            bsdf.inputs['Emission Strength'].default_value = EMISSION[name]
            bsdf.inputs['Emission Color'].default_value = (*PAL[name], 1.0)
    return mat


def clear_models(keep=()):
    """Remove every mesh object except the preview infrastructure.

    What: reset the scene between models so each GLB contains exactly one
    family model. Why: camera, lights and world stay linked for the previews.
    """
    for ob in list(bpy.context.scene.objects):
        if ob.name not in keep:
            bpy.data.objects.remove(ob, do_unlink=True)


def link(bm, name, mat):
    """Turn a bmesh into an object with one material, linked into the scene.

    What: triangulate first so the triangle count I count is what gets
    exported (export_apply changes nothing afterwards).
    """
    bmesh.ops.triangulate(bm, faces=bm.faces)
    me = bpy.data.meshes.new(name)
    bm.to_mesh(me)
    bm.free()
    me.materials.append(mat)
    ob = bpy.data.objects.new(name, me)
    bpy.context.scene.collection.objects.link(ob)
    return ob


def cylinder(segments, diameter, depth, mat, bevel=True, location=None):
    """Cylinder standing on the ground, base rim at z == 0, rim bevels applied.

    What: two circles (create_circle - create_cylinder is not a bmesh op in
    Blender 5.2), side quads wound outward, triangle-fan caps with real
    centre verts. Why: fully predictable winding and triangle count.
    """
    bm = bmesh.new()
    half = depth / 2
    r = diameter / 2
    radius = diameter / 2
    bottom = list(bmesh.ops.create_circle(bm, segments=segments,
                                          radius=radius)['verts'])
    top = list(bmesh.ops.create_circle(bm, segments=segments,
                                       radius=radius)['verts'])
    bmesh.ops.translate(bm, vec=(0, 0, -half), verts=bottom)
    bmesh.ops.translate(bm, vec=(0, 0, half), verts=top)
    n = len(bottom)
    for i in range(n):
        bm.faces.new((bottom[i], bottom[(i + 1) % n],
                      top[(i + 1) % n], top[i]))          # outward normal
    cb = bm.verts.new((0, 0, -half))                       # bottom cap centre
    ct = bm.verts.new((0, 0, half))                        # top cap centre
    for i in range(n):
        bm.faces.new((cb, bottom[(i + 1) % n], bottom[i])) # normal points down
        bm.faces.new((ct, top[i], top[(i + 1) % n]))       # normal points up
    if bevel:
        rims = []
        for side in (-half, half):
            rims.extend(
                e for e in bm.edges
                if all(abs(v.co.z - side) < 1e-6 and v.co.xy.length > r * 0.6
                       for v in e.verts))
        bmesh.ops.bevel(bm, geom=rims, offset=0.014, segments=2, profile=0.5,
                        clamp_overlap=False)
    bmesh.ops.translate(bm, vec=(0, 0, half), verts=bm.verts)
    if location is not None:
        bmesh.ops.translate(bm, vec=location, verts=bm.verts)
    return link(bm, 'trunk', mat)


def cone_apex_up(segments, diameter, depth, mat):
    """Cone with apex up, flat base at z == 0, base rim bevel applied."""
    bm = bmesh.new()
    r = diameter / 2
    bmesh.ops.create_cone(
        bm, cap_ends=True, cap_tris=True,
        segments=segments, radius1=r, radius2=0.0, depth=depth,
    )
    verts_z = [v.co.z for v in bm.verts]
    top_z = max(verts_z)
    cap_at_top = any(all(abs(v.co.z - top_z) < 1e-6 for v in f.verts)
                     for f in bm.faces)
    if cap_at_top:
        # apex points down: flip so the apex is up
        bmesh.ops.rotate(bm, verts=bm.verts,
                         matrix=Matrix.Rotation(math.pi, 4, 'X'))
    half = depth / 2
    bmesh.ops.translate(bm, vec=(0, 0, half), verts=bm.verts)
    r = diameter / 2
    rim = [e for e in bm.edges
           if all(abs(v.co.z) < 1e-6 and v.co.xy.length > r * 0.6 for v in e.verts)]
    bmesh.ops.bevel(bm, geom=rim, offset=0.014, segments=2, profile=0.5,
                    clamp_overlap=False)
    return link(bm, 'foliage', mat)


def sphere(subdivisions, diameter, mat, scale=None, location=None):
    """Low-poly icosphere; faceted (flat-shaded) stylized foliage/mound."""
    bm = bmesh.new()
    bmesh.ops.create_icosphere(bm, subdivisions=subdivisions, radius=diameter / 2)
    if scale is not None:
        bmesh.ops.scale(bm, vec=scale, verts=bm.verts)
    if location is not None:
        bmesh.ops.translate(bm, vec=location, verts=bm.verts)
    return link(bm, 'blob', mat)


def box(size, mat, bevel=True, location=None):
    """Cube, optionally with all edges bevelled (2 segments, applied)."""
    bm = bmesh.new()
    bmesh.ops.create_cube(bm, size=size)
    if bevel:
        bmesh.ops.bevel(bm, geom=bm.edges, offset=0.018, segments=2, profile=0.5,
                        clamp_overlap=False)
    if location is not None:
        bmesh.ops.translate(bm, vec=location, verts=bm.verts)
    return link(bm, 'block', mat)


def pyramid(segments, diameter, depth, mat, location=None):
    """Open-bottomed pyramid (cone without cap) for crystal points."""
    bm = bmesh.new()
    r = diameter / 2
    bmesh.ops.create_cone(
        bm, cap_ends=False, cap_tris=False,
        segments=segments, radius1=r, radius2=0.0, depth=depth,
    )
    verts_z = [v.co.z for v in bm.verts]
    top_z = max(verts_z)
    cap_at_top = any(all(abs(v.co.z - top_z) < 1e-6 for v in f.verts)
                     for f in bm.faces)
    if cap_at_top:
        bmesh.ops.rotate(bm, verts=bm.verts, matrix=Matrix.Rotation(math.pi, 4, 'X'))
    half = depth / 2
    bmesh.ops.translate(bm, vec=(0, 0, half), verts=bm.verts)
    if location is not None:
        bmesh.ops.translate(bm, vec=location, verts=bm.verts)
    return link(bm, 'point', mat)


def bmesh_translate(ob, vec):
    """Translate an object's mesh in place (keeps its material slot)."""
    bm = bmesh.new()
    bm.from_mesh(ob.data)
    bmesh.ops.translate(bm, vec=vec, verts=bm.verts)
    bm.to_mesh(ob.data)
    bm.free()
    ob.data.calc_loop_triangles()


def snap_base_to_ground(obs):
    """Translate every part so the lowest vertex sits on z == 0.

    What: pivot at base centre, ground at 0, metres (glTF Y-up on export).
    Why: check.test.mjs requires bounds min y >= -0.001.
    """
    lowest = min(v.co.z for ob in obs for v in ob.data.vertices)
    if abs(lowest) > 1e-7:
        for ob in obs:
            bmesh_translate(ob, (0, 0, -lowest))


def model_bounds(obs):
    mins = [1e9, 1e9, 1e9]
    maxs = [-1e9, -1e9, -1e9]
    for ob in obs:
        mw = ob.matrix_world
        for v in ob.data.vertices:
            w = mw @ v.co
            for i in range(3):
                mins[i] = min(mins[i], w[i])
                maxs[i] = max(maxs[i], w[i])
    return mins, maxs


def triangle_count(obs):
    total = 0
    for ob in obs:
        ob.data.calc_loop_triangles()
        total += len(ob.data.loop_triangles)
    return total


def setup_preview_infra():
    """Camera + warm sun + cool fill sun + sky background (built once).

    What: the two fixed preview angles use warm sun (key light) and cool sky
    fill, exactly as the row brief specifies for the 512 px Cycles CPU
    renders. Why: a preview that reads as a grey box fails this row;
    materials, emissive accents and warm/cool lighting keep silhouettes
    readable from a high camera.
    """
    scene = bpy.context.scene
    scene.render.engine = 'CYCLES'
    scene.cycles.device = 'CPU'
    scene.cycles.samples = 16
    scene.render.resolution_x = 512
    scene.render.resolution_y = 512
    scene.render.image_settings.file_format = 'PNG'

    world = scene.world
    if world is None:
        world = bpy.data.worlds.new('World')
        scene.world = world
    bg = world.node_tree.nodes['Background']
    bg.inputs[0].default_value = (0.30, 0.50, 0.80, 1.0)   # cool sky fill
    bg.inputs[1].default_value = 0.4

    if 'TC_Cam' not in bpy.data.cameras:
        cam_data = bpy.data.cameras.new('TC_Cam')
        cam = bpy.data.objects.new('TC_Cam', cam_data)
    else:
        cam = bpy.data.objects['TC_Cam']
    if cam.name not in scene.collection.objects:
        scene.collection.objects.link(cam)
    scene.camera = cam

    for name, energy, color, az, el in (
        ('TC_SunWarm', 5.0, (1.00, 0.92, 0.82), 0.7, 1.05),      # warm sun (key)
        ('TC_SunCool', 1.5, (0.60, 0.82, 1.00), -2.4, 0.4),      # cool sky fill
    ):
        lt = bpy.data.lights.new(name, 'SUN') if name not in bpy.data.lights else bpy.data.lights[name]
        lt.energy = energy
        lt.color = color
        ob = bpy.data.objects.get(name)
        if ob is None:
            ob = bpy.data.objects.new(name, lt)
        if ob.name not in scene.collection.objects:
            scene.collection.objects.link(ob)
        place_sun(ob, az, el, distance=6.0)


def place_sun(ob, az, el, distance):
    """Point a sun at the model centre from azimuth/elevation (radians)."""
    ob.location = (
        distance * math.cos(el) * math.cos(az),
        distance * math.cos(el) * math.sin(az),
        distance * math.sin(el),
    )
    ob.rotation_euler = (ORIGIN - ob.location).to_track_quat('-Z', 'Y').to_euler()


def render_preview(slug, angle_name, obs):
    """One 512 px Cycles CPU render of the model from a fixed camera angle.

    What: camera orbits the model at elevation 45°, azimuth fixed per angle
    (front = 0°, side = 90°).
    """
    scene = bpy.context.scene
    cam = bpy.data.objects['TC_Cam']
    mins, maxs = model_bounds(obs)
    target = Vector(((mins[0] + maxs[0]) / 2, (mins[1] + maxs[1]) / 2,
                     (mins[2] + maxs[2]) / 2))
    size = max(maxs[i] - mins[i] for i in range(3))
    dist = max(4.0, size * 2.6)
    elev = 0.7853981633974483   # 45 degrees
    az = 0.0 if angle_name == 'front' else 1.5707963267948966  # 90 degrees
    cam.location = (
        dist * math.cos(elev) * math.cos(az),
        dist * math.cos(elev) * math.sin(az),
        dist * math.sin(elev) + maxs[2] * 0.25,
    )
    cam.rotation_euler = (target - cam.location).to_track_quat('-Z', 'Y').to_euler()
    out = os.path.join(PREVIEWS_DIR, f'trees-crystals-{slug}-{angle_name}.png')
    scene.render.filepath = out
    bpy.ops.render.render(write_still=True)


def build_broad_tree():
    parts = [cylinder(8, 0.30, 1.00, material('pal_slate'))]
    trunk_top = 1.00
    parts.append(sphere(1, 1.05, material('pal_teal'),
                        location=(0, 0, trunk_top + 0.55)))
    # brass collar seam at the trunk crown (panel detail where it reads)
    parts.append(cylinder(10, 0.34, 0.04, material('pal_brass'), bevel=False,
                          location=(0, 0, trunk_top)))
    return parts


def build_tier_tree():
    parts = [cylinder(8, 0.26, 1.00, material('pal_slate'))]
    trunk_top = 1.00
    parts.append(cone_apex_up(10, 0.95, 1.10, material('pal_teal')))
    bmesh_translate(parts[-1], (0, 0, trunk_top))
    return parts


def build_cushion_shrub():
    parts = []
    for dx, dy, zz, dia in ((0.06, -0.09, 0.28, 0.55),
                            (-0.11, 0.07, 0.22, 0.50),
                            (0.02, 0.13, 0.16, 0.44)):
        parts.append(sphere(0, dia, material('pal_teal'), location=(dx, dy, zz)))
    return parts


def build_mound_shrub():
    # two overlapping flattened lumps read as a shrub, not a primitive dome
    return [sphere(0, 0.85, material('pal_teal'), location=(-0.14, 0.0, 0.42)),
            sphere(0, 0.75, material('pal_teal'), location=(0.16, -0.08, 0.30))]


def build_quartz_cluster():
    parts = [box(0.62, material('pal_slate'), bevel=True)]
    points = ((0.16, 0.0), (-0.14, 0.11), (0.0, -0.16), (0.13, -0.10),
              (-0.08, -0.12))
    heights = (0.62, 0.55, 0.70, 0.48, 0.60)
    for (px, py), h in zip(points, heights):
        crys = pyramid(4, 0.10, h, material('pal_teal'),
                       location=(px, py, 0.31 + h / 2))
        if RND.random() < 0.4:   # seeded glass tip accent on some points
            parts.append(pyramid(4, 0.05, 0.14, material('pal_glass'),
                                 location=(px, py, 0.31 + h + 0.07)))
        parts.append(crys)
    return parts


def build_geode_cluster():
    parts = [box(0.70, material('pal_slate'), bevel=True)]
    points = ((0.18, -0.05), (-0.16, 0.09), (0.05, -0.17), (-0.10, -0.12))
    for px, py in points:
        h = 0.5 + RND.random() * 0.25   # seeded heights
        parts.append(pyramid(4, 0.11, h, material('pal_teal'),
                             location=(px, py, 0.35 + h / 2)))
    # glass shard + emissive crystal core (live reading drives its strength)
    parts.append(box(0.30, material('pal_glass'), bevel=False,
                     location=(0.0, 0.16, 0.45)))
    parts.append(sphere(0, 0.18, material('live_crystal'),
                        location=(0.0, -0.10, 0.55)))
    return parts


MODELS = (
    {'slug': 'broad-tree', 'kind': 'tree', 'build': build_broad_tree},
    {'slug': 'tier-tree', 'kind': 'tree', 'build': build_tier_tree},
    {'slug': 'cushion-shrub', 'kind': 'shrub', 'build': build_cushion_shrub},
    {'slug': 'mound-shrub', 'kind': 'shrub', 'build': build_mound_shrub},
    {'slug': 'quartz-cluster', 'kind': 'crystal', 'build': build_quartz_cluster},
    {'slug': 'geode-cluster', 'kind': 'crystal', 'build': build_geode_cluster},
)


def export_glb(slug, obs):
    """Export one GLB: modifiers applied, +Y up."""
    for name in INFRA:
        ob = bpy.data.objects.get(name)
        if ob is not None and ob.name in bpy.context.scene.collection.objects:
            bpy.context.scene.collection.objects.unlink(ob)
    path = os.path.join(MODELS_DIR, f'trees-crystals-{slug}.glb')
    bpy.ops.export_scene.gltf(
        filepath=path, export_apply=True, export_yup=True,
    )
    for name in INFRA:
        ob = bpy.data.objects.get(name)
        if ob is not None and ob.name not in bpy.context.scene.collection.objects:
            bpy.context.scene.collection.objects.link(ob)
    return path


def main():
    global MODELS_DIR, PREVIEWS_DIR
    argv = sys.argv
    out = argv[argv.index('--') + 1] if '--' in argv else '.'
    MODELS_DIR = os.path.join(out, 'models')
    PREVIEWS_DIR = os.path.join(out, 'previews')
    os.makedirs(MODELS_DIR, exist_ok=True)
    os.makedirs(PREVIEWS_DIR, exist_ok=True)

    setup_preview_infra()

    for entry in MODELS:
        slug = entry['slug']
        clear_models(keep=INFRA)
        obs = entry['build']()
        snap_base_to_ground(obs)
        tris = triangle_count(obs)
        mins, maxs = model_bounds(obs)
        if tris > MAX_TRIANGLES:
            raise SystemExit(
                f'{slug}: {tris} triangles exceeds the {MAX_TRIANGLES} budget')
        glb = export_glb(slug, obs)
        render_preview(slug, 'front', obs)
        render_preview(slug, 'side', obs)
        print(f'trees-crystals-{slug}.glb: triangles={tris} '
              f'bounds=min=({mins[0]:.3f},{mins[1]:.3f},{mins[2]:.3f}) '
              f'max=({maxs[0]:.3f},{maxs[1]:.3f},{maxs[2]:.3f}) '
              f'-> {glb}')


if __name__ == '__main__':
    main()
