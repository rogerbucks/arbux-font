"""Miscellaneous Technical and the letter-like signs that are not alphabets (Unicode coverage, batch 2).

Bracket and integral pieces, scan lines and dentistry signs are drawn in the grid cell (more_grid.py), so they join up.
The double-struck, script and black-letter signs of the Letterlike block are in more_alphabets.py.
Imported in glyphs.py after more_punctuation.py.
"""
import math
import extras
from accents import name_of, _bounds, _shift
from glyphs import S, Dot, mirror_x, rotate180, pr
from more_grid import CELL, TOP, BOTTOM, LAP, cell
from more_letters import B, SHARE, over, rev, turn
from more_shapes import around, at, dsc, fat, line, out, poly, rect, ring_, shape, union
from more_symbols import add, gap, gapb, mk, rot
from solid import disc, ink
from symbols import arc, circle, xform, _tilde_line
from symbols import poly as spoly

# ================================================================ Letterlike Symbols
def small(P, n, k=0.58, x=0.0, y=0.0):
    st = xform(B(n, P), k, k, 0, 0); a, b, _, _ = _bounds(st)
    return _shift(st, x - a, y)


def care(a, b):
    """a/b: a small letter up left and one down right of a slash."""
    def fn(P):
        up = small(P, a, 0.60, 0, P.cap - 0.60 * P.xh); w = P.nw * 0.52; x = _bounds(up)[2] - w * (0.02 if a == "a" else 0.30)      # the a ends in an upright, so the slash stands further off
        low = small(P, b, 0.60, x + w * 0.62 + P.w, 0)
        return up + [S(x, 0).L(x + w * 1.15, P.cap)] + low
    return fn


add(0x2100, care("a", "c"), busy=True); add(0x2101, care("a", "s"), busy=True); add(0x2105, care("c", "o"), busy=True); add(0x2106, care("c", "u"), busy=True)
_deg = lambda n: (lambda P: (lambda d: d + _shift(B(n, P), _bounds(d)[2] - _bounds(B(n, P))[0] + max(gap(P), P.nw * 0.26)))(B("degree", P)))
add(0x2103, _deg("C"), "O", "R"); add(0x2109, _deg("F"), "O", "O")


def _centre(P):
    c = xform(B("C", P), 0.80, 0.78, 0, P.cap * 0.22); b = _bounds(c); x = (b[0] + b[2]) / 2 + P.nw * 0.05
    return c + [S(x, P.cap * 0.74).L(x, 0).L(x + P.nw * 0.72, 0)]


add(0x2104, _centre, busy=True)
SHARE[0x2107] = name_of(0x190); SHARE[0x2108] = name_of(0x42D); SHARE[0x212A] = "K"; SHARE[0x212B] = "Aring"
add(0x2113, lambda P: [S(0, P.xh * 0.22).C(P.nw * 0.42, P.xh * 0.50, P.nw * 0.62, P.cap * 0.72, P.nw * 0.60, P.cap * 0.86).C(P.nw * 0.58, P.cap * 1.04, P.nw * 0.20, P.cap * 1.0, P.nw * 0.18, P.cap * 0.60)
                      .L(P.nw * 0.18, P.cap * 0.20).C(P.nw * 0.18, -P.cap * 0.05, P.nw * 0.52, -P.cap * 0.03, P.nw * 0.68, P.cap * 0.16)], cap=100)
add(0x2114, lambda P: (lambda l, b: l + _shift(b, max(gap(P), P.nw * 0.36)) + [S(-P.nw * 0.16, P.cap * 0.80).L(max(gap(P), P.nw * 0.36) + P.nw * 0.34, P.cap * 0.80)])([S(0, P.asc).L(0, 0)], [S(0, P.asc).L(0, 0)] + _bowl(P)), busy=True)
_bowl = lambda P: [arc(P.nw * 0.36, P.xh * 0.46, P.nw * 0.36, P.xh * 0.46, 0, 360)]


def _ringed(n, k=0.62):
    def fn(P):
        r = P.cap * 0.54; cy = P.cap * 0.5; st = xform(B(n, P), k, k, 0, 0); b = _bounds(st)
        return [circle(r, cy, r - P.w)] + _shift(st, r - (b[0] + b[2]) / 2 + P.nw * 0.03, cy - (b[1] + b[3]) / 2)
    return fn


add(0x2117, _ringed("P", 0.58), "R", "R", cap=72)
add(0x2118, lambda P: [S(P.nw * 0.20, P.xh * 0.98).L(P.nw * 0.20, P.desc * 0.55).C(P.nw * 0.20, P.desc * 1.02, P.nw * -0.14, P.desc * 1.02, P.nw * -0.14, P.desc * 0.58).C(P.nw * -0.14, P.desc * 0.20, P.nw * 0.04, P.xh * 0.02, P.nw * 0.44, P.xh * 0.16),
                      arc(P.nw * 0.62, P.xh * 0.50, P.nw * 0.42, P.xh * 0.48, 0, 360)], cap=88)
_bx = lambda n, P: _bounds(B(n, P))
add(0x211E, lambda P: (lambda b: B("R", P) + [S(b[2] - P.nw * 0.44, P.desc * 0.55).L(b[2] + P.nw * 0.34, P.cap * 0.22)] + [S(b[2] - P.nw * 0.05, 0).L(b[2] + P.nw * 0.30, P.desc * 0.55)])(_bx("R", P)), "S", "O", cap=92)
add(0x211F, lambda P: (lambda b: B("R", P) + [S((b[0] + b[2]) / 2 - P.nw * 0.12, -P.cap * 0.12).L((b[0] + b[2]) / 2 + P.nw * 0.30, P.cap * 1.12)])(_bx("R", P)), "S", "O", busy=True)
add(0x2123, lambda P: (lambda b: B("V", P) + [S(b[2] - P.nw * 0.62, P.cap * 0.34).L(b[2] + P.nw * 0.22, P.cap * 0.78)])(_bx("V", P)), "D", "D", busy=True)


def raised(word, k=0.42):
    """Small capitals hung from the top, like ™."""
    def fn(P):
        out_, x = [], 0.0
        for c in word:
            st = xform(B(c, P), k * 0.90, k, 0, 0); a, _, b, _ = _bounds(st)
            out_ += _shift(st, x - a, P.cap * (1 - k)); x += b - a + max(gap(P), P.nw * 0.24)
        return out_
    return fn


