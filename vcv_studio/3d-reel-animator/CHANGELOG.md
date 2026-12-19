# Changelog

## v3.0 Cinematic Pro (19 Dec 2026)
Added (nothing from v1 removed; the v1 originals are in `backup_v1_original/`):
- **Reference forensics**: `scripts/studio/reference_analyzer.py` (shot cuts, 1 fps + per-shot frames, image metrics,
  caption band, loudness). Per-reference A–V reports, a style guide, a 17-type shot library with reference timestamps,
  and style targets (`docs/reference_analysis/`, `config/shot_library.json`, `config/style_targets.json`).
- **Character factory**: `build_character.py` + `char_hair.py` make a rigged, haired, MakeHuman-based character from a
  JSON spec (age 8–90 via the macrodetail age targets, body shape, skin tone, hair style/colour, brows, outfit). Six characters
  are prebuilt: aman (an identity-matched rebuild; the original `assets/aman_real.blend` is kept), priya, ramesh, kabir, meera, vikram.
- Loader fixes: EEVEE hair output (EEVEE can't render the Principled Hair BSDF), living eyes (cornea shader), multi-file
  character loading (`aman_real.load(blend=...)`, `kit.aman(blend=...)`).
- **Studio modules** (`scripts/studio/`): core, cast, animation (Actor: locomotion, sit/stand, jump/fall, IK reach,
  grab/attach/release, drink with the rim solved to the real lips, gestures, reactions with settle, 17 face presets, blink,
  lipsync), props (~50 with interaction points; external asset import), environments (16), materials (procedural
  PBR), lighting (11 presets, AgX), camera_director (shot recipes, motivated moves, DOF, cut markers, continuity report),
  vfx (x-ray, illustrative organs, flow, fill, ring, arrow, cutaway, exploded, puff, 2D anchors), continuity, render_frames
  (resumable, ETA), storyboard (schema, validator, voice-fitted timeline, post export), executor (storyboard → scene.blend),
  script_engine (10-part structure, Hindi numbers, checks), reference_match (side-by-side + metrics + human column).
- **Post**: 3D-anchored labels, honesty tag, counters (`make_post.py`), new foley (clink, knock, gulp, glow in
  `sound2.py`), and a `finish_cmd.json` for the pipeline.
- **Pipeline + dashboard**: `scripts/pipeline.py` (each step is verified by its output files), `scripts/dashboard.py`
  (local web UI), Windows launchers (install, config, dashboard, new_project, run_pipeline, render_scenes,
  build_characters, analyze_refs, run_tests).
- **Tests**: `tests/run_all.py` (A–N + storyboard/script/FAST-mode checks), `tests/test_blender_suite.py`, `tests/test_animation_poses.py`.
- **Pilots**: `projects/pilot_water` (v1, a hand-written build) and `projects/pilot_water_v2` (v2, built from the storyboard,
  with the review fixes). Both were rendered, inspected and compared with the references (`docs/TEST_REPORT.md`).
Changed:
- CINEMATIC is the default workflow (`config/studio.json`), and EEVEE is the default engine for the laptop. FAST MODE is unchanged.
- `real_head.py` brows are parameterised (thickness/length/lift). The defaults reproduce v1 exactly.
- `mh.py`: age-aware macro targets. Age 25 reproduces v1 exactly.

## v1 (18 Dec 2026)
See `VISHALCARTOONVERSE_CHANGELOG.md` (the original changelog, kept as it was).

## v3.1 — lock / shear-line storyboard (external voiceover)
- `scripts/import_voiceover.py`: align a recorded/ElevenLabs voiceover to the script lines (silence detection + per-line
  syllable-pace DP, optional `alignment_fix.json`); writes narration.wav, timing.json, lipsync.json, alignment.json.
  `pipeline.py voice` uses it when `project.voiceover` is set.
- `scripts/studio/mechanisms.py`: pin-tumbler cutaway (key pins, driver pins, springs, shear line), flat key whose
  profile is its bitting, ancient wooden pin lock, padlock, insert stage. Pin heights are baked per frame from the key
  geometry; a turn opens only if every gap is on the shear line, else it jams (logged in mechanism_report.json).
- Storyboard: scene `mechanisms` list, `prop.point` subjects/anchors, prop `rot`/`scale`; external-voice storyboards may
  contain digits.
- `scripts/animatic.py` (stills animatic with full post) and `scripts/studio/storyboard_doc.py` (STORYBOARD.md).
- Fixes: camera clamp no longer drags insert-stage cameras into the room; float frame in prop aim; continuity prop check
  is one pass over moving props only (build of a 62 s video: ~5 min instead of >40 min).
- New project `projects/taala_shear_line` (37 shots, 62 s).
