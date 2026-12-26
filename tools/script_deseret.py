"""Arbux Deseret: original drawings for the alphabet made in Utah in the 1850s to spell English by sound. A labelled preview until it is reviewed.

Each small letter is its capital at a smaller size, so both come from one line of text (tools/alphabet.py).
What every character must look like: docs/scripts/deseret.txt.
"""
from alphabet import alphabet, table

FORMS, NOTES = table("""
10400 / M.08 .92 C.18 .98 .28 1 .36 1 h.74 .5 v.37 0 h0 .31 v.36 .62 C.55 .62 .70 .52 .74 .40 / a ring at the foot whose right side runs up and over to the left, like a round-topped partial sign
10401 / M.72 .92 C.64 .97 .56 1 .44 1 h.06 .76 C.06 .60 .2 .52 .38 .52 L.52 .52 M.38 .52 C.16 .52 0 .44 0 .26 v.42 0 C.56 0 .68 .03 .78 .08 / like the digit 3 facing the other way
10402 / M.52 .52 L.38 .52 C.18 .52 .06 .62 .06 .77 v.38 1 C.68 1 .84 .8 .84 .5 C.84 .2 .68 0 .38 0 h0 .26 C0 .43 .16 .52 .38 .52 / a round letter closed at the right, with a notch at the left whose bar points inside
10403 / O.42 .5 .42 .5 M.42 1 C.32 .70 .46 .50 .84 .50 / a tall ring with a curved line inside from the top to the right side
10404 / O.42 .5 .42 .5 / a tall ring, like Latin O
10405 / O.42 .5 .42 .5 M.42 1 L.42 0 / a tall ring with an upright through its middle
10406 / M.34 0 L.34 1 M0 .72 L.68 .36 / an upright crossed by a short slanting bar
10407 / M0 0 C.02 .16 .18 .24 .34 .24 C.56 .24 .72 .14 .74 0 L.74 1 / a tall upright at the right with a low arch at its left foot
10408 / M0 .32 L.64 0 L.64 1 / a tall upright with a short slanting stroke that rises from its foot to the left
10409 / M0 .30 L.38 0 L.54 .30 L.96 0 L.96 1 / a low zigzag that ends in a tall upright at the right
1040A / M0 0 L0 1 M0 .82 C.10 .74 .22 .70 .34 .70 C.56 .70 .70 .82 .76 .98 / an upright with a cup at the right of its top
1040B / M.72 0 L.72 .66 v.36 1 h0 .73 C0 .52 .2 .44 .72 .44 / like the digit 9 with a straight stem
1040C / M.44 1 L.44 .25 v.22 0 h0 .25 v.42 .5 L.52 .5 h.92 .24 C.92 .14 .86 .06 .76 0 / a tall stem that ends in a ring at the left foot, with a hook at the right foot
1040D / M.52 .52 L.38 .52 C.18 .52 .06 .62 .06 .77 v.38 1 C.68 1 .84 .8 .84 .5 C.84 .2 .68 0 .38 0 h0 .26 C0 .43 .16 .52 .38 .52 L.84 .52 M.46 1 L.42 .52 / like 𐐂 with a slanting line across the upper half
1040E / M.06 1 C0 .7 0 .5 0 .3 C0 .1 .1 0 .24 0 h.50 .26 L.50 .56 M.50 .26 v.76 0 C.90 0 1.0 .1 1.0 .3 C1.0 .5 1.0 .7 .94 1 / like a tall Greek omega
1040F / W 0.6 M .62 0 L .36 .76 C .32 .92 .26 1 .17 1 h 0 .76 C 0 .60 .12 .50 .36 .50 C .62 .50 .94 .54 1.10 .72 M .62 0 L .92 1 / like Latin V whose left arm loops over, with a line from the loop across both arms
10410 / M.42 0 L.42 .78 C.42 .92 .50 1 .64 1 h.86 .74 v.44 .48 h0 .76 C0 .88 .05 .96 .12 1 / a stem with a ring at its upper right and a hook at its upper left, like Greek phi
10411 / M0 1 L.64 1 L.64 0 / a bar at the top with a stem at its right end
10412 / M.80 1 L.80 0 M.50 .52 L.36 .52 C.16 .52 .06 .62 .06 .77 v.36 1 C.58 1 .74 .86 .80 .64 M.80 .36 C.74 .14 .58 0 .36 0 h0 .26 C0 .43 .14 .52 .36 .52 / like 𐐂 with a stem down its right side
10413 / M0 .70 C0 .92 .12 1 .32 1 h.68 .66 L.68 0 / a stem at the right that turns over to the left and hooks down
10414 / M.80 1 L.80 0 M.80 .70 C.74 .90 .58 1 .40 1 h0 .5 v.40 0 C.58 0 .74 .1 .80 .30 M0 .46 C.36 .46 .58 .60 .64 .88 / a tall round letter with a stem down its right side and a curved line inside
10415 / =C / like Latin C
10416 / M.72 .92 C.62 .98 .54 1 .40 1 h0 .74 v.40 .48 L.74 .48 L.36 0 / a C at the top whose foot runs into a slanting line, like the digit 5 turned over
10417 / M.46 .44 L.46 .25 C.46 .08 .38 0 .26 0 C.06 0 0 .3 0 .52 v.46 1 h.92 .52 C.92 .3 .86 0 .66 0 C.54 0 .46 .08 .46 .25 / a tall ring whose foot is notched, with a short upright inside from the notch
10418 / M.46 .30 L.46 .20 C.46 .08 .38 0 .26 0 C.06 0 0 .3 0 .52 v.46 1 h.92 .52 C.92 .3 .86 0 .66 0 C.54 0 .46 .08 .46 .20 M.44 1 C.38 .72 .52 .56 .92 .56 / the same as 𐐗 with a curved line inside from the top to the right side
10419 / M0 0 L0 .66 v.36 1 h.72 .73 C.72 .52 .52 .44 0 .44 / like Latin P with a round top
1041A / M0 .92 C.1 .98 .22 1 .34 1 h.64 .78 C.64 .62 .5 .53 .32 .53 L.16 .53 M.32 .53 C.56 .53 .72 .44 .72 .27 v.34 0 C.2 0 .1 .02 0 .08 / like the digit 3
1041B / =L / like Latin L
1041C / M0 1 L.58 .32 C.68 .18 .60 0 .43 0 C.26 0 .18 .18 .28 .32 L.86 1 / two slanting lines that cross and close in a ring at the foot, like Greek gamma
1041D / O.44 .77 .25 .23 O.44 .27 .31 .27 M.44 .54 C.28 .60 .12 .65 -.05 .67 M.44 .54 C.62 .50 .78 .46 .93 .42 / like the digit 8 with a short arm at each side
1041E / M.74 .92 C.62 .98 .56 1 .44 1 h0 .5 v.40 0 h.78 .31 v.40 .62 C.2 .62 .04 .5 0 .38 / like the digit 6
1041F / M0 0 L0 1 M0 .68 C.08 .90 .2 1 .38 1 h.76 .5 v.38 0 C.2 0 .08 .10 0 .32 / a tall round letter with a stem down its left side
10420 / =S / like Latin S
10421 / M.46 1 L.46 0 M.46 .62 C.42 .76 .34 .82 .23 .82 h0 .59 C0 .40 .2 .30 .46 .30 C.76 .30 .92 .40 .92 .58 C.92 .70 .84 .80 .74 .85 / a tall stem with a ring at its left and a hook that rises at its right
10422 / M0 1 L0 .34 v.34 0 h.70 .38 / like Latin J facing the other way
10423 / ~C / like Latin C facing left
10424 / M0 1 L0 .36 L.64 .72 L.64 0 / two uprights, the left one high and the right one low, joined by a slanting line
10425 / |N / like Latin N facing the other way
10426 / M0 .30 L.38 0 L.54 .30 L.96 0 L.96 1 M.64 .80 L1.24 .48 / the same as 𐐉 with a short slanting bar across the upright
10427 / W 0.7 O .44 .5 .44 .5 M .44 1 L .44 0 M .26 .62 L .62 .38 b 0.03+0 e 0.06+0 / a tall ring with an upright through its middle, crossed by a short slanting bar
""")
SMALL = {u: u + 0x28 for u in FORMS}
ABOUT = ("Deseret spells English by its sounds. The letters stand on the line and are narrow and round.\nSeveral pairs differ only by a line inside the letter, so that line must stay clear.\n"
         "Each small letter is its capital at a smaller size.")
