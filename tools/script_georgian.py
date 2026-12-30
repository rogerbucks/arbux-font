"""Arbux Georgian: original drawings for the whole Georgian script. A preview (tools/build_script.py) until native readers approve it.

Four alphabets: Mkhedruli (everyday), Mtavruli (its capitals, for headings and emphasis), and the historic Asomtavruli and Nuskhuri.
Mtavruli letters are the Mkhedruli drawings stretched between the baseline and capital height, so the two cannot drift apart.
"""
import math
import skia
from script_parts import foot, stem, cup, hump, move, scaled
from skeleton import S, Dot, ring, _se
from glyphs import G

LETTERS, MARKS, COMPOSED, SIDES = {}, {}, {}, {}
KERNED = [*range(0x10D0, 0x10FB), *range(0x1C90, 0x1CBB), *range(0x10A0, 0x10C6), *range(0x2D00, 0x2D26)]


def kerned(a, b):
    """Only letters of one alphabet stand side by side."""
    alphabet = lambda u: (u >= 0x10D0) + (u >= 0x1C90) + (u >= 0x2D00)
    return alphabet(a) == alphabet(b)


# Crowded letters take only this part of the weight that bold adds. Mtavruli letters stand in for their Mkhedruli twins, a little lighter.
DENSE = {0x10D2: .8, 0x10D3: .8, 0x10D6: .8, 0x10DB: .85, 0x10DC: .85, 0x10DF: .7, 0x10E0: .8, 0x10E4: .7, 0x10E8: .7, 0x10E9: .8, 0x10EA: .8,
         0x10EC: .7, 0x10ED: .8, 0x10F0: .45, 0x10F1: .45, 0x10F4: .6, 0x10F5: .55, 0x10F6: .5, 0x10F9: .8, 0x10B8: .8, 0x10BC: .8, 0x10C5: .65,
         0x2D01: .8, 0x2D25: .85}


def slimmed(u, st, P):
    k = DENSE.get(u, 1) if not 0x1C90 <= u <= 0x1CBF else .82 * DENSE.get(u - 0xBC0, 1.1)
    for s in st:
        if not isinstance(s, Dot) and s.wf == 1:
            s.wf = min(1.0, (72 + k * (P.W - 72)) / P.W)
    return st


def add(u, fn, side=None):
    n = f"uni{u:04X}"; LETTERS[n] = (u, lambda P: (slimmed(u, fn(P), P), {}))
    if side:
        SIDES[n] = side


def height(P): return P.xh


def anchors(*a): return {}


class Z:
    """Heights of the centre line. B, X, A, D: base, waist, ascender and descender; U, T: base and waist of a round shape.
    q: width of a bowl. h: width of one of several arches side by side."""
    def __init__(s, P):
        s.P = P; s.B, s.X, s.A, s.D, s.C = P.w, P.xh - P.w, P.asc - P.w, P.desc + P.w, P.cap - P.w
        s.U, s.T = s.B - P.ov, s.X + P.ov; s.q = P.nw * 1.06; s.h = P.nw * 0.74; s.up = s.A - s.X; s.heavy = max(0, P.W - 72)
        s.R = s.T - s.heavy * 0.75      # top of a bowl that stands under a roof: lower in bold, so the two stay apart

    def y(s, t): return s.B + t * (s.X - s.B)

    def c(s, t): return s.B + t * (s.C - s.B)

    def o(s, x, y0, y1, w):
        """A ring from y0 to y1 with its left edge at x."""
        return ring(x + w / 2, (y0 + y1) / 2, w / 2, (y1 - y0) / 2, s.P.n)

    def start(s, cx, cy, rx, ry, a0, a1):
        return S(*_se(cx, cy, rx, ry, math.radians(a0), s.P.n)).arc(cx, cy, rx, ry, a0, a1, s.P.n, join=False)

    def over(s, st, x, w, top, y, ry=None):
        """Carry a stroke that goes up at x over an arch and down at x + w to y."""
        ry = ry or min(w * 0.62, (top - y) * 0.9); return st.L(x, top - ry).arc(x + w / 2, top - ry, w / 2, ry, 180, 0, s.P.n).L(x + w, y)

    def under(s, st, x, w, bot, y, ry=None):
        """Carry a stroke that comes down at x round a bowl to the left (w < 0) or right, and up to y."""
        ry = ry or min(abs(w) * 0.62, (y - bot) * 0.9); a = (0, -180) if w < 0 else (180, 360)
        return st.L(x, bot + ry).arc(x + w / 2, bot + ry, abs(w) / 2, ry, *a, s.P.n).L(x + w, y)

    def tail(s, st, x, w, end=None):
        """The hook below the line: down at x, round to the left, up to the baseline."""
        return s.under(st, x, -w, s.D - s.P.ov, s.B - s.P.xh * 0.02 if end is None else end, ry=(s.B - s.D) * 0.72)

    def bowl(s, st, x, right, y0, y1, left, end):
        """From the point where a stroke stands at (x, y1): right, round a bowl down to y0, and up on the left to end."""
        r = (right - left) / 2; cx = right - r; ry = (y1 - y0) / 2; cy = y0 + ry
        return st.L(cx, y1).arc(cx, cy, r, ry, 90, -180, s.P.n).L(left, max(end, cy + 2))

    def tick(s, x, top, right, mid, xm):
        """The bent stroke on ka, pa and ha: down from (x, top), out to the right, back to (xm, mid)."""
        k = top - mid; y = mid + k * 0.42
        return S(x, top).C(x + (right - x) * 0.30, top - k * 0.26, right, y + k * 0.28, right, y).C(right, mid + k * 0.12, x + (right - x) * 0.62, mid, xm, mid)

    def lean(s, st, x, y0, y1, d):
        """End a leg at (x + d, y0), bent in like a bow; the leg comes down at x from y1."""
        return st.L(x, y1).C(x, y0 + (y1 - y0) * 0.45, x + d * 0.45, y0 + (y1 - y0) * 0.18, x + d, y0)


