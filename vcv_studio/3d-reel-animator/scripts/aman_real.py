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


def eevee_hair_fix(objs):
    """v3: EEVEE cannot render the Principled Hair BSDF (v1 Aman showed white brows / brown hair in EEVEE).
    Give every hair material an EEVEE-only Principled BSDF output with the matching colour. Cycles is unchanged."""
    done = set()
    for o in objs:
        if o.type != 'CURVES':
            continue
        for m in o.data.materials:
            if not m or m.name in done or not m.use_nodes:
                continue
            N = m.node_tree.nodes
            hb = [n for n in N if n.type == 'BSDF_HAIR_PRINCIPLED']
            if not hb or any(n.type == 'OUTPUT_MATERIAL' and n.target == 'EEVEE' for n in N):
                continue
            h = hb[0]
            if h.parametrization == 'COLOR':
                rgb = tuple(h.inputs['Color'].default_value[:3])
            else:
                mel = h.inputs['Melanin'].default_value; red = h.inputs['Melanin Redness'].default_value
                v = 0.008 + 0.55 * (1 - mel) ** 1.25
                rgb = (v * (1 + 1.6 * red), v * (1 + 0.25 * red), v * (1 - 0.5 * red))
            out = [n for n in N if n.type == 'OUTPUT_MATERIAL'][0]; out.target = 'CYCLES'
            b = N.new('ShaderNodeBsdfPrincipled'); b.inputs['Base Color'].default_value = (*rgb, 1)
            b.inputs['Roughness'].default_value = 0.42; b.inputs['Specular IOR Level'].default_value = 0.35
            o2 = N.new('ShaderNodeOutputMaterial'); o2.target = 'EEVEE'
            m.node_tree.links.new(b.outputs[0], o2.inputs['Surface'])
            done.add(m.name)


def eye_fix(objs):
    """v3: the refractive cornea darkened the iris (grey 'dead' eyes) when refractive caustics are off and in EEVEE.
    Replace it with a clear transparent + glossy shell: bright iris, wet highlight, works in Cycles and EEVEE."""
    for o in objs:
        if o.type != 'MESH':
            continue
        for m in o.data.materials:
            if not m or not m.use_nodes or m.get('vcv_fixed'):
                continue
            nt = m.node_tree; N = nt.nodes
            if 'Cornea' in m.name:
                N.clear()
                out = N.new('ShaderNodeOutputMaterial'); mix = N.new('ShaderNodeMixShader')
                tr = N.new('ShaderNodeBsdfTransparent'); gl = N.new('ShaderNodeBsdfGlossy')
                gl.inputs['Roughness'].default_value = 0.03
                fr = N.new('ShaderNodeFresnel'); fr.inputs['IOR'].default_value = 1.38
                nt.links.new(fr.outputs[0], mix.inputs[0]); nt.links.new(tr.outputs[0], mix.inputs[1])
                nt.links.new(gl.outputs[0], mix.inputs[2]); nt.links.new(mix.outputs[0], out.inputs['Surface'])
                try:
                    m.surface_render_method = 'DITHERED'
                except Exception:
                    pass
                m['vcv_fixed'] = 1
            elif 'Eye' in m.name:
                for n in N:
                    if n.type == 'HUE_SAT':
                        n.inputs['Value'].default_value = 1.05
                m['vcv_fixed'] = 1


def load(name='Aman', loc=(0, 0, 0), facing_deg=0, seated=False, scale=1.0, blend=None):
    """blend: path of any character .blend made by build_character.py (default: Aman)."""
    with bpy.data.libraries.load(blend or BLEND or _find_blend(), link=False) as (src, dst):
        dst.collections = [c for c in src.collections if c in ('AmanReal', 'Character')][:1]
    colsrc = dst.collections[0]
    col = bpy.data.collections.new(name)
    bpy.context.scene.collection.children.link(col)
    name = col.name          # 'Aman.001' when two characters share a display name (e.g. aman + aman_toon)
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
    eevee_hair_fix(col.objects)
    eye_fix(col.objects)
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
