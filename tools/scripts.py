"""Greek and Cyrillic.

Letters that look the same as Latin ones (Α Β Ε … а е о р с у х) reuse the Latin skeleton and
share its spacing and kerning class. Lowercase Cyrillic mostly follows the capital at x-height
(small-capital construction), which is how humanist sans Cyrillic is normally built. Accented
forms (ά ё й ў …) are composed with the same marks as Latin.

Imported at the end of glyphs.py; registers into glyphs.G.
"""
import copy
import math
import unicodedata
import accents
from accents import name_of, _bounds, _shift, _make, ABOVE, BELOW
from symbols import xform
from glyphs import G, S, Dot, m, cm, _se, ring, mirror_x, rotate180, cap_bowl, arch, bowl_right, bowl_left, foot_tail, grow

ALIAS = set()


def alias(uv, latin):
    n = name_of(uv)
    G[n] = (uv, G[latin][1])
    accents.COMPOSITE[n] = latin
    accents.BELOW_ONLY.add(n)      # no extra accent air: it's the same letter shape
    ALIAS.add(n)


def new(uv, ls="S", rs="S"):
    def deco(fn):
        n = name_of(uv)
        G[n] = (uv, lambda P, fn=fn: (fn(P), ls, rs))
        accents.SPECIAL.add(n)
        return fn
    return deco


def latin(ch, P):
    return G[ch][1](P)[0]


def small(P, capw=None):
    """P for drawing a capital design at x-height (Cyrillic lowercase, Greek small capitals)."""
    p2 = copy.copy(P); p2.cap = P.xh; p2.capw = capw or P.nw * 1.0
    return p2


def arc(cx, cy, rx, ry, t0, t1, n=2.0):
    s = S(*_se(cx, cy, rx, ry, math.radians(t0), n))
    s.arc(cx, cy, rx, ry, t0, t1, n, join=False)
    return s


def desc_tail(P, x, top=None):
    """Short descender spur at x (Ц Щ Д)."""
    return S(x, P.w).L(x, P.desc * 0.45)


# ================================================================ Greek
for uv, ch in [(0x391, "A"), (0x392, "B"), (0x395, "E"), (0x396, "Z"), (0x397, "H"), (0x399, "I"), (0x39A, "K"),
               (0x39C, "M"), (0x39D, "N"), (0x39F, "O"), (0x3A1, "P"), (0x3A4, "T"), (0x3A5, "Y"), (0x3A7, "X"),
               (0x3BF, "o"), (0x3BD, "v")]:
    alias(uv, ch)


def _Gamma(P):
    k = cm(P); w = P.capw * 0.72
    return [S(0, k["B"]).L(0, k["C"]).L(w, k["C"])]


new(0x393, "S", "O")(_Gamma)


@new(0x394, "D", "D")
def _Delta(P):
    k = cm(P); w = P.capw * 1.12
    return [S(0, k["B"]).L(w / 2, k["C"]).L(w, k["B"]).L(0, k["B"])]


@new(0x398, "R", "R")
def _Theta(P):
    k = cm(P); rx = P.capw * 0.64
    return latin("O", P) + [S(rx * 0.55, k["cy"]).L(rx * 1.45, k["cy"])]


@new(0x39B, "D", "D")
def _Lambda(P):
    k = cm(P); w = P.capw * 1.10
    return [S(0, k["B"]).L(w / 2, k["C"]).L(w, k["B"])]


@new(0x39E, "O", "O")
def _Xi(P):
    k = cm(P); w = P.capw * 0.90
    return [S(0, k["C"]).L(w, k["C"]), S(w * 0.12, P.cap / 2).L(w * 0.88, P.cap / 2), S(0, k["B"]).L(w, k["B"])]


@new(0x3A0, "S", "S")
def _Pi(P):
    k = cm(P); w = P.capw * 0.98
    return [S(0, k["B"]).L(0, k["C"]).L(w, k["C"]).L(w, k["B"])]


@new(0x3A3, "O", "O")
def _Sigma(P):
    k = cm(P); w = P.capw * 0.86
    return [S(w, k["C"]).L(0, k["C"]).L(w * 0.52, P.cap / 2).L(0, k["B"]).L(w, k["B"])]


