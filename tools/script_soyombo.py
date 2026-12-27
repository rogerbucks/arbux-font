"""Arbux Soyombo: original drawings for the script the monk Zanabazar made in 1686 for Mongolian, Tibetan and Sanskrit. A preview until native readers approve it.

A solid triangle and a long stem frame every letter. Drawn with tools/alphabet.py. What every character must look like: docs/scripts/soyombo.txt.
"""
from alphabet import alphabet, table
import re

SCRIPT = dict(tag="soyo", lang="mn-Soyo")
FORMS, NOTES = table("""
11A50 / G W .5 F .01 .99 .67 .99 .67 .9 .59 .96 .29 .82 M .67 .94 L .67 .06 A .29 .94 .67 .06 D .105 .765 .8 M .195 .825 C .095 .855 .03 .76 .093 .705 C .195 .635 .381 .685 .465 .775 M .215 .43 C .26 .5 .32 .51 .367 .49 C .46 .46 .46 .35 .432 .305 C .367 .2 .149 .235 .03 .395 / the letter a, which carries the vowels: a wave and under it a bowl that curls in at the right
11A5C / G F .12 1.00 .65 1.00 .39 .82 M .39 .85-.8 L .39 .29 M .72 .84 L .72 .06 M .39 .52 L .70 .52 A .39 .94 .72 .06 M .16 .75 C .06 .76 .06 .65 .06 .60 C .06 .47 .18 .39 .39 .39 / the letter ka: a short stem and a longer one joined by a bar, and a bowl to the left of the short stem
11A5D / G F .12 1.00 .65 1.00 .39 .82 M .39 .85-.8 L .39 .29 M .72 .84 L .72 .06 M .39 .53 L .70 .53 A .39 .94 .72 .06 M .39 .75 C .16 .75 .06 .67 .06 .53 C .06 .44 .09 .40 .14 .39 / the letter kha: a short stem and a longer one joined by a bar, and a hook to the left of the short stem that opens downwards
11A5E / G F .15 1.00 .68 1.00 .41 .82 M .41 .85-.8 L .41 .29 M .75 .84 L .75 .06 M .41 .53 L .73 .53 A .41 .94 .75 .06 M .10 .53 L .41 .53 F .14 .77 .10 .75 .06 .71 .03 .65 .01 .59 .00 .53 .01 .47 .03 .41 .06 .35 .10 .31 .14 .29 / the letter ga: a short stem and a longer one on a bar that ends at the left in a half disc
11A5F / G F .15 1.00 .68 1.00 .41 .82 M .41 .85-.8 L .41 .29 M .75 .84 L .75 .06 M .41 .53 L .73 .53 A .41 .94 .75 .06 M .05 .73 C .18 .67 .18 .40 .05 .33 M .15 .53 L .41 .53 / the letter gha: a short stem and a longer one on a bar that ends at the left in a bow open to the left
11A60 / G F .15 1.00 .68 1.00 .41 .82 M .41 .85-.8 L .41 .29 M .75 .84 L .75 .06 M .41 .53 L .73 .53 A .41 .94 .75 .06 F .01 .70 .14 .76 .14 .30 .01 .37 M .07 .53 L .41 .53 / the letter nga: a short stem and a longer one on a bar that ends at the left in a solid block
11A61 / G W .6 F .01 .99 .61 .99 .61 .90 .54 .96 .28 .82 M .61 .94 L .61 .06 A .27 .94 .61 .06 M .04 .52 L .27 .29 L .535 .51 L .25 .74 / the letter ca: a square hook that stands on its point, open at the left
11A62 / G F .06 .99 .66 .99 .66 .90 .59 .96 .33 .82 M .66 .94 L .66 .06 A .33 .94 .66 .06 M .04 .65 L .34 .34 L .585 .53 L .34 .73 L .04 .41 / the letter cha: a small square on its point, whose sides cross at the left
11A63 / G F .01 .99 .61 .99 .61 .90 .54 .96 .28 .82 M .61 .94 L .61 .06 A .27 .94 .61 .06 M .04 .48 L .27 .72 L .535 .50 L .24 .26 / the letter ja: a square hook with its point at the top, open at the left
11A64 / G F .03 .99 .63 .99 .63 .90 .56 .96 .30 .82 M .63 .94 L .63 .06 A .30 .94 .63 .06 M .04 .74 L .04 .49 L .27 .70 L .555 .50 L .24 .25 / the letter jha: a square hook with its point at the top, whose left end goes up again
11A65 / G W .3 F .04 .99 .65 .99 .65 .9 .58 .96 .32 .82 M .65 .94 L .65 .06 A .31 .94 .65 .06 M .119 .496 L .335 .296 L .575 .52 L .335 .744 L .228 .632 L .34 .512 / the letter nya: a square coil that stands on its point
11A66 / G F .04 .99 .64 .99 .64 .90 .57 .96 .31 .82 M .30 .90 L .30 .17 M .64 .94 L .64 .06 A .30 .94 .64 .06 F .30 .75 .07 .64 .30 .54 F .30 .56 .07 .46 .30 .36 / the letter tta: a short stem and a longer one side by side; the short one has two barbs to the left
11A67 / G W .8 F .01 .99 .61 .99 .61 .90 .54 .96 .28 .82 M .27 .90 L .27 .17 M .61 .94 L .61 .06 A .27 .94 .61 .06 F .27 .75 .04 .64 .27 .54 F .27 .56 .04 .46 .27 .36 F .27 .65 .47 .55 .27 .44 / the letter ttha: a short stem and a longer one side by side; the short one has two barbs to the left and one to the right
11A68 / G F .04 .99 .64 .99 .64 .90 .57 .96 .31 .82 M .30 .90 L .30 .17 M .64 .94 L .64 .06 A .30 .94 .64 .06 F .30 .67 .06 .56 .30 .44 / the letter dda: a short stem and a longer one side by side; the short one has a barb to the left
11A69 / G F .13 .99 .73 .99 .73 .90 .66 .96 .40 .82 M .39 .90 L .39 .17 M .73 .94 L .73 .06 A .39 .94 .73 .06 M .14 .81 C .04 .80 .03 .56 .39 .57 F .39 .44 .16 .34 .39 .24 / the letter ddha: a short stem and a longer one side by side; the short one has a small bowl and a barb to the left
11A6A / G F .04 .99 .64 .99 .64 .90 .57 .96 .31 .82 M .30 .90 L .30 .17 M .64 .94 L .64 .06 A .30 .94 .64 .06 F .30 .66 .06 .55 .30 .44 M .30 .55 L .62 .55 / the letter nna: a short stem and a longer one joined by a bar, with a barb to the left
11A6B / G F .07 .99 .67 .99 .67 .90 .60 .96 .34 .82 M .67 .94 L .67 .06 A .33 .94 .67 .06 M .65 .50 C .48 .64 .37 .68 .24 .68 C .10 .68 .05 .61 .05 .53 C .05 .44 .12 .39 .21 .39 C .28 .39 .33 .41 .36 .47 / the letter ta: an arch that curls in at the left
11A6C / G W .8 F -.02 .99 .63 .99 .63 .9 .56 .96 .26 .82 M .63 .94 L .63 .06 A .26 .94 .63 .06 O .251 .61 .16 .15 M .251 .44 L .251 .27 M .065 .27 L .437 .27 / the letter tha: a ring on a short stem that stands on a bar
11A6D / G F -.03 .99 .63 .99 .63 .9 .56 .96 .25 .82 M .63 .94 L .63 .06 A .25 .94 .63 .06 M .27 .92 L .27 .76 C .102 .76 .047 .68 .047 .58 C .047 .46 .14 .39 .27 .39 L .27 .21 / the letter da: a bowl open to the right between two short stems
11A6E / G F .12 .99 .78 .99 .78 .90 .70 .96 .40 .82 M .78 .94 L .78 .06 A .40 .94 .78 .06 M .14 .76 C .04 .76 .03 .52 .39 .53 M .39 .89 L .39 .35 C .19 .33 .15 .13 .33 .13 C .39 .13 .43 .14 .46 .16 / the letter dha: a short stem with a small bowl to the left, whose foot curls round to the right
11A6F / G F .02 .99 .63 .99 .63 .9 .56 .96 .3 .82 M .63 .94 L .63 .06 A .29 .94 .63 .06 M .3 .72 L .3 .14 M .3 .66 C .12 .66 .03 .6 .03 .49 C .03 .38 .12 .31 .3 .31 M .3 .49 L .58 .49 / the letter na: a round bowl on a short stem, joined to the long stem by a bar
11A70 / G F .06 .99 .66 .99 .66 .9 .59 .96 .33 .82 M .66 .94 L .66 .06 A .33 .94 .66 .06 M .345 .605 C .285 .705 .18 .69 .14 .665 C .03 .61 .03 .465 .09 .425 C .21 .335 .46 .425 .64 .565 / the letter pa: a bowl that curls in at its top and runs on to the stem
11A71 / G W .5 F .06 .99 .66 .99 .66 .9 .59 .96 .33 .82 M .66 .94 L .66 .06 A .33 .94 .66 .06 D .1 .755 .8 M .185 .815 C .085 .845 .025 .73 .09 .685 C .2 .625 .37 .675 .47 .755 M .34 .425 C .26 .511 .15 .492 .11 .454 C .03 .387 .06 .282 .12 .253 C .25 .196 .5 .272 .64 .387 / the letter pha: a wave, and under it a bowl that curls in at its top and runs on to the stem
11A72 / G F -.01 .99 .64 .99 .64 .9 .57 .96 .27 .82 M .64 .94 L .64 .06 A .27 .94 .64 .06 M .271 .755 C .16 .675 .085 .555 .085 .435 C .085 .305 .169 .245 .271 .245 C .373 .245 .429 .315 .429 .405 C .429 .485 .401 .535 .336 .565 / the letter ba: a drop that is open at its upper right
11A73 / G W .4 F -.01 .99 .65 .99 .65 .9 .58 .96 .28 .82 M .65 .94 L .65 .06 A .28 .94 .65 .06 D .075 .735 .8 M .155 .795 C .055 .825 -.005 .71 .065 .665 C .177 .605 .363 .655 .465 .745 M .279 .476 C .167 .431 .093 .358 .093 .286 C .093 .204 .177 .168 .27 .168 C .372 .168 .437 .222 .437 .276 C .437 .332 .419 .35 .381 .358 / the letter bha: a wave, and under it a drop that is open at its upper right
11A74 / G W .4 F -.01 .99 .65 .99 .65 .9 .58 .96 .28 .82 M .65 .94 L .65 .06 A .28 .94 .65 .06 D .075 .735 .8 M .155 .795 C .055 .825 -.005 .71 .065 .665 C .177 .605 .363 .655 .465 .745 O .285 .335 .14 .135 / the letter ma: a wave, and under it a ring
11A75 / G F .01 .99 .61 .99 .61 .90 .54 .96 .28 .82 M .61 .94 L .61 .06 A .27 .94 .61 .06 M .17 .61 L .278 .718 L .535 .51 L .278 .302 L .066 .51 L .17 .61 / the letter tsa: a small square on its point
11A76 / G W .5 F .02 .99 .63 .99 .63 .90 .56 .96 .30 .82 M .63 .94 L .63 .06 A .29 .94 .63 .06 M .16 .61 L .28 .73 L .555 .51 L .28 .27 L .05 .51 L .16 .61 M .28 .73 L .28 .27 / the letter tsha: a small square on its point with an upright through it
11A77 / G W .5 F .01 .99 .62 .99 .62 .90 .55 .96 .29 .82 M .62 .94 L .62 .06 A .28 .94 .62 .06 M .16 .62 L .27 .74 L .545 .51 L .27 .28 L .04 .51 L .16 .62 M .04 .51 L .545 .51 / the letter dza: a small square on its point with a bar through it
11A78 / G W .4 F -.01 .99 .65 .99 .65 .9 .58 .96 .28 .82 M .65 .94 L .65 .06 A .28 .94 .65 .06 D .075 .735 .8 M .155 .795 C .055 .825 -.005 .71 .065 .665 C .177 .605 .363 .655 .465 .745 M .093 .15 L .093 .332 C .093 .522 .456 .522 .456 .332 L .456 .15 / the letter zha: a wave, and under it an arch
11A79 / G W .4 F -.01 .99 .65 .99 .65 .9 .58 .96 .28 .82 M .65 .94 L .65 .06 A .28 .94 .65 .06 D .075 .735 .8 M .155 .795 C .055 .825 -.005 .71 .065 .665 C .177 .605 .363 .655 .465 .745 M .262 .63 L .262 .335 M .037 .335 L .446 .335 / the letter za: a wave that stands on a short stem and a bar
11A7A / G F .01 .99 .66 .99 .66 .9 .59 .96 .29 .82 M .66 .94 L .66 .06 A .29 .94 .66 .06 M .175 .43 C .035 .5 .045 .715 .26 .715 C .41 .715 .47 .635 .46 .535 C .44 .415 .35 .3 .235 .21 / the small letter a: like a small digit 9
11A7B / G W .4 F -.01 .99 .65 .99 .65 .9 .58 .96 .28 .82 M .65 .94 L .65 .06 A .28 .94 .65 .06 D .075 .735 .8 M .155 .795 C .055 .825 -.005 .71 .065 .665 C .177 .605 .363 .655 .465 .745 M .279 .168 L .093 .168 C .093 .404 .149 .476 .279 .476 C .409 .476 .465 .404 .465 .168 L .279 .168 / the letter ya: a wave, and under it a box with a round top
11A7C / G W .5 F .02 .99 .68 .99 .68 .9 .61 .96 .31 .82 M .68 .94 L .68 .06 A .31 .94 .68 .06 D .103 .735 .8 M .183 .795 C .083 .825 .023 .71 .093 .665 C .195 .605 .381 .655 .493 .745 M .31 .17 L .095 .17 L .31 .50 L .525 .17 L .31 .17 / the letter ra: a wave, and under it a triangle
11A7D / G W .5 F -.01 .99 .65 .99 .65 .9 .58 .96 .28 .82 M .65 .94 L .65 .06 A .28 .94 .65 .06 D .075 .735 .8 M .155 .795 C .055 .825 -.005 .71 .065 .665 C .177 .605 .363 .655 .465 .745 M .262 .63 L .262 .465 M .065 .245 C .065 .425 .158 .465 .251 .465 C .344 .465 .409 .425 .465 .345 / the letter la: a wave on a short stem that stands on an arch
11A7E / G W .6 F -.025 .99 .625 .99 .625 .9 .555 .96 .255 .82 M .625 .94 L .625 .06 A .255 .94 .625 .06 O .251 .545 .19 .19 / the letter va: a ring
11A7F / G F .01 .99 .61 .99 .61 .90 .54 .96 .28 .82 M .61 .94 L .61 .06 A .27 .94 .61 .06 M .04 .76 L .59 .35 M .04 .35 L .59 .76 / the letter sha: a cross of two slanting strokes that reach the stem
11A80 / G W .7 F .06 .99 .66 .99 .66 .9 .59 .96 .33 .82 M .66 .94 L .66 .06 A .33 .94 .66 .06 M .08 .78 L .64 .37 M .64 .78 L .24 .49 C .36 .41 .34 .24 .21 .24 C .12 .24 .07 .29 .05 .38 / the letter ssa: a cross of two slanting strokes that reach the stem, whose left foot is a round hook
11A81 / G F .04 .99 .65 .99 .65 .9 .58 .96 .32 .82 M .65 .94 L .65 .06 A .31 .94 .65 .06 M .31 .86 L .63 .52 M .31 .86 L .17 .69 C .36 .63 .36 .38 .21 .38 C .11 .38 .06 .43 .04 .52 / the letter sa: a slanting stroke to the stem, and a round hook to its left
11A82 / G F .12 1.00 .65 1.00 .39 .82 A .39 .94 .72 .06 M .07 .81 L .07 .30 M .72 .84 L .72 .06 M .07 .58 L .39 .84 L .70 .58 M .07 .53 C .28 .59 .41 .53 .39 .36 / the letter ha: a roof between a short stem and a longer one, with a small hook on the short stem
11A83 / G F .12 1.00 .65 1.00 .39 .82 A .39 .94 .72 .06 M .39 .85-.8 L .39 .35 C .19 .33 .15 .13 .33 .13 C .39 .13 .43 .14 .46 .16 M .14 .76 C .04 .76 .03 .52 .39 .53 M .72 .84 L .72 .06 M .39 .57 L .70 .57 / the letter kssa: like dha, but a bar joins the short stem to the longer one
11A84 / G W .1 M .30 1.04 L .03 1.04 L .56 .70 L .03 .70 L .56 1.04 L .30 1.04 / the sign jihvamuliya, over the next letter: a flat hourglass on its side
11A85 / G W .5 M .05 .73 C .01 1.05 .27 1.05 .30 .79 C .32 1.05 .59 1.05 .54 .73 / the sign upadhmaniya, over the next letter: two small arches, like Latin m
11A86 / G F .09 .99 .09 .79 .26 .89 / the letter ra at the start of a group: a small solid triangle that points to the right, high up
11A87 / G M .04 .89 L .27 .89 / the letter la at the start of a group: a short bar high up
11A88 / G M .04 .90 L .21 .90 L .21 .76 / the letter sha at the start of a group: a small corner high up
11A89 / G F .20 .99 .20 .77 .02 .88 / the letter sa at the start of a group: a small solid triangle that points to the left, high up
11A97 / G W .2 F .01 1.00 .42 1.00 .21 .73 M .13 .62 L .21 .71 L .38 .55 L .21 .39 L .05 .55 L .13 .62 M .13 .23 L .21 .32 L .38 .16 L .21 -.01 L .05 .16 L .13 .23 / the sign for a final h, after the letter: a solid triangle and two small squares on their points, one under the other
11A9A / G F .01 1.00 .30 1.00 .16 .81 / the mark between syllables: a solid triangle high up that points down
11A9B / G M .06 .94 L .06 .06 / the shad, which ends a part of a text: one upright
11A9C / G M .06 .94 L .06 .06 M .41 .94 L .41 .06 / the double shad, which ends a text: two uprights
11A9D / G M .06 .87 C .12 .98 .33 .98 .33 .81 C .33 .70 .20 .66 .11 .61 C .28 .59 .33 .50 .33 .43 C .33 .32 .13 .30 .13 .19 C .13 .11 .19 .07 .24 .02 / a mark at the end of a text: a wavy line like the digit 3 with a tail
11A9E / G W .1 F .00 1.00 0.195 1.00 0.195 .00 .00 .00 F 0.725 1.00 .92 1.00 .92 .00 0.725 .00 F .235 1.00 .685 1.00 .46 .84 F .235 .82 .685 .82 .685 .745 .235 .745 F .44 .32 .36 .33 .30 .38 .26 .44 .24 .52 .26 .59 .30 .66 .36 .70 .44 .72 .44 .66 .405 .62 .44 .58 .475 .62 .44 .66 .44 .72 .49 .71 .53 .67 .54 .62 .53 .57 .49 .53 .39 .51 .35 .47 .34 .42 .35 .37 .39 .33 F .48 .72 .55 .70 .62 .66 .66 .59 .68 .52 .66 .44 .62 .38 .55 .33 .48 .32 .48 .38 .515 .42 .48 .46 .445 .42 .48 .38 .48 .32 .43 .33 .39 .37 .38 .42 .39 .47 .43 .51 .53 .53 .56 .57 .58 .62 .56 .67 .53 .71 F .235 .295 .685 .295 .685 .22 .235 .22 F .235 .19 .685 .19 .46 .03 F .70 1.32 .70 1.23 .67 1.16 .61 1.09 .54 1.05 .46 1.04 .38 1.05 .30 1.09 .25 1.16 .22 1.23 .22 1.32 .24 1.28 .26 1.23 .30 1.18 .35 1.15 .40 1.13 .46 1.12 .52 1.13 .57 1.15 .62 1.18 .65 1.23 .68 1.28 F .58 1.33 .57 1.27 .53 1.23 .49 1.21 .43 1.21 .39 1.23 .35 1.27 .34 1.33 .35 1.38 .39 1.42 .43 1.44 .49 1.44 .53 1.42 .57 1.38 F .46 1.73 .51 1.65 .57 1.68 .55 1.54 .46 1.50 .37 1.54 .35 1.68 .41 1.65 / the sign that starts a text, the Soyombo symbol: a flame of three tongues, the sun, the moon, a triangle, a bar, two drops that make a disc, a bar and a triangle, between two pillars
11A9F / G W .1 F .00 1.00 0.195 1.00 0.195 .00 .00 .00 F 0.725 1.00 .92 1.00 .92 .00 0.725 .00 F .235 1.00 .685 1.00 .46 .84 F .235 .82 .685 .82 .685 .745 .235 .745 F .44 .32 .36 .33 .30 .38 .26 .44 .24 .52 .26 .59 .30 .66 .36 .70 .44 .72 .44 .66 .405 .62 .44 .58 .475 .62 .44 .66 .44 .72 .49 .71 .53 .67 .54 .62 .53 .57 .49 .53 .39 .51 .35 .47 .34 .42 .35 .37 .39 .33 F .48 .72 .55 .70 .62 .66 .66 .59 .68 .52 .66 .44 .62 .38 .55 .33 .48 .32 .48 .38 .515 .42 .48 .46 .445 .42 .48 .38 .48 .32 .43 .33 .39 .37 .38 .42 .39 .47 .43 .51 .53 .53 .56 .57 .58 .62 .56 .67 .53 .71 F .235 .295 .685 .295 .685 .22 .235 .22 F .235 .19 .685 .19 .46 .03 F .70 1.32 .70 1.23 .67 1.16 .61 1.09 .54 1.05 .46 1.04 .38 1.05 .30 1.09 .25 1.16 .22 1.23 .22 1.32 .24 1.28 .26 1.23 .30 1.18 .35 1.15 .40 1.13 .46 1.12 .52 1.13 .57 1.15 .62 1.18 .65 1.23 .68 1.28 F .58 1.33 .57 1.27 .53 1.23 .49 1.21 .43 1.21 .39 1.23 .35 1.27 .34 1.33 .35 1.38 .39 1.42 .43 1.44 .49 1.44 .53 1.42 .57 1.38 F .46 1.76 .50 1.68 .56 1.62 .55 1.54 .46 1.50 .37 1.54 .36 1.62 .42 1.66 / the Soyombo symbol with a flame of one tongue: flame, sun, moon, triangle, bar, disc of two drops, bar and triangle between two pillars
11AA0 / G W .1 F .00 1.00 0.195 1.00 0.195 .00 .00 .00 F 0.725 1.00 .92 1.00 .92 .00 0.725 .00 F .235 1.00 .685 1.00 .46 .84 F .235 .82 .685 .82 .685 .745 .235 .745 F .44 .32 .36 .33 .30 .38 .26 .44 .24 .52 .26 .59 .30 .66 .36 .70 .44 .72 .44 .66 .405 .62 .44 .58 .475 .62 .44 .66 .44 .72 .49 .71 .53 .67 .54 .62 .53 .57 .49 .53 .39 .51 .35 .47 .34 .42 .35 .37 .39 .33 F .48 .72 .55 .70 .62 .66 .66 .59 .68 .52 .66 .44 .62 .38 .55 .33 .48 .32 .48 .38 .515 .42 .48 .46 .445 .42 .48 .38 .48 .32 .43 .33 .39 .37 .38 .42 .39 .47 .43 .51 .53 .53 .56 .57 .58 .62 .56 .67 .53 .71 F .235 .295 .685 .295 .685 .22 .235 .22 F .235 .19 .685 .19 .46 .03 F .70 1.32 .70 1.23 .67 1.16 .61 1.09 .54 1.05 .46 1.04 .38 1.05 .30 1.09 .25 1.16 .22 1.23 .22 1.32 .24 1.28 .26 1.23 .30 1.18 .35 1.15 .40 1.13 .46 1.12 .52 1.13 .57 1.15 .62 1.18 .65 1.23 .68 1.28 F .58 1.33 .57 1.27 .53 1.23 .49 1.21 .43 1.21 .39 1.23 .35 1.27 .34 1.33 .35 1.38 .39 1.42 .43 1.44 .49 1.44 .53 1.42 .57 1.38 / the Soyombo symbol without a flame: sun, moon, triangle, bar, disc of two drops, bar and triangle between two pillars
11AA1 / G W .1 F .00 1.00 0.195 1.00 0.195 .00 .00 .00 F 0.725 1.00 .92 1.00 .92 .00 0.725 .00 M .41 .37 C .33 .62 .27 .93 .46 1.21 C .65 .93 .59 .62 .51 .37 M .345 .65 C .42 .66 .375 .95 .46 .95 C .545 .95 .50 .66 .575 .65 M 0.46 0.378 C 0.56 0.314 0.56 0.21 0.46 0.138 C 0.36 0.21 0.36 0.314 0.46 0.378 M 0.39 0.29 C 0.34 0.322 0.3 0.338 0.26 0.346 C 0.25 0.25 0.29 0.178 0.41 0.17 M 0.33 0.178 C 0.31 0.146 0.29 0.114 0.27 0.098 C 0.36 0.082 0.42 0.098 0.46 0.138 M 0.53 0.29 C 0.58 0.322 0.62 0.338 0.66 0.346 C 0.67 0.25 0.63 0.178 0.51 0.17 M 0.59 0.178 C 0.61 0.146 0.63 0.114 0.65 0.098 C 0.56 0.082 0.5 0.098 0.46 0.138 M .30 .065 L .62 .065 / an end mark: a tall jewel on a lotus between two pillars
11AA2 / G W .1 F .00 1.00 0.195 1.00 0.195 .00 .00 .00 F 0.725 1.00 .92 1.00 .92 .00 0.725 .00 M .46 1.12 C .36 .93 .28 .72 .30 .56 C .33 .42 .59 .42 .62 .56 C .64 .72 .56 .93 .46 1.12 F .37 .93 .42 .90 .50 .90 .55 .93 .58 .86 .50 .82 .42 .82 .34 .86 F .30 .74 .38 .68 .54 .68 .62 .74 .62 .64 .54 .58 .38 .58 .30 .64 M 0.46 0.36 C 0.56 0.28 0.56 0.15 0.46 0.06 C 0.36 0.15 0.36 0.28 0.46 0.36 M 0.39 0.25 C 0.34 0.29 0.3 0.31 0.26 0.32 C 0.25 0.2 0.29 0.11 0.41 0.1 M 0.33 0.11 C 0.31 0.07 0.29 0.03 0.27 0.01 C 0.36 -0.01 0.42 0.01 0.46 0.06 M 0.53 0.25 C 0.58 0.29 0.62 0.31 0.66 0.32 C 0.67 0.2 0.63 0.11 0.51 0.1 M 0.59 0.11 C 0.61 0.07 0.63 0.03 0.65 0.01 C 0.56 -0.01 0.5 0.01 0.46 0.06 / an end mark: a pointed shell with two bands on a lotus between two pillars
11A57 / G A .07 .94 -.21 .06 M .06 .93 L .27 .93 L .06 .64 L .28 .50 L .06 .30 C .16 .20 .22 .13 .27 .04 / the second part of the vowel ai, after the letter: a zigzag with a tail to the right
11A58 / G A .07 .94 -.21 .06 M .06 .93 C .36 .93 .36 .64 .09 .64 C .36 .63 .36 .35 .09 .35 C .21 .26 .27 .16 .30 .04 / the second part of the vowel au, after the letter: like the digit 3 with a tail to the right
""")
MARKS_ = {
    0x11A51: ("top", "M -.3 .04 C -.2 .27 .2 .27 .3 .04", "the vowel i: an arch above"),
    0x11A52: ("bot", "W .3 M 0 .2 L 0 -.36 M -.68 -.1 C -.52 -.06 -.5 -.36 -.31 -.36 C -.11 -.36 -.11 -.04 -.27 -.04 C -.33 -.04 -.37 -.08 -.37 -.13", "the vowel ue: at the foot of the stem, a wave to the left that curls in"),
    0x11A53: ("bot", "M 0 .2 L 0 -.34 M -.58 -.3 L -.16 -.3 L -.26 -.08", "the vowel u: at the foot of the stem, a bar to the left with a barb up at its right end"),
    0x11A54: ("top", "M -.36 .22 L .33 .22 L .33 .05", "the vowel e: a bar above that turns down at the right"),
    0x11A55: ("top", "M -.34 .22 L .34 .22 M 0 .22 L 0 .04", "the vowel o: a bar above with a short stem under its middle"),
    0x11A56: ("top", "M -.34 .3 C -.34 .1 -.04 .26 0 .04 C .04 .26 .34 .1 .34 .3", "the vowel oe: a small brace above that points down"),
    0x11A59: ("bot", "M 0 .2 L 0 -.34 M -.6 -.06 C -.68 -.38 -.38 -.38 -.38 -.14 C -.38 -.38 -.08 -.38 -.16 -.06", "the vowel vocalic r: at the foot of the stem, two small bowls side by side, open at the top"),
    0x11A5A: ("bot", "M 0 .2 L 0 -.34 M -.6 -.34 C -.68 -.02 -.38 -.02 -.38 -.26 C -.38 -.02 -.08 -.02 -.16 -.34", "the vowel vocalic l: at the foot of the stem, two small arches side by side"),
    0x11A5B: ("bot", "M 0 .2 L .17 .0", "the sign that makes a vowel long: a short stroke from the foot of the stem down to the right"),
    0x11A8A: ("bot", "M 0 .2 L 0 -.36 M -.32 -.08 C -.36 -.26 -.24 -.35 -.1 -.35 L 0 -.35", "a final g: at the foot of the stem, a hook to the left that opens upwards"),
    0x11A8B: ("bot", "M 0 .2 L 0 -.36 M 0 -.08 L -.1 -.08 C -.26 -.08 -.36 -.17 -.32 -.35", "a final k: at the foot of the stem, a hook to the left that opens downwards"),
    0x11A8C: ("bot", "M 0 .2 L 0 -.36 M 0 -.2 L -.26 -.2 M -.26 -.06 L -.26 -.34", "a final ng: at the foot of the stem, a bar to the left that ends in a short upright"),
    0x11A8D: ("bot", "M 0 .2 L 0 -.36 M 0 -.2 C -.1 -.04 -.38 -.02 -.38 -.2 C -.38 -.34 -.28 -.38 -.2 -.33", "a final d: at the foot of the stem, an arch to the left that curls in below"),
    0x11A8E: ("bot", "W .5 M 0 .2 L 0 -.36 M 0 -.2 L -.16 -.2 M -.3 -.04 L -.16 -.04 L -.16 -.36 L -.24 -.36 C -.5 -.36 -.5 -.04 -.24 -.04 L -.2 -.04", "a final n: at the foot of the stem, a small bowl to the left, joined by a bar"),
    0x11A8F: ("bot", "M 0 .2 L 0 -.36 M 0 -.2 C -.1 -.36 -.38 -.4 -.38 -.2 C -.38 -.06 -.28 -.02 -.2 -.07", "a final b: at the foot of the stem, a bowl to the left that curls in above"),
    0x11A90: ("bot", "W .5 M 0 .2 L 0 -.38 O -.28 -.2 .14 .15", "a final m: at the foot of the stem, a small ring to its left"),
    0x11A91: ("bot", "M 0 .2 L 0 -.36 M 0 -.05 L -.32 -.2 L 0 -.35", "a final r: at the foot of the stem, a small angle to the left"),
    0x11A92: ("bot", "M 0 .2 L 0 -.36 M 0 -.03 L -.36 -.03 M 0 -.36 L -.36 -.36 M -.2 -.03 L -.2 -.36", "a final l: at the foot of the stem, a small letter H that lies on its side"),
    0x11A93: ("bot", "M 0 .2 L 0 -.36 M 0 -.04 L -.36 -.35 M 0 -.35 L -.36 -.04", "a final sh: at the foot of the stem, a small cross of two slanting strokes"),
    0x11A94: ("bot", "M 0 .2 L 0 -.36 M 0 -.02 L -.12 -.06 C -.08 -.32 -.16 -.38 -.24 -.38 C -.32 -.38 -.38 -.3 -.36 -.18", "a final s: at the foot of the stem, a hook to the left that opens upwards, on a short slanting stroke"),
    0x11A95: ("bot", "M 0 .3 L .15 .16", "a final small a: a very short stroke on the right side of the stem"),
    0x11A96: ("top", "O 0 .18 .15 .15", "a nasal sound: a ring above"),
    0x11A98: ("top", "F -.28 .28 .28 .28 0 .04", "the sign for a doubled consonant: a second solid triangle above"),
    0x11A99: ("bot", "M -.46 -.2 L -.14 -.2 M -.3 -.04 L -.3 -.36", "the sign that puts the next letter under this one: a cross below when no letter follows"),
}
ABOUT = "Every Soyombo letter hangs from a frame: a solid triangle at the top that points down, and a long stem at the right. What tells the letters apart stands under the triangle, beside the stem. The second letter of a group stands under the first, smaller and without its triangle, on the same stem. Small signs for the end of a syllable stand at the foot of the stem."
alphabet(globals(), FORMS, words=NOTES, low=0.3, bold=0.6, high=0.95, depth=0.35, marks=MARKS_, pairs=lambda a, b: False, stack=(0x11A99, [*range(0x11A5C, 0x11A84)], 0.6, {**{u: re.sub(r"F( -?[\d.]+)+ ", "", FORMS[u], count=1) for u in range(0x11A5C, 0x11A84)}, **{u: f"G W .5 M .61 .94 L .61 .06 M .10 .68 L .26 .90 L .57 .50 L .26 .10 L -.05 .50 L .10 .68 {t}" for u, t in ((0x11A76, "M .26 .90 L .26 .10"), (0x11A77, "M -.05 .50 L .57 .50"))}}))
FEATURES, LETTERS, MARKS = globals()["FEATURES"], globals()["LETTERS"], globals()["MARKS"]      # made by alphabet() above
GALLERY = ("Central Asia", None, None)
import re
from alphabet import Grid, K, draw, places
from skeleton import S


