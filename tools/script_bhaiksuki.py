"""Arbux Bhaiksuki: original drawings for Bhaiksuki, the arrow-headed script of Buddhist texts in Sanskrit from about 1000 to 1200. A preview until native readers approve it.

Bent strokes and bowls under solid triangles. For specialists. Drawn with tools/alphabet.py. What every character must look like: docs/scripts/bhaiksuki.txt.
"""
from alphabet import K, Grid, Mark, draw, alphabet, table

SCRIPT = dict(tag="bhks", lang="sa-Bhks")
GALLERY = ('South Asia', None, None)
FORMS, NOTES = table("""
11C00 / G W .85 F -.04 .72 .68 .72 .32 1.00 F .50 .72 1.22 .72 .86 1.00 M .32 .74 C .32 .60 .31 .54 .25 .43 C .46 .45 .66 .42 .89 .37 M .86 .74 C .94 .38 .92 .23 .77 .06 C .58 .23 .32 .26 .06 .03 / the letter a: two heads over a stem at the right, a short stem and a bar at the left, and a wave that runs out to the left at the foot
11C01 / G W .6 F -.04 .72 .68 .72 .32 1.00 F .50 .72 1.22 .72 .86 1.00 M .32 .74 C .32 .63 .29 .58 .25 .49 C .48 .51 .69 .48 .89 .45 M .86 .74 C .88 .57 .89 .46 .89 .32 C .88 .17 .80 .06 .65 .06 C .46 .06 .35 .11 .26 .18 C .43 .28 .60 .32 .72 .32 C 1.00 .32 1.17 .18 1.22 .02 C 1.08 -.08 .88 -.11 .71 -.11 / the letter aa: like the letter a, but its foot is a loop with a tail that turns back to the left
11C02 / G F .50 .72 1.22 .72 .86 1.00 M .23 .60 C .14 .65 .08 .68 .08 .72 C .18 .85 .31 .91 .40 .94 C .51 .85 .58 .75 .66 .63 M .43 .37 C .32 .46 .11 .43 .11 .23 C .11 .03 .31 .00 .43 .11 M .69 .40 C .82 .51 1.00 .45 1.00 .26 C 1.00 .09 .83 .03 .69 .12 / the letter i: a hook and a head on top, over two half rings back to back
11C03 / G W .5 F .35 .72 1.07 .72 .71 1.00 M .71 .74 C .75 .54 .85 .29 .80 .20 C .77 .14 .71 .09 .63 .05 C .46 .22 .25 .14 .03 -.09 M .44 .58 C .34 .68 .12 .65 .12 .48 C .12 .32 .32 .29 .44 .38 M 1.08 .55 C 1.15 .65 1.34 .57 1.34 .43 C 1.34 .28 1.18 .23 1.08 .31 / the letter ii: a head over a stem that runs out in a wave to the left, with a half ring at each side
11C04 / G F .35 .72 1.03 .72 .69 1.00 M .69 .72 C .71 .62 .68 .54 .55 .52 C .75 .52 .83 .40 .82 .29 C .80 .14 .65 .06 .48 .06 C .26 .06 .11 .20 .08 .48 / the letter u: a head over a short neck and a deep bowl that is open at the left, like the digit 3
11C05 / G W .85 F .35 .72 1.03 .72 .69 1.00 M .69 .72 C .71 .62 .68 .54 .55 .52 C .75 .52 .83 .40 .82 .29 C .80 .14 .65 .06 .48 .06 C .26 .06 .11 .20 .08 .48 M .48 .06 C .51 -.17 .69 -.25 .88 -.12 C .83 -.08 .85 -.02 .92 .00 C 1.00 -.03 1.05 -.14 1.06 -.23 / the letter uu: like the letter u, with a small hooked tail below
11C06 / G F .42 .65 1.09 .65 .75 .92 M .75 .65 C .77 .52 .85 .43 .85 .32 C .83 .15 .71 .06 .52 .06 C .17 .06 .03 .51 .11 .94 / the letter vocalic r: a deep bowl whose left side rises to the top, with a head at the right
11C07 / G F .68 .58 1.41 .58 1.05 .86 M 1.05 .60 C 1.06 .49 1.12 .43 1.12 .31 C 1.12 .17 1.02 .06 .85 .06 C .52 .06 .40 .49 .51 .86 M .11 .94 C .00 .45 .23 -.25 .69 -.25 C .89 -.25 .98 -.09 1.05 .14 / the letter vocalic rr: like vocalic r, with a second larger bowl around it at the left
11C08 / G W .5 M .19 .61 C .14 .63 .08 .68 .08 .72 C .22 .86 .37 .91 .48 .94 C .57 .82 .68 .58 .68 .45 C .65 .37 .62 .37 .57 .38 C .40 .54 .08 .45 .08 .25 C .11 .05 .46 .02 .71 .14 / the letter vocalic l: like the digit 2 with a hook at its top left
11C0A / G F .58 .72 1.30 .72 .94 1.00 M .48 .58 C .46 .68 .48 .72 .40 .77 C .28 .77 .14 .63 .08 .48 C .11 .32 .22 .17 .32 .12 C .42 .14 .45 .18 .52 .23 C .62 .17 .71 .06 .82 .06 C .97 .11 1.02 .31 .95 .74 / the letter e: a head over a deep stroke that runs up at the left in a hook
11C0B / G W .6 F .64 .72 1.36 .72 1.00 1.00 M .19 .61 C .12 .63 .08 .68 .08 .72 C .20 .86 .34 .91 .45 .94 C .52 .82 .60 .66 .58 .58 C .45 .46 .26 .45 .17 .37 C .18 .25 .26 .14 .37 .12 C .46 .14 .49 .22 .57 .23 C .66 .15 .77 .06 .86 .06 C 1.06 .09 1.09 .35 1.02 .74 / the letter ai: a hook at the upper left over a deep stroke that ends under a head at the right
11C0C / G M .08 .66 C .17 .86 .35 .94 .45 .92 C .55 .85 .66 .75 .68 .68 C .65 .58 .52 .52 .40 .51 C .62 .52 .74 .40 .74 .29 C .72 .14 .57 .06 .43 .06 C .23 .06 .11 .17 .06 .34 F .63 .62 1.14 .62 .89 .92 / the letter o: like the digit 3, with half a head at its right
11C0D / G M .08 .66 C .17 .86 .35 .94 .45 .92 C .55 .85 .66 .75 .68 .68 C .65 .58 .52 .52 .40 .51 C .62 .52 .74 .40 .74 .29 C .72 .14 .57 .06 .43 .06 C .23 .06 .11 .17 .06 .34 F .63 .62 1.14 .62 .89 .92 M .43 .06 C .46 -.17 .65 -.25 .83 -.12 C .78 -.08 .80 -.02 .88 .00 C .95 -.03 1.00 -.14 1.02 -.23 / the letter au: like the digit 3, with half a head at its right and a small hooked tail below
11C0E / G F .08 .72 .76 .72 .42 1.00 M .42 .72 L .42 .54 M .06 .43 C .22 .55 .48 .57 .62 .49 C .75 .35 .83 .12 .85 -.12 M .68 .43 C .71 .17 .57 .06 .42 .06 C .23 .06 .11 .12 .06 .25 / the letter ka: a head over a bowl that is open at the left, with a tail that runs down at the right
11C0F / G M .08 .66 C .17 .83 .35 .92 .45 .92 C .57 .85 .69 .77 .69 .66 C .66 .52 .31 .40 .08 .25 C .15 .31 .26 .29 .31 .25 C .38 .17 .46 .06 .57 .06 C .74 .11 .82 .20 .82 .35 C .82 .46 .77 .54 .69 .60 / the letter kha: an open bow on top of a slanting ring
11C10 / G M .18 .59 C .14 .62 .08 .66 .08 .71 C .20 .86 .35 .91 .45 .92 C .55 .71 .68 .45 .72 .25 C .68 .17 .58 .11 .46 .06 F .60 .62 1.11 .62 .86 .92 / the letter ga: a hook at the top left that runs down to the right and turns back at the foot, with half a head at the right
11C11 / G W .85 F -.05 .72 .67 .72 .31 1.00 F .53 .72 1.25 .72 .89 1.00 M .31 .74 C .37 .62 .29 .52 .08 .38 M .20 .45 C .20 .32 .22 .17 .32 .12 C .43 .14 .48 .18 .55 .23 C .63 .15 .71 .06 .80 .06 C .95 .09 1.08 .18 1.06 .29 C 1.02 .43 .91 .49 .80 .52 C .91 .55 .92 .63 .89 .74 / the letter gha: two heads joined below by a deep wavy stroke
11C12 / G F .05 .72 .78 .72 .42 1.00 M .46 .74 C .49 .62 .38 .52 .06 .38 M .22 .45 C .22 .29 .25 .23 .35 .20 C .48 .23 .57 .35 .69 .35 C .78 .31 .88 .22 .88 .17 C .85 .12 .78 .08 .71 .03 M .71 .75 C .80 .85 .89 .91 .97 .92 C 1.08 .85 1.15 .75 1.20 .68 L 1.11 .55 F 1.15 .60 1.66 .60 1.42 .91 / the letter nga: a head over a zigzag, and a small roof with half a head at the right
11C13 / G F .20 .72 .88 .72 .54 1.00 M .54 .72 C .57 .60 .57 .54 .51 .45 C .38 .35 .25 .31 .06 .25 C .17 .31 .26 .29 .31 .23 C .38 .14 .45 .06 .54 .06 C .71 .12 .82 .20 .80 .31 C .77 .43 .66 .48 .55 .49 / the letter ca: a head over a slanting ring
11C14 / G F .14 .72 .82 .72 .48 1.00 M .48 .72 C .40 .35 .48 .06 .65 .06 C .78 .06 .91 .17 .89 .31 C .86 .45 .68 .51 .48 .51 C .26 .51 .06 .38 .06 .23 C .08 .09 .18 .06 .28 .06 C .38 .06 .46 .11 .49 .20 / the letter cha: a head over two rings side by side
11C15 / G W .85 F -.01 .72 .72 .72 .35 1.00 F .59 .72 1.32 .72 .95 1.00 M .37 .74 C .34 .60 .26 .48 .06 .32 M .18 .40 C .15 .26 .22 .17 .31 .09 M .32 .55 C .45 .52 .51 .45 .52 .32 M .94 .74 C 1.02 .54 1.11 .29 1.08 .22 C 1.00 .06 .83 .03 .68 .14 / the letter ja: two heads, over a small forked stroke at the left and a stem that hooks back at the right
11C16 / G W .85 F .17 .72 .85 .72 .51 1.00 M .51 .72 C .60 .57 .69 .45 .69 .35 C .66 .28 .58 .25 .48 .25 C .31 .25 .14 .32 .08 .48 M .42 .21 C .45 -.02 .63 -.10 .82 .02 C .77 .07 .78 .13 .86 .15 C .94 .12 .98 .01 1.00 -.08 / the letter jha: a head over a shallow bowl with a small hooked tail below
11C17 / G F .61 .72 1.33 .72 .97 1.00 M .19 .61 C .12 .63 .08 .66 .08 .71 C .20 .86 .35 .91 .48 .94 C .57 .77 .75 .49 .74 .37 C .69 .22 .57 .15 .43 .15 C .29 .15 .20 .23 .14 .35 M .97 .74 C 1.03 .51 1.09 .26 1.12 .03 / the letter nya: a hook that runs down into a bowl, and a head on a stem at the right
11C18 / G M .31 .25 C .18 .35 .08 .48 .08 .57 C .20 .80 .34 .89 .43 .92 C .48 .80 .51 .69 .58 .65 C .69 .77 .83 .83 .94 .85 C 1.03 .72 1.14 .52 1.14 .40 C 1.08 .28 .95 .18 .80 .11 F 1.05 .62 1.55 .62 1.31 .92 / the letter tta: two arches side by side, with half a head at the right
11C19 / G O .51 .58 .45 .35 F .85 .62 1.35 .62 1.11 .92 / the letter ttha: a ring with half a head at the right
11C1A / G F .08 .72 .75 .72 .42 1.00 M .48 .72 C .54 .52 .48 .35 .06 .15 M .06 .43 C .18 .55 .35 .62 .49 .57 M .22 .22 C .26 .05 .57 .00 .75 .20 / the letter dda: a head over a zigzag with a round foot
11C1B / G F .09 .72 .77 .72 .43 1.00 M .45 .72 C .48 .57 .38 .46 .06 .29 M .20 .35 C .20 .18 .34 .06 .46 .06 C .66 .08 .82 .23 .77 .35 C .74 .40 .71 .43 .66 .46 / the letter ddha: a head over a bowl whose right side turns in
11C1C / G M .08 .65 C .17 .85 .35 .92 .45 .92 C .55 .85 .66 .77 .68 .69 C .65 .57 .49 .51 .32 .43 M .51 .52 C .63 .51 .72 .40 .72 .29 C .71 .17 .60 .09 .46 .05 M .68 .71 C .78 .83 .89 .91 .97 .92 C 1.06 .85 1.14 .75 1.18 .68 L 1.09 .55 F 1.14 .60 1.65 .60 1.40 .91 / the letter nna: like the digit 3, with a small roof and half a head at the right
11C1D / G F .06 .72 .74 .72 .40 1.00 M .22 .28 C .14 .32 .08 .37 .08 .42 C .17 .54 .32 .63 .49 .72 C .57 .57 .71 .38 .71 .26 C .66 .15 .52 .09 .35 .05 / the letter ta: a head over a hook that runs down to the right and turns back at the foot
11C1E / G M .18 .59 C .14 .62 .08 .66 .08 .71 C .20 .86 .35 .92 .45 .92 C .55 .74 .74 .43 .77 .28 C .74 .17 .65 .09 .54 .06 C .38 .11 .22 .20 .22 .32 C .25 .46 .46 .52 .69 .45 F .62 .62 1.12 .62 .88 .92 / the letter tha: a hook at the top left over a ring, with half a head at the right
11C1F / G F .09 .72 .77 .72 .43 1.00 M .48 .72 C .51 .57 .38 .43 .06 .29 M .18 .35 C .22 .14 .34 .06 .46 .06 C .60 .06 .72 .12 .80 .23 / the letter da: a head over a bowl that is open at the right
11C20 / G M .17 .57 C .11 .59 .08 .62 .08 .66 C .22 .78 .40 .86 .52 .91 C .62 .69 .83 .38 .85 .26 C .82 .12 .69 .06 .57 .06 C .35 .08 .28 .29 .17 .57 F .69 .62 1.20 .62 .95 .92 / the letter dha: a tall slanting ring with half a head at the right
11C21 / G F .05 .72 .72 .72 .38 1.00 M .38 .72 L .38 .54 M .11 .38 C .25 .57 .65 .57 .65 .31 C .63 .14 .49 .06 .28 .06 / the letter na: a head over a half ring that is open at the left
11C22 / G F .47 .72 1.19 .72 .83 1.00 M .08 .92 C .25 .83 .34 .65 .29 .52 C .25 .42 .17 .34 .06 .31 M .20 .37 C .23 .14 .46 .06 .62 .06 C .82 .08 .95 .20 .95 .37 C .94 .51 .85 .62 .83 .74 / the letter pa: a deep bowl with a round bracket at the left and a head at the right
11C23 / G F .05 .72 .72 .72 .38 1.00 M .40 .72 C .43 .57 .34 .48 .08 .35 M .23 .42 C .25 .26 .28 .15 .38 .12 C .49 .14 .54 .20 .62 .25 C .68 .18 .75 .06 .85 .06 C 1.00 .11 1.14 .23 1.14 .31 C 1.12 .40 1.03 .46 .92 .52 / the letter pha: a head at the left over a deep wavy stroke
11C24 / G W .85 F -.04 .72 .68 .72 .32 1.00 F .59 .72 1.32 .72 .95 1.00 M .34 .74 C .42 .52 .40 .43 .15 .29 M .29 .35 C .34 .17 .55 .06 .75 .06 C 1.02 .11 1.11 .26 1.08 .37 C 1.06 .51 1.03 .62 .98 .74 / the letter ba: two heads joined below by a deep bowl
11C25 / G F .09 .72 .77 .72 .43 1.00 M .45 .72 C .46 .52 .38 .43 .06 .29 M .22 .35 C .18 .22 .25 .11 .35 .11 C .49 .12 .62 .20 .58 .31 C .57 .37 .51 .43 .43 .52 C .60 .45 .83 .25 .83 .11 C .83 .02 .75 -.05 .66 -.12 / the letter bha: a head over a small ring with a tail that runs down at the right
11C26 / G W .85 F -.05 .72 .67 .72 .31 1.00 F .58 .72 1.30 .72 .94 1.00 O .35 .31 .29 .25 M .34 .74 L .34 .58 M .94 .74 C 1.02 .51 .92 .38 .78 .38 C .71 .38 .66 .40 .60 .43 / the letter ma: two heads, over a ring at the left and a small bowl at the right
11C27 / G W .85 M .11 1.05 C -.02 .62 .11 .25 .43 .25 C .55 .25 .62 .26 .68 .31 F .30 .72 1.02 .72 .66 1.00 F .87 .72 1.59 .72 1.23 1.00 M .66 .74 C .66 .35 .78 .06 1.03 .06 C 1.23 .08 1.34 .20 1.32 .35 C 1.31 .51 1.26 .62 1.23 .74 / the letter ya: a deep bowl between two heads, with a second bowl at the left that rises above them
11C28 / G F .20 .72 .88 .72 .54 1.00 M .55 .72 C .65 .57 .74 .42 .72 .31 C .69 .14 .58 .06 .43 .06 C .25 .06 .11 .18 .06 .37 / the letter ra: a head over a bowl that is open at the left
11C29 / G M .12 .71 C .25 .83 .35 .91 .45 .94 C .54 .80 .66 .54 .68 .43 C .65 .37 .62 .37 .58 .37 C .42 .52 .08 .45 .08 .25 C .11 .05 .46 .02 .72 .14 F .57 .62 1.08 .62 .83 .92 / the letter la: like the digit 2 with a pointed top, and half a head at the right
11C2A / G F .12 .72 .80 .72 .46 1.00 M .45 .72 L .42 .55 O .40 .31 .34 .25 / the letter va: a head over a ring
11C2B / G M .22 .42 C .12 .48 .08 .52 .08 .57 C .23 .74 .46 .86 .65 .92 C .77 .69 .97 .40 .97 .28 C .94 .12 .78 .06 .60 .06 M .38 .49 L .48 .55 C .54 .49 .57 .42 .58 .32 F .82 .62 1.32 .62 1.08 .92 / the letter sha: a wide arch with a small hook inside it and half a head at the right
11C2C / G W .85 F -.04 .72 .68 .72 .32 1.00 F .59 .72 1.32 .72 .95 1.00 M .34 .74 C .42 .54 .37 .46 .08 .34 M .22 .40 C .34 .18 .51 .06 .69 .06 C .86 .08 1.05 .20 1.05 .32 C 1.00 .42 .92 .46 .80 .49 C .92 .54 .98 .60 .94 .74 / the letter ssa: two heads joined below by a deep bowl whose right side turns in
11C2D / G W .85 F .05 .72 .78 .72 .42 1.00 F .68 .72 1.41 .72 1.05 1.00 M .45 .74 C .46 .57 .32 .42 .06 .28 M .20 .35 C .17 .22 .23 .09 .35 .09 C .49 .11 .58 .17 .57 .29 M .45 .66 C .60 .51 .55 .31 .63 .18 C .69 .09 .80 .06 .88 .06 C 1.09 .09 1.17 .23 1.14 .35 C 1.12 .51 1.08 .62 1.03 .74 / the letter sa: two heads, over a small ring at the left and a deep bowl at the right
11C2E / G F .09 .72 .77 .72 .43 1.00 M .49 .72 C .51 .60 .38 .51 .06 .37 M .22 .43 C .22 .29 .29 .20 .37 .20 C .49 .23 .58 .35 .71 .35 C .80 .31 .89 .22 .89 .17 C .86 .12 .80 .08 .71 .03 / the letter ha: a head over a zigzag
11C2F / G T .12 F .00 .69 .57 .69 .28 .98 M .28 .92 L .46 .75 C .63 .65 .66 .54 .60 .43 / the vowel aa, after the letter: a head whose right side runs down in a small hook
11C3E / G O .26 .77 .18 .17 O .26 .23 .18 .17 / the sign for a final h: two rings after the letter, one above the other
11C40 / G M .48 .62 C .55 .69 .58 .75 .57 .80 C .51 .89 .46 .94 .40 .94 C .26 .88 .09 .75 .08 .68 C .11 .58 .35 .49 .35 .38 C .34 .25 .22 .12 .08 .00 / the avagraha, for a letter a that is left out: like the digit 9 turned round with a slanting tail
11C41 / G M .06 .97 C .12 .69 .15 .35 .11 .03 / the mark at the end of a part of a sentence: a slightly bent stem
11C42 / G M .06 .97 C .12 .69 .15 .35 .11 .03 M .37 .97 C .43 .69 .46 .35 .42 .03 / the mark at the end of a sentence: two slightly bent stems
11C43 / G M .06 .95 L .11 .57 / the mark between words: a short stem at the top
11C44 / G M .06 .91 C .18 .82 .32 .75 .52 .75 M .06 .57 C .18 .48 .32 .42 .52 .42 M .06 .23 C .18 .14 .32 .08 .52 .08 / a mark that fills a gap: three short slanting strokes
11C45 / G M .08 .71 C .18 .86 .29 .91 .37 .94 C .46 .89 .58 .78 .63 .68 M .22 .50 L .49 .50 M .08 .28 C .17 .14 .28 .09 .35 .06 C .45 .11 .57 .18 .63 .29 / a mark that fills a gap: a roof, a short bar and a cup
11C50 / G O .42 .54 .35 .35 / the digit zero: a ring
11C51 / G M .08 .94 C .40 .75 .58 .45 .55 .03 / the digit one: a bent stem that falls to the right
11C52 / G M .34 .94 C .40 .72 .31 .57 .06 .43 C .25 .25 .43 .12 .62 .03 / the digit two: a bent stroke that points to the left
11C53 / G M .06 .88 C .18 1.00 .48 .98 .48 .78 C .48 .65 .37 .55 .26 .52 C .45 .55 .63 .49 .63 .35 C .62 .25 .51 .22 .40 .18 C .65 .02 .89 -.14 1.03 -.32 / the digit three: like the digit 3 with a long tail that falls to the right
11C54 / G M .40 .63 C .57 .69 .52 .94 .29 .94 C .15 .94 .08 .83 .08 .74 C .11 .55 .42 .45 .40 .29 C .38 .15 .34 .06 .26 .00 / the digit four: like the digit 9 turned round with a bent tail
11C55 / G M .08 .03 C .22 .11 .28 .18 .20 .28 C .15 .32 .11 .34 .08 .37 C .20 .60 .35 .78 .54 .94 C .54 .52 .77 .17 1.06 .05 / the digit five: a tall roof whose left side ends in a small hook
11C56 / G M .71 .94 C .48 .83 .34 .74 .32 .65 C .37 .49 .65 .42 .65 .31 C .58 .14 .49 .06 .32 .06 C .22 .06 .14 .08 .06 .11 / the digit six: like Latin S
11C57 / G M .29 .68 C .31 .54 .06 .55 .06 .74 C .06 .88 .17 .94 .29 .94 C .65 .94 .46 .54 .48 .29 C .49 .12 .52 .03 .58 -.08 / the digit seven: like the digit 9 with a tail below the line
11C58 / G M .45 .09 C .22 .23 .06 .38 .06 .48 C .14 .63 .62 .48 1.08 .75 / the digit eight: a point at the left with a long arm to the right
11C59 / G M .11 .94 C .42 .91 .68 .85 .68 .69 C .65 .55 .52 .49 .37 .48 C .26 .54 .26 .65 .20 .65 C .14 .60 .08 .46 .08 .37 C .11 .26 .31 .14 .40 .05 / the digit nine: a wide bow to the right over a point to the left
11C5A / G M .22 .51 C .14 .55 .08 .60 .08 .65 C .20 .83 .35 .91 .43 .94 C .55 .74 .72 .37 .72 .25 C .66 .15 .57 .09 .42 .05 / the number one: a hook at the top left that runs down to the right and turns back at the foot
11C5B / G M .18 .65 C .12 .68 .08 .71 .08 .75 C .17 .88 .26 .92 .35 .94 C .45 .86 .52 .72 .52 .65 C .51 .54 .38 .46 .20 .40 M .48 .55 C .60 .43 .66 .26 .63 .17 C .54 .11 .42 .08 .28 .06 / the number two: like the digit 3
11C5C / G M .18 .68 C .12 .71 .08 .74 .08 .78 C .17 .89 .26 .92 .37 .94 C .48 .78 .74 .35 .71 .17 C .62 .09 .48 .06 .31 .06 M .20 .45 C .35 .45 .46 .51 .52 .62 M .26 .25 C .42 .25 .55 .31 .63 .40 / the number three: like the digit 3 with four teeth at the left
11C5D / G W .6 F .41 .72 1.13 .72 .77 1.00 M .77 .74 L .77 .43 C .91 .32 .98 .22 1.00 .03 M .06 .35 C .20 .51 .35 .62 .45 .59 C .57 .55 .68 .49 .77 .40 M .77 .43 C .77 .23 .74 .11 .68 .05 C .51 .20 .26 .11 .03 -.08 M .26 .29 C .43 .34 .62 .32 .74 .23 / the number four: a head over a stem with three waves at the left and a tail at the right
11C5E / G F .48 .72 1.21 .72 .85 1.00 M .86 .74 C .94 .49 .88 .40 .72 .35 C .49 .62 .23 .51 .03 .31 M .72 .35 C .65 .25 .54 .18 .38 .12 M .49 .15 C .55 -.02 .82 .02 .95 .15 / the number five: a head over a zigzag, with a wave at the left and a round foot
11C5F / G M .31 .68 L .80 1.00 L 1.35 .38 L .42 .38 L .80 .68 L 1.12 .38 M .86 .38 C .91 .28 .91 .23 .89 .15 L .75 .06 C .51 .26 .28 .20 .03 .00 / the number six: a triangle with a second roof over it, on a stem that runs out in a wave to the left
11C60 / G M .74 .57 C .63 .62 .60 .66 .60 .71 C .71 .86 .85 .91 .94 .94 C 1.05 .74 1.11 .46 1.08 .31 C 1.06 .20 1.00 .12 .94 .06 C .80 .11 .66 .20 .55 .20 C .37 .20 .18 .08 .03 -.02 F 1.00 .62 1.51 .62 1.26 .92 / the number seven: a hook whose foot runs out in a wave to the left, with half a head at the right
11C61 / G M .03 -.02 C .15 .20 .29 .35 .40 .35 C .52 .31 .65 .15 .77 .12 C .86 .20 .92 .26 .91 .35 C .83 .52 .60 .57 .57 .69 C .63 .83 .75 .92 .85 .92 C .94 .86 1.02 .78 1.05 .69 C 1.09 .78 1.15 .83 1.22 .85 C 1.29 .78 1.37 .71 1.38 .65 L 1.31 .52 F 1.31 .58 1.82 .58 1.57 .89 / the number eight: a long wave with two arches at the right and half a head
11C62 / G W .3 M .03 -.02 C .18 .17 .32 .25 .43 .25 C .60 .25 .68 .00 .97 .00 C 1.26 .00 1.48 .25 1.48 .49 C 1.48 .80 1.29 .97 1.02 .97 C .72 .97 .54 .78 .54 .55 C .54 .35 .74 .20 .94 .20 C 1.15 .20 1.22 .32 1.20 .42 C 1.18 .49 1.11 .52 .97 .52 C 1.08 .54 1.14 .58 1.14 .65 C 1.12 .74 .89 .77 .80 .66 / the number nine: a spiral with a small digit 3 in it, whose outer end runs out in a wave to the left
11C63 / G W .1 M .03 -.26 C .31 -.06 .55 .17 .71 .18 C .86 .17 1.02 .05 1.15 .06 C 1.43 .11 1.60 .35 1.57 .60 C 1.52 .86 1.38 .97 1.22 .97 C .97 .97 .82 .85 .83 .72 C .85 .63 .92 .58 1.02 .58 C 1.11 .58 1.19 .60 1.20 .67 O .97 .42 .15 .17 / the number ten: a spiral that ends in a small letter S over a ring, whose outer end runs out in a long wave to the left
11C64 / G M .17 .57 C .11 .59 .08 .62 .08 .66 C .22 .78 .40 .86 .52 .91 C .62 .69 .83 .38 .85 .26 C .82 .12 .69 .06 .57 .06 C .35 .08 .28 .29 .17 .57 F .69 .62 1.20 .62 .95 .92 / the number twenty: a tall slanting ring with half a head at the right, like the letter dha
11C65 / G W .5 M .19 .61 C .14 .63 .08 .68 .08 .72 C .22 .86 .37 .91 .48 .94 C .57 .82 .68 .58 .68 .45 C .65 .37 .62 .37 .57 .38 C .40 .54 .08 .45 .08 .25 C .11 .05 .46 .02 .71 .14 F .57 .62 1.08 .62 .83 .92 / the number thirty: like the digit 2 with a hook at its top left, and half a head at the right
11C66 / G W .5 F .25 .72 .98 .72 .62 1.00 M .17 .98 C .22 .78 .17 .71 .05 .58 M .14 .68 C .29 .63 .42 .52 .49 .43 C .58 .32 .60 .18 .45 .03 M .62 .74 C .51 .54 .32 .34 .06 .17 / the number forty: a head whose stem crosses a long slanting stroke, like Latin X with hooks
11C67 / G F -.05 .72 .67 .72 .31 1.00 M .31 .74 C .28 .62 .08 .48 .08 .34 C .11 .20 .25 .06 .37 .06 C .57 .09 .69 .20 .68 .32 C .65 .42 .57 .45 .48 .37 M .57 .74 C .65 .82 .69 .85 .74 .85 C .82 .80 .86 .72 .89 .65 L .80 .54 F .82 .58 1.32 .58 1.08 .89 / the number fifty: a head over a bowl that turns in at the right, with a small roof and half a head
11C68 / G F .44 .72 1.16 .72 .80 1.00 M .25 .92 C .22 .66 .37 .48 .83 .46 M .82 .74 C .86 .54 .86 .35 .78 .20 C .60 .38 .31 .28 .03 -.02 / the number sixty: a head over a stem that runs out in a wave to the left, with a bowl at its left that rises to the top
11C69 / G W .6 F .25 .72 .98 .72 .62 1.00 M .08 .94 C .08 .65 .31 .51 .54 .38 C .71 .29 .71 .20 .65 .14 C .60 .10 .55 .07 .49 .02 M .62 .74 C .68 .57 .52 .46 .34 .38 C .12 .29 .08 .18 .15 .11 C .28 .02 .48 .11 .66 .28 / the number seventy: two strokes that cross, one of them under a head, over a small loop at the foot
11C6A / G W .85 M .08 .94 C .11 .51 .18 .23 .38 .23 C .57 .26 .74 .46 .72 .74 F .32 .72 1.04 .72 .68 1.00 F .84 .72 1.56 .72 1.20 1.00 M .60 .35 C .66 .18 .80 .06 .91 .06 C 1.06 .09 1.22 .31 1.20 .45 C 1.20 .54 1.18 .62 1.17 .74 / the number eighty: two heads joined below by a deep bowl, with a second bowl at the left that rises to the top
11C6B / G W .5 M .14 .94 C .14 .66 .25 .43 .38 .43 C .54 .46 .63 .62 .63 .74 F .24 .72 .96 .72 .60 1.00 F .73 .72 1.45 .72 1.09 1.00 M .23 .48 C .06 .40 .06 .31 .06 .23 C .08 .09 .18 .05 .29 .06 C .45 .09 .43 .26 .28 .25 M .63 .58 C .65 .42 .75 .32 .83 .32 C .97 .35 1.11 .54 1.09 .74 M .97 .43 C 1.17 .38 1.22 .28 1.18 .17 C 1.12 .05 .89 .02 .75 .15 / the number ninety: two heads over a row of bowls, with a curl to the left and one to the right at the foot
11C6C / G W .3 F .59 .72 1.32 .72 .95 1.00 M .08 .74 C .18 .85 .28 .91 .37 .94 C .46 .80 .55 .62 .62 .49 C .69 .37 .85 .28 .88 .20 C .89 .14 .83 .08 .74 .02 M .51 .65 C .34 .65 .18 .60 .06 .48 C .25 .43 .32 .28 .46 .29 C .60 .34 .66 .42 .62 .50 M .97 .74 C 1.00 .52 .83 .37 .68 .31 C .46 .20 .37 .14 .43 .07 C .54 -.02 .72 .08 .86 .20 / the sign that makes a number a hundred: a hook that runs down into a crossing stroke, a head on a stem at the right and a small loop at the foot
""")
MARKS_ = {
    0x11C30: ("head", "W .5 M -.36 -.26 L 0 .12 L .36 -.26 Z", "the vowel i: an open triangle instead of the solid head"),
    0x11C31: ("head", "W .4 M .54 -.26 L -.36 -.26 L -.02 .08 L .28 -.26 M -.36 .10 L 0 .40 L .54 -.26", "the vowel ii: an open triangle instead of the solid head, with a second roof over it"),
    0x11C32: ("foot", "M 0 0 C .05 -.16 .0 -.32 -.1 -.42 C -.24 -.24 -.46 -.24 -.7 -.42", "the vowel u: a wave below that runs out to the left"),
    0x11C33: ("foot", "M 0 0 C .06 -.2 .02 -.48 -.1 -.62 C -.24 -.46 -.46 -.46 -.72 -.62 M -.58 -.22 C -.4 -.28 -.2 -.26 0 -.2", "the vowel uu: two waves below, one over the other"),
    0x11C34: ("foot", "M -.78 -.02 C -.76 -.3 -.52 -.48 -.3 -.48 C -.1 -.48 0 -.3 0 0", "the vowel vocalic r: a bowl below"),
    0x11C35: ("foot", "M -.92 0 C -.9 -.44 -.58 -.72 -.3 -.72 C -.08 -.72 0 -.52 0 -.3 L 0 0 M -.58 -.1 C -.54 -.28 -.4 -.42 -.24 -.42 C -.08 -.42 0 -.28 0 -.1", "the vowel vocalic rr: two bowls below, one in the other"),
    0x11C36: ("bot", "W .3 M -.24 -.3 L .02 -.06 C .12 -.12 .18 -.2 .2 -.3 C .06 -.32 -.24 -.4 -.24 -.56 C -.22 -.72 .06 -.72 .26 -.62", "the vowel vocalic l: like a small digit 2 below"),
    0x11C38: ("head", "M -.24 -.34 C -.36 -.28 -.44 -.2 -.44 -.12 C -.34 0 -.22 .06 -.1 .08 C -.02 -.02 .06 -.14 .1 -.24 F .02 -.28 .62 -.28 .32 0", "the vowel e: a hook instead of the head, with half a head at its right"),
    0x11C39: ("head", "W .7 M -.24 -.34 C -.36 -.28 -.44 -.2 -.44 -.12 C -.34 0 -.22 .06 -.1 .08 C -.02 -.02 .06 -.14 .1 -.24 M -.34 .26 L .0 .46 L .52 -.2 F .02 -.28 .62 -.28 .32 0", "the vowel ai: a hook with a roof over it instead of the head, with half a head at its right"),
    0x11C3A: ("head", "M -.24 -.34 C -.36 -.28 -.44 -.2 -.44 -.12 C -.34 0 -.22 .06 -.1 .08 C -.02 -.02 .06 -.14 .1 -.24 M .32 -.07 L .5 -.24 C .66 -.34 .74 -.42 .68 -.56 F .02 -.28 .62 -.28 .32 0", "the vowel o: a hook instead of the head, with half a head at its right whose side runs down in a small hook"),
    0x11C3B: ("head", "W .7 M -.24 -.34 C -.36 -.28 -.44 -.2 -.44 -.12 C -.34 0 -.22 .06 -.1 .08 C -.02 -.02 .06 -.14 .1 -.24 M -.34 .26 L .0 .46 L .5 -.2 C .66 -.32 .74 -.42 .68 -.56 F .02 -.28 .62 -.28 .32 0", "the vowel au: a hook with a roof over it instead of the head, with half a head at its right whose side runs down in a small hook"),
    0x11C3C: ("top", "M -.3 .26 C -.22 .04 .22 .04 .3 .26 O 0 .52 .14 .13", "the nasal sign candrabindu: a ring in a cup, above"),
    0x11C3D: ("top", "O 0 .22 .19 .17", "the nasal sign anusvara: a ring above"),
    0x11C3F: ("bot", "M -.32 -.16 L .06 -.08 L .3 -.36", "the sign that takes the vowel away: a small bent stroke below; before another consonant that one stands small below instead"),
}
ABOUT = "Bhaiksuki letters carry a solid triangle, the head, on top of a stem or half a triangle at the upper right, and are as tall as capitals. Some vowel signs change the head, others hang below. In a group of consonants the second letter stands small under the first, without its head."
alphabet(globals(), FORMS, words=NOTES, low=0.3, bold=0.85, depth=0.35, marks=MARKS_, stack=(0x11C3F, [u for u in FORMS if 0x11C0E <= u <= 0x11C2E], 0.6, {**{u: __import__("re").sub(r"F (?:-?[\d.]+ ?){6}", "", FORMS[u]) for u in FORMS if 0x11C0E <= u <= 0x11C2E}, 0x11C27: "G M .50 .94 C .52 .74 .10 .78 .08 .52 C .10 .12 .78 .02 1.14 .40", 0x11C28: "G M .94 .94 C .94 .60 .76 .42 .56 .42 C .26 .42 .10 .66 .06 .94"}), pairs=lambda a, b: False)
COMPOSED, FEATURES, LETTERS, MARKS, anchors, zone = globals()["COMPOSED"], globals()["FEATURES"], globals()["LETTERS"], globals()["MARKS"], globals()["anchors"], globals()["zone"]      # made by alphabet() above
METRICS = (1610, -660)
_l = [chr(u) for u in FORMS]
_words = " ".join("".join(_l[(i * a + b) % len(_l)] for a, b in ((1, 0), (7, 3), (5, 1), (3, 2))[:2 + i % 3]) for i in range(len(_l)))
# The vowel signs change the solid triangle on top of a letter (its head), so such a letter also has a form without its main head, which the sign then draws anew.
import re, skia
from skeleton import Dot, Fill
_foot = {0x11C0E: (.42, .06), 0x11C16: (.72, -.08), 0x11C25: (.36, .11)}      # where u hangs, if not from the lowest point
_heads = {u: [[float(v) for v in m.split()] for m in re.findall(r"F ((?:-?[\d.]+ ?){6})", t)] for u, t in FORMS.items() if 0x11C0E <= u <= 0x11C2E}
_tip = {u: tuple(h[-1][4:]) if h else (.45, 1.34) for u, h in _heads.items()}      # the point of the main head; kha has none
_half = {u for u, h in _heads.items() if h and h[-1][2] - h[-1][0] < .55}      # letters with half a head at the right
_bare = {u: re.sub(r"F (?:-?[\d.]+ ?){6}(?!.*F )", "", FORMS[u]) for u in _heads if _heads[u]}
_nums = {u: [float(v) for v in re.findall(r"-?[\d.]+", re.sub(r"[WDO] [^A-Z]*", "", FORMS[u]))][::2] for u in _heads}
_nums = {u: v + [float(o[0]) + s * float(o[2]) for o in [m.split() for m in re.findall(r"O ([^A-Z]*)", FORMS[u])] for s in (-1, 1)] for u, v in _nums.items()}
for _u, _t in _bare.items():
    LETTERS[f"uni{_u:04X}.bare"] = (None, lambda P, t=_t: (draw(K(P, P.cap), t, 0.85), {})); COMPOSED[f"uni{_u:04X}.bare"] = f"uni{_u:04X}"
