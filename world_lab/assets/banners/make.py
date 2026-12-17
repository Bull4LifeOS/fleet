"""W-world-w4-10 banners & flags: build the family's 4 Blender models, seeded, headless.

What: one seeded bpy script that builds World A's banner and flag family - a
hanging market banner, a flagpole flag with a rippling cloth, a pennant bunting
string between two posts, and a double-sided projecting blade banner. Every
model carries a nameplate: a flat, UV-mapped, deliberately empty face (its own
node named "nameplate") that the Suite paints a place's name texture onto, with
a pal_glass cover in front of it. For each model it writes
<outdir>/models/banners-<name>.glb (export_apply, +Y up), renders two 512 px
Cycles previews from two fixed angles into <outdir>/previews/, and prints one
line per model with its triangles and bounds. Palette: pal_slate, pal_brass,
pal_teal, pal_glass - nothing else may appear in a GLB.

Why: World A's places carry no names - the admin rated the look 1/10 - and this
family is the piece that carries them. The script is the reproducible source of
the family (SEED fixed, no randomness across runs), so the Suite's asset bank
drops the GLBs in with no port work and the row's check.test.mjs gates them.

Run: blender -b --factory-startup --python make.py -- <outdir>   (outdir
defaults to this script's folder; models/ and previews/ are written under it).
The Draco copies are written by gltf-transform afterwards:
  npx --yes @gltf-transform/cli@4.5.1 draco models/banners-<name>.glb \
      models/banners-<name>_draco.glb --quantize-color 12
"""
import math
import os
import random
import sys

from mathutils import Vector

SEED = 20261217  # the family's seed: same input, same bytes, every run
PREFIX = "banners-"
TRI_BUDGET = 400  # the brief's per-model triangle budget
GLB_MAX_BYTES = 400 * 1024  # the brief's raw GLB size ceiling

# Two fixed preview angles, shared by the whole family.
ANGLE_A = (45.0, 34.0)   # azimuth deg, elevation deg
ANGLE_B = (215.0, 34.0)
PREVIEW_PX = 512
CYCLES_SAMPLES = 16

# The row's palette. Nothing else may be exported (check.test.mjs enforces it).
PALETTE = {
    "pal_slate": dict(base=(0.16, 0.19, 0.24), metallic=0.0, roughness=0.55),
    "pal_brass": dict(base=(0.78, 0.60, 0.30), metallic=0.8, roughness=0.35),
    "pal_teal": dict(base=(0.10, 0.62, 0.60), metallic=0.0, roughness=0.42),
    "pal_glass": dict(base=(0.62, 0.80, 0.94), metallic=0.0, roughness=0.12,
                      transmission=0.6, ior=1.45),
}

CLOTH_THICKNESS = 0.02  # banner cloth slabs: real thickness, so they read edge-on
PLATE_OFFSET = 0.002    # the nameplate sits 2 mm off the cloth it is painted on
GLASS_OFFSET = 0.007    # its pal_glass cover sits 7 mm further out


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
    """Start each model from an empty scene: no mesh, material or curve survives."""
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
    """Set the first Principled input that exists: Blender 5 renamed several."""
    for name in names:
        if name in principled.inputs:
            principled.inputs[name].default_value = value
            return
    raise KeyError(f"no Principled input among {names}")


def make_material(name):
    """One palette entry as a Principled BSDF material, named exactly as the palette."""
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
    return mat


class Family:
    """The materials of one model plus the objects that belong to it.

    What: builds one material per palette entry and keeps the list of model
    objects, so the GLB export selects exactly the model and nothing else
    (camera, sun and the preview ground never get selected).
    """

    def __init__(self):
        import bpy
        self.materials = {name: make_material(name) for name in PALETTE}
        self.model_objects = []

    def mat(self, name):
        return self.materials[name]


def _adopt(family, obj, material, name):
    """Name an object, give it its palette material, flat-shade it, keep it."""
    import bpy
    obj.name = name
    if material is not None:
        obj.data.materials.append(family.mat(material))
    bpy.context.view_layer.objects.active = obj
    obj.select_set(True)
    bpy.ops.object.shade_flat()
    obj.select_set(False)
    family.model_objects.append(obj)
    return obj


