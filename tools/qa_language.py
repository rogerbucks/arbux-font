#!/usr/bin/env python3
"""The design language holds: every rule of docs/design-language.md that can be measured, checked on the drawings themselves.

    python3 tools/qa_language.py        # a few seconds, no build needed. Exit code 1 if a letter breaks a rule without a reason

1. Curves go past their line by one amount (every Latin, Greek and Cyrillic letter).
2. Parts that recur are one drawing: bowls, arches, feet, hooks, bars, dots, open ends (FAMILIES).
3. Turned and mirrored letters are the plain letter, turned or mirrored: И is N, Я is R, ɔ is c (TURNED, and every letter that Unicode calls so).
4. Letters are drawn with one stroke, at full strength in Regular.
5. Two accents side by side (Vietnamese ấ ầ ẩ) never touch, upright or slanted, at any weight or size.
6. On a playing card the rank and its suit stand evenly: as much room above and below them as between them, and
   the holes in its letters and figures stay open.
7. A fraction is in balance: its two figures have the same air between them and the bar.
WHY holds what differs on purpose, with the reason. Characters that hold a whole other letter are the business of qa_shapes.py."""
import copy, itertools, math, os, sys, unicodedata
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, pathops, skia
from scipy import ndimage
import varstroke as vs
import glyphs, accents, build_var as bv, extras, on_lines
from glyphs import G, P
from skeleton import Dot
from more_cards import DOWN, RANK, SUIT, UP
from more_tiles import LAYERS

SLACK = 1.5
WHY = {"ᵬ": "the wave lies across the stem", "ᵭ": "the same", "ꙮ": "a sign made of eyes, not a letter on lines", "ᴥ": "drawn as a bear's face", "ﬆ": "the arc of the joined st stands free between two heights",
       "Ɯ": "Unicode's name is a mistake: this letter is a large ɯ, with round arches", "ᴉ": "the dot goes below the line, at its own distance",
       "ᶔ": "keeps the hook on the outside", "ⱹ": "keeps its tail below the line", "ꝿ": "an insular g has two shapes, and this is the rounder one", "Ꝿ": "the same, as a capital",
       "ꞁ": "l has a foot, which would read as r at the top", "Ɥ": "a large ɥ with a round arch, as Unicode asks", "Ꟶ": "half an H: its bar is as long as in Ⱶ, plus the stem",
       "ꟺ": "a large ɯ lying in the line, with round arches", "ꭨ": "the tilde stays level", "ʮ": "the top bends away from the tail", "ʯ": "the same",
       "ɐ": "keeps the printed a, turned, so that it is not taken for the turned ɑ", "ᴟ": "a small letter lying on its side", "Ꞁ": "L has no turned twin of its own height"}


def at(W):
    return P(**dict(bv.AIRYK, **bv.weight_params(W), W=W, regular=min(W, bv.WGHT[400])))


PS = {W: at(W) for W in (bv.WGHT[200], bv.W_TEXT, bv.WGHT[800])}
CODE = {chr(u): n for n, (u, _) in reversed(G.items()) if u}


def draw(c, p):
    return G[CODE[c]][1](p)[0]


def pts(s, step=12):
    if isinstance(s, Dot): return [(s.x, s.y)]
    out = []; me = skia.PathMeasure(s.p, False)
    while True:
        n = max(2, int(me.getLength() / step))
        out += [(q.x(), q.y()) for q in (me.getPosTan(me.getLength() * i / n)[0] for i in range(n + 1))]
        if not me.nextContour(): return out


def level(c, p, lo, hi):
    """Height of the level bar of c between two shares of its cap height or x-height."""
    top = p.cap if c.isupper() else p.asc if c in "ħđƀђћ" else p.xh; ys = []
    for s in draw(c, p):
        if isinstance(s, Dot): continue
        for v, q in s.p:
            if v == skia.Path.kLine_Verb and abs(q[0].y() - q[1].y()) < 0.5 and abs(q[0].x() - q[1].x()) > 1 and lo * top <= q[0].y() <= hi * top: ys.append(q[0].y())
    return ys[0] if ys else None


