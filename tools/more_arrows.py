"""Supplemental Arrows A, B and C, the arrows of Miscellaneous Symbols and Arrows, and the dingbat arrows (batch 2).

Line arrows are strokes and follow the weight. Block arrows are solid shapes (solid.py) with one outline for all weights.
Everything is drawn pointing right around (0, 0) and then turned. Imported in glyphs.py after more_maths.py.
"""
import math
import extras
from accents import _bounds, _shift
from glyphs import S, Dot, clear, pr, mirror_x
from more_letters import B, SHARE, rev
from more_maths import AP, EQ, GT, LT, PL, SB, TL, g_, pile
from more_symbols import CAP, LEN, _arc_arrow, _double, _hooked, _white, _x, add, arrows, gap, gapb, head, mk, place, r_, rot, shaft, tick, tl
from skeleton import Fill
from solid import Area, disc, frozen, ink, poly as area, rect, soft
from symbols import arc, ax, circle, poly

R, U, L, D = 0, 90, 180, -90
LURD = (L, U, R, D)
DIAG = (135, 45, -45, -135)
hw = lambda P: P.nw * LEN / 2                                          # half the length of a normal arrow


def fam(base, fn, dirs=LURD, **kw):
    """Consecutive code points: left, up, right, down (and the diagonals)."""
    arrows({a: base + i for i, a in enumerate(dirs)}, fn, **kw)


def back(x):
    """Heads or tails turned to point left."""
    return rot(x, 180)


two = lambda P: head(P) + head(P, 1 - max(0.42, gapb(P) * 1.35 / hw(P)))
tail = lambda P: [S(-hw(P), s * P.nw * 0.22).L(-hw(P) * 0.62, 0) for s in (1, -1)]
tick2 = lambda P, x: [tick(P, x + s * gapb(P) / (2 * hw(P))) for s in (1, -1)]
line = lambda P: [shaft(P)]
tailed = lambda P: [shaft(P, -0.62)] + tail(P)
B_ = dict(busy=True)

# ================================================================ Supplemental Arrows-A
def _multi(P, n):
    """n shafts under one wide head."""
    d = g_(P); h = P.nw * 0.62; w = d * (n - 1) / 2 + d * 0.9
    st = []
    for i in range(n):
        y = (i - (n - 1) / 2) * d
        st.append(S(-h, y).L(h - abs(y) * 0.80 - P.w * 0.6, y))
    return st + [S(h - w * 0.80, w).L(h, 0).L(h - w * 0.80, -w)]


arrows({U: 0x27F0, D: 0x27F1}, lambda P: _multi(P, 4), busy=True); arrows({L: 0x2B45, R: 0x2B46}, lambda P: _multi(P, 4), busy=True)
arrows({U: 0x290A, D: 0x290B}, lambda P: _multi(P, 3), busy=True)
add(0x27F2, lambda P: place(P, _arc_arrow(P, -140, 160, P.nw * 0.55, 0, 1)), cap=CAP); add(0x27F3, lambda P: place(P, _arc_arrow(P, -40, -340, P.nw * 0.55, 0, -1)), cap=CAP)
_circled_plus = lambda P: (lambda r, a: [circle(0, 0, r), S(0, r).L(0, -r), shaft(P, -a, a)] + head(P, a))(P.nw * 0.30, 1.35)
arrows({R: 0x27F4, L: 0x2B32}, _circled_plus)
K = 1.55                                                               # long arrows
lng = lambda P: [shaft(P, -K, K)]
arrows({L: 0x27F5}, lambda P: lng(P) + head(P, K)); arrows({R: 0x27F7}, lambda P: lng(P) + head(P, K) + back(head(P, K)))
arrows({R: 0x27FC, L: 0x27FB}, lambda P: lng(P) + head(P, K) + [tick(P, -K)])


def _dbl(P, k=1.0, two_=False, bar=False):
    d = max(P.xh * 0.13, gap(P) * 0.52); h = hw(P) * k; w = d * 2.7
    q = min(w * 0.86, h - P.w * 0.2)
    st = [S((-h + d * 0.86 + P.w * 0.5) if two_ else -h, y).L(h - d * 0.86 - P.w * 0.5, y) for y in (d, -d)] + [S(h - q, w).L(h, 0).L(h - q, -w)]
    if two_:
        st.append(S(-h + q, w).L(-h, 0).L(-h + q, -w))
    if bar:
        st.append(S(-h, w * 0.9).L(-h, -w * 0.9))
    return st


arrows({R: 0x27F9, L: 0x27F8}, lambda P: _dbl(P, K), busy=True); arrows({R: 0x27FA}, lambda P: _dbl(P, K, True), busy=True); arrows({R: 0x27FE, L: 0x27FD}, lambda P: _dbl(P, K, False, True), busy=True)


def _squig(P, n=3, k=K):
    h = hw(P) * k; q = P.nw * 0.13; e = h * 0.45; w = (h + e) / (2 * n + 0.5); s = S(-h, 0); x = -h + w / 2; up = 1
    for i in range(2 * n):
        s.L(x, up * q); x += w; up = -up
    return [s.L(e, 0).L(h, 0)] + head(P, k)


arrows({R: 0x27FF, L: 0x2B33}, _squig)


def _long(P, n, tail_=True):
    """Two heads, a tail and n ticks on a longer shaft."""
    k = 1.42; h = hw(P) * k; e = gapb(P); q = P.nw * 0.24
    st = head(P, k, 0.30) + head(P, k - e * 1.35 / hw(P), 0.30)
    if tail_:
        st += [S(-h, s * P.nw * 0.20).L(-h + q, 0) for s in (1, -1)]
    c = -h + q + (h - e * 1.35 - P.nw * 0.24 + h - q) * 0.44 - e * 0.1
    return st + [S(-h + (q if tail_ else 0), 0).L(h, 0)] + [S(c + (i - (n - 1) / 2) * e, P.nw * 0.24).L(c + (i - (n - 1) / 2) * e, -P.nw * 0.24) for i in range(n)]


