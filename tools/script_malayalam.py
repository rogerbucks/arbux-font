"""Arbux Malayalam: original drawings for the Malayalam script.

A labelled preview until native readers approve it (docs/overseas-scripts.md). What every character must look like: docs/scripts/malayalam.txt.
Letters stand on the line and are as tall as the Latin small letters with their stems. Nearly all of them are rows of round arches, so a letter is
written here as a row: L().stem(0.80).right(1.56) is na. Units: x and y are both 1 from the foot line to the top line. x is 0 at the left edge.
Joined letters: the 68 that most modern fonts join. All others keep the sign for "no vowel" between them, as in today's print.
"""
import hanging as hg
from hanging import moved
from script_tamil import K as _K
from script_tamil import at, line


class K(_K):
    def __init__(self, P):
        super().__init__(P); self.q *= 0.93


LETTERS, MARKS, _letter, mark, _add = hg.alphabet(K)
COMPOSED = {}
METRICS = (1010, -480)
SPACE = 0.80
SIDES = 0.92                                               # side space, as a factor of Arbux Sans
LOW = -0.54                                                # the foot line of what stands below a letter


def height(P): return K(P).T
def name(c): return f"uni{ord(c):04X}"


def add(n, u, fn):
    def bare(k): r = fn(k); st, at_ = r if isinstance(r, tuple) else (r, {}); return st, {"nohead": 1, "xs": hg.span(st)[1] / k.q - 0.10, "cx": sum(hg.span(st)) / 2 / k.q, **at_}      # the sign for "no vowel" stands at the upper right
    _add(n, u, bare)


def letter(u, n=None):
    def deco(fn): add(n or name(chr(u)), u, fn); return fn
    return deco


def heel(k): return 0.4 * k.w / k.h      # how high a slanting foot ends on a flat line, so that its corner stands on the line's lower edge


def flat(k, s, x, *to, y=0.0):
    """A slanting foot turns at x, on the line, and runs on to the right."""
    s = s.c(x - 0.02, y + 0.012, x + 0.01, y, x + 0.11, y); return line(k, (x + 0.11, y), *to, s=s) if len(to) > 1 else s.l(*(to[0] if to else (x + 0.30, y)))


# ---------------------------------------------------------------- a row of arches
class Row:
    """Strokes drawn from left to right. x0, y0: where the next arch begins, upright. An arch rises there, reaches the top line and comes down at x1."""

    def __init__(self, k, s, x0, y0, out=()): self.k, self.s, self.x0, self.y0, self.out = k, s, x0, y0, list(out)

    def end(self): return self.out + [self.s] if self.s else self.out
    def __add__(self, more): return self.end() + more

    def arch(self, x1, y1=0.55, top=1.0):
        x0, y0 = self.x0, self.y0; m = (x0 + x1) / 2; f = 0.56; self.x1 = x1
        self.s = self.s.c(x0, y0 + f * (top - y0), m - f * (m - x0), top, m, top).c(m + f * (x1 - m), top, x1, y1 + f * (top - y1), x1, y1); return self

    def right(self, x1):
        """The last arch: its foot turns in."""
        self.arch(x1, 0.52); self.s = self.s.c(x1, 0.32, x1 - 0.11, 0.15, x1 - 0.31, 0.03); return self.end()

    def base(self, x1, *to):
        """The last arch, whose foot turns out into a flat line and what follows it."""
        self.arch(x1, 0.50); self.s = self.s.c(x1, 0.29, x1 - 0.08, 0.16, x1 - 0.16, 0.07); self.s = flat(self.k, self.s, x1 - 0.21, *to); return self.end()

    def stem(self, x1, foot=0.0):
        self.arch(x1, 0.60); self.out.append(self.s.l(x1, foot)); self.s = self.k.pen(x1, 0.60); self.x0, self.y0 = x1, 0.60; return self

    def loop(self, x1, w=0.60, low=0.0):
        """Down at x1, round to the left and up again: the next arch crosses this one."""
        self.arch(x1, 0.48 + low / 2); a = x1 - w; m = x1 - w / 2; y = self.y0 = 0.46 + low / 2; b = 0.44 * (y - low)
        self.s = self.s.c(x1, low + b, m + 0.28 * w, low, m, low).c(m - 0.28 * w, low, a, low + b, a, y); self.x0 = a; return self

    def cup(self, x1, x2):
        """Down at x1, a cup, and up at x2."""
        self.arch(x1, 0.50); m = (x1 + x2) / 2; f = 0.56; self.s = self.s.c(x1, 0.22, m - f * (m - x1), 0, m, 0).c(m + f * (x2 - m), 0, x2, 0.22, x2, 0.50); self.x0, self.y0 = x2, 0.50; return self

    def mast(self):
        """After a cup: up to the top as a stem, and a new cup begins at it."""
        x = self.x0; self.out.append(self.s.l(x, 1)); self.s = self.k.pen(x, 0.44); return self

    def last_cup(self, x2):
        x = self.x0; m = (x + x2) / 2; f = 0.56; self.s = self.s.c(x, 0.19, m - f * (m - x), 0, m, 0).c(m + f * (x2 - m), 0, x2, 0.22, x2, 0.50).c(x2, 0.71, x2 - 0.10, 0.87, x2 - 0.27, 0.985); return self.end()

    def lip(self):
        """After a cup: its right side turns in at the top."""
        x2 = self.x0; self.s = self.s.c(x2, 0.71, x2 - 0.10, 0.87, x2 - 0.27, 0.985); return self.end()

    def three(self, r, end=0.46):
        """An arch that ends like a 3."""
        self.lobe(r); s = self.low_lobe(r); self.s = s.l(r - end, 0) if end < 0.4 else s.c(r - 0.37, 0, r - 0.41, 0.015, r - end, 0.05); return self.end()

    def lobe(self, r):
        x0, y0 = self.x0, self.y0; m = x0 + 0.52 * (r - x0); u = r - 0.03; self.out.append(self.s.c(x0, y0 + 0.56 * (1 - y0), m - 0.56 * (m - x0), 1, m, 1).c(m + 0.56 * (u - m), 1, u, 0.93, u, 0.775).c(u, 0.62, u - 0.11, 0.53, u - 0.27, 0.53).l(r - 0.42, 0.53))

    def low_lobe(self, r): return self.k.pen(r - 0.26, 0.53).c(r - 0.10, 0.53, r, 0.42, r, 0.27).c(r, 0.10, r - 0.12, 0, r - 0.31, 0)

    def three_loop(self, r, w):
        """The same, and its lower end runs on to the left and up into the next arch."""
        self.lobe(r); a = r - w; self.s = self.low_lobe(r).c(r - 0.31 - 0.56 * (w - 0.31), 0, a, 0.20, a, 0.46); self.x0, self.y0 = a, 0.46; return self

    def ring(self, r, tail=False):
        """The last arch, which ends in a ring inside it."""
        self.arch(r, 0.42); self.s = self.s.c(r, 0.16, r - 0.14, 0, r - 0.38, 0).c(r - 0.60, 0, r - 0.73, 0.14, r - 0.73, 0.34).c(r - 0.73, 0.55, r - 0.58, 0.68, r - 0.38, 0.68).c(r - 0.23, 0.68, r - 0.09, 0.61, r - 0.025, 0.52); return self.end()

    def ring_tail(self, r):
        """The same ring, whose stroke runs on to the right, down and back under the letter."""
        self.arch(r, 0.42); self.s = self.s.c(r, 0.16, r - 0.14, 0, r - 0.36, 0).c(r - 0.58, 0, r - 0.71, 0.14, r - 0.71, 0.34).c(r - 0.71, 0.55, r - 0.56, 0.68, r - 0.33, 0.68).c(r + 0.06, 0.68, r + 0.32, 0.46, r + 0.32, 0.14).c(r + 0.32, -0.22, r + 0.02, -0.42, r - 0.34, -0.42).c(r - 0.48, -0.42, r - 0.60, -0.38, r - 0.70, -0.31); return self.end()

    def flag(self, r):
        """The last arch of a final consonant: a ring whose stroke crosses the top and ends in a small flag."""
        self.arch(r, 0.42); self.s = self.s.c(r, 0.15, r - 0.13, 0, r - 0.34, 0).c(r - 0.55, 0, r - 0.68, 0.15, r - 0.68, 0.36).c(r - 0.68, 0.64, r - 0.51, 0.79, r - 0.38, 0.98).c(r - 0.20, 1.24, r - 0.26, 1.43, r - 0.60, 1.42); return self.end()

    def rise(self, r):
        """The same ring, whose stroke leaves to the upper right: the digits 4 and 9."""
        self.arch(r, 0.42); self.s = self.s.c(r, 0.15, r - 0.13, 0, r - 0.34, 0).c(r - 0.55, 0, r - 0.68, 0.15, r - 0.68, 0.36).c(r - 0.68, 0.66, r - 0.40, 0.82, r - 0.14, 1.02).c(r + 0.03, 1.15, r + 0.10, 1.25, r + 0.13, 1.40); return self.end()

    def sweep(self, x1, to, low=-0.42):
        """The last arch, large: it goes on below the line and back to the left."""
        self.arch(x1, 0.44); self.s = self.s.c(x1, -0.06, x1 - 0.36 * (x1 - to), low, to + 0.16, low).c(to + 0.10, low, to + 0.05, low + 0.01, to, low + 0.03); return self.end()


