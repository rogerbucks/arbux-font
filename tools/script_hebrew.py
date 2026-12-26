"""Arbux Hebrew: original drawings for the whole Hebrew script (letters, vowel points, accents, Yiddish, wide forms).

Not in the main fonts yet: tools/build_script.py builds it as a labelled preview until native readers approve it
(docs/overseas-scripts.md). Letters are centre-line strokes like the rest of Arbux (tools/skeleton.py).

A letter function takes the parameter set P and returns (strokes, anchors). Anchors place the vowel points and accents:
  bot  under the letter       top  over it        dag  inside (dagesh)
  hol  over its left end      shin / sin  the dots on the arms of shin
Anything not given is worked out from the letter's bounds in place().
"""
from skeleton import S, Dot

LETTERS, MARKS = {}, {}          # name -> (code point or None, function);  MARKS: name -> (code point, class, function)
KERNED = range(0x5D0, 0x5EB)       # letters that get kerning
WIDE = 1.45                      # width of the wide letters used to fill a line


def hname(u):
    return f"uni{u:04X}"


def letter(u):
    def deco(fn):
        LETTERS[hname(u)] = (u, fn)
        return fn
    return deco


def height(P):
    """Hebrew has one height for nearly every letter. It sits between Latin's small and capital letters."""
    return P.xh + 0.30 * (P.cap - P.xh)


class K:
    """The measurements every letter uses: q the normal width, t and b the centre lines of the top and foot strokes."""

    def __init__(self, P, wide=1.0):
        self.T = height(P); self.w = P.w; self.W = P.W
        self.q = P.nw * 1.12 * wide
        self.t = self.T - P.w; self.b = P.w; self.h = self.t - self.b
        self.air = P.xh * 0.13            # smallest gap between parts that must stay apart
        self.D = P.desc + P.w; self.A = P.asc + P.w * 0.4
        self.r = P.nw * 0.24
        self.light = max(0, 72 - P.W) / 24; self.heavy = max(0, P.W - 72) / 56       # 0 at Regular, 1 at Light and ExtraBold


def corner(x0, y0, x, y1, r):
    """Bar from (x0, y0) to the right, a round corner, then a stem at x down to y1."""
    return S(x0, y0).L(x - r, y0).arc(x - r, y0 - r, r, r, 90, 0).L(x, y1)


# ---------------------------------------------------------------- letters, drawn from the left edge at x = 0
def alef(P, wide=1.0):
    k = K(P, wide); q, t, b, h = k.q, k.t, k.b, k.h
    d = lambda f: (q * f, t - h * f)
    arm = S(q * 0.93, t).C(q * 0.93, t - h * 0.30, q * 0.84, t - h * 0.46, *d(0.60))
    leg = S(q * 0.05, b).C(q * 0.05, b + h * 0.34, q * 0.12, b + h * 0.52, *d(0.35))
    return [S(0, t).L(q, b), arm, leg], dict(dag=(q * (0.46 - 0.02 * k.heavy), b + h * (0.06 - 0.06 * k.heavy)))


@letter(0x5D0)
def g_alef(P): return alef(P)


@letter(0x5D1)
def g_bet(P):
    k = K(P); x = k.q * 0.80
    return [corner(k.q * 0.05, k.t, x, k.b, k.r), S(0, k.b).L(k.q * 1.04, k.b)], dict(dag=(x * 0.46, k.T / 2), bot=(x * 0.55, 0))


@letter(0x5D2)
def g_gimel(P):
    k = K(P); x = k.q * 0.40; y = k.b + k.h * 0.34
    stem = S(k.q * 0.10, k.t).L(x - k.r * 0.6, k.t).arc(x - k.r * 0.6, k.t - k.r * 0.6, k.r * 0.6, k.r * 0.6, 90, 0)
    stem.L(x, y).L(k.q * 0.60, k.b)
    return [stem, S(x, y).L(0, k.b)], dict(dag=(x - k.W / 2 - k.air * 0.6 - dot_r(P), k.b + k.h * 0.58), bot=(k.q * 0.30, 0))


