"""Combining accents (U+0300-036F and the Cyrillic ones), standalone modifier marks, ancient (polytonic) Greek,
and the anchors that place a combining accent on any letter (GPOS mark and mkmk).

A combining accent is drawn centred on x = 0, at the height it has over a small letter, with no width of its own.
The letter supplies an anchor (middle of the letter, top or bottom of its ink), so any accent fits any letter and
accents stack. See anchors() and mark_fea(), used by build_var.py and build_mono.py.

Imported in glyphs.py after more_letters.py; registers into glyphs.G.
"""
import math
import unicodedata
import accents
import extras
import more_letters as ml
from accents import name_of, _bounds, _shift, _h, _gap, _dot_r, _light, _make, ABOVE, BELOW
from glyphs import comma_strokes, G, S, Dot, ring, rotate180, mirror_x, grow, clear
from more_letters import NEW, SHARE, B, _mid
from scripts import arc
from symbols import xform, sym

MARKS = {}           # combining glyph -> "top", "bottom" or "over" (through the letter)
NOTES = {}           # musical note -> distance from its left edge to the middle of its head (more_music.py)
DOUBLE = set()       # marks that span two letters: they sit between them, not on one


def mark(uv, cls, fn, double=False):
    n = name_of(uv)
    G[n] = (uv, lambda P, fn=fn: (fn(P), "N", "N"))
    MARKS[n] = cls
    NEW.add(n)
    if double:
        DOUBLE.add(n)


def _top(P):
    return P.xh + _gap(P)


def _bot(P, h=1.0):
    """Baseline of a mark of height h (in accent heights) hanging under a letter."""
    return -P.xh * 0.10 - P.w - _h(P, 1) * h - grow(P)


# ---------------------------------------------------------------- small shapes, all (P, cx, y): y is the lower edge
def comma_(P, cx, y, kind=0, s=1.0):
    """Breathing marks and commas over a letter. kind 0: comma (psili), 1: reversed (dasia), 2: turned."""
    h = _h(P, s) * 1.15; a = P.nw * 0.085 * s
    st = [S(cx - a * 0.6, y + h).C(cx + a * 1.7, y + h * 0.98, cx + a * 1.5, y + h * 0.30, cx - a, y)]
    if kind == 1:
        st = mirror_x(st, cx)
    if kind == 2:
        st = rotate180(st, cx, y + h / 2)
    return _light(P, st, 0.85)


def tack(P, cx, y, turn):
    a = P.nw * 0.20; h = _h(P, 1) * 0.95
    if turn in "UD":
        yb, yt = (y, y + h) if turn == "U" else (y + h, y)
        return [S(cx - a, yb).L(cx + a, yb), S(cx, yb).L(cx, yt)]
    xb, xt = (cx + a * 0.7, cx - a * 0.7) if turn == "L" else (cx - a * 0.7, cx + a * 0.7)
    return [S(xb, y).L(xb, y + h), S(xb, y + h / 2).L(xt, y + h / 2)]


def half_ring(P, cx, y, right, s=1.0):
    r = max(P.nw * 0.13 * s, P.w * 1.3)
    x = cx - r / 2 if right else cx + r / 2
    return [arc(x, y + r, r, r, 90, -90) if right else arc(x, y + r, r, r, 90, 270)]


def arrowhead(P, cx, y, d, s=1.0):
    a = P.nw * 0.15 * s
    return {"L": [S(cx + a * 0.7, y + 2 * a).L(cx - a * 0.7, y + a).L(cx + a * 0.7, y)], "R": [S(cx - a * 0.7, y + 2 * a).L(cx + a * 0.7, y + a).L(cx - a * 0.7, y)],
            "U": [S(cx - a, y).L(cx, y + a * 1.4).L(cx + a, y)], "D": [S(cx - a, y + a * 1.4).L(cx, y).L(cx + a, y + a * 1.4)]}[d]


def vline(P, cx, y, k=1.0):
    return [S(cx, y).L(cx, y + _h(P, 1) * k)]


def hline(P, cx, y, w=0.26):
    return [S(cx - P.nw * w, y).L(cx + P.nw * w, y)]


def two(P, fn):
    """The same small stroke twice, side by side."""
    d = (P.W + clear(P)) / 2 * 1.1
    return fn(-d) + fn(d)


def bridge(P, cx, y, up):
    a = P.nw * 0.22; h = _h(P, 1) * 0.7
    return [S(cx - a, y).L(cx - a, y + h).L(cx + a, y + h).L(cx + a, y)] if up else [S(cx - a, y + h).L(cx - a, y).L(cx + a, y).L(cx + a, y + h)]


