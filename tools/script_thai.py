"""Arbux Thai: original drawings for the whole Thai script, with the traditional rings, because they tell similar letters apart.

A labelled preview until native readers approve it (docs/overseas-scripts.md). What every character must look like: docs/scripts/thai.txt.
A letter function takes K (tools/loops.py) and returns strokes and, when its right edge is not the place for them, where marks go:
top = the x that signs above end at, bot = the x that signs below end at, low = how far down the letter reaches there.
"""
from skeleton import S, Dot
from accents import _shift as move
import loops as lp
from loops import K, feet, head, loop, wide

LETTERS, MARKS, COMPOSED = {}, {}, {}
KERNED = [*range(0xE01, 0xE31), 0xE32, 0xE33, *range(0xE40, 0xE47)]
METRICS = (1060, -330)
SPACE = 1.00


def name(u): return f"uni{u:04X}"


def height(P): return K(P).T
def zone(n, P): return (0, K(P).T), 1.26           # a little looser than Hebrew: the rings stick out and must not meet


def letter(u, code=True, tag=""):
    def deco(fn):
        def draw(P):
            k = K(P); r = fn(k); st, at = r if isinstance(r, tuple) else (r, {})
            return k.done(st, **at)
        LETTERS[name(u) + tag] = (u if code else None, draw); draw.shape = fn
        return fn
    return deco


# ---------------------------------------------------------------- parts
def arch(k, x0, x1, y1, y0=None, s=None, rise=0.52):
    """Up at x1 from y1, over, and down at x0 to y0: Arbux's round roof."""
    ry = min((x1 - x0) / 2, k.h * rise); ys = k.t - ry; s = (s or S(x1, y1)).L(x1, ys).arc((x0 + x1) / 2, ys, (x1 - x0) / 2, ry, 0, 180, 2.3)
    return s if y0 is None else s.L(x0, y0)


def notched(k, x0, x1, y1, y0=None, s=None):
    """The same roof with a notch in the middle."""
    m = (x0 + x1) / 2; r = (x1 - x0) * 0.27; ys = k.t - r * 1.25; dip = k.h * 0.16 - 0.30 * max(0, k.more)
    s = (s or S(x1, y1)).L(x1, ys).arc(x1 - r, ys, r, r * 1.25, 0, 75).L(m, k.t - dip).L(*_at(x0 + r, ys, r, r * 1.25, 105)).arc(x0 + r, ys, r, r * 1.25, 105, 180, join=False)
    return s if y0 is None else s.L(x0, y0)


def _at(cx, cy, rx, ry, deg):
    import math
    return cx + rx * math.cos(math.radians(deg)), cy + ry * math.sin(math.radians(deg))


def beak(k, x1, y1, x0=0.0, s=None, out=0.07):
    """The roof of ko kai: right stem, round roof, then a beak at the left and the start of the left leg. Ends at the leg's x."""
    ry = min((x1 - x0) / 2, k.h * 0.42); ys = k.t - ry; xb = x0 + (x1 - x0) * 0.36; leg = x0 + (x1 - x0) * out
    s = (s or S(x1, y1)).L(x1, ys).arc((x0 + x1) / 2, ys, (x1 - x0) / 2, ry, 0, 168, 2.2).L(xb, k.y(0.555))
    return s.C(leg + (xb - leg) * 0.30, k.y(0.53), leg, k.y(0.43), leg, k.y(0.32)), leg


def cup(k, x0, x1, s, y1, r0=None, r1=None):
    """From s, down at x0, along the line and up at x1 to y1."""
    r0 = k.c * 0.55 if r0 is None else r0; r1 = k.c if r1 is None else r1
    s.L(x0, k.b + r0).arc(x0 + r0, k.b + r0, r0, r0, 180, 270).L(x1 - r1, k.b).arc(x1 - r1, k.b + r1, r1, r1, 270, 360)
    return s.L(x1, y1)


def flick(k, x, y, a=1.0):
    """The short stroke that rises at the top right of so sala, so suea and ho nokhuk."""
    return S(x - k.q * 0.17, y + k.h * 0.015).C(x + k.q * 0.02, y + k.h * 0.02, x + k.q * 0.15 * a, y + k.h * 0.08, x + k.q * 0.22 * a, y + k.h * 0.20)


def roof(k, x, x1):
    """An open roof: from its left end over to x1, where the right side starts down. Returns the stroke and where it is."""
    ry = min((x1 - x) * 0.5, k.h * 0.42); ys = k.t - ry; xm = x1 - (x1 - x) * 0.52
    return S(x, k.t - k.h * 0.12).C(x + (xm - x) * 0.30, k.t - k.h * 0.035, x + (xm - x) * 0.62, k.t, xm, k.t).arc(xm, ys, x1 - xm, ry, 90, 0, 2.2, join=False), ys


def step(k, x1, y):
    """The zigzag at the top of tho thong and ro ruea: a roof with a flick, a step to the right, and the right side down to y."""
    x0 = k.q * 0.04; r = k.c * 0.62; m = k.y(0.60)
    s = S(x1 + k.q * 0.03, k.T - k.w * 0.75).C(x1 - k.q * 0.18, k.t - k.h * 0.045, k.q * 0.52, k.t, k.q * 0.36, k.t)
    s.C(x0 + k.q * 0.10, k.t, x0, k.t - k.h * 0.09, x0, k.t - k.h * 0.21).L(x0, m + k.h * 0.045).L(x1 - r * 1.25, m - k.h * 0.015)
    return s.C(x1 - r * 0.4, m - k.h * 0.03, x1, m - k.h * 0.09, x1, m - k.h * 0.21).L(x1, y)


def inner(k, x, cx, cy, over):
    """From the foot of the left leg (x) to the ring in the middle: over the ring (kho khwai) or under it (do dek)."""
    if over:
        y = cy + k.e
        return S(x, k.b).L(x, k.b + k.h * 0.10).C(x, cy - k.h * 0.02, cx - k.ro * 0.95, y, cx, y)
    return S(x, k.b).C(x + k.q * 0.14, k.b + k.h * 0.13, cx + k.d, cy - k.h * 0.24, cx + k.d, cy - k.w * 0.9)


def full(k): return k.q * 1.10 + 0.55 * max(0, k.more)          # the width of kho khwai, do dek and their family


