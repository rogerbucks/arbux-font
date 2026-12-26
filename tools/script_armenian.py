"""Arbux Armenian: original drawings for the whole Armenian script. A preview (tools/build_script.py) until native readers approve it.

Small letters are built from the same arches, cups and bowls as Arbux's n, u, o and d, so the two alphabets share one rhythm.
Capitals use the same parts at capital height. A function takes P and returns its strokes.
"""
import math
from script_parts import foot, stem, cup, hump, move, scaled
from skeleton import S, ring
from glyphs import G, bowl_left, bowl_right
import glyphs

LETTERS, MARKS, COMPOSED, SIDES = {}, {}, {}, {}
KERNED = [*range(0x531, 0x557), *range(0x561, 0x588)]


def kerned(a, b): return not (a >= 0x561 and b < 0x561)      # no capital follows a small letter


def letter(u, side=None):
    def deco(fn):
        n = f"uni{u:04X}"
        LETTERS[n] = (u, lambda P: (fn(P), {}))
        if side:
            SIDES[n] = side
        return fn
    return deco


def latin(u, name):
    """A letter that is the same shape as one of Arbux's own."""
    letter(u)(lambda P: G[name][1](P)[0])


def height(P): return P.xh


def zone(name, P):
    """Where spacing is judged, and the side space of a straight stem there, in P.sb."""
    u = LETTERS[name][0]
    if name in SIDES:
        return None
    return ((0, P.cap), 1.32) if 0x531 <= u <= 0x556 or u == 0x58F else ((0, P.xh), 1.22)


def anchors(*a): return {}


def light(P):
    """Share of the stroke for a tick that meets other strokes: full at Regular, lighter in bold so the join stays open."""
    return min(1.0, (72 + 0.55 * (P.W - 72)) / P.W)


# ---------------------------------------------------------------- small letters. q: width of n, h: the narrower double arch
class k:
    def __init__(s, P):
        s.B, s.X, s.A, s.D = P.w, P.xh - P.w, P.asc - P.w, P.desc + P.w
        s.q = P.nw; s.h = P.nw * 0.80; s.C = P.cap - P.w; s.w = P.capw * 0.94; s.c = P.cap; s.x = P.xh; s.f = P.nw * 0.34


@letter(0x561)
def ayb(P):
    a = k(P); return [cup(P, 0, a.h, a.X), stem(a.h, a.X, a.B), cup(P, a.h, a.h, None), stem(2 * a.h, a.X, a.B)]


latin(0x560, "m")


@letter(0x562)
def ben(P): a = k(P); return [stem(0, a.X, a.D), hump(P, 0, a.q, a.x * 0.50), foot(0, a.q * 1.05, a.B)]


@letter(0x563)
def gim(P):
    a = k(P); xs = a.q * 1.06
    return [stem(xs, a.X, a.D), bowl_left(P, xs, a.X, a.B, xs / 2), foot(xs, xs + a.f, a.B)]


@letter(0x564)
def da(P): a = k(P); return [stem(0, a.X, a.B), hump(P, 0, a.q, a.D), foot(a.q, a.q + a.f, a.B)]


@letter(0x565)
def ech(P): a = k(P); return [cup(P, 0, a.q, a.A), stem(a.q, a.x * 0.60, a.B), foot(0, a.q * 1.02, a.X)]


@letter(0x566)
def za(P):
    a = k(P); xs = a.q * 1.06
    return [S(xs, a.X).L(xs, a.D).L(xs + a.f, a.D), bowl_left(P, xs, a.X, a.B, xs / 2)]


@letter(0x567)
def eh(P): a = k(P); return [S(0, a.A).L(0, a.B).L(a.q * 0.86, a.B), foot(0, a.q * 0.86, a.X)]


@letter(0x568)
def et(P): a = k(P); return [S(0, a.X).L(0, a.D).L(a.q * 1.05, a.D), hump(P, 0, a.q, a.B)]


def loop(P, s, x, top, rx, end):
    """Finish a stroke that comes down at x: round a small bowl to its top, then out to the right."""
    B = P.w; ry = (top - B + P.ov) / 2; cy = B - P.ov + ry
    return s.L(x, cy).arc(x - rx, cy, rx, ry, 0, -270).L(end, top)


