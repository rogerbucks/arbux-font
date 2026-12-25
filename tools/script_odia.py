"""Arbux Odia: original drawings for the Odia (Oriya) script.

A labelled preview until native readers approve it (docs/overseas-scripts.md). What every character must look like: docs/scripts/odia.txt.
Most letters have a round dome where Hindi has its headline. The part under the dome tells them apart. The second letter of a joined group is a sign below (.low).
"""
import hanging as hg
from hanging import moved, parts
from skeleton import Dot
import script_hindi as hi
from script_punjabi import K, to

LETTERS, MARKS, _letter, mark, _add = hg.alphabet(K)
COMPOSED = {}
METRICS = (1010, -560)
SPACE = 0.80
SIDES = 0.92                                               # side space, as a factor of Arbux Sans
R = 1.00                                                   # x of a right stem; signs above are placed by it on every letter


def height(P): return K(P).T
def name(c): return f"uni{ord(c):04X}"


def add(n, u, fn):
    def bare(k): r = fn(k); st, at = r if isinstance(r, tuple) else (r, {}); return st, {"nohead": 1, "xs": R, **at}
    _add(n, u, bare)


def letter(u, n=None):
    def deco(fn): add(n or f"uni{u:04X}", u, fn); return fn
    return deco


# ---------------------------------------------------------------- domes: from the lower left, up, over and to the right
def room(k): return 0.0010 * k.up                          # bold: tight places open by this much


def rise(k, x=None, y=0.37, l=0.065, top=0.50, left=(0.22, 0.25)):
    if x is None:                                          # out of the leftmost point of what stands under the dome, in its direction
        a, b = left; f = k.w / k.h; return k.pen(a + 0.45 * f * f, b + f).c(a - 0.004, b + f + 0.08, l, 0.47, l, 0.65).c(l, 0.87, l + 0.19, 1.0, top, 1.0)
    return k.pen(x, y).c((x + l) / 2 - 0.01, y + 0.04, l, 0.52, l, 0.65).c(l, 0.87, l + 0.19, 1.0, top, 1.0)


def dome(k, r=1.10, **at):
    """Open at the right."""
    return rise(k, **at).c(r - 0.22, 1.0, r, 0.86, r, 0.62).c(r, 0.53, r - 0.02, 0.45, r - 0.06, 0.38)


def dome_leg(k, r=1.18, s=None, **at):
    """At the right a kink and a short leg."""
    return (s or rise(k, **at)).c(r - 0.24, 1.0, r, 0.84, r, 0.58).c(r, 0.43, r - 0.06, 0.32, r - 0.17, 0.21).l(r + 0.05, 0.0)


def dome_stem(k, r=R, **at):
    """Into a stem at r."""
    return rise(k, **at).c(r - 0.24, 1.0, r - 0.006, 0.93, r - 0.006, 0.66)


# ---------------------------------------------------------------- what stands under the dome
def one(k, x=0.48, rx=0.26, d=0): return k.ring(x, 0.25 - d / 2, rx, 0.25 - d / 2)
def bowl(k, x=0.22, x0=0.44, end=0.48): return k.pen(x0, 0.56).c(x + 0.06, 0.48, x, 0.38, x, 0.24).c(x, 0.08, x + 0.11, 0.0, end, 0.0)
def arch(k, a, b, top=0.50): m = (a + b) / 2; d = 0.55 * (b - a) / 2; return k.pen(a, top - 0.18).c(a, top - 0.06, m - d, top, m, top).c(m + d, top, b, top - 0.06, b, top - 0.18).l(b, 0)
def twins(k, a=0.22, m=0.51, b=0.805, d=0): return [one(k, (a + m) / 2, (m - a) / 2, d), one(k, (m + b) / 2, (b - m) / 2, d)]
def slanted(k, tip=(0.81, 0.54)): return [bowl(k).c(0.66, 0.0, 0.77, 0.08, 0.77, 0.21).c(0.77, 0.32, 0.72, 0.38, 0.66, 0.41), k.pen(*tip).l(0.54, 0.29)]


def eye(k, a, b):
    """A ring whose right side is a leg at b."""
    m = (a + b) / 2; d = (b - a) / 2
    return k.pen(b, 0).l(b, 0.31).c(b, 0.44, m + 0.55 * d, 0.52, m, 0.52).c(m - 0.55 * d, 0.52, a, 0.44, a, 0.29).c(a, 0.15, m - 0.45 * d, 0.08, m, 0.08).c(m + 0.5 * d, 0.08, b - 0.05, 0.13, b - 0.01, 0.20)


def ka_low(k): return [eye(k, 0.20, 0.555), arch(k, 0.555, 0.88)]
def la_low(k): return [k.stem(0.21, 0.32), arch(k, 0.21, 0.51), arch(k, 0.51, 0.81)]
def cup(k, a=0.26, b=0.77, top=0.50): return [k.pen(a + 0.19, 0.56).c(a + 0.06, 0.47, a, 0.40, a, 0.30).c(a, 0.16, a + 0.09, 0.07, a + 0.23, 0.07).c(a + 0.38, 0.07, b - 0.006, 0.11, b - 0.006, 0.28), k.stem(b, top)]
def under_pa(k, x=0.22, x0=0.52, r=R): return k.pen(x0, 0.55).c(x + 0.12, 0.50, x, 0.41, x, 0.25).c(x, 0.08, x + 0.12, 0.0, x + 0.31, 0.0).c(x + 0.54, 0.0, r - 0.006, 0.05, r - 0.006, 0.28)


def nya_row(k, low=0.53):
    """Drawn with thinner strokes in bold: there is a lot in it."""
    r = 0.8 * room(k); f = lambda v: 1 - (1 - v) * (1 - low) / 0.47; o = room(k)
    return moved([k.pen(0.13 - r, 1.0).c(0.03 - r, f(0.80), 0.08 - r, low, 0.54, low).c(0.90, low, 1.04, f(0.64), 1.04, f(0.79)).c(1.04, f(0.93), 0.97, 1.0, 0.87, 1.0).c(0.76, 1.0, 0.695, f(0.93), 0.695, f(0.83)).l(0.695, f(0.72 + 0.5 * o)),
            k.pen(0.695, f(0.83)).c(0.695, f(0.93), 0.62, 1.0, 0.53, 1.0).c(0.42, 1.0, 0.36, f(0.93), 0.36, f(0.83)).c(0.36, f(0.79), 0.36, f(0.76), 0.365, f(0.71 + 0.5 * o))], width=1 - 0.0035 * k.up)


def low_row(k): return moved(nya_row(k), 1, 1, 0, -0.53 * k.h)
def bar(k, x=0.32): return k.pen(x, 0.90).l(0.93, 0.13)
def spot_ring(k, x): return k.ring(x, 0.77, 0.175, 0.175)