@new(0x3A6, "R", "R")
def _Phi(P):
    k = cm(P); rx = P.capw * 0.62; cy = P.cap * 0.52; ry = P.cap * 0.30
    return [ring(rx, cy, rx, ry, P.n), S(rx, k["B"]).L(rx, k["C"])]


@new(0x3A8, "S", "S")
def _Psi(P):
    k = cm(P); w = P.capw * 1.05; r = w / 2; yb = P.cap * 0.62
    return [S(0, k["C"]).L(0, yb).arc(r, yb, r, P.cap * 0.26, 180, 360, P.n).L(w, k["C"]), S(r, k["C"]).L(r, k["B"])]


@new(0x3A9, "O", "O")
def _Omega(P):
    k = cm(P); w = P.capw * 1.15; rx = w * 0.46; cy = P.cap * 0.56; ry = P.cap * 0.44 - P.w + P.ov
    x, y = _se(w / 2, cy, rx, ry, math.radians(215), P.n); f = w * 0.32 - grow(P, 0.08); a, h = P.cap * 0.05, P.cap * 0.10     # the feet rise upright and lean out into the bowl
    q = _se(w / 2, cy, rx, ry, math.radians(216), P.n); t = a * 2 / math.dist((x, y), q); a, b = (q[0] - x) * t, (y - q[1]) * t      # along the bowl: no corner where they meet
    s = S(0, k["B"]).L(f, k["B"]).C(f, k["B"] + h, x + a, y - b, x, y)
    s.arc(w / 2, cy, rx, ry, 215, -35, P.n, join=False)
    s.C(w - x - a, y - b, w - f, k["B"] + h, w - f, k["B"]).L(w, k["B"])
    return [s]


# ---- Greek lowercase
@new(0x3B1, "R", "S")
def _alpha(P):
    k = m(P); rx = P.nw * 0.50; xs = 2 * rx
    tail = S(xs, k["X"]).L(xs, P.xh * 0.30).C(xs, P.w, xs + P.nw * 0.12, P.w, xs + P.nw * 0.24, P.w)
    return [bowl_left(P, xs, k["X"], k["B"], rx), tail]


@new(0x3B2, "S", "R")
def _beta(P):
    k = m(P); top = k["A"] + P.ov; bw = P.nw * 0.95; ym = P.asc * 0.52
    st = S(0, k["D"]).L(0, top - P.nw * 0.30).arc(P.nw * 0.40, top - P.nw * 0.30, P.nw * 0.40, P.nw * 0.30, 180, 0, P.n) \
        .arc(P.nw * 0.40, ym + (top - P.nw * 0.30 - ym) / 2, P.nw * 0.40, (top - P.nw * 0.30 - ym) / 2, 0, -90, P.n).L(P.nw * 0.30, ym)
    yb = k["B"] - P.ov
    low = S(P.nw * 0.30, ym).L(P.nw * 0.45, ym).arc(P.nw * 0.45, (ym + yb) / 2, bw * 0.52, (ym - yb) / 2, 90, -90, P.n)
    low.C(P.nw * 0.28, yb, P.nw * 0.12, yb + P.xh * 0.03, 0, yb + P.xh * 0.10)
    return [st, low]


@new(0x3B3, "D", "D")
def _gamma(P):
    k = m(P); w = P.nw * 1.0; yb = P.desc * 0.55
    return [S(0, k["X"]).C(w * 0.25, k["X"] - P.xh * 0.1, w * 0.45, P.xh * 0.20, w / 2, yb),
            S(w, k["X"]).C(w * 0.75, k["X"] - P.xh * 0.3, w * 0.55, P.xh * 0.10, w / 2, yb)]


@new(0x3B4, "R", "R")
def _delta(P):
    k = m(P); rx = P.nw * 0.53
    x, y = _se(rx, k["cy"], rx, k["ry"], math.radians(62), P.n)                       # leaves the bowl along its own curve
    return latin("o", P) + [S(x, y).C(x - rx * 0.80, y + rx * 0.42, rx * 0.30, k["A"], rx * 1.7, k["A"])]


