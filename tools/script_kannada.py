"""Arbux Kannada: original drawings for the Kannada script.

A labelled preview until native readers approve it (docs/overseas-scripts.md). What every character must look like: docs/scripts/kannada.txt.
Kannada is a sister of Telugu: units, pen and many parts come from script_telugu.py (x and y are 1 from the foot line to the top of a round letter).
A letter is a body and, on most, a bar whose right end turns up. A vowel sign takes the place of that end, so each letter with each vowel is one glyph (X_aa, X_i ...).
The second letter of a joined group stands small at the lower right (X.low, a mark). Ra before a letter is a sign after it (uni0CB0.repha).
"""
import hanging as hg
import script_telugu as te
from hanging import moved
from script_telugu import METRICS, SIDES, SPACE, at, cup, curl, dense, dome, high, humps, low_right, neck, sweep, wave, zed


class K(te.K):
    def __init__(self, P): super().__init__(P); self.q *= 0.91      # a little narrower than Telugu: Kannada letters carry a bar and are wide already


LETTERS, MARKS, _letter, mark, _add = hg.alphabet(K)
COMPOSED = {}
name, height = te.name, te.height


def add(n, u, fn):
    def bare(k): r = fn(k); st, at_ = r if isinstance(r, tuple) else (r, {}); return st, {"nohead": 1, **at_}
    _add(n, u, bare)


def letter(u, n=None):
    def deco(fn): add(n or f"uni{u:04X}", u, fn); return fn
    return deco


# ---------------------------------------------------------------- the bar and what grows out of it
def bar(k, a, x): return k.pen(a, 1).l(x - 0.30, 1).c(x - 0.09, 1, x, 1.09, x, 1.23).c(x, 1.31, x - 0.04, 1.38, x - 0.13, 1.45)
def s_e(k, a, x): return k.pen(a, 1).l(x - 0.30, 1).c(x - 0.08, 1, x, 1.10, x, 1.22).c(x, 1.37, x - 0.10, 1.46, x - 0.25, 1.46).c(x - 0.40, 1.46, x - 0.48, 1.38, x - 0.48, 1.27)
def end_curl(s, r): return s.c(r + 0.95, 0.17, r + 0.80, 0, r + 0.59, 0).c(r + 0.38, 0, r + 0.27, 0.11, r + 0.27, 0.27).c(r + 0.27, 0.42, r + 0.36, 0.51, r + 0.50, 0.51).c(r + 0.56, 0.51, r + 0.61, 0.49, r + 0.65, 0.45)
def s_aa(k, a, r): return end_curl(k.pen(a, 1).l(r + 0.36, 1).c(r + 0.76, 1, r + 0.95, 0.79, r + 0.95, 0.47), r)
def arch_up(s, r): return end_curl(s.c(r + 0.42, 0.88, r + 0.46, 1, r + 0.62, 1).c(r + 0.84, 1, r + 0.95, 0.79, r + 0.95, 0.47), r)


def big_curl(s, x):
    """The end of the sign uu: from a stroke that stands at x, up into an arch and round into a curl."""
    return s.c(x, 0.87, x + 0.18, 1, x + 0.46, 1).c(x + 0.80, 1, x + 0.98, 0.79, x + 0.98, 0.47).c(x + 0.98, 0.17, x + 0.84, 0, x + 0.62, 0).c(x + 0.42, 0, x + 0.31, 0.11, x + 0.31, 0.27).c(x + 0.31, 0.42, x + 0.40, 0.51, x + 0.54, 0.51).c(x + 0.60, 0.51, x + 0.65, 0.49, x + 0.69, 0.45)


def s_uu(k, r, y=0.46): return big_curl(k.pen(r, y).c(r, 0.4 * y, r + 0.05, 0, r + 0.20, 0).c(r + 0.37, 0, r + 0.44, 0.12, r + 0.44, 0.30).l(r + 0.44, 0.58), r + 0.44)
def low_uu(k, r=1.32): return big_curl(k.pen(0.68, 0.20).c(0.78, 0.02, 0.88, -0.28, 1.20, -0.28).c(1.54, -0.28, r + 0.36, -0.08, r + 0.36, 0.22).l(r + 0.36, 0.58), r + 0.36)
def low_cup(k): return te.low_cup(k, 0.87)


def s_au(k, a, x):
    return [k.pen(a, 1).l(x - 0.28, 1).c(x - 0.08, 1, x, 1.05, x, 1.16).c(x, 1.29, x - 0.06, 1.34, x - 0.10, 1.38),
            k.pen(x - 0.40, 1.38).l(x + 0.36, 1.38).c(x + 0.72, 1.38, x + 0.90, 1.18, x + 0.90, 0.92).c(x + 0.90, 0.66, x + 0.76, 0.50, x + 0.56, 0.50).c(x + 0.38, 0.50, x + 0.28, 0.60, x + 0.28, 0.73).c(x + 0.28, 0.86, x + 0.36, 0.95, x + 0.49, 0.95).c(x + 0.52, 0.95, x + 0.55, 0.945, x + 0.58, 0.93)]


def s_no(k, a, x): return k.pen(a, 1).l(x - 0.20, 1).c(x - 0.03, 1, x + 0.06, 0.95, x + 0.06, 0.84).c(x + 0.06, 0.73, x - 0.03, 0.66, x - 0.15, 0.66).c(x - 0.29, 0.66, x - 0.38, 0.77, x - 0.38, 0.94).c(x - 0.38, 1.24, x - 0.20, 1.40, x + 0.18, 1.36)
def ring_i(k, x, y): return k.pen(x, y).c(x + 0.17, y + 0.05, x + 0.27, y + 0.21, x + 0.27, y + 0.42).c(x + 0.27, y + 0.61, x + 0.15, y + 0.71, x - 0.02, y + 0.71).c(x - 0.18, y + 0.71, x - 0.27, y + 0.61, x - 0.27, y + 0.48).c(x - 0.27, y + 0.35, x - 0.17, y + 0.26, x - 0.03, y + 0.26).c(x + 0.09, y + 0.26, x + 0.19, y + 0.30, x + 0.24, y + 0.35)
def tail_i(k, x, y=0.72): return k.pen(x - 0.26, y + 0.09).c(x - 0.18, y + 0.03, x - 0.10, y, x, y).c(x + 0.17, y, x + 0.28, y + 0.21, x + 0.28, y + 0.42).c(x + 0.28, y + 0.61, x + 0.16, y + 0.70, x - 0.01, y + 0.70).c(x - 0.17, y + 0.70, x - 0.26, y + 0.61, x - 0.26, y + 0.48).c(x - 0.26, y + 0.35, x - 0.16, y + 0.27, x - 0.02, y + 0.27).c(x + 0.10, y + 0.27, x + 0.20, y + 0.31, x + 0.25, y + 0.36)
def curl_up(s, r, x): m = x + 0.32 + 0.5 * (r - x - 0.32); return s.c(r, 1.02, m, 1.46, x + 0.30, 1.46).c(x + 0.11, 1.46, x, 1.36, x, 1.23).c(x, 1.10, x + 0.10, 1.01, x + 0.25, 1.01).c(x + 0.41, 1.01, x + 0.50, 1.10, x + 0.50, 1.22).c(x + 0.50, 1.31, x + 0.46, 1.38, x + 0.39, 1.44)
def cap_i(k, r, y): return k.pen(r, y).c(r, 1.04, r - 0.20, 1.42, r - 0.60, 1.42).c(0.24, 1.42, 0.10, 1.32, 0.10, 1.18).c(0.10, 1.07, 0.13, 1.01, 0.20, 0.95) if r < 1.2 else k.pen(r, y).c(r, 1.04, r - 0.26, 1.42, r - 0.74, 1.42).c(0.34, 1.42, 0.16, 1.32, 0.16, 1.16).c(0.16, 1.06, 0.20, 1.03, 0.27, 0.98)


