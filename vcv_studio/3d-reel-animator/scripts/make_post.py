"""Post kit: captions (PNG overlays, Devanagari shaped correctly), sound effects + music bed + narration mix,
and the ffmpeg finishing commands (2_finish.bat for Windows, finish.sh for Mac/Linux).
  python make_post.py <project>      (needs numpy, soundfile, pillow with raqm; project has timing.json, narration.wav, post.json)
post.json: {"fps":24, "cuts":[2.92,4.49], "sfx":[{"t":2.95,"kind":"flick"},...], "music":true}
kinds: whoosh, flick, clink, win, pop, mystery, rumble, crack, wind, riser, boom, tick.
Optional: "music": true | "pluck" | "tense" | false, "music_end" (seconds, music fades out for a twist), "music_gain",
"cap_y" (0..1 of height, default 0.72), "cap_size" (px, default 92),
"overlays": [{"kind":"pill","text":"PATHARGAON, MAHARASHTRA","dot":"#3ddc84","t0":0.2,"t1":2.8,"y":0.07},
             {"kind":"big","text":"1 / 1","color":"#ffffff","t0":19,"t1":21.7,"y":0.16,"size":120}],
"flash": [{"t":17.2,"dur":0.25,"color":"red"}]  (a quick colour flash, e.g. an impact), "loudness": -13 (LUFS)."""
import sys, os, json, numpy as np, soundfile as sf
from PIL import Image, ImageDraw, ImageFont, ImageFilter

P = sys.argv[1]; T = json.load(open(f'{P}/timing.json', encoding='utf-8'))
C = json.load(open(f'{P}/post.json', encoding='utf-8'))
W, H = 1080, 1920; SR = 48000; DUR = T['duration']
FONT = os.path.join(P, 'fonts', 'Mukta-ExtraBold.ttf')

# ---------- captions ----------
os.makedirs(f'{P}/captions', exist_ok=True)
chunks = [c for L in T['lines'] for c in L['caps']]
for i, c in enumerate(chunks):
    c['end'] = chunks[i + 1]['start'] if i + 1 < len(chunks) else DUR
font = ImageFont.truetype(FONT, C.get('cap_size', 92), layout_engine=ImageFont.Layout.RAQM)
cy = int(H * C.get('cap_y', 0.72))
HL = tuple(int(C.get('cap_hl', '#ffd23f')[k:k + 2], 16) for k in (1, 3, 5)) + (255,)
def _segs(text):          # "*word" or "*two words*" marks the keyword drawn in the highlight colour (refs: one coloured word per chunk)
    import re
    out = []
    for m in re.finditer(r'\*([^*]+)\*|\*(\S+)|([^*]+)', text):
        if m.group(1) or m.group(2): out.append((m.group(1) or m.group(2), True))
        else: out.append((m.group(3), False))
    return out