@new(0x3B5, "R", "O")
def _epsilon(P):
    k = m(P); w = P.nw * 0.86; ym = P.xh * 0.54
    top = arc(w * 0.55, ym + (k["X"] - ym) / 2, w * 0.45, (k["X"] - ym) / 2 + P.ov, 40, 270)
    bot = arc(w * 0.55, ym / 2 + P.w / 2, w * 0.55, (ym - P.w) / 2 + P.ov, 90, 320)
    return [top, bot, S(w * 0.55, ym).L(w * 0.70, ym)]


@new(0x3B6, "R", "O")
def _zeta(P):
    k = m(P); w = P.nw * 0.85
    return [S(w * 0.15, k["A"]).L(w, k["A"]).C(w * 0.2, P.xh * 0.75, 0, P.xh * 0.35, 0, P.xh * 0.20 + grow(P, 0.5))
            .C(0, P.w * 0.5 - grow(P, 0.4), w * 0.8, P.w * 1.2, w * 0.8, P.desc * 0.2).C(w * 0.8, P.desc * 0.4, w * 0.6, P.desc * 0.55, w * 0.45, P.desc * 0.6)]


@new(0x3B7, "S", "S")
def _eta(P):
    k = m(P)
    return [S(0, k["B"]).L(0, k["X"]), arch(P, 0, P.nw, k["X"]), S(P.nw, P.w * 2).L(P.nw, k["D"])]


@new(0x3B8, "R", "R")
def _theta(P):
    k = m(P); rx = P.nw * 0.48; cy = P.asc / 2; ry = P.asc / 2 - P.w + P.ov
    return [ring(rx, cy, rx, ry, P.n), S(P.w * 0.5, cy).L(2 * rx - P.w * 0.5, cy)]


@new(0x3B9, "S", "O")
def _iota(P):
    k = m(P); s = S(0, k["X"])
    foot_tail(s, 0, None, max(P.nw * 0.26, P.w * 1.9), P)       # heavy: a wider turn, so that its inside stays round
    return [s]


@new(0x3BA, "S", "D")
def _kappa(P):
    return G["K"][1](small(P))[0]


@new(0x3BB, "D", "D")
def _lambda(P):
    k = m(P); w = P.nw * 1.0
    return [S(w * 0.10, k["A"]).C(w * 0.29, k["A"], w * 0.37, P.asc * 0.55 + (P.asc * 0.55 - k["B"]) * 0.40, w * 0.55, P.asc * 0.55).L(w, k["B"]),
            S(0, k["B"]).L(w * 0.555, k["B"] + (P.asc * 0.55 - k["B"]) * 0.989)]           # up to the middle of the long stroke


@new(0x3BC, "S", "S")
def _mu(P):
    k = m(P)
    st = latin("u", P)
    return st + [S(0, k["X"]).L(0, k["D"])]


@new(0x3BE, "R", "O")
def _xi(P):
    return _zeta(P) + [S(P.nw * 0.20, P.asc * 0.62).L(P.nw * 0.70, P.asc * 0.62)]


@new(0x3C0, "S", "S")
def _pi(P):
    k = m(P); w = P.nw * 1.05
    return [S(-P.nw * 0.08, k["X"]).L(w + P.nw * 0.08, k["X"]), S(P.nw * 0.12, k["X"]).L(P.nw * 0.12, k["B"]),
            S(w - P.nw * 0.12, k["X"]).L(w - P.nw * 0.12, P.xh * 0.20 + grow(P, 0.4)).C(w - P.nw * 0.12, P.w * 1.2, w - P.nw * 0.04, P.w, w + P.nw * 0.10, P.w)]


@new(0x3C1, "S", "R")
def _rho(P):
    k = m(P); rx = P.nw * 0.53
    return [ring(rx, k["cy"], rx, k["ry"], P.n), S(0, k["cy"]).L(0, k["D"])]


@new(0x3C2, "R", "O")
def _finalsigma(P):
    k = m(P); rx = P.nw * 0.50
    s = arc(rx, k["cy"], rx, k["ry"], 50, 270)
    s.C(rx + rx * 0.6, k["B"] - P.ov, rx * 1.3, P.desc * 0.2, rx * 0.8, P.desc * 0.55)
    return [s]


