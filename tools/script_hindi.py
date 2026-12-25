"""Arbux Hindi: original drawings for Devanagari, the script of Hindi, Marathi, Nepali and Sanskrit.

A labelled preview until native readers approve it (docs/overseas-scripts.md). What every character must look like: docs/scripts/hindi.txt.
Letters are drawn without their headline, in letter units (tools/hanging.py). Half letters, letters with ra and dotted letters are made from the whole ones.
"""
import hanging as hg
from hanging import moved, parts
from loops import wide
from skeleton import S, Dot

LETTERS, MARKS, letter, mark, add = hg.alphabet()
COMPOSED = {}
METRICS = (1010, -410)
SPACE = 0.80
K = hg.K
SIDES = 0.92                                               # side space, as a factor of Arbux Sans


def height(P): return K(P).T
def name(c): return f"uni{ord(c):04X}"


# ---------------------------------------------------------------- parts
def three(k, y=0.54, r=0.56, low=0.0):
    """The lower bowl of a and u: from the waist round the right side to a tail at the left."""
    return k.pen(0.23, y).c(0.44, y, r, low + 0.44, r, low + 0.26).c(r, low + 0.09, 0.44, low, 0.31, low).c(0.14, low, 0.02, 0.17, -0.07, 0.46)


def cup(k, x0, xs, y=0.24, r=0.34, foot=0.38):
    """A left side at x0 that comes down from the headline into a bowl and meets the stem xs."""
    return k.pen(x0, 1).l(x0, 0.52).c(x0, y + 0.09, x0 + 0.10, y, x0 + r * 0.95, y).c(xs - 0.12, y, xs - 0.05, y + 0.05, xs, foot)


def drop(k, xs, h=0.60, r=0.34):
    """The hook of ka and pha: from the stem up, over to the right and down."""
    return k.pen(xs, h - 0.06).c(xs + 0.06, h + 0.10, xs + r * 0.55, h + 0.14, xs + r * 0.78, h + 0.04).c(xs + r * 1.18, h - 0.14, xs + r * 0.95, 0.20, xs + r * 0.66, 0.05)


def bowl(k, xs, x0=0.0, y0=0.14, y1=0.80, low=0.36, top=0.62):
    """The round bowl of va, on the left of the stem."""
    m = (y0 + y1) / 2; w = xs - x0
    return k.pen(xs, top).c(xs - w * 0.12, y1 - 0.02, xs - w * 0.32, y1, xs - w * 0.52, y1).c(x0 + w * 0.16, y1, x0, y1 - 0.12, x0, m).c(x0, y0 + 0.10, x0 + w * 0.16, y0, x0 + w * 0.46, y0).c(xs - w * 0.28, y0, xs - w * 0.10, y0 + 0.08, xs, low)


def foot(k, x, y, d=0.17):
    """The small thick foot of na, ma, ga: down from (x, y) and round to the left."""
    return k.pen(x, y).l(x, y - 0.10).c(x, y - 0.24, x - d * 0.9, y - 0.24, x - d, y - 0.06)


def curl(k, x=0.0):
    """The curl at the top left of dha and bha, where the headline has a gap."""
    return k.pen(x, 0.84).c(x, 1.03, x + 0.27, 1.07, x + 0.27, 0.86)


def neck_bowl(k, x, y=0.71, end=True):
    """Neck and big bowl of tta."""
    s = k.pen(x, 1).l(x, y).l(0.30, y).c(0.10, y, 0, 0.56, 0, 0.36).c(0, 0.14, 0.12, 0, 0.33, 0)
    return s.c(0.43, 0, 0.51, 0.03, 0.58, 0.11) if end else s


def ra_head(k, x, y=0.57):
    """The neck of ra: down and round to the left."""
    return k.pen(x, 1).l(x, 0.84).c(x, 0.66, x - 0.10, y - 0.05, x - 0.27, y)


# ---------------------------------------------------------------- vowels
def a_left(k): return [k.pen(0.0, 0.86).c(0.07, 0.98, 0.43, 1.02, 0.43, 0.79).c(0.43, 0.66, 0.33, 0.585, 0.17, 0.585), three(k, 0.585, 0.56, 0.08)]
def a_head(k): return 0.61 + 0.0010 * k.up


@letter(0x905)
def a(k): return a_left(k) + [k.pen(0.28, 0.585).c(0.48, 0.585, 0.58, 0.47, 0.84, 0.50), k.stem(0.84)], dict(stem=-1, xs=0.84, head=a_head(k))


@letter(0x906)
def aa(k): st, at = a(k); return st + [k.stem(1.21)], dict(xs=1.21, head=a_head(k), by=-0.0016 * k.up)


@letter(0x907)
def i(k):
    s = k.pen(0.47, 1).l(0.47, 0.72).l(0.25, 0.72).c(0.10, 0.72, 0.03, 0.66, 0.03, 0.575).c(0.03, 0.47, 0.13, 0.44, 0.25, 0.44)
    s.c(0.45, 0.44, 0.57, 0.36, 0.57, 0.24).c(0.57, 0.11, 0.42, 0.06, 0.28, 0.06).l(0.14, 0.06)
    return [s, k.pen(0.0, 0.17).l(0.38, -0.27)], dict(xs=0.47, bx=0.44, by=-0.2)


def hook_top(k, x): return k.pen(x, 1).c(x - 0.18, 1.12, x - 0.16, 1.41, x + 0.05, 1.40).c(x + 0.12, 1.397, x + 0.17, 1.38, x + 0.21, 1.33)


@letter(0x908)
def ii(k): st, at = i(k); return st + [hook_top(k, 0.47)], dict(at, free=1, lift=0.27, down=-0.15)


@letter(0x909)
def u(k): return [k.pen(0.50, 1).l(0.50, 0.78).c(0.50, 0.63, 0.38, 0.54, 0.19, 0.54), three(k)], dict(xs=0.50, bx=0.34, by=-0.12)


@letter(0x90A)
def uu(k): st, at = u(k); return st + [k.pen(0.50, 0.46).c(0.60, 0.62, 0.78, 0.62, 0.86, 0.50).c(0.95, 0.36, 0.91, 0.18, 0.79, 0.05)], at


def small_c(k, x, y, s=1.0, start=None):
    """The curl of the sign ri: a small c, open to the right."""
    p = start or k.pen(x + 0.17 * s, y + 0.27 * s)
    return p.c(x + 0.02 * s, y + 0.27 * s, x, y + 0.20 * s, x, y + 0.13 * s).c(x, y + 0.04 * s, x + 0.06 * s, y, x + 0.13 * s, y).c(x + 0.18 * s, y, x + 0.22 * s, y + 0.01 * s, x + 0.25 * s, y + 0.04 * s)


def ri(k):
    return [k.pen(0, 0.70).c(0.16, 0.86, 0.30, 0.80, 0.54, 0.47), k.pen(0.05, 0.13).c(0.20, 0.32, 0.36, 0.44, 0.54, 0.52), k.stem(0.54)]


@letter(0x90B)
def r_(k): return ri(k) + [k.pen(0.54, 0.58).c(0.66, 0.54, 0.78, 0.56, 0.86, 0.71), small_c(k, 0.72, 0.05, 1.05, k.pen(0.80, 0.55).c(0.93, 0.50, 0.95, 0.36, 0.84, 0.33))], dict(xs=0.54, bx=0.54)


@letter(0x960)
def rr_(k):
    return ri(k) + [k.pen(0.54, 0.58).c(0.66, 0.54, 0.78, 0.56, 0.86, 0.71), small_c(k, 0.72, 0.05, 1.05, k.pen(0.80, 0.55).c(0.93, 0.50, 0.95, 0.36, 0.84, 0.33)),
                    small_c(k, 0.78, -0.26, 0.95, k.off(0.86, 0.05, 0.80, -0.04))], dict(xs=0.54, bx=0.54)


def li(k):
    s = k.pen(0.22, 0.06).c(0.05, 0.16, 0, 0.32, 0, 0.47).c(0, 0.66, 0.09, 0.76, 0.20, 0.76).c(0.33, 0.76, 0.365, 0.66, 0.365, 0.46)
    return [s, k.pen(0.365, 0.46).c(0.365, 0.66, 0.45, 0.78, 0.57, 0.78), k.stem(0.47, 1, 0.82 + 0.0009 * k.up)]