def tiny_x(P, cx, y):
    a = P.nw * 0.13
    return [S(cx - a, y).L(cx + a, y + 2 * a), S(cx - a, y + 2 * a).L(cx + a, y)]


def tiny_plus(P, cx, y):
    a = P.nw * 0.16
    return [S(cx - a, y + a).L(cx + a, y + a), S(cx, y).L(cx, y + 2 * a)]


def angle(P, cx, y, up):
    a = P.nw * 0.14; h = _h(P, 1)
    return [S(cx - a, y + h).L(cx + a, y + h).L(cx + a, y)] if up else [S(cx - a, y + h).L(cx - a, y).L(cx + a, y)]


def peris(P, cx, y, s=1.0):
    """Perispomeni: a shallow arch (an inverted breve), so it is never read as a tilde."""
    a = P.nw * 0.26 * s; h = _h(P, s) * 0.85
    return [arc(cx, y, a, h, 180, 0)]


def wide_arc(P, y, up):
    """Tie between two letters, centred on x = 0."""
    a = P.nw * 0.78; h = _h(P, 1)
    return _light(P, [arc(0, y, a, h, 180, 0) if up else arc(0, y + h, a, h, 180, 360)], 1.0)      # lighter in bold: a full stroke can't turn at the ends


def small_arrow(P, cx, y, both=False, up=False, w=0.30):
    a = P.nw * w; h = P.nw * 0.13
    if up:
        t = y + _h(P, 1) * 1.3
        return [S(cx, y).L(cx, t), S(cx - h, t - h).L(cx, t).L(cx + h, t - h)]
    yy = y + h
    out = [S(cx - a, yy).L(cx + a, yy), S(cx + a - h, yy + h).L(cx + a, yy).L(cx + a - h, yy - h)]
    return out + ([S(cx - a + h, yy + h).L(cx - a, yy).L(cx - a + h, yy - h)] if both else [])


# ---------------------------------------------------------------- the marks
for _uv, _fn in ABOVE.items():
    mark(_uv, "top", lambda P, f=_fn, u=_uv: _light(P, f(P, 0, _top(P), 1.0), 1.0) if u == 0x309 else f(P, 0, _top(P), 1.0))
for _uv, _fn in BELOW.items():
    if _fn is not None and _uv not in (0x327, 0x328):
        mark(_uv, "bottom", lambda P, f=_fn: _shift(f(P, 0, 0, 1.0), 0, -grow(P)))
mark(0x327, "bottom", lambda P: accents.mk_cedilla(P, 0, 0, 1.0))
mark(0x328, "bottom", lambda P: _light(P, accents.mk_ogonek(P, P.nw * 0.14, 0, 1.0), 0.6))
mark(0x31B, "top", lambda P: accents.mk_horn(P, P.nw * 0.62, P.xh))
_T = lambda f: (lambda P: f(P, _top(P)))
_U = lambda f, h=1.0: (lambda P: f(P, _bot(P, h)))
for _uv, _fn in {
    0x305: _T(lambda P, y: hline(P, 0, y + P.w * 0.4, 0.62)),
    0x30D: _T(lambda P, y: vline(P, 0, y)), 0x30E: _T(lambda P, y: two(P, lambda d: vline(P, d, y))),
    0x310: _T(lambda P, y: accents.mk_breve(P, 0, y, 1.0) + [Dot(0, y + _h(P, 1) + P.W * 0.9 + _dot_r(P), _dot_r(P))]),
    0x312: _T(lambda P, y: comma_(P, 0, y, 2)), 0x313: _T(lambda P, y: comma_(P, 0, y)), 0x314: _T(lambda P, y: comma_(P, 0, y, 1)),
    0x315: _T(lambda P, y: comma_(P, P.nw * 0.60, y)), 0x31A: _T(lambda P, y: angle(P, P.nw * 0.55, y, True)),
    0x33D: _T(lambda P, y: tiny_x(P, 0, y)),
    0x33E: _T(lambda P, y: [S(0, y).C(-P.nw * 0.13, y + _h(P, 1) * 0.45, P.nw * 0.13, y + _h(P, 1) * 0.75, 0, y + _h(P, 1) * 1.2)]),
    0x33F: _T(lambda P, y: hline(P, 0, y + P.w * 0.4, 0.62) + hline(P, 0, y + P.w * 0.4 + P.W + clear(P), 0.62)),
    0x342: _T(lambda P, y: peris(P, 0, y)),
    0x346: _T(lambda P, y: bridge(P, 0, y, True)),
    0x34A: _T(lambda P, y: accents.mk_tilde(P, 0, y + P.xh * 0.02, 1.0) + [S(-P.nw * 0.10, y).L(P.nw * 0.10, y + _h(P, 1) * 1.1)]),
    0x34B: _T(lambda P, y: (lambda t: t + [Dot(0, _bounds(t)[1] - P.w * 0.2, _dot_r(P)), Dot(0, _bounds(t)[3] + P.W + clear(P) * 0.6, _dot_r(P))])(accents.mk_tilde(P, 0, y + P.W + clear(P) * 0.6, 1.0))),
    0x34C: _T(lambda P, y: accents.mk_tilde(P, 0, y, 0.9) + accents.mk_tilde(P, 0, y + P.W + clear(P) + P.xh * 0.04, 0.9)),
    0x350: _T(lambda P, y: arrowhead(P, 0, y, "R")), 0x351: _T(lambda P, y: half_ring(P, 0, y, False)),
    0x352: _T(lambda P, y: accents.mk_invbreve(P, 0, y, 1.25) + [Dot(0, y, _dot_r(P) * 0.9)]),
    0x357: _T(lambda P, y: half_ring(P, 0, y, True)), 0x358: _T(lambda P, y: [Dot(P.nw * 0.55, y + _dot_r(P), _dot_r(P))]),
    0x35B: _T(lambda P, y: [S(P.nw * 0.10, y + _h(P, 1) * 1.3).L(-P.nw * 0.12, y + _h(P, 1) * 0.75).L(P.nw * 0.12, y + _h(P, 1) * 0.55).L(-P.nw * 0.10, y)]),
    0x483: _T(lambda P, y: ml._titlo(P, 0, y, P.nw * 0.42)),
    0x484: _T(lambda P, y: accents.mk_invbreve(P, 0, y, 1.1)),
    0x485: _T(lambda P, y: comma_(P, 0, y, 1)), 0x486: _T(lambda P, y: comma_(P, 0, y)),
    0x487: _T(lambda P, y: [arc(0, y, P.nw * 0.50, _h(P, 1), 180, 0)]),
}.items():
    mark(_uv, "top", _fn)
