"""10 s sample: "Aman ne das rupaye ki shart lagai, ek sikke ke toss par, aur wo jeet gaya! Par us sikke mein ek raaz chhupa tha."
Shots 1-3: shorts grammar (fast cuts, bright one-colour studio). Shot 4: long-form grammar (lights die, the magic object
becomes the only light, rack focus from the coin to the face, slow push-in).
Builds the full animated scene from code and saves scene.blend next to this file.
  blender -b -P build_scene.py                  -> builds + saves scene.blend
  blender -b -P build_scene.py -- --still 40 70 120   -> also renders preview stills (review/)
"""
import bpy, sys, os, json, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import importlib, kit; importlib.reload(kit)
from kit import *

args = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
FONT = os.path.join(HERE, 'fonts', 'Mukta-ExtraBold.ttf')
T = json.load(open(os.path.join(HERE, 'timing.json'), encoding='utf-8'))
L = T['lines']
CUT2 = L[1]['start'] - 0.08          # picture changes just before its line
CUT3 = L[2]['start'] - 0.08
CUT4 = L[3]['start'] - 0.08
END = T['duration']
f1, f2, f3, f4, fend = 1, sec(CUT2), sec(CUT3), sec(CUT4), sec(END)

s = reset(res=(1080, 1920), samples=64)
s.frame_end = fend

# ---------- set ----------
cyclorama('#36a2e2')
world('#8fd0f2', 0.45)
studio_lights(center=(0, 0.4, 1.0))
table((0, 0, 0))
stool((0, 0.62, 0))
stool((0, -0.75, 0))           # empty stool for "the friend" side
V = aman('Aman', loc=(0, 0.56, 0.5), facing_deg=0, seated=True)   # the skill's one character


def arm(side, f, upper, fore, hand=(0, 0, 0)):
    pose_arm(V, side, f, upper, fore, hand)


def mir(v):          # mirror a direction for the other arm
    return (-v[0], v[1], v[2])


def rest(f):           # forearms resting on the table
    arm('R', f, (0.3, -0.4, -0.87), (-0.3, -0.95, -0.05)); arm('L', f, mir((0.3, -0.4, -0.87)), mir((-0.3, -0.95, -0.05)))


def show_coin(f):      # right hand up beside the face, holding the coin
    arm('R', f, (0.55, -0.35, -0.76), (-0.15, -0.4, 0.9), (0, 0, 0))


def flick(f):          # thumb flick: forearm snaps forward-up
    arm('R', f, (0.5, -0.6, -0.62), (-0.1, -0.75, 0.65), (-30, 0, 0))


def cheer(f, up=1.0):  # both fists up: upper arms out, forearms up
    u = (0.85, -0.15, 0.35 * up); fo = (0.1 * up, -0.15, 1.0)
    arm('R', f, u, fo); arm('L', f, mir(u), mir(fo))


def head(f, x=0, y=0, z=0):
    k_rot(V.head, f, (x, y, z))


def spine(f, x=0, y=0, z=0):
    k_rot(V.spine, f, (x, y, z))


# ---------- props ----------
coin_hand = coin('CoinHand', font=FONT); coin_hand.parent = V.hand_R
coin_hand.location = (0.0, -0.06, 0.07); coin_hand.rotation_euler = (math.radians(90), 0, 0)
coin_air = coin('CoinAir', font=FONT)
win = glow_text('Win', '₹20', font=FONT, size=0.13, strength=14)

# ---------- cameras ----------
tgt1 = empty('tgt1', (0, 0.62, 1.15)); cam1 = camera('Cam1_wide', lens=32, fstop=2.2, focus=V.head); aim(cam1, tgt1)
cam2 = camera('Cam2_coin', lens=70, fstop=1.4, focus=coin_air); aim(cam2, coin_air)
tgt3 = empty('tgt3', (0, 0.62, 1.3)); cam3 = camera('Cam3_hero', lens=24, fstop=2.0, focus=V.head); aim(cam3, tgt3)
shot(cam1, f1); shot(cam2, f2); shot(cam3, f3)
s.camera = cam1