add(0x2120, raised("SM"), busy=True); add(0x2121, raised("TEL"), "S", "S", busy=True)
add(0x213B, lambda P: (lambda f: f + _shift(raised("AX", 0.62)(P), _bounds(f)[2] + P.nw * 0.02 + P.W * 0.3, -P.cap * 0.38))(B("F", P)), "S", "O", cap=88)
add(0x2125, lambda P: (lambda z: z + [S(_bounds(z)[0], P.cap * 1.0).L(_bounds(z)[2] * 0.94, P.cap * 1.0), S(_bounds(z)[2] * 0.94, P.cap).L(P.nw * 0.30, P.xh)])(B(0x292, P)), cap=92)
add(0x2127, lambda P: turn(B(0x3A9, P), P.cap)); add(0x2129, lambda P: turn(B("iota", P), P.xh), "N", "S")
add(0x212E, lambda P: xform(B("e", P), 1.36, P.cap / P.xh, 0, 0), "R", "R")
add(0x2132, lambda P: turn(B("F", P), P.cap), "O", "S"); add(0x2141, lambda P: turn(B("G", P), P.cap), "R", "R"); add(0x2142, lambda P: turn(B("L", P), P.cap), "O", "S")
add(0x2143, lambda P: rev(B("L", P)), "O", "S"); add(0x2144, lambda P: turn(B("Y", P), P.cap), "D", "D"); add(0x214B, lambda P: turn(B("ampersand", P), P.cap), "D", "R")
add(0x214E, lambda P: turn(B("f", P), P.xh), "N", "N"); add(0x213A, lambda P: (lambda st: rot(st, 90, _mid_(st), P.cap / 2))(B("Q", over(P, lean=False))), "R", "R")
_mid_ = lambda st: (_bounds(st)[0] + _bounds(st)[2]) / 2
# alef, bet, gimel and dalet as maths signs: round-ended strokes to match the letters
_hw = lambda P: P.nw * 0.98
add(0x2135, lambda P: [S(0, P.cap * 0.96).L(_hw(P), 0), S(_hw(P) * 0.86, P.cap * 0.96).C(_hw(P) * 0.92, P.cap * 0.66, _hw(P) * 0.86, P.cap * 0.52, _hw(P) * 0.60, P.cap * 0.40),
                      S(_hw(P) * 0.36, P.cap * 0.62).C(_hw(P) * 0.10, P.cap * 0.46, _hw(P) * 0.04, P.cap * 0.30, _hw(P) * 0.12, 0)], "D", "D")
add(0x2136, lambda P: [S(0, P.cap * 0.96).L(_hw(P) * 0.50, P.cap * 0.96).C(_hw(P) * 0.78, P.cap * 0.96, _hw(P) * 0.84, P.cap * 0.82, _hw(P) * 0.84, P.cap * 0.62).L(_hw(P) * 0.84, 0), S(0, 0).L(_hw(P) * 1.06, 0)])
add(0x2137, lambda P: [S(P.nw * 0.04, P.cap * 0.96).L(P.nw * 0.26, P.cap * 0.96).C(P.nw * 0.52, P.cap * 0.96, P.nw * 0.56, P.cap * 0.78, P.nw * 0.56, P.cap * 0.60).L(P.nw * 0.60, 0), S(P.nw * 0.57, P.cap * 0.32).C(P.nw * 0.36, P.cap * 0.26, P.nw * 0.10, P.cap * 0.16, 0, 0)])
add(0x2138, lambda P: [S(0, P.cap * 0.96).L(_hw(P), P.cap * 0.96), S(_hw(P) * 0.76, P.cap * 0.96).L(_hw(P) * 0.76, 0)])
add(0x214A, lambda P: (lambda p: p + [S(P.nw * 0.0, 0).L(P.nw * 0.86, 0), S(0, P.cap * 1.14).L(0, -P.cap * 0.14)])(_shift(B("P", P), -_bx("P", P)[0])), "S", "O", cap=100)
add(0x214C, lambda P: (lambda w, y: [S(0, y).L(w * 1.9, y), S(w * 0.55, P.cap * 0.92).L(w * 0.55, 0), S(w * 0.55, P.cap * 0.74).C(w * 0.80, P.cap * 1.02, w * 1.25, P.cap * 0.92, w * 1.18, P.cap * 0.62)
                                     .C(w * 1.10, P.cap * 0.20, w * 0.80, P.cap * 0.02, w * 0.55, P.cap * 0.18), S(w * 1.18, P.cap * 0.62).C(w * 1.35, P.cap * 0.92, w * 1.62, P.cap * 0.92, w * 1.80, P.cap * 0.72)])(P.nw * 0.62, P.cap * 0.40), busy=True)
add(0x214D, lambda P: (lambda up, w: up + [S(_bounds(up)[2] - w * 0.35, 0).L(_bounds(up)[2] + w * 0.75, P.cap)] + small(P, "S", 0.52, _bounds(up)[2] + w * 0.45 + P.w, 0))(small(P, "A", 0.52, 0, P.cap * 0.48), P.nw * 0.46), "D", "O", busy=True)
add(0x214F, lambda P: (lambda r, h: [S(-r * 0.4, 0).L(r * 7.4, 0)] + [arc(r * (1 + 2.5 * i), h / 2, r * 0.74, h / 2, -90, 270) for i in range(3)])(P.nw * 0.30, P.xh * 0.86), cap=84)

# ================================================================ Miscellaneous Technical: line signs
ce = lambda P: P.cap / 2                                                  # icons sit on the middle of the capitals


def at_mid(uv, fn, **kw):
    """fn(P) draws round (0, 0); set on the middle of the capitals."""
    add(uv, lambda P: (lambda st: _shift(st, -_bounds(st)[0], ce(P)))(fn(P)), **kw)


R_ = lambda P: P.nw * 0.62
at_mid(0x2300, lambda P: (lambda r: [circle(0, 0, r), S(-r * 1.15, -r * 1.15).L(r * 1.15, r * 1.15)])(R_(P)))
at_mid(0x2301, lambda P: (lambda r: [S(-r, r * 0.34).L(r * 0.16, -r * 0.22).L(-r * 0.16, r * 0.22).L(r, -r * 0.34)])(R_(P) * 1.2), cap=84)
_chev = lambda P, k=1.0: (lambda w: [S(-w, -w * 0.62).L(0, w * 0.62 * 0.6).L(w, -w * 0.62)])(P.nw * 0.44 * k)
mk(0x2303, _chev); mk(0x2304, lambda P: rot(_chev(P), 180))
_barover = lambda n: (lambda P: (lambda w: [S(-w, -P.xh * 0.42).L(0, P.xh * 0.10).L(w, -P.xh * 0.42)] + [S(-w, P.xh * 0.10 + gap(P) * (i + 0.9)).L(w, P.xh * 0.10 + gap(P) * (i + 0.9)) for i in range(n)])(P.nw * 0.44))
mk(0x2305, _barover(1)); mk(0x2306, _barover(2))
add(0x2307, lambda P: [(lambda a, h: S(a, P.cap).C(-a * 2.2, P.cap - h * 0.55, a * 2.8, P.cap - h * 0.75, 0, P.cap - h * 1.5).C(-a * 2.8, P.cap - h * 2.25, a * 2.2, P.cap - h * 2.45, -a, 0))(P.nw * 0.16, P.cap / 3)], cap=100)


def _half_br(P, right, floor):
    x = P.nw * 0.44; a, b = P.asc, P.desc
    st = [S(0, a).L(0, b)] + [S(0, b if floor else a).L(x, b if floor else a)]
    return mirror_x(st, x / 2) if right else st


for _u, _r, _f in ((0x2308, 0, 0), (0x2309, 1, 0), (0x230A, 0, 1), (0x230B, 1, 1)):
    add(_u, lambda P, r=_r, f=_f: _half_br(P, r, f), "O" if _r else "S", "S" if _r else "O")


def _cropmark(sx, sy):
    """A right angle with an open corner."""
    def fn(P):
        q = P.nw * 0.46; g = P.nw * 0.16; y = P.cap / 2 - sy * q / 2
        return [S(sx * g, y).L(sx * q, y), S(0, y + sy * g).L(0, y + sy * q)]
    return fn


