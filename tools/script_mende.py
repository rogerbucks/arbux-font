"""Arbux Mende Kikakui: original drawings for the Mende language of Sierra Leone, in the script Mohamed Turay and Kisimi Kamara made around 1920. A preview until native readers approve it.

Rings, stems, bars and dots, combined into signs for whole syllables. Drawn with tools/alphabet.py. What every character must look like: docs/scripts/mende.txt.
"""
from alphabet import alphabet, table

SCRIPT = dict(tag="mend", lang="men-Mend", name="Mende Kikakui", rtl=True)
GALLERY = ("Africa", None, None)
FORMS, NOTES = table("""
1E800 / G M .05 .73 C .05 .88 .13 .92 .25 .91 C .40 .89 .44 .81 .69 .91 L .30 .06 / like the digit 7 with a wavy top
1E801 / G M .05 .73 C .05 .88 .13 .92 .25 .91 C .40 .89 .44 .81 .69 .91 L .30 .06 D .37 1.17 1.35-4 / like the digit 7 with a wavy top, and a dot above
1E802 / G M .05 .73 C .05 .88 .13 .92 .25 .91 C .40 .89 .44 .81 .69 .91 L .30 .06 D .25 1.17 1.3-5 D .52 1.17 1.3-5 / like the digit 7 with a wavy top, and two dots above
1E803 / G M .05 .73 C .05 .88 .13 .92 .25 .91 C .40 .89 .44 .81 .69 .91 L .30 .06 D .72 .39 1.35-4 / like the digit 7 with a wavy top, and a dot on the right side
1E804 / G M .02 .77 L .08 .77 h .35 .51 v .08 .25 L .02 .25 M .35 .51 L 1.02 .51 M .73 .77 L .77 .77 h 1.02 .51 v .77 .25 L .73 .25 D .05 .51 1.35-4 / two bows open on the left, joined by a bar, with a dot in the left one
1E805 / G M .02 .75 L .17 .75 h .41 .51 v .17 .27 L .02 .27 M .41 .51 L .89 .51 M 1.31 .75 L 1.13 .75 h .89 .51 v 1.13 .27 L 1.31 .27 / two bows back to back, joined by a bar
1E806 / G O .36 .73 .24 .19 M .60 .75 C .60 .42 .42 .12 .03 .05 D .22 1.17 1.3-5 D .50 1.17 1.3-5 / like the digit 9 with two dots above
1E807 / G W .6 O .18 .84 .12 .12 O .18 .12 .12 .12 M .18 .72 L .18 .25 M .02 .56 L .36 .56 M .02 .40 L .36 .40 / a ring at the top and one at the foot of a stem, with two short bars across
1E808 / G M .04 .81 C .12 .88 .23 .90 .37 .90 h .83 .48 v .37 .06 C .17 .06 .08 .12 .08 .21 C .08 .33 .17 .36 .27 .35 C .36 .34 .40 .31 .47 .26 / a big bow open on the left, whose foot curls back inside
1E809 / G M .04 .81 C .12 .88 .23 .90 .37 .90 h .83 .48 v .37 .06 C .17 .06 .08 .12 .08 .21 C .08 .33 .17 .36 .27 .35 C .36 .34 .40 .31 .47 .26 D .42 .61 1.35-4 / a big bow open on the left, whose foot curls back inside, with a dot inside
1E80A / G M .04 .81 C .12 .88 .23 .90 .37 .90 h .83 .48 v .37 .06 C .17 .06 .08 .12 .08 .21 C .08 .33 .17 .36 .27 .35 C .36 .34 .40 .31 .47 .26 D .24 .61 1.3-5 D .51 .61 1.3-5 / a big bow open on the left, whose foot curls back inside, with two dots inside
1E80B / G M .06 .88 L .06 .06 M .06 .56 L .67 .56 h .96 .81 D .45 .79 1.35-4 D .45 .32 1.35-4 / a stem with a bar to the right that turns up at the end, and dots above and below the bar
1E80C / G W .8 O .22 .64 .17 .17 M .37 .49 L .97 .49 h 1.21 .75 M .37 .55 C .32 .38 .20 .24 .03 .16 M .76 .35 L .54 .22 L .76 .10 / a ring with a tail, a bar to the right that turns up at the end, and a small angle below
1E80D / G M .48 .90 L .48 .06 M .02 .68 L .95 .68 M .02 .29 L .95 .29 / a stem with two bars across
1E80E / G M .04 .81 C .12 .88 .23 .90 .37 .90 h .83 .48 v .37 .06 C .17 .06 .08 .12 .08 .21 C .08 .33 .17 .36 .27 .35 C .36 .34 .40 .31 .47 .26 M .42 .58 L .90 .96 / a big bow open on the left, whose foot curls back inside, with a slanting stroke across the top right
1E80F / G W .7 O .23 .64 .17 .17 M .38 .49 L 1.20 .49 M .38 .55 C .33 .37 .19 .24 .03 .17 M .82 .89 L .60 .77 L .82 .64 M .82 .34 L .60 .21 L .82 .09 / a ring with a tail and a bar to the right, and small angles above and below the bar
1E810 / G M .04 .81 C .12 .88 .23 .90 .37 .90 h .83 .48 v .37 .06 C .17 .06 .08 .12 .08 .21 C .08 .33 .17 .36 .27 .35 C .36 .34 .40 .31 .47 .26 M .40 .52 L .98 .52 O 1.12 .52 .14 .14 / a big bow open on the left, whose foot curls back inside, crossed by a bar that ends in a ring
1E811 / G W .7 O .35 .51 .30 .30 O .46 .51 .12 .12 M .59 .51 L 1.36 .51 O 1.50 .51 .14 .14 / a ring inside a bigger ring, with a bar to the right that ends in a ring
1E812 / G W .8 M .04 .81 C .12 .88 .23 .90 .37 .90 h .83 .48 v .37 .06 C .17 .06 .08 .12 .08 .21 C .08 .33 .17 .36 .27 .35 C .36 .34 .40 .31 .47 .26 M .57 .55 L 1.05 .55 M .57 .67 L .57 .42 M 1.05 .67 L 1.05 .42 / a big bow open on the left, whose foot curls back inside, crossed by a bar with short uprights at its ends
1E813 / G M .51 .92 L .51 .06 M .06 .92 C .06 .67 .25 .49 .51 .49 C .25 .49 .06 .31 .06 .06 D .29 .82 1.35-4 / like the letter K turned round with round arms, and a dot between the arms
1E814 / G O .53 .38 .19 .16 M .46 .97 C .36 .81 .34 .62 .34 .38 M .53 .54 C .27 .54 .10 .29 .05 .06 / a bent stem with a loop, and a leg that spreads to the left
1E815 / G O .53 .38 .19 .16 M .46 .97 C .36 .81 .34 .62 .34 .38 M .53 .54 C .27 .54 .10 .29 .05 .06 D .09 .58 1.35-4 / a bent stem with a loop and a leg that spreads to the left, and a dot on the left
1E816 / G O .53 .38 .19 .16 M .46 .97 C .36 .81 .34 .62 .34 .38 M .53 .54 C .27 .54 .10 .29 .05 .06 D .12 .82 1.35-4 D .05 .50 1.35-4 / a bent stem with a loop and a leg that spreads to the left, and two dots on the left
1E817 / G O .53 .38 .19 .16 M .46 .97 C .36 .81 .34 .62 .34 .38 M .53 .54 C .27 .54 .10 .29 .05 .06 M .10 .77 L .69 .77 / a bent stem with a loop and a leg that spreads to the left, crossed near the top by a bar
1E818 / G O .58 .49 .35 .35 M .05 .49 L 1.11 .49 M .05 .62 L .05 .36 M 1.11 .62 L 1.11 .36 / a ring crossed by a bar with short uprights at its ends
1E819 / G M .33 .92 L .06 .06 M .23 .62 C .38 .79 .62 .81 .75 .79 C .94 .75 .87 .46 .43 .43 L .60 .06 / like the letter R, leaning
1E81A / G M .06 .90 L .06 .24 v .23 .06 h .41 .23 / a stem whose foot turns up to the right
1E81B / G M .41 .92 L .41 .06 M .41 .85 L .27 .85 h .06 .68 v .27 .51 L .41 .51 M .27 .51 h .06 .34 v .27 .17 L .41 .17 / like the letter B turned round
1E81C / G M .41 .92 L .41 .06 M .41 .85 L .27 .85 h .06 .68 v .27 .51 L .41 .51 M .27 .51 h .06 .34 v .27 .17 L .41 .17 D .19 1.10 1.35-4 / like the letter B turned round, with a dot above
1E81D / G M .41 .92 L .41 .06 M .41 .85 L .27 .85 h .06 .68 v .27 .51 L .41 .51 M .27 .51 h .06 .34 v .27 .17 L .41 .17 D .03 1.10 1.3-5 D .31 1.10 1.3-5 / like the letter B turned round, with two dots above
1E81E / G M .30 .92 L .30 .49 L .33 .49 h .62 .28 v .27 .06 C .06 .06 -.02 .24 .18 .31 / like the digit 5 without its top bar
1E81F / G M .06 .06 L .54 .92 L 1.02 .06 D .54 .33 1.35-4 / like the letter V upside down, with a dot inside
1E820 / G M .45 .92 L .45 .06 M .45 .69 L .91 .69 M .02 .28 L .45 .28 D .18 .67 1.35-4 / a stem with a bar at the top right and one at the lower left, and a dot on the left
1E821 / G M .06 .88 L .06 .06 M .74 .88 L .74 .06 M .06 .53 L .74 .53 D .39 .25 1.35-4 / like the letter H, with a dot under the bar
1E822 / G M .06 .92 L .06 .06 / a plain stem
1E823 / G M .06 .92 L .06 .06 M .06 .38 L .37 .38 / a stem with a short bar to the right below the middle
1E824 / G M .06 .92 L .06 .06 M .06 .53 L .37 .53 M .06 .29 L .37 .29 / a stem with two short bars to the right
1E825 / G M .02 .51 L 1.29 .51 D .65 .22 1.35-4 / a wide bar with a dot below
1E826 / G M .14 .80 L .14 .06 M .04 1.23 L .26 1.11 L .04 .98 / a stem with a small angle above
1E827 / G O .39 .51 .35 .35 / a ring
1E828 / G M .02 .51 L 1.24 .51 M 1.21 .87 C 1.13 .90 1.08 .91 1.00 .91 h .61 .51 v 1.00 .10 C 1.08 .10 1.13 .12 1.21 .15 D .33 .77 1.35-4 / like the letter C, crossed by a bar that runs on to the left, with a dot over the bar
1E829 / G M .13 .92 L .13 .17 M .24 .00 L .02 -.12 L .24 -.25 / a stem with a small angle below
1E82A / G W .8 O .22 .49 .17 .17 M .22 .92 L .22 .66 M .04 .83 L .41 .83 M .22 .32 L .22 .06 M .04 .15 L .41 .15 / a ring on a stem, with a cross at the top and one at the foot
1E82B / G M .08 .92 L .08 .19 D .08 -.06 1.35-4 / a stem with a dot below, like an exclamation mark
1E82C / G M .04 .92 C .32 .75 .56 .48 .58 .06 M .66 .92 C .37 .75 .12 .48 .10 .06 D .35 1.02 1.35-4 D .06 .58 1.35-4 D .64 .58 1.35-4 / like the letter X with bent strokes, and dots above, on the left and on the right
1E82D / G M .08 .06 L .56 .92 L 1.03 .06 M .02 .39 L 1.09 .39 D .14 .80 1.35-4 / like the letter A with a wide bar, and a dot on the left
1E82E / G M .06 .92 L .06 .06 M .32 .92 L .32 .06 M .58 .92 L .58 .06 / three stems side by side
1E82F / G M .06 .92 L .06 .06 M .32 .92 L .32 .06 M .58 .92 L .58 .06 M .06 .51 L .58 .51 / three stems side by side, joined by a bar
1E830 / G W .8 M .06 .92 L .06 .06 M .32 .92 L .32 .06 M .58 .92 L .58 .06 M .06 .63 L .58 .63 M .06 .36 L .58 .36 / three stems side by side, joined by two bars
1E831 / G M .06 .75 L .06 .19 M .34 .75 L .34 .19 M .62 .75 L .62 .19 M .06 .47 L .87 .47 O 1.01 .47 .14 .14 / three stems side by side, joined by a bar that ends in a ring
1E832 / G M .02 .18 L 1.24 .18 M .32 .54 L .32 .18 M .61 .54 L .61 .18 M .89 .54 L .89 .18 D .61 .81 1.35-4 / a wide bar with three short stems on it, and a dot above
1E833 / G W .7 M .63 .92 L .63 .06 M .02 .70 L .63 .70 M .02 .49 L .63 .49 M .02 .28 L .63 .28 D .28 .94 1.35-4 / a stem with three bars to the left, and a dot above them
1E834 / G M .06 .64 L 1.01 .64 h 1.25 .48 v 1.01 .31 L .06 .31 Z M .37 .87 L .37 .64 M .64 .87 L .64 .64 M .92 .87 L .92 .64 / a long flat ring with a square left end, and three short stems on top
1E835 / G W .8 M .08 .92 C .31 .75 .43 .50 .43 .25 O .24 .23 .19 .17 M .24 .40 C .48 .40 .63 .31 .70 .13 M .02 .78 L .62 .78 M .02 .58 L .62 .58 / a stem that ends in a loop with a tail to the right, crossed near the top by two bars
1E836 / G M .02 .56 L .81 .56 h 1.04 .71 C 1.04 .77 1.02 .81 .98 .84 M .02 .27 L .99 .27 M .46 .56 L .46 .27 / two bars joined by a short stem; the upper bar turns up at the right end
1E837 / G M .02 .56 L .81 .56 h 1.04 .71 C 1.04 .77 1.02 .81 .98 .84 M .02 .27 L .99 .27 M .38 .56 L .38 .27 M .62 .56 L .62 .27 D .50 .80 1.35-4 / two bars joined by two short stems, with a dot above; the upper bar turns up at the right end
1E838 / G M .02 .56 L .81 .56 h 1.04 .71 C 1.04 .77 1.02 .81 .98 .84 M .02 .27 L .99 .27 M .38 .56 L .38 .27 M .62 .56 L .62 .27 D .36 .80 1.3-5 D .64 .80 1.3-5 / two bars joined by two short stems, with two dots above; the upper bar turns up at the right end
1E839 / G M .10 .92 C .10 .62 .23 .42 .38 .42 C .53 .42 .66 .62 .66 .92 M .38 .42 L .38 .06 M .02 .56 L .31 .85 / like the letter Y with round arms, and a short stroke across the left arm
1E83A / G O .17 .83 .13 .13 M .17 .69 L 1.15 .69 M .62 .69 L .62 .28 M .12 .28 L 1.12 .28 O 1.12 .14 .13 .13 / two bars joined by a stem, with a ring at the upper left and one at the lower right
1E83B / G W .8 O .25 .81 .15 .13 M .25 .67 L .25 .31 M .04 .48 L .46 .48 M .03 .58 L .03 .34 M .47 .58 L .47 .34 M .07 .03 L .25 .31 L .43 .03 / a small figure: a ring for the head, a bar with short uprights for the arms, and two legs
1E83C / G W .5 O .17 .86 .12 .12 O .17 .48 .12 .12 O .17 .10 .12 .12 / three rings, one above the other
1E83D / G O .17 .83 .13 .13 O 1.32 .83 .13 .13 O .17 .14 .13 .13 O 1.32 .14 .13 .13 M .17 .69 L 1.32 .69 M .17 .28 L 1.32 .28 M .74 .69 L .74 .28 / two bars joined by a stem, with a ring at each of the four ends
1E83E / G M .06 .64 L 1.01 .64 h 1.25 .48 v 1.01 .31 L .06 .31 Z / a long flat ring with a square left end
1E83F / G M .06 .64 L 1.01 .64 h 1.25 .48 v 1.01 .31 L .06 .31 Z M .61 .88 L .61 .31 / a long flat ring with a square left end, crossed by a stem that rises above it
1E840 / G W .8 M .06 .64 L 1.01 .64 h 1.25 .48 v 1.01 .31 L .06 .31 Z M .45 .88 L .45 .31 M .72 .88 L .72 .31 / a long flat ring with a square left end, crossed by two stems that rise above it
1E841 / G M .02 .51 L 1.29 .51 D .65 .82 1.35-4 / a wide bar with a dot above
1E842 / G O .19 .20 .14 .14 M .19 .92 L .19 .35 / a stem with a ring at the foot
1E843 / G O .94 .44 .25 .25 D .94 .44 1.35-4 M .02 .55 L .71 .55 M .02 .34 L .71 .34 / two bars that end in a ring with a dot inside
1E844 / G M .06 .06 L .06 .73 v .24 .97 h .41 .75 / a stem whose top bends over to the right, like a walking stick
1E845 / G M .06 .06 L .06 .73 v .24 .97 h .41 .75 D .28 .48 1.35-4 / a stem whose top bends over to the right, with a dot on the right
1E846 / G M .06 .06 L .06 .73 v .24 .97 h .41 .75 D .31 .50 1.35-4 D .31 .21 1.35-4 / a stem whose top bends over to the right, with two dots on the right
1E847 / G M .05 .90 C .09 .79 .21 .73 .47 .73 O .48 .87 .13 .12 M .35 .87 L .35 .17 O .22 .17 .12 .12 / a stem with a ring at the top right and one at the lower left, and an arm to the left
1E848 / G W .8 M .24 .06 L .24 .73 v .42 .97 h .60 .75 M .04 .49 L .45 .49 M .04 .63 L .04 .34 M .45 .63 L .45 .34 / a stem whose top bends over to the right, crossed by a bar with short uprights at its ends
1E849 / G M .06 .92 L .67 .06 L .06 .06 L .67 .92 M .38 .94 L .69 .60 / like the letter X closed at the foot by a bar, with a short stroke across the upper right arm
1E84A / G W .7 M .05 .51 L 1.41 .51 M .05 .69 L .05 .31 M 1.41 .69 L 1.41 .31 M .36 .72 L 1.11 .72 M .36 .30 L 1.11 .30 / a wide bar with short uprights at its ends, and a shorter bar above and below
1E84B / G M .69 .90 L .30 .90 h .06 .69 v .30 .48 L .69 .48 M .30 .48 h .06 .27 v .30 .06 L .69 .06 / like the digit 3 turned round, with straight ends
1E84C / G M .69 .90 L .30 .90 h .06 .69 v .30 .48 L .69 .48 M .30 .48 h .06 .27 v .30 .06 L .69 .06 D .42 1.17 1.35-4 / like the digit 3 turned round, with straight ends and a dot above
1E84D / G M .69 .90 L .30 .90 h .06 .69 v .30 .48 L .69 .48 M .30 .48 h .06 .27 v .30 .06 L .69 .06 D .28 1.17 1.3-5 D .56 1.17 1.3-5 / like the digit 3 turned round, with straight ends and two dots above
1E84E / G M .98 .92 L .74 .92 h .61 .83 L .61 .75 M .83 .75 L .27 .75 h .06 .55 v .27 .34 L .49 .34 O .49 .45 .13 .12 M .36 .45 L .36 .06 / a flag shape: a stem with a ring, a bow to the left and a step at the top right
1E84F / G W .8 M .12 .75 L 1.02 .75 M .02 .51 L 1.13 .51 M .30 .51 L .11 .12 M .57 .51 L .38 .12 M .84 .51 L .64 .12 / two wide bars with three slanting strokes below
1E850 / G W .5 M .06 .64 L 1.01 .64 h 1.25 .48 v 1.01 .31 L .06 .31 Z M .38 .87 L .38 .64 M .60 .87 L .60 .64 M .81 .87 L .81 .64 M .46 .31 L .33 .06 M .69 .31 L .56 .06 / a long flat ring with a square left end, three short stems on top and two slanting strokes below
1E851 / G W .8 M .89 .90 L .02 .90 L .89 .46 L .02 .46 M .02 .20 L .89 .20 / a zigzag of two bars and a slanting stroke, with a third bar below
1E852 / G O .18 .76 .14 .14 M .33 .76 L .33 .06 M .18 .62 L 1.10 .62 M .82 .84 L .82 .38 / a stem with a ring at the top left and a bar to the right, crossed by a short upright
1E853 / G M .06 .92 C .06 .62 .18 .51 .37 .51 C .55 .51 .67 .62 .67 .92 M .37 .92 L .37 .06 / like a fork with three prongs
1E854 / G M .06 .92 C .06 .62 .18 .51 .37 .51 C .55 .51 .67 .62 .67 .92 M .37 .92 L .37 .06 M .37 .26 L .65 .26 / like a fork with three prongs, and a short bar to the right below
1E855 / G M .06 .92 C .06 .62 .18 .51 .37 .51 C .55 .51 .67 .62 .67 .92 M .37 .92 L .37 .06 M .37 .38 L .65 .38 M .37 .16 L .65 .16 / like a fork with three prongs, and two short bars to the right below
1E856 / G M .06 .64 L 1.01 .64 h 1.25 .48 v 1.01 .31 L .06 .31 Z O .58 .77 .12 .12 O .58 .18 .12 .12 / a long flat ring with a square left end, and a small ring on top and one below
1E857 / G M .88 .92 L .17 .74 L .88 .58 M .88 .40 L .17 .24 L .88 .06 D .07 .49 1.35-4 D 1.05 .49 1.35-4 / two flat angles that point to the left, one above the other, with a dot on each side
1E858 / G O .22 .39 .17 .17 M .22 .57 L .97 .57 M .71 .78 L .71 .33 / a ring with a bar at the top to the right, crossed by a short upright
1E859 / G M .89 .49 L .04 .49 L .89 .06 L .04 .06 M .55 .91 L .33 .79 L .55 .66 / a zigzag of two bars and a slanting stroke, with a small angle above
1E85A / G O .39 .51 .35 .35 O .39 .51 .12 .12 / a small ring inside a big ring
1E85B / G O .39 .51 .35 .35 O .39 .51 .12 .12 D .39 1.10 1.35-4 / a small ring inside a big ring, with a dot above
1E85C / G O .39 .51 .35 .35 O .39 .51 .12 .12 D .25 1.10 1.3-5 D .53 1.10 1.3-5 / a small ring inside a big ring, with two dots above
1E85D / G O .39 .51 .35 .35 O .39 .51 .12 .12 M .50 -.01 L .28 -.13 L .50 -.26 / a small ring inside a big ring, with a small angle below
1E85E / G M .54 .92 L .54 .06 M .97 .76 L .16 .76 h .06 .63 v .16 .51 L .30 .51 M .34 .27 L .74 .27 / a stem crossed by a bar whose left end bends back, and by a short bar below
1E85F / G M .02 .85 L .85 .51 L .02 .18 M .42 .92 L .42 .06 / an open angle that points to the right, crossed by a stem
1E860 / G W .8 M 1.17 .80 L .35 .55 C .20 .50 .06 .56 .06 .67 C .06 .79 .20 .81 .30 .79 C .54 .74 .78 .38 1.07 .25 C 1.26 .17 1.42 .24 1.42 .35 C 1.42 .46 1.29 .47 1.13 .43 L .31 .18 O 1.30 .84 .13 .13 O .17 .14 .13 .13 / a ribbon with two loops that ends in a ring at the upper right and at the lower left
1E861 / G W .7 M .05 .73 L .05 .29 M .24 .73 L .24 .29 M .05 .51 L 1.20 .51 O .66 .37 .14 .14 O 1.20 .37 .14 .14 / a bar with two uprights at the left end and two rings hanging from it on the right
1E862 / G W .55 O .20 .77 .14 .13 O .20 .19 .14 .13 M .20 .63 L .20 .33 M .04 .43 L .37 .53 / a ring at the top and one at the foot of a stem, with a slanting stroke across
1E863 / G M .06 .71 L .06 .51 L .92 .51 L .04 .06 / a bar with a short upright at the left end, and a slanting stroke back from its right end
1E864 / G M .06 .71 L .06 .51 L .92 .51 L .04 .06 D .46 .79 1.35-4 / a bar with a short upright at the left end and a slanting stroke back from its right end, and a dot above
1E865 / G M .06 .71 L .06 .51 L .92 .51 L .04 .06 D .34 .79 1.3-5 D .62 .79 1.3-5 / a bar with a short upright at the left end and a slanting stroke back from its right end, and two dots above
1E866 / G M .06 .71 L .06 .51 L .92 .51 L .04 .06 D .75 .13 1.35-4 / a bar with a short upright at the left end and a slanting stroke back from its right end, and a dot below
1E867 / G M .20 .75 L .20 .27 D .06 .98 1.3-5 D .34 .98 1.3-5 D .06 .04 1.3-5 D .34 .04 1.3-5 / a stem with two dots above and two dots below
1E868 / G W .8 O .17 .62 .14 .14 M .32 .62 C .32 .38 .21 .24 .18 .06 M .31 .48 L .65 .61 O .77 .46 .15 .14 M .75 .92 L .62 .48 M .51 .79 L .92 .79 / two loops joined by a stroke; the left one has a stem down, the right one a cross on top
1E869 / G M .05 .36 C .08 .58 .23 .67 .38 .66 C .54 .65 .69 .56 .69 .37 C .69 .25 .62 .21 .54 .21 C .45 .21 .38 .25 .38 .37 C .38 .56 .54 .65 .69 .66 C .85 .67 1.00 .58 1.03 .36 D .54 .90 1.35-4 / two arches with a loop between them, and a dot above
1E86A / G M .19 .92 L .05 .06 M .14 .64 L .63 .64 M .11 .38 L .50 .38 / like the letter F, leaning
1E86B / G M .05 .36 C .08 .58 .23 .67 .38 .66 C .54 .65 .69 .56 .69 .37 C .69 .25 .62 .21 .54 .21 C .45 .21 .38 .25 .38 .37 C .38 .56 .54 .65 .69 .66 C .85 .67 1.00 .58 1.03 .36 / two arches with a loop between them
1E86C / G M .06 .88 L .50 .88 L .50 .09 L .06 .09 Z D .28 .62 1.35-4 D .28 .35 1.35-4 / a tall box with two dots inside, one above the other
1E86D / G M .05 .36 C .08 .58 .23 .67 .38 .66 C .54 .65 .69 .56 .69 .37 C .69 .25 .62 .21 .54 .21 C .45 .21 .38 .25 .38 .37 C .38 .56 .54 .65 .69 .66 C .85 .67 1.00 .58 1.03 .36 D .40 .90 1.3-5 D .68 .90 1.3-5 / two arches with a loop between them, and two dots above
1E86E / G M .26 .92 L .26 .06 D .03 .50 1.35-4 D .49 .65 1.35-4 D .49 .35 1.35-4 / a stem with a dot on the left and two dots on the right
1E86F / G M .06 .47 v .39 .82 h .73 .47 M .37 .50 v .70 .15 h 1.04 .50 / an arch and a bowl that hook into each other
1E870 / G W .7 M .04 .32 C .04 .54 .17 .66 .33 .66 C .48 .66 .69 .58 .69 .42 C .69 .34 .63 .29 .58 .29 C .52 .29 .46 .34 .46 .42 C .46 .58 .65 .66 .83 .66 C 1.00 .66 1.13 .54 1.13 .32 O .15 .32 .12 .12 O 1.02 .32 .12 .12 M .83 .90 L .83 .56 / two arches with a loop between them that end in rings, and an upright across the right arch
1E871 / G M .06 .74 v .26 .90 h .46 .75 C .46 .52 .06 .48 .06 .24 v .26 .06 h .46 .18 M .10 .58 L .44 .41 / like the letter S turned round, with a slanting stroke across the middle
1E872 / G M .04 .92 C .35 .75 .56 .48 .58 .06 M .63 .92 C .33 .75 .12 .48 .10 .06 / like the letter X with bent strokes
1E873 / G M .06 .91 C .06 .81 .15 .75 .31 .75 C .48 .75 .59 .83 .62 .92 L .36 .06 M .20 .43 L .71 .43 / like the letter y, with a bar across the stem
1E874 / G W .7 M .15 .75 L .67 .75 L .67 .27 L .15 .27 Z M .02 .38 L .81 .63 M .39 .75 L .39 .88 C .39 1.00 .58 1.02 .59 .90 M .44 .27 L .44 .13 C .44 .02 .24 .02 .23 .12 / a box crossed by a slanting stroke, with a hook on top and a hook below
1E875 / G M .06 .91 C .06 .81 .15 .75 .31 .75 C .48 .75 .59 .83 .62 .92 L .36 .06 D .15 .40 1.35-4 / like the letter y, with a dot on the left
1E876 / G W .8 M .45 .91 L .85 .52 L .45 .12 L .06 .52 Z M .85 .90 L .42 .48 / a square on its corner, with a slanting stroke from the upper right into it
1E877 / G W .8 M .05 .73 C .05 .88 .13 .92 .25 .91 C .40 .89 .44 .81 .69 .91 L .30 .06 O .22 .49 .12 .12 O .76 .49 .12 .12 M .35 .49 L .63 .49 / like the digit 7 with a wavy top, crossed by a bar with a ring at each end
1E878 / G M .02 .56 L .81 .56 h 1.04 .71 C 1.04 .77 1.02 .81 .98 .84 M .02 .27 L .99 .27 M .47 .82 L .47 .27 / two bars and a stem that rises through the upper one; the upper bar turns up at the right end
1E879 / G M .38 .92 L .38 .06 M .10 .79 L .63 .79 M .38 .58 L .27 .58 h .06 .39 v .27 .21 L .38 .21 / a stem crossed near the top by a bar, with a bow on the left
1E87A / G W .7 M .05 .73 C .05 .88 .13 .92 .25 .91 C .40 .89 .44 .81 .69 .91 L .30 .06 M .89 .44 C .85 .56 .63 .54 .64 .41 C .64 .33 .72 .29 .83 .29 M .75 .29 C .60 .28 .60 .07 .74 .06 C .85 .06 .90 .11 .91 .18 / like the digit 7 with a wavy top, and a small digit 3 turned round on the right
1E87B / G M .94 .90 L .55 .90 h .31 .69 v .55 .48 L .94 .48 M .55 .48 h .31 .27 v .55 .06 L .94 .06 D .08 .63 1.35-4 D .08 .35 1.35-4 / like the digit 3 turned round, with straight ends and two dots on the left
1E87C / G M .02 .75 L .17 .75 h .41 .51 v .17 .27 L .02 .27 M .41 .51 L .89 .51 M 1.31 .75 L 1.13 .75 h .89 .51 v 1.13 .27 L 1.31 .27 M .65 .83 L .65 .19 / two bows back to back, joined by a bar that an upright crosses
1E87D / G O .36 .73 .24 .19 M .60 .75 C .60 .42 .42 .12 .03 .05 D .36 .73 1.35-4 / like the digit 9 with a dot inside the ring
1E87E / G W .8 M .05 .73 C .05 .88 .13 .92 .25 .91 C .40 .89 .44 .81 .69 .91 L .30 .06 D .20 .48 1.35-4 O .61 .49 .13 .13 / like the digit 7 with a wavy top, with a dot on the left and a ring on the right
1E87F / G O 1.27 .43 .22 .22 M 1.05 .43 L .25 .43 h .05 .56 v .25 .69 M .44 .66 L .86 .66 M .64 .85 L .64 .43 / a ring with a bar to the left that bends back at the end, and a cross on the bar
1E880 / G O .28 .43 .22 .22 M .50 .43 L 1.30 .43 h 1.49 .56 v 1.30 .69 M .89 .85 L .89 .14 M .68 .66 L 1.11 .66 / a ring with a bar to the right that bends back at the end, and a cross through the bar
1E881 / G M .19 .87 L .19 .12 M .02 .80 C .12 .88 .25 .90 .40 .90 h .80 .49 v .40 .06 C .25 .06 .12 .09 .02 .18 M .19 .47 L .79 .47 D .48 .68 1.35-4 / like the letter D with a bar inside, and a dot above the bar
1E882 / G M .06 .92 L .06 .06 M .06 .38 C .06 .56 .21 .64 .34 .64 h .62 .38 L .62 .20 O .47 .20 .14 .14 / like the small letter h whose right leg ends in a ring
1E883 / G W .8 M .05 .73 C .05 .88 .13 .92 .25 .91 C .40 .89 .44 .81 .69 .91 L .30 .06 O .78 .49 .13 .13 M .21 .49 L .64 .49 / like the digit 7 with a wavy top, crossed by a bar that ends in a ring on the right
1E884 / G M .06 .51 L .93 .51 L .93 .17 L .02 .17 M .08 .88 L .42 .51 M .42 .88 L .08 .51 / a square bracket open on the left, with a small x on its top bar
1E885 / G O .18 .76 .14 .13 O .18 .22 .14 .13 M .33 .76 L .85 .76 h 1.12 .49 v .85 .22 L .33 .22 D .65 1.02 1.35-4 / a wide bow open on the left whose ends are rings, with a dot above
1E886 / G M .05 .73 C .05 .87 .13 .91 .25 .90 C .40 .88 .44 .80 .67 .91 L .23 .06 C .40 .17 .50 .06 .64 .06 C .77 .06 .83 .13 .79 .25 / like the letter Z with a wavy top and foot
1E887 / G W .6 O .16 .73 .12 .12 O .16 .28 .12 .12 M .16 .86 L .73 .86 h 1.08 .50 v .73 .15 L .16 .15 M .61 .50 L 1.38 .50 M .61 .67 L .61 .33 M 1.38 .67 L 1.38 .33 / a wide bow open on the left whose ends are rings, crossed by a bar with short uprights at its ends
1E888 / G W .8 O .51 .49 .19 .19 M .51 .90 L .51 .68 M .34 .90 L .68 .90 M .51 .30 L .51 .06 M .34 .06 L .68 .06 M .06 .49 L .32 .49 M .06 .65 L .06 .33 M .70 .49 L .96 .49 M .96 .65 L .96 .33 / a ring with four arms, each with a short bar at its end
1E889 / G M .06 .92 L .06 .06 M .06 .37 C .06 .54 .21 .62 .35 .62 h .62 .35 C .62 .17 .52 .08 .37 .06 D .38 .88 1.35-4 / like the small letter h whose right leg bends in, with a dot above
1E88A / G M .45 .91 L .85 .52 L .45 .12 L .06 .52 Z D .45 .52 1.35-4 / a square on its corner, with a dot inside
1E88B / G W .6 M .45 .91 L .85 .52 L .45 .12 L .06 .52 Z M .87 .91 L .54 .60 M .04 .12 L .37 .44 / a square on its corner, with a slanting stroke across the upper right side and one across the lower left side
1E88C / G O .19 .77 .13 .13 M .19 .63 L .19 .06 M .19 .48 L .69 .48 M .69 .90 L .69 .33 O .69 .19 .13 .13 / like the letter H, with a ring at the top of the left stem and one at the foot of the right stem
1E88D / G M .06 .92 L .47 .17 L .88 .92 D .47 -.10 1.35-4 / like the letter V, with a dot below
1E88E / G W .8 M .46 .92 L .46 .06 M .46 .83 L .27 .83 h .06 .65 v .27 .49 L .46 .49 M .73 .87 L .08 .06 D .25 1.07 1.35-4 / like the letter R turned round, crossed by a slanting stroke, with a dot above
1E88F / G M .09 .13 L .52 .92 L .95 .13 M .23 .50 L .81 .50 M .59 .31 C .59 -.02 .06 .10 .05 -.23 / like the letter A, with a tail from the middle that swings down to the left
1E890 / G M .51 .92 L .51 .06 M .06 .92 C .06 .67 .24 .49 .51 .49 C .24 .49 .06 .31 .06 .06 M .30 .79 L .74 .79 / like the letter K turned round with round arms, and a bar across the top of the stem
1E891 / G W .8 O .22 .77 .13 .13 O .78 .77 .13 .13 M .22 .63 L .22 .34 C .22 .14 .35 .06 .50 .06 C .66 .06 .78 .14 .78 .34 L .78 .63 M .03 .22 L .44 .58 / like the letter U with a ring at each end, and a slanting stroke across the left side
1E892 / G O .90 .76 .14 .14 O .90 .23 .14 .14 M .76 .76 L .06 .76 L .06 .23 L .76 .23 / a square bracket open on the right whose ends are rings
1E893 / G M .41 .92 L .41 .06 M .41 .85 L .27 .85 h .06 .68 v .27 .51 L .41 .51 M .27 .51 h .06 .34 v .27 .17 L .41 .17 M .41 .69 L .58 .69 h .80 .50 v .58 .31 L .41 .31 / like the letter B turned round, with a bow on the right side
1E894 / G W .8 O .15 .86 .12 .12 O .15 .15 .12 .12 M .22 .76 C .33 .60 .50 .50 .74 .50 M .22 .25 C .33 .40 .50 .50 .74 .50 M .48 .88 L .20 .47 / two bent strokes that meet in a point at the right and start in rings, with a slanting stroke across the upper one
1E895 / G M .14 .90 L .57 .90 L .57 .06 L .14 .06 Z M .02 .34 L .70 .63 / a tall box crossed by a slanting stroke
1E896 / G W .7 M .43 .85 C .38 .90 .29 .90 .23 .90 h .06 .77 v .23 .63 L .38 .63 L .38 .35 L .54 .35 h .71 .20 C .71 .10 .62 .06 .52 .06 C .44 .06 .39 .07 .34 .12 M .15 .39 L .62 .60 / like the digit 5 joined to a letter C above, with a slanting stroke across the middle
1E897 / G O .14 .17 .12 .12 O .88 .17 .12 .12 M .19 .29 L .51 .92 L .84 .29 / like the letter V upside down whose ends are rings
1E898 / G O .15 .86 .12 .12 O .15 .15 .12 .12 M .22 .76 C .33 .60 .50 .50 .74 .50 M .22 .25 C .33 .40 .50 .50 .74 .50 / two bent strokes that meet in a point at the right and start in rings
1E899 / G W .8 M .64 .92 C .42 .75 .32 .48 .32 .23 O .51 .23 .19 .17 M .51 .40 C .31 .40 .13 .31 .05 .13 M .11 .77 L .70 .77 M .11 .57 L .70 .57 / a bent stem that ends in a loop with a tail to the left, crossed near the top by two bars
1E89A / G M .05 .86 L .05 .15 M .05 .51 L .98 .51 M .43 .77 L .43 .25 D .74 .77 1.35-4 / a stem with a long bar to the right, crossed by a short upright, and a dot above the bar
1E89B / G W .5 M .23 .87 C .31 .90 .38 .90 .45 .90 h .62 .78 v .45 .66 L .29 .66 M .29 .34 L .45 .34 h .62 .21 C .62 .10 .52 .06 .42 .06 C .35 .06 .29 .07 .23 .12 M .02 .50 L .75 .50 M .29 .66 L .29 .34 D .83 .70 1.35-4 D .83 .30 1.35-4 / two bows open on the left, one above the other, with a bar between them and two dots on the right
1E89C / G M .27 .74 L .23 .74 h .06 .59 v .23 .43 L 1.04 .43 M .80 .74 L .80 .15 D .48 .69 1.35-4 / a bar whose left end bends back over it, crossed by an upright, with a dot above
1E89D / G M .06 .64 L .80 .64 L .80 .32 L .06 .32 Z M .80 .48 L 1.42 .48 M 1.42 .67 L 1.42 .29 / a wide box with a bar to the right that ends in a short upright
1E89E / G M .06 .92 L .06 .71 v .26 .51 h .47 .71 L .47 .92 M .26 .51 L .26 .28 M .05 .28 L .48 .28 D .12 .06 1.3-5 D .40 .06 1.3-5 / like the letter Y with round arms on a short foot, with two dots below
1E89F / G W .5 O .19 .49 .14 .14 O 1.25 .49 .14 .14 M .34 .49 L 1.11 .49 M .53 .72 L .53 .26 M .72 .72 L .72 .26 M .91 .72 L .91 .26 / two rings joined by a bar, with three short uprights across the bar
1E8A0 / G M .03 .65 L .54 .18 L .83 .55 L 1.23 .16 M 1.19 .54 L .83 .17 / a zigzag that falls, rises and falls again, with a slanting stroke across the end
1E8A1 / G O .39 .51 .35 .35 M .39 .86 L .39 .16 / a ring with an upright inside
1E8A2 / G O .19 .49 .14 .14 O 1.25 .49 .14 .14 M .34 .49 L 1.11 .49 M .72 .72 L .72 .26 / two rings joined by a bar, with a short upright across the bar
1E8A3 / G M .28 .90 L .28 .72 M .06 .06 L .53 .72 L .03 .72 L .50 .06 / like the letter X closed at the top by a bar, with a short stem on the bar
1E8A4 / G W .8 O .16 .77 .13 .13 O .88 .77 .13 .13 M .16 .63 L .88 .63 M .30 .77 L .30 .06 M .75 .77 L .75 .06 M .09 .38 L .51 .38 / two stems with a ring at the top of each on the outer side, joined by a bar, with a short bar across the left stem
1E8A5 / G O .82 .77 .14 .13 M .67 .77 L .06 .77 L .06 .50 L .60 .50 L .29 .06 D .11 .23 1.35-4 / a square bracket open on the right with a ring at the top right end and a slanting leg below, and a dot on the left
1E8A6 / G M .05 .90 L .66 .90 L .05 .06 L .66 .06 Z D .08 .48 1.35-4 D .64 .48 1.35-4 / an hourglass, with a dot on each side
1E8A7 / G M .41 .92 L .41 .06 M .41 .84 L .58 .84 h .78 .67 v .58 .51 L .28 .51 h .06 .35 v .28 .18 L .41 .18 D .16 .76 1.35-4 / a stem with a bow at the upper right and one at the lower left, and a dot at the upper left
1E8A8 / G O .39 .51 .37 .37 D .39 .68 1.3-6.5 D .39 .34 1.3-6.5 D .22 .51 1.3-6.5 D .57 .51 1.3-6.5 / a ring with four dots inside
1E8A9 / G M .05 .90 L .66 .90 L .05 .06 L .66 .06 Z / an hourglass
1E8AA / G W .6 M .06 .45 L .75 .45 h 1.00 .28 v .75 .12 L .06 .12 Z M .48 .90 L .48 .45 M .24 .90 L .72 .90 D .29 .67 1.1-4.5 D .67 .67 1.1-4.5 / a flat ring with a square left end, with a letter T on top and a dot on each side of its stem
1E8AB / G O .39 .51 .35 .35 M .39 .86 L .39 .16 M .05 .51 L .74 .51 / a ring with a cross inside
1E8AC / G O .82 .67 .14 .14 M .67 .67 L .06 .67 L .06 .33 L .38 .33 M .28 .93 L .52 .67 / a square bracket open on the right with a ring at the top right end, and a slanting stroke on the top bar
1E8AD / G M .35 .92 L .35 .69 C .35 .43 .23 .19 .04 .06 M .09 .67 L .60 .67 / a stem that bends to the left at the foot, crossed by a bar
1E8AE / G M .02 .48 L 1.24 .48 M .02 .19 L 1.24 .19 D .33 .75 1.35-4 D .62 .75 1.35-4 D .92 .75 1.35-4 / two wide bars with three dots above
1E8AF / G M .05 .08 C .05 .43 .30 .67 .62 .67 C .93 .67 1.18 .43 1.18 .08 M .05 .87 C .05 .53 .30 .26 .62 .26 C .93 .26 1.18 .53 1.18 .87 D .62 .94 1.35-4 / a wide arch and a wide bowl that cross at both sides, with a dot above
1E8B0 / G W .7 M .06 .64 L 1.01 .64 h 1.25 .48 v 1.01 .31 L .06 .31 Z M .51 .88 L .67 .23 M .67 .23 L .54 .06 O .79 .13 .13 .12 / a long flat ring with a square left end, crossed by a leaning stem that ends in a ring below
1E8B1 / G M .06 .64 L 1.01 .64 h 1.25 .48 v 1.01 .31 L .06 .31 Z M .57 .31 L .38 .06 / a long flat ring with a square left end, and a short slanting stroke below
1E8B2 / G M .04 .90 L .34 .64 L .63 .90 M .34 .64 L .34 .32 M .04 .06 L .34 .32 L .63 .06 M .14 .40 L .53 .56 / a stem that forks at the top and at the foot, with a slanting stroke across the middle
1E8B3 / G W .8 O .28 .78 .13 .13 M .28 .64 L .28 .06 M .05 .40 L .51 .40 M .05 .56 L .05 .25 M .51 .56 L .51 .25 / a stem with a ring at the top, crossed by a bar with short uprights at its ends
1E8B4 / G W .8 M .30 .92 L .30 .19 M .09 .79 L .52 .79 M .30 .55 L .59 .55 h .81 .66 C .81 .72 .80 .76 .77 .80 M .02 .32 L .42 .32 h .58 .18 v .43 .06 h .30 .19 / a stem that ends in a loop, crossed near the top by a bar, with an arm to the right that turns up and a bar at the lower left
1E8B5 / G M .08 .21 C .00 .35 .10 .49 .21 .49 L .71 .49 O .71 .63 .14 .14 M .57 .63 C .57 .38 .69 .26 .87 .26 C 1.06 .26 1.17 .38 1.17 .53 D .31 .76 1.35-4 / a wave with a loop in it: a hook at the left, a loop, and a bowl at the right, with a dot above
1E8B6 / G M .69 .90 L .30 .90 h .06 .69 v .30 .48 L .69 .48 M .30 .48 h .06 .27 v .30 .06 L .69 .06 D .28 1.17 1.3-5 D .56 1.17 1.3-5 D .42 1.39 1.3-5 / like the digit 3 turned round, with straight ends and three dots above
1E8B7 / G M .06 .64 L 1.01 .64 h 1.25 .48 v 1.01 .31 L .06 .31 Z O .60 .78 .13 .13 / a long flat ring with a square left end, and a small ring on top
1E8B8 / G W .8 O .22 .39 .17 .17 M .22 .57 L .97 .57 M .94 .57 L 1.13 .57 M .60 .79 L .60 .33 M .86 .79 L .86 .33 / a ring with a bar at the top to the right, crossed by two short uprights
1E8B9 / G O .39 .51 .35 .35 D .39 .51 1.35-4 / a ring with a dot inside
1E8BA / G O .39 .51 .35 .35 O .39 .51 .12 .12 D .39 1.10 1.35-4 M .65 .77 L .88 1.00 / a small ring inside a big ring, with a dot above and a short slanting stroke at the upper right
1E8BB / G O .33 .35 .28 .26 O .57 .54 .28 .26 M .76 .73 L 1.01 .96 / two rings that cross, with a short slanting stroke at the upper right
1E8BC / G O .39 .51 .35 .35 O .39 .51 .12 .12 D .39 -.09 1.35-4 / a small ring inside a big ring, with a dot below
1E8BD / G M .03 .82 L .44 .41 L .71 .79 L 1.05 .49 M .42 .80 L .07 .44 O 1.14 .38 .13 .13 / a zigzag that falls, rises and falls again to a ring, with a slanting stroke across the start
1E8BE / G M .46 .90 L .46 .06 M .03 .52 L .46 .90 L .88 .52 D .20 .28 1.35-4 D .71 .28 1.35-4 / an arrow that points up, with a dot on each side of its stem
1E8BF / G W .8 M .65 .92 C .62 .67 .46 .54 .17 .54 O .17 .68 .13 .14 M .31 .68 L .41 .31 O .55 .30 .13 .14 M .55 .44 C .27 .44 .10 .27 .06 .06 / two loops joined by a slanting stroke; one has a tail that rises to the right, the other one that falls to the left
1E8C0 / G M .06 .06 L .54 .92 L 1.02 .06 M 1.03 .70 L .52 .30 / like the letter V upside down, with a slanting stroke across the right side
1E8C1 / G M .06 .92 C .06 .58 .24 .34 .58 .34 L .91 .34 M .58 .63 L .58 .06 / a stroke that bends to the right into a bar, crossed by a short upright
1E8C2 / G D .06 .49 1.35-4 M .29 .68 L 1.27 .68 M .29 .30 L 1.27 .30 / two wide bars with a dot on the left
1E8C3 / G M .82 .74 C .72 .87 .62 .90 .47 .90 h .06 .49 v .47 .06 C .62 .06 .72 .11 .82 .24 D .45 .49 1.35-4 / like the letter C, with a dot inside
1E8C4 / G M .49 .92 L .49 .06 M .02 .48 L .98 .48 D .22 .76 1.35-4 / a cross, with a dot at the upper left
1E8C7 / G M .06 .92 L .06 .06 / the digit one: a plain stem
1E8C8 / G M .81 .74 L .04 .35 L .83 .35 / the digit two: an angle that points to the left
1E8C9 / G M .06 .06 L .06 .77 M .06 .48 v .26 .28 h .46 .46 L .46 .77 M .46 .46 v .66 .28 h .87 .46 L .87 .77 / the digit three: two bowls side by side, with a stem down at the left
1E8CA / G M .06 .71 L .06 .51 L .92 .51 L .04 .06 D .46 .79 1.35-4 / the digit four: a bar with a short upright at the left end and a slanting stroke back from its right end, and a dot above
1E8CB / G O .28 .70 .22 .21 O .28 .27 .24 .21 / the digit five: like our digit 8
1E8CC / G O .43 .28 .24 .22 M .02 .97 C .40 .88 .67 .58 .67 .27 / the digit six: a ring with a tail that rises to the left
1E8CD / G O .43 .28 .24 .22 M .02 .90 C .40 .88 .67 .58 .67 .27 M .54 .96 L .11 .61 / the digit seven: a ring with a tail that rises to the left, crossed by a slanting stroke
1E8CE / G M .11 .90 C .50 .88 .76 .67 .76 .38 C .76 .14 .58 .06 .37 .06 C .13 .06 .05 .14 .05 .27 C .05 .38 .13 .42 .25 .42 C .38 .42 .47 .37 .47 .25 D .22 .67 1.35-4 / the digit eight: a bow that curls in at the foot, with a dot inside
1E8CF / G M .06 .06 L .06 .73 v .24 .97 h .41 .75 D .28 .48 1.35-4 / the digit nine: a stem whose top bends over to the right, with a dot on the right
""")
MARKS_ = {
    0x1E8D0: ("bot", "M -.34 -.5 L .34 -.08", "tens: a slanting stroke below the digit"),
    0x1E8D1: ("bot", "W .5 M .14 -.06 L .14 -.7 M .14 -.06 L -.04 -.06 C -.26 -.06 -.26 -.38 -.04 -.38 L .14 -.38 M .32 -.12 L -.16 -.7", "hundreds: like the letter R turned round, crossed by a slanting stroke, below the digit"),
    0x1E8D2: ("bot", "W .2 M -0.10 -.06 L -0.10 -.2 M 0.10 -.06 L 0.10 -.2 M .12 -.34 L .12 -.5 C .12 -.78 -.22 -.78 -.22 -.54", "thousands: two short uprights over a hook, below the digit"),
    0x1E8D3: ("bot", "W .2 M -0.20 -.06 L -0.20 -.2 M 0.00 -.06 L 0.00 -.2 M 0.20 -.06 L 0.20 -.2 M .12 -.34 L .12 -.5 C .12 -.78 -.22 -.78 -.22 -.54", "ten thousands: three short uprights over a hook, below the digit"),
    0x1E8D4: ("bot", "W .2 M -0.30 -.06 L -0.30 -.2 M -0.10 -.06 L -0.10 -.2 M 0.10 -.06 L 0.10 -.2 M 0.30 -.06 L 0.30 -.2 M .12 -.34 L .12 -.5 C .12 -.78 -.22 -.78 -.22 -.54", "hundred thousands: four short uprights over a hook, below the digit"),
    0x1E8D5: ("bot", "W .2 M -0.40 -.06 L -0.40 -.2 M -0.20 -.06 L -0.20 -.2 M 0.00 -.06 L 0.00 -.2 M 0.20 -.06 L 0.20 -.2 M 0.40 -.06 L 0.40 -.2 M .12 -.34 L .12 -.5 C .12 -.78 -.22 -.78 -.22 -.54", "millions: five short uprights over a hook, below the digit"),
    0x1E8D6: ("bot", "W .2 M -0.50 -.06 L -0.50 -.2 M -0.30 -.06 L -0.30 -.2 M -0.10 -.06 L -0.10 -.2 M 0.10 -.06 L 0.10 -.2 M 0.30 -.06 L 0.30 -.2 M 0.50 -.06 L 0.50 -.2 M .12 -.34 L .12 -.5 C .12 -.78 -.22 -.78 -.22 -.54", "ten millions: six short uprights over a hook, below the digit"),
}
ABOUT = "Mende Kikakui runs from right to left. Each letter is a syllable, made of rings, stems, bars and dots. The digits take a sign below them for tens, hundreds and more."
alphabet(globals(), FORMS, words=NOTES, bold=0.62, high=1.16, depth=0.35, marks=MARKS_, pairs=lambda a, b: False)
METRICS = (1410, -810)
_l = [chr(u) for u in FORMS]
_words = " ".join("".join(_l[(i * a + b) % len(_l)] for a, b in ((1, 0), (7, 3), (5, 1), (3, 2))[:2 + i % 3]) for i in range(len(_l)))
_m = [chr(u) for u in MARKS_]; _d = [chr(u) for u in range(0x1E8C7, 0x1E8D0)]; _words += " " + " ".join(d + m for d in _d for m in _m)
QA = dict(
    code="Mend", ocr=None, letters=[c for c in _l if c not in ""], words=_words, ref="𞠧", marks=_m, joined=False,
    trusted=["npm/noto-sans-mende-kikakui", "noto/NotoSansMendeKikakui-Regular.ttf"], pointed=_words, room=(-1000, 1830))
ACCEPTED = {"a sharp corner in bold, drawn like the corners of Arbux Sans's Z, N and M": "𞡉𞡑𞡙𞡣𞡤𞡥𞡦𞡱𞢣𞢥𞢦𞢩𞣈𞣊", "where two strokes meet": "𞠺𞠽𞡇𞡎𞡒𞡘𞡨𞡰𞡴𞢂𞢄𞢇𞢤𞢸𞢻"}      # looked at zoomed in (qa_zoom.py)
