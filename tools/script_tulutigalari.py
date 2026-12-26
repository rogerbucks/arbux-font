"""Arbux Tulu-Tigalari: original drawings for the historic script of coastal Karnataka and northern Kerala, used for Tulu, Kannada and Sanskrit. A preview until specialists approve it.

Letters are round arches and bowls, many with a ring at one end. Drawn with tools/stacked.py. What every character must look like: docs/scripts/tulutigalari.txt.
Where the Unicode code chart and the one published font differ, the drawing follows the code chart.
Forms with no code: .s is a second letter, small below the first, .cf a letter that ends in the loop of the looped virama, .hi the repha moved left, beside the arch of a vowel sign.
"""
import stacked

SCRIPT = dict(tag="tutg", lang="tcy-Tutg", name="Tulu Tigalari")
GALLERY = ("South Asia", "Tulu, Kannada and Sanskrit in older manuscripts", "𑎡𑎻𑎳𑎻")
METRICS = (1500, -1010)
SPACE = 0.80
UNSEEN_OK = True                                           # some rare signs are in no published font: they are listed at the top of the description


class K(stacked.K):
    high = 0.36


# Pieces that several letters share. foot: a left foot up into an arch; rg: a ring at the bottom left of a rising side, tr: at the top left of a falling one;
# loop: from the top of an arch into the loop of the looped virama; tail: from the right side round below to the left
P = {
    "foot": "M .17 .06 C .10 .18 .06 .34 .06 .54", "end": "C 0 .34 -.04 .18 -.11 .06",
    "rg": "M .09 .42 C .15 .53 .25 .57 .35 .57 C .50 .57 .58 .47 .58 .31 C .58 .15 .50 .06 .35 .06 C .16 .06 .06 .24 .06 .50",
    "rs": "M .09 .47 C .15 .57 .23 .61 .32 .61 C .45 .61 .52 .52 .52 .39 C .52 .26 .44 .18 .32 .18 C .16 .18 .06 .33 .06 .56",
    "tr": "M .08 .56 C .18 .44 .48 .46 .48 .71 C .48 .86 .40 .94 .28 .94 C .14 .94 .06 .78 .06 .54",
    "nine": "M .08 .60 C .12 .70 .20 .74 .28 .74 C .39 .74 .45 .67 .45 .56 C .45 .45 .38 .38 .28 .38 C .13 .38 .06 .49 .06 .64 C .06 .83 .17 .94 .37 .94",
    "loop": "C .23 .94 .37 .68 .37 .40 C .37 .18 .29 .06 .15 .06 C .01 .06 -.07 .18 -.07 .40 C -.07 .80 .15 1.12 .49 1.30",
    "cross": "C .02 .74 .14 .94 .34 .94 C .58 .94 .72 .74 .72 .45 C .72 .20 .66 .06 .53 .06 C .40 .06 .34 .20 .34 .45 C .34 .74 .48 .94 .72 .94 C .94 .94 1.08 .78 1.08 .50 C 1.08 .32 1.04 .18 .98 .06",
    "heel": "C .06 .80 .18 .94 .38 .94 C .58 .94 .68 .80 .67 .58 C .66 .38 .60 .22 .54 .06",
    "notch": "L 0 .54 M 0 .58", "m": "C .06 .78 .18 .94 .38 .94 C .62 .94 .78 .80 .78 .58 <notch .78 0>",
    "up": "C 0 .02 .02 .06 0 .06", "tail": "M 0 .42 C .22 .34 .24 -.30 -.46 -.30 C -.70 -.30 -.90 -.28 -1.08 -.20",
    "i": "W .8 M -.64 1.22 C -.56 1.40 -.40 1.48 -.20 1.48 C .10 1.48 .22 1.30 .22 1.00 L .22 .06",
    "ii": "W .7 M -.31 1.47 C -.27 1.31 -.32 1.19 -.45 1.19 C -.55 1.19 -.61 1.25 -.61 1.33 C -.61 1.45 -.48 1.52 -.26 1.52 C .08 1.52 .22 1.34 .22 1.02 L .22 .06",
    "au": "M .06 .60 C .06 .82 .12 .94 .24 .94 C .37 .94 .46 .84 .46 .68 L .46 .56 M .46 .68 C .46 .84 .55 .94 .68 .94 C .82 .94 .89 .82 .89 .64 C .89 .34 .74 .10 .50 -.10",
    "aa": "M .06 .76 C .10 .88 .18 .94 .28 .94 C .40 .94 .46 .86 .46 .74 L .46 .06", "ee": "<nine> C .57 .94 .67 .82 .67 .62 L .67 .06",
    "hook": "M 0 .36 C .12 .46 .22 .52 .32 .52 C .45 .52 .49 .42 .48 .28 C .47 .12 .41 0 .33 -.14",
}

