"""Geometric shapes, stars, asterisks, crosses and ornaments (Unicode coverage, batch 2).

Every shape is drawn round (0, 0) as a solid area (solid.py) and set on the middle of the capitals, and its
lines follow the weight (tools/weights.py). Shapes that pair with an older stroke-drawn one (△ ◁, ◐ ◑) are drawn as strokes to match it.
The coloured circles and squares use the hatching of heraldry, because the font has one colour: red upright lines,
blue level lines, green and purple slanted lines, yellow dots, orange dots and lines, brown crossed lines.
Imported in glyphs.py after more_arrows.py.
"""
import math
import symbols
from accents import _bounds
from glyphs import S, Dot
from more_letters import B
from more_symbols import add, rot
from solid import Area, disc, frozen, ink, inside, poly, rect, ringed, soft
from symbols import poly as spoly, arc, _tri

L = 66                      # line width of an outlined shape (Regular's stroke, a little lighter)
rad = math.radians
at = lambda r, a: (r * math.cos(rad(a)), r * math.sin(rad(a)))


def shape(uv, fn, y=None, ls="O", rs="O", **how):
    """fn() draws round (0, 0). y: the height that lands on (default: the middle of the capitals). how: look, fit and frame, see solid.frozen."""
    def draw(R):
        a = fn()
        return a.move(-a.box[0], R.cap / 2 if y is None else y(R))
    add(uv, frozen(uv, draw, **how), ls, rs)


def out(a, w=L):
    """A line of width w along the edge of a, with round corners."""
    return a.edge(w)


def fat(a, w=L):
    """a filled, as large as out(a)."""
    return a + a.edge(w)


def union(items):
    r = Area()
    for a in items:
        r = r + a
    return r


line = lambda *p, w=L: ink([_path(p)], w)


def _path(p):
    s = S(*p[0])
    for q in p[1:]:
        s.L(*q)
    return s


def around(a, n, start=0):
    return union(a.rot(start + 360 * i / n) for i in range(n))


sq = lambda h, k=None: rect(-h, -(k or h), h, k or h)
dia = lambda r, k=1.0: poly([(0, r), (r * k, 0), (0, -r), (-r * k, 0)])
ngon = lambda n, r, a0=90: poly([at(r, a0 + 360 * i / n) for i in range(n)])
star = lambda n, r, q, a0=90: poly([at(r if i % 2 == 0 else r * q, a0 + 180 * i / n) for i in range(2 * n)])
half = lambda a: rect(-900, -900, 0, 900).rot(a)                # a=0 left, 90 bottom, 180 right, 270 top
H = 245; D = 270; C = 264                                       # centre-line half sizes of □ ◇ ○
ring_ = lambda r=C, w=L: ringed(0, 0, r, w)
dsc = lambda r: disc(0, 0, r)

# ================================================================ Geometric Shapes
shape(0x25A2, lambda: out(soft([(-H, -H), (-H, H), (H, H), (H, -H)], 110)))
shape(0x25A3, lambda: out(sq(H)) + sq(125))


def stripes(deg, step=122, w=52, n=4, off=0.0):
    return union(rect(-900, i * step + off - w / 2, 900, i * step + off + w / 2) for i in range(-n, n + 1)).rot(deg)


def filled_with(a, tone, w=L):
    return out(a, w) + (a & tone)


for _u, _degs in ((0x25A4, (0,)), (0x25A5, (90,)), (0x25A6, (0, 90)), (0x25A7, (-45,)), (0x25A8, (45,)), (0x25A9, (45, -45))):
    shape(_u, lambda d=_degs: filled_with(sq(H), union(stripes(a, 122 if a % 90 == 0 else 118, 52 if len(d) == 1 else 44) for a in d)))
_small = lambda a: a.grow(12)
shape(0x25AA, lambda: _small(sq(98))); shape(0x25AB, lambda: out(sq(84), 52))
shape(0x25AC, lambda: fat(sq(H + 20, 90))); shape(0x25AD, lambda: out(sq(H + 20, 100)))
shape(0x25AE, lambda: fat(sq(90, H + 20))); shape(0x25AF, lambda: out(sq(100, H + 20)))
_para = lambda k: poly([(-280, -k), (-150, k), (280, k), (150, -k)])
shape(0x25B0, lambda: fat(_para(90))); shape(0x25B1, lambda: out(_para(105)))
for _u, _r in ((0x25B7, -90), (0x25C1, 90)):
    add(_u, lambda P, r=_r: [spoly(_tri(P, r))])
tri = lambda r, a=90: ngon(3, r, a)
for _k, _a in enumerate((90, 0, 270, 180)):
    shape((0x25B5, 0x25B9, 0x25BF, 0x25C3)[_k], lambda a=_a: out(tri(172, a), 58).move(*at(-30, a)))