for _uv, _fn in {
    0x316: _U(lambda P, y: accents.mk_grave(P, 0, y, 1.0)), 0x317: _U(lambda P, y: accents.mk_acute(P, 0, y, 1.0)),
    0x318: _U(lambda P, y: tack(P, 0, y, "L")), 0x319: _U(lambda P, y: tack(P, 0, y, "R")),
    0x31C: _U(lambda P, y: half_ring(P, 0, y, False), 1.1), 0x31D: _U(lambda P, y: tack(P, 0, y, "U")), 0x31E: _U(lambda P, y: tack(P, 0, y, "D")),
    0x31F: _U(lambda P, y: tiny_plus(P, 0, y), 1.2), 0x320: lambda P: hline(P, 0, -P.xh * 0.16 - P.w, 0.20),
    0x321: lambda P: [S(P.nw * 0.10, P.w).L(P.nw * 0.10, P.desc * 0.3).C(P.nw * 0.10, P.desc * 0.55, 0, P.desc * 0.58, -P.nw * 0.12, P.desc * 0.56)],
    0x322: lambda P: [S(0, P.w).L(0, P.desc * 0.4).C(0, P.desc * 0.66, P.nw * 0.08, P.desc * 0.70, P.nw * 0.24, P.desc * 0.68)],
    0x329: _U(lambda P, y: vline(P, 0, y)), 0x32A: _U(lambda P, y: bridge(P, 0, y, True), 0.8),
    0x32B: _U(lambda P, y: [arc(-P.nw * 0.14, y + _h(P, 1) * 0.8, P.nw * 0.14, _h(P, 1) * 0.8, 180, 360), arc(P.nw * 0.14, y + _h(P, 1) * 0.8, P.nw * 0.14, _h(P, 1) * 0.8, 180, 360)]),
    0x32C: _U(lambda P, y: accents.mk_caron(P, 0, y, 0.9)), 0x32F: _U(lambda P, y: accents.mk_invbreve(P, 0, y, 0.9)),
    0x332: lambda P: hline(P, 0, P.desc * 0.55, 0.62), 0x333: lambda P: hline(P, 0, P.desc * 0.45, 0.62) + hline(P, 0, P.desc * 0.45 - P.W - clear(P), 0.62),
    0x339: _U(lambda P, y: half_ring(P, 0, y, True), 1.1), 0x33A: _U(lambda P, y: bridge(P, 0, y, False), 0.8),
    0x33B: _U(lambda P, y: [S(-P.nw * 0.15, y).L(P.nw * 0.15, y).L(P.nw * 0.15, y + P.nw * 0.26).L(-P.nw * 0.15, y + P.nw * 0.26).L(-P.nw * 0.15, y)], 1.0),
    0x33C: _U(lambda P, y: [arc(-P.nw * 0.14, y, P.nw * 0.14, _h(P, 1) * 0.8, 180, 0), arc(P.nw * 0.14, y, P.nw * 0.14, _h(P, 1) * 0.8, 180, 0)]),
    0x345: lambda P: ml.accents_iota_sub(P, 0),
    0x347: lambda P: hline(P, 0, -P.xh * 0.12 - P.w, 0.24) + hline(P, 0, -P.xh * 0.12 - P.w - P.W - clear(P) * 0.9, 0.24),
    0x348: _U(lambda P, y: two(P, lambda d: vline(P, d, y))), 0x349: _U(lambda P, y: angle(P, 0, y, False)),
    0x34D: _U(lambda P, y: small_arrow(P, 0, y, both=True)), 0x34E: _U(lambda P, y: small_arrow(P, 0, y, up=True), 1.3),
    0x353: _U(lambda P, y: tiny_x(P, 0, y), 1.0), 0x354: _U(lambda P, y: arrowhead(P, 0, y, "L"), 1.1), 0x355: _U(lambda P, y: arrowhead(P, 0, y, "R"), 1.1),
    0x356: _U(lambda P, y: arrowhead(P, -P.nw * 0.16, y, "R") + arrowhead(P, P.nw * 0.18, y, "U"), 1.1),
    0x359: _U(lambda P, y: (lambda r: [S(0, y + r).L(r * math.cos(math.radians(a)), y + r + r * math.sin(math.radians(a))) for a in (90, 162, 234, 306, 18)])(P.nw * 0.16), 1.2),
    0x35A: _U(lambda P, y: (lambda r: [ring(-r, y + r, r, r), ring(r, y + r, r, r)])(max(P.nw * 0.10, P.w * 1.5)), 1.0),
}.items():
    mark(_uv, "bottom", _fn)
