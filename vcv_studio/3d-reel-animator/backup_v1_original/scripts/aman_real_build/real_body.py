"""Build the photoreal AMAN in Blender from MakeHuman CC0 data (base mesh + targets + rig + eyes).
Everything else (skin shader, hair, brows, lashes, clothes, shoes) is made here procedurally.
Import from kit: build_real_aman(name) -> dict of objects."""
import os, sys, math, json
import numpy as np
import bpy, bmesh
from mathutils import Vector, Matrix
from mathutils.bvhtree import BVHTree

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import mh

RACES = {'caucasian': 0.45, 'asian': 0.22, 'african': 0.33}
MACRO = dict(gender=1.0, races=RACES, muscle=0.6, weight=0.42, height=0.51, proportions=0.75)
# small face/body tweaks (target, weight)
TWEAKS = [
    ('head/head-oval.target', 0.35),
    ('nose/nose-scale-horiz-incr.target', 0.15),
    ('eyebrows/eyebrows-trans-down.target', 0.25),
    ('mouth/mouth-lowerlip-volume-incr.target', 0.2),
]


def mh2bl(co):
    """MakeHuman (dm, Y up, faces +Z) -> Blender (m, Z up, faces -Y)."""
    out = np.empty_like(co)
    out[:, 0] = co[:, 0] * 0.1
    out[:, 1] = -co[:, 2] * 0.1
    out[:, 2] = co[:, 1] * 0.1
    return out


class MHData:
    def __init__(self):
        self.V, self.VT, self.F, self.FT, self.G = mh.load_obj(os.path.join(mh.DATA, '3dobjs', 'base.obj'))
        T = mh.macro_targets(**MACRO) + TWEAKS
        self.co_mh = mh.apply_targets(self.V, T)
        body_f = [i for i, g in enumerate(self.G) if g == 'body']
        bv = np.unique(np.concatenate([self.F[i] for i in body_f]))
        self.foot_y = self.co_mh[bv, 1].min()
        self.co = mh2bl(self.co_mh)
        self.co[:, 2] -= self.foot_y * 0.1
        self.T = T

    def delta_bl(self, targets):
        """Blender-space delta array for a weighted list of targets."""
        d = np.zeros_like(self.V)
        for rel, w in targets:
            i, dd = mh.load_target(rel)
            if len(i):
                d[i] += w * dd
        out = mh2bl(d)
        return out


def make_mesh(name, data, groups, smooth=True):
    """Object from the faces of the given obj groups (predicate on group name)."""
    fidx = [i for i, g in enumerate(data.G) if groups(g)]
    used = np.unique(np.concatenate([data.F[i] for i in fidx]))
    remap = -np.ones(len(data.co), int); remap[used] = np.arange(len(used))
    faces = [[int(remap[v]) for v in data.F[i]] for i in fidx]
    me = bpy.data.meshes.new(name)
    me.from_pydata(data.co[used].tolist(), [], faces)
    me.update()
    uv = me.uv_layers.new(name='UVMap')
    loops_uv = []
    for i in fidx:
        for t in data.FT[i]:
            loops_uv.extend(data.VT[t] if t >= 0 else (0.0, 0.0))
    uv.data.foreach_set('uv', loops_uv)
    if smooth:
        me.shade_smooth()
    ob = bpy.data.objects.new(name, me)
    bpy.context.scene.collection.objects.link(ob)
    ob['mh_index'] = used.tolist()   # base-mesh vertex index of each vertex
    return ob, used


# ---------------- materials ----------------
def _p(nodes, kind, loc):
    n = nodes.new(kind); n.location = loc; return n


