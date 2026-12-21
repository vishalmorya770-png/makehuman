"""FAST MODE reel: "Aman ka kaagaz ka jahaaz" (original, fictional). ONE rig (Aman), ONE environment (school ground),
ONE flat material set, ONE camera that only changes angle per shot (constant lens), EEVEE 1080x1920 30 fps.
Subtitles + Subscribe end card are image planes on the camera, audio is a packed sound strip, so rendering
reel.blend gives the finished MP4 directly:  blender -b reel.blend -a
Build:  blender -b -P build_fast.py   (needs timing.json, captions/, audio_mix.wav next to it)"""
import bpy, sys, os, json, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.environ.get('KIT_DIR', HERE))
import kit
kit.FPS = 30
from kit import *
from mathutils import Vector, Matrix, Euler

T = json.load(open(os.path.join(HERE, 'timing.json'), encoding='utf-8')); L = T['lines']
CAPS = json.load(open(os.path.join(HERE, 'captions', 'captions.json'), encoding='utf-8'))
st = [l['start'] for l in L]; cap = lambda i, j: L[i]['caps'][j]['start']
END = sec(T['duration']); CUT = [1] + [sec(s - 0.08) for s in st[1:]] + [END + 1]
LENS = 32

s = reset(fps=30, samples=32); s.frame_end = END
s.render.use_motion_blur = False
for e in ('BLENDER_EEVEE', 'BLENDER_EEVEE_NEXT'):
    try: s.render.engine = e; break
    except Exception: pass
try:
    s.eevee.taa_render_samples = 32; s.eevee.use_shadows = True; s.eevee.use_raytracing = False
except Exception: pass

# ---------- ONE flat material set ----------
def flat(name, hexc): return mat(name, hexc, rough=1.0)
M = {k: flat('F_' + k, c) for k, c in dict(grass='#78b84a', track='#d8b27a', wall='#f1dfb4', roof='#c9553e',
     win='#3c5c8e', trunk='#7a4f2d', leaf='#3f8f3a', leaf2='#5aa847', paper='#fbfbf6', stripe='#2f7de1').items()}

def box(name, size, loc, m):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc); o = bpy.context.object; o.name = name; o.scale = size
    bpy.ops.object.transform_apply(scale=True); o.data.materials.append(m); return o
def blob(name, r, loc, m, sub=1, sc=(1, 1, 1)):
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=sub, radius=r, location=loc); o = bpy.context.object; o.name = name
    o.scale = sc; o.data.materials.append(m); return o
def cyl(name, r, h, loc, m, v=8):
    bpy.ops.mesh.primitive_cylinder_add(vertices=v, radius=r, depth=h, location=loc); o = bpy.context.object; o.name = name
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
TREE = blob('Canopy', 1.9, (-3.6, -6.2, 3.9), M['leaf'], sub=1, sc=(1, 1, 0.85))
blob('Canopy2', 1.2, (-2.6, -6.6, 3.2), M['leaf2'], sub=1)
for i, (x, y, r) in enumerate([(6, 6, 0.9), (8, 3, 0.7), (-8, 4, 1.0), (-10, -14, 1.1), (9, -18, 0.9), (-7, -26, 1.0), (7, -32, 1.2)]):
    blob(f'Bush{i}', r, (x, y, r * 0.6), M['leaf2'] if i % 2 else M['leaf'], sub=1)
for i, (x, y) in enumerate([(12, -8), (-14, -2), (14, -30), (-13, -36)]):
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

