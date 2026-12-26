"""Arbux Punjabi: original drawings for the Gurmukhi script.

A labelled preview until native readers approve it (docs/overseas-scripts.md). What every character must look like: docs/scripts/punjabi.txt.
Letters are drawn without their headline, in letter units (tools/hanging.py). A few letters are open at the top: their headline has a gap.
"""
import math
import hanging as hg
from hanging import moved, parts
from loops import wide
from skeleton import Dot


class K(hg.K):
    """As for Devanagari, but one unit across is as long as one unit up."""

    def __init__(self, P):
        super().__init__(P); self.q = self.h * 0.95 + 0.9 * self.up


LETTERS, MARKS, letter, mark, add = hg.alphabet(K)
COMPOSED = {}
METRICS = (1010, -410)
SPACE = 0.80
SIDES = 0.92                                               # side space, as a factor of Arbux Sans


def height(P): return K(P).T
def name(c): return f"uni{ord(c):04X}"
def shift(k, st, x, y=0.0): return moved(st, 1, 1, x * k.q, y * k.h)


# ---------------------------------------------------------------- parts
def to(k, *pts, a=True, z=True):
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


def flank(k, x, foot=0.25, side=0.31):
    """The left side of pa, dha, kha: swelling to the left, and a rounded foot into the stem x."""
    return k.pen(0.17, 1).c(0.24, 0.86, 0.29, 0.70, 0.14, 0.52).c(0.24, 0.36, 0.38, foot, 0.56, foot).c(0.68, foot, x - 0.12, foot + 0.01, x - 0.03, side - 0.01)


def hook(k, x=0.19, foot=0.10):
    """The stroke that hangs down at the left of sa and ma."""
    return k.pen(x, 1).c(x + 0.05, 0.82, x + 0.10, 0.68, x + 0.10, 0.46).c(x + 0.10, 0.30, x + 0.06, foot + 0.03, x - 0.05, foot)


def shelf(k, x, y=0.53):
    """The bar that starts in a small curl at the left and runs to x."""
    return k.pen(0.30, y + 0.17).c(0.15, y + 0.19, 0.07, y + 0.10, 0.13, y).l(x, y)


def bowl_right(k, s):
    """From the left turn of tta round the foot, open to the right."""
    return s.c(0.24, 0.12, 0.40, 0.03, 0.58, 0.03).c(0.74, 0.03, 0.85, 0.07, 0.96, 0.16)


def ra_(k, x): return k.pen(x, 1).l(x, 0.30).c(x, 0.11, x - 0.10, 0.03, x - 0.24, 0.03).c(0.32, 0.03, 0.13, 0.24, 0.13, 0.44).c(0.13, 0.57, 0.24, 0.64, 0.38, 0.64).l(x - 0.05, 0.64)


def three(k, y=0.62, x=0.88, left=0.24):
    """The top of dda, ta and rra: down from the headline and over to the left."""
    return k.pen(x, 1).c(x, 0.78, x - 0.12, y, x - 0.32, y).l(left, y)


def bend(k, x, y=0.70, low=0.36):
    """The s-bend of cha, nya and va: from the headline at x to the left and back."""
    m = (y + low) / 2
    return k.pen(x, 1).l(x, y).l(0.38, y).c(0.23, y, 0.15, m + 0.08, 0.15, m).c(0.15, m - 0.09, 0.23, low, 0.38, low)


def hook_foot(k, y=0.36): return k.pen(0.44, y).c(0.34, 0.16, 0.46, 0.03, 0.68, 0.03).c(0.80, 0.03, 0.90, 0.04, 0.99, 0.09)


# ---------------------------------------------------------------- the three carriers
def ura_(k, top):
    """The lower bowl, and the left side up to the headline and on, as `top` says."""
    s = k.pen(0.72, 0.52).c(0.89, 0.52, 0.98, 0.42, 0.98, 0.28).c(0.98, 0.11, 0.86, 0.03, 0.68, 0.03).c(0.40, 0.03, 0.21, 0.36, 0.21, 0.80).l(0.21, 1.0)
    return [top(s), k.pen(0.27, 0.52).l(0.72, 0.52)]


