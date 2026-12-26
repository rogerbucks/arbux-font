"""Arbux Miao: original drawings for the A-Hmao, Lipo and other languages of Yunnan and Guizhou, in the script Samuel Pollard made around 1905. A preview until native readers approve it.

Plain geometric capitals, with small signs beside them for vowels. Drawn with tools/alphabet.py. What every character must look like: docs/scripts/miao.txt.
"""
import skia
from skeleton import Dot
from alphabet import alphabet, table

SCRIPT = dict(tag="plrd", lang="hmd-Plrd")
GALLERY = ("East Asia", "A-Hmao and other languages of south-west China (the Pollard script)", None)
FORMS, NOTES = table("""
16F00 / G M .5 .94 L .5 .06 L .06 .06 / a stem with a foot to the left
16F01 / G M .5 .94 L .5 .06 L .06 .06 M 0.5 0.645 L 0.39 0.645 h 0.24 0.5 v 0.39 0.355 L 0.5 0.355 / a stem with a foot to the left, and a half ring on the left side of its stem
16F02 / G M .06 .06 L .62 .06 M .48 .94 L .48 .06 / a stem on a foot that is longer on the left
16F03 / G O .22 .22 .16 .16 M .22 .06 L .64 .06 L .64 .94 / a stem with a foot to the left that ends in a ring
16F04 / G M .06 .94 L .2 .94 h .62 .5 v .2 .06 L .06 .06 / like the letter C turned round, with flat ends
16F05 / G M .06 .94 L .22 .94 h .68 .5 v .22 .06 L .06 .06 O .5 .5 .18 .15 / like the letter C turned round, with a ring inside that touches the bow
16F06 / G M .06 .06 L .06 .24 v .5 .62 h .94 .24 L .94 .06 / a wide arch, lower than the other letters
16F07 / G M .06 .06 L .06 .94 L .5 .94 / a stem with a bar at the top to the right
16F08 / G M .08 .94 L .46 .06 L .84 .94 / like the letter V
16F09 / G M .16 .94 L .54 .06 L .92 .94 M 0.29 0.645 L 0.21 0.645 h 0.06 0.5 v 0.21 0.355 L 0.41 0.355 / like the letter V, with a half ring on the left side
16F0A / G M .06 .94 L .72 .94 M .39 .94 L .39 .06 / like the letter T
16F0B / G M .06 .94 L .72 .94 M .39 .94 L .39 .06 M 0.39 0.645 L 0.28 0.645 h 0.13 0.5 v 0.28 0.355 L 0.39 0.355 / like the letter T, with a half ring on the left side of its stem
16F0C / G M .06 .94 L .76 .94 L .76 .62 M .4 .94 L .4 .06 / like the letter T with a short drop at the right end of the bar
16F0D / G M .06 .94 L .72 .94 M .39 .94 L .39 .06 M .22 .06 L .56 .06 / like the letter I with a wide bar on top and a narrow one below
16F0E / G M .06 .94 L .72 .94 M .39 .94 L .39 .06 L .72 .06 / like the letter T with a foot to the right
16F0F / G M .06 .94 L .72 .94 M .39 .94 L .39 .06 L .72 .06 M 0.39 0.645 L 0.28 0.645 h 0.13 0.5 v 0.28 0.355 L 0.39 0.355 / like the letter T with a foot to the right, and a half ring on the left side of its stem
16F10 / G M 0.66 .94 L 0.50 .94 h 0.06 .5 v 0.50 .06 L 0.66 .06 / like the letter C with flat ends
16F11 / G M 0.86 .94 L 0.70 .94 h 0.26 .5 v 0.70 .06 L 0.86 .06 M 0.27 0.645 L 0.21 0.645 h 0.06 0.5 v 0.21 0.355 L 0.27 0.355 / like the letter C with flat ends, and a half ring on the left side
16F12 / G M 0.74 .94 L 0.58 .94 h 0.14 .5 v 0.58 .06 L 0.74 .06 M .06 .94 L .6 .94 / like the letter C whose top bar runs on to the left
16F13 / G M .06 .62 L .06 .44 v .5 .06 h .94 .44 L .94 .62 / a wide bowl, lower than the other letters
16F14 / G M .54 .94 L .5 .94 h .06 .5 v .5 .06 L .68 .06 O .54 .76 .18 .18 / like the letter C whose top end curls into a ring
16F15 / G M .74 .94 L .7 .94 h .26 .5 v .7 .06 L .88 .06 O .74 .76 .18 .18 M 0.27 0.645 L 0.21 0.645 h 0.06 0.5 v 0.21 0.355 L 0.27 0.355 / like the letter C whose top end curls into a ring, and a half ring on the left side
16F16 / G M .06 .94 L .06 .06 L .5 .06 / like the letter L
16F17 / G M .24 .94 L .24 .06 L .68 .06 M 0.24 0.645 L 0.13 0.645 h -0.02 0.5 v 0.13 0.355 L 0.24 0.355 / like the letter L, with a half ring on the left side of its stem
16F18 / G M .06 .94 L .06 .06 L .5 .06 O .5 .22 .16 .16 / like the letter L whose foot ends in a ring
16F19 / G M .24 .94 L .24 .06 L .68 .06 O .68 .22 .16 .16 M 0.24 0.645 L 0.13 0.645 h -0.02 0.5 v 0.13 0.355 L 0.24 0.355 / like the letter L whose foot ends in a ring, and a half ring on the left side of its stem
16F1A / G M 0.08 .06 L 0.46 .94 L 0.84 .06 Z / a triangle that stands on its base
16F1B / G M 0.18 .06 L 0.56 .94 L 0.94 .06 Z M 0.433 0.645 L 0.21 0.645 h 0.06 0.5 v 0.21 0.355 L 0.307 0.355 / a triangle that stands on its base, with a half ring on the left side
16F1C / G M 0.08 .06 L 0.46 .94 L 0.84 .06 Z M .21 .36 L .71 .36 / a triangle that stands on its base, with a bar inside
16F1D / G M 0.18 .06 L 0.56 .94 L 0.94 .06 Z M .31 .36 L .81 .36 M 0.433 0.645 L 0.21 0.645 h 0.06 0.5 v 0.21 0.355 L 0.307 0.355 / a triangle that stands on its base, with a bar inside and a half ring on the left side
16F1E / G M .06 .94 L .5 .94 L .5 .06 L .06 .06 / a square bracket open on the left
16F1F / G M .06 .94 L .5 .94 L .5 .06 L .06 .06 M 0.5 0.645 L 0.39 0.645 h 0.24 0.5 v 0.39 0.355 L 0.5 0.355 / a square bracket open on the left, with a half ring on the left side of its stem
16F20 / G M .06 .94 L .7 .94 M .5 .94 L .5 .06 L .06 .06 / a square bracket open on the left, whose top bar runs on to the right
16F21 / G M .06 .94 L .72 .94 M .39 .94 L .39 .06 L .06 .06 / like the letter T with a foot to the left
16F22 / G M .06 .94 L .72 .94 M .39 .94 L .39 .06 L .06 .06 M 0.39 0.645 L 0.28 0.645 h 0.13 0.5 v 0.28 0.355 L 0.39 0.355 / like the letter T with a foot to the left, and a half ring on the left side of its stem
16F23 / G M .66 .94 L .5 .94 h .06 .5 v .5 .06 L .54 .06 O .54 .24 .18 .18 / like the letter C whose foot curls into a ring
16F24 / G M .86 .94 L .7 .94 h .26 .5 v .7 .06 L .74 .06 O .74 .24 .18 .18 M 0.27 0.645 L 0.21 0.645 h 0.06 0.5 v 0.21 0.355 L 0.27 0.355 / like the letter C whose foot curls into a ring, and a half ring on the left side
16F25 / G M .06 .66 L .06 .46 v .5 .06 h .94 .46 L .94 .54 O .77 .54 .17 .16 / a wide bowl whose right end curls into a ring, lower than the other letters
16F26 / G M .06 .94 L .5 .94 L .5 .06 / a stem with a bar at the top to the left
16F27 / G O .22 .78 .16 .16 M .22 .94 L .64 .94 L .64 .06 / a stem with a bar at the top to the left that ends in a ring
16F28 / G M .06 .94 L .06 .06 / a plain stem
16F29 / G M .24 .94 L .24 .06 M 0.24 0.645 L 0.13 0.645 h -0.02 0.5 v 0.13 0.355 L 0.24 0.355 / a stem with a half ring on its left side
16F2A / G M .06 .94 L .39 .94 L .39 .06 M .06 .06 L .72 .06 / like the digit 1: a stem on a wide foot, with a bar at the top to the left
16F2B / G M .06 .94 L .39 .94 L .39 .06 M .06 .06 L .72 .06 M 0.39 0.645 L 0.28 0.645 h 0.13 0.5 v 0.28 0.355 L 0.39 0.355 / a stem on a wide foot, with a bar at the top to the left and a half ring on the left side of its stem
16F2C / G M 0.66 .79 C 0.60 .89 0.50 .94 0.40 .94 h 0.09 .73 v 0.38 .51 L 0.50 .51 M 0.38 .51 h 0.06 .29 v 0.40 .06 C 0.53 .06 0.63 .12 0.69 .22 / like the digit 3 turned round
16F2D / G M 0.84 .79 C 0.78 .89 0.68 .94 0.58 .94 h 0.27 .73 v 0.56 .51 L 0.68 .51 M 0.56 .51 h 0.24 .29 v 0.58 .06 C 0.71 .06 0.81 .12 0.87 .22 M .27 .64 L .21 .64 h .06 .5 v .21 .36 L .25 .36 / like the digit 3 turned round, with a half ring on the left side
16F2E / G M .5 .94 L .06 .94 L .06 .06 L .5 .06 / a square bracket open on the right
16F2F / G M .68 .94 L .24 .94 L .24 .06 L .68 .06 M 0.24 0.645 L 0.13 0.645 h -0.02 0.5 v 0.13 0.355 L 0.24 0.355 / a square bracket open on the right, with a half ring on the left side of its stem
16F30 / G M .06 .94 L .7 .94 M .24 .94 L .24 .06 L .7 .06 / a square bracket open on the right, whose top bar runs on to the left
16F31 / G M .54 .62 L .54 .94 L .06 .94 L .06 .06 L .54 .06 / a square bracket open on the right, with a short drop at the end of the top bar
16F32 / G M .72 .94 L .39 .94 L .39 .06 M .06 .06 L .72 .06 / a stem on a wide foot, with a bar at the top to the right
16F33 / G M .5 .94 L .5 .3 v .27 .06 C .17 .06 .1 .12 .07 .21 / like the letter J
16F34 / G M .06 .94 L .54 .94 C .54 .6 .44 .3 .26 .06 / like the digit 7 with a bent stem
16F35 / G =R / like the letter R
16F36 / G =R M 0.06 0.645 L -0.05 0.645 h -0.2 0.5 v -0.05 0.355 L 0.06 0.355 / like the letter R, with a half ring on the left side of its stem
16F37 / G M .28 .94 L .28 .06 M .06 .64 L .52 .64 / a cross with a long stem and the bar above the middle
16F38 / G M .32 .94 L .32 .06 M .06 .72 L .58 .72 M 0.32 0.525 L 0.21 0.525 h 0.06 0.38 v 0.21 0.235 L 0.32 0.235 / a cross with a long stem and the bar above the middle, and a half ring below the bar on the left
16F39 / G M .28 .94 L .28 .06 L .5 .06 M .06 .64 L .52 .64 / like the small letter t with a square foot to the right
16F3A / G =S / like the letter S
16F3B / G M .1 .94 L .64 .94 L .32 .56 L .4 .56 h .68 .31 v .37 .06 C .22 .06 .12 .12 .06 .22 / like the digit 3 with a flat top
16F3C / G M .1 .94 L .64 .94 L .28 .56 C .52 .52 .68 .44 .68 .28 v .37 .06 C .22 .06 .12 .12 .06 .22 M .55 .83 C .76 .83 .76 .5 .54 .48 / like the digit 3 with a flat top, and a half ring on the right side
16F3D / G M 0.08 .06 L 0.46 .94 L 0.84 .06 / like the letter V upside down
16F3E / G M 0.18 .06 L 0.56 .94 L 0.94 .06 M 0.433 0.645 L 0.21 0.645 h 0.06 0.5 v 0.21 0.355 L 0.307 0.355 / like the letter V upside down, with a half ring on the left side
16F3F / G M .06 .86 L .94 .5 L .06 .14 / an open angle that points to the right
16F40 / G M 0.08 .06 L 0.46 .94 L 0.84 .06 M .215 .36 L .705 .36 / like the letter A
16F41 / G M 0.18 .06 L 0.56 .94 L 0.94 .06 M .315 .36 L .805 .36 M 0.433 0.645 L 0.21 0.645 h 0.06 0.5 v 0.21 0.355 L 0.307 0.355 / like the letter A, with a half ring on the left side
16F42 / G M .06 .94 L .06 .38 v .39 .06 h .72 .38 L .72 .94 / like the letter U
16F43 / G =Y / like the letter Y
16F44 / G =Y M 0.26 0.605 L 0.12 0.605 h -0.03 0.46 v 0.12 0.315 L 0.375 0.315 / like the letter Y, with a half ring on the left side
16F45 / G O .22 .22 .16 .16 M .22 .06 L .64 .06 L .64 .94 M 0.64 0.83 L 0.55 0.83 h 0.4 0.7 v 0.55 0.57 L 0.64 0.57 / a stem with a foot to the left that ends in a ring, and a half ring on the left side of its stem
16F46 / G M .5 .94 L .5 .3 v .27 .06 C .17 .06 .1 .12 .07 .21 M 0.5 0.695 L 0.38 0.695 h 0.23 0.55 v 0.38 0.405 L 0.5 0.405 / like the letter J, with a half ring on the left side of its stem
16F47 / G M .72 .94 L .39 .94 L .39 .06 M .06 .06 L .72 .06 M 0.39 0.645 L 0.28 0.645 h 0.13 0.5 v 0.28 0.355 L 0.39 0.355 / a stem on a wide foot, with a bar at the top to the right and a half ring on the left side of its stem
16F48 / G M .06 .94 L .76 .94 M .43 .94 L .43 .06 M .06 1.1 L .06 .78 / like the letter T, with a short upright that crosses the left end of the bar
16F49 / G M .06 .82 L .82 .82 M .43 .94 L .43 .06 M .06 .98 L .06 .66 / a stem crossed near the top by a wide bar, with a short upright at the left end of the bar
16F4A / G M .06 .94 L .76 .94 M .43 .94 L .43 .06 L .76 .06 M .06 1.1 L .06 .78 / like the letter T with a foot to the right, and a short upright that crosses the left end of the bar
16F50 / G M .48 .94 L .44 .94 h .06 .5 v .44 .06 L .48 .06 / like the letter C, narrow, with short flat ends
16F51 / G D .12 .98 1.1 M .14 .98 C .14 .88 .1 .8 .05 .75 / a small sign after the letter: a comma level with the tops of the letters
16F52 / G D .08 .8 1.1 M .06 .8 C .06 .9 .1 .98 .15 1.03 / a small sign after the letter: a comma turned round, level with the tops of the letters
16F53 / G D .12 .28 1.1 M .14 .28 C .14 .18 .1 .1 .05 .05 / a small sign after the letter: a comma on the line
16F54 / G M .05 .045 L .38 .045 / a small sign after the letter: a bar on the line
16F55 / G M .05 .4 L .3 .4 L .3 .215 v .45 .045 h .6 .215 L .6 .4 / a small sign after the letter: a small letter u with a bar at its left tip
16F56 / G M .05 .4 L .05 .215 v .21 .045 h .37 .215 L .37 .4 M .05 .24 L .37 .24 / a small sign after the letter: a small letter u with a bar across the middle
16F57 / G M .05 .4 L .36 .4 M .26 .4 C .1 .32 .1 .045 .32 .045 h .48 .2 / a small sign after the letter: a bar with a hook under it, open to the right
16F58 / G M .05 .4 L .38 .4 M .28 .4 h .13 .17 O .31 .17 .18 .125 / a small sign after the letter: a bar with a ring under it
16F59 / G O .23 .223 .18 .178 / a small sign after the letter: a ring
16F5A / G O .23 .223 .18 .178 M .23 .4 L .6 .4 / a small sign after the letter: a ring with a bar at the top to the right
16F5B / G O .22 .2 .17 .155 M .22 .355 L .22 .52 / a small sign after the letter: a ring with a short stem on top
16F5C / G M .05 .54 L .05 .31 L .25 .31 h .42 .18 v .25 .045 L .05 .045 / a small sign after the letter: a stem that turns into a hook, open on the left
16F5D / G M .42 .36 L .22 .36 h .05 .2 v .22 .045 L .42 .045 / a small sign after the letter: like the letter C with flat ends
16F5E / G M .37 .43 C .34 .48 .29 .5 .22 .5 h .07 .39 v .21 .28 L .3 .28 e 0.06+0 M .21 .28 h .05 .16 v .22 .045 C .3 .045 .36 .07 .39 .12 / a small sign after the letter: like the digit 3 turned round
16F5F / G M .37 .43 C .34 .48 .29 .5 .22 .5 h .07 .39 v .21 .28 L .3 .28 e 0.06+0 M .21 .28 h .05 .16 v .22 .045 C .32 .045 .38 .08 .43 .15 O .58 .175 .15 .13 / a small sign after the letter: like the digit 3 turned round, with a ring at the end
16F60 / G M .42 .5 L .22 .5 h .05 .36 v .22 .22 L .39 .22 L .39 .045 / a small sign after the letter: a bow open on the right, with a short stem below
16F61 / G M .05 .045 L .05 .23 v .21 .4 h .37 .23 L .37 .045 / a small sign after the letter: a small arch
16F62 / G M .05 .045 L .05 .23 v .21 .4 h .37 .23 L .37 .045 L .62 .045 / a small sign after the letter: a small arch with a foot to the right
16F63 / G M .05 .045 L .05 .23 v .21 .4 h .37 .23 L .37 .045 L .7 .045 M .6 .045 C .44 -.05 .44 -.31 .66 -.31 h .82 -.16 / a small sign after the letter: a small arch with a foot to the right, and a hook below the line
16F64 / G M .05 .045 L .05 .23 v .21 .4 h .37 .23 L .37 .045 L .7 .045 M .58 .045 h .45 -.18 O .63 -.18 .18 .125 / a small sign after the letter: a small arch with a foot to the right, and a ring below the line
16F65 / G M .05 .045 L .05 .23 v .2 .4 h .35 .223 O .53 .223 .18 .178 / a small sign after the letter: a small arch that ends in a ring
16F66 / G M .05 .36 L .38 .36 M .05 .085 L .38 .085 / a small sign after the letter: two bars, one above the other
16F67 / G M .05 .045 L .05 .25 v .2 .4 h .35 .25 L .35 .045 M .35 .25 v .5 .4 h .65 .25 L .65 .045 / a small sign after the letter: like the small letter m
16F68 / G M .05 .045 L .05 .25 v .2 .4 h .35 .25 L .35 .195 v .5 .045 h .65 .195 L .65 .4 / a small sign after the letter: a wave: a small arch that runs into a small bowl
16F69 / G M .05 .045 L .05 .23 v .21 .4 h .37 .23 L .37 -.06 O .55 -.06 .18 .125 / a small sign after the letter: a small arch whose right leg ends in a ring on the line
16F6A / G M .05 .4 L .05 .215 v .21 .045 h .37 .215 L .37 .4 / a small sign after the letter: like the small letter u without a foot
16F6B / G M .05 .4 L .05 .215 v .21 .045 h .37 .215 L .37 .4 L .7 .4 / a small sign after the letter: like the small letter u with a bar at the top to the right
16F6C / G M .05 .4 L .05 .215 v .21 .045 h .37 .215 L .37 .4 L .84 .4 M .72 .4 C .56 .32 .56 .045 .78 .045 h .94 .2 / a small sign after the letter: like the small letter u with a bar at the top to the right, and a hook under the bar
16F6D / G M .05 .4 L .05 .215 v .21 .045 h .37 .215 L .37 .4 L .84 .4 M .73 .4 h .58 .17 O .76 .17 .18 .125 / a small sign after the letter: like the small letter u with a bar at the top to the right, and a ring under the bar
16F6E / G M .05 .4 L .05 .195 v .2 .045 h .35 .195 L .35 .4 M .35 .195 v .5 .045 h .65 .195 L .65 .4 / a small sign after the letter: like the small letter w with round bowls
16F6F / G M .05 .4 L .05 .195 v .2 .045 h .35 .195 L .35 .4 M .35 .195 v .5 .045 h .65 .195 L .65 .22 / a small sign after the letter: like the small letter w with round bowls, whose last tip is short
16F70 / G M .05 .4 L .05 .195 v .2 .045 h .35 .195 L .35 .4 O .53 .17 .18 .125 / a small sign after the letter: like the small letter u joined to a ring
16F71 / G M .05 .36 L .25 .36 h .42 .2 v .25 .045 L .05 .045 / a small sign after the letter: like the letter C turned round, with flat ends
16F72 / G O .23 .285 .18 .125 M .41 .285 L .41 .24 v .2 .045 / a small sign after the letter: like the digit 9
16F73 / G M .05 .5 L .25 .5 h .42 .36 v .25 .22 L .08 .22 L .08 .045 / a small sign after the letter: a bow open on the left, with a short stem below
16F74 / G M .42 .54 L .42 .31 L .22 .31 h .05 .18 v .22 .045 L .42 .045 / a small sign after the letter: a stem that turns into a hook, open on the right
16F75 / G M .05 .4 L .36 .4 L .36 .045 / a small sign after the letter: a short stem with a bar at the top to the left
16F76 / G M .05 .23 v .21 .4 h .37 .23 L .37 .045 / a small sign after the letter: a small arch whose left side is short
16F77 / G M .05 .045 L .05 .4 L .36 .4 / a small sign after the letter: a short stem with a bar at the top to the right
16F78 / G M .05 .045 L .05 .23 v .21 .4 h .37 .23 / a small sign after the letter: a small arch whose right side is short
16F79 / G M .05 .4 L .05 .045 / a small sign after the letter: a short stem
16F7A / G M .05 .4 L .05 .215 v .21 .045 h .37 .215 / a small sign after the letter: a small bowl whose right side is short
16F7B / G M .05 .4 L .05 .045 M .36 .4 L .36 .045 / a small sign after the letter: two short stems
16F7C / G O .23 .223 .18 .178 M .41 .223 L .41 -.16 / a small sign after the letter: like the small letter q
16F7D / G M .27 .44 C .12 .4 .05 .31 .05 .2 v .23 .045 h .42 .2 / a small sign after the letter: like the digit 6 whose ring is open at the top
16F7E / G M .27 .48 C .12 .42 .05 .32 .05 .17 O .23 .17 .18 .125 / a small sign after the letter: like the digit 6
16F7F / G M .05 .045 L .05 .5 L .25 .5 h .42 .36 v .25 .22 L .05 .22 / a small sign after the letter: like the letter P
16F80 / G M .05 .4 L .05 .215 v .21 .045 h .37 .215 L .37 .4 D .08 .57+.5 .85 D .34 .57+.5 .85 / a small sign after the letter: like the small letter u with two dots above
16F81 / G M .42 .13 C .36 .07 .3 .045 .23 .045 h .05 .22 v .23 .4 C .42 .4 .44 .26 .28 .21 e 0+1 / a small sign after the letter: like the small letter e whose bar is short
16F82 / G M .05 .4 L .05 .045 L .36 .045 / a small sign after the letter: like the letter L
16F83 / G M .05 .4 L .23 .045 L .41 .4 / a small sign after the letter: like the letter V
16F84 / G M .05 .045 L .23 .4 L .41 .045 / a small sign after the letter: like the letter V upside down
16F85 / G M .05 .54 L .05 .045 L .25 .045 h .42 .18 v .25 .31 L .05 .31 / a small sign after the letter: like the small letter b with a flat foot
16F86 / G M .16 .5 C .08 .46 .05 .4 .05 .34 v .22 .2 L .4 .2 M .4 .5 L .4 .045 / a small sign after the letter: like the digit 4 with a round bowl
16F87 / G M .05 .4 L .05 .195 v .2 .045 h .35 .195 L .35 .25 v .5 .4 h .65 .25 L .65 .045 / a small sign after the letter: a wave: a small bowl that runs into a small arch
16F93 / G M .05 .33 L .285 .33 M .168 .33 L .168 .045 / a small tone letter on the line: like the letter T
16F94 / G W .85 M .065 .335 L .245 .335 L .14 .21 L .165 .21 h .28 .125 v .160 .045 C .11 .045 .075 .06 .05 .09 / a small tone letter on the line: like the digit 3 with a flat top
16F95 / G M .049 .045 L .049 .33 L .19 .18 L .33 .33 L .33 .045 / a small tone letter on the line: like the letter M
16F96 / G M .049 .045 L .049 .33 L .235 .33 / a small tone letter on the line: a short stem with a bar at the top to the right
16F97 / G W .85 M .265 .295 C .245 .33 .21 .345 .165 .345 C .035 .345 .03 .225 .165 .195 C .315 .165 .30 .035 .155 .035 C .108 .035 .07 .055 .049 .09 b 0+1 / a small tone letter on the line: like the letter S
16F98 / G M .049 .33 L .049 .045 L .245 .045 / a small tone letter on the line: like the letter L
16F99 / G W .85 M .130 .355 L .130 .13 C .130 .07 .16 .035 .205 .035 C .235 .035 .255 .04 .27 .055 M .049 .235 L .245 .235 / a small tone letter on the line: like the small letter t
16F9A / G M 0.093 0.076 C 0.032 0.181 0.032 0.357 0.181 0.357 h 0.313 0.225 L 0.313 0.177 v 0.445 0.045 C 0.595 0.045 0.595 0.225 0.533 0.331 / a small tone letter on the line: a wave: a small arch that runs into a small bowl, with leaning ends
16F9B / G M 0.093 0.045 C 0.032 0.181 0.032 0.357 0.181 0.357 h 0.313 0.225 L 0.313 0.045 M 0.313 0.225 v 0.445 0.357 C 0.595 0.357 0.595 0.181 0.533 0.045 / a small tone letter on the line: like the small letter m with leaning ends
16F9C / G W .85 O .19 .130 .095 .095 M .285 .13 C .285 .27 .20 .37 .075 .395 M .22 .275 L .345 .275 / a small tone letter on the line: a ring with a tail that rises to the left, and a short bar to the right
16F9D / G W .85 O .175 .235 .125 .09 M .049 .235 C .049 .12 .10 .04 .195 .02 / a small tone letter on the line: a ring with a tail that falls to the right
16F9E / G W .85 M .315 .03 C .19 .06 .105 .18 .105 .29 v .195 .385 h .285 .29 C .285 .20 .20 .15 .049 .15 / a small tone letter on the line: a loop whose ends cross below
16F9F / G M 0.093 0.357 C 0.032 0.225 0.032 0.045 0.181 0.045 h 0.313 0.177 L 0.313 0.357 M 0.313 0.177 v 0.445 0.045 C 0.595 0.045 0.595 0.225 0.533 0.357 / a small tone letter on the line: like the small letter w with round bowls and leaning ends
""")
MARKS_ = {
    0x16F4F: ("left", "M -.13-.6 .2 L -.13-.6 -.02", "a short upright at the lower left of the letter"),
    0x16F8F: ("right", "M .08 -.16 L .4 -.16 L .4 .16 L .08 .16 Z D .6+1 0 .9", "sets the vowel beside the letter; shown alone, a square with a dot on the right"),
    0x16F90: ("right", "M .08 -.16 L .4 -.16 L .4 .16 L .08 .16 Z D .6+1 .2 .9", "sets the vowel high beside the letter; shown alone, a square with a dot at the top right"),
    0x16F91: ("right", "M .08 -.16 L .4 -.16 L .4 .16 L .08 .16 Z D .24 .37+1 .9", "sets the vowel above the letter; shown alone, a square with a dot above"),
    0x16F92: ("right", "M .08 -.16 L .4 -.16 L .4 .16 L .08 .16 Z D .24 -.37-1 .9", "sets the vowel below the letter; shown alone, a square with a dot below"),
}
ABOUT = "Miao (Pollard) letters are plain shapes as tall as capitals. Vowels are small signs that follow the letter. How high the vowel stands shows the tone."
alphabet(globals(), FORMS, words=NOTES, bold=0.8, depth=0.35, marks=MARKS_, pairs=lambda a, b: False)
LETTERS, MARKS, zone, anchors = (globals()[k] for k in ("LETTERS", "MARKS", "zone", "anchors"))  # alphabet() makes these
METRICS = (1510, -560)
_l = [chr(u) for u in FORMS]
_words = " ".join("".join(_l[(i * a + b) % len(_l)] for a, b in ((1, 0), (7, 3), (5, 1), (3, 2))[:2 + i % 3]) for i in range(len(_l)))