# ---------- paper plane (one prop, two wingtip flaps) ----------
me = bpy.data.meshes.new('PlaneMesh')
V = [(0, -0.22, 0), (-0.15, 0.17, 0), (0, 0.17, 0), (0.15, 0.17, 0), (0, 0.15, -0.06)]
me.from_pydata(V, [], [(0, 2, 1), (0, 3, 2), (0, 4, 2)]); me.update()
PL = bpy.data.objects.new('PaperPlane', me); s.collection.objects.link(PL); me.materials.append(M['paper'])
PL.rotation_mode = 'XYZ'; PL.scale = (1.3, 1.3, 1.3)
FL = []
for sx in (-1, 1):
    fm = bpy.data.meshes.new('Flap'); fm.from_pydata([(0, 0, 0), (sx * 0.06, 0, 0), (0, -0.09, 0)], [], [(0, 1, 2)]); fm.update()
    fo = bpy.data.objects.new('Flap', fm); s.collection.objects.link(fo); fm.materials.append(M['stripe'])
    fo.parent = PL; fo.location = (sx * 0.09, 0.17, 0.001); FL.append((fo, sx))

# ---------- story timing ----------
TH = [sec(st[1] + 0.35), sec(st[2] + 0.5), sec(st[3] + 0.55), sec(cap(6, 2))]   # four releases
F_FOLD = sec(cap(5, 4)); F_SAD = sec(st[4]); F_UP = sec(cap(4, 2)); F_WIN = sec(st[8])
for fo, sx in FL: k_rot(fo, 1, (0, 0, 0)); k_rot(fo, F_FOLD - 1, (0, 0, 0)); k_rot(fo, F_FOLD + 8, (0, sx * -55, 0))

def throw(fr):
    arm('R', fr - 14, HOLD); arm('R', fr - 6, BACK); arm('R', fr, REL); arm('R', fr + 8, AFTER); arm('R', fr + 26, REST)
    k_rot(R.spine, fr - 6, (-6, 0, 0)); k_rot(R.spine, fr + 2, (8, 0, 0)); k_rot(R.spine, fr + 20, (0, 0, 0))
for i, fr in enumerate(TH[:3]):
    throw(fr); arm('R', CUT[i + 2] - 1, REST); arm('R', CUT[i + 2] + 2, HOLD)      # a new plane in hand next shot
    k_rot(R.head, fr + 4, (0, 0, 0)); k_rot(R.head, fr + 22, (14, 0, 0)); k_rot(R.head, CUT[i + 2], (0, 0, 0))
# sad then determined
arm('R', CUT[4], REST); k_rot(R.head, CUT[4], (0, 0, 0)); k_rot(R.head, F_SAD + 10, (24, 0, 6)); k_rot(R.spine, F_SAD + 10, (12, 0, 0))
mouth(R, F_SAD + 4, 'open'); k_rot(R.head, F_UP, (20, 0, 4)); k_rot(R.head, F_UP + 12, (-6, 0, 0)); k_rot(R.spine, F_UP + 12, (0, 0, 0))
mouth(R, F_UP + 10, 'smile')
# folding: both hands hold the plane at the chest
arm('R', F_UP + 12, HOLD); arm('R', CUT[5], HOLD); arm('L', CUT[5], HOLDL); arm('L', CUT[6] - 3, HOLDL); arm('R', CUT[6] - 3, HOLD); k_rot(R.head, CUT[5], (22, 0, 0)); k_rot(R.head, CUT[6] - 3, (22, 0, 0))
arm('L', CUT[6], RESTL); k_rot(R.head, CUT[6], (0, 0, 0))
throw(TH[3]); arm('R', TH[3] - 14, BACK); k_rot(R.spine, TH[3] - 30, (-8, 0, 0))   # long wind-up: "haath peechhe, gehri saans"
k_rot(R.head, TH[3] + 10, (-8, 0, 0))
# win: fists up, then wave at the end
for side, p in (('R', ((0.3, -0.1, 1), (0.1, 0, 1))), ('L', ((-0.3, -0.1, 1), (-0.1, 0, 1)))): arm(side, F_WIN + 6, p)
mouth(R, F_WIN + 2, 'open'); k_loc(R.root, F_WIN, (0, 0, HH)); k_loc(R.root, F_WIN + 8, (0, 0, HH + 0.12)); k_loc(R.root, F_WIN + 16, (0, 0, HH))
arm('L', CUT[9] + 4, RESTL); mouth(R, CUT[9] + 4, 'smile')
for k, f in enumerate(range(CUT[9] + 4, END, 9)): pose_arm(R, 'R', f, (0.5, -0.2, 0.85), (0.35 if k % 2 else -0.15, -0.2, 1))
ease_all()