def _squeezed(P, u, tall, high, bold):
    """The letter u at this share of its height, as wide as ever."""
    a, b = K(P, P.cap * high), K(P, P.cap * high * tall); b.q = a.q
    return draw(b, FORMS[u], bold), a, b


FRAME, INSIDE = 1.3, .85          # the stems are heavier than the strokes beside them, as in the Unicode chart and the published font


def _weigh(P, st, tall=1):
    box = [s.p.computeTightBounds() if type(s) is S else None for s in st]
    for s, b in zip(st, box):                      # a stem is a long upright, but not the one that runs from point to point of a square (tsha)
        if b: s.wf *= FRAME if b.width() < 1 and b.height() > .45 * tall * P.cap and not any(o and o.width() > 1 and abs(o.top() - b.top()) + abs(o.bottom() - b.bottom()) < 2 for o in box) else INSIDE
    return st


def _level(P, st, tall=1):
    """The top edge of the solid triangle runs into the top of the long stem at every weight."""
    _weigh(P, st, tall)
    head = st[0]; edge = head.p.computeTightBounds(); w = lambda s: P.W * s.wf / 2
    stem = [s for s in st[1:] if hasattr(s, "p") and s.p.computeTightBounds().width() < 1 and abs(s.p.computeTightBounds().centerX() - edge.right()) < 2]
    if stem:
        m = skia.Matrix(); m.setTranslate(0, max(s.p.computeTightBounds().bottom() + w(s) for s in stem) - edge.bottom()); head.p.transform(m)
    return st


