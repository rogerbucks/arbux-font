"""Arbux Lao: original drawings for the whole Lao script, with its rings. Shares its measurements and some letters with Thai.

A labelled preview until native readers approve it (docs/overseas-scripts.md). What every character must look like: docs/scripts/lao.txt.
Lao is rounder than Thai: stems sweep into wide bowls. Signs above and below sit over the middle of the letter.
A letter function works as in script_thai.py; mid = the x that signs are centred on, when that is not the middle of the letter.
"""
from skeleton import S, Dot
import loops as lp
import script_thai as th
from loops import loop, wide


class K(lp.K):
    """Lao letters are wider than Thai ones."""

    def __init__(self, P):
        super().__init__(P); self.q *= 1.12


COMPOSED = {}
LETTERS, MARKS, letter, mark = lp.alphabet(K)
KERNED = [*range(0xE81, 0xEB1), 0xEB2, 0xEB3, 0xEBD, *range(0xEC0, 0xEC7), *range(0xEDC, 0xEE0)]
METRICS = (1060, -330)
SPACE = 1.00
FEATURES = ""


def height(P): return K(P).T
def zone(n, P): return (0, K(P).T), 1.26
def more(k): return max(0, k.more)


# ---------------------------------------------------------------- parts
def shoulder(k, xs, x1, foot, y=0.66):
    """From the foot of the right leg up, over a round shoulder and down to land on the stem xs."""
    rx = (x1 - xs) * 0.52; ry = k.h * 0.34; xm = x1 - rx
    return S(x1, foot).L(x1, k.t - ry).arc(xm, k.t - ry, rx, ry, 0, 90, 2.2).C(xs + (xm - xs) * 0.45, k.t, xs + k.w * 0.4, k.y(y + 0.13), xs, k.y(y))


def bowl(k, s, x0, x1, top, r=0.34):
    """From s, down the left side at x0, round the base and up the right side at x1 to top."""
    ry = k.h * r; return s.L(x0, k.b + ry).arc((x0 + x1) / 2, k.b + ry, (x1 - x0) / 2, ry, 180, 360, 2.3).L(x1, top)


def neck(k, x0=None, top=None):
    """A ring at the top left whose stem sweeps back to the left into a bowl. Returns the stroke, the ring and the bowl's left x."""
    x0 = k.w if x0 is None else x0; xs = k.ro + k.d; cy = k.T - k.ro; y = cy - k.w * 0.9
    s = S(xs, y).C(xs, y - k.h * 0.20, x0, k.y(0.52), x0, k.y(0.345))
    return s, loop(k, k.ro, cy), x0


def hang(k, x1, notch=False, r=None):
    """A stroke that rises from a hanging ring at the top left and runs over it as a roof, down to the right side x1."""
    f = (0.74 if notch else 0.86) - 0.0024 * more(k); hr, lw = k.hr * f, k.lw * f; ro = hr + lw; cy = k.T - k.W - k.gap * 0.50 - ro - (k.h * 0.045 if notch else 0); xl = k.w; rl = ro * 0.95; ry = k.h * 0.32 if r is None else r
    s = S(xl, min(cy + k.w * 1.6, k.t - rl - 2)).L(xl, k.t - rl)
    if notch:
        m = xl + (x1 - xl) * 0.52; a = (m - xl) * 0.42; b = (x1 - m) * 0.45
        s.C(xl, k.t - rl * 0.4, xl + a * 0.5, k.t, xl + a, k.t).C(m - a * 0.35, k.t, m - a * 0.1, k.t - k.h * 0.06, m, k.t - k.h * 0.09)
        s.C(m + b * 0.1, k.t - k.h * 0.06, m + b * 0.35, k.t, m + b, k.t).C(x1 - b * 0.35, k.t, x1, k.t - ry * 0.45, x1, k.t - ry)
    else:
        s.C(xl, k.t - rl * 0.35, xl + rl * 0.5, k.t, xl + rl * 1.35, k.t).L(x1 - (x1 - xl) * 0.42, k.t).C(x1 - (x1 - xl) * 0.12, k.t, x1, k.t - ry * 0.45, x1, k.t - ry)
    return s, loop(k, ro, cy, hr, lw)


def sway(k, s, x1, down):
    """From the right side x1 back to a round bottom left, then a wave along the line that ends in a foot on the right."""
    x0 = k.w; lift = 0.0011 * more(k); top = k.y(0.17 - 0.0009 * more(k)); s.C(x1, k.y(0.41 - lift), x0, k.y(0.41 - lift), x0, k.y(0.17)).C(x0, k.y(0.06), x0 + k.q * 0.10, k.b, x0 + k.q * 0.25, k.b)
    s.C(x0 + k.q * 0.44, k.b, x0 + k.q * 0.46, top, x0 + k.q * 0.64, top)
    if down:
        return s.C(x1 - k.w * 0.4, top, x1, k.y(0.10), x1, k.y(-0.02)).L(x1 + k.q * 0.03, k.D + k.w)
    return s.C(x0 + k.q * 0.80, top, x1, k.y(0.13), x1 + k.q * 0.03, k.b)