_v = [u for u in FORMS if 0x16F54 <= u <= 0x16F87]


def _thin(f, up=0):                                         # small signs have thinner strokes; up: raised beside the letter, in capital heights
    def g(P):
        st, at = f(P); st = list(st)
        for i, s in enumerate(st):
            if hasattr(s, "wf"):
                s.wf *= 0.76 - 0.0011 * max(0, P.W - 72); s.p.offset(0, up * P.cap)
            else:
                st[i] = Dot(s.x, s.y + up * P.cap, s.r)
        return st, at
    return g


def _hung(f, over):                                         # the sign above or below the letter: moved to the middle, with its edge at 0
    def g(P):
        st = _thin(f)(P)[0]; b = [s.p.computeTightBounds() if hasattr(s, "wf") else skia.Rect.MakeLTRB(s.x - s.r, s.y - s.r, s.x + s.r, s.y + s.r) for s in st]; h = P.W * 0.35
        x = -(min(r.left() for r in b) + max(r.right() for r in b)) / 2; y = h - min(r.top() for r in b) if over else -h - max(r.bottom() for r in b)
        for i, s in enumerate(st):
            if hasattr(s, "wf"):
                s.p.offset(x, y)
            else:
                st[i] = Dot(s.x + x, s.y + y, s.r)
        return st
    return g


