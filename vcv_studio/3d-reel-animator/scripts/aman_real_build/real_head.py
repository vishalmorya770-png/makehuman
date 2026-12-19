"""Head dressing for the photoreal Aman: eye/cornea materials, region masks (scalp, brows, beard),
hair, brows and lashes as curves."""
import math, numpy as np, bpy
from mathutils import Vector
import real_hair as rh


def landmarks(body, eyes):
    co, tri, _, nrm = rh.mesh_arrays(body)
    ev = np.array([v.co for v in eyes.data.vertices])
    eL = ev[ev[:, 0] > 0].mean(0); eR = ev[ev[:, 0] < 0].mean(0)
    E = (eL + eR) / 2
    band = co[(co[:, 2] > E[2]) & (co[:, 2] < E[2] + 0.05) & (np.abs(co[:, 0]) < 0.03)]
    yc = (band[:, 1].min() + band[:, 1].max()) / 2
    top = co[:, 2].max()
    return dict(E=E, eL=eL, eR=eR, yc=yc, top=top, co=co, nrm=nrm)


def scalp_weight(lm, style='short_side'):
    co = lm['co']; E = lm['E']
    x = co[:, 0]; y = co[:, 1] - lm['yc']; z = co[:, 2] - E[2]
    az = np.degrees(np.arctan2(np.abs(x), -y))        # 0 = front, 180 = back
    kp = np.array([(0, 0.066), (25, 0.064), (42, 0.056), (58, 0.04), (66, 0.0), (74, -0.012), (80, -0.012),
                   (86, 0.028), (116, 0.03), (130, -0.02), (150, -0.06), (180, -0.078)])
    h = np.interp(az, kp[:, 0], kp[:, 1])
    w = rh.smoothstep(h - 0.002, h + 0.006, z)
    near = np.sqrt(x ** 2 + y ** 2 + (z - 0.03) ** 2) < 0.17
    w = w * near * (z > -0.12)
    return w, az, z


BROW_LEN = 1.0       # v3: strand length factor (spec hair.brow_length)
BROW_LIFT = 1.0
BROW_TH = 0.0055      # half thickness at the inner end (v3: spec-driven, thinner for women)


def brow_weight(lm):
    co = lm['co']; nrm = lm['nrm']; E = lm['E']
    w = np.zeros(len(co))
    for eye in (lm['eL'], lm['eR']):
        s = np.sign(eye[0])
        u = (co[:, 0] - eye[0]) * s          # + = outward
        # brow centre line: rises from inner end to an arch ~ 2/3 out, then drops
        t = np.clip((u + 0.022) / 0.05, 0, 1)
        zc = eye[2] + 0.019 + 0.006 * np.sin(t * math.pi * 0.85) - 0.002 * t
        th = BROW_TH * (1 - 0.55 * t)           # half thickness: thicker inside
        d = np.abs(co[:, 2] - zc)
        inside = (u > -0.022) & (u < 0.031)
        ww = rh.smoothstep(th + 0.0015, th * 0.6, d) * inside
        ww *= rh.smoothstep(-0.024, -0.018, u) * rh.smoothstep(0.033, 0.024, u)
        front = nrm[:, 1] < -0.2
        w = np.maximum(w, ww * front * (co[:, 1] < eye[1] + 0.03))
    return w


def beard_weight(lm, lips):
    """light stubble zone: upper lip, chin, jaw, cheeks below the cheekbone, under the chin."""
    co = lm['co']; E = lm['E']
    x = co[:, 0]; y = co[:, 1] - lm['yc']; z = co[:, 2] - E[2]
    az = np.degrees(np.arctan2(np.abs(x), -y))
    upper = np.interp(az, [0, 20, 45, 70, 85, 95], [-0.052, -0.05, -0.045, -0.03, -0.02, -0.03])
    w = rh.smoothstep(upper + 0.004, upper - 0.008, z) * rh.smoothstep(-0.16, -0.13, z)
    w *= rh.smoothstep(98, 82, az)
    w *= (1 - np.clip(lips * 3, 0, 1))
    return np.clip(w, 0, 1) * 0.8


def setup_eye_materials(eyes, eye_mat):
    me = eyes.data
    cornea = bpy.data.materials.new('AmanCornea'); cornea.use_nodes = True
    b = cornea.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = (1, 1, 1, 1); b.inputs['Transmission Weight'].default_value = 1.0
    b.inputs['Roughness'].default_value = 0.0; b.inputs['IOR'].default_value = 1.376
    me.materials.clear(); me.materials.append(eye_mat); me.materials.append(cornea)
    # cornea shells use the tiny UV corner (u > 0.85, v < 0.15)
    uv = me.uv_layers['UVMap'].data
    for p in me.polygons:
        u = sum(uv[l].uv[0] for l in p.loop_indices) / p.loop_total
        v = sum(uv[l].uv[1] for l in p.loop_indices) / p.loop_total
        p.material_index = 1 if (u > 0.85 and v < 0.15) else 0


