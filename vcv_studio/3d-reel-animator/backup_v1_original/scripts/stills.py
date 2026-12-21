"""python stills.py scene.blend out_dir pct spp f1 f2 ...  -> out_dir/fNNNN.png  (renders with Cycles CPU, any saved engine/output)"""
import bpy, sys
a = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]; bpy.ops.wm.open_mainfile(filepath=a[0]); s = bpy.context.scene
s.render.engine = 'CYCLES'; s.cycles.device = 'CPU'; s.cycles.use_denoising = True
try: s.render.image_settings.media_type = 'IMAGE'
except Exception: pass
s.render.image_settings.file_format = 'PNG'
s.render.resolution_percentage = int(a[2]); s.cycles.samples = int(a[3])
for f in a[4:]:
    s.frame_set(int(f)); s.render.filepath = f'{a[1]}/f{int(f):04d}.png'; bpy.ops.render.render(write_still=True)
print('DONE')
