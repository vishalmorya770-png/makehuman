"""Run every automated test and write tests/results/TEST_RESULTS.json + TEST_RESULTS.md.
    python tests/run_all.py [--no-blender] [--project projects/pilot_water_v2]
Tests that need something this machine does not have are reported as SKIP with the reason - never as PASS."""
import os, sys, json, subprocess, time, re, traceback, shutil
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(ROOT, 'scripts')); sys.path.insert(0, os.path.join(ROOT, 'scripts', 'studio'))
OUT = os.path.join(HERE, 'results'); os.makedirs(OUT, exist_ok=True)
A = sys.argv[1:]; PROJ = os.path.join(ROOT, A[A.index('--project') + 1]) if '--project' in A else os.path.join(ROOT, 'projects', 'pilot_water_v2')
R = []


def rec(code, name, result, info):
    R.append({'id': code, 'name': name, 'result': result, 'info': info}); print(code, result, name, '' if result == 'PASS' else info, flush=True)


def test(code, name):
    def deco(fn):
        try:
            r = fn()
            if isinstance(r, tuple) and r and r[0] == 'SKIP': rec(code, name, 'SKIP', r[1])
            else: rec(code, name, 'PASS', r or {})
        except AssertionError as e: rec(code, name, 'FAIL', str(e))
        except Exception: rec(code, name, 'ERROR', traceback.format_exc()[-800:])
        return fn
    return deco


def ffprobe(p):
    return json.loads(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'stream=codec_name,codec_type,width,height,r_frame_rate:format=duration',
                                      '-of', 'json', p], capture_output=True, text=True).stdout)


def loud(p):
    r = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', p, '-af', 'ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True).stderr
    tail = r[r.rfind('Summary:'):]
    I = float(re.search(r'I:\s+(-?[\d.]+)', tail).group(1)); pk = float(re.search(r'Peak:\s+(-?[\d.]+)', tail).group(1))
    return I, pk


import storyboard as SBM, script_engine as SE


@test('S1', 'storyboard schema + semantic validation (valid pilot passes, broken storyboard fails with named errors)')
def _():
    sb = SBM.load(os.path.join(PROJ, 'storyboard.json')); e, w = SBM.validate(sb)
    assert not e, e
    bad = json.loads(json.dumps(sb)); bad['scenes'][0]['camera']['shot'] = 'dutch_spin'; bad['scenes'][1]['actions'] = [{'actor': 'ghost', 'do': 'fly'}]
    bad['scenes'][0]['narration'] = 'सिर्फ़ 5 मिनट'
    e2, _ = SBM.validate(bad)
    assert any('dutch_spin' in x for x in e2) and any('ghost' in x for x in e2) and any('digits' in x for x in e2), e2
    return {'warnings': len(w), 'errors_on_broken': len(e2)}


@test('S2', 'script engine: 10-part skeleton, numbers to Hindi words, checks')
def _():
    assert SE.num(5) == 'पाँच' and SE.num(27) == 'सत्ताईस' and SE.num(1200) == 'एक हज़ार दो सौ', (SE.num(1200))
    assert SE.speakable('12 मिनट') == 'बारह मिनट'
    tmp = os.path.join(OUT, 'skeleton'); shutil.rmtree(tmp, ignore_errors=True); SE.new(tmp, 'test topic', 'B', 60)
    sb = json.load(open(os.path.join(tmp, 'storyboard.json'), encoding='utf-8'))
    beats = [s['beat'] for s in sb['scenes']]
    assert all(b in beats for b, *_ in SE.BEATS), beats
    return {'scenes': len(sb['scenes']), 'mode': sb['project']['mode']}


@test('I1', 'Hindi narration: Kokoro voice bank produces speech (48 kHz, not silent) - voices.json presets')
def _():
    kd = os.environ.get('KOKORO_DIR', os.path.expanduser('~/kokoro'))
    if not os.path.exists(os.path.join(kd, 'kokoro-v1.0.onnx')): return ('SKIP', f'Kokoro model not found in {kd} (install_windows.bat downloads it)')
    import numpy as np, voicebank
    x = voicebank.say('नमस्ते, ये एक टेस्ट है।', 'arjun')
    rms = float(np.sqrt((x ** 2).mean())); assert len(x) > 48000 * 0.8 and rms > 0.01, (len(x), rms)
    return {'seconds': round(len(x) / 48000, 2), 'rms': round(rms, 3), 'presets': [k for k in voicebank.VOICES if not k.startswith('_')]}


@test('J1', 'voice cloning (authorised Vishal voice): files present; model run needs weights')
def _():
    c = os.path.join(ROOT, 'scripts', 'clone'); files = sorted(os.listdir(c)) if os.path.isdir(c) else []
    assert 'app.py' in files and any(f.endswith('.bat') for f in files), files
    hub = os.path.expanduser('~/.cache/torch/hub')
    if not os.path.isdir(hub) or not any('knn' in d.lower() for d in os.listdir(hub)):
        return ('SKIP', 'clone scripts present (' + ', '.join(files[:6]) + '...); kNN-VC/Chatterbox weights are not installed on this test machine - '
                'run scripts/clone/0_setup_clone.bat on the PC, then 2_dubbing.bat')
    return {'files': files}


