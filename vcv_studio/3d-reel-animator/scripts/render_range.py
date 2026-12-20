"""Open a scene and render frame ranges with render.py's settings (frames that already exist are skipped).
python scripts/runb.py scripts/render_range.py <scene.blend> <quality> <start-end> [<start-end> ...]"""
import os, sys, runpy
import bpy
a = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]
blend, q, ranges = a[0], a[1], a[2:]
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'render.py')
for r in ranges:
    s0, s1 = r.split('-')
    bpy.ops.wm.open_mainfile(filepath=os.path.abspath(blend))
    sys.argv = ['blender', '--', '--quality', q, '--start', s0, '--end', s1]
    runpy.run_path(R, run_name='__main__')
print('ALL RANGES DONE')
