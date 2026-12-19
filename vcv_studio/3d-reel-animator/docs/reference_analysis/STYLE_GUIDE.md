# VishalCartoonVerse common visual style guide (from the reference study)

Machine-readable versions: `config/style_targets.json` (numbers the matcher checks), `config/shot_library.json`
(camera recipes). This page is the human version. Techniques only — never copy a reference's characters, script,
channel name, watermark or exact composition.

## 1. Picture
| element | rule | where it comes from |
|---|---|---|
| Format | 1080×1920, 9:16, 30 fps, 60–75 s | all refs |
| Characters | realistic 3D humans, natural proportions, matte skin with soft SSS, short matte hair, solid-colour outfit that contrasts the set (red/purple/mustard) and never changes inside a story | all |
| Locations | complete, dense, story-specific: walls with trim, practical lights, props on surfaces, floor material with pattern; detail density (edge density) ≥ 0.08 | refs 1, 2, 4 |
| Exteriors | strong sun + blue sky, short contact shadows, textured ground (sand ripples, grass, asphalt) | ref 3 |
| Exposure | mid-key, average luma 0.33–0.47, deep but not crushed blacks (p05 ≈ 0.11) | metrics |
| Colour | saturated (0.40–0.55), warm interiors (R−B +0.1..+0.2), neutral exteriors | metrics |
| Lighting | motivated: ceiling panels, windows, sun; key + soft fill + rim; contact shadows always visible | all |
| Lens | wides 22–30 mm, mediums 35–45 mm, faces 50–85 mm; wide-angle low close-ups for drama (ref 4) | all |
| Depth of field | macro and faces shallow (f/1.4–2), wides deep (f/4–5.6) | all |
| Motion | every shot has movement; slow push-in is the default; handheld for POV; whip for time jumps | all |
| Shot length | mean 1.2–2.2 s, median ~1.7 s, hold ≤ 3.5 s unless a reveal | metrics |

## 2. Coverage cycle (never two neighbours alike)
establishing → medium → close-up → macro/insert → POV hand → top-down → reaction → low angle → demonstration
(x-ray/cutaway/diagram) → back to wide. See `config/shot_library.json` for recipes and reference timestamps.

## 3. Graphics
- **Captions:** 1 word (explainers) or 2–4 words (stories); white extra-bold (Mukta ExtraBold for Devanagari), dark
  outline + soft shadow, centre at **70 %** of the height; one keyword may be yellow `#ffd23f`.
- **Chapter tag:** small dark rounded pill, top-left at 12 % height, white caps ("पहले", "असल में", "गलत तरीका").
- **Checklist pills:** top third; green circle ✓ + "1. लेट जाओ"; red circle ✗ + "4. दरवाज़ा मत खोलो".
- **Callouts:** yellow/cyan label + thin leader line + ring on the object ("1 बोतल/घंटा").
- **Arrows:** red = danger/wrong/force down, green = correct/safe/up, cyan = flow/explanation.
- **Counters:** big numbers for the number that matters ("50 KM/H", "#13", "34 साल").
- **Diagram void:** blue gradient background, character on a slab, arrows + labels (physics explanations).
- **X-ray:** translucent cyan body/object with glowing edges, the inside element coloured (blue water, red problem).

## 4. Story
Hook in the first second (strong image + question) → premise/myth → mechanism shown visually → numbered steps or
escalation → twist ("लेकिन असली twist ये है...") → payoff → loop back to the opening image → short CTA.
Hindi: simple conversational, English words where natural, imagination prompts ("सोचो अगर तुम...").

## 5. Sound
Always-on music bed (LRA ≈ 2 LU, < 3 % silence), voice clearly on top, −14 LUFS integrated, true peak ≤ −1 dBTP;
impacts/booms on falls, risers into reveals, pops on graphics, foley on touches; no whoosh on every cut.