def bowl(c, p):
    """Width and height of the ring in c."""
    b = [accents._bounds([s]) for s in draw(c, p) if not isinstance(s, Dot) and math.dist(*[(q.x(), q.y()) for q in (s.p.getPoint(0), s.p.getPoint(s.p.countPoints() - 1))]) < 1]
    return (b[0][2] - b[0][0], b[0][3] - b[0][1]) if b else None


def ends(c, p):
    q = pts(next(s for s in draw(c, p) if not isinstance(s, Dot))); return q[0][1], q[-1][1]


def gap(c, p):
    """The opening of a c: heights at which its stroke ends."""
    if c == "€":                                                     # its pen is finer than that of the letters in bold: it opens as a C does with that pen
        fine = copy.copy(p); fine.W = p.W * extras.wscale("Euro", p.W) if "Euro" in glyphs.G else p.W * extras.wscale(CODE[c], p.W)
        if gap("C", fine) == tuple(sorted((round(v, 1) for v in ends(c, p)))): return gap("C", p)
    q = pts(next(s for s in draw(c, p) if not isinstance(s, Dot))); return tuple(sorted((round(q[0][1], 1), round(q[-1][1], 1))))


dots = lambda c, p: tuple(sorted({round(s.r, 1) for s in draw(c, p) if isinstance(s, Dot)}))
size = lambda c, p: (lambda b: (b[2] - b[0], b[3] - b[1]))(accents._bounds(draw(c, p)))
FAMILIES = [        # (what, the letters, what is measured)
    ("round bowl", "bdpqgoþơ", bowl), ("small letters as wide as n", "nhu", lambda c, p: (size(c, p)[0],)),
    ("opening of the round capitals", "CƆ€", gap), ("opening of the round small letters", "cɔ", gap),
    ("bar of the straight capitals", "EHÆ", lambda c, p: (level(c, p, 0.45, 0.6),)), ("bar in the middle of round capitals", "ΘЭЄ", lambda c, p: (level(c, p, 0.45, 0.6),)),
    ("bar of tall letters", "ħđƀђћ", lambda c, p: (level(c, p, 0.7, 0.95),)), ("bar of f and t", "ft", lambda c, p: (level(c, p, 0.7, 1.0),)),
    ("dot of i and j", "ijі", dots), ("dot of the punctuation", ".:!?…", dots), ("dot with a tail, a little smaller in bold", ",;’", dots), ("width of H N U T", "HNUTИП", lambda c, p: (size(c, p)[0],)),
    ("width of the figures 6 8 9", "689", lambda c, p: (size(c, p)[0],)), ("width of the figures 2 and 4", "24", lambda c, p: (size(c, p)[0],)),
]
TURNED = {"И": ("N", "mirror"), "Я": ("R", "mirror"), "ʌ": ("v", "turn"), "Λ": ("V", "turn")}


def moved(points, how):
    if how == "turn": return [(-x, -y) for x, y in points]
    return [(-x, y) for x, y in points]


def same(a, b):
    """Largest distance between two drawings laid over each other."""
    if not a or not b: return 999
    ax, ay = min(x for x, _ in a), min(y for _, y in a); bx, by = min(x for x, _ in b), min(y for _, y in b)
    a = [(x - ax, y - ay) for x, y in a]; b = [(x - bx, y - by) for x, y in b]
    far = lambda u, v: max(min(math.dist(q, r) for r in v) for q in u)
    return max(far(a, b), far(b, a))


def turned():
    out = dict(TURNED)
    for c in CODE:
        n = unicodedata.name(c, "")
        for word, how in (("TURNED ", "turn"), ("REVERSED ", "mirror")):
            if n.startswith(("LATIN", "GREEK", "CYRILLIC")) and word in n and "WITH" not in n and "MODIFIER" not in n:
                try: b = unicodedata.lookup(n.replace(word, ""))
                except KeyError: continue
                if b in CODE: out.setdefault(c, (b, how))
    return out


BESIDE = 35            # units between two accents that stand side by side: 0.3 pixels at 8px


