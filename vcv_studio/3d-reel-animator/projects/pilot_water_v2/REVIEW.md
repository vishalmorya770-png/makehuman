# Pilot v2 review: improved version (14.47 s, 8 shots)

This video was built entirely from `storyboard.json` by the executor and run through the full pipeline
(`python scripts/pipeline.py all projects/pilot_water_v2`; every step is recorded in `status.json`).
Render: Cycles on the CPU at preview 540×960, 12 samples, denoised; 434 frames in 139 min (≈19 s/frame, 4 cores); upscaled to 1080×1920 in the MP4.

## What changed from v1, and whether it worked (checked on the actual MP4 frames)
| v1 problem | v2 change | result |
|---|---|---|
| washed-out picture (brightness 0.51–0.65, saturation 0.23–0.36) | warm kitchen variant + a reference-matched grade, tuned twice: the first grade overshot (brightness 0.23–0.29, saturation 0.63–0.77), the final one is bloom 0.25, contrast 1.10, saturation 1.15 | the s01 hook is now in range on every metric. The real-world shots are in range apart from slightly high contrast (0.236–0.245 vs ≤0.23). Visually, the warm/teal palette reads like the references' saturated interiors |
| x-ray background bright, glow doesn't pop | lights, world and emissive set dressing dimmed to 10 % during the x-ray scenes | dark kitchen behind a glowing body, like the references' x-ray inserts. The numbers flag these shots as "dark/cold": that is intended, and the references' own diagram inserts (ref1 @ 20 s) are cold blue too |
| hand covering the face at the sip | camera on the side away from the drinking hand; side grip; the glass is lowered to chest height | face profile + glass at the lips read clearly. The hand still doesn't wrap the glass (known limit) |
| a stool in the foreground of the wide | frontal wide, 36 mm | the stools are now soft framing at the bottom edge; the ceiling panel no longer burns out |
| slow medium after a close-up | an insert of the glass being put down (hand → glass → torso behind, shallow DOF) | adds a "macro/insert" shot like the references; mean shot 1.80 s (refs 2.24 s mean, 2.0 s median; v1 2.07 s) |
| payoff too loose | closer medium | Aman fills the frame |

## Measured (`qa/REFERENCE_MATCH.md`, `continuity_report.json`)
* 1080×1920, 30 fps, H.264 + AAC, 14.47 s; captions band centre 0.697 (refs 0.66–0.74); −14.1 LUFS, true peak −3.6 dBFS, no silences.
* Continuity: glass never teleports; feet: 0 sliding / 0 floating / 0 sinking frames; no 180°-line crossing, no jump cuts.
* Still outside the reference ranges: contrast slightly high on 5 shots (0.236–0.296), low edge density on the close-ups
  (shallow depth of field blurs the background; the references keep more background detail), and warmth high on the insert.

## Honest assessment
v2 is a clear improvement over v1 and is the visual baseline for production. Compared side by side (`qa/pairs.jpg`), the
lighting mood, saturation, x-ray language, caption style and editing rhythm now sit in the references' family. It is **not** an exact match:
* the references' figures are stylised game-like characters; ours are realistic MakeHuman humans, as the brief asked for
* the references' sets are more cluttered
* the grip on the glass is weaker than a hand-animated shot
* the motion is procedural (good at these shot lengths, but not mocap)

Before any upload, the two facts need Vishal's verification (sources in `storyboard.json`).