MKH = {}


def mkh(u):
    def deco(fn): MKH[u] = fn; return fn
    return deco


@mkh(0x10D0)
def an(z): q = z.q; return [z.under(S(0, z.y(.40)), 0, q, z.U, z.y(.42)).C(q, z.y(.74), q * .50, z.y(.70), q * .47, z.X)]


@mkh(0x10D1)
def ban(z): q = z.q; u = z.up; return [z.o(0, z.U, z.T, q), S(q * .20, z.A).C(q * .34, z.A - u * .40, q * .70, z.A - u * .50, q * .56, z.T)]


@mkh(0x10D2)
def gan(z):
    q = z.q; m = z.y(.47); r = q * .42; ry = (z.T - m) / 2
    return [z.o(0, z.D - z.P.ov, m, q), z.start(q * .50, m + ry, r, ry, 160, -90)]


def flow(z, st, x, w):
    """The left side of la, gha and da: down at x, under the letter and off to the right below the line; with the small stroke that meets it."""
    b = z.B - z.P.xh * .06; d = z.D + z.P.W * .1
    st.L(x, z.y(.46)).C(x, z.y(.16), x + w * .16, b, x + w * .46, b).C(x + w * .76, b, x + w * .94, b + (d - b) * .45, x + w * 1.04, d)
    return [st, S(x + w * .06, d + (b - d) * .48).C(x + w * .18, b - (b - d) * .12, x + w * .30, b, x + w * .48, b)]


@mkh(0x10D3)
def don(z):
    q = z.q; h = q * .60; rx = q * .92
    return flow(z, z.start(h / 2, z.y(.62), h / 2, z.T - z.y(.62), 0, 180), 0, h + rx * .92) + [z.o(h, z.y(.20) + z.heavy * .6, z.T, rx)]


@mkh(0x10D4)
def en(z): q = z.q * .94; return [z.tail(z.over(S(0, z.y(.60)), 0, q, z.T, z.B), q, q)]


@mkh(0x10D5)
def vin(z):
    q = z.q; m = z.y(.40); ry = (z.T - m) / 2; r = q * .45
    s = z.start(q * .50, m + ry, r, ry, 150, -90).L(q * .36, m); return [z.bowl(s, q * .36, q, z.D - z.P.ov, m, 0, z.B - z.P.xh * .02)]


@mkh(0x10D6)
def zen(z): q = z.q; m = z.y(.90); return [z.o(0, z.U, m, q), z.o(q * .03, m, z.A + z.P.ov, q * .76)]


@mkh(0x10D7)
def tan(z):
    q = z.q * .90; v = q * .86
    return [z.o(0, z.U, z.T, q), z.lean(z.over(S(q, z.y(.5)), q, v, z.T, z.y(.5)), q + v, z.B, z.y(.5), -q * .12)]


@mkh(0x10D8)
def in_(z):
    q = z.q * .92; s = S(q * .12, z.B).C(q * .04, z.y(.16), 0, z.y(.28), 0, z.y(.46)); return [z.lean(z.over(s, 0, q, z.T, z.y(.46)), q, z.B, z.y(.46), -q * .12)]


@mkh(0x10D9)
def kan(z): q = z.q; m = z.y(.36); return [z.bowl(z.tick(q * .50, z.X, q * .98, m, q * .34), q * .34, q, z.D - z.P.ov, m, 0, z.B - z.P.xh * .02)]


def arches(z, n, h, legs):
    """n arches from the left: the first stroke starts at the first inner stem. Returns [left arch, inner stems..., last arch]."""
    out = [z.over(S(i * h, z.y(.46)), i * h, h, z.T, z.y(.46)) for i in range(1, n - 1)]
    last = z.over(S((n - 1) * h, z.y(.46)), (n - 1) * h, h, z.T, z.y(.5))
    return [z.start(h / 2, z.y(.62), h / 2, z.T - z.y(.62), 0, 180), out, z.lean(last, n * h, legs, z.y(.5), -z.q * .12)]


@mkh(0x10DA)
def las(z): h = z.q * .70; a, b, c = arches(z, 3, h, z.y(.10)); return flow(z, a, 0, 3 * h * .84) + b + [c]


@mkh(0x10DB)
def man(z): q = z.q; return [z.o(0, z.U, z.R, q), z.start(q * .52, z.A - z.up * .62, q * .48, z.up * .62 + z.P.ov, 145, 0).L(q, z.y(.5))]


@mkh(0x10DC)
def nar(z): q = z.q; r = z.up * .55; return [z.o(0, z.U, z.R, q), S(0, z.y(.5)).L(0, z.A - r).C(0, z.A - r * .3, r * .3, z.A, r, z.A).L(q * .92, z.A)]


@mkh(0x10DD)
def on(z):
    h = z.q * .72; a, _, c = arches(z, 2, h, z.B); return [z.lean(a, 0, z.B, z.y(.5), z.q * .12), c]