def right(k): return k.pen(1.09, 1).c(1.09, 0.70, 0.94, 0.52, 0.72, 0.52)
def dome(k): return ura_(k, lambda s: s.c(0.21, 1.27, 0.40, 1.44, 0.65, 1.44).c(0.91, 1.44, 1.09, 1.26, 1.09, 1.0)) + [right(k)]


URA = dict(xs=1.02, bx=0.64)


@letter(0xA73)
def ura(k): return dome(k), URA


@letter(0xA13)
def oo(k): return ura_(k, lambda s: s.c(0.21, 1.27, 0.40, 1.42, 0.66, 1.42).l(1.12, 1.42)) + [right(k)], URA


@letter(0xA09)
def u(k): return dome(k) + low(k, 1), dict(URA, by=-0.3)


@letter(0xA0A)
def uu(k): return dome(k) + low(k, 2), dict(URA, by=-0.55)


def low(k, n):
    """The vowel signs u and uu, clear below the middle of ura."""
    return full(k, [k.pen(0.64 - 0.32, y).c(0.64 - 0.14, y - 0.12, 0.64 + 0.14, y - 0.12, 0.64 + 0.32, y) for y in (-0.20, -0.44)[:n]])


def a_(k):
    return [k.pen(0.20, 1).c(0.31, 0.92, 0.37, 0.76, 0.35, 0.60).c(0.33, 0.44, 0.27, 0.34, 0.16, 0.34), to(k, (0.36, 0.70), (0.70, 0.90), z=False).c(0.80, 0.74, 0.81, 0.56, 0.78, 0.42).c(0.75, 0.27, 0.69, 0.17, 0.57, 0.17),
            to(k, (0.79, 0.50), (1.17, 0.68)), k.stem(1.17)]


A = dict(gap=(0.20, 1.17), xs=1.17, cx=0.70)


@letter(0xA05)
def a(k): return a_(k), A


@letter(0xA06)
def aa(k): return a_(k) + [k.stem(1.56, 1, 0.42)], dict(A, xs=1.56)


@letter(0xA10)
def ai(k): return a_(k) + shift(k, m_ai(k), 1.17), dict(A, free=2, xs=1.45)


@letter(0xA14)
def au(k): return a_(k) + shift(k, m_au(k), 1.17), dict(A, free=2, xs=1.55)


def iri_(k):
    return [k.pen(0.18, 1).c(0.20, 0.74, 0.34, 0.54, 0.52, 0.54), bowl_right(k, k.pen(0.90, 1).l(0.90, 0.54).l(0.52, 0.54).c(0.36, 0.54, 0.24, 0.45, 0.14, 0.31))]


@letter(0xA72)
def iri(k): return iri_(k), dict(xs=0.90, bx=0.56)


@letter(0xA07)
def i(k): return shift(k, iri_(k), 0.38) + [k.stem(0.15), arch(k, 0.15, 1)], dict(free=1, xs=1.28, bx=0.94)


@letter(0xA08)
def ii(k): return iri_(k) + [k.stem(1.32), arch(k, 1.32, -1)], dict(free=1, xs=1.60, bx=0.56)


@letter(0xA0F)
def ee(k): return iri_(k) + shift(k, m_ee(k), 0.90), dict(free=1, xs=1.18, bx=0.56)


# ---------------------------------------------------------------- consonants
@letter(0xA38)
def sa(k): return [hook(k), to(k, (0.29, 0.47), (0.90, 0.47)), k.stem(0.90)], dict(xs=0.90, cx=0.55)


@letter(0xA39)
def ha(k): return [k.pen(0.88, 1).l(0.88, 0.30).c(0.88, 0.11, 0.78, 0.03, 0.63, 0.03).c(0.36, 0.03, 0.13, 0.26, 0.13, 0.43).c(0.13, 0.55, 0.24, 0.60, 0.50, 0.59)], dict(xs=0.88, bx=0.80, cx=0.52)


@letter(0xA15)
def ka(k): return [k.pen(0.91, 1).c(0.91, 0.80, 0.85, 0.62, 0.76, 0.49).c(0.64, 0.32, 0.52, 0.22, 0.40, 0.22).c(0.24, 0.22, 0.13, 0.33, 0.13, 0.47).c(0.13, 0.63, 0.27, 0.72, 0.44, 0.72).c(0.72, 0.72, 0.97, 0.42, 0.98, 0.0)], dict(xs=0.91, bx=0.98, cx=0.56)


