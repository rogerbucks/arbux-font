"""Arbux Telugu: original drawings for the Telugu script.

A labelled preview until native readers approve it (docs/overseas-scripts.md). What every character must look like: docs/scripts/telugu.txt.
Units: x and y are both 1 from the foot line to the top of a round letter. x is 0 at the left edge.
A letter is a body and, on its neck, a tick. A vowel sign takes the tick's place, so each letter with each vowel is drawn as one glyph (X_aa, X_i ...).
The second letter of a joined group stands small: below the first (X.low, a mark) or at its lower right with a long arm (X.side, a glyph with its own space).
"""
import hanging as hg
from hanging import moved


class K(hg.K):
    def __init__(self, P):
        super().__init__(P); up = self.up; self.dip = 0; self.W = P.W - 0.50 * up; self.w = self.W / 2; self.sw = min(self.W, 62 + 0.34 * self.more)
        self.T = P.xh + 0.10 * (P.cap - P.xh) + 0.10 * up; self.b = self.w; self.H = self.T - self.w; self.h = self.H - self.b
        self.q = self.h + 0.72 * up + 0.10 * min(0, self.more)


LETTERS, MARKS, _letter, mark, _add = hg.alphabet(K)
COMPOSED = {}
METRICS = (1060, -640)
SPACE = 0.80
SIDES = 0.92                                               # side space, as a factor of Arbux Sans


def height(P): return K(P).T
def name(c): return f"uni{ord(c):04X}"


def add(n, u, fn):
    def bare(k): r = fn(k); st, at = r if isinstance(r, tuple) else (r, {}); return st, {"nohead": 1, **at}
    _add(n, u, bare)


def letter(u, n=None):
    def deco(fn): add(n or f"uni{u:04X}", u, fn); return fn
    return deco


def at(k, st, dx, dy=0, sx=1, sy=None, w=1):
    """Strokes moved in letter units, and scaled from their left end and foot."""
    sy = sx if sy is None else sy; return moved(st, sx, sy, dx * k.q, k.b + k.h * dy - sy * k.b, w)


# ---------------------------------------------------------------- parts that many letters share
def zed(k): return k.pen(0.07, 0.70).c(0.07, 0.88, 0.19, 1, 0.36, 1).c(0.54, 1, 0.64, 0.90, 0.64, 0.77).c(0.64, 0.51, 0.06, 0.57, 0.06, 0.27).c(0.06, 0.10, 0.20, 0, 0.38, 0).c(0.58, 0, 0.70, 0.12, 0.70, 0.31)      # like a 2 whose foot is a cup
def curl(k): return k.pen(0.12, 0.76).c(0.170, 0.690, 0.270, 0.585, 0.37, 0.585).c(0.530, 0.585, 0.62, 0.67, 0.62, 0.79).c(0.62, 0.92, 0.520, 1, 0.38, 1).c(0.14, 1, 0, 0.78, 0, 0.50)      # a ring at the top left, then down the left side
def loop(k): return k.pen(0.615, 0.255).c(0.545, 0.08, 0.45, 0, 0.29, 0).c(0.122, 0, 0, 0.11, 0, 0.28).c(0, 0.448, 0.122, 0.56, 0.29, 0.56).c(0.58, 0.56, 0.66, 0, 1.0, 0)      # a ring at the lower left, then a cup
def wave(k): return k.pen(0.21, 0.0).c(0.11, 0.09, 0.05, 0.19, 0.05, 0.30).c(0.05, 0.46, 0.16, 0.57, 0.32, 0.57).c(0.64, 0.57, 0.66, 0, 1.00, 0)      # the same with an open start
def neck(s, r=1.36, x=0.50): return s.c(r - 0.11, 0, r, 0.20, r, 0.46).c(r, 0.79, r - 0.30, 1, x + 0.10, 1).l(x, 1)      # up on the right and over to the neck
def arm(s, r=1.36, e=0.98): return s.c(r - 0.11, 0, r, 0.20, r, 0.46).c(r, 0.72, r - 0.18, 0.91, e, 1)      # up on the right to an open end
def tall(s, r=1.36, e=0.56): return s.c(r - 0.11, 0, r, 0.20, r, 0.46).c(r, 0.90, r - 0.34, 1.26, e, 1.42)      # the same, through the line of the sign aa
def cup_to(k, x, r, e=None, top=1): e = x + 0.36 if e is None else e; return k.pen(x, 0.31).c(x, 0.12, x + 0.15, 0, x + 0.36, 0).c(r - 0.13, 0, r, 0.20, r, 0.47).c(r, 0.72, r - 0.16, 0.91, e, 1)      # out of a notch
def cup(k, x, y=0.46): return k.pen(x + 0.03, y).c(x + 0.03, 0.40 * y, x + 0.18, 0, x + 0.40, 0).c(x + 0.65, 0, x + 0.77, 0.21, x + 0.77, 0.47).c(x + 0.77, 0.72, x + 0.62, 0.91, x + 0.38, 1)      # one more cup out of a right side
def low_cup(k, x): return k.pen(x - 0.16, 0.20).c(x - 0.04, 0.02, x + 0.08, -0.28, x + 0.42, -0.28).c(x + 0.78, -0.28, x + 0.96, -0.02, x + 0.96, 0.36).c(x + 0.96, 0.66, x + 0.84, 0.88, x + 0.58, 1)      # out of the notch and under the letter
def dome(k, m=0.68, r=1.34): return k.pen(m, 0.31).c(m, 0.12, m - 0.12, 0, m - 0.31, 0).c(0.12, 0, 0, 0.19, 0, 0.47).c(0, 0.82, 0.28, 1, m, 1).c(r - 0.28, 1, r, 0.82, r, 0.47).c(r, 0.19, r - 0.12, 0, m + 0.31, 0).c(m + 0.12, 0, m, 0.12, m, 0.31)      # round above, two cups below
def nib(k, x, y=0.12, low=-0.24): return k.pen(x, y).l(x, low)      # the short stroke below of kha, gha, cha ...
def humps(k, x=0.0, w=1.0): f = lambda a, b: (x + a * w, b); return [k.pen(*f(0.07, 0.68)).c(*f(0.07, 0.88), *f(0.18, 1), *f(0.35, 1)).c(*f(0.53, 1), *f(0.64, 0.90), *f(0.64, 0.70)), k.pen(*f(0.64, 0.70)).c(*f(0.64, 0.90), *f(0.78, 1), *f(0.98, 1))]
def tail(k, x0, x): return [k.pen(x0, 1).l(x, 1), k.ring(x, 0.755, 0.245, 0.245)]      # the sign aa: a bar with a ring hanging from its end
def tick(k, x, y=1): return k.pen(x - 0.28, y + 0.23).c(x - 0.22, y + 0.07, x - 0.13, y, x, y).c(x + 0.27, y, x + 0.30, y + 0.45, x + 0.64, y + 0.47)
def hook(k, x, y, s=0.9): return k.pen(x, y).c(x - 0.13 * s, y + 0.07 * s, x - 0.17 * s, y + 0.14 * s, x - 0.17 * s, y + 0.22 * s).c(x - 0.17 * s, y + 0.35 * s, x - 0.06 * s, y + 0.42 * s, x + 0.08 * s, y + 0.42 * s).c(x + 0.22 * s, y + 0.42 * s, x + 0.31 * s, y + 0.34 * s, x + 0.35 * s, y + 0.23 * s)
def dense(k, st, f=0.0030): return moved(st, width=1 - f * k.up)      # thinner in bold: there is a lot in it


# ---------------------------------------------------------------- bodies of the consonants: (strokes, neck, right edge)
BODY = {}


def body(c, x, r, kind=""):
    """x: the neck, r: the right edge. kind: arm (its right side can curl over into the sign i), tall (its arm goes up through the sign aa),
    cup (it ends in a cup that takes the sign aa), low (u hangs lower), so that it differs from a cup."""
    def deco(fn): BODY[c] = (fn, x, r, kind.split()); return fn
    return deco


