"""Arbux Bengali: original drawings for the script of Bengali, Assamese and Manipuri.

A labelled preview until native readers approve it (docs/overseas-scripts.md). What every character must look like: docs/scripts/bengali.txt.
Letters are drawn without their headline, in letter units (tools/hanging.py). Joined letters are put together from the single ones: the first small at the
top, the second small under it on the same stem, or side by side.
"""
import math
import hanging as hg
from hanging import moved, parts
from loops import wide
from skeleton import Dot


class K(hg.K):
    """As for Devanagari, but one unit across is as long as one unit up."""

    def __init__(self, P):
        super().__init__(P); self.q = self.h * 0.98 + 0.9 * self.up


LETTERS, MARKS, letter, mark, add = hg.alphabet(K)
COMPOSED = {}
METRICS = (1010, -410)
SPACE = 0.80
SIDES = 0.92                                               # side space, as a factor of Arbux Sans


def height(P): return K(P).T
def name(c): return f"uni{ord(c):04X}"


# ---------------------------------------------------------------- parts
def line(k, *pts, a=True, z=True):
    """Straight strokes from point to point. The ends lie on other strokes, so they are drawn in by half a stroke (a: the first, z: the last)."""
    def near(p, q): d = math.hypot((q[0] - p[0]) * k.q, k.y(q[1]) - k.y(p[1])); f = k.w * 0.9 / d; return p[0] + (q[0] - p[0]) * f, p[1] + (q[1] - p[1]) * f
    p = list(pts)
    if a:
        p[0] = near(p[0], p[1])
    if z:
        p[-1] = near(p[-1], p[-2])
    s = k.pen(*p[0])
    for q in p[1:]:
        s.l(*q)
    return s


def wave(k, x, w=0.86):
    """The wave over the headline of i, u, tta: it lands on the headline at x."""
    return k.pen(x - w, 1.44).c(x - w, 1.35, x - w * 0.90, 1.2515, x - w * 0.62, 1.285).l(x - w * 0.40, 1.313).c(x - w * 0.14, 1.346, x, 1.24, x, 1)


def bowl(k, low=0.05, x0=0.17, x1=1.12, end=0.46):
    """The big open bowl of a and ta: tail at the left, round the foot, up the right side and over to an inner curl."""
    m = (x0 + x1) / 2 + 0.04
    return k.pen(x0 - 0.05, 0.84).c(x0, 0.36, x0 + 0.22, low, m, low).c(x1 - 0.12, low, x1, 0.27, x1, 0.47).c(x1, 0.66, x1 - 0.12, 0.80, x1 - 0.27, 0.80).c(x1 - 0.42, 0.80, x1 - 0.50, 0.68, x1 - 0.50, end)


def wedge(k, x, top=0.84, left=0.12, mid=0.45, foot=0.06):
    """The triangle of ba, against the stem x."""
    return line(k, (x, top), (left, mid), (x, foot))


def loop_ha(k, x=0.0):
    """The curl of ha, down to where its leg begins."""
    return k.pen(x + 0.16, 0.44).c(x + 0.16, 0.66, x + 0.28, 0.79, x + 0.47, 0.79).c(x + 0.70, 0.79, x + 0.84, 0.67, x + 0.84, 0.51).c(x + 0.84, 0.33, x + 0.68, 0.24, x + 0.44, 0.24).l(x + 0.14, 0.24)


def tail_neck(k, x=0.0): return k.pen(x + 0.24, 1).c(x + 0.38, 0.97, x + 0.46, 0.90, x + 0.47, 0.79)


def neck(k, x, left=0.45, high=0.72):
    """The neck of dda, hooked to the right, and the big bowl from its tip."""
    return k.pen(x, 1).l(x, 0.68).c(x, 0.42, x + 0.20, 0.39, x + 0.36, 0.52).l(x + 0.51, 0.67).c(x + 0.60, 0.26, x + 0.38, 0.03, x + 0.10, 0.03).c(x - 0.24, 0.03, x - left + 0.02, 0.28, x - left - 0.04, high)


def tta_(k): return k.pen(0.27, 1).l(0.27, 0.30).c(0.27, 0.11, 0.37, 0.03, 0.53, 0.03).c(0.78, 0.03, 0.92, 0.22, 0.92, 0.45).c(0.92, 0.62, 0.83, 0.71, 0.70, 0.71).c(0.59, 0.71, 0.55, 0.68, 0.52, 0.60)


def hook(k, x, w=0.52, y=0.78):
    """The hook of ka and pha, from the top of the stem over to the right and down."""
    return k.pen(x, y).c(x + 0.26, y + 0.05, x + w, y - 0.06, x + w, y - 0.30).c(x + w, y - 0.48, x + w - 0.10, y - 0.57, x + w - 0.27, y - 0.55)


def arch_e(k, x=0.92, top=1.0, foot=0.0):
    """The arch of e, with its curl, on the stem x."""
    return k.pen(x, foot).l(x, top - 0.38).c(x, top - 0.13, x - 0.12, top, x - 0.34, top).c(x - 0.56, top, x - 0.70, top - 0.14, x - 0.70, top - 0.32).c(x - 0.70, top - 0.48, x - 0.60, top - 0.57, x - 0.41, top - 0.56)


def base_e(k, x=0.92, x0=-0.08, y=0.56, foot=0.08): return k.pen(x0 - 0.02, y).c(x0, foot + 0.16, x0 + 0.10, foot + 0.08, x0 + 0.28, foot + 0.10).c(x0 + 0.52, foot + 0.13, x - 0.18, foot + 0.12, x - 0.03, foot + 0.01)


def three(k, x, right=0.50, lower=True):
    """The small figure three that nya and some joined letters carry on the right of their stem."""
    r = x + right; a = k.pen(x, 0.72).c(x + 0.06, 0.94, r - 0.19, 1.0, r - 0.14, 0.80).c(r - 0.12, 0.67, r - 0.20, 0.57, x + 0.25, 0.57)
    return [a, k.pen(x + 0.25, 0.57).c(r - 0.08, 0.57, r, 0.47, r, 0.33).c(r, 0.08, x + 0.10, 0.08, x, 0.26)]


# ---------------------------------------------------------------- vowels
@letter(0x985)
def a(k): return [bowl(k, 0.10), line(k, (0.99, 0.30), (1.36, 0.08)), k.stem(1.36)], dict(stem=-1, xs=1.36)


@letter(0x986)
def aa(k): st, at = a(k); return st + [k.stem(1.78)], dict(xs=1.78)


def ha_(k, x=0.0): return [loop_ha(k, x), k.pen(x + 0.14, 0.24).l(x + 0.92, -0.10)]


@letter(0x987)
def i(k): return ha_(k) + [tail_neck(k), wave(k, 0.88, 0.80)], dict(xs=0.88, bx=0.80, by=-0.1, free=1)


def ii_(k): return [k.pen(0.15, 0.46).c(0.15, 0.67, 0.25, 0.79, 0.39, 0.79).c(0.55, 0.79, 0.64, 0.66, 0.64, 0.47).c(0.64, 0.25, 0.46, 0.14, 0.17, 0.15), k.off(0.56, 0.26, 1.02, 0.72).l(1.02, 0.72).l(1.02, -0.02)]


@letter(0x988)
def ii(k): return ii_(k) + [tail_neck(k, -0.08), wave(k, 0.98, 0.82)], dict(xs=0.98, bx=1.02, free=1)


@letter(0x989)
def u(k): return [neck(k, 0.62), wave(k, 1.04)], dict(xs=1.04, bx=0.75, free=1)


@letter(0x98A)
def uu(k):
    s = k.pen(0.74, 1).l(0.74, 0.68).c(0.74, 0.44, 0.92, 0.41, 1.07, 0.53).l(1.21, 0.67).c(1.30, 0.26, 1.12, 0.03, 0.82, 0.03).c(0.40, 0.03, 0.13, 0.28, 0.13, 0.72)
    return [s, k.pen(0.42, 0.72).c(0.42, 0.40, 0.56, 0.14, 0.80, 0.03), wave(k, 1.14)], dict(xs=1.14, bx=0.82, free=1)


def ri_(k):
    return [k.pen(0.04, 0.94).c(0.02, 0.70, 0.30, 0.64, 0.44, 0.76).c(0.53, 0.84, 0.57, 0.92, 0.58, 1.0).l(0.82, 0.80), line(k, (0.82, 0.76), (0.12, 0.40), (0.82, 0.06)), k.stem(0.82, 1.06, 0),
            line(k, (0.82, 0.42), (1.12, 0.13)), k.stem(1.12, 1.0, 0.08)]