add(0x230C, _cropmark(1, -1)); add(0x230D, _cropmark(-1, -1)); add(0x230E, _cropmark(1, 1)); add(0x230F, _cropmark(-1, 1))
add(0x2310, lambda P: rev(B("logicalnot", P))); add(0x2319, lambda P: (lambda st: rotate180(st, _mid_(st), (_bounds(st)[1] + _bounds(st)[3]) / 2))(B("logicalnot", P)))
at_mid(0x2311, lambda P: (lambda r: [spoly([(-r, -r), (r, -r), (r, r), (-r, r)])] + [S(r * sx, r * sy).L(r * 1.75 * sx, r * 1.75 * sy) for sx in (1, -1) for sy in (1, -1)])(P.nw * 0.32), cap=92)
_cap_arc = lambda P: arc(0, -P.nw * 0.34, P.nw * 0.68, P.nw * 0.68, 160, 20)
mk(0x2312, lambda P: [_cap_arc(P)]); mk(0x2313, lambda P: [_cap_arc(P), S(*_ends(P, 160)).L(*_ends(P, 20))])
_ends = lambda P, t: (P.nw * 0.68 * math.cos(math.radians(t)), -P.nw * 0.34 + P.nw * 0.68 * math.sin(math.radians(t)))
mk(0x2314, lambda P: (lambda r: [S(r * math.cos(math.radians(145)), r * math.sin(math.radians(145)) - r * 0.4).L(0, -r * 0.62).L(r * math.cos(math.radians(35)), r * math.sin(math.radians(35)) - r * 0.4), arc(0, -r * 0.4, r, r, 145, 35)])(P.nw * 0.66), cap=100)
at_mid(0x2315, lambda P: (lambda r: [circle(0, 0, r), S(-r * 0.72, -r * 0.72).L(-r * 1.55, -r * 1.55)])(R_(P) * 0.78))
at_mid(0x2316, lambda P: (lambda r: [circle(0, 0, r)] + [S(*at(r * 0.45, a)).L(*at(r * 1.5, a)) for a in (0, 90, 180, 270)])(R_(P) * 0.82))
at_mid(0x2317, lambda P: (lambda a, r: [S(-r, s * a).L(r, s * a) for s in (1, -1)] + [S(s * a, r).L(s * a, -r) for s in (1, -1)])(max(P.nw * 0.24, gap(P) / 2), P.nw * 0.68))
def _loop4(P):
    a = P.nw * 0.21; r = P.nw * 0.21
    out_ = [S(-a - r, s * a).L(a + r, s * a) for s in (1, -1)] + [S(s * a, -a - r).L(s * a, a + r) for s in (1, -1)]
    for sx, sy, t in ((1, 1, 180), (-1, 1, 270), (-1, -1, 0), (1, -1, 90)):
        out_.append(arc(sx * (a + r), sy * (a + r), r, r, t, t - 270))
    return out_


at_mid(0x2318, _loop4, cap=84)
shape(0x231A, lambda: ring_(205, 60) + line((0, 100), (0, 0), (75, -40), w=50) + union(poly([(-125, s * 195), (125, s * 195), (95, s * 345), (-95, s * 345)]).outline(50) - dsc(205) for s in (1, -1)))
_glass = lambda: poly([(-190, 290), (190, 290), (190, 210), (35, 0), (190, -210), (190, -290), (-190, -290), (-190, -210), (-35, 0), (-190, 210)])
shape(0x231B, lambda: out(_glass(), 56) + line((-245, 290), (245, 290), w=62) + line((-245, -290), (245, -290), w=62) + poly([(-105, 105), (105, 105), (0, -20)]) + poly([(-125, -260), (125, -260), (0, -140)]))
for _u, _sx, _hi in ((0x231C, 1, 1), (0x231D, -1, 1), (0x231E, 1, 0), (0x231F, -1, 0)):
    add(_u, lambda P, sx=_sx, hi=_hi: (lambda q, y, s: [S(0, y - s * q).L(0, y).L(sx * q, y)])(P.nw * 0.38, P.cap if hi else 0, 1 if hi else -1), "S", "S")
mk(0x2322, lambda P: [arc(0, -P.nw * 0.30, P.nw * 0.62, P.nw * 0.50, 170, 10)]); mk(0x2323, lambda P: [arc(0, P.nw * 0.30, P.nw * 0.62, P.nw * 0.50, 190, 350)])
at_mid(0x2324, lambda P: (lambda w, h: [S(-w, h * 0.55).L(-w * 0.45, h * 0.55), S(w * 0.45, h * 0.55).L(w, h * 0.55), S(-w * 0.45, -h * 0.5).L(0, h * 0.95).L(w * 0.45, -h * 0.5)])(P.nw * 0.70, P.xh * 0.34))
at_mid(0x2325, lambda P: (lambda w, h: [S(-w, h).L(-w * 0.35, h).L(w * 0.35, -h).L(w, -h), S(w * 0.10 + max(0, P.W - 72), h).L(w, h)])(P.nw * 0.72, P.xh * 0.32))
_key = lambda P: (lambda w, h, c: [spoly([(-w, h), (w - c, h), (w + c * 0.4, 0), (w - c, -h), (-w, -h)]), S(-w * 0.60, h * 0.42).L(w * 0.10, -h * 0.42), S(-w * 0.60, -h * 0.42).L(w * 0.10, h * 0.42)])(P.nw * 0.80, P.xh * 0.46, P.nw * 0.36)
at_mid(0x2326, _key, cap=84); at_mid(0x232B, lambda P: mirror_x(_key(P), 0), cap=84)
at_mid(0x2327, lambda P: (lambda w, h: [spoly([(-w, h), (w, h), (w, -h), (-w, -h)]), S(-w * 0.40, h * 0.42).L(w * 0.40, -h * 0.42), S(-w * 0.40, -h * 0.42).L(w * 0.40, h * 0.42)])(P.nw * 0.76, P.xh * 0.46), cap=84)
_hex = lambda P, r: spoly([at(r, 90 + 60 * i) for i in range(6)])
at_mid(0x232C, lambda P: (lambda r: [_hex(P, r)] + [S(*at(r - gapb(P) * 1.15, a + 60 * 0)).L(*at(r - gapb(P) * 1.15, a + 60)) for a in (-30, 90, 210)])(P.nw * 0.84), cap=80)
at_mid(0x23E3, lambda P: (lambda r: [_hex(P, r), circle(0, 0, r * 0.46)])(P.nw * 0.84), cap=80)
at_mid(0x232D, lambda P: (lambda r: [circle(0, 0, r)] + [S(s * r * 1.05 - r * 0.62, -r * 1.25 ).L(s * r * 1.05 + r * 0.62, r * 1.25) for s in (1, -1)])(P.nw * 0.36), cap=92)
at_mid(0x232E, lambda P: (lambda r, q: [circle(0, 0, r), S(-r, 0).L(r * 1.6, 0), S(r * 0.72, r * 0.72).L(-r * 1.5, -r * 1.5), S(-r * 1.5 + q, -r * 1.5).L(-r * 1.5, -r * 1.5).L(-r * 1.5, -r * 1.5 + q)])(P.nw * 0.46, P.nw * 0.26), cap=92)
at_mid(0x232F, lambda P: (lambda w, g_: [S(-w, 0).L(w, 0), S(-w * 0.52, g_).L(w * 0.52, g_), S(-w * 0.52, -g_).L(w * 0.52, -g_)])(P.nw * 0.92, max(gap(P), P.xh * 0.30)))


def _ah(x, y, a, q):
    """Open arrowhead with its tip at (x, y), pointing in direction a."""
    p = [(x + q * math.cos(math.radians(a + d)), y + q * math.sin(math.radians(a + d))) for d in (145, -145)]
    return S(*p[0]).L(x, y).L(*p[1])


