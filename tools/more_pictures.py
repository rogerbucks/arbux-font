"""Pictographs: Miscellaneous Symbols, the pictures among the Dingbats, planets and astrology (Unicode coverage, batch 2).

Pictures are solid shapes (solid.py), drawn round (0, 0) about 600 units tall, and their lines follow the weight. Signs made
of a few lines (planets, zodiac, trigrams, notes) are strokes, so they get bolder with the text.
Imported in glyphs.py after more_technical.py.
"""
import math
import symbols
from accents import _shift
from glyphs import S, Dot, pr
from more_shapes import (L, around, at, dia, drop, dsc, fat, five, heart, inside, line,
                         ngon, out, poly, rect, ring_, shape, sq, star, tri, union, _char)
from more_symbols import gap, gapb, rot
from more_technical import at_mid
from solid import PACKED, Area, disc, ink, pill
from symbols import arc, circle
from symbols import poly as spoly

T = 52                                   # line width inside pictures
pic = lambda *st, w=T: ink(list(st), w)
box_ = lambda x0, y0, x1, y1, r=14: rect(x0, y0, x1, y1).shrink(r).grow(r)
cover = lambda a, b, g=30: (a - b.grow(g)) + b                       # b in front of a, with a clear edge round it


def bw(black, white, fn, w=T, **how):
    """A black picture and its outlined twin. fn() -> (silhouette, lines drawn on it)."""
    shape(black, lambda: (lambda a, l: a - l)(*fn()), **how)
    shape(white, lambda: (lambda a, l: a.outline(w) + (l & a))(*fn()), **how)


# ================================================================ weather
_dome = lambda r=290: (dsc(r) & rect(-900, 0, 900, 900)) - union(disc(x, 0, r / 6 + 2, r / 9) for x in (-r * 5 / 6, -r / 2, -r / 6, r / 6, r / 2, r * 5 / 6))
_umb = lambda: _dome().move(0, 20) + pic(S(0, 310).L(0, 280)) + pic(S(0, 60).L(0, -220).C(0, -320, 130, -320, 130, -220))
shape(0x2602, _umb)
shape(0x2614, lambda: _umb().scale(0.80).move(0, -80) + union(drop(0, 105, 27).rot(-90).move(x, y) for x, y in ((-235, 330), (-85, 345), (85, 345), (235, 330))))
shape(0x26F1, lambda: _umb_beach())


def _umb_beach():
    a = _dome(280).rot(-18).move(30, 50) + pic(S(30, 60).L(-50, -240))
    return a + box_(-290, -300, 290, -240)


def _snowman(black, snow, hat=True):
    body = disc(0, -150, 175, 160) + disc(0, 95, 115)
    a = body
    if not black:
        a = disc(0, -150, 175, 160).outline(50) - disc(0, 95, 85) + disc(0, 95, 115).outline(50)
    eyes = dsc(17).move(-38, 110) + dsc(17).move(38, 110) + dsc(20).move(0, -110) + dsc(20).move(0, -195)
    a = a - eyes if black else a + eyes
    a = cover(a, rect(-120, 185, 120, 228) + rect(-78, 200, 78, 335), 14) if hat else a
    a = a + pic(S(-165, -90).L(-290, 0), S(165, -90).L(290, 0), w=44)
    if snow:
        a = a + union(dsc(26).move(x, y) for x, y in ((-270, 250), (-215, 110), (270, 250), (215, 110), (-300, -190), (300, -190)))
    return a


shape(0x2603, lambda: _snowman(False, True)); shape(0x26C4, lambda: _snowman(False, False)); shape(0x26C7, lambda: _snowman(True, True))
shape(0x2604, lambda: dsc(120).move(-150, -150) + union(pic(S(*a).L(*b), w=48) for a, b in (((-20, -80), (290, 130)), ((-55, -20), (250, 290)), ((-110, 5), (80, 300)))))
_bolt = lambda k=1.0: poly([(70, 300), (-190, -30), (-20, -30), (-90, -300), (190, 60), (15, 60)]).scale(k)
at_mid(0x2607, lambda P: (lambda r: [S(r * 0.35, r).L(-r * 0.40, r * 0.05).L(r * 0.40, -r * 0.05).L(-r * 0.30, -r), S(-r * 0.30 + r * 0.05, -r + r * 0.48).L(-r * 0.30, -r).L(-r * 0.30 + r * 0.46, -r + r * 0.12)])(P.nw * 0.78))
at_mid(0x2608, lambda P: (lambda r: [S(-r * 0.80, -r).L(-r * 0.80, r).L(r * 0.70, r), S(r * 0.45, r * 0.62).L(-r * 0.20, 0).L(r * 0.40, -r * 0.10).L(-r * 0.10, -r), S(-r * 0.10 + r * 0.02, -r + r * 0.42).L(-r * 0.10, -r).L(-r * 0.10 + r * 0.42, -r + r * 0.12)])(P.nw * 0.78), cap=92)
_cloud = lambda: disc(-150, -20, 130) + disc(10, 60, 165) + disc(170, -20, 125) + rect(-150, -150, 170, 0)
_ray = lambda a, r0=165, r1=250: line(at(r0, a), at(r1, a), w=48)
shape(0x26C5, lambda: cover(dsc(125).move(120, 130) + union(_ray(a) for a in (-20, 25, 70, 115, 160)).move(120, 130), _cloud().scale(0.92).move(-40, -80), 26) - _cloud().scale(0.92).move(-40, -80).shrink(50))
shape(0x26C8, lambda: _cloud().move(0, 120).outline(52) + _bolt(0.40).move(0, -180) + pic(S(-150, -90).L(-215, -260), S(170, -90).L(105, -260), w=48))
shape(0x26C6, lambda: union(pic(S(x, y).L(x - 50, y - 115), w=46) for y in (290, 60, -170) for x in (-200, -65, 70, 205, 300) if x < 300))
shape(0x2668, lambda: disc(0, -130, 290, 150).outline(52) - rect(-170, -100, 170, 100) + union(ink([S(x, -130).C(x - 90, -30, x + 90, 60, x - 10, 170 + h)], 54) for x, h in ((-115, 40), (0, 110), (115, 40))))
shape(0x26F0, lambda: poly([(-320, -250), (-90, 180), (0, 50), (90, 220), (320, -250)]).grow(12) - poly([(90, 200), (30, 85), (75, 110), (95, 70), (125, 105), (148, 80)]))
shape(0x26F2, lambda: box_(-290, -300, 290, -240) + poly([(-240, -60), (240, -60), (170, -190), (-170, -190)]).grow(10) + pic(S(0, -40).L(0, 160), S(0, 160).C(-30, 290, -170, 290, -190, 60), S(0, 160).C(30, 290, 170, 290, 190, 60), S(-10, 130).C(-40, 170, -80, 140, -88, 30), S(10, 130).C(40, 170, 80, 140, 88, 30), w=44))

# ================================================================ planets, moon, zodiac: line signs
at_mid(0x2609, lambda P: [circle(0, 0, P.nw * 0.68), Dot(0, 0, pr(P) * 1.2)])


def node(P, up):
    """Ω-shaped moon node with a small ring at each foot."""
    r = P.nw * 0.52; q = P.nw * 0.17
    st = [arc(0, P.nw * 0.10, r, r * 1.05, 235, -55), circle(-r * 0.57 - q, -r * 0.86 - q * 0.10 + P.nw * 0.0, q), circle(r * 0.57 + q, -r * 0.86 - q * 0.10, q)]
    return st if up else rot(st, 180)


at_mid(0x260A, lambda P: node(P, True), cap=88); at_mid(0x260B, lambda P: node(P, False), cap=88)
at_mid(0x260C, lambda P: (lambda r: [circle(0, 0, r), S(r * 0.71, r * 0.71).L(r * 2.0, r * 2.0)])(P.nw * 0.38)); at_mid(0x260D, lambda P: (lambda r: [circle(-r * 1.4, -r * 1.4, r), circle(r * 1.4, r * 1.4, r), S(-r * 0.69, -r * 0.69).L(r * 0.69, r * 0.69)])(P.nw * 0.30))
at_mid(0x2613, lambda P: (lambda r: [S(-r, -r).L(r, r), S(-r, r).L(r, -r)])(P.nw * 0.74))
_cr = lambda P, y, w=0.27, h=0.27: [S(0, y).L(0, y - P.nw * (2 * h)), S(-P.nw * w, y - P.nw * h).L(P.nw * w, y - P.nw * h)]
_f = lambda P, r=0.42: (lambda r: [circle(0, P.nw * 0.42, r)] + _cr(P, P.nw * 0.42 - r, 0.30, 0.31))(P.nw * r)
at_mid(0x2640, _f); at_mid(0x2641, lambda P: rot(_f(P), 180))
at_mid(0x263F, lambda P: _shift(_f(P, 0.34), 0, -P.nw * 0.10) + [arc(0, P.nw * (0.32 + 0.34 + 0.36), P.nw * 0.36, P.nw * 0.36, 200, 340)], cap=96)


def male(P, r=0.42, k=1.0, x=0.0, y=0.0):
    r = P.nw * r; q = P.nw * 0.34; t = r * 0.71 + P.nw * 0.42 * k
    return _shift([circle(0, 0, r), S(r * 0.71, r * 0.71).L(t, t), S(t - q, t).L(t, t).L(t, t - q)], x, y)