@body("క", 0.53, 1.02)
def ka(k): return [k.pen(0.99, 0.72).c(0.93, 0.90, 0.78, 1, 0.55, 1).c(0.27, 1, 0.10, 0.91, 0.10, 0.75).c(0.10, 0.58, 0.28, 0.54, 0.55, 0.53).c(0.84, 0.52, 1.02, 0.44, 1.02, 0.27).c(1.02, 0.09, 0.83, 0, 0.53, 0).c(0.28, 0, 0.12, 0.09, 0.06, 0.26)]


def kha_(k): return k.pen(0.66, 0.80).c(0.59, 0.65, 0.47, 0.635, 0.32, 0.635).c(0.13, 0.635, 0.04, 0.70, 0.04, 0.81).c(0.04, 0.92, 0.16, 1, 0.34, 1).c(0.62, 1, 0.78, 0.80, 0.78, 0.50).c(0.78, 0.18, 0.56, 0, 0.27, 0).c(0.09, 0, 0, 0.08, 0, 0.19).c(0, 0.31, 0.12, 0.37, 0.30, 0.37).c(0.66, 0.37, 0.74, 0, 1.12, 0)


@body("ఖ", 1.04, 1.54, "arm")
def kha(k, end=lambda s: arm(s, 1.54, 1.08)): return dense(k, [end(kha_(k)), nib(k, 0.66)])


def ga_(k, w=1.06): return [k.pen(0.22, 0).c(0.09, 0.17, 0, 0.34, 0, 0.53).c(0, 0.84, w * 0.22, 1, w / 2, 1).c(w * 0.78, 1, w, 0.84, w, 0.53).c(w, 0.34, w - 0.09, 0.17, w - 0.22, 0)]


@body("గ", 0.53, 1.06)
def ga(k): return ga_(k)


@body("ఘ", 0.36, 2.04, "cup")
def gha(k): return [arm(loop(k), 1.30, 0.92), cup(k, 1.27), nib(k, 0.66)]


def low_right(k, x=0.70): return k.pen(x, 0.29).c(x, 0.12, x + 0.15, 0, x + 0.36, 0).c(x + 0.60, 0, x + 0.74, 0.10, x + 0.74, 0.25).c(x + 0.74, 0.31, x + 0.73, 0.35, x + 0.71, 0.39)


@body("ఙ", 0.36, 1.45)
def nga(k): return [zed(k), low_right(k), k.pen(0.63, 0.72).l(1.45, 0.72), k.pen(1.06, 0.72).l(1.06, 1)]


def ca_(k): return k.pen(0, 0.61).l(0.48, 0.61).c(0.24, 0.52, 0.12, 0.42, 0.12, 0.27).c(0.12, 0.10, 0.25, 0, 0.42, 0).c(0.61, 0, 0.73, 0.12, 0.73, 0.31)


@body("చ", 0.72, 1.50)
def ca(k, end=lambda s: s.c(1.50, 0.78, 1.22, 1, 0.82, 1).l(0.72, 1)): return [ca_(k), end(k.pen(0.73, 0.31).c(0.73, 0.12, 0.89, 0, 1.11, 0).c(1.37, 0, 1.50, 0.17, 1.50, 0.43))]


@body("ఛ", 0.72, 1.50)
def cha(k, *end): return ca(k, *end) + [nib(k, 0.73)]


@body("జ", 0.36, 1.42)
def ja(k, end=lambda s: s.c(1.21, 0.55, 1.34, 0.64, 1.34, 0.79).c(1.34, 0.92, 1.26, 1, 1.08, 1)): return dense(k, [zed(k), low_right(k), end(k.pen(0.64, 0.79).c(0.64, 0.64, 0.80, 0.55, 1.00, 0.55))])


@body("ఝ", 0.53, 2.54, "cup")
def jha(k): return [k.ring(0.53, 0.5, 0.53, 0.5), cup(k, 1.03), cup(k, 1.77), nib(k, 1.80, 0.22)]


def sweep(k, s, r=1.36): return s.c(r - 0.12, 1, r, 0.82, r, 0.56).c(r, 0.22, 1.06, 0, 0.62, 0).c(0.34, 0, 0.18, 0.09, 0.18, 0.24).c(0.18, 0.39, 0.34, 0.47, 0.60, 0.47).c(0.98, 0.47, 1.24, 0.16, 1.24, -0.22)


@body("ఞ", 0.36, 1.98)
def nya(k): a, b = humps(k); return dense(k, [a, sweep(k, b), k.pen(1.36, 0.60).l(1.98, 0.60), k.pen(1.74, 0.60).l(1.74, 0.96)])


@body("ట", 0.44, 1.48, "arm")
def tta(k): return [curl(k).c(0, 0.17, 0.14, 0, 0.38, 0).c(0.60, 0, 0.72, 0.12, 0.72, 0.31), cup_to(k, 0.72, 1.48, 1.02)]


@body("ఠ", 0.53, 1.06)
def ttha(k): return [k.ring(0.53, 0.5, 0.53, 0.5), k.spot(0.53, 0.5, 0.95)]


def dda_(k, y=0.50, end=(1.28, 0.82)): return k.pen(*end).c(1.10, 0.95, 0.92, 1, 0.70, 1).c(0.27, 1, 0, 0.78, 0, 0.44).c(0, 0.16, 0.14, 0, 0.36, 0).c(0.58, 0, 0.70, 0.12, 0.70, 0.31), k.pen(0.70, 0.31).c(0.70, 0.12, 0.85, 0, 1.07, 0).c(1.32, 0, 1.46, 0.11, 1.46, 0.27).c(1.46, 0.42, 1.36, y, 1.21, y).c(1.06, y, 0.98, 0.42, 0.98, 0.31).c(0.98, 0.23, 1.02, 0.16, 1.10, 0.11)


@body("డ", 0.66, 1.46)
def dda(k): return dense(k, dda_(k))


@body("ఢ", 0.66, 1.46)
def ddha(k): return dda(k) + [nib(k, 0.70)]


@body("ణ", 0.42, 1.60)
def nna(k):
    return dense(k, [k.pen(0.46, 0.55).l(0.32, 0.55).c(0.16, 0.57, 0.06, 0.63, 0.06, 0.75).c(0.06, 0.91, 0.20, 1, 0.40, 1).c(0.62, 1, 0.76, 0.91, 0.76, 0.75), k.pen(0.32, 0.55).c(0.13, 0.53, 0, 0.40, 0, 0.25).c(0, 0.09, 0.14, 0, 0.33, 0).c(0.44, 0, 0.51, 0.02, 0.56, 0.06),
                     k.pen(0.76, 0.75).c(0.76, 0.91, 0.92, 1, 1.14, 1).c(1.44, 1, 1.60, 0.81, 1.60, 0.50).c(1.60, 0.18, 1.46, 0, 1.22, 0).c(1.00, 0, 0.88, 0.12, 0.88, 0.30).c(0.88, 0.48, 1.02, 0.60, 1.22, 0.60).c(1.40, 0.60, 1.50, 0.44, 1.57, 0.32)])


@body("త", 0.92, 1.52)
def ta(k, end=lambda s: s.c(1.52, 0.82, 1.32, 1, 1.00, 1).l(0.92, 1)):
    return dense(k, [end(k.pen(0.07, 0.54).c(0.15, 0.46, 0.24, 0.42, 0.35, 0.42).c(0.53, 0.42, 0.63, 0.51, 0.63, 0.64).c(0.63, 0.77, 0.53, 0.86, 0.38, 0.86).c(0.14, 0.86, 0, 0.68, 0, 0.44).c(0, 0.16, 0.30, 0, 0.78, 0).c(1.26, 0, 1.52, 0.20, 1.52, 0.52)),
                     k.pen(1.45, 0.54).c(1.37, 0.46, 1.28, 0.42, 1.17, 0.42).c(0.99, 0.42, 0.89, 0.50, 0.89, 0.60).c(0.89, 0.71, 0.99, 0.77, 1.12, 0.77).c(1.26, 0.77, 1.38, 0.72, 1.48, 0.63)])


@body("థ", 0.68, 1.34)
def tha(k): return [dome(k), k.spot(0.68, 0.66, 0.95), nib(k, 0.68)]


@body("ద", 0.68, 1.34)
def da(k): return [dome(k)]


