"""CHARACTER FACTORY (v3). Builds a rigged realistic human from a JSON spec (config/characters/<id>.json):
MakeHuman CC0 body (gender, age, ethnicity mix, muscle, weight, height), rig, eyes, face shape keys; procedural skin,
hair style/colour, brows, lashes, stubble/beard, top (short/long sleeves), trousers (denim or plain) and shoes.
Same object layout and pivot names as aman_real.blend, so kit / studio.cast load every character the same way.
Run: python runb.py build_character.py <spec.json> <out.blend> [hair_count]
Needs MH_DATA = <makehuman checkout>/makehuman/data."""
import os, sys, math, json, numpy as np, bpy
from mathutils import Vector, Matrix, Quaternion
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import mh, real_body as rb, real_hair as rh, real_head as rhd, char_hair as chh

_a = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]
SPEC = json.load(open(_a[0]))
OUT = _a[1]
HAIRN = int(_a[2]) if len(_a) > 2 else int(SPEC.get('hair', {}).get('count', 90000))
B = SPEC.get('body', {}); SK = SPEC.get('skin', {}); HA = SPEC.get('hair', {}); OU = SPEC.get('outfit', {})
def srgb(h):
    h = h.lstrip('#'); c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    return tuple(v / 12.92 if v <= 0.04045 else ((v + 0.055) / 1.055) ** 2.4 for v in c)
rb.RACES = dict(B.get('races', rb.RACES))
rb.MACRO = dict(gender=B.get('gender', 1.0), races=rb.RACES, muscle=B.get('muscle', 0.6), weight=B.get('weight', 0.42),
                height=B.get('height', 0.51), proportions=B.get('proportions', 0.75), age_years=B.get('age', 25))
rb.TWEAKS = [tuple(t) for t in B.get('tweaks', rb.TWEAKS)]
P = 'AR_'
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
col = bpy.data.collections.new('AmanReal'); sc.collection.children.link(col)
col['character_id'] = SPEC['id']


def link(ob):
    for c in list(ob.users_collection):
        c.objects.unlink(ob)
    col.objects.link(ob)
    return ob


D = rb.MHData()
co = D.co
sk = json.load(open(os.path.join(mh.DATA, 'rigs', 'default.mhskel')))
J = {n: rb.mh2bl(np.array([D.co_mh[np.array(v, int)].mean(0)]))[0] + np.array([0, 0, -D.foot_y * 0.1]) for n, v in sk['joints'].items()}
BONES = {n: dict(head=J[b['head']], tail=J[b['tail']], parent=b['parent']) for n, b in sk['bones'].items()}
Wraw = json.load(open(os.path.join(mh.DATA, 'rigs', 'default_weights.mhw')))['weights']
NV = len(co)
WV = {b: (np.array([e[0] for e in l], int), np.array([e[1] for e in l])) for b, l in Wraw.items()}


def wsum(bones):
    w = np.zeros(NV)
    for b in bones:
        if b in WV:
            i, v = WV[b]; w[i] += v
    return w


def bnames(pfx):
    return [b for b in WV if any(b.startswith(p) for p in pfx)]


hip_z = BONES['root']['head'][2]
ankle_z = BONES['foot.L']['head'][2]
neck_z = BONES['neck01']['head'][2]
print('hip', hip_z, 'ankle', ankle_z, 'neck', neck_z)

# ---------- garment regions (base-mesh vertex indices) ----------
body_faces = [i for i, g in enumerate(D.G) if g == 'body']
bverts = np.unique(np.concatenate([D.F[i] for i in body_faces]))
isbody = np.zeros(NV, bool); isbody[bverts] = True
w_arm_low = wsum(bnames(['upperarm02', 'lowerarm', 'wrist', 'finger', 'metacarpal']))
w_upper = wsum(bnames(['upperarm01']))
w_leg = wsum(bnames(['upperleg', 'lowerleg', 'foot', 'toe']))
w_neckhead = wsum(bnames(['neck', 'head', 'jaw', 'eye', 'levator', 'oris', 'orbicularis', 'risorius', 'temporalis', 'special', 'tongue']))
w_hand = wsum(bnames(['wrist', 'finger', 'metacarpal', 'lowerarm02']))
w_foot = wsum(bnames(['foot', 'toe']))
z = co[:, 2]
# tee: torso + short sleeves (to about mid upper arm), crew neck, hem below the belt line
sh_head = {s: BONES['upperarm01.' + s]['head'] for s in 'LR'}
armdist = np.minimum(np.linalg.norm(co - sh_head['L'], axis=1), np.linalg.norm(co - sh_head['R'], axis=1))
tee = isbody & (w_neckhead < 0.6) & (z > hip_z - 0.055) & (w_leg < 0.92)
SLEEVE = OU.get('sleeves', 'short')
if SLEEVE == 'long':
    tee &= ~(w_hand > 0.35)
else:
    tee &= ~((w_arm_low + w_upper > 0.5) & (armdist > (0.16 if SLEEVE == 'short' else 0.08)))
