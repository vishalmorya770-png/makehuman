"""Hair styles for the character factory (v3).
styles: short_side (Aman's original), buzz, receding (older men: thin crown/temples), long (shoulder length,
centre part), bob (chin length), bald.
hair_material(): Principled Hair BSDF for Cycles PLUS a Principled BSDF on an EEVEE-only output, because EEVEE does
not support the hair BSDF (v1 Aman rendered with white brows / brown hair in EEVEE)."""
import math, numpy as np, bpy
from mathutils import Vector
import real_hair as rh, real_head as rhd


def melanin_rgb(melanin, redness=0.12):
    """approximate linear RGB of a melanin hair colour (for EEVEE / viewport)"""
    v = 0.008 + 0.55 * (1 - melanin) ** 1.25
    return (v * (1 + 1.6 * redness), v * (1 + 0.25 * redness), v * (1 - 0.5 * redness))


def add_eevee_output(m, rgb, rough=0.42):
    """EEVEE-only surface for a material whose main shader is Cycles-only (hair BSDF)."""
    N = m.node_tree.nodes; L = m.node_tree.links
    for n in N:
        if n.type == 'OUTPUT_MATERIAL' and n.target == 'EEVEE':
            return
    main = [n for n in N if n.type == 'OUTPUT_MATERIAL'][0]
    main.target = 'CYCLES'
    b = N.new('ShaderNodeBsdfPrincipled'); b.location = (main.location.x - 300, main.location.y - 350)
    b.inputs['Base Color'].default_value = (*rgb, 1); b.inputs['Roughness'].default_value = rough
    b.inputs['Specular IOR Level'].default_value = 0.35
    try:
        b.inputs['Sheen Weight'].default_value = 0.3; b.inputs['Coat Weight'].default_value = 0.1
    except Exception:
        pass
    o = N.new('ShaderNodeOutputMaterial'); o.target = 'EEVEE'; o.location = (main.location.x, main.location.y - 350)
    L.new(b.outputs[0], o.inputs['Surface'])


def hair_material(name, melanin=0.985, rough=0.3, redness=0.12, color=None):
    m = bpy.data.materials.new(name); m.use_nodes = True
    N = m.node_tree.nodes; L = m.node_tree.links
    for n in list(N):
        if n.type == 'BSDF_PRINCIPLED':
            N.remove(n)
    h = N.new('ShaderNodeBsdfHairPrincipled')
    if color:
        c = color.lstrip('#'); rgb = [int(c[i:i + 2], 16) / 255 for i in (0, 2, 4)]
        rgb = tuple(v / 12.92 if v <= 0.04045 else ((v + 0.055) / 1.055) ** 2.4 for v in rgb)
        h.parametrization = 'COLOR'; h.inputs['Color'].default_value = (*rgb, 1)
    else:
        h.parametrization = 'MELANIN'
        h.inputs['Melanin'].default_value = melanin; h.inputs['Melanin Redness'].default_value = redness
        rgb = melanin_rgb(melanin, redness)
    h.inputs['Roughness'].default_value = rough; h.inputs['Radial Roughness'].default_value = 0.5
    h.inputs['Random Roughness'].default_value = 0.2
    if 'Random Color' in h.inputs:
        h.inputs['Random Color'].default_value = 0.08
    L.new(h.outputs[0], N['Material Output'].inputs['Surface'])
    add_eevee_output(m, rgb)
    return m


def scalp_mask(lm, style):
    w, az, z = rhd.scalp_weight(lm)
    if style == 'bald':
        return w * 0.0
    if style == 'receding':
        co = lm['co']; y = co[:, 1] - lm['yc']
        crown = rh.smoothstep(0.075, 0.10, z) * rh.smoothstep(0.05, -0.04, y)      # thin top/front
        temples = rh.smoothstep(0.03, 0.06, z) * rh.smoothstep(-0.03, -0.08, y) * (az < 60)
        return w * np.clip(1 - 0.85 * crown - 0.6 * temples, 0, 1)
    if style in ('long', 'bob'):
        # fuller hairline: lift the front edge a little lower, extend down the nape
        co = lm['co']; y = co[:, 1] - lm['yc']
        nape = rh.smoothstep(-0.11, -0.07, z) * (az > 110) * (np.sqrt(co[:, 0] ** 2 + y ** 2) < 0.12)
        return np.clip(np.maximum(w, nape), 0, 1)
    return w