_plain, _zone = anchors, zone
zone = lambda name, P: _zone(name.split(".")[0], P)


def anchors(name, P, st, given):
    """The signs that belong to the head sit on its point."""
    out = _plain(name.split(".")[0], P, st, given); g = Grid(K(P, P.cap)); t = _tip.get(LETTERS[name.split(".")[0]][0]); out["head"] = (g.x(t[0]), g.y(t[1])) if t else out["top"]
    f = _foot.get(LETTERS[name.split(".")[0]][0])
    out["foot"] = (g.x(f[0]), g.y(f[1])) if f else min(((v.x(), v.y()) for q in st if not isinstance(q, (Dot, Fill)) for m in [skia.PathMeasure(q.p, False)] for i in range(81) for v in [m.getPosTan(m.getLength() * i / 80)[0]]), key=lambda v: v[1]); return out


_flag, _hook, _roof = "F .02 -.28 .62 -.28 .32 0", "M .44 -.12 C .64 -.24 .74 -.36 .66 -.54", "M -.36 .22 L 0 .44 L .56 -.24"
_more = {"uni11C38.g": "M -.86 .24 L -.40 .46 L .2 -.2", "uni11C39.g": "M -.86 .24 L -.40 .46 L .2 -.2 M -.1 .56 L .36 .06", "uni11C3A.g": "M -.86 .24 L -.40 .46 L .16 -.2 C .32 -.3 .38 -.4 .32 -.54",
         "uni11C3B.g": "M -.86 .24 L -.40 .46 L .16 -.2 C .32 -.3 .38 -.4 .32 -.54 M -.1 .56 L .36 .06", "uni11C28.rep": "F -.34 .1 .34 .1 0 .38 M 0 .1 L 0 -.06"}
