"""Arbux Colour, signs that Arbux Sans already has: the approved drawing, coloured. Its outline is the one-colour version."""
from build_colour import sans, sans_area
from colour_kit import (EMOJI, Area, above, at, below, body, box, disc, filled, join, left, line, on, rect, right, text)

SIGNS = {}


def sign(chars, fn):
    for c in chars.replace(" ", ""):
        SIGNS[c] = fn


def mid(a):
    x0, y0, x1, y1 = a.box
    return (x0 + x1) / 2, (y0 + y1) / 2


def cut(a, y=None, x=None):
    """The part of a above y or right of x, both given from 0 to 1."""
    x0, y0, x1, y1 = a.box
    return a & (above(y0 + (y1 - y0) * y) if y is not None else right(x0 + (x1 - x0) * x))


# ---------------------------------------------------------------- ways to colour a drawing
solid = lambda c, rim=36: lambda a: [body(a, c, rim)]                                  # a solid shape, holes stay open
flat = lambda c: lambda a: [on(a, c)]                                                  # thin lines, in a colour that shows on light and dark
cutout = lambda c, inner="white", rim=36: lambda a: [body(filled(a), c, rim), on(filled(a) - a, inner)]          # holes get a colour
drawn = lambda c, w=60, d="ink": lambda a: [body(filled(a), c, w), on(a & filled(a).shrink(w + 6), d)]            # an outlined drawing
fill = lambda c: lambda a: [on(filled(a).shrink(22), c), text(a)]                      # the same, details in the text colour
plain = lambda a: [text(a)]


def badge(c, sign_="white", size=430):
    def f(a):
        x0, y0, x1, y1 = a.box; k = min(size / (x1 - x0), size / (y1 - y0), 1.5); x, y = mid(a)
        return BADGE_AT, [body(box(-320, -320, 320, 320, 110), c), on(a.move(-x, -y).scale(k), sign_)]
    return f


BADGE_AT = "badge"


def part_of(area, c, rim=26):
    """A drawing in the text colour with one area of it coloured."""
    def f(a):
        return [text(a), on(area(a).shrink(rim), c)]
    return f


def inside_of(a):
    return filled(a) - a


# ---------------------------------------------------------------- which way for which sign
sign("♥❤❣♦⭕", solid("red")); sign("❌", solid("red")); sign("♠♣♟", solid("dark")); sign("✔☘", solid("green")); sign("✅", lambda a: [body(filled(a), "green", 36)]); sign("♻", solid("green", 26))
sign("★⚡✨", solid("yellow")); sign("☄", solid("orange", 24)); sign("⛩", solid("red", 22)); sign("⛺", solid("orange", 30)); sign("✈", solid("blue", 26))
sign("⚙", solid("grey")); sign("⛔", cutout("red")); sign("⛑☎", cutout("red", rim=26)); sign("⛽", cutout("red", rim=26)); sign("⛰", cutout("grey", rim=30))
sign("☺☹", drawn("yellow", 58)); sign("⚽⚾", drawn("white", 50)); sign("⚠", drawn("yellow", 72)); sign("⌨", drawn("pale", 62)); sign("⛄☃", drawn("white", 50))
sign("⭐", fill("yellow")); sign("☁", fill("blue")); sign("✉", fill("orange")); sign("⚰", fill("brown")); sign("⚱", fill("orange"))
sign("⌛⏳", fill("sky")); sign("❔❕", fill("pale")); sign("⌚", fill("blue")); sign("⚗", fill("teal"))
sign("⚓❄", flat("blue")); sign("⛓", flat("grey")); sign("⚖", flat("orange")); sign("⚜", flat("orange")); sign("♨✂", flat("red")); sign("➰➿", flat("purple"))
sign("‼⁉❓❗", flat("red")); sign("➕➖➗✖🟰", flat("blue")); sign("⛲", flat("blue")); sign("©®™", plain); sign("✓", flat("green")); sign("✗", flat("red")); sign("✘", solid("red"))
sign("⬆↗➡↘⬇↙⬅↖↕↔↩↪⤴⤵ ▶⏩⏭⏯◀⏪⏮⏫⏬⏸⏹⏺⏏ ♿ℹ", badge("blue")); sign("⚛✡☸✝☦☪☮☯ ♈♉♊♋♌♍♎♏♐♑♒♓⛎ ♀♂⚧", badge("purple"))
sign("♾", badge("blue", size=520)); sign("⚕", badge("teal", size=500)); sign("✳❇", badge("green")); sign("✴", badge("orange")); sign("☢☣", badge("yellow", "ink", 500))
sign("🅰🆎🅱🅾", cutout("red")); sign("🅿", cutout("blue")); sign("❎", cutout("green"))
for _c, _n in (("🆑", "red"), ("🆒🆕🆙Ⓜ☑", "blue"), ("🆓🆗", "green"), ("🆔", "purple"), ("🆖", "wine"), ("🆘", "red"), ("🆚", "orange")):
    sign(_c, drawn(_n, 50, "white"))
