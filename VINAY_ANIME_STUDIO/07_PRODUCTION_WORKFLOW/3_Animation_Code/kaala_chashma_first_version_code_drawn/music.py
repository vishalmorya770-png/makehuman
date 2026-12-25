"""Original background score (synthesised here, no samples) -> music.wav, stereo, already ducked under the voice."""
import numpy as np, wave, json, subprocess
from scipy.signal import oaconvolve, butter, sosfilt

SR = 44100
from common import AUDIO as VOICE, HERE, duration
import os; os.chdir(HERE)
DUR = duration()
N = int(DUR * SR)
rng = np.random.default_rng(7)
tl = json.load(open('timeline.json', encoding='utf-8'))
LINES, SHOTS = tl['lines'], tl['shots']
L = lambda i: LINES[i][0]
HIT = [s for s in SHOTS if s[2] == 104][2][0]       # the roof falls

hz = lambda m: 440.0 * 2 ** ((m - 69) / 12)
tt = lambda d: np.arange(int(d * SR)) / SR

def env(n, a, r):
    e = np.ones(n)
    a, r = min(n, int(a * SR)), min(n, int(r * SR))
    if a: e[:a] *= np.sin(np.linspace(0, np.pi / 2, a)) ** 2
    if r: e[-r:] *= np.cos(np.linspace(0, np.pi / 2, r)) ** 2
    return e

# ---------- instruments (mono) ----------
def pad(m, d, bright=1.0, det=0.004):
    t = tt(d + 0.8)
    out = np.zeros((2, len(t)))
    for side, sgn in enumerate((-1, 1)):
        for v in (-1, 0, 1):
            f = hz(m) * (1 + det * v + sgn * det * 0.35)
            ph = rng.uniform(0, 6.28)
            for h, amp in ((1, 1.0), (2, .34 * bright), (3, .17 * bright), (4, .08 * bright)):
                out[side] += amp * np.sin(2 * np.pi * f * h * t + ph * h)
    return out / 3 * env(len(t), 0.7, 0.9)

def pluck(m, d=0.7, k=7.0):
    t = tt(d); f = hz(m)
    y = sum(a * np.sin(2 * np.pi * f * h * t) * np.exp(-t * k * (1 + .6 * (h - 1))) for h, a in ((1, 1), (2, .45), (3, .2), (4, .1)))
    return y * env(len(t), 0.004, 0.05)

def piano(m, d=2.2):
    t = tt(d); f = hz(m)
    y = sum(a * np.sin(2 * np.pi * f * h * (1 + .0004 * h * h) * t) * np.exp(-t * (1.3 + .75 * h))
            for h, a in ((1, 1), (2, .5), (3, .25), (4, .14), (5, .07), (6, .04)))
    return y * env(len(t), 0.006, 0.2)

def bell(m, d=2.6):
    t = tt(d); f = hz(m)
    y = sum(a * np.sin(2 * np.pi * f * r * t) * np.exp(-t * k) for r, a, k in ((1, 1, 1.8), (2.76, .35, 3.5), (5.4, .12, 6)))
    return y * env(len(t), 0.003, 0.3)

def bass(m, d=0.5):
    t = tt(d); f = hz(m)
    y = np.sin(2 * np.pi * f * t) + .35 * np.sin(4 * np.pi * f * t) + .12 * np.sin(6 * np.pi * f * t)
    return y * np.exp(-t * 2.2) * env(len(t), 0.008, 0.06)

def kick():
    t = tt(0.32)
    return np.sin(2 * np.pi * (48 * t + 80 * (1 - np.exp(-t * 28)) / 28)) * np.exp(-t * 11)

def _noise(d, lo, hi):
    n = rng.standard_normal(int(d * SR))
    sos = butter(2, [lo, hi], 'bandpass', fs=SR, output='sos')
    return sosfilt(sos, n)

def hat(d=0.06):
    y = _noise(d, 6500, 15000); return y * np.exp(-tt(d) * 70)

def clap():
    y = _noise(0.18, 900, 3800); t = tt(0.18)
    return y * (np.exp(-t * 30) + .6 * np.exp(-np.abs(t - .014) * 300))