# ================================================================ Supplemental Arrows-B
arrows({R: 0x2900, L: 0x2B34}, lambda P: _long(P, 1, False), **B_); arrows({R: 0x2901, L: 0x2B35}, lambda P: _long(P, 2, False), **B_)
_dblt = lambda P, x=-0.12: S(hw(P) * x, P.nw * 0.34).L(hw(P) * x, -P.nw * 0.34)
arrows({R: 0x2903, L: 0x2902}, lambda P: _dbl(P) + [_dblt(P)], **B_); arrows({R: 0x2904}, lambda P: _dbl(P, 1.1, True) + [_dblt(P, 0)], **B_); arrows({R: 0x2907, L: 0x2906}, lambda P: _dbl(P, 1.0, False, True), **B_)
arrows({R: 0x2905, L: 0x2B36}, lambda P: line(P) + two(P) + [tick(P, -1)], **B_); arrows({U: 0x2909, D: 0x2908}, lambda P: line(P) + head(P) + [tick(P, -0.2)])


def _dash(P, n, k=1.15, dots=False):
    """Broken shaft of n pieces; the last one carries the head."""
    h = hw(P) * k
    if dots:
        r = min(pr(P) * 0.62, 38); d = 2 * r + clear(P) * 0.9; m = 4
        x0 = h - P.nw * 0.30
        return [Dot(x0 - d * (i + 1), 0, r) for i in range(m)] + [S(x0, 0).L(h, 0)] + head(P, k)
    e = min(P.W, 80) + clear(P); u = (2 * h - e * (n - 1)) / (n + 0.25)
    out, x = [], -h
    for i in range(n):
        w = u * 1.25 if i == n - 1 else u
        out.append(S(x, 0).L(x + w, 0)); x += w + e
    return out


arrows({R: 0x290D, L: 0x290C}, lambda P: _dash(P, 2) + head(P, 1.15), **B_); arrows({R: 0x290F, L: 0x290E}, lambda P: _dash(P, 3) + head(P, 1.15), **B_)
arrows({R: 0x2910, L: 0x2B37}, lambda P: _dash(P, 3, 1.3) + head(P, 1.3) + head(P, 1.3 - max(0.42, gapb(P) * 1.35 / hw(P))), **B_); arrows({R: 0x2911, L: 0x2B38}, lambda P: _dash(P, 0, 1.15, True), **B_)
arrows({U: 0x2912, D: 0x2913}, lambda P: line(P) + [tick(P, 1, 0.30)] + head(P))
arrows({R: 0x2914, L: 0x2B39}, lambda P: tailed(P) + head(P) + [tick(P, 0)], **B_); arrows({R: 0x2915, L: 0x2B3A}, lambda P: tailed(P) + head(P) + tick2(P, 0), **B_)
arrows({R: 0x2916, L: 0x2B3B}, lambda P: _long(P, 0), **B_)
arrows({R: 0x2917, L: 0x2B3C}, lambda P: _long(P, 1), **B_); arrows({R: 0x2918, L: 0x2B3D}, lambda P: _long(P, 2), **B_)
arrows({R: 0x291A, L: 0x2919}, tailed); arrows({R: 0x291C, L: 0x291B}, lambda P: tailed(P) + _shift(tail(P), gapb(P) * 1.3), **B_)


def _to_diamond(P, bar=False):
    q = P.nw * 0.15 + P.w * 0.3; h = hw(P) * 1.1
    st = [Fill([(h - q, 0), (h, q), (h + q, 0), (h, -q)])]
    x = h - q - P.W * 0.5 - clear(P) * 0.7
    return st + [S(-h, 0).L(x, 0)] + [S(x - P.nw * 0.22, s * P.nw * 0.20).L(x, 0) for s in (1, -1)] + ([S(-h, P.nw * 0.24).L(-h, -P.nw * 0.24)] if bar else [])


arrows({R: 0x291E, L: 0x291D}, _to_diamond, **B_); arrows({R: 0x2920, L: 0x291F}, lambda P: _to_diamond(P, True), **B_)
arrows({45: 0x2924, -135: 0x2926}, _hooked); add(0x2923, lambda P: rev(place(P, _hooked(P), 45)), cap=CAP); add(0x2925, lambda P: rev(place(P, _hooked(P), -135)), cap=CAP)


def _cross(P, a, b, joined=False):
    """Two diagonals. a passes over b; each is (angle, has a head)."""
    h = P.nw * 0.74; e = P.W * 1.15 + clear(P) * 0.9; out = []
    for i, (ang, hd) in enumerate((a, b)):
        st = [S(-h, 0).L(h, 0)] if (i == 0 or joined) else [S(-h, 0).L(-e, 0), S(e, 0).L(h, 0)]
        if hd:
            st += [S(h - P.nw * 0.24, s * P.nw * 0.20).L(h, 0) for s in (1, -1)]
        out += rot(st, ang)
    return place(P, out)


NW, NE, SE, SW = (135, 1), (45, 1), (-45, 1), (-135, 1); RISE, FALL = (45, 0), (-45, 0)
for _i, _p in enumerate([(NW, NE), (NE, SE), (SE, SW), (SW, NW)]):
    add(0x2927 + _i, lambda P, p=_p: _cross(P, *p, joined=True), **B_)
for _i, _p in enumerate([(RISE, FALL), (FALL, RISE), (SE, NE), (NE, SE), (FALL, NE), (RISE, SE), (NE, NW), (NW, NE)]):
    add(0x292B + _i, lambda P, p=_p: _cross(P, *p), **B_)
_wavy = lambda P: (lambda h, q: [S(-h, 0).C(-h * 0.86, q, -h * 0.60, q * 1.5, -h * 0.34, q * 0.55).C(-h * 0.16, -q * 0.10, 0, 0, h * 0.2, 0).L(h, 0)] + head(P, 1.1))(hw(P) * 1.1, P.nw * 0.22)
arrows({R: 0x2933, L: 0x2B3F}, _wavy)