def waist(k, s, foot, x0=None, ring=False):
    """The step inward at the waist: s comes down the left side at x0, turns in to a short bar, and a second bulge goes on to foot(stroke)."""
    x0 = k.w if x0 is None else x0; xb = x0 + k.q * 0.36; y = k.y(0.52)
    s.C(x0, k.y(0.60), x0 + k.q * 0.08, y, xb, y)
    return s, foot(S(xb, y).C(x0 + k.q * 0.10, y, x0, k.y(0.42), x0, k.ro + k.w * 0.9 if ring else k.y(0.27)))


def footring(k, x, side=1): return loop(k, x + side * k.d, k.ro)


def vault(k, x0, x1, foot, y0, rise=0.52):
    """An arch from the foot of the right leg to y0 on the left leg."""
    return th.arch(k, x0, x1, foot, y0, rise=rise)


def twin(k, s, x0, x1, top):
    """A base of two small cups with a peak between them, then up the right side to top."""
    m = (x0 + x1) / 2; a = (m - x0); ry = k.h * 0.17; p = k.y(0.24)
    s.L(x0, k.b + ry).C(x0, k.b + ry * 0.35, x0 + a * 0.12, k.b, x0 + a * 0.42, k.b).C(m - a * 0.22, k.b, m - a * 0.06, k.y(0.12), m, p)
    return s.C(m + a * 0.06, k.y(0.12), m + a * 0.22, k.b, x1 - a * 0.42, k.b).C(x1 - a * 0.12, k.b, x1, k.b + ry * 0.35, x1, k.b + ry).L(x1, top)


def hook(k, s, x1, x0):
    """Down the right side below the line, then left into a round hook."""
    b = k.D + k.w; r = k.q * 0.24
    return s.L(x1, b + r).C(x1, b + r * 0.4, x1 - r * 0.4, b, x1 - r, b).C(x0 + k.q * 0.22, b, x0 + k.q * 0.08, b + k.h * 0.03, x0, b + k.h * 0.10)


def under(k, s, x): return s.L(x, k.y(-0.05)).L(x + k.q * 0.03, k.D + k.w)


def curl(k, s, cy):
    """From the right side round the base and up a little into the bottom of a ring at the left. s stands at the right side."""
    x1, y = s.cur; m = k.w + (x1 - k.w) * 0.52; hr, lw = k.hr * 0.90, k.lw * 0.88; ro = hr + lw; cy -= k.ro - ro
    s.C(x1, k.y(0.08), x1 - (x1 - m) * 0.35, k.b, m, k.b).C(m - (m - ro) * 0.30, k.b, ro + k.w * 1.7 + (m - ro) * 0.2, cy - ro + k.w, ro + k.w * 1.7, cy - ro + k.w)
    return [s, loop(k, ro, cy, hr, lw)]


def low(k): return k.ro + k.h * 0.015 - 0.05 * more(k)


def zig(k, x1, flick=True):
    """The top of ho tam: a roof with a flick at the right, round the left, then a step across to the right side x1."""
    x0 = k.w * 1.1
    s = S(x1 + k.q * 0.04, k.T + k.h * 0.03) if flick else S(x1 + k.q * 0.01, k.y(0.86))
    if flick:
        s.C(x1 - k.q * 0.03, k.y(0.80), x1 - k.q * 0.22, k.y(0.86), k.q * 0.50, k.y(0.96)).C(k.q * 0.42, k.t, k.q * 0.34, k.t, k.q * 0.29, k.t)
    else:
        s.C(x1 - k.q * 0.12, k.y(0.97), x1 - k.q * 0.32, k.t, k.q * 0.40, k.t)
    return s.C(k.q * 0.12, k.t, x0, k.y(0.94), x0, k.y(0.79)).C(x0, k.y(0.56), x1, k.y(0.71), x1, k.y(0.33))


def tailed(k, x, y, reach=0.52):
    """A small ring whose tail sweeps up to the right, across the stem."""
    hr, lw = k.hr * 0.78, k.lw * 0.86; return th.comma(k, x, y, hr, lw, k.q * reach, k.h * 0.20)


def cross(k, x1): return tailed(k, x1 - k.q * 0.33 - 0.2 * more(k), k.y(0.40))


def swing(k, xs, x1, top):
    """A cup that leaves the stem xs low and rises at x1."""
    xs += k.W - k.lw; return S(xs, k.y(0.24)).C(xs + k.q * 0.08, k.y(0.06), xs + k.q * 0.18, k.b, xs + (x1 - xs) * 0.55, k.b).C(x1 - k.q * 0.10, k.b, x1, k.y(0.10), x1, k.y(0.28)).L(x1, top)


def curlfoot(k, s, xs): return s.L(xs, k.y(0.24)).C(xs, k.y(0.10), xs - k.q * 0.06, k.b, xs - k.q * 0.24, k.b)


def tall(k, x): return dict(top=x - k.w - k.P.xh * 0.06 - k.q * 0.46 - 0.6 * more(k))
def rise(k): return k.A + k.h * 0.04 - k.w


# ---------------------------------------------------------------- consonants
def ko(k, foot, side=-1):
    xs = k.ro + k.d; x1 = xs + k.q * 0.80; cy = k.T - k.ro; s = shoulder(k, xs, x1, k.b)
    if foot:
        s = shoulder(k, xs, x1, k.D + k.w)
    return [S(xs, k.ro + k.w * 0.9).L(xs, cy - k.w * 0.9), loop(k, k.ro, cy), footring(k, xs, side), s], x1


