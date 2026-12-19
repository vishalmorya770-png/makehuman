"""Sound v2: a mix that measures like the reference reels (Dec 2026 study of 6 Indian 3D explainer shorts).
  python sound2.py <project>   (needs narration.wav, timing.json, post.json) -> voice_fx.wav + audio_mix.wav (stereo, 48 kHz, -14 LUFS)
What it does differently from v1 (numbers are the reference averages vs our old mix):
  1. A real music bed that never stops: kick, clap, hats, sub bass, stereo pad and pluck (old: thin sine plucks, mono).
     The bed sits ~9 dB under the voice and fills every pause (refs: floor -7..-13 dB, near-silent 1-6 %; old: -17 dB, 25 %).
  2. Side-chain ducking: the bed dips ~6 dB while the voice talks and comes back in the gaps.
  3. Voice chain 'presenter': de-mud, +presence, +air shelf, exciter for the top octave Kokoro lacks (24 kHz model), fast
     compression, de-esser, limiter (refs: presence -13..-16 dB share, old -20; top 12k+ -30, old -38/-54).
  4. Designed, stereo sound effects with a little room: whoosh (pans across), impact (sub + crack), riser, ui pop, ding,
     swish (old: pure sine beeps).
  5. Master: glue compression, -14 LUFS integrated, -1 dBTP, stereo (refs all -14 LUFS, crest 10-13 dB)."""
import sys, os, json, subprocess, tempfile, numpy as np, soundfile as sf
from scipy.signal import butter, sosfilt, fftconvolve
SR = 48000; FFMPEG = os.environ.get('FFMPEG', 'ffmpeg')
rng = np.random.default_rng(7)
tt = lambda n: np.arange(int(n)) / SR
def filt(x, kind, f, order=2):
    return sosfilt(butter(order, f, kind, fs=SR, output='sos'), x, axis=-1)
def env(n, a=0.003, d=0.2): x = tt(n); return np.minimum(1, x / max(a, 1e-4)) * np.exp(-x / d)
def noise(sec): return rng.standard_normal(int(sec * SR))
def pan(x, p):            # p -1 left .. +1 right, constant power
    a = (p + 1) * np.pi / 4; return np.stack([x * np.cos(a), x * np.sin(a)])
def place(buf, x, at, g=1.0):
    if x.ndim == 1: x = np.stack([x, x])
    i = int(at * SR)
    if i >= buf.shape[1]: return
    j = min(buf.shape[1], i + x.shape[1]); buf[:, max(0, i):j] += x[:, max(0, -i):j - i] * g
def room(x, rt=0.6, wet=0.18):     # small stereo room (decaying noise IR, different per side)
    n = int(rt * SR); ir = np.stack([noise(rt) * np.exp(-tt(n) / (rt / 6.9)) for _ in range(2)]) * 0.02
    ir = filt(ir, 'lowpass', 6000)
    if x.ndim == 1: x = np.stack([x, x])
    y = np.stack([np.pad(fftconvolve(x[k], ir[k]), (0, 2))[:x.shape[1] + n] for k in range(2)])
    out = np.pad(x, ((0, 0), (0, n))) * (1 - wet) + y / (np.abs(y).max() + 1e-9) * np.abs(x).max() * wet
    return out

# ---------------- sound effects ----------------
def sfx_whoosh(d=0.45, up=True):
    n = int(d * SR); x = noise(d); out = np.zeros(n); steps = 12; seg = n // steps
    for k in range(steps):
        f = 400 * (2 ** (k * 4 / steps)) if up else 6400 / (2 ** (k * 4 / steps))
        s = filt(x[k * seg:(k + 2) * seg], 'bandpass', [f, min(f * 2.2, 15000)])[:seg]; out[k * seg:k * seg + len(s)] = s
    out *= np.sin(np.linspace(0, np.pi, n)) ** 1.5
    p = np.linspace(-0.8, 0.8, n); a = (p + 1) * np.pi / 4
    return room(np.stack([out * np.cos(a), out * np.sin(a)]) * 3.0, 0.4, 0.15)
