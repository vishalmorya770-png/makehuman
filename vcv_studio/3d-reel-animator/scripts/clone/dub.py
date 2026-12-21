"""Dub any Hindi script in a cloned voice.

A) Plain text (the TTS way):
   python dub.py script.txt --voice vishal [--style josh] [--out OUTDIR]
   script.txt: one line per spoken line. Empty line = a longer pause. '#' lines are ignored.
   A line may start with a style tag: [shant] [normal] [josh] [drama]
   -> OUTDIR/dub.wav (clean voice, 48 kHz), dub_studio.wav (presenter EQ + compression, ready for a reel),
      lines/001.wav ..., dub_report.json

B) A reel project (same outputs as scripts/voice2.py, so the scene build and make_post work unchanged):
   python dub.py PROJECT_DIR --voice vishal
   reads PROJECT_DIR/script.json (lines with text, caps, gap, optional style) ->
   narration.wav (48 kHz), timing.json, lipsync.json, clone_report.json

--voice NAME uses voice_bank/clone/NAME/ref.wav (make it with prep_ref.py). --ref FILE uses any 10 s clip.
--seed N gives the same take again; change it to get a different reading."""
import os, sys, json, argparse, subprocess, tempfile, time, re
import numpy as np, soundfile as sf
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from engine import Engine, STYLES, SR
from timing_utils import tighten, chunk_starts, mouth

OUT_SR = 48000
FFMPEG = os.environ.get('FFMPEG', 'ffmpeg')
PRESENTER = ('highpass=f=85,equalizer=f=260:t=q:w=1.2:g=-2.5,equalizer=f=3400:t=q:w=1.0:g=4,'
             'highshelf=f=7000:g=4,acompressor=threshold=-24dB:ratio=4:attack=3:release=90:makeup=5,'
             'deesser=i=0.4,loudnorm=I=-16:TP=-1.5:LRA=7')


def up48(y):
    import librosa
    return librosa.resample(y, orig_sr=SR, target_sr=OUT_SR).astype(np.float32)


def studio(src, dst):
    subprocess.run([FFMPEG, '-y', '-v', 'error', '-i', src, '-af', PRESENTER, '-ar', str(OUT_SR), '-ac', '1', dst], check=True)


def parse_txt(path, default_style):
    lines = []; pend_gap = 0.0
    for raw in open(path, encoding='utf-8-sig').read().splitlines():
        s = raw.strip()
        if s.startswith('#'): continue
        if not s:
            if lines: lines[-1]['gap'] = 0.6
            continue
        st = default_style
        m = re.match(r'^\[(\w+)\]\s*(.*)$', s)
        if m and m.group(1) in STYLES: st, s = m.group(1), m.group(2)
        lines.append(dict(text=s, style=st, gap=0.25))
    return lines


def warn_digits(lines):
    for i, L in enumerate(lines):
        if re.search(r'\d', L['text']):
            print(f'  dhyan: line {i + 1} mein ank (digits) hain. Unhe shabdon mein likho, jaise "तीन सौ".')