def _mesh_object(name, verts, faces):
    """A new mesh object built from pydata, linked into the scene."""
    import bpy
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(verts, [], faces)
    obj = bpy.data.objects.new(name, mesh)
    bpy.context.scene.collection.objects.link(obj)
    return obj


def prism(family, name, outline, thickness, material):
    """Extrude a planar polygon into a closed solid of real thickness.

    What: a banner cloth, a pennant, a hem bar - anything flat that must read
    as an object from the side. The outline keeps its winding; the solid is
    wound outward from it, so every face shades the right way round.
    Why: a zero-thickness plane reads as paper in a preview and disappears
    edge-on; a 2 cm prism reads as cloth over a pole.
    """
    import bpy
    a = Vector(outline[1]) - Vector(outline[0])
    b = Vector(outline[-1]) - Vector(outline[0])
    normal = a.cross(b)
    if normal.length < 1e-9:
        raise ValueError(f"{name}: degenerate outline")
    normal.normalize()
    half = 0.5 * thickness
    n = len(outline)
    verts = []
    for p in outline:
        v = Vector(p) + normal * half
        verts.append((v.x, v.y, v.z))
    for p in outline:
        v = Vector(p) - normal * half
        verts.append((v.x, v.y, v.z))
    faces = [(tuple(range(n))), tuple(range(2 * n - 1, n - 1, -1))]
    for i in range(n):
        j = (i + 1) % n
        faces.append((i, j, n + j, n + i))
    return _adopt(family, _mesh_object(name, verts, faces), material, name)


def plate(family, name, corners, material, normal=None):
    """One flat UV-mapped quad: the empty face a place's name is painted on.

    What: four corners in order, a forced face normal, and UVs measured in
    metres along the quad's own edges (1 UV unit = 1 metre), so a name
    texture lands square on it with no per-model UV work in the Suite.
    Why: the family's whole point - each model carries a real, findable,
    unmapped face for its place's name, not a texture painted nowhere.
    """
    import bpy
    pts = [Vector(c) for c in corners]
    a = pts[1] - pts[0]
    b = pts[3] - pts[0]
    face = a.cross(b)
    if face.length < 1e-9:
        raise ValueError(f"{name}: degenerate plate")
    face.normalize()
    if normal is not None:
        want = Vector(normal)
        if face.dot(want) < 0.0:
            pts = [pts[0], pts[3], pts[2], pts[1]]
            a = pts[1] - pts[0]
            b = pts[3] - pts[0]
            face = a.cross(b)
            face.normalize()
    u_len = a.length
    v_len = b.length
    u_axis = a.normalized()
    v_axis = b.normalized()
    if u_len < 1e-9 or v_len < 1e-9:
        raise ValueError(f"{name}: zero-size plate")
    verts = [tuple(p) for p in pts]
    faces = [(0, 1, 2, 3)]
    uvs = []
    for p in pts:
        d = p - pts[0]
        uvs.append((d.dot(u_axis) / u_len, d.dot(v_axis) / v_len))
    obj = _mesh_object(name, verts, faces)
    layer = obj.data.uv_layers.new(name="UVMap")
    for poly in obj.data.polygons:
        for loop in poly.loop_indices:
            vi = obj.data.loops[loop].vertex_index
            layer.data[loop].uv = uvs[vi]
    return _adopt(family, obj, material, name)


def nameplate(family, corners, material, normal):
    """The nameplate face of a model, plus its pal_glass cover in front of it.

    What: a 2 cm brass (or palette) plate on the banner face and a glass quad
    air-gapped in front of it, the way a place's sign is really glazed.
    Why: two named quads (nameplate, glass) that a port can find by name and
    paint - and the glass reads as a sign, not as a bare panel.
    """
    import bpy
    n = Vector(normal).normalized()
    front = [Vector(c) + n * PLATE_OFFSET for c in corners]
    glass = [Vector(c) + n * (PLATE_OFFSET + GLASS_OFFSET) for c in corners]
    plate(family, "nameplate", front, material, normal=n)
    plate(family, "glass", glass, "pal_glass", normal=n)


