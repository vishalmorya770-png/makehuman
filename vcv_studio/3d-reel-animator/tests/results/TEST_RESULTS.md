# Automated test results (2026-12-19 03:42)

{'PASS': 5, 'FAIL': 0, 'ERROR': 0, 'SKIP': 4}

| id | test | result | details |
|---|---|---|---|
| I1 | Hindi narration: Kokoro voice bank produces speech (48 kHz, not silent) - voices.json presets | **PASS** | {"seconds": 1.88, "rms": 0.175, "presets": ["ananya", "meera", "kavya", "sunita", "arjun", "rohan", "kabir", "dada", "bhairav"]} |
| J1 | voice cloning (authorised Vishal voice): files present; model run needs weights | **SKIP** | clone scripts present (0_setup_clone.bat, 1_awaaz_taiyar.bat, 2_dubbing.bat, 3_tts_app.bat, README_CLONE_HINDI.txt, app.py...); kNN-VC/Chatterbox weights are not installed on this test machine - run scripts/clone/0_setup_clone.bat on the PC, then 2_dubbing.bat |
| K1 | subtitles: every caption chunk starts inside its spoken line, in order, 1-4 words, and PNGs exist | **PASS** | {"chunks": 14} |
| L1 | sound design: mix at -14 LUFS +-1, true peak <= -1 dBFS, voice/music/SFX present | **SKIP** | run the post step first |
| M2 | vertical MP4: final.mp4 is 1080x1920, 30 fps, H.264 + AAC, duration matches the narration | **SKIP** | final.mp4 not rendered yet |
| N1 | complete workflow: status.json shows every pipeline step done with its files on disk | **SKIP** | run: python scripts/pipeline.py all projects/pilot_water_v2 |
| P1 | FAST MODE (v1) still intact: templates and build scripts present and unchanged scripts import | **PASS** | {"templates": 4} |
| S1 | storyboard schema + semantic validation (valid pilot passes, broken storyboard fails with named errors) | **PASS** | {"warnings": 2, "errors_on_broken": 4} |
| S2 | script engine: 10-part skeleton, numbers to Hindi words, checks | **PASS** | {"scenes": 30, "mode": "B_what_if"} |