@mkh(0x10DE)
def par(z): q = z.q; m = z.y(.63); return [z.bowl(z.tick(q * .34, z.A, q * .90, m, q * .42), q * .42, q * 1.02, z.U, m, 0, z.y(.36))]


@mkh(0x10DF)
def zhan(z):
    q = z.q; y = z.y(.86); m = z.y(.38)
    return [z.tail(S(q, z.X), q, q), S(q, z.X).L(0, y), S(q * .16, y + z.P.xh * .02).C(q * .22, z.y(.76), q * .60, z.y(.80), q * .60, z.y(.60)).C(q * .60, m + z.P.xh * .02, q * .32, m, 0, z.y(.46))]


@mkh(0x10E0)
def rae(z):
    h = z.q * .72; low = z.y(.92); g = lambda x: z.over(S(x, z.y(.40)), x, h, low, z.y(.40), ry=(low - z.y(.40)) * .8)
    s = S(z.q * .12, z.B).C(z.q * .04, z.y(.16), 0, z.y(.28), 0, z.y(.46)).C(0, z.y(1.05), h * .55, z.A - z.up * .22, h * 1.72, z.A)
    return [s, g(0), z.lean(g(h), 2 * h, z.B, z.y(.40), -z.q * .12)]


@mkh(0x10E1)
def san(z): q = z.q; return [z.under(S(0, z.A), 0, q, z.U, z.y(.42)).C(q, z.y(.74), q * .58, z.y(.70), q * .55, z.X)]


@mkh(0x10E2)
def tar(z): q = z.q * 1.16; return [z.o(0, z.D - z.P.ov, z.y(.92), q), stem(q / 2, z.X + z.up * .55, z.y(.22))]


@mkh(0x10E3)
def un(z):
    q = z.q * .76; x = z.q * .42
    return [S(0, z.X).C(x * .70, z.X, x, z.y(.88), x, z.y(.46)), z.tail(z.over(S(x, z.y(.46)), x, q, z.T, z.B), x + q, q + x * .6)]


@mkh(0x10E4)
def phar(z):
    q = z.q * .84; v = q * .96; m = z.y(.16); ry = (z.T - m) / 2; cx = q + v / 2; arm = q * 1.12 + z.heavy * .5
    return [z.o(0, z.y(.13) + z.heavy * .45, z.T, q), z.bowl(z.start(cx, m + ry, v / 2, ry, 180, -90).L(arm, m), arm, q + v, z.D - z.P.ov, m, q * .56, z.B - z.P.xh * .11 - z.heavy * .5)]


@mkh(0x10E5)
def khar(z): q = z.q; return [z.tail(S(q, z.A), q, q), z.start(q * .5, z.y(.585), q * .5, z.T - z.y(.585), 186, 12).L(q, z.y(.585))]


@mkh(0x10E6)
def ghan(z): h = z.q * .74; a, _, c = arches(z, 2, h, z.y(.12)); return flow(z, a, 0, 2 * h * .92) + [c]


@mkh(0x10E7)
def qar(z): q = z.q * .94; return [z.tail(S(q, z.X), q, q, z.B - z.P.xh * .06), z.under(S(q * .06, z.X).C(0, z.y(.85), 0, z.y(.75), 0, z.y(.62)), 0, q, z.y(.30), z.y(.62))]


def twin(z, q, m):
    """The double arch above sha and tsa, on the side of the stem. m: +1 stem on the left, -1 on the right."""
    x0 = 0 if m > 0 else q; X = lambda t: x0 + m * t * q; top = z.A + z.P.ov; k = z.up; low = top - k * .56 + z.heavy * .9
    s = S(X(0), z.y(.5)).L(X(0), top - k * .62).C(X(0), top - k * .1, X(.12), top, X(.28), top).C(X(.46), top, X(.55), top - k * .16, X(.55), low)
    return [s, S(X(.55), low + 2).C(X(.55), top - k * .10, X(.66), top, X(.80), top).C(X(.92), top, X(1.02), top - k * .10, X(1.10), top - k * .26)]


@mkh(0x10E8)
def shin(z): q = z.q; return [z.o(0, z.U, z.R, q)] + twin(z, q, -1)


@mkh(0x10E9)
def chin(z):
    q = z.q * .96; r = z.up * .62
    return [z.start(q * .42, z.A - r, q * .42, r + z.P.ov, 35, 180).L(0, z.B), z.lean(z.over(S(0, z.y(.5)), 0, q, z.R, z.y(.5)), q, z.B, z.y(.5), -q * .10)]


@mkh(0x10EA)
def tsan(z):
    q = z.q * 1.10; m = z.y(.40); d = z.D - z.P.ov; ry = (m - d) / 2
    left = S(q * .10, z.X).C(0, z.y(.70), 0, z.y(.45), 0, z.y(.2)).L(0, d + ry).arc(q / 2, d + ry, q / 2, ry, 180, 360, z.P.n)
    return [left.arc(q / 2, d + ry, q / 2, ry, 0, 90, z.P.n, join=False).L(q * .44, m), z.tick(q * .52, z.X, q * .94, m, q * .44)]


@mkh(0x10EB)
def dzil(z): q = z.q; return [z.o(0, z.U, z.T, q), stem(q, z.A, z.y(.5))]


@mkh(0x10EC)
def tsil(z): q = z.q; return [z.o(0, z.U, z.R, q)] + twin(z, q, 1)