@letter(0x90C)
def l_(k): return li(k) + [small_c(k, 0.50, -0.16, 1.15, k.pen(0.57, 0.78).c(0.70, 0.78, 0.78, 0.68, 0.78, 0.52).c(0.78, 0.36, 0.72, 0.24, 0.66, 0.165))], dict(xs=0.47, bx=0.62, by=-0.2)


@letter(0x961)
def ll_(k): return l_(k)[0] + [small_c(k, 0.58, -0.47, 0.98, k.off(0.655, -0.16, 0.60, -0.25))], dict(xs=0.47, bx=0.66, by=-0.5)


@letter(0x90F)
def e(k): return [k.pen(0, 1).l(0, 0.44).c(0, 0.34, 0.06, 0.29, 0.14, 0.23).l(0.34, 0.09).c(0.46, 0.0, 0.48, -0.08, 0.40, -0.20), k.pen(0.52, 1).l(0.52, 0.60).c(0.52, 0.48, 0.42, 0.43, 0.31, 0.47)], dict(xs=0.52, bx=0.40, by=-0.2)


# ---------------------------------------------------------------- consonants
@letter(0x915)
def ka(k): return [bowl(k, 0.51, 0, 0.18, 0.72, 0.38, 0.54), drop(k, 0.51), k.stem(0.51)], dict(xs=0.51)


@letter(0x916)
def kha(k):
    s = ra_head(k, 0.32, 0.585).c(0.10, 0.30, 0.30, 0, 0.64, 0).c(0.82, 0, 0.98, 0.06, 1.06, 0.20)
    return [s, bowl(k, 1.06, 0.52, 0.24, 0.80, 0.42, 0.62), k.stem(1.06)], dict(stem=-1, xs=1.06)


@letter(0x917)
def ga(k): return [k.pen(0.17, 1).l(0.17, 0.46).c(0.17, 0.30, 0.02, 0.30, 0, 0.46), k.stem(0.60)], dict(stem=-1, xs=0.60)


def gha_low(k, xs): return k.pen(0.27, 0.59).c(0.10, 0.57, 0, 0.48, 0, 0.36).c(0, 0.22, 0.12, 0.15, 0.28, 0.15).c(0.44, 0.15, xs - 0.10, 0.20, xs, 0.34)


@letter(0x918)
def gha(k): return [k.pen(0.13, 1).c(0.03, 0.90, 0.01, 0.61, 0.27, 0.59).l(0.37, 0.59), gha_low(k, 0.67), k.stem(0.67)], dict(stem=-1, xs=0.67)


def dda_(k): return k.pen(0.58, 1).l(0.58, 0.72).l(0.36, 0.72).c(0.21, 0.72, 0.14, 0.65, 0.14, 0.57).c(0.14, 0.48, 0.22, 0.445, 0.34, 0.45).c(0.57, 0.46, 0.70, 0.38, 0.70, 0.24).c(0.70, 0.09, 0.53, 0, 0.36, 0).c(0.20, 0, 0.09, 0.07, 0.01, 0.20)


@letter(0x919)
def nga(k): return [dda_(k), k.spot(0.93, 0.53)], dict(xs=0.58, bx=0.34, by=-0.12)


@letter(0x91A)
def ca(k): return [k.pen(0, 0.70).l(0.48 - 0.0003 * k.up, 0.70), k.pen(0.32, 0.70).c(0.19, 0.64, 0.15, 0.54, 0.15, 0.42).c(0.15, 0.24, 0.24, 0.16, 0.38, 0.16).c(0.52, 0.16, 0.62, 0.22, 0.70, 0.36), k.stem(0.70)], dict(stem=-1, xs=0.70)


@letter(0x91B)
def cha(k):
    s = k.pen(0.66, 0.40).c(0.50, 0.42, 0.50, 0.72, 0.66, 0.72).c(0.81, 0.72, 0.86, 0.55, 0.86, 0.44).c(0.86, 0.18, 0.68, 0, 0.43, 0).c(0.18, 0, 0.04, 0.12, 0.04, 0.29).c(0.04, 0.44, 0.13, 0.52, 0.28, 0.53)
    return [k.pen(0.17, 1).c(0.03, 0.92, 0.01, 0.55, 0.28, 0.53), s, k.stem(0.66, 1, 0.72)], dict(xs=0.66, bx=0.44, by=-0.12)


@letter(0x91C)
def ja(k): return [k.pen(0.80, 0.62).l(0.39, 0.62), k.pen(0.39, 0.62).c(0.47, 0.62, 0.53, 0.50, 0.53, 0.35).c(0.53, 0.19, 0.43, 0.10, 0.31, 0.10).c(0.15, 0.10, 0.04, 0.33, -0.03, 0.62), k.stem(0.80)], dict(stem=-1, xs=0.80)


@letter(0x91D)
def jha(k): st, at = i(k); return st + [k.pen(0.55, 0.40).l(0.92, 0.40), k.stem(0.92)], dict(stem=-1, xs=0.92, by=-0.0016 * k.up)


@letter(0x91E)
def nya(k):
    s = k.pen(0.09, 0.62).c(0.18, 0.74, 0.50, 0.74, 0.50, 0.42).c(0.50, 0.22, 0.40, 0.12, 0.28, 0.12).c(0.13, 0.12, 0.04, 0.24, -0.03, 0.42)
    return [s, k.off(0.48, 0.53, 0.88, 0.53).l(0.88, 0.53), k.stem(0.88)], dict(stem=-1, xs=0.88)


@letter(0x91F)
def tta(k): return [neck_bowl(k, 0.51)], dict(xs=0.51, bx=0.34, by=-0.12)


@letter(0x920)
def ttha(k): return [k.ring(0.33, 0.37, 0.33, 0.37), k.stem(0.36, 1, 0.80 + 0.0007 * k.up)], dict(xs=0.36, bx=0.33, by=-0.12)


@letter(0x921)
def dda(k): return [dda_(k)], dict(xs=0.58, bx=0.34, by=-0.12)


@letter(0x922)
def ddha(k): return [neck_bowl(k, 0.53, 0.70, False).c(0.42, 0, 0.47, 0.02, 0.53, 0.03), k.ring(0.53, 0.23, 0.165, 0.20)], dict(xs=0.53, bx=0.34, by=-0.12)


@letter(0x923)
def nna(k): return [k.pen(0, 1).l(0, 0.48).c(0, 0.30, 0.07, 0.20, 0.20, 0.20).c(0.33, 0.20, 0.40, 0.30, 0.40, 0.48).l(0.40, 1), k.stem(0.74)], dict(stem=-1, xs=0.74)


@letter(0x924)
def ta(k): return [k.pen(0.62, 0.62).l(0.26, 0.62).c(0.09, 0.62, 0.01, 0.53, 0.01, 0.39).c(0.01, 0.24, 0.09, 0.12, 0.19, 0.02), k.stem(0.62)], dict(stem=-1, xs=0.62)


@letter(0x925)
def tha(k):
    s = k.pen(0.20, 0.74).c(0.06, 0.70, -0.01, 0.80, 0.03, 0.90).c(0.09, 1.04, 0.42, 1.06, 0.42, 0.80).c(0.42, 0.62, 0.22, 0.56, 0.02, 0.55)
    return [s, k.pen(0.02, 0.55).c(0.02, 0.32, 0.16, 0.22, 0.34, 0.22).c(0.50, 0.22, 0.60, 0.26, 0.70, 0.38), k.stem(0.70)], dict(stem=-1, xs=0.70, head=0.60)


@letter(0x926)
def da(k):
    s = k.pen(0.52, 1).l(0.52, 0.72).l(0.33, 0.72).c(0.11, 0.72, 0, 0.61, 0, 0.44).c(0, 0.26, 0.11, 0.16, 0.30, 0.16).l(0.51, 0.16)
    return [s, k.pen(0.45, 0.30).c(0.54, 0.34, 0.59, 0.26, 0.57, 0.17).c(0.555, 0.08, 0.60, -0.03, 0.67, -0.14)], dict(xs=0.52, bx=0.64, by=-0.10)


