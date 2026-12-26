"""Arbux Newa: original drawings for Nepal Bhasa, the language of the Newar people of the Kathmandu valley, and Sanskrit. A preview until native readers approve it.

Letters that hang from a line along the top. Drawn with tools/alphabet.py. What every character must look like: docs/scripts/newa.txt.
"""
import re

from alphabet import Mark, alphabet, draw, table

SCRIPT = dict(tag="newa", lang="new-Newa")
GALLERY = ("South Asia", "Newar, in the Kathmandu Valley of Nepal", "𑐣𑐾𑐰𑐵𑐮")
FORMS, NOTES = table("""
11400 / G W 0.1 M .01 .95 L 1.19 .95 E J .01 .95 1.19 .95 M .86 .95 L .86 .01 M .31 .67 C .35 .70 .39 .71 .44 .71 C .58 .71 .65 .60 .65 .47 C .65 .30 .58 .20 .45 .20 C .26 .20 .12 .41 .05 .61 M .65 .54 C .70 .49 .78 .46 .86 .44 D .67 .02 1.5-3 M .67 .04 C .85 .08 .92 -.08 1.08 -.21 e 0+1 / a hook with a bowl, tied to a stem that ends in a blob and a tail to the lower right
11401 / G W .55 M .01 .95 L 1.38 .95 E J .01 .95 1.38 .95 M .86 .95 L .86 .01 M .31 .67 C .35 .70 .39 .71 .44 .71 C .58 .71 .65 .60 .65 .47 C .65 .30 .58 .20 .45 .20 C .26 .20 .12 .41 .05 .61 M .65 .54 C .70 .49 .78 .46 .86 .44 D .67 -.02 1.5-4 M .67 .00 C .85 .08 .92 -.08 1.08 -.21 M 1.18 .95 L 1.18 .00 / the letter a with a second stem at the right
11402 / G M .03 1.05 C .12 .90 .43 .90 .52 1.05 C .60 .90 .92 .90 1.01 1.05 O .25 .51 .17 .17 O .78 .51 .17 .17 D .35 -.05 1.9-5 M .28 -.05 C .27 .07 .37 .11 .48 .11 C .69 .11 .83 .01 .94 -.12 / two rings side by side under a double wave, with a blob and an arch below
11403 / G M .03 1.05 C .12 .90 .43 .90 .52 1.05 C .59 .90 .81 .93 .89 1.05 C .95 1.15 .98 1.22 1.08 1.22 C 1.17 1.22 1.20 1.13 1.20 .96 L 1.20 .00 O .25 .51 .17 .17 O .78 .51 .17 .17 D .35 -.05 1.9-5 M .28 -.05 C .27 .07 .37 .11 .48 .11 C .69 .11 .83 .01 .94 -.12 / two rings side by side under a wave that rises into a tall stem at the right, with a blob and an arch below
11404 / G M .00 .95 L .89 .95 E J .00 .95 .89 .95 M .61 .95 C .61 .73 .52 .63 .35 .58 C .59 .58 .72 .44 .72 .27 C .72 .12 .63 .05 .49 .05 C .28 .05 .14 .27 .05 .53 / a bent stem from the line into a wide bowl open at the left
11405 / G M .00 .95 L 1.15 .95 E J .00 .95 1.15 .95 M .61 .95 C .61 .73 .52 .63 .35 .58 C .59 .58 .72 .44 .72 .27 C .72 .12 .63 .05 .49 .05 C .28 .05 .14 .27 .05 .53 M .58 .52 C .63 .58 .69 .62 .77 .62 C .91 .62 .96 .52 .96 .38 C .96 .22 .94 .11 .90 -.02 / the letter u with an arm at the right that arches over and down
11406 / G M .00 .95 L 1.16 .95 E J .00 .95 1.16 .95 M .45 .95 L .45 .08 C .28 .15 .14 .28 .04 .46 M .25 .68 C .36 .56 .52 .49 .71 .49 C .81 .49 .88 .51 .95 .54 M .95 .95 L .95 .08 C .85 .07 .78 .00 .78 -.12 C .78 -.25 .86 -.31 .98 -.31 C 1.06 -.31 1.12 -.28 1.18 -.25 / two stems tied by a wave, a sweep at the foot of the left one and a hook below the right one
11407 / G M .00 .95 L 1.16 .95 E J .00 .95 1.16 .95 M .45 .95 L .45 .08 C .28 .15 .14 .28 .04 .46 M .25 .68 C .36 .56 .52 .49 .71 .49 C .81 .49 .88 .51 .95 .54 M .95 .95 L .95 .05 C .83 .05 .78 -.02 .78 -.10 C .78 -.22 .86 -.26 .96 -.26 C 1.04 -.26 1.09 -.24 1.14 -.21 M .94 -.26 C .86 -.30 .84 -.36 .84 -.42 C .84 -.54 .92 -.58 1.02 -.58 C 1.12 -.58 1.19 -.56 1.25 -.53 / two stems tied by a wave, a sweep at the foot of the left one and a double hook below the right one
11408 / G D .31 .82 2.1-6 M .28 .82 C .24 .93 .32 .96 .43 .96 C .63 .96 .75 .77 .75 .52 C .75 .23 .63 .05 .42 .05 C .27 .05 .13 .17 .05 .35 / a big bow open at the left, with a blob at its upper end
11409 / G D .32 .82 2.1-6 M .29 .82 C .25 .93 .34 .96 .45 .96 C .65 .96 .77 .77 .77 .52 C .77 .23 .65 .05 .45 .05 C .27 .05 .15 .14 .08 .32 C .02 .16 .06 .01 .22 -.06 C .43 -.16 .63 -.16 .61 -.42 / a big bow open at the left with a blob at its upper end, and a wavy tail below
1140A / G D .24 .69 2.1-6 M .18 .69 C .19 .87 .46 .94 .68 .94 L .68 .23 C .68 .10 .62 .05 .50 .05 C .31 .05 .14 .18 .05 .35 / a tall stem that turns left into a bowl, with a blob on an arm at the top left
1140B / G D .24 .69 2.1-6 M .18 .69 C .19 .87 .46 .94 .68 .94 L .68 .23 C .68 .10 .62 .05 .50 .05 C .31 .05 .14 .18 .05 .35 M .68 .94 C .73 1.08 .72 1.25 .55 1.26 C .42 1.27 .37 1.19 .27 1.22 C .18 1.25 .14 1.33 .10 1.41 / the letter e with a wavy stroke that rises from its top
1140C / G M .12 1.05 C .20 .90 .54 .90 .62 1.05 C .71 .90 1.02 .90 1.09 1.05 M .62 1.04 C .62 .73 .52 .63 .35 .58 C .59 .58 .72 .44 .72 .27 C .72 .12 .63 .05 .49 .05 C .28 .05 .14 .27 .05 .53 M 1.02 .95 L 1.02 .00 / a bent stem into a bowl open at the left and a stem at the right, under a double wave
1140D / G W 0.6 M .12 1.05 C .20 .90 .54 .90 .62 1.05 C .71 .92 .91 .92 1.02 .96 C 1.10 1.07 1.08 1.25 .92 1.26 C .78 1.27 .74 1.19 .65 1.22 C .55 1.25 .52 1.34 .48 1.42 M .62 1.04 C .62 .73 .52 .63 .35 .58 C .59 .58 .72 .44 .72 .27 C .72 .12 .63 .05 .49 .05 C .28 .05 .14 .27 .05 .53 M 1.02 .96 L 1.02 .00 / the letter o with a wavy stroke that rises from its right end
1140E / G M .00 .95 L 1.11 .95 E J .00 .95 1.11 .95 M .54 .95 L .54 .00 M .54 .33 C .49 .29 .43 .27 .34 .27 C .22 .27 .13 .33 .13 .45 C .13 .62 .31 .70 .52 .70 C .78 .70 .92 .56 .92 .33 L .92 .00 / a stem with a bowl at the left and an arch down at the right
1140F / G M -.01 .95 L 1.05 .95 E J -.01 .95 1.05 .95 M .30 .95 C .34 .72 .29 .52 .04 .51 C .24 .42 .32 .19 .38 .00 M .85 .70 C .62 .72 .46 .64 .46 .48 C .46 .36 .54 .32 .68 .32 C .75 .32 .82 .34 .85 .37 M .85 .95 L .85 .00 / a stroke that bends to a point at the left and runs down, then a stem with a bowl at its left
11410 / G M .72 .00 L .72 .86 C .63 .92 .55 .94 .46 .94 C .27 .94 .15 .85 .13 .68 C .32 .68 .42 .58 .42 .45 C .42 .29 .31 .24 .17 .24 C .10 .24 .06 .25 .02 .28 / a stem whose top arches over to the left into a hook open at the left, without the line
11411 / G M .00 .95 L .92 .95 E J .00 .95 .92 .95 M .12 .95 C .08 .73 .14 .59 .39 .59 C .21 .59 .18 .48 .18 .41 C .18 .27 .27 .22 .40 .22 C .54 .22 .64 .26 .72 .33 M .72 .95 L .72 .00 / two bows open at the right, one above the other, that end in a stem
11412 / G M .00 .95 L 1.00 .95 E J .00 .95 1.00 .95 M .64 .95 C .64 .69 .11 .54 .11 .23 C .11 .10 .17 .05 .26 .05 C .41 .05 .48 .33 .69 .33 C .80 .33 .85 .27 .85 .19 C .85 .11 .79 .05 .69 .05 C .59 .05 .54 .11 .54 .20 / a long slanting curve to the lower left that turns up into a small ring
11413 / G W .85 M .00 .95 L 1.02 .95 E J .00 .95 1.02 .95 M .55 .95 C .55 .73 .09 .77 .09 .58 C .09 .45 .28 .46 .46 .47 C .69 .48 .82 .41 .82 .23 L .82 .00 M .37 .46 C .26 .35 .08 .28 .08 .14 C .08 .06 .13 .04 .19 .04 C .31 .04 .35 .27 .52 .27 C .60 .27 .64 .22 .64 .15 C .64 .08 .59 .04 .52 .04 C .44 .04 .39 .08 .38 .15 / a double curve into an arch at the right, with a slanting curve and a small ring below
11414 / G M .00 .95 L .91 .95 E J .00 .95 .91 .95 M .71 .67 C .50 .77 .27 .60 .08 .59 C .14 .38 .27 .27 .45 .27 C .56 .27 .65 .32 .71 .37 M .71 .95 L .71 .00 / a stem with a bowl at its left that has a sharp upper corner
11415 / G M .00 .95 L 1.16 .95 E J .00 .95 1.16 .95 M .68 .95 L .68 .25 M .63 .93 C .46 .92 .31 .75 .11 .72 C .19 .54 .31 .49 .46 .49 C .55 .49 .63 .51 .68 .53 M .46 .48 C .27 .44 .16 .35 .16 .21 C .16 .09 .25 .04 .37 .04 C .54 .04 .68 .10 .68 .27 C .68 .12 .75 .04 .86 .04 C .96 .04 1.03 .10 1.03 .21 C 1.03 .36 .88 .45 .68 .47 / a bowl with a sharp corner at the left of a stem, over two round bowls
11416 / G M -.02 .95 L 1.08 .95 E J -.02 .95 1.08 .95 M .54 .92 C .46 .77 .35 .65 .18 .61 C .45 .61 .55 .50 .55 .37 C .55 .23 .46 .16 .29 .16 C .18 .16 .09 .18 .02 .22 M .54 .92 C .69 .82 .87 .69 .87 .50 L .87 .00 / a tent below the line: a hook open at the left, and an arm down to a stem at the right
11417 / G M .01 .95 L 1.10 .95 E J .01 .95 1.10 .95 M .45 .95 L .45 .18 C .31 .22 .17 .33 .05 .52 M .45 .56 C .58 .46 .75 .36 .92 .31 M .92 .95 L .92 .00 / two stems tied by a slanting stroke, with a sweep to the left at the foot of the first
11418 / G W .45 D .34 .83 2-6 M .27 .84 C .27 .92 .32 .95 .43 .95 C .62 .95 .69 .77 .69 .52 C .69 .23 .60 .05 .40 .05 C .27 .05 .12 .17 .05 .37 M .65 .78 C .74 .92 .86 .95 .96 .95 C 1.07 .95 1.13 .88 1.13 .78 C 1.13 .67 1.06 .58 .93 .58 C 1.10 .58 1.17 .49 1.17 .38 C 1.17 .26 1.08 .22 .93 .22 D .92 .22 1.35-5 M .92 .22 C 1.02 .21 1.08 .10 1.14 -.01 / a big bow with a blob at its upper end, and a shape like a 3 with a tail at the right, without the line
11419 / G W .35 M .00 .95 L 1.18 .95 E J .00 .95 1.18 .95 M .52 .95 C .52 .75 .13 .81 .13 .63 C .13 .52 .31 .52 .50 .54 C .81 .57 .98 .54 .98 .31 L .98 .00 M .51 .53 L .51 .21 C .51 .06 .46 -.02 .35 -.02 C .25 -.02 .19 .03 .16 .12 D .31 .30 1-3 M .31 .33 C .40 .35 .48 .32 .51 .25 M .51 .25 C .55 .32 .60 .34 .66 .34 C .72 .35 .78 .37 .78 .28 C .78 .21 .73 .18 .67 .18 C .76 .18 .79 .15 .79 .11 C .79 .03 .72 .02 .64 .03 M .68 .03 L .77 -.08 / a double curve into an arch at the right, with the letter nya small below
1141A / G M .00 .95 L 0.93 .95 E J .00 .95 0.93 .95 M .55 .95 C .55 .62 .31 .52 .10 .50 C .10 .23 .23 .04 .48 .04 C .62 .04 .71 .10 .78 .22 / a curve from the line to a point at the left, then a bowl open at the upper right
1141B / G M .43 .95 C .22 .95 .06 .65 .06 .44 C .06 .19 .22 .05 .43 .05 C .65 .05 .81 .19 .81 .44 C .81 .65 .65 .95 .43 .95 Z / an egg-shaped ring, narrower at the top, without the line
1141C / G M .00 .95 L .87 .95 E J .00 .95 .87 .95 M .48 .95 L .48 .73 D .38 .59 2-6 M .31 .59 C .31 .69 .38 .73 .48 .73 C .64 .73 .72 .59 .72 .41 C .72 .18 .60 .05 .42 .05 C .27 .05 .15 .15 .08 .34 / a short stem into a bow open at the left, with a blob at the bow's upper end
1141D / G M .00 .95 L 0.99 .95 E J .00 .95 0.99 .95 M .60 .95 C .60 .65 .35 .52 .11 .51 C .12 .21 .27 .05 .52 .05 C .72 .05 .84 .13 .84 .26 C .84 .35 .77 .41 .68 .41 C .58 .41 .52 .35 .52 .25 C .52 .17 .56 .11 .65 .07 / a curve from the line to a point at the left, then a bowl that ends in a small ring
1141E / G M .70 1.00 L .70 .00 M .70 .75 C .58 .88 .42 .95 .29 .95 C .17 .95 .10 .88 .10 .79 C .10 .68 .19 .63 .35 .63 C .17 .63 .06 .55 .06 .41 C .06 .26 .17 .19 .31 .19 C .40 .19 .46 .22 .52 .28 / a shape like a reversed 3 tied to a stem at the right, without the line
1141F / G M .00 .95 L .97 .95 E J .00 .95 .97 .95 M .19 .37 L .19 .59 C .19 .80 .31 .91 .48 .91 C .65 .91 .76 .78 .76 .59 L .76 .00 / an arch right under the line, short at the left and long at the right
11420 / G M .37 .79 C .37 .58 .25 .50 .11 .44 C .17 .28 .27 .22 .42 .22 C .56 .22 .68 .25 .76 .32 M .76 1.00 L .76 .00 O .21 .81 .16 .15 / a ring with a bowl below it, tied to a stem at the right, without the line
11421 / G M .00 .95 L 1.02 .95 E J .00 .95 1.02 .95 M .55 .95 C .55 .65 .35 .52 .12 .51 C .14 .23 .27 .10 .50 .10 C .60 .10 .68 .12 .73 .18 D .74 .25 2.1-6 M .70 .15 L .73 -.10 / a curve from the line to a point at the left, then a bowl that ends in a blob with a short tail
11422 / G M .06 1.00 L .06 .73 C .06 .62 .15 .58 .28 .58 C .42 .58 .54 .57 .63 .55 M .28 .58 C .13 .56 .07 .48 .07 .37 C .07 .24 .17 .18 .32 .18 C .46 .18 .56 .22 .63 .28 M .63 1.00 L .63 .00 / two bowls at the left of a stem, the upper one open at the top, without the line
11423 / G M .00 .95 L .88 .95 E J .00 .95 .88 .95 M .68 .95 L .68 .00 M .68 .59 C .42 .62 .12 .58 .16 .41 D .19 .41 2.1-6 / a stem with an arm to the left that ends in a blob
11424 / G W .85 M .00 .95 L 1.14 .95 E J .00 .95 1.14 .95 M .62 .95 C .62 .78 .18 .82 .18 .65 C .18 .51 .38 .53 .63 .55 C .86 .56 .93 .44 .93 .23 L .93 .00 M .62 .54 L .62 .00 M .62 .23 C .46 .28 .23 .25 .20 .15 D .24 .14 1.5-4 / a double curve into an arch at the right, with the letter na small below
11425 / G M .00 .95 L .92 .95 E J .00 .95 .92 .95 M .22 .95 C .26 .65 .13 .62 .13 .42 C .13 .28 .22 .22 .37 .22 C .52 .22 .63 .27 .71 .35 M .71 .95 L .71 .00 / a wavy bowl tied to a stem at the right
11426 / G M .00 .95 L 1.01 .95 E J .00 .95 1.01 .95 M .52 .95 C .52 .69 .38 .62 .15 .61 L .60 .02 M .54 .43 C .53 .34 .48 .31 .43 .25 O .68 .43 .15 .15 / a curve to a point at the left, a slanting stroke down to the right, and a ring at its right
11427 / G M .00 .95 L .92 .95 E J .00 .95 .92 .95 M .72 .95 L .72 .00 M .72 .67 C .35 .77 .08 .65 .08 .45 C .08 .26 .20 .20 .36 .20 C .52 .20 .65 .26 .72 .32 / a stem with a round bowl at the left
11428 / G M .00 .95 L .88 .95 E J .00 .95 .88 .95 M .52 .03 L .12 .60 C .32 .65 .31 .92 .53 .92 C .65 .92 .71 .85 .71 .76 C .71 .65 .68 .58 .63 .53 / a point at the left with a long slanting stroke down to the right, and a hook under the line
11429 / G M .00 .95 L .96 .95 E J .00 .95 .96 .95 M .24 .95 L .24 .42 D .17 .33 2.1-6 M .13 .35 C .15 .42 .23 .45 .32 .45 C .50 .45 .65 .40 .75 .32 M .75 .95 L .75 .00 / two stems tied by an arm, the left one short with a blob at its foot
1142A / G W .85 M .00 .95 L 1.39 .95 E J .00 .95 1.39 .95 M .44 .95 C .44 .77 .13 .77 .13 .62 C .13 .49 .27 .49 .46 .51 C .69 .53 .85 .56 .98 .56 C 1.14 .56 1.19 .44 1.19 .27 L 1.19 .00 M .85 .95 L .85 .00 M .42 .50 L .42 .23 D .38 .16 1.4-4 M .37 .21 C .54 .28 .73 .25 .85 .15 / a double curve into an arch at the right, with the letter ma small below
1142B / G M .00 .95 L .93 .95 E J .00 .95 .93 .95 M .33 .95 L .33 .69 C .33 .50 .23 .41 .08 .39 C .14 .27 .27 .22 .41 .22 C .54 .22 .65 .26 .72 .32 M .72 .95 L .72 .00 / a short stem that bends to a point at the left, then a bowl tied to a stem at the right
1142C / G M .00 .95 L .88 .95 E J .00 .95 .88 .95 M .67 .95 L .67 .00 M .08 .56 C .19 .52 .27 .52 .35 .56 C .46 .61 .58 .62 .67 .58 / a stem with a wavy arm to the left
1142D / G W .9 M .00 .95 L 1.12 .95 E J .00 .95 1.12 .95 M .62 .95 C .62 .78 .18 .82 .18 .65 C .18 .51 .38 .53 .62 .55 C .85 .56 .92 .44 .92 .23 L .92 .00 M .58 .54 L .58 .00 M .13 .27 C .23 .22 .29 .24 .35 .27 C .45 .31 .52 .30 .58 .28 / a double curve into an arch at the right, with the letter ra small below
1142E / G M .00 .95 L 1.09 .95 E J .00 .95 1.09 .95 M .89 .95 L .89 .00 M .45 .03 C .35 .19 .12 .35 .12 .54 C .12 .65 .20 .71 .31 .71 C .45 .71 .52 .62 .52 .50 C .52 .65 .63 .71 .72 .71 C .78 .71 .85 .69 .89 .66 / two small arches tied to a stem at the right, the left one ending in a slanting stroke
1142F / G W .8 M .00 .95 L 1.19 .95 E J .00 .95 1.19 .95 M .62 .95 C .62 .78 .09 .82 .09 .63 C .09 .50 .35 .51 .62 .55 C .90 .58 1.03 .45 1.03 .27 L 1.03 .00 M .62 .54 L .62 .00 M .20 .01 C .13 .09 .06 .14 .06 .22 C .06 .29 .11 .33 .19 .33 C .29 .33 .34 .27 .34 .18 C .34 .29 .41 .33 .50 .33 C .55 .33 .58 .32 .62 .30 / a double curve into an arch at the right, with the letter la small below
11430 / G M .00 .95 L .98 .95 E J .00 .95 .98 .95 M .77 .95 L .77 .00 M .77 .73 C .46 .78 .15 .67 .15 .45 C .15 .32 .23 .26 .34 .26 C .48 .26 .50 .40 .61 .40 C .67 .40 .72 .37 .77 .34 / a stem with a bowl at the left whose foot waves up to the stem
11431 / G M .82 1.00 L .82 .00 M .05 .97 C .15 .81 .42 .73 .42 .58 C .42 .48 .37 .43 .28 .43 C .20 .43 .14 .48 .14 .56 C .14 .73 .42 .81 .51 .95 C .54 .77 .65 .58 .82 .48 / a loop open at the top, then an arm down to a stem at the right, without the line
11432 / G M .00 .95 L .92 .95 E J .00 .95 .92 .95 M .22 .95 C .26 .69 .13 .62 .13 .42 C .13 .28 .22 .22 .37 .22 C .50 .22 .62 .26 .71 .34 M .21 .78 L .71 .42 M .71 .95 L .71 .00 / a wavy bowl tied to a stem at the right, with a slanting stroke across it
11433 / G M .00 .95 L .95 .95 E J .00 .95 .95 .95 M .26 .95 C .31 .77 .29 .54 .09 .49 L .43 .00 M .09 .49 C .35 .48 .58 .46 .74 .42 M .74 .95 L .74 .00 / a curve to a point at the left with a slanting stroke down, tied by an arm to a stem
11434 / G M .00 .95 L 0.88 .95 E J .00 .95 0.88 .95 M .59 .95 C .59 .72 .10 .77 .10 .52 C .10 .23 .27 .04 .45 -.05 M .14 .42 C .31 .33 .42 .48 .56 .48 C .68 .48 .72 .41 .72 .32 C .72 .23 .69 .19 .65 .15 / a curve down the left side that ends at the lower right, with a small arch at the middle
11435 / G M .88 .95 L 1.23 .95 E J .88 .95 1.23 .95 M 1.04 .95 L 1.04 .00 / the vowel aa: a stem at the right
11436 / G M .00 .95 L .35 .95 E J .00 .95 .35 .95 M .15 .95 L .15 .00 M .15 .95 C .05 1.09 .09 1.33 .28 1.33 C .50 1.33 .69 1.12 .91 .95 / the vowel i: a stem before the letter with a hook that reaches over the letter
11437 / G M .88 .95 L 1.23 .95 E J .88 .95 1.23 .95 M 1.04 .95 L 1.04 .00 M .57 .98 C .50 1.15 .52 1.28 .65 1.28 C .77 1.28 .89 1.12 1.04 .95 / the vowel ii: a stem after the letter with a hook that reaches back over the letter
11440 / G M .91 .95 L 1.25 .95 E J .91 .95 1.25 .95 M 1.08 .95 L 1.08 .00 M .04 1.31 C .14 1.15 .48 1.15 .58 1.30 C .69 1.15 1.00 1.15 1.09 1.31 L 1.08 .95 / the vowel o: a double wave above the letter and a stem after it
11441 / G M .91 .95 L 1.25 .95 E J .91 .95 1.25 .95 M 1.08 .95 L 1.08 .00 M .04 1.31 C .14 1.15 .48 1.15 .58 1.30 C .69 1.15 .91 1.14 1.08 1.18 L 1.08 .95 M 1.08 1.18 C 1.18 1.32 1.15 1.49 .98 1.50 C .85 1.51 .81 1.43 .71 1.46 C .62 1.49 .58 1.57 .54 1.65 / the vowel au: a double wave above the letter whose end curls up, and a stem after the letter
11445 / G O 1.28 .75 .18 .23 O 1.27 .28 .19 .23 / the sign for a breath at the end: a figure eight after the letter
11447 / G M .33 1.00 C .42 .87 .37 .79 .27 .72 C .12 .59 .15 .54 .31 .48 C .45 .42 .48 .36 .48 .27 C .48 .13 .38 .08 .13 .12 D .12 .12 1.6-4 M .29 .10 L .48 -.19 / a sign that a sound is left out: a double curve with a blob and a tail at the foot
11448 / G D .08 .58 1.5 M .08 .22 C .14 .05 .25 -.08 .38 -.17 / a sign that ends a line: a dot over a short stroke that leans down to the right
11449 / G W .85 M .18 .80 C .27 .92 .35 .95 .45 .95 C .58 .95 .64 .90 .70 .83 C .77 .92 .85 .95 .92 .95 C 1.02 .95 1.08 .88 1.11 .80 M .70 .83 C .63 .73 .55 .64 .46 .55 C .69 .54 .82 .44 .82 .28 C .82 .13 .74 .05 .59 .05 C .38 .05 .19 .22 .05 .47 M .27 1.36 C .38 1.23 .46 1.16 .60 1.16 C .74 1.16 .85 1.23 .94 1.38 M .60 1.68 L .60 1.57 C .69 1.57 .73 1.52 .73 1.46 C .73 1.39 .67 1.36 .61 1.36 C .55 1.36 .52 1.38 .48 1.42 / the holy sign om: a bowl open at the left under two arches, with a crescent and a small hook above
1144A / G M .50 .02 C .38 .15 .12 .31 .12 .42 C .12 .54 .38 .62 .38 .81 C .38 .91 .32 .95 .23 .95 C .12 .95 .05 .88 .05 .79 C .05 .67 .15 .61 .25 .55 / the sign for a good beginning: a loop with a stroke down to the right
1144B / G M .06 1.15 L .06 -.15 / the full stop: a tall upright stroke
1144C / G M .06 1.15 L .06 -.15 M .32 1.15 L .32 -.15 / the end of a verse: two tall upright strokes
1144D / G M .05 .22 C .11 .05 .22 -.08 .36 -.17 / the comma: a short stroke that leans down to the right
1144E / G M .25 .93 L .05 .75 L .25 .57 M .25 .35 L .05 .18 L .25 .01 / a sign that fills a gap: two small angles that point left, one above the other
1144F / G T -.08 -.08 O .21 .51 .15 .17 / a sign that shortens a word: a small ring at half height
11450 / G T -.05 -.05 O .36 .49 .30 .35 / the digit 0: an oval ring
11451 / G M .37 .00 L .05 .42 C .23 .47 .42 .60 .42 .79 C .42 .90 .37 .95 .27 .95 C .17 .95 .12 .88 .12 .81 C .12 .72 .18 .66 .27 .66 C .32 .66 .37 .68 .41 .72 / the digit 1: a small ring whose right side runs to a point at the left and down to the right
11452 / G M .05 .79 C .12 .92 .19 .95 .28 .95 C .45 .95 .52 .82 .52 .67 C .52 .48 .42 .33 .23 .34 D .14 .34 1.8-5 M .31 .35 C .42 .23 .46 .12 .48 .03 / the digit 2: a bow open at the left with a blob at its foot and a tail down
11453 / G M .05 .83 C .13 .92 .23 .95 .32 .95 C .44 .95 .50 .88 .50 .78 C .50 .64 .38 .55 .17 .52 C .42 .53 .55 .44 .55 .28 C .55 .13 .42 .07 .13 .12 D .11 .12 1.8-5 M .29 .11 C .38 -.02 .44 -.15 .46 -.25 / the digit 3: two bows open at the left with a blob at the foot and a tail down
11454 / G M .23 .98 L .05 .73 C .23 .58 .52 .38 .52 .19 C .52 .09 .45 .05 .33 .05 C .21 .05 .14 .09 .14 .19 C .14 .35 .27 .46 .38 .58 L .75 .98 / the digit 4: two arms that cross over a loop at the foot
11455 / G M .05 .48 C .09 .23 .20 .12 .37 .12 C .50 .12 .57 .23 .57 .38 C .57 .56 .45 .67 .22 .68 C .38 .75 .50 .85 .56 .97 L .83 .67 L .83 .00 / the digit 5: a bowl open at the left, joined at the top to a bent stem at the right
11456 / G M .57 .90 C .50 .95 .42 .95 .35 .95 C .19 .95 .11 .87 .11 .76 C .11 .62 .23 .55 .43 .55 C .19 .55 .09 .45 .09 .31 C .09 .16 .19 .09 .35 .09 C .45 .09 .53 .12 .58 .15 D .52 .20 1.7-5 M .55 .18 C .65 -.08 .58 -.21 .42 -.21 C .27 -.19 .19 -.10 .02 -.05 / the digit 6: two bows open at the right with a blob and a tail below that turns left
11457 / G M .07 .46 L .07 .69 C .07 .87 .15 .95 .31 .95 C .46 .95 .54 .87 .54 .69 L .54 .00 / the digit 7: an arch, short at the left and long at the right
11458 / G M .02 .76 L .72 1.01 M .28 .85 C .42 .62 .15 .50 .15 .25 C .15 .10 .23 .05 .37 .05 C .55 .05 .69 .19 .82 .40 / the digit 8: a leaning bar with a curve below it that ends in a bowl open at the right
11459 / G M .18 1.02 C .50 .91 .62 .81 .62 .64 C .62 .52 .55 .47 .46 .47 C .32 .47 .28 .58 .30 .72 C .13 .72 .06 .62 .06 .52 C .06 .27 .27 .10 .63 -.05 / the digit 9: a curl at the middle with a tail down to the right
1145A / G M .05 .59 C .12 .42 .22 .28 .36 .20 M .05 .22 C .12 .05 .22 -.08 .36 -.17 / a double comma: two short strokes that lean down to the right, one above the other
1145B / G T 0 -.06 D .42 .20 2-6 M .46 .13 C .32 .04 .06 .10 .06 .41 C .06 .59 .17 .70 .34 .70 C .62 .70 .67 .20 .88 .20 C 1.06 .20 1.05 .56 1.26 .56 C 1.43 .56 1.44 .24 1.62 .24 C 1.78 .24 1.82 .40 1.99 .47 / a sign for a name to add: a curl with a blob that runs into a long wave
1145D / G M -2.10 .98 L -1.76 .60 L -1.42 .98 M -2.10 .02 L -1.76 .40 L -1.42 .02 D -1.76 .98 1.4-3 D -1.76 .02 1.4-3 / a sign to add words: two angles that meet tip to tip, with a dot in each
1145F / G M .13 .98 C .00 .73 .06 .44 .42 .44 C .65 .44 .77 .54 .84 .68 D .43 .74 1.7-4 M .32 .44 L .32 .02 M .32 .07 C .38 .15 .46 .19 .55 .19 C .69 .19 .81 .08 .95 .02 / a letter for the Vedic nasal: a bowl with a dot inside, on a stem with a wave at the foot
11460 / G M .02 .95 L .82 .95 M .02 .05 L .85 .05 M .11 .95 L .76 .05 M .73 .95 L .11 .05 / the breath before ka: an hourglass shape
11461 / G M .08 .65 C .35 .65 .46 .67 .46 .81 C .46 .92 .38 .95 .30 .95 C .14 .95 .06 .81 .06 .54 C .06 .23 .23 .05 .55 .05 C .88 .05 1.06 .23 1.06 .54 C 1.06 .81 .98 .95 .82 .95 C .73 .95 .66 .90 .66 .81 C .66 .68 .77 .65 1.05 .65 / the breath before pa: a deep bowl whose two ends curl inward
""")
MARKS_ = {
    0x11438: ("bot", "M -.28 -.08 C -.1 -.02 .15 -.02 .32 -.28", "the vowel u: a stroke below that arches down to the right"),
    0x11439: ("bot", "M 0 .0 L 0 -.08 C -.02 -.28 -.12 -.33 -.21 -.33 C -.3 -.33 -.35 -.28 -.35 -.21 C -.35 -.12 -.28 -.08 -.18 -.08 C 0 -.08 .12 -.16 .25 -.34", "the vowel uu: a loop below with a short stem and a tail to the right"),
    0x1143A: ("bot", "M .05 -.03 C -.12 -.04 -.18 -.1 -.18 -.2 C -.18 -.33 -.05 -.36 .05 -.36 C .12 -.36 .18 -.34 .22 -.32", "the vowel ri: a hook below, open at the right"),
    0x1143B: ("bot", "M .05 -.03 C -.08 -.04 -.16 -.08 -.16 -.16 C -.16 -.26 -.06 -.28 .04 -.28 C .1 -.28 .14 -.27 .18 -.25 M .04 -.28 C -.08 -.29 -.12 -.35 -.12 -.41 C -.12 -.52 -.02 -.54 .06 -.54 C .14 -.54 .2 -.52 .24 -.5", "the long vowel ri: a double hook below, open at the right"),
    0x1143C: ("bot", "M -.15 -.1 C -.08 -.02 .08 -.02 .08 -.14 C .08 -.24 -.08 -.3 -.08 -.42 C -.08 -.5 0 -.52 .08 -.52 C .14 -.52 .2 -.51 .24 -.5", "the vowel li: a double curve below"),
    0x1143D: ("bot", "M -.14 -.08 C -.08 0 .06 0 .06 -.1 C .06 -.2 -.07 -.2 -.07 -.29 C -.07 -.36 .04 -.35 .2 -.33 M .02 -.34 C -.07 -.38 -.07 -.43 -.07 -.47 C -.07 -.57 .04 -.59 .1 -.59 C .16 -.59 .2 -.58 .25 -.57", "the long vowel li: a double curve below with a second hook at its foot"),
    0x1143E: ("top", "M -.5 .24 C -.4 .08 -.1 .08 0 .23 C .1 .08 .4 .08 .5 .24", "the vowel e: a double wave above"),
    0x1143F: ("top", "M -.5 .24 C -.4 .08 -.1 .08 0 .23 C .08 .11 .2 .11 .28 .11 C .42 .11 .5 .19 .5 .3 C .5 .42 .4 .46 .3 .46 C .18 .46 .14 .4 .04 .44 C -.06 .48 -.1 .56 -.14 .62", "the vowel ai: a double wave above whose right end curls up and back"),
    0x11442: ("bot", "M -.2 -.03 L .2 -.4", "the sign that takes the vowel away: a slanting stroke below; before another letter it joins the two, and the second one stands small below the first"),
    0x11443: ("top", "W .85 M -.28 .24 C -.17 .06 .17 .06 .28 .24 M -.02 .62 L -.02 .54 C .08 .54 .13 .49 .13 .43 C .13 .36 .07 .33 0 .33 C -.06 .33 -.1 .35 -.13 .38", "the nasal sign: a crescent above with a small hook on it"),
    0x11444: ("top", "O 0 .18 .12 .12", "the sign for a final m: a ring above"),
    0x11446: ("bot", "D 0 -.14 1.4", "the dot below that changes the sound of a letter"),
    0x1145E: ("top", "M .17 .6 L -.09 .42 C .04 .4 .12 .36 .12 .27 C .12 .16 0 .13 -.14 .19 M .02 .16 L .16 .04", "a sign that two words run together: a small angle and hook with a tail, above"),
}
ABOUT = "Newa letters hang from a line that runs along the top of the whole word, and are as tall as capitals. About ten letters, the digits and the punctuation have no line. Vowel signs sit above, below, before or after the letter."
_low = [u for u in range(0x1140E, 0x11435) if u not in (0x11413, 0x11419, 0x11424, 0x1142A, 0x1142D, 0x1142F)]      # the breathy letters keep the sign: their own second part fills the space below
_bare = {u: re.sub(r" M \S+ \S+ L \S+ \S+ E J \S+ \S+ \S+ \S+", "", FORMS[u]) for u in _low}      # small letters lose their piece of the line
alphabet(globals(), FORMS, words=NOTES, bold=0.68, high=0.98, depth=0.35, marks=MARKS_, pairs=lambda a, b: False, always=tuple(u for u, t in FORMS.items() if "J " in t), stack=(0x11442, _low, 0.6, _bare))
FEATURES, LETTERS, MARKS = globals()["FEATURES"], globals()["LETTERS"], globals()["MARKS"]  # alphabet() makes these
MARKS["uni11430.reph"] = (None, "top", lambda P: draw(Mark(P), "M .02 -.02 C -.13 .06 -.18 .14 -.18 .24 C -.18 .36 -.09 .42 .02 .42 C .11 .42 .17 .38 .22 .32", 0.8))      # ra before another letter: a hook above it
_all = " ".join(f"uni{u:04X}" for u in range(0x1140E, 0x11435)); _first = " ".join(f"uni{u:04X}" for u in (*_low, 0x11446)) + " " + " ".join(f"uni{u:04X}.low" for u in _low)
FEATURES = f"feature rphf {{\n sub uni11430' uni11442' [{_all}] by uni11430.reph;\n}} rphf;\n" + re.sub(r"sub (\S+) (\S+) by", rf"sub [{_first}] \1' \2' by", FEATURES)


