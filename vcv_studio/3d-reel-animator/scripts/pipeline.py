"""VishalCartoonVerse CINEMATIC pipeline: topic -> storyboard -> voice -> timeline -> 3D build -> stills -> render -> post -> MP4 -> QA.
Each step checks that its output files really exist before it is marked done (projects/X/status.json).

    python scripts/pipeline.py new      projects/X "topic" A 60      (storyboard skeleton to fill)
    python scripts/pipeline.py validate projects/X
    python scripts/pipeline.py voice    projects/X                   (script.json + narration.wav + timing.json)
    python scripts/pipeline.py build    projects/X [--quality preview] [--engine EEVEE|CYCLES]
    python scripts/pipeline.py stills   projects/X                   (2 frames per shot -> stills/ + stills_sheet.jpg)
    python scripts/pipeline.py render   projects/X [--quality preview|standard|high] [--start N --end M]
    python scripts/pipeline.py post     projects/X                   (captions, overlays, sound mix)
    python scripts/pipeline.py finish   projects/X                   (final.mp4, verified with ffprobe)
    python scripts/pipeline.py qa       projects/X [--refs a.mp4 ...] (reference match + QA report)
    python scripts/pipeline.py all      projects/X                   (validate .. qa, stops at the first failure)
Blender: set BLENDER=path\\to\\blender.exe (Windows) - otherwise a "bpy" Python (VCV_BPY_PYTHON) is used.
FAST MODE (v1 templates: templates/fast36 etc.) is unchanged and still works with its own build scripts.
"""
import os, sys, json, subprocess, time, shutil, glob

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
PY = sys.executable
STEPS = ['validate', 'voice', 'build', 'stills', 'render', 'post', 'finish', 'qa']


def blender_cmd(script, *args):
    b = os.environ.get('BLENDER') or shutil.which('blender')
    if b:
        return [b, '-b', '--factory-startup', '--python-exit-code', '1', '-P', script, '--', *args]
    bpy_py = os.environ.get('VCV_BPY_PYTHON') or os.path.expanduser('~/bvenv/bin/python')
    if not os.path.exists(bpy_py):
        raise SystemExit('Blender not found: install Blender 4.2+ and set BLENDER=C:\\Program Files\\Blender Foundation\\Blender 4.2\\blender.exe')
    return [bpy_py, os.path.join(HERE, 'runb.py'), script, *args]


def status(P, step=None, **kw):
    p = os.path.join(P, 'status.json'); st = json.load(open(p)) if os.path.exists(p) else {}
    if step:
        st[step] = dict(st.get(step, {}), **kw, time=time.strftime('%Y-%m-%d %H:%M:%S')); json.dump(st, open(p, 'w'), indent=1)
    return st


def run(P, step, cmd, log_name=None, cwd=None):
    os.makedirs(os.path.join(P, 'logs'), exist_ok=True)
    log = os.path.join(P, 'logs', (log_name or step) + '.log')
    status(P, step, state='running', cmd=' '.join(cmd))
    with open(log, 'w', encoding='utf-8') as f:
        r = subprocess.run(cmd, stdout=f, stderr=subprocess.STDOUT, cwd=cwd or ROOT, env=dict(os.environ, PYTHONUTF8='1'))
    tail = open(log, encoding='utf-8', errors='replace').read()[-1500:]
    if r.returncode != 0:
        status(P, step, state='failed', log=log); print(tail); raise SystemExit(f'STEP {step} FAILED (see {log})')
    return tail


def need(P, step, *files):
    miss = [f for f in files if not os.path.exists(os.path.join(P, f))]
    if miss:
        status(P, step, state='failed', missing=miss); raise SystemExit(f'STEP {step} FAILED: missing {miss}')
    status(P, step, state='done', outputs=list(files)); print(f'STEP {step} done: {", ".join(files)}')


def opt(a, k, d=None):
    return a[a.index(k) + 1] if k in a else d