at_mid(0x2330, lambda P: (lambda w, h, q: [S(-w * 0.55, h).L(-w, -h).L(w * 0.35, -h).L(w * 0.80, h), _ah(-w * 0.55, h, 78, q), _ah(w * 0.80, h, 78, q)])(P.nw * 0.78, P.cap * 0.44, P.nw * 0.28), cap=88)
at_mid(0x2331, lambda P: (lambda r, q: [circle(0, 0, r), S(0, r).L(0, -r), S(0, 0).L(r * 2.1, 0), _ah(r * 2.1, 0, 0, q)])(P.nw * 0.50, P.nw * 0.28), cap=88)
at_mid(0x2332, lambda P: (lambda w, h: [S(-w, 0).L(w, 0), S(w * 0.9, 0).L(-w * 0.55, h).L(-w * 0.55, -h).L(w * 0.9, 0)])(P.nw * 0.90, P.xh * 0.46), cap=84)
at_mid(0x2333, lambda P: (lambda w, h: [spoly([(-w, h), (-w, -h), (w, -h)])])(P.nw * 0.80, P.xh * 0.36))
at_mid(0x2334, lambda P: (lambda w, h: [S(-w, h).L(-w, -h).L(w, -h).L(w, h)])(P.nw * 0.76, P.xh * 0.42)); at_mid(0x2335, lambda P: (lambda w, h: [S(-w, h).L(0, -h).L(w, h)])(P.nw * 0.84, P.xh * 0.42))

# ================================================================ APL
QW = lambda P: P.nw * 0.62
QH = lambda P: P.cap * 0.56


def quad_box(P, w=None):
    w = QW(P) if w is None else w
    return [spoly([(-w, -QH(P)), (w, -QH(P)), (w, QH(P)), (-w, QH(P))])]


def quad(uv, fn):
    at_mid(uv, lambda P: quad_box(P) + fn(P), cap=92)


u_ = lambda P: P.nw * 0.30                                                   # half size of a sign inside a quad
at_mid(0x2395, quad_box); at_mid(0x2337, lambda P: quad_box(P, P.nw * 0.32)); at_mid(0x2336, lambda P: [S(0, QH(P)).L(0, -QH(P))] + [S(-P.nw * 0.46, s * QH(P)).L(P.nw * 0.46, s * QH(P)) for s in (1, -1)])
_full = lambda P, y: S(-QW(P), y).L(QW(P), y)
quad(0x2338, lambda P: [_full(P, s * max(P.cap * 0.17, gapb(P) / 2)) for s in (1, -1)]); quad(0x2339, lambda P: [_full(P, 0)] + [Dot(0, s * P.cap * 0.29, min(pr(P), 60)) for s in (1, -1)])
_dm = lambda r, k=1.0: spoly([(0, r), (r * k, 0), (0, -r), (-r * k, 0)])
quad(0x233A, lambda P: [_dm(QH(P) * 0.92, QW(P) / QH(P) / 0.92)]); quad(0x233B, lambda P: [circle(0, 0, P.nw * 0.19)]); quad(0x233C, lambda P: [circle(0, 0, QW(P))])
quad(0x2341, lambda P: [S(-QW(P), -QH(P)).L(QW(P), QH(P))]); quad(0x2342, lambda P: [S(-QW(P), QH(P)).L(QW(P), -QH(P))])
_lt = lambda P, s=1: S(s * u_(P) * 0.9, u_(P)).L(-s * u_(P) * 0.9, 0).L(s * u_(P) * 0.9, -u_(P))
quad(0x2343, lambda P: [_lt(P)]); quad(0x2344, lambda P: [_lt(P, -1)])
arr = lambda P, L_, a, k=0.26: rot([S(-L_, 0).L(L_, 0), _ah(L_, 0, 0, P.nw * k)], a)
_in = lambda P, v: v - gapb(P) * 1.02                                        # arrows stop clear of the box
quad(0x2347, lambda P: arr(P, _in(P, QW(P)), 180)); quad(0x2348, lambda P: arr(P, _in(P, QW(P)), 0)); quad(0x2350, lambda P: arr(P, _in(P, QH(P)), 90)); quad(0x2357, lambda P: arr(P, _in(P, QH(P)), 270))
_v = lambda P, s=1: S(-u_(P), s * u_(P) * 1.1).L(0, -s * u_(P) * 1.1).L(u_(P), s * u_(P) * 1.1)
quad(0x234C, lambda P: [_v(P)]); quad(0x2353, lambda P: [_v(P, -1)])
_tr = lambda w, h, s=1: spoly([(-w, -s * h), (w, -s * h), (0, s * h)])
quad(0x234D, lambda P: [_tr(P.nw * 0.34, P.cap * 0.30)]); quad(0x2354, lambda P: [_tr(P.nw * 0.34, P.cap * 0.30, -1)])
quad(0x235E, lambda P: [S(0, QH(P)).L(0, QH(P) * 0.30)]); quad(0x2360, lambda P: [Dot(0, s * P.cap * 0.20, pr(P)) for s in (1, -1)])
quad(0x236F, lambda P: [_full(P, s * max(P.cap * 0.17, gapb(P) / 2)) for s in (1, -1)] + [S(-QW(P), -QH(P)).L(QW(P), QH(P))])
def _qmark(P):
    st = xform([q for q in B("question", P) if not isinstance(q, Dot)], 0.56, 0.56, 0, 0); b = _bounds(st)
    return _shift(st, -(b[0] + b[2]) / 2, P.cap * 0.36 - b[3]) + [Dot(0, -P.cap * 0.32, pr(P))]


