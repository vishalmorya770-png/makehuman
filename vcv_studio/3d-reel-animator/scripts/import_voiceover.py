"""Use an EXTERNAL voice-over (ElevenLabs, your own recording, the clone app) instead of the Kokoro voice bank.
    python scripts/import_voiceover.py <project> <voice.mp3|wav> [--lead 0.3]
Reads <project>/script.json (lines: text + caps, written by storyboard.py script), writes narration.wav (48 kHz mono,
leading silence trimmed to --lead seconds), timing.json, lipsync.json and alignment.json.

Alignment without speech recognition: the script is split into its lines; every line boundary must sit in a real
pause of the recording. A dynamic-programming search picks, out of all detected pauses, the set whose positions best
match the syllable-proportional expectation (Roman Hinglish or Devanagari). Caption chunks inside a line are then
snapped to the quieter moments (voice2.chunk_starts). alignment.json lists every boundary with its error so a human can
check it; listen to the result (captions burnt in) before rendering."""
import os, sys, json, re, subprocess, tempfile
import numpy as np, soundfile as sf
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
SR = 48000


def syl(text):
    t = text.replace('*', '').lower()
    dev = len(re.findall(r'[\u0905-\u0914\u0915-\u0939\u0958-\u095F]', t))
    lat = len(re.findall(r'[aeiouy]+', re.sub(r'[^a-z ]', ' ', t)))
    digits = sum(2 for _ in re.findall(r'\d', t))
    return max(1, dev + lat + digits)


def syl_cap(text):
    return syl(text)


def chunk_starts(a, caps):
    """start time of each caption chunk inside one spoken line: syllable-proportional guess, then snapped to the
    nearest real pause in the audio (wide window after punctuation, narrow between words)."""
    d = len(a) / SR; w = [syl_cap(c) for c in caps]; tot = sum(w); hop = SR // 100
    e = np.array([np.sqrt(np.mean(a[i:i + hop] ** 2)) for i in range(0, len(a), hop)]); thr = np.median(e) * 0.25
    out = [0.0]; acc = 0.0
    for k in range(1, len(caps)):
        acc += d * w[k - 1] / tot; win = 0.4 if re.search(r'[,।?!….]\s*$', caps[k - 1].replace('*', '')) else 0.15
        i0, i1 = int(max(out[-1] + 0.1, acc - win) * 100), int(min(d - 0.05, acc + win) * 100)
        if i1 > i0:
            seg = e[i0:i1]; j = int(np.argmin(seg))
            low = np.where(seg < max(thr, seg[j] * 1.5))[0]
            if len(low):   # centre of the quiet run nearest the guess, start a hair before the next word
                g = int(acc * 100) - i0; j = low[np.argmin(np.abs(low - g))]
                run_end = j
                while run_end + 1 < len(seg) and seg[run_end + 1] < max(thr, seg[j] * 1.5): run_end += 1
                acc = (i0 + run_end) / 100 - 0.02
        out.append(round(max(out[-1] + 0.1, acc), 3))
    return out


def pauses(path, db=-38, dur=0.18):
    """(start, end) of every silence; an end with no start before it (file opens silent) starts at 0"""
    r = subprocess.run(['ffmpeg', '-hide_banner', '-i', path, '-af', f'silencedetect=n={db}dB:d={dur}', '-f', 'null', '-'],
                       capture_output=True, text=True).stderr
    out = []; cur = None
    for kind, v in re.findall(r'silence_(start|end): ([\d.]+)', r):
        if kind == 'start': cur = float(v)
        else: out.append((cur if cur is not None else 0.0, float(v))); cur = None
    if cur is not None: out.append((cur, 1e9))                         # file ends silent
    return out


def align(lines, P, t0, t1):
    """segment DP: put each line between two pauses so that every line's speaking time (internal pauses removed)
    is as close as possible, in log ratio, to its syllable count at the recording's mean rate.
    Local per-line cost avoids the drift of a global cumulative estimate (one short line no longer shifts the rest)."""
    w = np.array([max(1, syl(l['text'])) for l in lines], float)
    inner = [p for p in P if t0 + 0.2 < (p[0] + p[1]) / 2 < t1 - 0.2]
    n, m = len(lines), len(inner)
    if m < n - 1: raise SystemExit(f'only {m} pauses for {n - 1} line boundaries - split the script into fewer lines or lower the threshold')
    S = [t0] + [b for _, b in inner]; E = [a for a, _ in inner] + [t1]            # candidate line starts / ends
    pause_len = np.array([b - a for a, b in inner])
    speech_total = (t1 - t0) - pause_len.sum(); rate = speech_total / w.sum()       # seconds per syllable
    def speak(js, je):                                                              # speaking time from start js to end je
        return (E[je] - S[js]) - pause_len[js:je].sum()
    INF = 1e18; D = np.full((n + 1, m + 2), INF); B = np.zeros((n + 1, m + 2), int); D[0, 0] = 0
    # D[i, k]: first i lines placed, line i ended at end-candidate k-1 (so next line starts at start-candidate k)
    for i in range(1, n + 1):
        for k in range(i, m + 2):
            if i == n and k != m + 1: continue
            je = k - 1
            for js in range(i - 1, k):
                if D[i - 1, js] >= INF: continue
                d = speak(js, je)
                if d <= 0.15: continue
                c = D[i - 1, js] + np.log(d / (w[i - 1] * rate)) ** 2 - 0.08 * (min(pause_len[je], 0.6) if je < m else 0)
                if c < D[i, k]: D[i, k] = c; B[i, k] = js
    k = m + 1; ends = []
    for i in range(n, 0, -1):
        ends.append(k - 1); k = B[i, k]
    ends = ends[::-1]                                                               # end-candidate index of each line
    bounds = [inner[e] for e in ends[:-1]]
    exp = []; acc = t0
    for i in range(n - 1): acc += w[i] * rate; exp.append(acc)
    return bounds, exp


