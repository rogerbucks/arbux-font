"""Arbux Sinhala: original drawings for the Sinhala script.

A labelled preview until native readers approve it (docs/overseas-scripts.md). What every character must look like: docs/scripts/sinhala.txt.
Sinhala letters are round and stand on the line. Many begin with a small brow, a hook over the left shoulder that turns into the letter's waist. Some rise well
above the others in one long sweep. Units: x and y are both 1 from the foot line to the top of a letter without a sweep. x is 0 at the left edge.
A tall letter and the signs i, ii or "no vowel" are one shape (X_i, X_ii, X_no). Other signs are marks. Letters joined with U+200D: JOINED.
"""
import skia

import hanging as hg
from hanging import Dot, moved
from script_tamil import at, line


class K(hg.K):
    """v: the height of the waist, lower in bold so that the gap under the brow stays open. a: the distance between two neighbouring upright strokes."""

    def __init__(self, P):
        super().__init__(P); self.dip = 0; self.T = P.xh + 0.30 * (P.cap - P.xh); self.H = self.T - self.lh / 2; self.h = self.H - self.b
        self.q = self.h + 0.75 * self.up + 0.10 * min(0, self.more); self.v = 0.68 - 0.0010 * self.up; self.a = 0.21 + 0.0012 * self.up; self.sw = min(self.W, 68 + 0.50 * self.more)


LETTERS, MARKS, _letter, mark, _add = hg.alphabet(K)
COMPOSED = {}
JOINERS = (0x200C, 0x200D)                                 # U+200D between two letters asks for the joined shape
METRICS = (1010, -480)
SPACE = 0.80
SIDES = 0.92                                               # side space, as a factor of Arbux Sans
LOW = -0.46                                                # the foot line of what stands below a letter


def height(P): return K(P).T
def name(c): return f"uni{ord(c):04X}" if ord(c) < 0x10000 else f"u{ord(c):X}"


def add(n, u, fn):
    def bare(k): r = fn(k); st, at_ = r if isinstance(r, tuple) else (r, {}); return st, {"nohead": 1, "cx": sum(hg.span(st)) / 2 / k.q, "bx": hg.span(st)[1] / k.q - 0.06, "xs": hg.span(st)[1] / k.q - 0.28, **at_}
    _add(n, u, bare)


def letter(u, n=None):
    def deco(fn): add(n or name(chr(u)), u, fn); return fn
    return deco


# ---------------------------------------------------------------- parts that many letters share
TIP = 0.845                                                # where the brow's free end stops, clear of the waist


def brow(k, tip, x1):
    """A hook over the shoulder: from its tip at the left over to x1 and down towards the waist."""
    m = tip + 0.47 * (x1 - tip); return k.pen(tip, TIP).c(tip + 0.03, 0.94, tip + 0.12, 1, m, 1).c(m + 0.60 * (x1 - m), 1, x1, 0.93, x1, 0.80)


def neck(k, tip, x1):
    """The brow, and its turn into the waist, which then runs to the left."""
    v = k.v; return brow(k, tip, x1).l(x1, v + 0.06).c(x1, v + 0.02, x1 - 0.02, v, x1 - 0.06, v)


def bar(k, tip, x1, x0=0.0): return neck(k, tip, x1).l(x0, k.v)      # the waist as a bar that ends free at the left


def left(k, s, x0, m, w=0.46):
    """From the waist, or the top of a letter without a brow, down the left side to the foot line at m."""
    y = 0.39; return s.c(x0 + 0.38 * w, k.v, x0, k.v - 0.09, x0, y - 0.02).c(x0, 0.13, x0 + 0.44 * (m - x0), 0, m, 0)


def under_bar(k, x0, m):
    """The same left side for a letter with a bar: it leaves the bar and turns down."""
    return left(k, k.pen(x0 + 0.52, k.v), x0, m)


def cap(k, x, y=0.77, x0=0.0, m=0.54, w=0.0):
    """An open top: the stroke starts at (x, y) and runs left and down to the foot line at m."""
    x -= 0.0010 * k.up; y -= 0.0008 * k.up; return k.pen(x, y - 0.012).c(x - 0.10, y + 0.005, x - 0.16, y, x - 0.20, y - 0.005).c(x0 + 0.13, y - 0.02, x0, y - 0.17, x0, 0.385).c(x0, 0.13, x0 + 0.44 * (m - x0), 0, m, 0)


def cup_in(s, m, xm, y=0.27): return s.c(m + 0.52 * (xm - m), 0, xm, 0.09, xm, y)            # from the foot line at m up to the middle stem at xm
def cup_out(k, xm, m, y=0.27): return k.pen(xm, y).c(xm, 0.09, m - 0.52 * (m - xm), 0, m, 0)      # from the middle stem down to the foot line at m


def right_v(k, s, m, x1):
    """From the foot line at m up the right side to the waist, which runs to the left."""
    y = 0.39; return s.c(m + 0.56 * (x1 - m), 0, x1, 0.13, x1, y - 0.02).c(x1, k.v - 0.09, x1 - 0.17, k.v, x1 - 0.42, k.v)


def mirror(k, x0, tip): return [_mirror_neck(k, x0, tip)]
def _mirror_neck(k, x0, tip):
    v = k.v; m = tip + 0.47 * (x0 - tip); return k.pen(tip, TIP).c(tip - 0.03, 0.94, tip - 0.12, 1, m, 1).c(m + 0.60 * (x0 - m), 1, x0, 0.93, x0, 0.80).l(x0, v + 0.06).c(x0, v + 0.02, x0 + 0.02, v, x0 + 0.06, v)


def right_brow(k, x0, x1, m, tip=None, foot=None):
    """The right half of pa: brow, waist, right side, and the foot line at m."""
    tip = x1 - 0.07 if tip is None else tip; s = _mirror_neck(k, x0, tip).c(x1 - 0.17, k.v, x1, k.v - 0.09, x1, 0.37).c(x1, 0.13, x1 - 0.44 * (x1 - m), 0, m, 0)
    return s


TALL = 1.34


def tall(k, s, m, x1, end="", x0=0.06, top=TALL):
    """From the foot line at m up the right side and over the letter in a long sweep. end: the sign that the sweep runs on into."""
    y = 0.70; s = s.c(m + 0.56 * (x1 - m), 0, x1, 0.32, x1, y); t = (x0 + x1) / 2
    if end in ("i", "ii"):
        h = top - 0.06; x2 = x1 - 0.03; a = x0 + 0.08; s = s.c(x1, h - 0.18, t + 0.44, h, t + 0.10, h).l(a + 0.30, h).c(a + 0.10, h, a, h + 0.07, a, h + 0.20).c(a, h + 0.36, a + 0.16, h + 0.44, a + 0.42, h + 0.44).l(x2 - 0.42, h + 0.44)
        return s.c(x2 - 0.12, h + 0.44, x2, h + 0.34, x2 - 0.06, h + 0.13) if end == "i" else s.c(x2 - 0.13, h + 0.44, x2, h + 0.36, x2, h + 0.23).c(x2, h + 0.13, x2 - 0.09, h + 0.06, x2 - 0.19, h + 0.06).c(x2 - 0.29, h + 0.06, x2 - 0.36, h + 0.13, x2 - 0.36, h + 0.22).c(x2 - 0.36, h + 0.29, x2 - 0.33, h + 0.35, x2 - 0.28, h + 0.40)
    if end == "no": top -= 0.06
    return s.c(x1, top - 0.24, t + 0.40, top, t, top).c(t - 0.22, top, x0 + 0.20, top - 0.045, x0, top - 0.13)


def hood(k, x0, x1, y=1.30):
    """The sign for "no vowel" on a tall letter: a cap that stands on the sweep."""
    return k.pen(x0, y).c(x0 - 0.02, y + 0.17, x0 + 0.08, y + 0.28, x0 + 0.38, y + 0.28).l(x1 - 0.38, y + 0.28).c(x1 - 0.08, y + 0.28, x1 + 0.02, y + 0.17, x1 - 0.03, y - 0.02)


def leaf(k, s, m, x1, t=0.0):
    """From the foot line at m up the right side to a tip over the letter, and back down into a small cup. t: a cup narrower at the left, clear of a brow."""
    d = -0.0010 * k.up; x1 += 0.0010 * k.up; s = s.c(m + 0.56 * (x1 - m), 0, x1, 0.30, x1, 0.64).c(x1, 0.95, x1 - 0.20, 1.20, x1 - 0.52, 1.32).c(x1 - 0.60, 1.35, x1 - 0.65 + t / 2, 1.32, x1 - 0.64 + t / 2, 1.25)
    return s.c(x1 - 0.62 + t, 1.17, x1 - 0.62 + t, 1.13, x1 - 0.61 + t, 1.06 - d).c(x1 - 0.60 + t, 0.96 - d, x1 - 0.53 + 0.8 * t, 0.905 - d, x1 - 0.43, 0.905 - d).c(x1 - 0.31, 0.905 - d, x1 - 0.22, 0.97, x1 - 0.13, 1.03)


FOOT = 0.085                                               # how far the foot of a big arch stays clear of the bowl before it


def link(k, s, m, x1, curl=0.26):
    """From the foot line at m up at x1 and round to the left into a small curl, where the next arch begins."""
    return s.c(m + 0.56 * (x1 - m), 0, x1, 0.13, x1, 0.34).c(x1, 0.50, x1 - 0.06, 0.585, x1 - 0.17, 0.585).c(x1 - 0.22, 0.585, x1 - 0.255, 0.57, x1 - 0.285, 0.535)


def arch(k, x0, x1, foot):
    """A big arch that begins at the curl (x0, 0.5) and comes down at the right to a foot that turns in."""
    foot += FOOT + 0.0006 * k.up; m = (x0 + x1) / 2 + 0.05; return k.pen(x0, 0.50).c(x0 + 0.05, 0.80, m - 0.24, 1, m, 1).c(m + 0.56 * (x1 - m), 1, x1, 0.80, x1, 0.50).c(x1, 0.20, x1 - 0.17, 0, foot + 0.12, 0).c(foot + 0.08, 0, foot + 0.04, 0.003, foot, 0.012)


def hook_arc(k, x0=0.0, x1=0.50):
    """The arc at the left of the letters with a nasal before them."""
    return k.pen(x0 + 0.10, 0.13).c(x0 + 0.03, 0.25, x0, 0.37, x0, 0.50).c(x0, 0.80, x0 + 0.22, 1, x1, 1)


def ka_top(k, r=1.08, top=1.10):
    """The start of ka: a small hook at the left, and a slanting stroke from the lower left that runs into the big arch."""
    return [k.pen(0.09, 0.71).c(0.03, 0.88, 0.11, 0.975, 0.27, 0.975).c(0.41, 0.975, 0.49, 0.88, 0.52, 0.74)]


def slant(k, x1, foot, top=1.10):
    foot += FOOT + 0.0006 * k.up; return k.pen(0.03, 0.33).c(0.30, 0.68, 0.60, 1, top, 1).c(top + 0.56 * (x1 - top), 1, x1, 0.80, x1, 0.50).c(x1, 0.20, x1 - 0.17, 0, foot + 0.12, 0).c(foot + 0.08, 0, foot + 0.04, 0.003, foot, 0.012)


def inner(k, x1, m):
    """The smaller arch under the slanting stroke, down its right side to the foot line at m."""
    v = k.v; return k.pen(0.36, 0.665).c(0.46, v - 0.005, 0.56, v, 0.70, v).c(x1 - 0.18, v, x1, 0.60, x1, 0.35).c(x1, 0.13, x1 - 0.44 * (x1 - m), 0, m, 0)


