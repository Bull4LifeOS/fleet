#!/usr/bin/env python3
"""Build the server-racks family (World A, wave-3 row w3-01) for the B4L Suite asset bank.

Four variants: server-rack-42u, server-rack-24u, gpu-cabinet, blade-chassis.
Each is a seeded bpy build: flat-shaded satin slate panels, bevelled corner posts
and rails (Bevel modifier, 2 segments, applied), fan grilles (brass frame with
teal bars), door seams (a proud door panel with a real gap to the side panels),
cable trays, a brass handle, a small glass window and a live_load emissive
strip. Palette materials only: pal_slate, pal_brass, pal_teal, pal_glass,
live_load (an emissive strip a live reading will drive).

Pivot is the base centre, ground at y = 0, metres, +Y up as glTF wants.
Blender's glTF exporter converts Z-up to glTF's +Y up, so each model is built
standing on Blender's ground plane: width along X, depth along Y (centred),
height along Z from 0; transforms are applied so every exported accessor
carries world bounds.

Usage:
    blender -b --factory-startup --python make.py -- <outdir>

Writes <outdir>/<model>.glb (export_apply=True, +Y up) and
<outdir>/previews/<model>_{front,rear}.png (512 px, Cycles CPU, 16 samples,
warm sun and cool sky fill, two fixed high angles). Prints one line per model
with its triangles and bounds, then exits 0.
"""

import math
import os
import sys

import bpy
from mathutils import Matrix, Vector

SEED = 261217131743  # row id: seeded build, identical output every run
RENDER_SEED = 20261217  # Cycles seed: must fit a 32-bit int, fixed for reproducibility
MAX_TRIANGLES = 1500
GLB_MAX_BYTES = 400 * 1024

# The five palette materials and nothing else; values follow the sibling
# families' canonical palette (beacons-signs/pipes-conduits/power-stations).
MATERIAL_SPECS = {
    'pal_slate': dict(kind='surface', color=(0.16, 0.19, 0.24), metallic=0.00, roughness=0.55),
    'pal_brass': dict(kind='surface', color=(0.78, 0.60, 0.30), metallic=0.80, roughness=0.35),
    'pal_teal': dict(kind='surface', color=(0.10, 0.62, 0.60), metallic=0.00, roughness=0.42),
    'pal_glass': dict(kind='glass', color=(0.62, 0.80, 0.94), metallic=0.00, roughness=0.12),
    'live_load': dict(kind='emissive', color=(0.25, 0.95, 0.85), metallic=0.00, roughness=0.50),
}

MODELS = [
    dict(name='server-rack-42u', w=0.60, h=1.90, d=1.00, grilles=('front', 'rear'), n_bars=5, glass=True),
    dict(name='server-rack-24u', w=0.60, h=1.08, d=1.00, grilles=('front',), n_bars=5, glass=True),
    dict(name='gpu-cabinet', w=0.60, h=1.90, d=1.30, grilles=('front', 'rear'), n_bars=5, glass=True),
    dict(name='blade-chassis', w=0.60, h=0.46, d=0.55, grilles=('front',), n_bars=3, glass=False),
]

CAMERA_FOV = math.radians(36.0)
ANGLE_FRONT = (-28.0, 34.0)  # azimuth, elevation (degrees) - two fixed angles
ANGLE_REAR = (152.0, 34.0)
SUN_AZ, SUN_EL, SUN_DIST = 45.0, 55.0, 8.0

MATERIALS = {}


class RNG:
    """Tiny LCG PRNG: deterministic across runs and Python versions."""

    def __init__(self, seed):
        self.s = seed & 0x7fffffff

    def next(self):
        self.s = (self.s * 1103515245 + 12345) & 0x7fffffff
        return self.s / 2147483648.0

    def uniform(self, a, b):
        return a + self.next() * (b - a)


def set_input(node, names, value):
    """Set the first input socket that exists (Blender renames sockets by version)."""
    for name in names:
        if name in node.inputs:
            node.inputs[name].default_value = value
            return