ny = BONES['neck01']['head'][1]
cut = neck_z - 0.045 + 0.035 * np.clip((co[:, 1] - ny + 0.03) / 0.07, 0, 1)     # crew neck: lower at the front
tee &= ~((z > cut) & (np.abs(co[:, 0]) < 0.085))
tee &= ~(z > neck_z - 0.005)
# jeans: waist to ankle
jeans = isbody & (w_leg + wsum(['root', 'pelvis.L', 'pelvis.R', 'spine05', 'spine04']) > 0.3) & (z < hip_z + 0.06) & (z > ankle_z + 0.015)
jeans &= (w_arm_low + w_upper < 0.2) & (w_hand < 0.1)
# shoes: feet up to just above the ankle
shoes = isbody & (z < ankle_z + 0.035) & (w_foot + wsum(bnames(['lowerleg02'])) > 0.2)


def region_faces(mask, interior=False):
    out = []
    for i in body_faces:
        f = D.F[i]
        if all(mask[v] for v in f):
            out.append(i)
    return out


covered = np.zeros(NV, bool)
for m in (tee, jeans, shoes):
    # vertices fully inside the garment (not on its border) -> skin there is hidden
    fs = region_faces(m)
    cnt = np.zeros(NV); tot = np.zeros(NV)
    for i in body_faces:
        for v in D.F[i]:
            tot[v] += 1
    for i in fs:
        for v in D.F[i]:
            cnt[v] += 1
    inner = (cnt == tot) & m
    # shrink by one more ring
    ring = np.zeros(NV, bool)
    for i in body_faces:
        f = D.F[i]
        if not all(inner[v] for v in f):
            for v in f:
                ring[v] = True
    covered |= inner & ~ring
hidden_face = set(i for i in body_faces if all(covered[v] for v in D.F[i]))
print('hidden body faces', len(hidden_face), 'of', len(body_faces))

# ---------- meshes ----------
F_ok = lambda i: D.G[i] == 'body' and i not in hidden_face


def make(name, pred):
    fidx = [i for i in range(len(D.F)) if pred(i)]
    used = np.unique(np.concatenate([D.F[i] for i in fidx]))
    remap = -np.ones(NV, int); remap[used] = np.arange(len(used))
    me = bpy.data.meshes.new(name)
    me.from_pydata(co[used].tolist(), [], [[int(remap[v]) for v in D.F[i]] for i in fidx]); me.update()
    uv = me.uv_layers.new(name='UVMap'); lu = []
    for i in fidx:
        for t in D.FT[i]:
            lu.extend(D.VT[t] if t >= 0 else (0.0, 0.0))
    uv.data.foreach_set('uv', lu); me.shade_smooth()
    ob = bpy.data.objects.new(name, me); sc.collection.objects.link(ob); link(ob)
    return ob, used


body, ubody = make(P + 'Body', F_ok)
mouthm, umouth = make(P + 'Mouth', lambda i: D.G[i] and (D.G[i].startswith(('helper-upper-teeth', 'helper-lower-teeth', 'helper-tongue'))))
bodyx, ubodyx = make(P + 'BodyXray', lambda i: D.G[i] == 'body')
bodyx.hide_render = True; bodyx.hide_viewport = True
lashb, ulash = make(P + 'LashBase', lambda i: D.G[i] and 'eyelashes' in D.G[i])
lashb.hide_render = True; lashb.visible_camera = False


def garment(name, mask, offset, thick, relax=None):
    fidx = region_faces(mask)
    used = np.unique(np.concatenate([D.F[i] for i in fidx]))
    remap = -np.ones(NV, int); remap[used] = np.arange(len(used))
    me = bpy.data.meshes.new(name)
    me.from_pydata(co[used].tolist(), [], [[int(remap[v]) for v in D.F[i]] for i in fidx]); me.update()
    uv = me.uv_layers.new(name='UVMap'); lu = []
    for i in fidx:
        for t in D.FT[i]:
            lu.extend(D.VT[t] if t >= 0 else (0.0, 0.0))
    uv.data.foreach_set('uv', lu)
    me.shade_smooth()
    # push out along normals
    n = np.empty(len(me.vertices) * 3); me.vertices.foreach_get('normal', n); n = n.reshape(-1, 3)
    pos = co[used] + n * offset(co[used])[:, None]
    me.vertices.foreach_set('co', pos.reshape(-1))
    me.update()
    # smooth the cut edges (hem, neckline, sleeve ends) so they read as sewn, not jagged
    import bmesh
    bm = bmesh.new(); bm.from_mesh(me)
    bverts = [v for v in bm.verts if v.is_boundary]
    for _ in range(12):
        newp = {}
        for v in bverts:
            nb = [e.other_vert(v) for e in v.link_edges if e.is_boundary]
            if len(nb) == 2:
                newp[v] = v.co * 0.5 + (nb[0].co + nb[1].co) * 0.25
        for v, p in newp.items():
            v.co = p
    if relax is not None:            # relax creases (crotch) into a smooth bridge of cloth
        rw = relax(np.array([tuple(v.co) for v in bm.verts]))
        for _ in range(25):
            newp = {}
            for v in bm.verts:
                if rw[v.index] > 0.02 and not v.is_boundary:
                    nb = [e.other_vert(v).co for e in v.link_edges]
                    avg = sum(nb, v.co * 0) / len(nb)
                    newp[v] = v.co.lerp(avg, 0.6 * rw[v.index])
            for v, p in newp.items():
                v.co = p
    bm.to_mesh(me); bm.free(); me.update()
    # distance to the nearest cut edge -> 'hemd' (hem band + stitch line in the material)
    from mathutils import kdtree
    bm = bmesh.new(); bm.from_mesh(me)
    bpos = [v.co.copy() for v in bm.verts if v.is_boundary]; bm.free()
    kd = kdtree.KDTree(len(bpos))
    for i, c in enumerate(bpos):
        kd.insert(c, i)
    kd.balance()
    hd = [min(kd.find(v.co)[2], 0.08) if bpos else 0.08 for v in me.vertices]
    me.attributes.new('hemd', 'FLOAT', 'POINT').data.foreach_set('value', hd)
    rp = np.empty(len(me.vertices) * 3); me.vertices.foreach_get('co', rp)
    me.attributes.new('rest', 'FLOAT_VECTOR', 'POINT').data.foreach_set('vector', rp)   # textures stick to the cloth
    ob = bpy.data.objects.new(name, me); sc.collection.objects.link(ob); link(ob)
    so = ob.modifiers.new('thick', 'SOLIDIFY'); so.thickness = thick; so.offset = 1.0
    return ob, used


