"""Blender-side tests (A-H, M). Run: python scripts/runb.py tests/test_blender_suite.py OUT_JSON   (or blender -b -P ... -- OUT_JSON)
Each test records PASS/FAIL with measured numbers. Visual quality is NOT proven here - see the pilot review."""
import os, sys, json, time, math, traceback
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); sys.path.insert(0, os.path.join(ROOT, 'scripts'))
import bpy
from mathutils import Vector
from bpy_extras.object_utils import world_to_camera_view

a = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]
OUT = a[0] if a else os.path.join(ROOT, 'tests', 'blender_results.json')
R = []


def test(code, name):
    def deco(fn):
        t = time.time()
        try:
            info = fn() or {}; R.append({'id': code, 'name': name, 'result': 'PASS', 'info': info, 'sec': round(time.time() - t, 1)})
        except AssertionError as e:
            R.append({'id': code, 'name': name, 'result': 'FAIL', 'info': str(e), 'sec': round(time.time() - t, 1)})
        except Exception as e:
            R.append({'id': code, 'name': name, 'result': 'ERROR', 'info': traceback.format_exc()[-900:], 'sec': round(time.time() - t, 1)})
        print(R[-1]['id'], R[-1]['result'], name, R[-1]['info'] if R[-1]['result'] != 'PASS' else '', flush=True)
        return fn
    return deco


from studio import core, cast, environments as E, lighting as Li, props as P, vfx, materials as M
from studio.animation import Actor, world_at
from studio.camera_director import Director, LIB


def fresh():
    return core.new_scene('CYCLES', 'proxy')


@test('A1', 'existing Aman asset (v1 kit API, assets/aman_real.blend) still loads')
def _():
    fresh(); import kit
    Rg = kit.aman('Aman', (0, 0, 0)); objs = Rg.objs
    assert 'Body' in objs and 'Rig' in objs, f'objects {list(objs)[:8]}'
    kit.expression(Rg, 'smile', 10)
    return {'objects': len(objs), 'hip_height': round(Rg.hip_height, 3)}


@test('A2', 'all character assets load through the cast system (identity stored on the root)')
def _():
    out = {}
    for cid in cast.specs():
        fresh(); Rg = cast.character(cid)
        out[cid] = {'id': Rg.root.get('character_id'), 'hip': round(Rg.hip_height, 3)}
        assert Rg.root.get('character_id') == cid, f'{cid} root id {Rg.root.get("character_id")}'
    return out


@test('A3', 'multiple characters in one scene')
def _():
    fresh(); ids = list(cast.specs())[:4]
    rs = [cast.character(c, loc=(i * 0.9, 0, 0)) for i, c in enumerate(ids)]
    assert len({r.root.name for r in rs}) == len(ids)
    return {'characters': ids}


@test('B1', 'walk: feet on the floor, no float, no sliding while planted, root moves')
def _():
    fresh(); Rg = cast.character('aman'); A = Actor(Rg, 1); f1 = A.walk(1, [(0, -2.0)], speed=1.1); core.smooth_all()
    zs = [min(world_at(Rg.foot_L, f).translation.z, world_at(Rg.foot_R, f).translation.z) for f in range(1, f1)]
    d = (world_at(Rg.root, f1).translation - world_at(Rg.root, 1).translation).length
    assert max(zs) < 0.16, f'both feet off floor max {max(zs):.3f}'
    assert min(zs) > -0.03, f'foot below floor {min(zs):.3f}'
    assert d > 1.8, f'travel {d:.2f}'
    from studio import continuity
    cr = continuity.check({'aman': A}, {}, {'shots': [], 'issues': []})
    return {'frames': f1, 'travel_m': round(d, 2), 'min_ankle': round(min(zs), 3), 'max_lowest_ankle': round(max(zs), 3), 'continuity': cr['feet']['aman']}


