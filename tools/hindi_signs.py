"""Rare signs of Devanagari: Vedic tones and nasal signs, the small letters and digits of the Samaveda, signs of old manuscripts.
script_hindi.py loads this file at its end. Checked against pictures in published fonts; the shapes are drawn here."""
import hanging as hg
from hanging import moved, parts
from skeleton import Dot
from script_hindi import (ATTACHED, LETTERS, cups_below, hook_top, name, letter, mark, sign_cup, sign_moon)

# ---------------------------------------------------------------- small digits and letters over a letter
SMALL = 0.44


def tiny(base, y=1.14):
    drawn = lambda k, fn=LETTERS[base][1].shape: r if isinstance(r := fn(k), tuple) else (r, {})
    def fn(k):
        st, at = drawn(k); a, z = hg.span(st)
        if not at.get("nohead"):
            st = [hg.headline(k, a - k.w, z + k.w)] + st
        f = 0.80 - 0.0012 * k.up; out = moved(st, SMALL, SMALL, -SMALL * (a + z) / 2, k.y(1) + k.h * (y - 1), f)
        for s in out:
            if not isinstance(s, Dot):
                s.wf *= k.W / k.P.W if not hasattr(s, "set") else 1; s.set = True
        return out
    return fn


for _i in range(10):
    mark(0xA8E0 + _i, "high")(tiny(f"uni{0x966 + _i:04X}"))
for _u, _c in ((0xA8EA, "अ"), (0xA8EB, "उ"), (0xA8EC, "क"), (0xA8ED, "न"), (0xA8EE, "प"), (0xA8EF, "र"), (0xA8F1, "ऽ")):
    mark(_u, "high")(tiny(name(_c)))


def vi(k):
    st, at = parts(LETTERS, "uni0935", k); x = -0.34
    return [k.stem(x), k.pen(x, 1).c(x - 0.12, 1.14, x - 0.08, 1.42, 0.18, 1.42).c(0.42, 1.42, 0.50, 1.22, 0.62, 1)] + st, dict(at)


letter(None, "vi")(vi); mark(0xA8F0, "high")(tiny("vi")); del LETTERS["vi"]


# ---------------------------------------------------------------- nasal signs that stand alone, and manuscript signs
def alone(u):
    def deco(fn): letter(u)(lambda k: (fn(k), dict(nohead=1))); return fn
    return deco


def moon(k, y=0.0, x=0.0): return [k.pen(x - 0.21, y + 0.96).c(x - 0.15, y + 0.70, x + 0.15, y + 0.70, x + 0.21, y + 0.96), k.spot(x, y + 0.98, 0.88)]
def tail(k, y): return [k.pen(-0.12, y).c(0.0, y + 0.05, 0.10, y - 0.06, 0.18, y - 0.22)]
def below(k, base, y): st, at = parts(LETTERS, base, k); a, z = hg.span(st); return moved(st, 0.72, 0.62, -0.72 * (a + z) / 2, k.h * y, 0.88)


@alone(0xA8F2)
def f2(k): return moon(k)


@alone(0xA8F3)
def f3(k): return moon(k) + tail(k, 0.52)


@alone(0xA8F4)
def f4(k): return moon(k) + moon(k, -0.46) + tail(k, 0.05)


@alone(0xA8F5)
def f5(k): return moon(k) + below(k, "uni0968", -0.08)


@alone(0xA8F6)
def f6(k): return moon(k) + below(k, "uni0969", -0.08)


@alone(0xA8F7)
def f7(k): return moon(k) + below(k, "uni093D", -0.06)


def spiral(k, x=0.0): return k.pen(x + 0.36, 0.44).c(x + 0.32, 0.58, x + 0.36, 0.73, x + 0.47, 0.73).c(x + 0.62, 0.74, x + 0.68, 0.60, x + 0.68, 0.48).c(x + 0.68, 0.22, x + 0.50, 0.06, x + 0.27, 0.06)


@alone(0xA8F8)
def pushpika(k): return [k.pen(0.17, 0.80).c(0.02, 0.74, 0.02, 0.50, 0.24, 0.49), spiral(k).c(0.08, 0.06, 0.0, 0.14, 0.0, 0.26).c(0.0, 0.40, 0.10, 0.48, 0.24, 0.49)]


@alone(0xA8F9)
def filler(k): return [spiral(k).c(0.08, 0.06, 0.0, 0.16, 0.0, 0.28).c(0.0, 0.40, 0.08, 0.46, 0.18, 0.42)]


@alone(0xA8FA)
def caret(k): return [k.pen(-0.16, 1.30).l(0, 1.04).l(0.16, 1.30)]


