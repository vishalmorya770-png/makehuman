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

## v3.2 — new Aman, real lip-sync, natural motion, motion capture (20 Dec 2026)
- **Cartoon-style Aman** (`config/characters/aman_toon.json`, built by `build_characters`; `aman.json` is unchanged):
  bigger amber eyes, rounder nose, thick brows, wavy volume hair (`char_hair` style `wavy_volume`), neat mustache, short
  jaw beard and goatee (`char_hair.facial_hair`, styles `goatee` / `full` / `balbo`, bounded by the measured jaw line so it
  stays off the neck), bright yellow tee (`outfit.top_sheen`). Spec key `eyes` grades the iris. A cast entry can pick a look
  with `"character": "aman_toon"` while keeping its id, so cameras and actions stay the same.
- **Viseme lip-sync**: six new mouth shape keys (pucker, protrude, part, wide, grin, evert); `studio/visemes.py` mixes the
  nine Rhubarb shapes; `scripts/lipsync_visemes.py` runs Rhubarb Lip Sync (free; `scripts/get_rhubarb.py` downloads it to
  `tools/rhubarb`) with the language-independent phonetic recognizer, so Hinglish works. The voice step runs it; without
  Rhubarb the old loudness lip-sync stays.
- **Natural motion**: relaxed rest arms with curled fingers, contrapposto stance with the feet under the hips (changes
  sides every 5–8 s), arm sway that lags the breath, head nods and brow lifts on stressed syllables while talking, new wave /
  explain / scratch-head poses, blink on big head turns, no doubled blinks.
- **Motion capture**: `scripts/mocap_import.py` turns CMU BVH files into upper-body clips; `Actor.mocap` and the storyboard
  action `mocap` play them (amount, speed, mirror, loop). Eight clips in `assets/mocap/` (talking ×3, wave ×2, shrug,
  surprised, point) from the free CMU database (credit in `assets/mocap/CREDITS.txt`).
- `scripts/render_range.py`: render chosen frame ranges of a scene (re-render only the shots that changed).
- `projects/taala_shear_line_v2`: the lock video with the new Aman (mocap explain/wave in s07, s29, s30).

## v3.3: narrator-only, better gestures and expressions (21 Dec 2026)
Removed:
- **Lip-sync is gone.** The narrator speaks for the whole video, so characters never move their lips. Deleted
  `studio/visemes.py`, `scripts/lipsync_visemes.py`, `scripts/get_rhubarb.py` (Rhubarb), `Actor.talk`, `Actor.lipsync`,
  `kit_outdoor.lipsync` and the Rhubarb step of the voice stage. `lipsync.json` is still written by the voice tools, but
  it is now only a loudness envelope used to time body language. In old storyboards, `lipsync` / `talk` actions
  play as `present`, and the validator warns about them.
Added:
- **`present` action** (`Actor.present`): body language while the narrator speaks. The head nods on loud words (a small
  lift first), the brows lift on every other accent, the chest leans in, and hand beats alternate left and right. The
  mouth stays closed with a soft `explaining` face. `args`: `line` (to follow that narration line) or `dur`, `energy`,
  `hands` (default: off when the scene already has a gesture, mocap, point, grab and so on), `face`.
- `Actor.beat`: one conversational hand beat. It has an anticipation dip, then the palm opens and lands on the accent
  with an overshoot, the wrist trails, the chest turns with the hand and the other hand lifts in sympathy.
- Gestures `present` (offer toward a thing), `emphasis` (two beats), `thumbs_up`, `think_chin`.
- Faces `interested`, `curious`, `proud`, `excited`, `impressed`, `smirk`, `explaining`. The talking-mouth `talk` preset
  is removed.
Changed:
- Every gesture now has an anticipation, an overshoot-and-settle, a trailing wrist (fingers up, no drooping hand) and a
  chest turn into the gesture.
- `face()` now pops into an expression: it holds the old face, then overshoots about 10 % and settles. It no longer
  drifts over seconds.
- Idle: the eyes move first, then the head turns and the eyes re-centre. Bigger head turns sometimes come with a blink.
  Head moves come every 1.6–3.2 s instead of 1.2–2.6 s, which is calmer.
- Natural hands: the finger curl cascades from the index (least) to the pinky (most).
- `projects/taala_shear_line_v2/storyboard.json` uses `present` (scene rebuilt, frames not re-rendered).

## v3.4: Blender animation tools: shoulders, moving holds, breathing (21 Dec 2026)
- **Auto shoulder (clavicle)**: `Actor.arm` lifts the shoulder up to ~3 cm and brings it forward a little when the upper
  arm rises above ~45°. It moves the arm pivot and rotates the MakeHuman `clavicle` bone together, so the trapezius rises
  with it and there is no seam. `Actor.shoulder(f, side, up, fwd)` does this by hand. The `shrug` gesture now really shrugs:
  both shoulders rise about 5 cm.
- **Moving holds** (`Actor.alive`, run by the executor for every actor): Blender F-curve **Noise** modifiers on the
  chest, neck and head (0.5–1.4°, slow), fine fast noise on the eyes (micro-saccades), and a **Generator** sine on the
  shoulders for breathing (2.5 mm every 3.6 s). Modifiers add on top of the keys, so all actions stay exactly as keyed.
  The character is never frozen like a statue. Storyboard `project.alive: false` turns it off; `alive_amount` scales it.
- `core.ensure_fcurve(ob, path, idx)`.
- Motion blur: already on in `standard` and `high` quality (shutter 0.4); `preview` and `proxy` stay sharp so they render fast.
