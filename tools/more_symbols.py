"""The rest of General Punctuation, the currency signs, the Arrows block and the Mathematical Operators block
(Unicode coverage, batch 1). Same round-ended strokes and the same maths axis as symbols.py.

Negated signs are their plain sign plus a slash; arrows are drawn once pointing right and turned.
Imported in glyphs.py after more_marks.py; registers into glyphs.G.
"""
import copy
import math
import skia
import extras
import symbols
from accents import name_of, _bounds, _shift
from glyphs import G, S, Dot, m, cm, ring, mirror_x, rotate180, pr, clear, comma_strokes, high_comma
from more_letters import NEW, SHARE, B, over, rev, turn, x1, _mid, slash
from symbols import ax, poly, arc, circle, xform, _tilde_line, filled_poly

CAP = 96             # bold stroke of the small signs and arrows: 128 would close their gaps
CAP_CUT = 84         # with a slash through them


# arrows with several heads, tails or strokes: the larger head of 2026-12-30 closed their gaps in bold, so they keep a smaller one
SMALL_HEADS = {*range(0x21F9, 0x2200), *range(0x2902, 0x2906), *range(0x290C, 0x2911), 0x2914, *range(0x2917, 0x2921), 0x297A, 0x2B44, *range(0x2B30, 0x2B3D), 0x2B5F,
               0x2B6C, 0x2B70, 0x2B72, 0x2B92, 0x2B93, 0x27F4, 0x27FF, 0x21F4}


def add(uv, fn, ls="O", rs="O", busy=False, w=None, cap=None):
    """busy: many parts close together, so its bold stroke stops growing early. cap: another stopping point."""
    n = name_of(uv)
    if n in G:
        raise KeyError(f"{uv:04X} is already in the font")
    if uv in SMALL_HEADS:
        whole = fn; fn = lambda P: (lambda Q: (setattr(Q, "head", 0.40), whole(Q))[1])(copy.copy(P))
    symbols.sym(uv, ls, rs)(fn)
    NEW.add(n)
    if busy or cap:
        extras.SYM_CAP[n] = 80 if busy else cap
    if w:
        extras.WSCALE[n] = w


def rot(st, deg, cx=0, cy=0):
    mt = skia.Matrix(); mt.setRotate(deg, cx, cy)
    out = []
    a = math.radians(deg)
    for s in st:
        if isinstance(s, Dot):
            x, y = s.x - cx, s.y - cy
            out.append(Dot(cx + x * math.cos(a) - y * math.sin(a), cy + x * math.sin(a) + y * math.cos(a), s.r))
        else:
            s.p.transform(mt); out.append(s)
    return out


def flipy(st, cy):
    a, _, b, _ = _bounds(st)
    return mirror_x(rotate180(st, (a + b) / 2, cy), (a + b) / 2)


def gap(P):
    """Centre-to-centre distance of two parallel strokes that stay apart at every weight."""
    return P.W + clear(P)


def gapb(P):
    """The same inside a busy sign, whose own stroke stays thin in bold."""
    return min(P.W, 80) + clear(P)


# ================================================================ punctuation
_hb = lambda P, w, y: [S(0, y).L(w, y)]
add(0x2015, lambda P: _hb(P, P.nw * 2.75, P.xh * 0.48))
add(0x2016, lambda P: B("bar", P) + _shift(B("bar", P), max(gap(P), P.nw * 0.36)), "S", "S")
add(0x2017, lambda P: _hb(P, P.nw * 0.95, P.desc * 0.40) + _hb(P, P.nw * 0.95, P.desc * 0.40 - gap(P)), "S", "S")
_rev9 = lambda P: mirror_x(high_comma(P), 0)
add(0x201B, _rev9, "S", "S")
add(0x201F, lambda P: _rev9(P) + _shift(_rev9(P), P.W * 2.6), "S", "S")
_tri = lambda P, s, right=True: (lambda y: [(0, y + s * 0.58), (s, y), (0, y - s * 0.58)] if right else [(s, y + s * 0.58), (0, y), (s, y - s * 0.58)])(ax(P))
add(0x2023, lambda P: filled_poly(P, _tri(P, P.nw * 0.36)))
_dots = lambda n: (lambda P: (lambda r, d: [Dot(i * d, r, r) for i in range(n)])(pr(P), max(P.nw * 0.42, 2 * pr(P) + clear(P))))
add(0x2024, _dots(1), "S", "S"); add(0x2025, _dots(2), "S", "S")
SHARE.update({0x2027: "periodcentered"})


def _permyriad(P):
    if getattr(P, "mono_room", None): return extras._noughts(P, 3)
    st = B("perthousand", P); r = P.nw * 0.20
    return st + [arc(x1(st) + P.W + clear(P) + r, r * 1.3, r, r * 1.3, 0, 360)]


add(0x2031, _permyriad)
_prime = lambda P, i=0, s=1: [S(i * P.W * 2.0 + s * P.nw * 0.08, P.cap).L(i * P.W * 2.0 - s * P.nw * 0.06, P.cap * 0.68)]
add(0x2034, lambda P: sum((_prime(P, i) for i in range(3)), []), "S", "S")
for _k in (1, 2, 3):
    add(0x2034 + _k, lambda P, k=_k: sum((_prime(P, i, -1) for i in range(k)), []), "S", "S")
add(0x2057, lambda P: sum((_prime(P, i) for i in range(4)), []), "S", "S")
add(0x2038, lambda P: (lambda r: [S(0, P.desc * 0.75).L(r, P.xh * 0.02).L(2 * r, P.desc * 0.75)])(P.nw * 0.24))


def _refmark(P):
    y = P.cap / 2; r = P.nw * 0.50; d = pr(P)
    return [S(0, y - r).L(2 * r, y + r), S(0, y + r).L(2 * r, y - r)] + [Dot(r + a * r * 1.06, y + b * r * 1.06, min(d * 0.85, 52)) for a, b in ((0, 1), (0, -1), (1, 0), (-1, 0))]


add(0x203B, _refmark, busy=True)
_pairp = lambda a, b: (lambda P: (lambda s: s + _shift(B(b, P), x1(s) - _bounds(B(b, P))[0] + max(gap(P), P.nw * 0.34)))(B(a, P)))
add(0x203C, _pairp("exclam", "exclam"), "S", "S")
add(0x2047, _pairp("question", "question")); add(0x2048, _pairp("question", "exclam"), "O", "S"); add(0x2049, _pairp("exclam", "question"), "S", "O")
add(0x203D, lambda P: (lambda q: q + [S(P.nw * 0.405, P.cap * 1.0 - P.w).L(P.nw * 0.405, P.cap * 0.50)])(B("question", P)))
add(0x203E, lambda P: _hb(P, P.nw * 0.95, P.cap + P.cap * 0.10), "S", "S")
add(0x203F, lambda P: [arc(P.nw * 0.75, P.desc * 0.35, P.nw * 0.75, P.xh * 0.18, 180, 360)])
add(0x2054, lambda P: [arc(P.nw * 0.75, P.desc * 0.85, P.nw * 0.75, P.xh * 0.18, 180, 0)])
add(0x2040, lambda P: [arc(P.nw * 0.75, P.cap * 0.90, P.nw * 0.75, P.xh * 0.18, 180, 0)])
add(0x2041, lambda P: [S(0, P.desc * 0.6).L(P.nw * 0.30, P.xh * 0.2).L(P.nw * 0.62, P.cap), S(P.nw * 0.30, P.xh * 0.2).L(P.nw * 0.62, P.desc * 0.6)])
_ast = lambda P, x, y, r: [S(x, y).L(x + r * math.cos(math.radians(a)), y + r * math.sin(math.radians(a))) for a in (90, 162, 234, 306, 18)]
add(0x2042, lambda P: (lambda r: _ast(P, r * 1.6, P.cap * 0.76, r) + _ast(P, 0, P.cap * 0.24, r) + _ast(P, r * 3.2, P.cap * 0.24, r))(P.nw * 0.24), busy=True)
add(0x204E, lambda P: _ast(P, 0, P.xh * 0.12, P.nw * 0.26))
add(0x2051, lambda P: _ast(P, 0, P.cap * 0.76, P.nw * 0.26) + _ast(P, 0, P.cap * 0.18, P.nw * 0.26))
add(0x2043, lambda P: (lambda y, h: filled_poly(P, [(0, y - h), (P.nw * 0.44, y - h), (P.nw * 0.44, y + h), (0, y + h)]))(ax(P), P.w * 0.6))
_quill = lambda P: B("bracketleft", P) + [S(-P.nw * 0.16, P.cap * 0.39).L(P.nw * 0.22, P.cap * 0.39)]
add(0x2045, _quill, "O", "R"); add(0x2046, lambda P: mirror_x(_quill(P), P.nw * 0.15), "R", "O")
add(0x204A, lambda P: [S(0, m(P)["X"]).L(P.nw * 0.74, m(P)["X"]).L(P.nw * 0.40, P.desc * 0.55)])
add(0x204B, lambda P: rev(B("paragraph", P)), "S", "S")


def _half_bullet(P, right):
    r = P.nw * 0.26; y = ax(P); f = P.w * 0.9
    st = [arc(0, y, r, r, 90, -90).L(0, y + r)] + [arc(0, y, r * q, r * q, 90, -90).L(0, y + r * q) for q in (0.72, 0.44, 0.18)]
    return st if right else mirror_x(st, r / 2)


add(0x204C, lambda P: _half_bullet(P, False)); add(0x204D, lambda P: _half_bullet(P, True))
add(0x204F, lambda P: mirror_x(B("semicolon", P), 0), "S", "S")
add(0x2050, lambda P: [arc(P.nw * 0.45, P.cap * 0.72, P.nw * 0.45, P.cap * 0.16, 180, 0), arc(P.nw * 0.45, P.cap * 0.20, P.nw * 0.45, P.cap * 0.16, 180, 360)])
add(0x2052, lambda P: [S(P.nw * 0.10, P.desc * 0.10).L(P.nw * 0.74, P.cap * 0.90), Dot(P.nw * 0.12, P.cap * 0.72, pr(P)), Dot(P.nw * 0.72, P.cap * 0.08, pr(P))])
add(0x2053, lambda P: [_tilde_line(P, ax(P), P.nw * 1.35)])


def _flower(P):
    y = P.cap / 2; r = P.nw * 0.19 + P.w * 0.3; q = r * 1.30
    return [circle(q + r + q * math.cos(math.radians(a)) * 1.25, y + q * math.sin(math.radians(a)) * 1.25, r) for a in (45, 135, 225, 315)] + [Dot(q + r, y, P.w * 0.9)]


add(0x2055, _flower, busy=True)