@test('K1', 'subtitles: every caption chunk starts inside its spoken line, in order, 1-4 words, and PNGs exist')
def _():
    T = json.load(open(os.path.join(PROJ, 'timing.json'), encoding='utf-8')); prev = -1; n = 0
    for L in T['lines']:
        for c in L['caps']:
            assert L['start'] - 0.01 <= c['start'] <= L['end'], (c, L['start'], L['end'])
            assert c['start'] > prev, 'captions out of order'; prev = c['start']; n += 1
            assert len(c['text'].replace('*', '').split()) <= 4, c['text']
    cj = os.path.join(PROJ, 'captions', 'captions.json')
    if os.path.exists(cj):
        caps = json.load(open(cj, encoding='utf-8')); assert all(os.path.exists(os.path.join(PROJ, c['file'])) for c in caps)
    return {'chunks': n}


@test('L1', 'sound design: mix at -14 LUFS +-1, true peak <= -1 dBFS, voice/music/SFX present')
def _():
    p = os.path.join(PROJ, 'audio_mix.wav')
    if not os.path.exists(p): return ('SKIP', 'run the post step first')
    I, pk = loud(p); assert -15 <= I <= -13, I; assert pk <= -1.0, pk
    post = json.load(open(os.path.join(PROJ, 'post.json'), encoding='utf-8'))
    return {'lufs': I, 'peak_dbfs': pk, 'sfx_events': len(post.get('sfx', [])), 'cuts': len(post.get('cuts', []))}


@test('M2', 'vertical MP4: final.mp4 is 1080x1920, 30 fps, H.264 + AAC, duration matches the narration')
def _():
    p = os.path.join(PROJ, 'final.mp4')
    if not os.path.exists(p): return ('SKIP', 'final.mp4 not rendered yet')
    j = ffprobe(p); v = [s for s in j['streams'] if s['codec_type'] == 'video'][0]; au = [s for s in j['streams'] if s['codec_type'] == 'audio']
    T = json.load(open(os.path.join(PROJ, 'timing.json'), encoding='utf-8'))
    assert (v['width'], v['height']) == (1080, 1920) and v['codec_name'] == 'h264' and au and au[0]['codec_name'] == 'aac', j
    assert eval(v['r_frame_rate']) == 30, v['r_frame_rate']
    d = float(j['format']['duration']); assert abs(d - T['duration']) < 0.5, (d, T['duration'])
    return {'duration': d, 'video': v, 'audio': au[0]['codec_name']}


@test('N1', 'complete workflow: status.json shows every pipeline step done with its files on disk')
def _():
    st = os.path.join(PROJ, 'status.json')
    if not os.path.exists(st): return ('SKIP', f'run: python scripts/pipeline.py all {os.path.relpath(PROJ, ROOT)}')
    st = json.load(open(st)); miss = [s for s in ('validate', 'voice', 'build', 'stills', 'render', 'post', 'finish', 'qa') if st.get(s, {}).get('state') != 'done']
    assert not miss, f'steps not done: {miss}'
    for s, v in st.items():
        for f in v.get('outputs', []): assert os.path.exists(os.path.join(PROJ, f)), f
    return {k: v.get('time') for k, v in st.items()}


@test('P1', 'FAST MODE (v1) still intact: templates and build scripts present and unchanged scripts import')
def _():
    for t in ('fast36', 'sample10', 'test1', 'why34'): assert os.path.isdir(os.path.join(ROOT, 'templates', t)), t
    for f in ('kit.py', 'aman_real.py', 'make_post.py', 'sound2.py', 'voice2.py', 'render.py', 'kit_outdoor.py'):
        compile(open(os.path.join(ROOT, 'scripts', f), encoding='utf-8').read(), f, 'exec')
    assert os.path.exists(os.path.join(ROOT, 'assets', 'aman_real.blend'))
    return {'templates': 4}


if '--no-blender' not in A:
    from pipeline import blender_cmd
    bj = os.path.join(OUT, 'blender_results.json')
    t = time.time(); r = subprocess.run(blender_cmd(os.path.join(HERE, 'test_blender_suite.py'), bj), capture_output=True, text=True)
    open(os.path.join(OUT, 'blender_suite.log'), 'w').write(r.stdout[-20000:] + r.stderr[-5000:])
    if os.path.exists(bj):
        for x in json.load(open(bj)): rec(x['id'], x['name'], x['result'], x['info'])
    else:
        rec('BL', 'Blender suite', 'ERROR', (r.stderr or r.stdout)[-800:])
R.sort(key=lambda x: x['id'])
json.dump(R, open(os.path.join(OUT, 'TEST_RESULTS.json'), 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
cnt = {k: sum(r['result'] == k for r in R) for k in ('PASS', 'FAIL', 'ERROR', 'SKIP')}
md = [f'# Automated test results ({time.strftime("%Y-%m-%d %H:%M")})', '', f'{cnt}', '', '| id | test | result | details |', '|---|---|---|---|']
for r in R:
    info = r['info'] if isinstance(r['info'], str) else json.dumps(r['info'], ensure_ascii=False)
    md.append(f"| {r['id']} | {r['name']} | **{r['result']}** | {info[:300].replace('|', '/').replace(chr(10), ' ')} |")
open(os.path.join(OUT, 'TEST_RESULTS.md'), 'w', encoding='utf-8').write('\n'.join(md) + '\n')
print('TOTAL', cnt)
sys.exit(1 if cnt['FAIL'] or cnt['ERROR'] else 0)
