"""Arbux Dogra: original drawings for Dogri, a language of Jammu, in its old script. A preview until native readers approve it.

Letters under a short bar, with stems, rings and solid blobs. Drawn with tools/alphabet.py. What every character must look like: docs/scripts/dogra.txt.
"""
import re

from alphabet import Grid, K, alphabet, draw, table

SCRIPT = dict(tag="dogr", lang="doi-Dogr")
FORMS, NOTES = table("""
11800 / G M .06 .94 L 1.09 .94 M .26 .94 L .26 .44 L .56 .35 C .59 .62 .68 .74 .79 .74 C .92 .74 1.00 .65 1.00 .54 C 1.00 .38 .86 .27 .86 .13 C .86 .08 .88 .05 .90 .03 D .18 .40 1.5 / a bar on top; a stem at the left with a solid blob at its foot, and a line from the foot that dips and rises into an arch whose right leg ends in a small tail
11801 / G M .06 .94 L 1.14 .94 L 1.35 .62 L 1.52 1.06 M .26 .94 L .26 .44 L .56 .35 C .59 .62 .68 .74 .79 .74 C .92 .74 1.00 .65 1.00 .54 C 1.00 .38 .86 .27 .86 .13 C .86 .08 .88 .05 .90 .03 D .18 .40 1.5 / the letter a, whose top bar runs on at the right into a small V with a tall right arm
11802 / G M .58 1.29 C .27 1.24 .07 1.00 .07 .65 C .07 .45 .18 .34 .34 .34 C .46 .34 .54 .42 .54 .55 C .54 .67 .45 .75 .31 .75 C .21 .75 .12 .71 .07 .64 / like the digit 6, rising far above the other letters
11803 / G M .58 1.29 C .27 1.24 .07 1.00 .07 .65 C .07 .45 .18 .34 .34 .34 C .46 .34 .54 .42 .54 .55 C .54 .67 .45 .75 .31 .75 C .21 .75 .12 .71 .07 .64 D .14 .09 1.3-5 D .48 .09 1.3-5 / like the digit 6, rising far above the other letters, with two dots under it
11804 / G M .06 .94 L .88 .94 M .77 .94 C .76 .72 .66 .56 .40 .56 M .40 .56 C .68 .58 .78 .46 .78 .33 C .78 .18 .67 .10 .52 .10 C .25 .10 .12 .31 .08 .62 / like the digit 3 under a bar, whose lower bowl sweeps far to the left and up
11805 / G M .06 .94 L 1.20 .94 M .77 .94 C .75 .72 .65 .56 .38 .56 M .38 .56 C .69 .58 .77 .46 .77 .33 C .77 .18 .67 .10 .52 .10 C .25 .10 .12 .31 .08 .62 M .58 .58 C .69 .67 .83 .68 .92 .68 C 1.05 .67 1.12 .59 1.12 .50 C 1.12 .35 1.07 .28 1.07 .19 C 1.07 .13 1.09 .09 1.12 .07 / like the digit 3 under a bar, whose lower bowl sweeps far to the left and up; an arm leaves its middle to the right and bends down as a leg
11806 / G M .03 .94 C .19 .94 .26 .87 .25 .78 C .23 .65 .19 .59 .19 .48 C .19 .32 .29 .25 .45 .25 C .62 .25 .69 .33 .69 .48 L .69 1.00 C .69 1.19 .75 1.28 .92 1.32 / a deep cup with a short bar at the top left; its right side rises far above the other letters and bends to the right
11807 / G M .06 1.23 L .45 1.23 M .03 .94 C .19 .94 .26 .87 .25 .78 C .23 .65 .19 .59 .19 .48 C .19 .32 .29 .25 .45 .25 C .62 .25 .74 .33 .74 .48 L .74 .99 C .74 1.19 .80 1.28 .96 1.32 / a deep cup with a short bar at the top left and a second bar over it; its right side rises far above the other letters and bends to the right
11808 / G M .06 .94 L .88 .94 M .77 .94 C .76 .72 .66 .56 .40 .56 M .40 .56 C .68 .58 .78 .46 .78 .33 C .78 .18 .67 .10 .52 .10 C .25 .10 .12 .31 .08 .62 M .25 1.22 L .46 1.48 L .68 1.22 / like the digit 3 under a bar, whose lower bowl sweeps far to the left and up, with a small roof above
11809 / G M .06 .94 L .88 .94 M .77 .94 C .76 .72 .66 .56 .40 .56 M .40 .56 C .68 .58 .78 .46 .78 .33 C .78 .18 .67 .10 .52 .10 C .25 .10 .12 .31 .08 .62 M .13 1.21 L .32 1.47 L .47 1.22 L .61 1.47 L .78 1.21 / like the digit 3 under a bar, whose lower bowl sweeps far to the left and up, with a small zigzag of two peaks above
1180A / G M .06 .94 L .89 .94 M .77 .94 C .76 .50 .62 .25 .40 .25 C .22 .25 .11 .36 .11 .48 C .11 .61 .20 .68 .32 .68 C .58 .68 .71 .38 .82 .04 / a bar on top; from its right a stroke comes down, makes a big ring at the left and crosses itself to end at the lower right
1180B / G M .05 .94 C .15 .94 .19 .92 .26 .87 L .95 .32 M .26 .87 C .25 .69 .22 .62 .22 .50 C .22 .35 .31 .27 .44 .27 C .57 .27 .62 .36 .62 .48 L .62 .69 C .62 .85 .69 .94 .82 .94 C .96 .94 1.03 .85 1.03 .71 C 1.03 .54 .95 .31 .95 .15 C .95 .09 .97 .05 1.00 .02 / a cup at the left that runs on into an arch at the right, both crossed by one line that falls to the right
1180C / G M .06 .94 L .83 .94 M .25 .94 L .25 .19 M .70 .94 L .70 .06 D .18 .19 1.6 / two stems under a bar; the left one ends in a solid blob
1180D / G M .06 .94 L .29 .94 M .80 .94 L 1.08 .94 M .16 .94 L .16 .58 C .16 .44 .23 .38 .35 .38 C .49 .38 .55 .45 .55 .62 C .55 .45 .65 .38 .77 .38 C .88 .38 .95 .44 .95 .58 M .95 .94 L .95 .06 / like a rounded w open at the top, with a short bar on the left arm and one on the right arm, which runs down as a stem
1180E / G M .05 .94 C .25 .94 .35 .85 .35 .73 C .35 .58 .23 .46 .08 .38 M .22 .46 L .53 .05 M .28 .51 L .65 .35 C .65 .65 .73 .85 .92 .95 D .99 .51 1.3-4 / a bow open to the left with a leg that falls to the right, a line from it that dips and rises to the upper right, and a dot at the right
1180F / G M .06 .94 L .92 .94 M .26 .94 L .26 .23 C .37 .15 .46 .10 .58 .10 C .73 .10 .78 .21 .78 .36 L .78 .94 D .18 .25 1.7 / a square cup closed by a bar on top, with a solid blob at the lower left
11810 / G M .06 .94 L .98 .94 M .55 .94 L .55 .50 C .55 .35 .49 .28 .38 .28 C .22 .28 .11 .38 .11 .52 C .11 .65 .25 .70 .42 .70 L .62 .70 C .81 .70 .89 .59 .89 .47 C .89 .33 .77 .27 .77 .15 C .77 .09 .79 .05 .82 .02 / a bar on top and a stem that curls into a ring at the left; an arm to the right bends down as a leg
11811 / G M .06 .94 L .82 .94 M .44 .94 C .42 .73 .27 .58 .08 .48 M .23 .55 C .36 .55 .40 .45 .40 .38 C .40 .28 .31 .23 .31 .13 C .31 .08 .33 .04 .36 .01 M .34 .65 C .40 .68 .46 .68 .55 .68 C .69 .67 .76 .59 .76 .48 C .76 .35 .72 .28 .72 .19 C .72 .12 .75 .08 .78 .05 / a bar on top and a stroke that bends to the lower left, with two wavy legs at the right
11812 / G M .06 .94 L 1.19 .94 M .25 .94 L .25 .23 M .65 .94 L .65 .35 C .65 .18 .72 .10 .86 .10 C 1.01 .10 1.07 .18 1.07 .35 L 1.07 .94 D .18 .23 1.6 / a stem with a solid blob at its foot and a deep cup, side by side under one bar
11813 / G M .06 .94 L 1.15 .94 M .18 .94 L .18 .06 M .60 .94 L .60 .23 M .60 .53 C .65 .58 .73 .61 .81 .61 C .96 .61 1.03 .50 1.03 .36 C 1.03 .27 1.01 .23 1.01 .15 C 1.01 .08 1.03 .04 1.05 .01 / a stem and a shape like a small letter h, side by side under one bar
11814 / G M .06 .94 L .72 .94 M .57 .94 L .57 .82 C .57 .56 .12 .62 .12 .36 C .12 .21 .25 .12 .42 .12 C .54 .12 .64 .15 .71 .22 / a bar on top, a short stem, and a big round bow open to the right
11815 / G M .06 .94 L .76 .94 O .41 .39 .30 .28 / a big ring under a bar, not touching it
11816 / G M .06 .94 L 1.12 .94 M .50 .94 L .50 .48 C .50 .35 .43 .28 .32 .28 C .20 .28 .11 .35 .11 .48 C .11 .62 .23 .68 .40 .68 C .77 .68 1.07 .58 1.07 .31 C 1.07 .15 1.00 .05 .88 .05 C .75 .05 .68 .13 .68 .23 C .68 .35 .77 .40 .88 .40 C .95 .40 1.03 .38 1.07 .31 / a bar on top and a stem that curls into a ring at the left; an arm to the right falls and curls into a second, lower ring
11817 / G M .06 .94 L 1.19 .94 M .52 .94 L .52 .31 C .52 .17 .46 .10 .35 .10 C .21 .10 .12 .18 .12 .33 C .12 .45 .22 .50 .32 .50 L .46 .50 C .60 .38 .77 .10 .96 .10 C 1.08 .10 1.15 .18 1.15 .29 C 1.15 .42 1.07 .50 .95 .50 C .82 .50 .75 .42 .75 .23 / a bar on top and a stem that stands between two rings low down
11818 / G M .06 .55 C .14 .73 .22 .88 .31 .88 C .40 .88 .48 .73 .56 .55 C .62 .73 .69 .88 .79 .88 C .88 .88 .96 .73 1.04 .55 C 1.08 .69 1.14 .79 1.24 .88 M .05 .28 L 1.22 .28 / two arches side by side with a rising stroke at the right, over a long bar
11819 / G M .06 .94 L .71 .94 M .62 .94 C .60 .72 .50 .55 .14 .55 M .14 .55 C .55 .56 .63 .45 .63 .33 C .63 .18 .50 .10 .33 .10 C .22 .10 .12 .12 .04 .15 / like the digit 3 with a flat bar on top
1181A / G M .06 .94 L .93 .94 M .47 .94 L .47 .75 C .47 .56 .17 .59 .15 .50 C .19 .35 .35 .25 .52 .25 C .63 .25 .73 .28 .80 .35 M .15 .94 L .15 .79 C .15 .67 .22 .59 .31 .58 M .80 .94 L .80 .06 / a bar on top, a tall stem at the right, and at the left a small closed cup over a wide bowl that reaches the stem
1181B / G M .06 .94 L 1.08 .94 M .54 .94 L .54 .31 C .54 .17 .46 .10 .35 .10 C .21 .10 .11 .19 .11 .33 C .11 .45 .22 .52 .32 .52 C .58 .52 .75 .31 .88 .12 L 1.06 .48 / a bar on top and a stem that curls into a ring at the lower left; a line from it falls to the right and turns up like a tick
1181C / G M .20 .85 L .31 .64 L .07 .48 C .12 .32 .25 .25 .42 .25 C .55 .25 .63 .28 .71 .33 M .56 .94 L .85 .94 M .72 .94 L .72 .05 D .17 .89 1.8 / a stem at the right with a short bar on top; at the left a zigzag that starts in a solid blob and ends in a bowl that reaches the stem
1181D / G M .06 .94 L .49 .94 M .38 .94 C .36 .73 .27 .60 .08 .49 M .23 .57 C .34 .55 .38 .48 .38 .39 C .38 .28 .30 .23 .30 .13 C .30 .08 .32 .04 .35 .01 / a short bar, a stroke that bends to the lower left, and a wavy leg
1181E / G M .05 .94 C .19 .94 .26 .88 .25 .76 C .25 .64 .22 .59 .22 .48 C .22 .35 .31 .27 .45 .27 C .57 .27 .62 .36 .62 .50 L .62 .69 C .62 .85 .68 .94 .82 .94 C .96 .94 1.03 .85 1.03 .72 C 1.03 .54 .95 .35 .95 .15 C .95 .09 .97 .05 1.00 .01 / a cup that runs on into an arch at the right, with a short bar at the top left and a small tail at the end
1181F / G M .06 .94 L .77 .94 M .60 .94 L .60 .81 C .60 .56 .12 .64 .12 .39 C .12 .21 .27 .11 .49 .11 C .65 .11 .72 .18 .72 .28 C .72 .37 .65 .43 .57 .43 C .46 .43 .38 .36 .42 .12 / a bar on top, a short stem, and a big round bow whose end curls into a small ring inside
11820 / G M .06 .94 L .74 .94 M .57 .94 L .57 .81 C .57 .58 .11 .64 .11 .41 C .11 .25 .23 .17 .42 .17 C .48 .17 .53 .18 .57 .21 M .30 .56 L .72 -.08 D .62 .29 1.6 / a bar on top, a short stem and a round bow that ends in a solid blob at the right; a long line falls to the right through the bow and the blob, below the line
11821 / G M .06 .94 L .85 .94 M .73 .94 C .72 .62 .58 .39 .39 .39 C .25 .39 .15 .45 .15 .56 C .15 .67 .25 .71 .37 .71 C .62 .71 .77 .54 .77 .35 C .77 .18 .63 .10 .42 .10 C .29 .10 .17 .12 .08 .17 / a bar on top; a stroke comes down from it, makes a ring at the left, crosses itself and ends in a bow that sweeps to the lower left
11822 / G M .03 .94 C .22 .94 .31 .81 .28 .58 L .22 .41 C .31 .62 .42 .94 .63 .94 C .78 .94 .85 .85 .85 .72 C .85 .54 .58 .35 .58 .15 C .58 .08 .61 .04 .64 .01 D .22 .40 1.2 / a short bar and a stem at the left with a round foot; a big arch rises from the foot and comes down at the right to a small tail
11823 / G M .06 .94 L .88 .94 M .25 .94 C .32 .81 .32 .67 .25 .61 C .19 .56 .14 .54 .11 .50 C .14 .35 .25 .28 .42 .28 C .55 .28 .65 .31 .74 .36 M .74 .94 L .74 .06 / a bar on top and a stem at the right; at the left a stroke that bends in and out into a bowl that reaches the stem
11824 / G M .06 .94 L .45 .94 M .33 .94 L .33 .73 C .33 .58 .15 .56 .11 .48 L .41 .04 / a short bar, a stem that bends to the left, and a leg that falls to the right
11825 / G M .06 .94 L 1.03 .94 M .20 .35 C .12 .46 .12 .54 .12 .56 C .12 .68 .20 .74 .31 .74 C .45 .74 .54 .64 .52 .36 C .54 .62 .63 .74 .76 .74 C .89 .74 .96 .65 .96 .55 C .96 .38 .79 .28 .79 .13 C .79 .07 .82 .03 .84 .01 / two arches side by side under a bar, not touching it; the right one ends in a leg with a small tail
11826 / G M .06 .94 L .74 .94 M .57 .94 L .57 .81 C .57 .58 .12 .64 .12 .41 C .12 .25 .25 .17 .44 .17 C .50 .17 .55 .18 .58 .21 M .59 .23 L .72 -.09 D .61 .28 1.7 / a bar on top, a short stem and a round bow that ends in a solid blob at the right, with a short leg below the line
11827 / G M .06 .94 L 1.08 .94 M .23 .94 C .09 .76 .23 .57 .52 .57 M .55 .94 C .58 .62 .48 .50 .27 .40 L .55 .03 M .27 .40 L .15 .37 M .94 .94 L .94 .06 D .16 .37 1.3 / a bar on top and a stem at the right; at the left a small closed bow over a line that ends in a solid blob, and a leg that falls to the right
11828 / G M .06 .94 L .31 .94 M .62 .94 L .91 .94 M .24 .94 L .24 .35 M .24 .94 L .77 .52 M .24 .45 L .77 .45 M .78 .94 L .78 .06 D .18 .35 1.5 / two stems, each with a short bar on top, joined by a line that falls to the right and by a level bar; the left stem ends in a solid blob
11829 / G M .06 .94 L .85 .94 M .06 .94 C .23 .87 .32 .69 .28 .50 L .21 .34 C .25 .58 .42 .75 .58 .75 C .72 .75 .78 .65 .78 .55 C .78 .38 .58 .31 .58 .13 C .58 .07 .61 .03 .64 .01 D .21 .34 1.2 / a bar on top; from its left end a stroke comes down to a round foot, and an arch rises from there and comes down at the right to a small tail
1182A / G M .06 .94 L .75 .94 M .66 .94 C .65 .72 .54 .60 .17 .60 M .17 .60 C .60 .60 .69 .48 .69 .33 C .69 .18 .58 .09 .38 .09 C .21 .09 .09 .15 .09 .25 C .09 .33 .19 .38 .32 .38 C .46 .38 .55 .30 .63 .19 / like the digit 3 under a bar, whose lower bowl curls back into a flat ring
1182B / G M .06 .94 L .72 .94 M .62 .94 C .61 .72 .52 .55 .15 .55 M .15 .55 C .57 .56 .65 .47 .65 .36 C .65 .23 .54 .18 .36 .16 C .19 .14 .10 .08 .10 .00 C .10 -.09 .21 -.13 .31 -.13 C .36 -.13 .40 -.12 .44 -.10 M .48 .18 L .71 -.12 / like the digit 3 under a bar, with a small bow at its foot that opens to the right and a short leg beside it
1182C / G T .17 M .71 .94 L .88 .94 L 1.08 .62 L 1.23 1.07 / a sign after a letter: the bar runs on into a small V with a tall right arm
1182D / G T .0 .3 M .06 .94 L .51 .94 M .20 .06 L .20 1.00 C .20 1.18 .29 1.28 .43 1.28 C .56 1.28 .65 1.19 .69 1.08 / a sign before a letter: a stem under a bar, whose top bends over to the right
1182E / G T .3 M .80 .94 L 1.23 .94 M 1.10 .06 L 1.10 1.00 C 1.10 1.19 .98 1.29 .82 1.29 C .68 1.29 .60 1.23 .60 1.15 L .62 1.11 / a sign after a letter: a stem under a bar, whose top bends over to the left and curls down towards the bar
11838 / G D 1.02 .68 1.3 D 1.02 .27 1.3 / two dots, one above the other
1183B / G O .24 .48 .17 .16 / a small ring at half height
""")
MARKS_ = {
    0x1182F: ("bot", "M -.29 -.08 C -.21 -.21 -.04 -.35 .12 -.35 C .25 -.35 .32 -.28 .32 -.2 C .32 -.11 .25 -.05 .16 -.05 C .09 -.05 .05 -.07 .02 -.1", "the vowel u: a hook below, open at the upper left"),
    0x11830: ("bot", "M .32 -.42 C .21 -.22 .06 -.06 -.09 -.06 C -.2 -.06 -.27 -.14 -.27 -.23 C -.27 -.34 -.19 -.4 -.09 -.4 C -.03 -.4 .02 -.38 .05 -.34", "the vowel uu: a hook below, open at the lower right"),
    0x11831: ("bot", "M .04 -.0 L .04 -.24 C .04 -.37 .13 -.42 .24 -.42 C .31 -.42 .36 -.39 .4 -.34", "the vowel r: a small hook below, like the letter J turned round"),
    0x11832: ("bot", "M .06 -.0 L .06 -.1 C .06 -.26 .2 -.28 .38 -.21 M .19 -.25 C .02 -.29 .02 -.55 .25 -.55 C .33 -.55 .38 -.52 .42 -.47", "the long vowel r: a small hook below with a second hook under it"),
    0x11833: ("top", "M -.28 .1 L .28 .1", "the vowel e: a bar above"),
    0x11834: ("top", "M -.28 .1 L .28 .1 M -.28 .34 L .28 .34", "the vowel ai: two bars above"),
    0x11835: ("top", "M -.22 .06 L 0 .32 L .22 .06", "the vowel o: a small roof above"),
    0x11836: ("top", "M -.33 .06 L -.14 .32 L .01 .08 L .16 .32 L .35 .06", "the vowel au: a small zigzag of two peaks above"),
    0x11837: ("top", "D 0 .14 1.2", "the nasal sign: a dot above"),
    0x11839: ("bot", "M -.18 -.06 C .06 -.07 .2 -.2 .32 -.42", "the sign that takes the vowel away: a curved stroke below that falls to the right"),
    0x1183A: ("bot", "D 0 -.12 1.2", "the dot below that changes a letter"),
}
ABOUT = "Most Dogra letters stand under a short bar of their own and are as tall as capitals. Vowel signs stand above, below or beside the letter."
alphabet(globals(), FORMS, words=NOTES, bold=0.68, high=0.98, depth=0.35, marks=MARKS_, pairs=lambda a, b: False)
LETTERS, anchors, zone = globals()["LETTERS"], globals()["anchors"], globals()["zone"]      # made by alphabet() above