MARKS.update({n: (None, "head", lambda P, t=t: draw(Mark(P), t, 0.8)) for n, t in _more.items()})
MARKS.update({n: (None, "top", lambda P, t=t: draw(Mark(P), t, 0.8)) for n, t in {"uni11C3C.up": "M -.3 .78 C -.22 .56 .22 .56 .3 .78 O 0 1.04 .14 .13", "uni11C3D.up": "O 0 .8 .19 .17"}.items()})
MARKS.update({n: (None, "bot", lambda P, t=t: draw(Mark(P), t, 0.8)) for n, t in {"uni11C32.sub": "M .2 -.04 C .24 -.14 .2 -.28 .1 -.38 C -.04 -.2 -.26 -.2 -.5 -.38", "uni11C33.sub": "M .26 -.04 C .3 -.2 .26 -.44 .14 -.56 C -.02 -.4 -.24 -.4 -.5 -.56 M -.34 -.14 C -.16 -.2 .04 -.18 .24 -.14", "uni11C34.sub": "M -.38 -.04 C -.38 -.28 -.2 -.44 .04 -.44 C .24 -.44 .36 -.28 .38 -.08",
              "uni11C35.sub": "M -.54 -.04 C -.54 -.42 -.28 -.66 .02 -.66 C .24 -.66 .4 -.5 .46 -.28 M -.24 -.04 C -.22 -.24 -.04 -.38 .14 -.38 C .32 -.38 .44 -.28 .46 -.08"}.items()})
