"""The rest of the agreed character set (December 2026 completion pass).

  - Latin-1 leftovers: superscript and fraction figures, ordinals, currency sign, micro sign
  - punctuation and maths: per mille, fraction slash, numero, primes, infinity, root, sum, product,
    increment, integral, partial, lozenge, ohm
  - standalone (spacing) accents, capital sharp S, long s, n-apostrophe, dotless j, modifier apostrophes
  - Greek question mark, ano teleia, spacing tonos and dialytika tonos
  - Cyrillic for Kazakh, Tatar, Bashkir, Uzbek, Azerbaijani, Tajik, Kyrgyz (descender letters, schwa,
    barred o, straight u with bar, …) and their accented forms
  - Latin schwa (Azerbaijani) and the remaining Latin Extended Additional letters
  - fi / fl ligatures, superior / inferior / numerator / denominator figures and vulgar fractions

Imported at the end of glyphs.py, after scripts.py; registers into glyphs.G.
"""
import copy
import math
import skia
import unicodedata
import json
import os
import accents
import scripts
from accents import name_of, _bounds, _shift, _make, _register, ABOVE, mk_acute, mk_dieresis, mk_dot, _gap, _h, _light
from glyphs import G, S, Dot, m, cm, _se, ring, rotate180, mirror_x, fw, pdot, pr, comma_strokes, high_comma, high_turned, foot_tail, grow, clear, quote_gap
import symbols
from symbols import sym, xform, arc, poly, ax

WSCALE = {}          # glyph -> stroke weight factor (small figures are drawn lighter so they don't look bold)
SYM_CAP = {}         # glyph -> stroke above which it grows only a third as fast (symbols whose gaps close in bold)
MONO_CAP = {}        # the same for Arbux Mono, where wide glyphs are squeezed (default: SYM_CAP)
MONO_RATE = {}
SYM_RATE = {}        # glyph -> how fast it grows past SYM_CAP, if not a third (0: stops there)


def wscale(name, W, mono=False):
    """Stroke factor for a glyph at stroke W: WSCALE, and for capped symbols a slower climb past SYM_CAP."""
    pen = None if mono else CALM.get(name)
    if pen and W > pen: return wscale(name, pen, mono) * pen / W
    f = WSCALE.get(name, 1.0) * (MONO_WSCALE.get(name, 1.0) if mono else 1.0)
    cap = MONO_CAP.get(name, SYM_CAP.get(name)) if mono else SYM_CAP.get(name)
    if cap and W > cap:
        f *= (cap + (W - cap) * (MONO_RATE.get(name, SYM_RATE.get(name, 1 / 3)) if mono else SYM_RATE.get(name, 1 / 3))) / W
    return min(f, CALM_MONO[name] / W) if mono and W > 72 and name in CALM_MONO else f


def _strokes(file, usual):
    """Glyph -> stroke in ExtraBold, for the crowded characters listed in calm.txt and calm_mono.txt."""
    lines = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), file), encoding="utf-8")
    return {l.split()[0]: int((l.split() + [usual])[1]) for l in lines if l.strip() and l[0] != "#"}


CALM, CALM_MONO = _strokes("calm.txt", 128), _strokes("calm_mono.txt", 102)
CALM.update(dict.fromkeys(("uni0437", "uni0499", "uni04DF", "uni0511"), 134))      # з ҙ ӟ ԑ: three level strokes, like s


def calm():
    """The characters of tools/calm.txt are drawn for a finer pen, at their full height and size."""
    def drawn(fn, pen):
        def draw(P):
            if P.W <= pen: return fn(P)
            Q = copy.copy(P); more = P.W - pen; Q.W = pen; Q.nw -= 0.75 * more; Q.capw -= 0.75 * more; Q.bold = max(0.0, P.bold - more / 56)
            return fn(Q)
        return draw
    for n, pen in CALM.items():
        if n in G: G[n] = (G[n][0], drawn(G[n][1], pen))


def load_bold_caps():
    """Stroke caps measured by tools/fit_bold.py (bold_caps.json), on top of those set by hand. Last import step."""
    HAND_CAP.update(SYM_CAP)
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "bold_caps.json")
    if not os.path.exists(path):
        return
    data = json.load(open(path))
    for table, key in ((SYM_CAP, "sans"), (MONO_CAP, "mono")):
        for cap, names in data[key].items():
            for n in names:
                if n in G:
                    table[n] = int(cap)
                    if int(cap) <= 72:
                        (SYM_RATE if key == "sans" else MONO_RATE)[n] = 0.0
    even_signs()
    own_pens()
    calm()


