"""Arbux Burmese: original drawings for the Myanmar script, for Burmese, Mon, Karen, Shan and the other languages that use it. A preview until native readers approve it.

Round letters made of open and closed rings. Drawn with tools/stacked.py. What every character must look like: docs/scripts/burmese.txt.
Forms with no code: .alt has a short tail that leaves room below, .s is the small second letter, .tall stands beside the letter instead of under it.
The medial ra is a frame round its letter: .w is wide, .cut leaves room for a sign above, .low runs into the ring of the medial wa.
"""
import re

import stacked

SCRIPT = dict(tag="mym2", lang="my")
GALLERY = ("Asia", "Burmese, Mon, Karen, Shan and others", "မြန်မာ")
METRICS = (1140, -600)
SPACE = 0.80
JOINERS = (0x200B, 0x200C, 0x200D)


class K(stacked.K):
    deep, high = 1.15, 0.24


# Pieces that several letters share
P = {
    "o": "O .5 .5 .44 .44", "o2": "O 1.35 .5 .44 .44",
    "low_open": "E .5 .5 .44 .44 240 -60", "top_open": "E .5 .5 .44 .44 120 420", "left_open": "E .5 .5 .44 .44 155 -153", "right_open": "E .47 .5 .41 .44 27 333", "left_open1": "E .47 .5 .41 .44 153 -153",
    "over2": "E 1.35 .5 .44 .44 158 -112", "under2": "E 1.35 .5 .44 .44 202 474",
    "curl": "M .05 .86 C .14 .97 .36 .97 .36 .79 C .36 .60 .06 .59 .06 .35 C .06 .17 .24 .06 .48 .06 C .76 .06 .93 .24 .93 .52 C .93 .70 .85 .84 .74 .93",
    "curl_low": "M .05 .14 C .14 .03 .36 .03 .36 .21 C .36 .40 .06 .41 .06 .65 C .06 .83 .24 .94 .48 .94 C .76 .94 .93 .76 .93 .48 C .93 .30 .85 .16 .74 .07",
    "lens": "M .108 .30 C .25 .50 .68 .50 .87 .26", "lens_o": "M .12 .28 C .30 .50 .70 .50 .88 .28",
    "leaf": "M .66 .06 L .50 .06 C .20 .06 .06 .24 .06 .50 C .06 .78 .24 .94 .48 .94 C .76 .94 .91 .78 .91 .50", "leaf_in": "M .08 .56 C .42 .56 .65 .36 .65 .08",
    "leaf2": "E 1.35 .5 .44 .44 158 -90 L 1.20 .06 M 1.20 .07 C 1.20 .36 1.44 .55 1.77 .55",
    "three": "M .11 .66 C .10 .84 .24 .94 .48 .94 C .74 .94 .90 .86 .90 .71 C .90 .57 .78 .51 .56 .51 M .56 .51 C .80 .51 .94 .43 .94 .28 C .94 .12 .76 .06 .50 .06 C .26 .06 .12 .14 .07 .33",
    "la": "E .5 .5 .44 .44 -70 -310 C .936 .708 .914 .292 1.067 .163 e 1.35 .5 .44 .44 230 474",
    "e": "E .5 .5 .44 .44 27 327", "e_in": "M .125 .27 C .30 .50 .66 .50 .87 .26",
    "hook": "M -.02 1.58 C -.08 1.71 -.17 1.78 -.29 1.78 C -.46 1.78 -.56 1.65 -.56 1.50 C -.56 1.14 0 1.22 0 .40",
    "asat": "M .22 1.58 C .15 1.69 .07 1.73 -.02 1.73 C -.17 1.73 -.25 1.60 -.25 1.45 C -.25 1.31 -.20 1.20 -.11 1.11",
    "ca_in": "M .19 .82 C .47 .70 .47 .30 .19 .18", "foot": "M 0 .06 L 0 -.80 L -.32 -.80", "ring1": "O 0 0 .155 .155",
    "omega": "E .5 .5 .44 .44 72 322 C .94 .36 .82 .48 .82 .60 C .82 .72 .92 .76 1.06 .76 C 1.20 .76 1.30 .72 1.30 .60 C 1.30 .48 1.18 .36 1.273 .229 e 1.62 .5 .44 .44 218 474",
    "mid_in": "M .07 1 C .05 .78 .10 .66 .30 .60 C .55 .51 .60 .30 .45 .07 M .45 .07 C .32 .20 .28 .40 .28 .56 C .28 .80 .44 .94 .62 .94 C .84 .94 .96 .76 .96 .50 C .96 .32 .90 .16 .78 .06",
    "tail": "M .07 .32 L .07 -.50 C .07 -.72 .16 -.80 .36 -.80", "kinzi": "W .5 M .18 1.69 C .12 1.75 .06 1.78 -.01 1.78 C -.15 1.78 -.23 1.71 -.23 1.61 C -.23 1.50 -.14 1.45 -.03 1.45 M -.03 1.45 C -.15 1.45 -.23 1.39 -.23 1.28 C -.23 1.16 -.14 1.10 -.01 1.10 C .08 1.10 .16 1.13 .20 1.21",
    "dotted_ka": "W .8", "nnl": "E .5 .5 .44 .44 -72 -350 C .945 .43 .82 .36 .82 .22 C .82 .12 .91 .06 1.06 .06 C 1.21 .06 1.30 .12 1.30 .22 C 1.30 .36 1.175 .43 1.187 .576 e 1.62 .5 .44 .44 170 -112 M .80 .815 C .90 .985 1.22 .985 1.32 .815",
    "wa": "O 0 -.44 .28 .27", "tail_ha": "M -.26 -.54 C -.33 -.70 -.54 -.66 -.60 -.42", "aa": "E .47 .5 .41 .44 150 -112", "yarm": "L .24 -.88 L .24 .97",
}