def open_top(x): return dict(gap=(0.17, x), xs=x, cx=x / 2 + 0.08)


@letter(0xA16)
def kha(k): return [flank(k, 0.89), to(k, (0.24, 0.71), (0.89, 0.71)), k.stem(0.89)], open_top(0.89)


@letter(0xA17)
def ga(k): return [ra_(k, 0.74), k.stem(1.12)], dict(xs=1.12, cx=0.62)


@letter(0xA18)
def gha(k):
    return [k.pen(0.17, 1).c(0.24, 0.86, 0.29, 0.70, 0.14, 0.52).c(0.20, 0.36, 0.29, 0.25, 0.42, 0.25).c(0.60, 0.25, 0.66, 0.44, 0.66, 0.70).l(0.66, 0.97), to(k, (0.66, 0.70), (0.66, 0.60), a=False, z=False).c(0.66, 0.40, 0.72, 0.25, 0.88, 0.25).c(0.98, 0.25, 1.05, 0.27, 1.10, 0.30), k.stem(1.13)], dict(gap=(0.17, 1.13), xs=1.13, cx=0.65)


@letter(0xA19)
def nga(k):
    d = 0.0010 * k.up; return [k.pen(0.26, 1).l(0.26, 0.66 + d).l(0.70, 0.66 + d).c(0.87, 0.66 + d, 0.94, 0.57, 0.94, 0.46).c(0.94, 0.24, 0.66, 0.11, 0.42, 0.11).c(0.24, 0.11, 0.14, 0.19, 0.14, 0.28).c(0.14, 0.38 - d, 0.26, 0.45 - d, 0.42, 0.45 - d).c(0.62, 0.45 - d, 0.80, 0.24, 0.90, -0.04)], dict(xs=0.80, bx=0.88, cx=0.56)


@letter(0xA1A)
def ca(k): return [shelf(k, 0.91), k.pen(0.96, 1).l(0.96, 0.30).c(0.96, 0.11, 0.84, 0.03, 0.68, 0.03).c(0.46, 0.03, 0.29, 0.24, 0.27, 0.48)], dict(xs=0.96, bx=0.86, cx=0.58)


@letter(0xA1B)
def cha(k):
    return [bend(k, 0.94, 0.72, 0.40).l(0.80, 0.40).c(0.95, 0.40, 1.04, 0.32, 1.04, 0.21).c(1.04, 0.10, 0.95, 0.03, 0.80, 0.03).l(0.38, 0.03).c(0.23, 0.03, 0.15, 0.10, 0.15, 0.21).c(0.15, 0.32, 0.23, 0.40, 0.38, 0.40), k.pen(0.60, 0.36).l(0.60, 0.07)], dict(xs=0.94, bx=0.92, cx=0.60)


@letter(0xA1C)
def ja(k): return [shelf(k, 0.85), k.pen(0.27, 0.49).l(0.27, 0.0), k.stem(0.90)], dict(xs=0.90, cx=0.58)


@letter(0xA1D)
def jha(k):
    return [k.pen(0.22, 1).c(0.24, 0.78, 0.40, 0.66, 0.58, 0.66).c(0.77, 0.66, 0.93, 0.78, 0.96, 1), k.pen(0.09, 0.57).c(0.24, 0.63, 0.40, 0.66, 0.58, 0.66).c(0.83, 0.66, 0.96, 0.54, 0.96, 0.40).c(0.96, 0.22, 0.76, 0.14, 0.50, 0.14).c(0.30, 0.14, 0.18, 0.18, 0.22, 0.29),
            to(k, (0.48, 0.14), (0.76, -0.12), z=False)], dict(xs=0.90, bx=0.70, by=-0.08, cx=0.56)


@letter(0xA1E)
def nya(k): return [bend(k, 0.90).l(0.97, 0.36), k.pen(0.18, 1).c(0.21, 0.92, 0.27, 0.82, 0.33, 0.74), hook_foot(k)], dict(xs=0.90, bx=0.80, cx=0.60)


@letter(0xA1F)
def tta(k): return [bowl_right(k, k.pen(0.84, 1).l(0.84, 0.65).c(0.50, 0.65, 0.24, 0.52, 0.14, 0.31))], dict(xs=0.84, bx=0.62, cx=0.56)


