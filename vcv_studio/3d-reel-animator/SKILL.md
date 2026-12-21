---
name: 3d-reel-animator
description: Direct, write and animate 3D story videos for Vishal in Blender from code, with Hindi narration from a local Indian voice bank or Vishal's own CLONED voice (section 1f, Chatterbox Multilingual on his PC) and original characters. DEFAULT is VISHALCARTOONVERSE CINEMATIC MIXED MODE - realistic human characters, reusable Aman lead plus supporting cast, multi-location Blender scenes, 9:16 vertical 1080x1920 at 30 fps, 60-75 s target, educational explainers and cinematic what-if stories, shot-by-shot storyboard, varied cinematic camera coverage, realistic materials and motivated lighting, Hindi/Hinglish narration, short readable captions, in-scene labels/HUD, designed music and SFX, low-resolution preview and QA before final render. Use FAST MODE only when Vishal explicitly requests a quick/simple reel. Fuller modes remain available - (A) studio-style vertical reels, (B) cinematic 16:9 long-form story films, (C) Indian true-story rescue reels with drone dives and HUD labels. Use whenever Vishal asks for a 3D reel or 3D story film, a script or shot list for one, a rescue or what-if story short, a Hindi narrator or character voice, dubbing a script in his own cloned voice, text-to-speech in his voice, a new episode with the skill's characters, or changes to an earlier reel package.
---

# 3D Reel Animator

You turn a story idea into a **render-ready Blender project** for a 9:16 reel. Everything is code: the set, the
characters, every pose, every camera move, the voice, the captions and the sound. The person renders the frames on their
own Windows computer (they have the graphics card) with one double-click, then makes the final MP4 with a second one.
You render only a low-res preview here, to check your own work.

`SKILL` = the folder this file is in. Helper scripts live in `SKILL/scripts/`, complete working examples in
`SKILL/templates/test1/` (6.7 s coin-toss reel, 3 shots) and `SKILL/templates/sample10/` (10 s, 4 shots: shot 4 shows the long-form lighting change, glowing object and rack focus). Projects go in `/mnt/project-files/reels/<short-name>/`.


## CINEMATIC PRO v3 STUDIO (default production system, 19 Dec 2026)

Use this for every VishalCartoonVerse video unless Vishal asks for FAST MODE (section 0a, unchanged). It implements
the creative rules of the section below as code. Read `README.md` for install/launchers and `docs/TEST_REPORT.md` for
what is proven and what is weak.

**References:** four reference videos were analysed for v3 (elevator 71.5 s, toilet comedy 77.1 s, desert 72.6 s,
prison true story 62.7 s; 360x640). The brief mentioned five, but only four were uploaded. See
`docs/reference_analysis/REFERENCE_ANALYSIS.md` (A-V per video), `STYLE_GUIDE.md`, `config/shot_library.json`
(17 shot types, each with reference timestamps and a camera recipe) and `config/style_targets.json`. These videos are for study only:
never copy their characters, wording, logos or watermark, or their exact shots.

**One video = one `projects/<name>/storyboard.json`** (schema `config/storyboard.schema.json`): project (mode
A_educational / B_what_if / C_true_story, narrator, facts with sources), environment, cast, props, and scenes. Each scene has a
beat (10-part structure), narration + captions (`*keyword*` highlighted), actions, expressions, camera
(shot type + overrides), lighting (dim), vfx, sfx, overlays (pill, tag, label anchored to a 3D object, counter, big)
and a transition. Times inside a scene are seconds from the scene start. Scene starts are fitted to the real voice timing,
so cuts never drift from the narration.