def body(k, over, top, x1=None):
    """Kho khwai, do dek and the letters built on them."""
    x1 = x1 or full(k); xl = x1 * 0.13; cx = x1 * (0.56 if over else 0.51); cy = k.y(0.49 - (0.0009 * max(0, k.more) if top is notched else 0))
    s = top(k, 0, x1, k.b); s.C(0, k.y(0.40), xl, k.y(0.28), xl, k.b)
    return [s, inner(k, xl, cx, cy, over), loop(k, cx, cy, None, k.lw - 0.12 * max(0, k.more))]


# ---------------------------------------------------------------- consonants
@letter(0xE01)
def ko_kai(k): s, x = beak(k, k.q, k.b); return [s.L(x, k.b)]


def kho(k, x1, notch):
    """Kho khai: a stroke that rises from a hanging ring, runs over it, pinches and drops into the cup. Without the roof over the ring it
    reads as bo baimai. Returns the strokes, the ring and the x of the cup's left side."""
    hr, lw = k.hr * 0.92, k.lw * 0.92; ro = hr + lw; xl = k.w - ro; more = max(0, k.more); xa = ro + k.gap * 1.2 + k.w + 0.15 * more + (k.q * 0.05 + 0.25 * more if notch else 0); cy = k.T - k.W - k.gap - ro - (k.h * 0.075 - 0.15 * more if notch else k.h * 0.025)
    r = (xa - xl) / 2; x0 = xa - k.q * 0.14 + 0.08 * more
    s = S(xl, cy + k.w * 0.5).L(xl, k.t - r)
    if notch:
        s.arc(xl + r * 0.62, k.t - r, r * 0.62, r, 180, 90).L(xl + r, k.t - k.h * 0.12 + 0.05 * more).L(xa - r * 0.62, k.t).arc(xa - r * 0.62, k.t - r, r * 0.62, r, 90, 0, join=False)
    else:
        s.arc(xl + r, k.t - r, r, r, 180, 0)
    return s.L(xa, k.y(0.62)).C(xa, k.y(0.51), x0, k.y(0.55), x0, k.y(0.41)), loop(k, 0, cy, hr, lw), x0


def kho_khai(k, notch, y1=None):
    s, r, x0 = kho(k, 0, notch); x1 = x0 + k.q * 0.78
    return [cup(k, x0, x1, s, k.t if y1 is None else y1, k.c, k.c), r], x0, x1


@letter(0xE02)
def kho_khai_(k): return kho_khai(k, False)[0]


@letter(0xE03)
def kho_khuat(k): return kho_khai(k, True)[0]


def chang(k, notch):
    st, x0, x1 = kho_khai(k, notch, k.y(0.44)); s = st[0]; xi = x0 + (x1 - x0) * 0.33; e = x1 + k.q * 0.10
    s.C(x1, k.y(0.56), x1 - k.q * 0.10, k.y(0.63), xi, k.y(0.67))
    return st + [S(xi, k.y(0.67)).C(x1 - k.q * 0.16, k.y(0.72), e, k.y(0.80), e, k.t + k.h * 0.05)], dict(top=x1 + k.w)


@letter(0xE0A)
def cho_chang(k): return chang(k, False)


@letter(0xE0B)
def so_so(k): return chang(k, True)


@letter(0xE04)
def kho_khwai(k): return body(k, True, arch)


@letter(0xE05)
def kho_khon(k): return body(k, True, notched)


@letter(0xE14)
def do_dek(k): return body(k, False, arch)


@letter(0xE15)
def to_tao(k): return body(k, False, notched)


@letter(0xE28)
def so_sala(k): x = full(k); return body(k, True, arch) + [flick(k, x, k.t - k.h * 0.10)], dict(top=x + k.w)


def ring_to(k, cx, x1):
    """From a ring on the line to the foot of the stem at x1, and up."""
    return [S(x1, k.t).L(x1, k.b), S(x1 - k.w * 0.2, k.b + k.w * 0.65).C(x1 - (x1 - cx) * 0.30, k.b + k.h * 0.15, cx + k.ro * 0.8, k.ro * 1.66, cx, k.ro + k.e)]


@letter(0xE06)
def kho_rakhang(k):
    s, r, x0 = kho(k, 0, True); cx = x0 - k.ro * 0.18 + 1.6 * max(0, k.more); x1 = cx + k.q * 0.98
    s.L(x0, k.over)
    return [s, r, loop(k, cx, k.ro)] + ring_to(k, cx, x1)


@letter(0xE07)
def ngo_ngu(k):
    x = k.q * 0.66; c = k.c * 0.7; st = head(k, x, k.b)
    st[0] = head(k, x, 0, foot=S(0, k.y(0.60)).C(x * 0.20, k.y(0.44), x * 0.42, k.y(0.20), x * 0.53, k.b).L(x - c, k.b).arc(x - c, k.b + c, c, c, 270, 360))[0]
    return st


def chan(k, x1, xs, cy, s, ys):
    """The lower half of cho chan: from the right side round to the foot, up to the ring on the left."""
    s.L(x1, k.y(0.45)).C(x1, k.y(0.16), x1 - (x1 - xs) * 0.30, k.b, x1 - (x1 - xs) * 0.62, k.b).L(xs, k.b).L(xs, cy - k.w * 0.9)
    return [s, loop(k, xs - k.d, cy)]


@letter(0xE08)
def cho_chan(k):
    x1 = k.q * 1.00; s, ys = roof(k, 0, x1)
    return chan(k, x1, k.d + k.ro * 0.72, k.y(0.47), s, ys)


@letter(0xE09)
def cho_ching(k):
    x1 = k.q * 1.02; s, ys = roof(k, 0, x1); xs = k.d + k.ro * 0.62; cy = k.y(0.50); cx = x1 + k.ro * 0.20
    s.L(x1, k.over); left = S(cx - k.ro * 0.2, k.ro + k.e).C(cx - k.ro, k.ro * 1.9, xs + k.q * 0.10, k.y(0.20), xs, k.b)
    left.L(xs, cy - k.w * 0.9)
    return [s, left, loop(k, xs - k.d, cy), loop(k, cx, k.ro)], dict(top=x1 + k.w)


def leg_ring(k, s, x, side): return feet(k, x, 0, side, s)


@letter(0xE16)
def tho_thung(k): s, x = beak(k, k.q * 1.04, k.b); return leg_ring(k, s, x, 1)


