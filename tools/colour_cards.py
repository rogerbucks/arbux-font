"""Arbux Colour: the playing cards (U+1F0A0-1F0F5). They are not emoji, apart from the joker 🃏 in colour_activities.py.

The drawings are those of Arbux Sans (LAYERS, tools/more_cards.py) on the white card that 🃏 has: hearts and diamonds in red, spades
and clubs in dark ink, tarot trumps with a gold star. The red and the white joker are 🃏 with another cap.
"""
import more_cards as mc
from colour_activities import card
from colour_kit import EMOJI, bit, e, on, recolour, sized
from more_tiles import LAYERS

TALL = 1.18                                   # as high as a capital, so that the ranks read in a line of text; 🃏 has the same size
FIT = 0.74                                    # from the card of Arbux Sans to card()
FACE = 0.80                                   # the same for a rank and its suit: the rim is thinner here


def coloured(uv):
    role, a = LAYERS[uv]()[1]
    return sized([card(), on(a.scale(FACE), role)], TALL)


for _suit in (0x1F0A0, 0x1F0B0, 0x1F0C0, 0x1F0D0):
    for _i in range(1, 15):
        e(chr(_suit + _i), lambda uv=_suit + _i: coloured(uv))

gold = lambda h, y: bit(mc.centred(mc.star(), h, y).scale(FIT), "yellow", 26)
e("\U0001F0A0", lambda: sized([card(), on(mc.back().scale(FIT), "blue")], TALL))
e("\U0001F0E0", lambda: sized([card(), gold(440, 0)], TALL))
for _n in range(1, 22):
    e(chr(0x1F0E0 + _n), lambda n=_n: sized([card(), on(mc.rank(str(n)).scale(FACE), "ink"), gold(245, mc.DOWN * FACE / FIT)], TALL))


def joker(**to):
    """🃏 with other colours. The edges on its white card are dark ink, so that a white cap shows on a dark page too."""
    face, *rest = recolour(EMOJI["🃏"](), **to)
    return [face, *(bit(p[1], p[2], 30) if p[0] == "body" else p for p in rest)]


e("\U0001F0BF", lambda: joker(blue="wine", purple="wine")); e("\U0001F0DF", lambda: joker(red="white", blue="pale", purple="grey"))