def skin_material(name='AmanSkin', tone=(0.42, 0.24, 0.16), lip=(0.40, 0.17, 0.15)):
    m = bpy.data.materials.new(name); m.use_nodes = True
    nt = m.node_tree; N = nt.nodes; L = nt.links
    bs = N['Principled BSDF']
    # colour: base tone, varied by low-freq noise (blotchiness), redder lips via 'lips' attribute,
    # darker around eyes / stubble zone via 'beard' attribute
    attr_lip = _p(N, 'ShaderNodeAttribute', (-900, 200)); attr_lip.attribute_name = 'lips'
    attr_beard = _p(N, 'ShaderNodeAttribute', (-900, 0)); attr_beard.attribute_name = 'beard'
    tc = _p(N, 'ShaderNodeTexCoord', (-1300, -200))
    noise = _p(N, 'ShaderNodeTexNoise', (-1100, -200)); noise.inputs['Scale'].default_value = 9.0
    noise.inputs['Detail'].default_value = 4
    L.new(tc.outputs['Object'], noise.inputs['Vector'])
    ramp = _p(N, 'ShaderNodeValToRGB', (-900, -200))
    ramp.color_ramp.elements[0].position = 0.35; ramp.color_ramp.elements[0].color = (*[c * 0.9 for c in tone], 1)
    ramp.color_ramp.elements[1].position = 0.65; ramp.color_ramp.elements[1].color = (tone[0] * 1.04, tone[1] * 1.0, tone[2] * 0.97, 1)
    L.new(noise.outputs['Fac'], ramp.inputs['Fac'])
    mixlip = _p(N, 'ShaderNodeMix', (-600, 100)); mixlip.data_type = 'RGBA'
    L.new(attr_lip.outputs['Fac'], mixlip.inputs['Factor']); L.new(ramp.outputs['Color'], mixlip.inputs[6])
    mixlip.inputs[7].default_value = (*lip, 1)
    # stubble: fine dark speckle in the beard zone
    vor = _p(N, 'ShaderNodeTexNoise', (-1100, -500)); vor.inputs['Scale'].default_value = 900.0; vor.inputs['Detail'].default_value = 1
    L.new(tc.outputs['Object'], vor.inputs['Vector'])
    stub_r = _p(N, 'ShaderNodeMapRange', (-900, -500)); stub_r.inputs['From Min'].default_value = 0.45; stub_r.inputs['From Max'].default_value = 0.62
    L.new(vor.outputs['Fac'], stub_r.inputs['Value'])
    stub_m = _p(N, 'ShaderNodeMath', (-700, -400)); stub_m.operation = 'MULTIPLY'
    L.new(stub_r.outputs['Result'], stub_m.inputs[0]); L.new(attr_beard.outputs['Fac'], stub_m.inputs[1])
    stub_m2 = _p(N, 'ShaderNodeMath', (-550, -400)); stub_m2.operation = 'MULTIPLY'; stub_m2.inputs[1].default_value = 0.4
    L.new(stub_m.outputs[0], stub_m2.inputs[0])
    mixst = _p(N, 'ShaderNodeMix', (-350, 100)); mixst.data_type = 'RGBA'
    L.new(stub_m2.outputs[0], mixst.inputs['Factor']); L.new(mixlip.outputs[2], mixst.inputs[6])
    mixst.inputs[7].default_value = (0.05, 0.035, 0.03, 1)
    attr_sc = _p(N, 'ShaderNodeAttribute', (-350, 300)); attr_sc.attribute_name = 'scalp'
    mixsc = _p(N, 'ShaderNodeMix', (-200, 100)); mixsc.data_type = 'RGBA'
    L.new(attr_sc.outputs['Fac'], mixsc.inputs['Factor']); L.new(mixst.outputs[2], mixsc.inputs[6])
    mixsc.inputs[7].default_value = (0.03, 0.022, 0.018, 1)
    L.new(mixsc.outputs[2], bs.inputs['Base Color'])
    bs.inputs['Subsurface Weight'].default_value = 0.22
    bs.inputs['Subsurface Radius'].default_value = (1.0, 0.38, 0.22)
    bs.inputs['Subsurface Scale'].default_value = 0.012
    bs.inputs['Roughness'].default_value = 0.47
    bs.inputs['Specular IOR Level'].default_value = 0.42
    # pores + fine wrinkles bump
    pn = _p(N, 'ShaderNodeTexVoronoi', (-900, -800)); pn.inputs['Scale'].default_value = 1400.0
    L.new(tc.outputs['Object'], pn.inputs['Vector'])
    fn = _p(N, 'ShaderNodeTexNoise', (-900, -1000)); fn.inputs['Scale'].default_value = 260.0; fn.inputs['Detail'].default_value = 6
    L.new(tc.outputs['Object'], fn.inputs['Vector'])
    add = _p(N, 'ShaderNodeMath', (-650, -900)); add.operation = 'ADD'
    L.new(pn.outputs['Distance'], add.inputs[0]); L.new(fn.outputs['Fac'], add.inputs[1])
    bump = _p(N, 'ShaderNodeBump', (-400, -800)); bump.inputs['Strength'].default_value = 0.12
    bump.inputs['Distance'].default_value = 0.0004
    L.new(add.outputs[0], bump.inputs['Height']); L.new(bump.outputs['Normal'], bs.inputs['Normal'])
    return m


def simple_mat(name, color, rough=0.5, metal=0.0, coat=0.0, sss=0.0, alpha=1.0):
    m = bpy.data.materials.new(name); m.use_nodes = True
    b = m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = (*color, 1); b.inputs['Roughness'].default_value = rough
    b.inputs['Metallic'].default_value = metal; b.inputs['Coat Weight'].default_value = coat
    b.inputs['Subsurface Weight'].default_value = sss; b.inputs['Alpha'].default_value = alpha
    return m


def eye_material(name='AmanEye'):
    m = bpy.data.materials.new(name); m.use_nodes = True
    nt = m.node_tree; N = nt.nodes; L = nt.links; b = N['Principled BSDF']
    img = bpy.data.images.load(os.path.join(mh.DATA, 'eyes', 'materials', 'brown_eye.png')); img.pack()
    t = _p(N, 'ShaderNodeTexImage', (-500, 200)); t.image = img
    hsv = _p(N, 'ShaderNodeHueSaturation', (-250, 200)); hsv.inputs['Value'].default_value = 0.8
    L.new(t.outputs['Color'], hsv.inputs['Color']); L.new(hsv.outputs['Color'], b.inputs['Base Color'])
    b.inputs['Roughness'].default_value = 0.35; b.inputs['Coat Weight'].default_value = 1.0
    b.inputs['Coat Roughness'].default_value = 0.02; b.inputs['Subsurface Weight'].default_value = 0.1
    return m


def hair_material(name='AmanHair', melanin=0.985, rough=0.3):
    m = bpy.data.materials.new(name); m.use_nodes = True
    N = m.node_tree.nodes; L = m.node_tree.links
    for n in list(N):
        if n.type == 'BSDF_PRINCIPLED':
            N.remove(n)
    h = N.new('ShaderNodeBsdfHairPrincipled')
    h.parametrization = 'MELANIN'
    h.inputs['Melanin'].default_value = melanin
    h.inputs['Melanin Redness'].default_value = 0.12
    h.inputs['Roughness'].default_value = rough
    h.inputs['Radial Roughness'].default_value = 0.5
    h.inputs['Random Roughness'].default_value = 0.2
    h.inputs['Random Color'].default_value = 0.08
    L.new(h.outputs[0], N['Material Output'].inputs['Surface'])
    return m
