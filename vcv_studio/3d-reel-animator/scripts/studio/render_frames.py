"""Resumable frame renderer with real progress (one PNG per frame; existing frames are skipped).
    python scripts/runb.py scripts/studio/render_frames.py <scene.blend> [--quality proxy|preview|standard|high]
                          [--engine CYCLES|EEVEE] [--start N] [--end M] [--out DIR] [--every K]
Writes <out>/render_log.jsonl (frame, seconds, camera) so the dashboard can show progress and an ETA.
Never changes the resolution silently: the quality preset decides it and it is printed at the start and logged."""
import os, sys, time, json
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import bpy
from studio import core

a = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]
opt = lambda k, d=None: a[a.index(k) + 1] if k in a else d
blend = os.path.abspath(a[0])
bpy.ops.wm.open_mainfile(filepath=blend)
s = bpy.context.scene
eng = opt('--engine')
if eng:
    s.render.engine = 'CYCLES' if eng.upper() == 'CYCLES' else 'BLENDER_EEVEE'
q = opt('--quality')
if q:
    core.apply_quality(s, q, 'CYCLES' if s.render.engine == 'CYCLES' else 'EEVEE')
out = os.path.abspath(opt('--out', os.path.join(os.path.dirname(blend), 'frames')))
os.makedirs(out, exist_ok=True)
f0 = int(opt('--start', s.frame_start)); f1 = int(opt('--end', s.frame_end)); every = int(opt('--every', 1))
W = s.render.resolution_x * s.render.resolution_percentage // 100; H = s.render.resolution_y * s.render.resolution_percentage // 100
print(f'RENDER {blend}\n  engine {s.render.engine}  {W}x{H} ({s.render.resolution_percentage}% of {s.render.resolution_x}x{s.render.resolution_y})'
      f'  frames {f0}-{f1} every {every}  -> {out}', flush=True)
markers = sorted([m for m in s.timeline_markers if m.camera], key=lambda m: m.frame)
log = open(os.path.join(out, 'render_log.jsonl'), 'a')
todo = [f for f in range(f0, f1 + 1, every) if not os.path.exists(os.path.join(out, f'{f:04d}.png'))]
print(f'  {len(todo)} frames to render ({(f1 - f0) // every + 1 - len(todo)} already done)', flush=True)
times = []
for i, f in enumerate(todo):
    t = time.time()
    s.frame_set(f)
    for m in markers:
        if m.frame <= f: s.camera = m.camera
    s.render.filepath = os.path.join(out, f'{f:04d}.png')
    bpy.ops.render.render(write_still=True)
    dt = time.time() - t; times.append(dt)
    eta = sum(times[-10:]) / len(times[-10:]) * (len(todo) - i - 1)
    log.write(json.dumps({'frame': f, 'sec': round(dt, 2), 'camera': s.camera.name if s.camera else None, 'res': [W, H]}) + '\n'); log.flush()
    print(f'PROGRESS {i + 1}/{len(todo)} frame {f} {dt:.1f}s ETA {eta / 60:.1f} min', flush=True)
print('RENDER DONE', len(todo), 'frames', round(sum(times) / 60, 1), 'min')