@letter(0xE81)
def ko_(k): return ko(k, False)[0]


@letter(0xE82)
def kho_sung(k): x1 = k.q * 0.90 + 0.5 * more(k); s, r = hang(k, x1); return [sway(k, s, x1, False), r]


@letter(0xE8A)
def so_tam(k): x1 = k.q * 0.90 + 0.5 * more(k); s, r = hang(k, x1); return [sway(k, s, x1, True), r]


@letter(0xE8C)
def cho_tam(k): x1 = k.q * 0.96 + 0.3 * more(k); s, r = hang(k, x1, True); return [sway(k, s, x1, True), r]


def kho_tam(k, x1):
    s = vault(k, k.w, x1, k.b, k.y(0.72), 0.27); a, b = waist(k, s, lambda s: s, ring=True); return [a, b, footring(k, k.w)]


@letter(0xE84)
def kho_tam_(k): return kho_tam(k, k.q * 0.98)


def pali_head(k):
    """The notched head of kho pali and tho pali, swept back into a bowl."""
    x = k.ro * 2 + k.gap * 1.1 + k.w + 0.5 * more(k); s, r = hang(k, x, True); x0 = k.q * 0.34; s.C(x, k.y(0.44), x0, k.y(0.46), x0, k.y(0.25)); return s, r, x0


@letter(0xE86)
def kho_pali(k):
    s, r, x0 = pali_head(k); x1 = x0 + k.q * 0.76 + 0.3 * more(k); x2 = x1 + k.q * 0.60; return [bowl(k, s, x0, x1, k.t, 0.25), r, bowl(k, S(x1, k.y(0.4)), x1, x2, k.t, 0.25)]


@letter(0xE87)
def ngo(k): x1 = k.q * 0.86; s, r = hang(k, x1); return [hook(k, s, x1, k.q * 0.06), r]


@letter(0xE88)
def cho_chan(k): x1 = k.q * 0.94; s, _ = th.roof(k, 0, x1); return th.chan(k, x1, k.q * 0.50 + k.w, k.y(0.50), s, 0)


@letter(0xE89)
def cho_pali(k):
    x1 = k.q * 0.98; s, _ = th.roof(k, 0, x1); hr, lw = k.hr * 0.82, k.lw * 0.84; ro = hr + lw; xs = ro * 2 - lw / 2; cy = k.y(0.50)
    leg = wide(S(xs, ro + lw * 0.4).L(xs, cy - lw * 0.4), k, lw)
    return [s.L(x1, k.b), leg, loop(k, ro, ro, hr, lw), loop(k, ro, cy, hr, lw), wide(S(xs, k.y(0.20)).C(xs + k.q * 0.14, k.y(0.20), x1 - k.q * 0.20, k.y(0.12) + k.z, x1, k.b + k.z), k, k.W)]


def nyo(k, x1, base):
    """A ring at the top left inside a bulge, the waist, then a base."""
    cy = k.T - k.ro; s = S(k.w, cy - k.w * 0.9).L(k.w, k.y(0.70)); a, b = waist(k, s, base); return [a, b, loop(k, k.ro, cy)]


@letter(0xE8D)
def nyo_(k): x1 = k.q * 0.96; return nyo(k, x1, lambda s: bowl(k, s, k.w, x1, k.t, 0.26))


@letter(0xEA2)
def yo(k): x1 = k.q * 0.96; return nyo(k, x1, lambda s: bowl(k, s, k.w, x1, rise(k), 0.26)), tall(k, x1)


@letter(0xE8E)
def nyo_pali(k):
    x1 = k.q * 0.90; x2 = x1 + k.q * 0.62; ry = k.h * 0.28; m = (x1 + x2) / 2; r = (x2 - x1) / 2; ra = k.h * 0.27
    s = S(x2, k.t).L(x2, k.b + ry).arc(m, k.b + ry, r, ry, 0, -180, 2.3).L(x1, k.t - ra).arc((k.w + x1) / 2, k.t - ra, (x1 - k.w) / 2, ra, 0, 180, 2.3).L(k.w, k.y(0.72))
    a, b = waist(k, s, lambda s: s, ring=True); return [a, b, footring(k, k.w)]


@letter(0xE8F)
def to_pali(k): x1 = k.q * 1.02 + 0.3 * more(k); return nyo(k, x1, lambda s: twin(k, s, k.w, x1, k.t))


@letter(0xE90)
def tho_pali(k):
    xs = k.ro + k.d; x1 = xs + k.q * 0.72; s = vault(k, k.w, x1, k.D + k.w, k.y(0.72), 0.27); s.C(k.w, k.y(0.54), xs, k.y(0.56), xs, k.y(0.38)).L(xs, k.ro + k.w * 0.9); return [s, footring(k, xs, -1)]


@letter(0xE91)
def do_pali(k):
    s, r, x0 = pali_head(k); return [tho(k, s, x0, x0 + k.q * 0.76 + 0.3 * more(k), k.q * 0.56, 0.25), r]