# letters that join into one shape of their own: the letters as typed, and the drawing
LIGS_ = {
    (0x1180A, 0x11839, 0x11828): "G M .14 .87 C .23 .73 .35 .68 .48 .68 C .58 .68 .67 .73 .67 .80 C .67 .90 .52 .96 .37 .96 C .19 .96 .09 .87 .09 .73 C .09 .38 .68 .65 .68 .31 C .68 .18 .54 .09 .36 .09 C .17 .09 .06 .17 .06 .25 C .06 .33 .15 .37 .26 .37 C .46 .37 .62 .23 .75 -.05",
    (0x11811, 0x11839, 0x11813): "G M .06 .94 L 1.11 .94 M .58 .94 L .58 .31 C .58 .18 .51 .10 .40 .10 C .23 .10 .12 .21 .12 .35 C .12 .52 .23 .60 .38 .60 L .78 .60 C .95 .60 1.05 .50 1.05 .34 C 1.05 .19 .96 .10 .83 .10 C .71 .10 .58 .18 .58 .31",
    (0x11829, 0x11839, 0x11814): "G M .06 .94 L .85 .94 M .06 .94 C .23 .87 .31 .69 .28 .54 L .21 .33 C .25 .58 .40 .75 .57 .75 C .71 .75 .78 .65 .78 .55 C .78 .35 .45 .31 .45 .12 C .45 -.02 .54 -.08 .68 -.08 C .77 -.08 .83 -.04 .88 .02 D .21 .33 1.2",
    (0x11819, 0x11839, 0x11824): "G M .06 .94 L .74 .94 M .63 .94 C .62 .72 .51 .55 .15 .55 M .15 .55 C .58 .56 .66 .45 .66 .32 C .66 .17 .52 .10 .35 .10 C .27 .10 .21 .14 .12 .19 M .27 .12 L .52 -.18 D .12 .19 1.3",
    (0x11827, 0x11839, 0x11824): "G M .06 .94 L 1.18 .94 M .23 .94 C .09 .76 .23 .57 .52 .57 M .55 .94 C .58 .62 .48 .50 .27 .38 L .55 .03 M 1.07 .94 L 1.07 .73 C 1.07 .59 .88 .55 .85 .48 L 1.13 .04 D .16 .37 1.3",
    (0x11818, 0x1182C): "G M .06 .55 C .14 .73 .22 .88 .31 .88 C .40 .88 .48 .73 .56 .55 C .62 .73 .69 .88 .79 .88 C .88 .88 .96 .73 1.04 .55 C 1.09 .73 1.17 .88 1.26 .88 C 1.35 .88 1.42 .75 1.48 .57 L 1.65 1.09 M .05 .28 L 1.22 .28",
    (0x11826, 0x11831): "G M .06 .94 L .81 .94 M .56 .94 L .56 .81 C .56 .59 .13 .69 .13 .50 C .13 .31 .35 .28 .62 .42 M .40 .35 C .32 .15 .42 .01 .58 .01 C .68 .01 .73 .04 .78 .09",
}
_zone, _anchors, _plain = zone, anchors, next(n for n, (u, _) in LETTERS.items() if u and " A " not in FORMS[u] and " T " not in f" {FORMS[u]}")
zone = lambda n, P: _zone(_plain if n in LIGNAMES else n, P)


