# Reusing the finished sound for the Tavish-style version
- `../sound/narration.mp3`: joined voice, 504.9 s, other channel's name already cut out. Do not re-join the two WAVs.
- `../sound/timeline.json`: `lines` [start, end, text] (0 to 122), `caps` [start, end, text] captions (`*word*` = yellow), `shots` [start, end, line, transition].
- `../sound/mix.m4a`: final mix (-14 LUFS). `sfx.wav` and `music.wav` are separate; the effects follow the shot cuts of the code-drawn version, so re-run `../source/sfx.py` if the cuts change.
- `01_picture_prompts.md`: picture prompts in order of need. 1 to 4 cover the opening (lines 0 to 5, 0 to 22 s).
