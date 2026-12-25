# Render settings and technical information

## Code-drawn version (pictures and videos removed on 24 December 2026, source code kept)

| Item | Value |
|---|---|
| Picture | 1920x1080, 60 frames per second, H.264, yuv420p, bt709, CRF 21, preset veryfast |
| Length | 8 min 25 s (504.9 s), 293 shots, 123 narration lines, 335 captions |
| Sound | AAC stereo 48 kHz, 256 kb/s, about -14 LUFS |
| Phone copy | 1280x720, 30 frames per second |
| Drawn with | HTML canvas in Chromium, one JPEG per frame sent to ffmpeg |
| Font | Mukta (Open Font License, `OFL.txt`) |

Rebuild: install Python, ffmpeg, then `pip install playwright numpy scipy pillow` and `python -m playwright install chromium`. Copy `09_ANIMATION_PROJECT_FILES/code_drawn_version` somewhere, go into it and run:

```
python make.py check        look at one frame of every shot
python make.py sample 30    first 30 seconds
python make.py all          the whole film
```

Clips in `10_RENDERED_SCENES` were cut from the finished film and encoded once more (CRF 17) so that each starts exactly on its scene. `11_FINAL_VIDEO` holds the untouched film.

## Painted version (finished)

| Item | Value |
|---|---|
| Picture | 1920x1080, 24 frames per second, H.264, yuv420p, bt709. Parts rendered at CRF 13, preset veryfast; final file about 6 Mb/s |
| Length | 8 min 25 s (504.9 s), 293 shots |
| Sound | AAC stereo 48 kHz, measured -15.3 LUFS, true peak -1.8 dB |
| Phone copy | 1280x720, 24 frames per second |
| Method | Painted picture, 4x enlargement (Real-ESRGAN, animevideov3), cut out from its plain background, moved and lit in Python |
| Needs | Python with numpy, opencv-python, pillow, scipy; ffmpeg; for enlarging also ncnn and the Real-ESRGAN model |
| Music | `score.py` plays its own notes with fluidsynth and the free FluidR3 GM sound set (MIT licence) |

Main files in `09_ANIMATION_PROJECT_FILES/tavish_style_version/film_source`: `film.py` (engine), `shots.py` (every shot), `anim.py` (opening), `sprites` (cut-out characters), `places_4x` (enlarged backgrounds), `mix_sound.py`, `mix.m4a`. Commands are in `TAVISH_STYLE_WORKFLOW_HINGLISH.md`.

Before running the painted version's scripts on another computer:

- The scripts contain fixed folders: `/tmp/k/` for working files and `/mnt/project-files/film03-kaala-chashma/` for sound. Put `sprites` at `/tmp/k/sp`, the files of `places_4x` in `/tmp/k/u`, and `sample_source/art.npz` at `/tmp/k/art.npz`, or change the paths at the top of `film.py` and `anim.py`. They also read `narration.mp3` and `timeline.json` from a `sound` folder; both files are in this workspace. The caption font `mukta.ttf` is in `code_drawn_version`.
- `stitch.py` was a one-time helper that saved the pictures. It is not needed.
- `upscale.py` loads a 4x model from `/tmp/up/m/`. That model file (Real-ESRGAN animevideov3) is not in the workspace. It is free to download. It is only needed for new pictures.