@body("ధ", 0.68, 1.34)
def dha(k): return [dome(k), nib(k, 0.68)]


@body("న", 0.50, 1.36)
def na(k): return [neck(wave(k))]


@body("ప", 0.36, 1.36, "tall low")
def pa(k, end=arm): return [end(loop(k))]


@body("ఫ", 0.36, 1.36, "tall low")
def pha(k, end=arm): return [end(loop(k)), nib(k, 0.66)]


@body("బ", 0.36, 1.46, "arm")
def ba(k, end=lambda k: cup_to(k, 0.70, 1.46)): return [zed(k), end(k)]


@body("భ", 0.90, 1.46, "arm")
def bha(k, end=lambda k: k.pen(0.70, 0.31).c(0.70, 0.12, 0.85, 0, 1.06, 0).c(1.33, 0, 1.46, 0.20, 1.46, 0.47).c(1.46, 0.80, 1.30, 1, 1.04, 1).l(0.90, 1)): return [zed(k), end(k), nib(k, 0.70)]


@body("మ", 0.50, 2.10, "cup arm")
def ma(k, end=neck): return [end(loop(k)), cup(k, 1.33)]


@body("య", 1.26, 2.58, "cup")
def ya(k, end=lambda s: s.c(1.84, 0.80, 1.68, 1, 1.36, 1).l(1.26, 1)): return [k.ring(0.53, 0.5, 0.53, 0.5), end(k.pen(1.06, 0.46).c(1.06, 0.18, 1.21, 0, 1.43, 0).c(1.71, 0, 1.84, 0.21, 1.84, 0.47)), cup(k, 1.81)]


@body("ర", 0.53, 1.06)
def ra(k): return [k.ring(0.53, 0.5, 0.53, 0.5)]


def notched(k): return curl(k).c(0, 0.17, 0.14, 0, 0.38, 0).c(0.62, 0, 0.76, 0.10, 0.76, 0.24)


@body("ఱ", 0.40, 1.54)
def rra(k): return dense(k, [notched(k), k.pen(0.76, 0.24).c(0.76, 0.10, 0.90, 0, 1.12, 0).c(1.40, 0, 1.54, 0.20, 1.54, 0.55).c(1.54, 0.84, 1.42, 1, 1.24, 1).c(1.08, 1, 0.98, 0.91, 0.98, 0.79).c(0.98, 0.67, 1.06, 0.59, 1.17, 0.49).l(0.70, 0.49)])


def la_(k): return curl(k).c(0, 0.20, 0.30, 0, 0.70, 0)


@body("ల", 0.40, 1.36, "arm")
def la(k, end=lambda s: s.c(1.12, 0, 1.36, 0.20, 1.36, 0.51).c(1.36, 0.76, 1.22, 0.91, 1.02, 1)): return [end(la_(k))]


@body("ళ", 0.78, 1.26)
def lla(k, end=lambda s: s.c(1.26, 0.88, 1.10, 1, 0.78, 1)):
    return dense(k, [k.ring(0.32, 0.67, 0.28, 0.22), end(k.pen(0.04, 0.67).c(0.04, 0.46, 0.28, 0.32, 0.72, 0.35).c(1.06, 0.38, 1.26, 0.48, 1.26, 0.69)), k.ring(0.68, 0.175, 0.32, 0.175)])


@body("ఴ", 0.40, 1.56)
def llla(k): return [notched(k), k.pen(1.49, 0.69).c(1.41, 0.62, 1.32, 0.585, 1.21, 0.585).c(1.02, 0.585, 0.92, 0.67, 0.92, 0.79).c(0.92, 0.92, 1.02, 1, 1.18, 1).c(1.42, 1, 1.56, 0.78, 1.56, 0.50).c(1.56, 0.17, 1.38, 0, 1.12, 0).c(0.90, 0, 0.76, 0.10, 0.76, 0.24)]


@body("వ", 0.50, 1.36, "low arm")
def va(k, end=neck): return [end(loop(k))]


@body("శ", 0.56, 1.06)
def sha(k, end=lambda s: s.c(0.98, 0.94, 0.86, 1, 0.66, 1).l(0.56, 1)): return dense(k, [end(k.pen(0.06, 0.24).c(0.06, 0.48, 0.18, 0.62, 0.44, 0.62).c(0.82, 0.62, 1.06, 0.47, 1.06, 0.27).c(1.06, 0.10, 0.94, 0, 0.76, 0).c(0.56, 0, 0.44, 0.10, 0.44, 0.26).c(0.44, 0.53, 0.98, 0.58, 0.98, 0.82))])


@body("ష", 0.36, 1.36, "tall")
def ssa(k, end=arm): return [end(loop(k)), k.pen(1.19, 0.05).c(1.17, -0.15, 1.24, -0.28, 1.39, -0.28).c(1.50, -0.28, 1.57, -0.23, 1.62, -0.16)]


@body("స", 0.36, 1.36, "tall")
def sa(k, end=arm): return [end(wave(k))]


def ha_(k, x=0.98): return [loop(k).c(1.21, 0, 1.32, 0.20, 1.32, 0.46).c(1.32, 0.80, 1.22, 1, 1.05, 1).l(0.98, 1).l(x, 1)]


@body("హ", 0.36, 1.98, "ha")
def ha(k): return ha_(k) + tail(k, 0.98, 1.74)


@body("ౚ", 0.68, 1.34)
def rrra(k): return [dome(k), k.pen(0.07, 0.60).l(1.27, 0.60)]


CONS = [c for c in BODY]
LEAN = {"ష": dict(cx=0.40, floor=0)}                         # its tail hangs at the right: a small second letter stands beside it
PLAIN = "ఖఙఞటబలఱఴౚజణ"                                        # letters without a tick
for _c, (_f, _x, _r, _) in BODY.items():
    add(name(_c), ord(_c), lambda k, c=_c, f=_f, x=_x: (f(k) + ([] if c in PLAIN else [tick(k, x)]) + ([k.pen(x, 1).l(x - 0.02, 1.30)] if c == "ట" else []), {**dict(cx=min(x + 0.1, 0.8)), **LEAN.get(c, {})}))


# ---------------------------------------------------------------- the vowel signs, on a neck at x
def s_i(k, x, y=0): f = lambda a, b: (x + a, 1 + b * 0.9 + y); return k.pen(*f(-0.27, 0.10)).c(*f(-0.16, 0.03), *f(-0.05, 0), *f(0.05, 0)).c(*f(0.27, 0), *f(0.36, 0.17), *f(0.36, 0.35)).c(*f(0.36, 0.52), *f(0.25, 0.63), *f(0.08, 0.63)).c(*f(-0.09, 0.63), *f(-0.18, 0.55), *f(-0.18, 0.43)).c(*f(-0.18, 0.30), *f(-0.07, 0.24), *f(0.08, 0.24)).c(*f(0.18, 0.24), *f(0.26, 0.27), *f(0.32, 0.31))
def s_ii(k, x): return [s_i(k, x), hook(k, x + 0.13, 1.57, 0.8)]


def curl_i(s, r, x):
    """The right side of a letter goes on over the letter and ends in a ring: the sign i. x: the left edge of the ring."""
    return curl_up(s.c(r - 0.11, 0, r, 0.20, r, 0.47), r, x)


def curl_up(s, r, x): return s.c(r, 1.06, x + 0.72, 1.56, x + 0.32, 1.56).c(x + 0.12, 1.56, x, 1.46, x, 1.32).c(x, 1.18, x + 0.10, 1.09, x + 0.26, 1.09).c(x + 0.42, 1.09, x + 0.51, 1.19, x + 0.51, 1.31).c(x + 0.51, 1.41, x + 0.47, 1.48, x + 0.40, 1.54)


