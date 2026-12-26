"""Arbux Avestan: original drawings for Avestan, the language of the holy texts of the Zoroastrians. A preview until specialists approve it.

Flowing strokes of cups, loops and long wavy tails. Drawn with tools/alphabet.py. What every character must look like: docs/scripts/avestan.txt.
"""
from alphabet import alphabet, table

SCRIPT = dict(tag="avst", lang="ae-Avst", name="Avestan", rtl=True)
GALLERY = ("Middle East", "Avestan, the language of the Zoroastrian holy texts", None)
FORMS, NOTES = table("""
10B00 / G M .00 .28 L .40 .28 C .68 .28 .75 .44 .75 .70 L .75 1.00 M .75 .68 C .76 .40 .88 .28 1.18 .28 C 1.46 .28 1.56 .46 1.56 .68 C 1.56 .80 1.54 .90 1.52 1.00 / a bar that turns up into a stem, joined to a cup
10B01 / G M .00 .28 L .40 .28 C .68 .28 .75 .44 .75 .70 L .75 1.00 M .75 .68 C .76 .40 .88 .28 1.14 .28 C 1.42 .28 1.54 .44 1.54 .70 L 1.54 1.00 M 1.54 .68 C 1.55 .40 1.67 .28 1.96 .28 C 2.24 .28 2.35 .46 2.35 .68 C 2.35 .80 2.33 .90 2.31 1.00 / a bar that turns up into a stem, joined to two cups
10B02 / G M .48 .93 C .22 .93 .10 .82 .10 .62 C .10 .40 .26 .28 .50 .28 L .74 .28 C 1.00 .28 1.09 .44 1.09 .70 L 1.09 1.00 M 1.09 .68 C 1.10 .40 1.22 .28 1.50 .28 C 1.80 .28 1.90 .46 1.90 .68 C 1.90 .80 1.88 .90 1.86 1.00 M .44 .28 C .20 .24 .10 .10 .10 -.12 C .10 -.32 .22 -.42 .42 -.48 / like the Greek small epsilon, whose middle bar runs on into a stem and a cup
10B03 / G M .48 .93 C .22 .93 .10 .82 .10 .62 C .10 .40 .26 .28 .50 .28 L .74 .28 C 1.00 .28 1.09 .44 1.09 .70 L 1.09 1.00 M 1.09 .68 C 1.10 .40 1.22 .28 1.48 .28 C 1.78 .28 1.88 .44 1.88 .70 L 1.88 1.00 M 1.88 .68 C 1.89 .40 2.02 .28 2.30 .28 C 2.60 .28 2.70 .46 2.70 .68 C 2.70 .80 2.68 .90 2.66 1.00 M .44 .28 C .20 .24 .10 .10 .10 -.12 C .10 -.32 .22 -.42 .42 -.48 / like the Greek small epsilon, whose middle bar runs on into a stem and two cups
10B04 / G M .08 1.00 C .48 .72 .50 .20 .12 -.25 M .72 -.25 C .40 .12 .39 .52 .54 .76 C .64 .96 .88 1.00 .96 .84 C 1.02 .72 .98 .51 1.26 .51 C 1.50 .51 1.54 .80 1.48 1.00 / a bow open at the left beside a stem whose top runs right into a wave
10B05 / G M .50 1.00 L .50 .44 C .50 .06 .60 -.26 .82 -.55 M .50 .74 C .50 .52 .64 .45 .86 .45 C 1.12 .45 1.22 .56 1.22 .74 C 1.22 .84 1.20 .92 1.18 1.00 M .10 -.23 L .10 .09 L 1.36 .09 / a stem with a cup at its right, crossed near its foot by a long bar with a hook at the left
10B06 / G M .48 .93 C .22 .93 .10 .82 .10 .62 C .10 .38 .24 .26 .48 .26 M .42 .26 C .20 .23 .10 .10 .10 -.12 C .10 -.32 .22 -.42 .43 -.48 / like the Greek small epsilon
10B07 / G M .48 .93 C .22 .93 .10 .82 .10 .62 C .10 .40 .24 .31 .48 .31 M .42 .31 C .20 .28 .10 .18 .10 .02 C .10 -.16 .22 -.22 .36 -.28 L .36 -.56 / like the Greek small epsilon with a short stem below
10B08 / G M .10 -.25 L .10 1.00 M .10 .80 C .12 .66 .24 .62 .38 .62 C .60 .62 .68 .80 .70 1.00 C .64 .80 .64 .60 .64 .44 C .64 .06 .76 -.18 1.08 -.18 C 1.40 -.18 1.52 .10 1.52 .44 C 1.52 .66 1.50 .84 1.45 1.00 / a stem and a deep bowl, joined by a small cup at the top
10B09 / G M .10 1.00 L .10 .20 C .10 -.24 .24 -.48 .46 -.48 C .72 -.48 .76 -.27 1.00 -.27 C 1.16 -.27 1.20 -.40 1.18 -.56 M .10 .80 C .12 .66 .24 .62 .36 .62 C .58 .62 .66 .80 .70 1.00 C .64 .80 .64 .68 .64 .54 C .64 .22 .78 .03 1.08 .03 C 1.40 .03 1.52 .28 1.52 .54 C 1.52 .74 1.50 .86 1.45 1.00 / a stem and a bowl joined by a small cup, with a wavy tail that runs to the right below
10B0A / G M .03 .86 C .26 .94 .74 .98 .90 .88 C 1.02 .78 .90 .66 1.00 .58 C 1.20 .42 1.78 .42 1.78 .24 C 1.78 .12 1.66 .08 1.50 .08 L .47 .08 / a long wavy stroke that falls to the right and turns back into a bar at the foot
10B0B / G M .03 .86 C .26 .94 .74 .98 .90 .88 C 1.02 .78 .90 .66 1.00 .58 C 1.20 .42 1.78 .42 1.78 .24 C 1.78 .12 1.66 .08 1.50 .08 L .47 .08 M .94 .08 L .94 -.56 / a long wavy stroke that turns back into a bar, with a short stem below
10B0C / G M .57 1.00 C .59 .80 .60 .70 .59 .58 C .56 .38 .42 .30 .26 .30 L .00 .30 / a small stem whose foot turns to the left
10B0D / G M .81 1.00 C .83 .80 .84 .70 .83 .58 C .80 .38 .64 .30 .48 .30 L .00 .30 M .35 .30 L .35 -.39 / a small stem whose foot turns to the left, with a short stem below
10B0E / G M .11 1.00 C .44 .64 .44 .24 .11 -.25 / a bow open at the left
10B0F / G M .74 1.04 C .88 .84 .92 .68 .90 .54 C .86 .34 .70 .28 .52 .29 C .30 .30 .16 .40 .06 .53 M .24 .36 C .34 .20 .37 .00 .37 -.20 / a wide hook that comes back to the left, with a short stem below
10B10 / G M .40 .26 C .22 .38 .10 .54 .10 .70 C .10 .84 .18 .94 .30 .94 C .46 .94 .51 .80 .51 .60 C .51 .14 .36 -.20 .12 -.56 / like a tall digit 9 that goes below the line
10B11 / G M .26 1.52 C .44 1.20 .34 .90 .22 .68 C .14 .54 .10 .40 .10 .26 C .10 -.02 .26 -.18 .50 -.18 C .78 -.18 .92 .00 .92 .30 C .92 .60 .90 .82 .86 1.00 M .93 .70 C 1.00 .46 1.10 .39 1.30 .39 C 1.54 .39 1.60 .54 1.60 .72 C 1.60 .82 1.59 .92 1.58 1.00 / a round bowl with a tall wavy left side, and a small cup at its right
10B12 / G M .20 1.00 C .12 .74 .10 .40 .10 .10 C .10 -.30 .26 -.47 .50 -.47 C .78 -.47 .86 -.25 1.14 -.25 C 1.32 -.25 1.40 -.38 1.39 -.56 M .12 .50 C .18 .34 .28 .29 .40 .29 C .72 .29 .81 .42 .81 .66 L .81 1.00 M .81 .64 C .84 .38 .94 .29 1.14 .29 C 1.40 .29 1.48 .46 1.48 .66 C 1.48 .80 1.47 .90 1.45 1.00 / like Latin w with a wavy tail that runs to the right below
10B13 / G M .10 -.56 L .10 1.00 M .10 .64 C .12 .38 .24 .29 .44 .29 C .70 .29 .75 .46 .75 .66 L .75 1.00 M .75 .64 C .77 .38 .90 .29 1.10 .29 C 1.34 .29 1.42 .46 1.42 .66 C 1.42 .80 1.41 .90 1.40 1.00 / like Latin w on a long left stem
10B14 / G M .36 -.25 C .14 .06 .10 .30 .10 .50 C .10 .78 .22 .94 .42 .94 C .74 .94 .58 .52 .90 .52 C 1.14 .52 1.16 .68 1.16 .78 C 1.16 .86 1.15 .94 1.14 1.00 / a long bow whose top runs right into a wave
10B15 / G M .03 .92 C .26 .98 .39 .80 .39 .52 C .39 .20 .32 .00 .20 -.17 M .04 -.17 L .70 -.17 C 1.06 -.17 1.16 .10 1.16 .42 C 1.16 .64 1.15 .80 1.13 1.00 / a hooked stroke on a bar whose right end turns up into a tall stem
10B16 / G M .34 .30 C .18 .42 .10 .56 .10 .70 C .10 .84 .18 .94 .30 .94 C .46 .94 .51 .80 .51 .60 C .51 .34 .35 .18 .35 -.04 C .35 -.20 .42 -.27 .52 -.27 C .72 -.27 .68 .02 .90 .02 C 1.06 .02 1.10 -.20 1.10 -.56 / a loop at the top that winds down into a wave to the right
10B17 / G M .10 -.32 L .10 1.00 M .10 .62 C .12 .36 .24 .29 .44 .29 C .72 .29 .87 .40 .87 .68 C .87 .80 .87 .90 .86 1.00 / like the Greek small mu
10B18 / G M .20 1.00 C .12 .74 .10 .50 .10 .24 C .10 -.20 .22 -.47 .52 -.47 C .92 -.47 .68 .08 1.10 .08 C 1.34 .08 1.42 -.16 1.38 -.46 M .12 .68 C .18 .46 .34 .38 .56 .38 C .84 .38 .94 .54 .94 .76 C .94 .86 .94 .92 .93 1.00 / like the Greek small mu with a long wavy tail to the right
10B19 / G M .08 1.00 C .32 .68 .30 .34 .08 .00 M .18 .86 C .40 .56 .70 .44 1.06 .44 C 1.34 .44 1.48 .54 1.48 .70 C 1.48 .86 1.36 .94 1.14 .94 C .86 .94 .70 .80 .61 .58 / a flat loop at the right that runs into a bow at the left, like a small fish
10B1A / G M .36 1.52 C .54 1.26 .54 1.04 .36 .80 C .20 .58 .10 .44 .10 .26 C .10 .00 .28 -.18 .56 -.18 C .88 -.18 1.05 .02 1.05 .34 C 1.05 .60 1.00 .84 .90 1.00 / a round bowl with a tall wavy left side
10B1B / G M 1.64 .29 C 1.34 .30 1.16 .36 1.16 .56 C 1.16 .80 1.24 .94 1.38 .94 C 1.58 .94 1.66 .68 1.66 .30 C 1.66 -.30 1.50 -.48 1.10 -.48 L .00 -.48 / like the digit 9 with a long bar to the left below the line
10B1C / G M .66 1.68 C .30 1.76 .10 1.40 .10 .90 C .10 .46 .14 .30 .26 .30 C .44 .30 .46 .59 .64 .59 C .82 .59 .87 .34 .84 -.13 / a tall hook that winds down into a wave to the right
10B1D / G M .08 1.00 C .32 .74 .20 .50 .22 .20 C .24 -.14 .40 -.32 .60 -.32 C .92 -.32 1.00 -.03 1.30 -.03 C 1.56 -.03 1.70 -.26 1.58 -.56 M .18 .88 C .40 .56 .74 .44 1.10 .44 C 1.36 .44 1.48 .56 1.48 .70 C 1.48 .86 1.34 .94 1.12 .94 C .86 .94 .70 .82 .61 .58 / a flat loop at the right like a small fish, with a long wavy tail below
10B1E / G M .16 .30 C .52 .30 .56 .40 .56 .54 C .56 .80 .48 .94 .34 .94 C .16 .94 .10 .74 .10 .46 C .10 .06 .26 -.18 .56 -.18 C .90 -.18 1.09 .02 1.09 .40 L 1.09 1.00 / like Latin e whose foot swings round into a stem at the right
10B1F / G M .16 .30 C .52 .30 .56 .40 .56 .54 C .56 .80 .48 .94 .34 .94 C .16 .94 .10 .74 .10 .46 C .10 .06 .26 -.18 .56 -.18 C .94 -.18 1.09 .12 1.09 .58 C 1.09 1.30 1.00 1.68 .74 1.68 C .66 1.68 .60 1.66 .53 1.64 / like Latin e whose foot swings round into a tall hook over the letter
10B20 / G M 2.12 1.00 C 1.94 .60 2.18 .20 2.14 .00 C 2.10 -.30 1.96 -.47 1.54 -.47 L .00 -.47 / a wavy stem that turns into a long bar to the left below the line
10B21 / G M .16 .30 C .52 .30 .56 .40 .56 .54 C .56 .80 .48 .94 .34 .94 C .16 .94 .10 .74 .10 .46 C .10 .06 .26 -.18 .54 -.18 C .84 -.18 .97 .00 .97 .34 L .97 1.00 M .97 .30 C .99 -.04 1.12 -.18 1.36 -.18 C 1.64 -.18 1.73 .00 1.73 .24 C 1.73 .46 1.64 .54 1.64 .74 C 1.64 1.04 1.84 1.22 2.16 1.21 / like Latin e joined to two cups, the last one with a tall wavy end
10B22 / G M .00 .93 C .28 .93 .39 .80 .39 .60 C .39 .38 .26 .25 .00 .25 M .08 .25 C .30 .22 .39 .06 .39 -.12 C .39 -.32 .26 -.44 .05 -.48 / like the digit 3
10B23 / G M .00 .41 L .18 .41 C .44 .41 .56 .60 .56 .80 L .56 1.00 M .56 .84 L .56 .36 C .56 .00 .70 -.18 .98 -.18 C 1.28 -.18 1.42 .00 1.42 .26 C 1.42 .50 1.34 .54 1.34 .72 C 1.34 .82 1.36 .90 1.42 1.00 / a bar that turns up into the left side of a deep bowl with a wavy right side
10B24 / G M .00 .93 C .28 .93 .39 .80 .39 .62 C .39 .40 .26 .30 .00 .30 M .08 .30 C .32 .28 .39 .16 .39 .02 C .39 -.14 .30 -.22 .13 -.27 L .13 -.56 / like the digit 3 with a short stem below
10B25 / G M .10 1.00 L .10 -.25 / a plain stem
10B26 / G M .10 1.77 C .40 1.46 .43 1.10 .43 .68 C .43 .10 .52 -.30 .76 -.56 / a very tall wavy stem
10B27 / G M .48 1.00 L .48 .46 C .48 .02 .62 -.30 .82 -.56 M .48 .76 C .50 .56 .64 .51 .86 .51 C 1.10 .51 1.19 .62 1.19 .76 L 1.19 1.00 M 1.19 .74 C 1.21 .56 1.34 .50 1.56 .50 C 1.82 .50 1.91 .60 1.91 .76 C 1.91 .86 1.89 .94 1.88 1.00 M .10 -.23 L .10 .09 L 1.38 .09 / a stem with two cups at its right, crossed near its foot by a long bar with a hook at the left
10B28 / G M .82 1.68 C .40 1.76 .25 1.40 .25 .84 C .25 .50 .36 .28 .54 .28 C .72 .28 .82 .52 .82 .70 C .82 .86 .72 .92 .54 .92 L .00 .92 / like the digit 6, whose ring ends in a bar to the left
10B29 / G M .82 1.68 C .40 1.76 .25 1.40 .25 .84 C .25 .50 .36 .28 .54 .28 C .72 .28 .82 .52 .82 .70 C .82 .86 .72 .92 .54 .92 L .00 .92 M .56 .24 C .44 .10 .44 -.14 .70 -.19 / like the digit 6, whose ring ends in a bar to the left, with a small hook below
10B2A / G M 1.73 .85 C 1.50 .96 1.20 .96 .98 .90 C .66 .80 .50 .60 .50 .36 C .50 .00 .72 -.18 1.02 -.18 C 1.26 -.18 1.46 -.08 1.65 -.22 M .46 .38 C .26 .44 .06 .34 .10 .10 / like a wide Latin C with a small hook at its left
10B2B / G M .31 1.00 C .36 .30 .28 -.26 .10 -.56 M .32 .82 C .36 .64 .44 .60 .56 .60 C .76 .60 .81 .70 .81 .84 L .81 1.00 M .81 .82 C .84 .68 .92 .60 1.06 .60 C 1.26 .60 1.34 .78 1.40 1.00 C 1.34 .78 1.32 .64 1.32 .48 C 1.32 .06 1.46 -.18 1.76 -.18 C 2.08 -.18 2.20 .08 2.20 .42 C 2.20 .64 2.18 .82 2.12 1.00 / a leaning stem, two small cups and a deep bowl, joined at the top
10B2C / G M .25 1.73 C .32 1.40 .10 1.18 .10 .84 C .10 .44 .26 .27 .52 .27 C .82 .27 .98 .46 .98 .80 C .98 1.04 .95 1.24 .90 1.45 M .52 .25 L .52 -.34 / a round bowl with a tall left side, on a short stem
10B2D / G M .00 1.67 C .26 1.74 .40 1.58 .47 1.28 C .56 .90 .56 .60 .56 .22 / a tall stem with a hook at its upper left
10B2E / G M .00 1.67 C .30 1.76 .46 1.56 .53 1.26 C .59 1.00 .61 .74 .61 .40 C .61 -.20 .48 -.46 .10 -.47 O .91 .85 .31 .33 / a very tall stem hooked to the left at both ends, with a ring at its right
10B2F / G M .03 .92 C .26 .98 .41 .80 .41 .52 C .41 .20 .32 .00 .20 -.17 M .05 -.17 L .60 -.17 C 1.02 -.17 1.16 .10 1.16 .46 C 1.16 .66 1.08 .84 .94 1.00 / a hooked stroke on a bar whose right end turns up into a bow
10B30 / G M .74 1.77 C .50 1.54 .43 1.28 .43 .90 C .43 .30 .36 -.20 .10 -.56 / a very tall wavy stem that leans to the right
10B31 / G M .00 .61 L .16 .61 C .40 .61 .46 .74 .46 .88 L .46 1.00 M .46 .82 C .48 .66 .58 .60 .72 .60 C .90 .60 .98 .80 1.04 1.00 C .96 .76 .96 .62 .96 .44 C .96 .06 1.10 -.18 1.40 -.18 C 1.72 -.18 1.84 .08 1.84 .44 C 1.84 .66 1.81 .84 1.76 1.00 / a small bar with a stem, a small cup and a deep bowl, joined at the top
10B32 / G M .16 .30 C .52 .30 .56 .40 .56 .54 C .56 .80 .48 .94 .34 .94 C .16 .94 .10 .74 .10 .46 C .10 .06 .26 -.18 .54 -.18 C .88 -.18 1.02 .00 1.02 .34 L 1.02 1.00 M 1.02 .30 C 1.04 -.04 1.18 -.18 1.40 -.18 C 1.68 -.18 1.79 .06 1.79 .38 C 1.79 .62 1.72 .82 1.64 1.00 / like Latin e joined to two deep cups
10B33 / G M .26 -.25 C .44 .10 .50 .34 .50 .54 C .50 .80 .42 .94 .28 .94 C .16 .94 .10 .84 .10 .72 C .10 .56 .30 .49 .50 .49 C .78 .49 .93 .64 .93 .80 L .93 1.00 M .93 .78 C .95 .62 1.04 .49 1.18 .49 C 1.36 .49 1.44 .76 1.50 1.00 C 1.43 .76 1.43 .60 1.43 .44 C 1.43 .06 1.56 -.18 1.86 -.18 C 2.18 -.18 2.30 .08 2.30 .44 C 2.30 .66 2.28 .84 2.23 1.00 / like the digit 9 joined to a small cup and a deep bowl
10B34 / G M .18 1.00 C .10 .76 .10 .56 .10 .30 C .10 -.28 .40 -.47 .90 -.47 C 1.30 -.47 1.54 -.44 1.82 -.38 M .12 .74 C .16 .56 .28 .50 .40 .50 C .60 .50 .67 .62 .67 .80 L .67 1.00 M .67 .76 C .69 .58 .78 .50 .94 .50 C 1.12 .50 1.20 .74 1.26 1.00 C 1.22 .80 1.21 .68 1.21 .54 C 1.21 .18 1.36 -.04 1.66 -.04 C 1.98 -.04 2.11 .18 2.11 .54 C 2.11 .72 2.08 .86 2.04 1.00 M .16 -.02 L .91 .08 / two small cups and a deep bowl on a stem that runs into a long bar below, with a short bar inside
10B35 / G M .16 .30 C .52 .30 .56 .40 .56 .54 C .56 .80 .48 .94 .34 .94 C .16 .94 .10 .74 .10 .46 C .10 .06 .26 -.18 .56 -.18 C .90 -.18 1.04 .00 1.04 .34 L 1.04 1.00 M 1.04 .80 C 1.06 .58 1.16 .49 1.34 .49 C 1.54 .49 1.57 .62 1.57 .76 C 1.57 .86 1.56 .94 1.55 1.00 / like Latin e joined to a deep cup and a small one
10B39 / G W .3 O .23 .78 .19 .19 / a small ring at the top, the sign for a shortened word
10B3A / G D .12 .79 1.4 D .82 .79 1.4 D .47 .21 1.4 / three small dots: two above and one below
10B3B / G D .16 .97 1.7 D 1.22 .97 1.7 D .69 .10 1.7 / three dots: two above and one below
10B3C / G D .23 1.08 1.9 D 1.63 1.08 1.9 D .93 -.06 1.9 / three large dots: two above and one below
10B3D / G D .93 1.08 1.9 D .23 -.06 1.9 D 1.63 -.06 1.9 / three large dots: one above and two below
10B3E / G W .3 O .23 1.08 .19 .19 O 1.63 1.08 .19 .19 O .93 -.06 .19 .19 / three rings: two above and one below
10B3F / G W .3 O .93 1.08 .19 .19 O .23 -.06 .19 .19 O 1.63 -.06 .19 .19 / three rings: one above and two below
""")
ABOUT = "Avestan runs from right to left. Its letters are flowing strokes of cups and loops. Many have long wavy tails below the line and some rise high."
alphabet(globals(), FORMS, words=NOTES, bold=0.7, high=0.72, depth=0.35, pairs=lambda a, b: False)
METRICS = (1210, -410)
_l = [chr(u) for u in FORMS]
_words = " ".join("".join(_l[(i * a + b) % len(_l)] for a, b in ((1, 0), (7, 3), (5, 1), (3, 2))[:2 + i % 3]) for i in range(len(_l)))
QA = dict(
    code="Avst", ocr=None, letters=[c for c in _l if c not in ""], words=_words, ref="𐬀",
    trusted=["npm/noto-sans-avestan"], pointed=_words, room=(-700, 1630))
ACCEPTED = {}