@mkh(0x10ED)
def char(z):
    q = z.q; m = z.y(.46); x = q * .54; r = (z.X - m) / 2
    main = S(x, z.A).L(x, z.y(.50)).C(x, z.y(.22), q, z.y(.26), q, z.y(-.04))
    return [z.tail(main, q, q), S(q * 1.06, z.X).L(r + q * .02, z.X).C(-q * .06, z.X, -q * .06, m, r + q * .02, m).L(x, m)]


@mkh(0x10EE)
def khan(z): q = z.q; return [z.o(0, z.U, z.T, q), stem(0, z.A, z.y(.5))]


@mkh(0x10EF)
def jan(z):
    q = z.q; x = q * .50
    return [z.tail(S(x, z.X + z.up * .55).L(x, z.y(.60)).C(x, z.y(.30), q, z.y(.34), q, z.y(.0)), q, q * .96), S(0, z.y(.98)).L(q, z.y(.76))]


def comb(z, x, right):
    """The right side of ha: two bent strokes above a bowl."""
    a, b = z.y(1.0), z.y(.50); ry = (a - b) / 2; r = right * .36
    s = z.tick(x, z.A, right * .92, a, right * .54).L(right * .56, a).arc(right * .56, b + ry, r, ry, 90, -90, z.P.n).L(right * .52, b)
    return s


@mkh(0x10F0)
def hae(z): q = z.q; return [z.bowl(comb(z, q * .38, q), q * .52, q, z.U, z.y(.50), 0, z.y(.28))]


@mkh(0x10F1)
def he(z):
    q = z.q * 1.26; b = z.y(.50); ry = (b - z.U) / 2
    s = S(q * .06, z.A).C(0, z.y(1.0), 0, z.y(.9), 0, z.y(.6)).L(0, z.U + ry).arc(q / 2, z.U + ry, q / 2, ry, 180, 450, z.P.n).L(q * .52, b)
    return [s, comb(z, q * .48, q)]


@mkh(0x10F2)
def hie(z):
    q = z.q; m = z.y(.24); return [z.o(q * .03, m, z.T, q * .94), S(0, z.B).C(q * .30, z.B, q * .28, m, q * .5, m).C(q * .72, m, q * .70, z.B, q, z.B)]


@mkh(0x10F3)
def we(z): q = z.q; m = z.y(.40); return [z.bowl(S(0, z.X).L(q * .92, z.X).L(q * .42, m), q * .42, q, z.D - z.P.ov, m, 0, z.B - z.P.xh * .02)]


@mkh(0x10F4)
def har(z):
    q = z.q; m = z.y(.40); r = z.up * .55
    s = S(q * .92, z.A).C(q * .40, z.A + z.P.ov * 2, q * .10, z.A - r * .2, q * .10, z.y(1.02)).C(q * .10, z.y(.80), q * .90, z.y(.86), q * .90, z.y(.62)).C(q * .90, z.y(.46), q * .7, m, q * .36, m)
    return [z.bowl(s, q * .36, q, z.D - z.P.ov, m, 0, z.B - z.P.xh * .02)]


@mkh(0x10F5)
def hoe(z):
    q = z.q; t = z.A + z.P.ov; a = z.y(1.0); ry = (t - a) / 2; m = z.y(.56)
    s = S(q * 1.34, a).L(q * .46, a).arc(q * .46, a + ry, q * .42, ry, 270, 90, z.P.n).L(q * .60, t).arc(q * .60, t - ry, q * .40, ry, 90, 0, z.P.n).L(q, z.y(.28))
    return [z.o(0, z.U, m, q), s, S(q * 1.34, m).L(q * .5, m)]


@mkh(0x10F6)
def fi(z):
    q = z.q * .82
    return [z.o(0, z.U, z.T, q), z.o(q, z.U, z.T, q), S(q * 1.42, z.A).C(q * 1.10, z.A, q, z.A - z.up * .3, q, z.X).L(q, z.B).C(q, z.D + (z.B - z.D) * .25, q * .9, z.D, q * .58, z.D)]


def turned_s(z, top, bot, q, end):
    """The reversed s of yn: hook from the left over the top, across, and a bowl that ends on the right."""
    m = (top + bot) / 2; ru = (top - m) / 2; cx = q / 2; r = q * .47; cy = top - ru; lo = bot + ru
    s = z.start(cx, cy, r, ru, 184, 0).C(cx + r, m + ru * .25, cx + r * .35, m + ru * .12, cx, m).C(cx - q * .5 * .35, m - ru * .12, 0, lo + ru * .75, 0, lo)
    return [s.arc(cx, lo, q / 2, ru, 180, 360, z.P.n).L(q, max(end, lo + 2))]


mkh(0x10F7)(lambda z: turned_s(z, z.T, z.D - z.P.ov, z.q, z.B))


def mirror(st, w):
    m = skia.Matrix(); m.setAll(-1, 0, w, 0, 1, 0, 0, 0, 1)
    for s in st:
        s.p.transform(m)
    return st


mkh(0x10F8)(lambda z: mirror(qar(z), z.q * .94))


@mkh(0x10F9)
def turned_gan(z):
    q = z.q; m = z.y(.28); d = z.D - z.P.ov; ry = (m - d) / 2
    return [z.o(0, m, z.T, q), z.start(q * .52, d + ry, q * .42, ry, 90, 368)]


@mkh(0x10FA)
def ain(z):
    q = z.q; m = z.y(.12); ry = (z.T - m) / 2
    return [z.start(q / 2, m + ry, q / 2, ry, 32, 266).L(q * .50, z.y(.05)), S(q * .08, z.B - z.P.xh * .16).L(q * .98, z.y(.17))]


