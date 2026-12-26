"""Arbux Elymaic: original drawings for the Aramaic of Elymais, in the south-west of Iran. A preview until specialists approve it.

Round pen strokes, some with a deep tail. Drawn with tools/alphabet.py. What every character must look like: docs/scripts/elymaic.txt.
"""
from alphabet import alphabet, table

SCRIPT = dict(tag="elym", lang="arc-Elym", rtl=True)
GALLERY = ("Middle East", "Aramaic of Elymais, in Iran", None)
FORMS, NOTES = table("""
10FE0 / G M .13 .06 C .08 .21 .06 .32 .06 .45 C .06 .64 .20 .75 .35 .75 C .54 .75 .64 .62 .63 .31 M .64 .53 C .66 .67 .80 .75 .94 .75 C 1.12 .75 1.22 .64 1.22 .47 C 1.22 .32 1.17 .19 1.11 .06 M .13 .06 L 1.11 .06 / two round arches side by side on a bar, with a short stem between them
10FE1 / G M .11 .79 C .09 .59 .18 .50 .38 .47 M .64 .79 C .48 .47 .32 .33 .07 .12 L .07 .06 L .68 .06 / like Latin Z whose top is a cup
10FE2 / G M .20 .75 C .35 .76 .45 .72 .49 .55 L .55 .25 C .58 .12 .63 .07 .74 .05 M .06 .00 C .09 .27 .20 .41 .38 .41 L .51 .39 / a bent stem with an arch at its left foot, like Latin lambda with a round leg
10FE3 / G M .06 .79 C .05 .56 .12 .45 .29 .45 C .46 .45 .54 .55 .55 .79 M .29 .44 L .25 .16 C .46 .18 .56 .08 .56 -.07 C .56 -.30 .29 -.41 .06 -.31 / a cup on a short stem, over a hook like the digit 5 below the line
10FE4 / G M .48 .37 L .22 .37 C .11 .39 .06 .47 .06 .56 C .06 .67 .14 .75 .25 .75 C .38 .75 .46 .64 .46 .47 C .46 .22 .31 .07 .00 .05 M .48 .37 L .72 .37 M .78 .79 L .71 .00 / like the digit 9 joined by a bar to a leaning stem
10FE5 / G M .08 .74 L .32 .74 C .51 .74 .57 .67 .55 .48 C .54 .18 .46 .06 .25 .06 L .00 .06 / a square bow open at the left, like Latin C turned round
10FE6 / G M .58 .75 C .40 .75 .35 .67 .37 .55 C .40 .38 .46 .30 .45 .21 C .43 .02 .20 .04 .02 .09 / like Latin S turned round, with a small head
10FE7 / G M .40 .79 L .36 .30 C .34 .05 .20 -.01 .02 .09 M .37 .44 C .66 .42 .78 .50 .80 .79 / a stem whose foot turns to the left, with a cup at its right
10FE8 / G W .55 M .00 .74 L .34 .74 M .17 .74 L .14 .07 C .54 .04 .71 .13 .71 .39 L .71 .59 M .54 .60 L .89 .60 / a wide cup with a bar on top of each side; the left side is higher
10FE9 / G M .09 .79 C .10 .67 .09 .58 .07 .47 / a short stem at the top of the line
10FEA / G M .14 .79 C .12 .53 .18 .44 .35 .44 C .46 .44 .54 .48 .58 .53 M .64 .79 C .54 .50 .62 .32 .60 .07 C .57 -.42 .06 -.50 .06 -.08 / a cup whose right side runs down below the line and turns up at the left
10FEB / G M .41 1.00 L .35 .38 C .32 .05 .20 -.01 .02 .09 / a tall stem whose foot turns to the left
10FEC / G M .09 .79 C .20 .45 .43 .18 .68 .05 M .66 .75 C .35 .53 .17 .32 .06 .00 / like Latin X with curved strokes
10FED / G M .60 .79 L .54 .13 C .49 -.45 .06 -.45 .06 -.08 / a stem that goes below the line and turns up at the left
10FEE / G M .32 .79 C .43 .55 .38 .44 .37 .21 C .34 -.24 .25 -.39 .02 -.32 M .42 .64 C .49 .72 .58 .75 .69 .75 C .88 .75 .95 .62 .95 .44 C .95 .19 .83 .05 .66 .05 C .55 .05 .46 .08 .40 .15 / like Latin p whose stem goes below the line and turns to the left
10FEF / G M .21 .79 C .15 .56 .28 .35 .48 .22 M .72 .79 C .60 .30 .43 -.10 .02 .08 / like Latin Y: a curved stroke from the upper right to the lower left, with a left arm
10FF0 / G M .18 .39 C .05 .53 .12 .75 .35 .75 C .48 .75 .55 .72 .59 .67 L .53 .12 C .48 -.44 .06 -.45 .06 -.08 / a hook at the top left of a stem that goes below the line and turns up at the left
10FF1 / G M .55 .79 C .49 .50 .54 .32 .53 .08 C .51 -.45 .06 -.45 .06 -.08 M .52 .48 L .85 .48 M 1.22 .74 C .97 .76 .85 .64 .85 .45 C .85 .25 .95 .16 1.17 .18 / a stem that goes below the line and turns up at the left, joined by a bar to a letter like Latin C
10FF2 / G M .00 .74 L .52 .74 M .26 .74 L .18 -.21 / like Latin T with a leaning stem that goes below the line
10FF3 / G M .11 .79 C .08 .53 .14 .44 .31 .44 C .45 .44 .52 .48 .58 .56 M .62 .79 C .54 .58 .62 .50 .60 .32 C .57 .02 .28 -.01 .03 .12 / a cup over a second cup that is open at the left, like Latin y
10FF4 / G M .39 .73 L .35 .30 C .32 .04 .20 -.01 .02 .09 M .33 .74 L 1.02 .75 C 1.20 .75 1.23 .67 1.22 .53 L 1.19 .00 M .79 .74 L .72 .00 / like Latin m with a flat top; the left foot turns to the left
10FF5 / G M .39 .79 L .35 .30 C .32 .05 .20 -.01 .02 .09 M .38 .62 L .91 .62 M .93 .79 L .86 .00 / like Latin H, leaning; the left foot turns to the left
10FF6 / G M .14 .79 C .05 .47 .05 .27 .12 .15 C .22 .01 .46 .04 .54 .19 C .60 .36 .51 .45 .52 .59 C .52 .70 .58 .74 .71 .74 / a wide cup whose right side bends twice and ends in a small head
""")
ABOUT = "Elymaic letters are round pen strokes, lower than capitals, written from right to left. Several have a deep tail below the line. One sign is two letters joined."
alphabet(globals(), FORMS, words=NOTES, bold=0.8, depth=0.35)
METRICS = (1010, -410)
_l = [chr(u) for u in FORMS]
_words = " ".join("".join(_l[(i * a + b) % len(_l)] for a, b in ((1, 0), (7, 3), (5, 1), (3, 2))[:2 + i % 3]) for i in range(len(_l)))
QA = dict(
    code="Elym", ocr=None, letters=[c for c in _l if c not in ""], words=_words, ref="𐿫",
    trusted=["npm/noto-sans-elymaic"], pointed=_words, room=(-560, 1330))
ACCEPTED = {"where two strokes meet": "𐿠"}      # looked at zoomed in (qa_zoom.py)
