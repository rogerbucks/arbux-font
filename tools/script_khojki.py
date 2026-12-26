"""Arbux Khojki: original drawings for the religious books of the Ismaili Khojas of Sindh and Gujarat. A preview until native readers approve it.

Soft curves with wavy stems and leaning arches. Drawn with tools/alphabet.py. What every character must look like: docs/scripts/khojki.txt.
"""
from alphabet import alphabet, table

SCRIPT = dict(tag="khoj", lang="sd-Khoj")
FORMS, NOTES = table("""
11200 / G W .8 M .06 .80 C .08 .69 .14 .65 .29 .65 C .46 .65 .55 .71 .69 .71 C .80 .71 .85 .66 .82 .58 C .80 .55 .78 .51 .78 .46 C .91 .63 1.00 .74 1.12 .74 C 1.25 .74 1.29 .66 1.29 .52 C 1.29 .35 1.26 .25 1.22 .15 / a long bar whose right end turns down and joins an arch that leans to the right
11201 / G W .8 M .06 .80 C .08 .69 .14 .65 .29 .65 C .46 .65 .55 .71 .69 .71 C .80 .71 .85 .66 .82 .58 C .80 .55 .78 .51 .78 .46 C .91 .63 1.00 .74 1.12 .74 C 1.25 .74 1.29 .66 1.29 .52 C 1.29 .35 1.26 .25 1.22 .15 M 1.58 .82 C 1.68 .54 1.68 .31 1.57 .05 / the letter a with a curved upright after it
11202 / G W .8 D .12 .78 1.3 D .53 .78 1.3 M .07 .37 C .06 .19 .11 .06 .34 .06 C .54 .06 .64 .12 .64 .22 C .64 .32 .55 .37 .42 .40 M .77 1.04 C .83 1.08 .88 1.08 .92 1.08 C 1.05 1.08 1.08 .98 1.07 .77 C 1.05 .54 .98 .38 .98 .12 C .98 -.08 1.04 -.18 1.18 -.18 L 1.22 -.17 / two dots over a cup whose right end turns in, and a tall curved stem at the right
11203 / G W .8 M .64 .92 C .27 .96 .07 .77 .07 .54 C .07 .36 .17 .26 .31 .26 C .43 .26 .50 .35 .50 .45 C .50 .56 .43 .64 .31 .64 C .22 .64 .15 .59 .11 .53 M .82 .63 C .90 .50 .89 .38 .84 .25 C .75 .02 .52 -.04 .23 .02 / like the digit 6 with a big bow round it from the right
11204 / G M .05 .83 C .17 .79 .22 .69 .22 .54 C .22 .35 .28 .26 .40 .26 C .55 .26 .66 .33 .69 .48 M 1.06 1.02 C 1.00 1.07 .95 1.08 .89 1.08 C .75 1.08 .69 .98 .69 .79 L .69 .19 C .69 .04 .74 -.01 .83 -.01 L .88 .00 / a cup joined to a tall stem that bends to the right at the top and at the foot
11205 / G W .8 M .06 .80 C .08 .69 .14 .65 .29 .65 C .46 .65 .55 .71 .69 .71 C .80 .71 .85 .66 .82 .58 C .80 .55 .78 .51 .78 .46 C .91 .63 1.00 .74 1.12 .74 C 1.25 .74 1.29 .66 1.29 .52 C 1.29 .35 1.26 .25 1.22 .15 M .48 1.37 C .77 1.38 1.02 1.28 1.15 1.15 M .72 1.66 C 1.00 1.59 1.21 1.44 1.34 1.25 / the letter a with two curved arms above that fall to the right
11206 / G M .74 1.08 C .31 1.10 .07 .87 .07 .52 C .07 .28 .18 .18 .33 .18 C .47 .18 .54 .27 .54 .39 C .54 .53 .45 .62 .32 .62 C .23 .62 .14 .56 .08 .47 / like the digit 6 with a long arm to the upper right
11207 / G W .8 M .06 .80 C .08 .69 .14 .65 .29 .65 C .46 .65 .55 .71 .69 .71 C .80 .71 .85 .66 .82 .58 C .80 .55 .78 .51 .78 .46 C .91 .63 1.00 .74 1.12 .74 C 1.25 .74 1.29 .66 1.29 .52 C 1.29 .35 1.26 .25 1.22 .15 M .78 1.37 C 1.08 1.38 1.32 1.28 1.46 1.15 M 1.03 1.66 C 1.31 1.59 1.52 1.44 1.65 1.25 M 1.62 .82 C 1.68 .54 1.67 .31 1.58 .05 / the letter a with two curved arms above and a curved upright after it
11208 / G M .06 .95 C .08 .85 .14 .82 .27 .82 C .37 .82 .42 .79 .47 .73 M .12 .35 C .31 .58 .52 .82 .73 .82 C .85 .82 .89 .75 .89 .65 C .89 .46 .69 .36 .48 .19 M .78 .41 C .88 .41 .91 .35 .93 .24 C .95 .12 .98 .06 1.06 .06 / a short bar that meets a leaning arch, whose right side turns back in a slanting stroke with a wavy tail to the lower right
11209 / G M .06 .83 C .19 .77 .17 .38 .45 .38 C .63 .38 .75 .46 .85 .58 M .50 .83 C .59 .73 .64 .58 .66 .44 M .89 .78 C .88 .54 .82 .35 .74 .16 / a cup joined to a leaning stem at the right, with a short stroke inside it
1120A / G M .12 .79 C .14 .69 .19 .65 .32 .65 C .50 .65 .58 .56 .58 .42 C .58 .25 .50 .17 .35 .17 C .19 .17 .09 .27 .05 .45 M .69 .83 C .95 .77 .95 .42 .83 .17 / like the digit 5 with its bowl closed up at the left, and a curved stem after it
1120B / G W .85 M .12 .95 C .14 .84 .20 .80 .32 .80 C .51 .80 .58 .73 .58 .61 C .58 .47 .49 .41 .35 .41 C .18 .41 .09 .48 .05 .62 M .11 .04 C .38 .08 .68 .19 .91 .36 M .68 .95 C 1.00 .82 1.00 .31 .86 -.02 / the letter ga whose stem is crossed at the foot by a long rising stroke
1120C / G M .05 .93 L .57 .93 M .28 .93 C .15 .87 .13 .81 .13 .73 C .13 .60 .22 .54 .37 .54 L .47 .55 M .34 .54 C .22 .48 .19 .39 .19 .28 C .19 .13 .27 .05 .40 .05 C .77 .05 .69 .82 .98 .82 C 1.09 .82 1.14 .73 1.14 .56 C 1.14 .38 1.08 .21 1.02 .05 / two bows open at the right under a bar, whose foot runs up into an arch
1120D / G M .12 .76 C .22 .82 .29 .83 .37 .83 C .51 .83 .56 .76 .56 .67 C .56 .52 .46 .45 .27 .45 M .35 .45 C .54 .45 .59 .36 .59 .27 C .59 .13 .51 .05 .37 .05 C .19 .05 .09 .13 .05 .29 D .96 .68 1.3 D .96 .21 1.3 / like the digit 3 with two dots after it, one above the other
1120E / G M .26 .63 L .85 .63 M .31 .63 C .48 .58 .52 .48 .52 .37 C .52 .23 .46 .16 .32 .16 C .17 .16 .08 .24 .05 .39 M .80 .83 C .89 .58 .88 .27 .77 .05 / a bowl open at the left under a bar that meets a curved stem at the right
1120F / G M .05 .75 C .12 .81 .20 .84 .27 .84 C .38 .84 .44 .77 .44 .65 C .44 .48 .31 .38 .15 .28 L .66 .28 C .94 .28 1.05 .44 1.05 .58 C 1.05 .68 .98 .73 .89 .73 C .75 .73 .70 .58 .70 .33 C .70 .10 .78 -.01 .96 -.01 L 1.08 .00 / like the digit 2 whose foot runs into a loop with a tail to the right
11210 / G M .08 .95 C .09 .85 .15 .82 .29 .82 C .40 .82 .46 .78 .51 .71 M .85 .05 C .94 .27 .95 .42 .95 .56 C .95 .73 .89 .82 .77 .82 C .62 .82 .50 .69 .34 .45 C .50 .42 .58 .35 .58 .23 C .58 .12 .50 .05 .36 .05 C .19 .05 .09 .15 .05 .29 / like the digit 3 whose top runs on into an arch at the right
11211 / G M .05 .75 C .14 .81 .22 .84 .29 .84 C .42 .84 .46 .77 .46 .67 C .46 .54 .38 .45 .26 .35 C .54 .33 .77 .67 1.00 .67 C 1.09 .67 1.13 .61 1.13 .52 C 1.13 .35 1.02 .18 .90 .05 M .71 .85 L .88 .65 / like the digit 2 whose foot rises into an arch, with a short stroke on top
11213 / G M .05 .75 C .15 .82 .23 .84 .31 .84 C .48 .84 .54 .75 .54 .64 C .54 .45 .42 .38 .27 .38 L .15 .38 M .31 .38 C .43 .27 .38 -.02 .58 -.02 L .67 .00 D .94 .68 1.3 D .94 .20 1.3 / a hook with a wavy leg to the lower right, and two dots after it, one above the other
11214 / G M .05 .94 L .38 .94 C .50 .94 .54 .87 .54 .79 C .54 .64 .15 .67 .15 .41 C .15 .27 .23 .19 .38 .19 C .51 .19 .58 .23 .66 .29 / a flat top that turns back into a bow open at the right
11215 / G M .05 .94 L .60 .94 C .38 .77 .08 .65 .08 .41 C .08 .25 .18 .18 .33 .18 C .49 .18 .58 .27 .58 .39 C .58 .55 .45 .62 .27 .62 / a flat top that turns back into a ring below
11216 / G W .8 M .05 1.08 C .17 1.08 .20 1.02 .20 .87 C .20 .42 .31 .04 .71 -.02 M .22 .56 C .32 .75 .43 .83 .55 .83 C .67 .83 .73 .76 .71 .65 C .68 .56 .61 .52 .58 .42 M .62 .49 C .75 .68 .87 .76 .97 .76 C 1.09 .76 1.15 .68 1.11 .58 C 1.06 .47 .97 .41 .94 .31 M .98 .40 C 1.12 .57 1.25 .65 1.35 .65 C 1.46 .65 1.50 .58 1.50 .48 C 1.50 .33 1.38 .15 1.26 .04 / a long curved stem at the left with three arches to its right, one after the other
11217 / G M .05 .75 C .12 .81 .20 .84 .27 .84 C .38 .84 .44 .77 .44 .65 C .44 .46 .31 .35 .15 .22 L .54 .22 C .88 .22 1.02 .36 1.02 .62 C 1.02 .76 .95 .84 .85 .84 C .74 .84 .67 .75 .67 .64 C .67 .48 .77 .39 .95 .37 / like the digit 2 whose foot goes up at the right and round into a ring
11218 / G M .05 1.08 C .17 1.08 .20 1.02 .20 .87 C .20 .42 .31 .05 .66 -.01 M .22 .56 C .32 .75 .44 .83 .56 .83 C .70 .83 .77 .75 .74 .63 C .71 .53 .66 .48 .68 .39 M .72 .54 C .85 .65 .97 .72 1.08 .72 C 1.20 .72 1.25 .64 1.25 .52 C 1.25 .33 1.13 .15 1.01 .05 / a long curved stem at the left with two arches to its right
11219 / G M .05 .84 C .15 .81 .19 .69 .19 .50 C .19 .35 .18 .25 .16 .17 M .18 .32 C .25 .64 .42 .82 .62 .82 C .75 .82 .80 .72 .80 .54 C .80 .35 .75 .19 .69 .05 / like Latin n with a flick at the upper left
1121A / G M .05 .93 C .17 .93 .21 .85 .21 .73 C .21 .50 .25 .41 .38 .41 C .54 .41 .60 .62 .61 .87 M .60 .65 C .63 .54 .71 .51 .78 .51 C .91 .51 1.00 .56 1.03 .67 M 1.06 .87 C 1.02 .65 .98 .46 .98 .27 C .98 .12 1.03 .06 1.12 .06 L 1.17 .08 / two cups side by side like Latin w, with a long right stem that has a foot to the right
1121B / G M .32 .48 C .28 .43 .23 .43 .19 .43 C .11 .43 .06 .48 .06 .56 C .06 .72 .25 .83 .52 .83 C .73 .83 .82 .76 .82 .65 C .82 .48 .71 .38 .54 .38 M .62 .38 C .86 .40 .77 .19 .78 .10 C .80 .01 .85 -.02 .95 .00 / a wide arch whose left end curls in, with a wavy leg to the lower right
1121C / G M .05 .93 L .54 .93 M .40 .93 C .23 .85 .18 .73 .18 .62 C .18 .48 .27 .44 .42 .44 C .50 .44 .57 .46 .62 .49 M .45 .44 C .32 .36 .28 .28 .28 .19 C .28 .04 .40 -.01 .52 -.01 C .65 -.01 .74 .02 .79 .10 / two bows open at the right under a bar
1121D / G M .05 .76 C .14 .82 .22 .84 .29 .84 C .43 .84 .49 .76 .49 .67 C .49 .53 .40 .44 .28 .35 L .51 .48 C .69 .59 .86 .66 1.00 .66 C 1.09 .66 1.13 .60 1.13 .52 C 1.13 .33 1.02 .16 .92 .05 / like the digit 2 whose foot rises into an arch
1121E / G O .26 .52 .20 .22 M .46 .56 C .65 .58 .78 .65 .82 .83 C .82 .58 .75 .35 .68 .17 / a ring joined by a short stroke to a leaning stem
1121F / G M .05 .93 C .17 .93 .20 .85 .20 .73 C .20 .52 .25 .42 .37 .42 C .49 .42 .57 .48 .61 .58 M .66 .87 C .62 .65 .58 .46 .58 .25 C .58 .10 .63 .05 .71 .05 L .75 .07 / a cup joined to a stem with a foot to the right
11220 / G M .06 .83 C .25 .77 .19 .42 .46 .42 C .63 .42 .74 .58 .79 .77 C .74 .38 .58 .05 .29 .05 M .69 .34 C .77 .39 .82 .39 .86 .39 C 1.02 .39 .92 .05 1.08 .05 / a cup whose right side runs down to the left, with a wavy leg to the lower right
11221 / G W .8 M .05 .95 C .06 .85 .12 .82 .25 .82 C .37 .82 .43 .78 .43 .68 C .43 .61 .38 .54 .38 .44 M .39 .51 C .48 .73 .60 .82 .71 .82 C .82 .82 .88 .76 .88 .67 C .86 .58 .82 .52 .82 .42 M .83 .49 C .93 .73 1.05 .82 1.15 .82 C 1.26 .82 1.29 .73 1.29 .59 C 1.29 .42 1.25 .28 1.19 .16 / a short bar that turns down, joined to two arches, like Latin m
11222 / G M .82 .45 L .35 .45 C .15 .45 .06 .55 .06 .65 C .06 .77 .12 .82 .22 .82 C .35 .82 .40 .73 .40 .58 C .40 .42 .35 .27 .30 .17 M .77 .83 C .86 .58 .86 .31 .74 .05 / a loop with a leg, joined by a bar to a curved stem
11223 / G M .11 .80 C .12 .70 .17 .66 .31 .66 C .49 .66 .58 .56 .58 .40 C .58 .25 .49 .17 .33 .17 C .18 .17 .08 .25 .05 .40 M .58 .45 L .89 .45 M .83 .83 C .92 .58 .92 .31 .82 .05 / like the digit 5 with its bowl closed up at the left, joined by a bar to a curved stem
11224 / G M .05 .95 C .06 .85 .12 .82 .23 .82 C .40 .82 .51 .72 .52 .50 C .54 .25 .48 .16 .36 .16 C .25 .16 .21 .22 .21 .33 C .21 .58 .58 .82 .80 .82 C .94 .82 .97 .72 .97 .54 C .97 .35 .91 .19 .86 .05 / a short bar that runs down into a loop, over and into an arch at the right
11225 / G W .85 O .27 .46 .21 .20 O .92 .46 .21 .20 M 1.25 .83 C 1.57 .77 1.57 .42 1.41 .16 / two rings side by side and a curved stem after them
11226 / G M .05 1.08 C .17 1.08 .20 1.02 .20 .90 C .20 .35 .29 .02 .82 -.02 M .26 .45 C .45 .48 .63 .64 .72 .82 / a long curved stem that runs to the lower right, with an arm to the upper right
11227 / G M .05 .75 C .14 .81 .22 .83 .28 .83 C .38 .83 .44 .76 .44 .67 C .44 .50 .29 .41 .15 .33 L .78 .33 M .74 .83 C .85 .58 .83 .31 .71 .05 / like the digit 2 whose foot meets a curved stem at the right
11228 / G M .65 .45 C .52 .62 .38 .67 .25 .67 C .12 .67 .06 .59 .06 .48 C .06 .36 .14 .29 .27 .29 C .42 .29 .55 .35 .65 .45 M .58 .83 C .68 .58 .68 .31 .56 .05 / a flat loop on the left of a curved stem
11229 / G W .85 M .05 .83 C .27 .77 .19 .05 .52 .05 L .59 .05 M .39 .93 C .50 .93 .52 .87 .52 .75 C .52 .52 .57 .42 .71 .42 C .86 .42 .92 .54 .95 .68 M .98 .86 C .95 .65 .90 .42 .90 .25 C .90 .10 .97 .05 1.08 .07 / a long curved stroke at the left, and a cup joined to a stem with a foot to the right
1122A / G M .05 .93 L .45 .93 C .55 .93 .59 .87 .59 .81 C .59 .65 .18 .65 .18 .52 C .18 .45 .25 .41 .33 .35 M .23 .18 C .29 .31 .38 .38 .50 .38 C .66 .38 .72 .28 .72 .18 C .72 .13 .70 .08 .68 .05 / a flat top that turns back and down onto a small arch
1122B / G M .52 .83 C .64 .83 .67 .75 .67 .67 C .67 .58 .62 .50 .55 .44 O .31 .31 .24 .25 O .78 .31 .24 .25 / two rings side by side that touch, with a short curved stem on top
1122C / G M 1.02 .83 C 1.12 .54 1.12 .27 .98 .05 / the vowel sign aa, after the letter: a curved upright
1122D / G T 0 .3 M .96 .04 L 1.02 .58 C 1.06 .96 1.14 1.13 1.28 1.13 C 1.36 1.13 1.42 1.10 1.47 1.04 / the vowel sign i, after the letter: a tall leaning stem that bends to the right at the top
1122E / G T .05 M .62 1.00 C .64 1.08 .71 1.13 .79 1.13 C .96 1.13 1.02 1.00 1.02 .77 C 1.02 .54 .94 .42 .94 .19 C .94 .04 1.00 -.01 1.11 -.01 L 1.17 .01 / the vowel sign ii, after the letter: a tall wavy stem that bends to the left at the top and to the right at the foot
11232 / G T .72 M .27 1.39 C .58 1.39 .81 1.31 .94 1.15 M 1.02 .83 C 1.12 .58 1.12 .27 1.00 .05 / the vowel sign o, after the letter: a curved upright, and a curved arm above the letter
11233 / G T .72 M .21 1.39 C .50 1.38 .73 1.31 .86 1.15 M .45 1.68 C .73 1.62 .92 1.46 1.05 1.27 M 1.02 .83 C 1.12 .58 1.12 .27 1.00 .05 / the vowel sign au, after the letter: a curved upright, and two curved arms above the letter
11235 / G M 1.22 .85 L 1.00 .05 / the sign that takes the vowel away, after the letter: a leaning stroke
11238 / G M .05 .93 C .19 .96 .27 .92 .27 .79 C .27 .58 .22 .46 .22 .25 C .22 .10 .28 .05 .37 .05 L .44 .07 / the full stop: a wavy upright with a foot to the right
11239 / G M .05 .93 C .19 .96 .27 .92 .27 .79 C .27 .58 .22 .46 .22 .25 C .22 .10 .28 .05 .37 .05 L .44 .07 M .48 .93 C .62 .96 .70 .92 .70 .79 C .70 .58 .65 .46 .65 .25 C .65 .10 .71 .05 .80 .05 L .87 .07 / the double full stop: two wavy uprights
1123A / G D .12 .67 1.4 D .12 .20 1.4 / the sign between words: two dots, one above the other
1123B / G M .06 .58 C .12 .47 .18 .43 .29 .43 L 1.37 .43 / the section mark: a long bar whose left end turns up
1123C / G M .06 .64 C .12 .52 .18 .48 .29 .48 L 1.37 .48 M .06 .22 C .12 .10 .18 .06 .29 .06 L 1.37 .06 / the double section mark: two long bars whose left ends turn up
1123D / G O .26 .24 .21 .19 / the abbreviation sign: a small ring on the line
1123F / G M .37 .54 C .34 .65 .29 .76 .20 .76 C .12 .76 .06 .70 .06 .61 C .06 .52 .12 .46 .21 .46 C .42 .46 .54 .83 .77 .83 C .86 .83 .89 .77 .89 .68 C .89 .46 .67 .35 .47 .19 M .78 .41 C .88 .41 .91 .35 .93 .24 C .95 .12 .98 .06 1.06 .06 / a ring that runs into a leaning arch, whose right side turns back in a slanting stroke with a wavy tail
11240 / G D .12 .78 1.3 D .53 .78 1.3 M .07 .37 C .06 .19 .11 .06 .34 .06 C .54 .06 .64 .12 .64 .22 C .64 .32 .55 .37 .42 .41 / two dots over a cup whose right end turns in
""")
MARKS_ = {
    0x1122F: ("bot", "M -.34 -.04 C -.28 -.15 -.12 -.2 .02 -.2 C .15 -.2 .27 -.16 .35 -.09", "the vowel u: a shallow cup below"),
    0x11230: ("top", "M -.36 .34 C -.08 .33 .16 .25 .28 .06", "the vowel e: a curved arm above that falls to the right"),
    0x11231: ("top", "W .7 M -.42 .33 C -.17 .32 .06 .24 .17 .06 M -.18 .62 C .06 .55 .27 .38 .37 .17", "the vowel ai: two curved arms above that fall to the right"),
    0x11234: ("top", "D 0 .13 1.4", "the nasal sign: a dot above"),
    0x11236: ("top", "D 0 .37 1.1-2 D -.17 .12 1.1-2 D .17 .12 1.1-2", "a sign for borrowed sounds: three dots above in a triangle"),
    0x11237: ("top", "W .7 M -.23 .33 L -.23 .21 C -.23 .03 0 .03 0 .21 L 0 .33 M 0 .21 C 0 .03 .23 .03 .23 .21 L .23 .33", "the sign for a doubled consonant: like a small Latin w above"),
    0x1123E: ("top", "M -.18 .22 C -.17 .36 -.08 .39 -.02 .39 C .09 .39 .14 .33 .14 .25 C .14 .15 .06 .1 0 .05", "the sign for no vowel in Arabic words: a small hook above, open at the lower left"),
    0x11241: ("bot", "M .06 -.05 C -.1 -.05 -.18 -.13 -.18 -.24 C -.18 -.36 -.08 -.42 .02 -.42 C .13 -.42 .19 -.37 .22 -.28", "the vowel sign for vocalic r: a small letter like Latin c below"),
}
ABOUT = "Khojki letters are soft curves that stand on the line and are about as tall as capitals, without a line along the top. Vowel signs stand above, below or after the letter."
alphabet(globals(), FORMS, words=NOTES, bold=0.8, high=0.98, depth=0.35, marks=MARKS_, pairs=lambda a, b: False, stack=(0x11235, [0x11226], 0.55, {0x11226: "M 0 0 L .75 .62"}))
GALLERY = ("South Asia", None, "𑈉𑈲𑈐𑈈𑈮")
METRICS = (1510, -480)
_l = [chr(u) for u in FORMS]
_words = " ".join("".join(_l[(i * a + b) % len(_l)] for a, b in ((1, 0), (7, 3), (5, 1), (3, 2))[:2 + i % 3]) for i in range(len(_l)))
_m = [chr(u) for u in MARKS_]; _c = [chr(u) for u in FORMS if 0x11208 <= u < 0x1122C or u == 0x1123F]; _words += " " + " ".join(l + m for l in _c for m in _m) + " " + " ".join(l + chr(v) for l in _c for v in (0x1122C, 0x1122D, 0x1122E, 0x11232, 0x11233, 0x11235)) + " " + " ".join(l + "𑈵𑈦" for l in _c)
QA = dict(
    code="Khoj", ocr=None, letters=[c for c in _l if c not in "𑈬𑈭𑈮𑈲𑈳𑈵"], words=_words, ref="𑈈", marks=_m, joined=False,
    trusted=["npm/noto-sans-khojki", "npm/noto-serif-khojki"], pointed=_words, room=(-900, 1830), bases=[chr(u) for u in FORMS if 0x11208 <= u < 0x1122C or u == 0x1123F], touch="[𑈲𑈳]{2}")
ACCEPTED = {"a sharp corner in bold, drawn like the corners of Arbux Sans's Z, N and M": "𑈀𑈁𑈅𑈇𑈉𑈏𑈕𑈗𑈛𑈧", "where two strokes meet": "𑈖𑈟𑈠"}      # looked at zoomed in (qa_zoom.py)
