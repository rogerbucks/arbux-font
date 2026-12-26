"""Arbux Multani: original drawings for Saraiki, the script the merchants of Multan and Sindh wrote. A preview until native readers approve it.

Open curves, loops and stems without a headline. Drawn with tools/alphabet.py. What every character must look like: docs/scripts/multani.txt.
"""
from alphabet import alphabet, table

SCRIPT = dict(tag="mult", lang="skr-Mult")
GALLERY = ("South Asia", None, None)
FORMS, NOTES = table("""
11280 / G M .02 .78 C .14 .75 .17 .65 .15 .53 L .11 .00 M .15 .53 C .18 .65 .31 .74 .48 .74 C .68 .74 .75 .64 .74 .48 L .69 .00 M .74 .48 C .78 .88 .86 1.07 1.09 1.08 / like a Latin n, with a tall arm that rises from its shoulder and bends to the right
11281 / G M .73 1.08 C .31 1.06 .08 .77 .08 .44 C .08 .19 .17 .03 .35 .03 C .51 .03 .57 .15 .57 .28 C .57 .41 .54 .48 .49 .55 / like the digit 6 whose bowl stays open
11282 / G M .77 1.07 C .31 1.08 .08 .81 .08 .52 C .08 .19 .23 .05 .50 .05 C .73 .05 .85 .12 .85 .26 C .85 .38 .75 .44 .60 .44 M .41 .73 C .46 .75 .52 .76 .60 .76 C .74 .76 .82 .72 .82 .62 C .82 .50 .74 .44 .51 .44 L .60 .44 / a tall open curve whose foot turns up into a small digit 3 inside
11283 / G M .08 .34 L .07 .50 C .07 .79 .23 .94 .51 .94 C .81 .94 .98 .78 .98 .50 L .95 .34 / an arch that stays above the line
11284 / G M .03 .90 C .12 .93 .19 .94 .28 .94 C .51 .94 .64 .81 .64 .61 C .64 .38 .43 .12 .10 .12 M .10 .12 C .31 .21 .48 .05 .77 .05 D .10 .12 1.35 / like the digit 2 with a round dot at its foot
11285 / G M .39 .94 L .92 .92 M .74 .93 L .72 .42 C .72 .19 .65 .05 .51 .05 C .37 .05 .20 .21 .05 .39 M .72 .42 C .72 .19 .78 .05 .99 .05 / a stem under a short bar, whose foot spreads into a long hook to the left and a short one to the right
11286 / G M .05 .95 C .18 .92 .28 .84 .28 .72 C .28 .55 .17 .45 .02 .45 M .53 1.01 C .56 .88 .57 .73 .57 .50 C .57 .19 .60 .07 .78 .04 / a small bow open at the left, and a stem whose foot turns to the right
11288 / G M .08 1.00 C .07 .90 .07 .84 .07 .79 C .07 .64 .14 .55 .25 .55 C .40 .55 .49 .67 .52 1.00 M .50 .82 C .49 .64 .55 .55 .68 .55 C .83 .55 .91 .69 .94 1.00 M .94 1.00 L .92 .50 C .92 .15 .97 .07 1.13 .04 / two cups side by side, the right one on a stem whose foot turns to the right
1128A / G M .19 .47 C .11 .39 .07 .32 .07 .22 C .07 .11 .14 .05 .25 .05 C .48 .05 .57 .31 .69 .58 C .82 .85 .91 .94 1.06 .94 C 1.15 .94 1.23 .92 1.30 .90 / a long leaning S whose foot curls up at the left
1128B / G W .8 M .05 .81 C .37 .59 .62 .41 .62 .22 C .62 .11 .55 .04 .43 .04 C .31 .04 .23 .11 .23 .24 C .23 .41 .55 .67 .95 .92 M .08 1.05 L .36 1.30 M .42 .87 L .72 1.13 / a loop whose two arms cross and rise, with two short slanting strokes between the arms
1128C / G W .8 M .15 .92 C .25 .94 .35 .93 .42 .93 C .55 .93 .62 .85 .62 .75 C .62 .62 .51 .52 .28 .52 M .28 .52 C .52 .52 .64 .42 .64 .27 C .64 .12 .51 .05 .32 .05 C .19 .05 .11 .09 .03 .15 M .61 .84 C .67 .88 .71 .88 .77 .88 C .89 .88 .92 .81 .92 .68 C .92 .19 .94 .07 1.15 .04 / like the digit 3 with a stem at its upper right, whose foot turns to the right
1128D / G W .8 M .04 .87 C .12 .92 .20 .94 .29 .94 C .48 .94 .58 .82 .58 .62 C .58 .36 .42 .13 .15 .13 M .15 .13 C .29 .13 .51 .08 .75 -.02 D .15 .13 1.35 M .54 .79 C .86 .72 1.19 .47 1.19 .28 C 1.19 .16 1.12 .10 1.03 .10 C .92 .10 .86 .16 .86 .27 C .86 .48 1.22 .69 1.55 .92 / like the digit 2 with a round dot at its foot, joined to a loop whose two arms cross
1128F / G W .8 M .02 .92 C .12 .94 .19 .94 .27 .94 C .40 .94 .47 .86 .47 .75 C .47 .63 .37 .56 .13 .56 M .13 .56 C .38 .56 .49 .47 .49 .35 C .49 .21 .35 .11 .10 .11 M .10 .11 C .31 .18 .51 .04 .77 .02 D .10 .11 1.35 M .46 .84 C .52 .88 .56 .88 .62 .88 C .74 .88 .77 .81 .77 .68 C .77 .31 .77 .21 1.00 .16 / like the digit 3 with a round dot at its foot, and a short stem at its upper right
11290 / G M .04 .94 L .75 .92 M .43 .93 C .18 .84 .07 .62 .07 .42 C .07 .18 .22 .05 .46 .05 C .62 .05 .73 .07 .82 .11 / a bar with a big curve like Latin C hanging from it
11291 / G M .72 .94 C .31 .96 .07 .73 .07 .42 C .07 .18 .19 .05 .42 .05 C .62 .05 .72 .15 .72 .28 C .72 .41 .66 .49 .55 .49 C .43 .49 .37 .38 .38 .23 L .42 .05 / like the digit 6 with a small ring at its foot
11292 / G M .05 .33 C .23 .12 .32 .05 .43 .05 C .57 .05 .62 .19 .71 .50 C .81 .85 .88 .94 1.06 .94 C 1.15 .94 1.23 .92 1.30 .90 / a long leaning S with a pointed foot at the left
11293 / G M .05 .76 C .17 .87 .29 .94 .46 .94 C .75 .94 .92 .73 .92 .47 C .92 .27 .80 .12 .64 .03 M .28 .52 L .73 .86 M .45 .31 L .89 .65 / a big bow open at the left, with two slanting strokes inside
11294 / G M .01 .94 C .23 .94 .35 .85 .35 .65 C .35 .50 .31 .42 .31 .30 C .31 .13 .42 .05 .63 .05 C .92 .05 1.07 .23 1.07 .53 C 1.07 .70 1.00 .80 .88 .80 C .75 .80 .67 .70 .67 .58 C .67 .41 .81 .30 1.02 .28 / a stem with a hook at its top left, whose foot runs up into a tall ring
11295 / G M .06 .84 C .11 .58 .08 .35 .12 .15 C .15 .08 .19 .05 .28 .03 M .43 1.01 C .48 .81 .47 .65 .47 .46 C .47 .15 .49 .08 .69 .05 M .81 1.01 C .85 .81 .85 .65 .85 .46 C .85 .15 .87 .08 1.07 .05 / three stems side by side whose feet turn to the right, the first one shorter
11296 / G M .05 .88 C .15 .92 .25 .94 .34 .94 C .51 .94 .62 .87 .62 .74 C .62 .59 .49 .52 .19 .52 M .19 .52 C .51 .52 .65 .42 .65 .28 C .65 .13 .52 .05 .31 .05 C .19 .05 .10 .06 .02 .08 / like the digit 3
11297 / G W .8 M .02 .94 C .22 .94 .32 .84 .36 .67 M .91 .95 L .54 .79 C .40 .73 .34 .65 .34 .56 C .34 .44 .42 .39 .57 .39 C .69 .39 .78 .47 1.05 .58 M .57 .39 C .71 .38 .76 .30 .76 .21 C .76 .12 .71 .05 .63 .02 / a bowl that opens to the right with two long arms, a hook at its upper left and a small tail below
11298 / G M .05 .76 C .14 .87 .22 .93 .32 .93 C .42 .93 .48 .87 .48 .78 C .48 .67 .42 .59 .32 .51 M .45 .67 C .52 .73 .58 .75 .67 .75 C .77 .75 .82 .70 .82 .61 C .82 .44 .62 .32 .62 .17 C .62 .08 .68 .04 .78 .04 C .89 .04 .95 .10 1.02 .18 / two arches one after the other, stepping down to the right, the second with a long foot that curls up
11299 / G M .73 .92 L .09 .94 L .08 .58 C .06 .36 .14 .28 .28 .28 C .46 .28 .62 .41 .65 .72 M .65 .72 C .63 .46 .62 .19 .71 .05 / a box open at the upper right, under a bar, with a tail at its lower right
1129A / G M .01 .93 C .38 .92 .59 .73 .59 .47 C .59 .25 .46 .13 .30 .03 M .11 .37 L .49 .71 / a big bow open at the left, with one slanting stroke inside
1129B / G M .09 1.00 C .07 .92 .07 .85 .07 .79 C .07 .62 .15 .52 .29 .52 C .51 .52 .62 .69 .65 1.00 M .65 1.00 L .62 .50 C .62 .15 .66 .07 .85 .04 / a cup on a stem whose foot turns to the right, like the digit 4 with a round bowl
1129C / G M .05 .84 C .11 .90 .15 .93 .22 .93 C .32 .93 .37 .85 .37 .75 L .36 .53 C .36 .36 .43 .29 .55 .29 C .77 .29 .88 .48 .92 .92 M .92 .92 L .90 .50 C .90 .15 .95 .07 1.12 .04 / a cup whose left side bends over at the top, on a stem whose foot turns to the right
1129D / G M .45 .93 C .23 .87 .07 .81 .07 .68 C .07 .59 .15 .56 .26 .56 L .44 .59 M .31 .56 C .22 .48 .17 .39 .17 .27 C .17 .16 .23 .11 .35 .11 C .62 .11 .92 .50 .94 1.00 M .94 1.00 L .94 .50 C .94 .15 .97 .07 1.15 .04 / like the Greek letter epsilon, joined at its foot to a tall stem whose foot turns to the right
1129F / G M .03 .88 C .12 .92 .22 .94 .31 .94 C .45 .94 .52 .87 .52 .78 C .52 .65 .42 .55 .17 .53 M .32 .56 C .52 .57 .62 .47 .62 .33 C .62 .15 .46 .04 .20 .04 D .17 .53 1.1 / like the digit 3 with a dot at the end of its middle stroke
112A0 / G M .01 .94 C .25 .94 .36 .85 .35 .65 L .30 .16 M .34 .59 C .38 .70 .49 .80 .65 .80 C .85 .80 .91 .70 .91 .55 L .89 .38 C .89 .13 .94 .07 1.12 .04 / like Latin n with a hook at its top left and a foot that turns to the right
112A1 / G M .77 .95 C .38 .95 .07 .93 .07 .73 C .07 .62 .14 .57 .29 .57 M .28 .57 C .13 .55 .08 .45 .08 .36 C .08 .25 .15 .22 .28 .22 C .50 .22 .68 .36 .76 .58 M .77 .95 L .75 .42 C .75 .13 .80 .07 .97 .04 / like the digit 8 whose right side is a tall stem that closes it, with a foot that turns to the right
112A2 / G M .05 .87 C .38 .64 .62 .44 .62 .23 C .62 .11 .55 .05 .43 .05 C .30 .05 .23 .11 .23 .23 C .23 .44 .54 .72 .96 .96 / a loop whose two arms cross and rise
112A3 / G M .04 .85 C .14 .90 .23 .94 .35 .94 C .65 .94 .82 .73 .82 .47 C .82 .27 .72 .13 .54 .03 M .35 .44 C .54 .58 .69 .70 .97 .99 / a big bow open at the left, crossed by a long slanting stroke
112A4 / G M .53 .93 C .25 .95 .07 .87 .07 .72 C .07 .58 .17 .52 .31 .52 L .55 .52 M .40 .52 C .25 .52 .15 .39 .15 .27 C .15 .12 .28 .05 .51 .05 C .71 .05 .83 .12 .94 .22 / like the Greek letter epsilon with a long foot
112A5 / G M .05 .67 C .12 .79 .22 .85 .31 .85 C .45 .85 .52 .76 .52 .64 C .52 .50 .43 .38 .28 .25 M .96 .99 L .51 .52 M .52 .53 C .77 .55 .87 .47 .87 .33 C .87 .19 .78 .10 .71 .02 / two arches one after the other, stepping down to the right, with a long stroke that rises from where they meet
112A6 / G M .65 .94 C .31 .85 .16 .75 .16 .62 C .16 .53 .23 .50 .34 .50 C .42 .50 .46 .52 .54 .52 C .71 .52 .77 .44 .77 .32 C .77 .13 .60 .05 .34 .05 C .19 .05 .11 .07 .02 .09 / like Latin S
112A7 / G M .05 .71 C .14 .82 .23 .93 .37 .93 C .49 .93 .55 .85 .55 .75 C .55 .62 .48 .52 .37 .42 M .52 .61 C .60 .65 .66 .65 .73 .65 C .85 .65 .89 .56 .89 .45 C .89 .31 .77 .18 .63 .05 M .89 .45 C .95 .19 1.08 .05 1.20 .05 C 1.31 .05 1.37 .08 1.45 .15 / two arches one after the other, stepping down to the right, with a tail from the second that curls up at the right
112A8 / G W .8 M .09 .92 C .17 .93 .25 .94 .32 .94 C .48 .94 .55 .87 .55 .76 C .55 .62 .42 .48 .21 .48 M .21 .48 C .48 .48 .59 .42 .59 .30 C .59 .13 .48 .05 .31 .05 C .19 .05 .12 .08 .03 .11 M .48 .55 C .63 .58 .69 .58 .75 .58 C .86 .58 .89 .52 .89 .41 C .90 .23 .89 .15 .98 .10 / like the digit 3 with a small arch at its middle right
112A9 / G D .14 .72 1.3 D .23 .24 1.3 / a sign that ends a section: two dots, the lower one a little to the right
""")
ABOUT = "Multani letters are as tall as capitals and stand side by side without joining. The script has no vowel signs, so consonants are written alone."
alphabet(globals(), FORMS, words=NOTES, bold=0.8, high=0.95, depth=0.35, pairs=lambda a, b: False)
METRICS = (1010, -410)
_l = [chr(u) for u in FORMS]
_words = " ".join("".join(_l[(i * a + b) % len(_l)] for a, b in ((1, 0), (7, 3), (5, 1), (3, 2))[:2 + i % 3]) for i in range(len(_l)))
QA = dict(
    code="Mult", ocr=None, letters=[c for c in _l if c not in ""], words=_words, ref="𑊄",
    trusted=["npm/noto-sans-multani"], pointed=_words, room=(-560, 1330))
ACCEPTED = {"where two strokes meet": "𑊄𑊍𑊏𑊘𑊟"}      # looked at zoomed in (qa_zoom.py)
