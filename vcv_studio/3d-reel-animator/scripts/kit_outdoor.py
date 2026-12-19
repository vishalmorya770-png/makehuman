"""Outdoor / true-story kit (adds to kit.py): sky + sun, displaced rock cliffs, valley with trees, ropes,
HUD graphics inside the 3D scene (dashed measuring lines, labels, rings), hologram cutaway set, camera shake,
lip sync from lipsync.json. The character is kit.aman() (the skill has only one).
Use:  from kit import *; from kit_outdoor import *"""
import bpy, math, random
from mathutils import Vector
from kit import (hex_lin, mat, put, sphere, empty, capsule, rbox, key, k_loc, k_rot, k_scale, k_show, sec,
                 aman, camera, aim, _fcurves)


# ---------- sky ----------
def sky(sun_elev=14, sun_azim=200, strength=0.35, sun_power=3.6, sun_color=(1.0, 0.82, 0.62)):
    """Physical sky (or a gradient fallback) + a sun lamp for crisp shadows. azimuth: degrees around Z,
    0 = light travels toward +Y (comes from the camera side when cameras sit at -Y)."""
    w = bpy.data.worlds.new('Sky'); bpy.context.scene.world = w; w.use_nodes = True
    nt = w.node_tree; bg = nt.nodes['Background']; bg.inputs[1].default_value = strength
    try:
        s = nt.nodes.new('ShaderNodeTexSky'); s.sky_type = 'MULTIPLE_SCATTERING'
        for k, v in (('sun_disc', False), ('sun_elevation', math.radians(sun_elev)), ('sun_rotation', math.radians(sun_azim + 180))):
            try: setattr(s, k, v)
            except Exception:
                if k in s.inputs: s.inputs[k].default_value = v
        nt.links.new(s.outputs[0], bg.inputs[0])
    except Exception:
        g = nt.nodes.new('ShaderNodeTexGradient'); bg.inputs[0].default_value = hex_lin('#9cc8ec')
    d = bpy.data.lights.new('Sun', 'SUN'); d.energy = sun_power; d.angle = math.radians(1.5); d.color = sun_color
    o = bpy.data.objects.new('Sun', d); bpy.context.scene.collection.objects.link(o)
    a, e = math.radians(sun_azim), math.radians(sun_elev)
    dirv = Vector((math.sin(a) * math.cos(e), math.cos(a) * math.cos(e), -math.sin(e)))   # direction light travels
    o.rotation_euler = dirv.to_track_quat('-Z', 'Y').to_euler()
    return o


# ---------- materials ----------
def rock_mat(name='rock', c1='#8a6a4c', c2='#c9a57a', c3='#5d4632', scale=0.35, bump=0.6):
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; b = nt.nodes['Principled BSDF']
    b.inputs['Roughness'].default_value = 0.92
    n = nt.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = scale; n.inputs['Detail'].default_value = 8
    n2 = nt.nodes.new('ShaderNodeTexNoise'); n2.inputs['Scale'].default_value = scale * 14; n2.inputs['Detail'].default_value = 4
    r = nt.nodes.new('ShaderNodeValToRGB'); el = r.color_ramp.elements
    el[0].position, el[0].color = 0.35, hex_lin(c3); el[1].position, el[1].color = 0.7, hex_lin(c2)
    e = el.new(0.52); e.color = hex_lin(c1)
    mx = nt.nodes.new('ShaderNodeMath'); mx.operation = 'ADD'
    nt.links.new(n.outputs['Fac'], mx.inputs[0]); mx.inputs[1].default_value = 0
    mul = nt.nodes.new('ShaderNodeMath'); mul.operation = 'MULTIPLY_ADD'
    nt.links.new(n.outputs['Fac'], mul.inputs[0]); mul.inputs[1].default_value = 0.8
    nt.links.new(n2.outputs['Fac'], mul.inputs[2])
    sub = nt.nodes.new('ShaderNodeMath'); sub.operation = 'SUBTRACT'; nt.links.new(mul.outputs[0], sub.inputs[0]); sub.inputs[1].default_value = 0.35
    nt.links.new(sub.outputs[0], r.inputs['Fac']); nt.links.new(r.outputs['Color'], b.inputs['Base Color'])
    bp = nt.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = bump
    nt.links.new(n2.outputs['Fac'], bp.inputs['Height']); nt.links.new(bp.outputs['Normal'], b.inputs['Normal'])
    return m


