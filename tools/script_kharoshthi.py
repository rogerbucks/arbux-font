"""Arbux Kharoshthi: original drawings for Gandhari and other old languages of Gandhara and Central Asia. A preview until native readers approve it.

Leaning strokes with hooks and bows, as written with a reed pen. Drawn with tools/alphabet.py. What every character must look like: docs/scripts/kharoshthi.txt.
"""
import re

from alphabet import Grid, K, alphabet, draw, table

SCRIPT = dict(tag="khar", lang="pgd-Khar", rtl=True)
FORMS, NOTES = table("""
10A00 / G A .31 .94 .34 .05 M .13 .56 C .08 .62 .06 .68 .06 .75 C .06 .87 .15 .94 .28 .94 C .46 .94 .54 .82 .54 .65 C .54 .44 .45 .23 .34 .05 / like a question mark without its dot: an arch that starts with a hook at the left and comes down as a leaning stem
10A10 / G A .28 .94 .34 .05 M .13 .56 C .08 .62 .06 .68 .06 .75 C .06 .87 .15 .94 .28 .94 C .46 .94 .54 .82 .54 .65 C .54 .44 .45 .23 .34 .05 M .52 .49 C .71 .46 .85 .37 .85 .21 C .85 .13 .82 .08 .77 .02 / an arch that starts with a hook at the left and comes down as a leaning stem, with a bent arm to the right from its middle
10A11 / G A .32 .94 .40 .05 M .62 .88 C .54 .92 .45 .94 .35 .94 C .15 .94 .06 .85 .06 .64 C .06 .46 .14 .38 .28 .38 C .42 .38 .48 .34 .48 .25 C .48 .18 .45 .12 .40 .05 / like a digit 5 without its bar: a bow open to the right, then a small bend and a short tail
10A12 / G A .40 .94 .22 .05 M .14 .98 C .08 .87 .06 .81 .06 .75 C .06 .62 .17 .55 .37 .55 C .58 .55 .70 .63 .70 .77 C .70 .85 .65 .90 .57 .90 C .45 .90 .37 .77 .32 .58 C .28 .38 .24 .23 .22 .05 / like the Greek letter phi in handwriting: a cup whose right end loops back and comes down as a stem
10A13 / G A .40 .94 .22 .05 M .14 .98 C .08 .87 .06 .81 .06 .75 C .06 .62 .17 .55 .37 .55 C .58 .55 .70 .63 .70 .77 C .70 .85 .65 .90 .57 .90 C .45 .90 .37 .77 .32 .58 C .28 .38 .24 .23 .22 .05 M .29 .39 C .51 .39 .62 .33 .62 .21 C .62 .14 .58 .08 .54 .04 / like the Greek letter phi in handwriting, with a small bent arm at the right of its stem
10A15 / G A .31 .88 .23 .05 M .05 .97 C .12 .85 .19 .80 .31 .80 C .42 .80 .49 .87 .55 .96 C .45 .79 .32 .68 .15 .59 C .19 .60 .25 .60 .31 .60 C .43 .60 .50 .53 .50 .42 C .50 .27 .37 .13 .23 .05 / a small cup on top of a shape like the lower half of the digit 3
10A16 / G A .51 .87 .29 .05 M .24 .97 C .31 .85 .40 .79 .51 .79 C .62 .79 .69 .87 .75 .95 M .52 .79 C .42 .58 .32 .27 .29 .05 M .14 .23 C .08 .28 .06 .35 .06 .41 C .06 .56 .22 .66 .40 .66 C .62 .66 .74 .54 .74 .38 C .74 .28 .71 .19 .66 .12 / a small cup on top of a leaning stem, with a big arch across the stem
10A17 / G A .38 .94 .06 .05 M .09 .97 C .17 .82 .27 .68 .40 .55 M .62 .98 C .57 .62 .34 .27 .05 .03 / like the letter y
10A19 / G A .41 .95 .06 .04 M .41 .97 C .37 .58 .27 .23 .05 .02 M .35 .52 C .38 .52 .42 .51 .48 .51 C .65 .51 .72 .58 .74 .65 C .75 .73 .73 .79 .74 .84 C .75 .90 .78 .93 .86 .95 / a leaning stem with an arm to the right that turns up and ends in a small hook
10A1A / G A .42 .94 .14 .04 M .03 .75 C .27 .75 .46 .84 .59 .95 L .12 .04 C .31 .18 .50 .23 .68 .23 / like the letter Z with bent bars
10A1B / G A .31 .94 .36 .05 M .03 .91 C .15 .95 .25 .95 .33 .95 C .48 .95 .55 .90 .55 .79 C .55 .54 .46 .27 .35 .04 M .05 .51 C .19 .55 .35 .55 .51 .55 / like the digit 7 with a rounded corner and a bar to the left from its middle
10A1C / G A .36 .94 .33 .05 M .14 .97 C .08 .88 .06 .82 .06 .76 C .06 .61 .22 .54 .46 .52 M .61 .97 C .50 .65 .40 .33 .33 .04 / like the digit 4 with a rounded bowl: a leaning stem and a cup at its left
10A1D / G A .37 .94 .11 .05 M .05 .94 L .69 .94 M .35 .94 C .25 .62 .15 .35 .11 .05 / a leaning letter T
10A1E / G A .12 .94 .09 .05 M .09 .05 C .05 .27 .05 .65 .09 .95 C .15 .82 .22 .73 .30 .65 / a stem with a short stroke that falls to the right from its top
10A1F / G A .27 .85 .09 .05 M .18 .95 C .09 .92 .06 .87 .06 .82 C .06 .73 .14 .70 .27 .70 C .38 .70 .45 .71 .48 .71 C .57 .71 .60 .65 .60 .58 C .60 .31 .38 .10 .08 .04 / like the digit 5 without its bar: a small hook, a level stroke and a big bow that ends at the lower left
10A20 / G A .46 .94 .20 .05 M .48 .97 C .37 .65 .27 .35 .20 .04 M .03 .66 C .27 .72 .54 .71 .76 .65 / a leaning cross with a slightly bent bar
10A21 / G A .23 .94 .19 .05 M .25 .97 C .15 .94 .12 .88 .12 .82 C .12 .62 .45 .54 .45 .28 C .45 .13 .34 .04 .18 .04 C .12 .04 .08 .05 .03 .05 / like the letter S
10A22 / G A .23 .94 .23 .05 M .03 .94 C .08 .95 .13 .95 .18 .95 C .30 .95 .37 .89 .37 .80 C .37 .69 .27 .59 .13 .56 C .19 .58 .25 .58 .31 .58 C .44 .58 .50 .51 .50 .42 C .50 .28 .37 .15 .22 .03 / like the digit 3
10A23 / G A .25 .94 .18 .05 M .41 .95 C .35 .96 .31 .96 .27 .96 C .12 .96 .06 .89 .06 .80 C .06 .62 .31 .67 .31 .44 C .31 .31 .25 .15 .18 .03 / a small bow open to the right that runs on into a leaning tail
10A24 / G A .38 .88 .06 .05 M .32 .97 C .20 .65 .11 .35 .06 .04 M .25 .71 C .50 .68 .61 .58 .61 .42 C .61 .35 .58 .28 .53 .22 / like a leaning letter h: a stem with a bent arm at the right
10A25 / G A .40 .94 .14 .05 M .40 .97 C .28 .65 .18 .35 .14 .04 M .03 .65 C .15 .71 .27 .71 .32 .71 C .58 .71 .69 .58 .69 .42 C .69 .35 .67 .28 .62 .22 / a leaning stem crossed by an arch that comes down at the right
10A26 / G A .38 .93 .36 .04 M .09 .98 C .07 .92 .06 .87 .06 .82 C .06 .72 .11 .66 .18 .66 C .35 .66 .26 .93 .46 .93 C .55 .93 .59 .87 .59 .76 C .59 .50 .49 .23 .36 .02 / a small cup that runs on into an arch and comes down as a leaning stem
10A27 / G A .35 .94 .12 .05 M .03 .94 L .69 .94 M .37 .94 C .25 .65 .17 .35 .12 .04 M .28 .71 C .58 .68 .68 .58 .68 .42 C .68 .35 .66 .28 .61 .22 / a leaning letter T with a bent arm at the right of its stem
10A28 / G A .40 .94 .40 .46 M .14 .98 C .08 .88 .06 .81 .06 .73 C .06 .55 .18 .46 .40 .46 C .62 .46 .74 .56 .74 .72 C .74 .79 .72 .85 .66 .89 / a wide cup that floats high above the line
10A29 / G A .52 .94 .06 .05 M .05 .03 C .25 .31 .40 .65 .52 .97 C .54 .62 .65 .27 .80 .03 / a tall peak: two legs that meet at the top
10A2A / G A .31 .92 .26 .05 M .07 .98 C .05 .88 .05 .82 .06 .78 C .09 .72 .27 .75 .37 .73 C .48 .72 .52 .65 .52 .58 C .52 .42 .38 .19 .26 .02 / a short stem, a level stroke and a tail that falls to the lower left, like the letter S with corners
10A2B / G A .50 .94 .28 .05 M .55 .98 C .43 .65 .33 .35 .28 .04 M .02 .66 C .14 .70 .27 .71 .45 .71 / a leaning stem with an arm to the left
10A2C / G A .31 .95 .27 .05 M .02 .89 C .14 .94 .23 .95 .33 .95 C .49 .95 .55 .87 .55 .75 C .55 .52 .38 .23 .25 .04 / like the digit 7 with a rounded corner
10A2D / G A .58 .94 .66 .05 M .06 .03 C .17 .31 .25 .62 .30 .90 C .42 .94 .54 .95 .63 .95 C .78 .95 .85 .88 .85 .75 C .85 .54 .75 .27 .66 .03 / a gate: two leaning stems joined by a bar on top
10A2E / G A .40 .94 .09 .05 M .13 .51 C .08 .58 .06 .64 .06 .69 C .06 .85 .19 .94 .40 .94 C .62 .94 .74 .82 .74 .65 C .74 .54 .69 .45 .62 .37 M .43 .94 C .40 .58 .29 .23 .08 .03 / a big arch with a leaning stem that comes down from its middle
10A2F / G A .38 .88 .06 .05 M .18 .97 C .23 .82 .42 .85 .54 .81 C .62 .77 .65 .72 .65 .65 C .65 .53 .55 .45 .41 .45 L .32 .45 M .28 .64 C .34 .42 .23 .19 .05 .03 / like the letter P with an open bowl: a bow at the upper right and a bent tail from its lower end
10A30 / G A .38 .94 .36 .05 M .10 .97 C .17 .92 .18 .85 .18 .77 C .18 .67 .12 .59 .05 .55 C .17 .52 .31 .52 .45 .52 M .62 .98 C .51 .65 .42 .35 .36 .03 / like the digit 4 with a small bent stroke instead of its slanted arm
10A31 / G A .29 .94 .27 .05 M .15 .56 C .08 .63 .06 .69 .06 .75 C .06 .88 .15 .94 .28 .94 C .45 .94 .54 .85 .54 .73 C .54 .46 .11 .38 .11 .16 C .11 .08 .17 .03 .27 .03 C .35 .03 .42 .05 .48 .08 / like the digit 2 with a hook at its top
10A32 / G A .28 .94 .34 .05 M .13 .56 C .08 .62 .06 .68 .06 .75 C .06 .87 .15 .94 .28 .94 C .46 .94 .54 .82 .54 .65 C .54 .44 .45 .23 .34 .05 M .70 .98 C .63 .77 .58 .62 .51 .39 M .52 .49 C .73 .46 .85 .37 .85 .22 C .85 .15 .82 .08 .77 .02 / an arch that starts with a hook at the left and comes down as a leaning stem, with a bent arm to the right and a second stroke that rises to the upper right
10A33 / G W .7 A .31 .88 .45 .05 M .20 .98 C .09 .73 .05 .54 .05 .46 C .05 .35 .12 .32 .23 .32 C .35 .32 .46 .34 .58 .38 M .27 .72 C .34 .74 .38 .75 .45 .75 C .58 .75 .62 .67 .62 .58 C .62 .38 .55 .19 .45 .01 / a leaning stroke that turns into a bar to the right, and a hook over it that comes down as a stem
10A34 / G A .38 .88 .10 .05 M .03 .75 C .27 .75 .46 .85 .60 .95 L .10 .01 / like the digit 7 with a bent bar
10A35 / G A .32 .94 .25 .05 M .02 .88 C .14 .93 .23 .94 .32 .94 C .48 .94 .54 .86 .54 .73 C .54 .48 .40 .23 .25 .02 M .51 .43 C .73 .42 .81 .52 .81 .64 C .81 .73 .78 .79 .79 .87 C .79 .91 .81 .95 .82 .98 / like the digit 7 with a rounded corner, with a small arm at the right that turns up
10A40 / G M .31 .97 C .26 .65 .17 .31 .06 .03 / the number 1: one leaning stroke
10A41 / G M .31 .97 C .26 .65 .17 .31 .06 .03 M .28 .82 C .26 .73 .26 .69 .26 .67 C .26 .54 .34 .45 .48 .45 C .63 .45 .71 .56 .71 .75 C .71 .85 .69 .92 .67 .98 / the number 2: a leaning stroke with a cup at its right, like the Greek letter mu
10A42 / G M .31 .97 C .26 .65 .17 .31 .06 .03 M .28 .84 C .26 .69 .26 .45 .46 .45 C .62 .45 .66 .62 .69 .97 M .68 .81 C .65 .58 .69 .45 .85 .45 C .98 .45 1.05 .58 1.05 .75 C 1.05 .85 1.03 .92 1.01 .98 / the number 3: a leaning stroke with two cups at its right
10A43 / G M .05 .10 C .27 .38 .54 .69 .82 .94 M .07 .65 C .31 .50 .50 .31 .65 .03 / the number 4: a cross like the letter X
10A44 / G M .05 .68 C .08 .75 .17 .79 .27 .79 C .44 .79 .52 .69 .52 .53 C .52 .31 .38 .13 .24 .03 / the number 10: an arch that comes down at the right and ends at the lower left
10A45 / G M .02 .76 C .09 .79 .15 .80 .23 .80 C .37 .80 .45 .74 .45 .65 C .45 .52 .32 .44 .15 .43 L .31 .42 C .48 .42 .55 .36 .55 .26 C .55 .15 .46 .08 .34 .05 / the number 20: like the digit 3
10A46 / G M .07 .51 C .15 .60 .23 .70 .28 .82 C .29 .42 .19 .19 .06 .02 / the number 100: a leaning stem with a short stroke back to the left from its top
10A47 / G O .18 .62 .13 .13 M .31 .58 C .31 .38 .12 .31 .12 .15 C .12 .07 .19 .04 .31 .04 C .46 .04 .60 .05 .72 .08 M .12 .51 C .18 .43 .31 .43 .42 .43 C .60 .43 .70 .45 .71 .52 C .72 .62 .71 .73 .68 .85 / the number 1000: a ring with a tail that ends in a bar on the line, and an arm to the right that turns up
10A48 / G M .64 .97 C .57 .65 .49 .31 .40 .03 M .05 .17 C .19 .31 .35 .44 .55 .58 / one half: a leaning stroke with a second stroke that falls to the left from its middle
10A50 / G D .08 .92 1.2 / a dot high up
10A51 / G W .5 O .18 .58 .13 .13 / a small ring at half height
10A52 / G O .30 .54 .25 .24 / a ring at half height
10A53 / G M .79 .88 C .69 .93 .58 .94 .46 .94 C .19 .94 .06 .77 .06 .52 C .06 .23 .19 .06 .48 .06 C .62 .06 .75 .08 .88 .13 M .06 .52 C .38 .58 .69 .56 .95 .52 / a big half ring open to the right with a bar from its middle, like the letter E
10A54 / G W .1 O .46 .52 .44 .41 M .25 .72 C .34 .78 .45 .77 .46 .63 C .47 .51 .43 .38 .48 .31 C .55 .24 .65 .29 .70 .36 M .20 .20 C .18 .38 .19 .51 .34 .52 C .50 .54 .65 .55 .90 .55 / a lucky sign: a ring that holds a cross with four bent arms
10A55 / G W .1 O .37 .94 .12 .12 O .80 .91 .12 .12 O .10 .55 .12 .12 O .55 .54 .12 .12 O .98 .50 .12 .12 O .23 .18 .12 .12 O .67 .15 .12 .12 / a lotus: six small rings around a seventh
10A56 / G M .30 .97 C .25 .65 .17 .31 .06 .03 / one leaning stroke
10A57 / G M .28 .97 C .24 .65 .15 .31 .05 .03 M .52 .97 C .48 .65 .39 .31 .28 .03 / two leaning strokes side by side
10A58 / G M .05 .56 C .15 .63 .32 .65 .42 .58 C .52 .51 .62 .51 .71 .58 C .81 .65 .92 .63 1.00 .58 C 1.09 .52 1.23 .54 1.36 .60 M .02 .30 C .12 .37 .29 .39 .39 .32 C .49 .25 .58 .25 .68 .32 C .78 .39 .89 .37 .97 .32 C 1.06 .25 1.20 .28 1.33 .34 / two wavy lines, one over the other
""")
MARKS_ = {
    0x10A01: ("mid", "M .13 .44 L -.13 -.44", "the vowel i: a long leaning stroke across the letter"),
    0x10A02: ("bot", "M .0 .14 C -.04 .04 -.12 -.1 -.25 -.1 C -.36 -.1 -.42 -.04 -.42 .03 C -.42 .11 -.35 .15 -.27 .15 C -.17 .15 -.1 .09 -.05 .03", "the vowel u: a small ring at the left of the foot"),
    0x10A03: ("bot", "W .5 M .18 .34 C .02 .37 -.12 .35 -.12 .26 C -.12 .15 .22 .23 .22 .09 C .22 -.02 .04 -.01 -.18 -.02", "the vowel r: a small S across the foot"),
    0x10A05: ("top", "M -.04 .02 L .16 .3", "the vowel e: a short leaning stroke above"),
    0x10A06: ("bot", "M -.34 .34 L .17 .59", "the vowel o: a short rising stroke at the left of the stem"),
    0x10A0C: ("right", "M -.2 -.24 C -.02 -.24 .0 -.42 -.05 -.6", "the sign for a long vowel: a small hook at the lower right"),
    0x10A0D: ("bot", "W .3 O -.18 -.21 .17 .16 O .18 -.21 .17 .16", "a sign below: two rings that touch, like a lying digit 8"),
    0x10A0E: ("bot", "M 0 .14 C .16 .15 .26 .08 .26 -.01 C .26 -.12 .14 -.17 .0 -.17 C -.14 -.17 -.26 -.11 -.34 -.03", "the nasal sign: a bow from the foot that sweeps to the left"),
    0x10A0F: ("top", "D -.16 .12 1.2 D .16 .12 1.2", "a breath after the vowel: two dots above"),
    0x10A38: ("top", "M -.32 .1 L .32 .1", "a bar above that changes the letter"),
    0x10A39: ("bot", "M 0 .14 C .1 .24 .24 .28 .4 .24", "a small bent stroke to the right from the foot, which changes the letter"),
    0x10A3A: ("bot", "D 0 -.12 1.2", "a dot below that changes the letter"),
    0x10A3F: ("bot", "M -.2 -.22 L .2 -.22 M 0 -.04 L 0 -.4", "the sign that joins two letters: a small cross below, seen when no joined form is drawn"),
}
INSIDE = {0x10A11: (0.48, .56), 0x10A12: (0.2, .56), 0x10A13: (0.2, .56), 0x10A15: (0.1, .56), 0x10A16: (0.3, .56), 0x10A17: (0.2, .56), 0x10A19: (0.56, .56), 0x10A1A: (0.2, .56), 0x10A1B: (0.37, .56), 0x10A1C: (0.3, .56), 0x10A1D: (0.06, .56), 0x10A1E: (0.33, .56), 0x10A1F: (0.4, .56), 0x10A20: (0.18, .56), 0x10A21: (0.6, .56), 0x10A22: (0.27, .56), 0x10A24: (0.65, .56), 0x10A25: (0.65, .56), 0x10A26: (0.17, .56), 0x10A27: (0.06, .56), 0x10A28: (0.43, .56), 0x10A29: (0.7, .56), 0x10A2A: (0.28, .56), 0x10A2B: (0.26, .56), 0x10A2C: (0.3, .56), 0x10A2D: (0.58, .56), 0x10A2E: (0.23, .56), 0x10A2F: (0.18, .56), 0x10A30: (0.4, .56), 0x10A32: (0.3, .56), 0x10A33: (0.5, .56), 0x10A34: (0.22, .56), 0x10A35: (0.2, .56), 0x10A10: (0.32, .56)}      # where the vowel i crosses each letter
ABOUT = "Kharoshthi runs from right to left. Its letters are leaning strokes with hooks and bows and are as tall as capitals. Vowel signs are short strokes across, over or at the foot of the letter."
alphabet(globals(), FORMS, words=NOTES, bold=0.8, high=0.95, depth=0.35, marks=MARKS_, inside=INSIDE, stack=(0x10A3F, [0x10A28, 0x10A29, 0x10A2A, 0x10A2B, 0x10A2C], 0.5), pairs=lambda a, b: False)
LETTERS, MARKS, anchors, zone = globals()["LETTERS"], globals()["MARKS"], globals()["anchors"], globals()["zone"]      # made by alphabet() above