def beside(c, wght, opsz, lean):
    """The space between the hat of c and the accent beside it, in the finished outline."""
    wp = bv.weight_params(bv.WGHT[wght]); W = bv.WGHT[wght] + bv.small_add(wght, opsz)
    if "xh" in bv.OPSZ[opsz]: wp["xh"] = bv.OPSZ[opsz]["xh"] + (wp["xh"] - bv.AIRYK["xh"])
    p = P(**dict(bv.AIRYK, **dict(bv.OPSZ[opsz], **wp), W=W, air=bv.small_air(wght, opsz), **(bv.ITALIC if lean else {})))
    st = G[CODE[c]][1](p)[0]; R = bv.corner(W) if wght > 400 else W
    path = pathops.Path()
    vs.draw(vs.slim_contours(bv.slant(st, p) if lean else st, W, regular=R, slant=bv.SLANT if lean else 0), path.getPen(), nd=2)
    path.simplify(); top = p.cap if c.isupper() else p.xh; marks = []
    for k in path.contours:
        q = [z for _, z in k.segments for z in z]
        if min(y for _, y in q) > top - 20: marks.append([(a[0] + (b[0] - a[0]) * i / 8, a[1] + (b[1] - a[1]) * i / 8) for a, b in zip(q, q[1:] + q[:1]) for i in range(8)])
    return min(math.dist(a, b) for a in marks[0] for b in marks[1]) if len(marks) == 2 else 0


def cards():
    """A playing card and its three gaps from top to bottom, for every card with a rank."""
    for uv, layers in LAYERS.items():
        if 0x1F0A1 <= uv <= 0x1F0F5 and uv not in (0x1F0BF, 0x1F0CF, 0x1F0DF, 0x1F0E0):
            edge, (_, face) = (a for a in layers()); half = edge[1].box[3] - 40; parts = sorted((c.bounds[1], c.bounds[3]) for c in face.p.contours)
            mid = (UP - RANK / 2 + DOWN + SUIT / 2) / 2; low = max(t for _, t in parts if t < mid); high = min(b for b, _ in parts if b > mid)
            yield chr(uv), half - face.box[3], high - low, face.box[1] + half


def picture(path):
    """A path as a grid of dots, two units each."""
    s = skia.Surface(700, 560); c = s.getCanvas(); c.clear(0xFFFFFFFF); c.translate(100, 440); c.scale(0.5, -0.5); c.drawPath(path, skia.Paint(AntiAlias=False))
    return np.asarray(s.makeImageSnapshot().toarray())[:, :, 0] < 128


HOLE = 36              # units across the smallest hole in the rank of a card; the 4 had 16 until 2026-12-30


def holes():
    """How wide the holes in the rank of a card are: the largest circle that fits in each."""
    import more_cards as mc
    for r in mc.RANKS:
        a = mc.rank(r).move(300, 200); p = skia.Path()
        for ops in a.contours():
            for o in ops: p.moveTo(*o[1]) if o[0] == "M" else p.lineTo(*o[1]) if o[0] == "L" else p.quadTo(*o[1], *o[2])
            p.close()
        white = ~picture(p); lab, k = ndimage.label(white); far = ndimage.distance_transform_edt(white)
        for i in range(1, k + 1):
            if i != lab[0, 0] and (lab == i).sum() > 4: yield r, 4 * far[lab == i].max()


BALANCE = 14           # units between the air on the two sides of a fraction's bar: ¼, which looks good, has 4; ½ had 31 and ¾ 66 until 2026-12-30


