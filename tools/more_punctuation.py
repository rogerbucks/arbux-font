"""Supplemental Punctuation and Ornamental Dingbats (Unicode coverage, batch 2).

Imported in glyphs.py after more_shapes.py.
"""
import math
import symbols
from accents import _bounds, _shift
from glyphs import S, Dot, mirror_x, rotate180, pr, clear, comma_strokes
from more_letters import B, SHARE, over, rev, turn, x1
from more_shapes import at, disc, drop, fat, line, out, shape, sq, union, _char, around, dia
from more_symbols import add, gap, gapb, rot
from solid import Area, ink, inside, poly, rect
from symbols import ax, arc, circle, filled_poly, xform, _tilde_line

# ================================================================ Supplemental Punctuation
TOP = 0.62                                                       # New Testament signs hang between this height and the caps


def tl_(uv, fn, **kw):
    """fn(P, w, y0, y1): a small sign hung at the top of the capitals."""
    add(uv, lambda P: fn(P, P.nw * 0.34, P.cap * TOP, P.cap), "S", "S", **kw)


sub_ = lambda P, w, a, b: [S(0, a).L(0, b).L(w, b)]
omi = lambda P, w, a, b: [S(0, a).L(0, a + (b - a) * 0.45).L(w * 0.85, b)]
_mir = lambda f: (lambda P, w, a, b: mirror_x(f(P, w, a, b), w / 2))
_pt = lambda f, dx: (lambda P, w, a, b: f(P, w, a, b) + [Dot(max(w * dx, P.W * 0.5 + clear(P) * 0.7 + pr(P)), a + pr(P) * 0.4, pr(P) * 0.9)])
tl_(0x2E00, sub_); tl_(0x2E01, _pt(sub_, 0.9))
tl_(0x2E02, omi); tl_(0x2E03, _mir(omi)); tl_(0x2E04, _pt(omi, 1.0)); tl_(0x2E05, _mir(_pt(omi, 1.0)))
_tee = lambda P, w, a, b: [S(-w * 0.75, b).L(w * 0.75, b), S(0, b).L(0, a)]
tl_(0x2E06, _tee); tl_(0x2E07, _pt(_tee, 0.8))
_sm = lambda P, w, a, b: xform(B("s", P), 0.72, 0.62, 0, a)
tl_(0x2E08, lambda P, w, a, b: _sm(P, w, a, b) + [Dot(P.nw * 0.90, (a + b) / 2, pr(P) * 0.9)], cap=84); tl_(0x2E09, _sm, cap=84); tl_(0x2E0A, _mir(_sm), cap=84)
tl_(0x2E0B, lambda P, w, a, b: [symbols.poly([(0, a + w * 0.1), (w, a + w * 0.1), (w, a + w * 1.1), (0, a + w * 1.1)])], cap=76)
tl_(0x2E0C, lambda P, w, a, b: [S(0, b).L(w, a)]); tl_(0x2E0D, lambda P, w, a, b: [S(0, a).L(w, b)])
add(0x2E1C, lambda P: [S(0, P.xh * 0.44).L(P.nw * 0.36, 0)], "S", "S"); add(0x2E1D, lambda P: [S(0, 0).L(P.nw * 0.36, P.xh * 0.44)], "S", "S")   # the low pair sits on the baseline


def _coronis(P):
    w = P.nw * 0.62; y = ax(P) + P.xh * 0.05; d = P.xh * 0.42
    return [_tilde_line(P, y + d, w * 1.4), S(0, y).L(w * 1.4, y), _tilde_line(P, y - d, w * 1.4), S(w * 0.7, y + d * 1.75).L(w * 0.7, y - d * 1.75)]