def tho(k, s, x0, x1, span, r=0.32):
    """A bowl whose right side runs up into an arch that comes down at the right."""
    x2 = x1 + span; ry = min(span / 2, k.h * 0.4); s = bowl(k, s, x0, x1, k.t - ry, r); return s.arc((x1 + x2) / 2, k.t - ry, span / 2, ry, 180, 0, 2.3).L(x2, k.b)


@letter(0xE92)
def tho_pali2(k):
    x1 = k.q * 1.04 + 0.4 * more(k); x2 = x1 + k.q * 0.60; s = th.notched(k, k.w, x1, k.ro + k.w * 0.9, k.ro + k.w * 1.3)
    return [s, footring(k, k.w), loop(k, x1 - k.d, k.ro), S(x1 - k.d + k.w * 0.9, k.ro * 2 - k.w).C(x1 + k.q * 0.10, k.ro * 2 - k.w, x1 + k.q * 0.06, k.b, x1 + k.q * 0.32, k.b).C(x2 - k.w * 0.4, k.b, x2, k.y(0.08), x2, k.y(0.24)).L(x2, k.t)]


@letter(0xE93)
def no_pali(k):
    x1 = k.q * 0.72 + 0.3 * more(k); x2 = x1 + k.q * 0.68; return [vault(k, k.w, x1, k.b, k.ro + k.w * 1.3), footring(k, k.w), shoulder(k, x1, x2, k.b)]


@letter(0xE94)
def do_dek(k): return [vault(k, k.w, k.q * 0.96, k.b, k.ro + k.w * 1.3), footring(k, k.w)]


@letter(0xE95)
def to(k): x1 = k.q * 1.0 + 0.3 * more(k); return [th.notched(k, k.w, x1, k.b, k.ro + k.w * 1.3), footring(k, k.w)]


@letter(0xE96)
def tho_sung(k): return ko(k, True, 1)[0]


@letter(0xE97)
def tho_tam(k): s, r, x0 = neck(k); return [tho(k, s, x0, x0 + k.q * 0.66, k.q * 0.56), r]


@letter(0xE98)
def tho_pali3(k):
    x1 = k.q * 0.94 + 0.3 * more(k); s = zig(k, x1); m = x1 * 0.62; cy = low(k) + 0.25 * more(k); x0 = k.w
    s.C(x1, k.y(0.06), x1 - k.q * 0.04, k.b, x1 - k.q * 0.14, k.b).C(m + k.q * 0.08, k.b, m + k.q * 0.03, k.y(0.10), m, k.y(0.18))
    s.C(m - k.q * 0.04, k.y(0.08), m - k.q * 0.10, k.b, x0 + k.q * 0.22, k.b).C(x0 + k.q * 0.06, k.b, x0, k.y(0.01), x0, cy - k.w * 1.25)
    return [s, loop(k, k.ro, cy)], dict(high=k.h * 0.025)


@letter(0xE99)
def no(k):
    xs = k.ro + k.d; x1 = xs + k.q * 0.72; cy = k.T - k.ro
    return [curlfoot(k, S(xs, cy - k.w * 0.9), xs), loop(k, k.ro, cy), swing(k, xs, x1, k.t)]


def bo(k, top): s, r, x0 = neck(k); x1 = x0 + k.q * 0.92; return [bowl(k, s, x0, x1, top), r], x1


@letter(0xE9A)
def bo_(k): return bo(k, k.t)[0]


@letter(0xE9B)
def po(k): st, x = bo(k, rise(k)); return st, tall(k, x)


def pho(k, top, width=1.0):
    x1 = k.q * width + 0.3 * more(k); cy = k.T - k.ro; return [twin(k, S(k.w, cy - k.w * 0.9), k.w, x1, top), loop(k, k.ro, cy)], x1


@letter(0xE9C)
def pho_sung(k):
    st, x = pho(k, k.y(0.66), 1.12); st[0].C(x, k.y(0.86), x + k.q * 0.13, k.y(0.90), x + k.q * 0.15, k.T + k.h * 0.06)
    return st + [loop(k, x - k.d, k.T - k.ro)], dict(mid=x / 2)


@letter(0xE9D)
def fo_tam(k): st, x = pho(k, rise(k)); return st, tall(k, x)


def pho_tam(k, top):
    s, r, x0 = neck(k); x1 = x0 + k.q * 0.62; x2 = x1 + k.q * 0.56
    return [bowl(k, s, x0, x1, k.t, 0.26), r, bowl(k, S(x1, k.y(0.4)), x1, x2, top, 0.26)], x2


@letter(0xE9E)
def pho_tam_(k): return pho_tam(k, k.t)[0]


@letter(0xE9F)
def fo_sung(k): st, x = pho_tam(k, rise(k)); return st, tall(k, x)


@letter(0xEA0)
def pho_pali(k):
    x0 = k.w; xs = max(k.ro + k.d, k.q * 0.44); r = (xs - x0) / 2; x1 = xs + k.q * 0.74
    s = S(x0 + k.q * 0.10, k.y(0.58)).C(x0 + k.q * 0.01, k.y(0.63), x0, k.y(0.70), x0, k.t - r * 1.1).arc(x0 + r, k.t - r * 1.1, r, r * 1.1, 180, 0, 2.2).L(xs, k.ro + k.w * 0.9)
    return [s, footring(k, xs, -1), shoulder(k, xs, x1, k.b)]