@letter(0xA8FB)
def stroke(k): return [k.pen(0, 1).l(0.50, 1)], dict(nohead=1, bare=1)


@alone(0xA8FC)
def siddham(k): return [k.pen(0.0, 0.70).c(0.18, 0.64, 0.24, 0.16, 0.54, 0.14).c(0.78, 0.13, 0.84, 0.34, 0.82, 0.50).c(0.80, 0.72, 0.54, 0.74, 0.52, 0.55).c(0.51, 0.46, 0.57, 0.41, 0.64, 0.42)]


@letter(0xA8FD)
def jain_om(k):
    st, at = parts(LETTERS, "uni0928", k)
    return st[:-1] + [k.pen(0.62, 1).l(0.62, 0.0).c(0.62, -0.20, 0.50, -0.26, 0.34, -0.26).c(0.18, -0.26, 0.08, -0.20, 0.0, -0.10), hook_top(k, 0.62)] + sign_moon(k, 0.20), dict(xs=0.62, free=3, bx=0.40, by=-0.3)


# ---------------------------------------------------------------- Vedic tones
def high(u): return mark(u, "high")
def low(u): return mark(u, "low")
def bars(k, n, y0, y1, gap=0.15): return [k.pen((i - (n - 1) / 2) * gap, y0).l((i - (n - 1) / 2) * gap, y1) for i in range(n)]
def dots(k, n, y=0.0): return [k.spot((i - (n - 1) / 2) * 0.19, y, 0.84) for i in range(n)]


@high(0x1CD0)
def t0(k): return [k.pen(-0.14, 1.10).l(0, 1.36).l(0.14, 1.10)]


@high(0x1CD1)
def t1(k): return [k.pen(-0.19, 1.08).l(0, 1.42).l(0.19, 1.08), k.pen(0, 1.42).l(0, 1.06)]


@high(0x1CD2)
def t2(k): return [k.pen(-0.17, 1.2).l(0.17, 1.2)]


@alone(0x1CD3)
def t3(k): return [k.pen(0, 0.74).l(0.04, 1.02), k.pen(0.17, 0.74).l(0.21, 1.02)]


for _u, _fn in ((0x1CDA, 2), (0x1CDB, 3)):
    high(_u)(lambda k, n=_fn: bars(k, n, 1.12, 1.38))


@high(0x1CE0)
def te0(k): return [k.pen(0.28, 1.32).l(-0.04, 1.32).c(-0.20, 1.32, -0.20, 1.12, -0.04, 1.12)]


@high(0x1CF4)
def tf4(k): return sign_cup(k, 0)


@high(0x1CF8)
def tf8(k): return [k.ring(0, 1.25, 0.09, 0.105)]


@high(0x1CF9)
def tf9(k): return [k.ring(-0.14, 1.25, 0.09, 0.105), k.ring(0.14, 1.25, 0.09, 0.105)]


@low(0x1CD5)
def t5(k): return [k.pen(-0.22, 0.0).c(-0.24, -0.20, 0.0, -0.22, 0.0, -0.04).c(0.0, -0.22, 0.24, -0.20, 0.22, 0.0)]


@low(0x1CD6)
def t6(k): return [k.pen(-0.16, 0.0).l(-0.16, -0.16).l(0.20, -0.16)]


@low(0x1CD7)
def t7(k): return [k.pen(-0.08, 0.0).c(-0.24, 0.0, -0.24, -0.18, -0.08, -0.18).l(0.22, -0.18)]


@low(0x1CD8)
def t8(k): return cups_below(k, 0, 1, 0)


@low(0x1CD9)
def t9(k): return [k.pen(-0.18, -0.20).l(0, 0).l(0.18, -0.20)]


@low(0x1CDC)
def tdc(k): return [k.pen(0, 0).l(0, -0.22)]


for _u in (0x1CDD, 0x1CDE, 0x1CDF):
    low(_u)(lambda k, n=_u - 0x1CDC: dots(k, n))


@low(0x1CED)
def ted(k): return [k.pen(-0.12, 0).l(0.14, -0.20)]


# Tones that go through the letter or the visarga beside it: they stand on the stem's x, at their own height
def through(u):
    def deco(fn): ATTACHED.add(f"uni{u:04X}"); return mark(u, "top")(fn)
    return deco


@through(0x1CD4)
def t4(k): return [k.pen(-0.06, 0.46).l(0.44, 0.46)]


@through(0x1CE2)
def te2(k): return [k.pen(-0.02, 0.50).l(0.38, 0.50)]