def material(name, spec):
    """Create (or reuse) one palette material: surface, glass or emissive."""
    mat = bpy.data.materials.get(name)
    if mat is None:
        mat = bpy.data.materials.new(name)
    if not mat.use_nodes:
        mat.use_nodes = True
    nt = mat.node_tree
    nodes = nt.nodes
    nodes.clear()
    out = nodes.new('ShaderNodeOutputMaterial')
    p = nodes.new('ShaderNodeBsdfPrincipled')
    set_input(p, ['Base Color'], (*spec['color'], 1.0))
    set_input(p, ['Metallic'], spec['metallic'])
    set_input(p, ['Roughness'], spec['roughness'])
    if spec['kind'] == 'glass':
        set_input(p, ['Transmission Weight', 'Transmission'], 0.6)
        set_input(p, ['IOR'], 1.45)
        nt.links.new(p.outputs['BSDF'], out.inputs['Surface'])
    elif spec['kind'] == 'emissive':
        set_input(p, ['Emission Color', 'Emission'], (*spec['color'], 1.0))
        set_input(p, ['Emission Strength'], 2.0)
        nt.links.new(p.outputs['BSDF'], out.inputs['Surface'])
    else:
        nt.links.new(p.outputs['BSDF'], out.inputs['Surface'])
    return mat


def preview_ground_material():
    """Studio floor for the previews only - never exported with the GLB."""
    mat = bpy.data.materials.get('preview-ground')
    if mat is None:
        mat = bpy.data.materials.new('preview-ground')
    if not mat.use_nodes:
        mat.use_nodes = True
    nt = mat.node_tree
    nodes = nt.nodes
    nodes.clear()
    out = nodes.new('ShaderNodeOutputMaterial')
    p = nodes.new('ShaderNodeBsdfPrincipled')
    set_input(p, ['Base Color'], (0.085, 0.105, 0.13, 1.0))
    set_input(p, ['Roughness'], 0.92)
    nt.links.new(p.outputs['BSDF'], out.inputs['Surface'])
    return mat


def box(name, sx, sy, sz, cx, cy, cz, mat_name, bevel=False, bwidth=0.004):
    """One cube centred at (cx, cy, cz) with its transform applied (world bounds
    in the mesh data), flat shaded; Bevel modifier (2 segments) applied when asked."""
    bpy.ops.mesh.primitive_cube_add(size=1.0, location=(cx, cy, cz))
    obj = bpy.context.active_object
    obj.name = name
    obj.scale = (sx, sy, sz)
    bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)
    me = obj.data
    if mat_name is not None:
        me.materials.append(MATERIALS[mat_name])
    if bevel:
        mod = obj.modifiers.new(name='Bevelled-edge', type='BEVEL')
        mod.width = bwidth
        mod.segments = 2
        mod.limit_method = 'ANGLE'
        mod.angle_limit = math.radians(30.0)
        bpy.ops.object.modifier_apply(modifier=mod.name)
        me = obj.data
    for p in me.polygons:
        p.use_smooth = False
    me.update()
    return obj


def clear_scene():
    """Empty the scene of objects and transient data blocks (materials survive)."""
    bpy.ops.object.select_all(action='SELECT')
    bpy.ops.object.delete(use_global=False)
    for block in (bpy.data.meshes, bpy.data.cameras, bpy.data.lights, bpy.data.images):
        for item in list(block):
            block.remove(item)


