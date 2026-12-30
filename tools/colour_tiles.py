"""Arbux Colour: mahjong tiles (U+1F000-1F02B), dominoes (U+1F030-1F093) and Chinese chess (U+1FA60-1FA6D). Only 🀄 is an emoji.

The drawings are those of Arbux Sans (LAYERS, tools/more_tiles.py) on a white tile as tall as the playing cards. The bamboo and character
tiles keep the colours named there. The circles have the colours of a real set, and domino pips have one colour for each number.
"""
import more_xiangqi
from colour_activities import card
from colour_cards import FIT, TALL
from colour_kit import box, body, disc, e, on, rect, sized, still
from more_tiles import DL, DS, LAYERS, PIPS, _COINS, _a, coin

# ================================================================ mahjong
COINS = {2: "green blue", 3: "blue red green", 4: "green blue blue green", 5: "blue green green blue red", 6: "green red red green red red",
         7: "green green green red red red red", 8: "blue " * 8, 9: "green red blue " * 3}                  # in the order of _COINS


def mahjong(uv):
    n = uv - 0x1F018
    parts = [(coin(*c), role) for c, role in zip(_COINS[n], COINS[n].split())] if n in _COINS else [(a, role) for role, a in LAYERS[uv]()[1:]]
    return sized([card(), *(on(a.scale(FIT), role) for a, role in parts)], TALL)


for _uv in range(0x1F000, 0x1F02C):
    e(chr(_uv), lambda uv=_uv: mahjong(uv))

# ================================================================ dominoes
K = 630 / DL                                  # as tall as card()
PIP = {1: "red", 2: "green", 3: "blue", 4: "brown", 5: "purple", 6: "ink"}


def blank():
    return body(box(-DS * K / 2, -315, DS * K / 2, 315, 44), "white")


def half(s, n):
    """The pips of the upper (s = 1) or lower half (s = -1)."""
    return [disc((x * _a), s * DL / 4 - s * 6 + y * _a, 40).scale(K) for x, y in PIPS[n]]


def domino(top, bottom, deg):
    parts = [blank(), on(rect(-DS / 2 + 70, -14, DS / 2 - 70, 14).scale(K), "ink")]
    parts += [still(p, PIP[n]) for s, n in ((1, top), (-1, bottom)) for p in half(s, n)]
    return sized([(p[0], p[1].rot(deg), *p[2:]) for p in parts], TALL)


def back(deg):
    return sized([(p[0], p[1].rot(deg), *p[2:]) for p in (blank(), on(LAYERS[0x1F062]()[1][1].scale(K), "blue"))], TALL)


for _first, _deg in ((0x1F030, 90), (0x1F062, 0)):
    e(chr(_first), lambda deg=_deg: back(deg))
    for _i in range(49):
        e(chr(_first + 1 + _i), lambda i=_i, deg=_deg: domino(i // 7, i % 7, deg))

# ================================================================ Chinese chess: light pieces with red signs, dark pieces with light signs
def piece(uv):
    _, sign = more_xiangqi.layers(uv)[1]; dark = more_xiangqi.black(uv); k = 320 / more_xiangqi.SIZE
    return [body(disc(0, 0, 320), "dark" if dark else "cream"), on(sign.scale(k), "white" if dark else "red")]


for _uv in more_xiangqi.PIECES:
    e(chr(_uv), lambda uv=_uv: piece(uv))