def ka_body(k, x1=1.17):
    """The arch with two cups of ka."""
    xm = 0.68; s = inner(k, x1, 0.92); return [cup_in(s, 0.92, xm), cup_out(k, xm, 0.43).c(0.29, 0, 0.19, 0.10, 0.19, 0.30)]


def tail(k, x):
    """The tail of da."""
    return k.pen(x, 0.035).c(x - 0.20, -0.05, x - 0.30, -0.16, x - 0.30, -0.29).c(x - 0.30, -0.43, x - 0.19, -0.50, x - 0.04, -0.50).c(x + 0.04, -0.50, x + 0.09, -0.49, x + 0.15, -0.465)


def da_body(k, x0=0.0, tip=0.36, x1=0.87): return left(k, neck(k, x0 + tip, x0 + x1), x0, x0 + 0.56).c(x0 + 0.71, 0, x0 + 0.82, 0.03, x0 + 0.94, 0.09)


def eye(k, x, y=0.0):
    """The ring of ma: a curl that turns in, then runs under itself and up at the left into the next stroke, which begins at (x, y+0.70)."""
    t = 0.0011 * k.up; f = lambda a, b: (x + (a - 0.3) * (1 + t) + 0.3, y + 0.69 + (b - 0.69) * (1 + t if b < 0.9 else 1)); e = 0.0004 * k.up
    return k.pen(*f(0.56, 0.72)).c(*f(0.50, 0.67), *f(0.44, 0.64), *f(0.37, 0.64)).c(*f(0.27, 0.64), *f(0.21, 0.70), *f(0.21, 0.785)).c(*f(0.21, 0.88), *f(0.28, 0.935), *f(0.38, 0.935)).c(*f(0.51, 0.935), *f(0.59, 0.84), *f(0.59, 0.70)).c(*f(0.59, 0.54), *f(0.47, 0.44 - e), *f(0.29, 0.44 - e)).c(*f(0.10, 0.44 - e), *f(0.0, 0.53), *f(0.0, 0.67)).c(*f(0.0, 0.76), *f(0.03, 0.79), *f(0.03, 0.85)).c(*f(0.03, 0.90), *f(-0.02, 0.935), *f(-0.08, 0.935))


def ma_left(k, m, x0=0.0):
    """The eye and the left side of ma, down to the foot line at m."""
    e = 0.42 + 0.0012 * k.up; return eye(k, x0 + e).c(x0 + 0.13, 0.935, x0, 0.76, x0, 0.52).c(x0, 0.19, x0 + 0.44 * (m - x0), 0, m, 0)


def spiral(k, x=0.0):
    """The spiral of the sign e, from the inside out to the foot line, up the left side to the top."""
    f = lambda a, b: (x + a, b); d = 0.0003 * k.up
    return k.pen(*f(0.67, 0.535)).c(*f(0.72, 0.36), *f(0.65, 0.27 - d), *f(0.53, 0.27 - d)).c(*f(0.41, 0.27 - d), *f(0.33, 0.34), *f(0.33, 0.43)).c(*f(0.33, 0.55), *f(0.43, 0.61), *f(0.58, 0.61)).c(*f(0.82, 0.61), *f(0.97, 0.52), *f(0.97, 0.35)).c(*f(0.97, 0.13), *f(0.79, 0), *f(0.52, 0)).c(*f(0.20, 0), *f(0, 0.18), *f(0, 0.48))


def close(k): return dict(lx=-(k.w - 8) / k.q)              # signs that follow a letter stand nearer to it than another letter does
def thin(k, st, f=0.0022):
    """Dense shapes lose a little weight in bold."""
    st = moved(st)
    for s in st:
        if not isinstance(s, Dot):
            s.wf = min(s.wf, 1 - f * k.up) if hasattr(s, "set") else (1 - f * k.up) * k.W / k.P.W; s.set = True
    return st


# ---------------------------------------------------------------- vowels
def a_(k):
    s = left(k, brow(k, 0.31, 0.79).l(0.79, k.v + 0.06).c(0.79, k.v + 0.02, 0.77, k.v, 0.73, k.v), 0, 0.56).c(0.74, 0, 0.88, 0.035, 1.02, 0.10); t = 0.79
    return [s, k.pen(1.00, 1.0).c(0.86, 0.92, t, 0.78, t, 0.62).l(t, -0.38), k.pen(1.00, 1.0).c(1.0, 0.88, 1.11, 0.84, 1.11, 0.70).c(1.11, 0.59, 1.03, 0.53, 0.94, 0.53).c(0.89, 0.53, 0.84, 0.54, 0.79, 0.565)]


@letter(0xD85)
def a(k): return a_(k)


def aa_(k, x=0.0): return [k.pen(x, 0.965).c(x + 0.06, 0.985, x + 0.12, 1, x + 0.19, 1).c(x + 0.41, 1, x + 0.49, 0.80, x + 0.49, 0.50).c(x + 0.49, 0.20, x + 0.41, 0, x + 0.19, 0).c(x + 0.12, 0, x + 0.06, 0.015, x, 0.035)]
def ae_(k, x=0.0, y=0.0): return [line(k, (x, 0.66 + y), (x + 0.47, 0.66 + y), (x + 0.40, 0.55 + y), r=0.05).c(x + 0.22, 0.32 + y, x + 0.10, 0.14 + y, x + 0.10, -0.06 + y).c(x + 0.10, -0.22 + y, x + 0.18, -0.31 + y, x + 0.34, -0.31 + y).c(x + 0.42, -0.31 + y, x + 0.48, -0.30 + y, x + 0.54, -0.275 + y)]
def aae_(k, x=0.0, y=0.0): d = 0.0008 * k.up; return thin(k, [line(k, (x, 0.70 + y), (x + 0.47, 0.70 + y), (x + 0.08, 0.40 + y - d / 2), (x + 0.47, 0.40 + y - d), (x + 0.38, 0.30 + y - d), r=0.05).c(x + 0.20, 0.17 + y, x + 0.09, 0.06 + y, x + 0.09, -0.09 + y).c(x + 0.09, -0.23 + y, x + 0.18, -0.31 + y, x + 0.34, -0.31 + y).c(x + 0.42, -0.31 + y, x + 0.48, -0.30 + y, x + 0.54, -0.275 + y)], 0.0010)
def gaya_(k, x=0.0): return [k.pen(x + 0.05, 0.98).c(x + 0.01, 0.89, x, 0.80, x, 0.72).c(x, 0.56, x + 0.10, 0.48, x + 0.23, 0.48).c(x + 0.38, 0.48, x + 0.46, 0.57, x + 0.46, 0.67).c(x + 0.46, 0.76, x + 0.41, 0.805, x + 0.31, 0.79), k.pen(x + 0.31, 0.79).c(x + 0.35, 0.92, x + 0.44, 1, x + 0.55, 1).c(x + 0.74, 1, x + 0.83, 0.78, x + 0.83, 0.50).c(x + 0.83, 0.18, x + 0.73, 0, x + 0.53, 0).c(x + 0.45, 0, x + 0.38, 0.015, x + 0.32, 0.04)]
def ru_(k, x=0.0): return [k.pen(x + 0.04, 0.94).c(x + 0.14, 0.985, x + 0.22, 1, x + 0.31, 1).c(x + 0.51, 1, x + 0.60, 0.88, x + 0.60, 0.66).l(x + 0.60, 0), k.pen(x + 0.60, 0.53).l(x + 0.36, 0.53).c(x + 0.12, 0.53, x, 0.42, x, 0.26).c(x, 0.09, x + 0.09, 0, x + 0.26, 0).c(x + 0.40, 0, x + 0.51, 0.06, x + 0.60, 0.17)]
def wide(k, st, x): return at(k, st, x)


@letter(0xD86)
def aa(k): return a_(k) + aa_(k, 1.11 + k.a + 0.02)


@letter(0xD87)
def ae(k): return a_(k) + ae_(k, 1.28 + 0.0014 * k.up)


@letter(0xD88)
def aae(k): return a_(k) + aae_(k, 1.28 + 0.0014 * k.up)


@letter(0xD89)
def i(k):
    d = 0.0004 * k.up; s = k.pen(0.78, 0.52).c(0.71, 0.46, 0.64, 0.43 - d, 0.57, 0.43 - d).c(0.46, 0.43 - d, 0.40, 0.49, 0.40, 0.575).c(0.40, 0.675, 0.48, 0.73, 0.59, 0.73).c(0.73, 0.73, 0.81, 0.64, 0.81, 0.50).c(0.81, 0.27, 0.66, 0.15 - 2 * d, 0.44, 0.15 - 2 * d).c(0.16, 0.15 - 2 * d, 0, 0.30, 0, 0.56).c(0, 0.82, 0.22, 1, 0.60, 1).c(0.99, 1, 1.22, 0.79, 1.22, 0.49).c(1.22, 0.17, 1.02, -0.03 - 2 * d, 0.72, -0.03 - 2 * d)
    return thin(k, [s, k.pen(0.90, -0.01 - 2 * d).c(0.96, -0.08, 0.97, -0.13, 0.97, -0.20).c(0.97, -0.36, 0.84, -0.43, 0.61, -0.43).c(0.38, -0.43, 0.26, -0.35, 0.26, -0.16)], 0.0012), dict(floor=-0.45)


def ra_(k, x1=1.12, y1=1.36): return [k.pen(0.35, 0.86).c(0.43, 0.905, 0.51, 0.925, 0.60, 0.925).c(0.89, 0.925, 1.03, 0.74, 1.03, 0.46).c(1.03, 0.17, 0.85, 0, 0.51, 0).c(0.17, 0, 0, 0.18, 0, 0.46).c(0, 0.73, 0.15, 0.87, 0.46, 1.0).c(0.70, 1.10, 0.90, 1.21, x1, y1)]


@letter(0xD8A)
def ii(k): r = 0.145 + 0.0004 * k.up; return ra_(k, 0.96, 1.40) + thin(k, [k.ring(0.32 - 0.0022 * k.up, 1.33 + 0.0004 * k.up, r, r), k.ring(1.12 + 0.0024 * k.up, 1.09 - 0.0004 * k.up, r, r)], 0.0040), dict(lift=0)


def u_(k): return left(k, neck(k, 0.55, 1.08), 0, 0.56) if 0 else neck(k, 0.55, 1.08).l(0.80, k.v).c(0.30, k.v, 0, 0.56, 0, 0.15).c(0, -0.18, 0.24, -0.38, 0.60, -0.38).c(0.95, -0.38, 1.17, -0.20, 1.17, 0.08)


@letter(0xD8B)
def u(k): return [u_(k)], dict(cx=0.6)


@letter(0xD8C)
def uu(k): return [u_(k)] + gaya_(k, 1.17 + k.a), dict(cx=0.6)


def sa_(k, omega=False):
    """sa, and gha, which has a small arch between its two feet."""
    t = 0.63; r = t + k.a; m0 = 0.38; w = r + 0.52; xm = (t + r) / 2; m1 = 2 * xm - m0
    if omega:
        return [bar(k, 0.17, t), under_bar(k, 0.08, m0 + 0.06).c(m0 + 0.12, 0, m0 + 0.18, 0.01, m0 + 0.22, 0.03), right_brow(k, r, w, m1 - 0.06).c(m1 - 0.12, 0, m1 - 0.18, 0.01, m1 - 0.22, 0.03)] + small_arch(k, xm)
    return [bar(k, 0.17, t), cup_in(under_bar(k, 0.08, m0), m0, xm), cup_in(right_brow(k, r, w, m1), m1, xm)]


