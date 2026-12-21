# Automated test results (2026-12-21 02:58)

{'PASS': 20, 'FAIL': 0, 'ERROR': 0, 'SKIP': 1}

| id | test | result | details |
|---|---|---|---|
| A1 | existing Aman asset (v1 kit API, assets/aman_real.blend) still loads | **PASS** | {"objects": 50, "hip_height": 0.942} |
| A2 | all character assets load through the cast system (identity stored on the root) | **PASS** | {"aman": {"id": "aman", "hip": 0.942}, "aman_toon": {"id": "aman_toon", "hip": 0.942}, "kabir": {"id": "kabir", "hip": 0.695}, "meera": {"id": "meera", "hip": 0.798}, "priya": {"id": "priya", "hip": 0.817}, "ramesh": {"id": "ramesh", "hip": 0.908}, "vikram": {"id": "vikram", "hip": 0.986}} |
| A3 | multiple characters in one scene | **PASS** | {"characters": ["aman", "aman_toon", "kabir", "meera"]} |
| B1 | walk: feet on the floor, no float, no sliding while planted, root moves | **PASS** | {"frames": 66, "travel_m": 2.0, "min_ankle": 0.073, "max_lowest_ankle": 0.114, "continuity": {"slide_frames": 34, "float_frames": 0, "sink_frames": 0, "examples": {"slide": [[2, "L", 0.024], [2, "R", 0.029], [3, "L", 0.016], [3, "R", 0.034], [4, "R", 0.038]], "float": [], "sink": []}}} |
| B2 | action library runs (run, turn, sit, stand_up, jump, fall, point, gestures, reactions) | **PASS** | {"frames": 827, "events": 33} |
| C1 | facial animation: expressions and blink drive real shape keys; present keeps the mouth closed | **PASS** | {"expressions": 23, "shape_keys": 13} |
| D1 | every environment builds (geometry, materials, spots, camera bounds) | **PASS** | {"bathroom": {"objects": 45, "materials": 13, "spots": 3, "light": "indoor_cool"}, "bedroom": {"objects": 160, "materials": 27, "spots": 4, "light": "indoor_warm"}, "car_interior": {"objects": 15, "materials": 9, "spots": 2, "light": "daylight"}, "desert": {"objects": 70, "materials": 11, "spots": 4 |
| E1 | object interaction: grab -> carried glass follows the hand -> drink -> release on the table | **PASS** | {"glass_to_hand_m": 0.088, "rest_z": 0.92} |
| F1 | camera director: every shot type keeps the subject in frame, cameras inside the room | **PASS** | {"shot_types": 17, "outside": [["pov", [-1.31, 0.5, 0.11]]], "issues": []} |
| G1 | lighting presets and PBR material library | **PASS** | {"presets": ["daylight", "desert", "sunset", "sunrise", "indoor_warm", "indoor_cool", "hospital", "night", "dramatic", "emergency", "diagram"], "materials": 38} |
| H1 | educational VFX: x-ray swap, illustrative organs, flow, fill, ring, arrow, cutaway, exploded, puff | **PASS** | {"organs": 10, "flow_particles": 10} |
| I1 | Hindi narration: Kokoro voice bank produces speech (48 kHz, not silent) - voices.json presets | **PASS** | {"seconds": 1.88, "rms": 0.175, "presets": ["ananya", "meera", "kavya", "sunita", "arjun", "rohan", "kabir", "dada", "bhairav"]} |
| J1 | voice cloning (authorised Vishal voice): files present; model run needs weights | **SKIP** | clone scripts present (0_setup_clone.bat, 1_awaaz_taiyar.bat, 2_dubbing.bat, 3_tts_app.bat, README_CLONE_HINDI.txt, app.py...); kNN-VC/Chatterbox weights are not installed on this test machine - run scripts/clone/0_setup_clone.bat on the PC, then 2_dubbing.bat |
| K1 | subtitles: every caption chunk starts inside its spoken line, in order, 1-4 words, and PNGs exist | **PASS** | {"chunks": 14} |
| L1 | sound design: mix at -14 LUFS +-1, true peak <= -1 dBFS, voice/music/SFX present | **PASS** | {"lufs": -14.0, "peak_dbfs": -3.3, "sfx_events": 10, "cuts": 7} |
| M1 | vertical render: 1080x1920 at 30 fps renders a real frame (proxy %) | **PASS** | {"file": "m1_vertical.png", "size": [270, 480], "percent": 25} |
| M2 | vertical MP4: final.mp4 is 1080x1920, 30 fps, H.264 + AAC, duration matches the narration | **PASS** | {"duration": 14.466667, "video": {"codec_name": "h264", "codec_type": "video", "width": 1080, "height": 1920, "r_frame_rate": "30/1"}, "audio": "aac"} |
| N1 | complete workflow: status.json shows every pipeline step done with its files on disk | **PASS** | {"validate": "2026-12-19 08:32:57", "voice": "2026-12-19 08:33:02", "build": "2026-12-19 08:33:40", "stills": "2026-12-19 08:39:17", "render": "2026-12-19 08:39:18", "post": "2026-12-19 08:40:36", "finish": "2026-12-19 08:41:11", "qa": "2026-12-19 08:41:25"} |
| P1 | FAST MODE (v1) still intact: templates and build scripts present and unchanged scripts import | **PASS** | {"templates": 4} |
| S1 | storyboard schema + semantic validation (valid pilot passes, broken storyboard fails with named errors) | **PASS** | {"warnings": 2, "errors_on_broken": 4} |
| S2 | script engine: 10-part skeleton, numbers to Hindi words, checks | **PASS** | {"scenes": 30, "mode": "B_what_if"} |