# ---------------------------------------------------------------- vowels
def a_(k): return [k.pen(0.11, 0.70).c(0.08, 0.76, 0.07, 0.80, 0.07, 0.85).c(0.07, 0.95, 0.13, 1.0, 0.22, 1.0).c(0.32, 1.0, 0.385, 0.94, 0.385, 0.84).l(0.385, 0.71 + 1.6 * room(k)),
                   k.pen(0.385, 0.84).c(0.385, 0.94, 0.45, 1.0, 0.55, 1.0).c(0.66, 1.0, 0.72, 0.93, 0.72, 0.83).c(0.72, 0.65, 0.58, 0.58, 0.40, 0.52).c(0.18, 0.45, 0.07, 0.38, 0.07, 0.25).c(0.07, 0.08, 0.22, 0.0, 0.44, 0.0).c(0.74, 0.0, R - 0.006, 0.05, R - 0.006, 0.28), k.stem(R)]


@letter(0xB05)
def a(k): return a_(k)


@letter(0xB06)
def aa(k): return a_(k) + [k.stem(1.34)], dict(xs=1.34, bx=R)


@letter(0xB07)
def i(k): return [dome_leg(k)] + twins(k)


def lid(k): return k.pen(0.64, 0.66 + 0.5 * room(k)).c(0.54, 0.72, 0.42, 0.74, 0.32, 0.74).c(0.16, 0.74, 0.07, 0.65, 0.07, 0.55).c(0.07, 0.46, 0.14, 0.40, 0.24, 0.36)


@letter(0xB08)
def ii(k): return [lid(k), dome_leg(k, 1.20, k.pen(0.32, 0.74).c(0.32, 0.91, 0.48, 1.0, 0.72, 1.0))] + twins(k, d=room(k))


@letter(0xB09)
def u(k): return [dome_leg(k)] + slanted(k)


def bumps(k, n):
    s = rise(k).c(0.88, 1.0, 1.12, 0.88, 1.12, 0.68).c(1.12, 0.62, 1.10, 0.57, 1.06, 0.52)
    if n == 1:
        return s.c(1.20, 0.55, 1.28, 0.48, 1.28, 0.38).c(1.28, 0.27, 1.16, 0.21, 1.00, 0.21).l(1.20, 0.0)
    return s.c(1.20, 0.54, 1.27, 0.50, 1.27, 0.42).c(1.27, 0.35, 1.18, 0.31, 1.06, 0.31).c(1.20, 0.31, 1.29, 0.25, 1.29, 0.17).c(1.29, 0.07, 1.16, 0.03, 1.02, 0.03).l(1.20, -0.17)


@letter(0xB0A)
def uu(k): return [bumps(k, 1)] + slanted(k, (0.80 - room(k), 0.53 - room(k)))


@letter(0xB0B)
def ri(k): return [bumps(k, 1), one(k, 0.49)]


@letter(0xB60)
def rii(k): return [bumps(k, 2), one(k, 0.49)]


def hook(k): return k.pen(0.16, 0.66).c(0.09, 0.84, 0.21, 1.0, 0.41, 1.0).c(0.59, 1.0, 0.70, 0.91, 0.70, 0.78).c(0.70, 0.61, 0.56, 0.55, 0.38, 0.50).c(0.17, 0.44, 0.07, 0.36, 0.07, 0.24).c(0.07, 0.08, 0.22, 0.0, 0.46, 0.0)


@letter(0xB0C)
def li(k): return [hook(k).c(0.74, 0.0, 0.88, 0.08, 0.88, 0.23).c(0.88, 0.34, 0.80, 0.40 - room(k), 0.68, 0.40 - room(k)).c(0.54, 0.40 - room(k), 0.47, 0.33, 0.47, 0.22).c(0.47, 0.13, 0.49, 0.06, 0.54, 0.02)], dict(xs=0.80, bx=0.6)


@letter(0xB61)
def lii(k): st, at = parts(LETTERS, "uni0B0C", k); return st + [k.off(0.58, 0.0, 0.64, -0.08).l(0.80, -0.26)], dict(xs=0.80, bx=0.6, by=-0.3)


def e_(k): return [k.pen(0.05, 0.75).l(R - 0.02, 0.02), k.pen(R, 0.0).l(R, 1.0).l(0.94, 1.0).c(0.74, 0.99, 0.53, 0.86, 0.50, 0.70 + room(k)).c(0.49, 0.60 + room(k), 0.54, 0.56 + room(k), 0.61, 0.58 + room(k))]
def mast(k, x, y0=0.0): return k.pen(x, y0).l(x, 1.16).c(x, 1.30, x - 0.07, 1.37, x - 0.20, 1.37).c(x - 0.36, 1.37, x - 0.50, 1.29, x - 0.62, 1.29).c(x - 0.72, 1.29, x - 0.77, 1.36, x - 0.78, 1.46)


@letter(0xB0F)
def e(k): return e_(k)


@letter(0xB10)
def ai(k): return e_(k) + [mast(k, 1.32), to(k, (R, 0.50), (1.32, 0.50))], dict(xs=1.32, free=0)


def o_(k, t=0):
    return [k.pen(0.34, 1.10).c(0.15, 0.98, 0.07, 0.76, 0.07, 0.52).c(0.07, 0.20, 0.27, 0.0, 0.56, 0.0).c(0.84, 0.0, 1.01, 0.10, 1.01, 0.26).c(1.01, 0.39, 0.93, 0.48, 0.80, 0.53),
            k.pen(0.50, 0.68 + t).c(0.46, 0.85 + t / 2, 0.55, 1.0, 0.73, 1.0).c(0.89, 1.0, 1.0, 0.91, 1.0, 0.78).c(1.0, 0.60, 0.80, 0.52, 0.56, 0.45)]


@letter(0xB13)
def o(k): return o_(k), dict(bx=0.85)


@letter(0xB14)
def au(k): return o_(k) + [mast(k, 1.36), to(k, (0.93, 0.44), (1.36, 0.44), z=False)], dict(xs=1.36, bx=0.85)


# ---------------------------------------------------------------- consonants
LEG = dict(bx=0.87)


@letter(0xB15)
def ka(k): return [dome(k, 1.15, left=(0.20, 0.29))] + ka_low(k), dict(bx=0.88)


def notch(k, x=0.66): return rise(k, top=0.46).l(x, 1.0)
def kha_(k): return [notch(k).c(0.57, 0.86, 0.60, 0.65, 0.80, 0.64).c(0.88, 0.64, 0.95, 0.66, 0.98, 0.71), k.stem(R)]


@letter(0xB16)
def kha(k): return kha_(k) + [one(k)]


