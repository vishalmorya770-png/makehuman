"""Mechanism library: lock assets whose animation follows the real mechanism, not hand-placed keys.

Props (registered in studio.props, so storyboards can `make` them):
    pin_tumbler   cutaway pin-tumbler cylinder (display scale, ~0.34 m long): housing, rotating plug, 5 pin stacks
                  (brass key pins, steel driver pins, springs) and a shear-line glow strip. cut=False gives the
                  closed cylinder (round plug face + keyway) for exterior shots.
    flat_key      flat key whose blade profile IS its bitting (cut depths 1..5); the pins read this profile.
    wooden_lock   ancient Egyptian-style wooden pin lock: door, staple housing, bolt with pin holes, falling pins,
                  wooden key with pegs (real scale).
    padlock       Indian-style brass padlock on a door hasp (real scale), shackle pops when opened.
    stage         dark cyclorama + key/rim lights, for mechanism inserts placed away from the set.

Animation (storyboard scene "mechanisms": [...], seconds from scene start):
    {"do": "insert",   "lock": "L", "key": "K", "at": 0.2, "dur": 1.5}         key slides fully in
    {"do": "withdraw", "lock": "L", "key": "K", "at": 0.0, "dur": 0.6}
    {"do": "turn",     "lock": "L", "at": 0.3, "dur": 0.8, "angle": 90}        plug turns ONLY if every key-pin/driver
                                                                                gap sits on the shear line; otherwise
                                                                                it jams (small jiggle) - decided by
                                                                                the geometry at that frame
    {"do": "shear_glow", "lock": "L", "at": 0.5, "until": 2.0}
    {"do": "drop_pins" | "insert" | "lift" | "slide", "lock": <wooden_lock>, ...}
    {"do": "insert" | "turn", "lock": <padlock>, ...}                          padlock: key in, quarter turn, shackle up
Pin heights are sampled every frame from the key offsets, so pins ride the bitting exactly as a real key lifts them.
"""
import math
import bpy, bmesh
from mathutils import Vector, Matrix
from . import props as P, materials as M
from .core import empty, fcurves, hex_lin

D2R = math.pi / 180
# pin-tumbler geometry (display scale, metres)
RP = 0.05                      # plug radius = shear line height
XS = [-0.10, -0.05, 0.0, 0.05, 0.10]
PIN_R = 0.0125
Z_FLOOR = -0.03                # lowest key-pin bottom (no key)
LD = 0.05                      # driver pin length
Z_TOP = 0.19                   # chamber top (spring seat)
FRONT = -0.16                  # plug front face x
KEY_LEN = 0.30
RIDGE = 0.026
OUT = -0.45                    # key offset when withdrawn (key root x = FRONT + offset)


def mat(name, color, rough=0.3, metal=1.0):
    m = bpy.data.materials.get(name)
    if m: return m
    m = bpy.data.materials.new(name); m.use_nodes = True
    b = m.node_tree.nodes.get('Principled BSDF')
    b.inputs['Base Color'].default_value = hex_lin(color); b.inputs['Roughness'].default_value = rough
    b.inputs['Metallic'].default_value = metal
    return m


def BRASS(): return mat('LOCK_brass', '#d2a341', 0.28)
def NICKEL(): return mat('LOCK_nickel', '#a9adb3', 0.32)
def STEEL(): return mat('LOCK_steel', '#7c8087', 0.38)
def SPRING(): return mat('LOCK_spring', '#c9ccd1', 0.25)
def KEYMAT(): return mat('LOCK_key', '#d8dbe0', 0.22)
def WOOD(): return M.get('wood_light')
def WOOD_D(): return M.get('wood_dark')


def glow(name, color, strength):
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear()
    o = nt.nodes.new('ShaderNodeOutputMaterial'); e = nt.nodes.new('ShaderNodeEmission')
    e.inputs['Color'].default_value = hex_lin(color); e.inputs['Strength'].default_value = strength
    nt.links.new(e.outputs[0], o.inputs['Surface'])
    return m