_ov = lambda f: (lambda P: f(P, P.xh * 0.48))
for _uv, _fn in {
    0x334: _ov(lambda P, y: _shift(accents.mk_tilde(P, 0, 0, 1.4), 0, y - _h(P, 1.4) * 0.5)),
    0x335: _ov(lambda P, y: hline(P, 0, y, 0.30)), 0x336: _ov(lambda P, y: hline(P, 0, y, 0.72)),
    0x337: _ov(lambda P, y: [S(-P.nw * 0.24, y - P.xh * 0.26).L(P.nw * 0.24, y + P.xh * 0.26)]),
    0x338: _ov(lambda P, y: [S(-P.nw * 0.34, y - P.xh * 0.62).L(P.nw * 0.34, y + P.xh * 0.62)]),
}.items():
    mark(_uv, "over", _fn)


def _round_of(P, n, fn):
    r = P.nw * 1.02; cy = P.xh * 0.48; out = []
    for i in range(n):
        a = 2 * math.pi * (i + 0.5) / n
        out += fn(r * math.cos(a), cy + r * math.sin(a), a)
    return out


mark(0x488, "over", lambda P: _round_of(P, 8, lambda x, y, a: [arc(x, y, P.nw * 0.10, P.nw * 0.10, math.degrees(a) + 80, math.degrees(a) + 280)]))
mark(0x489, "over", lambda P: _round_of(P, 8, lambda x, y, a: [S(x * 0.93, P.xh * 0.48 + (y - P.xh * 0.48) * 0.93).L(x * 1.12, P.xh * 0.48 + (y - P.xh * 0.48) * 1.12)]))
for _uv, _cls, _fn in [
    (0x35C, "bottom", lambda P: wide_arc(P, _bot(P, 1.0), False)), (0x35D, "top", lambda P: wide_arc(P, _top(P) + P.xh * 0.10, False)),
    (0x35E, "top", lambda P: hline(P, 0, _top(P) + P.xh * 0.10, 0.80)), (0x35F, "bottom", lambda P: hline(P, 0, -P.xh * 0.20 - P.w, 0.80)),
    (0x360, "top", lambda P: xform(accents.mk_tilde(P, 0, 0, 1.0), 2.8, 1.1, 0, _top(P) + P.xh * 0.08)), (0x361, "top", lambda P: wide_arc(P, _top(P) + P.xh * 0.10, True)),
        (0x362, "bottom", lambda P: small_arrow(P, 0, _bot(P, 0.9), w=0.80))]:
    mark(_uv, _cls, _fn, double=True)
for _i, _c in enumerate("aeioucdhmrtvx"):                 # letters written over letters (medieval German and Nordic)
    def _over_letter(P, c=_c):
        st = xform(B(c, P), 0.46, 0.46, 0, 0)
        b = _bounds(st)
        return _shift(st, -(b[0] + b[2]) / 2, _top(P) - b[1])
    mark(0x363 + _i, "top", _over_letter)
    extras.WSCALE[name_of(0x363 + _i)] = 0.62