def dalet(P, wide=1.0):
    k = K(P, wide); x = k.q * (0.80 - 0.07 * k.light) if wide == 1 else k.q - P.nw * 0.2
    return [S(0, k.t).L(k.q, k.t), S(x, k.t).L(x, k.b)], dict(dag=(x * 0.44, k.T / 2), bot=(x, 0))


@letter(0x5D3)
def g_dalet(P): return dalet(P)


def he(P, wide=1.0):
    k = K(P, wide); q = k.q * 0.95; xl = P.nw * 0.09
    return [corner(0, k.t, q, k.b, k.r), S(xl, k.t - k.W - k.air * 1.4).L(xl, k.b)], dict(dag=((xl + q) / 2, k.T * 0.46))


@letter(0x5D4)
def g_he(P): return he(P)


def vav_x(P): return P.nw * 0.26


@letter(0x5D5)
def g_vav(P):
    k = K(P); x = vav_x(P)
    return [corner(0, k.t, x, k.b, k.r * 0.5)], dict(bot=(x, 0), top=(x * 0.6, k.T), hol=(x * 0.55, k.T), dag=(x - k.W / 2 - k.air * 0.7 - dot_r(P), k.T / 2))


@letter(0x5D6)
def g_zayin(P):
    k = K(P); x = k.q * 0.28
    return [S(0, k.t).L(k.q * (0.50 + 0.09 * k.light), k.t), S(x, k.t).L(k.q * 0.25, k.b)], dict(bot=(k.q * 0.25, 0), dag=(x - k.W / 2 - k.air * 0.7 - dot_r(P), k.T * 0.46))


@letter(0x5D7)
def g_het(P):
    k = K(P); q = k.q * 0.95; xl = P.nw * 0.09
    return [corner(0, k.t, q, k.b, k.r), S(xl, k.t).L(xl, k.b)], dict(dag=((xl + q) / 2, k.T * 0.46))


@letter(0x5D8)
def g_tet(P):
    k = K(P); q = k.q; ry = k.h * 0.52; rh = q * 0.25; o = P.ov
    s = S(0, k.t).L(0, k.b - o + ry).arc(q / 2, k.b - o + ry, q / 2, ry, 180, 360, P.n)
    s.L(q, k.t + o - rh).arc(q - rh, k.t + o - rh, rh, rh, 0, 150)
    return [s], dict(dag=(q * 0.5, k.T * 0.42))


def yod(P, x0=0.0, y0=0.0):
    k = K(P); x = x0 + P.nw * 0.25
    return corner(x0, k.t + y0, x, k.b + k.h * 0.50 + y0, k.r * 0.5)


@letter(0x5D9)
def g_yod(P):
    k = K(P); x = P.nw * 0.25
    return [yod(P)], dict(bot=(x * 0.75, 0), top=(x * 0.6, k.T), dag=(x - k.W / 2 - k.air * 0.7 - dot_r(P), k.T * 0.45))


@letter(0x5DA)
def g_kaffinal(P):
    k = K(P); x = k.q * 0.80
    return [corner(0, k.t, x, k.D, k.r * 0.6)], dict(dag=(x * 0.44, k.T * 0.59), bot=(x * 0.42, k.T * 0.34))


def kaf(P, wide=1.0):
    k = K(P, wide); rx = P.nw * 0.46; q = k.q * 0.94; ry = k.h / 2
    s = S(0, k.t).L(q - rx, k.t).arc(q - rx, k.b + ry, rx, ry, 90, -90, 2.3).L(0, k.b)
    return [s], dict(dag=(q * 0.42, k.T / 2))


@letter(0x5DB)
def g_kaf(P): return kaf(P)


def lamed(P, wide=1.0):
    k = K(P, wide); x = k.q * 0.84; xl = k.q * 0.05 if wide == 1 else P.nw * 0.05; r = k.r * 0.8
    s = S(xl, k.A).L(xl, k.t).L(x - r, k.t).arc(x - r, k.t - r, r, r, 90, 0)
    s.C(x, k.b + k.h * 0.36, x - P.nw * 0.16, k.b + k.h * 0.22, x - P.nw * 0.44, k.b)
    return [s], dict(bot=(k.q * 0.45, 0), top=(k.q * 0.55, k.T), hol=(k.q * 0.42, k.T), dag=(k.q * 0.38, k.T * 0.47))


@letter(0x5DC)
def g_lamed(P): return lamed(P)


