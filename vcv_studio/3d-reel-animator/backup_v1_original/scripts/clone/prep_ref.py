"""Pick the cleanest ~10 s of speech from a long recording, for voice cloning.
Chatterbox listens to at most 10 s (6 s for the speaking style), so one clean, lively 10 s clip beats a long noisy one.

python prep_ref.py INPUT_AUDIO VOICE_NAME [--out VOICE_BANK_DIR] [--start 83.5 --end 94]
 -> VOICE_BANK_DIR/clone/VOICE_NAME/ref.wav (best), ref_2.wav, ref_3.wav, refs_preview.wav, report.json

Score per candidate window (all measured, no listening):
 - floor gap: speech level minus the level in the pauses between words (music, hiss, room noise raise the floor)
 - side/mid: for stereo input, energy that is not in the centre (music beds and effects are wide, a voice is centred)
 - speech ratio 60-92 %, no pause longer than 0.9 s, no clipping, steady loudness
 - same speaker: median pitch within ~2.5 semitones of the main voice (a guest, a clip or a different mood is skipped)
Needs: numpy, soundfile, librosa, ffmpeg on PATH (or FFMPEG env var)."""
import os, sys, json, argparse, subprocess, tempfile
import numpy as np, soundfile as sf

FFMPEG = os.environ.get('FFMPEG', 'ffmpeg')
SR = 24000
HERE = os.path.dirname(os.path.abspath(__file__))


def decode(path, ch):
    with tempfile.TemporaryDirectory() as d:
        o = os.path.join(d, 'a.wav')
        subprocess.run([FFMPEG, '-y', '-v', 'error', '-i', path, '-ac', str(ch), '-ar', str(SR), o], check=True)
        x, _ = sf.read(o, dtype='float32', always_2d=True)
    return x


def frames_db(x, hop):
    n = len(x) // hop
    r = np.sqrt(np.mean(x[:n * hop].reshape(n, hop) ** 2, axis=1) + 1e-12)
    return 20 * np.log10(r)


