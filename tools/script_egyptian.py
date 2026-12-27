"""Arbux Egyptian Hieroglyphs: original drawings for the picture signs of ancient Egypt (about 3200 BC to 400 AD). A preview until a specialist approves it.

Drawn with tools/signs.py from tools/signs/egyptian*.txt. What every sign must look like: docs/scripts/egyptian.txt.
The layout codes (U+13430 to U+13455) stack signs into groups, turn them round, put them inside a name ring or mark damage; tools/hiero_groups.py has the rules.
"""
import math
import hiero_groups as hg
from signs import load_once, parts, samples, sign_script, strokes

SCRIPT = dict(tag="egyp", name="Egyptian Hiero")
GALLERY = ("Africa", "Ancient Egyptian. Signs stack into groups, stand inside name rings, turn round and show damage when the layout codes ask for it", None)
METRICS = (1050, -250)
OPT = dict(high=1.3, width=(0.64, 0.255))
FORMS = sign_script(globals(), "egyptian", side=0.8, **OPT)
ABOUT = "Egyptian hieroglyphs are pictures of people, gods, animals, plants, buildings and tools. People and animals look to the left."
_l, _words = samples(FORMS)
QA = dict(code="Egyp", codes='13000-13455 13460-143FA', scale=(0, 1000), ocr=None, letters=_l, words=_words, ref=_l[0], trusted=["noto/NewGardiner.ttf", "noto/UniHieroglyphica.ttf"], pointed=_words, room=(-400, 1200), by_strokes=True)

LETTERS, SIDES = (globals()[k] for k in ("LETTERS", "SIDES"))      # made by sign_script
EXTRA = dict(ring="M 0 3 L 100 3 M 0 97 L 100 97", wall="M 0 7 L 100 7 M 0 93 L 100 93", tooth="F 3 1.5 13 1.5 13 12.5 3 12.5 F 3 87.5 13 87.5 13 98.5 3 98.5",
             hatch="W .7 M 0 24 L 24 0 M 0 49 L 49 0 M 0 74 L 74 0 M 0 99 L 99 0 M 25 99 L 99 25 M 50 99 L 99 50 M 75 99 L 99 75")
for _n, _t in EXTRA.items(): LETTERS[_n] = (None, lambda P, p=parts(_t, load_once("egyptian")[1]): (strokes(P, p, **OPT), {})); SIDES[_n] = .8
LAYOUT = {*range(0x13430, 0x13441), *range(0x13447, 0x13456)}
CORE = range(0x13000, 0x13430)      # the signs that also have small mirrored copies


def turned_signs():
    """{(code, selector): degrees clockwise} of the turned signs that Unicode lists, from tools/signs/turns-egyptian.txt; 0 stands for a lost sign without room around it."""
    import os
    with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "signs", "turns-egyptian.txt")) as f: rows = [l.split() for l in f if l[0] != "#"]
    return {(int(a, 16), int(b, 16)): int(c) for a, b, c in rows}


def room(path, made, names):
    """How large a square stays free in each corner, at the top, at the foot and in the middle of each sign, in units: {glyph: {joiner: size}}."""
    import numpy as np
    from PIL import Image, ImageDraw, ImageFont
    px = 8; cmap = {n: chr(int(n[3:], 16)) for n in names}; face = ImageFont.truetype(path, round(1000 * px / hg.U)); out = {}
    for n in names:
        x0, y0, x1, y1, pts = made.box(n)
        if not len(pts): continue
        h, w = hg.cell(x1 - x0, y1 - y0); W, H = w * px, h * px; im = Image.new("L", (W, H)); s = px / hg.U
        ImageDraw.Draw(im).text((W / 2 - (x0 + x1) / 2 * s, H / 2 + (y0 + y1) / 2 * s), cmap[n], 255, face, anchor="ls"); a = np.asarray(im) > 100; out[n] = {}
        for j, (sx, sy) in hg.SIDE.items():
            def ink(f):
                b, l = f[0] * px, f[1] * px; x = round((W - l) / 2 * (1 + sx)); y = round((H - b) / 2 * (1 - sy)); return a[max(0, y):y + b, max(0, x):x + l].mean()
            out[n][j] = next((f for f in hg.FREE if f[0] <= h and f[1] <= w and ink(f) < (.02 if j == 0x13439 else .05)), (3, 3))
    return out