# ===== SHOT 1: wide, slow push-in. "Aman ne | das rupaye ki | shart lagai"
k_loc(cam1, f1, (-1.45, -2.05, 1.42)); k_loc(cam1, f2 - 1, (-0.95, -1.5, 1.36))
k_loc(tgt1, f1, (0, 0.62, 1.12)); k_loc(tgt1, f2 - 1, (0.05, 0.6, 1.22))
rest(f1); spine(f1, 4, 0, 0); head(f1, 4, 0, -6); mouth(V, f1, 'smile')
k_show(coin_hand, f1, True); k_show(coin_air, f1, False); k_show(win, f1, False)
c_show = sec(L[0]['caps'][1]['start'])                # "das rupaye ki": coin comes up
rest(c_show - 6); show_coin(c_show + 4)
head(c_show - 4, 4, 0, -6); head(c_show + 6, -2, 10, 8)            # tilts toward the coin
spine(c_show + 6, 0, -4, 0)
blink(V, c_show - 10)
c_bet = sec(L[0]['caps'][2]['start'])                 # "shart lagai": sly nod
head(c_bet, 6, 10, 4); head(c_bet + 8, -4, 8, 6); blink(V, c_bet + 10)
show_coin(f2 - 4)

# ===== SHOT 2: macro coin flip, Aman soft behind. "ek sikke ke | toss par"
flick(f2 - 1); flick(f2); arm('R', f2 + 4, (0.45, -0.75, -0.45), (0.0, -0.6, 0.8), (-40, 0, 0))
k_show(coin_hand, f2, False); k_show(coin_air, f2, True)
start = (0.2, 0.32, 1.02); peak = (0.12, 0.18, 1.42); land = (0.08, 0.05, 0.77)
fp = f2 + int((f3 - f2) * 0.5); fl = f3 - 3
k_loc(coin_air, f2, start); k_loc(coin_air, fp, peak); k_loc(coin_air, fl, land); k_loc(coin_air, fend, land)
k_rot(coin_air, f2, (90, 0, 0), 'LINEAR'); k_rot(coin_air, fl, (360 * 3, 0, 25), 'LINEAR'); k_rot(coin_air, fend, (360 * 3, 0, 25))
head(f2, -14, 0, 4); head(fp, -26, 0, 0); head(f3 - 1, -6, 0, 0)
mouth(V, f2, 'open'); spine(f2, -4, 0, 0)
expression(V, 'neutral', f2 - 2); expression(V, 'surprised', f2)
k_loc(cam2, f2, (0.55, -0.95, 1.05)); k_loc(cam2, f3 - 1, (0.42, -0.9, 1.12))

# ===== SHOT 3: low-angle hero, fists up, glowing win number. "aur wo | jeet gaya!"
rest(f3); head(f3, 8, 0, 0); mouth(V, f3, 'smile'); spine(f3, 6, 0, 0)
f_win = sec(L[2]['caps'][1]['start'])
rest(f_win - 5); cheer(f_win + 4, 1.12); cheer(f_win + 8, 1.0); cheer(f4 - 1, 0.97)
spine(f_win - 5, 8, 0, 0); spine(f_win + 4, -10, 0, 0); spine(f4 - 1, -8, 0, 4)
head(f_win - 5, 10, 0, 0); head(f_win + 4, -14, 0, 0); head(f4 - 1, -12, 0, -6)
mouth(V, f_win, 'open')
expression(V, 'neutral', f_win - 1); expression(V, 'happy', f_win + 3)
blink(V, f3 + 4)
k_loc(cam3, f3, (0.5, -0.9, 1.0)); k_loc(cam3, f4 - 1, (0.3, -0.72, 1.03))
k_loc(tgt3, f3, (0, 0.62, 1.2)); k_loc(tgt3, f4 - 1, (0, 0.62, 1.26))
# glowing number pops in with overshoot, faces the camera
tc = win.constraints.new('TRACK_TO'); tc.target = cam3; tc.track_axis = 'TRACK_Z'; tc.up_axis = 'UP_Y'
win.location = (-0.2, 0.12, 1.38)
k_show(win, f_win - 1, False); k_show(win, f_win, True)
k_scale(win, f_win, (0.01, 0.01, 0.01)); k_scale(win, f_win + 4, (1.25, 1.25, 1.25)); k_scale(win, f_win + 8, (1, 1, 1))
k_loc(win, f_win, (-0.2, 0.12, 1.32)); k_loc(win, f4 - 1, (-0.2, 0.12, 1.4))

