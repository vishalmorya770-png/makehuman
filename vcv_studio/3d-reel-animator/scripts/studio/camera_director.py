"""Cinematic camera director.

Every shot is a real Blender camera, placed from a recipe in config/shot_library.json (relative to a SUBJECT:
an Actor, a prop or a world point), moved with a motivated move (push_in, drift_up, orbit_slow, track_subject ...),
with real focal length and depth of field (focus follows the aim point). Cuts are timeline markers bound to cameras,
so one .blend renders the whole edit.

    from studio.camera_director import Director
    D = Director(env=env)
    D.shot('s01', 1, 60, 'establishing', subject=aman)
    D.shot('s02', 61, 110, 'macro', subject=glass, az=30)
    D.shot('s03', 111, 170, 'close_up', subject=aman, move='push_in_slow')
    D.report()            # continuity: 180-degree rule, jump cuts, shot lengths vs the reference rhythm

Recipe fields can be overridden per shot: az (deg around the subject from its facing; 0 = in front, +90 = the
subject's left = screen right in a frontal shot), dist (m), h (m above floor, or 'aim+X', or 'eye'), aim
('head','eyes','chest','hips','hands','hand_R','hand_L','feet','prop','pair'), lens (mm), fstop, move, roll (deg).
"""
import math, json, os, random
import bpy
from mathutils import Vector, Matrix, Euler
from .core import CONFIG, empty, fcurves

LIB = json.load(open(os.path.join(CONFIG, 'shot_library.json'), encoding='utf-8'))
D2R = math.pi / 180


def _is_actor(o):
    return hasattr(o, 'R') and hasattr(o, 'root_at')


