"""Voice bank: say(text, voice_name) -> float32 mono at 48 kHz.
Free and local: Kokoro Hindi voices (blended) + ffmpeg rubberband pitch + EQ/compression.
CLI: python voicebank.py OUT_DIR            -> one test clip per voice + all_voices_demo.wav
     python voicebank.py OUT_DIR NAME "text" -> one clip"""
import os, sys, json, subprocess, tempfile, numpy as np, soundfile as sf
from kokoro_onnx import Kokoro
HERE = os.path.dirname(os.path.abspath(__file__))
VOICES = json.load(open(os.path.join(HERE, 'voices.json'), encoding='utf-8'))
KD = os.environ.get('KOKORO_DIR', os.path.expanduser('~/kokoro'))
FFMPEG = os.environ.get('FFMPEG', 'ffmpeg')
SR = 48000
_k = None
def kokoro():
    global _k
    if _k is None:
        _k = Kokoro(os.path.join(KD, 'kokoro-v1.0.onnx'), os.path.join(KD, 'voices-v1.0.bin'))
    return _k
FX = {
 'none': '',
 'warm': 'highpass=f=70,equalizer=f=220:t=q:w=1:g=1.5,equalizer=f=3200:t=q:w=1.2:g=2,acompressor=threshold=-20dB:ratio=3:attack=8:release=120:makeup=2',
 'old': 'highpass=f=80,equalizer=f=300:t=q:w=1:g=2,lowpass=f=7500,acompressor=threshold=-20dB:ratio=3:attack=10:release=150:makeup=2',
 'narrator': 'highpass=f=45,lowshelf=f=140:g=5,equalizer=f=450:t=q:w=1.2:g=-2,equalizer=f=2800:t=q:w=1:g=2.5,'
             'acompressor=threshold=-24dB:ratio=4:attack=5:release=150:makeup=3,aecho=0.8:0.6:24|41:0.10|0.06',
}
def style(v):
    k = kokoro(); return sum(w * k.get_voice_style(n) for n, w in v['mix'].items()).astype(np.float32)
def say(text, name, speed_mul=1.0):
    v = VOICES[name]
    a, sr = kokoro().create(text, voice=style(v), speed=v['speed'] * speed_mul, lang='hi')
    a = np.asarray(a, np.float32)
    with tempfile.TemporaryDirectory() as d:
        i, o = os.path.join(d, 'i.wav'), os.path.join(d, 'o.wav'); sf.write(i, a, sr)
        flt = [f'aresample={SR}']
        if abs(v['pitch']) > 0.01:
            flt.append(f"rubberband=pitch={2 ** (v['pitch'] / 12):.5f}:formant={v['formant']}:transients=smooth")
        if FX.get(v['fx']): flt.append(FX[v['fx']])
        subprocess.run([FFMPEG, '-y', '-v', 'error', '-i', i, '-af', ','.join(flt), '-ac', '1', o], check=True)
        x, _ = sf.read(o, dtype='float32')
    j = np.where(np.abs(x) > 0.01)[0]
    if len(j): x = x[max(0, j[0] - 480): j[-1] + 1400]
    return x / max(1e-6, np.abs(x).max()) * 0.89
TEST = {
 'female': 'नमस्ते, मैं {n} हूँ। ये मेरी आवाज़ का सैंपल है, कैसी लगी?',
 'male': 'नमस्ते, मैं {n} हूँ। ये मेरी आवाज़ का सैंपल है, कैसी लगी?',
 'bhairav': 'तीन सौ फ़ीट ऊपर, एक चट्टान पर। और फिर, जो हुआ, उसने सबको हिला दिया।',
}
NAMES_HI = {'ananya': 'अनन्या', 'meera': 'मीरा', 'kavya': 'काव्या', 'sunita': 'सुनीता', 'arjun': 'अर्जुन', 'rohan': 'रोहन', 'kabir': 'कबीर', 'dada': 'दादा जी'}
if __name__ == '__main__':
    out = sys.argv[1]; os.makedirs(out, exist_ok=True)
    if len(sys.argv) > 3:
        sf.write(os.path.join(out, sys.argv[2] + '.wav'), say(sys.argv[3], sys.argv[2]), SR); sys.exit()
    allx = []
    for n, v in VOICES.items():
        if n.startswith('_'): continue
        t = TEST['bhairav'] if n == 'bhairav' else TEST[v['gender']].format(n=NAMES_HI.get(n, n))
        x = say(t, n); sf.write(os.path.join(out, f'{n}.wav'), x, SR); allx += [x, np.zeros(int(.6 * SR), np.float32)]
        print(n, f'{len(x)/SR:.2f}s')
    sf.write(os.path.join(out, 'all_voices_demo.wav'), np.concatenate(allx), SR)