for _uv in (0x32B, 0x33B, 0x33C, 0x34A, 0x34B, 0x34C, 0x34D, 0x34E, 0x356, 0x359, 0x35A, 0x35B, 0x362):
    extras.WSCALE[name_of(_uv)] = 0.72                      # busy little marks: a lighter stroke keeps them open
SHARE.update({0x340: name_of(0x300), 0x341: name_of(0x301), 0x343: name_of(0x313)})
mark(0x344, "top", lambda P: accents.mk_dieresis(P, 0, _top(P), 1.0) + accents.mk_acute(P, 0, _top(P) + _h(P, 1) + _gap(P) * 0.8 + grow(P), 1.0))


# ================================================================ standalone modifier marks
def alone(uv, fn):
    sym(uv)(fn)
    accents.SPECIAL.discard(name_of(uv)); NEW.add(name_of(uv))


_mark_shape = lambda uv: (lambda P: B(uv, P))
_cap_y = lambda P, h=1.0: P.cap - P.w - _h(P, 1) * h
for _uv, _fn in {
    0x2B9: lambda P: [S(P.nw * 0.10, P.cap - P.w).L(-P.nw * 0.02, P.cap * 0.72)],
    0x2BA: lambda P: two(P, lambda d: [S(d + P.nw * 0.06, P.cap - P.w).L(d - P.nw * 0.06, P.cap * 0.72)]),
    0x2BD: lambda P: mirror_x(comma_strokes(P, P.cap - P.w * 2.3), 0), 0x2EE: lambda P: B("quotedblright", P),
    0x2BE: lambda P: half_ring(P, 0, P.cap - P.w - P.nw * 0.30, True, 1.15), 0x2BF: lambda P: half_ring(P, 0, P.cap - P.w - P.nw * 0.30, False, 1.15),
    0x2C2: lambda P: arrowhead(P, 0, P.cap * 0.62, "L", 1.2), 0x2C3: lambda P: arrowhead(P, 0, P.cap * 0.62, "R", 1.2),
    0x2C4: lambda P: arrowhead(P, 0, P.cap * 0.66, "U", 1.2), 0x2C5: lambda P: arrowhead(P, 0, P.cap * 0.66, "D", 1.2),
    0x2C8: lambda P: [S(0, P.cap * 1.04 - P.w).L(0, P.cap * 0.74)], 0x2CC: lambda P: [S(0, P.cap * 0.06).L(0, -P.cap * 0.18)],
    0x2C9: lambda P: hline(P, 0, _top(P) + _h(P, 1) * 0.45), 0x2CA: _mark_shape(0x301), 0x2CB: _mark_shape(0x300),
    0x2CD: lambda P: hline(P, 0, P.desc * 0.45), 0x2CE: _mark_shape(0x316), 0x2CF: _mark_shape(0x317),
    0x2D2: lambda P: half_ring(P, 0, P.xh * 0.42, True, 1.15), 0x2D3: lambda P: half_ring(P, 0, P.xh * 0.42, False, 1.15),
    0x2D4: lambda P: tack(P, 0, P.xh * 0.40, "U"), 0x2D5: lambda P: tack(P, 0, P.xh * 0.40, "D"),
    0x2D6: lambda P: tiny_plus(P, 0, P.xh * 0.36), 0x2D7: lambda P: hline(P, 0, P.xh * 0.48, 0.17),
    0x2DE: lambda P: [ml._rhotic(P, 0, P.xh * 0.52)], 0x2DF: lambda P: tiny_x(P, 0, P.cap * 0.70),
    0x2EC: _mark_shape(0x32C), 0x2ED: lambda P: hline(P, 0, P.cap * 0.72, 0.20) + hline(P, 0, P.cap * 0.72 + P.W + clear(P), 0.20),
    0x2EF: lambda P: arrowhead(P, 0, P.desc * 0.8, "D", 1.2), 0x2F0: lambda P: arrowhead(P, 0, P.desc * 0.8, "U", 1.2),
    0x2F1: lambda P: arrowhead(P, 0, P.desc * 0.8, "L", 1.2), 0x2F2: lambda P: arrowhead(P, 0, P.desc * 0.8, "R", 1.2),
    0x2F3: _mark_shape(0x325), 0x2F4: lambda P: accents.mk_grave(P, 0, P.xh * 0.40, 1.0), 0x2F5: lambda P: accents.mk_doublegrave(P, 0, P.xh * 0.40, 1.0),
    0x2F6: lambda P: accents.mk_hungarumlaut(P, 0, P.xh * 0.40, 1.0), 0x2F7: _mark_shape(0x330),
    0x2F8: lambda P: [Dot(0, P.cap - _dot_r(P), _dot_r(P)), Dot(0, P.cap - 3 * _dot_r(P) - max(clear(P), P.xh * 0.14), _dot_r(P))],
    0x2F9: lambda P: [S(P.nw * 0.26, P.cap - P.w).L(0, P.cap - P.w).L(0, P.cap * 0.66)], 0x2FA: lambda P: [S(0, P.cap - P.w).L(P.nw * 0.26, P.cap - P.w).L(P.nw * 0.26, P.cap * 0.66)],
    0x2FB: lambda P: [S(P.nw * 0.26, P.w).L(0, P.w).L(0, P.cap * 0.34)], 0x2FC: lambda P: [S(0, P.w).L(P.nw * 0.26, P.w).L(P.nw * 0.26, P.cap * 0.34)],
    0x2FD: lambda P: bridge(P, 0, P.desc * 0.85, True), 0x2FE: lambda P: angle(P, 0, P.desc * 0.95, False),
    0x2FF: lambda P: mirror_x(small_arrow(P, 0, P.desc * 0.8), 0),
}.items():
    alone(_uv, _fn)