# ---------------------------------------------------------------- bodies of the letters
def left_cup(k): return k.pen(0.38, 0.44).c(0.37, 0.53, 0.32, 0.57, 0.25, 0.57).c(0.10, 0.57, 0, 0.45, 0, 0.27).c(0, 0.10, 0.12, 0, 0.31, 0).c(0.50, 0, 0.63, 0.12, 0.63, 0.31)      # an open curl that runs into a cup
def right(k, x=0.63, r=1.29, e=1.06, t=0.75): return k.pen(x, 0.31).c(x, 0.12, x + 0.13, 0, x + 0.32, 0).c(r - 0.10, 0, r, 0.14, r, 0.45 * t).c(r, 0.70 * t, r - 0.08, 0.88 * t, e, t)      # a low cup, open at the top
def right_up(k, x, r, e): return k.pen(x, 0.31).c(x, 0.12, x + 0.14, 0, x + 0.34, 0).c(r - 0.12, 0, r, 0.19, r, 0.47)      # half of a cup that reaches the bar
def closed(s, r, e): return s.c(r, 0.80, r - 0.20, 1, e, 1)
def nib(k, x): return k.pen(x, -0.15 - 0.001 * k.up).l(x, -0.32 - 0.001 * k.up)      # the short stroke below, clear of the letter


BODY, BAR, SIGNS = {}, {}, {}


def body(c, r, b=None, ex=None, kind=""):
    """r: the right edge. b: where the bar starts and ends. ex: where the bar of a sign starts on a letter without one. kind: low (u hangs lower), cup (it ends in one more cup)."""
    def deco(fn): BODY[c] = (fn, r, b, ex, kind.split()); return fn
    return deco


@body("ಕ", 0.94, (0, 1.06))
def ka(k, i=0): return [k.ring(0.52, 0.32, 0.42, 0.32), k.pen(0, 0.66).l(1.04, 0.66)] + ([] if i else [k.pen(0.52, 1).l(0.52, 0.66)])


@body("ಖ", 1.44, None, 0.98)
def kha(k, end=lambda s: s.c(1.44, 0.72, 1.28, 0.91, 1.06, 1)):
    return dense(k, [end(k.pen(0.50, 0.74).c(0.46, 0.68, 0.41, 0.66, 0.36, 0.66).c(0.27, 0.66, 0.20, 0.74, 0.20, 0.83).c(0.20, 0.94, 0.30, 1, 0.43, 1).c(0.67, 1, 0.78, 0.80, 0.78, 0.53).c(0.78, 0.20, 0.56, 0, 0.27, 0).c(0.09, 0, 0, 0.08, 0, 0.19).c(0, 0.32, 0.12, 0.39, 0.30, 0.39).c(0.66, 0.39, 0.72, 0, 1.08, 0).c(1.33, 0, 1.44, 0.20, 1.44, 0.46))])


@body("ಗ", 0.98, (0, 1.13))
def ga(k): return [k.pen(0.10, 0).l(0.10, 0.44).c(0.10, 0.80, 0.28, 1, 0.54, 1).c(0.80, 1, 0.98, 0.80, 0.98, 0.44).l(0.98, 0)]


@body("ಘ", 1.62, (0, 1.34), None, "wing")
def gha(k, i=0): return [left_cup(k), right(k, 0.63, 1.27, 1.08), k.pen(1.08, 0.75).c(1.15, 0.62, 1.25, 0.56, 1.37, 0.56).c(1.53, 0.56, 1.62, 0.66, 1.62, 0.77).c(1.62, 0.86, 1.58, 0.93, 1.50, 1), nib(k, 0.63)] + ([] if i else [k.spot(0.64, 0.66, 0.9)])


@body("ಙ", 1.44, None, 1.24)
def nga(k): return [zed(k), low_right(k), k.pen(0.64, 0.77).c(0.70, 0.92, 0.88, 1, 1.06, 1).c(1.24, 1, 1.35, 0.91, 1.35, 0.79).c(1.35, 0.73, 1.33, 0.68, 1.29, 0.64), k.spot(0.88, 0.47, 0.8)]


@body("ಚ", 1.38, (0.88, 1.46))
def ca(k, i=0): return dense(k, [zed(k), k.pen(0.70, 0.31).c(0.70, 0.12, 0.84, 0, 1.04, 0).c(1.26, 0, 1.38, 0.13, 1.38, 0.32).c(1.38, 0.50, 1.28, 0.62, 1.14, 0.67), k.pen(0.90, 0.67).l(1.52, 0.67)] + ([] if i else [k.pen(1.14, 1).l(1.14, 0.67)]))


@body("ಛ", 1.42, (0.86, 1.46))
def cha(k, end=lambda s: closed(s, 1.42, 1.02)): return [curl(k).c(0, 0.17, 0.14, 0, 0.38, 0).c(0.60, 0, 0.72, 0.12, 0.72, 0.31), end(right_up(k, 0.72, 1.42, 0)), nib(k, 0.72)]


@body("ಜ", 1.44, None, 0.86)
def ja(k, i=0): return dense(k, [zed(k), low_right(k), k.pen(0.64, 0.79).c(0.64, 0.64, 0.80, 0.55, 1.00, 0.55)] if i else [zed(k), low_right(k), k.pen(0.64, 0.79).c(0.64, 0.64, 0.80, 0.55, 0.98, 0.55).c(1.20, 0.55, 1.34, 0.65, 1.34, 0.82).c(1.34, 0.87, 1.33, 0.91, 1.31, 0.94)])


@body("ಝ", 2.57, (0, 1.12), None, "cup")
def jha(k): return [k.ring(0.56, 0.5, 0.53, 0.5), cup(k, 1.06), cup(k, 1.80), nib(k, 1.86)]


@body("ಞ", 1.94, None, 1.70)
def nya(k): a, b = humps(k); return dense(k, [a, sweep(k, b), k.pen(1.36, 0.70).c(1.36, 0.90, 1.47, 1, 1.63, 1).c(1.82, 1, 1.94, 0.90, 1.94, 0.76).c(1.94, 0.69, 1.92, 0.63, 1.88, 0.58)])