def _bend(P):
    """Right along the bottom, then curving up."""
    a = P.nw * 0.55; q = P.nw * 0.30
    return [S(-a, -a * 0.55).L(a * 0.15, -a * 0.55).C(a * 0.52, -a * 0.55, a * 0.70, -a * 0.35, a * 0.70, 0).L(a * 0.70, a * 0.95), S(a * 0.70 - q * 0.64, a * 0.95 - q * 0.77).L(a * 0.70, a * 0.95).L(a * 0.70 + q * 0.64, a * 0.95 - q * 0.77)]


_flipv = lambda st: mirror_x(rot(st, 180), 0)
add(0x2934, lambda P: place(P, _bend(P)), cap=CAP); add(0x2935, lambda P: place(P, _flipv(_bend(P))), cap=CAP)
add(0x2936, lambda P: place(P, rot(_flipv(_bend(P)), -90)), cap=CAP); add(0x2937, lambda P: place(P, mirror_x(rot(_flipv(_bend(P)), -90), 0)), cap=CAP)
for _uv, (_a, _b, _t) in {0x2938: (62, -62, -1), 0x2939: (118, 242, 1), 0x293A: (28, 152, 1), 0x293B: (208, 332, 1), 0x293E: (60, -140, -1), 0x293F: (120, 320, 1), 0x2940: (90, 450, 1), 0x2941: (90, -270, -1)}.items():
    add(_uv, lambda P, a=_a, b=_b, t=_t: place(P, _arc_arrow(P, a, b, P.nw * (0.72 if abs(b - a) < 130 else 0.52), 0, t)), cap=CAP)
_minus = lambda P, y: [S(-P.nw * 0.17, y).L(P.nw * 0.17, y)]
add(0x293C, lambda P: place(P, _arc_arrow(P, 155, 25, P.nw * 0.72, 0, -1) + _minus(P, P.nw * 0.20)), cap=CAP); add(0x293D, lambda P: place(P, _arc_arrow(P, 25, 155, P.nw * 0.72, 0, 1) + _minus(P, P.nw * 0.20) + [S(0, P.nw * 0.37).L(0, P.nw * 0.03)]), cap=CAP)

SMALL_HEAD = 0.24
ar = lambda P, k=1.0: [shaft(P, -k, k)] + head(P, k, SMALL_HEAD)      # row-sized arrows
al = lambda P, k=1.0: back(ar(P, k))
SPL = lambda P: PL(P, 0.55)
_short = lambda fn, s: (lambda P: _shift(fn(P, 0.62), s * hw(P) * 0.38))


def rows(uv, *r, w=0.92, **kw):
    mk(uv, pile(*r, **kw), busy=True, w=w)


rows(0x2942, ar, _short(al, -1)); rows(0x2943, al, _short(ar, 1)); rows(0x2944, _short(ar, 1), al)
rows(0x2945, ar, SPL); rows(0x2946, al, SPL)
_thru = lambda P: [shaft(P, -1.35, 1.35)] + head(P, 1.35) + _shift(_x(P.nw * 0.19), -P.nw * 0.22)
arrows({R: 0x2947, L: 0x2B3E}, _thru); arrows({R: 0x2948}, lambda P: [shaft(P, -1.35, 1.35), circle(0, 0, P.nw * 0.21)] + head(P, 1.35) + back(head(P, 1.35)))
arrows({L: 0x2B30}, lambda P: [shaft(P, -1.1, 1.1), circle(-P.nw * 0.16, 0, P.nw * 0.21)] + head(P, 1.1))
arrows({U: 0x2949}, lambda P: (lambda q: [circle(-hw(P) - q * 0.6, 0, q), S(-hw(P) + q * 0.4, 0).L(hw(P), 0)] + two(P))(P.nw * 0.16), **B_)
hp = lambda P, side, k=1.0, z=0.34: [shaft(P, -k, k)] + head(P, k, z, side=side)     # harpoon; side 1: barb above
mir = lambda st: mirror_x(st, 0)
_hlr = lambda P, a, b: hp(P, b) + mir(head(P, 1.0, 0.34, 0, a))        # a: barb of the left tip, b: of the right one
add(0x294A, lambda P: place(P, _hlr(P, 1, -1)), cap=CAP); add(0x294B, lambda P: place(P, _hlr(P, -1, 1)), cap=CAP); add(0x294E, lambda P: place(P, _hlr(P, 1, 1)), cap=CAP); add(0x2950, lambda P: place(P, _hlr(P, -1, -1)), cap=CAP)
for _uv, (_u, _d) in {0x294C: (-1, 1), 0x294D: (1, -1), 0x294F: (-1, -1), 0x2951: (1, 1)}.items():     # turned: above becomes left
    add(_uv, lambda P, u=_u, d=_d: place(P, rot(_hlr(P, d, u), 90)), cap=CAP)
for _i, (_dir, _s) in enumerate([("L", 1), ("R", 1), ("U", -1), ("D", 1), ("L", -1), ("R", -1), ("U", 1), ("D", -1)]):
    for _b0, _x0 in ((0x2952, 1), (0x295A, -1)):
        def _f(P, d=_dir, s=_s, x=_x0):
            st = hp(P, s) + [tick(P, x, 0.28)]
            return place(P, mir(st) if d == "L" else st if d == "R" else rot(st, 90 if d == "U" else -90))
        add(_b0 + _i, _f, cap=CAP)
_sep = lambda P: max(P.xh * 0.17, g_(P) * 0.62)


def _pair(P, a, b, up=False):
    """Two harpoons one above the other: each (points right, barb above). up: turned, side by side."""
    st = []
    for (r, s), y in ((a, _sep(P)), (b, -_sep(P))):
        h_ = hp(P, s, 1.0, 0.28)
        st += _shift(h_ if r else mir(h_), 0, y)
    return place(P, rot(st, 90) if up else st)


