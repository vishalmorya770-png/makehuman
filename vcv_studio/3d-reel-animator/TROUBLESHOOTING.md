# Troubleshooting

Every pipeline step writes a log to `projects/NAME/logs/<step>.log`, and a failed step is recorded in `status.json` with the reason.

| symptom | cause | fix |
|---|---|---|
| `Blender not found` | `BLENDER` not set | edit `config_windows.bat`: `set "BLENDER=C:\Program Files\Blender Foundation\Blender 4.2\blender.exe"` |
| `MISSING ASSET: assets/characters/X.blend` | character not built | the six shipped characters are prebuilt. For a new `config/characters/X.json`, set `MH_DATA` to a MakeHuman `data` folder and run `build_characters.bat` |
| `INVALID storyboard: ...` | a typo or an unknown action/shot/prop | the error names it. Valid names: `config/shot_library.json` (shots), `scripts/studio/storyboard.py` (ACTIONS, FACES, VFX, SFX) |
| `digits in narration` | the voice reads "5" badly | write numbers as words in `narration` (`python scripts/studio/script_engine.py num 27`). Captions may keep digits |
| `storyboard has N narrated scenes but timing.json has M lines` | storyboard edited after the voice step | run the `voice` step again |
| voice sounds wrong / pitch error | ffmpeg without rubberband | install the full ffmpeg build (`winget install Gyan.FFmpeg`) |
| Kokoro error / model not found | models not downloaded | run `install_windows.bat` again, or set `KOKORO_DIR` |
| captions show boxes instead of Hindi | Pillow without raqm | `pip install --upgrade pillow` (the Windows wheels include raqm); the font is `templates/test1/fonts/Mukta-ExtraBold.ttf` |
| render is very slow | Cycles on the CPU | use the EEVEE default (`config/studio.json`) and `preview` quality while iterating. On Intel UHD, EEVEE needs a current Intel driver |
| EEVEE: hair renders brown/black | EEVEE can't render the Principled Hair BSDF | fixed automatically in `aman_real.eevee_hair_fix()` (an EEVEE-only output node). If you made a custom hair material, add an EEVEE output |
| eyes look grey / dead | refractive cornea in EEVEE or Cycles without caustics | fixed automatically by `aman_real.eye_fix()` |
| render stopped / PC restarted | — | run `render_scenes.bat` again: frames already on disk are skipped (resume) |
| `final.mp4 failed the spec check` | ffmpeg missing libx264/aac, or frames missing | check `logs/finish.log`; the full ffmpeg build has both |
| x-ray labels point to the wrong place | the camera changed after the build | run the `build` step again (it recomputes `anchors.json`), then `post` |
| continuity report: foot sliding / prop teleport | animation timing overlaps (e.g. a release before a drink ends) | move the action's `at` later; the report names the frames |
| dashboard doesn't open | port in use | `python scripts/dashboard.py 8800` |
| clone voice not working | weights not installed | `scripts/clone/0_setup_clone.bat` on the PC (needs internet once); see `scripts/clone/README_CLONE_HINDI.txt` |