def shaker():
    y = _noise(0.09, 4500, 11000); return y * env(len(y), 0.03, 0.05)

def tick(hi=True):
    t = tt(0.07)
    return (np.sin(2 * np.pi * (2100 if hi else 1500) * t) + .5 * _noise(0.07, 2000, 7000)) * np.exp(-t * 90)

def drone(m, d, wob=0.13):
    t = tt(d); f = hz(m)
    y = np.sin(2 * np.pi * f * t) + .7 * np.sin(2 * np.pi * f * 1.498 * t + 1) + .45 * np.sin(2 * np.pi * f * 2.006 * t) + .2 * np.sin(2 * np.pi * f * 3.01 * t)
    y *= .8 + .2 * np.sin(2 * np.pi * wob * t)
    return y + .25 * _noise(d, 80, 420) * (.6 + .4 * np.sin(2 * np.pi * wob * .7 * t))

# ---------- mixing ----------
master = np.zeros((2, N + 6 * SR))

class Sec:
    def __init__(s, a, b, fin=0.8, fout=0.8, gain=1.0):
        s.a, s.b, s.fin, s.fout, s.gain = a, b, fin, fout, gain
        s.buf = np.zeros((2, int((b - a + 4) * SR)))
    def add(s, t, y, g, pan=0.0):
        i = int(t * SR)
        if i < 0 or i >= s.buf.shape[1]: return
        if y.ndim == 1:
            y = np.stack([y * np.sqrt((1 - pan) / 2), y * np.sqrt((1 + pan) / 2)]) * 1.414
        n = min(y.shape[1], s.buf.shape[1] - i)
        s.buf[:, i:i + n] += g * y[:, :n]
    def close(s, level):
        """loudness-match the section, fade its edges, put it on the master track"""
        d = s.b - s.a
        n = min(s.buf.shape[1], int((d + s.fout) * SR))
        x = s.buf[:, :n].copy()
        body = sosfilt(butter(2, 160, 'highpass', fs=SR, output='sos'), x[:, :int(d * SR)], axis=1)
        rms = np.sqrt(np.mean(body ** 2)) + 1e-9
        x *= level * s.gain / rms
        e = np.ones(n)
        fi = min(n, int(max(s.fin, .01) * SR)); e[:fi] *= np.linspace(0, 1, fi)
        o0 = int(d * SR)
        if n > o0: e[o0:] *= np.linspace(1, 0, n - o0)
        x *= e
        i = int(s.a * SR)
        master[:, i:i + n] += x

def chords(sec, prog, beat, beats_per_bar=4):
    """yield (bar_start, chord, bar_len, index) until the section ends"""
    bar = beat * beats_per_bar
    k = 0
    while k * bar < sec.b - sec.a:
        yield k * bar, prog[k % len(prog)], bar, k
        k += 1

Am, F, C, G, Dm, E, Em, Bb = [57, 60, 64], [53, 57, 60], [48, 52, 55], [55, 59, 62], [50, 53, 57], [52, 56, 59], [52, 55, 59], [46, 50, 53]

def mystery(a, b, prog, bpm=72, fin=.8, g=1.0):
    s = Sec(a, b, fin=fin, gain=g); beat = 60 / bpm
    for t, ch, bar, k in chords(s, prog, beat):
        for m in ch: s.add(t, pad(m, bar, .6), .16)
        s.add(t, bass(ch[0] - 12, 1.8), .36)
        s.add(t + beat, bell(ch[2] + 12), .16, -.45)
        s.add(t + beat * 2.5, bell(ch[1] + 12), .12, .45)
        if k % 2: s.add(t + beat * 3.5, bell(ch[0] + 24), .09, .15)
    return s