def tee_off(p):
    loose = np.clip((hip_z + 0.12 - p[:, 2]) / 0.2, 0, 1)        # looser towards the hem
    return 0.0065 + 0.015 * loose


_mid = isbody & (np.abs(co[:, 0]) < 0.006) & (z > 0.55) & (z < hip_z)
crotch_z = z[_mid].min() if _mid.any() else hip_z - 0.12


def jeans_off(p):
    knee = np.exp(-((p[:, 2] - BONES['lowerleg01.L']['head'][2]) / 0.12) ** 2)
    low = np.clip((BONES['lowerleg01.L']['head'][2] - p[:, 2]) / 0.35, 0, 1)
    # fill the crotch and inner thigh so the trousers hang instead of hugging
    cr = np.exp(-(p[:, 0] / 0.07) ** 2) * np.exp(-((p[:, 2] - crotch_z) / 0.07) ** 2)
    return 0.0055 + 0.005 * knee + 0.016 * low + 0.004 * cr


teeo, utee = garment(P + 'Tee', tee, tee_off, 0.0022)
jeanso, ujeans = garment(P + 'Jeans', jeans, jeans_off, 0.003,
                        relax=lambda p: np.clip(np.exp(-(p[:, 0] / 0.08) ** 2) * np.exp(-((p[:, 2] - crotch_z) / 0.09) ** 2) * 1.3, 0, 1))
shoeo, ushoe = garment(P + 'Shoes', shoes, lambda p: 0.0065 + 0.007 * np.clip((ankle_z + 0.02 - p[:, 2]) / 0.05, 0, 1)
                       + 0.004 * np.clip((0.032 - p[:, 2]) / 0.012, 0, 1), 0.0035)
# sneaker sole: flatten the bottom and widen it a little
sm = shoeo.data
for v in sm.vertices:
    if v.co.z < 0.012:
        v.co.z = -0.004 if v.co.z < 0.006 else v.co.z
sole_attr = sm.attributes.new('sole', 'FLOAT', 'POINT')
sole_attr.data.foreach_set('value', [1.0 if v.co.z < 0.026 else 0.0 for v in sm.vertices])
# lace panel: top of the instep, near each foot's centre line
fc = {sg: np.mean([v.co.x for v in sm.vertices if np.sign(v.co.x) == sg]) for sg in (-1, 1)}
lace = []
for v in sm.vertices:
    top = v.normal.z > 0.45 and 0.045 < v.co.z < ankle_z + 0.02
    lace.append(1.0 if top and abs(v.co.x - fc[np.sign(v.co.x) or 1]) < 0.022 else 0.0)
sm.attributes.new('lace', 'FLOAT', 'POINT').data.foreach_set('value', lace)

# eyes (split L / R)
px = mh.load_proxy(os.path.join(mh.DATA, 'eyes', 'high-poly', 'high-poly.mhclo'))
EV, EVT, EF, EFT, EG = mh.load_obj(px['obj'])
eco = rb.mh2bl(mh.fit_proxy(px, D.co_mh)); eco[:, 2] -= D.foot_y * 0.1
eyemat = rb.eye_material(P + 'EyeMat')
EYE = SPEC.get('eyes', {})
if EYE:   # optional iris grading (stylised looks want a warmer, brighter iris)
    hsvn = [n for n in eyemat.node_tree.nodes if n.bl_idname == 'ShaderNodeHueSaturation'][0]
    for k, inp in (('iris_hue', 'Hue'), ('iris_saturation', 'Saturation'), ('iris_value', 'Value')):
        if k in EYE: hsvn.inputs[inp].default_value = EYE[k]
eyes = {}
for side, sgn in (('L', -1), ('R', 1)):        # kit L = screen left = -x
    fi = [k for k, f in enumerate(EF) if np.sign(eco[f[0], 0]) == sgn]
    used = np.unique(np.concatenate([EF[k] for k in fi]))
    rm = -np.ones(len(eco), int); rm[used] = np.arange(len(used))
    c = eco[used].mean(0)
    me = bpy.data.meshes.new(P + 'Eye_' + side)
    me.from_pydata((eco[used] - c).tolist(), [], [[int(rm[v]) for v in EF[k]] for k in fi]); me.update()
    uv = me.uv_layers.new(name='UVMap'); lu = []
    for k in fi:
        for t in EFT[k]:
            lu.extend(EVT[t])
    uv.data.foreach_set('uv', lu); me.shade_smooth()
    ob = bpy.data.objects.new(P + 'Eye_' + side, me); sc.collection.objects.link(ob); link(ob)
    ob.location = c; me.materials.append(eyemat)
    rhd.setup_eye_materials(ob, eyemat)
    eyes[side] = ob

