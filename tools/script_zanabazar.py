"""Arbux Zanabazar Square: original drawings for the script the monk Zanabazar made in Mongolia around 1700 for Mongolian, Tibetan and Sanskrit. A preview until native readers approve it.

Square letters that fill one box. Drawn with tools/alphabet.py. What every character must look like: docs/scripts/zanabazar.txt.
"""
from alphabet import alphabet, table

SCRIPT = dict(tag="zanb", lang="mn-Zanb", name="Zanabazar Square")
FORMS, NOTES = table("""
11A00 / G W .85 M .06 .94 L .06 .06 L .50 .06 L .50 .94 L .94 .94 L .94 .06 L 1.38 .06 L 1.38 .94 / the letter a, which carries the vowels: a square wave of two cups with an arch between them
11A0B / G M .06 .52 L .06 .06 L .50 .06 L .50 .94 M .06 .94 L .94 .94 L .94 .06 / the letter ka: a bar with two legs, in the middle and at the right; the middle one turns left at its foot and up again
11A0C / G M .06 .06 L .06 .94 L .94 .94 L .94 .06 L .50 .06 L .50 .94 / the letter kha: three uprights under a bar; the two at the right are closed at the foot
11A0D / G M .50 .06 L .06 .06 L .06 .94 L .94 .94 L .94 .06 M .50 .94 L .50 .06 / the letter ga: three uprights under a bar; the two at the left are closed at the foot
11A0E / G M .06 .94 L .94 .94 L .94 .06 M .50 .94 L .50 .06 L .06 .06 L .06 .50 L .50 .50 / the letter gha: a bar with two legs, and a small box at the lower left
11A0F / G M .06 .94 L .94 .94 L .94 .50 L .06 .50 L .06 .06 L .94 .06 / the letter nga: like a square digit 2
11A10 / G M .06 .94 L .94 .94 L .94 .06 L .06 .06 M .50 .94 L .50 .06 / the letter ca: a tall box at the right, whose top and foot run on to the left
11A11 / G M .50 .94 L .06 .94 L .06 .06 L .94 .06 L .94 .94 L .50 .94 L .50 .06 / the letter cha: a box with an upright through its middle
11A12 / G M .94 .94 L .06 .94 L .06 .06 L .94 .06 M .06 .50 L .94 .50 / the letter ja: like Latin E
11A13 / G M .06 .94 L .94 .94 L .94 .06 M .94 .50 L .06 .50 L .06 .06 L .51 .06 / the letter nya: a stem at the right with two bars to the left; the lower one turns down and back in at the foot
11A14 / G M .94 .94 L .06 .94 L .06 .06 M .06 .54 L .89 .54 L .58 .06 / the letter tta: like Latin F whose lower arm turns back down on a slant
11A15 / G M .50 .94 L .09 .94 L .91 .06 L .09 .06 L .91 .94 L .50 .94 / the letter ttha: an hourglass
11A16 / G M .94 .94 L .06 .94 L .94 .06 L .06 .06 / the letter dda: like Latin Z turned round
11A17 / G M .94 .62 L .94 .94 L .06 .94 L .94 .06 L .06 .06 / the letter ddha: like Latin Z turned round, whose top bar turns down at the right
11A18 / G M .06 .94 L .94 .94 L .94 .06 L .14 .41 L .94 .75 / the letter nna: a stem at the right with a bar at its top and a triangle that points to the left
11A19 / G M .94 .94 L .06 .94 L .06 .06 M .06 .54 L .94 .54 L .94 .06 / the letter ta: like Latin F whose lower arm turns down at the right
11A1A / G M .50 .94 L .06 .94 L .06 .06 L .94 .06 L .94 .94 L .50 .94 M .06 .50 L .94 .50 / the letter tha: a box with a bar across its middle
11A1B / G M .94 .94 L .06 .94 L .06 .50 L .94 .50 L .94 .06 L .06 .06 / the letter da: like a square Latin S
11A1C / G M .94 .94 L .06 .94 L .06 .06 M .06 .55 L .94 .55 M .72 .55 C .43 .44 .43 .08 .92 .06 / the letter dha: like Latin F with a hook under its lower arm that opens to the right
11A1D / G M .06 .94 L .94 .94 L .94 .06 M .94 .48 L .06 .48 L .06 .06 L .50 .06 L .50 .48 / the letter na: a stem at the right with two bars to the left, and a small box under the lower one
11A1E / G M .06 .94 L .06 .06 L .94 .06 L .94 .94 / the letter pa: a square cup, like Latin U
11A1F / G M .06 .94 L .06 .06 L .94 .06 L .94 .94 L .50 .94 L .50 .06 / the letter pha: three uprights on a foot; the two at the right are closed at the top
11A20 / G M .50 .94 L .06 .94 L .06 .06 L .94 .06 L .94 .94 L .50 .94 / the letter ba: a box
11A21 / G M .50 .94 L .94 .94 L .94 .06 L .08 .06 C .42 .33 .42 .67 .08 .94 L .50 .94 / the letter bha: a box whose left side bends inwards like a bow
11A22 / G M .50 .94 L .06 .94 L .06 .06 L .94 .06 L .94 .94 M .50 .94 L .50 .06 / the letter ma: three uprights on a foot; the two at the left are closed at the top
11A23 / G M .06 .94 L .94 .94 L .94 .06 L .06 .06 M .50 .94 L .50 .06 M .94 .94 L 1.08 1.22 C 1.16 1.18 1.24 1.19 1.33 1.24 / the letter tsa: like ca, with a small flag that rises from its upper right corner
11A24 / G M .50 .94 L .06 .94 L .06 .06 L .94 .06 L .94 .94 L .50 .94 L .50 .06 M .94 .94 L 1.08 1.22 C 1.16 1.18 1.24 1.19 1.33 1.24 / the letter tsha: like cha, with a small flag that rises from its upper right corner
11A25 / G M .94 .94 L .06 .94 L .06 .06 L .94 .06 M .06 .50 L .94 .50 M .89 .94 L 1.04 1.22 C 1.12 1.18 1.19 1.19 1.28 1.24 / the letter dza: like Latin E with a small flag that rises from its upper right end
11A26 / G W .7 M .94 .94 L .06 .94 L .06 .06 L .94 .06 M .06 .50 L .56 .50 M .88 .63 C .75 .75 .56 .68 .56 .50 C .56 .32 .75 .25 .88 .37 M .89 .94 L 1.04 1.22 C 1.12 1.18 1.19 1.19 1.28 1.24 / the letter dzha: like Latin E whose middle arm ends in a small letter C, with a small flag that rises from its upper right end
11A27 / G M .06 .06 L .06 .94 L .94 .94 L .94 .06 L .77 .06 C .32 .06 .32 .52 .77 .52 L .94 .52 / the letter zha: a square arch with a round bowl in it, on the right leg
11A28 / G M .06 .94 L .94 .94 L .94 .06 L .06 .06 M .06 .50 L .94 .50 / the letter za: like Latin E turned round
11A29 / G M .06 .06 L .06 .94 L .94 .94 L .94 .50 L .50 .50 L .50 .06 L .94 .06 / the small letter a: a stem with a bar at its top that runs on into a small square digit 2
11A2A / G M .06 .94 L .06 .06 L .94 .06 L .94 .94 M .50 .94 L .50 .06 / the letter ya: three uprights on a foot, like a square Latin W
11A2B / G M .06 .94 L .94 .94 M .50 .94 L .50 .55 M .06 .06 L .06 .55 L .94 .55 L .94 .06 / the letter ra: a bar on a short stem, on a square arch
11A2C / G M .06 .06 L .06 .94 L .50 .94 L .50 .06 L .94 .06 L .94 .94 / the letter la: a square wave, an arch and then a cup
11A2D / G M .06 .06 L .06 .94 L .96 .94 M .62 .94 L .62 .60 O .62 .33 .27 .27 / the letter va: a stem with a bar at its top, from which a ring hangs on a short stem
11A2E / G M .06 .94 L .06 .06 M .06 .50 L .50 .50 M .50 .50 L .50 .94 L .94 .94 L .94 .06 L .50 .06 L .50 .50 / the letter sha: a stem joined by a short bar to a tall box at its right
11A2F / G M .50 .50 L .50 .06 L .06 .06 L .06 .94 L .50 .94 L .50 .50 L .94 .50 M .94 .94 L .94 .06 / the letter ssa: a tall box joined by a short bar to a stem at its right
11A30 / G M .06 .06 L .06 .94 L .94 .06 L .94 .94 / the letter sa: like Latin N
11A31 / G M .94 .94 L .06 .94 L .06 .06 L .50 .06 L .50 .55 L .94 .55 L .94 .06 / the letter ha: a bar at the top, a stem at its left that turns along the foot and up into a small arch
11A32 / G M .06 .94 L .94 .94 L .94 .06 M .50 .94 L .50 .50 L .06 .50 L .06 .06 L .52 .06 / the letter kssa: a bar at the top with a long leg at the right, and a leg in the middle that turns like the digit 2
11A39 / G O .17 .75 .15 .15 O .17 .25 .15 .15 / the sign for a final h, after the letter: two rings, one above the other
11A3A / G M .06 .94 L .94 .94 M .50 .94 L .50 .58 / the letter ra at the start of a group: a bar at the top with a short stem under its middle
11A3F / G M .06 .94 L .06 .06 L .94 .06 L .94 .94 L .50 .94 L .50 .50 / a sign at the start of a text: a square coil that ends in the middle
11A40 / G M .06 .06 L .94 .06 L .94 .94 L .50 .94 L .50 .50 / the second part of the sign at the start of a text: a square hook with a foot to the left
11A41 / G D .09 .92 1.5 / the mark between syllables: a dot high up
11A42 / G M .06 .94 L .06 .06 / the shad, which ends a part of a text: one upright
11A43 / G M .06 .94 L .06 .06 M .46 .94 L .46 .06 / the double shad, which ends a text: two uprights
11A44 / G W .3 M .50 1.18 L .06 1.18 L .06 .85 L .94 .85 L .94 1.18 L .50 1.18 M .06 .55 L .94 .55 M .50 .26 L .06 .26 L .06 -.08 L .94 -.08 L .94 .26 L .50 .26 / the sign that ends a chapter: a bar between two flat boxes
11A45 / G M .06 .94 L .06 .22 L .94 .22 L .94 .94 L .50 .94 L .50 .55 M .06 -.08 L .94 -.08 / a sign at the start of a text: a square coil on a bar
11A46 / G M .06 .22 L .94 .22 L .94 .94 L .50 .94 L .50 .55 M .06 -.08 L .94 -.08 / the second part of a sign at the start of a text: a square hook with a foot to the left, on a bar
""")
MARKS_ = {
    0x11A01: ("top", "M -.44 .04 C -.24 .28 .2 .28 .44 -.01", "the vowel i: an arch above"),
    0x11A02: ("bot", "M -.44 -.01 C -.24 -.28 .24 -.28 .44 -.01", "the vowel ue: a bowl below"),
    0x11A03: ("bot", "M .415 .14 L .415 -.2 L -.415 -.2", "the vowel u: a bar below, joined to the right side of the letter"),
    0x11A04: ("top", "M -.415 .16 L .415 .16 L .415 -.11", "the vowel e: a bar above, joined to the right side of the letter"),
    0x11A05: ("top", "M -.46 .16 L .46 .16 M 0 .16 L 0 -.11", "the vowel oe: a bar above, joined to the middle of the letter"),
    0x11A06: ("top", "M -.46 .2 L -.17 .2 L 0 .01 L .17 .2 L .46 .2", "the vowel o: a bar above with a notch in its middle"),
    0x11A07: ("top", "M .415 -.11 L .415 .16 L .62 .16", "the second part of the vowel ai: a short stem on the right side of the letter that turns to the right"),
    0x11A08: ("top", "M -.415 -.11 L -.415 .16 L -.62 .16", "the second part of the vowel au: a short stem on the left side of the letter that turns to the left"),
    0x11A09: ("top", "M -.44 -.01 C -.2 .28 .24 .28 .44 .04", "the vowel i turned round: an arch above"),
    0x11A0A: ("bot", "M .415 .14 L .62 -.08", "the sign that makes a vowel long: a short stroke from the foot of the right side down to the right"),
    0x11A33: ("bot", "F 0 0 .15 -.15 0 -.3 -.15 -.15", "the sign for the last consonant of a syllable: a solid diamond below"),
    0x11A34: ("bot", "M -.42 -.14 C -.2 .02 .16 0 .42 -.24", "the sign that takes the vowel away: a low arch below that falls to the right"),
    0x11A35: ("top", "W .5 M -.44 .27 C -.24 .02 .24 .02 .44 .27 O 0 .44 .15 .15", "a nasal sound: a bowl above with a ring over it"),
    0x11A36: ("top", "W .5 M -.44 .27 C -.24 .02 .24 .02 .44 .27 O 0 .42 .14 .14 M -.03 1.16 C -.01 1.02 .17 1.00 .17 0.86 C .17 0.76 .1 0.70 0 0.70 C -.1 0.70 -.17 0.77 -.17 0.85 C -.17 0.91 -.14 0.95 -.09 0.97", "a nasal sound: a bowl above with a ring and a flame over it"),
    0x11A37: ("top", "W .5 M -.44 .27 C -.24 .02 .24 .02 .44 .27 M -.03 0.74 C -.01 0.60 .17 0.58 .17 0.44 C .17 0.34 .1 0.28 0 0.28 C -.1 0.28 -.17 0.35 -.17 0.43 C -.17 0.49 -.14 0.53 -.09 0.55", "a nasal sound: a bowl above with a flame over it"),
    0x11A38: ("top", "O 0 .15 .15 .15", "a nasal sound: a ring above"),
    0x11A3B: ("bot", "M -.46 .0 C -.42 -.3 -.04 -.3 0 -.04 C .04 -.3 .42 -.3 .46 .0", "a ya at the end of a group: two small bowls below"),
    0x11A3C: ("bot", "M -.46 -.22 C -.2 -.13 .2 -.13 .415 -.2 L .415 .14", "a ra at the end of a group: a low arch below, joined to the right side of the letter"),
    0x11A3D: ("bot", "M -.415 -.34 C -.415 -.02 -.14 -.06 0 -.16 C .2 -.3 .46 -.28 .415 .0 L .415 .14", "a la at the end of a group: a wave below, joined to the right side of the letter"),
    0x11A3E: ("bot", "W .5 M .415 .14 L .415 -.415 L -.24 -.18 L .415 .06", "a va at the end of a group: a triangle below that points to the left, joined to the right side of the letter"),
    0x11A47: ("bot", "M -.16 -.2 L .16 -.2 M 0 -.04 L 0 -.36", "the sign that puts the next letter under this one: a cross below when no letter follows"),
}
ABOUT = "Zanabazar Square letters are made of level and upright bars and fill a square as tall as a capital. Vowel signs stand above or below the letter, and some join its right side. The second letter of a group stands under the first; here it is drawn smaller."
alphabet(globals(), FORMS, words=NOTES, low=0.3, bold=0.72, high=0.95, depth=0.35, marks=MARKS_, pairs=lambda a, b: False, stack=(0x11A47, [*range(0x11A0B, 0x11A33)], 0.62))
FEATURES, LETTERS = globals()["FEATURES"], globals()["LETTERS"]      # made by alphabet() above
GALLERY = ("Central Asia", None, None)
import re
from alphabet import Grid, K, draw, places
from skeleton import S


