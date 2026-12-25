"""Arbux Gujarati: original drawings for the Gujarati script.

A labelled preview until native readers approve it (docs/overseas-scripts.md). What every character must look like: docs/scripts/gujarati.txt.
Gujarati has no headline. Stems end in a small foot that curves to the right; a sign hung from the stem takes the foot's place (glyphs ending in .f).
"""
import math
import hanging as hg
from hanging import moved, parts
from loops import wide
from skeleton import Dot
import script_hindi as hi
from script_punjabi import K, to

LETTERS, MARKS, _letter, mark, _add = hg.alphabet(K)
COMPOSED = {}
METRICS = (1010, -410)
SPACE = 0.80
SIDES = 0.92                                               # side space, as a factor of Arbux Sans


def height(P): return K(P).T
def name(c): return f"uni{ord(c):04X}"


def add(n, u, fn):
    """A letter, without a headline."""
    def bare(k): r = fn(k); st, at = r if isinstance(r, tuple) else (r, {}); return st, {"nohead": 1, **at}
    _add(n, u, bare)


def letter(u, n=None):
    def deco(fn): add(n or f"uni{u:04X}", u, fn); return fn
    return deco


# ---------------------------------------------------------------- parts
def end_foot(k, s, x):
    """The end of a stem at x: a small foot to the right, or plain where a sign hangs from it."""
    if getattr(k, "plain", False):
        return s.l(x, 0.0)
    return s.l(x, 0.17).c(x, 0.06, x + 0.05, 0.0, x + 0.14, 0.0).l(x + 0.20, 0.0)


def foot(k, x): return end_foot(k, k.pen(x, 1), x)
def stem(x, **more): return dict(dict(stem=-1, xs=x), **more)


def ra_top(k, x=0.62, y=0.40, end=0.04):
    """The round head of ra: open to the left, down to the waist and out to the left."""
    return k.pen(0.05, 0.95).c(0.13, 0.99, 0.21, 1.0, 0.30, 1.0).c(x - 0.12, 1.0, x, 0.90, x, 0.74).c(x, 0.55, x - 0.14, y + 0.01, 0.30, y).l(end, y)


def leg(k, x=0.72, x0=0.20, y=0.40): return k.off(x0, y, x0 + 0.03, y - 0.10).c(x0 + 0.12, y - 0.27, x0 + 0.24, 0.02, x - 0.16, 0.0).l(x, 0.0)


def small(k, x=0.50, y=0.54, top=0.97, left=0.07):
    """The small bowl, open to the right, on top of i, gha, cha, da, dha."""
    m = (1 + y) / 2; return k.pen(x - 0.02, top).c(x - 0.09, 1.0, x - 0.15, 1.0, x - 0.21, 1.0).c(0.15, 1.0, left, 0.92, left, m + 0.03).c(left, m - 0.12, 0.17, y, 0.31, y).l(x, y)


def under(k, y=0.54, low=0.0, left=0.07):
    """The start of the bigger bowl below it, down to the middle of its foot."""
    m = (y + low) / 2; return k.pen(0.30, y).c(0.15, y, left, m + 0.13, left, m).c(left, low + 0.09, 0.23, low, 0.45, low)


def cup(k, x, low=0.26, flag=0.24):
    """The cup of pa with its flag, running into a stem at x."""
    return k.pen(0.0, 0.99).c(flag * 0.65, 1.0, flag, 0.95, flag, 0.82).l(flag, 0.52).c(flag, low + 0.07, flag + 0.10, low, flag + 0.26, low).c(x - 0.18, low, x - 0.08, low + 0.05, x - 0.03, low + 0.12)


# ---------------------------------------------------------------- vowels
def a_(k): return [k.pen(0.05, 0.95).c(0.13, 0.99, 0.20, 1.0, 0.28, 1.0).c(0.44, 1.0, 0.54, 0.91, 0.54, 0.77).c(0.54, 0.60, 0.42, 0.49, 0.26, 0.49).l(0.04, 0.49),
                   k.off(0.20, 0.49, 0.23, 0.40).c(0.28, 0.26, 0.42, 0.17, 0.60, 0.17).c(0.80, 0.17, 0.92, 0.28, 0.92, 0.46).l(0.92, 0.78), to(k, (0.92, 0.50), (1.30, 0.50)), foot(k, 1.30)]


AA = 0.50                                                  # from one stem to the next


@letter(0xA85)
def a(k): return a_(k), stem(1.30)


@letter(0xA86)
def aa(k): return a_(k) + [foot(k, 1.30 + AA)], stem(1.30 + AA)


def i_(k): return [small(k), under(k).c(0.75, 0.0, 0.95, 0.14, 0.95, 0.38)]


@letter(0xA87)
def i(k): st = i_(k); st[1].c(0.95, 0.60, 0.77, 0.78, 0.77, 1.03).c(0.77, 1.13, 0.82, 1.21, 0.90, 1.26); return st, dict(xs=0.80, bx=0.5, by=-0.14)


@letter(0xA88)
def ii(k): st = i_(k); st[1].c(0.95, 0.62, 0.70, 0.88, 0.70, 1.20).c(0.70, 1.42, 0.80, 1.52, 0.93, 1.52).c(1.08, 1.52, 1.16, 1.42, 1.17, 1.26); return st, dict(xs=0.95, bx=0.5, by=-0.14, rx=1.12)


def u_(k): return [k.pen(0.42, 0.96).c(0.50, 1.01, 0.56, 1.02, 0.63, 1.02).c(0.79, 1.02, 0.90, 0.94, 0.90, 0.80).c(0.90, 0.65, 0.77, 0.54, 0.62, 0.54).l(0.46, 0.54), k.pen(0.62, 0.54).c(0.82, 0.54, 0.93, 0.43, 0.93, 0.28).c(0.93, 0.11, 0.78, 0.0, 0.55, 0.0).c(0.24, 0.0, 0.07, 0.25, 0.07, 0.62)]


@letter(0xA89)
def u(k): st = u_(k); st[1].c(0.07, 1.12, 0.38, 1.46, 0.82, 1.47); return st, dict(xs=0.62, bx=0.55, by=-0.14)


@letter(0xA8A)
def uu(k): st = u_(k); st[1].c(0.07, 1.10, 0.32, 1.42, 0.71, 1.42).c(1.08, 1.42, 1.34, 1.22, 1.34, 0.86); st[1] = end_foot(k, st[1], 1.34); return st, dict(xs=1.34)


def ri_(k): return [k.pen(0.05, 0.80).c(0.16, 0.90, 0.27, 0.93, 0.38, 0.91).c(0.58, 0.87, 0.68, 0.66, 0.82, 0.56), to(k, (0.66, 0.73), (0.18, 0.22), z=False), foot(k, 0.87), k.pen(1.19, 0.52).c(1.28, 0.57, 1.33, 0.66, 1.33, 0.80)]


@letter(0xA8B)
def ri(k): return ri_(k) + [to(k, (0.87, 0.52), (1.20, 0.52), z=False).c(1.40, 0.52, 1.51, 0.43, 1.50, 0.29).c(1.49, 0.17, 1.42, 0.10, 1.32, 0.08)], dict(xs=0.87)


@letter(0xAE0)
def rii(k): return ri_(k) + [to(k, (0.87, 0.52), (1.20, 0.52), z=False).c(1.40, 0.52, 1.51, 0.46, 1.50, 0.35).c(1.49, 0.25, 1.42, 0.20, 1.33, 0.19), k.off(1.42, 0.21, 1.49, 0.15).c(1.58, 0.08, 1.58, -0.06, 1.52, -0.13).c(1.47, -0.20, 1.38, -0.23, 1.27, -0.23)], dict(xs=0.87)