@new(0x3C3, "R", "O")
def _sigma(P):
    k = m(P); rx = P.nw * 0.50
    return [ring(rx, k["cy"] - P.xh * 0.03, rx, k["ry"] - P.xh * 0.03, P.n), S(rx, k["X"]).L(P.nw * 1.25, k["X"])]


@new(0x3C4, "O", "O")
def _tau(P):
    k = m(P); w = P.nw * 0.90
    s = S(w * 0.45, k["X"])
    foot_tail(s, w * 0.45, None, P.nw * 0.24, P)
    return [S(0, k["X"]).L(w, k["X"]), s]


@new(0x3C5, "S", "S")
def _upsilon(P):
    k = m(P); r = P.nw * 0.50
    return [S(0, k["X"]).L(0, P.xh * 0.45).arc(r, P.xh * 0.45, r, P.xh * 0.45 - P.w + P.ov, 180, 360, P.n).L(2 * r, k["X"])]


@new(0x3C6, "R", "R")
def _phi(P):
    k = m(P); rx = P.nw * 0.62
    return [ring(rx, k["cy"], rx, k["ry"], P.n), S(rx, k["A"] * 0.92).L(rx, k["D"])]


@new(0x3C7, "D", "D")
def _chi(P):
    k = m(P); w = P.nw * 1.0
    return [S(0, k["X"]).L(w, k["D"]), S(w, k["X"]).L(0, k["D"])]


@new(0x3C8, "S", "S")
def _psi(P):
    k = m(P); r = P.nw * 0.55
    return [S(0, k["X"]).L(0, P.xh * 0.45).arc(r, P.xh * 0.45, r, P.xh * 0.45 - P.w + P.ov, 180, 360, P.n).L(2 * r, k["X"]),
            S(r, k["A"] * 0.92).L(r, k["D"])]


@new(0x3C9, "R", "R")
def _omega(P):
    k = m(P); r = P.nw * 0.42; y = P.xh * 0.50
    s = S(P.nw * 0.10, k["X"]).C(-P.nw * 0.05, P.xh * 0.6, -P.nw * 0.05, k["B"] - P.ov, r * 0.9, k["B"] - P.ov) \
        .C(r * 1.6, k["B"] - P.ov, r * 2, P.xh * 0.15, r * 2, y)
    s2 = S(r * 2, y).C(r * 2, P.xh * 0.15, r * 2.4, k["B"] - P.ov, r * 3.1, k["B"] - P.ov) \
        .C(r * 4.05, k["B"] - P.ov, r * 4.05, P.xh * 0.6, r * 3.9, k["X"])
    return [s, s2]


# Greek accented (tonos, dialytika) — same marks as Latin
TONOS = list(range(0x386, 0x3CF))
for uv in TONOS:
    d = unicodedata.normalize("NFD", chr(uv))
    if len(d) < 2:
        continue
    bn = name_of(ord(d[0]))
    if bn not in G:
        continue
    marks = [ord(c) for c in d[1:]]
    if all(mk in ABOVE for mk in marks):
        n = name_of(uv)
        G[n] = (uv, _make(uv, bn, marks, d[0]))
        accents.COMPOSITE[n] = bn


# ================================================================ Cyrillic
for uv, ch in [(0x4AE, "Y"), (0x410, "A"), (0x412, "B"), (0x415, "E"), (0x41A, "K"), (0x41C, "M"), (0x41D, "H"), (0x41E, "O"),
               (0x420, "P"), (0x421, "C"), (0x422, "T"), (0x425, "X"), (0x405, "S"), (0x406, "I"), (0x408, "J"),
               (0x430, "a"), (0x435, "e"), (0x43E, "o"), (0x440, "p"), (0x441, "c"), (0x443, "y"), (0x445, "x"),
               (0x455, "s"), (0x456, "i"), (0x458, "j"), (0x4BB, "h"), (0x501, "d"), (0x51B, "q"), (0x51D, "w"),
               (0x4C0, "I"), (0x4CF, "l")]:
    alias(uv, ch)


def _B_low(P, k, top, w):
    """Lower bowl joined to a stem at x=0 (Б Ь Ъ Ы)."""
    return S(0, top).L(w * 0.50, top).arc(w * 0.50, (top + k["B"]) / 2, w * 0.45, (top - k["B"]) / 2, 90, -90, P.n).L(0, k["B"])