def light(a, b, prog, bpm=100):
    s = Sec(a, b); beat = 60 / bpm
    pat = (0, 2, 1, 2, 3, 2, 1, 2)
    for t, ch, bar, k in chords(s, prog, beat):
        notes = [ch[0] + 12, ch[1] + 12, ch[2] + 12, ch[0] + 24]
        for m in ch: s.add(t, pad(m, bar, .5), .07)
        for j, p in enumerate(pat):
            if not (k % 2 and j == 6): s.add(t + j * beat / 2, pluck(notes[p]), .24 if j % 2 == 0 else .17, .35 * (-1) ** j)
        s.add(t, bass(ch[0] - 12, .7), .5); s.add(t + 2 * beat, bass(ch[2] - 12, .7), .38)
        for j in range(4): s.add(t + (j + .5) * beat, shaker(), .09, .5)
    return s

def upbeat(a, b, prog, bpm=112, fin=.3, g=1.08):
    s = Sec(a, b, fin=fin, gain=g); beat = 60 / bpm
    mel = ((0, 0), (1.5, 1), (2, 2), (3, 1), (3.5, 2))
    for t, ch, bar, k in chords(s, prog, beat):
        for m in ch: s.add(t, pad(m + 12, bar, .7), .05)
        for j in range(8):
            s.add(t + j * beat / 2, bass(ch[0] - 12 if j % 4 != 3 else ch[2] - 12, .3), .34)
            s.add(t + j * beat / 2, hat(), .07 if j % 2 else .045, .4)
        for j in (0, 2): s.add(t + j * beat, kick(), .62)
        for j in (1, 3): s.add(t + j * beat, clap(), .17, -.15)
        for at, p in mel: s.add(t + at * beat, pluck(ch[p] + 24, .5, 8), .2, -.3)
        for j in range(4): s.add(t + (j + .5) * beat, pluck(ch[(j + 1) % 3] + 12, .35, 11), .13, .45)
    return s

def emotional(a, b, prog, bpm=80, sparse=False, fin=1.0, g=1.0):
    s = Sec(a, b, fin=fin, fout=1.0, gain=g); beat = 60 / bpm
    for t, ch, bar, k in chords(s, prog, beat):
        for m in ch: s.add(t, pad(m, bar, .45), .12)
        s.add(t, bass(ch[0] - 12, 2.0), .22)
        if sparse:
            for at, m, v in ((0, ch[0] + 12, .42), (1.5, ch[2] + 12, .3), (2.5, ch[1] + 12, .3)):
                s.add(t + at * beat, piano(m, 2.6), v, -.2)
            if k % 2: s.add(t + 3.3 * beat, piano(ch[2] + 24, 2.0), .16, .35)
        else:
            seq = (ch[0], ch[1], ch[2], ch[0] + 12, ch[1] + 12, ch[0] + 12, ch[2], ch[1])
            for j, m in enumerate(seq): s.add(t + j * beat / 2, piano(m + 12, 1.6), .27 if j == 0 else .18, -.3 + j * .08)
            s.add(t + 2 * beat, piano(ch[2] + 24, 2.0), .12, .35)
    return s

def dark(a, b, root=45, fin=.3, g=1.0):
    s = Sec(a, b, fin=fin, gain=g); d = b - a
    s.add(0, drone(root, d + .8), .5)
    s.add(0, drone(root + 12, d + .8, .21), .14, .4)
    t = .2; k = 0
    while t < d - 1.5:
        for m in Bb: s.add(t, pad(m + (0 if k % 2 == 0 else 1), 3.4, .9, .007), .06)
        s.add(t + 1.6, bell((70, 76, 69, 75)[k % 4]), .09, (-1) ** k * .5)
        t += 3.6; k += 1
    return s

def tense(a, b, prog, bpm=96, rise=0.0, drums=False, fin=.8, g=1.0):
    s = Sec(a, b, fin=fin, gain=g); beat = 60 / bpm; d = b - a
    pat = (0, 0, 12, 0, 3, 0, 7, 0)
    for t, ch, bar, k in chords(s, prog, beat):
        up = 1 + rise * (t / d)
        for m in ch: s.add(t, pad(m, bar, .5 + .5 * rise * t / d), .09 * up)
        for j, iv in enumerate(pat):
            s.add(t + j * beat / 2, pluck(ch[0] - 12 + iv, .35, 9), (.34 if j % 2 == 0 else .24) * up, .25 * (-1) ** j)
        s.add(t, bass(ch[0] - 12, 1.4), .38 * up)
        for j in range(4): s.add(t + j * beat, tick(j % 2 == 0), .035 * up, .55 * (-1) ** j)
        if k % 2 == 1: s.add(t + 2 * beat, bell(ch[2] + 12), .1, .4)
        if drums and t > d * .35:
            for j in (0, 1.5, 2, 3): s.add(t + j * beat, kick(), .34 * up)
            if t > d * .7:
                for j in range(16): s.add(t + j * beat / 4, hat(), .03 * up, .3)
    return s

