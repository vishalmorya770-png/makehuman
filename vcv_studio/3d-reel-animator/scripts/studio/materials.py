"""Physically based procedural material library (no texture files needed, works in EEVEE and Cycles).

Every material has a believable roughness, a normal/bump detail layer and correct metallic/IOR. Colour variation is
low-frequency noise so surfaces never look like flat plastic. Object-space or generated coordinates are used, so no UV
unwrapping is needed for props built from primitives.

    from studio import materials as M
    M.get('wood_floor')          # cached by name
    M.get('paint', color='#d9cbb5')
Imported image textures (CC0 packs: Poly Haven, ambientCG) can be plugged in with M.image_pbr(name, folder)."""
import os, bpy
from .core import hex_lin

_cache = {}


def _base(name):
    m = bpy.data.materials.new(name); m.use_nodes = True
    nt = m.node_tree; b = nt.nodes['Principled BSDF']
    return m, nt, nt.nodes, nt.links, b


def _n(N, t, loc=(0, 0), **inputs):
    n = N.new(t); n.location = loc
    for k, v in inputs.items():
        n.inputs[k].default_value = v
    return n


def _coords(N, kind='Object', scale=1.0):
    tc = _n(N, 'ShaderNodeTexCoord', (-1400, 0))
    mp = _n(N, 'ShaderNodeMapping', (-1200, 0)); mp.inputs['Scale'].default_value = (scale, scale, scale)
    N.id_data.links.new(tc.outputs[kind], mp.inputs['Vector'])
    return mp.outputs['Vector']


def _variation(N, L, vec, col, amount=0.12, scale=3.0):
    """multiply colour by soft noise (dirt, sun-fade, wear)"""
    nz = _n(N, 'ShaderNodeTexNoise', (-900, 300), Scale=scale, Detail=4.0)
    L.new(vec, nz.inputs['Vector'])
    ramp = _n(N, 'ShaderNodeValToRGB', (-700, 300))
    c = hex_lin(col) if isinstance(col, str) else col
    ramp.color_ramp.elements[0].color = tuple(x * (1 - amount) for x in c[:3]) + (1,)
    ramp.color_ramp.elements[1].color = tuple(min(1, x * (1 + amount)) for x in c[:3]) + (1,)
    L.new(nz.outputs['Fac'], ramp.inputs['Fac'])
    return ramp.outputs['Color']


def _bump(N, L, height, b, strength=0.2, distance=0.01):
    bp = _n(N, 'ShaderNodeBump', (-200, -400), Strength=strength, Distance=distance)
    L.new(height, bp.inputs['Height']); L.new(bp.outputs['Normal'], b.inputs['Normal'])
    return bp


# ------------------------------------------------------------------ builders
def paint(name='paint', color='#d8cfc0', rough=0.75, scale=2.0):
    """matte painted wall / plaster with subtle roller texture"""
    m, nt, N, L, b = _base(name); v = _coords(N, 'Object', scale)
    L.new(_variation(N, L, v, color, 0.06, 1.5), b.inputs['Base Color'])
    b.inputs['Roughness'].default_value = rough
    nz = _n(N, 'ShaderNodeTexNoise', (-700, -400), Scale=180.0, Detail=6.0); L.new(v, nz.inputs['Vector'])
    _bump(N, L, nz.outputs['Fac'], b, 0.08, 0.002)
    return m


def tiles(name='tiles', color='#2e8b6e', mortar='#d8d4cc', size=(0.15, 0.075), rough=0.25, gloss_var=0.15, offset=0.5):
    """glazed ceramic tiles (subway/square) with mortar lines, slightly uneven glaze"""
    m, nt, N, L, b = _base(name); v = _coords(N, 'Object')
    br = _n(N, 'ShaderNodeTexBrick', (-800, 0)); br.offset = offset
    br.inputs['Scale'].default_value = 1.0; br.inputs['Mortar Size'].default_value = 0.004
    br.inputs['Brick Width'].default_value = size[0]; br.inputs['Row Height'].default_value = size[1]
    c = hex_lin(color); br.inputs['Color1'].default_value = c
    br.inputs['Color2'].default_value = tuple(x * 0.88 for x in c[:3]) + (1,)
    br.inputs['Mortar'].default_value = hex_lin(mortar)
    L.new(v, br.inputs['Vector'])
    L.new(br.outputs['Color'], b.inputs['Base Color'])
    b.inputs['Roughness'].default_value = rough; b.inputs['Coat Weight'].default_value = 0.4
    inv = _n(N, 'ShaderNodeMath', (-500, -300)); inv.operation = 'SUBTRACT'; inv.inputs[0].default_value = 1.0
    L.new(br.outputs['Fac'], inv.inputs[1])
    _bump(N, L, inv.outputs[0], b, 0.35, 0.003)
    return m