# ---------- attributes, materials ----------
lipd = np.linalg.norm(D.delta_bl([('mouth/mouth-lowerlip-volume-incr.target', 1), ('mouth/mouth-upperlip-volume-incr.target', 1)]), axis=1)
lw = np.clip(lipd[ubody] / (lipd.max() * 0.35), 0, 1)
STYLE = HA.get('style', 'short_side')
body.data.attributes.new('lips', 'FLOAT', 'POINT').data.foreach_set('value', lw.tolist())


class _EyeProxy:   # landmarks() wants an object with both eyeballs
    pass


tmp_me = bpy.data.meshes.new('tmp'); tmp_me.from_pydata(eco.tolist(), [], []); tmp_ob = bpy.data.objects.new('tmp', tmp_me)
lm = rhd.landmarks(body, tmp_ob)
bw = rhd.beard_weight(lm, lw) * float(SK.get('beard', 1.0)); body.data.attributes.new('beard', 'FLOAT', 'POINT').data.foreach_set('value', bw.tolist())
sw = chh.scalp_mask(lm, STYLE)
body.data.attributes.new('scalp', 'FLOAT', 'POINT').data.foreach_set('value', (sw * float(HA.get('scalp_tint', 0.9))).tolist())
skin = rb.skin_material(P + 'Skin', tone=tuple(SK.get('tone', (0.47, 0.265, 0.16))), lip=tuple(SK.get('lip', (0.36, 0.145, 0.115))))
body.data.materials.append(skin)
mouthm.data.materials.append(rb.simple_mat(P + 'Teeth', (0.78, 0.72, 0.64), 0.3, sss=0.1))
# tongue faces get a pink material
tm = rb.simple_mat(P + 'Tongue', (0.35, 0.09, 0.09), 0.45, sss=0.3); mouthm.data.materials.append(tm)
mi = [D.F[i] for i in range(len(D.F)) if D.G[i] and D.G[i].startswith(('helper-upper-teeth', 'helper-lower-teeth', 'helper-tongue'))]
gi = [D.G[i] for i in range(len(D.F)) if D.G[i] and D.G[i].startswith(('helper-upper-teeth', 'helper-lower-teeth', 'helper-tongue'))]
for p, g in zip(mouthm.data.polygons, gi):
    p.material_index = 1 if 'tongue' in g else 0