def _caps_and_small(uv_cap, ls, rs, fn_cap):
    new(uv_cap, ls, rs)(fn_cap)
    new(uv_cap + 0x20, ls, rs)(lambda P: fn_cap(small(P)))


def Be(P):
    k = cm(P); w = P.capw * 0.92; ym = P.cap * 0.56
    return [S(w * 0.86, k["C"]).L(0, k["C"]).L(0, k["B"]), _B_low(P, k, ym, w)]


def Ge(P):
    return _Gamma(P)


def De(P):
    k = cm(P); w = P.capw * 1.0
    return [S(w * 0.15, k["B"]).C(w * 0.21, P.cap * 0.35, w * 0.255, P.cap * 0.68, w * 0.28, k["C"]).L(w * 0.88, k["C"]).L(w * 0.88, k["B"]),
            S(-w * 0.04, P.desc * 0.40).L(-w * 0.04, k["B"]).L(w + w * 0.04, k["B"]).L(w + w * 0.04, P.desc * 0.40)]


def Zhe(P):
    k = cm(P); w = P.capw * 0.70
    c = w + P.w
    return [S(c, k["B"]).L(c, k["C"]), S(c + w, k["C"]).L(c + P.w, P.cap * 0.50).L(c + w, k["B"]),
            S(c - w, k["C"]).L(c - P.w, P.cap * 0.50).L(c - w, k["B"])]


def Ze(P):
    k = cm(P); w = P.capw * 0.82; ym = P.cap * 0.54
    rt = (k["C"] + P.ov - ym) / 2; rb = (ym - k["B"] + P.ov) / 2           # both bowls run into the middle bar
    top = arc(w * 0.45, ym + rt, w * 0.45, rt, 152, -90)
    bot = arc(w * 0.45, ym - rb, w * 0.52, rb, 90, -152)
    return [top, bot, S(w * 0.25, ym).L(w * 0.45, ym)]


def I_(P):
    k = cm(P); w = P.capw * 0.98
    return [S(0, k["C"]).L(0, k["B"]).L(w, k["C"]).L(w, k["B"])]


def El(P):
    k = cm(P); w = P.capw * 0.98
    return [S(-P.w * 0.5, k["B"]).C(w * 0.15, k["B"], w * 0.22, P.cap * 0.5, w * 0.25, k["C"]).L(w, k["C"]).L(w, k["B"])]


def Pe(P):
    return _Pi(P)


def U_(P):
    k = cm(P); w = P.capw * 1.02
    xb, yb = w * 0.32, k["B"]; f = P.cap * 0.14 / (k["C"] - yb)                         # where the long stroke would reach the ground, and where it starts to turn
    right = S(w, k["C"]).L(xb + (w - xb) * f, yb + P.cap * 0.14).turn(xb, yb, -w * 0.02, yb)
    return [S(0, k["C"]).L(w * 0.50, P.cap * 0.32), right]


def Ef(P):
    return _Phi(P)


def Tse(P):
    k = cm(P); w = P.capw * 0.95
    return [S(0, k["C"]).L(0, k["B"]).L(w + P.nw * 0.10, k["B"]).L(w + P.nw * 0.10, P.desc * 0.40), S(w, k["C"]).L(w, k["B"])]


def Che(P):
    k = cm(P); w = P.capw * 0.88
    return [S(0, k["C"]).L(0, P.cap * 0.62).C(0, P.cap * 0.45, w * 0.2, P.cap * 0.376, w * 0.5, P.cap * 0.40).L(w, P.cap * 0.44),
            S(w, k["C"]).L(w, k["B"])]


def Sha(P):
    k = cm(P); w = P.capw * 1.30
    return [S(0, k["C"]).L(0, k["B"]).L(w, k["B"]).L(w, k["C"]), S(w / 2, k["C"]).L(w / 2, k["B"])]


def Shcha(P):
    k = cm(P); w = P.capw * 1.30
    return Sha(P) + [S(w, k["B"]).L(w + P.nw * 0.10, k["B"]).L(w + P.nw * 0.10, P.desc * 0.40)]


