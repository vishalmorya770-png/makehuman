"""Storyboard executor (runs inside Blender): storyboard.json + timeline.json -> scene.blend (+ anchors.json, shotlist.json,
continuity_report.json, optional contact-sheet stills).

    python scripts/runb.py scripts/studio/executor.py projects/X/storyboard.json [--quality preview] [--engine CYCLES] [--stills]

Every scene's actions/expressions/vfx/sfx times are seconds from the scene start (timeline.json holds the real starts,
fitted to the narration by storyboard.py timeline). Nothing here is guessed silently: an unknown action, prop or
character raises an error that names it.
"""
import os, sys, json, math
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, '..'))
import bpy
from mathutils import Vector
from studio import core, cast as CAST, environments as E, lighting as Li, props as PR, vfx as VFX, continuity, mechanisms as MK
from studio.animation import Actor
from studio.camera_director import Director


def run(sb_path, quality=None, engine=None, stills=False):
    d = os.path.dirname(os.path.abspath(sb_path))
    sb = json.load(open(sb_path, encoding='utf-8')); TL = json.load(open(os.path.join(d, 'timeline.json')))
    P = sb['project']; fps = P.get('fps', 30)
    scene_t = {s['id']: s for s in TL['scenes']}
    F = lambda sid, t=0.0: scene_t[sid]['f0'] + int(round(t * fps))
    END = int(round(TL['duration'] * fps)) + 1
    s = core.new_scene(engine or os.environ.get('VCV_ENGINE') or P.get('engine', 'EEVEE'), quality or P.get('quality', 'preview'),
                       res=tuple(P.get('resolution', (1080, 1920))), fps=fps)
    s.frame_start, s.frame_end = 1, END
    envd = sb['environment']; env = E.build(envd['name'], **envd.get('kwargs', {}))
    # --- props
    props = {}
    for p in sb.get('props', []):
        if p.get('use'):
            if p['use'] not in env.props: raise KeyError(f'prop "{p["use"]}" is not in environment {env.name}: {sorted(env.props)}')
            ob = env.props[p['use']]
        else:
            ob = PR.make(p['make'], p['id'], tuple(p.get('loc', (0, 0, 0))), **p.get('params', {}))
        if p.get('loc'): ob.location = p['loc']
        if 'rot_z' in p: ob.rotation_euler.z = math.radians(p['rot_z'])
        if 'rot' in p: ob.rotation_euler = tuple(math.radians(v) for v in p['rot'])
        if 'scale' in p: ob.scale = (p['scale'],) * 3
        props[p['id']] = ob
    home = {k: tuple(v.location) for k, v in props.items()}
    # --- cast
    actors = {}
    for c in sb['cast']:
        loc, fac = (env.spots[c['spot']] if c.get('spot') else (tuple(c.get('loc', (0, 0, 0))), c.get('facing', 0)))
        if 'facing' in c: fac = c['facing']
        if 'loc' in c: loc = tuple(c['loc'])
        R = CAST.character(c.get('character', c['id']), name=c.get('name'), loc=loc, facing=fac, seated=c.get('seated', False), colors=c.get('colors'))
        A = Actor(R, seed=len(actors) + 3); actors[c['id']] = A
        moves = {a.get('do') for sc in sb.get('scenes', []) for a in sc.get('actions', []) if a.get('actor') == c['id']}
        still = not moves & {'walk', 'run', 'sit', 'stand_up', 'jump', 'fall', 'lie_flat', 'place', 'turn'}
        # relaxed stance + arm sway only for actors that stay on their spot (their keys would fight a walk cycle)
        A.idle(1, END, energy=0.8, weight_shift=False, stance=still, arms=still); A.face(1, 'neutral')   # idle blinks too
    tgt = envd.get('light_target') or list(next(iter(actors.values())).root_at(1)[0] + Vector((0, 0, 0.35)))
    Li.apply(envd.get('lighting') or env.light, tuple(tgt))

    def sub(x):
        """'lock.keypin2' -> the interaction-point empty of a prop"""
        if isinstance(x, str) and '.' in x and x.split('.', 1)[0] in props:
            ob = bpy.data.objects.get(props[x.split('.', 1)[0]].name + '.' + x.split('.', 1)[1])
            if ob is None: raise KeyError(f'prop point "{x}" does not exist')
            return ob
        return None

    def point_of(x, f=1):
        if isinstance(x, (list, tuple)): return Vector(x)
        if sub(x) is not None:
            bpy.context.scene.frame_set(f); return sub(x).matrix_world.translation.copy()
        if x in props:
            g = bpy.data.objects.get(props[x].name + '.grip'); return (g or props[x]).matrix_world.translation.copy()
        if x in actors: return actors[x].mouth_point(f)
        raise KeyError(f'unknown target "{x}"')

    # --- performance, in time order
    evs = []
    for sc in sb['scenes']:
        for a in sc.get('actions', []): evs.append((F(sc['id'], a.get('at', 0)), 'action', sc, a))
        for x in sc.get('expressions', []): evs.append((F(sc['id'], x.get('at', 0)), 'face', sc, x))
    evs.sort(key=lambda e: e[0])
    for f, kind, sc, a in evs:
        if kind == 'face':
            actors[a['actor']].face(f, a['face'], a.get('amount', 1.0)); continue
        A = actors[a['actor']]; g = a.get('args', {}); do = a['do']
        if do == 'grab': A.grab(f, props[g['prop']], g.get('side', 'R'), reach_frames=g.get('reach_frames', 12))
        elif do == 'release':
            pa = g.get('place_at'); pa = home[g['prop']] if pa == 'home' else pa
            A.release(f, g.get('side', 'R'), place_at=tuple(pa) if pa else None)
        elif do == 'drink': A.drink(f, props[g['prop']] if g.get('prop') else None, g.get('side', 'R'), dur=int(g.get('dur', 1.6) * fps))
        elif do == 'eat': A.eat(f, g.get('side', 'R'), g.get('bites', 2))
        elif do == 'look':
            t = g.get('target'); A.look(f, target=point_of(t, f) if t is not None else None, yaw=g.get('yaw'), pitch=g.get('pitch'), dur=g.get('dur', 8))
        elif do == 'react': A.react(f, g.get('kind', 'surprised'), g.get('intensity', 1.0), g.get('settle', 30))
        elif do == 'gesture': A.gesture(f, g.get('kind', 'explain'), g.get('side', 'R'), g.get('dur', 20))
        elif do == 'point': A.point(f, point_of(g['target'], f), g.get('side'), g.get('hold', 24))
        elif do in ('walk', 'run'): getattr(A, do)(f, [tuple(p) for p in g['path']], g.get('speed', 1.15), end_facing=g.get('end_facing'))
        elif do == 'turn': A.turn(f, g['to'], g.get('dur', 12))
        elif do == 'sit': A.sit(f, tuple(g['seat']), dur=g.get('dur', 26))
        elif do == 'stand_up': A.stand_up(f, dur=g.get('dur', 26))
        elif do == 'jump': A.jump(f, g.get('height', 0.35), g.get('forward', 0.0))
        elif do == 'fall': A.fall(f, g.get('direction', 'back'), g.get('dur', 20))
        elif do == 'lie_flat': A.lie_flat(f, dur=g.get('dur', 30))
        elif do == 'open_door': A.open_door(f, props[g['prop']], g.get('side', 'R'), g.get('angle', 85))
        elif do == 'press': A.press(f, point_of(g['target'], f), g.get('side', 'R'))
        elif do in ('present', 'lipsync', 'talk'):
            # The narrator does all the talking: characters never lip-sync. 'present' = body language that follows
            # the narration (nods, brows, hand beats, closed mouth). 'lipsync'/'talk' in old storyboards mean the same.
            busy = {'gesture', 'mocap', 'point', 'grab', 'drink', 'eat', 'press', 'open_door', 'react'}
            own = [b for b in sc.get('actions', []) if b.get('actor') == a['actor'] and b['do'] in busy]
            hands = g.get('hands', not own)
            env, f0, f1 = None, f, f + int(g.get('dur', 2.0) * fps)
            if g.get('line') is not None and os.path.exists(os.path.join(d, 'lipsync.json')):
                LS = json.load(open(os.path.join(d, 'lipsync.json'))); LS = LS.get('lines', LS)
                ln = LS.get(str(g['line']))
                if ln:
                    f0 = ln.get('start_frame', f) + g.get('offset', 0); env = ln.get('open')
                    f1 = ln.get('end_frame', f0 + len(env or []))
            A.present(f0, f1, env, g.get('energy', 1.0), hands, g.get('face', 'explaining'))
        elif do == 'pose': A.k(g['pivot'], f, rot=tuple(g['rot']))
        elif do == 'arms_rest': A.arms_rest(f, g.get('side', 'LR'))
        elif do == 'mocap': A.mocap(f, g['clip'], g.get('amount', 1.0), int(g['dur'] * fps) if g.get('dur') else None,
                                    g.get('speed', 1.0), g.get('mirror', False), g.get('arms', 'LR'), g.get('body', True))
        elif do == 'place': A.place(f, tuple(g['xy']), g.get('facing'))
        elif do == 'blink': A.blink(f)
        elif do == 'idle': pass
        else: raise KeyError(f'action "{do}" not implemented')

    # --- mechanisms (locks): events in time order, pin heights baked per frame from the key geometry
    mech = {}
    def ctl(lock, key=None):
        if lock not in mech: mech[lock] = MK.controller(props[lock], props.get(key) if key else None)
        return mech[lock]
    mev = sorted(((F(sc['id'], m.get('at', 0)), sc, m) for sc in sb['scenes'] for m in sc.get('mechanisms', [])), key=lambda e: e[0])
    for f, sc, m in mev:
        do = m['do']; c = ctl(m['lock'], m.get('key')); f1 = f + max(1, int(round(m.get('dur', 1.0) * fps)))
        if isinstance(c, MK.PinTumbler):
            if do == 'insert': c.move(props[m['key']], f, f1, 0.0)
            elif do == 'withdraw': c.move(props[m['key']], f, f1, MK.OUT)
            elif do == 'turn': c.turns.append((f, f1, m.get('angle', 90)))
            elif do == 'shear_glow': c.glows.append((f, F(sc['id'], m['until']) if 'until' in m else scene_t[sc['id']]['f1'], m.get('strength', 8.0)))
            else: raise KeyError(f'{sc["id"]}: pin_tumbler has no mechanism action "{do}"')
        elif isinstance(c, MK.WoodenLock):
            if do == 'drop_pins': c.drop_pins(f)
            elif do in ('insert', 'lift', 'slide'): getattr(c, do)(f, f1)
            else: raise KeyError(f'{sc["id"]}: wooden_lock has no mechanism action "{do}"')
        elif isinstance(c, MK.Padlock):
            if do in ('insert', 'turn'): getattr(c, do)(f, f1)
            else: raise KeyError(f'{sc["id"]}: padlock has no mechanism action "{do}"')
    mrep = {}
    for lid, c in mech.items():
        if isinstance(c, MK.PinTumbler): mrep[lid] = c.bake(1, END)
    json.dump(mrep, open(os.path.join(d, 'mechanism_report.json'), 'w'), indent=1)
    for lid, lg in mrep.items():
        for e in lg: print('MECH', lid, 'frame', e['frame'], 'turn->', e['turn_to'], 'OPENED' if e['opened'] else 'JAMMED', e['pin_gap_offsets_m'])

    # --- VFX: merge contiguous x-ray / organ scenes into one interval per actor
    order = [sc['id'] for sc in sb['scenes']]
    def intervals(kind):
        out = {}
        for sc in sb['scenes']:
            for v in sc.get('vfx', []):
                if v['type'] == kind: out.setdefault(v['actor'], []).append(order.index(sc['id']))
        res = {}
        for actor, idx in out.items():
            idx = sorted(set(idx)); runs = [[idx[0], idx[0]]]
            for i in idx[1:]:
                if i == runs[-1][1] + 1: runs[-1][1] = i
                else: runs.append([i, i])
            res[actor] = [(scene_t[order[a]]['f0'], scene_t[order[b]]['f1'] + 1) for a, b in runs]
        return res
    xr = intervals('xray'); organs = {}
    for actor, runs in xr.items():
        for f0, f1 in runs: VFX.xray(actors[actor], f0, f1)
    for actor, runs in intervals('organs').items():
        f0, f1 = runs[0][0], runs[-1][1]
        organs[actor] = VFX.organs(actors[actor], f0 + 1, show=(f0, f1))
    def org_obj(name):
        for o in organs.values():
            if name in o: return o[name]
        raise KeyError(f'no organ/vfx object "{name}" (have: {sorted(next(iter(organs.values())).keys()) if organs else "none"})')
    for sc in sb['scenes']:
        sid = sc['id']
        for v in sc.get('vfx', []):
            t = v['type']; f0 = F(sid, v.get('at', 0)); f1 = F(sid, v['until']) if 'until' in v else scene_t[sid]['f1']
            if t == 'flow':
                paths = org_obj(v['path']); paths = paths if isinstance(paths, list) else [paths]
                for i, pth in enumerate(paths):
                    VFX.flow(pth, f0 + i * 2, f1, count=v.get('count', 20), color=v.get('color', '#8ff0ff'), size=v.get('size', 0.006),
                             travel=int(v['travel'] * fps) if 'travel' in v else None, stagger=v.get('stagger', 0.55), seed=hash(sid) % 100 + i)
            elif t == 'fill':
                ob = org_obj(v['target']); VFX.fill(ob, f0, f1, to=v.get('to', 0.032))
            elif t == 'ring': VFX.ring(point_of(v['target'], f0) if not isinstance(v['target'], str) or v['target'] in props or v['target'] in actors or sub(v['target']) is not None else org_obj(v['target']).matrix_world.translation, f0, f1, v.get('color', '#ffd23f'), v.get('r', 0.08), normal=v.get('normal'))
            elif t == 'arrow': VFX.arrow(f'ARW_{sid}', point_of(v['from'], f0), point_of(v['to'], f0), f0, f1, v.get('color', '#ffd23f'))
            elif t == 'puff': VFX.puff(point_of(v['at_point'], f0), f0, v.get('count', 14), v.get('color', '#d9d9d9'))
            elif t == 'cutaway': VFX.cutaway(props[v['target']], f0, f1)
            elif t in ('xray', 'organs'): pass
            else: raise KeyError(f'vfx "{t}" not implemented in executor')

    # --- lighting changes per scene (dim for x-ray inserts, flashes)
    dims = [(scene_t[sc['id']]['f0'], scene_t[sc['id']]['f1'] + 1, sc['lighting']['dim']) for sc in sb['scenes'] if sc.get('lighting', {}).get('dim')]
    if dims:
        for ob in bpy.data.objects:
            if ob.type != 'LIGHT': continue
            e0 = ob.data.energy; ob.data.keyframe_insert('energy', frame=1)
            for f0, f1, k in dims:
                ob.data.energy = e0 * k; ob.data.keyframe_insert('energy', frame=f0)
                ob.data.energy = e0; ob.data.keyframe_insert('energy', frame=f1)
            for fc in core.fcurves(ob.data):
                for kp in fc.keyframe_points: kp.interpolation = 'CONSTANT'
        # emissive set dressing (ceiling panels, screens, window sky) dims too - but not the VFX glow materials
        for m in bpy.data.materials:
            if not m.node_tree or m.name.split('_')[0] in ('XRAY', 'FLOW', 'RING', 'ARROW', 'PUFF', 'CUT', 'VFX'): continue
            for n in m.node_tree.nodes:
                sock = n.inputs.get('Emission Strength') if n.type == 'BSDF_PRINCIPLED' else (n.inputs.get('Strength') if n.type == 'EMISSION' else None)
                if sock is None or sock.default_value <= 0: continue
                v0 = sock.default_value; sock.keyframe_insert('default_value', frame=1)
                for f0, f1, k in dims:
                    sock.default_value = v0 * k; sock.keyframe_insert('default_value', frame=f0)
                    sock.default_value = v0; sock.keyframe_insert('default_value', frame=f1)
                for fc in core.fcurves(m.node_tree):
                    for kp in fc.keyframe_points: kp.interpolation = 'CONSTANT'
        wb = s.world.node_tree.nodes.get('Background') if s.world and s.world.use_nodes else None
        if wb:
            st = wb.inputs['Strength'].default_value; wb.inputs['Strength'].keyframe_insert('default_value', frame=1)
            for f0, f1, k in dims:
                wb.inputs['Strength'].default_value = st * max(k, 0.2); wb.inputs['Strength'].keyframe_insert('default_value', frame=f0)
                wb.inputs['Strength'].default_value = st; wb.inputs['Strength'].keyframe_insert('default_value', frame=f1)
            for fc in core.fcurves(s.world.node_tree):
                for kp in fc.keyframe_points: kp.interpolation = 'CONSTANT'

    # --- cameras
    D = Director(env=env)
    def subj(x):
        if isinstance(x, list): return [subj(y) for y in x]
        if x in actors: return actors[x]
        if x in props: return props[x]
        if sub(x) is not None: return sub(x)
        return Vector(x) if isinstance(x, (list, tuple)) else next(iter(actors.values()))
    for sc in sb['scenes']:
        c = dict(sc['camera']); shot = c.pop('shot'); sj = subj(c.pop('subject', next(iter(actors))))
        t = scene_t[sc['id']]
        D.shot(sc['id'], t['f0'], max(t['f0'] + 1, t['f1']), shot, subject=sj, **c)
    rep = D.report(os.path.join(d, 'shotlist.json'))
    core.smooth_all()
    if P.get('alive', True):           # Blender F-curve Noise/Generator modifiers: moving holds, eye micro-moves, breathing
        for A in actors.values():
            A.alive(1, END, P.get('alive_amount', 1.0))

    # --- 2D anchors for post labels
    anchors = {}
    for sc in sb['scenes']:
        for o in sc.get('overlays', []):
            if o.get('kind') == 'label' and o.get('anchor_vfx'):
                t = scene_t[sc['id']]; fm = (t['f0'] + t['f1']) // 2; name = o['anchor_vfx']
                ob = props.get(name) or sub(name) or org_obj(name)
                anchors[f"{sc['id']}:{name}"] = VFX.screen_xy(bpy.data.objects['CAM_' + sc['id']], ob.matrix_world.translation, fm)
    json.dump(anchors, open(os.path.join(d, 'anchors.json'), 'w'), indent=1)

    # --- continuity
    cr = continuity.check(actors, props, rep, sb, TL)
    json.dump(cr, open(os.path.join(d, 'continuity_report.json'), 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
    print('CONTINUITY', cr['summary'])

    s.render.filepath = os.path.join(d, 'frames', ''); s.render.image_settings.file_format = 'PNG'
    core.save(os.path.join(d, 'scene.blend'), pack=False)
    print('SCENE', os.path.join(d, 'scene.blend'), 'frames', END, 'shots', len(rep['shots']), 'mean', rep['mean_shot_s'], 'issues', rep['issues'])
    if stills:
        sd = os.path.join(d, 'stills'); os.makedirs(sd, exist_ok=True)
        for x in rep['shots']:
            for k, ff in (('a', x['f0'] + 2), ('b', (x['f0'] + x['f1']) // 2)):
                s.frame_set(ff); s.camera = bpy.data.objects[x['camera']]
                s.render.filepath = os.path.join(sd, f"{x['name']}_{k}_{ff:04d}.png"); bpy.ops.render.render(write_still=True)
        print('STILLS', sd)
    return rep


if __name__ == '__main__':
    a = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]
    opt = lambda k: a[a.index(k) + 1] if k in a else None
    run(a[0], opt('--quality'), opt('--engine'), '--stills' in a)
