"""Studio core: paths, config, scene setup, render quality presets, colour management, keyframe helpers.
Every studio module runs inside Blender (bpy) except where noted. Relative paths only: STUDIO_ROOT is found from
this file, so the folder can live anywhere (Windows or Linux)."""
import os, sys, json, math
import bpy
from mathutils import Vector

HERE = os.path.dirname(os.path.abspath(__file__))
SCRIPTS = os.path.dirname(HERE)
ROOT = os.path.dirname(SCRIPTS)
CONFIG = os.path.join(ROOT, 'config')
ASSETS = os.path.join(ROOT, 'assets')
if SCRIPTS not in sys.path:
    sys.path.insert(0, SCRIPTS)
os.environ.setdefault('KIT_DIR', SCRIPTS)

FPS = 30


def load_config(name):
    with open(os.path.join(CONFIG, name), encoding='utf-8') as f:
        return json.load(f)


def studio_config():
    return load_config('studio.json')


QUALITY = {
    # name: (percent of 1080x1920, eevee taa samples, cycles samples, max bounces, motion blur)
    'proxy': (25, 8, 4, 2, False),
    'preview': (50, 16, 12, 3, False),
    'standard': (100, 32, 48, 4, True),
    'high': (100, 64, 128, 6, True),
}


def hex_lin(h, a=1.0):
    h = h.lstrip('#'); c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    f = lambda v: v / 12.92 if v <= 0.04045 else ((v + 0.055) / 1.055) ** 2.4
    return (f(c[0]), f(c[1]), f(c[2]), a)


def new_scene(engine=None, quality='standard', res=(1080, 1920), fps=FPS, look='AgX - Medium High Contrast', exposure=0.0):
    """Empty scene with the studio defaults. engine: 'EEVEE' (default, from config/studio.json) or 'CYCLES'."""
    bpy.ops.wm.read_factory_settings(use_empty=True)
    s = bpy.context.scene
    cfg = {}
    try:
        cfg = studio_config()
    except Exception:
        pass
    engine = (engine or cfg.get('engine', 'EEVEE')).upper()
    s.render.resolution_x, s.render.resolution_y = res
    s.render.fps = fps; s.frame_start = 1
    s['vcv_quality'] = quality
    apply_quality(s, quality, engine)
    try:
        s.view_settings.view_transform = 'AgX'
        s.view_settings.look = look
        s.view_settings.exposure = exposure
    except Exception:
        try:
            s.view_settings.view_transform = 'Filmic'
        except Exception:
            pass
    s.render.image_settings.file_format = 'PNG'
    return s


def apply_quality(s, quality='standard', engine='EEVEE'):
    pct, taa, spp, bounces, mblur = QUALITY[quality]
    s.render.resolution_percentage = pct
    s.render.use_motion_blur = mblur; s.render.motion_blur_shutter = 0.4
    if engine.startswith('CYCLES'):
        s.render.engine = 'CYCLES'; s.cycles.device = 'CPU'
        s.cycles.samples = spp; s.cycles.use_denoising = True; s.cycles.use_adaptive_sampling = True
        s.cycles.max_bounces = max(bounces, 8); s.cycles.diffuse_bounces = min(bounces, 3); s.cycles.glossy_bounces = min(bounces, 3)
        s.cycles.transmission_bounces = 8; s.cycles.transparent_max_bounces = 16; s.cycles.volume_bounces = 0
        s.cycles.caustics_reflective = False; s.cycles.caustics_refractive = False
        s.render.use_persistent_data = True
    else:
        s.render.engine = 'BLENDER_EEVEE'
        e = s.eevee
        e.taa_render_samples = taa
        for attr, val in (('use_shadows', True), ('use_raytracing', quality in ('standard', 'high')),
                          ('shadow_ray_count', 1 if quality != 'high' else 2), ('shadow_step_count', 6),
                          ('use_gtao', True), ('gtao_distance', 0.6), ('use_bloom', True), ('bloom_intensity', 0.02),
                          ('fast_gi_method', 'GLOBAL_ILLUMINATION'), ('use_fast_gi', True)):
            try:
                setattr(e, attr, val)
            except Exception:
                pass
    s['vcv_engine'] = s.render.engine


