"""Animation system for studio characters (works on every rig from studio.cast).

    from studio.animation import Actor
    a = Actor(R)                       # R = cast.character(...)
    a.idle(1, 120)                     # breathing, weight shift, blinks, eye darts, micro head moves
    f = a.walk(30, [(0, 0), (1.5, 1.0)])   # returns the frame the walk ends
    a.grab(f + 5, glass, 'R')          # reach (2-bone IK) -> fingers close -> prop follows the hand
    a.drink(f + 25, glass, 'R')
    a.react(f + 70, 'surprised')

Conventions (verified with pose renders, see tests/test_animation_poses.py):
  character faces -Y at facing 0; facing f -> forward = (sin f, -cos f, 0)
  hip/knee X rotation: hip -X = thigh forward, knee +X = shin back (bend); foot +X = toe down
  spine +X = lean forward, head +X = nod down, head +Z = turn to the character's left
  arms by direction (kit.pose_arm) or by world target (reach / IK); side 'L' = screen-left side (character's right)
Every action keys anticipation -> action -> follow-through/settle; holds are keyed so nothing drifts between actions.
"""
import math, random
import bpy
from mathutils import Vector, Matrix, Quaternion, Euler
from . import core

FPS = core.FPS
D2R = math.pi / 180


# ---------------------------------------------------------------- fcurve evaluation (fast world matrices)
def _eval(ob, path, idx, f, default):
    for fc in core.fcurves(ob):
        if fc.data_path == path and fc.array_index == idx:
            return fc.evaluate(f)
    return default


def basis_at(ob, f):
    loc = Vector([_eval(ob, 'location', i, f, ob.location[i]) for i in range(3)])
    if ob.rotation_mode == 'QUATERNION':
        q = Quaternion([_eval(ob, 'rotation_quaternion', i, f, ob.rotation_quaternion[i]) for i in range(4)]).normalized()
        rot = q.to_matrix().to_4x4()
    else:
        e = Euler([_eval(ob, 'rotation_euler', i, f, ob.rotation_euler[i]) for i in range(3)], ob.rotation_mode)
        rot = e.to_matrix().to_4x4()
    sc = Vector([_eval(ob, 'scale', i, f, ob.scale[i]) for i in range(3)])
    S = Matrix.Diagonal((*sc, 1.0))
    return Matrix.Translation(loc) @ rot @ S


def world_at(ob, f):
    m = basis_at(ob, f)
    if ob.parent:
        m = world_at(ob.parent, f) @ ob.matrix_parent_inverse @ m
    return m


# ---------------------------------------------------------------- face
FACE_KEYS = ['blink', 'eye_wide', 'eye_slit', 'brow_up', 'brow_down', 'brow_inner', 'smile', 'open', 'sad', 'press', 'sneer', 'lift']
FACES = {
    'neutral': {},
    'happy': {'smile': 1.1, 'eye_slit': 0.2, 'brow_up': 0.2, 'lift': 0.15, 'open': 0.08},
    'smile': {'smile': 0.7, 'eye_slit': 0.15, 'lift': 0.1},
    'laugh': {'smile': 1.35, 'open': 0.55, 'eye_slit': 0.65, 'lift': 0.35, 'brow_up': 0.25},
    'interested': {'brow_up': 0.35, 'eye_wide': 0.15, 'smile': 0.25, 'lift': 0.08},
    'curious': {'brow_up': 0.55, 'brow_inner': 0.35, 'eye_wide': 0.3, 'press': 0.15},
    'proud': {'smile': 0.7, 'eye_slit': 0.08, 'lift': 0.2, 'press': 0.15, 'brow_up': 0.1},
    'excited': {'smile': 1.0, 'brow_up': 0.65, 'eye_wide': 0.4, 'open': 0.12, 'lift': 0.2},
    'impressed': {'brow_up': 0.85, 'press': 0.5, 'lift': 0.25, 'eye_wide': 0.2},
    'smirk': {'smile': 0.45, 'sneer': 0.15, 'eye_slit': 0.2, 'brow_up': 0.1},
    'explaining': {'smile': 0.3, 'brow_up': 0.2, 'eye_wide': 0.05},
    'surprised': {'brow_up': 1.3, 'eye_wide': 1.0, 'open': 0.7},
    'shock': {'brow_up': 1.5, 'eye_wide': 1.3, 'open': 1.0, 'brow_inner': 0.3},
    'fear': {'brow_inner': 1.4, 'brow_up': 0.7, 'eye_wide': 0.9, 'open': 0.35, 'sad': 0.45},
    'worried': {'brow_inner': 1.4, 'sad': 0.75, 'open': 0.12},
    'sad': {'brow_inner': 1.2, 'sad': 1.1, 'eye_slit': 0.3, 'press': 0.2},
    'angry': {'brow_down': 1.3, 'eye_slit': 0.45, 'press': 0.7, 'sneer': 0.6},
    'confused': {'brow_down': 0.45, 'brow_inner': 0.6, 'press': 0.35, 'sneer': 0.25, 'eye_slit': 0.2},
    'disgust': {'sneer': 1.1, 'brow_down': 0.7, 'press': 0.3, 'eye_slit': 0.3},
    'determined': {'brow_down': 0.6, 'press': 0.55, 'eye_slit': 0.2},
    'thinking': {'brow_inner': 0.4, 'press': 0.4, 'eye_slit': 0.25, 'lift': 0.2},
    'eyes_closed': {'blink': 1.0},
    'drink': {'press': 0.0, 'open': 0.25, 'eye_slit': 0.45},
}


import os as _os
_DH = [float(v) for v in _os.environ.get('VCV_DRINK_HAND', '30,0,-60').split(',')]
DRINK_HAND = lambda sg: (_DH[0], _DH[1] * sg, _DH[2] * sg)   # hand euler while drinking (tuned on close-ups)


