"""Arbux Brahmi: original drawings for Brahmi, the oldest script of India that is read today: the edicts of Ashoka, about 250 BC. A preview until native readers approve it.

Plain stems, bars, rings and bowls. For specialists. Drawn with tools/alphabet.py. What every character must look like: docs/scripts/brahmi.txt.
"""
from alphabet import K, Grid, Mark, draw, alphabet, table

SCRIPT = dict(tag="brah", lang="pra-Brah")
GALLERY = ('South Asia', None, None)
FORMS, NOTES = table("""
11000 / G D .08 .77 1.2 / the nasal sign candrabindu: a dot after the letter, at the upper right
11002 / G D .08 .77 1.2 D .08 .11 1.2 / the sign for a final h: two dots after the letter, one above the other
11003 / G W .8 M .08 .82 L .69 .82 L .08 .06 L .69 .06 L .08 .82 / an hourglass: two triangles that meet at their points
11004 / G W .75 O .43 .48 .37 .42 M .18 .77 L .68 .18 M .68 .77 L .18 .18 / a ring with a cross like Latin X inside
11005 / G M .52 .94 L .52 .06 M .06 .94 C .06 .68 .17 .50 .34 .50 L .52 .50 M .34 .50 C .17 .50 .06 .32 .06 .06 / a stem with a bracket like a small K turned round at its left
11006 / G M .52 .94 L .52 .06 M .06 .94 C .06 .68 .17 .50 .34 .50 L .77 .50 M .34 .50 C .17 .50 .06 .32 .06 .06 / the letter a with a short bar to the right of its stem
11007 / G D .08 .79 1.6-2 D .46 .45 1.6-2 D .08 .10 1.6-2 / three dots in a triangle that points to the right
11008 / G M .38 .94 L .38 .06 D .08 .50 1.6-2 D .68 .50 1.6-2 / a stem with a dot at each side
11009 / G M .06 .94 L .06 .06 L .45 .06 / like Latin capital L
1100A / G M .06 .94 L .06 .06 L .45 .06 M .06 .38 L .45 .38 / like Latin capital L with a second bar above its foot
1100B / G M .09 .74 L .62 .06 M .62 .74 L .08 .06 / like Latin X, a little lower than the other letters
1100C / G M .62 .74 L .08 .06 M .09 .74 L .51 .18 C .60 .05 .72 .05 .80 .17 / like Latin X whose right foot turns up in a hook
1100D / G M .06 .68 C .06 .86 .15 .94 .29 .94 C .43 .94 .52 .85 .52 .71 C .52 .52 .40 .43 .31 .32 C .23 .23 .22 .18 .23 .15 C .28 .03 .45 .05 .54 .18 / like the digit 2 with a round foot that turns up
1100E / G M .06 .68 C .06 .86 .15 .94 .29 .94 C .43 .94 .52 .85 .52 .71 C .52 .52 .40 .43 .31 .32 C .23 .23 .22 .18 .23 .15 C .28 .03 .45 .05 .54 .18 M .48 .54 L .71 .40 / like the digit 2 with a round foot that turns up, and a short stroke at the right of its middle
1100F / G M .39 .94 L .06 .06 L .72 .06 L .39 .94 / a tall triangle
11010 / G M .45 .94 L .12 .06 L .78 .06 L .45 .94 M .45 .94 L .09 .94 / a tall triangle with a bar to the left from its top
11011 / G M .06 .94 L .29 .94 L .29 .06 L .68 .06 / a stem with a bar to the left at its top and a bar to the right at its foot
11012 / G M .06 .94 L .29 .94 L .29 .06 L .68 .06 M .29 .38 L .68 .38 / a stem with a bar to the left at its top and two bars to the right at its foot
11013 / G M .44 .94 L .44 .06 M .06 .52 L .82 .52 / a cross
11014 / G M .06 .69 C .06 .86 .15 .94 .30 .94 C .48 .94 .55 .83 .55 .66 L .55 .06 / a stem that bends over to the left at the top and ends in a hook
11015 / G M .06 .06 L .39 .94 L .72 .06 / like Latin capital A without its bar
11016 / G M .06 .94 L .06 .32 C .06 .14 .15 .06 .28 .06 L .52 .06 C .68 .06 .75 .15 .75 .32 M .41 .06 L .41 .34 / a tall stem that runs into a bowl with a short stem in it
11017 / G M .45 .94 L .06 .94 L .06 .06 L .45 .06 / a square bracket open to the right
11018 / G M .48 .94 L .48 .06 L .32 .06 C .15 .06 .06 .14 .06 .25 C .06 .35 .15 .43 .32 .43 L .48 .43 / a stem with a round room at the left of its foot, like Latin d
11019 / G W .85 O .38 .34 .32 .28 M .38 .94 L .38 .06 / a ring crossed by a stem that rises above it
1101A / G M .46 .94 L .32 .94 C .15 .94 .06 .85 .06 .73 C .06 .60 .17 .51 .34 .51 L .45 .51 M .34 .51 C .17 .51 .06 .40 .06 .28 C .06 .14 .15 .06 .32 .06 L .46 .06 / like Latin capital E with round corners
1101B / G M .06 .94 L .06 .06 M .54 .94 L .54 .72 C .54 .57 .45 .49 .31 .49 C .20 .49 .11 .52 .06 .60 / a stem with a cup at its right that rises to the top
1101C / G M .06 .94 L .28 .94 L .28 .06 M .28 .63 C .34 .65 .40 .66 .46 .66 C .60 .66 .67 .57 .67 .45 L .67 .29 / like Latin h with a bar to the left at its top
1101D / G M .46 .94 C .22 .94 .06 .75 .06 .50 C .06 .25 .22 .06 .46 .06 / like Latin capital C
1101E / G O .48 .50 .42 .44 / a large ring
1101F / G M .42 .94 L .42 .52 L .06 .52 L .06 .06 / a step: a stem down, a bar to the left and a second stem down
11020 / G W .85 M .36 .94 L .36 .57 C .17 .57 .06 .45 .06 .31 C .06 .14 .18 .06 .37 .06 C .57 .06 .68 .12 .68 .25 C .68 .35 .60 .40 .51 .40 C .42 .40 .36 .34 .35 .27 / a stem that runs into a spiral at its foot
11021 / G M .06 .94 L .57 .94 M .32 .94 L .32 .06 M .06 .06 L .57 .06 / like Latin capital I with bars at the top and the foot
11022 / G M .39 .94 L .39 .55 L .08 .06 M .39 .55 L .71 .06 / like Latin Y upside down
11023 / G O .48 .50 .42 .44 D .48 .50 1.6-2 / a large ring with a dot in it
11024 / G M .06 .94 L .06 .74 C .25 .74 .35 .63 .35 .48 C .35 .32 .25 .22 .06 .22 L .06 .06 / a stem that swells to the right in a half ring in its middle
11025 / G M .06 .94 L .06 .06 L .17 .06 C .42 .06 .55 .25 .55 .50 C .55 .75 .42 .94 .17 .94 L .06 .94 / like Latin capital D
11026 / G M .32 .94 L .32 .06 M .06 .06 L .57 .06 / like Latin capital T upside down
11027 / G M .06 .94 L .06 .34 C .06 .14 .15 .06 .30 .06 C .46 .06 .55 .15 .55 .32 / like Latin U with a short right side
11028 / G M .06 .94 L .06 .31 C .06 .14 .15 .06 .31 .06 C .46 .06 .55 .17 .55 .31 C .55 .43 .46 .51 .35 .51 C .31 .51 .28 .50 .25 .48 / like Latin U whose right side curls in to the left
11029 / G M .06 .86 L .75 .86 L .75 .14 L .06 .14 L .06 .86 / a square
1102A / G M .06 .06 L .06 .65 L .97 .65 L .97 .94 M .66 .65 L .66 .06 / two legs under a bar, whose right end rises to the top
1102B / G M .06 .94 C .06 .72 .15 .66 .39 .56 C .57 .48 .65 .40 .65 .28 C .65 .14 .54 .06 .39 .06 C .25 .06 .14 .14 .14 .28 C .14 .40 .22 .48 .39 .56 C .63 .66 .72 .72 .72 .94 / a ring with two horns that cross over it, like the digit 8 open at the top
1102C / G M .06 .32 C .06 .14 .14 .06 .27 .06 C .42 .06 .48 .15 .48 .32 L .48 .94 M .48 .32 C .48 .15 .54 .06 .68 .06 C .82 .06 .89 .14 .89 .32 / a tall stem between two bowls, like an anchor
1102D / G M .06 .94 L .06 .06 / a plain stem
1102E / G M .06 .32 L .29 .32 C .29 .14 .38 .06 .52 .06 C .68 .06 .77 .14 .77 .35 L .77 .94 / like Latin J whose left end turns out to the left
1102F / G O .29 .27 .23 .21 M .29 .94 L .29 .48 / a ring under a stem
11030 / G W .75 M .06 .06 L .47 .94 L .88 .06 M .47 .94 L .47 .06 / an arrow that points up: a tall roof with a stem in its middle
11031 / G M .06 .94 L .06 .34 C .06 .14 .15 .06 .30 .06 C .46 .06 .55 .15 .55 .32 M .06 .55 L .51 .68 / like Latin U with a short right side, and a slanting bar across it
11032 / G M .46 .94 L .46 .32 C .46 .14 .57 .06 .72 .06 C .88 .06 .98 .14 .98 .31 M .06 .06 L .06 .20 C .06 .37 .17 .45 .31 .45 C .37 .45 .42 .44 .46 .42 / a tall stem with an arch at its left and a bowl at its right
11033 / G M .06 .94 L .06 .34 C .06 .14 .15 .06 .29 .06 C .46 .06 .55 .14 .55 .32 L .82 .32 / like Latin U whose short right side turns out to the right
11034 / G M .45 .94 L .45 .52 L .11 .52 L .11 .12 D .11 .12 1.7 / a step: a stem down, a bar to the left and a second stem down that ends in a dot
11035 / G W .75 O .40 .71 .33 .24 M .40 .95 L .40 .28 L .06 .28 L .06 .06 / a ring crossed by a stem, whose foot steps down to the left
11036 / G W .9 M .48 .94 L .35 .94 C .25 .94 .18 .88 .18 .80 C .18 .71 .25 .65 .37 .65 L .48 .65 L .48 .06 M .06 .06 L .06 .17 C .06 .31 .15 .37 .29 .37 L .48 .37 / a stem with a hook at its top and an arch at its left
11037 / G M .06 .06 L .65 .06 M .23 .06 L .23 .74 C .23 .88 .31 .94 .44 .94 C .58 .94 .65 .88 .65 .71 / a stem on a bar, which bends over to the right in a hook
11047 / G M .06 1.09 L .06 .06 / the mark at the end of a part of a sentence: a tall stem
11048 / G M .06 1.09 L .06 .06 M .34 1.09 L .34 .06 / the mark at the end of a sentence: two tall stems
11049 / G M .06 .50 L .28 .50 / a mark: a short bar
1104A / G M .06 .64 L .29 .64 M .06 .36 L .29 .36 / a mark: two short bars, one above the other
1104B / G M .06 .50 L 1.15 .50 / a mark: a long bar
1104C / G M .08 .78 C .15 .89 .29 .94 .43 .94 C .69 .94 .86 .75 .86 .50 C .86 .25 .69 .06 .43 .06 C .26 .06 .14 .12 .08 .25 M .06 .50 L 1.11 .50 / a mark: a crescent open to the left, crossed by a long bar
1104D / G W .35 M .56 .77 C .38 .95 .51 1.08 .65 1.17 C .80 1.08 .92 .95 .75 .77 M .85 .98 C .92 1.00 1.00 .99 1.08 .96 C 1.11 .88 1.12 .80 1.09 .73 M .88 .63 C 1.07 .81 1.19 .68 1.28 .54 C 1.19 .39 1.07 .27 .88 .45 M 1.09 .35 C 1.12 .28 1.11 .19 1.08 .12 C 1.00 .08 .92 .08 .85 .10 M .75 .31 C .92 .12 .80 .00 .65 -.09 C .51 .00 .38 .12 .56 .31 M .46 .10 C .39 .08 .31 .08 .23 .12 C .20 .19 .19 .28 .22 .35 M .42 .45 C .24 .27 .12 .39 .02 .54 C .12 .68 .24 .81 .42 .63 M .22 .73 C .19 .80 .20 .88 .23 .96 C .31 .99 .39 1.00 .46 .98 D .65 .54 1.4-6 / a mark: a lotus flower with eight petals
11052 / G M .06 .50 L .74 .50 / the number one: a bar
11053 / G M .06 .64 L .74 .64 M .06 .36 L .74 .36 / the number two: two bars, one above the other
11054 / G M .06 .79 L .74 .79 M .06 .50 L .74 .50 M .06 .21 L .74 .21 / the number three: three bars, one above the other
11055 / G M .42 .86 L .42 .14 M .06 .50 L .77 .50 / the number four: a cross
11056 / G M .06 .94 L .06 .06 M .06 .62 C .11 .65 .18 .65 .26 .65 C .40 .65 .48 .57 .48 .45 L .48 .28 / the number five: like Latin h
11057 / G M .55 .86 C .49 .92 .42 .94 .32 .94 C .17 .94 .08 .86 .08 .74 C .08 .62 .18 .52 .35 .52 L .42 .52 M .35 .52 C .15 .52 .06 .42 .06 .28 C .06 .14 .17 .06 .35 .06 C .45 .06 .52 .07 .57 .08 / the number six: like the digit 3 turned round
11058 / G M .06 .68 C .06 .86 .15 .94 .29 .94 C .45 .94 .53 .85 .53 .71 C .53 .52 .38 .34 .11 .06 / the number seven: a hook over a long slanting tail
11059 / G M .06 .94 L .06 .77 C .06 .65 .14 .58 .28 .58 L .38 .58 C .49 .58 .55 .54 .55 .45 C .55 .34 .42 .20 .26 .06 / the number eight: a cup whose right side runs down into a slanting tail
1105A / G M .06 .94 L .20 .94 C .32 .94 .38 .88 .38 .79 C .38 .60 .08 .62 .08 .34 L .08 .06 / the number nine: like the digit 7 with a round shoulder
1105B / G O .46 .38 .40 .32 M 1.15 .66 C .95 .66 .86 .54 .86 .38 C .86 .20 .95 .11 1.15 .11 / the number ten: a wide ring with a half ring open to the right at its right side
1105C / G O .48 .50 .42 .44 M .09 .50 L .88 .50 / the number twenty: a ring with a bar across it
1105D / G M .40 .86 L 1.03 .86 M .68 .86 C .77 .80 .82 .69 .82 .58 C .82 .40 .71 .34 .52 .27 C .28 .18 .06 .12 .06 -.09 / the number thirty: a bar over a long wave that runs down to the left
1105E / G M .06 .86 C .06 .68 .18 .63 .34 .63 L .60 .63 M .86 .89 L .23 .23 L .51 .23 C .75 .23 .89 .12 .89 -.09 / the number forty: a slanting stroke between an arm at the upper left and a tail at the lower right
1105F / G M .17 .86 L .71 .86 C .71 .31 .63 -.09 .32 -.09 C .15 -.09 .06 .00 .06 .15 / the number fifty: a bar whose right end runs down into a deep hook to the left
11060 / G M .06 .50 L .46 .50 M .46 .86 L .46 .14 / the number sixty: a stem with a bar to the left from its middle
11061 / G M .08 .86 C .09 .71 .22 .62 .44 .62 M .62 .86 L .08 .06 M .31 .42 C .51 .37 .57 .28 .57 .17 C .57 .06 .51 -.02 .42 -.09 / the number seventy: a slanting stroke with an arm at the upper left and a tail at the lower right
11062 / G O .58 .40 .52 .34 M .58 .74 L .58 .06 / the number eighty: a wide ring with a stem across it
11063 / G W .85 O .49 .50 .43 .44 M .49 .94 L .49 .06 M .06 .50 L .92 .50 / the number ninety: a ring with a cross in it
11064 / G M .06 .78 C .14 .94 .34 .94 .38 .72 C .40 .86 .51 .94 .63 .94 C .78 .94 .86 .85 .86 .71 C .86 .51 .71 .31 .45 .06 / the number one hundred: two arches, whose right side runs down into a long slanting tail
11065 / G M .52 .62 C .45 .58 .40 .58 .34 .58 C .22 .58 .15 .65 .15 .75 C .15 .88 .23 .94 .35 .94 C .49 .94 .55 .86 .55 .74 C .55 .43 .35 .18 .06 .06 / the number one thousand: like the digit 9
11066 / G D .08 .50 1.4 / the digit zero: a dot
11067 / G M .06 .94 C .22 .62 .77 .38 .86 .08 / the digit one: a long wave that falls to the right
11068 / G M .06 .85 C .11 .92 .15 .94 .22 .94 C .34 .94 .40 .87 .40 .78 C .40 .65 .29 .55 .14 .52 C .40 .45 .58 .26 .63 .08 / the digit two: an arch over a long tail to the right
11069 / G W .9 M .06 .88 C .11 .92 .15 .94 .22 .94 C .32 .94 .38 .88 .38 .82 C .38 .71 .29 .66 .17 .66 C .32 .66 .40 .60 .40 .51 C .40 .42 .28 .35 .12 .34 C .32 .32 .51 .22 .57 .06 / the digit three: two small arches over a long tail to the right
1106A / G M .06 .94 C .06 .78 .22 .65 .40 .58 C .68 .48 .82 .37 .91 .23 M .31 .62 C .17 .57 .12 .48 .12 .37 C .12 .22 .22 .14 .37 .14 C .52 .14 .62 .22 .62 .35 C .62 .42 .59 .46 .55 .51 / the digit four: a long wave that falls to the right, with a ring under it
1106B / G M .18 .94 C .09 .91 .06 .85 .06 .77 C .06 .65 .14 .58 .26 .58 C .40 .58 .49 .68 .49 .82 M .48 .94 C .49 .60 .85 .45 .85 .06 / the digit five: a small cup joined to a long stroke that falls to the right
1106C / G M .06 .94 C .35 .72 .55 .51 .55 .29 C .55 .14 .45 .06 .31 .06 C .15 .06 .06 .14 .06 .26 C .06 .32 .09 .37 .15 .40 / the digit six: a long stroke that runs down into a round hook to the left
1106D / G M .29 .58 C .14 .55 .06 .66 .06 .75 C .06 .88 .15 .94 .29 .94 C .58 .94 .66 .62 .66 .06 / the digit seven: a curl that runs over into a long stem at the right
1106E / G M .06 .94 L .49 .94 M .32 .94 C .20 .90 .14 .82 .14 .71 C .14 .54 .31 .43 .51 .34 / the digit eight: a bar over a half ring that is open to the right
1106F / G W .9 M .40 .71 C .41 .58 .35 .54 .25 .54 C .12 .54 .06 .63 .06 .74 C .06 .87 .17 .94 .34 .94 C .65 .94 .74 .62 .75 .23 / the digit nine: a small spiral that runs over into a stem at the right
11071 / G W .85 M .06 .94 L .85 .50 L .06 .06 L .06 .94 D .32 .50 1.2 / a triangle that points to the right, with a dot in it
11072 / G D .08 .92 1.2 M .34 .94 L .55 .94 L .55 .06 L .94 .06 / a dot, then a stem with a bar to the left at its top and a bar to the right at its foot
11075 / G M .06 .32 L .29 .32 C .29 .14 .38 .06 .52 .06 C .68 .06 .77 .14 .77 .35 L .77 .94 M .77 .42 C .85 .45 .91 .46 .97 .46 C 1.11 .46 1.17 .37 1.17 .25 L 1.17 .06 / like Latin J whose left end turns out to the left, with an arch at its right
1107F / G W .5 M .06 .77 L .06 .94 L .23 .94 M .62 .94 L .78 .94 L .78 .77 M .78 .23 L .78 .06 L .62 .06 M .23 .06 L .06 .06 L .06 .23 M .29 .50 L .55 .50 / the sign that joins two numbers, shown alone: the four corners of a square with a short bar in it
""")
MARKS_ = {
    0x11001: ("top", "D 0 .12 1.2", "the nasal sign anusvara: a dot above"),
    0x11038: ("aa", "M .05+.7 0 L .33 0", "the vowel aa: a short bar to the right from the top of the letter"),
    0x11039: ("aa", "M .05+.7 0 L .33 0 L .33 -.24", "the vowel aa of Bhattiprolu: a short bar to the right from the top of the letter, whose end turns down"),
    0x1103A: ("i", "M .05+.7 0 L .33 0 L .33 .22", "the vowel i: a short bar to the right from the top of the letter, whose end turns up"),
    0x1103B: ("i", "M .05+.7 0 L .40 0 L .40 .22 M .14 0 L .14 .22", "the vowel ii: a short bar to the right from the top of the letter, with two short strokes up"),
    0x1103C: ("u", "M .05+.7 0 L .36 0", "the vowel u: a short bar to the right from the foot of the letter, or a short stroke down"),
    0x1103D: ("u", "M .05+.7 0 L .36 0 M .05+.7 .28 L .36 .28", "the vowel uu: two short bars to the right from the foot of the letter, or two short strokes down"),
    0x1103E: ("r", "M -.05-.7 0 L -.36 0", "the vowel vocalic r: a short bar to the left from the foot of the letter"),
    0x1103F: ("r", "M -.05-.7 0 L -.36 0 M -.05-.7 .28 L -.36 .28", "the vowel vocalic rr: two short bars to the left from the foot of the letter"),
    0x11040: ("bot", "M -.15 -.36 C -.28 -.36 -.36 -.3 -.36 -.21 C -.36 -.11 -.28 -.06 -.18 -.06 C -.02 -.06 .02 -.3 .18 -.3 C .3 -.3 .36 -.24 .36 -.17 C .36 -.12 .34 -.08 .29 -.05", "the vowel vocalic l: a small lying letter S below"),
    0x11041: ("bot", "M -.15 -.36 C -.28 -.36 -.36 -.3 -.36 -.21 C -.36 -.11 -.28 -.06 -.18 -.06 C -.02 -.06 .02 -.3 .18 -.3 C .3 -.3 .36 -.24 .36 -.17 C .36 -.12 .34 -.08 .29 -.05 M .02 -.2 L .12 -.05", "the vowel vocalic ll: a small lying letter S below with a short stroke at its middle"),
    0x11042: ("e", "M -.05-.7 0 L -.36 0", "the vowel e: a short bar to the left from the letter"),
    0x11043: ("ai", "M -.05-.7 0 L -.36 0 M -.05-.7 -.26 L -.36 -.26", "the vowel ai: two short bars to the left from the letter"),
    0x11044: ("e", "M .33 0 L -.36 0", "the vowel o: a short bar to the left and one to the right"),
    0x11045: ("e", "M .33 0 L -.36 0 M -.05-.7 -.26 L -.36 -.26", "the vowel au: two short bars to the left and one to the right"),
    0x11046: ("top", "M -.18 .08 L .18 .08", "the sign that takes the vowel away: a bar above; before another consonant that one stands small below instead"),
    0x11070: ("right", "D .03 .16 1.2", "the old Tamil sign that takes the vowel away: a dot at the upper right"),
    0x11073: ("e", "M -.05-.7 0 L -.30 0 D -.58 0 1.2", "the short vowel e of old Tamil: a dot and a short bar to the left"),
    0x11074: ("e", "M .33 0 L -.30 0 D -.58 0 1.2", "the short vowel o of old Tamil: a dot and a short bar to the left, and a short bar to the right"),
}
ABOUT = "Brahmi letters are plain lines, rings and bowls, as tall as capitals. Vowel signs are short bars that run out of the letter’s own strokes. In a group of consonants the second letter stands small under the first."
alphabet(globals(), FORMS, words=NOTES, bold=0.85, depth=0.35, marks=MARKS_, stack=(0x11046, [*range(0x11013, 0x11038)], 0.55), pairs=lambda a, b: False)
FEATURES, LETTERS, MARKS, anchors = globals()["FEATURES"], globals()["LETTERS"], globals()["MARKS"], globals()["anchors"]      # made by alphabet() above
METRICS = (1310, -560)
_l = [chr(u) for u in FORMS]
_words = " ".join("".join(_l[(i * a + b) % len(_l)] for a, b in ((1, 0), (7, 3), (5, 1), (3, 2))[:2 + i % 3]) for i in range(len(_l)))
# Where vowel signs join each letter, read off a grid like the letters: x to the right, y up, 1 = the letter's height.
# aa: the bar of aa; i: of i and ii; e: of e; ai: of ai; o: the right bar of o and au; r: of vocalic r; u: of u, and how u looks there (R a bar to the right of a stem, S of a slanting leg, D a stroke down).
_seat = """
11013 aa .44,.94 R .44,.06 r .44,.06
11014 aa .37,.94 e .55,.52 o .55,.52 R .55,.06 r .55,.06
11015 aa .39,.94 S .72,.06 r .06,.06
11016 aa .06,.94 D .41,.06 r .11,.17
11017 aa .06,.50 i .45,.94 e .06,.50 ai .06,.62 D .45,.06 r .06,.06
11018 aa .48,.94 D .28,.06 r .09,.15
11019 aa .38,.94 D .38,.06 r .12,.17
1101A aa .45,.51 i .46,.94 e .06,.74 ai .12,.77 D .46,.06 r .11,.15
1101B aa .54,.94 e .06,.94 R .06,.06 r .06,.06
1101C aa .28,.94 e .28,.63 R .28,.06 r .28,.06
1101D aa .06,.50 i .46,.94 e .06,.50 ai .03,.62 D .46,.06 r .15,.18
1101E aa .91,.50 i .48,.94 e .48,.94 ai .17,.82 o .48,.94 D .48,.06 r .15,.18
1101F aa .42,.94 R .06,.06 r .06,.06
11020 aa .36,.94 D .36,.06 r .11,.15
11021 aa .32,.50 i .57,.94 e .32,.50 ai .32,.62 D .51,.06 r .06,.06
11022 aa .39,.94 S .71,.06 r .08,.06
11023 aa .91,.50 i .48,.94 e .48,.94 ai .17,.82 o .48,.94 D .48,.06 r .15,.18
11024 aa .06,.94 R .06,.06 r .06,.06
11025 aa .31,.92 e .06,.94 D .26,.07 r .06,.06
11026 aa .32,.94 D .51,.06 r .06,.06
11027 aa .06,.94 D .30,.06 r .11,.17
11028 aa .06,.94 D .31,.06 r .11,.17
11029 aa .75,.86 e .06,.86 D .41,.14 r .06,.14
1102A aa .97,.94 ai .06,.65 R .66,.06 r .06,.06
1102B aa .72,.94 e .06,.94 D .39,.06 r .18,.15
1102C aa .48,.94 D .68,.06 r .11,.17
1102D aa .06,.94 R .06,.06 r .06,.06
1102E aa .77,.94 D .52,.06 r .34,.17
1102F aa .29,.94 D .29,.06 r .11,.15
11030 aa .47,.94 S .88,.06 r .06,.06
11031 aa .06,.94 D .30,.06 r .11,.17
11032 aa .46,.94 D .72,.06 r .06,.06
11033 aa .06,.94 D .29,.06 r .11,.17
11034 aa .45,.94 R .11,.06 r .11,.06
11035 aa .73,.71 i .73,.71 e .07,.71 ai .11,.83 R .06,.06 r .06,.06
11036 aa .48,.94 e .18,.80 ai .23,.89 R .48,.06 r .06,.06
11037 aa .65,.71 i .44,.94 e .23,.71 D .58,.06 r .06,.06
"""
SEATS, _how = {}, {}
for _r in _seat.strip().split("\n"):
    _k, *_v = _r.split(); _k = int(_k, 16); _d = dict(zip(_v[::2], (tuple(float(n) for n in v.split(",")) for v in _v[1::2]))); _how[_k] = next(k for k in _d if k in "RSD"); _d["u"] = _d.pop(_how[_k])
    _d.setdefault("i", _d["aa"]); _d.setdefault("o", _d["aa"]); _d.setdefault("e", _d["i"]); _d.setdefault("ai", _d["e"]); SEATS[_k] = _d