def li_(k): return [k.pen(0.38, 0.05).c(0.19, 0.18, 0.07, 0.36, 0.07, 0.51).c(0.07, 0.67, 0.17, 0.76, 0.32, 0.76).c(0.47, 0.76, 0.57, 0.68, 0.57, 0.55).l(0.57, 0.38), k.stem(0.84, 1, 0.80)]


@letter(0xA8C)
def li(k): return li_(k) + [k.pen(0.57, 0.52).c(0.57, 0.68, 0.68, 0.76, 0.82, 0.76).c(0.98, 0.76, 1.08, 0.66, 1.08, 0.52).c(1.08, 0.30, 0.80, 0.24, 0.80, 0.02).c(0.80, -0.11, 0.90, -0.17, 1.04, -0.17).l(1.18, -0.15)], dict(xs=0.84, bx=0.95, by=-0.3)


@letter(0xAE1)
def lii(k): return li_(k) + [k.pen(0.57, 0.52).c(0.57, 0.68, 0.68, 0.76, 0.82, 0.76).c(0.98, 0.76, 1.08, 0.66, 1.08, 0.53).c(1.08, 0.36, 0.80, 0.32, 0.80, 0.13).c(0.80, 0.02, 0.90, -0.03, 1.02, -0.03).l(1.12, -0.02), k.off(0.96, -0.03, 0.88, -0.10).c(0.78, -0.18, 0.80, -0.38, 1.00, -0.38).l(1.14, -0.36)], dict(xs=0.84, bx=0.95, by=-0.5)


# ---------------------------------------------------------------- consonants
def ka_(k): return k.pen(0.74, 0.97).c(0.64, 1.0, 0.56, 1.0, 0.47, 1.0).c(0.28, 1.0, 0.17, 0.92, 0.17, 0.80).c(0.17, 0.64, 0.34, 0.60, 0.50, 0.54)
def slash(k): return k.pen(0.03, 0.40).l(0.90, 0.70)


@letter(0xA95)
def ka(k): return [ka_(k).c(0.70, 0.46, 0.80, 0.36, 0.80, 0.23).c(0.80, 0.08, 0.66, 0.0, 0.48, 0.0).c(0.32, 0.0, 0.18, 0.02, 0.07, 0.09), slash(k)], dict(xs=0.56, bx=0.50, by=-0.14)


@letter(0xA96)
def kha(k): return [k.pen(0.0, 0.99).c(0.15, 1.0, 0.22, 0.95, 0.22, 0.82).l(0.22, 0.52).c(0.22, 0.32, 0.32, 0.22, 0.49, 0.22).c(0.67, 0.22, 0.78, 0.33, 0.78, 0.52).l(0.78, 0.80), to(k, (0.78, 0.54), (1.14, 0.54)), foot(k, 1.14)], stem(1.14)


@letter(0xA97)
def ga(k): return [k.pen(0.08, 0.95).c(0.16, 0.99, 0.24, 1.0, 0.33, 1.0).c(0.52, 1.0, 0.64, 0.86, 0.64, 0.65).c(0.64, 0.43, 0.52, 0.28, 0.33, 0.28).c(0.20, 0.28, 0.10, 0.35, 0.05, 0.46), foot(k, 0.99)], stem(0.99)


def low_bowl(k, x, low=0.15): return k.pen(0.30, 0.55).c(0.15, 0.55, 0.07, 0.47, 0.07, 0.36).c(0.07, 0.21, 0.21, low, 0.39, low).c(0.60, low, 0.74, 0.23, x - 0.03, 0.35)


@letter(0xA98)
def gha(k): return [small(k, y=0.55), low_bowl(k, 0.86), foot(k, 0.86)], stem(0.86)


def dda_(k): return k.pen(0.68, 0.97).c(0.58, 1.0, 0.50, 1.0, 0.41, 1.0).c(0.23, 1.0, 0.13, 0.92, 0.13, 0.80).c(0.13, 0.62, 0.32, 0.58, 0.47, 0.52).c(0.66, 0.45, 0.77, 0.35, 0.77, 0.23).c(0.77, 0.08, 0.64, 0.0, 0.44, 0.0).c(0.26, 0.0, 0.11, 0.07, 0.04, 0.22)


@letter(0xA99)
def nga(k): return [dda_(k), k.spot(0.94, 0.74, 1.05)], dict(xs=0.45, bx=0.46, by=-0.14)


@letter(0xA9A)
def ca(k): return [ra_top(k, 0.60, 0.46), k.off(0.19, 0.46, 0.21, 0.40).c(0.28, 0.29, 0.40, 0.22, 0.56, 0.22).c(0.72, 0.22, 0.84, 0.28, 0.90, 0.37), foot(k, 0.93)], stem(0.93)


@letter(0xA9B)
def cha(k): return [small(k, 0.49 - 0.0014 * k.up), under(k).c(0.88, 0.0, 1.14, 0.28, 1.14, 0.64).c(1.14, 0.87, 1.04, 1.0, 0.88, 1.0).c(0.72, 1.0, 0.63, 0.90, 0.63, 0.77).c(0.63, 0.61, 0.77, 0.52, 1.0, 0.50).l(1.09, 0.49)], dict(xs=0.84, bx=0.54, by=-0.14)


def ja_(k, y=0.0):
    """From the curl over to the right, round the loop and up again. y: the foot of the loop."""
    f = lambda v: y + v * (0.60 - y) / 0.60
    return k.pen(0.46, 0.68).c(0.43, 0.59, 0.37, 0.54, 0.28, 0.54).c(0.14, 0.54, 0.07, 0.64, 0.07, 0.76).c(0.07, 0.92, 0.18, 1.0, 0.32, 1.0).c(0.52, 1.0, 0.66, 0.78, 0.78, 0.62).c(0.90, 0.47, 0.98, f(0.36), 0.98, f(0.23)).c(0.98, f(0.08), 0.89, y, 0.76, y).c(0.62, y, 0.53, f(0.09), 0.53, f(0.23)).c(0.53, f(0.40), 0.64, 0.52, 0.78, 0.66)


@letter(0xA9C)
def ja(k): return [ja_(k).l(1.17, 1.03)], dict(xs=0.90, bx=0.74, by=-0.14)


@letter(0xA9D)
def jha(k): return [k.pen(0.06, 0.90).c(0.16, 0.97, 0.24, 1.0, 0.33, 1.0).c(0.54, 1.0, 0.68, 0.80, 0.68, 0.54).c(0.68, 0.22, 0.52, 0.05, 0.32, 0.05).c(0.20, 0.05, 0.10, 0.11, 0.04, 0.22), to(k, (0.68, 0.60), (1.10, 1.02), z=False), k.off(0.68, 0.58, 0.78, 0.60).c(1.02, 0.66, 1.20, 0.52, 1.20, 0.32).c(1.20, 0.12, 1.08, 0.0, 0.92, 0.0).c(0.84, 0.0, 0.78, 0.03, 0.72, 0.09)], dict(xs=0.86, bx=0.88, by=-0.14)


@letter(0xA9E)
def nya(k): return [k.pen(0.09, 0.93).c(0.18, 0.99, 0.28, 1.0, 0.36, 1.0).c(0.54, 1.0, 0.65, 0.84, 0.65, 0.60).c(0.65, 0.36, 0.54, 0.21, 0.36, 0.21).c(0.22, 0.21, 0.12, 0.29, 0.05, 0.42), to(k, (0.65, 0.58), (1.05, 0.58)), foot(k, 1.05)], stem(1.05)