def _pattern(pts, tall=False):
    """Dots on a small grid (ancient punctuation)."""
    def fn(P):
        r = pr(P); dx = max(P.nw * 0.26, r + clear(P) / 2); y0, y1_ = r, P.cap - r
        return [Dot(x * dx, y0 + (y1_ - y0) * y, r) for x, y in pts]
    return fn


add(0x2056, _pattern([(0, .5), (1.5, 1), (1.5, 0)])); add(0x2058, _pattern([(0, .5), (3, .5), (1.5, .95), (1.5, .05)]))
add(0x2059, _pattern([(0, .9), (0, .1), (1.5, .5), (3, .9), (3, .1)])); add(0x205A, _pattern([(0, 1), (0, 0)]), "S", "S")
add(0x205B, _pattern([(0, .5), (3.4, .5), (1.7, 1), (1.7, 0)])); add(0x205D, _pattern([(0, 1), (0, .5), (0, 0)]), "S", "S")
add(0x205C, lambda P: (lambda y, r: [S(0, y).L(2 * r, y), S(r, y - r).L(r, y + r)] + [Dot(r + a * r * 0.66, y + b * r * 0.66, min(pr(P), r * 0.24)) for a in (1, -1) for b in (1, -1)])(P.cap / 2, P.nw * 0.52), busy=True)
add(0x205E, lambda P: (lambda r: [Dot(0, P.desc * 0.4 + r + i * (P.cap * 1.0 - P.desc * 0.4 - 2 * r) / 3, r) for i in range(4)])(min(pr(P), 58)), "S", "S")

# ================================================================ currency
_hbar = lambda st, P, y, a=0.0, b=0.0: st + [S(_bounds(st)[0] - P.nw * a, y).L(_bounds(st)[2] + P.nw * b, y)]
_vbar = lambda st, P, x, t=0.10: st + [S(x, P.cap * (1 + t)).L(x, -P.cap * t)]


def _euro_ecu(P):
    c = B("C", P); w = x1(c)
    e = P.capw * 0.62
    return c[:1] + _shift([S(e, P.cap * 0.74).L(0, P.cap * 0.74).L(0, P.w).L(e, P.w), S(0, P.cap * 0.40).L(e * 0.85, P.cap * 0.40)], w * 0.62)


add(0x20A0, _euro_ecu, "R", "O", busy=True)
add(0x20A1, lambda P: B("C", P) + [S(P.capw * (0.42 + d), -P.cap * 0.08).L(P.capw * (0.62 + d), P.cap * 1.08) for d in (0, 0.26)], "R", "O", busy=True)
add(0x20A2, lambda P: B("C", P) + (lambda x: [S(x, P.xh * 0.72).L(x, P.w), S(x, P.xh * 0.44).C(x + P.nw * 0.05, P.xh * 0.68, x + P.nw * 0.22, P.xh * 0.76, x + P.nw * 0.44, P.xh * 0.70)])(P.capw * 0.62), "R", "O", busy=True)
add(0x20A3, lambda P: B("F", P) + [S(-P.capw * 0.20, P.cap * 0.22).L(P.capw * 0.40, P.cap * 0.22)], "O", "O")
add(0x20A4, lambda P: B("sterling", P) + [S(0, P.cap * 0.46 - max(P.cap * 0.14, gapb(P))).L(P.capw * 0.594, P.cap * 0.46 - max(P.cap * 0.14, gapb(P)))], "S", "O", busy=True)
add(0x20A5, lambda P: slash(B("m", P), P, P.xh, 0.14), "S", "S")
_two_bars = lambda P, y=0.5: (P.cap * y + max(P.cap * 0.08, gapb(P) / 2), P.cap * y - max(P.cap * 0.08, gapb(P) / 2))
add(0x20A6, lambda P: (lambda st, ys: _hbar(_hbar(st, P, ys[0], .22, .22), P, ys[1], 0, 0))(B("N", P), _two_bars(P)), "O", "O", busy=True)
add(0x20A7, lambda P: B("P", P) + _shift([S(0, P.cap * 0.80).L(0, P.cap * 0.18).C(0, P.w, P.nw * 0.10, P.w, P.nw * 0.30, P.w), S(-P.nw * 0.20, P.xh).L(P.nw * 0.32, P.xh)], P.capw * 1.36), "S", "O")
add(0x20A8, lambda P: B("R", P) + _shift(xform(B("s", P), 0.86, 1, 0, 0), P.capw * 1.06 + P.W * 0.9), "S", "O")
add(0x20A9, lambda P: (lambda st: _hbar(st, P, P.cap * 0.50, .10, .10))(B("W", P)), "O", "O")
add(0x20AA, lambda P: (lambda w: [S(0, P.w).L(0, m(P)["X"] * 1.1).L(w * 0.42, m(P)["X"] * 1.1).C(w * 0.66, m(P)["X"] * 1.1, w * 0.68, P.xh * 0.86, w * 0.68, P.xh * 0.66).L(w * 0.68, P.xh * 0.42),
                                  S(w, m(P)["X"] * 1.1).L(w, P.w).L(w * 0.58, P.w).C(w * 0.34, P.w, w * 0.32, P.xh * 0.24, w * 0.32, P.xh * 0.44).L(w * 0.32, P.xh * 0.68)])(P.nw * 1.45), "S", "S")
add(0x20AB, lambda P: B(0x111, P) + [S(P.nw * 0.10, P.desc * 0.45).L(P.nw * 1.06, P.desc * 0.45)], "R", "O")
add(0x20AD, lambda P: B("K", P) + [S(-P.capw * 0.18, P.cap / 2).L(P.capw * 0.96, P.cap / 2)], "O", "D")
add(0x20AE, lambda P: B("T", P) + [S(P.capw * 0.22, P.cap * y).L(P.capw * 0.76, P.cap * (y + 0.12)) for y in (0.44, 0.44 - max(0.16, gap(P) / P.cap * 1.05))], "O", "O")
add(0x20AF, lambda P: B("D", P)[:0] + (lambda w: [S(w * 0.22, cm(P)["C"]).L(w * 0.22, P.w).C(w * 0.7, P.w, w, P.cap * 0.20, w, P.cap * 0.52).C(w, P.cap * 0.84, w * 0.72, cm(P)["C"], w * 0.42, cm(P)["C"]).L(0, cm(P)["C"]),
                                                     S(w * 1.36, P.xh * 0.66).C(w * 1.36, P.xh * 0.90, w * 1.12, P.xh * 0.92, w * 1.10, P.xh * 0.64).L(w * 1.10, P.desc * 0.7)][:1] + _shift(xform(B(0x3C1, P), 0.72, 0.86, 0, 0), w + P.W + P.nw * 0.16))(P.capw * 1.02), "O", "R")
add(0x20B0, lambda P: (lambda w: [S(P.w, P.w).C(w * 0.3, P.cap * 0.2, w * 0.95, P.cap * 0.62, w * 0.72, P.cap * 0.92).C(w * 0.50, P.cap * 1.05, w * 0.40, P.cap * 0.8, w * 0.44, P.cap * 0.55)
                                  .C(w * 0.46, P.cap * 0.2, w * 0.5, P.w, w * 0.72, P.w).C(w * 0.98, P.w, w * 1.05, P.cap * 0.30, w * 0.84, P.cap * 0.32).C(w * 0.70, P.cap * 0.33, w * 0.64, P.cap * 0.22, w * 0.62, P.cap * 0.12)])(P.capw * 1.0))
add(0x20B1, lambda P: (lambda st, y: _hbar(st, P, y, .24, .24) + [S(-P.nw * 0.24, y - gapb(P)).L(P.capw * 0.865 + P.nw * 0.24, y - gapb(P))])(B("P", P), P.cap * 0.69 + gapb(P) / 2), "O", "O", busy=True)
add(0x20B2, lambda P: _vbar(B("G", P), P, P.capw * 0.66), "R", "S")
add(0x20B3, lambda P: B("A", P) + [S(-P.nw * 0.06, y).L(P.capw * 1.18 + P.nw * 0.06, y) for y in (P.cap * 0.30 + max(gapb(P), P.cap * 0.17),)] + [S(-P.nw * 0.06, P.cap * 0.30).L(P.capw * 1.18 + P.nw * 0.06, P.cap * 0.30)], "O", "O", busy=True)


def _hryvnia(P):
    w = P.capw * 0.88; ys = _two_bars(P); k = cm(P)
    return [S(w * 0.06, P.cap * 0.82).C(w * 0.16, k["C"] + P.ov, w * 0.36, k["C"] + P.ov, w * 0.50, k["C"] + P.ov).C(w * 0.98, k["C"] + P.ov, w * 1.02, P.cap * 0.68, w * 0.72, P.cap * 0.55)
            .L(w * 0.24, P.cap * 0.40).C(w * -0.04, P.cap * 0.28, w * 0.02, P.w - P.ov, w * 0.48, P.w - P.ov).C(w * 0.66, P.w - P.ov, w * 0.84, P.w, w * 0.94, P.cap * 0.18),
            S(-w * 0.06, ys[0]).L(w * 1.06, ys[0]), S(-w * 0.06, ys[1]).L(w * 1.06, ys[1])]


add(0x20B4, _hryvnia, busy=True)
add(0x20B5, lambda P: _vbar(B("C", P), P, P.capw * 0.64), "R", "O")
add(0x20B6, lambda P: (lambda x: [S(0, cm(P)["C"]).L(0, P.cap * 0.10).L(P.nw * 0.36, P.cap * 0.10), S(-P.nw * 0.22, P.cap * 0.62).L(x + P.nw * 0.34, P.cap * 0.62), S(x, P.cap * 0.84).L(x, P.cap * 0.18).C(x, P.w, x + P.nw * 0.1, P.w, x + P.nw * 0.30, P.w)])(P.nw * 0.72), "O", "O")
add(0x20B7, lambda P: B("S", P) + (lambda x: [S(x, P.cap * 0.62).L(x, P.desc * 0.4), S(x, P.cap * 0.46).C(x + P.nw * 0.05, P.cap * 0.62, x + P.nw * 0.46, P.cap * 0.66, x + P.nw * 0.46, P.cap * 0.40).L(x + P.nw * 0.46, P.w)])(P.capw * 0.90), "O", "S", busy=True)
add(0x20B8, lambda P: (lambda w, d: [S(0, cm(P)["C"]).L(w, cm(P)["C"]), S(0, cm(P)["C"] - d).L(w, cm(P)["C"] - d), S(w / 2, cm(P)["C"] - d).L(w / 2, P.w)])(P.capw * 0.98, max(P.cap * 0.18, gap(P))), "O", "O")
add(0x20B9, lambda P: (lambda w, d: [S(0, cm(P)["C"]).L(w, cm(P)["C"]), S(0, cm(P)["C"] - d).L(w, cm(P)["C"] - d),
                                     S(w * 0.20, cm(P)["C"]).C(w * 0.98, cm(P)["C"], w * 0.92, P.cap * 0.44, w * 0.08, P.cap * 0.44).L(w * 0.76, P.w)])(P.capw * 0.92, max(P.cap * 0.19, gapb(P))), "O", "O", busy=True)