def e_hook(k, x, l=0.42, y=1.42): return k.pen(x - l, y).l(x + 0.10, y).c(x + 0.32, y, x + 0.44, y - 0.09, x + 0.44, y - 0.21).c(x + 0.44, y - 0.34, x + 0.32, y - 0.42, x + 0.10, y - 0.42).l(x, y - 0.42)
def s_o(k, x, r, oo=False):
    """A small wave out of the neck, a bar and a ring at its end. r: where the ring hangs."""
    l = x - 0.46; out = [k.pen(x, 1).l(x - 0.12, 1).c(x - 0.34, 1.02, l, 1.10, l, 1.23).c(l, 1.36, l + 0.10, 1.44, l + 0.24, 1.44).c(l + 0.40, 1.44, l + 0.49, 1.36, l + 0.49, 1.22), k.pen(l + 0.49, 1.22).c(l + 0.49, 1.36, l + 0.60, 1.44, l + 0.78, 1.44).l(r, 1.44), k.ring(r, 1.20, 0.24, 0.24)]
    return out + ([hook(k, r + 0.10, 1.418, 0.8)] if oo else [])


def s_au(k, x, r, l=0.42): return [e_hook(k, x, l), k.pen(x, 1.42).l(r, 1.42), k.ring(r, 1.18, 0.24, 0.24)]
def s_no(k, x): return [k.pen(x, 1).c(x - 0.24, 1.02, x - 0.36, 1.08, x - 0.36, 1.19).c(x - 0.36, 1.30, x - 0.24, 1.36, x - 0.04, 1.36).l(x + 0.36, 1.36), k.pen(x - 0.04, 1.36).c(x - 0.24, 1.36, x - 0.36, 1.43, x - 0.36, 1.54).c(x - 0.36, 1.66, x - 0.24, 1.73, x - 0.04, 1.73).l(x + 0.62, 1.73)]


def cap_i(k, x, y): return k.pen(x, y).c(x, 0.98, x + 0.02, 1.06, x + 0.02, 1.14).c(x + 0.02, 1.38, x - 0.12, 1.52, x - 0.32, 1.52).c(x - 0.52, 1.52, x - 0.65, 1.43, x - 0.65, 1.28).c(x - 0.65, 1.17, x - 0.60, 1.08, x - 0.52, 1.00)      # the sign i of round letters: a cap on their right shoulder


SIGN = {"aa": "\u0c3e", "i": "\u0c3f", "ii": "\u0c40", "u": "\u0c41", "uu": "\u0c42", "e": "\u0c46", "ee": "\u0c47", "o": "\u0c4a", "oo": "\u0c4b", "au": "\u0c4c", "no": "\u0c4d"}
FORMS = {}
AT = {"ఖ": 1.08, "ట": 1.02, "ణ": 1.14, "ఱ": 1.24, "ఙ": 1.06, "ఞ": 1.74, "జ": 1.08, "ౙ": 1.08, "బ": 1.06, "ల": 1.02, "ఴ": 1.18}      # letters without a tick take their signs at the right
BAR = {"ఖ": 0.98, "ట": 0.98, "ఱ": 0.98, "ఙ": 0.72, "ఞ": 1.36, "జ": 0.84, "ౙ": 0.84, "బ": 0.74, "ళ": 0.50}                      # where the bar of the sign aa starts
CAP = {"గ": (0.845, 0.92), "ర": (0.84, 0.90), "ఠ": (0.84, 0.90), "ఝ": (0.84, 0.90), "థ": (1.077, 0.91), "ద": (1.077, 0.91), "ధ": (1.077, 0.91), "ౚ": (1.077, 0.91)}      # the sign i as a cap: where it leaves the letter
CURL = {                                                   # the sign i as the letter's own right side, going on
    "చ": lambda k: ca(k, lambda s: curl_up(s, 1.50, 0.42)), "ఛ": lambda k: cha(k, lambda s: curl_up(s, 1.50, 0.42)), "న": lambda k: [curl_i(wave(k), 1.36, 0.16)],
    "త": lambda k: ta(k, lambda s: curl_up(s, 1.52, 0.34)), "శ": lambda k: sha(k, lambda s: curl_up(s, 0.98, 0.16)), "ళ": lambda k: lla(k, lambda s: curl_up(s, 1.26, 0.34))}
RING = {"చ": 0.42, "ఛ": 0.42, "న": 0.16, "త": 0.34, "శ": 0.16, "ళ": 0.34}


def form(c, v, fn):
    n = f"{name(c)}_{v}"; FORMS[n] = (c, v); add(n, None, lambda k: (lambda r: r if isinstance(r, tuple) else (r, {**dict(cx=min(BODY[c][1] + 0.1, 0.8)), **LEAN.get(c, {})}))(fn(k)))


def forms(c):
    fn, x, r, kind = BODY[c]; own = c in PLAIN; tk = lambda k: ([] if own else [tick(k, x)]); b = fn; x0 = x; x = AT.get(c, x)
    if c == "ట": b = lambda k: tta(k) + [k.pen(x0, 1).l(x0 - 0.02, 1.30)]
    if c == "య":                                           # yi has no sign at all, yii only the end of aa
        opened = lambda k: ya(k, lambda s: s.c(1.84, 0.72, 1.68, 0.91, 1.44, 1))
        form(c, "i", opened); form(c, "ii", lambda k: opened(k) + tail(k, r - 0.39, r + 0.42))
    elif c in "జౙ":                                         # i grows out of the upper arm
        up = lambda s: s.c(1.26, 0.55, 1.42, 0.74, 1.42, 1.06).c(1.42, 1.38, 1.27, 1.56, 1.05, 1.56).c(0.88, 1.56, 0.78, 1.47, 0.78, 1.34).c(0.78, 1.21, 0.88, 1.13, 1.02, 1.13).c(1.14, 1.13, 1.26, 1.17, 1.35, 1.24)
        form(c, "i", lambda k: ja(k, up)); form(c, "ii", lambda k: ja(k, up) + [hook(k, 1.12, 1.56, 0.80)])
    elif c in CAP:
        form(c, "i", lambda k: b(k) + [cap_i(k, *CAP[c])]); form(c, "ii", lambda k: b(k) + [cap_i(k, *CAP[c]), hook(k, CAP[c][0] - 0.22, 1.51, 0.80)])
    elif c in CURL:
        form(c, "i", CURL[c]); form(c, "ii", lambda k: CURL[c](k) + [hook(k, RING[c] + 0.36, 1.56, 0.80)])
    elif "arm" in kind and c != "ట":                       # i grows out of the letter's right side
        px = {"మ": 0.10, "వ": 0.10, "ఖ": 0.24, "బ": 0.10, "భ": 0.10, "ల": 0.10}[c]; rr = 1.36 if c == "మ" else r
        end = (lambda k: curl_i(k.pen(0.70, 0.31).c(0.70, 0.12, 0.85, 0, 1.06, 0), rr, px)) if c in "బభ" else (lambda s: curl_i(s, rr, px))
        form(c, "i", lambda k: fn(k, end)); form(c, "ii", lambda k: fn(k, end) + [hook(k, px + 0.36, 1.56, 0.80)])
    else:
        form(c, "i", lambda k: b(k) + [s_i(k, x)]); form(c, "ii", lambda k: b(k) + s_ii(k, x))
    form(c, "e", lambda k: b(k) + [e_hook(k, x)]); form(c, "ee", lambda k: b(k) + [e_hook(k, x), hook(k, x + 0.24, 1.42)]); form(c, "no", lambda k: b(k) + s_no(k, x))
    z = max(r + 0.30, x + 0.92) if r < 1.7 else x + 1.0
    if "cup" in kind:
        form(c, "aa", lambda k: b(k) + tk(k) + tail(k, r - 0.39, r + 0.42))
        form(c, "u", lambda k: b(k) + tk(k) + [cup(k, r - 0.03)]); form(c, "uu", lambda k: b(k) + tk(k) + [cup(k, r - 0.03)] + tail(k, r + 0.35, r + 1.16))
        form(c, "o", lambda k: b(k) + [e_hook(k, x), cup(k, r - 0.03)]); form(c, "oo", lambda k: b(k) + [e_hook(k, x), cup(k, r - 0.03)] + tail(k, r + 0.35, r + 1.16))
        form(c, "au", lambda k: b(k) + tk(k) + s_au(k, r - 0.39, r + 0.64, 0.16))
    elif "ha" in kind:                                      # ha already ends like aa: aa adds a hook on top
        form(c, "aa", lambda k: b(k) + tk(k) + [hook(k, 1.70, 1.0, 0.8)])
        form(c, "u", lambda k: b(k) + tk(k) + [cup(k, 1.955, 0.755)]); form(c, "uu", lambda k: b(k) + tk(k) + [cup(k, 1.955, 0.755)] + tail(k, 2.32, 3.13))
        form(c, "o", lambda k: ha_(k, 1.50) + tk(k) + s_o(k, 1.62, 2.52)); form(c, "oo", lambda k: ha_(k, 1.50) + tk(k) + s_o(k, 1.62, 2.52, True))
        form(c, "au", lambda k: ha_(k, 1.40) + tk(k) + s_au(k, 1.46, 2.40, 0.25))
    else:
        t = (lambda k: fn(k, tall)) if "tall" in kind else b; u = low_cup if "low" in kind else cup; ux = 0.84 if "low" in kind else r - 0.03; ue = 0.58 if "low" in kind else 0.38; uy = {"ఞ": 0.60, "ళ": 0.44, "క": 0.27, "డ": 0.27, "ఢ": 0.27, "శ": 0.27, "ఙ": 0.25}.get(c, 0.46)
        ux = {"ళ": 1.10, "ఙ": 1.41}.get(c, ux); u = u if uy == 0.46 else (lambda k, x: cup(k, x, uy))
        form(c, "aa", lambda k: t(k) + tail(k, BAR.get(c, min(x - 0.42, 0.06)), r + 0.42))
        if c in "జౙ":                                       # u hangs on the upper arm of ja, not on its cup
            u = lambda k, _: k.pen(1.34, 0.79).c(1.34, 0.64, 1.48, 0.55, 1.66, 0.55).c(1.86, 0.55, 1.98, 0.64, 1.98, 0.79).c(1.98, 0.92, 1.90, 1, 1.72, 1); ux, ue = 1.34, 0.38
        form(c, "u", lambda k: b(k) + tk(k) + [u(k, ux)]); form(c, "uu", lambda k: b(k) + tk(k) + [u(k, ux)] + tail(k, ux + ue, ux + ue + (0.81 if ue < 0.5 else 0.84)))
        if "tall" in kind:                                  # everything stays below the arm
            form(c, "o", lambda k: t(k) + low_o(k, r + 0.42)); form(c, "oo", lambda k: t(k) + low_o(k, r + 0.42) + [hook(k, r + 0.52, 0.979, 0.8)])
            form(c, "au", lambda k: t(k) + tail(k, 0.06, r + 0.42) + [k.pen(0.40, 1).c(0.60, 1, 0.70, 0.96, 0.70, 0.87).c(0.70, 0.78, 0.60, 0.74, 0.40, 0.74).l(0.30, 0.74)])
        else:
            form(c, "o", lambda k: b(k) + s_o(k, x, z)); form(c, "oo", lambda k: b(k) + s_o(k, x, z, True)); form(c, "au", lambda k: b(k) + s_au(k, x, z))