TABLE = stacked.rows("""
11380 / f=2.02 / W .7 M .06 .34 C .06 .72 .14 .94 .32 .94 C .46 .94 .53 .86 .53 .76 C .53 .62 .43 .50 .30 .42 L .78 .42 <11388 .69 0> / the vowel a: a small arch whose end turns into a bar, and an arched m with a ring at each foot
11381 / b=1.6,-.30 f=2.0,-.36 / W .7 <11380> <tail 2.29 0> / the vowel aa: the vowel a with a stroke that sweeps round below to the left
11382 / f=1.63 / <rs> <m> C .78 .80 .92 .94 1.10 .94 C 1.28 .94 1.37 .80 1.37 .60 C 1.37 .38 1.30 .22 1.24 .06 L 2.03 .06 / the vowel i: an m with a ring at its left foot, whose right side turns into a long foot
11383 / f=1.63 / W .8 <11382> <au 2.04 0> / the vowel ii: the vowel i, then a small m on a long tail
11384 / f=.88 / W .7 <nine> C .59 .94 .70 .82 .70 .62 C .70 .38 .62 .22 .56 .06 L 1.30 .06 / the vowel u: a nine whose stem turns into a long foot
11385 / f=1.62,-.30 / W .7 <11384> O 1.63 -.09 .17 .19 / the vowel uu: the vowel u, then a small ring that hangs at the end of its foot
11386 / b=.48,-.24 f=.48,-.24 / W .25 M .11 .62 C .26 .56 .42 .62 .42 .77 C .42 .88 .36 .94 .25 .94 C .13 .94 .06 .85 .06 .74 C .06 .50 .74 .42 .74 .08 C .74 -.10 .64 -.18 .50 -.18 C .36 -.18 .26 -.10 .26 .08 C .26 .42 .94 .50 .94 .74 C .94 .85 .87 .94 .75 .94 C .64 .94 .58 .88 .58 .77 C .58 .62 .74 .56 .89 .62 / the vowel vocalic r: two rings above and one below, drawn in one stroke that crosses itself
11387 / b=.7,-.24 f=.7,-.24 / W .25 <11386> M .88 .55 C 1.22 .44 1.38 .26 1.38 .06 C 1.38 -.10 1.29 -.18 1.16 -.18 C 1.05 -.18 .98 -.11 .98 0 C .98 .15 1.14 .23 1.33 .19 / the vowel vocalic rr: the vowel vocalic r with a fourth ring at the right foot
11388 / f=1.33 / <rg> <m> C .78 .80 .92 .94 1.22 .94 C 1.46 .94 1.56 .78 1.56 .50 <rg 1.62 0 -1 1> / the vowel vocalic l: an m with a ring at each foot
11389 / b=.9,-.30 f=1.3,-.36 / W .9 <11388> <tail 1.53 0> / the vowel vocalic ll: the vowel vocalic l with a stroke that sweeps round below to the left
1138B / f=1.96 / M .17 .16 C .09 .28 .06 .42 .06 .58 C .06 .80 .16 .94 .32 .94 C .50 .94 .56 .82 .56 .62 L .56 .36 C .56 .14 .62 .06 .76 .06 C .92 .06 .98 .16 .98 .36 L .98 .45 <cross .98 0> / the vowel ee: an arch that runs into a small bowl and then into two arches that cross
1138E / f=2.66 / W .75 <ee> <1138B .82 0> / the vowel ai: the sign ee and the vowel ee
11390 / f=1.2,-.20 / W .9 M .09 .46 C .16 .58 .26 .62 .36 .62 C .52 .62 .60 .54 .60 .40 C .60 .26 .52 .18 .38 .18 C .18 .18 .06 .32 .06 .56 C .06 .80 .14 .94 .32 .94 L 1.04 .94 C 1.16 .94 1.22 .88 1.22 .78 C 1.22 .60 1.05 .48 .91 .36 <hook .91 0> / the vowel oo: a ring under a flat roof, whose right end falls to a hook like the letter da
11391 / f=1.2,-.20 / W .7 <11390> <au 1.52 0> / the vowel au: the vowel oo with a small m on a long tail
11392 / f=.67 m=.67 / W .8 M .06 .28 C .06 .72 .28 .94 .55 .94 C .86 .94 1.06 .70 1.06 .35 C 1.06 .17 .99 .06 .86 .06 C .75 .06 .68 .13 .68 .26 M 1.30 .28 C 1.30 .72 1.08 .94 .81 .94 C .50 .94 .30 .70 .30 .35 C .30 .17 .37 .06 .50 .06 C .61 .06 .68 .13 .68 .26 L .68 .38 / ka: two arches that cross, and between them a round bowl with a notch in its foot
11393 / f=1.2 / <rg> C .06 .80 .14 .94 .32 .94 L .82 .94 C .96 .94 1.00 .82 1.00 .64 C 1.00 .40 .93 .22 .86 .06 L 1.48 .06 L 1.48 .94 / kha: a ring under a flat roof, then a foot and a stem
11394 / f=1.10 / M .30 .94 C .15 .90 .06 .72 .06 .48 C .06 .22 .18 .06 .37 .06 C .74 .06 .58 .94 .94 .94 C 1.12 .94 1.22 .76 1.22 .52 C 1.22 .32 1.18 .18 1.10 .06 / ga: a bowl that runs into an arch, like a wave
11395 / f=1.34 / W .9 M .22 .06 C .11 .20 .06 .38 .06 .56 C .06 .82 .18 .94 .32 .94 C .46 .94 .52 .84 .52 .68 L .52 .46 C .52 .18 .66 .06 .92 .06 C 1.20 .06 1.36 .36 1.36 .66 C 1.36 .84 1.28 .94 1.15 .94 C 1.02 .94 .94 .84 .94 .66 C .94 .36 1.10 .06 1.40 .06 C 1.68 .06 1.80 .26 1.80 .54 C 1.80 .70 1.76 .83 1.69 .94 / gha: an arch, a base with a tall loop on it, and a side that rises at the right
11396 / f=1.67,-.12 m=.8,-.14 b=.8,-.14 / W .9 <rg> <m> C .78 .80 .92 .94 1.10 .94 C 1.25 .94 1.34 .86 1.34 .74 C 1.34 .58 1.19 .47 1.05 .36 <hook 1.05 0> / nga: an m with a ring at its left foot, whose right side falls to a hook like the letter da
11397 / f=.7 / M .42 .90 C .46 .66 .36 .46 .21 .46 C .11 .46 .06 .54 .06 .65 C .06 .82 .17 .94 .36 .94 C .56 .94 .68 .80 .68 .60 C .68 .32 .46 .06 .06 .06 L 1.16 .06 L 1.16 .94 / ca: a curve with a ring at its top left, then a long foot and a stem
11398 / f=1.59 / <rg> C .06 .78 .18 .94 .42 .94 C .70 .94 .80 .80 .80 .56 L .80 .34 C .80 .14 .86 .06 .98 .06 C 1.10 .06 1.16 .14 1.16 .34 L 1.16 .56 C 1.16 .80 1.26 .94 1.54 .94 C 1.78 .94 1.90 .78 1.90 .50 <rg 1.96 0 -1 1> / cha: two arches joined by a small bowl, with a ring at each foot
11399 / f=2.03 / W .8 <rg> <m> C .78 .80 .90 .94 1.06 .94 C 1.24 .94 1.32 .80 1.32 .56 L 1.32 .34 C 1.32 .14 1.38 .06 1.50 .06 C 1.62 .06 1.68 .14 1.68 .34 L 1.68 .56 C 1.68 .80 1.78 .94 2.04 .94 C 2.28 .94 2.40 .78 2.40 .50 <rg 2.46 0 -1 1> / ja: an m, a small bowl and an arch, with a ring at each foot
1139A / f=.58 m=.62 / W .8 M .06 .54 C .08 .80 .26 .94 .54 .94 C .84 .94 1.02 .76 1.02 .50 C 1.02 .22 .84 .06 .56 .06 C .36 .06 .26 .16 .26 .32 C .26 .46 .30 .54 .42 .54 C .54 .54 .60 .46 .60 .34 M .60 .42 C .62 .52 .72 .54 .82 .52 C .98 .48 1.06 .36 1.22 .36 C 1.38 .36 1.44 .48 1.44 .66 C 1.44 .78 1.41 .87 1.36 .94 / jha: an arch that curls into a wide ring with a notch in its top, and a stroke that rises at the right
1139B / f=1.77 / <rg> <m> <cross 0.78 0> / nya: an arch with a ring at its foot, and two arches that cross
1139C / f=.62,-.06 m=.40 / M .06 .98 L .06 .50 L .62 .50 L .62 0 / tta: a stem, a bar and a lower stem, like steps
1139D / - / O .50 .50 .44 .44 D .50 .50 1.35 / ttha: a ring with a dot in it
1139E / f=1.30 / M .22 .06 C .11 .20 .06 .36 .06 .56 C .06 .80 .14 .94 .29 .94 C .44 .94 .50 .82 .50 .62 L .50 .42 C .50 .18 .60 .06 .77 .06 C .95 .06 1.06 .18 1.06 .42 L 1.06 .62 M 1.06 .42 C 1.06 .18 1.16 .06 1.34 .06 C 1.52 .06 1.62 .24 1.62 .52 C 1.62 .70 1.57 .84 1.49 .94 / dda: an arch and then a w open at the top
1139F / f=1.40 / M .22 .06 C .11 .20 .06 .36 .06 .56 C .06 .80 .14 .94 .29 .94 C .44 .94 .50 .82 .50 .62 L .50 .42 C .50 .18 .60 .06 .77 .06 C .95 .06 1.06 .18 1.06 .42 L 1.06 .62 M 1.06 .42 C 1.06 .18 1.18 .06 1.40 .06 C 1.72 .06 1.86 .24 1.86 .54 <tr 1.92 0 -1 1> / ddha: the letter dda whose right side ends in a ring at the top
113A0 / f=1.75 / <rg> <m> C .78 .80 .88 .94 1.04 .94 C 1.20 .94 1.30 .80 1.30 .58 <notch 1.30 0> C 1.30 .80 1.40 .94 1.56 .94 C 1.77 .94 1.87 .80 1.87 .54 <end 1.87 0> / nna: three arches with a ring at the left foot
113A1 / f=1.16 / <foot> C .06 .78 .20 .94 .42 .94 C .67 .94 .81 .74 .81 .45 C .81 .20 .75 .06 .62 .06 C .49 .06 .43 .20 .43 .45 C .43 .74 .57 .94 .82 .94 C 1.04 .94 1.18 .78 1.18 .54 <end 1.18 0> / ta: two arches that cross, with a narrow ring between them
113A2 / f=.8 / M .06 .94 L .06 .06 L .76 .06 C 1.08 .06 1.20 .24 1.20 .54 <tr 1.26 0 -1 1> / tha: a stem and a long foot that curls up into a ring at the top right
113A3 / f=.60,-.14 m=.45,-.16 / M .06 .74 C .16 .88 .28 .94 .44 .94 C .59 .94 .66 .87 .66 .76 C .66 .60 .44 .47 .32 .36 <hook .32 0> / da: a curve to the right that turns back, and a hook that falls below the line
113A4 / f=.94 / M .18 .94 C .10 .82 .06 .68 .06 .50 C .06 .22 .18 .06 .36 .06 C .54 .06 .65 .18 .65 .42 L .65 .62 M .65 .42 C .65 .18 .76 .06 .94 .06 C 1.12 .06 1.24 .22 1.24 .50 C 1.24 .68 1.20 .82 1.12 .94 / dha: a round w
113A5 / f=1.02 / <foot> C .06 .80 .16 .94 .32 .94 C .49 .94 .60 .80 .60 .56 L .60 .30 M .60 .56 C .60 .80 .71 .94 .88 .94 C 1.04 .94 1.14 .80 1.14 .54 <end 1.14 0> / na: a round m
113A6 / f=1.0 / <foot> <heel> L 1.48 .06 L 1.48 .94 / pa: an arch, then a long foot and a stem
113A7 / f=1.1 / <foot> <heel> L 1.18 .06 C 1.52 .06 1.66 .24 1.66 .54 <tr 1.72 0 -1 1> / pha: an arch, then a long foot that curls up into a ring at the top right
113A8 / f=1.50 / <rg> <m> C .78 .80 .92 .94 1.10 .94 C 1.28 .94 1.37 .80 1.37 .60 C 1.37 .38 1.30 .22 1.24 .06 L 1.88 .06 L 1.88 .94 / ba: an m with a ring at its left foot, then a long foot and a stem
113A9 / f=1.56 / <foot> <heel> L 1.20 .06 C 1.14 .22 1.08 .38 1.07 .58 C 1.06 .80 1.16 .94 1.36 .94 C 1.56 .94 1.68 .80 1.68 .54 <end 1.68 0> / bha: two arches joined by a flat foot
113AA / f=.7 / M .08 .62 C .08 .82 .18 .94 .36 .94 C .54 .94 .62 .84 .62 .72 C .62 .46 .28 .30 .06 .06 L .88 .06 C .98 .06 1.02 .12 1.02 .22 C 1.02 .46 .84 .64 .62 .72 / ma: a shape like 2 whose foot curves back up to its neck
113AB / f=.36 m=.5 / M .06 .68 C .08 .85 .18 .94 .36 .94 C .58 .94 .70 .74 .70 .50 C .70 .22 .58 .06 .34 .06 C .18 .06 .10 .15 .10 .28 C .10 .43 .22 .52 .40 .52 C .62 .52 .74 .38 .92 .38 C 1.10 .38 1.20 .50 1.20 .68 C 1.20 .79 1.16 .87 1.10 .94 / ya: an arch that curls into a ring at its foot, and a stroke that crosses it and rises at the right
113AC / f=.76 / <foot> C .06 .78 .24 .94 .52 .94 C .84 .94 1.03 .76 1.03 .46 C 1.03 .20 .92 .06 .76 .06 C .63 .06 .55 .15 .55 .29 C .55 .47 .72 .58 1.01 .52 / ra: an arch that curls into a ring at the right foot
113AD / f=.54 / <tr> C .06 .24 .24 .06 .54 .06 C .84 .06 1.01 .26 1.01 .56 C 1.01 .72 .96 .84 .87 .94 / la: a bowl with a ring at its top left
113AE / f=.80 / <foot> C .06 .80 .14 .94 .30 .94 C .46 .94 .53 .82 .53 .62 L .53 .36 C .53 .16 .63 .06 .79 .06 C .97 .06 1.06 .22 1.06 .50 C 1.06 .68 1.02 .82 .93 .94 / va: an arch that runs into a bowl
113AF / f=1.06 / M .30 .94 C .15 .90 .06 .72 .06 .48 C .06 .22 .18 .06 .37 .06 C .74 .06 .58 .94 .98 .94 C 1.22 .94 1.36 .76 1.36 .46 C 1.36 .20 1.25 .06 1.09 .06 C .96 .06 .88 .15 .88 .29 C .88 .47 1.05 .58 1.34 .52 / sha: a bowl that runs into an arch with a ring at its right foot
113B0 / f=1.28,-.16 m=.9,-.20 b=.9,-.20 / W .9 <foot> <heel> L 1.74 .06 L 1.74 .44 L 1.24 .44 C 1.00 .44 .88 .56 .88 .72 C .88 .87 .96 .94 1.08 .94 C 1.21 .94 1.28 .86 1.28 .72 L 1.28 -.18 / ssa: an arch and a long foot that turns up and back into a ring, whose stem falls through the foot
113B1 / f=1.30 / <foot> C .06 .80 .15 .94 .31 .94 C .47 .94 .57 .80 .57 .58 L .57 .06 M .57 .58 C .57 .80 .67 .94 .82 .94 C .99 .94 1.08 .80 1.08 .58 L 1.08 .34 C 1.08 .16 1.16 .06 1.31 .06 C 1.46 .06 1.54 .16 1.54 .34 L 1.54 .96 / sa: an m that runs into a small bowl with a tall right side
113B2 / f=1.62 / <foot> C .06 .80 .18 .94 .36 .94 C .56 .94 .66 .80 .66 .56 L .66 .34 C .66 .14 .74 .06 .88 .06 C 1.02 .06 1.10 .14 1.10 .34 L 1.10 .56 C 1.10 .80 1.20 .94 1.40 .94 C 1.62 .94 1.74 .80 1.74 .54 <end 1.74 0> / ha: two arches joined by a small bowl
113B3 / f=.8,-.12 b=.7,-.12 m=.7,-.12 / W .2 M .38 .92 C .42 .74 .34 .58 .21 .58 C .11 .58 .06 .64 .06 .72 C .06 .86 .20 .94 .40 .94 C .60 .94 .70 .87 .70 .77 C .70 .67 .60 .61 .48 .56 C .64 .60 .82 .56 .82 .43 C .82 .31 .70 .28 .54 .28 C .41 .28 .34 .22 .34 .12 C .34 0 .42 -.06 .56 -.06 L 1.24 -.06 / lla: a curl with a ring at its top left that winds down like an S into a long foot
113B4 / f=1.0 t=.72,.17 / <tr> C .06 .24 .20 .06 .42 .06 C .60 .06 .72 .16 .72 .36 M .72 1.10 L .72 .72 <tr 1.44 0 -1 1> C 1.38 .24 1.24 .06 1.02 .06 C .84 .06 .72 .16 .72 .36 / rra: a round w with a ring at each top end, and a short stem above its middle
113B5 / f=.65 / <tr> C .06 .24 .28 .06 .64 .06 C 1.00 .06 1.22 .24 1.22 .54 <tr 1.28 0 -1 1> / llla: a wide bowl with a ring at each top end
113B7 / - / M .60 .94 L .38 .94 C .17 .94 .10 .84 .10 .74 C .10 .50 .60 .56 .60 .28 C .60 .13 .50 .06 .35 .06 C .20 .06 .10 .12 .06 .24 / the avagraha, for a dropped a: like an S with a flat top
113B8 / - / <aa> / the vowel sign aa: a stem after the letter with a hook to the left at its top
113B9 / l=-.02 / W .8 <i> / the vowel sign i: an arch over the letter that falls to a stem at its right
113BA / l=-.02 / W .7 <ii> / the vowel sign ii: the sign i with a ring at its left end
113BB / k=foot nf=.02,-.40 / O 0 -.15 .18 .20 / the vowel sign u: a small ring under the right foot of the letter
113BC / k=foot nf=.02,-.70 / O .06 -.30 .36 .35 O .02 -.10 .16 .15 / the vowel sign uu: a small ring inside a bigger one, under the right foot of the letter
113BD / k=foot nf=-.2,-.62 / M 0 .06 L 0 -.20 C 0 -.46 -.16 -.56 -.34 -.56 C -.47 -.56 -.54 -.49 -.54 -.40 C -.54 -.25 -.30 -.20 0 -.24 / the vowel sign vocalic r: a stroke that falls from the right foot and curls into a ring at the left
113BE / k=foot nf=-.2,-1.02 / W .9 M 0 .06 L 0 -.10 C 0 -.32 -.16 -.42 -.32 -.42 C -.45 -.42 -.52 -.36 -.52 -.28 C -.52 -.14 -.26 -.08 .02 -.14 C .20 -.20 .26 -.38 .26 -.60 C .26 -.84 .10 -.96 -.08 -.96 C -.21 -.96 -.28 -.89 -.28 -.80 C -.28 -.66 -.06 -.60 .25 -.66 / the vowel sign vocalic rr: the sign vocalic r with a second ring below the first
113BF / k=bot nb=0,-.68 / W .5 <11388 -.52 -.82 .67 .68> / the vowel sign vocalic l: the vowel vocalic l, small below the letter
113C0 / k=bot nb=0,-.90 / W .5 <11389 -.52 -.82 .67 .68> / the vowel sign vocalic ll: the vowel vocalic ll, small below the letter
113C2 / - / W .7 <ee> / the vowel sign ee: before the letter, like the digit nine
113C5 / - / W .7 <ee> <ee .90 0> / the vowel sign ai: two signs ee before the letter
113C7 / - / W .7 <ee> <aa .90 0> / the vowel sign oo: the sign ee before the letter and the sign aa after it
113C8 / - / W .7 <ee> <au .90 0> / the vowel sign au: the sign ee before the letter and the au length mark after it
113C9 / - / <au> / the au length mark: a small m whose right side falls into a long tail
113CA / - / M .06 .72 C .06 .42 .20 .28 .38 .28 C .56 .28 .70 .42 .70 .72 / the candra anunasika, a nasal sign: a cup after the letter
113CC / - / O .26 .50 .20 .21 / the anusvara, a nasal sign: a small ring after the letter
113CD / - / O .24 .78 .18 .16 O .24 .22 .18 .16 / the visarga, for a final h: two small rings after the letter, one over the other
113CE / k=top nt=0,.40 / M -.25 1.40 C -.25 1.22 -.13 1.14 0 1.14 C .13 1.14 .25 1.22 .25 1.40 / the virama, for a letter with no vowel: a small cup above
113CF / l=-.02 / M -.36 .94 L .22 .94 <loop .22 0> / the looped virama: a stroke from the top of the letter that falls into a loop and rises to the right
113D0 / k=bot nb=0,-.50 / M 0 -.14 L 0 -.50 M -.20 -.32 L .20 -.32 / the conjoiner, which joins the next letter: a small plus below, seen only where it can't do so
113D1 / k=top nt=0,.46 / M 0 1.14 L 0 1.46 / the repha, an r before the letter: a short stem above
113D1.hi / k=top nt=0,.46 / M -.46 1.14 L -.46 1.46 / -
113D2 / k=bot nb=0,-.42 / M -.19 -.44 C -.19 -.24 -.11 -.16 0 -.16 C .11 -.16 .19 -.24 .19 -.44 / the gemination mark, for a doubled letter: a small arch below
113D3 / - / M .06 .82 C .16 .91 .27 .94 .38 .94 C .54 .94 .61 .87 .61 .77 C .61 .58 .08 .52 .08 .34 C .08 .28 .11 .23 .17 .16 L .68 -.40 / the pluta, for an extra long vowel: like the top of a 2 that turns back and falls to the right
113D4 / - / M .06 1.10 L .06 -.22 / the danda, the end of a phrase: an upright line
113D5 / - / M .06 1.10 L .06 -.22 M .38 1.10 L .38 -.22 / the double danda, the end of a verse: two upright lines
113D7 / - / W .9 M .09 .52 C .16 .64 .26 .68 .36 .68 C .52 .68 .60 .60 .60 .47 C .60 .34 .52 .26 .38 .26 C .18 .26 .06 .40 .06 .60 C .06 .82 .16 .94 .34 .94 L 1.04 .94 C 1.16 .94 1.22 .88 1.22 .80 C 1.22 .64 1.06 .54 .90 .42 C 1.06 .52 1.36 .54 1.36 .20 C 1.36 -.14 1.06 -.34 .70 -.34 C .30 -.34 .10 -.16 .10 .10 C .10 .22 .13 .32 .19 .37 / the om pushpika, an ornament between verses: a ring under a flat roof, whose right end winds round below and back to the ring
113D8 / - / W .6 M 1.62 .44 C 1.68 -.12 1.40 -.40 .98 -.40 C .36 -.40 .06 .06 .06 .56 C .06 1.12 .40 1.46 .78 1.46 C .98 1.46 1.12 1.37 1.12 1.25 C 1.12 1.15 1.05 1.10 .96 1.10 C .87 1.10 .80 1.15 .80 1.25 C .80 1.37 .94 1.46 1.18 1.46 C 1.68 1.46 1.98 1.08 1.98 .60 C 1.98 .28 1.90 .02 1.80 -.16 <113AF .36 .02 .93 .90> / the shrii pushpika, an ornament between verses: the letter sha inside a big ring with a small loop at its top
113E1 / k=top nt=.02,.36 / M -.32 1.14 L .36 1.40 / the svarita, a Vedic tone mark: a stroke above that rises to the right
113E2 / k=bot nb=0,-.46 / M -.16 -.14 L -.16 -.33 L .16 -.33 L .16 -.54 / the anudatta, a Vedic tone mark: small steps below
11392.cf / f=1.4 m=.67 / W .8 M .06 .28 C .06 .72 .28 .94 .55 .94 C .86 .94 1.06 .70 1.06 .35 C 1.06 .17 .99 .06 .86 .06 C .75 .06 .68 .13 .68 .26 L .68 .38 M .68 .26 C .68 .13 .61 .06 .50 .06 C .37 .06 .30 .17 .30 .35 C .30 .70 .50 .94 .86 .94 L 1.32 .94 <loop 1.32 0> / -
11394.cf / f=1.1 / M .30 .94 C .15 .90 .06 .72 .06 .48 C .06 .22 .18 .06 .37 .06 C .74 .06 .58 .94 .98 .94 <loop .98 0> / -
1139C.cf / f=.77 / W .9 M .06 .98 L .06 .50 L .62 .50 C .84 .50 .96 .42 .96 .28 C .96 .14 .87 .06 .74 .06 C .61 .06 .52 .14 .52 .30 C .52 .66 .74 1.04 1.10 1.24 / -
113A1.cf / f=1.2 / <foot> C .06 .78 .20 .94 .42 .94 C .67 .94 .81 .74 .81 .45 C .81 .20 .75 .06 .62 .06 C .49 .06 .43 .20 .43 .45 C .43 .74 .57 .94 .82 .94 L 1.08 .94 <loop 1.08 0> / -
113A5.cf / f=1.0 / <foot> C .06 .80 .16 .94 .32 .94 C .49 .94 .60 .80 .60 .56 L .60 .30 M .60 .56 C .60 .80 .72 .94 .92 .94 L .98 .94 <loop .98 0> / -
113AB.s / k=right nf=-.25,-.86 nm=-.55,-.86 nb=-.5,-.80 / M -.17 .06 C -.20 -.12 -.36 -.18 -.62 -.18 C -.86 -.18 -.98 -.28 -.98 -.44 C -.98 -.66 -.76 -.76 -.50 -.76 C 0 -.76 .28 -.52 .28 -.10 L .28 .94 / -
113AC.s / k=foot nf=-.35,-.50 nm=-.4,-.38 nb=-.4,-.42 nr=.2,0 / M 0 .06 C -.06 -.24 -.30 -.42 -.62 -.42 C -.80 -.42 -.95 -.38 -1.08 -.28 / -
25CC / - / D .92 .5 .5 D .864 .71 .5 D .71 .864 .5 D .5 .92 .5 D .29 .864 .5 D .136 .71 .5 D .08 .5 .5 D .136 .29 .5 D .29 .136 .5 D .5 .08 .5 D .71 .136 .5 D .864 .29 .5 / the dotted circle that holds a sign with no letter
""")