# ---------- plane flight, baked per frame ----------
def hand_pos(f, both=False):
    s.frame_set(f); h = R.hand_R.matrix_world.translation.copy()
    if both: h = (h + R.hand_L.matrix_world.translation) / 2
    return h + Vector((0, -0.08, 0.02))
def bez(p0, p1, p2, t): return p0 * (1 - t) ** 2 + p1 * 2 * t * (1 - t) + p2 * t * t
REL_P = {}
def flight(i, t, p0):      # t seconds after release i
    if i == 0:              # nose-dives into the ground
        u = min(t / 0.8, 1); p = bez(p0, p0 + Vector((0, -1.4, 0.3)), Vector((p0.x + 0.2, p0.y - 2.4, 0.03)), u)
        return p, (math.radians(50 * u), 0, 0)
    if i == 1:              # loops and lands upside down
        u = min(t / 1.1, 1)
        p = Vector((p0.x + 0.4 * u, p0.y - 3.0 * u, p0.z + 1.3 * math.sin(math.pi * u) - (p0.z - 0.04) * u))
        return p, (math.radians(-360 * min(u * 1.25, 1)), math.radians(180 * u), 0)
    if i == 2:              # curves into the tree and sticks
        u = min(t / 1.0, 1); end = Vector((-2.85, -4.75, 3.45)); p = bez(p0, Vector((-0.5, -3.5, 3.4)), end, u)
        return p, (math.radians(-10), 0, math.radians(30 * u))
    u = min(t / 4.2, 1)     # the good one: long glide across the ground
    p = Vector((p0.x + 0.6 * math.sin(u * 2.5), p0.y - 22 * u,
                p0.z * (1 - u) + 0.03 * u + 1.8 * math.sin(math.pi * u) * (1 - 0.6 * u)))
    return p, (math.radians(6 * math.sin(u * 9) if u < 1 else 0), math.radians(10 * math.sin(u * 6) * (1 - u)), 0)
TRACK = {}
for f in range(1, END + 1):
    seg = max(k for k in range(len(CUT) - 1) if CUT[k] <= f)
    rel = [k for k, fr in enumerate(TH) if fr <= f]
    i = rel[-1] if rel else None
    if i is not None and not (i < 3 and seg >= i + 2):                 # in flight / landed during its own shot
        if i not in REL_P: REL_P[i] = hand_pos(TH[i])
        p, r = flight(i, (f - TH[i]) / 30.0, REL_P[i])
    else:
        p, r = hand_pos(f, both=(seg == 5)), (math.radians(-8), 0, 0)
    PL.location = p; PL.rotation_euler = r
    PL.keyframe_insert('location', frame=f); PL.keyframe_insert('rotation_euler', frame=f); TRACK[f] = p.copy()
for fc in kit._fcurves(PL.animation_data.action):
    for kp in fc.keyframe_points: kp.interpolation = 'LINEAR'