def _squeezed(P, u, tall, high, bold):
    """The letter u at this share of its height, as wide as ever."""
    a, b = K(P, P.cap * high), K(P, P.cap * high * tall); b.q = a.q
    return draw(b, FORMS[u], bold), a, b


def _more(names, make):
    """More shapes of the letters {name: letter}, chosen by FEATURES; they are spaced and take their signs like the letters themselves."""
    global zone, anchors
    old = zone; zone = lambda n, P: old(names.get(n, n), P); before = anchors
    anchors = lambda n, P, st, given: place(P, n, st) if n in names else before(n, P, st, given)
    for n, base in names.items():
        LETTERS[n] = (None, lambda P, u=LETTERS[base][0]: (make(P, u), {}))


def place(P, n, st): return dict(places(n, P, st), low=places(n, P, st)["bot"])


# Ra before a letter stands on top of it, and the letter is squeezed to make room. The four letters with a flag keep their height, and ra stands before them.
_UNDER_RA = [u for u in range(0x11A0B, 0x11A33) if not 0x11A23 <= u <= 0x11A26]


def _with_ra(P, u):
    st, a, b = _squeezed(P, u, 0.68, 0.95, 0.6); g = Grid(a); top = a.b + a.h; f = 1 - 0.4 * a.up / P.W
    bar = S(g.x(.06), top); bar.L(g.x(.94), top); leg = S(g.x(.5), top); leg.L(g.x(.5), b.b + b.h)
    for s in (bar, leg):
        s.wf = f
    return [*st, bar, leg]