def Hard(P):
    k = cm(P); w = P.capw * 0.92; ym = P.cap * 0.56
    return [S(-P.capw * 0.22, k["C"]).L(0, k["C"]).L(0, k["B"]), _B_low(P, k, ym, w)]


def Soft(P):
    k = cm(P); w = P.capw * 0.92; ym = P.cap * 0.56
    return [S(0, k["C"]).L(0, k["B"]), _B_low(P, k, ym, w)]


def Yeru(P, more=0):
    k = cm(P); w = P.capw * 0.88; up = grow(P, 1) / 76                    # 0 up to Regular, 1 in ExtraBold of Sans
    if getattr(P, "mono_room", None):                                      # the squeeze into the cell takes room away again
        air = 45 + 45 * min(1.0, grow(P, 1) / 40)
    else:
        air = 45 * (1 - min(1.0, up))                                      # ExtraBold has this air already
    x = w + P.capw * 0.18 + grow(P, 1.4) + air + more * min(1.0, grow(P, 1) / 40)                            # the stem stays clear of the bowl
    return Soft(P) + [S(x, k["C"]).L(x, k["B"])]


def yeru_apart(P):
    """ы drawn small, above or below another letter: its stroke stays thick for its size, so bold needs more room."""
    return Yeru(small(P), 100)


def E_rev(P):
    k = cm(P)
    st = mirror_x(latin("C", P), P.capw * 0.60)
    return st + [S(P.capw * 0.35, k["cy"]).L(P.capw * 1.10, k["cy"])]


def Yu(P):
    k = cm(P); rx = P.capw * 0.52; x0 = P.capw * 0.30
    return [S(0, k["C"]).L(0, k["B"]), S(0, k["cy"]).L(x0, k["cy"]), ring(x0 + rx, k["cy"], rx, k["ry"], P.n)]


def Ya(P):
    st = latin("R", P)
    return mirror_x(st, P.capw * 0.45)


CAPS = [(0x411, "S", "R", Be), (0x413, "S", "O", Ge), (0x414, "D", "D", De), (0x416, "D", "D", Zhe), (0x417, "O", "R", Ze),
        (0x418, "S", "S", I_), (0x41B, "D", "S", El), (0x41F, "S", "S", Pe), (0x423, "D", "D", U_), (0x424, "R", "R", Ef),
        (0x426, "S", "S", Tse), (0x427, "S", "S", Che), (0x428, "S", "S", Sha), (0x429, "S", "S", Shcha), (0x42A, "O", "R", Hard),
        (0x42B, "S", "S", Yeru), (0x42C, "S", "R", Soft), (0x42D, "O", "R", E_rev), (0x42E, "S", "R", Yu), (0x42F, "D", "S", Ya)]
for uv, ls, rs, fn in CAPS:
    if uv == 0x423:                      # у is the Latin y
        new(uv, ls, rs)(fn)
    elif uv == 0x424:                    # ф: tall stem, round bowl
        new(uv, ls, rs)(fn)
    else:
        _caps_and_small(uv, ls, rs, fn)


for _uv, _ch, _ls, _rs in [(0x43A, "K", "S", "D"), (0x43C, "M", "S", "S"), (0x43D, "H", "S", "S"), (0x442, "T", "O", "O")]:
    new(_uv, _ls, _rs)(lambda P, _ch=_ch: G[_ch][1](small(P))[0])


# б in ExtraBold: how much lower the oval, how much lighter the top stroke, how much lower the bar, how much higher its end
BE_ROOM = (0.13, 0.11, 0.11, 9)


@new(0x431, "R", "R")
def _be(P):
    """б: an upright stem out of the oval, a round shoulder, and a bar that runs almost level and lifts at its end."""
    k = m(P); rx = P.nw * 0.53; top = k["A"]; heavy = min(1.0, grow(P, 1) / 76)
    q = 1 - BE_ROOM[0] * heavy                                                  # bold: a lower oval and a thinner stroke keep the gap open
    oval = xform(latin("o", P), 1, q, 0, P.w * (1 - q)); cy = P.w + (k["cy"] - P.w) * q
    end = rx * 1.92; r = rx; dx = -0.14 * heavy * P.w
    rise = top + BE_ROOM[3] * heavy                                    # the slanted flat end of a thick pen reaches a little less high
    level, lift = math.tan(math.radians(3)), math.tan(math.radians(15))
    y = top - (0.045 + BE_ROOM[2] * heavy) * P.xh; turn = y - 0.95 * r; run = end - r
    s = S(dx, cy).L(dx, turn).C(dx, turn + 0.6 * (y - turn), 0.42 * r, y - 0.58 * r * level, r, y)
    s.C(r + 0.4 * run, y + 0.4 * run * level, end - 0.36 * run, rise - 0.36 * run * lift, end, rise)
    s.wf = 1 - BE_ROOM[1] * heavy
    return oval + [s]


