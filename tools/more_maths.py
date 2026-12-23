"""Miscellaneous Mathematical Symbols A and B and Supplemental Mathematical Operators (Unicode coverage, batch 2).

Built from the relation signs of more_symbols.py. pile() stacks parts and keeps a clear gap between them.
Imported in glyphs.py after more_symbols.py.
"""
import math
from accents import _bounds, _shift
from glyphs import G, S, Dot, clear, pr, ring, cm, mirror_x
from more_letters import B, SHARE, _mid, over, rev, turn, x1
from more_symbols import (CAP, _int, _int_mid, _nary, _x, OR, SQ, add, cup, dot, elem, flipy, gap, gapb, head, lt, mk, place, prec, r_, rot, shaft,
                          sqsub, subset, tl, tri, turnstile, _elemx, _star_pts)
from symbols import arc, ax, circle, filled_poly, poly, xform

g_ = lambda P: gapb(P) * 1.04                                          # stroke to stroke inside a busy sign
dg = lambda P: P.w * 0.8 + pr(P) * 0.8 + clear(P) * 0.8                # dot to stroke inside one
sdot = lambda P, x, y: Dot(x, y, min(pr(P) * 0.80, 48))
bar = lambda P, k=1.0: [S(-r_(P) * k, 0).L(r_(P) * k, 0)]
LT = lambda P, q=False, h=0.56, k=1.0: lt(P, 0, q, h, k)
GT = lambda P, h=0.56, k=1.0: lt(P, 0, True, h, k)
PR = lambda P, q=False, h=0.60: prec(P, 0, q, h)
SB = lambda P, q=False, h=0.50: subset(P, 0, q, h)
EQ = lambda P: [S(-r_(P), s * g_(P) / 2).L(r_(P), s * g_(P) / 2) for s in (1, -1)]
TL = lambda P: tl(P)
AP = lambda P: tl(P, g_(P) * 0.62) + tl(P, -g_(P) * 0.62)
PL = lambda P, k=0.62: [S(-r_(P) * k, 0).L(r_(P) * k, 0), S(0, -r_(P) * k).L(0, r_(P) * k)]
MU = lambda P, k=0.50: _x(r_(P) * k)
DT = lambda P: [sdot(P, 0, 0)]


def cut(fn, w=0.32):
    """The same row with a slash through it."""
    def f(P):
        st = fn(P); b = _bounds(st); h = (b[3] - b[1]) / 2 + P.nw * 0.10; c = (b[1] + b[3]) / 2
        return st + [S(-r_(P) * w, c - h).L(r_(P) * w, c + h)]
    f.cut = True
    return f


def pile(*rows, k=1.0, tall=1.30):
    """Rows from top to bottom, evenly clear of each other and centred; flattened when they would get too tall."""
    def fn(P):
        out, y = [], None
        for r in rows:
            st = r(P); b = _bounds(st)
            d = g_(P) * k * (0.86 if getattr(r, "cut", False) else 1)
            if any(isinstance(s, Dot) for s in st) and len(st) <= 4 and all(isinstance(s, Dot) for s in st):
                d = d * 0.92
            st = _shift(st, 0, (0 if y is None else y - d) - b[3])
            y = _bounds(st)[1]; out += st
        b = _bounds(out); c = (b[1] + b[3]) / 2; h = b[3] - b[1]
        lim = P.cap * tall
        out = _shift(out, 0, -c)
        return xform(out, 1, lim / h, 0, 0) if h > lim else out
    return fn


def rm(uv, *rows, w=None, **kw):
    mk(uv, pile(*rows, **kw), busy=True, w=w or (0.80 if len(rows) >= 3 else 0.90))


def both(uv, fn, step=1, **kw):
    """uv is the left-pointing sign, uv + step its mirror image."""
    kw.setdefault("busy", True)
    mk(uv, fn, **kw); mk(uv + step, lambda P: mirror_x(fn(P), 0), **kw)


def slanted(P, h=0.56, above=False, n=1, q=False):
    """< with n bars parallel to its lower arm (or to its upper one), as in ⩽."""
    r = r_(P); d = g_(P) * 1.10; s = 1 if above else -1
    st = LT(P, False, h) + [S(-r, s * d * (i + 1)).L(r, s * (r * h + d * (i + 1))) for i in range(n)]
    st = _shift(st, 0, -(_bounds(st)[1] + _bounds(st)[3]) / 2)
    return mirror_x(st, 0) if q else st


_mid_y = lambda st: (_bounds(st)[1] + _bounds(st)[3]) / 2
centred = lambda fn: (lambda P: (lambda st: _shift(st, 0, -_mid_y(st)))(fn(P)))

# ================================================================ Supplemental Mathematical Operators, relations
rm(0x2A66, EQ, DT); rm(0x2A67, DT, bar, bar, bar)
_grid = lambda n: (lambda P: [S(-r_(P) * 1.15, y).L(r_(P) * 1.15, y) for y in (g_(P), 0, -g_(P))] + [S(x, g_(P) * 1.75).L(x, -g_(P) * 1.75) for x in ([g_(P) / 2, -g_(P) / 2] if n == 2 else [g_(P), 0, -g_(P)])])
mk(0x2A68, _grid(2), busy=True, w=0.84); mk(0x2A69, _grid(3), busy=True, w=0.84)
rm(0x2A6A, DT, TL, w=1.0); mk(0x2A6B, lambda P: tl(P) + [sdot(P, r_(P) * 0.72, dg(P) * 1.35), sdot(P, -r_(P) * 0.72, -dg(P) * 1.35)])
rm(0x2A6C, TL, bar, TL); rm(0x2A6D, DT, TL, bar, bar, w=0.80)
STAR = lambda P: [S(0, 0).L(P.nw * 0.16 * math.cos(math.radians(a)), P.nw * 0.16 * math.sin(math.radians(a))) for a in (90, 162, 234, 306, 18)]
CARET = lambda P: [S(-r_(P) * 0.5, -P.xh * 0.11).L(0, P.xh * 0.11).L(r_(P) * 0.5, -P.xh * 0.11)]
rm(0x2A6E, STAR, bar, bar, w=0.84); rm(0x2A6F, CARET, AP, w=0.84); rm(0x2A70, AP, bar, bar, w=0.80)
rm(0x2A71, bar, bar, PL, w=0.90); rm(0x2A72, PL, bar, bar, w=0.90); rm(0x2A73, bar, bar, TL)
_colon = lambda P, x: [sdot(P, x, s * max(g_(P) / 2, pr(P) * 0.8 + clear(P) / 2)) for s in (1, -1)]
mk(0x2A74, lambda P: (lambda d: _colon(P, -r_(P) - d * 2) + _colon(P, -r_(P) - d) + EQ(P))(dg(P) * 1.05), busy=True)
_eqs = lambda n, k: (lambda P: [S((r_(P) * 2 * k + g_(P)) * i, y).L((r_(P) * 2 * k + g_(P)) * i + r_(P) * 2 * k, y) for i in range(n) for y in (g_(P) / 2, -g_(P) / 2)])
mk(0x2A75, _eqs(2, 0.85), busy=True); mk(0x2A76, _eqs(3, 0.75), busy=True)
DD = lambda P: [sdot(P, -r_(P) * 0.55, 0), sdot(P, r_(P) * 0.55, 0)]
rm(0x2A77, DD, bar, bar, DD, w=0.84); rm(0x2A78, lambda P: [Dot(r_(P) * x, 0, min(pr(P) * 0.62, 40)) for x in (-0.96, -0.32, 0.32, 0.96)], bar, bar, bar, w=0.84)
both(0x2A79, lambda P: lt(P, 0, False, 1.05, 1.15) + [circle(r_(P) * 0.55, 0, max(P.nw * 0.095, P.w + 14))], w=0.88)
_q = lambda P: _shift(xform(B("question", P), 0.42, 0.42, 0, 0), 0, 0)
both(0x2A7B, lambda P: (lambda q, l: _shift(l, 0, -P.nw * 0.10) + _shift(q, -r_(P) * 0.45 - _mid(q), P.nw * 0.26 - _bounds(q)[1]))(_q(P), LT(P, False, 0.80)), w=0.80)
_s7 = lambda P: slanted(P, 0.74)
_slpt = lambda P: _bounds(slanted(P, 0.74))[3] - r_(P) * 0.74             # height of the point of ⩽
both(0x2A7D, _s7, busy=False)
both(0x2A7F, lambda P: (lambda st: st + [sdot(P, r_(P) * 0.62, _bounds(st)[3] - r_(P) * 1.05)])(slanted(P, 1.05)), w=0.88); both(0x2A81, lambda P: _s7(P) + [sdot(P, 0, _slpt(P) + r_(P) * 0.40 + dg(P) * 1.1)])
both(0x2A83, lambda P: _s7(P) + [sdot(P, r_(P) * 0.75, _slpt(P) + r_(P) * 0.75 + dg(P) * 1.05)])
G_ = GT
for _uv, _rows in {0x2A85: (LT, AP), 0x2A87: (LT, cut(bar)), 0x2A89: (LT, cut(AP)), 0x2A8B: (LT, EQ, GT), 0x2A8D: (LT, TL, bar), 0x2A8F: (LT, TL, GT), 0x2A91: (LT, GT, EQ), 0x2A9D: (TL, LT), 0x2A99: (EQ, LT),
                   0x2A9F: (TL, LT, EQ), 0x2AAF: (PR, bar), 0x2AB1: (PR, cut(bar)), 0x2AB3: (PR, EQ), 0x2AB5: (PR, cut(EQ)), 0x2AB7: (PR, AP), 0x2AB9: (PR, cut(AP)),
                   0x2ABF: (SB, PL), 0x2AC1: (SB, MU), 0x2AC3: (DT, SB, bar), 0x2AC5: (SB, EQ), 0x2AC7: (SB, TL), 0x2AC9: (SB, AP), 0x2ACB: (SB, cut(EQ))}.items():
    _flip = {LT: GT, GT: LT, PR: lambda P: PR(P, True), SB: lambda P: SB(P, True)}
    rm(_uv, *_rows); rm(_uv + 1, *[_flip.get(r, r) for r in _rows])