quad(0x2370, _qmark)
ap = lambda uv, fn, **kw: at_mid(uv, fn, cap=kw.pop("cap", 96), **kw)
_vl = lambda P, k=1.0: S(0, P.cap * 0.60 * k).L(0, -P.cap * 0.60 * k)
ro = lambda P: P.nw * 0.58
ap(0x233D, lambda P: [circle(0, 0, ro(P)), _vl(P)]); ap(0x233E, lambda P: [circle(0, 0, ro(P)), circle(0, 0, P.nw * 0.19)])
_bs = lambda P, s: [S(-s * P.nw * 0.42, -P.cap * 0.58).L(s * P.nw * 0.42, P.cap * 0.58), S(-P.nw * 0.52, 0).L(P.nw * 0.52, 0)]
ap(0x233F, lambda P: _bs(P, 1)); ap(0x2340, lambda P: _bs(P, -1))
_vane = lambda a: (lambda P: arr(P, P.nw * 0.60 if a % 180 == 0 else P.cap * 0.56, a) + [_vl(P, 0.92) if a % 180 == 0 else S(-P.nw * 0.52, 0).L(P.nw * 0.52, 0)])
ap(0x2345, _vane(180)); ap(0x2346, _vane(0)); ap(0x234F, _vane(90)); ap(0x2356, _vane(270))
ap(0x2349, lambda P: [circle(0, 0, ro(P)), S(-ro(P) * 1.1, ro(P) * 1.1).L(ro(P) * 1.1, -ro(P) * 1.1)])
_ub = lambda P, w=0.46: S(-P.nw * w, -P.cap * 0.56).L(P.nw * w, -P.cap * 0.56)
_flipy = lambda st: mirror_x(rotate180(st, 0, 0), 0)
ap(0x234A, lambda P: [S(-P.nw * 0.46, -P.cap * 0.24).L(P.nw * 0.46, -P.cap * 0.24), S(0, -P.cap * 0.24).L(0, P.cap * 0.52), _ub(P)])
ap(0x2351, lambda P: _flipy([S(-P.nw * 0.46, -P.cap * 0.24).L(P.nw * 0.46, -P.cap * 0.24), S(0, -P.cap * 0.24).L(0, P.cap * 0.52), _ub(P)]))
_tj = lambda P: [S(-P.nw * 0.46, -P.cap * 0.44).L(P.nw * 0.46, -P.cap * 0.44), S(0, -P.cap * 0.44).L(0, P.cap * 0.52), circle(0, P.cap * 0.06, P.nw * 0.27)]
ap(0x234E, _tj); ap(0x2355, lambda P: _flipy(_tj(P)))
_dst = lambda P, s=1: [_tr(P.nw * 0.44, P.cap * 0.32, s), _vl(P)]
ap(0x234B, _dst); ap(0x2352, lambda P: _dst(P, -1))
ap(0x2358, lambda P: [S(0, P.cap * 0.52).L(0, P.cap * 0.22), _ub(P)]); ap(0x2359, lambda P: _shift([_tr(P.nw * 0.44, P.cap * 0.32)], 0, P.cap * 0.10) + [_ub(P)])
ap(0x235A, lambda P: _shift([_dm(P.nw * 0.46)], 0, P.cap * 0.14) + [_ub(P)]); ap(0x235B, lambda P: [circle(0, -P.cap * 0.06, P.nw * 0.20), _ub(P)]); ap(0x235C, lambda P: [circle(0, P.cap * 0.10, P.nw * 0.44), _ub(P)])
ap(0x235D, lambda P: [S(-P.nw * 0.50, -P.cap * 0.50).L(-P.nw * 0.50, P.cap * 0.50 - P.nw * 0.50).arc(0, P.cap * 0.50 - P.nw * 0.50, P.nw * 0.50, P.nw * 0.50, 180, 0).L(P.nw * 0.50, -P.cap * 0.50), circle(0, -P.cap * 0.02, P.nw * 0.17)], cap=88)
_star6 = lambda r: [S(0, 0).L(*at(r, a)) for a in (90, 162, 234, 306, 18)]
ap(0x235F, lambda P: [circle(0, 0, ro(P) * 1.08)] + _star6(P.nw * 0.32), cap=84)
_di = lambda P, y=0.54: [Dot(s * P.nw * 0.24, P.cap * y, min(pr(P), 60)) for s in (1, -1)]
ap(0x2361, lambda P: [S(-P.nw * 0.46, P.cap * 0.26).L(P.nw * 0.46, P.cap * 0.26), S(0, P.cap * 0.26).L(0, -P.cap * 0.50)] + _di(P)); ap(0x2362, lambda P: _shift([_tr(P.nw * 0.44, P.cap * 0.32, -1)], 0, -P.cap * 0.14) + _di(P))
ap(0x2363, lambda P: _star6(P.nw * 0.34) + _di(P)); ap(0x2364, lambda P: [circle(0, 0, P.nw * 0.20)] + _di(P, 0.42)); ap(0x2365, lambda P: [circle(0, -P.cap * 0.14, P.nw * 0.44)] + _di(P))
ap(0x2368, lambda P: [_shift([_tilde_line(P, 0, P.nw * 0.96)], -P.nw * 0.48)[0]] + _di(P, 0.36)); ap(0x2369, lambda P: _shift([S(-P.nw * 0.46, P.nw * 0.48).L(P.nw * 0.46, 0).L(-P.nw * 0.46, -P.nw * 0.48)], 0, -P.cap * 0.10) + _di(P))
_shoe = lambda P, a: rot([S(-P.nw * 0.46, P.nw * 0.50).L(-P.nw * 0.46, 0).arc(0, 0, P.nw * 0.46, P.nw * 0.46, 180, 360).L(P.nw * 0.46, P.nw * 0.50)], a)
ap(0x2366, lambda P: _shoe(P, 0) + [_vl(P)]); ap(0x2367, lambda P: _shoe(P, 270) + [_vl(P)])
ap(0x236A, lambda P: _shift(B("comma", P), -_mid_(B("comma", P)), -P.cap * 0.18) + [S(-P.nw * 0.46, P.cap * 0.14).L(P.nw * 0.46, P.cap * 0.14)]); ap(0x236E, lambda P: _shift(B("semicolon", P), -_mid_(B("semicolon", P)), -P.cap * 0.16) + [_ub(P)])
_til = lambda P, y=0.0, k=1.0: _shift([_tilde_line(P, 0, P.nw * 1.1 * k)], -P.nw * 0.55 * k, y)
ap(0x236B, lambda P: [_tr(P.nw * 0.46, P.cap * 0.36, -1)] + _til(P, P.cap * 0.02, 1.10), cap=80); ap(0x236C, lambda P: [arc(0, 0, P.nw * 0.44, P.cap * 0.50, 0, 360)] + _til(P)); ap(0x236D, lambda P: [_vl(P)] + _til(P))
ap(0x2371, lambda P: [S(-P.nw * 0.46, P.cap * 0.10).L(0, -P.cap * 0.44).L(P.nw * 0.46, P.cap * 0.10)] + _til(P, P.cap * 0.40, 0.9)); ap(0x2372, lambda P: [S(-P.nw * 0.46, -P.cap * 0.44).L(0, P.cap * 0.10).L(P.nw * 0.46, -P.cap * 0.44)] + _til(P, P.cap * 0.40, 0.9))
SHARE.update({0x2373: "iota", 0x2374: "rho", 0x2375: "omega", 0x237A: "alpha"})
_und = lambda n: (lambda P: (lambda b: B(n, P) + [S(b[0], -gap(P) * 1.05).L(b[2], -gap(P) * 1.05)])(_bounds(B(n, P))))
add(0x2376, _und("alpha"), "R", "S"); add(0x2377, _und(name_of(0x3F5)), "R", "O"); add(0x2378, lambda P: B("iota", P) + [S(-P.nw * 0.28, -gap(P) * 1.05).L(P.nw * 0.40, -gap(P) * 1.05)], "O", "O"); add(0x2379, _und("omega"), "R", "R")