def memfinal(P, wide=1.0):
    k = K(P, wide); q = k.q * 0.95; r = k.r
    s = S(q, k.b).L(P.nw * 0.06, k.b).L(P.nw * 0.06, k.t)
    return [s, corner(-P.nw * 0.02, k.t, q, k.b, r)], dict(dag=(q / 2, k.T / 2))


@letter(0x5DD)
def g_memfinal(P): return memfinal(P)


@letter(0x5DE)
def g_mem(P):
    k = K(P); q = k.q * 1.02; xj = q * 0.22; yj = k.b + k.h * 0.56; rx = (q - xj) / 2; ry = k.t + P.ov - yj
    arch = S(xj, yj).arc(xj + rx, yj, rx, ry, 180, 0, P.n, join=False).L(q, k.b).L(q * 0.50, k.b)
    return [S(0, k.t).L(xj, yj), S(q * 0.03, k.b).L(xj, yj), arch], dict(dag=(q * 0.60, k.T * 0.46))


@letter(0x5DF)
def g_nunfinal(P):
    k = K(P); x = vav_x(P)
    return [corner(0, k.t, x, k.D, k.r * 0.5)], dict(dag=(x - k.W / 2 - k.air * 0.7 - dot_r(P), k.T / 2), bot=(x - k.W / 2 - k.air - M(P).d * 1.6, 0), top=(x * 0.6, k.T), hol=(x * 0.4, k.T))


@letter(0x5E0)
def g_nun(P):
    k = K(P); x = k.q * 0.48; r = k.r * 0.6
    s = corner(k.q * 0.14, k.t, x, k.b, r).L(0, k.b)
    return [s], dict(dag=(x - k.W / 2 - k.air * 0.6 - dot_r(P), k.T / 2))


@letter(0x5E1)
def g_samekh(P):
    k = K(P); q = k.q; x0 = P.nw * 0.05; rx = (q - x0) / 2; cx = x0 + rx; ry = k.h * 0.54; o = P.ov
    s = S(-P.nw * 0.05, k.t).L(cx, k.t).arc(cx, k.t - ry, rx, ry, 90, 0, P.n)
    s.L(q, k.b - o + ry).arc(cx, k.b - o + ry, rx, ry, 0, -180, P.n).L(x0, k.t)
    return [s], dict(dag=(cx, k.T / 2))


def ayin(P, low=0.05):
    k = K(P); q = k.q * 0.96
    right = S(q, k.t).L(q, k.t - k.h * 0.30).C(q, k.b + k.h * 0.26, q * 0.72, k.b + k.h * 0.10, 0, k.b - k.h * low)
    left = S(q * 0.14, k.t).L(q * 0.52, k.b + k.h * 0.13)
    return [right, left], dict(dag=(q * 0.66, k.T * 0.80), bot=(q * 0.42, 0))


@letter(0x5E2)
def g_ayin(P): return ayin(P)


def pe_curl(P, k, x):
    """The curl inside pe: down from the left end of the roof, then in."""
    y = k.t - max(k.h * 0.44, k.W + k.air)
    return S(x, k.t).L(x, y).L(x + P.nw * (0.32 - 0.10 * k.heavy), y)


@letter(0x5E3)
def g_pefinal(P):
    k = K(P); q = k.q * 0.96; r = k.r * 1.3
    return [corner(P.nw * 0.05, k.t, q, k.D, r), pe_curl(P, k, P.nw * 0.05)], dict(bot=(q * 0.42, 0), dag=((P.nw * (0.37 - 0.10 * k.heavy) + q) / 2, k.T * 0.56))


@letter(0x5E4)
def g_pe(P):
    k = K(P); q = k.q; rx = P.nw * 0.44; ry = k.h / 2; x = P.nw * 0.05
    s = S(x, k.t).L(q - rx, k.t).arc(q - rx, k.b + ry, rx, ry, 90, -90, 2.3).L(0, k.b)
    return [s, pe_curl(P, k, x)], dict(dag=((P.nw * (0.37 - 0.10 * k.heavy) + q) / 2, k.T / 2))


