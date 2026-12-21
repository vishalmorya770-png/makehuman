"""Local studio dashboard (no internet, no extra packages): http://localhost:8765
    python scripts/dashboard.py            (or double-click dashboard.bat)
Shows every project in projects/, the real state of each pipeline step (from status.json and the files on disk),
render progress with an ETA (frames/render_log.jsonl), the contact sheet, the final video and the QA reports,
and has buttons that run pipeline steps in the background (log in projects/X/logs/)."""
import os, sys, json, subprocess, html, urllib.parse, glob, time
from http.server import ThreadingHTTPServer, BaseHTTPRequestHandler

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); PROJ = os.path.join(ROOT, 'projects')
STEPS = ['validate', 'voice', 'build', 'stills', 'render', 'post', 'finish', 'qa']
RUNNING = {}


def proj_info(name):
    P = os.path.join(PROJ, name); st = {}
    if os.path.exists(os.path.join(P, 'status.json')): st = json.load(open(os.path.join(P, 'status.json')))
    frames = len(glob.glob(os.path.join(P, 'frames', '[0-9]*.png'))); need = None
    if os.path.exists(os.path.join(P, 'timeline.json')):
        TL = json.load(open(os.path.join(P, 'timeline.json'))); need = int(round(TL['duration'] * TL['fps'])) + 1
    eta = None; lg = os.path.join(P, 'frames', 'render_log.jsonl')
    if os.path.exists(lg):
        L = [json.loads(x) for x in open(lg) if x.strip()][-10:]
        if L and need: eta = sum(x['sec'] for x in L) / len(L) * max(0, need - frames) / 60
    title = name
    try: title = json.load(open(os.path.join(P, 'storyboard.json'), encoding='utf-8'))['project']['title']
    except Exception: pass
    return dict(name=name, title=title, status=st, frames=frames, need=need, eta=eta, P=P)


def page():
    rows = []
    for name in sorted(os.listdir(PROJ)) if os.path.isdir(PROJ) else []:
        if not os.path.isdir(os.path.join(PROJ, name)): continue
        i = proj_info(name); cells = []
        for s in STEPS:
            stt = i['status'].get(s, {}).get('state', '-')
            if (name, s) in RUNNING and RUNNING[(name, s)].poll() is None: stt = 'running'
            col = {'done': '#3ddc84', 'failed': '#ff4d4d', 'running': '#ffd23f', 'partial': '#ff9f43'}.get(stt, '#666')
            cells.append(f'<td><span style="color:{col}">{stt}</span><br><a class=b href="/run?p={urllib.parse.quote(name)}&s={s}">run</a>'
                         f' <a href="/file?p={urllib.parse.quote(name)}&f=logs/{s}.log">log</a></td>')
        prog = f"{i['frames']}/{i['need'] or '?'} frames" + (f", ETA {i['eta']:.0f} min" if i['eta'] else '')
        media = ''
        for f, lab in (('stills_sheet.jpg', 'contact sheet'), ('final.mp4', 'final.mp4'), ('qa/REFERENCE_MATCH.md', 'reference match'),
                       ('qa/pairs.jpg', 'ref pairs'), ('continuity_report.json', 'continuity'), ('shotlist.json', 'shot list')):
            if os.path.exists(os.path.join(i['P'], f)): media += f' <a href="/file?p={urllib.parse.quote(name)}&f={f}">{lab}</a>'
        rows.append(f'<tr><td><b>{html.escape(i["title"])}</b><br><small>{name}</small></td>{"".join(cells)}<td>{prog}</td><td>{media}</td></tr>')
    return f'''<!doctype html><meta charset=utf-8><meta http-equiv=refresh content=10><title>VCV Studio</title>
<style>body{{font-family:system-ui;background:#15161a;color:#eee;margin:24px}}td,th{{border-bottom:1px solid #333;padding:8px;vertical-align:top}}
a{{color:#7fd0ff}}a.b{{background:#2b3a55;padding:1px 8px;border-radius:6px;text-decoration:none}}</style>
<h2>VishalCartoonVerse Cinematic Studio v3</h2>
<p>Workflow: topic → storyboard → voice → build → stills (approve!) → render → post → final MP4 → QA. New project:
<code>python scripts/pipeline.py new projects/NAME "topic" A 60</code>. Page refreshes every 10 s; status comes from files on disk.</p>
<table><tr><th>project</th>{"".join(f"<th>{s}</th>" for s in STEPS)}<th>render</th><th>outputs</th></tr>{"".join(rows)}</table>'''


class H(BaseHTTPRequestHandler):
    def do_GET(self):
        u = urllib.parse.urlparse(self.path); q = dict(urllib.parse.parse_qsl(u.query))
        if u.path == '/run':
            name, s = q['p'], q['s']
            if s in STEPS and os.path.isdir(os.path.join(PROJ, name)) and not (RUNNING.get((name, s)) and RUNNING[(name, s)].poll() is None):
                RUNNING[(name, s)] = subprocess.Popen([sys.executable, os.path.join(HERE, 'pipeline.py'), s, os.path.join(PROJ, name)],
                                                      stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, cwd=ROOT)
            self.send_response(303); self.send_header('Location', '/'); self.end_headers(); return
        if u.path == '/file':
            P = os.path.realpath(os.path.join(PROJ, q.get('p', ''))); f = os.path.realpath(os.path.join(P, q.get('f', '')))
            if not f.startswith(os.path.realpath(PROJ) + os.sep) or not os.path.isfile(f):
                self.send_error(404); return
            ct = {'.jpg': 'image/jpeg', '.png': 'image/png', '.mp4': 'video/mp4', '.json': 'application/json; charset=utf-8'}.get(
                os.path.splitext(f)[1], 'text/plain; charset=utf-8')
            data = open(f, 'rb').read(); self.send_response(200); self.send_header('Content-Type', ct)
            self.send_header('Content-Length', str(len(data))); self.end_headers(); self.wfile.write(data); return
        b = page().encode('utf-8'); self.send_response(200); self.send_header('Content-Type', 'text/html; charset=utf-8')
        self.send_header('Content-Length', str(len(b))); self.end_headers(); self.wfile.write(b)

    def log_message(self, *a): pass


if __name__ == '__main__':
    port = int(sys.argv[1]) if len(sys.argv) > 1 else 8765
    print(f'VCV Studio dashboard: http://localhost:{port}  (Ctrl+C to stop)')
    ThreadingHTTPServer(('127.0.0.1', port), H).serve_forever()
