"""Arbux Nag Mundari: original drawings for the alphabet Rohidas Singh Nag made in 1982 for the Mundari language of India. A preview until native readers approve it.

Round, even letters; four marks change a sound (tools/alphabet.py). What every character must look like: docs/scripts/nagmundari.txt.
"""
from alphabet import alphabet, table

FORMS, NOTES = table("""
1E4D0 / G M.08 .86 C.16 .92 .26 .94 .36 .94 C.55 .94 .64 .84 .64 .73 C.64 .60 .54 .50 .36 .50 L.24 .50 M.36 .50 C.58 .50 .68 .42 .68 .28 C.68 .14 .56 .06 .36 .06 C.22 .06 .12 .10 .04 .18 / like the digit 3
1E4D1 / G W.75 M.36 .94 L.36 .10 L.21 .10 C.16 .24 .12 .36 .06 .48 L.82 .48 M.82 .94 L.82 .06 / two stems tied by a bar; the left one is shorter and its foot turns up to the bar's left end
1E4D2 / G M.06 .06 L.06 .60 C.06 .82 .18 .94 .37 .94 C.56 .94 .68 .82 .68 .60 L.68 .06 / a tall arch
1E4D3 / G M.10 .62 C.06 .69 .06 .74 .06 .78 C.06 .88 .13 .94 .23 .94 C.34 .94 .41 .87 .41 .76 L.41 .68 M.41 .76 C.41 .87 .48 .94 .58 .94 C.70 .94 .76 .84 .76 .70 C.76 .30 .06 .52 .06 .26 C.06 .12 .18 .06 .36 .06 C.54 .06 .66 .10 .78 .20 / two small arches at the top, then a sweep to the left and a bowl along the foot
1E4D4 / G M.06 .51 L.50 .51 C.64 .51 .70 .58 .70 .70 C.70 .86 .58 .94 .42 .94 C.20 .94 .06 .76 .06 .50 C.06 .22 .20 .06 .42 .06 C.56 .06 .66 .10 .74 .18 / like Latin e
1E4D5 / G M.08 .87 C.16 .92 .24 .94 .32 .94 C.48 .94 .56 .86 .56 .76 C.56 .64 .48 .59 .34 .59 L.22 .59 M.34 .59 C.54 .57 .63 .44 .63 .28 C.63 .14 .48 .06 .30 .06 C.14 .06 .06 .11 .06 .20 C.06 .28 .14 .32 .26 .32 L.84 .32 L.84 .06 / like the digit 3 whose foot loops round into a bar that steps down at the right
1E4D6 / G M.06 .94 L.06 .54 C.06 .40 .14 .33 .25 .33 C.37 .33 .44 .40 .44 .54 L.44 .94 M.44 .54 C.44 .40 .52 .33 .63 .33 C.76 .33 .84 .42 .84 .56 M.84 .94 L.84 .06 / like Latin w with a long right stem
1E4D7 / G M.74 .80 C.66 .90 .56 .94 .44 .94 C.22 .94 .08 .82 .08 .66 C.08 .52 .18 .46 .40 .46 O.41 .26 .23 .20 M.50 .60 L.04 .22 / a C at the top and a ring at the foot, crossed by a short slanting stroke
1E4D8 / G M.53 .66 C.53 .84 .44 .94 .30 .94 C.14 .94 .06 .82 .06 .66 C.06 .48 .16 .39 .31 .39 C.42 .39 .50 .43 .53 .50 M.53 .66 L.53 .08 L.80 .22 / like Latin q with a tick to the right at its foot
1E4D9 / G M.02 .34 L.30 .48 C.20 .24 .28 .06 .52 .06 C.76 .06 .84 .28 .84 .52 C.84 .78 .76 .94 .60 .94 C.48 .94 .44 .86 .44 .76 C.44 .60 .58 .48 .84 .48 / a tick at the left, a deep cup, and a loop at the upper right
1E4DA / G W.85 M.07 .94 L.07 .84 C.07 .71 .14 .66 .24 .66 C.36 .66 .46 .72 .53 .82 M.60 .94 C.50 .60 .46 .06 .22 .06 C.11 .06 .06 .12 .06 .20 C.06 .36 .22 .42 .46 .42 C.70 .42 .93 .36 .93 .20 C.93 .11 .88 .06 .80 .06 C.70 .06 .65 .12 .65 .22 C.65 .36 .72 .44 .80 .56 / like Latin y at the top, on a wide arch that ends in a loop at both sides of the foot
1E4DB / G M.52 .87 C.44 .92 .36 .94 .28 .94 C.14 .94 .06 .87 .06 .76 C.06 .64 .14 .56 .28 .56 L.40 .56 M.28 .56 C.14 .56 .06 .46 .06 .34 C.06 .22 .16 .15 .30 .15 C.50 .15 .64 .22 .77 .38 M.77 .94 L.77 .06 / like the digit 3 turned around, tied at its foot to a tall stem at the right
1E4DC / G M.06 .94 L.06 .50 C.06 .22 .18 .06 .40 .06 C.64 .06 .74 .26 .74 .54 C.74 .80 .66 .94 .50 .94 C.38 .94 .34 .86 .34 .76 C.34 .60 .48 .48 .74 .48 / a deep cup with a loop at the upper right
1E4DD / G O.47 .5 .36 .44 M.02 .53 L.92 .53 / a ring with a bar through the middle that sticks out at both sides
1E4DE / G M.04 .94 L.50 .48 C.58 .38 .62 .32 .62 .24 C.62 .13 .52 .06 .37 .06 C.22 .06 .12 .13 .12 .24 C.12 .32 .16 .38 .24 .46 L.70 .94 / two strokes that cross, with a loop at the foot
1E4DF / G M.08 .87 C.16 .92 .24 .94 .34 .94 C.58 .94 .70 .78 .70 .50 C.70 .22 .58 .06 .34 .06 C.22 .06 .12 .10 .04 .18 / like Latin C facing left
1E4E0 / G M.18 .06 L.32 .78 C.34 .88 .28 .94 .20 .94 C.11 .94 .06 .88 .06 .80 C.06 .68 .14 .63 .28 .63 L.78 .63 C.62 .52 .50 .40 .50 .26 C.50 .13 .58 .06 .70 .06 C.80 .06 .88 .10 .94 .18 / a slanting stem with a small loop at its top, tied by a bar to a C at the lower right
1E4E1 / G O.35 .75 .24 .20 M.02 .53 L.68 .53 M.40 .53 C.20 .46 .07 .36 .07 .24 C.07 .12 .18 .06 .36 .06 C.50 .06 .60 .10 .70 .19 / a ring on a bar, with a C below the bar
1E4E2 / G M.06 .06 L.48 .94 L.90 .06 L.68 .06 C.54 .06 .47 .14 .47 .24 C.47 .38 .60 .48 .88 .74 / like Latin A without its bar, with a loop on its right leg
1E4E3 / G O.40 .75 .24 .20 M.02 .53 L.78 .53 O.40 .28 .32 .22 / like the digit 8 with a bar through its waist
1E4E4 / G M.62 .87 C.54 .92 .44 .94 .35 .94 C.17 .94 .07 .86 .07 .74 C.07 .60 .18 .52 .34 .52 L.46 .52 M.34 .52 C.16 .52 .06 .42 .06 .29 C.06 .14 .18 .06 .36 .06 C.50 .06 .60 .10 .70 .19 / like the digit 3 turned around
1E4E5 / G M.06 .94 L.06 .34 C.06 .14 .14 .06 .28 .06 C.42 .06 .49 .14 .49 .32 L.49 .70 C.49 .86 .56 .94 .68 .94 C.80 .94 .86 .86 .86 .70 L.86 .06 / a cup and an arch side by side, sharing the middle stem
1E4E6 / G W .9 M .02 .34 L .28 .48 C .18 .22 .24 .06 .38 .06 C .50 .06 .57 .14 .57 .28 L .57 .40 e 0+1 M .57 .28 C .57 .14 .64 .06 .74 .06 C .90 .06 .96 .26 .96 .50 C .96 .76 .90 .94 .74 .94 C .62 .94 .56 .86 .56 .76 C .56 .60 .68 .50 .96 .50 / a tick at the left, two small cups along the foot, and a loop at the upper right
1E4E7 / G M.04 .94 L.36 .58 C.44 .46 .45 .36 .45 .28 C.45 .14 .38 .06 .26 .06 C.14 .06 .06 .15 .06 .32 C.06 .64 .28 .94 .50 .94 C.64 .94 .72 .86 .72 .66 L.72 .06 / an arch whose left leg loops at the foot and crosses itself to the upper left
1E4E8 / G M.02 .94 L.14 .94 L.47 .06 L.80 .94 L.92 .94 / like Latin V with a short bar out from each end
1E4E9 / G M.02 .94 L.26 .94 C.18 .82 .15 .72 .15 .62 C.15 .44 .26 .33 .42 .33 C.56 .33 .68 .42 .68 .60 M.68 .94 L.68 .06 / a stem at the right, joined to a cup with a short bar at its upper left
1E4EA / G M.06 .68 C.10 .84 .22 .94 .36 .94 C.54 .94 .62 .82 .62 .64 C.62 .28 .46 .06 .24 .06 C.14 .06 .09 .12 .09 .20 C.09 .30 .17 .36 .27 .36 C.50 .36 .56 .06 .80 .06 L.91 .06 M.91 .94 L.91 .06 / like a round digit 2 with a loop at its foot, tied to a tall stem at the right
1E4EB / G O.26 .76 .20 .18 M.26 .58 L.64 .58 M.38 .58 C.16 .44 .06 .34 .06 .24 C.06 .12 .16 .06 .32 .06 C.46 .06 .56 .10 .66 .19 / a small ring with a short bar to the right, and a C below it
1E4F0 / G M.06 .06 L.06 .94 L.60 .94 L.60 .06 Z / the digit 0: a box
1E4F1 / G M.06 .94 L.06 .06 / the digit 1: an upright stroke
1E4F2 / G M.06 .94 L.06 .06 L.60 .06 / the digit 2: like Latin L
1E4F3 / G M.02 .94 L.66 .94 L.06 .06 L.68 .06 / the digit 3: like Latin Z
1E4F4 / G M.06 .06 L.06 .94 L.39 .46 L.72 .94 L.72 .06 / the digit 4: like Latin M
1E4F5 / G M.02 .94 L.62 .94 L.62 .50 L.06 .50 L.06 .06 L.68 .06 / the digit 5: like the digit 2 drawn with square corners
1E4F6 / G M.06 .06 L.06 .94 L.66 .94 / the digit 6: like Greek capital gamma
1E4F7 / G M.60 .94 L.60 .50 L.06 .50 L.06 .06 / the digit 7: a stem down, a bar to the left and a stem down
1E4F8 / G M.06 .94 L.06 .50 L.60 .50 L.60 .06 / the digit 8: a stem down, a bar to the right and a stem down
1E4F9 / G M.02 .94 L.64 .94 L.64 .06 / the digit 9: a bar at the top and a stem down from its right end
""")
MARKS_ = {
    0x1E4EC: ("top", "D0 .08", "a dot above the letter: a nasal sound"),
    0x1E4ED: ("top", "M-.10 .02 L.10 .18", "a rising stroke above the letter: a stressed or rising sound"),
    0x1E4EE: ("bot", "D0 -.08", "a dot below the letter"),
    0x1E4EF: ("top", "M-.24 .03 C-.20 .16 -.12 .16 -.04 .11 C.05 .05 .16 .03 .21 .18", "a wavy line above the letter: a long sound")}