@letter(None, "da_u")
def da_u(k): return da(k)[0][:1] + [k.pen(0.45, 0.30).c(0.54, 0.34, 0.59, 0.26, 0.57, 0.17).c(0.56, 0.09, 0.60, 0.02, 0.67, -0.05).c(0.80, -0.18, 0.72, -0.42, 0.48, -0.42).c(0.33, -0.42, 0.23, -0.33, 0.17, -0.20)], dict(xs=0.52, bx=0.48, by=-0.42)


@letter(0x927)
def dha(k):
    s = k.pen(0.28, 0.79).c(0.40, 0.88, 0.33, 1.02, 0.19, 1.02).c(0.03, 1.02, -0.02, 0.88, 0.03, 0.75).c(0.07, 0.64, 0.16, 0.60, 0.27, 0.59).l(0.37, 0.59)
    return [s, gha_low(k, 0.68), k.stem(0.68)], dict(stem=-1, xs=0.68, head=0.57)


@letter(0x928)
def na(k): return [k.pen(0.62, 0.54).l(0.17, 0.54).l(0.17, 0.46).c(0.17, 0.30, 0.02, 0.30, 0, 0.45), k.stem(0.62)], dict(stem=-1, xs=0.62)


@letter(0x92A)
def pa(k): return [cup(k, 0, 0.56), k.stem(0.56)], dict(stem=-1, xs=0.56)


@letter(0x92B)
def pha(k): return [cup(k, 0, 0.54), drop(k, 0.54), k.stem(0.54)], dict(xs=0.54)


@letter(0x92C)
def ba(k): return [bowl(k, 0.62), k.pen(0.10, 0.68).l(0.44, 0.22), k.stem(0.62)], dict(stem=-1, xs=0.62)


@letter(0x92D)
def bha(k): return [k.pen(0.02, 0.80).c(-0.02, 1.02, 0.33, 1.08, 0.33, 0.85).l(0.33, 0.36).c(0.33, 0.20, 0.16, 0.20, 0.14, 0.35), k.pen(0.33, 0.44).l(0.83, 0.44), k.stem(0.83)], dict(stem=-1, xs=0.83, head=0.52)


@letter(0x92E)
def ma(k): return [k.pen(0.17, 1).l(0.17, 0.36).c(0.17, 0.20, 0.02, 0.20, 0, 0.35), k.pen(0.17, 0.44).l(0.66, 0.44), k.stem(0.66)], dict(stem=-1, xs=0.66)


@letter(0x92F)
def ya(k): return [k.pen(0.19, 1).c(0.30, 0.90, 0.29, 0.62, 0.02, 0.62), k.pen(0.02, 0.62).c(0.02, 0.33, 0.16, 0.22, 0.33, 0.22).c(0.49, 0.22, 0.60, 0.26, 0.68, 0.38), k.stem(0.68)], dict(stem=-1, xs=0.68)


@letter(0x930)
def ra(k): return [ra_head(k, 0.35).l(0.48, 0.0)], dict(xs=0.35, bx=0.46)


@letter(0x932)
def la(k): return li(k)[:1] + [k.pen(0.365, 0.46).c(0.365, 0.66, 0.45, 0.74, 0.56, 0.74).c(0.70, 0.74, 0.76, 0.70, 0.86, 0.60), k.stem(0.86)], dict(stem=-1, xs=0.86)


@letter(0x933)
def lla(k):
    m, r, y, v = 0.41, 0.41, 0.39, 0.26
    s = k.pen(m, y).c(m - 0.08, y + 0.18, m - 0.15, y + v, m - 0.23, y + v).c(m - 0.35, y + v, 0, y + 0.15, 0, y).c(0, y - 0.15, m - 0.35, y - v, m - 0.23, y - v)
    s.c(m - 0.15, y - v, m - 0.08, y - 0.18, m, y).c(m + 0.08, y + 0.18, m + 0.15, y + v, m + 0.23, y + v).c(m + 0.35, y + v, 2 * m, y + 0.15, 2 * m, y).c(2 * m, y - 0.15, m + 0.35, y - v, m + 0.23, y - v).c(m + 0.15, y - v, m + 0.08, y - 0.18, m, y)
    return [s, k.pen(m + 0.10, 1).l(m + 0.10, 0.60)], dict(xs=m + 0.10, bx=m)


@letter(0x935)
def va(k): return [bowl(k, 0.62), k.stem(0.62)], dict(stem=-1, xs=0.62)


@letter(0x936)
def sha(k):
    s = k.pen(0.20, 0.72).c(0.06, 0.68, 0.01, 0.78, 0.04, 0.88).c(0.09, 1.04, 0.46, 1.06, 0.46, 0.80).c(0.46, 0.62, 0.20, 0.50, -0.02, 0.38)
    return [s, k.pen(0.18, 0.48).l(0.46, 0.03), k.stem(0.76)], dict(stem=-1, xs=0.76, head=0.62, by=-0.0024 * k.up)


@letter(0x937)
def ssa(k): return [cup(k, 0, 0.60), k.pen(0.02, 0.93).l(0.60, 0.40), k.stem(0.60)], dict(stem=-1, xs=0.60)


@letter(0x938)
def sa(k): return [ra_head(k, 0.32).l(0.42, 0.03), k.pen(0.22, 0.54).l(0.78, 0.54), k.stem(0.78)], dict(stem=-1, xs=0.78, by=-0.0024 * k.up)


@letter(0x939)
def ha(k):
    s = k.pen(0.50, 1).l(0.50, 0.73).l(0.26, 0.73).c(0.11, 0.73, 0.04, 0.67, 0.04, 0.585).c(0.04, 0.51, 0.06, 0.46, 0.10, 0.42)
    t = k.pen(0.47, -0.20).c(0.18, -0.14, 0, -0.02, 0, 0.16).c(0, 0.34, 0.14, 0.43, 0.32, 0.43).c(0.49, 0.43, 0.59, 0.36, 0.59, 0.24).c(0.59, 0.13, 0.50, 0.07, 0.39, 0.08)
    return [s, t], dict(xs=0.50, bx=0.38, by=-0.18)


# ---------------------------------------------------------------- letters of Marwari, Sindhi, Kashmiri and others
@letter(0x978)
def marwari(k): return [k.pen(0.33, 1).l(0.33, 0.56), k.pen(0.62, 0.02).c(0.80, 0.20, 0.80, 0.56, 0.50, 0.56).l(0.17, 0.56).l(0.17, 0.48).c(0.17, 0.32, 0.02, 0.32, 0, 0.47)], dict(xs=0.33, bx=0.45)


@letter(0x97A)
def heavy_ya(k): st, at = ya(k); return st[:-1] + [k.off(0.23, 0.725, 0.54, 0.26).l(0.54, 0.26), st[-1]], at


@letter(0x97D)
def glottal(k): return [k.pen(0, 0.84).c(0.08, 0.99, 0.20, 1.0, 0.28, 1.0).c(0.42, 1.0, 0.50, 0.90, 0.50, 0.78).c(0.50, 0.58, 0.36, 0.54, 0.24, 0.54).l(0.24, 0)], dict(nohead=1)


# ---------------------------------------------------------------- signs that stand alone
@letter(0x93D)
def avagraha(k): return [k.pen(0.42, 0.90).l(0.22, 0.90).c(-0.03, 0.90, -0.04, 0.66, 0.14, 0.57).c(0.30, 0.49, 0.48, 0.42, 0.48, 0.24).c(0.48, 0.08, 0.36, 0, 0.23, 0).c(0.09, 0, 0.0, 0.06, -0.03, 0.17)], dict(nohead=1)


@letter(0x950)
def om(k):
    s = k.off(0.54, 0.38, 0.62, 0.32).c(0.62, 0.30, 0.70, 0.34, 0.76, 0.46).c(0.84, 0.62, 0.92, 0.70, 1.02, 0.66).c(1.16, 0.60, 1.16, 0.26, 0.98, 0.22).c(0.88, 0.20, 0.80, 0.26, 0.76, 0.32)
    return a_left(k) + [s, k.pen(0.62, 1.10).c(0.68, 0.88, 0.96, 0.88, 1.02, 1.10), k.spot(0.82, 1.20)], dict(nohead=1)


@letter(0x964)
def danda(k): return [k.stem(0)], dict(nohead=1, pad=0.16)


