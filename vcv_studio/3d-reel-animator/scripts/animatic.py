"""Stills animatic: the storyboard's proxy stills (2 per shot) cut to the real voiceover, with captions, overlays,
SFX, music and the grade - the full post chain, minus the final 3D render. Cheap (minutes) and shows timing.

    python scripts/animatic.py projects/X          (needs: build with --stills, timing.json, timeline.json)
    -> projects/X/animatic.mp4
"""
import os, sys, json, glob, re, subprocess
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__)); PY = sys.executable


def main():
    P = os.path.abspath(sys.argv[1]); TL = json.load(open(os.path.join(P, 'timeline.json'))); fps = TL['fps']
    st = sorted(glob.glob(os.path.join(P, 'stills', '*.png')))
    by = {}
    for f in st:
        m = re.match(r'(.+)_([ab])_(\d+)\.png$', os.path.basename(f))
        if m: by.setdefault(m.group(1), {})[m.group(2)] = f
    out = os.path.join(P, 'animatic_frames'); os.makedirs(out, exist_ok=True)
    W, H = 1080, 1920; n = 0
    for sc in TL['scenes']:
        imgs = by.get(sc['id'])
        if not imgs: raise SystemExit(f'no stills for {sc["id"]} - run the build with --stills')
        f0, f1 = sc['f0'], max(sc['f0'], sc['f1'])
        a = Image.open(imgs.get('a') or imgs['b']).convert('RGB'); b = Image.open(imgs.get('b') or imgs['a']).convert('RGB')
        L = f1 - f0 + 1
        for i in range(L):
            im = a if i < L / 2 else b
            z = 1.0 + 0.05 * i / max(1, L - 1)                      # slow push so the animatic is not dead still
            w, h = im.size; cw, ch = w / z, h / z
            fr = im.crop(((w - cw) / 2, (h - ch) / 2, (w + cw) / 2, (h + ch) / 2)).resize((W, H), Image.BILINEAR)
            fr.save(os.path.join(out, f'{f0 + i:04d}.jpg'), quality=90); n += 1
    last = int(round(TL['duration'] * fps)) + 1
    for k in range(TL['scenes'][-1]['f1'] + 1, last + 1):
        Image.open(os.path.join(out, f"{TL['scenes'][-1]['f1']:04d}.jpg")).save(os.path.join(out, f'{k:04d}.jpg'))
    print('animatic frames', n)
    sb = os.path.join(P, 'storyboard.json')
    subprocess.run([PY, os.path.join(HERE, 'studio', 'storyboard.py'), 'post', sb], check=True)
    subprocess.run([PY, os.path.join(HERE, 'make_post.py'), P], check=True)
    c = json.load(open(os.path.join(P, 'finish_cmd.json'), encoding='utf-8'))
    c = [x.replace('frames/%04d.png', 'animatic_frames/%04d.jpg') for x in c]
    c[-1] = 'animatic.mp4' if c[-1].endswith('.mp4') else c[-1]
    c[0] = os.environ.get('FFMPEG', 'ffmpeg')
    subprocess.run(c, cwd=P, check=True)
    print('wrote', os.path.join(P, 'animatic.mp4'))


if __name__ == '__main__':
    main()