def sfx_impact(d=1.2):
    n = int(d * SR); x = tt(n)
    sub = np.sin(2 * np.pi * (38 + 50 * np.exp(-x / 0.05)) * x) * env(n, 0.002, 0.35)
    crack = filt(noise(d), 'highpass', 1500) * env(n, 0.001, 0.03) * 0.6
    body = filt(noise(d), 'bandpass', [120, 900]) * env(n, 0.002, 0.12) * 0.5
    return room(sub + crack + body, 1.2, 0.25)
def sfx_riser(d=1.2):
    n = int(d * SR); x = tt(n); r = np.linspace(0, 1, n) ** 2
    tone = np.sin(2 * np.pi * np.cumsum(200 + 1400 * r) / SR) * 0.25
    hiss = filt(noise(d), 'highpass', 3000) * 0.35
    y = (tone + hiss) * r; return room(np.stack([y * 0.9, y]), 0.8, 0.3)
def sfx_pop(d=0.18):      # ui pop for labels and pills: click + short FM blip
    n = int(d * SR); x = tt(n)
    blip = np.sin(2 * np.pi * 900 * x + 2.5 * np.sin(2 * np.pi * 1800 * x) * np.exp(-x / 0.02)) * env(n, 0.001, 0.04)
    click = filt(noise(d), 'highpass', 4000) * env(n, 0.0005, 0.004)
    return room(blip * 0.6 + click * 0.5, 0.3, 0.12)
def sfx_ding(d=1.2):      # soft bell (FM) for a reveal / the answer
    n = int(d * SR); x = tt(n)
    y = sum(a * np.sin(2 * np.pi * f * x + 1.2 * np.sin(2 * np.pi * f * 1.4 * x) * np.exp(-x / 0.3)) for f, a in ((1320, .5), (1980, .25), (2640, .12)))
    return room(y * env(n, 0.002, 0.45), 1.0, 0.3)
def sfx_swish(d=0.22):    # small fast swish for a quick move
    n = int(d * SR); y = filt(noise(d), 'bandpass', [2500, 9000]) * np.sin(np.linspace(0, np.pi, n)) ** 2
    return pan(y * 1.4, 0.3)
def sfx_tick(d=0.05): n = int(d * SR); return filt(noise(d), 'highpass', 3000) * env(n, 0.0005, 0.006) * 0.8
def sfx_clink(d=0.5):     # glass touch: two inharmonic high partials, fast decay
    n = int(d * SR); x = tt(n)
    return (np.sin(2 * np.pi * 3150 * x) + 0.6 * np.sin(2 * np.pi * 4720 * x) + 0.3 * np.sin(2 * np.pi * 7310 * x)) * env(n, 0.0005, 0.09) * 0.5
def sfx_knock(d=0.25):     # object set down on a counter: low thump + click
    n = int(d * SR); x = tt(n)
    return (np.sin(2 * np.pi * (180 - 80 * x / d) * x) * env(n, 0.001, 0.05) + filt(noise(d), 'bandpass', [1500, 5000]) * env(n, 0.0005, 0.008) * 0.6)
def sfx_gulp(d=0.3):       # swallow: low resonant bump with a short wet click
    n = int(d * SR); x = tt(n)
    return np.sin(2 * np.pi * (120 + 160 * np.exp(-x / 0.05)) * x) * env(n, 0.01, 0.07) * 0.9 + filt(noise(d), 'bandpass', [700, 2200]) * env(n, 0.002, 0.02) * 0.3
def sfx_glow(d=1.4):       # soft magical shimmer for an x-ray / reveal
    n = int(d * SR); x = tt(n); f = 880 * (1 + 0.5 * x / d)
    return (np.sin(2 * np.pi * np.cumsum(f) / SR) * 0.4 + filt(noise(d), 'bandpass', [5000, 11000]) * 0.25) * np.minimum(1, x / 0.15) * np.exp(-x / 0.6)
SFX = dict(clink=sfx_clink, knock=sfx_knock, gulp=sfx_gulp, glow=sfx_glow, whoosh=sfx_whoosh, impact=sfx_impact, boom=sfx_impact, riser=sfx_riser, pop=sfx_pop, ding=sfx_ding,
           swish=sfx_swish, tick=sfx_tick, flick=sfx_swish, win=sfx_ding)