@letter(0x98B)
def ri(k): return ri_(k), dict(xs=0.82, head=1.00)


def below_ri(k, x, y=0.0, s=1.0): return k.pen(x, y).l(x - 0.36 * s, y - 0.20 * s).l(x + 0.18 * s, y - 0.46 * s)


@letter(0x9E0)
def rr(k): return ri_(k) + [below_ri(k, 0.82)], dict(xs=0.82, head=1.00, by=-0.5)


def slope(k, x1=0.98, start=(0.12, 1.0)):
    """The slope of li and the digit nine, with the small arch at its foot."""
    x, y = start; return [k.pen(x, y).c(x, 0.72, x1, 0.86, x1, 0.40).c(x1, 0.14, x1 - 0.18, 0.02, 0.56, 0.02), k.pen(0.56, 0.02).c(0.60, 0.32, 0.48, 0.47, 0.32, 0.47).c(0.16, 0.47, 0.07, 0.34, 0.07, 0.20)]


@letter(0x98C)
def li(k): return slope(k, 0.98, (0.12, 1.12)), dict(nohead=1, xs=0.6, bx=0.6)


@letter(0x9E1)
def lli(k): return slope(k, 0.98, (0.12, 1.12)) + [k.pen(0.62, 0.02).c(0.84, -0.04, 0.88, -0.20, 0.80, -0.32).c(0.74, -0.42, 0.60, -0.46, 0.44, -0.45), k.pen(0.44, -0.45).c(0.50, -0.24, 0.36, -0.18, 0.28, -0.20).c(0.20, -0.22, 0.17, -0.28, 0.18, -0.34)], dict(nohead=1, xs=0.6, bx=0.6, by=-0.48)


@letter(0x98F)
def e(k): return [arch_e(k), base_e(k)], dict(nohead=1, xs=0.92, stem=0)


def rise(k, x, y=0.44): return k.pen(x, y).c(x + 0.30, y - 0.02, x + 0.43, y + 0.14, x + 0.43, y + 0.38).c(x + 0.43, 1.12, x + 0.18, 1.24, x - 0.16, 1.27).c(x - 0.40, 1.29, x - 0.54, 1.36, x - 0.55, 1.52)


@letter(0x990)
def ai(k): return [arch_e(k), base_e(k), rise(k, 0.92)], dict(nohead=1, xs=0.92)


def o_(k):
    return [k.pen(0.40, 0.68).c(0.30, 0.68, 0.25, 0.75, 0.27, 0.83).c(0.31, 0.94, 0.41, 1.0, 0.54, 1.0).c(0.70, 1.0, 0.84, 0.90, 0.84, 0.76).c(0.84, 0.61, 0.70, 0.51, 0.47, 0.51),
            k.pen(0.47, 0.51).c(0.78, 0.51, 0.92, 0.43, 0.92, 0.27).c(0.92, 0.10, 0.74, 0.0, 0.50, 0.0).c(0.24, 0.0, 0.04, 0.32, -0.12, 0.86)]


@letter(0x993)
def o(k): return o_(k), dict(nohead=1, xs=0.5)


@letter(0x994)
def au(k): return o_(k) + [rise(k, 0.76, 0.51)], dict(nohead=1, xs=0.5)


# ---------------------------------------------------------------- consonants
@letter(0x995)
def ka(k): return [wedge(k, 0.82), hook(k, 0.82), k.stem(0.82)], dict(xs=0.82, spine=-1)


@letter(0x996)
def kha(k):
    s = k.pen(0.04, 0.96).c(0.02, 0.70, 0.36, 0.70, 0.47, 0.98).c(0.58, 0.74, 0.44, 0.50, 0.08, 0.44)
    return [s, line(k, (0.86, 0.06), (0.08, 0.44), z=False), k.stem(0.86)], dict(stem=-1, xs=0.86, head=0.72)


@letter(0x997)
def ga(k):
    return [k.pen(0.85, 0.60).c(0.86, 0.86, 0.66, 1.0, 0.44, 1.0).c(0.22, 1.0, 0.10, 0.88, 0.06, 0.71).c(0.36, 0.73, 0.50, 0.63, 0.50, 0.48).c(0.50, 0.33, 0.38, 0.25, 0.14, 0.27), k.stem(0.85)], dict(stem=-1, xs=0.85, head=0.84)


@letter(0x998)
def gha(k):
    return [k.pen(0.36, 1).c(0.10, 0.93, 0.07, 0.66, 0.32, 0.63).l(0.62, 0.61), line(k, (0.62, 0.61), (0.17, 0.35), (0.89, 0.06), a=False), k.stem(0.89)], dict(stem=-1, xs=0.89)


@letter(0x999)
def nga(k):
    return [k.ring(0.75, 0.82, 0.20, 0.18), k.pen(0.04, 1).c(0.26, 0.90, 0.36, 0.64, 0.75, 0.64), k.pen(0.55, 0.82).l(0.55, 0.62).c(0.55, 0.40, 0.72, 0.37, 0.88, 0.48).l(1.04, 0.62).c(1.12, 0.24, 0.90, 0.02, 0.62, 0.02).c(0.32, 0.02, 0.10, 0.26, 0.10, 0.66)], dict(nohead=1, xs=0.7, bx=0.62, by=-0.05)


def ca_(k): return k.pen(0.28, 1).l(0.28, 0.32).c(0.28, 0.12, 0.40, 0.03, 0.57, 0.03).c(0.74, 0.03, 0.88, 0.24, 0.92, 0.48).c(0.92, 0.60, 0.80, 0.64, 0.64, 0.66).c(0.46, 0.69, 0.36, 0.72, 0.28, 0.80)


@letter(0x99A)
def ca(k): return [ca_(k)], dict(xs=0.28, bx=0.58)


@letter(0x99B)
def cha(k):
    s = k.pen(0.25, 1).l(0.25, 0.62).c(0.25, 0.49, 0.32, 0.43, 0.42, 0.43).c(0.55, 0.43, 0.64, 0.51, 0.64, 0.63).c(0.64, 0.74, 0.54, 0.79, 0.44, 0.82).c(0.35, 0.84, 0.28, 0.87, 0.25, 0.92)
    return [s, k.pen(0.62, 0.74).c(0.88, 0.76, 1.0, 0.64, 1.0, 0.49).c(1.0, 0.31, 0.80, 0.19, 0.52, 0.19).l(0.20, 0.19), k.pen(0.20, 0.19).l(1.02, -0.12)], dict(xs=0.25, bx=0.84, by=-0.06)


@letter(0x99C)
def ja(k):
    return [ja_(k), k.pen(0.62, 0.98).c(0.80, 0.84 + 0.0005 * k.up, 1.04, 0.76 + 0.0005 * k.up, 1.31, 0.74 + 0.0005 * k.up).l(1.37, -0.02)], dict(xs=0.70, bx=1.38, by=-0.05)


def ja_(k):
    d = 0.0012 * k.up
    return k.pen(0.68, 1).c(0.38, 0.88, 0.42, 0.46 - d, 0.72, 0.46 - d).c(0.83, 0.46 - d, 0.90, 0.50 - d, 0.98, 0.58 - d).c(1.07, 0.24, 0.87, 0.03, 0.59, 0.03).c(0.32, 0.03, 0.15, 0.30, 0.15, 0.72)


@letter(0x99D)
def jha(k): return [wedge(k, 0.78, 0.92, 0.10, 0.50), line(k, (0.78, 0.44), (1.08, 0.13)), k.stem(1.08, 1, 0.08), k.stem(0.78), wide(k.pen(-0.12, 1).l(0.78, 1), k, k.lh)], dict(stem=-1, xs=0.78, head=0.98, free=1)


@letter(0x99E)
def nya(k): return [arch_e(k, 0.88), base_e(k, 0.88)] + three(k, 0.88), dict(nohead=1, xs=0.88)


@letter(0x99F)
def tta(k): return [tta_(k), wave(k, 0.90, 0.84)], dict(xs=0.90, bx=0.56, free=1)


@letter(0x9A0)
def ttha(k): return ttha_(k) + [k.pen(0.60, 1).c(0.46, 1.14, 0.40, 1.42, 0.68, 1.44)], dict(xs=0.58, bx=0.52, free=1)


def ttha_(k): return [k.pen(0.58, 1).c(0.55, 0.70, 0.40, 0.48, 0.17, 0.42).c(0.17, 0.17, 0.32, 0.02, 0.55, 0.02).c(0.76, 0.03, 0.92, 0.18, 0.92, 0.42).c(0.92, 0.66, 0.72, 0.80, 0.58, 1)]


@letter(0x9A1)
def dda(k): return [neck(k, 0.62)], dict(xs=0.62, bx=0.72)