def small_arch(k, x): d = 0.0004 * k.up; return thin(k, [k.pen(x - 0.10, 0.025).c(x - 0.19, 0.06, x - 0.23, 0.11, x - 0.23, 0.18).c(x - 0.23, 0.28 + d, x - 0.14, 0.335 + d, x, 0.335 + d).c(x + 0.14, 0.335 + d, x + 0.23, 0.28 + d, x + 0.23, 0.18).c(x + 0.23, 0.11, x + 0.19, 0.06, x + 0.10, 0.025)], 0.0020)


@letter(0xD8D)
def r1(k): return sa_(k) + ru_(k, 1.36 + k.a + 0.0012 * k.up)


@letter(0xD8E)
def r2(k): x = 1.36 + k.a + 0.0012 * k.up; return sa_(k) + ru_(k, x) + ru_(k, x + 0.60 + k.a)


def l1_(k):
    g = 0.27 + 0.0008 * k.up; t = 0.61; r = t + k.a; w = r + 0.61; st = [left(k, neck(k, 0.09, t), 0, (w) / 2), right_brow(k, r, w, w / 2, w - 0.09)]; W = w + 2 * g
    return at(k, st, g) + [hook_arc(k, 0, g + 0.33), k.pen(W - 0.10, 0.13).c(W - 0.03, 0.25, W, 0.37, W, 0.50).c(W, 0.80, W - 0.22, 1, W - g - 0.33, 1)]


@letter(0xD8F)
def l1(k): return l1_(k)


@letter(0xD90)
def l2(k): return l1_(k) + gaya_(k, 1.43 + 2 * (0.27 + 0.0008 * k.up) + 2 * k.a)


def e_(k, x1=1.32): return [bar(k, 0.22, 0.67), leaf(k, under_bar(k, 0.10, 0.62), 0.62, x1, 0.10)]


@letter(0xD91)
def e(k): return e_(k), dict(xs=1.18, down=0.16)


def flag(k, x, y):
    """The sign for "no vowel": a short mast with a loop like a small flag."""
    return [k.pen(x, y).l(x, y + 0.40).c(x, y + 0.52, x - 0.03, y + 0.59, x - 0.13, y + 0.63), k.pen(x, y + 0.43).c(x, y + 0.56, x + 0.07, y + 0.63, x + 0.17, y + 0.63).c(x + 0.27, y + 0.63, x + 0.33, y + 0.57, x + 0.33, y + 0.47).c(x + 0.33, y + 0.36, x + 0.26, y + 0.31, x + 0.15, y + 0.31).c(x + 0.09, y + 0.31, x + 0.05, y + 0.32, x, y + 0.34)]


@letter(0xD92)
def ee(k): return e_(k) + thin(k, flag(k, 1.20, 1.10))


def kombu(k, x=0.0): return [spiral(k, x).c(x, 0.78, x + 0.22, 1, x + 0.60, 1).c(x + 0.75, 1, x + 0.88, 0.975, x + 1.0, 0.92)]


@letter(0xD93)
def ai(k): return kombu(k) + at(k, e_(k), 1.02 + 0.8 * k.a)


def o_(k, end=""): xm = 0.70 + 0.0010 * k.up; x1 = 2 * xm; y = 0.24 - 0.0014 * k.up; return thin(k, [cup_in(ma_left(k, 0.37), 0.37, xm, y), tall(k, cup_out(k, xm, x1 - 0.36, y), x1 - 0.36, x1, end)], 0.0024)


@letter(0xD94)
def o(k): return o_(k), dict(xs=0.80, down=0.30)


@letter(0xD95)
def oo(k): return o_(k, "no") + [hood(k, 0.24, 1.18)]


@letter(0xD96)
def au(k): return o_(k) + gaya_(k, 1.40 + 0.0012 * k.up + k.a)


# ---------------------------------------------------------------- consonants
OPEN = "කගඟතභශ"                                            # letters whose last arch ends free at the foot: the sign u hangs from there
SWEEP = {}


def sweep(u):
    """A tall letter: itself, and the same with i, ii and "no vowel" in its sweep."""
    def deco(fn):
        n = f"uni{u:04X}"; SWEEP[n] = fn; add(n, u, lambda k: (fn(k, ""), dict(xs=hg.span(fn(k, ""))[1] / k.q - 0.42, down=0.30)))
        for e_ in ("i", "ii"): add(f"{n}_{e_}", None, lambda k, e_=e_: fn(k, e_))
        add(f"{n}_no", None, lambda k: (lambda st: st + [hood(k, hg.span(st)[1] / k.q - 1.10, hg.span(st)[1] / k.q - 0.20)])(fn(k, "no")))
        return fn
    return deco


@letter(0xD9A)
def ka(k): d = 0.0010 * k.up; return ka_top(k) + [slant(k, 1.66 + d, 1.24 + d)] + ka_body(k), dict(bx=1.27 + d, cx=0.85, xs=1.20)


@sweep(0xD9B)
def kha(k, end):
    d = 0.0004 * k.up; x1 = 1.40; loop = k.pen(0.13, 0.12).c(0.21, 0.24, 0.31, 0.315 + d, 0.42, 0.315 + d).c(0.53, 0.315 + d, 0.60, 0.25, 0.60, 0.16).c(0.60, 0.055, 0.51, 0, 0.36, 0).c(0.13, 0, 0, 0.15, 0, 0.42).c(0, 0.71, 0.18, 0.90, 0.51, 0.90).c(0.80, 0.90, 0.95, 0.74, 0.95, 0.52).c(0.95, 0.31, 0.86, 0.14, 0.77, -0.02)
    return [loop, tall(k, k.pen(0.89, 0.17).c(0.90, 0.05, 0.96, 0, 1.05, 0), 1.05, x1, end)]


@letter(0xD9C)
def ga(k): d = 0.0012 * k.up; return [link(k, cap(k, 0.48, 1.0, 0, 0.50), 0.50, 0.92), arch(k, 0.61, 1.45 + d, 0.90 + d)], dict(bx=0.96 + d, cx=0.72, xs=1.06)


@letter(0xD9D)
def gha(k): return sa_(k, True)


@sweep(0xD9E)
def nga(k, end):
    d = 0.0005 * k.up; s = k.pen(0.35, 0.93).c(0.40, 0.80, 0.35, 0.655 - d, 0.20, 0.655 - d).c(0.07, 0.655 - d, 0, 0.73, 0, 0.82).c(0, 0.94, 0.14, 1, 0.42, 1).c(0.70, 1, 0.80, 0.92, 0.80, 0.80).c(0.80, 0.66, 0.64, 0.62, 0.46, 0.565).c(0.22, 0.49, 0.10, 0.42, 0.10, 0.27).c(0.10, 0.09, 0.22, 0, 0.42, 0)
    return [cup_in(s, 0.42, 0.77), tall(k, cup_out(k, 0.77, 1.11), 1.11, 1.47, end, 0.16)]


def nasal(k, st, x=None):
    """The arc that marks the nasal letters, with the letter st standing in it."""
    return [hook_arc(k, 0, 0.66)] + at(k, st, 0.27 + 0.0010 * k.up)


@letter(0xD9F)
def nga2(k):
    x = 0.27 + 0.0010 * k.up; d = 0.0012 * k.up; s = k.pen(x + 0.60, 0.90).c(x + 0.24, 0.90, x, 0.74, x, 0.42).c(x, 0.15, x + 0.20, 0, x + 0.45, 0)
    return [hook_arc(k, 0, 0.50).c(0.66, 1, 0.78, 0.96, x + 0.60, 0.90), link(k, s, x + 0.45, x + 0.90), arch(k, x + 0.59, x + 1.45 + d, x + 0.90 + d)], dict(bx=x + 0.96 + d, cx=x + 0.7, xs=x + 1.06)


@sweep(0xDA0)
def ca(k, end): return [bar(k, 0.27, 0.73), tall(k, under_bar(k, 0.07, 0.60), 0.60, 1.33, end)]


def pa_left(k, m=0.61, tip=0.09, t=0.565): return left(k, neck(k, tip, t), 0, m)


def cha_(k, small):
    """cha and ja: pa, whose right brow is a loop with a tail that rises to the right."""
    r = 0.565 + k.a; w = r + 0.565; v = k.v; right = k.pen(r, v).l(w - 0.42, v) if 0 else None
    side = k.pen(w / 2, 0).c(w - 0.27, 0, w, 0.13, w, 0.37).c(w, v - 0.09, w - 0.17, v, w - 0.42, v).l(r + 0.06, v).c(r + 0.02, v, r, v + 0.02, r, v + 0.06).l(r, 0.80).c(r, 0.93, r + 0.09, 1, r + 0.23, 1)
    y = v + 0.045 if small else 0.42 - 0.0022 * k.up; e = w - 0.06
    if small:
        loop = side.c(r + 0.38, 1, e, 0.96, e, 0.885).c(e, 0.80, e - 0.08, y, e - 0.17, y).c(e - 0.27, y, e - 0.33, 0.82, e - 0.33, 0.92).c(e - 0.33, 1.10, e - 0.20, 1.27, e + 0.02, 1.37)
    else:
        loop = side.c(r + 0.41, 1, e, 0.90, e, 0.74).c(e, 0.54, e - 0.08, y, e - 0.24, y).c(e - 0.39, y, r - 0.0, 0.52, r - 0.0, 0.70).c(r - 0.0, 1.02, e - 0.24, 1.26, e + 0.02, 1.37)
    return [pa_left(k, w / 2), loop]


@letter(0xDA1)
def cha(k): return thin(k, cha_(k, False), 0.0030), dict(xs=0.80, down=0.0, cx=0.62, round=(-0.61, -0.10))


@letter(0xDA2)
def ja(k): return thin(k, cha_(k, True), 0.0030), dict(xs=0.80, cx=0.62, round=(-0.61, -0.10))


@sweep(0xDA3)
def jha(k, end):
    x = 1.17; xm = x + 0.60; return ka_top(k) + [k.pen(0.03, 0.33).c(0.30, 0.68, 0.60, 1, 1.05, 1).c(1.30, 1, 1.46, 0.92, 1.58, 0.80)] + ka_body(k, x) + [cup_in(k.pen(1.58, 0.80).c(1.32, 0.78, x, 0.62, x, 0.38).c(x, 0.13, x + 0.12, 0, x + 0.31, 0), x + 0.31, xm), tall(k, cup_out(k, xm, xm + 0.31), xm + 0.31, xm + 0.62, end, x + 0.02)]


@letter(0xDA4)
def nya(k):
    x = 0.25 + 0.0008 * k.up; y = x + 1.17
    return thin(k, [hook_arc(k, 0, 0.44)] + at(k, ka_top(k) + [k.pen(0.03, 0.33).c(0.30, 0.68, 0.60, 1, 1.05, 1).c(1.24, 1, 1.38, 0.97, 1.50, 0.925)] + ka_body(k), x) + [da_body(k, y, 0.29, 0.79), tail(k, y + 0.78)], 0.0012), dict(bx=y + 0.83, xs=y + 0.50, floor=-0.5)