def L(k, x=0.0): return Row(k, k.pen(x + 0.33, 0.03).c(x + 0.11, 0.15, x, 0.33, x, 0.52), x, 0.52)
def six_pen(k, x=0.0): return k.pen(x + 0.06, 0.40).c(x + 0.12, 0.49, x + 0.21, 0.53, x + 0.32, 0.53).c(x + 0.52, 0.53, x + 0.64, 0.42, x + 0.64, 0.265).c(x + 0.64, 0.10, x + 0.52, 0, x + 0.33, 0).c(x + 0.12, 0, x, 0.16, x, 0.42)
def six(k, x=0.0): return Row(k, six_pen(k, x), x, 0.42)
def raised(k, lo=0.26, hi=0.73, w=0.54):
    """A smaller ring, held above the line."""
    m = (lo + hi) / 2; h = hi - lo; return Row(k, k.pen(0.045, m + 0.10 * h).c(0.10, m + 0.40 * h, 0.17, hi, 0.27, hi).c(0.27 + 0.56 * (w - 0.27), hi, w, m + 0.28 * h, w, m).c(w, m - 0.28 * h, 0.27 + 0.56 * (w - 0.27), lo, 0.28, lo).c(0.10, lo, 0, m - 0.24 * h, 0, m + 0.06 * h), 0, m + 0.06 * h)
def open_cup(k, x1, x=0.0):
    """A cup that opens at the upper left."""
    m = x + (x1 - x) * 0.5; return Row(k, k.pen(x + 0.32, 0.985).c(x + 0.11, 0.85, x, 0.68, x, 0.49).c(x, 0.20, m - 0.56 * (m - x), 0, m, 0).c(m + 0.56 * (x1 - m), 0, x1, 0.21, x1, 0.50), x1, 0.50)
def small_L(k, x=0.0, *to):
    """The small horseshoe of pa and its flat foot line."""
    return [flat(k, k.pen(x + 0.22, 0.02).c(x + 0.07, 0.11, x, 0.22, x, 0.34).c(x, 0.53, x + 0.13, 0.65, x + 0.32, 0.65).c(x + 0.51, 0.65, x + 0.64, 0.53, x + 0.64, 0.34).c(x + 0.64, 0.21, x + 0.60, 0.13, x + 0.55, 0.07), x + 0.50, *to)]
def rounded(k, x0, x1, foot, *to):
    """A gate with a round top between x0 and x1. It comes from the end of the foot line and goes down at x0."""
    m = (x0 + x1) / 2; return line(k, *foot, (x1, 0.58)).c(x1, 0.82, m + 0.58 * (x1 - m), 1, m, 1).c(m - 0.58 * (m - x0), 1, x0, 0.82, x0, 0.58).l(x0, to[0] if to else 0)


# ---------------------------------------------------------------- vowels
def a_(k): return L(k).three_loop(1.14, 0.66).stem(1.62)


@letter(0xD05)
def a(k): return a_(k).ring(2.56)


@letter(0xD06)
def aa(k): return a_(k).ring_tail(2.56)


def foot2(k, s, r, y=0.0, low=-0.38, m=None):
    """A flat line to the left, a round turn, and a second line below it to r."""
    h = (y - low) / 2; return s.l(0.24, y).c(0.08, y, 0, y - 0.42 * h, 0, y - h).c(0, low + 0.42 * h, 0.08, low, 0.24, low).l(r, low)


def i_(k): r = raised(k).stem(0.90, 0.28); r.arch(1.64, 0.52); return r.out + [foot2(k, r.s.c(1.64, 0.18, 1.44, 0, 1.12, 0), 1.72)]
def u_(k): r = raised(k).arch(1.13, 0.52); return [foot2(k, r.s.c(1.13, 0.20, 0.96, 0, 0.68, 0), 1.15)]
def au_(k, x=0.0): return [k.pen(x + 0.09, 0.45).c(x + 0.03, 0.53, x, 0.62, x, 0.71).c(x, 0.89, x + 0.12, 1, x + 0.32, 1).c(x + 0.53, 1, x + 0.65, 0.88, x + 0.65, 0.68).l(x + 0.65, 0.44), k.pen(x + 0.65, 0.66).c(x + 0.65, 0.88, x + 0.79, 1, x + 1.0, 1).c(x + 1.27, 1, x + 1.42, 0.80, x + 1.42, 0.52).c(x + 1.42, 0.20, x + 1.20, 0, x + 0.86, 0).c(x + 0.71, 0, x + 0.58, 0.05, x + 0.47, 0.13)]
def aa_(k, x=0.0): return [k.pen(x + 0.09, 0.85).c(x + 0.17, 0.95, x + 0.27, 1, x + 0.40, 1).c(x + 0.71, 1, x + 0.92, 0.79, x + 0.92, 0.50).c(x + 0.92, 0.21, x + 0.71, 0, x + 0.40, 0).c(x + 0.27, 0, x + 0.17, 0.05, x + 0.09, 0.15)]


@letter(0xD07)
def i(k): return i_(k)


@letter(0xD08)
def ii(k): return i_(k) + au_(k, 2.02)


@letter(0xD09)
def u(k): return [u_(k)[0]]


@letter(0xD0A)
def uu(k): return u_(k) + au_(k, 1.50)


def two_rings(k):
    s = k.pen(0.06, 0.62).c(0.13, 0.52, 0.22, 0.47, 0.33, 0.47).c(0.51, 0.47, 0.63, 0.58, 0.63, 0.74).c(0.63, 0.90, 0.51, 1, 0.33, 1).c(0.12, 1, 0, 0.86, 0, 0.64).c(0, 0.36, 0.28, 0.17, 0.74, 0.17)
    return [s.c(1.20, 0.17, 1.48, 0.36, 1.48, 0.64).c(1.48, 0.86, 1.36, 1, 1.15, 1).c(0.97, 1, 0.85, 0.90, 0.85, 0.74).c(0.85, 0.58, 0.97, 0.47, 1.15, 0.47).c(1.26, 0.47, 1.35, 0.52, 1.42, 0.62)]


@letter(0xD0B)
def r_(k): return two_rings(k) + [k.ring(0.74, -0.13, 0.70, 0.30)]


@letter(0xD60)
def rr_(k): return two_rings(k) + [k.ring(0.74, -0.19, 0.74, 0.36)] + tiny_m(k, 0.41, -0.33 + 0.0009 * k.up, 0.66)


