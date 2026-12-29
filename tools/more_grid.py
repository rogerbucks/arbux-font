"""Characters drawn on a fixed grid, so they join up with their neighbours: box drawing, blocks and braille.

Box and block characters fill a cell as wide as a Mono character (CELL) and as tall as the line (BOTTOM to TOP, which
are the font's own line metrics). Lines are solid shapes that end exactly on the cell edge, never slanted in italic.

Imported in glyphs.py after more_marks.py; registers into glyphs.G.
"""
import symbols
from accents import name_of
from glyphs import G, Dot
from skeleton import Fill
from more_letters import NEW
from symbols import ax

# Width of a grid character in every family (the Mono cell). 625 thousandths is five eighths, so every letter is a whole number of
# pixels wide at 8, 16, 24px (and on Retina screens at 12 and 20px too) and all copies of a letter look the same. At 620 they
# differed: Roger 2026-12-29, "it's really obvious that there's something weird going on". Tested in qa_small.py.
CELL = 625
from glyphs import LINE_TOP as TOP, LINE_BOTTOM as BOTTOM      # the line's top and bottom (1075, -330)
LAP = 20                     # box lines run a little past the line, so no hairline shows between two rows
UPRIGHT = set()              # glyphs that keep their own slant in the italic fonts (mathematical alphabets)
FIXED = {}                   # glyph -> (width in ems, where the middle of its ink sits, 0-1, or None: drawn round x = 0). An em is two Mono cells
GRID = set()                 # glyphs drawn in cell coordinates: fixed width, not moved, not squeezed, not slanted


def cell(uv, fn):
    n = name_of(uv)
    old = n in G                                          # ─ and ━ were in the first character set
    G[n] = (uv, lambda P, fn=fn: (fn(P), "N", "N"))
    symbols.SYMBOL.discard(n)
    GRID.add(n)
    if not old:
        NEW.add(n)


def rect(x0, y0, x1, y1, hole=False):
    return Fill([(x0, y0), (x0, y1), (x1, y1), (x1, y0)], hole)


# ---------------------------------------------------------------- box drawing
def thin(P):
    return min(P.W, 110)


def thick(P):
    return min(P.W * 1.9, 170)


def twin(P):
    """Distance of each line of a double line from the middle."""
    return thin(P) * 0.5 + max(30, 62 - thin(P) * 0.2)


def mid(P):
    return CELL / 2, ax(P)


def box(l=0, r=0, u=0, d=0):
    """Arms: 0 none, 1 light, 2 heavy, 3 double."""
    def fn(P):
        x, y = mid(P); t, h, g = thin(P), thick(P), twin(P)
        arms = dict(l=l, r=r, u=u, d=d)
        if 3 not in arms.values():
            half = {0: 0, 1: t / 2, 2: h / 2}
            v, z = max(half[u], half[d]), max(half[l], half[r])         # cover the crossing with the heavier line
            out = []
            if l: out.append(rect(0, y - half[l], x + v if (u or d) else x, y + half[l]))
            if r: out.append(rect(x - v if (u or d) else x, y - half[r], CELL, y + half[r]))
            if u: out.append(rect(x - half[u], y - z if (l or r) else y, x + half[u], TOP + LAP))
            if d: out.append(rect(x - half[d], BOTTOM - LAP, x + half[d], y + z if (l or r) else y))
            return out
        e = t / 2
        out = []
        dv, dh = 3 in (u, d), 3 in (l, r)
        # vertical lines
        for s in ((-1, 1) if dv else (0,)):
            sx = x + s * g
            for arm, sgn in ((u, 1), (d, -1)):
                if not arm:
                    continue
                other = d if sgn == 1 else u
                side = l if s < 0 else r                                # the arm on this line's own side
                if not dh:
                    stop = y - sgn * e if (l or r) else y
                    if s and not side and not other and (l or r):
                        stop = y - sgn * e
                elif s == 0:                                            # one vertical meeting a double horizontal
                    stop = (y - sgn * (g + e)) if (not other or (l and r) is False) else y
                    if l and r:
                        stop = y + sgn * (g - e) if not other else y
                else:
                    near = y + sgn * g                                  # the horizontal line nearest this arm
                    stop = near - sgn * e if side else (y if other else y - sgn * (g + e))
                a, b = sorted((stop, TOP + LAP if sgn == 1 else BOTTOM - LAP))
                out.append(rect(sx - e, a, sx + e, b))
        for s in ((-1, 1) if dh else (0,)):
            sy = y + s * g
            for arm, sgn in ((r, 1), (l, -1)):
                if not arm:
                    continue
                other = l if sgn == 1 else r
                side = d if s < 0 else u
                if not dv:
                    stop = x - sgn * e if (u or d) else x
                elif s == 0:
                    if u and d:
                        stop = x + sgn * (g - e) if not other else x
                    else:
                        stop = x - sgn * (g + e) if not other else x
                else:
                    near = x + sgn * g
                    stop = near - sgn * e if side else (x if other else x - sgn * (g + e))
                a, b = sorted((stop, CELL if sgn == 1 else 0))
                out.append(rect(a, sy - e, b, sy + e))
        return out
    return fn


