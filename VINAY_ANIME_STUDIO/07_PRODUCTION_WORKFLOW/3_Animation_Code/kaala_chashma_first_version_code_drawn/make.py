"""aarav-2d driver. Run from inside a project folder.

  python make.py timeline            shot / line / caption times  -> timeline.json
  python make.py check               one frame of every shot      -> check_sheets/  (LOOK at them)
  python make.py audio               sound effects + music + mix  -> mix.m4a
  python make.py sample 30           first 30 seconds with sound  -> sample.mp4
  python make.py video               full render, resumable       -> parts/
  python make.py finalize            join, add sound, verify      -> the output named in project.json
  python make.py all                 timeline, audio, video, finalize
Options: --workers N (parallel render processes, default = CPU cores, at most 4)
"""
import hashlib, json, os, pathlib, shutil, subprocess, sys, time
from concurrent.futures import ThreadPoolExecutor, as_completed
from common import HERE, CFG, FPS, AUDIO, duration, total_frames

PIECE = 600
os.environ['PYTHONUTF8'] = '1'

def run(*cmd, quiet=False):
    r = subprocess.run([str(c) for c in cmd], cwd=HERE, capture_output=quiet, text=True, encoding='utf-8', errors='replace')
    if r.returncode:
        raise SystemExit((r.stderr or '')[-3000:] + f'\nFAILED: {" ".join(map(str, cmd))}')
    return r

def py(*args):
    run(sys.executable, *args)

def timeline():
    from playwright.sync_api import sync_playwright
    duration()
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path=__import__('os').environ.get('CHROME_PATH') or None,args=['--allow-file-access-from-files']); pg = b.new_page()
        errs = []; pg.on('pageerror', lambda e: errs.append(str(e)))
        pg.goto((HERE / 'page.html').as_uri()); pg.wait_for_timeout(500)
        if errs: raise SystemExit('\n'.join(errs))
        d = pg.evaluate("()=>({shots:SHOTS.map(s=>[s.a,s.b,s.line,s.tr||'']),lines:LINES.map(l=>[l.t,l.e,l.text]),caps:CAPS.map(c=>[c[0],c[1],c[2]])})")
        b.close()
    (HERE / 'timeline.json').write_text(json.dumps(d, ensure_ascii=False), encoding='utf-8')
    lens = [s[1] - s[0] for s in d['shots']]
    print(f"{len(d['lines'])} lines, {len(lens)} shots, average shot {sum(lens) / len(lens):.2f} s, longest {max(lens):.2f} s")

def check():
    shutil.rmtree(HERE / 'chk', ignore_errors=True); shutil.rmtree(HERE / 'check_sheets', ignore_errors=True)
    py('render.py', 'check')
    py('sheet.py', 'chk', 'check_sheets')
    print('Open check_sheets/ and look at every picture before rendering.')

def audio():
    if not (HERE / 'timeline.json').exists(): timeline()
    for s in ('sfx.py', 'music.py', 'mix.py'):
        print('>', s); py(s)

def fingerprint():
    h = hashlib.sha1()
    for f in sorted([*HERE.glob('*.js'), HERE / 'page.html', HERE / 'render.py', HERE / 'project.json']):
        if f.exists(): h.update(f.read_bytes())
    h.update(str(os.path.getsize(AUDIO)).encode())
    return h.hexdigest()

def video(workers):
    total, parts = total_frames(), HERE / 'parts'
    stamp = parts / 'stamp.txt'; now = fingerprint()
    if parts.exists() and (not stamp.exists() or stamp.read_text() != now):
        print('Story or engine changed: old pieces removed.'); shutil.rmtree(parts)
    parts.mkdir(exist_ok=True); stamp.write_text(now)
    jobs = [(f, min(f + PIECE, total), parts / f'p{f:05d}.mp4') for f in range(0, total, PIECE)]
    todo = [j for j in jobs if not j[2].exists()]
    print(f'{total} frames, {len(jobs)} pieces, {len(todo)} to render, {workers} at a time')
    t0 = time.time()
    with ThreadPoolExecutor(workers) as ex:
        futs = [ex.submit(run, sys.executable, 'render.py', 'range', a, b, dst.relative_to(HERE).as_posix(), quiet=True) for a, b, dst in todo]
        for n, f in enumerate(as_completed(futs), 1):
            f.result()
            left = (time.time() - t0) / n * (len(todo) - n)
            print(f'  {n}/{len(todo)} done, about {left / 60:.0f} min left', flush=True)
    missing = [j[2].name for j in jobs if not j[2].exists()]
    if missing: raise SystemExit(f'Missing pieces: {missing}. Run "python make.py video" again.')

def join(files, sound, out, seconds=None):
    (HERE / 'list.txt').write_text(''.join(f"file '{f.relative_to(HERE).as_posix()}'\n" for f in files), encoding='utf-8')
    cut = ['-t', seconds] if seconds else []
    run('ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', 'list.txt', '-i', sound,
        '-map', '0:v', '-map', '1:a', '-c', 'copy', *cut, '-movflags', '+faststart', out)

def sample(seconds):
    if not (HERE / 'mix.m4a').exists(): audio()
    dst = HERE / 'sample_video.mp4'
    py('render.py', 'range', 0, min(int(seconds * FPS), total_frames()), dst.name)
    join([dst], 'mix.m4a', 'sample.mp4', seconds)
    dst.unlink(); print('->', HERE / 'sample.mp4')

def finalize():
    files = sorted(p for p in (HERE / 'parts').glob('p*.mp4') if not p.name.endswith('.tmp.mp4'))
    want = len(range(0, total_frames(), PIECE))
    if len(files) != want: raise SystemExit(f'{len(files)} of {want} pieces present. Run "python make.py video" first.')
    if not (HERE / 'mix.m4a').exists(): audio()
    out = CFG['output']
    join(files, 'mix.m4a', out)
    print(run('ffprobe', '-v', 'error', '-show_entries', 'stream=codec_name,width,height,r_frame_rate,nb_frames', '-show_entries', 'format=duration,size', '-of', 'compact', out, quiet=True).stdout.strip())
    bad = run('ffmpeg', '-v', 'error', '-i', out, '-f', 'null', '-', quiet=True).stderr.strip()
    print('decode errors:', len(bad.splitlines()))
    r = run('ffmpeg', '-hide_banner', '-nostats', '-i', out, '-vn', '-af', 'ebur128=peak=true', '-f', 'null', '-', quiet=True).stderr
    print(' '.join(r[r.rindex('Summary:'):].split()))
    run('ffmpeg', '-v', 'error', '-y', '-i', out, '-vf', f'fps=1/{duration() / 50:.3f},scale=384:216,tile=5x10', '-frames:v', '1', 'final_sheet.jpg')
    print('->', HERE / out, '  (also look at final_sheet.jpg)')

def main():
    args = sys.argv[1:]
    workers = min(4, os.cpu_count() or 2)
    if '--workers' in args:
        i = args.index('--workers'); workers = int(args[i + 1]); del args[i:i + 2]
    cmd = args[0] if args else ''
    if cmd == 'timeline': timeline()
    elif cmd == 'check': check()
    elif cmd == 'audio': audio()
    elif cmd == 'sample': sample(float(args[1]) if len(args) > 1 else 30)
    elif cmd == 'video': video(workers)
    elif cmd == 'finalize': finalize()
    elif cmd == 'all': timeline(); audio(); video(workers); finalize()
    else: print(__doc__)

main()
