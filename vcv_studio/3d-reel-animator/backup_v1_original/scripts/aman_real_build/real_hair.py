"""Procedural strand hair (head hair, brows, lashes) as Blender hair curves, attached to a surface mesh
with 'Deform Curves on Surface' so it follows shape keys and the armature."""
import math, numpy as np, bpy
from mathutils import Vector
from mathutils.bvhtree import BVHTree


def smoothstep(a, b, x):
    t = np.clip((x - a) / (b - a), 0, 1)
    return t * t * (3 - 2 * t)


def mesh_arrays(ob):
    me = ob.data
    n = len(me.vertices)
    co = np.empty(n * 3); me.vertices.foreach_get('co', co); co = co.reshape(-1, 3)
    me.calc_loop_triangles()
    lt = me.loop_triangles
    tri = np.empty(len(lt) * 3, int); lt.foreach_get('vertices', tri); tri = tri.reshape(-1, 3)
    tl = np.empty(len(lt) * 3, int); lt.foreach_get('loops', tl); tl = tl.reshape(-1, 3)
    uv = np.empty(len(me.loops) * 2); me.uv_layers['UVMap'].data.foreach_get('uv', uv); uv = uv.reshape(-1, 2)
    nrm = np.empty(n * 3); me.vertices.foreach_get('normal', nrm); nrm = nrm.reshape(-1, 3)
    return co, tri, uv[tl], nrm


def sample_roots(ob, vweight, count, rng):
    """Area*weight-proportional random points on the mesh. Returns pos, normal, uv."""
    co, tri, tuv, nrm = mesh_arrays(ob)
    a, b, c = co[tri[:, 0]], co[tri[:, 1]], co[tri[:, 2]]
    area = 0.5 * np.linalg.norm(np.cross(b - a, c - a), axis=1)
    w = vweight[tri].mean(1)
    p = area * w
    keep = p > 0
    if not keep.any():
        return np.zeros((0, 3)), np.zeros((0, 3)), np.zeros((0, 2)), np.zeros(0)
    p = p / p.sum()
    ti = rng.choice(len(tri), size=count, p=p)
    r1, r2 = rng.random(count), rng.random(count)
    s = np.sqrt(r1); u = 1 - s; v = s * (1 - r2); wgt = s * r2
    bc = np.stack([u, v, wgt], 1)
    T = tri[ti]
    pos = (co[T] * bc[..., None]).sum(1)
    nn = (nrm[T] * bc[..., None]).sum(1); nn /= np.linalg.norm(nn, axis=1, keepdims=True)
    uvs = (tuv[ti] * bc[..., None]).sum(1)
    wt = (vweight[T] * bc).sum(1)
    return pos, nn, uvs, wt


def make_bvh(ob):
    me = ob.data
    co = [v.co.copy() for v in me.vertices]
    return BVHTree.FromPolygons(co, [tuple(p.vertices) for p in me.polygons])


def grow(bvh, pos, nrm, dirfn, length, lift, npts, rng, kink=0.0, surface_follow=1.0):
    """Grow strands along the surface. dirfn(p, n) -> desired direction (unit-ish).
    length, lift: arrays (per strand) — lift is the max height above the skin reached at the tip.
    Returns (N, npts, 3)."""
    N = len(pos)
    out = np.zeros((N, npts, 3))
    for i in range(N):
        p = Vector(pos[i]); n = Vector(nrm[i])
        seg = length[i] / (npts - 1)
        pts = [p + n * 0.0006]
        cur = p.copy(); curn = n.copy()
        jit = Vector((rng.normal(), rng.normal(), rng.normal())) * 0.25
        for k in range(1, npts):
            d = Vector(dirfn(cur, curn)) + jit
            d = d - curn * d.dot(curn)
            if d.length < 1e-6:
                d = Vector((0, 0, -1)) - curn * (-curn.z)
            d.normalize()
            cur = cur + d * seg
            hit = bvh.find_nearest(cur)
            if hit[0] is not None and surface_follow > 0:
                sp, sn = hit[0], hit[1]
                cur = cur.lerp(sp, surface_follow); curn = sn.normalized()
            t = k / (npts - 1)
            h = 0.0006 + lift[i] * (math.sin(t * math.pi * 0.5) ** 0.8)
            q = cur + curn * h
            if kink:
                q += Vector((rng.normal(), rng.normal(), rng.normal())) * kink * t
            pts.append(q)
        for k, q in enumerate(pts):
            out[i, k] = q
    return out


def clump(strands, frac=0.5, k=12, rng=None):
    """Pull each strand towards a nearby 'guide' strand, more at the tip (clumpy real-hair look)."""
    N = len(strands)
    if N < k * 2:
        return strands
    rng = rng or np.random.default_rng(1)
    gi = rng.choice(N, size=max(1, N // k), replace=False)
    roots = strands[:, 0]; groots = roots[gi]
    # nearest guide by root distance (chunked)
    near = np.empty(N, int)
    for s in range(0, N, 4096):
        d = ((roots[s:s + 4096, None, :] - groots[None]) ** 2).sum(-1)
        near[s:s + 4096] = gi[d.argmin(1)]
    npts = strands.shape[1]
    t = (np.arange(npts) / (npts - 1)) ** 1.5
    g = strands[near] - strands[near][:, :1] + strands[:, :1]   # guide shape at own root
    return strands + (g - strands) * (frac * t)[None, :, None]


def make_curves(name, strands, uvs, surface, material, r_root, r_tip):
    N, P, _ = strands.shape
    cv = bpy.data.hair_curves.new(name)
    cv.add_curves([P] * N)
    cv.attributes['position'].data.foreach_set('vector', strands.reshape(-1).astype(np.float32))
    rad = np.tile(np.linspace(r_root, r_tip, P), N).astype(np.float32)
    if 'radius' not in cv.attributes:
        cv.attributes.new('radius', 'FLOAT', 'POINT')
    cv.attributes['radius'].data.foreach_set('value', rad)
    if 'surface_uv_coordinate' not in cv.attributes:
        cv.attributes.new('surface_uv_coordinate', 'FLOAT2', 'CURVE')
    cv.attributes['surface_uv_coordinate'].data.foreach_set('vector', uvs.reshape(-1).astype(np.float32))
    ob = bpy.data.objects.new(name, cv)
    bpy.context.scene.collection.objects.link(ob)
    cv.surface = surface; cv.surface_uv_map = 'UVMap'
    cv.materials.append(material)
    ob.parent = surface
    return ob


def deform_on_surface(ob):
    ng = bpy.data.node_groups.get('AmanDeformOnSurface')
    if ng is None:
        ng = bpy.data.node_groups.new('AmanDeformOnSurface', 'GeometryNodeTree')
        ng.interface.new_socket('Geometry', in_out='INPUT', socket_type='NodeSocketGeometry')
        ng.interface.new_socket('Geometry', in_out='OUTPUT', socket_type='NodeSocketGeometry')
        i = ng.nodes.new('NodeGroupInput'); o = ng.nodes.new('NodeGroupOutput')
        d = ng.nodes.new('GeometryNodeDeformCurvesOnSurface')
        ng.links.new(i.outputs[0], d.inputs[0]); ng.links.new(d.outputs[0], o.inputs[0])
    m = ob.modifiers.new('deform', 'NODES'); m.node_group = ng
    return m
