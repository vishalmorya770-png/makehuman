"""Cast: persistent character identities (config/characters/<id>.json) loaded as rigs.

    from studio.cast import character
    A = character('aman', loc=(0, 0, 0), facing=0)        # standing, root placed at hip height automatically
    P = character('priya', 'Priya2', loc=(1, 0, 0), facing=-30)

Every character shares the kit pivot API (root, spine, neck, head, sh_L/R, el_L/R, hand_L/R, hip_L/R, knee_L/R,
foot_L/R, eye_L/R) and face shape keys, so studio.animation works for all of them. The identity (face, body, skin,
hair, outfit, voice) comes only from the spec + prebuilt .blend, which keeps continuity across shots and episodes.
Outfit changes must be explicit (colors=...) and are logged on the rig for the continuity checker."""
import os, json, glob
import bpy
from . import core

CHAR_DIR = os.path.join(core.CONFIG, 'characters')


def specs():
    out = {}
    for p in sorted(glob.glob(os.path.join(CHAR_DIR, '*.json'))):
        with open(p, encoding='utf-8') as f:
            s = json.load(f)
        out[s['id']] = s
    return out


def spec(cid):
    return specs()[cid]


def blend_path(cid):
    s = spec(cid)
    if s.get('prebuilt'):
        p = os.path.join(core.ROOT, s['prebuilt'])
    else:
        p = os.path.join(core.ASSETS, 'characters', cid + '.blend')
    if not os.path.isfile(p):
        raise FileNotFoundError(f'MISSING ASSET: character "{cid}" has no built .blend at {p}. '
                                f'Build it: build_characters.bat {cid} (needs a MakeHuman checkout, see README).')
    return p


def character(cid, name=None, loc=(0, 0, 0), facing=0.0, seated=False, look='real', colors=None, scale=1.0):
    """Load a character. loc z is the FLOOR height (the root is lifted to hip height for you)."""
    import kit
    name = name or spec(cid)['name'].split()[0]
    R = kit.aman(name, (0, 0, 0), facing, seated, look, colors, scale, blend=blend_path(cid))
    R.cid = cid; R.spec = spec(cid); R.floor = loc[2]
    R.root.location = (loc[0], loc[1], loc[2] + (0 if seated else R.hip_height))
    R.root['character_id'] = cid
    R.root['outfit_override'] = json.dumps(colors or {})
    R.root['look'] = look
    # hair cost control for weak GPUs: render a share of strands (config hardware_profile.hair_render_percent)
    return R


def hair_percent(R, pct):
    """Show only pct% of the hair strands in the viewport / EEVEE (Cycles too) - big speed win on integrated GPUs."""
    for o in R.objs.values():
        if o.type == 'CURVES':
            try:
                o.data.display_percentage = pct / 100.0  # attribute exists in some builds
            except Exception:
                pass