def tta_(k): return k.pen(0.12, 0.93).c(0.21, 0.98, 0.30, 1.0, 0.39, 1.0).c(0.56, 1.0, 0.67, 0.91, 0.67, 0.78).c(0.67, 0.60, 0.50, 0.56, 0.36, 0.49).c(0.18, 0.41, 0.07, 0.34, 0.07, 0.22).c(0.07, 0.08, 0.21, 0.0, 0.41, 0.0)


@letter(0xA9F)
def tta(k): return [tta_(k).c(0.58, 0.0, 0.70, 0.08, 0.78, 0.23)], dict(xs=0.46, bx=0.42, by=-0.14)


@letter(0xAA0)
def ttha(k): return [k.pen(0.73, 0.97).c(0.63, 1.0, 0.56, 1.0, 0.47, 1.0).c(0.32, 1.0, 0.23, 0.93, 0.23, 0.83).c(0.23, 0.70, 0.36, 0.65, 0.52, 0.59).c(0.72, 0.53, 0.84, 0.44, 0.84, 0.28).c(0.84, 0.10, 0.68, 0.0, 0.46, 0.0).c(0.24, 0.0, 0.08, 0.10, 0.08, 0.28).c(0.08, 0.43, 0.18, 0.54, 0.38, 0.63)], dict(xs=0.50, bx=0.46, by=-0.14)


@letter(0xAA1)
def dda(k): return [dda_(k)], dict(xs=0.45, bx=0.46, by=-0.14)


@letter(0xAA2)
def ddha(k): d = 0.0011 * k.up; return [tta_(k).c(0.70, 0.0, 0.88, 0.07, 0.88, 0.23).c(0.88, 0.36 - d, 0.78, 0.43 - d, 0.67, 0.43 - d).c(0.52 + d, 0.43 - d, 0.43 + d, 0.34 - d, 0.43 + d, 0.21).c(0.43 + d, 0.13, 0.46 + d, 0.07, 0.51 + d, 0.03)], dict(xs=0.46, bx=0.46, by=-0.14)


@letter(0xAA3)
def nna(k): return [k.pen(0.07, 1).l(0.07, 0.36).c(0.07, 0.20, 0.20, 0.17, 0.40, 0.12).c(0.62, 0.07, 0.72, 0.02, 0.71, -0.14), k.pen(0.40, 0.94).c(0.46, 0.99, 0.52, 1.0, 0.59, 1.0).c(0.76, 1.0, 0.86, 0.88, 0.86, 0.70).c(0.86, 0.51, 0.75, 0.40, 0.59, 0.40).c(0.49, 0.40, 0.41, 0.45, 0.36, 0.55), foot(k, 1.20)], stem(1.20)


@letter(0xAA4)
def ta(k): return [to(k, (0.80, 0.74), (0.50, 0.74), z=False).c(0.22, 0.74, 0.07, 0.60, 0.07, 0.42).c(0.07, 0.25, 0.18, 0.14, 0.35, 0.02), foot(k, 0.80)], stem(0.80)


@letter(0xAA5)
def tha(k): return [k.pen(0.24, 0.72).c(0.12, 0.72, 0.07, 0.79, 0.07, 0.85).c(0.07, 0.94, 0.16, 1.0, 0.27, 1.0).c(0.42, 1.0, 0.51, 0.91, 0.51, 0.79).c(0.51, 0.63, 0.34, 0.54, 0.07, 0.50).c(0.10, 0.32, 0.30, 0.22, 0.54, 0.22).c(0.68, 0.22, 0.78, 0.27, 0.84, 0.36), foot(k, 0.87)], stem(0.87)


@letter(0xAA6)
def da(k): return [small(k, 0.58, 0.54), under(k, 0.54).c(0.62, 0.0, 0.74, 0.03, 0.83, 0.12)], dict(xs=0.42, bx=0.46, by=-0.14)


@letter(0xAA7)
def dha(k): return [k.pen(0.40, 1.14).c(0.20, 1.06, 0.07, 0.96, 0.07, 0.81).c(0.07, 0.65, 0.17, 0.55, 0.31, 0.55).l(0.50, 0.55), low_bowl(k, 0.86), foot(k, 0.86)], stem(0.86)


@letter(0xAA8)
def na(k): return [to(k, (0.72, 0.65), (0.23, 0.65), z=False).l(0.23, 0.52).c(0.23, 0.39, 0.06, 0.39, 0.04, 0.54), foot(k, 0.72)], stem(0.72)


@letter(0xAAA)
def pa(k): return [cup(k, 0.80), foot(k, 0.80)], stem(0.80)


@letter(0xAAB)
def pha(k): return [ka_(k).c(0.70, 0.48, 0.80, 0.42, 0.80, 0.32).c(0.80, 0.19, 0.66, 0.12, 0.46, 0.12).l(0.05, 0.12), slash(k), k.off(0.32, 0.12, 0.36, 0.02).c(0.44, -0.18, 0.54, -0.28, 0.78, -0.28)], dict(xs=0.56, bx=0.62, by=-0.34)


@letter(0xAAC)
def ba(k): return [k.pen(0.44, 0.98).c(0.20, 0.97, 0.07, 0.80, 0.07, 0.57).c(0.07, 0.34, 0.20, 0.20, 0.38, 0.20).c(0.56, 0.20, 0.66, 0.32, 0.66, 0.50).l(0.66, 0.76), to(k, (0.66, 0.52), (1.03, 0.52)), foot(k, 1.03)], stem(1.03)


@letter(0xAAD)
def bha(k): return [k.pen(0.43, 0.05).c(0.20, 0.22, 0.07, 0.42, 0.07, 0.65).c(0.07, 0.87, 0.21, 1.0, 0.41, 1.0).c(0.61, 1.0, 0.70, 0.87, 0.70, 0.67).l(0.70, 0.46).c(0.70, 0.28, 0.50, 0.28, 0.48, 0.44), to(k, (0.70, 0.54), (1.15, 0.54)), foot(k, 1.15)], stem(1.15)


@letter(0xAAE)
def ma(k): return [k.pen(0.0, 0.99).c(0.16, 1.0, 0.25, 0.95, 0.25, 0.82).l(0.25, 0.38).c(0.25, 0.22, 0.05, 0.22, 0.03, 0.38), to(k, (0.25, 0.46), (0.82, 0.46)), foot(k, 0.82)], stem(0.82)


@letter(0xAAF)
def ya(k): return [k.pen(0.02, 1.0).l(0.10, 1.0).c(0.26, 1.0, 0.37, 0.94, 0.37, 0.80).c(0.37, 0.67, 0.26, 0.60, 0.08, 0.58).c(0.06, 0.34, 0.24, 0.20, 0.50, 0.20).c(0.66, 0.21, 0.77, 0.27, 0.83, 0.37), foot(k, 0.86)], stem(0.86)


@letter(0xAB0)
def ra(k): return [ra_top(k), leg(k)], dict(xs=0.42, bx=0.56, by=-0.12)


@letter(0xAB2)
def la(k): return [k.pen(0.56, 0.98).c(0.22, 1.02, 0.07, 0.78, 0.07, 0.54).c(0.07, 0.30, 0.24, 0.11, 0.52, 0.11).l(0.67, 0.15), k.pen(0.40, 0.52).l(0.90, 0.63), foot(k, 0.94)], stem(0.94)


