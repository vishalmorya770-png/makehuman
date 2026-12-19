"""Makes the cloned voice sound like a person talking, not a TTS reading (sandbox route, used by sandbox_clone.py).
1. Kokoro speaks each phrase on its own (split at , । . ! ? ...), so every phrase gets its own natural start and fall.
2. Pauses between phrases follow Vishal's own pattern, measured on his clean speech: median 0.26 s, p75 0.35 s,
   p90 0.40 s, ~51 pauses a minute. He talks fast and tight, so comma 0.20 s, full stop 0.40 s, '...' 0.60 s.
3. A wanted pitch contour per 20 ms frame: Kokoro's own up-down, moved to his median and widened to his range
   (his std ~4.6-5.7 st, p5-p95 range ~15-17 st), plus the emotion's offset/width and punctuation shapes
   (sentence start a bit higher, fall at a full stop, small lift before a comma, '!' higher, '?' rises at the end).
4. kNN-VC matches his frames that are near that pitch (KNNVC.match(pitch=...)).
5. Only for josh/drama lines, if his frames still sit >1.5 st below the wanted pitch (his recording has few
   excited high notes), WORLD nudges the slow pitch shape 60% of the way. Normal lines skip it: WORLD resynthesis
   costs ~0.03 similarity, so it's kept for where excitement matters.
Breaths: his recording has almost none (edited out), so none are added; that matches his style.
Style tags in the script: [shant] calm, [normal] (default), [josh] excited, [drama] story/suspense."""
import re, sys, os, numpy as np, librosa
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, '..'))
SR = 16000
#            speed, pitch offset st, range scale, pause multiplier
EMO = {'shant': (0.95, -1.0, 1.0, 1.25), 'normal': (1.0, 0.0, 1.2, 1.0),
       'josh': (1.07, 1.5, 1.35, 0.85), 'drama': (0.96, 1.0, 1.45, 1.15)}
PAUSE = {',': 0.20, '।': 0.40, '.': 0.40, '!': 0.36, '?': 0.40, '…': 0.60, '': 0.30}
END = '।.!?…'


def phrases(text):
    text = text.replace('...', '…')
    out = []
    for p in re.findall(r'[^,।.!?…]+[,।.!?…]*', text):
        p = p.strip()
        if p:
            m = re.search(r'[,।.!?…]+$', p); out.append((p, m.group(0)[-1] if m else ''))
    return out


def _trim(a, db=38):
    i = librosa.effects.trim(a, top_db=db, frame_length=512, hop_length=128)[1]
    return a[max(0, i[0] - 160): i[1] + 320]


def build(text, emo='normal', voice='arjun'):
    """-> 16 kHz source audio, phrase info, (offset, scale)"""
    from voicebank import say
    sp, off, sc, pm = EMO.get(emo, EMO['normal'])
    P = phrases(text); segs, info, pos = [], [], 0
    for j, (p, punc) in enumerate(P):
        s = sp * (1.05 if punc == '!' else 1.0) * (0.97 if punc == '…' else 1.0)
        a = _trim(librosa.resample(say(p, voice, speed_mul=s), orig_sr=48000, target_sr=SR).astype(np.float32))
        info.append(dict(start=pos, end=pos + len(a), punc=punc, end_sent=(punc in END or j == len(P) - 1),
                         first=(j == 0 or P[j - 1][1] in END)))
        segs.append(a); pos += len(a)
        if j < len(P) - 1:
            g = int(PAUSE.get(punc, 0.3) * pm * SR); segs.append(np.zeros(g, np.float32)); pos += g
    y = np.concatenate(segs)
    return y / max(1e-6, np.abs(y).max()) * 0.9, info, (off, sc)


def contour(lsrc, vsrc, info, offsc, his_med, base_std=4.0):
    off, sc = offsc; x = lsrc[vsrc]
    mu, sd = (np.median(x), max(1.0, np.std(x))) if len(x) else (0.0, 1.0)
    want = his_med + off + (lsrc - mu) / sd * base_std * sc
    n = len(lsrc)
    for ph in info:
        a, b = min(n, ph['start'] // 320), min(n, ph['end'] // 320); L = max(1, b - a); t = np.arange(b - a) / L
        adj = np.zeros(b - a)
        if ph['first']: adj += 0.8 * (1 - t)
        if ph['punc'] == '!': adj += 1.5
        if ph['punc'] == '?': adj += np.clip((t - 0.65) / 0.35, 0, 1) * 4.0
        elif ph['end_sent']: adj -= np.clip((t - 0.55) / 0.45, 0, 1) * 1.8
        if ph['punc'] == ',': adj += np.clip((t - 0.7) / 0.3, 0, 1) * 1.0
        want[a:b] += adj
    return want


def world_nudge(z, want, alpha=0.6, cap=4.0):
    """move only the slow pitch shape of z (16 kHz) toward want; keeps his own small wobble"""
    import pyworld as pw
    from scipy.ndimage import median_filter, uniform_filter1d
    x = z.astype(np.float64)
    f0, t = pw.harvest(x, SR, f0_floor=60, f0_ceil=500, frame_period=5)
    sp, ap = pw.cheaptrick(x, f0, t, SR), pw.d4c(x, f0, t, SR)
    w = np.interp(t, (np.arange(len(want)) + 0.5) * 0.02, want)
    v = f0 > 0; d = np.zeros_like(f0); d[v] = np.clip(w[v] - 12 * np.log2(f0[v] / 100), -cap, cap)
    d = uniform_filter1d(median_filter(d, 41), 61)
    y = pw.synthesize(f0 * 2 ** (alpha * d / 12), sp, ap, SR, frame_period=5).astype(np.float32)
    return y / max(1e-6, np.abs(y).max()) * 0.89
