"""Voice conversion with kNN-VC (Baas, van Niekerk, Kamper 2023, MIT): makes any speech sound like a target speaker by
replacing each 20 ms WavLM-Large frame (layer 6) with the mean of its k nearest frames from the target's own recordings,
then a HiFi-GAN vocoder turns the frames back into audio (16 kHz). Language-independent, no training.
Used where Chatterbox can't be downloaded: Hindi TTS (Kokoro/Piper) gives the words, kNN-VC gives the voice.
Weights (GitHub releases of bshall/knn-vc, tag v0.1): WavLM-Large.pt (1.26 GB), g_02500000.pt (66 MB). WavLM code: s3prl.
Pitch-aware matching (match(pitch=...)) keeps intonation; needs pyworld (+ setuptools<80 for its import).
Quality grows with the amount of clean target speech (paper: ~5 min good, 1 min usable). Loaded with weights_only=True.

python knnvc_convert.py --target-dir DIR_WITH_CLEAN_TARGET_WAVS --src tts.wav --out out.wav [--k 4] [--weights DIR]"""
import os, glob, argparse, numpy as np, soundfile as sf, torch, torch.nn as nn, torch.nn.functional as F

SR = 16000
LAYER = 6


def _wn(g, v):
    return g * v / torch.linalg.vector_norm(v, dim=list(range(1, v.dim())), keepdim=True)   # weight_norm, dim=0


