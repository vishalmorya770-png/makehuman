"""Educational VFX layer (3D, rendered by Blender) + helpers that hand screen positions to the 2D post layer.

    from studio import vfx
    vfx.xray(actor, f_on, f_off)                    # body turns into the glowing see-through figure (refs' x-ray look)
    org = vfx.organs(actor, f_ref)                  # ILLUSTRATIVE digestive tract: esophagus, stomach, intestine, vessels
    vfx.flow(org['esophagus'], f0, f1, count=24)    # glowing particles travelling along a path (water, blood, air, current)
    vfx.fill(org['stomach_water'], f0, f1)          # something fills up
    vfx.ring(point, f0, f1)                         # pulsing highlight ring
    vfx.arrow('A1', start, end, f0, f1)             # 3D arrow that grows
    vfx.cutaway(obj, f0, f1)                        # object becomes see-through (cut-away view)
    vfx.exploded(parts, f0, f1, dist)               # parts fly apart along their offset from the centre
    vfx.screen_xy(cam, point, f)                    # (x, y) 0..1 of a world point, for 2D labels/arrows in post

ACCURACY: everything here is marked in the scene as illustrative (scene['vcv_vfx_illustrative']). The organ shapes
are simplified diagrams placed at anatomically plausible positions, not medical models; scripts must say
"aasaan bhaasha mein" / show the ILLUSTRATIVE tag when the shape matters.
Not provided (needs baking time this laptop cannot afford per shot): fluid/smoke/fire simulation. Stylised
particle smoke (vfx.puff) is provided instead and is labelled as such.
"""
import math, random
import bpy
from mathutils import Vector, Matrix
from .core import hex_lin, k_vis, empty, fcurves

D2R = math.pi / 180


def _mark():
    bpy.context.scene['vcv_vfx_illustrative'] = True


# ----------------------------------------------------------------------------------- materials
def glow_mat(name, color='#2ee6ff', strength=1.2, alpha_center=0.1, facing_blend=0.45):
    """fresnel glass-glow: see-through in the middle, glowing at the silhouette"""
    m = bpy.data.materials.get(name)
    if m: return m
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear()
    out = nt.nodes.new('ShaderNodeOutputMaterial'); mix = nt.nodes.new('ShaderNodeMixShader')
    lw = nt.nodes.new('ShaderNodeLayerWeight'); lw.inputs['Blend'].default_value = facing_blend
    tr = nt.nodes.new('ShaderNodeBsdfTransparent')
    gl = nt.nodes.new('ShaderNodeBsdfPrincipled'); gl.inputs['Base Color'].default_value = hex_lin(color)
    gl.inputs['Roughness'].default_value = 0.15
    gl.inputs['Emission Color'].default_value = hex_lin(color); gl.inputs['Emission Strength'].default_value = strength
    core = nt.nodes.new('ShaderNodeMixShader'); core.inputs['Fac'].default_value = alpha_center
    nt.links.new(tr.outputs[0], core.inputs[1]); nt.links.new(gl.outputs[0], core.inputs[2])
    nt.links.new(lw.outputs['Facing'], mix.inputs['Fac'])
    nt.links.new(core.outputs[0], mix.inputs[1]); nt.links.new(gl.outputs[0], mix.inputs[2])
    nt.links.new(mix.outputs[0], out.inputs['Surface'])
    try: m.surface_render_method = 'BLENDED'
    except Exception: pass
    return m


def emit_mat(name, color='#3fd0ff', strength=6.0):
    m = bpy.data.materials.get(name)
    if m: return m
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear()
    o = nt.nodes.new('ShaderNodeOutputMaterial'); e = nt.nodes.new('ShaderNodeEmission')
    e.inputs['Color'].default_value = hex_lin(color); e.inputs['Strength'].default_value = strength
    nt.links.new(e.outputs[0], o.inputs['Surface'])
    return m