alphabet(globals(), FORMS, SMALL, NOTES)
QA = dict(
    code="Dsrt", ocr=None, letters=[chr(u) for u in FORMS], words="𐐜 𐐇𐐤𐐘𐑊𐐮𐑇 𐑊𐐰𐑍𐑀𐐶𐐮𐐾 𐐆𐑆 𐐔𐐯𐑅𐐨𐑉𐐯𐐻 𐐸𐐬𐑋 𐐺𐐲𐐻 𐑁𐑉𐐱𐑋 𐐄𐑂𐐲𐑉 𐐎𐐲𐑌 𐐓𐐭", ref="𐐀",
    trusted=["npm/noto-sans-deseret", "ancient-scripts/Analecta_hint.ttf"], pointed="𐐜 𐐇𐐤𐐘𐑊𐐮𐑇 𐑊𐐰𐑍𐑀𐐶𐐮𐐾 𐐆𐑆 𐐔𐐯𐑅𐐨𐑉𐐯𐐻 𐐸𐐬𐑋 𐐺𐐲𐐻 𐑁𐑉𐐱𐑋 𐐄𐑂𐐲𐑉 𐐎𐐲𐑌 𐐓𐐭 𐐢𐐨𐑆 𐐁𐑂 𐐅𐑃")
ACCEPTED = {"a sharp corner in bold, drawn like the corners of Arbux Sans's Z, N and M": "𐐈𐐰𐐉𐐱𐐖𐐾𐐤𐑌𐐥𐑍𐐦𐑎", "where two strokes meet": "𐐞"}      # looked at zoomed in (qa_zoom.py)
