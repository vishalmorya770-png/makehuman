"""Settings shared by every script. All paths are relative to the project folder."""
import json, math, pathlib, subprocess, sys

HERE = pathlib.Path(__file__).resolve().parent
CFG = {"narration": "narration.mp3", "output": "video.mp4", "crf": 22}
if (HERE / 'project.json').exists():
    CFG.update(json.loads((HERE / 'project.json').read_text(encoding='utf-8')))
FPS = 60
AUDIO = str(HERE / CFG['narration'])
for stream in (sys.stdout, sys.stderr):          # Hindi text on a Windows console
    try: stream.reconfigure(encoding='utf-8')
    except Exception: pass

def duration():
    if not pathlib.Path(AUDIO).exists():
        raise SystemExit(f'Narration audio not found: {AUDIO}\nPut your voice file there (name is set in project.json).')
    out = subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', AUDIO])
    return float(out)

def total_frames():
    return math.ceil(duration() * FPS)