@letter(0xE20)
def pho_samphao(k): s, x = beak(k, k.q, k.b, out=0.15); return leg_ring(k, s, x, -1)


@letter(0xE24)
def ru(k): x1 = k.q * 1.04; s, x = beak(k, x1, k.D + k.w); return leg_ring(k, s, x, 1), dict(low=k.D)


@letter(0xE26)
def lu(k): s, x = beak(k, k.q, k.D + k.w, out=0.15); return leg_ring(k, s, x, -1), dict(low=k.D)


def low_ring(k): return max(17, k.hr * 0.62), min(k.lw, 56 + 0.18 * k.more)


def tail(k, notch):
    """Do chada and to patak: the right stem drops, turns left and ends in a small ring."""
    x1 = k.q; hr, lw = low_ring(k); ro = hr + lw; D = k.D; y = D + ro; cx = x1 * 0.20; b = D + lw / 2
    s, x = beak(k, x1, D + k.w, out=0.15); st = leg_ring(k, s, x, -1)
    if notch:
        w = S(x1, b).L(x1 * 0.80, b).L(x1 * 0.70, D + ro * 1.35).L(x1 * 0.58, b).C(x1 * 0.50, D + ro * 1.2, cx + ro * 0.8, D + ro * 2 - lw / 2, cx, D + ro * 2 - lw / 2)
    else:
        w = S(x1, b).C(x1 * 0.80, D + ro * 1.15, cx + ro, D + ro * 2 - lw / 2, cx, D + ro * 2 - lw / 2)
    return st + [wide(w, k, lw), loop(k, cx, y, hr, lw)], dict(low=D)


@letter(0xE0E)
def do_chada(k): return tail(k, False)


@letter(0xE0F)
def to_patak(k): return tail(k, True)


def tho_than_body(k):
    x1 = k.q * 0.98; s = S(x1 + k.q * 0.08, k.T + k.h * 0.02).C(x1 - k.q * 0.10, k.t - k.h * 0.04, k.q * 0.66, k.t, k.q * 0.44, k.t).C(k.q * 0.28, k.t, k.q * 0.12, k.t - k.h * 0.03, 0, k.t - k.h * 0.10)
    side = S(k.q * 0.60, k.t); r = S(k.q * 0.60, k.t).C(k.q * 0.84, k.t, x1 - k.w * 0.4, k.y(0.80), x1 - k.w * 0.4, k.y(0.50))
    return [s] + chan(k, x1 - k.w * 0.4, k.d + k.ro * 0.72, k.y(0.44), r, 0), x1


@letter(0xE10)
def tho_than(k):
    st, x1 = tho_than_body(k); hr, lw = low_ring(k); hr *= 0.95; ro = hr + lw; top = -k.gap * 0.9; D = top - ro * 2; cx = ro * 0.75; y = D + ro; b = D + lw / 2; x2 = x1 - ro * 0.55
    w = S(cx, D + ro * 2 - lw / 2).C(cx + ro * 0.9, D + ro * 2 - lw / 2, x1 * 0.44, D + ro, x1 * 0.50, b).L(x1 * 0.60, D + ro * 1.55).C(x1 * 0.62, D + ro * 0.6, x1 * 0.74, b, x2, b).C(x2 + ro * 0.6, b, x2 + ro - lw / 2, D + ro * 0.6, x2 + ro - lw / 2, D + ro * 1.25)
    return st + [wide(w, k, lw * 0.92), loop(k, cx, y, hr, lw), loop(k, x2, D + ro * 1.28, hr * 0.8, lw * 0.9)], dict(low=D, high=k.h * 0.035 + 0.22 * max(0, k.more))


@letter(0xE10, False, ".short")
def tho_than_short(k): return tho_than_body(k)[0], dict(high=k.h * 0.035 + 0.22 * max(0, k.more))


@letter(0xE11)
def tho_nangmontho(k):
    s, r, x0 = kho(k, 0, True); s.L(x0, k.b); x1 = x0 + k.q * 0.98 + 0.3 * max(0, k.more)
    return [s, r, springing(k, x0, x1, 0.36, 0.10)]


def springing(k, x0, x1, out=0.16, low=0.24):
    """The arch of tho thahan: it leaves the left stem low, runs up to the roof and comes down at x1."""
    r = (x1 - x0) * 0.30; ys = k.t - r * 1.3
    return S(x1, k.b).L(x1, ys).C(x1, k.t - r * 0.25, x1 - r * 0.5, k.t, x1 - r * 0.95, k.t).C(x1 - r * 1.6, k.t, x1 - r * 2.0, k.y(0.80), x0 + (x1 - x0) * out, k.y(0.44)).L(x0, k.y(low))


@letter(0xE17)
def tho_thahan(k): return head(k, k.d, k.b) + [springing(k, k.d, k.d + k.q * 0.86)]


def closing(k, x, x1):
    """The end of tho phuthao and cho choe: the right side comes down at x into a ring, which runs on to a straight stem at x1."""
    cx = x - k.ro * 0.18
    return [loop(k, cx, k.ro)] + ring_to(k, cx, x1)


@letter(0xE12)
def tho_phuthao(k):
    x = full(k) * 1.06; up = k.over; xl = x * 0.11; cx = x * 0.47; cy = k.y(0.52 - 0.0012 * max(0, k.more)); x2 = x + k.q * 0.64
    s = notched(k, 0, x, up); s.C(0, k.y(0.32), xl, k.y(0.22), xl, k.b); i = S(xl, k.b).C(xl + k.q * 0.14, k.b + k.h * 0.15, cx + k.d, cy - k.h * 0.24, cx + k.d, cy - k.w * 0.9)
    return [s, i, loop(k, cx, cy)] + closing(k, x + k.ro * 0.18, x2)


@letter(0xE0C)
def cho_choe(k):
    x = k.q * 1.12; s, l = beak(k, x, k.over); return leg_ring(k, s, l, 1) + closing(k, x + k.ro * 0.1, x + k.q * 0.60)


def rising(k, x0, x1):
    """From the foot at x0 a stroke rises to the ring at the foot of the stem x1: no nu, no nen."""
    cx = x1 + k.ro * 0.22
    return [S(x1, k.t).L(x1, k.over), S(x0 + k.w * 0.2, k.b + k.w * 0.65).C(x0 + (cx - x0) * 0.16, k.y(0.13), cx - k.ro * 1.35, k.ro * 1.62, cx - k.ro * 0.50, k.ro + k.e * 0.88), loop(k, cx, k.ro)]