@letter(0xB17)
def ga(k): return [dome_stem(k), k.stem(R), one(k)]


@letter(0xB18)
def gha(k): return [dome_stem(k, left=(0.21, 0.24)), k.stem(R), k.pen(0.44, 0.56).c(0.27, 0.48, 0.21, 0.38, 0.21, 0.24).c(0.21, 0.08, 0.29, 0.0, 0.41, 0.0).c(0.54, 0.0, 0.61, 0.08, 0.61, 0.21).l(0.61, 0.34), k.pen(0.61, 0.21).c(0.61, 0.08, 0.69, 0.0, 0.80, 0.0).c(0.91, 0.0, R - 0.006, 0.07, R - 0.006, 0.24)]


@letter(0xB19)
def nga(k): return [rise(k).c(0.66, 1.0, 0.76, 0.97, 0.85, 0.90), k.ring(1.0, 0.79, 0.16, 0.17)] + slanted(k, (0.76 - room(k), 0.49 - room(k))), dict(bx=0.62)


@letter(0xB1A)
def ca(k): return [dome(k), one(k)], dict(bx=0.85)


def eight(k, x, y, w, h):
    """An 8 lying on its side, w to each side and h up and down."""
    f = lambda a, b: (x + a * w, y + b * h); s = k.pen(x, y); t = 1
    for t in (1, -1):
        s = s.c(*f(0.30 * t, 0.62), *f(0.46 * t, 1), *f(0.64 * t, 1)).c(*f(0.86 * t, 1), *f(t, 0.6), *f(t, 0)).c(*f(t, -0.6), *f(0.86 * t, -1), *f(0.64 * t, -1)).c(*f(0.46 * t, -1), *f(0.30 * t, -0.62), *f(0, 0))
    return s


@letter(0xB1B)
def cha(k): return [dome(k, left=(0.31, 0.35)), k.ring(0.54, 0.34, 0.23, 0.215), eight(k, 0.54, 0.0, 0.42, 0.17)], dict(bx=0.75, by=-0.20)


def ja_low(k): return k.pen(0.43, 0.56).c(0.27, 0.47, 0.21, 0.37, 0.21, 0.24).c(0.21, 0.10, 0.29, 0.02, 0.41, 0.02).l(0.57, 0.03).c(0.50, 0.12, 0.50, 0.20, 0.50, 0.30).c(0.50, 0.43, 0.58, 0.50, 0.69, 0.50).c(0.80, 0.50, 0.87, 0.43, 0.87, 0.32).l(0.87, 0.0)


@letter(0xB1C)
def ja(k): return [dome(k, 1.14, left=(0.21, 0.24)), ja_low(k)], dict(bx=0.87)


@letter(0xB1D)
def jha(k): return [notch(k).c(0.57, 0.80 + room(k), 0.64, 0.62 + room(k), 0.84, 0.62 + room(k)).c(1.00, 0.62 + room(k), 1.08, 0.70 + room(k), 1.08, 0.82).c(1.08, 0.90, 1.05, 0.96, 1.00, 1.01), one(k, d=room(k)), k.off(0.69, 0.13, 0.80, 0.07).l(1.02, -0.05)], dict(xs=0.98, bx=0.70)


@letter(0xB1E)
def nya(k): return nya_row(k) + low_row(k), dict(bx=0.75)


def tta_(k): return [dome_stem(k), k.stem(R, 1.0, 0.53)]


@letter(0xB1F)
def tta(k): return tta_(k) + [one(k)], dict(bx=0.80)


@letter(0xB20)
def ttha(k): return [k.ring(0.51, 0.50, 0.445, 0.50)], dict(xs=0.95, bx=0.60)


@letter(0xB21)
def dda(k): return [dome(k)] + slanted(k), dict(bx=0.72)


@letter(0xB22)
def ddha(k): return [dome(k), bowl(k).c(0.64, 0.0, 0.83, 0.14, 0.83, 0.31).c(0.83, 0.42, 0.75, 0.47 - room(k), 0.67, 0.47 - room(k)).c(0.57, 0.47 - room(k), 0.51, 0.41 - room(k), 0.51, 0.33).c(0.50, 0.17, 0.68, 0.02, 0.94, -0.06)], dict(bx=0.78, by=-0.08)


def shoulder(k, x=0.31, y=0.74): return k.pen(x, y).c(x - 0.01, 0.90, x + 0.09, 1.0, x + 0.26, 1.0).c(0.78, 1.0, R - 0.006, 0.93, R - 0.006, 0.66)


@letter(0xB23)
def nna(k): return [k.pen(0.64, 0.68).c(0.54, 0.73, 0.43, 0.75, 0.34, 0.75).c(0.16, 0.75, 0.07, 0.60, 0.07, 0.38).c(0.07, 0.14, 0.19, 0.0, 0.41, 0.0).c(0.62, 0.0, 0.73, 0.10, 0.73, 0.24).c(0.73, 0.38, 0.61, 0.46, 0.43, 0.46).c(0.28, 0.46, 0.15, 0.42, 0.08, 0.34), shoulder(k, 0.32, 0.75), k.stem(R)]


@letter(0xB24)
def ta(k): return [dome(k), bowl(k).c(0.69, 0.0, 0.83, 0.11, 0.83, 0.28).c(0.83, 0.38, 0.78, 0.43, 0.68, 0.40), k.spot(0.64, 0.375, 1.28)], dict(bx=0.72)


@letter(0xB25)
def tha(k): return [hook(k).c(0.74, 0.0, 0.964, 0.05, 0.964, 0.28), k.stem(0.97)], dict(xs=0.97)


@letter(0xB26)
def da(k): return [dome(k, left=(0.26, 0.30))] + cup(k), dict(bx=0.77)


@letter(0xB27)
def dha(k): return [k.pen(0.10, 1.0).l(0.66, 0.38), k.pen(0.42, 0.64).c(0.18, 0.58, 0.07, 0.44, 0.07, 0.28).c(0.07, 0.10, 0.23, 0.0, 0.46, 0.0).c(0.74, 0.0, 0.964, 0.05, 0.964, 0.28), k.stem(0.97)], dict(xs=0.97)


def na_low(k): return k.pen(0.74, 0.0).l(0.74, 0.49).c(0.54, 0.49, 0.38, 0.42, 0.29, 0.30).c(0.22, 0.20, 0.19, 0.10, 0.21, 0.0)


@letter(0xB28)
def na(k): return [dome(k, x=0.37, y=0.39), na_low(k)], dict(bx=0.74)


@letter(0xB2A)
def pa(k): return [dome_stem(k), k.stem(R), under_pa(k)]


@letter(0xB2B)
def pha(k): return [dome_stem(k), k.stem(R), under_pa(k), spot_ring(k, R + 0.175)]