add(0x20BA, lambda P: (lambda w: [S(w * 0.26, cm(P)["C"]).L(w * 0.26, P.w).C(w * 0.70, P.w, w, P.cap * 0.16, w, P.cap * 0.44)]
                       + [S(0, P.cap * y).L(w * 0.72, P.cap * (y + 0.18)) for y in (0.50, 0.50 - max(0.17, gap(P) / P.cap * 1.08))])(P.capw * 0.94), "O", "R")
add(0x20BB, lambda P: (lambda w: [S(0, P.w).L(0, cm(P)["C"]).L(w * 0.5, P.cap * 0.40).L(w, cm(P)["C"]).L(w, P.w), S(w, P.xh * 0.66).C(w * 1.06, P.xh * 0.95, w * 1.24, P.xh * 0.98, w * 1.42, P.xh * 0.94)])(P.capw * 1.0), "S", "O")
add(0x20BC, lambda P: (lambda r, h: [S(0, P.w).L(0, h - r * 0.9).arc(r, h - r * 0.9, r, r * 0.9 - P.w + P.ov, 180, 0, P.n).L(2 * r, P.w), S(r, P.cap).L(r, P.w)])(P.capw * 0.56, P.cap * 0.88), "S", "S")
add(0x20BD, lambda P: B("P", P) + [S(-P.capw * 0.20, P.cap * 0.44).L(0, P.cap * 0.44), S(-P.capw * 0.20, P.cap * 0.44 - max(P.cap * 0.18, gap(P))).L(P.capw * 0.56, P.cap * 0.44 - max(P.cap * 0.18, gap(P)))], "O", "R")
add(0x20BE, lambda P: (lambda w: [S(0, P.w).L(w, P.w), S(0, P.cap * 0.44).C(0, P.cap * 0.72, w * 0.18, P.cap * 0.84, w / 2, P.cap * 0.84).C(w * 0.86, P.cap * 0.84, w, P.cap * 0.72, w, P.cap * 0.44),
                                  S(0, P.cap * 0.44).C(0, P.cap * 0.18, w * 0.16, P.w, w * 0.44, P.w)] + [S(w / 2 + s * max(gapb(P) / 2, w * 0.13), P.cap).L(w / 2 + s * max(gapb(P) / 2, w * 0.13), P.cap * 0.50) for s in (-1, 1)])(P.capw * 1.02), "O", "O", busy=True)
add(0x20BF, lambda P: B("B", P) + [S(x, y).L(x, y + d * P.cap * 0.10) for x in (P.capw * 0.20, P.capw * 0.20 + max(gap(P), P.capw * 0.28)) for y, d in ((P.cap - P.w, 1), (P.w, -1))], "S", "R")
add(0x20C0, lambda P: (lambda k: xform(B("c", over(P, xh=P.cap * 0.80)), 1, 1, 0, P.cap * 0.20) + [S(0, P.w).L(P.nw * 0.86, P.w)])(0), "R", "O")

# ================================================================ arrows: all drawn pointing right around (0, 0), then turned
LEN = 1.35            # it was 1.25 (Roger, 2026-12-30: arrows a little longer, with a larger head)


def shaft(P, a=-1.0, b=1.0, y=0.0):
    h = P.nw * LEN / 2
    return S(h * a, y).L(h * b, y)


def head(P, x=1.0, k=None, y=0.0, side=0):
    """Open arrowhead with its tip at x (in half lengths). side: 1 or -1 keeps only one barb."""
    h = P.nw * LEN / 2 * x; q = P.nw * (k or symbols.head_size(P))
    return [S(h - q * 0.77, y + s * q * 0.64).L(h, y) for s in ((1, -1) if not side else (side,))]


def tick(P, x, k=0.36, y=0.0):
    h = P.nw * LEN / 2 * x
    return S(h, y - P.nw * k).L(h, y + P.nw * k)


def place(P, st, ang=0):
    """Turn a right-pointing drawing and centre it on the arrow axis."""
    st = rot(st, ang) if ang else st
    return _shift(st, -_bounds(st)[0], ax(P) + P.xh * 0.04)


R, U, L, D = 0, 90, 180, -90


def arrows(codes, fn, **kw):
    """codes: {angle: code point}."""
    kw.setdefault("cap", CAP)
    for ang, uv in codes.items():
        add(uv, lambda P, a=ang: place(P, fn(P), a), **kw)


_simple = lambda P: [shaft(P)] + head(P)
_lr = lambda P: [shaft(P)] + head(P) + rot(head(P), 180)
neg = lambda fn: (lambda P: fn(P) + [S(-P.nw * 0.16, -P.nw * 0.32).L(P.nw * 0.16, P.nw * 0.32)])
arrows({R: 0x219B}, neg(_simple)); arrows({L: 0x219A}, neg(_simple)); arrows({R: 0x21AE}, neg(_lr))


def _wave(P, a, b, n=2):
    h = P.nw * LEN / 2; x0, x1_ = h * a, h * b; w = (x1_ - x0) / n; q = P.nw * 0.17
    s = S(x0, 0)
    for i in range(n):
        x = x0 + i * w
        s.C(x + w * 0.25, q, x + w * 0.30, q, x + w * 0.5, 0).C(x + w * 0.70, -q, x + w * 0.75, -q, x + w, 0)
    return s


arrows({R: 0x219D, L: 0x219C}, lambda P: [_wave(P, -1, 0.70, 1), S(P.nw * LEN / 2 * 0.70, 0).L(P.nw * LEN / 2, 0)] + head(P))
arrows({R: 0x21AD}, lambda P: [_wave(P, -0.62, 0.62), shaft(P, 0.62), shaft(P, -1, -0.62)] + head(P, k=0.28) + rot(head(P, k=0.28), 180))
arrows({R: 0x21A0, L: 0x219E, U: 0x219F, D: 0x21A1}, lambda P: [shaft(P)] + head(P) + head(P, 1 - max(0.42, gap(P) * 1.35 / (P.nw * LEN / 2))))
arrows({R: 0x21A3, L: 0x21A2}, lambda P: [shaft(P, -0.62)] + head(P) + [S(-P.nw * LEN / 2, s * P.nw * 0.22).L(-P.nw * LEN / 2 * 0.62, 0) for s in (1, -1)])
arrows({R: 0x21A6, L: 0x21A4, U: 0x21A5, D: 0x21A7}, lambda P: [shaft(P), tick(P, -1)] + head(P))
add(0x21A8, lambda P: (lambda h: _shift(rot([shaft(P)] + head(P) + rot(head(P), 180), 90) + [S(-P.nw * 0.28, -h - gap(P)).L(P.nw * 0.28, -h - gap(P))], P.nw * 0.28, ax(P) + P.xh * 0.10))(P.nw * LEN / 2), cap=CAP)


def _hooked(P):
    r = P.nw * 0.15 + P.w * 0.35
    h = -P.nw * LEN / 2 + r * 0.5
    return [S(P.nw * LEN / 2, 0).L(h, 0).arc(h, r, r, r, 270, 90)] + head(P)


arrows({R: 0x21AA}, _hooked)
add(0x21A9, lambda P: rev(place(P, _hooked(P))), cap=CAP)


def _looped_arrow(P):
    r = P.nw * 0.17 + P.w * 0.35; h = P.nw * LEN / 2
    return [S(h, 0).L(-h * 0.45, 0).C(-h * 1.15, 0, -h * 1.15, 2.1 * r, -h * 0.55, 2.1 * r).C(-h * 0.10, 2.1 * r, -h * 0.18, r * 0.8, -h * 0.18, -r * 0.7)] + head(P)


arrows({R: 0x21AC}, _looped_arrow)
add(0x21AB, lambda P: rev(place(P, _looped_arrow(P))), cap=CAP)
add(0x21AF, lambda P: (lambda t, b, w: [S(w * 0.60, t).L(w * 0.10, (t + b) / 2 + P.cap * 0.02).L(w * 0.70, (t + b) / 2 + P.cap * 0.06).L(w * 0.36, b), S(w * 0.22, b + P.cap * 0.22).L(w * 0.36, b).L(w * 0.66, b + P.cap * 0.14)])(P.cap - P.w, P.w, P.nw * 0.95), cap=CAP)


def _corner(P, up, right, along_first):
    """Bent arrows: ↰ ↱ (up, then sideways), ↲ ↳ (down, then sideways), ↴ (across, then down)."""
    a = P.nw * 0.42; q = P.nw * 0.30; h = P.nw * 0.58
    if along_first:                                                 # ↴
        st = [S(-a, h * 0.8).L(a, h * 0.8).L(a, -h)] + [S(a + s * q * 0.64, -h + q * 0.77).L(a, -h) for s in (1, -1)]
    else:
        y = h if up else -h
        st = [S(-a, -y).L(-a, y * 0.62).L(a, y * 0.62)] + [S(a - q * 0.77, y * 0.62 + s * q * 0.64).L(a, y * 0.62) for s in (1, -1)]
    if not right:
        st = mirror_x(st, 0)
    return place(P, st)


add(0x21B0, lambda P: _corner(P, True, False, False)); add(0x21B1, lambda P: _corner(P, True, True, False), cap=CAP)
add(0x21B2, lambda P: _corner(P, False, False, False)); add(0x21B3, lambda P: _corner(P, False, True, False), cap=CAP)
add(0x21B4, lambda P: _corner(P, False, True, True), cap=CAP)
add(0x21B5, lambda P: (lambda a, h, q: place(P, [S(a, h).L(a, -h * 0.30).L(-a, -h * 0.30)] + [S(-a + q * 0.77, -h * 0.30 + s * q * 0.64).L(-a, -h * 0.30) for s in (1, -1)]))(P.nw * 0.58, P.nw * 0.48, P.nw * 0.32), cap=CAP)


def _arc_arrow(P, t0, t1, r, head_at, turn_):
    """Arc of radius r from t0 to t1 degrees with an arrowhead at t1. turn_: +1 anticlockwise, -1 clockwise."""
    a = math.radians(t1); x, y = r * math.cos(a), r * math.sin(a)
    d = a + turn_ * (math.pi / 2 - 0.32)                              # the head follows the curve
    q = P.nw * 0.30
    return [arc(0, 0, r, r, t0, t1)] + [S(x - q * math.cos(d + s * 0.69), y - q * math.sin(d + s * 0.69)).L(x, y) for s in (1, -1)]