def low_o(k, r): return [k.pen(-0.08, 0.75).c(-0.08, 0.92, 0.02, 1, 0.17, 1).c(0.33, 1, 0.42, 0.93, 0.42, 0.79), k.pen(0.42, 0.79).c(0.42, 0.93, 0.54, 1, 0.70, 1).l(r, 1), k.ring(r, 0.755, 0.245, 0.245)]


for _c in CONS:
    forms(_c)

# ---------------------------------------------------------------- the signs alone
for _n, _u, _f in (("aa", 0xC3E, lambda k: tail(k, 0, 0.90)), ("i", 0xC3F, lambda k: [s_i(k, 0.30)]), ("ii", 0xC40, lambda k: s_ii(k, 0.30)), ("u", 0xC41, lambda k: [cup(k, 0)]), ("uu", 0xC42, lambda k: [cup(k, 0)] + tail(k, 0.38, 1.19)),
                   ("e", 0xC46, lambda k: [e_hook(k, 0.42)]), ("ee", 0xC47, lambda k: [e_hook(k, 0.42), hook(k, 0.66, 1.42)]), ("o", 0xC4A, lambda k: s_o(k, 0.46, 1.38)), ("oo", 0xC4B, lambda k: s_o(k, 0.46, 1.38, True)),
                   ("au", 0xC4C, lambda k: s_au(k, 0.42, 1.36)), ("no", 0xC4D, lambda k: s_no(k, 0.36)), ("aim", 0xC48, lambda k: [e_hook(k, 0.42)] + ai_low(k, 0)), ("len", 0xC55, lambda k: [hook(k, 0.17, 1.0)])):
    add(f"uni{_u:04X}", _u, _f)


def ai_low(k, x): f = lambda a, b: (x + a, b); return [k.pen(*f(0.46, -0.32)).c(*f(0.46, -0.48), *f(0.36, -0.56), *f(0.23, -0.56)).c(*f(0.09, -0.56), *f(0, -0.48), *f(0, -0.36)).c(*f(0, -0.24), *f(0.09, -0.16), *f(0.23, -0.16)).c(*f(0.37, -0.16), *f(0.46, -0.24), *f(0.46, -0.36))]


@mark(0xC56, "low")
def ai_mark(k): return [k.ring(0.22, 0.28, 0.23, 0.21), k.pen(-0.01, 0.28).c(-0.01, 0.10, 0.08, 0, 0.26, 0).l(1.02, 0)]


def vocalic(k, x=0.0, long=False):
    s = k.pen(x, 0.98).c(x + 0.52, 0.66, x + 0.84, 0.24, x + 0.84, -0.14).c(x + 0.84, -0.50, x + 0.58, -0.70, x + 0.26, -0.70).c(x - 0.04, -0.70, x - 0.18, -0.58, x - 0.18, -0.42).c(x - 0.18, -0.25, x - 0.05, -0.16, x + 0.13, -0.16).c(x + 0.31, -0.16, x + 0.42, -0.26, x + 0.42, -0.39).c(x + 0.42, -0.52, x + 0.32, -0.62, x + 0.18, -0.70)
    return [s] + (tail(k, x, x + 1.24) if long else [])


@letter(0xC43)
def s_r(k): return vocalic(k), dict(lx=-0.06, rx=0.96, bare=1)


@letter(0xC44)
def s_rr(k): return vocalic(k, long=True), dict(lx=-0.06, rx=1.60, bare=1)


# ---------------------------------------------------------------- independent vowels
def right_curl(k, s, r=1.54): return s.c(r - 0.28, 0, r, 0.18, r, 0.56).c(r, 0.84, r - 0.12, 1, r - 0.30, 1).c(r - 0.46, 1, r - 0.56, 0.90, r - 0.56, 0.77).c(r - 0.56, 0.65, r - 0.48, 0.57, r - 0.37, 0.44).l(0.62, 0.44)


@letter(0xC05)
def a(k): return [right_curl(k, curl(k).c(0, 0.20, 0.30, 0, 0.80, 0))]


@letter(0xC06)
def aa(k): return dense(k, [curl(k).c(0, 0.20, 0.30, 0, 0.80, 0).c(1.20, 0, 1.48, 0.12, 1.48, 0.33).c(1.48, 0.47, 1.34, 0.56, 1.14, 0.57), k.pen(1.14, 0.57).c(1.40, 0.59, 1.52, 0.70, 1.52, 0.80).c(1.52, 0.92, 1.42, 1, 1.26, 1).c(1.09, 1, 0.98, 0.92, 0.98, 0.79).c(0.98, 0.66, 1.08, 0.56, 1.22, 0.42).l(0.62, 0.42)])


@letter(0xC07)
def i(k): a, b = humps(k); return [a, sweep(k, b)]


def eight(k, x): return [k.pen(x + 0.04, 0.81).c(x + 0.09, 0.93, x + 0.17, 1, x + 0.30, 1).c(x + 0.46, 1, x + 0.55, 0.93, x + 0.55, 0.81).c(x + 0.55, 0.66, x + 0.40, 0.58, x + 0.20, 0.55).c(x + 0.46, 0.53, x + 0.59, 0.42, x + 0.59, 0.26).c(x + 0.59, 0.10, x + 0.48, 0, x + 0.32, 0).c(x + 0.16, 0, x + 0.05, 0.09, x + 0.05, 0.23).c(x + 0.05, 0.36, x + 0.15, 0.46, x + 0.30, 0.52)]