# ===== SHOT 4 (long-form grammar): lights die, the coin glows, rack focus coin -> face. "par us sikke mein | ek raaz | chhupa tha..."
k_show(win, f4, False)
rest(f4); spine(f4, 6, 0, 0); head(f4, 16, 0, -4); mouth(V, f4, 'smile')
f_raaz = sec(L[3]['caps'][1]['start']); f_chh = sec(L[3]['caps'][2]['start'])
head(f_raaz - 6, 18, 0, -4); head(f_raaz + 6, 10, 0, 6); head(fend, 8, 0, 8)
spine(f_raaz + 6, 2, 0, 0); spine(fend, -2, 0, 0)
mouth(V, f_raaz + 2, 'open')
expression(V, 'neutral', f4); expression(V, 'neutral', f_raaz); expression(V, 'surprised', f_raaz + 4)
blink(V, f4 + 6)
for e in (V.eye_L, V.eye_R):
    k_rot(e, f4 - 1, (0, 0, 0)); k_rot(e, f4, (22, 0, 0)); k_rot(e, f_raaz + 4, (14, 0, 0)); k_rot(e, fend, (16, 0, 0))
# light change: studio fades to near dark, coin becomes the light source
for nm in ('Key', 'Rim', 'Fill'):
    ld = bpy.data.objects[nm].data; full = ld.energy
    ld.keyframe_insert('energy', frame=f4 + 2); ld.energy = full * 0.1; ld.keyframe_insert('energy', frame=f_raaz)
bg = s.world.node_tree.nodes['Background'].inputs[1]
bg.keyframe_insert('default_value', frame=f4 + 2); bg.default_value = 0.06; bg.keyframe_insert('default_value', frame=f_raaz)
cm = bpy.data.materials['coin'].node_tree.nodes['Principled BSDF']
cm.inputs['Emission Color'].default_value = hex_lin('#ff6a1a')
cm.inputs['Emission Strength'].default_value = 0.0; cm.inputs['Emission Strength'].keyframe_insert('default_value', frame=f4 + 4)
cm.inputs['Emission Strength'].default_value = 7.0; cm.inputs['Emission Strength'].keyframe_insert('default_value', frame=f_raaz + 4)
pl = bpy.data.lights.new('CoinGlow', 'POINT'); pl.color = (1.0, 0.42, 0.12); pl.shadow_soft_size = 0.06
po = bpy.data.objects.new('CoinGlow', pl); s.collection.objects.link(po); po.location = (land[0], land[1] + 0.02, land[2] + 0.12)
pl.energy = 0.0; pl.keyframe_insert('energy', frame=f4 + 4); pl.energy = 9.0; pl.keyframe_insert('energy', frame=f_raaz + 4)
pl.energy = 11.0; pl.keyframe_insert('energy', frame=fend)
# camera: low, coin big in the foreground, Aman behind; rack focus on "ek raaz"
tgt4 = empty('tgt4', (0.04, 0.35, 1.08)); cam4 = camera('Cam4_secret', lens=35, fstop=1.6); aim(cam4, tgt4); shot(cam4, f4)
cam4.data.dof.focus_object = None
k_loc(cam4, f4, (0.12, -0.58, 0.93)); k_loc(cam4, fend, (0.1, -0.44, 0.96))
k_loc(tgt4, f4, (0.06, 0.3, 0.97)); k_loc(tgt4, fend, (0.05, 0.33, 1.0))
dd = cam4.data.dof
dd.focus_distance = 0.64; dd.keyframe_insert('focus_distance', frame=f4); dd.keyframe_insert('focus_distance', frame=f_raaz - 3)
dd.focus_distance = 1.12; dd.keyframe_insert('focus_distance', frame=f_raaz + 7); dd.focus_distance = 1.0; dd.keyframe_insert('focus_distance', frame=fend)

ease_all()
s.frame_set(1)
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(HERE, 'scene.blend'))
try:
    bpy.ops.file.pack_all(); bpy.ops.wm.save_mainfile()   # fonts inside the .blend, so it opens on any PC
except Exception as e:
    print('pack failed', e)
print('SAVED scene.blend  frames', s.frame_start, '-', s.frame_end, ' cuts', f2, f3)

if '--still' in args:
    s.render.resolution_percentage = int(os.environ.get('PCT', '40')); s.cycles.samples = int(os.environ.get('SPP', '16'))
    os.makedirs(os.path.join(HERE, 'review'), exist_ok=True)
    for fr in [int(a) for a in args[args.index('--still') + 1:]]:
        s.frame_set(fr); s.render.filepath = os.path.join(HERE, 'review', f'f{fr:04d}.png')
        bpy.ops.render.render(write_still=True)