@letter(0xA20)
def ttha(k): return [k.pen(0.59, 1).l(0.59, 0.71), k.ring(0.59, 0.355, 0.45, 0.325)], dict(xs=0.80, bx=0.70, cx=0.59)


@letter(0xA21)
def dda(k): return [three(k), k.pen(0.56, 0.62).c(0.80, 0.62, 0.92, 0.48, 0.92, 0.32).c(0.92, 0.13, 0.72, 0.03, 0.46, 0.03).c(0.26, 0.03, 0.14, 0.09, 0.14, 0.18).c(0.14, 0.28, 0.24, 0.34, 0.37, 0.34).c(0.54, 0.34, 0.68, 0.26, 0.79, 0.15)], dict(xs=0.88, bx=0.70, cx=0.52)


@letter(0xA22)
def ddha(k): return [k.pen(0.96, 1).l(0.96, 0.57).l(0.90, 0.57), shelf(k, 0.92, 0.57), k.pen(0.27, 0.53).c(0.28, 0.24, 0.46, 0.03, 0.76, 0.03).c(0.94, 0.03, 1.05, 0.10, 1.05, 0.19).c(1.05, 0.29, 0.95, 0.34, 0.84, 0.34).c(0.70, 0.34, 0.58, 0.28, 0.47, 0.16)], dict(xs=0.96, bx=0.88, cx=0.66)


@letter(0xA23)
def nna(k): return [k.pen(0.40, 1).l(1.06, 0.58), bowl_right(k, to(k, (0.80, 0.745), (0.72, 0.52), z=False).c(0.46, 0.55, 0.24, 0.47, 0.14, 0.31))], dict(xs=0.86, bx=0.66, cx=0.58)


@letter(0xA24)
def ta(k): return [three(k), k.pen(0.56, 0.62).c(0.80, 0.62, 0.92, 0.48, 0.92, 0.32).c(0.92, 0.13, 0.76, 0.03, 0.50, 0.03).c(0.34, 0.03, 0.20, 0.08, 0.08, 0.17)], dict(xs=0.88, bx=0.72, cx=0.52)


@letter(0xA25)
def tha(k): return [flank(k, 0.89), to(k, (0.24, 0.66), (0.89, 0.66)), k.stem(0.89)], dict(xs=0.89, cx=0.54)


@letter(0xA26)
def da(k): return [k.pen(0.90, 1).l(0.90, 0.53).l(0.84, 0.53), shelf(k, 0.86), k.pen(0.27, 0.49).c(0.27, 0.22, 0.44, 0.03, 0.70, 0.03).c(0.82, 0.03, 0.92, 0.08, 0.99, 0.17)], dict(xs=0.90, bx=0.76, cx=0.60)


@letter(0xA27)
def dha(k): return [flank(k, 0.89), k.stem(0.89)], dict(xs=0.89, cx=0.54)


@letter(0xA28)
def na(k): return [k.pen(0.59, 1).l(0.59, 0.70), k.pen(0.42 - 0.0010 * k.up, 0.04).c(0.24, 0.06, 0.14, 0.19, 0.14, 0.34).c(0.14, 0.55, 0.34, 0.69, 0.59, 0.69).c(0.84, 0.69, 1.04, 0.55, 1.04, 0.34).c(1.04, 0.19, 0.94, 0.06, 0.76 + 0.0010 * k.up, 0.04)], dict(xs=0.74, bx=0.78, cx=0.59)


@letter(0xA2A)
def pa(k): return [flank(k, 0.86), k.stem(0.86)], open_top(0.86)


@letter(0xA2B)
def pha(k):
    d = 0.0010 * k.up; t = 0.44 - 1.6 * d
    return [k.pen(0.86, 1).l(0.86, 0.64 + d).l(0.38, 0.64 + d).c(0.22, 0.64 + d, 0.14, 0.53, 0.14, 0.40).c(0.14, 0.17, 0.38, 0.03, 0.66, 0.03).c(0.86, 0.03, 0.98, 0.13 - d / 2, 0.98, 0.25 - d).c(0.98, 0.37 - d, 0.87, t, 0.73, t).c(0.56 + d, t, 0.42 + d, 0.34 - d, 0.32 + 2 * d, 0.20 - d / 2)], dict(xs=0.86, bx=0.80, cx=0.57)