def _bake_bool(ob, cutters, op='DIFFERENCE'):
    """apply boolean cuts now (exact solver) so the mesh can be animated/instanced freely; cutters are deleted"""
    for c in cutters:
        b = ob.modifiers.new('cut', 'BOOLEAN'); b.object = c; b.operation = op; b.solver = 'EXACT'
        c.hide_render = True; c.display_type = 'WIRE'
    bpy.context.view_layer.update()
    dg = bpy.context.evaluated_depsgraph_get()
    me = bpy.data.meshes.new_from_object(ob.evaluated_get(dg))
    old = ob.data; ob.modifiers.clear(); ob.data = me
    keep = [m for m in old.materials if m]
    me.materials.clear()
    for m in keep: me.materials.append(m)
    for poly in me.polygons: poly.material_index = 0
    try: me.set_sharp_from_angle(angle=math.radians(32))
    except Exception: pass
    for c in cutters: bpy.data.objects.remove(c, do_unlink=True)
    return ob


def _cutter_box(size, loc, rot=(0, 0, 0), parent=None):
    return P.box('_cutter', size, loc, None, parent, 0, rot)


def _cutter_cyl(r, h, loc, rot=(0, 0, 0), seg=40, parent=None):
    return P.cyl('_cutter', r, h, loc, None, parent, seg, rot, 0)


