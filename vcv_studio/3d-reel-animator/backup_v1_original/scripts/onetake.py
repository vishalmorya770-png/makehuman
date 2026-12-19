"""One-take narration: the whole script is spoken in ONE synthesis pass with one voice, then split into lines at the
pauses nearest to where each line should end, and each line into 1-3 word Devanagari subtitle chunks.
  python onetake.py <proj>    (script.json: {"voice","speed","lead","tail","lines":[str,...]})
-> narration.wav (48 kHz), timing.json (same shape as voice2.py: lines[].start/end/caps[])"""
import sys, os, json, re, numpy as np, soundfile as sf
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from voicebank import say, SR
P = sys.argv[1]; S = json.load(open(f'{P}/script.json', encoding='utf-8'))
lines = S['lines']; a = say(' '.join(lines), S.get('voice', 'arjun'), S.get('speed', 1.0))
# silence map (20 ms hops)
hop = SR // 50; env = np.array([np.sqrt(np.mean(a[i:i + hop] ** 2)) for i in range(0, len(a) - hop, hop)])
quiet = env < max(env.max() * 0.03, 1e-4)
gaps = []; i = 0
while i < len(quiet):
    if quiet[i]:
        j = i
        while j < len(quiet) and quiet[j]: j += 1
        if j - i >= 5: gaps.append(((i + j) / 2 * hop / SR, (j - i) * hop / SR, i * hop / SR, j * hop / SR))
        i = j
    else: i += 1
dur = len(a) / SR
# where each line should end: measure each line alone (measurement only, the audio used is the one take)
d = [len(say(l, S.get('voice', 'arjun'), S.get('speed', 1.0))) / SR for l in lines]; sc = dur / sum(d)
# global alignment (dynamic programming): pick one pause per line end so every line's length best matches its solo length
G = [g for g in gaps if g[1] >= 0.12]; N = len(lines); E = [x * sc for x in d]
INF = 1e9; best = {}
def seg(t0, t1, k): return (t1 - t0 - E[k]) ** 2
for j, g in enumerate(G): best[(0, j)] = (seg(0.0, g[2], 0) - 0.8 * min(g[1], 0.5), None)
for k in range(1, N - 1):
    for j, g in enumerate(G):
        opts = [(best[(k - 1, i)][0] + seg(G[i][3], g[2], k) - 0.8 * min(g[1], 0.5), i) for i in range(j) if (k - 1, i) in best]
        if opts: best[(k, j)] = min(opts)
fin = min((best[(N - 2, j)][0] + seg(G[j][3], dur, N - 1), j) for j in range(len(G)) if (N - 2, j) in best)
idx = [fin[1]]
for k in range(N - 2, 0, -1): idx.append(best[(k, idx[-1])][1])
bounds = [G[j] for j in reversed(idx)]
lead, tail = S.get('lead', 0.3), S.get('tail', 0.6)
x = np.concatenate([np.zeros(int(lead * SR), np.float32), a, np.zeros(int(tail * SR), np.float32)])
sf.write(f'{P}/narration.wav', x, SR)
starts = [0.0] + [g[3] for g in bounds]; ends = [g[2] for g in bounds] + [dur]
def chunks(t, n=3, mx=18):
    ws = t.split(); out = []; cur = []
    for wd in ws:
        if cur and (len(cur) >= n or len(' '.join(cur + [wd])) > mx): out.append(' '.join(cur)); cur = []
        cur.append(wd)
        if wd.endswith(('।', '!', '?', ',', '...', '…')) and len(cur) >= 1: out.append(' '.join(cur)); cur = []
    if cur: out.append(' '.join(cur))
    return [c.replace('...', '…') for c in out]
T = {'lines': []}
for l, s0, e0 in zip(lines, starts, ends):
    s0 += lead; e0 += lead; cs = chunks(l); cw = [max(1, len(re.sub(r'\s', '', c))) for c in cs]; ct = sum(cw); t = s0; caps = []
    for c, n in zip(cs, cw): caps.append({'text': c, 'start': round(t, 3)}); t += (e0 - s0) * n / ct
    T['lines'].append({'voice': S.get('voice'), 'text': l, 'start': round(s0, 3), 'end': round(e0, 3), 'caps': caps})
T['duration'] = round(len(x) / SR, 3)
json.dump(T, open(f'{P}/timing.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('duration', T['duration']); [print(L['start'], L['end'], [c['text'] for c in L['caps']]) for L in T['lines']]