@body("ಟ", 1.34, None, 1.06)
def tta(k, i=0):
    st = [k.pen(0.36, 1.16).c(0.16, 1.12, 0.08, 1.00, 0.09, 0.86).c(0.10, 0.74, 0, 0.62, 0, 0.36).c(0, 0.13, 0.13, 0, 0.33, 0).c(0.54, 0, 0.67, 0.12, 0.67, 0.31), k.pen(0.06, 0.65).c(0.05, 0.51, 0.13, 0.43, 0.27, 0.43).c(0.42, 0.43, 0.50, 0.49, 0.50, 0.60).c(0.50, 0.71, 0.42, 0.77, 0.30, 0.77).c(0.17, 0.77, 0.08, 0.74, 0.06, 0.65), k.pen(0.88, 0.60).l(1.06, 0.60).c(1.24, 0.60, 1.34, 0.46, 1.34, 0.29).c(1.34, 0.10, 1.21, 0, 1.01, 0).c(0.80, 0, 0.67, 0.12, 0.67, 0.31)]
    return st if i else st + [k.pen(0.86, 0.92).c(0.91, 0.98, 0.98, 1, 1.06, 1).c(1.22, 1, 1.31, 0.92, 1.31, 0.80).c(1.31, 0.68, 1.22, 0.60, 1.06, 0.60)]


@body("ಠ", 1.09, (0, 1.12))
def ttha(k): return [k.ring(0.56, 0.5, 0.53, 0.5), k.spot(0.56, 0.48, 0.95)]


def dda_(k): return [k.pen(0.70, 0.31).c(0.70, 0.12, 0.58, 0, 0.37, 0).c(0.13, 0, 0, 0.17, 0, 0.45).c(0, 0.80, 0.24, 1, 0.62, 1).c(1.00, 1, 1.22, 0.95, 1.22, 0.79).c(1.22, 0.67, 1.12, 0.59, 0.98, 0.59).l(0.86, 0.59), k.pen(0.98, 0.59).c(1.24, 0.59, 1.38, 0.47, 1.38, 0.29).c(1.38, 0.10, 1.24, 0, 1.04, 0).c(0.83, 0, 0.70, 0.12, 0.70, 0.31)]


@body("ಡ", 1.38, (0, 1.38))
def dda(k): return dense(k, dda_(k))


@body("ಢ", 1.38, (0, 1.38))
def ddha(k): return dda(k) + [nib(k, 0.70)]


@body("ಣ", 1.60, None, 0.04)
def nna(k):
    return dense(k, [k.pen(0.50, 0.53).l(0.32, 0.53).c(0.16, 0.55, 0.06, 0.63, 0.06, 0.75).c(0.06, 0.91, 0.20, 1, 0.40, 1).c(0.62, 1, 0.76, 0.91, 0.76, 0.75), k.pen(0.32, 0.53).c(0.13, 0.51, 0, 0.40, 0, 0.25).c(0, 0.09, 0.14, 0, 0.33, 0).c(0.44, 0, 0.52, 0.02, 0.58, 0.08),
                     k.pen(0.76, 0.75).c(0.76, 0.91, 0.92, 1, 1.14, 1).c(1.44, 1, 1.60, 0.81, 1.60, 0.50).c(1.60, 0.18, 1.46, 0, 1.22, 0).c(1.02, 0, 0.90, 0.11, 0.90, 0.28).c(0.90, 0.44, 1.00, 0.54, 1.14, 0.54).c(1.23, 0.54, 1.29, 0.49, 1.31, 0.40)])


@body("ತ", 1.00, (0, 1.06))
def ta(k, i=0): return [k.pen(0.40, 0.60).l(0.58, 0.60).c(0.86, 0.60, 1.00, 0.48, 1.00, 0.30).c(1.00, 0.10, 0.82, 0, 0.52, 0).c(0.18, 0, 0, 0.13, 0, 0.42)] + ([] if i else [k.pen(0.58, 1).c(0.78, 1, 0.88, 0.92, 0.88, 0.80).c(0.88, 0.68, 0.78, 0.60, 0.58, 0.60)])


@body("ಥ", 1.34, (0, 1.36))
def tha(k): return [dome(k), k.spot(0.68, 0.64, 0.95), nib(k, 0.68)]


@body("ದ", 1.34, (0, 1.36))
def da(k): return [dome(k)]


@body("ಧ", 1.34, (0, 1.36))
def dha(k): return [dome(k), nib(k, 0.68)]


@body("ನ", 1.34, (0, 1.34))
def na(k, end=lambda s: neck(s, 1.34, 0.60)): return [end(wave(k))]


@body("ಪ", 1.29, (0, 1.32), None, "low")
def pa(k, i=0): return [left_cup(k), right(k)] + ([] if i else [k.spot(0.66, 0.66, 0.9)])


@body("ಫ", 1.29, (0, 1.32), None, "low")
def pha(k, i=0): return pa(k, i) + [nib(k, 0.63)]


@body("ಬ", 1.46, None, 0.98)
def ba(k, end=lambda s: s.c(1.46, 0.72, 1.30, 0.91, 1.06, 1)): return [zed(k), end(right_up(k, 0.70, 1.46, 0))]


@body("ಭ", 1.46, (0.90, 1.50))
def bha(k, end=lambda s: closed(s, 1.46, 1.06)): return [zed(k), end(right_up(k, 0.70, 1.46, 0)), nib(k, 0.70)]


@body("ಮ", 2.10, (0, 1.36), None, "cup")
def ma(k, end=lambda s: closed(s, 1.36, 0.92)): return [left_cup(k), end(right_up(k, 0.63, 1.36, 0)), cup(k, 1.33)]


@body("ಯ", 2.58, (1.22, 1.84), None, "cup")
def ya(k, end=lambda s: closed(s, 1.84, 1.42)): return [k.ring(0.53, 0.5, 0.53, 0.5), end(k.pen(1.06, 0.46).c(1.06, 0.18, 1.21, 0, 1.43, 0).c(1.71, 0, 1.84, 0.21, 1.84, 0.47)), cup(k, 1.81)]


@body("ರ", 1.09, (0, 1.12))
def ra(k): return [k.ring(0.56, 0.5, 0.53, 0.5)]


def twin(k): return te.llla(k)


@body("ಱ", 1.56, None, 1.36)
def rra(k): return dense(k, twin(k) + [k.pen(0.37, 0.585).l(1.21, 0.585)])


@body("ಲ", 1.36, None, 0.94)
def la(k, *end): return te.la(k, *end)


@body("ಳ", 1.26, (0.74, 1.30))
def lla(k, *end): return te.lla(k, *end)


@body("ೞ", 1.56, None, 1.36)
def llla(k): return twin(k)


@body("ವ", 1.36, (0, 1.38), None, "low")
def va(k, end=lambda s: closed(s, 1.36, 0.92)): return [left_cup(k), end(right_up(k, 0.63, 1.36, 0))]


@body("ಶ", 1.00, (0, 1.08))
def sha(k, end=lambda s: s.c(1.00, 0.76, 0.94, 0.90, 0.82, 1)): return dense(k, [end(k.pen(0.42, 0.77).c(0.34, 0.74, 0.28, 0.77, 0.28, 0.84).c(0.28, 0.94, 0.38, 1, 0.52, 1).c(0.68, 1, 0.76, 0.91, 0.76, 0.78).c(0.76, 0.48, 0, 0.56, 0, 0.26).c(0, 0.10, 0.15, 0, 0.44, 0).c(0.82, 0, 1.00, 0.18, 1.00, 0.50))])