@letter(0xB2C)
def ba(k): return [dome(k, left=(0.21, 0.29)), eye(k, 0.21, 0.74)], dict(bx=0.74)


@letter(0xB35)
def va(k): return [dome(k, left=(0.21, 0.29)), eye(k, 0.21, 0.76), k.spot(0.485, 0.30, 0.66)], dict(bx=0.76)


@letter(0xB2D)
def bha(k): return [dome_leg(k, 1.24 + 1.1 * room(k), left=(0.21, 0.24)), bowl(k, 0.21, 0.38, 0.55).c(0.76, 0.0, 0.90, 0.09, 0.90, 0.29).l(0.90, 0.44 - 1.5 * room(k))] + moved([k.pen(0.59, 0.53 - 1.2 * room(k)).c(0.47, 0.42, 0.50, 0.21, 0.66, 0.21).c(0.77, 0.21, 0.894, 0.22, 0.894, 0.36)], width=1 - 0.0035 * k.up), dict(bx=0.75)


def ma_leg(k): return k.pen(0.66, 0.53).c(0.48, 0.48, 0.34, 0.38, 0.27, 0.26).c(0.22, 0.17, 0.20, 0.08, 0.20, 0.0)


@letter(0xB2E)
def ma(k): return [dome_stem(k, x=0.37, y=0.39), k.stem(R), ma_leg(k)]


YA = 1.07


def ya_(k): return [dome_stem(k, YA, x=0.42, y=0.39, l=0.13, top=0.56), k.pen(0.64, 0.56).c(0.44, 0.47, 0.24, 0.31, 0.07, 0.07), k.pen(0.40, 0.36).c(0.35, 0.32, 0.33, 0.28, 0.33, 0.22).c(0.33, 0.07, 0.45, 0.0, 0.64, 0.0).c(0.86, 0.0, YA - 0.006, 0.05, YA - 0.006, 0.28), k.stem(YA)]


@letter(0xB2F)
def ya(k): return ya_(k), dict(xs=YA)


def tail(k, x, y=0.0):
    """The small bend at the foot of yya, and under ma for bha."""
    return k.pen(x, y + 0.10).c(x + 0.13, y + 0.10, x + 0.21, y + 0.05, x + 0.21, y - 0.05).c(x + 0.21, y - 0.16, x + 0.12, y - 0.22, x - 0.08, y - 0.22).l(x + 0.30, y - 0.36)


@letter(0xB5F)
def yya(k): return ya_(k)[:3] + [k.pen(YA, 1.0).l(YA, 0.36).c(YA + 0.02, 0.24, 1.29, 0.24, 1.29, 0.08).c(1.29, -0.04, 1.20, -0.09 - room(k), YA - 0.06, -0.09 - room(k)).l(1.38, -0.24 - room(k))], dict(xs=YA, bx=0.80, by=-0.08 - 1.5 * room(k))


@letter(0xB30)
def ra(k): return [dome_leg(k, 1.14), one(k)], dict(bx=0.78)


@letter(0xB32)
def la(k): return [dome_leg(k, 1.22, left=(0.21, 0.24))] + la_low(k), dict(bx=0.81)


@letter(0xB33)
def lla(k): return [dome(k, 1.13, left=(0.21, 0.24))] + la_low(k), dict(bx=0.81)


@letter(0xB36)
def sha(k): return [lid(k), shoulder(k), k.stem(R), one(k, d=room(k))]


@letter(0xB37)
def ssa(k): return [dome_stem(k), k.stem(R), under_pa(k), bar(k)]


@letter(0xB38)
def sa(k): return [dome_stem(k, x=0.30, y=0.35), k.pen(0.66, 0.60).l(0.13, 0.17).l(R, 0.0).l(R, 1.0)]


@letter(0xB39)
def ha(k): return [dome(k, y=0.48, x=0.26), k.pen(0.44, 0.65).c(0.32, 0.58, 0.27, 0.51, 0.27, 0.42).c(0.27, 0.31, 0.36, 0.24, 0.49, 0.24).c(0.60, 0.24, 0.69, 0.28, 0.73, 0.35), k.stem(0.77, 0.60, 0.14), k.pen(0.46, 0.24).l(0.16, 0.08).l(0.90, -0.12)], dict(bx=0.80, by=-0.12)


@letter(0xB71)
def wa(k): return moved(o_(k, 0.05 + room(k)), 0.98, 0.68, 0, 0.36 * k.H, 0.96) + [k.pen(0.17, 0.42).c(0.12, 0.20, 0.22, 0.04, 0.46, 0.04).c(0.66, 0.04, 0.844, 0.08, 0.844, 0.24), k.stem(0.85, 0.40)], dict(bx=0.85)


for _u, _b in ((0xB5C, "uni0B21"), (0xB5D, "uni0B22")):
    add(f"uni{_u:04X}", _u, lambda k, b=_b: hg.dotted(k, *parts(LETTERS, b, k), x=0.52))


# ---------------------------------------------------------------- digits and other characters that stand alone
@letter(0xB3D)
def avagraha(k): return [k.pen(0.58, 1.0).l(0.05, 0.75).l(0.54, 0.50).l(0.05, 0.25).l(0.58, 0.0)]


@letter(0xB66)
def d0(k): return [k.ring(0.43, 0.46, 0.365, 0.46)]


@letter(0xB67)
def d1(k): return [k.ring(0.38, 0.75, 0.315, 0.25), k.pen(0.065, 0.75).c(0.065, 0.32, 0.28, 0.09, 0.70, 0.0)]


@letter(0xB68)
def d2(k): return [k.ring(0.38, 0.73, 0.315, 0.27), k.pen(0.695, 0.73).c(0.695, 0.32, 0.50, 0.10, 0.10, 0.02)]


@letter(0xB69)
def d3(k): return [k.pen(0.47, 0.0).l(0.47, 0.80).c(0.47, 0.93, 0.39, 1.0, 0.28, 1.0).c(0.13, 1.0, 0.07, 0.87, 0.07, 0.69).c(0.07, 0.50, 0.16, 0.40, 0.29, 0.40).c(0.37, 0.40, 0.43, 0.43, 0.46, 0.49), k.pen(0.47, 0.80).c(0.47, 0.93, 0.55, 1.0, 0.66, 1.0).c(0.80, 1.0, 0.87, 0.92, 0.87, 0.77).l(0.87, 0.0)]


@letter(0xB6A)
def d4(k): return [k.pen(0.05, 1.04).c(0.18, 0.84, 0.36, 0.71, 0.55, 0.58).c(0.70, 0.47, 0.76, 0.38, 0.76, 0.25).c(0.76, 0.09, 0.65, 0.0, 0.485, 0.0).c(0.32, 0.0, 0.21, 0.09, 0.21, 0.25).c(0.21, 0.38, 0.27, 0.47, 0.42, 0.58).c(0.61, 0.71, 0.79, 0.84, 0.92, 1.04)]