@letter(0xA2C)
def ba(k):
    return [k.pen(0.18, 1).c(0.20, 0.76, 0.34, 0.59, 0.52, 0.59), k.pen(0.86, 0.59).l(0.52, 0.59).c(0.36, 0.59, 0.22, 0.49, 0.14, 0.38).c(0.24, 0.22, 0.40, 0.14, 0.58, 0.14).c(0.70, 0.14, 0.80, 0.16, 0.87, 0.19), k.stem(0.90)], dict(xs=0.90, cx=0.55)


@letter(0xA2D)
def bha(k): return [k.pen(0.88, 1).c(0.88, 0.74, 0.70, 0.35, 0.42, 0.35).c(0.26, 0.35, 0.15, 0.42, 0.15, 0.53).c(0.15, 0.64, 0.26, 0.72, 0.42, 0.72).c(0.74, 0.72, 0.94, 0.52, 0.94, 0.31).c(0.94, 0.12, 0.76, 0.03, 0.50, 0.03).c(0.33, 0.03, 0.20, 0.08, 0.09, 0.17)], dict(xs=0.88, bx=0.72, cx=0.52)


@letter(0xA2E)
def ma(k): return [hook(k), to(k, (0.29, 0.47), (0.90, 0.47)), k.stem(0.90)], dict(gap=(0.19, 0.90), xs=0.90, cx=0.55)


@letter(0xA2F)
def ya(k): return [k.pen(0.17, 1).c(0.24, 0.86, 0.29, 0.70, 0.14, 0.52).c(0.24, 0.33, 0.38, 0.21, 0.58, 0.21).l(0.70, 0.21).l(0.70, 0.58).l(1.03, 0.58), k.stem(1.07)], dict(xs=1.07, cx=0.62)


@letter(0xA30)
def ra(k): return [ra_(k, 0.86)], dict(xs=0.86, bx=0.74, cx=0.50)


@letter(0xA32)
def la(k):
    return [k.pen(0.93, 1).c(0.88, 0.76, 0.72, 0.56, 0.50, 0.56).c(0.28, 0.56, 0.15, 0.43, 0.15, 0.28).c(0.15, 0.12, 0.30, 0.03, 0.51, 0.03), k.pen(0.39, 1).c(0.44, 0.76, 0.60, 0.56, 0.82, 0.56).c(1.04, 0.56, 1.17, 0.43, 1.17, 0.28).c(1.17, 0.12, 1.02, 0.03, 0.81, 0.03)], dict(xs=0.93, bx=0.92, cx=0.66)


@letter(0xA35)
def va(k): return [bend(k, 0.90).l(0.92, 0.36), hook_foot(k)], dict(xs=0.90, bx=0.80, cx=0.60)


@letter(0xA5C)
def rra(k):
    return [three(k, 0.67), k.pen(0.56, 0.67).c(0.80, 0.67, 0.94, 0.56, 0.94, 0.43).c(0.94, 0.26, 0.74, 0.17, 0.46, 0.17).c(0.32, 0.17, 0.20, 0.19, 0.10, 0.25).l(0.34, -0.10), to(k, (0.70, 0.21), (0.96, -0.10), z=False)], dict(xs=0.88, bx=0.84, by=-0.06, cx=0.52)


for _u, _c, _x, _y in ((0xA33, "ਲ", 0.16, -0.09), (0xA36, "ਸ", 0.58, 0.12), (0xA59, "ਖ", 0.28, 0.0), (0xA5A, "ਗ", 0.16, -0.05), (0xA5B, "ਜ", 0.58, 0.13), (0xA5E, "ਫ", 0.12, -0.05)):
    def _dot(k, c=_c, x=_x, y=_y):
        """A dot below makes a new sound. It stands between the legs of sa and ja, and at the lower left of the others."""
        st, at = parts(LETTERS, name(c), k); d = 0 if y > 0 else 0.0010 * k.up; return st + [k.spot(x - d, y - d, 1.08)], at
    add(f"uni{_u:04X}", _u, _dot)


# ---------------------------------------------------------------- digits and signs that stand alone
@letter(0xA66)
def zero(k): return [k.ring(0.46, 0.50, 0.40, 0.42)], dict(nohead=1)