def organ_mat(name, color='#ff6b6b', strength=0.6, opacity=0.55):
    """semi-solid organ: coloured, softly glowing, partly transparent so flow inside stays visible"""
    m = bpy.data.materials.get(name)
    if m: return m
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear()
    out = nt.nodes.new('ShaderNodeOutputMaterial'); p = nt.nodes.new('ShaderNodeBsdfPrincipled')
    p.inputs['Base Color'].default_value = hex_lin(color); p.inputs['Roughness'].default_value = 0.35
    p.inputs['Coat Weight'].default_value = 0.6
    p.inputs['Emission Color'].default_value = hex_lin(color); p.inputs['Emission Strength'].default_value = strength
    p.inputs['Alpha'].default_value = opacity
    nt.links.new(p.outputs[0], out.inputs['Surface'])
    try: m.surface_render_method = 'BLENDED'
    except Exception: pass
    return m


# ----------------------------------------------------------------------------------- x-ray body
def xray(actor, f_on, f_off=None, color='#2ee6ff', keep=('Eyes',)):
    """switch the character to the glowing see-through body between f_on and f_off (hard cut, as in the refs).
    The real meshes are hidden, the clothes-free 'BodyXray' mesh is shown with the glow material."""
    _mark()
    O = getattr(actor, 'R', actor).objs
    bx = O.get('BodyXray')
    if bx is None:
        raise RuntimeError('MISSING ASSET: this character file has no BodyXray mesh (rebuild it with build_character.py)')
    gm = glow_mat('XRAY_' + color, color)
    bx.data.materials.clear(); bx.data.materials.append(gm)
    for k, o in O.items():
        if o.type not in ('MESH', 'CURVES') or k == 'BodyXray': continue
        if any(s in k for s in keep): continue
        k_vis(o, 1, True); k_vis(o, f_on, False)
        if f_off: k_vis(o, f_off, True)
    k_vis(bx, 1, False); k_vis(bx, f_on, True)
    if f_off: k_vis(bx, f_off, False)
    return bx


def cutaway(obj, f0, f1=None, color='#9fe8ff'):
    """make an object see-through (cut-away/transparency view) from f0 (to f1)"""
    _mark()
    ghost = obj.copy(); ghost.data = obj.data.copy(); bpy.context.scene.collection.objects.link(ghost)
    ghost.data.materials.clear(); ghost.data.materials.append(glow_mat('CUT_' + color, color, 0.8))
    ghost.parent = obj.parent; ghost.matrix_world = obj.matrix_world.copy()
    k_vis(ghost, 1, False); k_vis(ghost, f0, True); k_vis(obj, 1, True); k_vis(obj, f0, False)
    if f1: k_vis(ghost, f1, False); k_vis(obj, f1, True)
    return ghost


def exploded(parts, f0, f1, dist=0.25, center=None):
    """exploded view: each part moves away from the centre along its own offset, holds, comes back (if f1)"""
    _mark()
    c = Vector(center) if center else sum((p.location for p in parts), Vector()) / len(parts)
    for p in parts:
        base = p.location.copy(); d = (base - c); d = d.normalized() if d.length > 1e-4 else Vector((0, 0, 1))
        p.keyframe_insert('location', frame=f0)
        p.location = base + d * dist; p.keyframe_insert('location', frame=f0 + 18)
        if f1:
            p.keyframe_insert('location', frame=f1 - 18); p.location = base; p.keyframe_insert('location', frame=f1)


# ----------------------------------------------------------------------------------- geometry helpers
def body_frame(actor, f):
    """matrix: actor-local (x = character's LEFT, y = FORWARD, z = UP, origin = hip pivot) -> world, at frame f"""
    pos, fa = actor.root_at(f)
    return Matrix.Translation(pos) @ Matrix.Rotation(fa * D2R, 4, 'Z') @ Matrix(((1, 0, 0, 0), (0, -1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1)))