add(0x2E0E, _coronis, busy=True)
_pg = lambda P: P.nw * 1.35
add(0x2E0F, lambda P: [S(0, 0).L(_pg(P), 0)]); add(0x2E10, lambda P: [S(0, -P.xh * 0.26).L(P.nw * 0.22, 0).L(_pg(P), 0)])
add(0x2E11, lambda P: [S(0, 0).L(_pg(P) - P.nw * 0.22, 0).L(_pg(P), -P.xh * 0.26)]); add(0x2E12, lambda P: [S(0, P.xh * 0.20).L(P.nw * 0.34, 0)], "S", "S")
_dg = lambda P: (P.nw * 0.10, P.xh * 0.12, P.nw * 0.92, P.xh * 0.96)
add(0x2E13, lambda P: (lambda a, b, c, d: [S(a, b).L(c, d), Dot(a + P.nw * 0.10, d - pr(P), pr(P)), Dot(c - P.nw * 0.10, b + pr(P), pr(P))])(*_dg(P)))
_anc = lambda P, dn: (lambda x, y, r: [S(0, y - r).L(2 * r, y + r)] + ([S(0, y - r + r * 0.85).L(0, y - r).L(r * 0.85, y - r)] if dn else [S(2 * r - r * 0.85, y + r).L(2 * r, y + r).L(2 * r, y + r - r * 0.85)]))(0, ax(P), P.nw * 0.44)
add(0x2E14, lambda P: _anc(P, True)); add(0x2E15, lambda P: _anc(P, False))
add(0x2E16, lambda P: (lambda y, d: [S(0, y + d).L(P.nw * 0.62, y).L(0, y - d), Dot(P.nw * 0.05, y, pr(P)), Dot(P.nw * 0.55, y + d, pr(P)), Dot(P.nw * 0.55, y - d, pr(P))])(ax(P), P.xh * 0.46), cap=92)
add(0x2E17, lambda P: (lambda y, w, g: [S(0, y - P.xh * 0.05 + s * g).L(w, y + P.xh * 0.09 + s * g) for s in (-1, 1)])(ax(P), P.nw * 0.62, max(P.xh * 0.13, gap(P) / 2)))


def _interro_down(P):
    q = B("questiondown", P); d = [s for s in q if isinstance(s, Dot)][0]
    return q + [S(d.x, d.y).L(d.x, d.y - P.cap * 0.62)]


add(0x2E18, _interro_down, cap=84)


def _palm(P):
    y = ax(P); w = P.nw * 1.15; st = [S(0, y).L(w, y)]
    for i in range(3):
        x = w * (0.30 + 0.28 * i)
        for s in (1, -1):
            st.append(S(x, y).C(x - w * 0.04, y + s * P.xh * 0.16, x - w * 0.10, y + s * P.xh * 0.28, x - w * 0.22, y + s * P.xh * 0.36))
    return st


add(0x2E19, _palm, busy=True)
_hy = lambda P, y=None: [S(0, ax(P) if y is None else y).L(P.nw * 0.62, ax(P) if y is None else y)]
add(0x2E1A, lambda P: _hy(P) + [Dot(P.nw * (0.31 + s * 0.22), ax(P) + gap(P) * 1.1, pr(P) * 0.9) for s in (1, -1)], cap=80)
_ti = lambda P, y=0.0: [_tilde_line(P, ax(P) + y, P.nw * 0.86)]
add(0x2E1B, lambda P: _ti(P) + [circle(P.nw * 0.43, ax(P) + gap(P) * 1.45, P.nw * 0.15)], cap=76)
add(0x2E1E, lambda P: _ti(P) + [Dot(P.nw * 0.43, ax(P) + gap(P) * 1.3, pr(P))]); add(0x2E1F, lambda P: _ti(P) + [Dot(P.nw * 0.43, ax(P) - gap(P) * 1.3, pr(P))])
add(0x2E2F, lambda P: [_vtilde(P, P.cap * 0.84, P.cap * 0.17)], "S", "S")


def _vtilde(P, y, h, w=0.09):
    a = P.nw * w
    return S(a, y + h).C(-a * 1.6, y + h * 0.45, a * 1.6, y - h * 0.45, -a, y - h)


_stile = lambda P: [S(0, P.asc).L(0, P.desc)]
add(0x2E20, lambda P: _stile(P) + [S(0, ax(P)).L(P.nw * 0.36, ax(P))], "S", "S"); add(0x2E21, lambda P: _stile(P) + [S(-P.nw * 0.36, ax(P)).L(0, ax(P))], "S", "S")
_hbr = lambda P, up, right: (lambda h, w: [S(w, h[0]).L(0, h[0]).L(0, h[1])] if right else [S(0, h[0]).L(w, h[0]).L(w, h[1])])((P.cap, P.cap * 0.50) if up else (P.desc * 0.35, P.cap * 0.50 + P.desc * 0.35), P.nw * 0.34)
for _u, _a, _b in ((0x2E22, 1, 1), (0x2E23, 1, 0), (0x2E24, 0, 1), (0x2E25, 0, 0)):
    add(_u, lambda P, a=_a, b=_b: _hbr(P, a, b), "S", "S")