@letter(0xAB3)
def lla(k): return [end_foot(k, k.pen(0.44, 0.98).c(0.20, 0.96, 0.07, 0.80, 0.07, 0.58).c(0.07, 0.34, 0.19, 0.22, 0.36, 0.22).c(0.56, 0.22, 0.64, 0.36, 0.64, 0.60).c(0.64, 0.88, 0.72, 1.0, 0.88, 1.0).c(1.04, 1.0, 1.12, 0.88, 1.12, 0.70), 1.12)], stem(1.12)


@letter(0xAB5)
def va(k): return [k.pen(0.54, 0.95).c(0.22, 1.0, 0.07, 0.82, 0.07, 0.60).c(0.07, 0.39, 0.23, 0.27, 0.44, 0.27).c(0.60, 0.27, 0.71, 0.32, 0.77, 0.42), foot(k, 0.80)], stem(0.80)


def curl(k): return k.pen(0.35, 0.67).c(0.20, 0.62, 0.07, 0.70, 0.07, 0.81).c(0.07, 0.94, 0.20, 1.0, 0.35, 1.0).c(0.54, 1.0, 0.66, 0.90, 0.66, 0.74).c(0.66, 0.55, 0.50, 0.41, 0.30, 0.40).l(0.04, 0.40)


@letter(0xAB6)
def sha(k): return [curl(k), leg(k), foot(k, 1.04)], stem(1.04)


@letter(0xAB7)
def ssa(k): return [cup(k, 0.86), to(k, (0.23, 0.92), (0.86, 0.52)), foot(k, 0.86)], stem(0.86)


@letter(0xAB8)
def sa(k): return [ra_top(k, 0.61), leg(k), k.pen(0.58, 0.58).l(0.96, 0.58), foot(k, 0.99)], stem(0.99)


@letter(0xAB9)
def ha(k): return [k.pen(0.72, 0.97).c(0.62, 1.0, 0.54, 1.0, 0.42, 1.0).c(0.24, 1.0, 0.16, 0.94, 0.16, 0.84).c(0.16, 0.73, 0.26, 0.68, 0.42, 0.68).c(0.68, 0.68, 0.82, 0.60, 0.82, 0.46).c(0.82, 0.32, 0.70, 0.24, 0.42, 0.24), k.pen(0.32, 0.68).c(0.16, 0.62, 0.07, 0.48, 0.07, 0.31).c(0.07, 0.07, 0.24, -0.08, 0.48, -0.08).c(0.60, -0.08, 0.70, -0.06, 0.79, 0.0)], dict(xs=0.44, bx=0.52, by=-0.22)


# ---------------------------------------------------------------- digits and signs that stand alone
def three_(k): return [k.pen(0.13, 0.94).c(0.23, 0.99, 0.32, 1.0, 0.41, 1.0).c(0.59, 1.0, 0.71, 0.92, 0.71, 0.78).c(0.71, 0.63, 0.58, 0.54, 0.43, 0.54).l(0.26, 0.54)]


@letter(0xABD)
def avagraha(k): return [dda_(k)], dict(xs=0.45)


@letter(0xAD0)
def om(k):
    return three_(k) + [k.pen(0.43, 0.54).c(0.62, 0.54, 0.74, 0.43, 0.74, 0.28).c(0.74, 0.10, 0.60, 0.0, 0.42, 0.0).c(0.24, 0.0, 0.12, 0.07, 0.04, 0.20), to(k, (0.72, 0.38), (0.86, 0.40), z=False).c(1.02, 0.44, 1.02, 0.70, 1.20, 0.70).c(1.34, 0.70, 1.42, 0.58, 1.42, 0.42).c(1.42, 0.18, 1.26, 0.04, 1.02, 0.12)] + hi.sign_moon(k, 0.86), dict(xs=0.80)


@letter(0xAE6)
def d0(k): return [k.ring(0.43, 0.50, 0.36, 0.40)]


@letter(0xAE7)
def d1(k): return [end_foot(k, k.pen(0.60, 0.66).c(0.53, 0.56, 0.44, 0.51, 0.33, 0.51).c(0.16, 0.51, 0.07, 0.61, 0.07, 0.75).c(0.07, 0.90, 0.17, 1.0, 0.33, 1.0).c(0.51, 1.0, 0.61, 0.90, 0.61, 0.72), 0.61)]


@letter(0xAE8)
def d2(k): return [ra_top(k, 0.66), leg(k, 0.80)]


@letter(0xAE9)
def d3(k): return three_(k) + [k.pen(0.43, 0.54).c(0.64, 0.54, 0.77, 0.43, 0.77, 0.28).c(0.77, 0.10, 0.62, 0.0, 0.43, 0.0).c(0.24, 0.0, 0.12, 0.07, 0.04, 0.20)]


@letter(0xAEA)
def d4(k): return [k.pen(0.04, 1.02).l(0.38, 0.70).c(0.60, 0.50, 0.74, 0.40, 0.74, 0.23).c(0.74, 0.08, 0.64, 0.0, 0.50, 0.0).c(0.36, 0.0, 0.26, 0.08, 0.26, 0.23).c(0.26, 0.40, 0.40, 0.50, 0.62, 0.70).l(0.96, 1.02)]


@letter(0xAEB)
def d5(k): return [cup(k, 0.78), foot(k, 0.78)]


@letter(0xAEC)
def d6(k): return [k.pen(0.64, 0.97).c(0.55, 1.0, 0.48, 1.0, 0.39, 1.0).c(0.18, 1.0, 0.07, 0.88, 0.07, 0.72).c(0.07, 0.53, 0.22, 0.45, 0.42, 0.45).c(0.56, 0.45, 0.64, 0.52, 0.66, 0.63), k.pen(0.57, 0.49).c(0.66, 0.42, 0.71, 0.34, 0.71, 0.24).c(0.71, 0.08, 0.57, 0.0, 0.38, 0.0).c(0.24, 0.0, 0.12, 0.05, 0.05, 0.16)]


@letter(0xAED)
def d7(k): return [k.pen(0.07, 0.46).c(0.07, 0.16, 0.25, 0.0, 0.50, 0.0).c(0.80, 0.0, 0.96, 0.26, 0.96, 0.62).c(0.96, 0.86, 0.85, 1.0, 0.67, 1.0).c(0.49, 1.0, 0.38, 0.89, 0.38, 0.76).c(0.38, 0.60, 0.50, 0.51, 0.70, 0.50).l(0.92, 0.49)]


@letter(0xAEE)
def d8(k): return [k.pen(0.70, 1.0).l(0.24, 0.50).c(0.12, 0.37, 0.07, 0.29, 0.07, 0.20).c(0.07, 0.06, 0.20, 0.0, 0.40, 0.0).c(0.56, 0.0, 0.68, 0.04, 0.78, 0.13)]


@letter(0xAEF)
def d9(k): return [k.pen(0.62, 0.99).c(0.26, 1.02, 0.07, 0.78, 0.07, 0.48).c(0.07, 0.17, 0.25, 0.0, 0.52, 0.0).c(0.68, 0.0, 0.80, 0.03, 0.90, 0.12), k.pen(0.40, 0.50).l(0.92, 0.60)]


@letter(0xAF0)
def short(k): return [k.ring(0.24, 0.40, 0.20, 0.20)]


def ru_(k): return three_(k) + [k.pen(0.43, 0.54).c(0.66, 0.54, 0.77, 0.42, 0.77, 0.28).c(0.77, 0.13, 0.64, 0.05, 0.46, 0.05).l(0.05, 0.05), k.off(0.32, 0.05, 0.37, -0.05).c(0.44, -0.20, 0.54, -0.28, 0.76, -0.28)]


