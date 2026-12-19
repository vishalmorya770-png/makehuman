"""Shared helpers (same logic as scripts/voice2.py, without importing Kokoro): pause tightening, syllable weight,
caption chunk timing snapped to real pauses, mouth-open envelope for lip sync."""
import re, numpy as np


def tighten(a, sr, keep=0.14, longer=0.2):
    """shorten pauses inside a line to ~140 ms (reference reels: 160-200 ms pauses, no dead air)"""
    hop = sr // 100
    e = np.array([np.sqrt(np.mean(a[i:i + hop] ** 2)) for i in range(0, len(a), hop)])
    if not len(e): return a
    q = e < np.median(e) * 0.12
    out = []; i = 0; n = len(e)
    while i < n:
        j = i
        while j < n and q[j] == q[i]: j += 1
        seg = a[i * hop:j * hop]
        if q[i] and (j - i) / 100 > longer and i > 0 and j < n:
            k = int(keep * sr)
            seg = np.concatenate([seg[:k // 2] * np.linspace(1, 0, k // 2), seg[-k // 2:] * np.linspace(0, 1, k // 2)])
        out.append(seg); i = j
    return np.concatenate(out).astype(np.float32)


def syl(text):
    text = text.replace('*', '')
    n = len(re.findall(r'[\u0905-\u0914\u0915-\u0939\u0958-\u095F]', text)) + len(re.findall(r'[aeiouAEIOU]', text))
    return max(1, n)


def trim(x, sr, thr=0.01, pre=0.02, post=0.06):
    j = np.where(np.abs(x) > thr * max(1e-6, np.abs(x).max()))[0]
    return x[max(0, j[0] - int(pre * sr)): j[-1] + int(post * sr)] if len(j) else x


def longest_silence(x, sr):
    hop = sr // 100
    e = np.array([np.sqrt(np.mean(x[i:i + hop] ** 2)) for i in range(0, len(x), hop)])
    if not len(e): return 0.0
    q = e < max(1e-5, np.percentile(e, 90) * 0.03); run = best = 0
    for v in q:
        run = run + 1 if v else 0; best = max(best, run)
    return best / 100


def chunk_starts(a, caps, sr):
    d = len(a) / sr; w = [syl(c) for c in caps]; tot = sum(w); hop = sr // 100
    e = np.array([np.sqrt(np.mean(a[i:i + hop] ** 2)) for i in range(0, len(a), hop)]); thr = np.median(e) * 0.25
    out = [0.0]; acc = 0.0
    for k in range(1, len(caps)):
        acc += d * w[k - 1] / tot; win = 0.4 if re.search(r'[,।?!….]\s*$', caps[k - 1].replace('*', '')) else 0.15
        i0, i1 = int(max(out[-1] + 0.1, acc - win) * 100), int(min(d - 0.05, acc + win) * 100)
        if i1 > i0:
            seg = e[i0:i1]; j = int(np.argmin(seg))
            low = np.where(seg < max(thr, seg[j] * 1.5))[0]
            if len(low):
                g = int(acc * 100) - i0; j = low[np.argmin(np.abs(low - g))]; run_end = j
                while run_end + 1 < len(seg) and seg[run_end + 1] < max(thr, seg[j] * 1.5): run_end += 1
                acc = (i0 + run_end) / 100 - 0.02
        out.append(round(max(out[-1] + 0.1, acc), 3))
    return out


def mouth(a, sr, fps):
    hop = sr // fps
    env = np.array([np.sqrt(np.mean(a[i:i + hop] ** 2)) for i in range(0, len(a), hop)])
    env = np.clip(env / (np.percentile(env, 95) + 1e-6), 0, 1)
    return [round(float(v), 2) for v in env]


def split_text(text, max_chars=170):
    """sentences first (। ? ! .), then commas, so each generation stays well under the model's ~40 s limit"""
    parts = [p.strip() for p in re.split(r'(?<=[।?!.])\s+', text.strip()) if p.strip()]
    out = []
    for p in parts:
        while len(p) > max_chars:
            cut = max(p.rfind(',', 0, max_chars), p.rfind(' ', 0, max_chars))
            if cut < 20: cut = max_chars
            out.append(p[:cut + 1].strip()); p = p[cut + 1:].strip()
        if p: out.append(p)
    return out