# ================================================================ keyboard, electronics and office signs
at_mid(0x237B, lambda P: (lambda w: [S(-w, -w * 0.05).L(-w * 0.45, -w * 0.62).L(w, w * 0.85), S(-w * 0.05, w * 0.42).L(w * 0.85, w * 0.20)])(P.nw * 0.70))
at_mid(0x237C, lambda P: (lambda w, h, q: [S(-w, h).L(-w, -h).L(w, -h), S(-w * 0.10, h).L(-w * 0.45, h * 0.42).L(w * 0.05, h * 0.10).L(-w * 0.62, -h * 0.68), _ah(-w * 0.62, -h * 0.68, 237, q)])(P.nw * 0.70, P.cap * 0.46, P.nw * 0.24), cap=80)
at_mid(0x237D, lambda P: (lambda w, h: [S(-w, h).L(-w * 0.45, h).L(-w * 0.45, -h).L(w * 0.45, -h).L(w * 0.45, h).L(w, h)])(P.nw * 0.86, P.xh * 0.20))
shape(0x237E, lambda: out(poly([at(230, a) for a in range(0, 181, 12)]).move(0, 60), 58) + ink([S(-95, 60).L(-95, -230).L(-220, -230), S(95, 60).L(95, -230).L(220, -230)], 58))
at_mid(0x237F, lambda P: [_vl(P), Dot(0, 0, pr(P) * 1.8)])
_small_a = lambda P, x=0.0, y=0.0, k=0.62: (lambda st: _shift(st, x - _mid_(st), y))(xform(B("a", P), k, k, 0, 0))
at_mid(0x2380, lambda P: _small_a(P, 0, 0, 0.80) + [S(-P.nw * 0.44, -P.cap * 0.18).L(0, -P.cap * 0.56).L(P.nw * 0.44, -P.cap * 0.18)], cap=88)
at_mid(0x2381, lambda P: _small_a(P, -P.nw * 0.50, 0, 0.90) + [Dot(P.nw * (0.26 + 0.32 * i), pr(P), min(pr(P), 52)) for i in range(3)] + [S(-P.nw * 0.85, -P.cap * 0.26).L(P.nw * 1.0, -P.cap * 0.26)], cap=88)
at_mid(0x2382, lambda P: sum((_small_a(P, s * P.nw * 0.50, 0, 0.84) + [S(P.nw * (s * 0.50 - 0.34), -P.cap * 0.26).L(P.nw * (s * 0.50 + 0.34), -P.cap * 0.26)] for s in (-1, 1)), []), cap=88)
at_mid(0x2383, lambda P: _small_a(P, 0, -P.cap * 0.20, 0.72) + [S(s * P.nw * 0.52, t * P.xh * 0.24).L(s * P.nw * 0.86, t * P.xh * 0.44) for s in (1, -1) for t in (1, -1)] + [S(s * P.nw * 0.56, 0).L(s * P.nw * 0.90, 0) for s in (1, -1)], cap=80)
at_mid(0x2384, lambda P: (lambda r: [spoly([(-r * 1.6, r), (r * 0.4, r), (r * 0.4, -r), (-r * 1.6, -r)]), circle(r * 0.6, 0, r)])(P.nw * 0.46), cap=92)
at_mid(0x2385, lambda P: (lambda r: [S(-r * 0.55, r).L(-r, r).L(-r, -r).L(-r * 0.55, -r), S(r * 0.55, r).L(r, r).L(r, -r).L(r * 0.55, -r), S(0, r * 1.35).L(0, -r * 1.35)])(P.nw * 0.52))
_enter = lambda P: (lambda r: [_dm(r)] + _shift([S(-r * 0.95, 0).L(r * 0.30, 0), _ah(r * 0.42, 0, 0, P.nw * 0.34)], 0, 0))(P.nw * 0.88)
at_mid(0x2386, _enter, cap=84)
at_mid(0x2387, lambda P: (lambda w, h: [S(-w, -h).L(-w * 0.45, -h).L(w * 0.10, h), S(w * 0.10, -h).L(w, -h), S(w * 0.10, h * 0.40).L(w * 0.86, h * 0.40), _ah(w * 0.90, h * 0.40, 0, P.nw * 0.24)])(P.nw * 0.86, P.xh * 0.36), cap=88)
shape(0x2388, lambda: ring_(205, 54) + dsc(52) + around(rect(0, -21, 325, 21), 8))
_ring = lambda P: circle(0, 0, P.nw * 0.70)
_R = lambda P: P.nw * 0.70
at_mid(0x2389, lambda P: [_ring(P), S(-_R(P), P.nw * 0.10).L(-P.nw * 0.30, P.nw * 0.10).L(0, -P.nw * 0.32).L(P.nw * 0.30, P.nw * 0.10).L(_R(P), P.nw * 0.10)], cap=92)
at_mid(0x238A, lambda P: [_ring(P), _tr(_R(P) * 0.62, _R(P) * 0.50, -1)], cap=88)
at_mid(0x238B, lambda P: [arc(0, 0, _R(P), _R(P), 105, -195), S(_R(P) * 0.30, -_R(P) * 0.30).L(-_R(P) * 0.95, _R(P) * 0.95), S(-_R(P) * 0.95 + P.nw * 0.36, _R(P) * 0.95).L(-_R(P) * 0.95, _R(P) * 0.95).L(-_R(P) * 0.95, _R(P) * 0.95 - P.nw * 0.36)])
at_mid(0x238C, lambda P: (lambda r, q: [arc(0, 0, r, r * 1.05, 180, 0).L(r, -r * 0.45), circle(r, -r * 0.45 - q, q), circle(-r, -r * 0.45 - q, q), S(-r, 0).L(-r, -r * 0.35), _ah(-r, -r * 0.40, 270, P.nw * 0.26)])(P.nw * 0.56, P.nw * 0.18), cap=80)
at_mid(0x238D, lambda P: (lambda w, h: [S(-w, -h).L(-w * 0.42, -h).L(-w * 0.42, h).L(w * 0.42, h).L(w * 0.42, -h).L(w, -h)])(P.nw * 0.74, P.cap * 0.42))
at_mid(0x238E, lambda P: (lambda w, h: [S(-w, -h).L(w * 0.05, -h).C(w * 0.42, -h, w * 0.30, h, w * 0.66, h), S(w, h).L(-w * 0.05, h).C(-w * 0.42, h, -w * 0.30, -h, -w * 0.66, -h)])(P.nw * 0.84, P.cap * 0.42))
_dmb = lambda P, up, mid: [_dm(P.nw * 0.56), S(-P.nw * 0.56, up * P.nw * 0.56).L(P.nw * 0.56, up * P.nw * 0.56)] + ([S(-P.nw * 0.56, 0).L(P.nw * 0.56, 0)] if mid else [])
for _u, _up, _m in ((0x238F, 1, 0), (0x2390, -1, 0), (0x2391, 1, 1), (0x2392, -1, 1)):
    at_mid(_u, lambda P, up=_up, m=_m: _dmb(P, up, m), cap=84)
at_mid(0x2393, lambda P: (lambda w, g_: [S(-w, g_).L(w, g_)] + [S(w * a, -g_).L(w * b, -g_) for a, b in ((-1, -0.62), (-0.19, 0.19), (0.62, 1))])(P.nw * 0.80, max(P.xh * 0.13, gap(P) / 2)))
at_mid(0x2394, lambda P: (lambda w, h: [spoly([(-w, 0), (-w * 0.55, h), (w * 0.55, h), (w, 0), (w * 0.55, -h), (-w * 0.55, -h)])])(P.nw * 0.84, P.xh * 0.42))
shape(0x2396, lambda: poly([(-95, 220), (95, 220), (95, 60), (-20, -230), (-95, -230)]).shrink(16).grow(16))


def _pages(right):
    """Two sheets, one dashed, with an arrow to the previous or next one."""
    sheet = out(rect(-90, -270, 280, 100), 50); other = out(rect(-280, -80, 90, 290), 50) - rect(-115, -300, 320, 126)
    other = other - around(rect(-20, -20, 20, 20), 1) - rect(-60, 240, -20, 340) - rect(-330, 30, -230, 74) - rect(-190, 240, -146, 340)
    a = ink([S(-20, -85).L(200, -85), _ah(212, -85, 0, 120)], 50)
    return sheet + other + (a if right else a.mirror(95))


shape(0x2397, lambda: _pages(False)); shape(0x2398, lambda: _pages(True))
shape(0x2399, lambda: (out(rect(-290, -210, 290, 60).shrink(30).grow(30), 56) - rect(-150, 0, 150, 120)) + out(rect(-150, -40, 150, 280), 50) + line((-60, 150), (60, 150), w=44) + line((-60, 60), (60, 60), w=44))
shape(0x239A, lambda: out(rect(-290, -200, 290, 200).shrink(110).grow(110), 58) + union(line((x - 90, -90), (x + 90, 90), w=48) for x in (-110, 0, 110)))