def f0_track(mono):
    import librosa                                   # 10 ms frames, voiced only (NaN elsewhere)
    f0 = librosa.yin(mono, fmin=65, fmax=420, sr=SR, frame_length=1200, hop_length=SR // 100)
    hop = SR // 100; n = len(mono) // hop; f0 = f0[:n]
    r = np.sqrt(np.mean(mono[:n * hop].reshape(n, hop) ** 2, axis=1) + 1e-12)
    f0[(20 * np.log10(r) < np.percentile(20 * np.log10(r), 95) - 22) | (f0 > 410)] = np.nan
    return f0


def analyse(st, win=10.0, step=0.5):
    mono = st.mean(axis=1)
    f0 = f0_track(mono)
    side = (st[:, 0] - st[:, 1]) / 2 if st.shape[1] == 2 else np.zeros_like(mono)
    hop = SR // 100                                  # 10 ms frames
    db, sdb = frames_db(mono, hop), frames_db(side, hop)
    loud = np.percentile(db, 95)
    speech = db > loud - 28
    pk = np.abs(mono[:len(db) * hop]).reshape(len(db), hop).max(axis=1)
    W, S = int(win * 100), int(step * 100)
    cands = []
    for i in range(200, len(db) - W - 200, S):     # skip the first and last 2 s
        # snap the start to the quietest frame nearby, so the clip starts in a pause
        a = i + int(np.argmin(db[max(0, i - 30):i + 30])) - min(30, i)
        lo, hi = a + int(9.0 * 100), min(len(db) - 1, a + int(11.5 * 100))
        if hi <= lo: continue
        b = lo + int(np.argmin(db[lo:hi]))
        seg, sp = db[a:b], speech[a:b]
        ratio = sp.mean()
        if ratio < 0.45: continue
        sp_lvl = np.percentile(seg[sp], 70)
        floor = np.percentile(seg, 8)
        gap = sp_lvl - floor
        # longest pause
        run = longest = 0
        for v in sp:
            run = 0 if v else run + 1; longest = max(longest, run)
        sm = np.percentile(sdb[a:b], 90) - np.percentile(seg, 90)        # side vs mid, dB
        steady = np.std(seg[sp])
        clip = int((pk[a:b] > 0.985).sum())
        fv = f0[a:b]; fv = fv[~np.isnan(fv)]
        fmed = float(np.median(fv)) if len(fv) > 50 else float('nan')
        score = (min(gap, 50)
                 - 12 * max(0, 0.60 - ratio) * 10 - 8 * max(0, ratio - 0.92) * 10
                 - 6 * max(0, longest / 100 - 0.9)
                 - 0.6 * max(0, sm + 30)            # wide content above -30 dB side/mid costs points
                 - 0.8 * max(0, steady - 6)
                 - 2.0 * clip)
        cands.append(dict(start=round(a / 100, 2), end=round(b / 100, 2), score=round(float(score), 2),
                          floor_gap_db=round(float(gap), 1), speech_ratio=round(float(ratio), 2),
                          longest_pause_s=round(longest / 100, 2), side_mid_db=round(float(sm), 1),
                          clipped_frames=clip, f0_median_hz=round(fmed, 1)))
    # main speaker = median pitch of the 40 cleanest windows; push away windows more than 2.5 st from it
    top = sorted(cands, key=lambda c: -c['score'])[:40]
    main = float(np.nanmedian([c['f0_median_hz'] for c in top])) if top else float('nan')
    for c in cands:
        d = abs(12 * np.log2(c['f0_median_hz'] / main)) if c['f0_median_hz'] == c['f0_median_hz'] else 6.0
        c['pitch_off_st'] = round(float(d), 1)
        c['score'] = round(c['score'] - 4.0 * max(0.0, d - 2.5), 2)
    analyse.main_f0 = round(main, 1)
    return cands


def pick(cands, n=3, min_apart=20.0):
    out = []
    for c in sorted(cands, key=lambda c: -c['score']):
        if all(abs(c['start'] - o['start']) >= min_apart for o in out): out.append(c)
        if len(out) == n: break
    return out


def write_clip(st, c, path):
    a, b = int(c['start'] * SR), int(c['end'] * SR)
    with tempfile.TemporaryDirectory() as d:
        i = os.path.join(d, 'i.wav'); sf.write(i, st[a:b].mean(axis=1), SR)
        # gentle clean-up only: rumble cut, level to about -20 LUFS, short fades. No denoiser (it changes the voice).
        flt = 'highpass=f=60,loudnorm=I=-20:TP=-2:LRA=11,afade=t=in:d=0.03,areverse,afade=t=in:d=0.08,areverse'
        subprocess.run([FFMPEG, '-y', '-v', 'error', '-i', i, '-af', flt, '-ar', str(SR), '-ac', '1', path], check=True)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('input'); ap.add_argument('name')
    ap.add_argument('--out', default=os.path.join(HERE, '..', '..', 'voice_bank'))
    ap.add_argument('--start', type=float); ap.add_argument('--end', type=float)
    A = ap.parse_args()
    st = decode(A.input, 2)
    dst = os.path.join(A.out, 'clone', A.name); os.makedirs(dst, exist_ok=True)
    if A.start is not None:
        chosen = [dict(start=A.start, end=A.end or A.start + 10, score=None, manual=True)]
        cands = []
    else:
        cands = analyse(st)
        if not cands: sys.exit('Saaf awaaz wala 10 second ka hissa nahi mila. --start aur --end se khud chuno.')
        chosen = pick(cands)
    names = ['ref.wav', 'ref_2.wav', 'ref_3.wav']
    prev = []
    for c, nm in zip(chosen, names):
        p = os.path.join(dst, nm); write_clip(st, c, p); c['file'] = nm
        y, _ = sf.read(p, dtype='float32'); prev += [y, np.zeros(int(0.8 * SR), np.float32)]
    sf.write(os.path.join(dst, 'refs_preview.wav'), np.concatenate(prev), SR)
    rep = dict(source=os.path.basename(A.input), duration_s=round(len(st) / SR, 1),
               main_voice_f0_hz=getattr(analyse, 'main_f0', None), chosen=chosen,
               candidates_checked=len(cands),
               median_candidate=(dict((k, float(np.median([c[k] for c in cands]))) for k in
                                 ['floor_gap_db', 'side_mid_db', 'speech_ratio']) if cands else None))
    json.dump(rep, open(os.path.join(dst, 'report.json'), 'w', encoding='utf-8'), indent=1)
    for c in chosen:
        m, s = divmod(c['start'], 60)
        print(f"{c.get('file')}: {int(m)}:{s:05.2f} se {c['end'] - c['start']:.1f} s  score {c['score']}  "
              f"gap {c.get('floor_gap_db')} dB  side/mid {c.get('side_mid_db')} dB  speech {c.get('speech_ratio')}  "
              f"pitch {c.get('f0_median_hz')} Hz")
    print('Folder:', os.path.abspath(dst))


if __name__ == '__main__':
    main()