# ---------- keyframes ----------
def sec(t, fps=FPS):
    return int(round(t * fps)) + 1


def key(ob, path, frame, value=None, interp='BEZIER', index=-1):
    if value is not None:
        setattr(ob, path, value)
    ob.keyframe_insert(path, frame=frame, index=index)
    return ob


def k_loc(ob, frame, loc):
    ob.location = Vector(loc); ob.keyframe_insert('location', frame=frame)


def k_rot(ob, frame, deg):
    ob.rotation_mode = 'XYZ' if ob.rotation_mode == 'QUATERNION' else ob.rotation_mode
    ob.rotation_euler = [math.radians(d) for d in deg]; ob.keyframe_insert('rotation_euler', frame=frame)


def k_scale(ob, frame, sc):
    ob.scale = (sc, sc, sc) if isinstance(sc, (int, float)) else sc; ob.keyframe_insert('scale', frame=frame)


def k_vis(ob, frame, visible):
    """show/hide (render + viewport) with constant interpolation"""
    for attr in ('hide_render', 'hide_viewport'):
        setattr(ob, attr, not visible); ob.keyframe_insert(attr, frame=frame)
    set_interp(ob, 'CONSTANT', paths=('hide_render', 'hide_viewport'))


def fcurves(ob_or_action):
    act = ob_or_action
    if hasattr(ob_or_action, 'animation_data'):
        if not ob_or_action.animation_data or not ob_or_action.animation_data.action:
            return []
        act = ob_or_action.animation_data.action
    try:
        return list(act.fcurves)
    except AttributeError:   # Blender 5 layered actions
        out = []
        for layer in act.layers:
            for strip in layer.strips:
                for cb in strip.channelbags:
                    out.extend(cb.fcurves)
        return out


def set_interp(ob, interp='BEZIER', paths=None):
    for fc in fcurves(ob):
        if paths and fc.data_path not in paths:
            continue
        for kp in fc.keyframe_points:
            kp.interpolation = interp


def ensure_fcurve(ob, path, idx):
    """the fcurve for ob.path[idx]; keys the current value at frame 1 first when the channel is not animated yet"""
    for fc in fcurves(ob):
        if fc.data_path == path and fc.array_index == idx:
            return fc
    try:
        ob.keyframe_insert(path, index=idx, frame=1)
    except Exception:
        return None
    for fc in fcurves(ob):
        if fc.data_path == path and fc.array_index == idx:
            return fc
    return None


def smooth_all():
    """auto-clamped bezier everywhere except visibility (constant)."""
    for o in list(bpy.data.objects) + [m for m in bpy.data.shape_keys]:
        for fc in fcurves(o):
            for kp in fc.keyframe_points:
                if fc.data_path in ('hide_render', 'hide_viewport') or fc.data_path.endswith('influence') and False:
                    kp.interpolation = 'CONSTANT'
                elif kp.interpolation != 'CONSTANT':
                    kp.handle_left_type = kp.handle_right_type = 'AUTO_CLAMPED'


def empty(name, loc=(0, 0, 0), parent=None, size=0.05):
    e = bpy.data.objects.new(name, None); e.empty_display_size = size
    bpy.context.scene.collection.objects.link(e); e.location = loc
    if parent:
        e.parent = parent
    return e


def link(ob, col=None):
    (col or bpy.context.scene.collection).objects.link(ob)
    return ob


def collection(name, parent=None):
    c = bpy.data.collections.get(name)
    if c is None:
        c = bpy.data.collections.new(name); (parent or bpy.context.scene.collection).children.link(c)
    return c


def save(path, pack=True):
    os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)
    if pack:
        try:
            bpy.ops.file.pack_all()
        except Exception:
            pass
    bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath(path), compress=True)