SIGN_BOLD = 104                      # one stroke for signs in ExtraBold, about 70% of the letters' (Roger, 2026-12-30: "All medium-bold"; 90 in Bold)
SIGN_BLOCKS = ((0x2190, 0x2200), (0x2300, 0x239B), (0x23B4, 0x2400), (0x25A0, 0x27C0), (0x27F0, 0x2800), (0x2900, 0x2980), (0x2B00, 0x2C00))
SIGNS_UP = (0x2325, 0x2601, 0x2324)           # ⌥ ☁ ⌤: they stayed as thin as in Regular


def even_signs():
    """Arrows, keys, boxes, stars and other signs drawn with a pen: none is bolder than SIGN_BOLD, and the common thin ones come up to it.
    A sign whose gaps would close there (bold_caps.json) stays lighter."""
    for n, (u, _) in G.items():
        if u is None or WSCALE.get(n, 1) != 1 or not any(a <= u < b for a, b in SIGN_BLOCKS): continue
        for caps, rates in ((SYM_CAP, SYM_RATE), (MONO_CAP, MONO_RATE)):
            if u in SIGNS_UP and caps is SYM_CAP or caps.get(n, SYM_CAP.get(n)) is None or wscale(n, 148, caps is MONO_CAP) * 148 > SIGN_BOLD:
                caps[n] = SIGN_BOLD; rates[n] = 0.0


# Signs drawn for the pen they get in bold, so that they keep their full height and size: (share of the letters' added weight, the same in Mono)
OWN = {**{u: (0.55, 0.85) for u in (0x24, 0xA2, 0xA3, 0xA5, *range(0x20A0, 0x20C2))},       # currency: one tone, 114 (Roger, 2026-12-31, "All 108")
       0xB1: (0.63, 1.0), 0xAE: (0.33, 0.42),                                               # ± ®
       **{u: None for u in (0xA9, 0x25CB, 0x25CF, 0x25D0, 0x25A0, 0x25A1, 0x25B2, 0x25B3, 0x25B4, 0x25B6, 0x25BC, 0x25BD, 0x25BE, 0x25C0, 0x25C6, 0x25C7)}}


def own_pens():
    """The drawing of a sign in OWN gets the pen that it is outlined with, not that of the letters. None: the pen of all signs, SIGN_BOLD."""
    def drawn(n, fn):
        def draw(P):
            Q = copy.copy(P); Q.W = P.W * wscale(n, P.W, bool(getattr(P, "mono_room", None))) / WSCALE.get(n, 1.0)
            return fn(Q)
        return draw
    for u, rate in OWN.items():
        n = name_of(u)
        if n not in G: continue
        if rate and u >= 0x20A0 and u not in (0x20AC, 0x20B9, 0x20BA) and wscale(n, 148) * 148 < 72 + 76 * rate[0]: continue      # rarer signs stay lighter where their gaps need it
        if rate: SYM_CAP[n] = MONO_CAP[n] = 72; SYM_RATE[n], MONO_RATE[n] = rate
        G[n] = (u, drawn(n, G[n][1]))