@letter(0xB6B)
def d5(k):
    return [k.pen(0.05, 0.73).c(0.20, 0.62, 0.34, 0.55, 0.50, 0.49).c(0.70, 0.41, 0.80, 0.34, 0.80, 0.22).c(0.80, 0.08, 0.67, 0.0, 0.50, 0.0).c(0.32, 0.0, 0.19, 0.08, 0.19, 0.22).c(0.19, 0.36, 0.36, 0.44, 0.52, 0.52).c(0.70, 0.60, 0.80, 0.67, 0.80, 0.79)
            .c(0.80, 0.92, 0.68, 1.0, 0.52, 1.0).c(0.36, 1.0, 0.25, 0.92, 0.25, 0.79).c(0.25, 0.66, 0.42, 0.56, 0.56, 0.49).c(0.70, 0.42, 0.84, 0.35, 0.95, 0.24)]


@letter(0xB6C)
def d6(k): return [k.pen(0.05, 0.55).c(0.10, 0.44, 0.19, 0.38, 0.29, 0.38).c(0.42, 0.38, 0.50, 0.45, 0.50, 0.55).c(0.50, 0.68, 0.27, 0.71, 0.27, 0.84).c(0.27, 0.95, 0.38, 1.0, 0.50, 1.0).c(0.74, 1.0, 0.87, 0.84, 0.87, 0.60).c(0.87, 0.24, 0.55, 0.07, 0.07, 0.02)]


@letter(0xB6D)
def d7(k): return [k.pen(0.08, 0.52).c(0.12, 0.66, 0.20, 0.72, 0.30, 0.72).c(0.42, 0.72, 0.49, 0.65, 0.49, 0.55).c(0.49, 0.44, 0.40, 0.37, 0.29, 0.37).c(0.14, 0.37, 0.065, 0.48, 0.065, 0.64).c(0.065, 0.87, 0.22, 1.0, 0.46, 1.0).c(0.75, 1.0, 0.89, 0.84, 0.89, 0.58).c(0.89, 0.22, 0.56, 0.06, 0.07, 0.02)]


@letter(0xB6E)
def d8(k): return [k.pen(0.0, 0.0).l(0.0, 1.0).l(0.66, 1.0)]


@letter(0xB6F)
def d9(k): return [k.pen(0.72, 0.0).c(0.28, 0.02, 0.07, 0.24, 0.07, 0.50).c(0.07, 0.72, 0.17, 0.87, 0.35, 1.0).l(0.76, 0.52).l(0.76, 1.0)]


@letter(0xB70)
def isshar(k): return [k.pen(0.05, 0.74).l(0.42, 0.0).l(0.94, 1.06), k.spot(0.42, 0.80, 1.15)]


def scoop(k, a, b): return k.pen(a, 0.88).c(a - 0.02, 0.56, a + 0.06, 0.42, a + 0.22, 0.42).c(a + 0.33, 0.42, b - 0.06, 0.46, b - 0.02, 0.56)


@letter(0xB72)
def quarter(k): return [k.stem(0, 0.88)]


@letter(0xB73)
def half(k): return [scoop(k, 0.07, 0.56), k.stem(0.56, 0.88)]


@letter(0xB74)
def three_quarters(k): return [scoop(k, 0.07, 0.50), k.stem(0.50, 0.88, 0.50), scoop(k, 0.50, 0.95), k.stem(0.95, 0.88)]


@letter(0xB75)
def sixteenth(k): return [k.pen(0.05, 0.0).l(0.64, 0.88)]


@letter(0xB76)
def eighth(k): return [k.pen(0.24, 0.16).c(0.24, 0.25, 0.28, 0.30, 0.34, 0.30).c(0.42, 0.30, 0.46, 0.25, 0.46, 0.17).c(0.46, 0.06, 0.38, 0.0, 0.28, 0.0).c(0.13, 0.0, 0.07, 0.12, 0.07, 0.26).c(0.07, 0.45, 0.20, 0.54, 0.37, 0.54).c(0.58, 0.54, 0.68, 0.38, 0.68, 0.0).l(1.00, 0.88)]


@letter(0xB77)
def three_sixteenths(k): return [k.pen(0.06, 0.0).l(0.06, 0.18).c(0.06, 0.31, 0.13, 0.38, 0.22, 0.38).c(0.32, 0.38, 0.38, 0.31, 0.38, 0.18).l(0.38, 0.0), k.pen(0.38, 0.18).c(0.38, 0.31, 0.45, 0.38, 0.54, 0.38).c(0.65, 0.38, 0.70, 0.30, 0.70, 0.0).l(1.02, 0.88)]


@letter(0x964)
def danda(k): return [k.stem(0)], dict(pad=0.16)


@letter(0x965)
def dandas(k): return [k.stem(0), k.stem(0.27)], dict(pad=0.16)


@letter(0x25CC)
def circle(k):
    import math
    return [k.spot(0.34 * math.cos(t * math.pi / 6), 0.46 + 0.34 * math.sin(t * math.pi / 6), 0.52) for t in range(12)], dict(xs=0.3, bx=0, bare=1)


# ---------------------------------------------------------------- vowel signs that stand on the line
def e_sign(k): return k.pen(0.76, 0.97).c(0.34, 1.06, 0.07, 0.76, 0.07, 0.36).c(0.07, 0.12, 0.19, 0.0, 0.39, 0.0).c(0.59, 0.0, 0.70, 0.11, 0.70, 0.27).c(0.70, 0.43, 0.58, 0.53, 0.41, 0.53).c(0.26, 0.53, 0.13, 0.46, 0.08, 0.35)
def ai_mark(k, x=0): return k.pen(x - 0.86, 1.44).c(x - 0.85, 1.34, x - 0.79, 1.27, x - 0.69, 1.27).c(x - 0.54, 1.27, x - 0.41, 1.36, x - 0.24, 1.36).c(x - 0.06, 1.36, x + 0.03, 1.29, x + 0.03, 1.15)


@letter(0xB3E)
def s_aa(k): return [k.stem(0)], dict(xs=0)


@letter(0xB40)
def s_ii(k): return [k.pen(0.30, 0.0).l(0.30, 1.0).l(0.02, 0.78)], dict(xs=0.30)


@letter(0xB47)
def s_e(k): return [e_sign(k)], dict(xs=0.6)


@letter(0xB48)
def s_ai(k): return [e_sign(k), ai_mark(k, 1.10)], dict(xs=0.6, bare=1)


@letter(0xB4B)
def s_o(k): return [e_sign(k), k.stem(1.10)], dict(xs=1.10, bare=1)


