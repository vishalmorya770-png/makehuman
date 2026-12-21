# Pilot v1 review: "पानी कहाँ जाता है?" (14.47 s, 7 shots)

**Files:** `final.mp4` (1080×1920, 30 fps, H.264 + AAC; rendered at preview 540×960 with Cycles on the CPU, 12 samples, denoised,
then upscaled; the frames took 155 min on 4 CPU cores), `qa/pairs.jpg` (side-by-side with the references),
`qa/REFERENCE_MATCH.md` (measured numbers), `shotlist.json`.

The reviewer is Claude, looking at the actual frames of the MP4. The numbers are from `reference_match.py`.

| shot | what works | what is weak (human review) | fix carried into v2 |
|---|---|---|---|
| s01 wide | real kitchen, readable action (look → reach → grab), push-in | a stool fills the foreground, the ceiling panel is blown out, the frame is pale and white-dominated (brightness 0.53 vs refs 0.30–0.48) | frontal wide with a tighter 36 mm lens, a "warm" kitchen variant (teal cabinets, wood tops, deeper walls) |
| s02 drink | the glass reaches the lips, the head tilts, a gulp is heard, the liquid level drops | the camera is on the drinking-hand side, so the hand covers the face at the sip (the palm sits over the glass; grip is a known limit). Lowering the glass swings the arm out sideways | camera on the far side (face profile + glass at the lips); the glass is lowered to chest height, not swung out; side grip (palm against the glass) |
| s03 question | the glass goes back on the island (prop continuity OK), confused look down at the belly | medium shot after a close-up, little new information | an insert of the glass being put down + a close-up of the confused face (8 shots, mean 1.8 s) |
| s04/s05 x-ray | the glow body, organs, water particles down the esophagus, stomach filling, flow to the vessels, labels pinned to the organs, counter 0→5 मिनट, "illustrative" tag | the room barely darkens (lights dimmed to 22 %, but emissive panels and the AgX look keep it bright), so the glow doesn't pop like the references' x-ray inserts | everything is dimmed to 10 %, emissive set dressing included; measured afterwards: background visibly dark, glow reads |
| s06 reaction | the surprised face reads (brows, eyes, mouth), fast push-in | flat, bright background | warm set + colour grade |
| s07 payoff | laugh, smile | Aman is small in the frame, the island dominates | closer medium, 35 mm |
| whole video | voice-synced cuts (mean shot 2.07 s, refs 1.7–2.7), captions at 70 % (measured 0.697), −14.1 LUFS, true peak −3.9 dBFS, SFX on the actions | **the whole picture is too bright and too desaturated**: every shot fails the brightness (0.51–0.65) and saturation (0.23–0.36 vs 0.38–0.58) ranges. The references are darker, more contrasty, with saturated clothing and set colours. Part of the cause is the v1 post chain (bloom at 55 %) | a reference-matched grade in post (`grade` in `config/studio.json`: bloom 0.15, contrast 1.25, saturation 1.45, gamma 0.88) + the warm kitchen |

**Not fixable in this pass (documented limits):** fingers don't wrap the glass. The characters are more realistic and
less stylised than the references' game-like figures; that difference is intended by the brief ("realistic human characters").
