"""Turn CMU motion capture (BVH) into a small upper-body clip the Actor can play (Actor.mocap).

The CMU Graphics Lab Motion Capture Database is free for research and commercial use
("The data used in this project was obtained from mocap.cs.cmu.edu. The database was created with funding from
NSF EIA-0196217."). BVH conversions: github.com/una-dinosauria/cmu-mocap (Bruce Hahne's cgspeed port).

The clip stores, at 30 fps, what does not depend on body size: the direction of each upper arm and forearm in the
chest's frame, and the rotation of the chest (relative to the hips) and of the head (relative to the chest), all
converted to the kit's axes (-Y = facing, +Z = up, kit 'L' = the character's right side). Legs are left to the
procedural stance so the feet never slide.

usage:
  python scripts/mocap_import.py <file.bvh> <out.json> [--start s] [--end s] [--name n] [--note text]
  python scripts/mocap_import.py --energy <file.bvh>      (prints hand activity per second, to pick segments)
"""
import json, math, os, sys
import numpy as np

FPS_OUT = 30


def parse(path):
    toks = open(path).read().split()
    i = 0; joints = []; stack = []; chans = []

    def take():
        nonlocal i
        i += 1
        return toks[i - 1]
    assert take() == 'HIERARCHY'
    while True:
        t = take()
        if t in ('ROOT', 'JOINT'):
            name = take(); take()                                   # '{'
            assert take() == 'OFFSET'; off = [float(take()) for _ in range(3)]
            assert take() == 'CHANNELS'; n = int(take()); ch = [take() for _ in range(n)]
            j = dict(name=name, parent=stack[-1] if stack else -1, off=np.array(off), ch=ch, c0=len(chans))
            chans += ch; joints.append(j); stack.append(len(joints) - 1)
        elif t == 'End':
            take(); take(); assert take() == 'OFFSET'; [take() for _ in range(3)]; take()   # 'Site' '{' ... '}'
        elif t == '}':
            stack.pop()
        elif t == 'MOTION':
            break
    assert take() == 'Frames:'; nf = int(take()); take(); take(); dt = float(take())   # 'Frame' 'Time:'
    data = np.array(toks[i:i + nf * len(chans)], float).reshape(nf, len(chans))
    return joints, data, dt


def rot(axis, deg):
    a = np.radians(deg); c, s = np.cos(a), np.sin(a); n = len(a); R = np.zeros((n, 3, 3)); R[:, 0, 0] = R[:, 1, 1] = R[:, 2, 2] = 1
    i, j = {'X': (1, 2), 'Y': (2, 0), 'Z': (0, 1)}[axis]
    R[:, i, i] = c; R[:, j, j] = c; R[:, i, j] = -s; R[:, j, i] = s
    return R


def fk(joints, data):
    """global rotation (n,3,3) and position (n,3) of every joint"""
    n = len(data); G = {}; Pz = {}
    for k, j in enumerate(joints):
        L = np.tile(np.eye(3), (n, 1, 1)); t = np.tile(j['off'], (n, 1))
        for ci, c in enumerate(j['ch']):
            v = data[:, j['c0'] + ci]
            if c.endswith('rotation'):
                L = L @ rot(c[0], v)
            elif c.endswith('position'):
                t = t.copy(); t[:, 'XYZ'.index(c[0])] = v
        if j['parent'] < 0:
            G[k] = L; Pz[k] = t
        else:
            p = j['parent']; G[k] = G[p] @ L; Pz[k] = Pz[p] + np.einsum('nij,nj->ni', G[p], t)
    return G, Pz


# BVH (CMU): +Y up, faces +Z, +X = the character's left.  kit: +Z up, faces -Y, +X = the character's left.
M = np.array([[1, 0, 0], [0, 0, -1], [0, 1, 0]], float)


def euler_xyz(Rm):
    """Blender 'XYZ' euler (degrees) of rotation matrices (n,3,3): R = Rz @ Ry @ Rx"""
    y = np.arcsin(np.clip(-Rm[:, 2, 0], -1, 1))
    x = np.arctan2(Rm[:, 2, 1], Rm[:, 2, 2]); z = np.arctan2(Rm[:, 1, 0], Rm[:, 0, 0])
    return np.degrees(np.stack([x, y, z], 1))


def convert(path, start=None, end=None):
    joints, data, dt = parse(path)
    idx = {j['name']: k for k, j in enumerate(joints)}
    f0 = int((start or 0) / dt); f1 = int(end / dt) if end else len(data)
    step = max(1, int(round(1 / (FPS_OUT * dt))))
    data = data[f0:f1:step]
    G, Pz = fk(joints, data)
    chest = G[idx['Spine1']]; hips = G[idx['Hips']]; head = G[idx['Head']]
    CiT = np.transpose(chest, (0, 2, 1))

    def local_dir(a, b):
        d = np.einsum('nij,nj->ni', CiT, Pz[idx[b]] - Pz[idx[a]])
        d = d / (np.linalg.norm(d, axis=1, keepdims=True) + 1e-9)
        return d @ M.T
    out = {'fps': FPS_OUT, 'frames': len(data)}
    for anat, kit in (('Left', 'R'), ('Right', 'L')):                      # kit L = character's right
        out['upper_' + kit] = np.round(local_dir(anat + 'Arm', anat + 'ForeArm'), 4).tolist()
        out['fore_' + kit] = np.round(local_dir(anat + 'ForeArm', anat + 'Hand'), 4).tolist()
    rel_chest = np.transpose(hips, (0, 2, 1)) @ chest
    rel_head = CiT @ head
    out['spine'] = np.round(euler_xyz(M @ rel_chest @ M.T), 2).tolist()
    out['head'] = np.round(euler_xyz(M @ rel_head @ M.T), 2).tolist()
    return out


def energy(path):
    joints, data, dt = parse(path)
    idx = {j['name']: k for k, j in enumerate(joints)}
    G, Pz = fk(joints, data)
    per = int(round(1 / dt))
    for s in range(0, len(data) - per, per):
        sp = sum(np.linalg.norm(np.diff(Pz[idx[h]][s:s + per], axis=0), axis=1).sum() for h in ('LeftHand', 'RightHand'))
        hl = (Pz[idx['LeftHand']][s:s + per, 1] - Pz[idx['Hips']][s:s + per, 1]).mean()
        hr = (Pz[idx['RightHand']][s:s + per, 1] - Pz[idx['Hips']][s:s + per, 1]).mean()
        print(f'{s * dt:6.1f}s  hand travel {sp:6.1f}  hand height L {hl:5.1f} R {hr:5.1f}')


if __name__ == '__main__':
    a = sys.argv[1:]
    if a[0] == '--energy':
        energy(a[1]); sys.exit()
    opt = lambda k, d=None: a[a.index(k) + 1] if k in a else d
    st = opt('--start'); en = opt('--end')
    clip = convert(a[0], float(st) if st else None, float(en) if en else None)
    clip.update(name=opt('--name', os.path.splitext(os.path.basename(a[0]))[0]), source='CMU mocap ' + os.path.basename(a[0]),
                start=st, end=en, note=opt('--note', ''),
                credit='The data used in this project was obtained from mocap.cs.cmu.edu. '
                       'The database was created with funding from NSF EIA-0196217.')
    os.makedirs(os.path.dirname(os.path.abspath(a[1])), exist_ok=True)
    json.dump(clip, open(a[1], 'w'), separators=(',', ':'))
    print('wrote', a[1], clip['frames'], 'frames')