def hooked(k, x, y, sx, sy):
    """A small hook. sx 1: open to the left; sy 1: its slanting end up."""
    s = k.pen(x - 0.10 * sx, y + 0.18 * sy).l(x + 0.02 * sx, y + 0.09 * sy).c(x + 0.13 * sx, y, x + 0.06 * sx, y - 0.10 * sy, x - 0.06 * sx, y - 0.10 * sy); return s.l(x - 0.16 * sx, y - 0.10 * sy)


for _u, _sx, _sy in ((0x1CE3, 1, 1), (0x1CE4, -1, 1), (0x1CE5, -1, -1), (0x1CE6, 1, -1)):
    through(_u)(lambda k, a=_sx, b=_sy: [hooked(k, 0.34, 0.76 if b > 0 else 0.18, a, b)])


@through(0x1CE7)
def te7(k): return [k.pen(0.62, 1.16).c(0.46, 1.36, 0.28, 1.16, 0.42, 1.0).c(0.56, 0.86, 0.48, 0.68, 0.32, 0.68).l(0.24, 0.68)]


@through(0x1CE8)
def te8(k): return [k.pen(0.60, 0.26).l(0.40, 0.26).c(0.26, 0.26, 0.26, 0.10, 0.38, 0.03).c(0.54, -0.06, 0.52, -0.28, 0.34, -0.26).c(0.26, -0.25, 0.23, -0.20, 0.22, -0.14)]


@alone(0x1CE1)
def te1(k): return [k.pen(0.44, 1.22).c(0.34, 1.34, 0.18, 1.32, 0.20, 1.08).l(0.26, 0.10).c(0.27, -0.10, 0.16, -0.18, 0.0, -0.15)]


@alone(0x1CF7)
def tf7(k): return [k.pen(0.42, 1.16).c(0.26, 1.24, 0.18, 1.16, 0.15, 0.96).l(0.0, 0.0)]


# ---------------------------------------------------------------- Vedic nasal signs
def rim(k, x, side, inside):
    """One curled rim at x. side -1: the left one."""
    d = -side if inside else side
    return k.pen(x + 0.16 * d, 0.65).c(x + 0.18 * d, 0.77, x + 0.15 * d, 0.92, x + 0.02 * d, 0.92)


def vessel(k, left, right, extra=()):
    w = 0.62; L = rim(k, 0.0, -1, left); R = rim(k, w, 1, right)
    L.c(-0.13 if left else 0.13, 0.92, -0.08 if left else 0.08, 0.60, 0.0, 0.42).c(0.02, 0.10, 0.12, 0, w / 2, 0)
    R.c(w + 0.13 if right else w - 0.13, 0.92, w + 0.08 if right else w - 0.08, 0.60, w, 0.42).c(w - 0.02, 0.10, w - 0.12, 0, w / 2, 0)
    return [L, R, *extra]


@alone(0x1CE9)
def tne9(k): return vessel(k, True, True)


@alone(0x1CEA)
def tnea(k): return vessel(k, False, False)


@alone(0x1CEB)
def tneb(k): return vessel(k, False, True)


@alone(0x1CEC)
def tnec(k): return vessel(k, False, True, [k.off(0.60, 0.33, 0.76, 0.40).c(0.76, 0.42, 0.90, 0.22, 0.82, 0.0)])


@alone(0x1CFA)
def tnfa(k):
    st = vessel(k, True, True); return moved(st, 0.80, 0.46, 0, k.h * 0.54, 0.78) + moved(st, 0.80, 0.46, 0, -k.h * 0.02, 0.78)


def epsilon(k, y0=0.0, y1=0.96):
    m = (y0 + y1) / 2 + 0.03; return [k.pen(0.36, y1 - 0.03).c(0.14, y1 + 0.04, 0.02, y1 - 0.08, 0.02, y1 - 0.20).c(0.02, m + 0.04, 0.12, m, 0.28, m), k.pen(0.28, m).c(0.10, m, 0.0, m - 0.08, 0.0, m - 0.22).c(0.0, y0 + 0.02, 0.16, y0 - 0.02, 0.34, y0 + 0.02)]


@alone(0x1CEE)
def tnee(k): a, b = epsilon(k); return [a, b.c(0.42, 0.04, 0.44, 0.12, 0.40, 0.18), k.spot(0.52, 0.54, 0.9)]


@alone(0x1CEF)
def tnef(k): a, b = epsilon(k, 0.06); return [a, k.pen(0.28, 0.54).c(0.10, 0.54, 0.0, 0.42, 0.12, 0.34).c(0.20, 0.28, 0.34, 0.32, 0.36, 0.20).c(0.38, 0.04, 0.14, -0.04, 0.04, 0.06), k.spot(0.50, 0.66, 0.9)]