at_mid(0x2642, lambda P: _shift(male(P), -P.nw * 0.2, -P.nw * 0.2))
at_mid(0x2643, lambda P: (lambda w: [S(-w * 0.95, w * 0.70).C(-w * 0.50, w * 1.35, w * 0.25, w * 1.0, w * 0.10, w * 0.35).C(0, -w * 0.05, -w * 0.5, -w * 0.35, -w * 0.95, -w * 0.45).L(w, -w * 0.45), S(w * 0.52, w * 0.45).L(w * 0.52, -w * 1.2)])(P.nw * 0.60))
at_mid(0x2644, lambda P: (lambda w: [S(-w * 0.35, w * 1.25).L(-w * 0.35, -w * 0.75), S(-w * 0.85, w * 0.85).L(w * 0.25, w * 0.85), S(-w * 0.35, w * 0.10).C(0, w * 0.55, w * 0.65, w * 0.45, w * 0.62, -w * 0.05).C(w * 0.60, -w * 0.45, w * 0.25, -w * 0.55, w * 0.28, -w * 0.90).C(w * 0.32, -w * 1.2, w * 0.60, -w * 1.2, w * 0.80, -w * 1.0)])(P.nw * 0.60))
at_mid(0x2645, lambda P: (lambda w: [S(-w, w * 1.1).L(-w, -w * 0.05), S(w, w * 1.1).L(w, -w * 0.05), S(-w, w * 0.52).L(w, w * 0.52), S(0, w * 1.1).L(0, -w * 0.50), circle(0, -w * 0.80, w * 0.30)])(P.nw * 0.58), cap=96)
_nept = lambda P: (lambda w: [S(-w, w * 1.15).L(-w, w * 0.60).C(-w, -w * 0.35, w, -w * 0.35, w, w * 0.60).L(w, w * 1.15), S(0, w * 1.15).L(0, -w * 1.15), S(-w * 0.50, -w * 0.72).L(w * 0.50, -w * 0.72)])(P.nw * 0.58)
at_mid(0x2646, _nept); at_mid(0x2647, lambda P: (lambda w: [S(-w * 0.60, -w * 1.15).L(-w * 0.60, w * 1.15).L(w * 0.10, w * 1.15).C(w * 0.95, w * 1.15, w * 0.95, w * 0.0, w * 0.10, 0).L(-w * 0.60, 0), S(-w * 0.60, -w * 1.15).L(w * 0.70, -w * 1.15)])(P.nw * 0.58))
at_mid(0x26E2, lambda P: (lambda r: [circle(0, -P.nw * 0.34, r), Dot(0, -P.nw * 0.34, pr(P)), S(0, r - P.nw * 0.34).L(0, P.nw * 0.86), S(-P.nw * 0.30, P.nw * 0.54).L(0, P.nw * 0.86).L(P.nw * 0.30, P.nw * 0.54)])(P.nw * 0.44))
_moon = lambda: disc(0, 0, 290) - disc(150, 0, 262, 270)
shape(0x263D, lambda: _moon().mirror().outline(56)); shape(0x263E, lambda: _moon().outline(56))
W_ = lambda P: P.nw * 0.60
zod = lambda uv, fn, cap=100: at_mid(uv, lambda P: fn(W_(P)), cap=cap)
zod(0x2648, lambda w: [S(-w, w * 0.35).C(-w * 1.15, w * 1.15, -w * 0.10, w * 1.30, 0, w * 0.10).L(0, -w * 1.1), S(w, w * 0.35).C(w * 1.15, w * 1.15, w * 0.10, w * 1.30, 0, w * 0.10)])
zod(0x2649, lambda w: [circle(0, -w * 0.40, w * 0.66), S(-w * 0.95, w * 1.1).C(-w * 0.60, w * 1.05, -w * 0.55, w * 0.26, 0, w * 0.26).C(w * 0.55, w * 0.26, w * 0.60, w * 1.05, w * 0.95, w * 1.1)])
zod(0x264A, lambda w: [arc(0, w * 1.55, w * 1.35, w * 0.62, 220, 320), arc(0, -w * 1.55, w * 1.35, w * 0.62, 140, 40), S(-w * 0.42, w * 0.95).L(-w * 0.42, -w * 0.95), S(w * 0.42, w * 0.95).L(w * 0.42, -w * 0.95)])
zod(0x264B, lambda w: [circle(-w * 0.66, w * 0.40, w * 0.30), circle(w * 0.66, -w * 0.40, w * 0.30)] + [S(-w * 0.95, w * 0.45).C(-w * 0.80, w * 1.05, w * 0.55, w * 1.05, w * 1.0, w * 0.62), S(w * 0.95, -w * 0.45).C(w * 0.80, -w * 1.05, -w * 0.55, -w * 1.05, -w * 1.0, -w * 0.62)], 88)
zod(0x264C, lambda w: [circle(-w * 0.62, -w * 0.35, w * 0.32), S(-w * 0.42, -w * 0.10).C(-w * 0.75, w * 0.50, -w * 0.62, w * 1.12, -w * 0.02, w * 1.12).C(w * 0.65, w * 1.12, w * 0.55, w * 0.45, w * 0.38, 0).C(w * 0.20, -w * 0.55, w * 0.30, -w * 1.1, w * 0.68, -w * 1.08).C(w * 0.85, -w * 1.06, w * 0.95, -w * 0.95, w * 1.0, -w * 0.82)], 96)
_mlegs = lambda w: [S(-w * 1.05, w * 0.95).C(-w * 0.90, w * 0.95, -w * 0.80, w * 0.85, -w * 0.80, w * 0.65).L(-w * 0.80, -w * 0.75), S(-w * 0.80, w * 0.65).C(-w * 0.75, w * 1.05, -w * 0.22, w * 1.05, -w * 0.22, w * 0.65).L(-w * 0.22, -w * 0.75)]
zod(0x264D, lambda w: _mlegs(w) + [S(-w * 0.22, w * 0.65).C(-w * 0.17, w * 1.05, w * 0.36, w * 1.05, w * 0.36, w * 0.65).L(w * 0.36, -w * 0.55).C(w * 0.36, -w * 0.95, w * 0.70, -w * 1.15, w * 1.05, -w * 1.15), S(w * 0.36, w * 0.25).C(w * 0.55, w * 0.62, w * 1.05, w * 0.50, w * 0.95, 0).C(w * 0.85, -w * 0.45, w * 0.40, -w * 0.85, w * 0.05, -w * 1.1)], 88)
zod(0x264F, lambda w: _mlegs(w) + [S(-w * 0.22, w * 0.65).C(-w * 0.17, w * 1.05, w * 0.36, w * 1.05, w * 0.36, w * 0.65).L(w * 0.36, -w * 0.55).C(w * 0.36, -w * 0.95, w * 0.70, -w * 0.98, w * 1.10, -w * 0.62), S(w * 0.72, -w * 0.62).L(w * 1.10, -w * 0.62).L(w * 1.06, -w * 1.0)], 88)
zod(0x264E, lambda w: [S(-w * 1.1, -w * 0.72).L(w * 1.1, -w * 0.72), S(-w * 1.1, -w * 0.12).L(-w * 0.38, -w * 0.12).C(-w * 0.85, w * 0.30, -w * 0.55, w * 0.95, 0, w * 0.95).C(w * 0.55, w * 0.95, w * 0.85, w * 0.30, w * 0.38, -w * 0.12).L(w * 1.1, -w * 0.12)])
zod(0x2650, lambda w: [S(-w, -w).L(w, w), S(w * 0.25, w).L(w, w).L(w, w * 0.25), S(-w * 0.75, w * 0.05).L(w * 0.05, -w * 0.75)])
zod(0x2651, lambda w: [S(-w * 1.05, w * 0.85).C(-w * 0.85, w * 0.95, -w * 0.62, w * 0.70, -w * 0.60, w * 0.30).L(-w * 0.55, -w * 0.45).L(-w * 0.55, w * 0.10).C(-w * 0.50, w * 0.85, w * 0.12, w * 1.15, w * 0.18, w * 0.45).L(w * 0.18, -w * 0.45).C(w * 0.18, -w * 0.95, -w * 0.05, -w * 1.15, -w * 0.38, -w * 1.15), circle(w * 0.58, -w * 0.42, w * 0.38)], 96)
_zig = lambda w, y: S(-w * 1.05, y - w * 0.18).L(-w * 0.62, y + w * 0.24).L(-w * 0.25, y - w * 0.18).L(w * 0.18, y + w * 0.24).L(w * 0.55, y - w * 0.18).L(w * 1.0, y + w * 0.24)
at_mid(0x2652, lambda P: [_zig(W_(P), s * max(P.nw * 0.24, gap(P) * 0.72)) for s in (1, -1)], cap=100)
zod(0x2653, lambda w: [S(-w * 0.85, w * 1.1).C(-w * 0.32, w * 0.50, -w * 0.32, -w * 0.50, -w * 0.85, -w * 1.1), S(w * 0.85, w * 1.1).C(w * 0.32, w * 0.50, w * 0.32, -w * 0.50, w * 0.85, -w * 1.1), S(-w * 0.85, 0).L(w * 0.85, 0)])
zod(0x26CE, lambda w: [S(-w * 0.68, w * 1.05).L(-w * 0.68, 0).C(-w * 0.68, -w * 1.2, w * 0.68, -w * 1.2, w * 0.68, 0).L(w * 0.68, w * 1.05), S(-w * 1.15, w * 0.12).C(-w * 0.70, w * 0.62, -w * 0.35, w * 0.55, 0, w * 0.25).C(w * 0.35, -w * 0.05, w * 0.70, -w * 0.12, w * 1.15, w * 0.38)])

# ================================================================ gender, marriage, asteroids
at_mid(0x26A2, lambda P: _shift(_f(P, 0.36), -P.nw * 0.30, 0) + _shift(_f(P, 0.36), P.nw * 0.30, 0), cap=80)
at_mid(0x26A3, lambda P: male(P, 0.36, 1.0, -P.nw * 0.45, -P.nw * 0.10) + male(P, 0.36, 1.0, P.nw * 0.05, -P.nw * 0.34), cap=80)
at_mid(0x26A4, lambda P: _shift(_f(P, 0.36), -P.nw * 0.34, -P.nw * 0.10) + male(P, 0.36, 1.0, P.nw * 0.14, P.nw * 0.32), cap=80)
at_mid(0x26A5, lambda P: _f(P, 0.38)[1:] + male(P, 0.38, 0.9, 0, P.nw * 0.42), cap=92)
_mst = lambda P, r=0.40: male(P, r, 1.4) + [S(P.nw * 0.36, P.nw * 0.66).L(P.nw * 0.66, P.nw * 0.36)]
at_mid(0x26A6, lambda P: _shift(_mst(P), -P.nw * 0.2, -P.nw * 0.2), cap=92)
def _trans(P):
    r = P.nw * 0.34; t = P.nw * 0.86; q = P.nw * 0.28
    st = [circle(0, 0, r)] + _cr(P, -r, 0.24, 0.26)
    for x in (1, -1):
        st += [S(x * r * 0.71, r * 0.71).L(x * t, t), S(x * (t - q), t).L(x * t, t).L(x * t, t - q)]
    return st + [S(-P.nw * 0.30, P.nw * 0.56).L(-P.nw * 0.56, P.nw * 0.30)]


