"""Playing cards (U+1F0A0-1F0F5), Unicode coverage batch 5: four suits with a knight, three jokers, the back and the tarot trumps.

Drawn like the game tiles in more_tiles.py: solid shapes, one outline for every weight, upright in the italics too, and LAYERS
keeps the parts apart for a colour version. A card shows its rank above its suit, both as large as the card allows, instead
of rows of pips or portraits, which close up at the size of text.
Imported in glyphs.py after more_music.py.
"""
from more_enclosed import DIGITS, line
from more_music import reference
from more_tiles import block, tile
from more_shapes import star as five, union
from skeleton import S
from solid import disc, ink, inside, rect, soft

CW, CH = 580, 800
RANK, STROKE = 280, 46                   # how high a rank is, and its stroke: thin enough to leave the 4 a hole (Roger, 2026-12-30)
UP, DOWN = 153, -174                     # the middle of the rank and of the suit: about 67 clear of the rim, above and below, and as much between them
SUIT, STAR = 238, 227                    # how high a suit is, and the star of a trump
RANKS = ["A", *map(str, range(2, 11)), "J", "C", "Q", "K"]          # C: the knight (cavalier)
_rim = lambda: ("edge", block(CW, CH))


def rank(text):
    """A number or a letter for the upper half of a card."""
    R = reference(); k = RANK / R.cap; two = len(text) > 1
    return ink(line(R, [DIGITS[int(c)] if c.isdigit() else c for c in text], k, 72 if two else 0, 0, 0, sx=k * (1 if two else 1.08)), STROKE).move(0, UP)     # one alone has room to be wider


def centred(a, h, y):
    """A shape h high, with its middle at (0, y)."""
    x0, y0, x1, y1 = a.box
    return a.move(-(x0 + x1) / 2, -(y0 + y1) / 2).scale(h / (y1 - y0)).move(0, y)


def star():
    """★ with even points, like the sign itself."""
    return five(5, 270, 0.44).grow(28)


def heart():
    return inside(S(0, -150).C(-60, -80, -160, -30, -160, 62).C(-160, 172, -34, 178, 0, 88).C(34, 178, 160, 172, 160, 62).C(160, -30, 60, -80, 0, -150))


def foot():
    """The foot of a spade or a club."""
    return inside(S(-14, 20).C(-14, -80, -30, -130, -78, -160).L(78, -160).C(30, -130, 14, -80, 14, 20).L(-14, 20))


SPADE = lambda: heart().flip().move(0, 26) + foot()
DIAMOND = lambda: inside(S(0, 170).C(40, 95, 80, 45, 130, 0).C(80, -45, 40, -95, 0, -170).C(-40, -95, -80, -45, -130, 0).C(-80, 45, -40, 95, 0, 170))
CLUB = lambda: union(disc(x, y, 76) for x, y in ((0, 84), (-86, -34), (86, -34))) + disc(0, 0, 40) + foot()
SUITS = ((0x1F0A0, SPADE, "ink"), (0x1F0B0, heart, "red"), (0x1F0C0, DIAMOND, "red"), (0x1F0D0, CLUB, "ink"))
for _first, _suit, _role in SUITS:
    for _i, _r in enumerate(RANKS):
        tile(_first + 1 + _i, lambda r=_r, s=_suit, c=_role: [_rim(), (c, rank(r) + centred(s(), SUIT, DOWN))])


# ================================================================ jokers: a fool's cap, its three points hanging down with bells
def cap():
    """The cap without its bells and its band."""
    left = [(-130, 40, -130, 20, -152, 62), (-168, 60, -186, 34, -200, -6), (-240, 110, -196, 196, -130, 196), (-76, 196, -46, 110, -40, 34), (-32, 120, -16, 200, 0, 262)]
    p = S(-118, -130)
    for q in left:
        p.C(*q)
    half = inside(p.L(0, -130).L(-118, -130))
    return half + half.mirror()


def joker(fill):
    band = rect(-130, -232, 130, -176).shrink(8).grow(14)
    return centred(cap_fill(fill) + band + union(disc(x, y, 38) for x, y in ((-204, -30), (0, 290), (204, -30))), 500, 0)


def cap_fill(fill):
    """solid: black; empty: white; lines: red, the upright lines that heralds use for it."""
    if fill == "solid":
        return cap()
    rim = cap().outline(34)
    return rim if fill == "empty" else rim + (cap() & union(rect(x - 15, -260, x + 15, 320) for x in (-120, -60, 0, 60, 120)))


for _uv, _fill, _role in ((0x1F0BF, "lines", "red"), (0x1F0CF, "solid", "ink"), (0x1F0DF, "empty", "ink")):
    tile(_uv, lambda f=_fill, c=_role: [_rim(), (c, joker(f))])


# ================================================================ the back, and the tarot trumps: a number above a star
def back():
    """A panel of diamonds, unlike the crossed lines on the back of a mahjong tile."""
    w, h = CW / 2 - 76, CH / 2 - 76
    lines = union(ink([S(x - 900, -900 * s).L(x + 900, 900 * s)], 30) for x in range(-1200, 1201, 142) for s in (1, -1))
    return soft([(-w, -h), (-w, h), (w, h), (w, -h)], 24) - lines


tile(0x1F0A0, lambda: [_rim(), ("blue", back())])
tile(0x1F0E0, lambda: [_rim(), ("ink", centred(star(), 400, 0))])           # the fool is the star alone
for _n in range(1, 22):
    tile(0x1F0E0 + _n, lambda n=_n: [_rim(), ("ink", rank(str(n)) + centred(star(), STAR, DOWN))])