@letter(0xDA5)
def gnya(k):
    x = 0.27 + 0.0010 * k.up; s = k.pen(x + 0.60, 0.90).c(x + 0.24, 0.90, x, 0.74, x, 0.42).c(x, 0.15, x + 0.20, 0, x + 0.45, 0); y = x + 0.90; m = x + 1.05
    return [hook_arc(k, 0, 0.50).c(0.66, 1, 0.78, 0.96, x + 0.60, 0.90), link(k, s, x + 0.45, y), k.pen(x + 0.59, 0.50).c(x + 0.64, 0.80, m - 0.20, 1, m + 0.05, 1).c(m + 0.14, 1, m + 0.20, 0.995, m + 0.26, 0.985), da_body(k, y, 0.29, 0.79), tail(k, y + 0.78)], dict(bx=y + 0.83, xs=y + 0.50, floor=-0.5)


@letter(0xDA6)
def nja(k): x = 0.27 + 0.0010 * k.up; return thin(k, [hook_arc(k, 0, 0.60)] + at(k, cha_(k, True), x), 0.0012), dict(xs=0.80 + x, cx=0.62 + x)


@sweep(0xDA7)
def tta(k, end): return [tall(k, cap(k, 0.68, 0.78, 0, 0.58), 0.58, 1.27, end)]


@letter(0xDA8)
def ttha(k): return [cup_in(cap(k, 0.69, 0.78, 0, 0.36), 0.36, 0.68), leaf(k, cup_out(k, 0.68, 1.0), 1.0, 1.37)], dict(xs=1.22, down=0.16)


@sweep(0xDA9)
def dda(k, end): return [bar(k, 0.17, 0.66), cup_in(under_bar(k, 0.05, 0.38), 0.38, 0.72), tall(k, cup_out(k, 0.72, 1.05), 1.05, 1.40, end)]


@letter(0xDAA)
def ddha(k): return [bar(k, 0.17, 0.66), cup_in(under_bar(k, 0.05, 0.38), 0.38, 0.72), leaf(k, cup_out(k, 0.72, 1.05), 1.05, 1.41)], dict(xs=1.26, down=0.16)


@letter(0xDAB)
def nna(k):
    d = 0.0005 * k.up; s = k.pen(0.17, 0.24).c(0.36, 0.07, 0.51, 0, 0.73, 0).c(1.10, 0, 1.30, 0.21, 1.30, 0.53).c(1.30, 0.83, 1.08, 1, 0.74, 1).c(0.45, 1, 0.27, 0.86, 0.27, 0.64).c(0.27, 0.42, 0.45, 0.27 - d, 0.71, 0.27 - d).c(0.89, 0.27 - d, 0.99, 0.35, 0.99, 0.48).c(0.99, 0.60, 0.90, 0.665, 0.77, 0.665).c(0.63, 0.665, 0.56, 0.57, 0.59, 0.43).c(0.61, 0.35, 0.65, 0.30, 0.71, 0.27 - d)
    return thin(k, [s, k.pen(0.02, 0.15).l(1.42, 1.38), k.pen(1.265, 0.70).c(1.31, 0.83, 1.37, 0.885, 1.46, 0.885).c(1.57, 0.885, 1.63, 0.78, 1.63, 0.60), k.pen(1.63, 0.60).c(1.63, 0.80, 1.72, 0.925, 1.86, 0.925).c(2.05, 0.925, 2.14, 0.72, 2.14, 0.47).c(2.14, 0.17, 2.01, 0, 1.80, 0).c(1.65, 0, 1.55, 0.07, 1.48, 0.20)], 0.0028), dict(xs=1.84, bx=2.06, cx=1.1, round=(-0.61, -0.20))


@sweep(0xDAC)
def ndda(k, end):
    x = 0.26 + 0.0010 * k.up; return [hook_arc(k, 0, 0.62), at(k, [bar(k, 0.17, 0.66, 0.02)], x)[0]] + [cup_in(under_bar(k, x + 0.02, x + 0.37), x + 0.37, x + 0.71), tall(k, cup_out(k, x + 0.71, x + 1.04), x + 1.04, x + 1.39, end, x + 0.05)]


def ta_loop(k, x1=1.12): return inner(k, x1, 0.67).c(0.40, 0, 0.25, 0.12, 0.25, 0.44)


@letter(0xDAD)
def ta(k): d = 0.0010 * k.up; return ka_top(k) + [slant(k, 1.60 + d, 1.12 + d, 1.05), ta_loop(k)], dict(bx=1.16 + d, cx=0.83, xs=1.18)


@letter(0xDAE)
def tha(k): return [leaf(k, cap(k, 0.68, 0.78, 0, 0.58), 0.58, 1.28)], dict(xs=1.13, down=0.16, round=(0.09, -0.21))


@letter(0xDAF)
def da(k): return [da_body(k), tail(k, 0.84)], dict(bx=0.87, xs=0.64, cx=0.52)


@letter(None, "uni0DAF.short")
def da2(k): return [da_body(k).l(0.94, 0.09) if 0 else da_body(k)], dict(bx=0.94, xs=0.64, cx=0.52)


@sweep(0xDB0)
def dha(k, end): return [cup_in(cap(k, 0.69, 0.78, 0, 0.36), 0.36, 0.68), tall(k, cup_out(k, 0.68, 1.0), 1.0, 1.36, end)]


def na_(k, end=None):
    """na: the left hook, a stroke that rises from the lower left into the big arch, and a bowl that runs back to its start."""
    big = k.pen(0.045, 0.40).c(0.30, 0.38, 0.47, 0.47, 0.53, 0.64).c(0.61, 0.87, 0.79, 1, 1.05, 1); v = k.v
    return [k.pen(0.16, 0.72).c(0.10, 0.88, 0.17, 0.975, 0.32, 0.975).c(0.46, 0.975, 0.53, 0.87, 0.545, 0.70), big, k.pen(0.50, 0.675).c(0.57, v, 0.63, v, 0.72, v).c(0.96, v, 1.12, 0.59, 1.12, 0.36).c(1.12, 0.13, 0.95, 0, 0.66, 0).c(0.32, 0, 0.10, 0.15, 0.045, 0.40)]


def na_right(k, s, x1, foot): foot += FOOT + 0.0006 * k.up; return s.c(1.05 + 0.56 * (x1 - 1.05), 1, x1, 0.80, x1, 0.50).c(x1, 0.20, x1 - 0.17, 0, foot + 0.12, 0).c(foot + 0.08, 0, foot + 0.04, 0.003, foot, 0.012)


@letter(0xDB1)
def na(k): d = 0.0012 * k.up; a_, b_, c_ = na_(k); return [a_, na_right(k, b_, 1.62 + d, 1.14 + d), c_], dict(bx=1.48 + d, cx=0.85, xs=1.18)


@letter(0xDB3)
def nda2(k): return nasal(k, [da_body(k), tail(k, 0.84)]), dict(bx=1.14 + 0.0010 * k.up, xs=0.91, cx=0.79)


@letter(None, "uni0DB3.short")
def nda3(k): return nasal(k, [da_body(k)]), dict(bx=1.21 + 0.0010 * k.up, xs=0.91, cx=0.79)


@letter(0xDB4)
def pa(k): r = 0.565 + k.a; w = r + 0.565; return [pa_left(k, w / 2), right_brow(k, r, w, w / 2, w - 0.09)], dict(xs=r + 0.24, cx=w / 2)


@letter(0xDB5)
def pha(k): return [leaf(k, left(k, neck(k, 0.17, 0.66), 0, 0.60), 0.60, 1.32, 0.10)], dict(xs=1.16, down=0.16, round=(0.09, -0.12))


@sweep(0xDB6)
def ba(k, end):
    d = 0.0004 * k.up; s = k.pen(0.13, 0.12).c(0.21, 0.24, 0.31, 0.315 + d, 0.42, 0.315 + d).c(0.53, 0.315 + d, 0.60, 0.25, 0.60, 0.16).c(0.60, 0.055, 0.51, 0, 0.36, 0).c(0.13, 0, 0, 0.15, 0, 0.42).c(0, 0.71, 0.18, 0.90, 0.50, 0.90).c(0.77, 0.90, 0.92, 0.78, 0.92, 0.61).c(0.92, 0.43, 0.80, 0.33, 0.80, 0.17).c(0.80, 0.05, 0.88, 0, 0.99, 0)
    return [tall(k, s, 0.99, 1.42, end)]


@letter(0xDB7)
def bha(k): d = 0.0012 * k.up; return [bar(k, 0.15, 0.61), link(k, under_bar(k, 0.09, 0.54), 0.54, 1.06 + d), arch(k, 0.75 + d, 1.59 + 2 * d, 1.04 + 2 * d)], dict(bx=1.06 + d, cx=0.8, xs=1.16)


@sweep(0xDB8)
def ma(k, end): return thin(k, [tall(k, ma_left(k, 0.68), 0.68, 1.38 + 0.0006 * k.up, end)], 0.0024)


@sweep(0xDB9)
def mba(k, end):
    x1 = 1.44 + 0.0006 * k.up; return thin(k, [ma_left(k, 0.48).c(0.53, 0, 0.58, 0.01, 0.62, 0.025)] + at(k, small_arch(k, 0.72), 0, 0, 1, 0.84 - 0.0048 * k.up) + [tall(k, k.pen(0.82, 0.025).c(0.86, 0.01, 0.91, 0, 0.96, 0), 0.96, x1, end)], 0.0040)


def ya_(k): r = 0.55 + 0.7 * k.a; w = r + 0.56; xm = 0.64 + 0.0004 * k.up; return [cup_in(cap(k, 0.55, 0.78, 0, 0.35), 0.35, xm), cup_in(right_brow(k, r, w, w - 0.35), w - 0.35, xm)], dict(xs=r + 0.24, cx=w / 2)


@letter(0xDBA)
def ya(k): return ya_(k)


@letter(0xDBB)
def ra(k): return ra_(k), dict(xs=0.40, cx=0.5, round=(-0.61, -0.10))


@letter(0xDBD)
def la(k):
    d = 0.0004 * k.up; return [k.pen(1.36, 0.22 - 0.0022 * k.up).c(1.36, -0.16, 1.12, -0.37, 0.70, -0.37).c(0.26, -0.37, 0, -0.10, 0, 0.29).c(0, 0.71, 0.30, 1, 0.76, 1).c(1.14, 1, 1.35, 0.85, 1.35, 0.62).c(1.35, 0.44, 1.19, 0.345 - d, 0.99, 0.345 - d).c(0.79, 0.345 - d, 0.69, 0.46, 0.69, 0.66), k.pen(0.42, 0.665).l(1.04, 0.665)], dict(xs=1.0, bx=1.28, cx=0.68, floor=-0.39)


@letter(None, "uni0DBD.short")
def la2(k):
    d = 0.0004 * k.up; return [k.pen(1.24, 0.17).c(1.10, 0.06, 0.92, 0, 0.74, 0).c(0.26, 0, 0, 0.17, 0, 0.48).c(0, 0.80, 0.30, 1, 0.74, 1).c(1.10, 1, 1.30, 0.87, 1.30, 0.67).c(1.30, 0.50, 1.15, 0.405 - d, 0.96, 0.405 - d).c(0.77, 0.405 - d, 0.67, 0.50, 0.67, 0.68), k.pen(0.40, 0.685).l(1.00, 0.685)], dict(xs=1.0, bx=1.24, cx=0.66)