_n = lambda us, x="": "[" + " ".join(f"uni{u:04X}{x}" for u in sorted(us)) + "]"; _low = "[" + " ".join(n for n in MARKS if n.endswith(".low")) + "]"
_all, _new = _n(_heads), "[" + " ".join(f"uni{u:04X}" for u in _bare) + "]"
FEATURES = "feature rphf {\n sub uni11C28 uni11C3F by uni11C28.rep;\n} rphf;\n" + FEATURES + f"""lookup BARE {{ {" ".join(f"sub uni{u:04X} by uni{u:04X}.bare;" for u in _bare)} }} BARE;
lookup HALF {{ {" ".join(f"sub uni{u:04X} by uni{u:04X}.g;" for u in range(0x11C38, 0x11C3C))} }} HALF;
lookup UP {{ sub uni11C3C by uni11C3C.up; sub uni11C3D by uni11C3D.up; }} UP;
lookup UNDER_U {{ {" ".join(f"sub uni{u:04X} by uni{u:04X}.sub;" for u in range(0x11C32, 0x11C36))} }} UNDER_U;
feature blws {{ sub {_low} [uni11C32 uni11C33 uni11C34 uni11C35]' lookup UNDER_U; }} blws;
feature abvs {{
 sub {_n(_half)} [uni11C38 uni11C39 uni11C3A uni11C3B]' lookup HALF; sub {_n(_half)} {_low} [uni11C38 uni11C39 uni11C3A uni11C3B]' lookup HALF;
 sub [uni11C30 uni11C31 uni11C38 uni11C39 uni11C3A uni11C3B uni11C38.g uni11C39.g uni11C3A.g uni11C3B.g] [uni11C3C uni11C3D]' lookup UP;
}} abvs;
feature psts {{
 sub {_new}' lookup BARE [uni11C30 uni11C31 uni11C38 uni11C39 uni11C3A uni11C3B]; sub {_new}' lookup BARE {_low} [uni11C30 uni11C31 uni11C38 uni11C39 uni11C3A uni11C3B];
}} psts;
"""