at_mid(0x26A7, _trans, cap=80)
_vm = lambda P: (lambda r, t: [circle(0, 0, r), S(0, r).L(0, t), S(-P.nw * 0.26, t - P.nw * 0.26).L(0, t).L(P.nw * 0.26, t - P.nw * 0.26), S(-P.nw * 0.26, r + P.nw * 0.24).L(P.nw * 0.26, r + P.nw * 0.24)])(P.nw * 0.40, P.nw * 1.20)
at_mid(0x26A8, lambda P: _shift(_vm(P), 0, -P.nw * 0.38), cap=88); at_mid(0x26A9, lambda P: rot(_vm(P), -90), cap=88)
_rings = lambda P, d: [circle(-d, 0, P.nw * 0.40), circle(d, 0, P.nw * 0.40)]
at_mid(0x26AD, lambda P: _rings(P, P.nw * 0.26)); at_mid(0x26AE, lambda P: _rings(P, P.nw * 0.46) + [S(-P.nw * 0.16, -P.nw * 0.55).L(P.nw * 0.16, P.nw * 0.55)], cap=88); at_mid(0x26AF, lambda P: _rings(P, P.nw * 0.62) + [S(-P.nw * 0.22, 0).L(P.nw * 0.22, 0)])
at_mid(0x26B2, lambda P: [circle(0, P.nw * 0.34, P.nw * 0.44), S(0, -P.nw * 0.10).L(0, -P.nw * 0.90)])
at_mid(0x26B3, lambda P: [arc(0, P.nw * 0.34, P.nw * 0.44, P.nw * 0.44, 170, -90)] + _cr(P, -P.nw * 0.10, 0.30, 0.36)); at_mid(0x26B4, lambda P: [spoly([(0, P.nw * 0.88), (P.nw * 0.42, P.nw * 0.38), (0, -P.nw * 0.12), (-P.nw * 0.42, P.nw * 0.38)])] + _cr(P, -P.nw * 0.12, 0.30, 0.34))
_star8 = lambda r, n=4, a0=0: [S(*at(r, a0 + 180 * i / n)).L(*at(r, a0 + 180 + 180 * i / n)) for i in range(n)]
at_mid(0x26B5, lambda P: _shift(_star8(P.nw * 0.44, 3, 90), 0, P.nw * 0.42) + _cr(P, -P.nw * 0.02, 0.30, 0.36)); at_mid(0x26B6, lambda P: [S(-P.nw * 0.60, P.nw * 0.10).L(-P.nw * 0.60, -P.nw * 0.30).L(P.nw * 0.60, -P.nw * 0.30).L(P.nw * 0.60, P.nw * 0.10), S(-P.nw * 0.36, P.nw * 0.82).L(0, P.nw * 0.05).L(P.nw * 0.36, P.nw * 0.82), S(0, P.nw * 0.05).L(0, P.nw * 0.72)], cap=88)
at_mid(0x26B7, lambda P: [circle(0, -P.nw * 0.52, P.nw * 0.34), S(0, -P.nw * 0.18).L(0, P.nw * 0.90), S(P.nw * 0.42, P.nw * 0.86).L(0, P.nw * 0.40).L(P.nw * 0.42, P.nw * 0.02)])
at_mid(0x26B8, lambda P: (lambda r: [S(P.nw * 0.25, P.nw * 0.92).C(-P.nw * 0.62, P.nw * 0.92, -P.nw * 0.62, -P.nw * 0.10, P.nw * 0.25, -P.nw * 0.10).C(-P.nw * 0.18, P.nw * 0.20, -P.nw * 0.18, P.nw * 0.62, P.nw * 0.25, P.nw * 0.92)] + _shift(_cr(P, -P.nw * 0.02, 0.30, 0.36), -P.nw * 0.05, 0))(0))
at_mid(0x26B9, lambda P: _star8(P.nw * 0.62, 3, 0)); at_mid(0x26BA, lambda P: [S(-P.nw * 0.62, -P.nw * 0.46).L(P.nw * 0.62, -P.nw * 0.46), S(-P.nw * 0.46, P.nw * 0.56).L(0, -P.nw * 0.46).L(P.nw * 0.46, P.nw * 0.56)])
at_mid(0x26BB, lambda P: [S(-P.nw * 0.62, P.nw * 0.46).L(P.nw * 0.62, P.nw * 0.46), S(-P.nw * 0.46, -P.nw * 0.56).L(0, P.nw * 0.46).L(P.nw * 0.46, -P.nw * 0.56)])
at_mid(0x26BC, lambda P: [spoly([(-P.nw * 0.40, -P.nw * 0.10), (P.nw * 0.40, -P.nw * 0.10), (P.nw * 0.40, P.nw * 0.70), (-P.nw * 0.40, P.nw * 0.70)]), S(-P.nw * 0.66, -P.nw * 0.60).L(P.nw * 0.66, -P.nw * 0.60)])
_cir = lambda P, y=0.40, r=0.34, x=0.0: circle(P.nw * x, P.nw * y, P.nw * r)
# later asteroids and the trans-Neptunian points of astrology
at_mid(0x2BC9, lambda P: _shift(_nept(P)[:1], 0, P.nw * 0.16) + [S(0, P.nw * 0.82).L(0, -P.nw * 0.24), _cir(P, -0.52, 0.28)], cap=92)
at_mid(0x2BD2, lambda P: [S(0, P.nw * 1.0).L(0, -P.nw * 1.0)] + [S(-P.nw * 0.44, P.nw * y).L(P.nw * 0.44, P.nw * y) for y in (0.44, 0, -0.44)])
_bowl_ = lambda P, y=0.42, r=0.52: arc(0, P.nw * y, P.nw * r, P.nw * r, 180, 360)
at_mid(0x2BD3, lambda P: [_bowl_(P), _cir(P, 0.56, 0.24)] + _cr(P, -P.nw * 0.10, 0.28, 0.36), cap=96); at_mid(0x2BD4, lambda P: [_cir(P, -0.42, 0.42), S(-P.nw * 0.52, P.nw * 0.92).C(-P.nw * 0.10, P.nw * 0.90, 0, P.nw * 0.60, 0, 0).C(0, P.nw * 0.60, P.nw * 0.10, P.nw * 0.90, P.nw * 0.52, P.nw * 0.92)])
at_mid(0x2BD5, lambda P: [_cir(P, 0.30, 0.34), arc(0, P.nw * 0.30, P.nw * 0.70, P.nw * 0.70, 190, 350), S(-P.nw * 0.34, -P.nw * 0.86).L(P.nw * 0.34, -P.nw * 0.86)], cap=92); at_mid(0x2BD6, lambda P: [_cir(P, 0, 0.60), arc(P.nw * 0.60, 0, P.nw * 0.62, P.nw * 0.72, 125, 235)], cap=92)
at_mid(0x2BD7, lambda P: [_cir(P, -0.44, 0.44), S(0, 0).L(0, P.nw * 0.96), S(-P.nw * 0.30, P.nw * 0.66).L(0, P.nw * 0.96).L(P.nw * 0.30, P.nw * 0.66), S(-P.nw * 0.30, P.nw * 0.28).L(P.nw * 0.30, P.nw * 0.28)], cap=92)
at_mid(0x2BD8, lambda P: [S(-P.nw * 0.74, P.nw * 0.70).L(-P.nw * 0.34, P.nw * 0.70).L(-P.nw * 0.34, -P.nw * 0.70).L(-P.nw * 0.74, -P.nw * 0.70), S(P.nw * 0.74, P.nw * 0.70).L(P.nw * 0.34, P.nw * 0.70).L(P.nw * 0.34, -P.nw * 0.70).L(P.nw * 0.74, -P.nw * 0.70), Dot(0, 0, pr(P))])
at_mid(0x2BD9, lambda P: [arc(0, P.nw * 0.62, P.nw * 0.30, P.nw * 0.30, 200, -90), S(0, P.nw * 0.32).L(0, -P.nw * 0.10), S(-P.nw * 0.44, P.nw * 0.10).L(P.nw * 0.44, P.nw * 0.10), S(0, -P.nw * 0.10).L(-P.nw * 0.44, -P.nw * 0.90), S(0, -P.nw * 0.10).L(P.nw * 0.44, -P.nw * 0.90)], cap=100)
at_mid(0x2BDA, lambda P: (lambda w: [S(-w, w * 1.1).C(-w * 0.2, w * 0.8, w * 0.9, w * 0.4, w * 0.6, -w * 0.1).C(w * 0.4, -w * 0.4, -w * 0.4, -w * 0.4, -w * 0.6, -w * 0.1).C(-w * 0.9, w * 0.4, w * 0.2, w * 0.8, w, w * 1.1), S(0, -w * 0.32).L(0, -w * 1.1), S(-w * 0.45, -w * 0.75).L(w * 0.45, -w * 0.75)])(P.nw * 0.62), cap=92)
at_mid(0x2BDB, lambda P: [_cir(P, -0.52, 0.32), S(0, -P.nw * 0.20).L(0, P.nw * 0.90), S(0, P.nw * 0.90).C(P.nw * 0.60, P.nw * 0.90, P.nw * 0.60, P.nw * 0.30, 0, P.nw * 0.30)]); at_mid(0x2BDC, lambda P: [_cir(P, -0.52, 0.32), S(0, -P.nw * 0.20).L(0, P.nw * 0.90).L(P.nw * 0.44, P.nw * 0.50).L(P.nw * 0.44, P.nw * 0.92)])
at_mid(0x2BDD, lambda P: [S(-P.nw * 0.10, P.nw * 0.96).C(P.nw * 0.60, P.nw * 0.80, P.nw * 0.60, P.nw * 0.10, -P.nw * 0.10, -P.nw * 0.06).C(P.nw * 0.22, P.nw * 0.22, P.nw * 0.22, P.nw * 0.70, -P.nw * 0.10, P.nw * 0.96)] + _shift(_cr(P, P.nw * 0.02, 0.30, 0.42), P.nw * 0.16, 0))
shape(0x2BDE, lambda: dia(200).move(0, 110) + rect(-28, -310, 28, 0) + rect(-120, -236, 120, -180))
at_mid(0x2BDF, lambda P: [arc(0, P.nw * 0.60, P.nw * 0.62, P.nw * 0.66, 190, 350), S(-P.nw * 0.61, P.nw * 0.49).C(-P.nw * 0.40, P.nw * 0.16, P.nw * 0.40, P.nw * 0.16, P.nw * 0.61, P.nw * 0.49)] + _cr(P, -P.nw * 0.06, 0.30, 0.34), cap=92)
at_mid(0x2BE0, lambda P: (lambda j: _shift(j, -P.nw * 0.34, P.nw * 0.05) + _shift(_f(P, 0.30), P.nw * 0.62, -P.nw * 0.15))([S(-P.nw * 0.45, P.nw * 0.60).C(-P.nw * 0.20, P.nw * 0.95, P.nw * 0.22, P.nw * 0.75, P.nw * 0.12, P.nw * 0.35).C(P.nw * 0.05, P.nw * 0.05, -P.nw * 0.20, -P.nw * 0.10, -P.nw * 0.45, -P.nw * 0.18).L(P.nw * 0.60, -P.nw * 0.18), S(P.nw * 0.32, P.nw * 0.30).L(P.nw * 0.32, -P.nw * 0.70)]), cap=84)
at_mid(0x2BE1, lambda P: [arc(0, P.nw * 0.30, P.nw * 0.52, P.nw * 0.56, 40, 320), S(-P.nw * 0.02, P.nw * 0.62).L(-P.nw * 0.02, -P.nw * 0.92), S(-P.nw * 0.30, -P.nw * 0.60).L(P.nw * 0.28, -P.nw * 0.60)]); at_mid(0x2BE2, lambda P: [S(0, -P.nw * 0.55).L(0, P.nw * 0.96), S(-P.nw * 0.30, P.nw * 0.66).L(0, P.nw * 0.96).L(P.nw * 0.30, P.nw * 0.66), S(-P.nw * 0.32, P.nw * 0.14).L(P.nw * 0.32, P.nw * 0.14), arc(0, -P.nw * 1.05, P.nw * 0.60, P.nw * 0.50, 165, 15)])
at_mid(0x2BE3, lambda P: [arc(0, P.nw * 0.30, P.nw * 0.62, P.nw * 0.62, 200, -20), S(0, P.nw * 0.92).L(0, -P.nw * 0.92), S(-P.nw * 0.30, -P.nw * 0.50).L(P.nw * 0.30, -P.nw * 0.50)]); at_mid(0x2BE4, lambda P: [S(-P.nw * 0.74, P.nw * 0.60).C(-P.nw * 0.45, P.nw * 0.98, 0, P.nw * 0.78, -P.nw * 0.08, P.nw * 0.36).C(-P.nw * 0.15, P.nw * 0.05, -P.nw * 0.45, -P.nw * 0.10, -P.nw * 0.74, -P.nw * 0.18).L(P.nw * 0.86, -P.nw * 0.18), S(P.nw * 0.16, P.nw * 0.62).L(P.nw * 0.16, -P.nw * 0.86), S(P.nw * 0.56, P.nw * 0.62).L(P.nw * 0.56, -P.nw * 0.86)], cap=92)
at_mid(0x2BE5, lambda P: [_cir(P, 0.16, 0.34), S(-P.nw * 0.36, P.nw * 0.90).L(-P.nw * 0.20, P.nw * 0.46), S(P.nw * 0.36, P.nw * 0.90).L(P.nw * 0.20, P.nw * 0.46), S(0, P.nw * 0.50).L(0, -P.nw * 0.92), S(-P.nw * 0.28, -P.nw * 0.56).L(P.nw * 0.28, -P.nw * 0.56)], cap=88)
at_mid(0x2BE6, lambda P: [spoly([(-P.nw * 0.52, -P.nw * 0.86), (P.nw * 0.52, -P.nw * 0.86), (0, 0)]), S(0, 0).L(0, P.nw * 0.92), S(-P.nw * 0.30, P.nw * 0.62).L(0, P.nw * 0.92).L(P.nw * 0.30, P.nw * 0.62)]); at_mid(0x2BE7, lambda P: [S(0, P.nw * 0.86).L(0, -P.nw * 0.86), arc(0, P.nw * 1.06, P.nw * 0.62, P.nw * 0.82, 200, 340), arc(0, -P.nw * 1.06, P.nw * 0.62, P.nw * 0.82, 160, 20)])
at_mid(0x2BF0, lambda P: [arc(-P.nw * 0.98, 0, P.nw * 0.62, P.nw * 0.92, 65, -65), arc(P.nw * 0.98, 0, P.nw * 0.62, P.nw * 0.92, 115, 245), S(-P.nw * 0.36, 0).L(P.nw * 0.36, 0)]); at_mid(0x2BF1, lambda P: [_cir(P, 0.42, 0.44), S(0, -P.nw * 0.02).L(0, -P.nw * 0.92), S(-P.nw * 0.30, -P.nw * 0.62).L(0, -P.nw * 0.92).L(P.nw * 0.30, -P.nw * 0.62)])
at_mid(0x2BF2, lambda P: [arc(-P.nw * 0.24, P.nw * 0.34, P.nw * 0.40, P.nw * 0.40, 20, 250), S(P.nw * 0.10, P.nw * 0.62).L(P.nw * 0.10, 0).L(P.nw * 0.62, -P.nw * 0.62), S(-P.nw * 0.36, 0).L(P.nw * 0.44, 0)], cap=100)
_rq = lambda P, w=0.62, y0=-0.20, y1=0.72: spoly([(-P.nw * w, P.nw * y0), (P.nw * w, P.nw * y0), (P.nw * w, P.nw * y1), (-P.nw * w, P.nw * y1)])
at_mid(0x2BF3, lambda P: [_rq(P), S(-P.nw * 0.50, -P.nw * 0.80).L(0, -P.nw * 0.20).L(P.nw * 0.50, -P.nw * 0.80)])
_xx = lambda P: [S(-P.nw * 0.80, -P.nw * 0.50).L(0, P.nw * 0.50).L(P.nw * 0.80, -P.nw * 0.50), S(-P.nw * 0.80, P.nw * 0.50).L(0, -P.nw * 0.50).L(P.nw * 0.80, P.nw * 0.50)]
at_mid(0x2BF5, _xx); at_mid(0x2BF4, lambda P: _xx(P) + [S(-P.nw * 0.80, s * P.nw * 0.50).L(P.nw * 0.80, s * P.nw * 0.50) for s in (1, -1)], cap=92)
at_mid(0x2BF6, lambda P: [_rq(P), S(0, -P.nw * 0.20).L(0, -P.nw * 0.70), S(-P.nw * 0.50, -P.nw * 0.70).L(P.nw * 0.50, -P.nw * 0.70)]); at_mid(0x2BF7, lambda P: [S(-P.nw * 0.55, P.nw * 0.70).L(P.nw * 0.55, -P.nw * 0.60), S(P.nw * 0.55, P.nw * 0.70).L(-P.nw * 0.55, -P.nw * 0.60), S(-P.nw * 0.62, -P.nw * 0.60).L(P.nw * 0.62, -P.nw * 0.60)])
at_mid(0x2BF8, lambda P: [S(-P.nw * 0.66, P.nw * 0.20).L(P.nw * 0.66, P.nw * 0.20), S(0, P.nw * 0.80).L(0, P.nw * 0.20).L(-P.nw * 0.50, -P.nw * 0.70), S(0, P.nw * 0.20).L(P.nw * 0.50, -P.nw * 0.70)])
_o2 = lambda P, d, y=0.0, r=0.28: [circle(-d, P.nw * y, P.nw * r), circle(d, P.nw * y, P.nw * r)]
at_mid(0x2BF9, lambda P: _o2(P, P.nw * 0.28, -0.42) + [S(-P.nw * 0.56, P.nw * y).L(P.nw * 0.56, P.nw * y) for y in (0.24, 0.24 + gapb(P) / P.nw)], cap=80)
at_mid(0x2BFA, lambda P: _o2(P, P.nw * 0.30, 0, 0.30)); at_mid(0x2BFB, lambda P: _o2(P, P.nw * 0.56, 0, 0.28) + [S(-P.nw * 0.28, 0).L(P.nw * 0.28, 0)]); at_mid(0x2BFC, lambda P: rot(_o2(P, P.nw * 0.30, 0, 0.30), 90))
at_mid(0x2BFD, lambda P: rot(_o2(P, P.nw * 0.30, 0, 0.30), 90) + [S(0, P.nw * 0.60).L(0, P.nw * 1.12), S(-P.nw * 0.24, P.nw * 0.88).L(0, P.nw * 1.12).L(P.nw * 0.24, P.nw * 0.88)]); at_mid(0x2BFE, lambda P: [S(-P.nw * 0.55, -P.nw * 0.55).L(P.nw * 0.55, -P.nw * 0.55).L(P.nw * 0.55, P.nw * 0.55)])