for _uv, _a, _b, _up in [(0x2962, (0, 1), (0, -1), 0), (0x2963, (1, 1), (1, -1), 1), (0x2964, (1, 1), (1, -1), 0), (0x2965, (0, 1), (0, -1), 1), (0x2966, (0, 1), (1, 1), 0), (0x2967, (0, -1), (1, -1), 0),
                          (0x2968, (1, 1), (0, 1), 0), (0x2969, (1, -1), (0, -1), 0), (0x296E, (1, 1), (0, -1), 1), (0x296F, (0, 1), (1, -1), 1)]:
    add(_uv, lambda P, a=_a, b=_b, u=_up: _pair(P, a, b, u), busy=True)
for _uv, _r, _s in ((0x296A, 0, 1), (0x296B, 0, -1), (0x296C, 1, 1), (0x296D, 1, -1)):
    add(_uv, lambda P, r=_r, s=_s: place(P, (lambda h_: _shift(h_ if r else mir(h_), 0, s * g_(P) / 2) + [shaft(P, -1, 1, -s * g_(P) / 2)])(hp(P, s, 1.0, 0.28))), busy=True)
arrows({R: 0x2970}, lambda P: (lambda h, d: [S(-h, d).L(h - d * 1.5, d).C(h, d, h, -d, h - d * 1.5, -d).L(-h, -d)])(hw(P) * 1.05, g_(P) * 0.62), cap=CAP)
TS = lambda P: tl(P, 0, 1.0, True); APS = lambda P: tl(P, g_(P) * 0.62, 1.0, True) + tl(P, -g_(P) * 0.62, 1.0, True)
rows(0x2971, EQ, ar); rows(0x2B40, EQ, al); rows(0x2972, TL, ar); rows(0x2B41, TS, al); rows(0x2973, al, TL); rows(0x2974, ar, TL); rows(0x2975, ar, AP); rows(0x2B42, al, APS)
rows(0x2B47, TS, ar); rows(0x2B48, ar, APS); rows(0x2B49, TL, al); rows(0x2B4A, al, AP); rows(0x2B4B, al, TS); rows(0x2B4C, ar, TS)
rows(0x2976, LT, al); rows(0x2978, GT, ar); rows(0x2979, SB, ar); rows(0x297B, lambda P: SB(P, True), al)
_thr = lambda P, fn: [shaft(P, -1.1, 1.1)] + head(P, 1.1, 0.30) + fn(P)
arrows({R: 0x2B43, L: 0x2977}, lambda P: _thr(P, lambda P: [S(-hw(P) * 1.1, r_(P) * 0.95).L(hw(P) * 0.30, 0).L(-hw(P) * 1.1, -r_(P) * 0.95)]), **B_)
arrows({R: 0x2B44, L: 0x297A}, lambda P: _thr(P, lambda P: (lambda q: [S(-hw(P) * 1.1, q).L(0, q).arc(0, 0, q, q, 90, -90).L(-hw(P) * 1.1, -q)])(g_(P) * 1.05)), **B_)
_fish = lambda P: (lambda q: [S(-P.nw * 0.36, 0).L(P.nw * 0.10, 0), S(P.nw * 0.36, q).C(P.nw * 0.10, q, P.nw * 0.30, 0, P.nw * 0.05, 0).C(P.nw * 0.30, 0, P.nw * 0.10, -q, P.nw * 0.36, -q)])(P.nw * 0.34)
arrows({R: 0x297C, L: 0x297D, D: 0x297F, U: 0x297E}, _fish)

# ================================================================ Miscellaneous Symbols and Arrows: arrows
arrows({45: 0x2B00, 135: 0x2B01, -45: 0x2B02, -135: 0x2B03}, _white)
arrows({R: 0x2B04}, lambda P: (lambda h, w, b, q: [poly([(-h, 0), (-h + q, w), (-h + q, b), (h - q, b), (h - q, w), (h, 0), (h - q, -w), (h - q, -b), (-h + q, -b), (-h + q, -w)])])(P.nw * 0.84, P.nw * 0.46, P.nw * 0.20, P.nw * 0.42), busy=True)


def _tip(P, up):
    """Shaft with a short leg at its end that carries the head."""
    a = hw(P); b = P.nw * 0.42; q = P.nw * 0.24
    st = [S(-a, b / 2).L(a, b / 2).L(a, -b / 2), S(a - q * 0.8, -b / 2 + q * 0.8).L(a, -b / 2).L(a + q * 0.8, -b / 2 + q * 0.8)]
    return _flipv(st) if up else st


add(0x2B0E, lambda P: place(P, _tip(P, 0)), cap=CAP); add(0x2B0F, lambda P: place(P, _tip(P, 1)), cap=CAP); add(0x2B10, lambda P: place(P, mir(_tip(P, 0))), cap=CAP); add(0x2B11, lambda P: place(P, mir(_tip(P, 1))), cap=CAP)
add(0x2B31, lambda P: place(P, sum((_shift(back([shaft(P)] + head(P, k=0.22)), 0, i * max(P.xh * 0.34, g_(P) * 1.55)) for i in (1, 0, -1)), [])), busy=True)


# ---- arrows with a solid triangle head
def thead(P, x, s=1.0):
    """Solid head with its tip at x."""
    w = P.nw * 0.20 * s + P.W * 0.28; l = w * 1.75
    return Fill([(x, 0), (x - l, w), (x - l, -w)]), l


def tarrow(P, k=1.15, both_=False, s=1.0, a=None):
    h = hw(P) * k; f, l = thead(P, h, s)
    st = [S((-h + l * 0.8) if both_ else -h if a is None else a, 0).L(h - l * 0.8, 0), f]
    return st + (back([thead(P, h, s)[0]]) if both_ else [])


fam(0x2B60, tarrow); arrows({R: 0x2B64, U: 0x2B65}, lambda P: tarrow(P, 1.25, True)); fam(0x2B66, tarrow, DIAG)


def _tdash(P, k=1.25):
    h = hw(P) * k; f, l = thead(P, h); e = min(P.W, 96) + clear(P) * 0.9; x1_ = h - l; n = 3; u = (x1_ + h - e * n) / n
    u = max(u, P.nw * 0.04)
    return [S(-h + i * (u + e), 0).L(-h + i * (u + e) + u, 0) for i in range(n)] + [f]