def _room():
    """A vowel sign that sticks out makes room for itself."""
    out = []; right = lambda u, far: round(max(0, _tip[u][0] + far - max(_nums[u])) * 70) * 10; left = lambda u, far: round(max(0, min(_nums[u]) - _tip[u][0] + far) * 70) * 10; g = lambda us: "[" + " ".join(f"uni{u:04X}" + x for u in us for x in ("", ".bare") if not x or u in _bare) + "]"
    for signs, far in (("uni11C31", .52), ("uni11C38 uni11C39", .62), ("uni11C3A uni11C3B", .74), ("uni11C38.g", .34), ("uni11C39.g uni11C3A.g uni11C3B.g", .46)):
        for v in sorted({right(u, far) for u in _tip} - {0}):
            out += [f"pos {g(u for u in _tip if right(u, far) == v)} {m} [{signs}]' <0 0 {v} 0>;" for m in ("", _low)]
    for signs, far in (("uni11C31", .36), ("uni11C38 uni11C39 uni11C3A uni11C3B", .46), ("uni11C38.g uni11C39.g uni11C3A.g uni11C3B.g", .86)):
        for v in sorted({left(u, far) for u in _tip} - {0}):
            out += [f"pos {g(u for u in _tip if left(u, far) == v)}' <{v} 0 {v} 0> {m} [{signs}];" for m in ("", _low)]
    return "feature dist {\n " + "\n ".join(out) + "\n} dist;\n"