@letter(0xE19)
def no_nu(k):
    x1 = k.d + k.q * 0.86; return head(k, k.d, k.b) + rising(k, k.d, x1), dict(top=x1 + k.w)


@letter(0xE13)
def no_nen(k):
    x = k.q; s, l = beak(k, x, k.b); x2 = x + k.q * 0.74
    return leg_ring(k, s, l, 1) + rising(k, x, x2), dict(top=x2 + k.w)


def yo_body(k):
    x = k.q; x2 = x + k.q * 0.80; s, l = beak(k, x, 0, s=cup(k, x2, x, S(x2, k.t), k.b + k.c * 1.2) if False else S(x2, k.t).L(x2, k.b + k.c).arc(x2 - k.c, k.b + k.c, k.c, k.c, 0, -90).L(x + k.c * 0.5, k.b).arc(x + k.c * 0.5, k.b + k.c * 0.5, k.c * 0.5, k.c * 0.5, 270, 180))
    return leg_ring(k, s, l, 1), x, x2


@letter(0xE0D)
def yo_ying(k):
    st, x, x2 = yo_body(k); hr, lw = low_ring(k); ro = hr + lw; y = -k.gap - ro; cx = x + ro * 0.55; b = y - ro + lw / 2
    w = S(cx, b).C(cx + k.q * 0.32, b - k.h * 0.01, x2 - k.q * 0.04, b + ro * 0.6, x2 + k.q * 0.06, y + ro * 0.80)
    return st + [wide(w, k, lw), loop(k, cx, y, hr, lw)], dict(low=y - ro)


@letter(0xE0D, False, ".short")
def yo_ying_short(k): return yo_body(k)[0]


@letter(0xE18)
def tho_thong(k):
    x1 = k.q * 0.92; s = step(k, x1, k.b + k.c * 0.8); c = k.c * 0.8
    s.arc(x1 - c, k.b + c, c, c, 0, -90).L(k.q * 0.10, k.b).L(k.q * 0.10, k.y(0.36))
    return [s], dict(top=x1 + k.w)


@letter(0xE23)
def ro_ruea(k): x1 = k.q * 0.80; s = step(k, x1, k.y(0.40)); return feet(k, x1, 0, -1, s), dict(top=x1 + k.w)


def bo(k, top): x0 = k.d; x1 = x0 + k.q * 0.90; s = S(x1, top).L(x1, k.b + k.c).arc(x1 - k.c, k.b + k.c, k.c, k.c, 0, -90).L(x0, k.b); st = head(k, x0, 0, foot=s); return st, x1


def tall(k, x): return dict(top=x - k.w - k.P.xh * 0.185 - 0.05 * max(0, k.more), bot=x + k.w)


@letter(0xE1A)
def bo_baimai(k): return bo(k, k.t)[0]


@letter(0xE1B)
def po_pla(k): st, x = bo(k, k.A + k.h * 0.04 - k.w); return st, tall(k, x)


@letter(0xE29)
def so_ruesi(k):
    st, x1 = bo(k, k.t); x1 += 0; hr, lw = k.hr * 0.72, k.lw * 0.9; cx = k.d + (x1 - k.d) * 0.52; cy = k.y(0.56); y = cy - hr - lw / 2
    t = S(cx, y).C(cx + k.q * 0.24, y - k.h * 0.01, x1 + k.q * 0.02, y + k.h * 0.06, x1 + k.q * 0.24, y + k.h * 0.24)
    return st + [wide(t, k, lw), loop(k, cx, cy, hr, lw)], dict(top=x1 + k.w, bot=x1 + k.w)


def peaks(k, x0, x1, top, peak):
    """The zigzag of pho phueng (low peak) and pho phan (high peak), and the right stem."""
    m = (x0 + x1) / 2; d = k.w * 0.95
    return S(x0, k.b).L(x0 + d, k.b).L(m, k.y(peak)).L(x1 - d, k.b).L(x1, k.b).L(x1, top)


def pho(k, top, peak):
    if peak < 0.7:                                          # pho phueng: the ring is inside
        x0 = 0; x1 = k.q * 1.12
        return head(k, x0, k.b, 1) + [peaks(k, x0, x1, top, peak)], x1
    x0 = k.d; x1 = x0 + k.q * 1.10
    return head(k, x0, k.b) + [peaks(k, x0, x1, top, peak)], x1


@letter(0xE1C)
def pho_phueng(k): return pho(k, k.t, 0.44)[0]


@letter(0xE1D)
def fo_fa(k): st, x = pho(k, k.A + k.h * 0.04 - k.w, 0.44); return st, tall(k, x)


@letter(0xE1E)
def pho_phan(k): return pho(k, k.t, 0.90)[0]


@letter(0xE1F)
def fo_fan(k): st, x = pho(k, k.A + k.h * 0.04 - k.w, 0.90); return st, tall(k, x)


@letter(0xE2C)
def lo_chula(k):
    st, x = pho(k, k.t, 0.86); hr, lw = k.hr * 0.78, k.lw * 0.88; ro = hr + lw; cx = x - ro * 0.62; cy = k.T + ro * 0.62
    t = S(cx, cy - hr - lw / 2).C(x + k.q * 0.02, cy - hr - lw / 2, x + k.q * 0.14, cy, x + k.q * 0.18 - 0.4 * max(0, k.more), cy + ro * 1.05)
    return st + [wide(t, k, lw), loop(k, cx, cy, hr, lw)], dict(top=cx - ro - k.P.xh * 0.13 - 0.25 * max(0, k.more), bot=x + k.w)


@letter(0xE21)
def mo_ma(k):
    x0 = k.d; cx = x0 - k.ro * 0.22; return head(k, x0, k.over) + [loop(k, cx, k.ro)] + ring_to(k, cx, x0 + k.q * 0.92)