class Actor:
    def __init__(self, R, seed=None):
        self.R = R; self.rng = random.Random(seed if seed is not None else hash(R.name) & 0xffff)
        self.rig = R.objs.get('Rig')
        self.side_mh = {'L': 'R', 'R': 'L'}          # kit side -> MakeHuman bone suffix
        # segment lengths from the rest pose
        self.upper = {s: getattr(R, 'el_' + s).location.length for s in 'LR'}
        self.fore = {s: getattr(R, 'hand_' + s).location.length for s in 'LR'}
        self.thigh = R.knee_L.location.length; self.shin = R.foot_L.location.length
        self.hip_h = R.hip_height
        self.face_state = {k: 0.0 for k in FACE_KEYS}
        self.carry = {'L': None, 'R': None}
        self.events = []        # (frame, action) log for the continuity checker / storyboard report
        self.mouth_local = self._measure_mouth()
        self.sh_rest = {sd: getattr(R, 'sh_' + sd).location.copy() for sd in 'LR'}
        self.clav = self._clavicle_axes()
        R.root.rotation_mode = 'XYZ'
        for p in ('spine', 'neck', 'head', 'hip_L', 'hip_R', 'knee_L', 'knee_R', 'foot_L', 'foot_R', 'hand_L', 'hand_R', 'eye_L', 'eye_R'):
            getattr(R, p).rotation_mode = 'XYZ'

    def _measure_mouth(self):
        """lip centre in the head pivot's local space, measured from the body mesh 'lips' attribute (rest pose)"""
        body = self.R.objs.get('Body')
        try:
            a = body.data.attributes['lips'].data
            import numpy as np
            w = np.empty(len(a)); a.foreach_get('value', w)
            co = np.empty(len(body.data.vertices) * 3); body.data.vertices.foreach_get('co', co); co = co.reshape(-1, 3)
            sel = w > 0.5
            c = Vector(co[sel].mean(0)); c.y = co[sel][:, 1].min()     # front of the lips
            # body mesh is in rig space (parented to the armature which follows the root)
            rest_root = Matrix.Translation((0, 0, self.R.root['hip_height']))
            head_rest = self.R.head.matrix_world.copy()
            bpy.context.view_layer.update()
            cw = body.matrix_world @ c
            return self.R.head.matrix_world.inverted() @ cw
        except Exception:
            return Vector((0, -0.09, 0.03))

    # ------------------------------------------------------------ low level
    def k(self, pivot, f, rot=None, loc=None):
        ob = getattr(self.R, pivot) if isinstance(pivot, str) else pivot
        if rot is not None:
            ob.rotation_euler = [r * D2R for r in rot]; ob.keyframe_insert('rotation_euler', frame=f)
        if loc is not None:
            ob.location = Vector(loc); ob.keyframe_insert('location', frame=f)

    def rot_now(self, pivot, f):
        ob = getattr(self.R, pivot)
        return [_eval(ob, 'rotation_euler', i, f, ob.rotation_euler[i]) / D2R for i in range(3)]

    def root_at(self, f):
        """(position xyz, facing deg) of the root at frame f"""
        m = basis_at(self.R.root, f)
        return m.translation.copy(), _eval(self.R.root, 'rotation_euler', 2, f, self.R.root.rotation_euler[2]) / D2R

    def place(self, f, xy, facing=None, z=None):
        p, fa = self.root_at(f)
        loc = (xy[0], xy[1], p.z if z is None else z)
        self.k('root', f, loc=loc, rot=(0, 0, fa if facing is None else facing))

    def hold(self, f, pivots=None):
        """key the current (evaluated) pose at f so the next action starts from it (prevents drift)"""
        pivots = pivots or ['root', 'spine', 'neck', 'head', 'hip_L', 'hip_R', 'knee_L', 'knee_R', 'foot_L', 'foot_R', 'hand_L', 'hand_R']
        for p in pivots:
            ob = getattr(self.R, p)
            m = basis_at(ob, f)
            ob.location = m.translation; ob.keyframe_insert('location', frame=f)
            if ob.rotation_mode == 'QUATERNION':
                ob.rotation_quaternion = m.to_quaternion(); ob.keyframe_insert('rotation_quaternion', frame=f)
            else:
                ob.rotation_euler = m.to_euler(ob.rotation_mode); ob.keyframe_insert('rotation_euler', frame=f)
        for s in 'LR':
            for p in ('sh_', 'el_'):
                ob = getattr(self.R, p + s); q = basis_at(ob, f).to_quaternion()
                ob.rotation_mode = 'QUATERNION'; ob.rotation_quaternion = q; ob.keyframe_insert('rotation_quaternion', frame=f)

    # ------------------------------------------------------------ face
    def face(self, f, kind='neutral', amount=1.0, ease=4):
        """change expression at f: the old face is held until f-ease, the new one arrives with a ~10% overshoot and
        settles (a face 'pops' into an expression, it does not drift there over seconds). The mouth stays closed
        unless the preset opens it: the narrator does the talking."""
        vals = FACES.get(kind, {})
        ease = max(2, int(ease))
        for k in FACE_KEYS:
            if k == 'blink':
                continue
            v0, v1 = self._sk_now(k, f - ease), vals.get(k, 0.0) * amount
            self._sk(k, v0, f - ease)
            self._sk(k, v1 + 0.1 * (v1 - v0), f)
            self._sk(k, v1, f + ease + 2)
        self.events.append((f, 'face:' + kind))

    def _sk_now(self, key, f):
        for ob in self.R.face_objs:
            sk = ob.data.shape_keys
            if sk and key in sk.key_blocks:
                return _eval(sk, f'key_blocks["{key}"].value', 0, f, sk.key_blocks[key].value)
        return 0.0

    def _sk(self, key, v, f):
        for ob in self.R.face_objs:
            sk = ob.data.shape_keys
            if sk and key in sk.key_blocks:
                kb = sk.key_blocks[key]; kb.value = v; kb.keyframe_insert('value', frame=f)

    def blink(self, f, dur=5):
        self._sk('blink', 0.0, f - 1); self._sk('blink', 1.0, f + dur // 2); self._sk('blink', 0.0, f + dur)

    def blinks(self, f0, f1, every=(2.0, 4.2)):
        f = f0 + self.rng.randint(5, 30)
        while f < f1 - 6:
            self.blink(f); f += int(self.rng.uniform(*every) * FPS)

    def present(self, f0, f1, env=None, energy=1.0, hands=True, face='explaining'):
        """The narrator speaks, the character presents: no lip movement (mouth closed, soft expression), but the
        body follows the voice. Accents come from the voice loudness (env: per-frame 0..1 starting at f0, e.g. a
        line's 'open' list in lipsync.json, which is only a loudness envelope now) or, without it, every ~1.2 s.
        On an accent the head nods, the brows lift on some of them and, with hands=True, a hand makes a beat
        (alternating hands, the other hand following a little). The chest leans in while presenting."""
        rng = self.rng
        acc = []
        if env:
            mx = max(env) or 1.0
            last = -99
            for i in range(1, len(env) - 1):
                v = env[i] / mx
                if v >= 0.55 and env[i] >= env[i - 1] and env[i] >= env[i + 1] and i - last >= 18:
                    acc.append(f0 + i); last = i
        if not acc:
            f = f0 + rng.randint(4, 10)
            while f < f1 - 8:
                acc.append(f); f += int(rng.uniform(1.0, 1.5) * FPS)
        acc = [f for f in acc if f0 <= f <= f1 - 6]
        self._sk('open', self._sk_now('open', f0), f0); self._sk('open', 0.0, f0 + 3)
        if face:
            self.face(f0 + 2, face, 0.9)
        sp = self.rot_now('spine', f0)
        self.k('spine', f0, rot=sp); self.k('spine', f0 + 12, rot=(sp[0] + 3 * energy, sp[1], sp[2]))
        side = rng.choice('LR'); lastb = -99
        for i, f in enumerate(acc):
            h = self.rot_now('head', f - 4)
            nod = rng.uniform(3.5, 6.5) * energy
            tilt = rng.uniform(-4, 4)
            self.k('head', f - 4, rot=h)
            self.k('head', f - 1, rot=(h[0] - 1.2 * energy, h[1], h[2]))               # tiny lift before the nod
            self.k('head', f + 2, rot=(h[0] + nod, h[1] + tilt * 0.5, h[2] + rng.uniform(-3, 3)))
            self.k('head', f + 9, rot=(h[0] + nod * 0.25, h[1] + tilt, h[2]))
            if i % 2 == 0:
                self._sk('brow_up', self._sk_now('brow_up', f - 3), f - 3)
                self._sk('brow_up', 0.45 * energy, f + 1); self._sk('brow_up', 0.15, f + 12)
            if hands and f - lastb >= 26 and f + 22 < f1 + 10:
                self.beat(f - 5, side, energy)
                lastb = f; side = 'R' if side == 'L' else 'L'
        e = max(f1, (acc[-1] + 12) if acc else f1)
        sp1 = self.rot_now('spine', e)
        self.k('spine', e + 10, rot=(sp1[0] - 3 * energy, sp1[1], sp1[2]))
        if hands:
            self.arms_rest(e + 12)
        self.events.append((f0, 'present'))
        return e + 12

    def beat(self, f, side='R', energy=1.0):
        """one conversational hand beat: the forearm lifts (anticipation dip first), the palm opens and turns up,
        the hand 'lands' on the accent at f+5 with a small overshoot, the wrist trails, then it drifts back down.
        The shoulders/chest turn a few degrees with the gesture, the other hand lifts in sympathy."""
        rng = self.rng; sg = -1 if side == 'L' else 1; e = energy
        ox = rng.uniform(0.12, 0.3); up = rng.uniform(0.0, 0.25)
        self.arm(f, side, (sg * 0.11, 0.09, -1), (sg * 0.04, -0.3, -1), (8, 0, 0))                          # dip
        self.arm(f + 5, side, (sg * ox, -0.3, -0.92), (sg * (ox + 0.05), -1.0, up * e), (-26, 0, -35 * sg))  # land (hand x<0 lifts the fingers, x>0 droops)
        self.arm(f + 8, side, (sg * ox, -0.3, -0.92), (sg * (ox + 0.05), -0.96, up * e - 0.08), (-18, 0, -42 * sg))
        self.arm(f + 16, side, (sg * (ox - 0.02), -0.26, -0.94), (sg * ox, -0.9, max(up * e - 0.12, -0.05)), (-10, 0, -30 * sg))
        self.fingers(f, side, 0.35, thumb=0.25); self.fingers(f + 5, side, 0.1, thumb=0.05, spread=0.35)
        self.fingers(f + 13, side, 0.28, thumb=0.2, spread=0.1)
        other = 'L' if side == 'R' else 'R'; so = -sg
        self.arm(f + 8, other, (so * 0.09, 0.0, -1), (so * 0.03, -0.5, -0.9))
        sp = self.rot_now('spine', f)
        self.k('spine', f, rot=sp); self.k('spine', f + 6, rot=(sp[0] + 1.5 * e, sp[1], sp[2] + 4 * sg * e))
        self.k('spine', f + 18, rot=(sp[0], sp[1], sp[2] + 1 * sg))
        self.events.append((f, 'beat'))
        return f + 18

    def look(self, f, target=None, yaw=None, pitch=None, dur=8, eyes=True):
        """turn head (and neck a little) toward a world point, or by yaw/pitch degrees (character frame)"""
        if target is not None:
            hw = world_at(self.R.head, f).translation
            pos, fa = self.root_at(f)
            d = Vector(target) - hw
            local = Matrix.Rotation(-fa * D2R, 3, 'Z') @ d
            yaw = math.degrees(math.atan2(local.x, -local.y))
            pitch = math.degrees(math.atan2(-local.z, Vector((local.x, local.y)).length))
        yaw = max(-75, min(75, yaw or 0)); pitch = max(-35, min(45, pitch or 0))
        if abs(yaw) > 25:
            self.blink(f + 1, dur=4)
        cur = self.rot_now('head', f)
        self.k('head', f, rot=cur); self.k('neck', f, rot=self.rot_now('neck', f))
        self.k('head', f + dur, rot=(pitch * 0.65, 0, yaw * 0.6)); self.k('neck', f + dur, rot=(pitch * 0.35, 0, yaw * 0.4))
        if eyes:
            for s in 'LR':
                self.k('eye_' + s, f, rot=self.rot_now('eye_' + s, f))
                self.k('eye_' + s, f + max(2, dur // 3), rot=(pitch * 0.25, 0, yaw * 0.25))

    # ------------------------------------------------------------ arms
    def arm(self, f, side, upper, fore, hand=(0, 0, 0), shrug=0.0):
        """pose an arm by directions (torso frame). The shoulder girdle follows on its own: when the upper arm
        rises above ~45 deg the shoulder lifts (up to ~3 cm) and comes forward a little, as a real clavicle does.
        shrug adds extra lift (metres)."""
        import kit
        kit.pose_arm(self.R, side, f, upper, fore, hand)
        u = Vector(upper).normalized()
        t = min(1.0, max(0.0, (u.z + 0.45) / 1.05)); e = t * t * (3 - 2 * t)
        self.shoulder(f, side, 0.03 * e + shrug, 0.012 * e * max(0.0, -u.y))

    def _clavicle_axes(self):
        """per side: (pose bone, local rotation axis that lifts the bone tip, bone length) for the MakeHuman clavicle"""
        out = {}
        if not self.rig:
            return out
        for sd in 'LR':
            pb = self.rig.pose.bones.get('clavicle.' + self.side_mh[sd])
            if not pb:
                continue
            b = pb.bone; d = (b.tail_local - b.head_local)
            ax = d.normalized().cross(Vector((0, 0, 1)))
            if ax.length < 1e-6:
                continue
            ax_local = (b.matrix_local.to_3x3().inverted() @ ax).normalized()
            out[sd] = (pb, ax_local, d.length)
        return out

    def shoulder(self, f, side, up=0.0, fwd=0.0):
        """lift / bring forward the shoulder: moves the arm pivot and rotates the clavicle so the trapezius rises
        with it (no stretched seam at the shoulder)"""
        ob = getattr(self.R, 'sh_' + side)
        ob.location = self.sh_rest[side] + Vector((0, -fwd, up)); ob.keyframe_insert('location', frame=f)
        c = self.clav.get(side)
        if c:
            pb, ax, ln = c
            pb.rotation_mode = 'QUATERNION'
            pb.rotation_quaternion = Quaternion(ax, math.atan2(up, ln)); pb.keyframe_insert('rotation_quaternion', frame=f)

    def alive(self, f0, f1, amount=1.0):
        """Blender F-curve modifiers for a body that is never frozen: Noise on the chest, neck and head rotation
        (a 'moving hold': ~0.5-1 deg slow drift), fine fast Noise on the eyes (micro-saccades), and a Generator-style
        sine on the shoulders for breathing (2-3 mm rise every ~3.6 s). Modifiers add on top of the keys, so every
        action stays as keyed. Restricted to [f0, f1] with soft blend in/out."""
        rng = self.rng
        def noise(ob, path, idx, strength_deg, scale, depth=0):
            fc = core.ensure_fcurve(ob, path, idx)
            if fc is None:
                return
            m = fc.modifiers.new('NOISE'); m.strength = strength_deg * D2R * amount; m.scale = scale
            m.phase = rng.uniform(0, 100); m.depth = depth
            m.use_restricted_range = True; m.frame_start = f0; m.frame_end = f1; m.blend_in = 10; m.blend_out = 10
        for pv, st, sc in (('spine', 0.9, 70), ('neck', 0.8, 55), ('head', 1.4, 40)):
            ob = getattr(self.R, pv)
            for i in range(3):
                noise(ob, 'rotation_euler', i, st * (0.5 if i == 1 else 1.0), sc * rng.uniform(0.8, 1.25), 1)
        for sd in 'LR':
            noise(getattr(self.R, 'eye_' + sd), 'rotation_euler', 2, 1.2, 9, 0)
            noise(getattr(self.R, 'eye_' + sd), 'rotation_euler', 0, 0.6, 11, 0)
            fc = core.ensure_fcurve(getattr(self.R, 'sh_' + sd), 'location', 2)
            if fc is not None:                                  # breathing: shoulders rise a little on the in-breath
                m = fc.modifiers.new('FNGENERATOR'); m.function_type = 'SIN'; m.use_additive = True
                m.amplitude = 0.0025 * amount; m.phase_multiplier = 2 * math.pi / (3.6 * FPS); m.phase_offset = 0.0
                m.use_restricted_range = True; m.frame_start = f0; m.frame_end = f1; m.blend_in = 10; m.blend_out = 10

    def arms_rest(self, f, side='LR', relax=1.0):
        """relaxed hanging arms: upper arm close to the body and a little back, soft elbow, fingers half curled
        (straight, spread arms are what makes a figure look like a mannequin)"""
        for s in side:
            sg = -1 if s == 'L' else 1
            self.arm(f, s, (sg * 0.1, 0.07, -1), (sg * 0.04, -0.36 * relax, -1))
            self.fingers(f, s, 0.32, thumb=0.22)

    def reach(self, f, side, target, hand=(0, 0, 0), pole=None):
        """2-bone IK: put the wrist of `side` at world point `target` at frame f"""
        R = self.R
        sh = getattr(R, 'sh_' + side); spine = R.spine
        S = world_at(sh, f).translation
        a, b = self.upper[side], self.fore[side]
        T = Vector(target); d = (T - S).length
        dmax = (a + b) * 0.995
        if d > dmax:
            T = S + (T - S).normalized() * dmax; d = dmax
        d = max(d, abs(a - b) + 1e-3)
        u = (T - S).normalized()
        pos, fa = self.root_at(f)
        out = Matrix.Rotation(fa * D2R, 3, 'Z') @ Vector((-1 if side == 'L' else 1, 0.35, 0))
        p = Vector(pole) if pole is not None else (Vector((0, 0, -1)) + out * 0.6)
        perp = (p - u * p.dot(u)).normalized()
        x = (a * a - b * b + d * d) / (2 * d); h = math.sqrt(max(a * a - x * x, 0))
        E = S + u * x + perp * h
        Rinv = world_at(spine, f).to_3x3().normalized().inverted()
        self.arm(f, side, Rinv @ (E - S), Rinv @ (T - E), hand)

    def fingers(self, f, side, curl=0.0, thumb=None, spread=0.0):
        """curl 0 (open) .. 1 (fist) on the MakeHuman finger bones"""
        if not self.rig:
            return
        ms = self.side_mh[side]; thumb = curl * 0.6 if thumb is None else thumb
        for n in range(1, 6):
            for j in range(1, 4):
                pb = self.rig.pose.bones.get(f'finger{n}-{j}.{ms}')
                if not pb:
                    continue
                casc = (1.0, 0.78, 0.92, 1.04, 1.15)[n - 1]          # index curls least, pinky most (a real relaxed hand)
                amt = (thumb if n == 1 else curl * casc) * (55 if j == 1 else 70 - 8 * (j == 3)) * D2R
                pb.rotation_mode = 'XYZ'
                pb.rotation_euler = (amt, 0, (spread * (n - 3) * 6 * D2R) if j == 1 else 0)
                pb.keyframe_insert('rotation_euler', frame=f)

    # ------------------------------------------------------------ idle / breathing
    def stance(self, f, weight='L', amount=1.0):
        """contrapposto: weight on one straight leg, the other knee soft and its foot turned out a little; the
        chest and head counter-tilt. Keys only legs/spine/neck (not the root), so walks and placements stay valid."""
        free = 'R' if weight == 'L' else 'L'; sg = 1 if weight == 'L' else -1
        a = amount
        self.k('knee_' + weight, f, rot=(1.5 * a, 0, 0)); self.k('knee_' + free, f, rot=(11 * a, 0, 0))
        ad = {'L': -4.5, 'R': 4.5}                       # the rig stands with legs splayed: bring the feet under the hips
        self.k('hip_' + weight, f, rot=(0, ad[weight], 0)); self.k('hip_' + free, f, rot=(-4 * a, ad[free] * 0.6, -6 * sg * a))
        self.k('foot_' + weight, f, rot=(0, -ad[weight], 0)); self.k('foot_' + free, f, rot=(-6 * a, -ad[free] * 0.6, -8 * sg * a))
        sp = self.rot_now('spine', f)
        self.k('spine', f, rot=(sp[0], 2.5 * sg * a, sp[2]))
        self.k('neck', f, rot=(0, -1.5 * sg * a, 0))

    def idle(self, f0, f1, energy=1.0, weight_shift=True, head=True, stance=False, arms=False):
        """alive standing: breathing (spine/shoulders), slow weight shift, micro head moves, blinks, eye darts.
        stance=True: relaxed contrapposto that changes sides every 5-8 s. arms=True: relaxed arms that sway a
        little behind the breathing (overlap)."""
        rng = self.rng
        if stance:
            f, w = f0, rng.choice('LR')
            while f <= f1:
                self.stance(f, w); nxt = f + int(rng.uniform(5, 8) * FPS)
                if nxt <= f1:
                    self.stance(nxt - 14, w)                   # hold, then shift over 14 frames
                    w = 'R' if w == 'L' else 'L'
                f = nxt
        if arms:
            self.arms_rest(f0)
            f = f0 + int(0.9 * FPS); i = 0                     # arm swing lags the breath by ~0.9 s
            while f < f1 - 10:
                r = 1.0 + 0.12 * math.sin(i * 1.7)
                for sd in 'LR':
                    sg = -1 if sd == 'L' else 1
                    self.arm(f + (3 if sd == 'R' else 0), sd, (sg * (0.1 + 0.015 * math.sin(i)), 0.07 + 0.02 * math.cos(i * 1.3), -1),
                             (sg * 0.04, -0.36 * r, -1))
                f += int(1.8 * FPS); i += 1
        base_sp = self.rot_now('spine', f0)
        period = int(3.6 * FPS)
        f = f0
        while f <= f1:
            ph = (f - f0) / period * 2 * math.pi
            self.k('spine', f, rot=(base_sp[0] + 1.2 * energy * math.sin(ph), base_sp[1], base_sp[2] + 0.6 * math.sin(ph * 0.5)))
            f += period // 4
        if weight_shift:
            pos, fa = self.root_at(f0)
            f = f0
            while f <= f1:
                side = 1 if ((f - f0) // (4 * FPS)) % 2 == 0 else -1
                off = Matrix.Rotation(fa * D2R, 3, 'Z') @ Vector((0.012 * side * energy, 0, 0))
                self.k('root', f, loc=pos + off + Vector((0, 0, -0.004 * energy)), rot=(0, 0, fa))
                self.k('hip_L', f, rot=(0, 0, 0)); self.k('hip_R', f, rot=(0, 0, 0))
                self.k('knee_L', f, rot=(4 if side < 0 else 1, 0, 0)); self.k('knee_R', f, rot=(4 if side > 0 else 1, 0, 0))
                f += 2 * FPS
        if head:
            f = f0 + rng.randint(10, 30)
            while f < f1 - 10:
                hx, hz = rng.uniform(-3, 4), rng.uniform(-8, 8)
                h0 = self.rot_now('head', f - 6)
                self.k('head', f - 6, rot=h0)
                self.k('head', f + 4, rot=(hx, rng.uniform(-2, 2), hz))
                for s in 'LR':                     # eyes get there first, then settle as the head catches up
                    self.k('eye_' + s, f - 6, rot=(0, 0, 0))
                    self.k('eye_' + s, f - 3, rot=((hx - h0[0]) * 0.6, 0, (hz - h0[2]) * 0.7))
                    self.k('eye_' + s, f + 6, rot=(rng.uniform(-1.5, 1.5), 0, rng.uniform(-2, 2)))
                if abs(hz - h0[2]) > 10 and rng.random() < 0.6:
                    self.blink(f - 4)              # people blink on bigger head turns
                f += int(rng.uniform(1.6, 3.2) * FPS)
        self.blinks(f0, f1)

    # ------------------------------------------------------------ locomotion
    def walk(self, f0, path, speed=1.15, run=False, carry_side=None, end_facing=None):
        """walk (or run) along 2D points from the current root position. Returns the end frame.
        Stride is derived from the leg length so feet do not slide (stance phase is linear in hip angle)."""
        pos0, fa0 = self.root_at(f0)
        pts = [Vector((pos0.x, pos0.y))] + [Vector(p[:2]) for p in path]
        segs = [(pts[i], pts[i + 1]) for i in range(len(pts) - 1)]
        total = sum((b - a).length for a, b in segs)
        if total < 1e-3:
            return f0
        amp = 34 if run else 22                                   # hip swing amplitude (deg)
        L = self.thigh + self.shin
        step = 2 * L * math.sin(amp * D2R) * (1.25 if run else 1.0)   # metres per step
        speed = speed * (2.6 if run else 1.0)
        cycle = 2 * step / speed                                  # seconds per 2 steps
        dur = total / speed
        accel = 0.35                                              # seconds to start/stop
        n = int(round(dur * FPS)) + int(accel * FPS)
        stance = 0.62 if not run else 0.42
        z0 = pos0.z
        lean = 10 if run else 2.5

        def along(s):
            for a, b in segs:
                l = (b - a).length
                if s <= l:
                    return a + (b - a) * (s / l), (b - a).normalized()
                s -= l
            a, b = segs[-1]
            return b, (b - a).normalized()

        prev_face = fa0
        for i in range(n + 1):
            f = f0 + i
            t = i / FPS
            # ease in/out of the distance
            tt = min(t, dur + accel)
            s = speed * max(0.0, tt - accel * 0.5)
            ramp = min(1.0, t / accel, max(0.0, (dur + accel - t) / accel)) if t > 0 else 0.0
            s = min(total, s)
            p, tan = along(s)
            face = math.degrees(math.atan2(tan.x, -tan.y))
            # unwrap + smooth turning
            while face - prev_face > 180: face -= 360
            while face - prev_face < -180: face += 360
            face = prev_face + (face - prev_face) * 0.35 if i else face
            prev_face = face
            ph = (t / cycle) % 1.0
            legs = {}
            for side, off in (('L', 0.0), ('R', 0.5)):
                q = (ph + off) % 1.0
                if q < stance:   # foot on the ground: hip goes from +amp (forward) to -amp linearly
                    k = q / stance; hip = (1 - 2 * k) * amp; knee = 6 + 8 * math.sin(k * math.pi) * (1.5 if run else 1)
                    foot = -hip * 0.85 - knee * 0.3 + (-12 * max(0, k - 0.8) / 0.2 if not run else 0)
                else:            # swing: fast ease back to forward, knee lifts
                    k = (q - stance) / (1 - stance); e = 0.5 - 0.5 * math.cos(k * math.pi)
                    hip = (-1 + 2 * e) * amp; knee = (62 if run else 48) * math.sin(k * math.pi)
                    foot = 18 * math.sin(k * math.pi) - hip * 0.3
                legs[side] = (-hip * ramp, knee * ramp + 2, foot * ramp)
            bob = (0.035 if run else 0.022) * ramp * (0.5 - 0.5 * math.cos(ph * 4 * math.pi))
            dip = (0.03 if run else 0.012) * ramp
            self.k('root', f, loc=(p.x, p.y, z0 - dip + bob), rot=(0, 0, face))
            for side in 'LR':
                hp, kn, ft = legs[side]
                self.k('hip_' + side, f, rot=(hp, 0, 0)); self.k('knee_' + side, f, rot=(kn, 0, 0)); self.k('foot_' + side, f, rot=(ft, 0, 0))
            self.k('spine', f, rot=(lean * ramp, 0, 4 * ramp * math.sin(ph * 2 * math.pi)))
            self.k('head', f, rot=(-lean * 0.5 * ramp, 0, -3 * ramp * math.sin(ph * 2 * math.pi)))
            if i % 2 == 0:
                for side, off in (('L', 0.5), ('R', 0.0)):          # arms counter-swing the legs
                    if self.carry.get(side) or side == carry_side:
                        continue
                    sg = -1 if side == 'L' else 1
                    sw = math.sin(((ph + off) % 1.0) * 2 * math.pi) * (0.55 if run else 0.32) * ramp
                    self.arm(f, side, (sg * 0.14, -sw, -1), (sg * 0.04, -sw * 1.3 - (0.9 if run else 0.15), -1 if not run else -0.4))
        fe = f0 + n
        for side in 'LR':
            self.k('hip_' + side, fe + 4, rot=(0, 0, 0)); self.k('knee_' + side, fe + 4, rot=(2, 0, 0)); self.k('foot_' + side, fe + 4, rot=(0, 0, 0))
        if end_facing is not None:
            self.turn(fe + 2, end_facing, 10)
        if not run:
            self.arms_rest(fe + 6)
        self.events.append((f0, 'run' if run else 'walk'))
        return fe

    def run(self, f0, path, speed=1.15, **kw):
        return self.walk(f0, path, speed, run=True, **kw)

    def turn(self, f, to_deg, dur=12):
        """turn on the spot with small stepping (hips alternate) and the head leading"""
        pos, fa = self.root_at(f)
        while to_deg - fa > 180: to_deg -= 360
        while to_deg - fa < -180: to_deg += 360
        self.k('root', f, loc=pos, rot=(0, 0, fa))
        self.k('head', f, rot=self.rot_now('head', f))
        self.k('head', f + dur // 3, rot=(0, 0, max(-40, min(40, (to_deg - fa) * 0.4))))
        self.k('root', f + dur, loc=pos, rot=(0, 0, to_deg))
        self.k('head', f + dur + 4, rot=(0, 0, 0))
        for i, s in enumerate('LR'):
            fm = f + dur // 3 + i * dur // 3
            self.k('hip_' + s, f, rot=(0, 0, 0)); self.k('hip_' + s, fm, rot=(-14, 0, 0)); self.k('hip_' + s, fm + dur // 3, rot=(0, 0, 0))
            self.k('knee_' + s, fm, rot=(22, 0, 0)); self.k('knee_' + s, fm + dur // 3, rot=(2, 0, 0))
        self.events.append((f, f'turn:{to_deg:.0f}'))
        return f + dur

    def sit(self, f, seat, seat_h=None, dur=26):
        """sit on a seat point (world xyz of the seat surface). Anticipation: lean forward, look down, lower."""
        pos, fa = self.root_at(f)
        seat = Vector(seat); seat_h = seat.z if seat_h is None else seat_h
        fwd = Vector((math.sin(fa * D2R), -math.cos(fa * D2R), 0))
        self.hold(f)
        self.k('spine', f + dur // 3, rot=(28, 0, 0)); self.k('head', f + dur // 3, rot=(-12, 0, 0))
        mid = (pos + seat) * 0.5
        self.k('root', f + dur // 2, loc=(mid.x, mid.y, (pos.z + seat_h + 0.12) * 0.5), rot=(0, 0, fa))
        for s in 'LR':
            self.k('hip_' + s, f + dur // 2, rot=(-55, 0, 0)); self.k('knee_' + s, f + dur // 2, rot=(65, 0, 0))
            self.k('hip_' + s, f + dur, rot=(-88, 0, 0)); self.k('knee_' + s, f + dur, rot=(88, 0, 0)); self.k('foot_' + s, f + dur, rot=(0, 0, 0))
        self.k('root', f + dur, loc=(seat.x + fwd.x * 0.02, seat.y + fwd.y * 0.02, seat_h + 0.1), rot=(0, 0, fa))
        self.k('spine', f + dur, rot=(-2, 0, 0)); self.k('spine', f + dur + 8, rot=(2, 0, 0)); self.k('head', f + dur + 6, rot=(0, 0, 0))
        for s in 'LR':
            sg = -1 if s == 'L' else 1
            self.arm(f + dur, s, (sg * 0.2, -0.35, -1), (sg * 0.15, -1, -0.25))
        self.events.append((f, 'sit'))
        return f + dur + 8

    def stand_up(self, f, to_xy=None, dur=26):
        pos, fa = self.root_at(f)
        fwd = Vector((math.sin(fa * D2R), -math.cos(fa * D2R), 0))
        self.hold(f)
        self.k('spine', f + dur // 3, rot=(32, 0, 0))
        for s in 'LR':
            self.k('hip_' + s, f + dur // 3, rot=(-80, 0, 0)); self.k('knee_' + s, f + dur // 3, rot=(80, 0, 0))
            self.k('hip_' + s, f + dur, rot=(0, 0, 0)); self.k('knee_' + s, f + dur, rot=(2, 0, 0))
        end = Vector(to_xy) if to_xy else (Vector((pos.x, pos.y)) + Vector((fwd.x, fwd.y)) * 0.18)
        self.k('root', f + dur, loc=(end.x, end.y, self.R.floor + self.hip_h), rot=(0, 0, fa))
        self.k('spine', f + dur, rot=(-2, 0, 0)); self.k('spine', f + dur + 8, rot=(0, 0, 0))
        self.arms_rest(f + dur)
        self.events.append((f, 'stand_up'))
        return f + dur + 8

    def jump(self, f, height=0.35, forward=0.0):
        pos, fa = self.root_at(f)
        fwd = Vector((math.sin(fa * D2R), -math.cos(fa * D2R), 0)) * forward
        self.hold(f)
        crouch = 8; air = int(2 * math.sqrt(2 * height / 9.81) * FPS) + 2
        z = pos.z
        # anticipation: crouch, arms back
        self.k('root', f + crouch, loc=(pos.x, pos.y, z - 0.16), rot=(0, 0, fa))
        for s in 'LR':
            sg = -1 if s == 'L' else 1
            self.k('hip_' + s, f + crouch, rot=(-40, 0, 0)); self.k('knee_' + s, f + crouch, rot=(75, 0, 0)); self.k('foot_' + s, f + crouch, rot=(-30, 0, 0))
            self.arm(f + crouch, s, (sg * 0.2, 0.7, -1), (sg * 0.1, 0.5, -1))
        self.k('spine', f + crouch, rot=(25, 0, 0))
        # push off + apex
        top = pos + fwd * 0.5 + Vector((0, 0, height))
        self.k('root', f + crouch + 3, loc=(pos.x, pos.y, z + 0.05), rot=(0, 0, fa))
        self.k('root', f + crouch + air // 2, loc=(top.x, top.y, z + height), rot=(0, 0, fa))
        for s in 'LR':
            sg = -1 if s == 'L' else 1
            self.k('hip_' + s, f + crouch + 3, rot=(5, 0, 0)); self.k('knee_' + s, f + crouch + 3, rot=(5, 0, 0)); self.k('foot_' + s, f + crouch + 3, rot=(35, 0, 0))
            self.k('hip_' + s, f + crouch + air // 2, rot=(-20, 0, 0)); self.k('knee_' + s, f + crouch + air // 2, rot=(35, 0, 0))
            self.arm(f + crouch + 3, s, (sg * 0.3, -0.6, 1), (sg * 0.2, -0.3, 1))
        self.k('spine', f + crouch + 3, rot=(-6, 0, 0))
        # landing: absorb + settle
        land = pos + fwd
        fl = f + crouch + air
        self.k('root', fl, loc=(land.x, land.y, z), rot=(0, 0, fa))
        self.k('root', fl + 5, loc=(land.x, land.y, z - 0.14), rot=(0, 0, fa))
        self.k('root', fl + 16, loc=(land.x, land.y, z), rot=(0, 0, fa))
        for s in 'LR':
            self.k('hip_' + s, fl + 5, rot=(-35, 0, 0)); self.k('knee_' + s, fl + 5, rot=(60, 0, 0)); self.k('foot_' + s, fl + 5, rot=(-25, 0, 0))
            self.k('hip_' + s, fl + 16, rot=(0, 0, 0)); self.k('knee_' + s, fl + 16, rot=(2, 0, 0)); self.k('foot_' + s, fl + 16, rot=(0, 0, 0))
        self.k('spine', fl + 5, rot=(20, 0, 0)); self.k('spine', fl + 16, rot=(0, 0, 0))
        self.arms_rest(fl + 16)
        self.events.append((f, 'jump'))
        return fl + 16

    def fall(self, f, direction='back', dur=20):
        """lose balance and fall to lying (back or front). Ends lying on the floor."""
        pos, fa = self.root_at(f)
        self.hold(f)
        sgn = 1 if direction == 'back' else -1
        fwd = Vector((math.sin(fa * D2R), -math.cos(fa * D2R), 0))
        # stumble (anticipation), arms fly up
        self.k('spine', f + 6, rot=(-12 * sgn, 0, 6)); self.k('head', f + 6, rot=(10 * sgn, 0, 0))
        for s in 'LR':
            sg = -1 if s == 'L' else 1
            self.arm(f + 8, s, (sg * 0.8, 0.3 * sgn, 0.6), (sg * 0.5, 0.2, 0.9))
        # rotate the whole body about the feet: root tips over
        end = pos - fwd * sgn * 0.85
        self.k('root', f + dur, loc=(end.x, end.y, self.R.floor + 0.12), rot=(-88 * sgn, 0, fa))
        self.k('root', f + dur + 4, loc=(end.x, end.y, self.R.floor + 0.14), rot=(-86 * sgn, 0, fa))    # bounce
        self.k('root', f + dur + 9, loc=(end.x, end.y, self.R.floor + 0.12), rot=(-88 * sgn, 0, fa))
        for s in 'LR':
            self.k('hip_' + s, f + dur, rot=(-15 if sgn > 0 else 10, 0, 0)); self.k('knee_' + s, f + dur, rot=(25, 0, 0))
        self.k('spine', f + dur, rot=(0, 0, 0)); self.k('head', f + dur + 3, rot=(-10 * sgn, 0, 0)); self.k('head', f + dur + 9, rot=(0, 0, 0))
        self.events.append((f, 'fall:' + direction))
        return f + dur + 9

    def lie_flat(self, f, at_xy=None, facing=None, dur=30):
        """controlled: kneel, then lie face-up, arms by the sides (elevator safety pose)"""
        pos, fa = self.root_at(f); fa = fa if facing is None else facing
        self.hold(f)
        self.k('root', f + dur // 2, loc=(pos.x, pos.y, self.R.floor + self.hip_h * 0.6), rot=(0, 0, fa))
        for s in 'LR':
            self.k('hip_' + s, f + dur // 2, rot=(-60, 0, 0)); self.k('knee_' + s, f + dur // 2, rot=(110, 0, 0))
        xy = Vector(at_xy) if at_xy else Vector((pos.x, pos.y))
        self.k('root', f + dur, loc=(xy.x, xy.y, self.R.floor + 0.11), rot=(-90, 0, fa))
        for s in 'LR':
            sg = -1 if s == 'L' else 1
            self.k('hip_' + s, f + dur, rot=(0, 0, 0)); self.k('knee_' + s, f + dur, rot=(0, 0, 0))
            self.arm(f + dur, s, (sg * 0.35, 0, -1), (sg * 0.3, 0, -1))
        self.events.append((f, 'lie_flat'))
        return f + dur

    # ------------------------------------------------------------ gestures
    def point(self, f, target, side=None, hold=24):
        if side is None:
            pos, fa = self.root_at(f)
            loc = Matrix.Rotation(-fa * D2R, 3, 'Z') @ (Vector(target) - pos)
            side = 'R' if loc.x >= 0 else 'L'
        hw = world_at(getattr(self.R, 'sh_' + side), f).translation
        T = hw + (Vector(target) - hw).normalized() * (self.upper[side] + self.fore[side]) * 0.98
        self.hold(f, ['spine', 'head'])
        self.reach(f + 8, side, T); self.fingers(f, side, 0.0); self.fingers(f + 8, side, 0.85, thumb=0.7)
        self._index_extend(f + 8, side)
        self.look(f, target=target, dur=6)
        self.reach(f + 8 + hold, side, T)
        self.arms_rest(f + 8 + hold + 10, side); self.fingers(f + 8 + hold + 10, side, 0.15)
        self.events.append((f, 'point'))
        return f + hold + 18

    def _index_extend(self, f, side):
        if not self.rig:
            return
        ms = self.side_mh[side]
        for j in range(1, 4):
            pb = self.rig.pose.bones.get(f'finger2-{j}.{ms}')
            if pb:
                pb.rotation_euler = (0, 0, 0); pb.keyframe_insert('rotation_euler', frame=f)

    def gesture(self, f, kind='explain', side='R', dur=20):
        """presenter gestures (the narrator talks, the character acts): explain (open palm), present (offer toward a
        thing), emphasis (two beats), count, shrug, wave, thumbs_up, think_chin, facepalm, scratch_head, stop.
        Every gesture has an anticipation dip, an overshoot-and-settle, a trailing wrist and a chest turn."""
        sg = -1 if side == 'L' else 1
        P = {
            'explain': [((sg * 0.22, -0.35, -0.9), (sg * 0.18, -1.0, 0.12)), ((sg * 0.3, -0.3, -0.9), (sg * 0.4, -0.95, 0.3)),
                        ((sg * 0.24, -0.38, -0.9), (sg * 0.25, -1.0, 0.05))],
            'count': [((sg * 0.3, -0.4, -0.6), (sg * 0.05, -0.3, 1.0))],
            'shrug': [((sg * 0.6, -0.2, -0.75), (sg * 0.9, -0.6, 0.3))],
            'wave': [((sg * 0.85, -0.25, 0.0), (sg * 0.15, -0.25, 1.0))],   # elbow at shoulder height, hand by the head
            'scratch_head': [((sg * 0.55, -0.35, 0.75), (-sg * 0.85, 0.3, 0.3))],   # elbow out-up, hand back at the side of the head   # elbow forward-up, hand at the side of the head
            'facepalm': [((sg * 0.25, -0.8, -0.4), (-sg * 0.25, -0.2, 1.0))],
            'stop': [((sg * 0.25, -0.95, -0.2), (sg * 0.05, -1.0, 0.1))],
            'present': [((sg * 0.3, -0.35, -0.88), (sg * 0.55, -0.85, 0.15))],      # open palm toward the thing
            'thumbs_up': [((sg * 0.15, -0.3, -0.95), (sg * 0.05, -0.85, 0.5))],          # fist in front of the chest
            'think_chin': [((sg * 0.12, -0.7, -0.7), (-sg * 0.35, -0.3, 0.9))],
            'emphasis': [((sg * 0.25, -0.4, -0.85), (sg * 0.15, -0.95, 0.35)), ((sg * 0.25, -0.38, -0.88), (sg * 0.18, -1.0, -0.05))],
        }[kind]
        self.hold(f, ['spine', 'head'])
        palm_up = kind in ('explain', 'shrug', 'stop', 'present', 'emphasis')
        rng = self.rng
        # anticipation: the arm drops/draws back a little before it moves (reads as intent, not a robot)
        self.arm(f + 2, side, (sg * 0.12, 0.12, -1), (sg * 0.05, -0.25, -1), (10, 0, 0))
        step = dur // max(1, len(P))
        for i, (u, fo) in enumerate(P):
            t = f + 6 + i * step + (rng.randint(-1, 1) if i else 0)
            hand = (-14, 0, -40 * sg) if palm_up else (0, 0, 0)
            U, FO = Vector(u), Vector(fo)
            # overshoot past the pose, then settle: the hand arrives with weight; the wrist trails by a few frames
            self.arm(t, side, tuple(U), tuple(FO + (FO - Vector((sg * 0.04, -0.36, -1))) * 0.08), (hand[0] - 14, hand[1], hand[2] * 0.6))
            self.arm(t + 4, side, u, fo, hand)
        # the chest turns into the gesture and the head follows a beat later
        sp = self.rot_now('spine', f)
        if kind not in ('scratch_head', 'facepalm'):
            self.k('spine', f + 8, rot=(sp[0] + 1.5, sp[1], sp[2] + 5 * sg)); self.k('spine', f + dur + 10, rot=sp)
        if kind == 'present':
            self.fingers(f + 6, side, 0.05, thumb=0.0, spread=0.7)
            self.k('head', f + 10, rot=(2, 0, 10 * sg)); self.k('head', f + dur + 6, rot=(0, 0, 0))
        if kind == 'thumbs_up':
            self.fingers(f + 6, side, 1.0, thumb=0.0)
            self.k('head', f + 9, rot=(4, -4 * sg, 0)); self.k('head', f + dur + 6, rot=(0, 0, 0))
            self.face(f + 6, 'proud', 0.9)
        if kind == 'think_chin':
            self.fingers(f + 6, side, 0.6, thumb=0.3)
            self.k('head', f + 10, rot=(-6, 8 * sg, -6 * sg)); self.k('head', f + dur + 6, rot=(0, 0, 0))
            self.face(f + 6, 'thinking', 1.0)
        if kind == 'emphasis':
            self.k('head', f + 6 + step, rot=(6, 0, 0)); self.k('head', f + 12 + step, rot=(1, 0, 0))
        if kind == 'wave':                     # the forearm swings from the elbow, the hand trails it (overlap)
            u = (sg * 0.85, -0.25, 0.0)
            for i in range(3):
                self.arm(f + 10 + i * 8, side, u, (sg * 0.55, -0.25, 0.85), (0, 0, -12 * sg))
                self.arm(f + 14 + i * 8, side, u, (-sg * 0.1, -0.25, 1.0), (0, 0, 14 * sg))
            self.fingers(f + 6, side, 0.05, thumb=0.1)
            self.k('head', f + 8, rot=(0, -4 * sg, 4 * sg))
        if kind in ('explain', 'count', 'stop', 'present', 'emphasis'):
            if kind != 'present': self.fingers(f + 6, side, 0.12, thumb=0.08, spread=0.4)
            other = 'L' if side == 'R' else 'R'; so = -sg       # the other hand lifts a little in sympathy
            self.arm(f + 9, other, (so * 0.07, -0.05, -1), (so * 0.02, -0.55, -0.85), (0, 0, 0))
            self.arms_rest(f + dur + 12, other)
        if kind == 'shrug':
            other = 'L' if side == 'R' else 'R'; so = -sg
            self.arm(f + 6, other, (so * 0.6, -0.2, -0.75), (so * 0.9, -0.6, 0.3), (0, 0, -40 * so))
            self.k('head', f + 6, rot=(0, 12, 0)); self.k('head', f + dur, rot=(0, 0, 0))
            for sd in 'LR':                    # the shrug is in the shoulders: both rise, hold, drop
                self.shoulder(f + 9, sd, 0.05, 0.01); self.shoulder(f + dur - 2, sd, 0.042, 0.008)
            self.arms_rest(f + dur + 8, other)
        if kind == 'scratch_head':
            self.k('head', f + 8, rot=(-8, 10, 8))
            for i in range(3):
                self.k('hand_' + side, f + 10 + i * 4, rot=(15, 0, 0)); self.k('hand_' + side, f + 12 + i * 4, rot=(-15, 0, 0))
            self.k('head', f + dur + 6, rot=(0, 0, 0))
        self.arms_rest(f + dur + 8, side)
        self.events.append((f, 'gesture:' + kind))
        return f + dur + 8

    # ------------------------------------------------------------ motion capture
    def mocap(self, f, clip, amount=1.0, dur=None, speed=1.0, mirror=False, arms='LR', body=True, blend=6):
        """Play a recorded human upper-body motion (assets/mocap/<clip>.json, made by scripts/mocap_import.py from
        the free CMU database): arm directions, chest and head turns. The legs keep the procedural stance, so the
        feet stay planted. amount < 1 tones it down, mirror swaps left/right, dur loops or cuts the clip (frames).
        Returns the frame the actor is back at rest."""
        import json as _j, os as _o
        C = _j.load(open(_o.path.join(_o.path.dirname(_o.path.abspath(__file__)), '..', '..', 'assets', 'mocap', clip + '.json')))
        n = C['frames']; total = int(dur) if dur else int(n / speed)
        sw = {'L': 'R', 'R': 'L'}

        def vec(kind, side, j):
            src = sw[side] if mirror else side
            v = Vector(C[kind + '_' + src][j])
            if mirror: v.x = -v.x
            return v
        med = lambda key: [sorted(r[i] for r in C[key])[n // 2] for i in range(3)]
        msp, mhd = med('spine'), med('head')
        self.hold(f)
        sp0, nk0, hd0 = self.rot_now('spine', f), self.rot_now('neck', f), self.rot_now('head', f)
        rest = {'L': (Vector((-0.1, 0.07, -1)), Vector((-0.04, -0.36, -1))), 'R': (Vector((0.1, 0.07, -1)), Vector((0.04, -0.36, -1)))}
        for sd in arms:
            self.fingers(f + blend, sd, 0.22, thumb=0.15)
        for i in range(0, total, 2):
            t = f + blend + i; j = int(i * speed) % n
            for sd in arms:
                u, fo = vec('upper', sd, j), vec('fore', sd, j)
                if amount < 1:
                    u = rest[sd][0].normalized().lerp(u, amount); fo = rest[sd][1].normalized().lerp(fo, amount)
                self.arm(t, sd, tuple(u), tuple(fo))
            if body:
                cs, ch = C['spine'][j], C['head'][j]
                sx = -1 if mirror else 1
                self.k('spine', t, rot=(sp0[0] + 0.8 * amount * (cs[0] - msp[0]), sp0[1] + sx * 0.8 * amount * (cs[1] - msp[1]),
                                        sp0[2] + sx * 0.8 * amount * (cs[2] - msp[2])))
                dh = [amount * (ch[k] - mhd[k]) * (sx if k else 1) for k in range(3)]
                self.k('neck', t, rot=(nk0[0] + 0.4 * dh[0], nk0[1] + 0.4 * dh[1], nk0[2] + 0.4 * dh[2]))
                self.k('head', t, rot=(hd0[0] + 0.6 * dh[0], hd0[1] + 0.6 * dh[1], hd0[2] + 0.6 * dh[2]))
        e = f + blend + total
        self.arms_rest(e + 10, arms)
        if body:
            self.k('spine', e + 10, rot=sp0); self.k('neck', e + 10, rot=nk0); self.k('head', e + 10, rot=hd0)
        self.events.append((f, 'mocap:' + clip))
        return e + 10

    # ------------------------------------------------------------ object interaction
    def grab(self, f, prop_root, side='R', point='grip', reach_frames=12, hand=None):
        """reach the prop's interaction point, close the fingers, then the prop follows the hand (Child Of, keyed)"""
        import bpy as _b
        ip = _b.data.objects.get(f'{prop_root.name}.{point}')
        tgt = world_at(ip, f).translation if ip else world_at(prop_root, f).translation
        sg = -1 if side == 'L' else 1
        hand = hand if hand is not None else (-10, 0, 0)
        self.hold(f - reach_frames, ['spine', 'head'])
        self.fingers(f - reach_frames, side, 0.1)
        self.look(f - reach_frames, target=tgt, dur=6)
        # anticipation: lean toward it
        pos, fa = self.root_at(f)
        self.k('spine', f - 2, rot=(10, 0, 0))
        # wrist sits behind and slightly outside the grip point, so the palm wraps the object
        wrist = tgt + (Matrix.Rotation(fa * D2R, 3, 'Z') @ Vector((sg * 0.068, 0.03, -0.012)))   # side grip: palm against the glass, wrist outside it
        self.reach(f, side, wrist, hand)
        self.fingers(f - 3, side, 0.05, spread=0.6); self.fingers(f + 3, side, 0.55, thumb=0.5)
        self.attach(f + 2, prop_root, side)
        self.carry[side] = prop_root
        self.events.append((f, f'grab:{prop_root.name}'))
        return f + 4

    def attach(self, f, prop_root, side):
        hand = getattr(self.R, 'hand_' + side)
        c = prop_root.constraints.new('CHILD_OF'); c.target = hand; c.name = f'hold_{self.R.name}_{side}_{f}'
        # location only: the prop keeps its own (keyed) orientation, so a glass stays upright unless we tilt it
        c.use_rotation_x = c.use_rotation_y = c.use_rotation_z = False
        c.use_scale_x = c.use_scale_y = c.use_scale_z = False
        Hw = world_at(hand, f)
        c.inverse_matrix = Matrix.Translation(-Hw.translation)
        self.hold_offset = getattr(self, 'hold_offset', {})
        self.hold_offset[side] = world_at(prop_root, f).translation - Hw.translation
        prop_root.rotation_mode = 'XYZ'; prop_root.keyframe_insert('rotation_euler', frame=f)
        # make the prop's own keys hold its pre-grab world position until (and after) the switch
        Pw = world_at(prop_root, f)
        prop_root.location = Pw.translation; prop_root.keyframe_insert('location', frame=f)
        c.influence = 0.0; c.keyframe_insert('influence', frame=f - 1)
        c.influence = 1.0; c.keyframe_insert('influence', frame=f)
        for fc in core.fcurves(prop_root):
            if fc.data_path.endswith('influence'):
                for kp in fc.keyframe_points:
                    kp.interpolation = 'CONSTANT'
        return c

    def release(self, f, side, place_at=None, settle=8):
        """put the held prop down at world point place_at (or where it is) and let go"""
        prop_root = self.carry.get(side)
        if not prop_root:
            return f
        if place_at is not None:
            self.reach(f, side, Vector(place_at) + Vector((0, 0, 0.06)))
        self.fingers(f, side, 0.55, thumb=0.5); self.fingers(f + 4, side, 0.05)
        # world position at release becomes the prop's own key, then the constraint switches off
        cons = [c for c in prop_root.constraints if c.type == 'CHILD_OF' and c.target == getattr(self.R, 'hand_' + side)]
        c = cons[-1]
        bpy.context.scene.frame_set(f)
        Pw = prop_root.matrix_world.copy()
        if place_at is not None:
            Pw.translation = Vector(place_at)
        prop_root.location = Pw.translation; prop_root.rotation_euler = Pw.to_euler(); prop_root.keyframe_insert('location', frame=f + 1)
        prop_root.keyframe_insert('rotation_euler', frame=f + 1)
        c.influence = 1.0; c.keyframe_insert('influence', frame=f)
        c.influence = 0.0; c.keyframe_insert('influence', frame=f + 1)
        for fc in core.fcurves(prop_root):
            if fc.data_path.endswith('influence'):
                for kp in fc.keyframe_points:
                    kp.interpolation = 'CONSTANT'
        self.carry[side] = None
        self.arms_rest(f + settle + 8, side)
        self.events.append((f, f'release:{prop_root.name}'))
        return f + settle

    def mouth_point(self, f, ahead=0.0, down=0.0):
        """world position of the lips at frame f (+ahead metres in front, -down below)"""
        hm = world_at(self.R.head, f)
        pos, fa = self.root_at(f)
        fwd = Matrix.Rotation(fa * D2R, 3, 'Z') @ Vector((0, -1, 0))
        return hm @ self.mouth_local + fwd * ahead + Vector((0, 0, -down))

    def tilt(self, prop_root, f, deg):
        """tilt a held prop's top toward the character's face by deg (about the character's lateral axis)"""
        pos, fa = self.root_at(f)
        fw = Matrix.Rotation(fa * D2R, 3, 'Z') @ Vector((0, -1, 0))
        axis = fw.cross(Vector((0, 0, 1))).normalized()
        prop_root.rotation_euler = Matrix.Rotation(deg * D2R, 3, axis).to_euler()
        prop_root.keyframe_insert('rotation_euler', frame=f)
        return Matrix.Rotation(deg * D2R, 3, axis)

    def drink(self, f, prop_root=None, side='R', dur=40, liquid=None, rim=None):
        """lift the held glass/bottle, tilt it to the lips, sip (liquid level drops, throat swallows), lower it.
        The hand target is solved from where the RIM must be (at the lips), not guessed."""
        prop_root = prop_root or self.carry.get(side)
        sg = -1 if side == 'L' else 1
        off = getattr(self, 'hold_offset', {}).get(side, Vector((0, 0, 0)))
        import bpy as _b
        rim_ob = _b.data.objects.get(prop_root.name + '.rim') or _b.data.objects.get(prop_root.name + '.mouth')
        rim_h = rim_ob.location.z if rim_ob else 0.13
        up = f + 14; sip = up + 8; peak = up + dur // 2; down = peak + 14
        self.k('head', f, rot=self.rot_now('head', f))
        self.tilt(prop_root, f, 0)
        # 1) lift to chin height, upright
        lips = self.mouth_point(up, 0.02, 0.0)
        T0 = self.tilt(prop_root, up, 10)
        self.reach(up, side, lips - T0 @ Vector((0, 0, rim_h)) - off + Vector((0, 0, -0.04)) + (Matrix.Rotation(self.root_at(up)[1] * D2R, 3, 'Z') @ Vector((0, -0.05, 0))), DRINK_HAND(sg))
        # 2) rim to lips, tip head and glass back
        self.k('head', sip, rot=(-10, 0, 0)); self.k('head', peak, rot=(-22, 0, 0))
        for fr, deg in ((sip, 35), (peak, 62)):
            T = self.tilt(prop_root, fr, deg)
            lips = self.mouth_point(fr, 0.012, 0.005)
            self.reach(fr, side, lips - T @ Vector((0, 0, rim_h)) - off, DRINK_HAND(sg))
        self.face(f + 8, 'drink'); self.face(peak + 4, 'neutral')
        for i in range(4):     # swallow rhythm on the neck
            self.k('neck', sip + 2 + i * 6, rot=(2, 0, 0)); self.k('neck', sip + 5 + i * 6, rot=(-1, 0, 0))
        liq = liquid or _b.data.objects.get(prop_root.name + '_liquid')
        if liq:
            liq.keyframe_insert('scale', frame=sip)
            liq.scale = (1, 1, 0.3); liq.keyframe_insert('scale', frame=peak)
        # 3) lower, satisfied exhale
        self.k('head', down, rot=(2, 0, 0)); self.k('head', down + 8, rot=(0, 0, 0))
        T = self.tilt(prop_root, down, 0)
        self.reach(down, side, self.mouth_point(down, 0.24, 0.34) - off * 0.5, (0, 0, -35 * sg))   # glass lowered to chest height, in front
        self.face(down + 2, 'smile', 0.6)
        self.events.append((f, 'drink'))
        return down + 8

    def eat(self, f, side='R', bites=2):
        sg = -1 if side == 'L' else 1
        t = f
        for i in range(bites):
            self.reach(t + 10, side, self.mouth_point(t + 10, 0.06, 0.04), (30, 0, -60 * sg))
            self.reach(t + 22, side, self.mouth_point(t + 22, 0.3, 0.5), (0, 0, -60 * sg))
            for j in range(4):
                self._sk('open', 0.3, t + 12 + j * 5); self._sk('open', 0.05, t + 14 + j * 5)
            t += 28
        self.events.append((f, 'eat'))
        return t

    def open_door(self, f, door_root, side='R', angle=85, dur=30):
        import bpy as _b
        hinge = _b.data.objects.get(door_root.name + '.hinge')
        hp = _b.data.objects.get(door_root.name + '.handle')
        H = world_at(hp, f).translation if hp else world_at(door_root, f).translation
        self.look(f - 10, target=H, dur=6)
        self.reach(f, side, H); self.fingers(f, side, 0.6)
        if hinge:
            hinge.rotation_mode = 'XYZ'
            hinge.rotation_euler = (0, 0, 0); hinge.keyframe_insert('rotation_euler', frame=f + 2)
            hinge.rotation_euler = (0, 0, -6 * D2R); hinge.keyframe_insert('rotation_euler', frame=f + 6)       # unlatch
            hinge.rotation_euler = (0, 0, angle * 1.06 * D2R); hinge.keyframe_insert('rotation_euler', frame=f + dur)
            hinge.rotation_euler = (0, 0, angle * D2R); hinge.keyframe_insert('rotation_euler', frame=f + dur + 8)  # settle
        self.k('spine', f + dur // 2, rot=(6, 0, -10)); self.k('spine', f + dur, rot=(0, 0, 0))
        self.fingers(f + dur // 2, side, 0.1); self.arms_rest(f + dur // 2 + 10, side)
        self.events.append((f, 'open_door'))
        return f + dur + 8

    def press(self, f, point, side='R'):
        """press a button (finger push with recoil)"""
        P = Vector(point)
        pos, fa = self.root_at(f)
        back = Matrix.Rotation(fa * D2R, 3, 'Z') @ Vector((0, 0.08, 0))
        self.look(f - 8, target=P, dur=5)
        self.reach(f - 2, side, P + back * 1.2); self.fingers(f - 6, side, 0.85, thumb=0.7); self._index_extend(f - 6, side)
        self.reach(f + 3, side, P + back * 0.55); self.reach(f + 8, side, P + back * 1.3)
        self.arms_rest(f + 22, side); self.fingers(f + 22, side, 0.15)
        self.events.append((f, 'press'))
        return f + 22

    # ------------------------------------------------------------ reactions (body + face, with anticipation)
    def react(self, f, kind='surprised', intensity=1.0, settle=30):
        """settle: frames to hold the reaction before relaxing back (None = keep it)"""
        I = intensity
        self.hold(f, ['spine', 'head', 'neck', 'root'])
        pos, fa = self.root_at(f)
        back = Matrix.Rotation(fa * D2R, 3, 'Z') @ Vector((0, 0.08 * I, 0))
        if kind in ('surprised', 'shock'):
            self.k('spine', f + 2, rot=(4, 0, 0))                                   # tiny anticipation
            self.k('spine', f + 7, rot=(-9 * I, 0, 0)); self.k('head', f + 7, rot=(-8 * I, 0, 0))
            self.k('root', f + 8, loc=pos + back, rot=(0, 0, fa))
            for s in 'LR':
                sg = -1 if s == 'L' else 1
                self.arm(f + 8, s, (sg * 0.32, -0.45, -0.8), (sg * 0.12, -0.55, 0.8), (0, 0, -30 * sg))
                self.fingers(f + 8, s, 0.0, spread=1.0)
            self.face(f + 5, 'shock' if kind == 'shock' else 'surprised', I)
            self.k('spine', f + 22, rot=(-4 * I, 0, 0)); self.k('head', f + 22, rot=(-3, 0, 0))
        elif kind == 'fear':
            self.k('spine', f + 8, rot=(14 * I, 0, 0)); self.k('head', f + 8, rot=(8, 0, 0))
            self.k('root', f + 8, loc=pos + back - Vector((0, 0, 0.05)), rot=(0, 0, fa))
            for s in 'LR':
                sg = -1 if s == 'L' else 1
                self.arm(f + 8, s, (sg * 0.25, -0.8, -0.3), (-sg * 0.2, -0.5, 0.85), (0, 0, -60 * sg))
                self.k('knee_' + s, f + 8, rot=(14, 0, 0)); self.k('hip_' + s, f + 8, rot=(-8, 0, 0))
            self.face(f + 4, 'fear', I)
            for i in range(6):    # trembling
                self.k('head', f + 10 + i * 3, rot=(8 + (1 if i % 2 else -1), 0, (1.5 if i % 2 else -1.5)))
        elif kind == 'angry':
            self.k('spine', f + 6, rot=(8, 0, 0)); self.k('head', f + 6, rot=(10, 0, 0))
            for s in 'LR':
                sg = -1 if s == 'L' else 1
                self.arm(f + 6, s, (sg * 0.3, 0.05, -1), (sg * 0.05, -0.6, -0.6)); self.fingers(f + 6, s, 1.0)
            self.face(f + 4, 'angry', I)
        elif kind == 'confused':
            self.k('head', f + 8, rot=(-4, 14 * I, 10)); self.face(f + 5, 'confused', I)
            self.gesture(f + 2, 'scratch_head', 'R', 24)
        elif kind == 'sad':
            self.k('spine', f + 14, rot=(14 * I, 0, 0)); self.k('head', f + 14, rot=(22 * I, 0, 0))
            self.k('root', f + 14, loc=pos - Vector((0, 0, 0.02)), rot=(0, 0, fa))
            self.arms_rest(f + 14, 'LR', 0.3); self.face(f + 8, 'sad', I)
        elif kind == 'laugh':
            self.face(f + 3, 'laugh', I)
            for i in range(5):
                self.k('spine', f + 4 + i * 5, rot=(-8 if i % 2 else -3, 0, 0)); self.k('head', f + 4 + i * 5, rot=(-14 if i % 2 else -6, 0, 0))
                self.k('root', f + 4 + i * 5, loc=pos + Vector((0, 0, 0.012 if i % 2 else 0)), rot=(0, 0, fa))
            self.k('spine', f + 32, rot=(0, 0, 0)); self.k('head', f + 32, rot=(0, 0, 0))
        elif kind in ('happy', 'smile'):
            self.face(f + 4, kind, I); self.k('head', f + 8, rot=(-4, 4, 0)); self.k('spine', f + 8, rot=(-2, 0, 0))
        elif kind == 'thinking':
            self.face(f + 4, 'thinking', I); self.k('head', f + 10, rot=(-10, -6, 12))
            self.arm(f + 10, 'R', (0.25, -0.6, -0.7), (-0.3, -0.35, 0.9), (0, 0, 40)); self.fingers(f + 10, 'R', 0.7)
        else:
            self.face(f + 4, kind, I)
        if settle and kind in ('surprised', 'shock', 'fear', 'angry'):
            fs = f + 8 + settle
            self.arms_rest(fs + 10)
            for side in 'LR':
                self.fingers(fs + 10, side, 0.15)
            self.k('spine', fs + 10, rot=(0, 0, 0)); self.k('head', fs + 12, rot=(0, 0, 0))
            self.k('root', fs + 10, loc=pos, rot=(0, 0, fa))
            for side in 'LR':
                self.k('knee_' + side, fs + 10, rot=(2, 0, 0)); self.k('hip_' + side, fs + 10, rot=(0, 0, 0))
            self.face(fs + 14, 'neutral' if kind != 'surprised' else 'smile', 0.5)
            return fs + 14
        self.events.append((f, 'react:' + kind))
        return f + 30

    # ------------------------------------------------------------ helpers
    def secondary(self, f0, f1, amount=1.0):
        """overlapping action: small delayed head/neck follow of the spine (adds weight)"""
        f = f0
        while f < f1:
            sp = self.rot_now('spine', f)
            self.k('neck', f + 3, rot=(-sp[0] * 0.25 * amount, 0, -sp[2] * 0.3 * amount))
            f += 6


def smooth(actors=()):
    """final pass: auto-clamped bezier handles (natural ease) for all non-constant keys"""
    core.smooth_all()
