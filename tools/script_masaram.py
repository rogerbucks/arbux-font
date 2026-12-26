"""Arbux Masaram Gondi: original drawings for Gondi, a language of central India, in the script Munshi Mangal Singh Masaram made in 1918. A preview until native readers approve it.

Plain stems, rings and arches with a bar to the right. Drawn with tools/alphabet.py. What every character must look like: docs/scripts/masaram.txt.
"""
from alphabet import alphabet, table
from more_forms import halves

FORMS, NOTES = table("""
11D00 / G M .06 .00 L .06 .65 C .06 .87 .17 .95 .36 .95 C .55 .95 .66 .87 .66 .65 L .66 .05 L 1.28 .05 / an arch with a foot to the right
11D01 / G M .06 .00 L .06 .65 C .06 .87 .17 .95 .36 .95 C .55 .95 .66 .87 .66 .65 L .66 .05 L 1.28 .05 M .66 .50 L 1.28 .50 / an arch with a foot and a second bar to the right
11D02 / G M .49 .65 L .49 .70 C .49 .87 .43 .95 .28 .95 C .13 .95 .06 .87 .06 .70 L .06 .05 L .75 .05 / a stem with a hook to the right at the top and a foot
11D03 / G M .06 .65 L .06 .70 C .06 .87 .12 .95 .28 .95 C .43 .95 .50 .87 .50 .70 L .50 .05 L 1.12 .05 / a stem with a hook to the left at the top and a foot
11D04 / G M .07 1.00 L .07 .73 C .07 .59 .14 .54 .26 .54 C .42 .54 .49 .62 .49 .73 M .49 1.00 L .49 .05 L 1.12 .05 / a stem with a cup at its upper left and a foot
11D05 / G M .06 1.00 L .06 .05 L .75 .05 M .49 1.00 L .49 .73 C .49 .59 .42 .53 .28 .53 C .14 .53 .06 .62 .06 .73 / a stem with a cup at its upper right and a foot
11D06 / G M .06 1.00 L .06 .05 L .75 .05 / like Latin L
11D08 / G M .06 1.00 L .06 .05 L .78 .05 M .43 1.00 L .43 .05 / like Latin L with a second stem
11D09 / G M .06 .00 L .06 .65 C .06 .87 .17 .95 .36 .95 C .55 .95 .66 .87 .66 .65 L .66 .05 L 1.28 .05 M .66 .50 L 1.28 .50 M 1.01 1.00 L 1.01 .50 / the letter aa with a short stem on its second bar
11D0B / G M .06 .00 L .06 .65 C .06 .87 .17 .95 .36 .95 C .55 .95 .66 .87 .66 .65 L .66 .05 L 1.37 .05 M .66 .50 L 1.37 .50 M .92 1.00 L .92 .50 M 1.19 1.00 L 1.19 .50 / the letter aa with two short stems on its second bar
11D0C / G O .39 .50 .33 .45 M .72 .50 L 1.25 .50 / a tall ring with a bar to the right
11D0D / G O .33 .73 .25 .22 O .33 .28 .28 .23 M .46 .50 L 1.09 .50 / like the digit 8 with a bar to the right
11D0E / G M .06 1.00 L .06 .00 M .06 .50 L .62 .50 / a stem with a bar to the right
11D0F / G M .66 .88 C .60 .92 .52 .95 .43 .95 C .18 .95 .06 .76 .06 .50 C .06 .24 .18 .05 .43 .05 C .52 .05 .60 .08 .67 .12 M .06 .50 L 1.09 .50 / like Latin C with a long bar from its middle
11D10 / G M .63 .84 C .55 .92 .48 .95 .37 .95 C .22 .95 .12 .87 .12 .75 C .12 .61 .23 .56 .42 .51 C .58 .46 .67 .39 .67 .26 C .67 .13 .55 .05 .37 .05 C .23 .05 .12 .10 .05 .17 M .42 .51 L 1.28 .51 D .86 .76 1.1 / like Latin S with a bar to the right and a dot above the bar
11D11 / G M .02 .85 C .09 .92 .18 .95 .28 .95 C .52 .95 .65 .76 .65 .50 C .65 .24 .52 .05 .28 .05 C .18 .05 .09 .08 .02 .14 M .65 .50 L 1.17 .50 / like Latin C turned round, with a bar to the right
11D12 / G M .02 .85 C .09 .92 .18 .95 .28 .95 C .52 .95 .65 .76 .65 .50 C .65 .24 .52 .05 .28 .05 C .18 .05 .09 .08 .02 .14 M .18 .50 L 1.17 .50 / like Latin C turned round, with a bar across its middle to the right
11D13 / G O .42 .50 .35 .45 M .42 .95 C .38 .65 .46 .50 .71 .50 L 1.28 .50 / a tall ring with a curved stroke inside that goes on as a bar to the right
11D14 / G M .07 .00 L .07 .70 C .07 .87 .14 .95 .26 .95 C .39 .95 .46 .87 .46 .70 L .46 .56 M .46 .70 C .46 .87 .53 .95 .65 .95 C .78 .95 .85 .87 .85 .70 L .85 .00 M .85 .50 L 1.38 .50 / two arches with a short middle stem, and a bar to the right
11D15 / G M .27 .00 L .27 .88 C .27 .99 .34 1.04 .43 1.04 C .52 1.04 .58 .98 .58 .90 C .58 .81 .52 .76 .42 .76 L .00 .76 M .27 .50 L 1.00 .50 / a stem that ends at the top in a small loop with a bar to the left, and a bar to the right
11D16 / G M .06 1.00 L .06 .38 C .06 .16 .17 .05 .35 .05 C .55 .05 .64 .16 .64 .33 L .64 .50 L 1.13 .50 / like Latin U with a low right side that turns into a bar
11D17 / G M .28 1.00 L .28 .00 M .00 .50 L .83 .50 / a cross whose bar is longer at the right
11D18 / G M .63 .84 C .55 .92 .48 .95 .37 .95 C .22 .95 .12 .87 .12 .75 C .12 .61 .23 .56 .42 .51 C .58 .46 .67 .39 .67 .26 C .67 .13 .55 .05 .37 .05 C .23 .05 .12 .10 .05 .17 M .42 .51 L 1.15 .51 / like Latin S with a bar to the right
11D19 / G M .07 .00 L .07 .64 C .07 .85 .18 .95 .38 .95 C .58 .95 .68 .85 .68 .64 L .68 .00 M .68 .50 L 1.22 .50 D .38 .48 1.1 / an arch with a dot in it and a bar to the right
11D1A / G M .06 .22 L .06 .65 C .06 .85 .17 .95 .35 .95 C .55 .95 .65 .85 .65 .67 L .65 .50 L 1.16 .50 O .24 .22 .18 .17 / an arch with a ring at its left foot, whose short right side turns into a bar
11D1B / G M .07 1.00 L .07 .36 C .07 .15 .17 .05 .36 .05 C .55 .05 .65 .15 .65 .36 L .65 1.00 M .65 .50 L 1.19 .50 / like Latin U with a bar to the right
11D1C / G M .06 1.00 L .69 .00 M .69 1.00 L .06 .00 M .38 .50 L 1.05 .50 / like Latin X with a bar to the right
11D1D / G M .35 .87 C .36 .73 .30 .65 .22 .65 C .12 .65 .06 .71 .06 .78 C .06 .88 .14 .95 .26 .95 C .54 .95 .67 .76 .67 .50 C .67 .24 .54 .05 .26 .05 C .14 .05 .06 .12 .06 .20 C .06 .28 .12 .35 .22 .35 C .31 .35 .37 .27 .37 .13 M .67 .50 L 1.18 .50 / a bow open at the left with a ring at each end, and a bar to the right
11D1E / G M .38 .87 C .38 .73 .32 .65 .24 .65 C .14 .65 .08 .71 .08 .78 C .08 .88 .17 .95 .29 .95 C .55 .95 .68 .76 .68 .52 C .68 .24 .57 .05 .28 .05 C .14 .05 .06 .12 .06 .20 C .06 .29 .14 .35 .25 .35 C .46 .35 .57 .15 .71 -.12 M .68 .50 L 1.19 .50 / a bow open at the left with a ring at each end and a tail below the line, and a bar to the right
11D1F / G M .07 1.00 L .07 .28 C .07 .13 .14 .05 .26 .05 C .39 .05 .46 .13 .46 .28 L .46 .43 M .46 .28 C .46 .13 .53 .05 .65 .05 C .78 .05 .85 .13 .85 .28 L .85 1.00 M .85 .50 L 1.38 .50 / like Latin W with round feet and a short middle stem, and a bar to the right
11D20 / G M .07 1.00 L .07 .00 M .44 1.00 L .44 .00 M .07 .50 L .98 .50 / like Latin H whose bar goes on to the right
11D21 / G M .07 1.00 L .07 .00 M .44 1.00 L .44 .00 M .81 1.00 L .81 .00 M .07 .50 L 1.35 .50 / three stems with a bar through them that goes on to the right
11D22 / G M .07 1.00 L .07 .28 C .07 .13 .17 .05 .35 .05 C .54 .05 .64 .13 .64 .27 C .64 .39 .58 .47 .48 .50 M .07 .50 L 1.09 .50 / like Latin b whose bowl is closed by a long bar to the right
11D23 / G M .22 .66 C .12 .66 .06 .72 .06 .81 C .06 .89 .12 .95 .22 .95 C .32 .95 .38 .88 .38 .77 C .38 .59 .28 .48 .28 .32 C .28 .13 .38 .05 .58 .05 C .77 .05 .85 .15 .85 .30 L .85 .50 L 1.36 .50 M .22 .66 C .31 .66 .37 .70 .38 .79 / a ring that runs down into a bowl, whose right side turns into a bar
11D24 / G M .36 .00 L .36 .88 C .36 .98 .29 1.02 .20 1.02 C .11 1.02 .06 .97 .06 .88 C .06 .79 .12 .74 .23 .74 L .65 .74 M .36 .50 L 1.02 .50 / a stem that ends at the top in a small loop with a bar to the right, and a longer bar below it
11D25 / G M .54 .05 C .25 .16 .06 .35 .06 .61 C .06 .84 .18 .95 .38 .95 C .58 .95 .68 .84 .68 .65 L .68 .50 L 1.18 .50 / a big hook like Latin C that leans back, whose right end turns into a bar
11D26 / G M .35 .95 C .15 .95 .06 .76 .06 .50 C .06 .24 .15 .05 .35 .05 b 0+1 e 0+1 M .50 .95 C .69 .95 .78 .76 .78 .50 C .78 .24 .69 .05 .50 .05 M .78 .50 L 1.29 .50 D .42 .50 1.1 / two halves of a ring with a dot between them, and a bar to the right
11D27 / G M .07 .00 L .07 .64 C .07 .85 .17 .95 .36 .95 C .55 .95 .66 .85 .66 .64 L .66 .00 M .66 .50 L 1.20 .50 / an arch with a bar to the right
11D28 / G O .33 .73 .25 .22 O .33 .28 .28 .23 M .57 .67 C .62 .71 .66 .72 .71 .72 C .86 .72 .92 .62 .92 .49 C .92 .35 .86 .27 .71 .27 L .61 .27 M .92 .50 L 1.42 .50 / like the digit 8 with a third bowl at its right, and a bar to the right
11D29 / G M .07 1.00 L .44 .04 L .78 1.00 M .62 .50 L 1.21 .50 / like Latin V with a bar to the right
11D2A / G O .40 .50 .33 .45 M .07 .50 L 1.25 .50 / a tall ring with a bar across it that goes on to the right
11D2B / G M .60 .82 C .54 .92 .45 .95 .35 .95 C .18 .95 .08 .87 .08 .74 C .08 .60 .17 .52 .40 .52 M .29 .52 C .12 .50 .06 .41 .06 .28 C .06 .13 .17 .05 .37 .05 C .57 .05 .67 .15 .67 .32 L .67 .50 L 1.17 .50 / like the Greek letter epsilon, whose foot comes up at the right and turns into a bar
11D2C / G M .07 1.00 L .07 .28 C .07 .13 .14 .05 .26 .05 C .39 .05 .46 .13 .46 .28 L .46 .40 M .46 .28 C .46 .13 .53 .05 .65 .05 C .78 .05 .85 .13 .85 .28 L .85 .79 C .85 .90 .80 .95 .71 .95 C .60 .95 .55 .87 .55 .75 C .55 .59 .63 .51 .85 .51 L 1.37 .51 / like Latin W with round feet, whose right side ends in a loop, and a bar to the right
11D2D / G M .66 .67 C .62 .87 .52 .95 .37 .95 C .17 .95 .07 .76 .07 .50 C .07 .24 .17 .05 .37 .05 C .54 .05 .62 .18 .64 .39 L .67 .65 C .69 .85 .78 .95 .92 .95 C 1.12 .95 1.22 .76 1.22 .50 C 1.22 .24 1.12 .05 .94 .05 C .78 .05 .68 .16 .63 .32 M 1.22 .50 L 1.75 .50 / two tall rings side by side that share a leaning stroke, and a bar to the right
11D2E / G M .03 .96 L .23 .75 M .23 .00 L .23 .68 C .23 .87 .31 .95 .45 .95 C .62 .95 .71 .87 .71 .67 L .71 .00 M .71 .67 C .71 .87 .80 .95 .94 .95 C 1.11 .95 1.18 .87 1.18 .67 L 1.18 .00 M 1.18 .50 L 1.74 .50 / like Latin m with a slanting start, and a bar to the right
11D2F / G M .03 .96 C .26 .73 .38 .50 .38 .27 C .38 .12 .32 .05 .22 .05 C .12 .05 .07 .13 .07 .27 C .07 .58 .20 .95 .49 .95 C .68 .95 .77 .85 .77 .65 L .77 .00 M .77 .50 L 1.30 .50 / a narrow loop open at the top that runs into an arch, and a bar to the right
11D30 / G M .26 .78 C .20 .72 .10 .73 .10 .81 C .10 .90 .20 .95 .35 .95 C .54 .95 .63 .87 .63 .73 C .63 .59 .54 .52 .38 .52 L .28 .52 M .38 .52 L 1.13 .52 M .38 .52 C .57 .51 .65 .41 .65 .28 C .65 .13 .55 .05 .35 .05 C .15 .05 .06 .15 .07 .39 / like the digit 3 with a curl at the top, and a bar to the right
11D46 / G T .44 M .27 .51 L 1.15 .51 M .66 .51 L .66 .81 C .66 .90 .72 .95 .80 .95 C .88 .95 .94 .90 .94 .81 L .94 .51 / the sign for r before a letter: a small arch that stands on the bar of the letter
11D31 / G T .44 M .40 .50 L .85 .50 M .40 .74 L .85 .74 / the vowel sign aa: a second bar over the bar of the letter
11D32 / G T .44 M .36 .50 L .95 .50 M .59 .50 L .59 .80 C .59 .90 .65 .95 .74 .95 C .84 .95 .88 .89 .88 .80 L .88 .75 / the vowel sign i: a stem on the bar of the letter, with a hook to the right
11D33 / G T .44 M .39 .50 L 1.12 .50 M .62 .75 L .62 .80 C .62 .90 .66 .95 .75 .95 C .85 .95 .89 .89 .89 .80 L .89 .50 / the vowel sign ii: a stem on the bar of the letter, with a hook to the left
11D34 / G T .44 M .35 .50 L 1.11 .50 M .59 1.00 L .59 .86 C .59 .78 .65 .75 .72 .75 C .83 .75 .88 .80 .88 .89 M .88 1.00 L .88 .50 / the vowel sign u: a stem on the bar of the letter, with a cup at its left
11D35 / G T .44 M .35 .50 L 1.02 .50 M .63 1.00 L .63 .50 M .93 1.00 L .93 .88 C .93 .78 .88 .75 .78 .75 C .69 .75 .63 .80 .63 .89 / the vowel sign uu: a stem on the bar of the letter, with a cup at its right
11D36 / G T .44 M .36 .50 L 1.15 .50 M .66 .50 L .66 .25 C .66 .12 .71 .07 .80 .07 C .89 .07 .94 .12 .94 .25 L .94 .50 / the vowel sign vocalic r: a deep cup that hangs from the bar of the letter
11D3A / G T .44 M .37 .50 L .88 .50 M .65 1.00 L .65 .50 / the vowel sign e: a stem on the bar of the letter
11D3C / G T .44 M .37 .50 L 1.12 .50 M .64 1.00 L .64 .50 M .90 1.00 L .90 .50 / the vowel sign ai: two stems on the bar of the letter
11D3D / G T .44 M .38 .50 L .86 .50 M .38 .74 L .86 .74 M .62 1.05 L .62 .74 / the vowel sign o: a second bar over the bar of the letter, with a short stem on it
11D3F / G T .44 M .39 .50 L 1.06 .50 M .39 .74 L 1.06 .74 M .62 1.05 L .62 .74 M .86 1.05 L .86 .74 / the vowel sign au: a second bar over the bar of the letter, with two short stems on it
11D40 / G D .97 .78 1.1 / the nasal sign: a dot after the letter, at the top
11D41 / G D .64 .78 1.1 D .94 .78 1.1 / the sign for a final h: two dots side by side after the letter, at the top
11D43 / G M .55 .92 C .55 .79 .62 .74 .72 .74 C .85 .74 .91 .80 .91 .92 / the sign candra: a small cup after the letter, at the top
11D44 / G T .38 M .55 .31 L .78 .06 / the sign that takes the vowel away: a short slanting stroke under the bar of the letter
11D47 / G T .44 M .36 .50 L .82 .50 M .64 .50 L .64 .00 / the sign for r after a letter: a stem that hangs from the bar of the letter
11D50 / G O .40 .50 .33 .45 / the digit 0: a tall ring
11D51 / G M .07 1.00 L .07 .35 C .07 .14 .17 .05 .35 .05 C .54 .05 .62 .15 .62 .32 / the digit 1: a stem with a round foot that comes up at the right
11D52 / G M .06 1.00 L .06 .35 C .06 .14 .17 .05 .36 .05 C .57 .05 .66 .14 .66 .35 L .66 1.00 / the digit 2: like Latin U
11D53 / G M .07 .00 L .07 .64 C .07 .85 .17 .95 .36 .95 C .57 .95 .66 .85 .66 .64 L .66 .00 / the digit 3: an arch
11D54 / G O .40 .50 .33 .45 M .07 .50 L .73 .50 / the digit 4: a tall ring with a bar across it
11D55 / G M .06 .00 L .06 .95 L .38 .95 C .55 .95 .62 .88 .62 .77 C .62 .65 .54 .57 .38 .57 L .06 .57 M .38 .57 C .57 .57 .66 .49 .66 .37 C .66 .23 .57 .17 .38 .17 L .06 .17 / the digit 5: like Latin B whose stem goes on below
11D56 / G M .07 1.00 L .07 .28 C .07 .13 .14 .05 .26 .05 C .39 .05 .46 .13 .46 .28 L .46 .40 M .46 .28 C .46 .13 .53 .05 .65 .05 C .78 .05 .85 .13 .85 .28 L .85 .79 C .85 .90 .80 .95 .71 .95 C .60 .95 .55 .87 .55 .75 C .55 .59 .63 .51 .85 .51 / the digit 6: like Latin W with round feet, whose right side ends in a loop
11D57 / G M .62 1.00 L .62 .35 C .62 .14 .52 .05 .34 .05 C .15 .05 .06 .15 .06 .34 / the digit 7: like Latin J
11D58 / G M .45 .40 C .23 .51 .07 .62 .07 .75 C .07 .88 .18 .95 .35 .95 C .54 .95 .63 .88 .63 .75 C .63 .58 .42 .37 .17 .00 / the digit 8: a loop with a tail down to the left
11D59 / G M .65 .88 C .58 .92 .51 .95 .42 .95 C .18 .95 .06 .77 .06 .49 C .06 .22 .17 .05 .38 .05 C .57 .05 .67 .14 .67 .28 C .67 .49 .34 .52 .11 .63 / the digit 9: like the digit 6
""")
MARKS_ = {
    0x11D42: ("bot", "D -.1 -.1", "the dot below that changes a letter for borrowed sounds"),
    0x11D45: ("bot", "M -.16 -.2 L .16 -.2 M 0 -.04 L 0 -.36", "the sign that joins two letters: a small cross below, seen only when no letter follows it"),
}
ABOUT = "Masaram Gondi letters are as tall as capitals. Most have a bar to the right from their middle, and the vowel signs stand on that bar."
alphabet(globals(), FORMS, words=NOTES, bold=0.8, high=0.95, depth=0.35, marks=MARKS_, pairs=lambda a, b: False)
halves(globals(), 0x11D45, """
11D0C / G O .39 .50 .33 .45 / without its bar to the right
11D0D / G O .33 .73 .25 .22 O .33 .28 .28 .23 / without its bar to the right
11D0E / G M .06 1.00 L .06 .00 / without its bar to the right
11D0F / G M .66 .88 C .60 .92 .52 .95 .43 .95 C .18 .95 .06 .76 .06 .50 C .06 .24 .18 .05 .43 .05 C .52 .05 .60 .08 .67 .12 / without its bar to the right
11D10 / G M .63 .84 C .55 .92 .48 .95 .37 .95 C .22 .95 .12 .87 .12 .75 C .12 .61 .23 .56 .42 .51 C .58 .46 .67 .39 .67 .26 C .67 .13 .55 .05 .37 .05 C .23 .05 .12 .10 .05 .17 D .86 .76 1.1 / without its bar to the right
11D11 / G M .02 .85 C .09 .92 .18 .95 .28 .95 C .52 .95 .65 .76 .65 .50 C .65 .24 .52 .05 .28 .05 C .18 .05 .09 .08 .02 .14 / without its bar to the right
11D12 / G M .02 .85 C .09 .92 .18 .95 .28 .95 C .52 .95 .65 .76 .65 .50 C .65 .24 .52 .05 .28 .05 C .18 .05 .09 .08 .02 .14 M .18 .50 L .65 .50 / without its bar to the right
11D13 / G O .42 .50 .35 .45 M .42 .95 C .38 .65 .46 .50 .71 .50 / without its bar to the right
11D14 / G M .07 .00 L .07 .70 C .07 .87 .14 .95 .26 .95 C .39 .95 .46 .87 .46 .70 L .46 .56 M .46 .70 C .46 .87 .53 .95 .65 .95 C .78 .95 .85 .87 .85 .70 L .85 .00 / without its bar to the right
11D15 / G M .27 .00 L .27 .88 C .27 .99 .34 1.04 .43 1.04 C .52 1.04 .58 .98 .58 .90 C .58 .81 .52 .76 .42 .76 L .00 .76 / without its bar to the right
11D16 / G M .06 1.00 L .06 .38 C .06 .16 .17 .05 .35 .05 C .55 .05 .64 .16 .64 .33 L .64 .50 / without its bar to the right
11D17 / G M .28 1.00 L .28 .00 M .00 .50 L .28 .50 / without its bar to the right
11D18 / G M .63 .84 C .55 .92 .48 .95 .37 .95 C .22 .95 .12 .87 .12 .75 C .12 .61 .23 .56 .42 .51 C .58 .46 .67 .39 .67 .26 C .67 .13 .55 .05 .37 .05 C .23 .05 .12 .10 .05 .17 / without its bar to the right
11D19 / G M .07 .00 L .07 .64 C .07 .85 .18 .95 .38 .95 C .58 .95 .68 .85 .68 .64 L .68 .00 D .38 .48 1.1 / without its bar to the right
11D1A / G M .06 .22 L .06 .65 C .06 .85 .17 .95 .35 .95 C .55 .95 .65 .85 .65 .67 L .65 .50 O .24 .22 .18 .17 / without its bar to the right
11D1B / G M .07 1.00 L .07 .36 C .07 .15 .17 .05 .36 .05 C .55 .05 .65 .15 .65 .36 L .65 1.00 / without its bar to the right
11D1C / G M .06 1.00 L .69 .00 M .69 1.00 L .06 .00 / without its bar to the right
11D1D / G M .35 .87 C .36 .73 .30 .65 .22 .65 C .12 .65 .06 .71 .06 .78 C .06 .88 .14 .95 .26 .95 C .54 .95 .67 .76 .67 .50 C .67 .24 .54 .05 .26 .05 C .14 .05 .06 .12 .06 .20 C .06 .28 .12 .35 .22 .35 C .31 .35 .37 .27 .37 .13 / without its bar to the right
11D1E / G M .38 .87 C .38 .73 .32 .65 .24 .65 C .14 .65 .08 .71 .08 .78 C .08 .88 .17 .95 .29 .95 C .55 .95 .68 .76 .68 .52 C .68 .24 .57 .05 .28 .05 C .14 .05 .06 .12 .06 .20 C .06 .29 .14 .35 .25 .35 C .46 .35 .57 .15 .71 -.12 / without its bar to the right
11D1F / G M .07 1.00 L .07 .28 C .07 .13 .14 .05 .26 .05 C .39 .05 .46 .13 .46 .28 L .46 .43 M .46 .28 C .46 .13 .53 .05 .65 .05 C .78 .05 .85 .13 .85 .28 L .85 1.00 / without its bar to the right
11D20 / G M .07 1.00 L .07 .00 M .44 1.00 L .44 .00 M .07 .50 L .44 .50 / without its bar to the right
11D21 / G M .07 1.00 L .07 .00 M .44 1.00 L .44 .00 M .81 1.00 L .81 .00 M .07 .50 L .81 .50 / without its bar to the right
11D22 / G M .07 1.00 L .07 .28 C .07 .13 .17 .05 .35 .05 C .54 .05 .64 .13 .64 .27 C .64 .39 .58 .47 .48 .50 M .07 .50 L .64 .50 / without its bar to the right
11D23 / G M .22 .66 C .12 .66 .06 .72 .06 .81 C .06 .89 .12 .95 .22 .95 C .32 .95 .38 .88 .38 .77 C .38 .59 .28 .48 .28 .32 C .28 .13 .38 .05 .58 .05 C .77 .05 .85 .15 .85 .30 L .85 .50 M .22 .66 C .31 .66 .37 .70 .38 .79 / without its bar to the right
11D24 / G M .36 .00 L .36 .88 C .36 .98 .29 1.02 .20 1.02 C .11 1.02 .06 .97 .06 .88 C .06 .79 .12 .74 .23 .74 L .65 .74 / without its bar to the right
11D25 / G M .54 .05 C .25 .16 .06 .35 .06 .61 C .06 .84 .18 .95 .38 .95 C .58 .95 .68 .84 .68 .65 L .68 .50 / without its bar to the right
11D26 / G M .35 .95 C .15 .95 .06 .76 .06 .50 C .06 .24 .15 .05 .35 .05 b 0+1 e 0+1 M .50 .95 C .69 .95 .78 .76 .78 .50 C .78 .24 .69 .05 .50 .05 D .42 .50 1.1 / without its bar to the right
11D27 / G M .07 .00 L .07 .64 C .07 .85 .17 .95 .36 .95 C .55 .95 .66 .85 .66 .64 L .66 .00 / without its bar to the right
11D28 / G O .33 .73 .25 .22 O .33 .28 .28 .23 M .57 .67 C .62 .71 .66 .72 .71 .72 C .86 .72 .92 .62 .92 .49 C .92 .35 .86 .27 .71 .27 L .61 .27 / without its bar to the right
11D29 / G M .07 1.00 L .44 .04 L .78 1.00 / without its bar to the right
11D2A / G O .40 .50 .33 .45 M .07 .50 L .73 .50 / without its bar to the right
11D2B / G M .60 .82 C .54 .92 .45 .95 .35 .95 C .18 .95 .08 .87 .08 .74 C .08 .60 .17 .52 .40 .52 M .29 .52 C .12 .50 .06 .41 .06 .28 C .06 .13 .17 .05 .37 .05 C .57 .05 .67 .15 .67 .32 L .67 .50 / without its bar to the right
11D2C / G M .07 1.00 L .07 .28 C .07 .13 .14 .05 .26 .05 C .39 .05 .46 .13 .46 .28 L .46 .40 M .46 .28 C .46 .13 .53 .05 .65 .05 C .78 .05 .85 .13 .85 .28 L .85 .79 C .85 .90 .80 .95 .71 .95 C .60 .95 .55 .87 .55 .75 C .55 .59 .63 .51 .85 .51 / without its bar to the right
11D2D / G M .66 .67 C .62 .87 .52 .95 .37 .95 C .17 .95 .07 .76 .07 .50 C .07 .24 .17 .05 .37 .05 C .54 .05 .62 .18 .64 .39 L .67 .65 C .69 .85 .78 .95 .92 .95 C 1.12 .95 1.22 .76 1.22 .50 C 1.22 .24 1.12 .05 .94 .05 C .78 .05 .68 .16 .63 .32 / without its bar to the right
11D2E / G M .03 .96 L .23 .75 M .23 .00 L .23 .68 C .23 .87 .31 .95 .45 .95 C .62 .95 .71 .87 .71 .67 L .71 .00 M .71 .67 C .71 .87 .80 .95 .94 .95 C 1.11 .95 1.18 .87 1.18 .67 L 1.18 .00 / without its bar to the right
11D2F / G M .03 .96 C .26 .73 .38 .50 .38 .27 C .38 .12 .32 .05 .22 .05 C .12 .05 .07 .13 .07 .27 C .07 .58 .20 .95 .49 .95 C .68 .95 .77 .85 .77 .65 L .77 .00 / without its bar to the right
11D30 / G M .26 .78 C .20 .72 .10 .73 .10 .81 C .10 .90 .20 .95 .35 .95 C .54 .95 .63 .87 .63 .73 C .63 .59 .54 .52 .38 .52 L .28 .52 M .38 .52 C .57 .51 .65 .41 .65 .28 C .65 .13 .55 .05 .35 .05 C .15 .05 .06 .15 .07 .39 / without its bar to the right
""", bold=0.8, high=0.95, depth=0.35, pairs=lambda a, b: False)
METRICS = (1010, -410)
_l = [chr(u) for u in FORMS]
_words = " ".join("".join(_l[(i * a + b) % len(_l)] for a, b in ((1, 0), (7, 3), (5, 1), (3, 2))[:2 + i % 3]) for i in range(len(_l)))
_m = [chr(u) for u in MARKS_]; _c = [chr(u) for u in range(0x11D0C, 0x11D31)]; _words += " " + " ".join(l + m for l in _c for m in _m) + " " + " ".join(l + chr(v) for l in _c for v in range(0x11D31, 0x11D48) if v in FORMS)
_words += " " + " ".join(a + "\U00011D45" + _c[(i + 7) % len(_c)] for i, a in enumerate(_c))
QA = dict(
    code="Gonm", ocr=None, letters=[c for c in _l if c not in "ꥒᨙᨚ᜕᜴ߺᮂᮡᮦᮧ᮪ᤣᤤᤥᤦᤩᤫᤰᤱᤳᤴᤵᤶᤷᤸꯣꯤꯦꯧ꯬ꫫꫮꫯꫵᰤᰥᰦᰧᰨᰩᰪᰫᰴᰵꨯꨰꨳꨴꩍᯧᯪᯫᯬᯮ᯲᯳ꠣꠤꠧꢀꢁꢴꢵꢷꢸꢹꢺꢻꢼꢽꢾꢿꣀꣁꣂꣃ𑶊𑶋𑶌𑶍𑶎𑶓𑶔𑶖𑵆𑴱𑴲𑴳𑴴𑴵𑴶𑴺𑴼𑴽𑴿𑵀𑵁𑵃𑵄𑵇𑄬𑅅𑅆"], words=_words, ref="𑴌", marks=_m, joined=False,
    trusted=["npm/noto-sans-masaram-gondi", "noto/NotoSansMasaramGondi-Regular.ttf"], pointed=_words, room=(-560, 1330), touch="[𑴱-𑵇]")
ACCEPTED = {"where two strokes meet": "𑴨𑵘", "where two strokes meet in a joined form": ["uni11D28.half"]}      # looked at zoomed in (qa_zoom.py)