@body("ಷ", 1.29, (0, 1.34))
def ssa(k, i=0): return pa(k, i) + [k.pen(0.97, 0.40).l(1.44, -0.12)]


@body("ಸ", 1.30, (0, 1.32))
def sa(k, i=0): return [wave(k).c(1.21, 0, 1.30, 0.14, 1.30, 0.34).c(1.30, 0.52, 1.20, 0.67, 1.02, 0.76)] + ([] if i else [k.spot(0.60, 0.73, 0.95)])


@body("ಹ", 1.33, (0, 1.34))
def ha(k, i=0): return [k.ring(0.33, 0.32, 0.33, 0.32), k.ring(1.00, 0.32, 0.33, 0.32)] + ([] if i else [k.pen(0.44, 1).c(0.60, 0.92, 0.665, 0.76, 0.665, 0.54).l(0.665, 0.32)])


CONS = list(BODY)
for _c, (_f, _r, _b, _e, _) in BODY.items():
    add(name(_c), ord(_c), lambda k, c=_c, f=_f, b=_b, r=_r: (f(k) + ([bar(k, *b)] if b else []), dict(cx=r + (0.10 if c in "ಘಛಝಢಥಧಫಭ" else -0.06), **({"floor": 0} if c in "ಘಛಝಢಥಧಫಭ" else {}))))

# ---------------------------------------------------------------- every letter with every vowel sign
FORMS = {}
CAP = {"ಗ": (0.98, 0.44), "ರ": (1.09, 0.50), "ಠ": (1.09, 0.50), "ಝ": (1.09, 0.50), "ಥ": (1.34, 0.47), "ದ": (1.34, 0.47), "ಧ": (1.34, 0.47), "ಡ": (1.22, 0.79), "ಢ": (1.22, 0.79)}      # the sign i as a cap over the letter
CURL = {"ಖ": 0.72, "ಛ": 0.72, "ನ": 0.18, "ಬ": 0.76, "ಭ": 0.76, "ಮ": 0.20, "ಯ": 0.98, "ಲ": 0.70, "ಳ": 0.62, "ವ": 0.20, "ಶ": 0.30}      # the letter's right side goes on into a ring. x of the ring
ARM = {"ಖ": 1.44, "ಛ": 1.42, "ನ": 1.34, "ಬ": 1.46, "ಭ": 1.46, "ಮ": 1.36, "ಯ": 1.84, "ಲ": 1.36, "ಳ": 1.26, "ವ": 1.36, "ಶ": 1.00}
RING = {"ಕ": (0.52, 0.66), "ಚ": (1.14, 0.67), "ಜ": (1.00, 0.55), "ಟ": (1.06, 0.60), "ತ": (0.58, 0.60), "ಹ": (0.665, 0.58)}      # a ring on a stem of its own
LINK = {"ಙ": (1.29, 0.64), "ಞ": (1.88, 0.58), "ಱ": (1.52, 0.66), "ೞ": (1.52, 0.66)}      # the arm goes on from here into a sign
TAIL = {"ಘ": 0.62, "ಪ": 0.66, "ಫ": 0.66, "ಷ": 0.66, "ಸ": 0.62}


def with_i(c):
    fn, r, _, _, _ = BODY[c]
    if c in CAP: return lambda k: fn(k) + [cap_i(k, *CAP[c])], CAP[c][0] - 0.46, 1.41
    if c in CURL:
        x, a = CURL[c], ARM[c]
        if c == "ನ": return lambda k: [curl_up(wave(k).c(a - 0.11, 0, a, 0.20, a, 0.46), a, x)], x + 0.36, 1.45
        if c == "ಲ": return lambda k: [curl_up(te.la_(k).c(1.12, 0, a, 0.20, a, 0.51), a, x)], x + 0.36, 1.45
        return lambda k: fn(k, lambda s: curl_up(s, a, x)), x + 0.36, 1.45
    if c in RING: x, y = RING[c]; return lambda k: fn(k, 1) + [ring_i(k, x, y) if c != "ಹ" else k.pen(0.665, 0.32).l(0.665, 0.54).c(0.665, 0.68, 0.94, 0.72, 0.94, 1.00).c(0.94, 1.20, 0.82, 1.30, 0.65, 1.30).c(0.48, 1.30, 0.39, 1.20, 0.39, 1.07).c(0.39, 0.93, 0.49, 0.84, 0.64, 0.84).c(0.76, 0.84, 0.86, 0.88, 0.91, 0.93)], x, y + 0.71
    if c in TAIL: return lambda k: fn(k, 1) + [tail_i(k, TAIL[c], 0.80 if c == "ಸ" else 0.72)], TAIL[c], 1.42
    if c == "ಣ": return lambda k: fn(k) + [k.pen(1.60, 0.50).c(1.60, 1.20, 1.52, 1.64, 1.22, 1.64).c(1.05, 1.64, 0.95, 1.56, 0.95, 1.43).c(0.95, 1.30, 1.05, 1.22, 1.19, 1.22).c(1.33, 1.22, 1.42, 1.30, 1.42, 1.42)], 1.25, 1.64
    x, y = LINK[c]; return lambda k: fn(k) + [k.pen(x, y).c(x + 0.24, y - 0.08, x + 0.60, 0.74, x + 0.60, 1.08).c(x + 0.60, 1.32, x + 0.48, 1.43, x + 0.32, 1.43).c(x + 0.16, 1.43, x + 0.06, 1.33, x + 0.06, 1.21).c(x + 0.06, 1.08, x + 0.16, 1.0, x + 0.30, 1.0).c(x + 0.42, 1.0, x + 0.51, 1.04, x + 0.56, 1.10)], x + 0.33, 1.43


def form(c, v, fn): n = f"{name(c)}_{v}"; FORMS[n] = (c, v); add(n, None, lambda k: (fn(k), dict(cx=BODY[c][1] + {"aa": 0.42, "u": 0.20, "uu": 0.70, "o": 0.70}.get(v, -0.06), **({"floor": 0} if c in "ಘಛಝಢಥಧಫಭ" and v not in ("u", "uu") else {}))))


