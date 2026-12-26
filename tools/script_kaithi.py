"""Arbux Kaithi: original drawings for Bhojpuri, Magahi and other languages of northern India, in the script of clerks and letter writers. A preview until native readers approve it.

Plain uprights with bowls and loops, without a line along the top. Drawn with tools/alphabet.py. What every character must look like: docs/scripts/kaithi.txt.
"""
import re
from alphabet import K, Mark, alphabet, draw, table

SCRIPT = dict(tag="kthi", lang="bho-Kthi")
FORMS, NOTES = table("""
11082 / G D 1.05 .75 1.3 D 1.05 .27 1.3 / the sign for a final h, after the letter: two dots, one above the other
11083 / G W .85 M .03 .40 C .27 .48 .46 .62 .46 .79 C .46 .90 .40 .95 .31 .95 C .22 .95 .15 .88 .15 .79 C .15 .62 .35 .45 .54 .31 M .22 .13 L .72 .42 M .74 .93 L .74 .05 / a loop whose two ends cross and part to the left and right, over a slanting bar, joined to an upright
11084 / G W .85 M .03 .40 C .27 .48 .46 .62 .46 .79 C .46 .90 .40 .95 .31 .95 C .22 .95 .15 .88 .15 .79 C .15 .62 .35 .45 .54 .31 M .22 .13 L .72 .42 M .74 .93 L .74 .05 M 1.17 .93 L 1.17 .05 / the letter a with a second upright after it
11085 / G M .47 .95 C .25 .96 .15 .88 .15 .75 C .15 .52 .58 .54 .58 .27 C .58 .12 .45 .05 .31 .05 C .15 .05 .06 .11 .06 .20 C .06 .29 .12 .35 .21 .35 C .41 .35 .49 .00 .57 -.25 / a tall letter like Latin S whose foot ends in a loop with a tail below the line
11086 / G M .47 .95 C .25 .96 .15 .88 .15 .75 C .15 .52 .58 .54 .58 .27 C .58 .12 .45 .05 .31 .05 C .15 .05 .06 .11 .06 .20 C .06 .29 .12 .35 .21 .35 C .41 .35 .49 .00 .57 -.25 M .47 .95 C .27 1.02 .21 1.13 .21 1.25 C .21 1.41 .32 1.45 .42 1.45 C .49 1.45 .55 1.42 .58 1.34 / the letter i with a curl on top that opens to the right
11087 / G M .15 .88 C .22 .93 .29 .94 .37 .94 C .52 .94 .58 .85 .58 .76 C .58 .59 .45 .55 .22 .50 M .45 .55 C .57 .50 .63 .39 .63 .28 C .63 .13 .52 .05 .40 .05 C .23 .05 .12 .15 .05 .30 / like the digit 3 with a slanting middle
11088 / G M .15 .88 C .22 .93 .29 .94 .37 .94 C .52 .94 .58 .85 .58 .76 C .58 .59 .45 .55 .22 .50 M .45 .55 C .57 .50 .63 .39 .63 .28 C .63 .13 .52 .05 .40 .05 C .23 .05 .12 .15 .05 .30 M .48 .53 C .60 .60 .68 .62 .75 .62 C .92 .62 1.00 .50 1.00 .36 C 1.00 .23 .95 .13 .91 .02 / the letter u with an arch to the right from its middle that hangs down
11089 / G M .06 .93 L .06 .58 C .06 .19 .23 .00 .75 -.18 M .06 .57 C .17 .44 .29 .36 .42 .36 C .55 .36 .60 .44 .60 .58 L .60 .93 / a cup whose left stem runs on in a long tail to the lower right
1108A / G M .12 .93 L .12 .58 C .12 .19 .29 .00 .81 -.18 M .12 .57 C .23 .44 .35 .36 .48 .36 C .62 .36 .66 .44 .66 .58 L .66 .93 M .02 1.44 L .68 1.18 / the letter e with a slanting bar above
1108B / G W .85 M .03 .40 C .27 .48 .46 .62 .46 .79 C .46 .90 .40 .95 .31 .95 C .22 .95 .15 .88 .15 .79 C .15 .62 .35 .45 .54 .31 M .22 .13 L .72 .42 M .74 .93 L .74 .05 M 1.17 .93 L 1.17 .05 M .48 1.44 L 1.16 1.18 / the letter a with a second upright after it and a slanting bar above
1108C / G W .8 M .03 .40 C .27 .48 .46 .62 .46 .79 C .46 .90 .40 .95 .31 .95 C .22 .95 .15 .88 .15 .79 C .15 .62 .35 .45 .54 .31 M .22 .13 L .72 .42 M .74 .93 L .74 .05 M 1.17 .93 L 1.17 .05 M .45 1.44 L 1.15 1.18 C 1.13 1.35 1.00 1.52 .80 1.63 / the letter a with a second upright after it and a hooked angle above
1108D / G M .56 .62 C .46 .69 .37 .72 .28 .72 C .14 .72 .07 .63 .07 .53 C .07 .41 .15 .33 .26 .33 C .40 .33 .50 .41 .56 .48 C .65 .61 .74 .65 .82 .65 C .94 .65 1.00 .56 1.00 .45 C 1.00 .33 .96 .24 .92 .14 M .56 .93 L .56 .05 / an upright through the middle, with a loop on the left and an arch on the right that hangs down
1108E / G W .85 M .06 .94 L .06 .65 C .06 .48 .14 .40 .26 .40 C .38 .40 .46 .46 .46 .59 L .46 .94 M .46 .59 C .46 .46 .55 .40 .65 .40 C .76 .40 .84 .47 .88 .55 M .88 .94 L .88 .05 / two cups side by side joined to an upright
1108F / G M .29 .97 C .38 .82 .45 .67 .45 .48 C .45 .33 .38 .27 .29 .27 C .19 .27 .12 .35 .05 .45 M .73 .94 L .73 .05 / a hook like Latin J, and an upright after it
11090 / G M .40 .95 C .18 .96 .09 .88 .09 .78 C .09 .65 .18 .60 .31 .60 L .44 .61 M .29 .60 C .14 .59 .06 .50 .06 .39 C .06 .27 .17 .21 .32 .21 C .48 .21 .60 .24 .67 .32 M .67 .94 L .67 .05 / two bows open at the right, the lower one joined to an upright
11091 / G M .22 .98 C .11 .77 .06 .58 .06 .41 C .06 .19 .19 .05 .43 .05 C .62 .05 .70 .15 .70 .30 C .70 .46 .54 .54 .42 .59 L .55 .98 / a tall bowl whose right side turns in and goes up in a second stem
11092 / G M .17 .96 C .28 .87 .32 .81 .32 .73 C .32 .58 .17 .50 .06 .45 C .15 .31 .27 .26 .38 .26 C .50 .26 .60 .30 .66 .38 M .66 .94 L .66 .05 / a hook that turns back at a point into a bowl, joined to an upright
11093 / G W .85 M .38 .95 C .17 .96 .08 .87 .08 .75 C .08 .62 .17 .54 .29 .54 L .39 .55 M .27 .54 C .14 .52 .06 .41 .06 .28 C .06 .13 .17 .05 .35 .05 C .69 .05 .98 .38 .98 .65 C .98 .85 .90 .94 .78 .94 C .66 .94 .59 .85 .59 .69 C .59 .42 .80 .23 1.01 .03 / two bows open at the right whose foot runs up into a tall loop that crosses itself
11094 / G M .07 .94 L .07 .35 C .07 .21 .14 .14 .25 .14 C .37 .14 .44 .21 .44 .35 L .44 .69 C .44 .86 .51 .94 .62 .94 C .75 .94 .82 .85 .82 .69 L .82 .05 / a cup that runs on into an arch
11095 / G W .85 M .66 .95 C .42 .95 .31 .85 .31 .72 C .31 .59 .40 .53 .52 .53 L .71 .54 M .52 .53 C .37 .52 .31 .42 .31 .31 C .31 .16 .40 .08 .55 .08 C .65 .08 .74 .11 .82 .15 M .45 .53 C .19 .47 .05 .31 .05 .10 C .05 -.14 .25 -.28 .49 -.28 C .62 -.28 .72 -.25 .82 -.21 / two bows open at the right, with a bigger bow round the lower one that goes below the line
11096 / G M .05 .74 C .12 .80 .19 .83 .28 .83 C .45 .83 .52 .72 .52 .55 C .52 .38 .43 .28 .28 .28 C .18 .28 .10 .32 .04 .39 M .53 .52 C .63 .52 .71 .52 .80 .53 M .80 .93 L .80 .05 / a round bow open at the left, joined by a short bar to an upright
11097 / G M .44 .93 L .44 .81 C .44 .59 .06 .50 .06 .28 C .06 .13 .18 .05 .34 .05 C .50 .05 .63 .13 .73 .22 / a short stem that swings left into a bow open at the upper right
11098 / G W .8 M .50 .95 C .28 .96 .18 .87 .18 .75 C .18 .50 .64 .52 .64 .27 C .64 .12 .52 .05 .37 .05 C .17 .05 .06 .13 .06 .25 C .06 .35 .12 .39 .19 .39 C .25 .39 .28 .37 .31 .32 / a letter like Latin S whose foot curls in at the left
11099 / G M .55 .95 C .29 .96 .18 .85 .18 .72 C .18 .59 .25 .52 .38 .52 C .48 .52 .54 .53 .60 .53 C .69 .52 .73 .41 .73 .30 C .73 .15 .63 .05 .46 .05 C .27 .05 .14 .19 .05 .36 / like the digit 5 without its top bar
1109A / G M .55 .95 C .29 .96 .18 .85 .18 .72 C .18 .59 .25 .52 .38 .52 C .48 .52 .54 .53 .60 .53 C .69 .52 .73 .41 .73 .30 C .73 .15 .63 .05 .46 .05 C .27 .05 .14 .19 .05 .36 D .44 -.24 1.2 / the letter dda with a dot below
1109B / G M .45 .93 L .45 .81 C .45 .59 .07 .50 .07 .28 C .07 .13 .23 .05 .40 .05 C .63 .05 .78 .14 .78 .28 C .78 .39 .70 .44 .60 .44 C .48 .44 .42 .36 .42 .25 C .42 .16 .46 .09 .54 .06 / a short stem that swings left into a wide bow, whose right end curls in to a ring
1109C / G M .45 .93 L .45 .81 C .45 .59 .07 .50 .07 .28 C .07 .13 .23 .05 .40 .05 C .63 .05 .78 .14 .78 .28 C .78 .39 .70 .44 .60 .44 C .48 .44 .42 .36 .42 .25 C .42 .16 .46 .09 .54 .06 D .38 -.24 1.2 / the letter ddha with a dot below
1109D / G W .85 M .06 .93 L .06 .05 M .46 .93 L .46 .05 M .06 .50 L .86 .50 M .86 .93 L .86 .05 / three uprights joined by a bar across the middle
1109E / G M .20 .18 C .12 .31 .07 .41 .07 .52 C .07 .77 .38 .85 .61 .92 M .61 .93 L .61 .05 / a bow from the top of an upright that falls to the left and ends at a slant
1109F / G M .67 .38 C .58 .28 .50 .27 .40 .27 C .27 .27 .15 .35 .06 .45 C .23 .54 .42 .64 .42 .79 C .42 .90 .37 .95 .28 .95 C .19 .95 .14 .88 .14 .80 C .14 .72 .18 .65 .26 .59 M .67 .93 L .67 .05 / a small loop at the top that turns back at a point into a bowl, joined to an upright
110A0 / G M .44 .95 C .19 .96 .08 .87 .08 .75 C .08 .62 .17 .54 .29 .53 L .48 .54 M .28 .53 C .14 .52 .07 .41 .07 .28 C .07 .13 .17 .05 .32 .05 C .42 .05 .50 .08 .58 .13 / like the digit 3 turned to face right
110A1 / G M .17 .98 L .37 .64 C .14 .64 .06 .55 .06 .45 C .06 .33 .17 .26 .34 .26 C .48 .26 .59 .29 .66 .36 M .66 .93 L .66 .05 / a slanting stroke that turns back into a bowl, joined to an upright
110A2 / G M .70 .92 C .35 .81 .07 .64 .07 .41 C .07 .30 .13 .24 .22 .24 C .32 .24 .38 .30 .38 .40 C .38 .51 .31 .57 .22 .63 M .70 .93 L .70 .05 / a bow from the top of an upright that falls to the left and ends in a loop
110A3 / G M .06 .93 L .06 .59 C .06 .44 .15 .36 .28 .36 C .38 .36 .48 .42 .55 .50 M .55 .93 L .55 .05 / a cup joined to an upright
110A4 / G W .7 M .78 .54 C .54 .56 .20 .64 .20 .82 C .20 .90 .27 .94 .35 .94 C .45 .94 .53 .87 .53 .76 C .53 .58 .23 .44 .08 .34 C .23 .15 .42 .01 .65 .01 C .82 .01 .91 .06 .91 .16 C .91 .25 .84 .30 .75 .30 C .66 .30 .61 .24 .61 .16 C .61 .08 .65 .04 .71 .02 M .78 .93 L .78 .54 / a loop at the top, tied to a short upright, that turns back at a point into a bowl whose right end curls in to a ring
110A5 / G M .47 .82 C .40 .85 .36 .86 .32 .86 C .15 .86 .07 .73 .07 .58 C .07 .41 .18 .32 .37 .32 C .48 .32 .58 .35 .65 .41 M .65 .93 L .65 .05 / a round bow open at the right, joined to an upright
110A6 / G M .02 .89 L .27 .95 C .38 .81 .45 .62 .45 .42 C .45 .28 .38 .22 .28 .22 C .18 .22 .12 .28 .12 .39 C .12 .65 .42 .79 .74 .92 M .75 .93 L .75 .05 / a loop below, whose left end goes up to a short bar and whose right end joins the top of an upright
110A7 / G M .05 .97 C .19 .81 .35 .62 .35 .45 C .35 .32 .28 .25 .20 .25 C .11 .25 .05 .32 .05 .41 C .05 .65 .42 .65 .65 .93 M .65 .93 L .65 .05 / a loop below, whose left end goes up free and whose right end joins the top of an upright
110A8 / G M .20 .96 C .28 .90 .32 .82 .32 .76 C .32 .62 .06 .58 .06 .44 C .06 .31 .17 .25 .32 .25 C .45 .25 .55 .28 .62 .35 D .25 -.07 1.1 M .62 .93 L .62 .05 / a hook that swings left into a bowl, joined to an upright, with a dot below
110A9 / G M .05 .55 L .48 .93 M .48 .93 L .48 .05 / an upright with a slanting stroke from its top to the lower left, like the digit 1
110AA / G O .38 .50 .32 .44 M .08 .42 C .25 .50 .52 .50 .69 .42 / a tall ring with a curved bar across it
110AB / G M .47 .82 C .40 .85 .36 .86 .32 .86 C .15 .86 .07 .73 .07 .58 C .07 .41 .18 .32 .37 .32 C .48 .32 .58 .35 .65 .41 D .37 -.05 1.1 M .65 .94 L .65 .05 / a round bow open at the right, joined to an upright, with a dot below
110AC / G W .85 M .77 .41 C .46 .47 .15 .64 .15 .81 C .15 .90 .22 .94 .32 .94 C .42 .94 .50 .86 .50 .75 C .50 .54 .35 .39 .11 .37 D .11 .37 1.4 M .25 .38 L .48 .05 M .77 .94 L .77 .05 / a loop at the top, one end tied to an upright and the other in a knob at the left, with a slanting leg
110AD / G M .06 .94 L .06 .59 C .06 .45 .15 .38 .28 .38 C .38 .38 .48 .44 .55 .50 M .07 .93 L .55 .48 M .55 .94 L .55 .05 / a cup joined to an upright, with a slanting stroke across it
110AE / G W .85 M .05 .88 C .12 .92 .19 .95 .27 .95 C .43 .95 .52 .84 .52 .70 C .52 .52 .38 .42 .11 .45 D .11 .45 1.4 M .26 .42 L .48 .05 M .47 .53 C .58 .48 .71 .48 .85 .50 M .85 .94 L .85 .05 / a hook that ends in a knob at the left with a slanting leg, joined by a short bar to an upright
110AF / G M .45 .95 C .22 .96 .12 .87 .12 .76 C .12 .67 .17 .60 .25 .57 M .28 .35 C .32 .29 .38 .28 .43 .28 C .54 .28 .60 .35 .60 .44 C .60 .56 .49 .61 .38 .61 C .19 .61 .06 .48 .06 .30 C .06 .12 .23 .02 .48 -.10 / a small bow over a bigger one that curls in at the right and runs down in a tail to the lower right
110B0 / G M 1.08 .93 L 1.08 .05 / the vowel sign aa, after the letter: an upright
110B1 / G T 0 .55 M .06 .05 L .06 1.08 C .06 1.38 .20 1.49 .40 1.49 C .65 1.49 .85 1.36 1.01 1.22 / the vowel sign i, before the letter: a stem whose top bends over the letter in a long arch
110B2 / G T .24 M .71 1.16 C .66 1.22 .65 1.27 .65 1.33 C .65 1.44 .72 1.49 .85 1.49 C 1.02 1.49 1.08 1.38 1.08 1.15 L 1.08 .05 / the vowel sign ii, after the letter: a stem whose top bends back over the letter in a curl
110B7 / G T .6 M .42 1.50 L 1.10 1.23 M 1.08 .93 L 1.08 .05 / the vowel sign o, after the letter: an upright, and a slanting bar above the letter
110B8 / G T .6 M .40 1.50 L 1.08 1.23 C 1.06 1.39 .94 1.56 .74 1.68 M 1.07 .93 L 1.07 .05 / the vowel sign au, after the letter: an upright, and a hooked angle above the letter
110BB / G O .28 .51 .22 .22 / the abbreviation sign: a small ring in the middle of the height
110BC / G M .71 .88 C .35 .72 .07 .52 .07 .25 C .07 .12 .13 .06 .22 .06 C .32 .06 .39 .13 .39 .22 C .39 .34 .31 .41 .22 .46 M .72 .88 L .72 .42 C .72 .15 .81 .06 .98 .06 L 1.59 .06 / the sign for a list: a loop tied to a stem whose foot runs on in a long bar to the right
110BD / G M .71 .88 C .35 .72 .07 .52 .07 .25 C .07 .12 .13 .06 .22 .06 C .32 .06 .39 .13 .39 .22 C .39 .34 .31 .41 .22 .46 M .72 .88 L .72 .42 C .72 .15 .81 .06 .98 .06 L 1.05 .06 / the number sign: a loop tied to a stem with a foot to the right, before the digits
110BE / G M .05 .52 L .81 .52 / the section mark: a bar in the middle of the height
110BF / G M .05 .62 L .81 .62 M .05 .36 L .81 .36 / the double section mark: two bars, one above the other
110C0 / G M .05 1.02 L .05 .00 / the full stop: an upright
110C1 / G M .06 1.02 L .06 .00 M .41 1.02 L .41 .00 / the double full stop: two uprights
110CD / G M .71 1.32 C .35 1.17 .07 .97 .07 .69 C .07 .56 .13 .51 .22 .51 C .32 .51 .39 .58 .39 .67 C .39 .78 .31 .85 .22 .91 M .72 1.32 L .72 .87 C .72 .60 .81 .51 .98 .51 L 1.05 .51 / the raised number sign: the number sign standing high
""")
MARKS_ = {
    0x11080: ("top", "M -.3 .4 C -.27 .2 -.15 .08 0 .08 C .15 .08 .27 .2 .3 .4 D 0 .42 1.1", "the nasal sign: a cup above with a dot in it"),
    0x11081: ("top", "D 0 .13 1.2", "the sign for ng: a dot above"),
    0x110B3: ("bot", "M -.3 -.14 C -.22 -.28 -.1 -.35 .02 -.35 C .16 -.35 .24 -.28 .24 -.19 C .24 -.09 .16 -.05 .04 -.05", "the vowel u: a cup below whose right side curls in"),
    0x110B4: ("bot", "M .0 -.33 C -.12 -.34 -.19 -.29 -.19 -.19 C -.19 -.1 -.12 -.05 -.02 -.05 C .17 -.05 .26 -.2 .34 -.41", "the vowel uu: a small arch below whose left side curls in"),
    0x110B5: ("top", "M -.33 .34 L .3 .08", "the vowel e: a slanting bar above"),
    0x110B6: ("top", "M -.36 .32 L .3 .08 C .28 .26 .16 .42 -.02 .54", "the vowel ai: a hooked angle above"),
    0x110B9: ("bot", "M -.1 -.08 L .28 -.32", "the sign that takes the vowel away: a short slanting stroke below"),
    0x110BA: ("bot", "D 0 -.14 1.1", "the dot below that changes a letter for borrowed sounds"),
    0x110C2: ("bot", "M .04 -.05 C -.12 -.05 -.2 -.12 -.2 -.23 C -.2 -.35 -.1 -.4 .04 -.4 C .15 -.4 .23 -.35 .29 -.27", "the vowel sign for vocalic r: a small letter like Latin c below"),
}
ABOUT = "Kaithi letters stand on the line and are as tall as capitals, without a line along the top. Many end in an upright at the right. Vowel signs stand above, below, before or after the letter."
alphabet(globals(), FORMS, words=NOTES, bold=0.8, high=0.95, depth=0.35, marks=MARKS_, pairs=lambda a, b: False, stack=(0x110B9, [0x110A9], 0.55, {0x110A9: "M 0 0 L .75 .62"}))
FEATURES, LETTERS, MARKS, TUCK, anchors, zone = globals()["FEATURES"], globals()["LETTERS"], globals()["MARKS"], globals()["TUCK"], globals()["anchors"], globals()["zone"]      # made by alphabet() above
GALLERY = ("South Asia", None, "𑂍𑂶𑂟𑂲")
METRICS = (1410, -560)
# Joined letters. A letter with an upright at its right loses it before another letter; r before a letter is a curl above it, and r after a letter is a slanting stroke at its foot.
_stem = {u: m[1] for u, t in FORMS.items() if 0x1108D <= u < 0x110B0 for m in [re.search(r" M (\S+) \S+ L \1 \S+$", t)] if m}
HALF = [u for u in _stem if u not in (0x1108D, 0x110A4, 0x110A9)]
RA = {u: (.12, -.14) if u in (0x1108F, 0x11090, 0x11092, 0x11096, 0x1109E, 0x1109F, 0x110A1, 0x110A6, 0x110A7) else (.3, .02) for u in _stem if u not in (0x1109D, 0x110A4, 0x110A8, 0x110A9, 0x110AB, 0x110AC, 0x110AE)}
_n = "uni{:04X}".format; _anchors, _zone = anchors, zone
for _u in HALF:
    LETTERS[_n(_u) + ".half"] = (None, lambda P, t=FORMS[_u][:FORMS[_u].rindex(" M ")]: (draw(K(P, P.cap * 0.95), t, 0.8), {})); TUCK[_n(_u) + ".half"] = (0, .1)