@letter(0x569)
def to(P):
    a = k(P); q = a.q * 1.04; top = a.x * 0.53 + P.w * 0.3
    return [stem(0, a.X, a.D), loop(P, hump(P, 0, q, None), q, top, q * 0.31, q + a.f)]


@letter(0x56A)
def zhe(P):
    a = k(P); xs = a.q * 1.04; ry = (a.X - a.B + P.ov) / 2; cy = a.X - ry
    return [S(xs + a.f, a.X).L(xs / 2, a.X).arc(xs / 2, cy, xs / 2, ry, 90, 360, P.n).L(xs, a.A)]


@letter(0x56B)
def ini(P): a = k(P); return [stem(0, a.A, a.D), hump(P, 0, a.q, a.B)]


@letter(0x56C)
def liwn(P): a = k(P); return [S(0, a.X).L(0, a.D).L(a.q * 0.42, a.D)]


@letter(0x56D)
def xeh(P):
    a = k(P); s = hump(P, 0, a.h, None); cup(P, a.h, a.h, None, s=s)
    return [stem(0, a.A, a.D), s, stem(2 * a.h, a.X, a.B)]


@letter(0x56E)
def ca(P):
    a = k(P); r = a.q * 0.53; y = a.X
    tick = S(a.q * 0.66, a.A).L(a.q * 0.26, a.x + (a.A - a.x) * 0.42).L(r * 1.12, y); tick.wf = light(P)
    return [ring(r, a.x / 2, r, a.x / 2 - P.w + P.ov, P.n), tick, foot(r, 2 * r + a.f * 0.7, y)]


@letter(0x56F)
def ken(P): a = k(P); return [cup(P, 0, a.q, a.A), stem(a.q, a.X, a.D)]


latin(0x570, "h")


@letter(0x571)
def ja(P):
    a = k(P); xs = a.q * 1.02; t = a.x * 1.04
    body = S(xs, a.B).L(xs, a.x * 0.46).C(xs, a.x * 0.80, xs * 0.72, a.x * 0.94, xs * 0.40, t).C(xs * 0.12, a.x * 1.13, xs * 0.14, a.A, xs * 0.44, a.A)
    left = S(xs * 0.62, a.X).C(xs * 0.20, a.X, 0, a.x * 0.74, 0, a.x * 0.46).C(0, a.x * 0.14, xs * 0.18, a.B - P.ov, xs * 0.45, a.B - P.ov).C(xs * 0.80, a.B - P.ov, xs, a.x * 0.16, xs, a.x * 0.38)
    return [body, left]


@letter(0x572)
def ghad(P): a = k(P); return [stem(0, a.X, a.B), hump(P, 0, a.q, a.D).L(a.q + a.f, a.D)]


@letter(0x573)
def cheh(P):
    a = k(P); xs = a.q * 1.04; rx = xs * 0.5; ry = a.X * 0.46
    right = S(-a.q * 0.12, a.X).L(rx, a.X).arc(rx, a.X - ry, xs - rx, ry, 90, 0, P.n).L(xs, a.B)
    left = S(xs * 0.98, a.A).C(xs * 0.50, a.A, xs * 0.34, a.x * 1.16, xs * 0.17, a.X).C(0, a.x * 0.66, 0, a.x * 0.50, 0, a.x * 0.36)
    left.C(0, a.x * 0.10, xs * 0.20, a.B - P.ov, xs * 0.44, a.B - P.ov).C(xs * 0.80, a.B - P.ov, xs, a.x * 0.16, xs, a.x * 0.38)
    return [right, left]


@letter(0x574)
def men(P): a = k(P); return [cup(P, 0, a.q, a.X), S(a.q, a.B).L(a.q, a.A).L(a.q + a.f, a.A)]


@letter(0x575)
def yi(P): return glyphs.G["j"][1](P)[0][:1]


@letter(0x576)
def now(P):
    a = k(P); s = S(-a.f * 0.9, a.A).L(0, a.A)
    return [cup(P, 0, a.q, None, s=s), stem(a.q, a.X, a.B)]