def dashes(n, heavy, vertical):
    def fn(P):
        x, y = mid(P); h = (thick(P) if heavy else thin(P)) / 2
        full = (TOP - BOTTOM) if vertical else CELL
        step = full / n; gap = step * 0.34
        out = []
        for i in range(n):
            a, b = i * step + gap / 2, (i + 1) * step - gap / 2
            out.append(rect(x - h, BOTTOM + a, x + h, BOTTOM + b) if vertical else rect(a, y - h, b, y + h))
        return out
    return fn


L_, H_ = 1, 2
_BOX = {0x2500: (1, 1, 0, 0), 0x2501: (2, 2, 0, 0), 0x2502: (0, 0, 1, 1), 0x2503: (0, 0, 2, 2)}
for _i, (_a, _b) in enumerate([("r", "d"), ("l", "d"), ("r", "u"), ("l", "u")]):       # corners ┌ ┐ └ ┘
    for _j, (_h, _v) in enumerate([(1, 1), (2, 1), (1, 2), (2, 2)]):
        _BOX[0x250C + 4 * _i + _j] = tuple({_a: _h, _b: _v}.get(k, 0) for k in "lrud")
_T3 = [(1, 1, 1), (2, 1, 1), (1, 2, 1), (1, 1, 2), (1, 2, 2), (2, 2, 1), (2, 1, 2), (2, 2, 2)]
for _j, (_h, _u, _d) in enumerate(_T3):                                                # ├ ┤: horizontal, up, down
    _BOX[0x251C + _j] = (0, _h, _u, _d); _BOX[0x2524 + _j] = (_h, 0, _u, _d)
_T4 = [(1, 1, 1), (2, 1, 1), (1, 2, 1), (2, 2, 1), (1, 1, 2), (2, 1, 2), (1, 2, 2), (2, 2, 2)]
for _j, (_l, _r, _v) in enumerate(_T4):                                                # ┬ ┴: left, right, vertical
    _BOX[0x252C + _j] = (_l, _r, 0, _v); _BOX[0x2534 + _j] = (_l, _r, _v, 0)
for _j, _q in enumerate([(1, 1, 1, 1), (2, 1, 1, 1), (1, 2, 1, 1), (2, 2, 1, 1), (1, 1, 2, 1), (1, 1, 1, 2), (1, 1, 2, 2), (2, 1, 2, 1),
                         (1, 2, 2, 1), (2, 1, 1, 2), (1, 2, 1, 2), (2, 2, 2, 1), (2, 2, 1, 2), (2, 1, 2, 2), (1, 2, 2, 2), (2, 2, 2, 2)]):
    _BOX[0x253C + _j] = _q
