# The Three Golden Lines (60 s, 1920x1080, 24 FPS)
- `The_Three_Golden_Lines.mp4`: finished film. `scenes/`: f1 to f6 without sound. `voice/`: Hindi lines.
- Voice: Kokoro v1.0, speaker 34 (hm_psi), Apache 2.0. Music and effects are made in code (`source/sound.py`, `source/film.py`).
- Change a line: edit `source/voice_lines.py`, run `voice.py MODEL_DIR ../voice`, then `film.py ../scenes ../voice OUT_DIR`.
- Change a picture: edit `source/scene0N.py`, run `python3 scene0N.py movie ../scenes/fN.mp4`, then `film.py`.
- Needs: ffmpeg and Python with opencv-python-headless, numpy, scipy; for the voice also onnxruntime, espeakng-loader, phonemizer-fork.
