"""FAST MODE reel v2 (reference-trained pacing): "Kaagaz ka jahaaz zameen mein kyon ghusta hai?" (original explainer).
ONE rig (Aman), ONE environment (school ground), ONE flat material set + a glowing "x-ray" explainer model,
ONE camera that cuts on every caption chunk (~1 s shots, like the reference reels), EEVEE 1080x1920 30 fps.
Subtitles, pills/counters and the Subscribe end card are image planes on the camera; audio is a packed sound strip,
so rendering reel.blend gives the finished MP4:  blender -b reel.blend -a
Build:  blender -b -P build_why.py  (needs timing.json, captions/ (+overlays.json), audio_mix.wav next to it)"""
import bpy, sys, os, json, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.environ.get('KIT_DIR', HERE))
import kit
kit.FPS = 30
from kit import *
from mathutils import Vector, Matrix, Euler

T = json.load(open(os.path.join(HERE, 'timing.json'), encoding='utf-8')); L = T['lines']
CAPS = json.load(open(os.path.join(HERE, 'captions', 'captions.json'), encoding='utf-8'))
OVJ = os.path.join(HERE, 'captions', 'overlays.json')
OVS = json.load(open(OVJ, encoding='utf-8')) if os.path.exists(OVJ) else []
DUR = T['duration']; END = sec(DUR)
CH = [c['start'] for l in L for c in l['caps']]            # caption chunk starts = the cut points
NSH = 29                                                   # shots 0..27 = chunks, shot 28 = the CTA
CUTT = [0.0] + [t - 0.05 for t in CH[1:NSH]]
CUT = [sec(t) for t in CUTT] + [END + 1]
def tsec(f): return (f - 1) / 30.0
LENS = 32

s = reset(fps=30, samples=32); s.frame_end = END
s.render.use_motion_blur = False
for e in ('BLENDER_EEVEE', 'BLENDER_EEVEE_NEXT'):
    try: s.render.engine = e; break
    except Exception: pass
try:
    s.eevee.taa_render_samples = 32; s.eevee.use_shadows = True; s.eevee.use_raytracing = False
except Exception: pass

# ---------- ONE flat material set (+ glow materials for the explainer layer) ----------
def flat(name, hexc): return mat(name, hexc, rough=1.0)
M = {k: flat('F_' + k, c) for k, c in dict(grass='#78b84a', track='#d8b27a', wall='#f1dfb4', roof='#c9553e',
     win='#3c5c8e', trunk='#7a4f2d', leaf='#3f8f3a', leaf2='#5aa847', paper='#fbfbf6', stripe='#2f7de1',
     jet='#eef2f6', jetwin='#24344f').items()}
def glow(name, hexc, strength=2.0, alpha=1.0):
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear()
    out = nt.nodes.new('ShaderNodeOutputMaterial'); em = nt.nodes.new('ShaderNodeEmission')
    em.inputs['Color'].default_value = hex_lin(hexc); em.inputs['Strength'].default_value = strength
    if alpha < 1:
        tr = nt.nodes.new('ShaderNodeBsdfTransparent'); mx = nt.nodes.new('ShaderNodeMixShader'); mx.inputs[0].default_value = alpha
        nt.links.new(tr.outputs[0], mx.inputs[1]); nt.links.new(em.outputs[0], mx.inputs[2]); nt.links.new(mx.outputs[0], out.inputs[0])
        try: m.surface_render_method = 'BLENDED'
        except Exception: pass
        try: m.blend_method = 'BLEND'
        except Exception: pass
    else: nt.links.new(em.outputs[0], out.inputs[0])
    return m
G = dict(glass=glow('G_glass', '#3ad7ff', 1.2, 0.35), edge=glow('G_edge', '#9ff0ff', 4.0), flap=glow('G_flap', '#3ad7ff', 3.0),
         red=glow('G_red', '#ff3b3b', 3.0), green=glow('G_green', '#35e07a', 3.0), air=glow('G_air', '#bff6ff', 5.0),
         ring=glow('G_ring', '#3ad7ff', 4.0))

def box(name, size, loc, m):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc); o = bpy.context.object; o.name = name; o.scale = size
    bpy.ops.object.transform_apply(scale=True); o.data.materials.append(m); return o
def blob(name, r, loc, m, sub=1, sc=(1, 1, 1)):
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=sub, radius=r, location=loc); o = bpy.context.object; o.name = name
    o.scale = sc; o.data.materials.append(m); return o
