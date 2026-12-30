"""Game tiles: mahjong (U+1F000-1F02B) and dominoes (U+1F030-1F093), Unicode coverage batch 4.

Solid shapes whose lines follow the weight (weights.py), upright in the italics too. Each tile is a list of layers (role, area): the glyph is
the layers put together, and LAYERS keeps them apart so that a colour version can paint each role differently.
The Chinese characters are drawn here as lines on a grid from 0 to 100.
Imported in glyphs.py after more_alchemy.py.
"""
import math
from accents import name_of
from more_alphabets import flow
from more_grid import UPRIGHT
from more_shapes import around, dia, dsc, shape, union
from skeleton import S
from solid import PACKED, Area, disc, ink, rect, ringed, soft

LAYERS = {}                          # code point -> function returning [(role, Area), ...], drawn round (0, 0)


def tile(uv, layers, y=None):
    """layers: a function returning the tile's layers. Roles: edge, ink, red, green, blue."""
    LAYERS[uv] = layers
    shape(uv, lambda: union(a for _, a in layers()), y, look=PACKED, frame=True)
    UPRIGHT.add(name_of(uv))


def block(w, h, r=62, line=40):
    """The rim of a tile w wide and h high, with rounded corners."""
    x, y = w / 2, h / 2
    return soft([(-x, -y), (-x, y), (x, y), (x, -y)], r).outline(line)