def suspense(a, b):
    s = Sec(a, b, fin=.6, fout=.4); d = b - a
    s.add(0, drone(43, d + .6, .09), .36)
    s.add(0, drone(55, d + .6, .17), .14, -.4)
    t = .3; k = 0
    while t < d - .2:
        s.add(t, tick(k % 2 == 0), .11 + .08 * (t / d), .35 * (-1) ** k)
        if k % 2 == 0 and t > 10: s.add(t, bass(45, .5), .28 + .3 * (t / d))
        t += .6; k += 1
    t = 2.0; k = 0
    while t < d - 3:
        for m in (57, 58) if k % 2 else (57, 63): s.add(t, pad(m, 3.0, .8, .008), .035 + .05 * (t / d))
        s.add(t + 1.2, bell((69, 72, 68, 75)[k % 4] + 12), .07, .4 * (-1) ** k)
        t += 4.8; k += 1
    return s

def final_chord(a, b):
    s = Sec(a, b, fin=.02, fout=1.2, gain=1.1)
    for m in (48, 55, 60, 64, 67, 74): s.add(0, pad(m, b - a, .8), .12)
    for j, m in enumerate((72, 76, 79, 84, 86)): s.add(j * .11, bell(m), .16, -.5 + j * .25)
    s.add(0, bass(36, 2.5), .6)
    return s

# ---------- the score (level = relative loudness of each part) ----------
score = [
    (tense(0, L(4), [Am, Am, F, E], 108, rise=.5, fin=.05), 1.05),
    (mystery(L(4), L(6), [Am, Bb, F, E], 72, fin=.4), 1.0),
    (emotional(L(6), L(7), [Am, F, C, G], 84, fin=.4), .95),
    (mystery(L(7), L(13), [Am, F, Dm, E], 74), 1.05),
    (tense(L(13), L(20), [Am, F, Dm, E], 112, rise=.8, drums=True), 1.0),
    (light(L(20), L(27), [C, Am, F, G], 104), 1.0),
    (upbeat(L(27), L(37), [C, G, Am, F], 116), 1.0),
    (emotional(L(37), L(42), [F, G, Em, Am], 78), 1.0),
    (emotional(L(42), L(47), [Am, Dm, Am, E], 66, sparse=True), .95),
    (dark(L(47), L(57)), 1.08),
    (mystery(L(57), L(61), [Dm, Bb, F, E], 66), 1.0),
    (tense(L(61), L(70), [Am, Bb, Dm, E], 90, rise=.4), 1.0),
    (suspense(L(70), L(74)), 1.05),
    (tense(L(74), L(79), [Am, Bb, Dm, E], 120, rise=.9, drums=True, fin=.1), 1.05),
    (dark(L(79), L(82), 43), 1.1),
    (emotional(L(82), L(87), [Am, F, C, G], 76, sparse=True), .95),
    (mystery(L(87), L(94), [Dm, Am, Bb, E], 68), 1.05),
    (tense(L(94), L(99), [Am, F, Dm, E], 128, rise=.8, drums=True, fin=.2), 1.05),
    (tense(L(99), HIT - .55, [Am, Bb, Dm, E], 138, rise=1.2, drums=True, fin=.2), 1.12),   # then a breath of silence
    (emotional(HIT + .8, L(107), [Am, Dm, F, E], 58, sparse=True, fin=1.2), .95),
    (emotional(L(107), L(109), [C, G, Am, F], 76, fin=.8), 1.0),
    (suspense(L(109), L(114)), 1.05),
    (mystery(L(114), L(116), [Dm, Bb, F, E], 66), 1.05),
    (emotional(L(116), L(119), [Am, F, Dm, E], 82), 1.0),
    (light(L(119), L(121), [C, G, Am, F], 100), 1.0),
    (upbeat(L(121), DUR, [Am, F, C, G], 112, g=1.05), 1.05),
]
BASE = 0.07
for sec, lvl in score:
    sec.close(BASE * lvl)