_BOX.update({0x2550: (3, 3, 0, 0), 0x2551: (0, 0, 3, 3)})
for _j, _q in enumerate([(0, 3, 0, 1), (0, 1, 0, 3), (0, 3, 0, 3), (3, 0, 0, 1), (1, 0, 0, 3), (3, 0, 0, 3), (0, 3, 1, 0), (0, 1, 3, 0), (0, 3, 3, 0),
                         (3, 0, 1, 0), (1, 0, 3, 0), (3, 0, 3, 0), (0, 3, 1, 1), (0, 1, 3, 3), (0, 3, 3, 3), (3, 0, 1, 1), (1, 0, 3, 3), (3, 0, 3, 3),
                         (3, 3, 0, 1), (1, 1, 0, 3), (3, 3, 0, 3), (3, 3, 1, 0), (1, 1, 3, 0), (3, 3, 3, 0), (3, 3, 1, 1), (1, 1, 3, 3), (3, 3, 3, 3)]):
    _BOX[0x2552 + _j] = _q
_BOX.update({0x2574: (1, 0, 0, 0), 0x2575: (0, 0, 1, 0), 0x2576: (0, 1, 0, 0), 0x2577: (0, 0, 0, 1), 0x2578: (2, 0, 0, 0), 0x2579: (0, 0, 2, 0),
             0x257A: (0, 2, 0, 0), 0x257B: (0, 0, 0, 2), 0x257C: (1, 2, 0, 0), 0x257D: (0, 0, 1, 2), 0x257E: (2, 1, 0, 0), 0x257F: (0, 0, 2, 1)})
for _uv, _q in _BOX.items():
    cell(_uv, box(*_q))
for _uv, _n, _hv, _vt in [(0x2504, 3, 0, 0), (0x2505, 3, 1, 0), (0x2506, 3, 0, 1), (0x2507, 3, 1, 1), (0x2508, 4, 0, 0), (0x2509, 4, 1, 0), (0x250A, 4, 0, 1),
                          (0x250B, 4, 1, 1), (0x254C, 2, 0, 0), (0x254D, 2, 1, 0), (0x254E, 2, 0, 1), (0x254F, 2, 1, 1)]:
    cell(_uv, dashes(_n, _hv, _vt))


def rounded(sx, sy):
    """╭ ╮ ╯ ╰: a quarter turn as thick as the straight lines, with straight ends that reach the cell edge."""
    def fn(P):
        x, y = mid(P); h = thin(P) / 2; r = CELL * 0.36
        k = 0.5523; n = 6
        import math
        pts = lambda q: [(x + sx * (r - q * math.cos(math.pi / 2 * i / n)), y + sy * (r - q * math.sin(math.pi / 2 * i / n))) for i in range(n + 1)]
        return [Ring4(pts, r + h, r - h, (x + sx * r, y + sy * r), sx, sy),
                rect(*sorted((x + sx * r, CELL if sx > 0 else 0))[:1], y - h, sorted((x + sx * r, CELL if sx > 0 else 0))[1], y + h),
                rect(x - h, min(y + sy * r, TOP + LAP if sy > 0 else BOTTOM - LAP), x + h,
                     max(y + sy * r, TOP + LAP if sy > 0 else BOTTOM - LAP))]
    return fn


class Ring4(Fill):
    """A quarter ring of two smooth quadratic edges."""

    def __init__(self, pts, ro, ri, c, sx, sy):
        import math
        n = 3
        def edge(q):
            out = []
            for i in range(n):
                a0, a1 = math.pi / 2 * i / n, math.pi / 2 * (i + 1) / n
                am = (a0 + a1) / 2; m_ = q / math.cos((a1 - a0) / 2)
                out.append((a0, am, m_, a1))
            return out
        at = lambda q, a: (c[0] - sx * q * math.cos(a), c[1] - sy * q * math.sin(a))
        super().__init__([at(ro, 0), at(ro, math.pi / 2), at(ri, math.pi / 2), at(ri, 0)])
        import skia
        p = skia.Path(); p.moveTo(*at(ro, 0))
        for a0, am, m_, a1 in edge(ro):
            p.quadTo(*at(m_, am), *at(ro, a1))
        p.lineTo(*at(ri, math.pi / 2))
        for a0, am, m_, a1 in reversed(edge(ri)):
            p.quadTo(*at(m_, am), *at(ri, a0))
        p.close()
        self.p = p


