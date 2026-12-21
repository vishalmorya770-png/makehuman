# VishalCartoonVerse Cinematic Mixed Workflow

This is an additive configuration layer for the existing `3d-reel-animator` skill.
It preserves the original Blender scripts, voice tools, templates, Aman asset, and legacy FAST MODE.

## Selected direction
- Realistic human 3D characters.
- Mixed content: educational explainers + cinematic what-if stories.
- Aman is a reusable recurring lead, not mandatory in every video.
- Five uploaded reference videos guide broad visual grammar only.
- 9:16, 1080x1920, 30 fps, 60-75 seconds for Shorts.

## Files
- `SKILL.md`: updated default mode and full production rules.
- `config/vishalcartoonverse_cinematic.json`: machine-readable settings.
- `templates/vishalcartoonverse_cinematic/storyboard_template.csv`: shot planning template.

## How to use
1. Open `SKILL.md` and follow `VISHALCARTOONVERSE CINEMATIC MIXED MODE`.
2. For each new video, create a project folder and copy the storyboard CSV.
3. Fill a shot row for every visual beat before building the Blender scenes.
4. Reuse the existing scripts where they fit; do not assume every existing FAST MODE builder supports complex multi-location scenes.
5. Preview at 540x960 or 480x854 first. On integrated graphics, keep EEVEE effects and samples modest.
6. Render final 1080x1920 only after checking the preview.

## Important technical honesty
This ZIP is a configured workflow and production brief, not a completed cinematic video generator.
The existing scripts/assets are preserved, but the new multi-location realistic workflow still requires shot-specific Blender scene
building, suitable rigs/assets, animation, and testing. The final quality depends on the assets and the machine's render capability.
No new render or video is included in this configuration ZIP.
