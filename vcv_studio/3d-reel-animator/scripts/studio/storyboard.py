"""Executable storyboard: validate, export the narration script, fit scene timing to the real voice, export post.json.
Pure Python (no Blender). The Blender side is studio/executor.py.

    python scripts/studio/storyboard.py validate  projects/X/storyboard.json
    python scripts/studio/storyboard.py script    projects/X/storyboard.json     -> projects/X/script.json  (for voice2.py)
    python scripts/studio/storyboard.py timeline  projects/X/storyboard.json     -> projects/X/timeline.json (needs timing.json)
    python scripts/studio/storyboard.py post      projects/X/storyboard.json     -> projects/X/post.json (needs timeline + anchors)

Timing rule: a scene with narration starts when its line starts (voice2 timing.json). Scenes without narration
split the time of the narrated scene before them: each takes its own 'duration', the last one of the group takes
the remainder. So the edit always follows the voice and nothing drifts.
"""
import os, sys, json, re

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
CONFIG = os.path.join(ROOT, 'config')

ACTIONS = {'idle', 'walk', 'run', 'turn', 'sit', 'stand_up', 'jump', 'fall', 'lie_flat', 'point', 'gesture', 'grab', 'release',
           'drink', 'eat', 'open_door', 'press', 'react', 'look', 'blink', 'present', 'place', 'arms_rest', 'pose', 'mocap'}
FACES = {'neutral', 'happy', 'smile', 'laugh', 'talk', 'surprised', 'shock', 'fear', 'worried', 'sad', 'angry', 'confused',
         'disgust', 'determined', 'thinking', 'eyes_closed', 'drink'}
ENVIRONMENTS = {'bedroom', 'bathroom', 'kitchen', 'restaurant', 'elevator', 'prison', 'desert', 'street', 'hospital', 'laboratory',
                'office', 'living_room', 'landscape', 'road', 'car_interior', 'diagram_void'}
VFX = {'xray', 'organs', 'flow', 'fill', 'ring', 'arrow', 'cutaway', 'exploded', 'puff'}
SFX = {'clink', 'knock', 'gulp', 'glow', 'whoosh', 'impact', 'boom', 'riser', 'pop', 'ding', 'swish', 'tick', 'flick', 'win'}
OVERLAYS = {'pill', 'big', 'label', 'tag', 'counter'}
MECHANISMS = {'insert', 'withdraw', 'turn', 'shear_glow', 'drop_pins', 'lift', 'slide'}
BEATS = ['hook', 'curiosity_gap', 'setup', 'demonstration', 'explanation', 'escalation', 'twist', 'payoff', 'ending', 'cta']


def load(path):
    return json.load(open(path, encoding='utf-8'))