@letter(0x9A2)
def ddha(k): return [tta_(k)], dict(xs=0.27, bx=0.56)


@letter(0x9A3)
def nna(k): return [k.pen(0.77, 0.56).c(0.72, 0.82, 0.57, 1.0, 0.40, 1.0).c(0.19, 1.0, 0.07, 0.87, 0.07, 0.70).c(0.07, 0.52, 0.20, 0.43, 0.46, 0.44), k.stem(0.77)], dict(stem=-1, xs=0.77, head=0.76)


@letter(0x9A4)
def ta(k): return [bowl(k)], dict(xs=0.72)


@letter(0x9A5)
def tha(k): return [k.pen(0.08, 0.70).c(0.04, 0.88, 0.16, 1.0, 0.33, 1.0).c(0.51, 1.0, 0.61, 0.90, 0.61, 0.77).c(0.61, 0.57, 0.38, 0.50, 0.08, 0.47), line(k, (0.81, 0.06), (0.08, 0.47), z=False), k.stem(0.81)], dict(stem=-1, xs=0.81, head=0.76)


@letter(0x9A6)
def da(k): return [k.pen(0.24, 1).l(0.24, 0.27).l(0.84, 0.71).l(0.84, -0.02)], dict(xs=0.50, bx=0.84, by=-0.05)


@letter(0x9A7)
def dha(k): return [k.pen(0.49, 0.89 + 0.0005 * k.up).c(0.46, 0.97 + 0.0003 * k.up, 0.38, 1.0, 0.29, 1.0).c(0.17, 1.0, 0.11, 0.93, 0.11, 0.84).c(0.11, 0.74, 0.18, 0.66, 0.30, 0.59), line(k, (0.75, 0.82), (0.03, 0.42), (0.75, 0.04)), k.stem(0.75)], dict(stem=-1, xs=0.75, head=0.70)


@letter(0x9A8)
def na(k): return [k.pen(0.82, 0.12).c(0.77, 0.46, 0.66, 0.67, 0.43, 0.67).c(0.23, 0.67, 0.12, 0.52, 0.12, 0.29), k.stem(0.82)], dict(stem=-1, xs=0.82)


@letter(0x9AA)
def pa(k): return [k.pen(0.87, 0.62).c(0.82, 0.86, 0.64, 1.0, 0.42, 1.0).c(0.21, 1.0, 0.09, 0.86, 0.05, 0.68).l(0.38, 0.47), line(k, (0.87, 0.86), (0.20, 0.31), z=False), k.stem(0.87)], dict(stem=-1, xs=0.87, head=0.84)


def zigzag(k, x): return [line(k, (0.16, 1), (0.60, 0.69), (0.17, 0.39), (x, 0.06))]


@letter(0x9AB)
def pha(k): return zigzag(k, 0.92) + [hook(k, 0.92, 0.48, 0.79), k.stem(0.92, 0.79)], dict(xs=0.92)


@letter(0x9AC)
def ba(k): return [wedge(k, 0.80), k.stem(0.80)], dict(stem=-1, xs=0.80)


@letter(0x9AD)
def bha(k):
    s = k.pen(0.07, 0.84).c(0.16, 0.38, 0.40, 0.05, 0.68, 0.05).c(0.96, 0.05, 1.12, 0.29, 1.03, 0.70).c(0.96, 0.54, 0.86, 0.45, 0.72, 0.45).c(0.57, 0.45, 0.47, 0.53, 0.47, 0.65).c(0.47, 0.78, 0.57, 0.84, 0.70, 0.82)
    return [s], dict(xs=0.68)


@letter(0x9AE)
def ma(k): return [k.pen(0.20, 1).c(0.22, 0.80, 0.34, 0.68, 0.43, 0.52), k.pen(0.86, 0.10).c(0.80, 0.34, 0.71, 0.49, 0.53, 0.49).c(0.35, 0.49, 0.24, 0.42, 0.24, 0.28).c(0.24, 0.13, 0.36, 0.05, 0.55, 0.06), k.stem(0.86)], dict(stem=-1, xs=0.86)


@letter(0x9AF)
def ya(k): return zigzag(k, 0.88) + [k.stem(0.88)], dict(stem=-1, xs=0.88)


@letter(0x9B0)
def ra(k): st, at = ba(k); return st[:-1] + [k.spot(0.30, -0.02), st[-1]], at


@letter(0x9B2)
def la(k): return [k.pen(1.04, 0.48).c(1.01, 0.66, 0.96, 0.74, 0.90, 0.74).c(0.76, 0.74, 0.69, 0.64, 0.69, 0.46), k.pen(0.69, 0.46).c(0.69, 0.64, 0.61, 0.74, 0.46, 0.74).c(0.26, 0.74, 0.14, 0.59, 0.14, 0.42).c(0.14, 0.22, 0.28, 0.12, 0.54, 0.14), k.stem(1.04)], dict(stem=-1, xs=1.04)


@letter(0x9B6)
def sha(k): return [k.pen(0.02, 1).c(0.30, 1.0, 0.46, 0.92, 0.46, 0.72).c(0.46, 0.58, 0.34, 0.52, 0.10, 0.52), k.pen(0.98, 0.64).c(0.95, 0.88, 0.90, 1.0, 0.75, 1.0).c(0.57, 1.0, 0.46, 0.88, 0.46, 0.72).c(0.46, 0.58, 0.56, 0.52, 0.74, 0.52), k.stem(0.98)], dict(stem=-1, xs=0.98, head=0.96)


@letter(0x9B7)
def ssa(k): return [line(k, (0.16, 1), (0.90, 0.44)), line(k, (0.58, 0.70), (0.17, 0.40), (0.90, 0.06)), k.stem(0.90)], dict(stem=-1, xs=0.90)


@letter(0x9B8)
def sa(k): return [k.pen(0.10, 0.96).c(0.36, 0.93, 0.50, 0.80, 0.49, 0.62).c(0.47, 0.38, 0.32, 0.18, 0.08, 0.26), k.off(0.44, 0.45, 0.56, 0.58).c(0.54, 0.55, 0.61, 0.62, 0.71, 0.61).c(0.82, 0.60, 0.88, 0.46, 0.93, 0.24), k.stem(0.93)], dict(stem=-1, xs=0.93)


@letter(0x9B9)
def ha(k): return ha_(k) + [tail_neck(k)], dict(xs=0.47, bx=0.80, by=-0.1)


@letter(0x9F0)
def ra_as(k): st, at = ba(k); return st[:-1] + [line(k, (0.34, 0.56), (0.80, 0.30)), st[-1]], at


@letter(0x9F1)
def va_as(k): st, at = ba(k); return st[:-1] + [k.pen(0.18, 0.12).l(0.56, -0.12), st[-1]], at


@letter(0x9CE)
def khanda_ta(k): return [k.pen(0.55, 0.60).c(0.69, 0.70, 0.64, 1.0, 0.38, 1.0).c(0.18, 1.0, 0.07, 0.88, 0.07, 0.73).c(0.07, 0.50, 0.30, 0.47, 0.46, 0.38).c(0.63, 0.29, 0.74, 0.18, 0.74, 0.0)], dict(nohead=1, xs=0.38)


@letter(0x9BD)
def avagraha(k): return ha_(k) + [k.pen(0.0, 1).l(0.47, 1).l(0.47, 0.79)], dict(nohead=1, xs=0.47)


# ---------------------------------------------------------------- signs that stand alone
def digit(u):
    def deco(fn): letter(u)(lambda k: (fn(k), dict(nohead=1))); return fn
    return deco


@digit(0x9E6)
def d0(k): return [k.ring(0.38, 0.48, 0.36, 0.42)]


@digit(0x9E7)
def d1(k): return [k.pen(0.08, 1).c(0.08, 0.70, 0.76, 0.72, 0.76, 0.34).c(0.76, 0.13, 0.61, 0.02, 0.42, 0.02).c(0.22, 0.02, 0.09, 0.12, 0.09, 0.28).c(0.09, 0.40, 0.18, 0.45, 0.30, 0.42)]


@digit(0x9E8)
def d2(k): return [k.pen(0.10, 1).c(0.10, 0.74, 0.74, 0.80, 0.74, 0.52).c(0.74, 0.34, 0.52, 0.29, 0.06, 0.29), k.pen(0.06, 0.29).l(0.86, -0.06)]


@digit(0x9E9)
def d3(k): return [bowl(k, 0.02, 0.08, 1.0, 0.56)]


@digit(0x9EA)
def d4(k): return [k.ring(0.40, 0.76, 0.28, 0.24), k.ring(0.40, 0.26, 0.34, 0.26)]