@letter(0xAF1)
def rupee(k): return ru_(k) + [k.ring(1.18, 0.20, 0.20, 0.20)]


@letter(0x964)
def danda(k): return [k.stem(0)], dict(pad=0.16)


@letter(0x965)
def dandas(k): return [k.stem(0), k.stem(0.27)], dict(pad=0.16)


@letter(0x25CC)
def circle(k):
    return [k.spot(0.34 * math.cos(t * math.pi / 6), 0.46 + 0.34 * math.sin(t * math.pi / 6), 0.52) for t in range(12)], dict(xs=0, bx=0, bare=1)


@letter(0xAF9)
def zha(k): d = 0.0008 * k.up; return [ja_(k).l(1.17, 1.03)] + [k.spot(x, y, 0.92) for x, y in ((0.56 - d, -0.24 - d), (0.88 + d, -0.24 - d), (0.72, -0.44 - 2 * d))], dict(xs=0.90, bx=0.74, by=-0.5)


# ---------------------------------------------------------------- signs above, drawn over a stem at x
def sign_e(k, x): u = 0.0015 * k.up; return [k.pen(x, 1).c(x - 0.06, 1.24 + u, x - 0.16, 1.46 + u, x - 0.42 + 0.0007 * k.up, 1.48 + u)]
def sign_ai(k, x): u = 0.0008 * k.up; return sign_e(k, x) + [k.pen(x, 1).c(x - 0.12, 1.14, x - 0.26, 1.24 + u, x - 0.48, 1.22 + u)]
def sign_candra(k, x): return [k.pen(x - 0.46, 1.50).c(x - 0.36, 1.30, x - 0.22, 1.18, x - 0.06, 1.18).c(x + 0.04, 1.18, x + 0.12, 1.22, x + 0.18, 1.29)]


LIFT = {sign_e: 0.27, sign_ai: 0.27, sign_candra: 0.0}      # how far to the right a dot stands after a sign


def over(base, sign):
    """A vowel made of a letter and a sign over its stem."""
    def fn(k): st, at = parts(LETTERS, base, k); s = sign(k, at["xs"]); return st + s, dict(at, free=len(s), lift=LIFT[sign], stem=len(st) - 1)
    return fn


for _u, _base, _sign in ((0xA8D, "uni0A85", sign_candra), (0xA8F, "uni0A85", sign_e), (0xA90, "uni0A85", sign_ai), (0xA91, "uni0A86", sign_candra), (0xA93, "uni0A86", sign_e), (0xA94, "uni0A86", sign_ai)):
    letter(_u)(over(_base, _sign))


# ---------------------------------------------------------------- vowel signs that stand on the line
def stemmed(sign=None):
    def fn(k): s = sign(k, 0) if sign else []; return [foot(k, 0)] + s, dict(xs=0, free=len(s), stem=0, lift=LIFT.get(sign, 0))
    return fn


for _u, _sign in ((0xABE, None), (0xAC9, sign_candra), (0xACB, sign_e), (0xACC, sign_ai)):
    letter(_u)(stemmed(_sign))

REACH = {"": 0.90, ".w1": 0.72, ".w3": 1.10, ".w4": 1.34, ".w5": 1.62, ".w6": 1.96}      # how far the sign i reaches over: chosen by the width of what follows


def short_i(r):
    return lambda k: ([foot(k, 0), k.pen(0, 1).c(0, 1.32, 0.12, 1.52, 0.18 + 0.16 * r, 1.52).c(0.16 + 0.56 * r, 1.52, r - 0.10, 1.40, r, 1.21)], dict(xs=0, free=1, stem=0))


for _tag, _r in REACH.items():
    add("uni0ABF" + _tag, None if _tag else 0xABF, short_i(_r))


@letter(0xAC0)
def long_i(k): return [foot(k, 0), k.pen(0, 1).c(0, 1.32, -0.09, 1.52, -0.26, 1.52).c(-0.44, 1.52, -0.52, 1.40, -0.51, 1.21)], dict(xs=0, free=1, stem=0, lift=0.27)


@letter(0xA83)
def visarga(k): return [k.spot(0.12, 0.72, 1.1), k.spot(0.12, 0.22, 1.1)], dict(bare=1)


# ---------------------------------------------------------------- signs above and below
def full(k, st): return hi.full(k, st)


mark(0xAC7, "top")(lambda k: full(k, sign_e(k, 0)))
mark(0xAC8, "top")(lambda k: full(k, sign_ai(k, 0)))
mark(0xAC5, "top")(lambda k: full(k, sign_candra(k, 0)))
mark(0xA82, "top")(lambda k: [k.spot(-0.03, 1.35, 1.30)])
mark(0xA81, "top")(lambda k: [k.pen(-0.24, 1.40).c(-0.17, 1.17, 0.17, 1.17, 0.24, 1.40), k.spot(0, 1.52, 0.94)])
mark(None, "top", "moon.right")(lambda k: [k.pen(-0.08, 1.40).c(-0.01, 1.17, 0.33, 1.17, 0.40, 1.40), k.spot(0.16, 1.52, 0.94)])
mark(None, "top", "reph")(lambda k: full(k, [k.pen(0, 1).c(-0.18, 1.14, -0.12, 1.44, 0.08, 1.44).c(0.17, 1.44, 0.23, 1.40, 0.26, 1.33)]))


@mark(None, "top", "reph.join")
def m_reph_join(k):
    """Ra over a stem that already has a sign: both leave the stem at one point."""
    x = -0.27 - 0.75 * k.up / k.q; return full(k, [k.pen(x, 1).c(x + 0.03, 1.22, x + 0.12, 1.45, x + 0.30, 1.45)])


mark(0xAC1, "bot")(hi.m_u)
mark(0xAC2, "bot")(lambda k: full(k, [k.pen(0.08, -0.48).c(-0.14, -0.56, -0.35, -0.46, -0.35, -0.28).c(-0.35, -0.10, -0.18, -0.03, 0.0, -0.05).c(0.16, -0.08, 0.26, -0.32, 0.48, -0.50)]))
mark(0xAC3, "bot")(hi.m_ri)
mark(0xAC4, "bot")(hi.m_rii)
mark(0xAE2, "bot")(hi.m_l)
mark(0xAE3, "bot")(hi.m_ll)
mark(None, "bot", "rakar")(lambda k: full(k, [k.pen(-0.24, -0.18).l(0, 0.05).l(0.24, -0.18)]))
mark(0xABC, "bot")(lambda k: [k.spot(-0.26, -0.21 - 0.0016 * k.up, 1.08)])
mark(0xACD, "bot")(lambda k: full(k, [k.pen(0.0, -0.18).l(0.32, -0.42)]))
mark(0xAFA, "high")(lambda k: full(k, [k.pen(-0.14, 1.36).c(-0.10, 1.46, 0.12, 1.48, 0.12, 1.34).c(0.12, 1.26, 0.04, 1.24, 0.0, 1.14)]))
mark(0xAFB, "high")(lambda k: full(k, [k.pen(-0.24, 1.36).c(-0.26, 1.16, 0.0, 1.10, 0.0, 1.32), k.pen(0.0, 1.32).c(0.0, 1.10, 0.26, 1.16, 0.24, 1.36)]))
mark(0xAFC, "high")(lambda k: full(k, [k.pen(-0.28, 1.16).c(-0.16, 1.36, 0.04, 1.08, 0.28, 1.32)]))
mark(0xAFD, "high")(lambda k: [k.spot(-0.15, 1.16, 0.88), k.spot(0.15, 1.16, 0.88), k.spot(0, 1.38, 0.88)])
mark(0xAFE, "high")(lambda k: full(k, [k.ring(0, 1.28, 0.13, 0.13)]))
mark(0xAFF, "high")(lambda k: full(k, [k.ring(-0.17, 1.28, 0.12, 0.13), k.ring(0.17, 1.28, 0.12, 0.13)]))