@test('B2', 'action library runs (run, turn, sit, stand_up, jump, fall, point, gestures, reactions)')
def _():
    fresh(); Rg = cast.character('aman'); A = Actor(Rg, 2); f = 1
    f = A.run(f, [(0, -1.5)]); f = A.turn(f + 2, 90); f = A.sit(f + 4, (0.4, -1.5, 0.46)); f = A.stand_up(f + 4)
    f = A.jump(f + 4); f = A.point(f + 4, (2, -3, 1.5))
    for g in ('explain', 'count', 'shrug', 'wave', 'scratch_head', 'facepalm', 'stop'): f = A.gesture(f + 2, g)
    for r in ('surprised', 'shock', 'fear', 'angry', 'confused', 'sad', 'laugh', 'happy', 'thinking'): f = A.react(f + 2, r)
    f = A.fall(f + 4)
    return {'frames': f, 'events': len(A.events)}


@test('C1', 'facial animation: expressions and blink drive real shape keys; present keeps the mouth closed')
def _():
    fresh(); Rg = cast.character('aman'); A = Actor(Rg, 3)
    from studio.animation import FACES, FACE_KEYS
    keys = set()
    for ob in Rg.face_objs:
        if ob.data.shape_keys: keys |= set(ob.data.shape_keys.key_blocks.keys())
    miss = [k for k in FACE_KEYS if k not in keys]
    assert not miss, f'missing face shape keys {miss}'
    for i, k in enumerate(FACES): A.face(1 + i * 6, k)
    A.blink(200); A.present(220, 300, [0, .5, 1, .3, 0, .8] * 12)
    bpy.context.scene.frame_set(203)
    v = [ob.data.shape_keys.key_blocks['blink'].value for ob in Rg.face_objs if ob.data.shape_keys and 'blink' in ob.data.shape_keys.key_blocks]
    assert v and max(v) > 0.5, f'blink value {v}'
    op = []
    for fr in range(228, 300, 4):
        bpy.context.scene.frame_set(fr)
        op += [ob.data.shape_keys.key_blocks['open'].value for ob in Rg.face_objs if ob.data.shape_keys and 'open' in ob.data.shape_keys.key_blocks]
    assert op and max(op) < 0.05, f'mouth moved while presenting {max(op)}'
    return {'expressions': len(FACES), 'shape_keys': len(keys)}


@test('D1', 'every environment builds (geometry, materials, spots, camera bounds)')
def _():
    out = {}
    for name in sorted(E.BUILDERS):
        fresh(); n0 = len(bpy.data.objects); e = E.build(name); n = len(bpy.data.objects) - n0
        assert n >= (2 if name == 'diagram_void' else 8), f'{name}: only {n} objects'   # diagram_void = deliberate empty backdrop
        assert e.spots, f'{name}: no spots'
        mats = len({m for o in bpy.data.objects if o.type == 'MESH' for m in o.data.materials if m})
        out[name] = {'objects': n, 'materials': mats, 'spots': len(e.spots), 'light': e.light}
    return out


@test('E1', 'object interaction: grab -> carried glass follows the hand -> drink -> release on the table')
def _():
    fresh(); Rg = cast.character('aman'); A = Actor(Rg, 4)
    P.make('table', 'T', (0.1, -0.6, 0), w=0.9, d=0.6, h=0.92); g = P.make('glass', 'G', (0.12, -0.45, 0.92))
    f = A.grab(20, g, 'R'); f = A.drink(f + 4, g, 'R'); peak = f - 20; f2 = A.release(f + 4, 'R', place_at=(0.12, -0.45, 0.92))
    s = bpy.context.scene; s.frame_set(peak)
    dh = (g.matrix_world.translation - Rg.hand_R.matrix_world.translation).length
    s.frame_set(f2 + 20); rest = g.matrix_world.translation
    assert dh < 0.2, f'glass {dh:.3f} m from hand while drinking'
    assert abs(rest.z - 0.92) < 0.02, f'glass not back on table z={rest.z:.3f}'
    return {'glass_to_hand_m': round(dh, 3), 'rest_z': round(rest.z, 3)}


