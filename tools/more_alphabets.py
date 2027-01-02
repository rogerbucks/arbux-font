"""Mathematical alphabets: bold, italic, script, black-letter, double-struck and monospace letters and figures
(Unicode coverage, batch 3), and their members in the Letterlike block (ℂ ℋ ℌ …).

In maths the style of a letter is its meaning, so these letters keep their slant in every font: 𝑥 is always slanted, 𝐱 never. They do get
bolder with the text, all together, so that 𝐱 is clearly bolder than 𝗑 at every weight (Roger, 2026-12-30). Letters made of strokes are drawn
afresh in each weight (PLAIN, HEAVY and so on, one number for each of solid.WEIGHTS); black letter and double-struck letters are solid shapes.
Arbux has no serifs, so the "sans-serif" alphabets are the same glyphs as the plain ones (𝗔 = 𝐀, 𝘈 = 𝐴).
Imported in glyphs.py after more_pictures.py.
"""
import copy
import math
import unicodedata
import numpy as np
from scipy.interpolate import CubicSpline
import symbols
from accents import name_of, _bounds, _shift
from glyphs import G, S, Dot
from more_grid import CELL, GRID, UPRIGHT
from more_letters import NEW, SHARE
from solid import Area, disc, frozen, ink, poly, raw, rect, reference, traced
import varstroke as vs

# Strokes in Light, Regular and ExtraBold. The plain letters take the text's own; the bold ones are the text's ExtraBold at Regular
PLAIN, HEAVY = {200: 48, 400: 72, 800: 104}, {200: 92, 400: 120, 800: 138}
SCRIPT_PLAIN, SCRIPT_HEAVY = {200: 42, 400: 60, 800: 96}, {200: 82, 400: 108, 800: 126}


def params(W):
    import build_var as bv
    import glyphs as g
    return g.P(**dict(bv.AIRYK, **bv.weight_params(W), W=W))


def drawn(key, st, W, bold=False):
    """Strokes at width W, with the same points in every weight. bold: with the squarer ends of the bold text."""
    return raw(vs.planned(("maths", key), st, W, regular=66 if bold else None))


def lean(st, xh):
    import build_var as bv
    p = copy.copy(reference()); p.xh = xh
    return bv.slant(st, p)


_SEEN = {}


def math_letter(uv, key, fn, like=None, grid=False, redraw=False, **how):
    """fn(R) -> Area, or with redraw fn(R, weight). The same key always gives the same glyph. like: a letter whose side spacing it takes."""
    if key in _SEEN:
        SHARE[uv] = _SEEN[key]
        return
    n = name_of(uv); _SEEN[key] = n
    draw = frozen(key, fn, squeeze=True, redraw=redraw, **how)
    G[n] = (uv, (lambda P: (draw(P), *like(P)[1:])) if like else (lambda P: (draw(P), "O", "O")))
    UPRIGHT.add(n); NEW.add(n)
    if grid:
        GRID.add(n)
    else:
        symbols.SYMBOL.add(n)


# ================================================================ bold, italic, sans, monospace: Arbux's own letters
# The bold letters whose hole is a small triangle, so that they never look like an arrow (Roger, 2026-12-30): how far down the level
# stroke goes, and how much wider the letter gets, both for a stroke of 128
LOW = {0x41: (50, 1.08), 0x391: (50, 1.08), 0x34: (18, 1.10)}


def open_up(st, W, down, wider):
    """A or 4 with its level stroke lower and its sides further apart, the more so the bolder it is."""
    more = max(0, W - 72) / 56; k = 1 + (wider - 1) * more
    p = [[(s.p.getPoint(i).x() * k, s.p.getPoint(i).y()) for i in range(s.p.countPoints())] for s in st]
    bar = p[-1][-2:]; y = bar[0][1] - down * more
    if len(p) == 2:                                          # A: the ends of the bar stay on the legs
        foot, top, _ = p[0]; x = foot[0] + (top[0] - foot[0]) * (y - foot[1]) / (top[1] - foot[1])
        p[1] = [(x, y), (2 * top[0] - x, y)]
    else:
        p[0][-2:] = [(bar[0][0], y), (bar[1][0], y)]
    out = []
    for q in p:
        out.append(S(*q[0]))
        for v in q[1:]:
            out[-1].L(*v)
    return out


def text_letter(base, bold, italic):
    src = G[name_of(base)][1]; key = ("text", base, bold, italic)

    def fn(R, weight=400):
        W = (HEAVY if bold else PLAIN)[weight]; p = params(W); p.lean = italic
        st = src(p)[0]
        if bold and base in LOW:
            st = open_up(st, W, *LOW[base])
        if italic:
            st = lean(st, p.xh)
        return drawn(key, st, W if bold else W * _scale(name_of(base), W), bold)
    return key, fn, src