_more({f"uni{u:04X}.ra": f"uni{u:04X}" for u in _UNDER_RA}, _with_ra)
FEATURES += "feature ccmp {\n" + "".join(f" sub uni11A3A uni{u:04X} by uni{u:04X}.ra;\n" for u in _UNDER_RA) + "} ccmp;\n"
METRICS = (1510, -810)
_l = [chr(u) for u in FORMS]
_words = " ".join("".join(_l[(i * a + b) % len(_l)] for a, b in ((1, 0), (7, 3), (5, 1), (3, 2))[:2 + i % 3]) for i in range(len(_l)))
_m = [chr(u) for u in MARKS_]; _c = [chr(u) for u in (0x11A00, *range(0x11A0B, 0x11A33))]; _words += " " + " ".join(l + m for l in _c for m in _m) + " " + " ".join(l + chr(0x11A47) + _c[1 + (i * 7 + j) % 40] + v for i, l in enumerate(_c[1:]) for j, v in enumerate(("", chr(0x11A01), chr(0x11A02))))
QA = dict(
    code="Zanb", ocr=None, letters=[c for c in _l if c not in "𑨹𑨺"], words=_words, ref="𑨠", marks=_m, joined=False,
    trusted=["npm/noto-sans-zanabazar-square"], pointed=_words, room=(-1200, 2100), touch="[𑨃𑨄𑨅𑨇𑨈𑨊𑨼𑨽𑨾]", under=0.16)
ACCEPTED = {"a sharp corner in bold, drawn like the corners of Arbux Sans's Z, N and M": "𑨔𑨕𑨖𑨗𑨘𑨡𑨰𑨼𑨾", "where two strokes meet": "𑨥𑨦", "small second and joined letters: a corner or a curl where two strokes meet, looked at one by one": "uni11A14.ra uni11A15.ra uni11A16.ra uni11A21.ra uni11A30.ra uni11A14.low uni11A15.low uni11A16.low uni11A17.low uni11A21.low uni11A25.low uni11A26.low uni11A30.low".split()}      # looked at zoomed in (qa_zoom.py)