_cup = lambda P: (lambda y, r: [S(P.nw * 0.86, y + r).L(r, y + r).arc(r, y, r, r, 90, 270).L(P.nw * 0.86, y - r)])(ax(P), P.xh * 0.27)
add(0x2E26, _cup, "R", "S"); add(0x2E27, lambda P: mirror_x(_cup(P), P.nw * 0.43), "S", "R")
_dbl = lambda n: (lambda P: B(n, P) + _shift(B(n, P), max(gap(P) * 1.12, P.nw * 0.36)))
add(0x2E28, _dbl("parenleft"), "O", "S"); add(0x2E29, _dbl("parenright"), "S", "O")
_dotp = lambda pts: (lambda P: (lambda d, r: [Dot(x * d, ax(P) + y * d, r) for x, y in pts])(max(P.nw * 0.36, 2 * pr(P) + clear(P)) , pr(P)))
add(0x2E2A, _dotp(((-.8, .55), (.8, .55), (0, -.6)))); add(0x2E2B, _dotp(((0, .6), (-.8, -.55), (.8, -.55))))
add(0x2E2C, _dotp(((-.6, .6), (.6, .6), (-.6, -.6), (.6, -.6)))); add(0x2E2D, _dotp(((0, 1), (0, -1), (1, 0), (-1, 0), (0, 0))))
add(0x2E2E, lambda P: rev(B("question", P)))
add(0x2E30, lambda P: (lambda r: [circle(r, ax(P), r)])(P.nw * 0.18), "S", "S", cap=76); SHARE[0x2E31] = "periodcentered"
_cm = lambda P: comma_strokes(P, 0)
add(0x2E32, lambda P: rotate180(_cm(P), 0, P.w * 0.5), "S", "S")
add(0x2E33, lambda P: [Dot(0, P.xh * 0.42, pr(P))], "S", "S")
add(0x2E34, lambda P: _shift(_cm(P), 0, P.xh * 0.42), "S", "S")
add(0x2E35, lambda P: rotate180(B("semicolon", P), 0, P.xh * 0.42), "S", "S")


def _dag_half(P, side):
    y = P.cap * 0.62; w = P.nw * 0.44; r = P.xh * 0.19
    return [S(0, P.cap).L(0, P.desc * 0.6), S(0, y).L(side * w, y), S(side * w, y + r).L(side * w, y - r)]


add(0x2E36, lambda P: _dag_half(P, -1), "O", "S"); add(0x2E37, lambda P: _dag_half(P, 1), "S", "O")
add(0x2E38, lambda P: rotate180(B("dagger", P), 0, (P.cap + P.desc) / 2))
add(0x2E39, lambda P: [arc(P.nw * 0.36, P.cap * 0.72, P.nw * 0.30, P.cap * 0.19, 0, 360), arc(P.nw * 0.36, P.cap * 0.30, P.nw * 0.36, P.cap * 0.23, 195, 345)])
add(0x2E3A, lambda P: [S(0, P.xh * 0.48).L(P.nw * 5.0, P.xh * 0.48)]); add(0x2E3B, lambda P: [S(0, P.xh * 0.48).L(P.nw * 7.4, P.xh * 0.48)])
_smx = lambda P, y: (lambda r: [S(0, y - r).L(2 * r, y + r), S(0, y + r).L(2 * r, y - r)])(P.nw * 0.17)
add(0x2E3C, lambda P: _smx(P, P.nw * 0.17 + P.w * 0.2), "S", "S")
add(0x2E3D, lambda P: (lambda n: [Dot(0, P.desc * 0.7 + i * (P.cap - P.desc * 0.7) / (n - 1), min(pr(P), 38)) for i in range(n)])(6), "S", "S")


def _wiggle(P):
    y0, y1 = P.desc * 0.7, P.cap; n = 6; h = (y1 - y0) / n; a = P.nw * 0.16
    s = S(a, y1)
    for i in range(n):
        b = a if i % 2 else -a
        s.L(b, y1 - h * (i + 1))
    return [s]