# ================================================================ trigrams, digrams, monograms
def bars(uv, rows, w=280, h=68, step=150):
    """rows: from the top, 1 whole line, 0 broken."""
    def fn():
        n = len(rows)
        return union(rect(-w, y - h / 2, w, y + h / 2) - (Area() if r else rect(-w * 0.17, y - h, w * 0.17, y + h)) for r, y in ((r, ((n - 1) / 2 - i) * step) for i, r in enumerate(rows)))
    shape(uv, fn)


for _i in range(8):
    bars(0x2630 + _i, [(0b111, 0b011, 0b101, 0b001, 0b110, 0b010, 0b100, 0b000)[_i] >> (2 - k) & 1 for k in range(3)], step=185)
bars(0x268A, [1]); bars(0x268B, [0])
for _u, _r in ((0x268C, (1, 1)), (0x268D, (0, 1)), (0x268E, (1, 0)), (0x268F, (0, 0))):
    bars(_u, _r, step=185)

# ================================================================ religion and politics
at_mid(0x2625, lambda P: [arc(0, P.nw * 0.44, P.nw * 0.34, P.nw * 0.46, -90, 270), S(0, 0).L(0, -P.nw * 0.92), S(-P.nw * 0.56, -P.nw * 0.10).L(P.nw * 0.56, -P.nw * 0.10)])
_vb = lambda P, k=0.94: S(0, P.nw * k).L(0, -P.nw * k)
at_mid(0x2626, lambda P: [_vb(P), S(-P.nw * 0.28, P.nw * 0.62).L(P.nw * 0.28, P.nw * 0.62), S(-P.nw * 0.60, P.nw * 0.20).L(P.nw * 0.60, P.nw * 0.20), S(-P.nw * 0.30, -P.nw * 0.32).L(P.nw * 0.30, -P.nw * 0.60)]); at_mid(0x2628, lambda P: [_vb(P), S(-P.nw * 0.40, P.nw * 0.50).L(P.nw * 0.40, P.nw * 0.50), S(-P.nw * 0.60, P.nw * 0.06).L(P.nw * 0.60, P.nw * 0.06)])
at_mid(0x2627, lambda P: [_vb(P), S(0, P.nw * 0.94).C(P.nw * 0.56, P.nw * 0.98, P.nw * 0.56, P.nw * 0.28, 0, P.nw * 0.32), S(-P.nw * 0.58, P.nw * 0.20).L(P.nw * 0.58, -P.nw * 0.74), S(P.nw * 0.58, P.nw * 0.20).L(-P.nw * 0.58, -P.nw * 0.74)], cap=96)
shape(0x2629, lambda: rect(-230, -30, 230, 30) + rect(-30, -230, 30, 230) + around(rect(210, -110, 270, 110), 4) + union(rect(-14, -50, 14, 50).move(x, y) + rect(-50, -14, 50, 14).move(x, y) for x in (-140, 140) for y in (-140, 140)))
shape(0x262A, lambda: (dsc(290) - disc(85, 0, 235)).move(-20, 0) + star(5, 120, 0.42, 0).move(130, 0))
shape(0x262B, lambda: rect(-30, -230, 30, 220) + dia(80).move(0, 260) + pic(S(-75, 220).C(-190, 110, -190, -110, -60, -200), S(75, 220).C(190, 110, 190, -110, 60, -200), S(-170, 210).C(-330, 80, -330, -130, -150, -245), S(170, 210).C(330, 80, 330, -130, 150, -245), w=50))
shape(0x262C, lambda: rect(-24, -290, 24, 300) + poly([(-24, 300), (24, 300), (60, 170), (0, 130), (-60, 170)]) + ring_(135, 44) + (disc(0, 40, 300, 330) - disc(0, 90, 235, 330) - rect(-60, -330, 60, 400)))
shape(0x262D, lambda: (dsc(270).move(30, 10) - disc(-25, 45, 235)) - rect(-400, -30, -60, 500) + pic(S(175, -175).L(260, -270), S(-150, 150).L(230, -230), w=62) + poly([(-250, 130), (-130, 250), (-70, 190), (-190, 70)]))
shape(0x262E, lambda: ring_(270, 62) + line((0, 270), (0, -270), w=58) + line((0, 0), at(270, 225), w=58) + line((0, 0), at(270, 315), w=58))
shape(0x262F, lambda: dsc(310).outline(46) + ((dsc(290) & rect(-900, -900, 900, 0)) + (disc(-145, 0, 145)) - disc(145, 0, 145)) - disc(-145, 0, 44) + disc(145, 0, 44))
shape(0x2638, lambda: ring_(225, 52) + dsc(62) + around(rect(0, -21, 230, 21) + disc(275, 0, 36), 8))
at_mid(0x2670, lambda P: [S(0, P.nw * 0.84).L(0, -P.nw * 0.84), S(-P.nw * 0.62, P.nw * 0.10).L(P.nw * 0.62, P.nw * 0.10)] + [S(*a).L(*b) for a, b in (((-P.nw * 0.22, P.nw * 0.84), (P.nw * 0.22, P.nw * 0.84)), ((-P.nw * 0.22, -P.nw * 0.84), (P.nw * 0.22, -P.nw * 0.84)), ((-P.nw * 0.62, P.nw * 0.32), (-P.nw * 0.62, -P.nw * 0.12)), ((P.nw * 0.62, P.nw * 0.32), (P.nw * 0.62, -P.nw * 0.12)))])
shape(0x2671, lambda: rect(-30, -250, 30, 250) + rect(-190, 30, 190, 90) + union(dia(62).move(x, y) for x, y in ((0, 285), (0, -285), (-215, 60), (215, 60))) + union(dsc(26).move(x, y) for x, y in ((-105, 165), (105, 165), (-105, -45), (105, -45))))

