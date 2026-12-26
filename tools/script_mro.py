"""Arbux Mro: original drawings for the alphabet Menlay Murang made in the 1980s for the Mru language of Bangladesh and Burma. A preview until native readers approve it.

Plain shapes with square and round corners (tools/alphabet.py). What every character must look like: docs/scripts/mro.txt.
"""
from alphabet import alphabet, table

FORMS, NOTES = table("""
16A40 / ~C / like Latin C facing left
16A41 / G M.04 .06 L.70 .06 L.70 .94 / like Latin L facing left
16A42 / G M.06 .94 L.06 .06 L.72 .06 / like Latin L
16A43 / G M.64 .06 L.64 .70 C.64 .86 .53 .94 .35 .94 C.16 .94 .06 .84 .06 .69 C.06 .52 .16 .44 .35 .44 L.64 .44 / like the digit 9 with a straight stem
16A44 / G M.04 .06 L.80 .06 M.42 .06 L.42 .94 / like Latin T upside down
16A45 / ^V / like Latin V upside down
16A46 / G M.70 .92 C.58 .94 .46 .94 .35 .94 C.16 .94 .06 .84 .06 .69 C.06 .52 .16 .44 .35 .44 L.66 .44 L.66 .06 / a C at the top with a stem that drops from the end of its lower side
16A47 / G M.62 .94 L.06 .94 L.06 .06 L.62 .06 / a square bracket, open at the right
16A48 / G M.04 .94 L.68 .94 L.68 .06 / a bar at the top with a stem at its right end
16A49 / G M.04 .94 L.60 .94 L.60 .06 L.04 .06 / a square bracket, open at the left
16A4A / G M.06 .94 L.06 .06 L.64 .56 L.64 .06 / a tall stem, a slanting line up from its foot, and a short stem at the right
16A4B / =T / like Latin T
16A4C / G M.06 .94 L.06 .06 M.06 .52 L.50 .52 / a stem with a bar to the right at its middle
16A4D / =V / like Latin V
16A4E / G M.66 .94 L.66 .54 L.35 .54 C.16 .54 .06 .45 .06 .30 C.06 .14 .16 .06 .36 .06 C.48 .06 .58 .06 .70 .08 / a C at the foot with a short stem that rises from its upper end
16A4F / G M.37 .94 L.37 .06 M.02 .52 L.72 .52 D.10 .82 D.64 .82 D.10 .22 D.64 .22 / a cross with a dot in each corner
16A50 / G M.06 .06 L.06 .43 L.36 .43 C.55 .43 .66 .52 .66 .68 C.66 .85 .55 .94 .36 .94 C.24 .94 .14 .94 .03 .91 / like Latin P with a gap at the left
16A51 / G W.85 M.10 .94 L.56 .42 C.66 .28 .58 .06 .34 .06 C.16 .06 .06 .15 .06 .29 C.06 .43 .16 .50 .31 .50 C.42 .50 .50 .48 .56 .42 M.26 .76 C.46 .68 .74 .70 .82 .92 M.52 .94 L.52 .92 / a ring at the foot with a slanting line up to the left, and a cup with a short upright at the upper right
16A52 / G W.85 M.68 .55 L.38 .54 C.17 .54 .08 .62 .08 .74 C.08 .88 .20 .94 .37 .94 C.60 .94 .72 .82 .72 .62 C.72 .30 .48 .06 .22 .06 C.11 .06 .05 .12 .05 .20 C.05 .29 .13 .34 .24 .34 C.46 .34 .58 .06 .80 .06 C.92 .06 1.02 .14 1.06 .24 / a ring at the top whose right side sweeps down into a loop at the left, then runs along the foot to the right
16A53 / G W.85 M.70 .06 L.70 .62 C.70 .84 .58 .94 .39 .94 C.17 .94 .06 .82 .06 .65 C.06 .48 .16 .40 .30 .40 C.43 .40 .51 .46 .51 .54 C.51 .65 .36 .68 .07 .65 / a tall arch whose left side curls round into a loop
16A54 / G M.04 .94 L.86 .94 M.68 .94 L.68 .06 L.36 .06 C.15 .06 .06 .16 .06 .31 C.06 .47 .15 .56 .36 .56 L.68 .56 / a bar at the top on a stem with a round bowl at its left
16A55 / G M.76 .94 L.76 .06 M.76 .36 C.64 .44 .52 .48 .38 .48 C.16 .48 .06 .39 .06 .26 C.06 .13 .16 .06 .30 .06 C.40 .06 .48 .10 .53 .17 / a tall stem with a c at its left, joined at the middle
16A56 / G M.76 .94 L.76 .06 C.76 .17 .68 .22 .54 .22 L.24 .18 C.11 .18 .06 .26 .06 .39 C.06 .52 .12 .60 .25 .60 C.35 .60 .42 .56 .48 .48 / a tall stem with a wavy arm at its left that rises and curls over
16A57 / =C / like Latin C
16A58 / G M.06 .94 L.06 .06 M.06 .52 L.70 .52 L.70 .06 / like Latin h with square corners
16A59 / G M.06 .94 L.06 .06 / an upright line
16A5A / G M.04 .44 L.42 .06 L.42 .94 / a tall stem with a short slanting line that rises from its foot to the left
16A5B / G M.06 .94 L.06 .80 C.06 .61 .18 .52 .37 .52 C.56 .52 .68 .60 .68 .74 M.68 .94 L.68 .06 D.37 .88 / a cup with a dot inside, its right side a tall stem
16A5C / G M.06 .94 C.06 .77 .16 .69 .35 .69 C.54 .69 .64 .75 .64 .88 M.64 .94 L.64 .33 C.64 .15 .53 .06 .35 .06 C.16 .06 .06 .14 .06 .27 C.06 .41 .16 .49 .35 .49 C.50 .49 .60 .44 .64 .36 / a cup at the top and a ring at the foot, joined by a stem at the right
16A5D / G O.35 .31 .29 .25 M.64 .94 L.64 .31 / like Latin d
16A5E / G M .62 .06 L .30 .06 C .13 .06 .06 .17 .06 .34 C .06 .53 .15 .62 .34 .62 L .60 .62 e 0+1 M .30 .44 C .30 .33 .38 .28 .50 .28 C .66 .27 .76 .36 .76 .53 L .76 .74 C .76 .88 .82 .94 .93 .94 C 1.05 .94 1.11 .87 1.11 .72 L 1.11 .06 b 0+1 / a C with a hook inside whose end rises, turns over and comes down as a tall stem at the right
16A60 / G O.42 .5 .36 .44 / the digit 0: a tall ring
16A61 / G W.85 M.06 .84 C.14 .92 .24 .94 .35 .94 C.56 .94 .66 .84 .66 .69 C.66 .50 .48 .37 .24 .37 C.11 .37 .05 .42 .05 .49 C.05 .57 .13 .61 .23 .61 C.37 .61 .43 .51 .43 .36 L.43 .06 M.26 .06 L.60 .06 / the digit 1: a round stroke that curls into a small loop, on a stem with a foot
16A62 / G W.8 M.58 .90 C.48 .94 .40 .94 .31 .94 C.14 .94 .06 .88 .06 .79 C.06 .68 .18 .67 .36 .65 C.54 .63 .62 .58 .62 .49 C.62 .37 .47 .33 .26 .33 C.11 .33 .04 .38 .04 .45 C.04 .53 .12 .57 .22 .57 C.44 .57 .55 .56 .54 .42 L.52 .06 / the digit 2: an S that curls into a small loop, on a stem
16A63 / G M.06 .84 C.12 .92 .20 .94 .30 .94 C.48 .94 .58 .83 .58 .67 C.58 .50 .46 .42 .28 .42 L.08 .48 L.46 .06 / the digit 3: a round stroke that turns back to the left, then a slanting line down to the right
16A64 / G M.56 .80 C.50 .90 .42 .94 .32 .94 C.14 .94 .06 .82 .06 .66 C.06 .48 .16 .40 .30 .40 C.42 .40 .50 .44 .56 .52 L.20 .06 / the digit 4: a C whose lower end turns into a slanting line down to the left
16A65 / G M.06 .17 C.14 .09 .24 .06 .35 .06 C.58 .06 .68 .24 .68 .54 C.68 .82 .56 .94 .37 .94 C.17 .94 .06 .84 .06 .69 C.06 .53 .17 .46 .33 .46 C.51 .46 .63 .53 .68 .65 / the digit 5: like the digit 9
16A66 / G M.48 .92 C.40 .94 .36 .94 .30 .94 C.14 .94 .06 .84 .06 .69 C.06 .52 .15 .44 .28 .44 C.40 .44 .49 .49 .54 .60 L.54 .24 C.54 .12 .60 .06 .72 .06 C.86 .06 .91 .13 .91 .27 / the digit 6: a C with a stem that drops from its lower end and swings up at the right
16A67 / G O.25 .70 .19 .24 O.63 .70 .19 .24 M.44 .70 L.44 .06 / the digit 7: two rings side by side on a stem
16A68 / G M.88 .84 C.82 .92 .76 .94 .67 .94 C.51 .94 .43 .84 .43 .70 C.43 .54 .51 .45 .63 .45 C.75 .45 .82 .49 .88 .56 L.64 .26 C.52 .11 .42 .06 .31 .06 C.15 .06 .06 .16 .06 .29 C.06 .39 .10 .47 .18 .53 / the digit 8: a small C at the upper right whose lower end sweeps down into a bigger one at the left
16A69 / G M.50 .89 C.42 .94 .37 .94 .31 .94 C.14 .94 .06 .85 .06 .71 C.06 .57 .16 .49 .29 .49 C.37 .49 .44 .51 .52 .57 C.36 .53 .28 .40 .28 .29 C.28 .13 .38 .06 .53 .06 C.88 .06 1.02 .50 1.06 .90 / the digit 9: a small C at the upper left on a wide curve that rises to the upper right
16A6E / G D.10 .12 M.42 .04 L.64 .24 / a dot and a short slanting line on the line: punctuation, the end of a sentence
16A6F / G D.10 .12 M.42 .04 L.64 .24 M.78 .04 L1.00 .24 / a dot and two short slanting lines on the line: punctuation, the end of a section
""")
SIGNS = {0x16A6E, 0x16A6F}
ABOUT = "Mro letters stand on the line and are as tall as capitals. Many are plain strokes with square corners, so which side is open is what tells them apart."
alphabet(globals(), FORMS, words=NOTES, pairs=lambda a, b: a not in SIGNS and b not in SIGNS, arms=(0x16A47, 0x16A69))
QA = dict(
    code="Mroo", ocr=None, letters=[chr(u) for u in FORMS if u not in SIGNS], words="𖩃𖩓𖩑 𖩀𖩆𖩁 𖩌𖩂𖩈 𖩐𖩆𖩊 𖩋𖩎𖩉 𖩇𖩍𖩏 𖩒𖩔𖩕 𖩖𖩗𖩘 𖩙𖩚𖩛 𖩜𖩝𖩞 𖩄𖩅𖩆", ref="𖩈",
    trusted=["npm/noto-sans-mro", "noto/NotoSansMro-Regular.ttf"], pointed="𖩃𖩓𖩑 𖩀𖩆𖩁 𖩌𖩂𖩈 𖩐𖩆𖩊 𖩋𖩎𖩉 𖩇𖩍𖩏 𖩒𖩔𖩕 𖩖𖩗𖩘 𖩙𖩚𖩛 𖩜𖩝𖩞 𖩄𖩅𖩆𖩮 𖩡𖩢𖩣 𖩤𖩥𖩦 𖩧𖩨𖩩𖩠𖩯")
ACCEPTED = {"a sharp corner in bold, drawn like the corners of Arbux Sans's Z, N and M": "𖩊𖩚𖩦", "where two strokes meet": "𖩥"}      # looked at zoomed in (qa_zoom.py)
