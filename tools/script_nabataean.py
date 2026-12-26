"""Arbux Nabataean: original drawings for the Aramaic of the Nabataeans of Petra. A preview until specialists approve it.

Tall narrow letters with square and round hooks. Drawn with tools/alphabet.py. What every character must look like: docs/scripts/nabataean.txt.
"""
from alphabet import alphabet, table

SCRIPT = dict(tag="nbat", lang="arc-Nbat", rtl=True)
GALLERY = ("Middle East", "Aramaic of Petra, in Jordan", "𐢕𐢃𐢋𐢈")
FORMS, NOTES = table("""
10880 / G M .16 .94 C .42 .96 .49 .85 .54 .64 C .60 .35 .65 .12 .77 .01 C .88 -.07 1.03 -.08 1.22 -.10 M .88 .90 C .95 .70 .89 .59 .66 .58 L .28 .58 C .12 .58 .06 .52 .08 .41 C .09 .28 .22 .22 .38 .17 / a curling S-like stroke crossed by a second one that starts at the upper right and hooks at the left
10881 / G M .43 1.08 C .34 .95 .23 .87 .15 .79 C .03 .67 .06 .42 .12 .25 C .18 .12 .28 .05 .38 .05 C .55 .05 .59 .24 .58 .39 C .57 .61 .48 .82 .15 .78 / a tall leaning ring with a short stroke that rises from its top to the right
10882 / G M .35 .87 C .40 .82 .48 .84 .57 .85 C .77 .88 .87 .85 .86 .67 L .83 .27 C .82 .08 .77 .05 .66 .05 C .51 .05 .42 .12 .29 .12 C .18 .12 .11 .08 .06 .05 / a square gate open at the left, with a hollow top and a wavy foot
10883 / G M .70 .88 C .70 .58 .71 .35 .62 .18 C .51 -.02 .23 .07 .05 .14 / a stem that bends into a long foot to the left
10884 / G M .27 .92 C .54 .70 .82 .41 1.01 .16 M .05 .43 C .31 .47 .54 .47 .74 .44 / a falling stroke with a bar that reaches it from the left
10885 / G M .05 .95 C .12 .88 .22 .88 .31 .90 C .43 .93 .46 .93 .46 .82 L .46 .05 / like the digit 7 with a hollow top
10886 / G M .05 .89 L .51 .91 L .51 1.04 C .52 .76 .60 .58 .60 .36 C .60 .15 .51 .05 .37 .05 C .22 .05 .13 .16 .13 .35 C .13 .55 .17 .72 .21 .88 / a tall ring with a flat top; the bar goes on to the left and the right side rises above it
10887 / G M .05 .88 C .23 .86 .42 .87 .59 .89 L .59 1.04 C .62 .73 .68 .50 .68 .05 M .26 .86 C .28 .58 .25 .35 .20 .12 / two legs under a bar; the right leg rises above the bar
10888 / G M .17 .65 C .05 .70 .05 .94 .22 .94 C .34 .94 .37 .87 .37 .75 L .37 .05 / a stem whose top bends to the left into a small hook
10889 / G M .07 .95 L .07 -.04 / a plain stem
1088A / G M .41 .88 L .41 .25 C .41 .02 .20 .01 .05 .11 M .41 .70 C .51 .75 .57 .81 .65 .81 C .72 .81 .78 .75 .88 .70 M .88 .95 L .88 .05 / like Latin H with a roof for a bar; the left foot turns to the left
1088B / G M .08 .87 C .06 .58 .06 .35 .12 .19 C .20 .04 .38 .01 .58 .12 C .80 .24 .94 .48 .89 .64 C .83 .76 .55 .72 .28 .44 / a stem that runs into a wide bowl, whose right side turns back inside
1088C / G M .54 .79 C .52 .90 .42 .94 .32 .94 C .17 .94 .07 .85 .07 .72 C .07 .50 .35 .42 .35 .21 L .35 .05 M .55 .79 L .63 1.02 / a hook open at the right on a bent stem, with a short stroke that rises from the hook
1088D / G M .45 .89 C .26 .98 .07 .88 .07 .72 C .07 .50 .27 .35 .27 .05 / a hook open at the right on a bent stem
1088E / G M .05 .95 C .11 .88 .22 .87 .31 .90 C .43 .93 .46 .93 .46 .82 L .46 -.19 / like the digit 7 with a hollow top and a stem that goes below the line
1088F / G M .15 .95 C .22 .88 .32 .88 .42 .90 C .54 .93 .57 .93 .57 .84 L .57 .22 C .57 .08 .49 .06 .35 .06 L .05 .06 / a square gate open at the left, with a hollow top
10890 / G M .07 .95 L .07 .35 C .18 .39 .31 .52 .43 .52 C .57 .50 .54 .35 .45 .24 C .35 .15 .26 .10 .16 .04 / a stem with a hook at its right foot that turns back below
10891 / G M .30 .95 L .30 .19 C .30 -.04 .17 -.05 .05 .01 / a stem whose foot turns to the left
10892 / G M .05 .95 C .11 .87 .23 .87 .34 .90 C .52 .96 .58 .82 .58 .52 C .58 .22 .49 .05 .34 .05 C .18 .05 .13 .18 .14 .38 L .18 .87 / a tall narrow bowl closed by a hollow bar whose left end stands out
10893 / G M .06 .97 C .17 .85 .18 .68 .08 .57 M .15 .82 C .25 .88 .34 .91 .40 .91 C .51 .91 .53 .73 .53 .52 C .53 .22 .46 .05 .34 .05 C .23 .05 .17 .10 .13 .18 / a tall bow open at the left, whose top starts from a small bent stroke and whose foot turns up
10894 / G M .05 .95 C .23 .91 .29 .88 .29 .78 L .29 -.19 / like the digit 7 with a short bar and a stem that goes below the line
10895 / G M .38 .95 L .45 .15 C .45 .07 .40 .05 .31 .05 L .05 .07 / a stem with a square foot to the left
10896 / G W .8 M .33 .73 C .15 .64 .06 .72 .06 .82 C .06 .92 .14 .94 .20 .94 C .29 .94 .33 .88 .33 .76 L .33 .05 C .66 .22 .94 .48 .94 .72 C .94 .93 .65 .93 .35 .72 / a small ring at the top of a stem, beside a large leaf-shaped bowl
10897 / G M .21 .75 C .18 .56 .26 .41 .40 .30 M .72 .81 C .69 .42 .38 .15 .05 .05 / like Latin Y: a long curved stroke from the upper right to the lower left, with a short left arm
10898 / G M .45 .64 C .23 .56 .06 .64 .06 .78 C .06 .90 .15 .94 .25 .94 C .40 .94 .45 .85 .45 .72 L .45 .27 C .45 .02 .25 -.01 .09 .12 / like the digit 9 whose foot turns to the left
10899 / G M .41 .95 L .41 .27 C .41 .02 .20 -.01 .05 .12 M .41 .81 C .62 .88 .82 .85 .82 .72 C .82 .61 .74 .56 .63 .55 / a stem whose foot turns to the left, with an open bow at its upper right
1089A / G M .06 -.20 C .20 -.12 .24 .01 .24 .19 L .24 .94 L .38 .94 C .52 .94 .58 .87 .58 .76 C .58 .61 .46 .58 .24 .55 / like Latin P whose foot turns to the left below the line
1089B / G M .05 .95 C .31 .90 .38 .90 .38 .76 L .38 .05 / like the digit 7 with a stem that stands upright
1089C / G M .07 .81 L .07 -.19 M .07 .59 L .37 .78 M .07 .35 L .48 .54 / a stem that goes below the line, with two bars that rise to the right, like the rune fehu
1089D / G M .30 .95 L .30 .05 C .30 -.24 .15 -.22 .05 -.15 M .30 .72 L .60 .90 M .30 .47 L .72 .65 / a stem that goes below the line and turns to the left, with two bars that rise to the right
1089E / G M .39 .95 L .36 .35 C .35 .02 .17 .02 .05 .09 M .38 .70 C .49 .79 .60 .85 .69 .85 C .80 .85 .81 .79 .81 .70 L .76 .05 / like Latin n whose left foot turns to the left
108A7 / G M .07 .95 L .07 .05 / a plain stem, the number one
108A8 / G M .07 .95 L .07 .22 C .07 .10 .12 .05 .22 .05 C .32 .05 .37 .10 .37 .22 L .37 .95 / two stems joined at the foot, like Latin U, the number two
108A9 / G M .07 .95 L .07 .22 C .07 .10 .12 .05 .22 .05 C .32 .05 .37 .10 .37 .22 L .37 .95 M .37 .22 C .37 .10 .43 .05 .52 .05 C .63 .05 .68 .10 .68 .22 L .68 .95 / three stems joined at the foot, the number three
108AA / G M .07 .95 L .07 .22 C .07 .10 .12 .05 .22 .05 C .32 .05 .37 .10 .37 .22 L .37 .95 M .37 .22 C .37 .10 .43 .05 .52 .05 C .63 .05 .68 .10 .68 .22 L .68 .95 M .68 .22 C .68 .10 .74 .05 .83 .05 C .94 .05 .98 .10 .98 .22 L .98 .95 / four stems joined at the foot, the number four
108AB / G M .06 .95 L .88 .05 M .88 .95 L .06 .05 / like Latin X, a second sign for the number four
108AC / G M .47 .95 L .15 .52 C .35 .55 .47 .50 .47 .39 C .47 .22 .28 .12 .05 .04 / like Latin S with a sharp corner at the left, the number five
108AD / G M .06 .04 C .25 .42 .49 .58 .72 .58 C .94 .58 1.00 .42 1.00 .04 / a wide arch that leans to the left, the number ten
108AE / G M .12 .87 C .22 .96 .55 .99 .55 .75 C .55 .58 .43 .52 .29 .52 C .48 .52 .58 .44 .58 .28 C .58 .13 .48 .05 .32 .05 C .14 .05 .07 .13 .07 .30 / like the digit 3, the number twenty
108AF / G M .37 .65 C .17 .59 .06 .67 .06 .79 C .06 .90 .14 .94 .23 .94 C .34 .94 .37 .87 .37 .76 L .37 .05 / like the digit 9 with a straight stem, the number one hundred
""")
ABOUT = "Nabataean letters are tall and narrow, with square and round hooks, written from right to left. Many have a second form for the end of a word, which some books use and some do not. The last nine signs are numbers. The Arabic script grew out of this one."
alphabet(globals(), FORMS, words=NOTES, bold=0.8, depth=0.35, pairs=lambda a, b: False)
METRICS = (1010, -410)
_l = [chr(u) for u in FORMS]
_words = " ".join("".join(_l[(i * a + b) % len(_l)] for a, b in ((1, 0), (7, 3), (5, 1), (3, 2))[:2 + i % 3]) for i in range(len(_l)))
QA = dict(
    code="Nbat", ocr=None, letters=[c for c in _l if c not in ""], words=_words, ref="𐢊",
    trusted=["npm/noto-sans-nabataean"], pointed=_words, room=(-560, 1330))
ACCEPTED = {"a sharp corner in bold, drawn like the corners of Arbux Sans's Z, N and M": "𐢂𐢖"}      # looked at zoomed in (qa_zoom.py)
