"""Reusable prop library. Every prop is built at real-world scale (metres, Z up, origin on the floor/at its base)
from bevelled primitives + PBR materials, parented to one root empty, and carries interaction points as child empties
named '<prop>.<point>' (e.g. 'Glass.grip', 'Chair.seat', 'Door.handle'), which studio.animation uses for
grabbing, sitting and opening.

    from studio import props as P
    g = P.make('glass', 'Glass', loc=(0.3, 0, 0.92))
    P.point(g, 'grip')  -> world position of the grip point

Repeated props share mesh data (instancing) via P.instance(). External assets: P.import_asset(path) loads
.blend/.glb/.gltf/.fbx/.obj into the same structure (see config/asset_registry.json)."""
import math, os, bpy, bmesh
from mathutils import Vector, Matrix
from . import materials as M
from .core import empty, hex_lin

LIB = {}


def prop(fn):
    LIB[fn.__name__] = fn
    return fn


def _obj(name, me, parent, mat, loc=(0, 0, 0), rot=(0, 0, 0), bevel=0.0, seg=3, smooth=True):
    ob = bpy.data.objects.new(name, me); bpy.context.scene.collection.objects.link(ob)
    ob.location = loc; ob.rotation_euler = rot
    if parent:
        ob.parent = parent
    if mat:
        me.materials.append(M.get(mat) if isinstance(mat, str) else mat)
    if bevel:
        bv = ob.modifiers.new('bevel', 'BEVEL'); bv.width = bevel; bv.segments = seg; bv.limit_method = 'ANGLE'
        bv.harden_normals = False
    if smooth:
        for p in me.polygons:
            p.use_smooth = True
        try:
            ob.modifiers.new('wn', 'WEIGHTED_NORMAL').keep_sharp = True
        except Exception:
            pass
    return ob


def box(name, size, loc, mat=None, parent=None, bevel=0.006, rot=(0, 0, 0)):
    """size (x, y, z) in metres; loc = centre"""
    me = bpy.data.meshes.new(name); bm = bmesh.new()
    bmesh.ops.create_cube(bm, size=1.0); bmesh.ops.scale(bm, vec=Vector(size), verts=bm.verts)
    bm.to_mesh(me); bm.free()
    return _obj(name, me, parent, mat, loc, rot, bevel)


def cyl(name, r, h, loc, mat=None, parent=None, seg=32, rot=(0, 0, 0), bevel=0.003, r2=None, cap=True):
    """cylinder / cone (r2 = top radius) standing on loc (base centre)"""
    me = bpy.data.meshes.new(name); bm = bmesh.new()
    bmesh.ops.create_cone(bm, cap_ends=cap, segments=seg, radius1=r, radius2=r if r2 is None else r2, depth=h,
                          matrix=Matrix.Translation((0, 0, h / 2)))
    bm.to_mesh(me); bm.free()
    return _obj(name, me, parent, mat, loc, rot, bevel)


