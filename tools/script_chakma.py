"""Arbux Chakma: original drawings for the Chakma language of Bangladesh and north-east India. A preview until native readers approve it.

Round open bowls. Drawn with tools/alphabet.py. What every character must look like: docs/scripts/chakma.txt.
"""
from alphabet import Mark, alphabet, draw, table
from more_forms import add_forms

FORMS, NOTES = table("""
11103 / G M .08 .70 C .11 .87 .25 .98 .45 .98 C .72 .98 .86 .79 .86 .52 C .86 .22 .72 .05 .45 .05 C .25 .05 .12 .13 .08 .30 M .86 .52 C .86 .79 1.00 .98 1.25 .98 C 1.51 .98 1.64 .79 1.64 .52 C 1.64 .22 1.51 .05 1.26 .05 C 1.17 .05 1.11 .07 1.06 .11 / two rings side by side, the left one open at the left and the right one open at the foot
11104 / G M .05 .80 C .14 .90 .23 .94 .34 .94 C .57 .94 .65 .76 .65 .55 C .65 .30 .58 .15 .42 .15 C .31 .15 .24 .22 .24 .33 C .24 .47 .35 .55 .54 .55 C .75 .55 .89 .45 .96 .25 M .97 -.01 L .97 .35 C .97 .61 1.05 .81 1.21 .99 / a hook with a ring at its foot, joined to a stem that leans to the right at the top
11105 / G M .09 .67 C .11 .87 .25 .98 .48 .98 C .69 .98 .80 .88 .80 .75 C .80 .41 .08 .58 .08 .25 C .08 .12 .22 .05 .45 .05 C .69 .05 .83 .15 .83 .39 / like the digit 2 with a round foot that comes up at the right
11106 / G M .08 .72 C .15 .90 .31 .97 .54 .97 C .85 .97 .97 .81 .97 .56 C .97 .33 .85 .15 .63 .02 C .69 .38 .62 .56 .38 .56 C .17 .56 .08 .45 .08 .32 C .08 .21 .15 .14 .26 .14 C .37 .14 .43 .21 .43 .32 C .43 .42 .37 .48 .26 .48 / a big arch whose foot turns back into an arch with a ring
11107 / G M .29 .04 C .14 .18 .08 .35 .08 .55 C .08 .81 .22 .98 .44 .98 C .69 .98 .82 .82 .82 .52 M .82 .52 C .82 .82 .95 .98 1.20 .98 C 1.43 .98 1.56 .81 1.56 .55 C 1.56 .35 1.49 .18 1.34 .04 / two arches with a short middle stem
11108 / G M .29 .04 C .12 .18 .08 .32 .08 .50 C .08 .81 .26 .98 .55 .98 C .88 .98 1.05 .79 1.05 .48 C 1.05 .21 .97 .05 .82 .05 C .71 .05 .65 .13 .65 .24 C .65 .36 .77 .43 1.03 .41 / an arch whose right foot ends in a ring
11109 / G M .29 .04 C .14 .18 .08 .32 .08 .50 C .08 .81 .26 .98 .56 .98 C .86 .98 1.05 .81 1.05 .50 C 1.05 .32 .98 .18 .83 .04 / a big ring open at the foot
1110A / G M .06 .90 C .28 .98 .47 .90 .47 .65 C .47 .44 .34 .25 .06 .18 C .46 -.02 1.05 .02 1.05 .61 C 1.05 .76 1.00 .87 .92 .96 M 1.03 .36 C 1.09 .13 1.20 .05 1.35 .05 C 1.65 .05 1.79 .24 1.79 .55 C 1.79 .82 1.62 .97 1.35 .98 / a letter like the digit 2 whose foot runs into two bowls
1110B / G M .80 .80 C .71 .93 .60 .98 .46 .98 C .23 .98 .08 .90 .08 .75 C .08 .61 .20 .55 .43 .55 M .28 .55 C .15 .52 .08 .44 .08 .32 C .08 .13 .23 .05 .45 .05 C .68 .05 .82 .13 .85 .32 / like the Greek letter epsilon
1110C / G M .06 .90 C .28 .98 .47 .90 .47 .65 C .47 .44 .34 .25 .06 .18 C .54 -.04 1.05 .10 1.05 .61 C 1.05 .76 .98 .90 .89 1.02 / like the digit 2 whose foot curves up into a tall right side
1110D / G M .18 .90 C .42 .98 .59 .87 .59 .61 C .59 .25 .45 .05 .25 .05 C .14 .05 .08 .12 .08 .22 C .08 .33 .15 .40 .28 .40 C .51 .40 .54 .05 .82 .05 C 1.06 .05 1.19 .25 1.19 .58 C 1.19 .76 1.12 .90 1.02 1.02 / a hook with a ring at its foot that runs into a bowl
1110E / G W .9 M .31 .91 C .39 .91 .45 .81 .45 .71 C .45 .61 .38 .55 .28 .55 C .17 .55 .09 .61 .09 .72 C .09 .88 .28 .98 .51 .98 C .80 .98 .95 .84 .95 .65 C .95 .45 .91 .35 .77 .35 C .66 .35 .60 .41 .60 .49 C .60 .59 .68 .63 .77 .63 C .86 .63 .93 .60 .97 .52 C .95 .19 .77 .05 .49 .05 C .26 .05 .12 .15 .08 .32 / a ring at the upper left that runs over into a second ring, and a bowl below
1110F / G M .06 .88 C .28 .96 .47 .87 .47 .64 C .47 .42 .34 .25 .06 .18 C .54 -.04 1.02 .08 1.02 .56 L 1.02 .70 M .74 .88 C .82 .76 .91 .70 1.02 .70 C 1.17 .70 1.26 .79 1.29 .98 / like the digit 2 whose foot curves up into a right side with a cup on top
11110 / G M .08 .73 C .11 .90 .23 .98 .38 .98 C .52 .98 .59 .92 .59 .82 C .59 .61 .11 .58 .11 .25 C .11 .12 .20 .05 .38 .05 C .58 .05 .69 .13 .74 .30 M .48 .64 C .57 .57 .66 .54 .77 .54 C .97 .54 1.08 .62 1.08 .79 C 1.08 .88 1.05 .93 .97 .98 / like the digit 2 with a round foot, and a cup that branches off to the right
11111 / G O .43 .51 .35 .39 M .22 .82 C .46 1.04 1.00 1.02 1.39 .82 M .78 .54 L 1.35 .54 L .86 .05 L 1.39 .05 / a ring with a long stroke over the top, joined to a letter like Latin z
11112 / G O .43 .51 .35 .39 M .22 .82 C .46 1.04 1.00 1.02 1.39 .82 M .78 .54 L 1.08 .54 C 1.28 .54 1.36 .44 1.36 .30 C 1.36 .15 1.26 .05 1.12 .05 C 1.02 .05 .95 .12 .95 .20 C .95 .29 1.02 .34 1.12 .34 C 1.22 .34 1.29 .32 1.35 .27 / a ring with a long stroke over the top, joined to a hook that ends in a ring
11113 / G M .13 .68 C .17 .87 .31 .98 .52 .98 C .72 .98 .82 .90 .82 .76 C .82 .50 .38 .18 .05 .07 L .91 .07 / like the digit 2
11114 / G M .06 .90 C .28 .98 .47 .90 .47 .65 C .47 .44 .34 .25 .06 .18 C .69 -.12 1.15 .33 1.15 .73 C 1.15 .88 1.08 .98 .95 .98 C .85 .98 .78 .92 .78 .82 C .78 .73 .85 .68 .95 .68 C 1.05 .68 1.11 .70 1.15 .76 / like the digit 2 whose foot curves up into a ring at the upper right
11115 / G M .32 .04 C .14 .19 .08 .35 .08 .55 C .08 .81 .22 .98 .43 .98 C .60 .98 .68 .88 .68 .75 C .68 .61 .63 .53 .63 .42 C .63 .32 .71 .26 .85 .26 C .98 .26 1.05 .32 1.05 .42 C 1.05 .53 1.00 .61 1.00 .75 C 1.00 .88 1.09 .98 1.26 .98 C 1.48 .98 1.61 .81 1.61 .55 C 1.61 .35 1.54 .19 1.34 .04 / two arches joined by a deep narrow cup
11116 / G O .48 .52 .42 .46 M .90 .52 C .90 .81 1.03 .98 1.28 .98 C 1.54 .98 1.67 .79 1.67 .52 C 1.67 .22 1.54 .05 1.29 .05 C 1.20 .05 1.14 .07 1.09 .11 / two rings side by side, the right one open at the foot
11117 / G O .48 .52 .41 .46 O 1.30 .52 .41 .46 / two rings side by side
11118 / G M .08 .70 C .11 .87 .25 .98 .45 .98 C .72 .98 .86 .79 .86 .52 C .86 .22 .72 .05 .45 .05 C .25 .05 .12 .13 .08 .30 / a ring open at the left
11119 / G M .26 .02 C .12 .16 .08 .32 .08 .50 C .08 .81 .25 .98 .52 .98 C .82 .98 .98 .81 .98 .50 C .98 .32 .94 .16 .82 .02 C .75 .15 .66 .21 .54 .21 C .42 .21 .32 .15 .26 .02 / a ring with two points at the foot and a hollow between them
1111A / G W .9 M .32 .02 C .14 .18 .08 .35 .08 .55 C .08 .82 .23 .98 .45 .98 C .72 .98 .85 .78 .85 .48 C .85 .25 .82 .13 .71 .13 C .57 .13 .48 .25 .48 .41 C .48 .59 .62 .71 .83 .71 C 1.06 .71 1.18 .59 1.18 .41 C 1.18 .25 1.11 .13 .97 .13 C .86 .13 .82 .27 .82 .48 C .82 .78 .95 .98 1.23 .98 C 1.45 .98 1.58 .81 1.58 .55 C 1.58 .35 1.52 .18 1.34 .02 / two arches that cross in the middle, with a wide ring over their inner feet
1111B / G M .29 1.00 C .14 .85 .08 .70 .08 .53 C .08 .22 .25 .05 .55 .05 C .85 .05 1.02 .22 1.02 .53 C 1.02 .70 .95 .85 .80 1.00 / a big ring open at the top
1111C / G M .29 1.00 C .14 .85 .08 .70 .08 .53 C .08 .22 .25 .05 .55 .05 C .86 .05 1.05 .22 1.05 .58 C 1.05 .84 .97 .98 .77 .98 C .66 .98 .60 .92 .60 .82 C .60 .72 .66 .65 .77 .65 C .88 .65 .97 .68 1.03 .75 / a deep bowl whose right side ends in a ring at the top
1111D / G M .26 .98 C .12 .84 .08 .70 .08 .52 C .08 .21 .23 .05 .54 .05 C .85 .05 .99 .21 .99 .52 C .99 .70 .94 .84 .82 .98 C .75 .87 .66 .82 .54 .82 C .42 .82 .32 .87 .26 .98 / a ring with two points at the top and a hollow between them
1111E / G M .08 .70 C .11 .87 .25 .98 .45 .98 C .72 .98 .86 .79 .86 .52 C .86 .22 .72 .05 .45 .05 C .25 .05 .12 .13 .08 .30 M .80 .84 C 1.00 .96 1.15 .98 1.26 .98 C 1.42 .98 1.52 .93 1.52 .82 C 1.52 .75 1.46 .68 1.40 .62 e 0+1 M .86 .44 C 1.00 .48 1.09 .48 1.20 .48 C 1.40 .48 1.49 .41 1.49 .27 C 1.49 .13 1.40 .05 1.29 .05 C 1.23 .05 1.18 .07 1.15 .10 / a ring open at the left, with two hooks at its right
1111F / G M .35 .99 C .15 .84 .08 .67 .08 .47 C .08 .21 .20 .05 .42 .05 C .66 .05 .82 .21 .82 .44 C .82 .56 .75 .63 .65 .63 C .54 .63 .48 .56 .48 .44 C .48 .21 .65 .05 .89 .05 C 1.09 .05 1.22 .21 1.22 .47 C 1.22 .67 1.14 .84 .94 .99 / two bowls that cross in the middle and form a small ring
11120 / G M .38 .99 C .17 .84 .08 .67 .08 .47 C .08 .21 .20 .05 .40 .05 C .57 .05 .65 .15 .65 .30 L .65 .41 M .65 .30 C .65 .15 .72 .05 .89 .05 C 1.09 .05 1.22 .21 1.22 .47 C 1.22 .67 1.12 .84 .91 .99 / like the Greek letter omega in small letters
11121 / G M .89 .81 C .83 .93 .72 .98 .55 .98 C .38 .98 .27 .92 .27 .81 C .27 .61 .75 .50 .75 .25 C .75 .13 .65 .05 .46 .05 C .26 .05 .12 .13 .08 .30 M .63 .50 C .72 .56 .83 .61 .95 .61 C 1.11 .61 1.19 .52 1.19 .38 C 1.19 .24 1.09 .13 .95 .02 / like Latin S with an arch that branches off to the right
11122 / G O .48 .52 .42 .47 M .82 .83 C 1.02 .96 1.18 .98 1.31 .98 C 1.48 .98 1.58 .93 1.58 .82 C 1.58 .75 1.52 .68 1.45 .62 e 0+1 M .90 .42 C 1.03 .48 1.15 .48 1.26 .48 C 1.46 .48 1.55 .41 1.55 .27 C 1.55 .13 1.46 .05 1.35 .05 C 1.29 .05 1.25 .07 1.22 .10 / a ring with two hooks at its right
11123 / G M .49 .05 C .20 .13 .08 .30 .08 .53 C .08 .82 .23 .98 .45 .98 C .86 .98 .80 .05 1.26 .05 C 1.51 .05 1.64 .22 1.64 .52 C 1.64 .78 1.51 .93 1.23 .98 / an arch that runs down into a bowl, a big lying S
11124 / G O .48 .52 .42 .47 / a ring
11125 / G M .08 .70 C .11 .87 .25 .98 .45 .98 C .72 .98 .86 .79 .86 .52 C .86 .22 .72 .05 .45 .05 C .25 .05 .12 .13 .08 .30 M .86 .52 C .86 .22 1.02 .05 1.26 .05 C 1.54 .05 1.68 .22 1.68 .53 C 1.68 .81 1.54 .98 1.29 .98 C 1.23 .98 1.17 .96 1.11 .94 / two rings side by side, the left one open at the left and the right one open at the top
11126 / G M .52 .98 C .22 .92 .08 .72 .08 .44 C .08 .18 .20 .05 .40 .05 C .78 .05 .83 .98 1.32 .98 C 1.52 .98 1.63 .84 1.63 .61 C 1.63 .32 1.49 .13 1.18 .05 / a bowl that runs up into an arch
11136 / G O .43 .58 .35 .53 / the digit 0: a tall ring
11137 / G M .00 1.13 C .46 .96 .72 .65 .72 .36 C .72 .16 .62 .05 .42 .05 C .23 .05 .12 .16 .12 .36 C .12 .65 .38 .95 .88 1.12 / the digit 1: a loop whose ends cross at the top
11138 / G M .17 .75 C .20 1.01 .34 1.12 .55 1.12 C .74 1.12 .83 1.05 .83 .92 C .83 .62 .46 .35 .02 .32 C .38 .25 .62 .16 .85 -.08 / the digit 2: like the digit 2 with a foot that slants down
11139 / G M .43 1.15 C .17 1.02 .08 .82 .08 .56 C .08 .22 .28 .05 .57 .05 C .86 .05 1.03 .22 1.03 .50 C 1.03 .70 .91 .82 .72 .82 C .57 .82 .48 .73 .48 .62 C .48 .52 .55 .45 .65 .45 C .74 .45 .79 .52 .79 .61 C .79 .68 .75 .75 .69 .78 / the digit 3: a bowl whose right side turns in to a small ring
1113A / G M .17 .73 C .57 .65 .80 .84 .80 .99 C .80 1.07 .74 1.12 .63 1.12 C .34 1.12 .08 .82 .08 .50 C .08 .21 .23 .05 .48 .05 C .65 .05 .77 .12 .87 .26 / the digit 4: like Latin e that leans
1113B / G M .11 1.11 C .52 1.22 .75 .99 .75 .58 C .75 .25 .57 .05 .29 .05 C .15 .05 .08 .12 .08 .24 C .08 .45 .36 .56 .36 .67 C .36 .73 .11 .68 .11 .82 C .11 .90 .17 .98 .28 1.10 / the digit 5: a bow open at the left, whose foot runs up in a zigzag
1113C / G M .94 .02 C .82 .39 .09 .53 .09 .90 C .09 1.04 .20 1.13 .38 1.13 C .65 1.13 .76 .95 .76 .61 C .76 .27 .65 .05 .38 .05 C .18 .05 .08 .15 .08 .33 C .08 .48 .15 .56 .28 .64 / the digit 6: like the sign & with a foot to the right
1113D / G M .17 .00 C .48 .27 .73 .58 .73 .87 C .73 1.04 .62 1.13 .42 1.13 C .20 1.13 .08 1.02 .08 .85 C .08 .68 .18 .59 .37 .59 C .52 .59 .63 .64 .71 .72 / the digit 7: like the digit 9
1113E / G M .25 1.16 C .12 .96 .08 .72 .08 .47 C .08 .19 .20 .05 .43 .05 C .63 .05 .74 .16 .74 .33 C .74 .53 .60 .66 .33 .66 L .55 .66 C .82 .66 .92 .76 .94 .96 / the digit 8: like the digit 6 with a hook at the right
1113F / G O .43 .58 .35 .53 M .78 .87 L 1.10 .87 C 1.10 1.02 1.17 1.12 1.31 1.12 C 1.46 1.12 1.52 .99 1.52 .73 C 1.52 .27 1.38 .05 1.15 .05 C 1.02 .05 .95 .12 .95 .24 C .95 .38 1.03 .45 1.18 .45 C 1.40 .45 1.57 .32 1.68 .05 M .77 .25 L .95 .25 / the digit 9: a tall ring joined by two bars to a loop with a foot to the right
11144 / G O .48 .52 .42 .46 M .89 .65 C 1.38 .65 1.69 .38 1.92 .08 M 1.31 .58 C 1.23 .62 1.21 .68 1.21 .76 C 1.21 .90 1.31 .98 1.46 .98 C 1.65 .98 1.72 .82 1.72 .61 C 1.72 .27 1.58 .05 1.37 .05 C 1.18 .05 1.08 .16 1.06 .33 L .86 .33 / a ring joined by two strokes to a letter like the sign &
11147 / G M .26 .98 C .12 .84 .08 .70 .08 .52 C .08 .21 .23 .05 .54 .05 C .85 .05 .99 .21 .99 .52 C .99 .70 .94 .84 .82 .98 C .75 .87 .66 .82 .54 .82 C .42 .82 .32 .87 .26 .98 M .12 .35 L .95 .35 / a ring with two points at the top, and a bar across it
1112C / G M .32 1.06 C .12 .82 .08 .60 .08 .40 C .08 .15 .17 .05 .34 .05 C .46 .05 .52 .11 .52 .20 C .52 .28 .46 .33 .37 .33 C .26 .33 .17 .28 .11 .20 / the vowel sign e, before the letter: like the digit 6
11145 / G M .84 .86 C .95 1.00 1.08 1.08 1.18 1.08 C 1.28 1.08 1.32 1.02 1.32 .88 L 1.32 .29 C 1.32 .17 1.37 .10 1.46 .10 C 1.54 .12 1.58 .14 1.62 .20 / the vowel sign aa, after the letter: a stem with a hook to the left at the top and a foot to the right
11146 / G M 1.02 .60 C 1.06 .74 1.17 .80 1.31 .80 C 1.48 .80 1.54 .69 1.54 .51 C 1.54 .35 1.48 .28 1.37 .28 C 1.28 .28 1.23 .34 1.23 .42 C 1.23 .51 1.31 .57 1.42 .57 C 1.62 .57 1.76 .46 1.76 .18 L 1.76 .38 C 1.76 .77 1.86 .98 2.05 1.21 / the vowel sign ei, after the letter: a hook with a ring at its foot, joined to a stem that leans to the right at the top
11140 / G W 0.5 O .21 .55 .15 .17 O .55 .95 .15 .17 O .90 .55 .15 .17 O .55 .18 .15 .17 / the mark for a section: four small rings
11141 / G M .08 1.03 L .08 .00 / the full stop: a stem
11142 / G M .08 1.03 L .08 .00 M .39 1.03 L .39 .00 / the mark at the end of a section: two stems
11143 / G M .08 1.17 L .08 .79 C .17 .84 .23 .85 .27 .85 C .40 .85 .45 .75 .45 .60 C .45 .45 .38 .37 .26 .37 C .18 .37 .12 .39 .08 .42 L .08 -.02 / the question mark: a stem with a bowl at the right of its middle
""")
MARKS_ = {
    0x11100: ("top", "M -.33 .42 C -.33 .18 -.2 .07 0 .07 C .2 .07 .33 .18 .33 .42 D 0 .38", "the nasal sign: a cup above with a dot in it"),
    0x11101: ("top", "D 0 .12 1.2", "the sign for ng: a dot above"),
    0x11102: ("top", "D -.19 .12 1.2 D .19 .12 1.2", "the sign for a final h: two dots above"),
    0x11127: ("top", "M .1 .05 L .34 .62", "the vowel a: a stroke above that leans to the right"),
    0x11128: ("top", "O .1 .3 .24 .23", "the vowel i: a ring above"),
    0x11129: ("top", "O .1 .33 .26 .26 D .1 .33 .8", "the vowel ii: a ring above with a dot in it"),
    0x1112A: ("bot", "M .1 -.05 L .1 -.45 L .34 -.45", "the vowel u: a small letter like Latin L below"),
    0x1112B: ("bot", "M -.05 -.05 L -.05 -.48 M .2 -.05 L .2 -.45 L .44 -.45", "the vowel uu: a stem and a small letter like Latin L below"),
    0x1112D: ("top", "M -.55 .46 L .3 .46 L .12 .05", "the vowel ai: a long bar above that turns down at the right"),
    0x1112E: ("mid", "M .1 .6 L .34 1.15 O .1 -.95 .24 .23", "the vowel o: a leaning stroke above and a ring below"),
    0x1112F: ("mid", "M .1 .6 L .34 1.15 O .1 -.97 .26 .26 D .1 -.97 .8", "the vowel au: a leaning stroke above and a ring with a dot below"),
    0x11130: ("top", "M -.6 .46 L .22 .46 L .04 .05 M .5 .46 L .32 .0", "the vowel oi: a long bar above that turns down at the right, and a second leaning stroke"),
    0x11131: ("bot", "O 0 -.32 .24 .23", "the second part of the vowel o: a ring below"),
    0x11132: ("bot", "O 0 -.34 .26 .26 D 0 -.34 .8", "the second part of the vowel au: a ring below with a dot in it"),
    0x11133: ("bot", "M -.28 -.38 L .28 -.38 M 0 -.1 L 0 -.66", "the sign that joins two letters: a cross below, seen only when no letter follows it"),
    0x11134: ("top", "M -.28 .14 L .28 .14", "the sign that takes the vowel away: a bar above"),
}
ABOUT = "Chakma letters are round and wide, a little taller than capitals. Vowel signs stand above, below, before or after the letter."
alphabet(globals(), FORMS, words=NOTES, bold=0.85, high=0.92, depth=0.35, marks=MARKS_, stack=(0x11133, [u for u in range(0x11107, 0x11127) if u != 0x11120], 0.62))
FEATURES, MARKS = globals()["FEATURES"], globals()["MARKS"]  # alphabet() makes these
add_forms(globals(), "post", "11120 / G T .30 M .02 .22 C .10 .08 .22 .02 .36 .02 C .56 .02 .66 .14 .66 .34 L .66 1.30 / ya as the second letter: a hook from the foot of the first letter into a tall stem at its right", bold=0.85, high=0.92, depth=0.35)
MARKS["uni11122.low"] = (None, "low", lambda P: draw(Mark(P), "M -.52 .02 C -.5 -.24 -.28 -.36 0 -.36 C .28 -.36 .5 -.24 .52 .02", 0.8))      # ra as the second letter: a wide bowl
MARKS["uni11124.low"] = (None, "low", lambda P: draw(Mark(P), "O .3 -.24 .17 .17", 0.8))      # wa as the second letter: a ring at the lower right
FEATURES += "feature pstf {\n sub uni11133 uni11120 by uni11120.post;\n} pstf;\n"
METRICS = (1410, -560)
_l = [chr(u) for u in FORMS]
_words = " ".join("".join(_l[(i * a + b) % len(_l)] for a, b in ((1, 0), (7, 3), (5, 1), (3, 2))[:2 + i % 3]) for i in range(len(_l)))
_m = [chr(u) for u in MARKS_]; _c = [chr(u) for u in range(0x11103, 0x11127)]; _words += " " + " ".join(l + m for l in _c for m in _m)
_words += " " + " ".join(a + "\U00011133" + _c[4 + (i + 7) % 32] for i, a in enumerate(_c[4:]))
QA = dict(
    code="Cakm", ocr=None, letters=[c for c in _l if c not in "ꥒᨙᨚ᜕᜴ߺᮂᮡᮦᮧ᮪ᤣᤤᤥᤦᤩᤫᤰᤱᤳᤴᤵᤶᤷᤸꯣꯤꯦꯧ꯬ꫫꫮꫯꫵᰤᰥᰦᰧᰨᰩᰪᰫᰴᰵꨯꨰꨳꨴꩍᯧᯪᯫᯬᯮ᯲᯳ꠣꠤꠧꢀꢁꢴꢵꢷꢸꢹꢺꢻꢼꢽꢾꢿꣀꣁꣂꣃ𑶊𑶋𑶌𑶍𑶎𑶓𑶔𑶖𑵆𑴱𑴲𑴳𑴴𑴵𑴶𑴺𑴼𑴽𑴿𑵀𑵁𑵃𑵄𑵇𑄬𑅅𑅆"], words=_words, ref="𑄏", marks=_m, joined=False,
    trusted=["npm/noto-sans-chakma", "noto/NotoSansChakma-Regular.ttf"], pointed=_words, room=(-900, 1830), touch="𑄳𑄠")
ACCEPTED = {"a sharp corner in bold, drawn like the corners of Arbux Sans's Z, N and M": "𑄼𑅃𑄭𑄰", "where two strokes meet": "𑄑𑄒𑅄𑄎", "where two strokes meet in a joined form": ["uni1110E.low", "uni11110.low", "uni11111.low", "uni11112.low", "uni1111E.low"]}      # looked at zoomed in (qa_zoom.py)
CORRECTIONS = {                                             # the description file: where measuring the published font gives a wrong answer
    0x1112E: {"parts": "2"},      # the published font also shows the dotted circle that stands for a letter
    0x1112F: {"parts": "3"},      # the published font also shows the dotted circle that stands for a letter
}
