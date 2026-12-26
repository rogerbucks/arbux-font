"""Arbux Syriac: original drawings for Syriac and the living Aramaic languages, and Malayalam in Syriac letters. A preview until native readers approve it.

Letters that join along a bar on the line, from right to left. Drawn with tools/alphabet.py. What every character must look like: docs/scripts/syriac.txt.
"""
from alphabet import alphabet, table

SCRIPT = dict(tag="syrc", lang="syr", rtl=True)
GALLERY = ("Middle East", "Syriac and modern Aramaic", "ܣܘܪܝܝܐ")
FORMS, NOTES = table("""
700 / G D .19 .28 1.2-8 D .39 .48 1.2-8 D .39 .08 1.2-8 D .59 .28 1.2-8 / the end of a paragraph: four dots in a diamond
701 / G D .20 .49 / a full stop above the line: one dot
702 / G D .17 -.08 / a full stop below the line: one dot
703 / G D .17 .29 D .17 .64 / two dots, one above the other, high
704 / G D .17 .10 D .17 -.24 / two dots, one above the other, low, on and below the line
705 / G D .20 .49 D .52 .49 / two dots side by side, high
706 / G D .17 .40 D .38 .06 / two dots aslant, the left one higher
707 / G D .38 .40 D .17 .06 / two dots aslant, the right one higher
708 / G D .17 .63 D .38 .30 / two dots aslant, high, the left one higher
709 / G D .17 .10 D .38 -.22 / two dots aslant, low, the left one higher
70A / G M .17 .64 L .61 .64 M .27 .64 L .27 .80 M .51 .64 L .51 .80 D .39 .38 1.15 D .39 .08 1.15 / a sign for a shortened word: a bar with two short horns, and two dots under it
70B / G M .17 .81 L 1.06 .81 D .61 .58 1.2 / a sign that marks a passage: a high bar with a dot under it
70C / G W .4 M .18 .95 L .64 .50 F .78 .61 .78 .36 .53 .36 / a sign that ends a marked passage: an arrow that points down to the right
70D / G M .15 .46 L .86 .46 M .50 .82 L .50 .11 D .29 .68 .85 D .72 .68 .85 D .29 .25 .85 D .72 .25 .85 / a sign that marks an added passage: a cross with four dots
70F / G M .11 .85 L 1.30 .85 D .11 .85 D .70 .85 D 1.30 .85 / the sign for shortened words and numbers: a high bar with three dots on it (it doesn't stretch over the letters yet)
710 / G M 1.18 .76 C .98 .55 .74 .45 .45 .45 L .14 .45 L .22 .06 M .45 .45 (i C .68 .45 .78 .15 1.02 .06 ) (r C .68 .45 .71 .06 1.06 .06 ) J 1.06 .06 1.06 .06 / like a reversed K whose left stem is short: a point at the left, an arm that rises to the right and a leg that comes down to the line
712 / G M .44 .52 L .94 .52 C 1.09 .52 1.14 .43 1.14 .28 C 1.14 .12 1.08 .06 .94 .06 (n L .28 .06 C .18 .06 .13 .06 .10 .14 ) (l L .54 .06 ) J .54 .06 .94 .06 / like a square C turned round, open at the left, with a long bar along the line
713 / G M .62 .68 C .85 .35 1.12 .06 1.73 -.45 (n M .08 .06 C .46 .06 .77 .06 .98 -.02 ) (l M .42 .06 C .68 .06 .82 .06 .98 -.02 ) C 1.23 -.12 1.46 -.27 1.73 -.45 Q J .42 .06 1.14 .06 / a long stroke that slants from the upper left to below the line, and a second one that runs into it from the left
714 / G M .62 .68 C .85 .35 1.12 .06 1.73 -.45 (n M .08 .06 C .46 .06 .77 .06 .98 -.02 ) (l M .42 .06 C .68 .06 .82 .06 .98 -.02 ) C 1.23 -.12 1.46 -.27 1.73 -.45 D .58 .30 1.2 Q J .42 .06 1.14 .06 / like gamal, with a dot between its two strokes
715 / G M .06 .52 L .38 .52 C .48 .52 .50 .46 .51 .38 (i L .56 .06 ) (r L .54 .17 C .55 .06 .58 .06 .68 .06 ) D .25 .20 J .68 .06 .68 .06 / like a 7: a bar and a stem, with a dot under the bar
716 / G M .06 .52 L .38 .52 C .48 .52 .50 .46 .51 .38 (i L .56 .06 ) (r L .54 .17 C .55 .06 .58 .06 .68 .06 ) J .68 .06 .68 .06 / like a 7: a bar and a stem
717 / G M .32 .06 C .20 .10 .14 .18 .14 .28 C .14 .45 .23 .52 .38 .52 L .88 .52 C 1.04 .52 1.09 .42 1.09 .28 C 1.09 .13 1.03 .06 .92 .06 L .87 .06 M .67 .52 L .53 .06 J .92 .06 .92 .06 / a wide arch, bent in at both ends, with a slanting stroke in its middle
718 / G M .49 .06 L .40 .06 C .23 .06 .12 .14 .12 .28 C .12 .44 .25 .53 .39 .53 C .55 .53 .62 .42 .64 .29 (i L .69 .06 ) (r C .65 .13 .69 .06 .80 .06 ) J .80 .06 .80 .06 / like a round letter a: a bowl open at the foot, with a stem at its right
719 / G M .14 .56 L .22 .06 (r M .21 .17 C .22 .06 .26 .06 .35 .06 ) J .35 .06 .35 .06 / a short stem that leans to the left
71A / G M .75 .42 C .75 .29 .79 .27 .79 .18 C .79 .06 .72 .06 .65 .06 C .52 .06 .45 .12 .45 .23 L .42 .42 M .45 .23 C .45 .11 .35 .06 .28 .06 (n C .18 .06 .13 .09 .10 .14 ) J .28 .06 .65 .06 / two short teeth joined by a cup on the line
71B / G M .41 .94 L .87 -.29 C .91 -.39 .95 -.42 1.00 -.42 C 1.12 -.42 1.28 -.15 1.28 .06 (n L .28 .06 C .18 .06 .13 .06 .10 .14 ) (l L .58 .06 ) J .58 .06 1.28 .06 / a tall stroke that leans to the left and goes below the line, where it turns back up to a bar on the line
71C / G M .41 .94 L .87 -.29 C .91 -.39 .95 -.42 1.00 -.42 C 1.12 -.42 1.28 -.15 1.28 .06 (n L .28 .06 C .18 .06 .13 .06 .10 .14 ) (l L .58 .06 ) D 1.05 -.14 .95-6 J .58 .06 1.28 .06 / like teth, with a dot in the space below the line
71D / G (n M .13 .24 C .18 .19 .21 .11 .21 .06 C .21 -.02 .18 -.09 .13 -.14 ) (l M .20 .32 C .21 .25 .23 .21 .23 .15 C .23 .06 .18 .06 .10 .06 L .08 .06 ) J .10 .06 .20 .06 / a very small bow, half above and half below the line; joined at the left, a small tooth on the bar
71E / G M .32 .06 C .20 .10 .14 .18 .14 .28 C .14 .45 .23 .52 .38 .52 L .88 .52 C 1.04 .52 1.09 .42 1.09 .28 C 1.09 .13 1.03 .06 .92 .06 L .87 .06 M .67 .52 L .53 .06 M .92 .06 L 1.37 .06 C 1.45 .06 1.49 .11 1.48 .18 C 1.48 .25 1.45 .27 1.45 .34 D .66 .98 .85 D .52 .77 .85 D .80 .77 .85 D .60 -.17 J 1.37 .06 1.37 .06 / the letters yudh and he written as one: a wide arch and a small tooth on a bar, with three dots above and one below
71F / G (n M .16 .51 C .14 .45 .14 .40 .14 .35 C .14 .15 .25 .02 .38 .02 C .52 .02 .55 .13 .58 .26 C .60 .40 .63 .45 .72 .45 C .83 .45 .91 .31 1.00 .10 C 1.08 -.08 1.17 -.31 1.22 -.47 Q J .31 .06 1.02 .06 ) (l M .12 .44 C .18 .49 .24 .52 .32 .52 C .42 .52 .52 .45 .62 .32 L .76 .12 C .78 .06 .78 .06 .72 .06 L .15 .06 J .15 .06 .72 .06 ) / a wave: a cup, then an arch whose right end goes far below the line; joined at the left, an arch that runs back into a bar on the line
720 / G M .42 .98 L .72 .15 C .75 .06 .74 .06 .68 .06 (n L .28 .06 C .18 .06 .13 .06 .10 .14 ) (l L .50 .06 ) J .50 .06 .69 .06 / a tall stroke that leans to the left, on a bar
721 / G (n M .10 .58 C .27 .52 .42 .50 .60 .50 C .73 .50 .81 .52 .88 .52 C 1.00 .52 1.04 .42 1.04 .27 C 1.04 .12 .98 .06 .85 .06 C .69 .06 .59 .15 .59 .31 L .60 .50 M .59 .31 C .58 .12 .48 -.08 .33 -.22 ) (l M .12 .58 C .27 .50 .42 .50 .65 .50 C .75 .50 .81 .52 .90 .52 C 1.02 .52 1.05 .42 1.05 .27 C 1.05 .12 .98 .06 .85 .06 C .77 .06 .72 .06 .67 .12 M .65 .50 C .64 .31 .58 .06 .23 .06 L .18 .06 ) J .23 .06 .85 .06 / a bar with a bowl under its right half, whose left side runs on down below the line; joined at the left, that side turns into the bar
722 / G (a M .13 .09 C .54 -.06 .96 -.22 1.45 -.34 J .37 .06 .37 .06 ) (f M .37 .06 L .13 .06 C .17 -.06 .31 -.31 .46 -.52 Q J .37 .06 .37 .06 ) (l M .18 .56 C .20 .38 .25 .23 .25 .14 C .25 .06 .21 .06 .14 .06 L .08 .06 J .14 .06 .22 .06 ) / a long stroke that slants down below the line to the right; joined at the right it bends back; joined at the left, a short stem on the bar
723 / G M .60 .06 C .60 .31 .57 .53 .37 .53 C .22 .53 .14 .42 .14 .28 C .14 .13 .22 .06 .35 .06 L .85 .06 C 1.00 .06 1.06 .15 1.06 .29 C 1.06 .45 .99 .53 .85 .53 C .68 .53 .60 .40 .60 .23 J .35 .06 .85 .06 / two round bowls side by side on a bar
724 / G M .60 .06 C .60 .31 .57 .53 .37 .53 C .22 .53 .14 .42 .14 .28 C .14 .13 .22 .06 .35 .06 L .85 .06 C 1.00 .06 1.06 .15 1.06 .29 C 1.06 .45 .99 .53 .85 .53 C .68 .53 .60 .40 .60 .23 (n M .60 .06 L .60 -.17 ) J .35 .06 .85 .06 / two round bowls side by side on a bar, with a short stem below the line
725 / G M .45 .53 C .62 .31 .83 .06 1.08 .06 L 1.20 .06 M 1.17 .06 (n L .28 .06 C .18 .06 .13 .06 .10 .14 ) (l L .50 .06 ) J .50 .06 1.08 .06 / a short slanting stroke that runs down into a bar on the line
726 / G M .93 .35 C .85 .33 .75 .32 .68 .32 C .54 .32 .45 .38 .45 .50 C .45 .63 .54 .71 .65 .71 C .77 .71 .83 .62 .88 .48 L .98 .17 C 1.01 .09 1.00 .06 .94 .06 (n L .28 .06 C .18 .06 .13 .06 .10 .14 ) (l L .58 .06 ) J .58 .06 .95 .06 / a ring at the top of a leaning stem, on a bar
727 / G M .62 .40 C .62 .32 .67 .28 .73 .28 C .83 .28 .89 .34 .89 .44 C .89 .55 .79 .62 .65 .62 C .48 .62 .37 .51 .37 .37 C .37 .17 .50 .06 .73 .06 L 1.02 .06 M .69 .06 (n L .28 .06 C .18 .06 .13 .06 .10 .14 ) (l L .50 .06 ) D .49 .84 D .78 .84 J .50 .06 .96 .06 / a curl that turns inwards, on a bar, with two dots above
728 / G (i M .68 .18 C .67 .06 .58 .06 .49 .09 ) (r M .72 .06 C .62 .06 .58 .06 .49 .10 ) C .42 .12 .37 .13 .32 .13 C .23 .13 .18 .06 .18 -.02 C .18 -.11 .26 -.14 .38 -.18 C .55 -.22 .65 -.25 .65 -.34 C .65 -.43 .50 -.45 .31 -.45 L -.25 -.44 J .72 .06 .72 .06 / a wave from the line down to a long bar below the line that runs to the left
729 / G M .62 .06 L .81 .06 C .94 .06 .97 .11 .97 .28 C .97 .46 .94 .52 .78 .52 L .58 .52 C .43 .52 .39 .46 .39 .33 C .39 .17 .45 .06 .62 .06 (n M .46 .13 C .42 .06 .35 .06 .28 .06 C .19 .06 .13 .06 .10 .12 ) (l M .62 .06 L .50 .06 ) J .50 .06 .81 .06 / a square ring on the line, with a short tail at the left
72A / G M .06 .52 L .38 .52 C .48 .52 .50 .46 .51 .38 (i L .56 .06 ) (r L .54 .17 C .55 .06 .58 .06 .68 .06 ) D .28 .77 J .68 .06 .68 .06 / like a 7: a bar and a stem, with a dot above the bar
72B / G M .38 .52 L .89 .52 M .64 .52 L .64 .06 (i M 1.17 .15 C 1.12 .06 1.07 .06 .98 .06 L .64 .06 ) (r M .98 .06 L .64 .06 ) (n L .28 .06 C .18 .06 .13 .06 .10 .14 ) (l L .42 .06 ) J .42 .06 .92 .06 / a short stem with a bar across its top, on a long bar whose free ends turn up
72C / G M .24 .96 L .50 .23 C .55 .11 .52 .06 .37 .06 C .23 .06 .12 .06 .12 .18 C .12 .37 .42 .50 .65 .50 C .72 .50 .75 .44 .78 .36 (i L .86 .06 ) (r L .82 .18 C .84 .06 .88 .06 .98 .06 ) J .98 .06 .98 .06 / a tall stroke that leans to the left and bends round into a loop, which it crosses and which ends in a short stem at the right
72D / G M .75 .85 L .46 .52 L .94 .52 C 1.09 .52 1.14 .43 1.14 .28 C 1.14 .12 1.08 .06 .94 .06 (n L .28 .06 C .18 .06 .13 .06 .10 .14 ) (l L .54 .06 ) J .54 .06 .94 .06 / like beth, with a slanting stroke at the upper left
72E / G M .62 .68 C .85 .35 1.12 .06 1.73 -.45 (n M .08 .06 C .46 .06 .77 .06 .98 -.02 ) (l M .42 .06 C .68 .06 .82 .06 .98 -.02 ) C 1.23 -.12 1.46 -.27 1.73 -.45 M .83 .91 C .92 .80 .97 .74 .97 .66 C .97 .55 .85 .51 .71 .57 Q J .42 .06 1.14 .06 / like gamal, with a small hook at the top
72F / G M .14 .52 L .46 .52 C .55 .52 .58 .46 .58 .38 (i L .64 .06 ) (r L .62 .17 C .63 .06 .66 .06 .75 .06 ) D .20 .09 D .37 -.17 J .75 .06 .75 .06 / like a 7: a bar and a stem, with two dots aslant under the bar, one of them below the line
74D / G M .14 .32 C .17 .06 .27 -.23 .37 -.45 C .49 -.27 .62 .06 .64 .32 J .58 .06 .58 .06 / like a V that goes below the line
74E / G M .63 .72 C .75 .71 .80 .62 .85 .49 L .98 .17 C 1.01 .09 1.00 .06 .94 .06 (n L .28 .06 C .18 .06 .13 .06 .10 .14 ) (l L .65 .06 ) M .87 1.00 C .95 .89 1.01 .82 1.01 .75 C 1.01 .66 .92 .62 .83 .63 C .78 .64 .75 .65 .72 .68 J .65 .06 .95 .06 / a leaning stem on a bar, with a small hook at its top
74F / G M .51 .83 L .72 .15 C .75 .06 .74 .06 .68 .06 (n L .28 .06 C .18 .06 .13 .06 .10 .14 ) (l L .54 .06 ) O .75 .49 .12 .12 J .54 .06 .69 .06 / a leaning stem on a bar, with a small ring at its right
860 / G O .35 .61 .20 .15 M .35 .75 C .59 .80 .74 .78 .88 .74 C 1.01 .70 1.05 .60 1.04 .50 C 1.02 .35 .91 .29 .78 .29 L .62 .29 M .78 .29 C .92 .29 .99 .22 .99 .13 C .99 .06 .96 .06 .92 .06 (n L .19 .06 C .09 .06 .04 .10 .01 .15 ) (l L .29 .06 ) J .29 .06 .93 .06 / like a 3 whose upper end is a ring, on a bar
861 / G W 0.5 M 1.06 .88 C 1.06 1.07 .96 1.16 .75 1.16 C .55 1.16 .45 1.07 .45 .95 C .45 .84 .55 .78 .68 .78 C .79 .78 .85 .82 .86 .92 M 1.06 .88 C 1.06 1.07 1.14 1.16 1.28 1.16 C 1.47 1.16 1.53 1.03 1.53 .82 C 1.53 .65 1.47 .51 1.27 .51 C .99 .51 .69 .65 .34 .65 C .18 .65 .05 .59 .05 .48 C .05 .36 .19 .32 .37 .32 L 1.25 .32 O 1.25 .19 .24 .14 / a wide letter of three storeys: a curl and an arch above, a long loop to the left in the middle, a flat ring below
862 / G W 0.6 M .46 .85 L .29 .64 C .17 .68 .12 .76 .18 .87 C .26 .96 .39 .93 .48 .85 C .62 .72 .75 .56 .87 .44 C .98 .34 1.11 .38 1.11 .51 C 1.09 .65 .98 .66 .91 .59 L .72 .42 C .65 .36 .65 .26 .65 .15 C .65 .06 .63 .06 .58 .06 (n L .19 .06 C .09 .06 .04 .10 .01 .15 ) (l L .30 .06 ) O .48 .39 .16 .14 J .30 .06 .59 .06 / a ribbon that crosses itself between two loops at the top, and a small ring beside a stem on a bar
864 / G W 0.4 O .40 .78 .20 .14 M .40 .92 C .66 .99 .96 .91 .96 .67 C .96 .51 .88 .41 .76 .34 L .78 .15 C .78 .06 .76 .06 .71 .06 (n L .19 .06 C .09 .06 .04 .10 .01 .15 ) (l L .31 .06 ) O .59 .35 .16 .14 J .31 .06 .73 .06 / like a 3 whose upper and middle ends are rings, on a bar
863 / G M .00 .45 C .39 .31 .76 .17 1.03 .09 C 1.16 .06 1.26 .06 1.34 .06 C 1.45 .06 1.48 .13 1.48 .27 M 1.24 .27 L 1.69 .27 J 1.18 .06 1.36 .06 / a long stroke that slants down to the line, then turns up at the right to a short bar
865 / G M .20 .36 C .09 .39 .07 .47 .12 .54 C .17 .61 .29 .63 .45 .63 C .61 .63 .74 .58 .74 .45 C .74 .32 .63 .26 .53 .26 L .41 .26 M .55 .26 C .65 .25 .69 .18 .69 .11 C .69 .06 .67 .06 .63 .06 (n L .17 .06 C .08 .06 .04 .09 .01 .14 ) (l L .24 .06 ) J .24 .06 .64 .06 / like a 3 on a bar
866 / G M .02 .79 C .12 .86 .20 .88 .31 .88 C .49 .88 .56 .82 .56 .73 C .56 .59 .49 .57 .42 .57 C .33 .58 .31 .62 .25 .62 C .17 .60 .16 .54 .16 .46 C .16 .36 .23 .34 .31 .34 C .44 .34 .56 .35 .56 .21 C .56 .06 .49 .06 .38 .06 C .26 .06 .19 .06 .16 .16 / a tall snake of three bends, open at the left at the top and at the foot
867 / G M .52 .89 C .53 .79 .57 .68 .56 .55 C .54 .32 .35 .06 .14 .06 C .07 .06 .04 .06 .01 .12 J .14 .06 .14 .06 / a tall curve, like a closing bracket whose foot runs to the left
868 / G M .06 .24 C .23 .28 .45 .36 .56 .45 C .65 .54 .60 .62 .47 .62 C .23 .62 .04 .42 .04 .21 C .04 .06 .10 .06 .18 .06 L .97 .06 M .54 .20 L .54 .06 O .98 .18 .17 .13 J .18 .06 .98 .06 / a tall leaning loop, a small tooth and a ring, all on one bar
869 / G M .04 .46 C .14 .41 .14 .29 .07 .15 L .04 .06 L .62 .06 O .61 .18 .17 .13 M .44 .06 C .47 -.04 .45 -.16 .25 -.20 J .62 .06 .62 .06 / a bar on the line with a bent stroke at its left, a ring at its right, and a short tail below
86A / G M .31 .38 C .20 .45 .06 .41 .06 .31 C .06 .16 .18 .06 .37 .06 L 1.20 .06 C 1.37 .06 1.38 .15 1.28 .21 C 1.15 .29 .82 .36 .73 .46 C .67 .54 .84 .57 1.00 .57 C 1.20 .57 1.39 .53 1.32 .43 C 1.21 .32 .79 .22 .64 .06 J 1.20 .06 1.20 .06 / like an 8 lying on a bar, whose left end turns up into a small hook
""")
MARKS_ = {
    0x711: ("top", "M .26 .44 C .14 .3 0 .25 -.12 .25 L -.24 .25 L -.2 .03 M -.06 .25 C .08 .25 .08 .08 .22 .03", "a small alaph above"),
    0x730: ("top", "M -.18 .02 L .22 .38 M .13 .3 L -.2 .36 L -.14 .06", "the vowel a: a small triangle on two legs, leaning, above"),
    0x731: ("bot", "M -.22 -.38 L .18 -.02 M -.13 -.3 L .2 -.36 L .14 -.06", "the vowel a: a small triangle on two legs, leaning, below"),
    0x732: ("top", "M -.04 .04 L .04 .2", "the vowel a: a short slanting stroke above and another below"),
    0x733: ("top", "M -.2 .02 C 0 .1 .16 .22 .15 .34 C .13 .47 -.12 .46 -.14 .3 C -.15 .19 -.07 .14 .02 .13", "the vowel aa: a small loop with a tail, above"),
    0x734: ("bot", "M .2 -.02 C 0 -.1 -.16 -.22 -.15 -.34 C -.13 -.47 .12 -.46 .14 -.3 C .15 -.19 .07 -.14 -.02 -.13", "the vowel aa: a small loop with a tail, below"),
    0x735: ("top", "M -.1 .24 L 0 .4 M 0 .03 L .1 .19", "the vowel aa: two short slanting strokes above, one over the other"),
    0x736: ("top", "M -.24 .06 C -.18 .46 .22 .46 .24 .02 M .04 .35 L -.04 .06", "the vowel e: a small arch with a stroke in it, above"),
    0x737: ("bot", "M .24 -.06 C .18 -.46 -.22 -.46 -.24 -.02 M -.04 -.35 L .04 -.06", "the vowel e: a small cup with a stroke in it, below"),
    0x738: ("bot", "M -.13 -.2 L -.06 -.04 M .07 -.2 L .14 -.04", "the vowel e: two short slanting strokes below, side by side"),
    0x739: ("bot", "M -.21 -.34 L -.14 -.18 M .1 -.18 L .17 -.02", "the vowel ee: two short slanting strokes below, the left one lower"),
    0x73A: ("top", "M -.26 .16 L .08 .42 M -.08 .02 L .26 .28 M -.09 .29 L .09 .15", "the vowel i: a small leaning H above"),
    0x73B: ("bot", "M -.26 -.28 L .08 -.02 M -.08 -.42 L .26 -.16 M -.09 -.15 L .09 -.29", "the vowel i: a small leaning H below"),
    0x73C: ("bot", "M -.04 -.2 L .04 -.04", "the vowel i or u: a short slanting stroke below"),
    0x73D: ("top", "M -.28 .04 L .13 .45 M -.07 .25 L .25 .02 D -.06 .02 .55", "the vowel u: a small leaning T above, with a dot between its legs"),
    0x73E: ("bot", "M -.13 -.45 L .28 -.04 M .07 -.25 L -.25 -.02 D .06 -.02 .55", "the vowel u: a small leaning T below, with a dot between its legs"),
    0x73F: ("top", "M -.04 .04 L .04 .2", "the vowel o: a short slanting stroke above"),
    0x740: ("top", "D -.3 .08", "the sign for she or her: a dot above, at the left"),
    0x741: ("top", "D 0 .08 .85", "the sign for a hard sound: a dot above"),
    0x742: ("bot", "D 0 -.08 .85", "the sign for a soft sound: a dot below"),
    0x743: ("top", "D 0 .08 .85 D 0 .3 .85", "two dots above, one over the other"),
    0x744: ("bot", "D 0 -.08 .85 D 0 -.3 .85", "two dots below, one over the other"),
    0x745: ("top", "D -.13 .08 .85 D .13 .08 .85 D 0 .29 .85", "three dots above, one over two"),
    0x746: ("bot", "D -.13 -.08 .85 D .13 -.08 .85 D 0 -.29 .85", "three dots below, two over one"),
    0x747: ("top", "M -.16 .04 L .16 .28", "the sign for a silent letter: a rising stroke above"),
    0x748: ("bot", "M -.16 -.04 L .16 -.28", "the sign for a silent letter: a falling stroke below"),
    0x749: ("top", "M -.42 .43 L .42 .05 M -.28 .23 L -.16 .47 M -.06 .13 L .06 .37 M .16 .03 L .28 .27", "a sign for singing: a long falling stroke with three short ones across it, above"),
    0x74A: ("top", "M -.27 .29 L .27 .29 M 0 .02 L 0 .56 D -.16 .45 .6 D .16 .45 .6 D -.16 .13 .6 D .16 .13 .6", "the sign for a blessing: a small cross with four dots, above"),
}
ABOUT = "Syriac letters stand on a bar that runs along the line and join their neighbours there, from right to left. Most are a little over half as tall as the tall ones, and some go far below the line. Vowel signs and dots stand above or below a letter."
alphabet(globals(), FORMS, words=NOTES, bold=0.72, high=1.0, depth=0.35, marks=MARKS_, pairs=lambda a, b: False)
MARKS = globals()["MARKS"]; MARKS["uni0732.low"] = (None, "bot", MARKS["uni073C"][2])      # the stroke below: set at the foot of each letter
FEATURES = "feature ccmp {\n sub uni0732 by uni0732 uni0732.low;\n} ccmp;\n" + globals()["FEATURES"]
LEANING = 140                                              # see varstroke.py
METRICS = (1210, -610)
_l = [chr(u) for u in FORMS]
_words = " ".join("".join(_l[(i * a + b) % len(_l)] for a, b in ((1, 0), (7, 3), (5, 1), (3, 2))[:2 + i % 3]) for i in range(len(_l)))
_m = [chr(u) for u in MARKS_]; _c = [c for c in _l if c.isalpha()]; _words += " " + " ".join("".join(l + _m[(i * 3 + j) % len(_m)] for j, l in enumerate(_c[i:i + 3])) for i in range(0, 33, 3))
# The mark for shortened words is a line that programs stretch over a word: its drawing on its own has no fixed shape, so checks 2 and 3 leave it out.
QA = dict(pad=48,
    code="Syrc", ocr=None, letters=[c for c in _l if c != "\u070F"], words=_words, ref="ܠ", marks=_m, joined=False,
    trusted=["npm/noto-sans-syriac", "noto/NotoSansSyriac-Regular.ttf"], pointed=_words, room=(-900, 1430))
ACCEPTED = {"a sharp corner in bold, drawn like the corners of Arbux Sans's Z, N and M": "܏ࡧ", "where two strokes meet": "ܩݎࡠࡡࡨࡩܐܓܔܙܝܮݍ"}      # looked at zoomed in (qa_zoom.py)
CORRECTIONS = {                                             # the description file: where measuring the published font gives a wrong answer
    0x0732: {"where": "above and below"},      # one stroke stands above the letter and one below it
    0x070F: {"below": "yes/no"},      # the published font stands the sign on end, as a picture of a control sign
}