for _u, _a in ((0x25B8, 0), (0x25C2, 180)):
    shape(_u, lambda a=_a: fat(tri(168, a), 60).move(*at(-30, a)))
_ptr = lambda: poly([(-250, 135), (250, 0), (-250, -135)])
shape(0x25BA, lambda: fat(_ptr())); shape(0x25C4, lambda: fat(_ptr()).rot(180))
_ptw = lambda: poly([(-250, 150), (250, 0), (-250, -150)])
shape(0x25BB, lambda: out(_ptw(), 58)); shape(0x25C5, lambda: out(_ptw(), 58).rot(180))
shape(0x25C8, lambda: out(dia(D)) + _small(dia(130)))
shape(0x25C9, lambda: ring_() + dsc(150)); shape(0x25CE, lambda: ring_() + ring_(118, 60))
shape(0x25CD, lambda: filled_with(dsc(C), stripes(90, 116, 50)))
_hb = symbols.G["uni25D0"][1]
for _u, _a in ((0x25D1, 180), (0x25D2, 90), (0x25D3, 270)):
    add(_u, lambda P, a=_a: (lambda st: (lambda b: rot(st, a, (b[0] + b[2]) / 2, (b[1] + b[3]) / 2))(_bounds(st)))(_hb(P)[0]), "R", "R")
quad = lambda k: poly([(0, 0), at(900, 90 * k), at(1300, 90 * k + 45), at(900, 90 * k + 90)])   # 0 upper right, then anticlockwise
shape(0x25D4, lambda: ring_() + (dsc(C) & quad(0))); shape(0x25D5, lambda: ring_() + (dsc(C) - quad(1)))
shape(0x25D6, lambda: dsc(C + 33) & half(0)); shape(0x25D7, lambda: dsc(C + 33) & half(180))
shape(0x25D8, lambda: fat(sq(H)) - dsc(105))
_inv = lambda: fat(sq(H + 15)) - ring_(165, 62)
shape(0x25D9, _inv)
shape(0x25DA, lambda: (_inv() & half(270)).move(0, 0)); shape(0x25DB, lambda: _inv() & half(90))
for _u, _t in ((0x25DC, 180), (0x25DD, 90), (0x25DE, 0), (0x25DF, 270)):
    add(_u, lambda P, t=_t: (lambda r: [arc(0, P.cap / 2 - r * (0.35 if t in (90, 180) else -0.35), r, r, t, t - 90) if t in (180, 90) else arc(0, P.cap / 2 + r * 0.35, r, r, t, t - 90)])(P.nw * 0.62))
for _u, _t in ((0x25E0, 180), (0x25E1, 360)):
    add(_u, lambda P, t=_t: (lambda r: [arc(0, P.cap / 2 + (-r / 2 if t == 180 else r / 2), r, r, t, t - 180)])(P.nw * 0.70))
corner = lambda k, h=H: poly([[(h, h), (-h, h), (-h, -h), (h, -h)][(k + i) % 4] for i in (-1, 0, 1)])   # right angle at corner k: 0 upper right, 1 upper left, 2 lower left, 3 lower right
for _u, _k in ((0x25E2, 3), (0x25E3, 2), (0x25E4, 1), (0x25E5, 0)):
    shape(_u, lambda k=_k: fat(corner(k)))
for _u, _k in ((0x25F8, 1), (0x25F9, 0), (0x25FA, 2), (0x25FF, 3)):
    shape(_u, lambda k=_k: out(corner(k)))
shape(0x25E6, lambda: ringed(0, 0, 84, 54))
half_in = lambda a, h: out(a) + (a & h)
for _u, _h in ((0x25E7, 0), (0x25E8, 180), (0x2B12, 270), (0x2B13, 90)):
    shape(_u, lambda h=_h: half_in(sq(H), half(h)))
for _u, _k in ((0x25E9, 1), (0x25EA, 3), (0x2B14, 0), (0x2B15, 2)):
    shape(_u, lambda k=_k: out(sq(H)) + corner(k))
shape(0x25EB, lambda: out(sq(H)) + line((0, -H), (0, H), w=60))
_T = lambda: tri(330).move(0, -80)
shape(0x25EC, lambda: out(_T()) + dsc(50).move(0, -85))
shape(0x25ED, lambda: half_in(_T(), half(0))); shape(0x25EE, lambda: half_in(_T(), half(180)))
shape(0x25EF, lambda: ring_(320))
for _i, _k in enumerate((1, 2, 3, 0)):
    shape(0x25F0 + _i, lambda k=_k: out(sq(H)) + line(at(H, 90 * k), (0, 0), at(H, 90 * k + 90), w=60))
    shape(0x25F4 + _i, lambda k=_k: ring_() + line(at(C, 90 * k), (0, 0), at(C, 90 * k + 90), w=60))
