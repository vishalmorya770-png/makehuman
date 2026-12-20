"""Viseme lip-sync: runs Rhubarb Lip Sync on the project's narration.wav and adds a per-line list of mouth shapes
(A-H, X; see studio/visemes.py) to lipsync.json. Actor.lipsync then keys real mouth shapes (closed M/B/P, round
O/U, F/V ...) instead of only opening the jaw with loudness. The phonetic recognizer is language independent,
so it works for Hindi / Hinglish voiceovers.
usage: python scripts/lipsync_visemes.py <project_dir>
Never fails the pipeline: without Rhubarb the old loudness lip-sync stays."""
import json, os, subprocess, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import get_rhubarb


def main(P):
    wav = os.path.join(P, 'narration.wav'); lsf = os.path.join(P, 'lipsync.json')
    if not (os.path.exists(wav) and os.path.exists(lsf)):
        print('lipsync_visemes: narration.wav / lipsync.json missing, skipped'); return
    try:
        exe = get_rhubarb.ensure()
    except Exception as e:
        exe = None; print('lipsync_visemes: could not get Rhubarb:', e)
    if not exe:
        print('lipsync_visemes: Rhubarb not available, keeping loudness lip-sync'); return
    out = os.path.join(tempfile.mkdtemp(), 'cues.json')
    r = subprocess.run([exe, '-r', 'phonetic', '--extendedShapes', 'GHX', '-f', 'json', '-o', out, wav],
                       capture_output=True, text=True)
    if r.returncode or not os.path.exists(out):
        print('lipsync_visemes: Rhubarb failed, keeping loudness lip-sync\n', r.stderr[-800:]); return
    cues = json.load(open(out))['mouthCues']
    S = json.load(open(os.path.join(P, 'script.json'), encoding='utf-8')); FPS = S.get('fps', 30)
    T = json.load(open(os.path.join(P, 'timing.json'), encoding='utf-8'))['lines']
    LS = json.load(open(lsf))
    for i, L in enumerate(T):
        k = str(i)
        if k not in LS: continue
        v = [[int(round(c['start'] * FPS)) + 1, c['value']] for c in cues if L['start'] - 0.05 <= c['start'] < L['end']]
        LS[k]['visemes'] = v
        LS[k]['end_frame'] = int(round(L['end'] * FPS)) + 1
    json.dump(LS, open(lsf, 'w'))
    json.dump(cues, open(os.path.join(P, 'visemes.json'), 'w'))
    print(f'lipsync_visemes: {len(cues)} mouth cues over {len(T)} lines')


if __name__ == '__main__':
    main(sys.argv[1])
