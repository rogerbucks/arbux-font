"""Full-width letters, figures and signs: the ordinary shapes, each centred in a square as wide as the text is high
(U+FF01-FF60, FFE0-FFE6), and their half-width arrows and shapes (U+FFE8-FFEE).

In Arbux Mono a full-width character fills two cells, as terminals and code editors expect. Closing marks sit at the left
of their square and opening ones at the right, the way Chinese and Japanese text sets them.
Imported in glyphs.py after more_enclosed.py, before features.py.
"""
import extras
from accents import name_of
from glyphs import G, S
from more_grid import CELL, FIXED
from more_letters import NEW
from symbols import ax, xform

LEFT, MIDDLE, RIGHT = 0.27, 0.5, 0.73                           # where the middle of the shape sits in its square
SIDE = {**dict.fromkeys(",.)]}｠", LEFT), **dict.fromkeys("([{｟", RIGHT)}
DOUBLES = {"｟": 0x2985, "｠": 0x2986, "￠": 0xA2, "￡": 0xA3, "￢": 0xAC, "￣": 0xAF, "￤": 0xA6, "￥": 0xA5, "￦": 0x20A9}
BY_CODE = {u: n for n, (u, _) in G.items() if u is not None}


def wide(uv, fn, em=1.0, side=MIDDLE, like=None):
    """em: width of the square, in ems. like: ordinary glyph whose stroke settings it follows."""
    n = name_of(uv)
    G[n] = (uv, lambda P, fn=fn: (fn(P), "N", "N"))
    FIXED[n] = (em, side); NEW.add(n)
    for table in (extras.WSCALE, extras.SYM_CAP, extras.SYM_RATE):
        if like in table:
            table[n] = table[like]


def ordinary(src):
    return lambda P: G[src][1](P)[0]


def full_line(P, y):
    """A line as wide as the square, less one stroke, so that a row of them joins up."""
    half = (getattr(P, "mono_room", 0) and CELL) or 500
    return [S(-half, y).L(half, y)]


for _uv in range(0xFF01, 0xFF5F):
    _ch = chr(_uv - 0xFEE0)
    _src = BY_CODE[ord(_ch)]
    wide(_uv, (lambda P: full_line(P, P.desc * 0.55)) if _ch == "_" else ordinary(_src), side=None if _ch == "_" else SIDE.get(_ch, MIDDLE), like=_src)
for _ch, _u in DOUBLES.items():
    _src = BY_CODE[_u]
    wide(ord(_ch), (lambda P: full_line(P, P.asc)) if _ch == "￣" else ordinary(_src), side=None if _ch == "￣" else SIDE.get(_ch, MIDDLE), like=_src)


def small(src, k=0.62):
    """An ordinary sign made narrow enough for half a square."""
    def fn(P):
        return xform(G[src][1](P)[0], k, k, 0, ax(P) * (1 - k))
    return fn


wide(0xFFE8, lambda P: [S(0, P.desc).L(0, P.asc)], em=0.5)
for _uv, _u in ((0xFFE9, 0x2190), (0xFFEA, 0x2191), (0xFFEB, 0x2192), (0xFFEC, 0x2193), (0xFFED, 0x25A0), (0xFFEE, 0x25CB)):
    wide(_uv, small(BY_CODE[_u]), em=0.5, like=BY_CODE[_u])