def cyl(name, r, h, loc, m, v=8, rot=(0, 0, 0)):
    bpy.ops.mesh.primitive_cylinder_add(vertices=v, radius=r, depth=h, location=loc, rotation=rot); o = bpy.context.object; o.name = name
    o.data.materials.append(m); return o
def cone(name, r, h, loc, m, rot=(0, 0, 0)):
    bpy.ops.mesh.primitive_cone_add(vertices=12, radius1=r, depth=h, location=loc, rotation=rot); o = bpy.context.object; o.name = name
    o.data.materials.append(m); return o

# ---------- ONE environment: school ground ----------
world('#a9dcf5', 1.0)
bpy.ops.object.light_add(type='SUN', location=(0, 0, 20)); sun = bpy.context.object
sun.data.energy = 3.2; sun.data.angle = math.radians(3); sun.rotation_euler = (math.radians(50), 0, math.radians(-35))
box('Ground', (400, 400, 0.2), (0, 0, -0.1), M['grass'])
box('Track', (5, 60, 0.02), (0, -20, 0.01), M['track'])
box('School', (30, 7, 8), (0, 16, 4), M['wall']); box('Roof', (31, 8, 0.6), (0, 16, 8.3), M['roof'])
for i in range(-6, 7):
    for z in (2.4, 5.6):
        if i == 0 and z < 3: continue
        box('Win', (1.3, 0.1, 1.5), (i * 2.2, 12.45, z), M['win'])
box('Door', (2.2, 0.1, 3.0), (0, 12.45, 1.5), M['roof'])
box('WallFar', (80, 0.6, 1.6), (0, -44, 0.8), M['wall'])
cyl('Trunk', 0.28, 3.0, (-3.6, -6.2, 1.5), M['trunk'])
blob('Canopy', 1.9, (-3.6, -6.2, 3.9), M['leaf'], sub=1, sc=(1, 1, 0.85)); blob('Canopy2', 1.2, (-2.6, -6.6, 3.2), M['leaf2'], sub=1)
for i, (x, y, r) in enumerate([(6, 6, 0.9), (8, 3, 0.7), (-8, 4, 1.0), (-10, -14, 1.1), (9, -18, 0.9), (-7, -26, 1.0), (7, -32, 1.2),
                               (15, -2, 1.0), (17, -12, 1.3), (-2, -12, 0.6)]):
    blob(f'Bush{i}', r, (x, y, r * 0.6), M['leaf2'] if i % 2 else M['leaf'], sub=1)
for i, (x, y) in enumerate([(-14, -2), (14, -30), (-13, -36), (22, -4), (24, -22)]):
    cyl(f'T{i}', 0.25, 2.6, (x, y, 1.3), M['trunk']); blob(f'TC{i}', 1.6, (x, y, 3.4), M['leaf'], sub=1)
for o in bpy.data.objects:
    if o.type == 'MESH':
        for p in o.data.polygons: p.use_smooth = False

# ---------- ONE rig: Aman (the skill's one character) ----------
R = aman('Aman', (0, 0, 0), 0); HH = R.hip_height; R.root.location = (0, 0, HH)
mouth(R, 1, 'smile')
REST = ((0.2, -0.1, -1), (0.1, -0.2, -1)); RESTL = ((-0.2, -0.1, -1), (-0.1, -0.2, -1))
HOLD = ((0.25, -0.55, -0.8), (-0.25, -0.95, 0.2)); HOLDL = ((-0.25, -0.55, -0.8), (0.25, -0.95, 0.2))
BACK = ((0.35, 0.5, 0.75), (0.1, 0.35, 1)); REL = ((0.3, -0.95, 0.2), (0.15, -1, 0.05)); AFTER = ((0.25, -0.8, -0.5), (0.1, -0.9, -0.45))
def arm(side, f, p): pose_arm(R, side, f, p[0], p[1])
arm('R', 1, HOLD); arm('L', 1, RESTL)
for f in range(40, END, 95): blink(R, f)

