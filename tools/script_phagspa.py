"""Arbux Phags-pa: original drawings for the script the lama Phagspa made in 1269 for the languages of the Mongol empire. A preview until native readers approve it.

Square letters of stems, bars and small boxes that join along one line. Drawn with tools/alphabet.py. What every character must look like: docs/scripts/phagspa.txt.
"""
from alphabet import alphabet, table

SCRIPT = dict(tag="phag", lang="mn-Phag", name="Phags-pa")
FORMS, NOTES = table("""
A840 / G M .06 .06 L .06 .94 L .69 .94 M .06 .60 L .69 .60 M .06 .26 C .32 .26 .53 .23 .69 .16 M .37 .24 L .37 .06 J .06 .94 .69 .94 / the letter ka: a stem with three arms to the right, and a short leg under the lowest arm, which bends down
A841 / G W .8 M .06 .94 L .06 .06 L .80 .06 M .06 .65 L .35 .65 M .35 .65 L .35 .94 L .72 .94 M .72 .94 C .66 .74 .66 .54 .72 .34 L .35 .34 L .35 .65 J .06 .94 .72 .94 / the letter kha: a stem and a foot like Latin L, joined by a short bar to a box at the upper right
A842 / G W .8 M .06 .06 L .06 .94 L .79 .94 M .06 .35 L .35 .35 M .35 .35 L .35 .66 L .72 .66 M .72 .66 C .66 .47 .66 .26 .72 .06 L .35 .06 L .35 .35 J .06 .94 .79 .94 / the letter ga: a stem with a bar at its top, joined by a short bar to a box at the lower right
A843 / G M .06 .06 L .06 .94 L .38 .94 L .38 .06 L .77 .06 C .68 .33 .68 .65 .81 .94 J .06 .94 .81 .94 / the letter nga: a square arch that runs on into a square cup, whose right side is bent inwards
A844 / G M .06 .06 L .06 .94 L .79 .94 C .68 .65 .68 .33 .76 .06 L .38 .06 L .38 .94 J .06 .94 .79 .94 / the letter ca: a stem and a tall box side by side under one bar; the right side of the box is bent inwards
A845 / G M .06 .94 L .06 .06 M .06 .50 L .33 .50 M .33 .50 L .33 .94 L .74 .94 C .64 .65 .64 .33 .71 .06 L .33 .06 L .33 .50 L .66 .50 J .06 .94 .74 .94 / the letter cha: a stem joined by a bar to a tall box, and the bar runs on through the box
A846 / G M .06 .94 L .06 .06 L .76 .06 C .67 .33 .67 .65 .80 .94 M .38 .94 L .38 .06 J .06 .94 .80 .94 / the letter ja: three uprights on one foot, open at the top; the right one is bent inwards
A847 / G M .66 .94 L .06 .94 L .06 .06 L .66 .06 M .37 .94 L .37 .50 L .66 .50 J .06 .94 .66 .94 / the letter nya: like Latin E without its middle arm, with a small letter L that hangs from the top bar
A848 / G M .06 .94 L .06 .06 L .77 .06 M .06 .46 L .77 .46 M .36 .46 C .22 .65 .28 .92 .48 .92 C .57 .92 .65 .89 .70 .82 (i L .77 .94 ) (r C .75 .90 .82 .94 .92 .94 ) J .06 .94 .92 .94 / the letter ta: a stem with two arms to the right, in the middle and at the foot, and a hook on the middle arm that opens to the right
A849 / G W .85 M .06 .06 L .06 .94 L .82 .94 C .67 .65 .66 .33 .73 .06 C .58 .08 .46 .16 .39 .27 M .39 .94 L .39 .09 C .26 .11 .15 .17 .06 .28 J .06 .94 .82 .94 / the letter tha: two bays side by side under one bar, each closed below by a curve that falls to the right
A84A / G M .06 .94 L .06 .06 M .06 .28 C .16 .16 .28 .08 .45 .06 C .37 .33 .37 .65 .50 .94 J .06 .94 .50 .94 / the letter da: a stem joined near its foot by a curve to a second stem that is bent inwards
A84B / G M .06 .06 L .06 .94 L .72 .94 C .46 .75 .27 .52 .27 .28 C .26 .12 .35 .05 .48 .05 C .60 .05 .68 .15 .68 .29 C .68 .45 .58 .57 .41 .62 J .06 .94 .72 .94 / the letter na: a stem and a bar that turns back down into a loop
A84C / G M .06 .94 L .80 .94 C .68 .65 .68 .33 .76 .06 L .38 .06 L .38 .61 L .06 .61 L .06 .06 J .06 .94 .80 .94 / the letter pa: a bar at the top that turns down at the right, along the foot, up again and over to the left into a leg
A84D / G M .06 .06 L .06 .94 L .80 .94 C .68 .65 .68 .33 .76 .06 L .40 .06 L .40 .50 L .06 .50 J .06 .94 .80 .94 / the letter pha: a stem and a bar at the top that turns down at the right, along the foot, up again and back to the stem
A84E / G M .06 .06 L .06 .94 L .80 .94 C .69 .68 .69 .47 .72 .26 C .75 .04 .69 -.07 .56 -.07 C .43 -.07 .38 .04 .39 .22 C .40 .42 .32 .50 .18 .50 L .06 .50 J .06 .94 .80 .94 / the letter ba: a stem and a bar at the top that turns down at the right, round a bowl and back to the stem
A84F / G M .06 .94 L .72 .94 C .50 .79 .28 .52 .28 .28 C .28 .12 .37 .05 .48 .05 C .61 .05 .69 .13 .69 .28 C .69 .50 .43 .65 .06 .65 L .06 .06 J .06 .94 .72 .94 / the letter ma: a bar at the top that turns back down into a loop, whose end crosses it and runs left into a leg
A850 / G M .06 .06 L .06 .94 L .78 .94 M .50 .94 L .50 .73 M .06 .51 L .28 .51 M .52 .38 C .39 .30 .28 .38 .28 .52 C .28 .65 .37 .73 .50 .73 C .65 .73 .75 .62 .75 .44 C .75 .20 .57 .06 .30 .06 J .06 .94 .78 .94 / the letter tsa: a stem and a bar at the top, from which a round coil hangs that is also joined to the stem
A851 / G M .06 .06 L .06 .94 L .68 .94 M .48 .94 C .33 .82 .27 .67 .34 .50 L .43 .50 C .57 .50 .65 .42 .65 .28 C .65 .13 .55 .06 .39 .06 L .30 .06 J .06 .94 .68 .94 / the letter tsha: a stem, and at its right a letter like the digit 5 under one bar
A852 / G M .06 .06 L .06 .94 L .81 .94 C .74 .75 .72 .54 .72 .06 M .06 .24 L .38 .24 M .38 .06 L .38 .52 L .72 .52 J .06 .94 .81 .94 / the letter dza: two stems under a bar, with a shorter stem between them that is joined to the right one above and to the left one below
A853 / G W .85 M .06 .94 L .06 .06 L .89 .06 M .06 .62 L .34 .62 M .34 .94 L .34 .29 M .34 .62 C .45 .79 .62 .91 .79 .94 C .70 .72 .71 .52 .79 .33 C .62 .35 .45 .46 .34 .62 J .06 .94 .79 .94 / the letter wa: a stem with a foot like Latin L, joined to a short stem with a leaf at its right
A854 / G M .77 .06 L .06 .06 L .06 .94 L .18 .94 C .41 .94 .68 .77 .68 .52 C .68 .38 .60 .30 .48 .30 C .37 .30 .28 .38 .28 .52 C .28 .77 .55 .94 .77 .94 J .06 .94 .77 .94 / the letter zha: a stem with a foot like Latin L, and a loop that hangs from the bar at its top
A855 / G M .06 .06 L .06 .94 L .80 .94 C .68 .65 .68 .33 .75 .06 M .38 .94 L .38 .06 J .06 .94 .80 .94 / the letter za: three legs under one bar; the right one is bent inwards
A856 / G M .85 .06 L .06 .06 L .06 .94 L .38 .94 L .38 .39 L .75 .39 C .70 .57 .69 .75 .74 .94 J .06 .94 .74 .94 / the small letter a: a stem with a foot, and a bar at the top that steps down into a square cup
A857 / G M .06 .94 L .63 .94 C .51 .81 .44 .67 .40 .50 M .06 .50 L .33 .50 C .47 .50 .55 .40 .55 .28 C .55 .13 .47 .06 .31 .06 L .06 .06 J .06 .94 .63 .94 / the letter ya: like the digit 3 with a straight top bar, and its other two arms are straight too
A858 / G M .06 .94 L .06 .06 M .06 .50 L .40 .50 M .50 .94 C .37 .65 .37 .33 .45 .06 J .06 .94 .50 .94 / the letter ra: like Latin H whose right side is bent inwards
A859 / G M .06 .94 L .74 .94 C .70 .75 .70 .55 .74 .37 L .40 .37 L .40 .65 L .06 .65 L .06 .06 L .84 .06 J .06 .94 .74 .94 / the letter la: a bar at the top that turns down at the right, back to the left in a step, and down into a stem with a foot
A85A / G M .85 .94 L .06 .94 L .06 .06 L .40 .06 L .40 .60 L .77 .60 C .70 .41 .70 .22 .76 .06 J .06 .94 .85 .94 / the letter sha: a bar at the top, a stem at its left that turns along the foot and up into a square arch
A85B / G M .06 .94 L .62 .94 C .39 .77 .18 .57 .06 .34 M .06 .67 L .06 .06 M .06 .34 L .26 .12 L .63 .50 J .06 .94 .62 .94 / the letter sa: a bar at the top that turns back down to a short stem, and a leaning cup at its right
A85C / G M .06 .94 L .06 .06 M .06 .30 C .16 .22 .26 .16 .36 .13 L .50 .38 C .36 .43 .28 .52 .28 .65 C .28 .79 .37 .86 .49 .86 C .58 .86 .65 .84 .72 .78 (i L .80 .94 ) (r C .76 .89 .83 .94 .94 .94 ) J .06 .94 .94 .94 / the letter ha: a stem joined near its foot to a leaning letter like S, whose top ends in a small hook
A85D / G M .06 .94 L .63 .94 C .43 .81 .21 .65 .06 .48 L .23 .31 C .28 .40 .34 .44 .43 .44 C .56 .44 .62 .36 .62 .25 C .62 .13 .55 .06 .40 .06 L .06 .06 M .06 .68 L .06 .30 J .06 .94 .63 .94 / the letter a: a bar at the top that turns back down to a short stem, and a bowl below like the lower half of the digit 3
A85E / G (n M .06 .06 L .06 .94 L .35 .94 ) M .35 .94 L .72 .94 C .46 .75 .27 .50 .27 .28 C .27 .12 .35 .05 .48 .05 C .60 .05 .68 .13 .68 .28 C .68 .40 .63 .48 .52 .53 J .35 .94 .72 .94 / the vowel i: a bar at the top that turns back down into an open loop, and a stem at its left when no letter stands before it
A85F / G (n M .06 .94 L .06 .06 M .06 .50 L .29 .50 M .61 .69 C .71 .62 .72 .49 .64 .40 C .52 .28 .29 .33 .29 .58 C .29 .82 .43 .95 .62 .95 C .82 .95 .96 .80 .96 .55 C .96 .24 .77 .06 .46 .06 J .96 .50 .96 .50 ) (l M .29 .94 L .98 .94 M .64 .52 C .68 .44 .62 .35 .52 .35 C .42 .35 .33 .40 .33 .50 C .33 .62 .45 .70 .62 .70 C .82 .70 .94 .58 .94 .39 C .94 .17 .77 .06 .46 .06 J .29 .94 .98 .94 ) / the vowel u: a round coil, joined to a stem at its left when no letter stands before it; after a letter it is smaller and stands under a bar
A860 / G (n M .06 .06 L .06 .94 L .38 .94 ) M .38 .06 L .38 .94 L .79 .94 M .38 .06 L .44 .06 C .51 .26 .61 .43 .74 .55 J .38 .94 .79 .94 / the vowel e: a stem with a bar at its top and a slanting stroke that rises from its foot, and a second stem at its left when no letter stands before it
A861 / G (n M .06 .94 L .06 .06 M .06 .50 L .10 .50 ) M .45 .94 C .35 .75 .24 .61 .10 .50 C .24 .40 .35 .26 .45 .06 J .10 .50 .10 .50 / the vowel o: like Latin K; after a letter it has no stem and stands on a bar in the middle of the height
A862 / G M .70 .06 L .06 .06 L .06 .94 L .68 .94 C .53 .79 .45 .63 .42 .45 C .28 .46 .16 .49 .06 .55 J .06 .94 .68 .94 / the letter qa: a stem with a foot and a bar at the top that turns back down, round to the stem
A863 / G W .8 M .82 .06 L .06 .06 L .06 .94 L .82 .94 C .70 .75 .68 .57 .72 .37 C .59 .39 .47 .45 .38 .55 M .38 .94 L .38 .39 C .26 .43 .14 .49 .06 .59 J .06 .94 .82 .94 / the letter xa: a stem with a foot, and two short bays side by side under the bar at its top
A864 / G M .06 .94 L .06 .06 M .06 .30 C .16 .22 .26 .16 .36 .13 L .50 .38 C .36 .43 .28 .52 .28 .65 C .28 .77 .35 .85 .47 .85 C .60 .85 .65 .74 .70 .57 C .77 .36 .84 .20 .97 .06 C .97 .40 1.04 .68 1.17 .94 C .92 .95 .75 .92 .65 .80 J .06 .94 1.17 .94 / the letter fa: a stem joined near its foot to a leaning letter like S, which runs on into a narrow wedge that points down
A865 / G M .70 .94 L .06 .94 L .06 .06 L .68 .06 C .53 .20 .45 .36 .42 .55 C .28 .55 .16 .52 .06 .46 J .06 .94 .70 .94 / the letter gga: a stem with a bar at its top, and a foot that turns back up and round to the stem
A866 / G M .06 .94 L .06 .06 L .42 .06 C .34 .36 .34 .68 .47 .94 J .06 .94 .47 .94 / the vowel ee: a narrow square cup whose right side is bent inwards
A867 / G M .34 .94 L .06 .94 C .09 .61 .18 .31 .36 .06 C .40 .36 .48 .68 .63 .94 L .34 .94 J .06 .94 .63 .94 / the second letter wa: a narrow triangle that points down
A868 / G M .05 .94 C .11 .65 .11 .36 .06 .06 C .33 .06 .43 .26 .43 .54 C .43 .72 .40 .86 .37 .94 J .05 .94 .37 .94 / the second letter ya: a narrow cup with a pointed foot at the left
A869 / G M .77 .94 L .06 .94 L .06 .06 M .06 .54 L .77 .54 M .36 .54 C .22 .35 .28 .08 .48 .08 C .58 .08 .65 .12 .70 .18 (i L .77 .06 ) (r C .75 .10 .82 .06 .94 .06 ) J .06 .94 .94 .06 / the letter tta: a stem with two arms to the right, at its top and in the middle, and a hook under the middle arm that opens to the right
A86A / G W .85 M .06 .94 L .06 .06 L .78 .06 C .65 .33 .65 .68 .73 .94 C .59 .91 .48 .85 .39 .74 M .39 .06 L .39 .92 C .26 .89 .14 .83 .06 .72 J .06 .94 .78 .06 / the letter ttha: two bays side by side on one foot, each closed above by a curve that rises to the right
A86B / G M .06 .94 L .06 .06 M .06 .72 C .16 .84 .28 .91 .45 .94 C .36 .65 .36 .33 .49 .06 J .06 .94 .49 .06 / the letter dda: a stem joined near its top by a curve to a second stem that is bent inwards
A86C / G M .06 .94 L .06 .06 L .72 .06 C .46 .26 .27 .50 .27 .71 C .27 .87 .35 .95 .48 .95 C .60 .95 .68 .86 .68 .72 C .68 .56 .59 .44 .41 .37 J .06 .94 .72 .06 / the letter nna: a stem and a foot that turns back up into a loop
A86D / G M .06 .94 L .64 .94 C .51 .81 .43 .67 .40 .50 M .06 .60 C .13 .53 .22 .50 .32 .50 L .40 .50 C .50 .50 .55 .42 .55 .32 C .55 .21 .48 .13 .37 .13 L .27 .13 C .18 .13 .11 .11 .06 .06 J .06 .94 .64 .94 / the letter ya in its second shape: like the digit 3 with a straight top bar, and its other two arms curve at their ends
A86E / G M .85 .94 L .06 .94 L .06 .10 L .40 .28 L .40 .61 L .75 .61 C .70 .43 .70 .22 .75 .06 J .06 .94 .85 .94 / the letter sha in its second shape: a bar at the top, a stem at its left whose foot slants up into a square arch
A86F / G M .06 .94 L .06 .06 M .06 .30 C .16 .22 .26 .16 .36 .13 L .50 .38 C .36 .43 .28 .52 .28 .64 (i C .28 .78 .37 .86 .49 .86 C .64 .86 .76 .77 .85 .67 ) (r C .28 .82 .40 .94 .58 .94 L .78 .94 ) J .06 .94 .78 .94 / the letter ha in its second shape: a stem joined near its foot to a leaning letter like S, whose top falls to the right
A870 / G W .85 M .06 .94 L .06 .06 M .06 .30 C .18 .21 .30 .13 .45 .09 L .57 .34 C .35 .41 .25 .54 .25 .68 C .25 .80 .31 .87 .41 .87 C .53 .87 .62 .77 .62 .62 M .62 .68 C .62 .82 .67 .91 .76 .91 C .95 .91 .96 .43 1.21 .06 C 1.21 .40 1.26 .68 1.40 .94 C 1.15 .95 .99 .91 .91 .81 J .06 .94 1.40 .94 / the letter fa in its second shape: a stem joined near its foot to a leaning letter like S, then a small arch, then a narrow wedge that points down
A871 / G M .06 .94 L .43 .94 C .21 .72 .08 .40 .06 .06 J .06 .94 .43 .94 / the second letter ra: like the digit 7
A872 / G M .06 .94 L .06 .06 M .06 .50 L .38 .50 J .06 .50 .38 .50 / the first letter ra: a stem with a short bar to the right in the middle
A873 / G D .24 .50 1.5 F -.01 .50 .21 .59 .21 .40 M .37 .94 C .67 .72 .67 .29 .37 .06 / the sign for a nasal sound: a drop that points to the left, inside a bow that opens to the left
A874 / G M .21 .44 C .09 .51 .05 .61 .05 .71 C .05 .86 .14 .94 .28 .94 C .44 .94 .54 .84 .54 .68 C .54 .47 .39 .22 .18 .06 M .68 .89 C .84 .68 .84 .33 .55 .11 / a sign at the start of a text: like the digit 9, with a bow at its right
A875 / G W .3 M .10 .70 C -.02 .79 .04 .96 .23 .96 C .45 .96 .49 .68 .31 .55 M .13 .26 C -.03 .34 .03 .56 .23 .56 C .40 .56 .45 .41 .40 .29 C .36 .18 .28 .10 .19 .04 M .60 .94 C .72 .86 .72 .68 .60 .56 C .72 .44 .72 .21 .54 .07 / a double sign at the start of a text: two hooks one above the other, like the digit 3, with two bows at the right
A876 / G M .06 .94 L .06 .06 / the shad, which ends a part of a text: one upright
A877 / G M .06 .94 L .06 .06 M .36 .94 L .36 .06 / the double shad, which ends a text: two uprights
""")
ABOUT = "Phags-pa is written in columns from top to bottom, and the columns run from left to right. A font holds the letters turned a quarter turn to the left, as they are described here: the app turns the whole line. Neighbouring letters join along the top, and a few along the foot or in the middle."
alphabet(globals(), FORMS, words=NOTES, bold=0.68, high=0.98, depth=0.35)
BARE, LETTERS = globals()["BARE"], globals()["LETTERS"]      # made by alphabet() above
GALLERY = ("East Asia", None, "ꡏꡡꡃ ꡣꡡꡙ")
# Letters join along the top. O joins in the middle on both sides, and _LOW join the next letter in the middle or along the foot. Beside those, a neighbour loses
# its own bar and its ink meets their bar: forms with "m" (meets) at that side. This script runs from left to right, so the first letter of a word joins at its right.
from alphabet import Grid, K, joined
import re, skia
_O, _LOW = 0xA861, (0xA869, 0xA86A, 0xA86B, 0xA86C, 0xA872)
_MEETS = {".l.init": ("", "m"), ".l.medi": ("t", "m"), ".m.fina": ("m", ""), ".t.medi": ("m", "t"), ".m.medi": ("m", "m")}      # {form: (right, left)}
_BEFORE_O = {0xA85C: re.sub(r"C .58 .86 .*? J", "C .76 .86 .70 .50 .92 .50 J", FORMS[0xA85C]), 0xA86F: re.sub(r"\(i .*? J", "C .28 .78 .37 .86 .49 .86 C .76 .86 .70 .50 .92 .50 J", FORMS[0xA86F])}      # the top comes down to the middle
_JOIN = [u for u, t in FORMS.items() if "J " in t and u not in (_O, 0xA872)]


