"""Arbux Medefaidrin: original drawings for the alphabet of the Medefaidrin (Obɛri Ɔkaimɛ) language, made in Nigeria in the 1930s. A preview until native readers approve it.

Curling capitals, small letters with shapes of their own, and twenty digits, because it counts in twenties (tools/alphabet.py). What every character must look like: docs/scripts/medefaidrin.txt.
"""
from alphabet import alphabet, table

CAPITALS, CAP_NOTES = table("""
16E40 / G W .7 M .32 .94 L .36 .05 S .48 .15 .61 .13 .76 .05 e 0+1 M .32 .94 S .48 .84 .66 .81 .77 .67 M .18 .75 S .06 .56 .18 .37 .48 .36 .82 .20 .99 -.13 L 1.12 .28 S 1.31 .21 1.52 .36 1.55 .63 1.37 .88 1.10 .93 .85 .84 .77 .60 .92 .44 1.07 .52 1.09 .68 / a stem with a small wave at its foot, a hook that crosses it from the left, and at the right a spiral that curls inside and ends in a point below the line
16E41 / G M .07 .93 L .07 .05 S .16 .13 .30 .12 .50 .05 M .07 .93 S .42 .64 .82 .44 .95 .19 .82 .05 .68 .09 .64 .24 / a stem with a small wave at its foot, and a slanting stroke from its top that hooks up at the lower right
16E42 / G M .70 .51 L .07 .48 L .39 .93 L .34 .05 S .73 .17 .99 .51 1.01 .80 .86 .93 .71 .86 .71 .70 M .68 .46 L .54 .31 / like the digit 4 joined to a tall round stroke that hooks inward at the top right, with a tick between them
16E43 / G W .7 M .93 .93 L .43 .93 S .15 .86 .06 .64 .18 .46 .38 .46 .46 .59 .36 .67 S .70 .60 1.01 .52 1.17 .64 1.11 .77 .98 .75 e 0+1 M .93 .93 S .70 .51 .50 .19 .30 .05 .15 .13 .25 .26 .48 .19 .74 .06 .96 .08 1.02 .28 / like Latin Z with a loop at its lower left, its foot hooking up, and a curling stroke across the middle
16E44 / G W 0.5 M .66 .83 S .59 .93 .44 .93 .29 .81 .24 .49 .17 .05 S .42 .14 .77 .05 1.02 .15 1.04 .36 .86 .48 .70 .36 M .02 .46 S .24 .52 .46 .52 .70 .36 M .39 .91 S .39 .61 .47 .31 / a stem that bends over at the top, a wavy foot joined to a round bowl at the right, a bar across the middle and a tick down from the top
16E45 / G M .93 .93 L .38 .93 S .20 .91 .14 .75 .21 .61 .38 .63 M .93 .93 S .74 .73 .68 .37 .53 .14 .27 .05 .06 .18 .13 .32 .38 .28 M .55 1.17 L .55 .73 / a flat top whose left end curls down, a long stroke from its right end that curls in at the foot, and a short upright through the top
16E46 / G M .05 .93 L .95 .93 L .44 .05 Z M .49 1.18 L .49 .57 / a triangle that points down, with an upright through its top side
16E47 / G M .06 .05 L .07 .60 S .23 .47 .41 .50 .62 .67 .83 .86 1.15 .93 S .92 .77 .90 .51 .92 .28 .77 .09 .55 .08 .40 .26 / a stem, a wave that climbs to the upper right, and from there a long stroke that hooks up at the foot
16E48 / G M .03 .93 L .87 .93 L .24 -.32 L .15 .51 L .64 .51 / a flat top, a long slanting stroke from its right end to below the line, and back up to a bar in the middle
16E49 / G M .50 .91 S .25 .95 .05 .82 .11 .60 .47 .35 .67 .06 .69 -.32 L 1.09 -.32 S 1.14 .24 1.05 .60 .80 .77 .58 .73 .58 .52 / a hook at the upper left that runs down below the line, a flat foot, and a tall stroke at the right that hooks inward at the top
16E4A / G W .8 M .73 .75 S .63 .93 .39 .94 .07 .77 .10 .60 .39 .48 .72 .37 .72 .15 .41 .05 .10 .09 .04 .22 M .32 .68 L .32 .29 M .51 .68 L .51 .29 / like Latin S with two short uprights through its middle
16E4B / G M .61 .64 S .69 .79 .59 .92 .36 .94 .09 .81 .08 .60 .30 .45 .52 .30 .48 .09 .28 .06 .15 .21 M .36 1.17 L .36 .72 / like Latin S with a short upright through its top
16E4C / G M 1.08 .89 S .48 .94 .15 .76 .06 .46 M 1.08 .89 S .89 .56 .69 .21 .33 .06 .06 .19 M .06 .46 S .29 .56 .52 .46 .57 .12 / a big curve open at the lower left, with a round arch inside it
16E4D / G M -.01 .96 S .31 .70 .43 .43 .38 .17 .12 .05 M -.01 .60 S .31 .65 .52 .83 .61 .96 S .80 .86 .98 .88 1.16 .96 S 1.02 .65 .96 .30 .80 .10 .56 .05 / two curving stems side by side, both turning left at the foot, joined by a wavy top, with a bar out from the first to the left
16E4E / G M .65 .96 S .52 .72 .30 .49 L .68 .34 M .65 .96 L .73 .07 S .52 .18 .30 .10 .08 .08 .05 .23 .25 .30 M .33 .89 L .94 .57 / a steep triangle open at the left, crossed by a slanting stroke at the top, with a hook to the left at its foot
16E4F / G W .85 M .88 .78 S .84 .92 .68 .96 .42 .90 .10 .96 S .24 .79 .23 .52 .26 .21 .42 .06 .68 .06 .89 .18 .79 .39 M .02 .49 S .28 .55 .46 .48 .56 .39 S .50 .55 .63 .62 / like Latin E: a wavy top bar, a middle bar that crosses the stem and ends in a hook, and a round foot
16E50 / G M .03 .85 S .18 .98 .36 .92 .44 .70 .38 .39 .27 .06 S .18 .34 .07 .60 L .44 .65 S .60 .67 .65 .85 S .84 .78 1.02 .83 S .95 .56 1.02 .23 .84 .05 .67 .07 .56 .17 / a hooked stroke that meets a triangle at its foot, joined to a second stem that turns left at the foot
16E51 / G M .74 .52 L .03 .49 L .56 .96 L .28 .42 S .54 .46 .62 .25 .38 .06 .16 .08 .03 .19 / like the digit 4 on top of a round hook
16E52 / G W .85 M .04 .63 S .06 .85 .25 .94 .47 .85 .58 .56 .50 .19 .26 .06 .06 .28 M .56 .62 S .40 .64 .25 .49 .39 .34 .55 .40 M .58 .56 S .63 .85 .83 .95 1.03 .85 1.08 .63 / like the digit 3 turned into one tall curve with a small loop inside, and a hook from its middle to the upper right
16E53 / G W .75 M .05 .63 S .08 .88 .28 .95 .53 .79 .61 .49 .53 .20 .28 .06 .05 .29 M 1.17 .63 S 1.14 .88 .94 .95 .69 .79 .61 .49 .69 .20 .94 .06 1.17 .29 M .31 .61 L .91 .61 M .31 .40 L .91 .40 / two round curves back to back, crossed by two short bars
16E54 / G W 0.8 M .19 .37 L .55 .37 L .42 .96 L .29 .96 L .09 .06 S .51 .19 .78 .08 1.02 .12 1.00 .32 M -.02 .67 L .76 .50 / a steep narrow triangle open at the lower left, crossed by a slanting stroke, on a wavy foot that hooks up at the right
16E55 / G M .41 .40 L .09 .40 L .12 .95 L .85 .95 S .67 .61 .72 .30 .45 .06 .04 .18 M .11 .66 L .71 .66 / a flat top with a square C at the left and a long curving stem at the right, joined by a bar, the foot turning left
16E56 / G M .50 .91 S .30 .98 .17 .80 .12 .49 .04 .25 S .35 .25 .59 .43 S .55 .05 .41 -.25 .04 -.26 / a tall stroke that hooks right at the top and ends in a bar, and from the bar a stroke that turns left below the line
16E57 / G M .01 .22 S .13 .06 .42 .06 .75 .31 .69 .74 .42 .93 .20 .94 L .14 .60 L .46 .42 M .18 .81 L .49 .65 / a big round stroke like Latin D open at the left, with two short slanting strokes inside at the upper left
16E58 / G M .45 .31 L .45 .06 L .06 .06 L .06 .91 S .63 1.00 1.09 .85 1.20 .45 .98 .06 .79 .11 .73 .30 M .58 1.17 L .58 .57 / a square U at the left and a big round stroke at the right that curls in at the foot, under one roof with a short upright through it
16E59 / G M .48 .73 L .36 .06 S .25 .58 .05 .88 S .18 .81 .48 .93 .80 .93 1.04 .67 .93 .36 .68 .31 .57 .44 b 0+1 e 0+1.1 / like Latin P: a narrow wedge at the left and a bowl that curls in at the right
16E5A / G W 0.45 M .51 .67 S .46 .91 .26 .94 .06 .78 .13 .45 .42 .06 L .55 .39 L .68 .06 S .97 .45 .98 .78 .75 .94 .56 .85 .51 .67 b 0+1 M .41 .53 L .66 .53 e 0.06+3 / a heart with a dip at the top, an open wedge at its foot and a short bar inside
16E5B / G M .08 .62 S .12 .89 .36 .94 .68 .78 .72 .49 .58 .16 .29 .06 .06 .29 / like Latin C facing left
16E5C / G M .64 .71 S .58 .93 .34 .94 .07 .82 .07 .58 .28 .36 .37 .06 L .40 .45 L .81 .45 S .69 .29 .72 .11 .89 .06 / a round hook that ends in a point on the line, a bar from it to the right, and a short stem that turns right at the foot
16E5D / G W .85 M .04 .80 S .37 .94 .81 .94 1.06 .80 1.02 .59 .86 .58 .75 .69 M .04 .80 S .41 .71 .55 .39 .41 .09 .21 .06 .03 .18 M 1.06 .80 S .71 .69 .55 .39 .72 .07 .94 .06 1.09 .18 / two curves back to back under an arched roof that curls in at its right end
16E5E / G W 0.5 M .80 .94 S .62 .91 .58 .67 .48 .31 .31 .09 .13 .11 .13 .27 .35 .27 .71 .07 .99 .16 1.03 .36 .84 .50 .57 .50 .33 .45 S .35 .67 .24 .80 .09 .75 .06 .58 e 0+3 / a tall stem that loops at the foot into a big bowl at the right, crossed by a stroke that hooks down at the left
16E5F / G M .74 .69 S .76 .92 .58 .94 .44 .80 .44 .45 .26 .11 .07 .09 .10 .25 .42 .18 .78 .06 1.05 .11 1.20 .29 M .89 .38 L .84 -.28 / like a pound sign: a hooked stem, a loop at the foot, and a long foot to the right crossed by an upright
""")
SMALLS, SMALL_NOTES = table("""
16E60 / G M .05 .59 S .05 .89 .26 .94 .46 .82 .66 .53 M .57 .70 S .66 .94 .92 .94 L 1.21 .94 S .97 .38 .62 .07 .28 .09 .19 .30 / the small letter: a small arch at the left and a flat top at the right, from which a long stroke turns left at the foot
16E61 / G M .58 .23 S .48 .07 .26 .06 .06 .26 .07 .62 .32 .88 .71 .94 1.13 .85 1.35 .50 1.31 .18 1.09 .06 .89 .15 / the small letter: a wide round ring open at the foot, both ends curling in
16E62 / G M .05 .56 L .38 .94 L .30 .06 S .80 .23 1.05 .62 .98 .91 .77 .91 .67 .75 .81 .63 / the small letter: a stem with a tick at its upper left, and a long stroke from its foot that curls in at the upper right
16E63 / G M .72 .65 S .55 .39 .32 .37 .09 .51 .14 .77 .40 .94 .81 .88 .98 .58 .81 .20 .40 .06 .04 .12 b 0+1 M .62 .49 L 1.03 .08 / the small letter: a round spiral like Latin e turned round, with a slanting stroke across its right side
16E64 / G W .4 M .82 .40 L .55 1.39 L .22 .07 S .55 .19 1.03 .06 1.42 .20 1.45 .56 1.21 .82 .99 .59 S .85 .83 .50 .86 .14 .77 .05 .50 e 0+2 / the small letter: a tall wedge, crossed by a hooked stroke, on a foot that rises into a round bowl at the right
16E65 / G M .06 .83 S .27 .96 .53 .89 .69 .58 .59 .26 .32 .07 .08 .17 .11 .37 .36 .39 .59 .13 .62 -.13 .41 -.34 .09 -.43 / the small letter: a hook at the top, a loop on the line, and a tail that turns left below the line
16E66 / G M .06 .94 L .94 .94 L .44 .06 Z M .50 1.24 L .50 .94 / the small letter: a triangle that points down, with a short upright on its top side
16E67 / G M .06 .06 S .14 .68 .49 1.17 1.14 1.41 S .82 1.15 .81 .79 .92 .38 .70 .07 .35 .20 / the small letter: a tall curve that leans right and comes back down as a second stroke, whose foot turns left
16E68 / G M .08 .62 S .13 .91 .37 .94 .68 .73 .68 .34 .49 -.06 .16 -.40 L .11 .25 L .67 .32 / the small letter: a round hook that runs down to a point below the line, and back up to a bar in the middle
16E69 / G M .84 .77 S .71 .95 .45 .94 .18 .70 .21 .26 .26 -.06 .07 -.40 S .51 -.15 .80 .11 .76 .46 .51 .53 / the small letter: a hooked stroke down to below the line, and a second stroke back up that hooks inward
16E6A / G W .75 M .71 .75 S .62 .94 .37 .94 .08 .79 .11 .60 .39 .50 .70 .37 .70 .15 .40 .06 .13 .11 .06 .27 M .39 .72 L .39 .27 / the small letter: like Latin s with a short upright through its middle
16E6B / G M .46 .73 S .45 .92 .26 .94 .06 .78 .17 .54 .40 .37 .43 .16 .19 .07 D .27 1.24 / the small letter: a narrow Latin s with a dot above
16E6C / G W .8 M 1.19 .91 L .03 .79 S .48 .52 1.00 .07 L .81 1.42 S .56 .75 .05 .07 / the small letter: a tall wedge crossed by a bar, with a curve from the bar's left end to the foot of the right side
16E6D / G M .56 .66 S .51 .92 .29 .94 .05 .75 .17 .42 .59 .07 S 1.00 .42 1.09 .75 .86 .94 .63 .92 .56 .66 / the small letter: a heart
16E6E / G M .65 .99 S .67 .52 .52 .16 .22 .08 .07 .28 .24 .40 M .30 .74 L .95 .54 / the small letter: like Latin j without its dot, crossed by a slanting bar at the top
16E6F / G M .89 .88 S .50 .99 .14 .75 .06 .40 .20 .14 .51 .07 .86 .21 .86 .42 .53 .56 .08 .40 / the small letter: like the digit 6
16E70 / G M .11 1.25 L .11 .16 M .11 .85 L .82 .92 S .59 .71 .75 .40 .63 .08 .32 .10 / the small letter: a tall stem, a bar from it to the right, and a curved stem that turns left at the foot
16E71 / G M .01 .78 L .80 .92 L .37 .56 S .71 .59 .77 .32 .51 .08 .22 .09 .04 .26 / the small letter: like the digit 3 with a flat top
16E72 / G M .06 .75 S .19 .94 .43 .94 .74 .69 .74 .32 .43 .07 .16 .08 .04 .22 M .74 .61 S .51 .66 .40 .50 .51 .35 .74 .40 / the small letter: like Latin C facing left, with a small loop inside its right side
16E73 / G W .75 M .02 .75 S .09 .94 .27 .94 .47 .75 .53 .50 .47 .26 .27 .07 .02 .26 M 1.04 .75 S .97 .94 .79 .94 .59 .75 .53 .50 .59 .26 .79 .07 1.04 .26 M .21 .50 L .86 .50 / the small letter: two round curves back to back, crossed by one bar
16E74 / G W 0.6 M .15 .55 L .68 .66 S .64 1.13 .42 1.44 S .26 .93 .08 .46 .14 .14 .42 .06 .67 .21 .55 .37 .36 .33 / the small letter: a tall wedge with a loop at its foot, joined by a bar
16E75 / G M .17 .37 S .13 .85 .49 .93 L .97 .93 S .76 .64 .76 .28 .49 .08 .08 .16 M .01 .56 L 1.05 .56 / the small letter: an arch with a long stem that turns left at the foot, crossed by a bar
16E76 / G M .66 1.21 S .64 1.40 .46 1.42 .25 1.21 .17 .89 .06 .67 L .43 .70 S .57 .76 .62 .89 L .05 .04 / the small letter: a tall hooked stroke that ends in a bar, and from the bar a slanting stroke to the lower left
16E77 / G M .09 .58 S .14 .83 .41 .87 .74 .68 .71 .30 .38 .06 .06 .24 M .54 1.33 L .46 1.13 / the small letter: like Latin c facing left with an acute accent
16E78 / G M .45 .11 S .10 .10 .05 .48 .30 .88 .67 .94 1.04 .88 1.28 .48 1.19 .10 .87 .11 M .67 1.27 L .67 .54 / the small letter: a round ring open at the foot with an upright through its top
16E79 / G M .08 .06 L .08 .93 L .37 .93 S .72 .88 .74 .59 .36 .41 / the small letter: like Latin p with an open bowl, standing on the line
16E7A / G M .05 .06 L 1.05 .94 M .05 .94 L 1.05 .06 D .55 1.27 / the small letter: like Latin x with a dot above
16E7B / G M .06 .62 S .12 .91 .39 .94 .77 .71 .77 .30 .41 .06 .06 .23 / the small letter: like Latin c facing left
16E7C / G M .51 .95 S .25 .86 .04 .74 S .42 .50 .50 .06 S .87 .24 .97 .65 .89 .86 .69 .83 .65 .63 .82 .54 1.10 .63 b 0+1 / the small letter: a wedge open at the top, its left side starting with a short bar and its right side ending in a loop
16E7D / G M .06 .81 S .55 1.07 1.01 .81 S .67 .42 .06 .06 M .06 .81 S .43 .42 1.01 .06 / the small letter: two crossing strokes joined by an arched roof
16E7E / G M .04 1.35 S .32 1.48 .61 1.33 .59 1.01 .35 .86 .04 .80 S .47 .82 .71 .59 .65 .26 .41 .10 .04 .06 / the small letter: like the digit 3, rising above the other small letters
16E7F / G M .36 .94 L .06 .11 L 1.09 .11 M .64 .74 L .64 -.22 / the small letter: like the digit 4, its stem reaching below the line
""")
DIGITS, DIGIT_NOTES = table("""
16E80 / G O .33 .50 .28 .44 M .05 .50 L .60 .50 / the digit zero: a tall ring with a bar across the middle
16E81 / G M .28 .94 L .28 .06 L .64 .58 L .01 .58 / the digit one: like the digit 4 upside down
16E82 / G M .69 .41 L .02 .41 L .42 .94 L .42 .06 / the digit two: like the digit 4
16E83 / G M .01 .41 L .64 .41 L .27 .94 L .27 .06 / the digit three: like the digit 4 mirrored
16E84 / G M .06 .94 L .75 .94 L .34 .06 Z D .39 .66 / the digit four: a triangle that points down, with a dot inside
16E85 / G W .7 M .13 .77 S .19 .92 .34 .94 .58 .81 .52 .57 .28 .35 .06 .06 S .22 .18 .42 .08 .64 .08 .65 .21 M .04 .55 L .70 .55 M .01 .35 L .61 .35 / the digit five: like the digit 2 with a wavy foot, crossed by two bars
16E86 / G M .02 .94 L .34 .57 L .67 .94 M .34 .57 S .25 .28 .33 .08 .56 .08 .65 .27 M .01 .57 L .68 .57 / the digit six: like Latin Y crossed by a bar, its stem hooking up to the right at the foot
16E87 / G M .37 .94 L .37 .06 M .04 .45 L .37 .06 L .71 .45 / the digit seven: an arrow that points down
16E88 / G M .38 .06 L .38 .94 M .04 .55 L .38 .94 L .71 .55 / the digit eight: an arrow that points up
16E89 / G M .33 .94 L .05 .06 L .84 .06 L .64 .94 L .37 .06 / the digit nine: a slanting stem and a tall wedge on one bar
16E8A / G M .02 .94 L .60 .94 L .19 .06 M .10 .50 L .62 .50 / the digit ten: like the digit 7 with a bar across its stem
16E8B / G M .14 .94 L .14 .06 M .56 .94 L .56 .06 M .01 .52 L .69 .52 / the digit eleven: two stems crossed by one bar
16E8C / G M .14 .94 L .14 .06 M .56 .94 L .56 .06 M .01 .65 L .69 .65 M .01 .38 L .69 .38 / the digit twelve: two stems crossed by two bars
16E8D / G M .15 .94 L .15 .06 M .46 .94 L .46 .06 M .77 .94 L .77 .06 M .00 .53 L .93 .53 / the digit thirteen: three stems crossed by one bar
16E8E / G M .67 .79 S .65 .94 .49 .94 .31 .81 .42 .56 .63 .30 .69 .07 L .00 .23 M .03 .60 L .77 .44 / the digit fourteen: a hooked stroke that comes down to the right, a slanting bar across it and a slanting foot to the left
16E8F / G M .05 .06 L .49 .94 L .94 .06 M .49 .94 L .49 .06 M .22 .38 L .77 .38 / the digit fifteen: like Latin A with a stem down its middle
16E90 / G M .06 .94 L .06 .06 M .06 .21 S .17 .46 .46 .61 .70 .81 .55 .94 .40 .79 .58 .55 .70 .25 .46 .06 / the digit sixteen: a stem and, from its foot, a stroke that makes a loop at the upper right and comes down again
16E91 / G M .67 .76 S .65 .94 .49 .94 .34 .79 .41 .52 .55 .07 S .27 .21 .02 .07 M .01 .51 L .69 .51 / the digit seventeen: a hooked stroke that comes down to the right, a level bar across it and a wavy foot to the left
16E92 / G M .68 .79 S .65 .94 .50 .94 .39 .74 .38 .34 .26 .07 .04 .12 M .12 .63 L .61 .63 M .12 .38 L .61 .38 / the digit eighteen: a tall stem that hooks right at the top and left at the foot, crossed by two bars
16E93 / G M .63 .74 S .56 .94 .37 .93 .07 .70 .06 .39 .19 .12 .41 .06 .63 .21 M .07 .62 S .35 .67 .47 .51 .35 .35 .07 .35 / the digit nineteen: like Latin C with a round bowl inside its left side
16E94 / G M .06 .94 L .06 .06 L .39 .49 / the digit one, second form: a stem with a tick up to the right from its foot
16E95 / G M .04 .52 L .37 .94 L .37 .06 / the digit two, second form: a stem with a tick down to the left from its top
16E96 / G M .05 .06 L .05 .94 L .38 .52 / the digit three, second form: a stem with a tick down to the right from its top
16E97 / G M .04 .15 L .18 -.09 / the comma: a short slanting stroke on the line
16E98 / G M .04 .15 L .18 -.09 M .27 .15 L .41 -.09 / the full stop: two short slanting strokes on the line
16E99 / G W .85 M .12 .74 S .03 .36 .20 .07 .49 .16 .70 .49 .59 .69 .44 .53 .47 .16 .70 .06 .96 .20 1.12 .52 1.02 .69 .87 .53 .91 .16 1.10 .05 1.31 .12 / a sign for the word "and so on": three round loops in a row like handwriting
16E9A / G M .06 .94 L .06 .40 L .36 .40 D .20 .08 / the exclamation mark: a stem that turns right at its foot, above a dot
""")
SMALL = {u: u + 32 for u in CAPITALS}
OWN = {u: (SMALLS[v], w) for (u, v), w in zip(SMALL.items(), SMALL_NOTES.strip().split("\n"))}
ABOUT = "Medefaidrin letters stand on the line. Capitals are as tall as Latin capitals; the small letters have shapes of their own. The digits go up to nineteen."
alphabet(globals(), {**CAPITALS, **DIGITS}, small=SMALL, own=OWN, words=CAP_NOTES.strip() + "\n" + DIGIT_NOTES.strip(), ease=0.6, bold=0.66, depth=0.35, arms=(*CAPITALS, 0x16E80, 0x16E82, 0x16E8A, 0x16E90, 0x16E9A))
_c = [chr(u) for u in CAPITALS]; _s = [chr(u) for u in SMALLS]; _d = [chr(u) for u in DIGITS]
_words = " ".join([_c[i] + _s[(i * 7 + 3) % 32] + _s[(i * 5 + 1) % 32] + _s[i] for i in range(32)] + ["".join(_d[i:i + 3]) for i in range(0, 27, 3)])
QA = dict(
    code="Medf", ocr=None, letters=[chr(u) for u in (*CAPITALS, *SMALLS, *DIGITS)], words=_words, ref="𖹛",
    trusted=["npm/noto-sans-medefaidrin", "noto/NotoSansMedefaidrin-Regular.ttf"], pointed=_words)
ACCEPTED = {"a sharp corner in bold, drawn like the corners of Arbux Sans's Z, N and M": "𖹁𖹣𖹅𖹆𖹦𖹇𖹈𖹳𖹕𖹵𖹖𖹶𖹜𖹿𖺁𖺂𖺃𖺄𖺅𖺉𖺊𖺎𖺐𖺑𖺒𖺔𖺕𖺖", "where two strokes meet": "𖹂𖹃"}      # looked at zoomed in (qa_zoom.py)
CORRECTIONS = {                                             # the description file: where measuring the published font gives a wrong answer
    0x16E4E: {"loops": "middle middle, top/over middle?"},      # the stroke across the top may leave a tiny triangle under the tip
}
