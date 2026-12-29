#!/usr/bin/env python3
"""Characters that share a shape really share it: the a of å, ą and Cyrillic а is the plain a, in every variable font.

    python3 tools/qa_shapes.py [font file ...]       # build/var by default. Exit code 1 if a shape differs without a reason
    python3 tools/qa_shapes.py --map                 # write docs/shape-map.md: which character follows which template, with its measurements

The template of a family is its plain letter. Three rules:
1. An accented letter holds its plain letter, unchanged: the same outline, moved sideways at most.
2. A letter that looks the same in Greek or Cyrillic is the same (TWINS).
3. An accent is the same over every letter of normal width, in one size for small letters and one for capitals (CARRIERS).
What differs on purpose stands in WHY with its reason, which docs/shape-map.md repeats. A new difference needs a line there, or a redraw."""
import collections, glob, os, sys, unicodedata
from multiprocessing import Pool
import skia
from fontTools.pens.basePen import BasePen
from fontTools.ttLib import TTFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MAP = os.path.join(ROOT, "docs", "shape-map.md")
TWINS = dict(zip("АВЕЅІЈКМНОРСТХҮԚԜӀаеѕіјорсухԛԝһԁӏ" "ΑΒΕΖΗΙΚΜΝΟΡΤΥΧοϹϲϳ", "ABESIJKMHOPCTXYQWIaesijopcyxqwhdl" "ABEZHIKMNOPTYXoCcj"))
CARRIERS = ("aceonrsuyz", "ACEONRSUYZ")
MARKS = {0x300: "grave", 0x301: "acute", 0x302: "circumflex", 0x303: "tilde", 0x304: "macron", 0x306: "breve", 0x307: "dot", 0x308: "dieresis", 0x30A: "ring", 0x30C: "caron"}
GREEK_FRONT = {0x313, 0x314}
SLACK = 1.6                    # units: rounding, and between weights
AREA = 0.013                   # of the letter's own ink that may be missing: the sliver where a tail or slash is joined on
WHY = [                        # (fonts, heaviest weight up to which the rule still holds, test on (character, plain letter, its marks), reason)
    ("Mono", 0, lambda c, b, m: c in "ƠơƯưỚỜỞỠỢớờởỡợỨỪỬỮỰứừửữự", "the horn needs room, and the cell has one width"),
    ("Mono", 0, lambda c, b, m: b in "dtlLrkRK" and 0x30C in m, "the caron stands beside or over a narrow letter and needs room in the cell"),
    ("Mono", 0, lambda c, b, m: b in "αεηιουωρ" and m & GREEK_FRONT, "breathing and accent side by side are wider than the letter, and the cell has one width"),
    ("Mono", 0, lambda c, b, m: b in "ΑΕΗΙΟΡΥΩ" and m & GREEK_FRONT, "a capital shares the cell with the breathing in front of it: narrower, and lighter in bold"),
    ("Mono", 600, lambda c, b, m: len(m) > 1 or c in "ϔѶѷ", "bold accents side by side are wider than the letter, and the cell has one width: the letter gives way so they stay apart"),
]


class _Pen(BasePen):
    def __init__(self, gs): super().__init__(gs); self.p = skia.Path()
    def _moveTo(self, a): self.p.moveTo(*a)
    def _lineTo(self, a): self.p.lineTo(*a)
    def _curveToOne(self, a, b, c): self.p.cubicTo(*a, *b, *c)
    def _qCurveToOne(self, a, b): self.p.quadTo(*a, *b)
    def _closePath(self): self.p.close()


def shape(gs, n):
    pen = _Pen(gs); gs[n].draw(pen); pen.p.setFillType(skia.PathFillType.kWinding); return pen.p


def parts(path):
    """The separate outlines of a shape, each as its list of points."""
    out = []
    for verb, pts in path:
        if verb == skia.Path.kMove_Verb: out.append([(pts[0].x(), pts[0].y())])
        elif pts and verb != skia.Path.kClose_Verb: out[-1] += [(q.x(), q.y()) for q in pts[1:]]
    return out


def same(a, b, dx, slack=SLACK, give=0):
    return len(a) == len(b) and all(abs(p[0] + dx - q[0]) <= slack + give and abs(p[1] - q[1]) <= slack for p, q in zip(a, b))


def area(path):
    try: s = skia.Simplify(path)
    except RuntimeError: s = path
    total = 0
    for c in parts(s):                                    # curves count by their control points: good enough for a sliver
        total += sum(p[0] * q[1] - q[0] * p[1] for p, q in zip(c, c[1:] + c[:1])) / 2
    return abs(total)


def holds(whole, plain):
    """Is the plain letter in the whole character, moved sideways at most? Outline by outline, or as an area where a mark is joined on."""
    A, B = parts(plain), parts(whole)
    for a in A:
        for b in B:
            if len(a) == len(b) and all(any(same(c, d, b[0][0] - a[0][0]) for d in B) for c in A): return True
    limit = AREA * area(plain); tried = set()
    heights = collections.defaultdict(list)
    for q in (q for b in B for q in b): heights[round(q[1])].append(q[0])
    votes = collections.Counter(round(x - p[0]) for a in A for p in a for h in (-1, 0, 1) for x in heights.get(round(p[1]) + h, ()))
    for dx, _ in votes.most_common(12):
        for e in (0, -0.5, 0.5):
            moved = skia.Path(plain); moved.offset(dx + e, 0)
            left = missing(moved, whole)
            if left is not None and left <= limit: return True
    return False


