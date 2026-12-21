"""Minimal MakeHuman (CC0 data) loader: base mesh + targets + proxy fitting + skeleton joints.
Pure numpy, no Blender needed."""
import os, json, numpy as np

DATA = os.environ.get('MH_DATA', '/home/claude/vishalmorya770-png/makehuman/makehuman/data')


def load_obj(path):
    V, VT, F, FT, G = [], [], [], [], []
    grp = None
    with open(path) as fh:
        for ln in fh:
            if ln.startswith('v '):
                V.append([float(x) for x in ln.split()[1:4]])
            elif ln.startswith('vt '):
                VT.append([float(x) for x in ln.split()[1:3]])
            elif ln.startswith('g '):
                grp = ln.split(None, 1)[1].strip()
            elif ln.startswith('f '):
                fv, ft = [], []
                for tok in ln.split()[1:]:
                    p = tok.split('/')
                    fv.append(int(p[0]) - 1)
                    ft.append(int(p[1]) - 1 if len(p) > 1 and p[1] else -1)
                F.append(fv); FT.append(ft); G.append(grp)
    return np.array(V, float), np.array(VT, float), F, FT, G


_tcache = {}
def load_target(rel):
    if rel in _tcache:
        return _tcache[rel]
    p = os.path.join(DATA, 'targets', rel)
    idx, d = [], []
    with open(p) as fh:
        for ln in fh:
            if not ln.strip() or ln[0] == '#':
                continue
            w = ln.split()
            idx.append(int(w[0])); d.append([float(w[1]), float(w[2]), float(w[3])])
    r = (np.array(idx, int), np.array(d, float).reshape(-1, 3))
    _tcache[rel] = r
    return r


def apply_targets(base, targets):
    co = base.copy()
    for rel, w in targets:
        if abs(w) < 1e-6:
            continue
        i, d = load_target(rel)
        co[i] += w * d
    return co


def age_weights(age_years=25.0):
    """MakeHuman age categories: child ~11 y, young 25 y, old 90 y. Linear blend between neighbours."""
    a = float(age_years)
    if a <= 11: return {'child': 1.0}
    if a <= 25: t = (a - 11) / 14.0; return {'child': 1 - t, 'young': t}
    t = min(1.0, (a - 25) / 65.0); return {'young': 1 - t, 'old': t}


def macro_targets(gender=1.0, age_young=1.0, races=None, muscle=0.5, weight=0.5,
                  height=0.5, proportions=0.5, age_years=25.0):
    """MakeHuman macro mix. age_years=25 reproduces the original young-adult mix exactly (used by Aman)."""
    races = races or {'caucasian': 1 / 3, 'asian': 1 / 3, 'african': 1 / 3}
    gw = {'male': gender, 'female': 1 - gender}
    aw = age_weights(age_years)
    def lvl(v):
        if v < 0.5:
            return {'min': 1 - v * 2, 'average': v * 2}
        return {'average': 1 - (v - 0.5) * 2, 'max': (v - 0.5) * 2}
    mw, ww = lvl(muscle), lvl(weight)
    T = []
    def ok(rel):
        return os.path.isfile(os.path.join(DATA, 'targets', rel))
    for g, gv in gw.items():
        if gv <= 0:
            continue
        for ag, av in aw.items():
            if av <= 0:
                continue
            for r, rv in races.items():
                T.append((f'macrodetails/{r}-{g}-{ag}.target', gv * rv * av))
            for m, mv in mw.items():
                for w_, wv in ww.items():
                    base = gv * mv * wv * av
                    if base <= 0:
                        continue
                    T.append((f'macrodetails/universal-{g}-{ag}-{m}muscle-{w_}weight.target', base))
                    ht = f'macrodetails/height/{g}-{ag}-{m}muscle-{w_}weight-%sheight.target'
                    if height > 0.5 and ok(ht % 'max'):
                        T.append((ht % 'max', base * (height - 0.5) * 2))
                    elif height < 0.5 and ok(ht % 'min'):
                        T.append((ht % 'min', base * (0.5 - height) * 2))
                    pt = f'macrodetails/proportions/{g}-{ag}-{m}muscle-{w_}weight-idealproportions.target'
                    if proportions > 0.5 and ok(pt):
                        T.append((pt, base * (proportions - 0.5) * 2))
    return T


def load_proxy(path):
    """Returns dict with obj path, refs (n,3), weights (n,3), offsets (n,3), scale data."""
    refs, wts, offs, scale = [], [], [], [None, None, None]
    objf = None; inverts = False; material = None
    with open(path) as fh:
        for ln in fh:
            w = ln.split()
            if not w or w[0].startswith('#'):
                continue
            if w[0] == 'obj_file':
                objf = w[1]
            elif w[0] == 'material':
                material = w[1]
            elif w[0] in ('x_scale', 'y_scale', 'z_scale'):
                scale['xyz'.index(w[0][0])] = (int(w[1]), int(w[2]), float(w[3]))
            elif w[0] == 'verts':
                inverts = True
            elif inverts and len(w) >= 1 and w[0].lstrip('-').isdigit():
                if len(w) == 1:
                    refs.append([int(w[0])] * 3); wts.append([1, 0, 0]); offs.append([0, 0, 0])
                else:
                    refs.append([int(x) for x in w[:3]]); wts.append([float(x) for x in w[3:6]])
                    offs.append([float(x) for x in w[6:9]] if len(w) > 6 else [0, 0, 0])
    d = os.path.dirname(path)
    return dict(obj=os.path.join(d, objf), refs=np.array(refs), wts=np.array(wts, float),
                offs=np.array(offs, float), scale=scale,
                material=os.path.normpath(os.path.join(d, material)) if material else None)


def fit_proxy(px, co):
    M = np.identity(3)
    for n in range(3):
        if px['scale'][n]:
            a, b, den = px['scale'][n]
            M[n, n] = abs(co[a][n] - co[b][n]) / den
    return (co[px['refs']] * px['wts'][..., None]).sum(1) + px['offs'] @ M.T


def load_skeleton(co):
    sk = json.load(open(os.path.join(DATA, 'rigs', 'default.mhskel')))
    J = {}
    for name, vids in sk['joints'].items():
        J[name] = co[np.array(vids, int)].mean(0)
    bones = {}
    for bn, b in sk['bones'].items():
        bones[bn] = dict(head=J[b['head']], tail=J[b['tail']], parent=b['parent'],
                         plane=sk['planes'].get(b['rotation_plane']))
    W = json.load(open(os.path.join(DATA, 'rigs', 'default_weights.mhw')))['weights']
    return bones, sk, J, W