@digit(0x9EB)
def d5(k): return [k.pen(0.92, 0.04).c(0.78, 0.01, 0.64, 0.01, 0.50, 0.01).c(0.22, 0.01, 0.05, 0.18, 0.05, 0.44).c(0.05, 0.68, 0.18, 0.88, 0.42, 1), k.pen(0.42, 1).c(0.44, 0.80, 0.62, 0.74, 0.88, 0.78), k.pen(0.88, 0.78).c(0.58, 0.58, 0.62, 0.24, 0.92, 0.04)]


@digit(0x9EC)
def d6(k): return [k.pen(0.22, 1).c(0.40, 1.0, 0.46, 0.92, 0.46, 0.80).l(0.46, 0.70).c(0.46, 0.46, 0.64, 0.43, 0.80, 0.54).l(0.98, 0.70).c(1.05, 0.28, 0.84, 0.02, 0.54, 0.02).c(0.26, 0.02, 0.06, 0.26, 0.06, 0.74)]


@digit(0x9ED)
def d7(k): return [k.pen(0.70, 0.40).c(0.28, 0.34, 0.07, 0.46, 0.07, 0.70).c(0.07, 0.88, 0.20, 1.0, 0.40, 1.0).c(0.59, 1.0, 0.70, 0.88, 0.70, 0.68).l(0.70, 0.20).c(0.70, 0.06, 0.76, 0.0, 0.92, 0.0)]


@digit(0x9EE)
def d8(k): return [k.pen(0, 0.99).c(0.18, 0.99, 0.26, 0.92, 0.26, 0.76).l(0.26, 0.32).c(0.26, 0.12, 0.38, 0.02, 0.56, 0.02).c(0.78, 0.02, 0.92, 0.17, 0.92, 0.36).c(0.92, 0.50, 0.86, 0.60, 0.76, 0.64), k.pen(0.26, 0.64).l(1.12, 0.64)]


@digit(0x9EF)
def d9(k): return slope(k)


@digit(0x9F2)
def rupee_mark(k): return [k.pen(0.04, 0.80).c(0.30, 0.66, 0.50, 0.38, 0.62, 0.0)]


@digit(0x9F3)
def taka(k): return [k.pen(0.0, 1.10).c(0.20, 1.12, 0.29, 1.04, 0.29, 0.90).l(0.29, 0.34).c(0.29, 0.12, 0.40, 0.03, 0.56, 0.03).c(0.80, 0.03, 0.94, 0.20, 0.94, 0.38).c(0.94, 0.54, 0.84, 0.61, 0.71, 0.61).c(0.61, 0.61, 0.56, 0.57, 0.53, 0.49), k.pen(0.02, 0.80).l(0.84, 0.80)]


@digit(0x9F4)
def n1(k): return [k.pen(0.04, 0.12).c(0.30, 0.26, 0.60, 0.50, 0.72, 0.90)]


@digit(0x9F5)
def n2(k): return [k.pen(0.06, 0.46).c(0.10, 0.64, 0.22, 0.66, 0.30, 0.64).c(0.48, 0.60, 0.52, 0.34, 0.32, 0.16), k.pen(0.32, 0.16).c(0.62, 0.24, 0.88, 0.52, 0.98, 0.92)]


@digit(0x9F6)
def n3(k): return [k.pen(0.04, 0.54).c(0.06, 0.66, 0.18, 0.74, 0.31, 0.74).c(0.45, 0.70, 0.53, 0.62, 0.53, 0.52).c(0.53, 0.32, 0.10, 0.38, 0.06, 0.18).c(0.06, 0.06, 0.18, 0.0, 0.32, 0.0).c(0.70, 0.0, 0.96, 0.38, 1.04, 0.96)]


@digit(0x9F7)
def n4(k): return [k.stem(0.10)]


@digit(0x9F8)
def n15(k): return [k.pen(0.0, 0.99).c(0.14, 0.99, 0.20, 0.92, 0.20, 0.78).l(0.20, 0.30).l(0.84, 0.72).l(0.84, 0.22).c(0.84, 0.08, 0.92, 0.0, 1.06, 0.0)]


@digit(0x9F9)
def n16(k): return [k.ring(0.32, 0.54, 0.26, 0.26)]


@digit(0x9FA)
def isshar(k): return [k.pen(0.04, 0.98).c(0.04, 0.42, 0.70, 0.42, 0.80, 1.18), k.spot(0.40, 0.98)]


@digit(0x9FB)
def ganda(k): return [k.pen(0.24, 0.70).c(0.04, 0.60, 0.02, 0.46, 0.10, 0.34).c(0.20, 0.14, 0.34, 0.0, 0.50, -0.20)]


@digit(0x9FC)
def vedic(k): return [k.pen(0.04, 0.80).c(0.10, 0.44, 0.66, 0.44, 0.72, 0.80), k.spot(0.38, 0.80), k.pen(0.28, 0.24).l(0.72, -0.08)]


@digit(0x9FD)
def short(k): return [k.ring(0.20, 0.62, 0.20, 0.20)]


@digit(0x980)
def anji(k): return [k.pen(0.44, 0.50).c(0.24, 0.48, 0.07, 0.56, 0.07, 0.74).c(0.07, 0.92, 0.20, 1.06, 0.40, 1.06).c(0.58, 1.06, 0.66, 0.95, 0.66, 0.80).l(0.66, 0.12).c(0.66, -0.02, 0.72, -0.08, 0.86, -0.08)]


@letter(0x11DF1)
def ba_other(k): st, at = ba(k); return st[:-1] + [k.pen(0.44, 0.58).l(0.44, 0.30), st[-1]], at


@letter(0x964)
def danda(k): return [k.stem(0)], dict(nohead=1, pad=0.16)


@letter(0x965)
def dandas(k): return [k.stem(0), k.stem(0.27)], dict(nohead=1, pad=0.16)


# ---------------------------------------------------------------- vowel signs that stand on the line
@letter(0x9BE)
def s_aa(k): return [k.stem(0)], dict(xs=0)


@letter(0x9BF)
def s_i(k): return [k.stem(0), k.pen(0, 1).c(0, 1.30, 0.14, 1.45, 0.42, 1.45).c(0.68, 1.45, 0.86, 1.38, 1.02, 1.24)], dict(xs=0, free=1)


@letter(0x9C0)
def s_ii(k): return [k.stem(0), k.pen(0, 1).c(0, 1.32, -0.20, 1.48, -0.52, 1.48).c(-0.80, 1.48, -0.96, 1.42, -0.96, 1.32).c(-0.96, 1.23, -0.84, 1.20, -0.62, 1.21)], dict(xs=0, free=1)


def curve_e(k, x=0.0): return k.pen(x + 0.52, 1).c(x + 0.22, 0.95, x + 0.07, 0.74, x + 0.07, 0.46).c(x + 0.07, 0.18, x + 0.18, 0.02, x + 0.36, 0.02).c(x + 0.46, 0.02, x + 0.51, 0.08, x + 0.52, 0.17)


@letter(0x9C7)
def s_e(k): return [curve_e(k)], dict(xs=0.5, head=0.50)


@letter(0x9C8)
def s_ai(k): return [curve_e(k), wave(k, 0.58, 0.62)], dict(xs=0.5, head=0.50, free=1)


@letter(0x9CB)
def s_o(k): return [curve_e(k), k.stem(1.6)], dict(xs=1.6, head=0.50)


@letter(0x9CC)
def s_au(k): return [curve_e(k), k.stem(1.6), wave(k, 1.6)], dict(xs=1.6, head=0.50, free=1)


@letter(0x9D7)
def s_au_mark(k): return [k.stem(0), wave(k, 0)], dict(xs=0, free=1)


@letter(0x982)
def anusvara(k): return [k.ring(0.32, 0.80, 0.22, 0.18), k.pen(0.08, 0.42).l(0.64, 0.0)], dict(nohead=1)


@letter(0x983)
def visarga(k): return [k.ring(0.24, 0.81, 0.21, 0.165), k.ring(0.24, 0.19, 0.21, 0.165)], dict(nohead=1)


# ---------------------------------------------------------------- signs over and under a letter. x = 0 is the stem
def full(k, st): return [s if isinstance(s, Dot) else wide(s, k, k.W - 0.10 * k.up) for s in st]


@mark(0x981, "top")
def m_moon(k): return [k.pen(-0.27, 1.42).c(-0.20, 1.14, 0.20, 1.14, 0.27, 1.42), k.spot(0, 1.46, 0.94)]


@mark(None, "top", "reph")
def m_reph(k): return full(k, [k.pen(-0.12, 1.16).l(0.24, 1.48)])


