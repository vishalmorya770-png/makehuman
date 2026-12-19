# Reference forensic analysis (VishalCartoonVerse Cinematic Pro v3)

Analysed 19 Dec 2026 with `scripts/studio/reference_analyzer.py` (frames every second + one per detected shot,
per-shot image metrics, ebur128 loudness) **and** a frame-by-frame human review of the contact sheets in `sheets/`.

> **Input note:** the brief says five reference videos; **four MP4 files were uploaded** in this session
> (`videoplayback.mp4`, `_2`, `_3`, `_4`). The fifth (≈60.4 s, listed in the v1 SKILL) was not in the upload, so
> everything below is based on four videos. Drop the fifth into `analyze_refs.bat` and the summary updates itself.
>
> All four are 360×640 (9:16) at 30 fps with AAC audio. They are internal study material only: the sheets in this
> folder are 180 px thumbnails for the team's own reference. Never publish them, and never copy their characters,
> scripts, channel names, logos/watermarks (ref 4 carries a third-party channel watermark) or exact shots.

| ref | file | length | topic / genre | location(s) | cast |
|---|---|---|---|---|---|
| 1 | videoplayback.mp4 | 71.5 s | safety explainer: "what to do if an elevator falls" | elevator car, shaft, lobby desk, blue diagram void | 1 lead (red polo, khaki) + 3 riders, receptionist, 2 firefighters |
| 2 | videoplayback_2.mp4 | 77.1 s | comedic what-if: "never leaving the toilet" (gadget escalation) | green-tiled bathroom, hallway, street with houses, wooden outhouse, portable toilet | 1 lead (purple hoodie, beard) + crowd, final twist character |
| 3 | videoplayback_3.mp4 | 72.6 s | survival explainer: "stranded in the desert" (numbered tips) | desert dunes, broken-down car, x-ray body, blood-vessel macro | 1 lead (red jumpsuit) + searchers, plane |
| 4 | videoplayback_4.mp4 | 62.7 s | true-story narrative: serial prison escapee | prison cells/corridor, yard fence, home garden, living room, courtroom | lead at 3 ages, father, stepmother, guards, judge, protesters |

## Measured numbers (supplementary — they describe, they do not prove likeness)

| measure | ref1 | ref2 | ref3 | ref4 | average | our target |
|---|---|---|---|---|---|---|
| detected shots | 43 | 41 | 27* | 23* | – | 35–45 per 70 s |
| mean shot length (s) | 1.66 | 1.88 | 2.69* | 2.73* | 2.24 | **1.2–2.2** |
| median shot length (s) | 1.63 | 1.77 | 1.93 | 2.67* | 2.0 | 1.5–1.9 |
| brightness (0–1 luma) | 0.35 | 0.47 | 0.41 | 0.34 | 0.39 | 0.33–0.47 |
| contrast (luma std) | 0.21 | 0.21 | 0.16 | 0.19 | 0.19 | 0.17–0.22 |
| colourfulness | 0.19 | 0.24 | 0.31 | 0.24 | 0.24 | 0.20–0.30 |
| saturation | 0.48 | 0.41 | 0.57 | 0.43 | 0.47 | 0.40–0.55 |
| warmth (R−B) | +0.18 | +0.10 | +0.02 | +0.02 | +0.08 | warm interiors +0.10..0.20, exteriors ~0 |
| edge density (visual detail) | 0.10 | 0.16 | 0.05 | 0.14 | 0.11 | ≥ 0.08 (interiors ≥ 0.10) |
| caption centre (frame height) | 0.70 | 0.70 | 0.71** | 0.78 | 0.70 | **0.70** |
| integrated loudness (LUFS) | −14.6 | −14.3 | −14.1 | −11.2 | −13.6 | −14 |
| loudness range (LU) | 1.9 | 2.6 | 1.8 | 1.9 | 2.0 | ≤ 3 |
| near-silent share | 5 % | 0.8 % | 1.2 % | 0.6 % | 1.9 % | < 3 % |

\* ffmpeg's scene score misses soft/low-bitrate cuts in refs 3 and 4; the 1 fps sheets show cuts roughly every
1–2 s in both, so the human estimate is ~1.6–2.0 s mean. \** ref 3's band includes the top pill row; the subtitle
row itself sits at 0.70.