def missing(a, b):
    """How much of a lies outside b. Skia gives up on some near-equal curves: a hair's shift gets it going again."""
    for hair in (0, 0.07, -0.13):
        try:
            q = skia.Path(a); q.offset(0, hair); return area(skia.Op(q, b, skia.PathOp.kDifference_PathOp))
        except RuntimeError: pass
    return None


def family(cmap):
    """Character -> (plain letter, marks)."""
    out = {}
    for u in cmap:
        c = chr(u); d = unicodedata.normalize("NFD", c)
        if c in TWINS: out[c] = (TWINS[c], frozenset())
        elif len(d) > 1 and unicodedata.category(c)[0] == "L" and unicodedata.category(d[0])[0] == "L" and ord(d[0]) in cmap and u < 0x3000:
            out[c] = (d[0], frozenset(map(ord, d[1:])))
    return {c: v for c, v in out.items() if ord(v[0]) in cmap}


def reason(font, w, c, b, m):
    return next((r for f, top, test, r in WHY if f in font and w > top and test(c, b, m)), None)


def check(job):
    path, w, size = job; f = TTFont(path); cmap = f.getBestCmap(); axes = {a.axisTag for a in f["fvar"].axes}
    gs = f.getGlyphSet(location={"wght": w, **({"opsz": size} if "opsz" in axes else {})}); font = os.path.basename(path).split("[")[0]
    S = {}; get = lambda c: S.setdefault(c, None) or S.__setitem__(c, shape(gs, cmap[ord(c)])) or S[c]
    bad, okay, n = [], collections.Counter(), 0
    for c, (b, m) in family(cmap).items():
        n += 1; plain = get(b)
        if b in "ijіј" and any(unicodedata.combining(chr(k)) == 230 for k in m):      # the accent takes the place of the dot
            keep = skia.Path(); lift = max(p[1] for q in parts(get("x")) for p in q) + 20
            for contour in _contours(plain):
                if contour.computeTightBounds().top() < lift: keep.addPath(contour)
            plain = keep
        if not holds(get(c), plain):
            r = reason(font, w, c, b, m)
            if r: okay[r] += 1
            else: bad.append(f"{c} does not hold the plain {b}")
    if "Joined" not in font:                                                          # Joined follows each country's school hand
        for group in CARRIERS:
            for mark, name in MARKS.items():
                first = None
                for b in group:
                    c = unicodedata.normalize("NFC", b + chr(mark))
                    if len(c) > 1 or ord(c) not in cmap: continue
                    base = parts(get(b)); own = [q for q in parts(get(c)) if not any(len(q) == len(a) and same([(0, y) for _, y in a], [(0, y) for _, y in q], 0, 3) for a in base)]
                    if not own: continue
                    left = min(x for q in own for x, _ in q); wide = max(x for q in own for x, _ in q) - left
                    key = sorted([(x - left, y) for x, y in q] for q in own); give = 0.15 * wide if "Mono" in font else 0      # there an accent narrows with a letter that is too wide for the cell, and its corners follow the stroke of its letter: 7 units at most, 18 in the design for 8px, a seventh of a pixel there
                    n += 1
                    if first is None: first = (c, key)
                    elif len(key) != len(first[1]) or not all(any(same(p, q, 0, (20 if size == 8 else 8) if "Mono" in font else 7 if size == 8 else 4, give) for q in first[1]) for p in key): bad.append(f"{name} of {c} differs from that of {first[0]}")
    return font, w, size, n, bad, okay


def _contours(path):
    out = []
    for verb, pts in path:
        if verb == skia.Path.kMove_Verb: out.append(skia.Path()); out[-1].moveTo(pts[0])
        elif verb == skia.Path.kLine_Verb: out[-1].lineTo(pts[1])
        elif verb == skia.Path.kQuad_Verb: out[-1].quadTo(pts[1], pts[2])
        elif verb == skia.Path.kClose_Verb: out[-1].close()
    return out


