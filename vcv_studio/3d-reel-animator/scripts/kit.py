"""3D reel kit for Blender (bpy). Studio cyclorama, lights, the one character AMAN (aman()), props,
cameras with focus pulls, shot markers. Import inside a bpy script:  import sys; sys.path.insert(0, KIT_DIR); from kit import *"""
import bpy, bmesh, math, mathutils
from mathutils import Vector, Euler

FPS = 24


# ---------- basics ----------
def hex_lin(h, a=1.0):
    h = h.lstrip('#'); c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    f = lambda v: v / 12.92 if v <= 0.04045 else ((v + 0.055) / 1.055) ** 2.4
    return (f(c[0]), f(c[1]), f(c[2]), a)


def reset(res=(1080, 1920), fps=FPS, samples=32):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    s = bpy.context.scene
    s.render.engine = 'CYCLES'; s.cycles.device = 'CPU'
    s.cycles.samples = samples; s.cycles.use_denoising = True; s.cycles.use_adaptive_sampling = True
    s.cycles.max_bounces = 6; s.cycles.glossy_bounces = 3; s.cycles.transmission_bounces = 4
    s.render.resolution_x, s.render.resolution_y = res; s.render.resolution_percentage = 100
    s.render.fps = fps; s.frame_start = 1
    s.render.use_motion_blur = True; s.render.motion_blur_shutter = 0.5
    s.render.image_settings.file_format = 'PNG'
    try:
        s.view_settings.view_transform = 'Standard'; s.view_settings.look = 'None'; s.view_settings.exposure = -0.15
    except Exception:
        pass
    return s


def mat(name, color, rough=0.5, metal=0.0, sss=0.0, sss_col=None, coat=0.0, sheen=0.0, emit=None, emit_str=0.0):
    m = bpy.data.materials.new(name); m.use_nodes = True
    b = m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = hex_lin(color) if isinstance(color, str) else color
    b.inputs['Roughness'].default_value = rough; b.inputs['Metallic'].default_value = metal
    if sss:
        b.inputs['Subsurface Weight'].default_value = sss
        b.inputs['Subsurface Radius'].default_value = sss_col or (1.0, 0.35, 0.2)
        b.inputs['Subsurface Scale'].default_value = 0.03
    if coat: b.inputs['Coat Weight'].default_value = coat
    if sheen: b.inputs['Sheen Weight'].default_value = sheen
    if emit:
        b.inputs['Emission Color'].default_value = hex_lin(emit); b.inputs['Emission Strength'].default_value = emit_str
    return m


def put(ob, parent=None, material=None, smooth=True, subsurf=0):
    if parent: ob.parent = parent
    if material:
        ob.data.materials.clear(); ob.data.materials.append(material)
    if smooth and ob.type == 'MESH':
        for p in ob.data.polygons: p.use_smooth = True
    if subsurf:
        mo = ob.modifiers.new('sub', 'SUBSURF'); mo.levels = subsurf; mo.render_levels = subsurf
    return ob


def sphere(name, loc, r, material=None, parent=None, scale=(1, 1, 1), seg=48):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=r, location=loc, segments=seg, ring_count=seg // 2)
    o = bpy.context.object; o.name = name; o.scale = scale
    return put(o, parent, material)


def empty(name, loc=(0, 0, 0), parent=None, rot=(0, 0, 0)):
    o = bpy.data.objects.new(name, None); bpy.context.scene.collection.objects.link(o)
    o.empty_display_size = 0.05; o.parent = parent; o.location = loc; o.rotation_euler = rot
    return o


def capsule(name, length, r, material=None, parent=None, loc=(0, 0, 0)):
    """limb segment hanging from its pivot along -Z (pivot = origin), round ends"""
    bpy.ops.mesh.primitive_cylinder_add(radius=r, depth=length, vertices=32, location=(0, 0, -length / 2))
    o = bpy.context.object; o.name = name
    bpy.ops.object.transform_apply(location=True)
    o.location = loc
    put(o, parent, material)
    bv = o.modifiers.new('bev', 'BEVEL'); bv.width = r * 0.9; bv.segments = 6; bv.limit_method = 'ANGLE'
    return o