def tube(family, name, points, radius, sides, material):
    """A polyline swept into a tube: the bunting cord, sagging between posts.

    What: one ring of `sides` verts per point, quads between the rings, a cap
    fan at each end. Cheaper and rounder than a chain of cylinders.
    Why: a sagging cord is what makes bunting read as strung, not as floating
    triangles.
    """
    import bpy
    pts = [Vector(p) for p in points]
    tangents = []
    for i, p in enumerate(pts):
        if i == 0:
            t = pts[1] - pts[0]
        elif i == len(pts) - 1:
            t = pts[-1] - pts[-2]
        else:
            t = (pts[i + 1] - pts[i - 1])
        t.normalize()
        tangents.append(t)
    up = Vector((0.0, 0.0, 1.0))
    verts = []
    rings = []
    for p, t in zip(pts, tangents):
        axis = up if abs(t.dot(up)) < 0.9 else Vector((0.0, 1.0, 0.0))
        u = t.cross(axis)
        u.normalize()
        v = t.cross(u)
        v.normalize()
        ring = []
        for k in range(sides):
            ang = 2.0 * math.pi * k / sides
            q = p + (u * math.cos(ang) + v * math.sin(ang)) * radius
            ring.append(len(verts))
            verts.append((q.x, q.y, q.z))
        rings.append(ring)
    faces = []
    for i in range(len(rings) - 1):
        r0, r1 = rings[i], rings[i + 1]
        for k in range(sides):
            k1 = (k + 1) % sides
            faces.append((r0[k], r0[k1], r1[k1], r1[k]))
    for ring in (rings[0], rings[-1]):
        for k in range(1, sides - 1):
            faces.append((ring[0], ring[k], ring[k + 1]))
    return _adopt(family, _mesh_object(name, verts, faces), material, name)


def box(family, name, dims, loc, material, bevel=None, rot=None):
    """A bevelled or plain box, applied at size (the repo's established helper)."""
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
    obj.name = name
    if material is not None:
        obj.data.materials.append(family.mat(material))
    if w > 0.0:
        mod = obj.modifiers.new("Bevelled-edge", "BEVEL")
        mod.segments = 2
        mod.width = w
        bpy.context.view_layer.objects.active = obj
        obj.select_set(True)
        bpy.ops.object.modifier_apply(modifier=mod.name)
        obj.select_set(False)
    bpy.context.view_layer.objects.active = obj
    obj.select_set(True)
    bpy.ops.object.shade_flat()
    obj.select_set(False)
    family.model_objects.append(obj)
    return obj


def cylinder(family, name, radius, depth, loc, material, vertices=8, bevel=None, rot=None):
    """A low-poly cylinder (6 sides by default: a forged pole, not a smooth tube)."""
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
    obj.name = name
    if material is not None:
        obj.data.materials.append(family.mat(material))
    if w > 0.0:
        mod = obj.modifiers.new("Bevelled-edge", "BEVEL")
        mod.segments = 2
        mod.width = w
        bpy.context.view_layer.objects.active = obj
        obj.select_set(True)
        bpy.ops.object.modifier_apply(modifier=mod.name)
        obj.select_set(False)
    bpy.context.view_layer.objects.active = obj
    obj.select_set(True)
    bpy.ops.object.shade_flat()
    obj.select_set(False)
    family.model_objects.append(obj)
    return obj


def ring(family, name, major, minor, loc, material, major_seg=6, minor_seg=3, rot=None):
    """A small brass ring, cheap at 6x3 segments: a collar or a finial ring."""
    import bpy
    bpy.ops.mesh.primitive_torus_add(major_radius=major, minor_radius=minor,
                                     major_segments=major_seg, minor_segments=minor_seg)
    obj = bpy.context.active_object
    if rot is not None:
        obj.rotation_euler = rot
        bpy.ops.object.transform_apply(location=False, rotation=True, scale=False)
    obj.location = loc
    obj.name = name
    obj.data.materials.append(family.mat(material))
    bpy.context.view_layer.objects.active = obj
    obj.select_set(True)
    bpy.ops.object.shade_flat()
    obj.select_set(False)
    family.model_objects.append(obj)
    return obj