EXIT = {"uni0AC7": (0.27, 0), "uni0AC8": (0.27, 0), "uni0AC5": (0, 0.16), "reph": (0.42, -0.20), "reph.join": (0.27, -0.15), "rakar": (0, -0.42), "uni0AC1": (0, -0.42), "uni0AC2": (0, -0.50), "uni0AC3": (0, -0.34), "uni0AC4": (0, -0.46)}
ATTACHED = {"uni0AC7", "uni0AC8", "reph", "reph.join", "rakar", "uni0AC1", "uni0AC2", "uni0AC3", "uni0AC4", "uni0AE2", "uni0AE3"}


# ---------------------------------------------------------------- joined letters with a shape of their own
JOINED = {}                                                # name: the letters it is made of


def join(text):
    n = "_".join(name(c) for c in text)

    def deco(fn): JOINED[n] = text; add(n, None, fn); return fn
    return deco


@join("કષ")
def ksha(k):
    s = k.pen(0.32, 0.72).c(0.20, 0.70, 0.12, 0.77, 0.12, 0.85).c(0.12, 0.96, 0.23, 1.02, 0.37, 1.02).c(0.54, 1.02, 0.64, 0.95, 0.64, 0.84).c(0.64, 0.68, 0.46, 0.62, 0.32, 0.54).c(0.15, 0.45, 0.07, 0.37, 0.07, 0.26).c(0.07, 0.13, 0.20, 0.07, 0.38, 0.07).c(0.52, 0.07, 0.62, 0.13, 0.67, 0.24)
    return [s, k.off(0.40, 0.07, 0.43, -0.02).c(0.47, -0.14, 0.55, -0.20, 0.72, -0.20), k.pen(0.42, 0.59).l(1.03, 0.59), foot(k, 1.06)], stem(1.06)


@join("જઞ")
def jnya(k):
    return [to(k, (1.08, 0.88), (0.40, 0.88), z=False).c(0.20, 0.88, 0.11, 0.81, 0.11, 0.70).c(0.11, 0.54, 0.30, 0.52, 0.46, 0.46).c(0.64, 0.40, 0.72, 0.34, 0.72, 0.24).c(0.72, 0.12, 0.60, 0.05, 0.42, 0.05).l(0.05, 0.05), k.off(0.32, 0.05, 0.36, -0.05).c(0.42, -0.16, 0.50, -0.22, 0.68, -0.22), foot(k, 1.08)], stem(1.08)


@join("તર")
def tra(k): return [k.pen(0.03, 0.80).c(0.14, 0.89, 0.24, 0.92, 0.35, 0.90).c(0.56, 0.87, 0.66, 0.68, 0.80, 0.56), k.off(0.76, 0.58, 0.66, 0.51).l(0.18, 0.21), foot(k, 0.86)], stem(0.86)


def sha_top(k): return k.pen(0.36, 0.68).c(0.24, 0.65, 0.15, 0.73, 0.15, 0.83).c(0.15, 0.95, 0.28, 1.02, 0.43, 1.02).c(0.60, 1.02, 0.71, 0.95, 0.71, 0.84).c(0.71, 0.66, 0.44, 0.51, 0.04, 0.42)


@join("શર")
def shra(k): return [sha_top(k), k.pen(0.58, 0.64).c(0.72, 0.58, 0.86, 0.56, 1.03, 0.56), to(k, (1.06, 0.50), (0.32, 0.12), z=False), foot(k, 1.06)], stem(1.06)


def da_top(k, x=0.0, low=0.22):
    """Da with its foot free for a second letter: a neck, a bowl, and the tail that carries the second letter."""
    s = k.pen(x + 0.62, 1.04).c(x + 0.64, 0.86, x + 0.48, 0.79, x + 0.32, 0.70).c(x + 0.14, 0.60, x + 0.07, 0.52, x + 0.07, 0.43).c(x + 0.07, low + 0.07, x + 0.18, low, x + 0.35, low).l(x + 0.62, low)
    return [s, k.pen(x + 0.42, low + 0.15).c(x + 0.56, low + 0.23, x + 0.65, low + 0.14, x + 0.65, low + 0.02).c(x + 0.65, low - 0.10, x + 0.73, -0.04, x + 0.84, -0.18)]


@join("દર")
def d_ra(k): return da_top(k) + [k.off(0.62, 0.18, 0.50, 0.10).l(0.10, -0.14)], dict(xs=0.56, bx=0.60, by=-0.24)


@join("દદ")
def d_da(k): return [small(k, 0.58, 0.56), under(k, 0.56, 0.04).l(0.58, 0.04), k.pen(0.40, 0.18).c(0.54, 0.26, 0.66, 0.18, 0.66, 0.05).c(0.66, -0.08, 0.74, -0.20, 0.88, -0.25)], dict(xs=0.42, bx=0.6, by=-0.3)


@join("દધ")
def d_dha(k): return da_top(k, 0.38) + [k.pen(0.27, 0.52).c(0.14, 0.47, 0.07, 0.40, 0.07, 0.30).c(0.07, 0.19, 0.16, 0.13, 0.36, 0.12), k.pen(0.28, 0.12).c(0.18, 0.09, 0.14, 0.02, 0.14, -0.05).c(0.14, -0.18, 0.26, -0.26, 0.43, -0.26).c(0.66, -0.26, 0.90, -0.14, 1.03, 0.10)], dict(xs=0.94, bx=0.7, by=-0.34)


@join("દવ")
def d_va(k): return da_top(k, 0.30) + [k.pen(0.24, 0.24).c(0.13, 0.19, 0.07, 0.10, 0.07, 0.0).c(0.07, -0.15, 0.19, -0.25, 0.37, -0.25).c(0.60, -0.25, 0.82, -0.12, 0.95, 0.10)], dict(xs=0.86, bx=0.6, by=-0.34)


@join("દબ")
def d_ba(k): st, at = d_va(k); return st + [k.off(0.17, 0.16, 0.28, 0.06).l(0.58, -0.20)], at


@join("દગ")
def d_ga(k): return da_top(k) + [k.off(0.36, 0.22, 0.41, 0.12).c(0.44, 0.06, 0.44, 0.0, 0.44, -0.06).c(0.44, -0.21, 0.35, -0.30, 0.23, -0.30).c(0.15, -0.30, 0.09, -0.27, 0.04, -0.20)], dict(xs=0.56, bx=0.6, by=-0.4)


@join("દઘ")
def d_gha(k): return da_top(k, 0.42) + [k.pen(0.34, 0.48).c(0.17, 0.49, 0.07, 0.41, 0.07, 0.30).c(0.07, 0.19, 0.16, 0.13, 0.36, 0.12), k.pen(0.28, 0.12).c(0.18, 0.09, 0.14, 0.02, 0.14, -0.05).c(0.14, -0.18, 0.26, -0.26, 0.45, -0.26).c(0.68, -0.26, 0.94, -0.14, 1.07, 0.10)], dict(xs=0.98, bx=0.7, by=-0.34)


@join("દન")
def d_na(k): return da_top(k) + [to(k, (0.67, 0.12), (0.32, -0.10), z=False).c(0.36, -0.20, 0.31, -0.29, 0.21, -0.29).c(0.10, -0.29, 0.06, -0.22, 0.09, -0.13)], dict(xs=0.56, bx=0.6, by=-0.4)