# ---------- ONE camera, constant lens, angle changes per shot ----------
cam = camera('Cam', LENS, 8); cam.data.dof.use_dof = False; cam.data.sensor_fit = 'VERTICAL'; cam.data.sensor_height = 36
cam.data.clip_start = 0.05; s.camera = cam
tgt = empty('CamTarget', (0, 0, 1)); aim(cam, tgt)
P6 = TRACK[(CUT[5] + CUT[6]) // 2]; HEAD = Vector((0, 0, HH + 0.70)); CHEST = Vector((0, 0, HH + 0.36))   # Aman: eyes at hip + 0.70
SHOTS = [  # (camera start, camera end, look-at start, look-at end)
    ((1.3, -4.6, 0.55), (0.8, -3.3, 0.75), CHEST + Vector((0, 0, 0.2)), CHEST + Vector((0, 0, 0.25))),            # 1 wide low establishing push-in
    ((4.8, -1.2, 1.0), (4.6, -1.3, 0.9), (0, -0.55, 0.75), (0, -0.9, 0.5)),                                          # 2 side: dive
    ((5.8, -1.2, 0.5), (5.6, -1.4, 0.5), (0, -0.7, 1.4), (0.2, -1.4, 0.9)),                                         # 3 low front: loop
    ((0.9, 2.6, 1.7), (0.7, 2.2, 1.8), (-1.6, -4.0, 2.2), (-2.6, -5.2, 2.8)),                                      # 4 over the shoulder: tree
    ((0.5, -1.6, HH + 0.75), (0.35, -1.25, HH + 0.70), HEAD, HEAD + Vector((0, 0, -0.03))),                          # 5 face close-up
    (tuple(P6 + Vector((0.5, -0.95, 0.5))), tuple(P6 + Vector((0.35, -0.75, 0.42))), P6 + Vector((0, 0, 0.14)), P6 + Vector((0, 0, 0.14))),  # 6 macro: folding
    ((0.9, -2.0, 0.35), (1.1, -2.3, 0.3), CHEST + Vector((0, 0, 0.4)), CHEST + Vector((0, 0, 0.5))),                # 7 low hero: throw
    None,                                                                                                          # 8 tracking the glide
    ((-1.8, -3.0, 0.6), (1.8, -3.0, 0.7), CHEST + Vector((0, 0, 0.35)), CHEST + Vector((0, 0, 0.35))),             # 9 orbit: win
    ((0.6, -4.0, 1.4), (1.2, -11.0, 5.5), CHEST + Vector((0, 0, 0.2)), CHEST + Vector((0, 0, 0.3))),               # 10 pull back: end card
]
for k, sh in enumerate(SHOTS):
    f0, f1 = CUT[k], CUT[k + 1] - 1
    if sh is None:
        for f in range(f0, f1 + 1):
            p = TRACK[f]; k_loc(cam, f, tuple(p + Vector((1.1, 1.5, 0.4))), 'LINEAR'); k_loc(tgt, f, tuple(p), 'LINEAR')
        k_loc(cam, f1, tuple(TRACK[f1] + Vector((1.1, 1.5, 0.4))), 'CONSTANT'); k_loc(tgt, f1, tuple(TRACK[f1]), 'CONSTANT')
        continue
    k_loc(cam, f0, sh[0], 'BEZIER'); k_loc(cam, f1, sh[1], 'CONSTANT'); k_loc(tgt, f0, tuple(sh[2]), 'BEZIER'); k_loc(tgt, f1, tuple(sh[3]), 'CONSTANT')
    s.timeline_markers.new(f'S{k + 1}', frame=f0)
s.timeline_markers.new('S8', frame=CUT[7])

# ---------- subtitles + end card: image planes on the camera ----------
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
    o.scale = (FW * dist / D, FH * dist / D, 1); o.data.materials.append(m); o.parent = cam; o.location = (0, 0, -dist)   # each overlay at its own depth
    for a in ('visible_shadow', 'visible_diffuse', 'visible_glossy', 'visible_transmission', 'visible_volume_scatter'):
        try: setattr(o, a, False)
        except Exception: pass
    f0, f1 = sec(t0), sec(t1)
    for fr, v in ((1, False), (f0, True), (f1, False)):
        if fr >= 1: o.hide_render = not v; o.keyframe_insert('hide_render', frame=fr); o.hide_viewport = not v; o.keyframe_insert('hide_viewport', frame=fr)
    for fc in kit._fcurves(o.animation_data.action):
        for kp in fc.keyframe_points: kp.interpolation = 'CONSTANT'
    return o
END_T = T['duration'] - 4.0
for i, c in enumerate(CAPS): overlay(f'Sub{i:02d}', c['file'], c['start'], c['end'] if c['end'] < T['duration'] - 0.05 else T['duration'] + 1)
overlay('EndCard', 'captions/endcard.png', END_T, T['duration'] + 1, dist=D * 1.03)   # behind the subtitles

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
print('SAVED reel.blend, frames', END, 'cuts', CUT)
