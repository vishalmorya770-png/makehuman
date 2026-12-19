"""Sandbox route to Vishal's cloned voice (works where huggingface.co is blocked; everything from GitHub/PyPI).
Kokoro Hindi (arjun) speaks each phrase -> wanted pitch contour by emotion/punctuation -> kNN-VC swaps in his voice
frame by frame, preferring his frames near the wanted pitch -> 48 kHz + a light chain. Details: expressive_src.py.

Measured 18 Dec 2026 (resemblyzer cosine vs his held-out ref.wav; his own voice vs itself 0.88-0.89):
v1 (one-shot Kokoro, plain matching, heavy chain): 0.81-0.86, pitch range squashed to 10-12 st (his: 15-17) -> 'robotic'.
v2 (this): 0.85-0.88 on normal lines, range 15-17 st, contour follows the wanted shape at r~0.95, pauses like his.
Output is 16 kHz inside (vocoder), so less bright than his PC's Chatterbox.

Setup (once per container): SKILL.md 1f "Sandbox route". Then:
python sandbox_clone.py script.txt OUTDIR [--target-dir DIR] [--weights ~/knn]
script.txt: one line per spoken line, optional [shant]/[normal]/[josh]/[drama] tag at the start, # = comment."""
import os, sys, re, glob, json, argparse, subprocess, numpy as np, soundfile as sf
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, '..'))
from knnvc_convert import KNNVC, load16, f0_frames, semitones, SR
import expressive_src as X

# light: no exciter, no big boosts; just tidy lows, a little presence, gentle 2:1 levelling, loudness for reels
CHAIN = ('highpass=f=80,equalizer=f=280:t=q:w=1.2:g=-1.5,equalizer=f=3000:t=q:w=1.0:g=1.5,highshelf=f=6000:g=1.5,'
         'acompressor=threshold=-22dB:ratio=2:attack=8:release=120:makeup=2,loudnorm=I=-16:TP=-1.5:LRA=9')


def matching_set(vc, target_dir):
    import torch
    cache = os.path.join(target_dir, 'matching_set_v2.pt')
    if os.path.exists(cache):
        d = torch.load(cache, weights_only=True); return d['M'], d['f0'].numpy()
    x = np.concatenate([load16(p) for p in sorted(glob.glob(os.path.join(target_dir, '*.wav')))])
    M = vc.feats(x); f0 = f0_frames(x, len(M))
    torch.save({'M': M, 'f0': torch.from_numpy(f0)}, cache); return M, f0


def convert(vc, M, lm, vm, his_med, text, emo='normal', lam=0.015, k=4):
    src, info, offsc = X.build(text, emo)
    q = vc.feats(src); ls, vs = semitones(f0_frames(src, len(q)))
    want = X.contour(ls, vs, info, offsc, his_med)
    z = vc.vocode(vc.match(q, M, k, pitch=(want, vs, lm, vm), lam=lam)); z = z / max(1e-6, np.abs(z).max()) * 0.89
    lo, vo = semitones(f0_frames(z, len(q))); b = vo & vs
    gap = float(np.median(want[b] - lo[b])) if b.any() else 0.0
    nudged = False
    if emo in ('josh', 'drama') and abs(gap) > 1.5:
        z = X.world_nudge(z, want); nudged = True
    rep = dict(text=text, style=emo, pitch_gap_st=round(gap, 2), world_nudge=nudged,
               contour_r=round(float(np.corrcoef(lo[b], want[b])[0, 1]), 3) if b.sum() > 5 else None)
    return z, rep


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('script'); ap.add_argument('out')
    ap.add_argument('--target-dir', default=os.path.join(HERE, '..', '..', 'voice_bank', 'clone', 'vishal', 'target'))
    ap.add_argument('--weights', default=os.path.expanduser('~/knn')); ap.add_argument('--k', type=int, default=4)
    ap.add_argument('--lam', type=float, default=0.015)
    A = ap.parse_args()
    import librosa
    os.makedirs(A.out, exist_ok=True)
    lines = []
    for l in open(A.script, encoding='utf-8-sig'):
        l = l.strip()
        if not l or l.startswith('#'): continue
        m = re.match(r'^\[(\w+)\]\s*', l); lines.append((l[m.end():] if m else l, m.group(1) if m else 'normal'))
    vc = KNNVC(A.weights, threads=os.cpu_count())
    M, f0m = matching_set(vc, A.target_dir); lm, vm = semitones(f0m); his_med = float(np.median(lm[vm]))
    print(f'matching set: {len(M) / 3000:.2f} min of his speech, his median pitch {100 * 2 ** (his_med / 12):.0f} Hz')
    parts, reps = [np.zeros(int(0.2 * 48000), np.float32)], []
    for i, (t, emo) in enumerate(lines):
        z, rep = convert(vc, M, lm, vm, his_med, t, emo, A.lam, A.k)
        y = librosa.resample(z, orig_sr=SR, target_sr=48000)
        j = np.where(np.abs(y) > 0.01 * np.abs(y).max())[0]; y = y[max(0, j[0] - 480): j[-1] + 2400]
        y = y / np.abs(y).max()
        sf.write(os.path.join(A.out, f'line_{i + 1:03d}.wav'), y * 0.89, 48000)
        parts += [y, np.zeros(int(0.45 * 48000), np.float32)]; reps.append(rep); print(rep)
    x = np.concatenate(parts) * 0.89
    raw = os.path.join(A.out, 'clone_raw.wav'); sf.write(raw, x, 48000)
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', raw, '-af', CHAIN, '-ar', '48000', '-ac', '1',
                    os.path.join(A.out, 'clone_studio.wav')], check=True)
    json.dump(reps, open(os.path.join(A.out, 'clone_report.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('done', os.path.abspath(A.out))


if __name__ == '__main__':
    main()
