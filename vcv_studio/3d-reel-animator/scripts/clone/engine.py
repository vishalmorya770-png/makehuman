"""Voice clone engine: any Hindi text -> speech in the voice of a 10 s reference clip.
Model: Chatterbox Multilingual (Resemble AI, MIT licence, 23 languages incl. Hindi, zero-shot cloning, runs locally,
adds Resemble's inaudible Perth watermark). Weights (~3 GB) download once from Hugging Face into the local cache.

No training: the model listens to ref.wav (first 10 s; first 6 s set the speaking style) every time.
Quality checks, because nobody listens in the loop:
 - duration must fit the text (about 2.8-7.5 syllables per second), else regenerate with another seed
 - no dead air longer than 1.2 s inside a chunk
 - speaker similarity to the reference (Chatterbox's own voice encoder, cosine 0..1), best take kept

engine='kokoro' is a test fallback (no cloning), used only where Chatterbox can't be downloaded."""
import os, sys, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from timing_utils import split_text, syl, trim, longest_silence

# exaggeration = how much emotion and energy; cfg = how tightly it follows the reference pace (lower = calmer pace)
STYLES = {
    'shant':  dict(exaggeration=0.35, cfg_weight=0.55, temperature=0.70),   # calm, news, explanation
    'normal': dict(exaggeration=0.50, cfg_weight=0.50, temperature=0.80),   # like the reference
    'josh':   dict(exaggeration=0.70, cfg_weight=0.35, temperature=0.80),   # reel presenter, energetic
    'drama':  dict(exaggeration=0.95, cfg_weight=0.30, temperature=0.85),   # big moments, short lines only
}
SR = 24000


class Engine:
    def __init__(self, engine='auto', device=None):
        self.kind = None; self.m = None
        if engine in ('auto', 'chatterbox'):
            try:
                import torch
                from chatterbox.mtl_tts import ChatterboxMultilingualTTS
                self.torch = torch
                dev = device or ('cuda' if torch.cuda.is_available() else 'cpu')
                print(f'Model load ho raha hai ({dev}). Pehli baar ~3 GB download hoga...', flush=True)
                self.m = ChatterboxMultilingualTTS.from_pretrained(device=dev); self.kind = 'chatterbox'; self.dev = dev
            except Exception as e:
                if engine == 'chatterbox': raise
                print('Chatterbox nahi chala:', repr(e)[:300], '\n-> test ke liye Kokoro (ye clone NAHI karta)', flush=True)
        if self.kind is None:
            here = os.path.dirname(os.path.abspath(__file__))
            sys.path.insert(0, os.path.join(here, '..'))
            from voicebank import say  # needs kokoro-onnx + KOKORO_DIR
            self.say = say; self.kind = 'kokoro'
        self._ref = None; self._emb = None

    # ---------- speaker similarity ----------
    def embed(self, wav, sr=SR):
        if self.kind != 'chatterbox': return None
        e = self.m.ve.embeds_from_wavs([np.asarray(wav, np.float32)], sample_rate=sr, as_spk=True)
        return e / (np.linalg.norm(e) + 1e-9)

    def similarity(self, wav, sr=SR):
        if self._emb is None: return None
        e = self.embed(wav, sr); return float(np.dot(e, self._emb))

    def set_ref(self, ref):
        if ref == self._ref: return
        import librosa
        self._ref = ref
        if self.kind == 'chatterbox':
            self.m.prepare_conditionals(ref, exaggeration=0.5)
            y, _ = librosa.load(ref, sr=SR); self._emb = self.embed(y)

    # ---------- one take ----------
    def _take(self, text, style, seed):
        if self.kind == 'kokoro':
            import librosa
            y = self.say(text, 'arjun', {'shant': 0.95, 'josh': 1.08, 'drama': 1.0}.get(style, 1.0))
            return librosa.resample(y, orig_sr=48000, target_sr=SR).astype(np.float32)
        self.torch.manual_seed(seed)
        if self.dev == 'cuda': self.torch.cuda.manual_seed_all(seed)
        w = self.m.generate(text, language_id='hi', **STYLES[style])
        return w.squeeze(0).cpu().numpy().astype(np.float32)

    def chunk(self, text, style='normal', seed=7, tries=3):
        n = syl(text); best = None
        for t in range(tries):
            y = trim(self._take(text, style, seed + 101 * t), SR)
            d = len(y) / SR; rate = n / max(d, 0.05)
            sim = self.similarity(y)
            ok_len = 2.8 <= rate <= 7.5 or n < 6
            ok_gap = longest_silence(y, SR) <= 1.2
            score = (sim if sim is not None else 0.8) - (0 if ok_len else 0.5) - (0 if ok_gap else 0.3)
            info = dict(take=t + 1, seconds=round(d, 2), syl_per_s=round(rate, 2), similarity=None if sim is None else round(sim, 3),
                        ok_length=ok_len, ok_pauses=ok_gap)
            if best is None or score > best[0]: best = (score, y, info)
            if ok_len and ok_gap and (sim is None or sim >= 0.80): break
        return best[1], best[2]

    def line(self, text, ref, style='normal', seed=7, pause=0.12):
        """a whole line (any length): split into sentences, one take each, joined with short pauses"""
        self.set_ref(ref)
        parts, infos = [], []
        for k, c in enumerate(split_text(text)):
            y, info = self.chunk(c, style, seed + k); info['text'] = c
            parts += [y, np.zeros(int(pause * SR), np.float32)]; infos.append(info)
        y = np.concatenate(parts[:-1]) if parts else np.zeros(1, np.float32)
        return y, infos
