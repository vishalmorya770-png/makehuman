"""Reference matching: compare a generated MP4 with the reference videos (or the shipped reference sheets).

    python -I scripts/studio/reference_match.py OUT_DIR generated.mp4 [--refs ref1.mp4 ref2.mp4 ...]

Writes OUT_DIR/:
  pairs.jpg              each generated shot (left) next to the reference frame of the same shot type (right)
  generated_1fps.jpg     contact sheet of the generated video
  reference_match.json   numbers: per-shot image metrics vs config/style_targets.json, cut rhythm, caption band, loudness
  REFERENCE_MATCH.md     table: reference frame, generated frame, measured differences, suggestions, and an EMPTY
                         human-review column. The score is supplementary: a human must fill the review column.
Reference frames come from the videos given with --refs (the shot-type examples in config/shot_library.json name
"refN" + second). Without --refs only the target ranges are used. Reference videos are never copied into the output
beyond the small comparison thumbnails needed for review (study only, not for publishing).
"""
import os, sys, json, tempfile
import numpy as np
from PIL import Image, ImageDraw
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import reference_analyzer as RA

ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
TARGETS = json.load(open(os.path.join(ROOT, 'config', 'style_targets.json')))
LIB = json.load(open(os.path.join(ROOT, 'config', 'shot_library.json'), encoding='utf-8'))['types']

ADVICE = {
    'brightness': ('darker than the references: raise key/fill or exposure +0.3', 'brighter than the references: lower exposure, deepen shadows'),
    'contrast': ('flat: stronger key/fill ratio, darker background, AgX High Contrast', 'harsh: add fill or bounce light'),
    'colorfulness': ('dull: more saturated props/clothes, coloured practical lights', 'over-coloured: desaturate the set dressing'),
    'saturation': ('desaturated: warmer, more saturated set dressing', 'over-saturated: tone down emissive and paint colours'),
    'warmth': ('too cold: warmer key (3200-4000 K) or orange practicals', 'too warm: cooler fill / daylight window'),
    'edge_density': ('empty frame: add props, texture, background clutter (refs are dense)', 'too busy: simplify the background, shallower depth of field'),
    'busy_blocks': ('large empty areas: fill the frame, tighter framing', 'cluttered: shallower DOF on the background'),
}


def judge(m):
    out = {}
    for k, (lo, hi) in TARGETS['image'].items():
        v = m[k]; st = 'ok' if lo <= v <= hi else ('low' if v < lo else 'high')
        out[k] = {'value': round(v, 3), 'target': [lo, hi], 'status': st,
                  'advice': None if st == 'ok' else ADVICE[k][0 if st == 'low' else 1]}
    return out