def two(P, w, cy, top, t0, t1, end, base, x1, n=None):
    """A bowl open on the left that runs down to a foot: end is the foot's left end, x1 its right end."""
    rx = w / 2; ry = top - cy
    s = S(*glyphs._se(rx, cy, rx, ry, math.radians(t0), n or P.n)).arc(rx, cy, rx, ry, t0, t1, n or P.n, join=False)
    x, y = s.cur; dy = y - base; t = math.radians(t1)
    s.C(x + dy * 0.42 * math.tan(t), y - dy * 0.42, end[0] + (x - end[0]) * 0.42, end[1] + dy * 0.30, *end)
    return s.L(x1, base) if x1 is not None else s


@letter(0x577)
def sha(P): a = k(P); q = a.q * 0.98; return [two(P, q, a.x * 0.64, a.X + P.ov, 158, -8, (q * 0.04, a.D), a.D, q)]


latin(0x578, "n")


@letter(0x579)
def cha(P):
    a = k(P); q = a.q * 0.90
    return [S(q * 0.46, a.X).C(q * 0.16, a.x * 0.84, q * 0.22, a.x * 0.62, q * 0.88, a.x * 0.62).C(q * 0.60, a.x * 0.42, q * 0.16, a.x * 0.10, q * 0.04, a.D).L(q * 0.96, a.D)]


@letter(0x57A)
def peh(P):
    a = k(P); return [cup(P, 0, a.h, a.X), stem(a.h, a.X, a.B), cup(P, a.h, a.h, None), stem(2 * a.h, a.X, a.D)]


@letter(0x57B)
def jheh(P):
    a = k(P); q = a.q * 0.98; rx = q * 0.48; ry = a.x * 0.30; cy = a.X + P.ov - ry
    tail = S(rx + rx * 0.80, cy - ry * 0.55).C(q * 0.66, a.x * 0.16, q * 0.32, a.D + a.x * 0.16, q * 0.05, a.D).L(q, a.D)
    return [ring(rx, cy, rx, ry), tail]


@letter(0x57C)
def ra(P):
    a = k(P); s = hump(P, 0, a.q, a.x * 0.46)
    return [stem(0, a.X, a.B), s.C(a.q, a.x * 0.30, a.q * 0.74, a.x * 0.30, a.q * 0.74, a.B).L(a.q + a.f, a.B)]


latin(0x57D, "u")


@letter(0x57E)
def vew(P): a = k(P); return [cup(P, 0, a.q, a.X), S(a.q, a.A).L(a.q, a.D).L(a.q + a.f, a.D)]


@letter(0x57F)
def tiwn(P): a = k(P); return [cup(P, 0, a.h, a.X), stem(a.h, a.X, a.B), hump(P, a.h, a.h, a.B)]


@letter(0x580)
def reh(P): a = k(P); return [stem(0, a.X, a.D), hump(P, 0, a.q, a.B)]


latin(0x581, "g")


@letter(0x582)
def yiwn(P): a = k(P); return [S(0, a.X).L(0, a.B).L(a.q * 0.46, a.B)]


@letter(0x583)
def piwr(P): a = k(P); return [cup(P, 0, a.h, a.X), stem(a.h, a.A, a.D), hump(P, a.h, a.h, a.B)]


@letter(0x584)
def keh(P):
    a = k(P); y = a.D + (a.B - a.D) * 0.30
    return [stem(0, a.X, a.D), bowl_right(P, 0, a.X, a.B, a.q * 0.53), foot(-a.q * 0.22, a.q * 0.88, min(y, -P.w - P.xh * 0.10))]


latin(0x585, "o")


def feh_(P, x, top, mid, r1, r2, low):
    """One stroke: a small loop left of the stem, then a large bowl right of it that ends on the left."""
    y1 = (top + mid) / 2; bot = P.w - P.ov; y2 = (mid + bot) / 2
    s = S(x, top).L(x - r1 * 0.2, top).arc(x - r1 * 0.2, y1, r1, (top - mid) / 2, 90, 270).L(x, mid)
    s.arc(x, y2, r2, (mid - bot) / 2, 90, -90, P.n)
    return s.C(x - r2 * 0.55, bot, x - r2, bot + (mid - bot) * 0.12, x - r2, low)


@letter(0x586)
def feh(P):
    a = k(P); x = a.q * 0.58
    return [stem(x, a.A, a.D), feh_(P, x, a.A, a.x * 0.80, a.q * 0.40, a.q * 0.58, a.x * 0.40)]