@letter(0x5E5)
def g_tsadifinal(P):
    k = K(P); q = k.q * 0.92; xs = q * 0.46
    left = S(0, k.t).L(xs, k.t - k.h * 0.62).L(xs, k.D)
    right = S(q, k.t).C(q, k.t - k.h * 0.34, q * 0.86, k.t - k.h * 0.52, xs, k.t - k.h * 0.62)
    return [left, right], dict(bot=(q * 0.92, 0), dag=(q * 0.12, k.b + k.h * 0.36))


@letter(0x5E6)
def g_tsadi(P):
    k = K(P); q = k.q * 0.90
    arm = S(q, k.t).C(q, k.t - k.h * 0.32, q * 0.88, k.t - k.h * 0.45, q * 0.55, k.t - k.h * 0.55)
    return [S(0, k.t).L(q, k.b).L(q * 0.02, k.b), arm], dict(dag=(q * (0.14 - 0.13 * k.heavy), k.b + k.h * (0.37 + 0.03 * k.heavy)))


@letter(0x5E7)
def g_qof(P):
    k = K(P); q = k.q * 0.95; r = k.r; xl = P.nw * 0.07
    s = S(0, k.t).L(q - r, k.t).arc(q - r, k.t - r, r, r, 90, 0)
    s.C(q, k.b + k.h * 0.34, q * 0.84, k.b + k.h * 0.18, q * 0.56, k.b)
    return [s, S(xl, k.t - k.W - k.air).L(xl, k.D)], dict(bot=(q * 0.83, 0), dag=(q * 0.50, k.T * 0.56))


def resh(P, wide=1.0):
    k = K(P, wide); x = k.q * 0.86
    return [corner(0, k.t, x, k.b, P.nw * 0.40)], dict(dag=(x * 0.42, k.T / 2), bot=(x * 0.8, 0))


@letter(0x5E8)
def g_resh(P): return resh(P)


@letter(0x5E9)
def g_shin(P):
    k = K(P); q = k.q * 1.24; ry = k.h * 0.50; o = P.ov; xm = q * 0.52
    cup = S(0, k.t).L(0, k.b - o + ry).arc(q / 2, k.b - o + ry, q / 2, ry, 180, 360, P.n).L(q, k.t)
    mid = S(xm, k.t).L(xm, k.t - k.h * 0.14).C(xm, k.t - k.h * 0.42, xm * 0.62, k.t - k.h * 0.55, 0, k.t - k.h * 0.55)
    return [cup, mid], dict(shin=(q, k.T), sin=(0, k.T), hol=(-P.nw * 0.06, k.T), dag=(q * 0.69, k.b + k.h * 0.38))


def tav(P, wide=1.0):
    k = K(P, wide); q = k.q; xl = P.nw * 0.21; r = P.nw * 0.13
    leg = S(xl, k.t).L(xl, k.b + r).arc(xl - r, k.b + r, r, r, 0, -90).L(-P.nw * 0.06, k.b)
    return [corner(P.nw * 0.05, k.t, q, k.b, k.r), leg], dict(dag=((xl + q) / 2, k.T * 0.46), bot=(q * 0.55, 0))


@letter(0x5EA)
def g_tav(P): return tav(P)


# Yiddish pairs, and the pictures and signs that stand on their own
def _move(st, dx, dy=0.0):
    from accents import _shift
    return _shift(st, dx, dy)


def pair_gap(P): return 2 * P.sb * 0.78 + P.W


def pair(left, right):
    def fn(P):
        a = LETTERS[hname(left)][1](P)[0]; b = LETTERS[hname(right)][1](P)[0]
        x = P.nw * 0.26 + pair_gap(P)
        return a + _move(b, x), dict(dag=(x * 0.55, K(P).T / 2))
    return fn


# In reading order the first letter is the one on the right.
LETTERS[hname(0x5F0)] = (0x5F0, pair(0x5D5, 0x5D5))
LETTERS[hname(0x5F1)] = (0x5F1, pair(0x5D9, 0x5D5))
LETTERS[hname(0x5F2)] = (0x5F2, pair(0x5D9, 0x5D9))


@letter(0x5EF)
def g_yodtriangle(P):
    x = P.nw * 0.26 + pair_gap(P); up = K(P).h * 0.56
    return [yod(P, 0, -up * 0.55), yod(P, x, -up * 0.55), yod(P, x / 2, up * 0.45 + P.W * 1.1 + P.xh * 0.03)], {}