@mark(0x9FE, "high")
def m_sandhi(k): return [k.pen(-0.10, 1.40).l(0.08, 1.40).c(0.24, 1.40, 0.24, 1.24, 0.02, 1.22), k.pen(0.02, 1.22).l(0.24, 1.10)]


@mark(0x11DF0, "high")
def m_dot(k): return [k.spot(0, 1.2)]


@mark(0x9BC, "bot")
def m_nukta(k): return [k.spot(-0.42, -0.20, 1.04)]


@mark(0x9C1, "bot")
def m_u(k): return full(k, [k.pen(0.0, -0.02).c(0.02, -0.30, -0.06, -0.46, -0.23, -0.46).c(-0.36, -0.46, -0.42, -0.39, -0.42, -0.31).c(-0.42, -0.20, -0.32, -0.14, -0.18, -0.15).c(0.02, -0.17, 0.18, -0.30, 0.34, -0.46)])


@mark(0x9C2, "bot")
def m_uu(k): return full(k, [k.pen(0.0, -0.02).c(-0.01, -0.11, -0.06, -0.14, -0.14, -0.15).c(-0.27, -0.17, -0.32, -0.22, -0.32, -0.30).c(-0.32, -0.40, -0.24, -0.46, -0.12, -0.46).c(0.02, -0.46, 0.10, -0.38, 0.17, -0.28).l(0.46, -0.48)])


@mark(0x9C3, "bot")
def m_ri(k): return full(k, [below_ri(k, 0, -0.02)])


@mark(0x9C4, "bot")
def m_rri(k): return full(k, [k.pen(0, -0.02).l(-0.34, -0.16).l(0.12, -0.36).l(-0.20, -0.46).l(0.22, -0.68)])


def small_li(k, x=0.0, y=0.0):
    s = 0.46; p = lambda a, b: (x - 0.32 + a * s, y - 0.56 + b * s); f = lambda *v: [c for i in range(0, len(v), 2) for c in p(v[i], v[i + 1])]
    return [k.pen(*p(0.40, 1.1)).c(*f(0.30, 0.66, 1.0, 0.80, 1.0, 0.40)).c(*f(1.0, 0.12, 0.80, 0.0, 0.54, 0.0)), k.pen(*p(0.54, 0.0)).c(*f(0.60, 0.40, 0.46, 0.52, 0.30, 0.52)).c(*f(0.12, 0.52, 0.0, 0.38, 0.0, 0.20))]


@mark(0x9E2, "bot")
def m_li(k): return small_li(k)


@mark(0x9E3, "bot")
def m_lli(k): return small_li(k) + [k.off(0.04, -0.53, -0.10, -0.62).c(0.02, -0.66, -0.06, -0.72, -0.18, -0.70)]


@mark(0x9CD, "bot")
def m_virama(k): return full(k, [k.pen(-0.18, -0.16).l(0.24, -0.42)])


def ra_wave(k, x, y=0.0, w=0.78): return k.pen(x - w, y + 0.16).c(x - w, y - 0.06, x - w + 0.10, y - 0.12, x - w + 0.26, y - 0.09).c(x - w + 0.44, y - 0.05, x - 0.18, y - 0.03, x - 0.0006 * k.up, y - 0.17 + 0.0008 * k.up)


@mark(None, "bot", "rakar")
def m_rakar(k): return full(k, [ra_wave(k, 0.12, -0.20, 0.72)])


@mark(None, "bot", "baphala")
def m_ba(k): return full(k, [k.pen(0, -0.14).l(-0.44, -0.27).l(-0.0009 * k.up, -0.44 + 0.0008 * k.up), k.pen(0, 0.02).l(0, -0.44)])


EXIT = {"baphala": (0, -0.46), "uni0981": (0.34, 0), "reph": (0.34, 0), "uni09BC": (0, -0.34), "rakar": (0.05, -0.36), "uni09C1": (0.0, -0.46), "uni09C2": (0, -0.62), "uni09C3": (0, -0.50), "uni09C4": (0, -0.70), "uni09CD": (0, -0.42), "uni09E2": (0, -0.60), "uni09E3": (0, -0.74)}
ATTACHED = {"rakar", "baphala", "uni09C1", "uni09C2", "uni09C3", "uni09C4", "uni09E2", "uni09E3"}


# ---------------------------------------------------------------- letters with a dot
def made(new, base, *steps, code=None):
    """A letter made from another one: steps are functions (k, strokes, facts) -> (strokes, facts)."""
    def fn(k):
        r = parts(LETTERS, base, k)
        for f in steps:
            r = f(k, *r)
        return r
    add(new, code, fn)


for _u, _b, _x in ((0x9DC, "uni09A1", 0.72), (0x9DD, "uni09A2", 0.56), (0x9DF, "uni09AF", 0.42)):
    made(f"uni{_u:04X}", _b, lambda k, st, at, x=_x: hg.dotted(k, st, at, x), code=_u)


# ---------------------------------------------------------------- joined letters: pieces
JOINED = {}                                                # name: the letters it is made of
STEMS = "খগঘণথধনপবমযরলশষস"                              # letters on a right stem


def at_size(k, st, width):
    """Strokes in a joined letter are a little thinner than in a letter alone."""
    for s in st:
        if not isinstance(s, Dot):
            wide(s, k, k.W * width)
    return st


def shape(c, k): return parts(LETTERS, name(c), k)


def bare(c, k, spine=False):
    """The strokes of a letter without its stem and without what stands over the headline, and the x of the stem (None: it has none).
    spine: also without the stem in the middle of ka."""
    st, at = shape(c, k); st = st[:len(st) - at.get("free", 0)]
    if c in STEMS or spine and "spine" in at:
        i = at.get("stem", at.get("spine")) % len(st); return st[:i] + st[i + 1:], at["xs"]
    return st, None


def s_top(k): return [k.pen(0.42, 1).c(0.44, 0.78, 0.32, 0.64, 0.08, 0.68), k.pen(0.42, 1).c(0.40, 0.72, 0.56, 0.60, 0.72, 0.60).c(0.90, 0.60, 0.98, 0.76, 0.92, 1)]
def m_top(k): return [k.pen(0.12, 1).c(0.30, 0.95, 0.36, 0.82, 0.27, 0.72).c(0.18, 0.64, 0.14, 0.62, 0.15, 0.50), k.pen(0.27, 0.72).c(0.46, 0.52, 0.62, 0.52, 0.74, 0.58).c(0.90, 0.66, 0.94, 0.82, 0.92, 1)]
def n_top(k): return [k.pen(0.12, 0.54).c(0.12, 0.72, 0.22, 0.80, 0.35, 0.80).c(0.54, 0.80, 0.56, 0.60, 0.72, 0.60).c(0.86, 0.60, 0.92, 0.76, 0.92, 1)]
def ss_top(k): return [k.ring(0.54, 0.76, 0.30, 0.24), k.pen(0.32, 0.92).l(0.76, 0.60)]
def ny_top(k): return [k.pen(0.10, 0.62).c(0.0, 0.84, 0.10, 1.0, 0.28, 1.0).c(0.46, 1.0, 0.54, 0.88, 0.50, 0.70)] + [k.pen(0.50, 0.70).c(0.56, 0.94, 0.66, 1.0, 0.78, 1.0).c(0.92, 1.0, 0.98, 0.92, 0.96, 0.84).c(0.94, 0.74, 0.84, 0.70, 0.70, 0.70), k.pen(0.70, 0.70).c(0.92, 0.70, 1.02, 0.62, 1.0, 0.54).c(0.96, 0.44, 0.60, 0.44, 0.50, 0.58)]


TOPS = {"স": s_top, "ম": m_top, "ন": n_top, "ষ": ss_top}
CUT = 0.48                                                 # the upper letter's foot


def upper(c, k, x):
    """The first letter of a stack, small, over the headline half. Its right side ends at x."""
    if c in TOPS:
        return moved(TOPS[c](k), 1, 1, (x - 0.92) * k.q, 0)
    st, xs = bare(c, k, True); a, z = hg.span(st); z = xs * k.q if xs else z; f = min(1, 0.90 * k.q / (z - a)); sy = 1 - CUT
    return moved(st, f, sy, x * k.q - z * f, k.H * (1 - sy))


def lower(c, k, x, foot=-0.15, top=0.52):
    """The second letter of a stack, small, under the first. Returns its strokes; a stem it had is left to the caller."""
    st, xs = LOWS[c](k) if c in LOWS else bare(c, k, True); a, z = hg.span(st); z = xs * k.q if xs else z; f = min(0.86, 0.90 * k.q / (z - a)); y1 = 1.0 if c not in TALL else TALL[c]
    sy = (top - foot) / y1; st = moved(st, f, sy, x * k.q - z * f, k.b + k.h * foot - sy * k.b); return st, xs