_reach = {u: [float(v) for v in __import__("re").findall(r"[-\d.]+", " ".join(p for p in __import__("re").split(r"(?=[A-Z])", t) if p[:1] in "MLC"))][::2] + [float(p.split()[1]) + s * float(p.split()[3]) for p in __import__("re").split(r"(?=[A-Z])", t) if p[:1] == "O" for s in (-1, 1)] for u, t in FORMS.items()}
_plain = anchors


def anchors(name, P, st, given):
    """Vowel signs run out of the letter's own strokes, each at its own point."""
    out = _plain(name, P, st, given); g = Grid(K(P, P.cap)); u = LETTERS[name][0]; s = SEATS.get(u)
    if s:
        out.update({k: (g.x(x), g.y(y)) for k, (x, y) in s.items()})
    else:                                                   # no consonant: at the middle of its sides
        a, b, r = out["left"], out["right"], out["bot"]; out.update({k: (b[0] - .1 * P.cap, .5 * P.cap) for k in ("aa", "i", "o")}, **{k: (a[0] + .06 * P.cap, .5 * P.cap) for k in ("e", "ai")}, u=r, r=r)
    x = {0x11064: .80, 0x11065: .47}.get(u); out["num"] = (g.x(x), g.y(.5)) if x else (out["right"][0] - .16 * P.cap, g.y(.5)); return out