_sm = lambda P, q=False, above=False: slanted(P, 0.42, above, 1, q)
rm(0x2A93, lambda P: _sm(P), lambda P: _sm(P, True), w=0.76, tall=1.45); rm(0x2A94, lambda P: _sm(P, True), lambda P: _sm(P), w=0.76, tall=1.45)
both(0x2A95, lambda P: slanted(P, 0.74, True), busy=False)
both(0x2A97, lambda P: (lambda st: st + [sdot(P, r_(P) * 0.62, _bounds(st)[1] + r_(P) * 1.05)])(slanted(P, 1.05, True)), w=0.88)
both(0x2A9B, lambda P: slanted(P, 0.70, True, 2)); both(0x2AF9, lambda P: slanted(P, 0.70, False, 2))
_nest = lambda n, h=1.05, bar_=False: (lambda P: (lambda d: [S(r_(P) * 1.1, r_(P) * h * (1 - i * d / (r_(P) * 2.3))).L(-r_(P) * 1.2 + i * d, 0).L(r_(P) * 1.1, -r_(P) * h * (1 - i * d / (r_(P) * 2.3))) for i in range(n)])(g_(P) * (1.55 if n == 2 else 1.35)))
both(0x2AA1, lambda P: (lambda a, h, d: [S(a, h * (1 - i * d / (2 * a))).L(-a + i * d, 0).L(a, -h * (1 - i * d / (2 * a))) for i in range(2)])(r_(P) * 1.35, r_(P) * 1.25, g_(P) * 1.5)); both(0x2AF7, lambda P: (lambda a, h, d: [S(a, h * (1 - i * d / (2 * a))).L(-a + i * d, 0).L(a, -h * (1 - i * d / (2 * a))) for i in range(3)])(r_(P) * 1.7, r_(P) * 1.7, g_(P) * 1.42), w=0.72); rm(0x2AA3, _nest(2, 0.85), bar)
mk(0x2AA4, lambda P: _shift(GT(P, 0.8, 0.8), -r_(P) * 0.45) + _shift(LT(P, False, 0.8, 0.8), r_(P) * 0.45)); mk(0x2AA5, lambda P: (lambda d: _shift(GT(P, 0.8, 0.8), -d) + _shift(LT(P, False, 0.8, 0.8), d))(r_(P) * 0.8 + g_(P) * 0.55))
_closed = lambda P: LT(P, False, 0.80) + [S(r_(P), r_(P) * 0.80).C(r_(P) * 1.55, r_(P) * 0.40, r_(P) * 1.55, -r_(P) * 0.40, r_(P), -r_(P) * 0.80)]
both(0x2AA6, _closed)
both(0x2AA8, centred(lambda P: _closed(P) + [S(-r_(P), -g_(P) * 1.10).L(r_(P) * 1.05, -r_(P) * 0.82 - g_(P) * 1.10)]))
_arrowish = lambda P: LT(P, False, 0.80) + [S(-r_(P), 0).L(r_(P), 0)]
both(0x2AAA, _arrowish); rm(0x2AAC, _arrowish, bar); rm(0x2AAD, lambda P: mirror_x(_arrowish(P), 0), bar)
rm(0x2AAE, lambda P: (lambda b: [S(-r_(P), 0).L(-b, 0).arc(0, 0, b, b, 180, 0).L(r_(P), 0)])(r_(P) * 0.46), bar)
both(0x2ABB, lambda P: (lambda d: _shift(prec(P, 0, False, 0.9), -d) + _shift(prec(P, 0, False, 0.9), d))(g_(P) * 0.75))
both(0x2ABD, lambda P: subset(P, 0, False, 0.92, 1.1) + [sdot(P, r_(P) * 0.15, 0)])
_open = lambda P: [S(P.nw * 0.95, P.cap * 0.36).L(0, P.cap * 0.36).L(0, -P.cap * 0.36).L(P.nw * 0.45, -P.cap * 0.36)]
both(0x2ACD, _open, busy=False)
_clsub = lambda P, h=0.85: subset(P, 0, False, h) + [S(r_(P), r_(P) * h).L(r_(P), -r_(P) * h)]
both(0x2ACF, _clsub); rm(0x2AD1, _clsub, bar); rm(0x2AD2, lambda P: mirror_x(_clsub(P), 0), bar)
SP = lambda P: SB(P, True)
rm(0x2AD3, SB, SP); rm(0x2AD4, SP, SB); rm(0x2AD5, SB, SB); rm(0x2AD6, SP, SP)
_back = lambda P: (lambda d: _shift(subset(P, 0, True, 0.7, 0.75), -d) + _shift(subset(P, 0, False, 0.7, 0.75), d))(r_(P) * 0.75 + g_(P) * 0.5)
mk(0x2AD7, _back, busy=True); mk(0x2AD8, lambda P: _back(P) + [S(-r_(P) * 0.80, 0).L(r_(P) * 0.80, 0)], busy=True)
_down = lambda P: rot(elem(P), -90)
mk(0x2AD9, _down, ls="S", rs="S"); mk(0x2ADA, lambda P: _down(P) + [S(-r_(P) * 0.55, r_(P) * 1.55).L(r_(P) * 0.55, r_(P) * 1.55), S(0, r_(P)).L(0, r_(P) * 1.55)], busy=True)
mk(0x2ADB, lambda P: _down(P) + [S(0, r_(P)).L(0, r_(P) * 1.6)], ls="S", rs="S")
_fork = lambda P: [arc(0, 0, r_(P) * 0.95, r_(P) * 0.95, 180, 360), S(0, r_(P) * 1.0).L(0, -r_(P) * 0.95)]
mk(0x2ADD, _fork); mk(0x2ADC, lambda P: _fork(P) + [S(-r_(P) * 0.62, -r_(P) * 1.35).L(r_(P) * 0.62, r_(P) * 0.75)], busy=True)
_tack = lambda P, k=0.8: [S(-r_(P) * k, 0).L(r_(P) * k, 0), S(0, 0).L(0, -P.nw * 0.36)]
mk(0x2ADE, lambda P: rot(_tack(P), -90)); mk(0x2ADF, centred(_tack)); mk(0x2AE0, centred(lambda P: rot(_tack(P), 180)))
mk(0x2AE1, lambda P: [S(-r_(P) * 1.1, -P.cap * 0.40).L(r_(P) * 1.5, -P.cap * 0.40), S(-r_(P) * 0.35, -P.cap * 0.40).L(-r_(P) * 0.35, P.cap * 0.44)] + (lambda s: _shift(s, r_(P) * 0.85 - _mid(s), 0 - _mid_y(s)))(xform(B("s", P), 0.60, 0.60, 0, 0)), busy=True, w=0.85)


def stile(P, v, h, flip=False, back=0):
    """v uprights with h bars to the right; flip: to the left; back: the bars also cross to the other side."""
    st = [S(i * g_(P), P.cap * 0.44).L(i * g_(P), -P.cap * 0.44) for i in range(v)]
    x = (v - 1) * g_(P)
    st += [S(x - (g_(P) if back else 0), (i - (h - 1) / 2) * g_(P)).L(x + P.nw * 0.62, (i - (h - 1) / 2) * g_(P)) for i in range(h)]
    return mirror_x(st, 0) if flip else st


