# Cinematic Pro v3: actual test report (19 Dec 2026)

**Test machine:** cloud Linux container, 4 CPU cores, 15 GB RAM, no GPU. Blender 5.3.1 run as a Python module (`bpy`).
Cycles on the CPU. EEVEE only runs through Mesa llvmpipe software rendering here: it works, but the first frame took about 9 min to
compile shaders, so the pilots were rendered with Cycles. **Not tested on the target laptop** (ASUS ExpertBook P1, Intel UHD):
the EEVEE timings for it in `config/studio.json` are estimates.

## 1. Automated tests: `python tests/run_all.py` → `tests/results/TEST_RESULTS.md`
Result: **20 PASS, 0 FAIL, 0 ERROR, 1 SKIP.**

| brief | test | result | measured |
|---|---|---|---|
| A | A1 v1 Aman asset via the v1 kit API | PASS | original `assets/aman_real.blend` loads, expressions work |
| A | A2 six characters through cast | PASS | identity stored on each root |
| A | A3 multiple characters in one scene | PASS | 4 at once |
| B | B1 walk | PASS | 2.0 m in 66 frames, ankles 0.073–0.114 m (no float/sink). The slide detector counts 34 frames where a low foot moves >1.5 cm/frame. It can't tell a low swinging foot from a sliding planted one, so walking needs a visual check (the pilots have no walking) |
| B | B2 action library | PASS | run, turn, sit, stand_up, jump, point, 7 gestures, 9 reactions, fall |
| C | C1 facial | PASS | all 12 face shape keys present; 17 presets, blink and lipsync key real values |
| D | D1 environments | PASS | all 16 build, with spots and bounds |
| E | E1 object interaction | PASS | glass 0.088 m from the hand while drinking; back on the table at z = 0.920 |
| F | F1 camera director | PASS | 16 of 17 shot types keep the head in frame; `pov` looks at the hands by design (head out of frame) |
| G | G1 lighting/materials | PASS | 11 presets, all material presets build |
| H | H1 educational VFX | PASS | x-ray swap keyed, 10 organ/vessel objects, flow particles, fill, ring, arrow, cutaway, exploded, puff |
| I | I1 Hindi narration | PASS | Kokoro voice bank, 48 kHz, non-silent; 9 voice presets |
| J | J1 voice cloning | **SKIP** | clone scripts present, but the kNN-VC/Chatterbox weights are not installed in this container. To be run on the PC with `scripts/clone/0_setup_clone.bat` |
| K | K1 subtitles | PASS | every chunk starts inside its spoken line, in order, ≤4 words, PNGs exist |
| L | L1 sound | PASS | −14.1 LUFS, true peak −3.6 dBFS, 10 SFX, 7 cuts |
| M | M1 vertical render | PASS | scene 1080×1920 @ 30 fps; real frame rendered (proxy 25 %) |
| M | M2 final MP4 | PASS | 1080×1920, 30 fps, H.264 + AAC, 14.47 s = narration |
| N | N1 full workflow | PASS | `pipeline.py all` on pilot v2: validate, voice, build, stills, render, post, finish, qa all done, with their files |
| — | S1 storyboard validation | PASS | a broken storyboard is rejected with named errors (unknown shot, unknown actor, digits in narration) |
| — | S2 script engine | PASS | 10-beat skeleton, Hindi numbers (5 → पाँच, 1200 → एक हज़ार दो सौ) |
| — | P1 FAST MODE intact | PASS | v1 templates and scripts present, they compile, and the original Aman asset is there |

**Bugs found by the tests and fixed:**
* the material cache kept dead references after a scene reset; this would have crashed any session that builds two scenes
* a jump-cut false alarm between the close-up and the x-ray shot; fixed by giving the shots different sizes

## 2. Pilot animation checks: `tests/test_animation_poses.py`
A contact sheet of walk, grab, drink, release, surprised, fear, point, laugh, shrug and sit was reviewed visually. After the fixes, all actions read correctly.
Found and fixed:
* reactions never relaxed
* pointing crossed the body
* the glass tipped while held
* the mouth position was guessed instead of measured from the lip vertices
* the grab used a top grip (changed to a side grip)

**Remaining weakness:** the fingers don't wrap the glass. Hand close-ups during the drink look wrong, so pilot v2 films the sip from the far side.

## 3. Real pilots (MP4s inspected frame by frame and compared with the references)
| | v1 `projects/pilot_water` | v2 `projects/pilot_water_v2` |
|---|---|---|
| built by | hand-written build script | `storyboard.json` → executor (full pipeline) |
| shots / mean length | 7 / 2.07 s | 8 / 1.80 s (refs 2.24 mean, 2.0 median) |
| render | 434 frames, 155 min, Cycles CPU 540×960 | 434 frames, 139 min, same settings |
| brightness (refs 0.30–0.48) | 0.51–0.65 on every shot: too bright | 0.28–0.43; the x-ray shots are dark on purpose |
| saturation (refs 0.38–0.58) | 0.23–0.36: washed-out | in range or slightly high |
| continuity | OK | OK: 0 foot-slide frames, glass never teleports |
| audio | −14.1 LUFS / −3.9 dBTP | −14.1 LUFS / −3.6 dBTP |
| human verdict | readable story, weak look | clear improvement; the visual baseline |

The details are in `projects/pilot_water/REVIEW.md`, `projects/pilot_water_v2/REVIEW.md` and their `qa/` folders (pairs.jpg, REFERENCE_MATCH.md).

## 4. Not available / not proven
* The **fifth reference video**: the brief mentions five, but four were uploaded.
* **Voice cloning run**: weights not installed here (J1 SKIP).
* **EEVEE on the target laptop**: not measured. EEVEE here is software-only.
* **Final 1080×1920 native render**: not done. The pilots are preview renders upscaled to 1080×1920. Use `render_scenes.bat` with `standard` on the PC.
* **Fluid/smoke/fire simulation**: not implemented. Stylised puffs only.
* **Motion capture**: none. All animation is procedural or keyed.
* **External asset import** (`props.import_asset` for .glb/.fbx/.obj): code path present, but no external asset was tested.
* **Facts in the pilot**: sourced but not yet verified by Vishal.