@letter(0x965)
def dandas(k): return [k.stem(0), k.stem(0.27)], dict(nohead=1, pad=0.16)


@letter(0x970)
def short(k): return [k.ring(0, 0.62, 0.13, 0.16)], dict(nohead=1)


@letter(0x971)
def high_dot(k): return [k.spot(0, 0.98)], dict(nohead=1)


# ---------------------------------------------------------------- digits
def digit(u):
    def deco(fn):
        letter(u)(lambda k: (fn(k), dict(nohead=1))); return fn
    return deco


@digit(0x966)
def d0(k): return [k.ring(0, 0.48, 0.29, 0.33)]


@digit(0x967)
def d1(k): return [k.pen(0.26, 0.60).c(0.10, 0.56, 0, 0.68, 0.02, 0.80).c(0.05, 1.03, 0.46, 1.05, 0.46, 0.78).c(0.46, 0.60, 0.24, 0.50, 0.20, 0.42).c(0.16, 0.32, 0.30, 0.16, 0.36, 0.08).c(0.40, 0.02, 0.42, -0.04, 0.42, -0.12)]


@digit(0x968)
def d2(k): return [k.pen(0.0, 0.86).c(0.10, 1.03, 0.46, 1.05, 0.46, 0.78).c(0.46, 0.56, 0.20, 0.42, 0.0, 0.36), k.pen(0.0, 0.36).c(0.22, 0.42, 0.30, 0.22, 0.46, -0.04)]


@digit(0x969)
def d3(k): return [k.pen(0.0, 0.88).c(0.10, 1.03, 0.43, 1.04, 0.43, 0.80).c(0.43, 0.66, 0.32, 0.59, 0.17, 0.59), k.pen(0.22, 0.59).c(0.38, 0.59, 0.46, 0.50, 0.46, 0.39).c(0.46, 0.22, 0.24, 0.16, 0.02, 0.19), k.pen(0.02, 0.19).c(0.24, 0.26, 0.32, 0.08, 0.42, -0.10)]


@digit(0x96A)
def d4(k): return [k.pen(0.0, 0.98).c(0.02, 0.78, 0.44, 0.50, 0.44, 0.20).c(0.44, 0.06, 0.36, 0, 0.26, 0).c(0.16, 0, 0.08, 0.06, 0.08, 0.20).c(0.08, 0.50, 0.50, 0.78, 0.52, 0.98)]


@digit(0x96B)
def d5(k): return [k.pen(0.04, 0.98).c(-0.03, 0.76, -0.02, 0.44, 0.20, 0.42).c(0.32, 0.41, 0.41, 0.50, 0.41, 0.66), k.pen(0.41, 0.66).c(0.41, 0.36, 0.40, 0.14, 0.52, -0.08)]


@digit(0x96C)
def d6(k): return [k.pen(0.42, 0.92).c(0.32, 1.01, 0.04, 1.02, 0.04, 0.80).c(0.04, 0.66, 0.15, 0.60, 0.30, 0.60), k.pen(0.26, 0.60).c(0.10, 0.60, 0.0, 0.52, 0.0, 0.39).c(0.0, 0.22, 0.20, 0.16, 0.44, 0.24), k.pen(0.27, 0.20).c(0.42, 0.20, 0.38, 0.04, 0.48, -0.10)]


@digit(0x96D)
def d7(k): return [k.pen(0.02, 0.98).c(-0.03, 0.60, -0.03, 0.05, 0.28, 0.05).c(0.52, 0.05, 0.58, 0.34, 0.56, 0.62).c(0.54, 0.84, 0.28, 0.86, 0.26, 0.64).c(0.25, 0.52, 0.32, 0.46, 0.40, 0.47)]


@digit(0x96E)
def d8(k): return [k.pen(0.42, 0.98).c(0.26, 0.72, 0.0, 0.48, 0.0, 0.24).c(0.0, 0.08, 0.12, 0.02, 0.26, 0.02).c(0.36, 0.02, 0.44, 0.04, 0.52, 0.09)]


@digit(0x96F)
def d9(k): return [k.pen(0.20, 0.56).c(0.06, 0.58, 0.0, 0.68, 0.0, 0.78).c(0.0, 0.92, 0.09, 1.0, 0.22, 1.0).c(0.35, 1.0, 0.44, 0.92, 0.44, 0.78).c(0.44, 0.64, 0.33, 0.55, 0.20, 0.56), k.pen(0.20, 0.56).c(0.22, 0.40, 0.44, 0.20, 0.50, -0.09)]


# ---------------------------------------------------------------- signs over the headline, at a stem x
def sign_e(k, x): u = 0.0022 * k.up; return [k.pen(x, 1).c(x - 0.02, 1.20 + u, x - 0.09, 1.40 + u, x - 0.27, 1.44 + u)]
def sign_ai(k, x): return sign_e(k, x) + [k.pen(x, 1).c(x - 0.05, 1.10, x - 0.17, 1.20 + 0.0010 * k.up, x - 0.38, 1.18 + 0.0010 * k.up)]
def sign_short(k, x): return [k.pen(x, 1).c(x, 1.13, x - 0.05, 1.19, x - 0.14, 1.20).c(x - 0.24, 1.21, x - 0.29, 1.28, x - 0.28, 1.40)]
def sign_double(k, x): u = 0.0020 * k.up; return sign_short(k, x) + [k.pen(x, 1).l(x, 1.24 + u).c(x, 1.32 + u, x - 0.02, 1.35 + u, x - 0.05, 1.36 + u).c(x - 0.12, 1.38 + u, x - 0.13, 1.44 + u, x - 0.12, 1.52 + u)]
def sign_cup(k, x, y=1.18, r=0.21, h=0.22): return [k.pen(x - r, y + h).c(x - r * 0.72, y, x + r * 0.72, y, x + r, y + h)]
def sign_side_cup(k, x): return sign_cup(k, x - 0.07)
def sign_moon(k, x): return sign_cup(k, x, 1.14) + [k.spot(x, 1.42, 0.94)]
def sign_up(k, x): return [k.pen(x, 1).l(x, 1.32)]


LIFT = {sign_e: 0.24, sign_ai: 0.24, sign_short: 0.19, sign_double: 0.22, sign_up: 0.19}      # how far to the right a dot stands after a sign


def over(base, sign, free=True, **more):
    """A vowel made of a letter and a sign over its stem."""
    def fn(k):
        st, at = parts(LETTERS, base, k); s = sign(k, at["xs"]); return st + s, dict(at, free=at.get("free", 0) + len(s), lift=LIFT.get(sign, 0), **more)
    return fn


for _u, _base, _sign in ((0x904, "uni0905", sign_short), (0x90D, "uni090F", sign_side_cup), (0x90E, "uni090F", sign_short), (0x910, "uni090F", sign_e), (0x911, "uni0906", sign_side_cup),
                         (0x912, "uni0906", sign_short), (0x913, "uni0906", sign_e), (0x914, "uni0906", sign_ai), (0x972, "uni0905", sign_side_cup), (0x973, "uni0905", sign_up),
                         (0x974, "uni0906", sign_up), (0x975, "uni0906", sign_double), (0xA8FE, "uni090F", sign_double)):
    letter(_u)(over(_base, _sign))


def cups_below(k, x, n, y=-0.18):
    y -= 0.0012 * k.up; d = 0.19 + 0.0012 * k.up; return [k.pen(x - 0.20, y - d * i).c(x - 0.12, y - 0.12 - d * i, x + 0.12, y - 0.12 - d * i, x + 0.20, y - d * i) for i in range(n)]


@letter(0x976)
def ue(k): st, at = a(k); return st + cups_below(k, 0.52, 1), dict(at, stem=3)


@letter(0x977)
def uue(k): st, at = a(k); return st + cups_below(k, 0.52, 2), dict(at, stem=3)


# ---------------------------------------------------------------- vowel signs that stand on the line
def stemmed(sign=None, **more):
    def fn(k): more["lift"] = LIFT.get(sign, 0); s = sign(k, 0) if sign else []; return [k.stem(0)] + s, dict(xs=0, free=len(s), **more)
    return fn


for _u, _sign in ((0x93E, None), (0x93B, sign_up), (0x949, sign_side_cup), (0x94A, sign_short), (0x94B, sign_e), (0x94C, sign_ai), (0x94F, sign_double)):
    letter(_u)(stemmed(_sign))