def tiny_m(k, x, y, w): return moved([k.pen(x, y).l(x, y + 0.06).c(x, y + 0.17, x + 0.07, y + 0.23, x + 0.25 * w, y + 0.23).c(x + 0.5 * w - 0.07, y + 0.23, x + 0.5 * w, y + 0.17, x + 0.5 * w, y + 0.06).l(x + 0.5 * w, y), k.pen(x + 0.5 * w, y + 0.06).c(x + 0.5 * w, y + 0.17, x + 0.5 * w + 0.07, y + 0.23, x + 0.75 * w, y + 0.23).c(x + w - 0.07, y + 0.23, x + w, y + 0.17, x + w, y + 0.06).l(x + w, y)], width=0.72 - 0.0016 * k.up)


@letter(0xD0C)
def l_(k): return six(k).stem(0.98).ring(1.96)


@letter(0xD61)
def ll_(k): return six(k).stem(0.98).ring_tail(1.92)


def e_foot(k): return small_L(k, 0, (1.60, 0))


@letter(0xD0E)
def e(k): return e_foot(k) + [k.pen(1.62, 0.74).l(1.62, -0.12).c(1.62, -0.33, 1.52, -0.44, 1.34, -0.44).c(1.15, -0.44, 1.05, -0.32, 1.05, -0.08).l(1.05, 0.40).c(1.05, 0.78, 1.26, 1, 1.60, 1).c(1.95, 1, 2.16, 0.78, 2.16, 0.36).c(2.16, 0.02, 2.08, -0.23, 1.91, -0.44)], dict(cx=1.6)


@letter(0xD0F)
def ee(k):
    return e_foot(k) + [k.pen(1.62, 0.74).l(1.62, -0.12).c(1.62, -0.33, 1.52, -0.44, 1.34, -0.44).c(1.15, -0.44, 1.05, -0.32, 1.05, -0.08).l(1.05, 0.40).c(1.05, 0.78, 1.28, 1, 1.64, 1).c(1.99, 1, 2.20, 0.87, 2.20, 0.63).c(2.20, 0.42, 2.08, 0.29, 1.95, 0.29),
                        k.pen(1.93, 0.29).c(2.12, 0.27, 2.25, 0.12, 2.25, -0.08).c(2.25, -0.30, 2.12, -0.44, 1.93, -0.44)], dict(cx=1.6)


def e_sign(k, x=0.0): return six(k, x).right(x + 1.20)


@letter(0xD10)
def ai(k): return e_sign(k) + at(k, e(k)[0], 1.54), dict(cx=3.1)


@letter(0xD12)
def o(k): return six(k).three(1.24, 0.35)


@letter(0xD13)
def oo(k): return o(k) + aa_(k, 1.48)


@letter(0xD14)
def au(k): return o(k) + au_(k, 1.56)


# ---------------------------------------------------------------- consonants
def oval(k): return k.ring(0.96, 0.5, 0.39, 0.5)
def ka_bowl(k): return k.pen(0.705, 0.115).c(0.62, 0.035, 0.48, 0, 0.35, 0).c(0.13, 0, 0, 0.11, 0, 0.27).c(0, 0.44, 0.13, 0.545, 0.34, 0.545)
def ka_hook(k, s, r=1.72, x=0.0): return s.l(r - 0.38, 0.545).c(r - 0.13, 0.545, r, 0.44, r, 0.27).c(r, 0.10, r - 0.12, 0, r - 0.27, 0)


def ka_(k): return [oval(k), ka_hook(k, ka_bowl(k))]


@letter(0xD15)
def ka(k): return ka_(k)


@letter(0xD16)
def kha(k): return six(k).base(1.16, (1.66, 0), (1.66, 1))


@letter(0xD17)
def ga(k): return open_cup(k, 0.80).right(1.62)


def la_(k, x=0.0, r=0.94, w=1.46): return line(k, (x + r, 0.46), (x + 0.04, 0.46), s=line(k, (x + w, 1), (x + w, 0), (x, 0), (x, 0.58)).c(x, 0.83, x + 0.19, 1, x + r / 2, 1).c(x + r - 0.19, 1, x + r, 0.83, x + r, 0.62).l(x + r, 0.55).c(x + r, 0.50, x + r - 0.04, 0.46, x + r - 0.09, 0.46))


@letter(0xD18)
def gha(k):
    s = k.pen(0.23, 0.36).c(0.08, 0.45, 0, 0.56, 0, 0.68).c(0, 0.88, 0.13, 1, 0.32, 1).c(0.51, 1, 0.64, 0.88, 0.64, 0.68).c(0.64, 0.60, 0.61, 0.54, 0.59, 0.52)
    return [flat(k, s, 0.55, (0.96, 0.46), y=0.46), la_(k, 0.94, 0.94, 1.42)]


@letter(0xD19)
def nga(k): return six(k).stem(0.98).three(1.84)


def ca_top(k, x=0.0): return k.pen(x + 0.27, 0.27).c(x + 0.24, 0.50, x + 0.37, 0.66, x + 0.59, 0.66).c(x + 0.79, 0.66, x + 0.91, 0.53, x + 0.91, 0.35).c(x + 0.91, 0.22, x + 0.86, 0.12, x + 0.78, heel(k))


@letter(0xD1A)
def ca(k): return [line(k, (0, 0), (1.38, 0), (1.38, 1)), ca_top(k)]


@letter(0xD1B)
def cha(k): return [ca_top(k)] + ra_from(k, 1.50, 1.24, 0).ring(2.50)


def ra_from(k, foot, x, start): return Row(k, k.pen(start, 0).l(foot - 0.11, 0).c(foot - 0.01, 0, foot + 0.02, 0.012, foot - 0.05, 0.07).c(foot - 0.18, 0.18, x, 0.32, x, 0.52), x, 0.52)      # a horseshoe that starts at the end of a foot line


def ja_tail(k, s, r, x, end=True):
    """From the last arch of ja, down at r, a long bow back to x and a ring at its end."""
    s = s.c(r, 0.36, r - 0.24, 0.23, r - 0.62, 0.23).l(x + 0.27, 0.23).c(x + 0.09, 0.23, x, 0.15, x, 0.02)
    return s.c(x, -0.12, x + 0.11, -0.20, x + 0.32, -0.20).c(x + 0.78, -0.20, x + 0.84, 0.20, x + 1.26, 0.20).c(x + 1.42, 0.20, x + 1.52, 0.12, x + 1.52, 0).c(x + 1.52, -0.12, x + 1.42, -0.20, x + 1.27, -0.20).c(x + 1.12, -0.20, x + 1.02, -0.12, x + 1.02, 0).c(x + 1.02, 0.04, x + 1.03, 0.07, x + 1.05, 0.11) if end else s


def ja_top(k): return raised(k, 0.44, 0.80, 0.47).stem(0.86, 0.50)


@letter(0xD1C)
def ja(k): r = ja_top(k); r.arch(1.52, 0.58); return r.out + [ja_tail(k, r.s, 1.52, 0)]


@letter(0xD1D)
def jha(k): return L(k).loop(1.10).cup(1.62, 2.22).mast().last_cup(3.02)


@letter(0xD1E)
def nya(k): return six(k).stem(0.98).loop(2.02).right(2.56)


@letter(0xD1F)
def tta(k): return [k.pen(0.89, 0.85).c(0.79, 0.95, 0.65, 1, 0.47, 1).c(0.22, 1, 0.07, 0.91, 0.07, 0.76).c(0.07, 0.59, 0.22, 0.55, 0.49, 0.52).c(0.79, 0.49, 0.95, 0.42, 0.95, 0.26).c(0.95, 0.09, 0.76, 0, 0.45, 0).c(0.26, 0, 0.12, 0.05, 0, 0.16)]


@letter(0xD20)
def ttha(k): return [k.ring(0.52, 0.5, 0.52, 0.5)]