@letter(0xEA1)
def mo(k): xs = k.ro + k.d; x1 = xs + k.q * 0.74; return [S(xs, k.t).L(xs, k.ro + k.w * 0.9), footring(k, xs, -1), swing(k, xs, x1, k.t)]


@letter(0xEA3)
def ro(k): x1 = k.q * 0.90; return curl(k, zig(k, x1, False), low(k))


def lo_low(k, s, x1):
    """The lower half of lo: down the right side, a small turn at the foot, then up over a ring at the bottom left."""
    x0 = k.w; top = k.ro + k.e + k.h * 0.02
    s.L(x1, k.y(0.18)).C(x1, k.y(0.05), x1 - k.q * 0.04, k.b, x1 - k.q * 0.13, k.b).C(x1 - k.q * 0.30, k.b, x1 - k.q * 0.24, top, x0 + k.q * 0.30, top)
    return [s.C(x0 + k.q * 0.08, top, x0, top - k.h * 0.02, x0, k.ro + k.w * 0.9), loop(k, k.ro, k.ro)]


@letter(0xEA5)
def lo(k): x1 = k.q * 1.0 + 0.3 * more(k); s, _ = th.roof(k, 0, x1); return lo_low(k, s, x1)


def lid(k, x1, start):
    """The closed top of so sung and o: a bar at the waist, round the left and over the roof to the right side."""
    x0 = k.w; y = k.y(0.635); m = x0 + (x1 - x0) * 0.48
    return start(y, m).C(x0 + k.q * 0.12, y, x0, k.y(0.71), x0, k.y(0.82)).C(x0, k.y(0.94), x0 + k.q * 0.13, k.t, m, k.t).C(x1 - k.q * 0.14, k.t, x1, k.y(0.93), x1, k.y(0.72))


@letter(0xEAA)
def so_sung(k):
    x1 = k.q * 1.0 + 0.3 * more(k); s = lid(k, x1, lambda y, m: S(x1 + k.q * 0.10, k.T + k.h * 0.07).C(x1 + k.q * 0.02, k.y(0.80), x1 - k.q * 0.18, y, m, y)); return lo_low(k, s, x1), dict(high=k.h * 0.07 + k.w * 0.8)


@letter(0xEAD)
def o(k):
    x1 = k.q * 0.94; s = lid(k, x1, lambda y, m: S(x1 - k.w * 0.5, k.y(0.70)).C(x1 - k.q * 0.10, k.y(0.65), x1 - k.q * 0.20, y, m, y)); return curl(k, s.L(x1, k.y(0.34)), low(k))


@letter(0xEA7)
def vo(k): x1 = k.q * 0.94; s, _ = th.roof(k, k.q * 0.02, x1); return curl(k, s.L(x1, k.y(0.34)), low(k))


@letter(0xEA8)
def so_pali(k): x1 = k.q * 1.08 + 0.4 * more(k); return kho_tam(k, x1) + cross(k, x1), dict(mid=x1 / 2)


@letter(0xEA9)
def so_pali2(k): st, x1 = bo(k, k.t); return st + cross(k, x1), dict(mid=x1 / 2)


def ho(k, foot):
    s, r, x0 = neck(k); x1 = k.ro + k.d + k.w + k.gap + k.ro + k.d; x2 = x1 + k.q * 0.70; cy = k.T - k.ro
    return [bowl(k, s, x0, x1, cy - k.w * 0.9), r, loop(k, x1 - k.d, cy), foot(shoulder(k, x1, x2, k.b), x1, x2)], x2


@letter(0xEAB)
def ho_sung(k): return ho(k, lambda s, a, b: s)[0]


@letter(0xEAC)
def lo_pali(k):
    x1 = k.q * 0.90; x0 = k.w; cx = x1 - k.ro + k.w; cy = low(k) + 0.25 * more(k)
    s = S(x1 + k.q * 0.03, k.T + k.h * 0.03).C(x1 - k.q * 0.03, k.y(0.80), x1 - k.q * 0.22, k.y(0.90), k.q * 0.52, k.y(0.97)).C(k.q * 0.22, k.y(1.03), x0, k.y(0.94), x0, k.y(0.78))
    a, b = waist(k, s, lambda s: s.C(x0, k.y(0.08), x0 + k.q * 0.14, k.b, (x0 + x1) / 2, k.b).C(x1 - k.q * 0.10, k.b, x1, k.y(0.01), x1, cy - k.w * 1.25)); return [a, b, loop(k, cx, cy)]


@letter(0xEAE)
def ho_tam(k): x1 = k.q * 0.90; return curl(k, zig(k, x1), low(k)), dict(high=k.h * 0.025)


@letter(0xEDC)
def ho_no(k):
    st, x2 = ho(k, lambda s, a, b: curlfoot(k, shoulder_down(k, a, b), b)); return st + [swing(k, x2, x2 + k.q * 0.66, k.t)]