@alone(0x1CF0)
def tnf0(k): return [k.pen(0.42, 0.90).c(0.30, 0.96, 0.12, 0.90, 0.14, 0.76).c(0.16, 0.60, 0.50, 0.50, 0.50, 0.24).c(0.50, 0.08, 0.40, 0, 0.26, 0).c(0.12, 0, 0.0, 0.08, 0.0, 0.24).c(0.0, 0.40, 0.14, 0.48, 0.28, 0.50), k.spot(0.46, 0.68, 0.9)]


@alone(0x1CF1)
def tnf1(k): return [k.pen(0.34, 0.98).c(0.18, 0.84, 0.02, 0.62, 0.16, 0.54).c(0.28, 0.46, 0.38, 0.52, 0.46, 0.42).c(0.52, 0.32, 0.34, 0.12, 0.22, -0.02), k.spot(0.42, 0.72, 0.84), k.spot(0.08, 0.24, 0.84)]


@alone(0x1CF2)
def tnf2(k): return [k.pen(-0.21, 0.80).c(-0.16, 0.46, 0.16, 0.46, 0.21, 0.80), k.pen(-0.21, 0.06).c(-0.16, 0.40, 0.16, 0.40, 0.21, 0.06)]


@alone(0x1CF3)
def tnf3(k): return [k.pen(0.0, 0.70).c(0.27, 0.62, 0.27, 0.20, 0.0, 0.12), k.pen(0.62, 0.70).c(0.35, 0.62, 0.35, 0.20, 0.62, 0.12)]


@alone(0x1CF5)
def tnf5(k): return [k.pen(0.0, 0.74).l(0.42, 0.06), k.pen(0.42, 0.74).l(0.0, 0.06)]


@alone(0x1CF6)
def tnf6(k): return [k.pen(0.0, 0.56).c(-0.03, 0.22, 0.28, 0.20, 0.28, 0.46).c(0.28, 0.20, 0.59, 0.22, 0.56, 0.56)]


# ---------------------------------------------------------------- head marks of old manuscripts, and one new letter
def corner(k): return k.pen(0, 1).l(0, 0.40).c(0, 0.14, 0.10, 0.04, 0.24, -0.02).l(0.44, -0.10)


def kick(k, x, y=0.70, y0=0.18): return k.pen(x, y).l(x, y0 + 0.02).c(x, y0 - 0.12, x + 0.03, y0 - 0.20, x + 0.13, y0 - 0.28)
def bucket(k, x0, x1, y=0.05): m = (x0 + x1) / 2; return k.pen(x0, 1).l(x0, 0.32).c(x0, 0.12, x0 + (m - x0) * 0.4, y, m, y).c(x1 - (x1 - m) * 0.4, y, x1, 0.12, x1, 0.30)


@alone(0x11B00)
def h0(k): return [corner(k), k.pen(0.48, 1).l(0.48, 0.50).c(0.48, 0.34, 0.42, 0.27, 0.30, 0.22)]


@alone(0x11B01)
def h1(k): return h0(k) + [k.pen(0, 1).l(0.48, 1)]


@alone(0x11B02)
def h2(k): return [bucket(k, 0, 0.46), kick(k, 0.46), k.pen(0, 1).l(0.54, 1)]


@alone(0x11B03)
def h3(k): return h2(k) + [hook_top(k, 0.44)]


@alone(0x11B04)
def h4(k): return [bucket(k, 0, 0.38).l(0.38, 0.68).l(0.74, 0.68), kick(k, 0.74, 0.68), k.pen(0, 1).l(0.76, 1)]


@alone(0x11B05)
def h5(k): return h4(k) + [hook_top(k, 0.66)]


@alone(0x11B06)
def h6(k): return [bucket(k, 0, 0.44), kick(k, 0.44, 1)]


@alone(0x11B07)
def h7(k): return [corner(k), k.pen(0, 1).l(0.34, 1), bucket(k, 0.34, 0.74, 0.30).l(0.74, 1)]


@alone(0x11B08)
def h8(k): return [bucket(k, 0, 0.36, 0.30).l(0.36, 1).l(0.76, 1), kick(k, 0.76, 1)]


@alone(0x11B09)
def h9(k): return [bucket(k, 0, 0.46).l(0.46, 1).l(0, 1)]


@letter(0x11B0A)
def other_ddda(k):
    """The other form of the imploded dda. Drawn from its name alone: dda, with the bar of its sister 097E as a hook at the foot."""
    st, at = parts(LETTERS, "uni0921", k); return st + [k.pen(0.09, -0.16).l(0.50, -0.16).c(0.60, -0.16, 0.62, -0.22, 0.62, -0.32)], dict(at, by=-0.2)