TABLE = stacked.rows("""
1000 / - / <low_open> <over2> / ka: an arch open below, then a round bowl open at the lower left
1001 / - / <left_open> <lens> / kha: a bowl open at the left, closed below by an inner bow
1002 / - / <low_open> / ga: a ring open below
1003 / - / <curl> <under2> / gha: a curl and a deep bowl, then a round bowl open at the upper left
1004 / - / <right_open> / nga: a ring open at the right
1005 / - / <o> <ca_in> / ca: a ring with a bow inside at the left
1006 / - / <left_open> <lens> <o2> / cha: the letter kha, then a ring
1007 / b=.5 / W .8 E .5 .5 .44 .44 -42 -340 C .92 .46 .97 .37 1.08 .37 O .73 .68 .16 .16 / ja: a ring open at the lower right, with a small ring inside at the upper right and a tail to the right
1008 / x=1 / <o> <ca_in> M .72 .13 L .72 -.50 C .72 -.72 .80 -.80 .97 -.80 C 1.14 -.80 1.22 -.72 1.22 -.50 L 1.22 .97 / jha: the letter ca with a deep hook that comes up again as a tall stem at the right
1009 / t=.47 b=.5 / <left_open1> <tail> L 1.30 -.80 C 1.50 -.80 1.60 -.70 1.60 -.48 / nya: a ring open at the left, whose long tail runs under the line to the right
1009.alt / t=.47 b=.84 m=.80 / <left_open1> <tail> / -
1009.in / x=1 t=.47 b=.5 / <left_open1> <tail> L .60 -.80 C .79 -.80 .88 -.72 .88 -.54 / -
1009.r / x=1 t=.47 b=1.46 / <left_open1> <tail> L .60 -.80 C .79 -.80 .88 -.72 .88 -.54 / -
100A / x=1 / E .47 .5 .41 .44 153 -153 E 1.27 .5 .42 .44 206 474 <tail> L 1.30 -.80 C 1.50 -.80 1.60 -.70 1.60 -.48 / nnya: two bowls like the letter sa, with a long tail under the line to the right
100A.alt / b=1.27 m=1.17 / E .47 .5 .41 .44 153 -153 E 1.27 .5 .42 .44 206 474 <tail> / -
100B / x=1 t=.47 b=1.72 / <right_open> M .87 .32 L .87 -.10 C .64 -.23 .34 -.23 .12 -.10 L .12 -.47 C .34 -.57 .62 -.57 .84 -.44 L .84 -.80 L 1.15 -.80 / tta: a ring open at the right, on a stem that zigzags down below the line
100C / x=1 t=.47 b=1.46 / <right_open> M .87 .32 L .87 -.50 C .87 -.72 .78 -.80 .58 -.80 L .36 -.80 C .16 -.80 .07 -.70 .07 -.58 C .07 -.44 .18 -.38 .30 -.38 C .40 -.38 .46 -.42 .51 -.49 / ttha: a ring open at the right, whose tail curls round to the left below the line
100D / x=1 t=.45 b=1.60 / <left_open1> M .07 .32 L .07 -.10 C .30 -.25 .60 -.25 .80 -.10 L .80 -.80 L 1.12 -.80 / dda: a ring open at the left, with a cup below and a stem with a foot
100E / - / <curl> / ddha: a curl and a deep bowl, open at the top
100F / t=1.6 b=1.6 m=1.05 / <nnl> / nna: two bowls with a wave between them
1010 / - / <o> <over2> / ta: a ring, then a round bowl open at the lower left
1011 / - / <o> <o2> / tha: two rings side by side
1012 / - / <three> / da: like the digit 3
1013 / - / <o> <lens_o> / dha: a ring with a bow inside, low down
1014 / b=.94 / W .45 M .77 .86 C .70 .92 .62 .94 .52 .94 C .36 .94 .28 .86 .28 .75 C .28 .52 .84 .60 .84 .29 C .84 .13 .76 .06 .62 .06 L .24 .06 C .12 .06 .06 .13 .06 .24 C .06 .36 .14 .43 .25 .43 C .42 .43 .50 .30 .50 .06 L .50 -.86 / na: like an S whose foot loops at the left and drops as a stem below the line
1014.alt / b=.56 / W .45 M .77 .86 C .70 .92 .62 .94 .52 .94 C .36 .94 .28 .86 .28 .75 C .28 .52 .90 .60 .90 .29 C .90 .13 .82 .06 .66 .06 L .24 .06 C .12 .06 .06 .13 .06 .24 C .06 .36 .14 .42 .27 .42 C .46 .42 .60 .28 .84 .08 / -
1015 / - / <top_open> / pa: a ring open at the top
1016 / - / <top_open> M .73 .92 C .50 .74 .50 .30 .72 .12 / pha: a ring open at the top, with a bow inside at the right
1017 / - / <top_open> M .27 .88 C .26 .67 .36 .60 .50 .60 C .64 .60 .74 .67 .73 .88 / ba: a ring whose open top holds a small cup
1018 / - / <left_open> <over2> / bha: a bowl open at the left, then one open at the lower left
1019 / - / <top_open> <lens_o> / ma: a ring open at the top, with a bow inside, low down
101A / - / <top_open> <under2> / ya: a bowl open at the top, then one open at the upper left
101B / b=.42 m=.40 / <leaf> L .91 -.80 L 1.22 -.80 <leaf_in> / ra: an arch with a leaf inside at the left, on a long stem with a foot below the line
101B.alt / b=.27 m=.40 / <leaf> L .91 -.54 <leaf_in> / -
101C / - / <la> / la: a wave of two bowls, like an S lying down
101D / - / <o> / wa: a ring
101E / - / <left_open> <under2> / sa: a bowl open at the left, then one open at the upper left
101F / - / <top_open> <over2> / ha: a bowl open at the top, then one open at the lower left
1020 / x=1 t=.47 b=1.46 / <right_open> M .87 .32 L .87 -.10 C .64 -.23 .34 -.23 .12 -.10 L .12 -.52 C .12 -.72 .20 -.80 .36 -.80 L .62 -.80 C .80 -.80 .88 -.72 .88 -.50 / lla: a ring open at the right, with a cup below and a second one under it
1021 / t=1.23 b=1.27 m=.90 / W .5 <three> M .84 .77 C .94 .89 1.06 .94 1.22 .94 C 1.50 .94 1.66 .78 1.66 .50 C 1.66 .22 1.50 .06 1.24 .06 L 1.12 .06 M 1.12 .07 C 1.12 .36 1.34 .55 1.64 .55 / the letter a: like the digit 3, then a bowl with a leaf inside
1022 / - / <curl_low> <over2> / the Shan letter a: a curl and an arch, then a bowl open at the lower left
1023 / t=.9 b=.9 / W .7 M .25 .06 C .12 .18 .06 .34 .06 .50 C .06 .78 .24 .94 .48 .94 C .76 .94 .90 .78 .90 .50 L .90 .22 M .90 .50 C .90 .78 1.04 .94 1.30 .94 C 1.56 .94 1.74 .78 1.74 .50 C 1.74 .34 1.68 .18 1.55 .06 M .43 -.79 C .34 -.70 .29 -.60 .29 -.48 C .29 -.26 .42 -.15 .60 -.15 C .80 -.15 .90 -.28 .90 -.48 L .90 -.68 M .90 -.48 C .90 -.28 1.00 -.15 1.22 -.15 C 1.42 -.15 1.54 -.28 1.54 -.48 C 1.54 -.62 1.48 -.72 1.38 -.80 L 1.70 -.80 / the vowel i: two arches, and two smaller arches with a foot below them
1024 / b=1.0 / W .7 <low_open> M .92 .70 C 1.0 .88 1.14 .94 1.30 .94 C 1.60 .94 1.74 .80 1.74 .50 L 1.74 -.46 C 1.74 -.70 1.62 -.80 1.40 -.80 L .30 -.80 C .14 -.80 .07 -.72 .07 -.60 C .07 -.28 .80 -.24 1.22 -.44 <hook 2.10 0> L 2.10 -.86 / the vowel ii: two arches whose tail runs back under the line, and a tall hooked stem
1025 / x=1 t=.46 b=1.34 / <left_open1> <tail> L .62 -.80 C .80 -.80 .87 -.70 .87 -.58 C .87 -.44 .76 -.38 .64 -.38 C .54 -.38 .48 -.42 .43 -.49 / the vowel u: a ring open at the left, whose tail curls up below the line
1026 / x=1 t=.46 b=1.34 / W .75 <left_open1> <tail> L .62 -.80 C .80 -.80 .87 -.70 .87 -.58 C .87 -.44 .76 -.38 .64 -.38 C .54 -.38 .48 -.42 .43 -.49 O .46 1.45 .28 .28 M .21 1.35 C .33 1.49 .59 1.49 .71 1.35 / the vowel uu: the letter u with a ring over it that has a bow inside
1027 / - / W .7 E .5 .5 .44 .44 30 330 M .09 .74 C .28 .61 .62 .61 .89 .72 M .09 .26 C .28 .39 .62 .39 .89 .28 / the vowel e: a ring open at the right with two bows inside
1028 / - / W .7 M .92 -.38 C .92 -.66 .76 -.80 .50 -.80 C .24 -.80 .07 -.66 .07 -.38 L .07 .50 C .07 .80 .24 .94 .50 .94 C .78 .94 .94 .78 .94 .48 C .94 .20 .80 .06 .64 .06 C .52 .06 .46 .12 .46 .20 C .46 .32 .62 .36 .62 .48 C .62 .58 .54 .62 .46 .62 C .38 .62 .34 .58 .32 .50 / the Mon vowel e: a long curl that begins inside its own arch and has a hook below the line
1029 / t=1.70 b=1.70 / <left_open .36 0> <under2 .36 0> M 2.05 1.40 C 2.05 1.62 1.95 1.72 1.75 1.72 L .36 1.72 C .16 1.72 .07 1.62 .07 1.42 L .07 -.50 C .07 -.70 .16 -.80 .36 -.80 L 1.75 -.80 C 1.95 -.80 2.05 -.70 2.05 -.50 L 2.05 .22 / the vowel o: the letter sa in a tall frame that is open at the right
102A / t=2.95 b=2.95 / W .7 <e> <e_in> <left_open 1.52 0> M 3.21 1.40 C 3.21 1.62 3.11 1.72 2.91 1.72 L 1.52 1.72 C 1.32 1.72 1.23 1.62 1.23 1.42 L 1.23 -.50 C 1.23 -.70 1.32 -.80 1.52 -.80 L 2.91 -.80 C 3.11 -.80 3.21 -.70 3.21 -.50 L 3.21 .22 <under2 1.52 0> <aa 3.30 0> <asat 3.80 .08> / the vowel au: the sign e, then the letter sa in a tall frame, then the sign aa with a small open ring above
103F / t=2.2 b=2.2 m=1.33 / <left_open> E 1.35 .5 .44 .44 202 -14 M .94 .61 e 1.35 .5 .44 .44 158 130 <under2 .85 0> M .925 .61 / great sa: two letters sa grown together, three bowls in a row
102B / t=.62 l=.31 r=.83 / M .07 1.42 C .07 1.66 .18 1.78 .34 1.78 C .52 1.78 .62 1.66 .62 1.42 L .62 0 / the vowel sign aa in its tall form: a tall stem after the letter, hooked to the left at its top
102B_103A / t=.62 l=.31 r=.83 / M .07 1.42 C .07 1.66 .18 1.78 .34 1.78 C .52 1.78 .62 1.66 .62 1.42 L .62 0 M .62 1.42 C .62 1.66 .72 1.78 .88 1.78 C 1.02 1.78 1.12 1.70 1.15 1.52 / -
102C / t=.47 b=.47 l=.08 r=1.01 / E .47 .5 .41 .44 150 -112 / the vowel sign aa: a bowl after the letter, open at the left
102D / k=top / O 0 1.44 .27 .27 / the vowel sign i: a ring above the letter
102E / k=top nt=.70 / O 0 1.44 .28 .28 M -.25 1.34 C -.13 1.48 .13 1.48 .25 1.34 / the vowel sign ii: a ring above with a bow inside
102F / k=bot nb=.38 / M 0 -.08 L 0 -.80 L .31 -.80 / the vowel sign u: a stem below with a foot to the right
102F.tall / b=.52,.06 / M .07 1 L .07 -.80 L .40 -.80 / -
1030 / k=bot nb=.52 / M -.20 -.08 L -.20 -.86 M .12 -.08 L .12 -.80 L .42 -.80 / the vowel sign uu: two stems below, the second with a foot to the right
1030.tall / b=.79 / M .07 1 L .07 -.86 M .42 1 L .42 -.80 L .75 -.80 / -
1031 / t=.5 b=.5 / <e> <e_in> / the vowel sign e: before the letter, a ring open at the right, closed below by an inner bow
1032 / k=top nt=.55 / M -.17 1.50 L .17 1.16 / the vowel sign ai: a short stroke above that falls to the right
1033 / k=top / W .5 O 0 1.50 .36 .36 O 0 1.50 .12 .12 / the Mon vowel sign ii: a small ring inside a larger one, above
1034 / k=top / M -.17 1.16 L .17 1.50 / the Mon vowel sign o: a short stroke above that rises to the right
1035 / k=top / E 0 1.44 .28 .28 27 326 M -.25 1.32 C -.12 1.48 .10 1.48 .23 1.30 / the vowel sign e above: a small ring open at the right, closed below by a bow
1036 / k=top nt=.38 / <ring1 0 1.28> / the anusvara: a small ring above
1037 / k=bot / <ring1 0 -.36> / the dot below: a small ring below the letter
1037.r / k=bot / <ring1 .66 -.36> / -
1037.r2 / k=bot / <ring1 .28 -.36> / -
1037.r3 / k=bot / <ring1 .90 -.36> / -
1037.up / k=bot / W .1 <ring1 -.16 -.38 .8 .8> / -
1037.up2 / k=bot / W .1 <ring1 0 -.38 .8 .8> / -
1038 / - / <ring1 .20 .80> <ring1 .20 .20> / the visarga: two small rings after the letter, one over the other
1039 / k=bot / M -.24 -.50 L .24 -.50 M 0 -.26 L 0 -.74 / the sign that puts the next letter below: a small cross, seen only where it can't do so
103A / k=top nt=.68 / <asat> / the asat, the sign that takes the vowel away: a small ring above that is open at the right
103B / l=0 r=.42 t=-.55 b=-.55 / M -.24 .28 L -.24 -.60 L .24 -.80 L .24 .97 / the medial ya: from the letter's right side down, across and up again as a tall stem
103B.wa / l=0 r=.42 / O -.62 -.44 .28 .27 M -.42 -.63 L .24 -.86 L .24 .97 / -
103B.ha / l=0 r=.42 / M -.92 -.46 L -.62 -.68 L -.24 -.10 L -.24 -.60 L .24 -.80 L .24 .97 / -
103B.waha / l=0 r=.42 / O -.62 -.44 .28 .27 M -.42 -.63 L .24 -.86 L .24 .97 <tail_ha -.62 0> / -
103C / l=-.1 r=.24 / M 1.24 1.40 C 1.24 1.62 1.14 1.72 .96 1.72 L .36 1.72 C .16 1.72 .07 1.62 .07 1.42 L .07 -.50 C .07 -.70 .16 -.80 .36 -.80 L .96 -.80 C 1.14 -.80 1.24 -.70 1.24 -.50 L 1.24 .24 / the medial ra: a tall frame round the letter, open at the right
103C.w / l=-.1 r=.24 / M 2.10 1.40 C 2.10 1.62 2.00 1.72 1.82 1.72 L .36 1.72 C .16 1.72 .07 1.62 .07 1.42 L .07 -.50 C .07 -.70 .16 -.80 .36 -.80 L 1.82 -.80 C 2.00 -.80 2.10 -.70 2.10 -.50 L 2.10 .24 / -
103C.cut / l=-.1 r=.24 / M .44 1.72 L .36 1.72 C .16 1.72 .07 1.62 .07 1.42 L .07 -.50 C .07 -.70 .16 -.80 .36 -.80 L .96 -.80 C 1.14 -.80 1.24 -.70 1.24 -.50 L 1.24 .24 / -
103C.w.cut / l=-.1 r=.24 / M 1.24 1.72 L .36 1.72 C .16 1.72 .07 1.62 .07 1.42 L .07 -.50 C .07 -.70 .16 -.80 .36 -.80 L 1.82 -.80 C 2.00 -.80 2.10 -.70 2.10 -.50 L 2.10 .24 / -
103C.low / l=-.1 r=.24 / M 1.24 1.40 C 1.24 1.62 1.14 1.72 .96 1.72 L .36 1.72 C .16 1.72 .07 1.62 .07 1.42 L .07 -.50 C .07 -.70 .16 -.80 .36 -.80 L .86 -.80 / -
103C.w.low / l=-.1 r=.24 / M 2.10 1.40 C 2.10 1.62 2.00 1.72 1.82 1.72 L .36 1.72 C .16 1.72 .07 1.62 .07 1.42 L .07 -.50 C .07 -.70 .16 -.80 .36 -.80 L 1.71 -.80 / -
103C.cut.low / l=-.1 r=.24 / M .44 1.72 L .36 1.72 C .16 1.72 .07 1.62 .07 1.42 L .07 -.50 C .07 -.70 .16 -.80 .36 -.80 L .86 -.80 / -
103C.w.cut.low / l=-.1 r=.24 / M 1.24 1.72 L .36 1.72 C .16 1.72 .07 1.62 .07 1.42 L .07 -.50 C .07 -.70 .16 -.80 .36 -.80 L 1.71 -.80 / -
103D / k=bot nb=.65,-.08 / <wa> / the medial wa: a ring below
103D.ra / k=bot / O 0 -.47 .28 .33 / -
103D.s / k=bot / O 0 -1.02 .19 .13 / -
103E / k=bot nb=.42 / M .05 -.08 L .05 -.80 L -.26 -.80 / the medial ha: a stem below with a foot to the left
103E.in / k=bot / W .0 M .02 -.12 L .02 -.42 L -.18 -.42 / -
103E.lla / k=mid / W .05 M .04 -.37 L .04 -.52 L -.13 -.52 / -
103D_103E / k=bot / <wa> <tail_ha> / -
103D_103E.r / k=bot nb=.95,-.10 / O .34 -.44 .28 .27 <tail_ha .34 0> / -
103D_103E.ra / k=bot / O 0 -.47 .28 .33 M -.25 -.62 C -.34 -.70 -.50 -.62 -.56 -.44 / -
103E_102F / k=bot nb=.56 / M -.16 -.08 L -.16 -.80 L -.44 -.80 M .14 -.08 L .14 -.80 L .44 -.80 / -
103E_1030 / k=bot nb=.72 / M -.30 -.08 L -.30 -.80 L -.58 -.80 M 0 -.08 L 0 -.86 M .30 -.08 L .30 -.80 L .58 -.80 / -
kinzi / k=top / <kinzi> / -
kinzi_102D / k=top / <kinzi -.34 0> O .20 1.44 .27 .27 / -
kinzi_102E / k=top / <kinzi -.34 0> O .20 1.44 .28 .28 M -.05 1.34 C .07 1.48 .33 1.48 .45 1.34 / -
kinzi_1036 / k=top / <kinzi -.22 0> <ring1 .26 1.28> / -
102D_1036 / k=top / O -.10 1.44 .27 .27 <ring1 .44 1.28> / -
1040 / - / <o> / the digit zero: a ring
1041 / - / <left_open1> / the digit one: a ring open at the left
1042 / - / M .94 .97 L .94 -.36 C .94 -.64 .76 -.80 .50 -.80 C .24 -.80 .07 -.64 .07 -.36 / the digit two: a stem that ends in a wide hook below the line
1043 / - / <left_open1> M .09 .30 L .74 -.84 / the digit three: a ring open at the left, with a stroke that falls to the right below the line
1044 / - / <right_open> M .85 .30 L .20 -.84 / the digit four: a ring open at the right, with a stroke that falls to the left below the line
1045 / - / W .8 M .07 .56 C .07 .80 .22 .94 .48 .94 C .76 .94 .92 .78 .92 .50 L .92 -.36 C .92 -.64 .74 -.80 .48 -.80 C .22 -.80 .07 -.64 .07 -.36 O .28 .52 .21 .21 / the digit five: a small ring, an arch and a wide hook below the line
1046 / - / M .92 1.40 C .92 1.64 .74 1.78 .50 1.78 C .22 1.78 .07 1.62 .07 1.34 L .07 .50 C .07 .20 .24 .06 .50 .06 C .78 .06 .96 .20 .96 .42 C .96 .78 .38 .46 .38 .80 C .38 .90 .46 .94 .54 .94 C .62 .94 .68 .91 .73 .85 / the digit six: a tall curve open at the right, whose foot curls up inside
1047 / - / M .24 .08 C .12 .18 .06 .32 .06 .50 C .06 .78 .24 .94 .50 .94 C .76 .94 .94 .78 .94 .54 C .94 .10 .34 -.22 .34 -.52 C .34 -.70 .42 -.80 .56 -.80 C .66 -.80 .74 -.75 .80 -.67 / the digit seven: an arch whose right side swings down to a small hook below the line
1048 / - / <low_open> M .27 .08 C .48 .24 .50 .64 .27 .86 / the digit eight: a ring open below, with a bow inside at the left
1049 / - / M .98 -.36 C .98 -.64 .80 -.80 .52 -.80 C .22 -.80 .07 -.62 .07 -.34 L .07 .50 C .07 .80 .26 .94 .52 .94 C .80 .94 .97 .80 .97 .58 C .97 .18 .38 .62 .38 .26 C .38 .12 .46 .06 .56 .06 C .64 .06 .70 .09 .75 .15 / the digit nine: a tall curve open at the lower right, whose top curls down inside
104A / - / M .07 .97 L .07 0 / the small stop: one upright
104B / - / M .07 .97 L .07 0 M .44 .97 L .44 0 / the full stop: two uprights
104C / - / W .5 <left_open1> M .07 .32 L .07 -.12 C .30 -.27 .62 -.26 .84 -.12 L .84 -.50 C .84 -.72 .76 -.80 .58 -.80 L .32 -.80 C .15 -.80 .07 -.72 .07 -.61 C .07 -.46 .26 -.42 .42 -.54 <asat .5 .05> / the sign for locative: a ring open at the left, a cup and a curl below, and a small open ring above
104D / - / W .7 <leaf> L .91 -.50 <leaf_in> <hook 1.30 0> L 1.30 -.50 C 1.30 -.72 1.20 -.80 1.02 -.80 L .32 -.80 C .15 -.80 .07 -.72 .07 -.58 C .07 -.42 .32 -.34 .50 -.50 / the sign for completed: the letter ra inside a tall hooked stem that curls round below the line
104E / - / <right_open> M .87 .32 L .87 -.86 / the sign for aforementioned: a ring open at the right on a long stem
104F / - / W .6 E .5 .5 .44 .44 33 330 M .09 .74 C .28 .61 .62 .61 .87 .74 M .09 .26 C .28 .39 .62 .39 .89 .28 M .87 .74 C .96 .88 1.04 .94 1.15 .94 C 1.30 .94 1.36 .84 1.36 .66 L 1.36 0 <hook 1.74 0> L 1.74 0 / the sign for genitive: a ring with two bows inside, an arch, and a tall hooked stem
1050 / - / <low_open> D .5 .5 1.2 / sha: a ring open below with a dot in it
1051 / - / <top_open> D .5 .5 1.2 / ssa: a ring open at the top with a dot in it
1052 / - / M .27 .92 C .12 .82 .06 .66 .06 .50 C .06 .20 .24 .06 .50 .06 C .76 .06 .94 .18 .94 .38 C .94 .62 .64 .60 .64 .80 C .64 .98 .86 .98 .96 .86 / vocalic r: a bowl whose right side ends in a curl
1053 / - / M .04 .86 C .14 .98 .36 .98 .36 .80 C .36 .60 .06 .62 .06 .36 C .06 .18 .24 .06 .50 .06 C .76 .06 .94 .18 .94 .36 C .94 .62 .64 .60 .64 .80 C .64 .98 .86 .98 .96 .86 / vocalic rr: a bowl with a curl at each side
1054 / - / E .5 .5 .44 .44 27 333 M .125 .73 C .30 .50 .66 .50 .875 .73 / vocalic l: a ring open at the right, closed above by an inner bow, like a small letter e
1055 / - / W .7 M .89 .71 C .80 .86 .68 .94 .50 .94 C .22 .94 .06 .76 .06 .44 L .06 .30 C .06 .13 .16 .06 .29 .06 C .43 .06 .51 .13 .51 .28 M .51 .28 C .51 .13 .60 .06 .72 .06 C .85 .06 .93 .13 .93 .28 M .11 .70 C .30 .54 .66 .54 .89 .71 / vocalic ll: like the letter e, with a wavy foot
1056 / l=.02 / M .02 .28 C .06 .12 .20 .06 .38 .06 C .64 .06 .80 .18 .80 .38 C .80 .62 .36 .60 .36 .80 C .36 .98 .62 .98 .74 .86 / the vowel sign vocalic r: a cup after the letter whose right side ends in a curl
1057 / - / M .07 .28 C .07 .13 .14 .06 .26 .06 C .38 .06 .47 .13 .47 .28 M .47 .28 C .47 .13 .56 .06 .70 .06 C .85 .06 .93 .18 .93 .38 C .93 .62 .48 .60 .48 .80 C .48 .98 .74 .98 .86 .86 / the vowel sign vocalic rr: the same with a wavy foot
1058 / k=bot / E 0 -.47 .30 .30 27 333 M -.27 -.33 C -.12 -.47 .12 -.47 .27 -.33 / the vowel sign vocalic l: like a small letter e below
1059 / k=bot / W .5 M .27 -.32 C .20 -.21 .12 -.17 0 -.17 C -.20 -.17 -.31 -.28 -.31 -.52 L -.31 -.64 C -.31 -.74 -.25 -.79 -.16 -.79 C -.06 -.79 0 -.74 0 -.64 M 0 -.64 C 0 -.74 .06 -.79 .16 -.79 C .25 -.79 .31 -.74 .31 -.64 M -.28 -.34 C -.12 -.46 .12 -.46 .27 -.32 / the vowel sign vocalic ll: like a small letter e with a wavy foot, below
105A / - / <right_open> M .30 -.34 C .30 -.20 .40 -.14 .53 -.14 C .67 -.14 .74 -.23 .74 -.33 C .74 -.54 .46 -.48 .46 -.67 C .46 -.80 .60 -.80 .76 -.80 / Mon nga: a ring open at the right, with a small hook below
105B / x=1 / W .8 E .5 .5 .44 .44 -42 -340 C .92 .46 .98 .37 1.22 .37 O .73 .68 .16 .16 M .70 .12 L .70 -.50 C .70 -.72 .78 -.80 .96 -.80 C 1.14 -.80 1.22 -.72 1.22 -.50 L 1.22 .97 / Mon jha: the letter ja joined to a deep hook and a tall stem
105C / - / <o> O .5 .5 .13 .13 / Mon bba: a small ring inside a large one
105D / x=1 / W .8 <top_open> <lens_o> M .87 .29 L .87 -.50 C .87 -.72 .78 -.80 .58 -.80 L .30 -.80 C .14 -.80 .07 -.72 .07 -.60 C .07 -.44 .32 -.34 .53 -.46 / Mon bbe: the letter ma with a tail that curls round to the left below the line
105E / k=bot / M 0 -.08 L 0 -.56 C 0 -.72 -.08 -.80 -.22 -.80 C -.35 -.80 -.43 -.74 -.43 -.62 C -.43 -.40 .02 -.34 .36 -.50 / the Mon medial na: a stem below that loops round to the left
105F / k=bot / M 0 -.08 L 0 -.38 L -.14 -.38 C -.32 -.38 -.42 -.46 -.42 -.59 C -.42 -.74 -.28 -.80 -.06 -.80 C .12 -.80 .24 -.76 .36 -.68 / the Mon medial ma: a short stem below that opens into a hook to the right
1060 / k=bot / M .17 -.10 L -.26 -.80 L .36 -.80 / the Mon medial la: a slanting stroke below with a flat foot
1061 / - / M .07 .50 C .07 .80 .24 .94 .50 .94 C .78 .94 .94 .80 .94 .50 L .94 -.86 M .07 .50 C .07 .22 .24 .06 .46 .06 L .60 .06 M .08 .56 C .40 .56 .62 .36 .62 .06 L .62 -.80 L .32 -.80 / Sgaw Karen sha: an arch with a leaf inside, on two long stems
1062 / - / M .02 .94 L .34 .94 L .34 0 / the Sgaw Karen vowel sign eu: a stem after the letter with a bar to the left at its top
1063 / - / <left_open1> M .07 .32 L .07 -.86 / the Sgaw Karen tone hathi: a ring open at the left on a long stem, after the letter
1064 / - / M .02 .94 L .32 .94 L .32 .06 L .64 .06 / the Sgaw Karen tone ke pho: a stem after the letter with a bar left at its top and right at its foot
1065 / - / E .5 .5 .44 .44 153 -153 / Western Pwo Karen tha: a ring open at the left
1066 / - / <top_open> <foot .5 0> / Western Pwo Karen pwa: a ring open at the top, with a stem and a foot to the left below
1067 / - / M .48 .97 L .48 .30 C .48 .14 .40 .06 .27 .06 C .14 .06 .07 .14 .07 .27 C .07 .40 .16 .47 .28 .47 L .48 .47 / the Western Pwo Karen vowel sign eu: like a small letter d after the letter
1068 / - / W .6 M .33 1 L .33 .06 L .02 .06 <ring1 .33 1.38> / the Western Pwo Karen vowel sign ue: a stem after the letter with a foot to the left and a small ring over it
1069 / - / M .07 .84 C .13 .91 .21 .94 .31 .94 C .47 .94 .56 .85 .56 .73 C .56 .50 .06 .50 .06 .24 C .06 .12 .16 .06 .29 .06 C .40 .06 .48 .09 .55 .16 / the tone Western Pwo Karen 1: like a letter S turned round, after the letter
106A / - / M .48 .97 L .48 .30 C .48 .14 .40 .06 .27 .06 C .14 .06 .07 .14 .07 .27 / the tone Western Pwo Karen 2: a stem with a hook to the left at its foot
106B / - / M .07 .73 C .07 .86 .14 .94 .27 .94 C .40 .94 .48 .86 .48 .70 L .48 0 / the tone Western Pwo Karen 3: a stem with a hook to the left at its top
106C / - / M .07 .97 L .07 .30 C .07 .14 .15 .06 .28 .06 C .41 .06 .48 .14 .48 .27 / the tone Western Pwo Karen 4: a stem with a hook to the right at its foot
106D / - / M .55 .84 C .49 .91 .41 .94 .31 .94 C .15 .94 .06 .85 .06 .73 C .06 .50 .56 .50 .56 .24 C .56 .12 .46 .06 .33 .06 C .22 .06 .14 .09 .07 .16 / the tone Western Pwo Karen 5: like a letter S, after the letter
106E / t=1.64 b=1.64 m=1.0 / E .46 .5 .40 .44 240 -62 M .74 .82 C .82 .90 .88 .94 .98 .94 C 1.17 .94 1.27 .76 1.27 .50 C 1.27 .32 1.22 .17 1.12 .08 E 1.66 .5 .42 .44 158 -112 / Eastern Pwo Karen nna: two arches open below, then a bowl open at the lower left
106F / - / <top_open> <over2> <foot 1.35 0> / Eastern Pwo Karen ywa: the letter ha with a stem and a foot to the left below
1070 / - / <curl> <under2> <foot 1.35 0> / Eastern Pwo Karen ghwa: the letter gha with a stem and a foot to the left below
1071 / k=top / <ring1 -.27 1.28> <ring1 .27 1.28> / the Geba Karen vowel sign i: two small rings above
1072 / k=top / E 0 1.44 .27 .29 35 325 / the Kayah vowel sign oe: a small ring above, open at the right
1073 / k=top / M -.42 1.16 L 0 1.55 L .42 1.16 / the Kayah vowel sign u: a roof above
1074 / k=top / M -.42 1.55 L 0 1.16 L .42 1.55 / the Kayah vowel sign ee: a wide V above
1075 / - / <curl_low> / Shan ka: a curl at the lower left and an arch
1076 / - / W .8 M .16 .96 C .03 .87 .05 .66 .21 .66 C .40 .66 .34 .94 .60 .94 C .84 .94 .96 .76 .96 .50 C .96 .20 .78 .06 .50 .06 C .30 .06 .15 .14 .08 .30 M .08 .30 C .25 .47 .68 .47 .88 .24 / Shan kha: a small hook at the upper left, a round right side, and an inner bow below
1077 / - / W .8 <curl_low> M .74 .90 C .52 .74 .52 .26 .72 .11 / Shan ga: a curl at the lower left and an arch, with a bow inside at the right
1078 / - / E .5 .5 .44 .44 -70 -338 <o2> / Shan ca: a bowl open at the lower right, then a ring
1079 / - / W .8 <leaf> <leaf_in> <o2> / Shan za: an arch with a leaf inside, then a ring
107A / t=1.36 b=.45 / E .5 .5 .43 .44 -70 -360 L .93 -.80 L 1.24 -.80 E 1.36 .5 .43 .44 180 474 / Shan nya: a bowl open at the lower right on a long stem with a foot, then a bowl open at the upper left
107B / - / W .8 <o> <leaf2> / Shan da: a ring, then a bowl with a leaf inside
107C / - / W .7 <left_open> E 1.35 .5 .44 .44 27 327 M .08 .30 C .25 .43 .45 .42 .92 .42 C 1.45 .42 1.55 .43 1.74 .27 / Shan na: two bowls closed below by one long inner bow
107D / - / W .8 <curl> <e .87 0> <e_in .87 0> / Shan pha: a curl and a deep bowl, then a ring open at the right with a bow inside
107E / - / W .8 <curl> <e .87 0> <e_in .87 0> <foot 1.37 0> / Shan fa: the letter Shan pha with a stem and a foot to the left below
107F / - / <top_open> M .27 .92 C .50 .74 .50 .30 .28 .12 / Shan ba: a ring open at the top, with a bow inside at the left
1080 / - / <left_open> <lens> <under2> / Shan tha: the letter kha, then a bowl open at the upper left
1081 / - / <low_open> M .55 -.08 L .55 -.80 L .24 -.80 / Shan ha: a ring open below, with a separate stem and foot below it
1082 / k=bot / M -.10 -.14 C -.24 -.26 -.29 -.38 -.29 -.50 C -.29 -.68 -.17 -.80 0 -.80 C .12 -.80 .21 -.75 .28 -.66 / the Shan medial wa: a small ring below, open at the upper right
1083 / - / M .02 .94 L .32 .94 L .32 -.80 L .64 -.80 / the Shan vowel sign aa: a long stem after the letter with a bar left at its top and right at its foot
1084 / - / M .88 .78 C .79 .89 .67 .94 .52 .94 C .27 .94 .13 .86 .13 .72 C .13 .58 .25 .51 .44 .51 M .44 .51 C .20 .51 .07 .42 .07 .28 C .07 .12 .26 .06 .52 .06 C .70 .06 .83 .12 .93 .25 / the Shan vowel sign e: before the letter, like the digit 3 turned round
1085 / k=top / W .5 M .27 1.64 C .21 1.72 .13 1.76 .02 1.76 C -.15 1.76 -.24 1.70 -.24 1.60 C -.24 1.50 -.16 1.45 -.04 1.45 M -.04 1.45 C -.19 1.45 -.28 1.39 -.28 1.29 C -.28 1.17 -.16 1.12 .02 1.12 C .14 1.12 .23 1.16 .30 1.25 / the Shan vowel sign e above: like a small digit 3 turned round, above
1086 / k=top / O 0 1.58 .20 .19 M .18 1.50 L -.03 1.12 / the Shan vowel sign final y: like a small digit 9 above
1087 / - / <ring1 .20 .20> M .35 .16 L .14 -.28 / the Shan tone 2: a small ring after the letter with a tail to the lower left
1088 / - / <ring1 .20 .80> <ring1 .20 .20> M .35 .16 L .14 -.28 / the Shan tone 3: two small rings, the lower one with a tail
1089 / - / <ring1 .20 .20> / the Shan tone 5: a small ring on the line, after the letter
108A / - / <ring1 .20 .80> M .24 .67 L .62 .92 <ring1 .20 .20> M .24 .07 L .62 .32 / the Shan tone 6: two small rings, each with a stroke that rises to the right
108B / - / <ring1 .20 .50> / the Shan council tone 2: a small ring at half height, after the letter
108C / - / <ring1 .20 .50> <ring1 .76 .50> / the Shan council tone 3: two small rings side by side
108D / k=bot / M -.43 -.25 L .43 -.25 / the Shan council emphatic tone: a bar below
108E / - / <o> M .13 .71 C .30 .50 .70 .50 .87 .71 / Rumai Palaung fa: a ring with a bow inside, high up
108F / - / <ring1 .20 .80> <ring1 .20 .20> M .08 .12 L .26 -.28 / the Rumai Palaung tone 5: two small rings, the lower one with a tail to the right
1090 / - / M .07 .07 L .07 .45 C .07 .80 .24 .94 .50 .94 C .76 .94 .93 .80 .93 .45 L .93 .07 M .93 .07 L .93 -.32 C .93 -.66 .76 -.80 .50 -.80 C .24 -.80 .07 -.66 .07 -.32 L .07 .07 / the Shan digit zero: a long narrow ring that reaches below the line
1091 / - / M .04 .64 L .52 .90 L .52 -.76 L .96 -.52 / the Shan digit one: a stem below the line, with a flag at its top left and one at its lower right
1092 / - / M .07 .97 L .07 .44 M .07 .50 C .07 .78 .24 .94 .48 .94 C .76 .94 .92 .78 .92 .54 C .92 .10 .08 -.18 .07 -.66 L .09 -.86 / the Shan digit two: a short stem and an arch whose right side swings down to the lower left
1093 / - / M .80 .98 L .08 -.84 M .47 .13 C .56 .15 .62 .15 .70 .15 C 1.00 .15 1.12 -.05 1.12 -.38 L 1.12 -.86 / the Shan digit three: a long slanting stroke with an arch to the right
1094 / - / M .08 -.84 L .78 .90 L .78 -.76 L 1.22 -.52 / the Shan digit four: a slanting stroke, a long stem and a flag at the lower right
1095 / - / M .90 .97 L .90 -.32 C .90 -.64 .74 -.80 .48 -.80 C .22 -.80 .07 -.64 .07 -.36 C .07 -.04 .26 .12 .56 .12 L 1.20 .12 / the Shan digit five: like a deep letter d with a bar to the right
1096 / - / M 1.20 .06 L .50 .06 C .22 .06 .07 .24 .07 .50 C .07 .78 .24 .94 .48 .94 C .76 .94 .90 .78 .90 .50 L .90 -.86 / the Shan digit six: like a letter q with a bar to the right
1097 / - / M .04 .94 L .82 .94 L .10 -.80 L .88 -.80 / the Shan digit seven: like a tall letter Z
1098 / - / E .5 .5 .43 .42 120 420 O .5 -.36 .43 .44 / the Shan digit eight: a bowl open at the top standing on a ring
1099 / - / O .5 .5 .43 .44 E .5 -.36 .43 .42 240 -60 / the Shan digit nine: a ring standing on an arch that is open below
109A / - / <ring1 .20 .80> / the Khamti tone 1: a small ring high up, after the letter
109B / - / <ring1 .20 1.40> M .35 1.36 L .14 .98 / the Khamti tone 3: a small ring above and after the letter, with a tail to the lower left
109C / - / <ring1 .20 .80> M .24 .93 L .62 .70 <ring1 .20 .20> M .24 .33 L .62 .10 / the Aiton vowel sign a: two small rings, each with a stroke that falls to the right
109D / k=top / M -.30 1.38 C -.30 1.60 -.18 1.72 0 1.72 C .20 1.72 .32 1.60 .32 1.36 L .32 1.08 / the Aiton vowel sign ai: a hook above that comes down at the right
109E / - / M .02 .94 L .32 .94 L .32 -.80 L .64 -.80 <ring1 .24 1.36> / the Shan symbol one: a long stem with a bar left at its top and right at its foot, and a small ring above
109F / - / W .8 M .25 .07 C .12 .18 .06 .34 .06 .50 C .06 .78 .24 .94 .50 .94 C .76 .94 .90 .78 .90 .50 L .90 -.50 M 1.42 -.10 L 1.42 -.48 C 1.42 -.70 1.32 -.80 1.16 -.80 C 1.00 -.80 .90 -.70 .90 -.48 L .90 -.40 <hook 1.42 0> L 1.42 -.20 / the Shan exclamation: an arch whose right side turns under the line and up into a tall hooked stem
AA60 / - / W .8 <low_open> <leaf2> / Khamti ga: an arch open below, then a bowl with a leaf inside
AA61 / - / <curl_low> <o2> / Khamti ca: a curl at the lower left and an arch, then a ring
AA62 / t=.9 b=.9 / M .07 .97 L .07 0 M .11 .08 C .20 .32 .30 .44 .42 .44 C .64 .44 .62 .06 .90 .06 C 1.16 .06 1.28 .28 1.28 .52 C 1.28 .78 1.14 .94 .92 .94 L .74 .94 / Khamti cha: a stem, a small arch at its foot and a bowl open at the upper left
AA63 / - / W .8 <curl_low> M .74 .90 C .52 .74 .52 .26 .72 .11 <o2> / Khamti ja: the letter Shan ga, then a ring
AA64 / - / <top_open> <o2> / Khamti jha: a bowl open at the top, then a ring
AA65 / t=1.36 b=.5 / E .5 .5 .44 .44 68 300 C .84 .20 .92 .30 .92 .42 M .60 -.80 L .92 -.80 L .92 .50 E 1.36 .5 .44 .44 180 -112 / Khamti nya: a bowl open at the right, a long stem with a foot to the left, and a bowl open at the lower left
AA66 / - / <o> D .5 .5 1.2 <over2> / Khamti tta: the letter ta with a dot in its ring
AA67 / - / <o> D .5 .5 1.2 <o2> / Khamti ttha: the letter tha with a dot in its first ring
AA68 / - / W .8 <o> D .5 .5 1.2 <leaf2> / Khamti dda: a ring with a dot in it, then a bowl with a leaf inside
AA69 / - / W .8 <o> D .5 .5 1.2 <o2> M .93 .58 C 1.26 .58 1.52 .36 1.52 .10 / Khamti ddha: a ring with a dot in it, then a ring with a leaf inside
AA6A / - / W .8 <o> <o2> M .93 .58 C 1.26 .58 1.52 .36 1.52 .10 / Khamti dha: a ring, then a ring with a leaf inside
AA6B / - / W .7 <mid_in> / Khamti na: a small stroke at the upper left that crosses an arch and leaves a leaf at its left
AA6C / t=1.62 b=1.72 m=1.06 / <omega> / Khamti sa: a bowl, a small arch and a bowl, both bowls open at the top
AA6D / t=1.30 b=1.30 / M .07 -.40 C .07 -.66 .22 -.80 .42 -.80 C .64 -.80 .76 -.66 .76 -.42 L .76 .74 O .56 .74 .20 .20 M .72 .66 L .89 .69 E 1.28 .5 .44 .44 152 -112 / Khamti ha: a small ring on a stem that hooks to the left below the line, then a bowl open at the lower left
AA6E / - / W .8 M .66 .06 L .50 .06 C .20 .06 .06 .24 .06 .50 C .06 .78 .24 .94 .50 .94 C .62 .94 .71 .91 .783 .837 C .936 .708 .914 .292 1.067 .163 e 1.35 .5 .44 .44 230 474 <leaf_in> / Khamti hha: a wave of two bowls with a leaf inside the first
AA6F / t=.85 b=.85 / M .07 0 L .07 .94 L .46 .42 O .85 .5 .44 .44 / Khamti fa: a stem with a slanting stroke from its top down to a ring
AA70 / - / M .04 1.62 C .30 1.80 .70 1.80 .96 1.62 M .04 1.24 C .30 1.42 .70 1.42 .96 1.24 / the Khamti repetition sign: two bows above, one over the other
AA71 / - / <low_open> M .27 .08 C .48 .24 .50 .64 .27 .86 <over2> / Khamti xa: a ring open below with a bow inside at the left, then a bowl open at the lower left
AA72 / t=1.66 b=1.66 m=1.0 / W .8 M .08 .60 C .32 .58 .42 .40 .42 .08 M .08 .60 C .08 .28 .20 .06 .42 .06 C .64 .06 .70 .18 .67 .34 C .62 .62 .62 .94 .96 .94 C 1.19 .94 1.30 .74 1.30 .50 C 1.30 .32 1.24 .17 1.13 .07 O 1.68 .5 .42 .44 / Khamti za: a small leaf, an arch and a ring
AA73 / t=.9 b=.9 / M .07 0 L .07 .94 L .62 .22 C .72 .10 .80 .06 .92 .06 C 1.18 .06 1.29 .26 1.29 .52 C 1.29 .78 1.14 .94 .92 .94 L .74 .94 / Khamti ra: a stem, a slanting stroke and a bowl open at the upper left
AA74 / - / W .7 M .27 .92 C .12 .82 .06 .66 .06 .50 C .06 .22 .24 .06 .50 .06 C .76 .06 .94 .24 .94 .50 C .94 .70 .87 .84 .74 .93 C .60 .80 .56 .66 .56 .50 L .56 -.58 O .35 -.58 .21 .22 M .56 -.46 C .64 -.70 .78 -.80 .98 -.80 C 1.26 -.80 1.42 -.66 1.42 -.36 L 1.42 0 <hook 1.42 0> L 1.42 -.10 / the Khamti word sign oay: the letter pha with a small ring below, and a tall hooked stem
AA75 / t=.5 b=.5 / W .7 <curl_low> <over2> M 1.33 .06 L 1.33 -.58 O 1.12 -.58 .21 .22 M 1.33 -.46 C 1.41 -.70 1.55 -.80 1.75 -.80 C 2.03 -.80 2.19 -.66 2.19 -.36 L 2.19 0 <hook 2.19 0> L 2.19 -.10 / the Khamti word sign qn: the letter Shan a with a small ring below, and a tall hooked stem
AA76 / t=.5 b=.5 / W .25 E .47 .5 .42 .44 153 0 L .89 -.50 C .89 -.72 .78 -.80 .60 -.80 L .30 -.80 C .14 -.80 .07 -.72 .07 -.59 C .07 -.40 .34 -.32 .52 -.48 M .89 .62 C .92 .84 1.06 .94 1.30 .94 C 1.60 .94 1.75 .76 1.75 .50 C 1.75 .30 1.65 .17 1.47 .10 L 1.47 -.58 O 1.26 -.58 .21 .22 M 1.47 -.46 C 1.55 -.70 1.69 -.80 1.87 -.80 C 2.13 -.80 2.29 -.66 2.29 -.36 L 2.29 0 <hook 2.29 0> L 2.29 -.10 / the Khamti word sign hm: two arches with a curl and a small ring below, and a tall hooked stem
AA77 / - / W .8 E .5 .5 .44 .44 -70 -360 L .94 -.80 L 1.26 -.80 M .62 .94 L 1.40 .94 L 1.40 .06 L 1.70 .06 <asat .64 0> / the Aiton exclamation: an arch on a long stem with a foot, a second stem from its top, and a small open ring above
AA78 / - / W .4 M .04 .86 C .28 .66 .28 .34 .04 .14 M .20 .98 C .36 .74 .70 .74 .86 .98 M .20 .02 C .36 .26 .70 .26 .86 .02 M .88 .04 L .98 .10 C .98 .60 1.00 1.52 1.42 1.52 C 1.52 1.52 1.60 1.49 1.66 1.41 / the Aiton symbol one: three small bows round a middle, and a tall stroke hooked at its top
AA79 / - / E .5 .5 .43 .44 -70 -360 L .93 -.80 L 1.24 -.80 / the Aiton symbol two: an arch open at the lower right, on a long stem with a foot
AA7A / t=1.70 b=1.70 / W .8 M 1.26 1.78 C 1.26 1.54 1.18 1.44 .98 1.44 L .36 1.44 C .16 1.44 .07 1.34 .07 1.14 L .07 -.50 C .07 -.70 .16 -.80 .36 -.80 L .98 -.80 C 1.18 -.80 1.26 -.70 1.26 -.50 L 1.26 .50 e .82 .5 .44 .44 0 290 E 1.70 .5 .44 .44 180 474 / Aiton ra: two bowls, the first inside a tall frame that hooks up at its top right
AA7B / - / <ring1 .20 .20> M .08 .12 L .26 -.28 / the Pa'o Karen tone: a small ring after the letter with a tail to the lower right
AA7C / k=bot / M -.43 -.25 L .43 -.25 / the Tai Laing tone 2: a bar below
AA7D / - / M .02 .50 L .86 .50 / the Tai Laing tone 5: a bar at half height, after the letter
AA7E / - / <left_open> <lens> M .12 -.46 L .40 -.68 L .87 .16 L .87 -.60 L 1.36 -.80 L 1.36 .97 / Shwe Palaung cha: the letter kha, with a zigzag below that comes up as a tall stem
AA7F / - / <left_open> <lens> <o2> M .97 -.46 L 1.25 -.68 L 1.72 .16 L 1.72 -.60 L 2.21 -.80 L 2.21 .97 / Shwe Palaung sha: the letter cha, with a zigzag below that comes up as a tall stem
A9E0 / - / W .3 O .22 .68 .15 .15 M .07 .68 C .10 .84 .26 .94 .48 .94 C .80 .94 .96 .76 .96 .50 C .96 .20 .78 .06 .50 .06 C .30 .06 .15 .13 .08 .27 M .08 .27 C .25 .41 .68 .41 .88 .22 / Shan gha: a small ring at the upper left, a round right side, and an inner bow below
A9E1 / - / W .8 <left_open> M .10 .69 C .28 .51 .66 .51 .86 .74 <under2> / Shan cha: a bowl with a bow inside high up, then a bowl open at the upper left
A9E2 / - / W .8 <left_open> E 1.35 .5 .44 .44 202 450 L 1.23 .94 M 1.23 .93 C 1.23 .62 1.44 .45 1.77 .45 / Shan jha: a bowl open at the left, then a bowl with a leaf inside at the upper right
A9E3 / - / W .35 O .23 .69 .15 .15 M .08 .70 C .10 .84 .26 .94 .48 .94 C .78 .94 .94 .76 .94 .50 C .94 .20 .76 .06 .50 .06 C .30 .06 .15 .13 .08 .27 <e .85 0> M .08 .27 C .25 .40 .45 .40 .92 .40 C 1.45 .40 1.55 .41 1.74 .25 / Shan nna: a small ring at the upper left, then two bowls closed below by one long inner bow
A9E4 / - / E .5 .5 .44 .44 68 330 <e .85 0> <e_in .85 0> / Shan bha: a bowl open at the right, then a ring open at the right with a bow inside
A9E5 / k=top / W .5 M .28 1.62 C .20 1.73 .10 1.77 0 1.77 C -.18 1.77 -.28 1.67 -.28 1.54 C -.28 1.38 -.16 1.27 -.05 1.17 M -.34 1.11 C -.20 1.20 .20 1.20 .34 1.11 / the Shan sign saw: a small open ring above that stands on a low bow
A9E6 / - / M .06 1.28 L .40 1.62 M .28 1.12 L .62 1.46 / the Shan repetition sign: two short slanting strokes above
A9E7 / t=1.36 b=.45 / M .05 .14 C .14 .03 .36 .03 .36 .21 C .36 .40 .06 .41 .06 .65 C .06 .83 .24 .94 .48 .94 C .76 .94 .92 .78 .92 .50 L .92 -.80 L 1.24 -.80 E 1.36 .5 .44 .44 165 -112 / Tai Laing nya: a curl and an arch on a long stem with a foot, then a bowl open at the lower left
A9E8 / t=1.42 b=.5 / E .5 .5 .44 .44 68 345 M .98 -.86 L .98 .50 <e .92 0> <e_in .92 0> / Tai Laing fa: a bowl open at the right, then a long stem that carries a ring with a bow inside
A9E9 / - / <low_open> <over2> D 1.35 .5 1.2 / Tai Laing ga: the letter ka with a dot in its bowl
A9EA / - / <la> D 1.35 .5 1.2 / Tai Laing gha: the letter la with a dot in its second bowl
A9EB / - / E .5 .5 .44 .44 -70 -338 <o2> D 1.35 .5 1.2 / Tai Laing ja: a bowl open at the lower right, then a ring with a dot in it
A9EC / t=1.62 b=1.72 m=1.06 / <omega> D 1.62 .5 1.2 / Tai Laing jha: a bowl, a small arch and a bowl with a dot in it
A9ED / - / <o> D .5 .5 1.2 <over2> D 1.35 .5 1.2 / Tai Laing dda: the letter ta with a dot in each half
A9EE / - / <o> D .5 .5 1.2 <o2> D 1.35 .5 1.2 / Tai Laing ddha: two rings with a dot in each
A9EF / - / W .4 <mid_in> D .73 .56 1 / Tai Laing nna: a small stroke that crosses an arch, with a leaf at the left and a dot at the right
A9F0 / - / M .07 .90 L .07 1.30 C .07 1.64 .24 1.78 .50 1.78 C .76 1.78 .93 1.64 .93 1.30 L .93 .90 M .93 .90 L .93 .54 C .93 .20 .76 .06 .50 .06 C .24 .06 .07 .20 .07 .54 L .07 .90 / the Tai Laing digit zero: a tall narrow ring
A9F1 / - / W .45 O .28 .76 .21 .21 M .07 .76 C .07 1.02 .24 1.18 .50 1.18 C .76 1.18 .92 1.02 .92 .80 C .92 .54 .78 .36 .64 .06 L .96 .06 O .26 1.54 .19 .19 M .07 1.56 C .10 1.70 .28 1.78 .48 1.78 C .78 1.78 .90 1.64 .90 1.42 / the Tai Laing digit one: a small ring with an arch and a foot, and over it a second ring with an arch
A9F2 / - / M .07 1.84 C .10 1.50 .24 1.36 .48 1.36 C .74 1.36 .90 1.50 .94 1.82 M .94 1.84 L .83 .82 C .74 .90 .66 .94 .54 .94 C .26 .94 .10 .76 .10 .50 C .10 .20 .28 .06 .54 .06 C .72 .06 .86 .14 .94 .29 / the Tai Laing digit two: a cup over a ring that is open at the right, joined at the right side
A9F3 / - / M .07 1.42 C .07 1.64 .26 1.78 .50 1.78 C .78 1.78 .95 1.64 .95 1.42 C .95 1.22 .80 1.10 .60 1.10 L .38 1.10 C .16 1.10 .16 .76 .38 .76 L .58 .76 C .80 .76 .95 .64 .95 .43 C .95 .20 .76 .06 .50 .06 C .24 .06 .07 .20 .07 .50 / the Tai Laing digit three: two open rings, one over the other, joined by a small curve at the left
A9F4 / - / M .95 1.42 C .95 1.64 .76 1.78 .52 1.78 C .24 1.78 .07 1.64 .07 1.42 C .07 1.22 .22 1.10 .42 1.10 L .64 1.10 C .86 1.10 .86 .76 .64 .76 L .44 .76 C .22 .76 .07 .64 .07 .43 C .07 .20 .26 .06 .52 .06 C .78 .06 .95 .20 .95 .50 / the Tai Laing digit four: two open rings, one over the other, joined by a small curve at the right
A9F5 / - / M .94 1.38 C .94 1.62 .76 1.78 .50 1.78 C .22 1.78 .07 1.62 .07 1.34 L .07 .50 M .25 .07 C .12 .18 .06 .34 .06 .50 C .06 .78 .24 .94 .50 .94 C .76 .94 .94 .78 .94 .50 C .94 .34 .88 .18 .75 .07 / the Tai Laing digit five: a ring open below, with a tall hook that rises from its left side
A9F6 / - / M .26 1.76 C .13 1.66 .07 1.54 .07 1.37 C .07 1.06 .26 .90 .50 .90 C .76 .90 .94 1.06 .94 1.37 M .74 1.76 C .87 1.66 .94 1.54 .94 1.37 L .94 .50 C .94 .20 .76 .06 .50 .06 C .26 .06 .10 .20 .10 .48 / the Tai Laing digit six: a ring open at the top, with a long hook that falls from its right side
A9F7 / - / W .8 O .28 1.36 .21 .21 M .07 1.36 C .07 1.62 .24 1.78 .48 1.78 C .76 1.78 .88 1.62 .88 1.36 L .88 .06 L 1.20 .06 / the Tai Laing digit seven: a small ring with an arch, whose stem comes down to a foot
A9F8 / - / <o> M .90 1.54 C .82 1.70 .68 1.78 .50 1.78 C .22 1.78 .07 1.60 .07 1.36 C .07 1.14 .16 .98 .30 .86 / the Tai Laing digit eight: a ring with a large open curve on it
A9F9 / - / M .07 .50 C .07 .20 .26 .06 .48 .06 C .78 .06 .84 .30 .92 .56 O 1.35 .5 .44 .44 / the Tai Laing digit nine: a cup whose right side rises into a ring
A9FA / - / <la> D .5 .5 1.2 / Tai Laing lla: the letter la with a dot in its first bowl
A9FB / - / <o> <over2> D 1.35 .5 1.2 / Tai Laing da: the letter ta with a dot in its bowl
A9FC / - / <o> <o2> D 1.35 .5 1.2 / Tai Laing dha: two rings, the second with a dot in it
A9FD / - / <top_open> D .5 .5 1.2 / Tai Laing ba: a ring open at the top with a dot in it
A9FE / - / W .8 E .5 .5 .44 .44 72 332 M .88 1.04 C .74 .76 .78 .48 .985 .32 <o2> D 1.35 .5 1.2 / Tai Laing bha: a bowl, a short curved stroke and a ring with a dot in it
116D0 / - / M .07 .75 L .07 1.10 C .07 1.42 .22 1.54 .46 1.54 C .70 1.54 .85 1.42 .85 1.10 L .85 .75 M .85 .75 L .85 .50 C .85 .18 .70 .06 .46 .06 C .22 .06 .07 .18 .07 .50 L .07 .75 / the Pa'o digit zero: a tall narrow ring
116D1 / - / M .32 .86 C .16 .92 .07 1.02 .07 1.18 C .07 1.42 .22 1.54 .46 1.54 C .72 1.54 .85 1.42 .85 1.14 L .85 0 / the Pa'o digit one: a stem with a large open curl to the left at its top
116D2 / - / M .07 1.60 L .07 0 / the Pa'o digit two: one tall upright
116D3 / - / M .30 1.52 C .15 1.45 .07 1.32 .07 1.16 C .07 .92 .22 .78 .48 .78 C .74 .78 .89 .92 .89 1.16 C .89 1.32 .81 1.45 .66 1.52 M .07 1.16 L .07 0 / the Pa'o digit three: a ring open at the top, with a stem down from its left side
116D4 / - / M .30 1.52 C .15 1.45 .07 1.32 .07 1.16 C .07 .92 .22 .78 .48 .78 C .74 .78 .89 .92 .89 1.16 C .89 1.32 .81 1.45 .66 1.52 M .89 1.16 L .89 0 / the Pa'o digit four: a ring open at the top, with a stem down from its right side
116D5 / - / O .48 .48 .41 .42 M .89 1.60 L .89 .48 / the Pa'o digit five: a ring with a stem up from its right side
116D6 / - / M .07 1.60 L .07 .48 M .28 .10 C .14 .18 .07 .30 .07 .46 C .07 .74 .22 .88 .48 .88 C .74 .88 .89 .74 .89 .46 C .89 .30 .82 .18 .68 .10 / the Pa'o digit six: a ring open below, with a stem up from its left side
116D7 / - / M .02 1.54 L .74 1.54 L .74 0 / the Pa'o digit seven: a stem with a bar to the left at its top
116D8 / - / M .07 1.60 L .07 .06 L .80 .06 / the Pa'o digit eight: a stem with a bar to the right at its foot
116D9 / - / M .07 1.60 L .07 .70 C .18 .82 .30 .88 .46 .88 C .74 .88 .89 .72 .89 .48 C .89 .20 .72 .06 .46 .06 C .28 .06 .16 .11 .06 .22 / the Pa'o digit nine: a short stem at the left whose foot turns into a round bowl
116DA / - / <o> / the Eastern Pwo Karen digit zero: a ring
116DB / - / M .07 .97 L .07 .44 C .07 .18 .22 .06 .47 .06 C .72 .06 .87 .18 .87 .44 L .87 .97 / the Eastern Pwo Karen digit one: a deep cup
116DC / - / W .3 M .32 .62 C .18 .62 .08 .68 .08 .78 C .08 .88 .18 .94 .32 .94 C .50 .94 .58 .86 .58 .72 L .58 .26 C .58 .12 .48 .06 .32 .06 C .16 .06 .07 .12 .07 .25 C .07 .38 .18 .44 .36 .44 C .62 .44 .80 .30 .92 .12 / the Eastern Pwo Karen digit two: a hook at the top and a loop at the foot whose tail runs out to the right
116DD / - / M .02 .94 L .84 .94 L .10 .04 / the Eastern Pwo Karen digit three: a bar and a slanting stroke, like the digit 7
116DE / - / M .74 .98 L .10 .06 L .90 .06 / the Eastern Pwo Karen digit four: a slanting stroke and a bar at its foot, like a digit 7 turned upside down
116DF / - / W .8 M .02 .94 L .84 .94 L .84 .06 L .02 .06 M .02 .50 L .84 .50 / the Eastern Pwo Karen digit five: like the letter E turned round
116E0 / - / W .7 M .92 .94 C .92 .68 .76 .53 .44 .53 L .30 .53 C .15 .53 .07 .60 .07 .74 C .07 .87 .15 .94 .29 .94 C .42 .94 .50 .87 .50 .74 L .50 .06 L .80 .06 / the Eastern Pwo Karen digit six: a loop at the upper left with an arm to the upper right, and a stem with a foot
116E1 / - / W .7 M .20 .94 L .70 .94 M .45 .94 L .45 .28 C .45 .13 .37 .06 .25 .06 C .13 .06 .06 .14 .06 .26 C .06 .40 .16 .46 .28 .46 C .60 .46 .50 .06 .74 .06 C .84 .06 .92 .13 .92 .28 / the Eastern Pwo Karen digit seven: a stem with a bar on top, a loop at the lower left and a hook at the lower right
116E2 / - / M .07 .97 L .07 .02 M .07 .40 C .07 .60 .18 .70 .34 .70 C .54 .70 .62 .60 .62 .42 L .62 .24 C .62 .12 .68 .06 .78 .06 C .88 .06 .94 .12 .94 .22 / the Eastern Pwo Karen digit eight: like the letter h whose foot turns up to the right
116E3 / - / W .7 M .07 .97 L .07 .06 C .30 .08 .42 .20 .56 .30 C .74 .44 .78 .52 .78 .60 C .78 .72 .70 .80 .58 .80 C .46 .80 .38 .72 .38 .60 C .38 .44 .58 .28 .96 .06 / the Eastern Pwo Karen digit nine: a stem whose foot rises to a loop and falls to the right
25CC / t=.5 b=.5 / D .92 .5 .5 D .864 .71 .5 D .71 .864 .5 D .5 .92 .5 D .29 .864 .5 D .136 .71 .5 D .08 .5 .5 D .136 .29 .5 D .29 .136 .5 D .5 .08 .5 D .71 .136 .5 D .864 .29 .5 / the dotted circle that holds a sign with no letter
100F_100D / t=1.6 b=1.1 / <nnl> W .7 E .68 -.49 .33 .31 240 -52 M .90 -.80 L 1.22 -.80 C 1.33 -.60 1.33 -.44 1.20 -.25 L 1.76 -.25 L 1.76 -.10 / -
100B_100C / t=.47 x=1 / W .7 <right_open> M .07 -.06 C .30 -.21 .66 -.21 .87 -.06 L .87 -.50 C .87 -.72 .78 -.80 .58 -.80 L .32 -.80 C .15 -.80 .07 -.72 .07 -.61 C .07 -.45 .30 -.38 .50 -.52 / -
100B_100B / t=.47 x=1 / W .5 <right_open> M .07 -.06 C .30 -.21 .62 -.21 .87 -.06 L .87 -.80 L 1.17 -.80 M .54 -.44 L .38 -.44 C .24 -.44 .18 -.49 .18 -.55 C .18 -.62 .24 -.64 .40 -.64 L .40 -.80 L .60 -.80 / -
100D_100D / t=.45 x=1 / W .5 <left_open1> M .07 .32 L .07 -.06 C .30 -.21 .62 -.21 .87 -.06 L .87 -.80 L 1.17 -.80 M .18 -.44 L .34 -.44 C .48 -.44 .54 -.49 .54 -.55 C .54 -.62 .48 -.64 .22 -.64 L .22 -.80 L .60 -.80 / -
100D_100E / b=.5 x=1 / W .7 <curl> M .37 .46 C .42 .58 .66 .58 .66 .42 C .66 .28 .54 .27 .40 .28 M .50 .28 L .50 -.80 L .82 -.80 / -
1008.s / l=0 r=.42 / W .8 O -.62 -.47 .30 .31 M -.83 -.27 C -.62 -.36 -.62 -.58 -.83 -.69 M -.42 -.68 L .24 -.90 L .24 1 / -
1009.s / k=mid / W .6 E -.34 -.32 .26 .20 150 -150 M -.60 -.40 L -.60 -.68 C -.60 -.77 -.54 -.80 -.44 -.80 L .36 -.80 C .50 -.80 .56 -.76 .56 -.62 / -
100A.s / k=mid / W .5 E -.36 -.32 .26 .19 150 -150 E .20 -.32 .28 .19 206 474 M -.62 -.40 L -.62 -.68 C -.62 -.77 -.56 -.80 -.46 -.80 L .36 -.80 C .50 -.80 .56 -.76 .56 -.62 / -
100B.s / k=mid / W .5 E .28 -.46 .32 .32 235 -55 M -.62 -.95 L -.62 -.80 L -.24 -.80 M -.05 -.80 L -.30 -.80 C -.46 -.60 -.46 -.42 -.30 -.24 L -.05 -.24 / -
100C.s / k=mid / W .5 E .34 -.46 .32 .32 240 -70 M .22 -.80 L -.44 -.80 C -.58 -.80 -.64 -.74 -.64 -.62 L -.64 -.38 C -.64 -.22 -.56 -.14 -.44 -.14 C -.28 -.14 -.24 -.30 -.32 -.46 / -
100D.s / k=mid / W .5 M -.24 -.24 C -.18 -.16 -.08 -.14 .02 -.14 C .18 -.14 .28 -.22 .28 -.34 C .28 -.46 .18 -.54 .02 -.54 C -.08 -.54 -.18 -.52 -.24 -.45 L -.24 -.68 C -.10 -.76 .06 -.76 .20 -.68 L .20 -.90 L .40 -.90 / -
1014.s / k=mid / W .5 M .22 -.24 C .14 -.16 .06 -.14 .02 -.14 C -.12 -.14 -.18 -.20 -.18 -.28 C -.18 -.46 .28 -.40 .28 -.64 C .28 -.76 .22 -.80 .12 -.80 L -.16 -.80 C -.26 -.80 -.30 -.75 -.30 -.67 C -.30 -.57 -.24 -.52 -.15 -.52 C -.03 -.52 .03 -.62 .03 -.80 L .03 -.94 / -
101B.s / k=mid / W .5 M .06 -.70 L -.08 -.70 C -.30 -.70 -.40 -.58 -.40 -.43 C -.40 -.24 -.28 -.14 -.08 -.14 C .14 -.14 .24 -.26 .24 -.46 L .24 -.88 L .44 -.88 M -.38 -.40 C -.14 -.40 .06 -.50 .06 -.69 / -
1020.s / k=mid / W .5 E .30 -.46 .32 .32 235 -55 M -.26 -.78 L -.42 -.78 C -.56 -.78 -.62 -.70 -.62 -.56 L -.62 -.24 L -.10 -.24 C -.26 -.42 -.26 -.60 -.10 -.80 / -
""" + "\n" + "\n".join(f"{ord(c):04X}.s / k=mid / W .6 <{ord(c):04X} {-m * .66:.2f} -.84 .66 .70> / -" for c, m in
                       [(c, .5) for c in "ခဂငစဇဎဒဓပဖဗမဝဧ"] + [(c, .925) for c in "ကဃဆတထဘယလသဟဢ"] + [("ဏ", 1.06), ("အ", .86)]) + "\n")