def build(spec, rng):
    """Build one model standing on Blender's ground plane; returns its objects."""
    name = spec['name']
    w, h, d = spec['w'], spec['h'], spec['d']
    hw, hd = w / 2, d / 2
    body = 'pal_slate'
    objs = []

    def add(*args, **kwargs):
        objs.append(box(*args, **kwargs))

    # feet on the ground (z = 0)
    for sx in (-hw + 0.025, hw - 0.025):
        for sy in (-hd + 0.025, hd - 0.025):
            add(f'{name}-foot', 0.05, 0.05, 0.025, sx, sy, 0.0125, body)
    # bevelled corner posts
    post_h = h - 0.04
    for sx in (-hw + 0.0225, hw - 0.0225):
        for sy in (-hd + 0.0225, hd - 0.0225):
            add(f'{name}-post', 0.045, 0.045, post_h, sx, sy, 0.02 + post_h / 2, body,
                bevel=True, bwidth=0.003)
    # top / bottom rails (inset so the feet read as feet under the frame)
    add(f'{name}-top-rail', w - 0.07, d - 0.07, 0.045, 0, 0, h - 0.0425, body)
    add(f'{name}-bottom-rail', w - 0.07, d - 0.07, 0.045, 0, 0, 0.0425, body)
    # proud door panel and back panel: a real gap to the side panels reads as a seam
    panel_h = h - 0.13
    panel_z = 0.065 + panel_h / 2
    add(f'{name}-door', w - 0.09, 0.025, panel_h, 0, hd + 0.0005, panel_z, body,
        bevel=True, bwidth=0.006)
    add(f'{name}-back', w - 0.09, 0.025, panel_h, 0, -hd - 0.0005, panel_z, body,
        bevel=True, bwidth=0.006)
    # side panels
    for sx in (-hw + 0.01, hw - 0.01):
        add(f'{name}-side', 0.02, d - 0.09, panel_h, sx, 0, panel_z, body)
    # cable trays, top and bottom (inside the cabinet frame)
    add(f'{name}-tray-top', w - 0.10, d - 0.10, 0.03, 0, 0, h - 0.08, body)
    add(f'{name}-tray-bottom', w - 0.10, d - 0.10, 0.03, 0, 0, 0.08, body)
    # panel seam strips: horizontal banding that reads at a high camera
    for i, fz in enumerate((0.30, 0.78)):
        add(f'{name}-seam-{i}', w - 0.13, 0.012, 0.012, 0, hd + 0.019, h * fz, body)
    # fan grilles: a thin brass outline on the door face with proud teal bars
    # across the opening (a solid plate would hide the bars and z-fight)
    grille_z = h * 0.62
    for side, sy in (('front', hd + 0.002), ('rear', -hd - 0.002)):
        if side not in spec.get('grilles', ('front', 'rear')):
            continue
        outline_w, outline_h = w - 0.12, 0.15
        strip_t = 0.008
        add(f'{name}-grille-{side}-frame-top', outline_w, 0.022, strip_t, 0, sy, grille_z + outline_h / 2, 'pal_brass')
        add(f'{name}-grille-{side}-frame-bottom', outline_w, 0.022, strip_t, 0, sy, grille_z - outline_h / 2, 'pal_brass')
        add(f'{name}-grille-{side}-frame-left', strip_t, 0.022, outline_h, -(outline_w / 2 - strip_t / 2), sy, grille_z, 'pal_brass')
        add(f'{name}-grille-{side}-frame-right', strip_t, 0.022, outline_h, outline_w / 2 - strip_t / 2, sy, grille_z, 'pal_brass')
        n_bars = spec.get('n_bars', 5)
        for i in range(n_bars):
            bx = -(outline_w / 2 - strip_t) + (outline_w - 2 * strip_t) * (i + 0.5) / n_bars + rng.uniform(-0.004, 0.004)
            add(f'{name}-grille-{side}-bar-{i}', 0.011, 0.024, outline_h - 2 * strip_t, bx, sy + 0.002, grille_z, 'pal_teal')
    # brass handle on the door, proud of the face
    add(f'{name}-handle', 0.028, 0.012, 0.09, hw - 0.05, hd + 0.019, h * 0.38, 'pal_brass')
    # live_load emissive strip: a full-height status column on the door
    live_h = (0.40 if spec['name'] == 'blade-chassis' else 0.70) * h
    add(f'{name}-live-strip', 0.028, 0.008, live_h, -(hw - 0.05), hd + 0.019, h * 0.5, 'live_load')
    # small glass window above the grille
    if spec.get('glass', True):
        add(f'{name}-glass', 0.09, 0.008, 0.055, 0.075, hd + 0.019, h * 0.80, 'pal_glass')
    return objs


