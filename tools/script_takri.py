"""Arbux Takri: original drawings for Dogri, Chambeali and other languages of the western Himalaya. A preview until native readers approve it.

Round loops and cups with a short bar over some letters. Drawn with tools/alphabet.py. What every character must look like: docs/scripts/takri.txt.
"""
from alphabet import alphabet, table

SCRIPT = dict(tag="takr", lang="doi-Takr")
FORMS, NOTES = table("""
11680 / G M .06 .92 L .91 .92 M .26 .92 C .31 .72 .11 .55 .11 .34 C .11 .22 .18 .15 .28 .15 C .55 .15 .48 .68 .75 .68 C .86 .68 .93 .59 .93 .48 C .93 .33 .83 .13 .74 .05 / a bar along the top; from its left part hangs a stroke that swings into a leaning S lying on its side, ending in a long right leg
11681 / G M .06 .92 L .91 .92 M .26 .92 C .31 .72 .11 .55 .11 .34 C .11 .22 .18 .15 .28 .15 C .55 .15 .48 .68 .75 .68 C .86 .68 .93 .59 .93 .48 C .93 .33 .83 .13 .74 .05 M .76 1.10 L .94 1.48 / the letter a with a stroke above the bar that leans to the right
11682 / G M .62 1.23 C .31 1.18 .06 .90 .06 .52 C .06 .21 .18 .05 .39 .05 C .54 .05 .62 .14 .62 .28 C .62 .39 .56 .47 .43 .50 D .51 .78 1.2 / a tall open curve like Latin C whose foot curls up inside, with a dot over the curl
11683 / G M .62 1.23 C .31 1.18 .06 .90 .06 .52 C .06 .21 .18 .05 .39 .05 C .54 .05 .62 .14 .62 .28 C .62 .39 .56 .47 .43 .50 D .51 .71 1.1-2 D .51 .97 1.1-2 / the letter i with two dots, one above the other
11684 / G M .62 1.23 C .31 1.18 .06 .90 .06 .53 C .06 .21 .20 .05 .42 .05 C .58 .05 .69 .13 .69 .25 C .69 .38 .60 .45 .39 .45 C .58 .45 .68 .52 .68 .64 C .68 .75 .61 .81 .50 .81 C .43 .81 .38 .78 .32 .75 / a tall open curve like Latin C whose foot turns up inside into a digit 3
11685 / G M .06 1.24 C .15 1.08 .29 1.00 .49 1.00 C .65 1.00 .71 1.04 .71 1.10 C .71 1.18 .63 1.20 .52 1.20 C .23 1.20 .10 .88 .10 .53 C .10 .21 .23 .05 .45 .05 C .62 .05 .73 .13 .73 .25 C .73 .38 .64 .45 .42 .45 C .62 .45 .72 .52 .72 .64 C .72 .73 .65 .78 .55 .78 C .47 .78 .42 .76 .36 .73 / the letter u with a loop at the top, crossed by a short stroke from the upper left
11686 / G M .06 .77 C .09 .88 .17 .94 .28 .94 C .42 .94 .50 .86 .50 .75 C .50 .50 .08 .48 .08 .24 C .08 .12 .17 .05 .31 .05 C .45 .05 .53 .11 .56 .23 / like the digit 2 with a round foot
11687 / G M .06 .77 C .09 .88 .17 .94 .28 .94 C .42 .94 .50 .86 .50 .75 C .50 .50 .08 .48 .08 .24 C .08 .12 .17 .05 .31 .05 C .45 .05 .53 .11 .56 .23 M .06 1.16 L .52 1.16 / the letter e with a bar above it
11688 / G M .06 .92 L .91 .92 M .26 .92 C .31 .72 .11 .55 .11 .34 C .11 .22 .18 .15 .28 .15 C .55 .15 .48 .68 .75 .68 C .86 .68 .93 .59 .93 .48 C .93 .33 .83 .13 .74 .05 M .15 1.14 C .15 1.36 .48 1.36 .48 1.14 C .48 1.36 .82 1.36 .82 1.14 / the letter a with two small arches side by side above the bar
11689 / G M .06 .92 L .91 .92 M .26 .92 C .31 .72 .11 .55 .11 .34 C .11 .22 .18 .15 .28 .15 C .55 .15 .48 .68 .75 .68 C .86 .68 .93 .59 .93 .48 C .93 .33 .83 .13 .74 .05 M .15 1.14 C .15 1.36 .48 1.36 .48 1.14 C .48 1.36 .82 1.36 .82 1.14 M .15 1.46 C .15 1.68 .48 1.68 .48 1.46 C .48 1.68 .82 1.68 .82 1.46 / the letter a with two rows of two small arches above the bar
1168A / G M .05 .95 C .28 .75 .41 .55 .41 .28 C .41 .13 .35 .05 .25 .05 C .14 .05 .08 .14 .08 .27 C .08 .50 .25 .63 .50 .63 C .75 .63 .92 .50 .92 .27 C .92 .14 .87 .05 .76 .05 C .66 .05 .60 .13 .60 .28 C .60 .55 .74 .75 .96 .95 / two drop-shaped loops side by side, joined by an arch, with a stroke out to each upper corner, like the horns of a ram
1168B / G M .05 .96 C .23 .81 .06 .61 .06 .40 C .06 .26 .14 .22 .34 .22 C .53 .22 .66 .30 .66 .44 M .13 .62 L .66 .62 M .66 .93 L .66 .25 C .66 .13 .68 .07 .75 .02 / a round cup with a bar across it, closed at the right by a stem with a small tail
1168C / G M .11 .92 L .73 .92 M .66 .92 L .66 .05 M .20 .92 C .31 .73 .38 .55 .38 .32 C .38 .15 .32 .05 .22 .05 C .12 .05 .06 .12 .06 .22 C .06 .38 .17 .47 .35 .48 / a bar along the top with a stem at the right and, at the left, a stroke that ends in a drop-shaped loop
1168D / G M .05 .96 C .18 .82 .11 .72 .11 .59 C .11 .50 .16 .46 .27 .46 C .38 .46 .44 .52 .44 .62 L .44 .82 M .44 .62 C .44 .52 .51 .46 .62 .46 C .72 .46 .77 .51 .77 .60 L .74 .92 L .89 .92 C 1.00 .92 1.04 .87 1.04 .76 C 1.04 .58 .98 .38 .98 .19 C .98 .10 1.01 .05 1.07 .02 / like a round Latin w whose right arm turns over into a long stem down at the right
1168E / G M .03 .93 C .28 .97 .45 .90 .45 .73 C .45 .59 .34 .51 .13 .51 C .37 .51 .48 .42 .48 .27 C .48 .08 .29 .02 .03 .05 D .68 .88 1.2 / like the digit 3 with a dot at its upper right
1168F / G M .08 .92 L .97 .92 M .36 .92 L .36 .27 C .36 .12 .30 .05 .20 .05 C .12 .05 .06 .09 .06 .18 C .06 .26 .13 .31 .23 .31 C .43 .31 .46 .05 .74 .05 C .89 .05 .97 .14 .97 .30 L .97 .92 / a bar along the top with a stem at each end; a small ring at the foot of the left stem runs on into a cup up to the right stem
11690 / G M .05 .94 C .19 .95 .27 .89 .27 .81 C .27 .70 .13 .62 .07 .52 L .62 .52 C .77 .52 .85 .42 .85 .30 C .85 .18 .80 .11 .72 .11 C .49 .11 .45 .32 .45 .56 C .45 .79 .54 .94 .68 .94 C .77 .94 .82 .88 .82 .78 C .82 .67 .75 .58 .66 .52 M .37 .52 C .28 .35 .20 .19 .17 .05 / a small digit 2 at the left whose foot runs as a bar through a leaning figure of eight, with a leg down to the left
11691 / G M .03 .93 C .28 .97 .45 .90 .45 .73 C .45 .59 .34 .51 .13 .51 C .37 .51 .48 .42 .48 .27 C .48 .08 .29 .02 .03 .05 M .43 .56 C .63 .58 .73 .48 .73 .32 L .73 .05 / like the digit 3 with an arch from its middle down to the right
11692 / G M .07 .94 C .25 .94 .31 .84 .29 .73 C .28 .65 .25 .59 .24 .52 C .31 .58 .40 .62 .50 .62 C .62 .62 .68 .55 .68 .46 C .68 .28 .43 .13 .04 .03 / a small hook on top of a big bow that opens to the left
11693 / G M .06 .92 L 1.01 .92 L 1.01 .05 M .22 .92 L .22 .48 D .15 .54 1.5-2 M .22 .62 C .45 .62 .52 .55 .52 .39 L .52 .05 D .75 .50 1.2 / a bar along the top with a long stem at the right; at the left a stroke with a knob runs into an arch, and a dot stands between
11694 / G M .09 .92 L .48 .92 L .48 .67 C .20 .64 .06 .50 .06 .33 C .06 .15 .18 .05 .38 .05 C .55 .05 .66 .12 .73 .23 / a short bar that turns down into a big round letter like Latin C
11695 / G M .12 .90 C .17 .92 .22 .94 .27 .94 C .40 .94 .48 .87 .48 .75 C .48 .56 .06 .48 .06 .25 C .06 .12 .17 .05 .34 .05 C .51 .05 .62 .12 .62 .26 C .62 .41 .48 .45 .32 .55 / like the digit 8 whose top ring is open at the left
11696 / G M .03 .93 C .31 .97 .49 .92 .49 .76 C .49 .62 .38 .55 .14 .55 C .42 .55 .54 .45 .54 .30 C .54 .13 .42 .05 .25 .05 C .12 .05 .06 .10 .06 .18 C .06 .26 .14 .29 .25 .29 C .37 .29 .45 .27 .52 .22 / like the digit 3 whose foot closes into a flat ring
11697 / G M .08 .92 L .37 .92 L .37 .27 C .37 .12 .31 .05 .20 .05 C .11 .05 .06 .09 .06 .18 C .06 .26 .13 .31 .23 .31 C .43 .31 .49 .05 .74 .05 C .89 .05 .97 .15 .97 .33 C .97 .48 .92 .55 .83 .55 C .73 .55 .68 .48 .68 .40 C .68 .28 .77 .21 .92 .21 / a short bar that turns down into a stem with a small ring at its foot, which runs on into a second ring open like the digit 9 turned over
11698 / G M .14 .59 C .08 .67 .06 .72 .06 .78 C .06 .88 .13 .94 .25 .94 C .37 .94 .45 .87 .45 .75 L .45 .70 L .45 .75 C .45 .87 .52 .94 .65 .94 C .77 .94 .83 .86 .83 .70 C .83 .32 .58 .05 .28 .05 C .15 .05 .08 .11 .08 .22 C .08 .33 .18 .39 .32 .39 C .58 .39 .78 .22 .89 .02 / two arches at the top, whose right side swings down into a flat ring at the foot, crossed by a tail to the lower right
11699 / G M .03 .93 C .28 .97 .45 .90 .45 .73 C .45 .59 .34 .51 .13 .51 C .37 .51 .48 .42 .48 .27 C .48 .08 .29 .02 .03 .05 / like the digit 3
1169A / G M .06 .92 L .75 .92 M .68 .92 L .68 .05 M .17 .92 C .23 .70 .06 .59 .06 .42 C .06 .27 .15 .22 .34 .22 C .52 .22 .65 .28 .68 .42 L .21 .66 / a bar along the top with a long stem at the right, and a cup at the left with a slanting stroke across it
1169B / G M .08 .92 L .38 .92 L .38 .27 C .38 .12 .31 .05 .20 .05 C .11 .05 .06 .09 .06 .18 C .06 .26 .13 .31 .23 .31 C .43 .31 .49 .05 .74 .05 C .89 .05 .97 .14 .97 .30 L .97 .93 / a short bar that turns down into a stem with a small ring at its foot, which runs on into a cup up to a right stem
1169C / G M .06 .92 L .77 .92 M .18 .92 C .26 .65 .08 .53 .08 .32 C .08 .13 .18 .05 .38 .05 C .60 .05 .71 .15 .71 .36 L .71 .92 / a bar along the top with a round cup hanging from it
1169D / G M .06 .92 L .27 .92 L .27 .53 D .19 .58 1.5-2 M .27 .68 C .49 .68 .56 .60 .56 .45 L .56 .05 / a short bar that turns down into a stem with a knob, which runs into an arch with a long right leg
1169E / G M .05 .96 C .24 .79 .06 .61 .06 .42 C .06 .28 .15 .22 .34 .22 C .52 .22 .66 .28 .66 .44 M .66 .93 L .66 .25 C .66 .13 .68 .07 .75 .02 / a round cup closed at the right by a stem with a small tail
1169F / G M .08 .92 C .28 .93 .35 .89 .35 .80 C .35 .64 .06 .55 .06 .32 C .06 .15 .15 .05 .32 .05 C .48 .05 .55 .11 .55 .21 C .55 .30 .49 .35 .40 .35 C .30 .35 .25 .29 .25 .21 C .25 .15 .27 .09 .32 .05 / a hook at the top that swings down to a small ring at the foot
116A0 / G M .05 .96 C .22 .81 .08 .64 .08 .48 C .08 .38 .15 .32 .32 .32 C .48 .32 .58 .39 .58 .50 M .58 .62 L .58 .25 C .58 .13 .61 .07 .67 .02 / like the letter pa with a low right stem: a round cup and a short stem with a small tail
116A1 / G W .8 M .08 .87 C .14 .92 .21 .94 .29 .94 C .48 .94 .58 .85 .58 .70 C .58 .52 .49 .42 .31 .42 C .20 .42 .15 .46 .15 .51 C .15 .56 .21 .59 .31 .59 C .51 .59 .60 .47 .60 .31 C .60 .13 .48 .05 .28 .05 C .18 .05 .10 .07 .04 .12 / like the digit 3 with a small ring in the middle
116A2 / G M .05 .96 C .28 .76 .38 .55 .38 .32 C .38 .13 .34 .05 .25 .05 C .17 .05 .12 .13 .12 .30 C .12 .68 .32 .94 .60 .94 C .77 .94 .84 .85 .84 .68 L .84 .25 C .84 .13 .86 .07 .93 .02 / a long loop at the left, with a stroke from the upper left, that goes on into an arch with a tail at the foot
116A3 / G M .06 .92 L .75 .92 M .17 .92 C .25 .70 .06 .58 .06 .41 C .06 .27 .15 .22 .35 .22 C .55 .22 .68 .32 .68 .50 M .68 .92 L .68 .05 / a bar along the top with a long stem at the right and a round cup at the left
116A4 / G M .05 .95 C .26 .75 .41 .53 .41 .28 C .41 .13 .35 .05 .25 .05 C .15 .05 .09 .13 .09 .27 C .09 .42 .17 .55 .28 .62 / a drop-shaped loop with a stroke out to the upper left
116A5 / G M .08 .92 L .94 .92 M .32 .02 C .15 .16 .06 .28 .06 .44 C .06 .57 .14 .65 .28 .65 C .43 .65 .51 .58 .51 .45 L .51 .42 L .51 .45 C .51 .58 .58 .65 .73 .65 C .87 .65 .95 .57 .95 .44 C .95 .28 .86 .16 .70 .02 / a bar along the top, and under it two arches side by side whose feet turn in toward each other
116A6 / G M .05 .94 C .20 .95 .29 .89 .29 .79 C .29 .65 .06 .61 .06 .44 C .06 .33 .14 .28 .28 .28 C .45 .28 .55 .35 .55 .48 M .55 .66 L .55 .25 C .55 .13 .58 .07 .64 .02 / a hook at the top that runs into a round cup, closed at the right by a short stem with a small tail
116A7 / G M .06 .92 L .81 .92 L .81 .25 C .81 .13 .83 .07 .89 .02 M .32 .92 C .18 .92 .13 .84 .13 .73 C .13 .62 .20 .56 .32 .56 C .43 .56 .49 .58 .54 .62 M .32 .92 C .46 .92 .54 .79 .54 .61 C .54 .36 .43 .16 .22 .19 C .35 .24 .43 .12 .47 -.03 D .18 .22 1.5-2 / a bar along the top that turns down into a long stem with a small tail; under it at the left a letter like the digit 9 with a knob and a tail at its foot
116A8 / G M .06 .92 L .76 .92 M .17 .92 C .29 .70 .35 .50 .35 .27 C .35 .12 .30 .05 .22 .05 C .13 .05 .08 .13 .08 .28 C .08 .56 .26 .72 .51 .72 C .66 .72 .72 .62 .72 .48 L .72 .25 C .72 .13 .75 .07 .82 .02 / a bar along the top, and under it a long loop at the left that goes on into an arch with a tail at the foot
116A9 / G M .25 .92 L .40 .92 C .55 .92 .62 .86 .62 .75 C .62 .62 .54 .55 .36 .55 C .57 .55 .68 .45 .68 .32 C .68 .15 .57 .05 .42 .05 C .22 .05 .09 .22 .05 .54 / like the digit 3 whose foot swings up to the left
116AA / G M .10 .93 C .37 .98 .55 .90 .55 .75 C .55 .61 .45 .52 .18 .52 C .46 .52 .58 .44 .58 .28 C .58 .12 .48 .05 .34 .05 L .15 .10 C .23 .05 .25 -.07 .25 -.21 D .12 .11 1.5-2 M .45 .05 C .45 -.12 .52 -.19 .68 -.13 / like the digit 3 with a small knob at the left foot, and two short tails below the line
116AC / G D 1.00 .72 1.2 D 1.00 .21 1.2 / two dots, one above the other
116AE / G T 0 .52 M .07 -.14 L .07 .92 C .07 1.15 .18 1.26 .35 1.26 C .54 1.26 .65 1.15 .65 .95 / the vowel sign i, before the letter: a long stem whose top bends over to the right in a big arch above the letter
116AF / G T .56 M .48 .96 C .48 1.15 .58 1.26 .77 1.26 C .95 1.26 1.06 1.15 1.06 .92 L 1.06 -.14 / the vowel sign ii, after the letter: a long stem whose top bends over to the left in a big arch above the letter
116B8 / G M .06 .92 L .95 .92 M .13 .92 L .13 .05 M .39 .92 L .39 .41 C .39 .28 .46 .22 .58 .22 C .75 .22 .88 .28 .88 .44 M .88 .92 L .88 .05 / a bar along the top with three stems; the two at the right are joined by a cup
116B9 / G D .13 .52 1.5 / a thick dot at half height
116C0 / G D .13 .50 1.5 / a thick dot at half height, for zero
116C1 / G M .62 .05 L .62 .52 C .62 .75 .51 .86 .34 .86 C .15 .86 .06 .73 .06 .48 C .06 .19 .09 .05 .24 .05 C .32 .05 .37 .10 .37 .19 C .37 .32 .26 .38 .09 .38 / a tall arch whose left foot curls into a ring inside
116C2 / G M .29 .83 C .54 .90 .67 .82 .67 .68 C .67 .56 .57 .50 .38 .50 C .62 .50 .72 .41 .72 .27 C .72 .13 .60 .05 .43 .05 C .26 .05 .14 .12 .05 .25 / like the digit 3 whose foot swings up to the left
116C3 / G M .12 .83 C .37 .90 .49 .82 .49 .69 C .49 .58 .40 .52 .18 .52 C .45 .52 .56 .42 .56 .28 C .56 .13 .43 .05 .23 .05 C .12 .05 .06 .09 .06 .17 C .06 .24 .12 .28 .21 .28 C .35 .28 .42 .12 .46 -.12 / like the digit 3 whose foot closes into a ring crossed by a short tail
116C4 / G M .07 .90 C .07 .47 .54 .55 .54 .22 C .54 .12 .45 .05 .32 .05 C .18 .05 .09 .12 .09 .22 C .09 .55 .57 .47 .57 .90 / a ring at the foot whose two sides cross above it and go up like open arms
116C5 / G M .07 .90 C .07 .62 .15 .48 .31 .48 C .48 .48 .58 .59 .58 .76 M .58 .90 L .58 .05 / like the digit 4 with a round cup
116C6 / G M .04 .36 C .31 .27 .55 .47 .55 .68 C .55 .80 .50 .86 .39 .86 C .28 .86 .23 .80 .23 .70 C .23 .45 .65 .38 .65 .05 / a loop at the top whose ends cross, one going to the lower left and one down to the lower right
116C7 / G M .38 .05 L .38 .64 C .38 .78 .33 .85 .22 .85 C .12 .85 .06 .78 .06 .67 C .06 .56 .13 .51 .25 .51 L .38 .52 / like the digit 9 with a straight stem
116C8 / G M .50 .77 C .45 .82 .38 .85 .29 .85 C .15 .85 .08 .78 .08 .68 C .08 .47 .52 .53 .52 .25 C .52 .12 .43 .05 .28 .05 C .17 .05 .09 .08 .05 .17 / like Latin S
116C9 / G M .45 .86 C .18 .78 .06 .59 .06 .33 C .06 .15 .17 .05 .34 .05 C .46 .05 .52 .12 .52 .22 C .52 .32 .46 .38 .37 .38 C .28 .38 .22 .32 .22 .24 C .22 .16 .26 .10 .34 .05 / like the digit 6 with a small ring inside its foot
""")
MARKS_ = {
    0x116AB: ("top", "D 0 .13 1.1", "the sign for a nasal sound: a dot above"),
    0x116AD: ("top", "M .16 .04 L .33 .4", "the vowel sign aa: a stroke above at the right that leans to the right"),
    0x116B0: ("bot", "M -.3 -.06 C -.16 -.14 .16 -.14 .3 -.06", "the vowel sign u: a shallow cup below"),
    0x116B1: ("bot", "M -.3 -.06 C -.16 -.14 .16 -.14 .3 -.06 M -.3 -.27 C -.16 -.35 .16 -.35 .3 -.27", "the vowel sign uu: two shallow cups below"),
    0x116B2: ("top", "M -.24 .1 L .24 .1", "the vowel sign e: a bar above"),
    0x116B3: ("top", "M -.24 .07 L .24 .07 M -.24 .29 L .24 .29", "the vowel sign ai: two bars above"),
    0x116B4: ("top", "M -.33 .06 C -.33 .28 0 .28 0 .06 C 0 .28 .33 .28 .33 .06", "the vowel sign o: two small arches side by side above"),
    0x116B5: ("top", "M -.33 .06 C -.33 .28 0 .28 0 .06 C 0 .28 .33 .28 .33 .06 M -.33 .38 C -.33 .6 0 .6 0 .38 C 0 .6 .33 .6 .33 .38", "the vowel sign au: two rows of two small arches above"),
    0x116B6: ("top", "M -.17 .42 L .2 .12", "the sign that takes the vowel away: a stroke above that falls to the right"),
    0x116B7: ("bot", "D 0 -.13 1.1", "a dot below"),
}
ABOUT = "Takri letters stand on the line and are as tall as capitals. Some have a bar along the top, but the bars do not join. Vowel signs stand above, below, before or after the letter."
alphabet(globals(), FORMS, words=NOTES, bold=0.72, depth=0.35, marks=MARKS_, pairs=lambda a, b: False, stack=(0x116B6, [0x116A3, 0x116A4], 0.55, {0x116A3: "G M .42 .94 C .16 .86 .06 .62 .06 .44 C .06 .2 .2 .06 .42 .06 C .68 .06 .86 .26 1.0 .56", 0x116A4: "G M .72 .98 C .74 .74 .6 .5 .34 .5 C .16 .5 .06 .58 .06 .7 C .06 .84 .2 .9 .4 .88 C .7 .84 .9 .6 1.1 .3"}))
METRICS = (1410, -480)
_l = [chr(u) for u in FORMS]
_words = " ".join("".join(_l[(i * a + b) % len(_l)] for a, b in ((1, 0), (7, 3), (5, 1), (3, 2))[:2 + i % 3]) for i in range(len(_l)))
_m = [chr(u) for u in MARKS_]; _c = [chr(u) for u in range(0x1168A, 0x116AB)]; _words += " " + " ".join(l + m for l in _c for m in _m) + " " + " ".join(l + chr(v) for l in _c for v in (0x116AC, 0x116AE, 0x116AF)) + " " + " ".join(l + chr(0x116B6) + r for l in _c for r in "𑚣𑚤") + " " + " ".join(chr(u) + chr(0x116AB) for u in range(0x11680, 0x1168A))
QA = dict(
    code="Takr", ocr=None, letters=[c for c in _l if c not in "𑚬𑚮𑚯"], words=_words, ref="𑚊", marks=_m, joined=False,
    trusted=["npm/noto-sans-takri"], pointed=_words, room=(-800, 1830), touch="[𑚮𑚯]", bases=[chr(u) for u in range(0x1168A, 0x116AB)])
GALLERY = ("South Asia", None, "𑚔𑚭𑚊𑚤𑚯")
ACCEPTED = {"a sharp corner in bold, drawn like the corners of Arbux Sans's Z, N and M": "𑚐𑚝"}      # looked at zoomed in (qa_zoom.py)