P["1000"] = TABLE["1000"][2]


def seats(name, keys, width):
    """Signs sit over and under the middle of the last bowl; a second letter under the middle of the whole letter."""
    x = 1.35 if width > 1.6 else 0.5
    return dict(top=(x, 0), bot=(x, 0), mid=(0.925 if width > 1.6 else 0.5, 0))


stacked.fill(globals(), TABLE, seats, K, P)
ABOUT = """Burmese letters are rings and bowls that stand on the line. Many are open at one side, and which side is open tells them apart. Vowel signs stand above, below, before or after the letter, and a second consonant stands small below the first."""

n = stacked.glyph
CONS = [*(f"{u:04X}" for u in (*range(0x1000, 0x102B), 0x103F, 0x1050, 0x1051, *range(0x105A, 0x105E), 0x1061, 0x1065, 0x1066, *range(0x106E, 0x1071), *range(0x1075, 0x1082), 0x108E, *range(0xAA60, 0xAA70), *range(0xAA71, 0xAA77), 0xAA7A, 0xAA7E, 0xAA7F, *range(0xA9E0, 0xA9E5), *range(0xA9E7, 0xA9F0), *range(0xA9FA, 0xA9FF)))]


def features(met, k):
    B = lambda names: "[" + " ".join(sorted({n(x) for x in names})) + "]"
    second = [x[:-2] for x in TABLE if x.endswith(".s") and x not in ("103D.s", "1008.s")]; long_ = [x for x in TABLE if TABLE[x][1].get("x") == "1"]; widths = {x: met[n(x)][2] / k.q for x in CONS}
    wide = [x for x in CONS if widths[x] > 1.5 and x not in ("1009",)] + ["100A.alt"]; up = B(["102D", "102E", "1032", "1033", "1034", "1035", "1036", "103A", "1071", "1072", "1073", "1074", "1085", "1086", "109D", "A9E5", "kinzi", "kinzi_102D", "kinzi_102E", "kinzi_1036", "102D_1036"])
    base = B(CONS + [x for x in TABLE if x.endswith(".alt")]); mid = B([x + ".s" for x in second]); ras = [x for x in TABLE if x.startswith("103C")]; low = B(["102F", "1030", "1037", "103D", "103E", "103D_103E", "103E_102F", "103E_1030", "1058", "1059", "105E", "105F", "1060", "1082", "108D", "AA7C"]); anylow = low[:-1] + " " + mid[1:]
    L = ["lookup VIRAMA {", *(f" sub {n('1039')} {n(x)} by {n(x + '.s')};" for x in second), f" sub {n('1039')} {n('1008')} by {n('1008.s')};", "} VIRAMA;",
         "feature rphf {", *(f" sub {n(x)} {n('103A')} {n('1039')} by kinzi;" for x in ("1004", "101B", "105A")), "} rphf;", "feature blwf { lookup VIRAMA; } blwf;", "feature pres {",
         " lookup PAIR {", *(f"  sub {n(a)} {n(b + '.s')} by {n(a + '_' + b)};" for a, b in (("100F", "100D"), ("100B", "100C"), ("100B", "100B"), ("100D", "100D"), ("100D", "100E"))), " } PAIR;",
         " lookup JOIN {", *(f"  sub {a} by {b};" for a, b in ((f"{n('103D')} {n('103E')}", n("103D_103E")), (f"{n('102B')} {n('103A')}", n("102B_103A")),
             (f"kinzi {n('102D')}", "kinzi_102D"), (f"kinzi {n('102E')}", "kinzi_102E"), (f"kinzi {n('1036')}", "kinzi_1036"), (f"{n('102D')} {n('1036')}", n("102D_1036")),
             (f"{n('103B')} {n('103D')} {n('103E')}", n("103B.waha")), (f"{n('103B')} {n('103D')}", n("103B.wa")), (f"{n('103B')} {n('103E')}", n("103B.ha")))), " } JOIN;"]
    L += [" lookup HA_U {", f"  ignore sub {B([*long_, '1009', '100A'])} {n('103E')}' [{n('102F')} {n('1030')}]';", *(f"  sub {n('103E')}' {n(u)}' by {n('103E_' + u)};" for u in ("102F", "1030")), " } HA_U;"]
    ra = n("103C"); w = n("103C.w"); wb = B(wide)
    # The frame of the medial ra: as wide as its letter, cut open at the top for a sign above, and at the foot for a ring below
    L += [" lookup FRAME {", f"  sub {ra}' {wb} by {w};", " } FRAME;"]
    L += [" lookup CUT {", *(f"  sub {ra}' {base} {x}{up} by {n('103C.cut')};\n  sub {w}' {base} {x}{up} by {n('103C.w.cut')};" for x in ("", anylow + " ", f"{anylow} {anylow} ")), " } CUT;"]
    wa = f"[{n('103D')} {n('103D_103E')}]"
    L += [" lookup LOW {", *(f"  sub {n('103C' + v)}' {base} {x}{wa} by {n('103C' + v + '.low')};" for v in ("", ".w", ".cut", ".w.cut") for x in ("", up + " ")), " } LOW;"]
    lows = B([x for x in ras if x.endswith(".low")]); full = B([x for x in ras if not x.endswith(".low")]); anyra = B(ras)
    L += [" lookup RING {", *(f"  sub {lows} {base} {x}{n('103D')}' by {n('103D.ra')};\n  sub {lows} {base} {x}{n('103D_103E')}' by {n('103D_103E.ra')};" for x in ("", up + " ")), " } RING;"]
    L += [" lookup IN {", f"  sub {full} {base} {n('103E')}' by {n('103E.in')};", f"  sub {n('100A')} {n('103E')}' by {n('103E.in')};", f"  sub {n('1009')} {n('103E')}' by {n('103E.in')};", f"  sub {n('1025')} {n('103E')}' by {n('103E.in')};", f"  sub {n('1020')} {n('103E')}' by {n('103E.lla')};", " } IN;"]
    # Letters with a tail below make room for what stands there
    under = f"[{n('103D')} {mid[1:]}"; more = under[:-1] + f" {n('102F')} {n('1030')} {n('103E')} {n('103E_102F')} {n('103E_1030')}]"
    L += [f" lookup SHORT_FOOT {{ sub {n('1009')}' {n('103A')} by {n('1009.in')}; }} SHORT_FOOT;", " lookup SHORT {", *(f"  sub {n('1014')}' {x}{more} by {n('1014.alt')};\n  sub {n('101B')}' {x}{more} by {n('101B.alt')};\n  sub {n('1009')}' {x}{under} by {n('1009.alt')};\n  sub {n('100A')}' {x}{under} by {n('100A.alt')};\n  sub {n('1025')}' {x}{under} by {n('1009.alt')};" for x in ("", up + " ")),
          f"  sub {n('1014')}' {n('103D_103E')} by {n('1014.alt')};", f"  sub {n('101B')}' {n('103D_103E')} by {n('101B.alt')};", f"  sub {n('100A')}' {n('103D_103E')} by {n('100A.alt')};", f"  sub {n('1009')}' {n('103D_103E')} by {n('1009.r')};", f"  sub [{n('1009')} {n('1025')}]' {n('103E.in')} by {n('1009.in')};", *(f"  sub {n('1009')}' {x}[{n('102F')} {n('1030')}] by {n('1009.in')};" for x in ("", up + " ")), " } SHORT;"]
    L += [" lookup DOT {", *(f"  sub {n('101B')} {x}{n('1037')}' by {n('1037.r3')};\n  sub {n('101B.alt')} [{n('103E')} {n('1030')} {n('103E_102F')} {n('103E_1030')}] {x}{n('1037')}' by {n('1037.r')};" for x in ("", up + " ")), *(f"  sub {n('101B.alt')} {x}{w} {n('1037')}' by {n('1037.r2')};" for x in ("", up + " ") for w in (n("103D"), n("103D") + " " + up)), *(f"  sub {n(a)} {x}{n('1037')}' by {n(b)};" for a, b in (("100A", "1037.up"), ("1009", "1037.up2")) for x in ("", up + " ")),
          f"  sub {B(['100B', '100C', '100D', '1020', '1025', '1009.r'])} {n('103D_103E')}' by {n('103D_103E.r')};", *(f"  sub {n('101B.alt')} {x}{n('102F')} {n('1037')}' by {n('1037.r')};" for x in ("", up + " ")), " } DOT;"]
    L += ["} pres;", "feature psts {"]
    # u and uu stand beside the letter when the room below is taken
    tall = [B(long_), f"{B(long_)} {B(['103D', '103E', '103D_103E', '103D_103E.r'])}", B(["103B", "103B.wa", "103B.ha", "103B.waha"]), mid, f"[{n('103D')} {n('103D.ra')} {n('103D_103E')} {n('103D_103E.ra')} {n('103E.in')} {n('103E.lla')}]", f"{anyra} {base}"]; T = f"[{n('102F.tall')} {n('1030.tall')}]"
    L += [" lookup BESIDE {", *(f"  sub {t} {x}{n(s)}' by {n(s + '.tall')};" for t in tall for x in ("", up + " ") for s in ("102F", "1030")), " } BESIDE;", "} psts;"]
    return "\n".join(l for l in L if l) + "\n"