def checker_floor(name='checker', c1='#f2f0ea', c2='#1b1b1d', size=0.3, rough=0.3):
    m, nt, N, L, b = _base(name); v = _coords(N, 'Object')
    ch = _n(N, 'ShaderNodeTexChecker', (-800, 0), Scale=1.0 / size); ch.inputs['Color1'].default_value = hex_lin(c1)
    ch.inputs['Color2'].default_value = hex_lin(c2); L.new(v, ch.inputs['Vector'])
    L.new(ch.outputs['Color'], b.inputs['Base Color']); b.inputs['Roughness'].default_value = rough
    b.inputs['Coat Weight'].default_value = 0.3
    nz = _n(N, 'ShaderNodeTexNoise', (-700, -400), Scale=40.0); L.new(v, nz.inputs['Vector'])
    _bump(N, L, nz.outputs['Fac'], b, 0.03, 0.002)
    return m


def wood(name='wood', color='#8a5a33', dark='#4a2c16', plank=0.18, rough=0.45, floor=True, scale=1.0):
    """planks with grain (wave + noise), per-plank tone variation, gaps as bump"""
    m, nt, N, L, b = _base(name); v = _coords(N, 'Object', scale)
    # planks: brick texture gives per-plank random tone and the gap lines
    br = _n(N, 'ShaderNodeTexBrick', (-900, 100)); br.offset = 0.37
    br.inputs['Scale'].default_value = 1.0
    br.inputs['Brick Width'].default_value = 1.2 if floor else 2.0; br.inputs['Row Height'].default_value = plank
    br.inputs['Mortar Size'].default_value = 0.0025; br.inputs['Bias'].default_value = 0.0
    br.inputs['Color1'].default_value = hex_lin(color); br.inputs['Color2'].default_value = tuple(x * 0.75 for x in hex_lin(color)[:3]) + (1,)
    br.inputs['Mortar'].default_value = hex_lin(dark); L.new(v, br.inputs['Vector'])
    wv = _n(N, 'ShaderNodeTexWave', (-900, -200), Scale=6.0, Distortion=8.0); wv.bands_direction = 'X'
    wv.inputs['Detail'].default_value = 3.0; L.new(v, wv.inputs['Vector'])
    grain = _n(N, 'ShaderNodeMix', (-500, 0)); grain.data_type = 'RGBA'; grain.blend_type = 'MULTIPLY'
    grain.inputs['Factor'].default_value = 0.35
    L.new(br.outputs['Color'], grain.inputs[6]); L.new(wv.outputs['Color'], grain.inputs[7])
    L.new(grain.outputs[2], b.inputs['Base Color'])
    b.inputs['Roughness'].default_value = rough; b.inputs['Coat Weight'].default_value = 0.25 if floor else 0.15
    inv = _n(N, 'ShaderNodeMath', (-500, -400)); inv.operation = 'MULTIPLY_ADD'; inv.inputs[1].default_value = 0.1
    L.new(wv.outputs['Fac'], inv.inputs[0]); L.new(br.outputs['Fac'], inv.inputs[2])
    _bump(N, L, inv.outputs[0], b, 0.25, 0.004)
    return m


def concrete(name='concrete', color='#8d8b86', rough=0.85, stains=0.25):
    m, nt, N, L, b = _base(name); v = _coords(N, 'Object')
    L.new(_variation(N, L, v, color, stains, 1.2), b.inputs['Base Color'])
    b.inputs['Roughness'].default_value = rough
    nz = _n(N, 'ShaderNodeTexNoise', (-700, -400), Scale=60.0, Detail=8.0, Roughness=0.7); L.new(v, nz.inputs['Vector'])
    _bump(N, L, nz.outputs['Fac'], b, 0.3, 0.006)
    return m


