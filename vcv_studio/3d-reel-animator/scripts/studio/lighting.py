"""Lighting presets (motivated, physically plausible, EEVEE + Cycles).

    from studio import lighting as Li
    Li.apply('indoor_warm', target=(0, 0, 1.2))

Each preset sets: world (sky or tinted ambient), a key (sun or area), a fill and a rim, plus exposure.
Practical lights from props (ceiling panels, lamps, windows) add on top - they are the motivation for the key.
Presets: daylight, indoor_warm, indoor_cool, night, sunset, sunrise, desert, hospital, dramatic, emergency, diagram.
"""
import math, bpy
from mathutils import Vector
from .core import hex_lin

PRESETS = {
    #            world(type, colour/params, strength)       key(type, colour, power, dir/pos, size)   fill  rim   exposure
    'daylight':    dict(world=('sky', dict(elev=48, azim=135, dust=1.0), 0.55), key=('sun', '#fff2df', 3.2, (48, 135), 1.5),
                        fill=('#cfe2ff', 0.0), rim=('#ffffff', 0.0), exposure=0.0),
    'desert':      dict(world=('sky', dict(elev=62, azim=160, dust=2.5), 0.7), key=('sun', '#fff1d6', 4.5, (62, 160), 0.8),
                        fill=('#ffe1b8', 0.0), rim=('#ffffff', 0.0), exposure=-0.35),
    'sunset':      dict(world=('sky', dict(elev=6, azim=250, dust=4.0), 0.6), key=('sun', '#ffb36b', 2.6, (6, 250), 2.0),
                        fill=('#8fa8ff', 0.0), rim=('#ffd0a0', 0.0), exposure=0.3),
    'sunrise':     dict(world=('sky', dict(elev=8, azim=90, dust=3.0), 0.55), key=('sun', '#ffc58a', 2.4, (8, 90), 2.0),
                        fill=('#9fb6ff', 0.0), rim=('#ffd8b0', 0.0), exposure=0.3),
    'indoor_warm': dict(world=('color', '#3b3530', 0.35), key=('area', '#ffd9b0', 180, (-1.6, -2.2, 2.4), 1.6),
                        fill=('#c9dcff', 35), rim=('#ffe6c8', 120), exposure=0.0),
    'indoor_cool': dict(world=('color', '#323840', 0.35), key=('area', '#eef4ff', 180, (-1.6, -2.2, 2.4), 1.6),
                        fill=('#fff0dc', 30), rim=('#dfefff', 110), exposure=0.0),
    'hospital':    dict(world=('color', '#3a4246', 0.45), key=('area', '#f3f9ff', 200, (-1.2, -2.0, 2.5), 2.0),
                        fill=('#e9fff7', 50), rim=('#ffffff', 90), exposure=0.1),
    'night':       dict(world=('color', '#0d1424', 0.25), key=('area', '#9db8ff', 90, (2.0, -1.5, 2.8), 2.5),
                        fill=('#ffb46b', 20), rim=('#7fa2ff', 140), exposure=0.2),
    'dramatic':    dict(world=('color', '#14161a', 0.15), key=('spot', '#ffe2c0', 650, (-1.0, -1.6, 3.0), 0.3),
                        fill=('#5d7cff', 8), rim=('#bcd2ff', 220), exposure=0.0),
    'emergency':   dict(world=('color', '#120808', 0.15), key=('area', '#ff3020', 160, (1.2, -1.5, 2.5), 1.0),
                        fill=('#2040ff', 25), rim=('#ff4030', 200), exposure=0.15, flash=True),
    'diagram':     dict(world=('color', '#2a6fa6', 0.9), key=('area', '#ffffff', 260, (-1.5, -2.5, 3.0), 3.0),
                        fill=('#bfe1ff', 80), rim=('#ffffff', 220), exposure=0.0),
}