def _scale(n, W):
    import extras
    return extras.wscale(n, W)


def mono_letter(base):
    """A letter as Arbux Mono draws it, in its fixed cell."""
    def fn(R, weight=400):
        import build_mono as bm
        W = PLAIN[weight]; p = params(W); p.zero = "slash"; p.mono_room = bm.CELL * (1 - 2 * bm.MIN_SIDE)
        n = name_of(base); st = bm.mono_forms(n, G[n][1](p)[0], p); a, _, b, _ = _bounds(st); room = p.mono_room - W
        if b - a > room:
            st = bm.squeeze(st, room / (b - a), a)
        a, _, b, _ = _bounds(st)
        return drawn(("mono", base), _shift(st, (CELL - a - b) / 2), W)
    return ("mono", base), fn


# ================================================================ script: one flowing line, drawn upright and then slanted
def flow(pts, k, fine=False, level=False):
    """A smooth line through the points, like one movement of the pen (a cubic spline: its bend never jumps).
    fine: in twice as many pieces, for a line that gets a broad pen: its tight turns need more points.
    level: it starts and ends level, so that it runs on from a bar or into one without a corner."""
    q = np.array(pts, float) * k
    t = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(q, axis=0).T) ** 0.6)])
    d = CubicSpline(t, q, bc_type="natural").derivative()(t)
    if level:
        ends = [(1, [math.copysign(math.hypot(*d[i]), d[i][0]), 0.0]) for i in (0, -1)]
        d = CubicSpline(t, q, bc_type=ends).derivative()(t)
    s = S(*q[0])
    for a, b, da, db, h in zip(q, q[1:], d, d[1:], np.diff(t)):
        u, v = a + da * h / 3, b - db * h / 3
        if not fine:
            s.C(*u, *v, *b); continue
        l, m, r = (a + u) / 2, (u + v) / 2, (v + b) / 2
        s.C(*l, *((l + m) / 2), *((l + 2 * m + r) / 4)); s.C(*((m + r) / 2), *r, *b)
    return s