@letter(0xC08)
def ii(k): return [k.ring(0.70, 0.5, 0.54, 0.5), k.pen(0, 0.55).l(1.72, 0.55)] + eight(k, 1.44) + [tick(k, 0.64)]


def u_(k, r=1.52):
    a, _ = dda_(k, end=(1.22, 0.87)); return a, low_right(k), k.pen(-0.06, 0.61).l(r, 0.61)


@letter(0xC09)
def u(k): return dense(k, [*u_(k), k.pen(0.74, 1).l(0.72, 1.28)], 0.0040)


@letter(0xC0A)
def uu(k): return dense(k, [*u_(k, 1.62), k.pen(0.54, 1).l(0.52, 1.28), k.pen(0.92, 1).l(0.90, 1.28), k.pen(1.62, 0.61).c(1.72, 0.61, 1.82, 0.58, 1.90, 0.55)] + eight(k, 1.70), 0.0040)


@letter(0xC0B)
def r(k): return ba(k) + [cup(k, 1.43), cup(k, 2.17)]


@letter(0xC60)
def rr(k): return r(k) + tail(k, 2.58, 3.39)


def l_(k): a, b = humps(k); return a, b.c(1.15, 1, 1.26, 0.91, 1.26, 0.77).c(1.26, 0.48, 0.80, 0.44, 0.80, 0.10).c(0.80, -0.12, 0.97, -0.26, 1.22, -0.26).c(1.58, -0.26, 1.82, 0.02, 1.82, 0.42)


@letter(0xC0C)
def l(k): a, b = l_(k); return [a, b.c(1.82, 0.70, 1.68, 0.88, 1.46, 1)]


@letter(0xC61)
def ll(k): a, b = l_(k); return [a, b.c(1.82, 0.70, 1.68, 0.88, 1.46, 1)] + tail(k, 1.46, 2.24)


@letter(0xC0E)
def e(k): return [loop(k).c(1.26, 0, 1.37, 0.18, 1.37, 0.42).c(1.37, 0.86, 1.02, 1.24, 0.54, 1.38)]


@letter(0xC0F)
def ee(k): return [loop(k).c(1.26, 0, 1.37, 0.18, 1.37, 0.42).c(1.37, 0.86, 1.02, 1.24, 0.54, 1.38), k.pen(0.40, 1.08).c(0.28, 1.24, 0.22, 1.36, 0.22, 1.50).c(0.22, 1.65, 0.33, 1.74, 0.54, 1.72)]


@letter(0xC10)
def ai(k):
    a, b = humps(k); return dense(k, [a, b.c(1.24, 1, 1.40, 0.80, 1.40, 0.48).c(1.40, 0.18, 1.28, 0, 1.04, 0).c(0.70, 0, 0.66, 0.50, 0.32, 0.50).c(0.13, 0.50, 0, 0.40, 0, 0.25).c(0, 0.10, 0.13, 0, 0.32, 0).c(0.48, 0, 0.60, 0.06, 0.68, 0.20)])


def o_(k): return [zed(k), k.pen(0.70, 0.31).c(0.70, 0.12, 0.86, 0, 1.06, 0).c(1.32, 0, 1.44, 0.12, 1.44, 0.30).c(1.44, 0.42, 1.36, 0.52, 1.24, 0.60)]


@letter(0xC12)
def o(k): return o_(k)


@letter(0xC13)
def oo(k): return o_(k) + [hook(k, 0.36, 1.0, 1.0)]


@letter(0xC14)
def au(k): return o_(k) + s_au(k, 0.42, 1.36)


# ---------------------------------------------------------------- digits and other signs
@letter(0xC66)
def d0(k): return [k.ring(0.56, 0.62, 0.56, 0.62)]


def high(k, st): return moved(st, 1, 1.24, 0, k.b * (1 - 1.24))      # figures are taller than letters


@letter(0xC67)
def d1(k): return high(k, ga_(k, 1.12))


@letter(0xC68)
def d2(k): return high(k, [k.pen(0, 0).l(0.76, 0).c(1.22, 0, 1.44, 0.22, 1.44, 0.52).c(1.44, 0.84, 1.24, 1, 0.92, 1).c(0.72, 1, 0.62, 0.92, 0.62, 0.78).c(0.62, 0.66, 0.70, 0.58, 0.84, 0.58).c(0.98, 0.58, 1.08, 0.67, 1.08, 0.79).c(1.08, 0.87, 1.05, 0.93, 0.98, 0.99)])


@letter(0xC69)
def d3(k): return high(k, [k.pen(0.03, 0.88).c(0.18, 0.96, 0.34, 1, 0.52, 1).c(0.82, 1, 0.96, 0.91, 0.96, 0.76).c(0.96, 0.60, 0.82, 0.53, 0.62, 0.53).l(0.46, 0.53), k.pen(0.62, 0.53).c(0.84, 0.53, 0.98, 0.44, 0.98, 0.27).c(0.98, 0.09, 0.82, 0, 0.52, 0).c(0.32, 0, 0.14, 0.06, 0.02, 0.17)])


@letter(0xC6A)
def d4(k): return high(k, [k.pen(0.36, 1).c(0.12, 0.92, 0, 0.82, 0, 0.67).c(0, 0.50, 0.22, 0.42, 0.62, 0.42).c(1.02, 0.42, 1.20, 0.52, 1.20, 0.68).c(1.20, 0.82, 1.10, 0.92, 0.88, 1), k.ring(0.62, 0.21, 0.33, 0.21)])


@letter(0xC6B)
def d5(k): return high(k, [k.pen(0.02, 0.92).c(0.18, 0.98, 0.32, 1, 0.48, 1).c(0.86, 1, 1.04, 0.80, 1.04, 0.50).c(1.04, 0.20, 0.86, 0, 0.48, 0).c(0.30, 0, 0.14, 0.05, 0.02, 0.13), k.pen(1.18, 0.99).c(1.32, 0.90, 1.38, 0.80, 1.38, 0.70).c(1.38, 0.58, 1.30, 0.50, 1.16, 0.50).l(1.05, 0.50), k.pen(1.16, 0.50).c(1.30, 0.50, 1.38, 0.42, 1.38, 0.30).c(1.38, 0.20, 1.32, 0.10, 1.18, 0.01)])


@letter(0xC6C)
def d6(k): return high(k, [k.pen(0.52, 1).c(0.18, 1, 0, 0.90, 0, 0.75).c(0, 0.60, 0.12, 0.54, 0.38, 0.54).l(0.88, 0.54), k.pen(0.38, 0.54).c(0.12, 0.54, 0, 0.44, 0, 0.27).c(0, 0.09, 0.16, 0, 0.46, 0).l(1.40, 0)])


@letter(0xC6D)
def d7(k): return high(k, [k.pen(0.09, 0.74).c(0.11, 0.91, 0.28, 1, 0.55, 1).c(0.84, 1, 0.98, 0.90, 0.98, 0.76).c(0.98, 0.52, 0, 0.58, 0, 0.28).c(0, 0.09, 0.18, 0, 0.52, 0).c(0.84, 0, 1.02, 0.10, 1.02, 0.28).c(1.02, 0.33, 1.01, 0.37, 0.98, 0.42)])


@letter(0xC6E)
def d8(k): return high(k, [k.pen(0.26, 0.96).c(0.08, 0.80, 0, 0.62, 0, 0.44).c(0, 0.18, 0.20, 0, 0.54, 0).c(0.90, 0, 1.10, 0.18, 1.10, 0.46).c(1.10, 0.72, 1.00, 0.90, 0.80, 1), k.pen(0.80, 1).l(1.62, 1)])


@letter(0xC6F)
def d9(k): return high(k, [k.pen(1.46, 1).l(0.50, 1).c(0.18, 1, 0, 0.94, 0, 0.78).c(0, 0.62, 0.14, 0.55, 0.42, 0.55).l(0.92, 0.55), k.pen(0.42, 0.55).c(0.14, 0.55, 0, 0.46, 0, 0.28).c(0, 0.10, 0.14, 0, 0.42, 0).l(0.54, 0)])