_mark_code = globals()["mark_code"]


FEET = {"1009": .68, "100B": .24, "100D": .24, "101B": .29, "AA79": .20}
BESIDE = ["102F.tall", "1030.tall", "103B", "103B.wa", "103B.ha", "103B.waha"]


def mark_code(at, box, p):
    """Room after the signs that stand to the right of their letter, and before a letter whose tail runs under the line at its left."""
    B = lambda names: "[" + " ".join(n(x) for x in names) + "]"; adv = lambda v: f"<0 0 {round(v * K(p).q)} 0>"
    side = B(["100B", "100C", "100D", "1020", "1025", "1026", "1009.r"]); tails = B(["1009", "1009.alt", "1009.in", "1009.r", "100A", "100A.alt", "1025", "1026", "1029", *(x for x in TABLE if x.startswith("103C"))])
    # A long foot runs under the next letter when that letter has nothing below the line. FEET: how much of the letter's width the foot takes
    signs = [x for x, r in TABLE.items() if "k" in r[1]]; up = B([x for x in signs if TABLE[x][1]["k"] == "top"]); below = [x for x in signs if TABLE[x][1]["k"] != "top"] + BESIDE
    clear = ["102C", "1031", "1038"]; flat = [x for x in CONS if x not in FEET and not re.search(r" -\.[1-9]|<(tail|under)", TABLE[x][2])]; tuck = []
    for f, v in FEET.items():                               # a short foot also fits beside a middle stem and small signs, but not beside a second letter
        after = flat + ["1014", "1014.alt", "101B", "101B.alt"] if v < .5 else flat; no = B([x for x in below if v > .5 or x.endswith(".s")])
        tuck += [f"  ignore pos {n(f)}' {x}{B(after)} {y}{no};" for x in ("", up + " ") for y in ("", up + " ")] + [f"  pos {n(f)}' {adv(-v)} {x}{B(clear + after)};" for x in ("", up + " ")]
    return _mark_code(at, box, p) + "\n".join([
        "feature dist {", " lookup FOOT {", *tuck, " } FOOT;", " lookup ROOM {", f"  pos {B(['kinzi'])} {n('102B')}' <{round(.12 * K(p).q)} 0 {round(.12 * K(p).q)} 0>;", f"  pos {side} {n('103D')}' {adv(.72)};", f"  pos {side} {n('103D_103E.r')}' {adv(1.06)};", f"  pos {side} {n('1037')}' {adv(.58)};", f"  pos {side} {n('103E')}' {adv(.48)};",
        f"  pos {B(['1030', '103E_1030', '103D'])} {n('1037')}' {adv(.40)} {tails};", f"  pos {B(['1030', '103E_1030', '103D', '1036'])} {n('1037')}' {adv(.24)};", f"  pos {B(['1014', '102F', '103E', '103E_102F'])} {n('1037')}' {adv(.38)} {tails};", f"  pos [{n('1037.r')} {n('1037.r2')} {n('1037.r3')}]' {adv(.40)};",
        " } ROOM;", "} dist;"]) + "\n"