@mkh(0x10FD)
def aen(z):
    P = z.P; q = z.q; return mirror(turned_s(z, z.A + P.ov, z.U, q, z.y(.34)), q)


@mkh(0x10FE)
def hard(z):
    q = z.q; return [z.o(0, z.U, z.y(.80), q), S(-q * .10, z.X).C(q * .22, z.X, q * .60, z.y(.92), q * .86, z.y(.69)), S(q * 1.12, z.X).C(q * .72, z.X, q * .40, z.y(.92), q * .12, z.y(.69))]


mkh(0x10FF)(lambda z: [z.o(0, z.U, z.T, z.q)])

for _u, _f in MKH.items():
    add(_u, lambda P, f=_f: f(Z(P)))


# ---------------------------------------------------------------- Mtavruli: Mkhedruli between the baseline and capital height
def tall(f):
    """Every letter fills the capital height. The stretch is measured on the centre lines, so strokes keep their thickness."""
    def g(P):
        st = f(Z(P)); b = [s.p.computeTightBounds() for s in st]; lo = min(x.top() for x in b); hi = max(x.bottom() for x in b)
        ov = P.ov * .7; k = (P.cap - P.W + 2 * ov) / (hi - lo); m = skia.Matrix(); m.setAll(1.08, 0, 0, 0, k, P.w - ov - lo * k, 0, 0, 1)
        for s in st:
            s.p.transform(m)
        return st
    return g


for _u, _f in MKH.items():
    add(_u + 0xBC0, tall(_f))


@lambda f: add(0x10FB, f, 0.8)
def paragraph(P):
    r = P.w * 1.15; return [Dot(r, P.xh * .16 + r * .2, r), Dot(r, P.xh * .84 - r * .2, r), Dot(r + P.xh * .52, P.xh * .5, r)]


add(0x10FC, lambda P: scaled(nar(Z(P)), 0.62, 0, P.cap - 0.62 * P.asc + P.w * 0.2, 0.74 * (72 + .6 * (P.W - 72)) / P.W), 0.6)

# ---------------------------------------------------------------- Asomtavruli: round letters between the baseline and capital height


def aso(u):
    def deco(fn): add(u, lambda P: fn(Z(P), P.capw * .94, Z(P).c)); return fn
    return deco


def u_(z, w, c, x, yl, yr, bot=0, s=None):
    """A capital cup from yl at x down to bot and up at x + w to yr (all in parts of the capital height)."""
    b = c(bot) - (z.P.ov if bot == 0 else 0); return z.under(s or S(x, c(yl)), x, w, b, c(yr), ry=z.P.cap * (.30 if bot == 0 else .24))


@aso(0x10A0)
def Aan(z, w, c):
    r = (c(1) - z.U) / 2; return [foot(0, w, c(1)), S(w * .62, c(1)).C(w * .18, c(1), 0, c(.80), 0, c(.48)).C(0, c(.14), w * .22, z.U, w * .60, z.U).C(w * .76, z.U, w * .88, c(.02), w, c(.05))]


@aso(0x10A1)
def Aban(z, w, c): return [u_(z, w, c, 0, 1, .7, .36, S(w * .10, c(1)).C(0, c(.92), 0, c(.84), 0, c(.74))), S(w, c(1)).L(w, c(0)).L(w * 1.32, c(0))]


@aso(0x10A2)
def Agan(z, w, c): return [S(0, c(.62)).L(0, c(1)).L(w * .76, c(1)).L(w * .76, c(0)).L(w * 1.08, c(0))]


@aso(0x10A3)
def Adon(z, w, c): return [z.o(0, z.U, c(.70), w * 1.04), stem(w * .52, c(1), c(.70)), foot(w * .04, w, c(1))]


@aso(0x10A4)
def Aen(z, w, c): return [S(0, c(.62)).L(0, c(1)).L(w * .78, c(1)).L(w * .78, c(0))]


@aso(0x10A5)
def Avin(z, w, c): return Aen(z, w, c) + [S(w * .78, c(.56)).L(w * 1.26, c(.56)).L(w * 1.26, c(.24))]


@aso(0x10A6)
def Azen(z, w, c): return [z.o(0, z.U, c(.64), w), S(-w * .36, c(1)).L(0, c(1)).L(0, c(.3))]


@aso(0x10A7)
def Atan(z, w, c):
    return [S(w, c(1)).L(w * .56, c(1)).C(w * .16, c(1), 0, c(.80), 0, c(.5)).C(0, c(.20), w * .16, c(0), w * .56, c(0)).L(w, c(0)).L(w, c(1)), S(w, c(.56)).L(w * 1.42, c(.56)).L(w * 1.42, c(.28))]


@aso(0x10A8)
def Ain(z, w, c): return [S(0, c(1)).L(w * .52, c(1)).L(w * .52, c(0))]


@aso(0x10A9)
def Akan(z, w, c): return [stem(0, c(1), c(.5)), z.o(0, c(.16), c(.84), w), stem(w, c(.5), c(0))]


@aso(0x10AA)
def Alas(z, w, c): h = w * .54; return move([z.o(0, z.U, c(.64), w), S(-h, c(.66)).L(-h, c(1)).L(0, c(1)).L(0, c(.3))], h)


@aso(0x10AB)
def Aman(z, w, c): return [z.o(0, z.U, c(.62), w), S(w * .04, c(1)).L(w, c(1)).L(w, c(.3)), foot(w * .5, w * 1.38, c(.62))]


