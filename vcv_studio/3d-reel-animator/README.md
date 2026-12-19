# VishalCartoonVerse — Cinematic Pro v3 studio

A Blender-based production system for vertical (1080×1920, 30 fps) Hindi 3D shorts: realistic MakeHuman-based
characters (Aman + 5 more), 16 procedural environments, a pose/interaction animation layer, a camera director
built from the reference shot library, PBR materials, lighting presets, educational VFX (x-ray, flows, labels,
counters), a local Hindi voice bank, captions, sound design and a resumable renderer, driven by one
**executable storyboard JSON** per video.

CINEMATIC is the default workflow. FAST MODE (v1 templates `templates/fast36`, `sample10`, `test1`, `why34`, and
`scripts/kit.py`) still works as before: none of the v1 scripts were removed, and `assets/aman_real.blend` is
unchanged. The v1 originals are also kept in `backup_v1_original/`.

## Install (Windows: ASUS ExpertBook P1, i5-13th gen, Intel UHD)
1. Install **Blender 4.2 LTS or newer** (developed and tested on Blender 5.3), **Python 3.11** (tick “Add to PATH”) and
   **ffmpeg** (`winget install Gyan.FFmpeg`, the full build, which has rubberband, libx264 and aac).
2. Edit `config_windows.bat` so it points to your `blender.exe`.
3. Double-click `install_windows.bat`. It installs `requirements.txt` and downloads the two Kokoro voice model files
   (about 350 MB) to `%USERPROFILE%\kokoro`.
4. Double-click `run_tests.bat`. Everything should come back PASS or SKIP (a SKIP always says why).

Linux/macOS: `pip install -r requirements.txt`, set `BLENDER=/path/to/blender`, or use a `bpy` venv with `VCV_BPY_PYTHON`.

## Make a video
```
new_project.bat            -> projects\NAME\storyboard.json (10-part skeleton; fill the TODOs)
run_pipeline.bat           -> validate, voice, timeline, 3D build, contact sheet (stills_sheet.jpg). LOOK AT IT.
render_scenes.bat          -> resumable render, post (captions, overlays, mix), final.mp4 (spec-checked), QA report
dashboard.bat              -> http://localhost:8765: status of every step, render ETA, sheets, video, reports
```
The same steps from a terminal: `python scripts/pipeline.py validate|voice|build|stills|render|post|finish|qa|all projects/NAME`.
Each step is marked done only once its output files exist (`projects/NAME/status.json`, logs in `projects/NAME/logs/`).

Quality presets (`config/studio.json`): `proxy` (25 %), `preview` (50 %, 540×960), `standard` (1080×1920),
`high` (1080×1920, more samples). The preset you choose decides the resolution, and it is printed in the render log.
Final delivery is always encoded at 1080×1920. A `preview` render is upscaled for the MP4, and the report says so.

## Folder map
| path | what |
|---|---|
| `SKILL.md` | how Claude uses this studio (v3 section first, v1 sections kept) |
| `config/` | `studio.json` (engine, presets, hardware), `shot_library.json` (17 shot types + reference examples), `style_targets.json`, `storyboard.schema.json`, `characters/*.json` |
| `assets/characters/*.blend` | prebuilt characters: aman, priya, ramesh, kabir, meera, vikram |
| `assets/aman_real.blend` | original v1 Aman (unchanged, used by FAST MODE / kit.py) |
| `scripts/studio/` | v3 modules: core, cast, animation, props, environments, materials, lighting, camera_director, vfx, storyboard, executor, continuity, render_frames, reference_analyzer, reference_match, script_engine |
| `scripts/pipeline.py`, `scripts/dashboard.py` | orchestration and local web dashboard |
| `scripts/voice2.py`, `voicebank.py`, `voices.json`, `make_post.py`, `sound2.py` | voice, captions, overlays, sound (v1, extended) |
| `scripts/clone/` | Vishal's own-voice cloning (authorised), unchanged |
| `scripts/aman_real_build/` | character factory (MakeHuman CC0 data → rigged, haired character .blend) |
| `projects/pilot_water/` | pilot v1 (hand-written build script) with its render, MP4 and review |
| `projects/pilot_water_v2/` | pilot v2, built from `storyboard.json` by the executor, plus its MP4 and QA report |
| `docs/reference_analysis/` | per-reference reports A–V, style guide, contact sheets, metrics |
| `docs/TEST_REPORT.md` | what was actually tested, the measured results and the known weaknesses |
| `tests/` | `run_all.py` (A–N + storyboard/script/FAST checks), `test_blender_suite.py`, `test_animation_poses.py` |

## What is honest about this system
* Visual comparison with the references is **human review**, helped by numbers (`reference_match.py`). The numbers
  only describe brightness, contrast, colour, density and rhythm. They cannot prove that two frames look alike.
* Organ shapes and flows are **illustrative**: the scene is flagged, and the video shows a “सरल चित्रण / illustrative” tag.
* Fluid, smoke and fire *simulations* are not included, because they need bake time this laptop can't afford.
  Stylised particle puffs are provided instead.
* There is no motion capture. All motion is procedural/keyed, so it reads well at short-video shot lengths but is not mocap-grade.
* Hands holding objects are the weakest point (fingers curl but do not wrap tightly). Frame grip close-ups with care.
* See `TROUBLESHOOTING.md` and `docs/TEST_REPORT.md`.