def stats(objs):
    """Evaluated triangle count and world-space bounds of the assembly."""
    deps = bpy.context.evaluated_depsgraph_get()
    tris = 0
    lo = [math.inf, math.inf, math.inf]
    hi = [-math.inf, -math.inf, -math.inf]
    for o in objs:
        eo = o.evaluated_get(deps)
        me = eo.to_mesh()
        me.calc_loop_triangles()
        tris += len(me.loop_triangles)
        mw = o.matrix_world
        for v in me.vertices:
            wv = mw @ v.co
            for i in range(3):
                if wv[i] < lo[i]:
                    lo[i] = wv[i]
                if wv[i] > hi[i]:
                    hi[i] = wv[i]
        eo.to_mesh_clear()
    return tris, lo, hi


def look_at(obj, eye, target):
    """Point obj's -Z at target with +Y up (camera and sun both aim this way)."""
    forward = (target - eye).normalized()
    up = Vector((0.0, 0.0, 1.0))
    r = forward.cross(up).normalized()
    u = r.cross(forward)
    m = Matrix.Identity(4)
    m[0][0] = r.x; m[1][0] = r.y; m[2][0] = r.z
    m[0][1] = u.x; m[1][1] = u.y; m[2][1] = u.z
    m[0][2] = -forward.x; m[1][2] = -forward.y; m[2][2] = -forward.z
    m[0][3] = eye.x; m[1][3] = eye.y; m[2][3] = eye.z
    obj.matrix_world = m


def preview_setup(scene, center, diag):
    """Cycles CPU, 512 px, 16 samples, warm sun and cool sky fill, studio floor."""
    scene.render.engine = 'CYCLES'
    scene.cycles.device = 'CPU'
    scene.cycles.samples = 16
    scene.cycles.use_denoising = False
    scene.cycles.seed = RENDER_SEED
    scene.render.resolution_x = 512
    scene.render.resolution_y = 512
    scene.render.resolution_percentage = 100
    scene.render.image_settings.file_format = 'PNG'
    scene.render.image_settings.color_mode = 'RGB'

    cam_data = bpy.data.cameras.new('preview_cam')
    cam_data.angle = CAMERA_FOV
    cam_data.sensor_fit = 'VERTICAL'
    cam = bpy.data.objects.new('preview_cam', cam_data)
    bpy.context.collection.objects.link(cam)
    scene.camera = cam

    sun_data = bpy.data.lights.new('sun', 'SUN')
    sun_data.energy = 3.2
    sun_data.color = (1.0, 0.72, 0.45)  # warm sun
    sun_data.angle = 0.05
    sun = bpy.data.objects.new('sun', sun_data)
    bpy.context.collection.objects.link(sun)
    el, az = math.radians(SUN_EL), math.radians(SUN_AZ)
    sun_dir = Vector((math.cos(el) * math.sin(az), math.cos(el) * math.cos(az), math.sin(el)))
    look_at(sun, center - sun_dir * SUN_DIST, center)

    world = scene.world
    if world is None:
        world = bpy.data.worlds.new('world')
        scene.world = world
    if not world.use_nodes:
        world.use_nodes = True
    nodes = world.node_tree.nodes
    nodes.clear()
    bg = nodes.new('ShaderNodeBackground')
    bg.inputs['Color'].default_value = (0.32, 0.48, 0.80, 1.0)  # cool sky fill
    bg.inputs['Strength'].default_value = 1.15
    out = nodes.new('ShaderNodeOutputWorld')
    world.node_tree.links.new(bg.outputs['Background'], out.inputs['Surface'])

    bpy.ops.mesh.primitive_plane_add(size=14.0, location=(center.x, center.y, -0.002))
    floor = bpy.context.active_object
    floor.name = 'preview-ground'
    floor.data.materials.append(preview_ground_material())
    return cam, sun, floor