def _light(name, kind, color, power, size=1.0):
    L = bpy.data.lights.new(name, kind.upper()); L.color = hex_lin(color)[:3]; L.energy = power
    if kind == 'area':
        L.size = size; L.shape = 'DISK'
    elif kind == 'sun':
        L.angle = math.radians(size)
    elif kind == 'spot':
        L.spot_size = math.radians(55); L.spot_blend = 0.5; L.shadow_soft_size = size
    o = bpy.data.objects.new(name, L); bpy.context.scene.collection.objects.link(o); o['vcv_light'] = 1
    return o


def _aim(o, target):
    d = Vector(target) - o.location; o.rotation_euler = d.to_track_quat('-Z', 'Y').to_euler()


def world(kind, params, strength):
    s = bpy.context.scene
    w = bpy.data.worlds.new('World_' + kind); s.world = w; w.use_nodes = True
    nt = w.node_tree; bg = nt.nodes['Background']
    if kind == 'sky':
        sk = nt.nodes.new('ShaderNodeTexSky')
        for t in ('MULTIPLE_SCATTERING', 'NISHITA', 'PREETHAM'):
            try:
                sk.sky_type = t; break
            except Exception:
                continue
        try:
            sk.sun_elevation = math.radians(params['elev']); sk.sun_rotation = math.radians(params['azim'])
            sk.air_density = 1.0; sk.aerosol_density = params.get('dust', 1.0)
            sk.sun_disc = False
        except Exception:
            pass
        nt.links.new(sk.outputs['Color'], bg.inputs['Color'])
    else:
        bg.inputs['Color'].default_value = hex_lin(params)
    bg.inputs['Strength'].default_value = strength
    return w


def apply(name='indoor_warm', target=(0, 0, 1.2), scale=1.0, clear=True):
    """Apply a preset around target (the main action). scale multiplies every light's power (bigger rooms -> >1)."""
    s = bpy.context.scene
    if clear:
        for o in [o for o in s.objects if o.get('vcv_light')]:
            bpy.data.objects.remove(o)
    p = PRESETS[name]
    wk, wp, ws = p['world']; world(wk, wp, ws)
    kk, kc, kp, kd, ksz = p['key']
    T = Vector(target)
    if kk == 'sun':
        k = _light('Key_sun', 'sun', kc, kp * scale, ksz)
        el, az = math.radians(kd[0]), math.radians(kd[1])
        k.rotation_euler = (math.pi / 2 - el, 0, az + math.pi / 2)
    else:
        k = _light('Key', kk, kc, kp * scale, ksz); k.location = T + Vector(kd); _aim(k, T)
    fc, fp = p['fill']
    if fp:
        f = _light('Fill', 'area', fc, fp * scale, 3.0); f.location = T + Vector((2.2, -2.0, 0.6)); _aim(f, T)
    rc, rp = p['rim']
    if rp:
        r = _light('Rim', 'area', rc, rp * scale, 1.2); r.location = T + Vector((0.8, 2.4, 1.4)); _aim(r, T + Vector((0, 0, 0.3)))
    try:
        s.view_settings.exposure = p['exposure']
    except Exception:
        pass
    s['vcv_lighting'] = name
    return k


def move_rig(target):
    """re-centre key/fill/rim on a new subject (per shot) without changing the look"""
    s = bpy.context.scene; T = Vector(target)
    offs = {'Key': None, 'Fill': Vector((2.2, -2.0, 0.6)), 'Rim': Vector((0.8, 2.4, 1.4))}
    p = PRESETS.get(s.get('vcv_lighting', 'indoor_warm'))
    if p and p['key'][0] != 'sun':
        offs['Key'] = Vector(p['key'][3])
    for n, off in offs.items():
        o = s.objects.get(n)
        if o and off is not None:
            o.location = T + off; _aim(o, T)


def key_flash(light_name, f0, f1, period=10, lo=0.1, hi=1.0):
    """emergency/alarm pulse on a light's power"""
    o = bpy.data.objects.get(light_name)
    if not o:
        return
    base = o.data.energy
    for f in range(f0, f1, period // 2):
        o.data.energy = base * (hi if (f // (period // 2)) % 2 == 0 else lo); o.data.keyframe_insert('energy', frame=f)