@sweep(0xDC0)
def va(k, end): return [tall(k, left(k, neck(k, 0.24, 0.72), 0, 0.60), 0.60, 1.32, end)]


@letter(0xDC1)
def sha(k):
    u = 0.0022 * k.up; m = 1.08 + u / 2; x1 = 1.50 + u; big = k.pen(0.61, 0.50).c(0.66, 0.80, m - 0.24, 1, m, 1).c(m + 0.56 * (x1 - m), 1, x1, 0.82, x1, 0.55).c(x1, 0.29, x1 - 0.18, 0.10, 1.10 + u, -0.015)
    return [link(k, cap(k, 0.48, 1.0, 0, 0.50), 0.50, 0.92), big, k.pen(1.10 + u, -0.015).c(1.18 + u, 0.09, 1.10 + u, 0.20, 1.10 + u, 0.31).c(1.10 + u, 0.44, 1.18 + u, 0.505, 1.28 + u, 0.505).c(1.36 + u, 0.505, 1.42 + u, 0.47, 1.47 + u, 0.40)], dict(bx=1.16, cx=0.75, xs=1.08)


@letter(0xDC2)
def ssa(k):
    r = 0.565 + k.a; w = r + 0.565; v = k.v; e = w - 0.05; d = -0.0006 * k.up; outer = k.pen(w / 2, 0).c(w - 0.27, 0, w, 0.13, w, 0.37).c(w, v - 0.09, w - 0.17, v, w - 0.42, v).l(r + 0.06, v).c(r + 0.02, v, r, v + 0.02, r, v + 0.06).l(r, 0.80).c(r, 0.93, r + 0.09, 1, r + 0.23, 1)
    return thin(k, [pa_left(k, w / 2), outer.c(r + 0.41, 1, e, 0.93, e, 0.80).c(e, 0.60, w - 0.38, 0.475, w / 2 + 0.06, 0.475).c(0.48, 0.475, 0.36, 0.43, 0.36, 0.35 - d).c(0.36, 0.26 - d, 0.47, 0.225 - d, w / 2, 0.225 - d).c(w - 0.47, 0.225 - d, w - 0.36, 0.265 - d, w - 0.36, 0.345 - d).c(w - 0.36, 0.40, w - 0.38, 0.43, w - 0.43, 0.475)], 0.0046), dict(xs=r + 0.24, cx=w / 2)


@letter(0xDC3)
def sa(k): r = 0.63 + k.a; return sa_(k), dict(xs=r + 0.24)


@letter(0xDC4)
def ha(k): d = 0.0012 * k.up; return [link(k, pa_left(k, 0.52, 0.05, 0.55), 0.52, 1.00 + d), arch(k, 0.70 + d, 1.55 + d, 0.99 + d)], dict(bx=1.46 + d, cx=0.78, xs=1.15)


@letter(0xDC5)
def lla(k):
    v = k.v; big = k.pen(0.74, 0.86).c(0.74, 0.95, 0.82, 1, 0.93, 1).c(1.12, 1, 1.23, 0.92, 1.23, 0.80).l(1.23, v + 0.06).c(1.23, v + 0.02, 1.21, v, 1.17, v).l(0.92, v).c(0.36, v, 0, 0.52, 0, 0.13).c(0, -0.20, 0.25, -0.40, 0.66, -0.40).c(1.05, -0.40, 1.27, -0.22, 1.27, 0.06)
    return thin(k, [big, k.pen(0.74, 0.86).c(0.74, 0.95, 0.67, 1, 0.56, 1).c(0.38, 1, 0.29, 0.88, 0.29, 0.68).c(0.29, 0.35, 0.46, 0.17, 0.75, 0.17).c(1.02, 0.17, 1.17, 0.27, 1.21, 0.47 - 0.0014 * k.up)], 0.0030), dict(xs=0.98, bx=1.2, cx=0.65, floor=-0.42)


@letter(0xDC6)
def fa(k):
    x = 0.70; f = lambda t: 2 * x - t; return [k.pen(0.50, 0.012).c(0.44, 0, 0.40, 0, 0.36, 0).c(0.13, 0, 0, 0.22, 0, 0.52).c(0, 0.82, 0.16, 1, 0.38, 1).c(0.57, 1, x, 0.88, x, 0.62), k.pen(x, 0.62).c(x, 0.88, f(0.57), 1, f(0.38), 1).c(f(0.16), 1, f(0), 0.82, f(0), 0.52).c(f(0), 0.22, f(0.13), 0, f(0.36), 0).c(f(0.40), 0, f(0.44), 0, f(0.50), 0.012)], dict(xs=1.02, bx=1.28)


# ---------------------------------------------------------------- vowel signs and other signs
@letter(0xDCF)
def s_aa(k): return aa_(k), dict(xs=0.24)


@letter(0xDD0)
def s_ae(k): return ae_(k), close(k)


@letter(0xDD1)
def s_aae(k): return aae_(k), close(k)


@letter(None, "uni0DD0.high")
def s_ae2(k): return [line(k, (0, 1.24), (0.47, 1.24), (0.40, 1.10), r=0.05).c(0.20, 0.76, 0.08, 0.52, 0.08, 0.26).c(0.08, 0.09, 0.17, 0, 0.33, 0).c(0.41, 0, 0.47, 0.01, 0.53, 0.035)], dict(lx=0.05 - 0.0028 * k.up)


@letter(None, "uni0DD1.high")
def s_aae2(k): return [line(k, (0, 1.24), (0.47, 1.24), (0.08, 0.86), (0.47, 0.86), (0.38, 0.72), r=0.05).c(0.19, 0.52, 0.08, 0.38, 0.08, 0.22).c(0.08, 0.08, 0.17, 0, 0.33, 0).c(0.41, 0, 0.47, 0.01, 0.53, 0.035)], dict(lx=0.05 - 0.0028 * k.up)


@letter(0xDD8)
def s_r(k): return ru_(k)


@letter(0xDF2)
def s_rr(k): return ru_(k) + ru_(k, 0.60 + k.a)


@letter(0xDDF)
def s_l(k): return gaya_(k)


@letter(0xDF3)
def s_ll(k): return gaya_(k) + gaya_(k, 0.83 + k.a)


@letter(0xDD9)
def s_e(k): return kombu(k)


@letter(0xDDB)
def s_ai(k): return kombu(k) + kombu(k, 1.0 + k.a)


@letter(0xDDA)
def s_ee(k): return kombu(k) + thin(k, flag(k, 0.80, 1.06))


@letter(0xDDC)
def s_o(k): return kombu(k) + aa_(k, 1.0 + 1.5 * k.a)


@letter(0xDDD)
def s_oo(k): return kombu(k) + aa_(k, 1.0 + 1.5 * k.a) + thin(k, flag(k, 1.24 + 1.5 * k.a, 1.06))


@letter(0xDDE)
def s_au(k): return kombu(k) + gaya_(k, 1.0 + 1.5 * k.a)


@letter(0xD82)
def anusvara(k): return [k.ring(0.32, 0.50, 0.32, 0.32)]


@letter(0xD83)
def visarga(k): u = 0.0008 * k.up; return [k.ring(0.21, 0.80 + u, 0.21, 0.20), k.ring(0.21, 0.20 - u / 2, 0.21, 0.20)]


mark(0xD81, "high")(lambda k: [k.pen(-0.27, 0.36).c(-0.27, 0.12, -0.16, 0, 0, 0).c(0.16, 0, 0.25, 0.12, 0.25, 0.44), k.spot(0, 0.36, 0.95)])
mark(0xDCA, "top")(lambda k: flag(k, 0, 1.0))
def i_arc(k): return k.pen(-0.45, 0).c(-0.50, 0.24, -0.34, 0.37, 0, 0.37)
mark(0xDD2, "high")(lambda k: [i_arc(k).c(0.34, 0.37, 0.50, 0.24, 0.45, 0)])
mark(0xDD3, "high")(lambda k: [i_arc(k).c(0.30, 0.37, 0.49, 0.30, 0.49, 0.14).c(0.49, 0.03, 0.40, -0.04, 0.29, -0.04).c(0.18, -0.04, 0.11, 0.03, 0.11, 0.13).c(0.11, 0.21, 0.15, 0.27, 0.21, 0.32)])
def i_slash(k): return k.pen(-0.88, -0.10).c(-1.02, 0.02, -1.02, 0.16, -0.90, 0.25).c(-0.80, 0.33, -0.66, 0.36, -0.52, 0.36)
mark(None, "high", "uni0DD2.slash")(lambda k: [i_slash(k).c(-0.34, 0.36, -0.24, 0.28, -0.24, 0.14)])
mark(None, "high", "uni0DD3.slash")(lambda k: thin(k, [i_slash(k).c(-0.30, 0.36, -0.17, 0.32, -0.17, 0.20).c(-0.17, 0.11, -0.25, 0.06, -0.35, 0.06).c(-0.45, 0.06, -0.52, 0.12, -0.52, 0.20).c(-0.52, 0.27, -0.49, 0.32, -0.44, 0.355)], 0.0030))
def i_leaf(k): return k.pen(-0.28 - 0.0012 * k.up, -0.235).c(-0.40, -0.21, -0.48, -0.14, -0.48, -0.02).c(-0.48, 0.18, -0.26, 0.27, 0.06, 0.27)
mark(None, "high", "uni0DD2.leaf")(lambda k: [i_leaf(k).c(0.44, 0.27, 0.65, 0.17, 0.60, -0.10)])
mark(None, "high", "uni0DD3.leaf")(lambda k: thin(k, [i_leaf(k).c(0.44, 0.27, 0.67, 0.24, 0.67, 0.09).c(0.67, -0.01, 0.60, -0.06, 0.50, -0.06).c(0.40, -0.06, 0.34, -0.01, 0.34, 0.06).c(0.34, 0.13, 0.37, 0.18, 0.42, 0.235)], 0.0030))
mark(0xDD4, "bot")(lambda k: [line(k, (0, 0.25), (0, LOW), (-0.80, LOW)).c(-0.93, LOW, -1.0, LOW + 0.07, -1.0, LOW + 0.17).c(-1.0, LOW + 0.24, -0.97, LOW + 0.29, -0.92, LOW + 0.33)])
mark(None, "bot", "uni0DD4.small")(lambda k: moved([line(k, (0, 0.09), (0, LOW), (-0.80, LOW)).c(-0.93, LOW, -1.0, LOW + 0.07, -1.0, LOW + 0.17).c(-1.0, LOW + 0.24, -0.97, LOW + 0.29, -0.92, LOW + 0.33)], 0.94))
mark(None, "bot", "uni0DD4.flat")(lambda k: moved([line(k, (0, 0.17), (0, LOW), (-0.80, LOW)).c(-0.93, LOW, -1.0, LOW + 0.07, -1.0, LOW + 0.17).c(-1.0, LOW + 0.24, -0.97, LOW + 0.29, -0.92, LOW + 0.33)], 1.08))
mark(0xDD6, "bot")(lambda k: [k.pen(0, 0.25).l(0, LOW - 0.02), k.pen(0, LOW - 0.02).c(-0.15, LOW + 0.10, -0.26, LOW + 0.16, -0.39, LOW + 0.16).c(-0.57, LOW + 0.16, -0.66, LOW, -0.83, LOW).c(-0.94, LOW, -1.0, LOW + 0.07, -1.0, LOW + 0.17).c(-1.0, LOW + 0.24, -0.97, LOW + 0.29, -0.92, LOW + 0.33)])
mark(None, "bot", "uni0DD6.small")(lambda k: moved([k.pen(0, 0.09).l(0, LOW - 0.02), k.pen(0, LOW - 0.02).c(-0.15, LOW + 0.10, -0.26, LOW + 0.16, -0.39, LOW + 0.16).c(-0.57, LOW + 0.16, -0.66, LOW, -0.83, LOW).c(-0.94, LOW, -1.0, LOW + 0.07, -1.0, LOW + 0.17).c(-1.0, LOW + 0.24, -0.97, LOW + 0.29, -0.92, LOW + 0.33)], 0.94))
mark(None, "bot", "uni0DD6.flat")(lambda k: moved([k.pen(0, 0.17).l(0, LOW - 0.02), k.pen(0, LOW - 0.02).c(-0.15, LOW + 0.10, -0.26, LOW + 0.16, -0.39, LOW + 0.16).c(-0.57, LOW + 0.16, -0.66, LOW, -0.83, LOW).c(-0.94, LOW, -1.0, LOW + 0.07, -1.0, LOW + 0.17).c(-1.0, LOW + 0.24, -0.97, LOW + 0.29, -0.92, LOW + 0.33)], 1.08))
mark(None, "bot", "uni0DD4.hook")(lambda k: [k.pen(0, 0.02).c(-0.11, -0.06, -0.15, -0.15, -0.15, -0.23).c(-0.15, -0.38, -0.05, -0.46, 0.14, -0.46).c(0.33, -0.46, 0.44, -0.37, 0.45, -0.12)])
mark(None, "bot", "uni0DD6.hook")(lambda k: [line(k, (-0.02, 0.02), (0.18, -0.14), (0.04, -0.15), r=0.04).c(-0.09, -0.16, -0.16, -0.22, -0.16, -0.31).c(-0.16, -0.44, -0.05, -0.52, 0.14, -0.52).c(0.33, -0.52, 0.44, -0.42, 0.45, -0.17)])
def ra_low(k, x=0.0, z=-1.24, hi=1): return [(k.pen(x - 0.05, 0.20).c(x - 0.02, 0.08, x - 0.01, -0.02, x - 0.01, -0.14) if hi else k.pen(x - 0.07, 0.10).c(x - 0.03, 0.02, x - 0.01, -0.06, x - 0.01, -0.14)).c(x - 0.01, -0.36, x - 0.18, LOW, x + z / 2, LOW).c(x + z + 0.18, LOW, x + z, -0.36, x + z, -0.12)]
mark(None, "bot", "ra.low")(lambda k: ra_low(k))
mark(None, "bot", "ra.low.far")(lambda k: ra_low(k, 0.36, -1.40))
mark(None, "bot", "ra.low.flat")(lambda k: ra_low(k, 0, -1.24, 0))
mark(None, "bot", "ra.low.small")(lambda k: ra_low(k, 0, -0.96, 0))
mark(None, "top", "ra.top")(lambda k: moved([k.pen(0.24, 1.06).c(0.33, 1.13, 0.37, 1.22, 0.37, 1.32).c(0.37, 1.52, 0.20, 1.62, -0.08, 1.62).c(-0.36, 1.62, -0.54, 1.52, -0.54, 1.34).c(-0.54, 1.15, -0.38, 1.05, -0.14, 1.05).c(0.06, 1.05, 0.17, 1.12, 0.17, 1.23).c(0.17, 1.34, 0.07, 1.40, -0.07, 1.40).c(-0.20, 1.40, -0.26, 1.35, -0.26, 1.25)], width=0.92))