add(0x21B6, lambda P: place(P, _shift(_arc_arrow(P, 0, 180, P.nw * 0.55, 180, 1), 0, -P.nw * 0.22)), cap=CAP)
add(0x21B7, lambda P: place(P, _shift(_arc_arrow(P, 180, 0, P.nw * 0.55, 0, -1), 0, -P.nw * 0.22)), cap=CAP)
add(0x21BA, lambda P: place(P, _arc_arrow(P, 60, 380, P.nw * 0.55, 0, 1)), cap=CAP)
add(0x21BB, lambda P: place(P, _arc_arrow(P, 120, -200, P.nw * 0.55, 0, -1)), cap=CAP)
add(0x21B8, lambda P: (lambda a, q: place(P, [S(a, -a * 0.9).L(-a, a * 0.8), S(-a + q * 0.98, a * 0.8 - q * 0.08).L(-a, a * 0.8).L(-a + q * 0.02, a * 0.8 - q), S(-a, a * 0.8 + gap(P)).L(a, a * 0.8 + gap(P))]))(P.nw * 0.46, P.nw * 0.32), cap=CAP)
SEP = lambda P: max(P.xh * 0.20, (P.nw * 0.24 * 0.64 + P.W * 1.5 + clear(P)) / 2)     # as in ⇄
_pair_of = lambda fa, fb: (lambda P: _shift(fa(P), 0, SEP(P)) + _shift(fb(P), 0, -SEP(P)))
_s = lambda P: [shaft(P)] + head(P, k=0.24)
_sl = lambda P: rot(_s(P), 180)
add(0x21B9, lambda P: place(P, _pair_of(lambda Q: _sl(Q) + [tick(Q, -1, 0.17)], lambda Q: _s(Q) + [tick(Q, 1, 0.17)])(P)), busy=True)
_hr = lambda side: (lambda P: [shaft(P)] + head(P, k=0.40, side=side))
arrows({R: 0x21C0, L: 0x21BD, U: 0x21BF, D: 0x21C2}, _hr(1)); arrows({R: 0x21C1, L: 0x21BC, U: 0x21BE, D: 0x21C3}, _hr(-1))
add(0x21C6, lambda P: place(P, _pair_of(_sl, _s)(P)), busy=True)
arrows({R: 0x21C9, L: 0x21C7, U: 0x21C8, D: 0x21CA}, _pair_of(_s, _s), busy=True)
_h2 = lambda side: (lambda P: [shaft(P)] + head(P, k=0.32, side=side))
_eq = lambda fa, fb: (lambda P: _shift(fa(P), 0, gap(P) * 0.55) + _shift(fb(P), 0, -gap(P) * 0.55))
add(0x21CC, lambda P: place(P, _eq(_h2(1), lambda Q: rot(_h2(1)(Q), 180))(P)), cap=CAP)
add(0x21CB, lambda P: place(P, _eq(lambda Q: rot(_h2(-1)(Q), 180), _h2(-1))(P)), cap=CAP)


def _double(P, two=False, n=2):
    """Double (or triple) shaft with one wide head."""
    d = max(P.xh * 0.13, gap(P) * 0.52) * (1 if n == 2 else 1.35); h = P.nw * 0.55; w = d * 3
    q = min(w * 0.86, h - P.w * 0.2) if two else w * 0.86         # the two heads of ⇔ must not cross
    st = []
    for y in ((d, -d) if n == 2 else (d, 0, -d)):
        cut = abs(y) * 0.86 + P.w * 0.5 if y else 0
        st.append(S((-h + cut) if two else -h, y).L(h - cut, y))
    st.append(S(h - q, w).L(h, 0).L(h - q, -w))
    if two:
        st.append(S(-h + q, w).L(-h, 0).L(-h + q, -w))
    return st


arrows({U: 0x21D1, D: 0x21D3, 135: 0x21D6, 45: 0x21D7, -45: 0x21D8, -135: 0x21D9}, _double, busy=True)
arrows({R: 0x21D4, U: 0x21D5}, lambda P: _double(P, True), busy=True)
_nd = lambda two: (lambda P: _double(P, two) + [S(-P.nw * 0.16, -P.nw * 0.42).L(P.nw * 0.10, P.nw * 0.42)])
arrows({R: 0x21CF, L: 0x21CD}, _nd(False), busy=True); arrows({R: 0x21CE}, _nd(True), busy=True)
arrows({R: 0x21DB, L: 0x21DA}, lambda P: _double(P, n=3), busy=True)


def _squiggle(P):
    h = P.nw * LEN / 2; q = P.nw * 0.13
    return [S(-h, -q).L(-h * 0.76, q).L(-h * 0.42, -q).L(-h * 0.08, q).L(h * 0.20, 0).L(h, 0)] + head(P)


arrows({R: 0x21DD, L: 0x21DC}, _squiggle)
arrows({U: 0x21DE, D: 0x21DF}, lambda P: (lambda g_: [shaft(P)] + head(P) + [tick(P, -0.45 + s * g_ / (P.nw * LEN), 0.20) for s in (1, -1)])(gap(P)), busy=True)


def _dashed(P):
    h = P.nw * LEN / 2 * 1.1
    return [S(h * a, 0).L(h * b, 0) for a, b in ((-1, -0.78), (-0.28, -0.06), (0.44, 1))] + head(P, 1.1)


arrows({L: 0x21E0, U: 0x21E1, D: 0x21E3}, _dashed)
arrows({R: 0x21E5, L: 0x21E4}, lambda P: [shaft(P), tick(P, 1, 0.44)] + head(P))


def _white(P, tail=0, k=1.0):
    """Outlined block arrow pointing right. tail: length taken off its back end."""
    h = P.nw * 0.62 * k; w = P.nw * 0.50; b = P.nw * 0.22 + P.w * 0.1; x = h - w * 0.98
    return [poly([(-h + tail, b), (x, b), (x, w), (h, 0), (x, -w), (x, -b), (-h + tail, -b)])]


arrows({L: 0x21E6, U: 0x21E7, R: 0x21E8, D: 0x21E9}, _white)
_ped = lambda P: P.W + clear(P)
_base = lambda P, x, w: poly([(x, w), (x + P.nw * 0.17, w), (x + P.nw * 0.17, -w), (x, -w)])
arrows({U: 0x21EA, R: 0x21F0}, lambda P: _white(P, _ped(P)) + [S(-P.nw * 0.62, P.nw * 0.30).L(-P.nw * 0.62, -P.nw * 0.30)])


_head2 = lambda P, x: (lambda g_, w: [S(x + g_ - w * 0.98, w).L(x + g_, 0).L(x + g_ - w * 0.98, -w)])(gap(P) * 1.45, P.nw * 0.50)


def _pedestal(P, inner=0, double=False):
    h = P.nw * 0.62; w = P.nw * 0.50; b = P.nw * 0.20; x = h - w * 0.98; pw = P.nw * 0.36; py = -h + P.nw * 0.20
    st = [poly([(py, b), (x, b), (x, w), (h, 0), (x, -w), (x, -b), (py, -b), (py, -pw), (-h, -pw), (-h, pw), (py, pw)])]
    if inner == 1:
        st.append(S(py, b).L(py, -b))
    if inner == 2:
        st.append(S(-h, 0).L(x, 0))
    if double:
        st = st + _head2(P, h)
    return st


arrows({U: 0x21EB}, _pedestal); arrows({U: 0x21EC}, lambda P: _pedestal(P, 1), busy=True); arrows({U: 0x21ED}, lambda P: _pedestal(P, 2), busy=True, w=0.85)
_white2 = lambda P: _white(P) + _head2(P, P.nw * 0.62)
arrows({U: 0x21EE}, _white2, busy=True); arrows({U: 0x21EF}, lambda P: _pedestal(P, 0, True), busy=True)


def _to_corner(P):
    """Diagonal arrow in the corner of a frame (⇱), pointing right before turning by 135."""
    a = P.nw * 0.52; g_ = gap(P) * 0.9; q = P.nw * 0.36
    return [S(a, a).L(-a, a).L(-a, -a), S(a, -a).L(-a + g_, a - g_), S(-a + g_ + q, a - g_).L(-a + g_, a - g_).L(-a + g_, a - g_ - q)]


add(0x21F1, lambda P: place(P, _to_corner(P))); add(0x21F2, lambda P: place(P, rot(_to_corner(P), 180)), cap=CAP)
add(0x21F3, lambda P: (lambda h, w, b: place(P, rot([poly([(-h, 0), (-h + w * 0.86, w), (-h + w * 0.86, b), (h - w * 0.86, b), (h - w * 0.86, w), (h, 0), (h - w * 0.86, -w), (h - w * 0.86, -b), (-h + w * 0.86, -b), (-h + w * 0.86, -w)])], 90)))(P.nw * 0.82, P.nw * 0.46, P.nw * 0.19), busy=True)
add(0x21F4, lambda P: (lambda r: place(P, [circle(-P.nw * 0.12, 0, r), shaft(P, -1.1, -(0.12 * P.nw + r) / (P.nw * LEN / 2)), shaft(P, (r - 0.12 * P.nw) / (P.nw * LEN / 2), 1.1)] + head(P, 1.1)))(P.nw * 0.15 + P.w * 0.3), cap=CAP)
arrows({U: 0x21F5}, _pair_of(lambda P: rot(_s(P), 180), _s), busy=True)
add(0x21F6, lambda P: place(P, (lambda d: _shift(_s(P), 0, d) + _s(P) + _shift(_s(P), 0, -d))(SEP(P) * 1.62)), busy=True, w=0.85)
arrows({R: 0x21F8, L: 0x21F7}, lambda P: _simple(P) + [tick(P, -0.25)]); arrows({R: 0x21F9}, lambda P: _lr(P) + [tick(P, 0)])
_tick2 = lambda P, x: [tick(P, x + s * gap(P) / (P.nw * LEN)) for s in (1, -1)]
arrows({R: 0x21FB, L: 0x21FA}, lambda P: _simple(P) + _tick2(P, -0.35), busy=True); arrows({R: 0x21FC}, lambda P: [shaft(P, -1.1, 1.1)] + head(P, 1.1) + rot(head(P, 1.1), 180) + _tick2(P, 0), busy=True)


def _open_head(P):
    h = P.nw * LEN / 2; q = P.nw * 0.44
    return poly([(h - q * 0.9, q * 0.62), (h, 0), (h - q * 0.9, -q * 0.62)])


arrows({R: 0x21FE, L: 0x21FD}, lambda P: [_open_head(P), shaft(P, -1, 1 - P.nw * 0.44 * 0.9 / (P.nw * LEN / 2))])
arrows({R: 0x21FF}, lambda P: (lambda q: [_open_head(P)] + rot([_open_head(P)], 180) + [shaft(P, -1 + q, 1 - q)])(P.nw * 0.44 * 0.9 / (P.nw * LEN / 2)))

# ================================================================ mathematical operators. (0, 0) is the axis; mk moves them there
RR = 0.493                                                             # half width of a relation sign, as in + = <