def _more(names, make):
    """More shapes of the letters {name: letter}, chosen by FEATURES; they are spaced and take their signs like the letters themselves."""
    global zone, anchors
    old = zone; zone = lambda n, P: old(names.get(n, n), P); before = anchors
    anchors = lambda n, P, st, given: place(P, n, st) if n in names else before(n, P, st, given)
    for n, base in names.items():
        LETTERS[n] = (None, lambda P, u=LETTERS[base][0]: (make(P, u), {}))


import skia
_SEAT = re.compile(r"A (\S+) (\S+) (\S+) (\S+)")


def place(P, n, st):
    k = Grid(K(P, P.cap * 0.95)); a, _, c, d = map(float, _SEAT.search(FORMS[int(n[3:8], 16)]).groups()); far = P.W / 2 + P.xh * 0.12; foot = (k.x(c), k.y(d) - far)
    return dict(top=(k.x(a), K(P, P.cap * 0.95 * 0.7).b + K(P, P.cap * 0.95 * 0.7).h + far), bot=foot, low=foot)


# A letter under another has no triangle, and its stem carries on the stem above. Its place is measured from that stem.
def _hung(P, fn):
    st = _weigh(P, fn(P), .6); box = lambda s: s.p.computeTightBounds() if hasattr(s, "p") else skia.Rect.MakeLTRB(s.x - s.r, s.y - s.r, s.x + s.r, s.y + s.r)
    x = max(box(s).right() for s in st); m = skia.Matrix(); m.setTranslate(-x, 0.13 * P.cap)
    for s in st:
        if hasattr(s, "p"): s.p.transform(m)
        else: s.x -= x; s.y += 0.13 * P.cap
    link = S(0, P.xh * 0.12 + P.W * 0.6); link.L(0, -P.W * 2); link.wf = FRAME * 0.88 * (P.W - 0.82 * max(0, P.W - 72)) / P.W
    return [*st, link]


