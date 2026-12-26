"""Arbux Sogdian: original drawings for Sogdian, the trade language of the Silk Road, in its formal and flowing hands. A preview until specialists approve it.

Flowing letters on one line, with slanting strokes and small cups. Drawn with tools/alphabet.py. What every character must look like: docs/scripts/sogdian.txt.
"""
from alphabet import alphabet, table

SCRIPT = dict(tag="sogd", lang="sog-Sogd", rtl=True)
GALLERY = ("Central Asia", "Sogdian, on the Silk Road", None)
FORMS, NOTES = table("""
10F30 / G M .81 .97 C 1.03 .58 1.34 .25 1.58 .06 M 1.61 .97 L 1.16 .60 M 1.58 .06 (n L -.01 .06 ) (l L .69 .06 ) J .69 .06 1.51 .06 / like Latin X without its lower left arm, on a long bar
10F31 / G M .66 1.01 C .69 .77 .80 .66 1.03 .66 C 1.24 .66 1.36 .77 1.36 1.01 C 1.44 .66 1.44 .06 1.03 .06 (n L -.01 .06 ) (l L .52 .06 ) J .52 .06 1.10 .06 / a small cup whose right side runs down to a bar on the line
10F32 / G (n M .06 .20 L .52 .99 ) (l M .18 .06 C .42 .06 .49 .25 .51 .99 ) C .59 .64 .59 .06 .90 .06 C 1.24 .06 1.22 .64 1.24 .99 J .22 .06 1.00 .06 / a leaning stroke joined to a cup; joined at the left, two uprights on the line
10F33 / G N M 1.78 .91 L .81 .91 C .49 .91 .39 .66 .28 .43 C .18 .21 .01 .06 .28 .06 L 2.16 .06 (r M 2.02 .62 C 2.04 .25 2.13 .06 2.33 .06 ) J 2.26 .06 2.26 .06 / two long bars joined by a slanting stroke at the left
10F34 / G (n M .90 .10 C .52 .06 .10 .14 .10 .47 C .10 .80 .32 .98 .56 .98 C .80 .98 .90 .76 .90 .47 C .90 -.02 .59 -.31 .35 -.65 ) (l O .52 .53 .43 .43 ) J .28 .06 .76 .06 / like the digit 9; joined at the left, a ring on the line
10F35 / G (n M .73 .06 L .25 .06 C .04 .06 .08 .25 .17 .43 L .39 .98 L .73 .06 ) (l M -.09 .06 C .15 .06 .22 .40 .39 .98 C .46 .69 .62 .32 .62 .17 C .62 .06 .52 .06 .32 .06 L -.09 .06 ) J -.09 .06 .56 .06 / a small triangle on the line
10F36 / G (n M .11 1.81 L .11 .50 C .11 .17 .22 .06 .37 .06 C .63 .06 .69 .50 .73 1.00 ) (l M .42 .06 C .66 .06 .73 .23 .73 1.00 ) C .76 .50 .86 .06 1.10 .06 C 1.41 .06 1.43 .50 1.43 1.00 J .46 .06 1.21 .06 / a tall stem and two cups like Latin w; joined at the left, two uprights on the line
10F37 / G M .56 1.17 L .34 .98 C .42 .76 .62 .61 .62 .39 C .62 .14 .42 .06 .22 .06 (n L .01 .06 ) J .18 .06 .42 .06 / a small hook on a short bar, with a tick at its top
10F38 / G (n M .11 1.81 L .11 .67 C .11 .12 .25 -.20 .63 -.20 C 1.14 -.20 1.31 .39 1.38 1.00 ) (l M -.21 .06 C -.23 -.49 .01 -.71 .39 -.71 C 1.00 -.71 1.27 .21 1.36 1.00 ) M .61 1.00 (i C .66 .61 .93 .43 1.21 .37 ) (r C .76 .48 1.00 .06 1.41 .06 ) J -.21 .06 1.38 .06 / a tall cup with a small arm inside; joined at the left, the cup sinks below the line
10F39 / G M .25 1.86 C .47 1.35 .95 .67 .95 .35 C .95 .10 .76 .06 .56 .06 (n L .01 .06 ) J .56 .06 .62 .06 / a tall slanting stroke that turns back to a bar on the line
10F3A / G (n M .01 .54 L 1.03 .92 M .49 1.09 C .63 .74 .86 .43 .86 .20 C .86 .01 .69 .01 .46 .01 C .18 .01 .10 .06 .10 .24 ) (l M .20 .06 C .52 .06 .80 .37 1.21 .87 M .54 .90 C .66 .57 .93 .19 .93 -.11 C .93 -.39 .73 -.42 .56 -.42 C .28 -.42 .20 -.37 .20 -.18 ) J .25 .06 .88 .06 / a slanting bar crossed by a stroke that curls round below it
10F3B / G (n M .11 1.80 L .11 .55 C .11 .19 .18 .06 .35 .06 ) (l M .28 .06 ) C .64 .06 .73 .55 .83 1.01 C .90 .65 1.05 .32 1.05 .19 C 1.05 .06 .93 .06 .76 .06 J .32 .06 .97 .06 / a tall stem joined to a small pointed loop; joined at the left, the loop alone
10F3C / G (n M .08 .20 L .52 1.01 ) (l M .25 .06 C .49 .06 .51 .44 .51 1.01 ) C .56 .53 .59 .06 .83 .06 C 1.17 .06 1.24 .53 1.24 1.01 C 1.31 .35 1.34 -.35 .93 -.35 L .46 -.35 J .25 .06 1.24 .06 / a leaning stroke and a cup like Latin y, whose tail turns back under it
10F3D / G W .3 M .69 .44 S .97 .68 1.21 .35 .90 .02 .44 .42 1.00 1.01 1.63 .35 .93 -.32 .08 .48 1.00 1.42 1.92 .61 (i 2.30 .06 2.69 .35 2.40 .72 ) (r 2.33 .06 ) J .25 .06 2.33 .06 / a spiral of two and a half turns whose outer end runs off to the right
10F3E / G (n M .11 1.82 L .11 .60 C .11 -.03 .27 -.36 .69 -.36 C 1.21 -.36 1.43 .24 1.43 .60 ) (l M -.12 .06 C -.12 -.46 .11 -.70 .42 -.70 C 1.07 -.70 1.43 .06 1.43 .60 ) C 1.43 .88 1.31 .99 1.14 .99 C .86 .99 .69 .75 .69 .49 C .69 .16 .97 .06 1.36 .06 J -.12 .06 1.27 .06 / like the digit 9 with a tall cup at its left; joined at the left, the cup sinks below the line
10F3F / G (n M .10 1.82 L .10 .60 C .10 .14 .17 .06 .35 .06 ) (l M .28 .06 ) C .62 .06 .69 .24 .68 .57 L .64 .92 L 1.44 .94 (n M .35 .06 L 1.51 .06 ) J .32 .06 1.51 .06 / a tall stem and a second one like Latin F on one bar; joined at the left, the second one alone
10F40 / G (i M .11 1.01 C .15 .64 .46 .46 .80 .42 ) (r M .15 1.01 C .32 .49 .56 .06 .97 .06 ) M .86 1.01 (n C .83 .40 .56 .06 .01 -.19 ) (l C .83 .40 .59 .06 -.02 .06 ) J .05 .06 .90 .06 / like Latin y; joined at the right, like Latin X with a flat foot
10F41 / G (n M .01 .44 C .25 .68 .47 .84 .69 .84 ) (l M -.06 .06 C .28 .06 .35 .82 .68 .84 ) C .93 .84 .97 .49 .76 .25 M .39 -.03 C .76 .23 1.24 .49 (i 1.80 .77 ) (r 1.73 .88 M 1.21 .49 C 1.15 .20 1.31 .06 1.58 .06 ) J -.02 .06 1.51 .06 / a small arch beside a long rising stroke
10F42 / G (n M .11 1.81 L .11 .47 C .11 .16 .22 .06 .39 .06 ) (l M .35 .06 ) C .80 .06 .97 .27 1.17 .27 C 1.34 .27 1.51 .23 1.51 .01 C 1.51 -.19 1.31 -.45 .97 -.45 C .76 -.45 .64 -.33 .64 .01 L .66 .80 J .39 .06 1.41 .06 / a tall stem joined to a letter like Latin b that sits low; joined at the left, the second one alone
10F43 / G M .71 1.06 C .74 .78 .83 .67 .97 .67 C 1.14 .67 1.24 .82 1.26 1.06 C 1.27 .78 1.38 .67 1.55 .67 C 1.72 .67 1.80 .78 1.82 1.06 C 1.89 .56 1.96 .06 1.55 .06 (n L -.01 .06 ) (l L .56 .06 ) J .56 .06 1.58 .06 / two small cups whose right side runs down to a long bar
10F44 / G (i M .11 1.00 C .15 .63 .46 .45 .80 .41 ) (r M .15 1.00 C .32 .49 .56 .06 .97 .06 ) M .85 1.00 C .80 .41 .46 .06 (n .03 -.12 L .83 -.31 ) (l -.02 .06 M .56 .30 C .39 .06 .25 -.12 .08 -.26 L .86 -.45 ) J .05 .06 .90 .06 / like Latin y whose tail turns back to the right under it
10F45 / G M .11 1.71 L .11 .47 C .11 .15 .20 .06 .38 .06 C .72 .06 .82 .85 1.25 .85 C 1.50 .85 1.51 .55 1.38 .34 M .89 -.12 C 1.38 .26 1.88 .53 2.42 .78 / a tall stem and an arch beside a long rising stroke
10F51 / G M .01 .06 C .25 .06 .32 .36 .42 .95 (i L .61 -.04 ) (r C .46 .45 .52 .06 .73 .06 ) J .01 .06 .66 .06 / the number one: a small peak on the line
10F52 / G M .27 1.48 L 1.14 .67 C 1.34 .48 1.45 .06 1.03 .06 (n L -.01 .06 ) (l L .56 .06 ) J .56 .06 1.07 .06 / the number ten: a long slanting stroke that turns back to a bar on the line
10F53 / G O .59 1.39 .26 .26 M .46 1.15 C .56 1.00 .73 .89 1.00 .70 C 1.38 .45 1.44 .06 .97 .06 (n L -.01 .06 ) (l L .42 .06 ) J .42 .06 1.00 .06 / the number twenty: a ring on a slanting stroke that turns back to a bar on the line
10F54 / G N M 1.45 -.68 C .52 -.81 .10 -.21 .10 .32 C .10 .74 .35 .96 .69 .96 C 1.00 .96 1.14 .74 1.14 .50 C 1.14 .26 1.03 .11 .93 .06 L 1.27 .06 C 1.55 .06 1.65 .32 1.67 1.03 C 1.68 .41 1.79 .06 2.02 .06 C 2.33 .06 2.40 .41 2.38 1.03 C 2.40 .32 2.50 .06 2.81 .06 L 3.73 .06 C 3.53 .26 3.15 .59 2.95 1.00 M 3.75 .98 L 3.29 .61 J 3.59 .06 3.59 .06 / the number one hundred: a big hook, two uprights and a shape like aleph on one line
10F55 / G M .10 1.01 L .10 -.03 M .55 1.04 L .55 -.03 / two uprights
10F56 / G M .10 1.01 L .10 -.03 M .55 1.04 L .55 -.03 D .33 1.25 1.2 D .33 -.26 1.2 / two uprights with a dot above and a dot below
10F57 / G O .46 .54 .40 .40 D .46 .54 1.2 / a ring with a dot inside
10F58 / G O .44 .54 .39 .39 O 1.25 .54 .39 .39 D .44 .54 1.2 D 1.25 .54 1.2 / two rings that touch, each with a dot inside
10F59 / G M 1.46 1.08 C .62 1.09 .10 .88 .10 .49 C .10 .06 .62 -.08 1.46 -.08 D .59 .49 1.5 / a wide half ring, open at the right, with a dot inside
""")
MARKS_ = {
    0x10F46: ("bot", "D 0 -.09 1.1", "a dot below"),
    0x10F47: ("bot", "D -.16 -.09 1.1 D .16 -.09 1.1", "two dots below"),
    0x10F48: ("top", "D 0 .09 1.1", "a dot above"),
    0x10F49: ("top", "D -.16 .09 1.1 D .16 .09 1.1", "two dots above"),
    0x10F4A: ("top", "M -.22 .04 C -.14 .22 .14 .22 .22 .04", "a small arch above"),
    0x10F4B: ("bot", "M -.2 -.05 C -.14 -.23 .14 -.23 .2 -.05", "a small cup below"),
    0x10F4C: ("top", "M -.18 .05 L .13 .2 L .13 .01", "a small hook above: a rising stroke that turns down"),
    0x10F4D: ("bot", "M -.12 -.04 L -.17 -.22 L .16 -.22", "a small hook below: a short stem with a foot to the right"),
    0x10F4E: ("bot", "M -.27 -.04 L -.32 -.22 L .32 -.22", "a long hook below: a short stem with a long foot to the right"),
    0x10F4F: ("bot", "M -.15 -.04 C -.15 -.14 -.05 -.2 .06 -.19 M .15 -.04 C .15 -.22 .02 -.36 -.16 -.41", "a small letter resh below, like Latin y"),
    0x10F50: ("bot", "M .06 -.02 L -.06 -.34", "a short slanting stroke below"),
}
ABOUT = "Sogdian is written from right to left here; old texts often turn the page and run downwards. Neighbouring letters join along the line and change their shape when they do. Eleven signs stand above or below a letter."
alphabet(globals(), FORMS, words=NOTES, bold=0.6, high=0.85, depth=0.35, marks=MARKS_)
LEANING = 140                                              # see varstroke.py
METRICS = (1310, -560)
_l = [chr(u) for u in FORMS]
_words = " ".join("".join(_l[(i * a + b) % len(_l)] for a, b in ((1, 0), (7, 3), (5, 1), (3, 2))[:2 + i % 3]) for i in range(len(_l)))
_m = [chr(u) for u in MARKS_]; _c = [c for c in _l if c.isalpha()]; _words += " " + " ".join("".join(l + _m[(i * 3 + j) % len(_m)] for j, l in enumerate(_c[i:i + 3])) for i in range(0, 21, 2))
OWN = {                                                    # forms that are not the letter with a bar
    (0x10F3F, ".medi"): "G J .28 .06 .56 .06 M .28 .06 C .62 .06 .69 .24 .68 .57 L .64 .92 L 1.44 .94",
    (0x10F3F, ".fina"): "G J 1.65 .06 1.65 .06 M .10 1.82 L .10 .60 C .10 .14 .17 .06 .35 .06 C .62 .06 .69 .24 .68 .57 L .64 .92 L 1.44 .94 M 1.39 .94 L 1.36 .42 C 1.36 .13 1.44 .06 1.65 .06",
}
bare, LETTERS = globals()["bare"], globals()["LETTERS"]        # made by alphabet()