def mk(uv, fn, **kw):
    kw.setdefault("cap", CAP)
    add(uv, lambda P: (lambda st: _shift(st, -_bounds(st)[0], ax(P)))(fn(P)), **kw)


r_ = lambda P: P.nw * RR
hl = lambda P, y, k=1.0: S(-r_(P) * k, y).L(r_(P) * k, y)
half = lambda P: max(P.xh * 0.13, gap(P) / 2)                          # half the distance between two bars


def tl(P, y=0.0, k=1.0, flip=False):
    """Tilde centred on (0, y)."""
    st = [_tilde_line(P, y, r_(P) * 2 * k)]
    st = _shift(st, -r_(P) * k)
    return mirror_x(st, 0) if flip else st


def lt(P, y=0.0, right=False, h=0.80, k=1.0):
    r = r_(P)
    st = [S(r * k, y + r * h).L(-r * k, y).L(r * k, y - r * h)]
    return mirror_x(st, 0) if right else st


def prec(P, y=0.0, right=False, h=0.86):
    """≺: both arms curve out from the point."""
    r = r_(P); q = r * h
    st = [S(r, y + q).C(r * 0.55, y + q * 0.35, -r * 0.2, y + q * 0.05, -r, y).C(-r * 0.2, y - q * 0.05, r * 0.55, y - q * 0.35, r, y - q)]
    return mirror_x(st, 0) if right else st


def subset(P, y=0.0, right=False, h=0.80, k=1.0):
    r = r_(P) * k; q = r_(P) * h
    st = [S(r, y + q).L(-r + q, y + q).arc(-r + q, y, q, q, 90, 270).L(r, y - q)]
    return mirror_x(st, 0) if right else st


def sqsub(P, y=0.0, right=False, h=0.80):
    r = r_(P); q = r * h
    st = [S(r, y + q).L(-r, y + q).L(-r, y - q).L(r, y - q)]
    return mirror_x(st, 0) if right else st


def cup(P, y=0.0, down=False, w=0.92, h=0.95):
    r = r_(P) * w; q = r_(P) * h
    st = [S(-r, y + q).L(-r, y - q + r).arc(0, y - q + r, r, r, 180, 360).L(r, y + q)]
    return rotate180(st, 0, y) if down else st


def strike(st, P, k=1.10, w=0.45):
    """The slash through a negated sign: past its top and bottom, through its middle."""
    b = _bounds(st); cx, cy = (b[0] + b[2]) / 2, (b[1] + b[3]) / 2
    h = max((b[3] - b[1]) / 2 + P.nw * 0.10, r_(P) * k)
    return st + [S(cx - h * w, cy - h).L(cx + h * w, cy + h)]


dot = lambda P, x, y: Dot(x, y, min(pr(P) * 0.92, 58))                 # bold dots stay in step with the capped strokes
dgap = lambda P: P.w + clear(P) + pr(P) * 0.92                         # dot centre to the middle of a stroke
SHAPES = {}                                                            # plain sign -> drawing, for the negated ones


def rel(uv, fn, **kw):
    SHAPES[uv] = fn
    mk(uv, fn, **kw)


def ndrawn(uv, base, **kw):
    kw.setdefault("cap", CAP_CUT)
    mk(uv, lambda P: strike(SHAPES[base](P), P), **kw)


# ---- letters used as signs
_big = lambda name: (lambda P: B(name, P))
add(0x2200, lambda P: (lambda w, yb: [S(0, cm(P)["C"]).L(w / 2, P.w).L(w, cm(P)["C"]), S(w * 0.17, yb).L(w * 0.83, yb)])(P.capw * 1.12, P.cap * 0.66), "D", "D")
add(0x2201, lambda P: (lambda w: [S(w, P.cap * 0.82).C(w, P.cap * 1.0, w * 0.82, P.cap + P.ov, w / 2, cm(P)["C"] + P.ov).C(w * 0.1, cm(P)["C"] + P.ov, 0, P.cap * 0.86, 0, P.cap * 0.70).L(0, P.cap * 0.30)
                                  .C(0, P.cap * 0.14, w * 0.1, P.w - P.ov, w / 2, P.w - P.ov).C(w * 0.82, P.w - P.ov, w, P.w, w, P.cap * 0.18)])(P.nw * 0.70))
_exists = lambda P: rev(B("E", P))
add(0x2203, _exists, "O", "S"); add(0x2204, lambda P: slash(_exists(P), P, P.cap, 0.08), "O", "S")
add(0x2205, lambda P: (lambda r, y: [circle(r, y, r), S(r - r * 1.05, y - r * 1.15).L(r + r * 1.05, y + r * 1.15)])(P.capw * 0.56, P.cap / 2), "R", "R")
add(0x2207, lambda P: (lambda w: [poly([(0, cm(P)["C"]), (w, cm(P)["C"]), (w / 2, P.w)])])(P.capw * 1.12), "D", "D")


def elem(P, right=False, k=1.0):
    r = r_(P) * 1.05 * k; q = r_(P) * 1.02 * k
    st = [S(r, q).L(-r + q, q).arc(-r + q, 0, q, q, 90, 270).L(r, -q), S(-r, 0).L(r * 0.92, 0)]
    return mirror_x(st, 0) if right else st


rel(0x2208, lambda P: elem(P)); rel(0x220B, lambda P: elem(P, True))
ndrawn(0x2209, 0x2208); ndrawn(0x220C, 0x220B)
mk(0x220A, lambda P: elem(P, k=0.80), busy=True); mk(0x220D, lambda P: elem(P, True, 0.80), busy=True)
add(0x220E, lambda P: (lambda s: filled_poly(P, [(0, P.w), (s * 0.8, P.w), (s * 0.8, P.w + s), (0, P.w + s)]))(P.xh * 0.72))
add(0x2210, lambda P: turn(B(0x3A0, P), P.cap), "S", "S")
mk(0x2213, lambda P: (lambda r: [S(-r, r * 1.2).L(r, r * 1.2), S(-r, -r * 0.30).L(r, -r * 0.30), S(0, r * 0.70 - 0).L(0, -r * 1.30)][:0] + [S(-r, r * 1.05).L(r, r * 1.05), S(-r, -r * 0.40).L(r, -r * 0.40), S(0, r * 0.60).L(0, -r * 1.40)])(P.nw * 0.32))
mk(0x2214, lambda P: [hl(P, 0), S(0, -r_(P)).L(0, r_(P)), dot(P, 0, r_(P) + dgap(P) * 1.1)])
SHARE.update({0x2215: "fraction", 0x2219: "periodcentered", 0x2223: "bar"})
add(0x2216, lambda P: [S(0, P.cap * 0.86).L(P.nw * 0.62, P.w)], "D", "D")
mk(0x2217, lambda P: [S(0, 0).L(P.nw * 0.24 * math.cos(math.radians(a)), P.nw * 0.24 * math.sin(math.radians(a))) for a in (90, 162, 234, 306, 18)])
mk(0x2218, lambda P: [circle(0, 0, max(P.nw * 0.15, P.w + clear(P) * 0.5))])


def _root(P, fig):
    st = B("radical", P)
    f = xform(B(fig, P), 0.42, 0.42, 0, 0)
    b = _bounds(f)
    return st + _shift(f, -P.nw * 0.04 - b[0], P.cap * 0.76 - b[1])


add(0x221B, lambda P: _root(P, "three"), w=0.86); add(0x221C, lambda P: _root(P, "four"), w=0.86, cap=CAP)
mk(0x221D, lambda P: (lambda a, b: [S(a * 1.0, b).C(a * 0.55, b * 1.05, a * 0.2, b * 0.4, 0, 0).C(-a * 0.35, -b * 1.35, -a, -b, -a, 0).C(-a, b, -a * 0.35, b * 1.35, 0, 0).C(a * 0.2, -b * 0.4, a * 0.55, -b * 1.05, a, -b)])(P.nw * 0.55, P.xh * 0.26))
add(0x221F, lambda P: [S(0, P.xh).L(0, P.w).L(P.nw * 0.90, P.w)]); _angle = lambda P: [S(P.nw * 0.80, P.xh * 0.96).L(0, P.w).L(P.nw * 0.96, P.w)]
add(0x2220, _angle, cap=CAP)
add(0x2221, lambda P: _angle(P) + [arc(0, P.w, P.nw * 0.62, P.nw * 0.62, -14, 62)], cap=CAP)
add(0x2222, lambda P: [S(P.nw * 0.92, P.xh * 0.88).L(0, P.xh * 0.44).L(P.nw * 0.92, 0), arc(0, P.xh * 0.44, P.nw * 0.62, P.nw * 0.62, -44, 44)], cap=CAP)
_par = lambda P: _shift(B("bar", P), -max(gap(P), P.nw * 0.30) / 2) + _shift(B("bar", P), max(gap(P), P.nw * 0.30) / 2)
add(0x2225, _par, "S", "S")
_cut = lambda P: [S(-P.nw * 0.30, P.cap * 0.24).L(P.nw * 0.30, P.cap * 0.56)]
add(0x2224, lambda P: B("bar", P) + _cut(P)); add(0x2226, lambda P: _par(P) + [S(-P.nw * 0.42, P.cap * 0.18).L(P.nw * 0.42, P.cap * 0.62)])
rel(0x2229, lambda P: cup(P, down=True), ls="S", rs="S"); rel(0x222A, lambda P: cup(P), ls="S", rs="S")
_int = lambda P, n: sum((_shift(B("integral", P), i * max(gap(P) * 1.05, P.nw * 0.32)) for i in range(n)), [])
_int_mid = lambda P, n: (P.nw * 0.36 + (n - 1) * max(gap(P) * 1.05, P.nw * 0.32) / 2, P.cap * 0.36)
add(0x222C, lambda P: _int(P, 2)); add(0x222D, lambda P: _int(P, 3), busy=True)
for _n in (1, 2, 3):
    add(0x222D + _n, lambda P, n=_n: (lambda c: _int(P, n) + [ring(c[0], c[1], P.nw * (0.30 + 0.16 * (n - 1)) + P.w * 0.5, P.nw * 0.26, 2.0)])(_int_mid(P, n)), busy=True)


def _contour(P, cw, closed=True):
    """Integral with a loop and an arrowhead on the loop's right side."""
    cx, cy = _int_mid(P, 1); r = P.nw * 0.40; q = P.nw * 0.24
    if closed:
        s = -1 if cw else 1                                        # which way the head points
        x, y = cx + r, cy + s * q * 0.35
        return B("integral", P) + [ring(cx, cy, r, r, 2.0), S(x - q * 0.75, y - s * q * 0.75).L(x, y).L(x + q * 0.75, y - s * q * 0.75)]
    a = math.radians(-40); x, y = cx + r * math.cos(a), cy + r * math.sin(a)
    return B("integral", P) + [arc(cx, cy, r, r, 250, -40), S(x - q * 0.45, y + q * 0.95).L(x, y).L(x + q * 0.85, y + q * 0.55)]


