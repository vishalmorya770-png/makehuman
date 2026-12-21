"""PILOT (Mode A, educational): "Paani peene ke baad kahan jaata hai?" - 14.4 s, 7 shots, kitchen, Aman.
    python scripts/runb.py projects/pilot_water/build_scene.py [preview|standard|proxy] [stills]
Reads timing.json (voice2.py), writes scene.blend, shotlist.json, overlays_3d.json (screen anchors for post labels),
and with 'stills' renders one frame per shot into stills/ for the contact sheet (human review before the full render)."""
import os, sys, json, math
P_DIR = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(P_DIR, '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'scripts'))
import bpy
from mathutils import Vector
from studio import core, cast, environments as E, lighting as Li, vfx
from studio.animation import Actor, world_at
from studio.camera_director import Director

args = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]
QUALITY = args[0] if args else 'preview'
STILLS = 'stills' in args
ENGINE = os.environ.get('VCV_ENGINE', 'CYCLES')
T = json.load(open(os.path.join(P_DIR, 'timing.json'), encoding='utf-8'))
FPS = 30
fr = lambda t: int(round(t * FPS)) + 1
END = fr(T['duration'])

s = core.new_scene(ENGINE, QUALITY, fps=FPS)
s.frame_start, s.frame_end = 1, END
env = E.build('kitchen')
Li.apply(env.light, (0.05, 0.95, 1.3))

# --- cast & props -------------------------------------------------------------------------------
aman = cast.character('aman', loc=(0.05, 0.98, 0), facing=0)
A = Actor(aman, seed=7)
g = env.props['Glass']; g.location = (0.17, 0.57, 0.92)
GLASS_HOME = (0.17, 0.57, 0.92)

# --- performance (timed to the narration) -------------------------------------------------------
L = T['lines']
A.idle(1, END, energy=0.8, weight_shift=False)
A.blinks(1, END)
A.face(1, 'neutral')
A.look(8, target=(0.17, 0.57, 0.95), dur=10)                 # notices the glass
f = A.grab(28, g, 'R')                                       # "socho..."  grab ~ f26
A.look(f, yaw=0, pitch=0, dur=8)
f_drink = f + 4
f = A.drink(f_drink, g, 'R', dur=50)                         # "...ek glass paani piya" (peak ~ 2.6 s)
DRINK_PEAK = f_drink + 14 + 22
f_release = f + 2
f = A.release(f_release, 'R', place_at=GLASS_HOME)
# "par ye paani jaata kahaan hai?" - looks down at his own belly, puzzled
f_q = max(f + 2, fr(L[1]['start']) - 4)
A.face(f_q, 'confused', 0.9)
A.look(f_q, pitch=45, yaw=-6, dur=10)
A.k('spine', f_q + 10, rot=(12, 0, 0))
# x-ray section (line 3) - he stands still, looking ahead
f_x0 = fr(L[2]['start']) - 2
A.look(f_x0 - 6, yaw=0, pitch=0, dur=6); A.k('spine', f_x0 - 2, rot=(0, 0, 0)); A.face(f_x0 - 6, 'neutral')
f_x1 = fr(L[3]['start']) - 3
# twist (line 4): surprised -> big smile
f_r = fr(L[3]['start']) + 1
A.react(f_r, 'surprised', 0.8, settle=22)
f_l = fr(L[3]['start'] + 1.9)
A.react(f_l, 'laugh', 0.7)
A.face(END - 12, 'happy', 0.8)

# --- VFX: x-ray body + illustrative digestive path --------------------------------------------
vfx.xray(A, f_x0, f_x1)
org = vfx.organs(A, f_x0 + 2, show=(f_x0, f_x1))
x_mid = (f_x0 + f_x1) // 2
vfx.flow(org['esophagus'], f_x0 + 2, f_x0 + 40, count=26, color='#8ff0ff', size=0.0065, travel=16, stagger=0.55, seed=1)
vfx.fill(org['stomach_water'], f_x0 + 18, f_x0 + 52, to=0.032 * aman.hip_height / 0.95)
vfx.flow(org['intestine'], x_mid - 14, f_x1 - 6, count=30, color='#8ff0ff', size=0.006, travel=34, stagger=0.5, seed=2)
for i, v in enumerate(org['vessels']):
    vfx.flow(v, x_mid + 4 + i * 2, f_x1, count=14, color='#bff6ff', size=0.005, travel=16, stagger=0.6, seed=10 + i)

