"""Ancient Greek numbers and measures, ancient Greek musical notation, and the raised and lowered Cyrillic letters of
Cyrillic Extended-D (Unicode coverage, batch 3).

The old signs are plain capitals put together, so they are written here as lines on a grid from 0 to 100, with small
letters set inside them. Imported in glyphs.py after more_alphabets.py.
"""
import more_letters as ml
from accents import _bounds, _shift, _h
from glyphs import Dot, S, pr
from more_alphabets import flow
from more_letters import B, rev, turn
from more_cyrillic import over_letter
from more_marks import mark, _top
from more_phonetics import quarter
from scripts import yeru_apart
from more_symbols import add
from symbols import circle, xform


# ================================================================ a small notation
class Level(tuple):
    """A curve that starts and ends level: a bowl that grows out of bars."""


def sign(uv, *parts, ls="O", rs="O", cap=None, w=None):
    """parts: a list of (x, y) is a line with corners, a tuple of points a smooth curve, ("o", x, y, r) a ring,
    (".", x, y) a dot (a fourth number is its largest radius), and ("Δ", x, y, h) that letter at height h, centred on x, y. The grid is one capital high."""
    def fn(P):
        X = lambda x: x * P.cap / 100 * 0.92; Y = lambda y: P.w + y * (P.cap - 2 * P.w) / 100
        out = []
        for q in parts:
            if isinstance(q, list):
                s = S(X(q[0][0]), Y(q[0][1]))
                for x, y in q[1:]:
                    s.L(X(x), Y(y))
                out.append(s)
            elif isinstance(q[0], tuple):
                out.append(flow([(X(x), Y(y)) for x, y in q], 1, level=isinstance(q, Level)))
            elif q[0] == "o":
                out.append(circle(X(q[1]), Y(q[2]), q[3] * P.cap / 100))
            elif q[0] == ".":
                out.append(Dot(X(q[1]), Y(q[2]), min(pr(P), *q[3:]) if q[3:] else pr(P)))
            else:
                st = B(q[0] if q[0].isascii() else ord(q[0]), P)
                k = q[3] / 100; st = xform(st, k * 0.95, k, 0, 0); a, b, c, d = _bounds(st)
                out += _shift(st, X(q[1]) - (a + c) / 2, Y(q[2]) - (b + d) / 2)
        return out
    add(uv, fn, ls, rs, w=w, cap=cap or (84 if len(parts) > 1 else None))


PI = [(0, 0), (0, 100), (76, 100), (76, 74)]                  # five: a pi with a short right leg
WIDE = [(0, 0), (0, 100), (92, 100), (92, 74)]
STEM = [(0, 0), (0, 100)]
_in = lambda ch, h=42, y=56: (ch, 45, y, h)                   # a letter inside the wide five

# ================================================================ Ancient Greek Numbers
sign(0x10140, ((4, 100), (30, 90), (42, 50), (30, 10), (4, 0))); sign(0x10141, ((42, 100), (16, 90), (4, 50), (16, 10), (42, 0)))
sign(0x10142, STEM, [(0, 50), (58, 50)], ls="S")
sign(0x10143, PI, ls="S")
for _uv, _c in ((0x10144, "Δ"), (0x10145, "H"), (0x10146, "X"), (0x10147, "M"), (0x10148, "T"), (0x1014F, "Σ")):
    sign(_uv, WIDE, _in(_c), ls="S")