fam(0x2B6A, _tdash)
def _circ(P, t0, t1, turn_, r=0.52):
    """Arc with a solid head."""
    rr = P.nw * r; a = math.radians(t1); w = P.nw * 0.17 + P.W * 0.28; l = w * 1.6
    x, y = rr * math.cos(a), rr * math.sin(a); d = a + turn_ * math.pi / 2 + turn_ * 0.30
    ux, uy = math.cos(d), math.sin(d)
    return [arc(0, 0, rr, rr, t0, t1), Fill([(x + ux * l * 0.8, y + uy * l * 0.8), (x - ux * l * 0.2 - uy * w, y - uy * l * 0.2 + ux * w), (x - ux * l * 0.2 + uy * w, y - uy * l * 0.2 - ux * w)])]


add(0x2B6E, lambda P: place(P, _circ(P, 130, -190, -1)), cap=CAP); add(0x2B6F, lambda P: place(P, _circ(P, 50, 370, 1)), cap=CAP)
_tb = lambda P, k=1.05: tarrow(P, k) + [(lambda x: S(x, P.nw * 0.30).L(x, -P.nw * 0.30))(hw(P) * k + min(P.W, 96) * 0.5 + clear(P) * 0.8)]
fam(0x2B70, _tb); fam(0x2B76, _tb, DIAG); fam(0x2B7A, lambda P: tarrow(P, 1.2) + tick2(P, -0.30), busy=True)
_ts = lambda P, k=1.1: tarrow(P, k, s=0.72)
_tw = lambda P: max(P.xh * 0.20, P.nw * 0.20 * 0.72 + P.W * 0.45 + clear(P) * 0.55)
_tp = lambda a, b: (lambda P: (lambda d: _shift(a(P), 0, d) + _shift(b(P), 0, -d))(_tw(P)))
_tsl = lambda P: back(_ts(P))
_tab = lambda P: _ts(P, 0.95) + [(lambda x: S(x, P.nw * 0.17).L(x, -P.nw * 0.17))(hw(P) * 0.95 + min(P.W, 80) * 0.5 + clear(P) * 0.7)]
add(0x2B7E, lambda P: place(P, _tp(lambda Q: back(_tab(Q)), _tab)(P)), busy=True); add(0x2B7F, lambda P: place(P, rot(_tp(lambda Q: back(_tab(Q)), _tab)(P), 90)), busy=True)
add(0x2B80, lambda P: place(P, _tp(_tsl, _ts)(P)), busy=True); add(0x2B82, lambda P: place(P, _tp(_ts, _tsl)(P)), busy=True); add(0x2B81, lambda P: place(P, rot(_tp(_ts, _tsl)(P), 90)), busy=True); add(0x2B83, lambda P: place(P, rot(_tp(_tsl, _ts)(P), 90)), busy=True)
fam(0x2B84, _tp(_ts, _ts), busy=True)


def _ushape(P):
    """In from the right along the bottom, round, and back out to the right on top; the head at the top."""
    r = P.nw * 0.36; a = P.nw * 0.40; f, l = thead(P, 0, 0.8)
    return [S(a * 0.7, -r).L(-a * 0.2, -r).arc(-a * 0.2, 0, r, r, 270, 90).L(a * 0.55, r)] + _shift([f], a * 0.55 + l * 0.8, r)


# anticlockwise: the U opens to the left (right U), top, right and bottom
add(0x2B8C, lambda P: place(P, rot(_flipv(_ushape(P)), 180) if False else mir(_ushape(P))), cap=CAP); add(0x2B8D, lambda P: place(P, rot(mir(_ushape(P)), -90)), cap=CAP)
add(0x2B8E, lambda P: place(P, _flipv(_ushape(P))), cap=CAP); add(0x2B8F, lambda P: place(P, rot(mir(_ushape(P)), 90)), cap=CAP)


def _bent(P, k=1.0):
    """Down a short way, then a long run to the right with a solid head."""
    a = P.nw * 0.62; b = P.nw * 0.52 * k; f, l = thead(P, 0)
    return [S(-a, b).L(-a, 0).L(a - l * 0.6, 0)] + _shift([f], a + l * 0.2, 0)


add(0x2BA1, lambda P: place(P, _bent(P)), cap=CAP); add(0x2BA0, lambda P: place(P, mir(_bent(P))), cap=CAP); add(0x2BA3, lambda P: place(P, _flipv(_bent(P))), cap=CAP); add(0x2BA2, lambda P: place(P, rot(_bent(P), 180)), cap=CAP)
add(0x2BA4, lambda P: place(P, rot(_flipv(_bent(P)), 90) if False else mir(rot(_bent(P), 90))), cap=CAP) if False else None
_tall = lambda P: rot(_bent(P), 90)                                    # the short leg now runs left from the foot, the head is on top
add(0x2BA5, lambda P: place(P, _tall(P)), cap=CAP); add(0x2BA4, lambda P: place(P, mir(_tall(P))), cap=CAP); add(0x2BA7, lambda P: place(P, _flipv(_tall(P))), cap=CAP); add(0x2BA6, lambda P: place(P, rot(_tall(P), 180)), cap=CAP)
_ret = lambda P: _bent(P, 0.75)
add(0x2B91, lambda P: place(P, _ret(P) + [S(-P.nw * 0.62, P.nw * 0.39).L(-P.nw * 0.86, P.nw * 0.39)]), cap=CAP); add(0x2B90, lambda P: place(P, mir(_ret(P) + [S(-P.nw * 0.62, P.nw * 0.39).L(-P.nw * 0.86, P.nw * 0.39)])), cap=CAP)
_nl = lambda P: (lambda a, b, f: [S(a * 0.45, b).L(a, b).L(a, -b).L(-a + f[1] * 0.6, -b), S(-a, b).L(-a * 0.05, b)] + _shift(back([f[0]]), -a - f[1] * 0.2, -b))(P.nw * 0.66, P.nw * 0.24, thead(P, 0))
add(0x2B92, lambda P: place(P, _nl(P)), cap=CAP); add(0x2B93, lambda P: place(P, mir(_nl(P))), cap=CAP)
_corner4 = lambda P: (lambda a, f: [S(a * 0.05, a).L(-a * 0.62, a)] + _shift(back([f[0]]), -a * 0.62 - f[1] * 0.75, a) + [S(a, a * 0.05).L(a, a * 0.62)][:0])(P.nw * 0.55, thead(P, 0, 0.75))
add(0x2B94, lambda P: place(P, sum((rot(_corner4(P), i * 90) for i in range(4)), [])), busy=True)
fam(0x2BEC, lambda P: (lambda h, f: [S(-h, 0).L(h - f[1] * 1.8, 0), f[0]] + _shift([thead(P, h)[0]], -f[1] * 0.92))(hw(P) * 1.2, thead(P, hw(P) * 1.2)))
# ---- small bent arrows
_mini = lambda P, pts, k=0.22: (lambda s, a, q: [s] + [S(s.cur[0] - q * math.cos(a + t * 0.70), s.cur[1] - q * math.sin(a + t * 0.70)).L(*s.cur) for t in (1, -1)])(
    _poly_open(pts), math.atan2(pts[-1][1] - pts[-2][1], pts[-1][0] - pts[-2][0]), P.nw * k)