# Second letters stand below the first at two thirds of its size, as in the code chart's own signs for vocalic l. ya and ra have forms of their own.
CONS = [f"{u:04X}" for u in range(0x11392, 0x113B6)]
WIDE = lambda art: max(float(v) for v in __import__("re").findall(r"[MLC] (?:-?[\d.]+ -?[\d.]+ -?[\d.]+ -?[\d.]+ )?(-?[\d.]+)", art))
SCALE = .66
EDGE = {"11396": 1.53, "11397": 1.16, "1139B": 1.86, "1139D": .94, "113A0": 1.87, "113A2": 1.20, "113A3": .80, "113A7": 1.66, "113A8": 1.99, "113A9": 1.68, "11398": 1.90, "11399": 2.4, "11392": 1.30,
        "113A5": 1.14, "113A6": 1.48, "113B0": 1.74, "113B2": 1.74, "113B4": 1.38, "113B5": 1.22, "1139F": 1.86, "113A1": 1.18}
for _n in CONS:
    if _n + ".s" not in TABLE:
        _w = EDGE.get(_n) or WIDE(TABLE[_n][2]); _f, _, _y = TABLE[_n][1].get("f", str(_w / 2)).partition(","); _dx = -SCALE * (_w + .06) / 2; _low = float(_y or 0) * SCALE - .80
        TABLE[_n + ".s"] = (None, dict(k="mid", nf=f"{_dx + SCALE * float(_f):.3f},{_low:.3f}", nm=f"0,{_low - .04:.3f}", nb=f"0,{_low:.3f}", nr=f"{-_dx + .06:.3f},{_low:.3f}"), f"W .85 <{_n} {_dx:.3f} -.84 {SCALE} .70>", "-")