def _tri_colon(P, y, up):
    a = max(P.nw * 0.13, P.w * 1.6); h = a * 1.15
    pts = [(-a, y + h), (a, y + h), (0, y)] if up else [(-a, y), (a, y), (0, y + h)]
    from symbols import poly
    return [poly(pts)] + [poly([(x * f, (yy - (y + h * (0.6 if up else 0.4))) * f + y + h * (0.6 if up else 0.4)) for x, yy in pts]) for f in (0.5,)]


for _uv, _fn in {0x2D0: lambda P: _tri_colon(P, P.w, False) + _tri_colon(P, P.xh - P.w - max(P.nw * 0.13, P.w * 1.6) * 1.15, True),
                 0x2D1: lambda P: _tri_colon(P, P.xh - P.w - max(P.nw * 0.13, P.w * 1.6) * 1.15, True)}.items():
    alone(_uv, _fn)


def _tone(level):
    """Chao tone letters ˥˦˧˨˩: a tall stem with a bar at one of five heights."""
    def fn(P):
        t, b = P.cap - P.w, P.w
        y = b + (t - b) * level / 4
        return [S(P.nw * 0.40, b).L(P.nw * 0.40, t), S(0, y).L(P.nw * 0.40, y)]
    return fn


for _i in range(5):
    alone(0x2E5 + _i, _tone(4 - _i))
alone(0x2EA, lambda P: [S(0, P.cap * 0.62).L(0, P.w).L(P.nw * 0.42, P.w)])
alone(0x2EB, lambda P: [S(0, P.cap * 0.62).L(0, P.w).L(P.nw * 0.42, P.w), S(0, P.cap * 0.32).L(P.nw * 0.34, P.cap * 0.32)])

# ================================================================ ancient (polytonic) Greek
GMARKS = {0x300, 0x301, 0x304, 0x306, 0x308, 0x313, 0x314, 0x342, 0x345}


BREATH_AIR = 0.4


def greek_marks(P, marks, y, s=1.0):
    """Greek accent group centred on x = 0, its lower edge at y: breathing and accent sit side by side,
    a perispomeni arches over the breathing or the dots."""
    up = [k for k in marks if k != 0x345]
    br = next((k for k in up if k in (0x313, 0x314)), None)
    ac = next((k for k in up if k in (0x300, 0x301)), None)
    out = []
    breath = lambda cx: comma_(P, cx, y, int(br == 0x314), s * 0.95)
    if br and ac:
        d = max(P.nw * 0.19 * s, (min(P.W, 84) + clear(P)) * 0.72) * (1.3 if getattr(P, "mono_room", None) else 1) + (0 if getattr(P, "mono_room", None) else grow(P, BREATH_AIR))      # bold: far enough apart that the letter keeps its full stroke
        return breath(-d) + ABOVE[ac](P, d, y, s * 0.95)
    if br and 0x342 in up:
        return breath(0) + peris(P, 0, y + _h(P, s) * 1.15 + P.W + clear(P) * 0.7, s)
    if br:
        return breath(0)
    for k in up:
        if k == 0x342:
            out += peris(P, 0, y, s)
        else:
            out += ABOVE[k](P, 0, y, s)
        y += _h(P, s) + _gap(P) * 0.8 + grow(P)
    return out


def _greek_low(base, marks):
    def fn(P):
        st, ls, rs = G[base][1](P)
        cx = 0 if base == name_of(0x3B9) else _mid(st)
        s = (1 - 0.22 * getattr(P, "bold", 0.0)) * (0.9 if base == name_of(0x3B9) else 1.0)
        up = _shift(greek_marks(P, marks, _top(P), s), cx) if any(k != 0x345 for k in marks) else []
        return st + up + (_shift(ml.accents_iota_sub(P, 0), cx, -grow(P)) if 0x345 in marks else []), ls, rs
    return fn