def metal(name='steel', color='#b8b9bb', rough=0.28, brushed=True):
    m, nt, N, L, b = _base(name); v = _coords(N, 'Object')
    b.inputs['Base Color'].default_value = hex_lin(color); b.inputs['Metallic'].default_value = 1.0
    if brushed:
        nz = _n(N, 'ShaderNodeTexNoise', (-800, -200), Scale=1.0, Detail=10.0)
        mp = _n(N, 'ShaderNodeMapping', (-1000, -200)); mp.inputs['Scale'].default_value = (600, 2, 2)
        L.new(v, mp.inputs['Vector']); L.new(mp.outputs['Vector'], nz.inputs['Vector'])
        rr = _n(N, 'ShaderNodeMapRange', (-500, -100)); rr.inputs['To Min'].default_value = rough * 0.7
        rr.inputs['To Max'].default_value = rough * 1.3; L.new(nz.outputs['Fac'], rr.inputs['Value'])
        L.new(rr.outputs['Result'], b.inputs['Roughness'])
    else:
        b.inputs['Roughness'].default_value = rough
    return m


def glass(name='glass', color='#e8f2f4', rough=0.02, tint=1.0):
    m, nt, N, L, b = _base(name)
    b.inputs['Base Color'].default_value = hex_lin(color); b.inputs['Roughness'].default_value = rough
    b.inputs['Transmission Weight'].default_value = 1.0; b.inputs['IOR'].default_value = 1.45
    try:
        m.surface_render_method = 'DITHERED'; m.use_transparency_overlap = True
    except Exception:
        pass
    return m


def water(name='water', color='#cfe9f2'):
    m = glass(name, color, 0.0); m.node_tree.nodes['Principled BSDF'].inputs['IOR'].default_value = 1.333
    return m


def plastic(name='plastic', color='#e9e9e6', rough=0.35, coat=0.0):
    m, nt, N, L, b = _base(name); v = _coords(N, 'Object')
    L.new(_variation(N, L, v, color, 0.03, 4.0), b.inputs['Base Color'])
    b.inputs['Roughness'].default_value = rough; b.inputs['Coat Weight'].default_value = coat
    return m


def ceramic(name='ceramic', color='#f4f2ee'):
    return plastic(name, color, 0.12, 0.6)


def fabric(name='fabric', color='#6b4c3b', rough=0.9, scale=300.0):
    m, nt, N, L, b = _base(name); v = _coords(N, 'Object')
    L.new(_variation(N, L, v, color, 0.1, 3.0), b.inputs['Base Color'])
    b.inputs['Roughness'].default_value = rough; b.inputs['Sheen Weight'].default_value = 0.6
    wv = _n(N, 'ShaderNodeTexWave', (-700, -400), Scale=scale); L.new(v, wv.inputs['Vector'])
    _bump(N, L, wv.outputs['Fac'], b, 0.15, 0.001)
    return m


def leather(name='leather', color='#9a5a2a', rough=0.45):
    m, nt, N, L, b = _base(name); v = _coords(N, 'Object')
    L.new(_variation(N, L, v, color, 0.18, 2.0), b.inputs['Base Color'])
    b.inputs['Roughness'].default_value = rough; b.inputs['Coat Weight'].default_value = 0.2
    vo = _n(N, 'ShaderNodeTexVoronoi', (-700, -400), Scale=90.0); L.new(v, vo.inputs['Vector'])
    _bump(N, L, vo.outputs['Distance'], b, 0.25, 0.002)
    return m