_DELTA = [(0, 42), (36, 100), (72, 42), (0, 42)]
_CHI = ([(6, 100), (66, 42)], [(66, 100), (6, 42)])
_ETA = ([(0, 0), (0, 100)], [(76, 0), (76, 100)], [(0, 58), (76, 58)])
sign(0x10149, _DELTA, [(36, 42), (36, 0)]); sign(0x1014A, WIDE, ("Δ", 45, 64, 36), [(45, 44), (45, 16)], ls="S")
sign(0x1014B, *_ETA, [(38, 58), (38, 0)], ls="S", rs="S"); sign(0x1014C, WIDE, ("H", 45, 54, 42), [(45, 52), (45, 32)], ls="S")
sign(0x1014D, *_CHI, [(4, 42), (68, 42)], [(36, 42), (36, 0)]); sign(0x1014E, WIDE, ("X", 45, 68, 28), ("T", 45, 24, 34), ls="S")
sign(0x10150, _DELTA, ("Σ", 36, 8, 36)); sign(0x10151, WIDE, ("Δ", 45, 68, 30), ("Σ", 45, 22, 32), ls="S")
sign(0x10152, *_ETA, ("Σ", 38, 20, 34), ls="S", rs="S"); sign(0x10153, WIDE, ("H", 45, 68, 30), ("Σ", 45, 22, 32), ls="S")
sign(0x10154, *_CHI, ("Σ", 36, 8, 36)); sign(0x10155, [(0, 0), (0, 100), (43, 58), (86, 100), (86, 0)], ("Σ", 43, 18, 34), ls="S", rs="S")
sign(0x10156, WIDE, ("M", 45, 68, 30), ("Σ", 45, 22, 32), ls="S")
sign(0x10157, [(12, 58), (38, 100), (64, 58), (12, 58)], [(0, -2), (0, 40), (38, 8), (76, 40), (76, -2)])
sign(0x10158, PI, (".", 38, 62), ls="S")
_TRI = [(0, 0), (0, 100), (60, 50), (0, 0)]
sign(0x10159, _TRI, [(0, 50), (60, 50)], ls="S"); sign(0x1015A, [(0, 0), (0, 100), (72, 100), (0, 46)], ls="S")
sign(0x1015B, (".", 10, 92), (".", 10, 8)); sign(0x1015C, [(74, 100), (4, 100), (54, 52), (4, 0)])
sign(0x1015D, [(64, 100), (0, 100), (0, 0), (64, 0)], ls="S"); sign(0x1015E, [(0, 100), (64, 100)], [(0, 0), (64, 0)])
sign(0x1015F, PI, [(50, 74), (30, 56), (50, 38)], ls="S")
sign(0x10160, [(0, 100), (62, 100), (22, 50), (62, 0), (0, 0)]); sign(0x10161, [(4, 100), (56, 100), (56, 78), (4, 22), (4, 0), (56, 0), (56, 22), (4, 78), (4, 100)])
sign(0x10162, [(0, 0), (0, 40), (38, 100), (76, 40), (76, 0), (0, 0)], [(38, 0), (38, 100)], ls="S", rs="S")
sign(0x10163, [(40, 0), (40, 100)], [(0, 88), (18, 60), (40, 92), (62, 60), (80, 60)])
sign(0x10164, _TRI, [(0, 50), (84, 50)], ls="S"); sign(0x10165, _TRI, [(0, 50), (84, 50)], [(-22, 100), (34, 100)])
sign(0x10166, WIDE, [(46, 100), (46, 54)], ls="S"); sign(0x10167, WIDE, ("З", 45, 52, 46), ls="S")
sign(0x10168, [(0, 0), (0, 100), (62, 62), (62, 100)], ls="S", rs="S")
_EP = lambda x: ([(x + 56, 100), (x, 100), (x, 0), (x + 56, 0)], [(x, 52), (x + 50, 52)])
sign(0x10169, [(0, 0), (0, 100), (66, 100)], *_EP(66), ls="S"); sign(0x1016A, STEM, [(0, 52), (66, 52)], *_EP(66), ls="S")
sign(0x1016B, [(-26, 100), (26, 100)], STEM, [(0, 52), (56, 52)], *_EP(56), ls="D")
sign(0x1016C, [(0, 0), (0, 100), (56, 100), (56, 64), (104, 64)], ls="S"); sign(0x1016D, [(0, 0), (0, 100), (60, 100), (60, 0), (122, 0), (122, 100)], ls="S", rs="S")
sign(0x1016E, [(0, 0), (0, 100), (52, 100), (52, 0)], [(52, 52), (104, 52)], *_EP(104), ls="S")
sign(0x1016F, PI, [(0, 46), (54, 46), (54, 0)], ls="S"); sign(0x10170, [(0, 0), (0, 100), (80, 100), (80, 0)], [(40, 0), (40, 100)], [(0, 58), (80, 58)], ls="S", rs="S")
sign(0x10171, [(36, 0), (36, 100)], [(0, 100), (36, 42), (72, 100)], ls="D", rs="D")
sign(0x10172, [(22, 0), (22, 100), (84, 100), (84, 74)], ((-14, 72), (-2, 52), (22, 48), (46, 52), (54, 70)))
sign(0x10173, [(0, 0), (0, 74), (64, 74), (64, 0)], ((0, 74), (8, 94), (32, 104), (56, 94), (64, 74)), ls="S", rs="S")
sign(0x10174, [(0, -30), (0, 62), (84, 62), (84, 40)], ("Δ", 42, 24, 38), ("M", 42, 98, 38), ls="S")
sign(0x10175, [(60, 60), (0, 0), (60, 0)]); sign(0x10176, ((4, 66), (14, 50), (30, 48), (70, 48)), ((34, 48), (30, 62), (44, 74)), ((58, 48), (54, 62), (70, 78)), ((66, 48), (72, 30), (62, 14)))
sign(0x10177, ((22, 64), (2, 44), (6, 10), (34, 0), (56, 22), (56, 50)), ((56, 22), (76, 0), (104, 12), (108, 44), (86, 60), (64, 44)), ((108, 44), (112, 74), (130, 80), (122, 104)))
sign(0x10178, [(64, 0), (64, 100)], ((46, 98), (14, 98), (0, 76), (14, 54), (44, 52)), ((44, 52), (12, 48), (0, 24), (14, 2), (46, 2)), rs="S")
sign(0x10179, ((0, 48), (2, 18), (16, 0), (46, 0))); sign(0x1017A, [(-4, 78), (72, 78)], [(0, 0), (34, 78), (68, 0)])
sign(0x1017B, [(52, 92), (0, 48), (52, 4)], (".", 52, 48))
_wave = lambda y: ((0, y - 6), (14, y + 8), (30, y), (46, y - 8), (62, y + 6))
sign(0x1017C, _wave(46)); sign(0x1017D, _wave(64), _wave(28))
_HOOK = [(0, 0), (0, 62)], ((0, 62), (8, 92), (32, 102), (54, 88))
sign(0x1017E, *_HOOK, ls="S"); sign(0x1017F, *_HOOK, [(0, 50), (50, 50)], ls="S"); sign(0x10180, *_HOOK, [(0, 58), (50, 58)], [(0, 30), (44, 30)], ls="S")
sign(0x10181, [(0, 100), (0, 0), (56, 0)], [(0, 52), (52, 52)], ls="S")
sign(0x10182, STEM, [(54, 100), (0, 50), (32, 32)], [(34, 30), (66, 0)], [(66, 30), (34, 0)], ls="S")
sign(0x10183, ((30, 66), (8, 62), (0, 80), (14, 98), (40, 100), (74, 100)), ((58, 100), (58, 30), (46, 2), (22, 2)))
sign(0x10184, PI, ("o", 38, 56, 11), ls="S")
sign(0x10185, ((0, 60), (0, 40), (14, 34), (24, 52), (32, 66), (44, 50), (54, 34), (66, 50), (72, 66), (86, 58), (84, 38)))
sign(0x10186, [(0, 52), (68, 52)], ("o", 34, 18, 11)); sign(0x1018A, [(0, 74), (68, 74)], ("o", 34, 36, 12))
sign(0x10187, ((0, 100), (18, 94), (16, 60), (12, 24), (30, 0), (56, 8), (58, 34), (40, 44)))
sign(0x10188, [(0, 0), (0, 100), (74, 100), (74, 32)], ("o", 91, 92, 15), [(58, 32), (90, 46)], ls="S")
sign(0x10189, ("o", 18, 46, 14), [(18, 78), (18, 0)], [(42, 100), (78, 100)], ((64, 100), (66, 56), (54, 28), (30, 22)))
sign(0x1018B, ((26, 100), (50, 78), (52, 30), (28, 0), (4, 22), (24, 46), (50, 34)))
sign(0x1018C, ((44, 100), (18, 84), (14, 64), (32, 44), (30, 20), (6, 0)))
sign(0x1018D, [(30, 100), (30, 0)], ((0, 34), (10, 54), (30, 52), (50, 50), (60, 70)))
sign(0x1018E, [(0, 0), (0, 66), (56, 0), (56, 66)], ("o", 28, 94, 13), ls="S", rs="S")
sign(0x101A0, STEM, ((0, 100), (40, 100), (50, 76), (38, 52), (0, 50)), [(-26, 24), (28, 24)])