# ---------------------------------------------------------------------------
# model builders
# ---------------------------------------------------------------------------

def build_banner(family, rng):
    """Hanging banner: a 6-sided pole with a crossarm carrying a tapered cloth.

    What: brass plinth and collar, slate pole, brass crossarm with a stud at
    each end and a finial, a teal cloth tapering from 72 cm to 44 cm with a
    brass hem bar, and the nameplate with its glass cover on the cloth face.
    Why: the market/place banner - the shape a town's name is announced under.
    """
    box(family, "base", (0.34, 0.34, 0.06), (0.0, 0.0, 0.03), "pal_brass", bevel=True)
    cylinder(family, "pole", 0.055, 2.30, (0.0, 0.0, 1.15), "pal_slate", vertices=6)
    cylinder(family, "collar", 0.080, 0.05, (0.0, 0.0, 0.46), "pal_brass", vertices=6)
    cylinder(family, "finial", 0.060, 0.12, (0.0, 0.0, 2.36), "pal_brass", vertices=6)
    box(family, "arm", (0.05, 0.86, 0.05), (0.0, 0.43, 2.30), "pal_brass", bevel=True)
    cylinder(family, "stud-left", 0.030, 0.07, (0.0, 0.06, 2.30), "pal_brass", vertices=6,
             rot=(math.radians(90.0), 0.0, 0.0))
    cylinder(family, "stud-right", 0.030, 0.07, (0.0, 0.80, 2.30), "pal_brass", vertices=6,
             rot=(math.radians(90.0), 0.0, 0.0))
    prism(family, "cloth", [
        (0.0, 0.79, 2.26), (0.0, 0.07, 2.26), (0.0, 0.21, 1.00), (0.0, 0.65, 1.00),
    ], CLOTH_THICKNESS, "pal_teal")
    box(family, "header", (0.035, 0.74, 0.045), (0.0, 0.43, 2.26), "pal_brass")
    box(family, "hem", (0.04, 0.46, 0.035), (0.0, 0.43, 1.00), "pal_brass")
    nameplate(family,
              [(0.0, 0.24, 1.41), (0.0, 0.62, 1.41), (0.0, 0.62, 1.85), (0.0, 0.24, 1.85)],
              "pal_brass", (1.0, 0.0, 0.0))


def flag_point(y, z, nu, y0, width, amp, period, ripple):
    """A point on the rippling flag cloth: sag grows from the pole to the fly edge.

    What: the cloth's vertical sag and its fly-direction ripple both scale with
    the distance from the pole, so the flag is fixed at the hoist and free at
    the fly - the way a flag on a pole actually hangs.
    Why: it is the one function the flag's cloth grid and the plate laid on it
    share, so the nameplate follows the cloth instead of floating off it.
    """
    i = (y - y0) / width
    amp_i = amp * max(0.0, min(1.0, i))
    phase = 2.0 * math.pi * (y - y0) / period
    x = ripple * max(0.0, min(1.0, i)) * math.cos(phase)
    return Vector((x, y, z + amp_i * math.sin(phase)))


def flag_normal(y, z, nu, y0, width, amp, period, ripple):
    """The flag surface's front normal at a point (used to lay the plate flat)."""
    h = 0.05
    a = flag_point(y - h, z, nu, y0, width, amp, period, ripple)
    b = flag_point(y + h, z, nu, y0, width, amp, period, ripple)
    ty = b - a
    tz = Vector((0.0, 0.0, 1.0))
    n = ty.cross(tz)
    n.normalize()
    return n