x = master[:, :N]
# the breath before the roof falls
a0, a1 = int((HIT - .5) * SR), int(HIT * SR)
f = int(.07 * SR)
x[:, a0:a0 + f] *= np.linspace(1, 0, f); x[:, a0 + f:a1] = 0

# small room reverb
ir_t = tt(1.5)
for c in range(2):
    ir = rng.standard_normal(len(ir_t)) * np.exp(-ir_t * 4.2)
    ir = sosfilt(butter(2, [250, 6000], 'bandpass', fs=SR, output='sos'), ir)
    ir /= np.sqrt(np.sum(ir ** 2))
    wet = oaconvolve(x[c], ir)[:N]
    wet[a0 + f:a1] *= .15
    x[c] = .86 * x[c] + .2 * wet
x = sosfilt(butter(2, 52, 'highpass', fs=SR, output='sos'), x, axis=1)
x = sosfilt(butter(1, 11000, 'lowpass', fs=SR, output='sos'), x, axis=1)

# ---------- ducking under the narration ----------
raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', VOICE, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout
v = np.frombuffer(raw, np.float32)[:N]
v = np.pad(v, (0, N - len(v)))
H = int(.02 * SR)
nf = N // H
rms = np.sqrt(np.mean(v[:nf * H].reshape(nf, H) ** 2, axis=1) + 1e-12)
speech = rms > np.percentile(rms, 95) * 0.09
voice_rms = float(np.sqrt(np.mean(rms[speech] ** 2)))
# look 120 ms ahead, then fast attack / slow release
want = np.maximum.reduce([np.roll(speech.astype(float), -k) for k in range(0, 7)])
g = np.zeros(nf); cur = 0.0
for i in range(nf):
    k = .35 if want[i] > cur else .055
    cur += (want[i] - cur) * k
    g[i] = cur
duck = np.interp(np.arange(N), np.arange(nf) * H + H / 2, g)

mono_rms = float(np.sqrt(np.mean(x ** 2)))
under = voice_rms * 10 ** (-16 / 20) / mono_rms      # music while he speaks
gap = voice_rms * 10 ** (-10 / 20) / mono_rms      # music in the pauses
ref = sosfilt(butter(2, 160, 'highpass', fs=SR, output='sos'), x, axis=1)
ref_rms = float(np.sqrt(np.mean(ref ** 2)))
under = voice_rms * 10 ** (-18 / 20) / ref_rms
gap = voice_rms * 10 ** (-12 / 20) / ref_rms
x *= gap + (under - gap) * duck
x[:, -int(1.6 * SR):] *= np.linspace(1, 0, int(1.6 * SR))
peak = float(np.abs(x).max())
if peak > .97:
    x *= .97 / peak
with wave.open('music.wav', 'wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((x.T * 32767).astype('<i2').tobytes())
db = lambda z: round(20 * np.log10(z + 1e-12), 1)
print('voice rms', db(voice_rms), 'dB | speech share', round(float(speech.mean()), 2), '| music peak', db(peak))
sm = np.sqrt(np.mean(x[:, :nf * H].reshape(2, nf, H) ** 2, axis=(0, 2)))
print('music under speech', db(np.sqrt(np.mean(sm[speech] ** 2))), '| in pauses', db(np.sqrt(np.mean(sm[~speech] ** 2))), '| hit at', round(HIT, 2))
for sec, _ in score:
    i, j = int(sec.a * 50), int(sec.b * 50)
    print(f'{sec.a:7.1f}-{sec.b:6.1f}  {db(np.sqrt(np.mean(sm[i:j] ** 2)))}')