FEATURES += _room()
_m = [chr(u) for u in MARKS_]; _c = [chr(u) for u in _heads]; _words += " " + " ".join(a + "\U00011C3F" + b for a in _c for b in _c[::5]) + " " + " ".join(l + m + "\U00011C3D" for l in _c[::4] for m in _m[:-3])
QA = dict(
    code="Bhks", ocr=None, letters=[c for c in _l if c not in "𑰯𑰾"], words=_words, ref="𑰎", marks=_m, joined=False,
    trusted=["npm/noto-sans-bhaiksuki"], pointed=_words, room=(-1100, 1900), touch="[𑰰-𑰻]|𑰨𑰿", bases=[chr(u) for u in _heads])
ACCEPTED = {"a sharp corner in bold, drawn like the corners of Arbux Sans's Z, N and M": "𑰃𑱕𑱟𑱣𑰮𑰰𑰱𑰛𑰟𑰣", "where two strokes meet": "𑰂𑰅𑰇𑰍𑰎𑰒𑰜𑰠𑰦𑰪𑰭𑰯𑱗𑱠𑱤𑱧𑱫𑱬𑰸𑰹𑰺𑰻𑰏𑰑𑰧", "small second and joined letters: a corner or a curl where two strokes meet, looked at one by one": "uni11C0E.bare uni11C12.bare uni11C1C.bare uni11C26.bare uni11C2A.bare uni11C2D.bare uni11C2E.bare uni11C0F.low uni11C11.low uni11C12.low uni11C1B.low uni11C1C.low uni11C1F.low uni11C20.low uni11C23.low uni11C26.low uni11C27.low uni11C2C.low uni11C2D.low uni11C2E.low".split()}      # looked at zoomed in (qa_zoom.py)