def head_hair(body, lm, mat, style='short_side', count=90000, seed=3):
    if style == 'short_side':
        return rhd.head_hair(body, lm, mat, count=count, seed=seed)
    rng = np.random.default_rng(seed)
    w = scalp_mask(lm, style)
    if style == 'wavy_volume':
        return _wavy_volume(body, lm, mat, w, count, rng)
    if style in ('long', 'bob'):
        return _long(body, lm, mat, w, count, rng, 0.30 if style == 'long' else 0.15)
    pos, nrm, uvs, wt = rh.sample_roots(body, w, count, rng)
    E = lm['E']; yc = lm['yc']; bvh = rh.make_bvh(body)
    if style == 'buzz':
        length = 0.006 + 0.003 * rng.random(len(pos)); lift = np.full(len(pos), 0.0012); npts = 4
    else:   # receding: short, combed back, a little longer on top
        zr = pos[:, 2] - E[2]; top = rh.smoothstep(0.04, 0.09, zr)
        length = (0.012 + 0.018 * top) * (0.8 + 0.4 * rng.random(len(pos))); lift = 0.0015 + 0.004 * top; npts = 5

    def dirfn(p, n):
        if p.z - E[2] > 0.05:
            return Vector((0, 1.0, 0.2))           # back over the top
        return Vector((math.copysign(0.2, p.x), 0.5, -1.0))
    strands = rh.grow(bvh, pos - nrm * 0.0008, nrm, dirfn, length, lift, npts, rng, kink=0.0005, surface_follow=0.9)
    ob = rh.make_curves('CharHair', strands, uvs, body, mat, 0.00007, 0.00003)
    rh.deform_on_surface(ob)
    return ob


def _long(body, lm, mat, w, count, rng, hang):
    """Shoulder-length hair: strands follow the scalp away from a centre part, then hang with gravity while staying
    a few mm off the head, neck and shoulders (BVH push-out)."""
    pos, nrm, uvs, wt = rh.sample_roots(body, w, count, rng)
    E = lm['E']; yc = lm['yc']; bvh = rh.make_bvh(body)
    N = len(pos); npts = 14
    zr = pos[:, 2] - E[2]
    length = (hang + 0.06 * np.clip(zr / 0.1, 0, 1)) * (0.88 + 0.24 * rng.random(N))
    out = np.zeros((N, npts, 3))
    head_c = Vector((0, yc, E[2] + 0.02))
    for i in range(N):
        p = Vector(pos[i]) - Vector(nrm[i]) * 0.0006; n = Vector(nrm[i])
        seg = length[i] / (npts - 1)
        side = 1.0 if p.x >= 0 else -1.0
        jit = Vector((rng.normal(), rng.normal(), rng.normal())) * 0.12
        pts = [p + n * 0.0008]; cur = p.copy(); curn = n.copy()
        for k in range(1, npts):
            on_head = (cur - head_c).length < 0.115 and cur.z > E[2] - 0.035
            if on_head:
                # comb away from the centre part and towards the back, hugging the scalp
                d = Vector((side * 0.9, 0.55, -0.35)) + jit
                d = d - curn * d.dot(curn)
            else:
                d = Vector((side * 0.08, 0.12, -1.0)) + jit * 0.6       # gravity, slight outward/back
            d.normalize(); cur = cur + d * seg
            hit = bvh.find_nearest(cur)
            if hit[0] is not None:
                sp, sn = hit[0], hit[1].normalized()
                off = cur - sp; dist = off.dot(sn)
                lift = 0.004 if on_head else 0.009 + 0.004 * (k / npts)
                if dist < lift:
                    cur = sp + sn * lift
                if on_head:
                    curn = sn
            pts.append(cur.copy())
        for k, q in enumerate(pts):
            out[i, k] = q
    out = rh.clump(out, 0.55, 18, rng)
    ob = rh.make_curves('CharHair', out, uvs, body, mat, 0.00008, 0.00003)
    rh.deform_on_surface(ob)
    return ob