def seats(name, keys, width):
    """Signs above and second letters are centred on the letter; signs that hang from its last foot name their place as f."""
    x, _, y = keys.get("f", f"{width / 2}").partition(","); c = (width + .06) / 2
    return dict(top=(c, 0), bot=(c, 0), mid=(c, 0), right=(width + .06, 0), foot=(float(x), float(y or 0)))


stacked.fill(globals(), TABLE, seats, K, P)
for _n, (_, _keys, _, _) in TABLE.items():                         # a sign can offer a foot and a right side to the next one as well
    for _k, _c in (("nf", "foot"), ("nr", "right")):
        if _k in _keys:
            globals()["NEXT"][stacked.glyph(_n)][_c] = stacked.point(_keys[_k])
CORRECTIONS = {
    0x11387: dict(loops="middle/top left, middle/top middle/right, bottom middle, bottom/under right"),      # the published font hangs the fourth ring under the third; the Unicode chart, which Arbux follows, has it at the right
    0x11385: dict(parts="1/2"),      # both sources set the ring close to the foot: whether it touches depends on the weight
    0x113D0: dict(parts="1")}      # the chart has a plus alone; the published font adds a curve above it
ABOUT = """Tulu-Tigalari letters stand on the line: round arches and bowls, many with a ring at one end. Vowel signs stand before, after, over or under the letter. A second consonant stands small below the first; r and y sweep round below from its right foot. An r that comes first becomes a short stem above."""