@letter(0xD21)
def dda(k): return L(k).cup(0.82, 1.44).mast().last_cup(2.20)


def cup_ring(k, s, x, r):
    """A cup that starts at the stem x and ends in a ring at the upper right."""
    m = x + 0.45 * (r - x); return s.c(x, 0.19, m - 0.56 * (m - x), 0, m, 0).c(r - 0.18, 0, r, 0.24, r, 0.62).c(r, 0.86, r - 0.12, 1, r - 0.34, 1).c(r - 0.54, 1, r - 0.66, 0.89, r - 0.66, 0.72).c(r - 0.66, 0.55, r - 0.54, 0.45, r - 0.36, 0.45).c(r - 0.22, 0.45, r - 0.10, 0.50, r - 0.02, 0.58)


@letter(0xD22)
def ddha(k): r = L(k).cup(0.82, 1.44).mast(); return r.out + [cup_ring(k, r.s, 1.44, 2.42)]


@letter(0xD23)
def nna(k): return six(k).stem(0.98).stem(1.68).right(2.46)


@letter(0xD24)
def ta(k): return L(k).loop(1.10).right(1.64)


@letter(0xD25)
def tha(k): return [rounded(k, 0.55, 1.42, [(0, 1), (0, 0), (1.42, 0)])]


def leg(k, x=0.0): return Row(k, k.pen(x + 0.07, 0).c(x + 0.02, 0.16, x, 0.32, x, 0.48), x, 0.48)


@letter(0xD26)
def da(k): return leg(k).three(1.02)


@letter(0xD27)
def dha(k): return open_cup(k, 0.82).mast().last_cup(1.64)


@letter(0xD28)
def na(k): return L(k).stem(0.80).right(1.60)


@letter(0xD29)
def nnna(k): return six(k).stem(0.98).right(1.78)


@letter(0xD2A)
def pa(k): return small_L(k, 0, (1.46, 0), (1.46, 1))


@letter(0xD2B)
def pha(k): return small_L(k, 0, (1.10, 0)) + [rounded(k, 1.08, 1.94, [(1.08, 0), (1.94, 0)], 0.04)]


@letter(0xD2C)
def ba(k): return six(k).stem(0.98).base(1.80, (2.30, 0), (2.30, 1))


def bha_right(s, x0, y0, r):
    """An arch that ends in two flat lobes with a bend to the left between them."""
    m = x0 + 0.56 * (r - x0); s = s.c(x0, y0 + 0.56 * (1 - y0), m - 0.60 * (m - x0), 1, m, 1).c(r - 0.13, 1, r - 0.01, 0.94, r - 0.01, 0.83).c(r - 0.01, 0.72, r - 0.11, 0.665, r - 0.26, 0.665).l(r - 0.39, 0.665)
    return s.c(r - 0.54, 0.665, r - 0.62, 0.60, r - 0.62, 0.50).c(r - 0.62, 0.40, r - 0.54, 0.335, r - 0.39, 0.335).l(r - 0.26, 0.335).c(r - 0.10, 0.335, r, 0.28, r, 0.17).c(r, 0.05, r - 0.13, 0, r - 0.36, 0).c(r - 0.48, 0, r - 0.57, 0.02, r - 0.64, 0.06)


@letter(0xD2D)
def bha(k): r = leg(k); return [bha_right(r.s, 0, 0.48, 1.10)]


def ma_(k, x=0.0, w=1.10): return [rounded(k, x, x + w, [(x, 0.04), (x, 0), (x + w, 0)], 0.04), blade(k, x, w)]
def blade(k, x, w=1.10): return k.pen(x + 0.60 * w, 0.985).c(x + 0.80 * w, 0.72, x + 0.64 * w, 0.32, x + 0.27 * w, 0.02)


@letter(0xD2E)
def ma(k): return ma_(k)


def ya_(k): return k.pen(0.665, 0.84).c(0.60, 0.95, 0.50, 1, 0.38, 1).c(0.15, 1, 0, 0.84, 0, 0.58).c(0, 0.21, 0.27, 0, 0.66, 0).c(1.07, 0, 1.33, 0.26, 1.33, 0.62).c(1.33, 0.86, 1.20, 1, 1.0, 1).c(0.78, 1, 0.645, 0.84, 0.645, 0.58).c(0.645, 0.23, 0.86, 0, 1.18, 0).c(1.55, 0, 1.78, 0.24, 1.78, 0.58)


@letter(0xD2F)
def ya(k): return [ya_(k).c(1.78, 0.76, 1.71, 0.89, 1.58, 0.99)]


@letter(0xD30)
def ra(k): return L(k).ring(1.22)


@letter(0xD31)
def rra(k): return L(k).right(1.06)


@letter(0xD32)
def la(k): return [la_(k)]


def lla_(k, x=0.0, r=1.14):
    s = raised(k).s; m = 0.60; s = s.c(0, 0.80, 0.24, 1, m, 1).c(0.93, 1, r - 0.02, 0.93, r - 0.02, 0.77).c(r - 0.02, 0.62, r - 0.13, 0.53, r - 0.27, 0.53).l(r - 0.38, 0.53)
    return at(k, [s, foot2(k, k.pen(r - 0.25, 0.53).c(r - 0.10, 0.53, r + 0.01, 0.43, r + 0.01, 0.27).c(r + 0.01, 0.10, r - 0.12, 0, r - 0.32, 0), r + 0.01)], x)


@letter(0xD33)
def lla(k): return lla_(k)


@letter(0xD34)
def llla(k): return [k.pen(0.15, 0.97).c(0.05, 0.90, 0, 0.80, 0, 0.68).c(0, 0.45, 0.21, 0.32, 0.52, 0.32).c(0.86, 0.32, 1.06, 0.48, 1.06, 0.74).c(1.06, 0.90, 0.95, 1, 0.79, 1).c(0.62, 1, 0.51, 0.89, 0.51, 0.73).c(0.51, 0.50, 0.75, 0.42, 0.75, 0.19).c(0.75, 0.04, 0.63, -0.03, 0.44, -0.03).c(0.33, -0.03, 0.24, 0.01, 0.16, 0.08)]


@letter(0xD35)
def va(k): return L(k).base(1.08, (1.56, 0), (1.56, 1))


@letter(0xD36)
def sha(k): return open_cup(k, 0.80).ring(1.80)


def ssa_in(k, x=0.0, r=1.84): return k.pen(x + 1.26, 0).l(x + 1.26, 0.74).c(x + 1.26, 0.91, x + 1.17, 1, x + 1.01, 1).c(x + 0.84, 1, x + 0.73, 0.90, x + 0.73, 0.73).c(x + 0.73, 0.55, x + 0.88, 0.45, x + 1.10, 0.45).c(x + 1.44, 0.45, x + 1.66, 0.58, x + r, 0.90)


@letter(0xD37)
def ssa(k): d = 0.0020 * k.up; return small_L(k, 0, (1.84 + d, 0), (1.84 + d, 1)) + [ssa_in(k, d)]      # bold: the loop stays clear of the horseshoe


@letter(0xD38)
def sa(k): return L(k).stem(0.80).cup(1.44, 2.24).lip()


@letter(0xD39)
def ha(k): return small_L(k, 0, (0.90, 0)) + ra_from(k, 1.36, 1.04, 0.90).right(2.10)


@letter(0xD3A)
def ttta(k): return [line(k, (0, 1), (0, 0), (1.26, 0)), k.stem(0.72, 0, -0.42)], dict(cx=0.3)


# ---------------------------------------------------------------- signs beside the letter
@letter(0xD3E)
def s_aa(k): return aa_(k)


@letter(0xD3F)
def s_i(k): return [k.pen(0, 1.18).c(-0.02, 1.38, 0.09, 1.50, 0.28, 1.50).c(0.48, 1.50, 0.58, 1.36, 0.58, 1.14).l(0.58, 0)], dict(lx=-0.08 - 0.0010 * k.up)