@letter(None, "ya.post")
def ya_post(k):
    w = 0.98 + 0.0006 * k.up; return [k.pen(0.03, 0.80).c(0, 0.93, 0.08, 1, 0.22, 1).c(0.36, 1, 0.43, 0.92, 0.43, 0.79).c(0.43, 0.52, 0.12, 0.28, 0.07, 0), right_brow(k, 0.43 + 0.8 * k.a, w, 0.62, w - 0.05).c(0.38, 0, 0.27, 0.15, 0.10, 0.12)], close(k)


# ---------------------------------------------------------------- numbers and punctuation
@letter(0xDF4)
def kunddaliya(k):
    ps = [(0.62, 0.42), (0.70, 0.06), (0.92, 0.66), (1.02, 0.18), (1.26, 0.78), (1.34, 0.22), (1.60, 0.72), (1.60, 0.16), (1.84, 0.52), (1.86, 0.06), (2.08, 0.30)]
    s = k.pen(0, 0.16).c(0.06, 0.04, 0.13, 0, 0.21, 0).c(0.38, 0, 0.47, 0.16, 0.555, 0.34); s = line(k, (0.555, 0.34), *ps[:-1], s=s, r=0.04)
    return thin(k, [s.l(2.03, 0.24).c(2.09, 0.31, 2.10, 0.24, 2.11, 0.16).c(2.13, 0.05, 2.19, 0, 2.28, 0).c(2.40, 0, 2.46, 0.06, 2.48, 0.18)], 0.0016)


def coil(k, m=0.62, x1=1.36):
    """The spiral that begins the digits 1, 2, 3 and 7."""
    return spiral(k).c(0, 0.79, 0.24, 1, m, 1)


def mast(k, x, foot=0.0, top=1.0): return k.stem(x, top, foot)


@letter(0xDE6)
def d0(k): return flag_big(k)


def flag_big(k): return [k.pen(0.13, 0).l(0.13, 0.66).c(0.13, 0.82, 0.10, 0.93, 0, 0.99), k.pen(0.13, 0.70).c(0.13, 0.90, 0.21, 1, 0.34, 1).c(0.47, 1, 0.55, 0.93, 0.55, 0.82).c(0.55, 0.70, 0.46, 0.64, 0.33, 0.64).c(0.25, 0.64, 0.19, 0.65, 0.13, 0.67)]


@letter(0xDE7)
def d1(k): return [coil(k).c(1.02, 1, 1.32, 0.62, 1.35, 0)]


def d2_(k, x=1.35): x2 = x + 0.0010 * k.up; return [coil(k).c(1.02, 1, x - 0.03, 0.62, x, 0), k.pen(x - 0.13, 0.50).c(x - 0.08, 0.80, x + 0.08, 1, x + 0.28, 1).c(x2 + 0.50, 1, x2 + 0.62, 0.80, x2 + 0.62, 0.50).c(x2 + 0.62, 0.20, x2 + 0.50, 0, x2 + 0.32, 0).c(x2 + 0.30, 0, x2 + 0.29, 0.003, x2 + 0.27, 0.01)]


@letter(0xDE8)
def d2(k): return d2_(k)


@letter(0xDE9)
def d3(k): return d2_(k) + aa_(k, 1.97 + k.a)


@letter(0xDEA)
def d4(k):
    r = 0.565 + k.a; w = r + 0.565; a_, b_ = cha_(k, True); v = k.v
    return thin(k, [left(k, k.pen(0.40 - 0.0022 * k.up, 0.80 - 0.0008 * k.up).c(0.34 - 0.0014 * k.up, 0.75, 0.27, 0.73, 0.20, 0.73).c(0.11, 0.73, 0.06, 0.78, 0.06, 0.85).c(0.06, 0.95, 0.15, 1, 0.28, 1).c(0.47, 1, 0.565, 0.93, 0.565, 0.80).l(0.565, v + 0.02).c(0.565, v - 0.02, 0.545, v - 0.04, 0.505, v - 0.04), 0, w / 2), b_], 0.0056)


@letter(0xDEB)
def d5(k): return thin(k, [k.pen(0.70 - 0.0022 * k.up, 0.81 - 0.0008 * k.up).c(0.65 - 0.0014 * k.up, 0.77, 0.59, 0.75, 0.52, 0.75).c(0.42, 0.75, 0.37, 0.79, 0.37, 0.86).c(0.37, 0.95, 0.46, 1, 0.59, 1).c(0.78, 1, 0.88, 0.93, 0.88, 0.80).l(0.88, k.v + 0.02).c(0.88, k.v - 0.02, 0.86, k.v - 0.04, 0.82, k.v - 0.04).c(0.20, k.v - 0.04, 0, 0.58, 0, 0.35).c(0, 0.12, 0.24, 0, 0.56, 0).c(0.71, 0, 0.82, 0.03, 0.94, 0.09), tail(k, 0.84)], 0.0050)


@letter(0xDEC)
def d6(k): return [k.pen(0.62, 0.05).c(0.54, 0.015, 0.46, 0, 0.38, 0).c(0.14, 0, 0, 0.14, 0, 0.38).c(0, 0.74, 0.30, 0.95, 0.74, 0.95).c(1.20, 0.95, 1.46, 0.70, 1.46, 0.32).c(1.46, 0.10, 1.34, 0, 1.18, 0).c(1.02, 0, 0.92, 0.11, 0.92, 0.28).c(0.92, 0.45, 1.03, 0.55, 1.20, 0.55).c(1.28, 0.55, 1.35, 0.54, 1.41, 0.51)]


@letter(0xDED)
def d7(k): return [line(k, (0, 1), (0.54, 1), (0.45, 0.85), r=0.05).c(0.23, 0.58, 0.10, 0.40, 0.10, 0.24).c(0.10, 0.08, 0.19, 0, 0.36, 0).c(0.45, 0, 0.52, 0.01, 0.58, 0.035)]


@letter(0xDEE)
def d8(k): return ra_(k)


@letter(0xDEF)
def d9(k): return thin(k, d2_(k) + at(k, [i_arc(k).c(0.30, 0.37, 0.49, 0.30, 0.49, 0.14).c(0.49, 0.03, 0.40, -0.04, 0.29, -0.04).c(0.18, -0.04, 0.11, 0.03, 0.11, 0.13).c(0.11, 0.21, 0.15, 0.27, 0.21, 0.32)], 1.12, 1.20), 0.0012)


def m3(k, x=0.0, y=1.0, w=1.45, h=1.0, foot=True):
    """Three small arches on one long left side, the start of several old numbers. Its right side ends at (x + w, 0.55)."""
    a_ = x + w * 0.40; b_ = x + w * 0.66; g = lambda t: y - (1 - t) * h; s = k.pen(x + w * 0.28, g(0.13)).c(x + w * 0.12, g(0.12), x, g(0.24), x, g(0.58)).c(x, g(0.86), x + w * 0.10, g(1), x + w * 0.22, g(1)).c(x + w * 0.33, g(1), a_, g(0.88), a_, g(0.62))
    return [s, k.pen(a_, g(0.62)).c(a_, g(0.88), a_ + w * 0.05, g(1), a_ + w * 0.13, g(1)).c(b_ - w * 0.05, g(1), b_, g(0.88), b_, g(0.62)), k.pen(b_, g(0.62)).c(b_, g(0.88), b_ + w * 0.06, g(1), b_ + w * 0.17, g(1)).c(x + w * 0.94, g(1), x + w, g(0.88), x + w, g(0.58))]


def rows(k, st, more): return st[:-1] + [more(st[-1])]


@letter(0x111E1)
def o1(k): return [coil(k).c(0.98, 1, 1.30, 0.62, 1.34, 0), mast(k, 1.34)]


@letter(0x111E2)
def o2(k): return [coil(k).c(1.20, 1, 1.14, 0, 1.62, 0).c(1.80, 0, 1.90, 0.10, 1.94, 0.28)]