# ================================================================ pieces that join up, drawn in the grid cell
def piece(uv, fn, cap=110):
    n = name_of(uv); cell(uv, fn); extras.SYM_CAP[n] = cap; extras.SYM_RATE[n] = 0.0


MX = CELL / 2; T, B_ = TOP + LAP, BOTTOM - LAP
_fl = lambda st: rotate180(mirror_x(st, MX), MX, (TOP + BOTTOM) / 2)              # upside down
_mi = lambda st: mirror_x(st, MX)
LX = 230                                                                    # stem of a left-hand bracket
_ph = lambda P: [S(LX, B_).L(LX, 420).C(LX, 640, LX + 90, 800, LX + 220, TOP - 60)]
_vx = lambda x: (lambda P: [S(x, T).L(x, B_)])
_sh = lambda P: [S(LX, B_).L(LX, TOP - 70).L(LX + 230, TOP - 70)]
_ch = lambda P: [S(MX, B_).L(MX, 640).C(MX, 800, MX + 70, TOP - 70, MX + 210, TOP - 70)]
_cm = lambda P: [S(MX, T).L(MX, 560).C(MX, 440, MX - 60, 350, MX - 190, 350).C(MX - 60, 350, MX, 260, MX, 140).L(MX, B_)]
for _b, _left in ((0x239B, True), (0x239E, False)):
    f = (lambda g_: g_) if _left else (lambda g_: (lambda P: _mi(g_(P))))
    piece(_b, f(_ph)); piece(_b + 1, f(_vx(LX))); piece(_b + 2, f(lambda P: _fl(_ph(P))))
    piece(_b + 6, f(_sh)); piece(_b + 7, f(_vx(LX))); piece(_b + 8, f(lambda P: _fl(_sh(P))))
piece(0x23A7, _ch); piece(0x23A8, _cm); piece(0x23A9, lambda P: _fl(_ch(P))); piece(0x23AA, _vx(MX))
piece(0x23AB, lambda P: _mi(_ch(P))); piece(0x23AC, lambda P: _mi(_cm(P))); piece(0x23AD, lambda P: _mi(_fl(_ch(P)))); piece(0x23AE, _vx(MX))
piece(0x2320, lambda P: [S(MX, B_).L(MX, 640).C(MX, 830, MX + 50, TOP - 60, MX + 140, TOP - 60).C(MX + 190, TOP - 60, MX + 205, TOP - 110, MX + 205, TOP - 160)])
piece(0x2321, lambda P: rotate180([S(MX, B_).L(MX, 640).C(MX, 830, MX + 50, TOP - 60, MX + 140, TOP - 60).C(MX + 190, TOP - 60, MX + 205, TOP - 110, MX + 205, TOP - 160)], MX, (TOP + BOTTOM) / 2))
piece(0x23B0, lambda P: [S(MX + 200, TOP - 60).C(MX + 60, TOP - 60, MX, 800, MX, 640).L(MX, 60).C(MX, -100, MX - 60, BOTTOM + 60, MX - 200, BOTTOM + 60)]); piece(0x23B1, lambda P: [S(MX - 200, TOP - 60).C(MX - 60, TOP - 60, MX, 800, MX, 640).L(MX, 60).C(MX, -100, MX + 60, BOTTOM + 60, MX + 200, BOTTOM + 60)])
piece(0x23B2, lambda P: [S(560, 640).L(560, 780).L(70, 780).L(400, BOTTOM - 40)]); piece(0x23B3, lambda P: [S(400, TOP + 40).L(70, -80).L(560, -80).L(560, 60)])
piece(0x23B7, lambda P: [S(90, 230).L(200, 300).L(420, -180).L(420, T)])
piece(0x23B8, lambda P: [S(min(P.W, 110) / 2, T).L(min(P.W, 110) / 2, B_)]); piece(0x23B9, lambda P: [S(CELL - min(P.W, 110) / 2, T).L(CELL - min(P.W, 110) / 2, B_)])
SHARE[0x23AF] = name_of(0x2500); SHARE[0x23D0] = name_of(0x2502)
YT, YB = 870, -170
_hz = lambda y, a=0, b=CELL: S(a - (LAP if a == 0 else 0), y).L(b + (LAP if b == CELL else 0), y)
for _u, _y in ((0x23BA, YT), (0x23BB, 570), (0x23BC, 40), (0x23BD, YB)):
    piece(_u, lambda P, y=_y: [_hz(y)])
_V = lambda: S(MX, T).L(MX, B_)
piece(0x23BE, lambda P: [S(MX, B_).L(MX, YT).L(CELL + LAP, YT)]); piece(0x23BF, lambda P: [S(MX, T).L(MX, YB).L(CELL + LAP, YB)]); piece(0x23CB, lambda P: [S(MX, B_).L(MX, YT).L(-LAP, YT)]); piece(0x23CC, lambda P: [S(MX, T).L(MX, YB).L(-LAP, YB)])
_inner = {0: lambda P: [circle(MX, 350, 190)], 3: lambda P: [spoly([(MX - 210, 190), (MX + 210, 190), (MX, 560)])], 6: lambda P: [S(MX - 210, 330).C(MX - 150, 480, MX - 60, 470, MX, 350).C(MX + 60, 230, MX + 150, 220, MX + 210, 370)]}
for _k, _g in _inner.items():
    piece(0x23C0 + _k, lambda P, g_=_g: [_V()] + g_(P), 92)
    piece(0x23C1 + _k, lambda P, g_=_g: [S(MX, B_).L(MX, YT), _hz(YT)] + g_(P), 92); piece(0x23C2 + _k, lambda P, g_=_g: [S(MX, T).L(MX, YB), _hz(YB)] + g_(P), 92)
piece(0x23C9, lambda P: [S(MX, B_).L(MX, YT), _hz(YT)]); piece(0x23CA, lambda P: [S(MX, T).L(MX, YB), _hz(YB)])

# ================================================================ level brackets, metre signs, and the rest
WB = lambda P: P.nw * 0.96
_topb = lambda P: (lambda w, q: [S(-w, -q).L(-w, 0).L(w, 0).L(w, -q)])(WB(P), P.xh * 0.24)


def level(uv, fn, up):
    """A bracket lying above (up) or below the line."""
    add(uv, lambda P: (lambda st: _shift(st, -_bounds(st)[0], P.cap * 1.10 if up else P.desc * 0.55))(fn(P) if up else _flipy(fn(P))))