@letter(0xD40)
def s_ii(k): return [k.pen(0.74, 0).l(0.74, 1.08).c(0.74, 1.36, 0.60, 1.52, 0.30, 1.52).c(0.10, 1.52, 0, 1.44, 0, 1.31).c(0, 1.18, 0.09, 1.10, 0.23, 1.10).c(0.37, 1.10, 0.46, 1.18, 0.46, 1.30).c(0.46, 1.38, 0.43, 1.44, 0.38, 1.49)], dict(lx=-0.12 - 0.0010 * k.up)


def u_neck(k, foot=0.10): return k.pen(0, 1.0).c(0.29, 1.02, 0.40, 0.92, 0.40, 0.72).c(0.40, 0.46, 0.33, 0.20 + foot, 0.28 + 0.2 * (foot - 0.10), foot)


@letter(0xD41)
def s_u(k): return [u_neck(k), k.ring(0.24, -0.18, 0.29, 0.27)], dict(lx=-0.10 - 0.0010 * k.up)


@letter(0xD42)
def s_uu(k):
    a = 0.32 + 0.0010 * k.up; b = 0.33 + 0.0012 * k.up; c = 0.12 - b      # bold: a larger ring, so that both openings stay
    return [u_neck(k, 0.17), k.ring(0.24, c, a, b)] + moved([k.ring(0.24, c + b - 0.17, 0.185, 0.17)], width=0.78 - 0.0040 * k.up), dict(lx=-0.12 - 0.0020 * k.up)


def r_sign(k, low=-0.56): return k.pen(0.53, 1.0).c(0.40, 0.74, 0.37, 0.52, 0.44, 0.30).c(0.52, 0.08, 0.63, -0.04, 0.63, -0.26).c(0.63, -0.46, 0.50, low, 0.30, low)


@letter(0xD43)
def s_r(k): return [r_sign(k).c(0.11, -0.56, 0, -0.49, 0, -0.37).c(0, -0.25, 0.12, -0.18, 0.28, -0.18).c(0.42, -0.18, 0.54, -0.22, 0.61, -0.30)]


@letter(0xD44)
def s_rr(k): return at(k, [r_sign(k, -0.66).c(0.0, -0.66, -0.20, -0.52, -0.20, -0.34).c(-0.20, -0.18, -0.12, -0.08, 0.02, -0.08).c(0.14, -0.08, 0.21, -0.16, 0.21, -0.30).l(0.21, -0.36), k.pen(0.21, -0.30).c(0.21, -0.16, 0.29, -0.08, 0.41, -0.08).c(0.50, -0.08, 0.57, -0.11, 0.61, -0.17)], 0.20)


@letter(0xD46)
def s_e(k): return e_sign(k)


def ee_curl(k, x=0.0):
    """One stroke with a ring at each end, like an open mouth."""
    g = 0.0006 * k.up; f = lambda a, b: (x + a, b)
    return k.pen(*f(0.44, 0.935)).c(*f(0.39, 0.88), *f(0.37, 0.83), *f(0.37, 0.77)).c(*f(0.37, 0.65), *f(0.46, 0.58 + g), *f(0.61, 0.58 + g)).c(*f(0.77, 0.58 + g), *f(0.87, 0.66), *f(0.87, 0.79)).c(*f(0.87, 0.92), *f(0.77, 1), *f(0.58, 1)).c(*f(0.22, 1), *f(0, 0.80), *f(0, 0.50)).c(*f(0, 0.20), *f(0.22, 0), *f(0.58, 0)).c(*f(0.77, 0), *f(0.87, 0.08), *f(0.87, 0.21)).c(*f(0.87, 0.34), *f(0.77, 0.42 - g), *f(0.61, 0.42 - g)).c(*f(0.46, 0.42 - g), *f(0.37, 0.35), *f(0.37, 0.23)).c(*f(0.37, 0.17), *f(0.39, 0.12), *f(0.44, 0.065))


@letter(0xD47)
def s_ee(k): return moved([ee_curl(k)], width=1 - 0.0028 * k.up)


@letter(0xD48)
def s_ai(k): return e_sign(k) + e_sign(k, 1.46)


@letter(0xD4A)
def s_o(k): return e_sign(k) + aa_(k, 1.62)


@letter(0xD4B)
def s_oo(k): return [ee_curl(k)] + aa_(k, 1.30)


@letter(0xD4C)
def s_au(k): return e_sign(k) + au_(k, 1.62)


@letter(0xD57)
def s_au2(k): return au_(k)


@letter(0xD02)
def anusvara(k): return [k.ring(0.33, 0.33, 0.33, 0.33)]


@letter(0xD03)
def visarga(k): return [k.ring(0.22, 0.80, 0.22, 0.20), k.ring(0.22, 0.20, 0.22, 0.20)]


@letter(0xD3D)
def avagraha(k): return [k.pen(0, -0.24).c(0.02, -0.42, 0.11, -0.50, 0.26, -0.50).c(0.44, -0.50, 0.54, -0.38, 0.55, -0.16).l(0.55, 1.08).c(0.56, 1.32, 0.66, 1.46, 0.85, 1.46).c(1.02, 1.46, 1.11, 1.36, 1.13, 1.18)], dict(cx=0.4)


mark(0xD4D, "top")(lambda k: [k.pen(-0.27, 1.52).c(-0.27, 1.32, -0.16, 1.23, 0, 1.23).c(0.16, 1.23, 0.27, 1.32, 0.27, 1.52)])
mark(0xD3B, "top")(lambda k: [k.pen(0, 1.22).l(0, 1.58)])
mark(0xD3C, "top")(lambda k: [k.ring(0, 1.36, 0.17, 0.16)])
mark(0xD00, "high")(lambda k: [k.ring(0, 0.20, 0.21, 0.20)])
mark(0xD01, "high")(lambda k: [k.pen(-0.27, 0.36).c(-0.27, 0.12, -0.16, 0, 0, 0).c(0.16, 0, 0.27, 0.12, 0.27, 0.36), k.spot(0, 0.36, 0.95)])
mark(0xD4E, "high")(lambda k: [k.pen(0, 0).l(0, 0.30)])
mark(0xD62, "low")(lambda k: at(k, l_(k), 0, 0, 0.58))
mark(0xD63, "low")(lambda k: at(k, ll_(k), 0, 0, 0.58))


@letter(None, "ya.post")
def ya_post(k): return [k.pen(0.50, 1.0).c(0.38, 0.79, 0.34, 0.58, 0.40, 0.37).c(0.46, 0.15, 0.61, 0.03, 0.61, -0.20).c(0.61, -0.40, 0.48, -0.51, 0.30, -0.51).c(0.12, -0.51, 0.01, -0.41, 0, -0.24)], dict(lx=0.16 - 0.0010 * k.up)


@letter(None, "va.post")
def va_post(k): return [line(k, (0.56, 1), (0.56, -0.34), (0, -0.34))], dict(lx=0.36 - 0.0010 * k.up)


@letter(None, "ra.pre")
def ra_pre(k): return [k.pen(0.28, 1.0).c(0.11, 0.68, 0, 0.42, 0, 0.10).c(0, -0.20, 0.10, -0.35, 0.33, -0.35).c(0.41, -0.35, 0.47, -0.34, 0.54, -0.31)], dict(rx=0.38 + 0.0010 * k.up)


# ---------------------------------------------------------------- final consonants: a letter with a small flag on top
@letter(0xD7A)
def c_nn(k): return six(k).stem(0.98).stem(1.68).flag(2.60)


@letter(0xD7B)
def c_n(k): return L(k).stem(0.80).flag(1.72)


@letter(0xD7C)
def c_rr(k): return L(k).flag(1.18)


@letter(0xD7D)
def c_l(k): d = 0.0014 * k.up; return L(k).loop(1.10 + d).flag(1.96 + 2 * d)


@letter(0xD7E)
def c_ll(k): return open_cup(k, 0.80).flag(1.72)


