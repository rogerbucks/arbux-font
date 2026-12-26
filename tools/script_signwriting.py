"""Arbux SignWriting: original drawings for SignWriting, which writes sign languages. A preview until a specialist approves it.

Drawn with tools/signs.py from tools/signs/signwriting.txt. What every sign must look like: docs/scripts/signwriting.txt.
A sign with a fill code (F2 to F6) or a turn code (R2 to R16) takes that form; tools/signs/turns-signwriting.txt lists the 36,723 that exist, and
tools/signwriting.py and tools/signwriting_body.py work them out from the upright signs. The signs stand in a row, and the parts of a face sit on the head
before them. A font can't place signs above and beside one another: Unicode has no codes for that and leaves it to other software.
"""
import math
import signwriting as sw
from signs import load_once, parts, samples, sign_script, strokes

SCRIPT = dict(tag="sgnw", name="SignWriting")
GALLERY = ("Americas", "Writes the hands, face and movements of sign languages. Hands and arrows turn and fill as they are typed. They stand in a row here: placing them above and beside one another needs SignWriting software", None)
METRICS = (1000, -490)
FACE = (*range(0x1DA00, 0x1DA37), *range(0x1DA3B, 0x1DA6D), 0x1DA75, 0x1DA84)      # laid over the head or body before them
OPT = dict(high=1.45, width=(0.7, 0.4), drop=20)
FORMS = sign_script(globals(), "signwriting", side=0.6, over=FACE, **OPT)
ABOUT = "SignWriting shows how a signer moves: hand shapes, contacts, arrows for movement, a head with the parts of a face, and the body."
_l, _words = samples(FORMS, skip=FACE)
QA = dict(code="Sgnw", codes='1D800-1DA8B 1DA9B-1DA9F 1DAA1-1DAAF', scale=(-200, 800), ocr=None, letters=_l, words=_words, ref=_l[0], trusted=["npm/noto-sans-signwriting"], pointed=_words, seat="\U0001D9FF")

_own = sw.own(); TURNS = sw.turns(); _text = lambda u: (load_once("signwriting")[0][u][0], load_once("signwriting")[1])


def form(u, F, R=1):
    """The drawing of a sign with a fill and a turn, if it needs a drawing of its own, or None."""
    if (u, F, R) in _own: return _own[u, F, R]
    base = parts(*_text(u))
    return base if u in sw.FLAT and R == 1 else sw.drawn(u, F, R, base)


LETTERS, SIDES = (globals()[k] for k in ("LETTERS", "SIDES"))      # made by sign_script
DRAWN, USE = sw.plan(form, TURNS)
for _n, _p in DRAWN.items():
    if _n not in LETTERS: LETTERS[_n] = (None, lambda P, p=_p: (strokes(P, p, **OPT), {})); SIDES[_n] = .6
FILLS, ROTATIONS = {F: f"uni{0x1DA99 + F:04X}" for F in range(2, 7)}, {R: f"uni{0x1DA9F + R:04X}" for R in range(2, 17)}      # the codes that ask for them


def finish(path, woff2):
    """The turned signs, and the rules that call them: a sign and its fill become one glyph, that glyph and its turn another."""
    from fontTools.feaLib.builder import addOpenTypeFeaturesFromString
    from fontTools.otlLib.builder import buildLigatureSubstSubtable
    from made import Made
    made = Made(path); name = {(0x1D9FF, 5, 1): "uni1D9FF.f5"}; made.put("uni1D9FF.f5", made.font["hmtx"]["uni1D9FF"][0])      # a head that isn't shown
    for (u, F, R), (base, a, flip) in USE.items():
        if not a and not flip: name[u, F, R] = base; continue
        n = name[u, F, R] = f"uni{u:04X}" + f".f{F}" * (F > 1) + f".r{R}"
        x0, y0, x1, y1, pts = made.box(base); cx, cy = (x0 + x1) / 2, (y0 + y1) / 2; t = math.radians(a); s = -1 if flip else 1; m = (s * math.cos(t), s * math.sin(t)), (-math.sin(t), math.cos(t))
        xs = [m[0][0] * (x - cx) + m[1][0] * (y - cy) for x, y in pts]      # turned round its middle, which stays at the same height; as much room at the sides as before
        made.put(n, round(2 * x0 + max(xs) - min(xs)), base, m, (x0 - min(xs) - m[0][0] * cx - m[1][0] * cy, cy - m[0][1] * cx - m[1][1] * cy))
    f = made.close()
    fill = {(f"uni{u:04X}", FILLS[F]): n for (u, F, R), n in name.items() if F > 1 and R == 1}; turn = {}
    for (u, F, R), n in name.items():
        if R > 1: turn.setdefault(name[u, F, 1], {})[name[u, F, 1], ROTATIONS[R]] = n
    a, b = next(iter(fill)), next(iter(next(iter(turn.values()))))
    addOpenTypeFeaturesFromString(f, f"languagesystem DFLT dflt; languagesystem {SCRIPT['tag']} dflt; feature ccmp {{ lookup FILL {{ sub {a[0]} {a[1]} by {fill[a]}; }} FILL; lookup TURN {{ sub {b[0]} {b[1]} by {b[0]}; }} TURN; }} ccmp;", tables=["GSUB"])
    at = f.getReverseGlyphMap(); firsts = sorted(turn, key=at.get); look = f["GSUB"].table.LookupList.Lookup      # one rule each stands there now; here come all of them, in pieces of a size that fits
    look[0].SubTable = [buildLigatureSubstSubtable(fill)]; look[1].SubTable = [buildLigatureSubstSubtable({k: v for n in firsts[i:i + 200] for k, v in turn[n].items()}) for i in range(0, len(firsts), 200)]
    for l in look: l.SubTableCount = len(l.SubTable)
    return made.save(woff2)


ALIKE = {*((u, F, 9) for u in range(0x1DA77, 0x1DA7E) for F in (1, 2)), *((u, 4, 6) for u in range(0x1D9C8, 0x1D9D2)), (0x1DA6E, 1, 6), *((u, 3, R) for u in (0x1DA87, 0x1DA88) for R in range(5, 9))}      # the same picture as an earlier turn, in the published font too: a line upside down, an arrow without its head


def text_test(face):
    """Every sign with every fill and turn it has becomes one glyph, another one each time."""
    seen, wrong, n = {}, [], 0
    for u, (masks, _) in TURNS.items():
        for F, turns in enumerate(masks, 1):
            for R in turns:
                run = face.shape(chr(u) + chr(0x1DA99 + F) * (F > 1) + chr(0x1DA9F + R) * (R > 1))[0]; n += 1; g = run[0][0]
                if len(run) != 1 or not g or seen.setdefault(g, (u, F, R)) != (u, F, R) and (u, F, R) not in ALIKE: wrong.append(f"{u:04X}.F{F}.R{R}")
    return n, wrong