add(0x2231, lambda P: _contour(P, True, False)); add(0x2232, lambda P: _contour(P, True), busy=True); add(0x2233, lambda P: _contour(P, False), busy=True)
_td = lambda P: max(P.nw * 0.27, pr(P) + clear(P) * 0.6)
mk(0x2234, lambda P: [dot(P, 0, _td(P) * 0.9), dot(P, -_td(P), -_td(P) * 0.8), dot(P, _td(P), -_td(P) * 0.8)])
mk(0x2235, lambda P: [dot(P, 0, -_td(P) * 0.9), dot(P, -_td(P), _td(P) * 0.8), dot(P, _td(P), _td(P) * 0.8)])
_rd = lambda P: max(P.xh * 0.22, pr(P) + clear(P) * 0.6)
_ratio = lambda P, x=0: [dot(P, x, _rd(P)), dot(P, x, -_rd(P))]
mk(0x2236, _ratio); mk(0x2237, lambda P: _ratio(P, -_rd(P)) + _ratio(P, _rd(P)))
mk(0x2238, lambda P: [hl(P, 0), dot(P, 0, dgap(P) * 1.15)])
mk(0x2239, lambda P: [S(-r_(P) * 1.5, 0).L(r_(P) * 0.1, 0)] + _ratio(P, r_(P) * 1.0))
_4d = lambda P, st, k=1.0: st + [dot(P, sx * r_(P) * 0.74, sy * dgap(P) * 1.2 * k) for sx in (1, -1) for sy in (1, -1)]
mk(0x223A, lambda P: _4d(P, [hl(P, 0)])); mk(0x223B, lambda P: tl(P) + [dot(P, 0, dgap(P) * 1.35), dot(P, 0, -dgap(P) * 1.35)])
rel(0x223C, lambda P: tl(P)); mk(0x223D, lambda P: tl(P, flip=True)); ndrawn(0x2241, 0x223C)
mk(0x223E, lambda P: (lambda a, b: [S(-a * 0.62, -b * 0.45).C(-a * 0.8, -b * 0.1, -a * 1.1, b * 0.1, -a, b * 0.5).C(-a * 0.8, b * 1.2, -a * 0.35, b * 0.7, 0, 0).C(a * 0.35, -b * 0.7, a * 0.8, -b * 1.2, a, -b * 0.5).C(a * 1.1, -b * 0.1, a * 0.8, b * 0.1, a * 0.62, b * 0.45)])(P.nw * 0.52, P.xh * 0.28))
mk(0x223F, lambda P: (lambda a, b: [S(-a, 0).C(-a * 0.8, b * 1.3, -a * 0.2, b * 1.3, 0, 0).C(a * 0.2, -b * 1.3, a * 0.8, -b * 1.3, a, 0)])(P.nw * 0.5, P.xh * 0.34))
mk(0x2240, lambda P: rot(tl(P, k=1.25), 90))


def stack(P, *rows, step=None):
    """Relation rows from top to bottom ('-' bar, '~' tilde, 's' reversed tilde), centred on the axis."""
    g_ = step or max(P.xh * 0.23, gap(P) * 1.02)
    extra = P.xh * 0.055
    ys, y = [], 0.0
    for i, k in enumerate(rows):
        if i:
            y -= g_ + (extra if k in "~s" else 0) + (extra if rows[i - 1] in "~s" else 0)
        ys.append(y)
    off = -(ys[0] + ys[-1]) / 2
    out = []
    for k, q in zip(rows, ys):
        out += [hl(P, q + off)] if k == "-" else tl(P, q + off, flip=k == "s")
    return out


rows = lambda *r: (lambda P: stack(P, *r))
rel(0x2242, rows("-", "~")); rel(0x2243, rows("~", "-")); ndrawn(0x2244, 0x2243)
rel(0x2245, rows("~", "-", "-")); ndrawn(0x2247, 0x2245)
mk(0x2246, lambda P: (lambda st: st + [(lambda g_: S(-r_(P) * 0.34, -g_ * 1.75).L(r_(P) * 0.34, g_ * 0.42))(max(P.xh * 0.23, gap(P) * 1.02))])(stack(P, "~", "-", "-")))
SHAPES[0x2248] = lambda P: _shift(B("approxequal", P), -P.nw * RR, -ax(P)); ndrawn(0x2249, 0x2248)
rel(0x224A, rows("~", "~", "-"), busy=True); rel(0x224B, rows("~", "~", "~"), busy=True); rel(0x224C, rows("s", "-", "-"))


def _bowl(P, y, up):
    r = r_(P); h = P.xh * 0.13
    return S(-r, y + (0 if up else h)).C(-r * 0.5, y + (h if up else 0), r * 0.5, y + (h if up else 0), r, y + (0 if up else h))


rel(0x224D, lambda P: (lambda d: [_bowl(P, d - P.xh * 0.05, False), _bowl(P, -d - P.xh * 0.08, True)])(half(P) * 0.9)); ndrawn(0x226D, 0x224D)


def _bump(P, y, up):
    r = r_(P); b = r * 0.46; s = 1 if up else -1
    return S(-r, y).L(-b, y).arc(0, y, b, b * 1.05, 180, 0 if up else 360).L(r, y)


mk(0x224E, lambda P: [_bump(P, half(P), True), _bump(P, -half(P), False)]); mk(0x224F, lambda P: [_bump(P, half(P), True), hl(P, -half(P))])
eq = lambda P: [hl(P, half(P)), hl(P, -half(P))]
_up = lambda P: half(P) + dgap(P) * 1.1
mk(0x2250, lambda P: eq(P) + [dot(P, 0, _up(P))]); mk(0x2251, lambda P: eq(P) + [dot(P, 0, _up(P)), dot(P, 0, -_up(P))])
mk(0x2252, lambda P: eq(P) + [dot(P, -r_(P) * 0.78, _up(P)), dot(P, r_(P) * 0.78, -_up(P))]); mk(0x2253, lambda P: eq(P) + [dot(P, r_(P) * 0.78, _up(P)), dot(P, -r_(P) * 0.78, -_up(P))])
_coleq = lambda P: eq(P) + [dot(P, -r_(P) - P.nw * 0.36, s * max(half(P), pr(P) + clear(P) * 0.5)) for s in (1, -1)]
mk(0x2254, _coleq); mk(0x2255, lambda P: mirror_x(_coleq(P), 0))
mk(0x2256, lambda P: (lambda q: [circle(0, 0, q)] + [S(s * (q + P.nw * 0.40), y).L(s * q * 0.80, y) for s in (1, -1) for y in (half(P) * 0.9, -half(P) * 0.9)])(half(P) * 1.55), busy=True)
_over = lambda P, st, k=1.0: eq(P) + _shift(st, 0, half(P) + P.W + clear(P) * k)
mk(0x2257, lambda P: (lambda r: _over(P, [circle(0, r, r)]))(max(P.nw * 0.11, P.w + clear(P) * 0.3)), busy=True)
mk(0x2258, lambda P: _over(P, [arc(0, 0, r_(P) * 0.8, P.xh * 0.17, 180, 0)]))
mk(0x2259, lambda P: _over(P, [S(-r_(P) * 0.52, 0).L(0, P.xh * 0.24).L(r_(P) * 0.52, 0)])); mk(0x225A, lambda P: _over(P, [S(-r_(P) * 0.52, P.xh * 0.24).L(0, 0).L(r_(P) * 0.52, P.xh * 0.24)]))
mk(0x225B, lambda P: _over(P, [S(0, P.nw * 0.15).L(P.nw * 0.15 * math.cos(math.radians(a)), P.nw * 0.15 + P.nw * 0.15 * math.sin(math.radians(a))) for a in (90, 162, 234, 306, 18)]), w=0.85, busy=True)
mk(0x225C, lambda P: _over(P, [poly([(-r_(P) * 0.56, 0), (r_(P) * 0.56, 0), (0, P.xh * 0.30)])]), busy=True)


def _text_over(P, s):
    out = []
    for ch in s:
        st = xform(B(ch, P), 0.42, 0.42, 0, 0)
        out += _shift(st, (x1(out) + P.W * 0.8 if out else 0) - _bounds(st)[0])
    return _over(P, _shift(out, -_mid(out)), 0.6)


mk(0x225D, lambda P: _text_over(P, "def"), w=0.62); mk(0x225E, lambda P: _text_over(P, "m"), w=0.70); mk(0x225F, lambda P: _text_over(P, ["question"]), w=0.74)
rel(0x2261, rows("-", "-", "-")); ndrawn(0x2262, 0x2261); mk(0x2263, rows("-", "-", "-", "-"), busy=True)


def lt_over(P, *below, right=False, shape=lt):
    """< with bars or a tilde under it."""
    g_ = max(P.xh * 0.19, gap(P)); r = r_(P)
    y = r * 0.80; ys = [-(g_ * 1.05) * (i + 1) - r * 0.02 for i in range(len(below))]
    out = shape(P, y, right) if shape is not subset and shape is not sqsub else shape(P, y, right, 0.72)
    for i, k in enumerate(below):
        yy = ys[i] - (P.xh * 0.05 if k == "~" else 0)
        out += [hl(P, yy)] if k == "-" else tl(P, yy)
    off = (_bounds(out)[1] + _bounds(out)[3]) / 2
    return _shift(out, 0, -off)


for _uv, _rt in ((0x2266, False), (0x2267, True)):
    rel(_uv, lambda P, q=_rt: lt_over(P, "-", "-", right=q), busy=True)
    mk(_uv + 2, lambda P, q=_rt: (lambda st, g_, b: st + [S(-r_(P) * 0.34, b - P.nw * 0.10).L(r_(P) * 0.34, b + g_ * 1.05 + P.nw * 0.10)])(lt_over(P, "-", "-", right=q), max(P.xh * 0.19, gap(P)), _bounds(lt_over(P, "-", "-", right=q))[1]), busy=True)
_much = lambda P, q=False: (lambda d: _shift(lt(P, 0, q, 0.9, 0.86), -d) + _shift(lt(P, 0, q, 0.9, 0.86), d))(max(gap(P) * 0.80, r_(P) * 0.52))
mk(0x226A, lambda P: _much(P)); mk(0x226B, lambda P: _much(P, True))
mk(0x226C, lambda P: (lambda a, h: [S(-a, h).C(a * 1.4, h * 0.45, a * 1.4, -h * 0.45, -a, -h), S(a, h).C(-a * 1.4, h * 0.45, -a * 1.4, -h * 0.45, a, -h)])(P.nw * 0.24, P.cap * 0.42))
SHAPES.update({0x3C: lambda P: lt(P, h=0.9), 0x3E: lambda P: lt(P, right=True, h=0.9), 0x2264: lambda P: lt_over(P, "-"), 0x2265: lambda P: lt_over(P, "-", right=True)})
ndrawn(0x226E, 0x3C); ndrawn(0x226F, 0x3E); ndrawn(0x2270, 0x2264); ndrawn(0x2271, 0x2265)
rel(0x2272, lambda P: lt_over(P, "~")); rel(0x2273, lambda P: lt_over(P, "~", right=True)); ndrawn(0x2274, 0x2272); ndrawn(0x2275, 0x2273)