@letter(0xD7F)
def c_k(k): return [oval(k), ka_bowl(k).l(1.60, 0.545).c(1.86, 0.545, 2.0, 0.44, 2.0, 0.27).c(2.0, 0.10, 1.90, 0, 1.76, 0).c(1.61, 0, 1.52, 0.10, 1.52, 0.27).c(1.52, 0.58, 1.76, 0.76, 1.76, 1.12).c(1.76, 1.32, 1.65, 1.42, 1.42, 1.42)]


@letter(0xD54)
def c_m(k): return [k.pen(0, 0.02).l(0, 0.52).c(0, 0.82, 0.18, 1, 0.46, 1).c(0.75, 1, 0.92, 0.84, 0.92, 0.60).c(0.92, 0.36, 0.70, 0.20, 0.34, 0.02), k.pen(0, 0).l(1.14, 0).c(0.66, 0.34, 0.44, 0.62, 0.44, 1.06).c(0.44, 1.32, 0.30, 1.43, 0.02, 1.42)]


@letter(0xD55)
def c_y(k): return [ya_(k).c(1.78, 0.90, 1.47, 1.0, 1.47, 1.28).c(1.47, 1.44, 1.58, 1.52, 1.84, 1.49)]


@letter(0xD56)
def c_lll(k): return [k.pen(0.13, 0.97).c(0.04, 0.90, 0, 0.80, 0, 0.70).c(0, 0.45, 0.23, 0.32, 0.60, 0.32).c(0.98, 0.32, 1.20, 0.47, 1.20, 0.74).c(1.20, 0.91, 1.08, 1, 0.92, 1).c(0.75, 1, 0.65, 0.90, 0.65, 0.76).c(0.65, 0.54, 0.86, 0.42, 0.86, 0.22).c(0.86, 0.07, 0.74, -0.02, 0.54, -0.02).c(0.33, -0.02, 0.21, 0.08, 0.21, 0.25).c(0.21, 0.58, 0.62, 0.80, 0.62, 1.20).c(0.62, 1.38, 0.50, 1.46, 0.24, 1.44)]


# ---------------------------------------------------------------- joined letters
JOINED = {}                                                # glyph: the letters it stands for


def join(cs):
    n = "_".join(name(c) for c in cs)

    def deco(fn): JOINED[n] = cs; add(n, None, fn); return fn
    return deco


def shape(k, c): return hg.parts(LETTERS, name(c), k)[0]
def below(k, st, x, s=0.62, top=-0.02, w=0.84): return at(k, st, x, top - s, s, s, w)      # small, its top line at `top`


def under(c, lower, x, s=0.62, w=0.84): join(c)(lambda k: shape(k, c[0]) + below(k, lower(k), x, s, w=w))
def small_la(k): return at(k, six(k).cup(1.06, 1.86).lip(), 0, 0, 0.94, 1)


for _c, _x in {"ക": 0.52, "ഗ": 0.34, "ത": 0.55, "പ": 0.34, "ഫ": 0.72, "ബ": 1.12, "മ": 0.02, "ല": 0.20, "വ": 0.38, "ശ": 0.45, "സ": 0.98, "ഹ": 0.72}.items():
    under(_c + "ല", small_la, _x, 0.64)
for _c, _l, _x, _s in (("ക", tta, 0.78, 0.62), ("ഗ", ga, 0.42, 0.62), ("ഡ", dda, 0.72, 0.60), ("ഡ", ddha, 0.62, 0.60), ("ണ", nna, 0.80, 0.60), ("ശ", sha, 0.46, 0.62), ("ഷ", tta, 1.26, 0.62), ("സ", sa, 0.86, 0.60), ("ബ", da, 1.62, 0.62), ("ച", cha, 0.02, 0.58)):
    _d = {"tta": "ട", "ga": "ഗ", "dda": "ഡ", "ddha": "ഢ", "nna": "ണ", "sha": "ശ", "sa": "സ", "da": "ദ", "cha": "ഛ"}[_l.__name__]
    under(_c + _d, _l, _x, _s)


@join("ററ")
def rra2(k): return rra(k) + below(k, rra(k), 0.20)


@join("നറ")
def nrra(k): return c_n(k) + below(k, rra(k), 1.02)


def wedge(k, r, w=0.80, y=None):
    """The mark of a doubled letter: its right stem goes on below, a foot line to the left, and a slanting line back up to the stem."""
    y = LOW if y is None else y; return line(k, (r - 0.02, -0.03), (r - w, y), (r, y), (r, 0.2), r=0.05)


for _c, _r in {"ച": 1.38, "ബ": 2.30, "വ": 1.56}.items():
    join(_c * 2)(lambda k, c=_c, r=_r: shape(k, c) + [wedge(k, r)])


@join("യയ")
def yy(k): return ya(k) + [line(k, (1.70, -0.03), (0.92, LOW), (1.77, LOW), (1.77, 0.54), r=0.05)]


def low_pa(k): return [k.stem(1.46, 0.3, LOW)] + at(k, small_L(k, 0, (1.46, 0)), 0.55, LOW, 0.62, 0.62, 0.84)      # a small pa on the letter's own stem


@join("പപ")
def pp(k): return pa(k) + low_pa(k)


@join("ലപ")
def lp(k): return la(k) + low_pa(k)


@join("കക")
def kk(k): r = Row(k, ka_bowl(k).l(1.80, 0.545).c(2.05, 0.545, 2.20, 0.44, 2.20, 0.27).c(2.20, 0.10, 2.08, 0, 1.92, 0).c(1.72, 0, 1.62, 0.17, 1.62, 0.46), 1.62, 0.46); return [oval(k)] + r.right(2.72)


@join("കത")
def kt(k): return [oval(k), ka_bowl(k).l(1.52, 0.545).c(1.67, 0.545, 1.72, 0.46, 1.72, 0.34).l(1.72, 0)] + Row(k, k.pen(1.72, 0.42), 1.72, 0.42).loop(2.68).right(3.20)


@join("കഷ")
def kss(k): d = 0.0022 * k.up; return [oval(k), flat(k, ka_bowl(k).l(1.34, 0.545).c(1.58, 0.545, 1.70, 0.44, 1.70, 0.27).c(1.70, 0.19, 1.67, 0.13, 1.63, 0.07), 1.58, (2.88 + d, 0), (2.88 + d, 1)), ssa_in(k, 1.04 + d)]


@join("ങക")
def nk(k): return ka_(k) + [k.pen(0.70, 0.78).c(0.64, 0.92, 0.50, 1, 0.34, 1).c(0.13, 1, 0.01, 0.91, 0.01, 0.77).c(0.01, 0.62, 0.14, 0.545, 0.36, 0.545)]


@join("ങങ")
def nn_nga(k): return six(k).three_loop(1.58, 0.72).stem(2.10).three(2.92)


@join("ജജ")
def jj(k):
    r = ja_top(k); r.arch(1.52, 0.58); s = ja_tail(k, r.s, 1.52, 0, False).c(0, -0.12, 0.11, -0.20, 0.32, -0.20).l(0.92, -0.20).c(1.44, -0.20, 1.86, 0.05, 1.88, 0.55)
    return r.out + [s] + at(k, ja(k), 1.88)


@join("ജഞ")
def jny(k):
    r = ja_top(k); r.arch(1.52, 0.58); s = ja_tail(k, r.s, 1.52, 0, False).c(0, -0.12, 0.11, -0.20, 0.32, -0.20).l(0.92, -0.20).c(1.44, -0.20, 1.84, -0.06, 1.86, 0.36)
    return r.out + [s] + at(k, nya(k), 1.86)


def ca_after(r, x, w=0.56):
    """The letter ca after an arch: a raised loop, and an arch down to a foot line that begins under the loop."""
    k = r.k; r.loop(x, w, 0.27); a = x - w; end = r.base(a + 0.96); f = a + 0.75; return end + [line(k, (a + 0.10, 0), (f + 0.72, 0), (f + 0.72, 1))]