def main():
    a = sys.argv[1:]; out = os.path.abspath(a[0]); gen = os.path.abspath(a[1]); os.makedirs(out, exist_ok=True)
    refs = a[a.index('--refs') + 1:] if '--refs' in a else []
    shotlist = None
    sl = os.path.join(os.path.dirname(gen), 'shotlist.json')
    if os.path.exists(sl): shotlist = json.load(open(sl))
    info = RA.probe(gen); dur = info['duration']
    # generated: 1 fps sheet + one frame per shot (middle)
    sec = [RA.grab(gen, t, 360) for t in np.arange(0.5, dur, 1.0)]
    RA.sheet(sec, [f'{t:.1f}s' for t in np.arange(0.5, dur, 1.0)], 8, os.path.join(out, 'generated_1fps.jpg'))
    if shotlist:
        fps = shotlist.get('fps', 30) if isinstance(shotlist, dict) else 30
        shots = [(x['name'], x['kind'], ((x['f0'] + x['f1']) / 2 - 1) / 30.0, (x['f1'] - x['f0'] + 1) / 30.0) for x in shotlist['shots']]
        cuts_mean = float(np.mean([s[3] for s in shots]))
    else:
        cuts = RA.detect_cuts(gen); edges = [0] + cuts + [dur]
        shots = [(f'shot{i + 1:02d}', 'unknown', (edges[i] + edges[i + 1]) / 2, edges[i + 1] - edges[i]) for i in range(len(edges) - 1)]
        cuts_mean = float(np.mean([s[3] for s in shots]))
    rows = []; pairs = []
    for name, kind, t, length in shots:
        g = RA.grab(gen, t, 360); m = RA.image_metrics(g); j = judge(m)
        ref_img = None; ref_label = '-'
        ex = LIB.get(kind, {}).get('examples', [])
        for rid, rs in ex:
            idx = int(rid.replace('ref', '')) - 1
            if idx < len(refs) and os.path.exists(refs[idx]):
                ref_img = RA.grab(refs[idx], rs + 0.4, 360); ref_label = f'{rid} @ {rs}s'; break
        rm = RA.image_metrics(ref_img) if ref_img else None
        diff = {k: round(m[k] - rm[k], 3) for k in TARGETS['image']} if rm else None
        rows.append({'shot': name, 'type': kind, 'time': round(t, 2), 'seconds': round(length, 2), 'reference': ref_label,
                     'metrics': j, 'diff_vs_reference': diff, 'human_review': ''})
        pairs.append((g, ref_img, f'{name} ({kind})', ref_label))
    # pairs sheet
    tw, th = 270, 480; sheet = Image.new('RGB', (tw * 2 + 30, (th + 40) * len(pairs)), (24, 24, 28)); dr = ImageDraw.Draw(sheet)
    for i, (g, r, lg, lr) in enumerate(pairs):
        y = i * (th + 40)
        sheet.paste(g.resize((tw, th)), (0, y + 30)); dr.text((6, y + 8), 'GENERATED ' + lg, fill=(255, 255, 255))
        if r: sheet.paste(r.resize((tw, th)), (tw + 30, y + 30))
        dr.text((tw + 36, y + 8), 'REFERENCE ' + lr, fill=(255, 210, 63))
    sheet.save(os.path.join(out, 'pairs.jpg'), quality=88)
    cap = RA.caption_band([RA.grab(gen, t) for t in np.arange(0.7, dur, max(1.0, dur / 12))])
    with tempfile.TemporaryDirectory() as td: aud = RA.audio_profile(gen, td)
    res = {'video': gen, 'duration': dur, 'resolution': [info.get('width'), info.get('height')], 'fps': info.get('fps'),
           'mean_shot_s': round(cuts_mean, 2), 'target_mean_shot_s': TARGETS['shot_length_mean_s'], 'caption_band': cap,
           'target_caption_center': TARGETS['caption_center'], 'audio': aud, 'target_audio': TARGETS['audio'], 'shots': rows,
           'note': 'metrics are supplementary; the human_review column decides'}
    json.dump(res, open(os.path.join(out, 'reference_match.json'), 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
    # markdown report
    L = [f'# Reference match: {os.path.basename(gen)}', '',
         f'Duration {dur:.2f} s, {info.get("width")}x{info.get("height")} @ {info.get("fps")} fps. Mean shot {cuts_mean:.2f} s '
         f'(target {TARGETS["shot_length_mean_s"]}). Caption band centre {cap["center"] if cap else "n/a"} (target {TARGETS["caption_center"]}). '
         f'Loudness {aud.get("lufs")} LUFS, true peak {aud.get("true_peak")} dBFS (target {TARGETS["audio"]["lufs"]}, peak <= {TARGETS["audio"]["true_peak_max"]}).', '',
         'Side-by-side frames: `pairs.jpg`. Metrics are supplementary - **the human review column decides**.', '',
         '| shot | type | ref frame | out-of-range metrics (value vs target) | suggestions | human review |', '|---|---|---|---|---|---|']
    for r in rows:
        bad = [f"{k} {v['value']} ({v['status']})" for k, v in r['metrics'].items() if v['status'] != 'ok']
        adv = [v['advice'] for v in r['metrics'].values() if v['advice']]
        L.append(f"| {r['shot']} | {r['type']} | {r['reference']} | {', '.join(bad) or 'all in range'} | {'; '.join(adv) or '-'} | |")
    open(os.path.join(out, 'REFERENCE_MATCH.md'), 'w', encoding='utf-8').write('\n'.join(L) + '\n')
    print('\n'.join(L))


if __name__ == '__main__':
    main()
