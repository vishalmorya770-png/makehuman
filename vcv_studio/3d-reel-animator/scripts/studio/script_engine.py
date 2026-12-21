"""Script engine: the 10-part Hindi structure, a storyboard skeleton per topic, and script checks.
It does NOT invent facts or write the jokes for you: the words come from the writer (Vishal, or Claude with the
script-making skill). It makes sure every script has the structure, speakable numbers, short captions,
an imagination prompt and a source for every claim.

    python scripts/studio/script_engine.py new   projects/X  "पानी पीने के बाद क्या होता है?" A 60
    python scripts/studio/script_engine.py check projects/X/storyboard.json
    python scripts/studio/script_engine.py num 27          -> सत्ताईस
"""
import os, sys, json, re

BEATS = [  # beat, share of duration, default shot, what it must do
    ('hook', 0.06, 'close_up', 'one striking line + image in the first 2 s ("सोचो, अगर तुम...")'),
    ('curiosity_gap', 0.07, 'reaction', 'the question the viewer now needs answered'),
    ('setup', 0.10, 'wide', 'who, where, normal situation'),
    ('demonstration', 0.14, 'medium', 'show the thing happening, in the body/world'),
    ('explanation', 0.16, 'demonstration', 'the simple why (x-ray, cutaway, labels)'),
    ('escalation', 0.14, 'close_up', 'raise the stakes / bigger number / what if it goes further'),
    ('twist', 0.10, 'reaction', 'the surprising fact'),
    ('payoff', 0.10, 'medium', 'resolve: what it means for the viewer'),
    ('ending', 0.07, 'wide', 'button: joke or callback'),
    ('cta', 0.06, 'close_up', 'follow / comment prompt in one short line'),
]
ONES = ['शून्य', 'एक', 'दो', 'तीन', 'चार', 'पाँच', 'छह', 'सात', 'आठ', 'नौ', 'दस', 'ग्यारह', 'बारह', 'तेरह', 'चौदह', 'पंद्रह', 'सोलह', 'सत्रह',
        'अठारह', 'उन्नीस', 'बीस', 'इक्कीस', 'बाईस', 'तेईस', 'चौबीस', 'पच्चीस', 'छब्बीस', 'सत्ताईस', 'अट्ठाईस', 'उनतीस', 'तीस', 'इकतीस',
        'बत्तीस', 'तैंतीस', 'चौंतीस', 'पैंतीस', 'छत्तीस', 'सैंतीस', 'अड़तीस', 'उनतालीस', 'चालीस', 'इकतालीस', 'बयालीस', 'तैंतालीस',
        'चवालीस', 'पैंतालीस', 'छियालीस', 'सैंतालीस', 'अड़तालीस', 'उनचास', 'पचास', 'इक्यावन', 'बावन', 'तिरेपन', 'चौवन', 'पचपन', 'छप्पन',
        'सत्तावन', 'अट्ठावन', 'उनसठ', 'साठ', 'इकसठ', 'बासठ', 'तिरसठ', 'चौंसठ', 'पैंसठ', 'छियासठ', 'सड़सठ', 'अड़सठ', 'उनहत्तर', 'सत्तर',
        'इकहत्तर', 'बहत्तर', 'तिहत्तर', 'चौहत्तर', 'पचहत्तर', 'छिहत्तर', 'सतहत्तर', 'अठहत्तर', 'उन्यासी', 'अस्सी', 'इक्यासी', 'बयासी',
        'तिरासी', 'चौरासी', 'पचासी', 'छियासी', 'सत्तासी', 'अट्ठासी', 'नवासी', 'नब्बे', 'इक्यानवे', 'बानवे', 'तिरानवे', 'चौरानवे', 'पचानवे',
        'छियानवे', 'सत्तानवे', 'अट्ठानवे', 'निन्यानवे']


def num(n):
    """integer -> Hindi words (0 .. 99 99 99 999)"""
    n = int(n)
    if n < 100: return ONES[n]
    for size, word in ((10 ** 7, 'करोड़'), (10 ** 5, 'लाख'), (1000, 'हज़ार'), (100, 'सौ')):
        if n >= size:
            hi, lo = divmod(n, size)
            return (num(hi) + ' ' + word + ((' ' + num(lo)) if lo else '')).strip()


def speakable(text):
    """replace digits with words for the voice (captions may keep digits)"""
    return re.sub(r'\d+', lambda m: num(m.group()), text)


