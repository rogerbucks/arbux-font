"""Arbux Coptic: original drawings for the Coptic language of Egypt, Old Nubian, and the prayers of the Coptic Church. A preview until specialists approve it.

Round Greek capitals with seven letters from Egyptian writing. Drawn with tools/alphabet.py. What every character must look like: docs/scripts/coptic.txt.
"""
from alphabet import alphabet, table

SCRIPT = dict(tag="copt", lang="cop")
GALLERY = ("Africa", "Coptic, the last stage of Egyptian, and Old Nubian", "ⲧⲙⲛⲧⲣⲙⲛⲕⲏⲙⲉ")
FORMS, NOTES = table("""
2C80 / G M .17 .95 C .37 .95 .40 .81 .48 .64 L .68 .21 C .72 .10 .77 .06 .87 .06 M .51 .58 L .06 .16 C .14 .07 .23 .04 .34 .04 C .48 .04 .58 .12 .65 .27 / like Latin A whose bar slants and bends into a small bowl at the foot
2C82 / =B / like Latin B
2C84 / G M .06 .00 L .06 .94 L .38 .94 C .50 .94 .53 .87 .53 .78 / the Greek capital gamma with a small hook at the end of its bar
2C86 / G M .37 .94 C .49 .94 .54 .90 .58 .79 L .88 .18 C .92 .09 .97 .05 1.09 .05 M .58 .78 L .28 .06 M .06 .19 C .06 .10 .11 .06 .22 .06 L .88 .06 / a triangle with a hook at its top and turned-up feet
2C88 / G M .74 .90 C .66 .95 .58 .96 .49 .96 C .22 .96 .06 .76 .06 .50 C .06 .22 .23 .04 .51 .04 C .62 .04 .69 .06 .74 .08 M .06 .52 L .62 .52 / like Latin C with a bar in its middle
2C8A / G M .71 1.00 C .63 .92 .54 .95 .37 .95 C .17 .95 .06 .84 .06 .70 C .06 .41 .53 .48 .53 .19 C .53 .04 .42 -.04 .25 -.04 / like Latin S with a wavy end at the top
2C8C / G M .02 .94 L .67 .94 L .07 .06 L .46 .06 C .62 .06 .66 .01 .66 -.12 / like Latin Z with a small tail at the right
2C8E / =H / like Latin H
2C90 / G O .46 .50 .40 .45 M .06 .52 L .86 .52 / a tall ring with a bar across its middle
2C92 / G M .06 1.00 L .06 .00 / a plain stem
2C94 / =K / like Latin K
2C96 / G M .16 .95 C .28 .97 .32 .92 .37 .79 L .63 .16 C .68 .05 .72 .04 .82 .05 M .41 .68 L .06 .00 / the Greek small lambda: a long falling stroke with curled ends and a short left leg
2C98 / G M .06 1.00 L .06 .00 M .78 1.00 L .78 .00 M .06 .65 C .06 .27 .20 .09 .42 .09 C .65 .09 .78 .27 .78 .65 / two stems with a deep bowl hanging between them
2C9A / =N / like Latin N
2C9C / G M .02 .94 L .66 .94 L .14 .55 L .31 .55 C .52 .55 .62 .48 .62 .36 C .62 .18 .35 .08 .03 .05 L .46 .05 C .62 .05 .66 -.01 .66 -.12 / like the digit 3 with a flat top and a tail at its foot
2C9E / =O / like Latin O
2CA0 / G M .06 .00 L .06 .94 L .69 .94 L .69 .00 / the Greek capital pi, a gate
2CA2 / =P / like Latin P
2CA4 / =C / like Latin C
2CA6 / G M .06 .81 C .06 .90 .11 .94 .22 .94 L .60 .94 C .71 .94 .76 .90 .76 .81 M .41 .94 L .41 .00 / like Latin T whose bar turns down at both ends
2CA8 / =Y / like Latin Y
2CAA / G O .49 .51 .43 .35 M .49 .99 L .49 .01 / a ring with a stem through it, the Greek phi
2CAC / =X / like Latin X
2CAE / G M .06 .88 C .06 .58 .23 .38 .52 .38 C .80 .38 .98 .58 .98 .88 M .52 1.00 L .52 .00 / a cup with a stem through it, the Greek psi
2CB0 / G M .32 .96 C .14 .84 .06 .67 .06 .48 C .06 .21 .20 .05 .38 .05 C .55 .05 .64 .16 .64 .35 L .64 .97 M .64 .35 C .64 .16 .72 .05 .89 .05 C 1.08 .05 1.22 .21 1.22 .48 C 1.22 .68 1.12 .85 .95 .98 / like a round Latin W, the Greek small omega
2CB2 / G M .00 .35 L .88 .35 M .42 .84 L .42 .35 / a long bar with a short stem on it
2CB4 / G M .58 .98 L .06 .52 L .60 .02 D .58 .52 1.1 / an angle that points left with a dot inside
2CB6 / G M .02 .94 L .80 .94 M .02 .51 L .80 .51 M .02 .06 L .80 .06 / three bars, one over the other
2CB8 / G M .05 .94 L .62 .55 L .08 .06 L .48 .06 C .62 .06 .66 .01 .66 -.12 / an angle that points right, on a bar with a small tail
2CBA / G M .00 .83 L .88 .83 / one bar, high up
2CBC / G M .06 1.00 L .06 .00 M .42 1.00 L .42 .00 M .78 1.00 L .78 .00 / three stems side by side
2CBE / G M .06 1.00 L .06 .00 M .42 1.00 L .42 .00 M .78 1.00 L .78 .00 M .06 .51 L .99 .51 / three stems with a bar through them that goes on to the right
2CC0 / G M .25 -.23 L .25 .94 L .48 .94 C .68 .94 .78 .84 .78 .70 C .78 .53 .65 .45 .46 .45 L .25 .45 M .00 .15 L .72 .15 / like Latin P with a long stem crossed by a bar near its foot
2CC2 / G W .5 M .32 .96 C .14 .84 .06 .67 .06 .48 C .06 .21 .20 .05 .38 .05 C .55 .05 .64 .16 .64 .35 L .64 .97 M .64 .35 C .64 .16 .72 .05 .88 .05 C 1.08 .05 1.22 .22 1.22 .48 C 1.22 .68 1.12 .85 .95 .98 M 1.22 .48 C 1.22 .04 1.02 -.21 .71 -.21 C .65 -.21 .60 -.20 .58 -.19 M .63 1.61 L .63 1.20 M .34 1.31 L .92 1.31 D .38 1.53 .75 D .88 1.53 .75 / a round W with a tail to the left, and above it a small cross with two dots
2CC4 / G M .03 .94 L .63 .94 L .25 .57 C .51 .57 .63 .47 .63 .32 C .63 .13 .51 .05 .31 .05 C .18 .05 .09 .07 .02 .11 / like the digit 3 with a flat top
2CC6 / G M .05 .00 L .52 1.00 / one stroke that leans to the right
2CC8 / G W .8 M .10 .62 C .02 .81 .15 .96 .34 .96 C .52 .96 .63 .85 .63 .67 C .63 .39 .42 .27 .08 .20 C .11 .02 .26 -.12 .48 -.12 C .55 -.12 .62 -.11 .66 -.09 M .30+1 .45 L .71 .45 / like the digit 2 with a round foot and a short bar across its middle
2CCA / G M .32 .45 C .17 .47 .06 .55 .06 .70 C .06 .85 .17 .96 .34 .96 C .52 .96 .62 .82 .62 .59 C .62 .25 .42 .05 .08 .05 / like the digit 9 whose bowl stays open
2CCC / G M .03 .87 C .12 .94 .22 .96 .32 .96 C .51 .96 .62 .88 .62 .75 C .62 .61 .51 .52 .28 .52 L .12 .52 M .28 .52 C .52 .52 .64 .45 .64 .29 C .64 .12 .51 .04 .29 .04 C .17 .04 .08 .06 .02 .09 / like the digit 3
2CCE / G M .06 -.22 L .33 .94 L .48 .94 C .66 .94 .75 .84 .75 .70 C .75 .53 .63 .45 .46 .45 L .36+1.5 .45 / like Latin P with a long leaning stem and an open bowl
2CD0 / G M .06 1.00 L .06 .06 L .56 .06 / like Latin L
2CD2 / G M .61 .96 C .26 .96 .06 .75 .06 .41 C .06 .16 .18 .04 .36 .04 C .52 .04 .62 .15 .62 .28 C .62 .45 .51 .55 .34 .55 / like the digit 6 whose bowl stays open
2CD4 / G M .25 -.23 L .25 .73 L .06 .73 C .06 .88 .20 .96 .42 .95 / a long stem with a small hook over its top
2CD6 / G M .31 1.00 L .31 -.07 C .31 -.18 .25 -.24 .17 -.24 C .08 -.24 .03 -.18 .03 -.10 C .03 -.01 .09 .05 .22 .05 L .82 .05 / a stem that curls round to the left at its foot and comes back as a bar to the right
2CD8 / G M .06 1.00 L .06 .06 L .69 .06 L .69 1.00 / a square cup
2CDA / G W .75 M .52 1.00 L .88 .18 C .92 .09 .97 .05 1.09 .05 M .60 .79 L .28 .06 M .06 .19 C .06 .10 .11 .06 .22 .06 L .88 .06 M .20 .55 L .88 .13 / a triangle with turned-up feet, crossed by a slanting stroke
2CDC / G M .65 .95 C .55 1.01 .46 1.02 .38 1.02 C .23 1.02 .15 .95 .15 .84 C .15 .65 .65 .65 .65 .32 C .65 .13 .54 .04 .35 .04 C .17 .04 .06 .15 .06 .32 C .06 .50 .18 .61 .38 .62 / the Greek small delta: a ring with a hook over it
2CDE / G M .56 .94 L .06 .94 L .06 .06 L .56 .06 / like a square bracket
2CE0 / G M .06 1.00 L .06 .65 C .06 .42 .22 .30 .45 .30 C .74 .30 .92 .45 .92 .68 C .92 .85 .83 .95 .69 .95 C .54 .95 .47 .85 .47 .70 L .47 -.23 / the Greek small phi in one stroke, with a long stem
2CE2 / G M .00 .95 L .79 .95 M .42 .95 L .42 .41 C .42 .25 .35 .18 .25 .18 C .14 .18 .06 .25 .06 .41 C .06 .58 .18 .66 .37 .66 C .60 .66 .73 .53 .73 .30 C .73 .02 .55 -.16 .25 -.17 / a stem that hangs from a bar and winds round into a loop with a tail to the left
3E2 / G M .32 .96 C .14 .84 .06 .67 .06 .48 C .06 .21 .20 .05 .38 .05 C .55 .05 .64 .16 .64 .35 L .64 .97 M .64 .35 C .64 .16 .72 .05 .88 .05 C 1.08 .05 1.22 .22 1.22 .48 C 1.22 .68 1.12 .85 .95 .98 M 1.22 .48 C 1.22 .04 1.02 -.21 .71 -.21 C .65 -.21 .60 -.20 .58 -.19 / a round W with a tail to the left
3E4 / G M .36 .95 C .17 .95 .06 .81 .06 .61 C .06 .39 .20 .25 .38 .25 C .51 .25 .62 .28 .69 .33 M .69 1.00 L .69 .00 / a bowl open at the top, on the left of a stem
3E6 / G M .06 1.00 L .06 .00 M .06 .64 C .12 .72 .25 .75 .35 .75 C .57 .75 .68 .61 .68 .39 C .68 .01 .23 -.01 .20 -.32 / like Latin h whose arch runs down to a tail at the left
3E8 / G M .10 .59 C .02 .81 .15 .96 .34 .96 C .52 .96 .63 .85 .63 .67 C .63 .39 .42 .27 .08 .20 C .11 .02 .26 -.08 .48 -.08 C .55 -.08 .62 -.07 .66 -.05 / like the digit 2 with a round foot
3EA / G M .25 .95 C .37 .95 .42 .90 .49 .78 L .85 .18 C .89 .09 .97 .05 1.09 .05 M .91 .98 L .28 .06 M .06 .19 C .06 .10 .11 .06 .22 .06 L .88 .06 / like Latin X on a bar with turned-up feet
3EC / G O .42 .39 .36 .35 M .06 .39 C .06 .81 .18 .93 .42 .96 C .62 .99 .77 1.00 .89 1.05 / a ring with a long flag at the top that sweeps to the right
3EE / G M .42 1.00 L .42 .00 M .06 .65 C .06 .75 .11 .79 .22 .79 L .60 .79 C .71 .79 .76 .75 .76 .65 / a cross whose bar turns down at both ends
2CEB / G W .5 O .23 .73 .19 .21 O .79 .73 .19 .21 M .00 .27 L 1.03 .27 / two rings side by side on a bar
2CED / G W .85 M .06 1.00 L .06 .00 M .73 1.00 L .73 .00 M .09 .96 L .70 .04 M .70 .96 L .09 .04 / two stems with a cross like Latin X between them
2CF2 / G M .06 .78 L .06 .35 C .06 .13 .15 .05 .32 .05 C .57 .05 .74 .19 .74 .47 C .74 .72 .57 .84 .25 .84 C .25 .93 .30 .96 .30 1.04 C .30 1.10 .26 1.12 .18 1.12 / a round pot, open at the upper left, with a small curl on top
2CE4 / G M .06 .75 L .06 .00 M .55 .72 L .12 .36 L .55 .04 L .23 -.22 / like a small Latin K whose foot turns back to the left, the sign for "and"
2CE5 / G W .6 M .40 -.23 L .40 .94 L .62 .94 C .80 .94 .89 .85 .89 .73 C .89 .59 .78 .52 .60 .52 L .40 .52 M .16 .32 L .16 .19 C .16 .01 .26 -.06 .40 -.06 C .54 -.06 .65 .01 .65 .19 L .65 .32 M .15 .23 L .05 -.11 M .66 .23 L .74 -.11 / like Latin P with a small letter mi across its stem
2CE6 / G W .7 M .33 -.23 L .33 .94 L .54 .94 C .72 .94 .82 .85 .82 .73 C .82 .58 .71 .49 .52 .49 L .33 .49 M .06 -.12 L .06 .35 L .60 .35 L .60 -.12 / like Latin P with a small gate across its stem
2CE7 / G W .5 M .52 -.23 L .52 .94 L .74 .94 C .92 .94 1.02 .87 1.02 .76 C 1.02 .62 .91 .56 .72 .56 L .52 .56 M .00 .37 L 1.08 .37 M .35 .18 C .12 .25 .05 .13 .05 .00 C .05 -.16 .17 -.22 .36 -.17 M 1.05 .18 C .82 .25 .75 .13 .75 .00 C .75 -.16 .86 -.22 1.05 -.17 / like Latin P with a bar across its stem and a small C on each side below it, the sign for the cross
2CE8 / G M .33 -.23 L .33 .94 L .54 .94 C .72 .94 .82 .85 .82 .73 C .82 .57 .71 .49 .52 .49 L .33 .49 M .00 .28 L .68 .28 / like Latin P with a bar across its stem
2CE9 / G W .8 M .34 -.23 L .34 .94 L .54 .94 C .72 .94 .82 .85 .82 .73 C .82 .59 .71 .54 .52 .54 L .34 .54 M .05 .33 L .62 -.09 M .64 .33 L .05 -.09 / like Latin P with a small X across its stem
2CEA / G O .35 .37 .28 .32 M .35 .69 L 1.14 .69 C 1.23 .69 1.28 .68 1.32 .67 M 1.14 .69 C .95 .69 .85 .55 .85 .36 C .85 .15 .97 .05 1.15 .05 C 1.23 .05 1.29 .06 1.32 .08 / a ring and a letter C under one bar
2CF9 / G D .10 .69 1.25 M .15 .69 L .66 .09 D .48 .69 1.25 M .55 .69 L 1.06 .09 / two falling strokes, each with a dot at its top, the full stop
2CFA / G D .61 .69 1.25 M .55 .69 L .05 .09 D .43 .16 1.1 / a rising stroke with a dot at its top, and a dot at its lower right, the direct question mark
2CFB / G D .09 .69 1.25 M .15 .69 L .66 .09 D .28 .16 1.1 / a falling stroke with a dot at its top, and a dot at its lower left, the indirect question mark
2CFC / G D .61 .69 1.25 M .55 .69 L .05 .09 D 1.01 .69 1.25 M .95 .69 L .45 .09 / two rising strokes, each with a dot at its top, the verse divider
2CFD / G M .40 .68 C .22 .68 .15 .61 .15 .52 C .15 .39 .25 .36 .25 .24 C .25 .13 .18 .08 .00 .08 / like a small thin Latin S, the fraction one half
2CFE / G W .4 M .17 .38 C .17 .19 .31 .22 .31 .00 D -.03 .18 D .51 .18 / a small wavy stroke with a dot on each side, the full stop
2CFF / G M .00 .90 C .12 .88 .22 .82 .28 .71 / a short falling curve, high up, the sign that divides words
""")
OWN_, OWNW_ = table("""
2C98 / G M .24 1.00 L .24 .56 C .24 .25 .36 .09 .60 .09 C .84 .09 .96 .25 .96 .56 L .96 1.00 M .24 .67 L .09 .00 M .96 .67 L 1.09 .00 / like the capital, but its legs spread outwards
2C8A / G M .83 1.01 C .71 .90 .61 .93 .44 .93 C .21 .93 .09 .81 .09 .64 C .09 .30 .63 .36 .63 .03 C .63 -.16 .50 -.26 .30 -.26 / like the capital, with its foot below the line
2CA2 / G M .08 -.45 L .08 .92 L .35 .92 C .58 .92 .68 .79 .68 .61 C .68 .39 .52 .28 .32 .28 L .08 .28 / like Latin p
2CA8 / G M .08 .96 L .55 .31 L .55 -.45 M 1.03 .96 L .55 .31 / like Latin Y with a stem that goes below the line
2CAA / G M .58 1.31 L .58 -.45 O .58 .51 .50 .44 / a ring with a long stem through it
2CAE / G M .08 .87 C .08 .48 .27 .25 .57 .25 C .87 .25 1.07 .48 1.07 .87 M .57 1.01 L .57 -.45 / a cup with a stem that goes below the line
2CC0 / G M .26 -.45 L .26 .93 L .51 .93 C .74 .93 .85 .80 .85 .63 C .85 .40 .70 .30 .48 .30 L .26 .30 M .01 -.03 L .68 -.03 / like Latin p with a bar across its stem
2CC4 / G M .03 .93 L .78 .93 L .26 .44 C .60 .44 .76 .30 .76 .08 C .76 -.15 .58 -.26 .32 -.26 C .18 -.26 .09 -.23 .00 -.20 / like the digit 3 with a flat top and its foot below the line
2CCA / G M .46 .21 C .22 .23 .08 .34 .08 .57 C .08 .80 .24 .94 .44 .94 C .70 .94 .82 .74 .82 .46 C .82 -.06 .59 -.36 .10 -.36 / like the digit 9 with an open bowl and its foot below the line
2CCC / G M .05 .83 C .18 .91 .29 .94 .41 .94 C .63 .94 .76 .84 .76 .69 C .76 .50 .61 .39 .38 .39 L .18 .39 M .38 .39 C .63 .39 .75 .26 .75 .07 C .75 -.17 .58 -.27 .35 -.27 C .21 -.27 .09 -.24 .01 -.20 / like the digit 3 with its foot below the line
2CCE / G M .08 -.44 L .40 .91 L .57 .91 C .81 .91 .92 .80 .92 .63 C .92 .43 .77 .31 .57 .31 L .46+1.5 .31 / like Latin p with a long leaning stem and an open bowl
2CD2 / G M .79 1.30 C .32 1.29 .08 1.00 .08 .51 C .08 .21 .22 .06 .43 .06 C .66 .06 .80 .21 .80 .43 C .80 .63 .66 .74 .43 .76 / like the digit 6 with an open bowl, taller than its neighbours
2CD4 / G M .34 -.44 L .34 .66 L .09 .66 C .09 .83 .24 .95 .51 .93 / like the capital, with a longer stem
2CDC / G M .85 1.26 C .71 1.33 .62 1.35 .52 1.35 C .34 1.35 .24 1.26 .24 1.15 C .24 .83 .84 .80 .84 .45 C .84 .19 .68 .07 .47 .07 C .22 .07 .08 .20 .08 .43 C .08 .66 .25 .79 .48 .80 / the Greek small delta, taller than its neighbours
2CE0 / G M .08 1.00 L .08 .57 C .08 .30 .26 .17 .52 .17 C .89 .17 1.08 .35 1.08 .63 C 1.08 .83 .96 .93 .80 .93 C .63 .93 .55 .80 .55 .63 L .55 -.44 / the Greek small phi in one stroke
2CE2 / G M .04 .93 L .94 .93 M .49 .93 L .49 .32 C .49 .15 .41 .06 .29 .06 C .16 .06 .08 .15 .08 .32 C .08 .49 .22 .59 .44 .59 C .71 .59 .86 .43 .86 .18 C .86 -.17 .66 -.37 .28 -.38 / like the capital, with a longer tail
3E4 / G M .46 .93 C .22 .93 .08 .78 .08 .52 C .08 .26 .24 .11 .47 .11 C .62 .11 .73 .15 .82 .21 M .82 1.01 L .82 -.45 / like Latin q with a bowl open at the top
3EC / G O .46 .45 .39 .39 M .08 .45 C .08 .82 .23 .92 .55 .99 C .80 1.05 .95 1.09 1.09 1.19 / a ring with a long flag at the top that sweeps to the right
3EE / G M .49 1.24 L .49 -.26 M .08 .77 C .08 .88 .14 .92 .26 .92 L .72 .92 C .86 .92 .94 .88 .94 .77 / a cross that rises high and goes below the line, with a bar turned down at both ends
2CF2 / G M .08 .87 L .08 .38 C .08 .15 .18 .07 .38 .07 C .65 .07 .81 .24 .81 .52 C .81 .81 .63 .94 .31 .94 C .32 1.07 .41 1.12 .41 1.20 C .41 1.28 .35 1.33 .23 1.33 / a round pot, open at the upper left, with a small curl on top
""")
OWN = {u: (t, "the small letter: " + w) for (u, t), w in zip(OWN_.items(), OWNW_.split("\n"))}
SMALL_ = {u: u + 1 for u in FORMS if u < 0x2CE4 or u in (0x2CEB, 0x2CED, 0x2CF2)}
MARKS_ = {
    0x2CEF: ("top", "M -.28 .27 C -.28 .18 -.22 .16 -.14 .16 L .14 .16 C .22 .16 .28 .14 .28 .05", "the sign for a final n: a wavy bar above"),
    0x2CF0: ("top", "M -.14 .05 L -.14 .33 M -.14 .19 L .18 .19", "rough breathing: a short stem above with a bar to the right"),
    0x2CF1: ("top", "M .14 .05 L .14 .33 M .14 .19 L -.18 .19", "smooth breathing: a short stem above with a bar to the left"),
}
ABOUT = "Coptic has capitals and small letters. Most small letters have the shape of their capital, a little smaller; some go below the line. Most letters come from Greek, and a few from Demotic Egyptian."
alphabet(globals(), FORMS, words=NOTES, small=SMALL_, own=OWN, bold=0.85, ease=0.7, depth=0.35, marks=MARKS_, pairs=lambda a, b: a not in (0x2C82, 0x2C84, 0x2C85, 0x2C88, 0x2CA2, 0x2CA6, 0x2CA7, 0x2CAE, 0x2CAF) and all(0x2C80 <= u < 0x2CB2 for u in (a, b)))
METRICS = (1210, -410)
_l = [chr(u) for u in FORMS]
_words = " ".join("".join(_l[(i * a + b) % len(_l)] for a, b in ((1, 0), (7, 3), (5, 1), (3, 2))[:2 + i % 3]) for i in range(len(_l)))
_l += [chr(u) for u in SMALL_.values()]; _m = [chr(u) for u in MARKS_]; _words += " " + " ".join(l + m for l in _l if l.isalpha() for m in _m) + " ⲕⲁϩⲓ ⲡⲛⲟⲩⲧⲉ ⲙⲛ ⲧⲡⲉ ⲁⲛⲟⲕ ⲡⲉ ⲡⲟⲩⲟⲉⲓⲛ ⲙⲡⲕⲟⲥⲙⲟⲥ ϣⲏⲣⲉ ϥϩⲉⲣⲟϥ ϫⲟⲉⲓⲥ ϭⲟⲙ ϯⲣⲏⲛⲏ ⲯⲩⲭⲏ ⲫⲱⲥ Ⲓⲏⲥⲟⲩⲥ Ⲡⲉⲭⲣⲓⲥⲧⲟⲥ"
QA = dict(
    code="Copt", ocr=None, letters=[c for c in _l if c not in ""], words=_words, ref="Ⲏ", marks=_m, joined=False,
    trusted=["npm/noto-sans-coptic"], pointed=_words, room=(-700, 1530))
ACCEPTED = {"a sharp corner in bold, drawn like the corners of Arbux Sans's Z, N and M": "ⲆⲌⲍⲚⲛⲜⲝⲸⲹⳄⳅ", "where two strokes meet": "ϭⳭⳮ⳹"}      # looked at zoomed in (qa_zoom.py)