# ================================================================ faces and hands
_face = lambda smile: disc(-95, 80, 34, 48) + disc(95, 80, 34, 48) + (ink([arc(0, -10, 150, 140, 205, 335)], 52) if smile else ink([arc(0, -210, 150, 130, 150, 30)], 52))
shape(0x2639, lambda: ring_(280, 58) + _face(False)); shape(0x263A, lambda: ring_(280, 58) + _face(True)); shape(0x263B, lambda: dsc(309) - _face(True))


def _pointing():
    """Hand pointing right: cuff, fist and index finger. Returns silhouette and lines."""
    a = pill(20, 95, 285, 95, 96) + soft_(rect(-150, -165, 90, 143), 50) + pill(-60, 120, 20, 185, 90)
    a = a + union(pill(40, y, 110, y, 84) for y in (10, -65, -132)) + rect(-300, -150, -180, 125)
    lines = union(line((55, y), (165, y), w=30) for y in (48, -28, -98)) + line((-165, -170), (-165, 145), w=30)
    return a, lines


soft_ = lambda a, r: a.shrink(r).grow(r)


def _hand_lines(rot_=0, mir=False):
    def fn():
        a, l = _pointing()
        a, l = (a.mirror(), l.mirror()) if mir else (a, l)
        return (a.rot(rot_), l.rot(rot_)) if rot_ else (a, l)
    return fn


bw(0x261B, 0x261E, _hand_lines(), 44); bw(0x261A, 0x261C, _hand_lines(0, True), 44)
_white = lambda fn, w=44: (lambda: (lambda a, l: a.outline(w) + (l & a))(*fn()))
shape(0x261D, _white(_hand_lines(90))); shape(0x261F, _white(_hand_lines(-90)))
_fingers = ((-140, 175, 0), (-48, 235, 0), (48, 225, 0), (138, 160, 0))


def _palm():
    a = soft_(rect(-185, -290, 185, 40), 90) + union(pill(x, -20, x * 1.12, y, 92) for x, y, _ in _fingers) + pill(140, -150, 285, 40, 92)
    return a, union(line((x, 20), (x * 1.05, 120), w=28) for x in (-94, 0, 93))


shape(0x270B, _white(_palm))


def _fist():
    a = soft_(rect(-205, -220, 205, 180), 80) + union(pill(x, 60, x, 165, 100) for x in (-155, -52, 52, 155)) + rect(-130, -290, 130, -150)
    l = union(line((x, 60), (x, 230), w=30) for x in (-104, 0, 104)) + line((-205, 20), (120, 20), w=32) + line((60, -50), (205, -50), w=32) + line((60, -50), (100, 20), w=32)
    return a, l


shape(0x270A, _white(_fist))


def _victory():
    a = soft_(rect(-170, -290, 170, 20), 80) + pill(-60, -20, -130, 265, 100) + pill(40, -20, 130, 265, 100) + pill(130, -60, 130, 10, 100)
    l = line((70, 0), (70, -90), w=30) + line((-150, -70), (75, -90), w=32) + line((-150, -70), (-20, -10), w=32)
    return a, l


shape(0x270C, _white(_victory))
_pencil = lambda: (lambda a, l: (a, l))(poly([(-300, 0), (-170, 72), (300, 72), (300, -72), (-170, -72)]), line((-170, 72), (-170, -72), w=34) + line((215, 72), (215, -72), w=34) + line((-170, 0), (215, 0), w=30))
_pen = lambda deg: (lambda: (lambda a, l: (a.outline(44) + (l & a) + (a & rect(-400, -100, -235, 100))).rot(deg))(*_pencil()))
shape(0x270F, _pen(180)); shape(0x2710, _pen(225))


def _writing():
    pen = pill(-250, -230, 210, 290, 62)
    a = soft_(rect(-20, -190, 300, 90), 60) + pill(-110, -60, 60, 50, 84) + pill(-130, -140, 40, -60, 84)
    return cover(pen, a, 0) - (a - a.outline(44)) + line((-300, -285), (-60, -285), w=40)


shape(0x270D, _writing)

# ================================================================ things
shape(0x260E, lambda: _phone(True)); shape(0x260F, lambda: _phone(False))


def _phone(black):
    set_ = ink([S(-245, 130).C(-200, 235, 200, 235, 245, 130)], 96) + disc(-235, 115, 72, 58) + disc(235, 115, 72, 58)
    body = poly([(-125, 130), (125, 130), (260, -120), (260, -240), (-260, -240), (-260, -120)]).shrink(20).grow(20)
    if black:
        return cover(body, set_, 26) - dsc(82).move(0, -70) + dsc(36).move(0, -70)
    return (body.outline(48) - set_.grow(4)) + set_.outline(42) + ringed_(0, -80, 60, 42)


ringed_ = lambda x, y, r, w: ring_(r, w).move(x, y)
shape(0x2706, lambda: ring_(280, 56) + (ink([arc(130, 110, 230, 230, 150, 300)], 72) + pill(-85, 130, -20, 150, 84) + pill(150, -85, 170, -20, 84)).move(-60, -50).scale(0.9))
shape(0x2707, lambda: ring_(280, 56) + dsc(48) + union(dsc(74).move(*at(150, a)) for a in (90, 210, 330)) - union(dsc(24).move(*at(150, a)) for a in (90, 210, 330)))
shape(0x2615, lambda: (rect(-240, -200, 130, 90).shrink(40).grow(40) + rect(-240, 0, 130, 90)) + (disc(135, -30, 130, 105) - disc(135, -30, 76, 52) - rect(-300, -300, 100, 300)) + box_(-290, -300, 180, -245) + union(ink([S(x, 140).C(x - 60, 200, x + 60, 240, x, 310)], 46) for x in (-160, -55, 50)))
shape(0x26FE, lambda: fat(sq(270)) - (disc(-20, 10, 190, 190) & rect(-300, -300, 300, 110)) - (disc(150, 30, 90, 80) - disc(150, 30, 45, 36)) - box_(-215, -235, 175, -190))
_shogi = lambda: poly([(0, 300), (190, 190), (240, -270), (-240, -270), (-190, 190)])
shape(0x2616, lambda: out(_shogi(), 60)); shape(0x2617, lambda: fat(_shogi(), 60)); shape(0x26C9, lambda: out(_shogi(), 60).rot(180)); shape(0x26CA, lambda: fat(_shogi(), 60).rot(180))
shape(0x2618, lambda: union(heart(0.50).move(0, 150).rot(a) for a in (0, 118, 242)) + ink([S(0, 0).C(10, -140, 50, -230, 110, -300)], 46))
shape(0x2698, lambda: around(disc(88, 0, 62), 5, 90).move(0, 160) - dsc(42).move(0, 160) + pic(S(0, 60).L(0, -290), w=46) + _leaf(0, -210, 35, 230) + _leaf(0, -210, 145, 230))


def _leaf(x, y, deg, k):
    return inside(S(0, 0).C(k * 0.25, k * 0.40, k * 0.65, k * 0.36, k, 0).C(k * 0.65, -k * 0.36, k * 0.25, -k * 0.40, 0, 0)).rot(deg).move(x, y)