def _wavy_volume(body, lm, mat, w, count, rng):
    """Voluminous wavy hair (stylised lead look): long on top, swept up, back and to one side with real lift;
    shorter on the sides. kink = waves, clump = chunky strands."""
    pos, nrm, uvs, wt = rh.sample_roots(body, w, count, rng)
    E = lm['E']; yc = lm['yc']; bvh = rh.make_bvh(body); N = len(pos)
    zr = pos[:, 2] - E[2]; y = pos[:, 1] - yc
    top = rh.smoothstep(0.035, 0.09, zr); front = rh.smoothstep(0.02, -0.07, y)
    length = (0.03 + 0.075 * top + 0.03 * front * top) * (0.85 + 0.3 * rng.random(N))
    lift = 0.005 + 0.026 * top + 0.008 * front * top

    def dirfn(p, n):
        if p.z - E[2] > 0.045:
            return Vector((0.55, 0.8, 0.35))                # top: up, back and over to one side
        return Vector((math.copysign(0.25, p.x), 0.5, -1.0))  # sides: combed down and back
    strands = rh.grow(bvh, pos - nrm * 0.0008, nrm, dirfn, length, lift, 9, rng, kink=0.0065, surface_follow=0.5)
    strands = rh.clump(strands, 0.75, 16, rng)
    ob = rh.make_curves('CharHair', strands, uvs, body, mat, 0.00008, 0.00003)
    rh.deform_on_surface(ob)
    return ob