def _spring(name, parent, loc, r=0.0105, wire=0.0016, turns=6, mat_=None):
    """helix spring hanging DOWN from its origin, unit length 1 m (scale Z = length)"""
    cu = bpy.data.curves.new(name, 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = wire; cu.bevel_resolution = 3
    sp = cu.splines.new('POLY'); n = turns * 16; sp.points.add(n)
    for i in range(n + 1):
        a = 2 * math.pi * turns * i / n
        sp.points[i].co = (r * math.cos(a), r * math.sin(a), -i / n, 1)
    ob = bpy.data.objects.new(name, cu); bpy.context.scene.collection.objects.link(ob)
    ob.parent = parent; ob.location = loc; cu.materials.append(mat_ or SPRING())
    return ob


# =============================================================== flat key
def key_profile(bitting):
    """(u, z) top edge of the blade; u = 0 at the shoulder, cut i sits under pin i when fully inserted"""
    pts = [(0.0, RIDGE)]
    for i, b in enumerate(bitting):
        u = XS[i] - FRONT; zc = -0.016 + 0.007 * (b - 1)
        pts += [(u - 0.017, RIDGE), (u - 0.0045, zc), (u + 0.0045, zc), (u + 0.017, RIDGE)]
    pts += [(KEY_LEN - 0.015, RIDGE), (KEY_LEN, -0.02)]
    return pts


def blade_height(profile, u):
    if u < 0 or u > KEY_LEN: return -1.0
    for (u0, z0), (u1, z1) in zip(profile[:-1], profile[1:]):
        if u0 <= u <= u1:
            return z0 + (z1 - z0) * ((u - u0) / max(1e-9, u1 - u0))
    return -1.0


def cut_z(b):
    return -0.016 + 0.007 * (b - 1)


@P.prop
def flat_key(rt, bitting=(3, 1, 4, 2, 5), material=None, bow='#d8dbe0', thick=0.011):
    """display-scale key; scale the root for a real key (0.13 ~ 6 cm Yale key)"""
    prof = key_profile(bitting)
    poly = [(0.0, -0.035)] + prof + [(KEY_LEN, -0.035)]
    me = bpy.data.meshes.new(rt.name + '_blade'); bm = bmesh.new()
    vs = [bm.verts.new((u, -thick / 2, z)) for u, z in poly]
    f = bm.faces.new(vs)
    r = bmesh.ops.extrude_face_region(bm, geom=[f])
    bmesh.ops.translate(bm, vec=(0, thick, 0), verts=[v for v in r['geom'] if isinstance(v, bmesh.types.BMVert)])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    bm.to_mesh(me); bm.free()
    km = material or KEYMAT()
    blade = P._obj(rt.name + '_blade', me, rt, km, smooth=False)
    try: me.set_sharp_from_angle(angle=math.radians(30))
    except Exception: pass
    # long grooves on the blade (warding) - thin darker strips
    P.box(rt.name + '_groove', (KEY_LEN * 0.9, 0.002, 0.006), (KEY_LEN * 0.47, -thick / 2 - 0.0005, -0.012), STEEL(), rt, 0)
    # shoulder + bow with a hole
    P.box(rt.name + '_shoulder', (0.02, thick, 0.075), (-0.01, 0, -0.005), km, rt, 0.002)
    b = P.cyl(rt.name + '_bow', 0.065, thick * 1.1, (-0.075, thick * 0.55, -0.005), km, rt, 48, (math.pi / 2, 0, 0), 0.004)
    _bake_bool(b, [_cutter_cyl(0.015, 0.1, (-0.105, 0.05, -0.005), (math.pi / 2, 0, 0), parent=rt)])
    rt['bitting'] = list(bitting)
    P.ipoint(rt, 'grip', (-0.075, 0, -0.005)); P.ipoint(rt, 'tip', (KEY_LEN, 0, 0))
    for i in range(len(bitting)):
        P.ipoint(rt, f'cut{i + 1}', (XS[i] - FRONT, 0, cut_z(bitting[i])))


# =============================================================== pin tumbler cylinder
@P.prop
def pin_tumbler(rt, bitting=(3, 1, 4, 2, 5), cut=True, housing='#6c727b'):
    """bitting = the key this lock is keyed to (key-pin lengths are made from it)"""
    hm = mat('LOCK_housing_' + housing.strip('#'), housing, 0.34)
    L = 0.32
    rnd = P.cyl(rt.name + '_housing_round', 0.075, L, (FRONT, 0, 0), hm, rt, 64, (0, math.pi / 2, 0), 0.004)
    tow = P.box(rt.name + '_housing_tower', (L, 0.11, Z_TOP + 0.03), (FRONT + L / 2, 0, (Z_TOP + 0.03) / 2), hm, rt, 0.006)
    pivot = empty(rt.name + '.plug', (0, 0, 0), rt, 0.08); pivot['ipoint'] = 'plug'
    plug = P.cyl(rt.name + '_plug', RP, L - 0.01, (FRONT, 0, 0), BRASS(), pivot, 64, (0, math.pi / 2, 0), 0.003)
    lip = P.cyl(rt.name + '_plug_lip', RP + 0.012, 0.012, (FRONT - 0.012, 0, 0), BRASS(), pivot, 64, (0, math.pi / 2, 0), 0.003)
    for ob in (rnd, tow):
        cs = [_cutter_cyl(RP + 0.0015, L + 0.1, (FRONT - 0.05, 0, 0), (0, math.pi / 2, 0), 64, rt)]
        cs += [_cutter_cyl(PIN_R + 0.0018, 0.3, (x, 0, -0.04), seg=32, parent=rt) for x in XS]
        if cut: cs.append(_cutter_box((1, 0.5, 1), (0, -0.25, 0.05), parent=rt))
        _bake_bool(ob, cs)
    cs = [_cutter_cyl(PIN_R + 0.0018, 0.2, (x, 0, Z_FLOOR - 0.002), seg=32, parent=rt) for x in XS]
    cs.append(_cutter_box((L + 0.2, 0.014, 0.075), (0, 0, -0.0055), parent=rt))           # keyway
    if cut: cs.append(_cutter_box((1, 0.5, 1), (0, -0.25, 0), parent=rt))
    _bake_bool(plug, cs)
    _bake_bool(lip, [_cutter_box((0.1, 0.014, 0.075), (FRONT - 0.01, 0, -0.0055), parent=rt)] + ([_cutter_box((1, 0.5, 1), (0, -0.25, 0), parent=rt)] if cut else []))
    # pins
    for i, (x, b) in enumerate(zip(XS, bitting)):
        lk = RP - cut_z(b)
        kp = P.cyl(f'{rt.name}_keypin{i + 1}', PIN_R, lk, (x, 0, Z_FLOOR), BRASS(), pivot, 32, bevel=0.004)
        kp['len'] = lk
        dp = P.cyl(f'{rt.name}_driver{i + 1}', PIN_R, LD, (x, 0, Z_FLOOR + lk), STEEL(), rt, 32, bevel=0.003)
        sp = _spring(f'{rt.name}_spring{i + 1}', rt, (x, 0, Z_TOP))
        sp.scale.z = Z_TOP - (Z_FLOOR + lk + LD)
        P.ipoint(rt, f'keypin{i + 1}', (x, -0.02, Z_FLOOR + lk * 0.5))
        P.ipoint(rt, f'driver{i + 1}', (x, -0.02, Z_FLOOR + lk + LD * 0.5))
        P.ipoint(rt, f'spring{i + 1}', (x, -0.02, Z_TOP - 0.03))
    # shear line strip (front, glows when keyed) + faint idle state
    sm = glow(rt.name + '_SHEAR', '#ffcf3a', 0.0)
    P.box(rt.name + '_shear', (L + 0.04, 0.0015, 0.0022), (FRONT + L / 2, -0.016 if cut else -0.078, RP), sm, rt, 0)
    P.ipoint(rt, 'shear', (0, -0.02, RP)); P.ipoint(rt, 'face', (FRONT - 0.02, 0, 0)); P.ipoint(rt, 'grip', (0, 0, 0.05))
    rt['bitting'] = list(bitting); rt['cut'] = cut


class PinTumbler:
    """animation state of one pin_tumbler prop and the keys that visit it"""
    def __init__(self, rt):
        self.rt = rt; self.name = rt.name
        self.pivot = bpy.data.objects[rt.name + '.plug']
        self.n = len(rt['bitting'])
        self.kp = [bpy.data.objects[f'{rt.name}_keypin{i + 1}'] for i in range(self.n)]
        self.dp = [bpy.data.objects[f'{rt.name}_driver{i + 1}'] for i in range(self.n)]
        self.sp = [bpy.data.objects[f'{rt.name}_spring{i + 1}'] for i in range(self.n)]
        self.shear = bpy.data.materials[rt.name + '_SHEAR'].node_tree.nodes['Emission'].inputs['Strength']
        self.keys = {}            # key root -> list of (f0, f1, s0, s1)
        self.turns = []           # (f0, f1, angle) requests
        self.glows = []
        self.log = []

    def add_key(self, key_rt):
        if key_rt.name in self.keys: return
        key_rt.parent = self.pivot; key_rt.matrix_parent_inverse.identity()
        key_rt.location = (FRONT + OUT, 0, 0); key_rt.rotation_euler = (0, 0, 0); key_rt.scale = (1, 1, 1)
        self.keys[key_rt.name] = {'rt': key_rt, 'moves': [], 'prof': key_profile(key_rt['bitting'])}

    def move(self, key_rt, f0, f1, s1):
        self.add_key(key_rt); k = self.keys[key_rt.name]
        s0 = k['moves'][-1][3] if k['moves'] else OUT
        k['moves'].append((f0, f1, s0, s1))

    def offset(self, kname, f):
        s = OUT
        for f0, f1, s0, s1 in self.keys[kname]['moves']:
            if f >= f1: s = s1
            elif f >= f0:
                t = (f - f0) / max(1, f1 - f0); t = t * t * (3 - 2 * t); s = s0 + (s1 - s0) * t
        return s

    def pins(self, f):
        """key-pin bottom z per chamber (highest blade under it, else the floor)"""
        out = []
        for i, x in enumerate(XS[:self.n]):
            z = Z_FLOOR
            for kn, k in self.keys.items():
                s = self.offset(kn, f)
                z = max(z, blade_height(k['prof'], x - (FRONT + s)))
            out.append(z)
        return out

    def aligned(self, f):
        zb = self.pins(f)
        tops = [z + self.kp[i]['len'] for i, z in enumerate(zb)]
        return all(abs(t - RP) < 0.0015 for t in tops), [round(t - RP, 4) for t in tops]

    def bake(self, f_start, f_end):
        ang = []          # resolve turn requests against the geometry at their start frame
        for f0, f1, a in sorted(self.turns):
            ok, gaps = self.aligned(f0)
            if a == 0: ok = True       # turning back is always allowed
            self.log.append({'frame': f0, 'turn_to': a, 'opened': ok, 'pin_gap_offsets_m': gaps})
            ang.append((f0, f1, a, ok))
        def angle(f):
            base = 0.0
            for f0, f1, a, ok in ang:
                if f < f0: break
                t = (f - f0) / max(1, f1 - f0)
                if ok:
                    if f >= f1: base = a
                    else: te = t * t * (3 - 2 * t); return base + (a - base) * te
                elif f < f1:     # jam: a little play against the blocking pins, then back
                    return base + 3.5 * math.sin(t * math.pi * 3) * (1 - t)
            return base
        for f in range(f_start, f_end + 1):
            a = angle(f)
            self.pivot.rotation_euler.x = a * D2R; self.pivot.keyframe_insert('rotation_euler', index=0, frame=f)
            zb = self.pins(f)
            for i in range(self.n):
                lk = self.kp[i]['len']
                self.kp[i].location.z = zb[i]; self.kp[i].keyframe_insert('location', index=2, frame=f)
                db = RP if abs(a) > 2.0 else zb[i] + lk          # turned plug holds the drivers at the shear line
                self.dp[i].location.z = db; self.dp[i].keyframe_insert('location', index=2, frame=f)
                self.sp[i].scale.z = Z_TOP - (db + LD); self.sp[i].keyframe_insert('scale', index=2, frame=f)
            for kn, k in self.keys.items():
                k['rt'].location.x = FRONT + self.offset(kn, f); k['rt'].keyframe_insert('location', index=0, frame=f)
        self.shear.default_value = 0.0; self.shear.keyframe_insert('default_value', frame=f_start)
        for f0, f1, st in self.glows:
            self.shear.default_value = 0.0; self.shear.keyframe_insert('default_value', frame=max(f_start, f0 - 1))
            self.shear.default_value = st; self.shear.keyframe_insert('default_value', frame=f0 + 4)
            self.shear.keyframe_insert('default_value', frame=f1 - 4)
            self.shear.default_value = 0.0; self.shear.keyframe_insert('default_value', frame=f1)
        # keys parked at the same spot would overlap: every key after the first appears only when it is first used
        for j, k in enumerate(self.keys.values()):
            if j == 0 or not k['moves']: continue
            show = k['moves'][0][0]
            for ob in [k['rt']] + list(k['rt'].children_recursive):
                ob.hide_render = True; ob.keyframe_insert('hide_render', frame=f_start)
                ob.hide_render = False; ob.keyframe_insert('hide_render', frame=show)
                ob.hide_viewport = False
        for ob in [self.pivot] + self.kp + self.dp + self.sp + [k['rt'] for k in self.keys.values()]:
            for fc in fcurves(ob):
                for kp in fc.keyframe_points: kp.interpolation = 'LINEAR'
        return self.log


# =============================================================== ancient wooden pin lock
@P.prop
def wooden_lock(rt, door=True, pins=3, cut=True):
    """bolt runs along X at z=1.05; staple housing above it holds the falling pins; key enters the bolt from +X"""
    zb = 1.05
    if door:
        P.box(rt.name + '_door', (1.6, 0.08, 2.0), (0, 0.10, 1.0), M.get('wood', color='#5b4330', dark='#2a1d12', plank=0.12, rough=0.75, floor=False), rt, 0.01)
        for x in (-0.55, 0.0, 0.55):
            P.box(rt.name + '_plank', (0.012, 0.004, 1.96), (x + 0.27, 0.058, 1.0), mat('LOCK_gap', '#140c06', 0.8, 0.0), rt, 0)
    PX = (-0.06, 0.0, 0.06)[:pins]
    hous = P.box(rt.name + '_staple', (0.26, 0.12, 0.40), (0, 0.0, zb + 0.10), WOOD(), rt, 0.012)
    cs = [_cutter_box((0.9, 0.2, 0.145), (0, 0, zb), parent=rt)]                                  # bolt passage
    cs += [_cutter_cyl(0.017, 0.3, (x, 0, zb), seg=24, parent=rt) for x in PX]
    if cut: cs.append(_cutter_box((1, 0.5, 1), (0, -0.25, zb), parent=rt))
    _bake_bool(hous, cs)
    bolt_e = empty(rt.name + '.bolt', (0, 0, 0), rt, 0.05); bolt_e['ipoint'] = 'bolt'
    bolt = P.box(rt.name + '_bolt', (0.9, 0.09, 0.14), (0.12, 0.0, zb), M.get('wood', color='#9a6a3a', dark='#4a2c14', plank=0.4, rough=0.55, floor=False), bolt_e, 0.01)
    cs = [_cutter_cyl(0.017, 0.2, (x, 0, zb - 0.06), seg=24, parent=rt) for x in PX]
    cs.append(_cutter_box((0.72, 0.05, 0.10), (0.21, 0, zb - 0.01), parent=rt))                  # hollow for the key
    if cut: cs.append(_cutter_box((1.2, 0.5, 1), (0.12, -0.25, zb), parent=rt))
    _bake_bool(bolt, cs)
    for i, x in enumerate(PX):
        P.cyl(f'{rt.name}_pin{i + 1}', 0.0145, 0.13, (x, 0, zb), M.get('wood', color='#c79a62', dark='#6b4a2b', plank=0.2, rough=0.5, floor=False), rt, 20, bevel=0.003)
        P.ipoint(rt, f'pin{i + 1}', (x, -0.03, zb + 0.07))
    key_e = empty(rt.name + '.key', (0.95, 0, 0), rt, 0.05); key_e['ipoint'] = 'key'
    km = M.get('wood', color='#b07a44', dark='#5a3a1c', plank=0.25, rough=0.5, floor=False)
    P.box(rt.name + '_key_shaft', (0.72, 0.032, 0.026), (0.14, 0, zb - 0.045), km, key_e, 0.004)
    P.box(rt.name + '_key_handle', (0.05, 0.045, 0.18), (0.52, 0, zb - 0.11), km, key_e, 0.006)
    for x in PX:
        P.cyl(rt.name + '_key_peg', 0.009, 0.031, (x - 0.12, 0, zb - 0.033), km, key_e, 16, bevel=0.002)
    P.ipoint(rt, 'grip', (0, -0.05, zb)); P.ipoint(rt, 'hollow', (0.3, -0.05, zb))
    rt['zb'] = zb; rt['pins'] = pins


class WoodenLock:
    def __init__(self, rt):
        self.rt = rt; zb = rt['zb']
        self.bolt = bpy.data.objects[rt.name + '.bolt']; self.key = bpy.data.objects[rt.name + '.key']
        self.pins = [bpy.data.objects[f'{rt.name}_pin{i + 1}'] for i in range(rt['pins'])]
        self.zl = zb; self.zu = zb + 0.072          # pin bottom: locked (through the bolt's top layer) / lifted clear
        self.key.location.x = 0.95
        for p in self.pins: p.location.z = self.zu
        self.key.keyframe_insert('location', frame=1); self.bolt.keyframe_insert('location', frame=1)
        for p in self.pins: p.keyframe_insert('location', index=2, frame=1)

    def drop_pins(self, f, stagger=3):
        for i, p in enumerate(self.pins):
            g = f + i * stagger
            p.location.z = self.zu; p.keyframe_insert('location', index=2, frame=g)
            p.location.z = self.zl - 0.004; p.keyframe_insert('location', index=2, frame=g + 5)
            p.location.z = self.zl + 0.006; p.keyframe_insert('location', index=2, frame=g + 7)
            p.location.z = self.zl; p.keyframe_insert('location', index=2, frame=g + 9)

    def insert(self, f0, f1):
        self.key.location.x = 0.95; self.key.keyframe_insert('location', frame=f0)
        self.key.location.x = 0.12; self.key.keyframe_insert('location', frame=f1)

    def lift(self, f0, f1):
        self.key.location.z = 0; self.key.keyframe_insert('location', index=2, frame=f0)
        self.key.location.z = self.zu - self.zl; self.key.keyframe_insert('location', index=2, frame=f1)
        for p in self.pins:
            p.location.z = self.zl; p.keyframe_insert('location', index=2, frame=f0)
            p.location.z = self.zu; p.keyframe_insert('location', index=2, frame=f1)

    def slide(self, f0, f1, dx=0.26):
        for ob in (self.bolt, self.key):
            ob.keyframe_insert('location', index=0, frame=f0)
            ob.location.x += dx; ob.keyframe_insert('location', index=0, frame=f1)


# =============================================================== padlock
@P.prop
def padlock(rt, hasp=True):
    """real scale: ~6.5 cm brass body; key enters from the front (-Y)"""
    body = P.box(rt.name + '_body', (0.066, 0.026, 0.056), (0, 0, 0), BRASS(), rt, 0.008)
    P.box(rt.name + '_keyhole', (0.004, 0.003, 0.013), (0, -0.0132, -0.008), mat('LOCK_dark', '#111214', 0.6, 0.0), rt, 0.0008)
    P.cyl(rt.name + '_keyring', 0.0068, 0.002, (0, -0.0128, -0.005), STEEL(), rt, 32, (math.pi / 2, 0, 0), 0.0005)
    sh = empty(rt.name + '.shackle', (0, 0, 0.028), rt, 0.02); sh['ipoint'] = 'shackle'
    bpy.ops.mesh.primitive_torus_add(major_radius=0.02, minor_radius=0.0045, major_segments=48, minor_segments=14)
    t = bpy.context.active_object; t.name = rt.name + '_shackle_arc'; t.data.materials.append(STEEL())
    _bake_bool(t, [_cutter_box((0.1, 0.1, 0.1), (0, 0, -0.05))])
    t.parent = sh; t.location = (0, 0, 0.018); t.rotation_euler = (math.pi / 2, 0, 0)
    for sx in (-1, 1):
        P.cyl(rt.name + '_shackle_leg', 0.0045, 0.024, (sx * 0.02, 0, -0.006), STEEL(), sh, 20, bevel=0.0008)
    if hasp:
        P.box(rt.name + '_hasp', (0.03, 0.004, 0.09), (0.0, 0.012, 0.06), STEEL(), rt, 0.001)
        P.box(rt.name + '_staple', (0.012, 0.012, 0.03), (0.0, 0.004, 0.046), STEEL(), rt, 0.002)
    P.ipoint(rt, 'keyhole', (0, -0.014, -0.006)); P.ipoint(rt, 'grip', (0, -0.02, 0.0))


class Padlock:
    def __init__(self, rt, key_rt):
        self.rt = rt; self.key = key_rt; self.sh = bpy.data.objects[rt.name + '.shackle']
        key_rt.parent = rt; key_rt.matrix_parent_inverse.identity()
        # key blade along -Y toward the keyhole, real scale (display key x 0.12 ~ 5 cm)
        key_rt.scale = (0.12, 0.12, 0.12); key_rt.rotation_euler = (0, 0, math.pi / 2)
        key_rt.location = (0, -0.0135 - 0.07, -0.006); key_rt.keyframe_insert('location', frame=1)
        key_rt.keyframe_insert('rotation_euler', frame=1); self.sh.keyframe_insert('location', frame=1)

    def insert(self, f0, f1):
        k = self.key
        k.location = (0, -0.0135 - 0.07, -0.006); k.keyframe_insert('location', frame=f0)
        k.location = (0, -0.0135, -0.006); k.keyframe_insert('location', frame=f1)

    def turn(self, f0, f1):
        k = self.key; k.keyframe_insert('rotation_euler', frame=f0)
        k.rotation_euler.x = math.pi / 2; k.keyframe_insert('rotation_euler', frame=f1)
        self.sh.keyframe_insert('location', frame=f1)
        self.sh.location.z += 0.016; self.sh.keyframe_insert('location', frame=f1 + 4)


# =============================================================== stage for inserts
@P.prop
def stage(rt, color='#141820', floor='#1c2028', key=70.0, rim=45.0, key_color='#fff1dc', rim_color='#7fc8ff', size=3.0, z_floor=-0.3):
    """seamless dark cyclorama for mechanism close-ups; the subject sits around the root, floor at z_floor"""
    fm = M.get('paint', color=floor, rough=0.55)
    bpy.ops.mesh.primitive_plane_add(size=size * 2); f = bpy.context.active_object; f.name = rt.name + '_floor'
    f.data.materials.append(fm); f.parent = rt; f.location = (0, 0, z_floor)
    bpy.ops.mesh.primitive_plane_add(size=size * 2); b = bpy.context.active_object; b.name = rt.name + '_back'
    b.data.materials.append(M.get('paint', color=color, rough=0.7)); b.parent = rt; b.location = (0, size * 0.5, z_floor + size); b.rotation_euler = (math.pi / 2, 0, 0)
    def light(n, loc, power, color, sz):
        ld = bpy.data.lights.new(n, 'AREA'); ld.energy = power; ld.size = sz; ld.color = hex_lin(color)[:3]
        ob = bpy.data.objects.new(n, ld); bpy.context.scene.collection.objects.link(ob); ob.parent = rt; ob.location = loc
        d = Vector((0, 0, 0)) - Vector(loc); ob.rotation_euler = d.to_track_quat('-Z', 'Y').to_euler()
        return ob
    light(rt.name + '_key', (-0.7, -0.9, 0.8), key, key_color, 0.7)
    light(rt.name + '_rim', (0.8, 0.6, 0.6), rim, rim_color, 0.5)
    light(rt.name + '_fill', (0.9, -0.8, 0.1), key * 0.25, '#ffe2c4', 1.0)
    P.ipoint(rt, 'center', (0, 0, 0))


def controller(rt, key_rt=None):
    kind = rt.get('kind')
    if kind == 'pin_tumbler': return PinTumbler(rt)
    if kind == 'wooden_lock': return WoodenLock(rt)
    if kind == 'padlock': return Padlock(rt, key_rt)
    raise KeyError(f'prop {rt.name} ({kind}) has no mechanism controller')