def _poly_open(pts):
    s = S(*pts[0])
    for q in pts[1:]:
        s.L(*q)
    return s


def bentline(uv, pts, k=0.30):
    add(uv, lambda P: place(P, _mini(P, [(x * P.nw, y * P.nw) for x, y in pts], k)), cap=CAP)


bentline(0x2B4E, [(-0.14, -0.40), (0.14, 0.40)]); bentline(0x2B4F, [(-0.14, 0.40), (0.14, -0.40)])
bentline(0x2B5C, [(-0.45, -0.55), (-0.05, -0.55), (0.22, 0.60)]); bentline(0x2B5D, [(-0.45, 0.55), (-0.05, 0.55), (0.22, -0.60)])
bentline(0x2B5E, [(-0.28, 0.60), (-0.10, -0.55), (0.42, -0.02)]); bentline(0x2B5F, [(-0.22, 0.36), (-0.08, -0.45), (0.36, -0.02)])


def _hookhead(P):
    a = P.nw; q = P.nw * 0.24
    s = S(-a * 0.35, -a * 0.60).L(-a * 0.06, a * 0.36).C(0, a * 0.62, a * 0.36, a * 0.60, a * 0.36, a * 0.30).L(a * 0.36, -a * 0.02)
    return [s, S(a * 0.36 - q * 0.75, -a * 0.02 + q * 0.75).L(a * 0.36, -a * 0.02).L(a * 0.36 + q * 0.75, -a * 0.02 + q * 0.75)]


def _hooktail(P):
    a = P.nw; q = P.nw * 0.30
    s = S(-a * 0.42, a * 0.10).L(-a * 0.42, a * 0.30).C(-a * 0.42, a * 0.60, -a * 0.06, a * 0.62, 0, a * 0.36).L(a * 0.28, -a * 0.60)
    return [s] + [S(a * 0.28 - q * math.cos(-1.29 + t * 0.7), -a * 0.60 - q * math.sin(-1.29 + t * 0.7)).L(a * 0.28, -a * 0.60) for t in (1, -1)]


add(0x2B5A, lambda P: place(P, _hookhead(P)), cap=CAP); add(0x2B5B, lambda P: place(P, _hooktail(P)), cap=CAP)
add(0x2B4D, lambda P: (lambda a, f: place(P, [S(a * 0.20, a * 1.05).L(-a * 0.42, a * 0.18).L(a * 0.42, a * 0.10).L(-a * 0.06, -a * 0.62)] + _shift(rot([f[0]], -122), -a * 0.06 - math.cos(math.radians(58)) * f[1] * 0.7, -a * 0.62 - math.sin(math.radians(58)) * f[1] * 0.7)))(P.nw * 0.62, thead(P, 0)), cap=CAP)
bentline(0x1F8B0, [(0.30, -0.55), (0.30, 0.15), (-0.20, 0.55)]); add(0x1F8B1, lambda P: (lambda a, q: place(P, [S(-a * 0.5, a * 0.6).L(a * 0.1, a * 0.6).C(a * 0.62, a * 0.6, a * 0.62, a * 0.05, a * 0.2, -a * 0.2).L(-a * 0.42, -a * 0.58)] + [S(-a * 0.42 + q * math.cos(0.55 + t * 0.7), -a * 0.58 + q * math.sin(0.55 + t * 0.7)).L(-a * 0.42, -a * 0.58) for t in (1, -1)]))(P.nw * 0.62, P.nw * 0.28), cap=CAP)
add(0x2BB9, lambda P: place(P, (lambda a: [poly([(-a, -a * 0.8), (a, -a * 0.8), (a, a * 0.8), (-a, a * 0.8)]), S(-a * 0.42, -a * 0.18).L(0, a * 0.26).L(a * 0.42, -a * 0.18)])(P.nw * 0.62)), "S", "S", cap=CAP)

# ================================================================ solid arrows, pointing right, about 640 long and centred on (0, 0)
YM = 292                                                               # the height arrows are centred on


def solid(uv, fn, deg=0, mirror=False):
    def f(Q):
        a = fn(Q)
        if mirror:
            a = a.mirror()
        if deg:
            a = a.rot(deg)
        b = a.box
        return a.move(-b[0], YM)
    add(uv, frozen(uv, f, YM), "O", "O")


def sfam(base, fn, dirs=LURD):
    for i, a in enumerate(dirs):
        solid(base + i, fn, a)


def block(sw, w, l, L_=640, notch=0.0, r=10, tail_=0.0):
    """Block arrow: shaft width sw, head width w and length l. notch: how far the back of the head is cut in. tail_: V cut in the tail."""
    def f(Q=None):
        h = L_ / 2; x = h - l
        pts = [(-h, sw / 2), (x + notch * (sw / w), sw / 2), (x, w / 2), (h, 0), (x, -w / 2), (x + notch * (sw / w), -sw / 2), (-h, -sw / 2)]
        if tail_:
            pts.append((-h + tail_, 0))
        return soft(pts, r) if r else area(pts)
    return f