@letter(0x587)
def echyiwn(P): a = k(P); return [cup(P, 0, a.q, a.A), S(a.q, a.X).L(a.q, a.B).L(a.q + a.f, a.B)]


@letter(0x588)
def yistroke(P): a = k(P); return yi(P) + [foot(-a.q * 0.30, a.q * 0.30, a.x * 0.20)]


# ---------------------------------------------------------------- capitals: the same parts, w wide and c high
def ucup(P, x, w, yl, yr=None, bot=None, s=None, ry=None):
    """A capital cup: down at x, round, and up at x + w."""
    bot = P.w - P.ov if bot is None else bot; ry = ry or P.cap * 0.34; s = s or S(x, yl)
    s.L(x, bot + ry).arc(x + w / 2, bot + ry, w / 2, ry, 180, 360, P.n)
    return s if yr is None else s.L(x + w, yr)


def uhump(P, x, w, yl, yr=None, top=None, ry=None):
    top = P.cap - P.w + P.ov if top is None else top; ry = ry or P.cap * 0.34
    s = S(x, yl).L(x, top - ry).arc(x + w / 2, top - ry, w / 2, ry, 180, 0, P.n)
    return s if yr is None else s.L(x + w, yr)


@letter(0x531)
def Ayb(P): a = k(P); return [ucup(P, 0, a.w, a.C, a.C), S(a.w * 0.56, a.c * 0.25).L(a.w * 1.16, a.B)]


@letter(0x532)
def Ben(P): a = k(P); return [uhump(P, 0, a.w, a.B, a.c * 0.64, ry=a.c * 0.22), foot(0, a.w * 1.05, a.c * 0.37)]


@letter(0x533)
def Gim(P):
    a = k(P); y = a.c * 0.36; r = a.w / 2; ry = (a.C + P.ov - y) / 2
    return [S(a.w + a.f, y).L(r, y).arc(r, y + ry, r, ry, 270, 0, P.n).L(a.w, a.B)]


@letter(0x534)
def Da(P): a = k(P); return [uhump(P, 0, a.w, a.c * 0.56, a.B, ry=a.c * 0.29), foot(a.w, a.w + a.f, a.c * 0.36)]


@letter(0x535)
def Ech(P): a = k(P); return [ucup(P, 0, a.w, a.C, a.c * 0.45, ry=a.c * 0.31), foot(0, a.w * 1.03, a.c * 0.74)]


def base_tick(P, w):
    """The low wall on the left and the foot of Za and Jheh."""
    return S(0, P.cap * 0.21 + P.w * 0.3).L(0, P.w).L(w, P.w)


@letter(0x536)
def Za(P): a = k(P); return [two(P, a.w, a.c * 0.64, a.C + P.ov, 190, -12, (a.w * 0.16, a.B), a.B, None), base_tick(P, a.w)]


@letter(0x537)
def Eh(P): a = k(P); return [S(0, a.C).L(0, a.B).L(a.w * 0.86, a.B), foot(0, a.w * 0.82, a.c * 0.70)]


@letter(0x538)
def Et(P): a = k(P); return [uhump(P, 0, a.w, a.B, a.c * 0.59, ry=a.c * 0.27), foot(0, a.w * 1.03, a.B)]


@letter(0x539)
def To(P):
    a = k(P); w = a.w * 1.08; top = a.c * 0.44 + P.w * 0.3
    return [loop(P, uhump(P, 0, w, a.B), w, top, w * 0.30, w + a.f)]


@letter(0x53A)
def Zhe(P):
    a = k(P); y = a.c * 0.68; ry = (y - a.B + P.ov) / 2; r = a.w * 0.52
    return [S(2 * r + a.f, y).L(r, y).arc(r, y - ry, r, ry, 90, 360, P.n).L(2 * r, a.C)]


@letter(0x53B)
def Ini(P): a = k(P); return [stem(0, a.C, a.B), uhump(P, 0, a.w, a.c * 0.40, a.c * 0.28, top=a.c * 0.70, ry=a.c * 0.26)]


@letter(0x53C)
def Liwn(P): a = k(P); return [S(0, a.C).L(0, a.B).L(a.w * 0.66, a.B)]