shape(0x269C, lambda: inside(S(0, 330).C(120, 180, 120, 60, 40, -60).L(-40, -60).C(-120, 60, -120, 180, 0, 330)) + union((inside(S(60, -60).C(100, 100, 180, 190, 270, 130).C(350, 60, 270, -40, 190, 10).C(230, 40, 200, 80, 170, 50).C(130, 10, 120, -30, 120, -60).L(60, -60))).scale(s, 1) for s in (1, -1)) + box_(-170, -125, 170, -75) + poly([(-34, -130), (34, -130), (60, -230), (0, -320), (-60, -230)]) + union(ink([S(90, -140).C(100, -210, 150, -230, 200, -200)], 46).scale(s, 1) for s in (1, -1)))


def _skull():
    a = disc(0, 130, 175, 165) + rect(-95, -80, 95, 60).shrink(20).grow(20)
    a = a - disc(-70, 110, 48, 52) - disc(70, 110, 48, 52) - tri(40).move(0, 25) - rect(-46, -90, -26, -30) - rect(-10, -90, 10, -30) - rect(26, -90, 46, -30)
    bone = lambda s: pic(S(-250 * s, -130).L(250 * s, -290), w=46) + union(dsc(36).move(x * s, y) for x, y in ((-258, -100), (-272, -158), (258, -320), (272, -262)))
    return a + cover(bone(1), Area()) + bone(-1)


shape(0x2620, _skull)
at_mid(0x2621, lambda P: (lambda w: [S(-w * 0.62, w * 1.15).L(w * 0.10, w * 1.15).C(w * 0.95, w * 1.15, w * 0.85, w * 0.40, w * 0.20, w * 0.20).C(-w * 0.60, -w * 0.05, w * 0.95, -w * 0.10, w * 0.40, -w * 0.62).C(w * 0.15, -w * 0.86, -w * 0.1, -w * 1.0, -w * 0.25, -w * 1.2)])(P.nw * 0.58))
_sector = lambda r0, r1, a0, a1: (dsc(r1) - dsc(r0)) & poly([(0, 0), at(900, a0), at(900, (a0 + a1) / 2), at(900, a1)])
shape(0x2622, lambda: union(_sector(88, 300, a - 30, a + 30) for a in (90, 210, 330)) + dsc(56))


def _bio():
    ring3 = union(dsc(150).move(*at(150, a)) for a in (90, 210, 330)) - union(dsc(118).move(*at(178, a)) for a in (90, 210, 330)) - union(rect(-24, 0, 24, 400).move(0, 200).rot(a - 90) for a in (90, 210, 330))
    return ring3 - dsc(34) + (ring_(150, 40) - union(rect(-60, 0, 60, 300).rot(a) for a in (0, 120, 240)))


shape(0x2623, _bio)


def _serpent(h0, h1, amp, n, w, s=1):
    """A snake winding up a staff."""
    st = S(s * amp, h0); dy = (h1 - h0) / n
    for i in range(n):
        a = s * amp * (1 if i % 2 == 0 else -1)
        st.C(a, h0 + dy * (i + 0.5), -a, h0 + dy * (i + 0.5), -a, h0 + dy * (i + 1))
    return ink([st], w)


_wing = lambda: union(pill(30, 190 - 58 * i, 285 - 62 * i, 250 - 62 * i, 46) for i in range(3))
shape(0x2624, lambda: rect(-20, -320, 20, 240) + dsc(48).move(0, 285) + _wing() + _wing().mirror() + _serpent(-260, 60, 92, 3, 38) + _serpent(-260, 60, 92, 3, 38, -1))
shape(0x269A, lambda: rect(-22, -320, 22, 200) + dsc(50).move(0, 235) + _wing().move(0, -30) + _wing().mirror().move(0, -30) + _serpent(-250, 30, 80, 2, 42) + _serpent(-250, 30, 80, 2, 42, -1))
shape(0x2695, lambda: rect(-24, -320, 24, 320) + _serpent(-250, 190, 105, 3, 50) + disc(-128, 215, 58, 38))
_hammer = lambda: box_(-24, -330, 24, 200, 10) + box_(-125, 150, 125, 285, 14)
_pickaxe = lambda: box_(-24, -330, 24, 215, 10) + (disc(0, -40, 300, 310) - disc(0, -110, 330, 320) - rect(-900, -900, 900, 60))
shape(0x2692, lambda: _hammer().rot(45) + _pickaxe().rot(-45)); shape(0x26CF, lambda: _pickaxe().scale(1.06).rot(-45))
shape(0x2693, lambda: ringed_(0, 240, 52, 48) + rect(-27, -270, 27, 195) + box_(-120, 90, 120, 142, 12) + ink([arc(0, -20, 225, 250, 200, 340)], 58) + union(poly([(-290, -70), (-150, -90), (-240, 40)]).scale(s, 1) for s in (1, -1)))
_sword = lambda: poly([(-26, -110), (-26, 270), (0, 330), (26, 270), (26, -110)]) + box_(-100, -150, 100, -104, 10) + rect(-20, -290, 20, -140) + dsc(34).move(0, -300)
shape(0x2694, lambda: _sword().rot(42) + _sword().rot(-42))
shape(0x2696, lambda: rect(-24, -270, 24, 290) + box_(-150, -310, 150, -255, 10) + rect(-270, 190, 270, 238) + union(((disc(210, -60, 118, 100) & rect(0, -300, 400, -60)) + pic(S(210, 205).L(112, -60), S(210, 205).L(308, -60), w=34)).scale(s, 1) for s in (1, -1)))
shape(0x2697, lambda: disc(-70, 40, 165) - rect(-130, -10, 0, 30) + ink([S(-20, 190).C(80, 290, 200, 220, 290, -120)], 64) + pic(S(-150, -130).L(-215, -300), S(10, -130).L(75, -300), S(-260, -300).L(120, -300), w=48))
_gear = lambda n, r0, r1, w: dsc(r0) + around(poly([(0, w), (r1, w * 0.72), (r1, -w * 0.72), (0, -w)]), n, 90 / n)
shape(0x2699, lambda: _gear(8, 235, 315, 66).shrink(10).grow(10) - dsc(105)); shape(0x26ED, lambda: (_gear(8, 235, 315, 66).shrink(10).grow(10)).outline(54)); shape(0x26EE, lambda: _gear(8, 190, 250, 56).outline(50) + around(rect(240, -24, 330, 24), 4, 0))
shape(0x269B, lambda: dsc(48) + union(disc(0, 0, 315, 118).outline(42).rot(a) for a in (0, 60, 120)))
shape(0x269D, lambda: out(_penta(300), 44)); shape(0x26E4, lambda: _pentagram()); shape(0x26E7, lambda: _pentagram().rot(180))
_penta = lambda r: star(5, r, 0.62).move(0, -10)
_pentagram = lambda w=50: union(line(at(310, 90 + 144 * i), at(310, 90 + 144 * (i + 1)), w=w) for i in range(5)).move(0, -20)


def _interlaced(side):
    a = [(at(310, 90 + 144 * i), at(310, 90 + 144 * (i + 1))) for i in range(5)]
    r = Area()
    for i, (p, q) in enumerate(a):
        seg = line(p, q, w=48)
        for j, t in ((2, 0.38), (3, 0.62)):                         # goes under at one of its two crossings
            if (j == 2) == side:
                x, y = p[0] + (q[0] - p[0]) * t, p[1] + (q[1] - p[1]) * t
                seg = seg - dsc(52).move(x, y)
        r = r + seg
    return r.move(0, -20)


shape(0x26E5, lambda: _interlaced(True)); shape(0x26E6, lambda: _interlaced(False))
for _u, _s in ((0x269E, 1), (0x269F, -1)):
    at_mid(_u, lambda P, s=_s: [S(s * P.nw * 0.66, y * 0.12).L(-s * P.nw * 0.66, y) for y in (P.nw * 0.62, 0, -P.nw * 0.62)], cap=88)
shape(0x26B0, lambda: out(poly([(-90, 310), (90, 310), (200, 130), (110, -310), (-110, -310), (-200, 130)]), 58)); shape(0x26B1, lambda: (disc(0, 0, 205, 190) + rect(-85, 150, 85, 230) + rect(-95, -290, 95, -150)).outline(54) + box_(-150, 215, 150, 270, 12) + box_(-140, -315, 140, -262, 12))
shape(0x26BD, lambda: ring_(282, 50) + ngon(5, 105) + union(line(at(105, a), at(195, a), w=40) for a in (90, 162, 234, 306, 18)) + (union(ngon(5, 95, 270).move(*at(278, a)).rot(0) for a in (90, 162, 234, 306, 18)) & dsc(282)))
shape(0x26BE, lambda: ring_(282, 50) + (ringed_(-330, 0, 255, 38) + ringed_(330, 0, 255, 38) & dsc(280)) + union(line(at(210, a), at(300, a), w=30).move(s * 330, 0) for s, aa in ((-1, (-36, -12, 12, 36)), (1, (144, 168, 192, 216))) for a in aa))
shape(0x26BF, lambda: out(sq(270), 58) + ringed_(0, 110, 70, 52) + rect(-26, -190, 26, 50) + rect(0, -190, 105, -140) + rect(0, -95, 85, -48))


def _draught(black, king):
    k = lambda y: disc(0, y, 285, 130)
    n = 2 if king else 1; ys = [-90 + 130 * i - (35 if not king else 65) for i in range(n + 1)]
    a = k(ys[0]) + k(ys[-1]) + rect(-285, ys[0], 285, ys[-1])
    edge = union(k(y).edge(34) - rect(-900, y + 14, 900, 900) for y in ys[1:-1]) + k(ys[-1]).edge(34)
    if black:
        return a - (edge & a.shrink(4)) - k(ys[-1]).scale(0.62, 0.62, 0, ys[-1]).outline(24)
    return a.outline(46) + (edge & a) + k(ys[-1]).scale(0.55, 0.55, 0, ys[-1]).outline(30)


