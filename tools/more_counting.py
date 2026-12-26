"""Signs for counting: the 64 hexagrams, the signs of the Tai Xuan Jing, counting rods, tally marks and Kaktovik figures.

Hexagrams and tetragrams are solid bars, like the trigrams. The rest are strokes, so they get bolder with the text.
Imported in glyphs.py after more_signs.py.
"""
import extras
from accents import name_of
from glyphs import S
from more_shapes import shape, union
from more_symbols import add
from solid import rect

# ================================================================ hexagrams and tetragrams
WIDE = 280                                   # half the length of a bar


def bar(y, pieces, h):
    """A level bar round height y, whole or in two or three pieces."""
    gap = {1: 0, 2: 0.17 * 2 * WIDE, 3: 0.14 * 2 * WIDE}[pieces]
    w = (2 * WIDE - gap * (pieces - 1)) / pieces
    return union(rect(-WIDE + i * (w + gap), y - h / 2, -WIDE + i * (w + gap) + w, y + h / 2) for i in range(pieces))


def stack(uv, rows, step, h):
    """rows: from the top, the number of pieces in each bar."""
    shape(uv, lambda: union(bar(((len(rows) - 1) / 2 - i) * step, n, h) for i, n in enumerate(rows)))


# King Wen's order, each from the lowest line up: 1 a whole line, 0 a broken one
HEXAGRAMS = """111111 000000 100010 010001 111010 010111 010000 000010 111011 110111 111000 000111 101111 111101 001000 000100
100110 011001 110000 000011 100101 101001 000001 100000 100111 111001 100001 011110 010010 101101 001110 011100
001111 111100 000101 101000 101011 110101 001010 010100 110001 100011 111110 011111 000110 011000 010110 011010
101110 011101 100100 001001 001011 110100 101100 001101 011011 110110 010011 110010 110011 001100 101010 010101""".split()
for _i, _h in enumerate(HEXAGRAMS):
    stack(0x4DC0 + _i, [1 if c == "1" else 2 for c in reversed(_h)], 112, 62)
stack(0x1D300, [3], 0, 68)
for _i, _r in enumerate(((1, 3), (2, 3), (3, 1), (3, 2), (3, 3))):
    stack(0x1D301 + _i, _r, 185, 68)
for _i in range(81):
    stack(0x1D306 + _i, [_i // 3 ** k % 3 + 1 for k in (3, 2, 1, 0)], 160, 74)


# ================================================================ counting rods
def level(P, n, y0, y1, w=0.86):
    """n level rods between heights y0 and y1; one alone lies at y0."""
    w *= P.nw
    return [S(0, y0 + (y1 - y0) * i / max(1, n - 1)).L(w, y0 + (y1 - y0) * i / max(1, n - 1)) for i in range(n)]


def upright(P, n, y0, y1, d=0.30):
    return [S(P.nw * d * i, y0).L(P.nw * d * i, y1) for i in range(n)]


RODS = dict(cap=92)
for _n in range(1, 6):
    _half = (0, 0, 0.13, 0.25, 0.34, 0.42)[_n]
    add(0x1D360 + _n - 1, lambda P, n=_n, k=_half: level(P, n, P.cap / 2 - (P.cap - P.W) * k, P.cap / 2 + (P.cap - P.W) * k), **RODS)
    add(0x1D369 + _n - 1, lambda P, n=_n: upright(P, n, P.w, P.cap - P.w), "S", "S", **RODS)
for _n in range(1, 5):
    _top = (0, 0, 0.24, 0.46, 0.66)[_n]
    add(0x1D365 + _n - 1, lambda P, n=_n, t=_top: (lambda y: level(P, n, P.w, y) + [S(P.nw * 0.43, y).L(P.nw * 0.43, P.cap - P.w)])(P.w + P.cap * t), **RODS)
    add(0x1D36E + _n - 1, lambda P, n=_n: (lambda d: [S(0, P.cap - P.w).L(P.nw * 0.96, P.cap - P.w)] + [S(x, P.cap - P.w).L(x, P.w) for x in (P.nw * (0.48 + d * (i - (n - 1) / 2)) for i in range(n))])(0.30), **RODS)
    extras.SYM_CAP[name_of(0x1D36E + _n - 1)] = 72

# ---------------------------------------------------------------- tally marks: the five strokes of 正, and the fence of five
_ZHENG = (lambda P, w: S(0, P.cap - P.w).L(w, P.cap - P.w), lambda P, w: S(w * 0.54, P.cap - P.w).L(w * 0.54, P.w), lambda P, w: S(w * 0.54, P.cap * 0.52).L(w * 0.90, P.cap * 0.52),
          lambda P, w: S(w * 0.16, P.cap * 0.60).L(w * 0.16, P.w), lambda P, w: S(-w * 0.03, P.w).L(w * 1.03, P.w))
for _n in range(1, 6):
    add(0x1D372 + _n - 1, lambda P, n=_n: [f(P, P.nw * 1.1) for f in _ZHENG[:n]], **RODS)
add(0x1D377, lambda P: upright(P, 1, P.w, P.cap - P.w), "S", "S")
add(0x1D378, lambda P: upright(P, 4, P.w, P.cap - P.w) + [S(-P.nw * 0.20, P.cap * 0.24).L(P.nw * 1.10, P.cap * 0.76)], cap=84)

# ================================================================ Kaktovik figures: ones zigzag down, fives zigzag across the top
_ACROSS = ((), ((62, 100), (0, 82)), ((0, 100), (62, 86), (0, 72)), ((58, 100), (2, 90), (58, 78), (0, 64)))


def kaktovik(n):
    fives, ones = divmod(n, 5)

    def fn(P):
        X = lambda x: P.cap * x / 100; Y = lambda y: P.w + (P.cap - 2 * P.w) * y / 100
        p = list(_ACROSS[fives]); top = p[-1][1] if p else 100
        if ones and not p:
            p = [(0, 100)]
        rise = top - (12 if ones == 4 else 6)
        p += [(16 * i, 0 if i % 2 else rise) for i in range(1, ones + 1)]
        s = S(X(p[0][0]), Y(p[0][1]))
        for x, y in p[1:]:
            s.L(X(x), Y(y))
        return [s]
    return fn


add(0x1D2C0, lambda P: (lambda a, h: [S(-a * 0.6, h).C(-a * 0.2, h, a * 1.1, h * 0.42, a, h * 0.22).C(a * 0.9, -h * 0.02 + P.w, -a * 0.9, -h * 0.02 + P.w, -a, h * 0.22).C(-a * 1.1, h * 0.42, a * 0.2, h, a * 0.6, h)])(P.nw * 0.34, P.xh), cap=84)
for _n in range(1, 20):
    add(0x1D2C0 + _n, kaktovik(_n), cap=72 if _n in (7, 8, 9) else 84, w=None if _n < 11 else 0.86 if _n < 15 else 0.78)