def barb(w, k=0.40, L_=640):
    """Arrow made of thick lines: a wide open head."""
    def f(Q=None):
        h = L_ / 2 - w * 0.62; q = L_ * k
        return ink([S(-L_ / 2 + w / 2, 0).L(h, 0), S(h - q * 0.86, q * 0.86).L(h, 0).L(h - q * 0.86, -q * 0.86)], w)
    return f


D8 = LURD + DIAG
_std = block(124, 400, 290, 660)
for _uv, _a in {0x2B05: L, 0x2B06: U, 0x2B07: D, 0x2B08: 45, 0x2B09: 135, 0x2B0A: -45, 0x2B0B: -135, 0x2B95: R}.items():
    solid(_uv, _std, _a)
_dstd = lambda Q: (lambda a: a + a.mirror())(block(124, 400, 290, 480)(Q).move(150, 0))
solid(0x2B0C, _dstd); solid(0x2B0D, _dstd, 90)
for _i, _f in enumerate([block(40, 170, 160), block(64, 260, 210), block(92, 360, 270)]):
    sfam(0x1F800 + 4 * _i, _f)
for _i, _f in enumerate([block(40, 210, 182), block(56, 300, 260), block(104, 300, 260), block(104, 420, 364)]):
    sfam(0x1F810 + 4 * _i, _f)
for _i, _w in enumerate([36, 64, 104, 150, 200]):
    sfam(0x1F820 + 4 * _i, block(_w, 370, 240))
sfam(0x1F834, lambda Q: soft([(-320, 140), (170, 140), (320, 0), (170, -140), (-320, -140)], 10)); sfam(0x1F838, block(150, 330, 200, 370)); sfam(0x1F83C, block(150, 330, 200, 280)); sfam(0x1F840, block(240, 520, 300, 420)); sfam(0x1F844, block(260, 500, 290, 680))
SHARE.update({0x1F850: "arrowleft", 0x1F851: "arrowup", 0x1F852: "arrowright", 0x1F853: "arrowdown", 0x1F854: "uni2196", 0x1F855: "uni2197", 0x1F856: "uni2198", 0x1F857: "uni2199", 0x1F858: "arrowboth", 0x1F859: "arrowupdn"})
for _i, _w in enumerate([36, 66, 96, 124, 156]):
    sfam(0x1F860 + 8 * _i, barb(_w), D8)
sfam(0x1F890, lambda Q: soft([(-90, 110), (90, 0), (-90, -110)], 8))
sfam(0x1F894, lambda Q: (lambda t: t - t.shrink(40) + block(70, 190, 120, 260, r=6)(Q).move(-70, 0).outline(34))(soft([(-250, 290), (300, 0), (-250, -290)], 10)) if False else
     (lambda t: t.outline(44))(soft([(-250, 290), (300, 0), (-250, -290), (-110, 0)], 10)))
sfam(0x1F898, block(150, 420, 290, 640, r=0, tail_=90))
for _i, _w in enumerate([240, 160, 120, 80]):
    solid(0x1F89C + _i, lambda Q, w=_w: rect(-160, -w / 2, 160, w / 2))
for _i, _w in enumerate([240, 160]):
    solid(0x1F8AC + _i, lambda Q, w=_w: rect(-190, -w / 2, 190, w / 2).outline(46))
WH = block(170, 440, 270, 640)


def shaded(dx, dy, fn=WH, w=44):
    """Outlined arrow with a solid shadow on one side."""
    def f(Q=None):
        a = fn(Q); sh = a
        for i in (0.34, 0.67, 1.0):                                    # a swept shadow, not a detached copy
            sh = sh + a.move(dx * i, dy * i)
        return (sh - a) + a.outline(w)
    return f


for _uv, _dx, _dy, _m in ((0x1F8A0, 0, -46, 1), (0x1F8A1, 0, -46, 0), (0x1F8A2, 0, 46, 1), (0x1F8A3, 0, 46, 0), (0x1F8A4, 46, 0, 1), (0x1F8A5, 46, 0, 0), (0x1F8A6, -46, 0, 1), (0x1F8A7, -46, 0, 0),
                          (0x27A9, 46, 0, 0), (0x27AA, -46, 0, 0), (0x27AD, 50, -50, 0), (0x27AE, 50, 50, 0)):
    solid(_uv, shaded(_dx, _dy), 0, bool(_m))
_nt = block(170, 440, 270, 640, tail_=80)
solid(0x27AF, shaded(50, -50, _nt)); solid(0x27B1, shaded(50, 50, _nt))
_tilt = lambda k: (lambda Q: WH(Q).map(lambda x, y: (x + k * y, y * 0.72)))
for _uv, _k, _m in ((0x1F8A8, -0.45, 1), (0x1F8A9, -0.45, 0), (0x1F8AA, 0.45, 1), (0x1F8AB, 0.45, 0), (0x27AB, -0.45, 0), (0x27AC, 0.45, 0)):
    solid(_uv, shaded(0, -56, _tilt(_k)), 0, bool(_m))
_circw = lambda Q: disc(0, 0, 340) - block(150, 400, 240, 480)(Q).move(20, 0)
sfam(0x2B88, _circw); solid(0x27B2, _circw)
_dart = lambda Q=None: soft([(-290, 300), (320, 0), (-290, -300), (-110, 0)], 10)
_lit = lambda s: (lambda Q: (lambda a: a.outline(42) + (a & rect(-400, -400, 400, 0) if s < 0 else a & rect(-400, 0, 400, 400)))(_dart(Q)))
solid(0x2B98, lambda Q: _lit(-1)(Q), 0, True); solid(0x2B99, _lit(1), 90); solid(0x2B9A, _lit(-1)); solid(0x2B9B, _lit(-1), -90) if False else solid(0x2B9B, _lit(-1), -90)
sfam(0x2B9C, _dart)
solid(0x27A2, _lit(-1)); solid(0x27A3, _lit(1)); solid(0x27A4, _dart)


