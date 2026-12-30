"""Symbols for Legacy Computing Supplement, and the later signs of the first block: everything old computers had on screen.

Blocks and lines are made from numbers, in the cell of more_grid.py. The pictures are lines of text in tools/signs/:
extra_cells.txt (as high as they are wide), extra_tall.txt (the height of the cell) and extra_quarters.txt (two by two cells).
Imported in glyphs.py after more_counting.py.
"""
import math

import extras
from glyphs import G
from more_drawn import picture as drawn
from more_grid import BOTTOM, CELL, FULL, TOP, cell, mid, rect, thin
from more_legacy import FRAME, _col, _row, at_, clip, fixed, part, picture
from more_pictures import _chess
from more_shapes import sq, union
from more_symbols import add
from more_letters import B
from signs import load, parts
from skeleton import Fill
from solid import Area, disc, frozen, ink, poly, reference
from solid import rect as block
from symbols import ax

HALF = CELL / 2
MIDDLE = (TOP + BOTTOM) / 2                                  # half the height of the cell; box-drawing lines lie a little lower, at ax()
bits = lambda n: [i for i in range(8) if n >> i & 1]

# ================================================================ octants: two columns, four rows
# Every pattern in counting order, except those that are block elements already
_OLD = {0, 1, 2, 3, 5, 10, 15, 20, 40, 63, 64, 80, 85, 90, 95, 128, 160, 165, 170, 175, 192, 240, 245, 250, 252, 255}
for _uv, _n in zip(range(0x1CD00, 0x1CDE6), (n for n in range(256) if n not in _OLD)):
    fixed(_uv, lambda n=_n: [part(i % 2 / 2, (3 - i // 2) / 4, (i % 2 + 1) / 2, (4 - i // 2) / 4) for i in bits(n)])


# ================================================================ separated blocks: two columns, two or three rows, with a gap all round
def apart(n, rows, gap=34):
    out = []
    for i in bits(n):
        x, y = i % 2 * HALF, TOP - (i // 2) * FULL / rows
        out.append(rect(x + gap, y - FULL / rows + gap, x + HALF - gap, y - gap))
    return out


for _n in range(1, 16):
    fixed(0x1CC20 + _n, lambda n=_n: apart(n, 2))
for _n in range(1, 64):
    fixed(0x1CE50 + _n, lambda n=_n: apart(n, 3))

# ================================================================ parts of the full block
for _i in range(16):
    fixed(0x1CE90 + _i, lambda x=_i % 4, y=_i // 4: [part(x / 4, (3 - y) / 4, (x + 1) / 4, (4 - y) / 4)])
_BLOCKS = {0x1CEA0: (.5, 0, 1, .25), 0x1CEA1: (.25, 0, 1, .25), 0x1CEA2: (0, 0, .75, .25), 0x1CEA3: (0, 0, .5, .25), 0x1CEA4: (0, 0, .25, .5), 0x1CEA5: (0, 0, .25, .75),
           0x1CEA6: (0, .25, .25, 1), 0x1CEA7: (0, .5, .25, 1), 0x1CEA8: (0, .75, .5, 1), 0x1CEA9: (0, .75, .75, 1), 0x1CEAA: (.25, .75, 1, 1), 0x1CEAB: (.5, .75, 1, 1),
           0x1CEAC: (.75, .5, 1, 1), 0x1CEAD: (.75, .25, 1, 1), 0x1CEAE: (.75, 0, 1, .75), 0x1CEAF: (.75, 0, 1, .5), 0x1FBCE: (0, 0, 2 / 3, 1), 0x1FBCF: (0, 0, 1 / 3, 1),
           0x1FBE4: (.25, .5, .75, 1), 0x1FBE5: (.25, 0, .75, .5), 0x1FBE6: (0, .25, .5, .75), 0x1FBE7: (.5, .25, 1, .75)}
for _uv, _b in _BLOCKS.items():
    fixed(_uv, lambda b=_b: [part(*b)])

# ================================================================ large type pieces: strokes a third of the cell wide and a fifth of it high
# Points: thirds of the width from the left, fifths of the height from the top
_STEM = (1, 0, 2, 0, 2, 5, 1, 5)
_TYPE = {0x1CE1A: [(3, 2, 3, 3, 2, 4, 2, 5, 1, 5, 1, 4)], 0x1CE1B: [(1, 2, 3, 2, 3, 3, 2, 3, 2, 5, 1, 5)], 0x1CE1C: [(1, 2, 2, 2, 2, 5, 1, 5)], 0x1CE1D: [(1, 2, 2, 2, 3, 3, 3, 4, 2, 3, 2, 5, 1, 5)],
         0x1CE1E: [(1, 2, 3, 2, 3, 3, 1, 3)], 0x1CE1F: [(0, 2, 3, 2, 3, 3, 0, 3)], 0x1CE20: [(0, 2, 3, 2, 3, 3, 2, 3, 2, 5, 1, 5, 1, 3, 0, 3)], 0x1CE21: [(0, 3, 1.5, 4.5, 3, 3, 3, 4, 2, 5, 1, 5, 0, 4)],
         0x1CE22: [(0, 3, 2, 5, 1, 5, 0, 4)], 0x1CE23: [(1, 4, 2, 4, 2, 5, 1, 5)], 0x1CE28: [_STEM, (2, 2, 3, 2, 3, 3, 2, 3)], 0x1CE29: [_STEM],
         0x1CE2B: [(1, 0, 2, 0, 3, 1, 3, 2)], 0x1CE2D: [(1, 0, 2, 0, 2, 1, 1, 1)], 0x1CE2E: [(1, 0, 2, 0, 2, 1, 3, 2, 3, 3, 2, 4, 2, 5, 1, 5, 1, 4, 2.5, 2.5, 1, 1)],
         0x1CE2F: [(0, 2, 1.5, 2, 3, 1, 3, 2, 2.25, 2.5, 3, 3, 3, 4, 1.5, 3, 0, 3)], 0x1CE30: [(1, 0, 2, 0, 1.5, .5)], 0x1CE31: [(1.5, 4.5, 2, 5, 1, 5)],
         0x1CE32: [(0, 1, 1.5, 2, 3, 1, 3, 2, 2.25, 2.5, 3, 3, 3, 4, 1.5, 3, 0, 4, 0, 3, .75, 2.5, 0, 2)], 0x1CE33: [(0, 1, 1.5, 2.5, 3, 1, 3, 2, 2, 3, 2, 5, 1, 5, 1, 3, 0, 2)],
         0x1CE34: [(0, 2, 1.5, 2, 3, 1, 3, 3, 1.5, 3, 0, 4)], 0x1CE35: [(3, 1, 3, 2, 2, 3, 2, 5, 1, 5, 1, 3)], 0x1CE39: [_STEM, (0, 1, 1, 2, 1, 3, 0, 2)], 0x1CE3A: [_STEM, (0, 2, 3, 2, 3, 3, 0, 3)],
         0x1CE3C: [(1, 0, 2, 0, 2, 3, 1, 3)], 0x1CE3D: [(1, 0, 2, 0, 2, 2, 3, 2, 3, 3, 1, 3)], 0x1CE3E: [(1, 0, 2, 0, 2, 1, 3, 2, 3, 3, 1, 1)], 0x1CE3F: [(1, 0, 2, 0, 2, 2, 3, 1, 3, 2, 2, 3, 1, 3)],
         0x1CE40: [(1, 0, 2, 0, 2, 2, 3, 2, 3, 3, 0, 3, 0, 2, 1, 2)], 0x1CE41: [(0, 1, 1.5, 2.5, 3, 1, 3, 2, 1.5, 3.5, 0, 2)], 0x1CE42: [(1, 0, 2, 0, 3, 1, 3, 2, 1.5, .5, 0, 2, 0, 1)],
         0x1CE45: [(0, 0, 1, 1, 1, 0, 2, 0, 2, 1, 1.5, 1.5, 2, 2, 2, 3, 1, 2, 0, 3, 0, 2, .5, 1.5, 0, 1)]}
_mirrored = lambda shapes: [tuple(v if i % 2 else 3 - v for i, v in enumerate(s)) for s in shapes]
_TYPE[0x1CE2C] = [(3, 3, 3, 4, 2, 5, 1, 5)]; _TYPE[0x1CE2A] = _TYPE[0x1CE2B] + _TYPE[0x1CE2C]
for _uv, _of in {0x1CE24: 0x1CE1A, 0x1CE25: 0x1CE1E, 0x1CE26: 0x1CE1D, 0x1CE27: 0x1CE1B, 0x1CE36: 0x1CE28, 0x1CE37: 0x1CE2E, 0x1CE38: 0x1CE2A, 0x1CE3B: 0x1CE2B, 0x1CE43: 0x1CE3E, 0x1CE44: 0x1CE3D, 0x1CE46: 0x1CE3F}.items():
    _TYPE[_uv] = _mirrored(_TYPE[_of])
for _uv, _rows in zip(range(0x1CE47, 0x1CE51), ("45", "2345", "4", "34", "234", "1234", "3", "23", "2", "12")):
    _TYPE[_uv] = [(1, int(_rows[0]) - 1, 2, int(_rows[0]) - 1, 2, int(_rows[-1]), 1, int(_rows[-1]))]
for _uv, _shapes in _TYPE.items():
    picture(_uv, lambda ss=_shapes: union(poly([at_(s[i] / 3, 1 - s[i + 1] / 5) for i in range(0, len(s), 2)]) for s in ss), pen=0)

# ================================================================ circles
_LINE = 72


def ellipse_arc(cx, cy, k):
    """The edge of a circle k cells wide and high round (cx, cy), counted in cells from the upper left corner of this cell. Its outer edge touches the cells round it."""
    x, y, rx, ry = cx * CELL, TOP - cy * FULL, k * CELL, k * FULL
    return (disc(x, y, rx, ry) - disc(x, y, rx - _LINE, ry - _LINE)) & block(0, BOTTOM, CELL, TOP)


for _i, _uv in enumerate(range(0x1CC30, 0x1CC40)):                                  # a circle four cells wide; in its middle, one two cells wide
    _x, _y = _i % 4, _i // 4; _k = 1 if _x in (1, 2) and _y in (1, 2) else 2
    picture(_uv, lambda x=2 - _x, y=2 - _y, k=_k: ellipse_arc(x, y, k))
for _i, (_x, _y) in enumerate(((HALF, TOP), (CELL, MIDDLE), (HALF, BOTTOM), (0, MIDDLE))):
    picture(0x1FBE0 + _i, lambda x=_x, y=_y: (disc(x, y, HALF) - disc(x, y, HALF - _LINE)) & block(0, BOTTOM, CELL, TOP))
    picture(0x1FBE8 + _i, lambda x=_x, y=_y: disc(x, y, HALF) & block(0, BOTTOM, CELL, TOP), pen=0)
for _i, (_x, _y) in enumerate(((CELL, TOP), (0, BOTTOM), (CELL, BOTTOM), (0, TOP))):
    picture(0x1FBEC + _i, lambda x=_x, y=_y: disc(x, y, HALF) & block(0, BOTTOM, CELL, TOP), pen=0)


# ================================================================ lines as thick as the box-drawing lines
def band(P, *pts):
    """A line with corners, in fractions of the cell from its upper left corner, cut off flat at the edges of the cell."""
    t = thin(P) / 2; q = [(x * CELL, TOP - y * FULL) for x, y in pts]
    unit = lambda a, b: (lambda d: ((b[0] - a[0]) / d, (b[1] - a[1]) / d))(math.dist(a, b))
    ways = [unit(a, b) for a, b in zip(q, q[1:])]; edge = []
    for i, (x, y) in enumerate(q):
        a, b = ways[max(0, i - 1)], ways[min(i, len(ways) - 1)]
        nx, ny = -(a[1] + b[1]), a[0] + b[0]; k = t * 2 / (nx * nx + ny * ny) ** .5 / ((1 + a[0] * b[0] + a[1] * b[1]) * 2) ** .5
        go = (-1 if i == 0 else 1 if i == len(q) - 1 else 0) * 3 * t                      # run past the edge, to be cut off there
        x += a[0] * go; y += a[1] * go
        edge.append(((x + nx * k, y + ny * k), (x - nx * k, y - ny * k)))
    out = []
    for (a, b), (c, d) in zip(edge, edge[1:]):
        p = [a, c, d, b]
        for u, v in zip(FRAME, FRAME[1:] + FRAME[:1]):
            p = clip(p, u, v, (HALF, MIDDLE)) if p else p
        if len(p) > 2:
            out.append(Fill(p))
    return out


_UL, _UC, _UR, _LL, _LC, _LR, _CC, _ML, _MR = (0, 0), (.5, 0), (1, 0), (0, 1), (.5, 1), (1, 1), (.5, .5), (0, .5), (1, .5)
_LINES = [(_MR, _LL), (_UR, _ML), (_UL, _MR), (_ML, _LR), (_UL, _LC), (_UC, _LR), (_UR, _LC), (_UC, _LL), (_UL, _CC, _UR), (_UR, _CC, _LR), (_LL, _CC, _LR), (_UL, _CC, _LL),
          (_UL, _LC, _UR), (_UR, _ML, _LR), (_LL, _UC, _LR), (_UL, _MR, _LL)]


def level(P, pts):
    """Half the height of the cell means the height of the box-drawing lines."""
    m = (TOP - ax(P)) / FULL
    return [(x, m if y == .5 else y) for x, y in pts]


for _i, _l in enumerate(_LINES):
    cell(0x1FBD0 + _i, lambda P, l=_l: band(P, *level(P, l)))
_twin = lambda P, l, d: band(P, *[(x, y - d) for x, y in l]) + band(P, *[(x, y + d) for x, y in l])
cell(0x1CC1F, lambda P: _twin(P, (_LL, _UR), .14)); cell(0x1CC20, lambda P: _twin(P, (_UL, _LR), .14))
cell(0x1CE09, lambda P: band(P, (0, .5), _UC, (1, .5)) + band(P, _LL, _CC, _LR)); cell(0x1CE0A, lambda P: band(P, _UL, _CC, _UR) + band(P, (0, .5), _LC, (1, .5)))


def bars(P, *items):
    """Level and upright lines: ("-", y, x0, x1) or ("|", x, y0, y1), in fractions of the cell from its upper left corner.
    y or x 0 and 1 lie inside the edge. None: the height or the middle of the box-drawing lines."""
    t = thin(P); X, Y = mid(P); out = []
    for way, at, a, b in items:
        if way == "-":
            y = Y if at is None else min(TOP - t / 2, max(BOTTOM + t / 2, TOP - at * FULL))
            out.append(rect(a * CELL, y - t / 2, b * CELL, y + t / 2))
        else:
            x = X if at is None else min(CELL - t / 2, max(t / 2, at * CELL)); h = lambda v: Y if v is None else TOP - v * FULL
            out.append(rect(x - t / 2, min(h(a), h(b)) - (t / 2 if b is None else 0), x + t / 2, max(h(a), h(b)) + (t / 2 if a is None else 0)))
    return out


_M = (TOP - 292) / FULL                                       # about where the box-drawing lines lie, for the ends of ticks
_tick = lambda x: ("|", x, None, _M + .2)
_side = lambda y: ("-", y, .1, .5)
_BARS = {0x1CC05: (("-", .8, 0, 1), ("|", .82, .72, .88)), 0x1CC06: (("|", .82, 0, 1), ("-", .8, .62, 1)), 0x1CC07: (("-", .8, 0, 1), ("|", .82, 0, 1)),
         0x1CC1B: (("-", None, 0, 1), ("|", 1, 0, None)), 0x1CC1C: (("-", None, 0, 1), ("|", 1, None, 1)), 0x1CC1D: (("-", 0, 0, 1), ("|", 0, 0, None)), 0x1CC1E: (("-", 1, 0, 1), ("|", 0, None, 1)),
         0x1CC40: (("-", .25, 0, 1), ("-", .75, 0, 1)), 0x1CC41: (("|", .25, 0, 1), ("|", .75, 0, 1)), 0x1CC42: (("-", .25, 0, 1), ("-", .75, 0, 1), ("|", .25, 0, 1), ("|", .75, 0, 1)),
         0x1CE0D: (("-", None, 0, 1 / 3), ("-", None, 2 / 3, 1)), 0x1CE0E: (("-", None, 1 / 3, 2 / 3),), 0x1CE0F: (("-", None, 0, 1), _tick(1)), 0x1CE10: (("-", None, 0, 1), _tick(.6)),
         0x1CE11: (("-", None, 0, 1), _tick(.27), _tick(1)), 0x1CE12: (("-", None, 0, 1), _tick(.27), _tick(.6), _tick(1)), 0x1CE13: (("|", None, 0, 1), _side(.4)),
         0x1CE14: (("|", None, 0, 1), _side(0), _side(.7)), 0x1CE15: (("|", None, 0, 1), _side(0), _side(.35), _side(.7)), 0x1CE16: (("|", None, 0, 1), ("-", 0, .5, 1)),
         0x1CE17: (("|", None, 0, 1), ("-", 1, .5, 1)), 0x1CE18: (("|", None, 0, 1), ("-", 0, 0, .5)), 0x1CE19: (("|", None, 0, 1), ("-", 1, 0, .5))}
for _uv, _b in _BARS.items():
    cell(_uv, lambda P, b=_b: bars(P, *b))
fixed(0x1CC44, lambda: [part((i + .25) / 4, 0, (i + .75) / 4, 1) for i in range(4)]); fixed(0x1CC45, lambda: [part(0, (i + .25) / 8, 1, (i + .75) / 8) for i in range(8)])
cell(0x1CC43, lambda P: sum((band(P, *l) for l in ((_UL, _LR), (_ML, _LC), (_UC, _MR), (_LL, _UR), (_ML, _UC), (_LC, _MR))), []))

# ================================================================ pictures
_all = lambda: block(0, BOTTOM, CELL, TOP)
picture(0x1CC8D, lambda: _all() - poly([(HALF, TOP), (CELL, MIDDLE), (HALF, BOTTOM), (0, MIDDLE)]), pen=0); picture(0x1CC8F, lambda: _all() - sq(110).move(HALF, MIDDLE), pen=0)
picture(0x1CC8E, lambda: block(*at_(0, 0), *at_(1 / 8, 1)) + block(*at_(0, 7 / 8), *at_(1, 1)) + sq(110).move(HALF, MIDDLE), pen=0)


def pictures(script):
    signs, pieces = load(script)
    return [(u, parts(t, pieces)) for u, (t, _) in sorted(signs.items())]


ONE = CELL / 100
_cut = lambda a: a & block(0, BOTTOM - 90, CELL, TOP + 90)
def _backs(w):
    """Two half circles back to back: they touch in every weight, so only their inner edge moves."""
    y = ax(reference()); r = HALF + 3
    return _cut(disc(0, y, r) - disc(0, y, r - w) + (disc(CELL, y, r) - disc(CELL, y, r - w)))


for _u, _p in pictures("extra_cells"):
    if _u == 0x1CE00:
        cell(_u, frozen(("legacy", _u), lambda R, weight: _backs({200: 38, 400: 57, 800: 87}[weight]), redraw="cell"))
        continue
    picture(_u, lambda p=_p: _cut(drawn(p, ONE).move(0, ax(reference()))))
for _u, _p in pictures("extra_tall"):
    picture(_u, lambda p=_p: drawn(p, ONE, FULL / 100).move(0, MIDDLE) & _all())


def quarters(uv, fn, only=range(4)):
    """fn(): a picture two cells wide and high, its middle at (0, 0). Each quarter gets the next code."""
    for i, k in enumerate(only):
        picture(uv + i, lambda x=k % 2, y=k // 2: (fn() & block((x - 1) * CELL, -y * FULL, x * CELL, (1 - y) * FULL)).move((1 - x) * CELL, BOTTOM + y * FULL),
                (fn, (k % 2 - 1) * CELL, -(k // 2) * FULL - BOTTOM))


for _u, _p in pictures("extra_quarters"):
    quarters(_u, lambda p=_p: drawn(p, ONE * 2, FULL / 50).move(-CELL), (0, 1) if _u in (0x1CCA6, 0x1CCA8) else (2, 3) if 0x1CCA6 < _u <= 0x1CCB0 else range(4))
for _i, _k in enumerate(("king", "queen", "rook", "bishop", "knight", "pawn")):
    def _piece(k=_k):
        """The chess piece of more_pictures.py, as large as two by two cells allow."""
        a, l = _chess(k); x0, y0, x1, y1 = a.box
        f = 1100 / (x1 - x0) if k != "pawn" else 1000 / (x1 - x0); h = 2240 / 645
        return (a - l).move(-(x0 + x1) / 2, -y0).map(lambda x, y: (x * f, y * h - 1160))
    quarters(0x1CCBA + 4 * _i, _piece)


# ================================================================ letters and figures as an outline
def hollow(name):
    def fn(R):
        a = ink(B(name, R), 150)
        return a.outline(38).move(-a.box[0])
    return fn


for _i, _c in enumerate([*"ABCDEFGHIJKLMNOPQRSTUVWXYZ", "zero", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine"]):
    add(0x1CCD6 + _i, frozen(0x1CCD6 + _i, hollow(_c)), "S", "S")
