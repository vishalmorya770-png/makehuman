"""Human-readable storyboard (STORYBOARD.md) from storyboard.json + timeline.json (+ stills/ if rendered).

    python scripts/studio/storyboard_doc.py projects/X/storyboard.json
"""
import os, sys, json, glob

LOC = {'cyl': 'cutaway stage', 'key_ok': 'cutaway stage', 'key_bad': 'cutaway stage', 'wood': 'ancient stage',
       'cyl2': 'Yale desk', 'key_desk': 'Yale desk'}


def where(subj, sb):
    if isinstance(subj, str):
        base = subj.split('.', 1)[0]
        for c in sb['cast']:
            if c['id'] == base: return sb['environment']['name'].replace('_', ' ')
        return LOC.get(base, sb['environment']['name'].replace('_', ' '))
    return 'set'


def visual(sc, kinds={}):
    out = []
    a = sc.get('animation', {}).get('note')
    if a: out.append(a)
    for x in sc.get('actions', []):
        g = x.get('args', {})
        if x['do'] in ('present', 'lipsync', 'talk'): out.append('Aman presents while the narrator speaks')
        elif x['do'] in ('point', 'look'): out.append(f"Aman {x['do']}s at {g.get('target', 'off-screen')}")
        elif x['do'] == 'gesture': out.append(f"Aman gestures ({g.get('kind')})")
        elif x['do'] == 'react': out.append(f"Aman reacts ({g.get('kind')})")
        else: out.append(f"Aman: {x['do']}")
    for x in sc.get('expressions', []): out.append(f"face: {x['face']}")
    for m in sc.get('mechanisms', []):
        k = f" {m['key']}" if m.get('key') else ''
        if m['do'] == 'turn' and m.get('angle', 90) == 0: out.append(f"{m['lock']}: plug turns back")
        elif m['do'] == 'turn' and kinds.get(m['lock']) == 'padlock': out.append(f"{m['lock']}: key turns, shackle pops open @{m.get('at', 0)}s")
        elif m['do'] == 'turn': out.append(f"{m['lock']}: TRY TURN @{m.get('at', 0)}s (opens only if all gaps on shear line, else jams)")
        else: out.append(f"{m['lock']}: {m['do']}{k} @{m.get('at', 0)}s")
    for v in sc.get('vfx', []): out.append(f"vfx {v['type']} ({v.get('color', '')})")
    return '; '.join(out) or '-'


def main():
    sbp = os.path.abspath(sys.argv[1]); d = os.path.dirname(sbp)
    sb = json.load(open(sbp, encoding='utf-8')); TL = json.load(open(os.path.join(d, 'timeline.json')))
    mr = os.path.join(d, 'mechanism_report.json'); mr = json.load(open(mr)) if os.path.exists(mr) else {}
    P = sb['project']; L = []
    L.append(f"# Storyboard: {P['title']}\n")
    L.append(f"Mode **{P['mode']}** · {len(sb['scenes'])} shots · {TL['duration']:.1f} s · 1080×1920 · 30 fps · "
             f"voice: `{(P.get('voiceover') or {}).get('file', P.get('narrator'))}` · captions Roman Hinglish (Mukta)\n")
    if P.get('notes'): L.append(f"> {P['notes']}\n")
    L.append('## Facts used (verify before publishing)\n')
    for f in P.get('facts', []): L.append(f"- {f['claim']}. *Source:* {f['source']}. **{'verified' if f.get('verified') else 'NOT yet verified'}**")
    L.append('\n## Shot list\n')
    L.append('| # | time (s) | beat | VO line | shot / camera | where | visual / action | SFX | on-screen text |')
    L.append('|---|---|---|---|---|---|---|---|---|')
    for i, (sc, t) in enumerate(zip(sb['scenes'], TL['scenes'])):
        c = sc['camera']; cam = f"{c['shot']}" + (f", {c.get('move')}" if c.get('move') else '') + (f", {c['lens']}mm" if c.get('lens') else '')
        cam += f" → `{c.get('subject')}`"
        vo = sc.get('narration', '*(insert, no new line)*')
        caps = ' / '.join(x.replace('*', '**') for x in sc.get('captions', []))
        ovs = '; '.join(f"{o['kind']}: {o.get('text', '')}" for o in sc.get('overlays', []))
        txt = ' · '.join(x for x in (f"captions: {caps}" if caps else '', ovs) if x) or '-'
        sfx = ', '.join(f"{x['kind']}@{x.get('at', 0)}" for x in sc.get('sfx', [])) or '-'
        tr = f" ({sc['transition']} in)" if sc.get('transition') and sc['transition'] != 'cut' else ''
        L.append(f"| {i + 1} `{sc['id']}` | {t['start']:.2f}–{t['end']:.2f} ({t['seconds']:.1f}){tr} | {sc.get('beat', '')} | {vo} | {cam} | "
                 f"{where(c.get('subject'), sb)} | {visual(sc, {p['id']: p.get('make') for p in sb.get('props', [])})} | {sfx} | {txt} |")
    if mr:
        L.append('\n## Mechanism check (computed from the key geometry, not hand-animated)\n')
        for lid, lg in mr.items():
            for e in lg:
                L.append(f"- `{lid}` frame {e['frame']} ({(e['frame'] - 1) / TL['fps']:.2f} s): turn to {e['turn_to']}° → "
                         f"**{'OPENS' if e['opened'] else 'JAMS'}**; key-pin top vs shear line (m): {e['pin_gap_offsets_m']}")
    sh = os.path.join(d, 'stills_sheet.jpg')
    if os.path.exists(sh): L.append('\n## Proxy stills\n\n![stills](stills_sheet.jpg)\n\nTwo frames per shot (start, middle), Cycles preview.')
    open(os.path.join(d, 'STORYBOARD.md'), 'w', encoding='utf-8').write('\n'.join(L) + '\n')
    print('wrote', os.path.join(d, 'STORYBOARD.md'))


if __name__ == '__main__':
    main()