_c = "ကခဂဃငစဆဇဈဉညဋဌဍဎဏတထဒဓနပဖဗဘမယရလဝသဟဠအဥဧဿ"
_all = [c for c in map(chr, sorted(u for u, *_ in TABLE.values() if u)) if c != "\u25cc"]
QA = dict(
    code="Mymr", ocr="mya", again=True, letters=[c for c in _c], words="tesseract:mya", ref="ပ", joined=False, bases=[*_c],
    trusted=["npm/noto-sans-myanmar", "npm/noto-serif-myanmar", "padauk/Padauk-Regular.ttf", "padauk/PadaukBook-Regular.ttf"],
    marks=[*"ာိီုူေဲံ့းျြွှ်", "ို", "ော", "ော်", "ို့", "ျွ", "ြွ", "ွှ", "ျှ", "ှု", "ှူ", "ြု", "ျု", "ြိ", "ြို့", "ွဲ", "ွန်", "ုံ", "ျှ", "ြှ"], room=(-740, 1330), touch="[ျြဈ]",
    # The start of the Universal Declaration of Human Rights in Burmese, and words with stacked letters and every sign
    pointed="လူတိုင်းသည် တူညီ လွတ်လပ်သော ဂုဏ်သိက္ခာဖြင့် လည်းကောင်း တူညီလွတ်လပ်သော အခွင့်အရေးများဖြင့် လည်းကောင်း မွေးဖွားလာသူများ ဖြစ်သည် ထိုသူတို့၌ ပိုင်းခြား ဝေဖန်တတ်သော ဉာဏ်နှင့် ကျင့်ဝတ် သိတတ်သော စိတ်တို့ရှိကြ၍ "
            "မြန်မာ ဗုဒ္ဓ သတ္တဝါ အင်္ဂါ သင်္ဘော ပစ္စည်း ကမ္ဘာ ဒေါက်တာ ဥက္ကဋ္ဌ ဏ္ဍ မန္တလေး နန္ဒာ ဝိညာဉ် အနိစ္စ ပညာ သိပ္ပံ စက္ကူ ဝတ္ထု တက္ကသိုလ် ပေါင်း ခေါင်း ဂါဝန် ဈေး ဉာဏ် ည့် ကြွယ် မြွေ ကျွန် လျှော် ရွှေ နွား နှုတ် ညွှန် ဤ ဦး ဩ ဪ ဧည့် ၌ ၍ ၎င်း ၏ ၁၂၃၄၅၆၇၈၉၀ ။ ၊")