# ================================================================ Ancient Greek Musical Notation: capitals, turned, mirrored and lying down
_L = lambda name: (lambda P: B(name, P))
_lie = lambda name, cw=True: (lambda P: _base(quarter(B(name, P), cw)))
_rev = lambda name: (lambda P: rev(B(name, P)))
_turn = lambda name: (lambda P: turn(B(name, P), P.cap))
_flip = lambda name: (lambda P: rev(turn(B(name, P), P.cap)))


def _base(st):
    a, b, _, _ = _bounds(st)
    return _shift(st, -a, -b + 36)


for _uv, _f in {
    0x1D200: _lie(0x3A9), 0x1D201: _lie(0x3A8, False), 0x1D203: lambda P: rev(_lie("P", False)(P)), 0x1D204: _lie("Y"), 0x1D205: _lie("T"),
    0x1D206: _rev(0x190), 0x1D207: _L(0x42C), 0x1D213: _L("F"), 0x1D214: _turn(0x394), 0x1D215: _rev(0x393),
    0x1D216: _L("R"), 0x1D217: _turn("A"), 0x1D218: _turn(0x3A8), 0x1D21A: _L(0x398), 0x1D21B: _turn("Y"), 0x1D21C: _turn("T"),
    0x1D21D: _lie(0x3A9, False), 0x1D21E: _lie(0x3A8), 0x1D21F: _lie("P", False), 0x1D220: _lie("Y", False), 0x1D221: _L(0x190), 0x1D222: _lie(0x190, False),
    0x1D227: _lie("E", False), 0x1D228: _rev("E"), 0x1D229: _lie("T", False), 0x1D22A: _L("L"), 0x1D22B: _rev(0x393), 0x1D22F: _lie("F", False),
    0x1D230: _rev("F"), 0x1D231: _lie("C", False), 0x1D232: _rev("K"), 0x1D233: _lie("A"), 0x1D234: _lie("A", False)}.items():
    add(_uv, _f)