def shoulder_down(k, xs, x1):
    """The shoulder drawn the other way, from the stem to the right leg, so the leg can go on."""
    rx = (x1 - xs) * 0.52; ry = k.h * 0.34; xm = x1 - rx
    return S(xs, k.y(0.66)).C(xs + k.w * 0.4, k.y(0.79), xs + (xm - xs) * 0.45, k.t, xm, k.t).arc(xm, k.t - ry, rx, ry, 90, 0, 2.2, join=False)


@letter(0xEDD)
def ho_mo(k):
    st, x2 = ho(k, lambda s, a, b: shoulder_down(k, a, b + 0.4 * more(k)).L(b + 0.4 * more(k), k.ro + k.w * 0.9)); x2 += 0.4 * more(k)
    return st + [footring(k, x2, -1), swing(k, x2, x2 + k.q * 0.66, k.t)]


@letter(0xEDE)
def kh_go(k): st, x1 = ko(k, False); return st + cross(k, x1 + k.q * 0.03), dict(mid=x1 / 2)


@letter(0xEDF)
def kh_nyo(k): x1 = k.q * 0.98 + 0.4 * more(k); return nyo(k, x1, lambda s: bowl(k, s, k.w, x1, k.t, 0.26)) + tailed(k, x1 - k.q * 0.27, k.y(0.46), 0.46), dict(mid=x1 / 2)


# ---------------------------------------------------------------- vowels and signs that stand on the line
@letter(0xEAF)
def ellipsis(k):
    x1 = k.q * 0.80; hr, lw = k.hr * 0.9, k.lw; cy = k.T - hr - lw; y = cy - hr - lw / 2
    return [S(x1, k.b).L(x1, k.t), wide(S(0, y).C(k.q * 0.34, y - k.h * 0.02, x1 - k.q * 0.08, y + k.h * 0.08, x1, k.T - lw * 1.6), k, lw), loop(k, 0, cy, hr, lw)]


@letter(0xEB0)
def a(k): return th.LETTERS["uni0E30"][1].shape(k)


@letter(0xEB2)
def aa(k): x1 = k.ro * 2 + k.gap + k.w; s, r = hang(k, x1, r=k.h * 0.24); return [s.L(x1, k.b), r]


@letter(0xEB3)
def am(k): st = aa(k); r = k.sr * 1.12 + k.sw / 2; return st + [wide(lp.ring(k.ro * 0.6, k.T + k.P.xh * 0.105 + r, k.sr * 1.12, k.sr * 1.12), k, k.sw)]


@letter(0xEBD)
def nyo_sign(k):
    x1 = k.q * 0.84; s = zig(k, x1).L(x1, k.D + k.h * 0.30); b = k.D + k.w; cy = k.D + low(k) + k.h * 0.05
    return [s.C(x1, b + k.h * 0.08, x1 - k.q * 0.10, b, k.q * 0.42, b).C(k.q * 0.18, b, k.w, b + k.h * 0.09, k.w, cy - k.w * 0.9), loop(k, k.ro, cy)]


@letter(0xEC0)
def e(k): return th.LETTERS["uni0E40"][1].shape(k)


@letter(0xEC1)
def ei(k): return th.LETTERS["uni0E41"][1].shape(k)


@letter(0xEC2)
def oo(k):
    A = k.A + k.h * 0.10; l = -k.q * 0.27
    s = S(k.q * 0.38, A + k.h * 0.05).C(k.q * 0.32, A - k.h * 0.14, k.q * 0.16, A - k.h * 0.07, k.q * 0.02, A - k.h * 0.02).C(-k.q * 0.12, A + k.h * 0.03, l, A + k.h * 0.01, l, A - k.h * 0.12)
    return [s.C(l, A - k.h * 0.27, 0, A - k.h * 0.22, 0, A - k.h * 0.50).L(0, k.ro + k.w * 0.9), loop(k, k.d, k.ro)]


@letter(0xEC3)
def ay(k):
    A = k.A + k.h * 0.12 - k.w; r = k.q * 0.33; cx = k.q * 0.06; x = 0; m = A - r * 1.05
    s = S(cx - r * 0.95, m - k.h * 0.06).C(cx - r * 1.03, m + k.h * 0.09, cx - r, A, cx, A).C(cx + r, A, cx + r * 1.12, m + k.h * 0.02, cx + r * 0.86, m - k.h * 0.10)
    s.C(cx + r * 0.60, m - k.h * 0.24, x, k.y(0.66), x, k.y(0.48)); return [s.L(x, k.ro + k.w * 0.9), loop(k, x + k.d, k.ro)]


@letter(0xEC4)
def ai(k):
    A = k.A + k.h * 0.18 - k.w; x = 0; x1 = k.q * 0.32 + 0.3 * more(k); y = k.y(0.98)
    s = S(x, k.ro + k.w * 0.9).L(x, k.y(0.52)).C(x, k.y(0.72), x1, k.y(0.70), x1, k.y(0.88)).C(x1, y, x1 - k.q * 0.14, y - k.h * 0.02, x + k.q * 0.04, y)
    return [s, S(x + k.q * 0.04, y).C(x - k.q * 0.04, y + k.h * 0.10, x - k.q * 0.10, A - k.h * 0.09, x - k.q * 0.22, A), loop(k, x + k.d, k.ro)]