@letter(0x53D)
def Xeh(P):
    a = k(P); y = a.c * 0.74; x = a.w * 0.52
    return [stem(0, a.C, a.B), ucup(P, x, a.w * 0.72, None, y, s=S(0, y).L(x, y), ry=a.c * 0.28)]


@letter(0x53E)
def Ca(P):
    a = k(P); r = a.w * 0.52; y = a.c * 0.69; ry = (y - a.B + P.ov) / 2
    tick = S(-a.w * 0.02, a.C).C(a.w * 0.02, a.c * 0.75, a.w * 0.28, y, r, y); tick.wf = light(P)
    return [ring(r, a.B - P.ov + ry, r, ry, P.n), tick, S(2 * r + P.w * 0.2, a.C).C(r * 1.35, a.C, r * 0.78, a.c * 0.84, r * 0.36, a.c * 0.60)]


@letter(0x53F)
def Ken(P): a = k(P); return [ucup(P, 0, a.w, a.C, bot=a.c * 0.30, ry=a.c * 0.28), stem(a.w, a.c * 0.78, a.B)]


@letter(0x540)
def Ho(P):
    a = k(P); w = a.w * 1.04
    return [S(w * 0.50, a.C).L(w * 0.84, a.c * 0.79).L(w * 0.17, a.c * 0.49).C(-w * 0.06, a.c * 0.39, -w * 0.04, a.c * 0.27, w * 0.20, a.c * 0.22).L(w, a.B)]


@letter(0x541)
def Ja(P):
    a = k(P); w = a.w; r = w * 0.30; y = a.c * 0.38
    s = two(P, w, a.c * 0.64, a.C + P.ov, 190, -12, (r, a.B - P.ov), a.B, None)
    return [s.C(-w * 0.09, a.B - P.ov, -w * 0.09, y, r, y).C(w * 0.52, y, w * 0.72, a.c * 0.20, w * 1.08, a.B)]


@letter(0x542)
def Ghad(P): a = k(P); return [uhump(P, 0, a.w, a.c * 0.56, a.B, ry=a.c * 0.29).L(a.w + a.f, a.B)]


@letter(0x543)
def Cheh(P):
    a = k(P); w = a.w * 1.10
    return [S(w * 0.88, a.C).C(w * 0.46, a.c * 0.86, 0, a.c * 0.46, 0, a.c * 0.21).C(0, a.B + a.c * 0.02, w * 0.08, a.B, w * 0.22, a.B).L(w, a.B).L(w * 0.17, a.C)]


@letter(0x544)
def Men(P): a = k(P); return [ucup(P, 0, a.w, a.C, a.C).L(a.w + a.f, a.C)]


def three(P, close):
    """Yi and Co: two bowls and a bar that runs out to the left. close: the upper bowl is a full loop."""
    a = k(P); w = a.w; m_ = a.c * 0.53; T = a.C + P.ov; bo = a.B - P.ov; r1 = w * 0.44; r2 = w * 0.50; cx = w * 0.46
    y1 = (T + m_) / 2; y2 = (m_ + bo) / 2
    low = S(-w * 0.04, m_).L(cx, m_).arc(cx, y2, r2, (m_ - bo) / 2, 90, -155, P.n)
    if close:
        return [low, ring(cx, y1, r1, (T - m_) / 2, P.n)]
    up = S(*glyphs._se(cx, y1, r1, (T - m_) / 2, math.radians(160), P.n)).arc(cx, y1, r1, (T - m_) / 2, 160, -90, P.n, join=False)
    return [low, up]


@letter(0x545)
def Yi(P): return three(P, False)


@letter(0x546)
def Now(P): a = k(P); return [ucup(P, 0, a.w, None, a.c * 0.45, ry=a.c * 0.31, s=S(-a.f, a.C).L(0, a.C))]


@letter(0x547)
def Sha(P):
    a = k(P); w = a.w
    return [S(w * 0.02, a.C).L(w * 0.98, a.c * 0.80), ucup(P, 0, w, None, a.c * 0.44, ry=a.c * 0.30, s=S(w * 0.52, a.c * 0.87).C(w * 0.16, a.c * 0.78, 0, a.c * 0.62, 0, a.c * 0.44))]


@letter(0x548)
def Vo(P): a = k(P); return [uhump(P, 0, a.w, a.B, a.B)]