def ground_mat(name='ground', c1='#5f7d34', c2='#9a8a4e', c3='#3f5a26', scale=0.02):
    return rock_mat(name, c1, c2, c3, scale=scale, bump=0.2)


def emit_mat(name, color, strength=6.0):
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree
    for n in list(nt.nodes):
        if n.type != 'OUTPUT_MATERIAL': nt.nodes.remove(n)
    e = nt.nodes.new('ShaderNodeEmission'); e.inputs[0].default_value = hex_lin(color); e.inputs[1].default_value = strength
    nt.links.new(e.outputs[0], nt.nodes['Material Output'].inputs['Surface'])
    return m


def matte_black(name='void'):
    m = bpy.data.materials.new(name); m.use_nodes = True
    b = m.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value = (0.004, 0.006, 0.012, 1); b.inputs['Roughness'].default_value = 1
    return m


# ---------- terrain ----------
def _clouds(name, size, depth=4):
    t = bpy.data.textures.new(name, 'CLOUDS'); t.noise_scale = size; t.noise_depth = depth; return t


def displace(ob, size, strength, mid=0.5, seed_off=(0, 0, 0)):
    m = ob.modifiers.new('disp%d' % len(ob.modifiers), 'DISPLACE'); m.texture = _clouds(ob.name + str(len(ob.modifiers)), size)
    m.strength = strength; m.mid_level = mid; m.texture_coords = 'GLOBAL' if seed_off == (0, 0, 0) else 'LOCAL'
    return m


def cliff_face(name='Cliff', width=90, top=104, sub=(150, 170), material=None, rough=(12, 7.0, 3.0, 1.4)):
    """vertical rock face in the XZ plane at y=0 facing -Y (cameras live at -Y), base z=0, top at `top`.
    Transforms are applied so displacement and wireframe sizes are in metres."""
    bpy.ops.mesh.primitive_grid_add(x_subdivisions=sub[0], y_subdivisions=sub[1], size=1)
    o = bpy.context.object; o.name = name; o.scale = (width, top, 1); o.rotation_euler = (math.radians(90), 0, 0)
    o.location = (0, 0, top / 2); bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)
    put(o, material=material)
    for size, st in ((rough[0], rough[1]), (rough[2], rough[3])):
        m = o.modifiers.new('disp%d' % len(o.modifiers), 'DISPLACE'); m.texture = _clouds(name + str(len(o.modifiers)), size)
        m.strength = st; m.mid_level = 0.5; m.texture_coords = 'LOCAL'; m.direction = 'Y'
    return o


def plane(name, size, loc, material=None, rot=(0, 0, 0), sub=0):
    bpy.ops.mesh.primitive_plane_add(size=1, location=loc, rotation=rot); o = bpy.context.object; o.name = name
    o.scale = (size[0], size[1], 1); put(o, material=material, smooth=False)
    if sub:
        bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.subdivide(number_cuts=sub); bpy.ops.object.mode_set(mode='OBJECT')
    return o


def rock(name, size, loc, material, parent=None, rough=0.18):
    o = rbox(name, size, loc, material, bevel=min(size) * 0.3, parent=parent)
    s = o.modifiers.new('sub', 'SUBSURF'); s.levels = s.render_levels = 3
    d = o.modifiers.new('d', 'DISPLACE'); d.texture = _clouds(name + 'n', 0.5); d.strength = rough; d.texture_coords = 'GLOBAL'
    return o