def fabric(name, color, rough, weave_scale, sheen=0.4, twill=False, bump=0.25, twill_hi=1.6, twill_amt=1.0, fade_hi=2.2):
    m = bpy.data.materials.new(name); m.use_nodes = True
    N = m.node_tree.nodes; L = m.node_tree.links; b = N['Principled BSDF']
    tc = N.new('ShaderNodeAttribute'); tc.attribute_name = 'rest'
    nz = N.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = 6.0; nz.inputs['Detail'].default_value = 3
    L.new(tc.outputs['Vector'], nz.inputs['Vector'])
    ramp = N.new('ShaderNodeValToRGB')
    ramp.color_ramp.elements[0].color = (*[c * 0.8 for c in color], 1); ramp.color_ramp.elements[1].color = (*[c * 1.15 for c in color], 1)
    L.new(nz.outputs['Fac'], ramp.inputs['Fac'])
    b.inputs['Roughness'].default_value = rough; b.inputs['Sheen Weight'].default_value = sheen
    b.inputs['Sheen Roughness'].default_value = 0.6; b.inputs['Specular IOR Level'].default_value = 0.3
    if twill:
        wv = N.new('ShaderNodeTexWave'); wv.wave_type = 'BANDS'; wv.bands_direction = 'DIAGONAL'
        wv.inputs['Scale'].default_value = weave_scale; wv.inputs['Distortion'].default_value = 2.0
        L.new(tc.outputs['Vector'], wv.inputs['Vector'])
        mix = N.new('ShaderNodeMix'); mix.data_type = 'RGBA'
        hi = N.new('ShaderNodeHueSaturation'); hi.inputs['Value'].default_value = twill_hi
        L.new(ramp.outputs['Color'], hi.inputs['Color'])
        L.new(ramp.outputs['Color'], mix.inputs[6]); L.new(hi.outputs['Color'], mix.inputs[7])
        wf = N.new('ShaderNodeMath'); wf.operation = 'MULTIPLY'; wf.inputs[1].default_value = twill_amt
        L.new(wv.outputs['Fac'], wf.inputs[0]); L.new(wf.outputs[0], mix.inputs['Factor'])
        fade = N.new('ShaderNodeTexNoise'); fade.inputs['Scale'].default_value = 3.0
        L.new(tc.outputs['Vector'], fade.inputs['Vector'])
        mix2 = N.new('ShaderNodeMix'); mix2.data_type = 'RGBA'
        mf = N.new('ShaderNodeMath'); mf.operation = 'MULTIPLY'; mf.inputs[1].default_value = 0.35
        L.new(fade.outputs['Fac'], mf.inputs[0]); L.new(mf.outputs[0], mix2.inputs['Factor'])
        hi2 = N.new('ShaderNodeHueSaturation'); hi2.inputs['Value'].default_value = fade_hi
        L.new(ramp.outputs['Color'], hi2.inputs['Color'])
        L.new(mix.outputs[2], mix2.inputs[6]); L.new(hi2.outputs['Color'], mix2.inputs[7])
        col_out = mix2.outputs[2]
        hsrc = wv.outputs['Fac']
    else:
        col_out = ramp.outputs['Color']
        wv = N.new('ShaderNodeTexNoise'); wv.inputs['Scale'].default_value = weave_scale; wv.inputs['Detail'].default_value = 2
        L.new(tc.outputs['Vector'], wv.inputs['Vector']); hsrc = wv.outputs['Fac']
    # soft folds + weave bump
    folds = N.new('ShaderNodeTexNoise'); folds.inputs['Scale'].default_value = 14.0; folds.inputs['Detail'].default_value = 2
    L.new(tc.outputs['Vector'], folds.inputs['Vector'])
    add = N.new('ShaderNodeMath'); add.operation = 'MULTIPLY_ADD'; add.inputs[1].default_value = 0.15
    L.new(hsrc, add.inputs[0]); L.new(folds.outputs['Fac'], add.inputs[2])
    # hem: a folded band along every cut edge with a stitch line (darker, slightly raised)
    ha = N.new('ShaderNodeAttribute'); ha.attribute_name = 'hemd'
    st = N.new('ShaderNodeMath'); st.operation = 'SUBTRACT'; st.inputs[1].default_value = 0.014
    L.new(ha.outputs['Fac'], st.inputs[0])
    sq = N.new('ShaderNodeMath'); sq.operation = 'ABSOLUTE'; L.new(st.outputs[0], sq.inputs[0])
    stitch = N.new('ShaderNodeMapRange'); stitch.inputs['From Min'].default_value = 0.0012
    stitch.inputs['From Max'].default_value = 0.0; L.new(sq.outputs[0], stitch.inputs['Value'])
    band = N.new('ShaderNodeMapRange'); band.inputs['From Min'].default_value = 0.022
    band.inputs['From Max'].default_value = 0.018; L.new(ha.outputs['Fac'], band.inputs['Value'])
    dk = N.new('ShaderNodeHueSaturation'); dk.inputs['Value'].default_value = 0.72
    L.new(col_out, dk.inputs['Color'])
    mh_ = N.new('ShaderNodeMix'); mh_.data_type = 'RGBA'
    L.new(stitch.outputs['Result'], mh_.inputs['Factor']); L.new(col_out, mh_.inputs[6]); L.new(dk.outputs['Color'], mh_.inputs[7])
    L.new(mh_.outputs[2], b.inputs['Base Color'])
    hb = N.new('ShaderNodeMath'); hb.operation = 'MULTIPLY_ADD'; hb.inputs[1].default_value = 0.6
    L.new(band.outputs['Result'], hb.inputs[0]); L.new(add.outputs[0], hb.inputs[2])
    hb2 = N.new('ShaderNodeMath'); hb2.operation = 'SUBTRACT'
    L.new(hb.outputs[0], hb2.inputs[0]); L.new(stitch.outputs['Result'], hb2.inputs[1])
    bp = N.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = bump; bp.inputs['Distance'].default_value = 0.003
    L.new(hb2.outputs[0], bp.inputs['Height']); L.new(bp.outputs['Normal'], b.inputs['Normal'])
    return m


teeo.data.materials.append(fabric(P + 'TeeMat', srgb(OU.get('top', '#c59529')), 0.9, 900, sheen=OU.get('top_sheen', 0.25)))


def chest_print(ob, img_path, size=0.14, drop=0.15):
    """Print an image (with alpha) on the front of a top: projected straight on from the front in the cloth's rest
    space, so it moves and folds with the shirt. size = print width (m), drop = centre below the collar (m)."""
    m = ob.data.materials[0]; N = m.node_tree.nodes; L = m.node_tree.links
    b = N['Principled BSDF']; src = b.inputs['Base Color'].links[0].from_socket
    co = np.empty(len(ob.data.vertices) * 3); ob.data.vertices.foreach_get('co', co); co = co.reshape(-1, 3)
    cz = co[:, 2].max() - drop
    band = co[(np.abs(co[:, 0]) < 0.03) & (np.abs(co[:, 2] - cz) < 0.02)]
    cy_front = band[:, 1].min(); cy_mid = co[np.abs(co[:, 2] - cz) < 0.02][:, 1].mean()
    at = N.new('ShaderNodeAttribute'); at.attribute_name = 'rest'
    sep = N.new('ShaderNodeSeparateXYZ'); L.new(at.outputs['Vector'], sep.inputs[0])

    def lin(sock, sub, mul):                       # (sock - sub) * mul + 0.5
        a = N.new('ShaderNodeMath'); a.operation = 'MULTIPLY_ADD'; L.new(sock, a.inputs[0])
        a.inputs[1].default_value = mul; a.inputs[2].default_value = 0.5 - sub * mul
        return a.outputs[0]
    cmb = N.new('ShaderNodeCombineXYZ')
    L.new(lin(sep.outputs['X'], 0.0, 1 / size), cmb.inputs['X']); L.new(lin(sep.outputs['Z'], cz, 1 / size), cmb.inputs['Y'])
    tex = N.new('ShaderNodeTexImage'); tex.image = bpy.data.images.load(os.path.abspath(img_path)); tex.image.pack()
    tex.extension = 'CLIP'; tex.interpolation = 'Cubic'; L.new(cmb.outputs[0], tex.inputs['Vector'])
    front = N.new('ShaderNodeMath'); front.operation = 'LESS_THAN'; L.new(sep.outputs['Y'], front.inputs[0])
    front.inputs[1].default_value = cy_mid                                                # front half of the shirt only
    fac = N.new('ShaderNodeMath'); fac.operation = 'MULTIPLY'
    L.new(tex.outputs['Alpha'], fac.inputs[0]); L.new(front.outputs[0], fac.inputs[1])
    mx = N.new('ShaderNodeMix'); mx.data_type = 'RGBA'
    L.new(fac.outputs[0], mx.inputs['Factor']); L.new(src, mx.inputs[6]); L.new(tex.outputs['Color'], mx.inputs[7])
    L.new(mx.outputs[2], b.inputs['Base Color'])
    rough = N.new('ShaderNodeMath'); rough.operation = 'MULTIPLY_ADD'                       # the print is a bit smoother
    L.new(fac.outputs[0], rough.inputs[0]); rough.inputs[1].default_value = -0.35; rough.inputs[2].default_value = b.inputs['Roughness'].default_value
    L.new(rough.outputs[0], b.inputs['Roughness'])
    print('chest print', img_path, 'centre z', round(cz, 3), 'front y', round(cy_front, 3))