mk(0x2AE2, lambda P: stile(P, 1, 3), ls="S", busy=True); mk(0x2AE3, lambda P: stile(P, 2, 1, True), rs="S", busy=True); mk(0x2AE4, lambda P: stile(P, 1, 2, True), rs="S", busy=True)
mk(0x2AE5, lambda P: stile(P, 2, 2, True), rs="S", busy=True); mk(0x2AE6, lambda P: stile(P, 2, 1, back=1), ls="S", busy=True)
rm(0x2AE7, bar, _tack); rm(0x2AE8, lambda P: rot(_tack(P), 180), bar); rm(0x2AE9, lambda P: rot(_tack(P), 180), _tack)
_dt = lambda P: [S(-r_(P) * 1.15, 0).L(r_(P) * 1.15, 0)] + [S(s * g_(P) / 2, 0).L(s * g_(P) / 2, -P.cap * 0.82) for s in (1, -1)]
mk(0x2AEA, centred(_dt), busy=True); mk(0x2AEB, centred(lambda P: rot(_dt(P), 180)), busy=True)
_dnot = lambda P: [S(-r_(P), g_(P) / 2).L(r_(P), g_(P) / 2).L(r_(P), -g_(P) * 1.3), S(-r_(P), -g_(P) / 2).L(r_(P), -g_(P) / 2)]
both(0x2AEC, _dnot)
mk(0x2AEE, lambda P: [S(0, P.cap * 0.45).L(0, -P.cap * 0.45), S(-P.nw * 0.24, P.nw * 0.20).L(P.nw * 0.24, -P.nw * 0.20)])
_ro = lambda P: max(P.nw * 0.13, P.w + clear(P) * 0.45)
_pin = lambda P, t=0: [circle(0, P.cap * 0.45 - _ro(P), _ro(P)), S(0, P.cap * 0.45 - 2 * _ro(P)).L(0, -P.cap * 0.45)] + ([S(-r_(P) * 0.7, -P.cap * 0.45).L(r_(P) * 0.7, -P.cap * 0.45)] if t else [])
mk(0x2AEF, _pin); mk(0x2AF0, lambda P: rot(_pin(P), 180)); mk(0x2AF1, lambda P: rot(_pin(P, 1), 180)); mk(0x27DF, lambda P: _pin(P, 1))
_vs = lambda P, n: [S((i - (n - 1) / 2) * g_(P), P.cap * 0.45).L((i - (n - 1) / 2) * g_(P), -P.cap * 0.45) for i in range(n)]
mk(0x2AF2, lambda P: _vs(P, 2) + [S(-r_(P), 0).L(r_(P), 0)], busy=True); mk(0x2AF3, lambda P: _vs(P, 2) + tl(P, 0, 1.15), busy=True)
mk(0x2AF4, lambda P: _vs(P, 3), ls="S", rs="S", busy=True); mk(0x2AF5, lambda P: _vs(P, 3) + [S(-r_(P) * 1.2, 0).L(r_(P) * 1.2, 0)], busy=True)
mk(0x2AF6, lambda P: [Dot(0, i * P.cap * 0.30, pr(P)) for i in (1, 0, -1)], ls="S", rs="S")
_sl = lambda P, n, h=0.45, w=0.34: [S((i - (n - 1) / 2) * g_(P) * 1.12 - P.nw * w, -P.cap * h).L((i - (n - 1) / 2) * g_(P) * 1.12 + P.nw * w, P.cap * h) for i in range(n)]
mk(0x2AFB, lambda P: _sl(P, 3), busy=True); mk(0x2AFD, lambda P: _sl(P, 2), busy=True)
_tall = lambda P: (P.cap * 1.10, P.desc * 0.55)
add(0x2AFC, lambda P: (lambda t, b: [S(i * g_(P) * 1.15, t).L(i * g_(P) * 1.15, b) for i in range(3)])(*_tall(P)), "S", "S", busy=True)
mk(0x2AFE, lambda P: (lambda a, h: [poly([(-a, -h), (a, -h), (a, h), (-a, h)])])(g_(P) * 0.62, P.cap * 0.40), ls="S", rs="S"); add(0x2AFF, lambda P: (lambda a, t, b: [poly([(0, b), (2 * a, b), (2 * a, t), (0, t)])])(g_(P) * 0.70, *_tall(P)), "S", "S")

# ================================================================ n-ary signs and integrals
_big = lambda P: (P.capw * 0.72, (P.cap * 1.06 + P.desc * 0.28) / 2)     # radius and middle of the large round operators
for _uv, _in in {0x2A00: lambda P, r: [Dot(0, 0, pr(P) * 1.1)], 0x2A01: lambda P, r: [S(-r, 0).L(r, 0), S(0, -r).L(0, r)], 0x2A02: lambda P, r: _x(r * 0.707)}.items():
    add(_uv, lambda P, f=_in: (lambda r, y: _shift([circle(0, 0, r)] + f(P, r), r, y))(*_big(P)), "R", "R", cap=CAP)
_ncup = lambda P: (lambda r, t, b: [S(0, t).L(0, b + r).arc(r, b + r, r, r, 180, 360).L(2 * r, t)])(*_nary(P))
add(0x2A03, lambda P: _ncup(P) + [Dot(_nary(P)[0], P.cap * 0.46, pr(P))], "S", "S"); add(0x2A04, lambda P: _ncup(P) + (lambda x, y, q: [S(x - q, y).L(x + q, y), S(x, y - q).L(x, y + q)])(_nary(P)[0], P.cap * 0.46, _nary(P)[0] * 0.48), "S", "S", busy=True)
add(0x2A05, lambda P: (lambda r, t, b: [S(0, b).L(0, t).L(2 * r, t).L(2 * r, b)])(*_nary(P)), "S", "S"); add(0x2A06, lambda P: (lambda r, t, b: [S(0, t).L(0, b).L(2 * r, b).L(2 * r, t)])(*_nary(P)), "S", "S")
_two_and = lambda P: (lambda r, t, b: [S(i * r * 0.95, b).L(r + i * r * 0.95, t).L(2 * r + i * r * 0.95, b) for i in (0, 1)])(*_nary(P))
add(0x2A07, _two_and, cap=CAP); add(0x2A08, lambda P: flipy(_two_and(P), _big(P)[1]), cap=CAP)
add(0x2A09, lambda P: _shift(_x(P.capw * 0.62), P.capw * 0.62, _big(P)[1]), "D", "D")
_sigma = lambda P, w: [S(w, P.cap * 0.84).L(w, cm(P)["C"]).L(0, cm(P)["C"]).L(w * 0.62, P.cap / 2).L(0, P.w).L(w, P.w).L(w, P.cap * 0.16)]
add(0x2A0A, lambda P: (lambda w: _sigma(P, w) + [arc(w * 0.62, P.cap / 2, w * 0.42, P.cap * 0.24, 110, -110)])(P.capw * 1.0), busy=True)
add(0x2A0B, lambda P: _sigma(P, P.capw * 1.0) + _shift(B("integral", P), P.capw * 0.5 - _int_mid(P, 1)[0]), busy=True)
add(0x2A0C, lambda P: _int(P, 4), busy=True)


def integral(uv, extra, w=None):
    """∫ with something on its middle, drawn around (0, 0)."""
    add(uv, lambda P: (lambda c: B("integral", P) + _shift(extra(P), *c))(_int_mid(P, 1)), busy=True, w=w)


_hb = lambda P, y=0.0, k=0.30: S(-P.nw * k, y).L(P.nw * k, y)
integral(0x2A0D, lambda P: [_hb(P)]); integral(0x2A0E, lambda P: [_hb(P, g_(P) / 2), _hb(P, -g_(P) / 2)]); integral(0x2A0F, lambda P: [S(-P.nw * 0.28, -P.nw * 0.24).L(P.nw * 0.28, P.nw * 0.24)])
integral(0x2A10, lambda P: [_hb(P, 0, 0.40), arc(0, 0, P.nw * 0.40, P.nw * 0.30, 80, -80)])
integral(0x2A11, lambda P: (lambda r, q: [arc(0, 0, r, r, -100, 60), S(r * 0.5 + q * 1.0, r * 0.87 + q * 0.1).L(r * 0.5, r * 0.87).L(r * 0.5 + q * 0.3, r * 0.87 - q * 1.0)])(P.nw * 0.36, P.nw * 0.20))
integral(0x2A12, lambda P: [S(0, P.nw * 0.28).L(P.nw * 0.34, P.nw * 0.28).L(P.nw * 0.34, -P.nw * 0.28).L(0, -P.nw * 0.28)]); integral(0x2A13, lambda P: [arc(0, 0, P.nw * 0.34, P.nw * 0.28, 90, -90)])
integral(0x2A14, lambda P: [arc(0, 0, P.nw * 0.34, P.nw * 0.28, 90, -90), Dot(P.nw * 0.34 + dg(P) * 1.05, 0, min(pr(P) * 0.7, 44))]); integral(0x2A15, lambda P: [circle(0, 0, P.nw * 0.26), Dot(0, 0, 1)][:1])
integral(0x2A16, lambda P: (lambda a: [poly([(-a, -a), (a, -a), (a, a), (-a, a)])])(P.nw * 0.24))
integral(0x2A17, lambda P: (lambda a, q: [S(-a, 0).L(a, 0).C(a * 1.5, 0, a * 1.5, a * 0.75, a, a * 0.75), S(-a + q, q * 0.85).L(-a, 0).L(-a + q, -q * 0.85)])(P.nw * 0.42, P.nw * 0.18))
integral(0x2A18, lambda P: _x(P.nw * 0.24))
integral(0x2A19, lambda P: cup(P, 0, True, 0.75, 0.75)); integral(0x2A1A, lambda P: cup(P, 0, False, 0.75, 0.75))
_line = lambda P, y: S(_int_mid(P, 1)[0] - P.nw * 0.36, y).L(_int_mid(P, 1)[0] + P.nw * 0.36, y)
add(0x2A1B, lambda P: (lambda st: st + [_line(P, _bounds(st)[3] + gap(P))])(B("integral", P))); add(0x2A1C, lambda P: (lambda st: st + [_line(P, _bounds(st)[1] - gap(P))])(B("integral", P)))
_joinl = lambda P, l=False, r=False: (lambda a, b, e: [poly([(-a, b), (a, -b), (a, b), (-a, -b)])] + ([S(-a, b).L(-a - e, b), S(-a, -b).L(-a - e, -b)] if l else []) + ([S(a, b).L(a + e, b), S(a, -b).L(a + e, -b)] if r else []))(P.nw * 0.48, P.nw * 0.36, P.nw * 0.24)
mk(0x2A1D, lambda P: xform(_joinl(P), 1.1, 1.1, 0, 0), ls="S", rs="S"); mk(0x27D5, lambda P: _joinl(P, True)); mk(0x27D6, lambda P: _joinl(P, False, True)); mk(0x27D7, lambda P: _joinl(P, True, True))
mk(0x2A1E, lambda P: [poly([(-P.nw * 0.46, 0), (P.nw * 0.36, P.nw * 0.52), (P.nw * 0.36, -P.nw * 0.52)])])
_semi_o = lambda P, y: [circle(0, y, _ro(P))]
_semic = lambda P: (lambda c: _shift(c, -_mid(c), 0))(B("semicolon", P))
mk(0x2A1F, lambda P: _semi_o(P, P.nw * 0.34) + _semi_o(P, -P.nw * 0.10) + [S(_ro(P), -P.nw * 0.10).C(_ro(P) * 1.05, -P.nw * 0.36, _ro(P) * 0.3, -P.nw * 0.46, -_ro(P) * 0.5, -P.nw * 0.52)])
mk(0x2A3E, lambda P: xform(_semi_o(P, P.nw * 0.34) + _semi_o(P, -P.nw * 0.10) + [S(_ro(P), -P.nw * 0.10).C(_ro(P) * 1.05, -P.nw * 0.36, _ro(P) * 0.3, -P.nw * 0.46, -_ro(P) * 0.5, -P.nw * 0.52)], 0.86, 0.86, 0, 0), busy=True)
mk(0x2A20, lambda P: (lambda d: [S(-r_(P) + s * d, P.nw * 0.42).L(r_(P) * 0.35 + s * d, 0).L(-r_(P) + s * d, -P.nw * 0.42) for s in (0, 1)])(g_(P) * 1.5), busy=True)
mk(0x2A21, lambda P: [S(0, -P.cap * 0.5).L(0, P.cap * 0.5).L(P.nw * 0.34, P.cap * 0.20)], ls="S")

