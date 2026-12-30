"""Symbols for Legacy Computing: the block pictures of old home computers and teletext, drawn in the same cell as box drawing.

Blocks, wedges and shades fill exact fractions of the cell, so neighbours join without a seam. The diagonal lines take
their thickness from the box-drawing lines. The small pictures follow the weight as one picture does, so their lines meet (tools/weights.py).

Imported in glyphs.py after more_grid.py; registers into glyphs.G.
"""
import unicodedata

from more_grid import BOTTOM, CELL, FULL, TOP, cell, mid, rect, thin
from skeleton import Fill, S
from solid import GRID_LINES, PEN, disc, frozen, ink, pill, poly, reference, soft
from solid import rect as block

at_ = lambda x, y: (CELL * x, BOTTOM + FULL * y)                      # a place in the cell, 0..1 from its lower left corner
FRAME = [at_(0, 0), at_(0, 1), at_(1, 1), at_(1, 0)]
part = lambda x0, y0, x1, y1: rect(*at_(x0, y0), *at_(x1, y1))


def clip(pts, a, b, keep):
    """The piece of a convex polygon on the same side of the line a-b as the point keep."""
    side = lambda p: (b[0] - a[0]) * (p[1] - a[1]) - (b[1] - a[1]) * (p[0] - a[0])
    k = 1 if side(keep) > 0 else -1
    out = []
    for p, q in zip(pts, pts[1:] + pts[:1]):
        s, t = side(p) * k, side(q) * k
        if s >= -1e-6:
            out.append(p)
        if s * t < -1e-6:
            f = s / (s - t); out.append((p[0] + f * (q[0] - p[0]), p[1] + f * (q[1] - p[1])))
    return [p for i, p in enumerate(out) if abs(p[0] - out[i - 1][0]) + abs(p[1] - out[i - 1][1]) > 0.5]


def fixed(uv, fills):
    cell(uv, lambda P, fills=fills: fills())


def _on_side(a, b):
    """An edge on the side of the cell, where the next character goes on: it stays."""
    return any(abs(a[i] - v) < 2 and abs(b[i] - v) < 2 for i, v in ((0, 0), (0, CELL), (1, TOP), (1, BOTTOM), (1, TOP + 90), (1, BOTTOM - 90)))


def picture(uv, fn, whole=None, pen=PEN, **how):
    """A solid picture in cell coordinates. Its lines follow the weight and still meet the next cell (Roger, 2026-12-30).
    whole: (fn, x, y), the picture that this cell is cut from, at x, y in it. All its cells then change alike.
    pen=0: a pattern of surfaces, which stays as it is. cut: the lines are white, see weights.Outline."""
    cell(uv, frozen(("legacy", uv), lambda R: fn(), look=GRID_LINES, fit=False, still=_on_side, whole=whole, pen=pen, within=(4, BOTTOM + 4, CELL - 4, TOP - 4), **how))


