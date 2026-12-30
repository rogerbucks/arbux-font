"""Drawing kit for Arbux Colour: flat-colour emoji with a dark outline (style A, docs/design-spec.md).

An emoji is a list of parts, back to front, drawn round (0, 0) in a box of about 660 x 660 units:
    body(area, "red")     a coloured shape with a dark rim (rim_of)
    on(area, "ink")       a flat detail on top of a body, no rim. Dark details use "ink", never the text colour
    text(area)            lines in the text colour, for parts that stand free of any body
Register one with e("🔒", lambda: [...]). "skin" (and "skinb" for a second person) gives the emoji its
five skin tones.
The one-colour version that apps without colour support show is worked out from the same parts (one_colour).
"""
import math
import pathops
from skeleton import S
from solid import Area, disc, ink, inside, poly, rect, ringed

PAL = dict(red="D23B30", orange="D9731F", yellow="FFC83D", green="1F8F55", blue="2F7FD0", purple="8E5BC9", brown="9A6238",
           grey="7F8A96", ink="15181C", white="FFFFFF", pale="DCE6EF", pink="E0609A", lime="8CC152", sky="8CC8F0", tan="E2B77E",
           dark="4A535E", rose="F7B4C4", cream="FFF0CF", teal="1E8E96", wine="8C2A3C", gold="E0A21B", navy="2B4A86",
           forest="1C6B41", peach="F2A65E", lilac="C9B2EA", mint="A9DDC0",
           skin="FFC83D", skin1="F7D9BC", skin2="E8BC93", skin3="C98F62", skin4="A86B43", skin5="8A5536",
           hair="5A3826", skinb="FFC83D", soft="7A8490")
NAMES = list(PAL)                             # the order is the font's palette: only add at the end
TEXT = 0xFFFF
NIGHT = {"ink", "dark", "navy", "wine", "hair"}     # colours so dark that their outline is "soft" grey: with a dark one they would vanish on a dark page
LIGHT = {"white", "yellow", "pale", "sky", "tan", "rose", "cream", "peach", "lilac", "mint", "lime", "skin", "skinb", "gold"}
RIM = 42                                      # outline width, before EMOJI_SIZE: just under a pixel in 16px text
MID = 350                                     # height of the middle of an emoji: half the capitals
ADVANCE = 760
EMOJI_SIZE = 1.25                             # emoji are drawn as tall as a capital, then made this much larger (Roger, 2026-12-30). Tiles, cards and chess pieces are not
rim_of = lambda c: "soft" if c in NIGHT else "ink"      # an outline is dark on every page: in the text colour it was white on a dark one (Roger, 2026-12-30: "I don't think they go well")
EMOJI = {}                                    # characters -> function that returns the parts


def e(chars, fn):
    if chars in EMOJI:
        raise ValueError(f"{chars} is drawn twice")
    EMOJI[chars] = lambda: flat_list(fn())


def flat_list(parts):
    """Parts may be given in nested lists."""
    return [q for p in parts for q in (flat_list(p) if isinstance(p, list) else [p])]


# ---------------------------------------------------------------- parts
body = lambda a, c, rim=RIM: ("body", a, c, rim)
on = lambda a, c: ("on", a, c)
still = lambda a, c: ("on", a, c, 0)               # a detail that is the same in every weight, such as the pips of a domino
text = lambda a: ("text", a)
bit = lambda a, c, w=24: [on(a, "ink"), ("on", a.shrink(w), c, w)]  # a small coloured piece on a body, with a dark edge


def change(parts, fn):
    """The same parts with every area passed through fn."""
    return [(p[0], fn(p[1]), *p[2:]) for p in flat_list(parts)]


moved = lambda parts, dx, dy=0: change(parts, lambda a: a.move(dx, dy))
turned = lambda parts, deg, cx=0, cy=0: change(parts, lambda a: a.rot(deg, cx, cy))
mirrored = lambda parts: change(parts, lambda a: a.mirror())
sized = lambda parts, k, dx=0, dy=0: change(parts, lambda a: a.scale(k).move(dx, dy))   # rims keep their width
mini = lambda parts, k, dx=0, dy=0: [(p[0], p[1].scale(k).move(dx, dy), p[2], max(20, p[3] * k)) if p[0] == "body" else (p[0], p[1].scale(k).move(dx, dy), *p[2:])
                                    for p in flat_list(parts)]                    # rims get thinner too
recolour = lambda parts, **to: [(p[0], p[1], to.get(p[2], p[2]), *p[3:]) if len(p) > 2 else p for p in flat_list(parts)]


# ---------------------------------------------------------------- shapes
def box(x0, y0, x1, y1, r=30):
    """A box with round corners."""
    r = min(r, (x1 - x0) / 2 - 1, (y1 - y0) / 2 - 1)
    if r <= 0:
        return rect(x0, y0, x1, y1)
    p = pathops.Path(); q = p.getPen(); k = 0.4142 * r; d = r * (1 - 0.7071)
    q.moveTo((x0 + r, y0)); q.lineTo((x1 - r, y0))
    for cx, cy, a in ((x1, y0, 0), (x1, y1, 1), (x0, y1, 2), (x0, y0, 3)):
        sx, sy = (1 if cx == x1 else -1), (1 if cy == y1 else -1); f = r - k
        side = (cx, cy - sy * r); flat = (cx - sx * r, cy); m = (cx - sx * d, cy - sy * d)
        nx, ny = (cx, cy - sy * f), (cx - sx * f, cy)
        first, c1, c2, last = (flat, ny, nx, side) if a % 2 == 0 else (side, nx, ny, flat)
        q.lineTo(first); q.qCurveTo(c1, m); q.qCurveTo(c2, last)
    q.closePath()
    return Area(pathops.simplify(p, clockwise=True))