@letter(0xE22)
def yo_yak(k):
    x0 = 0; x1 = k.q * 0.98; cy = k.T - k.ro; cx = x0 + k.d; c = k.c
    s = S(x1, k.t).L(x1, k.b + c).arc(x1 - c, k.b + c, c, c, 0, -90).L(x0 + k.q * 0.03, k.b).L(x0 + k.q * 0.03, k.y(0.30))
    s.C(x0 + k.q * 0.03, k.y(0.42), x0 + k.q * 0.14, k.y(0.47), x0 + k.q * 0.44, k.y(0.47))
    u = S(x0 + k.q * 0.24, k.y(0.47)).C(x0 + k.q * 0.06, k.y(0.52), x0, k.y(0.60), x0, cy - k.w * 0.9)
    return [s, u, loop(k, cx, cy)]


@letter(0xE27)
def wo_waen(k): x1 = k.q * 0.76; s, _ = roof(k, 0, x1); return feet(k, x1, 0, -1, s), dict(top=x1 + k.w)


def lo(k):
    x1 = k.q; s, _ = roof(k, 0, x1); s.L(x1, k.b); xl = 0; y = k.y(0.60); r = k.h * 0.24
    i = S(x1, k.y(0.38)).C(x1 - k.q * 0.06, k.y(0.52), x1 - k.q * 0.26, y, k.q * 0.46, y).C(k.q * 0.14, y, xl, y - r * 0.6, xl, y - r * 1.25)
    return [s] + feet(k, xl, 0, 1, i), x1


@letter(0xE25)
def lo_ling(k): return lo(k)[0]


@letter(0xE2A)
def so_suea(k): st, x = lo(k); return st + [flick(k, x, k.t - k.h * 0.10)], dict(top=x + k.w)


@letter(0xE2B)
def ho_hip(k):
    x0 = k.d; x1 = x0 + k.q * 0.96; hr, lw = k.hr * 0.94, k.lw; ro = hr + lw; cx = x1 - ro * 0.35; cy = k.T - ro
    d = S(x0, k.b).L(x0, k.y(0.10)).C(x0 + k.q * 0.14, k.y(0.32), cx - k.q * 0.42, k.y(0.58), cx - ro * 0.45, cy - ro * 0.62)
    leg = S(x1, k.b).L(x1, k.y(0.33)).C(x1, k.y(0.47), x1 - k.q * 0.10, k.y(0.58), x1 - k.q * 0.33, k.y(0.56))
    return head(k, x0, k.b) + [d, leg, loop(k, cx, cy, hr, lw)], dict(top=x1 + k.w)


def ang(k, flicked):
    x0 = k.q * 0.02; x1 = k.q * 1.00; cy = k.y(0.47); c = k.c
    lower = lambda s: s.L(x1, k.b + c).arc(x1 - c, k.b + c, c, c, 0, -90).L(x0 + k.q * 0.03, k.b).L(x0 + k.q * 0.03, cy - k.w * 0.9)
    r = loop(k, x0 + k.q * 0.03 + k.d, cy)
    if not flicked:
        s, _ = roof(k, x0, x1); return [lower(s), r], x1
    top = S(x1 + k.q * 0.14, k.T + k.h * 0.04).C(x1 - k.q * 0.04, k.t - k.h * 0.03, k.q * 0.70, k.t, k.q * 0.46, k.t).C(k.q * 0.30, k.t, k.q * 0.14, k.t - k.h * 0.03, x0, k.t - k.h * 0.10)
    s = S(k.q * 0.62, k.t).C(k.q * 0.86, k.t, x1, k.y(0.84), x1, k.y(0.60))
    return [top, lower(s), r], x1


@letter(0xE2D)
def o_ang(k): return ang(k, False)[0]


@letter(0xE2E)
def ho_nokhuk(k): st, x = ang(k, True); return st, dict(top=x + k.w, high=k.h * 0.035 + 0.25 * max(0, k.more))


# ---------------------------------------------------------------- vowels and signs that stand on the line
def comma(k, x, cy, hr, lw, reach, rise):
    """A ring with a tail that sweeps up to the right."""
    y = cy - hr - lw / 2
    return [wide(S(x, y).C(x + reach * 0.45, y - k.h * 0.01, x + reach * 0.80, y + rise * 0.35, x + reach, y + rise), k, lw), loop(k, x, cy, hr, lw)]


@letter(0xE2F)
def paiyannoi(k):
    x1 = k.q * 0.80; hr, lw = k.hr * 0.9, k.lw; cy = k.T - hr - lw; cx = 0; y = cy - hr - lw / 2
    return [S(x1, k.b).L(x1, k.t), wide(S(cx, y).C(cx + k.q * 0.34, y - k.h * 0.02, x1 - k.q * 0.08, y + k.h * 0.10, x1, k.T - lw * 0.9), k, lw), loop(k, cx, cy, hr, lw)]


@letter(0xE5A)
def angkhankhu(k): x = k.q * 0.80 + k.W + k.P.xh * 0.13; return paiyannoi(k) + [S(x, k.b).L(x, k.t)]


@letter(0xE30)
def sara_a(k):
    hr, lw = k.hr * 0.74, k.lw * 0.92; r = hr + lw
    return comma(k, 0, k.y(0.72), hr, lw, k.q * 0.62, k.h * 0.19) + comma(k, 0, r, hr, lw, k.q * 0.62, k.h * 0.19)


def aa(k, y): x1 = k.q * 0.70; s, _ = roof(k, 0, x1); return [s.L(x1, y)], x1


@letter(0xE32)
def sara_aa(k): return aa(k, k.b)[0]


@letter(0xE45)
def lakkhangyao(k): return aa(k, k.D + k.w)[0], dict(low=k.D)


@letter(0xE33)
def sara_am(k):
    r = k.sr + k.sw / 2
    return aa(k, k.b)[0] + [wide(loop(k, -r - k.q * 0.10, k.T + k.gap + r, k.sr - k.sw / 2, k.sw), k, k.sw)]


@letter(0xE40)
def sara_e(k): return feet(k, 0, k.t)


@letter(0xE41)
def sara_ae(k): x = k.ro + k.d + k.W + k.P.xh * 0.10; return feet(k, 0, k.t) + feet(k, x, k.t)


@letter(0xE42)
def sara_o(k):
    y = k.A + k.h * 0.13 - k.w; m = k.T + k.h * 0.10; xl = -k.q * 0.42; r = k.q * 0.16
    s = S(k.q * 0.40, y + k.h * 0.035).C(k.q * 0.18, y - k.h * 0.045, 0, y + k.h * 0.01, xl + r, y).C(xl + r * 0.3, y, xl, y - r * 0.4, xl, y - r).L(xl, m + k.h * 0.02)
    s.C(xl + k.q * 0.24, m, 0, m - k.h * 0.06, 0, m - k.h * 0.28)
    return feet(k, 0, 0, 1, s)