def syllables(text):
    t = text.replace('*', '')
    return max(1, len(re.findall(r'[\u0905-\u0914\u0915-\u0939\u0958-\u095F]', t)) + len(re.findall(r'[aeiouAEIOU]', t)))


def new(proj, topic, mode='A', duration=60):
    os.makedirs(proj, exist_ok=True)
    mode = {'A': 'A_educational', 'B': 'B_what_if', 'C': 'C_true_story'}.get(mode, mode)
    scenes = []
    for i, (beat, share, shot, why) in enumerate(BEATS):
        n = max(1, round(duration * share / 2.0))       # ~2 s shots like the references
        for k in range(n):
            sc = {'id': f's{len(scenes) + 1:02d}_{beat}' + (f'_{k + 1}' if n > 1 else ''), 'beat': beat,
                  'camera': {'shot': shot if k == 0 else ('close_up' if shot == 'wide' else 'medium'), 'subject': 'aman'},
                  'actions': [], 'expressions': [], 'sfx': [], 'overlays': [], '_todo': why if k == 0 else 'cutaway / reaction / insert'}
            if k == 0: sc['narration'] = f'TODO ({beat}) लिखो'; sc['captions'] = []
            else: sc['duration'] = 2.0
            scenes.append(sc)
    sb = {'project': {'title': topic, 'mode': mode, 'topic': topic, 'fps': 30, 'quality': 'preview', 'engine': 'EEVEE',
                      'narrator': 'arjun', 'duration_target': [duration * 0.9, duration * 1.1],
                      'facts': [] if mode != 'A_educational' else [{'claim': 'TODO', 'source': 'TODO', 'verified': False}]},
          'environment': {'name': 'kitchen'}, 'cast': [{'id': 'aman', 'spot': 'center'}], 'props': [], 'scenes': scenes}
    p = os.path.join(proj, 'storyboard.json')
    if os.path.exists(p): raise SystemExit(f'{p} exists - not overwriting a project')
    json.dump(sb, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('wrote', p, len(scenes), 'scenes (fill every TODO, then: storyboard.py validate)')


def check(path):
    sb = json.load(open(path, encoding='utf-8')); out = []
    narr = [s for s in sb['scenes'] if s.get('narration')]
    beats = {s.get('beat') for s in sb['scenes']}
    miss = [b for b, *_ in BEATS if b not in beats]
    if miss: out.append(('WARN', f'missing beats of the 10-part structure: {miss}'))
    syl = sum(syllables(s['narration']) for s in narr); est = syl / 5.6 + 0.15 * len(narr)
    tgt = sb['project'].get('duration_target')
    out.append(('INFO', f'{len(narr)} narrated lines, ~{syl} syllables, estimated {est:.1f} s of voice (refs speak ~5-6 syllables/s)'))
    if tgt and not (tgt[0] <= est <= tgt[1]): out.append(('WARN', f'estimated length {est:.0f} s outside target {tgt}'))
    if not any('सोचो' in s['narration'] for s in narr): out.append(('WARN', 'no imagination prompt "सोचो..." (refs open with one)'))
    if narr and syllables(narr[0]['narration']) > 22: out.append(('WARN', 'hook line is long: keep the first line under ~4 s'))
    for s in narr:
        if 'TODO' in s['narration']: out.append(('ERROR', f"{s['id']}: narration still TODO"))
        if re.search(r'\d', s['narration']): out.append(('ERROR', f"{s['id']}: digits in narration -> '{speakable(s['narration'])}'"))
        if len(s['narration'].split()) > 18: out.append(('WARN', f"{s['id']}: line has {len(s['narration'].split())} words - split it"))
    for f in sb['project'].get('facts', []):
        if f.get('source', 'TODO') == 'TODO' or f.get('claim') == 'TODO': out.append(('ERROR', 'fact without source'))
        elif not f.get('verified'): out.append(('WARN', f"unverified: {f['claim'][:70]}"))
    for lvl, msg in out: print(f'{lvl:5s} {msg}')
    return out


if __name__ == '__main__':
    c = sys.argv[1]
    if c == 'new': new(sys.argv[2], sys.argv[3], sys.argv[4] if len(sys.argv) > 4 else 'A', int(sys.argv[5]) if len(sys.argv) > 5 else 60)
    elif c == 'check': sys.exit(1 if any(l == 'ERROR' for l, _ in check(sys.argv[2])) else 0)
    elif c == 'num': print(num(sys.argv[2]))