@join("દમ")
def d_ma(k):
    return [k.pen(0.09, 1.12).c(0.16, 1.15, 0.21, 1.16, 0.27, 1.16).c(0.38, 1.16, 0.43, 1.11, 0.43, 1.03).c(0.43, 0.88, 0.07, 0.88, 0.07, 0.65).c(0.07, 0.55, 0.17, 0.50, 0.32, 0.50).l(0.42, 0.50).c(0.52, 0.50, 0.56, 0.45, 0.56, 0.36).l(0.56, 0.18).c(0.56, 0.0, 0.34, 0.0, 0.33, 0.16), to(k, (0.56, 0.25), (0.96, 0.25)), foot(k, 0.96)], stem(0.96)


@join("દભ")
def d_bha(k):
    return da_top(k, 0.24) + [k.pen(0.25, -0.46).c(0.12, -0.34, 0.07, -0.22, 0.07, -0.10).c(0.07, 0.02, 0.14, 0.09, 0.23, 0.09).c(0.36, 0.09, 0.40, -0.02, 0.44, -0.12), to(k, (0.91, 0.12), (0.44, -0.12), z=False).c(0.48, -0.22, 0.44, -0.31, 0.36, -0.32)], dict(xs=0.80, bx=0.7, by=-0.4)


@join("દય")
def d_ya(k):
    return [k.pen(0.09, 1.12).c(0.16, 1.15, 0.21, 1.16, 0.27, 1.16).c(0.38, 1.16, 0.43, 1.11, 0.43, 1.03).c(0.43, 0.88, 0.07, 0.88, 0.07, 0.66).c(0.07, 0.53, 0.17, 0.46, 0.32, 0.46).l(0.51, 0.46), k.pen(0.30, 0.46).c(0.15, 0.46, 0.09, 0.37, 0.09, 0.28).c(0.09, 0.07, 0.22, 0.0, 0.42, 0.0).c(0.58, 0.0, 0.70, 0.06, 0.77, 0.18), foot(k, 0.8)], stem(0.8)


def ha_top(k, x=0.74):
    """Ha with its lower right free for a second letter: its two bows, and the long curve at the left. The inner bow is still open."""
    return [k.pen(0.62, 0.97).c(0.54, 1.0, 0.48, 1.0, 0.38, 1.0).c(0.22, 1.0, 0.15, 0.95, 0.15, 0.86).c(0.15, 0.77, 0.24, 0.72, 0.38, 0.72).c(x - 0.12, 0.72, x, 0.64, x, 0.48),
            k.pen(0.30, 0.72).c(0.15, 0.66, 0.07, 0.50, 0.07, 0.30).c(0.07, 0.04, 0.26, -0.12, 0.62, -0.15)]


@join("હમ")
def h_ma(k): a, b = ha_top(k, 0.70); return [a.l(0.70, 0.16).c(0.70, 0.0, 0.46, 0.0, 0.44, 0.16), b, to(k, (0.70, 0.26), (1.14, 0.26)), foot(k, 1.14)], stem(1.14)


@join("હય")
def h_ya(k): a, b = ha_top(k, 0.70); return [a.c(0.70, 0.40, 0.58, 0.36, 0.38, 0.34).c(0.40, 0.16, 0.54, 0.06, 0.74, 0.06).c(0.90, 0.06, 1.00, 0.10, 1.07, 0.18), b, foot(k, 1.10)], stem(1.10)


@join("હન")
def h_na(k): a, b = ha_top(k, 0.80); return [end_foot(k, a, 0.80), b, to(k, (0.80, 0.38), (0.52, 0.38), z=False).l(0.52, 0.30).c(0.52, 0.17, 0.36, 0.17, 0.35, 0.30)], dict(xs=0.44, bx=0.80, by=0)


@join("હવ")
def h_va(k): a, b = ha_top(k, 0.82); return [end_foot(k, a, 0.82), b, k.pen(0.62, 0.50).c(0.46, 0.52, 0.36, 0.44, 0.36, 0.32).c(0.36, 0.20, 0.46, 0.13, 0.57, 0.14).c(0.67, 0.15, 0.74, 0.18, 0.79, 0.24)], dict(xs=0.44, bx=0.82, by=0)


@join("હલ")
def h_la(k): a, b = ha_top(k, 0.84); return [end_foot(k, a, 0.84), b, k.pen(0.60, 0.50).c(0.46, 0.52, 0.36, 0.44, 0.36, 0.31).c(0.36, 0.17, 0.46, 0.10, 0.62, 0.13), k.pen(0.58, 0.30).l(0.80, 0.35)], dict(xs=0.44, bx=0.84, by=0)


@join("હર")
def h_ra(k): a, b = ha_top(k, 0.80); return [a.l(0.80, 0.02), b, to(k, (0.80, 0.50), (0.38, 0.17), z=False)], dict(xs=0.44, bx=0.52, by=-0.24)


@letter(None, "ha_ri")
def ha_ri(k): a, b = ha_top(k, 0.80); return [a.c(0.80, 0.34, 0.68, 0.32, 0.56, 0.33).c(0.38, 0.35, 0.36, 0.23, 0.44, 0.15).c(0.54, 0.07, 0.72, 0.07, 0.84, 0.14), b], dict(xs=0.44)


@join("તત")
def t_ta(k): return [to(k, (0.92, 0.73), (0.03, 0.73), z=False), k.pen(0.62, 0.73).c(0.38, 0.73, 0.28, 0.60, 0.28, 0.44).c(0.28, 0.27, 0.38, 0.16, 0.54, 0.02), foot(k, 0.92)], stem(0.92)


@join("નન")
def n_na(k): return [to(k, (0.84, 0.76), (0.27, 0.76), z=False).l(0.27, 0.62).c(0.27, 0.46, 0.07, 0.46, 0.05, 0.62), to(k, (0.84, 0.54), (0.36, 0.20), z=False).c(0.42, 0.10, 0.36, 0.01, 0.26, 0.01).c(0.15, 0.01, 0.11, 0.09, 0.14, 0.18), foot(k, 0.84)], stem(0.84)


@join("ગન")
def g_na(k):
    return [k.pen(0.08, 0.95).c(0.16, 0.99, 0.24, 1.0, 0.33, 1.0).c(0.50, 1.0, 0.60, 0.90, 0.60, 0.75).c(0.60, 0.59, 0.50, 0.49, 0.33, 0.49).c(0.20, 0.49, 0.10, 0.54, 0.05, 0.64),
            to(k, (0.98, 0.58), (0.50, 0.20), z=False).c(0.56, 0.10, 0.50, 0.01, 0.40, 0.01).c(0.29, 0.01, 0.25, 0.09, 0.28, 0.18), foot(k, 0.98)], stem(0.98)


@letter(None, "ra_u")
def ra_u(k): return [ra_top(k, 0.60), leg(k, 0.74), k.off(0.60, 0.70, 0.68, 0.74).c(0.86, 0.80, 1.02, 0.68, 1.02, 0.50).c(1.02, 0.34, 0.92, 0.24, 0.78, 0.28)], dict(xs=0.42, bx=0.56)


@letter(None, "ra_uu")
def ra_uu(k): return ru_(k), dict(xs=0.42, bx=0.56)


@letter(None, "da_ri")
def da_ri(k): return [small(k, 0.58, 0.54), under(k, 0.54, 0.02).c(0.60, 0.02, 0.70, 0.06, 0.70, 0.13).c(0.70, 0.20, 0.62, 0.22, 0.56, 0.20), k.off(0.60, 0.03, 0.56, -0.05).c(0.50, -0.20, 0.62, -0.28, 0.82, -0.22)], dict(xs=0.42)