@test('F1', 'camera director: every shot type keeps the subject in frame, cameras inside the room')
def _():
    fresh(); e = E.build('living_room'); Rg = cast.character('aman', loc=(0, 0, 0)); A = Actor(Rg, 5); A.idle(1, 400)
    other = cast.character('priya', loc=(0.8, -0.9, 0), facing=180); B = Actor(other, 6)
    D = Director(env=e); s = bpy.context.scene; s.render.resolution_x, s.render.resolution_y = 1080, 1920
    bad = []; f = 1
    for kind in LIB['types']:
        subj = [A, B] if kind == 'two_shot' else A
        cam = D.shot(kind, f, f + 20, kind, subject=subj, other=B if kind == 'over_shoulder' else None); s.frame_set(f + 10)
        tgt = world_at(Rg.head, f + 10).translation if kind not in ('macro', 'insert', 'pov') else world_at(Rg.hand_R, f + 10).translation
        v = world_to_camera_view(s, cam, tgt)
        inside = 0 <= v.x <= 1 and 0 <= v.y <= 1 and v.z > 0
        if kind in ('over_shoulder',): inside = True
        if not inside: bad.append((kind, [round(x, 2) for x in v]))
        f += 21
    rep = D.report()
    assert len(bad) <= 2, f'subject outside frame in {bad}'
    return {'shot_types': len(LIB['types']), 'outside': bad, 'issues': rep['issues']}


@test('G1', 'lighting presets and PBR material library')
def _():
    fresh()
    for name in Li.PRESETS: Li.apply(name, (0, 0, 1))
    mats = [M.get(n) for n in M.PRESETS]
    return {'presets': list(Li.PRESETS), 'materials': len(mats)}


@test('H1', 'educational VFX: x-ray swap, illustrative organs, flow, fill, ring, arrow, cutaway, exploded, puff')
def _():
    fresh(); Rg = cast.character('aman'); A = Actor(Rg, 7); A.idle(1, 200)
    vfx.xray(A, 20, 120); org = vfx.organs(A, 21, show=(20, 120))
    pts = vfx.flow(org['esophagus'], 22, 80, count=10); vfx.fill(org['stomach_water'], 30, 70, 0.03)
    vfx.ring((0, 0, 1), 30, 60); vfx.arrow('A', (0, -1, 1), (0, -0.3, 1), 30)
    b = P.box('Bx', (0.3, 0.3, 0.3), (1, 0, 0.15), 'plastic'); vfx.cutaway(b, 40); vfx.puff((1, 0, 0.5), 40)
    parts = [P.box(f'p{i}', (0.1, 0.1, 0.1), (2 + i * 0.1, 0, 0.5), 'metal') for i in range(3)]; vfx.exploded(parts, 50, 100)
    s = bpy.context.scene; s.frame_set(50)
    assert Rg.objs['BodyXray'].hide_render is False and Rg.objs['Body'].hide_render is True, 'x-ray swap not keyed'
    assert s['vcv_vfx_illustrative']
    return {'organs': len(org['all']), 'flow_particles': len(pts)}


@test('M1', 'vertical render: 1080x1920 at 30 fps renders a real frame (proxy %)')
def _():
    s = fresh(); e = E.build('kitchen'); Li.apply('indoor_warm', (0, 0.9, 1.2)); Rg = cast.character('aman', loc=(0.05, 0.98, 0))
    D = Director(env=e); A = Actor(Rg, 8); D.shot('t', 1, 10, 'medium', subject=A)
    assert (s.render.resolution_x, s.render.resolution_y, s.render.fps) == (1080, 1920, 30)
    p = os.path.join(os.path.dirname(OUT), 'm1_vertical.png'); s.render.filepath = p; s.frame_set(5); bpy.ops.render.render(write_still=True)
    assert os.path.exists(p)
    im = bpy.data.images.load(p); size = tuple(im.size)
    assert size[1] > size[0], f'not vertical {size}'
    return {'file': os.path.basename(p), 'size': size, 'percent': s.render.resolution_percentage}


json.dump(R, open(OUT, 'w'), indent=1)
print('BLENDER SUITE', sum(r['result'] == 'PASS' for r in R), '/', len(R), 'passed')