# ================================================================ plus, minus, times with extras
RO = lambda P: [circle(0, 0, max(P.nw * 0.10, P.w + 12))]
PB = lambda P: PL(P, 0.80); MB = lambda P: MU(P, 0.62)
STL = lambda P: tl(P, 0, 0.75)
rm(0x2A22, RO, PB, w=0.88); rm(0x2A23, CARET, PB, w=0.94); rm(0x2A24, STL, PB, w=0.94); rm(0x2A25, PB, DT, w=0.94); rm(0x2A26, PB, STL, w=0.94)
mk(0x2A27, lambda P: PL(P, 0.95) + (lambda t: _shift(t, r_(P) * 0.75 + P.w - _bounds(t)[0], -r_(P) * 0.95 - _bounds(t)[1] - P.nw * 0.05))(xform(B("two", P), 0.40, 0.40, 0, 0)), busy=True, w=0.88)
mk(0x2A28, lambda P: PL(P, 0.95) + (lambda a, x, y: filled_poly(P, [(x - a, y), (x + a, y), (x, y + a * 1.7)]))(P.nw * 0.10, r_(P) * 0.95 + P.nw * 0.10, -r_(P) * 1.15), busy=True)
rm(0x2A29, lambda P: (lambda c: _shift(c, -_mid(c), 0))(xform(B("comma", P), 0.85, 0.85, 0, 0)), bar, w=1.0); rm(0x2A2A, bar, DT, w=1.0)
_diag = lambda s: (lambda P: bar(P) + [sdot(P, -r_(P) * 0.75, s * dg(P) * 1.15), sdot(P, r_(P) * 0.75, -s * dg(P) * 1.15)])
mk(0x2A2B, _diag(1)); mk(0x2A2C, _diag(-1))
_semir = lambda P, f: [arc(0, 0, OR(P), OR(P), 90, 270)] + f(P)
both(0x2A2D, lambda P: _semir(P, lambda P: [S(-OR(P), 0).L(OR(P) * 0.75, 0), S(0, OR(P) * 0.62).L(0, -OR(P) * 0.62)])); both(0x2A34, lambda P: _semir(P, lambda P: _shift(_x(OR(P) * 0.36), OR(P) * 0.10)))
mk(0x2A2F, lambda P: _x(r_(P) * 0.66)); rm(0x2A30, DT, MB, w=1.0); rm(0x2A31, MB, lambda P: bar(P, 0.75), w=1.0)
mk(0x2A32, lambda P: _x(r_(P) * 0.86) + [S(-r_(P) * 0.86, -r_(P) * 0.86).L(r_(P) * 0.86, -r_(P) * 0.86)]); mk(0x2A33, lambda P: rot([S(d * g_(P) / 2, r_(P) * 1.15).L(d * g_(P) / 2, -r_(P) * 1.15) for d in (1, -1)] + [S(r_(P) * 1.15, d * g_(P) / 2).L(-r_(P) * 1.15, d * g_(P) / 2) for d in (1, -1)], 45), busy=True)
rm(0x2A36, CARET, lambda P: [circle(0, 0, OR(P) * 0.92)] + _x(OR(P) * 0.92 * 0.707), w=0.88)
mk(0x2A37, lambda P: [circle(0, 0, OR(P) * 1.45), circle(0, 0, OR(P) * 1.45 - g_(P))] + _x((OR(P) * 1.45 - g_(P)) * 0.707), ls="R", rs="R", busy=True, w=0.84)
mk(0x2A38, lambda P: [circle(0, 0, OR(P)), S(-OR(P) * 0.50, 0).L(OR(P) * 0.50, 0)] + [Dot(0, s * OR(P) * 0.46, min(pr(P) * 0.62, 38)) for s in (1, -1)], ls="R", rs="R", busy=True, w=0.80)
_tr = lambda P, k=1.0: (lambda a: [poly([(-a, -a * 0.75), (a, -a * 0.75), (0, a * 1.0)])])(P.nw * 0.58 * k)
_ty = lambda P: -P.nw * 0.58 * 0.22
for _uv, _f in {0x2A39: lambda P: [S(-P.nw * 0.17, 0).L(P.nw * 0.17, 0), S(0, -P.nw * 0.17).L(0, P.nw * 0.17)], 0x2A3A: lambda P: [S(-P.nw * 0.17, 0).L(P.nw * 0.17, 0)], 0x2A3B: lambda P: _x(P.nw * 0.12)}.items():
    mk(_uv, lambda P, f=_f: _tr(P) + _shift(f(P), 0, _ty(P)), ls="D", rs="D", busy=True, w=0.84)
_ip = lambda P: [S(-r_(P) * 0.8, 0).L(r_(P) * 0.8, 0).L(r_(P) * 0.8, P.nw * 0.36)]
both(0x2A3C, centred(_ip), busy=False); add(0x2A3F, lambda P: turn(B(0x3A0, over(P, cap=P.xh)), P.xh), "S", "S")