@letter(0xB4C)
def s_au(k): return [e_sign(k), mast(k, 1.10)], dict(xs=1.10, bare=1)


@letter(0xB57)
def s_au2(k): m = mast(k, 0); return [k.stem(0), k.pen(0, 1.0).l(0, 1.16).c(0, 1.30, -0.07, 1.37, -0.20, 1.37).c(-0.36, 1.37, -0.50, 1.29, -0.62, 1.29).c(-0.72, 1.29, -0.77, 1.36, -0.78, 1.46)], dict(xs=0, free=1)


@letter(0xB02)
def anusvara(k): return [k.ring(0.21, 0.80, 0.18, 0.19)], dict(xs=0.2)


@letter(0xB03)
def visarga(k): return [k.ring(0.32, 0.76, 0.23, 0.24), k.ring(0.32, 0.26, 0.255, 0.26)], dict(xs=0.3)


@letter(None, "ya.post")
def ya_post(k): return [k.pen(0.06, 1.0).l(0.06, 0.74).c(0.06, 0.57, 0.15, 0.49, 0.30, 0.49).c(0.47, 0.49, 0.604, 0.55, 0.604, 0.72), k.stem(0.61)], dict(xs=0.61)


# ---------------------------------------------------------------- signs above, drawn over a right stem at x = 0
def full(k, st): return hi.full(k, st)


mark(0xB3F, "top")(lambda k: full(k, [k.pen(-0.96, 1.17).c(-0.80, 1.29, -0.62, 1.34, -0.45, 1.34).c(-0.28, 1.34, -0.10, 1.29, 0.06, 1.17)]))
mark(0xB56, "top")(lambda k: full(k, [ai_mark(k)]))
mark(0xB01, "top")(lambda k: [k.pen(-0.42, 1.43).c(-0.38, 1.15, 0.06, 1.15, 0.10, 1.43), k.spot(-0.16, 1.49, 0.90)])
mark(0xB53, "top")(lambda k: [k.spot(-0.45, 1.27, 1.2)])
mark(0xB54, "top")(lambda k: [k.spot(-0.62, 1.27, 1.15), k.spot(-0.28, 1.27, 1.15)])
mark(0xB55, "top")(lambda k: full(k, [k.pen(-0.86, 1.22).l(-0.04, 1.22)]))
mark(None, "top", "reph")(lambda k: full(k, [k.pen(0.18, 1.50).l(-0.18, 1.32).l(0.10, 1.13)]))


# ---------------------------------------------------------------- signs below, hung from the foot at x = 0
mark(0xB41, "bot")(lambda k: [k.pen(0, 0).l(0, -0.30).c(0, -0.45, -0.10, -0.53, -0.24, -0.53).c(-0.38, -0.53, -0.47, -0.47, -0.47, -0.37).c(-0.47, -0.27, -0.38, -0.21, -0.26, -0.21).c(-0.04, -0.21, 0.08, -0.48, 0.38, -0.50)])
mark(0xB42, "bot")(lambda k: [k.pen(0, 0).l(0, -0.15).c(-0.22, -0.15, -0.34, -0.22, -0.34, -0.35).c(-0.34, -0.47, -0.24, -0.53, -0.12, -0.53).c(0.01, -0.53, 0.07, -0.46, 0.07, -0.34).l(0.38, -0.50)])
mark(0xB43, "bot")(lambda k: [k.pen(0.06, -0.13).c(-0.20, -0.13, -0.34, -0.23, -0.34, -0.36).c(-0.34, -0.48, -0.23, -0.55, -0.08, -0.55).c(0.07, -0.55, 0.16, -0.48, 0.16, -0.39).c(0.16, -0.30, 0.06, -0.27, -0.08, -0.33)])
mark(0xB44, "bot")(lambda k: [k.pen(0.08, -0.13).c(-0.18, -0.12, -0.30, -0.17, -0.30, -0.24).c(-0.30, -0.31, -0.18, -0.34, -0.02, -0.34).c(-0.24, -0.35, -0.35, -0.43, -0.35, -0.53).c(-0.35, -0.65, -0.24, -0.71, -0.08, -0.71).c(0.07, -0.71, 0.16, -0.65, 0.16, -0.57).c(0.16, -0.49, 0.06, -0.47, -0.06, -0.52)])
mark(0xB3C, "bot")(lambda k: [k.spot(-0.25, -0.21 - 0.0016 * k.up, 1.08)])
mark(0xB4D, "bot")(lambda k: full(k, [k.pen(0.10, -(k.w + 0.5 * k.sw + 24) / k.h).l(0.32, -(k.w + 0.5 * k.sw + 24) / k.h - 0.28)]))


def small(k, st, x, fx=0.53, fy=0.46, base=-0.62):
    """A letter drawn small below the line: its point x at the foot of the letter above."""
    return moved(st, fx, fy, -x * fx * k.q, k.b + k.h * base - fy * k.b, 0.82)


LOW = {}


def low(c, fn): LOW[name(c)] = 1; mark(None, "bot", name(c) + ".low")(fn)


low("ତ", lambda k: [k.ring(0.13 - room(k), -0.08, 0.16, 0.17), k.pen(0.29 - room(k), -0.08).c(0.29 - room(k), -0.32, 0.08, -0.45, -0.18, -0.45).c(-0.32, -0.45, -0.46, -0.42, -0.58, -0.36)])
low("ଥ", lambda k: [eight(k, -0.20, -0.36, 0.40, 0.20)])
low("ଛ", lambda k: [eight(k, -0.20, -0.36, 0.40, 0.20)])
low("ଠ", lambda k: [k.ring(0.0, -0.30, 0.21, 0.22)])
low("ଢ", lambda k: [k.ring(0.06, -0.17, 0.14, 0.15), k.pen(-0.08, -0.17).c(-0.08, -0.38, 0.06, -0.50, 0.34, -0.52)])
low("ଣ", lambda k: small(k, o_(k), 0.62, 0.60, 0.42))
low("କ", lambda k: small(k, ka_low(k), 0.81, 0.66, 0.80))
low("ଜ", lambda k: small(k, [ja_low(k)], 0.87, 0.66, 0.78) + [k.stem(0, 0, -0.30)])
low("ନ", lambda k: [k.pen(0, 0).l(0, -0.54), k.pen(0, -0.15).c(-0.17, -0.16, -0.32, -0.32, -0.34, -0.54)])
low("ଲ", lambda k: small(k, [k.stem(0.21, 0.32), arch(k, 0.21, 0.51), arch(k, 0.51, 0.81).l(1.02, 0.0)], 0.70, 0.70, 0.76))
low("ଳ", lambda k: small(k, la_low(k), 0.75, 0.70, 0.76))
low("ମ", lambda k: [k.stem(0, 0, -0.55), k.pen(-0.50, -0.14).c(-0.34, -0.16, -0.13, -0.28, -0.13, -0.42).c(-0.13, -0.51, -0.19, -0.56, -0.27, -0.56).c(-0.35, -0.56, -0.41, -0.51, -0.41, -0.42).c(-0.41, -0.26, -0.22, -0.15, 0.0, -0.13)])
for _c in "ବଵୱ":
    low(_c, lambda k: [k.stem(0, 0, -0.55), k.pen(-0.36, -0.16).c(-0.40, -0.34, -0.32, -0.45, -0.18, -0.45).c(-0.11, -0.45, -0.05, -0.42, -0.01, -0.34)])