@letter(0xE43)
def sara_ai_maimuan(k):
    y = k.A + k.h * 0.17; cy = y - k.ro; cx = -k.q * 0.05; x1 = cx + k.d
    s = S(x1, cy - k.w * 0.9).C(x1, cy - k.h * 0.30, 0, k.y(1.0), 0, k.y(0.74))
    return feet(k, 0, 0, 1, s) + [loop(k, cx, cy)]


@letter(0xE44)
def sara_ai_maimalai(k):
    y = k.A + k.h * 0.17 - k.w; x1 = k.q * 0.24
    s = S(-k.q * 0.52, y).L(-k.q * 0.26, y - k.h * 0.27).C(-k.q * 0.12, y - k.h * 0.08, -k.q * 0.06, y, k.q * 0.02, y).C(x1 - k.q * 0.06, y, x1, y - k.h * 0.10, x1, y - k.h * 0.21)
    s.C(x1, y - k.h * 0.38, 0, k.y(0.94), 0, k.y(0.74))
    return feet(k, 0, 0, 1, s)


def yamok(k, y1):
    """Mai yamok: a ring under a notched roof, and a right stem down to y1."""
    x1 = k.q * 0.84; cy = k.y(0.55 - 0.0014 * max(0, k.more)); cx = k.d
    s = notched(k, 0, x1, y1); s.L(0, cy + k.w * 0.9)
    return [s, loop(k, cx, cy)], x1


@letter(0xE46)
def mai_yamok(k): return yamok(k, k.D + k.w)[0], dict(low=k.D)


def disc(k, x, y, r): return [wide(lp.ring(x, y, r * 0.7, r * 0.7), k, r * 0.6), Dot(x, y, r * 0.5)]


@letter(0xE4F)
def fongman(k):
    c = k.T / 2; r = k.T * 0.36; return [wide(lp.ring(0, c, r, r), k, k.lw * 0.9), *disc(k, 0, c, r - k.lw * 0.45 - k.P.xh * 0.085)]


@letter(0xE5B)
def khomut(k):
    hr, lw = k.hr * 0.72, k.lw * 0.86; cy = k.y(0.50); cx = k.q * 0.44; R = k.h / 2 + k.w - lw / 2; m = k.b - k.w + lw / 2
    s = S(cx + hr + lw / 2, cy).C(cx + hr + lw / 2, cy + k.h * 0.30, cx - k.q * 0.05, cy + R, cx - k.q * 0.03, cy + R) if False else S(cx - k.d * 0.9, cy)
    s = S(cx, cy + hr + lw / 2).C(cx + k.q * 0.20, cy + hr + lw * 0.6, cx + k.q * 0.24, cy + R, cx, cy + R).C(cx - k.q * 0.30, cy + R, cx - k.q * 0.44, cy + R * 0.5, cx - k.q * 0.44, cy)
    s.C(cx - k.q * 0.44, cy - R * 0.55, cx - k.q * 0.26, m, cx + k.q * 0.02, m).C(cx + k.q * 0.32, m, cx + k.q * 0.40, k.y(0.30), cx + k.q * 0.56, k.y(0.92))
    x = cx + k.q * 0.56; s.L(x + k.q * 0.24, k.y(0.10)).L(x + k.q * 0.46, k.y(0.78)).L(x + k.q * 0.56, k.y(0.40)).C(x + k.q * 0.70, k.y(0.30), x + k.q * 0.84, k.y(0.34), x + k.q * 0.98, k.y(0.44))
    return [wide(s, k, lw), loop(k, cx, cy, hr, lw)]


# ---------------------------------------------------------------- digits
@letter(0xE50)
def zero(k): r = k.h / 2 + k.P.ov / 2; return [lp.ring(0, k.T / 2, k.q * 0.56, r)]


@letter(0xE51)
def one(k):
    cx = k.q * 0.44; cy = k.y(0.44); hr, lw = k.hr, k.lw; x1 = k.q * 1.02
    s = S(cx, cy - k.hr - k.w).C(k.q * 0.14, cy - k.hr - k.w, 0, k.y(0.36), 0, k.y(0.55)).C(0, k.y(0.83), k.q * 0.22, k.t, k.q * 0.52, k.t)
    s.C(k.q * 0.84, k.t, x1, k.y(0.80), x1, k.y(0.52)).C(x1, k.y(0.22), k.q * 0.80, k.y(0.02), k.q * 0.44, k.b - k.h * 0.09)
    return [s, loop(k, cx, cy)]


@letter(0xE52)
def two(k):
    x0 = k.q * 0.06; dx = x0 + k.W + k.P.xh * 0.09; x1 = dx + k.q * 0.86; 
    s = S(x0 - k.q * 0.06, k.T + k.h * 0.10).C(x0, k.t, x0, k.y(0.80), x0, k.y(0.66)).L(x0, k.b).L(x1 - k.c, k.b).arc(x1 - k.c, k.b + k.c, k.c, k.c, 270, 360)
    s = notched(k, dx, x1, 0, s=s); cy = k.y(0.51 - 0.0014 * max(0, k.more)); s.L(dx, cy + k.w * 0.9)
    return [s, loop(k, dx + k.d, cy)]


def three_top(k, s, x1):
    """Two arches from the right side at x1 to the left leg, whose foot has a ring."""
    m = x1 * 0.47; r2 = (x1 - m) / 2; ys = k.t - k.h * 0.27
    s.L(x1, ys).arc((x1 + m) / 2, ys, r2, k.h * 0.27, 0, 160).L(m, k.y(0.66)).L(*_at(m / 2, ys, m / 2, k.h * 0.27, 20)).arc(m / 2, ys, m / 2, k.h * 0.27, 20, 180, join=False)
    return feet(k, 0, 0, 1, s)


@letter(0xE53)
def three(k):
    x1 = k.q * 1.22 + 0.5 * max(0, k.more); m = x1 * 0.47; return three_top(k, S(x1, k.b), x1) + [S(m, k.y(0.70)).L(m, k.y(0.30 + 0.0030 * max(0, k.more)))]