def anchors(n, P, st, given):
    out = _anchors(_plain if n in LIGNAMES else n, P, st, given); m = re.search(r"(?:^|\s)A (\S+) (\S+) (\S+) (\S+)", LIGNAMES.get(n, ""))
    if m:
        g = Grid(K(P, P.cap * 0.98)); far = P.W / 2 + P.xh * 0.12; a, b, c, d = map(float, m.groups()); out.update(top=(g.x(a), g.y(b) + far), bot=(g.x(c), g.y(d) - far)); out["low"] = out["bot"]
    return out


LIGNAMES = {"_".join(f"uni{u:04X}" for u in s): t for s, t in LIGS_.items()}
for _s, _t in LIGS_.items():
    LETTERS["_".join(f"uni{u:04X}" for u in _s)] = (None, lambda P, t=_t: (draw(K(P, P.cap * 0.98), t, 0.68), {}))
FEATURES = "feature akhn {\n" + "".join(" sub " + " ".join(f"uni{u:04X}" for u in s) + " by " + "_".join(f"uni{u:04X}" for u in s) + ";\n" for s in sorted(LIGS_, key=len, reverse=True)) + "} akhn;\n" + globals().get("FEATURES", "")
METRICS = (1310, -480)
_l = [chr(u) for u in FORMS]
_words = " ".join("".join(_l[(i * a + b) % len(_l)] for a, b in ((1, 0), (7, 3), (5, 1), (3, 2))[:2 + i % 3]) for i in range(len(_l)))
_m = [chr(u) for u in MARKS_]; _c = [chr(u) for u in range(0x1180A, 0x1182C)]; _words += " " + " ".join(l + m for l in _c for m in _m) + " " + " ".join(l + chr(v) for l in _c for v in (0x1182C, 0x1182D, 0x1182E, 0x11838))
_words += " " + " ".join("".join(map(chr, s)) + m for s in LIGS_ for m in ("", *_m[:3]))
QA = dict(
    code="Dogr", ocr=None, letters=[c for c in _l if c not in "𑠬𑠭𑠮𑠸"], words=_words, ref="𑠊", marks=_m, joined=False,
    trusted=["npm/noto-serif-dogra"], pointed=_words, room=(-800, 1630), touch="[𑠬𑠭𑠮]")
GALLERY = ("South Asia", None, "𑠖𑠵𑠌𑠤𑠬")
ACCEPTED = {"a sharp corner in bold, drawn like the corners of Arbux Sans's Z, N and M": "𑠀𑠁𑠅𑠎", "where two strokes meet": "𑠜𑠢𑠧𑠩𑠮𑠙𑠦", "small second and joined letters: a corner or a curl where two strokes meet, looked at one by one": "uni11829_uni11839_uni11814 uni11819_uni11839_uni11824 uni11827_uni11839_uni11824 uni11826_uni11831".split()}      # looked at zoomed in (qa_zoom.py)