@join("ഞച")
def nyc(k): return ca_after(six(k).stem(0.98), 1.90)


@join("ശച")
def shc(k): return ca_after(open_cup(k, 0.80), 1.72)


@join("ഞജ")
def nyj(k): r = six(k).stem(0.98).loop(1.80, 0.48, 0.44).stem(2.18, 0.50); r.arch(2.84, 0.58); return r.out + [ja_tail(k, r.s, 2.84, 1.32)]


@join("ഞഞ")
def nyny(k): return six(k).stem(0.98).loop(2.02).stem(2.40).loop(3.44).right(3.98)


@join("ടട")
def tt(k): return [k.pen(0.89, 0.85).c(0.79, 0.95, 0.65, 1, 0.47, 1).c(0.22, 1, 0.07, 0.91, 0.07, 0.76).c(0.07, 0.59, 0.22, 0.55, 0.49, 0.52).c(0.79, 0.49, 0.95, 0.41, 0.95, 0.25).c(0.95, 0.09, 0.82, 0, 0.64, 0).l(0.46, 0), third(k, 0.98)]


def third(k, r, end=0.0): return k.pen(r - 0.30, 0).c(r - 0.11, 0, r, -0.10, r, -0.25).c(r, -0.44, r - 0.22, LOW, r - 0.54, LOW).c(r - 0.74, LOW, r - 0.90, LOW + 0.05, r - 1.0 + end, LOW + 0.14)


@join("ദദ")
def dd(k): r = leg(k); r.lobe(1.02); return r.out + [r.low_lobe(1.02).l(0.55, 0), third(k, 1.04, 0.22)]


@join("ളള")
def ll2(k): return lla_(k) + lla_(k, 1.50) + [k.pen(1.10, -0.38).l(1.80, -0.38)]


@join("ദധ")
def ddh(k): r = leg(k).three(1.02); return r + [k.pen(0.66, 0).c(1.16, 0, 1.46, 0.14, 1.46, 0.42).l(1.46, 1)] + Row(k, k.pen(1.46, 0.44), 1.46, 0.44).last_cup(2.24)


@join("ണട")
def nnt(k): r = six(k).stem(0.98).stem(1.68); return r.out + [bha_right(r.s, 1.68, 0.60, 2.68)]


@join("ണഡ")
def nnd(k): return six(k).stem(0.98).stem(1.68).cup(2.34, 2.96).mast().last_cup(3.72)


@join("ണമ")
def nnm(k): return six(k).stem(0.98).stem(1.68, 0.30).out + ma_(k, 1.68)


@join("തത")
def tt2(k): return L(k).loop(1.10).stem(1.62).loop(2.66).right(3.20)


@join("തഥ")
def tth(k): return L(k).loop(1.10).base(1.66, (2.02, 0)) + [rounded(k, 2.0, 2.86, [(2.0, 0), (2.86, 0)], 0.04)]


@join("തന")
def tn(k): return L(k).loop(1.10).stem(1.62).right(2.40)


@join("തഭ")
def tbh(k): r = L(k).loop(1.10).stem(1.62); return r.out + [bha_right(r.s, 1.62, 0.60, 2.62)]


@join("തമ")
def tm(k): return L(k).loop(1.10).stem(1.62, 0.30).out + ma_(k, 1.62)


@join("തസ")
def ts(k): return L(k).loop(1.10).stem(1.62).cup(2.26, 3.06).lip()


@join("നത")
def nt(k): return L(k).stem(0.80).loop(1.84).right(2.38)


@join("നഥ")
def nth(k): return L(k).stem(0.80).base(1.60, (2.0, 0)) + [rounded(k, 1.98, 2.84, [(1.98, 0), (2.84, 0)], 0.04)]


@join("നദ")
def nd(k): return L(k).stem(0.80).three(1.72)


@join("നധ")
def ndh(k): return L(k).stem(0.80).cup(1.46, 2.08).mast().last_cup(2.86)


@join("നന")
def nn(k): return L(k).stem(0.80).stem(1.50).right(2.30)


@join("നമ")
def nm(k): return L(k).stem(0.80, 0.30).out + ma_(k, 0.80)


@join("മപ")
def mp(k): return L(k).stem(0.80).base(1.60, (2.10, 0), (2.10, 1))


@join("മമ")
def mm(k): return ma_(k) + ma_(k, 1.10)


@join("ഗദ")
def gd(k): return open_cup(k, 0.80).three(1.70)


@join("ഗന")
def gn(k): return open_cup(k, 0.80).stem(1.50).right(2.30)


@join("ഗമ")
def gm(k): return [open_cup(k, 0.80).s] + ma_(k, 0.80)


@join("സഥ")
def sth(k): return sa(k) + [rounded(k, 2.60, 3.46, [(1.90, 0), (3.46, 0)])]


@join("ഹന")
def hn(k): return small_L(k, 0, (0.90, 0)) + ra_from(k, 1.36, 1.04, 0.90).stem(1.84).right(2.64)


@join("ഹമ")
def hm(k): return small_L(k, 0, (1.10, 0)) + ma_(k, 1.08)


# ---------------------------------------------------------------- digits, numbers and old fractions
@letter(0xD66)
def d0(k): return [k.ring(0.42, 0.5, 0.42, 0.5)]


@letter(0xD67)
def d1(k): return [rounded(k, 0.62, 1.48, [(0.40, 0), (1.48, 0)]), foot2(k, k.pen(1.0, 0), 0.62, 0, -0.35)]


@letter(0xD68)
def d2(k): return L(k).base(1.06, (1.46, 0))


@letter(0xD69)
def d3(k): return L(k).stem(0.80).base(1.60, (2.0, 0))


@letter(0xD6A)
def d4(k): return L(k).rise(1.22)


@letter(0xD6B)
def d5(k):
    return [k.pen(0.58, 0.04).c(0.51, 0.20, 0.48, 0.34, 0.48, 0.48).c(0.48, 0.77, 0.64, 0.95, 0.90, 0.95).c(1.12, 0.95, 1.26, 0.86, 1.26, 0.72).c(1.26, 0.58, 1.15, 0.50, 1.0, 0.50).l(0.88, 0.50),
            k.pen(1.02, 0.50).c(1.19, 0.50, 1.32, 0.34, 1.32, 0.12).c(1.32, -0.20, 1.10, -0.40, 0.78, -0.40).c(0.28, -0.40, 0, -0.04, 0, 0.48).c(0, 1.02, 0.32, 1.34, 0.86, 1.34).c(1.38, 1.34, 1.70, 1.04, 1.70, 0.54).c(1.70, 0.32, 1.65, 0.16, 1.56, -0.02)]


@letter(0xD6C)
def d6(k): return L(k).stem(0.80).stem(1.44).sweep(2.22, 1.32)


@letter(0xD6D)
def d7(k): return six(k).sweep(1.20, 0.36)


@letter(0xD6E)
def d8(k): return L(k).base(1.06, (1.56, 0)) + [k.pen(1.56, 1).l(1.56, 0.12).c(1.56, -0.22, 1.32, -0.42, 1.0, -0.42).c(0.92, -0.42, 0.85, -0.41, 0.78, -0.39)]


@letter(0xD6F)
def d9(k): return L(k).stem(0.80).rise(1.76)


@letter(0xD70)
def ten(k): return [k.pen(0.62, 1).l(0.62, 0.12).c(0.62, -0.24, 0.44, -0.42, 0.18, -0.42).c(0.12, -0.42, 0.06, -0.41, 0, -0.39), k.pen(0.62, 0.46).c(0.62, 0.17, 0.74, 0, 0.95, 0).c(1.18, 0, 1.30, 0.17, 1.30, 0.46).l(1.30, 1)] + Row(k, k.pen(1.30, 0.44), 1.30, 0.44).last_cup(2.08)