@letter(0xE57)
def seven(k):
    xm = k.q * 1.12 + 0.5 * max(0, k.more); m = xm * 0.47; x2 = xm + k.q * 0.50; c = k.c * 0.8
    s = S(x2 + k.q * 0.05, k.T + k.h * 0.14).C(x2, k.t + k.h * 0.04, x2, k.y(0.85), x2, k.y(0.70)).L(x2, k.b + c).arc(x2 - c, k.b + c, c, c, 0, -90).L(xm, k.b)
    return three_top(k, s, xm) + [S(m, k.y(0.70)).L(m, k.y(0.34 + 0.0025 * max(0, k.more)))]


def four_top(k):
    """A flick at the top right, the roof, and the round left side."""
    return S(k.q * 1.10, k.T + k.h * 0.12).C(k.q * 1.04, k.T - k.h * 0.06, k.q * 0.90, k.t, k.q * 0.70, k.t).L(k.q * 0.50, k.t).C(k.q * 0.18, k.t, 0, k.y(0.78), 0, k.y(0.48))


@letter(0xE54)
def four(k):
    s = four_top(k); s.C(0, k.y(0.18), k.q * 0.18, k.b, k.q * 0.48, k.b).L(k.q * 1.06, k.b); cy = k.y(0.50); cx = k.q * 0.78
    a = S(k.q * 0.86, k.b).C(k.q * 0.62, k.y(0.10), cx - k.d, k.y(0.26), cx - k.d, cy)
    return [s, a, loop(k, cx, cy)]


@letter(0xE55)
def five(k):
    hr, lw = k.hr * 0.68, k.lw * 0.86; return four(k) + [loop(k, k.q * 0.58, k.T + hr + lw * 0.34, hr, lw)]


@letter(0xE56)
def six(k):
    x1 = k.q * 0.98; cy = k.ro + k.h * 0.10; cx = k.q * 0.34
    s = S(0, k.T + k.h * 0.14).C(k.q * 0.10, k.y(1.0), k.q * 0.16, k.y(0.88), k.q * 0.20, k.y(0.72)).C(k.q * 0.32, k.y(0.80), k.q * 0.42, k.y(0.83), k.q * 0.54, k.y(0.83))
    s.C(k.q * 0.82, k.y(0.83), x1, k.y(0.68), x1, k.y(0.42)).C(x1, k.y(0.14), k.q * 0.80, k.b, k.q * 0.52, k.b).C(k.q * 0.24, k.b, cx - k.d, k.y(0.08), cx - k.d, cy)
    return [s, loop(k, cx, cy)]


@letter(0xE58)
def eight(k):
    s = four_top(k); m = k.q * 0.42; cx = k.q * 0.88 + 0.35 * max(0, k.more); cy = k.y(0.50); x1 = cx + k.d
    s.C(0, k.y(0.16), k.q * 0.08, k.b, k.q * 0.22, k.b).C(k.q * 0.36, k.b, m, k.y(0.12), m, k.y(0.40))
    r = S(m, k.y(0.34)).C(m, k.y(0.10), k.q * 0.56, k.b, k.q * 0.74, k.b).C(k.q * 0.94, k.b, x1, k.y(0.18), x1, cy)
    return [s, r, loop(k, cx, cy)]


@letter(0xE59)
def nine(k):
    xm = k.q * 0.52; ys = k.t - k.h * 0.26; x1 = k.q * 1.04
    s = S(x1 - k.q * 0.10, k.b).L(xm, k.y(0.72)).C(xm - k.q * 0.05, k.y(0.94), xm - k.q * 0.14, k.t, xm * 0.5, k.t).C(xm * 0.14, k.t, 0, k.t - k.h * 0.12, 0, k.t - k.h * 0.30)
    a = S(xm + k.q * 0.02, k.y(0.66)).C(xm + k.q * 0.08, k.y(0.92), xm + k.q * 0.18, k.t, xm + k.q * 0.28, k.t).L(x1 - k.q * 0.14, k.y(0.72)).C(x1 - k.q * 0.04, k.y(0.84), x1 + k.q * 0.02, k.y(1.0), x1 + k.q * 0.03, k.T + k.h * 0.14)
    return feet(k, 0, 0, 1, s) + [a]


# ---------------------------------------------------------------- signs above and below. x = 0 is the right edge of the letter's stem
def mark(u, cls):
    def deco(fn):
        def draw(P):
            k = K(P); st = [s if isinstance(s, Dot) else wide(s, k, k.sw) for s in fn(k)]
            return st
        MARKS[name(u)] = (u, cls, draw)
        return fn
    return deco


def sring(k, cx, cy): return lp.ring(cx, cy, k.sr, k.sr)


class Dome:
    """The low dome of sara i: from x0 to x1, e half the stroke, y the base, t the top."""

    def __init__(self, k):
        self.e = k.sw / 2; self.x1 = -self.e; self.x0 = -k.q * 0.90 - k.W * 0.6 + 0.35 * max(0, k.more); self.y = self.e; self.t = self.y + k.P.xh * 0.180 + k.sw * 0.55

    def draw(self, x1=None):
        x1 = self.x1 if x1 is None else x1; w = x1 - self.x0
        return S(x1, self.y).L(self.x0, self.y).C(self.x0 + w * 0.04, self.t - (self.t - self.y) * 0.25, self.x0 + w * 0.26, self.t, self.x0 + w * 0.52, self.t).C(x1 - w * 0.22, self.t, x1 - w * 0.03, self.t - (self.t - self.y) * 0.4, x1, self.y)


@mark(0xE34, "top")
def m_i(k): return [Dome(k).draw()]


@mark(0xE35, "top")
def m_ii(k): d = Dome(k); return [d.draw(), S(d.x1, d.y).L(d.x1, d.t + k.sw * 0.55 + k.P.xh * 0.025)]


@mark(0xE37, "top")
def m_uee(k):
    d = Dome(k); g = k.sw + k.P.xh * 0.075; return [d.draw(d.x1), S(d.x1, d.y).L(d.x1, d.t + k.sw * 0.55 + k.P.xh * 0.025), S(d.x1 - g, d.t - k.sw * 0.7).L(d.x1 - g, d.t + k.sw * 0.55)]