@new(0x432, "S", "R")
def _ve(P):
    return G["B"][1](small(P, P.nw * 0.95))[0]


@new(0x444, "R", "R")
def _ef(P):
    return _phi(P)


# Ukrainian / Serbian / Macedonian / Belarusian extras
@new(0x404, "R", "O")
def _Ie_uk(P):
    k = cm(P)
    return latin("C", P) + [S(P.w * 0.6, k["cy"]).L(P.capw * 0.80, k["cy"])]


new(0x454, "R", "O")(lambda P: _Ie_uk(small(P, P.nw * 0.85)))


@new(0x402, "O", "S")
def _Dje(P):
    k = cm(P); w = P.capw * 0.95; x0 = P.capw * 0.30
    return [S(0, k["C"]).L(w, k["C"]), S(x0, k["C"]).L(x0, k["B"]),
            S(x0, P.cap * 0.55).C(x0 + w * 0.3, P.cap * 0.62, w, P.cap * 0.62, w, P.cap * 0.40).L(w, P.cap * 0.16).C(w, 0, w * 0.86, P.desc * 0.15, w * 0.64, P.desc * 0.15)]


@new(0x40B, "O", "S")
def _Tshe(P):
    k = cm(P); w = P.capw * 0.95; x0 = P.capw * 0.30
    return [S(0, k["C"]).L(w * 0.75, k["C"]), S(x0, k["C"]).L(x0, k["B"]),
            S(x0, P.cap * 0.55).C(x0 + w * 0.3, P.cap * 0.62, w, P.cap * 0.62, w, P.cap * 0.40).L(w, k["B"])]


@new(0x452, "O", "S")
def _dje(P):
    k = m(P)
    return accents.tall_bar(P, -P.nw * 0.16, P.nw * 0.30) + _eta_hook(P)


def _eta_hook(P):
    k = m(P)
    return [S(0, k["A"]).L(0, k["B"]), arch(P, 0, P.nw, k["X"]),
            S(P.nw, P.w * 2).L(P.nw, P.desc * 0.25).C(P.nw, P.desc * 0.6, P.nw * 0.7, k["D"], P.nw * 0.45, k["D"])]


@new(0x45B, "O", "S")
def _tshe(P):
    k = m(P)
    return accents.tall_bar(P, -P.nw * 0.16, P.nw * 0.30) + [S(0, k["A"]).L(0, k["B"]), arch(P, 0, P.nw, k["X"])]


@new(0x409, "D", "R")
def _Lje(P):
    k = cm(P); w = P.capw * 0.70; ym = P.cap * 0.56
    return El(P) + [S(P.capw * 0.98, ym).L(P.capw * 1.30, ym).arc(P.capw * 1.30, ym / 2 + P.w / 2, w * 0.45, (ym - P.w) / 2, 90, -90, P.n).L(P.capw * 0.98, k["B"])]


@new(0x40A, "S", "R")
def _Nje(P):
    k = cm(P); w = P.capw * 0.70; ym = P.cap * 0.52; x1 = P.capw * 0.95
    return [S(0, k["B"]).L(0, k["C"]), S(x1, k["B"]).L(x1, k["C"]), S(0, ym).L(x1, ym),
            S(x1, ym).L(x1 + P.capw * 0.30, ym).arc(x1 + P.capw * 0.30, ym / 2 + P.w / 2, w * 0.45, (ym - P.w) / 2, 90, -90, P.n).L(x1, k["B"])]


new(0x459, "D", "R")(lambda P: _Lje(small(P)))
new(0x45A, "S", "R")(lambda P: _Nje(small(P)))