for _n in [n for n in MARKS if n.endswith(".low")]:
    MARKS[_n] = (*MARKS[_n][:2], lambda P, fn=MARKS[_n][2]: _hung(P, fn))
# Under the signs jihvamuliya and upadhmaniya a letter is squeezed to make room
_more({f"uni{u:04X}.short": f"uni{u:04X}" for u in range(0x11A5C, 0x11A84)}, lambda P, u: _level(P, _squeezed(P, u, 0.7, 0.95, 0.3)[0], .7))
for _n, (_u, _f) in list(LETTERS.items()):
    if (_u or 0) in range(0x11A50, 0x11A84) and FORMS[_u].split("F ")[-1] != FORMS[_u]:
        LETTERS[_n] = (_u, lambda P, f=_f: (lambda st, given: (_level(P, st), given))(*f(P)))
# The signs and first letters above (HarfBuzz moves them behind their letter) turn into marks on it
from alphabet import Mark
for _u, _d in {0x11A84: "W .1 M 0 .36 L -.27 .36 L .27 .04 L -.27 .04 L .27 .36 L 0 .36", 0x11A85: "W .4 M -.27 .04 C -.3 .4 -.02 .4 0 .1 C .02 .4 .3 .4 .27 .04", 0x11A86: "F -.42 .3 -.42 .06 -.24 .18",
               0x11A87: "M -.46 .16 L -.22 .16", 0x11A88: "M -.42 .24 L -.25 .24 L -.25 .08", 0x11A89: "F -.24 .3 -.24 .06 -.42 .18"}.items():
    MARKS[f"uni{_u:04X}.top"] = (None, "top", lambda P, t=_d: draw(Mark(P), t, 0.8))