_HK = [(6, 80), (18, 96), (26, 84), (24, 40), (14, 4), (4, 6)]
_BO = [(48, 48), (32, 58), (12, 42), (10, 12), (24, 0), (40, 16), (50, 54)]
SCRIPT = {
    "A": [[(4, 14), (12, 2), (26, 10), (46, 54), (64, 100)], [(64, 100), (63, 40), (68, 5), (82, 10)], [(27, 36), (66, 36)]],
    "B": [[(27, 96), (25, 50), (17, 8), (4, 6)], [(6, 78), (20, 97), (48, 101), (64, 84), (52, 60), (28, 54)], [(28, 54), (60, 53), (74, 28), (56, 3), (26, 4)]],
    "C": [[(54, 74), (68, 82), (58, 99), (36, 90), (13, 58), (14, 20), (36, 0), (58, 6), (74, 24)]],
    "D": [[(32, 84), (28, 40), (14, 6)], [(8, 76), (24, 97), (56, 94), (78, 60), (68, 18), (38, 0), (14, 6), (4, 18)]],
    "E": [[(62, 82), (50, 100), (30, 92), (26, 68), (46, 54)], [(46, 54), (18, 46), (10, 22), (28, 1), (52, 4), (70, 20)]],
    "F": [[(8, 78), (20, 96), (46, 91), (82, 98)], [(52, 92), (46, 50), (36, 10), (18, 0), (5, 12)], [(28, 50), (66, 54)]],
    "G": [[(62, 80), (50, 100), (26, 88), (10, 50), (20, 12), (44, 10), (60, 34), (66, 54)], [(66, 54), (62, 14), (54, -16), (34, -26), (16, -14)]],
    "H": [_HK, [(80, 98), (66, 70), (62, 30), (68, 4), (84, 10)], [(24, 48), (62, 52)]],
    "I": [[(24, 54), (8, 70), (20, 93), (52, 98), (48, 50), (36, 8), (15, 2), (6, 17), (30, 23), (66, 30)]],
    "J": [[(24, 54), (8, 70), (20, 93), (54, 98), (52, 40), (43, -16), (24, -28), (9, -14), (26, 5), (66, 22)]],
    "K": [_HK, [(76, 97), (58, 84), (27, 50)], [(27, 50), (46, 47), (56, 16), (70, 2), (86, 12)]],
    "L": [[(18, 58), (46, 68), (62, 90), (50, 102), (36, 84), (32, 40), (22, 10), (8, 3), (10, 15), (34, 8), (56, 0), (76, 14)]],
    "M": [[(3, 12), (11, 2), (19, 14), (28, 98)], [(28, 98), (48, 10)], [(48, 10), (78, 98)], [(78, 98), (77, 40), (82, 4), (96, 10)]],
    "N": [[(3, 12), (11, 2), (19, 14), (28, 98)], [(28, 98), (62, 3)], [(62, 3), (68, 82), (78, 100), (90, 92)]],
    "O": [[(46, 100), (15, 76), (10, 30), (34, 0), (66, 20), (74, 64), (50, 98), (31, 84), (46, 70), (74, 80)]],
    "P": [[(31, 92), (29, 40), (19, 5), (5, 6)], [(6, 72), (22, 96), (54, 100), (74, 78), (60, 50), (30, 45)]],
    "Q": [[(44, 100), (14, 76), (10, 30), (34, 0), (66, 22), (72, 66), (44, 100)], [(30, 24), (50, 20), (64, -6), (88, -4)]],
    "R": [[(31, 92), (29, 40), (19, 5), (5, 6)], [(6, 72), (22, 96), (54, 100), (72, 78), (58, 53), (30, 48)], [(40, 48), (54, 40), (62, 14), (74, 1), (88, 12)]],
    "S": [[(66, 80), (56, 100), (34, 94), (27, 72), (46, 52), (59, 26), (40, 1), (14, 6), (8, 24)]],
    "T": [[(6, 74), (20, 96), (48, 91), (86, 99)], [(54, 92), (48, 50), (38, 8), (18, 0), (6, 14)]],
    "U": [[(4, 78), (16, 98), (26, 84), (19, 40), (25, 6), (46, 8), (66, 48), (74, 98)], [(74, 98), (70, 40), (76, 4), (90, 10)]],
    "V": [[(4, 78), (16, 98), (27, 82), (34, 2)], [(34, 2), (64, 60), (74, 98), (88, 95)]],
    "W": [[(4, 78), (14, 98), (23, 82), (28, 2)], [(28, 2), (55, 90)], [(55, 90), (60, 2)], [(60, 2), (86, 60), (94, 98), (107, 94)]],
    "X": [[(6, 76), (20, 98), (34, 84), (50, 14), (64, 0), (82, 14)], [(82, 96), (64, 91), (24, 7), (5, 4)]],
    "Y": [[(4, 78), (16, 98), (26, 84), (25, 52), (42, 38), (64, 60), (75, 98)], [(75, 98), (64, 30), (47, -16), (26, -26), (12, -12)]],
    "Z": [[(8, 76), (22, 96), (48, 88), (78, 98)], [(78, 98), (14, 6)], [(14, 6), (36, 14), (58, 0), (80, 11)], [(30, 50), (62, 50)]],
    "a": [_BO, [(50, 54), (48, 14), (58, 0), (71, 12)]],
    "b": [[(3, 18), (28, 60), (37, 95), (25, 103), (16, 78), (14, 18), (28, 0), (48, 16), (45, 48), (28, 55)]],
    "c": [[(46, 44), (34, 58), (14, 44), (10, 14), (28, 0), (54, 16)]],
    "d": [_BO, [(60, 104), (50, 50), (50, 12), (60, 0), (73, 12)]],
    "e": [[(7, 20), (34, 28), (45, 46), (28, 58), (10, 36), (15, 5), (34, 0), (56, 16)]],
    "f": [[(4, 14), (34, 56), (49, 92), (38, 104), (28, 78), (24, 0), (18, -34), (30, -38), (38, -14), (28, 4), (52, 14)]],
    "g": [_BO, [(50, 54), (46, -10), (32, -38), (12, -30), (20, -10), (64, 14)]],
    "h": [[(3, 14), (28, 60), (37, 94), (26, 104), (18, 78), (12, 0)], [(12, 0), (21, 40), (39, 58), (48, 44), (44, 12), (54, 0), (67, 12)]],
    "i": [[(4, 20), (20, 57)], [(20, 57), (16, 14), (26, 0), (41, 14)], (24, 82)],
    "j": [[(8, 24), (24, 57)], [(24, 57), (18, -14), (4, -38), (-12, -28), (-2, -8), (36, 14)], (28, 82)],
    "k": [[(3, 14), (28, 60), (37, 94), (26, 104), (18, 78), (12, 0)], [(12, 0), (22, 38), (41, 58), (50, 45), (38, 31), (20, 27)], [(20, 27), (38, 24), (46, 2), (63, 12)]],
    "l": [[(3, 16), (30, 62), (37, 94), (26, 104), (16, 76), (14, 16), (25, 0), (43, 14)]],
    "m": [[(3, 44), (12, 58), (16, 44), (12, 0)], [(12, 0), (21, 42), (36, 58), (43, 44), (38, 0)], [(38, 0), (47, 42), (62, 58), (70, 44), (66, 12), (76, 0), (89, 12)]],
    "n": [[(3, 44), (12, 58), (16, 44), (12, 0)], [(12, 0), (21, 40), (39, 58), (48, 44), (44, 12), (54, 0), (67, 12)]],
    "o": [[(32, 58), (11, 42), (10, 12), (28, 0), (46, 16), (46, 44), (32, 58), (34, 42), (64, 48)]],
    "p": [[(2, 30), (18, 60)], [(18, 60), (8, -38)], [(15, 34), (32, 58), (50, 46), (46, 12), (28, 0), (12, 10)]],
    "q": [_BO, [(50, 54), (44, -36)], [(44, -36), (58, -26), (68, -2)]],
    "r": [[(2, 26), (17, 64)], [(17, 64), (22, 51), (42, 54)], [(42, 54), (35, 14), (45, 0), (60, 12)]],
    "s": [[(2, 14), (30, 63)], [(30, 63), (40, 34), (36, 6), (18, 0), (5, 11)], [(32, 2), (56, 14)]],
    "t": [[(34, 94), (18, 20), (27, 0), (46, 14)], [(6, 62), (48, 62)]],
    "u": [[(4, 38), (16, 58), (16, 16), (26, 0), (40, 16), (50, 58)], [(50, 58), (47, 14), (57, 0), (70, 12)]],
    "v": [[(3, 42), (13, 58), (20, 40), (24, 0)], [(24, 0), (46, 20), (50, 56), (66, 49)]],
    "w": [[(3, 42), (13, 58), (16, 16), (27, 0), (39, 18), (44, 56)], [(44, 56), (43, 14), (55, 0), (70, 22), (71, 56), (86, 49)]],
    "x": [[(5, 44), (17, 58), (30, 40), (36, 10), (48, 0), (63, 12)], [(60, 54), (47, 53), (20, 5), (5, 3)]],
    "y": [[(4, 38), (16, 58), (16, 18), (27, 1), (43, 20), (53, 58)], [(53, 58), (45, -12), (28, -38), (9, -28), (20, -8), (66, 14)]],
    "z": [[(5, 44), (20, 58), (46, 50), (38, 32), (20, 27)], [(20, 27), (46, 22), (42, -18), (22, -38), (6, -26), (24, -6), (64, 12)]],
}


