"""Chess Symbols: the pieces of more_pictures.py half black and half white, turned to all sides, and the pieces of fairy chess.

Imported in glyphs.py after more_computers.py.
"""
from more_pictures import _chess, bw, cover, pic
import more_xiangqi as xiangqi
from more_shapes import dsc, line, shape, union
from glyphs import S
from solid import CUT, PACKED, Area, disc, poly, rect

EDGE = 44                                                    # line width of the white pieces, as in more_pictures.py
KINDS = ("king", "queen", "rook", "bishop", "knight", "pawn")
black = lambda a, l: a - l
white = lambda a, l: a.outline(EDGE) + (l & a)
_LEFT = rect(-900, -900, 0, 900)
neutral = lambda a, l: (black(a, l) & _LEFT) + (white(a, l) - _LEFT)
LOOKS = (white, black, neutral)


def centred(a):
    x0, y0, x1, y1 = a.box
    return a.move(-(x0 + x1) / 2, -(y0 + y1) / 2)


def piece(uv, kind, look, deg=0):
    """deg: turned clockwise."""
    if deg:
        shape(uv, look=PACKED, fn=lambda: centred(centred(look(*_chess(kind))).rot(-deg)))
    else:
        shape(uv, look=PACKED, fn=lambda: look(*_chess(kind)))


for _i, _k in enumerate(KINDS):
    piece(0x1FA00 + _i, _k, neutral)
    for _j, _look in enumerate(LOOKS):
        for _base, _deg in ((0x1FA09, 90), (0x1FA1E, 180), (0x1FA33, 270)):
            piece(_base + 6 * _j + _i, _k, _look, _deg)
for _j, _look in enumerate(LOOKS):
    for _base, _deg in ((0x1FA06, 45), (0x1FA1B, 135), (0x1FA30, 225), (0x1FA45, 315)):
        piece(_base + _j, "knight", _look, _deg)


# ---------------------------------------------------------------- equihopper: two triangles with a bar between them
def _hopper(look, deg=0):
    a = poly([(-290, 220), (-290, -220), (-40, 0)]).grow(6); b = rect(-32, -120, 32, 120)
    l, r = a, a.mirror(); both = l.outline(EDGE) + r.outline(EDGE)
    if look is black:
        both = l + r
    if look is neutral:
        both = l + r.outline(EDGE)
    both = cover(both, b, 24) - (Area() if look is black else rect(-8, -95, 8, 95))
    return both.rot(-deg) if deg else both


for _j, _look in enumerate(LOOKS):
    shape(0x1FA48 + _j, lambda k=_look: _hopper(k), look=PACKED); shape(0x1FA4B + _j, lambda k=_look: _hopper(k, 90), look=PACKED)


# ---------------------------------------------------------------- a knight that also moves as another piece
def _head(k=0.86, dy=0):
    """The knight without its foot."""
    a, l = _chess("knight"); top = rect(-900, -195, 900, 900)
    return (a & top).scale(k).move(0, dy), (l & top).scale(k).move(0, dy)


def _knight_queen():
    a, l = _head(0.86, -60); pts = ((-235, 120), (-120, 235), (20, 285), (155, 240), (245, 130))
    crown = union(poly([(x * .55 - 38, -20), (x, y), (x * .55 + 38, -20)]).grow(8) + dsc(34).move(x, y + 14) for x, y in pts)
    return cover(crown, a, 26) + rect(-120, -290, 160, -210), l


def _knight_rook():
    a, l = _head(0.86, 55)
    foot = rect(-190, -200, 215, -115) + rect(-190, -300, -110, -190) + rect(-28, -300, 53, -190) + rect(135, -300, 215, -190)
    return a + foot, l + (rect(-140, -128, 165, -98))


def _knight_bishop():
    a, l = _head(0.86, 55)
    band = pic(S(-290, -290).C(-220, -200, -110, -300, 0, -200), S(290, -290).C(220, -200, 110, -300, 0, -200), w=72)
    return a + band + rect(-110, -215, 140, -110), l


bw(0x1FA51, 0x1FA4E, _knight_queen, EDGE, look=PACKED); bw(0x1FA52, 0x1FA4F, _knight_rook, EDGE, look=PACKED); bw(0x1FA53, 0x1FA50, _knight_bishop, EDGE, look=PACKED)

# ---------------------------------------------------------------- ferz, a ball with a cross; alfil, an elephant
_stand = lambda: rect(-200, -310, 200, -235) + poly([(-150, -240), (150, -240), (110, -165), (-110, -165)])


def _ferz():
    return dsc(225).move(0, 65) + _stand(), line((-85, -20), (85, 150), w=50) + line((-85, 150), (85, -20), w=50) + line((-120, -185), (120, -185), w=24)


def _alfil():
    a = disc(45, 70, 235, 225) + rect(-70, -180, 215, 0) + _stand().move(75) - rect(-200, -330, -120, -150)
    trunk = pic(S(-150, 60).C(-230, -40, -190, -170, -190, -250).C(-190, -310, -120, -310, -110, -270), w=84)
    tusk = pic(S(-130, -70).C(-190, -140, -260, -130, -300, -80), w=52)
    return cover(a + trunk, tusk, 22), dsc(22).move(-70, 130) + pic(S(60, 180).C(10, 60, 30, -60, 130, -80).C(200, -60, 230, 20, 225, 70), w=30) + line((-30, -180), (190, -180), w=24)


bw(0x1FA56, 0x1FA54, _ferz, EDGE, look=PACKED); bw(0x1FA57, 0x1FA55, _alfil, EDGE, look=PACKED)


# ---------------------------------------------------------------- Chinese chess
for _u in xiangqi.PIECES:
    shape(_u, lambda u=_u: xiangqi.glyph(u), **(dict(look=CUT, cut=True) if xiangqi.black(_u) else dict(look=PACKED, frame=True)))