def _lg(P, q, y=0.0):
    d = max(r_(P) * 0.62, gap(P) * 0.95)
    return lt(P, d, q, 0.62) + lt(P, -d, not q, 0.62)


rel(0x2276, lambda P: _lg(P, False), busy=True); rel(0x2277, lambda P: _lg(P, True), busy=True); ndrawn(0x2278, 0x2276, busy=True); ndrawn(0x2279, 0x2277, busy=True)
rel(0x227A, lambda P: prec(P)); rel(0x227B, lambda P: prec(P, right=True))
mk(0x227C, lambda P: lt_over(P, "-", shape=prec)); mk(0x227D, lambda P: lt_over(P, "-", right=True, shape=prec))
mk(0x227E, lambda P: lt_over(P, "~", shape=prec)); mk(0x227F, lambda P: lt_over(P, "~", right=True, shape=prec))
ndrawn(0x2280, 0x227A); ndrawn(0x2281, 0x227B)
rel(0x2282, lambda P: subset(P)); rel(0x2283, lambda P: subset(P, right=True)); ndrawn(0x2284, 0x2282); ndrawn(0x2285, 0x2283)
rel(0x2286, lambda P: lt_over(P, "-", shape=subset)); rel(0x2287, lambda P: lt_over(P, "-", right=True, shape=subset)); ndrawn(0x2288, 0x2286); ndrawn(0x2289, 0x2287)
_subne = lambda P, q: (lambda st: st + [(lambda b: S(-r_(P) * 0.26, b - P.nw * 0.13).L(r_(P) * 0.26, b + P.nw * 0.13))(_bounds(st)[1])])(lt_over(P, "-", right=q, shape=subset))
mk(0x228A, lambda P: _subne(P, False)); mk(0x228B, lambda P: _subne(P, True))
_cupw = lambda P: cup(P, w=1.15, h=1.1)
mk(0x228C, lambda P: _cupw(P) + [S(r_(P) * 0.5, 0).L(-r_(P) * 0.5, 0), S(-r_(P) * 0.18, r_(P) * 0.30).L(-r_(P) * 0.5, 0).L(-r_(P) * 0.18, -r_(P) * 0.30)], busy=True, w=0.85)
mk(0x228D, lambda P: _cupw(P) + [dot(P, 0, r_(P) * 0.12)]); mk(0x228E, lambda P: _cupw(P) + [S(-r_(P) * 0.42, r_(P) * 0.08).L(r_(P) * 0.42, r_(P) * 0.08), S(0, r_(P) * 0.50).L(0, -r_(P) * 0.34)], busy=True, w=0.85)
rel(0x228F, lambda P: sqsub(P), ls="S"); rel(0x2290, lambda P: sqsub(P, right=True), rs="S")
mk(0x2291, lambda P: lt_over(P, "-", shape=sqsub), ls="S"); mk(0x2292, lambda P: lt_over(P, "-", right=True, shape=sqsub), rs="S")
mk(0x2293, lambda P: (lambda r: [S(-r, -r).L(-r, r).L(r, r).L(r, -r)])(r_(P) * 0.95), ls="S", rs="S"); mk(0x2294, lambda P: (lambda r: [S(-r, r).L(-r, -r).L(r, -r).L(r, r)])(r_(P) * 0.95), ls="S", rs="S")

OR = lambda P: P.nw * 0.46                                             # radius of the circled and squared operators
_in = lambda P: OR(P) - min(P.W, 80) - clear(P) * 0.35                          # room inside for parts that stand free
_plus = lambda r: [S(-r, 0).L(r, 0), S(0, -r).L(0, r)]
_x = lambda r: [S(-r, -r).L(r, r), S(-r, r).L(r, -r)]
_eqin = lambda P: [S(-_in(P) * 0.75, s * (min(P.W, 80) + clear(P)) * 0.46).L(_in(P) * 0.75, s * (min(P.W, 80) + clear(P)) * 0.46) for s in (1, -1)]
for _i, _f in enumerate([lambda P: _plus(OR(P)), lambda P: [S(-OR(P), 0).L(OR(P), 0)], lambda P: _x(OR(P) * 0.707), lambda P: [S(-OR(P) * 0.707, -OR(P) * 0.707).L(OR(P) * 0.707, OR(P) * 0.707)],
                         lambda P: [Dot(0, 0, min(pr(P), _in(P) + P.w * 0.6))], lambda P: [circle(0, 0, max(P.nw * 0.13, P.w * 1.5))],
                         lambda P: [S(0, 0).L(_in(P) * math.cos(math.radians(a)), _in(P) * math.sin(math.radians(a))) for a in (90, 162, 234, 306, 18)],
                         _eqin, lambda P: [S(-_in(P) * 0.8, 0).L(_in(P) * 0.8, 0)]]):
    mk(0x2295 + _i, lambda P, f=_f: [circle(0, 0, OR(P))] + f(P), ls="R", rs="R", busy=True, w=0.88 if _i in (5, 6, 7) else None)
SQ = lambda P: P.nw * 0.42
for _i, _f in enumerate([lambda P: _plus(SQ(P)), lambda P: [S(-SQ(P), 0).L(SQ(P), 0)], lambda P: _x(SQ(P)), lambda P: [Dot(0, 0, min(pr(P), SQ(P) - P.w - clear(P) * 0.5))]]):
    mk(0x229E + _i, lambda P, f=_f: [poly([(-SQ(P), -SQ(P)), (SQ(P), -SQ(P)), (SQ(P), SQ(P)), (-SQ(P), SQ(P))])] + f(P), ls="S", rs="S", busy=True)


def turnstile(P, v=1, h=1, flip=False):
    """⊢ family: v uprights, h bars."""
    t = P.cap * 0.44; w = P.nw * 0.72; g_ = gap(P)
    xs = [i * g_ for i in range(v)]
    out = [S(x, t).L(x, -t) for x in xs]
    for y in ((0,) if h == 1 else (half(P), -half(P))):
        out.append(S(xs[-1], y).L(xs[-1] + w, y))
    return mirror_x(out, 0) if flip else out


rel(0x22A2, lambda P: turnstile(P), ls="S"); mk(0x22A3, lambda P: turnstile(P, flip=True), rs="S")
add(0x22A4, lambda P: B("T", P)); add(0x22A5, lambda P: turn(B("T", P), P.cap))
mk(0x22A6, lambda P: [S(0, P.cap * 0.44).L(0, -P.cap * 0.44), S(0, 0).L(P.nw * 0.42, 0)], ls="S"); mk(0x22A7, lambda P: [S(0, P.cap * 0.44).L(0, -P.cap * 0.44)] + [S(0, y).L(P.nw * 0.42, y) for y in (half(P), -half(P))], ls="S")
rel(0x22A8, lambda P: turnstile(P, 1, 2), ls="S"); rel(0x22A9, lambda P: turnstile(P, 2, 1), ls="S"); mk(0x22AA, lambda P: turnstile(P, 3, 1), ls="S", busy=True); rel(0x22AB, lambda P: turnstile(P, 2, 2), ls="S", busy=True)
_nts = lambda uv, v, h: mk(uv, lambda P: (lambda st: st + [(lambda c: S(c - P.nw * 0.20, -P.cap * 0.38).L(c + P.nw * 0.20, P.cap * 0.38))(_mid(st))])(turnstile(P, v, h)), ls="S", busy=True)
_nts(0x22AC, 1, 1); _nts(0x22AD, 1, 2); _nts(0x22AE, 2, 1); _nts(0x22AF, 2, 2)

# ---- 22B0 to 22FF
def _under(P, right=False):
    """≺ whose upper arm is curled (precedes under relation)."""
    r = r_(P); q = r * 0.95
    st = [S(r * 0.62, q).C(r * 1.15, q * 0.95, r * 1.05, q * 0.40, r * 0.45, q * 0.22).L(-r, 0).C(-r * 0.2, -q * 0.05, r * 0.55, -q * 0.35, r, -q)]
    return mirror_x(st, 0) if right else st


mk(0x22B0, lambda P: _under(P)); mk(0x22B1, lambda P: _under(P, True))


def tri(P, y=0.0, right=False, h=0.82):
    r = r_(P); q = r * h
    st = [poly([(-r, y), (r, y + q), (r, y - q)])]
    return mirror_x(st, 0) if right else st


rel(0x22B2, lambda P: tri(P)); rel(0x22B3, lambda P: tri(P, right=True))
rel(0x22B4, lambda P: lt_over(P, "-", shape=tri)); rel(0x22B5, lambda P: lt_over(P, "-", right=True, shape=tri))
_small_o = lambda P: max(P.nw * 0.13, P.w + clear(P) * 0.45)


def _image_of(P, right_filled=False, left=True):
    q = _small_o(P); a = P.nw * 0.42
    st = [S(-a + q, 0).L(a - q, 0)]
    if left:
        return st + [circle(-a, 0, q), Dot(a, 0, q + P.w * 0.6)] if not right_filled else st + [Dot(-a, 0, q + P.w * 0.6), circle(a, 0, q)]
    return [S(-a * 1.1, 0).L(a - q, 0), circle(a, 0, q)]