def build_flag(family, rng):
    """Flagpole flag: brass plinth, 6-sided pole, finial ring, a rippling flag.

    What: a 9x6 grid of cloth, rippled by flag_point, solidified to 18 mm so it
    has a real edge; a brass sleeve where it is tied to the pole; the nameplate
    and its glass cover laid on the rippling surface at the flag's centre.
    Why: a place's flag - the name carried on cloth that moves, so the place
    reads as inhabited rather than as a box with a label.
    """
    box(family, "base", (0.52, 0.52, 0.10), (0.0, 0.0, 0.05), "pal_brass", bevel=True)
    cylinder(family, "pole", 0.060, 3.60, (0.0, 0.0, 1.80), "pal_slate", vertices=6)
    cylinder(family, "collar", 0.085, 0.06, (0.0, 0.0, 0.30), "pal_brass", vertices=6)
    cylinder(family, "finial", 0.075, 0.14, (0.0, 0.0, 3.63), "pal_brass", vertices=6)
    box(family, "sleeve", (0.05, 1.20, 0.04), (0.0, 0.60, 3.21), "pal_brass")

    nu, nv = 8, 5
    y0, fly = 0.02, 1.17
    z_bottom, z_top = 2.50, 3.20
    amp, period, ripple = 0.055, 0.62, 0.030
    width = fly - y0
    verts = []
    faces = []
    for j in range(nv):
        z = z_bottom + (z_top - z_bottom) * j / (nv - 1)
        for i in range(nu):
            y = y0 + width * i / (nu - 1)
            p = flag_point(y, z, nu, y0, width, amp, period, ripple)
            verts.append((p.x, p.y, p.z))
    for j in range(nv - 1):
        for i in range(nu - 1):
            a = j * nu + i
            faces.append((a, a + 1, a + nu + 1, a + nu))
    import bpy
    mesh = bpy.data.meshes.new("flag-cloth")
    mesh.from_pydata(verts, [], faces)
    obj = bpy.data.objects.new("flag-cloth", mesh)
    bpy.context.scene.collection.objects.link(obj)
    mod = obj.modifiers.new("Cloth-thickness", "SOLIDIFY")
    mod.thickness = CLOTH_THICKNESS
    mod.offset = 0.0
    bpy.context.view_layer.objects.active = obj
    obj.select_set(True)
    bpy.ops.object.modifier_apply(modifier=mod.name)
    obj.select_set(False)
    _adopt(family, obj, "pal_teal", "flag-cloth")

    # the fly edge's weighted hem bar, sampled from the cloth's own ripple so it
    # rides the wave instead of cutting through it
    prism(family, "fly-hem", [
        flag_point(1.16, 3.20, nu, y0, width, amp, period, ripple),
        flag_point(1.18, 3.20, nu, y0, width, amp, period, ripple),
        flag_point(1.18, 2.50, nu, y0, width, amp, period, ripple),
        flag_point(1.16, 2.50, nu, y0, width, amp, period, ripple),
    ], 0.014, "pal_brass")

    yc, zc = 0.585, 2.85
    n = flag_normal(yc, zc, nu, y0, width, amp, period, ripple)
    corners = []
    for (dy, dz) in ((-0.22, -0.15), (0.22, -0.15), (0.22, 0.15), (-0.22, 0.15)):
        corners.append(flag_point(yc + dy, zc + dz, nu, y0, width, amp, period, ripple))
    nameplate(family, corners, "pal_brass", n)


def cord_point(t, x0, x1, z_end, sag):
    """A point on the sagging bunting cord: a parabola from post to post."""
    x = x0 + (x1 - x0) * t
    return Vector((x, 0.0, z_end - sag * 4.0 * t * (1.0 - t)))