def facial_hair(body, lm, lips, mat, mustache=1.0, goatee=1.0, beard=0.0, count=6000, seed=11, style='goatee'):
    """Mustache (a neat line over the lip, tips running past the mouth corners), pointed goatee and optional short
    jaw beard joining them. style='balbo' (the Italian style): mustache floating free with tips turned up, a broad
    chin beard below the corners of the mouth and a soul patch joining it to the lower lip, clean cheeks.
    Strands are bound to the face surface, so they follow the lips and jaw."""
    co = lm['co']; rng = np.random.default_rng(seed); bvh = rh.make_bvh(body)
    L = lips > 0.3; lc = co[L].mean(0); ztop = co[L, 2].max(); zbot = co[L, 2].min()
    half = np.abs(co[L, 0] - lc[0]).max()
    x = np.abs(co[:, 0] - lc[0]); y = co[:, 1]; z = co[:, 2]; front = rh.smoothstep(lc[1] + 0.045, lc[1] + 0.02, y)
    nolip = 1 - np.clip(lips * 4, 0, 1)
    zc = ztop + 0.0045 - 0.008 * rh.smoothstep(0.6 * half, 1.45 * half, x)               # thin band, tips dip past the corners
    mw = rh.smoothstep(0.0042, 0.0022, np.abs(z - zc)) * rh.smoothstep(1.65 * half, 1.4 * half, x) * front * nolip
    t = np.clip((zbot - 0.003 - z) / 0.055, 0, 1)                                      # 0 under the lip .. 1 chin tip
    gw = rh.smoothstep(0.028 - 0.015 * t, 0.021 - 0.013 * t, x) * rh.smoothstep(zbot + 0.001, zbot - 0.004, z) * \
        rh.smoothstep(zbot - 0.072, zbot - 0.054, z) * front * nolip
    if style == 'balbo':
        tip = rh.smoothstep(0.7 * half, 1.35 * half, x)
        zc = ztop + 0.005 + 0.0045 * tip                                                 # tips turn up
        mw = rh.smoothstep(0.0042 - 0.0022 * tip, 0.0022 - 0.0012 * tip, np.abs(z - zc)) * \
            rh.smoothstep(1.45 * half, 1.3 * half, x) * front * nolip
        chin = rh.smoothstep(0.037 - 0.008 * t, 0.031 - 0.008 * t, x) * rh.smoothstep(zbot - 0.007, zbot - 0.013, z)
        soul = rh.smoothstep(0.009, 0.006, x) * rh.smoothstep(zbot + 0.001, zbot - 0.003, z)
        gw = np.maximum(chin, soul) * rh.smoothstep(zbot - 0.066, zbot - 0.05, z) * front * nolip
    # jaw beard: on the jaw (by rig weights, not the neck), below a line from the mouth corner up to the sideburn
    def vg(names):
        w = np.zeros(len(co))
        for g in body.vertex_groups:
            if g.name in names:
                for v in body.data.vertices:
                    for e in v.groups:
                        if e.group == g.index: w[v.index] += e.weight
        return w
    neck = vg({'neck01', 'neck02', 'neck03'})
    zlo = zbot - 0.036 + 0.6 * np.clip(x - 0.02, 0, None)                         # jaw line (measured), not the neck
    zl = zbot - 0.006 + 0.045 * np.clip((x - 0.8 * half) / 0.05, 0, 1)
    bw = rh.smoothstep(zl + 0.004, zl - 0.004, z) * rh.smoothstep(0.9 * half, 1.25 * half, x) * \
        rh.smoothstep(lc[1] + 0.115, lc[1] + 0.09, y) * rh.smoothstep(0.3, 0.05, neck) * rh.smoothstep(zlo - 0.006, zlo + 0.004, z) * nolip
    blen = None
    if style == 'full':
        zc = ztop + 0.0065 - 0.011 * rh.smoothstep(0.55 * half, 1.35 * half, x)
        mw = rh.smoothstep(0.0075, 0.0042, np.abs(z - zc)) * rh.smoothstep(1.7 * half, 1.45 * half, x) * front * nolip
        zl = zbot - 0.002 + 0.048 * rh.smoothstep(0.95 * half, 0.075, x) ** 1.4          # cheek line up to the sideburn
        bw = rh.smoothstep(zl + 0.003, zl - 0.003, z) * rh.smoothstep(lc[1] + 0.12, lc[1] + 0.095, y) * \
            rh.smoothstep(0.3, 0.05, neck) * rh.smoothstep(zlo - 0.008, zlo + 0.002, z) * nolip
        gw = gw * 0; beard = max(beard, 1.0)
        blen = lambda p: (0.0055 + 0.02 * np.clip(1 - np.abs(p[:, 0] - lc[0]) / 0.04, 0, 1) ** 1.5 *
                          np.clip((zbot - 0.012 - p[:, 2]) / 0.025, 0, 1))
    out = []
    for name, wv, n, dirv, l0, l1 in (('CharMustache', mw * mustache, count, None, 0.0065, 0.0025),
                                       ('CharGoatee', gw * goatee, int(count * 1.3), Vector((0, -0.25, -1.0)), 0.011, 0.009),
                                       ('CharBeard', bw * beard, int(count * (14 if style == 'full' else 6)), Vector((0, 0.15, -1.0)), 0.0024, 0.0012)):
        if wv.max() <= 0: continue
        pos, nrm, uvs, wt = rh.sample_roots(body, wv, n, rng)
        if name == 'CharGoatee':
            tt = np.clip((zbot - pos[:, 2]) / 0.06, 0, 1); length = (l0 + l1 * tt) * (0.85 + 0.3 * rng.random(len(pos)))
        elif name == 'CharBeard' and blen is not None:
            length = blen(pos) * (0.85 + 0.3 * rng.random(len(pos)))
        else:
            length = (l0 + l1 * rng.random(len(pos)))
        lift = np.full(len(pos), 0.0012 if name != 'CharGoatee' else 0.002)
        dfn = (lambda p, nn, d=dirv: d) if dirv is not None else (lambda p, nn: Vector((math.copysign(1.0, p.x - lc[0]), -0.1, -0.45)))
        st = rh.grow(bvh, pos - nrm * 0.0005, nrm, dfn, length, lift, 5, rng, kink=0.0004, surface_follow=0.85)
        ob = rh.make_curves(name, st, uvs, body, mat, 0.00013, 0.00005)
        rh.deform_on_surface(ob); out.append(ob)
    return out