# In no published font: loops, height, below the line and parts, from pictures of the code chart
FACTS = {u: f for u, f in zip(range(0x116D0, 0x116E4), (("middle/top middle", "tall", "no", "1"), ("none", "tall", "no", "1"), ("none", "tall", "no", "1"), ("none", "tall", "no", "1"), ("none", "tall", "no", "1"), ("bottom/middle left/middle", "tall", "no", "1"),
         ("none", "tall", "no", "1"), ("none", "tall", "no", "1"), ("none", "tall", "no", "1"), ("none", "tall", "no", "1"), ("middle middle", "normal", "no", "1"), ("none", "normal", "no", "1"), ("bottom left/middle", "normal", "no", "1"), ("none", "normal", "no", "1"),
         ("none", "normal", "no", "1"), ("none", "normal", "no", "1"), ("top left/middle", "normal", "no", "1"), ("bottom left", "normal", "no", "1"), ("none", "normal", "no", "1"), ("middle/top middle", "normal", "no", "1")))}
ACCEPTED = {"a sharp corner in bold, drawn like the corners of Arbux Sans's Z, N and M": "ဋဍဠအဣဧျ၌၏ၿ႑႔႗ꩢꩯꩳꩾꩿ꧱꧸ၠ", "where two strokes meet": "ဈတနဗဿျၛၷၻၼႏꩣꩦꩨꩭꩶꩻꧣꧭ꧵ꧻဏွꧥဇဖဧၔꩵ", "a knot where strokes meet, or a sharp corner, in a joined or second letter": ["uni1014.alt", "uni103B.wa", "uni103B.ha", "uni103B.waha", "uni100F_100D", "uni100B_100C", "uni100B_100B", "uni100D_100D", "uni100D_100E", "uni1008.s", "uni103D_103E", "uni103D_103E.r", "uni103D_103E.ra", "uni1007.s", "uni1016.s", "uni1027.s", "uni1022.s"], "a sharp corner in bold, or a bowl that meets its stem": ["u116D9", "u116DD", "u116DE"]}      # looked at zoomed in (qa_zoom.py)