shape(0x25FB, lambda: out(sq(185), 62)); shape(0x25FC, lambda: fat(sq(185), 62))
shape(0x25FD, lambda: out(sq(135), 60)); shape(0x25FE, lambda: fat(sq(135), 60))

# ================================================================ sizes and weights of plain shapes
for _u, _r in ((0x1F78C, 46), (0x2B1D, 74), (0x1F78D, 142)):
    shape(_u, lambda r=_r: sq(r - 10).grow(10))
shape(0x2B1E, lambda: out(sq(62), 44))
shape(0x2B1B, lambda: fat(sq(310))); shape(0x2B1C, lambda: out(sq(310)))
shape(0x2BC0, lambda: fat(sq(H - 30)))
for _u, _r in ((0x1F797, 58), (0x1F798, 95), (0x2B29, 135), (0x1F799, 180), (0x2BC1, 285)):
    shape(_u, lambda r=_r: dia(r - 12).grow(12))
shape(0x2B25, lambda: fat(dia(205), 60)); shape(0x2B26, lambda: out(dia(205), 60))
_loz = lambda r: dia(r, 0.60)
for _u, _r in ((0x1F79D, 78), (0x1F79E, 120), (0x2B2A, 165), (0x1F79F, 215)):
    shape(_u, lambda r=_r: _loz(r - 12).grow(12))
shape(0x2B27, lambda: fat(_loz(250), 60)); shape(0x2B28, lambda: out(_loz(250), 60)); shape(0x2B2B, lambda: out(_loz(165), 46))
shape(0x1F784, lambda: dsc(140)); shape(0x2B24, lambda: dsc(350))
shape(0x26AA, lambda: ring_(200, 62)); shape(0x26AB, lambda: dsc(231)); shape(0x26AC, lambda: ring_(145, 58))
for _i, _w in enumerate((86, 112, 140, 170, 202)):
    shape(0x1F785 + _i, lambda w=_w: dsc(300) - dsc(300 - w))
for _i, _w in enumerate((44, 80, 106, 134, 164, 196)):
    shape(0x1F78E + _i, lambda w=_w: sq(268).grow(14) - sq(282 - w))
shape(0x1F78A, lambda: ring_() + dsc(85)); shape(0x1F78B, lambda: ring_(C + 10, 58) + ring_(158, 54) + dsc(58))
shape(0x1F794, lambda: out(sq(H)) + sq(72)); shape(0x1F795, lambda: out(sq(H)) + sq(150))
shape(0x1F796, lambda: out(sq(H + 10), 58) + out(sq(146), 52) + sq(52))
shape(0x1F79A, lambda: out(dia(D + 20)) + dia(95)); shape(0x1F79B, lambda: out(dia(D + 30)) + dia(190))
shape(0x1F79C, lambda: out(dia(320), 54) + out(dia(185), 48) + dia(78))
shape(0x1F7A0, lambda: out(dia(320, 0.72), 60) + dia(150, 0.72))
shape(0x2B2C, lambda: disc(0, 0, 330, 190)); shape(0x2B2D, lambda: disc(0, 0, 330, 190) - disc(0, 0, 264, 128))
shape(0x2B2E, lambda: disc(0, 0, 190, 330)); shape(0x2B2F, lambda: disc(0, 0, 190, 330) - disc(0, 0, 128, 264))
_pent = lambda a=90: ngon(5, 285, a)
shape(0x2B1F, lambda: fat(_pent())); shape(0x2B20, lambda: out(_pent())); shape(0x2BC2, lambda: fat(_pent(270)))
shape(0x2B53, lambda: fat(_pent(0))); shape(0x2B54, lambda: out(_pent(0)))
shape(0x2B21, lambda: out(ngon(6, 285))); shape(0x2B22, lambda: fat(ngon(6, 285))); shape(0x2B23, lambda: fat(ngon(6, 285, 0)))
shape(0x2BC3, lambda: fat(ngon(8, 280, 0))); shape(0x2BC4, lambda: fat(ngon(8, 280, 22.5)))
for _k, _a in enumerate((90, 270, 180, 0)):
    shape(0x2BC5 + _k, lambda a=_a: fat(tri(275, a)).move(*at(-55, a)))
    shape((0x1F781, 0x1F783, 0x1F780, 0x1F782)[_k], lambda a=_a: poly([(-268, -134), (0, 134), (268, -134)]).grow(14).rot(a - 90))
shape(0x2BCA, lambda: dsc(C + 33) & half(270)); shape(0x2BCB, lambda: dsc(C + 33) & half(90))
for _i, _a in enumerate((0, 180, 270, 90)):
    shape(0x2B16 + _i, lambda a=_a: half_in(dia(D), half(a)))