for _c, _x in {"ଖ": R, "ଗ": R, "ଘ": R, "ଙ": 0.70, "ଚ": 0.60, "ଝ": 0.62, "ଞ": 0.80, "ଟ": 0.55, "ଡ": 0.70, "ଦ": 0.77, "ଧ": 0.97, "ପ": R, "ଫ": R, "ଭ": 0.80, "ଯ": YA, "ଶ": R, "ଷ": R, "ସ": R, "ହ": 0.77}.items():
    low(_c, lambda k, c=_c, x=_x: small(k, parts(LETTERS, name(c), k)[0], x) + ([k.stem(0, 0, -0.30)] if x in (R, 0.97, YA) else []))
mark(None, "bot", "ma.under")(lambda k: small(k, parts(LETTERS, "uni0B2E", k)[0], R) + [k.stem(0, 0, -0.30)])
mark(None, "bot", "bha.under")(lambda k: [tail(k, 0, -0.10)])
mark(None, "bot", "ta.first")(lambda k: [k.pen(0, 0).l(-0.30, -0.20).l(0.30, -0.36)])
mark(None, "bot", "ra.low")(lambda k: [k.pen(0, 0).l(0, -0.30).l(-0.66, -0.30)])
mark(None, "bot", "ra.side")(lambda k: [k.pen(0.27, -0.03).l(0.27, -0.30).l(-0.52, -0.30)])      # clear of a round letter without a leg
mark(None, "bot", "tara.low")(lambda k: [k.pen(0, 0).l(0, -0.52).l(-0.62, -0.52), k.ring(-0.15, -0.21, 0.15, 0.14)])
mark(0xB62, "bot")(lambda k: small(k, parts(LETTERS, "uni0B0C", k)[0], 0.75, 0.52, 0.42))
mark(0xB63, "bot")(lambda k: small(k, parts(LETTERS, "uni0B61", k)[0], 0.75, 0.52, 0.42))

STEMMED = [n + ".low" for n in LOW]
EXIT = {"uni0B3F": (0, 0.36), "uni0B56": (0, 0.36), "reph": (0, 0.38), "ra.low": (0, -0.30), "ra.side": (0, -0.29), "tara.low": (0, -0.52), "ta.first": (0, -0.36), "ma.under": (0, -0.56), "bha.under": (0, -0.46), "uni0B41": (0, -0.52), "uni0B42": (0, -0.53), "uni0B43": (0, -0.55), **{n: (0, -0.60) for n in STEMMED}, "uni0B24.low": (0, -0.44)}
ATTACHED = {n for n, (_, c, _) in MARKS.items() if c == "bot"} - {"uni0B3C", "uni0B4D"} | {"reph"}


# ---------------------------------------------------------------- joined letters with a shape of their own
JOINED = {}                                                # name: the letters it is made of


def join(text, **at):
    n = "_".join(name(c) for c in text)

    def deco(fn): JOINED[n] = text; add(n, None, lambda k: (fn(k), at)); return fn
    return deco


def rings_ka(k): return [k.ring(0.32, 0.27, 0.125, 0.23), eye(k, 0.445, 0.71), arch(k, 0.71, 1.02)]
def half_a(k): return [k.pen(0.17, 0.28).c(0.12, 0.38, 0.22, 0.46, 0.38, 0.46).c(0.54, 0.46, 0.64, 0.42, 0.64, 0.34).c(0.64, 0.26, 0.52, 0.24, 0.36, 0.22).c(0.16, 0.20, 0.07, 0.17, 0.07, 0.11).c(0.07, 0.04, 0.20, 0.0, 0.42, 0.0).c(0.64, 0.0, 0.84, 0.02, 0.92, 0.10), k.stem(0.95, 0.60)]


@join("କଷ", xs=YA)
def k_ssa(k): return ya_(k) + [k.pen(0.40, 0.90).l(YA - 0.06, 0.13)]


@join("ଜଞ", bx=1.02)
def j_nya(k): return nya_row(k) + rings_ka(k)


@join("ଙକ", bx=1.02)
def ng_ka(k): return [rise(k, left=(0.195, 0.27)).c(0.72, 1.0, 0.86, 0.97, 0.97, 0.90), k.ring(1.12, 0.79, 0.165, 0.175)] + rings_ka(k)


@join("ଙଖ")
def ng_kha(k): return kha_(k) + twins(k) + [spot_ring(k, R + 0.175)]


@join("ଙଗ")
def ng_ga(k): return [dome_stem(k), k.stem(R), spot_ring(k, R + 0.175)] + twins(k)


@join("ଙଘ")
def ng_gha(k): return gha(k) + [spot_ring(k, R + 0.175)]


@join("ଞଚ", bx=0.95)
def ny_ca(k): return nya_row(k, 0.62) + half_a(k)


@join("ଞଛ", bx=0.95, by=-0.36)
def ny_cha(k): return nya_row(k, 0.62) + half_a(k) + [eight(k, 0.60, -0.20, 0.40, 0.16)]


@join("ଞଝ", bx=0.95)
def ny_jha(k): return nya_row(k, 0.62) + half_a(k) + [k.pen(1.30, 0.54).l(0.97, 0.27).l(1.30, 0.0)]


@join("ଞଜ", bx=1.0)
def ny_ja(k):
    return nya_row(k, 0.62) + [k.pen(0.20, 0.64).c(0.10, 0.54, 0.07, 0.42, 0.07, 0.30).c(0.07, 0.10, 0.24, 0.0, 0.46, 0.0).c(0.66, 0.0, 0.79, 0.06, 0.79, 0.15).c(0.79, 0.22, 0.72, 0.26, 0.60, 0.28),
                               k.pen(0.36, 0.36).c(0.40, 0.44, 0.50, 0.47, 0.58, 0.46).c(0.70, 0.45, 0.76, 0.41, 0.76, 0.36).c(0.76, 0.28, 0.60, 0.26, 0.46, 0.24), k.pen(0.73, 0.32).l(1.02, 0.46).l(1.02, 0.0)]