def shape(*pts, r=16):
    """A polygon with corners rounded outwards by r: draw it r smaller than it should be."""
    a = poly(pts)
    return a.grow(r) if r else a


def line(*pts, w=46):
    """A round-ended line through the points. A 6-number point is a curve: two handles, then its end."""
    s = S(*pts[0])
    for p in pts[1:]:
        s.C(*p) if len(p) == 6 else s.L(*p)
    return ink([s], w)


def curve(*pts):
    """The region inside a path given like line()."""
    s = S(*pts[0])
    for p in pts[1:]:
        s.C(*p) if len(p) == 6 else s.L(*p)
    return inside(s)


def join(*items):
    out = Area()
    for a in items:
        for b in ([a] if isinstance(a, Area) else a):
            out = out + b
    return out


oval = disc
ring = lambda x, y, r, w: ringed(x, y, r, w)                 # centre line radius r
at = lambda r, deg, x=0, y=0: (x + r * math.cos(math.radians(deg)), y + r * math.sin(math.radians(deg)))
fan = lambda a, n, start=0: join([a.rot(start + 360 * i / n) for i in range(n)])
below = lambda y: rect(-999, -999, 999, y)
above = lambda y: rect(-999, y, 999, 999)
left = lambda x: rect(-999, -999, x, 999)
right = lambda x: rect(x, -999, 999, 999)


def star(n, r, q, start=90, x=0, y=0):
    return poly([at(r if i % 2 == 0 else r * q, start + 180 * i / n, x, y) for i in range(2 * n)])


def heart(k=1.0, x=0, y=0):
    return curve((0, -275), (-80, -180, -305, -60, -305, 110), (-305, 220, -230, 280, -150, 280), (-75, 280, -25, 235, 0, 170),
                 (25, 235, 75, 280, 150, 280), (230, 280, 305, 220, 305, 110), (305, -60, 80, -180, 0, -275)).scale(k).move(x, y)


def droplet(x, y, r, h=2.1):
    """A drop: round below, point h x r above the centre."""
    return curve((x, y + h * r), (x + 0.25 * r, y + 1.35 * r, x + r, y + 0.75 * r, x + r, y), (x + r, y - 0.55 * r, x + 0.55 * r, y - r, x, y - r),
                 (x - 0.55 * r, y - r, x - r, y - 0.55 * r, x - r, y), (x - r, y + 0.75 * r, x - 0.25 * r, y + 1.35 * r, x, y + h * r))


def filled(a):
    """The region with its holes closed."""
    out = Area()
    for ops in a.contours():
        p = pathops.Path(); q = p.getPen(); q.moveTo(ops[0][1])
        for o in ops[1:]:
            (q.lineTo if o[0] == "L" else q.qCurveTo)(*o[1:])
        q.closePath(); out = out + Area(pathops.simplify(p, clockwise=True))
    return out


# ---------------------------------------------------------------- finished layers
STILL, LINES = "still", "lines"               # how a layer follows the weight: not at all, or with thinner and thicker lines. A number: the width of its rim


def layers(parts, signs=False):
    """(area, colour name or None for the text colour, how it follows the weight), back to front.
    signs: coloured and white lines follow the weight too, as in ♀ on its plate and in 🀇."""
    out = []; last = None; edges = [p[1].box for p, q in zip(parts, parts[1:]) if p[0] == q[0] == "on" and len(q) > 3 and q[3]]      # the dark edge of a bit()
    for i, p in enumerate(parts):
        if p[0] == "text":
            out.append((p[1], None, LINES))
        elif len(p) > 3 and p[0] == "on" and not p[3]:
            out.append((p[1], p[2], STILL))
        elif len(p) > 3 and p[0] == "on":            # the colour of a bit(): the rim as it is now, after any scaling
            out.append((p[1], p[2], max(1, p[1].box[0] - parts[i - 1][1].box[0]) if p[1].contours() else STILL))
        elif p[0] == "on":
            out.append((p[1], p[2], LINES if (signs or p[2] in ("ink", "dark")) and p[1].box not in edges else last or STILL))
        else:
            fill = p[1].shrink(p[3]); out += [(p[1], rim_of(p[2]), STILL), (fill, p[2], p[3])]
            last = (fill, p[3]) if fill.contours() else None      # a detail that ends at this rim, such as the stripe of a flag, moves with it
    return [x for x in out if x[0].contours()]


def one_colour(parts):
    """The same picture in one colour: rims, dark details and coloured details are solid, the inside of a body is open.
    Light details are cut out, unless there is nothing else to see."""
    out = Area()
    dark = lambda p: p[0] == "text" or p[2] not in LIGHT if p[0] != "body" else p[2] in ("ink", "dark")
    only_light = not any(dark(p) for p in parts)                      # white signs on a coloured plate: then they are what to show
    for p in parts:
        if dark(p) or (only_light and p[0] == "on"):
            out = out + p[1]
        elif p[0] == "on":
            out = out - p[1]
        else:
            out = (out + p[1]) - p[1].shrink(p[3])
    return out
