"""Runtime loader for the photoreal AMAN (assets/aman_real.blend). Used by kit.aman().
The .blend holds a rigged MakeHuman-based man (CC0 data) with pivots named AR_<pivot>.
Pivots: root, spine, neck, head, sh_L/R, el_L/R, hand_L/R, hip_L/R, knee_L/R, foot_L/R, eye_L/R, harness,
mouth_open / mouth_smile (dummies). Face = shape keys on the body, mouth and lash meshes:
blink, eye_wide, eye_slit, brow_up, brow_down, brow_inner, smile, open, sad, press, sneer, lift."""
import os, math, bpy
from mathutils import Vector

HERE = os.path.dirname(os.path.abspath(__file__))
def _find_blend():
    cands = [os.environ.get('AMAN_BLEND', ''), os.path.join(HERE, 'aman_real.blend'),
             os.path.join(HERE, 'assets', 'aman_real.blend'), os.path.join(HERE, '..', 'assets', 'aman_real.blend')]
    if os.environ.get('KIT_DIR'):
        cands.append(os.path.join(os.environ['KIT_DIR'], '..', 'assets', 'aman_real.blend'))
    for c in cands:
        if c and os.path.isfile(c):
            return c
    raise FileNotFoundError('aman_real.blend not found: copy SKILL/assets/aman_real.blend next to kit.py')


BLEND = None
PIVOTS = ['root', 'spine', 'neck', 'head', 'sh_L', 'sh_R', 'el_L', 'el_R', 'hand_L', 'hand_R', 'hip_L', 'hip_R',
          'knee_L', 'knee_R', 'foot_L', 'foot_R', 'eye_L', 'eye_R', 'harness', 'mouth_open', 'mouth_smile']
FACE_KEYS = ['blink', 'eye_wide', 'eye_slit', 'brow_up', 'brow_down', 'brow_inner', 'smile', 'open', 'sad', 'press', 'sneer', 'lift']


def load(name='Aman', loc=(0, 0, 0), facing_deg=0, seated=False, scale=1.0):
    with bpy.data.libraries.load(BLEND or _find_blend(), link=False) as (src, dst):
        dst.collections = ['AmanReal']
    colsrc = dst.collections[0]
    col = bpy.data.collections.new(name)
    bpy.context.scene.collection.children.link(col)
    for o in list(colsrc.objects):
        colsrc.objects.unlink(o); col.objects.link(o)
        o.name = name + '_' + o.name[3:] if o.name.startswith('AR_') else name + '_' + o.name
    bpy.data.collections.remove(colsrc)
    objs = {o.name[len(name) + 1:]: o for o in col.objects}
    piv = {p: objs[p] for p in PIVOTS}
    root = piv['root']
    hip_h = root['hip_height']
    root.location = Vector(loc)
    root.rotation_euler = (0, 0, math.radians(facing_deg))
    root.scale = (scale, scale, scale)
    if seated:
        for s in ('L', 'R'):
            piv['hip_' + s].rotation_euler = (math.radians(-90), 0, 0)
            piv['knee_' + s].rotation_euler = (math.radians(90), 0, 0)
    face = [objs[k] for k in ('Body', 'Mouth', 'LashBase') if k in objs]
    return dict(objs=objs, piv=piv, face=face, hip_height=hip_h * scale)


def set_key(R, key, value, frame=None, interp='BEZIER'):
    for ob in R.face_objs:
        sk = ob.data.shape_keys
        if not sk or key not in sk.key_blocks:
            continue
        kb = sk.key_blocks[key]; kb.value = value
        if frame is not None:
            kb.keyframe_insert('value', frame=frame)


def get_key(R, key):
    for ob in R.face_objs:
        sk = ob.data.shape_keys
        if sk and key in sk.key_blocks:
            return sk.key_blocks[key].value
    return 0.0


FACES = {
    'neutral': {},
    'happy': {'smile': 1.1, 'eye_slit': 0.35, 'brow_up': 0.2, 'lift': 0.15, 'open': 0.08},
    'talk': {'open': 0.45, 'smile': 0.15},
    'surprised': {'brow_up': 1.3, 'eye_wide': 1.0, 'open': 0.7},
    'worried': {'brow_inner': 1.4, 'sad': 0.75, 'open': 0.12},
    'angry': {'brow_down': 1.3, 'eye_slit': 0.45, 'press': 0.7, 'sneer': 0.6},
    'eyes_closed': {'blink': 1.0},
}


def expression(R, kind='neutral', frame=None):
    vals = FACES.get(kind, {})
    for k in FACE_KEYS:
        if k == 'blink' and kind != 'eyes_closed':
            set_key(R, k, 0.0, frame)
            continue
        set_key(R, k, vals.get(k, 0.0), frame)


def blink(R, frame, dur=4):
    set_key(R, 'blink', 0.0, frame - 1); set_key(R, 'blink', 1.0, frame + dur // 2); set_key(R, 'blink', 0.0, frame + dur)


def mouth(R, frame, kind):
    if kind == 'open':
        set_key(R, 'open', 0.42, frame); set_key(R, 'smile', 0.1, frame)
    else:
        set_key(R, 'open', 0.0, frame); set_key(R, 'smile', 0.3, frame)


def mouth_amount(R, frame, v):
    """lip sync: v 0..1 -> jaw open amount"""
    set_key(R, 'open', 0.05 + 0.6 * v, frame)