@join("ଚଚ", bx=0.85)
def c_ca(k): return [dome(k, 1.13)] + twins(k)


@join("ଚଛ", bx=0.75, by=-0.22)
def c_cha(k): return [dome(k, 1.14, left=(0.265, 0.36)), k.ring(0.40, 0.36, 0.135, 0.20), k.ring(0.67, 0.36, 0.135, 0.20), eight(k, 0.54, -0.04, 0.42, 0.17)]


@join("ଟଟ", bx=0.80)
def t_tta(k): return tta_(k) + twins(k)


@join("ବବ", bx=0.82)
def b_ba(k): return [dome(k, 1.14, left=(0.21, 0.29)), k.ring(0.345, 0.29, 0.135, 0.22), eye(k, 0.48, 0.82)]


@join("ବଦ", bx=0.86)
def b_da(k): return [dome(k, 1.14, left=(0.21, 0.29)), k.ring(0.35, 0.29, 0.14, 0.22), k.pen(0.49, 0.29).c(0.49, 0.15, 0.56, 0.08, 0.66, 0.08).c(0.77, 0.08, 0.854, 0.13, 0.854, 0.27), k.stem(0.86, 0.50)]


def two_cups(k): return [k.pen(0.42, 0.56).c(0.27, 0.48, 0.21, 0.40, 0.21, 0.29).c(0.21, 0.15, 0.28, 0.07, 0.38, 0.07).c(0.48, 0.07, 0.54, 0.14, 0.54, 0.26).l(0.54, 0.46), k.pen(0.54, 0.26).c(0.54, 0.14, 0.61, 0.07, 0.71, 0.07).c(0.82, 0.07, 0.894, 0.13, 0.894, 0.26), k.stem(0.90, 0.50)]


@join("ଦଦ", bx=0.90)
def d_da(k): return [dome(k, 1.18, left=(0.21, 0.29))] + two_cups(k)


@join("ଦଧ", bx=0.90)
def d_dha(k): return [dome(k, 1.18, left=(0.21, 0.29))] + two_cups(k) + [k.pen(0.30, 0.86).l(0.90, 0.50)]


@join("ଦଭ", bx=0.75)
def d_bha(k): return [dome_leg(k, 1.26, left=(0.21, 0.24)), bowl(k, 0.21, 0.36, 0.57).c(0.80, 0.0, 0.94, 0.09, 0.94, 0.29).l(0.94, 0.50), k.pen(0.44, 0.54).c(0.38, 0.38, 0.40, 0.24, 0.53, 0.24).c(0.63, 0.24, 0.68, 0.30, 0.68, 0.40).l(0.68, 0.48), k.pen(0.68, 0.38).c(0.69, 0.28, 0.74, 0.24, 0.80, 0.24).c(0.86, 0.24, 0.91, 0.26, 0.93, 0.33)]


def n_da_(k): return [dome(k, 1.16, x=0.42, y=0.40, l=0.12), k.pen(0.58, 0.56).c(0.40, 0.48, 0.20, 0.32, 0.07, 0.08), k.pen(0.385, 0.39).c(0.34, 0.35, 0.32, 0.32, 0.32, 0.26).c(0.32, 0.14, 0.41, 0.07, 0.55, 0.07).c(0.72, 0.07, 0.844, 0.11, 0.844, 0.28), k.stem(0.85, 0.50)]


@join("ନଦ", bx=0.85)
def n_da(k): return n_da_(k)


@join("ନଧ", bx=0.85)
def n_dha(k): return n_da_(k) + [k.pen(0.32, 0.92).l(0.85, 0.50)]


def m_pa_(k): return [k.pen(0.37, 0.39).c(0.20, 0.43, 0.065, 0.52, 0.065, 0.67).c(0.065, 0.88, 0.26, 1.0, 0.48, 1.0).l(0.60, 1.0).c(0.50, 0.84, 0.56, 0.63, 0.77, 0.63).c(0.88, 0.63, 0.95, 0.68, 0.98, 0.76), k.stem(R), ma_leg(k), k.pen(0.42, 1.20).l(1.22, 0.76)]


@join("ମପ")
def m_pa(k): return m_pa_(k)


@join("ମଫ")
def m_pha(k): return m_pa_(k)[:3] + [k.pen(0.42, 1.20).l(R + 0.04, 0.87), spot_ring(k, R + 0.175)]


@join("ତତ", bx=0.75)
def t_ta(k): return [dome_leg(k, 1.22)] + moved(o_(k), 0.62, 0.58, 0.18 * k.q, 0, 0.94)


# ---------------------------------------------------------------- font rules
def features(met, k):
    v = "uni0B4D"; r = "uni0B30"; L = []; rule = lambda tag, rows: L.append(f"feature {tag} {{\n" + "".join(f" sub {a} by {b};\n" for a, b in rows) + f"}} {tag};")
    first = [("କଷ", "uni0B15_uni0B37"), ("ଜଞ", "uni0B1C_uni0B1E")]
    rule("nukt", [("uni0B21 uni0B3C", "uni0B5C"), ("uni0B22 uni0B3C", "uni0B5D")])
    rule("akhn", [(f"{name(t[0])} {v} {name(t[1])}", n) for t, n in first]); rule("rphf", [(f"{r} {v}", "reph")])
    rule("blwf", [(f"{v} {r}", "ra.low")] + [(f"{v} {n}", n + ".low") for n in LOW]); rule("pstf", [(f"{v} uni0B5F", "ya.post")])
    tails = "କନପମସ"                                        # ta before these is a small tail at their foot
    L += [f"lookup TA_{name(c)} {{ sub uni0B24 by {name(c)}; }} TA_{name(c)};" for c in tails] + ["lookup TA_TAIL { sub [" + " ".join(name(c) + ".low" for c in tails) + "] by ta.first; } TA_TAIL;", "feature blws {"]
    L += [" lookup OWN {"] + [f"  sub {name(t[0])} {name(t[1])}.low by {n};" for n, t in JOINED.items() if t not in ("କଷ", "ଜଞ")] + [f"  sub uni0B24.low ra.low by tara.low;", " } OWN;"]
    L += [f" sub uni0B24' lookup TA_{n} {n}.low' lookup TA_TAIL;" for n in map(name, tails)]
    L += [" sub [" + " ".join(map(name, "ଚଛଟଠଡଢତଡ଼ଢ଼")) + "] ra.low' by ra.side;", " sub uni0B2E uni0B2E.low' by ma.under;", " sub uni0B2E uni0B2D.low' by bha.under;", " sub uni0B23 uni0B21.low' by uni0B24.low;"]
    L.append("} blws;")
    return "\n".join(L) + "\n"


def mark_code(at, box, p):
    import sys
    return hg.mark_code(sys.modules[__name__], at, box, p)
