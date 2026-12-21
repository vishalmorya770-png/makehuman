"""Reference forensic analyzer (no Blender needed).

    python reference_analyzer.py OUT_DIR video1.mp4 [video2.mp4 ...]

For every video it writes OUT_DIR/<name>/:
  frames/      one frame per second + one frame in the middle of every detected shot (PNG)
  sheet.jpg    1 fps contact sheet with timestamps (for human review)
  shots.jpg    one frame per detected shot
  metrics.json cut list, shot lengths, per-shot image metrics, caption band, audio profile
and OUT_DIR/summary.json with the averages across all videos (used by reference_match.py as the target style).

Image metrics are supplementary numbers only. They describe brightness, contrast, colourfulness, warmth and visual
density; they do NOT prove that two frames look alike. Human review of the sheets is mandatory.
"""
import os, sys, json, subprocess, shutil
import numpy as np
from PIL import Image

FFMPEG = os.environ.get('FFMPEG', 'ffmpeg'); FFPROBE = os.environ.get('FFPROBE', 'ffprobe')


def probe(path):
    out = subprocess.run([FFPROBE, '-v', 'error', '-show_entries', 'stream=codec_type,width,height,r_frame_rate:format=duration',
                          '-of', 'json', path], capture_output=True, text=True, check=True).stdout
    j = json.loads(out); v = [s for s in j['streams'] if s['codec_type'] == 'video'][0]
    num, den = v['r_frame_rate'].split('/')
    return dict(duration=float(j['format']['duration']), width=v['width'], height=v['height'], fps=float(num) / float(den),
                has_audio=any(s['codec_type'] == 'audio' for s in j['streams']))


def detect_cuts(path, thr=0.25):
    r = subprocess.run([FFMPEG, '-hide_banner', '-i', path, '-filter:v', f"select='gt(scene,{thr})',showinfo", '-f', 'null', '-'],
                       capture_output=True, text=True)
    cuts = []
    for ln in r.stderr.splitlines():
        if 'showinfo' in ln and ' n:' in ln and 'pts_time:' in ln:
            cuts.append(float(ln.split('pts_time:')[1].split()[0]))
    return cuts


def detect_cuts_hist(frames, times, thr=0.32):
    """Fallback cut detector on sampled frames (catches soft / low-bitrate cuts the ffmpeg scene score misses):
    histogram distance between consecutive samples."""
    cuts = []; prev = None
    for f, t in zip(frames, times):
        a = np.asarray(f.convert('HSV').resize((64, 114)))
        h = np.concatenate([np.histogram(a[..., c], 16, (0, 255))[0] for c in range(3)]).astype(float); h /= h.sum()
        if prev is not None and 0.5 * np.abs(h - prev).sum() > thr:
            cuts.append(t)
        prev = h
    return cuts


def grab(path, t, w=None):
    vf = f'scale={w}:-2' if w else 'null'
    r = subprocess.run([FFMPEG, '-v', 'error', '-ss', f'{t:.3f}', '-i', path, '-frames:v', '1', '-vf', vf, '-f', 'image2pipe',
                        '-vcodec', 'png', '-'], capture_output=True, check=True)
    import io
    return Image.open(io.BytesIO(r.stdout)).convert('RGB')