n = stacked.glyph
B = lambda names: "[" + " ".join(n(x) for x in names) + "]"
SECOND = [x + ".s" for x in CONS]
ATTACHED = {n(x) for x in ("113BB", "113BC", "113BD", "113BE", "113AB.s", "113AC.s")}            # signs that run on from the foot of their letter
LOOPED = ("11392", "11394", "1139C", "113A1", "113A5")


def features(met, k):
    above = ["113CE", "113E1"]; below = ["113BB", "113BC", "113BD", "113BE", "113BF", "113C0", "113D2", "113E2"]
    L = ["feature ccmp {", *(f" sub {n(a)} {n(b)} by {n(c)};" for a, b, c in (("11382", "113C9", "11383"), ("11384", "113BB", "11385"), ("1138B", "113C2", "1138E"), ("11390", "113C9", "11391"))), "} ccmp;",
         "feature rphf {", f" sub {n('113AC')} {n('113D0')} by {n('113D1')};", "} rphf;", "feature blwf {", *(f" sub {n('113D0')} {n(x)} by {n(x + '.s')};" for x in CONS), "} blwf;", "feature psts {",
         " lookup HIGH {", f"  lookupflag UseMarkFilteringSet {B(['113D1'])};", f"  sub {n('113D1')}' {B(['113B9', '113BA'])} by {n('113D1.hi')};", " } HIGH;",
         " lookup LOOPED {", *(f"  sub {n(x)} {n('113CF')} by {n(x + '.cf')};" for x in LOOPED), " } LOOPED;", "} psts;"]
    return "\n".join(L) + "\n"


