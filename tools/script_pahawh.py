"""Arbux Pahawh Hmong: original drawings for the Hmong languages, in the script Shong Lue Yang made in 1959. A preview until native readers approve it.

Plain stems, bars and arches with small rings. Drawn with tools/alphabet.py. What every character must look like: docs/scripts/pahawh.txt.
"""
from alphabet import alphabet, table

FORMS, NOTES = table("""
16B00 / G M .07 1.00 L .46 .02 L .74 .67 C .78 .79 .74 .94 .57 .94 C .46 .94 .40 .90 .40 .83 C .40 .76 .45 .73 .51 .73 C .58 .73 .62 .78 .62 .84 C .62 .89 .59 .93 .54 .94 / like Latin V whose right arm ends in a small ring
16B01 / G M .02 .95 L .67 .95 L .67 .28 C .67 .12 .58 .05 .49 .05 L .25 .05 C .14 .05 .06 .13 .06 .28 C .06 .45 .14 .53 .28 .53 L .67 .53 / a square ring at the foot of a stem, under a bar to the left
16B02 / G M .05 .00 L .36 .98 L .56 .28 C .58 .15 .65 .05 .72 .05 C .80 .05 .84 .10 .84 .16 C .84 .22 .79 .27 .73 .27 C .67 .27 .62 .24 .59 .19 / like Latin A without its bar, its right leg ending in a small ring
16B03 / G M .29 1.00 L .29 .27 C .29 .13 .23 .05 .15 .05 C .09 .05 .06 .10 .06 .16 C .06 .22 .09 .27 .14 .33 L .69 .98 M .69 1.00 L .69 .27 C .69 .13 .74 .05 .83 .05 C .91 .05 .95 .10 .95 .16 C .95 .22 .90 .27 .84 .27 C .78 .27 .74 .25 .71 .21 / like Latin N with a loop at its left foot and a small ring at its right foot
16B04 / G M .06 .00 L .06 .69 C .06 .87 .17 .95 .37 .95 C .57 .95 .68 .87 .68 .69 L .68 .25 C .68 .12 .63 .05 .54 .05 C .46 .05 .42 .10 .42 .16 C .42 .22 .47 .27 .53 .27 C .59 .27 .64 .25 .67 .21 / a round arch whose right leg ends in a small ring
16B05 / G W 0.6 M .81 .95 C .60 .81 .47 .65 .47 .35 C .47 .15 .51 .05 .59 .05 C .68 .05 .71 .13 .71 .27 L .71 .69 C .71 .87 .58 .95 .38 .95 C .17 .95 .06 .87 .06 .69 L .06 .25 C .06 .12 .11 .05 .20 .05 C .28 .05 .32 .10 .32 .16 C .32 .22 .27 .27 .21 .27 C .15 .27 .10 .25 .07 .21 / a round arch with a small ring at its left foot and a tall loop at its right
16B06 / G M .06 1.00 L .06 .27 C .06 .13 .14 .05 .25 .05 C .38 .05 .45 .13 .45 .27 L .45 .95 L .77 .95 L .77 .00 / like Latin U whose right side runs over a bar into a stem
16B07 / G M .06 .00 L .06 .69 C .06 .88 .14 .95 .28 .95 C .42 .95 .54 .87 .60 .76 M .62 1.00 L .62 .00 / like Latin n with its arch at the left
16B08 / G M .68 1.00 L .68 .35 C .68 .15 .57 .05 .37 .05 C .17 .05 .06 .15 .06 .35 L .06 .81 C .06 .90 .12 .95 .20 .95 C .28 .95 .32 .91 .32 .85 C .32 .78 .27 .73 .20 .73 C .14 .73 .09 .76 .07 .81 / like Latin U with a small ring at its upper left
16B09 / G M .06 1.00 L .06 .00 M .06 .54 L .67 .54 M .67 1.00 L .67 .25 C .67 .12 .62 .05 .53 .05 C .45 .05 .42 .10 .42 .16 C .42 .22 .46 .27 .52 .27 C .58 .27 .63 .25 .66 .21 / like Latin H whose right foot ends in a small ring
16B0A / G M .06 1.00 L .12 .00 M .69 1.00 L .64 .00 M .12 .12 C .12 .30 .23 .38 .38 .38 C .52 .38 .63 .30 .64 .12 / like Latin H with a round arch for its bar
16B0B / G W .45 M .06 1.00 L .06 .31 C .06 .14 .14 .05 .27 .05 C .40 .05 .47 .14 .47 .31 L .47 .79 C .47 .90 .42 .95 .36 .95 C .30 .95 .265 .91 .265 .85 C .265 .79 .30 .75 .36 .75 C .48 .75 .58 .95 .72 .95 C .82 .95 .85 .87 .85 .73 L .85 .00 / like Latin U with a small ring at the top, then an arch
16B0C / G M .06 1.00 L .06 .31 C .06 .13 .12 .05 .26 .05 L .51 .05 C .63 .05 .69 .13 .69 .31 L .69 1.00 M .06 .54 L .38 .54 / like Latin U with a short bar at its left side
16B0D / G M .42 .52 L .42 .28 C .42 .13 .35 .05 .24 .05 C .12 .05 .06 .13 .06 .31 L .06 .81 C .06 .90 .12 .95 .20 .95 C .28 .95 .32 .91 .32 .85 C .32 .78 .27 .73 .20 .73 C .14 .73 .09 .76 .07 .81 M .42 .28 C .42 .13 .48 .05 .59 .05 C .71 .05 .77 .13 .77 .31 L .77 1.00 / like Latin W with a small ring at its upper left
16B0E / G M .00 .95 L .69 .95 M .06 .95 L .06 .00 M .52 .95 L .52 .25 C .52 .12 .57 .05 .65 .05 C .73 .05 .77 .10 .77 .16 C .77 .22 .72 .27 .66 .27 C .60 .27 .55 .25 .52 .21 / two stems under a bar, the right one ending in a small ring
16B0F / G M .06 1.00 L .06 .31 C .06 .13 .12 .05 .24 .05 C .35 .05 .42 .13 .42 .28 L .42 .52 M .42 .28 C .42 .13 .48 .05 .59 .05 C .71 .05 .77 .13 .77 .31 L .77 .79 C .77 .90 .71 .95 .62 .95 C .55 .95 .51 .91 .51 .85 C .51 .78 .55 .73 .62 .73 C .68 .73 .73 .76 .76 .81 / like Latin W with a small ring at its upper right
16B10 / G M .06 .00 L .06 .95 L .38 .95 L .38 .31 C .38 .13 .45 .05 .58 .05 C .71 .05 .77 .13 .77 .31 L .77 1.00 / a stem and a bar that runs down into a letter like Latin U
16B11 / G M .06 1.00 L .06 .31 C .06 .13 .12 .05 .24 .05 C .35 .05 .42 .13 .42 .28 L .42 1.00 M .42 .28 C .42 .13 .48 .05 .59 .05 C .70 .05 .76 .13 .76 .31 L .76 1.00 / like Latin W with three upright stems
16B12 / G M .36 .95 L .36 .27 C .36 .13 .31 .05 .21 .05 C .11 .05 .06 .13 .06 .27 L .06 .72 C .06 .88 .12 .95 .28 .95 L .54 .95 C .69 .95 .76 .87 .76 .72 L .76 .00 / a tall ring under a bar that ends in a stem at the right
16B13 / G W 0.8 M .06 1.00 L .06 .31 C .06 .13 .14 .05 .27 .05 C .40 .05 .47 .13 .47 .31 L .47 .79 C .47 .90 .42 .96 .35 .96 C .28 .96 .24 .91 .24 .85 C .24 .73 .46 .68 .80 .77 M .85 1.00 L .85 .00 / like Latin U with a loop at its upper right that runs into a stem
16B14 / G M .06 1.00 L .06 .00 M .08 .02 C .14 .15 .23 .15 .31 .12 C .42 .07 .48 .05 .54 .05 C .66 .05 .72 .15 .72 .31 L .72 1.00 / like Latin U with a wavy foot
16B15 / G M .72 .00 L .40 .98 L .09 .33 C .03 .19 .08 .05 .18 .05 C .26 .05 .30 .10 .30 .16 C .30 .22 .25 .27 .19 .27 C .15 .27 .11 .25 .08 .22 / like Latin A without its bar, its left leg ending in a small ring
16B16 / G M .06 .68 C .06 .87 .12 .95 .26 .95 L .48 .95 C .62 .95 .67 .87 .67 .72 L .67 .28 C .67 .12 .60 .05 .48 .05 L .25 .05 C .12 .05 .06 .13 .06 .28 C .06 .45 .12 .53 .25 .53 L .48 .53 C .57 .53 .63 .50 .67 .44 b 0+1 / like the digit 8 with square shoulders, open at the left
16B17 / G M .06 1.00 L .06 .31 C .06 .13 .14 .05 .26 .05 C .38 .05 .45 .13 .45 .31 L .45 .79 C .45 .90 .51 .95 .59 .95 C .67 .95 .71 .91 .71 .85 C .71 .78 .66 .73 .59 .73 C .53 .73 .48 .76 .46 .81 / like Latin U with a small ring at its upper right
16B18 / G M .00 .95 L .71 .95 M .23 .95 L .23 .31 C .23 .13 .31 .05 .42 .05 C .55 .05 .62 .12 .62 .25 / a stem under a bar, its foot curving up to the right
16B19 / G M .07 .85 L .75 .85 M .75 1.00 L .75 .00 M .34 .85 L .34 .25 C .34 .12 .28 .05 .20 .05 C .11 .05 .06 .12 .06 .25 / two stems joined by a bar at the top, the left one hooked to the left
16B1A / G M .06 1.00 L .06 .00 M .35 .68 C .35 .87 .42 .95 .55 .95 L .77 .95 C .91 .95 .96 .87 .96 .72 L .96 .28 C .96 .12 .89 .05 .77 .05 L .54 .05 C .42 .05 .35 .13 .35 .28 C .35 .45 .42 .53 .54 .53 L .77 .53 C .86 .53 .92 .50 .96 .44 b 0+1 / a stem beside a letter like the digit 8, open at the left
16B1B / G M .06 1.00 L .06 .00 M .34 1.00 L .34 .31 C .34 .13 .42 .05 .54 .05 C .66 .05 .73 .13 .73 .31 L .73 .79 C .73 .90 .78 .95 .87 .95 C .95 .95 .98 .91 .98 .85 C .98 .78 .94 .73 .87 .73 C .81 .73 .76 .76 .74 .81 / a stem beside a letter like Latin U with a small ring
16B1C / G M .68 .72 L .38 .72 M .54 .72 C .54 .87 .49 .95 .35 .95 L .26 .95 C .12 .95 .06 .87 .06 .72 L .06 .28 C .06 .12 .12 .05 .26 .05 L .35 .05 C .49 .05 .54 .13 .54 .30 / like Latin C with a bar across its upper end
16B1D / G M .06 1.00 L .06 .00 M .63 1.00 L .07 .25 M .34 .58 L .66 .00 / like Latin K
16B1E / G M .06 1.00 L .06 .05 L .38 .05 L .38 .69 C .38 .87 .45 .95 .58 .95 C .71 .95 .77 .87 .77 .69 L .77 .00 / a stem and a bar at the foot that runs up into an arch
16B1F / G M .06 .00 L .06 .95 L .62 .95 M .45 .95 L .45 .00 O .75 .83 .12 .11 / two stems under a bar that ends in a small ring
16B20 / G M .06 1.00 L .06 .31 C .06 .13 .14 .05 .28 .05 C .42 .05 .49 .13 .49 .31 L .49 .95 L .83 .95 M .49 .65 L .83 .65 / like Latin U whose right side has two bars like Latin F
16B21 / G M .06 1.00 L .06 .33 C .06 .15 .17 .05 .35 .05 C .55 .05 .65 .15 .65 .33 L .65 1.00 M .06 .57 L .65 .57 / like Latin U with a bar across it
16B22 / G M .06 1.00 L .06 .00 M .07 .67 C .14 .84 .28 .95 .42 .95 C .55 .95 .62 .87 .62 .69 L .62 .00 / like Latin n
16B23 / G M .65 .95 L .06 .95 L .06 .05 L .65 .05 M .06 .52 L .65 .52 / like Latin E
16B24 / G M .06 1.00 L .06 .31 C .06 .13 .12 .05 .24 .05 C .35 .05 .42 .13 .42 .28 L .42 1.00 M .42 .28 C .42 .13 .48 .05 .59 .05 C .71 .05 .76 .13 .76 .31 L .76 .79 C .76 .90 .82 .95 .90 .95 C .98 .95 1.02 .91 1.02 .85 C 1.02 .78 .97 .73 .90 .73 C .84 .73 .79 .76 .77 .81 / like Latin W with a small ring at its upper right
16B25 / G M .06 1.00 L .06 .31 L .76 .31 M .61 1.00 L .61 .00 / like the digit 4 with an open top
16B26 / G M .06 .00 L .06 .69 C .06 .87 .12 .95 .25 .95 C .34 .95 .42 .87 .52 .79 M .52 .00 L .52 .79 C .52 .90 .57 .95 .65 .95 C .72 .95 .75 .91 .75 .85 C .75 .79 .71 .75 .65 .75 C .58 .75 .55 .78 .52 .81 / like Latin n with a small ring at its upper right
16B27 / G M .06 .76 C .06 .88 .12 .95 .24 .95 C .37 .95 .42 .87 .42 .72 L .42 .28 C .42 .13 .37 .05 .24 .05 C .12 .05 .06 .12 .06 .24 M .42 .51 L .87 .51 M .87 1.00 L .87 .00 / like the digit 3 without its middle, joined by a bar to a stem
16B28 / G M .06 .68 C .06 .87 .12 .95 .26 .95 L .48 .95 C .62 .95 .68 .87 .68 .72 L .68 .00 M .68 .42 L .08 .42 L .08 .00 / like Latin h turned round under a square arch that is open at the left
16B29 / G M .31 1.00 L .31 .25 C .31 .12 .26 .05 .18 .05 C .11 .05 .06 .10 .06 .16 C .06 .22 .11 .27 .17 .27 C .23 .27 .28 .25 .30 .21 M .71 1.00 L .71 .25 C .71 .12 .76 .05 .85 .05 C .92 .05 .96 .10 .96 .16 C .96 .22 .92 .27 .85 .27 C .79 .27 .75 .25 .72 .21 M .31 .54 L .71 .54 / like Latin H with a small ring at each foot
16B2A / G M .06 .00 L .06 .69 C .06 .87 .12 .95 .23 .95 C .35 .95 .42 .87 .42 .72 L .42 .00 M .42 .72 C .42 .87 .48 .95 .59 .95 C .71 .95 .76 .87 .76 .69 L .76 .00 / like Latin m on capital height
16B2B / G M .06 .00 L .06 .99 L .35 .41 L .65 .99 L .65 .00 / like Latin M
16B2C / G M .06 1.00 L .06 .31 C .06 .13 .14 .05 .28 .05 C .43 .05 .49 .13 .49 .31 L .49 .95 L .83 .95 / like Latin U with a bar at its upper right
16B2D / G M .62 .95 L .06 .95 L .06 .31 C .06 .13 .14 .05 .28 .05 C .43 .05 .50 .13 .50 .31 L .50 .42 / a bar over a letter like Latin U with a short right side
16B2E / G M .06 .00 L .40 .99 L .75 .00 M .15 .18 L .66 .18 / like Latin A with a low bar
16B2F / G M .06 1.00 L .41 .01 L .75 1.00 M .17 .70 L .65 .70 / like Latin A turned upside down
16B37 / G M .00 .32 L .18 .32 C .31 .32 .35 .38 .35 .48 L .35 1.00 M .75 1.00 L .75 .48 C .75 .38 .80 .32 .92 .32 L 1.11 .32 M .35 .73 C .35 .62 .43 .58 .55 .58 C .68 .58 .75 .62 .75 .73 D .55 .09 1.1 / two stems that bend outwards at the foot, joined by a cup, with a dot below
16B38 / G M .00 .95 L .68 .95 M .35 .95 L .35 .24 e 0+1 M .06 .68 L .06 .35 C .06 .15 .15 .05 .35 .05 C .54 .05 .62 .15 .62 .35 L .62 .68 / like Latin T standing in a letter like Latin U
16B39 / G M .00 .42 L .09 .42 C .22 .42 .28 .35 .28 .24 C .28 .12 .22 .05 .09 .05 L .00 .05 M .02 .27 L .37 .02 b 0+2 / like a small Latin D without its stem, crossed by a slanting stroke
16B3A / G M .10 .00 L .34 .70 C .37 .87 .34 .95 .25 .95 C .17 .95 .14 .91 .14 .84 C .14 .65 .65 .53 .65 .25 C .65 .12 .58 .05 .48 .05 C .26 .05 .23 .35 .06 .63 e 0+2 / a loop at the top that crosses into a big loop at the right, with an X at the left
16B3B / G W .45 M .40 .42 C .22 .42 .06 .48 .06 .62 C .06 .73 .22 .79 .39 .79 C .57 .79 .73 .73 .73 .62 C .73 .48 .57 .42 .40 .42 C .57 .42 .73 .35 .73 .22 C .73 .12 .57 .05 .39 .05 C .22 .05 .06 .12 .06 .22 C .06 .35 .22 .42 .40 .42 D .39 .605 .8-6 D .39 .235 .8-6 / like the digit 8 with a dot in each ring
16B3C / G M .62 .85 L .62 .00 M .62 .66 L .34 .66 C .15 .66 .06 .56 .06 .42 C .06 .27 .15 .18 .34 .18 L .62 .18 M .06 .42 L .62 .42 / like Latin E with a round back, turned round against a stem
16B3D / G M .00 .79 L .46 .79 L .46 .00 D .22 .40 D .70 .40 / like the digit 7 with a dot at each side
16B3E / G M .66 .79 L .31 .79 C .14 .79 .06 .70 .06 .56 C .06 .41 .14 .32 .31 .32 L .61 .32 L .61 .00 / like Latin C with a stem down at its right
16B3F / G M .34 .85 L .34 .05 L .81 .05 D .10 .45 D .58 .45 / like Latin L with a dot at each side
16B40 / G D .10 .76 D .10 .25 D .52 .51 / three dots: two at the left and one at the right
16B41 / G M .28 .00 L .28 .98 L .05 .72 / like the digit 1
16B42 / G M .00 .95 L .34 .95 L .34 .00 M .00 .57 L .66 .57 L .66 -.08 / two letters like the digit 7, one inside the other
16B43 / G M .06 .42 C .06 .15 .15 .05 .29 .05 C .45 .05 .49 .15 .49 .35 L .49 1.00 M .28 .72 L .28 .45 C .28 .30 .35 .24 .49 .24 C .63 .24 .71 .32 .71 .48 e 0+1 M .49 .67 L .80 .67 / a stem hooked to the left, crossed by a cup, with a bar at the right
16B44 / G M .00 .95 L .88 .95 M .44 .95 L .44 .00 D .20 .55 D .68 .55 / like Latin T with a dot at each side
16B45 / G W .7 M .28 .76 C .28 .90 .32 .95 .40 .95 C .49 .95 .53 .90 .53 .79 C .53 .62 .49 .58 .37 .58 L .26 .58 C .11 .58 .06 .64 .06 .78 L .06 .96 C .06 1.10 .12 1.15 .25 1.15 L .55 1.15 C .69 1.15 .75 1.08 .75 .96 L .75 .59 C .75 .45 .69 .39 .57 .39 C .40 .39 .32 .35 .32 .22 L .32 -.24 M .05 .10 L .32 -.24 L .59 .10 / a square spiral on an arrow that points down
16B50 / G M .06 1.00 L .06 .00 / the digit 0: a plain stem
16B51 / G M .06 1.00 L .06 .58 C .06 .41 .12 .34 .25 .34 C .42 .34 .54 .47 .62 .61 M .62 1.00 L .62 .00 / the digit 1: like the Cyrillic letter che
16B52 / G M .06 .73 C .06 .88 .12 .95 .26 .95 L .49 .95 C .63 .95 .68 .90 .68 .79 C .68 .64 .63 .60 .49 .60 L .34 .60 C .26 .60 .22 .57 .22 .51 C .22 .44 .26 .41 .34 .41 L .49 .41 C .63 .41 .68 .36 .68 .22 C .68 .10 .63 .05 .49 .05 L .26 .05 C .12 .05 .06 .12 .06 .27 / the digit 2: a square letter like the digit 3 with a waist
16B53 / G M .06 .00 L .06 .69 C .06 .87 .11 .95 .20 .95 C .31 .95 .35 .87 .34 .72 L .31 .11 L .58 .11 L .55 .72 C .55 .87 .58 .95 .68 .95 C .78 .95 .83 .87 .83 .69 L .83 .00 / the digit 3: two arches joined at the foot
16B54 / G M .00 .95 L .62 .95 L .62 .28 C .62 .12 .55 .05 .43 .05 L .25 .05 C .12 .05 .07 .12 .07 .28 C .07 .48 .14 .55 .29 .55 L .82 .55 / the digit 4: a square ring on a stem, with a bar at the top left and one at the right
16B55 / G M .06 .73 C .06 .88 .12 .95 .26 .95 L .49 .95 C .63 .95 .68 .88 .68 .75 C .68 .59 .62 .52 .49 .52 L .37 .52 M .37 .66 L .37 .35 M .49 .52 C .62 .52 .68 .42 .68 .27 C .68 .12 .63 .05 .49 .05 L .26 .05 C .12 .05 .06 .12 .06 .27 / the digit 5: like the digit 3 with a short stem in its middle
16B56 / G M .60 1.04 L .60 .68 M .60 .78 C .57 .88 .49 .95 .38 .95 L .26 .95 C .12 .95 .06 .87 .06 .72 L .06 .28 C .06 .12 .12 .05 .26 .05 L .40 .05 C .54 .05 .60 .13 .60 .30 / the digit 6: like Latin C with a stem at its upper end
16B57 / G M .06 1.00 L .06 .00 M .06 .50 L .17 .50 C .35 .50 .60 .62 .60 .82 C .60 .92 .55 .95 .48 .95 C .41 .95 .36 .91 .36 .85 C .36 .78 .41 .73 .56 .73 M .20 .50 C .26 .50 .29 .45 .34 .39 L .70 .00 / the digit 7: like Latin K whose upper arm ends in a small ring
16B58 / G M .06 1.00 L .06 .00 M .61 1.00 L .28 .62 C .22 .55 .17 .51 .06 .51 M .12 .51 C .38 .48 .62 .38 .62 .18 C .62 .10 .57 .05 .50 .05 C .42 .05 .38 .10 .38 .16 C .38 .22 .42 .27 .57 .27 / the digit 8: like Latin K whose lower leg ends in a small ring
16B59 / G M .06 1.00 L .06 .00 M .68 1.00 L .34 .62 C .28 .55 .23 .51 .12 .51 L .06 .51 M .17 .51 C .25 .51 .28 .47 .34 .39 L .69 .00 / the digit 9: like Latin K
16B5B / G W .8 M .06 1.00 L .06 .31 C .06 .13 .12 .05 .22 .05 C .32 .05 .35 .13 .35 .31 L .35 .65 C .35 .79 .39 .86 .46 .86 C .54 .86 .58 .79 .58 .65 L .58 .31 C .58 .13 .62 .05 .72 .05 C .82 .05 .87 .13 .87 .31 L .87 1.00 M .35 .54 L .58 .54 / the sign for tens: two cups with a narrow arch and a bar between them
16B5C / G M .29 1.00 L .29 .31 C .29 .13 .25 .05 .15 .05 C .09 .05 .05 .10 .05 .18 C .05 .45 .94 .61 .94 .85 C .94 .92 .91 .95 .85 .95 C .75 .95 .71 .90 .71 .79 L .71 .00 / the sign for hundreds: two stems joined by a slanting stroke with a loop at each end
16B5D / G M .06 .70 C .06 .87 .11 .95 .20 .95 C .29 .95 .33 .87 .33 .72 L .33 .28 C .33 .13 .29 .05 .20 .05 C .11 .05 .06 .13 .06 .30 M .87 .70 C .87 .87 .82 .95 .73 .95 C .63 .95 .59 .87 .59 .72 L .59 .28 C .59 .13 .63 .05 .73 .05 C .82 .05 .87 .13 .87 .30 M .33 .51 L .59 .51 / the sign for ten thousands: two tall brackets back to back, joined by a bar
16B5E / G M .06 .70 C .06 .87 .11 .95 .20 .95 C .29 .95 .33 .87 .33 .72 L .33 .28 C .33 .13 .29 .05 .20 .05 C .11 .05 .06 .13 .06 .30 M .33 .30 L .59 .30 C .59 .13 .63 .05 .72 .05 C .82 .05 .86 .13 .86 .30 L .86 1.00 / the sign for millions: a bracket joined to a hooked stem by a low bar
16B5F / G M .23 .80 L .50 .02 L .77 .80 M .04 .65 L .38 .97 e 0+3 M .60 .97 L .95 .65 / the sign for hundred millions: like Latin V with a slanting bar across each arm
16B60 / G W 0.6 M .61 1.00 L .61 .00 M .61 .95 L .06 .09 M .06 .00 L .06 .81 C .06 .90 .12 .95 .20 .95 C .28 .95 .32 .91 .32 .85 C .32 .78 .27 .73 .20 .73 C .14 .73 .09 .76 .07 .81 / the sign for ten thousand millions: like Latin N turned round, with a small ring at its upper left
16B61 / G W .7 M .06 1.00 L .06 .00 M .29 1.00 L .29 .00 M .51 .00 L .51 .95 L .78 .95 M .51 .55 L .78 .55 / the sign for million millions: two stems and a letter like Latin F
16B63 / G M .72 .65 L .72 .73 C .72 .88 .65 .95 .52 .95 C .38 .95 .32 .87 .32 .69 L .32 .05 M .03 .05 L .78 .05 M .04 .96 L .32 .71 / a hooked stem on a foot bar, with a slanting stroke at the upper left
16B64 / G M .50 .95 L .06 .95 L .06 .62 M .06 .68 C .12 .69 .17 .70 .25 .70 C .46 .70 .57 .62 .57 .48 C .57 .35 .46 .26 .25 .26 C .17 .26 .12 .27 .06 .28 M .06 .34 L .06 .00 / like the digit 5 on a short stem
16B65 / G W .8 M .05 .84 L .25 .02 L .48 .84 M .26 .84 L .49 .02 L .68 .84 D .37 1.06 1.1 / two crossing letters like Latin V, with a dot above
16B66 / G M .00 .95 L .79 .95 M .40 .95 L .40 .71 M .08 .00 L .08 .41 C .08 .62 .18 .71 .40 .71 C .62 .71 .72 .62 .72 .41 L .72 .00 / an arch on a short stem under a bar
16B67 / G M .06 1.00 L .06 .00 M .06 .51 L .40 .51 O .60 .50 .20 .45 / like the Cyrillic letter yu
16B68 / G M .00 .95 L .72 .95 M .00 .05 L .72 .05 M .36 .95 L .36 .05 M .36 .90 L .64 .62 / like Latin I with bars, with a slanting stroke at the upper right
16B69 / G M .36 .95 L .36 .05 M .00 .05 L .72 .05 M .05 .65 L .36 .95 L .68 .65 / an arrow that points up, on a foot bar
16B6A / G M .00 .95 L .72 .95 M .36 .95 L .36 .05 M .05 .35 L .36 .05 L .68 .35 D .36 1.19 1.1 / an arrow that points down from a bar, with a dot above
16B6B / G M .00 .95 L .72 .95 M .36 .95 L .36 .00 D .36 1.19 1.1 / like Latin T with a dot above
16B6C / G M .00 .05 L .72 .05 M .36 1.00 L .36 .05 D .36 -.19 1.1 / like Latin T turned upside down, with a dot below
16B6D / G M .06 1.00 L .06 .05 L .65 .70 M .65 .00 L .65 .97 L .45 .78 / a stem with a rising stroke, then a letter like the digit 1
16B6E / G M .06 1.00 L .06 .05 L .65 .70 M .95 .05 L .65 .05 L .65 .97 L .45 .78 / a stem with a rising stroke, then a letter like the digit 1 with a foot to the right
16B6F / G M .06 1.00 L .06 .05 L .72 .05 / like Latin L
16B70 / G M .06 .84 L .06 .00 M .06 .42 L .76 .42 / a stem with a bar at its right, like Latin T lying down
16B71 / G M .69 .84 L .69 .00 M .69 .42 L .00 .42 / a stem with a bar at its left, like Latin T lying down
16B72 / G W 0.8 M .06 .84 L .06 .00 M .24 .66 L .89 .66 M .24 .18 L .89 .18 / a stem and two bars, like an equals sign beside it
16B73 / G W .7 M .06 1.00 L .06 .52 L .75 .52 L .75 .00 M .40 .00 L .40 .95 L .75 .95 L .75 .71 / a stem with hooked bars at both sides
16B74 / G M .06 1.00 L .06 .05 L .60 .55 e 0+1 M .78 .70 C .78 .87 .72 .95 .60 .95 C .46 .95 .40 .87 .40 .69 L .40 .31 C .40 .13 .46 .05 .60 .05 C .72 .05 .78 .13 .78 .30 / a stem with a rising stroke that crosses a letter like Latin C
16B75 / G M .06 .70 C .06 .87 .12 .95 .25 .95 C .38 .95 .45 .87 .45 .72 L .45 .28 C .45 .13 .38 .05 .25 .05 C .12 .05 .06 .13 .06 .30 b 0+1 M .12 .52 L .79 .52 L .79 .00 / a tall bracket crossed by a bar that turns down at the right
16B76 / G M .06 1.00 L .06 .00 M .06 .54 L .47 .54 M .87 .70 C .87 .87 .80 .95 .68 .95 C .54 .95 .47 .87 .47 .69 L .47 .25 C .47 .12 .52 .05 .60 .05 C .68 .05 .72 .10 .72 .16 C .72 .22 .68 .27 .62 .27 C .55 .27 .51 .25 .48 .21 / like Latin H whose right side is hooked at the top and ends in a small ring
16B77 / G M .00 .95 C .14 .95 .20 .87 .20 .72 L .20 .48 C .20 .33 .14 .25 .00 .25 M .85 .95 C .72 .95 .65 .87 .65 .72 L .65 .48 C .65 .33 .72 .25 .85 .25 M .20 .59 L .65 .59 M .42 .59 L .42 .00 / two brackets back to back, joined by a bar with a stem below
16B7D / G M .05 .00 L .05 .94 L .30 .94 M .55 .94 L .80 .94 L .80 .00 M .25 .52 L .25 .47 C .25 .34 .31 .28 .42 .28 C .54 .28 .59 .34 .59 .47 L .59 .52 M .22 1.16 L .62 1.16 / two square brackets with a cup between them, and a bar above
16B7E / G M .72 .95 L .06 .95 L .06 .00 M .46 .95 L .46 .00 M .06 .66 L .46 .66 M .06 .38 L .86 .38 L .86 .00 / a ladder of two stems and three bars, with a bent foot at the right
16B7F / G M .42 1.00 L .42 .00 M .73 1.00 L .73 .00 M .04 .96 L .42 .61 M .04 .04 L .42 .39 M 1.12 .96 L .73 .61 M 1.12 .04 L .73 .39 / like two letters K back to back
16B80 / G W .6 M .06 1.00 L .06 .05 L .64 .05 M .29 .95 L .88 .95 L .88 .00 M .68 .75 L .45 .75 C .35 .75 .32 .72 .32 .65 C .32 .58 .35 .54 .45 .54 L .68 .54 M .45 .54 C .35 .54 .32 .50 .32 .43 C .32 .36 .35 .32 .45 .32 L .68 .32 / two square brackets that hold a small letter like Latin E with a round back
16B81 / G W .6 M .02 .65 L .35 .95 L .69 .65 M .02 .34 L .66 .93 M .05 .93 L .69 .34 M .02 .03 L .35 .34 L .69 .03 M .18 .49 L .35 .34 L .52 .49 / a tower of crossing slanting strokes with a pointed top
16B82 / G M .05 .00 L .05 .94 L .30 .94 M .55 .94 L .80 .94 L .80 .00 M .25 .52 L .25 .47 C .25 .34 .31 .28 .42 .28 C .54 .28 .59 .34 .59 .47 L .59 .52 M .31 1.18 L .31 .95 M .55 1.18 L .55 .95 / two square brackets with a cup between them, and two short stems above
16B83 / G M .05 .75 C .05 .88 .12 .95 .25 .95 L .68 .95 C .80 .95 .86 .88 .86 .75 M .05 .05 L .29 .05 L .29 .78 e 0+1 M .62 .78 L .62 .05 L .87 .05 b 0+1 / two stems with feet that point outwards, under a round roof
16B84 / G W .8 M .06 1.00 L .06 .52 L .82 .52 L .82 .00 M .33 1.00 L .33 .00 M .55 1.00 L .55 .00 / two tall stems crossed by a bar that turns up at the left and down at the right
16B85 / G W .5 M .05 .75 C .05 .88 .12 .95 .25 .95 L .78 .95 C .91 .95 .98 .88 .98 .75 M .18 .00 L .18 .52 L .42 .52 M .42 .63 L .42 .05 M .62 .05 L .62 .63 M .62 .52 L .86 .52 L .86 .00 / four stems in two pairs under a round roof
16B86 / G W .7 M .02 .61 L .41 .95 L .81 .61 M .04 .88 L .41 .56 L .78 .88 M .41 .56 L .41 .00 M .01 .42 L .81 .42 / crossing slanting strokes with a pointed top, on a stem with a bar
16B87 / G M .28 .00 L .28 .98 L .05 .72 M .62 .00 L .62 .77 C .62 .90 .68 .95 .75 .95 C .83 .95 .86 .91 .86 .85 C .86 .65 .54 .58 .08 .32 / like the digit 1 joined by a slanting stroke to a looped stem
16B88 / G M .06 .00 L .06 .95 L .76 .95 L .76 .00 M .41 .95 L .41 .00 M .17 1.18 L .65 1.18 / three stems under a bar, with a bar above
16B89 / G W .6 M .00 .95 L .91 .95 M .00 .05 L .91 .05 M .18 .95 L .18 .05 M .45 .95 L .45 .05 M .72 .95 L .72 .05 M .00 .54 L .18 .54 M .72 .54 L .91 .54 / three stems between two bars, with a short bar at each side
16B8A / G M .05 .00 L .05 .94 L .30 .94 M .55 .94 L .80 .94 L .80 .00 M .25 .52 L .25 .47 C .25 .34 .31 .28 .42 .28 C .54 .28 .59 .34 .59 .47 L .59 .52 / two square brackets with a cup between them
16B8B / G M .05 .00 L .05 .94 L .30 .94 M .55 .94 L .80 .94 L .80 .00 M .25 .52 L .25 .47 C .25 .34 .31 .28 .42 .28 C .54 .28 .59 .34 .59 .47 L .59 .52 M .22 1.16 L .62 1.16 F .23 1.58 .60 1.58 .42 1.17 / two square brackets with a cup between them, and a bar and a triangle above
16B8C / G W .6 M .05 .61 L .43 .95 L .83 .61 M .07 .90 C .27 .62 .59 .62 .79 .90 M .32 .55 L .32 .06 L .02 .35 b 0+1 M .55 .55 L .55 .06 L .85 .35 b 0+1 / crossing strokes with a pointed top over two half arrows that point down
16B8D / G M .00 .95 L .27 .95 L .27 .00 M .92 .95 L .64 .95 L .64 .00 M .27 .54 L .64 .54 M .22 1.18 L .70 1.18 / like Latin H whose arms turn outwards, with a bar above
16B8E / G M .00 .95 L .27 .95 L .27 .00 M .92 .95 L .64 .95 L .64 .00 M .27 .54 L .64 .54 M .22 1.18 L .70 1.18 F .32 1.45 .59 1.45 .45 1.20 / like Latin H whose arms turn outwards, with a bar and a triangle above
16B8F / G M .06 1.00 L .72 .00 M .75 1.00 L .39 .51 M .00 .55 L .82 .55 M .00 .39 L .82 .39 / like Latin Y leaning over, crossed by two bars
""")
MARKS_ = {
    0x16B30: ("top", "D 0 .1 1.1", "a tone sign: a dot above"),
    0x16B31: ("top", "F -.14 .3 .14 .3 0 .03", "a tone sign: a solid triangle above that points down"),
    0x16B32: ("top", "M -.24 .06 L .24 .06", "a tone sign: a bar above"),
    0x16B33: ("top", "M -.24 .04 L 0 .27 L .24 .04", "a tone sign: a roof above"),
    0x16B34: ("top", "M -.24 .06 L .24 .06 D 0 .29 1.1", "a tone sign: a bar above with a dot over it"),
    0x16B35: ("top", "M -.24 .06 L .24 .06 M 0 .06 L 0 .32", "a tone sign: a bar above with a short stem on it"),
    0x16B36: ("top", "D -.18 .1 1.1 D .18 .1 1.1", "a tone sign: two dots above"),
}
ABOUT = "Pahawh Hmong letters are plain stems, bars and arches, many ending in a small ring, and are as tall as capitals. Tone signs stand above the vowel."
alphabet(globals(), FORMS, words=NOTES, bold=0.78, high=0.95, depth=0.35, marks=MARKS_, pairs=lambda a, b: max(a, b) < 0x16B30 and a not in (0x16B18, 0x16B20))
METRICS = (1210, -410)
_l = [chr(u) for u in FORMS]
_words = " ".join("".join(_l[(i * a + b) % len(_l)] for a, b in ((1, 0), (7, 3), (5, 1), (3, 2))[:2 + i % 3]) for i in range(len(_l)))
_m = [chr(u) for u in MARKS_]; _words += " " + " ".join(l + m for l in _l[:28] if l != "᜕" for m in _m)
QA = dict(pad=48,
    code="Hmng", ocr=None, letters=[c for c in _l if c not in "ꥒᨙᨚ᜕᜴ߺᮂᮡᮦᮧ᮪ᤣᤤᤥᤦᤩᤫᤰᤱᤳᤴᤵᤶᤷᤸꯣꯤꯦꯧ꯬ꫫꫮꫯꫵᰤᰥᰦᰧᰨᰩᰪᰫᰴᰵꨯꨰꨳꨴꩍᯧᯪᯫᯬᯮ᯲᯳ꠣꠤꠧꢀꢁꢴꢵꢷꢸꢹꢺꢻꢼꢽꢾꢿꣀꣁꣂꣃ"], words=_words, ref="𖬜", marks=_m, joined=False,
    trusted=["npm/noto-sans-pahawh-hmong", "noto/NotoSansPahawhHmong-Regular.ttf"], pointed=_words, room=(-560, 1530))
ACCEPTED = {"a sharp corner in bold, drawn like the corners of Arbux Sans's Z, N and M": "𖬟𖬫𖭁𖭭𖭮𖭴𖮇𖮌", "where two strokes meet": "𖬃𖭠"}      # looked at zoomed in (qa_zoom.py)