def tick(P, x, k):
    return S(x + P.nw * 0.12, k.t + P.w * 0.3).L(x, k.t - k.h * 0.26)


@letter(0x5F3)
def g_geresh(P): return [tick(P, 0, K(P))], {}


@letter(0x5F4)
def g_gershayim(P): return [tick(P, 0, K(P)), tick(P, P.nw * 0.17 + P.W, K(P))], {}


@letter(0x5BE)
def g_maqaf(P): k = K(P); return [S(0, k.t).L(P.nw * 0.52, k.t)], {}


@letter(0x5C0)
def g_paseq(P): return [S(0, P.asc).L(0, -P.xh * 0.12)], {}


@letter(0x5C3)
def g_sofpasuq(P):
    r = max(P.w * 1.35, P.xh * 0.06); T = height(P)
    return [Dot(0, r, r), Dot(0, T - r, r)], {}


@letter(0x5C6)
def g_nunhafukha(P):
    k = K(P); x = P.nw * 0.05; r = k.r * 0.6
    s = S(P.nw * 0.34, k.t).L(x + r, k.t).arc(x + r, k.t - r, r, r, 90, 180).L(x, k.b).L(P.nw * 0.48, k.b)
    return [s], {}


@letter(0xFB20)
def g_ayinalt(P): return ayin(P, 0.0)


@letter(0xFB29)
def g_altplus(P):
    k = K(P); a = P.nw * 0.46; y = P.cap * 0.30
    return [S(0, y).L(2 * a, y), S(a, y).L(a, y + a)], {}


@letter(0xFB4F)
def g_aleflamed(P):
    k = K(P); q = k.q
    st, _ = alef(P)
    return [S(0, k.A).L(0, k.t).L(q, k.b)] + st[1:], {}


for _u, _f in ((0xFB21, alef), (0xFB22, dalet), (0xFB23, he), (0xFB24, kaf), (0xFB25, lamed), (0xFB26, memfinal), (0xFB27, resh), (0xFB28, tav)):
    LETTERS[hname(_u)] = (_u, lambda P, f=_f: f(P, WIDE))


# ---------------------------------------------------------------- points and accents, drawn over x = 0
# Marks above stand on y = 0, marks below hang from y = 0. place() and the font's anchors move them to the letter.
def dot_r(P):
    """Point size: a little bigger than the stroke, but growing more slowly, so clusters stay open in bold."""
    return 14 + 0.34 * P.W


def dag_r(P):
    """The dot inside a letter: the same size as the others, but smaller in bold, where the room inside shrinks."""
    return 30 + 0.105 * P.W


def m_w(P): return min(1.0, (50 + 0.42 * (P.W - 50)) / P.W)          # accents use a lighter stroke in heavy weights


def _light(P, st):
    for s in st:
        if isinstance(s, S):
            s.wf = m_w(P)
    return st


def mark(u, cls):
    def deco(fn):
        MARKS[hname(u)] = (u, cls, lambda P: _light(P, fn(P)))
        return fn
    return deco


class M:
    """Sizes for marks: r dot radius, d distance between dots, e half the accent stroke, s the size of an accent."""

    def __init__(self, P):
        self.r = dot_r(P); self.d = 2 * self.r + P.xh * 0.085
        self.e = P.w * m_w(P); self.s = P.nw * 0.30 + 0.25 * P.W


def dots(P, pts, y0):
    """Dots at (column, row) steps; y0 is the centre line of row 0."""
    m = M(P)
    return [Dot(x * m.d, y0 + y * m.d, m.r) for x, y in pts]


def low(name_u, pts):
    MARKS[hname(name_u)] = (name_u, "bot", lambda P: dots(P, pts, -M(P).r))


low(0x5B0, [(0, 0), (0, -1)])                                                        # sheva
low(0x5B4, [(0, 0)])                                                                 # hiriq
low(0x5B5, [(-0.5, 0), (0.5, 0)])                                                    # tsere
low(0x5B6, [(-0.5, 0), (0.5, 0), (0, -0.87)])                                        # segol
low(0x5BB, [(-0.88, 0), (0, -0.50), (0.88, -1.0)])                                  # qubuts
low(0x5B1, [(-1, 0), (0, 0), (-0.5, -0.87), (1, 0), (1, -1)])                        # hataf segol
low(0x5C5, [(0, 0)])                                                                 # lower dot