_mark_code = globals()["mark_code"]


def mark_code(at, box, p):
    """Room for the second letter ya, which rises at the right of the first."""
    return _mark_code(at, box, p) + f"feature dist {{ lookup ROOM {{ pos {n('113AB.s')} <0 0 {round(.46 * K(p).q)} 0>; }} ROOM; }} dist;\n"


_t = lambda s: "".join(chr(int(h, 16)) if len(h) > 1 else " " for h in s.split())
_letters = [chr(u) for u in (*range(0x11380, 0x1138A), 0x1138B, 0x1138E, 0x11390, 0x11391, *range(0x11392, 0x113B6))]
# Tulu, Sanskrit and Kannada words, and made-up ones, so that every letter and sign and many joined letters come up
_words = " ".join(_t(w) for w in (
    "113A1 113BB 113B3 113BB", "113A1 113D0 113AC 113B9", "113A9 113B8 113B0 113C2", "11392 113C5", "113B1 113CC 113B1 113D0 11392 113BD 113A1 113CC", "11392 113A5 113D0 113A5 1139E", "113AA 113A9 113B8 113A9 113B8 113AC 113A1",
    "113AF 113D0 113AC 113BA", "11394 113A3 113C2 113AF", "11392 113BD 113B0 113D0 113A0", "113A4 113AC 113D0 113AA", "113B1 113BC 113AC 113D0 113AB", "113B1 113A1 113D0 113AB 113CC", "113AE 113B9 113A3 113D0 113AB 113B8", "11380 11394 113D0 113A5 113B9",
    "1138E 113B1 113B9 113AC 113B9", "11391 113B0 113A4", "11390 1139C 113CF", "11382 1139F 113B8", "11383 113AF", "11384 1139C 113D0 1139C", "11385 113B3", "11386 113B0 113B9", "11381 1139A 113B8", "1138B 11392 113CC", "11393 113AC", "11396", "11395 1139C", "11398 113A5 113D0 113A3 113CD",
    "1139B 113B8 113A5", "1139C 113B8 1139D", "113A2 113B8", "113A6 113C7 113A2 113C2", "113A7 113AD 113CC", "113B2 113C8 113B0 113C2", "113B3 113B8 113B4 113B8 113B5", "11392 113CF", "113AC 113BE", "113A8 113BC 113B2 113B9 113B7", "11397 113D0 11397 113C2", "11399 113AD 113CE", "113AD 113BF", "113AB 113C0",
    "11387 11388 11389", "113D4", "113D5", "113D7", "113D8"))
