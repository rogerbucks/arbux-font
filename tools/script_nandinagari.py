"""Arbux Nandinagari: original drawings for Sanskrit, in the script of southern Indian manuscripts and inscriptions. A preview until native readers approve it.

Letters with a line along the top and a stem at the right. Drawn with tools/alphabet.py. What every character must look like: docs/scripts/nandinagari.txt.
"""
from alphabet import Mark, draw, alphabet, table

SCRIPT = dict(tag="nand", lang="sa-Nand")
GALLERY = ('South Asia', None, '𑧁𑧞𑦿𑧒𑧁𑦰𑧈𑧓')
FORMS, NOTES = table("""
119A0 / G M .06 .94 L 1.06 .94 L 1.06 .06 M .45 .94 C .42 .75 .27 .62 .08 .57 C .37 .55 .68 .41 .68 .20 C .68 .10 .62 .05 .52 .05 C .42 .05 .36 .11 .36 .20 C .36 .32 .44 .42 .53 .52 L .95 .92 A 1.04 1.00 1.06 .00 / a line along the top and a stem at its right, with a wavy stroke at the left that ends in a loop and runs up to the corner
119A1 / G M .06 .94 L 1.06 .94 L 1.06 .06 M .45 .94 C .42 .75 .27 .62 .08 .57 C .37 .55 .68 .41 .68 .20 C .68 .10 .62 .05 .52 .05 C .42 .05 .36 .11 .36 .20 C .36 .32 .44 .42 .53 .52 L .95 .92 M 1.06 .94 L 1.53 .94 L 1.53 .06 A 1.53 1.00 1.53 .00 / the letter a with a second stem at its right
119A2 / G M .06 .94 L .59 .94 C .58 .75 .38 .62 .15 .57 C .42 .58 .59 .48 .59 .32 C .59 .18 .50 .11 .35 .10 L .12 .10 D .12 .10 1.35 M .31 .09 C .40 .04 .48 -.05 .55 -.14 A .54 1.00 .46 -.19 / like the digit 3 under a line, with a drop at its foot and a leg that slants below the line
119A3 / G M .06 .94 L .59 .94 C .58 .75 .38 .62 .15 .57 C .42 .58 .59 .48 .59 .32 C .59 .18 .50 .11 .35 .10 L .12 .10 D .12 .10 1.35 M .31 .09 C .40 .04 .48 -.05 .55 -.14 M .59 .94 C .59 1.04 .55 1.08 .55 1.18 C .55 1.28 .65 1.35 .79 1.35 C .95 1.35 1.02 1.27 1.02 1.12 L 1.02 .06 A .81 1.00 1.02 .00 / the letter i with a stem at its right that rises high and bends over to the left
119A4 / G M .06 .94 L .38 .94 L .38 .45 M .38 .67 C .65 .68 .79 .54 .79 .36 C .79 .15 .65 .04 .38 .04 C .23 .04 .14 .06 .04 .11 A .38 1.00 .38 .00 / a stem under a short line, joined at its right to a round bow open at the left
119A5 / G M .06 .94 L .38 .94 L .38 .45 M .38 .67 C .65 .68 .79 .54 .79 .36 C .79 .15 .65 .04 .38 .04 C .23 .04 .14 .06 .04 .11 M .72 .21 C .81 .12 .80 .02 .80 -.04 C .80 -.18 .65 -.25 .38 -.25 C .23 -.25 .14 -.23 .05 -.18 A .38 1.00 .38 -.32 / the letter u with a second bow below it
119A6 / G M .06 .94 L .45 .94 L .45 .06 L .06 .06 M .09 .50 L .91 .50 M .91 .94 L .91 .06 A .62 1.00 .69 .00 / like Latin E turned round, joined by its middle bar to a stem at the right
119A7 / G M .06 .94 L .45 .94 L .45 .06 L .06 .06 M .09 .50 L .91 .50 M .91 .94 L .91 -.08 C .91 -.26 .99 -.33 1.13 -.33 C 1.19 -.33 1.23 -.32 1.27 -.32 A .62 1.00 .62 .00 / the letter vocalic r whose right stem goes below the line and hooks to the right
119AA / G M .07 .94 L .87 .94 L .47 .06 Z A .81 1.00 .47 .00 / a triangle that stands on its point
119AB / G M .07 .94 L .87 .94 L .47 .06 Z M .66 .94 L .40 1.40 A .77 1.00 .47 .00 / a triangle that stands on its point, with a slanting stroke above
119AC / G M .06 .94 L .58 .94 C .56 .75 .38 .62 .15 .58 C .42 .58 .59 .48 .59 .32 C .59 .13 .47 .05 .30 .05 C .15 .05 .06 .11 .06 .21 C .06 .31 .15 .35 .25 .35 C .39 .35 .48 .27 .57 .18 M .58 .41 C .68 .38 .90 .39 .90 .62 L .90 .92 C .90 1.08 1.00 1.18 1.20 1.18 A .46 1.00 .31 .00 / like the digit 3 with a ring at its foot, and a stroke at the right that rises high and bends over to the right
119AD / G M .06 .94 L 1.06 .94 L 1.06 .06 M .45 .94 C .42 .75 .27 .62 .08 .57 C .37 .55 .68 .41 .68 .20 C .68 .10 .62 .05 .52 .05 C .42 .05 .36 .11 .36 .20 C .36 .32 .44 .42 .53 .52 L .95 .92 M 1.06 .94 L 1.53 .94 L 1.53 .06 M 1.53 .94 L 1.26 1.40 M 1.11 .94 L .84 1.40 A 1.53 1.00 1.53 .00 / the letter aa with two slanting strokes above
119AE / G M .06 .94 L .62 .94 L .62 .06 M .62 .58 C .52 .64 .45 .67 .34 .67 C .18 .67 .10 .56 .10 .45 C .10 .32 .18 .23 .33 .23 C .54 .23 .69 .55 .94 .55 C 1.05 .55 1.08 .46 1.08 .35 L 1.08 .06 A .62 1.00 .62 .00 / a stem with a ring at its left and an arch at its right, under a line
119AF / G M .06 .94 L .99 .94 L .99 .06 M .38 .94 C .37 .73 .27 .58 .08 .50 L .45 .06 M .62 .94 C .68 .73 .83 .62 .99 .50 A .99 1.00 .99 .00 / an angle like the sign < and a stem at the right joined by a slanting stroke, under a line
119B0 / G M .06 .94 L .81 .94 L .81 .06 M .36 .94 C .40 .73 .42 .58 .42 .38 C .42 .23 .35 .17 .24 .17 C .13 .17 .07 .23 .07 .33 C .07 .45 .17 .52 .40 .52 A .78 1.00 .81 .00 / a curved stem that ends in a ring, and a straight stem at the right, under a line
119B1 / G M .98 .06 L .98 .94 L .06 .94 L .06 .65 C .06 .49 .14 .41 .28 .41 C .43 .41 .52 .48 .52 .73 C .52 .48 .62 .41 .77 .41 C .86 .41 .93 .44 .98 .49 A .98 1.00 .98 .00 / two bowls side by side that hang from the line, joined to a stem at the right
119B2 / G M .06 .94 L .65 .94 L .08 .29 L 1.04 .29 O .95 .62 .15 .15 A .58 1.00 .54 .23 / like Latin Z with a small ring at its right
119B3 / G M .06 .94 L .72 .94 L .72 .06 M .72 .74 L .08 .50 C .32 .43 .58 .27 .71 .08 A .72 1.00 .72 .00 / an open angle that points to the left, joined to a stem at the right, under a line
119B4 / G M .06 .94 L .56 .94 L .56 .06 O .56 .45 .47 .28 A .56 1.00 .56 .00 / a wide ring with a stem through its middle, under a short line at the left
119B5 / G M .06 .94 L .49 .94 C .46 .73 .31 .62 .12 .55 C .42 .55 .70 .38 .70 .21 C .70 .11 .64 .05 .55 .05 C .45 .05 .38 .11 .38 .21 C .38 .38 .60 .52 .81 .52 C .96 .52 1.03 .45 1.03 .31 L 1.03 .06 A .45 1.00 1.03 .00 / a wavy stroke from a short line, with a loop that runs up into an arch at the right
119B6 / G M .06 .94 L .50 .94 L .50 .06 M .09 .52 L .95 .52 L .95 .06 A .50 1.00 .50 .00 / a stem crossed by a bar whose right end bends down into a second stem, under a short line
119B7 / G M 1.06 .76 C .96 .87 .83 .93 .65 .93 C .31 .93 .07 .73 .07 .38 C .07 .15 .15 .05 .31 .05 C .45 .05 .52 .13 .52 .25 C .52 .33 .47 .38 .39 .42 M .36 .42 L .95 .42 M .91 .42 C .82 .37 .78 .31 .78 .23 C .78 .12 .87 .05 1.00 .05 C 1.15 .05 1.22 .19 1.22 .38 C 1.22 .48 1.20 .56 1.16 .64 A .65 1.00 1.00 .00 / a big ring open at the upper right, whose two feet turn in under a bar in its middle
119B8 / G M .08 .94 L .53 .94 L .53 .45 M .53 .70 C .23 .73 .06 .58 .06 .37 C .06 .17 .23 .06 .46 .06 C .65 .06 .77 .12 .85 .21 A .50 1.00 .46 .00 / a short stem under a line, joined at its left to a big bowl open at the right
119B9 / G M .06 .94 L .50 .94 L .50 .42 O .50 .37 .42 .31 A .50 1.00 .50 .00 / a ring with a short stem that comes into it from the line above
119BA / G M .06 .94 L .58 .94 C .56 .75 .38 .62 .15 .58 C .42 .58 .59 .48 .59 .32 C .59 .13 .47 .05 .30 .05 C .15 .05 .06 .11 .06 .21 C .06 .31 .15 .35 .25 .35 C .39 .35 .48 .27 .57 .18 A .50 1.00 .31 .00 / like the digit 3 with a ring at its foot, under a line
119BB / G M .06 .94 L .48 .94 L .48 .44 M .48 .70 C .20 .71 .08 .54 .08 .37 C .08 .15 .23 .05 .50 .05 C .81 .05 1.08 .23 1.08 .50 C 1.08 .62 1.02 .67 .93 .67 C .84 .67 .78 .60 .78 .52 C .78 .40 .88 .34 1.04 .34 A .45 1.00 .50 .00 / a short stem under a line, joined to a big bowl that ends at the right in a small ring
119BC / G M .06 .06 L .06 .94 L 1.02 .94 L 1.02 .06 M .54 .94 L .54 .06 A 1.02 1.00 1.02 .00 / three stems that hang from a line
119BD / G M .06 .94 L .75 .94 L .75 .06 M .75 .58 C .31 .59 .08 .42 .08 .06 A .75 1.00 .75 .00 / a stem at the right joined to a bow that runs down at the left, under a line
119BE / G M .75 .06 L .75 .94 L .32 .94 C .15 .94 .06 .88 .06 .76 C .06 .64 .17 .58 .32 .58 L .46 .58 M .32 .58 C .17 .58 .08 .50 .08 .38 C .08 .25 .20 .19 .38 .19 C .55 .19 .68 .22 .75 .28 A .75 1.00 .75 .00 / two bowls like Latin E, joined at the top and the foot to a stem at the right
119BF / G M .06 .94 L .47 .94 C .45 .75 .27 .64 .08 .57 C .35 .57 .52 .54 .52 .35 L .52 .06 A .42 1.00 .52 .00 / a wavy stroke from a short line that ends in a stem
119C0 / G M .60 .62 C .60 .82 .50 .94 .32 .94 C .15 .94 .07 .82 .07 .68 C .07 .58 .14 .52 .22 .52 C .30 .52 .35 .58 .35 .65 C .35 .74 .29 .79 .22 .79 C .15 .79 .10 .76 .08 .72 M .60 .62 C .60 .82 .69 .94 .83 .94 C 1.00 .94 1.05 .82 1.05 .65 L 1.05 .06 A .85 1.00 1.05 .00 / a small ring at the left that runs into two arches, the right one with a long stem
119C1 / G M .06 .94 L .75 .94 L .75 .06 M .75 .55 C .42 .55 .08 .52 .08 .28 C .08 .18 .15 .12 .25 .12 C .35 .12 .41 .18 .41 .28 C .41 .38 .35 .46 .27 .52 A .75 1.00 .75 .00 / a ring at the end of a bar, joined to a stem at the right, under a line
119C2 / G M .72 .06 L .72 .94 L .06 .94 L .06 .77 C .06 .52 .17 .41 .40 .41 C .54 .41 .65 .46 .72 .55 A .72 1.00 .72 .00 / a bowl that hangs from the line, joined to a stem at the right
119C3 / G W .6 M .72 .06 L .72 .94 L .06 .94 L .06 .77 C .06 .52 .17 .41 .40 .41 C .54 .41 .65 .46 .72 .55 M .72 .92 C .78 .98 .86 1.00 .94 1.00 C 1.10 1.00 1.18 .92 1.18 .80 C 1.18 .65 1.06 .56 .88 .53 C 1.12 .53 1.18 .44 1.18 .28 L 1.18 .06 A .81 1.00 .72 .00 / the letter pa joined to a letter like Latin R without its stem
119C4 / G M .06 .94 L .74 .94 L .74 .06 M .74 .59 C .65 .65 .54 .68 .41 .68 C .22 .68 .09 .59 .09 .43 C .09 .28 .22 .18 .40 .18 C .54 .18 .65 .23 .74 .29 M .22 .62 L .59 .25 A .74 1.00 .74 .00 / a bowl with a slanting stroke across it, joined to a stem at the right, under a line
119C5 / G M .06 .94 L .75 .94 L .75 .06 M .75 .55 L .12 .55 L .12 .06 A .75 1.00 .75 .00 / a stem under a line, joined by a bar in its middle to a short stem at the left
119C6 / G M .08 .94 L .82 .94 L .82 .06 M .35 .94 C .38 .65 .41 .50 .41 .35 C .41 .19 .35 .12 .23 .12 C .12 .12 .06 .20 .06 .30 C .06 .44 .19 .50 .42 .50 L .82 .50 A .82 1.00 .82 .00 / a curved stem that ends in a ring, joined by a bar to a stem at the right, under a line
119C7 / G M .06 .94 L .84 .94 L .84 .06 M .32 .94 C .36 .73 .27 .54 .08 .44 C .19 .31 .31 .26 .45 .26 C .62 .26 .77 .35 .84 .46 A .84 1.00 .84 .00 / a curved stroke that bends into a bowl, joined to a stem at the right, under a line
119C8 / G M .06 .94 L .65 .94 L .65 .06 M .09 .50 L .65 .50 A .65 1.00 .65 .00 / a stem with a bar to the left in its middle, under a line
119C9 / G M .06 .94 L .95 .94 L .95 .06 M .23 .06 C .15 .18 .11 .28 .11 .38 C .11 .53 .17 .60 .29 .60 C .45 .60 .55 .52 .55 .32 C .55 .50 .65 .60 .81 .60 C .86 .60 .91 .59 .95 .57 A .95 1.00 .95 .00 / two arches like a round Latin m, joined to a stem at the right, under a line
119CA / G M .06 .94 L .72 .94 L .72 .06 M .72 .58 C .63 .65 .52 .67 .41 .67 C .22 .67 .10 .58 .10 .43 C .10 .28 .22 .19 .41 .19 C .54 .19 .65 .24 .72 .30 A .72 1.00 .72 .00 / a bowl joined to a stem at the right, under a line
119CB / G M .06 .94 L .87 .94 L .87 .06 M .38 .94 C .37 .73 .27 .58 .08 .50 L .45 .06 A .87 1.00 .87 .00 / an angle like the sign < and a stem at the right, under a line
119CC / G M .73 .06 L .73 .94 L .06 .94 L .06 .77 C .06 .52 .17 .39 .40 .39 C .55 .39 .67 .45 .73 .53 M .09 .92 L .73 .50 A .73 1.00 .73 .00 / the letter pa with a slanting stroke across its bowl
119CD / G M .06 .94 L 1.00 .94 L 1.00 .06 M .34 .94 C .32 .73 .23 .58 .08 .50 L .45 .06 M .74 .94 C .75 .69 .69 .59 .54 .59 C .42 .59 .35 .64 .30 .70 A 1.00 1.00 1.00 .00 / an angle like the sign < with a small bowl at its right, and a stem at the right, under a line
119CE / G M .06 .94 L .49 .94 C .46 .73 .31 .62 .12 .55 C .34 .52 .48 .44 .48 .24 C .48 .46 .58 .56 .72 .56 C .85 .56 .89 .46 .89 .33 L .89 .06 A .45 1.00 .89 .00 / a wavy stroke from a short line that runs into an arch at the right
119CF / G M .06 .94 L .98 .94 L .98 .06 M .62 .27 C .62 .46 .52 .56 .34 .56 C .15 .56 .08 .42 .08 .27 C .08 .13 .15 .05 .25 .05 C .35 .05 .41 .11 .41 .19 C .41 .28 .34 .34 .25 .34 C .19 .34 .14 .32 .10 .27 M .62 .27 C .62 .46 .73 .57 .88 .57 C .92 .57 .96 .56 .98 .55 A .98 1.00 .98 .00 / a ring that runs into two arches, joined to a stem at the right, under a line
119D0 / G M .06 .94 L .98 .94 M .52 .94 L .52 .06 M .06 .54 L .52 .06 L .98 .54 A .52 1.00 .52 .00 / an arrow that points down, under a line
119E1 / G M .58 .82 C .52 .91 .44 .94 .33 .94 C .19 .94 .11 .87 .11 .75 C .11 .54 .59 .56 .59 .27 C .59 .13 .48 .05 .33 .05 C .19 .05 .10 .12 .05 .19 / the sign avagraha: like Latin S
119E2 / G M .18 .53 C .09 .58 .06 .65 .06 .72 C .06 .86 .15 .94 .29 .94 C .44 .94 .52 .86 .52 .72 C .52 .50 .18 .42 .18 .19 C .18 .12 .22 .06 .28 .05 / the sign siddham: like a question mark without its dot, whose top turns in
119E3 / G M .06 .94 L .75 .94 / the line along the top alone
119D1 / G T .2 M .78 .94 L 1.15 .94 L 1.15 .06 A 1.15 1.00 1.15 .00 / the vowel sign aa, after the letter: a stem joined by a line along the top
119D2 / G T 0 .55 M .06 .06 L .06 1.00 C .06 1.27 .23 1.38 .50 1.38 C .65 1.38 .77 1.36 .87 1.32 / the vowel sign i, before the letter: a stem that rises high and bends over the letter to the right
119D3 / G T .36 M .72 .94 C .72 1.08 .68 1.10 .68 1.19 C .68 1.32 .77 1.38 .91 1.38 C 1.08 1.38 1.15 1.28 1.15 1.15 L 1.15 .06 A .92 1.00 1.15 .00 / the vowel sign ii, after the letter: a stem that rises high and bends back over the letter to the left
119DC / G T .2 M .78 .94 L 1.15 .94 L 1.15 .06 M 1.15 .94 L .88 1.41 A 1.15 1.00 1.15 .00 / the vowel sign o, after the letter: the sign aa with a slanting stroke above
119DD / G T .52 M .78 .94 L 1.18 .94 L 1.18 .06 M 1.18 .94 L .92 1.41 M .75 .94 L .49 1.41 A 1.18 1.00 1.18 .00 / the vowel sign au, after the letter: the sign aa with two slanting strokes above
119DE / G O 1.28 .72 .18 .17 / the nasal sign, after the letter: a ring high up
119DF / G O 1.27 .78 .16 .15 O 1.27 .21 .16 .15 / the sign for a final h, after the letter: two rings, one above the other
119E4 / G T 0 .2 M .06 .06 L .06 .94 L .43 .94 / the old vowel sign e, before the letter: a stem joined by a line along the top
""")
MARKS_ = {
    0x119D4: ("bot", "M 0 .18 L 0 -.05 C 0 -.27 -.18 -.35 -.52 -.33", "the vowel u: a stroke that runs down from the stem and bends to the left"),
    0x119D5: ("bot", "M 0 .18 L 0 -.03 C 0 -.22 -.15 -.31 -.5 -.29 M -.07 -.2 C .02 -.27 .04 -.34 .02 -.41 C -.03 -.55 -.22 -.59 -.5 -.57", "the vowel uu: a stroke that runs down from the stem and bends to the left, with a second bow below it"),
    0x119D6: ("bot", "M 0 .18 L 0 -.1 C 0 -.26 .1 -.33 .22 -.33 L .36 -.32", "the vowel vocalic r: a stroke that runs down from the stem and bends to the right"),
    0x119D7: ("bot", "M 0 .18 L 0 -.05 C 0 -.2 .1 -.27 .34 -.25 M .05 -.17 C -.02 -.24 -.03 -.3 -.02 -.36 C .01 -.5 .16 -.54 .36 -.51", "the vowel vocalic rr: a stroke that runs down from the stem and bends to the right, with a second bow below it"),
    0x119DA: ("top", "M 0 -.14 L -.27 .33", "the vowel e: a slanting stroke that rises from the line to the left"),
    0x119DB: ("top", "M 0 -.14 L -.27 .33 M -.42 -.14 L -.69 .33", "the vowel ai: two slanting strokes that rise from the line to the left"),
    0x119E0: ("bot", "M 0 .18 L 0 -.06 C 0 -.17 -.08 -.2 -.22 -.2 C .02 -.2 .06 -.36 .2 -.48", "the sign that takes the vowel away: a stroke that runs down from the stem, with a small angle at the left and a leg to the right"),
}
ABOUT = "Nandinagari letters have a line of their own along the top, most have a stem at the right, and they are as tall as capitals. Vowel signs stand above, below, before or after the letter."
alphabet(globals(), FORMS, words=NOTES, low=0.3, bold=0.68, high=0.98, depth=0.35, marks=MARKS_, pairs=lambda a, b: False, stack=(0x119E0, list(range(0x119AE, 0x119D1)), 0.55))
FEATURES, MARKS, anchors = globals()["FEATURES"], globals()["MARKS"], globals()["anchors"]      # made by alphabet() above
ATTACHED = {"uni119D4", "uni119D5", "uni119D6", "uni119D7", "uni119DA", "uni119DB", "uni119E0"}      # these grow out of the letter
MARKS["uni119C8.reph"] = (None, "top", lambda P: draw(Mark(P), "M 0 -.14 L 0 .14 C 0 .35 .1 .44 .25 .44 C .31 .44 .35 .43 .39 .42", 0.8))      # r before another consonant: a hook that rises from the line
FEATURES += "feature rphf {\n sub uni119C8 uni119E0 by uni119C8.reph;\n} rphf;\n"
MARKS["uni119C8.low"] = (None, "low", lambda P: draw(Mark(P), "M .25 .18 L .25 -.08 L -.27 -.08", 0.8))      # r after another consonant: the stem goes on below and turns to the left
_a = anchors
def anchors(name, P, *a):                                    # small letters below stand under the bowl, left of the stem
    at = _a(name, P, *a); return dict(at, low=(at["low"][0] - 0.25 * P.cap, at["low"][1]))