def balance(c, W, p):
    """The air between each figure of a fraction and the bar: the average distance over the height of the figure, the near parts counting most."""
    class Pen:
        def __init__(s): s.p = skia.Path()
        def moveTo(s, a): s.p.moveTo(*a)
        def lineTo(s, a): s.p.lineTo(*a)
        def qCurveTo(s, a, b): s.p.quadTo(*a, *b)
        def closePath(s): s.p.close()
    st = draw(c, p); n = max(range(len(st)), key=lambda i: st[i].p.getBounds().height()); w = W * extras.wscale(CODE[c], W); part = []
    for k in (st[:n], [st[n]], st[n + 1:]):
        out = Pen(); vs.draw(vs.slim_contours(k, w, regular=min(w, bv.WGHT[400])), out, dx=0, nd=2); part.append(picture(out.p))
    far = 2 * ndimage.distance_transform_edt(~part[1]); air = []
    for a, side in ((part[0], -1), (part[2], 0)):
        air.append(1 / np.mean([1 / far[y, np.flatnonzero(a[y])[side]] for y in np.flatnonzero(a.any(1))]))
    return air


def main():
    bad = []; n = 0
    for c, wght, opsz, lean in itertools.product("ấầẩẤẦẨ", (200, 400, 800), (5, 10, 16), (False, True)):
        n += 1; d = beside(c, wght, opsz, lean)
        if d < BESIDE: bad.append(f"{c}: {d:.0f} between its two accents, at least {BESIDE} (weight {wght}, {opsz}px{', slanted' if lean else ''})")
    for c, name in CODE.items():
        if unicodedata.category(c)[0] != "L" or not unicodedata.name(c, "").startswith(("LATIN", "GREEK", "CYRILLIC")) or name in accents.COMPOSITE or c in WHY or 0x1F00 <= ord(c) < 0x2000: continue
        for W, p in PS.items():
            pen = copy.copy(p); pen.W = min(p.W, extras.CALM.get(name, p.W))      # a crowded letter has a finer pen, so its middle line lies further out
            for s, up, d in on_lines.off(draw(c, p), pen):
                n += 1
                if SLACK < abs(d) <= on_lines.NEAR: bad.append(f"{c}: a curve ends {abs(d):.0f} {'short of' if d * up > 0 else 'further than'} where curves turn (stroke {W})")
        if extras.WSCALE.get(name, 1) != 1 and unicodedata.category(c) != "Lm" and c not in "ªº" and ord(c) < 0x530: bad.append(f"{c}: drawn with a thinner stroke than its neighbours")
    for what, letters, measure in FAMILIES:
        for W, p in PS.items():
            first = None
            for c in letters:
                if c not in CODE: continue
                v = measure(c, p); n += 1
                if v is None or None in v: bad.append(f"{what}: not found in {c}"); continue
                if first is None: first = (c, v)
                elif any(abs(a - b) > SLACK for a, b in zip(v, first[1])): bad.append(f"{what}: {c} has {tuple(round(x) for x in v)}, {first[0]} has {tuple(round(x) for x in first[1])} (stroke {W})")
    p = PS[bv.W_TEXT]
    for c, (b, how) in turned().items():
        if c in WHY: continue
        n += 1; d = same([q for s in draw(c, p) for q in pts(s)], moved([q for s in draw(b, p) for q in pts(s)], how))
        if d > 9: bad.append(f"{c}: not {b} {'turned round' if how == 'turn' else 'in the mirror'} ({d:.0f} apart)")
    import make_language                       # the page and this check describe the same rules
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); doc = "docs/design-language.md"
    if open(f"{root}/{doc}", encoding="utf-8").read() != make_language.files()[doc]: bad.append(f"{doc} is out of date: python3 tools/make_language.py")
    for c, *gaps in cards():
        n += 1
        if max(gaps) - min(gaps) > 15: bad.append(f"{c}: {gaps[0]:.0f} above the rank, {gaps[1]:.0f} between it and the suit, {gaps[2]:.0f} below: they should be about even")
    for r, wide in holes():
        n += 1
        if wide < HOLE: bad.append(f"card {r}: a hole is {wide:.0f} wide, at least {HOLE}")
    for c in map(chr, extras.VULGAR):
        for W, p in PS.items():
            n += 1; top, low = balance(c, W, p)
            if abs(top - low) > BALANCE: bad.append(f"{c}: {top:.0f} of air above the bar, {low:.0f} below it: they should be within {BALANCE} (stroke {W})")
    for b in bad: print("   ", b)
    print(f"Design language: {n} measurements, {len(bad)} break a rule")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