def path(name, pts, radius=0.006, mat=None, parent=None, resolution=12, smooth=True):
    cu = bpy.data.curves.new(name, 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = radius; cu.bevel_resolution = 4
    cu.resolution_u = resolution; cu.use_fill_caps = True
    sp = cu.splines.new('NURBS' if smooth else 'POLY'); sp.points.add(len(pts) - 1)
    for p, q in zip(sp.points, pts): p.co = (q[0], q[1], q[2], 1)
    if smooth: sp.use_endpoint_u = True; sp.order_u = min(4, len(pts))
    ob = bpy.data.objects.new(name, cu); bpy.context.scene.collection.objects.link(ob)
    if mat: cu.materials.append(mat)
    if parent: ob.parent = parent; ob.matrix_parent_inverse = parent.matrix_world.inverted()
    return ob


def blob(name, loc, size, mat=None, parent=None, seed=0, bend=0.0):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=32, ring_count=16, radius=1, location=loc)
    ob = bpy.context.active_object; ob.name = name; ob.scale = size
    rnd = random.Random(seed)
    for v in ob.data.vertices:          # gentle organic bend (stomach "J" shape)
        v.co.x += bend * (v.co.z ** 2) * 0.5; v.co *= 1 + 0.04 * rnd.uniform(-1, 1)
    for p in ob.data.polygons: p.use_smooth = True
    if mat: ob.data.materials.append(mat)
    if parent: ob.parent = parent; ob.matrix_parent_inverse = parent.matrix_world.inverted()
    return ob


def organs(actor, f_ref, show=(1, 10 ** 6), color_tract='#ff8a7a', color_vessel='#ff4d5e', water='#5fd4ff'):
    """ILLUSTRATIVE digestive tract + main vessels inside the character, following the hips.
    Returns {'esophagus', 'stomach', 'stomach_water', 'intestine', 'vessels': [...], 'all': [...]}"""
    _mark()
    bpy.context.scene.frame_set(f_ref)
    M = body_frame(actor, f_ref)
    W = lambda x, y, z: M @ Vector((x, y, z))
    mouth = actor.mouth_point(f_ref, -0.01, 0.0)
    hipz = getattr(actor.R, 'hip_height', 0.95)
    s = hipz / 0.95                                      # scale with body size (child vs adult)
    piv = actor.R.root
    tm = organ_mat('VFX_tract', color_tract, 1.6, 0.8)
    vm = organ_mat('VFX_vessel', color_vessel, 2.5, 0.85)
    wm = organ_mat('VFX_water', water, 4.0, 0.9)
    inv = lambda p: p                                    # points are world; parent keeps them with the hips
    eso = path('VFX_esophagus', [mouth + (M.to_3x3() @ Vector((0, -0.045, -0.02))), W(0, -0.01, 0.60 * s), W(0, -0.015, 0.48 * s),
                                 W(0.0, -0.01, 0.40 * s), W(0.03 * s, 0.0, 0.33 * s), W(0.05 * s, 0.01, 0.31 * s)], 0.009 * s, tm, piv)
    sto = blob('VFX_stomach', W(0.07 * s, 0.02 * s, 0.27 * s), (0.075 * s, 0.05 * s, 0.07 * s), tm, piv, 1, bend=0.6)
    sto.rotation_euler = (0, 0.5, math.radians(actor.root_at(f_ref)[1]))
    stw = blob('VFX_stomach_water', W(0.07 * s, 0.02 * s, 0.245 * s), (0.055 * s, 0.035 * s, 0.035 * s), wm, piv, 2)
    stw.scale = (0.055 * s, 0.035 * s, 0.001)
    # small intestine: a compact coil in the lower abdomen
    coil = []
    for i in range(46):
        a = i * 0.62; r = 0.065 * s * (0.55 + 0.45 * math.sin(i * 0.37))
        coil.append(W(r * math.cos(a), 0.03 * s + 0.015 * s * math.sin(a * 1.3), (0.17 - 0.0032 * i) * s))
    inte = path('VFX_intestine', [W(0.06 * s, 0.03 * s, 0.22 * s)] + coil, 0.010 * s, tm, piv, 6)
    # vessels: abdomen -> heart -> up/out (water reaches the blood and spreads)
    heart = W(0.03 * s, 0.03 * s, 0.47 * s)
    vs = [path('VFX_vessel_main', [W(0.0, 0.02 * s, 0.08 * s), W(-0.01, 0.0, 0.25 * s), W(0.0, 0.01, 0.38 * s), heart], 0.006 * s, vm, piv),
          path('VFX_vessel_head', [heart, W(0.02 * s, 0.0, 0.58 * s), W(0.03 * s, 0.0, 0.70 * s), W(0.02 * s, 0.01, 0.80 * s)], 0.005 * s, vm, piv),
          path('VFX_vessel_armL', [heart, W(0.10 * s, 0.0, 0.52 * s), W(0.19 * s, 0.0, 0.50 * s), W(0.24 * s, 0.0, 0.35 * s)], 0.004 * s, vm, piv),
          path('VFX_vessel_armR', [heart, W(-0.08 * s, 0.0, 0.52 * s), W(-0.19 * s, 0.0, 0.50 * s), W(-0.24 * s, 0.0, 0.35 * s)], 0.004 * s, vm, piv),
          path('VFX_vessel_legs', [W(0.0, 0.02 * s, 0.08 * s), W(0.09 * s, 0.0, -0.05 * s), W(0.10 * s, 0.0, -0.40 * s)], 0.005 * s, vm, piv)]
    hb = blob('VFX_heart', heart, (0.04 * s, 0.035 * s, 0.045 * s), vm, piv, 3)
    allo = [eso, sto, stw, inte, hb] + vs
    for o in allo:
        k_vis(o, 1, False); k_vis(o, show[0], True)
        if show[1] < 10 ** 6: k_vis(o, show[1], False)
    return {'esophagus': eso, 'stomach': sto, 'stomach_water': stw, 'intestine': inte, 'heart': hb, 'vessels': vs, 'all': allo}


