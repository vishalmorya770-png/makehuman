"""python audio_compare.py a.wav b.wav ...  -> measurable sound profile of each mix (what a listener hears, in numbers)"""
import sys, numpy as np, soundfile as sf
from scipy.signal import butter, sosfilt, stft
def bp(x, lo, hi, sr):
    if lo <= 0: return sosfilt(butter(4, hi, 'lowpass', fs=sr, output='sos'), x)
    if hi >= sr / 2: return sosfilt(butter(4, lo, 'highpass', fs=sr, output='sos'), x)
    return sosfilt(butter(4, [lo, hi], 'bandpass', fs=sr, output='sos'), x)
def rmsv(x, sr, w=0.05): n = int(w * sr); m = len(x) // n; return np.sqrt((x[:m * n].reshape(m, n) ** 2).mean(1) + 1e-12)
db = lambda v: 20 * np.log10(v + 1e-12)
BANDS = [(0, 80), (80, 250), (250, 800), (800, 2500), (2500, 6000), (6000, 12000), (12000, 20000)]
for p in sys.argv[1:]:
    x, sr = sf.read(p); x = np.atleast_2d(x.T) if x.ndim > 1 else x[None]
    L, R = (x[0], x[1]) if x.shape[0] > 1 else (x[0], x[0]); M = (L + R) / 2; S = (L - R) / 2; dur = len(M) / sr
    f, t, Z = stft(M, sr, nperseg=4096, noverlap=2048); P = (np.abs(Z) ** 2).mean(1); tot = P.sum()
    bands = [10 * np.log10(P[(f >= a) & (f < b)].sum() / tot + 1e-12) for a, b in BANDS]
    sp = bp(M, 300, 3400, sr); e = rmsv(sp, sr); ed = db(e / e.max())
    pk = np.sum((ed[1:-1] > ed[:-2]) & (ed[1:-1] > ed[2:]) & (ed[1:-1] > -22))
    # pauses: runs of >=150 ms where the speech band drops 14 dB below its median
    low = ed < np.median(ed) - 14; runs = []; c = 0
    for v in low:
        if v: c += 1
        else:
            if c >= 3: runs.append(c)
            c = 0
    full = db(rmsv(M, sr)); bed = np.percentile(full, 10) - np.median(full)
    hi = rmsv(bp(M, 5000, sr / 2 - 1, sr), sr, 0.02); hd = np.diff(db(hi)); on = np.sum(hd > 9) / dur   # sharp HF onsets (whooshes, hits, clicks)
    sub = db(rmsv(bp(M, 0, 100, sr), sr, 0.05)); sh = np.sum(np.diff(sub) > 8) / dur                       # sub-bass hits (booms, impacts)
    width = db(np.sqrt((S ** 2).mean()) / np.sqrt((M ** 2).mean()))
    st = db(rmsv(M, sr, 0.4)); crest = db(np.abs(M).max() / np.sqrt((M ** 2).mean()))
    print(f"\n{p}  {dur:.0f}s")
    print("  tone (dB share) sub<80 %.0f | low %.0f | lowmid %.0f | mid %.0f | presence %.0f | air6-12k %.0f | top12k+ %.0f" % tuple(bands))
    print(f"  speech peaks/s {pk / dur:.1f} | pauses>=150ms {len(runs) / dur * 60:.0f}/min, mean {np.mean(runs) * 50 if runs else 0:.0f} ms | bed floor vs median {bed:.1f} dB")
    print(f"  HF onsets/s {on:.2f} | sub hits/s {sh:.2f} | stereo side/mid {width:.1f} dB | crest {crest:.1f} dB | 400ms loudness spread p90-p10 {np.percentile(st, 90) - np.percentile(st, 10):.1f} dB")