def sand(name='sand', color='#d9a86a', ripple=True):
    m, nt, N, L, b = _base(name); v = _coords(N, 'Object')
    L.new(_variation(N, L, v, color, 0.14, 0.15), b.inputs['Base Color'])
    b.inputs['Roughness'].default_value = 0.95
    nz = _n(N, 'ShaderNodeTexNoise', (-700, -500), Scale=300.0, Detail=2.0); L.new(v, nz.inputs['Vector'])
    if ripple:
        wv = _n(N, 'ShaderNodeTexWave', (-700, -250), Scale=1.4, Distortion=3.0); wv.bands_direction = 'X'
        L.new(v, wv.inputs['Vector'])
        ad = _n(N, 'ShaderNodeMath', (-450, -350)); ad.operation = 'MULTIPLY_ADD'; ad.inputs[1].default_value = 0.6
        L.new(wv.outputs['Fac'], ad.inputs[0]); L.new(nz.outputs['Fac'], ad.inputs[2])
        _bump(N, L, ad.outputs[0], b, 0.4, 0.02)
    else:
        _bump(N, L, nz.outputs['Fac'], b, 0.3, 0.004)
    return m


def asphalt(name='asphalt', color='#3a3a3c'):
    m = concrete(name, color, 0.9, 0.18)
    return m


def grass(name='grass', color='#4f7a2c'):
    m, nt, N, L, b = _base(name); v = _coords(N, 'Object')
    L.new(_variation(N, L, v, color, 0.3, 0.8), b.inputs['Base Color']); b.inputs['Roughness'].default_value = 0.9
    nz = _n(N, 'ShaderNodeTexNoise', (-700, -400), Scale=200.0, Detail=4.0); L.new(v, nz.inputs['Vector'])
    _bump(N, L, nz.outputs['Fac'], b, 0.6, 0.01)
    return m


def rubber(name='rubber', color='#1a1a1a'):
    return plastic(name, color, 0.7)


def emissive(name='light', color='#fff3dd', strength=8.0):
    m, nt, N, L, b = _base(name)
    b.inputs['Base Color'].default_value = hex_lin(color)
    b.inputs['Emission Color'].default_value = hex_lin(color); b.inputs['Emission Strength'].default_value = strength
    return m


def screen(name='screen', color='#16202a', glow='#5fb2ff', strength=1.5):
    """phone/TV/monitor screen: dark glass with a soft glow"""
    m, nt, N, L, b = _base(name)
    b.inputs['Base Color'].default_value = hex_lin(color); b.inputs['Roughness'].default_value = 0.05
    b.inputs['Coat Weight'].default_value = 1.0
    b.inputs['Emission Color'].default_value = hex_lin(glow); b.inputs['Emission Strength'].default_value = strength
    return m


def food(name='food', color='#d6a04a', rough=0.6, sss=0.3):
    m, nt, N, L, b = _base(name); v = _coords(N, 'Object')
    L.new(_variation(N, L, v, color, 0.2, 8.0), b.inputs['Base Color']); b.inputs['Roughness'].default_value = rough
    b.inputs['Subsurface Weight'].default_value = sss; b.inputs['Subsurface Scale'].default_value = 0.01
    return m


def organic(name='organic', color='#c74a4a'):
    """tissue / organ look for anatomy (wet, subsurface)"""
    m = food(name, color, 0.3, 0.5); m.node_tree.nodes['Principled BSDF'].inputs['Coat Weight'].default_value = 0.6
    return m


def image_pbr(name, folder, scale=1.0):
    """Plug in a downloaded CC0 PBR set (folder with *color*/*albedo*, *rough*, *normal* images)."""
    m, nt, N, L, b = _base(name); v = _coords(N, 'Object', scale)
    files = os.listdir(folder)
    def find(*keys):
        for f in files:
            lf = f.lower()
            if any(k in lf for k in keys):
                return os.path.join(folder, f)
    for keys, sock, nonc in ((('color', 'albedo', 'diff'), 'Base Color', False), (('rough',), 'Roughness', True)):
        p = find(*keys)
        if p:
            t = _n(N, 'ShaderNodeTexImage', (-600, 0)); t.image = bpy.data.images.load(p); t.projection = 'BOX'
            if nonc: t.image.colorspace_settings.name = 'Non-Color'
            L.new(v, t.inputs['Vector']); L.new(t.outputs['Color'], b.inputs[sock])
    p = find('normal', 'nor_gl')
    if p:
        t = _n(N, 'ShaderNodeTexImage', (-600, -300)); t.image = bpy.data.images.load(p); t.image.colorspace_settings.name = 'Non-Color'
        t.projection = 'BOX'; L.new(v, t.inputs['Vector'])
        nm = _n(N, 'ShaderNodeNormalMap', (-300, -300)); L.new(t.outputs['Color'], nm.inputs['Color']); L.new(nm.outputs[0], b.inputs['Normal'])
    return m