def finish(path, woff2):
    """Small copies of every sign, turned and mirrored signs, the lines of name rings, and the rules that use them."""
    from fontTools.feaLib.builder import addOpenTypeFeaturesFromString
    from fontTools.ttLib.tables._c_m_a_p import CmapSubtable
    from made import Made
    made = Made(path); f = made.font; hm = f["hmtx"]; code = lambda n: int(n[3:9].split(".")[0], 16); ONE = ((1, 0), (0, 1)); FLIP = ((-1, 0), (0, 1))
    names = [n for n in LETTERS if n.startswith("uni") and code(n) not in LAYOUT]; free0 = room(path, made, names); signs, small_of, free, mirrored = {}, [], {}, {}

    def extent(n, m):
        pts = made.box(n)[4]; xs = [x * m[0][0] + y * m[1][0] for x, y in pts]; ys = [x * m[0][1] + y * m[1][1] for x, y in pts]; return min(xs), min(ys), max(xs), max(ys)

    def add(name, src, m=ONE, small=None):
        """A sign that can stand in a group: its box and its small copies, centred."""
        x0, y0, x1, y1 = extent(src, m); blank = code(src) in hg.BLANKS; signs[name] = (hg.BLANKS[code(src)] if blank else hg.cell(x1 - x0, y1 - y0)) + (small or "s" + name[3:],)
        if small: return
        small = signs[name][2]; free[small] = free0[src] if m == ONE else dict.fromkeys(hg.INSERTS, (4, 4))
        for k, z in enumerate(hg.SIZES): small_of.append((f"{small}{k or ''}", None if blank else src, tuple((a * z, b * z) for a, b in m), (-(x0 + x1) / 2 * z, hg.MID - (y0 + y1) / 2 * z)))
    for n in names: add(n, n)
    turns = turned_signs(); uvs = {}
    for (u, v), a in turns.items():
        src = f"uni{u:04X}"; n = f"{src}.v{v - 0xFE00}"; uvs.setdefault(v, []).append((u, n)); t = math.radians(-a); m = ((math.cos(t), math.sin(t)), (-math.sin(t), math.cos(t)))
        if not a:      # a lost sign that meets its neighbours
            x0, y0, x1, y1, _ = made.box(src); z = (1 + 2 * 20 / (y1 - y0)); m = ((z, 0), (0, z)); made.put(n, round((x1 - x0) * z), src, m, (-x0 * z, (y0 + y1) / 2 * (1 - z))); add(n, src, m); continue
        x0, y0, x1, y1 = extent(src, m); side = made.box(src)[0]; low = made.box(src)[1]; made.put(n, round(x1 - x0 + 2 * side), src, m, (side - x0, (low if y1 - y0 < 870 else hg.MID - (y1 - y0) / 2) - y0)); add(n, src, m)
    for n in names:
        x0, y0, x1, y1, pts = made.box(n)
        if not len(pts) or {(round((x0 + x1 - x) / 6), round(y / 6)) for x, y in pts} == {(round(x / 6), round(y / 6)) for x, y in pts}: continue      # the same both ways
        made.put(n + ".m", hm[n][0], n, FLIP, (hm[n][0], 0)); mirrored[n] = n + ".m"; add(n + ".m", n, FLIP, None if code(n) in CORE else "s" + n[3:])
    rings = {"Qe": "ring", "Qf": "wall"}; text, made_of = hg.rules(signs, mirrored, free, rings, {f: f"blank{f:X}" for f in hg.BLANKS})

    def line(kind, x0, x1):
        """The two lines of a ring from x0 to x1, with teeth for a wall."""
        a, _, b, _, _ = made.box(kind); z = (x1 - x0) / (b - a); out = [(kind, ((z, 0), (0, 1)), (x0 - a * z, 0))]
        if kind == "wall":
            w = made.box("tooth"); pitch = 190; n = round((x1 - x0) / pitch); out += [("tooth", ONE, (x0 + (i + .5) * (x1 - x0) / n - (w[0] + w[2]) / 2, 0)) for i in range(n)]
        return out
    put = made.put
    for n in ("Q", "Qe", "Qf"): put(n, 0)
    for n, (m, k, M) in made_of["starts"].items(): w = made_of["wide"](m, k, M); made.join(n, w, line(rings["Q" + m], -10, w + 10) if m else [])
    for m, kind in (("e", "ring"), ("f", "wall")): made.join(m + "begin", 0, line(kind, -100, 10)[:1]); made.join(m + "end", 0, line(kind, -10, 100)[:1])
    for u, (h, w) in hg.BLANKS.items(): put(f"blank{u:X}", w * hg.U + 30)
    for n in made_of["num"]: put(n, 0)
    seen = {f"d{q}_{h}_{w}": (q, h, w) for q, h, w in made_of["damage"]}; a, b, c, d, _ = made.box("hatch")
    for g, k in made_of["sized"]:
        if g not in seen: put(f"{g}.k{k}", 0); continue
        q, h, w = seen[g]; z = hg.SIZES[k] * hg.U; X, Y = w * z / 2, h * z / 2; put(f"{g}.k{k}", 0, "hatch", ((X / (c - a), 0), (0, Y / (d - b))), ((0 if q > 1 else -X) - a * X / (c - a), (-Y if q % 2 else 0) - b * Y / (d - b)))
    for n, src, m, at in small_of: put(n, 0, src, m, at)
    print(f"glyphs: {len(made.order)}")
    f = made.close(); t = CmapSubtable.newSubtable(14); t.platformID, t.platEncID, t.language, t.cmap, t.uvsDict = 0, 5, 0, {}, uvs; f["cmap"].tables.append(t)
    addOpenTypeFeaturesFromString(f, text); return made.save(woff2)