@letter(None, "ja_aa")
def ja_aa(k): return [ja_(k).c(0.92, 0.80, 1.08, 1.0, 1.28, 1.0).l(1.36, 1.0), foot(k, 1.36)], stem(1.36)


@letter(None, "ja_ii")
def ja_ii(k): return [ja_(k, 0.20).c(0.94, 0.80, 1.06, 1.03, 1.20, 1.03).c(1.38, 1.03, 1.50, 0.80, 1.50, 0.50).c(1.50, 0.02, 1.20, -0.22, 0.78, -0.22).c(0.46, -0.22, 0.20, -0.10, 0.06, 0.14)], dict(xs=1.16)


# Two round letters, one over the other: the upper one flat, the lower one small under it
for _t in ("ટટ", "ટઠ", "ઠઠ", "ડડ", "ડઢ", "ઢઢ"):
    def _stack(k, t=_t):
        a = parts(LETTERS, name(t[0]), k)[0]; b = parts(LETTERS, name(t[1]), k)[0]
        return moved(a, 0.84, 0.64, 0.02 * k.q, 0.36 * k.H, 0.84) + moved(b, 0.84, 0.64, 0.06 * k.q, -0.44 * k.H, 0.84), dict(xs=0.42, bx=0.42, by=-0.58)
    join(_t)(_stack)


# ---------------------------------------------------------------- letters made from others
STEMS = "ખગઘચઞણતથધનપબભમયલવશષસ"                      # these lose their stem in a half letter
ROUND = "ટઠડઢછદહળઙરજઝ"                                 # these keep their shape and stand close to the next letter
TOUCH = "તનલમભચઞસ"                                      # half letters that end in a bar: it runs up to the next letter
LEG = STEMS                                               # ra after them is a leg at the stem


def made(new, base, *steps, code=None):
    def fn(k):
        r = parts(LETTERS, base, k)
        for f in steps:
            r = f(k, *r)
        return r
    add(new, code, fn)


def close(k, st, at): return st, dict(at, rx=(hg.span([s for s in st if not isinstance(s, Dot)])[1] + k.w) / k.q - 0.10)


def reach_out(k, st, at):
    """Half ka and pha: the slash turns into a bar that runs to the next letter."""
    st = list(st); st[1] = k.pen(0.03, 0.40).l(0.45, 0.55).l(1.00, 0.55); return st, dict(at, rx=0.98)


def ka_ra(k, st, at): return st + [k.off(0.40, 0.52, 0.34, 0.42).l(0.24, 0.24)], at


for _c in "કફ":
    made(name(_c) + ".half", name(_c), reach_out); made(name(_c) + ".ra", name(_c), ka_ra); made(name(_c) + ".ra.half", name(_c) + ".ra", reach_out)
for _c in STEMS:
    _n = name(_c); made(_n + ".half", _n, lambda k, st, at, t=112 if _c in TOUCH else 0: hg.half(k, st, at, t))
    if _c not in "તશ":
        made(_n + ".ra", _n, lambda k, st, at, h=0.90 if _c in "ઘચથધપયવષસ" else 1.0: hg.with_ra(k, st, at, h)); made(_n + ".ra.half", _n + ".ra", hg.half)
for _n in ("uni0A95_uni0AB7", "uni0A9C_uni0A9E", "uni0AA4_uni0AB0", "uni0AB6_uni0AB0"):
    made(_n + ".half", _n, hg.half)
for _c in ROUND:
    if _c != "જ":
        made(name(_c) + ".half", name(_c), close)


@letter(None, "uni0A9C.half")
def ja_half(k): return [ja_(k).l(1.02, 0.86)], dict(rx=1.04)


class Probe:
    """Regular's measures, to ask a letter for its facts before the build."""
    W, xh, cap = 72, 540, 730


# A sign hung from the stem takes the place of the foot
HUNG = []


def hung(n):
    def fn(k):
        k.plain = True
        try:
            return parts(LETTERS, n, k)
        finally:
            k.plain = False
    add(n + ".f", None, fn); HUNG.append(n)


for _n, (_u, _) in list(LETTERS.items()):
    if not _n.endswith(".half") and not _n.startswith("uni0ABF") and "stem" in parts(LETTERS, _n, K(Probe))[1]:
        hung(_n)


# ---------------------------------------------------------------- font rules
def features(met, k):
    v = "uni0ACD"; r = "uni0AB0"; L = []; rule = lambda tag, rows: L.append(f"feature {tag} {{\n" + "".join(f" sub {a} by {b};\n" for a, b in rows) + f"}} {tag};")
    own = ("કષ", "જઞ", "તર", "શર", "દર", "હર"); pair = lambda t: f"{name(t[0])}_{name(t[1])}"
    rule("akhn", [(f"{name(t[0])} {v} {name(t[1])}", pair(t)) for t in own[:2]]); rule("rphf", [(f"{r} {v}", "reph")])
    rule("rkrf", [(f"{name(t[0])} {v} {r}", pair(t)) for t in own[2:]] + [(f"{name(c)} {v} {r}", f"{name(c)}.ra") for c in STEMS + "કફ" if c not in "તશ"]); rule("blwf", [(f"{v} {r}", "rakar")])
    halves = [n[:-5] for n in LETTERS if n.endswith(".half")]; rule("half", [(f"{n} {v}", f"{n}.half") for n in halves])
    rule("pres", [(f"{name(t[0])}.half {name(t[1])}", n) for n, t in JOINED.items() if t not in own])
    half_n = [n for n in LETTERS if n.endswith(".half")]
    full = [n for n in LETTERS if n in met and not n.endswith((".half", ".f")) and n not in ("ra_u", "ra_uu", "da_ri", "ha_ri", "ja_aa", "ja_ii") and (LETTERS[n][0] is None and not n.startswith("uni0ABF") or 0xA95 <= (LETTERS[n][0] or 0) <= 0xAB9 or LETTERS[n][0] == 0xAF9)]
    L.append("feature psts {\n" + hg.reach_rules(LETTERS, REACH, "uni0ABF", met, k, half_n, full))
    every = "[" + " ".join(HUNG) + "]"; plain = "[" + " ".join(n + ".f" for n in HUNG) + "]"; hang = "[uni0AC1 uni0AC2 uni0AC3 uni0AC4 uni0AE2 uni0AE3]"
    L.append(f" lookup FOOT {{\n  sub {every}' {hang} by {plain};\n  sub {every}' uni0ABC {hang} by {plain};\n }} FOOT;\n}} psts;")
    lean = [n for n in LETTERS if n in met and parts(LETTERS, n, k)[1].get("lift")] + ["uni0AC7", "uni0AC8", "reph", "reph.join"]
    L.append(f"feature abvs {{\n sub [{' '.join(lean)}] uni0A81' by moon.right;\n sub [uni0AC0 uni0AC7 uni0AC8 uni0ACB uni0ACC] reph' by reph.join;\n}} abvs;")
    rule("blws", [(f"{r} uni0AC1", "ra_u"), (f"{r} uni0AC2", "ra_uu"), ("uni0AA6 uni0AC3", "da_ri"), ("uni0AB9 uni0AC3", "ha_ri"), ("uni0A9C uni0ABE", "ja_aa"), ("uni0A9C uni0AC0", "ja_ii")])
    return "\n".join(L) + "\n"


def mark_code(at, box, p):
    import sys
    return hg.mark_code(sys.modules[__name__], at, box, p)