def script(ch, bold):
    def fn(R, weight=400):
        k = R.cap / 100; w = (SCRIPT_HEAVY if bold else SCRIPT_PLAIN)[weight]; kx = 1.10 if bold else 1.0
        low = 0.965 if w > SCRIPT_HEAVY[400] else 1      # the thickest tails stay inside the line
        st = [Dot(q[0] * k * kx, q[1] * k, w * 0.60) if isinstance(q, tuple) else flow([(x * kx, y * low if y < 0 else y) for x, y in q], k, True) for q in SCRIPT[ch]]
        return drawn(("script", ch, bold), lean(st, R.xh), w)
    return ("script", ch, bold), fn


# ================================================================ black letter: straight strokes of a broad pen held at 40 degrees
def _minim(x):
    return [(x - 9, 54), (x, 63), (x, 10), (x + 9, 1)]


FRAKTUR = {
    "A": [[(5, 9), (15, 0), (28, 13), (28, 68), (14, 84), (31, 100), (46, 86)], [(48, 97), (62, 86), (62, 12), (74, 0)], [(28, 44), (62, 44)]],
    "B": [[(4, 12), (16, 0), (46, 1), (68, 17), (68, 38), (50, 54), (26, 54)], [(50, 54), (62, 67), (62, 84), (44, 100), (20, 92), (6, 76)], [(26, 94), (26, 4)]],
    "C": [[(66, 86), (52, 100), (36, 92), (13, 70), (13, 28), (36, 0), (68, 17)], [(40, 92), (40, 14)]],
    "D": [[(6, 84), (26, 100), (56, 92), (72, 64), (72, 28), (48, 0), (8, 11)], [(32, 97), (32, 8)]],
    "E": [[(64, 84), (48, 100), (13, 72), (13, 28), (36, 0), (66, 17)], [(38, 92), (38, 14)], [(38, 52), (62, 58)]],
    "F": [[(6, 76), (22, 98), (42, 90), (70, 101)], [(32, 92), (32, 15), (18, 0), (3, 9)], [(32, 50), (60, 57)]],
    "G": [[(64, 86), (48, 100), (13, 72), (13, 28), (36, 0), (64, 14), (64, 42), (48, 54)], [(38, 92), (38, 14)]],
    "H": [[(4, 84), (21, 100), (31, 88), (31, 14), (16, 0), (3, 9)], [(31, 56), (52, 68), (66, 54), (66, 6), (52, -18)]],
    "I": [[(66, 100), (44, 90), (22, 99), (4, 76), (16, 56), (30, 50)], [(50, 93), (52, 50), (52, 15), (30, 0), (6, 13)]],
    "J": [[(66, 100), (44, 90), (22, 99), (4, 76), (16, 56), (30, 50)], [(50, 93), (52, 50), (52, -8), (30, -25), (6, -13)]],
    "K": [[(4, 84), (20, 100), (31, 88), (31, 12), (18, 0), (4, 9)], [(66, 97), (50, 82), (31, 54), (53, 46), (53, 12), (70, 0)]],
    "L": [[(56, 88), (40, 100), (25, 86), (25, 26), (8, 8)], [(7, 11), (28, 15), (46, 0), (70, 15)]],
    "M": [[(2, 10), (12, 0), (23, 12), (23, 84), (9, 91)], [(23, 82), (40, 100), (51, 88), (51, 8)], [(51, 82), (68, 100), (80, 88), (80, 12), (92, 0)]],
    "N": [[(2, 10), (12, 0), (24, 12), (24, 84), (9, 91)], [(24, 80), (46, 100), (65, 84), (65, 12), (78, 0)]],
    "O": [[(42, 100), (14, 76), (13, 28), (42, 0), (71, 28), (71, 72), (42, 100)], [(38, 94), (38, 6)]],
    "P": [[(4, 84), (17, 98), (27, 88), (27, -12), (13, -25)], [(27, 84), (48, 100), (69, 84), (69, 52), (48, 38), (27, 48)]],
    "Q": [[(42, 100), (14, 76), (13, 28), (42, 0), (71, 28), (71, 72), (42, 100)], [(38, 94), (38, 6)], [(46, 14), (60, 4), (78, -16)]],
    "R": [[(4, 84), (17, 98), (27, 88), (27, 12), (13, 0)], [(27, 84), (48, 100), (65, 84), (62, 66), (42, 52), (27, 52)], [(44, 52), (61, 38), (61, 12), (75, 0)]],
    "S": [[(66, 86), (50, 100), (17, 86), (17, 66), (65, 42), (65, 16), (40, 0), (6, 15)]],
    "T": [[(6, 74), (20, 98), (42, 90), (70, 101)], [(38, 88), (14, 66), (13, 28), (38, 0), (68, 17)]],
    "U": [[(2, 88), (17, 100), (25, 86), (13, 66), (13, 22), (32, 0), (62, 18)], [(49, 91), (62, 100), (62, 12), (75, 0)]],
    "V": [[(2, 88), (17, 100), (25, 86), (15, 66), (15, 20), (36, 0), (67, 26), (67, 76), (50, 100), (41, 88)]],
    "W": [[(1, 88), (13, 100), (21, 86), (13, 66), (13, 18), (28, 0), (49, 16)], [(38, 91), (49, 100), (49, 16), (64, 0), (87, 26), (87, 76), (72, 100), (63, 89)]],
    "X": [[(4, 84), (21, 100), (35, 84), (35, 16), (51, 0), (67, 13)], [(68, 90), (54, 100), (42, 84)], [(28, 18), (14, 0), (2, 10)], [(14, 50), (57, 50)]],
    "Y": [[(2, 88), (17, 100), (27, 86), (27, 54), (42, 42), (65, 56)], [(52, 91), (65, 100), (65, 6), (42, -25), (18, -12)]],
    "Z": [[(8, 78), (23, 98), (48, 100), (61, 84), (35, 56), (61, 40), (59, 14), (35, -8), (6, 6)]],
    "a": [[(9, 53), (22, 63), (37, 53), (37, 10), (47, 0)], [(37, 37), (11, 26), (10, 10), (20, 0), (37, 13)]],
    "b": [[(3, 94), (11, 102), (11, 12), (24, 0), (44, 14), (44, 50), (30, 63), (11, 50)]],
    "c": [[(39, 53), (27, 63), (10, 50), (10, 12), (24, 0), (40, 11)]],
    "d": [[(4, 99), (24, 85), (46, 54), (46, 14), (27, 0), (10, 12), (10, 46), (25, 61), (42, 58)]],
    "e": [[(10, 29), (39, 43), (39, 51), (27, 63), (10, 50), (10, 12), (24, 0), (40, 11)]],
    "f": [[(38, 92), (27, 102), (15, 88), (15, 0)], [(2, 61), (33, 61)]],
    "g": [[(38, 53), (26, 63), (10, 50), (10, 14), (23, 2), (38, 14)], [(38, 62), (38, -14), (23, -31), (5, -21)]],
    "h": [[(3, 94), (11, 102), (11, 10), (20, 1)], [(11, 48), (28, 63), (43, 50), (43, 4), (30, -22)]],
    "i": [_minim(12), (13, 86)],
    "j": [[(3, 54), (12, 63), (12, -14), (-3, -31)], (13, 86)],
    "k": [[(3, 94), (11, 102), (11, 10), (20, 1)], [(11, 44), (27, 63), (41, 53), (28, 37), (11, 35)], [(26, 37), (39, 11), (49, 1)]],
    "l": [[(3, 94), (11, 102), (11, 10), (21, 0)]],
    "m": [_minim(11), [(11, 48), (26, 63), (37, 54), (37, 10), (46, 1)], [(37, 48), (52, 63), (63, 54), (63, 10), (72, 1)]],
    "n": [_minim(11), [(11, 48), (28, 63), (41, 54), (41, 10), (50, 1)]],
    "o": [[(10, 50), (27, 63), (44, 50), (44, 13), (27, 0), (10, 13), (10, 50)]],
    "p": [[(2, 54), (11, 63), (11, -31)], [(11, 48), (28, 63), (45, 50), (45, 12), (28, 0), (11, 11)]],
    "q": [[(43, 53), (28, 63), (10, 50), (10, 12), (25, 0), (43, 14)], [(43, 62), (43, -31)]],
    "r": [_minim(12), [(12, 48), (26, 63), (38, 53)]],
    "s": [[(38, 53), (25, 63), (10, 52), (12, 40), (38, 25), (38, 11), (24, 0), (7, 10)]],
    "t": [[(13, 86), (13, 10), (23, 0), (35, 9)], [(1, 61), (32, 61)]],
    "u": [[(1, 54), (10, 63), (10, 12), (23, 1), (41, 15)], [(32, 55), (41, 63), (41, 10), (50, 1)]],
    "v": [[(1, 55), (10, 64), (10, 12), (25, 0), (43, 14), (43, 50), (30, 63), (23, 56)]],
    "w": [[(1, 54), (10, 63), (10, 12), (21, 1), (37, 13)], [(28, 55), (37, 63), (37, 12), (49, 0), (65, 14), (65, 50), (52, 63), (45, 56)]],
    "x": [_minim(14), [(14, 48), (28, 63), (40, 53)], [(12, 10), (0, -12)], [(4, 33), (32, 33)]],
    "y": [[(1, 55), (10, 64), (10, 12), (24, 1), (43, 15)], [(34, 55), (43, 63), (43, 0), (26, -29), (10, -22)]],
    "z": [[(5, 53), (20, 63), (36, 51), (21, 36), (38, 18), (26, -23), (5, -16)]],
}