def tha_low(k): return ha_(k), None
def dha_low(k): return [line(k, (0.62, 0.70), (0.06, 0.42), (0.62, 0.06)), k.stem(0.62, 0.70, 0), k.pen(0.60, 0.735).l(1.04, 0.92).l(1.04, 0.0)], None


LOWS = {"থ": tha_low, "ধ": dha_low}
TALL = {"ত": 0.80, "ন": 0.70, "ব": 0.86, "ম": 0.62, "ল": 0.78, "ক": 0.86, "থ": 0.80, "ভ": 0.82}


def join(text, fn):
    """A joined group, drawn like a letter; text: its consonants."""
    n = "_".join(name(c) for c in text); JOINED[n] = text; add(n, None, fn)


FOOT = -0.15


def stack(a, b):
    """One letter over another, on one stem."""
    def fn(k):
        x = 0.92; up = upper(a, k, x); lo, xs = lower(b, k, x + (0.06 if b in "তভডটঠথ" and not (b == "ত" and a in STEMS and a not in TOPS) else 0), FOOT, 0.45 if a == "ম" and b in "তভ" else 0.52); st = at_size(k, up + lo, 0.94)
        if a in STEMS + "ক" and a not in TOPS or xs:       # one stem for both
            y1 = 1 if a in STEMS + "ক" else 0.50; y0 = FOOT if xs else 0.26 if b == "ত" else 0.42; st = st + [k.stem(x, y1, y0)]
        if b == "ধ" and a in TOPS:
            st = st + [k.stem(x, 0.80, 0.42)]
        over = [wave(k, 0.90, 0.84)] if b == "ট" else [k.pen(0.62, 1).c(0.48, 1.14, 0.42, 1.42, 0.70, 1.44)] if b == "ঠ" else []
        head = {"head": 0.94 if a == "শ" else 0.80} if a in "গণপধশ" else {}
        return st + over, dict(xs=x, bx=x if xs else 0.62, by=FOOT, free=len(over), **head)
    return fn


def with_ma(first, x, gap=0.54):
    """A small letter whose stem x runs into the arch of ma, with the stem of ma on the right."""
    def fn(k):
        z = x + gap; y = 0.20; d = 0.0008 * k.up
        arch = [k.pen(x - 0.30, -0.12).c(x - 0.34, y - 0.10, x - 0.16, y + 0.02, x, y).c(x + 0.24, y - 0.02, z - 0.20, y - 0.12, z - d, d - 0.12), k.stem(z, 1, -0.13)]
        return at_size(k, first(k) + arch, 0.94), dict(xs=z, bx=z, by=-0.13)
    return fn


def over_ma(c):
    def first(k): return upper(c, k, 0.86) + [k.stem(0.86, 1 if c in STEMS + "ক" and c not in TOPS else 0.62, 0.20)]
    return with_ma(first, 0.86, 0.72 if c == "ক" else 0.50)


STACKS = """ক্ক ক্ব ক্ল ক্ন গ্ধ গ্ন গ্ব গ্ল ঘ্ন ঙ্ক জ্ব ট্ব ণ্ণ ণ্ব ত্ন ত্ব দ্ব দ্ধ দ্ভ ধ্ব ধ্ন ন্ত ন্থ ন্ধ ন্ন ন্ব প্ত প্ন প্ল
ফ্ল ব্ধ ব্ব ব্ল ব্ভ ভ্ল ম্ন ম্ব ম্ভ ম্ল ম্ত ল্ক ল্ব ল্ল শ্ন শ্ব শ্ল শ্ত ষ্ক ষ্ট ষ্ঠ স্ক স্ত স্থ স্ন স্ব স্ট স্ল ড্ব থ্ব ছ্ব প্প ল্প ল্গ ক্ট """.split()
for _t in STACKS:
    join(_t[0] + _t[2], stack(_t[0], _t[2]))
for _c in "কগতদধনমলশষস":
    join(_c + "ম", over_ma(_c))


def beside(a, b, w=0.72, w2=0.92, gap=0.08):
    """Two letters next to each other in one block, the first narrow and without its stem."""
    def fn(k):
        up, xs = (TOPS[a](k), 0.92) if a in TOPS else bare(a, k); p, z = hg.span(up); f = w * k.q / (z - p); st, at = shape(b, k); free = at.get("free", 0); st = moved(st, w2, 1, 0, 0)
        dx = (w + gap) * k.q + (0.30 * k.up if gap else 0); dx -= hg.span(st[:len(st) - free])[0]; up = at_size(k, moved(up, f, 1, -p * f, 0), 0.94)
        o = {c: v * w2 + dx / k.q for c, v in at.items() if c in ("xs", "bx", "head")}; o.setdefault("bx", o.get("xs", 1)); o.pop("head", 0)
        return up + moved(st, 1, 1, dx, 0), dict({c: v for c, v in at.items() if c != "head"}, **o)
    return fn


# ---------------------------------------------------------------- joined letters with a shape of their own
def own(text):
    def deco(fn): join(text, fn); return fn
    return deco


@own("কষ")
def ksha(k):
    return [k.pen(0.22, 1).c(0.46, 0.95, 0.52, 0.68, 0.14, 0.63).c(0.50, 0.65, 0.59, 0.50, 0.50, 0.40), k.pen(1.08, 0.06).c(0.98, 0.26, 0.80, 0.37, 0.56, 0.37).c(0.32, 0.37, 0.18, 0.26, 0.18, 0.05),
            k.pen(0.70, 1).l(0.70, 0.84).c(0.70, 0.62, 0.88, 0.58, 1.08, 0.66), k.stem(1.08), k.pen(1.08, 0.64).c(1.40, 0.68, 1.56, 0.56, 1.56, 0.38).c(1.56, 0.22, 1.44, 0.13, 1.28, 0.15)], dict(xs=1.08)


@own("জঞ")
def jnya(k):
    return [ja_(k), k.pen(0.98, 0.48).c(1.03, 0.76, 1.18, 0.86, 1.32, 0.86).c(1.48, 0.86, 1.56, 0.78, 1.56, 0.67).c(1.56, 0.53, 1.44, 0.46, 1.26, 0.46),
            k.pen(1.26, 0.46).c(1.48, 0.46, 1.61, 0.37, 1.61, 0.23).c(1.61, 0.07, 1.48, 0.0, 1.32, 0.0).c(1.16, 0.0, 1.06, 0.10, 1.02, 0.28)], dict(xs=0.70, bx=1.30)


@own("ঙগ")
def nga_ga(k): st = ii_(k); return st + [tail_neck(k, -0.08), k.pen(0.74, 1).c(0.74, 0.82, 0.84, 0.78, 0.95, 0.78).c(1.06, 0.78, 1.16, 0.82, 1.16, 1)], dict(xs=0.95, bx=1.02)


@own("তর")
def tra(k): return [k.pen(0.92, 0.0).l(0.92, 0.48).c(0.92, 0.72, 0.82, 0.82, 0.64, 0.82).c(0.44, 0.82, 0.31, 0.71, 0.31, 0.56).c(0.31, 0.42, 0.42, 0.35, 0.60, 0.37), base_e(k, 0.92, 0.06, 0.52)], dict(xs=0.70, bx=0.92)


@own("কর")
def kra(k): st, at = tra(k); return st + [k.pen(0.92, 0.56).c(0.98, 0.70, 1.08, 0.76, 1.18, 0.76).c(1.32, 0.76, 1.42, 0.66, 1.42, 0.53).c(1.42, 0.38, 1.32, 0.30, 1.17, 0.31)], at


@own("ভর")
def bhra(k): return [k.pen(0.98, 0.0).l(0.98, 0.80).c(0.90, 0.60, 0.78, 0.46, 0.64, 0.46).c(0.50, 0.46, 0.42, 0.54, 0.42, 0.64).c(0.42, 0.76, 0.54, 0.82, 0.70, 0.79), base_e(k, 0.98, 0.10, 0.58)], dict(xs=0.70, bx=0.98)


@own("ঞচ")
def nya_ca(k): return [line(k, (0.74, 0.66), (0.06, 0.32), (0.74, 0.06)), k.pen(0.74, 0.0).l(0.74, 0.76).c(0.72, 0.92, 0.56, 1.0, 0.38, 1.0).c(0.18, 1.0, 0.06, 0.90, 0.06, 0.70)] + three(k, 0.74, 0.52), dict(nohead=1, xs=0.74)