def build_pennant(family, rng):
    """Bunting: two posts with a sagging brass cord and four triangular pennants.

    What: a 5-sided tube swept along a 7-point parabola, four 8-triangle
    pennant prisms hanging off it at seeded spacing, and a small hanging slate
    board at the sag carrying the nameplate and its glass cover.
    Why: the string of pennants over a place's street - the family's cheapest
    silhouette and the one that reads as a place being decorated.
    """
    box(family, "base-left", (0.34, 0.34, 0.04), (-1.15, 0.0, 0.02), "pal_brass")
    box(family, "base-right", (0.34, 0.34, 0.04), (1.15, 0.0, 0.02), "pal_brass")
    box(family, "step-left", (0.26, 0.26, 0.04), (-1.15, 0.0, 0.06), "pal_brass")
    box(family, "step-right", (0.26, 0.26, 0.04), (1.15, 0.0, 0.06), "pal_brass")
    cylinder(family, "post-left", 0.050, 1.95, (-1.15, 0.0, 0.975), "pal_slate", vertices=6)
    cylinder(family, "post-right", 0.050, 1.95, (1.15, 0.0, 0.975), "pal_slate", vertices=6)
    cylinder(family, "cap-left", 0.060, 0.08, (-1.15, 0.0, 2.02), "pal_brass", vertices=6)
    cylinder(family, "cap-right", 0.060, 0.08, (1.15, 0.0, 2.02), "pal_brass", vertices=6)

    x0, x1, z_end, sag = -1.15, 1.15, 1.98, 0.22
    steps = 7
    pts = [cord_point(i / (steps - 1), x0, x1, z_end, sag) for i in range(steps)]
    tube(family, "cord", pts, 0.012, 6, "pal_brass")

    for idx, t in enumerate((0.10, 0.32, 0.68, 0.90)):
        p = cord_point(t, x0, x1, z_end, sag)
        w = 0.26 if idx in (0, 3) else 0.34
        drop = 0.34 if idx in (0, 3) else 0.46
        prism(family, f"pennant-{idx}", [
            (0.0, p.y - w * 0.5, p.z - 0.016),
            (0.0, p.y + w * 0.5, p.z - 0.016),
            (0.0, p.y, p.z - 0.016 - drop),
        ], 0.012, "pal_teal")

    mid = cord_point(0.5, x0, x1, z_end, sag)
    prism(family, "board", [
        (0.0, mid.y - 0.18, mid.z - 0.02), (0.0, mid.y + 0.18, mid.z - 0.02),
        (0.0, mid.y + 0.18, mid.z - 0.32), (0.0, mid.y - 0.18, mid.z - 0.32),
    ], 0.02, "pal_slate")
    for side in (-1.0, 1.0):
        box(family, f"hanger-{'left' if side < 0 else 'right'}",
            (0.03, 0.03, 0.05), (0.0, mid.y + side * 0.16, mid.z - 0.045), "pal_brass")
    corners = []
    for dy, dz in ((-0.13, -0.09), (0.13, -0.09), (0.13, 0.09), (-0.13, 0.09)):
        corners.append((0.0, mid.y + dy, mid.z - 0.18 + dz))
    nameplate(family, corners, "pal_brass", (1.0, 0.0, 0.0))