# ---------------- music bed ----------------
def saw(f, n, harm=10): x = tt(n); return sum(np.sin(2 * np.pi * f * k * x) / k for k in range(1, harm + 1))
CHORDS = {'bright': [(261.6, 329.6, 392.0), (196.0, 246.9, 293.7), (220.0, 261.6, 329.6), (174.6, 220.0, 261.6)],   # C G Am F
          'curious': [(220.0, 261.6, 329.6), (174.6, 220.0, 261.6), (261.6, 329.6, 392.0), (196.0, 246.9, 293.7)]}  # Am F C G
def music(dur, bpm=104, mood='curious', drop=None, end=None):
    n = int((dur + 1) * SR); out = np.zeros((2, n)); beat = 60 / bpm; bar = beat * 4; ch = CHORDS[mood]
    kick = lambda: np.sin(2 * np.pi * np.cumsum(45 + 90 * np.exp(-tt(0.3 * SR) / 0.03)) / SR) * env(0.3 * SR, 0.001, 0.12)
    clap = lambda: filt(noise(0.2), 'bandpass', [900, 5000]) * env(0.2 * SR, 0.001, 0.05) * 0.5
    hat = lambda: filt(noise(0.06), 'bandpass', [6500, 12000]) * env(0.06 * SR, 0.0005, 0.015) * 0.35
    k = 0; at = 0.0
    while at < dur + 0.5:
        c = ch[int(at // bar) % 4]; nb = k % 4; dropped = drop and drop[0] <= at < drop[1]
        if not dropped:
            place(out, kick(), at, 0.9)
            if nb in (1, 3): place(out, clap(), at, 0.8)
        for h in (0, 0.5): place(out, pan(hat(), 0.35 if h else -0.35), at + h * beat, 0.6 if not dropped else 0.25)
        b = saw(c[0] / 2, beat * 0.95 * SR, 6); b = filt(b, 'lowpass', 300) * env(len(b), 0.004, 0.25)      # sub bass, centre
        place(out, b, at, 0.55 if not dropped else 0.3)
        f = c[k % 3] * 2; pl = (np.sin(2 * np.pi * f * tt(0.4 * SR)) + 0.3 * np.sin(2 * np.pi * 2 * f * tt(0.4 * SR))) * env(0.4 * SR, 0.002, 0.12)
        place(out, pan(pl, 0.5 if k % 2 else -0.5), at + beat / 2, 0.22)                               # off-beat pluck
        k += 1; at += beat
    at = 0.0
    while at < dur + 0.5:                                                                               # stereo pad, one chord per bar
        c = ch[int(at // bar) % 4]; m = int(bar * SR)
        L = sum(saw(f * 1.003, m, 8) for f in c); R = sum(saw(f * 0.997, m, 8) for f in c)
        sw = np.minimum(1, tt(m) / 0.25) * np.minimum(1, (m / SR - tt(m)) / 0.25)
        place(out, np.stack([filt(L, 'lowpass', 1400), filt(R, 'lowpass', 1400)]) * sw, at, 0.07); at += bar
    if end: i = int(end * SR); f_ = int(0.6 * SR); out[:, i:i + f_] *= np.linspace(1, 0.35, f_)[:out[:, i:i + f_].shape[1]]; out[:, i + f_:] *= 0.35
    return out / (np.abs(out).max() + 1e-9)

# ---------------- voice chain ----------------
PRESENTER = ('highpass=f=85,equalizer=f=260:t=q:w=1.2:g=-2.5,equalizer=f=3400:t=q:w=1.0:g=4,'
             'highshelf=f=7000:g=6,aexciter=amount=2:drive=6:blend=0:freq=5000:ceil=15000,'
             'acompressor=threshold=-24dB:ratio=4:attack=3:release=90:makeup=5,deesser=i=0.4,alimiter=limit=0.89')
def voice_chain(src, dst):
    subprocess.run([FFMPEG, '-y', '-v', 'error', '-i', src, '-af', f'aresample={SR},{PRESENTER}', '-ac', '1', dst], check=True)

def envelope(x, att=0.015, rel=0.25):
    a = np.exp(-1 / (att * SR)); r = np.exp(-1 / (rel * SR)); e = np.zeros_like(x); v = 0.0; ax = np.abs(x)
    # block-wise follower (fast enough in numpy): 5 ms blocks
    blk = int(0.005 * SR); m = len(x) // blk; pk = ax[:m * blk].reshape(m, blk).max(1); out = np.zeros(m)
    ab, rb = a ** blk, r ** blk
    for i, p in enumerate(pk): v = p + (v - p) * (ab if p > v else rb); out[i] = v
    return np.interp(np.arange(len(x)), np.arange(m) * blk, out)

def mix(P, C, T):
    dur = T['duration']; n = int(dur * SR)
    voice_chain(f'{P}/narration.wav', f'{P}/voice_fx.wav')
    v, sr = sf.read(f'{P}/voice_fx.wav'); v = v[:n] if len(v) >= n else np.pad(v, (0, n - len(v)))
    m = music(dur, C.get('bpm', 104), C.get('mood', 'curious'), C.get('music_drop'), C.get('music_end'))[:, :n]
    fx = np.zeros((2, n + SR * 2))
    for cut in C.get('cuts', []):
        if C.get('cut_whoosh', True): place(fx, sfx_swish(), max(0, cut - 0.1), 0.25)
    for e in C.get('sfx', []): place(fx, SFX[e['kind']](), e['t'], e.get('gain', 0.6))
    fx = fx[:, :n]
    ve = envelope(v); duck = 1 - (1 - 10 ** (-C.get('duck_db', 6) / 20)) * np.clip(ve / (np.percentile(ve, 90) + 1e-9), 0, 1)
    vrms = np.sqrt(np.mean(v[np.abs(v) > 0.02] ** 2)); mrms = np.sqrt(np.mean(m ** 2))
    mg = vrms / mrms * 10 ** (C.get('bed_db', -9) / 20)         # bed level relative to the voice
    out = np.stack([v, v]) + m * mg * duck + fx * vrms / (np.abs(fx).max() + 1e-9) * 2.2 * C.get('sfx_gain', 1.0)
    fade = int(0.5 * SR); out[:, -fade:] *= np.linspace(1, 0, fade)
    with tempfile.TemporaryDirectory() as d:
        i = os.path.join(d, 'pre.wav'); sf.write(i, (out / (np.abs(out).max() + 1e-9) * 0.7).T.astype(np.float32), SR)
        c = os.path.join(d, 'comp.wav')
        subprocess.run([FFMPEG, '-y', '-v', 'error', '-i', i, '-af', 'lowpass=f=17500,acompressor=threshold=-22dB:ratio=3:attack=10:release=150:makeup=2',
                        '-c:a', 'pcm_f32le', c], check=True)
        r = subprocess.run([FFMPEG, '-hide_banner', '-nostats', '-i', c, '-af', 'ebur128', '-f', 'null', '-'], capture_output=True, text=True).stderr
        I = float([l for l in r.splitlines() if l.strip().startswith('I:')][-1].split()[1])
        g = C.get('loudness', -14) - I; l = os.path.join(d, 'lim.wav')
        # stage A: push 4 dB into a limiter (denser, crest ~12 dB like the refs); stage B: exact loudness, -1 dB ceiling
        subprocess.run([FFMPEG, '-y', '-v', 'error', '-i', c, '-af', f'volume={g:.2f}dB,alimiter=limit=0.6:attack=3:release=80:level=disabled',
                        '-c:a', 'pcm_f32le', l], check=True)
        r = subprocess.run([FFMPEG, '-hide_banner', '-nostats', '-i', l, '-af', 'ebur128', '-f', 'null', '-'], capture_output=True, text=True).stderr
        I2 = float([x for x in r.splitlines() if x.strip().startswith('I:')][-1].split()[1])
        subprocess.run([FFMPEG, '-y', '-v', 'error', '-i', l, '-af', f"volume={C.get('loudness', -14) - I2:.2f}dB,alimiter=limit=0.89:attack=2:release=60:level=disabled",
                        '-ar', str(SR), '-c:a', 'pcm_s16le', f'{P}/audio_mix.wav'], check=True)
    print('sound v2: audio_mix.wav', round(dur, 2), 's')

if __name__ == '__main__':
    P = sys.argv[1]; T = json.load(open(f'{P}/timing.json', encoding='utf-8')); C = json.load(open(f'{P}/post.json', encoding='utf-8'))
    mix(P, C, T)