sign("⚫⬛◼◾", solid("ink", 40)); sign("▪", solid("ink", 26)); sign("⚪⬜◻", fill("white")); sign("◽▫", fill("white"))
sign("☀", lambda a: (lambda x, y: [text(a - disc(x, y, 190)), body(disc(x, y, 165), "yellow")])(*mid(a)))
sign("☂☔", part_of(lambda a: cut(a, y=0.56 if a.box[3] < 720 else 0.5), "purple"))
sign("☕", part_of(lambda a: (lambda x0, y0, x1, y1: a & rect(x0, y0 + 75, x1 - 150, y0 + (y1 - y0) * 0.6))(*a.box), "brown"))
sign("⛱", part_of(lambda a: cut(a, y=0.42), "orange")); sign("⛳", part_of(lambda a: cut(a, y=0.5) & right(mid(a)[0] - 20), "red", 18))
sign("⛵", part_of(lambda a: cut(a, y=0.3), "red")); sign("⛪", lambda a: [body(filled(a), "tan", 30), on(inside_of(a), "ink")])
sign("⛸", part_of(lambda a: cut(a, y=0.25), "blue")); sign("⚑", lambda a: [on(filled(a).shrink(20), "red"), text(a)])
sign("⏰", lambda a: [on(disc(mid(a)[0], a.box[1] + 300, 270), "red"), text(a)]); sign("⏱⏲", lambda a: [on(disc(mid(a)[0], a.box[1] + (a.box[2] - a.box[0]) / 2, (a.box[2] - a.box[0]) / 2 - 25), "blue"), text(a)])
sign("⛴", lambda a: [body(filled(a), "blue", 26), on(inside_of(a), "white")]); sign("☠", lambda a: [body(filled(a), "white", 24), on(inside_of(a), "ink")])


# ---------------------------------------------------------------- coloured circles and squares keep their hatching, for readers who can't tell the colours
HATCH = [("🟥", "red"), ("🟧", "orange"), ("🟨", "yellow"), ("🟩", "green"), ("🟦", "blue"), ("🟪", "purple"), ("🟫", "brown"),
         ("🟠", "orange"), ("🟡", "yellow"), ("🟢", "green"), ("🟣", "purple"), ("🟤", "brown")]
for _c, _n in HATCH:
    sign(_c, drawn(_n, 48))


def load():
    found = sans()

    def make(c, fn):
        def f():
            a, adv = sans_area(ord(c), found); parts = fn(a)
            if parts[0] == BADGE_AT:                         # a badge is as wide as the other emoji
                from colour_kit import ADVANCE, MID, moved
                return dict(parts=moved(parts[1], ADVANCE / 2, MID), plain=a.move(ADVANCE / 2 - mid(a)[0]), advance=max(ADVANCE, adv))
            return dict(parts=parts, plain=a, advance=adv)
        return f

    def ball(square, colour):                                # 🔴 and 🔵: the disc of 🟢 with the hatching of the square
        def f():
            d, adv = sans_area(ord("🟢"), found); d = filled(d); h, _ = sans_area(ord(square), found)
            (x, y), (u, v) = mid(d), mid(h); h = h.move(x - u, y - v) & d.shrink(54)
            return dict(parts=[body(d, colour, 48), on(h, "ink")], plain=(d - d.shrink(48)) + h, advance=adv)
        return f

    for c, fn in SIGNS.items():
        if ord(c) in found:
            EMOJI[c] = make(c, fn)
    EMOJI["🔴"] = ball("🟥", "red"); EMOJI["🔵"] = ball("🟦", "blue")