@letter(0xC02)
def anusvara(k): return [k.ring(0.42, 0.42, 0.42, 0.42)]


@letter(0xC03)
def visarga(k): return [k.ring(0.21, 0.18, 0.21, 0.20), k.ring(0.21, 0.84, 0.21, 0.20)]


@letter(0xC01)
def half(k): return [k.pen(0.48, 0.90).c(0.18, 0.90, 0, 0.72, 0, 0.45).c(0, 0.18, 0.18, 0, 0.48, 0)]


@mark(0xC00, "high")
def nasal(k): return [k.pen(-0.24, 0.24).c(-0.20, 0.08, -0.12, 0, 0, 0).c(0.12, 0, 0.20, 0.08, 0.24, 0.24), k.spot(0, 0.30, 0.80)]


@mark(0xC04, "high")
def ring_up(k): return [k.ring(0, 0.18, 0.17, 0.17)]


def l_low(k): a, b = l_(k); return at(k, [a, b], -0.90, 0.14, 0.62)      # vocalic l hanging below: its own letter, small


@mark(0xC62, "low")
def s_l(k): return l_low(k)


@mark(0xC63, "low")
def s_ll(k): return l_low(k) + [k.pen(0.22, 0.40).l(0.86, 0.40), k.ring(0.86, 0.23, 0.18, 0.17)]


@mark(0xC3C, "low")
def nukta(k): return [k.ring(0, 0.16, 0.16, 0.16)]


@letter(0xC3D)
def avagraha(k): return [k.pen(0.07, 0.68).c(0.07, 0.88, 0.19, 1, 0.36, 1).c(0.56, 1, 0.68, 0.90, 0.68, 0.77).c(0.68, 0.51, 0.02, 0.55, 0.02, 0.24).c(0.02, 0.08, 0.14, 0, 0.34, 0).l(1.22, 0)]


def over(k, x): return at(k, [k.pen(x - 0.42, 1.55).l(x + 0.42, 1.55), k.ring(x + 0.42, 1.76, 0.21, 0.21)], 0)      # the sign over tsa and dza


@letter(0xC58)
def tsa(k): return ca(k) + over(k, 0.66) + [k.pen(0.72, 1).l(0.72, 1.14)]


@letter(0xC59)
def dza(k): return ja(k) + moved(over(k, 0.60), dy=-0.24 * k.h)


@letter(0xC5C)
def shrii_old(k): return sha(k) + s_ii(k, 0.56) + [k.pen(-0.10, -0.12).c(0.10, -0.38, 0.32, -0.48, 0.58, -0.48).c(0.88, -0.48, 1.10, -0.36, 1.28, -0.10)]


@letter(0xC5D)
def n_end(k): return high(k, [k.pen(1.10, 1).l(0.34, 1).c(0.12, 1, 0, 0.93, 0, 0.83).c(0, 0.74, 0.12, 0.68, 0.32, 0.68).l(0.76, 0.68), k.pen(0.32, 0.68).c(0.12, 0.68, 0, 0.61, 0, 0.52).c(0, 0.42, 0.12, 0.36, 0.32, 0.36).l(0.76, 0.36), k.pen(0.32, 0.36).c(0.12, 0.36, 0, 0.29, 0, 0.18).c(0, 0.06, 0.12, 0, 0.32, 0).l(0.76, 0)])


@letter(0xC77)
def siddham(k): return [k.pen(1.28, 0.66).c(1.20, 0.52, 1.06, 0.50, 1.00, 0.60).c(0.90, 0.78, 1.02, 0.96, 1.22, 0.96).c(1.48, 0.96, 1.62, 0.80, 1.62, 0.60).c(1.62, 0.34, 1.40, 0.18, 1.12, 0.18).c(0.76, 0.18, 0.52, 0.42, 0.52, 0.76).c(0.52, 1.14, 0.82, 1.40, 1.24, 1.40).c(1.74, 1.40, 2.06, 1.08, 2.06, 0.62).c(2.06, 0.10, 1.66, -0.24, 1.10, -0.24).c(0.42, -0.24, 0, 0.22, 0, 1.00)]


@letter(0xC78)
def f0(k): return [k.ring(0.52, 0.80, 0.52, 0.52), k.pen(0.86, 0.40).c(1.06, 0.26, 1.08, 0.02, 0.88, -0.10).l(0.66, -0.22)]


@letter(0xC79)
def f1(k): return [k.stem(0, 1.24)]


@letter(0xC7A)
def f2(k): return [k.pen(0, 1.24).l(0, 0.86).c(0, 0.62, 0.12, 0.50, 0.34, 0.50).c(0.52, 0.50, 0.62, 0.62, 0.65, 0.80), k.stem(0.66, 1.24)]


@letter(0xC7B)
def f3(k): return [k.pen(0, 1.24).l(0, 0.86).c(0, 0.62, 0.11, 0.50, 0.28, 0.50).c(0.46, 0.50, 0.57, 0.62, 0.57, 0.86).l(0.57, 1.24), k.pen(0.57, 0.86).c(0.57, 0.62, 0.68, 0.50, 0.85, 0.50).c(1.02, 0.50, 1.10, 0.62, 1.13, 0.80), k.stem(1.14, 1.24)]


@letter(0xC7C)
def g1(k): return [k.pen(0, 0.62).l(1.10, 0.62)]


@letter(0xC7D)
def g2(k): return [k.pen(0, 1).l(0.60, 1).c(0.86, 1, 0.98, 0.91, 0.98, 0.78).c(0.98, 0.50, 0, 0.60, 0, 0.24).c(0, 0.08, 0.12, 0, 0.34, 0).l(1.22, 0)]


@letter(0xC7E)
def g3(k): return high(k, [k.pen(0, 1).l(0.62, 1).c(0.84, 1, 0.94, 0.94, 0.94, 0.86).c(0.94, 0.68, 0, 0.80, 0, 0.60).c(0, 0.52, 0.12, 0.48, 0.34, 0.48).l(0.62, 0.48).c(0.84, 0.48, 0.94, 0.43, 0.94, 0.35).c(0.94, 0.20, 0, 0.32, 0, 0.12).c(0, 0.04, 0.12, 0, 0.34, 0).l(1.12, 0)])


@letter(0xC7F)
def tuumu(k): return [curl(k).c(0, 0.18, 0.24, 0, 0.62, 0).c(1.06, 0, 1.34, 0.22, 1.56, 0.66)]


@letter(0x25CC)
def circle(k):
    import math
    return [k.spot(0.46 + 0.42 * math.cos(t * math.pi / 6), 0.50 + 0.42 * math.sin(t * math.pi / 6), 0.52) for t in range(12)], dict(cx=0.46, bare=1)


# ---------------------------------------------------------------- the second letter of a joined group
SMALL = 0.64
for _c in "ఖగఘఙజఝఞటఠడఢణథదధఱషహఴ":
    mark(None, "low", name(_c) + ".low")(lambda k, c=_c: at(k, BODY[c][0](k) + ([k.pen(BODY[c][1], 1).l(BODY[c][1] - 0.02, 1.30)] if c == "ట" else []), 0, 0, SMALL))


@mark(None, "low", "uni0C24.low")
def ta_low(k): return [k.ring(0.94, 0.28, 0.23, 0.22), k.pen(0, 0).l(0.88, 0).c(1.07, 0, 1.17, 0.10, 1.17, 0.28)]


@mark(None, "low", "uni0C30.low")
def ra_low(k): return [k.pen(-0.12, 0.42).c(0.10, 0.12, 0.34, 0, 0.66, 0).c(0.98, 0, 1.22, 0.14, 1.40, 0.42)]


@mark(None, "low", "uni0C30.low.narrow")
def ra_narrow(k): return at(k, ra_low(k), 0, 0, 0.72, 0.9)      # beside the tail of ssa