@letter(0xEC6)
def ko_la(k):
    x1 = k.q * 0.98 + 0.3 * more(k); cy = k.y(0.47); s = hook(k, th_notched(k, k.w, x1, cy + k.w * 0.9), x1, k.q * 0.08); return [s, loop(k, k.ro, cy)]


def th_notched(k, x0, x1, y0):
    """The notched roof from left to right, ready to go on down the right side."""
    m = (x0 + x1) / 2; r = (x1 - x0) * 0.27; ys = k.t - r * 1.25; dip = k.h * 0.16 - 0.30 * more(k)
    s = S(x0, y0).L(x0, ys).arc(x0 + r, ys, r, r * 1.25, 180, 105).L(m, k.t - dip).L(*th._at(x1 - r, ys, r, r * 1.25, 75)).arc(x1 - r, ys, r, r * 1.25, 75, 0, join=False)
    return s


# ---------------------------------------------------------------- digits
@letter(0xED0)
def zero(k): r = k.q * 0.43; return [lp.ring(r, (k.t + k.b) / 2, r, k.h / 2)]


@letter(0xED1)
def one(k): return th.LETTERS["uni0E51"][1].shape(k)


def tail(k, x, x0, y):
    """The top of two, four and five: from a tail at the top right down to the left side x0 at y."""
    return S(x, k.T + k.h * 0.12).C(x - k.q * 0.03, k.y(0.88), k.q * 0.50, k.y(0.86), k.q * 0.32, k.y(0.76)).C(k.q * 0.12, k.y(0.66), x0, k.y(0.56), x0, y)


@letter(0xED2)
def two(k):
    x1 = k.q * 0.96; x0 = k.w; cy = low(k) + k.h * 0.06; s = tail(k, x1 - k.q * 0.05, x0, k.y(0.34))
    s.C(x0, k.y(0.10), x0 + k.q * 0.16, k.b, x0 + (x1 - x0) * 0.52, k.b).C(x1 - k.q * 0.10, k.b, x1, k.y(0.04), x1, cy - k.w * 0.9); return [s, loop(k, x1 + k.w - k.ro, cy)]


def eave(k, x1, x0):
    """The slanting roof of three and six, down to the right side x1."""
    y = k.T + k.h * 0.13 + 0.45 * more(k); return S(x1 + k.q * 0.03, y - k.h * 0.13).L(x0 + k.q * 0.22, y).C(x0 + k.q * 0.02, y + k.h * 0.03, x0 - k.q * 0.02, y - k.h * 0.17, x0 + k.q * 0.14, k.y(0.945)).C(x1 - k.q * 0.24, k.y(0.85), x1, k.y(0.83), x1, k.y(0.60))


@letter(0xED3)
def three(k):
    xs = k.ro + k.d; x1 = xs + k.q * 0.70; s = eave(k, x1, k.q * 0.18)
    s.L(x1, k.y(0.28)).C(x1, k.y(0.10), x1 - k.q * 0.10, k.b, xs + (x1 - xs) * 0.55, k.b).C(xs + k.q * 0.18, k.b, xs + k.q * 0.06, k.y(0.06), xs, k.y(0.24))
    return [s, S(xs, k.y(0.58)).L(xs, k.ro + k.w * 0.9), footring(k, xs, -1)]


def four(k):
    x0 = k.w; x1 = k.q * 0.94; cx = x1 - k.ro; cy = k.y(0.44); xs = cx - k.d
    s = tail(k, x1 - k.q * 0.06, x0, k.y(0.30)).C(x0, k.y(0.08), x0 + k.q * 0.05, k.b, x0 + k.q * 0.14, k.b).C(xs - k.q * 0.14, k.b, xs - k.q * 0.03, k.y(0.12), xs, k.y(0.24))
    return [s, S(xs, cy - k.w * 0.9).L(xs, k.y(0.20)).C(xs + k.q * 0.03, k.y(0.07), xs + k.q * 0.16, k.b, x1 + k.q * 0.03, k.b), loop(k, cx, cy)]


@letter(0xED4)
def four_(k): return four(k)


@letter(0xED5)
def five(k): hr, lw = k.hr * 0.82, k.lw * 0.86; return four(k) + [loop(k, k.q * 0.34, k.y(0.80) + hr + lw * 1.2, hr, lw)]


@letter(0xED6)
def six(k):
    x0 = k.w; x1 = k.q * 1.0 + 0.6 * more(k); cy = k.y(0.57); s = eave(k, x1, k.q * 0.18); m = (x0 + x1) / 2 + 0.2 * more(k); a = m - x0; ry = k.h * 0.17
    s.L(x1, k.b + ry).C(x1, k.b + ry * 0.35, x1 - a * 0.12, k.b, x1 - a * 0.42, k.b).C(m + a * 0.22, k.b, m + a * 0.06, k.y(0.12), m, k.y(0.24))
    s.C(m - a * 0.06, k.y(0.12), m - a * 0.22, k.b, x0 + a * 0.42, k.b).C(x0 + a * 0.12, k.b, x0, k.b + ry * 0.35, x0, k.b + ry).L(x0, cy - k.w * 1.5); hr, lw = k.hr * 0.9, k.lw - 0.25 * more(k); return [s, loop(k, hr + lw, cy, hr, lw)]