# ---------- the paper plane (real prop) with trailing-edge flaps ----------
PV = [(0, -0.22, 0), (-0.15, 0.17, 0), (0, 0.17, 0), (0.15, 0.17, 0), (0, 0.15, -0.06)]
PF = [(0, 2, 1), (0, 3, 2), (0, 4, 2)]
def paper_plane(name, m_body, m_flap, scale):
    me = bpy.data.meshes.new(name + 'Mesh'); me.from_pydata(PV, [], PF); me.update(); me.materials.append(m_body)
    o = bpy.data.objects.new(name, me); s.collection.objects.link(o); o.rotation_mode = 'XYZ'; o.scale = (scale,) * 3
    fl = []
    for sx in (-1, 1):                        # flap = strip at the trailing edge, hinge along x at y = 0.12
        fm = bpy.data.meshes.new(name + 'Flap'); fm.from_pydata([(0, 0, 0), (sx * 0.088, 0, 0), (sx * 0.108, 0.05, 0), (0, 0.05, 0)], [], [(0, 1, 2, 3)])
        fm.update(); fm.materials.append(m_flap)
        fo = bpy.data.objects.new(name + 'Flap', fm); s.collection.objects.link(fo); fo.parent = o; fo.location = (sx * 0.04, 0.12, 0.002)
        fo.rotation_mode = 'XYZ'; fl.append(fo)
    return o, fl
PL, PFL = paper_plane('PaperPlane', M['paper'], M['stripe'], 1.3)

# ---------- glass explainer model (x-ray look), floating at G0 ----------
G0 = Vector((8.0, -8.0, 2.4)); GS = 7.0
GP, GFL = paper_plane('GlassPlane', G['glass'], G['flap'], GS)
wf = bpy.data.objects.new('GlassEdges', GP.data.copy()); s.collection.objects.link(wf); wf.parent = GP
wf.data.materials.clear(); wf.data.materials.append(G['edge'])
mo = wf.modifiers.new('wire', 'WIREFRAME'); mo.thickness = 0.004; mo.use_replace = True
def arrow(name, m, length=0.9, r=0.05):     # world-sized arrow pointing +Z, origin at its tail
    a = empty(name)
    sh = cyl(name + 'S', r, length * 0.7, (0, 0, length * 0.35), m, v=10); sh.parent = a
    hd = cone(name + 'H', r * 2.6, length * 0.3, (0, 0, length * 0.85), m); hd.parent = a
    return a
BALL = blob('Weight', 0.035, (0, -0.13, 0.012), G['red'], sub=2); BALL.parent = GP
A_W = arrow('ArrowWeight', G['red']); A_T = arrow('ArrowTail', G['red']); A_N = arrow('ArrowNose', G['green'])
for a in (A_W, A_T, A_N): a.rotation_mode = 'XYZ'
DASH = []
for i in range(18):
    d = blob(f'Air{i}', 1.0, (0, 0, 0), G['air'], sub=1); d.scale = (0.0035, 0.022, 0.0035); d.parent = GP; DASH.append(d)
RING = None
bpy.ops.mesh.primitive_torus_add(major_radius=0.075, minor_radius=0.006, location=(0, 0, 0)); RING = bpy.context.object
RING.name = 'FlapRing'; RING.data.materials.append(G['ring']); RING.parent = PL; RING.location = (0, 0.145, 0.004)

# ---------- simple airliner (same flat set) ----------
JET = empty('Jet'); JET.rotation_mode = 'XYZ'
fus = cyl('JetBody', 0.8, 12, (0, 0, 0), M['jet'], v=16, rot=(math.radians(90), 0, 0)); fus.parent = JET
cone('JetNose', 0.8, 1.6, (0, -6.8, 0), M['jet'], rot=(math.radians(90), 0, 0)).parent = JET
cone('JetTailCone', 0.8, 2.0, (0, 7.0, 0.25), M['jet'], rot=(math.radians(-90), 0, 0)).parent = JET
box('JetWing', (14, 2.4, 0.18), (0, -0.5, -0.3), M['jet']).parent = JET
box('JetFin', (0.18, 2.2, 2.8), (0, 6.6, 1.8), M['jet']).parent = JET
box('JetStab', (5.2, 1.2, 0.14), (0, 6.9, 0.35), M['jet']).parent = JET
box('JetCock', (1.0, 0.6, 0.35), (0, -6.0, 0.45), M['jetwin']).parent = JET
for i in range(10): box('JetWin', (1.62, 0.35, 0.22), (0, -4.6 + i * 1.0, 0.25), M['jetwin']).parent = JET
ELEV = empty('Elevator', (0, 7.5, 0.35), JET); ELEV.rotation_mode = 'XYZ'
box('ElevSurf', (5.0, 0.7, 0.1), (0, 0.35, 0), G['flap']).parent = ELEV