def one_(k): return [to(k, (0.66, 0.64), (0.62, 0.59), z=False).c(0.55, 0.53, 0.47, 0.50, 0.37, 0.50).c(0.19, 0.50, 0.07, 0.60, 0.07, 0.75).c(0.07, 0.90, 0.19, 1.0, 0.37, 1.0).c(0.55, 1.0, 0.66, 0.91, 0.66, 0.76).l(0.66, 0.20).c(0.66, 0.09, 0.73, 0.03, 0.86, 0.03)]


@letter(0xA67)
def one(k): return one_(k), dict(nohead=1)


@letter(0xA68)
def two(k): return [k.pen(0.04, 0.95).c(0.16, 0.99, 0.28, 1.0, 0.40, 1.0).c(0.67, 1.0, 0.84, 0.86, 0.84, 0.66).c(0.84, 0.44, 0.64, 0.31, 0.40, 0.31).c(0.26, 0.31, 0.15, 0.33, 0.07, 0.38), to(k, (0.42, 0.31), (0.80, -0.02), z=False)], dict(nohead=1)


@letter(0xA69)
def three_(k):
    return [k.pen(0.04, 0.95).c(0.16, 0.99, 0.28, 1.0, 0.40, 1.0).c(0.62, 1.0, 0.77, 0.93, 0.77, 0.80).c(0.77, 0.66, 0.62, 0.59, 0.42, 0.59).l(0.14, 0.59), k.pen(0.42, 0.59).c(0.68, 0.59, 0.83, 0.50, 0.83, 0.37).c(0.83, 0.24, 0.66, 0.17, 0.42, 0.17).c(0.28, 0.17, 0.16, 0.19, 0.08, 0.24),
            to(k, (0.44, 0.17), (0.78, -0.12), z=False)], dict(nohead=1)


@letter(0xA6A)
def four(k):
    return [k.pen(0.28, 1.0).c(0.14, 0.97, 0.08, 0.89, 0.08, 0.79).c(0.08, 0.62, 0.24, 0.55, 0.44, 0.50).c(0.68, 0.44, 0.80, 0.37, 0.80, 0.24).c(0.80, 0.10, 0.65, 0.03, 0.44, 0.03).c(0.23, 0.03, 0.08, 0.10, 0.08, 0.24).c(0.08, 0.37, 0.20, 0.44, 0.44, 0.50).c(0.64, 0.55, 0.80, 0.62, 0.80, 0.79).c(0.80, 0.89, 0.74, 0.97, 0.60, 1.0)], dict(nohead=1)


@letter(0xA6B)
def five(k): return [flank(k, 0.84), k.stem(0.84)], dict(nohead=1)


@letter(0xA6C)
def six(k):
    return [k.pen(0.80, 1.32).c(0.60, 1.32, 0.47, 1.24, 0.47, 1.12).c(0.47, 1.00, 0.58, 0.92, 0.78, 0.90), k.pen(0.62, 0.93).c(0.30, 0.95, 0.09, 0.86, 0.09, 0.71).c(0.09, 0.56, 0.23, 0.48, 0.42, 0.48).l(0.70, 0.48),
            k.pen(0.42, 0.48).c(0.21, 0.48, 0.09, 0.39, 0.09, 0.26).c(0.09, 0.11, 0.25, 0.03, 0.46, 0.03).c(0.62, 0.03, 0.74, 0.05, 0.84, 0.11)], dict(nohead=1)


@letter(0xA6D)
def seven(k): return [k.pen(0.20, 0.58).c(0.08, 0.80, 0.22, 1.0, 0.49, 1.0).c(0.73, 1.0, 0.87, 0.85, 0.87, 0.64).c(0.87, 0.28, 0.52, 0.05, 0.05, 0.05)], dict(nohead=1)


def eight_(k): return [shelf(k, 0.92, 0.82), k.pen(0.27, 0.78).l(0.27, 0.36).c(0.27, 0.14, 0.42, 0.03, 0.66, 0.03).c(0.78, 0.03, 0.88, 0.05, 0.98, 0.10)]


@letter(0xA6E)
def eight(k): return eight_(k), dict(nohead=1)


@letter(0xA6F)
def nine(k): return eight_(k) + [k.pen(0.98, 1.36).c(0.78, 1.36, 0.64, 1.28, 0.64, 1.12).c(0.64, 0.98, 0.70, 0.86, 0.88, 0.83)], dict(nohead=1)