_H0, _H1 = [(0, 0), (0, 100)], [(68, 0), (68, 100)]
sign(0x1D202, [(6, 100), (66, 0)], [(66, 100), (6, 0)], [(36, 100), (36, 0)], [(6, 50), (66, 50)])
sign(0x1D208, [(0, 100), (0, 0), (68, 0), (68, 100)], ls="S", rs="S"); sign(0x1D209, ("o", 28, 72, 25), [(28, 44), (28, 0)])
sign(0x1D20A, [(0, 0), (0, 62), (50, 0), (50, 62), (100, 0), (100, 62)], ls="S", rs="S"); sign(0x1D20B, [(0, 100), (0, 0), (68, 100), (68, 0)], ls="S", rs="S")
sign(0x1D20C, _H0, _H1, [(0, 22), (34, 60), (68, 22)], ls="S", rs="S"); sign(0x1D20D, [(0, 100), (34, 0), (68, 100)], ls="D", rs="D")
sign(0x1D20E, [(0, 0), (100, 0)], [(4, 56), (50, 0), (96, 56)]); sign(0x1D20F, [(0, 100), (74, 0)])
sign(0x1D210, ((0, 0), (0, 40), (22, 58), (46, 58)), ((46, 58), (74, 58), (96, 40), (96, 0)), [(48, 58), (48, 0)], ls="S", rs="S")
sign(0x1D212, [(0, 100), (62, 100), (10, 0)]); sign(0x1D219, [(0, 100), (76, 0)], [(76, 100), (0, 0)], [(38, 100), (38, 0)])
sign(0x1D223, _H0, _H1, [(0, 56), (68, 56)], [(0, 0), (68, 0)], ls="S", rs="S"); sign(0x1D224, _H0, _H1, [(0, 100), (68, 100)], [(0, 50), (68, 50)], ls="S", rs="S")
sign(0x1D225, _H0, [(0, 56), (62, 56), (62, 0)], ls="S", rs="S"); sign(0x1D226, [(0, 0), (94, 0)], [(46, 0), (46, 56), (94, 56)])
sign(0x1D22C, _H0, ((0, 100), (18, 88), (34, 88), (52, 100)), ls="S"); sign(0x1D22D, [(0, 0), (96, 0)], ((0, 0), (14, 18), (16, 36), (2, 56)))
sign(0x1D22E, [(52, 0), (52, 100)], ((52, 100), (34, 88), (18, 88), (0, 100)), rs="S"); sign(0x1D211, [(62, 100), (62, 0)], [(0, 0), (0, 56), (62, 56)], ls="S", rs="S")
sign(0x1D235, [(0, 0), (34, 100), (68, 0)], [(0, 0), (20, 0)], [(48, 0), (68, 0)])
sign(0x1D236, [(90, 72), (0, 36), (90, 0)]); sign(0x1D237, [(0, 72), (90, 36), (0, 0)])
sign(0x1D238, [(96, 60), (0, 60), (0, 0), (96, 0)], ls="S"); sign(0x1D239, [(0, 60), (96, 60), (96, 0), (0, 0)], rs="S")
sign(0x1D23A, [(0, 0), (90, 96)]); sign(0x1D23B, [(0, 96), (90, 0)])
sign(0x1D23C, [(0, 100), (34, 100), (34, 0), (70, 0)]); sign(0x1D23D, [(0, 0), (90, 96)], [(42, 45), (96, 45)]); sign(0x1D23E, [(0, 96), (90, 0)], [(42, 51), (96, 51)])
sign(0x1D23F, ((0, 100), (10, 80), (28, 92)), [(28, 92), (28, 60)], ((28, 78), (44, 94), (62, 84)), [(62, 84), (62, 0)])
sign(0x1D240, [(0, 0), (90, 96)], [(48, 51), (90, 32)]); sign(0x1D241, [(0, 96), (90, 0)], [(42, 51), (0, 32)])
sign(0x1D245, [(0, 0), (0, 58)], ((0, 58), (8, 88), (33, 100), (58, 88), (66, 58)), [(66, 58), (66, 0)], ls="S", rs="S")


def _long(ticks):
    """A bar over a note that lasts three, four or five beats, with a tick at each of the given places."""
    def fn(P):
        y = _top(P) + P.xh * 0.04; a = P.nw * 0.36
        return [S(-a, y).L(a, y)] + [S(a * t, y).L(a * t, y + _h(P, 1) * 0.9) for t in ticks]
    return fn


for _uv, _t in ((0x1D242, (1,)), (0x1D243, (-1, 1)), (0x1D244, (-1, 0, 1))):
    mark(_uv, "top", _long(_t))

# ================================================================ Cyrillic Extended-D
over_letter(0x1E08F, 0x456)
for _uv, _c in zip(range(0x1E030, 0x1E051), "абвгдежзиклмопрстуфхцчшыэюꚉәіјөүӏ"):
    ml.raised(_uv, yeru_apart if _c == "ы" else ord(_c))
for _uv, _c in zip(range(0x1E051, 0x1E06B), "абвгдежзиклопсуфхцчшъыґіѕџ"):
    ml.raised(_uv, yeru_apart if _c == "ы" else ord(_c), ml.SUB_Y)
for _uv, _c in zip(range(0x1E06B, 0x1E06E), "ҫꙑұ"):
    ml.raised(_uv, ord(_c))