def _greek_cap(base, marks):
    """Capitals carry their breathing and accent in front of the letter, level with its top; iota goes below."""
    def fn(P):
        st, ls, rs = G[base][1](P)
        b = _bounds(st)
        s = (0.80 if getattr(P, "mono_room", None) else 0.92) * (1 - 0.15 * getattr(P, "bold", 0.0))
        g_ = greek_marks(P, marks, 0, s)
        out = list(st)
        if g_:
            gb = _bounds(g_)
            tall = 0x342 in marks
            lean = P.capw * 0.20 if base in ("A", name_of(0x391)) else (P.capw * -0.04 if base == name_of(0x39F) else -grow(P, 0.4) if base == name_of(0x3A5) and not getattr(P, "mono_room", None) else 0)   # tuck into the A's slope
            top = P.cap - P.w + (P.xh * 0.10 if tall else 0)
            out = _shift(g_, b[0] + lean - gb[2] - P.W - clear(P) * (2.4 if getattr(P, "mono_room", None) else 0.8), top - gb[3]) + out
        if 0x345 in marks:
            out += _shift(ml.accents_iota_sub(P, 0), _mid(st), -grow(P))
        return out, "O", rs
    return fn


for _uv in range(0x1F00, 0x2000):
    if unicodedata.category(chr(_uv)) == "Cn":
        continue
    _d = [ord(c) for c in unicodedata.normalize("NFD", chr(_uv))]
    _single = unicodedata.normalize("NFC", chr(_uv))
    if _single != chr(_uv) and len(_single) == 1:           # oxia letters: the same character as the tonos letters
        SHARE[_uv] = name_of(ord(_single)) if ord(_single) > 0x7F else {0x60: "grave", 0xB4: "acute"}[ord(_single)]
        continue
    if not 0x370 <= _d[0] <= 0x3FF or not set(_d[1:]) <= GMARKS or len(_d) < 2:
        continue
    _n, _b = name_of(_uv), name_of(_d[0])
    _above = [k for k in _d[1:] if k != 0x345]
    if chr(_d[0]).isupper() and _above and not set(_above) <= {0x304, 0x306, 0x300, 0x301}:
        G[_n] = (_uv, _greek_cap(_b, _d[1:]))
        accents.SPECIAL.add(_n)
    else:
        if chr(_d[0]).isupper():
            _f = _make(_uv, _b, _above, chr(_d[0])) if _above else G[_b][1]
            G[_n] = (_uv, (lambda P, f=_f: (lambda r: (r[0] + _shift(ml.accents_iota_sub(P, 0), _mid(r[0]), -grow(P)), r[1], r[2]))(f(P))) if 0x345 in _d else _f)
        else:
            G[_n] = (_uv, _greek_low(_b, _d[1:]))
        accents.COMPOSITE[_n] = _b
        if not _above:
            accents.BELOW_ONLY.add(_n)
    NEW.add(_n)
_solo = lambda marks: (lambda P: greek_marks(P, marks, _top(P)))
for _uv, _mk in {0x1FBD: [0x313], 0x1FBF: [0x313], 0x1FFE: [0x314], 0x1FC0: [0x342], 0x1FC1: [0x308, 0x342], 0x1FCD: [0x313, 0x300], 0x1FCE: [0x313, 0x301],
                 0x1FCF: [0x313, 0x342], 0x1FDD: [0x314, 0x300], 0x1FDE: [0x314, 0x301], 0x1FDF: [0x314, 0x342], 0x1FED: [0x308, 0x300]}.items():
    alone(_uv, _solo(_mk))
SHARE.update({0x374: name_of(0x2B9)})

# accented forms whose base letter only exists now: Ǯ ǯ, Ѷ ѷ, ϓ ϔ
for _uv in (0x1EE, 0x1EF, 0x476, 0x477, 0x3D3, 0x3D4):
    _d = unicodedata.normalize("NFD", chr(_uv)); _n, _b = name_of(_uv), name_of(ord(_d[0]))
    G[_n] = (_uv, _make(_uv, _b, [ord(c) for c in _d[1:]], _d[0]))
    accents.COMPOSITE[_n] = _b; NEW.add(_n)


# ================================================================ anchors: any accent on any letter
SOFT_DOTTED = {"i": "dotlessi", "j": name_of(0x237), name_of(0x456): "dotlessi", name_of(0x458): name_of(0x237)}