@letter(0xA74)
def ek_onkar(k):
    x = 1.0; bar = wide(k.pen(x + 0.03, 1).l(x + 1.20, 1), k, k.lh)
    o = ura_(k, lambda s: s.c(0.21, 1.27, 0.38, 1.44, 0.62, 1.44).c(0.84, 1.44, 1.04, 1.36, 1.14, 1.18)) + [right(k), k.pen(1.14, 1.18).c(1.24, 1.38, 1.44, 1.50, 1.64, 1.44).c(1.80, 1.39, 1.92, 1.28, 2.0, 1.12)]
    return one_(k) + [bar] + shift(k, o, x), dict(nohead=1)


@letter(0xA76)
def short(k): return [k.spot(0.16, 0.50, 1.2)], dict(nohead=1)


@letter(0x964)
def danda(k): return [k.stem(0)], dict(nohead=1, pad=0.16)


@letter(0x965)
def dandas(k): return [k.stem(0), k.stem(0.27)], dict(nohead=1, pad=0.16)


@letter(0x25CC)
def circle(k):
    return [k.spot(0.34 * math.cos(t * math.pi / 6), 0.46 + 0.34 * math.sin(t * math.pi / 6), 0.52) for t in range(12)], dict(nohead=1, xs=0, bx=0, bare=1)


# ---------------------------------------------------------------- vowel signs beside the letter
def arch(k, x, way): return k.pen(x, 1).c(x, 1.34, x + way * 0.09, 1.50, x + way * 0.28, 1.50).c(x + way * 0.44, 1.50, x + way * 0.52, 1.40, x + way * 0.51, 1.20)


@letter(0xA3E)
def s_aa(k): return [k.stem(0.0, 1, 0.42)], dict(xs=0)


@letter(0xA3F)
def s_i(k): return [k.stem(0.0), arch(k, 0, 1)], dict(xs=0, free=1)


@letter(0xA40)
def s_ii(k): return [k.stem(0.0), arch(k, 0, -1)], dict(xs=0.26, bx=0, free=1)


@letter(0xA03)
def visarga(k): return [k.spot(0.12, 0.72, 1.1), k.spot(0.12, 0.24, 1.1)], dict(nohead=1)


# ---------------------------------------------------------------- signs above, drawn over a stem at x = 0
def full(k, st): return [s if isinstance(s, Dot) else wide(s, k, k.W - 0.10 * k.up) for s in st]


def cap(k, x=0.0): return k.pen(x - 0.19, 1.22).c(x - 0.25, 1.38, x - 0.15, 1.52, x, 1.52).c(x + 0.15, 1.52, x + 0.25, 1.38, x + 0.19, 1.22)
def cup(k, x=0.0): return k.pen(x - 0.24, 1.52).c(x - 0.24, 1.33, x - 0.14, 1.24, x, 1.24).c(x + 0.14, 1.24, x + 0.24, 1.33, x + 0.24, 1.52)


@mark(0xA47, "top")
def m_ee(k): return full(k, [k.pen(-0.46, 1.46).c(-0.24, 1.48, -0.06, 1.28, 0.0, 1.0)])


@mark(0xA48, "top")
def m_ai(k): return full(k, [k.pen(-0.52, 1.24).c(-0.32, 1.27, -0.14, 1.18, -0.03, 1.02), k.pen(-0.46, 1.58).c(-0.20, 1.58, -0.02, 1.36, 0.03, 1.02)])


@mark(0xA4B, "top")
def m_oo(k): return full(k, [k.pen(-0.56, 1.56).c(-0.52, 1.38, -0.42, 1.34, -0.28, 1.35).c(-0.10, 1.36, 0.0, 1.26, 0.0, 1.0)])


@mark(0xA4C, "top")
def m_au(k): return full(k, [cap(k, 0.04), k.pen(-0.52, 1.62).c(-0.46, 1.50, -0.32, 1.50, -0.06, 1.51)])


@mark(0xA70, "top")
def m_tippi(k): return full(k, [cap(k)])


@mark(0xA71, "top")
def m_addak(k): return full(k, [cup(k, 0.02)])


@mark(0xA02, "top")
def m_bindi(k): return [k.spot(0, 1.34, 1.06)]


@mark(0xA01, "top")
def m_adak_bindi(k): return full(k, [cup(k), k.spot(0, 1.62, 0.94)])


