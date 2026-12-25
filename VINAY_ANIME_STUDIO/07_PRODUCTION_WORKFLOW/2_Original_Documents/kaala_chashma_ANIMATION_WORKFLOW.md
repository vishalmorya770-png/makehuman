# Animation workflow, step by step

1. **Script.** Vishal's script, split into 123 narration lines.
2. **Voice.** Two recordings, joined. The other channel's name was cut out of the ending.
3. **Timing.** Start and end of every line, caption and shot are in `02_SCRIPT_AND_NARRATION/timeline.json`. Both versions use it.
4. **Pictures.** Code-drawn version: characters and places are drawn by code. Painted version: pictures are made in Gemini or ChatGPT from the prompts in `12_GENERATION_PROMPTS`.
5. **Cut-outs (painted version only).** Enlarge 4x (`upscale.py`), remove the grey background (`cut.py`), split the running pose into joints (`cutall.py`). The results are `sprites` and `art.npz`.
6. **Animation.** Code-drawn: `story1.js` has scenes 1 and 2, `story2.js` scenes 3, 4 and the mirror, `story3.js` scenes 5, 6 and the ending. Painted version: `film.py` and `shots.py`, opening in `anim.py`.
7. **Sound.** `sfx.py` makes effects on the shot cuts, `music.py` or `score.py` makes music, `mix.py` joins them with the voice.
8. **Check, then render.** Look at one frame of every shot before the full render.

## To change something

- A character's colours or clothes: `cast.js` (search for the name, for example `aarav`).
- A place: `places.js`. A shot: find its narration line, `line(12, ...)`, in the story files.
- A painted-version shot: its line in `shots.py`.
- A painted picture: make a new one with the same prompt, attach `02_aarav_front_v1.png` for Aarav, and save it under a new version name.

The painted look means cinematic anime pictures with soft light, mist and depth. Aarav is the hero. File and folder names with `tavish_style` or `tavish-style` mean only this painted look: Tavish is a separate character and is not in this film. Two style reference pictures are in `01_PROJECT_OVERVIEW/style_reference`; they are not part of this film.