class Director:
    def __init__(self, env=None, scene=None, fps=None):
        self.s = scene or bpy.context.scene
        self.env = env
        self.fps = fps or self.s.render.fps
        self.shots = []
        self.line = None          # (point, direction) of the 180-degree line, set by the first two-subject shot or set_line()

    # ------------------------------------------------------------------ subject sampling
    def aim_point(self, subject, aim, f):
        from .animation import world_at
        if isinstance(subject, Vector) or (isinstance(subject, (tuple, list)) and len(subject) == 3 and all(isinstance(v, (int, float)) for v in subject)):
            return Vector(subject)
        if isinstance(subject, (tuple, list)):       # pair of subjects: midpoint
            pts = [self.aim_point(x, 'chest' if aim == 'pair' else aim, f) for x in subject]
            return sum(pts, Vector()) / len(pts)
        if _is_actor(subject):
            R = subject.R
            if aim in ('head', 'eyes'):
                m = world_at(R.head, f); return m @ Vector((0, -0.03, 0.06 if aim == 'eyes' else 0.04))
            if aim == 'mouth':
                return subject.mouth_point(f)
            if aim == 'chest':
                return world_at(R.spine, f) @ Vector((0, 0, 0.28))
            if aim in ('hips', 'full'):
                return world_at(R.root, f).translation + (Vector((0, 0, 0.1)) if aim == 'full' else Vector())
            if aim in ('hands', 'hand_R', 'hand_L'):
                sides = 'RL' if aim == 'hands' else aim[-1]
                pts = [world_at(getattr(R, 'hand_' + sd), f).translation for sd in sides]
                return sum(pts, Vector()) / len(pts)
            if aim == 'feet':
                p = world_at(R.root, f).translation; return Vector((p.x, p.y, 0.08))
            return world_at(R.root, f).translation
        # a Blender object (prop): evaluate with frame_set (props can be constrained to hands)
        cur = self.s.frame_current; self.s.frame_set(int(round(f)))
        p = subject.matrix_world.translation.copy()
        g = bpy.data.objects.get(subject.name + '.grip')
        if aim in ('prop', 'grip') and g: p = g.matrix_world.translation.copy()
        self.s.frame_set(cur)
        return p

    def facing(self, subject, f):
        if isinstance(subject, (tuple, list)) and len(subject) and _is_actor(subject[0]):
            # two-shot: look perpendicular to the line between them
            a, b = self.aim_point(subject[0], 'hips', f), self.aim_point(subject[1], 'hips', f)
            d = (b - a); return math.degrees(math.atan2(d.x, -d.y)) - 90
        if _is_actor(subject):
            return subject.root_at(f)[1]
        if isinstance(subject, bpy.types.Object):
            return math.degrees(subject.matrix_world.to_euler().z)
        return 0.0

    # ------------------------------------------------------------------ placement
    def _place(self, aim_p, facing, az, dist, h, aim_name):
        a = (facing + az) * D2R
        fwd = Matrix.Rotation(a, 3, 'Z') @ Vector((0, -1, 0))   # facing 0 looks to -Y; az 0 = camera in front of the subject
        if isinstance(h, str):
            if h == 'eye': hz = aim_p.z
            elif h.startswith('aim'): hz = aim_p.z + float(h[3:] or 0)
            else: hz = float(h)
        else:
            hz = h
        flat = math.sqrt(max(dist ** 2 - (hz - aim_p.z) ** 2, (dist * 0.25) ** 2)) if dist > 0 else 0.0
        p = Vector((aim_p.x, aim_p.y, 0)) + fwd * flat
        p.z = hz
        if self.env is not None and getattr(self.env, 'interior', False):
            (x0, y0), (x1, y1) = self.env.bounds
            if x0 <= aim_p.x <= x1 and y0 <= aim_p.y <= y1:      # only shots of the set itself (inserts built far away are free)
                p = self.env.clamp(p, 0.12)
        return p

    def _cam(self, name, lens, fstop, sensor=36):
        cd = bpy.data.cameras.new(name); cd.lens = lens; cd.sensor_width = sensor; cd.sensor_fit = 'HORIZONTAL'
        cd.clip_start = 0.01; cd.clip_end = 300
        cd.dof.use_dof = fstop is not None and fstop < 16
        if cd.dof.use_dof: cd.dof.aperture_fstop = fstop
        cam = bpy.data.objects.new(name, cd); self.s.collection.objects.link(cam)
        return cam

    @staticmethod
    def _look(cam, target, roll=0.0, prev=None):
        d = Vector(target) - cam.location
        q = d.to_track_quat('-Z', 'Y')
        if roll: q = q @ Euler((0, 0, roll * D2R)).to_quaternion()
        e = q.to_euler('XYZ', prev) if prev is not None else q.to_euler('XYZ')
        cam.rotation_euler = e
        return e

    # ------------------------------------------------------------------ public
    def shot(self, name, f0, f1, kind='medium', subject=None, move=None, other=None, focus=None, keys=None, **over):
        if kind not in LIB['types']:
            raise KeyError(f'unknown shot type {kind}; known: {list(LIB["types"])}')
        r = dict(LIB['types'][kind]); r.update({k: v for k, v in over.items() if v is not None})
        move = move or r.get('move', 'static')
        aim_name = r['aim']
        if aim_name == 'other' and other is not None:
            aim_subj = other; aim_name = 'head'
        else:
            aim_subj = subject
        if aim_name == 'prop' and _is_actor(subject):
            aim_name = 'hand_R'
        cam = self._cam(f'CAM_{name}', r['lens'], r.get('fstop'))
        foc = empty(f'FOCUS_{name}', size=0.02); cam.data.dof.focus_object = foc
        n = max(2, keys or (int((f1 - f0) / 6) + 1 if move in ('track_subject', 'handheld', 'orbit_slow', 'tracking') else 3))
        frames = [round(f0 + (f1 - f0) * i / (n - 1)) for i in range(n)]
        fac0 = self.facing(subject, f0)
        prev = None
        for i, fr in enumerate(frames):
            t = i / (n - 1); te = t * t * (3 - 2 * t)
            follow = move in ('track_subject', 'tracking')
            ap = self.aim_point(aim_subj, aim_name, fr if follow or move in ('handheld',) else (fr if kind in ('close_up', 'extreme_close_up', 'reaction', 'macro', 'insert') else f0 + (fr - f0) * 0.5))
            fac = self.facing(subject, fr) if follow else fac0
            az, dist, h = r['az'], r['dist'], r['h']
            if kind == 'over_shoulder' and subject is not None and other is not None:
                # behind the subject's shoulder, looking at the other
                sp = self.aim_point(subject, 'head', fr); op = self.aim_point(other, 'head', fr)
                d = (op - sp); d.z = 0; d.normalize(); side = Vector((d.y, -d.x, 0)) * (0.28 if r.get('shoulder', 'R') == 'R' else -0.28)
                cam.location = sp - d * 0.65 + side + Vector((0, 0, 0.1)); ap = op
            else:
                if move == 'push_in': dist = dist * (1 - 0.15 * te)
                elif move == 'push_in_slow': dist = dist * (1 - 0.07 * te)
                elif move == 'push_in_fast': dist = dist * (1 - 0.25 * (1 - (1 - min(1.0, t * 3)) ** 2))
                elif move == 'pull_out': dist = dist * (1 + 0.2 * te)
                elif move in ('orbit_slow', 'demonstration'): az = az + r.get('orbit', 16) * (te - 0.5)
                cam.location = self._place(ap, fac, az, dist, h, aim_name)
                if move == 'drift_up': cam.location.z += 0.05 * te
                elif move == 'crane_up': cam.location.z += r.get('crane', 0.9) * te
                elif move == 'track_lateral':
                    lat = Matrix.Rotation((fac + az) * D2R, 3, 'Z') @ Vector((1, 0, 0))
                    cam.location += lat * r.get('lateral', 0.5) * (te - 0.5)
                elif move == 'handheld':
                    rnd = random.Random(hash(name) + i)
                    cam.location += Vector((rnd.gauss(0, 0.006), rnd.gauss(0, 0.006), rnd.gauss(0, 0.004)))
            roll = r.get('roll', 0.0)
            if move == 'rotate_slow': roll = roll + 8 * (te - 0.5)
            prev = self._look(cam, ap, roll, prev)
            cam.keyframe_insert('location', frame=fr); cam.keyframe_insert('rotation_euler', frame=fr)
            foc.location = Vector(focus) if focus is not None else ap
            foc.keyframe_insert('location', frame=fr)
        for fc in fcurves(cam):
            for kp in fc.keyframe_points: kp.interpolation = 'BEZIER'; kp.handle_left_type = kp.handle_right_type = 'AUTO_CLAMPED'
        m = self.s.timeline_markers.new(name, frame=f0); m.camera = cam
        if not self.shots or f0 <= self.s.frame_start: self.s.camera = cam
        side = self._side(subject, cam, f0)
        self.shots.append({'name': name, 'f0': f0, 'f1': f1, 'kind': kind, 'move': move, 'lens': r['lens'], 'fstop': r.get('fstop'),
                           'camera': cam.name, 'subject': getattr(getattr(subject, 'R', None), 'name', getattr(subject, 'name', str(subject))),
                           'side': side, 'cam_loc': [round(v, 3) for v in cam.location]})
        return cam

    def set_line(self, a, b):
        """explicit 180-degree line through two world points (e.g. two characters talking)"""
        self.line = (Vector(a), (Vector(b) - Vector(a)).normalized())

    def _side(self, subject, cam, f):
        if self.line is None:
            if isinstance(subject, (tuple, list)) and len(subject) == 2 and all(_is_actor(x) for x in subject):
                self.set_line(self.aim_point(subject[0], 'hips', f), self.aim_point(subject[1], 'hips', f))
            else:
                return None
        p, d = self.line; v = cam.location - p
        c = d.x * v.y - d.y * v.x
        return 'A' if c >= 0 else 'B'

    def report(self, path=None):
        """continuity / rhythm report (also returned as a dict)"""
        issues = []; lens = [s['f1'] - s['f0'] + 1 for s in self.shots]
        sides = [s['side'] for s in self.shots if s['side']]
        for i in range(1, len(self.shots)):
            a, b = self.shots[i - 1], self.shots[i]
            if a['side'] and b['side'] and a['side'] != b['side']:
                issues.append(f"180-degree line crossed between {a['name']} and {b['name']}")
            if a['subject'] == b['subject'] and a['kind'] == b['kind'] and abs(a['lens'] - b['lens']) < 10:
                issues.append(f"possible jump cut: {a['name']} -> {b['name']} same subject, same size ({a['kind']})")
        secs = [l / self.fps for l in lens]
        rhythm = LIB.get('rhythm', {})
        out = {'shots': self.shots, 'shot_seconds': [round(x, 2) for x in secs],
               'mean_shot_s': round(sum(secs) / max(1, len(secs)), 2), 'issues': issues,
               'reference_mean_shot_s': 2.24}
        if secs and out['mean_shot_s'] > 2.6: issues.append(f"slow edit: mean shot {out['mean_shot_s']} s (references 1.7-2.7 s)")
        if path:
            json.dump(out, open(path, 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
        return out