## Ref 1 — elevator safety explainer (71.5 s, 43 shots)
- **A. Character appearance:** young adult man, short dark hair, red short-sleeve polo, khaki chinos, brown shoes.
  Game-engine realistic (Unreal-like) — believable proportions, slightly smooth "digital human" skin, no stylisation.
- **B. Proportions:** natural adult 7.5-head proportions; hands correctly scaled when holding a phone.
- **C. Face:** realistic geometry, neutral to worried expressions, slight brow raise on fear beats; no extreme cartoon acting.
- **D. Skin:** warm, low-contrast SSS look; specular kept low. **E. Hair:** short, clumped, cap-like but dark and matte.
- **F. Clothing:** solid colours, soft folds baked into the mesh, no cloth sim jitter.
- **G. Environment:** complete elevator car (wood panels, brushed steel, handrails, ceiling light panels, button panel with
  floor numbers), shaft with cables, counterweight, safety clamps (red), lobby reception desk. Dense detail.
- **H. Props:** phone, alarm button, floor indicator ("19"/"20"), cables, clamps, firefighter helmets.
- **I. Lighting:** warm tungsten interior (warmth +0.18 — the warmest ref), ceiling panel as motivated key, soft
  contact shadows, darker shaft with a cool fill.
- **J/K/L. Camera:** wide 3/4 of the car from outside (cutaway wall removed), top-down into the car, low angle up at
  ceiling ("cracks" beat), POV from the floor up the body, macro on clamps, outside-the-shaft tracking with floor numbers
  sliding past. 24–35 mm look for wides, 50–85 mm for faces. DOF moderate.
- **M/N. Animation & acting:** jump attempt (anticipation squat → push → land), lying flat, pressing the alarm,
  calling on phone, prying doors (wrong way), climbing out (wrong way), firefighters levelling the car.
- **O. Object interaction:** finger presses button, hand holds phone to ear, hands in door gap.
- **P. Transitions:** hard cuts, occasional whip; diagram void (blue gradient, character on a slab with red ↓ "50 MPH" and
  green ↑ "5 MPH" arrows) for the physics explanation.
- **Q. Rhythm:** a cut on nearly every phrase (1.66 s mean). **R. Narration:** fast, ~3 words/s English.
- **S. Subtitles:** ONE word at a time, white extra-bold sans with dark outline/shadow, centre at 70 % height. Chapter tag
  top-left (small dark pill: "EARLIER", "REALLY", "IF IT DROPS", "WRONG WAY"). Checklist pills: green ✓ "1. LIE FLAT",
  red ✗ "4. NEVER PRY THE DOORS", top-third of frame.
- **T/U. Sound:** continuous tense bed, impacts/booms on the fall, risers. −14.6 LUFS, LRA 1.9.
- **V. Structure:** myth hook ("in the movies…") → myth debunk with physics → reality (cables, clamps) → numbered do's →
  numbered don'ts → expert rescue → loop back to the opening image.

## Ref 2 — comedic gadget what-if (77.1 s, 41 shots)
- **A–C:** bearded man, purple hoodie with white drawstrings, heart-print boxer shorts; stylised-realistic face (slightly
  larger head, expressive eyes) — the most "comedic" of the four but still 3D-realistic, not toon.
- **D/E/F:** skin with visible beard texture; hair short, matte; hoodie fabric soft with folds.
- **G:** bathroom with green subway tiles, checkerboard floor, wall clock, window; hallway; suburban street with
  houses, trees and lawns; wooden outhouse; blue portable toilet. Highest edge density (0.16) = most props.
- **H:** phone (with screen content), robot arm, tufted leather armchair, water-tank machine with gears, snack
  dispenser, mini-fridge, battery "1%" UI, motorised chair with wheels.
- **I:** bright, soft daylight from the window + warm fill (brightness 0.47, the highest).
- **J–L:** medium front, extreme close-up of face, phone insert macro, POV of own fingers, top-down, wide street,
  low angle on the chair rolling out. Push-ins on reactions.