def shape_map():
    """docs/shape-map.md: every template with its measurements and the characters that follow it."""
    var = f"{ROOT}/build/var/"; fonts = ["ArbuxSans", "ArbuxNarrow", "ArbuxMono"]; T = {}
    for f in fonts:
        t = TTFont(next(p for p in glob.glob(glob.escape(var) + f + "*.ttf") if os.path.basename(p).split("[")[0] == f)); cmap = t.getBestCmap()
        for w in (400, 800):
            gs = t.getGlyphSet(location={"wght": w, "opsz": 16}); T[f, w] = lambda c, gs=gs, cmap=cmap: shape(gs, cmap[ord(c)])
        if f == "ArbuxSans": fam = family(cmap)
    box = lambda p: p.computeTightBounds(); num = lambda v: str(round(v)).replace("-", "\u2212")

    def stem(path, y):                                     # width of the first stroke met at a height
        band = skia.Path(); band.addRect(skia.Rect.MakeLTRB(-500, y - 0.5, 3000, y + 0.5)); cut = skia.Op(path, band, skia.PathOp.kIntersect_PathOp)
        first = min(parts(cut), key=lambda c: min(p[0] for p in c)); return max(p[0] for p in first) - min(p[0] for p in first)
    follow = collections.defaultdict(list)
    for c, (b, m) in fam.items(): follow[b].append(c)
    out = ["# Shape map", "", "Written by `python3 tools/qa_shapes.py --map`. Don't edit it by hand: change the drawing or `tools/qa_shapes.py`.", "",
           "Which characters share a shape, and the measurements of the shape they share. The **template** is the plain letter. Everything in its row holds",
           "that letter unchanged, in every weight and size: `tools/qa_shapes.py` compares the outlines and stops the build when one differs without a reason below.",
           "Numbers are in thousandths of the text size, at Regular and 16px. How far curves go past a line is in `docs/design-spec.md`, \"Where letters end\".", "",
           "## Thickness of an upright stroke (the stem of n)", "", "| Font | Regular | ExtraBold |", "|---|---|---|"]
    out += [f"| {f[5:]} | {num(stem(T[f, 400]('n'), 250))} | {num(stem(T[f, 800]('n'), 250))} |" for f in fonts]
    out += ["", "## Letters", "", "| Template | Bottom to top | Width in Sans | Narrow | Mono | Follow it |", "|---|---|---|---|---|---|"]
    for b in sorted(follow, key=lambda c: (ord(c) > 0x7F, ord(c))):
        s = box(T["ArbuxSans", 400](b)); w = []
        for f in fonts[1:]:
            try: w.append(num(box(T[f, 400](b)).width()))
            except KeyError: w.append("\u2013")
        out.append(f"| {b} | {num(s.top())} to {num(s.bottom())} | {num(s.width())} | {' | '.join(w)} | {' '.join(sorted(follow[b]))} |")
    out += ["", "## Accents", "", "One drawing for small letters and one for capitals. Narrow letters (i j l t f) carry a smaller copy.", "",
            "| Accent | Over small letters, width x height | Over capitals |", "|---|---|---|"]
    for mark, name in MARKS.items():
        cell = []
        for group in CARRIERS:
            c, b = next((unicodedata.normalize("NFC", b + chr(mark)), b) for b in group if len(unicodedata.normalize("NFC", b + chr(mark))) == 1)
            over = box(T["ArbuxSans", 400](b)).bottom(); own = [box(k) for k in _contours(T["ArbuxSans", 400](c)) if box(k).bottom() > over + 20]
            cell.append(f"{num(max(q.right() for q in own) - min(q.left() for q in own))} x {num(max(q.bottom() for q in own) - min(q.top() for q in own))}")
        out.append(f"| {name} | {cell[0]} | {cell[1]} |")
    out += ["", "## What differs on purpose", "", "| Font | From weight | Why |", "|---|---|---|"]
    out += [f"| {f} | {'all' if not top else 'above ' + str(top)} | {r[0].upper() + r[1:]} |" for f, top, _, r in WHY]
    return "\n".join(out) + "\n"


def main(argv=None):
    if argv == ["--map"]:
        open(MAP, "w", encoding="utf-8").write(shape_map()); print("wrote docs/shape-map.md"); return 0
    files = argv or [f for f in sorted(glob.glob(f"{glob.escape(ROOT)}/build/var/Arbux*.ttf")) if not any(k in f for k in ("Micro", "Colour", "Math"))]
    jobs = []
    for f in files:
        sizes = (8, 16, 72) if any(a.axisTag == "opsz" for a in TTFont(f)["fvar"].axes) else (16,)
        jobs += [(f, w, s) for s in sizes for w in (200, 400, 700, 800)]
    found = collections.defaultdict(list); total = collections.Counter(); allowed = collections.defaultdict(collections.Counter)
    with Pool() as pool:
        for font, w, size, n, bad, okay in pool.imap(check, jobs):
            total[font] += n; allowed[font].update(okay)
            for b in bad: found[font, b].append(f"{w}" + (f" at {size}" if size != 16 else ""))
    for font in total:
        bad = {b: at for (f, b), at in found.items() if f == font}
        print(f"{'FAIL' if bad else 'PASS'}  {font}: {total[font]} shapes compared, {len(bad)} differ" + (f", {sum(allowed[font].values())} differ for a stated reason" if allowed[font] else ""))
        for b, at in list(bad.items())[:60]: print(f"    {b} ({', '.join(at[:6])})")
    print(f"Shapes: {sum(total.values())} compared with their template, {len(found)} differ")
    stale = not argv and (not os.path.exists(MAP) or open(MAP, encoding="utf-8").read() != shape_map())
    if stale: print("FAIL  docs/shape-map.md is out of date: python3 tools/qa_shapes.py --map")
    return 1 if found or stale or not files else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