@mark(0xE36, "top")
def m_ue(k): d = Dome(k); x = d.x1 + k.sr * 0.3; return [d.draw(), sring(k, x - k.sr * 0.6, d.t + k.sr * 0.1)]


@mark(0xE4D, "top")
def m_nikhahit(k): r = k.sr * 1.12 + k.sw / 2; return [lp.ring(-r * 0.95, r, k.sr * 1.12, k.sr * 1.12)]


@mark(0xE31, "top")
def m_hanakat(k):
    cx = -k.q * 0.48; y = k.sw / 2; e = k.q * 0.13; t = y + k.sr * 2 + k.sw * 0.2
    return [sring(k, cx, y + k.sr), S(cx, y).C(cx + k.q * 0.32, y - k.sw * 0.1, e - k.q * 0.02, y + k.sr * 0.5, e, t)]


@mark(0xE48, "top")
def m_ek(k): return [S(-k.w, k.sw / 2).L(-k.w, k.P.xh * 0.26 + k.sw * 0.2)]


@mark(0xE49, "top")
def m_tho(k):
    y = k.sw / 2; cx = -k.q * 0.36; cy = y + k.sr + k.P.xh * 0.085; xs = cx + k.sr * 0.45; e = k.q * 0.13
    return [sring(k, cx, cy), S(cx + k.sr, cy).C(cx + k.sr, cy - k.sr * 0.8, xs, y + k.P.xh * 0.05, xs - k.q * 0.05, y).C(xs + k.q * 0.14, y, e - k.q * 0.06, y + k.sr, e, cy + k.sr)]


@mark(0xE4A, "top")
def m_tri(k):
    y = k.sw / 2; more = max(0, k.more); cx = -k.q * 0.74 - 1.0 * more; r = k.sr; t = y + r * 2 + k.P.xh * 0.14 + 0.14 * more; x = cx - r; xr = -k.q * 0.10
    s = S(x, y + r).L(x, t - r * 0.8).C(x, t - r * 0.2, x + r * 0.4, t, x + r * 0.9, t).L((x + xr) / 2 + r * 0.25, t - r * (1.0 - 0.006 * more)).L(xr - r * 0.7, t).C(xr - r * 0.2, t, xr, t - r * 0.3, xr, t - r)
    return [sring(k, cx, y + r), s.L(xr, y + r * 0.35), S(xr, y + r * 0.35).C(xr + k.q * 0.14, y + r * 0.4, xr + k.q * 0.20, y + r * 1.3, xr + k.q * 0.23, t + y * 0.8)]


@mark(0xE4B, "top")
def m_chattawa(k): a = k.P.xh * 0.105 + k.sw * 0.25; x = -k.w; y = a + k.sw / 2; return [S(x - a, y).L(x + a, y), S(x, y - a).L(x, y + a)]


@mark(0xE4C, "top")
def m_thanthakhat(k):
    cx = -k.q * 0.20; y = k.sw / 2 + k.sr; return [sring(k, cx, y), S(cx - k.sr, y).C(cx - k.sr, y + k.sr * 1.3, cx + k.sr * 0.8, y + k.sr * 0.9, k.q * 0.13, y + k.sr * 1.9 + k.P.xh * 0.05)]


@mark(0xE4E, "top")
def m_yamakkan(k):
    y = k.sw / 2; a = k.P.xh * 0.10 + k.sw * 0.55; x = -k.q * 0.02; l = x - k.q * 0.22
    return [S(x, y).C(l - k.q * 0.06, y - 2, l - k.q * 0.06, y + a, x - k.q * 0.04, y + a), S(x - k.q * 0.04, y + a).C(l - k.q * 0.03, y + a, l - k.q * 0.03, y + 2 * a, x + k.q * 0.05, y + 2 * a)]


@mark(0xE47, "top")
def m_taikhu(k):
    y = k.sw / 2; r = k.sr; cx = -k.q * 0.20; xl = -k.q * 0.72; t = y + r * 2 + k.P.xh * 0.12; m = xl + (cx - xl) * 0.52
    s = S(k.q * 0.06, t + k.sw * 0.45).C(-k.q * 0.10, t - k.sw * 0.1, -k.q * 0.30, t, -k.q * 0.42, t).C(xl + k.q * 0.05, t, xl, t - r * 0.8, xl, y + r).C(xl, y + r * 0.2, xl + r * 0.3, y, xl + r * 0.8, y).L(m, y + r * 1.15).C(m + r * 0.2, y + r * 0.1, cx - r * 0.7, y, cx, y)
    return [s, sring(k, cx, y + r)]


@mark(0xE38, "bot")
def m_u(k):
    r = k.sr; x = -k.sw / 2; y = -r - k.sw / 2; return [sring(k, x - r, y), S(x, y).L(x, y - r - k.P.xh * 0.125 + 0.25 * max(0, k.more))]


@mark(0xE39, "bot")
def m_uu(k):
    r = k.sr; x1 = -k.sw / 2; x = x1 - k.P.xh * 0.20 - k.sw * 0.7; y = -r - k.sw / 2; b = y - r - k.P.xh * 0.11; c = (x1 - x) * 0.30
    return [sring(k, x - r, y), S(x, y).L(x, b + c).arc(x + c, b + c, c, c, 180, 270).L(x1 - c, b).arc(x1 - c, b + c, c, c, 270, 360).L(x1, -k.sw / 2)]


@mark(0xE3A, "bot")
def m_phinthu(k): r = k.sw * 0.80; return [Dot(-k.w, -r, r)]


# ---------------------------------------------------------------- where marks go, and features
def anchors(n, P, st, given):
    import varstroke
    k = K(P); right = max(s.p.computeTightBounds().right() + k.w for s in st if not isinstance(s, Dot))
    top = given.get("top", right); bot = given.get("bot", given.get("top", right)); g = P.xh * 0.105
    return dict(top=(top, k.T + g + given.get("high", 0)), bot=(bot, given.get("low", 0) - g))


def mark_code(at, box, p):
    import sys
    return lp.marks(sys.modules[__name__], at, box, p)


BELOW = "[uni0E38 uni0E39 uni0E3A]"                         # the foot of yo ying and tho than makes room for a sign below
FEATURES = f"""feature ccmp {{
  sub uni0E0D' {BELOW} by uni0E0D.short;
  sub uni0E10' {BELOW} by uni0E10.short;
}} ccmp;
"""