REACH = {"": 0.86, ".w1": 0.70, ".w3": 1.04, ".w4": 1.25, ".w5": 1.52, ".w6": 1.86}      # how far the sign i reaches over: chosen by the width of what follows


def short_i(r):
    return lambda k: ([k.stem(0), k.pen(0, 1).c(-0.04, 1.24, 0.04, 1.42, 0.22 + 0.10 * r, 1.42).c(0.30 + 0.42 * r, 1.42, r - 0.12, 1.22, r, 1)], dict(xs=0, free=1))


for _tag, _r in REACH.items():
    add("uni093F" + _tag, None if _tag else 0x93F, short_i(_r))


@letter(0x940)
def long_i(k): return [k.stem(0), k.pen(0, 1).c(-0.01, 1.25, -0.10, 1.42, -0.26, 1.42).c(-0.44, 1.42, -0.46, 1.18, -0.37, 1)], dict(xs=0, free=1, lift=0.15)


@letter(0x94E)
def prishtha(k): return [k.stem(0), k.pen(0, 1).c(0, 1.13, 0.05, 1.19, 0.14, 1.20).c(0.24, 1.21, 0.29, 1.28, 0.28, 1.40)], dict(xs=0, free=1)


@letter(0x903)
def visarga(k): return [k.spot(0, 0.66), k.spot(0, 0.16)], dict(nohead=1, bare=1)


# ---------------------------------------------------------------- signs over and under a letter. x = 0 is the stem
def full(k, st):
    """These run out of a stem, so they are nearly as heavy as it."""
    return [s if isinstance(s, Dot) else wide(s, k, k.W - 0.10 * k.up) for s in st]


for _u, _fn in ((0x945, sign_cup), (0x946, sign_short), (0x947, sign_e), (0x948, sign_ai), (0x93A, sign_up), (0xA8FF, sign_double)):
    mark(_u, "top")(lambda k, f=_fn: full(k, f(k, 0)))


@mark(0x902, "top")
def m_dot(k): return [k.spot(0.0, 1.32)]


@mark(0x901, "top")
def m_moon(k): return sign_moon(k, 0)


@mark(None, "top", "moon.right")
def m_moon_right(k): return sign_moon(k, 0.13 + 0.0008 * k.up)


@mark(0x900, "top")
def m_moon_down(k): return [k.pen(-0.21, 1.15).c(-0.19, 1.46, 0.19, 1.46, 0.21, 1.15), k.spot(0, 1.20, 0.80)]


@mark(0x955, "top")
def m_long_e(k): return [k.pen(-0.21, 1.16).l(0.21, 1.16)] + sign_cup(k, 0, 1.30, 0.19, 0.17)


@mark(None, "top", "reph")
def m_reph(k): return full(k, [hook_top(k, 0)])


@mark(None, "top", "reph.join")
def m_reph_join(k):
    """Ra over a letter that already has the sign e: both leave the headline at one point."""
    x = -0.24 - 0.75 * k.up / k.q; return full(k, [k.pen(x, 1).c(x + 0.02, 1.20, x + 0.09, 1.42, x + 0.25, 1.42)])


@mark(0x93C, "bot")
def m_nukta(k): return [k.spot(-0.26, -0.18, 1.08)]


@mark(0x941, "bot")
def m_u(k): return full(k, [k.pen(0, -0.02).c(0.13, -0.02, 0.21, -0.10, 0.20, -0.21).c(0.19, -0.34, 0.08, -0.40, -0.03, -0.40).c(-0.16, -0.40, -0.27, -0.31, -0.33, -0.18)])


@mark(0x942, "bot")
def m_uu(k): return full(k, [k.pen(-0.05, -0.28).c(-0.18, -0.36, -0.32, -0.28, -0.31, -0.16).c(-0.30, -0.02, -0.12, 0.02, 0, -0.05).c(0.13, -0.12, 0.21, -0.28, 0.29, -0.46)])


def curl_ri(k, y=0.0): return k.pen(0.0, y).c(-0.08, y - 0.02, -0.12, y - 0.10, -0.10, y - 0.20).c(-0.08, y - 0.31, 0.06, y - 0.34, 0.18, y - 0.28)


@mark(0x943, "bot")
def m_ri(k): return full(k, [curl_ri(k)])


@mark(0x944, "bot")
def m_rii(k): return [k.pen(0.0, 0).c(-0.10, -0.02, -0.11, -0.09, -0.09, -0.14).c(-0.07, -0.21, 0.04, -0.22, 0.12, -0.18), k.pen(0.06, -0.21).c(-0.05, -0.25, -0.05, -0.33, -0.02, -0.38).c(0.02, -0.44, 0.10, -0.44, 0.19, -0.40)]


def small_l(k):
    s = k.pen(-0.14, -0.40).c(-0.28, -0.30, -0.27, -0.10, -0.16, -0.10).c(-0.06, -0.10, -0.05, -0.18, -0.06, -0.26)
    return [s, k.pen(-0.06, -0.24).c(-0.05, -0.14, 0.0, -0.09, 0.06, -0.10).c(0.17, -0.11, 0.17, -0.26, 0.10, -0.32).c(0.05, -0.37, 0.08, -0.43, 0.20, -0.42), k.pen(0, 0).l(0, -0.10)]


@mark(0x962, "bot")
def m_l(k): return small_l(k)


@mark(0x963, "bot")
def m_ll(k): return small_l(k) + [k.off(0.13, -0.42, 0.09, -0.50).c(0.07, -0.51, 0.10, -0.58, 0.22, -0.56)]


@mark(0x94D, "bot")
def m_virama(k): return full(k, [k.pen(0.0, 0.0).c(0.10, -0.04, 0.20, -0.16, 0.25, -0.30)])


@mark(None, "bot", "rakar")
def m_rakar(k): return full(k, [k.pen(-0.21, -0.33).l(0, -0.13).l(0.21, -0.33), k.pen(0, 0).l(0, -0.13)])


@mark(0x956, "bot")
def m_ue(k): return cups_below(k, -0.08, 1)


@mark(0x957, "bot")
def m_uue(k): return cups_below(k, -0.08, 2)


@mark(0x951, "high")
def m_udatta(k): return [k.pen(0, 1.14).l(0, 1.40)]


@mark(0x952, "low")
def m_anudatta(k): return [k.pen(-0.22, -0.2).l(0.22, -0.2)]


@mark(0x953, "high")
def m_grave(k): return [k.pen(-0.07, 1.38).l(0.07, 1.16)]


@mark(0x954, "high")
def m_acute(k): return [k.pen(0.07, 1.38).l(-0.07, 1.16)]


# Where the next sign stands after one that is already there: a dot goes to the right of a stroke that leans left
EXIT = {"uni0947": (0.24, 0), "uni0948": (0.24, 0), "uni0946": (0.19, 0), "uniA8FF": (0.22, 0), "uni0945": (0, 0.14), "uni093A": (0.18, 0), "reph": (0.27, -0.15), "reph.join": (0.03, -0.12), "uni0902": (0.25, 0), "uni0901": (0.30, 0), "moon.right": (0.43, 0),
        "uni0900": (0.30, 0), "uni0955": (0.30, 0), "uni093C": (0, -0.34), "rakar": (0, -0.38), "uni0941": (0.0, -0.44), "uni0942": (0.0, -0.44), "uni0943": (0.0, -0.36), "uni094D": (0.0, -0.36)}
ATTACHED = {"uni0946", "uni0947", "uni0948", "uni093A", "uniA8FF", "reph", "reph.join", "rakar", "uni0941", "uni0942", "uni0943", "uni0944", "uni0962", "uni0963", "uni094D"}


# ---------------------------------------------------------------- joined letters with a shape of their own
JOINED = {}                                                # name: the letters it is made of


def join(text):
    """A joined group. It is drawn like a letter; text: its consonants."""
    n = "_".join(name(c) for c in text)

    def deco(fn): JOINED[n] = text; add(n, None, fn); return fn
    return deco