add(0x2E3E, _wiggle, "S", "S", cap=88)
add(0x2E3F, lambda P: (lambda w: [arc(w, P.cap * 0.72, w * 0.9, P.cap * 0.26, 90, 270), S(w * 1.8, P.cap * 0.98).L(w, P.cap * 0.98), S(w, P.cap * 0.46).L(w * 1.8, P.cap * 0.46), S(w, P.cap * 0.98).L(w, P.desc * 0.4), S(w * 1.8, P.cap * 0.98).L(w * 1.8, P.desc * 0.4)])(P.nw * 0.50), "R", "S", cap=84)
add(0x2E40, lambda P: _hy(P, ax(P) + max(P.xh * 0.12, gap(P) / 2)) + _hy(P, ax(P) - max(P.xh * 0.12, gap(P) / 2)))
add(0x2E41, lambda P: mirror_x(_cm(P), 0), "S", "S"); add(0x2E42, lambda P: (lambda q: q + _shift(mirror_x(_cm(P), 0), P.W * 2.4))(mirror_x(_cm(P), 0)), "S", "S")
add(0x2E43, lambda P: [S(0, P.xh * 0.12).L(P.nw * 0.10, P.xh * 0.46).C(P.nw * 0.28, P.xh * 0.30, P.nw * 0.8, P.xh * 0.30, P.nw * 1.5, P.xh * 0.42)])
_ds = lambda P: [S(0, P.xh * 0.0).L(P.nw * 0.44, P.xh * 0.36), S(P.nw * 0.02, P.cap - P.xh * 0.36).L(P.nw * 0.46, P.cap)]
add(0x2E44, _ds, "S", "S")
_bow = lambda P, y, s: [arc(P.nw * 0.24, y, P.nw * 0.24, P.xh * 0.26, 180, 180 - 180 * s)]
add(0x2E45, lambda P: _bow(P, 0, 1)); add(0x2E46, lambda P: _bow(P, P.xh * 0.0, 1) + _bow(P, P.xh * 0.52 + gap(P), -1))
add(0x2E47, lambda P: _bow(P, P.xh * 0.28, -1)); add(0x2E48, lambda P: _bow(P, P.xh * 0.28, -1) + [S(P.nw * 0.24, P.xh * 0.02).L(P.nw * 0.24, P.xh * 0.30)], cap=66)
add(0x2E49, lambda P: _shift(_cm(P), 0, 0) + _shift(_cm(P), 0, P.xh * 0.52) + _shift(_cm(P), 0, P.xh * 1.04), "S", "S", cap=84)
add(0x2E4A, lambda P: [S(0, P.desc * 0.3).L(P.nw * 0.72, P.cap * 0.92), Dot(P.nw * 0.36, (P.desc * 0.3 + P.cap * 0.92) / 2, pr(P) * 1.7)])


def _tridagger(P):
    w = P.nw * 0.36; a, b = P.cap, P.desc * 0.7
    return [S(w, a).L(w, b)] + [S(0, a + (b - a) * k).L(2 * w, a + (b - a) * k) for k in (0.22, 0.5, 0.78)]


add(0x2E4B, _tridagger)
_dg2 = lambda P: max(P.nw * 0.42, 2 * pr(P) + clear(P))
add(0x2E4C, lambda P: [arc(P.nw * 0.22, P.xh * 0.44, P.nw * 0.24, P.xh * 0.24, 200, 20), Dot(P.nw * 0.05, pr(P), pr(P)), Dot(P.nw * 0.05 + _dg2(P), pr(P), pr(P))], cap=78)
add(0x2E4D, lambda P: [S(0, P.desc * 0.5).L(0, P.cap).L(P.nw * 0.78, P.cap).L(0, P.cap * 0.55)], "S", "O")
add(0x2E4E, lambda P: [Dot(pr(P), pr(P), pr(P)), Dot(pr(P) + _dg2(P), pr(P), pr(P)), S(_dg2(P) + pr(P), P.xh * 0.40).L(_dg2(P) + P.nw * 0.34, P.xh * 0.78)])
add(0x2E4F, lambda P: _ds(P) + [Dot(P.nw * 0.50, P.cap * 0.46 - P.nw * 0.10, pr(P)), Dot(-P.nw * 0.05, P.cap * 0.46 + P.nw * 0.10, pr(P))], cap=92)


def _cross_patty(right):
    def fn():
        a = rect(-60, -350, 60, 350) + poly([(-150, 350), (150, 350), (60, 230), (-60, 230)]) + poly([(-150, -350), (150, -350), (60, -230), (-60, -230)])
        b = rect(0, -45, 230, 45) + poly([(290, 150), (290, -150), (190, -45), (190, 45)])
        return (a + b) if right else (a + b).mirror()
    return fn