def _over(f, before):
    """A vowel sign that reaches over its neighbour: its place in the word is as wide as its own piece of the line, and only the other side of the line runs on."""
    def form(P):
        st, at = f(P); a, b = (st[0].p.getPoint(i).x() for i in (0, 1)); return (st[:-1], dict(at, xr=b)) if before else (st[:-2] + st[-1:], dict(at, xl=a))
    return form


for _n in ("uni11436", "uni11437", "uni11440", "uni11441"):
    LETTERS[_n] = (LETTERS[_n][0], _over(LETTERS[_n][1], _n == "uni11436"))
METRICS = (1410, -620)
_l = [chr(u) for u in FORMS]
_words = " ".join("".join(_l[(i * a + b) % len(_l)] for a, b in ((1, 0), (7, 3), (5, 1), (3, 2))[:2 + i % 3]) for i in range(len(_l)))
_m = [chr(u) for u in MARKS_]; _c = [chr(u) for u in range(0x1140E, 0x11435)]; _words += " " + " ".join(l + m for l in _c for m in (*_m, "\U00011435", "\U00011436", "\U00011437", "\U00011440", "\U00011441", "\U00011445"))
_words += " " + " ".join(a + "\U00011442" + _c[(i + 7) % len(_c)] for i, a in enumerate(_c))
QA = dict(pad=48,
    code="Newa", ocr=None, letters=[c for c in _l if c not in "𑐵𑐶𑐷𑑀𑑁𑑅"], words=_words, ref="𑐎", marks=_m, joined=False,
    trusted=["npm/noto-sans-newa", "noto/NotoSansNewa-Regular.ttf"], pointed=_words, room=(-1050, 1830), hanging=True)
ACCEPTED = {"a sharp corner in bold, drawn like the corners of Arbux Sans's Z, N and M": "𑐆𑐇𑐗𑑀𑑊", "where two strokes meet": "𑐘𑐙𑐡𑐦𑐪𑐲𑑒𑑓𑑖𑑟𑐽", "where two strokes meet in a joined form": ["uni11412.low", "uni11415.low", "uni11418.low", "uni11426.low", "uni11432.low"]}      # looked at zoomed in (qa_zoom.py)
CORRECTIONS = {                                             # the description file: where measuring the published font gives a wrong answer
    0x11440: {"height": "tall"},      # in the published font the wave takes the place of the line along the top; ours stands above that line, so it is taller
}