def bar(P, x0, x1):
    y = -M(P).e
    return S(x0, y).L(x1, y)


def tee(P, x, half, drop):
    m = M(P)
    return [bar(P, x - half, x + half), S(x, -m.e).L(x, -m.e - drop)]


def half_bar(P): return P.nw * 0.17 + 0.12 * P.W


@mark(0x5B7, "bot")
def m_patah(P): return [bar(P, -half_bar(P), half_bar(P))]


@mark(0x5B8, "bot")
def m_qamats(P): return tee(P, 0, half_bar(P), M(P).d * 0.95)


@mark(0x5C7, "bot")
def m_qamatsqatan(P): return tee(P, 0, half_bar(P), M(P).d * 1.55)


def hataf(P, st, half):
    m = M(P); x = half + m.e + P.xh * 0.085 + m.r
    c = (x + m.r - half - m.e) / 2
    return _move(st + [Dot(x, -m.r, m.r), Dot(x, -m.r - m.d, m.r)], -c)


@mark(0x5B2, "bot")
def m_hatafpatah(P): return hataf(P, m_patah(P), half_bar(P))


@mark(0x5B3, "bot")
def m_hatafqamats(P): return hataf(P, m_qamats(P), half_bar(P))


@mark(0x5BD, "bot")
def m_meteg(P): m = M(P); return [S(0, -m.e).L(0, -m.e - m.d * 1.15)]


@mark(0x5BC, "dag")
def m_dagesh(P): return [Dot(0, 0, dag_r(P))]


@mark(0x5B9, "hol")
def m_holam(P): return [Dot(0, M(P).r, M(P).r)]


@mark(0x5BA, "hol")
def m_holamhaser(P): return [Dot(-P.nw * 0.16, M(P).r, M(P).r)]


@mark(0x5C1, "shin")
def m_shindot(P): return [Dot(0, M(P).r, M(P).r)]


@mark(0x5C2, "sin")
def m_sindot(P): return [Dot(0, M(P).r, M(P).r)]


@mark(0x5C4, "top")
def m_upperdot(P): return [Dot(0, M(P).r, M(P).r)]


@mark(0x5BF, "top")
def m_rafe(P): e = M(P).e; return [S(-half_bar(P), e).L(half_bar(P), e)]


@mark(0xFB1E, "top")
def m_varika(P):
    m = M(P); a = m.s * 0.55
    return [S(-a, m.e + a * 0.8).C(-a * 0.7, m.e - a * 0.25, a * 0.7, m.e - a * 0.25, a, m.e + a * 0.8)]


# Emphasised sheva and dagesh (new in Unicode 18): the same signs, clearly bolder.
@mark(0x5C8, "bot")
def m_shevana(P):
    m = M(P); r = m.r * 1.45; d = 2 * r + P.xh * 0.085
    return [Dot(0, -r, r), Dot(0, -r - d, r)]


@mark(0x5C9, "dag")
def m_dageshhazaq(P): return [Dot(0, 0, dag_r(P) * 1.45)]


# Accents of the Bible text. h is the full height, y0 the lowest centre line.
def frame(P, above):
    m = M(P); h = m.s
    return m, h, (m.e if above else -m.e - h)


def etnahta(P, up):
    """A stem that splits into two legs. up=False: legs down (etnahta); up=True: arms up (atnah hafukh)."""
    m, h, y = frame(P, False); a = h * 0.44; f = (lambda v: y + h - (v - y)) if up else (lambda v: v)
    return [S(0, f(y + h)).L(0, f(y + h * 0.58)), S(-a, f(y)).C(-a, f(y + h * 0.77), a, f(y + h * 0.77), a, f(y))]


@mark(0x591, "bot")
def m_etnahta(P): return etnahta(P, False)


@mark(0x5A2, "bot")
def m_atnahhafukh(P): return etnahta(P, True)


@mark(0x5AA, "bot")
def m_yerahbenyomo(P):
    m, h, y = frame(P, False); a = h * 0.42
    return [S(0, y).L(0, y + h * 0.42), S(-a, y + h).L(0, y + h * 0.42).L(a, y + h)]