def main():
    a = sys.argv[1:]; cmd = a[0]; P = os.path.abspath(a[1]); SB = os.path.join(P, 'storyboard.json')
    st = os.path.join(HERE, 'studio')
    if cmd == 'new':
        run(P, 'new', [PY, os.path.join(st, 'script_engine.py'), 'new', P, a[2], a[3] if len(a) > 3 else 'A', a[4] if len(a) > 4 else '60'])
        fd = os.path.join(P, 'fonts'); os.makedirs(fd, exist_ok=True)
        shutil.copy(os.path.join(ROOT, 'templates', 'test1', 'fonts', 'Mukta-ExtraBold.ttf'), fd); need(P, 'new', 'storyboard.json'); return
    steps = STEPS if cmd == 'all' else [cmd]
    for step in steps:
        if step == 'validate':
            run(P, step, [PY, os.path.join(st, 'storyboard.py'), 'validate', SB])
            run(P, step, [PY, os.path.join(st, 'script_engine.py'), 'check', SB], 'script_check'); need(P, step, 'storyboard.json')
        elif step == 'voice':
            run(P, step, [PY, os.path.join(st, 'storyboard.py'), 'script', SB])
            vo = json.load(open(SB, encoding='utf-8'))['project'].get('voiceover')
            if vo:      # recorded / ElevenLabs voice: align the script lines to its pauses instead of synthesising
                vo = vo if isinstance(vo, dict) else {'file': vo}
                run(P, step, [PY, os.path.join(HERE, 'import_voiceover.py'), P, os.path.join(P, vo['file']),
                              '--db', str(vo.get('db', -38)), '--min', str(vo.get('min', 0.18)), '--lead', str(vo.get('lead', 0.3))], 'import_voiceover')
            else:
                run(P, step, [PY, os.path.join(HERE, 'voice2.py'), P], 'voice2', cwd=HERE)
            run(P, step, [PY, os.path.join(HERE, 'lipsync_visemes.py'), P], 'lipsync_visemes')   # mouth shapes (Rhubarb)
            run(P, step, [PY, os.path.join(st, 'storyboard.py'), 'timeline', SB], 'timeline')
            need(P, step, 'script.json', 'narration.wav', 'timing.json', 'lipsync.json', 'timeline.json')
        elif step == 'build':
            args = [SB] + (['--quality', opt(a, '--quality')] if opt(a, '--quality') else []) + (['--engine', opt(a, '--engine')] if opt(a, '--engine') else [])
            run(P, step, blender_cmd(os.path.join(st, 'executor.py'), *args)); need(P, step, 'scene.blend', 'shotlist.json', 'anchors.json', 'continuity_report.json')
        elif step == 'stills':
            run(P, step, blender_cmd(os.path.join(st, 'executor.py'), SB, '--stills', *(['--quality', opt(a, '--quality')] if opt(a, '--quality') else [])))
            from PIL import Image
            fs = sorted(glob.glob(os.path.join(P, 'stills', '*.png')))
            if not fs: need(P, step, 'stills/none')
            ims = [Image.open(f).convert('RGB').resize((270, 480)) for f in fs]; cols = 8
            sh = Image.new('RGB', (270 * cols, 480 * ((len(ims) + cols - 1) // cols)), (20, 20, 24))
            for i, im in enumerate(ims): sh.paste(im, ((i % cols) * 270, (i // cols) * 480))
            sh.save(os.path.join(P, 'stills_sheet.jpg'), quality=88); need(P, step, 'stills_sheet.jpg')
        elif step == 'render':
            args = [os.path.join(P, 'scene.blend')]
            for k in ('--quality', '--engine', '--start', '--end', '--every'):
                if opt(a, k): args += [k, opt(a, k)]
            run(P, step, blender_cmd(os.path.join(st, 'render_frames.py'), *args))
            TL = json.load(open(os.path.join(P, 'timeline.json'))); n = int(round(TL['duration'] * TL['fps'])) + 1
            have = len(glob.glob(os.path.join(P, 'frames', '[0-9][0-9][0-9][0-9].png')))
            if have < n and not opt(a, '--end'): status(P, step, state='partial', frames=have, needed=n); raise SystemExit(f'render incomplete {have}/{n} - run again to resume')
            need(P, step, 'frames/0001.png')
        elif step == 'post':
            run(P, step, [PY, os.path.join(st, 'storyboard.py'), 'post', SB], 'post_json')
            run(P, step, [PY, os.path.join(HERE, 'make_post.py'), P], 'make_post')
            need(P, step, 'post.json', 'audio_mix.wav', 'finish_cmd.json', 'captions/captions.json')
        elif step == 'finish':
            c = json.load(open(os.path.join(P, 'finish_cmd.json'), encoding='utf-8')); c[0] = os.environ.get('FFMPEG', 'ffmpeg')
            run(P, step, c, cwd=P)
            pr = json.loads(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'stream=codec_name,width,height,r_frame_rate:format=duration',
                                            '-of', 'json', os.path.join(P, 'final.mp4')], capture_output=True, text=True).stdout or '{}')
            v = [s for s in pr.get('streams', []) if s.get('width')]; au = [s for s in pr.get('streams', []) if not s.get('width')]
            ok = v and v[0]['width'] == 1080 and v[0]['height'] == 1920 and au and au[0]['codec_name'] == 'aac'
            status(P, step, probe=pr)
            if not ok: status(P, step, state='failed'); raise SystemExit(f'final.mp4 failed the spec check: {pr}')
            need(P, step, 'final.mp4')
        elif step == 'qa':
            refs = a[a.index('--refs') + 1:] if '--refs' in a else []
            run(P, step, [PY, '-I', os.path.join(st, 'reference_match.py'), os.path.join(P, 'qa'), os.path.join(P, 'final.mp4')] + (['--refs'] + refs if refs else []))
            need(P, step, 'qa/REFERENCE_MATCH.md', 'qa/pairs.jpg')
    print('PIPELINE', cmd, 'OK')


if __name__ == '__main__':
    main()
