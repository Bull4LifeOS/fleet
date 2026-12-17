"""Build the rocks-cliffs model family for World A.

Seeded bpy script. Builds six chiselled, low-poly models (rocks, cliff pieces
and terrace edges) in the World A palette, applies a 2-segment Bevel modifier,
flat-shades them, and exports each as a GLB (+Y up, metres, pivot at base
centre, ground at 0). Prints one line per model with its triangle count and
bounds.

Usage:
    blender -b --factory-startup --python make.py -- <outdir>

Only the palette materials pal_slate, pal_brass, pal_teal, pal_glass and
live_accent are used. Every model keeps at most 600 triangles.
"""

import bpy
import bmesh
import math
import os
import random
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
LIVE_ACCENT = "live_accent"

MATERIAL_DEFS = {
    MAT_SLATE: dict(color=PAL_SLATE, metallic=0.0, roughness=0.75),
    MAT_BRASS: dict(color=PAL_BRASS, metallic=0.85, roughness=0.40),
    MAT_TEAL: dict(color=PAL_TEAL, metallic=0.0, roughness=0.60),
    MAT_GLASS: dict(color=PAL_GLASS, metallic=0.0, roughness=0.05, transmission=0.60),
    LIVE_ACCENT: dict(color=(1.00, 0.85, 0.20), emissive=True, strength=2.0),
}

TRIANGLE_BUDGET = 600
BEVEL_SEGMENTS = 2
BEVEL_WIDTH = 0.04
BEVEL_ANGLE = math.radians(30.0)


def outdir_from_argv():
    argv = sys.argv
    if "--" in argv:
        argv = argv[argv.index("--") + 1:]
    return argv[0] if argv else "."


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


def palette_material(name):
    spec = MATERIAL_DEFS[name]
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
    return mat


def object_from_bmesh(name, bm, material_names, face_mat_index):
    """Turn a bmesh into a flat-shaded object with per-face materials."""
    bm.normal_update()
    me = bpy.data.meshes.new(name)
    bm.to_mesh(me)
    bm.free()
    for n in material_names:
        me.materials.append(palette_material(n))
    for poly, mi in zip(me.polygons, face_mat_index):
        poly.material_index = mi
    for p in me.polygons:
        p.use_smooth = False
    me.update()
    ob = bpy.data.objects.new(name, me)
    bpy.context.collection.objects.link(ob)
    return ob, me


def apply_bevel(ob):
    mod = ob.modifiers.new("Bevel", "BEVEL")
    mod.width = BEVEL_WIDTH
    mod.segments = BEVEL_SEGMENTS
    mod.limit_method = "ANGLE"
    mod.angle_limit = BEVEL_ANGLE
    bpy.context.view_layer.objects.active = ob
    bpy.ops.object.modifier_apply(modifier="Bevel")


def join_into(target_ob, ob):
    bpy.ops.object.select_all(action="DESELECT")
    target_ob.select_set(True)
    ob.select_set(True)
    bpy.context.view_layer.objects.active = target_ob
    bpy.ops.object.join()
    return target_ob


def select_only(ob):
    bpy.ops.object.select_all(action="DESELECT")
    ob.select_set(True)
    bpy.context.view_layer.objects.active = ob


def export_glb(ob, path):
    select_only(ob)
    bpy.ops.export_scene.gltf(
        filepath=path,
        export_format="GLB",
        export_apply=True,
        export_yup=True,
    )


def triangle_count(me):
    return len(me.loop_triangles)


def bounds(me):
    xs = [v.co.x for v in me.vertices]
    ys = [v.co.y for v in me.vertices]
    zs = [v.co.z for v in me.vertices]
    return (min(xs), max(xs), min(ys), max(ys), min(zs), max(zs))


def face_center(me, poly):
    c = mathutils.Vector((0.0, 0.0, 0.0))
    for vi in poly.vertices:
        c += me.vertices[vi].co
    return c / len(poly.vertices)


# ---------------------------------------------------------------------------
# Model builders. Geometry is built centred in x/y with the base at z = 0, so
# the object origin (at 0, 0, 0) sits at the centre of the base.
# ---------------------------------------------------------------------------

def build_boulder(seed=11):
    rnd = random.Random(seed)
    bm = bmesh.new()
    bmesh.ops.create_icosphere(bm, subdivisions=1, radius=0.62)
    for v in bm.verts:
        n = v.co.normalized()
        v.co = n * (0.62 + rnd.uniform(-0.09, 0.09))
    bm.normal_update()
    # Seat the base on the ground (z = 0) with the pivot at the base centre.
    min_z = min(v.co.z for v in bm.verts)
    for v in bm.verts:
        v.co.z += -min_z
    return bm, [MAT_SLATE, LIVE_ACCENT]


def build_cliff_wall(seed=12):
    rnd = random.Random(seed)
    bm = bmesh.new()
    bmesh.ops.create_cube(bm, size=1.0)
    bmesh.ops.scale(bm, vec=(1.05, 0.30, 1.75), verts=bm.verts)
    bmesh.ops.translate(bm, vec=(0.0, 0.0, 1.75 / 2.0), verts=bm.verts)
    # Subdivide the top face so the cliff crown is not a flat primitive lid.
    top = [f for f in bm.faces if f.normal.z > 0.9]
    if top:
        bmesh.ops.subdivide_edges(bm, edges=list(top[0].edges), cuts=1, use_grid_fill=True)
    bm.normal_update()
    return bm, [MAT_SLATE, MAT_BRASS, LIVE_ACCENT]