# ---- cups, caps, wedges
CU = lambda P, k=1.0: cup(P, 0, False, 0.92 * k, 0.95 * k); CA = lambda P, k=1.0: cup(P, 0, True, 0.92 * k, 0.95 * k)
_CUw = lambda P, d=False: cup(P, 0, d, 1.15, 1.1)
mk(0x2A40, lambda P: _CUw(P, True) + [dot(P, 0, -r_(P) * 0.12)], ls="S", rs="S"); mk(0x2A41, lambda P: _CUw(P) + [S(-r_(P) * 0.42, r_(P) * 0.12).L(r_(P) * 0.42, r_(P) * 0.12)], ls="S", rs="S", busy=True)
rm(0x2A42, bar, CU, w=1.0); rm(0x2A43, bar, CA, w=1.0)
_v = lambda P, a, h, up=False: [S(-a, h if not up else -h).L(0, -h if not up else h).L(a, h if not up else -h)]
mk(0x2A44, lambda P: _CUw(P, True) + _shift(_v(P, r_(P) * 0.42, r_(P) * 0.40, True), 0, -r_(P) * 0.35), ls="S", rs="S", busy=True, w=0.88); mk(0x2A45, lambda P: _CUw(P) + _shift(_v(P, r_(P) * 0.42, r_(P) * 0.40), 0, r_(P) * 0.35), ls="S", rs="S", busy=True, w=0.88)
CUs = lambda P: cup(P, 0, False, 0.8, 0.55); CAs = lambda P: cup(P, 0, True, 0.8, 0.55)
SHB = lambda P: bar(P, 0.8)
rm(0x2A46, CUs, CAs); rm(0x2A47, CAs, CUs); rm(0x2A48, CUs, SHB, CAs); rm(0x2A49, CAs, SHB, CUs)
_twocup = lambda P: (lambda a: [S(-2 * a, a).L(-2 * a, 0).arc(-a, 0, a, a, 180, 360).L(0, a), S(0, a).L(0, 0).arc(a, 0, a, a, 180, 360).L(2 * a, a)])(r_(P) * 0.72)
mk(0x2A4A, _twocup, ls="S", rs="S"); mk(0x2A4B, lambda P: flipy(_twocup(P), 0), ls="S", rs="S")
_serif = lambda P: cup(P, 0, False, 0.95, 0.95) + [S(-r_(P) * 1.35, r_(P) * 0.95).L(r_(P) * 1.35, r_(P) * 0.95)]
mk(0x2A4C, _serif); mk(0x2A4D, lambda P: flipy(_serif(P), 0))
_dsq = lambda P: (lambda a: [S(-a + d, -a).L(-a + d, a - d).L(a - d, a - d).L(a - d, -a) for d in (0, g_(P))])(max(r_(P) * 1.2, g_(P) * 1.6))
mk(0x2A4E, _dsq, ls="S", rs="S", busy=True); mk(0x2A4F, lambda P: flipy(_dsq(P), 0), ls="S", rs="S", busy=True)
mk(0x2A50, lambda P: xform(_serif(P), 1.25, 1.25, 0, 0) + _shift(_x(r_(P) * 0.34), 0, r_(P) * 0.22), busy=True, w=0.80)
WE = lambda P, up=True, k=0.92: _v(P, r_(P) * k, r_(P) * k, up)
AN = lambda P: WE(P); VE = lambda P: WE(P, False); ANs = lambda P: WE(P, True, 0.72); VEs = lambda P: WE(P, False, 0.72)
rm(0x2A51, DT, AN, w=1.0); rm(0x2A52, DT, VE, w=1.0)
_dand = lambda P: (lambda a, h, d: [S(-a, -h).L(0, h).L(a, -h), S(-a + d * 1.15, -h).L(0, h - d * 2.1).L(a - d * 1.15, -h)])(r_(P) * 1.5, r_(P) * 1.35, g_(P))
mk(0x2A53, _dand, busy=True); mk(0x2A54, lambda P: flipy(_dand(P), 0), busy=True)
_iand = lambda P: (lambda a: [S(-a + s * a * 0.45, -a).L(s * a * 0.45, a).L(a + s * a * 0.45, -a) for s in (1, -1)])(r_(P) * 0.95)
mk(0x2A55, _iand, busy=True); mk(0x2A56, lambda P: flipy(_iand(P), 0), busy=True)
_slor = lambda P: [S(-r_(P), r_(P) * 1.1).L(-r_(P), -r_(P) * 1.1).L(r_(P), r_(P) * 1.1)]
mk(0x2A57, _slor); mk(0x2A58, lambda P: rot(_slor(P), 180))
mk(0x2A59, lambda P: (lambda a, h: [S(-a, h).L(a * 0.33, -h).L(a, -h * 0.0)][:0] + [S(-a, h).L(-a * 0.33, -h).L(a * 0.33, h), S(-a * 0.33, -h * 1.0).L(a * 0.33, h).L(a, -h)])(r_(P) * 1.5, r_(P) * 0.95), busy=True)
mk(0x2A5A, lambda P: AN(P) + [S(0, r_(P) * 0.92).L(0, -r_(P) * 0.92)]); mk(0x2A5B, lambda P: VE(P) + [S(0, r_(P) * 0.92).L(0, -r_(P) * 0.92)])
mk(0x2A5C, lambda P: AN(P) + [S(-r_(P), -r_(P) * 0.12).L(r_(P), -r_(P) * 0.12)], busy=True); mk(0x2A5D, lambda P: VE(P) + [S(-r_(P), r_(P) * 0.12).L(r_(P), r_(P) * 0.12)], busy=True)
rm(0x2A5E, bar, bar, ANs); rm(0x2A5F, AN, bar, w=1.0); rm(0x2A60, ANs, bar, bar); rm(0x2A61, lambda P: WE(P, False, 0.50), bar, w=1.0); rm(0x2A62, bar, bar, VEs); rm(0x2A63, VEs, bar, bar)
both(0x2A64, lambda P: xform(tri(P, 0, False, 1.05), 1.3, 1.1, 0, 0) + [S(-r_(P) * 1.3, 0).L(r_(P) * 1.3, 0)])

# ================================================================ Miscellaneous Mathematical Symbols-A
_L = lambda P: [S(0, P.xh * 0.86).L(0, P.w).L(P.nw * 0.86, P.w)]
add(0x27C0, lambda P: _L(P) + [S(0, P.w).L(P.nw * 0.62, P.xh * 0.72)], cap=CAP)
mk(0x27C1, lambda P: _tr(P, 1.15) + _shift(xform(_tr(P), 0.36, 0.36, 0, 0), 0, _ty(P) * 0.9), ls="D", rs="D", busy=True, w=0.88)
add(0x27C2, lambda P: [S(0, P.w).L(P.nw * 0.86, P.w), S(P.nw * 0.43, P.w).L(P.nw * 0.43, P.xh)])
both(0x27C3, lambda P: subset(P, 0, False, 1.0, 1.15) + [circle(r_(P) * 0.55, 0, max(P.nw * 0.10, P.w + 12))], w=0.88)
_bag = lambda P: (lambda t, b, w: [S(w, t * 0.86).C(w * 0.9, t * 1.02, 0, t * 1.02, 0, t * 0.72).C(0, t * 0.42, w * 0.95, (t + b) * 0.62, w * 0.62, (t + b) * 0.30).C(w * 0.45, (t + b) * 0.10, w * 0.05, b * 0.35, w * 0.05, b * 0.62).C(w * 0.05, b * 1.0, w * 0.8, b * 1.05, w, b * 0.70)])(P.asc, P.desc * 0.7, P.nw * 0.40)
add(0x27C5, _bag); add(0x27C6, lambda P: rev(_bag(P)))
mk(0x27C7, lambda P: _v(P, r_(P) * 1.1, r_(P) * 1.1) + [dot(P, 0, r_(P) * 0.72)], busy=True); mk(0x27D1, lambda P: _v(P, r_(P) * 1.1, r_(P) * 1.1, True) + [dot(P, 0, -r_(P) * 0.72)], busy=True)
_subsl = lambda P: subset(P) + [S(-r_(P) - g_(P) * 1.25 - P.nw * 0.26, P.cap * 0.42).L(-r_(P) - g_(P) * 0.95 + P.nw * 0.02, -P.cap * 0.42)]
mk(0x27C8, _subsl); mk(0x27C9, lambda P: mirror_x(_subsl(P), 0))
mk(0x27CA, lambda P: [S(0, P.cap * 0.45).L(0, -P.cap * 0.45), S(-P.nw * 0.28, 0).L(P.nw * 0.28, 0)])
mk(0x27CB, lambda P: [S(-P.nw * 0.5, -P.nw * 0.5).L(P.nw * 0.5, P.nw * 0.5)]); mk(0x27CD, lambda P: [S(-P.nw * 0.5, P.nw * 0.5).L(P.nw * 0.5, -P.nw * 0.5)])
add(0x27CC, lambda P: [S(0, P.desc * 0.4).C(P.nw * 0.24, P.cap * 0.1, P.nw * 0.24, P.cap * 0.7, 0, P.cap).L(P.nw * 1.05, P.cap)])
_sq = lambda P, k=1.0: (lambda a: [poly([(-a, -a), (a, -a), (a, a), (-a, a)])])(SQ(P) * k)
mk(0x27CE, lambda P: _sq(P, 1.1) + _v(P, SQ(P) * 0.52, SQ(P) * 0.50, True), ls="S", rs="S", busy=True, w=0.88); mk(0x27CF, lambda P: _sq(P, 1.1) + _v(P, SQ(P) * 0.52, SQ(P) * 0.50), ls="S", rs="S", busy=True, w=0.88)
_dia = lambda P, r, k=1.0: [poly([(-r * k, 0), (0, r), (r * k, 0), (0, -r)])]
mk(0x27D0, lambda P: _dia(P, P.nw * 0.52) + [dot(P, 0, 0)]); mk(0x27D2, lambda P: rot(elem(P), 90), ls="S", rs="S")
add(0x27D3, lambda P: rev(_L(P)) + [Dot(P.nw * 0.34, P.xh * 0.52, min(pr(P), 58))]); add(0x27D4, lambda P: rot(rev(_L(P)), 180, P.nw * 0.43, P.xh * 0.5) + [Dot(P.nw * 0.52, P.xh * 0.46, min(pr(P), 58))])
_ltk = lambda P, up: (lambda t, b, a: [S(0, b if up else t).L(2 * a, b if up else t), S(a, t).L(a, b)])(P.cap * 1.05, P.desc * 0.3, P.nw * 0.62)
add(0x27D8, lambda P: _ltk(P, True)); add(0x27D9, lambda P: _ltk(P, False))
_lrt = lambda P, h: [S(s * g_(P) / 2, P.cap * 0.42).L(s * g_(P) / 2, -P.cap * 0.42) for s in (1, -1)] + [S(s * g_(P) / 2, (i - (h - 1) / 2) * g_(P)).L(s * (g_(P) / 2 + P.nw * 0.46), (i - (h - 1) / 2) * g_(P)) for s in (1, -1) for i in range(h)]
mk(0x27DA, lambda P: _lrt(P, 2), busy=True); mk(0x27DB, lambda P: [S(0, P.cap * 0.42).L(0, -P.cap * 0.42), S(-P.nw * 0.52, 0).L(P.nw * 0.52, 0)][:0] + _lrt(P, 1), busy=True)
mk(0x27DC, lambda P: (lambda q, a: [circle(-a, 0, q), S(-a + q, 0).L(a, 0)])(_ro(P), P.nw * 0.44)); mk(0x27DD, lambda P: [S(0, P.nw * 0.40).L(0, -P.nw * 0.40), S(0, 0).L(P.nw * 1.25, 0)], ls="S"); mk(0x27DE, lambda P: [S(0, P.nw * 0.40).L(0, -P.nw * 0.40), S(0, 0).L(-P.nw * 1.25, 0)], rs="S")
mk(0x27E0, lambda P: _dia(P, P.cap * 0.44, 0.62) + [S(-P.cap * 0.27, 0).L(P.cap * 0.27, 0)])