def o3_(k): return [coil(k).c(0.98, 1, 1.30, 0.62, 1.34, 0)]
def wave(k, x): return [k.pen(x, 0.04).c(x - 0.10, 0.46, x, 0.72, x + 0.22, 0.72).c(x + 0.52, 0.72, x + 0.34, 0, x + 0.74, 0).c(x + 0.88, 0, x + 0.96, 0.07, x + 1.0, 0.20)]


@letter(0x111E3)
def o3(k): return o3_(k) + wave(k, 1.34)


@letter(0x111E4)
def o4(k): return rows(k, m3(k), lambda s: s.l(1.45, -0.33)) + [k.pen(1.45, -0.29).c(1.36, -0.32, 1.28, -0.33, 1.20, -0.33).c(0.98, -0.33, 0.84, -0.22, 0.84, -0.04).c(0.84, 0.16, 0.98, 0.27, 1.20, 0.27).c(1.30, 0.27, 1.38, 0.26, 1.45, 0.24)]


@letter(0x111E5)
def o5(k): return o3_(k) + [k.pen(1.34, 0.04).c(1.24, 0.46, 1.34, 0.72, 1.56, 0.72).c(1.70, 0.72, 1.77, 0.62, 1.77, 0.44).l(1.77, 0)] + at(k, wave(k, 0.0), 1.77, 0, 0.86, 0.90)


@letter(0x111E6)
def o6(k): return [hook_arc(k, 0, 0.62), k.pen(0.62, 1).c(0.44, 0.96, 0.40, 0.80, 0.49, 0.71), tall(k, cap(k, 0.80, 0.78, 0.30, 0.82), 0.82, 1.53, "", 0.36)]


@letter(0x111E7)
def o7(k): return [k.pen(0.32, 0.29).c(0.15, 0.33, 0, 0.42, 0, 0.62).c(0, 0.86, 0.18, 1, 0.48, 1).c(0.80, 1, 0.96, 0.84, 0.96, 0.56).l(0.96, -0.32), k.pen(0.96, -0.27).c(0.88, -0.31, 0.80, -0.32, 0.72, -0.32).c(0.56, -0.32, 0.48, -0.22, 0.48, -0.04).c(0.48, 0.14, 0.58, 0.24, 0.78, 0.24).c(1.0, 0.24, 1.18, 0.16, 1.36, 0.0), mast(k, 1.36)]


@letter(0x111E8)
def o8(k): d = 0.0014 * k.up; return thin(k, rows(k, m3(k), lambda s: s.c(1.45, 0.10, 1.10, -0.26 - d, 0.80, -0.26 - d).c(0.64, -0.26 - d, 0.55, -0.19 - d, 0.55, -0.09 - d).c(0.55, 0.02 - d, 0.64, 0.09 - d, 0.80, 0.09 - d).c(1.0, 0.09 - d, 1.24, -0.04 - d, 1.50, -0.30 - d)), 0.0030)


@letter(0x111E9)
def o9(k):
    st = m3(k, 0.36, 0.84, 1.42, 0.82); return thin(k, rows(k, st, lambda s: s.c(1.78, 0.05, 1.50, -0.32, 0.98, -0.32).c(0.34, -0.32, 0, -0.02, 0, 0.44).c(0, 0.92, 0.38, 1.22, 1.02, 1.22).c(1.78, 1.22, 2.20, 0.80, 2.30, 0)) + [mast(k, 2.30, 0, 1.08)], 0.0014)


def nn_(k, end=True): return [hook_arc(k, 0, 0.62), k.pen(0.62, 1).c(0.44, 0.96, 0.40, 0.80, 0.49, 0.71)]
def lasso(k, x, foot=0.0): return [k.pen(x, 0.03).c(x - 0.09, 0.01, x - 0.16, 0, x - 0.24, 0).c(x - 0.46, 0, x - 0.58, 0.10, x - 0.58, 0.24).c(x - 0.58, 0.40, x - 0.44, 0.50, x - 0.20, 0.50).c(x + 0.10, 0.50, x + 0.30, 0.34, x + 0.40, 0), mast(k, x + 0.40)]


@letter(0x111EA)
def o10(k): return thin(k, nn_(k) + [link(k, cap(k, 0.80, 0.78, 0.30, 0.74), 0.74, 1.22), k.pen(0.98, 0.52).c(1.04, 0.81, 1.22, 1, 1.52, 1).c(1.89, 1, 2.06, 0.82, 2.06, 0.50).l(2.06, 0)] + lasso(k, 2.06), 0.0030)


def upper(k, x, x1):
    """The upper sign of 20, 50, 60, 80 and 90: a flat loop and a short mast."""
    return k.c(x, 1.10, x - 0.10, 1.17, x - 0.10, 1.29) if 0 else [k.pen(x + 0.52, 1.02).c(x + 0.20, 1.02, x, 1.12, x, 1.29).c(x, 1.45, x + 0.14, 1.52, x + 0.36, 1.52).c(x + 0.62, 1.52, x + 0.78, 1.38, x + 0.84, 1.12), mast(k, x + 0.84, 1.12, 1.54)]


@letter(0x111EB)
def o20(k): x = 0.27 + 0.0010 * k.up; return thin(k, [hook_arc(k, 0, 0.44)] + at(k, sa_(k), x) + upper(k, x + 0.66, 0), 0.0024)


@letter(0x111EC)
def o30(k):
    x = 0.36; return thin(k, [hook_arc(k, 0, 0.50).c(0.60, 1, 0.68, 0.97, 0.74, 0.92), k.pen(0.68, 0.90).c(0.70, 0.70, 0.76, 0.56, 0.95, 0.56).c(1.10, 0.56, 1.16, 0.64, 1.16, 0.73).c(1.16, 0.85, 1.05, 0.93, 0.86, 0.93).c(0.54, 0.93, 0.36, 0.74, 0.36, 0.46).c(0.36, 0.16, 0.58, 0, 0.92, 0).c(1.32, 0, 1.56, 0.24, 1.56, 0.62).c(1.56, 0.98, 1.34, 1.20, 1.00, 1.20).l(0.84, 1.20).c(0.60, 1.20, 0.48, 1.26, 0.48, 1.38).c(0.48, 1.52, 0.62, 1.58, 0.86, 1.58).c(1.18, 1.58, 1.40, 1.50, 1.48, 1.33 + 0.0008 * k.up), mast(k, 1.50, 1.30 + 0.0008 * k.up, 1.60)], 0.0020)


@letter(0x111ED)
def o40(k):
    x = 0.27 + 0.0008 * k.up; y = 1.98 + x; return thin(k, [hook_arc(k, 0, 0.44)] + at(k, ka_top(k) + [k.pen(0.03, 0.33).c(0.30, 0.68, 0.60, 1, 1.02, 1).c(1.30, 1, 1.45, 0.90, 1.45, 0.70), ta_loop(k), k.pen(1.45, 0.70).c(1.47, 0.86, 1.55, 0.95, 1.68, 0.95).c(1.86, 0.95, 1.94, 0.80, 1.94, 0.56).l(1.94, 0)], x) + lasso(k, x + 1.94), 0.0010)


@letter(0x111EE)
def o50(k):
    x = 0.32; return thin(k, [k.pen(0.13, 0.0).c(0.04, 0.12, 0, 0.24, 0, 0.36).c(0, 0.58, 0.14, 0.72, 0.38, 0.72).c(0.58, 0.72, 0.68, 0.60, 0.68, 0.36), at(k, [k.pen(0.13, 0.12).c(0.21, 0.24, 0.31, 0.315, 0.42, 0.315).c(0.53, 0.315, 0.60, 0.25, 0.60, 0.16).c(0.60, 0.055, 0.51, 0, 0.36, 0).c(0.13, 0, 0, 0.15, 0, 0.42).c(0, 0.71, 0.18, 0.90, 0.50, 0.90).c(0.77, 0.90, 0.92, 0.78, 0.92, 0.61).c(0.92, 0.43, 0.80, 0.33, 0.80, 0.17).c(0.80, 0.05, 0.88, 0, 0.99, 0).c(1.28, 0, 1.42, 0.24, 1.42, 0.58).c(1.42, 0.96, 1.22, 1.18, 0.90, 1.18).l(0.58, 1.18).c(0.34, 1.18, 0.22, 1.24, 0.22, 1.36).c(0.22, 1.50, 0.36, 1.56, 0.60, 1.56).c(0.92, 1.56, 1.14, 1.48, 1.22, 1.31 + 0.0008 * k.up)], x)[0], mast(k, x + 1.24, 1.28 + 0.0008 * k.up, 1.58)], 0.0022)


def two_top(k): return [k.pen(0.50, 0.10).c(0.20, 0.10, 0, 0.26, 0, 0.56).c(0, 0.84, 0.13, 1, 0.33, 1).c(0.52, 1, 0.60, 0.88, 0.60, 0.68), k.pen(0.60, 0.68).c(0.60, 0.88, 0.68, 1, 0.83, 1).c(0.98, 1, 1.06, 0.90, 1.06, 0.76).c(1.06, 0.58, 0.88, 0.44, 0.52, 0.42), k.pen(0.52, 0.42).c(1.0, 0.36, 1.26, 0.06, 1.26, -0.12).c(1.26, -0.26, 1.18, -0.32, 1.09, -0.32).c(1.0, -0.32, 0.94, -0.24, 0.94, -0.06).c(0.94, 0.44, 1.14, 1, 1.46, 1)]


@letter(0x111EF)
def o60(k): st = two_top(k); return st[:-1] + [st[-1].c(1.58, 1, 1.66, 0.92, 1.70, 0.78), mast(k, 1.70)]


@letter(0x111F0)
def o70(k): return thin(k, two_top(k) + at(k, [k.pen(0.13, 1).l(0.34, 1).c(0.16, 0.96, 0.12, 0.80, 0.21, 0.71), link(k, cap(k, 0.52, 0.78, 0, 0.45), 0.45, 0.92), k.pen(0.68, 0.52).c(0.74, 0.81, 0.92, 1, 1.22, 1).c(1.59, 1, 1.76, 0.82, 1.76, 0.50).l(1.76, 0)] + lasso(k, 1.76), 1.32), 0.0040)


@letter(0x111F1)
def o80(k): r = 0.98; return thin(k, nn_(k) + [cap(k, 0.80, 0.78, 0.30, 0.94), right_brow(k, r, 1.56, 0.94, 1.30)] + upper(k, 0.76, 0), 0.0020)


@letter(0x111F2)
def o90(k): r = 0.98; v = k.v; return thin(k, nn_(k) + [cap(k, 0.80, 0.78, 0.30, 0.94), right_brow(k, r, 1.56, 0.94, 1.48), k.pen(1.48, 0.80).c(1.46, 0.60, 1.26, 0.46, 0.82, 0.46), k.pen(1.06, 0.48).c(1.18, 0.44, 1.20, 0.36, 1.17, 0.30).c(1.12, 0.21, 0.94, 0.20, 0.76, 0.24)] + upper(k, 0.76, 0), 0.0024)


@letter(0x111F3)
def o100(k): return thin(k, rows(k, m3(k), lambda s: s.c(1.45, 0.14, 1.20, -0.16, 0.82, -0.16).c(0.70, -0.16, 0.64, -0.11, 0.64, -0.03).c(0.64, 0.08, 0.70, 0.12, 1.0, 0.12).c(1.74, 0.12, 2.24, -0.04, 2.24, -0.20).c(2.24, -0.30, 2.17, -0.34, 2.08, -0.34).c(1.84, -0.34, 1.77, 0.10, 1.77, 0.46).c(1.77, 0.80, 1.88, 1, 2.08, 1).c(2.28, 1, 2.38, 0.88, 2.41, 0.66)) + [mast(k, 2.41, 0.05)], 0.0036)