if OU.get('print'):
    pr = OU['print']
    ip = pr['image']
    if not os.path.exists(ip):                     # relative to the studio root (two folders above this script)
        ip = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(sys.argv[0] if not globals().get('__file__') else __file__)))), ip)
    chest_print(teeo, ip,
                pr.get('size', 0.14), pr.get('drop', 0.15))
if OU.get('pants_kind', 'denim') == 'denim':
    jeanso.data.materials.append(fabric(P + 'JeansMat', srgb(OU.get('pants', '#222224')), 0.86, 700, sheen=0.06, twill=True,
                                        bump=0.35, twill_hi=1.7, twill_amt=0.6, fade_hi=2.4))
else:
    jeanso.data.materials.append(fabric(P + 'JeansMat', srgb(OU.get('pants', '#222224')), 0.8, 1100, sheen=0.15, bump=0.2))
shm = bpy.data.materials.new(P + 'ShoeMat'); shm.use_nodes = True
N = shm.node_tree.nodes; L = shm.node_tree.links; b = N['Principled BSDF']
at = N.new('ShaderNodeAttribute'); at.attribute_name = 'sole'
la = N.new('ShaderNodeAttribute'); la.attribute_name = 'lace'
tcs = N.new('ShaderNodeAttribute'); tcs.attribute_name = 'rest'
mx = N.new('ShaderNodeMix'); mx.data_type = 'RGBA'; mx.inputs[6].default_value = (*srgb(OU.get('shoes', '#ededeb')), 1)
mx.inputs[7].default_value = (*srgb(OU.get('soles', '#e6e0d5')), 1)
L.new(at.outputs['Fac'], mx.inputs['Factor'])
# lace stripes across the instep
lw_ = N.new('ShaderNodeTexWave'); lw_.wave_type = 'BANDS'; lw_.bands_direction = 'Y'; lw_.inputs['Scale'].default_value = 90.0
L.new(tcs.outputs['Vector'], lw_.inputs['Vector'])
lr = N.new('ShaderNodeMapRange'); lr.inputs['From Min'].default_value = 0.6; lr.inputs['From Max'].default_value = 0.8
L.new(lw_.outputs['Fac'], lr.inputs['Value'])
lm2 = N.new('ShaderNodeMath'); lm2.operation = 'MULTIPLY'; L.new(lr.outputs['Result'], lm2.inputs[0]); L.new(la.outputs['Fac'], lm2.inputs[1])
mx2 = N.new('ShaderNodeMix'); mx2.data_type = 'RGBA'; mx2.inputs[7].default_value = (0.55, 0.55, 0.56, 1)
L.new(lm2.outputs[0], mx2.inputs['Factor']); L.new(mx.outputs[2], mx2.inputs[6])
# grey seam line where the upper meets the sole
sep = N.new('ShaderNodeSeparateXYZ'); L.new(tcs.outputs['Vector'], sep.inputs['Vector'])
sl = N.new('ShaderNodeMapRange'); sl.inputs['From Min'].default_value = 0.0245; sl.inputs['From Max'].default_value = 0.027
sl2 = N.new('ShaderNodeMapRange'); sl2.inputs['From Min'].default_value = 0.0295; sl2.inputs['From Max'].default_value = 0.027
L.new(sep.outputs['Z'], sl.inputs['Value']); L.new(sep.outputs['Z'], sl2.inputs['Value'])
sm_ = N.new('ShaderNodeMath'); sm_.operation = 'MINIMUM'; L.new(sl.outputs['Result'], sm_.inputs[0]); L.new(sl2.outputs['Result'], sm_.inputs[1])
mx3 = N.new('ShaderNodeMix'); mx3.data_type = 'RGBA'; mx3.inputs[7].default_value = (0.35, 0.35, 0.36, 1)
L.new(sm_.outputs[0], mx3.inputs['Factor']); L.new(mx2.outputs[2], mx3.inputs[6])
L.new(mx3.outputs[2], b.inputs['Base Color'])
lb = N.new('ShaderNodeBump'); lb.inputs['Strength'].default_value = 0.4; lb.inputs['Distance'].default_value = 0.002
L.new(lm2.outputs[0], lb.inputs['Height']); L.new(lb.outputs['Normal'], b.inputs['Normal'])
b.inputs['Roughness'].default_value = 0.42; b.inputs['Coat Weight'].default_value = 0.15; b.inputs['Sheen Weight'].default_value = 0.1
shoeo.data.materials.append(shm)
for o in (teeo, jeanso, shoeo):
    s = o.modifiers.new('sub', 'SUBSURF'); s.levels = 1; s.render_levels = 1