def sphere(name, r, loc, mat=None, parent=None, scale=(1, 1, 1), seg=32):
    me = bpy.data.meshes.new(name); bm = bmesh.new()
    bmesh.ops.create_uvsphere(bm, u_segments=seg, v_segments=seg // 2, radius=r)
    bmesh.ops.scale(bm, vec=Vector(scale), verts=bm.verts); bm.to_mesh(me); bm.free()
    return _obj(name, me, parent, mat, loc)


def lathe(name, profile, loc, mat=None, parent=None, seg=40, rot=(0, 0, 0)):
    """revolve a (r, z) profile around Z (bottles, glasses, vases, lamps)"""
    me = bpy.data.meshes.new(name); bm = bmesh.new()
    rings = []
    for r, z in profile:
        ring = [bm.verts.new((r * math.cos(2 * math.pi * i / seg), r * math.sin(2 * math.pi * i / seg), z)) for i in range(seg)]
        rings.append(ring)
    for a, b in zip(rings[:-1], rings[1:]):
        for i in range(seg):
            j = (i + 1) % seg
            bm.faces.new((a[i], a[j], b[j], b[i]))
    if profile[0][0] > 1e-4:
        bm.faces.new(list(reversed(rings[0])))
    bm.normal_update(); bm.to_mesh(me); bm.free()
    return _obj(name, me, parent, mat, loc, rot)


def root(name, loc=(0, 0, 0), rot_z=0.0):
    e = empty(name, loc, size=0.1); e.rotation_euler = (0, 0, math.radians(rot_z)); e['prop'] = 1
    return e


def ipoint(rt, pname, loc):
    """interaction point child empty (local coordinates)"""
    e = empty(f'{rt.name}.{pname}', loc, rt, 0.03); e['ipoint'] = pname
    return e


def point(rt, pname):
    bpy.context.view_layer.update()
    ob = bpy.data.objects.get(f'{rt.name}.{pname}')
    return ob.matrix_world.translation.copy() if ob else rt.matrix_world.translation.copy()


def make(kind, name=None, loc=(0, 0, 0), rot_z=0.0, **kw):
    if kind not in LIB:
        raise KeyError(f'MISSING ASSET: no prop "{kind}". Available: {sorted(LIB)}')
    rt = root(name or kind.capitalize(), loc, rot_z)
    LIB[kind](rt, **kw)
    rt['kind'] = kind
    return rt


def instance(src_root, name, loc, rot_z=0.0):
    """linked-duplicate a whole prop (shares mesh data: cheap memory, fast build)"""
    rt = root(name, loc, rot_z); rt['kind'] = src_root.get('kind', '')
    for ch in src_root.children:
        o = ch.copy(); o.parent = rt; bpy.context.scene.collection.objects.link(o)
        o.name = name + ch.name[len(src_root.name):]
    return rt


# =============================================================== furniture
@prop
def table(rt, w=1.4, d=0.8, h=0.76, top='wood_dark', legs='wood_dark'):
    box(rt.name + '_top', (w, d, 0.04), (0, 0, h - 0.02), top, rt, 0.008)
    box(rt.name + '_apron', (w - 0.1, d - 0.1, 0.08), (0, 0, h - 0.08), legs, rt)
    for sx in (-1, 1):
        for sy in (-1, 1):
            box(rt.name + '_leg', (0.05, 0.05, h - 0.04), (sx * (w / 2 - 0.07), sy * (d / 2 - 0.07), (h - 0.04) / 2), legs, rt)
    ipoint(rt, 'top', (0, 0, h))


@prop
def chair(rt, h=0.46, mat='wood_dark', seat='leather_tan'):
    box(rt.name + '_seat', (0.44, 0.42, 0.05), (0, 0, h), seat, rt, 0.01)
    for sx in (-1, 1):
        for sy in (-1, 1):
            box(rt.name + '_leg', (0.035, 0.035, h), (sx * 0.19, sy * 0.18, h / 2), mat, rt)
    for sx in (-1, 1):
        box(rt.name + '_post', (0.035, 0.035, 0.48), (sx * 0.19, 0.19, h + 0.26), mat, rt)
    box(rt.name + '_back', (0.42, 0.03, 0.22), (0, 0.19, h + 0.36), mat, rt, 0.01)
    ipoint(rt, 'seat', (0, -0.02, h + 0.03))


@prop
def stool(rt, h=0.65, mat='steel_dark', seat='leather_tan'):
    cyl(rt.name + '_seat', 0.18, 0.06, (0, 0, h - 0.06), seat, rt)
    cyl(rt.name + '_post', 0.025, h - 0.06, (0, 0, 0), mat, rt)
    cyl(rt.name + '_base', 0.2, 0.025, (0, 0, 0), mat, rt)
    ipoint(rt, 'seat', (0, 0, h))


@prop
def sofa(rt, w=2.0, mat='fabric_sofa', legs='wood_dark'):
    box(rt.name + '_base', (w, 0.9, 0.25), (0, 0, 0.27), mat, rt, 0.04)
    for i in range(2):
        box(rt.name + '_cushion', (w / 2 - 0.12, 0.62, 0.14), ((i - 0.5) * (w / 2 - 0.08), -0.06, 0.46), mat, rt, 0.05)
    box(rt.name + '_back', (w, 0.22, 0.45), (0, 0.34, 0.62), mat, rt, 0.06)
    for sx in (-1, 1):
        box(rt.name + '_arm', (0.2, 0.9, 0.35), (sx * (w / 2 - 0.1), 0, 0.5), mat, rt, 0.06)
        for sy in (-1, 1):
            cyl(rt.name + '_leg', 0.025, 0.15, (sx * (w / 2 - 0.12), sy * 0.35, 0), legs, rt)
    ipoint(rt, 'seat', (0, -0.1, 0.52))


@prop
def bed(rt, w=1.6, l=2.05, frame='wood_dark', sheet='fabric_bed', blanket='#3a5a7a'):
    box(rt.name + '_frame', (w + 0.08, l + 0.08, 0.3), (0, 0, 0.2), frame, rt, 0.015)
    box(rt.name + '_mattress', (w, l, 0.22), (0, 0, 0.46), sheet, rt, 0.06)
    box(rt.name + '_blanket', (w + 0.04, l * 0.6, 0.05), (0, -l * 0.18, 0.585), M.fabric(rt.name + 'bl', blanket), rt, 0.03)
    box(rt.name + '_head', (w + 0.1, 0.08, 0.9), (0, l / 2 + 0.06, 0.6), frame, rt, 0.02)
    for sx in (-1, 1):
        box(rt.name + '_pillow', (w / 2 - 0.12, 0.38, 0.12), (sx * w / 4, l / 2 - 0.28, 0.62), sheet, rt, 0.05)
    ipoint(rt, 'lie', (0, 0, 0.6)); ipoint(rt, 'sit', (0, -l / 2 + 0.3, 0.56))


@prop
def nightstand(rt, mat='wood_dark'):
    box(rt.name + '_body', (0.45, 0.4, 0.55), (0, 0, 0.275), mat, rt, 0.01)
    box(rt.name + '_drawer', (0.4, 0.01, 0.18), (0, -0.2, 0.4), 'wood_light', rt, 0.004)
    box(rt.name + '_knob', (0.06, 0.02, 0.015), (0, -0.21, 0.4), 'gold', rt, 0.003)
    ipoint(rt, 'top', (0, 0, 0.55))


@prop
def lamp(rt, h=0.5, shade='#efe4cf', light=40.0, color=(1.0, 0.82, 0.6)):
    cyl(rt.name + '_base', 0.08, 0.03, (0, 0, 0), 'ceramic', rt)
    cyl(rt.name + '_stem', 0.012, h * 0.7, (0, 0, 0.03), 'gold', rt)
    sh = cyl(rt.name + '_shade', 0.14, 0.2, (0, 0, h * 0.7), M.emissive(rt.name + 'sh', shade, 1.5), rt, r2=0.09, cap=False)
    L = bpy.data.lights.new(rt.name + '_bulb', 'POINT'); L.energy = light; L.color = color; L.shadow_soft_size = 0.06
    lo = bpy.data.objects.new(rt.name + '_bulb', L); bpy.context.scene.collection.objects.link(lo); lo.parent = rt
    lo.location = (0, 0, h * 0.7 + 0.08)


@prop
def wardrobe(rt, w=1.2, h=2.1, mat='wood_light'):
    box(rt.name + '_body', (w, 0.6, h), (0, 0, h / 2), mat, rt, 0.01)
    for sx in (-1, 1):
        box(rt.name + '_door', (w / 2 - 0.02, 0.01, h - 0.06), (sx * w / 4, -0.305, h / 2), mat, rt, 0.004)
        box(rt.name + '_handle', (0.015, 0.025, 0.25), (sx * 0.05, -0.32, h * 0.52), 'steel', rt, 0.004)


@prop
def shelf(rt, w=1.0, h=1.8, mat='wood_dark', books=True):
    import random
    rnd = random.Random(len(rt.name))
    for sx in (-1, 1):
        box(rt.name + '_side', (0.025, 0.32, h), (sx * w / 2, 0, h / 2), mat, rt)
    for i in range(5):
        z = 0.05 + i * (h - 0.1) / 4
        box(rt.name + '_board', (w, 0.32, 0.025), (0, 0, z), mat, rt)
        if books and i < 4:
            x = -w / 2 + 0.05
            while x < w / 2 - 0.08:
                bw = rnd.uniform(0.025, 0.05); bh = rnd.uniform(0.18, 0.3)
                col = rnd.choice(['#8c2f2f', '#2f4f8c', '#2f6b4f', '#c49a3a', '#444444', '#d9d2c3', '#6b3f7a'])
                box(rt.name + '_book', (bw, 0.22, bh), (x + bw / 2, -0.02, z + 0.0125 + bh / 2), M.get('plastic', color=col), rt, 0.003)
                x += bw + 0.004


@prop
def plant(rt, h=1.1, pot='ceramic'):
    import random
    rnd = random.Random(len(rt.name) + 3)
    cyl(rt.name + '_pot', 0.16, 0.3, (0, 0, 0), pot, rt, r2=0.19)
    cyl(rt.name + '_soil', 0.17, 0.01, (0, 0, 0.28), M.get('concrete', color='#3b2a1d'), rt)
    leaf = M.get('plastic', color='#2f6b2a')
    for i in range(14):
        a = rnd.uniform(0, 2 * math.pi); t = rnd.uniform(0.3, 1.0)
        L = sphere(rt.name + '_leaf', 0.12, (math.cos(a) * 0.15 * t, math.sin(a) * 0.15 * t, 0.3 + h * 0.6 * t), leaf, rt, (1.0, 0.35, 0.06), 12)
        L.rotation_euler = (rnd.uniform(-0.8, 0.8), rnd.uniform(-0.6, 0.6), a)
        cyl(rt.name + '_stem', 0.006, h * 0.6 * t, (0, 0, 0.29), leaf, rt, 6, rot=(0.25 * math.cos(a), -0.25 * math.sin(a), 0))


@prop
def picture(rt, w=0.6, h=0.45, color='#5b84a8'):
    box(rt.name + '_frame', (w, 0.03, h), (0, 0, 0), 'wood_dark', rt, 0.006)
    box(rt.name + '_art', (w - 0.08, 0.01, h - 0.08), (0, -0.016, 0), M.get('plastic', color=color), rt, 0.0)


@prop
def clock(rt, r=0.16):
    cyl(rt.name + '_rim', r, 0.04, (0, 0, 0), 'plastic_black', rt, rot=(math.pi / 2, 0, 0))
    cyl(rt.name + '_face', r * 0.9, 0.041, (0, 0.0005, 0), 'plastic_white', rt, rot=(math.pi / 2, 0, 0))
    h1 = box(rt.name + '_hour', (0.008, 0.005, r * 0.5), (0, -0.045, r * 0.2), 'plastic_black', rt, 0)
    h2 = box(rt.name + '_min', (0.005, 0.005, r * 0.75), (0, -0.046, r * 0.3), 'plastic_black', rt, 0)
    h2.rotation_euler = (0, 0.9, 0)


@prop
def rug(rt, w=2.0, l=1.4, color='#8a3b2e'):
    box(rt.name + '_rug', (w, l, 0.008), (0, 0, 0.004), M.fabric(rt.name + 'r', color, 0.95, 150.0), rt, 0.003)


@prop
def door(rt, w=0.9, h=2.05, mat='wood_light', frame='plastic_white', open_dir=1):
    """door + frame; the leaf is parented to a hinge empty '<name>.hinge' (rotate Z to open)."""
    for sx in (-1, 1):
        box(rt.name + '_jamb', (0.06, 0.14, h + 0.06), (sx * (w / 2 + 0.03), 0, (h + 0.06) / 2), frame, rt)
    box(rt.name + '_lintel', (w + 0.12, 0.14, 0.06), (0, 0, h + 0.03), frame, rt)
    hinge = empty(rt.name + '.hinge', (-w / 2 * open_dir, 0, 0), rt, 0.05); hinge['ipoint'] = 'hinge'
    leaf = box(rt.name + '_leaf', (w - 0.01, 0.04, h - 0.01), (w / 2 * open_dir, 0, h / 2), mat, hinge, 0.006)
    for z in (0.5, 1.1, 1.6):
        box(rt.name + '_panel', (w * 0.7, 0.006, 0.4), (w / 2 * open_dir, -0.022, z), mat, hinge, 0.01)
    cyl(rt.name + '_handle', 0.012, 0.12, (w * 0.9 * open_dir, -0.06, 1.0), 'chrome', hinge, rot=(0, math.pi / 2, 0))
    ipoint(rt, 'handle', (w / 2 * open_dir * 0.8, -0.1, 1.0))
    ipoint(rt, 'front', (0, -0.6, 0))


@prop
def window(rt, w=1.2, h=1.3, sill=0.9, light=True, color=(0.85, 0.92, 1.0), power=60.0):
    """window frame + panes + a sky-coloured emissive backing + an area light shining in (motivated daylight)"""
    f = 'plastic_white'
    for sx in (-1, 1):
        box(rt.name + '_side', (0.06, 0.12, h), (sx * w / 2, 0, sill + h / 2), f, rt)
    for z in (sill, sill + h):
        box(rt.name + '_rail', (w + 0.06, 0.12, 0.06), (0, 0, z), f, rt)
    box(rt.name + '_mull', (0.04, 0.1, h), (0, 0, sill + h / 2), f, rt)
    box(rt.name + '_sill', (w + 0.2, 0.25, 0.03), (0, -0.08, sill - 0.03), 'marble', rt)
    box(rt.name + '_sky', (w, 0.01, h), (0, 0.3, sill + h / 2), M.emissive(rt.name + 'sky', '#cfe3f5', 2.5), rt, 0)
    if light:
        L = bpy.data.lights.new(rt.name + '_day', 'AREA'); L.energy = power; L.size = w; L.size_y = h
        L.shape = 'RECTANGLE'; L.color = color
        lo = bpy.data.objects.new(rt.name + '_day', L); bpy.context.scene.collection.objects.link(lo); lo.parent = rt
        lo.location = (0, 0.25, sill + h / 2); lo.rotation_euler = (math.radians(-90), 0, 0)


@prop
def ceiling_light(rt, w=0.6, color='#fff1dc', power=120.0, style='panel'):
    if style == 'panel':
        box(rt.name + '_frame', (w + 0.04, w + 0.04, 0.04), (0, 0, -0.02), 'plastic_white', rt, 0.004)
        box(rt.name + '_diff', (w, w, 0.01), (0, 0, -0.042), M.emissive(rt.name + 'e', color, 6.0), rt, 0)
    else:
        cyl(rt.name + '_cord', 0.004, 0.5, (0, 0, -0.5), 'plastic_black', rt)
        cyl(rt.name + '_shade', 0.18, 0.15, (0, 0, -0.65), 'steel_dark', rt, r2=0.04, cap=False)
        sphere(rt.name + '_bulb', 0.04, (0, 0, -0.62), M.emissive(rt.name + 'e', color, 20.0), rt)
    L = bpy.data.lights.new(rt.name + '_L', 'AREA'); L.energy = power; L.size = w; L.color = hex_lin(color)[:3]
    lo = bpy.data.objects.new(rt.name + '_L', L); bpy.context.scene.collection.objects.link(lo); lo.parent = rt
    lo.location = (0, 0, -0.06 if style == 'panel' else -0.7)


# =============================================================== kitchen / dining
@prop
def counter(rt, w=2.4, d=0.62, h=0.9, body='#e9e5dc', top='granite', handles='steel', upper=True, wall_h=2.6):
    box(rt.name + '_plinth', (w - 0.02, d - 0.06, 0.1), (0, 0.03, 0.05), 'plastic_black', rt)
    box(rt.name + '_body', (w, d - 0.02, h - 0.14), (0, 0.01, 0.1 + (h - 0.14) / 2), M.get('plastic', color=body), rt, 0.004)
    n = max(2, int(w / 0.6))
    for i in range(n):
        x = -w / 2 + (i + 0.5) * w / n
        box(rt.name + '_door', (w / n - 0.012, 0.018, h - 0.18), (x, -d / 2, 0.12 + (h - 0.18) / 2), M.get('plastic', color=body), rt, 0.004)
        box(rt.name + '_handle', (0.16, 0.02, 0.012), (x, -d / 2 - 0.025, h - 0.15), handles, rt, 0.004)
    box(rt.name + '_top', (w + 0.02, d + 0.02, 0.04), (0, 0, h - 0.02), top, rt, 0.004)
    box(rt.name + '_splash', (w, 0.02, 0.55), (0, d / 2 - 0.01, h + 0.275), M.get('tiles', color='#efece6', mortar='#b3ada3', size=(0.15, 0.075), rough=0.15, gloss_var=0.1, offset=0.5), rt, 0)
    if upper:
        for i in range(n):
            x = -w / 2 + (i + 0.5) * w / n
            box(rt.name + '_up', (w / n - 0.012, 0.35, 0.7), (x, d / 2 - 0.175, h + 0.55 + 0.35 + 0.1), M.get('plastic', color=body), rt, 0.004)
            box(rt.name + '_uph', (0.012, 0.02, 0.14), (x + w / n / 2 - 0.06, d / 2 - 0.37, h + 0.75), handles, rt, 0.004)
        L = bpy.data.lights.new(rt.name + '_under', 'AREA'); L.energy = 25; L.size = w * 0.9; L.size_y = 0.05; L.shape = 'RECTANGLE'
        L.color = (1.0, 0.85, 0.65)
        lo = bpy.data.objects.new(rt.name + '_under', L); bpy.context.scene.collection.objects.link(lo); lo.parent = rt
        lo.location = (0, d / 2 - 0.3, h + 0.62)
    ipoint(rt, 'top', (0, -0.1, h)); ipoint(rt, 'front', (0, -d / 2 - 0.35, 0))


@prop
def sink(rt):
    box(rt.name + '_basin', (0.55, 0.42, 0.02), (0, 0, 0.0), 'steel', rt, 0.01)
    cyl(rt.name + '_tapbase', 0.025, 0.05, (0, 0.17, 0.0), 'chrome', rt)
    t = cyl(rt.name + '_spout', 0.012, 0.32, (0, 0.17, 0.04), 'chrome', rt)
    box(rt.name + '_arm', (0.02, 0.18, 0.02), (0, 0.09, 0.36), 'chrome', rt, 0.008)
    ipoint(rt, 'tap', (0, 0.02, 0.33))


@prop
def stove(rt):
    box(rt.name + '_hob', (0.6, 0.5, 0.012), (0, 0, 0.006), M.get('screen', color='#101012', glow='#000000', strength=0.0), rt, 0.004)
    for x, y in ((-0.15, -0.12), (0.15, -0.12), (-0.15, 0.12), (0.15, 0.12)):
        cyl(rt.name + '_ring', 0.08, 0.002, (x, y, 0.012), 'steel_dark', rt)


@prop
def fridge(rt, w=0.7, h=1.85, color='#d9dadc'):
    m = M.get('metal', color=color, rough=0.3, brushed=True)
    box(rt.name + '_body', (w, 0.68, h), (0, 0, h / 2), m, rt, 0.02)
    box(rt.name + '_gap', (w - 0.02, 0.005, 0.006), (0, -0.342, h * 0.62), 'plastic_black', rt, 0)
    for z in (h * 0.8, h * 0.4):
        box(rt.name + '_handle', (0.02, 0.04, 0.4), (w / 2 - 0.06, -0.37, z), 'chrome', rt, 0.006)
    ipoint(rt, 'handle', (w / 2 - 0.06, -0.45, h * 0.8))


@prop
def kettle(rt):
    lathe(rt.name + '_body', [(0.0, 0), (0.08, 0), (0.085, 0.05), (0.075, 0.17), (0.04, 0.2), (0.0, 0.205)], (0, 0, 0), 'chrome', rt)
    box(rt.name + '_handle', (0.02, 0.03, 0.14), (0, 0.09, 0.14), 'plastic_black', rt, 0.008)


@prop
def glass(rt, h=0.13, r=0.034, fill=0.75, liquid='water'):
    """drinking glass with liquid (liquid object '<name>_liquid' scales in Z to drink)"""
    lathe(rt.name + '_cup', [(0.0, 0.0), (r * 0.85, 0.0), (r * 0.9, 0.008), (r, h), (r * 0.94, h), (r * 0.82, 0.012), (0.0, 0.012)],
          (0, 0, 0), 'glass', rt)
    liq = cyl(rt.name + '_liquid', r * 0.86, (h - 0.02) * fill, (0, 0, 0.012), liquid, rt, 32, r2=r * (0.86 + 0.1 * fill), bevel=0)
    ipoint(rt, 'grip', (0, 0, h * 0.45)); ipoint(rt, 'rim', (0, 0, h))


@prop
def bottle(rt, h=0.26, r=0.034, color='#cfe8f4', cap='#2a6fd6', fill=0.85):
    prof = [(0.0, 0), (r, 0), (r * 1.02, 0.02), (r, h * 0.55), (r * 0.55, h * 0.78), (r * 0.42, h * 0.9), (r * 0.42, h), (0.0, h)]
    lathe(rt.name + '_body', prof, (0, 0, 0), M.glass(rt.name + 'pet', color, 0.08), rt)
    cyl(rt.name + '_liquid', r * 0.95, h * 0.55 * fill, (0, 0, 0.004), 'water', rt, 32, bevel=0)
    cyl(rt.name + '_cap', r * 0.45, 0.022, (0, 0, h), M.get('plastic', color=cap), rt, 24)
    box(rt.name + '_label', (r * 2.06, r * 2.06, h * 0.18), (0, 0, h * 0.3), M.get('plastic', color='#2a6fd6'), rt, 0.01).scale = (1, 1, 1)
    ipoint(rt, 'grip', (0, 0, h * 0.4)); ipoint(rt, 'mouth', (0, 0, h))


@prop
def plate(rt, r=0.13, food=None):
    lathe(rt.name + '_plate', [(0.0, 0), (r * 0.6, 0), (r * 0.65, 0.005), (r, 0.02), (r * 0.97, 0.022), (r * 0.6, 0.008), (0.0, 0.008)],
          (0, 0, 0), 'ceramic', rt)
    if food:
        sphere(rt.name + '_food', r * 0.5, (0, 0, 0.03), M.get('food', color=food), rt, (1, 1, 0.35))


@prop
def phone(rt, screen_glow='#4aa3ff'):
    box(rt.name + '_body', (0.072, 0.008, 0.15), (0, 0, 0.075), 'plastic_black', rt, 0.006)
    box(rt.name + '_screen', (0.066, 0.001, 0.142), (0, -0.0045, 0.075), M.get('screen', color='#0d1620', glow=screen_glow, strength=2.0), rt, 0.004)
    ipoint(rt, 'grip', (0, 0, 0.06))


@prop
def laptop(rt):
    box(rt.name + '_base', (0.34, 0.24, 0.018), (0, 0, 0.009), 'steel', rt, 0.006)
    lid = empty(rt.name + '.hinge', (0, 0.12, 0.018), rt); lid.rotation_euler = (math.radians(-15), 0, 0)
    box(rt.name + '_lid', (0.34, 0.012, 0.23), (0, 0, 0.115), 'steel', lid, 0.006)
    box(rt.name + '_scr', (0.31, 0.002, 0.2), (0, -0.007, 0.115), 'screen', lid, 0)


@prop
def mug(rt, color='#c8442f'):
    lathe(rt.name + '_mug', [(0, 0), (0.04, 0), (0.042, 0.1), (0.038, 0.1), (0.036, 0.008), (0, 0.008)], (0, 0, 0), M.get('ceramic', color=color), rt)
    box(rt.name + '_handle', (0.012, 0.02, 0.06), (0.05, 0, 0.05), M.get('ceramic', color=color), rt, 0.006)
    ipoint(rt, 'grip', (0.05, 0, 0.05))


# =============================================================== bathroom
@prop
def toilet(rt):
    lathe(rt.name + '_bowl', [(0.0, 0), (0.12, 0), (0.13, 0.15), (0.19, 0.36), (0.2, 0.4), (0.0, 0.4)], (0, -0.05, 0), 'ceramic', rt)
    box(rt.name + '_tank', (0.42, 0.18, 0.38), (0, 0.22, 0.6), 'ceramic', rt, 0.03)
    box(rt.name + '_seat', (0.38, 0.44, 0.03), (0, -0.07, 0.415), 'plastic_white', rt, 0.015)
    cyl(rt.name + '_flush', 0.02, 0.01, (0, 0.22, 0.79), 'chrome', rt)
    ipoint(rt, 'seat', (0, -0.08, 0.43))


@prop
def basin(rt):
    cyl(rt.name + '_ped', 0.08, 0.7, (0, 0.05, 0), 'ceramic', rt, r2=0.1)
    lathe(rt.name + '_bowl', [(0.0, 0.7), (0.1, 0.7), (0.24, 0.82), (0.25, 0.86), (0.0, 0.86)], (0, 0, 0), 'ceramic', rt)
    cyl(rt.name + '_tap', 0.015, 0.12, (0, 0.18, 0.86), 'chrome', rt)
    ipoint(rt, 'tap', (0, 0.1, 0.95))


@prop
def mirror(rt, w=0.6, h=0.8):
    box(rt.name + '_frame', (w + 0.04, 0.02, h + 0.04), (0, 0, 0), 'steel_dark', rt, 0.006)
    box(rt.name + '_glass', (w, 0.005, h), (0, -0.012, 0), 'chrome', rt, 0)


# =============================================================== institutions
@prop
def cell_bars(rt, w=2.4, h=2.5, gap=0.14, door=True):
    m = 'steel_dark'
    n = int(w / gap)
    for i in range(n + 1):
        cyl(rt.name + '_bar', 0.014, h, (-w / 2 + i * gap, 0, 0), m, rt, 12)
    for z in (0.08, h * 0.55, h - 0.05):
        box(rt.name + '_rail', (w + 0.04, 0.05, 0.05), (0, 0, z), m, rt, 0.004)
    box(rt.name + '_lock', (0.12, 0.08, 0.18), (w / 2 - 0.5, -0.03, 1.05), m, rt, 0.006)


@prop
def bunk(rt, mat='steel_dark'):
    for sx in (-1, 1):
        for sy in (-1, 1):
            box(rt.name + '_post', (0.04, 0.04, 1.7), (sx * 0.45, sy * 0.95, 0.85), mat, rt, 0.004)
    for z in (0.4, 1.3):
        box(rt.name + '_frame', (0.95, 1.95, 0.05), (0, 0, z), mat, rt, 0.004)
        box(rt.name + '_mat', (0.85, 1.85, 0.12), (0, 0, z + 0.085), M.fabric(rt.name + 'm', '#6f7a6a', 0.95), rt, 0.04)
    ipoint(rt, 'sit', (0, -0.6, 0.55))


@prop
def hospital_bed(rt):
    box(rt.name + '_frame', (0.95, 2.05, 0.1), (0, 0, 0.55), 'steel', rt, 0.01)
    box(rt.name + '_mat', (0.9, 1.95, 0.16), (0, 0, 0.68), M.fabric(rt.name + 'm', '#dfe7ef', 0.95), rt, 0.05)
    box(rt.name + '_head', (0.95, 0.05, 0.7), (0, 1.03, 0.85), 'plastic_white', rt, 0.02)
    for sx in (-1, 1):
        for sy in (-1, 1):
            cyl(rt.name + '_leg', 0.025, 0.5, (sx * 0.42, sy * 0.95, 0.05), 'steel', rt)
            sphere(rt.name + '_wheel', 0.05, (sx * 0.42, sy * 0.95, 0.05), 'rubber', rt)
    for sx in (-1, 1):
        box(rt.name + '_rail', (0.03, 0.9, 0.2), (sx * 0.47, 0.2, 0.85), 'steel', rt, 0.008)
    ipoint(rt, 'lie', (0, 0, 0.78))


@prop
def iv_stand(rt):
    cyl(rt.name + '_pole', 0.012, 1.9, (0, 0, 0.05), 'chrome', rt)
    box(rt.name + '_bag', (0.12, 0.03, 0.2), (0.08, 0, 1.75), M.glass(rt.name + 'b', '#f4fbff', 0.15), rt, 0.02)
    for i in range(5):
        a = i * 2 * math.pi / 5
        box(rt.name + '_foot', (0.3, 0.03, 0.02), (0.15 * math.cos(a), 0.15 * math.sin(a), 0.03), 'chrome', rt, 0.005).rotation_euler = (0, 0, a)


@prop
def monitor(rt, glow='#3ddc84'):
    box(rt.name + '_body', (0.36, 0.06, 0.28), (0, 0, 0.3), 'plastic_white', rt, 0.01)
    box(rt.name + '_scr', (0.32, 0.005, 0.22), (0, -0.032, 0.3), M.get('screen', color='#06120a', glow=glow, strength=1.2), rt, 0)
    cyl(rt.name + '_stand', 0.02, 0.16, (0, 0, 0), 'steel', rt)


@prop
def lab_bench(rt, w=2.0):
    box(rt.name + '_top', (w, 0.75, 0.04), (0, 0, 0.92), M.get('plastic', color='#1b1d1f', rough=0.3), rt, 0.004)
    box(rt.name + '_body', (w - 0.04, 0.7, 0.86), (0, 0, 0.45), M.get('plastic', color='#dfe3e6'), rt, 0.004)
    for i, (x, c) in enumerate(((-0.6, '#3ddc84'), (-0.3, '#2ee6ff'), (0.0, '#ff4d4d'), (0.4, '#ffd23f'))):
        rt2 = make('beaker', rt.name + f'_beaker{i}', (0, 0, 0), color=c); rt2.parent = rt; rt2.location = (x, -0.1, 0.94)
    ipoint(rt, 'top', (0, -0.1, 0.94)); ipoint(rt, 'front', (0, -0.75, 0))


@prop
def beaker(rt, color='#3ddc84'):
    lathe(rt.name + '_glass', [(0, 0), (0.04, 0), (0.042, 0.14), (0.048, 0.15), (0.044, 0.15), (0.038, 0.004), (0, 0.004)], (0, 0, 0), 'glass', rt)
    cyl(rt.name + '_liq', 0.036, 0.07, (0, 0, 0.005), M.emissive(rt.name + 'l', color, 0.6), rt, 24, bevel=0)


@prop
def desk(rt, w=1.4):
    box(rt.name + '_top', (w, 0.7, 0.035), (0, 0, 0.74), 'wood_light', rt, 0.006)
    for sx in (-1, 1):
        box(rt.name + '_side', (0.03, 0.66, 0.72), (sx * (w / 2 - 0.03), 0, 0.36), 'steel_dark', rt, 0.004)
    box(rt.name + '_drawers', (0.4, 0.62, 0.55), (w / 2 - 0.25, 0, 0.42), 'plastic_white', rt, 0.004)
    ipoint(rt, 'top', (0, -0.1, 0.76)); ipoint(rt, 'seat', (0, -0.55, 0.48))


@prop
def office_chair(rt):
    box(rt.name + '_seat', (0.48, 0.46, 0.08), (0, 0, 0.47), 'fabric_sofa', rt, 0.03)
    box(rt.name + '_back', (0.46, 0.06, 0.55), (0, 0.22, 0.8), 'fabric_sofa', rt, 0.03)
    cyl(rt.name + '_post', 0.025, 0.4, (0, 0, 0.06), 'chrome', rt)
    for i in range(5):
        a = i * 2 * math.pi / 5
        box(rt.name + '_foot', (0.32, 0.04, 0.03), (0.16 * math.cos(a), 0.16 * math.sin(a), 0.06), 'plastic_black', rt, 0.008).rotation_euler = (0, 0, a)
    ipoint(rt, 'seat', (0, -0.02, 0.51))


@prop
def elevator_panel(rt, floors=6):
    box(rt.name + '_plate', (0.16, 0.02, 0.6), (0, 0, 1.2), 'steel', rt, 0.004)
    for i in range(floors):
        cyl(rt.name + '_btn', 0.016, 0.012, ((i % 2 - 0.5) * 0.06, -0.012, 1.0 + (i // 2) * 0.08), M.emissive(rt.name + f'b{i}', '#ffcf6a', 0.4), rt, 16, rot=(math.pi / 2, 0, 0))
    cyl(rt.name + '_alarm', 0.02, 0.012, (0, -0.012, 0.95), M.emissive(rt.name + 'al', '#ff4d4d', 0.8), rt, 16, rot=(math.pi / 2, 0, 0))
    box(rt.name + '_disp', (0.1, 0.01, 0.06), (0, -0.012, 1.45), M.get('screen', color='#100404', glow='#ff3b3b', strength=2.0), rt, 0)
    ipoint(rt, 'alarm', (0, -0.02, 0.95)); ipoint(rt, 'button', (0, -0.02, 1.08))


# =============================================================== outdoor
@prop
def rock(rt, size=0.6, seed=1, mat=None):
    import random
    rnd = random.Random(seed)
    s = sphere(rt.name + '_rock', size, (0, 0, size * 0.35), mat or M.get('concrete', color='#6e5a45', rough=0.9, stains=0.35), rt,
               (rnd.uniform(0.8, 1.3), rnd.uniform(0.7, 1.1), rnd.uniform(0.45, 0.7)), 20)
    tex = bpy.data.textures.new(rt.name + 'rk', 'VORONOI'); tex.noise_scale = size * 0.6
    d = s.modifiers.new('disp', 'DISPLACE'); d.texture = tex; d.strength = size * 0.25
    s.rotation_euler = (0, 0, rnd.uniform(0, 6.28))


@prop
def cactus(rt, h=1.6):
    m = M.get('grass', color='#3f6b35')
    cyl(rt.name + '_trunk', 0.11, h, (0, 0, 0), m, rt, 16, r2=0.09)
    for s in (-1, 1):
        cyl(rt.name + '_armh', 0.07, 0.25, (s * 0.1, 0, h * 0.45), m, rt, 12, rot=(0, s * math.pi / 2, 0))
        cyl(rt.name + '_armv', 0.07, 0.4, (s * 0.33, 0, h * 0.45), m, rt, 12)


@prop
def tree(rt, h=5.0):
    cyl(rt.name + '_trunk', 0.15, h * 0.55, (0, 0, 0), M.get('wood', color='#5a4030', dark='#2a1e16', plank=1.0, rough=0.9, floor=False), rt, 12, r2=0.1)
    leaf = M.get('grass', color='#3f6a2a')
    for i, (x, y, z, r) in enumerate(((0, 0, 0.75, 1.3), (0.6, 0.2, 0.62, 0.9), (-0.55, -0.2, 0.65, 0.95), (0.1, -0.5, 0.85, 0.8))):
        sp = sphere(rt.name + '_crown', r, (x, y, h * z), leaf, rt, (1, 1, 0.85), 16)
        tex = bpy.data.textures.new(rt.name + f'cr{i}', 'CLOUDS'); tex.noise_scale = 0.4
        d = sp.modifiers.new('disp', 'DISPLACE'); d.texture = tex; d.strength = 0.35


@prop
def car(rt, color='#1d2228', glass_tint='#2a3540'):
    """simplified sedan (body, cabin, windows, wheels, lights). Door point for interaction."""
    body = M.get('plastic', color=color, rough=0.2, coat=1.0)
    box(rt.name + '_body', (1.8, 4.5, 0.6), (0, 0, 0.6), body, rt, 0.12)
    box(rt.name + '_cabin', (1.62, 2.3, 0.55), (0, 0.2, 1.15), body, rt, 0.14)
    gm = M.glass(rt.name + 'g', glass_tint, 0.05)
    box(rt.name + '_wind', (1.5, 2.32, 0.42), (0, 0.2, 1.16), gm, rt, 0.12)
    for sx in (-1, 1):
        for sy in (-1, 1):
            w = cyl(rt.name + '_tyre', 0.34, 0.24, (sx * 0.8 - sx * 0.12, sy * 1.45, 0.34), 'rubber', rt, 28, rot=(0, math.pi / 2, 0))
            cyl(rt.name + '_rim', 0.2, 0.245, (sx * 0.8 - sx * 0.12, sy * 1.45, 0.34), 'steel', rt, 20, rot=(0, math.pi / 2, 0))
        box(rt.name + '_head', (0.4, 0.04, 0.12), (sx * 0.6, -2.25, 0.72), M.emissive(rt.name + 'hl', '#fff6e0', 1.0), rt, 0.03)
        box(rt.name + '_tail', (0.4, 0.04, 0.1), (sx * 0.6, 2.25, 0.75), M.emissive(rt.name + 'tl', '#ff2a2a', 1.5), rt, 0.03)
    box(rt.name + '_grill', (0.9, 0.04, 0.15), (0, -2.26, 0.55), 'plastic_black', rt, 0.02)
    ipoint(rt, 'door_L', (-0.95, 0.0, 0)); ipoint(rt, 'door_R', (0.95, 0.0, 0))


@prop
def streetlight(rt, h=5.5):
    cyl(rt.name + '_pole', 0.06, h, (0, 0, 0), 'steel_dark', rt, 16, r2=0.045)
    box(rt.name + '_arm', (0.06, 1.0, 0.06), (0, -0.5, h), 'steel_dark', rt, 0.02)
    box(rt.name + '_lamp', (0.25, 0.45, 0.08), (0, -1.0, h - 0.04), M.emissive(rt.name + 'e', '#ffe3b0', 4.0), rt, 0.02)


@prop
def house(rt, w=8.0, d=7.0, h=3.2, wall='#e8dccb', roof='#3a3f48'):
    box(rt.name + '_walls', (w, d, h), (0, 0, h / 2), M.get('paint', color=wall), rt, 0.02)
    r = box(rt.name + '_roof', (w + 0.6, d * 0.75, 0.25), (0, 0, h + 1.0), M.get('concrete', color=roof, rough=0.7), rt, 0.02)
    r.rotation_euler = (math.radians(28), 0, 0); r.location = (0, -d * 0.2, h + 0.95)
    r2 = box(rt.name + '_roof2', (w + 0.6, d * 0.75, 0.25), (0, d * 0.2, h + 0.95), M.get('concrete', color=roof, rough=0.7), rt, 0.02)
    r2.rotation_euler = (math.radians(-28), 0, 0)
    for x in (-w * 0.3, w * 0.3):
        box(rt.name + '_win', (1.1, 0.06, 1.2), (x, -d / 2, 1.6), M.emissive(rt.name + 'w', '#ffe8c0', 0.8), rt, 0.01)
    box(rt.name + '_door', (1.0, 0.06, 2.1), (0, -d / 2, 1.05), 'wood_dark', rt, 0.01)


# =============================================================== external assets
def import_asset(path, name=None, loc=(0, 0, 0), rot_z=0.0, scale=1.0):
    """Import a licensed external model (.blend collection, .glb/.gltf, .fbx, .obj) under a prop root.
    Record its source + licence in config/asset_registry.json."""
    if not os.path.isfile(path):
        raise FileNotFoundError(f'MISSING ASSET: {path}')
    before = set(bpy.data.objects)
    ext = os.path.splitext(path)[1].lower()
    if ext == '.blend':
        with bpy.data.libraries.load(path, link=False) as (src, dst):
            dst.objects = list(src.objects)
        for o in dst.objects:
            if o: bpy.context.scene.collection.objects.link(o)
    elif ext in ('.glb', '.gltf'):
        bpy.ops.import_scene.gltf(filepath=path)
    elif ext == '.fbx':
        bpy.ops.import_scene.fbx(filepath=path)
    elif ext == '.obj':
        bpy.ops.wm.obj_import(filepath=path)
    else:
        raise ValueError('unsupported format ' + ext)
    rt = root(name or os.path.splitext(os.path.basename(path))[0], loc, rot_z); rt.scale = (scale,) * 3
    for o in set(bpy.data.objects) - before:
        if o.parent is None and o is not rt:
            o.parent = rt
    rt['kind'] = 'imported'; rt['source'] = path
    return rt
