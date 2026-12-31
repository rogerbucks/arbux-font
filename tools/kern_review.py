"""Corrections from Roger's kerning review (2026-12-21, weight 400), applied on top of auto-kerning.

Values are in sidebearings (p.sb), so they scale with every weight and size master.
"""
# flagged "too tight" where the auto-kern was still negative: keep half of it
HALVE = "LO GO LJ RY RT Ye Pe Po Re Ko Ca Ce Co Cy ky ry rv re ra ro rs rx rg ty tv tw lo ce co cy zo oz".split()
# extra space (positive) where the pair itself clashes
LOOSEN = {"L1": 0.35, "T7": 0.35, "ft": 0.15, "fl": 0.15}
# flagged "too loose": tighten by this many sidebearings
TIGHTEN = {"To": 0.5, "Vo": 0.45, "Wo": 0.45, "Wa": 0.45, "sa": 0.2,
           "ad": 0.22, "aq": 0.22, "ag": 0.14, "ao": 0.12, "ae": 0.10, "ac": 0.10,   # "Reading": a-d loose when large
           ".\"": 0.6, ",\"": 0.6, ".'": 0.6, ",'": 0.6}
# capitals with a straight or round right side read loose before lowercase (Ha, Ho, Ja, Sa, Ba)
CAP_TO_LOWER = ("HIMNUJSBD", 0.18)

NAMES = {".": "period", ",": "comma", "'": "quotesingle", '"': "quotedbl", "1": "one", "7": "seven"}


def _pair(s):
    if isinstance(s, tuple):
        return s
    return tuple(NAMES.get(c, c) for c in s)


# Weight-dependent fixes (Roger, review 2): (sidebearings at the lightest master, at the heaviest),
# blended linearly by stroke weight. Applied to every pair in the left x right letter sets.
STRAIGHT_LEFT = "bhiklmnpru"
ROUND = "acdegoqs"
BY_WEIGHT = [
    ("a", "l" + STRAIGHT_LEFT, (-0.30, -0.10)),   # "alike": a then l too loose, more so when light
    ("l", ROUND, (0.25, -0.06)),                   # "l and": too tight when light, a smidge loose when bold
    ("t", STRAIGHT_LEFT + "l", (0.25, 0.0)),       # "neither": th too tight when light
    ("DOQ", "vwy", (0.22, 0.0)),                   # "Dvořák": Dv too close when light
]
FIGS = ["zero", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine"]
# "1,048": the figure after a comma / full stop sat too far away
for _f in FIGS:
    TIGHTEN[("comma", _f)] = 0.25
    TIGHTEN[("period", _f)] = 0.15
W_LIGHT, W_HEAVY = 44, 128


def apply(kerns, sb, W=66):
    for p in HALVE:
        k = kerns.get(_pair(p))
        if k:
            kerns[_pair(p)] = int(round(k / 2 / 2) * 2)
    for p, f in LOOSEN.items():
        kerns[_pair(p)] = int(round((kerns.get(_pair(p), 0) + f * sb) / 2) * 2)
    for p, f in TIGHTEN.items():
        kerns[_pair(p)] = int(round((kerns.get(_pair(p), 0) - f * sb) / 2) * 2)
    caps, f = CAP_TO_LOWER
    for a in caps:
        for b in "abcdefghijklmnopqrstuvwxyz":
            if (a + b) not in HALVE:
                kerns[(a, b)] = int(round((kerns.get((a, b), 0) - f * sb) / 2) * 2)
    t = min(1.24, max(0.0, (W - W_LIGHT) / (W_HEAVY - W_LIGHT)))
    for lefts, rights, (lo, hi) in BY_WEIGHT:
        f = lo + (hi - lo) * t
        for a in lefts:
            for b in rights:
                kerns[(a, b)] = int(round((kerns.get((a, b), 0) + f * sb) / 2) * 2)
    return {k: v for k, v in kerns.items() if v}