- **M–O:** arms raised (stretch), phone falls on face (gag), fingers covered in cheese, robot thumb scrolls, chair drives.
- **P/Q:** hard cuts every ~1.9 s; escalation montage. **S:** 1–2 lowercase words, white bold, centre 70 %.
- **U/V:** constant upbeat bed, comedic SFX (motors, clunks, "ding"). Structure: relatable habit → absurd escalation
  (each gadget solves the previous problem) → social consequence → ironic twist ending (someone else is scrolling).

## Ref 3 — desert survival explainer (72.6 s, ~40 shots by eye)
- **A–F:** young man, red one-piece jumpsuit, brown boots; realistic but plain shading. Searchers in orange jumpsuits.
- **G:** endless sand dunes with ripples, scattered rocks, black sedan stuck in sand, deep blue sky, hard sun.
  Lowest edge density (0.05) — the emptiness IS the story; detail is concentrated on sand ripples and the car.
- **H:** water bottle (hero prop, POV hand), signal mirror, car door, shirt.
- **I:** hard desert sun from high, short sharp shadows, blue sky; colourfulness 0.31 / saturation 0.57 (most saturated).
- **J–L:** POV hand holding bottle (opening and closing image = loop), sun flare shot looking up, top-down satellite view
  with white target rings around car/person, extreme close-up of bottle on sand, x-ray torso (blue water level inside the
  body with label "YOUR WATER"), macro inside a blood vessel (red cells), low angle on mirror flash, plane in sky.
- **M–O:** walking in heat (wipes brow), drinking, sitting in car shade, flashing mirror at plane.
- **S:** one word white captions at 70 %; red ✗ "DON'T RATION IT" pill, green ✓ numbered tips "1. DRINK IT",
  "2. STAY WITH THE CAR", "3. GET IN THE SHADE", "4. SIGNAL"; small yellow callout labels with leader line + ring
  ("1 BOTTLE AN HOUR", "STILL HALF FULL"); red (wrong) and green (right) path arrows painted on the sand.
- **V:** myth hook ("don't ration water") → why (body x-ray, blood) → numbered survival steps → rescue payoff → loop.

## Ref 4 — true-story prison escape (62.7 s)
- **A–F:** realistic characters at three ages (child, teen, adult), multiple supporting cast (guards in blue uniform,
  judge in robe, stepmother, protesters). Strong facial detail, stubble, expressive wide-angle close-ups.
- **G:** prison cell block (steel bars, grated floors, bunk beds), red solitary door, razor-wire fence yard, suburban
  garden, living room, courtroom with gavel. Gritty materials (rust, dirt, concrete).
- **I:** low-key, contrasty; dark interiors with practical ceiling lights; cool daylight in the yard; red solitary scene.
- **J–L:** very wide-angle low close-ups (face distorted near the lens), insert on key/file/toothpaste "zip gun", POV
  of hand on bars, top-down of escaping figure, over-shoulder of guard, counters ("#5", "#13", "34 YEARS").
- **S:** 2–4 word phrase captions, white bold, lower (78 %).
- **V:** cold open in the middle of the action → backstory (childhood talent) → inciting incident → escalating attempts
  with a counter → consequence (34 years) → ironic/emotional final image. Fast, no CTA interruptions.

## Common visual language (applies to all four) → see `STYLE_GUIDE.md`
1. Realistic game-engine 3D humans with natural proportions; one strongly colour-coded lead outfit (red/purple) that
   pops against the set and stays identical in every shot.
2. Complete, dense, story-specific locations (never an empty studio, except the deliberate diagram void).
3. A new image every ~1.2–2.2 s; every shot moves (character, prop or camera).
4. Coverage rotates: wide 3/4 → medium → close-up → macro/insert → POV hand → top-down → low angle → cutaway/x-ray.
5. One-word (or 2–4 word) white extra-bold captions with dark outline at ~70 % height.
6. Graphics language: top pills with ✓ (green) / ✗ (red) and numbered tips; chapter tag top-left; red = danger/wrong,
   green = correct/solution, cyan/blue = explanation/inside; leader-line callouts with rings; big counters.
7. Story: hook in the first second, myth/premise → mechanism shown visually → numbered steps or escalation → twist →
   payoff that often loops to the first image.
8. Sound: always-on bed (LRA ≈ 2 LU, < 3 % silence), −14 LUFS, impacts and risers on beats, not on every cut.