# ================================================================ Chinese characters: a list is a line with corners, a tuple a curve
HAN = {
    "東": ([(6, 86), (94, 86)], [(20, 70), (80, 70), (80, 38), (20, 38), (20, 70)], [(20, 54), (80, 54)], [(50, 102), (50, -2)], ((50, 38), (34, 18), (4, 4)), ((50, 38), (66, 18), (96, 4))),
    "南": ([(6, 88), (94, 88)], [(50, 102), (50, 72)], [(12, -2), (12, 72), (88, 72), (88, 4), (76, -2)], [(36, 66), (42, 52)], [(64, 66), (58, 52)], [(28, 46), (72, 46)], [(26, 27), (74, 27)], [(50, 46), (50, 2)]),
    "西": ([(4, 94), (96, 94)], [(12, 68), (88, 68), (88, 2), (12, 2), (12, 68)], ((38, 94), (37, 52), (24, 32)), [(62, 94), (62, 36), (76, 36)]),
    "北": ([(36, 100), (36, -2)], [(6, 64), (36, 64)], [(4, 12), (36, 26)], [(64, 100), (64, 10), (70, 2), (92, 2), (96, 20)], [(94, 76), (64, 56)]),
    "中": ([(10, 76), (90, 76), (90, 34), (10, 34), (10, 76)], [(50, 102), (50, -2)]),
    "發": ([(12, 96), (40, 96)], ((40, 96), (28, 72), (2, 56)), [(12, 82), (24, 72)], ((58, 100), (72, 74), (98, 56)), [(86, 98), (72, 86)], [(98, 84), (80, 72)],
          [(10, 50), (42, 50), (42, 34), (12, 34), (10, 17), (42, 17), (40, -2), (28, -2)], ((62, 54), (61, 40), (52, 32)), [(62, 54), (82, 54), (82, 36), (96, 36)], [(56, 21), (88, 21)], ((88, 21), (74, 6), (54, -4)), ((62, 21), (76, 6), (98, -4))),
    "萬": ([(2, 91), (98, 91)], [(32, 102), (32, 80)], [(68, 102), (68, 80)], [(22, 72), (78, 72), (78, 42), (22, 42), (22, 72)], [(22, 57), (78, 57)], [(50, 72), (50, 10)], [(8, -2), (8, 27), (92, 27), (92, 2), (82, -2)], [(30, 9), (66, 13)], [(62, 20), (72, 6)]),
    "一": ([(4, 50), (96, 50)],), "二": ([(18, 78), (82, 78)], [(4, 18), (96, 18)]), "三": ([(12, 88), (88, 88)], [(20, 50), (80, 50)], [(4, 10), (96, 10)]),
    "四": ([(6, 90), (94, 90), (94, 6), (6, 6), (6, 90)], ((38, 90), (36, 54), (22, 34)), [(62, 90), (62, 42), (78, 42)]),
    "五": ([(10, 94), (90, 94)], [(48, 94), (36, 6)], [(18, 54), (76, 54), (72, 6)], [(2, 6), (98, 6)]), "六": ([(50, 102), (50, 68)], [(4, 68), (96, 68)], [(36, 44), (10, 0)], [(64, 44), (90, 0)]),
    "七": ([(4, 50), (96, 68)], [(44, 100), (44, 14), (54, 4), (86, 4), (92, 24)]), "八": ((((40, 86), (34, 40), (4, 2))), ((58, 94), (68, 42), (96, 2))),
    "九": (((42, 100), (38, 42), (6, 0)), [(10, 68), (72, 68), (68, 14), (76, 4), (92, 6), (96, 26)]),
    "梅": ([(0, 74), (42, 74)], [(22, 102), (22, -2)], [(22, 68), (2, 30)], [(22, 62), (40, 42)], [(58, 102), (46, 78)], [(53, 90), (98, 90)], [(58, 70), (92, 70), (86, -2), (72, -2)], [(58, 70), (51, 19), (98, 19)], [(44, 45), (100, 45)]),
    "蘭": ([(2, 92), (98, 92)], [(32, 102), (32, 82)], [(68, 102), (68, 82)], [(6, -2), (6, 72), (40, 72), (40, 52), (6, 52)], [(94, -2), (94, 72), (60, 72), (60, 52), (94, 52)], [(26, 38), (74, 38)], [(50, 46), (50, -2)], [(32, 26), (68, 26)], [(44, 18), (28, 2)], [(56, 18), (72, 2)]),
    "竹": ([(22, 102), (4, 66)], [(14, 82), (46, 82)], [(28, 82), (28, -2)], [(68, 102), (52, 66)], [(61, 82), (96, 82)], [(78, 82), (78, 4), (66, -2)]),
    "菊": ([(2, 92), (98, 92)], [(32, 102), (32, 82)], [(68, 102), (68, 82)], [(26, 78), (4, 46)], [(18, 66), (94, 66), (90, 2), (76, -2)], [(18, 33), (76, 33)], [(47, 56), (47, -2)], [(28, 53), (35, 43)], [(66, 53), (59, 43)], [(43, 30), (20, 6)], [(51, 30), (74, 8)]),
    "春": ([(16, 90), (84, 90)], [(20, 75), (80, 75)], [(2, 60), (98, 60)], ((50, 102), (42, 62), (2, 30)), ((60, 60), (74, 44), (98, 32)), [(28, 40), (72, 40), (72, -2), (28, -2), (28, 40)], [(28, 19), (72, 19)]),
    "夏": ([(4, 98), (96, 98)], [(46, 98), (40, 84)], [(22, 82), (78, 82), (78, 40), (22, 40), (22, 82)], [(22, 68), (78, 68)], [(22, 54), (78, 54)], ((40, 40), (28, 24), (6, 14)), [(33, 28), (74, 28)], ((74, 28), (54, 8), (12, -4)), ((38, 24), (62, 5), (98, -4))),
    "秋": ([(40, 100), (8, 91)], [(0, 69), (48, 69)], [(24, 94), (24, -2)], [(24, 66), (2, 28)], [(24, 60), (44, 40)], [(55, 76), (50, 52)], [(96, 78), (85, 56)], ((73, 100), (70, 42), (46, 0)), ((73, 42), (82, 16), (100, 0))),
    "冬": (((42, 102), (30, 80), (6, 62)), [(36, 90), (76, 90)], ((76, 90), (54, 58), (4, 38)), ((32, 78), (60, 52), (98, 38)), [(40, 32), (62, 22)], [(30, 12), (64, -4)]),
    "百": ([(4, 98), (96, 98)], [(50, 98), (44, 76)], [(18, 74), (82, 74), (82, 0), (18, 0), (18, 74)], [(18, 37), (82, 37)]),
    "搭": ([(0, 72), (38, 72)], [(20, 102), (20, 4), (8, 0)], [(0, 34), (38, 48)], [(44, 88), (100, 88)], [(60, 100), (60, 78)], [(84, 100), (84, 78)], [(72, 74), (44, 48)], [(72, 74), (100, 48)], [(60, 44), (84, 44)], [(54, 28), (90, 28), (90, -2), (54, -2), (54, 28)]),
}