def _concave(P, r):
    q = 0.30; s = S(r, 0)
    for (a, b), (c, d) in (((1, 0), (0, 1)), ((0, 1), (-1, 0)), ((-1, 0), (0, -1)), ((0, -1), (1, 0))):
        m = lambda u, v: (r * (u * 0.42 + v * 0.10))
        s.C(m(a, c), m(b, d), m(c, a), m(d, b), r * c, r * d)
    s.p.close()
    return [s]


mk(0x27E1, lambda P: _concave(P, P.nw * 0.60)); mk(0x27E2, lambda P: _concave(P, P.nw * 0.56) + [S(-P.nw * 0.56, 0).L(-P.nw * 0.86, 0)]); mk(0x27E3, lambda P: _concave(P, P.nw * 0.56) + [S(P.nw * 0.56, 0).L(P.nw * 0.86, 0)])
mk(0x27E4, lambda P: _sq(P, 1.05) + [S(-SQ(P) * 1.05, 0).L(-SQ(P) * 1.65, 0)]); mk(0x27E5, lambda P: _sq(P, 1.05) + [S(SQ(P) * 1.05, 0).L(SQ(P) * 1.65, 0)])

# ---- brackets: as tall as the font's own parentheses
_tb = lambda P: (lambda b: (b[3], b[1]))(_bounds(B("parenleft", P)))


def bracket(uv, fn, uv2=None, ls="O", rs="O", **kw):
    """A left bracket and its mirror image."""
    add(uv, fn, ls, rs, **kw)
    add(uv2 or uv + 1, lambda P: rev(fn(P)), rs, ls, **kw)


def _ang(P, n=1):
    t, b = _tb(P); w = P.nw * 0.34
    return [S(w + i * gap(P) * 1.10, t).L(i * gap(P) * 1.10, (t + b) / 2).L(w + i * gap(P) * 1.10, b) for i in range(n)]


bracket(0x27E8, _ang); bracket(0x27EA, lambda P: _ang(P, 2), busy=True); SHARE.update({0x2329: "uni27E8", 0x232A: "uni27E9"})
_tort = lambda P, x=0.0, w=0.24: (lambda t, b, a: [S(x + a, t).L(x, t - a).L(x, b + a).L(x + a, b)])(*_tb(P), P.nw * w)
bracket(0x27EC, lambda P: _tort(P) + [S(P.nw * 0.24, _tb(P)[0]).L(P.nw * 0.24, _tb(P)[1])] if False else (lambda t, b, a, d: [S(a + d, t).L(a, t).L(0, t - a).L(0, b + a).L(a, b).L(a + d, b), S(a * 0.25 + g_(P), t).L(a * 0.25 + g_(P), b)])(*_tb(P), P.nw * 0.20, g_(P)), busy=True)
_flat = lambda P: (lambda t, b, a: [S(a, t).C(a * 0.15, t - a * 0.9, 0, t - a * 1.5, 0, t - a * 2.2).L(0, b + a * 2.2).C(0, b + a * 1.5, a * 0.15, b + a * 0.9, a, b)])(*_tb(P), P.nw * 0.24)
bracket(0x27EE, _flat)
add(0x2980, lambda P: [S(i * g_(P) * 1.1, _tb(P)[0]).L(i * g_(P) * 1.1, _tb(P)[1]) for i in range(3)], "S", "S", busy=True)
mk(0x2981, lambda P: [Dot(0, 0, P.nw * 0.22)], ls="R", rs="R"); mk(0x2982, lambda P: [circle(0, s * P.nw * 0.30, _ro(P)) for s in (1, -1)])
_wbr = lambda P: (lambda t, b, w, c, m: [S(w, t).C(w * 0.42, t, w * 0.42, t - w * 0.4, w * 0.42, t - w * 0.9).L(w * 0.42, c + m).C(w * 0.42, c + m * 0.4, w * 0.25, c, 0, c)
                                      .C(w * 0.25, c, w * 0.42, c - m * 0.4, w * 0.42, c - m).L(w * 0.42, b + w * 0.9).C(w * 0.42, b + w * 0.4, w * 0.42, b, w, b), S(w * 0.42 + g_(P), t).L(w * 0.42 + g_(P), b)])(*_tb(P), P.nw * 0.62, sum(_tb(P)) / 2, P.nw * 0.30)
bracket(0x2983, _wbr, busy=True)
_mo = lambda P, d, e=0.0: (lambda t, b: S(d, t - e).C(-d * 0.33, t * 0.62 + b * 0.38, -d * 0.33, t * 0.38 + b * 0.62, d, b + e))(*_tb(P))
bracket(0x2985, lambda P: (lambda w, k: [_mo(P, w), S(w + k, _tb(P)[0]).L(w, _tb(P)[0]), S(w + k, _tb(P)[1]).L(w, _tb(P)[1])] + [S(w + k, _tb(P)[0]).C(w * 0.1 + k, _tb(P)[0] * 0.62 + _tb(P)[1] * 0.38, w * 0.1 + k, _tb(P)[0] * 0.38 + _tb(P)[1] * 0.62, w + k, _tb(P)[1])])(P.nw * 0.30, g_(P)), busy=True)
bracket(0x2987, lambda P: (lambda w: [_mo(P, w), S(w, _tb(P)[0]).L(w, _tb(P)[1])])(P.nw * 0.46), rs="S"); bracket(0x2989, lambda P: (lambda t, b, w: [poly([(w, t), (0, (t + b) / 2), (w, b)])])(*_tb(P), P.nw * 0.42), rs="S")
_br = lambda P, k=0.36: (lambda t, b, w: [S(w, t).L(0, t).L(0, b).L(w, b)])(*_tb(P), P.nw * k)
bracket(0x298B, lambda P: _br(P) + [S(0, _tb(P)[1] - g_(P)).L(P.nw * 0.36, _tb(P)[1] - g_(P))], ls="S")
_tick = lambda P, top: (lambda y, s, q: [S(0, y - s * q * 1.5).L(q * 1.35, y)])(_tb(P)[0] if top else _tb(P)[1], 1 if top else -1, P.nw * 0.36)
add(0x298D, lambda P: _br(P, 0.62) + _tick(P, True), "S", "O", busy=True); add(0x298F, lambda P: _br(P, 0.62) + _tick(P, False), "S", "O", busy=True)
add(0x298E, lambda P: rev(_br(P, 0.62) + _tick(P, False)), "O", "S", busy=True); add(0x2990, lambda P: rev(_br(P, 0.62) + _tick(P, True)), "O", "S", busy=True)
bracket(0x2991, lambda P: _ang(P) + [Dot(P.nw * 0.36, sum(_tb(P)) / 2, min(pr(P) * 0.85, 52))])
_arcang = lambda P: (lambda t, b, w: [S(w, t).L(0, (t + b) / 2).L(w, b), arc(w * 1.02, (t + b) / 2, w * 0.56, (t - b) * 0.30, 90, 270)])(*_tb(P), P.nw * 0.62)
bracket(0x2993, _arcang, busy=True); bracket(0x2995, lambda P: (lambda t, b, w, c: [S(0, t).L(w, c).L(0, b)] + [arc(w * (0.70 + 0.0) + i * g_(P) * 1.05 - g_(P) * 0.2, c, w * 0.60, (t - b) * 0.44, 110, 250) for i in (0, 1)])(*_tb(P), P.nw * 0.66, sum(_tb(P)) / 2), busy=True, w=0.88)
bracket(0x2997, lambda P: (lambda t, b, a: filled_poly(P, [(a, t), (0, t - a), (0, b + a), (a, b)]))(*_tb(P), P.nw * 0.24))
add(0x2999, lambda P: (lambda t, b: [Dot(0, b + (t - b) * i / 5, min(pr(P) * 0.8, 46)) for i in range(6)])(*_tb(P)), "S", "S")


def _zig(P, x=0.0, n=3, w=0.13):
    t, b = _tb(P); d = (t - b) / (2 * n); s = S(x, t)
    for i in range(2 * n):
        s.L(x + (P.nw * w if i % 2 == 0 else 0), t - d * (i + 1))
    return s


add(0x299A, lambda P: [_zig(P, 0, 4, 0.20)])
bracket(0x29D8, lambda P: [_zig(P, 0, 3, 0.22)]); bracket(0x29DA, lambda P: [_zig(P, 0, 3, 0.22), _zig(P, g_(P) * 1.35, 3, 0.22)], busy=True)
_curv = lambda P: (lambda t, b, w: [S(w, t).C(w * 0.7, (t * 0.7 + b * 0.3), w * 0.35, (t * 0.55 + b * 0.45), 0, (t + b) / 2).C(w * 0.35, (t * 0.45 + b * 0.55), w * 0.7, (t * 0.3 + b * 0.7), w, b)])(*_tb(P), P.nw * 0.42)
bracket(0x29FC, _curv)