def under_nya(b):
    def fn(k): lo, _ = lower(b, k, 1.06); return at_size(k, ny_top(k) + lo, 0.94), dict(nohead=1, xs=0.6, bx=0.9, by=-0.2)
    return fn


join("ঞছ", under_nya("ছ")); join("ঞজ", under_nya("জ")); join("ঞঝ", under_nya("ঝ"))


@own("ষণ")
def ss_nna(k): st, _ = ssa(k); return st + three(k, 0.90, 0.50), dict(xs=0.96)


for _t in ("জঝ", "দগ", "দঘ", "নস", "পস", "বদ", "বজ", "লট", "শচ", "শছ", "ষপ", "ষফ", "সপ", "সফ", "সখ", "মপ", "মফ", "কস", "ঙচ", "ঙখ", "ঙঘ", "ঙম", "হব", "ডড", "ণম"):
    join(_t, beside(*_t))


def low3(k, x, y=0.54, left=0.06, up=0.42, foot=0.0, r=1.04):
    """The big lower bowl of o and nna-dda, from the waist (x, y) round the right side and the foot to the left."""
    return k.pen(x, y).c(x + 0.28, y, r, y - 0.10, r, (y + foot) / 2 + 0.03).c(r, foot + 0.10, r - 0.20, foot, (left + r) / 2, foot).c(left + 0.18, foot, left, foot + 0.14, left, up)


def ear(k, x, y=0.54, r=1.0, top=1.0):
    """The upper right arch, from the notch x to the waist."""
    n = y + (top - y) * 0.44; return k.pen(x, n).c(x + 0.04, n + (top - n) * 0.7, x + 0.14, top, x + 0.26, top).c(r - 0.08, top, r, top - 0.08, r, top - 0.20).c(r, y + 0.10, r - 0.14, y, x + 0.10, y)


def oh(k, x=0.0):
    """The body of ta-ta: like o, under a headline."""
    return [k.pen(x + 0.37, 0.52).c(x + 0.35, 0.72, x + 0.44, 0.84, x + 0.62, 0.84).c(x + 0.80, 0.84, x + 0.90, 0.75, x + 0.90, 0.64).c(x + 0.90, 0.51, x + 0.78, 0.43, x + 0.60, 0.43),
            k.pen(x + 0.60, 0.43).c(x + 0.84, 0.43, x + 0.97, 0.35, x + 0.97, 0.22).c(x + 0.97, 0.06, x + 0.80, -0.03, x + 0.58, -0.03).c(x + 0.30, -0.03, x + 0.14, 0.18, x + 0.14, 0.62)]


@own("তত")
def ta_ta(k): return oh(k), dict(xs=0.62, bx=0.62)


@own("কত")
def ka_ta(k): return oh(k) + [k.pen(0.86, 0.50).c(0.92, 0.66, 1.02, 0.74, 1.14, 0.74).c(1.30, 0.74, 1.40, 0.65, 1.40, 0.52).c(1.40, 0.38, 1.30, 0.30, 1.16, 0.31)], dict(xs=0.62, bx=0.62)


@own("তথ")
def ta_tha(k):
    return [k.pen(0.13, 0.62).c(0.04, 0.72, 0.03, 0.80, 0.03, 0.84).c(0.05, 0.94, 0.13, 1.0, 0.23, 1.0).c(0.36, 1.0, 0.44, 0.91, 0.42, 0.77), ear(k, 0.42, 0.42, 0.80).l(0.10, 0.36), line(k, (1.08, 0.06), (0.10, 0.36), z=False), k.stem(1.08)], dict(xs=1.08, head=0.94)


@own("ণড")
def nna_dda(k): return [k.pen(0.36, 0.60).c(0.18, 0.61, 0.07, 0.70, 0.07, 0.80).c(0.07, 0.93, 0.17, 1.0, 0.28, 1.0).c(0.44, 1.0, 0.54, 0.90, 0.52, 0.742), ear(k, 0.52), low3(k, 0.62)], dict(nohead=1, xs=0.6, bx=0.6)


def na_left(k): return k.pen(0.12, 0.54).c(0.12, 0.72, 0.22, 0.80, 0.35, 0.80).c(0.52, 0.80, 0.52, 0.60, 0.74, 0.58)


@own("নদ")
def na_da(k): return [na_left(k), k.pen(0.74, 1).l(0.74, 0.20).l(1.34, 0.68).l(1.34, -0.02)], dict(xs=0.90, bx=1.34)


@own("দদ")
def da_da(k): return [k.pen(0.20, 1).l(0.20, 0.32).l(0.76, 0.70).l(0.76, 0.08).l(1.28, 0.56).l(1.28, -0.04)], dict(xs=0.70, bx=1.28)


def ca_small(k): return k.pen(0.25, 1).l(0.25, 0.42).c(0.25, 0.26, 0.36, 0.17, 0.51, 0.17).c(0.70, 0.17, 0.82, 0.31, 0.82, 0.49).c(0.82, 0.63, 0.70, 0.67, 0.57, 0.70).c(0.43, 0.73, 0.33, 0.77, 0.25, 0.83)


@own("চছ")
def ca_cha(k): return [ca_small(k)] + moved(shape("ছ", k)[0], 0.86, 1, 0.70 * k.q, 0), dict(xs=0.92, bx=1.42, by=-0.06)


@own("চচ")
def ca_ca(k): return [ca_small(k)] + moved([ca_(k)], 0.94, 1, 0.63 * k.q, 0), dict(xs=0.90, bx=1.16)


@own("জজ")
def ja_ja(k): return moved([ja_(k)], 0.76, 0.76, 0, k.H * 0.24) + moved(shape("জ", k)[0], 1, 1, 0.60 * k.q, 0), dict(xs=1.30, bx=1.97, by=-0.05)


@own("নট")
def na_tta(k): return [na_left(k)] + moved([tta_(k)], 1, 1, 0.47 * k.q, 0) + [wave(k, 1.36)], dict(xs=1.36, bx=1.0, free=1)


@own("ণট")
def nna_tta(k): return moved(bare("ণ", k)[0], 0.80, 1, 0, 0) + moved([tta_(k)], 1, 1, 0.39 * k.q, 0) + [wave(k, 1.30)], dict(xs=1.30, bx=0.95, head=0.62, free=1)


@own("নড")
def na_dda(k): return [na_left(k), neck(k, 0.74, 0.40, 0.38)], dict(xs=0.90, bx=0.82)


@own("লড")
def la_dda(k): return moved(bare("ল", k)[0], 0.72, 0.62, 0, k.H * 0.38) + [neck(k, 0.80, 0.48, 0.34)], dict(xs=0.90, bx=0.86)


for _t in ("নঠ", "ণঠ"):
    join(_t, beside(*_t, w=0.52, w2=0.92, gap=0.02))


@own("টট")
def tta_tta(k):
    return [k.pen(0.40, 1).l(0.40, 0.46).c(0.40, 0.28, 0.50, 0.20, 0.62, 0.20).c(0.79, 0.20, 0.88, 0.34, 0.88, 0.50).c(0.88, 0.66, 0.80, 0.73, 0.62, 0.72),
            k.pen(0.76, 0.24).c(1.04, 0.16, 1.02, -0.18, 0.62, -0.18).c(0.34, -0.18, 0.16, -0.06, 0.10, 0.18), wave(k, 0.92, 0.82)], dict(xs=0.92, bx=0.62, by=-0.18, free=1)


@own("হন")
def ha_na(k): return ha_(k) + [k.pen(0.83, 0.48).c(0.88, 0.64, 0.98, 0.71, 1.09, 0.71).c(1.23, 0.71, 1.32, 0.62, 1.32, 0.50).c(1.32, 0.37, 1.22, 0.29, 1.08, 0.31), tail_neck(k)], dict(xs=0.47, bx=0.80, by=-0.1)


def under_ha(b):
    def fn(k): lo, _ = lower(b, k, 0.88, -0.38, 0.22); return at_size(k, moved(ha_(k), 0.96, 0.68, 0, k.H * 0.32) + lo + [k.stem(0.88, 0.25, -0.38)], 0.94) + [k.pen(0.24, 1).c(0.36, 0.98, 0.43, 0.93, 0.45, 0.86)], dict(xs=0.45, bx=0.88, by=-0.38)
    return fn


for _c in "ণল":
    join("হ" + _c, under_ha(_c))


@own("হম")
def ha_ma(k):
    return [k.pen(0.22, 1).c(0.36, 0.92, 0.34, 0.70, 0.12, 0.64).c(0.34, 0.63, 0.42, 0.52, 0.36, 0.42).c(0.28, 0.30, 0.20, 0.26, 0.20, 0.04), k.pen(0.34, 0.34).c(0.62, 0.34, 0.88, 0.20, 1.03, 0.07), k.pen(0.46, 1).c(0.56, 0.84, 0.80, 0.76, 1.06, 0.74),
            k.pen(1.06, 0.56).l(1.48, 0.74).l(1.48, 0.06), k.stem(1.06)], dict(xs=1.06, bx=1.06)