def han(ch, w, h, cx=0, cy=0, line=34):
    """A Chinese character in a box w wide and h high, centred on (cx, cy)."""
    at = lambda q: (cx + (q[0] - 50) * (w - line) / 100, cy + (q[1] - 50) * (h - line) / 100)
    out = []
    for part in HAN[ch]:
        pts = [at(q) for q in part]
        if isinstance(part, tuple):
            out.append(flow(pts, 1))
        else:
            s = S(*pts[0])
            for q in pts[1:]:
                s.L(*q)
            out.append(s)
    return union(ink([s], line) for s in out)


# ================================================================ mahjong
MW, MH = 580, 800
_rim = lambda: ("edge", block(MW, MH))


def face(uv, *layers):
    tile(uv, lambda: [_rim(), *((role, fn()) for role, fn in layers)])


for _uv, _ch, _role in ((0x1F000, "東", "ink"), (0x1F001, "南", "ink"), (0x1F002, "西", "ink"), (0x1F003, "北", "ink"), (0x1F004, "中", "red"), (0x1F005, "發", "green")):
    face(_uv, (_role, lambda c=_ch: han(c, 400, 500, line=46 if c != "發" else 38)))
face(0x1F006, ("blue", lambda: block(400, 620, 40, 36)))
for _i, _ch in enumerate("一二三四五六七八九"):
    face(0x1F007 + _i, ("blue", lambda c=_ch: han(c, 340, 230, 0, 185, 38)), ("red", lambda: han("萬", 390, 330, 0, -145, 32)))


def stick(x, y, h=200):
    """A bamboo stick with its knots."""
    r = 30
    return rect(x - r + 6, y - h / 2 + 10, x + r - 6, y + h / 2 - 10) + union(rect(x - r - 6, y + k * (h / 2 - 11) - 11, x + r + 6, y + k * (h / 2 - 11) + 11).shrink(6).grow(6) for k in (-1, 0, 1))


def slanted(x, y, h, deg):
    return stick(0, 0, h).rot(deg).move(x, y)


def bird():
    """The sparrow that stands for one bamboo."""
    body = disc(-10, -30, 150, 105).rot(28) + disc(105, 130, 78)
    beak = soft([(165, 160), (235, 128), (165, 100)], 6)
    tail = union(ink([S(-110, -100).L(x, y)], 40) for x, y in ((-200, -290), (-130, -310), (-60, -300)))
    wing = ink([S(-120, 20).C(-60, -60, 20, -70, 80, -20)], 26) + ink([S(-70, 50).C(-30, 0, 20, -5, 60, 25)], 26)
    legs = ink([S(20, -110).L(30, -270).L(100, -270)], 30)
    crest = ink([S(70, 190).C(60, 230, 30, 250, 0, 250)], 28) + ink([S(100, 200).C(100, 245, 80, 275, 50, 285)], 28)
    return body + beak + tail + legs + crest - wing - disc(122, 148, 17)


_cols = lambda n, step=135: [(i - (n - 1) / 2) * step for i in range(n)]
_rows = {2: ((1, 165), (1, -165)), 3: ((1, 165), (2, -165)), 4: ((2, 165), (2, -165)), 6: ((3, 165), (3, -165)), 7: ((1, 235), (3, 0), (3, -235)), 9: ((3, 235), (3, 0), (3, -235))}
face(0x1F010, ("green", bird))
for _n, _r in _rows.items():
    face(0x1F00F + _n, ("green", lambda r=_r: union(stick(x, y, 270 if len(r) == 2 else 205) for n, y in r for x in _cols(n))))
face(0x1F014, ("green", lambda: union(stick(x, y, 270) for x in (-145, 145) for y in (165, -165))), ("red", lambda: stick(0, 0, 270)))
face(0x1F017, ("green", lambda: union(stick(x, y, 270) for x in (-165, 165) for y in (165, -165)) + union(slanted(x, y, 215, d) for x, y, d in ((-55, 165, -24), (55, 165, 24), (-55, -165, 24), (55, -165, -24)))))