# ================================================================ Miscellaneous Mathematical Symbols-B: angles
_A = lambda P: [S(P.nw * 0.80, P.xh * 0.96).L(0, P.w).L(P.nw * 0.96, P.w)]
_mk0 = lambda P, st: _shift(st, 0, P.w - _bounds(st)[1])
add(0x299B, lambda P: rev(_A(P) + [arc(0, P.w, P.nw * 0.62, P.nw * 0.62, -14, 62)]), cap=CAP)
_LB = lambda P: [S(0, P.xh).L(0, P.w).L(P.nw * 0.92, P.w)]
add(0x299C, lambda P: _LB(P) + [S(P.nw * 0.36, P.w).L(P.nw * 0.36, P.w + P.nw * 0.36).L(0, P.w + P.nw * 0.36)], cap=CAP)
add(0x299D, lambda P: _LB(P) + [arc(0, P.w, P.nw * 0.62, P.nw * 0.62, 90, 0), Dot(P.nw * 0.30, P.w + P.nw * 0.28, min(pr(P) * 0.7, 40))], busy=True)
add(0x299E, lambda P: [S(P.nw * 0.86, P.xh * 1.05).L(0, P.w).L(P.nw * 1.25, P.w)] + (lambda s: _shift(s, P.nw * 0.96 - _mid(s), P.w + gap(P) - _bounds(s)[1]))(xform(B("s", P), 0.46, 0.46, 0, 0)), busy=True, w=0.84)
add(0x299F, lambda P: [S(P.nw * 0.92, P.xh * 0.60).L(0, P.w).L(P.nw * 0.96, P.w)])
_sph = lambda P: [S(P.nw * 0.92, P.xh * 0.88).L(0, P.xh * 0.44).L(P.nw * 0.92, 0), arc(0, P.xh * 0.44, P.nw * 0.62, P.nw * 0.62, -44, 44)]
add(0x29A0, lambda P: rev(_sph(P)), cap=CAP); add(0x29A1, lambda P: _shift(rot(_sph(P), 90, 0, P.xh * 0.44), P.nw * 0.5, -P.xh * 0.30), cap=CAP)
add(0x29A2, lambda P: rot(_A(P), 180, P.nw * 0.48, P.xh * 0.5)); add(0x29A3, lambda P: rev(_A(P)))
_Au = lambda P: _shift(_A(P), 0, 0) + [S(0, P.w - gap(P)).L(P.nw * 0.96, P.w - gap(P))]
add(0x29A4, _Au); add(0x29A5, lambda P: rev(_Au(P)))
add(0x29A6, lambda P: [S(0, P.xh * 0.42).L(P.nw * 0.34, P.xh * 0.12).L(P.nw * 1.0, P.xh * 0.12)]); add(0x29A7, lambda P: [S(0, P.xh * 0.12).L(P.nw * 0.34, P.xh * 0.42).L(P.nw * 1.0, P.xh * 0.42)])


def _mang(P):
    """Measured angle whose open arm ends in an arrow: arm up and to the right, base below."""
    a = P.nw * 0.86; q = P.nw * 0.30
    return [S(-a * 0.30, 0).L(a * 1.12, 0), S(0, 0).L(a, a), S(a - q * 1.0, a).L(a, a).L(a, a - q * 1.0), arc(0, 0, a * 0.72, a * 0.72, -18, 62)]


for _i in range(8):
    def _f(P, i=_i):
        st = _mang(P)
        if i >= 4:
            st = mirror_x(rot(st, 90), 0)                             # base upright, arm still up and right
        if i % 2:
            st = mirror_x(st, 0)
        if i % 4 >= 2:
            st = flipy(st, 0)
        b = _bounds(st)
        return _shift(st, -b[0], P.w - b[1])
    add(0x29A8 + _i, _f, busy=True)

# ---- circles
_no = lambda P, k=1.0: (lambda r: [circle(0, 0, r), S(-r * 0.98, -r * 1.05).L(r * 0.98, r * 1.05)])(P.nw * 0.50 * k)
mk(0x29B0, lambda P: mirror_x(_no(P, 1.1), 0)); mk(0x29B1, lambda P: _no(P) + [S(-P.nw * 0.36, P.nw * 0.525 + gap(P)).L(P.nw * 0.36, P.nw * 0.525 + gap(P))])
mk(0x29B2, lambda P: _no(P) + [circle(0, P.nw * 0.50 + gap(P) + _ro(P) * 0.8, _ro(P) * 0.8)], busy=True)
_harr = lambda P, y: [S(-P.nw * 0.38, y).L(P.nw * 0.38, y), S(P.nw * 0.22, y + P.nw * 0.13).L(P.nw * 0.38, y).L(P.nw * 0.22, y - P.nw * 0.13)]
mk(0x29B3, lambda P: _no(P, 0.95) + _harr(P, P.nw * 0.50 + gapb(P) + P.nw * 0.10), busy=True, w=0.88); mk(0x29B4, lambda P: _no(P, 0.95) + mirror_x(_harr(P, P.nw * 0.50 + gapb(P) + P.nw * 0.10), 0), busy=True, w=0.88)


def cir(uv, fn, w=None, **kw):
    mk(uv, lambda P: [circle(0, 0, OR(P) * 1.06)] + fn(P, OR(P) * 1.06), ls="R", rs="R", busy=True, w=w, **kw)


cir(0x29B5, lambda P, r: [S(-r * 1.32, 0).L(r * 1.32, 0)]); cir(0x29B6, lambda P, r: [S(0, r).L(0, -r)]); cir(0x29B7, lambda P, r: [S(s * g_(P) / 2, r * 0.46).L(s * g_(P) / 2, -r * 0.46) for s in (1, -1)], 0.88)
cir(0x29B8, lambda P, r: [S(-r * 0.707, r * 0.707).L(r * 0.707, -r * 0.707)]); cir(0x29B9, lambda P, r: [S(-r * 0.46, -r * 0.34).L(r * 0.46, -r * 0.34), S(0, -r * 0.34).L(0, r * 0.50)], 0.90)
cir(0x29BA, lambda P, r: [S(-r, 0).L(r, 0), S(0, 0).L(0, r)]); cir(0x29BB, lambda P, r: _x(r * 0.96)); cir(0x29BC, lambda P, r: [S(-r * 0.40, -r * 0.40).L(r * 0.40, r * 0.40)] + [Dot(-s * r * 0.36, s * r * 0.36, min(pr(P) * 0.62, 38)) for s in (1, -1)], 0.84)
cir(0x29BD, lambda P, r: [S(0, -r * 1.3).L(0, r * 1.42), S(-r * 0.36, r * 1.12).L(0, r * 1.46).L(r * 0.36, r * 1.12)]); cir(0x29BE, lambda P, r: [circle(0, 0, r - g_(P))]); cir(0x29BF, lambda P, r: [Dot(0, 0, r - g_(P) + P.w * 0.35)])
cir(0x29C0, lambda P, r: [S(r * 0.38, r * 0.44).L(-r * 0.44, 0).L(r * 0.38, -r * 0.44)], 0.88); cir(0x29C1, lambda P, r: [S(-r * 0.38, r * 0.44).L(r * 0.44, 0).L(-r * 0.38, -r * 0.44)], 0.88)
cir(0x29C2, lambda P, r: [circle(r + g_(P) + _ro(P) * 0.85, 0, _ro(P) * 0.85)]); cir(0x29C3, lambda P, r: [S(r * 0.96, s * g_(P) / 2).L(r * 1.55, s * g_(P) / 2) for s in (1, -1)])

# ---- squares and triangles
for _uv, _f in {0x29C4: lambda P, a: [S(-a, -a).L(a, a)], 0x29C5: lambda P, a: [S(-a, a).L(a, -a)], 0x29C6: lambda P, a: xform(STAR(P), 1.35, 1.35, 0, 0), 0x29C7: lambda P, a: [circle(0, 0, max(a * 0.42, P.w + 16))],
                0x29C8: lambda P, a: (lambda q: [poly([(-q, -q), (q, -q), (q, q), (-q, q)])])(a - g_(P))}.items():
    mk(_uv, lambda P, f=_f: _sq(P, 1.1) + f(P, SQ(P) * 1.1), ls="S", rs="S", busy=True, w=0.88)