for i, c in enumerate(chunks):
    segs = _segs(c['text']); c['plain'] = ''.join(t for t, _ in segs)
    img = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    sh = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(sh)
    d.text((W // 2 + 4, cy + 7), c['plain'], font=font, fill=(0, 0, 0, 170), anchor='mm', stroke_width=8, stroke_fill=(0, 0, 0, 170))
    img = Image.alpha_composite(img, sh.filter(ImageFilter.GaussianBlur(7)))
    d = ImageDraw.Draw(img)
    if len(segs) == 1 and not segs[0][1]:
        d.text((W // 2, cy), c['plain'], font=font, fill=(255, 255, 255, 255), anchor='mm', stroke_width=6, stroke_fill=(22, 22, 28, 255))
    else:
        tw = d.textlength(c['plain'], font=font); x = W // 2 - tw / 2
        for txt, hl in segs:
            d.text((x, cy), txt, font=font, fill=HL if hl else (255, 255, 255, 255), anchor='lm', stroke_width=6, stroke_fill=(22, 22, 28, 255))
            x += d.textlength(txt, font=font)
    img.save(f'{P}/captions/c{i:02d}.png'); c['file'] = f'captions/c{i:02d}.png'

# ---------- overlays: location pills, name tags, big counters (motion-graphics layer) ----------
OVS = []
def _rgba(h, a=255):
    h = h.lstrip('#'); return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4)) + (a,)
_ov = []
for o in C.get('overlays', []):
    if o['kind'] == 'counter':      # counting number: {"kind":"counter","from":0,"to":5,"suffix":" मिनट","t0":..,"t1":..,"hold":..}
        n = int(abs(o['to'] - o['from'])) + 1; dur = (o['t1'] - o['t0']) * 0.6
        for k in range(n):
            v = o['from'] + (k if o['to'] >= o['from'] else -k)
            a0 = o['t0'] + dur * k / n; a1 = o['t0'] + dur * (k + 1) / n if k < n - 1 else o['t1']
            _ov.append(dict(o, kind='big', text=f"{o.get('prefix', '')}{v}{o.get('suffix', '')}", t0=a0, t1=a1,
                            color=o.get('color', '#ffffff') if k < n - 1 else o.get('final_color', o.get('color', '#ffd23f'))))
    else:
        _ov.append(o)
for i, o in enumerate(_ov):
    img = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(img); y = int(H * o.get('y', 0.07))
    if o['kind'] == 'pill':
        f = ImageFont.truetype(FONT, o.get('size', 40), layout_engine=ImageFont.Layout.RAQM)
        tw = d.textlength(o['text'], font=f); pad = 30; dot = 18; w = int(tw + pad * 2 + dot + 16); h = int(o.get('size', 40) * 1.55)
        x0 = (W - w) // 2; d.rounded_rectangle((x0, y - h // 2, x0 + w, y + h // 2), radius=h // 2, fill=(12, 14, 18, 170))
        cx = x0 + pad + dot // 2; d.ellipse((cx - dot // 2, y - dot // 2, cx + dot // 2, y + dot // 2), fill=_rgba(o.get('dot', '#3ddc84')))
        d.text((x0 + pad + dot + 16, y + 2), o['text'], font=f, fill=(255, 255, 255, 255), anchor='lm')
    elif o['kind'] == 'label':      # callout pinned to a 3D point: dot on the anchor, leader line, text box
        f = ImageFont.truetype(FONT, o.get('size', 54), layout_engine=ImageFont.Layout.RAQM)
        ax, ay = int(W * o['anchor'][0]), int(H * o['anchor'][1]); tx, ty = int(W * o['x']), int(H * o['y'])
        col = _rgba(o.get('color', '#ffd23f'))
        d.line((ax, ay, tx, ty), fill=col, width=6); d.ellipse((ax - 14, ay - 14, ax + 14, ay + 14), fill=col, outline=(20, 20, 26, 255), width=4)
        tw = d.textlength(o['text'], font=f); h = int(o.get('size', 54) * 1.5); pad = 26
        x0 = tx - tw / 2 - pad if o.get('align', 'c') == 'c' else (tx if o.get('align') == 'l' else tx - tw - 2 * pad)
        d.rounded_rectangle((x0, ty - h // 2, x0 + tw + 2 * pad, ty + h // 2), radius=18, fill=(14, 16, 22, 215), outline=col, width=4)
        d.text((x0 + pad, ty + 2), o['text'], font=f, fill=(255, 255, 255, 255), anchor='lm')
    elif o['kind'] == 'tag':        # small corner tag, e.g. ILLUSTRATIVE (honesty marker for simplified visuals)
        f = ImageFont.truetype(FONT, o.get('size', 30), layout_engine=ImageFont.Layout.RAQM)
        tw = d.textlength(o['text'], font=f); x0 = int(W * o.get('x', 0.05)); h = int(o.get('size', 30) * 1.6)
        d.rounded_rectangle((x0, y - h // 2, x0 + tw + 36, y + h // 2), radius=10, fill=(0, 0, 0, 140))
        d.text((x0 + 18, y + 1), o['text'], font=f, fill=(255, 255, 255, 230), anchor='lm')
    else:
        f = ImageFont.truetype(FONT, o.get('size', 120), layout_engine=ImageFont.Layout.RAQM)
        sh = Image.new('RGBA', (W, H), (0, 0, 0, 0)); ImageDraw.Draw(sh).text((W // 2 + 4, y + 8), o['text'], font=f, fill=(0, 0, 0, 160), anchor='mm', stroke_width=8, stroke_fill=(0, 0, 0, 160))
        img = Image.alpha_composite(img, sh.filter(ImageFilter.GaussianBlur(8))); d = ImageDraw.Draw(img)
        d.text((W // 2, y), o['text'], font=f, fill=_rgba(o.get('color', '#ffffff')), anchor='mm', stroke_width=5, stroke_fill=(20, 20, 26, 255))
    fn = f'captions/o{i:02d}.png'; img.save(f'{P}/{fn}'); OVS.append({'file': fn, 'start': o['t0'], 'end': o['t1']})

# ---------- sound ----------
t = lambda n: np.arange(n) / SR
def env(n, a=0.005, d=0.3):
    x = t(n); return np.minimum(1, x / a) * np.exp(-x / d)
rng = np.random.default_rng(3)
def whoosh():
    n = int(0.35 * SR); x = rng.standard_normal(n)
    # band sweep via moving-average of different widths
    out = np.zeros(n); seg = n // 8
    for k in range(8):
        w = 40 - k * 4; s = x[k * seg:(k + 1) * seg]; out[k * seg:(k + 1) * seg] = np.convolve(s, np.ones(w) / w, 'same')
    e = np.sin(np.linspace(0, np.pi, n)) ** 2; return out * e * 2.2
def tone(fs, dur, decay, amps):
    n = int(dur * SR); return sum(a * np.sin(2 * np.pi * f * t(n)) for f, a in zip(fs, amps)) * env(n, 0.002, decay)
def lowpass(x, k):
    return np.convolve(x, np.ones(k) / k, 'same')
def noise(d): return rng.standard_normal(int(d * SR))
def _mix2(a, b):
    m = max(len(a), len(b)); return np.pad(a, (0, m - len(a))) + np.pad(b, (0, m - len(b)))
SFX = {
    'rumble': lambda: (lambda x: lowpass(lowpass(x, 300), 200) * 9 * np.minimum(1, t(len(x)) / 0.4) * np.exp(-t(len(x)) / 1.4))(noise(2.6)),
    'crack': lambda: _mix2(noise(0.09) * np.exp(-t(int(0.09 * SR)) / 0.02), np.sin(2 * np.pi * 70 * t(int(0.6 * SR))) * env(int(0.6 * SR), 0.003, 0.18) * 0.9),
    'wind': lambda: (lambda x: lowpass(x, 60) * 3.0 * (0.6 + 0.4 * np.sin(2 * np.pi * 0.23 * t(len(x)) + 1.3)))(noise(30)),
    'riser': lambda: (lambda n: np.concatenate([lowpass(noise(0.12), 40 - k * 4) for k in range(10)])[:n] * np.linspace(0.1, 1, n) ** 2 * 1.8)(int(1.2 * SR)),
    'boom': lambda: (lambda n: np.sin(2 * np.pi * (55 - 25 * t(n)) * t(n)) * env(n, 0.004, 0.5) + lowpass(noise(n / SR), 40) * env(n, 0.002, 0.12) * 2)(int(1.4 * SR)),
    'tick': lambda: tone([1800, 3600], 0.06, 0.015, [0.4, 0.15]),
    'whoosh': whoosh,
    'flick': lambda: tone([2400, 3900, 6100], 0.5, 0.12, [0.5, 0.3, 0.15]),
    'clink': lambda: tone([3100, 4700, 7300, 1900], 0.7, 0.18, [0.45, 0.3, 0.15, 0.2]),
    'win': lambda: np.concatenate([tone([f, f * 2], 0.16, 0.12, [0.35, 0.12]) for f in (784, 988, 1175, 1568)] + [tone([1568, 3136], 0.5, 0.25, [0.35, 0.1])]),
    'pop': lambda: tone([520, 1040], 0.15, 0.05, [0.6, 0.2]),
    # mystery: low swelling drone + soft shimmer (for a twist / "but there's a catch")
    'mystery': lambda: (lambda n: (0.55 * np.sin(2 * np.pi * 55 * t(n)) + 0.3 * np.sin(2 * np.pi * 82.4 * t(n))
                                   + 0.08 * np.sin(2 * np.pi * 1318 * t(n)) * (0.5 + 0.5 * np.sin(2 * np.pi * 6 * t(n))))
                        * np.minimum(1, t(n) / 0.6) * np.minimum(1, (n / SR - t(n)) / 0.8))(int(3.2 * SR)),
}
n = int(DUR * SR) + SR
fx = np.zeros(n)
def add(buf, x, at, g=1.0):
    i = int(at * SR); j = min(len(buf), i + len(x)); buf[i:j] += x[:j - i] * g
for cut in C.get('cuts', []): add(fx, SFX['whoosh'](), max(0, cut - 0.15), 0.35)
for e in C.get('sfx', []):
    if e['kind'] in SFX: add(fx, SFX[e['kind']](), e['t'], e.get('gain', 0.6))   # v2-only kinds are mixed by sound2
mus = np.zeros(n)
MS = C.get('music', True)
if MS == 'tense':                   # low drone + heartbeat pulse + high shimmer, lifts to a major chord at music_lift
    nn = n; drone = 0.5 * np.sin(2 * np.pi * 55 * t(nn)) + 0.25 * np.sin(2 * np.pi * 82.4 * t(nn)) + 0.12 * np.sin(2 * np.pi * 110.5 * t(nn))
    mus += drone * (0.7 + 0.3 * np.sin(2 * np.pi * 0.25 * t(nn))); beat = 60 / 84; at = 0.0
    while at < DUR + 0.5:
        add(mus, tone([52, 104], 0.3, 0.09, [1.4, 0.3]), at, 1.0); add(mus, tone([48, 96], 0.3, 0.08, [1.0, 0.2]), at + 0.24, 1.0); at += beat
    ml = C.get('music_lift')
    if ml:
        i = int(ml * SR); mus[i:] *= 0.35; m = len(mus) - i
        mus[i:] += sum(a * np.sin(2 * np.pi * f * t(m)) for f, a in ((130.8, .45), (164.8, .35), (196, .35), (261.6, .25), (329.6, .15))) * np.minimum(1, t(m) / 0.8)
elif MS:          # light plucked bed, 104 bpm, I-V-vi-IV in C
    beat = 60 / 104; chords = [(261.6, 329.6, 392), (196, 246.9, 293.7), (220, 261.6, 329.6), (174.6, 220, 261.6)]
    k = 0; at = 0.0
    while at < DUR + 0.5:
        ch = chords[(k // 8) % 4]; f = ch[k % 3] * (2 if k % 4 == 3 else 1)
        add(mus, tone([f, f * 2], 0.5, 0.16, [0.5, 0.12]), at, 1.0)
        if k % 4 == 0: add(mus, tone([ch[0] / 2], 0.6, 0.3, [0.6]), at, 1.0)
        k += 1; at += beat / 2
nar, sr0 = sf.read(f'{P}/narration.wav')
if nar.ndim > 1: nar = nar.mean(1)
nar = np.interp(np.arange(int(len(nar) * SR / sr0)) / SR, np.arange(len(nar)) / sr0, nar)
voice = np.zeros(n); voice[:len(nar)] = nar
me = C.get('music_end')
if me:
    i = int(me * SR); f_ = int(0.35 * SR); mus[i:i + f_] *= np.linspace(1, 0, f_)[:len(mus[i:i + f_])]; mus[i + f_:] = 0
venv = np.convolve(np.abs(voice), np.ones(int(0.25 * SR)) / int(0.25 * SR), 'same'); duck = 1 - 0.45 * np.clip(venv / (np.percentile(venv, 90) + 1e-6), 0, 1)
mix = voice * 1.0 + fx * 0.5 + mus * C.get('music_gain', 0.09) * duck
fade = int(0.4 * SR); mix[int(DUR * SR) - fade:int(DUR * SR)] *= np.linspace(1, 0, fade); mix = mix[:int(DUR * SR)]
mix = mix / max(1e-6, np.abs(mix).max()) * 0.92
sf.write(f'{P}/audio_mix.wav', np.stack([mix, mix], 1).astype(np.float32), SR, subtype='PCM_16')

# ---------- ffmpeg finishing ----------
fps = C.get('fps', 24)
inputs = ['-framerate', str(fps), '-start_number', '1', '-i', 'frames/%04d.png', '-i', 'audio_mix.wav']
ALL = chunks + OVS
for c in ALL: inputs += ['-i', c['file']]
G = dict({'bloom': 0.55, 'contrast': 1.0, 'saturation': 1.0, 'brightness': 0.0, 'gamma': 1.0, 'vignette': 'PI/6'}, **C.get('grade', {}))
fc = (f"[0:v]scale=1080:1920:flags=lanczos,format=gbrp,split[a][b];"
      f"[b]curves=all='0/0 0.72/0 1/1',gblur=sigma=28[g];[a][g]blend=all_mode=screen:all_opacity={G['bloom']},"
      f"eq=contrast={G['contrast']}:saturation={G['saturation']}:brightness={G['brightness']}:gamma={G['gamma']},"
      f"vignette=angle={G['vignette']},format=yuv420p[v0]")   # grade: see config/studio.json "grade" (reference-matched)
for i, c in enumerate(ALL):
    fc += f";[v{i}][{i + 2}:v]overlay=0:0:enable='between(t,{c['start']:.3f},{c['end'] - 0.001:.3f})'[v{i + 1}]"
last = f'v{len(ALL)}'
for j, fl in enumerate(C.get('flash', [])):
    fc += f";[{last}]drawbox=x=0:y=0:w=iw:h=ih:color={fl.get('color', 'white')}@{fl.get('alpha', 0.35)}:t=fill:enable='between(t,{fl['t']:.3f},{fl['t'] + fl.get('dur', 0.2):.3f})'[fl{j}]"; last = f'fl{j}'
fc += f";[1:a]loudnorm=I={C.get('loudness', -13)}:TP=-1.0:LRA=7[aout]"
out = ['-map', f'[{last}]', '-map', '[aout]', '-c:v', 'libx264', '-preset', 'slow', '-crf', '18', '-pix_fmt', 'yuv420p',
       '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', 'final.mp4']
def q(a): return f'"{a}"' if any(ch in a for ch in ' %;[]\'') else a
win_args = [a.replace('%', '%%') for a in inputs]
bat = ('@echo off\r\ncd /d "%~dp0"\r\necho Final video bana raha hoon...\r\n'
       f'ffmpeg -y {" ".join(q(a) for a in win_args)} -filter_complex "{fc}" {" ".join(out)}\r\n'
       'if errorlevel 1 (echo. & echo GALTI: ffmpeg nahi chala. README dekho. & pause & exit /b 1)\r\n'
       'echo. & echo HO GAYA: final.mp4 ban gaya. & pause\r\n')
open(f'{P}/2_finish.bat', 'w', newline='').write(bat)
sh = '#!/bin/sh\ncd "$(dirname "$0")"\n' + f'ffmpeg -y {" ".join(q(a) for a in inputs)} -filter_complex "{fc}" {" ".join(out)}\n'
json.dump(['ffmpeg', '-y'] + inputs + ['-filter_complex', fc] + out, open(f'{P}/finish_cmd.json', 'w', encoding='utf-8'), ensure_ascii=False)   # argv for pipeline.py
open(f'{P}/finish.sh', 'w').write(sh); os.chmod(f'{P}/finish.sh', 0o755)
json.dump(chunks, open(f'{P}/captions/captions.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
json.dump(OVS, open(f'{P}/captions/overlays.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)   # pills / counters for the 3D build
print('captions', len(chunks), 'audio', round(DUR, 2), 's')
if C.get('sound', 'v2') == 'v2':     # the reference-matched mix replaces the v1 mix above
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import sound2; sound2.mix(P, C, T)