@letter(0xD71)
def hundred(k): return L(k).stem(0.80).sweep(1.66, 0.74)


def bar_ring(k, s, x, y=0.55): return s.l(x, y).c(x + 0.24, y, x + 0.36, y + 0.09, x + 0.36, y + 0.24).c(x + 0.36, y + 0.38, x + 0.26, y + 0.46, x + 0.12, y + 0.46).c(x - 0.04, y + 0.46, x - 0.13, y + 0.37, x - 0.13, y + 0.23).c(x - 0.13, y + 0.16, x - 0.11, y + 0.11, x - 0.07, y + 0.06)
def back(r, x1, left=0.70):
    """The last arch of some numbers: a ring to the left whose stroke goes through it as a bar to the right."""
    r.arch(x1, 0.42); a = x1 - left; return r.s.c(x1, 0.16, x1 - 0.14, 0, x1 - 0.36, 0).c(a + 0.12, 0, a, 0.10, a, 0.27).c(a, 0.44, a + 0.13, 0.55, a + 0.34, 0.55)


@letter(0xD72)
def thousand(k): r = L(k).stem(0.80); s = back(r, 1.76); return r.out + [bar_ring(k, s, 2.28)]


@letter(0xD73)
def quarter(k): return [six_pen(k).c(0, 0.72, 0.20, 0.94, 0.52, 0.94).l(1.42, 0.94)]


@letter(0xD74)
def half(k): return six(k).flag(1.58)


@letter(0xD75)
def three_quarters(k): return six(k).stem(0.98).flag(1.90)


@letter(0xD76)
def sixteenth(k): return small_L(k, 0, (1.42, 0)) + ma_(k, 1.40)


@letter(0xD77)
def eighth(k): r = ra_from(k, 1.36, 1.04, 0.90).stem(1.86, 0.40); s = back(r, 2.80); return small_L(k, 0, (0.90, 0)) + r.out + [s.l(3.02, 0.55).c(3.24, 0.55, 3.34, 0.66, 3.37, 0.86)]


def hook_stem(k): return [k.pen(0, 0.09).c(0.08, 0.03, 0.17, 0, 0.26, 0).c(0.47, 0, 0.58, 0.14, 0.58, 0.40).l(0.58, 1)]


def cup_from(k, x, x2):
    m = (x + x2) / 2; f = 0.56; return Row(k, k.pen(x, 0.46).c(x, 0.20, m - f * (m - x), 0, m, 0).c(m + f * (x2 - m), 0, x2, 0.22, x2, 0.50), x2, 0.50)


@letter(0xD78)
def three_sixteenths(k): return hook_stem(k) + cup_from(k, 0.58, 1.26).cup(1.92, 2.54).stem(3.20, 0.30).out + ma_(k, 3.20)


@letter(0xD79)
def date(k): r = L(k).stem(0.80); s = back(r, 1.72); return r.out + [s.l(2.22, 0.55)]


@letter(0xD4F)
def para(k): return [k.pen(0.24, 0.98).c(0.08, 0.76, 0, 0.55, 0, 0.32).c(0, -0.20, 0.42, -0.50, 1.16, -0.50).c(1.92, -0.50, 2.34, -0.14, 2.34, 0.42).c(2.34, 0.78, 2.18, 1, 1.86, 1).c(1.62, 1, 1.46, 0.85, 1.46, 0.60)] + six(k, 0.48).stem(1.46).out


@letter(0xD5E)
def fifth(k): s = back(L(k), 1.24); return [s.l(1.26, 0.55).c(1.50, 0.55, 1.62, 0.66, 1.62, 0.82).c(1.62, 0.90, 1.60, 0.96, 1.56, 1.0), k.pen(1.52, 1.0).l(2.02, 1.0), k.pen(2.02, 1.0).c(1.95, 0.94, 1.92, 0.86, 1.92, 0.77).c(1.92, 0.56, 2.08, 0.43, 2.30, 0.43).c(2.54, 0.43, 2.70, 0.56, 2.70, 0.76).c(2.70, 0.86, 2.65, 0.93, 2.56, 1.0)]


@letter(0xD59)
def fortieth(k): return [bar_ring(k, back(L(k), 1.24), 1.76)]


@letter(0xD5A)
def three_eightieths(k): return L(k).stem(0.80, 0.42).out + ma_(k, 0.80)


@letter(0xD5B)
def twentieth(k): return [line(k, (0, 0), (0, 1), (0.90, 1)).c(0.68, 0.84, 0.55, 0.66, 0.55, 0.46).c(0.55, 0.18, 0.76, 0, 1.07, 0).c(1.40, 0, 1.62, 0.20, 1.62, 0.50).c(1.62, 0.71, 1.52, 0.87, 1.36, 0.985)]


@letter(0xD5C)
def tenth(k): return L(k).cup(0.68, 1.30).cup(1.96, 2.68).lip()


@letter(0xD5D)
def three_twentieths(k): return hook_stem(k) + cup_from(k, 0.58, 1.26).cup(1.92, 2.54).cup(3.20, 3.92).lip()


@letter(0xD58)
def f160(k): r = open_cup(k, 0.80).mast(); r = r.out + cup_from(k, 0.80, 1.48).mast().out; m = 1.88; return r + [k.pen(1.48, 0.44).c(1.48, 0.17, 1.62, 0, 1.84, 0).c(2.16, 0, 2.34, 0.26, 2.34, 0.62).c(2.34, 1.14, 1.96, 1.46, 1.34, 1.46).c(1.16, 1.46, 0.98, 1.44, 0.80, 1.39)]


@letter(0xD5F)
def archaic_ii(k): d = 0.0016 * k.up; return [k.ring(0.21, 0.5, 0.21, 0.20)] + at(k, ra(k), 0.60 + d) + [k.ring(2.22 + 2 * d, 0.5, 0.21, 0.20)]


@letter(0xD04)
def vedic(k): return [k.pen(0.02, 0.76).c(0, 0.68, 0, 0.60, 0, 0.52).c(0, 0.20, 0.22, 0, 0.56, 0).c(0.90, 0, 1.12, 0.20, 1.12, 0.52).c(1.12, 0.60, 1.12, 0.68, 1.10, 0.76), k.stem(0.56, 0.98, 0.42)]


@letter(0x25CC)
def circle(k):
    import math
    return [k.spot(0.42 + 0.42 * math.cos(t * math.pi / 6), 0.5 + 0.42 * math.sin(t * math.pi / 6), 0.52) for t in range(12)], dict(xs=0.42, bare=1)


# ---------------------------------------------------------------- font rules
EXIT = {"uni0D4D": (0, 0.24), "uni0D3B": (0, 0.36), "uni0D3C": (0, 0.36)}
ATTACHED = set()


def features(met, k):
    v = "uni0D4D"; J = sorted(JOINED, key=lambda n: -len(n))
    out = ["feature pref {", f" sub {v} uni0D30 by ra.pre;", "} pref;", "feature akhn {"]
    out += [f" sub {' '.join([name(JOINED[n][0]), v, name(JOINED[n][1])])} by {n};" for n in J] + [f" sub uni0D7B {v} uni0D31 by uni0D28_uni0D31;", "} akhn;"]
    out += ["feature pstf {", f" sub {v} uni0D2F by ya.post;", f" sub {v} uni0D35 by va.post;", "} pstf;"]
    return "\n".join(out) + "\n"


def mark_code(at_, box, p):
    import sys
    k = K(p); deep = " ".join(n for n in LETTERS if n in ("uni0D1C", "uni0D33") or n.startswith("uni0D") and n.endswith(("_uni0D1C", "_uni0D33"))); y, x = round(0.20 * k.q), round(0.34 * k.q)
    return hg.mark_code(sys.modules[__name__], at_, box, p) + f"""feature dist {{
 pos [{deep}] ya.post {y};
 pos [{deep}] va.post {x};
 pos ra.pre [{deep}] {x};
}} dist;
"""
