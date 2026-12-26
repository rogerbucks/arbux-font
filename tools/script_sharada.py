"""Arbux Sharada: original drawings for Kashmiri and Sanskrit, in the old script of Kashmir. A preview until native readers approve it.

Upright stems with rings, cups and knobs under a bar. Drawn with tools/alphabet.py. What every character must look like: docs/scripts/sharada.txt.
"""
from alphabet import alphabet, table

SCRIPT = dict(tag="shrd", lang="ks-Shrd")
FORMS, NOTES = table("""
11182 / G D 1.11 .72 1.2 D 1.11 .19 1.2 / two dots, one above the other
11183 / G M .12 .94 L .92 .94 M .84 .94 L .84 .06 M .22 .94 L .22 .66 C .22 .46 .32 .39 .49 .39 C .66 .39 .84 .43 .84 .58 M .25 .51 L .05 .32 M .82 .45 L .28 .08 / a bar along the top with a long stem at the right and a round cup at the left; two short legs fall from the cup to the lower left
11184 / G M .12 .94 L .92 .94 M .84 .94 L .84 .06 M .22 .94 L .22 .66 C .22 .46 .32 .39 .49 .39 C .66 .39 .84 .43 .84 .58 M .25 .51 L .05 .32 M .82 .45 L .28 .08 M .84 .06 C .97 .11 1.00 .05 1.00 .00 C 1.00 -.15 .75 -.17 .60 -.06 / the letter a with a hook at the foot of its stem that turns to the left below the line
11185 / G M .11 .78 C .18 .91 .26 .95 .35 .95 C .49 .95 .54 .80 .68 .80 C .77 .80 .82 .86 .87 .97 M .05 .56 C .17 .25 .37 .05 .62 .05 C .77 .05 .86 .14 .86 .28 C .86 .42 .78 .50 .66 .50 C .55 .50 .49 .45 .45 .35 / a wave above a big curve that swings to the right and curls up inside
11186 / G M .12 .94 L .56 .94 M .34 .94 L .34 .25 C .34 .11 .29 .05 .19 .05 C .12 .05 .08 .07 .03 .11 D .18 1.22 1.2 D .48 1.22 1.2 / like Latin J with a bar along the top and two dots above it
11187 / G M .41 .94 L .68 .94 C .74 .94 .77 .91 .77 .85 C .77 .68 .69 .56 .52 .56 C .74 .56 .86 .48 .86 .32 C .86 .15 .75 .05 .58 .05 C .32 .05 .12 .31 .06 .69 / like the digit 3 with a flat top, whose foot swings up far to the left
11188 / G M .41 .94 L .68 .94 C .74 .94 .77 .91 .77 .85 C .77 .68 .69 .56 .52 .56 C .74 .56 .86 .48 .86 .32 C .86 .15 .75 .05 .58 .05 C .32 .05 .12 .31 .06 .69 M .80 .40 C .98 .42 1.14 .35 1.14 .22 C 1.14 .05 1.00 -.08 .85 -.15 / the letter u with a hook at its right side that falls below the line
11189 / G M .06 .94 L .52 .94 M .21 .94 L .21 .29 C .21 .14 .29 .05 .43 .05 C .57 .05 .64 .13 .64 .25 / a bar along the top with a stem that turns at the foot into a small cup to the right
1118A / G M .06 .94 L .61 .94 M .21 .94 L .21 .29 C .21 .14 .29 .05 .43 .05 C .57 .05 .64 .13 .64 .25 M .46 .94 L .46 .74 C .46 .63 .51 .58 .57 .58 C .62 .58 .65 .61 .67 .64 / a bar along the top with a stem that turns at the foot into a small cup to the right, and a short hook under the bar
1118B / G M .06 .94 L .81 .94 M .15 .94 L .15 .05 M .53 .94 L .53 .69 M .37 .63 C .42 .67 .47 .69 .53 .69 C .63 .69 .69 .64 .69 .55 C .69 .37 .38 .35 .38 .18 C .38 .10 .45 .05 .54 .05 C .65 .05 .72 .08 .79 .15 / a bar along the top with a long stem at the left, and a shape like the digit 2 that hangs from the bar
1118C / G M .06 .94 L .81 .94 M .15 .94 L .15 .05 M .53 .94 L .53 .69 M .37 .63 C .42 .67 .47 .69 .53 .69 C .63 .69 .69 .64 .69 .55 C .69 .37 .38 .35 .38 .18 C .38 .10 .45 .05 .54 .05 C .65 .05 .72 .08 .79 .15 M .75 .94 L 1.09 .94 M .77 .94 L .77 .86 C .77 .77 .83 .72 .92 .72 C 1.02 .72 1.08 .77 1.08 .86 L 1.08 .94 / a bar along the top with a long stem at the left, a shape like the digit 2 that hangs from the bar, and a small ring under the bar at the right
1118D / G M .06 .94 L .78 .94 M .13 .94 L .13 .05 M .13 .75 C .25 .51 .42 .29 .57 .29 C .67 .29 .71 .37 .71 .49 L .71 .94 / a bar along the top with a long stem at the left and a short one at the right, joined by a slanting stroke like Latin N
1118E / G M .06 .94 L .78 .94 M .13 .94 L .13 .05 M .13 .75 C .25 .51 .42 .29 .57 .29 C .67 .29 .71 .37 .71 .49 L .71 .94 M .11 1.19 L .71 1.19 / the letter e with a bar above it
1118F / G M .06 .94 L .89 .94 M .18 .94 L .18 .05 M .82 .94 C .83 .74 .75 .62 .59 .62 C .78 .62 .90 .54 .90 .40 C .90 .25 .82 .18 .66 .18 C .40 .18 .21 .48 .18 .82 / a bar along the top with a long stem at the left; from the bar hangs a digit 3 whose foot swings up to the stem
11190 / G M .06 .94 L .89 .94 M .18 .94 L .18 .05 M .82 .94 C .83 .74 .75 .62 .59 .62 C .78 .62 .90 .54 .90 .40 C .90 .25 .82 .18 .66 .18 C .40 .18 .21 .48 .18 .82 M .83 .94 L 1.16 .94 M .83 .94 L .83 .86 C .83 .77 .90 .72 .99 .72 C 1.09 .72 1.15 .77 1.15 .86 L 1.15 .94 / the letter o with a small ring under the bar at the right
11191 / G M .11 .94 L .91 .94 M .52 .94 L .52 .05 M .52 .46 C .52 .62 .40 .68 .28 .68 C .14 .68 .06 .60 .06 .46 C .06 .32 .14 .24 .28 .24 C .40 .24 .52 .31 .52 .46 C .52 .62 .63 .68 .75 .68 C .89 .68 .97 .60 .97 .46 C .97 .32 .89 .24 .75 .24 C .63 .24 .52 .31 .52 .46 / a bar along the top with a stem in the middle and a ring on each side of it
11192 / G M .06 .94 L .99 .94 M .15 .94 L .15 .05 M .45 .94 L .45 .48 C .45 .35 .53 .29 .65 .29 C .80 .29 .91 .35 .91 .49 M .91 .94 L .91 .05 / a bar along the top with a stem at each side, and a round cup joined to the right stem
11193 / G M .06 .94 L .80 .94 M .68 .94 L .68 .05 M .27 .94 L .27 .42 D .19 .38 2-6 / a bar along the top with a long stem at the right and a shorter one at the left that ends in a knob
11194 / G M .06 .94 L .15 .94 L .15 .57 C .15 .46 .22 .41 .35 .41 C .48 .41 .55 .46 .55 .57 L .55 .83 M .55 .57 C .55 .46 .63 .41 .77 .41 C .89 .41 .97 .46 .97 .57 M .97 .94 L .97 .05 M .92 .94 L 1.06 .94 / like a round Latin w closed at the right by a long stem
11195 / G M .06 .94 L .69 .94 L .69 .77 M .14 .94 L .14 .54 C .14 .31 .37 .20 .64 .04 / a bar along the top that turns down at the right, with a stem at the left that bends into a long foot to the right
11196 / G M .12 .94 L .91 .94 M .25 .94 L .25 .18 M .79 .94 L .79 .45 C .79 .31 .73 .25 .62 .25 L .25 .25 D .16 .16 2-6 / a bar along the top with a box under it, and a knob at the foot of the left stem
11197 / G M .08 .94 L .97 .94 M .54 .94 L .54 .32 M .54 .32 C .52 .46 .42 .53 .28 .53 C .14 .53 .06 .44 .06 .28 C .06 .14 .14 .05 .28 .05 C .44 .05 .52 .17 .54 .32 C .54 .46 .63 .53 .75 .53 C .91 .53 .98 .44 .98 .28 C .98 .14 .91 .05 .75 .05 C .60 .05 .54 .15 .54 .32 / a bar along the top with a short stem that comes down between two rings
11198 / G M .06 .94 L .92 .94 M .15 .94 L .15 .63 C .15 .35 .43 .40 .43 .17 C .43 .11 .42 .07 .40 .02 M .49 .94 L .49 .47 M .82 .94 L .82 .38 / a bar along the top with three legs: two short straight ones, and a long one at the left that bends to the right
11199 / G M .06 .94 L 1.08 .94 M .27 .94 L .27 .42 D .19 .38 2-6 M .57 .94 L .57 .31 C .57 .14 .63 .05 .76 .05 C .89 .05 .96 .14 .96 .31 L .96 .94 / a bar along the top with a short stem at the left that ends in a knob, and a deep cup at the right
1119A / G M .06 .94 L .92 .94 M .16 .94 L .16 .05 M .62 .94 L .62 .51 D .55 .48 2-6 M .62 .55 C .83 .58 .94 .48 .94 .32 C .94 .18 .86 .09 .74 .03 / a bar along the top with a long stem at the left; at the right a short stem with a knob, from which a big hook swings down
1119B / G M .06 .94 L .74 .94 M .14 .94 L .14 .31 C .14 .14 .23 .05 .40 .05 C .55 .05 .65 .12 .72 .25 M .64 .94 L .64 .72 / a bar along the top with a stem that turns at the foot into a cup to the right, and a short stem at the right
1119C / G O .46 .49 .40 .41 / a big ring
1119D / G M .06 .94 L .72 .94 M .35 .94 C .34 .74 .28 .58 .21 .46 C .28 .55 .37 .59 .46 .59 C .60 .59 .68 .51 .68 .36 C .68 .20 .58 .09 .45 .02 / a bar along the top with a stroke that turns back into a big hook, like the digit 5
1119E / G M .06 .94 L .88 .94 M .27 .94 L .27 .31 D .19 .28 2-6 M .27 .38 L .77 .38 C .89 .38 .94 .43 .94 .52 C .94 .61 .89 .65 .81 .65 C .70 .65 .65 .57 .65 .45 L .65 .05 / a bar along the top with a stem that ends in a knob, and a bar from it into a loop with a leg
1119F / G M .06 .05 L .06 .18 C .06 .29 .14 .34 .26 .34 C .38 .34 .48 .29 .48 .18 L .48 .05 M .48 .18 C .48 .29 .55 .34 .68 .34 C .80 .34 .89 .29 .89 .20 M .89 .94 L .89 .05 / two low arches joined to a long stem at the right
111A0 / G M .31 .94 L .89 .94 M .62 .94 C .69 .75 .68 .55 .49 .52 C .72 .53 .85 .45 .85 .29 C .85 .14 .75 .05 .62 .05 C .38 .05 .17 .26 .05 .54 / a short bar along the top, and under it a digit 3 whose foot swings up far to the left
111A1 / G M .06 .94 L .95 .94 M .18 .94 L .18 .42 C .18 .28 .27 .22 .42 .22 C .60 .22 .78 .29 .78 .43 M .18 .58 L .78 .58 M .78 .94 L .78 .05 / a bar along the top with a long stem at the right and a round cup at the left, crossed by a bar
111A2 / G M .12 .94 L .96 .94 M .36 .94 L .36 .26 C .36 .12 .31 .05 .20 .05 C .12 .05 .06 .10 .06 .17 C .06 .25 .13 .29 .23 .29 C .43 .29 .54 .05 .77 .05 C .92 .05 1.01 .14 1.04 .31 / a bar along the top with a stem that ends in a small ring, which runs on into an open cup to the right
111A3 / G M .06 .94 L .90 .94 M .27 .94 L .27 .31 C .27 .14 .35 .05 .52 .05 C .69 .05 .78 .14 .78 .31 L .78 .94 / a bar along the top with a deep cup hanging from it
111A4 / G M .06 .94 L .70 .94 M .58 .94 L .58 .05 M .12 .57 L .58 .57 / a bar along the top with a stem near its right end, and a second bar from the stem to the left
111A5 / G M .06 .94 L .95 .94 M .18 .94 L .18 .46 C .18 .29 .26 .23 .42 .23 C .60 .23 .78 .29 .78 .43 M .78 .94 L .78 .05 / a bar along the top with a long stem at the right and a round cup at the left
111A6 / G M .06 .94 L .89 .94 M .35 .94 C .18 .85 .12 .68 .12 .49 C .12 .26 .23 .12 .39 .05 C .43 .38 .54 .64 .75 .64 C .88 .64 .95 .55 .95 .43 C .95 .31 .88 .22 .74 .22 C .62 .22 .52 .29 .48 .35 / a bar along the top; from it a big curve swings down to a point at the foot and turns up into a ring at the right
111A7 / G M .11 .94 L .83 .94 M .53 .94 L .53 .31 C .53 .14 .45 .05 .29 .05 C .15 .05 .06 .14 .06 .29 C .06 .44 .15 .52 .29 .52 C .40 .52 .48 .50 .53 .45 / a bar along the top with a stem that ends in a big ring at the left
111A8 / G M .06 .94 L .85 .94 M .35 .94 L .35 .49 D .27 .46 2-6 M .35 .57 C .68 .63 .86 .52 .86 .32 C .86 .15 .74 .05 .56 .05 C .45 .05 .37 .08 .30 .15 / a bar along the top with a short stem that ends in a knob, from which a big bow swings round to the lower left
111A9 / G M .02 .94 C .22 .94 .30 .86 .30 .66 L .26 .40 D .18 .35 2-6 M .28 .45 L .82 .45 M .75 .94 L .92 .94 M .82 .94 L .82 .05 / a curved stroke at the left that ends in a knob, joined by a bar to a long stem at the right
111AA / G M .06 .94 L .86 .94 M .15 .94 C .18 .78 .28 .69 .43 .62 C .22 .65 .12 .54 .12 .42 C .12 .28 .23 .22 .38 .22 C .57 .22 .76 .28 .76 .42 M .76 .94 L .76 .05 / a bar along the top with a long stem at the right; at the left a shape like the digit 3 turned round
111AB / G M .06 .94 L .55 .94 M .27 .94 L .27 .20 D .18 .17 2-6 / a bar along the top with a stem that ends in a knob
111AC / G M .11 .94 L 1.01 .94 M .90 .94 L .90 .05 M .36 .02 C .17 .17 .06 .29 .06 .45 C .06 .58 .14 .66 .27 .66 C .40 .66 .48 .58 .48 .47 C .48 .58 .55 .66 .68 .66 C .82 .66 .90 .58 .90 .48 / a bar along the top with a long stem at the right, and two arches from it to the left, the last one with a long foot that turns in
111AD / G M .11 .94 L .84 .94 M .25 .94 L .25 .51 D .17 .48 2-6 M .25 .58 C .46 .60 .58 .51 .58 .35 C .58 .18 .42 .11 .15 .03 M .52 .94 L .52 .86 C .52 .77 .58 .72 .67 .72 C .77 .72 .83 .77 .83 .86 L .83 .94 / a bar along the top with a short stem that ends in a knob, from which a hook swings to the lower left, and a small ring under the bar at the right
111AE / G M .06 .94 L .72 .94 M .61 .94 L .61 .05 M .61 .45 C .61 .58 .48 .68 .32 .68 C .17 .68 .08 .59 .08 .45 C .08 .29 .17 .20 .32 .20 C .48 .20 .61 .29 .61 .45 / a bar along the top with a long stem at the right and a ring at the left of it
111AF / G M .06 .94 L .99 .94 M .29 .94 L .29 .37 D .22 .34 2-6 M .29 .45 L .85 .45 M .85 .94 L .85 .05 / a bar along the top with a long stem at the right, and a shorter one at the left that ends in a knob, joined by a bar
111B0 / G M .06 .94 L .18 .94 L .18 .46 C .18 .29 .26 .22 .42 .22 C .60 .22 .78 .29 .78 .38 L .20 .78 M .73 .94 L .95 .94 M .78 .94 L .78 .05 / a long stem at the right and a round cup at the left, crossed by a slanting stroke
111B1 / G M .06 .94 L .29 .94 L .29 .37 D .22 .34 2-6 M .29 .45 L .88 .45 M .83 .94 L .98 .94 M .88 .94 L .88 .05 / a stem at the left that ends in a knob, joined by a bar to a long stem at the right; the top is open between them
111B2 / G M .06 .94 L .65 .94 M .32 .94 C .17 .86 .11 .74 .11 .58 C .11 .40 .22 .28 .38 .26 C .34 .37 .42 .42 .52 .42 C .65 .42 .71 .34 .71 .23 C .71 .12 .65 .05 .54 .03 / a bar along the top, and under it a curve open at the right with a second hook at its foot
111B3 / G T .17 M .82 .94 L 1.15 .94 M 1.04 .94 L 1.04 .60 / the vowel sign aa, after the letter: a short stem that hangs from a bar at the top
111B4 / G T 0 .56 M .06 .94 L .38 .94 M .16 .05 L .16 1.08 C .16 1.26 .25 1.35 .40 1.35 C .60 1.35 .75 1.17 .88 .97 / the vowel sign i, before the letter: a long stem with a bar, whose top bends over to the right in an arch above the letter
111B5 / G T .6 M .80 .94 L 1.18 .94 M .43 .97 C .49 1.22 .58 1.35 .72 1.35 C .88 1.35 1.08 1.15 1.08 .92 L 1.08 .05 / the vowel sign ii, after the letter: a long stem with a bar, whose top bends over to the left in an arch above the letter
111BF / G T 1.0 M .15 1.12 C .22 1.25 .28 1.29 .35 1.29 C .46 1.29 .48 1.15 .58 1.15 C .69 1.15 .71 1.29 .82 1.29 C .95 1.29 1.02 1.14 1.08 .94 L 1.08 .69 M .82 .94 L 1.18 .94 / the vowel sign au, after the letter: a wave of two arches above the letter that ends in a short stem with a bar
111C0 / G T .19 M .82 .94 L 1.08 .94 M 1.08 1.09 L 1.08 .05 / the sign that takes the vowel away, after the letter: a long stem with a bar to the left
111C1 / G M .38 .23 C .32 .28 .28 .23 .23 .23 C .15 .23 .12 .18 .12 .13 C .12 -.02 .35 -.02 .35 -.14 C .35 -.22 .29 -.25 .21 -.25 C .14 -.25 .09 -.23 .05 -.18 / like a small Latin S that hangs below the line
111C2 / G T .56 W .7 M .17 1.56 L .57 1.56 M .51 1.56 L .51 1.18 M .51 1.37 C .51 1.45 .42 1.48 .34 1.46 C .25 1.44 .20 1.38 .20 1.32 C .20 1.24 .26 1.20 .34 1.20 C .43 1.20 .51 1.26 .51 1.37 / a small sign above the letter that follows it in the text: a short bar with a stem at the right and a ring at the left
111C3 / G T .85 W .7 M .11 1.25 L .78 1.25 C .78 1.42 .71 1.48 .63 1.48 C .54 1.48 .52 1.41 .45 1.41 C .36 1.41 .35 1.48 .26 1.48 C .17 1.48 .11 1.42 .11 1.25 Z / a small sign above the letter that follows it in the text: a flat bar closed by two low arches
111C4 / G M .06 .94 L .90 .94 M .18 .94 L .18 .05 M .82 .94 C .83 .74 .75 .62 .59 .62 C .78 .62 .90 .54 .90 .40 C .90 .25 .82 .18 .66 .18 C .40 .18 .21 .48 .18 .82 M .23 1.14 C .23 1.48 .74 1.48 .74 1.14 D .48 1.17 1.1-2 / the letter o with an arch above it and a dot under the arch
111C5 / G M .07 .95 L .07 .05 / a single upright
111C6 / G M .07 .95 L .07 .05 M .33 .95 L .33 .05 / two uprights side by side
111C7 / G D .14 .52 1.5 / a thick dot at half height
111C8 / G M .06 -.13 L .06 -.42 / a short upright below the line
111CD / G D .69 .58 2.3-12 D .40 .58 1.3-8 M .06 .58 L .40 .58 D .98 .58 1.3-8 M .98 .58 L 1.32 .58 D .69 .87 1.3-8 M .69 1.25 L .69 .87 D .69 .28 1.3-8 M .69 .28 L .69 -.08 D .45 .82 .9-6 D .94 .82 .9-6 D .45 .33 .9-6 D .94 .33 .9-6 / a star of dots: a thick dot in the middle, four dots around it each with a ray, and four small dots between the rays
111CE / G T 0 .17 M .07 .69 L .07 .94 L .32 .94 / the old vowel sign e, before the letter: a short stem that hangs from a bar at the top
111D0 / G D .20 .54 2.1-4 / a big thick dot, for zero
111D1 / G O .33 .53 .26 .26 / a ring, for one
111D2 / G M .12 .64 C .09 .69 .08 .73 .08 .78 C .08 .89 .17 .96 .31 .96 C .45 .96 .52 .89 .52 .77 C .52 .62 .43 .54 .25 .53 C .48 .54 .60 .45 .60 .29 C .60 .14 .49 .05 .34 .05 C .20 .05 .11 .10 .05 .18 / like the digit 3 whose top turns in at the left
111D3 / G M .06 .91 C .09 1.05 .15 1.12 .25 1.12 C .34 1.12 .38 1.06 .38 .97 C .38 .86 .35 .82 .29 .80 C .43 .82 .51 .77 .51 .68 C .51 .55 .42 .51 .26 .51 C .49 .51 .62 .43 .62 .29 C .62 .14 .51 .05 .35 .05 C .22 .05 .12 .10 .05 .18 / like the digit 3 with a third curve on top
111D4 / G M .11 .94 L .68 .94 M .25 .94 L .25 .51 D .17 .48 2-6 M .25 .57 L .68 .57 / two bars to the right from a stem that ends in a knob, the upper bar along the top
111D5 / G M .07 .94 L .07 .66 C .07 .48 .15 .39 .29 .39 C .45 .39 .55 .49 .55 .66 M .55 .94 L .55 .05 / like the digit 4 with a round cup
111D6 / G M .06 1.01 C .17 .54 .82 .71 .82 .29 C .82 .14 .71 .05 .52 .05 C .34 .05 .25 .15 .25 .35 / a long curve like Latin S whose foot swings back to the left and turns up
111D7 / G M .16 .52 C .09 .58 .06 .66 .06 .74 C .06 .88 .15 .95 .29 .95 C .46 .95 .54 .85 .54 .63 L .54 .05 / a tall hook open at the left, with a long right leg
111D8 / G M .14 .94 L .52 .94 M .45 .94 C .54 .72 .45 .54 .23 .53 C .48 .55 .60 .45 .60 .29 C .60 .14 .49 .05 .34 .05 C .22 .05 .12 .10 .04 .18 / like the digit 3 with a bar along the top
111D9 / G M .05 .80 C .18 .38 .42 .05 .74 .05 C .98 .05 1.15 .22 1.15 .48 C 1.15 .71 1.00 .86 .78 .86 C .65 .86 .57 .77 .57 .65 C .57 .52 .65 .45 .77 .45 C .92 .45 1.03 .54 1.08 .69 / a long curve from the upper left that swings round under and over into a ring inside
111DA / G M .06 .94 C .09 .77 .17 .68 .29 .68 C .42 .68 .48 .77 .48 .91 M .36 .94 L 1.43 .94 M .70 .94 L .70 .47 M .97 .94 L .97 .47 M 1.28 .94 C 1.21 .88 1.18 .78 1.20 .69 C 1.22 .58 1.28 .53 1.38 .53 C 1.48 .53 1.55 .58 1.60 .69 / a bar with a hook at its left end, two short stems, and an open curve at its right end
111DB / G M .05 .79 C .23 .38 .54 .05 .92 .05 C 1.18 .05 1.34 .22 1.34 .48 C 1.34 .72 1.18 .86 .97 .86 C .82 .86 .72 .77 .72 .65 C .72 .51 .82 .44 .94 .44 C 1.02 .44 1.08 .46 1.12 .52 / a long curve from the upper left that swings round under and over into an open curl
111DC / G M .06 .94 L .70 .94 / a bar at the height of the top line
111DD / G M .09 .99 C .25 .68 .00 .66 .07 .45 C .12 .29 .31 .18 .48 .02 / a wavy stroke that ends in a long foot to the lower right
111DE / G M .05 .62 C .11 .77 .17 .80 .25 .80 C .38 .80 .40 .64 .55 .64 C .63 .64 .68 .69 .72 .82 M .05 .28 C .11 .42 .17 .45 .25 .45 C .38 .45 .40 .29 .55 .29 C .63 .29 .68 .34 .72 .46 / two waves, one above the other
111DF / G M .05 .55 L .32 .80 L .60 .55 M .05 .23 L .32 .48 L .60 .23 / two roofs, one above the other
11B61 / G T .5 M .82 .94 L 1.30 .94 M 1.06 1.30 L 1.06 .58 / the vowel sign ooe, after the letter: a plus sign at the height of the letter's top
11B65 / G T .5 M .82 .94 L 1.30 .94 M .70 1.32 C .92 1.32 1.06 1.18 1.06 .94 L 1.06 .62 / the vowel sign short o, after the letter: a hook above that comes down through a bar at the height of the letter's top
11B67 / G T .5 M .82 .94 L 1.30 .94 M 1.06 .94 L 1.06 .60 M .82 1.44 C .88 1.16 1.24 1.16 1.30 1.44 / the vowel sign candra o, after the letter: a cup above a short stem that hangs from a bar at the height of the letter's top
""")
MARKS_ = {
    0x11180: ("top", "M -.24 .08 C -.24 .46 .24 .46 .24 .08 D 0 .12 1-2", "the nasal sign: an arch above with a dot under it"),
    0x11181: ("top", "D 0 .13 1.1", "the sign for ng: a dot above"),
    0x111B6: ("bot", "M .07 .02 L .07 -.28 D -.02 -.26 1.7-5", "the vowel sign u: a short stem below that ends in a knob"),
    0x111B7: ("bot", "M .12 .02 L .12 -.26 L -.28 -.26", "the vowel sign uu: a short stem below with a foot to the left"),
    0x111B8: ("bot", "M -.13 .02 L -.13 -.12 C -.13 -.27 -.03 -.31 .05 -.31 C .16 -.31 .23 -.24 .23 -.08", "the vowel sign vocalic r: a small cup below, with a longer left side"),
    0x111B9: ("bot", "M -.26 .02 L -.26 -.14 C -.26 -.26 -.2 -.31 -.12 -.31 C -.04 -.31 .02 -.26 .02 -.12 C .02 -.26 .08 -.31 .16 -.31 C .24 -.31 .3 -.26 .3 -.12", "the vowel sign vocalic rr: two small cups side by side below, like Latin w"),
    0x111BA: ("bot", "W .7 M -.32 -.08 L .3 -.08 M -.22 -.08 L -.22 -.62 M .12 -.08 L .12 -.2 M -.04 -.25 C 0 -.21 .05 -.2 .12 -.2 C .2 -.2 .24 -.25 .24 -.31 C .24 -.44 .0 -.45 .0 -.55 C .0 -.6 .06 -.63 .12 -.63 C .2 -.63 .25 -.6 .3 -.56", "the vowel sign vocalic l: the letter vocalic l, small below"),
    0x111BB: ("bot", "W .7 M -.42 -.08 L .52 -.08 M -.34 -.08 L -.34 -.62 M -.02 -.08 L -.02 -.2 M -.17 -.25 C -.13 -.21 -.08 -.2 -.02 -.2 C .06 -.2 .1 -.25 .1 -.31 C .1 -.44 -.14 -.45 -.14 -.55 C -.14 -.6 -.08 -.63 -.02 -.63 C .06 -.63 .11 -.6 .16 -.56 M .25 -.08 L .25 -.16 C .25 -.24 .31 -.29 .38 -.29 C .45 -.29 .51 -.24 .51 -.16 L .51 -.08", "the vowel sign vocalic ll: the letter vocalic ll, small below"),
    0x111BC: ("top", "M -.26 .1 L .26 .1", "the vowel sign e: a bar above"),
    0x111BD: ("top", "M -.26 .07 L .26 .07 M -.26 .29 L .26 .29", "the vowel sign ai: two bars above"),
    0x111BE: ("top", "M -.46 .04 C -.4 .2 -.32 .26 -.24 .26 C -.12 .26 -.1 .12 0 .12 C .1 .12 .12 .26 .24 .26 C .32 .26 .4 .2 .46 .04", "the vowel sign o: a wave of two arches above"),
    0x111C9: ("bot", "W .8 M .14 -.1 C .1 -.06 .06 -.05 .02 -.05 C -.05 -.05 -.09 -.09 -.09 -.14 C -.09 -.26 .13 -.24 .13 -.36 C .13 -.42 .08 -.46 .0 -.46 C -.06 -.46 -.1 -.44 -.14 -.41", "the sandhi mark: like a small Latin S below"),
    0x111CA: ("bot", "D 0 -.13 1.1", "a dot below"),
    0x111CB: ("top", "M .24 .05 L .24 .34", "the vowel modifier mark: a short upright above at the right"),
    0x111CC: ("bot", "M -.18 -.06 L .15 -.33", "the extra short vowel mark: a falling stroke below"),
    0x111CF: ("top", "M -.24 .38 C -.24 .0 .24 .0 .24 .38 D 0 .34 1-2", "the inverted nasal sign: a cup above with a dot in it"),
    0x11B60: ("top", "M 0 .06 L 0 .42", "the vowel sign oe: a short upright stroke above"),
    0x11B62: ("bot", "M -.22 -.05 C -.16 -.36 .16 -.36 .22 -.05", "the vowel sign ue: a cup below"),
    0x11B63: ("bot", "M -.22 -.05 C -.16 -.3 .16 -.3 .22 -.05 M -.22 -.37 C -.16 -.62 .16 -.62 .22 -.37", "the vowel sign uue: two cups below, one under the other"),
    0x11B64: ("top", "M -.2 .36 C .02 .38 .16 .24 .18 .04", "the vowel sign short e: a hook above, whose right end comes down"),
    0x11B66: ("top", "M -.22 .3 C -.16 -.01 .16 -.01 .22 .3", "the vowel sign candra e: a cup above"),
}
ABOUT = "Most Sharada letters have a bar along the top, but the bars of neighbours do not join; letters are as tall as capitals. Vowel signs stand above, below, before or after the letter, and a second consonant stands small below the first."
alphabet(globals(), FORMS, words=NOTES, low=0.3, bold=0.72, depth=0.35, marks=MARKS_, pairs=lambda a, b: False, stack=(0x111C0, [*range(0x11191, 0x111B3)], 0.55, {0x111AB: "G M .1 .98 C .5 .92 .85 .6 1.1 .1", 0x111A0: "G M .5 .94 C .75 .9 .74 .55 .4 .53 C .7 .55 .85 .45 .85 .3 C .85 .14 .74 .06 .58 .06 C .4 .06 .22 .14 .06 .32"}))
METRICS = (1410, -680)
_l = [chr(u) for u in FORMS]
_words = " ".join("".join(_l[(i * a + b) % len(_l)] for a, b in ((1, 0), (7, 3), (5, 1), (3, 2))[:2 + i % 3]) for i in range(len(_l)))
_m = [chr(u) for u in MARKS_]; _c = [chr(u) for u in range(0x11191, 0x111B3)]; _words += " " + " ".join(l + chr(v) for l in _c for v in (0x11182, 0x111B3, 0x111B4, 0x111B5, 0x111BF, 0x111C0, 0x111CE)) + " " + " ".join(_c[i] + chr(0x111C0) + _c[(i * 5 + j * 7) % 34] for i in range(34) for j in range(4)) + " " + " ".join(chr(u) + m for u in range(0x11183, 0x11191) for m in "𑆀𑆁") + " " + " ".join(s + l for l in _c for s in "𑇂𑇃")
QA = dict(
    code="Shrd", ocr=None, letters=[c for c in _l if c not in "𑆂𑆳𑆴𑆵𑆿𑇀𑇎𑭡𑭥𑭧𑇂𑇃"], words=_words, ref="𑆑", marks=_m, joined=False,
    trusted=["npm/noto-sans-sharada"], pointed=_words, room=(-1200, 1830), touch="[𑆳-𑆵𑆿𑇀𑇎\U00011B61\U00011B65\U00011B67]", bases=[chr(u) for u in range(0x11191, 0x111B3)])
GALLERY = ("South Asia", None, "𑆯𑆳𑆫𑆢𑆳")
ACCEPTED = {"a sharp corner in bold, drawn like the corners of Arbux Sans's Z, N and M": "𑆊𑇁", "where two strokes meet": "𑆌𑆐𑆖𑆫𑆭𑇍𑆶𑆻", "small second and joined letters: a corner or a curl where two strokes meet, looked at one by one": "uni11193.low uni11194.low uni11199.low uni111AC.low uni111B0.low uni111B1.low uni111B2.low".split()}      # looked at zoomed in (qa_zoom.py)
