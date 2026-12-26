"""Arbux Warang Citi: original drawings for the alphabet Lako Bodra made in the 1940s for the Ho language of India. A preview until native readers approve it.

Angular capitals and rounder small letters with shapes of their own (tools/alphabet.py). What every character must look like: docs/scripts/warangciti.txt.
"""
from alphabet import alphabet, table

CAPITALS, CAP_NOTES = table("""
118A0 / G M.06 .94 L.43 .06 L.82 .94 / like Latin V
118A1 / G M.56 .94 L.28 .94 L.28 .06 L.02 .06 / a stem with a bar to the right at its top and a bar to the left at its foot
118A2 / G M.76 .94 L.25 .94 L.25 .06 M.02 .50 L.76 .50 / like Latin F whose lower bar crosses the stem
118A3 / G M.06 .94 L.06 .06 L.62 .06 / like Latin L
118A4 / G M.06 .94 L.38 .42 L.70 .94 M.38 .42 L.38 .06 L.04 .06 / like Latin Y with a bar to the left at its foot
118A5 / G M.46 .94 L.19 .94 L.19 .06 L.02 .06 M.95 .94 L.75 .94 L.75 .06 L.50 .06 M.19 .50 L.75 .50 / like Latin H; each stem has a bar to the right at its top and a bar to the left at its foot
118A6 / G M.78 .94 L.25 .94 L.25 .06 L.78 .06 M.02 .53 L.78 .53 / like Latin E whose middle bar crosses the stem
118A7 / G M.06 .94 L.06 .06 M.06 .68 L.50 .68 L.50 .33 L.73 .33 / a stem with a bar to the right that goes down in a step
118A8 / G M.06 .94 L.78 .94 L.42 .06 Z / a triangle that points down
118A9 / G M.02 .94 L.66 .94 L.06 .06 L.68 .06 / like Latin Z
118AA / G W .85 M .12 .80 L .12 .94 L .52 .94 L .24 .54 e 0+1 M .34 .63 C .56 .65 .68 .50 .68 .34 C .68 .16 .54 .06 .36 .06 C .16 .06 .06 .12 .06 .22 C .06 .32 .14 .38 .28 .38 L .40 .38 / like the digit 3 with a flat hooked top, its foot curling up inside
118AB / G M.06 .06 L.06 .84 L.67 .94 L.67 .06 / two stems under a slanting roof
118AC / G M.02 .06 L.61 .06 L.61 .94 L.08 .94 L.08 .49 L.80 .49 / a box open at the lower left, its middle bar sticking out at the right
118AD / G O.28 .33 .22 .27 O.72 .33 .22 .27 M.50 .94 L.50 .33 / two rings side by side with a tall stem between them
118AE / G M.64 .94 L.06 .94 L.06 .06 L.64 .06 M.06 .53 L.64 .53 / like Latin E
118AF / G M.36 .94 L.06 .94 L.06 .46 L.65 .46 M.65 .94 L.65 .06 / a stem at the right, joined to a square C at its left
118B0 / G M.06 .06 L.06 .76 C.06 .88 .12 .94 .24 .94 C.36 .94 .42 .88 .42 .74 L.42 .26 C.42 .12 .48 .06 .60 .06 C.72 .06 .77 .12 .77 .26 L.77 .94 / an arch and a cup side by side, sharing the middle stem
118B1 / G M.06 .06 L.06 .67 L.32 .75 C.38 .77 .40 .80 .40 .86 L.40 .94 / a short stem that steps up to the right
118B2 / G M.02 .06 L.74 .06 L.74 .28 M.24 .94 L.24 .06 / a tall stem on a bar whose right end turns up
118B3 / G M.05 .76 L.20 .52 M.12 .64 L.55 .94 L.55 .06 L.95 .27 / a stem with a slanting stroke at its upper left that ends in a short bar, and a tick to the right at its foot
118B4 / G M.06 .94 L.06 .34 C.06 .16 .16 .06 .40 .06 C.64 .06 .73 .16 .73 .34 L.73 .94 M.28 .68 L.73 .68 / a deep cup with a bar from its right side that does not reach the left
118B5 / G O.43 .5 .37 .44 / like Latin O
118B6 / G M.02 .06 L.57 .06 L.57 .94 L.06 .61 L.82 .06 / a stem on a bar, with a triangle at its left whose lower side runs on to the lower right
118B7 / G M.43 .94 L.06 .5 L.43 .06 L.80 .5 Z / a diamond
118B8 / G M.02 .94 L.17 .94 L.17 .32 C.17 .14 .28 .06 .46 .06 C.64 .06 .75 .14 .75 .32 L.75 .94 L.93 .94 / a deep cup with a short bar out from each side at the top
118B9 / G M.04 .94 L.44 .94 C.18 .82 .06 .62 .06 .40 C.06 .18 .18 .06 .38 .06 C.60 .06 .72 .18 .72 .40 L.72 .78 C.72 .90 .76 .94 .84 .94 C.92 .94 .95 .88 .95 .74 / a round cup with a flat bar at its upper left and a small hook at its upper right
118BA / G M.12 .94 C.56 .92 .75 .72 .75 .46 C.75 .20 .62 .06 .42 .06 C.22 .06 .11 .18 .11 .36 C.11 .54 .22 .63 .42 .63 M.02 .63 L.42 .63 / a big round stroke from the top that curls in at the left and ends in a short bar
118BB / G M.62 .94 L.10 .94 L.06 .50 C.16 .60 .26 .63 .36 .63 C.54 .63 .65 .54 .65 .36 C.65 .18 .54 .06 .34 .06 C.20 .06 .12 .08 .04 .14 / like the digit 5
118BC / G M.02 .94 L.76 .94 M.39 .94 L.39 .06 / like Latin T
118BD / G M.02 .94 L.20 .94 L.20 .32 C.20 .14 .30 .06 .47 .06 C.66 .06 .76 .14 .76 .32 L.76 .94 M.20 .56 L.76 .56 / a deep cup with a bar across its middle and a flag at its upper left
118BE / G M.02 .94 L.18 .94 L.18 .16 L.88 .06 M.18 .16 L.90 .80 / a stem with a flag at its top left and two slanting strokes from its foot to the right
118BF / G M.50 .94 L.24 .94 L.24 .06 L.02 .06 M.24 .50 C.32 .60 .44 .63 .56 .63 C.76 .63 .84 .52 .84 .38 C.84 .22 .78 .12 .70 .06 / like Latin h with a bar at the top and a bar to the left at its foot
""")
SMALLS, SMALL_NOTES = table("""
118C0 / G M.04 .93 C.16 .93 .20 .90 .22 .78 L.30 .26 C.33 .12 .38 .06 .47 .06 C.58 .06 .63 .12 .67 .24 L.87 .94 / like a round Latin v with a flag at the left
118C1 / G M.50 .94 C.34 .94 .28 .86 .28 .74 L.28 .26 C.28 .12 .22 .06 .04 .06 / a stem that turns right at the top and left at the foot
118C2 / G M.68 .94 L.48 .94 C.32 .94 .25 .86 .25 .72 L.25 .06 M.02 .45 L.68 .45 / like Latin f
118C3 / G M.08 .94 L.08 .28 C.08 .12 .16 .06 .36 .06 C.52 .06 .62 .08 .72 .13 / like Latin l with a round foot
118C4 / G M.04 .93 C.16 .93 .20 .90 .20 .78 L.20 .66 C.20 .50 .30 .44 .44 .44 C.62 .44 .80 .60 .80 .90 L.80 .28 C.80 .12 .66 .06 .44 .06 C.30 .06 .22 .08 .10 .14 / like Latin y with a flag at the left and a round foot
118C5 / G M.34 .94 C.18 .94 .11 .88 .11 .74 L.08 .10 L.82 .90 L.82 .24 C.82 .12 .74 .06 .58 .06 / like Cyrillic И with a hook to the right at the top left and one to the left at the foot
118C6 / G M.04 .86 C.14 .92 .28 .94 .40 .94 C.58 .94 .64 .86 .62 .70 L.54 .06 M.06 .45 L.82 .45 / like the digit 7 with a bar through its stem
118C7 / G M.04 .86 C.14 .92 .28 .94 .42 .94 C.58 .94 .64 .86 .62 .70 L.52 .06 / like the digit 7 with a round shoulder
118C8 / G M.04 .94 L.80 .94 M.08 .94 L.22 .26 C.26 .12 .32 .06 .41 .06 C.50 .06 .56 .12 .60 .26 L.74 .94 / a rounded triangle that points down
118C9 / G M.06 .86 C.18 .92 .30 .94 .42 .94 C.62 .94 .72 .86 .72 .74 C.72 .60 .58 .56 .38 .50 C.16 .44 .07 .36 .07 .24 C.07 .12 .20 .06 .42 .06 C.56 .06 .66 .08 .76 .15 / like Latin S turned around
118CA / G W.8 M.14 .91 C.24 .93 .32 .94 .38 .94 C.54 .94 .60 .88 .60 .77 C.60 .66 .52 .60 .38 .60 L.20 .60 M.38 .60 C.64 .60 .76 .48 .76 .33 C.76 .15 .62 .06 .38 .06 C.18 .06 .06 .12 .06 .21 C.06 .31 .18 .36 .38 .36 C.58 .36 .72 .34 .76 .30 / like the digit 3 whose foot curls in and closes a flat loop
118CB / G M.04 .06 C.12 .06 .16 .10 .16 .22 L.16 .66 C.16 .86 .26 .94 .46 .94 C.68 .94 .79 .84 .79 .66 L.79 .06 M.79 .66 C.79 .84 .84 .94 .97 .94 / an arch with a hook to the left at its left foot and a flag at its upper right
118CC / G M.06 .14 C.18 .08 .28 .06 .40 .06 C.64 .06 .74 .22 .74 .52 C.74 .82 .60 .94 .38 .94 C.16 .94 .06 .84 .06 .66 C.06 .48 .18 .40 .36 .40 C.54 .40 .60 .54 .92 .56 / like the digit 9 whose bowl runs on to the right as a short bar
118CD / G O.31 .36 .25 .30 O.88 .36 .28 .30 M.68 .94 L.58 .38 / two rings side by side with a slanting stem between them
118CE / G M.66 .90 C.54 .93 .46 .94 .38 .94 C.18 .94 .08 .87 .08 .75 C.08 .62 .18 .53 .38 .53 L.58 .53 M.38 .53 C.16 .53 .06 .44 .06 .29 C.06 .13 .18 .06 .40 .06 C.52 .06 .60 .07 .70 .11 / like the digit 3 turned around
118CF / G M.36 .94 C.16 .94 .07 .84 .07 .70 C.07 .54 .18 .46 .34 .46 C.60 .46 .78 .62 .78 .90 L.78 .26 C.78 .12 .64 .06 .42 .06 C.28 .06 .18 .08 .06 .14 / like Latin y whose left side curls in at the top
118D0 / G M.02 .06 C.10 .06 .14 .10 .14 .24 L.16 .70 C.17 .88 .24 .94 .36 .94 C.48 .94 .53 .88 .55 .74 L.62 .26 C.64 .12 .70 .06 .80 .06 C.90 .06 .93 .12 .93 .26 L.93 .74 C.93 .88 .97 .94 1.05 .94 / an arch and a cup side by side, with a hook at the left foot and a flag at the upper right
118D1 / G M.08 .06 L.08 .66 L.36 .76 C.42 .78 .42 .82 .42 .94 / a short stem that steps up to the right
118D2 / G M.50 .94 L.50 .76 L.34 .74 C.16 .72 .06 .58 .06 .40 C.06 .18 .20 .06 .42 .06 C.56 .06 .64 .10 .72 .16 / like Latin c with a short upright at the right end of its top
118D3 / G M.08 .92 L.08 .36 M.08 .66 C.20 .80 .44 .84 .62 .94 L.62 .26 C.62 .12 .70 .06 .80 .06 C.90 .06 .96 .08 1.02 .14 / a short stem tied by a slanting stroke to a taller stem whose foot turns to the right
118D4 / G M.02 .92 C.14 .92 .16 .86 .20 .76 L.34 .28 C.38 .14 .44 .06 .54 .06 C.66 .06 .74 .20 .84 .50 C.92 .80 1.00 .94 1.14 .94 C1.28 .94 1.34 .80 1.34 .62 C1.34 .42 1.26 .30 1.12 .30 C.94 .30 .88 .44 .80 .64 C.72 .84 .68 .92 .54 .94 / like a round Latin v whose right side loops over into a ring and crosses itself
118D5 / G M.70 .90 C.60 .93 .52 .94 .44 .94 C.18 .94 .06 .76 .06 .44 C.06 .18 .18 .06 .40 .06 C.60 .06 .72 .18 .72 .34 C.72 .50 .60 .60 .42 .60 C.24 .60 .12 .52 .08 .40 / like the digit 6
118D6 / G M.02 .06 L.46 .06 C.56 .06 .60 .10 .60 .20 L.60 .94 C.36 .90 .16 .76 .07 .58 C.20 .38 .44 .28 .62 .20 C.72 .16 .74 .12 .78 .06 / a stem on a bar, with a curved triangle at its left whose lower side runs on to the lower right
118D7 / G M.51 .94 L.08 .50 L.51 .06 L.96 .50 Z / a diamond
118D8 / G M.02 .94 C.16 .94 .21 .88 .21 .74 L.22 .28 C.22 .12 .34 .06 .52 .06 C.70 .06 .80 .12 .80 .28 L.80 .74 C.80 .88 .86 .94 1.00 .94 / a deep cup whose sides both turn out at the top
118D9 / G M.10 .94 C.06 .78 .06 .60 .06 .40 C.06 .16 .16 .06 .32 .06 C.50 .06 .58 .16 .58 .36 L.58 .66 C.58 .86 .68 .94 .84 .94 C1.02 .94 1.10 .84 1.10 .64 C1.10 .40 1.10 .20 1.04 .06 / a cup and an arch side by side, sharing the middle stem
118DA / G W 0.6 M .16 .94 C .60 .94 .88 .84 .88 .50 C .88 .20 .74 .06 .48 .06 C .28 .06 .16 .14 .14 .29 M .04 .66 C .16 .72 .24 .72 .30 .72 C .46 .72 .54 .64 .54 .50 C .54 .36 .46 .29 .30 .29 C .20 .29 .12 .29 .04 .32 / a small C facing left inside a bigger one, tied at the lower left
118DB / G M.62 .94 L.10 .94 L.08 .46 C.20 .56 .28 .56 .38 .56 C.58 .56 .70 .48 .70 .32 C.70 .14 .58 .06 .36 .06 C.22 .06 .12 .08 .04 .10 / like the digit 5
118DC / G M.04 .94 C.30 .78 .62 .60 .62 .34 C.62 .16 .54 .06 .37 .06 C.20 .06 .12 .16 .12 .34 C.12 .60 .40 .78 .68 .94 / two strokes that cross near the top, with a loop below
118DD / G M.02 .94 C.16 .90 .14 .58 .28 .58 L.70 .58 M.28 .58 C.16 .56 .08 .44 .08 .30 C.08 .14 .20 .06 .38 .06 C.60 .06 .70 .14 .70 .32 L.70 .94 / a cup with a bar across its middle; its left side runs up into a small flag
118DE / G M .14 .94 C .40 .92 .48 .84 .46 .70 L .40 .30 e 0+1 M .90 .94 C .88 .62 .80 .48 .62 .48 C .46 .48 .40 .54 .30 .54 C .16 .54 .07 .44 .07 .32 C .07 .12 .20 .06 .86 .06 / a C at the lower left whose upper end waves to the right and turns up, crossed by a short stroke from the top
118DF / G M.58 .94 L.36 .94 C.24 .94 .20 .88 .20 .78 L.20 .24 C.20 .12 .16 .06 .02 .06 M.20 .36 C.26 .50 .38 .58 .54 .58 C.72 .58 .80 .46 .80 .32 C.80 .18 .74 .10 .66 .06 / like Latin h that turns right at the top and left at the foot
""")
DIGITS, DIGIT_NOTES = table("""
118E0 / G O.30 .45 .24 .39 / the digit 0: a ring
118E1 / G M.24 .94 C.12 .78 .12 .72 .20 .58 C.30 .44 .36 .40 .36 .30 C.36 .18 .22 .10 .08 .06 C.02 .22 .08 .36 .26 .46 / the digit 1: a wavy stroke that ends in a pointed loop at the foot
118E2 / G M.24 .46 C.06 .40 .00 .26 .08 .06 C.30 .18 .32 .34 .26 .46 L.16 .68 L.42 .94 L.68 .68 L.58 .46 C.52 .34 .54 .18 .76 .06 C.84 .26 .78 .40 .60 .46 / the digit 2: a roof on two pointed loops
118E3 / G W.85 M.02 .94 C.10 .94 .14 .88 .14 .76 L.14 .06 M.14 .74 C.16 .88 .20 .94 .28 .94 C.40 .94 .44 .86 .44 .72 L.44 .06 M.44 .72 C.44 .86 .50 .94 .60 .94 C.70 .94 .75 .86 .75 .74 L.75 .22 C.75 .12 .79 .07 .87 .06 / the digit 3: like Latin m with a flag at the left and a round right foot
118E4 / G M.76 .39 L.12 .39 C.04 .39 .04 .44 .08 .50 L.38 .88 C.44 .96 .52 .94 .52 .84 L.52 .06 / the digit 4: like the digit 4
118E5 / G W.85 M.06 .84 C.20 .90 .32 .92 .44 .86 C.60 .78 .70 .68 .80 .68 C.88 .68 .92 .73 .92 .80 C.92 .88 .86 .94 .76 .94 C.60 .94 .54 .76 .38 .36 C.32 .14 .24 .06 .15 .06 C.08 .06 .04 .11 .04 .17 C.04 .24 .10 .28 .18 .28 C.36 .28 .50 .06 .70 .06 C.80 .06 .86 .09 .92 .14 / the digit 5: like a handwritten Z with a loop at the upper right and one at the lower left
118E6 / G M.02 .94 C.10 .94 .13 .90 .15 .78 L.26 .06 L.51 .94 L.75 .06 L.88 .78 C.90 .90 .94 .94 1.01 .94 / the digit 6: like Latin W whose sides turn out at the top
118E7 / G M.04 .86 C.12 .92 .18 .94 .24 .94 C.38 .94 .46 .84 .46 .70 C.46 .56 .38 .47 .26 .47 L.06 .47 L.06 .30 C.06 .14 .20 .06 .42 .06 C.64 .06 .74 .14 .74 .32 L.72 .94 / the digit 7: like the digit 2 whose foot runs round into a tall right side
118E8 / G M.06 .68 C.06 .84 .16 .94 .32 .94 C.50 .94 .62 .84 .62 .70 C.62 .52 .44 .34 .20 .06 / the digit 8: a hook at the top on a slanting stroke, like the digit 7 with a round top
118E9 / G M.66 .94 L.66 .50 M.66 .60 C.62 .76 .50 .86 .32 .86 C.14 .86 .06 .72 .06 .54 C.06 .28 .34 .14 .66 .06 / the digit 9: like Latin C with a short upright at the end of its top
118EA / G M.50 .94 L.50 .06 C.72 .16 .86 .34 .94 .54 M.50 .06 C.20 .14 .06 .32 .04 .58 C.26 .54 .44 .36 .50 .06 / the number 10: a stem with a leaf at its left and a curved stroke at its right, all from the foot
118EB / G W .4 M.06 .94 L.10 .66 C.12 .52 .26 .42 .42 .42 C.58 .42 .72 .52 .74 .66 L.78 .94 M.06 .06 L.10 .36 C.12 .50 .26 .62 .42 .62 C.58 .62 .72 .50 .74 .36 L.78 .06 / the number 20: a cup and an arch that overlap in the middle
118EC / G M.06 .94 C.08 .62 .20 .50 .41 .50 C.62 .50 .74 .62 .76 .94 M.06 .06 C.08 .38 .20 .50 .41 .50 C.62 .50 .74 .38 .76 .06 / the number 30: a cup and an arch that touch in the middle
118ED / G M.92 .06 L.92 .30 C.92 .38 .88 .40 .78 .40 L.12 .40 C.04 .40 .04 .46 .08 .52 L.38 .88 C.44 .96 .54 .94 .54 .84 L.54 .06 / the number 40: like the digit 4 whose bar turns down at the right
118EE / G W.8 M.48 .50 C.56 .72 .62 .94 .78 .94 C.88 .94 .92 .88 .92 .81 C.92 .74 .86 .68 .78 .68 C.60 .68 .48 .92 .24 .92 C.10 .92 .05 .84 .05 .76 C.05 .56 .90 .48 .90 .20 C.90 .10 .82 .06 .72 .06 C.50 .06 .40 .28 .18 .28 C.10 .28 .04 .23 .04 .17 C.04 .10 .09 .06 .16 .06 C.32 .06 .40 .28 .48 .50 / the number 50: a stroke with a loop at both ends, crossed by a long wave
118EF / G W 0.4 O .17 .75 .13 .18 O 1.07 .75 .13 .18 M .17 .57 L 1.07 .57 M .30 .84 L .38 .06 L .62 .94 L .86 .06 L .94 .84 / the number 60: like Latin W crossed by a bar with a ring at both ends
118F0 / G W.75 M.04 .86 C.10 .92 .16 .94 .22 .94 C.34 .94 .42 .84 .42 .70 C.42 .56 .34 .49 .24 .49 L.06 .49 L.06 .32 C.06 .14 .20 .06 .46 .06 C.76 .06 .92 .18 .92 .44 L.92 .72 C.92 .88 .86 .94 .77 .94 C.67 .94 .61 .88 .61 .72 L.61 .42 C.61 .20 .74 .08 .98 .07 / the number 70: like the digit 2 whose foot rises into a tall loop at the right
118F1 / G M.08 .94 L.08 .50 M.08 .60 C.14 .74 .24 .82 .36 .82 C.48 .82 .56 .74 .56 .62 C.56 .40 .34 .18 .04 .06 / the number 80: a short upright and a round stroke that sweeps down to the left
118F2 / G M.70 .06 C.30 .16 .06 .36 .06 .60 C.06 .74 .14 .82 .26 .82 C.42 .82 .54 .72 .56 .56 M.56 .48 L.56 .76 C.56 .88 .62 .94 .72 .94 C.84 .94 .88 .86 .87 .70 / the number 90: like Latin C with a small arch at the end of its top
118FF / G W 0.4 M .50 .64 C .53 .74 .62 .80 .74 .80 C .86 .80 .94 .73 .94 .60 C .94 .42 .80 .20 .50 .06 C .20 .20 .06 .42 .06 .60 C .06 .73 .14 .80 .24 .80 C .31 .80 .36 .77 .38 .71 e 0+1 M .50 1.12 L .50 .30 M .50 .58 C .33 .60 .26 .40 .50 .30 / the sacred sign om: a heart-shaped leaf on a stalk that reaches into it, with a smaller curl inside
""")
SMALL = {u: u + 32 for u in CAPITALS}
OWN = {u: (SMALLS[u + 32], "the small letter: " + w) for u, w in zip(CAPITALS, SMALL_NOTES.strip().split("\n"))}
ABOUT = "Warang Citi has capital and small letters. The capitals are angular; most small letters are rounder and some have another shape."
alphabet(globals(), {**CAPITALS, **DIGITS}, small=SMALL, own=OWN, words=CAP_NOTES.strip() + "\n" + DIGIT_NOTES.strip(), ease=0.7, arms=(0x118A2,))
QA = dict(
    code="Wara", ocr=None, letters=[chr(u) for u in (*CAPITALS, *SMALLS, *DIGITS)], words="𑢹𑣗𑣁𑣜𑣊 𑢯𑣂𑣉𑣂 𑢡𑣈𑣌𑣋 𑢢𑣍𑣎 𑢣𑣏𑣐 𑢤𑣑𑣒 𑢥𑣓𑣔 𑢦𑣕𑣖 𑢧𑣘𑣙 𑢨𑣚𑣛 𑢩𑣝𑣞 𑢪𑣟𑣀 𑢫𑣃𑣄 𑢬𑣅𑣆 𑢭𑣇𑣈", ref="𑢮",
    trusted=["npm/noto-sans-warang-citi", "noto/NotoSansWarangCiti-Regular.ttf"], pointed="𑢹𑣗𑣁𑣜𑣊 𑢯𑣂𑣉𑣂 𑢡𑣈𑣌𑣋 𑢢𑣍𑣎 𑢣𑣏𑣐 𑢤𑣑𑣒 𑢥𑣓𑣔 𑢦𑣕𑣖 𑢧𑣘𑣙 𑢨𑣚𑣛 𑢩𑣝𑣞 𑢪𑣟𑣀 𑢫𑣃𑣄 𑢬𑣅𑣆 𑢭𑣇𑣈 𑢰𑢱𑢲 𑢳𑢴𑢵 𑢶𑢷𑢸 𑢺𑢻𑢼 𑢽𑢾𑢿𑢠 𑣡𑣢𑣣 𑣤𑣥𑣦 𑣧𑣨𑣩𑣠 𑣪𑣫𑣬 𑣭𑣮𑣯 𑣰𑣱𑣲 𑣿")
ACCEPTED = {"a sharp corner in bold, drawn like the corners of Arbux Sans's Z, N and M": "𑣅𑢨𑣈𑢩𑢪𑢳𑣓𑢶𑣚𑣝", "where two strokes meet": "𑣕𑣯𑣿"}      # looked at zoomed in (qa_zoom.py)
CORRECTIONS = {                                             # the description file: where measuring the published font gives a wrong answer
    0x118FF: {"loops": "bottom/middle middle?"},      # the small leaf inside is closed, and its hole is too narrow to measure in the published font
}