def broad(paths, h, k, soft=12):
    """A broad pen: every straight piece is the area its slanted edge sweeps."""
    n = (h * math.cos(math.radians(38)), h * math.sin(math.radians(38)))
    a = Area()
    for path in paths:
        for (x0, y0), (x1, y1) in zip(path, path[1:]):
            q = [(x0 * k - n[0], y0 * k - n[1]), (x0 * k + n[0], y0 * k + n[1]), (x1 * k + n[0], y1 * k + n[1]), (x1 * k - n[0], y1 * k - n[1])]
            a = a + poly(q)
    return a.grow(soft)


def fraktur(ch, bold):
    def fn(R):
        k = R.cap / 100; h = 66 if bold else 40; kx = 1.16 if bold else 1.04; s = 14 if bold else 12
        rows = FRAKTUR[ch]; lines = [[(x * kx, y) for x, y in q] for q in rows if isinstance(q, list)]
        a = broad(lines, h, k, s)
        for q in rows:
            if isinstance(q, tuple):
                x, y = q[0] * kx * k, q[1] * k; r = h * 1.25
                a = a + poly([(x - r, y), (x, y + r), (x + r, y), (x, y - r)]).grow(s * 0.5)
        return a
    return ("fraktur", ch, bold), fn


# ================================================================ double-struck: the main stroke of the letter drawn twice
STEMS = dict([(c, "L") for c in "BDEFHKLMNPR"] + [(c, "l") for c in "bhklr"] + [(c, "x") for c in "mnur"] + [("p", "p"), ("q", "q"), ("d", "d"), ("a", "a"), ("g", "g"), ("U", "U"), ("u", "u"),
             ("I", "I"), ("T", "T"), ("J", "J"), ("i", "i"), ("l", "ll"), ("t", "t"), ("f", "f"), ("j", "j"), ("1", "1"), ("4", "4"), ("Γ", "L"), ("Π", "L"), ("π", "pi")])


