"""Arbux Psalter Pahlavi: original drawings for Middle Persian, in the script of a book of Psalms found at Turfan. A preview until specialists approve it.

Round letters on a line, some with long tails below it. Drawn with tools/alphabet.py. What every character must look like: docs/scripts/psalterpahlavi.txt.
"""
from alphabet import alphabet, table

SCRIPT = dict(tag="phlp", lang="pal-Phlp", name="Psalter Pahlavi", rtl=True)
GALLERY = ("Middle East", "Middle Persian Christian psalms", None)
FORMS, NOTES = table("""
10B80 / G M .41 .94 L .41 .32 C .41 .15 .29 .06 .16 .06 (n L .00 .06 ) M .41 .32 C .41 .11 .57 .06 .79 .06 C 1.01 .06 1.14 .11 1.14 .32 L 1.14 1.04 M 1.14 .32 C 1.14 .15 1.23 .06 1.36 .06 J .07 .06 1.26 .06 / like Latin u on a line, with its left stem shorter
10B81 / G N (i M 2.19 1.46 C 2.24 .91 2.30 .39 2.08 .01 C 1.83 -.33 1.10 -.40 .02 -.25 ) (r M 2.19 1.20 C 2.24 .65 2.30 .13 2.08 -.22 C 1.83 -.57 1.10 -.63 .02 -.49 ) J 2.17 .06 2.17 .06 / a tall stem that swings round into a long bar to the left below the line
10B82 / G M .60 1.16 L .71 .33 C .73 .16 .63 .06 .41 .06 L .04 .06 (r M .70 .37 C .73 .16 .79 .06 .92 .06 ) J .16 .06 .85 .06 / like Latin J on the line
10B83 / G N (i M 1.67 .50 C 1.42 .47 1.17 .54 1.17 .81 C 1.17 .95 1.26 1.02 1.37 1.02 C 1.58 1.02 1.67 .78 1.67 .50 C 1.67 -.04 1.18 -.34 .60 -.34 C .35 -.34 .19 -.29 .02 -.26 ) (r M 1.67 .06 C 1.42 .06 1.17 .11 1.17 .38 C 1.17 .52 1.26 .59 1.37 .59 C 1.58 .59 1.67 .35 1.67 .06 C 1.67 -.43 1.18 -.73 .60 -.73 C .35 -.73 .19 -.68 .02 -.65 ) J 1.64 .06 1.64 .06 / like the digit 9 with a long tail to the left below the line
10B84 / G N M .73 .10 C .45 .01 .10 .06 .10 .41 C .10 .66 .29 .81 .54 .81 C .85 .81 1.01 .62 1.04 .38 M 1.00 1.27 L 1.12 -.14 J 1.09 .06 1.09 .06 / an open bowl on the left of a tall stem
10B85 / G N M .11 1.10 C .11 .62 .10 .28 .19 .14 C .25 .06 .38 .06 .52 .06 J .44 .06 .44 .06 / like Latin L with a round corner
10B86 / G M .73 .99 C .48 1.08 .13 1.05 .13 .70 C .13 .32 .48 .25 .73 .12 C .48 .06 .26 .06 .02 .13 J .26 .06 .73 .06 / like Latin S turned round
10B87 / G M .02 .06 C .28 .06 .38 .46 .57 .94 C .62 1.08 .68 1.08 .71 .94 C .82 .46 .63 .02 1.17 .02 C 1.45 .02 1.50 .31 1.50 .60 C 1.50 .82 1.45 .93 1.36 .93 C 1.23 .93 1.17 .81 1.21 .63 J .08 .06 1.26 .06 / a sharp peak followed by a cup whose right end curls in
10B88 / G (n M .11 -.03 C .13 .59 .16 .99 .54 .99 C .92 .99 .95 .59 .95 -.03 ) (l M .26 .89 C .68 1.06 .95 .89 .95 .51 C .95 .20 .76 .06 .48 .06 ) J .51 .06 .82 .06 / an arch; joined at the left, a hook over a short bar
10B89 / G N (i M .57 .30 L .10 .30 C .03 .41 .22 .78 .51 .82 C .60 .82 .60 .44 .54 .16 C .41 -.07 .25 -.16 .25 -.32 C .25 -.47 .44 -.49 .79 -.49 C 1.34 -.49 1.73 -.44 2.32 -.44 ) (r M .57 .06 L .10 .06 C .03 .16 .22 .54 .51 .58 C .60 .58 .60 .20 .54 -.07 C .41 -.29 .25 -.38 .25 -.54 C .25 -.69 .44 -.71 .79 -.71 C 1.34 -.71 1.73 -.66 2.32 -.66 ) J .47 .06 .47 .06 / a slanting loop on a long bar that runs to the right below the line
10B8A / G (n M .51 1.59 L .41 .73 C .76 .80 1.11 .69 1.11 .42 C 1.11 .11 .73 .06 .02 .11 ) (l M .52 1.59 C .48 .97 .54 .45 .48 .24 C .41 .06 .29 .06 .16 .06 ) J .21 .06 .76 .06 / like the digit 5 without its bar, tall; joined at the left, like Latin J
10B8B / G M .35 1.59 C .28 .97 .25 -.05 .35 -.45 C .40 -.65 .57 -.62 .66 -.49 C .88 -.29 1.10 -.05 1.10 .01 C 1.10 .06 .98 .06 .85 .06 (n L .02 .06 ) (l L .16 .06 ) J .16 .06 .95 .06 / a tall stem crossed by a bar, with a triangle below the line at its right
10B8C / G N (i M .14 1.12 C .10 .57 .07 .02 .13 -.10 C .26 -.39 .82 -.36 1.39 -.26 ) (r M .14 .84 C .10 .29 .07 -.23 .13 -.36 C .26 -.64 .82 -.61 1.39 -.52 ) J .13 .06 .13 .06 / a tall stem that swings round to the right below the line
10B8D / G M .14 .88 C .47 .95 .73 .84 .73 .53 C .73 .22 .51 .06 .03 .06 M .73 .50 C .73 .19 .92 .06 1.17 .06 C 1.48 .06 1.61 .22 1.61 .50 C 1.61 .84 1.36 .95 .99 .90 J .24 .06 1.26 .06 / two hooks side by side
10B8E / G N M .22 .06 C .11 .68 .29 1.03 .65 1.03 C 1.00 1.03 1.12 .79 1.12 .55 C 1.12 .17 .92 .06 .60 .06 L .02 .06 J .84 .06 .84 .06 / a ring on a bar
10B8F / G N M .82 .65 C .85 .79 .95 .96 1.07 .96 C 1.17 .96 1.17 .68 1.17 .48 C 1.17 .17 1.01 .06 .76 .06 C .38 .06 .51 .75 .27 1.01 C .13 .75 .10 .34 .10 .06 C .10 -.47 .73 -.41 1.36 -.30 J .87 .06 .87 .06 / a sharp peak and a cup, over a bar that runs to the right below the line
10B90 / G M .19 .87 C .29 1.01 .38 1.11 .51 1.11 C .73 1.11 .73 .63 .78 .39 C .76 .15 .54 .06 .35 .06 L .04 .06 M .78 .39 C .85 .15 1.07 .06 1.29 .06 C 1.55 .06 1.70 .15 1.74 .35 M 1.14 .87 C 1.23 1.01 1.33 1.11 1.45 1.11 C 1.67 1.11 1.67 .59 1.74 .35 (i C 1.83 .01 2.21 .06 2.43 .16 ) (r C 1.80 .11 1.96 .06 2.11 .06 ) J .19 .06 2.05 .06 / two hooks side by side on a line that ends at the right
10B91 / G N M .10 1.11 C .19 .73 .22 .39 .22 .02 M .22 .39 C .44 .73 .73 .87 1.01 .87 C 1.26 .87 1.39 .70 1.39 .49 C 1.39 .18 1.14 .06 .82 .06 C .54 .06 .35 .15 .22 .25 J 1.02 .06 1.02 .06 / a stem with a wide loop at its right
10B99 / G O .47 1.18 .20 .20 O .47 .18 .20 .20 D .12 .67 1.8-3 D .82 .67 1.8-3 / four dots like a diamond: rings above and below, solid at the sides
10B9A / G W .3 D .56 1.21 2.3-6 D .56 .16 2.3-6 O .19 .67 .17 .17 O .94 .67 .17 .17 / four dots like a diamond: solid above and below, rings at the sides
10B9B / G W .25 O .19 .69 .17 .17 O 1.25 .69 .17 .17 O .72 1.22 .17 .17 O .72 .16 .17 .17 M .37 1.04 L 1.07 .34 M 1.07 1.04 L .37 .34 / four rings with a cross like Latin X between them
10B9C / G W .5 O .23 .67 .20 .20 O 1.21 .67 .20 .20 O .72 1.22 .19 .20 O .72 .18 .19 .19 D .72 .70 1-3 / four rings like a diamond with a dot in their middle
10BA9 / G N (i M .54 1.12 L .45 .40 C .41 .19 .29 .06 .02 .06 ) (r M .54 1.12 L .26 -.54 ) J .38 .06 .38 .06 / the number one: like Latin J; joined, a long slanting stem
10BAA / G N M .38 1.12 L .10 -.54 M .19 .06 L .73 .06 C .92 .06 1.01 .19 1.04 .40 L 1.17 1.12 J .82 .06 .82 .06 / the number two: a long slanting stem and a short one on a bar
10BAB / G N M .37 1.12 L .08 -.55 M .22 .06 L 1.39 .06 C 1.61 .06 1.70 .17 1.74 .38 L 1.85 1.12 M 1.11 1.12 L 1.01 .38 C .98 .17 .89 .06 .70 .06 J 1.48 .06 1.48 .06 / the number three: a long slanting stem and two short ones on a bar
10BAC / G N M .36 1.12 L .08 -.55 M .22 .06 L 1.89 .06 C 2.14 .06 2.24 .17 2.27 .38 L 2.38 1.12 M 1.04 1.12 L .95 .38 C .92 .17 .82 .06 .63 .06 M 1.70 1.12 L 1.61 .38 C 1.58 .17 1.48 .06 1.29 .06 J 1.99 .06 1.99 .06 / the number four: a long slanting stem and three short ones on a bar
10BAD / G M .92 1.87 L .76 .94 L .57 .68 C .85 .84 1.17 .77 1.17 .49 C 1.17 .15 .76 .02 .02 .06 J .13 .06 .76 .06 / the number ten: a tall slanting stem over a hook
10BAE / G M .58 .67 C .79 .80 1.17 .80 1.17 .46 C 1.17 .15 .82 .02 .02 .06 J .13 .06 .79 .06 / the number twenty: a hook that opens to the left
10BAF / G M 1.32 .93 L .70 .45 L .88 -.15 C .90 -.28 .80 -.28 .68 -.28 L .01 -.28 M 1.65 1.08 L 1.90 .28 C 1.93 .15 1.88 .06 1.75 .06 L 1.10 .06 M 2.70 .31 C 2.42 .28 2.17 .37 2.17 .61 C 2.17 .77 2.27 .85 2.40 .85 C 2.60 .85 2.70 .63 2.70 .31 C 2.67 -.15 2.25 -.41 1.82 -.41 C 1.57 -.41 1.32 -.35 1.12 -.30 / the number one hundred: three parts, a zigzag, a hook and a shape like the digit 9 with a long tail
""")
ABOUT = "Psalter Pahlavi is written from right to left. Neighbouring letters join along the line; nine letters never join to the left. Some letters have a long tail below the line."
alphabet(globals(), FORMS, words=NOTES, bold=0.66, high=0.8, depth=0.35)
LEANING = 140                                              # see varstroke.py
METRICS = (1210, -520)
_l = [chr(u) for u in FORMS]
_words = " ".join("".join(_l[(i * a + b) % len(_l)] for a, b in ((1, 0), (7, 3), (5, 1), (3, 2))[:2 + i % 3]) for i in range(len(_l)))
OWN = {                                                    # forms that are not the letter with a bar
    (0x10B8A, ".medi"): "G J .21 .06 .45 .06 M .52 1.59 C .48 .97 .54 .45 .48 .24 C .41 .06 .29 .06 .16 .06",
}
bare, LETTERS = globals()["bare"], globals()["LETTERS"]        # made by alphabet()


def own_form(u, end, text):
    t = {}; alphabet(t, {u: text}, bold=0.66, high=0.8, depth=0.35); n = f"uni{u:04X}{end}"; old = bare; LETTERS[n] = t["LETTERS"][n]
    globals()["bare"] = lambda name, P: t["bare"](n, P) if name == n and "bare" in t else t["LETTERS"][n][1](P)[0] if name == n else old(name, P)
    if "J " not in text:
        LETTERS[n] = (u, lambda P: (lambda s: (s, dict(alphabet.__globals__["places"](n, P, s), xl=None, xr=None)))(t["LETTERS"][n][1](P)[0]))


for (_u, _e), _t in OWN.items():
    own_form(_u, _e, _t)
QA = dict(
    code="Phlp", ocr=None, letters=[c for c in _l if c not in ""], words=_words, ref="𐮀",
    trusted=["npm/noto-sans-psalter-pahlavi"], pointed=_words, room=(-800, 1530))
ACCEPTED = {"a sharp corner in bold, drawn like the corners of Arbux Sans's Z, N and M": "𐮄𐮇𐮭𐮮", "where two strokes meet": "𐮪𐮀𐮁𐮄𐮆𐮍𐮎𐮑"}      # looked at zoomed in (qa_zoom.py)