for _uv, _sx, _sy in [(0x256D, 1, -1), (0x256E, -1, -1), (0x256F, -1, 1), (0x2570, 1, 1)]:
    cell(_uv, rounded(_sx, _sy))


def diagonal(up):
    def fn(P):
        import math
        h = TOP - BOTTOM; t = thin(P) / 2 * math.hypot(CELL, h) / h     # half its width measured along the line's edge
        a = [(-t, BOTTOM), (t, BOTTOM), (CELL + t, TOP), (CELL - t, TOP)]
        return [Fill(a if up else [(CELL - x, y) for x, y in a])]
    return fn


cell(0x2571, diagonal(True)); cell(0x2572, diagonal(False))
cell(0x2573, lambda P: diagonal(True)(P) + diagonal(False)(P))

# ---------------------------------------------------------------- blocks
FULL = TOP - BOTTOM
_part = lambda x0, y0, x1, y1: (lambda P: [rect(CELL * x0, BOTTOM + FULL * y0, CELL * x1, BOTTOM + FULL * y1)])
cell(0x2580, _part(0, .5, 1, 1))
for _i in range(1, 9):
    cell(0x2580 + _i, _part(0, 0, 1, _i / 8))                                          # ▁ … █
for _i in range(1, 8):
    cell(0x2588 + _i, _part(0, 0, 1 - _i / 8, 1))                                      # ▉ … ▏
cell(0x2590, _part(.5, 0, 1, 1)); cell(0x2594, _part(0, 7 / 8, 1, 1)); cell(0x2595, _part(7 / 8, 0, 1, 1))


def shade(level):
    """░ ▒ ▓: a quarter, half and three quarters ink, in tiles that carry on into the next cell."""
    nx, ny = 4, 8
    w, h = CELL / nx / 2, FULL / ny / 2

    def fn(P):
        tiles = [(i * 2 * w, BOTTOM + j * 2 * h) for i in range(nx) for j in range(ny)]
        if level == 3:
            return [rect(0, BOTTOM, CELL, TOP)] + [rect(x + w / 2, y + h / 2, x + 1.5 * w, y + 1.5 * h, hole=True) for x, y in tiles]
        if level == 1:
            return [rect(x + w / 2, y + h / 2, x + 1.5 * w, y + 1.5 * h) for x, y in tiles]
        return [rect(x, y, x + w, y + h) for x, y in tiles] + [rect(x + w, y + h, x + 2 * w, y + 2 * h) for x, y in tiles]
    return fn


for _i in (1, 2, 3):
    cell(0x2590 + _i, shade(_i))
_Q = {"ul": (0, .5, .5, 1), "ur": (.5, .5, 1, 1), "ll": (0, 0, .5, .5), "lr": (.5, 0, 1, .5)}
for _uv, _qs in [(0x2596, "ll"), (0x2597, "lr"), (0x2598, "ul"), (0x2599, "ul ll lr"), (0x259A, "ul lr"), (0x259B, "ul ur ll"), (0x259C, "ul ur lr"),
                 (0x259D, "ur"), (0x259E, "ur ll"), (0x259F, "ur ll lr")]:
    cell(_uv, lambda P, q=_qs.split(): [r for k in q for r in _part(*_Q[k])(P)])

# ---------------------------------------------------------------- braille
_DOTS = [(0, 3), (0, 2), (0, 1), (1, 3), (1, 2), (1, 1), (0, 0), (1, 0)]              # dots 1-8: column, row from below


def braille(bits):
    def fn(P):
        r = 40 + P.W * 0.18; dx = 118; dy = 200; y0 = -40
        return [Dot(CELL / 2 + (c * 2 - 1) * dx, y0 + row * dy + dy / 2, r) for i, (c, row) in enumerate(_DOTS) if bits >> i & 1]
    return fn


for _i in range(256):
    cell(0x2800 + _i, braille(_i))
for _n in ("uni2501",):                                    # drawn as a solid shape now, so no extra stroke weight
    import extras
    extras.WSCALE.pop(_n, None)