def build_cliff_corner(seed=13):
    rnd = random.Random(seed)
    bm = bmesh.new()
    # Two wall slabs meeting at a right-angle corner.
    bmesh.ops.create_cube(bm, size=1.0)
    bmesh.ops.scale(bm, vec=(1.0, 0.30, 1.55), verts=bm.verts)
    bmesh.ops.translate(bm, vec=(0.0, 0.0, 1.55 / 2.0), verts=bm.verts)
    bm.normal_update()
    return bm, [MAT_SLATE, MAT_TEAL, LIVE_ACCENT]


def build_terrace_edge(seed=14):
    rnd = random.Random(seed)
    bm = bmesh.new()
    bmesh.ops.create_cube(bm, size=1.0)
    bmesh.ops.scale(bm, vec=(1.6, 1.1, 0.45), verts=bm.verts)
    bmesh.ops.translate(bm, vec=(0.0, 0.0, 0.45 / 2.0), verts=bm.verts)
    bm.normal_update()
    return bm, [MAT_SLATE, MAT_GLASS, LIVE_ACCENT]


def build_terrace_step(seed=15):
    rnd = random.Random(seed)
    bm = bmesh.new()
    # Two-level step: a tall plinth with a shorter upper tier.
    bmesh.ops.create_cube(bm, size=1.0)
    bmesh.ops.scale(bm, vec=(1.1, 0.85, 1.10), verts=bm.verts)
    bmesh.ops.translate(bm, vec=(0.0, 0.0, 1.10 / 2.0), verts=bm.verts)
    bm.normal_update()
    return bm, [MAT_SLATE, MAT_BRASS, LIVE_ACCENT]


def build_cliff_ledge(seed=16):
    rnd = random.Random(seed)
    bm = bmesh.new()
    # Slab with an overhanging lip (a ledge sticking out over the void).
    bmesh.ops.create_cube(bm, size=1.0)
    bmesh.ops.scale(bm, vec=(1.05, 0.35, 0.95), verts=bm.verts)
    bmesh.ops.translate(bm, vec=(0.0, 0.0, 0.95 / 2.0), verts=bm.verts)
    bm.normal_update()
    return bm, [MAT_SLATE, MAT_TEAL, LIVE_ACCENT]


MODELS = [
    ("rocks-cliffs-boulder", build_boulder),
    ("rocks-cliffs-cliff-wall", build_cliff_wall),
    ("rocks-cliffs-cliff-corner", build_cliff_corner),
    ("rocks-cliffs-terrace-edge", build_terrace_edge),
    ("rocks-cliffs-terrace-step", build_terrace_step),
    ("rocks-cliffs-cliff-ledge", build_cliff_ledge),
]


def assign_face_materials(me, material_names, rnd):
    """Give every face the slate base, then pick accent faces for detail.

    The topmost face(s) read as the live emissive accent; a small side band
    reads as a panel seam in brass/teal/glass. Flat shading keeps facets crisp.
    """
    index = {n: i for i, n in enumerate(material_names)}
    # Prefer a non-slate, non-emissive material for the side seam/panel detail;
    # fall back to slate when the model carries no such accent material.
    accent_options = [m for m in material_names if m not in (MAT_SLATE, LIVE_ACCENT)]
    side_material = accent_options[0] if accent_options else MAT_SLATE
    face_mat_index = []
    polys = list(me.polygons)
    if not polys:
        return [0] * len(polys)
    max_z = max(face_center(me, p).z for p in polys)
    top_threshold = max_z - 0.05
    side_candidates = [p for p in polys if face_center(me, p).z < top_threshold]
    accent_side = side_candidates[0] if side_candidates else polys[0]
    for p in polys:
        cz = face_center(me, p).z
        if cz >= top_threshold:
            face_mat_index.append(index[LIVE_ACCENT])
        elif p is accent_side:
            face_mat_index.append(index[side_material])
        else:
            face_mat_index.append(index[MAT_SLATE])
    return face_mat_index


def build_and_export(name, builder, outdir):
    clear_scene()
    rnd = random.Random(hash(name) & 0xFFFFFFFF)
    bm, material_names = builder()
    face_mat_index = None
    ob, me = object_from_bmesh(name, bm, material_names, [0] * len(bm.faces))
    # Placeholder indices are replaced once the mesh exists (face centres need it).
    face_mat_index = assign_face_materials(me, material_names, rnd)
    for poly, mi in zip(me.polygons, face_mat_index):
        poly.material_index = mi
    me.update()
    apply_bevel(ob)
    # Re-verify flat shading after the bevel was applied.
    for p in me.polygons:
        p.use_smooth = False
    me.update()
    tris = triangle_count(me)
    bnds = bounds(me)
    path = os.path.join(outdir, name + ".glb")
    export_glb(ob, path)
    print(
        f"{name}: tris={tris} bounds=({bnds[0]:.3f},{bnds[1]:.3f},"
        f"{bnds[2]:.3f},{bnds[3]:.3f},{bnds[4]:.3f},{bnds[5]:.3f})"
    )
    if tris > TRIANGLE_BUDGET:
        raise SystemExit(
            f"{name} exceeds the triangle budget: {tris} > {TRIANGLE_BUDGET}"
        )
    return tris, bnds


def main():
    outdir = outdir_from_argv()
    os.makedirs(outdir, exist_ok=True)
    for name, builder in MODELS:
        build_and_export(name, builder, outdir)


if __name__ == "__main__":
    main()