def head_hair(body, lm, hair_mat, count=60000, seed=3):
    rng = np.random.default_rng(seed)
    w, az, zrel = scalp_weight(lm)
    pos, nrm, uvs, wt = rh.sample_roots(body, w, count, rng)
    E = lm['E']; yc = lm['yc']
    part_x = 0.028                     # side part on the character's left (+x)
    zr = pos[:, 2] - E[2]
    topness = rh.smoothstep(0.035, 0.085, zr)
    frontness = rh.smoothstep(-0.02, -0.09, pos[:, 1] - yc)
    # lengths: short sides/back (fade), longer top swept back with a little lift at the front
    length = (0.016 + 0.045 * topness + 0.015 * frontness * topness) * (0.85 + 0.3 * rng.random(len(pos)))
    lift = 0.0025 + 0.013 * topness * (0.6 + 0.4 * frontness)
    bvh = rh.make_bvh(body)

    def dirfn(p, n):
        zt = rh.smoothstep(0.03, 0.08, p.z - E[2])
        side = Vector((math.copysign(0.25, p.x), 0.55, -1.0))
        if p.y - yc > 0.03:
            side = Vector((0, 0.15, -1.0))
        top = Vector((0.35 if p.x > part_x else -0.18, 1.0, 0.45))
        return side.lerp(top, float(zt))
    pos = pos - nrm * 0.0008
    strands = rh.grow(bvh, pos, nrm, dirfn, length, lift, 7, rng, kink=0.0009, surface_follow=0.9)
    strands = rh.clump(strands, 0.45, 14, rng)
    ob = rh.make_curves('AmanHair', strands, uvs, body, hair_mat, 0.00007, 0.00003)
    rh.deform_on_surface(ob)
    return ob


def brows(body, lm, hair_mat, count=2600, seed=5):
    rng = np.random.default_rng(seed)
    w = brow_weight(lm)
    pos, nrm, uvs, wt = rh.sample_roots(body, w, count, rng)
    E = lm['E']
    bvh = rh.make_bvh(body)
    length = (0.0075 + 0.004 * rng.random(len(pos))) * BROW_LEN
    lift = np.full(len(pos), 0.0009 * BROW_LIFT)

    def dirfn(p, n):
        eye = lm['eL'] if p.x > 0 else lm['eR']
        u = (p.x - eye[0]) * math.copysign(1, p.x)
        up = max(0.0, min(1.0, (-u + 0.005) / 0.02))       # inner hairs point up
        return Vector((math.copysign(1.0, p.x) * (1 - 0.6 * up), 0, 0.35 + 0.9 * up))
    strands = rh.grow(bvh, pos, nrm, dirfn, length, lift, 4, rng, kink=0.0004, surface_follow=1.0)
    ob = rh.make_curves('AmanBrows', strands, uvs, body, hair_mat, 0.00005, 0.00002)
    rh.deform_on_surface(ob)
    return ob


def lashes(lashmesh, lm, hair_mat, seed=7):
    """lashes along the MakeHuman eyelash helper strips (-2 upper, -1 lower)."""
    rng = np.random.default_rng(seed)
    co, tri, tuv, nrm = rh.mesh_arrays(lashmesh)
    out, uvo = [], []
    # per-vertex uv (first loop found)
    me = lashmesh.data; vuv = np.zeros((len(co), 2))
    for l in me.loops:
        vuv[l.vertex_index] = me.uv_layers['UVMap'].data[l.index].uv
    for eye in (lm['eL'], lm['eR']):
        sel = np.where(np.sign(co[:, 0]) == np.sign(eye[0]))[0]
        for upper in (True, False):
            s = sel[(co[sel, 2] > eye[2] + 0.0005) == upper]
            if len(s) < 4:
                continue
            d = np.linalg.norm(co[s] - eye, axis=1)
            root = s[d <= np.median(d)]
            root = root[np.argsort(co[root, 0])]
            P = co[root]; UV = vuv[root]
            n = 70 if upper else 40
            t = np.linspace(0, 1, len(P)); ts = np.sort(rng.random(n))
            for tt in ts:
                p = np.array([np.interp(tt, t, P[:, k]) for k in range(3)])
                uv = np.array([np.interp(tt, t, UV[:, k]) for k in range(2)])
                rad = p - eye; rad /= np.linalg.norm(rad)
                mid = 1 - abs(tt - 0.5) * 2
                L = (0.007 + 0.004 * mid) if upper else (0.004 + 0.002 * mid)
                curl = np.array([0, 0, 1.0 if upper else -1.0])
                pts = []
                for k in range(5):
                    f = k / 4
                    dirv = rad * (1 - 0.6 * f) + curl * (0.35 + 0.9 * f) + np.array([0, -0.2, 0])
                    dirv /= np.linalg.norm(dirv)
                    p = p + dirv * (L / 4 if k else 0)
                    pts.append(p.copy())
                out.append(pts); uvo.append(uv)
    strands = np.array(out)
    ob = rh.make_curves('AmanLashes', strands, np.array(uvo), lashmesh, hair_mat, 0.00005, 0.00002)
    rh.deform_on_surface(ob)
    return ob