# letters that join into one shape of their own: the letters as typed, and the drawing
LIGS_ = {
    (0x10A10, 0x10A3F, 0x10A2E): "G A .34 .88 .22 .04 M .13 1.00 C .08 .94 .06 .88 .06 .82 C .06 .68 .17 .60 .34 .60 C .52 .60 .62 .68 .62 .85 C .62 .92 .60 .97 .57 1.02 M .34 .60 C .36 .38 .32 .19 .22 .01",
    (0x10A10, 0x10A3F, 0x10A1F): "G A .31 .95 .15 -.34 M .17 .57 C .11 .62 .09 .68 .09 .75 C .09 .87 .18 .95 .31 .95 C .48 .95 .56 .84 .56 .67 C .56 .48 .50 .31 .43 .12 M .55 .48 C .77 .45 .88 .36 .88 .21 C .88 .13 .85 .07 .80 .02 M .18 .33 C .09 .31 .06 .25 .06 .21 C .06 .13 .12 .11 .25 .11 C .32 .11 .37 .12 .43 .12 C .52 .12 .56 .06 .56 -.02 C .56 -.21 .38 -.32 .12 -.35",
    (0x10A11, 0x10A3F, 0x10A10, 0x10A3F, 0x10A2E): "G W .5 A .38 1.19 .22 .04 M .08 1.00 C .05 .94 .03 .88 .03 .82 C .03 .68 .15 .60 .34 .60 C .53 .60 .65 .68 .65 .85 C .65 .92 .63 .97 .60 1.02 M .34 .60 C .36 .38 .32 .19 .22 .01 M .56 1.21 C .38 1.27 .25 1.21 .25 1.10 C .25 .98 .34 .96 .41 .95 C .48 .92 .46 .85 .40 .79",
    (0x10A17, 0x10A3F, 0x10A19): "G A .42 .96 .06 .04 M .05 .98 C .15 .81 .25 .67 .37 .55 M .58 .99 C .52 .64 .29 .27 .05 .02 M .37 .55 C .42 .52 .50 .51 .55 .51 C .73 .51 .79 .58 .79 .67 C .79 .75 .77 .81 .78 .87 C .79 .92 .85 .95 .92 .96",
    (0x10A1F, 0x10A3F, 0x10A2A): "G A .27 .81 .54 .05 M .07 .99 C .05 .88 .05 .82 .08 .78 C .12 .73 .31 .75 .38 .74 C .49 .72 .52 .65 .52 .58 C .52 .42 .38 .31 .38 .18 C .38 .09 .45 .05 .54 .05 C .63 .05 .68 .10 .71 .16",
    (0x10A1F, 0x10A3F, 0x10A2F): "G A .38 .87 .05 .04 M .11 1.00 C .12 .90 .20 .87 .31 .87 L .46 .87 C .58 .87 .63 .82 .63 .75 C .63 .65 .54 .58 .42 .58 L .25 .58 M .42 .58 C .55 .58 .60 .52 .60 .45 C .60 .34 .52 .28 .38 .28 L .26 .28 M .26 .39 L .26 .28 C .22 .18 .14 .09 .03 .02",
    (0x10A1F, 0x10A3F, 0x10A2C): "G A .46 .81 .31 .05 M .18 .97 C .09 .94 .06 .88 .06 .82 C .06 .73 .14 .70 .27 .70 C .35 .70 .40 .71 .45 .71 C .55 .71 .59 .65 .59 .57 C .59 .31 .17 .33 .17 .14 C .17 .08 .23 .05 .33 .05 C .62 .05 .88 .42 .95 1.01",
    (0x10A24, 0x10A3F, 0x10A12): "G W .7 A .55 .94 .25 -.35 M .58 .99 C .45 .58 .35 .19 .23 -.39 M .50 .71 C .73 .70 .85 .63 .85 .53 C .85 .48 .84 .44 .80 .39 M .12 .46 C .08 .38 .06 .33 .06 .27 C .06 .13 .17 .05 .37 .05 C .60 .05 .72 .12 .72 .24 C .72 .32 .67 .36 .59 .36 C .48 .36 .40 .25 .35 .06",
    (0x10A24, 0x10A3F, 0x10A1F): "G A .54 .94 .15 -.35 M .56 .99 C .46 .69 .37 .42 .31 .11 M .48 .71 C .71 .70 .83 .63 .83 .52 C .83 .46 .81 .42 .78 .38 M .18 .32 C .09 .29 .06 .24 .06 .19 C .06 .12 .12 .09 .25 .10 C .32 .11 .37 .11 .43 .11 C .52 .11 .56 .05 .56 -.04 C .56 -.22 .38 -.32 .12 -.35",
    (0x10A28, 0x10A3F, 0x10A28): "G A .40 .81 .52 .05 M .14 .99 C .08 .88 .06 .82 .06 .75 C .06 .56 .18 .45 .40 .45 C .62 .45 .74 .56 .74 .73 C .74 .79 .72 .85 .67 .90 M .31 .45 C .28 .38 .29 .31 .29 .25 C .29 .12 .38 .05 .52 .05 C .67 .05 .73 .12 .72 .25",
    (0x10A28, 0x10A3F, 0x10A2A): "G A .65 .94 .27 .05 M .85 .82 C .81 .90 .73 .94 .65 .94 C .50 .94 .43 .82 .43 .65 C .43 .48 .46 .38 .46 .23 C .46 .10 .40 .05 .27 .05 C .14 .05 .06 .12 .06 .23 C .06 .29 .08 .34 .10 .38",
    (0x10A2A, 0x10A3F, 0x10A28): "G A .65 .94 .25 .05 M .83 .93 C .77 .95 .74 .96 .69 .96 C .55 .96 .49 .87 .49 .69 C .48 .54 .47 .42 .46 .27 C .45 .12 .38 .05 .25 .05 C .12 .05 .06 .13 .06 .23 C .06 .29 .08 .34 .10 .38 M .22 .70 C .48 .72 .63 .58 .72 .33",
    (0x10A2A, 0x10A3F, 0x10A1F): "G A .27 .85 .59 .04 M .18 .97 C .09 .94 .06 .88 .06 .83 C .06 .75 .14 .71 .27 .71 C .38 .71 .45 .72 .48 .72 C .58 .72 .60 .65 .60 .56 C .60 .31 .46 .10 .27 .10 C .17 .10 .12 .17 .12 .25 C .12 .38 .23 .45 .38 .45 C .58 .45 .66 .35 .66 .23 C .66 .15 .63 .08 .59 .01",
    (0x10A2B, 0x10A3F, 0x10A29): "G W .6 A .50 .94 .37 -.25 M .55 .99 C .45 .69 .35 .38 .27 .03 C .18 .08 .22 .23 .45 .23 C .58 .23 .65 .18 .65 .10 C .65 .02 .58 -.04 .46 -.04 C .57 -.04 .60 -.08 .59 -.14 C .58 -.23 .48 -.27 .37 -.27 C .29 -.27 .24 -.25 .19 -.22 M .02 .66 C .14 .71 .27 .71 .45 .71",
    (0x10A2B, 0x10A3F, 0x10A24): "G A .38 .94 .14 .05 M .40 .98 C .28 .65 .18 .35 .14 .01 M .03 .66 C .15 .70 .27 .71 .38 .71 C .68 .71 .82 .58 .82 .42 C .82 .34 .78 .27 .73 .22",
    (0x10A2D, 0x10A3F, 0x10A24): "G A .31 .95 .32 .05 M .02 .91 C .14 .94 .25 .95 .32 .95 C .46 .95 .51 .87 .51 .73 C .51 .48 .43 .23 .32 .01 M .51 .59 C .71 .58 .83 .53 .83 .41 C .83 .35 .80 .30 .75 .25",
    (0x10A2F, 0x10A3F, 0x10A24): "G A .32 .88 .06 .04 M .09 .98 C .13 .87 .27 .86 .42 .83 C .54 .81 .58 .77 .58 .71 C .58 .59 .48 .53 .32 .53 L .22 .53 M .20 .63 C .23 .42 .15 .23 .06 .00 M .20 .33 C .42 .35 .52 .28 .52 .19 C .52 .12 .48 .06 .45 .01",
    (0x10A2F, 0x10A3F, 0x10A1F): "G A .32 .95 .26 .05 M .02 .89 C .15 .94 .25 .95 .34 .95 C .48 .95 .54 .87 .54 .73 C .54 .48 .40 .23 .25 .02 M .13 .50 C .35 .52 .58 .52 .82 .51",
    (0x10A2F, 0x10A3F, 0x10A20): "G A .32 .95 .26 .05 M .02 .89 C .15 .94 .25 .95 .34 .95 C .48 .95 .54 .87 .54 .73 C .54 .48 .40 .23 .25 .02 M .13 .50 C .35 .52 .50 .52 .65 .52 C .86 .52 .92 .58 1.04 .98",
    (0x10A2F, 0x10A3F, 0x10A29): "G W .7 A .92 1.08 .25 -.07 M .68 1.21 C .72 1.08 .88 1.08 1.02 1.05 C 1.12 1.02 1.17 .96 1.17 .88 C 1.17 .75 1.05 .66 .82 .66 M .79 .84 C .85 .58 .65 .19 .33 .14 M .44 .42 C .56 .36 .54 .23 .46 .15 C .48 .00 .37 -.07 .25 -.07 C .12 -.07 .06 .02 .06 .15",
    (0x10A28, 0x10A02): "G A .38 .94 .22 .05 M .38 .99 C .44 .92 .46 .82 .46 .75 C .46 .46 .06 .38 .06 .15 C .06 .06 .14 .03 .22 .03 L .33 .05",
    (0x10A31, 0x10A01): "G A .32 .94 .30 .05 M .18 .56 C .11 .63 .09 .69 .09 .75 C .09 .88 .18 .94 .32 .94 C .48 .94 .57 .85 .57 .73 C .57 .46 .14 .38 .14 .16 C .14 .08 .20 .03 .30 .03 C .38 .03 .45 .05 .51 .08 M .02 .41 C .27 .42 .50 .46 .69 .52",
    (0x10A31, 0x10A05): "G A .28 .94 .27 .05 M .15 .56 C .08 .63 .06 .69 .06 .75 C .06 .88 .15 .94 .28 .94 C .45 .94 .54 .85 .54 .73 C .54 .46 .11 .38 .11 .16 C .11 .08 .17 .03 .27 .03 C .35 .03 .42 .05 .48 .08 M .45 .49 C .58 .49 .68 .52 .78 .55",
    (0x10A23, 0x10A05): "G A .25 .94 .18 .05 M .42 .95 C .35 .96 .31 .96 .27 .96 C .12 .96 .06 .89 .06 .80 C .06 .62 .31 .67 .31 .44 C .31 .31 .25 .15 .18 .03 M .31 .49 C .46 .49 .60 .52 .72 .55",
    (0x10A00, 0x10A05): "G A .28 .94 .34 .05 M .13 .56 C .08 .62 .06 .68 .06 .75 C .06 .87 .15 .94 .28 .94 C .46 .94 .54 .82 .54 .65 C .54 .44 .45 .23 .34 .05 M .52 .49 C .69 .49 .83 .52 .94 .55",
    (0x10A24, 0x10A06): "G A .38 .88 .06 .05 M .32 .97 C .20 .65 .11 .35 .06 .04 M .25 .71 C .50 .68 .61 .58 .61 .42 C .61 .35 .58 .28 .53 .22 M .41 .67 L .33 .21",
    (0x10A25, 0x10A06): "G A .40 .94 .14 .05 M .40 .97 C .28 .65 .18 .35 .14 .04 M .03 .65 C .15 .71 .27 .71 .32 .71 C .58 .71 .69 .58 .69 .42 C .69 .35 .67 .28 .62 .22 M .46 .67 L .39 .21",
    (0x10A29, 0x10A06): "G A .52 .94 .06 .05 M .05 .03 C .25 .31 .40 .65 .52 .97 C .54 .62 .65 .27 .80 .03 M .48 .77 L .41 .21",
    (0x10A2D, 0x10A06): "G A .58 .94 .66 .05 M .06 .03 C .17 .31 .25 .62 .30 .90 C .42 .94 .54 .95 .63 .95 C .78 .95 .85 .88 .85 .75 C .85 .54 .75 .27 .66 .03 M .55 .93 L .48 .33",
    (0x10A28, 0x10A06): "G A .40 .81 .40 .46 M .14 .98 C .08 .88 .06 .81 .06 .73 C .06 .55 .18 .46 .40 .46 C .62 .46 .74 .56 .74 .72 C .74 .79 .72 .85 .66 .89 M .43 .45 L .15 .16",
    (0x10A28, 0x10A05): "G A .40 .81 .40 .46 M .14 .98 C .08 .88 .06 .81 .06 .73 C .06 .55 .18 .46 .40 .46 C .62 .46 .74 .56 .74 .72 C .74 .79 .72 .85 .66 .89 M .47 .83 L .38 .47",
    (0x10A24, 0x10A05): "G A .38 .88 .06 .05 M .32 .97 C .20 .65 .11 .35 .06 .04 M .25 .71 C .50 .68 .61 .58 .61 .42 C .61 .35 .58 .28 .53 .22 M .51 1.02 L .46 .67",
    (0x10A23, 0x10A01): "G A .25 .94 .18 .05 M .41 .95 C .35 .96 .31 .96 .27 .96 C .12 .96 .06 .89 .06 .80 C .06 .62 .31 .67 .31 .44 C .31 .31 .25 .15 .18 .03 M -.05 .41 L .60 .51",
    (0x10A00, 0x10A01): "G A .31 .94 .34 .05 M .13 .56 C .08 .62 .06 .68 .06 .75 C .06 .87 .15 .94 .28 .94 C .46 .94 .54 .82 .54 .65 C .54 .44 .45 .23 .34 .05 M .10 .43 L .76 .52",
}
_zone, _anchors, _plain = zone, anchors, next(n for n, (u, _) in LETTERS.items() if u and " A " not in FORMS[u] and " T " not in f" {FORMS[u]}")
zone = lambda n, P: _zone(_plain if n in LIGNAMES else n, P)