shape(0x2B1A, lambda: union(sq(29).move(x, y) for x in range(-248, 249, 124) for y in range(-248, 249, 124) if max(abs(x), abs(y)) == 248))
shape(0x2B55, lambda: dsc(340) - dsc(225)); shape(0x2B58, lambda: dsc(270) - dsc(165))
shape(0x2B56, lambda: disc(0, 0, 340, 270) - disc(0, 0, 240, 172) + disc(0, 0, 158, 96) - disc(0, 0, 92, 36))
shape(0x2B57, lambda: dsc(330) - dsc(240) + dsc(165) - dsc(85))
sal = lambda r, w, a=45: around(rect(0, -w / 2, r, w / 2), 4, a)
shape(0x2B59, lambda: dsc(330) - dsc(236) + sal(280, 80))
shape(0x2B97, lambda: out(tri(330, 270).move(0, 70), 58) + out(tri(150, 270).move(0, 70), 50))
shape(0x2BBA, lambda: out(sq(180).move(-90, -90), 60) + out(sq(180).move(90, 90), 60))
shape(0x2BBB, lambda: (fat(sq(180), 60).move(90, 90) - fat(sq(180), 60).move(-90, -90)) + out(sq(180), 60).move(-90, -90))
shape(0x2BBC, lambda: (fat(sq(180), 60).move(90, 90) - fat(sq(180), 60).move(-90, -90).grow(44)) + fat(sq(180), 60).move(-90, -90))
_lx = lambda r, w=50: line((-r, -r), (r, r), w=w) + line((-r, r), (r, -r), w=w)
shape(0x2BBD, lambda: out(sq(H + 25)) + _lx(135)); shape(0x2BBE, lambda: ring_() + _lx(105)); shape(0x2BBF, lambda: ring_(C + 6) + _lx(94, 88))


def cusp(r, q=0.20):
    """Four-pointed star with hollow, curved sides."""
    s = S(0, r)
    for i in range(4):
        a = 90 - 90 * i
        s.C(*at(r * 0.42, a), *at(r * 0.42, a - 90), *at(r, a - 90))
    return inside(s)


shape(0x2BCC, lambda: cusp(330).grow(8)); shape(0x2BCD, lambda: cusp(330).grow(8).rot(45))
shape(0x2BCE, lambda: out(cusp(330), 54)); shape(0x2BCF, lambda: out(cusp(330), 54).rot(45))
shape(0x2BD0, lambda: out(sq(200)) + union(line(at(120, a), at(320, a), w=58) for a in (0, 90, 180, 270)))
shape(0x2BD1, lambda: out(dia(400), 60) + _char("question", 0.52, 58))
shape(0x2BFF, lambda: rect(-95, -330, 95, 330) + rect(-95, 210, 230, 330) + rect(-95, -330, 230, -210))


def _char(name, k, w):
    """A letter or sign at k times its size and line width w, centred on (0, 0)."""
    from solid import reference
    a = ink(B(name, reference()), w / k)
    x0, y0, x1, y1 = a.box
    return a.move(-(x0 + x1) / 2, -(y0 + y1) / 2).scale(k)


# ================================================================ crosses, saltires, spokes
def spokes(n, r, w, a0=90, r0=0, cap=0.0):
    """n straight arms of width w. cap: corner radius of the ends."""
    b = rect(r0, -w / 2, r, w / 2)
    if cap:
        b = b.shrink(cap).grow(cap)
    return around(b, n, a0) + (dsc(w * 0.5) if not r0 else Area())


for _i, _w in enumerate((40, 66, 92, 120, 152, 188, 226)):
    shape(0x1F7A1 + _i, lambda w=_w: spokes(4, 290, w, 0, cap=9))
    shape(0x1F7A8 + _i, lambda w=_w: spokes(4, 330, w, 45, cap=9))
for _i, _w in enumerate((50, 72, 96, 122, 150, 178)):
    shape(0x1F7AF + _i, lambda w=_w: spokes(5, 310, w, cap=9).move(0, -20))
for _i, _w in enumerate((50, 72, 94, 118, 142, 168)):
    shape(0x1F7B5 + _i, lambda w=_w: spokes(6, 310, w, cap=9))
for _i, _w in enumerate((44, 62, 80, 100, 122)):
    shape(0x1F7BB + _i, lambda w=_w: spokes(8, 310, w, cap=9))
