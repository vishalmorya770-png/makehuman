"""python preview_chunk.py reel.blend out_dir f0 f1 [w h spp] -> low-res Cycles PNG frames (EEVEE can't run headless here)"""
import bpy, sys
a = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]
bpy.ops.wm.open_mainfile(filepath=a[0]); s = bpy.context.scene
w, h, spp = (int(a[4]), int(a[5]), int(a[6])) if len(a) > 6 else (480, 854, 4)
s.render.engine = 'CYCLES'; s.cycles.device = 'CPU'; s.cycles.samples = spp; s.cycles.use_denoising = True
s.cycles.max_bounces = 3; s.render.threads_mode = 'FIXED'; s.render.threads = 1; s.render.use_persistent_data = True
s.render.resolution_x, s.render.resolution_y, s.render.resolution_percentage = w, h, 100
try: s.render.image_settings.media_type = 'IMAGE'
except Exception: pass
s.render.image_settings.file_format = 'PNG'; s.render.filepath = a[1] + '/p'
s.frame_start, s.frame_end = int(a[2]), int(a[3])
bpy.ops.render.render(animation=True); print('CHUNK DONE', a[2], a[3])