def image_metrics(img):
    """Numbers that describe a frame's look. All in 0..1 unless stated."""
    a = np.asarray(img.convert('RGB')).astype(float) / 255.0
    lum = 0.2126 * a[..., 0] + 0.7152 * a[..., 1] + 0.0722 * a[..., 2]
    rg = a[..., 0] - a[..., 1]; yb = 0.5 * (a[..., 0] + a[..., 1]) - a[..., 2]
    colorful = np.sqrt(rg.std() ** 2 + yb.std() ** 2) + 0.3 * np.sqrt(rg.mean() ** 2 + yb.mean() ** 2)   # Hasler-Suesstrunk
    hsv = np.asarray(img.convert('HSV')).astype(float) / 255.0
    gy, gx = np.gradient(lum)
    edges = np.hypot(gx, gy)
    # visual density = share of pixels with a visible edge (texture, props, detail)
    density = float((edges > 0.04).mean())
    # local detail at a coarser scale (blocks of 8 px): how much of the frame is "busy"
    h, w = lum.shape; b = 8
    blk = lum[:h // b * b, :w // b * b].reshape(h // b, b, w // b, b).std(axis=(1, 3))
    return dict(
        brightness=float(lum.mean()), contrast=float(lum.std()),
        p05=float(np.percentile(lum, 5)), p95=float(np.percentile(lum, 95)),
        colorfulness=float(colorful), saturation=float(hsv[..., 1].mean()),
        warmth=float((a[..., 0] - a[..., 2]).mean()),   # >0 = warm (orange), <0 = cool (blue)
        edge_density=density, busy_blocks=float((blk > 0.035).mean()),
        sharpness=float(np.var(np.gradient(gx)[1] + np.gradient(gy)[0]) * 1e4))


def caption_band(frames):
    """Where white bold caption text sits: rows with many near-white pixels next to dark outline pixels."""
    rows = None
    for f in frames:
        a = np.asarray(f.convert('L').resize((180, 320))).astype(float)
        white = a > 235; dark = a < 40
        near = white & (np.roll(dark, 2, 1) | np.roll(dark, -2, 1) | np.roll(dark, 2, 0) | np.roll(dark, -2, 0))
        r = near.mean(1)
        rows = r if rows is None else rows + r
    rows /= len(frames)
    y = np.arange(len(rows)) / len(rows)
    sel = rows > rows.mean() + 2 * rows.std()
    if not sel.any():
        return None
    return dict(center=float((y[sel] * rows[sel]).sum() / rows[sel].sum()), top=float(y[sel].min()), bottom=float(y[sel].max()))


def audio_profile(path, tmpdir):
    try:
        import soundfile as sf
        wav = os.path.join(tmpdir, 'a.wav')
        subprocess.run([FFMPEG, '-v', 'error', '-y', '-i', path, '-ac', '2', '-ar', '48000', wav], check=True)
        r = subprocess.run([FFMPEG, '-hide_banner', '-i', wav, '-af', 'ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True)
        tail = r.stderr[r.stderr.rfind('Summary:'):]
        def grabv(key):
            for ln in tail.splitlines():
                if ln.strip().startswith(key):
                    try: return float(ln.split(':')[1].split()[0])
                    except Exception: return None
        x, sr = sf.read(wav); m = x.mean(1)
        n = int(0.05 * sr); k = len(m) // n
        rms = 20 * np.log10(np.sqrt((m[:k * n].reshape(k, n) ** 2).mean(1)) + 1e-9)
        silent = float((rms < np.median(rms) - 30).mean())
        return dict(lufs=grabv('I:'), lra=grabv('LRA:'), true_peak=grabv('Peak:'), near_silent_share=silent,
                    floor_vs_median_db=float(np.percentile(rms, 10) - np.median(rms)))
    except Exception as e:
        return dict(error=str(e))


def sheet(imgs, labels, cols, path, tw=180):
    th = int(tw * imgs[0].height / imgs[0].width)
    rows = (len(imgs) + cols - 1) // cols
    S = Image.new('RGB', (cols * tw, rows * th), (0, 0, 0))
    from PIL import ImageDraw
    d = ImageDraw.Draw(S)
    for i, (im, lb) in enumerate(zip(imgs, labels)):
        x, y = (i % cols) * tw, (i // cols) * th
        S.paste(im.resize((tw, th)), (x, y)); d.rectangle([x, y, x + 70, y + 14], fill=(0, 0, 0)); d.text((x + 3, y + 1), lb, fill=(255, 220, 0))
    S.save(path, quality=88)


def analyze(path, out):
    os.makedirs(os.path.join(out, 'frames'), exist_ok=True)
    info = probe(path)
    secs = np.arange(0, info['duration'] - 0.2, 1.0)
    per_sec = [grab(path, t) for t in secs]
    for t, im in zip(secs, per_sec):
        im.save(os.path.join(out, 'frames', f's{int(t):03d}.png'))
    sheet(per_sec, [f'{int(t // 60)}:{int(t % 60):02d}' for t in secs], 10, os.path.join(out, 'sheet.jpg'))
    cuts = detect_cuts(path)
    method = 'ffmpeg_scene>0.25'
    if len(cuts) < info['duration'] / 8:          # suspiciously few: low bitrate / soft cuts -> denser histogram pass
        ts = np.arange(0, info['duration'] - 0.1, 1 / 6)
        cuts = detect_cuts_hist([grab(path, t, 120) for t in ts], ts)
        method = 'histogram@6fps'
    bounds = [0.0] + cuts + [info['duration']]
    shots = []
    mids = []
    for a, b in zip(bounds[:-1], bounds[1:]):
        if b - a < 0.15:
            continue
        mid = (a + b) / 2; im = grab(path, mid); mids.append(im)
        im.save(os.path.join(out, 'frames', f'shot_{len(shots):03d}_{mid:06.2f}.png'))
        shots.append(dict(start=round(a, 3), end=round(b, 3), length=round(b - a, 3), metrics=image_metrics(im)))
    sheet(mids, [f'{s["start"]:.1f}s' for s in shots], 10, os.path.join(out, 'shots.jpg'))
    L = np.array([s['length'] for s in shots])
    keys = shots[0]['metrics'].keys()
    avg = {k: float(np.mean([s['metrics'][k] for s in shots])) for k in keys}
    res = dict(file=os.path.basename(path), info=info, cut_method=method, cuts=cuts, shot_count=len(shots),
               shot_length=dict(mean=float(L.mean()), median=float(np.median(L)), p10=float(np.percentile(L, 10)),
                                p90=float(np.percentile(L, 90)), cuts_per_min=len(cuts) / info['duration'] * 60),
               image_avg=avg, caption_band=caption_band(per_sec),
               audio=audio_profile(path, out) if info['has_audio'] else None, shots=shots)
    if os.path.exists(os.path.join(out, 'a.wav')):
        os.remove(os.path.join(out, 'a.wav'))
    json.dump(res, open(os.path.join(out, 'metrics.json'), 'w'), indent=1)
    return res


def summarize(results):
    keys = results[0]['image_avg'].keys()
    s = dict(videos=[r['file'] for r in results],
             duration_mean=float(np.mean([r['info']['duration'] for r in results])),
             shot_length_mean=float(np.mean([r['shot_length']['mean'] for r in results])),
             shot_length_median=float(np.mean([r['shot_length']['median'] for r in results])),
             cuts_per_min=float(np.mean([r['shot_length']['cuts_per_min'] for r in results])),
             image=dict({k: float(np.mean([r['image_avg'][k] for r in results])) for k in keys}),
             image_std=dict({k: float(np.std([r['image_avg'][k] for r in results])) for k in keys}),
             caption_center=float(np.mean([r['caption_band']['center'] for r in results if r['caption_band']])),
             lufs=float(np.mean([r['audio']['lufs'] for r in results if r.get('audio') and r['audio'].get('lufs') is not None])))
    return s


if __name__ == '__main__':
    out = sys.argv[1]; vids = sys.argv[2:]
    os.makedirs(out, exist_ok=True)
    R = []
    for i, v in enumerate(vids, 1):
        name = f'ref{i}'
        print('analyzing', v, '->', name, flush=True)
        r = analyze(v, os.path.join(out, name)); R.append(r)
        print(f"  {r['info']['duration']:.1f}s shots={r['shot_count']} mean={r['shot_length']['mean']:.2f}s "
              f"cuts/min={r['shot_length']['cuts_per_min']:.0f} lufs={r['audio'] and r['audio'].get('lufs')}", flush=True)
    S = summarize(R)
    json.dump(S, open(os.path.join(out, 'summary.json'), 'w'), indent=1)
    print(json.dumps(S, indent=1))