mk(0x22B6, lambda P: _image_of(P)); mk(0x22B7, lambda P: _image_of(P, True)); mk(0x22B8, lambda P: _image_of(P, left=False))
mk(0x22B9, lambda P: (lambda a, g_: [S(sx * g_, 0).L(sx * a, 0) for sx in (1, -1)] + [S(0, sy * g_).L(0, sy * a) for sy in (1, -1)])(P.nw * 0.46, P.w + clear(P) * 0.55))
add(0x22BA, lambda P: turn(B("T", over(P, cap=P.xh)), P.cap * 0.42) if False else [S(0, P.xh).L(P.nw * 0.8, P.xh), S(P.nw * 0.4, P.xh).L(P.nw * 0.4, P.desc * 0.55)])
_vee = lambda P, up=False: (lambda r: [S(-r, r).L(0, -r).L(r, r)] if not up else [S(-r, -r).L(0, r).L(r, -r)])(r_(P) * 0.92)
_ovee = lambda P, up, bar: (lambda d: _shift(_vee(P, up), 0, -d if bar > 0 else d) + [hl(P, bar * (r_(P) * 0.92 + gap(P)) - (d if bar > 0 else -d), 0.92)])(gap(P) / 2)
mk(0x22BB, lambda P: _ovee(P, False, -1)); mk(0x22BC, lambda P: _ovee(P, True, 1)); mk(0x22BD, lambda P: _ovee(P, False, 1))
add(0x22BE, lambda P: [S(0, P.xh).L(0, P.w).L(P.nw * 0.9, P.w), arc(0, P.w, P.nw * 0.56, P.nw * 0.56, 90, 0)], cap=CAP)
add(0x22BF, lambda P: [poly([(0, P.w), (P.nw * 0.9, P.w), (P.nw * 0.9, P.xh)])], cap=CAP)
_nary = lambda P: (P.capw * 0.50, P.cap * 1.06, P.desc * 0.28)
add(0x22C0, lambda P: (lambda r, t, b: [S(0, b).L(r, t).L(2 * r, b)])(*_nary(P))); add(0x22C1, lambda P: (lambda r, t, b: [S(0, t).L(r, b).L(2 * r, t)])(*_nary(P)))
add(0x22C2, lambda P: (lambda r, t, b: [S(0, b).L(0, t - r).arc(r, t - r, r, r, 180, 0).L(2 * r, b)])(*_nary(P)), "S", "S")
add(0x22C3, lambda P: (lambda r, t, b: [S(0, t).L(0, b + r).arc(r, b + r, r, r, 180, 360).L(2 * r, t)])(*_nary(P)), "S", "S")
mk(0x22C4, lambda P: (lambda r: [poly([(-r, 0), (0, r), (r, 0), (0, -r)])])(P.nw * 0.24 + P.w * 0.3))
SHARE[0x22C5] = "periodcentered"


def _star_pts(r, q=0.42, n=5):
    return [((r if i % 2 == 0 else r * q) * math.cos(math.pi / 2 + i * math.pi / n), (r if i % 2 == 0 else r * q) * math.sin(math.pi / 2 + i * math.pi / n)) for i in range(2 * n)]


mk(0x22C6, lambda P: filled_poly(P, _star_pts(P.nw * 0.30)))
mk(0x22C7, lambda P: (lambda r, d: _x(r) + [dot(P, 0, d), dot(P, 0, -d)])(r_(P) * 0.86, max(r_(P) * 1.18, pr(P) + clear(P) * 1.3 + P.w)), busy=True)
_bw = lambda P: (P.nw * 0.46, P.nw * 0.32)
mk(0x22C8, lambda P: (lambda a, b: [poly([(-a, b), (a, -b), (a, b), (-a, -b)])])(*_bw(P)), ls="S", rs="S")
mk(0x22C9, lambda P: (lambda a, b: [S(a, b).L(-a, -b).L(-a, b).L(a, -b)])(*_bw(P)), ls="S"); mk(0x22CA, lambda P: (lambda a, b: [S(-a, b).L(a, -b).L(a, b).L(-a, -b)])(*_bw(P)), rs="S")
_semi = lambda P: (lambda r: [S(-r, r).L(r, -r), S(-r, -r).L(0, 0)])(r_(P))
mk(0x22CB, _semi); mk(0x22CC, lambda P: mirror_x(_semi(P), 0))
mk(0x22CD, rows("s", "-"))
_curly = lambda P, up=False: (lambda r: (lambda st: rotate180(st, 0, 0) if up else st)([S(-r, r).C(-r * 0.35, r * 0.75, 0, r * 0.1, 0, -r).C(0, r * 0.1, r * 0.35, r * 0.75, r, r)]))(r_(P))
mk(0x22CE, lambda P: _curly(P)); mk(0x22CF, lambda P: _curly(P, True))
def _dsub(P, right=False):
    q = max(r_(P) * 1.02, gap(P) * 1.5); i = q - gap(P); r = r_(P) * 1.1
    st = [S(r, q).L(-r + q, q).arc(-r + q, 0, q, q, 90, 270).L(r, -q), S(r, i).L(-r + q, i).arc(-r + q, 0, i, i, 90, 270).L(r, -i)]
    return mirror_x(st, 0) if right else st


mk(0x22D0, lambda P: _dsub(P), busy=True); mk(0x22D1, lambda P: _dsub(P, True), busy=True)
mk(0x22D2, lambda P: rot(_dsub(P), -90), ls="S", rs="S", busy=True); mk(0x22D3, lambda P: rot(_dsub(P), 90), ls="S", rs="S", busy=True)
mk(0x22D4, lambda P: cup(P, down=True, w=1.05) + [S(0, r_(P) * 1.55).L(0, -r_(P) * 0.95)], ls="S", rs="S")
mk(0x22D5, lambda P: eq(P) + [S(s * max(gap(P) / 2, r_(P) * 0.30), P.cap * 0.42).L(s * max(gap(P) / 2, r_(P) * 0.30), -P.cap * 0.42) for s in (1, -1)], busy=True)
_ltd = lambda P, q: (lambda s: lt(P, right=q, h=0.95, k=1.1) + [dot(P, s * (r_(P) * 1.10 + P.w * 0.9), 0)])(-1 if q else 1)
mk(0x22D6, lambda P: _ltd(P, False)); mk(0x22D7, lambda P: _ltd(P, True))
_vm = lambda P, q: (lambda d: sum((_shift(lt(P, 0, q, 0.92, 0.55), i * d) for i in (-1, 0, 1)), []))(max(gap(P) * 1.5, r_(P) * 0.95))
mk(0x22D8, lambda P: _vm(P, False), busy=True); mk(0x22D9, lambda P: _vm(P, True), busy=True)


def _leg(P, q):
    d = r_(P) * 0.52 + gap(P) * 0.95; h = 0.52
    return lt(P, d, q, h) + [hl(P, 0)] + lt(P, -d, not q, h)


mk(0x22DA, lambda P: _leg(P, False), busy=True); mk(0x22DB, lambda P: _leg(P, True), busy=True)
_above = lambda q, shape: (lambda P: flipy(lt_over(P, "-", right=q, shape=shape), 0))
mk(0x22DC, _above(False, lt)); mk(0x22DD, _above(True, lt)); mk(0x22DE, _above(False, prec)); mk(0x22DF, _above(True, prec))
SHAPES.update({0x227C: lambda P: lt_over(P, "-", shape=prec), 0x227D: lambda P: lt_over(P, "-", right=True, shape=prec),
               0x2291: lambda P: lt_over(P, "-", shape=sqsub), 0x2292: lambda P: lt_over(P, "-", right=True, shape=sqsub)})
for _n, _b in ((0x22E0, 0x227C), (0x22E1, 0x227D), (0x22E2, 0x2291), (0x22E3, 0x2292), (0x22EA, 0x22B2), (0x22EB, 0x22B3), (0x22EC, 0x22B4), (0x22ED, 0x22B5)):
    ndrawn(_n, _b)


def low_cut(P, st):
    """Slash only through the lowest row (a bar or a tilde): 'but not equal to'."""
    b = _bounds(st)[1]
    return st + [S(-r_(P) * 0.40, b - P.nw * 0.16).L(r_(P) * 0.40, b + P.nw * 0.30)]


for _i, (_q, _k, _sh) in enumerate([(False, "-", sqsub), (True, "-", sqsub), (False, "~", lt), (True, "~", lt), (False, "~", prec), (True, "~", prec)]):
    mk(0x22E4 + _i, lambda P, q=_q, k=_k, sh=_sh: low_cut(P, lt_over(P, k, right=q, shape=sh)), busy=True)
_ed = lambda P: max(P.nw * 0.42, 2 * pr(P) + clear(P))
_er = lambda P: min(pr(P), 50) if getattr(P, "mono_room", None) else pr(P)                 # three across one Mono cell
mk(0x22EE, lambda P: [Dot(0, i * _ed(P), pr(P)) for i in (-1, 0, 1)], ls="S", rs="S"); mk(0x22EF, lambda P: [Dot(i * _ed(P), 0, _er(P)) for i in (-1, 0, 1)], ls="S", rs="S")
mk(0x22F0, lambda P: [Dot(i * _ed(P) * 0.9, i * _ed(P) * 0.75, pr(P)) for i in (-1, 0, 1)], ls="S", rs="S"); mk(0x22F1, lambda P: [Dot(i * _ed(P) * 0.9, -i * _ed(P) * 0.75, pr(P)) for i in (-1, 0, 1)], ls="S", rs="S")


def _elemx(P, k=1.0, long=False, bar=False, over_=False, under=False, two=False, dot_=False):
    r = r_(P) * 1.05 * k; q = r_(P) * 1.02 * k
    a = -r - (P.nw * 0.34 if long else 0); b = r + (max(P.nw * 0.26, gap(P)) if bar else 0)
    st = [S(r, q).L(-r + q, q).arc(-r + q, 0, q, q, 90, 270).L(r, -q)]
    if two:
        e = max(q * 0.30, gap(P) / 2); x = -r + q - math.sqrt(max(q * q - e * e, 0))
        st += [S(x, e).L(r, e), S(x, -e).L(r, -e)]
    else:
        st.append(S(a, 0).L(b, 0))
    if bar:
        st.append(S(b, P.nw * 0.17).L(b, -P.nw * 0.17))
    y = q + max(gap(P), P.xh * 0.20)
    if over_:
        st.append(S(-r * 0.75, y).L(r, y))
    if under:
        st.append(S(-r * 0.75, -y).L(r, -y))
    if dot_:
        st.append(dot(P, 0, q + dgap(P) * 1.1))
    return st


for _uv, _kw in {0x22F2: dict(long=True), 0x22F3: dict(bar=True), 0x22F4: dict(bar=True, k=0.80), 0x22F5: dict(dot_=True), 0x22F6: dict(over_=True), 0x22F7: dict(over_=True, k=0.80),
                 0x22F8: dict(under=True), 0x22F9: dict(two=True)}.items():
    mk(_uv, lambda P, kw=_kw: _elemx(P, **kw), busy=True)
for _uv, _kw in {0x22FA: dict(long=True), 0x22FB: dict(bar=True), 0x22FC: dict(bar=True, k=0.80), 0x22FD: dict(over_=True), 0x22FE: dict(over_=True, k=0.80)}.items():
    mk(_uv, lambda P, kw=_kw: mirror_x(_elemx(P, **kw), 0), busy=True)
mk(0x22FF, lambda P: (lambda a, t: [S(a, t).L(-a, t).L(-a, -t).L(a, -t), S(-a, 0).L(a * 0.9, 0)])(r_(P), P.nw * 0.44), ls="S")

# ================================================================ spaces and invisible characters
INVISIBLE = [0x034F, *range(0x200C, 0x2010), *range(0x2028, 0x202F), *range(0x2061, 0x2065), *range(0x2066, 0x2070)]
SHARE.update({u: "uni200B" for u in INVISIBLE})                        # they steer text layout and never show
SHARE.update({0x2000: "uni2002", 0x2001: "uni2003", 0x0374: "uni02B9"})