shape(0x26C0, lambda: _draught(False, False)); shape(0x26C1, lambda: _draught(False, True)); shape(0x26C2, lambda: _draught(True, False)); shape(0x26C3, lambda: _draught(True, True))
shape(0x26CB, lambda: out(sq(270)) + out(dia(215), 54)); shape(0x26DD, lambda: out(sq(265)) + line((-265, -265), (265, 265), w=54) + line((-265, 265), (265, -265), w=54)); shape(0x26DE, lambda: fat(sq(275)) - (dsc(225) - rect(-900, -30, 900, 30).rot(-45)))
at_mid(0x26CC, lambda P: (lambda r: [S(-r, -r * 0.8).L(r, r * 0.8), S(-r, r * 0.8).L(-r * 0.30, r * 0.24), S(r * 0.30, -r * 0.24).L(r, -r * 0.8)])(P.nw * 0.74)); shape(0x26D2, lambda: ring_(280, 56) + line((-130, -130), (130, 130), w=52) + line((-130, 130), (-52, 52), w=52) + line((52, -52), (130, -130), w=52))
_car = lambda: (poly([(-290, -90), (-290, 20), (-190, 45), (-110, 160), (110, 160), (200, 45), (290, 20), (290, -90)]).shrink(14).grow(14) - poly([(-140, 50), (-85, 122), (-15, 122), (-15, 50)]) - poly([(150, 50), (85, 122), (15, 122), (15, 50)])) - dsc(82).move(-165, -95) - dsc(82).move(165, -95) + dsc(58).move(-165, -95) + dsc(58).move(165, -95)
shape(0x26CD, lambda: _car().scale(0.78).move(0, 150) + out(tri(130).move(0, -205), 44) - rect(-10, -210, 10, -180))
shape(0x26D0, lambda: _car().scale(0.80).rot(12).move(0, 110) + union(ink([S(x - 60, -120).C(x + 40, -170, x - 100, -230, x + 10, -290)], 48) for x in (-120, 130)))
shape(0x26D1, lambda: (dsc(270) & rect(-900, -10, 900, 900)).move(0, -20) - rect(-30, 40, 30, 200) - rect(-80, 90, 80, 150) + box_(-320, -140, 320, -70, 18))
shape(0x26D3, lambda: union(((rect(-72, -100, 72, 100).shrink(60).grow(60)).outline(44)).move(x, y) for x in (-140, 140) for y in (215, 0, -215)) + union(rect(-22, -60, 22, 60).move(x, y) for x in (-140, 140) for y in (108, -108)))
shape(0x26D4, lambda: dsc(310) - box_(-200, -55, 200, 55))
_up2 = lambda h=235, w=54: rect(-w / 2, -h, w / 2, h - 60) + poly([(-88, h - 110), (0, h + 20), (88, h - 110)])
shape(0x26D5, lambda: _up2(290).move(-190, 0) + _up2(290).rot(180).move(190, 0) + pic(S(-80, 220).C(20, 100, -20, -100, 80, -220), w=48))
shape(0x26D6, lambda: fat(dia(330), 30) - _up2(130, 48).move(-88, 0) - _up2(130, 48).rot(180).move(88, 0)); shape(0x26D7, lambda: out(dia(330), 50) + _up2(130, 48).move(-88, 0) + _up2(130, 48).rot(180).move(88, 0))
_lane = lambda: pic(S(-230, 300).L(-230, 110).C(-230, 10, -110, 10, -110, -90).L(-110, -300), w=60)
shape(0x26D8, lambda: poly([(-300, 300), (300, 300), (300, -300), (-130, -300), (-130, -60), (-300, 90)]).shrink(14).grow(14) - union(rect(70, y, 115, y + 110) for y in (180, 0, -180, -360))); shape(0x26D9, lambda: _lane() + rect(240, -320, 296, 320) + union(rect(40, y, 92, y + 110) for y in (190, 10, -170, -300)))
shape(0x26DC, lambda: _lane().move(-30, 0) + pic(S(-20, 300).L(-20, 60), w=52) + rect(240, -320, 296, 320) + union(rect(85, y, 137, y + 110) for y in (190, 10, -170, -300)))
shape(0x26DA, lambda: union(poly([(290, 290), (290, 70), (70, 290)]).rot(a) for a in (0, 90, 180, 270)) + dia(105)); shape(0x26DB, lambda: fat(tri(310, 270).move(0, 70), 60) - tri(170, 270).move(0, 70))
shape(0x26DF, lambda: (box_(-310, -120, 90, 210) + (poly([(110, 120), (225, 120), (310, 0), (310, -120), (110, -120)]) - poly([(150, 80), (205, 80), (255, 5), (150, 5)]))) - dsc(82).move(-190, -140) - dsc(82).move(200, -140) + dsc(60).move(-190, -140) + dsc(60).move(200, -140))
shape(0x26E0, lambda: rect(-300, 235, 300, 290) + rect(245, -290, 300, 290) + poly([(-300, 235), (-60, 235), (-180, 20)]) + union(rect(60, y, 110, y + 95) for y in (90, -80, -250))); shape(0x26E1, lambda: rect(-300, -290, 300, -235) + rect(-300, -290, -245, 290) + poly([(-245, 260), (-245, 20), (-40, 140)]) + poly([(20, -235), (260, -235), (140, -30)]) + union(rect(-120 + d, -120 + d, -70 + d, -40 + d) for d in (120, 240)))
shape(0x26E3, lambda: dsc(215).move(0, -80) - dsc(130).move(0, -80) + rect(-36, 80, 36, 240) + dsc(52).move(-140, 250) + dsc(52).move(140, 250))
_shield = lambda: inside(S(-230, 290).L(230, 290).L(230, 20).C(230, -160, 90, -260, 0, -310).C(-90, -260, -230, -160, -230, 20).L(-230, 290))
shape(0x26E8, lambda: _shield().outline(50) + rect(-42, -160, 42, 190) + rect(-140, 0, 140, 84))
shape(0x26E9, lambda: poly([(-320, 290), (320, 290), (290, 215), (-290, 215)]) + rect(-250, 60, 250, 118) + rect(-200, -310, -138, 215) + rect(138, -310, 200, 215) + rect(-24, 118, 24, 215))
shape(0x26EA, lambda: poly([(-230, -290), (-230, -40), (-110, 40), (-110, 90), (0, 190), (110, 90), (110, 40), (230, -40), (230, -290)]).grow(8) - (disc(0, -170, 52) + rect(-52, -330, 52, -170)) - dsc(34).move(0, 55) + rect(-19, 180, 19, 330) + rect(-62, 250, 62, 288))
shape(0x26EB, lambda: out(poly([(-240, -270), (-240, 170), (-110, 170), (-110, 270), (110, 270), (110, 170), (240, 170), (240, -270)]), 58) - rect(-60, -330, 60, -170))
shape(0x26EC, lambda: union(dsc(66).move(x, y) for x, y in ((0, 160), (-185, -150), (185, -150)))); shape(0x26EF, lambda: ringed_(0, 0, 105, 44) + dsc(44) + around(rect(170, -23, 310, 23), 8))
shape(0x26F3, lambda: disc(0, -220, 290, 90) - disc(30, -205, 110, 30) + rect(8, -205, 52, 300) + poly([(50, 300), (260, 215), (50, 130)]))
shape(0x26F4, lambda: poly([(-310, -50), (310, -50), (225, -200), (-225, -200)]).grow(8) + box_(-190, -20, 190, 90) - union(rect(x - 26, 15, x + 26, 60) for x in (-115, 0, 115)) + box_(-70, 120, 70, 200) + ink([S(-310, -280).C(-230, -230, -180, -330, -100, -280).C(-20, -230, 20, -330, 100, -280).C(180, -230, 230, -330, 310, -280)], 44))
shape(0x26F5, lambda: poly([(-290, -140), (290, -140), (200, -270), (-200, -270)]).grow(10) + poly([(-20, 310), (-20, -100), (-250, -100)]) + poly([(25, 230), (25, -100), (235, -100)]))
shape(0x26F7, lambda: dsc(58).move(60, 250) + pic(S(20, 160).L(-60, 0).L(60, -70).L(-10, -190), w=76) + pic(S(10, 130).L(130, 60).L(230, 90), w=50) + pic(S(-280, -90).L(230, -290), S(230, 90).L(130, -190), w=42))
shape(0x26F8, lambda: poly([(-210, 270), (20, 270), (20, 60), (190, 10), (240, -110), (-210, -110)]).shrink(24).grow(24) + pic(S(-140, -110).L(-140, -210), S(140, -110).L(140, -210), w=46) + pic(S(-240, -220).L(230, -220).C(280, -220, 290, -180, 280, -150), w=46))
shape(0x26F9, lambda: dsc(62).move(-20, 255) + pic(S(-20, 140).L(-20, -60), w=100) + pic(S(-30, -70).L(-130, -290), S(-10, -70).L(80, -290), S(-20, 130).L(130, 40).L(170, -40), S(-20, 130).L(-160, 30), w=58) + dsc(66).move(200, -200))
shape(0x26FA, lambda: poly([(-310, -260), (-20, 260), (270, -260)]).grow(10) - poly([(-100, -270), (-20, 60), (60, -270)]) + pic(S(-20, 260).L(-50, 310), S(-20, 260).L(10, 310), w=40))
shape(0x26FB, lambda: ink([S(-200, 270).C(-60, 270, -60, 120, -110, 0).C(-60, -120, -60, -270, -200, -270).L(200, -270).C(60, -270, 60, -120, 110, 0).C(60, 120, 60, 270, 200, 270).L(-200, 270)], 60)); at_mid(0x26FC, lambda P: sum((_shift([S(-P.nw * 0.24, 0).L(P.nw * 0.24, 0), S(0, 0).L(0, P.nw * 0.46)], x * P.nw, y * P.nw) for x, y in ((0, 0.24), (-0.48, -0.60), (0.48, -0.60))), []))
shape(0x26FD, lambda: box_(-270, -300, 100, 290, 26) - box_(-205, 60, 35, 225, 10) + ink([S(110, -60).L(170, -60).L(170, -190).C(170, -270, 270, -270, 270, -190).L(270, 110).L(180, 220)], 50))
_pole = lambda: rect(-250, -310, -196, 310)
shape(0x2690, lambda: _pole() + out(rect(-220, 20, 230, 285), 54)); shape(0x26FF, lambda: _pole() + out(rect(-220, 0, 250, 285), 50) + rect(-220, 100, 250, 185))
shape(0x2708, lambda: _plane())
_plane = lambda: pill(-230, 0, 265, 0, 86) + poly([(60, 20), (-60, 300), (-120, 300), (-60, 20)]) + poly([(60, -20), (-60, -300), (-120, -300), (-60, -20)]) + poly([(-190, 0), (-250, 130), (-300, 130), (-270, 0), (-300, -130), (-250, -130)])
_nibf = lambda: (poly([(-60, 105), (130, 65), (300, 0), (130, -65), (-60, -105)]).grow(6) + rect(-290, -75, -90, 75), dsc(26).move(80, 0) + line((80, 0), (300, 0), w=20))
bw(0x2712, 0x2711, _nibf, 44)


# ================================================================ scissors: two blades crossing at a pivot, two handles
def _blade(deg, white=False, w=50):
    """Blade pointing right, turned by deg; its handle ring lies on the other side of the pivot."""
    b = poly([(-60, -27), (-60, 27), (310, 27), (335, 0), (250, -27)]) + pill(-130, 0, -50, 0, 54)
    h = disc(-205, 0, 105, 78)
    if white:
        return (b + h).outline(34) + (h.scale(0.52, 0.45, -205, 0)).outline(24), deg
    return b + h - disc(-205, 0, 56, 32), deg