@letter(0x549)
def Cha(P):
    a = k(P); w = a.w; y = a.c * 0.27 + (a.B - a.c * 0.27) * 0.38
    return [two(P, w, a.c * 0.65, a.C + P.ov, 190, -12, (w * 0.36, y), y, None), S(w * 0.02, a.c * 0.27).L(w * 0.92, a.B)]


@letter(0x54A)
def Peh(P): a = k(P); w = a.w * 1.10; return [uhump(P, 0, w, a.c * 0.54, a.B), stem(w * 0.5, a.C, a.c * 0.24)]


@letter(0x54B)
def Jheh(P):
    a = k(P); w = a.w; r = w * 0.48; ry = a.c * 0.24; y = a.C + P.ov - ry
    return [ring(r, y, r, ry, P.n), S(r * 1.86, y - ry * 0.45).C(w * 0.72, a.c * 0.28, w * 0.52, a.c * 0.16, w * 0.34, a.B), base_tick(P, w)]


@letter(0x54C)
def Ra(P): a = k(P); return [uhump(P, 0, a.w, a.B, a.B), foot(a.w, a.w + a.f, a.c * 0.36)]


latin(0x54D, "U")


@letter(0x54E)
def Vew(P):
    a = k(P); return [ucup(P, 0, a.w, a.c * 0.72, bot=a.c * 0.30, ry=a.c * 0.28), S(a.w, a.C).L(a.w, a.B).L(a.w + a.f, a.B)]


latin(0x54F, "S")


@letter(0x550)
def Reh(P): a = k(P); return [uhump(P, 0, a.w, a.B, a.c * 0.56, ry=a.c * 0.29)]


@letter(0x551)
def Co(P): return three(P, True)


@letter(0x552)
def Yiwn(P): a = k(P); return [stem(0, a.C, a.B), foot(0, a.w * 0.76, a.c * 0.72)]


@letter(0x553)
def Piwr(P): a = k(P); r = a.w * 0.62; return [stem(r, a.C, a.B), ring(r, a.c / 2, r, a.c * 0.33, P.n)]


@letter(0x554)
def Keh(P):
    a = k(P); y = a.c * 0.46; ry = (a.C + P.ov - y) / 2; r = a.w * 0.48
    return [stem(0, a.C, a.B), S(0, a.C).L(r, a.C).arc(r, a.C - ry, r, ry, 90, -90, P.n).L(0, a.C - 2 * ry), foot(-a.w * 0.22, a.w * 0.92, a.c * 0.17)]


latin(0x555, "O")


@letter(0x556)
def Feh(P):
    a = k(P); x = a.w * 0.62; return [stem(x, a.C, a.B), feh_(P, x, a.C, a.c * 0.60, a.w * 0.42, a.w * 0.60, a.c * 0.30)]


# ---------------------------------------------------------------- joined pairs: the stem between two letters is shared
@letter(0xFB13)
def men_now(P): a = k(P); return men(P) + [cup(P, a.q, a.q, a.X), stem(2 * a.q, a.X, a.B)]


@letter(0xFB14)
def men_ech(P): a = k(P); return [cup(P, 0, a.q, a.X), stem(a.q, a.A, a.B), cup(P, a.q, a.q, a.X), stem(2 * a.q, a.x * 0.60, a.B), foot(a.q, a.q * 2.02, a.X)]


@letter(0xFB15)
def men_ini(P): a = k(P); return [cup(P, 0, a.q, a.X), stem(a.q, a.A, a.D), hump(P, a.q, a.q, a.B)]


@letter(0xFB16)
def vew_now(P): a = k(P); return vew(P) + [cup(P, a.q, a.q, a.X), stem(2 * a.q, a.X, a.B)]


@letter(0xFB17)
def men_xeh(P): a = k(P); return [cup(P, 0, a.q, a.X)] + move(xeh(P), a.q)


# ---------------------------------------------------------------- signs
def fine(fn):
    """Small signs keep a lighter stroke in heavy weights, so their curls stay open."""
    def f(P):
        st = fn(P)
        for s in st:
            s.wf = min(1.0, (72 + 0.30 * (P.W - 72)) / P.W)
        return st
    return f


