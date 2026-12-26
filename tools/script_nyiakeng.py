"""Arbux Nyiakeng Puachue Hmong: original drawings for the Hmong languages, in the script Chervang Kong Vang made in the 1980s. A preview until native readers approve it.

Narrow letters with square shoulders and small curls. Drawn with tools/alphabet.py. What every character must look like: docs/scripts/nyiakeng.txt.
"""
from alphabet import alphabet, table

FORMS, NOTES = table("""
1E100 / G M .05 .00 L .05 .72 C .05 .87 .11 .94 .25 .94 L .72 .94 M .63 .93 C .57 .90 .55 .84 .57 .75 C .60 .59 .70 .47 .70 .25 C .70 .12 .65 .05 .52 .05 C .40 .05 .34 .11 .34 .21 C .34 .30 .40 .34 .46 .32 / a stem and a bar at the top, whose right end runs down into a curl
1E101 / G M .22 .68 C .12 .64 .05 .70 .05 .79 C .05 .88 .12 .94 .23 .94 C .35 .94 .41 .87 .41 .73 L .41 .05 M .41 .73 C .41 .87 .48 .94 .60 .94 C .71 .94 .76 .87 .76 .72 L .76 .28 C .76 .13 .71 .05 .57 .05 L .23 .05 C .09 .05 .05 .12 .05 .24 C .05 .29 .05 .32 .06 .36 / two arches on one foot, with a curl at the upper left and a hook at the lower left
1E102 / G M .05 .00 L .05 .94 L .14 .94 L .38 .22 C .43 .10 .49 .05 .60 .05 C .69 .05 .75 .12 .75 .27 L .75 .72 C .75 .87 .69 .94 .58 .94 C .48 .94 .43 .87 .43 .78 C .43 .68 .48 .64 .58 .65 / like Latin N whose right side ends in a curl
1E103 / G M .00 .94 C .11 .96 .15 .92 .15 .82 L .15 .28 C .15 .13 .22 .05 .35 .05 L .54 .05 C .68 .05 .74 .13 .74 .28 L .74 .72 C .74 .87 .69 .94 .58 .94 C .48 .94 .43 .87 .43 .78 C .43 .68 .48 .64 .58 .65 e 0+1 / like Latin U with a hook at the left and a curl at the right
1E104 / G M .22 .68 C .12 .64 .05 .70 .05 .79 C .05 .88 .12 .94 .23 .94 C .35 .94 .41 .87 .41 .73 L .41 .27 C .41 .12 .35 .05 .23 .05 C .11 .05 .05 .12 .05 .22 C .05 .32 .11 .36 .22 .32 M .41 .73 C .41 .87 .48 .94 .58 .94 C .71 .94 .76 .87 .76 .72 L .76 .00 / a stem with a curl at the top and at the foot, then an arch
1E105 / G M .29 .94 C .14 .96 .05 .90 .05 .79 C .05 .65 .14 .55 .28 .50 C .14 .48 .05 .39 .05 .25 C .05 .12 .12 .05 .25 .05 C .37 .05 .42 .13 .45 .28 L .54 .72 C .57 .87 .62 .94 .69 .94 C .78 .94 .80 .87 .80 .72 L .80 .00 / like the digit 3 turned round, running up into an arch
1E106 / G M .05 1.00 L .05 .00 M .05 .30 C .06 .39 .14 .45 .25 .45 C .35 .45 .38 .39 .38 .28 C .38 .13 .45 .05 .55 .05 C .68 .05 .72 .13 .72 .28 L .72 .72 C .72 .87 .68 .94 .57 .94 C .46 .94 .41 .87 .41 .78 C .41 .68 .46 .64 .57 .65 e 0+1 / like Latin h whose right leg runs up into a curl
1E107 / G M .15 1.08 C .15 1.15 .18 1.18 .23 1.18 C .28 1.18 .31 1.15 .31 1.05 L .31 .27 C .31 .12 .26 .05 .17 .05 C .08 .05 .05 .10 .05 .21 C .05 .58 .82 .36 .82 .75 C .82 .88 .78 .94 .69 .94 C .58 .94 .55 .87 .55 .72 L .55 .27 C .55 .12 .60 .05 .69 .05 C .79 .05 .83 .12 .83 .21 C .83 .25 .83 .28 .82 .32 / a tall hooked stem and a looped stem, joined by a slanting stroke
1E108 / G M .07 1.00 L .07 .61 L .26 .61 C .40 .61 .45 .55 .45 .41 L .45 .25 C .45 .12 .40 .05 .26 .05 C .12 .05 .05 .10 .05 .22 C .05 .32 .11 .36 .22 .33 M .37 .61 L .37 .72 C .37 .87 .43 .94 .55 .94 C .68 .94 .72 .87 .72 .72 L .72 .00 / like the digit 5 with a curl at its foot, joined to an arch
1E109 / G M .03 .94 L .62 .94 C .62 .68 .57 .65 .40 .58 C .17 .48 .05 .41 .05 .25 C .05 .12 .12 .05 .26 .05 L .45 .05 C .57 .05 .64 .12 .64 .21 C .64 .32 .57 .36 .48 .32 / like the digit 2 with a bar at the top and a curl at its foot
1E10A / G M .00 .94 C .11 .96 .15 .92 .15 .82 L .15 .28 C .15 .13 .22 .05 .35 .05 L .62 .05 C .75 .05 .82 .13 .82 .28 L .82 1.00 M .48 1.00 L .48 .05 / like Latin W with square shoulders and a hook at the left
1E10B / G M .08 .62 C .03 .70 .05 .79 .06 .85 C .09 .95 .20 .98 .28 .90 L .43 .73 C .51 .64 .62 .67 .67 .76 M .67 1.00 L .67 .28 C .67 .13 .60 .05 .46 .05 L .25 .05 C .12 .05 .05 .12 .05 .22 C .05 .35 .14 .41 .31 .36 / a stem with a wave at the upper left and a foot that ends in a curl
1E10C / G M .05 .00 L .05 .98 L .32 .62 C .40 .73 .42 .94 .57 .94 C .66 .94 .71 .87 .71 .72 L .71 .28 C .71 .13 .66 .05 .54 .05 C .43 .05 .38 .12 .38 .21 C .38 .32 .43 .36 .53 .32 / like Latin M whose right side ends in a curl
1E10D / G M .60 .62 C .62 .67 .62 .72 .62 .76 C .62 .88 .55 .94 .42 .94 L .25 .94 C .11 .94 .05 .87 .05 .72 L .05 .00 M .05 .15 C .08 .22 .14 .27 .25 .27 L .42 .27 C .55 .27 .62 .21 .62 .00 / like Latin h with a hooked top and square shoulders
1E10E / G M .06 1.00 L .06 .62 M .06 .78 C .09 .88 .15 .94 .28 .94 L .42 .94 C .55 .94 .62 .87 .62 .72 L .62 .28 C .62 .13 .55 .05 .42 .05 L .23 .05 C .11 .05 .05 .12 .05 .24 C .05 .29 .05 .32 .06 .36 / a square bracket open at the left, with a short stem at its upper left and a hook at the foot
1E10F / G M .60 .62 C .62 .67 .62 .72 .62 .76 C .62 .88 .55 .94 .42 .94 L .25 .94 C .11 .94 .05 .87 .05 .72 L .05 .28 C .05 .13 .11 .05 .25 .05 L .40 .05 C .54 .05 .59 .13 .59 .27 L .59 .38 M .59 .27 C .59 .15 .65 .07 .75 .12 / like Latin C with square shoulders, whose foot turns up to a short stem with a tail
1E110 / G M .61 .62 C .62 .67 .62 .72 .62 .76 C .62 .88 .55 .94 .42 .94 L .25 .94 C .11 .94 .05 .87 .05 .72 L .05 .00 M .05 .12 C .06 .27 .17 .32 .26 .22 L .37 .12 C .48 .01 .64 .05 .64 .22 C .64 .32 .57 .36 .48 .32 / a hooked stem with a wave at its foot that ends in a curl
1E111 / G M .46 .66 C .57 .64 .63 .68 .63 .78 C .63 .88 .55 .94 .43 .94 L .28 .94 C .14 .94 .05 .87 .05 .73 C .05 .59 .15 .52 .37 .52 C .15 .50 .05 .41 .05 .25 C .05 .12 .14 .05 .28 .05 L .43 .05 C .57 .05 .65 .12 .65 .21 C .65 .32 .58 .36 .48 .32 b 0+2 / like the digit 3 turned round, with a curl at each end
1E112 / G M .22 .68 C .12 .64 .05 .70 .05 .79 C .05 .88 .12 .94 .23 .94 C .35 .94 .42 .87 .42 .73 L .42 .27 C .42 .12 .35 .05 .23 .05 C .11 .05 .05 .12 .05 .22 C .05 .32 .11 .36 .22 .32 M .42 .51 L .71 .51 M .71 1.00 L .71 .00 / a stem with a curl at the top and at the foot, joined by a bar to a stem
1E113 / G M .22 .68 C .13 .64 .05 .70 .05 .79 C .05 .88 .12 .94 .25 .94 L .46 .94 C .60 .94 .65 .88 .65 .78 C .65 .50 .05 .53 .05 .24 C .05 .12 .12 .05 .25 .05 L .46 .05 C .60 .05 .66 .12 .66 .21 C .66 .32 .60 .36 .49 .32 / like the digit 2 with a curl at each end
1E114 / G M .00 .94 C .12 .98 .20 .93 .19 .81 L .09 .00 M .09 .07 C .18 .50 .42 .79 .78 .96 C .65 .65 .60 .50 .60 .30 C .60 .12 .66 .02 .82 .07 / a hooked stem and an arch like a sail, with a foot to the right
1E115 / G M .05 1.00 L .05 .62 M .05 .78 C .09 .88 .15 .94 .28 .94 L .43 .94 C .58 .94 .65 .87 .65 .76 C .65 .53 .05 .45 .05 .18 L .05 .00 M .08 .28 C .17 .13 .32 .05 .46 .05 C .60 .05 .65 .13 .65 .22 C .65 .30 .63 .35 .60 .38 / like the digit 2 whose foot starts with a short stem and ends in a hook
1E116 / G M .25 .94 C .12 .96 .05 .90 .05 .79 C .05 .62 .15 .50 .32 .45 C .20 .42 .12 .36 .12 .27 C .12 .12 .20 .05 .32 .05 L .51 .05 C .66 .05 .73 .13 .73 .28 L .73 .72 C .73 .87 .68 .94 .57 .94 C .46 .94 .42 .87 .42 .78 C .42 .68 .46 .64 .57 .65 e 0+1 / like the digit 3 turned round, running up into a curl at the right
1E117 / G M .00 .93 L .57 .93 C .69 .93 .71 .87 .68 .73 L .61 .38 C .57 .18 .62 .01 .78 .07 M .19 .93 L .19 -.16 C .19 -.25 .17 -.29 .12 -.29 C .08 -.29 .04 -.27 .03 -.19 / two stems under a bar, the left one long and hooked, the right one with a foot
1E118 / G M .05 1.00 L .05 .28 C .05 .13 .11 .05 .25 .05 L .46 .05 C .65 .05 .72 .15 .72 .32 C .72 .59 .36 .55 .36 .78 C .36 .88 .43 .94 .52 .94 C .63 .94 .70 .88 .70 .78 C .70 .58 .33 .53 .33 .28 / a stem and a figure 8, joined at the foot
1E119 / G M .22 .68 C .12 .64 .05 .70 .05 .79 C .05 .88 .12 .94 .25 .94 C .38 .94 .45 .87 .45 .76 C .45 .48 .05 .52 .05 .25 C .05 .12 .12 .05 .26 .05 L .48 .05 C .62 .05 .68 .13 .68 .28 L .68 1.00 b 0+2 / like the digit 2 with a curl at the top, whose foot runs up into a stem
1E11A / G M .02 .93 L .43 .93 C .57 .93 .63 .87 .63 .72 L .63 .28 C .63 .13 .57 .05 .43 .05 L .23 .05 C .11 .05 .05 .12 .05 .24 C .05 .29 .05 .32 .06 .36 M .34 .92 C .25 .82 .18 .73 .18 .64 C .18 .52 .25 .47 .35 .52 / a square bracket open at the left, with a curl that hangs from its top bar
1E11B / G M .02 .93 L .51 .93 C .65 .93 .71 .87 .71 .72 L .71 .00 M .31 .92 C .14 .73 .05 .50 .05 .27 C .05 .12 .11 .05 .23 .05 C .35 .05 .42 .12 .42 .21 C .42 .32 .35 .36 .25 .32 / a stem under a bar, with a long curl at the left
1E11C / G M .21 .67 C .12 .64 .05 .70 .05 .79 C .05 .88 .12 .94 .25 .94 L .43 .94 C .57 .94 .64 .87 .64 .72 L .64 .00 M .05 .38 L .05 .00 M .05 .13 C .08 .22 .15 .27 .34 .27 C .52 .27 .60 .22 .64 .13 / a stem with a curl at the upper left and an arch at the lower left
1E11D / G M .19 .87 C .18 .96 .05 .98 .05 .84 L .05 .00 M .05 .19 C .12 .58 .38 .92 .78 .93 M .68 .92 C .58 .75 .77 .53 .77 .27 C .77 .12 .71 .05 .58 .05 C .46 .05 .40 .12 .40 .21 C .40 .32 .46 .36 .57 .32 / a hooked stem and an arch like a sail that runs down into a curl
1E11E / G M .05 .00 L .05 .72 C .05 .87 .11 .93 .25 .93 L .74 .93 M .52 .87 C .40 .82 .34 .73 .34 .58 L .34 .28 C .34 .13 .40 .05 .52 .05 C .65 .05 .70 .13 .70 .28 L .70 .58 C .70 .73 .65 .82 .52 .87 / a stem and a bar at the top, from which a tall ring hangs
1E11F / G M .20 .68 C .11 .64 .05 .70 .05 .79 C .05 .88 .11 .94 .22 .94 C .34 .94 .38 .87 .38 .73 L .38 .66 M .38 .73 C .38 .87 .43 .94 .54 .94 C .66 .94 .70 .87 .70 .72 L .70 .28 C .70 .13 .63 .05 .49 .05 L .25 .05 C .12 .05 .05 .12 .05 .22 C .05 .35 .14 .41 .31 .36 / a square bracket open at the left, with a curl and a short stem at the top and a curl at the foot
1E120 / G M .51 .66 C .62 .64 .67 .68 .67 .78 C .67 .88 .60 .94 .48 .94 L .25 .94 C .11 .94 .05 .87 .05 .72 L .05 .28 C .05 .13 .09 .05 .21 .05 C .32 .05 .35 .13 .35 .27 L .35 .38 M .35 .27 C .35 .13 .40 .05 .52 .05 C .63 .05 .68 .13 .68 .24 C .68 .29 .68 .32 .66 .36 / a square bracket open at the right, with a curl at the top and a letter like Latin w at its foot
1E121 / G M .22 .69 C .13 .65 .05 .71 .05 .79 C .05 .89 .14 .94 .28 .94 L .42 .94 C .57 .94 .63 .86 .63 .75 C .63 .48 .05 .45 .05 .21 L .05 .06 L .63 .06 L .63 .29 / like the digit 2 with a curl at the top and a foot that turns up
1E122 / G M .40 1.02 C .51 .92 .35 .76 .02 .65 L .64 .65 C .23 .61 .05 .44 .05 .24 C .05 .12 .12 .05 .25 .05 L .43 .05 C .57 .05 .65 .12 .65 .21 C .65 .32 .58 .36 .48 .32 / a bent stroke over a bar, whose right end turns back into a bowl with a curl
1E123 / G M .04 1.00 C .05 .87 .06 .78 .18 .78 L .35 .78 C .49 .78 .54 .72 .52 .58 L .44 .30 C .40 .13 .45 .01 .61 .07 M .00 .78 L .23 .78 / a hooked bar that turns down into a stem with a foot
1E124 / G M .22 .68 C .12 .64 .05 .70 .05 .79 C .05 .88 .12 .94 .25 .94 C .40 .94 .47 .87 .47 .72 L .47 .00 / a stem with a curl at its upper left
1E125 / G M .03 .76 C .03 .88 .09 .94 .22 .94 L .34 .94 C .48 .94 .53 .88 .53 .78 C .53 .64 .48 .58 .34 .58 L .10 .58 L .10 .28 C .10 .13 .15 .05 .29 .05 C .43 .05 .50 .12 .50 .21 C .50 .32 .43 .36 .32 .32 / like the digit 2 with a square waist and a curl at its foot
1E126 / G M .51 .70 C .40 .62 .37 .68 .34 .79 C .31 .90 .26 .94 .20 .94 C .09 .94 .05 .87 .05 .72 L .05 .28 C .05 .13 .11 .05 .25 .05 C .38 .05 .45 .12 .45 .21 C .45 .32 .38 .36 .29 .32 / like Latin C with a wave at the top and a curl at the foot
1E127 / G M .03 .93 L .56 .93 L .31 .61 C .48 .59 .59 .45 .59 .30 C .59 .13 .51 .05 .37 .05 L .25 .05 C .12 .05 .05 .12 .05 .22 C .05 .32 .11 .36 .22 .32 / like the digit 3 with a flat top and a curl at its foot
1E128 / G O .22 .50 .17 .44 M .38 .51 L .68 .51 M .68 1.00 L .68 .00 / a tall ring joined by a bar to a stem
1E129 / G M .42 .70 C .52 .67 .58 .72 .58 .81 C .58 .90 .51 .94 .40 .94 L .23 .94 C .11 .94 .05 .90 .05 .82 C .05 .76 .11 .72 .20 .72 C .11 .72 .05 .68 .05 .61 C .05 .53 .12 .49 .25 .49 L .40 .49 C .52 .49 .58 .42 .58 .27 C .58 .12 .52 .05 .38 .05 L .23 .05 C .11 .05 .05 .12 .05 .21 C .05 .25 .05 .28 .06 .32 / like the digit 3 turned round, running down into a second bowl open at the left
1E12A / G M .00 .93 L .20 .93 L .20 .00 M .20 .54 L .59 .54 M .22 .08 C .22 .21 .29 .22 .37 .16 L .43 .10 C .52 .02 .60 .07 .60 .15 C .60 .18 .59 .21 .58 .24 / a stem with a bar at its upper left, a bar at its right and a wave at its foot
1E12B / G M .00 .93 L .53 .93 M .32 .87 C .20 .82 .14 .73 .14 .58 L .14 .28 C .14 .13 .20 .05 .32 .05 C .44 .05 .49 .13 .49 .28 L .49 .58 C .49 .73 .44 .82 .32 .87 / a tall ring that hangs from a bar
1E12C / G M .23 .68 C .14 .64 .06 .70 .06 .79 C .06 .88 .14 .94 .26 .94 L .38 .94 C .51 .94 .58 .88 .58 .76 C .58 .62 .51 .55 .37 .51 C .51 .48 .59 .41 .59 .25 C .59 .12 .52 .05 .38 .05 L .25 .05 C .12 .05 .05 .12 .05 .22 C .05 .32 .11 .36 .22 .32 / like the digit 3 with a curl at each end
1E137 / G W 0.7 M .46 .94 L .25 .94 C .11 .94 .05 .88 .05 .78 C .05 .68 .11 .64 .22 .64 C .32 .64 .40 .70 .42 .78 M .42 .78 L .42 .50 b 0+1 / a small raised letter like the digit 9
1E138 / G W .8 M .00 .72 C .25 .72 .36 .81 .36 1.00 L .36 .50 / a small raised stem with a curve at its left
1E139 / G W .8 M .05 1.00 L .05 .50 M .05 .67 C .09 .76 .18 .81 .36 .80 L .36 .73 / a small raised letter like Latin r
1E13A / G W .8 M .23 1.00 L .23 .76 M .05 .50 L .05 .59 C .05 .72 .11 .76 .23 .76 C .37 .76 .43 .72 .43 .50 / a small raised arch with a stem on top
1E13B / G W .8 M .03 .94 L .43 .94 M .38 .92 C .15 .87 .05 .78 .05 .68 C .05 .59 .11 .55 .23 .55 C .37 .55 .42 .59 .42 .65 C .42 .71 .40 .74 .37 .75 e 0+1 / a small raised letter like the digit 2 with a bar at the top
1E13C / G M .19 .68 C .10 .64 .05 .70 .05 .79 C .05 .88 .11 .94 .22 .94 C .34 .94 .38 .87 .38 .73 L .38 .66 M .38 .73 C .38 .87 .43 .94 .54 .94 C .66 .94 .70 .87 .70 .72 L .70 -.33 / a long stem with a curl and a short stem at its upper left
1E13D / G M .05 1.00 L .05 .07 L .36 .07 L .36 .32 C .36 .48 .42 .55 .52 .55 C .64 .55 .69 .48 .69 .32 L .69 .07 L .83 .07 / like Latin L whose foot runs up into an arch
1E140 / G M .32 .94 C .14 .94 .05 .85 .05 .67 L .05 .32 C .05 .13 .14 .05 .32 .05 C .52 .05 .61 .13 .61 .32 L .61 .67 C .61 .85 .52 .94 .32 .94 / the digit 0: a ring with square shoulders
1E141 / G M .05 1.00 L .05 .00 / the digit 1: a plain stem
1E142 / G M .05 1.00 L .05 .52 L .42 .52 L .42 .00 / the digit 2: two short stems joined by a bar in a step
1E143 / G M .20 .68 C .11 .64 .05 .70 .05 .79 C .05 .88 .11 .94 .22 .94 C .34 .94 .38 .87 .38 .73 L .38 .00 M .38 .73 C .38 .87 .43 .94 .54 .94 C .66 .94 .72 .88 .72 .79 C .72 .70 .66 .64 .56 .68 M .12 .39 L .63 .39 / the digit 3: a stem with two curls at the top and a bar across it
1E144 / G M .07 .70 L .07 .93 L .61 .93 L .61 .28 C .61 .13 .54 .05 .40 .05 L .26 .05 C .12 .05 .05 .12 .05 .22 C .05 .33 .12 .41 .29 .37 / the digit 4: a square bracket open at the left, with a curl at its foot
1E145 / G M .00 .93 L .18 .93 L .42 .03 L .67 .93 L .84 .93 / the digit 5: like Latin V with a short bar at each top end
1E146 / G M .22 .68 C .12 .64 .05 .70 .05 .79 C .05 .88 .12 .94 .25 .94 L .37 .94 C .49 .94 .55 .87 .55 .72 L .55 .00 M .01 .35 C .26 .38 .52 .27 .55 .00 / the digit 6: a stem with a curl at the upper left and a curved stroke below
1E147 / G M .05 1.00 L .05 .28 C .05 .13 .11 .05 .25 .05 L .42 .05 C .55 .05 .63 .12 .63 .25 C .63 .41 .54 .50 .32 .52 C .52 .55 .60 .62 .60 .76 C .60 .88 .55 .94 .46 .94 C .38 .94 .34 .92 .32 .87 / the digit 7: a stem joined at the foot to a letter like the digit 3
1E148 / G M .63 .68 C .66 .75 .65 .81 .65 .84 C .63 .92 .55 .94 .43 .94 L .25 .94 C .11 .94 .05 .87 .05 .75 C .05 .61 .12 .54 .28 .54 L .51 .54 C .26 .48 .14 .38 .14 .24 C .14 .12 .22 .05 .34 .05 L .42 .05 C .54 .05 .60 .12 .60 .21 C .60 .30 .55 .33 .46 .30 / the digit 8: a square hook over a bowl that ends in a curl
1E149 / G M .18 .68 C .11 .64 .05 .70 .05 .79 C .05 .88 .11 .94 .22 .94 C .34 .94 .40 .88 .40 .76 C .40 .56 .25 .48 .06 .33 L .56 .07 L .75 1.00 / the digit 9: like the digit 2 with a curl at the top, whose foot runs up into a stem
1E14E / G M .20 .33 C .31 .36 .36 .30 .36 .21 C .36 .12 .31 .05 .20 .05 C .09 .05 .05 .13 .05 .28 L .05 .72 C .05 .87 .09 .94 .20 .94 C .28 .94 .32 .87 .37 .72 L .70 .06 L .72 .06 L .72 1.21 b 0+1 / a tall bracket with a curl at its foot, joined by a slanting stroke to a long stem
1E14F / G W 0.3 O .51 .52 .45 .46 M .35 .75 L .35 .57 L .44 .57 C .51 .57 .53 .54 .53 .47 L .53 .39 C .53 .33 .51 .30 .44 .30 C .37 .30 .34 .32 .34 .38 C .34 .42 .37 .44 .41 .42 e 0+1 M .49 .57 L .49 .63 C .49 .70 .52 .73 .58 .73 C .64 .73 .67 .70 .67 .63 L .67 .26 / a ring with a small letter in it, like the digit 5 joined to an arch
""")
MARKS_ = {
    0x1E130: ("top", "M 0 .03 L 0 .33", "a tone sign: a short stem above"),
    0x1E131: ("top", "M -.21 .07 L .21 .07 D 0 .3", "a tone sign: a bar above with a dot over it"),
    0x1E132: ("top", "M -.2 .25 C -.17 .01 .17 .01 .2 .25", "a tone sign: a cup above"),
    0x1E133: ("top", "O 0 .18 .13 .14", "a tone sign: a ring above"),
    0x1E134: ("top", "M -.21 .07 L .21 .07", "a tone sign: a bar above"),
    0x1E135: ("top", "M -.2 .04 C -.17 .28 .17 .28 .2 .04", "a tone sign: an arch above"),
    0x1E136: ("top", "O 0 .18 .14 .13 M 0 .31 L 0 .48", "a tone sign: a ring above with a short stem on it"),
}
ABOUT = "Nyiakeng Puachue Hmong letters are narrow, with square shoulders and small curls at their ends, and are as tall as capitals. Tone signs stand above the vowel."
alphabet(globals(), FORMS, words=NOTES, bold=0.64, high=0.95, depth=0.35, marks=MARKS_, pairs=lambda a, b: max(a, b) < 0x1E12D and a not in (0x1E125, 0x1E129, 0x1E12A, 0x1E100, 0x1E10D, 0x1E10E, 0x1E115, 0x1E11D, 0x1E120, 0x1E121, 0x1E122))
METRICS = (1210, -410)
_l = [chr(u) for u in FORMS]
_words = " ".join("".join(_l[(i * a + b) % len(_l)] for a, b in ((1, 0), (7, 3), (5, 1), (3, 2))[:2 + i % 3]) for i in range(len(_l)))
_m = [chr(u) for u in MARKS_]; _words += " " + " ".join(l + m for l in _l[:45] if l != "᜕" for m in _m)
QA = dict(
    code="Hmnp", ocr=None, letters=[c for c in _l if c not in "ꥒᨙᨚ᜕᜴ߺᮂᮡᮦᮧ᮪ᤣᤤᤥᤦᤩᤫᤰᤱᤳᤴᤵᤶᤷᤸꯣꯤꯦꯧ꯬ꫫꫮꫯꫵᰤᰥᰦᰧᰨᰩᰪᰫᰴᰵꨯꨰꨳꨴꩍᯧᯪᯫᯬᯮ᯲᯳ꠣꠤꠧꢀꢁꢴꢵꢷꢸꢹꢺꢻꢼꢽꢾꢿꣀꣁꣂꣃ"], words=_words, ref="𞄀", marks=_m, joined=False,
    trusted=["npm/noto-serif-np-hmong", "noto/NotoSerifNyiakengPuachueHmong-Regular.ttf"], pointed=_words, room=(-560, 1530))
ACCEPTED = {"a sharp corner in bold, drawn like the corners of Arbux Sans's Z, N and M": "𞄌𞄧𞄷", "where two strokes meet": "𞄔𞄨𞄪𞄻𞅇𞅉𞅏𞄙𞅎"}      # looked at zoomed in (qa_zoom.py)