# Letters that Mallige, the one published font, draws in another style than the Unicode chart. Arbux follows the chart there, so Mallige can't judge them
DIFFERS = {"𑎇": "vocalic rr: the chart has the fourth ring at the right, the published font under the third", "𑎖": "nga: the chart ends in an open hook, the published font in a closed ring",
           "𑎛": "nya: the published font adds a long stroke under the letter", "𑎮": "va: the chart joins an arch to a bowl, the published font has an open ring", "𑎱": "sa: the chart has an m and a tall stem, the published font a curl over a bowl"}
QA = dict(
    differs=DIFFERS,
    code="Tutg", ocr=None, letters=_letters, words=_words, ref="\U000113A6", bases=[chr(int(x, 16)) for x in CONS], trusted=["npm/mallige-unicode"], leading=2.4, joined=False, joins=lambda a, b: b == "u113CF",       # the looped virama is one stroke with its letter
   
    marks=[_t(m) for m in ("113B8", "113B9", "113BA", "113BB", "113BC", "113BD", "113BE", "113C2", "113C7", "113C8", "113CC", "113CD", "113CE", "113CF", "113D0 113AC", "113D0 113AB", "113D0 113A1", "113D0 113AE", "113D0 113AC 113BB", "113D0 11399")], pointed=_words, room=(-1180, 1560))
ACCEPTED = {"a sharp corner in bold, drawn like the corners of Arbux Sans's Z, N and M": "u11380 u11381 u11382 u11383 u11384 u11385 u11393 u113A6 u113A7 u113A8 u113A9 u113AA u113B0 u113D7 u11393.s u113A6.s u113A7.s u113A8.s u113A9.s u113AA.s u113B0.s".split()}      # looked at zoomed in (qa_zoom.py)