# ----------------------------------------------------------------------------------- motion effects
def flow(curve, f0, f1, count=20, color='#7fe3ff', size=0.007, travel=None, strength=8.0, stagger=0.6, name=None, seed=0):
    """glowing particles travelling along a curve: start staggered between f0 and f0+stagger*(f1-f0), each takes
    `travel` frames (default the rest), then disappear at the end. Returns the particle objects."""
    _mark()
    name = name or curve.name + '_flow'
    m = emit_mat('FLOW_' + color, color, strength)
    rnd = random.Random(seed)
    span = f1 - f0; travel = travel or max(8, int(span * (1 - stagger)))
    parts = []
    mesh = bpy.data.meshes.get('FLOWDOT_' + str(size))
    if mesh is None:
        bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2, radius=size); t = bpy.context.active_object
        mesh = t.data; mesh.name = 'FLOWDOT_' + str(size); mesh.materials.append(m)
        for p in mesh.polygons: p.use_smooth = True
        bpy.data.objects.remove(t)
    for i in range(count):
        ob = bpy.data.objects.new(f'{name}_{i:02d}', mesh); bpy.context.scene.collection.objects.link(ob)
        ob.active_material = m
        c = ob.constraints.new('FOLLOW_PATH'); c.target = curve; c.use_fixed_location = True; c.use_curve_follow = False
        s0 = f0 + int(stagger * span * i / max(1, count - 1)) + rnd.randint(-1, 1); s1 = min(f1, s0 + travel)
        c.offset_factor = 0.0; c.keyframe_insert('offset_factor', frame=s0)
        c.offset_factor = 1.0; c.keyframe_insert('offset_factor', frame=s1)
        # jitter sideways so the stream reads as many droplets, not a line
        ob.location = (rnd.gauss(0, size * 0.6), rnd.gauss(0, size * 0.6), rnd.gauss(0, size * 0.6))
        k_vis(ob, 1, False); k_vis(ob, s0, True); k_vis(ob, s1 + 1, False)
        parts.append(ob)
    for p in parts:
        ad = p.animation_data
        if ad and ad.action:
            for fc in fcurves(p):
                if 'offset_factor' in fc.data_path:
                    for kp in fc.keyframe_points: kp.interpolation = 'SINE'; kp.easing = 'EASE_IN_OUT'
    return parts


def fill(obj, f0, f1, to, axis=2):
    """grow an object's scale on one axis from its current value to `to` (a container filling up / a bar growing)"""
    obj.keyframe_insert('scale', frame=f0)
    sc = list(obj.scale); sc[axis] = to; obj.scale = sc; obj.keyframe_insert('scale', frame=f1)