@join("कष")
def ksha(k):
    s = k.pen(0.76, 0.53).c(0.58, 0.48, 0.36, 0.52, 0.18, 0.62).c(0.05, 0.70, 0.01, 0.80, 0.07, 0.90).c(0.15, 1.04, 0.41, 1.03, 0.41, 0.82).c(0.41, 0.63, 0.02, 0.60, 0.02, 0.36).c(0.02, 0.22, 0.12, 0.15, 0.24, 0.16).l(0.39, 0.16)
    return [s, k.pen(0.28, 0.29).c(0.40, 0.34, 0.46, 0.25, 0.44, 0.15).c(0.43, 0.06, 0.47, -0.04, 0.52, -0.12), k.stem(0.76)], dict(stem=-1, xs=0.76, head=0.57)


@join("जञ")
def jnya(k):
    s = k.pen(0.76, 0.75).l(0.24, 0.75).c(0.11, 0.75, 0.07, 0.69, 0.07, 0.62).c(0.07, 0.53, 0.14, 0.45, 0.17, 0.45).c(0.38, 0.52, 0.51, 0.43, 0.51, 0.27).c(0.51, 0.12, 0.38, 0.06, 0.24, 0.06).c(0.09, 0.06, 0.0, 0.12, 0.0, 0.22)
    return [s, k.off(0.17, 0.07, 0.38, -0.18).l(0.38, -0.18), k.stem(0.76)], dict(stem=-1, xs=0.76)


@join("तर")
def tra(k): return [k.pen(0, 0.63).c(0.14, 0.72, 0.28, 0.72, 0.40, 0.58).l(0.50, 0.46), k.pen(0.60, 0.42).l(0.06, 0.13), k.stem(0.60)], dict(stem=-1, xs=0.60)


@join("शर")
def shra(k):
    s = k.pen(0.23, 0.68).c(0.07, 0.76, 0.05, 0.99, 0.28, 1.0).c(0.50, 1.0, 0.50, 0.72, 0.36, 0.62).c(0.25, 0.54, 0.12, 0.50, 0.0, 0.46)
    return [s, k.pen(0.23, 0.55).c(0.40, 0.46, 0.55, 0.43, 0.76, 0.43), k.pen(0.76, 0.38).l(0.18, 0.05), k.stem(0.76)], dict(stem=-1, xs=0.76, head=0.62)


def da_top(k, x=0.0, tail=(0.66, -0.24), low=0.40):
    """Da with its lower half free for a second letter: neck, a flat bowl, and the tail that carries the second letter."""
    s = k.pen(x + 0.46, 1).l(x + 0.46, 0.82).l(x + 0.27, 0.82).c(x + 0.09, 0.82, x, 0.74, x, 0.62).c(x, 0.48, x + 0.10, low, x + 0.27, low).l(x + 0.45, low)
    return [s, k.pen(x + 0.36, low + 0.10).c(x + 0.45, low + 0.14, x + 0.51, low + 0.06, x + 0.50, low - 0.03).c(x + 0.50, low - 0.14, x + tail[0] - 0.08, tail[1] + 0.16, x + tail[0], tail[1])]


@join("दद")
def d_da(k):
    s = k.pen(0.46, 1).l(0.46, 0.82).l(0.27, 0.82).c(0.09, 0.82, 0.02, 0.76, 0.02, 0.66).c(0.02, 0.56, 0.09, 0.51, 0.20, 0.50).l(0.36, 0.50)
    t = k.pen(0.20, 0.50).c(0.06, 0.48, 0, 0.40, 0, 0.27).c(0, 0.12, 0.10, 0.03, 0.27, 0.03).l(0.44, 0.03)
    return [s, t, k.pen(0.34, 0.16).c(0.44, 0.22, 0.52, 0.14, 0.50, 0.03).c(0.485, -0.06, 0.52, -0.16, 0.58, -0.25)], dict(xs=0.46, bx=0.38, by=-0.2)


@join("दध")
def d_dha(k):
    x = 0.24; s = k.pen(0.20, 0.27).c(0.28, 0.40, 0.20, 0.50, 0.11, 0.47).c(-0.01, 0.43, -0.02, 0.15, 0.26, 0.15)
    return da_top(k, x + 0.04, (0.70, -0.18)) + [s, k.pen(0.26, 0.15).c(0.08, 0.15, 0.08, -0.24, 0.36, -0.24).c(0.56, -0.24, 0.68, -0.12, 0.79, 0.14)], dict(xs=0.74, bx=0.52, by=-0.24)


@join("दव")
def d_va(k): return da_top(k, 0.02, (0.72, -0.18)) + [k.pen(0.53, 0.20).c(0.44, 0.24, 0.34, 0.24, 0.24, 0.20).c(0.06, 0.13, 0.04, -0.24, 0.30, -0.24).c(0.46, -0.24, 0.52, -0.10, 0.55, 0.10)], dict(xs=0.48, bx=0.40, by=-0.24)


@join("दब")
def d_ba(k): st, at = d_va(k); return st + [k.pen(0.17, 0.10).l(0.40, -0.15)], at


@join("दय")
def d_ya(k):
    s = k.pen(0.50, 1).l(0.50, 0.82).l(0.28, 0.82).c(0.10, 0.82, 0.02, 0.77, 0.02, 0.68).c(0.02, 0.59, 0.10, 0.55, 0.24, 0.55).c(0.40, 0.55, 0.42, 0.37, 0.14, 0.36)
    return [s, k.pen(0.14, 0.36).c(0.14, 0.14, 0.25, 0.05, 0.40, 0.05).c(0.56, 0.05, 0.68, 0.10, 0.76, 0.22), k.stem(0.76)], dict(stem=-1, xs=0.76)


@join("दम")
def d_ma(k):
    s = k.pen(0.46, 1).l(0.46, 0.80).l(0.24, 0.80).c(0.08, 0.80, 0, 0.73, 0, 0.62).c(0, 0.51, 0.08, 0.46, 0.20, 0.46).c(0.36, 0.46, 0.40, 0.40, 0.40, 0.30).l(0.40, 0.18).c(0.40, 0.02, 0.27, 0.02, 0.25, 0.17)
    return [s, k.pen(0.40, 0.25).l(0.84, 0.25), k.stem(0.84)], dict(stem=-1, xs=0.84)


@join("दर")
def d_ra(k): return da_top(k, 0.02, (0.64, -0.10), 0.36) + [k.pen(0.53, 0.26).l(0.10, -0.03)], dict(xs=0.48, bx=0.42, by=-0.05)


@join("दग")
def d_ga(k): return da_top(k, 0.02) + [k.pen(0.30, 0.40).l(0.30, -0.02).c(0.30, -0.20, 0.15, -0.20, 0.13, -0.04)], dict(xs=0.48, bx=0.42, by=-0.22)


@join("दघ")
def d_gha(k): return da_top(k, 0.02, (0.72, -0.18)) + [k.pen(0.20, 0.40).c(0.08, 0.32, 0.08, 0.18, 0.28, 0.14), k.pen(0.28, 0.14).c(0.05, 0.10, 0.05, -0.24, 0.32, -0.24).c(0.46, -0.24, 0.52, -0.14, 0.56, 0.06)], dict(xs=0.48, bx=0.40, by=-0.24)


@join("दन")
def d_na(k): return da_top(k, 0.02) + [k.pen(0.54, 0.12).l(0.20, 0.12).l(0.20, 0.0).c(0.20, -0.18, 0.04, -0.18, 0.02, -0.04)], dict(xs=0.48, bx=0.42, by=-0.22)


@join("दभ")
def d_bha(k):
    s = k.pen(-0.02, 0.27).c(-0.02, 0.45, 0.23, 0.48, 0.25, 0.29).l(0.36, -0.08).c(0.38, -0.24, 0.24, -0.24, 0.21, -0.12)
    return da_top(k, 0.26, (0.70, -0.20)) + [s, k.pen(0.33, 0.01).l(0.82, 0.10)], dict(xs=0.72, bx=0.56, by=-0.22)


def ha_top(k, xr, r=0.17):
    """Ha whose arch comes down at xr as the side of a second letter, with its tail round the left."""
    s = k.pen(xr - 0.12, 1).l(xr - 0.12, 0.79).l(0.24, 0.79).c(0.11, 0.79, 0.06, 0.74, 0.06, 0.67).c(0.06, 0.62, 0.075, 0.59, 0.11, 0.555)
    return s, k.pen(0.44, -0.20).c(0.16, -0.16, 0, 0.0, 0, 0.22).c(0, 0.44, 0.14, 0.57, 0.36, 0.57).c(xr - r * 0.45, 0.57, xr, 0.50, xr, 0.36)