def forms(c):
    fn, r, b, ex, kind = BODY[c]; own = fn; b_ = [] if b is None else [b]; full = lambda k: own(k) + [bar(k, *x) for x in b_]
    if c == "ಣ": fn = lambda k: at(k, nna(k), 0, 0, 1, 0.76, 1 - 0.0022 * k.up)      # under the bar of a sign it is lower
    a = b[0] if b else ex; x = b[1] if b else max(ex + 0.44, r - 0.06); end = "cup" in kind; base = full if end else fn; a2 = r - 0.405 if end else a; y = 0.29 if c in "ಕಟತಡಢಚಜಙ" else 0.32 if c in "ಷಸಹ" else 0.46; x = 1.60 if c == "ಜ" else x
    if c in LINK:
        x, y1 = LINK[c]; a = x + 0.38; link = lambda k: k.pen(x, y1).c(x + 0.20, y1 - 0.08, a, 0.72, a, 1)
        hooked = lambda k: k.pen(x, y1).c(x + 0.24, y1 - 0.08, x + 0.60, 0.72, x + 0.60, 1.12).c(x + 0.60, 1.36, x + 0.48, 1.46, x + 0.33, 1.46).c(x + 0.18, 1.46, x + 0.10, 1.38, x + 0.10, 1.26)
        form(c, "i", with_i(c)[0]); form(c, "aa", lambda k: fn(k) + [link(k), s_aa(k, a, r + 0.30)]); form(c, "e", lambda k: fn(k) + [hooked(k)])
        form(c, "u", lambda k: fn(k) + [cup(k, r - 0.03, y)]); form(c, "uu", lambda k: fn(k) + [s_uu(k, r, y)]); form(c, "o", lambda k: fn(k) + [hooked(k), big_curl(k.pen(r + 0.26, 0.24).c(r + 0.32, 0.09, r + 0.42, 0, r + 0.56, 0).c(r + 0.75, 0, r + 0.84, 0.12, r + 0.84, 0.32).l(r + 0.84, 0.58), r + 0.84)])
        form(c, "au", lambda k: fn(k) + [link(k)] + s_au(k, a, r + 0.36)); form(c, "no", lambda k: fn(k) + [link(k), s_no(k, a, r + 0.72)]); return
    ii = with_i(c)[0]; form(c, "i", ii)
    form(c, "aa", lambda k: base(k) + [s_aa(k, a2, r)]); form(c, "e", lambda k: fn(k) + [s_e(k, a, x)])
    u = (lambda k: low_cup(k)) if "low" in kind else (lambda k: cup(k, r - 0.03, y)); uu = (lambda k: low_uu(k, r)) if "low" in kind else (lambda k: s_uu(k, r, y))
    form(c, "u", lambda k: full(k) + [u(k)]); form(c, "uu", lambda k: full(k) + [uu(k)]); form(c, "o", lambda k: fn(k) + [s_e(k, a, x), uu(k)])
    form(c, "au", lambda k: base(k) + s_au(k, a2, r if end else max(r, x) - 0.02 if c not in "ಣ" else r)); form(c, "no", lambda k: base(k) + [s_no(k, a2, r + (0.46 if not end else 0.30))])


for _c in CONS:
    forms(_c)
form("ಘ", "o", lambda k: [left_cup(k), right(k, 0.63, 1.27, 1.08), nib(k, 0.63), k.spot(0.64, 0.66, 0.9), s_e(k, 0, 1.34), big_curl(k.pen(1.08, 0.75).c(1.24, 0.62, 1.18, 0, 1.50, 0).c(1.70, 0, 1.78, 0.12, 1.78, 0.32).l(1.78, 0.58), 1.78)])      # no wing: the sign grows out of the arm


# ---------------------------------------------------------------- the signs alone
def length(k): return [k.pen(0.40, 1).c(0.15, 1, 0.02, 0.83, 0.02, 0.56).c(0.02, 0.24, 0.24, 0.02, 0.62, 0), k.ring(0.40, 0.77, 0.24, 0.23)]
def low_ring(k, long=0):
    s = k.pen(-0.20, -0.35).c(-0.22, -0.62, -0.06, -0.77, 0.16, -0.77).c(0.42, -0.77, 0.55, -0.58, 0.55, -0.34).c(0.55, -0.10, 0.42, 0.06, 0.18, 0.20)
    return [k.ring(-0.01, -0.35, 0.19, 0.17), s] + ([k.pen(0.30, 0.13).l(0.66, 0.13).c(0.94, 0.13, 1.07, -0.02, 1.07, -0.24).c(1.07, -0.46, 0.97, -0.57, 0.81, -0.57).c(0.67, -0.57, 0.58, -0.49, 0.58, -0.38).c(0.58, -0.27, 0.65, -0.20, 0.75, -0.20)] if long else [])


for _n, _f in ((0xCBE, lambda k: [s_aa(k, -0.02, 0)]), (0xCBF, lambda k: [tail_i(k, 0.26, 1.0)]), (0xCC0, lambda k: [tail_i(k, 0.26, 1.0)] + [moved([s], dx=0.62 * k.q)[0] for s in length(k)]), (0xCC1, lambda k: [cup(k, 0)]), (0xCC2, lambda k: [s_uu(k, 0)]),
               (0xCC6, lambda k: [s_e(k, 0, 0.62)]), (0xCC7, lambda k: [s_e(k, 0, 0.62)] + moved(length(k), dx=0.82 * k.q)), (0xCC8, lambda k: [s_e(k, 0, 0.62)] + moved(low_ring(k), dx=0.40 * k.q)), (0xCCA, lambda k: [s_e(k, 0, 0.62), s_uu(k, 0.70)]),
               (0xCCB, lambda k: [s_e(k, 0, 0.62), s_uu(k, 0.70)] + moved(length(k), dx=2.36 * k.q)), (0xCCC, lambda k: s_au(k, 0, 0.44)), (0xCCD, lambda k: [s_no(k, 0, 0.62)]), (0xCD5, length)):
    add(f"uni{_n:04X}", _n, _f)


@letter(0xCC3)
def s_r(k): return low_ring(k), dict(lx=-0.10, rx=0.56, bare=1)


@letter(0xCC4)
def s_rr(k): return low_ring(k, 1), dict(lx=-0.10, rx=1.10, bare=1)


@letter(0xCD6)
def s_ai(k):
    return [k.ring(-0.01, -0.35, 0.19, 0.17), k.pen(-0.20, -0.35).c(-0.22, -0.62, -0.06, -0.77, 0.16, -0.77).c(0.42, -0.77, 0.55, -0.60, 0.55, -0.40).c(0.55, -0.24, 0.48, -0.10, 0.34, -0.03),
            k.pen(0.34, -0.03).c(0.46, 0.04, 0.47, 0.18, 0.36, 0.28)], dict(lx=-0.10, rx=0.56, bare=1)


for _n, _f, _a in ((0xCC3, s_r, 0.56), (0xCC4, s_rr, 1.10), (0xCD6, s_ai, 0.56)):      # beside a second letter
    for _v, _d in (("far", 0.72), ("near", 0.30)):      # near: beside the tail of ssa
        add(f"uni{_n:04X}.{_v}", None, lambda k, f=_f, a=_a, d=_d: (moved(f(k)[0], dx=d * k.q), dict(lx=-0.10, rx=a + d, bare=1)))


@mark(0xCE2, "low")
def s_l(k): return te.l_low(k)


@mark(0xCE3, "low")
def s_ll(k): return te.s_ll(k)


@mark(0xCBC, "low")
def nukta(k): return [k.spot(-0.80, 0, 0.85), k.spot(-0.44, 0, 0.85)]


@mark(0xC81, "high")
def nasal(k): return te.nasal(k)


