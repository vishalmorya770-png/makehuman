"""Render scene.blend to frames/0001.png ... (run by 1_render.bat / render.sh).
  blender -b scene.blend -P render.py -- --quality preview|final [--engine cycles|eevee] [--start N --end M]
Cycles uses your graphics card automatically (OptiX > CUDA > HIP > oneAPI > Metal), else the CPU."""
import bpy, sys, os
args = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
opt = lambda k, d: args[args.index(k) + 1] if k in args else d
HERE = os.path.dirname(bpy.data.filepath)
s = bpy.context.scene
q = opt('--quality', 'final'); eng = opt('--engine', 'cycles')
if eng == 'eevee':
    for e in ('BLENDER_EEVEE_NEXT', 'BLENDER_EEVEE'):
        try:
            s.render.engine = e; break
        except Exception:
            pass
    try:
        s.eevee.taa_render_samples = 64 if q == 'final' else 16
        s.eevee.use_raytracing = True; s.eevee.use_shadows = True
    except Exception:
        pass
else:
    s.render.engine = 'CYCLES'
    prefs = bpy.context.preferences.addons['cycles'].preferences
    chosen = 'NONE'
    for t in ('OPTIX', 'CUDA', 'HIP', 'ONEAPI', 'METAL'):
        try:
            prefs.compute_device_type = t; prefs.get_devices()
            devs = [d for d in prefs.devices if d.type == t]
            if devs:
                for d in prefs.devices: d.use = (d.type == t)
                chosen = t; break
        except Exception:
            pass
    s.cycles.device = 'GPU' if chosen != 'NONE' else 'CPU'
    print('RENDER DEVICE:', chosen if chosen != 'NONE' else 'CPU')
    s.cycles.samples = {'preview': 16, 'final': 96}.get(q, 96)
    s.cycles.use_denoising = True
s.render.resolution_percentage = 50 if q == 'preview' else 100
s.frame_start = int(opt('--start', s.frame_start)); s.frame_end = int(opt('--end', s.frame_end))
s.render.filepath = os.path.join(HERE, 'frames', '')
s.render.image_settings.file_format = 'PNG'; s.render.use_overwrite = True
bpy.ops.render.render(animation=True)
print('RENDER DONE')