def anchors(n, P, st, given):
    out = _anchors(_plain if n in LIGNAMES else n, P, st, given); m = re.search(r"(?:^|\s)A (\S+) (\S+) (\S+) (\S+)", LIGNAMES.get(n, ""))
    if m:
        g = Grid(K(P, P.cap * 0.95)); far = P.W / 2 + P.xh * 0.12; a, b, c, d = map(float, m.groups()); out.update(top=(g.x(a), g.y(b) + far), bot=(g.x(c), g.y(d) - far)); out["low"] = out["bot"]
    return out


LIGNAMES = {"_".join(f"uni{u:04X}" for u in s): t for s, t in LIGS_.items()}
for _s, _t in LIGS_.items():
    LETTERS["_".join(f"uni{u:04X}" for u in _s)] = (None, lambda P, t=_t: (draw(K(P, P.cap * 0.95), t, 0.8), {}))
FEATURES = "feature akhn {\n" + "".join(" sub " + " ".join(f"uni{u:04X}" for u in s) + " by " + "_".join(f"uni{u:04X}" for u in s) + ";\n" for s in sorted(LIGS_, key=len, reverse=True)) + "} akhn;\n" + globals().get("FEATURES", "")
from alphabet import Mark
LOW_ = {      # a letter that is joined at the foot of the one before it; the foot is at 0 .14
    0x10A28: "M -.18 .42 C -.28 .26 -.24 .08 .0 .1 L .2 .13",
    0x10A29: "W .5 M 0 .14 C .22 .14 .24 -.06 -.06 -.07 C .28 -.08 .26 -.42 -.24 -.37",
    0x10A2A: "M 0 .14 C -.12 0 -.08 -.12 .06 -.12 C .15 -.12 .25 -.11 .34 -.07",
    0x10A2B: "M -.17 .42 C .0 .46 .16 .32 .26 .1",
    0x10A2C: "M 0 .14 C -.11 0 -.09 -.15 .08 -.15 C .22 -.15 .32 0 .36 .18",
}
for _u, _t in LOW_.items():
    MARKS[f"uni{_u:04X}.low"] = (None, "low", lambda P, t=_t: draw(Mark(P), t, 0.75))