shape(0x271A, lambda: spokes(4, 300, 190, 0, cap=14)); shape(0x2719, lambda: out(spokes(4, 270, 200, 0), 54) + spokes(4, 200, 60, 0))
shape(0x271B, lambda: spokes(4, 310, 130, 0, 95, cap=12)); shape(0x271C, lambda: spokes(4, 310, 190, 0, 118, cap=12))
_lat = lambda w, e=0: rect(-w / 2 - e, -330 - e, w / 2 + e, 330 + e) + rect(-215 - e, 110 - w / 2 - e, 215 + e, 110 + w / 2 + e)
shape(0x271D, lambda: _lat(120).shrink(12).grow(12))
shape(0x271E, lambda: out(_lat(130), 46) + (_lat(130).grow(23).move(48, -48) - _lat(130).grow(22)))
shape(0x271F, lambda: _lat(68) + out(_lat(196), 46))
_malt = lambda: around(poly([(18, 0), (300, 175), (232, 0), (300, -175)]), 4, 0).grow(10)
shape(0x2720, _malt)
shape(0x2721, lambda: out(tri(320), 58) + out(tri(320, 270), 58))
shape(0x274C, lambda: spokes(4, 370, 150, 45, cap=24)); shape(0x274E, lambda: fat(sq(H + 45)) - spokes(4, 290, 106, 45, cap=20))
_heavy = lambda pts, w: ink([_path(pts)], w)
_tick = ((-250, -30), (-90, -200), (260, 240))
shape(0x2714, lambda: _heavy(_tick, 124)); shape(0x2705, lambda: _heavy(_tick, 168) - _heavy(_tick, 76))
shape(0x2718, lambda: ink([S(-210, -260).C(-60, -100, 80, 120, 250, 260), S(-180, 230).L(190, -230)], 122))
shape(0x2795, lambda: spokes(4, 270, 118, 0, cap=22)); shape(0x2796, lambda: rect(-270, -59, 270, 59).shrink(22).grow(22))
shape(0x2797, lambda: rect(-270, -59, 270, 59).shrink(22).grow(22) + dsc(76).move(0, 200) + dsc(76).move(0, -200))
shape(0x1F7F0, lambda: rect(-270, 60, 270, 178).shrink(22).grow(22) + rect(-270, -178, 270, -60).shrink(22).grow(22))
shape(0x2756, lambda: around(dia(118).move(0, 190), 4).grow(8))

# ================================================================ stars
Q5 = 0.42
five = lambda r=300, q=Q5: star(5, r, q).move(0, -20)
shape(0x2B50, lambda: out(five(330, 0.46))); shape(0x2B51, lambda: five(205, 0.44).grow(14)); shape(0x2B52, lambda: out(five(215, 0.48), 50))
shape(0x2BE8, lambda: fat(five(290)) & half(0)); shape(0x2BE9, lambda: fat(five(290)) & half(180))
shape(0x2BEA, lambda: half_in(five(300), half(0))); shape(0x2BEB, lambda: half_in(five(300), half(180)))
shape(0x2727, lambda: out(star(4, 320, 0.36), 60))
_sp = lambda r: star(4, r, 0.32).grow(8)
shape(0x2728, lambda: _sp(230).move(-60, -40) + _sp(115).move(190, 190) + _sp(100).move(185, -230))
shape(0x2729, lambda: five(340) - five(268, 0.40).move(-14, 16))
shape(0x272A, lambda: dsc(335) - star(5, 250, Q5).grow(6)); shape(0x272B, lambda: fat(five(300), 50) - dsc(72).move(0, -20))
shape(0x272C, lambda: out(five(320, 0.5), 54) + dsc(78).move(0, -20))
shape(0x272D, lambda: out(five(345, 0.46), 42) + five(215, 0.44)); shape(0x272E, lambda: out(five(345, 0.48), 58) + five(200, 0.46))


def pinwheel(n, r, q, w=50, side=1, a0=90):
    """Outlined star with one half of every point filled."""
    a = star(n, r, q, a0)
    return out(a, w) + union(poly([(0, 0), at(r, a0 + 360 * i / n), at(r * q, a0 + 360 * i / n - side * 180 / n)]) for i in range(n))


shape(0x272F, lambda: pinwheel(5, 325, 0.46).move(0, -20))
shape(0x2730, lambda: out(five(300, 0.46), 48) + (five(300, 0.46).grow(24).move(46, -46) - five(300, 0.46).grow(23)))
shape(0x2731, lambda: spokes(6, 320, 128, cap=14)); shape(0x2732, lambda: spokes(6, 325, 104, r0=112, cap=12))
shape(0x2733, lambda: spokes(8, 320, 62, cap=10)); shape(0x2734, lambda: star(8, 320, 0.48).grow(8)); shape(0x2735, lambda: pinwheel(8, 330, 0.62, 42))
shape(0x2736, lambda: star(6, 325, 0.40).grow(8)); shape(0x2737, lambda: star(8, 330, 0.30).grow(8)); shape(0x2738, lambda: star(8, 330, 0.64).grow(8))
shape(0x2739, lambda: star(12, 325, 0.66).grow(6)); shape(0x273A, lambda: spokes(16, 325, 40, cap=6) + dsc(110))
_st = {0x1F7C0: (3, 330, .16), 0x1F7C1: (3, 330, .24), 0x1F7C2: (3, 330, .34), 0x1F7C4: (4, 325, .18), 0x1F7C5: (4, 325, .28), 0x1F7C6: (4, 325, .46),
       0x1F7C9: (5, 325, .30), 0x1F7CA: (5, 325, .54), 0x1F7CB: (6, 325, .48), 0x1F7CC: (6, 325, .58), 0x1F7CE: (8, 325, .40), 0x1F7CF: (8, 325, .55),
       0x1F7D0: (8, 325, .74), 0x1F7D2: (12, 325, .50), 0x1F7D3: (12, 325, .76)}