def double(ch):
    def fn(R):
        w = 50; g = 104
        st = G[name_of(ord(ch))][1](R)[0]
        a = ink([Dot(q.x, q.y, 42) if isinstance(q, Dot) else q for q in st], w)
        x0, y0, x1, y1 = _bounds([q for q in st if not isinstance(q, Dot)] or st); h = w / 2
        cap, asc, xh, desc = R.cap - 36, R.asc - 36, R.xh - 36, R.desc + 36
        pts = [t for ops in a.contours() for o in ops for t in o[1:]]
        hull = _hull(pts)

        def pair(x, lo, hi, side=1):
            """A second stem beside the one at x, joined to it at both ends."""
            return ink([S(x, lo).L(x + side * g, lo).L(x + side * g, hi).L(x, hi)], w)

        def shifted(p, q, d=g):
            """The line p-q moved sideways and cut off where the letter ends."""
            ux, uy = q[0] - p[0], q[1] - p[1]; L_ = math.hypot(ux, uy); f = d * L_ / abs(uy)
            u = (ux / L_ * 400, uy / L_ * 400)
            return ink([S(p[0] + f - u[0], p[1] - u[1]).L(q[0] + f + u[0], q[1] + u[1])], w) & hull

        def chord(x, cx, cy, rx, ry):
            return rect(x - h, -900, x + h, 1800) & disc(cx, cy, rx, ry)
        cx, cy = (x0 + x1) / 2, (y0 + y1) / 2; rx, ry = (x1 - x0) / 2, (y1 - y0) / 2
        kind = STEMS.get(ch)
        if ch in "CGOQceo0":
            return a + chord(x0 + g, cx, cy, rx, ry)
        if ch in "Ss":
            return a + chord(x0 + g, cx, y1 - ry * 0.52, rx, ry * 0.52) + chord(x1 - g, cx, y0 + ry * 0.54, rx, ry * 0.54)
        if ch in "2":
            return a + chord(x1 - g, cx, y1 - ry * 0.60, rx, ry * 0.60)
        if ch in "38":
            r = a + chord(x1 - g, cx, y1 - ry * 0.52, rx, ry * 0.52) + chord(x1 - g, cx, y0 + ry * 0.56, rx, ry * 0.56)
            return r
        if ch == "5":
            return a + chord(x1 - g, cx, y0 + ry * 0.64, rx, ry * 0.64)
        if ch == "6":
            return a + (chord(x0 + g, cx, cy, rx, ry))
        if ch == "9":
            return a + (chord(x1 - g, cx, cy, rx, ry))
        lo = 36
        if kind == "L": return a + pair(x0, lo, cap)
        if kind == "l": return a + pair(x0, lo, asc if ch in "bhkl" else xh)
        if kind == "x": return a + pair(x0, lo, xh)
        if kind == "p": return a + pair(x0, desc, xh)
        if kind == "q": return a + pair(x1, desc, xh, -1)
        if kind == "d": return a + pair(x1, lo, asc, -1)
        if kind in ("U", "u"):
            t = cap if kind == "U" else xh
            return a + rect(x0 + g - h, y0 + 60, x0 + g + h, t + h) + ink([S(x0, t).L(x0 + g, t)], w)
        if kind in ("I", "ll", "i", "1", "T", "J", "4", "t", "f", "j", "a", "g"):
            v = _stem(st, kind)
            return a + pair(v[0], v[1], v[2], -1 if kind in ("a", "g", "4", "1", "J", "j") else 1)
        if ch == "π":
            v = _stem(st, "pi"); return a + pair(v[0], lo, xh)
        if ch == "γ":
            return a + shifted((x0 + 10, xh), (cx, 0))
        return a + shifted(*_diagonal(st, ch), d=-g if ch == "7" else g)
    return ("double", ch), fn