@join("हम")
def h_ma(k): s, t = ha_top(k, 0.58); return [s, t.l(0.58, 0.18).c(0.58, 0.0, 0.42, 0.0, 0.40, 0.15), k.pen(0.58, 0.24).l(1.0, 0.24), k.stem(1.0)], dict(stem=-1, xs=1.0)


@join("हय")
def h_ya(k):
    s, _ = ha_top(k, 0.60); t = k.pen(0.40, -0.20).c(0.14, -0.16, 0, 0.0, 0, 0.22).c(0, 0.44, 0.14, 0.57, 0.36, 0.57).c(0.62, 0.57, 0.62, 0.34, 0.40, 0.32)
    return [s, t, k.pen(0.40, 0.32).c(0.40, 0.12, 0.50, 0.03, 0.64, 0.03).c(0.78, 0.03, 0.90, 0.09, 0.98, 0.20), k.stem(0.98)], dict(stem=-1, xs=0.98)


def ha_with(inner, xr=0.66):
    """A second letter under the arch of ha, whose side becomes its stem."""
    def fn(k): s, t = ha_top(k, xr); return [s, t.l(xr, -0.06)] + inner(k, xr), dict(xs=xr - 0.12, bx=xr, by=-0.06)
    return fn


join("हन")(ha_with(lambda k, x: [k.pen(x, 0.27).l(0.40, 0.27).l(0.40, 0.20).c(0.40, 0.05, 0.26, 0.05, 0.24, 0.19)]))
join("हव")(ha_with(lambda k, x: [k.pen(x, 0.24).c(0.58, 0.34, 0.50, 0.35, 0.42, 0.33).c(0.24, 0.29, 0.22, 0.0, 0.42, -0.01).c(0.54, -0.01, 0.62, 0.04, x, 0.11)], 0.68))
join("हण")(ha_with(lambda k, x: [k.pen(0.27, 0.33).l(0.48, 0.33), k.pen(0.27, 0.33).l(0.27, 0.13).c(0.27, -0.02, 0.48, -0.02, 0.48, 0.13).l(0.48, 0.33)], 0.74))
join("हल")(ha_with(lambda k, x: [k.pen(0.34, -0.03).c(0.18, 0.06, 0.20, 0.33, 0.34, 0.33).c(0.44, 0.33, 0.46, 0.24, 0.46, 0.13), k.pen(0.46, 0.13).c(0.46, 0.26, 0.54, 0.33, x, 0.25)], 0.72))


@join("हर")
def h_ra(k): s, t = ha_top(k, 0.62); return [s, t.c(0.62, 0.22, 0.56, 0.12, 0.48, 0.06), k.pen(0.28, 0.12).l(0.52, 0.36)], dict(xs=0.50, bx=0.52, by=-0.1)


@letter(None, "ha_ri")
def ha_ri(k):
    s, t = ha_top(k, 0.58); return [s, t.c(0.58, 0.24, 0.40, 0.26, 0.40, 0.12).c(0.40, 0.0, 0.54, -0.03, 0.68, 0.03)], dict(xs=0.46, bx=0.50, by=-0.1)


@letter(None, "ra_u")
def ra_u(k): return ra(k)[0] + [k.pen(0.21, 0.535).c(0.30, 0.46, 0.38, 0.62, 0.52, 0.62).c(0.70, 0.62, 0.74, 0.40, 0.62, 0.32).c(0.58, 0.29, 0.52, 0.28, 0.48, 0.30)], dict(xs=0.35, bx=0.44)


@letter(None, "ra_uu")
def ra_uu(k): return ra(k)[0] + [k.pen(0.20, 0.53).c(0.25, 0.50, 0.31, 0.475, 0.37, 0.475), k.pen(0.56, 0.32).c(0.40, 0.28, 0.32, 0.64, 0.56, 0.64).c(0.76, 0.64, 0.80, 0.42, 0.92, 0.20)], dict(xs=0.35, bx=0.44)


def tta_top(k): return [k.pen(0.47, 1).l(0.47, 0.83).l(0.28, 0.83).c(0.10, 0.83, 0, 0.77, 0, 0.65).c(0, 0.52, 0.10, 0.45, 0.28, 0.45).c(0.40, 0.45, 0.50, 0.46, 0.57, 0.52)]
def ttha_top(k): return [k.ring(0.32, 0.60, 0.32, 0.17), k.stem(0.36, 1, 0.83 + 0.0007 * k.up)]
def dda_top(k): return [k.pen(0.48, 1).l(0.48, 0.84).l(0.24, 0.84).c(0.10, 0.84, 0.06, 0.80, 0.06, 0.74).c(0.06, 0.66, 0.14, 0.63, 0.26, 0.63).c(0.46, 0.64, 0.58, 0.58, 0.58, 0.48).c(0.58, 0.36, 0.44, 0.32, 0.32, 0.32).c(0.17, 0.32, 0.07, 0.36, 0, 0.45)]
def ddha_top(k): return tta_top(k)
def nga_top(k): return dda_top(k) + [k.spot(0.80, 0.62)]


TOPS = {"ट": (tta_top, 0.47, 0.45), "ठ": (ttha_top, 0.36, 0.43), "ड": (dda_top, 0.48, 0.32), "ढ": (ddha_top, 0.47, 0.45), "ङ": (nga_top, 0.48, 0.32)}


def stack(top, low, x=0.02, sx=0.86, foot=-0.36):
    """Two letters one over the other; the lower one hangs from the upper one's foot."""
    def fn(k):
        t, xs, y = TOPS[top]; st, at = parts(LETTERS, f"uni{ord(low):04X}", k)
        return t(k) + hg.sub(k, st, x, foot, sx, y - foot, 0.86), dict(xs=xs, bx=0.36, by=foot)
    return fn


for _a, _b in ("टट", "टठ", "ठठ", "डड", "डढ", "ढढ", "ठट", "डग", "डघ", "ङक", "ङख", "ङग", "ङघ", "ङम"):
    join(_a + _b)(stack(_a, _b, 0.0 if _b in "कखगघम" else 0.09 if _a + _b == "डढ" else 0.03, 0.74 if _b == "ख" else 0.78 if _a + _b == "डढ" else 0.82))


# ---------------------------------------------------------------- letters made from others
STEMS = "खगघचजझञणतथधनपबभमयलवशषस"                       # these lose their stem in a half letter
ROUND = "टठडढछ"                                             # these keep their shape, and ya leans on them
DOT_X = {"क": 0.17, "ख": 0.20, "ग": 0.13, "ज": 0.30, "फ": 0.17, "य": 0.28, "न": 0.13, "र": 0.12}      # where the dot below stands, if not under the middle
TOUCH = "तनलमभचञज"                                        # half letters that end in a bar: it runs up to the next letter
DOTS = {"क": 0x958, "ख": 0x959, "ग": 0x95A, "ज": 0x95B, "ड": 0x95C, "ढ": 0x95D, "फ": 0x95E, "य": 0x95F, "न": 0x929, "र": 0x931, "ळ": 0x934}


def made(new, base, *steps, code=None):
    """A letter made from another one: steps are functions (k, strokes, facts) -> (strokes, facts)."""
    def fn(k):
        r = parts(LETTERS, base, k)
        for f in steps:
            r = f(k, *r)
        return r
    add(new, code, fn)


def short_drop(k, st, at):
    """Half ka and pha: the hook at the right only reaches out to the next letter."""
    xs = at["xs"]; h = 0.60; st = list(st); st[1] = k.pen(xs, h - 0.06).c(xs + 0.05, h + 0.08, xs + 0.14, h + 0.12, xs + 0.25, h + 0.02); at = dict(at); return st, dict(at, rx=xs + 0.25 + (k.w - 30) / k.q)


def underline(k, st, at):
    if "stem" in at:                                       # the bar stands on the line, so the rest of the letter moves up
        st = [s if j == at["stem"] % len(st) else moved([s], 1, 0.84, 0, k.H * 0.16)[0] for j, s in enumerate(st)]
    xs = at["xs"]; x0 = 0.10 if at.get("stem") is not None else 0.04
    return st + [k.pen(x0, 0.0 if "stem" in at else -0.15).l(xs if "stem" in at else 0.62, 0.0 if "stem" in at else -0.15)], dict(at, stem=at["stem"] % len(st)) if "stem" in at else at