def bases():
    """Letters that take combining accents: every encoded letter, plus the dotted circle and no-break space stand-ins."""
    out = []
    for n, (u, _) in G.items():
        if n in MARKS:
            continue
        if u is None and n.endswith((".ss01", ".ss02", ".easy", ".bg")) or u is not None and unicodedata.category(chr(u)) in ("Lu", "Ll", "Lo") or u == 0x25CC or n in NOTES:
            out.append(n)
    return out


def _level(v, *levels):
    """Nearest of the font's own heights, so round and flat letters carry their accents level."""
    k = min(levels, key=lambda q: abs(q - v))
    return k if abs(k - v) < 45 else v


def anchor_heights(P, box):
    """Heights of a letter's top and bottom anchors from its centre-line box (x0, y0, x1, y1)."""
    top = _level(box[3] + P.w, P.xh, P.cap, P.asc)
    bottom = _level(box[1] - P.w, 0, P.desc)
    return round(top), round(bottom)


def default_dx(name, n_advance):
    """Where a combining accent sits when an app ignores anchors: back over the middle of the letter before it.
    An accent for two letters stays centred on the join."""
    return 0 if name in DOUBLE else -n_advance / 2


def mark_fea(base_anchor, mark_box, P, mark_dx, slant=lambda x, y: x):
    """GPOS feature code. base_anchor: letter -> (x, top, bottom, dx), x as drawn upright and dx the shift the build
    gave the finished shape; mark_box: accent -> (x0, y0, x1, y1) of its ink. Accents are drawn over x = 0 and shifted
    by mark_dx, so their own anchors are at the x-height (above) and at 0 (below)."""
    if not base_anchor:
        return ""
    mid = round(P.xh * 0.48)
    pt = lambda x, y, dx: f"<anchor {round(slant(x, y) + dx)} {round(y)}>"
    marks = [(n, c) for n, c in sorted(MARKS.items()) if n not in DOUBLE]
    at = {"top": (0, P.xh), "bottom": (0, 0), "over": (0, mid)}
    L = [f"markClass {n} {pt(*at[c], mark_dx)} @M_{c};" for n, c in marks]
    L.append("feature mark {\n  lookup MARK_BASE {")
    for n, (x, top, bottom, dx) in base_anchor.items():
        over_y = min(top, P.cap) / 2 if bottom >= 0 else mid
        L.append(f"    pos base {n} {pt(x, top, dx)} mark @M_top {pt(x, bottom, dx)} mark @M_bottom {pt(x, over_y, dx)} mark @M_over;")
    L.append("  } MARK_BASE;\n} mark;\nfeature mkmk {")
    for c in ("top", "bottom"):
        L.append(f"  lookup MKMK_{c} {{")
        names = [n for n, k in marks if k == c]
        L.append(f"    lookupflag MarkAttachmentType [{' '.join(names)}];")
        for n in names:
            x0, y0, x1, y1 = mark_box[n]
            y = max(y1, P.xh + 1) if c == "top" else min(y0, -1)
            L.append(f"    pos mark {n} {pt(0, y, mark_dx)} mark @M_{c};")
        L.append(f"  }} MKMK_{c};")
    L.append("} mkmk;")
    return "\n".join(L) + "\n"


def mark_classes(font):
    """The marks over two letters have no anchor, so the feature code does not call them marks: this does."""
    font["GDEF"].table.GlyphClassDef.classDefs.update({n: 3 for n in DOUBLE if n in font.getReverseGlyphMap()})


def ccmp_fea(have):
    """i and j lose their dot under an accent above."""
    tops = [n for n, c in sorted(MARKS.items()) if c == "top" and n in have and n not in DOUBLE]
    pairs = [(a, b) for a, b in SOFT_DOTTED.items() if a in have and b in have]
    if not tops or not pairs:
        return ""
    lows = [n for n, c in sorted(MARKS.items()) if c != "top" and n in have]
    a, b = " ".join(p[0] for p in pairs), " ".join(p[1] for p in pairs)
    return (f"feature ccmp {{\n  lookup SOFTDOT {{\n    sub [{a}]' [{' '.join(tops)}] by [{b}];\n"
            f"    sub [{a}]' [{' '.join(lows)}] [{' '.join(tops)}] by [{b}];\n  }} SOFTDOT;\n}} ccmp;\n")


def note_fea(have):
    """A note written as head + stem + flag is drawn as the one note it stands for."""
    from more_music import LIGATURES
    rules = [(name_of(u), [name_of(p) for p in parts]) for u, parts in sorted(LIGATURES.items(), key=lambda q: -len(q[1]))]
    if any(n not in have for r, parts in rules for n in (r, *parts)):
        return ""
    return "feature ccmp {\n  lookup NOTES {\n" + "".join(f"    sub {' '.join(p)} by {r};\n" for r, p in rules) + "  } NOTES;\n} ccmp;\n"