def ring(point, f0, f1, color='#ffd23f', r=0.08, normal=None, name='VFX_ring', pulses=2):
    """pulsing highlight ring around a point (attention marker)"""
    _mark()
    bpy.ops.mesh.primitive_torus_add(major_radius=r, minor_radius=r * 0.06, location=point)
    t = bpy.context.active_object; t.name = name; t.data.materials.append(emit_mat('RING_' + color, color, 10))
    if normal is not None:
        t.rotation_euler = Vector(normal).to_track_quat('Z', 'Y').to_euler()
    k_vis(t, 1, False); k_vis(t, f0, True); k_vis(t, f1, False)
    per = max(6, (f1 - f0) // pulses)
    for i in range(pulses):
        a = f0 + i * per
        t.scale = (0.6, 0.6, 0.6); t.keyframe_insert('scale', frame=a)
        t.scale = (1.15, 1.15, 1.15); t.keyframe_insert('scale', frame=a + per * 0.6)
        t.scale = (1.0, 1.0, 1.0); t.keyframe_insert('scale', frame=a + per)
    return t


def arrow(name, start, end, f0, f1=None, color='#ffd23f', width=0.012):
    """3D arrow that grows from start to end over 10 frames"""
    _mark()
    s, e = Vector(start), Vector(end); d = e - s; L = d.length
    m = emit_mat('ARROW_' + color, color, 6)
    rt = empty(name, s); rt.rotation_euler = d.to_track_quat('Z', 'Y').to_euler()
    bpy.ops.mesh.primitive_cylinder_add(radius=width, depth=L * 0.8, location=(0, 0, L * 0.4)); sh = bpy.context.active_object
    bpy.ops.mesh.primitive_cone_add(radius1=width * 2.8, depth=L * 0.2, location=(0, 0, L * 0.9)); hd = bpy.context.active_object
    for o in (sh, hd):
        o.parent = rt; o.data.materials.append(m)
    rt.scale = (1, 1, 0.01); rt.keyframe_insert('scale', frame=f0)
    rt.scale = (1, 1, 1); rt.keyframe_insert('scale', frame=f0 + 10)
    for o in (sh, hd):
        k_vis(o, 1, False); k_vis(o, f0, True)
        if f1: k_vis(o, f1, False)
    return rt


def puff(loc, f0, count=14, color='#d9d9d9', size=0.05, rise=0.4, name='VFX_puff', seed=0):
    """STYLISED smoke/steam puff (no simulation): soft spheres that rise, grow and fade"""
    _mark()
    rnd = random.Random(seed); m = glow_mat('PUFF_' + color, color, 0.2, 0.35, 0.6); out = []
    for i in range(count):
        bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2, radius=size, location=loc); o = bpy.context.active_object
        o.name = f'{name}_{i}'; o.data.materials.append(m)
        a = f0 + rnd.randint(0, 12); o.scale = (0.3,) * 3
        o.keyframe_insert('location', frame=a); o.keyframe_insert('scale', frame=a)
        o.location = Vector(loc) + Vector((rnd.gauss(0, 0.06), rnd.gauss(0, 0.06), rise * rnd.uniform(0.6, 1.2)))
        o.scale = (rnd.uniform(1.2, 2.0),) * 3
        o.keyframe_insert('location', frame=a + 30); o.keyframe_insert('scale', frame=a + 30)
        k_vis(o, 1, False); k_vis(o, a, True); k_vis(o, a + 30, False); out.append(o)
    return out


# ----------------------------------------------------------------------------------- 2D hand-off
def screen_xy(cam, point, f):
    """normalised (x, y) of a world point in the camera image at frame f; y = 0 top (for post overlays)"""
    from bpy_extras.object_utils import world_to_camera_view
    s = bpy.context.scene; cur = s.frame_current; s.frame_set(f)
    p = Vector(point() if callable(point) else point)
    v = world_to_camera_view(s, cam, p); s.frame_set(cur)
    return round(v.x, 4), round(1 - v.y, 4)