@new(0x40F, "S", "S")
def _Dzhe(P):
    k = cm(P); w = P.capw * 0.95
    return [S(0, k["C"]).L(0, k["B"]).L(w, k["B"]).L(w, k["C"]), S(w / 2, k["B"]).L(w / 2, P.desc * 0.40)]


new(0x45F, "S", "S")(lambda P: _Dzhe(small(P)))


@new(0x490, "S", "O")
def _Gheup(P):
    k = cm(P); w = P.capw * 0.72
    return [S(0, k["B"]).L(0, k["C"]).L(w, k["C"]).L(w, k["C"] + P.cap * 0.14)]


new(0x491, "S", "O")(lambda P: _Gheup(small(P)))


@new(0x4AF, "D", "D")
def _ue_straight(P):
    k = m(P); w = P.nw * 1.0
    return [S(0, k["X"]).L(w / 2, P.w).L(w, k["X"]), S(w / 2, P.w).L(w / 2, k["D"])]


# Cyrillic accented (Ё ё Й й Ї ї Ў ў Ѓ ѓ Ќ ќ Ѐ ѐ Ѝ ѝ ӂ …)
for uv in list(range(0x400, 0x460)) + [0x4C1, 0x4C2, 0x4D0, 0x4D1, 0x4D2, 0x4D3, 0x4E6, 0x4E7]:
    if name_of(uv) in G:
        continue
    d = unicodedata.normalize("NFD", chr(uv))
    if len(d) < 2:
        continue
    bn = name_of(ord(d[0])) if ord(d[0]) > 0x7F else d[0]
    if bn not in G:
        continue
    marks = [ord(c) for c in d[1:]]
    if all(mk in ABOVE for mk in marks):
        n = name_of(uv)
        G[n] = (uv, _make(uv, bn, marks, d[0]))
        accents.COMPOSITE[n] = bn


# ================================================================ case partners (Font Bakery case_mapping)
# Rare letters whose other case was already in the set (ThoughtKnot pseudo-loc / homoglyphs).
from accents import _hook_top, _strike


def _shorter_b(P):
    """b with its stem a little shorter, to carry a hook on its top."""
    p2 = copy.copy(P); p2.asc = P.asc - P.w * 0.5
    return p2, G["b"][1](p2)


def _tall(P, attr, val):
    p2 = copy.copy(P); setattr(p2, attr, val)
    return p2


accents._register(0x243, lambda P: (lambda st: (st[0] + [S(-P.capw * 0.12, cm(P)["C"]).L(P.capw * 0.45, cm(P)["C"])], st[1], st[2]))(G["B"][1](P)))
accents._register(0x253, lambda P: (lambda p2, st: (st[0] + [_hook_top(P, 0, m(p2)["A"])], st[1], st[2]))(*_shorter_b(P)))
accents._register(0x188, lambda P: (lambda st: (accents._hook_on(st[0], P.nw * 0.22), st[1], st[2]))(G["c"][1](P)))
accents._register(0x260, lambda P: (lambda st: (st[0] + [_hook_top(P, _bounds(st[0])[2], m(P)["X"])], st[1], st[2]))(G["g"][1](P)))
accents._register(0x1A5, lambda P: (lambda st: (st[0] + [_hook_top(P, 0, m(P)["X"])], st[1], st[2]))(G["p"][1](P)))
accents._register(0x191, lambda P: (lambda st: (st[0] + [S(0, P.w).L(0, P.desc * 0.35).C(0, P.desc * 0.80, -P.capw * 0.10, P.desc * 0.85, -P.capw * 0.26, P.desc * 0.80)], st[1], st[2]))(G["F"][1](P)))
# capital forms drawn from the lowercase skeleton at cap height
accents._register(0x220, lambda P: G["uni019E"][1](_tall(P, "xh", P.cap)) if "uni019E" in G else G[name_of(0x19E)][1](_tall(P, "xh", P.cap)))
accents._register(0x4BA, lambda P: G["h"][1](_tall(P, "asc", P.cap)))
accents._register(0x500, lambda P: (lambda st: (mirror_x(st[0], P.capw * 0.45), "S", "O"))(G["P"][1](P)))
alias(0x51A, "Q")
alias(0x51C, "W")
