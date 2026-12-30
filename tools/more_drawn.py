"""Signs and pictures written as lines of text, in the notation of signs.py.

tools/signs/extra_lines*.txt: line signs. They get bolder with the text. The box, 0 to 100, is one capital high, edge to edge.
tools/signs/extra_solid*.txt: pictures, whose lines follow the weight (weights.py). The box is 620 units high, round the middle of the capitals.
In a picture the parts are laid down in order, and a few more commands help:
    G 6     width of the lines from here on, in box units (8.4 at the start)
    E  I    from here on the parts are taken away (E) or put down again (I)
    X       fills the line just drawn
    V       clears the inside of the line just drawn, so that it hides what is behind it, and draws the line
    F and Q are put down or taken away by E and I too; f and q always take away.
Imported in glyphs.py after more_dialect.py.
"""
import math
from glyphs import S, Dot
from more_symbols import add
from signs import load, parts, strokes
from solid import PEN, Area, disc, frozen, ink, inside, poly

HIGH = 620                      # height of a picture, as in more_pictures.py
REG = 72                        # stroke of Regular
WIDTH = 8.4                     # its lines, in box units: 52


def calm(P):
    """How much smaller a dot is than the letters' dots: past Regular it grows a third as fast, so it keeps clear of the lines."""
    return (REG + (P.W - REG) / 3) / P.W if P.W > REG else 1


def line_sign(uv, prims):
    """The outer edges of the strokes touch the baseline and the capital height. A W at the start sets the width of the lines.
    The asteroid signs hold a picture and a star, so they are taller, like the marks of the planets."""
    tall = 0x1CEC0 <= uv <= 0x1CED0
    w = prims[0][2] if prims[0][0] == "W" else None

    def fn(P):
        h = w_ = P.w * (w or 1); k = (P.cap - 2 * w_) / P.cap
        if tall:
            k *= 1.22; h -= 0.14 * P.cap
        out = strokes(P, prims[1:] if w else prims, high=k)
        for s in out:
            if isinstance(s, Dot):
                s.y += h; s.r *= (w or 1) * calm(P)
            else:
                s.p.offset(0, h)
        return out
    add(uv, fn, w=w, cap=84)


def picture(prims, q=HIGH / 100, tall=None):
    """The picture as one solid shape, its box level with x = 0 at the left and y = 0 in the middle.
    q: units to one step of the box. tall: the same for its height, where that differs."""
    tall = tall or q; X = lambda p: (p[0] * q, (50 - p[1]) * tall)
    a, w, put, line, todo = Area(), WIDTH * q, True, None, None

    def lay(part, on):
        nonlocal a
        a = a + part if on else a - part

    def flush(fill=None):
        nonlocal line
        if line is None:
            return
        shape = inside(line) if fill else None
        if fill == "V":
            lay(shape, False)
        if fill == "X":
            lay(shape, put)
        lay(ink([line], w), put)
        line = None
    for c, pts, e in prims:
        pts = [X(p) for p in pts]
        if c == "M":
            flush(); line = S(*pts[0])
        elif c == "L":
            line.L(*pts[0])
        elif c == "C":
            line.C(*pts[0], *pts[1], *pts[2])
        elif c == "Z":
            line.p.close()
        elif c in "XV":
            flush(c)
        elif c == "O":
            flush(); rx, ry, t = e[0] * q, e[1] * tall, -e[2]; x, y = pts[0]; k = .5523
            f = lambda u, v: (x + u * rx * math.cos(t) - v * ry * math.sin(t), y + u * rx * math.sin(t) + v * ry * math.cos(t))
            line = S(*f(1, 0))
            for u, v, z in (((1, k), (k, 1), (0, 1)), ((-k, 1), (-1, k), (-1, 0)), ((-1, -k), (-k, -1), (0, -1)), ((k, -1), (1, -k), (1, 0))):
                line.C(*f(*u), *f(*v), *f(*z))
            line.p.close()
        else:
            flush()
            if c == "D":
                lay(disc(*pts[0], 0.62 * WIDTH * q * e), put)
            elif c == "F":
                lay(poly(pts), put and not e)
            elif c == "Q":
                s = S(*pts[0])
                for (x0, y0), (x1, y1), (x2, y2) in zip(pts[::2], pts[1::2], pts[2::2]):
                    s.C((x0 + 2 * x1) / 3, (y0 + 2 * y1) / 3, (x2 + 2 * x1) / 3, (y2 + 2 * y1) / 3, x2, y2)
                s.p.close(); lay(inside(s), put and not e)
            elif c == "G":
                w = e * q
            elif c in "EI":
                put = c == "I"
            else:
                raise ValueError(f"{c} cannot be used in a picture")
    flush()
    return a


GROWS = {0x1FBFA}                # the bell of the old computers: a plain dark shape, which gets larger with the weight as the pictures beside it do


def solid_sign(uv, prims, y=None):
    def draw(R):
        a = picture(prims)
        return a.move(-a.box[0], R.cap / 2 if y is None else y)
    add(uv, frozen(uv, draw, **(dict(fit=False, pen=PEN) if uv in GROWS else {})))


for _script, _make in (("extra_lines", line_sign), ("extra_solid", solid_sign)):
    _signs, _pieces = load(_script)
    for _u, (_t, _) in sorted(_signs.items()):
        _make(_u, parts(_t, _pieces))
