"""Low-res preview render here (CPU): python render_here.py scene.blend out_dir/ [start end] [pct] [spp]"""
import bpy, sys
a = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]
bpy.ops.wm.open_mainfile(filepath=a[0])
s = bpy.context.scene; s.cycles.device = 'CPU'
if len(a) > 3: s.frame_start, s.frame_end = int(a[2]), int(a[3])
s.render.resolution_percentage = int(a[4]) if len(a) > 4 else 40
s.cycles.samples = int(a[5]) if len(a) > 5 else 16
s.render.filepath = a[1]; bpy.ops.render.render(animation=True); print('DONE')