def _scissors(up, low, white=False):
    a = _blade(0, white)[0].rot(low).move(0, 0); b = _blade(0, white)[0].flip().rot(up)
    r = a + b if not white else cover_line(a, b, low, up)
    return r - dsc(15)


def cover_line(a, b, low, up):
    fill = lambda f, d: (_blade(0)[0] + disc(-205, 0, 60, 36)).rot(d) if not f else (_blade(0)[0] + disc(-205, 0, 60, 36)).flip().rot(d)
    return (a - fill(True, up)) + b


shape(0x2702, lambda: _scissors(28, -28)); shape(0x2700, lambda: (_scissors(28, -28) - poly([(230, 90), (330, 150), (300, 200), (190, 130)]) - poly([(230, -90), (330, -150), (300, -200), (190, -130)])))
shape(0x2701, lambda: _scissors(40, -6)); shape(0x2703, lambda: _scissors(6, -40)); shape(0x2704, lambda: _scissors(28, -28, True))

# ================================================================ chess
def _chess(kind):
    """Silhouette and inner lines of a piece standing on a base."""
    base = box_(-205, -310, 205, -235, 14); foot = poly([(-165, -235), (165, -235), (115, -170), (-115, -170)])
    if kind == "pawn":
        a = dsc(88).move(0, 145) + inside(S(-55, 80).L(55, 80).C(60, -40, 100, -120, 150, -190).L(-150, -190).C(-100, -120, -60, -40, -55, 80)) + box_(-95, 45, 95, 92, 12)
        return a + foot + base, Area()
    if kind == "rook":
        a = rect(-120, -200, 120, 110) + poly([(-175, 110), (175, 110), (175, 270), (105, 270), (105, 200), (38, 200), (38, 270), (-38, 270), (-38, 200), (-105, 200), (-105, 270), (-175, 270)])
        return a + foot + base, line((-120, 90), (120, 90), w=30) + line((-120, -165), (120, -165), w=30)
    if kind == "bishop":
        a = inside(S(0, 265).C(90, 190, 140, 110, 125, 30).C(115, -30, 75, -60, 55, -80).L(-55, -80).C(-75, -60, -115, -30, -125, 30).C(-140, 110, -90, 190, 0, 265)) + dsc(38).move(0, 280)
        a = a + poly([(-60, -80), (60, -80), (125, -190), (-125, -190)]) + box_(-100, -110, 100, -66, 12)
        return a + foot + base, rect(-14, 30, 14, 165) + rect(-52, 84, 52, 112)
    if kind == "queen":
        pts = [(-250, 175), (-130, 215), (0, 250), (130, 215), (250, 175)]
        a = poly([(-250, 175), (-165, -30), (-130, 215), (-60, -10), (0, 250), (60, -10), (130, 215), (165, -30), (250, 175), (165, -190), (-165, -190)]).grow(10) + union(dsc(36).move(x, y + 22) for x, y in pts)
        return a + foot + base, line((-150, -120), (150, -120), w=30)
    if kind == "king":
        a = rect(-22, 130, 22, 330) + rect(-75, 225, 75, 268)
        a = a + inside(S(0, 130).C(60, 220, 260, 200, 245, 60).C(235, -30, 150, -80, 150, -190).L(-150, -190).C(-150, -80, -235, -30, -245, 60).C(-260, 200, -60, 220, 0, 130)) + disc(0, 100, 60, 90)
        return a + foot + base, line((-150, -125), (150, -125), w=30) + rect(-14, -110, 14, 40)
    a = inside(S(-40, 300).L(-15, 225).C(110, 220, 190, 90, 175, -190).L(-140, -190).C(-130, -80, 10, -50, 20, 50).C(-40, 0, -90, 0, -120, -10).L(-155, -50).C(-200, -40, -225, -5, -215, 25).C(-170, 90, -150, 190, -80, 235).L(-40, 300))
    return a.grow(6) + foot + base, dsc(20).move(-65, 140) + ink([S(20, 170).C(90, 130, 120, 40, 115, -100)], 24)


for _i, _k in enumerate(("king", "queen", "rook", "bishop", "knight", "pawn")):
    bw(0x265A + _i, 0x2654 + _i, lambda k=_k: _chess(k), 44, look=PACKED)

# ================================================================ cards, dice, music, recycling
_spade = lambda: heart(0.92).flip().move(0, 65) + poly([(-24, 0), (24, 0), (95, -300), (-95, -300)])
_club = lambda: dsc(122).move(0, 165) + dsc(122).move(-150, -45) + dsc(122).move(150, -45) + poly([(-24, 60), (24, 60), (95, -300), (-95, -300)]) + tri(110).move(0, 20)
shape(0x2660, _spade); shape(0x2664, lambda: _spade().outline(52)); shape(0x2663, _club); shape(0x2667, lambda: _club().outline(50))
shape(0x2661, lambda: heart(0.95).outline(58)); shape(0x2666, lambda: dia(320, 0.76)); shape(0x2662, lambda: dia(320, 0.76).outline(56))
_die = {1: ((0, 0),), 2: ((-1, 1), (1, -1)), 3: ((-1, 1), (0, 0), (1, -1)), 4: ((-1, 1), (1, 1), (-1, -1), (1, -1)), 5: ((-1, 1), (1, 1), (0, 0), (-1, -1), (1, -1)), 6: ((-1, 1), (-1, 0), (-1, -1), (1, 1), (1, 0), (1, -1))}
for _n, _p in _die.items():
    shape(0x267F + _n, lambda p=_p: out(rect(-265, -265, 265, 265).shrink(60).grow(60), 58) + union(dsc(48).move(x * 128, y * 128) for x, y in p))
for _i, _p in enumerate((((120, 0),), ((-120, 0), (120, 0)))):
    shape(0x2686 + _i, lambda p=_p: ring_() + union(dsc(50).move(*q) for q in p)); shape(0x2688 + _i, lambda p=_p: dsc(297) - union(dsc(56).move(*q) for q in p))
_nh = lambda x, y=-230: disc(0, 0, 98, 74).rot(20).move(x, y)
shape(0x2669, lambda: _nh(0) + rect(56, -210, 100, 320)); shape(0x266B, lambda: _nh(-150) + _nh(170, -190) + rect(-94, -210, -50, 230) + rect(226, -170, 270, 290) + poly([(-94, 290 - 130), (270, 350 - 130), (270, 350), (-94, 290)]))
shape(0x266C, lambda: _nh(-150) + _nh(170, -190) + rect(-94, -210, -50, 230) + rect(226, -170, 270, 290) + poly([(-94, 200), (270, 260), (270, 345), (-94, 285)]) + poly([(-94, 75), (270, 135), (270, 215), (-94, 155)]))
at_mid(0x266D, lambda P: [S(-P.nw * 0.34, P.nw * 1.05).L(-P.nw * 0.34, -P.nw * 0.85).C(P.nw * 0.10, -P.nw * 0.55, P.nw * 0.44, -P.nw * 0.20, P.nw * 0.34, P.nw * 0.08).C(P.nw * 0.24, P.nw * 0.30, -P.nw * 0.12, P.nw * 0.26, -P.nw * 0.34, -P.nw * 0.02)])
at_mid(0x266E, lambda P: [S(-P.nw * 0.30, P.nw * 1.0).L(-P.nw * 0.30, -P.nw * 0.48).L(P.nw * 0.30, -P.nw * 0.30), S(P.nw * 0.30, -P.nw * 1.0).L(P.nw * 0.30, P.nw * 0.48).L(-P.nw * 0.30, P.nw * 0.30)])
at_mid(0x266F, lambda P: [S(-P.nw * 0.22, P.nw * 0.86).L(-P.nw * 0.22, -P.nw * 1.0), S(P.nw * 0.22, P.nw * 1.0).L(P.nw * 0.22, -P.nw * 0.86), S(-P.nw * 0.50, P.nw * 0.22).L(P.nw * 0.50, P.nw * 0.44), S(-P.nw * 0.50, -P.nw * 0.44).L(P.nw * 0.50, -P.nw * 0.22)])


def _cycle(w, head_, r=250, y=-20):
    """Three arrows chasing round a triangle."""
    p, q = at(r, 90), at(r, -30)
    a = (p[0] + (q[0] - p[0]) * 0.24, p[1] + (q[1] - p[1]) * 0.24); b = (p[0] + (q[0] - p[0]) * 0.58, p[1] + (q[1] - p[1]) * 0.58)
    c = at(r, 210); s = (p[0] + (c[0] - p[0]) * 0.22, p[1] + (c[1] - p[1]) * 0.22)
    arm = ink([S(*s).L(p[0] * 0.8, p[1] * 0.93).L(*b)], w)
    d = -60; u = (math.cos(math.radians(d)), math.sin(math.radians(d))); n = (-u[1], u[0])
    arm = arm + poly([(b[0] + n[0] * head_, b[1] + n[1] * head_), (b[0] + u[0] * head_ * 1.25, b[1] + u[1] * head_ * 1.25), (b[0] - n[0] * head_, b[1] - n[1] * head_)])
    return around(arm, 3).move(0, y)


_big = lambda w=50, h=78: _cycle(w, h, 330, -50)
shape(0x267A, _big)
for _n in range(1, 8):
    shape(0x2672 + _n, lambda n=_n: _big(46, 70) + _char(("one", "two", "three", "four", "five", "six", "seven")[n - 1], 0.31, 46).move(0, -62))
shape(0x267B, lambda: _cycle(104, 122, 290, -40)); shape(0x2672, lambda: _cycle(118, 128, 290, -40) - _cycle(118, 128, 290, -40).shrink(36))
shape(0x267C, lambda: dsc(330) - _cycle(52, 78, 215, -30)); shape(0x267D, lambda: ring_(305, 48) + _cycle(48, 72, 205, -30)); shape(0x267E, lambda: ring_(290, 56) + pic(S(0, 0).C(60, 100, 180, 100, 180, 0).C(180, -100, 60, -100, 0, 0).C(-60, 100, -180, 100, -180, 0).C(-180, -100, -60, -100, 0, 0), w=54))
shape(0x267F, lambda: dsc(54).move(-70, 280) + pic(S(-70, 170).L(-50, -30).L(120, -30).L(190, -230).L(250, -210), S(-60, 80).L(80, 80), w=62) + ink([arc(-40, -130, 180, 180, 130, 340)], 54))