_more = {"uni11038.o": ("o", "M .05+.7 0 L .33 0"), "uni1103C.S": ("u", "M .05+.7 0 L .36 0"), "uni1103C.D": ("u", "M 0 -.05-.7 L 0 -.27"), "uni1103D.S": ("u", "M .05+.7 0 L .36 0 M -.1 .28 L .36 .28"),
         "uni1103D.D": ("u", "M -.13 0 L -.13 -.27 M .13 0 L .13 -.27"), "uni1103F.S": ("r", "M -.05-.7 0 L -.36 0 M .1 .28 L -.36 .28"), "uni1103C.low": ("bot", "M 0 -.04 L 0 -.22"), "uni1103D.low": ("bot", "M -.13 -.04 L -.13 -.22 M .13 -.04 L .13 -.22"), "uni11001.up": ("top", "D 0 .36 1.2"), "uni1107F.join": ("num", "M 0 0 L .24 0")}
MARKS.update({n: (None, side, lambda P, t=t: draw(Mark(P), t, 0.8)) for n, (side, t) in _more.items()})
_n = lambda us: "[" + " ".join(f"uni{u:04X}" for u in us) + "]"; _num = _n(u for u in FORMS if 0x11052 <= u <= 0x1106F); _low = "[" + " ".join(n for n in MARKS if n.endswith(".low") and n[:8] not in ("uni1103C", "uni1103D")) + "]"
FEATURES += f"""lookup JOIN {{ sub uni1107F by uni1107F.join; }} JOIN;
lookup UP {{ sub uni11001 by uni11001.up; }} UP;
lookup UNDER_U {{ sub uni1103C by uni1103C.low; sub uni1103D by uni1103D.low; }} UNDER_U;
lookup DOWN_U {{ sub uni1103C by uni1103C.D; sub uni1103D by uni1103D.D; }} DOWN_U;
lookup SIDE_R {{ sub uni1103F by uni1103F.S; }} SIDE_R;
lookup SIDE_U {{ sub uni1103C by uni1103C.S; sub uni1103D by uni1103D.S; }} SIDE_U;
feature ccmp {{ lookup SPLIT {{ sub uni11044 by uni11042 uni11038.o; sub uni11045 by uni11043 uni11038.o; sub uni11074 by uni11073 uni11038.o; }} SPLIT; sub {_num} uni1107F' lookup JOIN {_num}; }} ccmp;
feature blws {{ sub {_low} [uni1103C uni1103D]' lookup UNDER_U; sub {_n(u for u in SEATS if _how[u] == "D")} [uni1103C uni1103D]' lookup DOWN_U; sub {_n(u for u in SEATS if _how[u] == "S")} [uni1103C uni1103D]' lookup SIDE_U;
 sub [uni11015 uni11022 uni11030] uni1103F' lookup SIDE_R;
 sub [uni1103A uni1103B] uni11001' lookup UP; }} blws;
"""