mk(0x29CA, centred(lambda P: _tr(P) + [dot(P, 0, P.nw * 0.58 + dg(P) * 1.35)])); mk(0x29CB, centred(lambda P: _tr(P) + [S(-P.nw * 0.58, -P.nw * 0.435 - gap(P)).L(P.nw * 0.58, -P.nw * 0.435 - gap(P))]))
mk(0x29CC, lambda P: _tr(P, 1.15) + (lambda s: _shift(s, -_mid(s), -P.nw * 0.24 - _mid_y(s)))(xform(B("s", P), 0.40, 0.40, 0, 0)), busy=True, w=0.80)
mk(0x29CD, lambda P: _tr(P) + [S(-P.nw * 0.82, -P.nw * 0.435).L(P.nw * 0.82, -P.nw * 0.435)])
rm(0x29CE, lambda P: tri(P, 0, True, 0.62), lambda P: tri(P, 0, False, 0.62), w=0.88)
mk(0x29CF, lambda P: tri(P, 0, False, 0.95) + [S(r_(P) + gap(P), r_(P) * 0.95).L(r_(P) + gap(P), -r_(P) * 0.95)], rs="S"); mk(0x29D0, lambda P: tri(P, 0, True, 0.95) + [S(-r_(P) - gap(P), r_(P) * 0.95).L(-r_(P) - gap(P), -r_(P) * 0.95)], ls="S")
_BW = lambda P: (P.nw * 0.48, P.nw * 0.36)
_half = lambda P, s, fill: (lambda a, b: filled_poly(P, [(s * a, b), (0, 0), (s * a, -b)]) if fill else [poly([(s * a, b), (0, 0), (s * a, -b)])])(*_BW(P))
_open = lambda P, s: (lambda a, b: [S(s * a, b).L(0, 0).L(s * a, -b)])(*_BW(P))
mk(0x29D1, lambda P: _half(P, -1, True) + _half(P, 1, False), cap=CAP); mk(0x29D2, lambda P: _half(P, -1, False) + _half(P, 1, True), cap=CAP); mk(0x29D3, lambda P: _half(P, -1, True) + _half(P, 1, True))
mk(0x29D4, lambda P: _half(P, -1, True) + _open(P, 1)); mk(0x29D5, lambda P: _open(P, -1) + _half(P, 1, True))
mk(0x29D6, lambda P: rot(_half(P, -1, False) + _half(P, 1, False), 90)); mk(0x29D7, lambda P: rot(_half(P, -1, True) + _half(P, 1, True), 90))
_inf = lambda P: (lambda a, b: [S(0, 0).C(-a * 0.35, -b * 1.35, -a, -b, -a, 0).C(-a, b, -a * 0.35, b * 1.35, 0, 0).C(a * 0.35, -b * 1.35, a, -b, a, 0).C(a, b, a * 0.35, b * 1.35, 0, 0)])(P.nw * 0.60, P.xh * 0.26)
mk(0x29DC, lambda P: (lambda a, b: [S(0, 0).C(-a * 0.35, -b * 1.35, -a, -b, -a, 0).C(-a, b, -a * 0.35, b * 1.35, 0, 0).C(a * 0.35, -b * 1.35, a, -b, a, 0)])(P.nw * 0.60, P.xh * 0.26))
mk(0x29DD, lambda P: _inf(P) + [arc(0, P.xh * 0.26 + gapb(P) * 0.9, P.nw * 0.50, P.xh * 0.18, 180, 0)], busy=True); mk(0x29DE, lambda P: _inf(P) + [S(0, P.nw * 0.46).L(0, -P.nw * 0.46)], busy=True)
mk(0x29DF, lambda P: (lambda q, a: [circle(-a, 0, q), circle(a, 0, q), S(-a + q, 0).L(a - q, 0)])(_ro(P), P.nw * 0.46))
mk(0x29E0, lambda P: _sq(P) + [S(-SQ(P) + P.nw * 0.14, -SQ(P) - g_(P)).L(SQ(P) + g_(P), -SQ(P) - g_(P)).L(SQ(P) + g_(P), SQ(P) - P.nw * 0.14)], ls="S", rs="S", busy=True)
rm(0x29E1, lambda P: [poly([(-r_(P), 0), (r_(P), 0), (r_(P), r_(P) * 1.1)])], bar, w=1.0)
mk(0x29E2, lambda P: (lambda a: [S(-a, a * 0.7).L(-a, -a * 0.7).L(a, -a * 0.7).L(a, a * 0.7), S(0, a * 0.7).L(0, -a * 0.7)])(P.nw * 0.62), ls="S", rs="S")
_slp = lambda P, h=1.7: [S(s * g_(P) * 0.62 - P.nw * 0.16, -g_(P) * h).L(s * g_(P) * 0.62 + P.nw * 0.16, g_(P) * h) for s in (1, -1)]
_wbar = lambda P, y: S(-r_(P) * 1.25, y).L(r_(P) * 1.25, y)
_slq = lambda P: [_wbar(P, g_(P) / 2), _wbar(P, -g_(P) / 2)] + _slp(P)
mk(0x29E3, _slq, busy=True); mk(0x29E5, lambda P: [_wbar(P, y * g_(P)) for y in (1, 0, -1)] + _slp(P, 2.0), busy=True); rm(0x29E4, lambda P: tl(P, 0, 1.1), _slq, w=0.80, k=0.8)
mk(0x29E6, lambda P: [S(s * P.nw * 0.62, P.nw * 0.34).L(s * P.nw * 0.62, -P.nw * 0.34) for s in (1, -1)] + [S(-P.nw * 0.62, s * g_(P) / 2).L(P.nw * 0.62, s * g_(P) / 2) for s in (1, -1)], ls="S", rs="S", busy=True)
mk(0x29E7, lambda P: EQ(P) + [S(0, P.nw * 0.46).L(0, -P.nw * 0.46)], busy=True)
_dtri = lambda P, s: (lambda a: [poly([(-a, a * 0.85), (a, a * 0.85), (0, -a * 0.85)])] + filled_poly(P, [(0, a * 0.85), (s * a, a * 0.85), (0, -a * 0.85)]))(P.nw * 0.60)
mk(0x29E8, lambda P: _dtri(P, -1), ls="D", rs="D", cap=CAP); mk(0x29E9, lambda P: _dtri(P, 1), ls="D", rs="D", cap=CAP)
_darr = lambda P, y0, y1: [S(0, y0).L(0, y1), S(-P.nw * 0.20, y1 + P.nw * 0.22).L(0, y1).L(P.nw * 0.20, y1 + P.nw * 0.22)]
_fdia = lambda P, r, k=1.0: filled_poly(P, [(-r * k, 0), (0, r), (r * k, 0), (0, -r)])
mk(0x29EA, centred(lambda P: _fdia(P, P.nw * 0.34) + _darr(P, 0, -P.nw * 0.92)), cap=CAP); mk(0x29EB, lambda P: _fdia(P, P.cap * 0.42, 0.62))
mk(0x29EC, centred(lambda P: [circle(0, 0, P.nw * 0.32)] + _darr(P, -P.nw * 0.32, -P.nw * 0.92)), cap=CAP); mk(0x29ED, centred(lambda P: [Dot(0, 0, P.nw * 0.32 + P.w * 0.8)] + _darr(P, -P.nw * 0.32, -P.nw * 0.92)), cap=CAP)
_err = lambda P, r: [S(0, s * r).L(0, s * P.cap * 0.44) for s in (1, -1)] + [S(-P.nw * 0.24, s * P.cap * 0.44).L(P.nw * 0.24, s * P.cap * 0.44) for s in (1, -1)]
_fsq = lambda P, a: filled_poly(P, [(-a, -a), (a, -a), (a, a), (-a, a)])
for _i, _f in enumerate([lambda P, r: [poly([(-r, -r), (r, -r), (r, r), (-r, r)])], _fsq, lambda P, r: _dia(P, r * 1.15), lambda P, r: _fdia(P, r * 1.15), lambda P, r: [circle(0, 0, r)], lambda P, r: [Dot(0, 0, r + P.w * 0.8)]]):
    mk(0x29EE + _i, lambda P, f=_f, i=_i: f(P, P.nw * 0.30) + _err(P, P.nw * (0.345 if i in (2, 3) else 0.30)), busy=True)
mk(0x29F4, lambda P: _colon(P, -P.nw * 0.72 - dg(P)) + [S(-P.nw * 0.62, 0).L(P.nw * 0.62, 0), S(P.nw * 0.36, P.nw * 0.22).L(P.nw * 0.62, 0).L(P.nw * 0.36, -P.nw * 0.22)], cap=CAP)
mk(0x29F5, lambda P: [S(-P.nw * 0.26, P.cap * 0.42).L(P.nw * 0.26, -P.cap * 0.42)]); mk(0x29F6, centred(lambda P: [S(-P.nw * 0.24, -P.cap * 0.40).L(P.nw * 0.24, P.cap * 0.34), S(-P.nw * 0.30, P.cap * 0.34 + gap(P)).L(P.nw * 0.36, P.cap * 0.34 + gap(P))]))
mk(0x29F7, lambda P: [S(-P.nw * 0.26, P.cap * 0.42).L(P.nw * 0.26, -P.cap * 0.42), S(-P.nw * 0.24, 0).L(P.nw * 0.24, 0)])
add(0x29F8, lambda P: [S(0, P.desc * 0.8).L(P.nw * 0.85, P.cap * 1.12)], "D", "D"); add(0x29F9, lambda P: [S(0, P.cap * 1.12).L(P.nw * 0.85, P.desc * 0.8)], "D", "D")
mk(0x29FA, lambda P: [S(-r_(P) * 1.25, 0).L(r_(P) * 1.25, 0)] + [S(s * g_(P) * 0.62, r_(P) * 0.8).L(s * g_(P) * 0.62, -r_(P) * 0.8) for s in (1, -1)], busy=True)
mk(0x29FB, lambda P: [S(-g_(P) * 2.0, 0).L(g_(P) * 2.0, 0)] + [S(s * g_(P) * 1.1, r_(P) * 0.8).L(s * g_(P) * 1.1, -r_(P) * 0.8) for s in (1, 0, -1)], busy=True)
_wedge = lambda P, a, deg: rot(filled_poly(P, [(P.w * 0.2, 0), (a, P.nw * 0.20), (a, -P.nw * 0.20)]), deg)
mk(0x29FE, lambda P: sum((_wedge(P, P.nw * 0.52, d) for d in (0, 90, 180, 270)), [])); mk(0x29FF, lambda P: _wedge(P, P.nw * 0.52, 0) + _wedge(P, P.nw * 0.52, 180))