bs = body.modifiers.new('sub', 'SUBSURF'); bs.levels = 1; bs.render_levels = 2

# ---------- shape keys (expressions) ----------
RACES = rb.RACES


def unit(name):
    return [(f'expression/units/{r}/{name}.target', w) for r, w in RACES.items()]


EXPR = {
    'blink': unit('eye-left-closure') + unit('eye-right-closure'),
    'eye_wide': unit('eye-left-opened-up') + unit('eye-right-opened-up'),
    'eye_slit': unit('eye-left-slit') + unit('eye-right-slit'),
    'brow_up': unit('eyebrows-left-up') + unit('eyebrows-right-up'),
    'brow_down': unit('eyebrows-left-down') + unit('eyebrows-right-down'),
    'brow_inner': unit('eyebrows-left-inner-up') + unit('eyebrows-right-inner-up'),
    'smile': unit('mouth-corner-puller'),
    'open': unit('mouth-open'),
    'sad': unit('mouth-depression'),
    'press': unit('mouth-compression'),
    'sneer': unit('nose-compression'),
    'lift': unit('mouth-elevation'),
    # extra mouth shapes for viseme lip-sync (Rhubarb A-H/X are mixed from these + open/press/smile)
    'pucker': unit('mouth-pursing'),
    'protrude': unit('mouth-protusion'),
    'part': unit('mouth-parling'),
    'wide': unit('mouth-retraction'),
    'grin': unit('mouth-upward-retraction'),
    'evert': unit('mouth-eversion'),
}
DELTA = {k: D.delta_bl(v) for k, v in EXPR.items()}
for ob, used in ((body, ubody), (mouthm, umouth), (lashb, ulash), (teeo, utee)):
    ob.shape_key_add(name='Basis', from_mix=False)
    for k, d in DELTA.items():
        if ob is teeo and k not in ('open',):
            continue
        dd = d[used]
        if np.abs(dd).max() < 1e-7:
            continue
        kb = ob.shape_key_add(name=k, from_mix=False)
        base = np.array([v.co for v in ob.data.vertices])
        kb.data.foreach_set('co', (base + dd).reshape(-1))
        kb.slider_min = -0.5; kb.slider_max = 1.5; kb.value = 0.0

# ---------- hair, brows, lashes (bound to the rest surface) ----------
body.add_rest_position_attribute = True; lashb.add_rest_position_attribute = True
hm = chh.hair_material(P + 'HairMat', HA.get('melanin', 0.99), 0.33, HA.get('redness', 0.12), HA.get('color'))
brm = chh.hair_material(P + 'BrowMat', HA.get('brow_melanin', 0.9), 0.4, HA.get('brow_redness', 0.05), HA.get('brow_color'))
if STYLE != 'bald':
    hair = chh.head_hair(body, lm, hm, STYLE, count=HAIRN); link(hair); hair.name = P + 'Hair'
rhd.BROW_TH = float(HA.get('brow_thickness', 0.0042)); rhd.BROW_LEN = float(HA.get('brow_length', 0.7)); rhd.BROW_LIFT = float(HA.get('brow_lift', 0.45))
brw = rhd.brows(body, lm, brm, count=int(HA.get('brow_count', 1700))); link(brw); brw.name = P + 'Brows'
lsh = rhd.lashes(lashb, lm, brm); link(lsh); lsh.name = P + 'Lashes'
if SPEC.get('facial_hair'):        # v3.1: mustache / goatee strands (spec facial_hair: {mustache, goatee, count})
    for fo in chh.facial_hair(body, lm, lw, brm, **SPEC['facial_hair']):
        link(fo); fo.name = P + fo.name[4:]

# ---------- armature ----------
ad = bpy.data.armatures.new(P + 'Skel'); arm = bpy.data.objects.new(P + 'Rig', ad); sc.collection.objects.link(arm); link(arm)
bpy.context.view_layer.objects.active = arm; arm.select_set(True)
bpy.ops.object.mode_set(mode='EDIT')
for n, b in BONES.items():
    eb = ad.edit_bones.new(n); eb.head = b['head']; eb.tail = b['tail']
    if (eb.tail - eb.head).length < 1e-4:
        eb.tail = eb.head + Vector((0, 0, 0.01))
for n, b in BONES.items():
    if b['parent']:
        ad.edit_bones[n].parent = ad.edit_bones[b['parent']]
bpy.ops.object.mode_set(mode='OBJECT')
ad.display_type = 'STICK'; arm.hide_render = True


def add_groups(ob, used):
    inv = -np.ones(NV, int); inv[used] = np.arange(len(used))
    for bn, (idx, w) in WV.items():
        sel = inv[idx] >= 0
        if not sel.any():
            continue
        vg = ob.vertex_groups.new(name=bn)
        for vi, ww in zip(inv[idx][sel], w[sel]):
            vg.add([int(vi)], float(ww), 'REPLACE')