@aso(0x10AC)
def Anar(z, w, c): return [S(w * .96, c(1)).L(0, c(1)).L(0, c(0)), z.over(S(0, c(.40)), 0, w, c(.66), c(0), ry=z.P.cap * .22)]


@aso(0x10AD)
def Aon(z, w, c): w *= 1.10; return [z.o(0, z.U, c(1) + z.P.ov, w), S(w * .66, c(.05)).C(w * .72, c(-.20), w * 1.28, c(-.20), w * 1.26, c(.10))]


@aso(0x10AE)
def Apar(z, w, c): return [u_(z, w, c, 0, 1, 1, 0, S(-w * .38, c(1)).L(0, c(1)))]


@aso(0x10AF)
def Azhar(z, w, c): return [u_(z, w, c, 0, 1, .7, .36, S(w * .30, c(1)).C(w * .08, c(1), 0, c(.90), 0, c(.74))), foot(-w * .06, w * .54, c(1)), stem(w, c(1), c(0))]


@aso(0x10B0)
def Arae(z, w, c):
    h = w * .82; return [u_(z, h, c, 0, .42, .35), stem(h, c(1), c(.3)), z.lean(z.over(S(h, c(.4)), h, h * .86, c(.66), c(.40), ry=z.P.cap * .20), h * 1.86, c(.16), c(.40), -h * .14)]


@aso(0x10B1)
def Asan(z, w, c): return [u_(z, w, c, 0, 1, .30).C(w, c(.52), w * .88, c(.62), w * .66, c(.68))]


@aso(0x10B2)
def Atar(z, w, c):
    r = (c(1) - c(.42)) / 2; return [S(w * .98, c(0)).L(0, c(0)).L(0, c(1)).L(w * .5, c(1)).arc(w * .5, c(1) - r, w * .48, r, 90, -90, z.P.n).L(0, c(.42))]


@aso(0x10B3)
def Aun(z, w, c): w *= 1.10; return [z.o(0, z.U, c(1) + z.P.ov, w), S(w * .60, c(.0)).C(w * 1.02, c(.05), w * 1.08, c(-.24), w * .70, c(-.23))]


@aso(0x10B4)
def Aphar(z, w, c): w *= 1.20; return [z.o(0, c(.14), c(.86), w), stem(w / 2, c(1), c(0))]


@aso(0x10B5)
def Akhar(z, w, c): w *= 1.02; return [stem(w / 2, c(1), c(0)), foot(0, w, c(.62))]


@aso(0x10B6)
def Aghan(z, w, c): return [z.over(S(0, c(0)), 0, w, c(1) + z.P.ov, c(0), ry=z.P.cap * .32)]


@aso(0x10B7)
def Aqar(z, w, c): return [u_(z, w, c, 0, 1, .7, .36, S(w * .12, c(1)).C(0, c(.92), 0, c(.84), 0, c(.74))), stem(w, c(1), c(0))]


@aso(0x10B8)
def Ashin(z, w, c): return [u_(z, w, c, 0, 1, .7, .47), z.under(S(w, c(1)), w, -w * .92, z.U, c(.17), ry=z.P.cap * .15)]


@aso(0x10B9)
def Achin(z, w, c): return [stem(0, c(1), c(0)), z.over(S(0, c(.40)), 0, w, c(.62), c(0), ry=z.P.cap * .22)]


@aso(0x10BA)
def Atsan(z, w, c): r = (c(1) - z.U + z.P.ov) / 2; return [z.start(w * .54, z.U + r, w * .54, r, 40, 306), stem(w * 1.0, c(.42), c(0))]


@aso(0x10BB)
def Adzil(z, w, c): return [z.o(0, z.U, c(.64), w), stem(w, c(1), c(.3)), S(w * .5, c(.64)).L(w * 1.48, c(.64)).L(w * 1.48, c(0))]


@aso(0x10BC)
def Atsil(z, w, c):
    r = (c(1) - c(.50)) / 2; return [S(0, c(0)).L(0, c(1)).L(w * .5, c(1)).arc(w * .5, c(1) - r, w * .48, r, 90, -90, z.P.n).L(0, c(.50)), S(0, c(.15)).L(w * .78, c(.15)).L(w * .78, c(0))]


add(0x10BD, lambda P: G["S"][1](P)[0])


@aso(0x10BE)
def Akhan(z, w, c): return [S(0, c(1)).L(0, c(0)).L(w * 1.04, c(0)), S(0, c(.40)).L(w * .5, c(.40)).C(w * .88, c(.40), w, c(.52), w, c(.72)).L(w, c(1))]


@aso(0x10BF)
def Ajan(z, w, c): return [foot(-w * .06, w * 1.12, c(1)), S(w * .04, c(1)).L(w * 1.08, c(0)), S(w * 1.02, c(1)).L(-w * .02, c(0))]


@aso(0x10C0)
def Ahae(z, w, c): h = w * .54; return move([u_(z, w, c, 0, 1, .30, 0, S(-h, c(.66)).L(-h, c(1)).L(0, c(1))).C(w, c(.48), w * .92, c(.56), w * .74, c(.60))], h)


@aso(0x10C1)
def Ahe(z, w, c): h = w * .86; return [stem(0, c(1), c(0)), z.over(S(0, c(.40)), 0, h, c(.66), c(.32), ry=z.P.cap * .20).L(h * 1.44, c(.32))]