for _n, (_u, _f) in list(LETTERS.items()):                   # the tone signs move the vowel: beside the letter, high beside it, over it or under it
    if _u > 0x16F50:
        LETTERS[_n] = (_u, _thin(_f))
    if _u in _v:
        LETTERS[_n + ".mid"] = (None, _thin(_f, 0.29)); LETTERS[_n + ".high"] = (None, _thin(_f, 0.56))
        MARKS[_n + ".top"] = (None, "top", _hung(_f, True)); MARKS[_n + ".bot"] = (None, "bot", _hung(_f, False))
_z, _a = zone, anchors
zone = lambda name, P: _z(name.split(".")[0], P)


def anchors(name, P, st, given):
    at = _a(name.split(".")[0], P, st, given); at["left"] = (min(s.p.computeTightBounds().left() for s in st if hasattr(s, "wf")) - P.W / 2, 0); return at


_g = lambda e: "[" + " ".join(f"uni{u:04X}{e}" for u in _v) + "]"
FEATURES = "".join(f"lookup MOVE{e[1:]} {{ sub {_g('')} by {_g(e)}; }} MOVE{e[1:]};\n" for e in (".mid", ".high", ".top", ".bot"))
FEATURES += "feature ccmp {\n lookup PLACE {\n" + "".join(f"  sub uni{u:04X} uni{t} by uni{u:04X}{e};\n" for u in _v for t, e in (("16F8F", ".mid"), ("16F90", ".high"), ("16F91", ".top"), ("16F92", ".bot"))) + " } PLACE;\n"
FEATURES += "".join(f" lookup PAIR{e[1:]} {{ sub {_g('')}' lookup MOVE{e[1:]} {_g(e)}; }} PAIR{e[1:]};\n" for e in (".mid", ".high", ".top", ".bot")) + "} ccmp;\n"      # two vowels before one tone sign move together
_m = [chr(u) for u in MARKS_]; _c, _s = [c for c in _l if c < "𖽋"], [chr(u) for u in _v]
_words = " ".join(_c[i] + _s[i * 7 % len(_s)] + _c[(i * 11 + 5) % len(_c)] + _s[(i * 5 + 3) % len(_s)] for i in range(len(_c))) + " " + " ".join(_c[i % len(_c)] + _s[i % len(_s)] + _m[1 + i % 4] for i in range(208)) + " " + " ".join(c + _m[0] + _s[0] for c in _c) + " " + " ".join(_l[u] for u in range(len(_l)) if _l[u] >= "𖾓")
QA = dict(pad=64,
    code="Plrd", ocr=None, letters=[c for c in _l if c not in "𖽑𖽒𖽓𖽔𖽕𖽖𖽗𖽘𖽙𖽚𖽛𖽜𖽝𖽞𖽟𖽠𖽡𖽢𖽣𖽤𖽥𖽦𖽧𖽨𖽩𖽪𖽫𖽬𖽭𖽮𖽯𖽰𖽱𖽲𖽳𖽴𖽵𖽶𖽷𖽸𖽹𖽺𖽻𖽼𖽽𖽾𖽿𖾀𖾁𖾂𖾃𖾄𖾅𖾆𖾇"], words=_words, ref="𖼞", marks=_m, joined=False,
    trusted=["npm/noto-sans-miao", "noto/NotoSansMiao-Regular.ttf"], pointed=_words, room=(-900, 1830))
ACCEPTED = {"a tight inner bend in bold": "𖾗", "a sharp corner in bold, drawn like the corners of Arbux Sans's Z, N and M": "𖼚𖼛𖼜𖼝𖼻𖽑𖽒𖽓𖾔𖾕𖾙", "where two strokes meet": "𖾁", "where two strokes meet in a joined form": ["uni16F81.mid", "uni16F81.high", "uni16F81.top", "uni16F81.bot"]}      # looked at zoomed in (qa_zoom.py)
CORRECTIONS = {                                             # the description file: where measuring the published font gives a wrong answer
    0x16F8F: {"loops": "1", "parts": "2"},      # the published font shows only a dashed box for this sign, which has no shape of its own
    0x16F90: {"loops": "1", "parts": "2"},      # the published font shows only a dashed box for this sign, which has no shape of its own
    0x16F91: {"loops": "1", "parts": "2"},      # the published font shows only a dashed box for this sign, which has no shape of its own
    0x16F92: {"loops": "1", "parts": "2"},      # the published font shows only a dashed box for this sign, which has no shape of its own
}