# ---------- story timing ----------
T_REL1 = 1.20; T_REPLAY = 8.60; T_HOLD = CH[10] - 0.05; T_BEND = CH[13] + 0.1; T_REL2 = 21.35
F_REL1, F_REL2 = sec(T_REL1), sec(T_REL2)
def throw(fr):
    arm('R', fr - 14, HOLD); arm('R', fr - 6, BACK); arm('R', fr, REL); arm('R', fr + 8, AFTER); arm('R', fr + 26, REST)
    k_rot(R.spine, fr - 6, (-6, 0, 0)); k_rot(R.spine, fr + 2, (8, 0, 0)); k_rot(R.spine, fr + 20, (0, 0, 0))
throw(F_REL1); k_rot(R.head, F_REL1 + 4, (0, 0, 0)); k_rot(R.head, F_REL1 + 22, (18, 0, 0))
arm('R', sec(T_HOLD) - 1, REST); arm('L', sec(T_HOLD) - 1, RESTL)
arm('R', sec(T_HOLD), HOLD); arm('L', sec(T_HOLD), HOLDL)
k_rot(R.head, sec(T_HOLD) - 1, (18, 0, 0)); k_rot(R.head, sec(T_HOLD), (8, 0, 10)); k_rot(R.head, sec(CH[11]), (24, 0, 0))   # thinking, then looks at the plane
mouth(R, sec(T_HOLD), 'open'); mouth(R, sec(T_HOLD) + 8, 'smile')
arm('R', sec(20.6), HOLD); arm('L', sec(20.6), HOLDL); k_rot(R.head, sec(20.6), (24, 0, 0)); k_rot(R.head, sec(20.98), (0, 0, 0))
arm('L', sec(20.98), RESTL); throw(F_REL2); arm('R', F_REL2 - 14, HOLD); k_rot(R.head, F_REL2 + 10, (-8, 0, 0))
mouth(R, F_REL2 + 30, 'open'); mouth(R, sec(CH[28]), 'smile')
F_W = sec(CH[28]) + 4
arm('L', F_W, RESTL)
for k, f in enumerate(range(F_W, END, 9)): pose_arm(R, 'R', f, (0.5, -0.2, 0.85), (0.35 if k % 2 else -0.15, -0.2, 1))
k_loc(R.root, F_W, (0, 0, HH)); k_loc(R.root, F_W + 8, (0, 0, HH + 0.1)); k_loc(R.root, F_W + 16, (0, 0, HH))
ease_all()

# flaps: flat until the bend shot, then folded up 35 degrees (real plane bends on screen, glass model is shown already bent)
for fo in PFL: k_rot(fo, 1, (0, 0, 0)); k_rot(fo, sec(T_BEND), (0, 0, 0)); k_rot(fo, sec(T_BEND) + 18, (35, 0, 0))
for fo in GFL: k_rot(fo, 1, (0, 0, 0), 'CONSTANT'); k_rot(fo, sec(CH[14]) - 1, (0, 0, 0), 'CONSTANT'); k_rot(fo, sec(CH[14]), (35, 0, 0), 'CONSTANT')

# ---------- real plane: baked per frame ----------
def hand_pos(f, both=False):
    s.frame_set(f); h = R.hand_R.matrix_world.translation.copy()
    if both: h = (h + R.hand_L.matrix_world.translation) / 2
    return h + Vector((0, -0.08, 0.02))
def bez(p0, p1, p2, t): return p0 * (1 - t) ** 2 + p1 * 2 * t * (1 - t) + p2 * t * t
P_REL1 = hand_pos(F_REL1); P_REL2 = hand_pos(F_REL2)
HIT = Vector((P_REL1.x + 0.2, P_REL1.y - 2.4, 0.03))
def dive(t):
    u = max(0, min(t / 0.8, 1)); p = bez(P_REL1, P_REL1 + Vector((0, -1.4, 0.3)), HIT, u)
    return p, (math.radians(50 * u - 8 * (1 - u)), 0, 0)
def glide(t):
    u = min(t / 4.2, 1); p0 = P_REL2
    p = Vector((p0.x + 0.6 * math.sin(u * 2.5), p0.y - 22 * u, p0.z * (1 - u) + 0.03 * u + 1.8 * math.sin(math.pi * u) * (1 - 0.6 * u)))
    return p, (math.radians(-4 + 6 * math.sin(u * 9) if u < 1 else 0), math.radians(10 * math.sin(u * 6) * (1 - u)), 0)