@aso(0x10C2)
def Ahie(z, w, c):
    y = c(.86); r = (y - z.U) / 2; return [S(w * .06, c(1)).L(w * .06, y).L(w * .40, y).arc(w * .40, y - r, w * .60, r, 90, -90, z.P.n).C(w * .22, z.U, w * .10, c(.02), 0, c(.06))]


@aso(0x10C3)
def Awe(z, w, c): return move([u_(z, w, c, 0, 1, .7, .36, S(-w * .30, c(.80)).L(0, c(.80))), stem(w, c(1), c(0))], w * .3)


@aso(0x10C4)
def Ahar(z, w, c): return [u_(z, w, c, 0, 1, 1, .42), stem(w / 2, c(.42), c(0))]


@aso(0x10C5)
def Ahoe(z, w, c):
    v = w * .78; t = c(1) + z.P.ov; a = c(.65); m = c(.34); r1 = (t - a) / 2; r2 = (m - z.U) / 2
    s = S(v * .08, a).L(v * 1.5, a).arc(v * 1.5, a + r1, v * .5, r1, -90, 180, z.P.n).L(v, c(.3)).L(v, z.U + r2)
    return [s.arc(v * .5, z.U + r2, v * .5, r2, 0, -270, z.P.n).L(v * 1.86, m).L(v * 1.86, c(.14))]


@aso(0x10C7)
def Ayn(z, w, c): return turned_s(z, c(1) + z.P.ov, z.U, w, c(.30))


add(0x10CD, lambda P: G["Z"][1](P)[0])

# ---------------------------------------------------------------- Nuskhuri: small letters of the church books, drawn upright


def nus(u):
    def deco(fn): add(u, lambda P: fn(Z(P), P, P.nw, P.nw * .82)); return fn
    return deco


def corner(x0, x, y, y1, r):
    """A bar from x0 along y that turns down at x and runs to y1."""
    k = 1 if x > x0 else -1; return S(x0, y).L(x - k * r, y).C(x - k * r * .3, y, x, y - r * .3, x, y - r).L(x, y1)


def dn(z, x, w, y0):
    """A stem from y0 that turns to the right below the line."""
    r = (z.B - z.D) * .75; return S(x, y0).L(x, z.D + r).C(x, z.D + r * .2, x + w * .22, z.D, x + w * .5, z.D).L(x + w, z.D + r * .10)


def curl(z, st, x, w):
    """The same turn to the left."""
    r = (z.B - z.D) * .75; return st.L(x, z.D + r).C(x, z.D + r * .2, x - w * .20, z.D, x - w * .45, z.D).L(x - w, z.D)


@nus(0x2D00)
def nan(z, P, q, h): return move([corner(-q * .40, 0, z.X, z.B, P.xh * .16).L(q * .94, z.B), hump(P, 0, q, z.y(.52))], q * .4)


@nus(0x2D01)
def nban(z, P, q, h): return [cup(P, 0, q, z.X), z.under(S(q, z.X), q, -q, z.D, z.D + (z.B - z.D) * .74 - z.heavy * 1.05 + 6, ry=(z.B - z.D) * (.72 - .26 * z.heavy / 56))]


@nus(0x2D02)
def ngan(z, P, q, h): return [stem(0, z.X, z.B), curl(z, hump(P, 0, q, None), q, q * .90)]


@nus(0x2D03)
def ndon(z, P, q, h):
    return [z.o(0, z.U, z.y(.86), q), S(q * .34, z.A).C(q * .34, z.y(1.0), q * .72, z.y(1.04), q * .90, z.y(.66)), foot(q * .06, q * .94, z.A)]


@nus(0x2D04)
def nen(z, P, q, h): return [stem(0, z.X, z.B), hump(P, 0, q, z.D)]


@nus(0x2D05)
def nvin(z, P, q, h): return [stem(0, z.X, z.B), hump(P, 0, h, z.D), hump(P, h, h, z.B)]


@nus(0x2D06)
def nzen(z, P, q, h): return move([z.o(0, z.U, z.T, q), corner(-q * .38, 0, z.A, z.y(.5), P.xh * .14)], q * .38)


@nus(0x2D07)
def ntan(z, P, q, h): return [z.o(0, z.U, z.T, h * 1.04), stem(h * 1.04, z.X, z.B), hump(P, h * 1.04, h, z.B)]


@nus(0x2D08)
def nin(z, P, q, h): return [corner(0, q * .56, z.X, z.B, P.xh * .16)]


@nus(0x2D09)
def nkan(z, P, q, h): return [stem(0, z.A, z.y(.5)), z.o(0, z.U, z.T, q), stem(q, z.y(.5), z.D)]


@nus(0x2D0A)
def nlas(z, P, q, h): return [stem(0, z.X, z.B), hump(P, 0, h, z.y(.5)), z.o(h, z.U, z.T, h), stem(2 * h, z.y(.5), z.B)]


@nus(0x2D0B)
def nman(z, P, q, h): return [z.o(0, z.U, z.y(.94), q), corner(q * .04, q, z.A, z.y(.45), P.xh * .20)]


@nus(0x2D0C)
def nnar(z, P, q, h): return [corner(q * .92, 0, z.A, z.B, P.xh * .20), hump(P, 0, q, z.B, z.y(.94))]


@nus(0x2D0D)
def non(z, P, q, h): return [cup(P, 0, h, z.X), stem(h, z.X, z.B), cup(P, h, h, None), stem(2 * h, z.X, z.B)]


