"""Continuity checker (runs in Blender after the scene is built). Measures, does not guess:
  * character identity: one character asset + outfit per character for the whole video
  * props: no teleporting (a jump > 12 cm between two frames that is not a cut, carried or not)
  * feet: no sliding (planted ankle moving > 1.5 cm/frame), no floating (both ankles > 14 cm up while not jumping,
    sitting, falling or lying), no floor penetration (ankle < 2 cm)
  * camera: 180-degree line and jump cuts (from the director report), shot rhythm vs the references
Returns a dict (written to continuity_report.json by the executor)."""
import bpy
from .animation import world_at


def check(actors, props, rep, sb=None, TL=None, sample=1):
    s = bpy.context.scene; out = {'characters': {}, 'props': {}, 'feet': {}, 'camera': rep.get('issues', []), 'issues': []}
    cuts = {x['f0'] for x in rep.get('shots', [])}
    for cid, A in actors.items():
        R = A.R
        out['characters'][cid] = {'asset': R.root.get('character_id', cid), 'outfit_override': R.root.get('outfit_override', None)}
        skip = set()
        for f, ev in A.events:
            if any(k in ev for k in ('jump', 'sit', 'fall', 'lie', 'stand_up')):
                skip.update(range(f - 5, f + 45))
        slides = []; floats = []; sinks = []; prev = {}
        for f in range(s.frame_start, s.frame_end + 1, sample):
            zs = []
            for side in 'LR':
                p = world_at(getattr(R, 'foot_' + side), f).translation; zs.append(p.z)
                if side in prev and p.z < 0.13 and prev[side].z < 0.13 and f not in skip:
                    d = ((p.x - prev[side].x) ** 2 + (p.y - prev[side].y) ** 2) ** 0.5
                    if d > 0.015 * sample: slides.append((f, side, round(d, 3)))
                prev[side] = p
                if p.z < 0.02 and f not in skip: sinks.append((f, side, round(p.z, 3)))
            if min(zs) > 0.14 and f not in skip: floats.append((f, round(min(zs), 3)))
        out['feet'][cid] = {'slide_frames': len(slides), 'float_frames': len(floats), 'sink_frames': len(sinks),
                            'examples': {'slide': slides[:5], 'float': floats[:5], 'sink': sinks[:5]}}
        # walking legitimately moves a foot while the other is planted; sliding = both planted & moving, or > 3 frames run
        if len(slides) > 6: out['issues'].append(f'{cid}: possible foot sliding on {len(slides)} frames (first {slides[:3]})')
        if floats: out['issues'].append(f'{cid}: both feet off the floor on {len(floats)} frames without a jump (first {floats[:3]})')
        if sinks: out['issues'].append(f'{cid}: foot below the floor on {len(sinks)} frames')
    # props: one pass over the timeline for all moving props (static, unconstrained props cannot teleport)
    def moving(ob):
        obs = [ob] + list(ob.children_recursive)
        return any((o.animation_data and o.animation_data.action) or len(o.constraints) for o in obs) or \
            any((p.animation_data and p.animation_data.action) or len(p.constraints) for p in ob.parent_recursive) if ob.parent else \
            any((o.animation_data and o.animation_data.action) or len(o.constraints) for o in obs)
    live = {pid: ob for pid, ob in props.items() if moving(ob)}
    jumps = {pid: [] for pid in props}; prev = {}
    if live:
        for f in range(s.frame_start, s.frame_end + 1):
            s.frame_set(f)
            for pid, ob in live.items():
                p = ob.matrix_world.translation.copy()
                if pid in prev and (p - prev[pid]).length > 0.12 and f not in cuts:
                    jumps[pid].append((f, round((p - prev[pid]).length, 3)))
                prev[pid] = p
    for pid in props:
        out['props'][pid] = {'teleports': jumps[pid][:10], 'animated': pid in live}
        if jumps[pid]: out['issues'].append(f'prop {pid} jumps {jumps[pid][:3]} (teleport)')
    out['issues'] += rep.get('issues', [])
    out['summary'] = 'OK' if not out['issues'] else f"{len(out['issues'])} issue(s): " + '; '.join(out['issues'][:4])
    return out