@mark(0x592, "top")
def m_segolta(P): return dots(P, [(-0.5, 0), (0.5, 0), (0, 0.87)], M(P).r)


@mark(0x593, "top")
def m_shalshelet(P):
    m, h, y = frame(P, True); a = h * 0.24; s = S(a, y); st = h * 0.42
    for i, x in enumerate((-a, a, -a, a), 1):
        s.L(x, y + st * i)
    return [s]


@mark(0x594, "top")
def m_zaqefqatan(P): return dots(P, [(0, 0), (0, 1)], M(P).r)


@mark(0x595, "top")
def m_zaqefgadol(P):
    m = M(P); x = m.d * 0.5
    return _move(dots(P, [(0, 0), (0, 1)], m.r), x) + [S(-x, m.e).L(-x, m.d + 2 * m.r - m.e)]


def bend(P, above, lean, out):
    """A short curved stroke. lean: which way its upper end points; out: which way the curve bulges."""
    m, h, y = frame(P, above); a = h * 0.30
    return S(a * lean, y + h).C(a * lean + a * 1.3 * out * 0.55, y + h * 0.60, -a * lean + a * 1.3 * out * 0.55, y + h * 0.22, -a * lean, y)


@mark(0x596, "bot")
def m_tipeha(P): return [bend(P, False, -1, -1)]


@mark(0x5AD, "botr")
def m_dehi(P): return [bend(P, False, -1, -1)]


@mark(0x5A5, "bot")
def m_merkha(P): return [bend(P, False, 1, 1)]


@mark(0x5A6, "bot")
def m_merkhakefula(P):
    g = M(P).e * 2 + P.xh * 0.10
    return _move([bend(P, False, 1, 1)], -g / 2 - g * 0.12) + _move([bend(P, False, 1, 1)], g / 2 + g * 0.12)


@mark(0x59B, "bot")
def m_tevir(P):
    m = M(P); s = _move([bend(P, False, 1, 1)], m.d * 0.42)
    return s + [Dot(-m.d * 0.52, -m.r, m.r)]


@mark(0x597, "top")
def m_revia(P):
    m = M(P); a = m.r * 0.95
    s = S(0, m.e).L(a, m.e + a).L(0, m.e + 2 * a).L(-a, m.e + a).L(0, m.e); s.p.close()
    return [s, Dot(0, m.e + a, a * 0.8)]


def wave(P, back):
    m, h, y = frame(P, True); a = h * 0.72; f = -1 if back else 1
    s = S(-a * f, y + h * 0.10).C(-a * f * 1.05, y + h * 0.85, -a * f * 0.35, y + h * 0.95, 0, y + h * 0.45)
    return [s.C(a * f * 0.35, y - h * 0.05, a * f * 1.05, y + h * 0.05, a * f, y + h * 0.80)]


@mark(0x598, "top")
def m_zarqa(P): return wave(P, False)


@mark(0x5AE, "topl")
def m_zinor(P): return wave(P, False)


@mark(0x599, "topl")
def m_pashta(P): return [bend(P, True, -1, 1)]


@mark(0x5A8, "top")
def m_qadma(P): return [bend(P, True, -1, 1)]


@mark(0x59C, "top")
def m_geresh(P): return [bend(P, True, 1, -1)]


@mark(0x59D, "topr")
def m_gereshmuqdam(P): return [bend(P, True, 1, -1)]


@mark(0x59E, "top")
def m_gershayim(P):
    g = M(P).e * 2 + P.xh * 0.10
    return _move([bend(P, True, 1, -1)], -g * 0.62) + _move([bend(P, True, 1, -1)], g * 0.62)


def angle(P, above):
    m, h, y = frame(P, above); a = h * 0.32
    return [S(a, y + h).L(-a, y + h / 2).L(a, y)]


@mark(0x59A, "botr")
def m_yetiv(P): return angle(P, False)


@mark(0x5A4, "bot")
def m_mahapakh(P): return angle(P, False)


@mark(0x5AB, "top")
def m_ole(P): return angle(P, True)


def ring_(P, cx, cy, r):
    return S(cx + r, cy).arc(cx, cy, r, r, 0, 360, join=False)


