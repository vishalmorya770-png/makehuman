"""voice + effects + music -> mix.m4a at -14 LUFS with a look-ahead limiter (true peak under -1 dB)."""
import subprocess, re, os
import numpy as np
from scipy.signal import resample_poly
from scipy.ndimage import minimum_filter1d, uniform_filter1d
AUDIO='/mnt/project-files/film03-kaala-chashma/sound/narration.mp3';HERE='/tmp/k/snd'
os.chdir(HERE); SR = 48000; B = 48                       # 1 ms blocks
def load(path, ch):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', path, '-ac', str(ch), '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).reshape(-1, ch).T
def loud(args, data=None):
    r = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', *args, '-af', 'ebur128=peak=true', '-f', 'null', '-'], input=data, capture_output=True).stderr.decode()
    r = r[r.rindex('Summary:'):]
    return float(re.search(r'I:\s+(-?[\d.]+)', r)[1]), float(re.search(r'Peak:\s+(-?[\d.]+)', r)[1])
RAW = ['-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', '-']
v, s, m = load(AUDIO, 1)[0], load('sfx.wav', 1)[0], load('music.wav', 2)
n = v.shape[0]; fit = lambda x: np.pad(x, [(0, 0)] * (x.ndim - 1) + [(0, max(0, n - x.shape[-1]))])[..., :n]
x = fit(m) + v + .7 * fit(s)
nb = -(-n // B); pk = np.zeros(nb)
for a in range(0, n, SR * 20):                           # true peak of every block (4x oversampled)
    y = np.abs(resample_poly(x[:, a:a + SR * 20], 4, 1, axis=1)).max(0)
    y = np.pad(y, (0, -len(y) % (4 * B))).reshape(-1, 4 * B).max(1); pk[a // B:a // B + len(y)] = y
def limited(gain_db, ceil=10 ** (-2.2 / 20)):
    k = 10 ** (gain_db / 20); g = np.minimum(1, ceil / np.maximum(pk * k, 1e-9))
    g = uniform_filter1d(minimum_filter1d(g, 41), 31)    # look ahead 5 ms and more, smooth release
    return (x * k * np.interp(np.arange(n), np.arange(nb) * B + B / 2, g)).astype(np.float32), g
gain = -15 - loud(RAW, x.astype(np.float32).T.tobytes())[0]
for _ in range(4):
    y, g = limited(gain); data = y.T.tobytes(); i, p = loud(RAW, data)
    print(f'gain {gain:.2f} dB -> {i} LUFS, true peak {p} dB, limiter busy {100 * np.mean(g < .97):.1f}% of the time, most {20 * np.log10(g.min()):.1f} dB', flush=True)
    if abs(i + 15) < .25: break
    gain += -15 - i
subprocess.run(['ffmpeg', '-v', 'error', '-y', *RAW, '-c:a', 'aac', '-b:a', '256k', 'mix.m4a'], input=data, check=True)
print('mix.m4a: %.1f LUFS, true peak %.1f dB' % loud(['-i', 'mix.m4a']))