for _u in (0x11AA1, 0x11AA2):          # their lines are thin beside the pillars
    LETTERS[f"uni{_u:04X}"] = (_u, lambda P, f=LETTERS[f"uni{_u:04X}"][1]: (lambda st, given: ([setattr(s, "wf", s.wf * .55) or s if type(s) is S else s for s in st], given))(*f(P)))
_F = [f"uni{u:04X}" for u in range(0x11A5C, 0x11A84)]
FEATURES += "feature ccmp {\n lookup SHORT {\n" + "".join(f"  sub [uni11A84 uni11A85] {n}' by {n}.short;\n" for n in _F) + " } SHORT;\n lookup TOP {\n" + "".join(f"  sub uni{u:04X}' [{' '.join(_F + [n + '.short' for n in _F])}] by uni{u:04X}.top;\n" for u in range(0x11A84, 0x11A8A)) + " } TOP;\n} ccmp;\n"
# A sign on the stem of a letter below another is one stroke with that stem
_ON_STEM = [0x11A52, 0x11A53, 0x11A59, 0x11A5A, 0x11A5B, *range(0x11A8A, 0x11A96)]
MARKS.update({f"uni{u:04X}.join": (None, "bot", MARKS[f"uni{u:04X}"][2]) for u in _ON_STEM})
_LOWS = " ".join(n for n in MARKS if n.endswith(".low"))
FEATURES += "feature psts {\n" + "".join(f" sub [{_LOWS}] uni{u:04X}' by uni{u:04X}.join;\n" for u in _ON_STEM) + "} psts;\n"
METRICS = (1510, -810)
_l = [chr(u) for u in FORMS]
_words = " ".join("".join(_l[(i * a + b) % len(_l)] for a, b in ((1, 0), (7, 3), (5, 1), (3, 2))[:2 + i % 3]) for i in range(len(_l)))
_m = [chr(u) for u in MARKS_]; _c = [chr(u) for u in (0x11A50, *range(0x11A5C, 0x11A84))]; _words += " " + " ".join(l + m for l in _c for m in _m) + " " + " ".join(l + chr(0x11A99) + _c[1 + (i * 7 + j) % 40] + v for i, l in enumerate(_c[1:]) for j, v in enumerate(("", chr(0x11A51), chr(0x11A52))))
QA = dict(
    code="Soyo", ocr=None, letters=[c for c in _l if c not in "𑪗𑩗𑩘"], words=_words, ref="𑩾", marks=_m, joined=False,
    trusted=["npm/noto-sans-soyombo"], pointed=_words, room=(-1300, 1900), under=0.4, touch="[𑪙𑩒𑩓𑩙-𑩛𑪊-𑪕]")