def _pieces(st):
    """Straight pieces of the strokes."""
    out = []
    for s in st:
        if isinstance(s, Dot):
            continue
        for q in vs._segments(s.p):
            if q[0] == "L":
                out.append((q[1], q[2]))
    return out


def _stem(st, kind):
    """x, bottom and top of the longest upright piece."""
    v = [(p[0], min(p[1], q[1]), max(p[1], q[1])) for p, q in _pieces(st) if abs(p[0] - q[0]) < 12]
    return max(v, key=lambda t: t[2] - t[1])


def _diagonal(st, ch):
    """The slanted piece that is doubled: the long one leaning right (X x Z z 7: the main diagonal)."""
    d = [(p, q) if p[1] > q[1] else (q, p) for p, q in _pieces(st) if abs(p[0] - q[0]) >= 12 and abs(p[1] - q[1]) > 90]
    if ch in "AZz7Σ":
        d = [t for t in d if t[0][0] > t[1][0]] or d
    elif ch in "VWXYvwxyγ":
        d = [t for t in d if t[0][0] < t[1][0]] or d
    return max(d, key=lambda t: (round(math.dist(*t) / 60), -t[0][0]))


def _hull(pts):
    p = sorted(set((round(x, 1), round(y, 1)) for x, y in pts))
    def half(seq):
        h = []
        for q in seq:
            while len(h) > 1 and (h[-1][0] - h[-2][0]) * (q[1] - h[-2][1]) - (h[-1][1] - h[-2][1]) * (q[0] - h[-2][0]) <= 0:
                h.pop()
            h.append(q)
        return h
    a, b = half(p), half(p[::-1])
    return poly(a[:-1] + b[:-1])