def _room():
    """A vowel sign that sticks out makes room for itself. Values for one group of letters after another."""
    out = []; left = lambda u, k, far: round(max(0, min(_reach[u]) - SEATS[u][k][0] + far) * 70) * 10; right = lambda u, k, far: round(max(0, SEATS[u][k][0] + far - max(_reach[u])) * 70) * 10
    for signs, k, far in (("uni11038 uni11039 uni1103A", "aa", .33), ("uni1103B", "i", .40), ("uni11038.o", "o", .33), ("uni1103C uni1103D uni1103C.S uni1103D.S", "u", .36)):
        for v in sorted({right(u, k, far) for u in SEATS if k != "u" or _how[u] != "D"} - {0}):
            g = _n(u for u in SEATS if right(u, k, far) == v and (k != "u" or _how[u] != "D")); mid = ("", _low) + (("[uni11042 uni11043 uni11073]",) if k == "o" else ())
            out += [f"pos {g} {m} [{signs}]' <0 0 {v} 0>;" for m in mid]
    for signs, k, far in (("uni11042", "e", .36), ("uni11043", "ai", .36), ("uni11073", "e", .68), ("uni1103E uni1103F uni1103F.S", "r", .36)):
        for v in sorted({left(u, k, far) for u in SEATS} - {0}):
            out += [f"pos {_n(u for u in SEATS if left(u, k, far) == v)}' <{v} 0 {v} 0> {m} [{signs}];" for m in ("", _low)]
    return "feature dist {\n " + "\n ".join(out) + f"\n pos uni1107F.join' <0 0 -40 0>;\n pos uni11070' <0 0 160 0>;\n}} dist;\n"


FEATURES += _room()
_m = [chr(u) for u in MARKS_]; _c = [chr(u) for u in SEATS]; _words += " " + " ".join(l + m for l in _c for m in _m) + " " + " ".join(a + "\U00011046" + b for a in _c for b in _c[::5]) + " \U00011064\U0001107F\U00011053 \U00011065\U0001107F\U00011055"
QA = dict(
    code="Brah", ocr=None, letters=[c for c in _l if c not in "𑀀𑀂"], words=_words, ref="𑀓", marks=_m, joined=False,
    trusted=["npm/noto-sans-brahmi"], pointed=_words, room=(-900, 1600), touch="[𑀸-𑁅𑁳𑁴𑁿]", bases=[chr(u) for u in SEATS])
ACCEPTED = {"a sharp corner in bold, drawn like the corners of Arbux Sans's Z, N and M": "𑀃𑀏𑀐𑁞𑁱", "where two strokes meet": "𑁡𑀠", "small second and joined letters: a corner or a curl where two strokes meet, looked at one by one": "uni11020.low".split()}      # looked at zoomed in (qa_zoom.py)
