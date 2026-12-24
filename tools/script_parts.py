"""Strokes shared by the overseas alphabets (script_armenian.py, script_georgian.py): Arbux's own arch, turned and stretched."""
import math
import skia
from skeleton import S, Dot, _se
from accents import _shift as move


def stem(x, y0, y1): return S(x, y0).L(x, y1)


def foot(x0, x1, y): return S(x0, y).L(x1, y)


def hump(P, x, w, yr, top=None):
    """An arch that leaves a stem at x and comes down at x + w to yr (the arch of n)."""
    top = P.xh - P.w if top is None else top; ya = P.xh * P.arch_ya; r = w / 2; ry = top + P.ov - ya
    s = S(*_se(x + r, ya, r, ry, math.radians(P.arch_t0), P.n)).arc(x + r, ya, r, ry, P.arch_t0, 0, P.n, join=False)
    return s if yr is None else s.L(x + w, yr)


def cup(P, x, w, yl, yr=None, s=None):
    """The arch of u: down at x from yl (None: from the stem beside it), round, and into the stem at x + w, or up to yr."""
    yc = P.xh * (1 - P.arch_ya); r = w / 2; ry = yc - P.w + P.ov; t1 = 540 - P.arch_t0 if yr is None else 360
    if s is None:
        s = S(x, yl) if yl is not None else S(x, yc)
    if s.cur != (x, yc):
        s.L(x, yc)
    s.arc(x + r, yc, r, ry, 180, t1, P.n, join=False)
    return s if yr is None else s.L(x + w, yr)


def scaled(st, k, dx, dy, wf=1.0):
    """Strokes shrunk by k and moved: raised letters. wf: their stroke width against the full letter's."""
    m = skia.Matrix(); m.setScaleTranslate(k, k, dx, dy); out = []
    for s in st:
        if isinstance(s, Dot):
            out.append(Dot(s.x * k + dx, s.y * k + dy, s.r * k))
        else:
            s.p.transform(m); s.wf = wf; out.append(s)
    return out