def nearest_weights(ob, used_like):
    """garments: copy weights from the body base vertices they came from"""
    add_groups(ob, used_like)


for ob, used in ((body, ubody), (bodyx, ubodyx), (mouthm, umouth), (lashb, ulash), (teeo, utee), (jeanso, ujeans), (shoeo, ushoe)):
    add_groups(ob, used)
    m = ob.modifiers.new('rig', 'ARMATURE'); m.object = arm
    # armature before subsurf / solidify
    ob.modifiers.move(ob.modifiers.find('rig'), 0)
    ob.parent = arm

# ---------- pivots (the kit's animation API) ----------
def emp(name, loc, parent=None):
    e = bpy.data.objects.new(P + name, None); sc.collection.objects.link(e); link(e)
    e.empty_display_size = 0.03
    if parent:
        e.parent = parent
    e.matrix_world = Matrix.Translation(Vector(loc))
    bpy.context.view_layer.update()
    return e


rootb = BONES['root']['head']
root = emp('root', rootb)
arm.parent = root; arm.matrix_parent_inverse = root.matrix_world.inverted()
spine = emp('spine', BONES['spine04']['head'], root)
neck = emp('neck', BONES['neck01']['head'], spine)
head = emp('head', BONES['head']['head'], neck)
PIV = dict(root=root, spine=spine, neck=neck, head=head)
MAP = {'root': 'root', 'spine04': 'spine', 'neck01': 'neck', 'head': 'head'}
DOWN = Vector((0, 0, -1))
for side, mside in (('L', 'R'), ('R', 'L')):          # kit side -> MakeHuman side
    ua, la, wr = BONES['upperarm01.' + mside], BONES['lowerarm01.' + mside], BONES['wrist.' + mside]
    sh = emp('sh_' + side, ua['head'], spine)
    udir = (Vector(la['head']) - Vector(ua['head'])).normalized()
    sh.rotation_mode = 'QUATERNION'; sh.rotation_quaternion = DOWN.rotation_difference(udir)
    bpy.context.view_layer.update()
    el = emp('el_' + side, la['head'], sh)
    fdir = (Vector(wr['head']) - Vector(la['head'])).normalized()
    el.rotation_mode = 'QUATERNION'
    q_sh = sh.matrix_world.to_quaternion()
    el.rotation_quaternion = DOWN.rotation_difference(q_sh.inverted() @ fdir)
    bpy.context.view_layer.update()
    hd = emp('hand_' + side, wr['head'], el)
    hd.rotation_euler = (0, 0, 0)
    hip = emp('hip_' + side, BONES['upperleg01.' + mside]['head'], root)
    kn = emp('knee_' + side, BONES['lowerleg01.' + mside]['head'], hip)
    ft = emp('foot_' + side, BONES['foot.' + mside]['head'], kn)
    PIV.update({'sh_' + side: sh, 'el_' + side: el, 'hand_' + side: hd, 'hip_' + side: hip, 'knee_' + side: kn, 'foot_' + side: ft})
    MAP.update({'upperarm01.' + mside: 'sh_' + side, 'lowerarm01.' + mside: 'el_' + side, 'wrist.' + mside: 'hand_' + side,
                'upperleg01.' + mside: 'hip_' + side, 'lowerleg01.' + mside: 'knee_' + side, 'foot.' + mside: 'foot_' + side})
    e = emp('eye_' + side, eyes[side].location, head)
    eyes[side].parent = e; eyes[side].matrix_parent_inverse = e.matrix_world.inverted()
    PIV['eye_' + side] = e
bpy.context.view_layer.update()
for bn, pv in MAP.items():
    pb = arm.pose.bones[bn]
    t = emp('tgt_' + bn, (0, 0, 0), PIV[pv])
    t.matrix_world = arm.matrix_world @ pb.bone.matrix_local
    c = pb.constraints.new('COPY_TRANSFORMS'); c.target = t
bpy.context.view_layer.update()
# harness (belt buckle) + mouth dummies for old code
hz = hip_z + 0.03
front = co[ubody][np.abs(co[ubody][:, 2] - hz) < 0.01][:, 1].min()
PIV['harness'] = emp('harness', (0, front - 0.012, hz), root)
PIV['mouth_open'] = emp('mouth_open', BONES['jaw']['head'], head)
PIV['mouth_smile'] = emp('mouth_smile', BONES['jaw']['head'], head)
# stand with arms down (default pose); pose_arm sets these as absolute directions
for side, s in (('L', -1), ('R', 1)):
    PIV['sh_' + side].rotation_quaternion = DOWN.rotation_difference(Vector((s * 0.16, 0.02, -1)).normalized())
    PIV['el_' + side].rotation_quaternion = DOWN.rotation_difference(Vector((s * 0.02, -0.12, -1)).normalized())
root['hip_height'] = float(rootb[2])
root['aman_real'] = 1
root['character_id'] = SPEC['id']; root['spec'] = json.dumps(SPEC)
for o in list(sc.collection.objects):
    if o.name.startswith(P):
        sc.collection.objects.unlink(o)
bpy.context.view_layer.update()
os.makedirs(os.path.dirname(OUT), exist_ok=True)
bpy.ops.wm.save_as_mainfile(filepath=OUT, compress=True)
print('saved', OUT, os.path.getsize(OUT) / 1e6, 'MB')