# ---------------------------------------------------------------- vowels
for _u, _f in ((0xC85, te.a), (0xC86, te.aa), (0xC87, te.i), (0xC8C, te.l), (0xC92, te.o), (0xC93, te.oo), (0xCDD, te.n_end), (0xC84, te.siddham), (0xC82, te.anusvara), (0xCE6, te.d0), (0xCE7, te.d1), (0xCE8, te.d2), (0x25CC, te.circle)):
    add(f"uni{_u:04X}", _u, _f)


@letter(0xC83)
def visarga(k): return [k.ring(0.24, 0.17, 0.22, 0.18), k.ring(0.24, 0.85, 0.22, 0.18)], dict(lx=-0.30)


@letter(0xC80)
def nasal_alone(k): return [k.pen(0, 0.58).c(0, 0.18, 0.12, 0, 0.42, 0).c(0.72, 0, 0.84, 0.18, 0.84, 0.58), k.spot(0.42, 0.42, 0.95)]


@letter(0xC88)
def ii(k): return dense(k, [bar(k, 0.12, 1.28), k.ring(0.70, 0.5, 0.54, 0.5), k.pen(-0.04, 0.47).l(1.58, 0.47).c(1.84, 0.47, 1.96, 0.60, 1.96, 0.75).c(1.96, 0.88, 1.87, 0.96, 1.75, 0.96).c(1.62, 0.96, 1.54, 0.88, 1.54, 0.77).c(1.54, 0.54, 1.93, 0.46, 1.93, 0.18).c(1.93, 0.06, 1.84, -0.02, 1.70, -0.02)])


def u_(k): return curl(k).c(0, 0.17, 0.16, 0, 0.44, 0).c(0.70, 0, 0.84, 0.13, 0.84, 0.34).l(0.84, 0.62).c(0.84, 0.88, 0.94, 1, 1.13, 1).c(1.32, 1, 1.42, 0.88, 1.42, 0.62).l(1.42, 0.38)


@letter(0xC89)
def u(k): return [u_(k).c(1.42, 0.14, 1.54, 0, 1.74, 0).c(2.02, 0, 2.15, 0.20, 2.15, 0.47).c(2.15, 0.72, 2.00, 0.91, 1.76, 1)]


@letter(0xC8A)
def uu(k): return [big_curl(u_(k).c(1.42, 0.12, 1.50, 0, 1.68, 0).c(1.86, 0, 1.94, 0.12, 1.94, 0.32).l(1.94, 0.60), 1.94)]


def r_(k): return dense(k, [k.ring(0.27, 0.21, 0.27, 0.21), k.pen(0.47, 0.68).c(0.44, 0.60, 0.38, 0.55, 0.29, 0.55).c(0.13, 0.55, 0.04, 0.65, 0.04, 0.77).c(0.04, 0.91, 0.14, 1, 0.30, 1).c(0.62, 1, 0.80, 0.82, 0.80, 0.50).c(0.80, 0.18, 0.58, 0, 0.27, 0)]) + [closed(k.pen(0.80, 0.46).c(0.80, 0.18, 0.95, 0, 1.17, 0).c(1.45, 0, 1.58, 0.21, 1.58, 0.47), 1.58, 1.16), bar(k, 0.98, 1.60)]


@letter(0xC8B)
def r(k): return r_(k) + [cup(k, 1.55)]


@letter(0xCE0)
def rr(k): return r_(k) + [s_uu(k, 1.58)]


@letter(0xCE1)
def ll(k): a, b = te.l_(k); return [a, b.c(1.82, 0.70, 1.76, 0.88, 1.66, 1), s_aa(k, 1.66, 1.86)]


def e_(k, end): return [left_cup(k), end(right_up(k, 0.63, 1.36, 0))]


@letter(0xC8E)
def e(k): return e_(k, lambda s: s.c(1.36, 0.82, 1.08, 1, 0.70, 1).l(0.40, 1))


@letter(0xC8F)
def ee(k): return e_(k, lambda s: s.c(1.36, 0.80, 1.12, 0.96, 0.74, 1.02)) + [k.pen(0.14, 1.06).c(0.16, 0.90, 0.27, 0.82, 0.43, 0.82).c(0.58, 0.82, 0.70, 0.90, 0.74, 1.02)]


@letter(0xC90)
def ai(k): return [k.pen(0.05, 0.80).c(0.07, 0.93, 0.18, 1, 0.35, 1).c(0.53, 1, 0.64, 0.90, 0.64, 0.70), k.pen(0.38, 0.38).c(0.37, 0.47, 0.32, 0.51, 0.25, 0.51).c(0.10, 0.51, 0, 0.41, 0, 0.25).c(0, 0.10, 0.12, 0, 0.31, 0).c(0.50, 0, 0.63, 0.12, 0.63, 0.31), k.pen(0.64, 0.70).c(0.64, 0.90, 0.78, 1, 1.00, 1).c(1.28, 1, 1.42, 0.80, 1.42, 0.48).c(1.42, 0.17, 1.27, 0, 0.99, 0).c(0.76, 0, 0.63, 0.12, 0.63, 0.31)]


@letter(0xCDC)
def old_shri(k): return with_i("ಶ")[0](k) + moved(length(k), dx=1.16 * k.q) + [k.pen(0.30, -0.42).c(0.98, -0.42, 1.42, -0.30, 1.52, -0.12)]


@letter(0xC94)
def au(k): return [zed(k), k.pen(0.70, 0.31).c(0.70, 0.12, 0.86, 0, 1.06, 0).c(1.32, 0, 1.46, 0.10, 1.46, 0.25).c(1.46, 0.29, 1.45, 0.32, 1.43, 0.35)] + s_au(k, 0.10, 0.62)


# ---------------------------------------------------------------- digits and other signs
@letter(0xCE9)
def d3(k): return high(k, [k.pen(0.46, 0.64).c(0.42, 0.60, 0.37, 0.58, 0.32, 0.58).c(0.19, 0.58, 0.10, 0.67, 0.10, 0.79).c(0.10, 0.92, 0.21, 1, 0.38, 1).c(0.62, 1, 0.74, 0.82, 0.74, 0.52).c(0.74, 0.18, 0.56, 0, 0.28, 0).c(0.09, 0, 0, 0.08, 0, 0.20).c(0, 0.33, 0.11, 0.41, 0.28, 0.41).c(0.62, 0.41, 0.66, 0, 1.06, 0.01)])


@letter(0xCEA)
def d4(k): return high(k, [k.pen(0.44, 0.68).c(0.54, 0.80, 0.48, 1, 0.28, 1).c(0.10, 1, 0, 0.88, 0, 0.74).c(0, 0.54, 0.26, 0.44, 0.60, 0.42).c(0.94, 0.44, 1.12, 0.58, 1.12, 0.76).c(1.12, 0.86, 1.06, 0.94, 0.94, 1), k.ring(0.60, 0.21, 0.29, 0.21)])