def main():
    a = sys.argv[1:]; P = os.path.abspath(a[0]); src = os.path.abspath(a[1])
    lead = float(a[a.index('--lead') + 1]) if '--lead' in a else 0.3
    S = json.load(open(os.path.join(P, 'script.json'), encoding='utf-8')); FPS = S.get('fps', 30); lines = S['lines']
    with tempfile.TemporaryDirectory() as d:
        w = os.path.join(d, 'v.wav')
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', src, '-ac', '1', '-ar', str(SR), w], check=True)
        x, _ = sf.read(w, dtype='float32')
    db = float(a[a.index('--db') + 1]) if '--db' in a else -38; md = float(a[a.index('--min') + 1]) if '--min' in a else 0.18
    Pz = pauses(src, db, md)
    first = Pz[0][1] if Pz and Pz[0][0] < 0.05 else 0.0           # end of leading silence
    cut = first - lead                                               # >0: trim silence, <0: pad silence
    x = x[int(cut * SR):] if cut >= 0 else np.concatenate([np.zeros(int(-cut * SR), x.dtype), x])
    Pz = [(max(0, s - cut), min(e - cut, len(x) / SR)) for s, e in Pz if e - cut > 0]
    if Pz and Pz[0][0] <= 0.05: Pz = Pz[1:]                         # the lead itself is not a line boundary
    t0 = lead; tail_sil = Pz[-1][0] if Pz and Pz[-1][1] >= len(x) / SR - 0.05 else len(x) / SR
    t1 = tail_sil
    bounds, exp = align(lines, Pz, t0, t1)
    fix = os.path.join(P, 'alignment_fix.json')                      # optional manual override {"<line no>": start_s}
    if os.path.exists(fix):
        for k_, v in json.load(open(fix)).items():
            i_ = int(k_) - 2; near = min(Pz, key=lambda p: abs(p[1] - (v - cut)))
            bounds[i_] = near; print('manual boundary: line', k_, 'starts', round(near[1], 2))
    starts = [t0] + [b for _, b in bounds]; ends = [a_ for a_, _ in bounds] + [t1]
    T = {'lines': [], 'source': os.path.basename(src), 'trimmed_lead_s': round(cut, 3), 'note': 'negative = silence padded'}; LS = {}; rep = []
    for i, L in enumerate(lines):
        s0, s1 = starts[i], ends[i]; seg = x[int(s0 * SR):int(s1 * SR)]
        cs = chunk_starts(seg, L['caps']) if len(L['caps']) > 1 else [0.0]
        T['lines'].append({'voice': 'external', 'text': L['text'], 'start': round(s0, 3), 'end': round(s1, 3),
                           'caps': [{'text': c, 'start': round(s0 + b, 3)} for c, b in zip(L['caps'], cs)]})
        hop = SR // FPS; env = np.array([np.sqrt(np.mean(seg[k:k + hop] ** 2)) for k in range(0, max(1, len(seg) - hop), hop)] or [0])
        env = np.clip(env / (np.percentile(env, 95) + 1e-6), 0, 1)
        LS[i] = {'start_frame': int(round(s0 * FPS)) + 1, 'open': [round(float(v), 2) for v in env]}
        if i: rep.append({'boundary': i, 'expected_s': round(exp[i - 1], 2), 'pause_s': [round(bounds[i - 1][0], 2), round(bounds[i - 1][1], 2)],
                          'drift_from_uniform_pace_s': round((bounds[i - 1][0] + bounds[i - 1][1]) / 2 - exp[i - 1], 2), 'next_line': L['text'][:40]})
    sf.write(os.path.join(P, 'narration.wav'), x, SR); T['duration'] = round(len(x) / SR, 3)
    json.dump(T, open(os.path.join(P, 'timing.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    json.dump(LS, open(os.path.join(P, 'lipsync.json'), 'w'))
    json.dump({'boundaries': rep, 'pauses_detected': len(Pz), 'lines': len(lines)}, open(os.path.join(P, 'alignment.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    for L in T['lines']: print(f"{L['start']:6.2f}-{L['end']:6.2f}  {L['text']}")
    rate = sum(l['end'] - l['start'] for l in T['lines']) / sum(max(1, syl(l['text'])) for l in T['lines'])
    odd = [(i + 1, round((l['end'] - l['start']) / (max(1, syl(l['text'])) * rate), 2)) for i, l in enumerate(T['lines'])]
    odd = [o for o in odd if not 0.6 < o[1] < 1.6]
    print('duration', T['duration'], 'lead shift', round(-cut, 2), 's; lines whose pace looks odd (check by ear, fix in alignment_fix.json):', odd or 'none')


if __name__ == '__main__':
    main()