@nus(0x2D0E)
def npar(z, P, q, h): return move([corner(-q * .40, 0, z.X, z.y(.45), P.xh * .16), cup(P, 0, q, None), stem(q, z.X, z.B)], q * .4)


@nus(0x2D0F)
def nzhar(z, P, q, h): return move([corner(-q * .40, 0, z.X, z.y(.45), P.xh * .16), cup(P, 0, q, None), stem(q, z.X, z.D)], q * .4)


@nus(0x2D10)
def nrae(z, P, q, h): return [cup(P, 0, h, z.X), stem(h, z.A, z.B), hump(P, h, h, z.B)]


@nus(0x2D11)
def nsan(z, P, q, h): return [cup(P, 0, q, z.A), stem(q, z.X, z.B)]


@nus(0x2D12)
def ntar(z, P, q, h): return [dn(z, 0, q * .92, z.X), z.start(q * .5, P.xh / 2, q * .5, P.xh / 2 - P.w + P.ov, 180, -180)]


@nus(0x2D13)
def nun(z, P, q, h): return [cup(P, 0, h, z.X), stem(h, z.X, z.B), cup(P, h, h, None), stem(2 * h, z.A, z.D)]


@nus(0x2D14)
def nphar(z, P, q, h): v = h * 1.02; return [z.o(0, z.U, z.T, v), z.o(v, z.U, z.T, v), stem(v, z.X, z.D)]


@nus(0x2D15)
def nkhar(z, P, q, h): return [stem(q * .5, z.A, z.D), foot(0, q, z.X)]


@nus(0x2D16)
def nghan(z, P, q, h): return [stem(0, z.X, z.B), hump(P, 0, q, z.B)]


@nus(0x2D17)
def nqar(z, P, q, h): return [cup(P, 0, q, z.X), stem(q, z.X, z.D)]


@nus(0x2D18)
def nshin(z, P, q, h): return [cup(P, 0, q, z.X), curl(z, S(q, z.X), q, q * .88)]


@nus(0x2D19)
def nchin(z, P, q, h): return [stem(0, z.A, z.D), hump(P, 0, q, z.B)]


@nus(0x2D1A)
def ntsan(z, P, q, h): return [dn(z, 0, q * .96, z.X), hump(P, 0, q, z.B)]


@nus(0x2D1B)
def ndzil(z, P, q, h): return [z.o(0, z.U, z.T, h), stem(h, z.A, z.B), hump(P, h, h, z.B)]


@nus(0x2D1C)
def ntsil(z, P, q, h): return [stem(0, z.X, z.D), hump(P, 0, h, z.B), hump(P, h, h, z.B)]


@nus(0x2D1D)
def nchar(z, P, q, h):
    r = P.xh * .16; s = S(0, z.X).L(0, z.B).L(q - r, z.B).C(q - r * .3, z.B, q, z.B - r * .3, q, z.B - r)
    return [s.C(q, z.D + P.xh * .02, q * .80, z.D, q * .56, z.D).L(q * .02, z.D), hump(P, 0, q, z.y(.50))]


@nus(0x2D1E)
def nkhan(z, P, q, h): return [dn(z, 0, q * .92, z.X), cup(P, 0, q, None), stem(q, z.X, z.B)]


@nus(0x2D1F)
def njan(z, P, q, h): q = q * 1.04; return [foot(0, q, z.X), S(q * .10, z.X).L(q, z.B), S(q * .92, z.X).L(-q * .08, z.D)]


@nus(0x2D20)
def nhae(z, P, q, h): s = hump(P, 0, h, None); cup(P, h, h, None, s=s); return [stem(0, z.X, z.B), s, stem(2 * h, z.X, z.B)]


@nus(0x2D21)
def nhe(z, P, q, h): return [stem(0, z.A, z.D), hump(P, 0, h, None).C(h, z.y(.40), h * 1.2, z.y(.36), h * 1.50, z.y(.36))]


@nus(0x2D22)
def nhie(z, P, q, h):
    r = (z.X - z.U) / 2; return [S(0, z.X).L(q * .46, z.X).arc(q * .46, z.X - r, q * .54, r, 90, -90, P.n).C(q * .16, z.U, 0, z.y(.10), 0, z.y(.40))]


@nus(0x2D23)
def nwe(z, P, q, h): return [cup(P, 0, q, z.X), stem(q, z.A, z.D)]


@nus(0x2D24)
def nhar(z, P, q, h): return [z.under(S(0, z.X), 0, q, z.y(.06), z.X, ry=P.xh * .40), stem(q * .5, z.y(.06), z.D)]


@nus(0x2D25)
def nhoe(z, P, q, h): return [z.o(0, z.U, z.T, h), corner(h * 1.9, h, z.A, z.B, P.xh * .20), hump(P, h, h, z.B)]


add(0x2D27, lambda P: turned_s(Z(P), Z(P).T, P.desc + P.w - P.ov, P.nw * .96, P.w)); add(0x2D2D, lambda P: G["z"][1](P)[0])

def zone(name, P):
    u = LETTERS[name][0]
    if name in SIDES:
        return None
    return ((0, P.cap), 1.30) if 0x1C90 <= u <= 0x1CBF or 0x10A0 <= u <= 0x10CD else ((0, P.xh), 1.20)

ACCEPTED = {"a sharp corner in bold, drawn like the corners of Arbux Sans's Z, N and M": "ჳᲳჍⴭ", "where two strokes meet": "ႭႳႿⴃⴟ"}      # looked at zoomed in (qa_zoom.py)