def text_test(face):
    """Groups of signs taken by turns from the whole script: every sign is there, in its place, inside the group and clear of the others."""
    import random
    pick = random.Random(5); names = face.names; signs = [u for u in range(0x13000, 0x13430)] + [u for u in FORMS if u >= 0x13460]; pick.shuffle(signs); wrong, n = [], 0; left = iter(signs * 9)
    at = {}
    for i, name in enumerate(names):
        if name[:3] in ("s13", "s14", "uni") and not name.endswith(".m"): at[i] = int(name[1:6] if name[0] == "s" else name[3:8], 16)
        elif name[:2] == "m1": at[i] = int(name[1:6], 16)

    def boxes(text):
        run, wide = face.shape(text); out = []
        for g, _, x, y in run:
            b = face.path(g).getBounds()
            if g in at and not b.isEmpty(): out.append((at[g], b.left() + x, b.top() + y, b.right() + x, b.bottom() + y))
        return out, wide
    V, H, O, C = "\U00013430", "\U00013431", "\U00013437", "\U00013438"; slack = 12     # a box is rounded to units, so signs may come this close
    # rows of a stack, from the top; a list inside a row is a stack of its own
    shapes = [[1, 1], [1, 1, 1], [2, 1], [1, 2], [2, 2], [3, 1], [1, 3], [2, 1, 2], [1, 1, 1, 1], [[1, [1, 1]], 1], [[[2, 1], 1], 1], [1, [1, [1, 2]]]]
    def write(row, level=0):      # returns the text and a tree of codes. The last two rows of four take low signs: four tall ones are more than a stack can hold
        if row == 1: u = next(left) if level < 2 else next(u for u in left if face.path(names.index(f"uni{u:04X}")).getBounds().height() < 260); return chr(u), u
        items = [1] * row if isinstance(row, int) else row; ts = []
        for it in items:
            if isinstance(it, list): t = [write(r) for r in it]; ts.append((O + V.join(a for a, _ in t) + C, ["stack", *(b for _, b in t)]))
            else: ts.append(write(it) if it == 1 else write(it))
        return H.join(a for a, _ in ts), ["row", *(b for _, b in ts)]
    def bounds(tree, place):
        """The box of a part of the group; False if parts of it overlap."""
        if not isinstance(tree, list): return place.pop(0)[1:]
        b = [bounds(t, place) for t in tree[1:]]
        if not all(b): return False
        for p, q in zip(b, b[1:]):
            if (p[2] > q[0] + slack) if tree[0] == "row" else (p[1] < q[3] - slack): return False
        return min(x[0] for x in b), min(x[1] for x in b), max(x[2] for x in b), max(x[3] for x in b)
    codes = lambda t: [c for x in t[1:] for c in codes(x)] if isinstance(t, list) else [t]
    for i in range(1200):
        rows = [write(r, k * (len(shapes[i % len(shapes)]) > 3)) for k, r in enumerate(shapes[i % len(shapes)])]; tree = ["stack", *(t for _, t in rows)]; text = V.join(t for t, _ in rows); got, wide = boxes(text); n += 1
        if [g[0] for g in got] != codes(tree): wrong.append("-".join(f"{ord(c):X}" for c in text)); continue
        b = bounds(tree, list(got))
        if not b or b[0] < -slack or b[2] > wide + slack or b[1] < -60 or b[3] > 970: wrong.append("-".join(f"{ord(c):X}" for c in text))
    for i in range(420):      # a small sign set into another, or laid over it
        a, b = next(left), next(left); j = [*hg.INSERTS, hg.OVERLAY][i % 8]; got, wide = boxes(chr(a) + chr(j) + chr(b)); n += 1; m = lambda g, k: (g[k] + g[k + 2]) / 2; sx, sy = hg.SIDE.get(j, (0, 0))
        ok = [g[0] for g in got] == [a, b] and (m(got[1], 1) - m(got[0], 1)) * sx >= -5 and (m(got[1], 2) - m(got[0], 2)) * sy >= -5 and (sx or abs(m(got[1], 1) - m(got[0], 1)) < 5) and (sy or abs(m(got[1], 2) - m(got[0], 2)) < 5)
        if not ok: wrong.append(f"{a:X}-{j:X}-{b:X}")
    for i in range(200):      # a name ring: smaller signs between its two ends, nothing above or below the lines
        s = [next(left) for _ in range(3)]; got, wide = boxes("\U00013379\U0001343C" + chr(s[0]) + chr(s[1]) + V + chr(s[2]) + "\U0001343D\U0001337A"); n += 1
        if [g[0] for g in got] != [0x13379, *s, 0x1337A] or any(g[2] < 60 or g[4] > 850 or g[1] < got[0][1] or g[3] > got[-1][3] for g in got[1:-1]): wrong.append("ring-" + "-".join(f"{c:X}" for c in s))
    for (u, v), a in turned_signs().items():
        run, _ = face.shape(chr(u) + chr(v)); n += 1
        if [names[g[0]] for g in run] != [f"uni{u:04X}.v{v - 0xFE00}"]: wrong.append(f"{u:X}-{v:X}")
    return n, wrong