for ob in bpy.data.objects:
    if ob.type == 'LIGHT':
        e = ob.data.energy
        for fr_, k in ((1, 1.0), (f_x0 - 1, 1.0), (f_x0, 0.22), (f_x1 - 1, 0.22), (f_x1, 1.0)):
            ob.data.energy = e * k; ob.data.keyframe_insert('energy', frame=fr_)
        for fc in core.fcurves(ob.data):
            for kp in fc.keyframe_points: kp.interpolation = 'CONSTANT'
wb = s.world.node_tree.nodes.get('Background') if s.world and s.world.use_nodes else None
if wb:
    st = wb.inputs['Strength'].default_value
    for fr_, k in ((1, 1.0), (f_x0, 0.25), (f_x1, 1.0)):
        wb.inputs['Strength'].default_value = st * k; wb.inputs['Strength'].keyframe_insert('default_value', frame=fr_)
    for fc in core.fcurves(s.world.node_tree):
        for kp in fc.keyframe_points: kp.interpolation = 'CONSTANT'

# --- camera: 7 shots ------------------------------------------------------------------------------
D = Director(env=env)
c1 = fr(1.55); c2 = fr(L[1]['start']) - 3; c3 = f_x0; c4 = fr(7.35); c5 = f_x1; c6 = fr(L[3]['start'] + 1.85)
D.shot('s01_wide', 1, c1 - 1, 'wide', subject=A, az=30, dist=2.1, h=1.5, aim='chest', lens=28, move='push_in')
D.shot('s02_drink', c1, c2 - 1, 'close_up', subject=A, az=-62, dist=0.95, h='aim+0.03', aim='head', lens=50, fstop=2.0, move='push_in_slow')
D.shot('s03_question', c2, c3 - 1, 'medium', subject=A, az=22, dist=1.35, h='aim+0.2', aim='chest', lens=40, move='push_in')
D.shot('s04_xray_body', c3, c4 - 1, 'close_up', subject=A, az=10, dist=1.05, h='aim+0.12', aim='chest', lens=45, fstop=4.0, move='push_in_slow')
D.shot('s05_xray_abdomen', c4, c5 - 1, 'demonstration', subject=A, az=-18, dist=0.95, h='aim+0.1', aim='chest', lens=45, fstop=4.0,
       move='orbit_slow', orbit=14, keys=8)
D.shot('s06_reaction', c5, c6 - 1, 'reaction', subject=A, az=14, dist=0.85, lens=50, move='push_in_fast', keys=6)
D.shot('s07_payoff', c6, END, 'medium', subject=A, az=-28, dist=1.25, h='aim+0.3', aim='chest', lens=32, move='pull_out')
rep = D.report(os.path.join(P_DIR, 'shotlist.json'))
print('EVENTS', A.events[:12])
print('SHOTS', [(x['name'], x['f0'], x['f1']) for x in rep['shots']], 'mean', rep['mean_shot_s'], 'issues', rep['issues'])

core.smooth_all()

# --- 2D anchors for post (labels follow the 3D organs) ------------------------------------------
cam = lambda n: bpy.data.objects['CAM_' + n]
anchors = {
    'stomach': vfx.screen_xy(cam('s04_xray_body'), org['stomach'].matrix_world.translation, (c3 + c4) // 2),
    'blood': vfx.screen_xy(cam('s05_xray_abdomen'), org['heart'].matrix_world.translation, (c4 + c5) // 2),
}
ov = {'fps': FPS, 'anchors': anchors, 'shots': [(x['f0'] - 1) / FPS for x in rep['shots']],
      'xray': [(f_x0 - 1) / FPS, (f_x1 - 1) / FPS], 's04': [(c3 - 1) / FPS, (c4 - 1) / FPS], 's05': [(c4 - 1) / FPS, (c5 - 1) / FPS]}
json.dump(ov, open(os.path.join(P_DIR, 'overlays_3d.json'), 'w'), indent=1)
print('ANCHORS', anchors)

s.render.filepath = os.path.join(P_DIR, 'frames', '')
s.render.image_settings.file_format = 'PNG'
core.save(os.path.join(P_DIR, 'scene.blend'), pack=False)

if STILLS:
    os.makedirs(os.path.join(P_DIR, 'stills'), exist_ok=True)
    for x in rep['shots']:
        for k, ff in (('a', x['f0'] + 2), ('b', (x['f0'] + x['f1']) // 2)):
            s.frame_set(ff)
            for m in sorted(s.timeline_markers, key=lambda m: m.frame):
                if m.frame <= ff: s.camera = m.camera
            s.render.filepath = os.path.join(P_DIR, 'stills', f"{x['name']}_{k}_{ff:04d}.png")
            bpy.ops.render.render(write_still=True)
    print('STILLS done')