# ---------------------------------------------------------------- sextants: two columns, three rows
for _uv in range(0x1FB00, 0x1FB3C):
    _n = [int(c) - 1 for c in unicodedata.name(chr(_uv)).split("-")[1]]
    fixed(_uv, lambda n=_n: [part(i % 2 / 2, (2 - i // 2) / 3, (i % 2 + 1) / 2, (3 - i // 2) / 3) for i in n])

# ---------------------------------------------------------------- wedges: the cell cut by one straight line
_SPOT = {"UPPER LEFT": (0, 1), "UPPER CENTRE": (.5, 1), "UPPER RIGHT": (1, 1), "UPPER MIDDLE LEFT": (0, 2 / 3), "UPPER MIDDLE RIGHT": (1, 2 / 3),
         "LOWER MIDDLE LEFT": (0, 1 / 3), "LOWER MIDDLE RIGHT": (1, 1 / 3), "LOWER LEFT": (0, 0), "LOWER CENTRE": (.5, 0), "LOWER RIGHT": (1, 0)}
for _uv in range(0x1FB3C, 0x1FB68):
    _side, _line = unicodedata.name(chr(_uv)).split(" BLOCK DIAGONAL ")
    _a, _b = _line.split(" TO ")
    fixed(_uv, lambda a=_SPOT[_a], b=_SPOT[_b], k=_SPOT[_side]: [Fill(clip(FRAME, at_(*a), at_(*b), at_(*k)))])

_MID = at_(.5, .5)
_QUARTER = {"L": FRAME[:2], "U": FRAME[1:3], "R": FRAME[2:], "D": [FRAME[3], FRAME[0]]}
_quarters = lambda names: [Fill(_QUARTER[n] + [_MID]) for n in names]
_notched = lambda gone: [Fill([_QUARTER[gone][0], _MID] + [FRAME[("LURD".index(gone) + 1 + i) % 4] for i in range(3)])]
for _uv, _gone in zip(range(0x1FB68, 0x1FB6C), "LURD"):
    fixed(_uv, lambda g=_gone: _notched(g))
for _uv, _q in zip(range(0x1FB6C, 0x1FB70), "LURD"):
    fixed(_uv, lambda q=_q: _quarters(q))
fixed(0x1FB9A, lambda: _quarters("UD")); fixed(0x1FB9B, lambda: _quarters("LR"))

# ---------------------------------------------------------------- eighths
_col = lambda i, j=None: part((i - 1) / 8, 0, (j or i) / 8, 1)            # columns i..j from the left
_row = lambda i, j=None: part(0, 1 - (j or i) / 8, 1, 1 - (i - 1) / 8)     # rows i..j from the top
for _i in range(2, 8):
    fixed(0x1FB6E + _i, lambda i=_i: [_col(i)]); fixed(0x1FB74 + _i, lambda i=_i: [_row(i)])
for _uv, _c, _r in ((0x1FB7C, 1, 8), (0x1FB7D, 1, 1), (0x1FB7E, 8, 1), (0x1FB7F, 8, 8)):
    fixed(_uv, lambda c=_c, r=_r: [_col(c), _row(r)])
fixed(0x1FB80, lambda: [_row(1), _row(8)]); fixed(0x1FB81, lambda: [_row(i) for i in (1, 3, 5, 8)])
for _k, _i in enumerate((2, 3, 5, 6, 7)):
    fixed(0x1FB82 + _k, lambda i=_i: [_row(1, i)]); fixed(0x1FB87 + _k, lambda i=_i: [_col(9 - i, 8)])


# ---------------------------------------------------------------- shades and fills
def checks(nx, ny, odd=0, box=(0, 0, 1, 1)):
    """Every second tile of an nx by ny board, inside box (fractions of the cell)."""
    return [(i / nx, j / ny, (i + 1) / nx, (j + 1) / ny) for i in range(nx) for j in range(ny)
            if (i + j) % 2 == odd and box[0] <= i / nx < box[2] and box[1] <= j / ny < box[3]]


_shade = lambda odd=0, box=(0, 0, 1, 1): [part(*t) for t in checks(8, 16, odd, box)]    # same tiles as ▒
_LEFT, _RIGHT, _UP, _DOWN = (0, 0, .5, 1), (.5, 0, 1, 1), (0, .5, 1, 1), (0, 0, 1, .5)
for _uv, _b in ((0x1FB8C, _LEFT), (0x1FB8D, _RIGHT), (0x1FB8E, _UP), (0x1FB8F, _DOWN)):
    fixed(_uv, lambda b=_b: _shade(0, b))
fixed(0x1FB90, lambda: _shade(1))
for _uv, _full, _b in ((0x1FB91, _UP, _DOWN), (0x1FB92, _DOWN, _UP), (0x1FB94, _RIGHT, _LEFT)):
    fixed(_uv, lambda f=_full, b=_b: [part(*f)] + _shade(1, b))
fixed(0x1FB95, lambda: [part(*t) for t in checks(4, 8, 1)]); fixed(0x1FB96, lambda: [part(*t) for t in checks(4, 8, 0)])
fixed(0x1FB97, lambda: [_row(3, 4), _row(7, 8)])


def hatch(down):
    """Slanted stripes: six to a cell, three steps across, so they carry on in every direction."""
    step = FULL / 6; t = step * 0.24
    def fills():
        out = []
        for i in range(-1, 10):
            y0 = BOTTOM + step * (i + 0.5); y1 = y0 - 3 * step
            q = [(0, y0 - t), (0, y0 + t), (CELL, y1 + t), (CELL, y1 - t)]
            q = q if down else [(CELL - x, y) for x, y in q]
            for y in (TOP, BOTTOM):
                q = clip(q, (0, y), (CELL, y), _MID) if q else q
            if len(q) > 2:
                out.append(Fill(q))
        return out
    return fills


fixed(0x1FB98, hatch(True)); fixed(0x1FB99, hatch(False))


def corner_shade(k):
    """The medium shade, cut to the triangle in one corner of the cell."""
    a, b = (1 - k[0], k[1]), (k[0], 1 - k[1])
    tiles = [clip([at_(x0, y0), at_(x0, y1), at_(x1, y1), at_(x1, y0)], at_(*a), at_(*b), at_(*k)) for x0, y0, x1, y1 in checks(8, 16)]
    return [Fill(t) for t in tiles if len(t) > 2]


for _uv, _k in ((0x1FB9C, (0, 1)), (0x1FB9D, (1, 1)), (0x1FB9E, (1, 0)), (0x1FB9F, (0, 0))):
    fixed(_uv, lambda k=_k: corner_shade(k))


# ---------------------------------------------------------------- light diagonals between the middles of the sides
def slope(P, right, up):
    """One diagonal line. It ends flat on the cell edge, where the box-drawing lines arrive."""
    cx, y = mid(P); x = CELL if right else 0; e = TOP if up else BOTTOM
    dx, dy = abs(x - cx), abs(e - y); n = (dx * dx + dy * dy) ** 0.5; t = thin(P) / 2
    a, b = t * n / dy, t * n / dx                          # half the width, along the top edge and along the side
    s, v = (1 if right else -1), (1 if up else -1)
    return Fill([(cx - s * a, e), (cx + s * a, e), (x, y + v * b), (x, y - v * b)])


for _uv, _ls in zip(range(0x1FBA0, 0x1FBAF), ("ul", "ur", "dl", "dr", "ul dl", "ur dr", "dl dr", "ul ur", "ul dr", "ur dl", "ur dr dl", "ul dl dr",
                                             "ul ur dr", "ur ul dl", "ul ur dl dr")):
    cell(_uv, lambda P, ls=_ls.split(): [slope(P, q[1] == "r", q[0] == "u") for q in ls])


def _ticked(P):
    x, y = mid(P); h = thin(P) / 2
    return [rect(0, y - h, CELL, y + h), rect(x - h, y - 170, x + h, y + 170)]


cell(0x1FBAF, _ticked)

# ---------------------------------------------------------------- small pictures
CX, CY = CELL / 2, 270                                                          # the middle of the box-drawing lines
_full = lambda: block(0, BOTTOM, CELL, TOP)
_edge = lambda *b: block(*at_(b[0], b[1]), *at_(b[2], b[3]))
path = lambda *pts: _join(S(*pts[0]), pts[1:])


def _join(s, pts):
    for q in pts:
        s.L(*q)
    return s


def lines(w, *paths):
    return ink([path(*p) for p in paths], w)


picture(0x1FBB0, lambda: soft([(120, 640), (120, -10), (262, 122), (352, -90), (446, -50), (358, 158), (540, 176)], 14))
picture(0x1FBB1, lambda: _full() - lines(92, [(130, 250), (255, 90), (490, 560)]), cut=True)
picture(0x1FBB4, lambda: _full() - lines(84, [(490, 620), (490, 230), (150, 230)], [(275, 370), (135, 230), (275, 90)]), cut=True)
_harrow = lambda: lines(76, [(90, CY + 80), (530, CY + 80)], [(250, CY + 240), (90, CY + 80), (250, CY - 80)])
_varrow = lambda: lines(76, [(265, 130), (265, 640)], [(105, 290), (265, 130), (425, 290)])
picture(0x1FBB5, lambda: _harrow() + _edge(0, 0, 1, 1 / 8) + _edge(0, 7 / 8, 1, 1))
picture(0x1FBB6, lambda: _harrow().mirror(CX) + _edge(0, 0, 1, 1 / 8) + _edge(0, 7 / 8, 1, 1))
picture(0x1FBB7, lambda: _varrow() + _edge(7 / 8, 0, 1, 1))
picture(0x1FBB8, lambda: _varrow().flip(385) + _edge(7 / 8, 0, 1, 1))


def split(uvs, fn):
    """A picture that runs over several cells: each character shows its own cell."""
    for i, uv in enumerate(uvs):
        picture(uv, lambda i=i: (fn() & block(i * CELL, BOTTOM, (i + 1) * CELL, TOP)).move(-i * CELL), (fn, i * CELL, 0))


def _runner():
    head = disc(790, 690, 92)
    return head + lines(104, [(700, 520), (560, 230)]) + lines(76, [(700, 520), (850, 400), (985, 480)], [(690, 520), (510, 540), (395, 400)],
                                                              [(560, 230), (745, 130), (690, -90), (800, -100)], [(560, 230), (470, 40), (270, 20), (255, 95)])


def _folder():
    a = soft([(110, -20), (110, 640), (500, 640), (580, 540), (1130, 540), (1130, -20)], 40)
    return a - a.shrink(68) + block(130, 390, 1110, 450)


def _pointing():
    """A hand that points right: sleeve, thumb and one long finger."""
    fist = soft([(520, -60), (520, 560), (700, 650), (1130, 650), (1130, -60)], 80)
    finger = pill(1080, 430, 1660, 430, 170)
    thumb = lines(150, [(700, 590), (980, 700)])
    hand = fist + finger + thumb
    folds = lines(56, [(850, 215), (1110, 215)], [(850, 75), (1110, 75)])
    sleeve = soft([(150, -130), (150, 640), (440, 640), (440, -130)], 30)
    return (hand - hand.shrink(60)) + (folds & hand) + (sleeve - sleeve.shrink(60))


split((0x1FBB2, 0x1FBB3), _runner); split((0x1FBB9, 0x1FBBA), _folder); split((0x1FBC1, 0x1FBC2, 0x1FBC3), _pointing)

_white = lambda a, w=60: a - a.shrink(w)
picture(0x1FBBB, lambda: _white(block(CX - 110, CY - 270, CX + 110, CY + 270) + block(CX - 270, CY - 110, CX + 270, CY + 110)))
picture(0x1FBBC, lambda: lines(72, [(530, 560), (110, 560), (110, -20), (530, -20)]) + disc(CX + 20, CY, 78))


def negative(*names):
    """The full cell with light diagonals left out of it."""
    def fn():
        out = _full()
        for n in names:
            f = slope(reference(), n[1] == "r", n[0] == "u")
            out = out - poly([(f.p.getPoint(i).x(), f.p.getPoint(i).y()) for i in range(4)])
        return out
    return fn


def _crossed():
    t = 38 * (CELL ** 2 + FULL ** 2) ** 0.5 / FULL
    a = poly([(-t, BOTTOM), (t, BOTTOM), (CELL + t, TOP), (CELL - t, TOP)])
    return _full() - a - a.mirror(CX)


picture(0x1FBBD, _crossed, cut="through"); picture(0x1FBBE, negative("dr"), cut="through"); picture(0x1FBBF, negative("ul", "ur", "dl", "dr"), cut="through")
picture(0x1FBC0, lambda: _white(lines(210, [(135, 95), (485, 445)], [(135, 445), (485, 95)])))
picture(0x1FBC4, lambda: _full() - ink([S(165, 520).C(165, 640, 225, 700, 312, 700).C(400, 700, 460, 640, 460, 550).C(460, 420, 312, 400, 312, 245).L(312, 205)], 92)
        - disc(312, 45, 60), cut=True)
_HEAD = lambda x=CX: disc(x, 610, 100)
_LEGS = [(165, -30), (CX, 210), (455, -30)]
picture(0x1FBC5, lambda: _HEAD() + lines(72, [(CX, 540), (CX, 210)], _LEGS, [(120, 390), (500, 390)]))
picture(0x1FBC6, lambda: _HEAD() + lines(72, [(CX, 540), (CX, 210)], _LEGS, [(75, 545), (CX, 340), (549, 545)]))
_leaning = lambda: _HEAD(215) + lines(72, [(235, 540), (CX + 20, 210)], [(180, -30), (CX + 20, 210), (480, -30)], [(105, 330), (264, 420), (470, 440)])
picture(0x1FBC7, _leaning); picture(0x1FBC8, lambda: _leaning().mirror(CX))
picture(0x1FBC9, lambda: _HEAD() + lines(72, [(CX, 540), (CX, 300)], [(120, 390), (500, 390)], [(245, 90), (245, -30)], [(375, 90), (375, -30)])
        + soft([(CX - 30, 400), (CX + 30, 400), (490, 90), (130, 90)], 18))
picture(0x1FBCA, lambda: _white(poly([(80, 90), (80, 300), (CX, 530), (540, 300), (540, 90), (CX, 320)]), 54))

# ---------------------------------------------------------------- seven-segment digits
_SEGMENT = {200: 32, 400: 48, 800: 70}                                # half as thick as a segment, in Light, Regular and ExtraBold
_SEG = {"a": (0, 2, 1, 2), "b": (1, 1, 1, 2), "c": (1, 0, 1, 1), "d": (0, 0, 1, 0), "e": (0, 0, 0, 1), "f": (0, 1, 0, 2), "g": (0, 1, 1, 1)}


def _bar(h, x0, y0, x1, y1, g=10):
    """One lit segment: a bar 2h thick with pointed ends. The digit stays as large in every weight."""
    x0, x1 = (120 + 380 * v + (48 - h) * (2 * v - 1) for v in (x0, x1)); y0, y1 = (350 * v + (48 - h) * (v - 1) for v in (y0, y1))
    if y0 == y1:
        return poly([(x0 + g, y0), (x0 + g + h, y0 + h), (x1 - g - h, y0 + h), (x1 - g, y0), (x1 - g - h, y0 - h), (x0 + g + h, y0 - h)])
    return poly([(x0, y0 + g), (x0 - h, y0 + g + h), (x0 - h, y1 - g - h), (x0, y1 - g), (x0 + h, y1 - g - h), (x0 + h, y0 + g + h)])


def _digit(names, h):
    return sum((_bar(h, *_SEG[n]) for n in names[1:]), _bar(h, *_SEG[names[0]]))


for _i, _n in enumerate(("abcdef", "bc", "abged", "abgcd", "fgbc", "afgcd", "afgedc", "abc", "abcdefg", "abcdfg")):
    cell(0x1FBF0 + _i, frozen(("legacy", 0x1FBF0 + _i), lambda R, weight, n=_n: _digit(n, _SEGMENT[weight]), redraw="cell"))