ACCEPTED = {"the inside of a small curl": ["uni11A82.short", "uni11A5C.low", "uni11A69.low", "uni11A70.low", "uni11A81.low"], "a sharp corner in bold, drawn like the corners of Arbux Sans's Z, N and M": "𑩞𑩤𑩫𑩼𑪄𑩗𑩘𑩟𑩮𑩯", "where two strokes meet": "𑩜𑩝𑩩𑩮𑩳𑪃𑪞𑪟𑪠𑩡𑩢𑩣𑩤𑩥𑩦𑩧𑩨𑩪𑩫𑩬𑩭𑩯𑩰𑩱𑩲𑩴𑩵𑩶𑩷𑩸𑩹𑩺𑩻𑩼𑩽𑩾𑩿𑪀𑪁𑩒𑪊𑪑𑪓𑩠", "small second and joined letters: a corner or a curl where two strokes meet, looked at one by one": "uni11A5D.short uni11A64.short uni11A6F.short uni11A73.short uni11A79.short uni11A7C.short uni11A7D.short uni11A80.short uni11A81.short uni11A5D.low uni11A5F.low uni11A60.low uni11A64.low uni11A6B.low uni11A6F.low uni11A72.low uni11A7C.low uni11A80.low uni11A82.low uni11A84.top uni11A52.join uni11A8A.join uni11A91.join uni11A93.join".split()}      # looked at zoomed in (qa_zoom.py)