def own_form(u, end, text):
    t = {}; alphabet(t, {u: text}, bold=0.6, high=0.85, depth=0.35); n = f"uni{u:04X}{end}"; old = bare; LETTERS[n] = t["LETTERS"][n]
    globals()["bare"] = lambda name, P: t["bare"](n, P) if name == n and "bare" in t else t["LETTERS"][n][1](P)[0] if name == n else old(name, P)
    if "J " not in text:
        LETTERS[n] = (u, lambda P: (lambda s: (s, dict(alphabet.__globals__["places"](n, P, s), xl=None, xr=None)))(t["LETTERS"][n][1](P)[0]))


for (_u, _e), _t in OWN.items():
    own_form(_u, _e, _t)
QA = dict(
    code="Sogd", ocr=None, letters=[c for c in _l if c not in ""], words=_words, ref="𐼰", marks=_m, joined=False,
    trusted=["npm/noto-sans-sogdian"], pointed=_words, room=(-900, 1730))
ACCEPTED = {"a sharp corner in bold, drawn like the corners of Arbux Sans's Z, N and M": "𐼰𐽁𐽔𐼴", "where two strokes meet": "𐼲𐼵𐼶𐼷𐼺𐼻𐼼𐼽𐼾𐽑"}      # looked at zoomed in (qa_zoom.py)