METRICS = (1410, -780)
for _n, _d in (("uni119DA", "M 0 -.14 L 0 .14 C 0 .35 .1 .44 .25 .44 C .31 .44 .35 .43 .39 .42 M 0 -.14 L -.27 .33"), ("uni119DB", "M 0 -.14 L 0 .14 C 0 .35 .1 .44 .25 .44 C .31 .44 .35 .43 .39 .42 M 0 -.14 L -.27 .33 M -.42 -.14 L -.69 .33")):                      # the hook for r and a vowel sign that rise from the same place
    MARKS[_n + ".reph"] = (None, "top", lambda P, d=_d: draw(Mark(P), d, 0.8)); ATTACHED.add(_n + ".reph")
FEATURES += "feature abvs {\n" + "".join(f" sub {a} {b} by uni{v:04X}.reph;\n" for v in (0x119DA, 0x119DB) for a, b in ((f"uni{v:04X}", "uni119C8.reph"), ("uni119C8.reph", f"uni{v:04X}"))) + "} abvs;\n"
_l = [chr(u) for u in FORMS]
_words = " ".join("".join(_l[(i * a + b) % len(_l)] for a, b in ((1, 0), (7, 3), (5, 1), (3, 2))[:2 + i % 3]) for i in range(len(_l)))
_m = [chr(u) for u in MARKS_]; _c = [chr(u) for u in range(0x119AE, 0x119D1)]; _words += " " + " ".join(l + m for l in _c for m in _m)
QA = dict(
    under=0.13,      # five signs below start inside the stem they grow out of, so that no gap shows
    code="Nand", ocr=None, letters=[c for c in _l if c not in "𑧑𑧒𑧓𑧜𑧝𑧞𑧟𑧤𑧣"], words=_words, ref="𑧂", marks=_m, joined=False,
    trusted=["npm/noto-sans-nandinagari"], pointed=_words, room=(-1300, 1830), hanging=True, bases=[chr(u) for u in range(0x119AE, 0x119D1)], touch="[𑧑𑧓𑧜𑧝𑧤]")
ACCEPTED = {"a sharp corner in bold, drawn like the corners of Arbux Sans's Z, N and M": "𑦥𑦪𑦫𑦲𑧚𑧛", "where two strokes meet": "𑦢𑦣𑦷𑧁𑧗", "small second and joined letters: a corner or a curl where two strokes meet, looked at one by one": "uni119B2.low uni119B7.low uni119C1.low uni119DA.reph uni119DB.reph".split()}      # looked at zoomed in (qa_zoom.py)