for _u, (_n, _r, _q) in _st.items():
    shape(_u, lambda n=_n, r=_r, q=_q: star(n, r, q).grow(8).move(0, -40 if n == 3 else -20 if n == 5 else 0))
shape(0x1F7C3, lambda: pinwheel(3, 355, 0.38).move(0, -50)); shape(0x1F7C7, lambda: pinwheel(4, 335, 0.44)); shape(0x1F7C8, lambda: pinwheel(4, 335, 0.44, side=-1))
shape(0x1F7CD, lambda: pinwheel(6, 330, 0.56, 46)); shape(0x1F7D1, lambda: pinwheel(8, 335, 0.70, 38)); shape(0x1F7D4, lambda: pinwheel(12, 345, 0.74, 28))
shape(0x1F7D5, lambda: ring_(300, 58) + out(tri(180).move(0, -22), 54)); shape(0x1F7D6, lambda: dsc(330) - tri(215).move(0, -26))
shape(0x1F7D7, lambda: ring_(300, 58) + out(sq(122), 54)); shape(0x1F7D8, lambda: dsc(330) - sq(150))
shape(0x1F7D9, lambda: out(star(9, 320, 0.72), 54))


# ================================================================ asterisks and florettes made of drops and balloons
def drop(r0, r1, r):
    """A drop: point at r0, round end of radius r reaching r1."""
    c = r1 - r; b = math.degrees(math.acos(min(1, r / (c - r0))))
    p, q = (c + r * math.cos(rad(180 - b)), r * math.sin(rad(180 - b))), (c + r * math.cos(rad(180 - b)), -r * math.sin(rad(180 - b)))
    return poly([(r0, 0), p, (c, 0), q]) + disc(c, 0, r)


balloon = lambda r1, r, w=44: disc(r1 - r, 0, r) + rect(0, -w / 2, r1 - r, w / 2)
shape(0x2722, lambda: around(drop(0, 330, 78), 4).grow(6)); shape(0x2723, lambda: around(balloon(325, 80), 4)); shape(0x2724, lambda: around(balloon(330, 112, 80), 4))
shape(0x2725, lambda: around(rect(0, -24, 260, 24) + disc(270, 0, 56) + disc(204, 62, 56) + disc(204, -62, 56), 4))
shape(0x273B, lambda: around(drop(0, 330, 60), 6, 90).grow(6)); shape(0x273C, lambda: around(drop(80, 335, 74), 6, 90)); shape(0x273D, lambda: around(drop(0, 335, 88), 6, 90).grow(4))
shape(0x273E, lambda: around(drop(66, 338, 86), 3, 90) + around(drop(66, 338, 86).outline(44), 3, 30))
_pet = lambda n, r1, r: around(disc(r1 - r, 0, r), n, 90) + dsc(r1 - r)
shape(0x273F, lambda: _pet(5, 325, 126) - dsc(82)); shape(0x2740, lambda: _pet(5, 325, 130).outline(56) + dsc(78))
shape(0x2741, lambda: _pet(8, 335, 88) - (_pet(8, 335, 88).shrink(44) - _pet(8, 262, 62)) - dsc(70))
shape(0x2742, lambda: ring_(312, 50) + (star(8, 265, 0.66) - dsc(92)))
shape(0x2743, lambda: around(drop(0, 338, 96) - (drop(0, 338, 96).shrink(40) & rect(-900, -900, 900, 0)), 6, 90))
shape(0x2749, lambda: around(balloon(330, 88, 52), 6, 90)); shape(0x274A, lambda: around(drop(0, 330, 50), 8, 90)); shape(0x274B, lambda: around(drop(0, 335, 72), 8, 90))
shape(0x2747, lambda: around(drop(120, 325, 40), 8, 90) + dsc(56)); shape(0x2748, lambda: around(drop(110, 335, 60), 8, 90) + dsc(70))


def _flake(branches, w, r=320):
    arm = [S(0, 0).L(r, 0)]
    for at_, q in branches:
        arm += [S(at_ + q * 0.62, s * q).L(at_, 0) for s in (1, -1)]
    return around(ink(arm, w), 6, 90)