def dub(src, voice='vishal', ref=None, style='normal', seed=7, out=None, engine='auto', no_tighten=False, E=None):
    """returns (output folder, report dict). Pass E (an Engine) to reuse a loaded model."""
    A = argparse.Namespace(src=src, voice=voice, ref=ref, style=style, seed=seed, out=out, engine=engine, no_tighten=no_tighten)
    ref = A.ref or os.path.join(HERE, '..', '..', 'voice_bank', 'clone', A.voice, 'ref.wav')
    if not os.path.exists(ref): raise SystemExit(f'Reference nahi mila: {ref}\nPehle 1_awaaz_taiyar.bat (prep_ref.py) chalao.')
    project = os.path.isdir(A.src)
    if project:
        S = json.load(open(os.path.join(A.src, 'script.json'), encoding='utf-8'))
        lines = [dict(text=L['text'], caps=L.get('caps', [L['text']]), style=L.get('style', S.get('style', A.style)),
                      gap=L.get('gap', S.get('gap', 0.2)), vol=L.get('vol', 1.0)) for L in S['lines']]
        out = A.src; lead, tail, fps = S.get('lead', 0.3), S.get('tail', 0.6), S.get('fps', 24)
        do_tight = S.get('tighten', True) and not A.no_tighten
    else:
        lines = parse_txt(A.src, A.style)
        out = A.out or os.path.join(os.path.dirname(os.path.abspath(A.src)), 'dub_' + time.strftime('%Y%m%d_%H%M'))
        lead, tail, fps = 0.2, 0.5, 24; do_tight = not A.no_tighten
        os.makedirs(os.path.join(out, 'lines'), exist_ok=True)
    if not lines: raise SystemExit('Script khaali hai.')
    warn_digits(lines)
    E = E or Engine(A.engine)
    t0 = time.time(); buf = [np.zeros(int(lead * OUT_SR), np.float32)]; t = lead
    T = {'lines': []}; LS = {}; rep = {'engine': E.kind, 'reference': os.path.abspath(ref), 'seed': A.seed, 'lines': []}
    for i, L in enumerate(lines):
        y, infos = E.line(L['text'], ref, L['style'], A.seed + 1000 * i)
        if do_tight: y = tighten(y, SR)
        a = up48(y) * L.get('vol', 1.0)
        d = len(a) / OUT_SR
        caps = L.get('caps', [L['text']])
        T['lines'].append({'voice': 'clone:' + A.voice, 'text': L['text'], 'start': round(t, 3), 'end': round(t + d, 3),
                           'caps': [{'text': c, 'start': round(t + b, 3)} for c, b in zip(caps, chunk_starts(a, caps, OUT_SR))]})
        LS[i] = {'start_frame': int(round(t * fps)) + 1, 'open': mouth(a, OUT_SR, fps)}
        sims = [x['similarity'] for x in infos if x['similarity'] is not None]
        rep['lines'].append({'n': i + 1, 'style': L['style'], 'seconds': round(d, 2),
                             'similarity': round(min(sims), 3) if sims else None, 'chunks': infos})
        if not project: sf.write(os.path.join(out, 'lines', f'{i + 1:03d}.wav'), a, OUT_SR)
        print(f"{i + 1:3d}/{len(lines)} {d:5.1f}s  sim {rep['lines'][-1]['similarity']}  {L['text'][:50]}", flush=True)
        buf += [a, np.zeros(int(L['gap'] * OUT_SR), np.float32)]; t += d + L['gap']
    buf.append(np.zeros(int(tail * OUT_SR), np.float32))
    x = np.concatenate(buf); x = x / max(1e-6, np.abs(x).max()) * 0.89
    T['duration'] = round(len(x) / OUT_SR, 3)
    sims = [l['similarity'] for l in rep['lines'] if l['similarity'] is not None]
    rep.update(duration_s=T['duration'], minutes_taken=round((time.time() - t0) / 60, 1),
               similarity_min=min(sims) if sims else None, similarity_mean=round(float(np.mean(sims)), 3) if sims else None)
    if project:
        sf.write(os.path.join(out, 'narration.wav'), x, OUT_SR)
        json.dump(T, open(os.path.join(out, 'timing.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        json.dump(LS, open(os.path.join(out, 'lipsync.json'), 'w'))
        json.dump(rep, open(os.path.join(out, 'clone_report.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    else:
        sf.write(os.path.join(out, 'dub.wav'), x, OUT_SR); studio(os.path.join(out, 'dub.wav'), os.path.join(out, 'dub_studio.wav'))
        json.dump(T, open(os.path.join(out, 'timing.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        json.dump(rep, open(os.path.join(out, 'dub_report.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    low = [l['n'] for l in rep['lines'] if l['similarity'] is not None and l['similarity'] < 0.75]
    print(f"\nHo gaya: {T['duration']:.1f} s awaaz, {rep['minutes_taken']} min laga. Folder: {os.path.abspath(out)}")
    if sims: print(f"Awaaz kitni milti hai (0-1): average {rep['similarity_mean']}, sabse kam {rep['similarity_min']}")
    if low: print(f"In lines ki awaaz kam mili: {low}. --seed badal kar dobara chalao.")
    return out, rep


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('src', help='script.txt or a project folder with script.json')
    ap.add_argument('--voice', default='vishal'); ap.add_argument('--ref')
    ap.add_argument('--style', default='normal', choices=list(STYLES))
    ap.add_argument('--seed', type=int, default=7)
    ap.add_argument('--out'); ap.add_argument('--engine', default='auto', choices=['auto', 'chatterbox', 'kokoro'])
    ap.add_argument('--no-tighten', action='store_true')
    A = ap.parse_args()
    dub(A.src, A.voice, A.ref, A.style, A.seed, A.out, A.engine, A.no_tighten)


if __name__ == '__main__':
    main()