def rbox(name, size, loc, material=None, bevel=0.03, parent=None):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc); o = bpy.context.object; o.name = name
    o.scale = size; bpy.ops.object.transform_apply(scale=True)
    put(o, parent, material, smooth=False)
    bv = o.modifiers.new('bev', 'BEVEL'); bv.width = bevel; bv.segments = 5
    o.data.polygons.foreach_set('use_smooth', [True] * len(o.data.polygons))
    try:
        o.modifiers.new('wn', 'WEIGHTED_NORMAL')
    except Exception:
        pass
    return o


def key(ob, path, frame, value, interp='BEZIER'):
    setattr(ob, path, value) if not isinstance(path, tuple) else None
    ob.keyframe_insert(data_path=path, frame=frame)
    ad = ob.animation_data
    if ad and ad.action:
        for fc in _fcurves(ad.action):
            if fc.data_path == path:
                for kp in fc.keyframe_points:
                    if int(kp.co[0]) == frame: kp.interpolation = interp


def _fcurves(action):
    try:
        return list(action.fcurves)
    except Exception:  # layered actions (Blender 4.4+)
        out = []
        for layer in action.layers:
            for strip in layer.strips:
                for cb in strip.channelbags: out += list(cb.fcurves)
        return out


def k_rot(ob, frame, deg, interp='BEZIER'):
    ob.rotation_euler = Euler([math.radians(d) for d in deg]); key(ob, 'rotation_euler', frame, ob.rotation_euler, interp)


def k_loc(ob, frame, loc, interp='BEZIER'):
    ob.location = loc; key(ob, 'location', frame, ob.location, interp)


def k_scale(ob, frame, sc, interp='BEZIER'):
    ob.scale = sc; key(ob, 'scale', frame, ob.scale, interp)


def k_show(ob, frame, visible):
    """hard visibility switch at a frame (children follow via their own keys if needed)"""
    for o in [ob] + list(ob.children_recursive):
        o.hide_render = not visible; o.keyframe_insert('hide_render', frame=frame)
        o.hide_viewport = not visible; o.keyframe_insert('hide_viewport', frame=frame)


def sec(t):
    return int(round(t * FPS)) + 1


# ---------- set ----------
def cyclorama(color='#4fb3e6', width=30, floor_front=12, radius=3.0, height=14, back=6):
    """seamless studio: floor -> quarter-circle cove -> back wall, one colour (no horizon line)"""
    prof = [(-floor_front, 0)]
    prof += [(back - radius + radius * math.sin(a), radius - radius * math.cos(a))
             for a in [i / 16 * math.pi / 2 for i in range(17)]]
    prof += [(back, height)]
    me = bpy.data.meshes.new('cyc'); bm = bmesh.new()
    rows = [[bm.verts.new((x, y, z)) for (y, z) in prof] for x in (-width / 2, width / 2)]
    for i in range(len(prof) - 1):
        bm.faces.new((rows[0][i], rows[1][i], rows[1][i + 1], rows[0][i + 1]))
    bm.to_mesh(me); bm.free()
    o = bpy.data.objects.new('Cyclorama', me); bpy.context.scene.collection.objects.link(o)
    put(o, material=mat('cyc', color, rough=0.75))
    return o


def world(color='#7cc7ee', strength=0.4):
    w = bpy.data.worlds.new('W'); bpy.context.scene.world = w; w.use_nodes = True
    bg = w.node_tree.nodes['Background']; bg.inputs[0].default_value = hex_lin(color); bg.inputs[1].default_value = strength