PRESETS = {
    'wall_paint': lambda: paint('wall_paint', '#d9d0c1'),
    'wall_warm': lambda: paint('wall_warm', '#c9a27a'),
    'wall_hospital': lambda: paint('wall_hospital', '#dfe7e6'),
    'wall_prison': lambda: concrete('wall_prison', '#7d7b77', 0.9, 0.35),
    'tile_green': lambda: tiles('tile_green', '#1f7a5c'),
    'tile_white': lambda: tiles('tile_white', '#eeeeea', '#bdbab3', (0.15, 0.15), 0.2, offset=0.0),
    'tile_kitchen': lambda: tiles('tile_kitchen', '#e8e4dc', '#a9a49a', (0.10, 0.10), 0.2, offset=0.0),
    'floor_checker': lambda: checker_floor('floor_checker'),
    'wood_floor': lambda: wood('wood_floor', '#9a6a3e', '#3c2414'),
    'wood_dark': lambda: wood('wood_dark', '#5a3820', '#24150b', 0.12, 0.4, floor=False),
    'wood_light': lambda: wood('wood_light', '#c49a6c', '#6b4a2b', 0.1, 0.5, floor=False),
    'wood_panel': lambda: wood('wood_panel', '#8a4f2a', '#3a1f0f', 0.6, 0.35, floor=False),
    'concrete': lambda: concrete(),
    'concrete_floor': lambda: concrete('concrete_floor', '#6f6d69', 0.7, 0.2),
    'steel': lambda: metal('steel'),
    'steel_dark': lambda: metal('steel_dark', '#5d5f63', 0.35),
    'chrome': lambda: metal('chrome', '#e6e7e8', 0.06, False),
    'gold': lambda: metal('gold', '#e8b34a', 0.25, False),
    'glass': lambda: glass(),
    'water': lambda: water(),
    'plastic_white': lambda: plastic('plastic_white', '#ecebe7'),
    'plastic_black': lambda: plastic('plastic_black', '#151517', 0.4),
    'ceramic': lambda: ceramic(),
    'marble': lambda: plastic('marble', '#e9e6e0', 0.15, 0.5),
    'granite': lambda: concrete('granite', '#2b2a29', 0.3, 0.35),
    'fabric_sofa': lambda: fabric('fabric_sofa', '#55606e'),
    'fabric_bed': lambda: fabric('fabric_bed', '#e9e4da', 0.95, 500.0),
    'leather_tan': lambda: leather('leather_tan'),
    'sand': lambda: sand(),
    'asphalt': lambda: asphalt(),
    'grass': lambda: grass(),
    'rubber': lambda: rubber(),
    'light_warm': lambda: emissive('light_warm', '#ffe7c2', 10.0),
    'light_cool': lambda: emissive('light_cool', '#e8f3ff', 10.0),
    'screen': lambda: screen(),
    'skin_organ': lambda: organic('skin_organ', '#c45a54'),
    'paper': lambda: plastic('paper', '#f3f1ea', 0.8),
    'cardboard': lambda: fabric('cardboard', '#b08655', 0.85, 60.0),
}


def get(name, **kw):
    """Material by preset name (cached). With keyword args, a new variant is built (e.g. get('paint', color=...))."""
    key = (name, tuple(sorted(kw.items())))
    if key in _cache:
        try:
            if _cache[key].name in bpy.data.materials:      # still alive (a scene reset removes materials)
                return _cache[key]
        except ReferenceError:
            pass
        del _cache[key]
    if kw:
        fn = globals()[name]
        m = fn(name + '_' + '_'.join(str(v).strip('#') for v in kw.values()), **kw)
    elif name in PRESETS:
        m = PRESETS[name]()
    else:
        m = globals()[name]()
    _cache[key] = m
    return m