shape(0x2E50, _cross_patty(True)); shape(0x2E51, _cross_patty(False))
add(0x2E52, lambda P: [S(0, P.cap).L(P.nw * 0.62, P.cap).L(P.nw * 0.62, P.desc * 0.05).C(P.nw * 0.62, P.desc * 0.65, P.nw * 0.40, P.desc * 0.75, P.nw * 0.16, P.desc * 0.60)], "S", "S")
add(0x2E53, lambda P: [Dot(pr(P), pr(P), pr(P)), Dot(P.nw * 0.36, P.xh * 0.34, pr(P)), S(P.nw * 0.58, P.xh * 0.62).L(P.nw * 0.92, P.xh * 0.92)], cap=84)
add(0x2E54, lambda P: [Dot(pr(P), pr(P), pr(P)), S(P.nw * 0.22, P.xh * 0.34).C(P.nw * 0.36, P.xh * 0.62, P.nw * 0.56, P.xh * 0.28, P.nw * 0.74, P.xh * 0.60)], cap=84)


def _strokebr(n, k):
    def fn(P):
        st = B(n, P); a, _, b, _ = _bounds(st); c = a if n == "bracketleft" else b; q = P.nw * 0.26
        ys = [(P.asc + P.desc) / 2 + (0 if k == 1 else s * max(P.xh * 0.13, gap(P) / 2)) for s in ((1,) if k == 1 else (1, -1))]
        lo, hi = (c - q * 0.8, c + q * 1.1) if n == "bracketleft" else (c - q * 1.1, c + q * 0.8)
        return st + [S(lo, y).L(hi, y) for y in ys]
    return fn


for _i, (_n, _k) in enumerate((("bracketleft", 1), ("bracketright", 1), ("bracketleft", 2), ("bracketright", 2))):
    add(0x2E55 + _i, _strokebr(_n, _k), "O", "O")
_halfp = lambda n, hi: (lambda P: (lambda b: xform(B(n, P), 0.85, 0.52, 0, (b[3] - 0.52 * b[3]) if hi else b[1] - 0.52 * b[1]))(_bounds(B(n, P))))
add(0x2E59, _halfp("parenleft", True), "O", "S"); add(0x2E5A, _halfp("parenright", True), "S", "O"); add(0x2E5B, _halfp("parenleft", False), "O", "S"); add(0x2E5C, _halfp("parenright", False), "S", "O")
add(0x2E5D, lambda P: [S(0, ax(P) - P.xh * 0.12).L(P.nw * 0.60, ax(P) + P.xh * 0.12)])


# ================================================================ Ornamental Dingbats: leaves, knots, ampersands
def leaf(x, y, deg, size, vein=0):
    """A pointed leaf growing from (x, y) in direction deg."""
    k = size
    a = inside(S(0, 0).C(k * 0.25, k * 0.42, k * 0.62, k * 0.40, k, 0).C(k * 0.62, -k * 0.40, k * 0.25, -k * 0.42, 0, 0)).grow(5)
    if vein:
        a = a - rect(k * 0.18, -vein / 2, k * 0.74, vein / 2)
    return a.rot(deg).move(x, y)


def _solidleaf(heavy):
    """A curling stem with a heart-shaped leaf (leaf points north west)."""
    w = 62 if heavy else 40
    stem = ink([S(-60, 40).C(40, -60, 130, -160, 215, -130).C(300, -95, 280, 40, 180, 40).C(110, 40, 100, -40, 150, -60)], w)
    b = inside(S(-300, 300).C(-60, 330, 60, 230, 40, 110).C(30, 40, -40, 30, -70, 60).C(-60, -10, -110, -50, -170, -30).C(-290, 20, -320, 130, -300, 300))
    return stem + (b if heavy else b.outline(40) + line((-250, 250), (-60, 40), w=34))


_turns = lambda a, i: (a, a.mirror(), a.flip(), a.mirror().flip())[i]
# 1F650-1F653 north west, south west, north east, south east pointing leaf; 1F654-1F657 the same turned
_order = (0, 2, 1, 3)
for _i, _t in enumerate(_order):
    shape(0x1F650 + _i, lambda t=_t: _turns(_solidleaf(False), t))
    shape(0x1F654 + _i, lambda t=_t: _turns(_solidleaf(False).rot(90).mirror(), 3 - t))
    shape(0x1F65C + _i, lambda t=_t: _turns(_long(True), t))
    shape(0x1F658 + _i, lambda t=_t: _turns(_long(False), t))
    shape(0x1F660 + _i, lambda t=_t: _turns(_bud(False), t))
    shape(0x1F664 + _i, lambda t=_t: _turns(_bud(True), t))