def validate(sb, strict_beats=False):
    """returns (errors, warnings). Errors stop the build; warnings go into the QA report."""
    E, W = [], []
    try:
        import jsonschema
        schema = json.load(open(os.path.join(CONFIG, 'storyboard.schema.json'), encoding='utf-8'))
        for e in jsonschema.Draft202012Validator(schema).iter_errors(sb):
            E.append('schema: ' + '/'.join(map(str, e.path)) + ': ' + e.message)
    except ImportError:
        W.append('jsonschema not installed: only semantic checks were run')
    if E:
        return E, W
    shots = set(json.load(open(os.path.join(CONFIG, 'shot_library.json'), encoding='utf-8'))['types'])
    chars = {f[:-5] for f in os.listdir(os.path.join(CONFIG, 'characters')) if f.endswith('.json')}
    P = sb['project']; env = sb['environment']['name']
    if env not in ENVIRONMENTS: E.append(f'unknown environment "{env}" (have: {sorted(ENVIRONMENTS)})')
    cast = {c['id'] for c in sb['cast']}
    for c in sb['cast']:      # 'character' (optional) picks the look; 'id' is the name actions and cameras use
        ch = c.get('character', c['id'])
        if ch not in chars: E.append(f'cast "{c["id"]}" has no config/characters/{ch}.json (MISSING CHARACTER)')
        elif not os.path.exists(os.path.join(ROOT, 'assets', 'characters', ch + '.blend')):
            E.append(f'cast "{c["id"]}": assets/characters/{ch}.blend missing - run build_characters.bat')
    props = {p['id'] for p in sb.get('props', [])}
    ids = set(); narrated = 0; beats = []
    for i, s in enumerate(sb['scenes']):
        sid = s['id']
        if sid in ids: E.append(f'duplicate scene id {sid}')
        ids.add(sid)
        if s.get('beat'): beats.append(s['beat'])
        cam = s['camera']
        if cam['shot'] not in shots: E.append(f'{sid}: unknown shot type "{cam["shot"]}"')
        subj = cam.get('subject')
        for sj in (subj if isinstance(subj, list) else [subj]):
            if isinstance(sj, str) and sj not in cast and sj not in props and sj.split('.', 1)[0] not in props:
                E.append(f'{sid}: camera subject "{sj}" is not in cast or props')
        for m in s.get('mechanisms', []):
            if m.get('do') not in MECHANISMS: E.append(f'{sid}: unknown mechanism action "{m.get("do")}" (have: {sorted(MECHANISMS)})')
            for k in ('lock', 'key'):
                if m.get(k) and m[k] not in props: E.append(f'{sid}: mechanism {k} "{m[k]}" not declared in props')
        if s.get('narration'):
            narrated += 1
            if not s.get('captions'): W.append(f'{sid}: narration without captions (captions will be auto-split)')
            if re.search(r'\d', s['narration']) and not P.get('voiceover'): E.append(f'{sid}: digits in narration - write numbers as words for the voice ("paanch", not "5")')
            for c in s.get('captions', []):
                if len(c.replace('*', '').split()) > 4: W.append(f'{sid}: caption "{c}" has more than 4 words (refs: 1-4)')
        elif i == 0:
            E.append(f'{sid}: the first scene must carry narration (the hook)')
        for a in s.get('actions', []):
            if a['actor'] not in cast: E.append(f'{sid}: action actor "{a["actor"]}" not in cast')
            if a['do'] in ('lipsync', 'talk'):
                W.append(f'{sid}: "{a["do"]}" is gone (the narrator speaks, no lip-sync): played as "present"')
            elif a['do'] not in ACTIONS: E.append(f'{sid}: unknown action "{a["do"]}" (have: {sorted(ACTIONS)})')
            pr = a.get('args', {}).get('prop')
            if pr and pr not in props: E.append(f'{sid}: action uses prop "{pr}" not declared in props')
        for x in s.get('expressions', []):
            if x['face'] not in FACES: E.append(f'{sid}: unknown expression "{x["face"]}"')
        for v in s.get('vfx', []):
            if v['type'] not in VFX: E.append(f'{sid}: unknown vfx "{v["type"]}"')
        for x in s.get('sfx', []):
            if x['kind'] not in SFX: E.append(f'{sid}: unknown sfx "{x["kind"]}" (have: {sorted(SFX)})')
        for o in s.get('overlays', []):
            if o['kind'] not in OVERLAYS: E.append(f'{sid}: unknown overlay "{o["kind"]}"')
            if o['kind'] == 'label' and 'anchor' not in o and 'anchor_vfx' not in o: E.append(f'{sid}: label needs anchor [x,y] or anchor_vfx')
        if s.get('duration') and s['duration'] > 3.2: W.append(f'{sid}: {s["duration"]} s is long for the reference rhythm (median 2.0 s)')
    if P['mode'] == 'A_educational' and not P.get('facts'):
        E.append('Mode A needs project.facts with a source for every claim')
    for f in P.get('facts', []):
        if not f.get('verified'): W.append(f'fact not marked verified: "{f["claim"][:60]}" - verify before publishing')
    if not any('सोचो' in s.get('narration', '') or 'socho' in s.get('narration', '').lower() for s in sb['scenes']):
        W.append('no imagination prompt ("सोचो...") in the narration')
    if strict_beats:
        miss = [b for b in BEATS if b not in beats]
        if miss: W.append(f'10-part structure: missing beats {miss}')
    return E, W


def to_script(sb):
    P = sb['project']; lines = []
    for s in sb['scenes']:
        if s.get('narration'):
            caps = s.get('captions') or auto_caps(s['narration'])
            L = {'text': s['narration'], 'caps': caps, 'scene': s['id']}
            if s.get('voice'): L['voice'] = s['voice']
            if s.get('gap') is not None: L['gap'] = s['gap']
            lines.append(L)
    return {'voice': P.get('narrator', 'arjun'), 'speed': P.get('speed', 1.1), 'fps': P.get('fps', 30), 'lead': 0.3, 'gap': 0.14,
            'tail': P.get('tail', 0.9), 'lines': lines, '_facts': [f"{f['claim']} ({f['source']})" for f in P.get('facts', [])]}


def auto_caps(text, max_words=3):
    words = text.split(); out = []
    while words:
        out.append(' '.join(words[:max_words])); words = words[max_words:]
    return out