def build_blade(family, rng):
    """Blade banner: a backboard on a post, an arm, two double-sided cloth banners.

    What: brass plinth and collar, slate post, slate backboard with a teal
    stripe, a brass arm with two hanging rods, two tapered teal banners with
    brass hem bars and header rails, and a nameplate with a glass cover on each
    banner's face (nameplate / nameplate-back).
    Why: the projecting banner over a street - the one that is read from both
    sides, which is why this model carries two name faces.
    """
    box(family, "base", (0.52, 0.52, 0.10), (0.0, 0.0, 0.05), "pal_brass", bevel=True)
    cylinder(family, "post", 0.060, 2.30, (0.0, 0.0, 1.15), "pal_slate", vertices=6)
    cylinder(family, "collar", 0.080, 0.06, (0.0, 0.0, 0.42), "pal_brass", vertices=6)
    box(family, "backboard", (0.06, 0.80, 1.00), (-0.10, 0.0, 1.80), "pal_slate")
    box(family, "stripe", (0.02, 0.72, 0.06), (-0.135, 0.0, 2.24), "pal_teal")
    box(family, "arm", (0.62, 0.07, 0.07), (0.20, 0.0, 2.28), "pal_brass")
    # a diagonal tie under the arm: the part that makes a projecting bracket read
    # as built, not as a shelf
    box(family, "tie", (0.34, 0.05, 0.05), (0.17, 0.0, 2.09), "pal_brass",
        rot=(0.0, 0.0, math.radians(28.0)))
    cylinder(family, "arm-cap", 0.045, 0.09, (0.51, 0.0, 2.28), "pal_brass", vertices=6,
             rot=(math.radians(90.0), 0.0, 0.0))
    for side, tag in ((-1.0, "left"), (1.0, "right")):
        y = 0.26 * side
        cylinder(family, f"rod-{tag}", 0.016, 1.86, (0.44, y, 1.35), "pal_brass", vertices=6)
        prism(family, f"cloth-{tag}", [
            (0.44, y + 0.22, 2.22), (0.44, y - 0.22, 2.22),
            (0.44, y - 0.16, 0.46), (0.44, y + 0.16, 0.46),
        ], CLOTH_THICKNESS, "pal_teal")
        box(family, f"hem-{tag}", (0.03, 0.34, 0.03), (0.44, y, 0.46), "pal_brass")
        box(family, f"rail-{tag}", (0.03, 0.46, 0.035), (0.44, y, 2.22), "pal_brass")
    nameplate(family,
              [(0.0, -0.42, 0.62), (0.0, -0.10, 0.62), (0.0, -0.10, 1.06), (0.0, -0.42, 1.06)],
              "pal_brass", (1.0, 0.0, 0.0))
    plate(family, "nameplate-back",
          [(0.452, 0.10, 0.62), (0.452, 0.42, 0.62), (0.452, 0.42, 1.06), (0.452, 0.10, 1.06)],
          "pal_brass", normal=(1.0, 0.0, 0.0))
    plate(family, "glass-back",
          [(0.457, 0.10, 0.62), (0.457, 0.42, 0.62), (0.457, 0.42, 1.06), (0.457, 0.10, 1.06)],
          "pal_glass", normal=(1.0, 0.0, 0.0))


BUILDERS = {
    "banner": build_banner,
    "flag": build_flag,
    "pennant": build_pennant,
    "blade": build_blade,
}


def recentre(family):
    """Move the model so its bounds sit on the ground, centred on its base.

    What: shifts every object by the same vector (x,y centred, z lifted so the
    lowest point is 0) and bakes the world transform into the mesh data, so the
    GLB's accessor min/max carry world bounds (ground at 0, pivot at base) with
    no node transform to undo. Why: the row's check reads min y straight off the
    accessors, and a place drops the model in at ground level with no offset.
    """
    import bpy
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
    bpy.ops.object.select_all(action="DESELECT")
    for obj in family.model_objects:
        obj.select_set(True)
        bpy.context.view_layer.objects.active = obj
        bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)
        obj.select_set(False)
    return mins + shift, maxs + shift


def triangles_of(family):
    """The model's triangle count, counted the way a glTF index buffer counts it."""
    total = 0
    for obj in family.model_objects:
        mesh = obj.to_mesh()
        mesh.calc_loop_triangles()
        total += len(mesh.loop_triangles)
        obj.to_mesh_clear()
    return total


def export_glb(family, path):
    """Export the model's objects only, as one GLB with transforms applied."""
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
    """Warm sun plus a cool sky fill, the row's two-light preview rig."""
    import bpy
    world = bpy.data.worlds[0] if bpy.data.worlds else bpy.data.worlds.new("World")
    scene.world = world
    world.use_nodes = True
    bg = world.node_tree.nodes.get("Background")
    bg.inputs[0].default_value = (0.20, 0.30, 0.55, 1.0)  # cool sky fill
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
    """A dark ground plane under the preview model (never selected, never exported)."""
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
    """One Cycles preview from a fixed azimuth/elevation, framed on the model."""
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
    """512 px Cycles CPU at 16 samples, no denoising, the row's preview settings."""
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
    """A 45 mm vertical-sensor camera, framed on the model by render_preview."""
    import bpy
    data = bpy.data.cameras.new("preview-camera")
    data.lens = 45
    data.sensor_fit = "VERTICAL"
    data.sensor_height = 40.0
    cam = bpy.data.objects.new("preview-camera", data)
    scene.collection.objects.link(cam)
    return cam


def build_one(name, outdir, seed):
    """Build, export and preview one model; return its triangles, bounds and bytes."""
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
    """Build all four models from one seed and print one line per model."""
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