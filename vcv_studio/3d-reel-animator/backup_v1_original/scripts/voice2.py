"""script.json -> narration.wav (48 kHz) + timing.json + lipsync.json, using the voice bank (voices.json).
Each line: {"voice": "bhairav", "text": "Devanagari for the voice", "caps": ["Roman or Hindi caption chunks"], "gap": 0.2}
lipsync.json: per-frame mouth openness 0..1 (24 fps) for every line, keyed by line index, so a character's mouth follows the voice."""
import sys, os, json, re, numpy as np, soundfile as sf
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from voicebank import say, SR


def tighten(a, keep=0.14, longer=0.2):
    """shorten pauses inside a line (refs: ~4.5-5.5 syllable peaks/s, pauses ~160-200 ms; Kokoro leaves 250-400 ms at commas)"""
    hop = SR // 100; e = np.array([np.sqrt(np.mean(a[i:i + hop] ** 2)) for i in range(0, len(a), hop)]); q = e < np.median(e) * 0.12
    out = []; i = 0; n = len(e)
    while i < n:
        j = i
        while j < n and q[j] == q[i]: j += 1
        seg = a[i * hop:j * hop]
        if q[i] and (j - i) / 100 > longer and i > 0 and j < n:
            k = int(keep * SR); seg = np.concatenate([seg[:k // 2] * np.linspace(1, 0, k // 2), seg[-k // 2:] * np.linspace(0, 1, k // 2)])
        out.append(seg); i = j
    return np.concatenate(out).astype(np.float32)
def syl(text):            # syllable-ish weight: Devanagari consonants + independent vowels (+ Latin vowels), markers ignored
    text = text.replace('*', '')
    n = len(re.findall(r'[\u0905-\u0914\u0915-\u0939\u0958-\u095F]', text)) + len(re.findall(r'[aeiouAEIOU]', text))
    return max(1, n)
def chunk_starts(a, caps):
    """start time of each caption chunk inside one spoken line: syllable-proportional guess, then snapped to the
    nearest real pause in the audio (wide window after punctuation, narrow between words)."""
    d = len(a) / SR; w = [syl(c) for c in caps]; tot = sum(w); hop = SR // 100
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
proj = sys.argv[1]; S = json.load(open(f'{proj}/script.json', encoding='utf-8')); FPS = S.get('fps', 24)
out = [np.zeros(int(S['lead'] * SR), np.float32)]; t = S['lead']; T = {'lines': []}; LS = {}
for idx, L in enumerate(S['lines']):
    a = say(L['text'], L.get('voice', S.get('voice', 'bhairav')), L.get('speed', S.get('speed', 1.0))) * L.get('vol', 1.0)
    if S.get('tighten', True): a = tighten(a)
    d = len(a) / SR; caps = L['caps']; cs = [{'text': c, 'start': round(t + b, 3)} for c, b in zip(caps, chunk_starts(a, caps))]
    T['lines'].append({'voice': L.get('voice', S.get('voice')), 'text': L['text'], 'start': round(t, 3), 'end': round(t + d, 3), 'caps': cs})
    hop = SR // FPS; env = np.array([np.sqrt(np.mean(a[i:i + hop] ** 2)) for i in range(0, len(a), hop)])
    env = np.clip(env / (np.percentile(env, 95) + 1e-6), 0, 1)
    LS[idx] = {'start_frame': int(round(t * FPS)) + 1, 'open': [round(float(v), 2) for v in env]}
    gap = L.get('gap', S['gap']); out += [a, np.zeros(int(gap * SR), np.float32)]; t += d + gap
out.append(np.zeros(int(S['tail'] * SR), np.float32)); x = np.concatenate(out)
sf.write(f'{proj}/narration.wav', x, SR); T['duration'] = round(len(x) / SR, 3)
json.dump(T, open(f'{proj}/timing.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
json.dump(LS, open(f'{proj}/lipsync.json', 'w'))
for L in T['lines']: print(f"{L['start']:6.2f}-{L['end']:6.2f} {L['voice']:8s} {L['text']}")
print('duration', T['duration'])