def timeline(sb, T):
    """scene start/end seconds from the real narration timing"""
    fps = sb['project'].get('fps', 30)
    lines = T['lines']; li = 0; anchors = []
    for i, s in enumerate(sb['scenes']):
        if s.get('narration'):
            anchors.append((i, 0.0 if li == 0 else max(0.0, lines[li]['start'] - 0.08))); li += 1
    if li != len(lines):
        raise ValueError(f'storyboard has {li} narrated scenes but timing.json has {len(lines)} lines - re-run the voice step')
    starts = [None] * len(sb['scenes'])
    for k, (i, t0) in enumerate(anchors):
        t_next = anchors[k + 1][1] if k + 1 < len(anchors) else T['duration']
        j_end = anchors[k + 1][0] if k + 1 < len(anchors) else len(sb['scenes'])
        group = list(range(i, j_end)); t = t0
        for n, j in enumerate(group):
            starts[j] = t
            if n < len(group) - 1:
                d = sb['scenes'][j].get('duration') or (t_next - t0) / len(group)
                t = min(t + d, t_next - 0.4 * (len(group) - n - 1))
    out = []
    for j, s in enumerate(sb['scenes']):
        t0 = starts[j]; t1 = starts[j + 1] if j + 1 < len(starts) else T['duration']
        out.append({'id': s['id'], 'start': round(t0, 3), 'end': round(t1, 3), 'f0': int(round(t0 * fps)) + 1,
                    'f1': int(round(t1 * fps)), 'seconds': round(t1 - t0, 3)})
    return {'fps': fps, 'duration': T['duration'], 'scenes': out}


def to_post(sb, TL, anchors=None):
    P = sb['project']; anchors = anchors or {}
    post = {'fps': P.get('fps', 30), 'cap_y': 0.70, 'cap_size': 88, 'cuts': [], 'sfx': [], 'overlays': [], 'flash': [],
            'music': True, 'mood': P.get('music', {}).get('mood', 'curious'), 'bpm': P.get('music', {}).get('bpm', 104),
            'bed_db': P.get('music', {}).get('bed_db', -11), 'duck_db': 6, 'loudness': P.get('loudness', -14)}
    for s, t in zip(sb['scenes'], TL['scenes']):
        if t['start'] > 0: post['cuts'].append(t['start'])
        if s.get('transition') == 'flash': post['flash'].append({'t': t['start'], 'dur': 0.12, 'color': 'white', 'alpha': 0.5})
        for x in s.get('sfx', []):
            post['sfx'].append({'t': round(t['start'] + x.get('at', 0), 3), 'kind': x['kind'], 'gain': x.get('gain', 0.5)})
        for o in s.get('overlays', []):
            o = dict(o); o['t0'] = round(t['start'] + o.get('t0', 0), 3)
            o['t1'] = round(t['start'] + o['t1'], 3) if 't1' in o else t['end']
            if o['kind'] == 'label' and 'anchor_vfx' in o:
                key = f"{s['id']}:{o['anchor_vfx']}"
                if key not in anchors: raise KeyError(f'no 3D anchor {key} - run the executor first')
                o['anchor'] = anchors[key]
            post['overlays'].append(o)
        if s.get('subtitles'): post.update({k: v for k, v in s['subtitles'].items() if k in ('cap_y', 'cap_size')})
    if P.get('music', {}).get('end'): post['music_end'] = P['music']['end']
    if P.get('grade'): post['grade'] = P['grade']
    return post


def main():
    cmd, path = sys.argv[1], os.path.abspath(sys.argv[2]); d = os.path.dirname(path)
    sb = load(path)
    E, W = validate(sb)
    for w in W: print('WARN ', w)
    for e in E: print('ERROR', e)
    if E:
        print(f'INVALID storyboard: {len(E)} error(s)'); sys.exit(1)
    if cmd == 'validate':
        print('VALID storyboard:', len(sb['scenes']), 'scenes'); return
    if cmd == 'script':
        json.dump(to_script(sb), open(os.path.join(d, 'script.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        print('wrote script.json')
    elif cmd == 'timeline':
        T = load(os.path.join(d, 'timing.json')); TL = timeline(sb, T)
        json.dump(TL, open(os.path.join(d, 'timeline.json'), 'w'), indent=1)
        for s in TL['scenes']: print(f"{s['id']:>18} {s['start']:6.2f}-{s['end']:6.2f}  {s['seconds']:.2f}s")
        lens = [s['seconds'] for s in TL['scenes']]; print('mean shot', round(sum(lens) / len(lens), 2), 's  (refs 2.24, median 2.0)')
    elif cmd == 'post':
        TL = load(os.path.join(d, 'timeline.json'))
        ap = os.path.join(d, 'anchors.json'); anchors = load(ap) if os.path.exists(ap) else {}
        json.dump(to_post(sb, TL, anchors), open(os.path.join(d, 'post.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        print('wrote post.json')


if __name__ == '__main__':
    main()