def forest(n=260, xr=(-320, 320), yr=(-700, -25), seed=4, scale=(5, 11)):
    rnd = random.Random(seed)
    leaf = [mat('leaf%d' % i, c, rough=0.85) for i, c in enumerate(('#2f5a2a', '#3d6b2f', '#4a7a35', '#2a4d2b'))]
    bark = mat('bark', '#4a3524', rough=0.9)
    bpy.ops.mesh.primitive_cone_add(radius1=1, radius2=0, depth=1, vertices=10); cone = bpy.context.object.data; bpy.data.objects.remove(bpy.context.object)
    bpy.ops.mesh.primitive_cylinder_add(radius=0.12, depth=1, vertices=8); cyl = bpy.context.object.data; bpy.data.objects.remove(bpy.context.object)
    root = empty('Forest')
    for i in range(n):
        x, y = rnd.uniform(*xr), rnd.uniform(*yr); h = rnd.uniform(*scale)
        if abs(x) < 50 and y > -60: continue
        for j, (zz, r) in enumerate(((0.45, 0.32), (0.75, 0.24))):
            o = bpy.data.objects.new('tree', cone); bpy.context.scene.collection.objects.link(o); o.parent = root
            o.location = (x, y, h * zz); o.scale = (h * r, h * r, h * 0.55)
            if not o.data.materials: o.data.materials.append(leaf[0])
            o.material_slots[0].link = 'OBJECT'; o.material_slots[0].material = leaf[rnd.randrange(4)]
        t = bpy.data.objects.new('trunk', cyl); bpy.context.scene.collection.objects.link(t); t.parent = root
        t.location = (x, y, h * 0.15); t.scale = (h * 0.5, h * 0.5, h * 0.3)
        if not t.data.materials: t.data.materials.append(bark)
    return root


def hills(y=-1100, n=7, seed=2, color='#6f8fa8'):
    rnd = random.Random(seed); m = mat('hillhaze', color, rough=1)
    for i in range(n):
        x = -900 + i * 300 + rnd.uniform(-80, 80)
        sphere('hill', (x, y + rnd.uniform(-150, 150), -60), 1, m, scale=(rnd.uniform(260, 420), 200, rnd.uniform(140, 260)), seg=32)


def big_tree(loc, material_leaf=None, material_bark=None, h=5.5):
    ml = material_leaf or mat('bigleaf', '#3e6b2e', rough=0.8); mb = material_bark or mat('bigbark', '#4d3624', rough=0.9)
    r = empty('BigTree', loc)
    bpy.ops.mesh.primitive_cylinder_add(radius=0.22, depth=h * 0.7, location=(0, 0, h * 0.35)); tr = bpy.context.object; put(tr, r, mb)
    rnd = random.Random(9)
    for i in range(7):
        sphere('canopy', (rnd.uniform(-1.3, 1.3), rnd.uniform(-1.0, 1.0), h * 0.75 + rnd.uniform(-0.4, 0.9)), rnd.uniform(1.1, 1.6), ml, r, seg=20)
    return r