@letter(0xCEB)
def d5(k): return high(k, [k.pen(0.30, 0.66).c(0.16, 0.62, 0.08, 0.70, 0.08, 0.81).c(0.08, 0.93, 0.16, 1, 0.28, 1).c(0.48, 1, 0.58, 0.82, 0.58, 0.48).c(0.58, 0.18, 0.47, 0, 0.26, 0).c(0.10, 0, 0, 0.08, 0, 0.20).c(0, 0.46, 0.60, 0.40, 0.94, 0.52).c(1.14, 0.59, 1.24, 0.69, 1.24, 0.81).c(1.24, 0.93, 1.16, 1, 1.03, 1).c(0.89, 1, 0.81, 0.92, 0.81, 0.79).c(0.81, 0.54, 1.18, 0.44, 1.18, 0.16).c(1.18, 0.10, 1.16, 0.04, 1.12, 0)])


@letter(0xCEC)
def d6(k): return high(k, [k.pen(0, 0.99).c(0.34, 1.02, 0.24, 0.41, 0.58, 0.41).c(0.74, 0.41, 0.84, 0.50, 0.84, 0.62).c(0.84, 0.75, 0.72, 0.83, 0.54, 0.83).c(0.26, 0.83, 0.06, 0.66, 0.06, 0.40).c(0.06, 0.13, 0.24, 0, 0.54, 0).l(1.04, 0)])


@letter(0xCED)
def d7(k): return high(k, te.avagraha(k))


@letter(0xCEE)
def d8(k): return high(k, [curl(k).c(0, 0.17, 0.20, 0, 0.56, 0).c(0.92, 0, 1.10, 0.14, 1.10, 0.36).c(1.10, 0.56, 0.92, 0.64, 0.92, 0.82).c(0.92, 0.94, 1.00, 1, 1.12, 1).l(1.24, 1)])


@letter(0xCEF)
def d9(k): return high(k, [k.pen(1.10, 1).l(0.42, 1).c(0.14, 1, 0, 0.90, 0, 0.74).c(0, 0.50, 0.22, 0.32, 0.48, 0.32).c(0.65, 0.32, 0.75, 0.39, 0.75, 0.50).c(0.75, 0.62, 0.65, 0.69, 0.48, 0.69).c(0.20, 0.69, 0, 0.52, 0, 0.28).c(0, 0.09, 0.12, 0, 0.36, 0).l(0.46, 0)])


@letter(0xCBD)
def avagraha(k): return [k.pen(0.72, 1).l(0.40, 1).c(0.18, 1, 0.06, 0.91, 0.06, 0.78).c(0.06, 0.52, 0.76, 0.56, 0.76, 0.25).c(0.76, 0.09, 0.62, 0, 0.40, 0).c(0.18, 0, 0.05, 0.09, 0, 0.26)]


@letter(0xCF1)
def back_h(k): return [k.pen(0, 1).l(0.84, 1), k.pen(0.84, 1).l(0, 0), k.pen(0, 0).l(0.84, 0), k.pen(0.84, 0).l(0, 1)]


@letter(0xCF2)
def lip_h(k): return [k.ring(0.29, 0.34, 0.29, 0.34), k.ring(1.08 + 0.002 * k.up, 0.34, 0.29, 0.34)]


@letter(0xCF3)
def high_m(k): return [k.ring(0.21, 1.24, 0.21, 0.20)]


# ---------------------------------------------------------------- the second letter of a joined group, and ra before a letter
SMALL = 0.62
ARMS = {"ಕ": 0.66, "ಟ": 1.22, "ಚ": 1.26, "ವ": 1.38, "ಬ": 1.38, "ಭ": 1.38, "ಖ": 1.36, "ಶ": 0.92, "ಸ": 1.22, "ಪ": 1.28, "ಫ": 1.28, "ಳ": 1.24, "ನ": 0.80, "ಮ": 0.62, "ಯ": 1.16, "ಘ": 1.55}      # these reach up beside the first letter: x of the arm
OWN = "ತನಮಯರಲಹಪಫಘಷಙಥ" + "".join(ARMS)
for _c in CONS:
    if _c not in OWN:
        mark(None, "low", name(_c) + ".low")(lambda k, c=_c: at(k, BODY[c][0](k), 0, 0, SMALL))


@mark(None, "low", "uni0CA4.low")
def ta_low(k): return te.ta_low(k)


@mark(None, "bot", "uni0CA8.low")
def na_low(k): return at(k, [k.pen(0.78, 1.36).c(1.02, 0.90, 0.80, 0, 0.34, 0).c(0.12, 0, 0, 0.13, 0, 0.30).c(0, 0.48, 0.14, 0.60, 0.35, 0.60).c(0.76, 0.60, 0.70, 0.02, 1.16, -0.06)], 0, 0, SMALL)


@mark(None, "bot", "uni0CAE.low")
def ma_low(k): return at(k, [k.pen(0.40, 1.3).c(0.60, 1.1800000000000002, 0.62, 1.08, 0.40, 1.00).c(0.14, 0.88, 0, 0.72, 0, 0.44).c(0, 0.12, 0.24, 0, 0.60, 0).c(0.98, 0, 1.20, 0.12, 1.36, 0.34), k.ring(0.46, 0.60, 0.28, 0.24)], 0, 0, SMALL)


@mark(None, "bot", "uni0CAF.low")
def ya_low(k): return at(k, [k.pen(1.34, 1.18).c(1.30, 1.30, 1.22, 1.36, 1.10, 1.36).c(0.94, 1.36, 0.86, 1.24, 0.90, 1.08).c(0.98, 0.82, 1.18, 0.70, 1.18, 0.42).c(1.18, 0.14, 0.98, 0, 0.62, 0).c(0.22, 0, 0, 0.12, 0, 0.30).c(0, 0.52, 0.60, 0.46, 0.60, 0.74).c(0.60, 0.88, 0.48, 0.96, 0.32, 0.96).c(0.16, 0.96, 0.05, 0.88, 0.02, 0.72)], 0, 0, SMALL)


@mark(None, "low", "uni0CB2.low")
def la_low(k): return at(k, te.la_low(k), 0, 0, 0.84, 0.96)


@mark(None, "low", "uni0CB9.low")
def ha_low(k): return at(k, [k.ring(0.33, 0.42, 0.34, 0.40), k.ring(1.01, 0.42, 0.34, 0.40)], 0, 0, SMALL)


def rise(r): return lambda s: s.c(r, 0.84, r - 0.02, 1.02, r - 0.20, 1.3)
def arm_low(k): return [left_cup(k), right(k, 0.63, 1.34, 1.14, 1.3)]
def up_from(k, x, y): return k.pen(x, y).c(x + 0.14, y + 0.22, x + 0.22, y + 0.50, x + 0.10, 1.3)


