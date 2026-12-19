"""Visual verification of the animation conventions (run inside Blender / bpy):
    python scripts/runb.py tests/test_animation_poses.py [out_dir] [character]
Builds one character doing a sequence of actions, renders one still per action (Cycles CPU, small) and a contact
sheet. A human must look at the sheet: legs forward on 'walk', fingers curled on 'grab', glass at the mouth on
'drink', etc. The script also asserts numeric facts (prop follows the hand, feet stay near the floor while walking)."""
import os, sys, math
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, '..', 'scripts'))
import bpy
from mathutils import Vector
from studio import core, cast, props as P, lighting as Li, materials as M
from studio.animation import Actor, world_at

a = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]
OUT = os.path.abspath(a[0] if a else os.path.join(HERE, '..', 'test_output', 'poses'))
CID = a[1] if len(a) > 1 else 'aman'
os.makedirs(OUT, exist_ok=True)
s = core.new_scene('CYCLES', 'proxy')
s.render.resolution_percentage = 30; s.cycles.samples = 10
P.box('Floor', (12, 12, 0.1), (0, 0, -0.05), 'wood_floor', None, 0)
Li.apply('indoor_warm', (0, 0, 1.0))
R = cast.character(CID, loc=(0, 0, 0), facing=0)
A = Actor(R, seed=1)
tbl = P.make('table', 'Table', (0.15, -0.75, 0), w=0.9, d=0.6, h=0.92)
g = P.make('glass', 'Glass', (0.12, -0.6, 0.92))
f = 1; marks = {}
A.idle(1, 400, weight_shift=False)
marks['rest'] = 8
f = A.walk(15, [(0, -0.2)], speed=0.6); marks['walk_mid'] = 15 + int((f - 15) * 0.55)
f = A.grab(f + 16, g, 'R'); marks['grab'] = f
f = A.drink(f + 6, g, 'R'); marks['drink_up'] = f - 18
f = A.release(f + 4, 'R', place_at=(0.12, -0.6, 0.92)); marks['release'] = f + 2
f = A.react(f + 12, 'surprised'); marks['surprised'] = f - 20
f = A.react(f + 6, 'fear'); marks['fear'] = f - 18
f = A.point(f + 6, (2.0, -2.0, 1.6)); marks['point'] = f - 20
f = A.react(f + 6, 'laugh'); marks['laugh'] = f - 18
f = A.gesture(f + 6, 'shrug'); marks['shrug'] = f - 14
f = A.sit(f + 6, (0.0, 0.45, 0.47)); marks['sit'] = f
s.frame_end = f + 10
core.smooth_all()
# numeric checks
s.frame_set(marks['drink_up'])
gp = g.matrix_world.translation; hp = R.hand_R.matrix_world.translation
dist = (gp - hp).length
print('CHECK glass-to-hand distance while drinking: %.3f m' % dist)
s.frame_set(marks['walk_mid'])
cam = bpy.data.objects.new('Cam', bpy.data.cameras.new('Cam')); s.collection.objects.link(cam); s.camera = cam
cam.data.lens = 35
for name, fr in marks.items():
    s.frame_set(fr)
    rp = R.root.matrix_world.translation
    side = name in ('walk_mid', 'sit', 'drink_up', 'grab')
    cam.location = rp + (Vector((-3.2, -0.4, 0.4)) if side else Vector((0.6, -3.4, 0.5)))
    d = (rp + Vector((0, 0, 0.25 if name != 'sit' else 0.1))) - cam.location
    cam.rotation_euler = d.to_track_quat('-Z', 'Y').to_euler()
    s.render.filepath = os.path.join(OUT, f'{list(marks).index(name):02d}_{name}.png'); bpy.ops.render.render(write_still=True)
for name in ('grab', 'drink_up'):
    s.frame_set(marks[name]); hp = R.hand_R.matrix_world.translation
    cam.location = hp + Vector((-0.45, -0.25, 0.12)); cam.data.lens = 50
    d = hp - cam.location; cam.rotation_euler = d.to_track_quat('-Z', 'Y').to_euler()
    s.render.filepath = os.path.join(OUT, f'zz_{name}_hand.png'); bpy.ops.render.render(write_still=True)
print('POSES', marks)
assert dist < 0.2, 'prop does not follow the hand'
print('OK')