# ---------- rope ----------
def rope(name, pts, radius=0.025, color='#d9c79b', material=None):
    cu = bpy.data.curves.new(name, 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = radius; cu.bevel_resolution = 3
    sp = cu.splines.new('POLY'); sp.points.add(len(pts) - 1)
    for p, c in zip(sp.points, pts): p.co = (c[0], c[1], c[2], 1)
    o = bpy.data.objects.new(name, cu); bpy.context.scene.collection.objects.link(o)
    cu.materials.append(material or mat(name + 'm', color, rough=0.8))
    return o


def k_rope_point(r, i, frame, co):
    p = r.data.splines[0].points[i]; p.co = (co[0], co[1], co[2], 1); p.keyframe_insert('co', frame=frame)


def draw_on(curve_obj, f0, f1):
    """animate a curve being drawn from its start to its end"""
    cu = curve_obj.data; cu.bevel_factor_mapping_end = 'SPLINE'
    cu.bevel_factor_end = 0.0; cu.keyframe_insert('bevel_factor_end', frame=f0)
    cu.bevel_factor_end = 1.0; cu.keyframe_insert('bevel_factor_end', frame=f1)


# ---------- HUD inside the 3D scene ----------
def face_cam(ob, cam):
    c = ob.constraints.new('TRACK_TO'); c.target = cam; c.track_axis = 'TRACK_Z'; c.up_axis = 'UP_Y'; return c


def label(name, text, loc, size, cam, color='#ffffff', strength=4.0, font=None):
    cu = bpy.data.curves.new(name, 'FONT'); cu.body = text; cu.align_x = 'CENTER'; cu.align_y = 'CENTER'; cu.size = size
    if font: cu.font = bpy.data.fonts.load(font, check_existing=True)
    o = bpy.data.objects.new(name, cu); bpy.context.scene.collection.objects.link(o); o.location = loc
    cu.materials.append(emit_mat(name + 'm', color, strength)); face_cam(o, cam)
    return o


def dashed_line(name, p0, p1, dash=1.5, gap=1.0, radius=0.08, color='#ffffff', strength=4.0, ticks=True):
    """measuring line: dashes from p0 to p1 plus end ticks; returns a parent empty (key its visibility with k_show)"""
    p0, p1 = Vector(p0), Vector(p1); L = (p1 - p0).length; d = (p1 - p0).normalized(); m = emit_mat(name + 'm', color, strength)
    root = empty(name, tuple(p0)); q = Vector((0, 0, 1)).rotation_difference(d)
    t = 0.0
    while t < L:
        l = min(dash, L - t)
        bpy.ops.mesh.primitive_cylinder_add(radius=radius, depth=l, vertices=8); c = bpy.context.object
        c.location = d * (t + l / 2); c.rotation_mode = 'QUATERNION'; c.rotation_quaternion = q; put(c, root, m, smooth=False)
        t += dash + gap
    if ticks:
        side = d.cross(Vector((0, -1, 0))).normalized() if abs(d.y) < 0.9 else Vector((1, 0, 0))
        for at in (0, L):
            bpy.ops.mesh.primitive_cylinder_add(radius=radius, depth=dash * 1.2, vertices=8); c = bpy.context.object
            c.location = d * at; c.rotation_mode = 'QUATERNION'; c.rotation_quaternion = Vector((0, 0, 1)).rotation_difference(side)
            put(c, root, m, smooth=False)
    return root


def ring(name, loc, r, cam, color='#ffffff', strength=5.0, thick=0.06):
    bpy.ops.mesh.primitive_torus_add(major_radius=r, minor_radius=thick, major_segments=64, minor_segments=8, location=loc)
    o = bpy.context.object; o.name = name; put(o, material=emit_mat(name + 'm', color, strength)); face_cam(o, cam)
    return o


def pulse(ob, f0, f1, period=12, lo=0.85, hi=1.15):
    f = f0
    while f <= f1:
        k_scale(ob, f, (lo, lo, lo)); k_scale(ob, f + period // 2, (hi, hi, hi)); f += period


def pop_in(ob, f, dur=5, size=1.0):
    k_scale(ob, f - 1, (0.001, 0.001, 0.001)); k_scale(ob, f + dur, (size * 1.12,) * 3); k_scale(ob, f + dur + 3, (size,) * 3)


def visible_between(ob, f0, f1, total_start=1):
    k_show(ob, total_start, False); k_show(ob, f0, True); k_show(ob, f1, False)


# ---------- camera tools ----------
def shake(cam, f0, f1, strength=0.08, scale=2.5):
    """hand-held / impact shake on a camera between two frames (needs at least one location key on the camera)"""
    ad = cam.animation_data
    if not (ad and ad.action): key(cam, 'location', f0, cam.location)
    for fc in _fcurves(cam.animation_data.action):
        if fc.data_path != 'location': continue
        n = fc.modifiers.new('NOISE'); n.strength = strength; n.scale = scale; n.phase = fc.array_index * 7.3 + f0
        n.use_restricted_range = True; n.frame_start = f0; n.frame_end = f1; n.blend_in = 3; n.blend_out = 8


# ---------- lip sync ----------
def lipsync(R, LS, line_index, gain=1.0):
    """mouth follows the voice: shows the open mouth while the line plays and scales it with loudness"""
    import aman_real
    L = LS[str(line_index)]; f0 = L['start_frame']; vals = L['open']
    for i in range(0, len(vals), 2):
        aman_real.mouth_amount(R, f0 + i, min(1.0, vals[i] * gain))
    aman_real.mouth_amount(R, f0 + len(vals) + 1, 0.0)


# ---------- hologram cutaway ----------
def holo_figure(name, loc, material, scale=1.0):
    r = empty(name, loc)
    sphere('h', (0, 0, 1.25), 0.17, material, r); capsule('b', 0.5, 0.16, material, r, loc=(0, 0, 1.02))
    for s in (-1, 1):
        o = capsule('a', 0.45, 0.06, material, r, loc=(s * 0.22, 0, 0.98)); o.rotation_euler = (0, s * 0.35, 0)
        capsule('l', 0.52, 0.07, material, r, loc=(s * 0.09, 0, 0.5))
    r.scale = (scale,) * 3
    return r