for _c, _f in {"ಪ": arm_low, "ಫ": lambda k: arm_low(k) + [nib(k, 0.63)], "ಘ": lambda k: gha(k, 1), "ಸ": lambda k: [rise(1.30)(wave(k).c(1.21, 0, 1.30, 0.16, 1.30, 0.46))],
               "ಕ": lambda k: ka(k, 1) + [up_from(k, 0.54, 0.66)], "ಚ": lambda k: ca(k, 1) + [up_from(k, 1.14, 0.67)], "ವ": lambda k: va(k) + [bar(k, 0.46, 1.38)], "ಳ": lambda k: lla(k) + [bar(k, 0.74, 1.30)],
               "ಟ": lambda k: tta(k, 1) + [up_from(k, 1.08, 0.60)], "ಬ": lambda k: ba(k, rise(1.46)), "ಭ": lambda k: bha(k, rise(1.46)), "ಖ": lambda k: kha(k, rise(1.44)), "ಶ": lambda k: sha(k, rise(1.00)),
               "ಙ": lambda k: nga(k)[:-1] + [k.spot(0.98, 0.56, 0.55)], "ಥ": lambda k: [dome(k), k.spot(0.68, 0.66, 0.6), nib(k, 0.68)],
               "ಷ": lambda k: [left_cup(k), k.pen(0.63, 0.31).c(0.63, 0.12, 0.74, 0, 0.92, 0).c(1.12, 0, 1.30, 0.08, 1.40, 0.22), k.pen(1.02, 1.12).c(1.28, 0.86, 1.44, 0.50, 1.42, -0.26)]}.items():
    mark(None, "bot" if _c in ARMS else "low", name(_c) + ".low")(lambda k, f=_f: at(k, f(k), 0, 0, SMALL))


@letter(None, "uni0CB0.deep")
def ra_deep(k): return moved([k.pen(-0.10, -1.06).c(0.40, -1.06, 0.76, -0.70, 0.74, -0.10)], width=k.sw / k.W), dict(lx=-0.0012 * k.up, rx=0.78, bare=1, cx=0.1)      # below another second letter


@letter(None, "uni0CB0.deepfar")
def ra_deepfar(k): return moved([k.pen(0.24, -1.06).c(0.74, -1.06, 1.10, -0.70, 1.08, -0.10)], width=k.sw / k.W), dict(lx=-0.0012 * k.up, rx=1.12, bare=1, cx=0.1)      # below one with an arm


@letter(None, "uni0CB0.side")
def ra_side(k): return moved([k.pen(-0.52, -0.38).c(-0.04, -0.38, 0.22, -0.14, 0.22, 0.30)], width=k.sw / k.W), dict(lx=-0.0012 * k.up, rx=0.32, bare=1, cx=0.1)


@letter(None, "uni0CB0.repha")
def repha(k): return [k.pen(1.16, 1).l(0.42, 1).c(0.16, 1, 0.03, 0.91, 0.03, 0.77).c(0.03, 0.61, 0.16, 0.53, 0.40, 0.53).l(0.84, 0.53), k.pen(0.40, 0.53).c(0.13, 0.53, 0, 0.42, 0, 0.26).c(0, 0.08, 0.13, 0, 0.38, 0).l(0.56, 0)]


# ---------------------------------------------------------------- font rules
EXIT, JOINED = {}, {}
ATTACHED = set(MARKS)


def features(met, k):
    v = "uni0CCD"; low = [n[:-4] for n in MARKS if n.endswith(".low")]; sg = lambda c, x: f"{name(c)} uni0{x:X}"
    L = ["feature rphf {", f" sub uni0CB0 {v} by uni0CB0.repha;", "} rphf;", "feature blwf {"] + [f" sub {v} {n} by {n}.low;" for n in low] + [f" sub {v} uni0CB0 by uni0CB0.side;", "} blwf;", "feature psts {"]
    code = {"aa": 0xCBE, "i": 0xCBF, "u": 0xCC1, "uu": 0xCC2, "e": 0xCC6, "au": 0xCCC, "no": 0xCCD}
    L += [f" sub uni0CC6 uni0CC2 by uni0CCA;"] + [" lookup LETTERS {"] + [f"  sub {sg(c, code[x] if x != 'o' else 0xCCA)} by {n};" for n, (c, x) in FORMS.items()] + [" } LETTERS;", f" sub [{' '.join(name(c) + '.low' for c in ARMS)}] uni0CB0.side' by uni0CB0.deepfar;", f" sub [{' '.join(n + '.low' for n in low)}] uni0CB0.side' by uni0CB0.deep;", f" sub [{' '.join(n for n in LETTERS if n.startswith('uni0CB7'))}] uni0CB0.side' by uni0CB0.deep;"]
    L += [f" sub [{' '.join(n + '.low' for n in low)}] {n}' by {n}.far;" for n in ("uni0CC3", "uni0CC4", "uni0CD6")]
    L += [f" sub [{' '.join(n for n in LETTERS if n.startswith('uni0CB7'))}] {n}' by {n}.near;" for n in ("uni0CC3", "uni0CC4", "uni0CD6")] + ["} psts;"]
    return "\n".join(L) + "\n"


def right_edge(n):
    """x of the right side of a letter near the foot, where the arm of a second letter passes."""
    c, v = FORMS.get(n, (chr(int(n[3:7], 16)), "")); b = BODY.get(c)
    return b[1] + (0.06 if c == "ಗ" and not v else 0.25 if c == "ಷ" and v != "aa" else 0.30 if c in LINK and v == "aa" else 0) + (({"u": 0.46, "uu": 1.34, "o": 1.34} if "low" in b[4] else {}).get(v) or {"aa": 0.95, "u": 0.77, "uu": 1.42, "o": 1.42}.get(v, 0)) if b else 0


def mark_code(at_, box, p):
    """Second letters of class low stand below the letter. Those of class bot have an arm that goes up at the letter's right side.
    A third letter stands beside the second, not below it: the line would get too deep."""
    import re
    import sys
    lows = [n for n in MARKS if n.endswith(".low")]; k = K(p); body_top = round(k.b + SMALL * k.h + k.sw / 2)
    at_ = {n: {**a, "bot": ((right_edge(n) + 0.36) * k.q + 0.5 * k.up, a["low"][1] - 0.07 * k.h)} for n, a in at_.items()}
    code = hg.mark_code(sys.modules[__name__], at_, box, p)
    for c, x in ARMS.items():
        code = re.sub(rf"markClass {name(c)}\.low <anchor \S+ \S+>", f"markClass {name(c)}.low <anchor {round(x * SMALL * k.q)} {body_top}>", code)
    code = re.sub(r"  pos mark (\S+\.low) .*;", lambda m: f"  pos mark {m[1]} <anchor {round(box[m[1]][2] + 0.42 * k.q + 0.5 * k.up)} {body_top}> mark @bot <anchor {round(box[m[1]][2] + 0.46 * k.q + 0.5 * k.up)} {body_top}> mark @low;", code)
    room = " ".join(f"pos {n} <{round(max(0, (ARMS[c] * SMALL - 0.32) * k.q - box[n][0]) if c in ARMS else 0)} 0 {round((0.86 if ARMS.get(c, 0) > 1 else 0.62) * k.q)} 0>;" for n, c in ((n, chr(int(n[3:7], 16))) for n in lows))
    return code + f"""lookup ROOM {{ {room} }} ROOM;
feature dist {{
 lookup THIRD {{ pos [{' '.join(lows)}] [{' '.join(lows)}]' lookup ROOM; }} THIRD;
}} dist;
"""