METRICS = (1210, -480)
_l = [chr(u) for u in FORMS]
_words = " ".join("".join(_l[(i * a + b) % len(_l)] for a, b in ((1, 0), (7, 3), (5, 1), (3, 2))[:2 + i % 3]) for i in range(len(_l)))
_m = [chr(u) for u in MARKS_]; _c = [chr(u) for u in range(0x10A10, 0x10A36) if u in FORMS]; _words += " " + " ".join(l + m for l in _c for m in _m) + " " + " ".join(l + chr(0x10A3F) + chr(v) for l in _c for v in (0x10A28, 0x10A29, 0x10A2A, 0x10A2B, 0x10A2C))
_words += " " + " ".join("".join(map(chr, s)) + m for s in LIGS_ for m in ("", *_m[:3]))
QA = dict(
    code="Khar", ocr=None, letters=[c for c in _l if c not in ""], words=_words, ref="𐨐", marks=_m, joined=False,
    trusted=["npm/noto-sans-kharoshthi"], pointed=_words, room=(-800, 1530), under=0.7, touch="[𐨁𐨂𐨃𐨅𐨆𐨌𐨎𐨹𐨿]")
GALLERY = ("Central Asia", None, None)
ACCEPTED = {"a sharp corner in bold, drawn like the corners of Arbux Sans's Z, N and M": "𐩆𐨯", "where two strokes meet": "𐨲𐩇", "small second and joined letters: a corner or a curl where two strokes meet, looked at one by one": "uni10A2F_uni10A3F_uni10A24".split()}      # looked at zoomed in (qa_zoom.py)