def area(name, loc, target, power, size, color=(1, 1, 1)):
    d = bpy.data.lights.new(name, 'AREA'); d.energy = power; d.size = size; d.color = color; d.shape = 'DISK'
    o = bpy.data.objects.new(name, d); bpy.context.scene.collection.objects.link(o); o.location = loc
    o.rotation_euler = (Vector(target) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler()
    return o


def studio_lights(center=(0, 0, 1.0), key=420, rim=900, fill=110):
    """bright high-key: warm soft key front-left, strong cool rim from behind, soft fill right"""
    c = Vector(center)
    area('Key', c + Vector((-2.4, -3.0, 2.6)), c, key, 3.0, (1.0, 0.95, 0.88))
    area('Rim', c + Vector((1.8, 2.6, 2.8)), c, rim, 1.6, (0.9, 0.96, 1.0))
    area('Fill', c + Vector((3.0, -1.5, 1.2)), c, fill, 3.0, (0.85, 0.93, 1.0))


# ---------- props ----------
def table(loc=(0, 0, 0), top=(1.5, 0.9), h=0.76, color='#2f8fd6'):
    m = mat('table', color, rough=0.35, coat=0.3)
    g = empty('Table', loc)
    rbox('TableTop', (top[0], top[1], 0.06), (0, 0, h - 0.03), m, 0.02, g)
    for sx in (-1, 1):
        for sy in (-1, 1):
            rbox('Leg', (0.06, 0.06, h - 0.06), (sx * (top[0] / 2 - 0.08), sy * (top[1] / 2 - 0.08), (h - 0.06) / 2), m, 0.012, g)
    return g


def stool(loc, color='#2a7fc4'):
    m = mat('stool', color, rough=0.4)
    g = empty('Stool', loc)
    bpy.ops.mesh.primitive_cylinder_add(radius=0.2, depth=0.05, location=(0, 0, 0.45), vertices=48)
    put(bpy.context.object, g, m)
    for a in range(4):
        x, y = 0.13 * math.cos(a * math.pi / 2 + .78), 0.13 * math.sin(a * math.pi / 2 + .78)
        rbox('sl', (0.035, 0.035, 0.43), (x, y, 0.215), m, 0.008, g)
    return g


def coin(name='Coin', r=0.045, t=0.007, symbol='₹', font=None):
    copper = mat('coin', '#f2994f', rough=0.3, metal=0.65, coat=0.6)
    bpy.ops.mesh.primitive_cylinder_add(radius=r, depth=t, vertices=96); c = bpy.context.object; c.name = name
    put(c, material=copper, smooth=False)
    bv = c.modifiers.new('bev', 'BEVEL'); bv.width = t * 0.35; bv.segments = 4
    bpy.ops.mesh.primitive_torus_add(major_radius=r * 0.86, minor_radius=t * 0.12, major_segments=96, minor_segments=8)
    rim = bpy.context.object; rim.scale = (1, 1, 1); put(rim, c, copper)
    rim2 = rim.copy(); rim2.data = rim.data; bpy.context.scene.collection.objects.link(rim2)
    rim.location = (0, 0, t / 2); rim2.location = (0, 0, -t / 2)
    for side in (1, -1):
        cu = bpy.data.curves.new('sym', 'FONT'); cu.body = symbol; cu.align_x = 'CENTER'; cu.align_y = 'CENTER'
        cu.size = r * 1.2; cu.extrude = t * 0.12
        if font: cu.font = bpy.data.fonts.load(font, check_existing=True)
        o = bpy.data.objects.new('sym', cu); bpy.context.scene.collection.objects.link(o)
        o.parent = c; o.location = (0, 0, side * t / 2); o.rotation_euler = (0 if side > 0 else math.pi, 0, 0)
        o.data.materials.append(copper)
    return c


def glow_text(name, text, font=None, color='#39ff7a', strength=6.0, size=0.18):
    cu = bpy.data.curves.new(name, 'FONT'); cu.body = text; cu.align_x = 'CENTER'; cu.align_y = 'CENTER'
    cu.size = size; cu.extrude = size * 0.08; cu.bevel_depth = size * 0.012
    if font: cu.font = bpy.data.fonts.load(font, check_existing=True)
    o = bpy.data.objects.new(name, cu); bpy.context.scene.collection.objects.link(o)
    o.data.materials.append(mat(name + 'm', color, rough=0.3, emit=color, emit_str=strength))
    o.rotation_euler = (math.radians(90), 0, 0)
    return o


# ---------- the one character: Aman (photoreal, MakeHuman CC0 body; see aman_real.py) ----------
class Rig:
    pass


XRAY = {'cyan': '#2ee6ff', 'red': '#ff3b3b', 'green': '#38ff7a'}


def xray_mat(name, color='#2ee6ff', strength=1.1):
    """the references' glass body: see-through in the middle, glowing at the edges (fresnel)"""
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear()
    out = nt.nodes.new('ShaderNodeOutputMaterial'); mix = nt.nodes.new('ShaderNodeMixShader')
    lw = nt.nodes.new('ShaderNodeLayerWeight'); lw.inputs['Blend'].default_value = 0.45
    tr = nt.nodes.new('ShaderNodeBsdfTransparent'); tr.inputs['Color'].default_value = hex_lin(color)
    gl = nt.nodes.new('ShaderNodeBsdfPrincipled'); gl.inputs['Base Color'].default_value = hex_lin(color)
    gl.inputs['Roughness'].default_value = 0.12; gl.inputs['Coat Weight'].default_value = 1.0
    gl.inputs['Emission Color'].default_value = hex_lin(color); gl.inputs['Emission Strength'].default_value = strength
    add = nt.nodes.new('ShaderNodeMixShader')   # faint body tint so the figure never vanishes
    add.inputs['Fac'].default_value = 0.1
    nt.links.new(tr.outputs[0], add.inputs[1]); nt.links.new(gl.outputs[0], add.inputs[2])
    nt.links.new(lw.outputs['Facing'], mix.inputs['Fac'])
    nt.links.new(add.outputs[0], mix.inputs[1]); nt.links.new(gl.outputs[0], mix.inputs[2])
    nt.links.new(mix.outputs[0], out.inputs['Surface'])
    try: m.surface_render_method = 'BLENDED'
    except Exception: pass
    return m


def aman(name='Aman', loc=(0, 0, 0), facing_deg=0, seated=False, look='real', colors=None, scale=1.0, blend=None):
    """AMAN: the skill's one character. Photoreal Indian man, ~28, 1.76 m, short black hair swept back,
    light stubble, fair wheatish skin, mustard-yellow tee, black jeans, white sneakers. Appended from assets/aman_real.blend.
    look='real' | 'xray' (cyan glass body) | 'xray_red' | 'xray_green' (the references' explainer mannequin).
    Root = hip pivot (standing: put root at z = R.hip_height). Faces -Y. Pivots (empties you key):
    root, spine, neck, head, sh_L/R, el_L/R, hand_L/R, hip_L/R, knee_L/R, foot_L/R, eye_L/R, harness.
    L = screen left when the camera looks from the front. Face = shape keys (blink(), mouth(), expression()).
    colors: optional {'shirt': '#hex', 'pants': '#hex'} to recolour the clothes ('jeans' = 'pants')."""
    import aman_real
    d = aman_real.load(name, loc, facing_deg, seated, scale, blend)
    R = Rig(); R.name = name; R.look = look; R.real = True
    for k, v in d['piv'].items():
        setattr(R, k, v)
    R.face_objs = d['face']; R.objs = d['objs']; R.hip_height = d['hip_height']
    R.jaw = R.mouth_open
    O = d['objs']
    if colors:
        colors = dict(colors)
        if 'pants' in colors: colors['jeans'] = colors['pants']
        for part, mname in (('shirt', 'Tee'), ('jeans', 'Jeans')):
            if part in colors and mname in O:
                m = O[mname].data.materials[0].copy(); O[mname].data.materials[0] = m
                for n in m.node_tree.nodes:
                    if n.type == 'VALTORGB':
                        c = hex_lin(colors[part])
                        n.color_ramp.elements[0].color = tuple(x * 0.8 for x in c[:3]) + (1,)
                        n.color_ramp.elements[1].color = tuple(x * 1.15 for x in c[:3]) + (1,)
    if look.startswith('xray'):
        gm = xray_mat(name + '_xray', XRAY.get(look.split('_')[1] if '_' in look else 'cyan', '#2ee6ff'))
        for k, o in O.items():
            if o.type in ('MESH', 'CURVES'):
                o.hide_render = True; o.hide_viewport = True
        bx = O['BodyXray']                       # full body without clothes cut-outs
        bx.hide_render = False; bx.hide_viewport = False
        bx.data.materials.clear(); bx.data.materials.append(gm)
    expression(R, 'neutral')
    return R


def blink(R, frame, dur=4):
    """close and open the eyelids"""
    import aman_real
    aman_real.blink(R, frame, dur)


def mouth(R, frame, kind):
    """'smile' (closed lips, soft smile) or 'open' (talking/surprised)"""
    import aman_real
    aman_real.mouth(R, frame, kind)


def expression(R, kind='neutral', frame=None):
    """set a face: neutral | happy | talk | surprised | worried | angry | eyes_closed. Keys it if frame is given."""
    import aman_real
    aman_real.expression(R, kind, frame)


# ---------- camera ----------
def camera(name, lens=35, fstop=2.8, focus=None, sensor=36):
    d = bpy.data.cameras.new(name); d.lens = lens; d.sensor_width = sensor
    d.dof.use_dof = True; d.dof.aperture_fstop = fstop
    o = bpy.data.objects.new(name, d); bpy.context.scene.collection.objects.link(o)
    if focus is not None: d.dof.focus_object = focus
    return o


def aim(cam, target):
    """track-to an empty/object so moves are just keyed locations"""
    c = cam.constraints.new('TRACK_TO'); c.target = target; c.track_axis = 'TRACK_NEGATIVE_Z'; c.up_axis = 'UP_Y'
    return c


def shot(cam, frame):
    m = bpy.context.scene.timeline_markers.new(cam.name, frame=frame); m.camera = cam


def ease_all(interp='BEZIER'):
    for o in bpy.data.objects:
        if o.animation_data and o.animation_data.action:
            for fc in _fcurves(o.animation_data.action):
                for kp in fc.keyframe_points:
                    if fc.data_path not in ('hide_render', 'hide_viewport'):
                        kp.easing = 'AUTO'
                    else:
                        kp.interpolation = 'CONSTANT'


def pose_arm(R, side, frame, upper, fore, hand=(0, 0, 0), interp='BEZIER'):
    """Pose an arm by DIRECTIONS (in the torso's own frame: +x = character's left side of screen... i.e. object +X,
    -Y = where the character faces, +Z = up). upper = shoulder->elbow, fore = elbow->hand. No euler guessing."""
    down = Vector((0, 0, -1))
    u = Vector(upper).normalized(); f = Vector(fore).normalized()
    q1 = down.rotation_difference(u)
    f_local = q1.inverted() @ f
    q2 = down.rotation_difference(f_local)
    sh, el, hd = getattr(R, 'sh_' + side), getattr(R, 'el_' + side), getattr(R, 'hand_' + side)
    for ob, q in ((sh, q1), (el, q2)):
        ob.rotation_mode = 'QUATERNION'; ob.rotation_quaternion = q
        key(ob, 'rotation_quaternion', frame, ob.rotation_quaternion, interp)
    k_rot(hd, frame, hand, interp)