for _u, (_a, _b) in RA.items():
    LETTERS[_n(_u) + ".ra"] = (None, lambda P, t=f"{FORMS[_u]} M {_stem[_u]} {_a} L {float(_stem[_u]) - .42:.2f} {_b}": (draw(K(P, P.cap * 0.95), t, 0.8), {}))
MARKS["uni110A9.reph"] = (None, "top", lambda P: draw(Mark(P), "M .02 -.02 C -.13 .06 -.18 .14 -.18 .24 C -.18 .36 -.09 .42 .02 .42 C .11 .42 .17 .38 .22 .32", 0.8))
anchors = lambda name, P, st, given: _anchors(name.split(".")[0], P, st, given)
zone = lambda name, P: _zone(name.split(".")[0], P)
_all = "[" + " ".join(_n(u) for u in range(0x1108D, 0x110B0)) + "]"
FEATURES = "feature nukt {\n sub uni11099 uni110BA by uni1109A; sub uni1109B uni110BA by uni1109C; sub uni110A5 uni110BA by uni110AB;\n} nukt;\n" + f"feature rphf {{\n sub uni110A9' uni110B9' {_all} by uni110A9.reph;\n}} rphf;\nfeature rkrf {{\n" + "".join(f" sub {_n(u)} uni110B9 uni110A9 by {_n(u)}.ra;\n" for u in RA) + "} rkrf;\n" + FEATURES + "feature half {\n" + "".join(f" sub {_n(u)}' uni110B9' {_all} by {_n(u)}.half;\n" for u in HALF) + "} half;\n"
_l = [chr(u) for u in FORMS]
_words = " ".join("".join(_l[(i * a + b) % len(_l)] for a, b in ((1, 0), (7, 3), (5, 1), (3, 2))[:2 + i % 3]) for i in range(len(_l)))
_m = [chr(u) for u in MARKS_]; _c = [chr(u) for u in range(0x1108D, 0x110B0)]; _h = "𑂹"; _words += " " + " ".join(l + m for l in _c for m in _m) + " " + " ".join(l + chr(v) for l in _c for v in (0x110B0, 0x110B1, 0x110B2, 0x110B7, 0x110B8, 0x11082))
_words += " " + " ".join(a + _h + b for a in _c for b in "𑂍𑂞𑂨𑂮𑂩") + " " + " ".join("𑂩" + _h + b for b in _c) + " " + " ".join(a + _h + "𑂩" + v for a in _c for v in "𑂰𑂱𑂳𑂵")
QA = dict(
    code="Kthi", ocr=None, letters=[c for c in _l if c not in "𑂂𑂰𑂱𑂲𑂷𑂸"], words=_words, ref="𑂣", marks=_m, joined=False,
    trusted=["npm/noto-sans-kaithi"], pointed=_words, room=(-1000, 1730), bases=_c, touch="(?<![𑂍-𑂯])[𑂱𑂲𑂷𑂸]|𑂱(?![𑂍-𑂯])|𑂩𑂹.𑂱")
ACCEPTED = {"a sharp corner in bold, drawn like the corners of Arbux Sans's Z, N and M": "𑂡𑂧𑂩", "where two strokes meet": "𑂈𑂞𑂢𑂬𑂮𑂯𑂭", "small second and joined letters: a corner or a curl where two strokes meet, looked at one by one": "uni110A1.half uni110AC.half uni110AD.half uni110AE.half uni1109E.ra uni110A1.ra uni110A2.ra uni110A7.ra".split()}      # looked at zoomed in (qa_zoom.py)