def main():
    argv = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
    outdir = os.path.abspath(argv[0]) if argv else os.path.dirname(os.path.abspath(__file__))
    prevdir = os.path.join(outdir, 'previews')
    os.makedirs(outdir, exist_ok=True)
    os.makedirs(prevdir, exist_ok=True)

    global MATERIALS
    MATERIALS = {name: material(name, spec) for name, spec in MATERIAL_SPECS.items()}

    scene = bpy.context.scene
    lines = []
    for spec in MODELS:
        name = spec['name']
        clear_scene()
        objs = build(spec, RNG(SEED))
        tris, lo, hi = stats(objs)
        if tris > MAX_TRIANGLES:
            raise SystemExit(f'{name}: {tris} triangles over budget {MAX_TRIANGLES}')
        center = Vector(((lo[0] + hi[0]) / 2, (lo[1] + hi[1]) / 2, (lo[2] + hi[2]) / 2))
        # true base-centre pivot: shift the assembly so the depth bounds are centred too
        if abs(center.y) > 1e-6:
            bpy.ops.object.select_all(action='DESELECT')
            for o in objs:
                o.select_set(True)
            for o in objs:
                o.location.y -= center.y
            bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)
            bpy.ops.object.select_all(action='DESELECT')
            tris, lo, hi = stats(objs)
            if tris > MAX_TRIANGLES:
                raise SystemExit(f'{name}: {tris} triangles over budget {MAX_TRIANGLES}')
            center = Vector(((lo[0] + hi[0]) / 2, (lo[1] + hi[1]) / 2, (lo[2] + hi[2]) / 2))
        diag = math.dist(lo, hi)

        cam, sun, floor = preview_setup(scene, center, diag)
        dist = 0.62 * diag / math.tan(CAMERA_FOV / 2)
        for label, (az, el) in (('front', ANGLE_FRONT), ('rear', ANGLE_REAR)):
            a, e = math.radians(az), math.radians(el)
            eye = Vector((center.x + dist * math.cos(e) * math.sin(a),
                          center.y + dist * math.cos(e) * math.cos(a),
                          center.z + dist * math.sin(e)))
            look_at(cam, eye, center)
            scene.render.filepath = os.path.join(prevdir, f'{name}_{label}.png')
            bpy.ops.render.render(write_still=True)

        for obj in (cam, sun, floor):
            data = obj.data
            bpy.data.objects.remove(obj, do_unlink=True)
            if data is not None:
                if isinstance(data, bpy.types.Camera):
                    bpy.data.cameras.remove(data)
                elif isinstance(data, bpy.types.Light):
                    bpy.data.lights.remove(data)
                else:
                    bpy.data.meshes.remove(data)
        ground_mat = bpy.data.materials.get('preview-ground')
        if ground_mat is not None:
            bpy.data.materials.remove(ground_mat)

        glb = os.path.join(outdir, f'{name}.glb')
        bpy.ops.export_scene.gltf(
            filepath=glb, export_format='GLB', export_apply=True, export_yup=True,
            use_selection=False, export_cameras=False, export_lights=False,
            export_animations=False, export_skins=False, export_morph=False,
            export_extras=False, export_image_format='AUTO')
        size = os.path.getsize(glb)
        if size > GLB_MAX_BYTES:
            raise SystemExit(f'{name}: GLB is {size} bytes over the {GLB_MAX_BYTES} ceiling')
        lines.append(f'{name}: triangles={tris} bounds=({lo[0]:.3f},{lo[1]:.3f},{lo[2]:.3f})-'
                     f'({hi[0]:.3f},{hi[1]:.3f},{hi[2]:.3f}) bytes={size}')

    for line in lines:
        print(line)


if __name__ == '__main__':
    main()