def _curved(Q=None):
    """Short sweep down from the upper left, then right."""
    s = S(-270, 250).C(-270, 60, -180, 0, 0, 0).L(110, 0)
    return ink([s], 96) - rect(-400, 225, 0, 400) + soft([(90, 170), (330, 0), (90, -170)], 10)


for _uv, _fn, _dg, _mi in ((0x2BA9, _curved, 0, 0), (0x2BA8, _curved, 0, 1), (0x27A5, _curved, 0, 0)):
    solid(_uv, _fn, _dg, bool(_mi))
_curvu = lambda Q=None: _curved().flip()
solid(0x2BAB, _curvu); solid(0x2BAA, _curvu, 0, True); solid(0x27A6, _curvu)
solid(0x2BAD, lambda Q: _curved().rot(90)); solid(0x2BAC, lambda Q: _curved().rot(90), 0, True); solid(0x2BAF, lambda Q: _curved().rot(90).flip()); solid(0x2BAE, lambda Q: _curved().rot(90).flip(), 0, True)


def _ribbon(Q=None):
    """Outlined ribbon: down from a notched end, then right to the head."""
    pts = [(-300, 330), (-225, 270), (-150, 330), (-150, 60), (70, 60), (70, 190), (320, -20), (70, -230), (70, -100), (-300, -100)]
    return soft(pts, 8).outline(46)


solid(0x2BB1, _ribbon); solid(0x2BB0, _ribbon, 0, True); solid(0x2BB3, lambda Q: _ribbon().flip()); solid(0x2BB2, lambda Q: _ribbon().flip(), 0, True)
solid(0x2BB5, lambda Q: _ribbon().rot(90)); solid(0x2BB4, lambda Q: _ribbon().rot(90), 0, True); solid(0x2BB7, lambda Q: _ribbon().rot(90).flip()); solid(0x2BB6, lambda Q: _ribbon().rot(90).flip(), 0, True)
solid(0x2BB8, lambda Q: block(210, 500, 270, 460)(Q).move(110, 0).outline(46) + rect(-330, -105, -200, 105).outline(46) + rect(-164, -170, -120, 170) - rect(-119, -58, -80, 58), 90)

# ================================================================ dingbat arrows
_sharp = lambda sw, L_=640: (lambda Q=None: soft([(-L_ / 2, sw * 0.30), (40, sw / 2), (0, 190), (L_ / 2, 0), (0, -190), (40, -sw / 2), (-L_ / 2, -sw * 0.30)], 6))
solid(0x2794, lambda Q: barb(84, 0.46)(Q)); solid(0x2798, _sharp(120), -45); solid(0x2799, _sharp(120)); solid(0x279A, _sharp(120), 45)
solid(0x279B, lambda Q: rect(-320, -20, 0, 20) + soft([(-70, 110), (330, 0), (-70, -110), (10, 0)], 6)); solid(0x279C, lambda Q: barb(118, 0.34)(Q))
solid(0x279D, block(56, 280, 240)); solid(0x279E, block(110, 380, 260))
_dsh = lambda sw, w, l: (lambda Q: sum((rect(-330 + i * 92, -sw / 2, -330 + i * 92 + 52, sw / 2) for i in range(3)), Area()) + block(sw, w, l, 380)(Q).move(140, 0))
solid(0x279F, _dsh(56, 280, 240)); solid(0x27A0, _dsh(110, 380, 260)); solid(0x27A7, block(230, 420, 240, 430)); solid(0x27A8, lambda Q: soft([(-320, 120), (40, 120), (0, 230), (330, 0), (0, -230), (40, -120), (-320, -120)], 8))


def _feather(w, white=False, heavy=False):
    def f(Q=None):
        a = ink([S(-300, 0).L(260, 0)], w) + (soft([(60, 170), (330, 0), (60, -170), (120, 0)], 8) if not white else ink([S(170, 130).L(300, 0).L(170, -130)], w))
        q = 130 if heavy else 105
        fl = area([(-330, q), (-150, q), (-60, 0), (-150, -q), (-330, -q), (-240, 0)])
        return a + (fl.outline(38) if white else fl)
    return f


solid(0x27B3, _feather(50, True))
for _i, _a in enumerate((-45, 0, 45)):
    solid(0x27B4 + _i, _feather(50), _a); solid(0x27B7 + _i, _feather(96, heavy=True), _a)
_tear = lambda x, y, d, l=150, r=52: (lambda a: (disc(x, y, r) + area([(x - r * math.sin(a), y + r * math.cos(a)), (x + l * math.cos(a), y + l * math.sin(a)), (x + r * math.sin(a), y - r * math.cos(a))])))(math.radians(d))
solid(0x27BA, lambda Q: ink([S(-300, 0).L(290, 0)], 56) + _tear(110, 150, -40, 270) + _tear(110, -150, 40, 270))
solid(0x27BB, lambda Q: disc(-270, 0, 74) + area([(-270, 74), (240, 20), (240, -20), (-270, -74)]) + _tear(110, 150, -40, 270) + _tear(110, -150, 40, 270))
_wedge = lambda s: (lambda Q: area([(-330, 90 * s), (60, 24 * s), (60, -24 * s), (-330, -90 * s), (-250, 0)]) + soft([(20, 110 * s + 50), (330, 0), (20, -110 * s - 50), (90, 0)], 8))
solid(0x27BC, _wedge(1)); solid(0x27BD, _wedge(1.7))
add(0x27BE, lambda P: place(P, (lambda h, d, w: [S(-h, d).L(h * 0.40, d), S(-h, -d).L(h * 0.40, -d), S(h * 0.10, w).L(h * 0.66, 0).L(h * 0.10, -w), S(h * 0.10 + gapb(P) * 1.35, w).L(h * 0.66 + gapb(P) * 1.35, 0).L(h * 0.10 + gapb(P) * 1.35, -w)])(P.nw * 0.66, g_(P) * 0.5, P.nw * 0.38)), busy=True)