def coin(x, y, r):
    """One of the rings on a circles tile."""
    w = max(22, r * 0.26)
    return ringed(x, y, r - w / 2, w) + disc(x, y, max(16, r * 0.30))


def big_coin():
    return ringed(0, 0, 190, 36) + ringed(0, 0, 118, 30) + around(dia(48, 0.55).move(0, 0).rot(90).move(48, 0), 4, 45).scale(0.75) + dsc(16)


_COINS = {
    2: [(0, 165, 105), (0, -165, 105)], 3: [(-140, 225, 82), (0, 0, 82), (140, -225, 82)], 4: [(x, y, 92) for x in (-110, 110) for y in (165, -165)],
    5: [(x, y, 80) for x in (-135, 135) for y in (220, -220)] + [(0, 0, 80)], 6: [(x, y, 84) for x in (-108, 108) for y in (232, -10, -232)],
    7: [(-150, 270, 60), (0, 205, 60), (150, 140, 60)] + [(x, y, 74) for x in (-95, 95) for y in (-60, -245)], 8: [(x, y, 72) for x in (-100, 100) for y in (264, 88, -88, -264)],
    9: [(x, y, 66) for x in (-155, 0, 155) for y in (230, 0, -230)]}
face(0x1F019, ("blue", big_coin))
for _n, _c in _COINS.items():
    face(0x1F018 + _n, ("blue", lambda c=_c: union(coin(*q) for q in c)))
for _uv, _ch, _role in zip(range(0x1F022, 0x1F02A), "梅蘭竹菊春夏秋冬", ("red", "red", "green", "red", "green", "red", "ink", "blue")):
    face(_uv, (_role, lambda c=_ch: han(c, 400, 480, line=38 if c != "蘭" else 34)))
face(0x1F02A, ("red", lambda: han("百", 330, 270, 0, 160, 36) + han("搭", 370, 300, 0, -165, 32)))
_lattice = lambda w, h: union(ink([S(x - 900, -900).L(x + 900, 900)], 34) + ink([S(x - 900, 900).L(x + 900, -900)], 34) for x in range(-1200, 1201, 150)) & soft([(-w, -h), (-w, h), (w, h), (w, -h)], 20)
tile(0x1F02B, lambda: [_rim(), ("green", _lattice(MW / 2 - 70, MH / 2 - 70))])

# ================================================================ dominoes
DL, DS = 800, 416                          # long and short side
_a = 104                                   # from one pip to the next
PIPS = {0: [], 1: [(0, 0)], 2: [(-1, 1), (1, -1)], 3: [(-1, 1), (0, 0), (1, -1)], 4: [(x, y) for x in (-1, 1) for y in (-1, 1)], 5: [(x, y) for x in (-1, 1) for y in (-1, 1)] + [(0, 0)],
        6: [(x, y) for x in (-1, 1) for y in (-1, 0, 1)]}


def domino(top, bottom):
    """An upright domino: its rim, the line across the middle and the pips."""
    pips = [disc(x * _a, s * DL / 4 - s * 6 + y * _a, 37) for s, n in ((1, top), (-1, bottom)) for x, y in PIPS[n]]
    return [("edge", block(DS, DL, 56, 36) + rect(-DS / 2 + 84, -14, DS / 2 - 84, 14)), *([("ink", union(pips))] if pips else [])]


def lying(layers):
    """The same tile on its side: the top half goes to the left."""
    return [(role, a.rot(90)) for role, a in layers]


_back = lambda: [("edge", block(DS, DL, 56, 36)), ("ink", _lattice(DS / 2 - 66, DL / 2 - 66))]
tile(0x1F030, lambda: lying(_back())); tile(0x1F062, _back)
for _i in range(49):
    tile(0x1F031 + _i, lambda i=_i: lying(domino(i // 7, i % 7))); tile(0x1F063 + _i, lambda i=_i: domino(i // 7, i % 7))