def raised(fn):
    return lambda P: scaled(fn(P), 0.62, 0, P.cap - 0.62 * P.asc + P.w * 0.2, 0.74)


letter(0x558, 0.6)(raised(eh)); letter(0x58B, 0.6)(raised(ini)); letter(0x58C, 0.6)(raised(yi))


@letter(0x559, 0.6)
@fine
def halfring(P):
    r = P.xh * 0.14 + P.w * 0.3; cy = P.cap - P.w - r
    return [S(*glyphs._se(0, cy, r * 0.8, r, math.radians(105), 2)).arc(0, cy, r * 0.8, r, 105, 255, join=False)]


letter(0x55A, 0.6)(lambda P: G["quoteright"][1](P)[0])


@letter(0x55B, 0.5)
@fine
def emphasis(P): h = P.xh * 0.22; y = P.cap - P.w * 0.6; return [S(h * 0.72, y).L(0, y - h)]


@letter(0x55C, 0.5)
@fine
def exclamation(P):
    h = P.xh * 0.24; y = P.cap - P.w * 0.6
    return [S(h * 1.30, y).C(h * 1.35, y - h * 0.72, h * 0.75, y - h * 0.42, h * 0.45, y - h * 0.52).C(h * 0.15, y - h * 0.62, 0, y - h * 0.80, 0, y - h * 1.1)]


@letter(0x55D, 0.5)
@fine
def comma_(P): h = P.xh * 0.22; y = P.cap - P.w * 0.6; return [S(0, y).L(h * 0.72, y - h)]


@letter(0x55E, 0.5)
@fine
def question(P):
    r = P.xh * 0.19 + P.w * 0.45; y = P.cap - P.w - r * 0.25
    s = S(0, y - r * 0.95).C(0, y + r * 0.1, r * 0.35, y + r * 0.42, r * 1.1, y + r * 0.42)
    return [s.C(r * 1.95, y + r * 0.42, r * 2.25, y - r * 0.15, r * 2.1, y - r * 0.5).C(r * 1.95, y - r * 0.98, r * 1.35, y - r * 1.0, r * 1.02, y - r * 0.68)]


@letter(0x55F, 0.5)
@fine
def abbreviation(P):
    r = P.xh * 0.12 + P.w * 0.15; y = P.cap - P.w * 0.6
    return [S(r * 1.2, y).C(r * 0.4, y + r * 0.2, 0, y - r * 0.3, 0, y - r * 0.9).C(0, y - r * 1.7, r * 0.5, y - r * 1.9, r * 1.1, y - r * 1.9).L(r * 3.4, y - r * 1.9)]


letter(0x589, 0.7)(lambda P: G["colon"][1](P)[0])


@letter(0x58A, 0.8)
def hyphen(P):
    w = P.nw * 0.62; y = P.xh * 0.52
    return [S(0, y).C(w * 0.22, y - P.xh * 0.08, w * 0.55, y - P.xh * 0.10, w, y - P.xh * 0.035)]


def eternity(P, turn):
    """The wheel of eternity: eight half circles that turn around the middle."""
    R = P.cap * 0.5; r = (R - P.w * 0.5) / 2; out = []
    for i in range(8):
        t = i * 45; cx, cy = R + r * math.cos(math.radians(t)), R + r * math.sin(math.radians(t))
        s = S(R, R); a0 = t + 180
        s.arc(cx, cy, r, r, a0, a0 + turn * 221, join=False); s.wf = min(1.0, (30 + 0.10 * P.W) / P.W); out.append(s)
    return out


letter(0x58D, 0.8)(lambda P: eternity(P, 1)); letter(0x58E, 0.8)(lambda P: eternity(P, -1))


@letter(0x58F)
def dram(P):
    a = k(P); g = max(a.c * 0.17, P.W + P.xh * 0.10) / 2; y = a.c * 0.36
    return [uhump(P, 0, a.w, a.c * 0.56, a.B, ry=a.c * 0.29), foot(a.w * 0.62, a.w + a.f, y + g), foot(a.w * 0.62, a.w + a.f, y - g)]

ACCEPTED = {"a sharp corner in bold, drawn like the corners of Arbux Sans's Z, N and M": "չջՃ", "where two strokes meet": "ծշԾՇՋ՚"}      # looked at zoomed in (qa_zoom.py)