@mark(None, "low", "uni0C32.low")
def la_low(k): return [k.pen(0.12, 0).c(0.02, 0.10, -0.02, 0.18, -0.02, 0.27).c(-0.02, 0.44, 0.10, 0.54, 0.27, 0.54).c(0.45, 0.54, 0.55, 0.46, 0.55, 0.30), k.pen(0.55, 0.30).c(0.55, 0.46, 0.66, 0.54, 0.83, 0.54).c(1.00, 0.54, 1.12, 0.44, 1.12, 0.27).c(1.12, 0.18, 1.08, 0.10, 0.98, 0)]


SIDE = []


def side(c, adv=0.84):
    """Drawn from the end of the first letter: x = 0 there."""
    def deco(fn): SIDE.append(c); add(name(c) + ".side", None, lambda k: (moved(fn(k), width=k.sw / k.W), dict(lx=-0.0012 * k.up, rx=adv, bare=1, cx=0.1))); return fn
    return deco


def long_arm(s, r=0.72, b=-0.79, e=-0.06): return s.c(r - 0.10, b, r, b + 0.16, r, b + 0.42).c(r, 0.20, e + 0.40, 0.74, e, 0.98)
def low_loop(k, x=-0.40, y=-0.79): f = lambda a, b: (x + a * 0.70, y + b * 0.68); return k.pen(*f(0.69, 0.25)).c(*f(0.61, 0.08), *f(0.50, 0), *f(0.32, 0)).c(*f(0.13, 0), *f(0, 0.11), *f(0, 0.28)).c(*f(0, 0.46), *f(0.14, 0.565), *f(0.33, 0.565)).c(*f(0.66, 0.565), *f(0.68, 0), *f(1.10, 0))


@side("ప")
def pa_s(k): return [long_arm(low_loop(k))]


@side("ఫ")
def pha_s(k): return [long_arm(low_loop(k)), nib(k, 0.06, -0.68, -1.02)]


def zed_s(k): return at(k, [zed(k)], -0.45, -0.82, 0.66)


def notch_arm(k, r=0.74, x=0.0, b=-0.82): return k.pen(x, b + 0.21).c(x, b + 0.08, x + 0.12, b, x + 0.28, b).c(r - 0.12, b, r, b + 0.18, r, b + 0.46).c(r, 0.20, 0.32, 0.74, -0.06, 0.98)


@side("బ")
def ba_s(k): return zed_s(k) + [notch_arm(k)]


@side("భ")
def bha_s(k): return zed_s(k) + [notch_arm(k), nib(k, 0.0, -0.70, -1.02)]


def ca_low(k): return at(k, [ca_(k)], -0.50, -0.82, 0.68)


@side("చ")
def ca_s(k): return ca_low(k) + [notch_arm(k, 0.76, 0.0)]


@side("ఛ")
def cha_s(k): return ca_s(k) + [nib(k, 0.0, -0.70, -1.02)]


@side("క", 0.80)
def ka_s(k): return [k.pen(-0.10, 0.97).c(0.10, 0.72, 0.14, 0.44, 0.04, 0.12).c(-0.04, -0.12, -0.22, -0.26, -0.22, -0.46).c(-0.22, -0.64, -0.08, -0.74, 0.12, -0.74).c(0.34, -0.74, 0.48, -0.62, 0.48, -0.42).c(0.48, -0.26, 0.38, -0.12, 0.20, -0.02).l(0.72, -0.02)]


@side("మ", 0.80)
def ma_s(k): return [k.pen(0.0, 0.97).c(0.28, 0.76, 0.40, 0.44, 0.24, 0.14).c(0.10, -0.10, -0.22, -0.18, -0.22, -0.48).c(-0.22, -0.68, -0.04, -0.80, 0.24, -0.80).c(0.46, -0.80, 0.62, -0.74, 0.74, -0.60), k.ring(0.20, -0.28, 0.23, 0.21)]


@side("య", 0.94)
def ya_s(k): return [k.pen(0.74, 0.52).c(0.82, 0.80, 0.68, 0.97, 0.46, 0.97).c(0.24, 0.97, 0.10, 0.84, 0.10, 0.66).c(0.10, 0.26, 0.86, 0.04, 0.86, -0.40).c(0.86, -0.64, 0.66, -0.78, 0.36, -0.78).c(0.02, -0.78, -0.22, -0.72, -0.22, -0.54).c(-0.22, -0.36, 0.20, -0.40, 0.20, -0.20).c(0.20, -0.10, 0.10, -0.05, -0.02, -0.05).c(-0.14, -0.05, -0.24, -0.11, -0.26, -0.22)]


@side("వ", 0.98)
def va_s(k): return [k.pen(0.76, 0.52).c(0.84, 0.80, 0.70, 0.97, 0.48, 0.97).c(0.26, 0.97, 0.12, 0.84, 0.12, 0.66).c(0.12, 0.26, 0.90, 0.04, 0.90, -0.38).c(0.90, -0.62, 0.74, -0.74, 0.52, -0.74).c(0.20, -0.74, 0.16, -0.34, -0.10, -0.34).c(-0.26, -0.34, -0.36, -0.42, -0.36, -0.54).c(-0.36, -0.66, -0.26, -0.74, -0.12, -0.74).c(0.0, -0.74, 0.08, -0.70, 0.14, -0.63)]


@side("ళ")
def lla_s(k): return [k.pen(-0.06, 0.98).c(0.40, 0.72, 0.68, 0.40, 0.68, 0.04).c(0.68, -0.32, 0.50, -0.57, 0.17, -0.57).c(-0.16, -0.57, -0.33, -0.48, -0.33, -0.32), k.ring(-0.08, -0.31, 0.21, 0.17), k.ring(0.24, -0.74, 0.24, 0.16)]


@side("శ", 0.80)
def sha_s(k): return [k.pen(-0.42, -0.58).c(-0.42, -0.36, -0.28, -0.20, 0.0, -0.20).c(0.34, -0.20, 0.56, -0.34, 0.56, -0.52).c(0.56, -0.68, 0.42, -0.78, 0.24, -0.78).c(0.04, -0.78, -0.06, -0.68, -0.06, -0.55).c(-0.06, -0.26, 0.48, 0.0, 0.48, 0.42).c(0.48, 0.66, 0.30, 0.86, -0.02, 0.98)]


@side("స")
def sa_s(k): f = lambda a, b: (-0.42 + a * 0.74, -0.74 + b * 0.72); return [long_arm(k.pen(*f(0.21, 0)).c(*f(0.11, 0.09), *f(0.05, 0.19), *f(0.05, 0.30)).c(*f(0.05, 0.46), *f(0.16, 0.57), *f(0.32, 0.57)).c(*f(0.64, 0.57), *f(0.66, 0), *f(1.04, 0)))]


@side("న", 0.90)
def na_s(k): return [k.pen(-0.06, 0.98).c(0.34, 0.72, 0.60, 0.32, 0.60, -0.06).c(0.60, -0.46, 0.28, -0.72, -0.08, -0.72).c(-0.32, -0.72, -0.44, -0.63, -0.44, -0.49).c(-0.44, -0.34, -0.28, -0.24, -0.06, -0.24).c(0.34, -0.24, 0.36, -0.78, 0.70, -0.78).c(0.78, -0.78, 0.83, -0.74, 0.87, -0.68)]


# ---------------------------------------------------------------- font rules
LOW = [n[:-4] for n in MARKS if n.endswith(".low")]
EXIT = {}
ATTACHED = {n for n in MARKS}
JOINED = {}


def features(met, k):
    v = "uni0C4D"; L = ["feature blwf {"]
    L += [f" sub {v} {n} by {n}.low;" for n in LOW] + [f" sub {v} {name(c)} by {name(c)}.side;" for c in SIDE] + ["} blwf;", "feature psts {"]
    L += [f" sub {name(c)} {name(SIGN[v])} by {n};" for n, (c, v) in FORMS.items()]
    L += [" sub [uni0C37 " + " ".join(n for n, (c, _) in FORMS.items() if c == "ష") + "] uni0C30.low' by uni0C30.low.narrow;"] + ["} psts;"]
    return "\n".join(L) + "\n"


def mark_code(at, box, p):
    import sys
    return hg.mark_code(sys.modules[__name__], at, box, p)