HAND_CAP = {}
FIG = ["zero", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine"]


def _strokes(name, P):
    """A letter or figure as a part of another character (a small figure, a fraction, a ring around it). `part` tells the drawing so:
    the bold-only changes that pull look-alike pairs apart (Mono 0 and 5) would close the small gaps of such copies."""
    part = type(P)(**dict(P.__dict__)); part.part = True
    return G[name][1](part)[0]


# ================================================================ small figures
SMALL = 0.60          # small figures: size relative to full figures
SUP_Y = 0.40          # superior baseline (x cap height): tops line up with the capitals
SUB_Y = -0.16         # inferior baseline


def small_fig(fig, P, y):
    st = _strokes(fig, P)
    return xform(st, SMALL, SMALL, 0, P.cap * y)


def _small(fig, y):
    return lambda P: (small_fig(fig, P, y), "O", "O")


SUPS = {0x2070: 0, 0xB9: 1, 0xB2: 2, 0xB3: 3, 0x2074: 4, 0x2075: 5, 0x2076: 6, 0x2077: 7, 0x2078: 8, 0x2079: 9}
SUP_NAMES, SUB_NAMES, DNOM_NAMES = [], [], []
for uv, i in sorted(SUPS.items(), key=lambda t: t[1]):
    n = name_of(uv)
    _register(uv, _small(FIG[i], SUP_Y)); WSCALE[n] = 0.80; SUP_NAMES.append(n)
for i in range(10):
    n = name_of(0x2080 + i)
    _register(0x2080 + i, _small(FIG[i], SUB_Y)); WSCALE[n] = 0.80; SUB_NAMES.append(n)
for i in range(10):                     # denominators: small figures standing on the baseline (frac feature)
    n = FIG[i] + ".dnom"
    G[n] = (None, _small(FIG[i], 0.0)); accents.SPECIAL.add(n); WSCALE[n] = 0.80; DNOM_NAMES.append(n)


@sym(0x2044, "F", "f")
def g_fraction(P):
    """Fraction slash: it leans far enough for a figure to stand clear on each side of it (Roger, 2026-12-28)."""
    k = cm(P)
    return [S(0, k["B"]).L(P.cap * (0.44 if getattr(P, "mono_room", None) else 0.56), k["C"])]


def _beside(P, fig, sl, right, f=1.0, air=None):
    """How far to move a small figure so that it stands beside the slash, and the air it then has. Air is the average gap between the
    two over the height of the figure, in which the narrow parts count most: what the eye reads as closeness (Roger, 2026-12-30).
    Without `air`, the figure stands clear by one even gap where the two come closest. With it, it stands where it has that much
    air, but never closer than that gap."""
    (ax_, ay), (bx, by) = [(q.x(), q.y()) for q in sl.p.getPoints(2)]
    t = (bx - ax_) / (by - ay); need = (P.W * 0.80 + (30 if f < 1 else 82) + grow(P, 0.05 if f < 1 else 0.2)) / f * math.hypot(1, t * f)     # along the line of writing; nearly as open as ‰ (Roger, 2026-12-29)
    near = []
    for s in fig:
        me = skia.PathMeasure(s.p, False)
        while True:
            for i in range(201):
                q = me.getPosTan(me.getLength() * i / 200)[0]; near.append((q.y(), q.x() - (ax_ + (min(max(q.y(), ay), by) - ay) * t)))
            if not me.nextContour(): break
    d = need - min(x if right else -x for y, x in near)
    ink, rows, pen = skia.Path(), {}, skia.Paint(Style=skia.Paint.kStroke_Style, StrokeWidth=P.W * 0.80, StrokeCap=skia.Paint.kRound_Cap, StrokeJoin=skia.Paint.kRound_Join)
    for s in fig:
        one = skia.Path(); pen.getFillPath(s.p, one); ink.addPath(one)
    me = skia.PathMeasure(ink, False)
    while True:                                            # the side of the ink that faces the slash: its distance from the slash at each height
        for i in range(801):
            q = me.getPosTan(me.getLength() * i / 800)[0]; x = q.x() - (ax_ + (min(max(q.y(), ay), by) - ay) * t); x = x if right else -x
            rows[int(q.y() // 5)] = min(x, rows.get(int(q.y() // 5), x))
        if not me.nextContour(): break
    lean = f / math.hypot(1, t * f)
    room = lambda e: len(rows) / sum(1 / max(1, (x + d + e) * lean - P.W * 0.40) for x in rows.values())
    if air is not None and room(0) < air:
        lo, hi = 0, 300
        for _ in range(12):
            e = (lo + hi) / 2; lo, hi = (e, hi) if room(e) < air else (lo, e)
        d += hi
    return (d if right else -d), max(room(0), air or 0)


def vulgar(num, den):
    """A fraction with the same air on both sides of its bar. ¼ sets how much (Roger, 2026-12-30: "1/4 looks good"); a round figure on
    top, which could stand closer than its 1, goes half way there."""
    def fn(P):
        if getattr(P, "mono_room", None):                    # room for the ink that MONO_CAP leaves, not for the full bold stroke
            P = type(P)(**dict(P.__dict__, W=min(P.W, 74 if "four" in (num, den) else 88), zero="plain"))    # a slash would fill so small a 0, and bold gaps leave the 4 no hole
        a = small_fig(num, P, SUP_Y) if isinstance(num, str) else []
        if isinstance(num, list):
            for f in num:
                st = small_fig(f, P, SUP_Y)
                if a:
                    st = _shift(st, _bounds(a)[2] - _bounds(st)[0] + P.W * 1.2)
                a += st
        sl = g_fraction(P); d = []
        for f in (den if isinstance(den, list) else [den]):
            st = small_fig(f, P, 0.0)
            d += _shift(st, _bounds(d)[2] + P.W * (2.0 if getattr(P, "mono_room", None) else 1.2) - _bounds(st)[0]) if d else st
        f = 1.0                                              # Mono squeezes the fraction into its cell, gaps too: they start wider there
        for _ in range(6 if getattr(P, "mono_room", None) else 1):
            one = _beside(P, small_fig("one", P, SUP_Y), sl[0], False, f)[1]
            air = max((_beside(P, a, sl[0], False, f)[1] + one) / 2, _beside(P, d, sl[0], True, f)[1])
            if num == "four" and getattr(P, "mono_room", None): air = None      # ⅘ in one cell of Mono: air would come out of the hole of the 4
            a = _shift(a, _beside(P, a, sl[0], False, f, air)[0]); d = _shift(d, _beside(P, d, sl[0], True, f, air)[0])
            f = min(1.0, (getattr(P, "mono_room", 0) - P.W * 0.80) / (_bounds(d)[2] - _bounds(a)[0]))
        return a + sl + d, "O", "O"
    return fn


VULGAR = {0xBC: ("one", "four"), 0xBD: ("one", "two"), 0xBE: ("three", "four"),
          0x2150: ("one", "seven"), 0x2151: ("one", "nine"), 0x2152: ("one", ["one", "zero"]), 0x2153: ("one", "three"),
          0x2154: ("two", "three"), 0x2155: ("one", "five"), 0x2156: ("two", "five"), 0x2157: ("three", "five"),
          0x2158: ("four", "five"), 0x2159: ("one", "six"), 0x215A: ("five", "six"), 0x215B: ("one", "eight"),
          0x215C: ("three", "eight"), 0x215D: ("five", "eight"), 0x215E: ("seven", "eight"), 0x2189: ("zero", "three")}
for uv, (a, b) in VULGAR.items():
    _register(uv, vulgar(a, b)); WSCALE[name_of(uv)] = 0.80


# ---------------------------------------------------------------- ordinals ª º
def _ordinal(base):
    def fn(P):
        st = xform(_strokes(base, P), SMALL, SMALL, 0, P.cap * 0.42)
        x0, _, x1, _ = _bounds(st)
        return st + [S(x0, P.cap * 0.42 - P.W * 1.3).L(x1, P.cap * 0.42 - P.W * 1.3)], "O", "O"
    return fn


_register(0xAA, _ordinal("a")); WSCALE["ordfeminine"] = 0.85
_register(0xBA, _ordinal("o")); WSCALE["ordmasculine"] = 0.85


# ================================================================ punctuation and maths
@sym(0xA4, "O", "O")
def g_currency(P):
    r = P.nw * 0.26; c = P.nw * 0.45; y = ax(P)
    out = [ring(c, y, r, r, 2.0)]
    for a in (45, 135, 225, 315):
        t = math.radians(a)
        out.append(S(c + r * 1.05 * math.cos(t), y + r * 1.05 * math.sin(t)).L(c + r * 1.6 * math.cos(t), y + r * 1.6 * math.sin(t)))
    return out


def _noughts(P, n):
    """‰ and ‱ in Mono: % with narrower noughts, side by side to the right of a bar of full height, as in the other fonts (Roger, 2026-12-29).
    Until then they stood under a short bar: one cell is too narrow for the full-size noughts."""
    k = cm(P); name = "perthousand" if n == 2 else "uni2031"; s = P.W * wscale(name, P.W, mono=True); w = P.mono_room - s; ry = P.cap * (0.155 if n == 2 else 0.14)
    gap = s + max(P.xh * (0.075 if n == 2 else 0.060), s * 0.45); top = w * (0.60 if n == 2 else 0.50)      # from middle to middle of two strokes; where the bar ends
    lo, hi = k["B"] - (P.W - s) / 2, k["C"] + (P.W - s) / 2; left = top * 1.35 * ry / P.cap + gap * 1.05; r = (w - left - (n - 1) * gap) / (2 * n); r1 = max(r, w * (0.14 if n == 2 else 0.10))
    return [arc(r1, hi - ry, r1, ry, 0, 360), S(0, lo).L(top, hi)] + [arc(w - r - i * (2 * r + gap), lo + ry, r, ry, 0, 360) for i in range(n)]


@sym(0x2030, "O", "O")
def g_perthousand(P):
    if getattr(P, "mono_room", None): return _noughts(P, 2)
    st = G["percent"][1](P)[0]; r = P.nw * 0.225
    return st + [arc(_bounds(st)[2] + P.W + clear(P) + r, r * 1.3, r, r * 1.3, 0, 360)]      # a nought of its own, not one half of an ∞ (Roger, 2026-12-28)


@sym(0x2116, "S", "O")
def g_numero(P):
    n = _strokes("N", P)
    x1 = _bounds(n)[2]
    o = xform(_strokes("o", P), 0.55, 0.55, x1 + P.nw * 0.12, P.cap * 0.40)
    ox0, _, ox1, _ = _bounds(o)
    return n + o + [S(ox0, P.cap * 0.40 - P.W * 1.2).L(ox1, P.cap * 0.40 - P.W * 1.2)]


@sym(0x2032, "S", "S")
def g_minute(P):
    return [S(P.nw * 0.08, P.cap).L(-P.nw * 0.06, P.cap * 0.68)]


@sym(0x2033, "S", "S")
def g_second(P):
    d = P.W + quote_gap(P, 1.0)
    return [S(P.nw * 0.08, P.cap).L(-P.nw * 0.06, P.cap * 0.68), S(P.nw * 0.08 + d, P.cap).L(-P.nw * 0.06 + d, P.cap * 0.68)]


@sym(0x221E, "R", "R")
def g_infinity(P):
    """One crossing loop (a figure of eight on its side), not two overlapping o's."""
    y = ax(P); a = P.nw * 0.70; b = P.xh * 0.28; cx = a
    return [S(cx, y).C(cx + a * 0.45, y + b * 1.35, cx + a, y + b, cx + a, y)
            .C(cx + a, y - b, cx + a * 0.45, y - b * 1.35, cx, y)
            .C(cx - a * 0.45, y + b * 1.35, cx - a, y + b, cx - a, y)
            .C(cx - a, y - b, cx - a * 0.45, y - b * 1.35, cx, y)]


@sym(0x221A, "O", "O")
def g_radical(P):
    k = cm(P)
    return [S(0, P.cap * 0.44).L(P.nw * 0.16, P.cap * 0.50).L(P.nw * 0.42, k["B"]).L(P.nw * 0.80, k["C"]).L(P.nw * 1.20, k["C"])]


@sym(0x222B, "O", "O")
def g_integral(P):
    x = P.nw * 0.36
    return [S(P.nw * 0.70, P.cap * 0.94).C(P.nw * 0.62, P.cap * 1.02, x, P.cap * 1.02, x, P.cap * 0.84)
            .L(x, P.desc * 0.20).C(x, P.desc * 0.62, P.nw * 0.10, P.desc * 0.62, 0, P.desc * 0.48)]


@sym(0x2202, "R", "R")
def g_partialdiff(P):
    k = cm(P); rx = P.nw * 0.46; ry = P.xh * 0.40 - P.w * 0.3; cy = ry + P.w - P.ov
    x1 = rx * 2
    return [ring(rx, cy, rx, ry, P.n),
            S(x1, cy).C(x1, P.cap * 0.80, rx * 1.4, k["C"], rx * 0.30, P.cap * 0.90)]


@sym(0x25CA, "D", "D")
def g_lozenge(P):
    k = cm(P); w = P.nw * 0.80
    return [poly([(0, P.cap / 2), (w / 2, k["C"]), (w, P.cap / 2), (w / 2, k["B"])])]


for uv, src in [(0x2211, 0x3A3), (0x2206, 0x394), (0x220F, 0x3A0), (0x2126, 0x3A9), (0xB5, 0x3BC)]:
    scripts.alias(uv, name_of(src))


# ================================================================ standalone accents
def _spacing_mark(fn, below=False):
    def g(P):
        y = P.xh + _gap(P)
        return fn(P, 0, y, 1.0)
    return g


for uv, mk in [(0x2C6, 0x302), (0x2C7, 0x30C), (0x2D8, 0x306), (0x2D9, 0x307), (0x2DA, 0x30A), (0x2DC, 0x303),
               (0x2DD, 0x30B)]:
    sym(uv)(_spacing_mark(ABOVE[mk]))


@sym(0x2DB, "O", "O")
def g_ogonek(P):
    return _light(P, accents.mk_ogonek(P, 0, 0, 1.0), 0.6)


@sym(0x384, "O", "O")
def g_tonos(P):
    return mk_acute(P, 0, P.cap - _h(P, 1) * 0.9, 1.0)


@sym(0x385, "O", "O")
def g_dialytikatonos(P):
    """The stroke stands between the two dots and rises above them, touching neither."""
    r = accents._dot_r(P); a = P.nw * 0.07; y = P.xh + _gap(P); d = a + P.w + clear(P) + r + grow(P, 0.7 if getattr(P, "mono_room", None) else 0.2)
    return [Dot(-d, y + r, r), Dot(d, y + r, r)] + _light(P, [S(-a, y + r * 0.4).L(a, y + P.xh * 0.34)], 0.6)


@sym(0x2BC, "S", "S")
def g_apostrophemod(P):
    return high_comma(P)


@sym(0x2BB, "S", "S")
def g_commaturnedmod(P):
    return high_turned(P)


scripts.alias(0x37E, "semicolon")
scripts.alias(0x387, "periodcentered")


# ================================================================ Latin letters
def g_Germandbls(P):
    """Capital sharp S: a flat top that turns into a diagonal, then one round bowl below."""
    k = cm(P); w = P.capw * 0.92; rc = P.capw * 0.26; ym = P.cap * 0.56
    top = S(0, k["B"]).L(0, k["C"] - rc).arc(rc, k["C"] - rc, rc, rc, 180, 90, P.n) \
        .L(w * 0.78, k["C"]).L(w * 0.42, ym)
    bowl = S(w * 0.42, ym).L(w * 0.50, ym).arc(w * 0.50, (ym + k["B"]) / 2, w * 0.48, (ym - k["B"]) / 2, 90, -90, P.n) \
        .L(w * 0.26 + grow(P, 0.95), k["B"])                                    # bold: the foot stays clear of the stem
    return [top, bowl], "S", "R"


_register(0x1E9E, g_Germandbls)
_register(0x17F, lambda P: ([G["f"][1](P)[0][0]], "O", "O"))                         # ſ
_register(0x149, lambda P: (lambda q, n: (q + _shift(n, _bounds(q)[2] + P.sb * 0.9 + (P.W if getattr(P, "mono_room", None) else grow(P, 0.8)) - _bounds(n)[0]), "S", "S"))(
    high_comma(P), _strokes("n", P)))                           # ŉ
_register(0x237, lambda P: ([x for x in _strokes("j", P) if not isinstance(x, Dot)], "N", "S"))   # ȷ
accents.COMPOSITE.pop("uni0237", None)


def g_schwa(P):
    st = _strokes("e", P)
    x0, y0, x1, y1 = _bounds(st)
    return rotate180(st, (x0 + x1) / 2, P.xh / 2), "O", "R"


def g_Schwa(P):
    p2 = copy.copy(P); p2.xh = P.cap; p2.nw = P.capw * 1.02
    st = _strokes("e", p2)
    x0, y0, x1, y1 = _bounds(st)
    return rotate180(st, (x0 + x1) / 2, P.cap / 2), "O", "R"


_register(0x259, g_schwa)
_register(0x18F, g_Schwa)
_register(0x4D9, g_schwa)
_register(0x4D8, g_Schwa)
scripts.alias(0x1E9F, name_of(0x3B4))                                                   # ẟ
_register(0x1E9B, lambda P: (_strokes("longs", P) + mk_dot(P, P.nw * 0.62, P.asc + _gap(P) * 0.6, 1.0), "O", "O"))
_register(0x1E9C, lambda P: (_strokes("longs", P) + [S(-P.nw * 0.06, P.xh * 0.40).L(P.nw * 0.52, P.xh * 0.72)], "O", "O"))
_register(0x1E9D, lambda P: (_strokes("longs", P) + [S(-P.nw * 0.12, P.asc * 0.70).L(P.nw * 0.30, P.asc * 0.70)], "O", "O"))
_register(0x1E9A, lambda P: (lambda st: (st + _light(P, [arc(_bounds(st)[2], P.xh + _gap(P) + P.nw * 0.13,
                                                     P.nw * 0.13, P.nw * 0.13, 270, 450)], 1.0), "O", "S"))(_strokes("a", P)))


# ---------------------------------------------------------------- f ligatures
def g_fi(P):
    """f flows over into the i: the hook becomes the top of a tall i stem, so no dot collides with it."""
    k = m(P); x0 = P.nw * 0.24; rf = P.nw * 0.36
    s = S(x0, k["B"]).L(x0, k["A"] - rf + P.ov).arc(x0 + rf, k["A"] - rf + P.ov, rf, rf, 180, 0, 2.0).L(x0 + 2 * rf, k["B"])
    return [s, S(0, k["X"]).L(x0 + P.nw * 0.46 - grow(P), k["X"])], "O", "S"     # heavy: bar stops short of the i


def g_fl(P):
    k = m(P); x0 = P.nw * 0.24; rf = P.nw * 0.36; rt = P.nw * 0.30
    s = S(x0, k["B"]).L(x0, k["A"] - rf + P.ov).arc(x0 + rf, k["A"] - rf + P.ov, rf, rf, 180, 0, 2.0)
    foot_tail(s, x0 + 2 * rf, None, rt, P)
    return [s, S(0, k["X"]).L(x0 + P.nw * 0.46 - grow(P), k["X"])], "O", "O"


_register(0xFB01, g_fi)
_register(0xFB02, g_fl)


# ================================================================ Cyrillic (Kazakh, Tatar, Bashkir, Uzbek, Azerbaijani, …)
small = scripts.small


def _cyr(name):
    return lambda P: G[name][1](P)[0]


def _tail_right(get, lower):
    """Add the short descender to the right-most stem or leg (Қ Ң Ҳ Ҷ Җ)."""
    def fn(P):
        st = get(P)
        x1 = _bounds(st)[2] - P.w
        return st + [S(x1, P.w).L(x1 + P.nw * 0.04, P.desc * 0.42)]
    return fn


def _tail_mid(get):
    """Small hook under the middle of the letter (Ҙ Ҫ)."""
    def fn(P):
        st = get(P)
        x0, _, x1, _ = _bounds(st)
        cx = (x0 + x1) / 2
        return st + [S(cx, P.w * 0.2).L(cx, -P.xh * 0.10).C(cx, -P.xh * 0.22, cx - P.nw * 0.05, -P.xh * 0.28, cx - P.nw * 0.16, -P.xh * 0.30)]
    return fn


def cy(uv, ls, rs, fn):
    scripts.new(uv, ls, rs)(fn)


def _bar(get, y_of, x_from, x_to):
    def fn(P):
        st = get(P)
        x0, _, x1, _ = _bounds(st)
        return st + [S(x_from(P, x0, x1), y_of(P)).L(x_to(P, x0, x1), y_of(P))]
    return fn


GE, GE_s = _cyr(name_of(0x413)), _cyr(name_of(0x433))
cy(0x492, "O", "O", _bar(GE, lambda P: P.cap * 0.50, lambda P, a, b: -P.nw * 0.14, lambda P, a, b: P.capw * 0.36))
cy(0x493, "O", "O", _bar(GE_s, lambda P: P.xh * 0.50, lambda P, a, b: -P.nw * 0.12, lambda P, a, b: P.nw * 0.36))
cy(0x49A, "S", "D", _tail_right(_cyr("K"), False))
cy(0x49B, "S", "D", _tail_right(_cyr(name_of(0x43A)), True))
cy(0x4A2, "S", "S", _tail_right(_cyr("H"), False))
cy(0x4A3, "S", "S", _tail_right(_cyr(name_of(0x43D)), True))
cy(0x4B2, "D", "D", _tail_right(_cyr("X"), False))
cy(0x4B3, "D", "D", _tail_right(_cyr("x"), True))
cy(0x4B6, "S", "S", _tail_right(_cyr(name_of(0x427)), False))
cy(0x4B7, "S", "S", _tail_right(_cyr(name_of(0x447)), True))
cy(0x496, "D", "D", _tail_right(_cyr(name_of(0x416)), False))
cy(0x497, "D", "D", _tail_right(_cyr(name_of(0x436)), True))
cy(0x498, "O", "R", _tail_mid(_cyr(name_of(0x417))))
cy(0x499, "O", "R", _tail_mid(_cyr(name_of(0x437))))
cy(0x4AA, "R", "O", _tail_mid(_cyr("C")))
cy(0x4AB, "R", "O", _tail_mid(_cyr("c")))
# Ҡ ҡ (Bashkir): K whose stem starts with a short bar to the left
cy(0x4A0, "O", "D", lambda P: _cyr("K")(P) + [S(-P.capw * 0.22, cm(P)["C"]).L(0, cm(P)["C"])])
cy(0x4A1, "O", "D", lambda P: _cyr(name_of(0x43A))(P) + [S(-P.nw * 0.20, m(P)["X"]).L(0, m(P)["X"])])
# Ҝ ҝ (Azerbaijani): K with a short vertical stroke through the arms
cy(0x49C, "S", "D", lambda P: _cyr("K")(P) + [S(P.capw * 0.30, P.cap * 0.30).L(P.capw * 0.30, P.cap * 0.70)])
cy(0x49D, "S", "D", lambda P: _cyr(name_of(0x43A))(P) + [S(P.nw * 0.30, P.xh * 0.24).L(P.nw * 0.30, P.xh * 0.76)])
# Ұ ұ (Kazakh): straight U with a bar
cy(0x4B0, "D", "D", lambda P: (lambda st: st + [S(P.capw * 0.26, P.cap * 0.32).L(P.capw * 0.78, P.cap * 0.32)])(_cyr(name_of(0x4AE))(P)))
cy(0x4B1, "D", "D", lambda P: (lambda st: st + [S(P.nw * 0.24, P.desc * 0.30).L(P.nw * 0.76, P.desc * 0.30)])(_cyr(name_of(0x4AF))(P)))
# Ҹ ҹ (Azerbaijani): Ч with a short vertical through the bar
cy(0x4B8, "S", "S", lambda P: (lambda st: st + [S((_bounds(st)[0] + _bounds(st)[2]) / 2, P.cap * 0.30).L((_bounds(st)[0] + _bounds(st)[2]) / 2, P.cap * 0.66)])(_cyr(name_of(0x427))(P)))
cy(0x4B9, "S", "S", lambda P: (lambda st: st + [S((_bounds(st)[0] + _bounds(st)[2]) / 2, P.xh * 0.26).L((_bounds(st)[0] + _bounds(st)[2]) / 2, P.xh * 0.70)])(_cyr(name_of(0x447))(P)))


# Ө ө (barred o) and Latin Ɵ ɵ
def _barred(base, upper):
    def fn(P):
        st = _strokes(base, P)
        x0, _, x1, _ = _bounds(st)
        y = (P.cap if upper else P.xh) / 2
        return st + [S(x0 + P.w, y).L(x1 - P.w, y)], "R", "R"
    return fn


for uv, base, up in [(0x4E8, "O", True), (0x4E9, "o", False), (0x19F, "O", True), (0x275, "o", False)]:
    _register(uv, _barred(base, up))


# accented Cyrillic built on the letters above and on existing ones (Ӛ Ӫ Ӣ Ӯ Ӱ Ӧ Ӟ Ӵ Ӥ Ӭ Ӗ Ӓ …)
for uv in list(range(0x400, 0x530)):
    if name_of(uv) in G:
        continue
    d = unicodedata.normalize("NFD", chr(uv))
    if len(d) < 2:
        continue
    bn = name_of(ord(d[0])) if ord(d[0]) > 0x7F else d[0]
    if bn not in G:
        continue
    marks = [ord(c) for c in d[1:]]
    if all(mk in ABOVE for mk in marks):
        n = name_of(uv)
        G[n] = (uv, _make(uv, bn, marks, d[0]))
        accents.COMPOSITE[n] = bn

# Latin composites whose base was only drawn here (Ə́ …) and anything newly reachable
for uv in list(range(0x180, 0x250)) + list(range(0x1E00, 0x1F00)):
    if name_of(uv) in G:
        continue
    d = unicodedata.normalize("NFD", chr(uv))
    if len(d) < 2:
        continue
    bn = name_of(ord(d[0])) if ord(d[0]) > 0x7F else d[0]
    if bn not in G:
        continue
    marks = [ord(c) for c in d[1:]]
    if all(mk in ABOVE or mk in accents.BELOW for mk in marks):
        n = name_of(uv)
        G[n] = (uv, _make(uv, bn, marks, d[0]))
        accents.COMPOSITE[n] = bn


# ---------------------------------------------------------------- symbol stroke caps and heavy shapes (symbols review)
for _n in ["uni%04X" % (0x2460 + i) for i in range(20)] + ["copyright", "uni27E6", "uni27E7", "uni26A0",
                                                           "uni21C4", "uni21C5", "uni2328", "uni270E",
                                                           "uni2600", "uni263C", "infinity",
                                                           "trademark", "at", "paragraph"]:   # open-gap check (2026-12-23)
    SYM_CAP[_n] = 80                     # past Medium, these thicken a third as fast so gaps stay open
CIRCLED = {"uni%04X" % (0x2460 + _i): _i + 1 for _i in range(20)}
MONO_WSCALE = {n: 0.62 for n, k in CIRCLED.items() if k >= 10}   # Mono ⑩–⑳: narrow digits need a clearly thinner stroke
for _n in CIRCLED:
    WSCALE[_n] = 0.80                          # circled numbers: digits are drawn small, so a lighter stroke
    SYM_CAP[_n] = 66; SYM_RATE[_n] = 0.0       # and all twenty stay at Regular's thickness at every weight


def circled_stroke(k, mono, W):
    """Stroke factor the circled number k is drawn with (matches wscale)."""
    n = "uni%04X" % (0x2460 + k - 1)
    return wscale(n, W, mono)
SYM_CAP.update(percent=80, perthousand=80, uni2031=80)      # bold: their small noughts stay open
MONO_CAP.update(percent=72, perthousand=60); MONO_WSCALE.update(perthousand=0.62, uni2031=0.42, uni2152=0.70); MONO_CAP["uni2152"] = 72      # Mono: narrower still
MONO_CAP.update({name_of(uv): 72 for uv in (0xBC, 0xBD, 0xBE, *range(0x2150, 0x215F), 0x2189)})      # Mono: three figures' worth of ink in one cell; lighter in bold, or the holes of 6 8 9 0 fill
MONO_RATE.update({name_of(uv): 0.65 for uv in (0xBC, 0xBD, 0xBE, *range(0x2150, 0x215F), 0x2189)})      # 78 in ExtraBold (Roger, 2026-12-31); they had 58 to 78
WSCALE["registered"] = 0.70                  # ® is small and raised (Roger, 2026-12-31)
SYM_CAP[name_of(0x2601)] = 72; SYM_RATE[name_of(0x2601)] = 0.25      # ☁: a stub grows where two puffs meet
SYM_CAP.update({name_of(uv): 104 for uv in (0x1E5, 0x24C, 0x48C)})      # ǥ Ɍ Ҍ: the gaps beside the bar at 16px
for _n in ["uni2600", "uni26A0"]:
    SYM_RATE[_n] = 0.0                       # ☀, ⚠: no thicker than Regular, or they fill in (worst in Mono)
WSCALE["uni2501"] = 1.8                  # ━ heavy horizontal: one heavy stroke
WSCALE["uni275A"] = 1.9                  # ❚ heavy vertical bar
WSCALE["uni2716"] = 1.6                  # ✖ heavy X
