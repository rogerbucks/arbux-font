"""Arbux Meetei Mayek: original drawings for Meitei (Manipuri), the language of Manipur. A preview until native readers approve it.

Letters that hang from a short bar, with bows and square rooms. Drawn with tools/alphabet.py. What every character must look like: docs/scripts/meeteimayek.txt.
"""
from alphabet import alphabet, table

FORMS, NOTES = table("""
ABC0 / G W .75 M .00 .94 L 1.24 .94 M .14 .94 L .14 .05 L 1.10 .05 L 1.10 .94 M .46 .94 L .46 .05 M .78 .94 L .78 .05 M .14 .18 L 1.10 .85 / a wide box of three rooms under a bar, crossed by a rising stroke
ABC1 / G M .41 .05 C .18 .07 .06 .27 .06 .52 C .06 .78 .16 .94 .32 .94 C .48 .94 .57 .83 .57 .57 C .57 .83 .66 .94 .82 .94 C .98 .94 1.07 .76 1.07 .52 C 1.07 .25 .96 .07 .73 .05 / a wide round shape, open at its foot, with a short stem inside its top
ABC2 / G M .00 .94 L .85 .94 M .73 .94 L .73 .53 C .67 .67 .55 .71 .41 .71 C .20 .71 .07 .57 .07 .37 C .07 .16 .23 .05 .44 .05 C .60 .05 .71 .11 .80 .21 / like Latin C hanging from a bar by a short stem at the right
ABC3 / G M .00 .94 L .99 .94 M .13 .94 L .13 .04 M .47 .94 L .47 .04 M .13 .47 L .98 .47 M .91 .47 C .73 .44 .67 .32 .73 .20 C .76 .11 .87 .05 1.01 .05 / two stems under a bar, crossed by a second bar with a small curl at its end
ABC4 / G M .04 .94 C .25 .80 .33 .62 .33 .43 C .33 .21 .21 .09 .02 .05 M .00 .94 L 1.39 .94 M .56 .94 L .56 .04 M .84 .94 L .84 .04 M 1.35 .94 C 1.14 .80 1.07 .62 1.07 .43 C 1.07 .21 1.17 .09 1.37 .05 / two stems between two bows that face each other, under a bar
ABC5 / G M .00 .94 L .98 .94 M .16 .94 C .07 .71 .08 .53 .08 .43 C .09 .18 .28 .05 .52 .05 C .67 .05 .78 .11 .87 .20 M .85 .94 L .64 .53 / like Latin C under a bar, with a short slanting stroke inside
ABC6 / G M .04 .94 C .25 .80 .33 .62 .33 .43 C .33 .21 .21 .09 .02 .05 M .00 .94 L 1.08 .94 M 1.05 .94 C .85 .82 .77 .66 .77 .44 C .77 .23 .89 .09 1.08 .05 M .32 .45 L .78 .45 / two bows back to back under a bar, joined by a bar across the middle
ABC7 / G M .02 .16 C .09 .09 .14 .05 .25 .05 C .37 .05 .46 .14 .46 .32 C .46 .55 .30 .82 .05 .94 L .39 .94 C .66 .94 .82 .89 .92 .76 C .99 .67 1.03 .59 .99 .52 C .94 .41 .69 .44 .67 .59 C .67 .75 .85 .83 .99 1.03 / a bow under a bar that runs into a loop at the right
ABC8 / G M .04 .94 C .25 .80 .33 .62 .33 .43 C .33 .21 .21 .09 .02 .05 M .00 .94 L 1.01 .94 M .29 .27 C .34 .53 .46 .62 .59 .62 C .73 .62 .82 .53 .78 .39 C .73 .21 .78 .12 .96 .16 / a bow under a bar, with an arch at its right
ABC9 / G M .44 .94 L 1.27 .94 M .51 .94 L .51 .05 M .82 .94 L .82 .05 M .04 .05 L 1.13 .05 L 1.13 .94 M .02 .43 C .16 .46 .28 .39 .28 .25 C .28 .14 .23 .07 .14 .05 / a box of two rooms under a bar, whose foot runs into a small bow at the left
ABCA / G M .00 .94 L .91 .94 M .45 .94 L .45 .30 C .45 .12 .36 .05 .25 .05 C .07 .05 .00 .25 .20 .41 M .45 .30 C .45 .12 .55 .05 .66 .05 C .83 .05 .91 .25 .71 .41 / a stem under a bar that ends in two curls, like an anchor
ABCB / G M .04 .94 C .25 .80 .33 .62 .33 .43 C .33 .21 .21 .09 .02 .05 M .00 .94 L 1.15 .94 M 1.10 .94 C .92 .78 .84 .59 .84 .39 C .84 .23 .94 .11 1.14 .05 M .55 .60 L .84 .28 / two bows back to back under a bar, the right one with a short slanting stroke
ABCC / G W 0.8 M .00 .94 L 1.08 .94 M .34 .94 C .16 .89 .11 .78 .11 .66 C .11 .48 .21 .41 .41 .39 L .07 .05 M .75 .94 C .92 .89 .98 .78 .98 .66 C .98 .48 .87 .41 .67 .39 C .78 .23 .87 .05 1.07 .05 / a round bowl under a bar, open at its foot, with two spreading legs
ABCD / G M .00 .94 L .98 .94 M .02 .05 C .48 .04 .30 .73 .66 .73 C .82 .73 .88 .62 .88 .53 C .88 .36 .78 .28 .59 .35 / a long rising wave that ends in a curl, under a bar
ABCE / G W 0.4 M .00 .94 L 1.08 .94 M .13 .94 C .12 .66 .25 .43 .52 .43 C .75 .43 .92 .52 .99 .64 C 1.05 .80 .75 .83 .75 .67 C .75 .52 .99 .41 .99 .21 C .99 .14 .98 .09 .94 .04 M .18 .04 C .18 .18 .23 .23 .34 .23 C .46 .23 .53 .16 .56 .04 C .57 .18 .64 .23 .76 .23 C .83 .23 .91 .21 .95 .18 / a bowl under a bar that ends in a loop, over a small letter m
ABCF / G M .00 .94 L 1.01 .94 M .04 .94 C .25 .78 .34 .60 .34 .43 C .34 .21 .20 .09 .02 .05 M .30 .62 C .80 .55 .96 .41 .96 .27 C .96 .12 .85 .05 .75 .05 C .66 .05 .60 .07 .55 .12 / a bow under a bar, with a second bow at its right
ABD0 / G M .00 .94 L .94 .94 M .04 .94 C .28 .71 .34 .36 .09 .04 M .27 .50 C .53 .60 .71 .39 .91 .55 M .14 .11 C .44 .20 .75 .00 .96 .16 / a bow under a bar, with two waves at its right
ABD1 / G W .85 M .00 .94 L 1.07 .94 M .12 .94 C .05 .75 .07 .59 .07 .50 C .07 .23 .27 .05 .59 .05 C .82 .05 .94 .11 1.05 .18 M .45 .94 L .45 .06 M .77 .94 L .77 .06 / like Latin C under a bar, crossed by two stems
ABD2 / G M .00 .94 L .99 .94 M .13 .94 L .13 .04 M .44 .94 L .44 .04 M .72 .94 L .72 .62 C .72 .50 .78 .44 .87 .44 C .98 .44 1.02 .52 1.02 .64 / two stems under a bar, with a small hook at the right
ABD3 / G M .00 .94 L .89 .94 L .11 .46 L .78 .55 M .57 .52 C .39 .44 .37 .23 .44 .12 C .52 .04 .69 .04 .80 .12 / a zigzag under a bar, with a small Latin c hanging from its foot
ABD4 / G M .06 .05 L .06 .57 C .06 .82 .18 .94 .36 .94 C .53 .94 .65 .82 .65 .57 L .65 .05 Z M .06 .50 L .65 .50 M .65 .59 C .65 .85 .75 .94 .85 .94 C .98 .94 1.02 .82 1.02 .69 / a tall arch with a bar at its middle and its foot, and a hook at the right
ABD5 / G M .00 .94 L .96 .94 M .04 .94 C .27 .75 .75 .53 .75 .27 C .75 .12 .64 .05 .48 .05 C .32 .05 .21 .12 .21 .27 C .21 .53 .69 .75 .92 .94 / a tall loop hanging from a bar by two crossing strokes
ABD6 / G M .00 .94 L .83 .94 C .44 .75 .20 .53 .20 .30 C .20 .14 .30 .05 .44 .05 C .57 .05 .64 .09 .73 .18 / a bar that turns back into a deep curve, open at the right
ABD7 / G W 0.8 M .00 .94 L 1.01 .94 M .04 .94 C .27 .75 .52 .50 .52 .28 C .52 .14 .43 .05 .28 .05 C .14 .05 .07 .14 .07 .27 C .07 .53 .44 .67 .91 .73 C .69 .55 .69 .05 1.05 .05 / a loop under a bar, whose stroke runs on into a bow at the right
ABD8 / G M .00 .94 L 1.05 .94 M .46 .94 L .46 .30 C .46 .12 .37 .05 .25 .05 C .12 .05 .06 .12 .06 .25 C .06 .39 .18 .44 .32 .44 L 1.03 .44 M .94 .44 C .76 .41 .73 .30 .78 .18 C .82 .09 .92 .05 1.05 .05 / a stem under a bar that ends in a loop, with a small Latin c at the right
ABD9 / G M .00 .94 L .71 .94 M .56 .94 L .56 .04 M .56 .36 C .55 .18 .44 .11 .32 .11 C .12 .11 .02 .30 .21 .50 / a stem under a bar, with a small cup at its left foot
ABDA / G M .02 .94 L .91 .94 M .76 .94 L .76 .04 M .37 .94 L .37 .62 C .37 .44 .32 .38 .23 .38 C .14 .38 .09 .43 .05 .53 / a stem under a bar, with a small hook at its left
ABDB / G M .00 .94 L 1.21 .94 M .13 .94 L .13 .05 L .77 .05 L .77 .94 M .45 .94 L .45 .05 M 1.07 .94 L 1.07 .55 / a box of two rooms under a bar, with a short stem at the right
ABDC / G M .00 .94 L .73 .94 M .59 .94 L .59 .04 M .04 .60 C .36 .60 .52 .50 .59 .27 / a stem under a bar, with a curve that falls to it from the left
ABDD / G M .00 .94 L .82 .94 M .13 .94 L .13 .04 M .47 .94 L .47 .04 M .13 .47 L .78 .47 / two stems under a bar, crossed by a second bar in the middle
ABDE / G M .04 .94 C .25 .80 .33 .62 .33 .43 C .33 .21 .21 .09 .02 .05 M .00 .94 L 1.15 .94 M .58 .94 L .58 .04 M 1.12 .94 C .91 .80 .83 .62 .83 .43 C .83 .21 .94 .09 1.14 .05 / a stem between two bows back to back, under a bar
ABDF / G W 0.6 M .00 .94 L 1.05 .94 M .12 .94 C .08 .76 .07 .62 .08 .48 C .12 .20 .32 .05 .55 .05 C .75 .05 .87 .11 .98 .21 M .43 .94 C .36 .62 .39 .41 .59 .39 C .67 .39 .75 .41 .82 .46 e 0+1 M .94 .94 L .75 .62 / two Latin letters C, one inside the other, under a bar, with a short slanting stroke at the right
ABE0 / G M .28 .98 L .05 .59 C .36 .55 .86 .59 .86 .28 C .86 .12 .76 .05 .64 .05 C .50 .05 .43 .14 .43 .28 C .43 .57 .75 .76 .89 .98 / a slanting stroke that turns into a loop, whose end rises to the right
ABE1 / G M .00 .94 L .91 .94 M .13 .94 L .13 .05 L .77 .05 L .77 .94 M .45 .94 L .45 .05 / a box of two rooms under a bar
ABE2 / G M .04 .94 C .25 .80 .33 .62 .33 .43 C .33 .21 .21 .09 .02 .05 M .00 .94 L 1.01 .94 M .33 .43 C .67 .55 .96 .50 .96 .25 C .96 .11 .87 .05 .76 .05 C .66 .05 .60 .12 .60 .23 / a bow under a bar, with a curl at its right
ABEB / G M .06 1.01 L .06 .02 M .34 1.01 L .34 .02 / the full stop: two tall stems
ABF0 / G O .41 .50 .36 .44 / the digit zero: a ring
ABF1 / G W 0.5 M .41 .57 C .50 .50 .69 .53 .69 .75 C .69 .89 .55 .94 .39 .94 C .20 .94 .06 .87 .06 .73 C .06 .44 .55 .48 .55 .23 C .55 .11 .46 .05 .37 .05 C .28 .05 .23 .09 .16 .16 b 0+3 / the digit one: like Latin S whose top curls in
ABF2 / G W 0.5 M .41 .57 C .50 .50 .69 .53 .69 .75 C .69 .89 .55 .94 .39 .94 C .20 .94 .06 .87 .06 .73 C .06 .48 .57 .46 .57 .21 C .57 .11 .48 .05 .39 .05 C .30 .05 .23 .11 .23 .20 C .23 .37 .85 .50 .85 .04 b 0+3 / the digit two: like Latin S whose top curls in and whose foot makes a loop
ABF3 / G W 0.4 M .41 .57 C .50 .50 .69 .53 .69 .75 C .69 .89 .55 .94 .39 .94 C .20 .94 .06 .87 .06 .73 C .06 .48 .53 .48 .53 .21 C .53 .11 .46 .05 .37 .05 C .28 .05 .21 .11 .21 .20 C .21 .32 .39 .37 .55 .36 C .83 .36 .99 .30 .99 .18 C .99 .09 .92 .05 .84 .05 C .76 .05 .70 .11 .70 .18 C .70 .36 .98 .44 1.15 .28 b 0+3 / the digit three: like Latin S whose top curls in and whose foot makes two loops
ABF4 / G W 0.6 M .16 .78 C .18 .89 .25 .94 .36 .94 C .48 .94 .55 .87 .55 .78 C .55 .55 .07 .57 .07 .28 C .07 .12 .20 .05 .37 .05 C .55 .05 .67 .14 .67 .27 C .67 .44 .46 .48 .36 .32 / the digit four: like Latin S turned round, with a large curl at its foot
ABF5 / G W 0.4 M .73 .60 C .83 .75 .75 .94 .41 .94 C .18 .94 .06 .83 .06 .67 C .06 .52 .21 .42 .41 .42 C .57 .42 .62 .50 .59 .59 C .53 .67 .36 .66 .36 .50 L .36 .04 b 0+1 / the digit five: a wide bowl that curls in and ends in a stem
ABF6 / G W 0.5 M .73 .60 C .83 .75 .75 .94 .41 .94 C .18 .94 .06 .83 .06 .67 C .06 .52 .21 .42 .41 .42 C .57 .42 .62 .50 .59 .59 C .53 .67 .36 .66 .36 .50 L .36 .07 L .83 .39 b 0+1 / the digit six: a wide bowl that curls in and ends in a stem, with a tick up to the right
ABF7 / G W 0.75 M .05 .78 C .07 .91 .14 .94 .21 .94 C .39 .94 .43 .71 .43 .44 C .43 .18 .36 .05 .23 .05 C .14 .05 .07 .11 .07 .21 C .07 .46 .83 .44 1.01 .71 C 1.08 .85 .99 .94 .89 .94 C .78 .94 .69 .85 .71 .71 C .75 .57 .88 .46 .88 .28 C .88 .14 .82 .07 .67 .07 / the digit seven: two tall curls side by side, joined by a rising stroke with a loop at each end
ABF8 / G W 0.5 M .73 .60 C .83 .75 .75 .94 .41 .94 C .18 .94 .06 .83 .06 .67 C .06 .52 .21 .42 .41 .42 C .57 .42 .62 .50 .59 .59 C .53 .67 .36 .66 .36 .50 L .36 .23 C .36 .05 .16 .02 .07 .18 b 0+1 / the digit eight: a wide bowl that curls in and ends in a stem with a hook to the left
ABF9 / G W 0.5 M .73 .60 C .83 .75 .75 .94 .41 .94 C .18 .94 .06 .83 .06 .67 C .06 .52 .21 .42 .41 .42 C .57 .42 .62 .50 .59 .59 C .53 .67 .36 .66 .36 .50 L .36 .18 C .36 .09 .30 .05 .23 .05 C .14 .05 .07 .09 .07 .16 C .07 .25 .16 .28 .36 .28 L .71 .28 b 0+1 / the digit nine: a wide bowl that curls in and ends in a stem with a loop at its foot, crossed by a bar
AAE0 / G M .16 .75 C .25 .87 .36 .94 .50 .94 C .71 .94 .82 .82 .82 .60 L .82 .04 M .04 .18 C .23 .02 .55 .20 .82 .07 / an old letter: a tall bow open at the left, with a wave along its foot
AAE1 / G M .00 .94 L .85 .94 M .14 .94 L .14 .44 C .14 .18 .28 .05 .46 .05 C .62 .05 .73 .12 .82 .27 / an old letter: a deep curve under a bar, open at the right
AAE2 / G M .14 .04 C .32 .11 .36 .27 .28 .39 C .18 .55 .07 .66 .07 .78 C .07 .89 .14 .94 .23 .94 C .32 .94 .36 .85 .36 .71 L .73 .71 C .73 .85 .78 .94 .87 .94 C .96 .94 1.01 .89 1.01 .78 C 1.01 .66 .89 .55 .80 .39 C .73 .27 .76 .11 .94 .04 / an old letter: two waves with curled tops, joined by a bar
AAE3 / G M .69 .99 L .55 .04 M .07 .14 C .07 .39 .16 .48 .28 .48 C .43 .48 .53 .37 .58 .21 M .67 .87 C .71 .71 .80 .62 .92 .62 C 1.08 .62 1.17 .71 1.17 .89 / an old letter: a leaning stem with an arch at its left and a cup at its right
AAE4 / G W .8 M .23 .69 C .50 .44 .53 .30 .50 .20 C .44 .02 .11 .00 .06 .20 C .02 .50 .36 .94 .57 .94 C .78 .94 1.15 .48 1.15 .25 C 1.15 .12 1.07 .05 .94 .05 C .80 .05 .72 .12 .72 .25 C .72 .50 1.03 .94 1.26 .94 C 1.39 .94 1.45 .85 1.45 .69 L 1.45 .04 / an old letter: two tall loops and a stem, all joined at the top
AAE5 / G M .00 .94 L .91 .94 M .12 .62 L .78 .62 L .78 .05 L .12 .05 Z M .45 .94 L .45 .05 / an old letter: a box that hangs from a bar by a stem through its middle
AAE6 / G W .8 M .41 .05 C .18 .07 .06 .27 .06 .52 C .06 .80 .18 .94 .32 .94 C .50 .94 .78 .64 .78 .44 C .78 .32 .71 .23 .59 .23 C .46 .23 .39 .32 .39 .44 C .39 .64 .69 .94 .85 .94 C .99 .94 1.10 .80 1.10 .52 C 1.10 .27 .99 .07 .75 .05 / an old letter: a wide round shape, open at its foot, with a loop inside its top
AAE7 / G M .06 .04 L .06 .69 C .06 .87 .12 .94 .23 .94 C .44 .94 .82 .46 .82 .25 C .82 .12 .73 .05 .59 .05 C .44 .05 .36 .12 .36 .25 C .36 .46 .75 .94 .94 .94 C 1.05 .94 1.11 .87 1.11 .69 L 1.11 .04 / an old letter: a wide arch with a loop inside
AAE8 / G W 0.75 M .00 .94 L .85 .94 M .13 .94 L .13 .04 M .28 .67 L .62 .67 C .75 .67 .78 .60 .75 .48 L .62 .04 b 0+1 / an old letter: a stem under a bar, with a hook at its right
AAE9 / G W 0.8 M .00 .94 L 1.63 .94 M .05 .94 C .28 .75 .69 .52 .69 .27 C .69 .12 .59 .05 .44 .05 C .30 .05 .20 .12 .20 .27 C .20 .50 .57 .71 .82 .94 C 1.05 .75 1.44 .52 1.44 .27 C 1.44 .12 1.33 .05 1.19 .05 C 1.05 .05 .94 .12 .94 .27 C .94 .50 1.31 .71 1.58 .94 / an old letter: two tall loops hanging from a bar by crossing strokes
AAEA / G M .06 .05 L .06 .57 C .06 .82 .18 .94 .40 .94 C .62 .94 .75 .82 .75 .57 L .75 .05 Z M .06 .50 L .75 .50 / an old letter: a tall arch with a bar at its middle and its foot
AAF2 / G W 0.7 M .04 .71 C .09 .82 .16 .85 .25 .85 C .39 .85 .46 .78 .46 .69 C .46 .50 .06 .46 .06 .21 C .06 .11 .16 .05 .27 .05 C .37 .05 .44 .09 .52 .20 M .04 1.23 C .12 1.07 .43 1.07 .52 1.23 D .28 1.40 / the sign that opens a text: like the digit 3 turned round, under a small bowl with a dot
AAF0 / G M .06 1.05 L .06 .00 / the comma: a tall stem
AAF1 / G W 0.6 M .04 .69 C .23 .46 .62 .46 .82 .69 M .04 .16 C .23 .39 .62 .39 .82 .16 / the question mark: two shallow bows, one above the other, back to back
AAF3 / G M .04 .04 C .36 .36 .67 .50 .67 .75 C .67 .87 .59 .94 .43 .94 C .28 .94 .18 .87 .18 .75 C .18 .50 .50 .36 .83 .04 / the sign for a repeated word: a loop on two crossing legs
AAF4 / G M .00 .94 C .20 .94 .28 .85 .28 .71 C .28 .57 .18 .50 .05 .39 L .41 .04 / the sign for a repeated word: a small bow with a leg to the right
ABE3 / G O .22 .82 .16 .16 M .38 .82 C .38 1.01 .26 1.14 .05 1.23 / the vowel o: a small ring with a stroke that rises to the left, after the letter
ABE4 / G M .14 .03 L .14 1.01 C .14 1.17 .19 1.24 .29 1.24 C .40 1.24 .45 1.17 .45 1.09 C .45 .98 .35 .94 .02 .94 / the vowel i: a tall stem with a loop at its top, after the letter
ABE6 / G O .22 .82 .16 .16 / the vowel aa: a small ring, after the letter
ABE7 / G W .6 M .06 1.28 C .06 1.04 .16 .95 .35 .95 C .53 .95 .58 1.04 .56 1.14 C .51 1.28 .30 1.22 .32 1.06 L .32 .90 C .32 .82 .26 .78 .13 .80 / the vowel ou: a small curl with a hook, after the letter
ABEC / G D .11 .19 / the sign for a heavy tone: a dot after the letter
AAEB / G M .50 .94 L .21 .94 C .10 .94 .06 1.01 .06 1.10 C .06 1.20 .11 1.24 .19 1.24 C .29 1.24 .34 1.18 .34 1.04 L .34 .03 / the vowel ii: a tall stem with a loop at its top, before the letter
AAEE / G M .34 .03 L .34 1.04 C .34 1.18 .29 1.24 .19 1.24 C .10 1.24 .06 1.18 .06 1.09 C .06 .98 .11 .94 .21 .94 L .34 .94 M .34 .72 L .50 .72 / the vowel au: a tall stem with a loop at its top and a tick at its right, before the letter
AAEF / G M .16 .03 L .16 1.04 C .16 1.18 .21 1.24 .30 1.24 C .40 1.24 .44 1.18 .44 1.09 C .44 .98 .38 .94 .29 .94 L .16 .94 M .16 .72 L .02 .72 / the vowel aau: a tall stem with a loop at its top and a tick at its left, after the letter
AAF5 / G O .22 .82 .16 .16 M .22 .66 L .22 .03 / the sign for a final h: a ring on a stem, after the letter
""")
MARKS_ = {
    0xABE5: ("top", "M -.26 .42 L .2 .06", "the vowel e: a falling stroke above"),
    0xABE8: ("bot", "W .6 M -.25 -.33 L -.25 -.2 C -.25 0 0 0 0 -.2 C 0 0 .25 0 .25 -.2 L .25 -.33 M 0 -.33 L 0 -.2", "the vowel u: a small arch below with a stem in its middle"),
    0xABE9: ("top", "W .7 M -.3 .58 C -.3 .3 -.18 .2 0 .2 C .2 .2 .26 .3 .24 .4 C .18 .56 -.04 .5 -.02 .34 L -.02 .05", "the vowel ei: a small curl above on a short stem"),
    0xABEA: ("top", "O -.02 .36 .15 .15 M .13 .36 C .13 .2 .06 .1 -.08 .04", "the nasal sign: a small ring above with a tail"),
    0xABED: ("bot", "M -.4 -.1 L .4 -.1", "the sign that ends a syllable: a bar below"),
    0xAAEC: ("bot", "W .6 M -.25 -.05 L -.25 -.18 C -.25 -.38 0 -.38 0 -.18 C 0 -.38 .25 -.38 .25 -.18 L .25 -.05 M 0 -.05 L 0 -.18", "the vowel uu: a small bowl below with a stem in its middle"),
    0xAAED: ("top", "O 0 .18 .15 .15 M .15 .18 C .16 .32 .08 .44 -.06 .5", "the vowel aai: a small ring above with a stroke that rises to the left"),
    0xAAF6: ("bot", "M -.16 -.22 L .16 -.22 M 0 -.06 L 0 -.38", "the sign that joins two consonants: a plus below"),
}
ABOUT = "Most Meetei Mayek letters hang from a short bar and are as tall as capitals. Many are named after parts of the body. Vowel signs stand above, below or beside the letter."
alphabet(globals(), FORMS, words=NOTES, bold=0.78, high=0.92, depth=0.35, marks=MARKS_, pairs=lambda a, b: False)
METRICS = (1210, -410)
_l = [chr(u) for u in FORMS]
_words = " ".join("".join(_l[(i * a + b) % len(_l)] for a, b in ((1, 0), (7, 3), (5, 1), (3, 2))[:2 + i % 3]) for i in range(len(_l)))
_m = [chr(u) for u in MARKS_]; _words += " " + " ".join(l + m for l in _l[:46] if l != "᜕" for m in _m)
QA = dict(pad=48,
    code="Mtei", ocr=None, letters=[c for c in _l if c not in "ꥒᨙᨚ᜕᜴ߺᮂᮡᮦᮧ᮪ᤣᤤᤥᤦᤩᤫᤰᤱᤳᤴᤵᤶᤷᤸꯣꯤꯦꯧ꯬ꫫꫮꫯꫵ"], words=_words, ref="ꯀ", marks=_m, joined=False,
    trusted=["npm/noto-sans-meetei-mayek", "noto/NotoSansMeeteiMayek-Regular.ttf"], pointed=_words, room=(-700, 1630))
ACCEPTED = {"a sharp corner in bold, drawn like the corners of Arbux Sans's Z, N and M": "ꯂꯇꯓꯖ꯶ꫠ", "where two strokes meet": "ꯄꯆꯈꯋꯏꯐꯕꯗꯞꯢꫩ"}      # looked at zoomed in (qa_zoom.py)