shape(0x2744, lambda: _flake([(170, 100)], 50)); shape(0x2745, lambda: around(ink([S(0, 0).L(200, 0)], 46) + union(drop(190, 330 - 34 * abs(k), 34).rot(0) if k == 0 else drop(0, 140, 30).rot(48 * k).move(185, 0) for k in (-1, 0, 1)), 6, 90))
shape(0x2746, lambda: _flake([(110, 84), (218, 84)], 56, 300))

# ================================================================ shadowed boxes
shape(0x274D, lambda: ring_(270, 50) + (dsc(295).move(48, -48) - dsc(296)))
for _u, _s in ((0x274F, -1), (0x2750, 1)):
    shape(_u, lambda s=_s: out(sq(230), 54) + (sq(257).move(92, 92 * s) - sq(257).grow(34)))
for _u, _s in ((0x2751, -1), (0x2752, 1)):
    shape(_u, lambda s=_s: out(sq(230), 54) + (union(sq(257).move(k, k * s) for k in range(0, 97, 8)) - sq(256)))

# ================================================================ coloured circles and squares: hatched as in heraldry
_dots = lambda step=112, r=34, ox=0.0: union(disc(x * step + (step / 2 if y % 2 else 0) + ox, y * step * 0.86, r) for x in range(-4, 5) for y in range(-4, 5))
TONE = {"red": lambda: stripes(90, 108, 50), "blue": lambda: stripes(0, 108, 50), "green": lambda: stripes(-45, 108, 50), "purple": lambda: stripes(45, 108, 50),
        "yellow": _dots, "brown": lambda: stripes(45, 112, 46) + stripes(-45, 112, 46),
        "orange": lambda: stripes(90, 172, 46) + union(disc(86 + 172 * x, 92 * y, 32) for x in range(-4, 4) for y in range(-4, 5))}
for _i, _c in enumerate(("orange", "yellow", "green", "purple", "brown")):
    shape(0x1F7E0 + _i, lambda c=_c: filled_with(dsc(317), TONE[c]() & dsc(265 if c in ("yellow", "orange") else 317)))
for _i, _c in enumerate(("red", "blue", "orange", "yellow", "green", "purple", "brown")):
    shape(0x1F7E5 + _i, lambda c=_c: filled_with(sq(300), TONE[c]() & sq(250 if c in ("yellow", "orange") else 300)))

# ================================================================ ornamental punctuation
_low = lambda R: (R.asc + R.desc) / 2


def _query(e=0):
    """A heavy question mark, grown by e."""
    from solid import reference
    st = [q for q in B("question", reference()) if not isinstance(q, Dot)]
    return ink(st, 128 + 2 * e).move(-_bounds(st)[2] / 2, -330) + disc(0, -262, 74 + e)


def _bang(e=0):
    return poly([(-74, 270), (74, 270), (44, -110), (-44, -110)]).grow(16 + e) + disc(0, -262, 74 + e)


shape(0x2753, _query); shape(0x2757, _bang)
shape(0x2754, lambda: _query(8).outline(42)); shape(0x2755, lambda: _bang(8).outline(42))
shape(0x2762, lambda: drop(-160, 340, 120).rot(90) + disc(0, -250, 88))


def heart(k=1.0):
    s = S(0, -275).C(-80, -180, -305, -60, -305, 110).C(-305, 220, -230, 280, -150, 280).C(-75, 280, -25, 235, 0, 170)
    s.C(25, 235, 75, 280, 150, 280).C(230, 280, 305, 220, 305, 110).C(305, -60, 80, -180, 0, -275)
    return inside(s).scale(k)


for _n, _u, _k in (("heart", 0x2665, 0.88), ("uni2764", 0x2764, 1.06)):       # ♥ ❤ were many-sided; they now share the round shape of ♡
    symbols.G[_n] = (_u, (lambda f: lambda P: (f(P), "O", "O"))(frozen(f"u{_u:X}", lambda R, k=_k: (lambda a: a.move(-a.box[0], R.cap / 2))(heart(k)))), )
shape(0x2763, lambda: heart(0.78).move(0, 125) + disc(0, -230, 92)); shape(0x2765, lambda: heart().rot(90))
_floral = lambda: heart(0.86).move(0, -70) + ink([S(0, 120).C(10, 210, 60, 280, 170, 290)], 46) + (inside(S(30, 215).C(-50, 330, -160, 340, -260, 270).C(-200, 200, -90, 170, 30, 215)))
shape(0x2766, _floral); shape(0x2767, lambda: _floral().rot(90)); shape(0x2619, lambda: _floral().rot(-90))