Pipeline (`scripts/pipeline.py`, or the Windows .bat launchers, or `dashboard.bat`):
`new` (10-part skeleton) -> write the script (script-making skill, verified facts) -> `validate` -> `voice` (Kokoro
voice bank or Vishal's clone, `timing.json`, `lipsync.json` (loudness envelope only), `timeline.json`) -> `build` (Blender: executor) -> `stills`
(two frames per shot -> `stills_sheet.jpg`: LOOK at it and fix before rendering) -> `render` (resumable, real ETA)
-> `post` (captions at 70 %, overlays, SFX, music, -14 LUFS) -> `finish` (final.mp4, checked with ffprobe for 1080x1920,
30 fps, H.264+AAC) -> `qa` (reference_match: side-by-side pairs + metrics + EMPTY human-review column).

Studio modules (`scripts/studio/`):
| module | gives |
|---|---|
| `cast.character(id, loc, facing)` | aman, priya, ramesh (66, grey), kabir (boy 10), meera (45), vikram (35, uniform); identity in `config/characters/*.json`, prebuilt .blend in `assets/characters/`. New character = new json + `build_characters.bat` (MakeHuman CC0 data, age 8-90) |
| `animation.Actor(R)` | idle, walk/run (stride from leg length, no sliding), turn, sit/stand_up, jump, fall, lie_flat, point, present (narrator-driven body language: nods, brows, hand beats, closed mouth), beat, gestures (explain, present, emphasis, count, shrug, wave, thumbs_up, think_chin, scratch_head, facepalm, stop) with anticipation/overshoot/wrist drag, grab/attach/release, drink (rim solved to the real lips), eat, open_door, press, react (surprised, shock, fear, angry, confused, sad, laugh, happy, thinking) with settle, 23 face presets (pop + settle), blinks, look (eyes lead the head), reach (2-bone IK), fingers |
| `environments.build(name)` | bedroom, bathroom, kitchen, restaurant, elevator, prison, desert, street, hospital, laboratory, office, living_room, landscape, road, car_interior, diagram_void; each with spots, props, bounds, camera anchors, default light |
| `props.make(kind, ...)` | about 50 props with interaction points (`.grip`, `.rim`, door hinge ...); `import_asset` for .blend/.glb/.fbx/.obj |
| `materials.get(name)` | procedural PBR: skin-safe paints, wood, tiles, concrete, metal, glass, water, plastic, ceramic, fabric, leather, sand, asphalt, grass, rubber, food, organic, screens |
| `lighting.apply(preset)` | daylight, desert, sunset, sunrise, indoor_warm, indoor_cool, hospital, night, dramatic, emergency, diagram; AgX Medium High Contrast |
| `camera_director.Director` | the 17 shot types and their moves (push_in(_slow/_fast), pull_out, drift_up, orbit_slow, track_lateral, track_subject, crane_up, handheld, rotate_slow); real lens and DOF with the focus following the aim; cameras kept inside rooms; markers for cuts; 180-degree, jump-cut and rhythm report |
| `vfx` | xray (glow body), organs (ILLUSTRATIVE tract and vessels), flow particles, fill, ring, arrow, cutaway, exploded, stylised puff, `screen_xy` for 2D labels |
| `continuity.check` | foot sliding, floating, floor penetration, prop teleports, identity, camera line |
| `render_frames.py` | resumable per-frame render with a log and ETA; resolution never changed silently |

Rules that stay: show every contact sheet before rendering; never call a match exact without a side-by-side review;
mark simplified science as illustrative; facts in Mode A need a source and Vishal's verification before upload;
no paid services; report missing assets by name (the code raises `MISSING ASSET ...`).

Honest limits (v3): grip close-ups are weak (the fingers curl but don't wrap tightly); motion is procedural, not mocap;
no fluid or smoke simulation; EEVEE was verified here only through a software renderer (the pilots were rendered with
Cycles CPU at preview 540x960 and upscaled; on Vishal's PC use EEVEE at standard 1080x1920); voice cloning needs
the clone weights installed on the PC.

## VISHALCARTOONVERSE CINEMATIC MIXED MODE (NEW DEFAULT, configured 19 Dec 2026)

Use this mode for VishalCartoonVerse unless Vishal explicitly asks for FAST MODE. The uploaded reference videos (v1: five; v3: four were supplied)
are the visual/structural basis. Reproduce their broad production language, not their exact shots, characters, logos,
scripts, or footage. The uploaded videos are approximately 60.4, 62.7, 71.4, 72.5, and 77.1 seconds; all are vertical
9:16, 30 fps, supplied at 360x640 preview resolution. Treat 1080x1920 as the target export, not as a claim about
the source files' original resolution.

### Creative direction
- Character style: realistic human 3D characters with natural proportions, believable skin/hair/clothing materials,
  readable facial expressions, grounded body language and physically plausible object interaction. Avoid toy-like,
  low-poly or exaggerated cartoon proportions unless the topic deliberately calls for a stylized visual gag.
- Main character: retain the existing Aman character as a reusable recurring lead. Do not force Aman into every story.
  Add supporting characters when the premise needs them. Keep each character's face, hair, clothes, scale and voice
  consistent across shots and scenes.
- Content mix: (1) educational explainers that show how a body part, object, machine, process or everyday system works;
  (2) cinematic what-if / hypothetical stories that put a person inside a clear escalating situation. Both share the
  same visual identity and editing language.
- Originality: borrow only broad techniques such as realistic 3D staging, camera coverage, explanatory cutaways,
  on-screen labels, fast visual progression and sound design. Never reproduce a reference video's exact sequence,
  wording, character design, logo, watermark or distinctive composition.

### Default delivery specification
- Shorts: 60-75 seconds; vertical 9:16; 1080x1920; 30 fps; MP4 H.264 + AAC; target -14 LUFS integrated and true peak
  no higher than -1 dBTP. If a platform or project requires a different spec, state the change.
- Long-form is not the default. If requested, plan it separately at 16:9 and use scene-based sequences.
- Render engine: Blender EEVEE for the normal workflow. Use Cycles only for a specific shot when quality justifies
  the render cost and the user's hardware can handle it.
- On Vishal's ASUS ExpertBook-class laptop with integrated graphics, optimize for EEVEE: preview at 540x960 or
  480x854, use 16-32 render samples initially, reduce costly transparent layers/volumetrics, use baked or simple
  lighting, and render final at 1080x1920 only after preview approval. Do not promise GPU render times or photoreal
  results without a test render.
- Use external assets only when their licence and source are known. Prefer original Blender modelling or clearly
  licensed/CC0 assets. Keep asset credits and licence notes in the project. Do not download or bundle unlicensed
  character models, music, textures or footage.

### Visual grammar taken from the five references
- The videos use realistic game-like 3D human characters and complete locations: elevator, home/restaurant-like
  interiors, bathroom, desert, and prison/correctional-facility settings. They mix wide establishing shots, medium
  action shots, face close-ups, POV/hand shots, overhead views, object macros and explanatory inserts.
- Cut on narration phrases and meaningful actions. Aim for a new visual every 1.2-2.2 seconds on average; allow
  longer holds for a reveal, emotional reaction or complicated physical action. Do not force a cut if it harms clarity.
- Build a scene around an action, not a static pose. Every shot should contain character movement, prop movement,
  camera movement, environmental movement, or a purposeful combination.
- Use varied coverage: wide 3/4 establishing; medium two-shot; close-up; macro insert; POV; over-the-shoulder;
  overhead/top-down; low-angle hero; tracking/chase; explanatory cutaway.
- Camera moves: slow push/pull, lateral track, orbit, crane/rise, POV movement, restrained handheld shake for impact,
  and occasional whip-pan/whip-tilt. Keep motion motivated and avoid random camera movement.
- Environments must support the story: build or source the necessary rooms, corridors, vehicles, landscape, furniture
  and props. Do not reuse the same blue studio set for every story.
- Lighting: motivated by the location and time of day. Use a key, fill and rim where appropriate; match colour
  temperature and direction between adjacent shots. Outdoor scenes should have believable sun/sky fill and contact
  shadows; interiors should have practical lights/windows as visible or implied sources.
- Materials: use believable roughness/metalness, fabric folds, skin response and glass/reflection restraint. Avoid
  over-shiny plastic skin and overly smooth props. Use depth of field selectively: macro inserts may be shallow;
  action/wide shots must keep important movement readable.
- Use motion blur sparingly, only where it helps fast movement. Keep faces, hands and important props inside the
  vertical safe area.

### Story structure: mixed content
**Educational explainer (60-75 s)**
1. 0-3 s: visual hook + curiosity question or surprising consequence.
2. 3-12 s: establish the person/object and demonstrate the problem or question.
3. 12-30 s: explain the mechanism in visible steps; use macro shots, cutaways, transparent/X-ray views or simple
   animated diagrams where they clarify the science.
4. 30-48 s: show a consequence, misconception, failure, comparison or unexpected detail.
5. 48-63 s: answer/payoff with a clear visual demonstration.
6. Final 3-5 s: relevant comment question and subscribe CTA, without interrupting the payoff.

**Cinematic what-if story (60-75 s)**
1. 0-3 s: immediate high-stakes image and a clear "what if?" premise.
2. 3-15 s: introduce the character, place and rule/constraint.
3. 15-35 s: escalate through 2-4 distinct actions or obstacles.
4. 35-52 s: complication, reversal or near-failure.
5. 52-66 s: resolution/payoff that visually answers the premise.
6. Final 3-5 s: concise CTA or an audience question.
For fictional scenarios, label as a fictional/imagined scenario when viewers could mistake it for a real event. For real
events, research and fact-check before writing, distinguish documented facts from reconstruction, and label 3D
recreations clearly.

### Script and storyboard rules
- Write natural Indian Hindi/Hinglish, using simple everyday Hindi and familiar English terms where they sound natural.
  Avoid overly formal or difficult Hindi. Narration should sound like a lively Indian presenter, not a translated textbook.
- Hook in the first sentence. Use curiosity, stakes, a surprising comparison or an "imagine if you..." prompt.
- Every narration line must have a corresponding visible action or visual explanation. Never leave a factual sentence
  supported only by generic footage.
- Use humour where it fits the premise; do not insert jokes into serious safety, medical or real-tragedy content.
- Write 75-115 spoken words for 60-75 seconds depending on pauses, character dialogue and delivery speed. Time the
  final script against generated audio; do not force a fixed word count.
- Storyboard each shot with: shot ID; in/out time; narration/dialogue; location; character(s); action; prop; shot size
  and angle; camera movement; lighting; VFX/graphics; caption; music/SFX cue; asset requirement.
- Target roughly 28-45 shots for a 60-75 second short, but let action and comprehension determine the actual count.
- Each shot must have a clear focal subject and one primary visual idea. Keep continuity: screen direction, eyelines,
  prop position, character wardrobe and lighting must match between adjacent shots.

### On-screen graphics and captions
- Captions: bold, high-contrast, short phrases (usually 1-4 words), lower-middle safe area; highlight one important
  keyword when useful. Use Devanagari by default; use Roman Hinglish only if requested or if a specific proper noun
  needs it. Captions must not cover faces, hands or the key demonstration.
- Labels, arrows, measurements, counters and simple HUD graphics should appear in the 3D world or as clean overlays
  only when they improve understanding. Use a consistent colour logic: red = danger/problem, cyan/blue = mechanism
  or neutral explanation, green = solution/success. Do not colour-code arbitrarily.
- Use x-ray/glass/transparent cutaways for mechanisms inside objects or bodies. Keep them anatomically or mechanically
  accurate; label simplified illustrations as illustrative when needed.
- Avoid excessive emoji, bouncing text, unnecessary transitions and overlays on every cut.

### Voice and sound
- Default narration: use Vishal's own cloned voice only when he explicitly chooses it for that project; otherwise use
  the best-fitting voice from the existing local voice bank (Arjun for a clear young male narrator is the starting
  option). Do not assume the clone is enabled or available in every environment.
- Character dialogue can use distinct voice-bank entries where appropriate. Keep character voices consistent.
- Music should support the scene's emotional arc and remain clearly below speech. Use ducking, not a fixed loud bed.
- Add designed foley/SFX for meaningful actions: footsteps, cloth, object handling, door/mechanism sounds, impacts,
  whooshes for motivated transitions, risers for reveals and a restrained payoff cue. Do not add a whoosh to every cut.
- Mix target: about -14 LUFS integrated, true peak <= -1 dBTP. Check speech intelligibility on phone speakers and
  headphones. Do not over-process the cloned voice; preserve natural dynamics and de-ess only as needed.

### Production and quality-control pipeline
1. Topic brief: define audience promise, format (explainer or what-if), key factual claims, and ending payoff.
2. Research: for science, health, safety, law, current events or real stories, verify claims using reliable sources.
   Do not invent statistics, dates, names, or causal explanations. Keep source notes with the project.
3. Script: write and time the narration; separate narrator lines from character dialogue.
4. Character/asset plan: list reused characters, new characters, locations, props, animation rigs and licensed assets.
5. Storyboard: complete shot table before building; every line maps to a shot/action.
6. Build: create scene files by location/sequence; reuse Aman and assets where continuity allows.
7. Animate: block body/prop/camera motion first; add facial acting, fingers, cloth details and secondary motion only
   after the blocking reads clearly.
8. Voice and edit: generate narration, align captions to audio, then place music, ambience and SFX.
9. Preview: render a low-resolution contact sheet and short preview; inspect every shot for clipping, intersections,
   missing props, wrong eyelines, unreadable text, frozen characters and abrupt camera moves.
10. Final: render 1080x1920, 30 fps; check full playback, captions, audio loudness, black frames, missing frames and
    export settings before delivery.

### Delivery checklist
- `final.mp4` (only when the final render has actually completed and been checked)
- `preview.mp4` (label as preview; never present it as final)
- `project.blend` plus per-scene `.blend` files where applicable
- `narration.wav`, `audio_mix.wav`, `timing.json`
- `storyboard.md` and source/asset licence notes
- thumbnail and YouTube title/description/hashtags when requested
- `render_settings.txt` and a Windows render `.bat` file if the project is intended for Vishal's PC
Never claim that a render, preview, audio mix or file has been generated unless it exists and has been checked.

### Workflow configuration
The machine-readable defaults are in `config/vishalcartoonverse_cinematic.json`. The storyboard template is
`templates/vishalcartoonverse_cinematic/storyboard_template.csv`. Use these files as the source of truth for new
projects. Existing FAST MODE templates remain available as a low-complexity fallback.

## 0a. LEGACY FAST MODE (use only when Vishal explicitly requests a quick/simple reel)
Use this for every new reel unless he asks for Mode A/B/C detail. One pass, minimum work, his time and yours.
**Rules (his words, keep them):**
- Render with **EEVEE only** (no Cycles), **1080x1920, 30 fps**. Final length **30-45 s max**.
- Reuse **one character rig, one environment, one material set**. Change **only camera angles** per shot (one camera, one lens).
- Simple, stylised, **flat-shaded** sets and props. No heavy textures, no particles, no hair/cloth sims. Exception: the
  character Aman is photoreal by Vishal's later ask (18 Dec 2026, section 2); his hair is static strands, not a sim.
- **Skip research, sources, long explanations and extra options. Do not ask him questions**: make reasonable choices and
  say what you chose in one line each.
- **Storyboard first** (shot, time, camera, narration), then build straight from it without waiting for approval.
- **480p preview first, check it yourself, fix, then deliver** the final package.
- **CTA in the last 3-4 s:** narration and captions "वीडियो पसंद आया तो सब्सक्राइब करें और कमेंट में अपने सुझाव बताएँ" plus the
  Subscribe end card (`scripts/make_endcard.py`).
- **Voice: arjun** (or his own cloned voice when he asks: section 1f, made on his PC), auto subtitles in Devanagari (from the script's caption chunks, timed by voice2).
- **Deliver only:** final .blend, voice file, preview video, render settings (plus the skill files when he asks). No summary,
  no recap of steps. The report is a few lines: what's ready, the one-line choices, what he does next (render).

**Pipeline (template `templates/fast36/`, ~45-60 min of your time end to end, ~40 min of it the preview render):**
1. Copy `templates/why34` (or the older `fast36`) to `~/proj/<name>/`. Write the story: 9-10 lines, ~85-95 words, last
   line = the CTA (speed 1.25, gap 0.2, caps as in the template), `speed` 1.12, `gap` 0.1, one `*keyword*` per caption chunk.
   Storyboard = **one shot per caption chunk (~1 s, see 0b)**, a constant 32 mm lens, the CTA one held shot.
2. Voice: `KOKORO_DIR=~/kokoro ~/tvenv/bin/python SKILL/scripts/voice2.py <proj>` with `"voice": "arjun"` → narration.wav,
   timing.json. (A literal one-take render, `scripts/onetake.py`, exists but its line boundaries land on commas and
   "..." pauses, so subtitles drift; voice2 makes every line in the same session with the same voice and settings and
   joins them, which sounds like one take and keeps the subtitles exact. Say that in one line.)
3. `~/tvenv/bin/python SKILL/scripts/make_post.py <proj>` (keyword captions, pills/counters + overlays.json, and the
   sound v2 mix of 0b: voice_fx.wav + audio_mix.wav at -14 LUFS), then `make_endcard.py <proj>`, then `audio_compare.py`.
4. Edit `build_fast.py`: SHOTS list (camera start/end, look-at start/end per shot), poses on story beats (`sec(cap(i,j))`
   lands on a caption chunk), the prop's flight functions. Run it with `KIT_DIR=SKILL/scripts runb.py build_fast.py` → `reel.blend`. Everything is inside:
   - one camera keyed BEZIER at the shot start and CONSTANT at the shot end, aimed by TRACK_TO at one keyed empty
     (a "tracking" shot bakes camera = prop + offset per frame);
   - subtitles and the end card are emission/transparent image planes parented to the camera at 0.3 m, sized to fill the
     frame (h = 36/lens*d, w = h*9/16), shown by hide_render keys, images packed;
   - the mixed audio is a packed VSE sound strip, output FFMPEG MPEG-4/H.264 + AAC, so `blender -b reel.blend -a` writes
     the finished MP4 with sound and subtitles. Blender 5: set `image_settings.media_type = 'VIDEO'` before `'FFMPEG'`.
   - engine BLENDER_EEVEE, 32 TAA samples, Standard view, motion blur off, `file.pack_all()`.
5. Check stills (`scripts/stills.py reel.blend review/st 25 8 <frames>`, two per shot, 6x3 sheet with ffmpeg tile),
   fix framing, rebuild. Usual fixes: subject at the frame edge (move the look-at, not the lens), a limb drifting toward
   the next pose key during a shot (add a hold key at the shot end), a window box through a door.
   Give every camera overlay its own depth (end card 3% behind the subtitles), or the coincident planes hide each other.
6. Preview: EEVEE and Workbench cannot run in this container (no GPU/EGL), so render the 480x854 check with Cycles CPU,
   4 spp + denoise, 4 chunks in parallel with 1 thread each (`scripts/preview_chunk.py reel.blend prev f0 f1`, about
   0.45 fps total), then `ffmpeg -framerate 30 -i prev/p%04d.png -i audio_mix.wav -c:v libx264 -crf 23 -pix_fmt yuv420p
   -c:a aac -shortest preview_480p.mp4`. Check a 1.5 fps sheet + loudness, fix, re-render only the bad frames.
7. Deliver: reel.blend, narration.wav, preview_480p.mp4, render_settings.txt (+ `1_render_eevee.bat`). He renders with
   one double-click on his PC (EEVEE, about 1-3 min for 36 s on a mid GPU).

## 0b. Reference-trained pacing, picture and SOUND (from Vishal's five uploaded reference videos, 18 Dec 2026)
He sent six vertical explainer reels (32-110 s) and said our audio was the weak part. They were studied from stills
(contact sheets, cut detection) and from audio measurements (ffmpeg ebur128 + numpy, `scripts/audio_compare.py`),
because you can't listen or watch: say that in one line. What they do is now the default in FAST MODE. Learn the
techniques; never copy their characters, channel names, logos, scenes or footage.

**Picture: what they do**
- **A cut every ~1 s.** Measured 49-61 cuts/min in the tightest two, median shot 1.0 s in the long one (our old reels:
  ~15/min, 3.6 s shots). Rule now: **one shot per caption chunk** (`post.json "cuts"` = every chunk start minus 0.05 s,
  the CTA is one held shot). One camera still, just keyed per shot: alternate wide / close / macro / top-down / side /
  chase so two neighbours never look alike.
- **Word-by-word captions**, 1-3 words, bold sans, lower-middle, with **one keyword coloured** (yellow). In the script
  write `*word*` (or `*two words*`) inside a caption chunk; make_post draws it in `cap_hl` (default `#ffd23f`).
- **X-ray / glass cutaways**: the object freezes mid-air as a translucent cyan model with glowing edges, and the hidden
  cause appears inside it (a red weight ball, a glowing part). Build: copy the mesh, emission + transparent mix
  (`glow(name, hex, strength, alpha)` in `templates/why34/build_why.py`) + a WIREFRAME-modifier copy for the edges.
- **Colour code**, always the same: **red = problem / danger / force pushing down**, **cyan = the explained thing /
  air / self**, **green = fixed / good / up**. Arrows are a cylinder + cone, emission, kept upright in world space.
- **Motion graphics on top**: label pills with a coloured dot (top 10 %), **big counters** for the number that matters
  ("2 मी" in red vs "22 मी" in green), checklists, "NOT TO SCALE" tags, scope/circle POVs, striped danger zones.
  In `post.json "overlays"`: `{"kind":"pill","text":..,"dot":"#ff4d4d","t0":..,"t1":..,"y":0.10,"size":48}` and
  `{"kind":"big","text":..,"color":..,"t0":..,"t1":..,"y":0.16,"size":150}`. make_post writes `captions/overlays.json`
  and the build puts each one on the camera (depth 0.995 x the subtitles).
- **Moving air / flow**: small stretched emissive dashes looping along lanes over the surface, baked per frame in the
  model's local space (they follow its tilt), fading in and out with `sin(pi*phase)`.
- **Replays and comparisons**: show the failure, explain it on the x-ray model, show the failure again (replay), then the
  fix, then a big real-world payoff (here: a real airliner's elevator doing the same job).
- **Endings**: a direct question or ask ("comment below") + subscribe/follow card. Ours: the fixed CTA line + end card.

**Sound: what they do that we didn't (measured), and the new targets**
| measure | references | our old mix | new target / what we do now |
|---|---|---|---|
| loudness | about -14 LUFS (one at -7) | -14 | -14 LUFS integrated, true peak below -1 dBTP |
| music under the voice | never stops, floor only 7-13 dB under the median | sparse sine plucks, 17 dB under | full bed: kick, clap, hats, sub bass, off-beat pluck, wide pad (`sound2.music`), `bed_db` -11, ducked 6 dB under speech |
| low end (sub < 80 Hz share) | -8 to -17 dB | -24 dB (thin) | kick + sub bass, about -14 |
| voice presence 2-5 kHz | -13 to -16 dB | -20 dB (dull) | presence EQ +4 dB at 3.4 kHz, about -14 |
| air 6-12 kHz | -12 to -18 dB | -21 dB | high shelf +6 dB at 7 kHz, exciter, de-esser; about -18 |
| stereo | wide (side/mid -16 to -38 dB) | mono | pad, hats and whooshes panned; voice centre; about -21 dB |
| crest (punch) | 10-13 dB | 15.7 dB | bus compressor + two-stage limiter; about 12.5 |
| silence | 1-6 % of the time near-silent | 25 % (TTS pauses) | pauses inside a line squeezed to 140-200 ms (`voice2 tighten`), bed fills the rest |
| speech rate | 4.4-5.7 syllable peaks/s | 3.9 | Kokoro `speed` 1.12, `gap` 0.1 -> 4.6-4.9 |
| sound effects | designed: whooshes, impacts with low boom, risers into reveals, UI pops on every label, a soft bell on the answer; NOT on every cut | sine beeps | `sound2` SFX: whoosh, swish, impact/boom, riser, pop, ding, tick, each through a small room reverb |
| voice | human voice-over, F0 range 12-17 semitones | Kokoro TTS, 24 kHz (nothing above 12 kHz), ~12 st | presenter chain below; honest limit: a local TTS voice stays flatter than a human. His own recording through the same chain is the real upgrade |

- **Presenter voice chain** (ffmpeg, in `scripts/sound2.py`): `highpass 85 -> -2.5 dB at 260 Hz (mud) -> +4 dB at
  3.4 kHz -> +6 dB high shelf at 7 kHz -> aexciter (rebuilds the missing top) -> compressor 4:1 at -24 dB, 3 ms
  attack -> deesser -> limiter`. Output `voice_fx.wav`.
- **Mix** (`sound2.mix`, run automatically by make_post when `"sound": "v2"`, the default): voice + bed ducked by an
  envelope follower on the voice (`duck_db`) + SFX scaled to the voice RMS (`sfx_gain`), bus compressor 3:1, lowpass
  17.5 kHz (kills hiss), then loudness to -14 LUFS in two passes with a limiter at -1 dBFS. `"cut_whoosh": false` for
  1 s cuts (a swish on every cut is too busy; the references don't do it). `"music_drop": [t0, t1]` drops kick and
  clap just before a reveal (pair it with a `riser` that ends on the reveal and a `ding` on it). `"mood"`: `curious`
  (Am F C G) or `bright` (C G Am F), `"bpm"` ~100-110.
- **SFX placement rules**: whoosh on a throw or a scene jump, impact on a hit, pop on every pill/label/counter as it
  appears, riser 1.2 s into a reveal + ding on the answer, swish on a quick move or flap. Gains 0.5-0.9.
- **QA every mix**: `~/tvenv/bin/python SKILL/scripts/audio_compare.py audio_mix.wav [a reference wav]` prints tone
  shares, speech peaks/s, pauses, bed floor, stereo width, crest. In range = -14 LUFS, bed floor -7 to -10 dB, crest
  11-13 dB, sub about -14, presence about -14, air -15 to -19, side/mid -18 to -25 dB. Then a spectrogram look
  (`ffmpeg -lavfi showspectrumpic`) for hiss bands.

**Template `templates/why34/`** (33.6 s, 29 shots, the reference-trained explainer "कागज़ का जहाज़ ज़मीन में क्यों
घुसता है?"): `script.json` (caption chunks with `*keyword*`), `post.json` (cuts, overlays, sfx, sound v2), `build_why.py`
(school ground + Aman + real paper plane with trailing-edge flaps + glass x-ray model at G0 with weight ball, arrows and
airflow dashes + a flat low-poly airliner with a moving elevator; shot list of 29 entries, `('track', offset)` for chase
shots, `('jet', ...)` for shots locked to the airliner). Steps are the FAST MODE pipeline with build_why.py in place of
build_fast.py. Story pattern for any "why does X happen?" short: hook question + the failure (0-3 s) -> x-ray reason in
red (3-10 s) -> replay of the failure -> "इलाज?" beat with riser + ding -> the fix in close macro -> x-ray of why the fix
works in cyan/green -> the success with a big counter -> real-world example -> CTA.

## 0. Setup (once per computer/session)
```
python3 -m venv ~/bvenv && ~/bvenv/bin/pip install bpy          # Blender 5.3 as a Python module (~430 MB), Cycles on CPU
python3 -m venv ~/tvenv && ~/tvenv/bin/pip install numpy scipy soundfile pillow kokoro-onnx
mkdir -p ~/kokoro && cd ~/kokoro && \
  curl -sSLO https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/kokoro-v1.0.onnx && \
  curl -sSLO https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/voices-v1.0.bin
```
- ffmpeg must have `rubberband` (`ffmpeg -filters | grep rubberband`) for the voice bank; on Windows `winget install Gyan.FFmpeg` (full build) has it.
- bpy's Python version must match (bpy 5.3 = Python 3.13). EEVEE (and Workbench) do not run here (no GPU/EGL); Cycles CPU does.
- Font: `Mukta-ExtraBold.ttf` (OFL, Devanagari + Latin + ₹) is in `SKILL/templates/test1/fonts/`. Pillow must report
  `features.check('raqm') == True`, or Hindi matras break.
- Run a Blender script here with `~/bvenv/bin/python SKILL/scripts/runb.py build_scene.py [-- args]` (sets `__file__`).
  On the person's PC the same file runs as `blender -b -P build_scene.py`.

## 1. The style (from frame-by-frame analysis of the two reference reels)
Take the **look and the grammar**, never another channel's characters, logo, script or shots.

| element | rule |
|---|---|
| **Story** | 2nd/3rd-person micro-story or process: "you bet your friend...", "she cut it open... then...". Hook in line 1, escalation, a twist, a punchy end. 20-60 s. |
| **Cuts** | A new shot on (almost) every narration phrase: 0.8-2.5 s per shot, mostly hard cuts; now and then a whip-pan with motion blur. Picture changes ~0.08 s **before** its line. |
| **Camera** | Never static: slow push-in, slow orbit, rise, or tracking the moving prop. Angles rotate through: wide 3/4 establishing, macro prop, face close-up, POV hands ("you"), top-down overhead, low hero, over-the-shoulder. |
| **Focus** | Very shallow depth of field. Macro shots: f/1.2-1.8, the prop razor sharp, the face behind a soft blob. Wides: f/2-2.8. |
| **Set A: studio** | One saturated colour everywhere (sky blue `#36a2e2`): seamless cyclorama (no horizon line), table and stools in a deeper shade of the same hue. Characters wear the complementary colours (yellow/orange/red). |
| **Set B: real place** | Outdoor/realistic set (snow, grass, water, mountains, blue sky with clouds) when the story is about a real process or place. |
| **Light** | High-key and glossy: big soft warm key front-left, strong cool rim from behind (separates the subject from the same-colour background), soft fill; light bounce tinted by the set colour. Slight bloom on highlights. |
| **Characters** | Expressive, readable acting, slightly exaggerated: head scratch, fist pump, puffed cheeks, wide eyes looking up at a coin, blinks every 2-4 s, nothing ever frozen. Hands and props are heroes in close-ups. |
| **Infographics** | Live **inside** the 3D scene: glowing green numbers (`₹20`, `x2`), arrows, translucent coloured zones on the table, stacks that grow. They pop in with overshoot on the word that names them. |
| **Captions** | White, extra-bold sans, thin dark outline + soft shadow, centred at ~72% of the height, 1-3 words, change with the voice. Hindi: Mukta ExtraBold. No emoji, no colour words. |
| **Sound** | (Reference files had no audio track.) Use: clear narration, a soft whoosh on cuts, a sound for each prop action (coin flick, clink), a sparkle on a win, a light music bed far under the voice. |

## 1b. Mode B: cinematic long-form (from the 6-minute reference, ~95 shots)
Same studio pipeline, but you are the **writer, director, DP and animator** of a small film. 16:9, 1920x1080, 24 fps.

**Script (write it like a film, not a list of facts)**
- Premise in the title: an ordinary person + a magic object + a rule with a catch ("one wish, but..."). The audience must
  understand the rule early (show it written on the object or a note, read aloud).
- Acts: hook (0-20 s: the object appears, glowing) -> the rule (a readable insert, slow pan) -> the want (who they
  love, what they'd wish for) -> the wish and its price -> the catch bites (a reaction close-up held long) -> a choice or
  sacrifice -> resolution with a time skip -> a final image that echoes the first one.
- Emotion is carried by small acts (a hug, a kneel, a hand on a note, a child's drawing), not by explanation.
- Write narration + dialogue in Hindi; each line names the shot it plays over. 140-160 Hindi words per minute; leave
  silent beats (1-2 s) on reactions.

**Direction and camera**
- Average shot 3-5 s (holds on faces up to 6-8 s); ~15 shots per minute. Cut on action or on a look.
- Coverage per scene: establishing wide -> medium two-shot -> over-the-shoulder shot / reverse shot for dialogue ->
  close-ups for reactions -> **inserts** (the object, the name glowing on it, the handwritten note, a photo album).
- Signature moves: slow push-in on realisation; **rack focus** from object to face (`dof.focus_distance` keys, not a
  focus object); doorway framing from a dark hallway (voyeur); low angle from inside an object (piano, box);
  macro pan across handwritten text with heavy blur at the edges; aerial establishing of the neighbourhood that
  changes season (snow -> green) for a time skip; final shot seen through/reflected in the magic object.
- Eye lines and screen direction stay consistent across a dialogue (180-degree rule).

**Lighting (motivated: every light has a source in the world)**
- Interiors: warm tungsten practicals (bedside lamp, fairy lights, tree lights) 2700-3200 K, deep red/plum walls;
  windows give cool blue night fill. Exteriors at night: blue moonlight + warm windows/car lights; snow sparkle.
- The magic object is a light source: emission + a small point light, orange-red, lighting faces from below when it
  matters (see Shot 4 of the 10 s sample: studio lights fade to 10 %, world to 0.06, coin glows, eyes look down).
- Teal-orange contrast, soft rim on every character, gentle haze/bokeh from background lights, crushed but not
  black shadows. Golden-hour or overcast-blue exteriors for day.

**Animation**: subtle, weighted acting (breathing idle, weight shifts, slow head turns, blinks, eye darts), big moments
saved for the story beats (hug, kneel, tears). Never a frozen character in frame.

**Sound**: the reference is mastered loud (about -12 LUFS) with almost no silence: a continuous music bed that changes
mood with the acts, dialogue/narration on top, foley for every touch, a drone/sting at the twist (`mystery` sfx,
`music_end` to cut the bed for the reveal).

**Build long-form in sequences**: one `build_seqNN.py` per scene (30-60 s each, its own set and cameras), each with
its own scene.blend and frames folder; `make_post.py` per sequence, then join the sequence MP4s with ffmpeg concat.
Realistic sets (bedroom, street, snow) need furniture/props: build simple ones from primitives, or use CC0 asset packs
the person downloads (Poly Haven, Kenney, Quaternius) after you check the licence.

## 1c. Mode C: true-story rescue reels (from three Indian rescue reels, 59-75 s each)
Studied from stills and audio measurements (the words were not transcribed). Take the grammar, never the channel's name,
logo, end card, script or shots. Stories you write are original; a real event needs checked facts and sources, and say
"3D recreation" on screen. A made-up story says "kaalpanik kahani" on screen.

| element | rule |
|---|---|
| **Look** | Realistic game-engine 3D (sunlit cliffs, rivers, tunnels, cable cars, forests to the horizon), natural colour, real places in India. Night grade (blue, dark) for time skips. |
| **Story** | A real-seeming rescue in 60-75 s: place + stakes in line 1 ("300 feet upar..."), the trap, why it's hard (numbers), the plan, the moment it almost fails, the save, the payoff (count "41/41", an award, "asli tasveer" photo, end card). |
| **Cuts** | Very fast: about 1.8 s per shot on average, never longer than ~3 s without a big camera move. |
| **Camera actions** | FPV / drone dive down a cliff or into a valley; aerial establishing with a slow orbit; whip pan or whip tilt (6-8 frames, motion blur) to the next subject; POV (inside a pipe, from the ledge); over-the-shoulder; low hero angle as the rescuer arrives; top-down on the plan; handheld shake on impacts. |
| **HUD motion graphics (in the 3D scene)** | Dashed white measuring lines with end ticks and a distance label ("300 FEET", "2.5 ft"); white rings and target circles around the subject that pulse; short caps labels ("ROPE", "DARAAR"); a green glow or outline on the hero/object; red for danger (crack lines, a red ledge). They pop in on their word. |
| **Hologram cutaway** | Black void, blue wireframe copy of the set (cliff, tunnel, terrain), the danger in red, the plan drawn in glowing green (rope, pipe, path), little holo figures. 3-4 s, explains the plan. |
| **2D overlays** | Location pill at the top (dark rounded pill, coloured dot, white caps: "UTTARAKHAND, INDIA · 2023", "AGAR CHHOOTA TOH..."); a big counter ("41", "41/41", "24 h"); gold award text at the end. |
| **Captions** | Roman-script Hinglish, white bold, dark shadow, 2-4 words, centred at about 66-70 % of the height. |
| **Audio (measured)** | Mastered loud: -12 LUFS integrated, loudness range only ~2 LU, near-silence 1-2 %. Fast energetic narration (voiced ~65 % of the time, ~4.5 syllable peaks/s). A constant low tense music bed (drone + pulse) that lifts to a major swell at the save. SFX: wind bed, risers into reveals, crack + boom + rumble on the failure, whooshes on whips, ticks on HUD pops. |

**Script recipe (Mode C)**: 55-75 Roman-Hinglish words per 20 s; numbers spoken and shown ("300 FEET"); one character line
in their own voice at the emotional turn; end on a short payoff line that the counter or "BACHA LIYA!" repeats.

**Build recipe**: `kit_outdoor.py` (section 5b). One camera per shot, `shot()` markers; HUD objects use `face_cam` and
`pop_in`; the hologram shot hides the real set (scale characters to 0.0001, key world strength and sun energy to 0) and
shows wireframe copies (`Wireframe` modifier on a copy of the cliff, emission blue); the failure beat uses `shake`, debris
with keyed falls and spins, dust spheres (alpha 0.15) and a red `flash` in post.

**Realism**: Aman is now photoreal (MakeHuman CC0, section 2). For more realism still: MetaHuman in Unreal (the
person's own Epic account), plus mocap. Sets can get much closer
with CC0 scans (Poly Haven rocks, Quixel if the person has access) and a Cycles GPU render.

## 1d. Voice bank (local, free: Kokoro Hindi voices blended + ffmpeg rubberband pitch + EQ/compression)
`SKILL/scripts/voices.json`, `voicebank.py`, test clips in `SKILL/voice_bank/` (`all_voices_demo.wav` plays all nine).
You can't hear them: the person picks by ear. Measured median pitch is given so you can keep voices apart.

| name | who | Kokoro mix | speed | pitch (st) | fx | median F0 |
|---|---|---|---|---|---|---|
| ananya | young woman, clear, friendly | hf_alpha | 1.00 | 0 | warm | 208 Hz |
| meera | calm, trustworthy, news-like woman | hf_beta | 0.97 | 0 | warm | 188 Hz |
| kavya | girl / teen, quick and playful | alpha .6 + beta .4 | 1.07 | +2.5 (formant shifted) | warm | 232 Hz |
| sunita | mother / aunt, deeper and warm | beta .7 + alpha .3 | 0.93 | -2 | warm | 175 Hz |
| arjun | young man, direct, clear | hm_omega | 1.00 | 0 | warm | 123 Hz |
| rohan | friendly, a little lighter | hm_psi | 1.02 | 0 | warm | 135 Hz |
| kabir | boy / teen, energetic | psi .6 + omega .4 | 1.08 | +2.5 (formant shifted) | warm | 151 Hz |
| dada | old man, slow and heavy | omega .7 + psi .3 | 0.88 | -3 | old | 116 Hz |
| **bhairav** | **narrator, heavy deep voice** | omega .8 + psi .2 | 0.94 | -5.5 (formant shifted) | narrator (low shelf, compression, short room echo) | 101 Hz |

- Narrator for Mode C: bhairav at `speed` ~1.1-1.15 (the references are fast). Characters: speed 1.0-1.05.
- `script.json` lines take `"voice"`, `"text"` (Devanagari, for the voice), `"caps"` (any script, for the screen),
  optional `"speed"`, `"gap"`, `"vol"`. `voice2.py <proj>` writes `narration.wav` (48 kHz), `timing.json` and
  `lipsync.json` (per-frame loudness for every line; used only to time `present` body language. **No lip-sync:** the
  narrator speaks the whole video and characters keep their mouths closed).
- New voice: add an entry to voices.json (blend 1-3 Kokoro voices, pitch -6..+4 st), run `voicebank.py OUT NAME "text"`,
  measure F0, and let the person listen before using it. Heavier narrator: pitch -6.5, speed 0.9. Their own recording
  always beats these: replace narration.wav and keep the caption timing, or use his cloned voice (1f).

## 1f. Clone voice: any script in Vishal's OWN voice (18 Dec 2026; he confirmed the reference is his own voice)
Free, local, no training. `SKILL/scripts/clone/`: `prep_ref.py` (pick the cleanest 10 s), `engine.py` (Chatterbox
Multilingual, MIT licence, Hindi, zero-shot cloning, Perth watermark), `dub.py` (script -> audio), `app.py` (browser TTS
app on 127.0.0.1), Windows `0_setup_clone.bat`, `1_awaaz_taiyar.bat`, `2_dubbing.bat`, `3_tts_app.bat`,
`README_CLONE_HINDI.txt`, `script_example.txt`. His voice: `SKILL/voice_bank/clone/vishal/ref.wav` (+ ref_2, ref_3,
refs_preview.wav, report.json), cut from his 8.6 min recording (YouTube-style m4a, music bed under most of it).
- **Where it runs:** Chatterbox on his PC only. This sandbox can't reach huggingface.co or download.pytorch.org (403);
  Chatterbox, XTTS-v2, F5-TTS and IndicF5 all ship weights only through Hugging Face. If a later session can reach it,
  `pip install chatterbox-tts==0.1.7` (needs torch 2.6) and run dub.py here.
- **Sandbox route (works here, 18 Dec 2026): Kokoro words + kNN-VC voice swap, v2 "sounds like a person".**
  `scripts/clone/sandbox_clone.py script.txt OUTDIR` -> line_NNN.wav, clone_raw.wav, clone_studio.wav, clone_report.json.
  Uses `knnvc_convert.py` (kNN-VC, pitch-aware matching) and `expressive_src.py` (phrase-wise Kokoro, his pause pattern,
  wanted pitch contour by emotion/punctuation, WORLD nudge for josh/drama only). Script lines may start with
  [shant]/[normal]/[josh]/[drama]; put emotion in the text too ("!", "...", "?") because punctuation shapes the pitch.
  Matching set = his clean speech, `voice_bank/clone/vishal/target/*.wav` (2.8 min from the music-free windows; ref.wav
  kept out for testing; cache `matching_set_v2.pt` = WavLM frames + his F0, rebuilds in ~15 s). Setup per container:
  `pip install torch torchaudio librosa soundfile kokoro-onnx pyworld "setuptools<80"` (pyworld's import needs
  pkg_resources) + `pip install --no-deps s3prl resemblyzer webrtcvad-wheels`;
  `mkdir ~/knn && curl -L -o ~/knn/WavLM-Large.pt https://github.com/bshall/knn-vc/releases/download/v0.1/WavLM-Large.pt`
  and the same for `g_02500000.pt` (the prematched vocoder name 404s); Kokoro as in section 0. Speed on 4 CPU cores:
  ~40 s for 4 lines incl. model load. Old non-zip checkpoints (the vocoder, resemblyzer) are read with
  `safe_legacy_load` (whitelisting unpickler); never use torch.load(weights_only=False) on downloaded files.
  **Why v1 sounded robotic** (Vishal: "robotic, AI fake"): one-shot Kokoro rhythm, plain frame matching ignored pitch,
  and a heavy chain (exciter, +4 dB boosts, 4:1 compression). **v2 fixes, measured** (resemblyzer cosine vs held-out
  ref.wav; WORLD dio F0): his voice vs itself 0.88-0.89. v1 raw 0.863 / studio 0.817, F0 std 4.6 st, range 14.7 st.
  v2 raw 0.867 / studio 0.844, std 5.6, range 16.5 (his ref 4.6/14.6, his long recording 5.7/17.3); output pitch follows
  the wanted contour at r 0.90-0.95; pauses median 0.31 s (his 0.26). Short 2 s lines score lower (~0.72) by nature.
  WORLD resynthesis alone costs ~0.03 similarity, so only josh/drama lines get it, and only when his frames sit > 1.5 st
  below the wanted pitch (his recording has few excited high notes; more lively clean speech in target/ fixes that).
  No breaths added: his recording has almost none (edited out). Limits: 16 kHz vocoder (less air), Kokoro still decides
  the words' rhythm. Samples: `reels/voice_clone_sample/vishal_clone_sample.wav` (v1), `vishal_clone_sample_v2.wav`
  (+ `_raw`, `v2_script.txt`: 3 lines + 1 drama line).
- **How the model listens:** `prepare_conditionals` uses the first 10 s of ref.wav for timbre and the first 6 s for the
  speaking style (tokens). So one clean, lively 10 s clip in the wanted mood beats a long noisy file. Max ~1000 speech
  tokens (~40 s) per generation, so dub.py splits lines into sentences (<=170 chars).
- **prep_ref score** (per 10 s window, snapped to pauses): floor gap (speech minus the pause level; music beds raise the
  floor), side/mid for stereo input (music is wide, voice centred), speech 60-92 %, no pause > 0.9 s, no clipping,
  steady level, median pitch within 2.5 st of the main voice (skips a guest or a clip). His file: floor gap median 31 dB
  (music) vs 50-52 dB in the 3 chosen music-free windows (7:01, 5:56, 3:58), main voice ~167 Hz (yin), F0 range of the
  chosen clips 14-17 st (a lively human read; Kokoro measured ~12 st). Light clean-up only (highpass 60, -20 LUFS, fades),
  no denoiser, since a denoiser changes the timbre the model copies.
- **Styles** (`[style]` tag at the start of a txt line, or `"style"` per line in script.json): shant (exaggeration .35,
  cfg .55, temp .7), normal (.5/.5/.8), josh (.7/.35/.8, reel presenter), drama (.95/.3/.85, short lines only).
  Higher exaggeration speeds speech up; the lower cfg keeps the pace natural.
- **Automatic QA per chunk, because nobody listens in the loop:** speaker similarity to ref.wav with Chatterbox's own voice
  encoder (cosine; aim >= 0.80, flag < 0.75), 2.8-7.5 syllables/s (catches hallucinated or cut-off takes), no dead air
  > 1.2 s. Up to 3 takes per chunk with new seeds, best kept. Reports: `dub_report.json` / `clone_report.json`.
- **Text rules:** numbers in words ("तीन सौ"), English words in Devanagari, 1-2 sentences per line. dub.py warns on digits.
- **Outputs:** txt mode -> `dub.wav`, `dub_studio.wav` (presenter EQ, compression, -16 LUFS), `lines/NNN.wav`, timing.json.
  Project mode (`dub.py PROJECT --voice vishal`) -> `narration.wav` 48 kHz, `timing.json`, `lipsync.json`, the same
  format voice2.py writes, so build scripts and make_post/sound2 work unchanged (sound2 still applies its own chain).
- **A reel in his cloned voice (flow):** 1) write script.json as usual (voice2 with arjun is fine for a draft timing),
  2) send him the project folder or just script.json; he drags the folder onto `2_dubbing.bat` (style josh for reels),
  3) he sends back narration.wav + timing.json + lipsync.json (+ clone_report.json), 4) check the report (similarity,
  durations), then build the scene, subtitles, mix and preview from those files, skipping the voice step.
- **Speed:** NVIDIA GPU roughly real-time or faster; CPU only, several minutes per 30 s (not measured; tell him it's slow).
- Clone only a voice the person says is their own or has the speaker's permission. If a new reference looks like
  someone else's (a channel download, a guest), ask whose it is first.

## 1e. Time estimates (tell the person before starting)
| job | my time | their render (RTX 3060-class, 1080p) |
|---|---|---|
| 10-15 s sample / single scene, existing character + studio | ~1-1.5 h | Cycles 25-60 min, EEVEE 10-20 min |
| 30-45 s vertical reel, 12-20 shots, existing assets | ~3-5 h | Cycles 2-4 h, EEVEE 30-60 min |
| a new character or a new set, first time | +1-2 h each | - |
| Mode C 20 s rescue reel, new outdoor set + new characters + hologram | ~4-6 h | Cycles 1-2 h, EEVEE 15-30 min |
| Mode C 60-75 s rescue reel, 35-45 shots | ~8-12 h (two or three sessions) | Cycles 3-6 h, EEVEE 45-90 min |
| a new voice for the bank, or a voice re-take | ~10-20 min | - |
| long-form script + shot list (3-6 min) | ~1-2 h | - |
| long-form production, per finished minute | ~4-6 h (one sequence per session) | Cycles 4-8 h, EEVEE 40-90 min |
Weaker or laptop GPUs: 2-3x longer, or use EEVEE. These are estimates; say so.

## 2. Character: AMAN, the only one (photoreal, locked; 18 Dec 2026)
The skill has **one** character, made so he fits any video. Sheet: `/mnt/project-files/reels/character_sheet/aman_character_sheet.png`
(front, 3/4, side, back, 7 expressions, x-ray looks, colours; re-render with `render_views.py` + `compose_sheet.py` there).
- **Aman (`kit.aman`)**: photoreal everyday Indian man, ~28, 1.76 m, made to match Vishal's reference stills (realistic
  CG adults in a mall): short dark side-parted hair `#0e0c0b` (130k real hair strands), light stubble, fair wheatish
  skin `#b68d6f` with pores and subsurface scattering, brown eyes, mustard-yellow crew-neck tee `#c59529`, black
  jeans `#222224`, white sneakers (cupsole, seam line, laces) (Vishal's final colour choice, 18 Dec 2026). Clothes have hems with
  stitch lines and textures that stick to the cloth when he moves. Original person, not a copy of anyone. Voice when
  he speaks: **rohan** (narrator stays arjun).
- Built from the **MakeHuman CC0** base body (mixed Indian/South-Asian macro settings) + procedural skin, hair and clothes.
  Files: `scripts/aman_real.py` (runtime loader), `assets/aman_real.blend` (~14 MB, eye texture packed),
  `scripts/aman_real_build/` (builder; a rebuild needs a MakeHuman clone, path in env `MH_DATA` = `.../makehuman/data`:
  `MH_DATA=... ~/bvenv/bin/python scripts/runb.py scripts/aman_real_build/build_aman_real.py assets/aman_real.blend 130000`).
- `R = aman('Aman', loc, facing_deg, seated=False, look='real', colors=None, scale=1.0)`; standing: `R.root.location =
  (x, y, R.hip_height)`. Same pivot names as before, so templates key them the same way. Arms rest down by default.
- Looks: `look='xray'` (cyan glass body for "inside the body / why" shots; uses the hidden full body `BodyXray`),
  `'xray_red'` (the problem), `'xray_green'` (the fix). Other outfits: `colors={'shirt': '#1f3a5f', 'pants': '#222'}`.
- Face: shape keys (blink, eye_wide, eye_slit, brow_up, brow_down, brow_inner, smile, open, sad, press, sneer, lift).
  `expression(R, kind, frame)` with neutral | happy | talk | surprised | worried | angry | eyes_closed;
  `blink(R, frame)`, `mouth(R, frame, 'smile'|'open')` (no lip-sync: the narrator speaks).
- Hair, brows and lashes are curves bound to the head (Deform Curves on Surface), so they follow every head turn.
- Costs: a scene build takes ~75 s here; hair adds render time. For crowds, re-colour Aman; don't add new characters
  unless Vishal asks.
- Known limits: sneakers still show faint toe shapes, no cloth-wrinkle sim, expressions are subtle, arm poses from older
  templates may clip props (check stills), EEVEE look not checked here.

## 3. Workflow for each reel
1. **Plan (one message, then wait for "chalo / build it")**: title; narration in Hindi, one line per cut, with its caption
   chunks (`अमन ने | दस रुपये की | शर्त लगाई`); the shot list, one line each: template (section 4), what moves, which
   word it lands on; set (studio colour or real place); length. ~2.2-2.8 Hindi words per second.
2. **Project**: `cp -r SKILL/templates/test1 /mnt/project-files/reels/<name>` and copy `SKILL/scripts/{kit.py,aman_real.py,render.py,1_render.bat,0_rebuild_scene.bat}` and `SKILL/assets/aman_real.blend` into it (the character won't load without both). Mode C: also copy `SKILL/scripts/kit_outdoor.py`.
3. **Voice + timing**: edit `script.json` (per line `voice` from the bank in 1d, `text`, `caps`; global `speed`, `gap`, `lead`, `tail`),
   then `KOKORO_DIR=~/kokoro ~/tvenv/bin/python -I SKILL/scripts/voice2.py <proj>` (writes lipsync.json too; the older
   single-voice `voice.py` still works) -> `narration.wav`, `timing.json`
   (line starts/ends; caption chunks placed by length inside each line). If the person sends their own recording,
   replace narration.wav and hand-fill timing.json. You cannot listen to the voice: say so, and offer their recording.
4. **Scene**: rewrite `build_scene.py` (keep its skeleton): read timing.json, `cut` times = line start - 0.08 s,
   `sec(t)` -> frame; build set, characters, props, one camera per shot, `shot(cam, frame)` markers; key every pose
   on the frame of its word (`sec(L[i]['caps'][j]['start'])`) with anticipation (a small opposite move 4-6 frames
   before) and overshoot (1.1x, settle 4 frames later). End with `ease_all()`, save, `pack_all()`.
5. **QA stills here**: `runb.py build_scene.py --still <frames...>` (PCT=40, SPP=16 by default) -> `review/`; hstack them into
   one sheet and LOOK (section 6). Fix and repeat. Never ship a frame you haven't looked at.
6. **Preview**: `~/bvenv/bin/python SKILL/scripts/runb.py SKILL/scripts/render_here.py <proj>/scene.blend /tmp/prev/ 1 <last> 40 16`
   (start, end, percent, samples; ~8 s/frame on 4 CPU cores at 40 %, ~6.5 s at 30 %/12 spp for Mode C: say how long). Run in the background while you do step 7.
7. **Post**: write `post.json` (`cuts` in seconds, `sfx` events: whoosh | flick | clink | win | pop | mystery | rumble | crack | wind | riser | boom | tick,
   `music` true | "tense" (+ `music_lift` seconds), `music_gain`, `cap_y`, `cap_size`, `overlays` (pill / big), `flash`, `loudness`),
   then `~/tvenv/bin/python -I SKILL/scripts/make_post.py <proj>` -> `captions/*.png`, `audio_mix.wav`,
   `2_finish.bat`, `finish.sh`. Make the preview MP4 with the same chain: copy preview frames into `<proj>/frames/`,
   run `finish.sh`, rename to `preview_lowres.mp4`, then delete `frames/`. Check the preview's sheet once more.
8. **Package**: update `README_HINDI.txt` (story, shots, frame count, time estimates), zip the project without
   `frames/`, `review/`, `__pycache__`, `*.blend1` -> `/mnt/project-files/reels/<name>.zip`. Attach the zip and the preview.
9. **Report** (Hindi, short): what the reel is, that the preview is low-res and the real render is theirs, the 3 steps
   (install once, `1_render.bat`, `2_finish.bat`), anything you couldn't check (voice pronunciation).

## 4. Shot templates (camera recipes; `kit.camera(lens, fstop, focus)` + `aim(cam, target)` + keyed locations)
| template | lens / f-stop | move | use for |
|---|---|---|---|
| **Establish** | 28-35 mm, f/2.2 | 3/4 front, chest-height, push-in 0.5-0.7 m over the shot | first shot, new place |
| **Macro prop** | 60-85 mm, f/1.4 | tracks the prop (aim at it), drifts up; face/torso huge and blurred behind | coin, note, tool, food |
| **Face react** | 50 mm, f/1.8 | slow push to the eyes | "he loses", shock, joy |
| **POV hands** | 24-28 mm, f/2 | camera at eye height of "you", hands enter from bottom edge | "you pick heads", doing a task |
| **Top-down** | 35 mm, f/2.8 | straight down, slow rotate 5-10 deg | table maths, layout, counting |
| **Low hero** | 24 mm, f/2 | below eye line, just above the table top (hide the legs), push + slight orbit | win, reveal, final line |
| **Infographic** | 35-50 mm, f/2.8 | glowing number/arrow pops on its word (scale 0 -> 1.25 -> 1), faces camera (`TRACK_TO`, `TRACK_Z`) | amounts, x2, totals |
| **Whip** | any | 6-8 frame fast pan, motion blur, cut on the blur | time jump, "but..." |
| **FPV dive** | 20-24 mm, f/4 | starts high and far, dives toward the subject with a slight bank, slows into a hover | Mode C opening, "300 feet upar" |
| **Aerial orbit** | 28-35 mm, f/5.6 | 20-40 deg orbit, high, looking down | place establishing |
| **Hologram** | 24-35 mm | slow orbit around the wireframe set, black world | the plan, distances |
| **Impact** | 24-35 mm, f/2.8 | `shake()` 0.5-1 s, debris falls past the lens | the failure beat |

## 5. Kit API (`scripts/kit.py`)
- Scene: `reset(res, fps, samples)` (Cycles, Standard view transform instead of AgX for saturated colour, motion blur on),
  `cyclorama(color)`, `world(color, strength)`, `studio_lights(center, key, rim, fill)`, `area(...)`.
- Props: `table(loc, top, h, color)`, `stool(loc)`, `coin(name, r, t, symbol, font)`, `glow_text(name, text, font, color, strength, size)`,
  `rbox(...)`, `sphere(...)`, `capsule(...)`, `mat(name, color, rough, metal, sss, coat, emit, emit_str)`.
- Character: `aman(name, loc, facing_deg, seated, look, colors)` (section 2) -> Rig with pivots `root, spine, neck, head,
  sh_L/R, el_L/R, hand_L/R, hip_L/R, knee_L/R, foot_L/R, eye_L/R, mouth_smile, mouth_open, harness` (pivots drive a
  MakeHuman armature; brows and lids are face shape keys, so use `expression`/`blink`, not pivots).
  Pose arms by **direction**, never by guessed angles: `pose_arm(R, 'R', frame, upper_dir, fore_dir, hand_euler)`
  (character frame: faces -Y, up +Z; mirror for the left arm with x -> -x). Proven poses in the template:
  rest on table, show coin by the face, thumb flick, cheer with fists up.
  `blink(R, frame)`, `mouth(R, frame, 'smile'|'open')`, head/spine with `k_rot`, faces with `expression(R, kind, frame)`.
- Animation: `k_loc`, `k_rot`, `k_scale`, `k_show(ob, frame, visible)` (props swap: a coin in the hand vs a coin in
  the air), `sec(t)`, `ease_all()`. Cameras: `camera`, `aim`, `shot(cam, frame)` (timeline markers switch cameras).
- `render.py` (on the PC): picks OptiX > CUDA > HIP > oneAPI > Metal, else CPU; `--quality preview|final`
  (16/96 samples, 50/100 %), `--engine cycles|eevee`, `--start/--end`. Writes `frames/0001.png...`.
- `make_post.py`: captions as full-frame transparent PNGs (raqm-shaped Devanagari), synth SFX + music bed + mix,
  ffmpeg chain = lanczos scale to 1080x1920, bloom (highlights -> blur -> screen 0.55), light vignette, caption overlays
  timed by `enable=between(t,...)`, x264 CRF 18, AAC 192k, faststart.

## 5b. Outdoor kit (`scripts/kit_outdoor.py`, `from kit import *; from kit_outdoor import *`)
- World: `sky(sun_elev, sun_azim, strength, sun_power, sun_color)` (multiple-scattering sky + sun lamp).
- Materials: `rock_mat(...)` (noise colour ramp + bump), `ground_mat`, `emit_mat(name, color, strength)`, `matte_black`.
- Terrain: `cliff_face(name, width, top, sub, material, rough)` (grid with transforms applied, two Y displacements in
  LOCAL space; never leave object scale unapplied or the displacement and wireframes stretch), `plane`, `rock`,
  `forest(n, xr, yr, seed, scale)` (linked meshes, cheap), `hills(y, n, seed, color)` for the haze line, `big_tree`.
- Rope: `rope(name, pts)` (poly curve), `k_rope_point(r, i, frame, co)` (key a point, e.g. to a harness world position),
  `draw_on(curve, f0, f1)` (bevel factor draw-on).
- HUD: `face_cam(ob, cam)`, `label(name, text, loc, size, cam, color)`, `dashed_line(name, p0, p1, dash, gap, ...)`,
  `ring(name, loc, r, cam, color)`, `pulse(ob, f0, f1)`, `pop_in(ob, f)`, `visible_between(ob, f0, f1)`.
- Motion: `shake(cam, f0, f1, strength, scale)` (noise modifier with a frame range).
- Hologram: `holo_figure(name, loc, material)` (the character is `kit.aman`).
- `make_post.py` Mode C extras: `overlays` pill (text, dot colour, t0, t1, y, size) and big (counter text, colour),
  `flash` (colour, alpha, duration), `music: "tense"` with `music_lift`, `loudness` -13 LUFS default.
- QA stills of any frames: `runb.py SKILL/scripts/stills.py scene.blend review/ 30 16 1 50 120` (pct, spp, frames).

## 6. QA checklist (every sheet, every frame)
- **Readable at phone size**: the subject fills >= 1/3 of the frame except in the establishing shot; nothing important in the caption band (62-82 % height) or the top 8 %.
- **Colour**: set is one saturated hue; skin is warm, not grey; no washed-out frames (if washed: lower light power, keep Standard view).
- **Focus**: the thing the line talks about is sharp; macro backgrounds are soft.
- **Continuity**: props move with the hand holding them; nothing appears before its cause; coin side/symbol consistent.
- **Bodies**: no arms through the table or torso, hands touch what they hold, eyes not crossed, hairline above the brows.
- **Infographics**: fully in frame, facing the camera, pop on the right word.
- **Timing**: cuts land just before each line; poses hit their word; something moves in every frame.
- **Captions**: 1-3 words, one yellow keyword, matras correct (check a caption still), on the word being said.
- **Pacing**: a new angle about every second; no two neighbouring shots alike; nothing hidden behind a tree or inside a
  canopy (check every shot's still: a black or all-green frame means the camera is inside or behind an object).
- **Sound**: `audio_compare.py` numbers in the 0b ranges; the bed never stops; SFX on labels and hits, not on every cut.
- **Mode C**: HUD lines and labels fully in frame, never through rock; the hologram shot shows no real set; captions
  stay clear of the location pill (top 6-13 %); the failure beat has shake + debris + flash + boom together;
  final loudness about -13 LUFS.
- Tell the person what you caught and fixed.

## 7. Honest limits and the upgrade path
- Aman is photoreal (MakeHuman CC0) but animated by keyed pivots, not mocap. For mocap-smooth motion: free clips
  (Mixamo, needs a free Adobe account, which is the person's to open), retargeted onto the MakeHuman armature `*_Rig`.
  Ask before relying on any asset whose licence you haven't read.
- Here (no GPU) a full-quality render takes hours; that's why the PC renders. Previews here: 40 %, 16 samples.
- You can't hear the voice or watch the video: you check stills, sheets, pitch/loudness numbers and timing. Say so.
- The clone model (1f) can't be downloaded in this sandbox: his PC makes the cloned voice; you check its reports.
- Reference videos: study them from stills and audio measurements; uploading them anywhere is not allowed. Whisper
  transcription needs its model downloaded first; if that's blocked, say the words weren't transcribed.

## Never
Copy another channel's characters, logo, name, end card, script or exact shots; present a made-up story as true; draw a known character; post or upload anything;
use paid AI video/voice tools or spend credits unless the person asks; overwrite a past project without asking;
ship a frame you haven't looked at.