def _meet(P, u, right, left):
    st, n, xl, xr = joined(K(P, P.cap * 0.98), _BEFORE_O.get(u, FORMS[u]) if right == "m" else FORMS[u], right == "t", bool(left), 0.68); y = Grid(K(P, P.cap * 0.98)).y(.5)
    ink = [(v.x(), abs(v.y() - y)) for s in st[:n] for m in [skia.PathMeasure(s.p, False)] for i in range(61) for v in [m.getPosTan(m.getLength() * i / 60)[0]]]
    at = next(a for far in (.07, .14, 1) for a in [[x for x, d in ink if d < far * P.cap]] if a and (right != "m" or max(a) > max(x for x, _ in ink) - .25 * P.cap or far > .1))
    if left == "m":
        st = st[:n] + st[n + 1:]; xl = min(at)
    if right == "m":
        xr = max(at)
    return st, n, xl, xr


def _add():
    global zone, bare, FEATURES
    base = {n: n for n in LETTERS}; old_zone, old_bare = zone, bare; own = {}
    for u in _JOIN:
        for end, (r, l) in _MEETS.items():
            n = f"uni{u:04X}{end}"; base[n] = f"uni{u:04X}"; own[n] = lambda P, a=(u, r, l): _meet(P, *a); BARE[n] = n
            LETTERS[n] = (None, lambda P, n=n: (lambda s: (s[0], dict(xl=s[2], xr=s[3])))(own[n](P)))
    zone = lambda n, P: old_zone(base[n], P)
    bare = lambda n, P: (lambda s: s[0][:s[1]])(own[n](P)) if n in own else old_bare(n, P)
    N = lambda e, us=_JOIN: "[" + " ".join(f"uni{u:04X}{e}" for u in us) + "]"
    FEATURES = re.sub(r"(feature |\} )(init|fina)\b", lambda m: m[1] + ("fina" if m[2] == "init" else "init"), FEATURES)
    low = "[" + " ".join(f"uni{u:04X}.{e}" for u in (*_LOW, _O) for e in ("fina", "medi")) + " uniA85F.fina " + " ".join(f"uni{u:04X}.l.medi" for u in _LOW[:4]) + "]"; o = f"[uni{_O:04X}.init uni{_O:04X}.medi]"
    FEATURES += f"feature calt {{\n lookup A {{ sub {N('.fina')}' {o} by {N('.m.fina')}; }} A;\n lookup B {{ sub {N('.medi')}' {o} by {N('.t.medi')}; }} B;\n" + "".join(
        f" lookup {k} {{ sub {low} {N(a)}' by {N(b)}; }} {k};\n" for k, a, b in (("C", ".init", ".l.init"), ("D", ".medi", ".l.medi"), ("E", ".t.medi", ".m.medi"))) + "} calt;\n"


_add()
METRICS = (1010, -410)
_l = [chr(u) for u in FORMS]
_words = " ".join("".join(_l[(i * a + b) % len(_l)] for a, b in ((1, 0), (7, 3), (5, 1), (3, 2))[:2 + i % 3]) for i in range(len(_l)))
QA = dict(
    own_box=True,      # the published font sets its letters a little off the baseline, so the letters' own height is compared
    code="Phag", ocr=None, letters=[c for c in _l if c not in ""], words=_words, ref="ꡁ",
    trusted=["npm/noto-sans-phags-pa"], pointed=_words, room=(-560, 1330))
ACCEPTED = {"a sharp corner in bold, drawn like the corners of Arbux Sans's Z, N and M": "ꡁꡂꡃꡄꡅꡆꡉꡋꡌꡍꡎꡏꡒꡕꡖꡗꡙꡚꡛꡝꡞꡟꡢꡣꡤꡥꡦꡧꡨꡪꡬꡭꡮꡰꡱ"}      # looked at zoomed in (qa_zoom.py)