@letter(0xED7)
def seven(k): return ko(k, True, -1)[0]


@letter(0xED8)
def eight(k):
    x0 = k.w; x1 = k.q * 0.98 + 0.3 * more(k); cy = k.y(0.42); b = k.D + k.w; hr, lw = k.hr * 0.74, k.lw * 0.80; ro = hr + lw
    s = th_notched(k, x0, x1, cy + k.w * 0.9).L(x1, k.y(0.10)).C(x1, k.y(-0.10), x1 - k.q * 0.20, k.y(-0.10), k.q * 0.44, k.y(-0.15)).C(k.q * 0.14, k.y(-0.20), x0, k.y(-0.24), x0, b + k.h * 0.07).C(x0, b + k.h * 0.01, x0 + k.q * 0.07, b, x0 + k.q * 0.16, b)
    return [s.C(k.q * 0.50, b, k.q * 0.48, k.D + ro * 2 - k.w, x1 - ro * 0.8 - k.w * 1.6, k.D + ro * 2 - k.w), loop(k, k.ro, cy), loop(k, x1 - ro * 0.8, k.D + ro, hr, lw)]


@letter(0xED9)
def nine(k):
    x1 = k.q * 0.74 + 0.3 * more(k); x2 = x1 + k.q * 0.62; ry = k.h * 0.28; ra = min((x1 - k.w) / 2, k.h * 0.4)
    s = S(x2, k.t).L(x2, k.b + ry).arc((x1 + x2) / 2, k.b + ry, (x2 - x1) / 2, ry, 0, -180, 2.3).L(x1, k.t - ra).arc((k.w + x1) / 2, k.t - ra, (x1 - k.w) / 2, ra, 0, 180, 2.3)
    return [s.L(k.w, k.ro + k.w * 1.3), footring(k, k.w)]


# ---------------------------------------------------------------- signs above and below
for _thai, _lao in ((0xE31, 0xEB1), (0xE38, 0xEB8), (0xE39, 0xEB9), (0xE48, 0xEC8), (0xE49, 0xEC9), (0xE4A, 0xECA), (0xE4B, 0xECB), (0xE4D, 0xECD), (0xE4E, 0xECE)):
    mark(_lao, th.MARKS[f"uni{_thai:04X}"][1])(th.MARKS[f"uni{_thai:04X}"][2].shape)


def dome(k, bar, dot):
    """The open dome of the i vowels, with a short bar at its right end and a dot inside where the vowel has them."""
    e = k.sw / 2; r = k.q * 0.33 + 0.3 * more(k); hi = k.P.xh * 0.27 + k.sw * 0.6 + (0.35 * more(k) if dot else 0); f = r * 0.55
    s = S(-f, e).C(-r * 1.05, e + hi * 0.10, -r * 1.12, hi - e, 0, hi - e).C(r * 1.12, hi - e, r * 1.05, e + hi * 0.10, f, e)
    if bar:
        return [s, S(f, e).L(r + k.q * 0.16, e)] + ([Dot(0, hi * 0.40, min(k.sw * 0.62, 40))] if dot else [])
    return [s] + ([Dot(0, hi * 0.40, min(k.sw * 0.62, 40))] if dot else [])


@mark(0xEB4, "top")
def m_i(k): return dome(k, False, False)


@mark(0xEB5, "top")
def m_ii(k): return dome(k, True, False)


@mark(0xEB6, "top")
def m_y(k): return dome(k, False, True)


@mark(0xEB7, "top")
def m_yy(k): return dome(k, True, True)


@mark(0xEBA, "bot")
def m_virama(k): r = k.sw * 0.80; return [Dot(0, -r, r)]


@mark(0xEBB, "top")
def m_kon(k):
    r = k.sr; y = r + k.sw / 2; t = y + r; return [th.sring(k, 0, y), S(0, t).C(r * 1.6, t + k.sw * 0.1, k.q * 0.50, t, k.q * 0.50, k.sw / 2)]


@mark(0xEBC, "bot")
def m_lo(k):
    r = k.sr; y = -r - k.sw / 2; b = y - r; return [th.sring(k, 0, y), S(0, y + r).C(r * 1.8, y + r, k.q * 0.24, b, k.q * 0.40, b).C(k.q * 0.54, b, k.q * 0.58, y, k.q * 0.60, y + r)]


@mark(0xECC, "top")
def m_cancel(k):
    r = k.sr; y = r + k.sw / 2; return [th.sring(k, 0, y), S(-r, y).C(-r, y + r * 1.5, k.q * 0.34, y + r * 0.5, k.q * 0.36, y + r * 2.1 + k.P.xh * 0.04)]


# ---------------------------------------------------------------- where marks go
def anchors(n, P, st, given):
    k = K(P); box = [s.p.computeTightBounds() for s in st if not isinstance(s, Dot)]; g = P.xh * 0.105
    mid = given.get("mid", (min(b.left() for b in box) + max(b.right() for b in box)) / 2)
    return dict(top=(given.get("top", mid), k.T + g + given.get("high", 0)), bot=(given.get("bot", mid), min(0, min(b.top() for b in box) - k.w) - g))


def mark_code(at, box, p):
    import sys
    return lp.marks(sys.modules[__name__], at, box, p, centre=True)
