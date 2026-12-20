"""Mouth shapes for viseme lip-sync. Rhubarb Lip Sync's shapes (A-H, X) mixed from the character's face shape keys.

A  M B P (lips pressed)         B  most consonants (K S T..., teeth near together)   C  EH AE (open, a little wide)
D  AA (wide open)               E  AO ER (open, a little round)                       F  UW OW W (puckered)
G  F V (upper teeth on lip)     H  L (open, tongue up)                                X  rest / silence
"""
KEYS = ('open', 'press', 'part', 'wide', 'pucker', 'protrude', 'lift', 'evert', 'grin')
VISEMES = {
    'X': {},
    'A': {'press': 0.55},
    'B': {'part': 0.6, 'wide': 0.25, 'open': 0.06},
    'C': {'open': 0.3, 'part': 0.5, 'wide': 0.2},
    'D': {'open': 0.62, 'part': 0.3},
    'E': {'open': 0.32, 'pucker': 0.45},
    'F': {'pucker': 0.95, 'protrude': 0.5, 'open': 0.06},
    'G': {'part': 0.6, 'lift': 0.4, 'open': 0.04},
    'H': {'open': 0.35, 'part': 0.4},
}


def weights(shape, amount=1.0):
    """full key -> value dict for one viseme (every lip-sync key listed, so the previous shape is cleared)"""
    v = VISEMES.get(shape, {})
    return {k: v.get(k, 0.0) * amount for k in KEYS}