def comma6(k=1.0):
    """A heavy comma: round head with a tail curling down to the left."""
    return disc(0, 60, 112).scale(k) + inside(S(112, 60).C(120, -90, 40, -190, -90, -230).L(-108, -190).C(-30, -150, 10, -90, 0, -30).L(112, 60)).scale(k)


shape(0x275C, comma6, lambda R: R.cap - 230); shape(0x275B, lambda: comma6().rot(180), lambda R: R.cap - 230)
_two = lambda a: a.move(-150, 0) + a.move(150, 0)
shape(0x275E, lambda: _two(comma6()), lambda R: R.cap - 230); shape(0x275D, lambda: _two(comma6().rot(180)), lambda R: R.cap - 230)
shape(0x275F, comma6, lambda R: 60); shape(0x2760, lambda: _two(comma6()), lambda R: 60)
shape(0x1F676, lambda: _two(comma6(0.86).rot(180)).scale(1.0), lambda R: R.cap - 210); shape(0x1F677, lambda: _two(comma6(0.86)), lambda R: R.cap - 210); shape(0x1F678, lambda: _two(comma6(0.86)), lambda R: 50)
shape(0x2758, lambda: rect(-18, -350, 18, 350)); shape(0x2759, lambda: rect(-45, -350, 45, 350))
shape(0x2761, lambda: ink([S(150, 330).C(-40, 330, -60, 250, -60, 160), S(150, 330).C(130, 200, 130, -60, 100, -200).C(70, -330, -120, -340, -180, -230)], 60) + disc(-90, 190, 130) + rect(-90, 270, 180, 345))


def crescent(w, bow=150, h=430, flat=0.0):
    """A bracket curve, thick in the middle and thin at the ends (opening to the right)."""
    o = S(0, h).C(-bow * 1.25, h * 0.55, -bow * 1.25, -h * 0.55, 0, -h).C(-bow * 1.25 + w, -h * (0.50 - flat), -bow * 1.25 + w, h * (0.50 - flat), 0, h)
    return inside(o).grow(16)


shape(0x2768, lambda: crescent(95), _low); shape(0x2769, lambda: crescent(95).mirror(), _low)
shape(0x276A, lambda: crescent(120, 95), _low); shape(0x276B, lambda: crescent(120, 95).mirror(), _low)
_ang = lambda x, h, w, e: poly([(x, h), (-x, 0), (x, -h), (x + e, -h), (-x + w, 0), (x + e, h)]).grow(12)
shape(0x276C, lambda: _ang(80, 400, 92, 24), _low); shape(0x276D, lambda: _ang(80, 400, 92, 24).mirror(), _low)
shape(0x2770, lambda: _ang(100, 400, 190, 70), _low); shape(0x2771, lambda: _ang(100, 400, 190, 70).mirror(), _low)
shape(0x276E, lambda: _ang(90, 270, 160, 130)); shape(0x276F, lambda: _ang(90, 270, 160, 130).mirror())
_tort = lambda: ink([_path(((80, 410), (-40, 300), (-40, -300), (80, -410)))], 44)
shape(0x2772, _tort, _low); shape(0x2773, lambda: _tort().mirror(), _low)
_brace = lambda: ink([S(100, 400).C(-20, 400, 0, 330, 0, 220).C(0, 100, 0, 40, -80, 0).C(0, -40, 0, -100, 0, -220).C(0, -330, -20, -400, 100, -400)], 78)
shape(0x2774, _brace, _low); shape(0x2775, lambda: _brace().mirror(), _low)
add(0x27B0, lambda P: (lambda r, y: [S(-r * 1.9, y - r * 0.5).C(-r * 0.6, y - r * 0.5, r * 1.0, y - r * 0.1, r * 0.9, y + r * 0.75).C(r * 0.8, y + r * 1.5, -r * 0.8, y + r * 1.5, -r * 0.9, y + r * 0.75).C(-r * 1.0, y - r * 0.1, r * 0.6, y - r * 0.5, r * 1.9, y - r * 0.5)])(P.nw * 0.32, P.cap * 0.42), cap=88)


def _loop2(P):
    r = P.nw * 0.30; y = P.cap * 0.40; d = r * 1.75
    s = S(-d - r * 1.7, y - r * 0.5)
    for i, c in enumerate((-d, d)):
        s.C(c - r * 0.6, y - r * 0.5, c + r * 1.0, y - r * 0.1, c + r * 0.9, y + r * 0.75).C(c + r * 0.8, y + r * 1.5, c - r * 0.8, y + r * 1.5, c - r * 0.9, y + r * 0.75)
        e = d - r * 0.2 if i == 0 else c + r * 1.7
        s.C(c - r * 1.0, y - r * 0.1, c + r * 0.6, y - r * 0.5, *((0, y - r * 0.5) if i == 0 else (e, y - r * 0.5)))
    return [s]


add(0x27BF, _loop2, cap=84)