@letter(0x111F4)
def o1000(k): return thin(k, rows(k, m3(k), lambda s: s.l(1.45, -0.50)) + [k.pen(1.45, -0.50).c(1.14, -0.20, 1.00, -0.56, 0.78, -0.56).c(0.63, -0.56, 0.54, -0.42, 0.54, -0.24).c(0.54, -0.02, 0.72, 0.10, 0.92, 0.10).c(1.06, 0.10, 1.14, 0.05, 1.14, -0.03).c(1.14, -0.11, 1.08, -0.16, 1.0, -0.16).c(0.90, -0.16, 0.86, -0.07, 0.86, 0.03).c(0.86, 0.24, 1.0, 0.36, 1.22, 0.36).c(1.50, 0.36, 1.70, 0.22, 1.82, 0), mast(k, 1.82)], 0.0040)


@letter(0x25CC)
def circle(k):
    import math
    return [k.spot(0.42 + 0.42 * math.cos(t * math.pi / 6), 0.5 + 0.42 * math.sin(t * math.pi / 6), 0.52) for t in range(12)], dict(xs=0.42, cx=0.42, bx=0.80, bare=1)


# ---------------------------------------------------------------- joined letters, written with U+200D
JOINED = {}


def join(a_, b_):
    def deco(fn): n = f"{name(a_)}_{name(b_)}"; JOINED[n] = (a_, b_); add(n, None, fn); return fn
    return deco


def ka_over(k, x1=1.50, y1=0.90):
    """The big arch of ka or ta when it ends on the next letter's shoulder."""
    return k.pen(0.03, 0.33).c(0.30, 0.68, 0.60, 1, 1.05, 1).c(1.24, 1, 1.38, 0.97, x1, y1)


def na_over(k, x1, y1): a_, b_, c_ = na_(k); return [a_, b_.c(1.24, 1, 1.38, 0.97, x1, y1), c_]


@join("ක", "ෂ")
def kssa(k): r = LETTERS["uni0DC2"][1].shape(k)[0]; return thin(k, ka_top(k) + [ka_over(k, 1.42, 0.965)] + ka_body(k), 0.0012) + at(k, r, 1.17), dict(xs=2.0)


@join("ක", "ව")
def kva(k): return ka_top(k) + [ka_over(k, 1.50, 0.925)] + ka_body(k) + at(k, va(k, ""), 1.17), dict(xs=2.07, down=0.30)


@join("ග", "ධ")
def gdha(k): m = 1.05; return [link(k, cap(k, 0.48, 1.0, 0, 0.50), 0.50, 0.92), k.pen(0.61, 0.50).c(0.66, 0.80, m - 0.24, 1, m, 1).c(1.22, 1, 1.34, 0.92, 1.42, 0.80)] + at(k, [cup_in(k.pen(0.50, 0.80).c(0.20, 0.78, 0, 0.64, 0, 0.385).c(0, 0.13, 0.16, 0, 0.36, 0), 0.36, 0.68), tall(k, cup_out(k, 0.68, 1.0), 1.0, 1.36)], 0.92), dict(xs=1.90, down=0.30)


def open_left(k, m): return k.pen(0.42, 0.80).c(0.16, 0.78, 0, 0.64, 0, 0.385).c(0, 0.13, 0.44 * m, 0, m, 0)      # the left side of a letter whose top meets the arch before it
def dha_after(k): return [cup_in(open_left(k, 0.36), 0.36, 0.68), tall(k, cup_out(k, 0.68, 1.0), 1.0, 1.36)]


@join("ත", "ථ")
def ttha_(k): return ka_top(k) + [ka_over(k, 1.54, 0.80), ta_loop(k)] + at(k, [leaf(k, open_left(k, 0.58), 0.58, 1.28)], 1.12), dict(xs=2.25, down=0.16)


@join("ත", "ව")
def tva(k): return ka_top(k) + [ka_over(k, 1.46, 0.925), ta_loop(k)] + at(k, va(k, ""), 1.12), dict(xs=2.02, down=0.30)


@join("න", "ථ")
def ntha(k): return na_over(k, 1.54, 0.80) + at(k, [leaf(k, open_left(k, 0.58), 0.58, 1.28)], 1.12), dict(xs=2.25, down=0.16)


@join("න", "ද")
def nda(k): return na_over(k, 1.46, 0.925) + at(k, [da_body(k, 0, 0.30, 0.80), tail(k, 0.84)], 1.12), dict(xs=1.68, bx=1.99, floor=-0.5)


@letter(None, "uni0DB1_uni0DAF.short")
def nda_short(k): return na_over(k, 1.46, 0.925) + at(k, [da_body(k, 0, 0.30, 0.80)], 1.12), dict(xs=1.68, bx=2.06)


@join("න", "ධ")
def ndha(k): return na_over(k, 1.54, 0.80) + at(k, dha_after(k), 1.12), dict(xs=2.08, down=0.30)


@join("න", "ව")
def nva(k): return na_over(k, 1.42, 0.945) + at(k, va(k, ""), 1.12), dict(xs=2.02, down=0.30)


def in_arc(k, m, more):
    """A first letter that has shrunk to an arc, and the second one, whose open left side starts at the arc's end. m: its first foot."""
    x = 0.27 + 0.0010 * k.up; return [hook_arc(k, 0, 0.50).c(0.66, 1, 0.78, 0.96, x + 0.58, 0.90)] + at(k, more(k.pen(0.58, 0.90).c(0.24, 0.90, 0, 0.74, 0, 0.40).c(0, 0.14, 0.44 * m, 0, m, 0)), x)


@join("ද", "ධ")
def ddha_(k): return in_arc(k, 0.36, lambda s: [cup_in(s, 0.36, 0.68), tall(k, cup_out(k, 0.68, 1.0), 1.0, 1.36)]), dict(xs=1.24, down=0.30)


@join("ද", "ව")
def dva(k): return nasal(k, va(k, "")), dict(xs=1.20, down=0.30)


@join("ට", "ඨ")
def tt_ttha(k): return in_arc(k, 0.36, lambda s: [cup_in(s, 0.36, 0.68), leaf(k, cup_out(k, 0.68, 1.0), 1.0, 1.37)]), dict(xs=1.49, down=0.16)


@join("ඤ", "ච")
def nyca(k): x = 0.27 + 0.0010 * k.up; return [hook_arc(k, 0, 0.66), at(k, [bar(k, 0.27, 0.73, 0.03)], x)[0]] + at(k, ca(k, "")[1:], x), dict(xs=1.20, down=0.30)


@letter(None, "uni0DC5_uni0DD4")
def llu(k): return nasal(k, [leaf(k, left(k, neck(k, 0.17, 0.66), 0, 0.60), 0.60, 1.32, 0.10)]), dict(xs=1.43, down=0.16)


# ---------------------------------------------------------------- font rules
EXIT = {}
ATTACHED = {"uni0DCA", "uni0DD4", "uni0DD6", "uni0DD4.hook", "uni0DD6.hook", "uni0DD4.small", "uni0DD6.small", "uni0DD4.flat", "uni0DD6.flat", "ra.low", "ra.low.far", "ra.low.small", "ra.low.flat", "ra.top"}    # signs that are one stroke with their letter


SLASHED = "රණජඡ"                                          # a stroke rises to the upper right: i and ii stand to the left of its tip
LEAFED = "ථඵ"                                             # a leaf on top: i and ii go round its tip


def hang(k, st, given):
    """Where signs hang. i and ii stand close over the middle of the letter, or round the stroke that rises above it."""
    a_ = hg.anchors(k, st, given); x, y = given["cx"] * k.q, a_["high"][1] - 0.7 * k.gap
    if "round" in given:
        paths = [skia.PathMeasure(s.p, False) for s in st if not isinstance(s, Dot)]; tip = max((tuple(m.getPosTan(m.getLength() * i / 60)[0]) for m in paths for i in range(61)), key=lambda e: e[1])
        x, y = tip[0] + given["round"][0] * k.q, tip[1] + given["round"][1] * k.h - k.w + 1.2 * k.up
    return {**a_, "high": (x, y)}


def anchors(n, P, st, given): return hang(K(P), st, given)


def features(met, k):
    v = "uni0DCA"; z = "uni200D"; S = " ".join(SWEEP); O = " ".join(name(c) for c in OPEN)
    L = ["feature rphf {", f" sub uni0DBB {v} {z} by ra.top;", "} rphf;", "feature akhn {"] + [f" sub {name(a_)} {v} {z} {name(b_)} by {n};" for n, (a_, b_) in JOINED.items()]
    L += ["} akhn;", "feature vatu {", f" sub {v} {z} uni0DBB by ra.low;", f" sub {v} {z} uni0DBA by ya.post;", "} vatu;", "feature abvs {"]
    L += [f" sub {n} {s} by {n}_{e_};" for n in SWEEP for e_, s in (("i", "uni0DD2"), ("ii", "uni0DD3"), ("no", v))] + [" lookup ROUND {"] + [f"  sub [{' '.join(name(c) for c in ls)}]{low} {s}' by {s}.{e_};" for low in ("", " ra.low") for ls, e_ in ((SLASHED, "slash"), (LEAFED, "leaf")) for s in ("uni0DD2", "uni0DD3")] + [" } ROUND;", "} abvs;", "feature blws {", " lookup SHORT {"]
    L += [f"  sub {n}' [uni0DD4 uni0DD6 ra.low] by {n}.short;" for n in ("uni0DAF", "uni0DB3", "uni0DBD", "uni0DB1_uni0DAF")] + [" } SHORT;", " lookup HOOK {"]
    L += [f"  sub [{O}] uni0DD4' by uni0DD4.hook;", f"  sub [{O}] uni0DD6' by uni0DD6.hook;", f"  sub [{O}] ra.low' by ra.low.far;", " } HOOK;", " lookup SMALL {", "  sub [uni0DAF.short uni0DB3.short uni0DB1_uni0DAF.short uni0DBB] ra.low' by ra.low.small;", *(f"  sub [uni0DAF.short uni0DB3.short uni0DB1_uni0DAF.short] {u_}' by {u_}.small;" for u_ in ("uni0DD4", "uni0DD6")), "  sub uni0DBD.short ra.low' by ra.low.flat;", *(f"  sub uni0DBD.short {u_}' by {u_}.flat;" for u_ in ("uni0DD4", "uni0DD6")), " } SMALL;", "} blws;", "feature psts {"]
    L += [" sub uni0DC5 uni0DD4 by uni0DC5_uni0DD4;", " lookup LLUU {", "  sub uni0DC5' uni0DD6 by uni0DC5_uni0DD4;", " } LLUU;", " sub uni0DC5_uni0DD4 uni0DD6' by uni0DD1;"]
    L += [" lookup RA {", "  sub uni0DBB uni0DD4' by uni0DD0;", "  sub uni0DBB uni0DD6' by uni0DD1;", "  sub uni0DBB uni0DD0' by uni0DD0.high;", "  sub uni0DBB uni0DD1' by uni0DD1.high;", " } RA;", "} psts;"]
    return "\n".join(L) + "\n"


def mark_code(at_, box, p):
    import sys
    return hg.mark_code(sys.modules[__name__], at_, box, p)