# ================================================================ the code points
def _letter(uv, name, ch):
    base = ord(ch)
    bold, italic = "BOLD" in name, "ITALIC" in name
    if "SCRIPT" in name:
        math_letter(uv, *script(ch, bold), redraw=True)
    elif "FRAKTUR" in name or "BLACK-LETTER" in name:
        math_letter(uv, *fraktur(ch, bold), look=(0.80, 1.0, 1.4))      # its fine corners would break off in Light
    elif "DOUBLE-STRUCK" in name:
        key, fn = double(ch)
        if italic:                                                     # ⅅ ⅆ ⅇ ⅈ ⅉ
            key, fn = key + ("it",), (lambda f: lambda R: _leanarea(f(R), R))(fn)
        math_letter(uv, key, fn, lambda P: (None, "R", "R"))           # upright double lines need a little more air
    elif "MONOSPACE" in name:
        key, fn = mono_letter(base); math_letter(uv, key, fn, grid=True, redraw=True)
    else:
        math_letter(uv, *text_letter(base, bold, italic), redraw=True)


def _leanarea(a, R):
    import build_var as bv
    t = math.tan(math.radians(bv.SLANT))
    return a.map(lambda x, y: (x + t * (y - R.xh / 2), y))


for _c in range(0x1D400, 0x1D800):
    _n = unicodedata.name(chr(_c), "")
    if not _n:
        continue
    _b = unicodedata.normalize("NFKC", chr(_c))
    if "DOTLESS" in _n:
        _b = {"I": "ı", "J": "ȷ"}[_n.split()[-1]]
    if _b == "ϴ" or "THETA SYMBOL" in _n and "CAPITAL" in _n:
        _b = "ϴ"
    _letter(_c, _n, _b)
_LIKE = {0x2102: "C", 0x210A: "g", 0x210B: "H", 0x210C: "H", 0x210D: "H", 0x2110: "I", 0x2111: "I", 0x2112: "L", 0x2115: "N", 0x2119: "P", 0x211A: "Q", 0x211B: "R", 0x211C: "R",
         0x211D: "R", 0x2124: "Z", 0x2128: "Z", 0x212C: "B", 0x212D: "C", 0x212F: "e", 0x2130: "E", 0x2131: "F", 0x2133: "M", 0x2134: "o", 0x213C: "π", 0x213D: "γ", 0x213E: "Γ",
         0x213F: "Π", 0x2140: "Σ", 0x2145: "D", 0x2146: "d", 0x2147: "e", 0x2148: "i", 0x2149: "j"}
for _c, _b in _LIKE.items():
    _letter(_c, unicodedata.name(chr(_c)), _b)
_letter(0x210E, "MATHEMATICAL ITALIC SMALL H", "h")


def _hbar(R, weight=400):
    key, fn, *_ = text_letter(ord("h"), False, True)
    a = fn(R, weight); x0 = a.box[0]; w = PLAIN[weight] * 0.86
    a.p.addPath(drawn("hbar", [S(x0 + 20, R.asc * 0.76).L(x0 + 290, R.asc * 0.88)], w).p)
    return a


math_letter(0x210F, ("hbar",), _hbar, G["h"][1], redraw=True)