TRACK = {}
for f in range(1, END + 1):
    t = tsec(f)
    if t < T_REL1: p, r = hand_pos(f), (math.radians(-8), 0, 0)
    elif t < T_REPLAY: p, r = dive(t - T_REL1)
    elif t < T_HOLD: p, r = dive(t - T_REPLAY + 0.3)          # replay of the dive (starts mid-flight)
    elif t < T_REL2: p, r = hand_pos(f, both=True), (math.radians(-8), 0, 0)
    else: p, r = glide(t - T_REL2)
    PL.location = p; PL.rotation_euler = r
    PL.keyframe_insert('location', frame=f); PL.keyframe_insert('rotation_euler', frame=f); TRACK[f] = p.copy()
for fc in kit._fcurves(PL.animation_data.action):
    for kp in fc.keyframe_points: kp.interpolation = 'LINEAR'
# ring around the flap only while the narration points at it
k_show(RING, 1, False); k_show(RING, sec(CH[11]), True); k_show(RING, sec(CH[14]) - 1, False)
for f in range(sec(CH[11]), sec(CH[14]), 6): k_scale(RING, f, (1, 1, 1) if (f // 6) % 2 else (1.25, 1.25, 1.25), 'LINEAR')

# ---------- glass model: visibility, pitch, arrows, airflow (baked) ----------
VIS_G = [(CH[3] - 0.05, CH[8] - 0.05), (CH[14] - 0.05, CH[21] - 0.05)]
def in_any(t, spans): return any(a <= t < b for a, b in spans)
def smooth(a, b, t): u = max(0, min((t - a) / (b - a), 1)); return u * u * (3 - 2 * u)
def pitch(t):                       # degrees, + = nose down
    if t < CH[8]: return 25 * smooth(CH[7] + 0.1, CH[7] + 0.8, t)
    return -6 * smooth(CH[18], CH[18] + 0.7, t) - 12 * smooth(CH[19] + 0.1, CH[19] + 0.9, t) - 4 * smooth(CH[20], CH[20] + 0.8, t)
def bal(t): return smooth(CH[3] + 0.05, CH[3] + 0.35, t) * (1 + 0.15 * math.sin(t * 9))
AIR_SPAN = (CH[14] - 0.05, CH[19] + 0.4)
LANES = [-0.10, -0.07, -0.035, 0.035, 0.07, 0.10]
def air_local(i, t):
    lane = LANES[i % 6]; ph = (t * 0.9 + (i // 6) / 3.0) % 1.0; y = -0.32 + 0.66 * ph
    edge = 0.15 * (min(y, 0.17) + 0.22) / 0.39
    z = 0.014
    if y > 0.12 and abs(lane) > 0.03: z += (min(y, 0.17) - 0.12) * math.tan(math.radians(35)) + max(0, y - 0.17) * 0.75
    on = 1.0 if (y < -0.22 or abs(lane) < edge + 0.02) else 0.0
    return Vector((lane, y, z)), ph, on
for f in range(1, END + 1):
    t = tsec(f); vis = in_any(t, VIS_G)
    GP.location = G0 + Vector((0, 0, 0.06 * math.sin(t * 2.1))); GP.rotation_euler = (math.radians(pitch(t)), 0, 0)
    GP.keyframe_insert('location', frame=f); GP.keyframe_insert('rotation_euler', frame=f)
    b = bal(t) if t < CH[8] else 0.0; BALL.scale = (max(b, 0.001),) * 3; BALL.keyframe_insert('scale', frame=f)
    s.frame_set(f); Mw = GP.matrix_world
    nose = Mw @ Vector((0, -0.16, 0.02)); tail = Mw @ Vector((0, 0.15, 0.02))
    def place(a, at, up, show, grow):
        a.location = at; a.rotation_euler = (0, 0, 0) if up else (math.radians(180), 0, 0)
        sc = max(0.001, grow) if show else 0.001; a.scale = (sc, sc, sc)
        for k in ('location', 'rotation_euler', 'scale'): a.keyframe_insert(k, frame=f)
    place(A_W, nose + Vector((0, 0, 0.15)), False, CH[5] <= t < CH[8] - 0.05, smooth(CH[5], CH[5] + 0.25, t))
    place(A_T, tail + Vector((0, 0, 1.0)), False, CH[17] <= t < CH[21] - 0.05, smooth(CH[17], CH[17] + 0.25, t))
    place(A_N, nose + Vector((0, 0, 0.12)), True, CH[20] <= t < CH[21] - 0.05, smooth(CH[20], CH[20] + 0.25, t))
    for i, d in enumerate(DASH):
        loc, ph, on = air_local(i, t); a_on = AIR_SPAN[0] <= t < AIR_SPAN[1] and on > 0
        fade = math.sin(math.pi * ph) ** 0.5
        d.location = loc; d.scale = (0.0035 * fade, 0.022 * fade, 0.0035 * fade) if a_on else (0.0001,) * 3
        d.keyframe_insert('location', frame=f); d.keyframe_insert('scale', frame=f)
for o in [GP, BALL, A_W, A_T, A_N] + DASH:
    for fc in kit._fcurves(o.animation_data.action):
        for kp in fc.keyframe_points: kp.interpolation = 'LINEAR'
def show_spans(ob, spans):
    k_show(ob, 1, False)
    for a, b in spans: k_show(ob, sec(a), True); k_show(ob, sec(b), False)
show_spans(GP, VIS_G)
for a in (A_W, A_T, A_N): show_spans(a, VIS_G)

# ---------- airliner flight (only in the "real plane" shots) ----------
J0 = CH[25] - 0.05
def jet(t):
    u = t - J0; pt = 12 * smooth(CH[27] + 0.15, CH[27] + 1.0, t)
    climb = 0.0 if t < CH[27] else 2.2 * (t - CH[27]) ** 2
    return Vector((0, -55 - 9 * u, 22 + climb)), pt
for f in range(sec(J0), END + 1, 1):
    t = tsec(f); p, pt = jet(t)
    JET.location = p; JET.rotation_euler = (math.radians(-pt), 0, 0); JET.keyframe_insert('location', frame=f); JET.keyframe_insert('rotation_euler', frame=f)
k_rot(ELEV, 1, (0, 0, 0)); k_rot(ELEV, sec(CH[27]), (0, 0, 0)); k_rot(ELEV, sec(CH[27]) + 10, (28, 0, 0))
show_spans(JET, [(J0, CH[28] - 0.05)])

# ---------- ONE camera, constant lens, a cut on every caption chunk ----------
cam = camera('Cam', LENS, 8); cam.data.dof.use_dof = False; cam.data.sensor_fit = 'VERTICAL'; cam.data.sensor_height = 36
cam.data.clip_start = 0.05; cam.data.clip_end = 400; s.camera = cam
tgt = empty('CamTarget', (0, 0, 1)); aim(cam, tgt)
V = Vector
HEAD = V((0, 0, HH + 0.70)); CHEST = V((0, 0, HH + 0.36))   # Aman: eyes at hip + 0.70
PH = TRACK[sec(CH[11]) + 5]
NOSE = G0 + V((0, -0.16 * GS, 0)); TAILP = G0 + V((0, 0.14 * GS, 0)); FLAPW = G0 + V((0.08 * GS, 0.145 * GS, 0.02 * GS))
T_ = lambda p: tuple(p)
SHOTS = [  # (cam start, cam end, look start, look end) | ('track', offset) | ('jet', cam fn, look offset)
    ((1.3, -4.6, 0.55), (0.9, -3.6, 0.7), CHEST + V((0, 0, 0.2)), CHEST + V((0, 0, 0.25))),                       # 0 hero low push-in
    ('track', V((1.2, -0.6, 0.3))),                                  # 1 side: the dive
    (HIT + V((0.7, -0.9, 0.25)), HIT + V((0.55, -0.7, 0.2)), HIT + V((0, 0, 0.08)), HIT + V((0, 0, 0.08))),      # 2 stuck in the ground
    (G0 + V((-3.5, -4.5, 1.2)), G0 + V((-3.0, -3.8, 1.0)), G0, G0),                                              # 3 x-ray model reveal
    (NOSE + V((-1.6, -1.3, 0.6)), NOSE + V((-1.3, -1.0, 0.5)), NOSE, NOSE),                                        # 4 the nose
    (G0 + V((0.4, 0.8, 5.5)), G0 + V((0.3, 0.6, 4.8)), G0, G0),                                                  # 5 top-down: weight at the nose
    (G0 + V((5.5, 0, 0.3)), G0 + V((5.0, 0, 0.3)), G0, G0),                                                      # 6 side: heavy nose
    (G0 + V((5.8, 0.5, -0.6)), G0 + V((5.4, 0.3, -0.4)), G0 + V((0, -0.3, -0.2)), G0 + V((0, -0.3, -0.3))),      # 7 side low: nose drops
    ('track', V((-1.1, -0.7, 0.25))),                                # 8 replay of the dive
    (HIT + V((-0.4, -0.7, 0.12)), HIT + V((-0.35, -0.55, 0.1)), HIT + V((0, 0.05, 0.05)), HIT + V((0, 0.05, 0.05))),  # 9 nose in the dirt
    ((0.45, -1.35, HH + 0.68), (0.38, -1.15, HH + 0.66), HEAD + V((0, 0, -0.16)), HEAD + V((0, 0, -0.16))),                                                 # 10 face: "ilaaj?"
    (PH + V((0.35, -0.6, 0.45)), PH + V((0.3, -0.5, 0.4)), PH + V((0, 0.1, 0)), PH + V((0, 0.1, 0))),             # 11 macro: the trailing edge
    (PH + V((-0.45, -0.3, 0.55)), PH + V((-0.4, -0.25, 0.5)), PH + V((0, 0.12, 0)), PH + V((0, 0.12, 0))),        # 12 macro other side
    (PH + V((0.6, -0.05, 0.22)), PH + V((0.5, -0.05, 0.18)), PH + V((0, 0.15, 0.02)), PH + V((0, 0.15, 0.02))),   # 13 flaps fold up
    (G0 + V((3.5, 3.5, 2.0)), G0 + V((3.0, 3.0, 1.8)), G0, G0),                                                  # 14 x-ray model + airflow
    (FLAPW + V((1.8, 1.6, 0.9)), FLAPW + V((1.5, 1.3, 0.8)), FLAPW, FLAPW),                                        # 15 air hits the flaps
    (FLAPW + V((3.4, 0.3, 0.3)), FLAPW + V((3.0, 0.2, 0.3)), FLAPW, FLAPW),                                        # 16 side on the flaps
    (G0 + V((2.2, 3.4, 1.8)), G0 + V((1.9, 3.0, 1.6)), TAILP + V((0, 0, 0.4)), TAILP + V((0, 0, 0.4))),             # 17 tail + red arrow
    (G0 + V((6.5, 0, 0.8)), G0 + V((6.0, 0, 0.7)), G0 + V((0, 0, 0.3)), G0 + V((0, 0, 0.3))),                      # 18 wide side
    (G0 + V((5.5, -0.5, 0.0)), G0 + V((5.2, -0.3, 0.1)), G0, G0),                                                 # 19 tail drops
    (NOSE + V((2.0, -1.5, 0.5)), NOSE + V((1.7, -1.2, 0.6)), NOSE + V((0, 0, 0.4)), NOSE + V((0, 0, 0.45))),       # 20 nose up + green arrow
    ((0.9, -2.0, 0.35), (1.1, -2.3, 0.3), CHEST + V((0, 0, 0.4)), CHEST + V((0, 0, 0.5))),                         # 21 low hero: the throw
    ('track', V((0.6, 0.9, 0.25))),                                                                                 # 22 chase
    ('track', V((1.6, 0.1, 0.25))),                                                                                 # 23 side chase
    ((6.0, -8.0, 5.0), (6.5, -10.0, 5.5), V((0, -14, 0.5)), V((0, -20, 0.5))),                                     # 24 high wide: how far
    ('jetfix', V((5, -62, 1.4)), V((0, 0, 0))),                                                                    # 25 airliner from the ground
    ('jet', V((7, 13, 4.5)), V((0, 7.2, 0.4))),                                                                    # 26 airliner tail
    ('jet', V((17, 1, -0.5)), V((0, 0.5, 0))),                                                                         # 27 side: elevator up, nose up
    ((0.6, -3.2, 1.2), (1.4, -9.5, 4.6), CHEST + V((0, 0, 0.2)), CHEST + V((0, 0, 0.3))),                          # 28 CTA pull-back
]
assert len(SHOTS) == NSH
for k, sh in enumerate(SHOTS):
    f0, f1 = CUT[k], CUT[k + 1] - 1
    s.timeline_markers.new(f'S{k:02d}', frame=f0)
    if sh[0] in ('track', 'jet', 'jetfix'):
        for f in range(f0, f1 + 1):
            if sh[0] == 'track': p = TRACK[f]; c, l = p + sh[1], p
            else:
                jp, _ = jet(tsec(f)); c = sh[1] if sh[0] == 'jetfix' else jp + sh[1]; l = jp + sh[2]
            k_loc(cam, f, T_(c), 'LINEAR'); k_loc(tgt, f, T_(l), 'LINEAR')
        k_loc(cam, f1, cam.location[:], 'CONSTANT'); k_loc(tgt, f1, tgt.location[:], 'CONSTANT')
        continue
    k_loc(cam, f0, T_(sh[0]), 'BEZIER'); k_loc(cam, f1, T_(sh[1]), 'CONSTANT'); k_loc(tgt, f0, T_(sh[2]), 'BEZIER'); k_loc(tgt, f1, T_(sh[3]), 'CONSTANT')

# ---------- subtitles, pills/counters, end card: image planes on the camera ----------
D = 0.3; FH = 36 / LENS * D; FW = FH * 1080 / 1920
def overlay(name, path, t0, t1, dist=D):
    img = bpy.data.images.load(os.path.join(HERE, path)); img.pack()
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear()
    out = nt.nodes.new('ShaderNodeOutputMaterial'); tex = nt.nodes.new('ShaderNodeTexImage'); tex.image = img
    em = nt.nodes.new('ShaderNodeEmission'); tr = nt.nodes.new('ShaderNodeBsdfTransparent'); mx = nt.nodes.new('ShaderNodeMixShader')
    nt.links.new(tex.outputs['Color'], em.inputs['Color']); nt.links.new(tex.outputs['Alpha'], mx.inputs[0])
    nt.links.new(tr.outputs[0], mx.inputs[1]); nt.links.new(em.outputs[0], mx.inputs[2]); nt.links.new(mx.outputs[0], out.inputs[0])
    try: m.surface_render_method = 'BLENDED'
    except Exception: pass
    try: m.blend_method = 'BLEND'
    except Exception: pass
    bpy.ops.mesh.primitive_plane_add(size=1); o = bpy.context.object; o.name = name
    o.scale = (FW * dist / D, FH * dist / D, 1); o.data.materials.append(m); o.parent = cam; o.location = (0, 0, -dist)
    for a in ('visible_shadow', 'visible_diffuse', 'visible_glossy', 'visible_transmission', 'visible_volume_scatter'):
        try: setattr(o, a, False)
        except Exception: pass
    f0, f1 = sec(t0), sec(t1)
    for fr, v in ((1, False), (f0, True), (f1, False)):
        if fr >= 1: o.hide_render = not v; o.keyframe_insert('hide_render', frame=fr); o.hide_viewport = not v; o.keyframe_insert('hide_viewport', frame=fr)
    for fc in kit._fcurves(o.animation_data.action):
        for kp in fc.keyframe_points: kp.interpolation = 'CONSTANT'
    return o
END_T = DUR - 4.0
for i, c in enumerate(CAPS): overlay(f'Sub{i:02d}', c['file'], c['start'], c['end'] if c['end'] < DUR - 0.05 else DUR + 1)
for i, c in enumerate(OVS): overlay(f'Ov{i:02d}', c['file'], c['start'], c['end'], dist=D * 0.995)
overlay('EndCard', 'captions/endcard.png', END_T, DUR + 1, dist=D * 1.03)

# ---------- audio (packed) + output ----------
s.sequence_editor_create()
snd = s.sequence_editor.strips.new_sound('Audio', os.path.join(HERE, 'audio_mix.wav'), 1, 1) if hasattr(s.sequence_editor, 'strips') \
    else s.sequence_editor.sequences.new_sound('Audio', os.path.join(HERE, 'audio_mix.wav'), 1, 1)
snd.sound.pack()
r = s.render; r.resolution_x, r.resolution_y, r.resolution_percentage = 1080, 1920, 100; r.fps = 30
try: r.image_settings.media_type = 'VIDEO'
except Exception: pass
r.image_settings.file_format = 'FFMPEG'; r.ffmpeg.format = 'MPEG4'; r.ffmpeg.codec = 'H264'
r.ffmpeg.constant_rate_factor = 'HIGH'; r.ffmpeg.ffmpeg_preset = 'GOOD'; r.ffmpeg.audio_codec = 'AAC'
r.ffmpeg.audio_bitrate = 192; r.ffmpeg.audio_channels = 'STEREO'; r.ffmpeg.audio_mixrate = 48000
r.filepath = '//final_reel_'; r.use_file_extension = True
try: s.view_settings.view_transform = 'Standard'; s.view_settings.exposure = 0
except Exception: pass
s.frame_set(1)
bpy.ops.file.pack_all()
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(HERE, 'reel.blend'))
print('SAVED reel.blend, frames', END, 'shots', NSH, 'cuts', CUT)