def loop_r(P): return M(P).e + P.xh * 0.060


def telisha(P, x, lean):
    """A small ring on a leg."""
    m = M(P); r = loop_r(P); y = m.e + r * 1.5
    s = ring_(P, x, y + r * 0.5, r); s.p.close()
    return [s, S(x + lean * r * 0.72, y - r * 0.2).L(x + lean * r * 1.5, m.e)]


@mark(0x5A0, "topr")
def m_telishagedola(P): return telisha(P, 0, -1)


@mark(0x5A9, "topl")
def m_telishaqetana(P): return telisha(P, 0, 1)


@mark(0x59F, "top")
def m_qarneypara(P):
    x = loop_r(P) + M(P).e + P.xh * 0.13
    return telisha(P, -x, 1) + telisha(P, x, -1)


@mark(0x5A1, "top")
def m_pazer(P):
    m, h, y = frame(P, True); a = h * 0.42; yb = y + h * 0.40
    return [S(-a, y + h * 1.12).L(-a, y), S(-a, yb).L(a * 0.3, yb).C(a, yb, a, yb + h * 0.2, a, y + h * 1.12)]


def ell(P, above):
    m, h, y = frame(P, above); a = h * 0.46
    return [S(a, y + h).L(a, y).L(-a, y)]


@mark(0x5A3, "bot")
def m_munah(P): return ell(P, False)


@mark(0x5AC, "top")
def m_iluy(P): return ell(P, True)


@mark(0x5A7, "bot")
def m_darga(P):
    m, h, y = frame(P, False); a = h * 0.36
    return [S(a, y + h).L(-a, y + h).L(a, y + h * 0.36).C(a * 1.05, y, a * 0.1, y, -a, y)]


@mark(0x5AF, "top")
def m_masora(P):
    r = loop_r(P) * 1.15; s = ring_(P, 0, M(P).e + r, r); s.p.close()
    return [s]


# ---------------------------------------------------------------- putting marks on letters
def anchors(name, P, st, given):
    """Every anchor of a letter, as drawn: {class: (x, y)}."""
    from accents import _bounds
    T = height(P); up = T + P.xh * 0.085; g = P.xh * 0.085
    x0, y0, x1, y1 = _bounds(st); mid = (x0 + x1) / 2
    a = dict(bot=(mid, 0), top=(mid, T), dag=(mid, T / 2), hol=(x0 + P.w * 0.3, T), shin=(x1, T), sin=(x0, T))
    a.update(given)
    a = {c: (x, up if c in ("top", "hol", "shin", "sin") else y - g if c == "bot" else y) for c, (x, y) in a.items()}
    a.setdefault("topl", (min(x0, a["top"][0]), up)); a.setdefault("topr", (max(x1, a["top"][0]), up))
    a.setdefault("botr", (x1, a["bot"][1]))
    return a


def compose(base, marks):
    """Unicode's ready-made pairs: the letter with its marks in the same places the font's anchors give."""
    def fn(P):
        st, given = LETTERS[hname(base)][1](P)
        at = anchors(hname(base), P, st, given); out = list(st)
        for u in marks:
            _, cls, mf = MARKS[hname(u)]
            out += _move(mf(P), *at[cls])
        return out, given
    return fn


COMPOSED = {}            # name -> base name: spaced as the base letter


def _composed():
    import unicodedata
    for u in (0xFB1D, 0xFB1F, *range(0xFB2A, 0xFB4F)):
        d = unicodedata.normalize("NFD", chr(u))
        if len(d) < 2:
            continue
        LETTERS[hname(u)] = (u, compose(ord(d[0]), [ord(c) for c in d[1:]]))
        COMPOSED[hname(u)] = hname(ord(d[0]))


_composed()
del COMPOSED[hname(0xFB35)]       # vav with a dot in it is wider than vav: the dot stands on its left

ACCEPTED = {"a sharp corner in bold, drawn like the corners of Arbux Sans's Z, N and M": ["uni05E6", "uniFB46", "uni05A7"], "the inner side of a very small curve": ["uni0596", "uni05AD", "uni05A5", "uni05A6", "uni059B"]}      # looked at zoomed in (qa_zoom.py)