for _c, _u in DOTS.items():
    made(f"uni{_u:04X}", name(_c), lambda k, st, at, x=DOT_X.get(_c): hg.dotted(k, st, at, x), code=_u)
for _c, _u in (("ग", 0x97B), ("ज", 0x97C), ("ड", 0x97E), ("ब", 0x97F)):
    made(f"uni{_u:04X}", name(_c), underline, code=_u)


@letter(0x979)
def zha(k): st, at = ja(k); return st + [k.spot(0.24, -0.22, 0.86), k.spot(0.54, -0.22, 0.86), k.spot(0.39, -0.40, 0.86)], dict(at, stem=2, bx=0.82)


for _c in "कफ":
    _n = name(_c); made(_n + ".half", _n, short_drop); made(_n + ".ra", _n, lambda k, st, at: hg.with_ra(k, st, dict(at, mid=2))); made(_n + ".ra.half", _n, short_drop, lambda k, st, at: hg.with_ra(k, st, dict(at, mid=2)))
    if _c in DOTS:
        made(f"uni{DOTS[_c]:04X}.half", _n, short_drop, lambda k, st, at: hg.dotted(k, st, at, 0.17))
for _c in STEMS:
    _n = name(_c); made(_n + ".half", _n, lambda k, st, at, t=135 if _c == "न" else 112 if _c in TOUCH else 0: hg.half(k, st, at, t))
    if _c not in "तश":
        made(_n + ".ra", _n, hg.with_ra); made(_n + ".ra.half", _n + ".ra", hg.half)
    if _c in DOTS:
        made(f"uni{DOTS[_c]:04X}.half", f"uni{DOTS[_c]:04X}", hg.half)
for _n in ("uni0915_uni0937", "uni091C_uni091E", "uni0924_uni0930", "uni0936_uni0930"):
    made(_n + ".half", _n, hg.half)
for _c in ROUND:
    made(name(_c) + ".half", name(_c), lambda k, st, at: (st, dict(at, rx=(hg.span(st)[1] + k.w) / k.q - 0.02)))


@letter(None, "uni092F.low")
def ya_low(k):
    """Ya after a round letter: it takes hold of that letter's neck."""
    s = k.pen(-0.20, 0.78).l(0.07, 0.78).c(0.30, 0.78, 0.30, 0.54, 0.05, 0.50); return [s, k.pen(0.05, 0.50).c(0.05, 0.24, 0.18, 0.14, 0.34, 0.14).c(0.50, 0.14, 0.60, 0.18, 0.68, 0.30), k.stem(0.68)], dict(stem=2, xs=0.68, lx=-0.10)


@letter(None, "eyelash")
def eyelash(k): return [k.pen(0, 0.62).c(0.10, 0.50, 0.26, 0.46, 0.46, 0.50)], dict(xs=0.2, rx=0.40)


@letter(0x25CC)
def circle(k):
    import math
    return [k.spot(0.30 * math.cos(t * math.pi / 6), 0.46 + 0.33 * math.sin(t * math.pi / 6), 0.52) for t in range(12)], dict(nohead=1, xs=0, bx=0, bare=1)


# ---------------------------------------------------------------- font rules
def features(met, k):
    """GSUB. met: {letter: (space on the left, space on the right, width)}, to choose how far the sign i reaches."""
    v = "uni094D"; r = "uni0930"; L = []; rule = lambda tag, rows: L.append(f"feature {tag} {{\n" + "".join(f" sub {a} by {b};\n" for a, b in rows) + f"}} {tag};")
    rule("nukt", [(f"{name(c)} uni093C", f"uni{u:04X}") for c, u in DOTS.items()])
    rule("akhn", [(f"{name(a)} {v} {name(b)}", f"{name(a)}_{name(b)}") for a, b in ("कष", "जञ")]); rule("rphf", [(f"{r} {v}", "reph")])
    rule("rkrf", [(f"{name(c)} {v} {r}", f"{name(c)}_{r}" if c in "तशदह" else f"{name(c)}.ra") for c in STEMS + "कफदह"]); rule("blwf", [(f"{v} {r}", "rakar")])
    halves = [n[:-5] for n in LETTERS if n.endswith(".half") and n[:-5] not in {name(c) for c in ROUND}]
    L.append("lookup ROUND_HALF {\n" + "".join(f" sub {name(c)} {v} by {name(c)}.half;\n" for c in ROUND) + "} ROUND_HALF;")
    L.append("feature half {\n lookup HALF {\n" + "".join(f"  sub {n} {v} by {n}.half;\n" for n in halves) + f"  sub {r} {v} by eyelash;\n  sub uni0931 {v} by eyelash;\n }} HALF;\n lookup BEFORE_YA {{\n"
             + "".join(f"  sub {name(c)}' lookup ROUND_HALF {v}' uni092F;\n" for c in ROUND) + " } BEFORE_YA;\n} half;")
    rule("cjct", [(f"{name(t[0])} {v} {name(t[1])}", n) for n, t in JOINED.items() if n not in ("uni0915_uni0937", "uni091C_uni091E", "uni0924_uni0930", "uni0936_uni0930", "uni0926_uni0930", "uni0939_uni0930")])
    L.append("feature pres {\n lookup YA_LOW {\n  sub [" + " ".join(name(c) + ".half" for c in ROUND) + "] uni092F' by uni092F.low;\n } YA_LOW;")
    # The sign i: the stem it must reach is the sum of the half letters' widths and the stem's place in the last one
    half_n = [n for n in LETTERS if n.endswith(".half") or n == "eyelash"]; full = [n for n in LETTERS if n in met and n not in half_n and not n.startswith("uni093F") and (LETTERS[n][0] is None or 0x915 <= LETTERS[n][0] <= 0x939 or 0x958 <= LETTERS[n][0] <= 0x95F or 0x978 <= LETTERS[n][0] <= 0x97F)]
    own = met["uni093F"][1] + k.w; to = {}
    for n in full:
        st, at = parts(LETTERS, n, k); to[n] = own + met[n][0] - (hg.span([s for s in st if not isinstance(s, Dot)][:len(st) - at.get("free", 0)])[0] - k.w if "lx" not in at else at["lx"] * k.q) + at.get("xs", 0.3) * k.q
    pick = lambda d: min(REACH, key=lambda t: abs(REACH[t] * k.q - d)); L.append(" lookup REACH {")
    for hs in (0, 1, 2):
        wide_ = {round(met[n][2] / 40) * 40 for n in half_n} if hs else {0}; groups = {w: [n for n in half_n if round(met[n][2] / 40) * 40 == w] for w in wide_} if hs else {0: []}
        if hs == 2:
            L += [f"  sub uni093F' [{' '.join(half_n)}] [{' '.join(half_n)}] [{' '.join(full)}] by uni093F.w6;"]; continue
        for w, hn in sorted(groups.items()):
            bins = {}
            for n in full:
                bins.setdefault(pick(to[n] + w), []).append(n)
            L += [f"  sub uni093F' {'[' + ' '.join(hn) + '] ' if hs else ''}[{' '.join(ns)}] by uni093F{t};" for t, ns in bins.items() if t]
    L.append(" } REACH;\n} pres;")
    lean = [n for n, (_, d) in LETTERS.items() if n in met and parts(LETTERS, n, k)[1].get("lift")] + ["uni0946", "uni0947", "uni0948", "uniA8FF", "uni093A", "reph", "reph.join"]
    L.append(f"feature abvs {{\n sub [{' '.join(lean)}] uni0901' by moon.right;\n sub [uni0947 uni0948 uni094B uni094C] reph' by reph.join;\n}} abvs;")
    rule("blws", [(f"{r} uni0941", "ra_u"), (f"{r} uni0942", "ra_uu"), ("uni0926 uni0941", "da_u"), ("uni0939 uni0943", "ha_ri")])
    return "\n".join(L) + "\n"


def mark_code(at, box, p):
    import sys
    return hg.mark_code(sys.modules[__name__], at, box, p)


import hindi_signs                                                                                            # noqa: E402  adds the Vedic and other rare signs