@own("কষম")
def ksha_ma(k): return with_ma(lambda k: moved(ksha(k)[0], 1, 0.72, 0, k.H * 0.28), 1.08, 0.80)(k)


def under(top, low):
    """A top (na, sa) over a whole joined letter."""
    def fn(k): st, at = low(k); y0 = -0.20; sy = (0.54 - y0) / 0.84; return at_size(k, TOPS[top](k) + moved(st, 1, sy, 0, k.b + k.h * y0 - sy * k.b), 0.94), dict(at, xs=0.92, by=y0)
    return fn


for _c in "নস":
    join(_c + "তর", under(_c, tra)); add(name(_c) + "_uni09A4_u", None, under(_c, ta_ta))


@letter(None, "ga_u")
def ga_u(k): return [k.pen(0.05, 0.47).c(0.34, 0.45, 0.45, 0.54, 0.45, 0.63).c(0.45, 0.73, 0.33, 0.78, 0.08, 0.78).c(0.14, 0.92, 0.24, 1.0, 0.37, 1.0).c(0.52, 1.0, 0.64, 0.90, 0.64, 0.742), ear(k, 0.64, 0.54, 1.12), low3(k, 0.74, 0.54, 0.05, 0.22, 0.0, 1.16)], dict(nohead=1, xs=0.6, bx=0.6)


@letter(None, "sha_u")
def sha_u(k):
    return [k.pen(0.0, 1).c(0.26, 1.0, 0.36, 0.92, 0.36, 0.78).c(0.36, 0.64, 0.26, 0.56, 0.06, 0.57), k.pen(0.66, 0.56).c(0.46, 0.56, 0.36, 0.66, 0.36, 0.78).c(0.36, 0.92, 0.46, 1.0, 0.58, 1.0).c(0.74, 1.0, 0.82, 0.90, 0.82, 0.742),
            ear(k, 0.82, 0.54, 1.30), low3(k, 0.92, 0.54, 0.10, 0.30, 0.0, 1.34)], dict(nohead=1, xs=0.7, bx=0.7)


@letter(None, "ha_u")
def ha_u(k):
    return [k.pen(0.46, 0.38).c(0.24, 0.36, 0.13, 0.46, 0.13, 0.59).c(0.13, 0.74, 0.23, 0.82, 0.35, 0.82).c(0.50, 0.82, 0.60, 0.74, 0.60, 0.62), k.pen(0.60, 0.62).c(0.64, 0.76, 0.72, 0.83, 0.80, 0.83).c(0.93, 0.83, 0.97, 0.68, 0.97, 0.55).c(0.97, 0.26, 0.70, 0.17, 0.16, 0.17),
            k.pen(0.16, 0.17).l(1.0, -0.20), k.pen(0.16, 1).c(0.27, 0.98, 0.35, 0.92, 0.35, 0.82)], dict(xs=0.5, bx=0.9, by=-0.2)


@letter(None, "ha_ri")
def ha_ri(k): return ha_(k) + [k.off(0.80, 0.40, 1.18, 0.70).l(1.18, 0.70).l(1.18, 0.04), tail_neck(k)], dict(xs=0.47, bx=0.8, by=-0.1)


@letter(None, "ra_u")
def ra_u(k): return ra(k)[0] + [k.pen(0.80, 0.66).c(0.80, 0.36, 0.90, 0.22, 1.11, 0.22).c(1.28, 0.22, 1.37, 0.35, 1.37, 0.51).c(1.37, 0.67, 1.28, 0.75, 1.13, 0.71)], dict(xs=0.80)


@letter(None, "ra_uu")
def ra_uu(k): return ra(k)[0] + [k.off(0.80, 0.42, 1.18, 0.76).l(1.18, 0.76).l(1.18, -0.02)], dict(xs=0.80)


# ---------------------------------------------------------------- ra and ya as second letters
def with_ra(k, st, at, high=0.74):
    """A letter with ra: the letter a little shorter, and a wave under it that ends at the foot of its stem."""
    free = at.get("free", 0); n = len(st) - free; dy = k.H * (1 - high)
    if "stem" in at:
        i = at["stem"] % n; x = at["xs"]; body = [s if j == i else moved([s], 1, high, 0, dy)[0] for j, s in enumerate(st[:n])]; body[i] = k.stem(x, 1, -0.16)
    else:
        x = at.get("bx", at["xs"]); body = moved(st[:n], 1, high, 0, dy)
    return body + [ra_wave(k, x)] + st[n:], dict(at, bx=x, by=-0.17, **({"stem": i} if "stem" in at else {}))


for _c in STEMS.replace("র", "") + "দ":
    made(name(_c) + "_uni09B0", name(_c), with_ra); JOINED[name(_c) + "_uni09B0"] = _c + "র"
for _t in ("ট", "ড", "জ", "ছ", "ফ", "হ", "চ", "ঠ", "ঢ", "ঝ", "ঞ", "ঙ", "ষট", "নদ", "মপ", "মভ", "সপ", "সক", "নধ", "ঙক", "চছ", "নট", "সট", "দধ", "নড", "ণড"):
    _n = "_".join(name(c) for c in _t); made(_n + "_uni09B0", _n, lambda k, st, at: with_ra(k, st, at, 0.80)); JOINED[_n + "_uni09B0"] = _t + "র"


@letter(None, "yaphala")
def yaphala(k): return [k.pen(0.34, 1).c(0.12, 0.92, 0.02, 0.74, 0.18, 0.58).c(0.34, 0.42, 0.34, 0.24, 0.10, 0.0)], dict(xs=0.2, bx=0.1)


# ---------------------------------------------------------------- half letters, for groups that have no shape of their own
for _c in "কখগঘঙচছজঝঞটঠডঢণতথদধনপফবভমযলশষসহ":
    def _half(k, c=_c):
        st, xs = (TOPS[c](k), 0.92) if c in TOPS else bare(c, k); a, z = hg.span(st); f = min(1, 0.74 * k.q / (z - a))
        return at_size(k, moved(st, f, 1, -a * f, 0), 0.94), dict(xs=0.5, rx=0.74 + (k.w + 8) / k.q, **({} if c not in "ঙঞ" else {"nohead": 1}))
    add(name(_c) + ".half", None, _half)


@letter(0x25CC)
def circle(k):
    import math
    return [k.spot(0.34 * math.cos(t * math.pi / 6), 0.46 + 0.34 * math.sin(t * math.pi / 6), 0.52) for t in range(12)], dict(nohead=1, xs=0, bx=0, bare=1)


# ---------------------------------------------------------------- font rules
def features(met, k):
    v = "uni09CD"; r = "uni09B0"; L = []; rule = lambda tag, rows: L.append(f"feature {tag} {{\n" + "".join(f" sub {a} by {b};\n" for a, b in rows) + f"}} {tag};")
    rule("nukt", [(f"{name(c)} uni09BC", f"uni{u:04X}") for c, u in (("ড", 0x9DC), ("ঢ", 0x9DD), ("য", 0x9DF))])
    assam = {n: t[:-1] + "ৰ" for n, t in JOINED.items() if t[-1] == "র"}      # Assamese writes ra as ৰ; below a letter it looks the same
    rule("akhn", [(f" {v} ".join(name(c) for c in t), n) for n, t in [*JOINED.items(), *assam.items()]]); rule("rphf", [(f"{x} {v}", "reph") for x in (r, "uni09F0")])
    rule("blwf", [(f"{v} {r}", "rakar"), (f"{v} uni09F0", "rakar"), (f"{v} uni09AC", "baphala")])
    L.append("feature half {\n" + "".join(f" sub {n[:-5]} {v} by {n};\n" for n in LETTERS if n.endswith(".half")) + "} half;")
    rule("pstf", [(f"{v} uni09AF", "yaphala")]); rule("blws", [(f"{r} uni09C1", "ra_u"), (f"{r} uni09C2", "ra_uu"), ("uni0997 uni09C1", "ga_u"), ("uni09B6 uni09C1", "sha_u"), ("uni09B9 uni09C1", "ha_u"), ("uni09B9 uni09C3", "ha_ri"), *((f"{name(c)}_uni09A4 uni09C1", f"{name(c)}_uni09A4_u") for c in "নস")])
    return "\n".join(L) + "\n"


def mark_code(at, box, p):
    import sys
    return hg.mark_code(sys.modules[__name__], at, box, p)
