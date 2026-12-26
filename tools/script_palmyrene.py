"""Arbux Palmyrene: original drawings for the Aramaic of Palmyra in Syria. A preview until specialists approve it.

Round pen strokes with curling feet. Drawn with tools/alphabet.py. What every character must look like: docs/scripts/palmyrene.txt.
"""
from alphabet import alphabet, table

SCRIPT = dict(tag="palm", lang="arc-Palm", rtl=True)
GALLERY = ("Middle East", "Aramaic of Palmyra, in Syria", "𐡕𐡃𐡌𐡅𐡓")
FORMS, NOTES = table("""
10860 / G M .10 .78 C .31 .47 .54 .22 .77 .04 M .22 .62 C .02 .41 .02 .10 .18 .10 C .28 .10 .31 .13 .33 .18 M .62 .78 C .61 .62 .55 .50 .46 .38 / like Hebrew alef: a falling stroke, a curl at its left and a short arm at its upper right
10861 / G M .17 .78 C .22 .70 .28 .70 .35 .70 C .46 .70 .51 .76 .58 .76 C .64 .73 .70 .27 .70 .13 C .70 .05 .62 .05 .51 .05 L .05 .07 / a square gate open at the left, with a hollow top and a long foot
10862 / G M .17 .78 C .22 .64 .24 .52 .23 .44 C .22 .25 .17 .13 .05 .02 M .23 .42 C .31 .22 .46 .12 .65 .04 / a stem that parts into two bowed legs
10863 / G M .06 .78 C .06 .59 .15 .53 .29 .53 C .43 .53 .49 .59 .49 .78 L .49 .58 C .52 .35 .60 .19 .66 .02 / a cup whose right side is a long leg, like the digit 4 with a round corner
10864 / G M .06 .73 C .23 .55 .42 .42 .62 .39 M .58 .78 C .58 .46 .69 .23 .77 .02 M .60 .38 C .43 .33 .32 .16 .28 .02 / a leaning stem that two strokes reach from the left, the lower one like a leg
10865 / G M .08 .59 C .03 .73 .11 .78 .26 .78 C .38 .78 .43 .72 .46 .55 C .49 .35 .52 .19 .55 .04 / a round hook like the digit 7
10866 / G M .06 .78 C .06 .46 .12 .19 .20 .02 / a plain stem, a little bowed
10867 / G M .14 .78 C .15 .58 .25 .35 .25 .19 C .25 .01 .14 .02 .05 .06 M .23 .41 C .38 .52 .49 .45 .62 .37 M .58 .78 C .58 .42 .69 .19 .77 .02 / like Latin H with a bowed bar and leaning legs; the left foot turns to the left
10868 / G M .37 .78 C .17 .62 .06 .41 .06 .24 C .06 .10 .12 .04 .26 .04 C .40 .04 .48 .10 .48 .22 C .48 .35 .42 .39 .28 .38 / like the digit 6
10869 / G M .05 .45 C .17 .61 .26 .70 .34 .70 C .43 .70 .54 .58 .64 .42 / a small arch in the middle of the height
1086A / G M .11 .78 C .12 .62 .20 .56 .34 .56 C .46 .56 .52 .62 .54 .78 C .57 .58 .61 .45 .61 .30 C .61 .12 .51 .04 .32 .04 C .20 .04 .11 .07 .05 .12 / a cup over a second cup that is open at the left, like Latin y with a wide foot
1086B / G M .06 .99 C .06 .73 .08 .39 .18 .39 C .28 .39 .31 .47 .41 .47 C .48 .47 .52 .35 .52 .22 C .52 .10 .45 .05 .27 .05 / a tall stem whose foot turns to the right into a hook
1086C / G M .26 .77 C .37 .62 .54 .62 .71 .62 C .68 .42 .83 .35 .83 .18 C .83 .02 .62 -.02 .50 .12 M .32 .68 C .38 .27 .20 .08 .05 .04 / two legs under a hollow roof: the left one leans out, the right one curls inward at its foot
1086D / G M .40 .78 L .26 .78 C .11 .78 .05 .70 .05 .59 C .05 .38 .36 .48 .36 .33 C .36 .15 .34 -.04 .35 -.18 / a hook open at the right, on a stem that goes below the line
1086E / G M .27 .78 C .26 .54 .38 .35 .38 .18 C .38 -.04 .18 -.02 .05 .06 / a stem whose foot turns to the left, like Latin J
1086F / G M .04 .75 C .12 .73 .18 .64 .22 .50 L .25 .53 L .38 .78 C .40 .56 .60 .48 .60 .27 C .60 -.01 .23 -.01 .05 .12 / a small zigzag at the top left, whose right side runs down into a wide bowl open at the left
10870 / G M .10 .78 C .12 .62 .18 .52 .34 .52 M .52 .78 C .38 .48 .20 .22 .05 .02 / like Latin Y with a long leaning stem and a round left arm
10871 / G M .21 .48 L .11 .78 L .45 .78 C .54 .78 .54 .73 .55 .64 C .55 .39 .62 .27 .62 .15 C .62 .02 .42 .05 .05 .07 / a square gate open at the left, with a long foot, whose top turns down at the left
10872 / G M .22 .78 C .22 .42 .28 .27 .28 .10 C .28 -.13 .12 -.13 .05 -.08 M .25 .44 L .60 .44 M .62 .78 C .58 .42 .57 .15 .73 .15 / like Latin H: the left leg goes below the line and turns to the left, the right one ends in a small hook
10873 / G M .06 .78 C .09 .58 .14 .35 .14 .19 C .14 .08 .09 .04 .05 .02 M .07 .77 C .15 .65 .26 .62 .38 .62 C .52 .62 .63 .65 .72 .77 C .72 .48 .83 .35 .83 .19 C .83 -.01 .63 -.01 .55 .09 / two legs under a hollow roof that turn to the left at their feet
10874 / G M .06 .78 C .06 .59 .15 .54 .29 .54 C .43 .54 .49 .59 .49 .78 L .49 .58 C .52 .35 .60 .19 .66 .02 D .28 .87 .9-1 / a cup whose right side is a long leg, with a dot above the cup
10875 / G M .05 .78 C .11 .42 .20 .15 .28 .05 C .46 .08 .72 .27 .88 .44 M .50 .68 C .45 .58 .34 .48 .18 .44 / like Latin V whose left side stands up, with a short stroke inside
10876 / G M .18 .78 C .18 .58 .29 .35 .29 .19 C .29 .02 .15 -.01 .05 .08 M .27 .36 C .32 .50 .42 .58 .51 .58 C .66 .58 .69 .35 .74 .11 / like Latin h whose left foot turns to the left
10877 / G W .5 M .40 .55 C .26 .56 .17 .45 .05 .34 C .18 .28 .32 .28 .40 .30 M .40 .50 C .38 .59 .46 .65 .54 .65 C .62 .65 .68 .59 .68 .53 C .68 .45 .65 .42 .58 .42 C .65 .42 .68 .36 .68 .30 C .68 .22 .62 .18 .54 .18 C .46 .18 .38 .22 .40 .35 M .68 .40 C .72 .32 .82 .32 .88 .32 C .97 .32 1.00 .39 .98 .49 / an ornament that points left: a leaf, three small bows and a tail
10878 / G W .5 M .63 .55 C .80 .53 .91 .52 .98 .49 C .88 .39 .77 .30 .63 .29 M .63 .50 C .65 .59 .57 .65 .49 .65 C .42 .65 .35 .59 .35 .53 C .35 .45 .38 .42 .45 .42 C .38 .42 .35 .36 .35 .30 C .35 .22 .42 .18 .49 .18 C .57 .18 .65 .22 .63 .35 M .34 .40 C .31 .48 .25 .49 .17 .49 C .08 .49 .05 .42 .06 .33 / an ornament that points right: a leaf, three small bows and a tail
10879 / G M .16 .78 C .17 .42 .17 .12 .05 -.02 / a stem that leans to the left at its foot, the number one
1087A / G M .16 .78 C .17 .42 .17 .12 .05 -.02 M .42 .78 C .43 .50 .43 .27 .36 .12 / two stems, the left one longer, the number two
1087B / G M .16 .78 C .17 .42 .17 .12 .05 -.02 M .42 .78 C .43 .50 .43 .27 .36 .12 M .68 .78 C .69 .50 .69 .27 .62 .12 / three stems, the left one longest, the number three
1087C / G M .16 .78 C .17 .42 .17 .12 .05 -.02 M .42 .78 C .43 .50 .43 .27 .36 .12 M .68 .78 C .69 .50 .69 .27 .62 .12 M .94 .78 C .95 .50 .95 .27 .88 .12 / four stems, the left one longest, the number four
1087D / G M .07 .78 C .11 .62 .18 .56 .29 .56 C .40 .56 .46 .61 .54 .78 C .38 .50 .20 .24 .05 .04 / like Latin Y with a long leaning stem and a round left arm, the number five
1087E / G M .04 .53 L 1.23 .53 C 1.32 .53 1.37 .48 1.37 .42 C 1.37 .32 1.29 .28 1.17 .28 C 1.03 .28 .98 .23 1.08 .16 / a long level bar whose right end curls down and back, the number ten
1087F / G M .16 .56 C .06 .62 .09 .78 .23 .78 C .34 .78 .39 .72 .39 .62 C .39 .53 .32 .47 .25 .42 C .38 .39 .44 .32 .44 .22 C .44 .10 .35 .05 .26 .05 C .12 .05 .06 .10 .06 .18 / like the digit 3 with a curl at its top, the number twenty
""")
ABOUT = "Palmyrene letters are round pen strokes with curling feet, a little lower than capitals, written from right to left. Two ornaments stand between texts, and the last seven signs are numbers."
alphabet(globals(), FORMS, words=NOTES, bold=0.72, depth=0.35, pairs=lambda a, b: False)
METRICS = (1010, -410)
_l = [chr(u) for u in FORMS]
_words = " ".join("".join(_l[(i * a + b) % len(_l)] for a, b in ((1, 0), (7, 3), (5, 1), (3, 2))[:2 + i % 3]) for i in range(len(_l)))
QA = dict(
    code="Palm", ocr=None, letters=[c for c in _l if c not in ""], words=_words, ref="𐡫",
    trusted=["npm/noto-sans-palmyrene"], pointed=_words, room=(-560, 1330))
ACCEPTED = {"a sharp corner in bold, drawn like the corners of Arbux Sans's Z, N and M": "𐡠𐡱𐡳𐡸", "where two strokes meet": "𐡷"}      # looked at zoomed in (qa_zoom.py)