ABOUT = "Nag Mundari letters stand on the line and are as tall as capitals. Four marks above or below a letter change its sound."
alphabet(globals(), FORMS, words=NOTES, marks=MARKS_)
QA = dict(
    code="Nagm", ocr=None, letters=[chr(u) for u in FORMS], words="𞓧𞓟𞓨𞓜𞓕𞓣𞓚 𞓐𞓑𞓒 𞓓𞓔𞓖 𞓗𞓘𞓙 𞓛𞓝𞓞 𞓠𞓡𞓢 𞓤𞓥𞓦 𞓩𞓪𞓫", ref="𞓒",
    trusted=["npm/noto-sans-nag-mundari"], marks=[chr(u) for u in MARKS_], joined=False, pointed="𞓧𞓟𞓨𞓜𞓕𞓣𞓚 𞓐𞓬𞓑𞓒 𞓓𞓭𞓔𞓖 𞓗𞓘𞓮𞓙 𞓛𞓯𞓝𞓞 𞓠𞓡𞓢 𞓤𞓥𞓦 𞓩𞓪𞓫 𞓱𞓲𞓳 𞓴𞓵𞓶 𞓷𞓸𞓹𞓰")
ACCEPTED = {"a sharp corner in bold, drawn like the corners of Arbux Sans's Z, N and M": "𞓑𞓘𞓚𞓠𞓢𞓩𞓳𞓴"}      # looked at zoomed in (qa_zoom.py)