# ---------------------------------------------------------------- signs below: at the foot of the stem, or clear below the middle
@mark(0xA41, "low")
def m_u(k): return full(k, [k.pen(-0.32, -0.17).c(-0.14, -0.29, 0.14, -0.29, 0.32, -0.17)])


@mark(0xA42, "low")
def m_uu(k): return full(k, [k.pen(-0.32, -0.17).c(-0.14, -0.29, 0.14, -0.29, 0.32, -0.17), k.pen(-0.32, -0.42).c(-0.14, -0.54, 0.14, -0.54, 0.32, -0.42)])


@mark(0xA3C, "low")
def m_nukta(k): return [k.spot(0, -0.20, 1.08)]


@mark(0xA4D, "bot")
def m_virama(k): return full(k, [k.pen(-0.10, -0.16).l(0.26, -0.42)])


@mark(0xA51, "bot")
def m_udaat(k): return full(k, [k.pen(-0.04, -0.14).c(-0.02, -0.32, 0.10, -0.46, 0.32, -0.47)])


@mark(0xA75, "bot")
def m_yakash(k): return full(k, [k.pen(0.0, 0.02).l(0.0, -0.30).c(0.0, -0.44, 0.07, -0.51, 0.17, -0.51).c(0.28, -0.51, 0.35, -0.43, 0.35, -0.31)])


@mark(None, "bot", "ra.low")
def l_ra(k): return full(k, [k.pen(0.0, 0.02).l(0.0, -0.12).c(0.0, -0.25, -0.12, -0.30, -0.32, -0.26), k.off(-0.04, -0.24, 0.32, -0.52).l(0.32, -0.52)])


@mark(None, "bot", "ha.low")
def l_ha(k): return full(k, [k.pen(0.0, 0.02).l(0.0, -0.40).c(0.0, -0.53, -0.07, -0.60, -0.18, -0.60).c(-0.32, -0.60, -0.44, -0.48, -0.44, -0.38).c(-0.44, -0.28, -0.36, -0.25, -0.22, -0.27)])


LOW = "ਵਗਚਟਠਤਥਦਧਨਮ"
for _c in LOW:
    def _low(k, c=_c):
        """The letter small, its top right at the foot of the stem."""
        st, at = parts(LETTERS, name(c), k); f = 0.52; return moved(st, f, f, -at["xs"] * f * k.q, k.b + k.h * 0.02 - f * k.H, 0.84)
    mark(None, "bot", name(_c) + ".low")(_low)


ATTACHED = {"uni0A47", "uni0A48", "uni0A4B", "uni0A75", "uni0A51", "uni0A4D", "ra.low", "ha.low", *(name(c) + ".low" for c in LOW)}
EXIT = {"uni0A47": (0.27, 0), "uni0A48": (0.29, 0), "uni0A4B": (0.27, 0), "uni0A4C": (0.44, 0), "uni0A02": (0, 0.24), "uni0A70": (0, 0.44), "uni0A71": (0, 0.44), "uni0A01": (0, 0.6)}


@letter(None, "ya.post")
def ya_post(k): return [k.pen(0.0, 0.50).c(0.10, 0.31, 0.22, 0.21, 0.40, 0.21).l(0.48, 0.21).l(0.48, 0.58).l(0.81, 0.58), k.stem(0.85)], dict(xs=0.85, cx=0.45)


# ---------------------------------------------------------------- font rules
def features(met, k):
    v = "uni0A4D"; L = []; rule = lambda tag, rows: L.append(f"feature {tag} {{\n" + "".join(f" sub {a} by {b};\n" for a, b in rows) + f"}} {tag};")
    rule("nukt", [(f"{name(c)} uni0A3C", f"uni{u:04X}") for c, u in (("ਲ", 0xA33), ("ਸ", 0xA36), ("ਖ", 0xA59), ("ਗ", 0xA5A), ("ਜ", 0xA5B), ("ਫ", 0xA5E))])
    rule("blwf", [(f"{v} uni0A30", "ra.low"), (f"{v} uni0A39", "ha.low"), *((f"{v} {name(c)}", name(c) + ".low") for c in LOW)])
    rule("pstf", [(f"{v} uni0A2F", "ya.post")])
    return "\n".join(L) + "\n"


def mark_code(at, box, p):
    import sys
    return hg.mark_code(sys.modules[__name__], at, box, p)