def _long(heavy):
    """A level vine: a curl at one end, two leaves (heavy: solid)."""
    w = 60 if heavy else 40
    a = ink([S(-170, 40).C(-40, -110, 110, -150, 210, -70).C(280, 0, 210, 100, 130, 70).C(70, 40, 90, -20, 135, -20)], w)
    p, q = leaf(-150, 20, 158, 230), leaf(-90, -30, 60, 230)
    return a + (p + q if heavy else p.outline(38) + q.outline(38))


def _bud(heavy):
    """A looping stem with a closed bud."""
    w = 60 if heavy else 40
    a = ink([S(-120, 110).C(0, -60, 60, -230, 180, -210).C(290, -180, 260, -30, 150, -50).C(30, -80, -110, -230, -210, -160).C(-280, -100, -220, 0, -130, -40)], w)
    b = leaf(-90, 60, 120, 300)
    return a + (b if heavy else b.outline(40))


def _quilt(kind):
    """Four-leaf squares."""
    p = around(leaf(26, 0, 0, 320), 4, 45)
    if kind == 0:
        return p.outline(38) + disc(0, 0, 40)
    if kind == 1:
        return fat(sq(290), 40) - p.shrink(6) - disc(0, 0, 40)
    if kind == 2:
        return p
    return out(sq(290), 44) + (around(leaf(26, 0, 0, 290), 4, 45))


for _i in range(4):
    shape(0x1F668 + _i, lambda i=_i: _quilt(i))


def _rocket():
    """Three leaves on a stem, pointing up."""
    return leaf(0, -20, 90, 330, 40) + leaf(0, -60, 158, 230) + leaf(0, -60, 22, 230) + rect(-22, -330, 22, 0) + ink([S(0, -230).C(-60, -330, -160, -320, -190, -240)], 40)


for _i, _a in enumerate((90, 0, 270, 180)):
    shape(0x1F66C + _i, lambda a=_a: _rocket().rot(a))


def _et(w):
    """The old "et" ampersand: a round e whose bar runs into a t."""
    return ink([S(-250, 10).L(-20, 10).C(-20, 110, -70, 165, -140, 165).C(-230, 165, -270, 80, -270, -20).C(-270, -140, -210, -205, -120, -205).C(-20, -205, 40, -120, 90, 0).L(150, 290),
                S(20, 150).L(270, 150), S(115, 120).L(70, -90).C(50, -190, 100, -215, 160, -200).C(200, -190, 230, -160, 250, -120)], w)


def _et2(w):
    """The upright script ampersand: an epsilon crossed by a t."""
    return ink([S(110, 230).C(60, 310, -170, 330, -180, 190).C(-185, 90, -100, 50, 10, 50), S(10, 50).C(-140, 50, -240, -20, -235, -140).C(-230, -300, 40, -330, 130, -190).C(170, -130, 180, -20, 180, 50),
                S(10, 50).L(280, 50), S(180, 130).L(180, 50)], w)


shape(0x1F670, lambda: _et(50)); shape(0x1F671, lambda: _et(96)); shape(0x1F672, lambda: _et2(50)); shape(0x1F673, lambda: _et2(96))
shape(0x1F674, lambda: _char("ampersand", 1.0, 108)); shape(0x1F675, lambda: _swash())
_swash = lambda: ink([S(250, -40).C(210, -220, 60, -310, -90, -300).C(-230, -290, -290, -180, -240, -80).C(-180, 40, 110, 80, 110, 220).C(110, 330, -90, 340, -90, 200).C(-90, 60, 110, -200, 280, -300), S(250, -40).C(280, 40, 200, 80, 160, 30)], 50)


def _interrobang(w):
    return ink([S(-190, 170).C(-190, 290, -80, 330, 10, 330).C(130, 330, 200, 250, 200, 160).C(200, 20, 20, 20, 10, -130), S(10, 330).L(10, -130)], w) + disc(10, -285, w * 0.66 + 14)


shape(0x1F679, lambda: _interrobang(100)); shape(0x1F67A, lambda: _interrobang(50)); shape(0x1F67B, lambda: _interrobang(76))
shape(0x1F67C, lambda: poly([(-190, -330), (-20, -330), (190, 330), (20, 330)]).shrink(14).grow(14)); shape(0x1F67D, lambda: poly([(-190, -330), (-20, -330), (190, 330), (20, 330)]).shrink(14).grow(14).mirror())
shape(0x1F67E, lambda: rect(-6, -6, 300, 300) + rect(-300, -300, 6, 6)); shape(0x1F67F, lambda: (rect(-6, -6, 300, 300) + rect(-300, -300, 6, 6)).mirror())