level(0x23B4, _topb, True); level(0x23B5, _topb, False)
add(0x23B6, lambda P: (lambda w, q, g_: _shift([S(-w, q + g_).L(-w, g_).L(w, g_).L(w, q + g_), S(-w, -q - g_).L(-w, -g_).L(w, -g_).L(w, -q - g_)], w, ce(P)))(WB(P), P.xh * 0.24, max(gap(P) / 2, P.xh * 0.11)))
level(0x23DC, lambda P: [S(-WB(P), -P.xh * 0.26).C(-WB(P) * 0.55, P.xh * 0.09, WB(P) * 0.55, P.xh * 0.09, WB(P), -P.xh * 0.26)], True); level(0x23DD, lambda P: [S(-WB(P), -P.xh * 0.26).C(-WB(P) * 0.55, P.xh * 0.09, WB(P) * 0.55, P.xh * 0.09, WB(P), -P.xh * 0.26)], False)
_curlb = lambda P: (lambda w, q: [S(-w, -q).C(-w, -q * 0.2, -w * 0.8, 0, -w * 0.55, 0).L(-w * 0.35, 0).C(-w * 0.12, 0, 0, q * 0.25, 0, q * 0.9).C(0, q * 0.25, w * 0.12, 0, w * 0.35, 0).L(w * 0.55, 0).C(w * 0.8, 0, w, -q * 0.2, w, -q)])(WB(P) * 1.04, P.xh * 0.22)
level(0x23DE, _curlb, True); level(0x23DF, _curlb, False)
_tort = lambda P: (lambda w, q: [S(-w, -q).L(-w * 0.72, 0).L(w * 0.72, 0).L(w, -q)])(WB(P), P.xh * 0.26)
level(0x23E0, _tort, True); level(0x23E1, _tort, False)
br = lambda P, x=0.0, y=0.0: arc(x, y + P.nw * 0.24, P.nw * 0.32, P.nw * 0.30, 190, 350)
gy = lambda P: max(gap(P) * 1.0, P.xh * 0.24)
mk(0x23D1, lambda P: [br(P)]); mk(0x23D2, lambda P: [br(P, 0, -gy(P) * 0.5), _lg(P, gy(P) * 0.75)]); mk(0x23D3, lambda P: [br(P, 0, gy(P) * 0.35), _lg(P, -gy(P) * 0.85)])
_lg = lambda P, y, k=1.0: S(-P.nw * 0.36 * k, y).L(P.nw * 0.36 * k, y)
_two = lambda P, y=0.0: [br(P, s * P.nw * 0.44, y) for s in (-1, 1)]
mk(0x23D4, lambda P: _two(P, -gy(P) * 0.5) + [_lg(P, gy(P) * 0.75, 2.1)]); mk(0x23D5, lambda P: _two(P, gy(P) * 0.35) + [_lg(P, -gy(P) * 0.85, 2.1)])
mk(0x23D6, lambda P: (lambda r, h: [S(-2 * r, h).C(-2 * r, -h * 1.2, 0, -h * 1.2, 0, h * 0.6).C(0, -h * 1.2, 2 * r, -h * 1.2, 2 * r, h)])(P.nw * 0.36, P.xh * 0.20))
_sq = lambda xs: (lambda P: (lambda w, h: [S(-w, -h).L(w, -h)] + [S(x * w, -h).L(x * w, h) for x in xs])(P.nw * 0.80, P.xh * 0.22))
mk(0x23D7, _sq((1,))); mk(0x23D8, _sq((-1, 1))); mk(0x23D9, _sq((-1, 0, 1)))
at_mid(0x23CD, lambda P: (lambda r: [S(-r * 0.30, r).L(-r, r).L(-r, -r).L(r, -r).L(r, r).L(r * 0.30, r), S(-r * 0.30, r * 0.62).L(r * 0.05, r * 1.35)])(P.nw * 0.64))
shape(0x23CE, lambda: out(poly([(290, 250), (290, -110), (-60, -110), (-60, -250), (-300, -30), (-60, 190), (-60, 50), (130, 50), (130, 250)]), 58))
shape(0x23CF, lambda: fat(poly([(-250, -40), (250, -40), (0, 250)]), 40) + rect(-270, -260, 270, -130).shrink(16).grow(16))
at_mid(0x23DA, lambda P: (lambda w, g_: [S(0, P.cap * 0.55).L(0, 0), S(-w, 0).L(w, 0), S(-w * 0.58, -g_).L(w * 0.58, -g_), S(-w * 0.18, -2 * g_).L(w * 0.18, -2 * g_)])(P.nw * 0.62, max(gap(P), P.xh * 0.21)))
at_mid(0x23DB, lambda P: (lambda w, h: [spoly([(-w * 0.62, h), (w * 0.62, h), (w * 0.62, -h), (-w * 0.62, -h)]), S(-w, 0).L(w, 0)])(P.nw * 0.96, P.xh * 0.28), cap=92)
at_mid(0x23E2, lambda P: (lambda w, h: [spoly([(-w, h), (w * 0.35, h), (w, -h), (-w, -h)])])(P.nw * 0.70, P.xh * 0.42)); at_mid(0x23E4, lambda P: [S(-P.nw * 0.72, 0).L(P.nw * 0.72, 0)])
at_mid(0x23E5, lambda P: (lambda w, h: [spoly([(-w * 0.55, h), (w, h), (w * 0.55, -h), (-w, -h)])])(P.nw * 0.80, P.xh * 0.32))
at_mid(0x23E6, lambda P: (lambda w, h: [S(-w, 0).L(w, 0), S(-w, 0).C(-w * 0.75, h * 1.35, -w * 0.25, h * 1.35, 0, 0).C(w * 0.25, -h * 1.35, w * 0.75, -h * 1.35, w, 0)])(P.nw * 0.86, P.xh * 0.42))
shape(0x23E7, lambda: ink([S(-200, -250).L(230, 250), S(200, -250).L(-40, 20), S(-250, 270).L(-250, 90), _ah(-250, 70, 270, 110), S(-90, 250).L(20, 60)], 52) + dsc(78))
add(0x23E8, lambda P: (lambda a: a + _shift(xform(B("zero", P), 0.52, 0.52, 0, 0), _bounds(a)[2] + max(gap(P), P.nw * 0.2)))(xform(B("one", P), 0.52, 0.52, 0, 0)), "S", "R", cap=84)
_tr1 = lambda x=0.0, r=200: poly([(x - r * 0.8, r * 1.1), (x - r * 0.8, -r * 1.1), (x + r * 0.8, 0)]).grow(18)
for _u, _a in ((0x23E9, 0), (0x23EA, 180), (0x23EB, 90), (0x23EC, 270)):
    shape(_u, lambda a=_a: (_tr1(-178) + _tr1(178)).rot(a))
_bar = lambda x, w=84, h=238: rect(x - w / 2, -h, x + w / 2, h).shrink(14).grow(14)
shape(0x23ED, lambda: _tr1(-240) + _tr1(80) + _bar(330, 76)); shape(0x23EE, lambda: (_tr1(-240) + _tr1(80) + _bar(330, 76)).mirror()); shape(0x23EF, lambda: _tr1(-190) + _bar(100, 86) + _bar(260, 86))
for _u, _a in ((0x23F5, 0), (0x23F4, 180), (0x23F6, 90), (0x23F7, 270)):
    shape(_u, lambda a=_a: _tr1(0, 245).rot(a))
shape(0x23F8, lambda: _bar(-125, 130, 260) + _bar(125, 130, 260)); shape(0x23F9, lambda: rect(-250, -250, 250, 250).shrink(18).grow(18)); shape(0x23FA, lambda: dsc(275))
shape(0x23F2, lambda: ring_(270, 62) + line((0, 0), (-105, 125), w=58) + dsc(40) + union(rect(180, -20, 222, 20).rot(a) for a in (0, 90, 180, 270)))
shape(0x23FB, lambda: ink([arc(0, -25, 235, 235, 52, -232)], 88) + line((0, 285), (0, 10), w=88))
shape(0x23FC, lambda: ring_(265, 88) + line((0, 115), (0, -115), w=88)); shape(0x23FD, lambda: line((0, 260), (0, -260), w=110))
shape(0x23FE, lambda: disc(0, 0, 300) - disc(175, 95, 262))
shape(0x23FF, lambda: ink([S(290, 230).L(-290, 0).L(290, -230), S(190, 185).C(90, 80, 90, -80, 190, -185)], 58) + disc(185, 0, 62, 92))