class ResBlock(nn.Module):
    def __init__(s, ch, k, d=(1, 3, 5)):
        super().__init__()
        s.convs1 = nn.ModuleList([nn.Conv1d(ch, ch, k, 1, dilation=x, padding=(k * x - x) // 2) for x in d])
        s.convs2 = nn.ModuleList([nn.Conv1d(ch, ch, k, 1, dilation=1, padding=(k - 1) // 2) for _ in d])

    def forward(s, x):
        for c1, c2 in zip(s.convs1, s.convs2):
            x = x + c2(F.leaky_relu(c1(F.leaky_relu(x, 0.1)), 0.1))
        return x


class Vocoder(nn.Module):
    """HiFi-GAN V1 on WavLM features: 1024 -> 512, upsample 10*8*2*2 = 320 (20 ms hop at 16 kHz)"""
    def __init__(s):
        super().__init__()
        rates, ks, ch = [10, 8, 2, 2], [20, 16, 4, 4], 512
        s.lin_pre = nn.Linear(1024, ch); s.conv_pre = nn.Conv1d(ch, ch, 7, 1, padding=3)
        s.ups = nn.ModuleList([nn.ConvTranspose1d(ch // 2 ** i, ch // 2 ** (i + 1), k, u, padding=(k - u) // 2)
                               for i, (u, k) in enumerate(zip(rates, ks))])
        s.resblocks = nn.ModuleList([ResBlock(ch // 2 ** (i + 1), k) for i in range(4) for k in (3, 7, 11)])
        s.conv_post = nn.Conv1d(ch // 16, 1, 7, 1, padding=3)

    def forward(s, x):                     # x (B, T, 1024)
        x = s.conv_pre(s.lin_pre(x).transpose(1, 2))
        for i, up in enumerate(s.ups):
            x = up(F.leaky_relu(x, 0.1))
            x = sum(s.resblocks[i * 3 + j](x) for j in range(3)) / 3
        return torch.tanh(s.conv_post(F.leaky_relu(x)))


class _T:                                    # tensor placeholder until the raw storages are read
    def __init__(s, key, off, size, stride): s.key, s.off, s.size, s.stride = key, off, tuple(size), tuple(stride)


def safe_legacy_load(path):
    """Read an old (pre-1.6, non-zip) torch checkpoint WITHOUT running any code from it: a whitelisting unpickler that
    only rebuilds tensors and plain dicts. Anything else in the file raises an error (unlike torch.load(weights_only=False))."""
    import pickle, collections
    DT = {'FloatStorage': torch.float32, 'DoubleStorage': torch.float64, 'HalfStorage': torch.float16,
          'LongStorage': torch.int64, 'IntStorage': torch.int32}
    def rebuild(key, off, size, stride, *a): return _T(key, off, size, stride)
    def param(t, *a): return t
    ALLOWED = {('collections', 'OrderedDict'): collections.OrderedDict,
               ('torch._utils', '_rebuild_tensor_v2'): rebuild, ('torch._utils', '_rebuild_parameter'): param}
    meta = {}

    class U(pickle.Unpickler):
        def find_class(self, mod, name):
            if (mod, name) in ALLOWED: return ALLOWED[(mod, name)]
            if mod == 'torch' and name in DT: return name
            raise pickle.UnpicklingError(f'blocked: {mod}.{name}')

        def persistent_load(self, pid):            # ('storage', type, key, location, numel[, view])
            if not (isinstance(pid, tuple) and pid[0] == 'storage' and pid[1] in DT): raise pickle.UnpicklingError('bad pid')
            meta[str(pid[2])] = DT[pid[1]]; return str(pid[2])

    with open(path, 'rb') as f:
        for _ in range(3): U(f).load()             # magic number, protocol version, sys info (plain values)
        res = U(f).load()
        keys = U(f).load()
        data = {}
        for k in keys:
            dt = meta[str(k)]; n = int.from_bytes(f.read(8), 'little', signed=True)
            el = torch.tensor([], dtype=dt).element_size()
            data[str(k)] = torch.frombuffer(bytearray(f.read(n * el)), dtype=dt) if n else torch.empty(0, dtype=dt)

    def fix(o):
        if isinstance(o, _T): return torch.as_strided(data[o.key], o.size, o.stride, o.off).clone()
        if isinstance(o, dict): return {k: fix(v) for k, v in o.items()}
        return o
    return fix(res)


def load_vocoder(path):
    try:
        sd = torch.load(path, map_location='cpu', weights_only=True)['generator']
    except Exception:
        sd = safe_legacy_load(path)['generator']
    out = {}
    for k, v in sd.items():
        if k.endswith('weight_g'): continue
        if k.endswith('weight_v'): out[k[:-2]] = _wn(sd[k[:-1] + 'g'], v)
        else: out[k] = v
    m = Vocoder(); m.load_state_dict(out); return m.eval()


def load_wavlm(path):
    from s3prl.upstream.wavlm.WavLM import WavLM, WavLMConfig
    c = torch.load(path, map_location='cpu', weights_only=True)
    m = WavLM(WavLMConfig(c['cfg'])); m.load_state_dict(c['model']); return m.eval()


class KNNVC:
    def __init__(s, weights_dir, threads=None):
        if threads: torch.set_num_threads(threads)
        s.wavlm = load_wavlm(os.path.join(weights_dir, 'WavLM-Large.pt'))
        voc = [p for p in ('prematched_g_02500000.pt', 'g_02500000.pt', 'v0.1-g_02500000.pt')
               if os.path.exists(os.path.join(weights_dir, p))][0]
        s.voc = load_vocoder(os.path.join(weights_dir, voc))

    @torch.inference_mode()
    def feats(s, wav):
        out = []
        for i in range(0, len(wav), SR * 20):                  # 20 s blocks keep memory low on CPU
            x = torch.from_numpy(np.ascontiguousarray(wav[i:i + SR * 20], np.float32))[None]
            if x.shape[1] < 800: continue
            out.append(s.wavlm.extract_features(x, output_layer=LAYER, ret_layer_results=False)[0][0])
        return torch.cat(out)

    @torch.inference_mode()
    def match(s, q, m, k=4, pitch=None, lam=0.015, vpen=0.15):
        """pitch=(want_st, q_voiced, m_st, m_voiced): prefer his frames whose pitch is near the wanted pitch, so the
        line keeps its rise and fall (plain matching flattened it to ~10-12 st range; with lam 0.01-0.02 the output
        follows the wanted contour at r=0.94-0.97 and his natural ~15-17 st range, speaker similarity unchanged)."""
        qn, mn = F.normalize(q, dim=1), F.normalize(m, dim=1)
        if pitch is not None:
            lq, vq, lm, vm = (torch.as_tensor(np.asarray(a)) for a in pitch)
            lq, lm = lq.float(), lm.float(); vq, vm = vq.bool(), vm.bool()
        out = []
        for i in range(0, len(q), 1000):
            sc = qn[i:i + 1000] @ mn.T
            if pitch is not None:
                va, vb = vq[i:i + 1000, None], vm[None]
                sc = sc - lam * torch.where(va & vb, (lq[i:i + 1000, None] - lm[None]).abs().clamp(max=12), torch.zeros(()))
                sc = sc - vpen * (va ^ vb).float()
            out.append(m[sc.topk(k, dim=1).indices].mean(1))
        return torch.cat(out)

    @torch.inference_mode()
    def vocode(s, f):
        return s.voc(f[None])[0, 0].numpy()


def f0_frames(y, n):
    """WORLD (pyworld) F0 on the WavLM 20 ms grid, n frames; 0 = unvoiced."""
    import pyworld as pw
    x = y.astype(np.float64)
    f0, t = pw.dio(x, SR, f0_floor=60, f0_ceil=500, frame_period=20)
    f0 = pw.stonemask(x, f0, t, SR)[1:]
    return np.pad(f0, (0, max(0, n - len(f0))))[:n]


def semitones(f0):
    """(st re 100 Hz, voiced mask)"""
    v = f0 > 0; l = np.zeros_like(f0); l[v] = 12 * np.log2(f0[v] / 100.0); return l, v


def load16(path):
    import librosa
    y, _ = librosa.load(path, sr=SR, mono=True); return y.astype(np.float32)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--target-dir', required=True); ap.add_argument('--src', required=True, nargs='+')
    ap.add_argument('--out', required=True); ap.add_argument('--k', type=int, default=4)
    ap.add_argument('--weights', default=os.path.expanduser('~/knn'))
    A = ap.parse_args()
    vc = KNNVC(A.weights)
    tgt = [load16(p) for p in sorted(glob.glob(os.path.join(A.target_dir, '*.wav')))]
    M = vc.feats(np.concatenate(tgt)); print('matching set', len(M) / 50 / 60, 'min')
    os.makedirs(A.out, exist_ok=True)
    for p in A.src:
        y = vc.vocode(vc.match(vc.feats(load16(p)), M, A.k))
        sf.write(os.path.join(A.out, os.path.basename(p)), y / max(1e-6, np.abs(y).max()) * 0.89, SR)


if __name__ == '__main__':
    main()
