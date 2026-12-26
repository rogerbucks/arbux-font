"""Arbux Ol Chiki: original drawings for the alphabet Raghunath Murmu made in 1925 for Santali. A labelled preview until native readers approve it.

The letters mix pointed corners with round strokes (tools/alphabet.py). What every character must look like: docs/scripts/olchiki.txt.
"""
from alphabet import alphabet, table

FORMS, NOTES = table("""
1C50 / G O.33 .5 .27 .44 / the digit 0: a tall narrow ring
1C51 / G M.54 .94 L.54 .52 L.05 .92 C.08 .52 .24 .20 .54 .07 / the digit 1: a short upright, a line up to the top left, and a curve down to the lower right
1C52 / G O.35 .80 .17 .14 M.47 .71 L.12 .40 C-.02 .26 .06 .06 .32 .06 C.46 .06 .54 .12 .58 .24 / the digit 2: a ring at the top on a round stroke like the digit 2
1C53 / G W 0.5 O .24 .81 .15 .13 M .35 .72 L .11 .50 C .00 .36 .12 .18 .54 .06 M .28 .66 L .54 .54 L .54 .94 / the digit 3: a ring at the top, an upright at its right, and a curve down to the lower right
1C54 / G M.54 .94 C.24 .90 .06 .68 .06 .42 C.06 .20 .16 .06 .32 .06 C.48 .06 .56 .20 .50 .36 C.42 .28 .24 .32 .13 .62 / the digit 4: a tall curve whose foot closes in a pointed drop
1C55 / G M.28 .94 C.14 .76 .06 .56 .06 .36 C.06 .16 .18 .06 .34 .06 C.50 .06 .60 .15 .61 .28 C.42 .28 .34 .36 .34 .48 C.34 .60 .44 .70 .60 .72 / the digit 5: a big curve at the left that turns up into a smaller c
1C56 / G M.58 .06 C.22 .24 .06 .40 .06 .58 C.06 .80 .22 .94 .44 .94 C.56 .94 .63 .87 .63 .77 C.63 .66 .55 .60 .44 .60 C.32 .60 .22 .72 .10 .96 / the digit 6: a big curve at the left whose top turns into a small ring
1C57 / G W 0.6 M .06 .92 L .24 .72 C .28 .88 .36 .94 .44 .94 C .58 .94 .62 .84 .54 .75 L .12 .37 C -.02 .24 .08 .06 .32 .06 C .46 .06 .54 .12 .59 .24 / the digit 7: like the digit 2 with a short tick at its upper left
1C58 / G M.76 .30 C.76 .13 .62 .06 .40 .06 C.16 .06 .06 .13 .06 .30 L.06 .78 C.06 .88 .12 .94 .23 .94 C.40 .94 .46 .60 .66 .60 C.78 .60 .82 .68 .82 .77 C.82 .87 .76 .94 .66 .94 C.46 .94 .34 .62 .06 .34 / the digit 8: a cup whose left side rises into a loop that lies on its side
1C59 / G M.46 .94 C.20 .86 .06 .68 .06 .44 C.06 .20 .20 .06 .40 .06 C.60 .06 .72 .20 .72 .42 C.72 .56 .65 .64 .54 .64 C.42 .64 .36 .56 .36 .45 C.36 .32 .46 .26 .66 .26 / the digit 9: a big curve at the left that turns up into a ring at the right
1C5A / G W 0.4 M .00 .66 L .19 .66 L .05 .88 C .16 .92 .24 .94 .34 .94 C .60 .94 .74 .74 .74 .48 C .74 .24 .60 .06 .40 .06 C .24 .06 .13 .14 .07 .27 L .58 .82 / a tall round letter with a hook at its upper left and a slanting line across it
1C5B / G O.45 .5 .39 .44 / like Latin O
1C5C / G M.66 .82 C.60 .90 .52 .94 .40 .94 C.18 .94 .06 .74 .06 .5 C.06 .24 .20 .06 .42 .06 C.64 .06 .74 .20 .77 .40 C.50 .28 .32 .34 .32 .47 C.32 .57 .40 .62 .50 .62 L.80 .62 / like Latin G with a c inside
1C5D / G M .06 .60 C .08 .82 .20 .94 .42 .94 C .54 .94 .64 .88 .70 .78 L .36 .49 L .70 .20 C .64 .12 .54 .06 .42 .06 C .20 .06 .08 .16 .06 .40 M .62 .49 L .90 .49 b 0+2 / like the digit 3 with a pointed middle and a short bar at the right
1C5E / G M.06 .94 L.06 .06 M.06 .74 L.30 .94 C.50 .88 .60 .76 .60 .60 C.60 .44 .50 .31 .30 .24 L.06 .44 / a stem with a pointed bowl at the right of its upper part
1C5F / G W 0.5 M -.02 .62 L .13 .64 L .05 .90 C .12 .93 .18 .94 .26 .94 C .48 .94 .58 .74 .58 .48 C .58 .24 .48 .06 .32 .06 C .17 .06 .08 .16 .06 .28 L .44 .80 L .62 .94 C .74 .84 .84 .66 .84 .46 C .84 .28 .77 .12 .66 .04 / the same as ᱚ with a second curve down its right side
1C60 / G M.06 .94 L.06 .26 L.30 .06 C.50 .12 .60 .26 .60 .42 C.60 .56 .50 .69 .30 .76 L.06 .56 / a stem with a pointed bowl at the right of its lower part
1C61 / G M.06 .94 L.06 .06 M.06 .34 L.38 .06 C.56 .16 .66 .32 .66 .5 C.66 .68 .57 .84 .40 .94 / a stem with a big curve at its right, joined to it by a slanting line at the foot
1C62 / G M.66 .94 L.66 .06 M.66 .34 L.34 .06 C.16 .16 .06 .32 .06 .5 C.06 .68 .15 .84 .32 .94 / a stem at the right with a big curve at its left, joined to it by a slanting line at the foot
1C63 / G M.06 .74 C.06 .88 .15 .94 .27 .94 C.42 .94 .48 .82 .48 .65 C.48 .47 .42 .37 .30 .37 C.20 .37 .12 .42 .06 .52 C.06 .22 .20 .06 .42 .06 C.66 .06 .76 .28 .76 .5 C.76 .68 .70 .84 .62 .94 / a small round hook inside a tall curve that is open at the top
1C64 / G M.08 .80 C.16 .90 .26 .94 .38 .94 C.50 .94 .60 .90 .66 .84 L.06 .06 M.57 .73 L.57 .06 / a slanting line and an upright under a curved cap
1C65 / G M.60 .20 C.52 .10 .42 .06 .30 .06 C.18 .06 .08 .10 .02 .16 L.62 .94 M.11 .27 L.11 .94 / an upright and a slanting line on a curved foot
1C66 / G M.24 .94 C.12 .80 .06 .66 .06 .48 C.06 .30 .14 .16 .27 .06 L.46 .30 L.65 .06 C.78 .16 .86 .30 .86 .48 C.86 .66 .80 .80 .68 .94 / two tall curves, joined at the foot by a pointed peak
1C67 / G M.60 .94 L.60 .06 M.60 .74 L.36 .94 C.16 .88 .06 .76 .06 .60 C.06 .44 .16 .31 .36 .24 L.60 .44 / a stem at the right with a pointed bowl at the left of its upper part
1C68 / G W.8 M.04 .94 C.42 .90 .62 .68 .62 .42 C.62 .26 .52 .14 .38 .06 L.20 .28 L.03 .06 M.05 .72 L.53 .20 / a big curve from the upper left to the foot, a zigzag at the foot, and a slanting line inside
1C69 / G M.06 .94 L.06 .52 C.10 .64 .18 .72 .30 .78 C.48 .70 .58 .58 .58 .42 C.58 .26 .50 .14 .34 .06 L.04 .30 / a short stem at the upper left with a big pointed bowl that is open at the lower left
1C6A / G M.22 .36 L.22 .70 C.22 .88 .28 .94 .42 .94 C.56 .94 .62 .88 .62 .70 L.62 .36 M.06 .22 C.24 .02 .60 .02 .78 .22 L.62 .36 C.50 .27 .34 .27 .22 .36 Z / like a bell: a tall arch on a crescent
1C6B / G W .4 M .27 .52 L .20 .52 C .10 .52 .06 .57 .06 .64 C .06 .78 .22 .87 .44 .96 C .66 .87 .82 .78 .82 .64 C .82 .57 .78 .52 .68 .52 L .61 .52 b 0+.5 e 0+.5 M .44 .74 L .44 .20 L .17 .29 C .17 .13 .28 .05 .44 .05 C .62 .05 .70 .13 .70 .29 / a pointed cap over a cup, with an upright between them
1C6C / G M.24 .06 C.12 .20 .06 .34 .06 .52 C.06 .70 .14 .84 .27 .94 L.46 .70 L.65 .94 C.78 .84 .86 .70 .86 .52 C.86 .34 .80 .20 .68 .06 / two tall curves, joined at the top by a pointed dip
1C6D / G W .8 M .24 .06 C .10 .24 .06 .40 .06 .56 C .06 .80 .18 .94 .40 .94 C .60 .94 .76 .78 .76 .52 C .68 .62 .60 .66 .52 .66 C .38 .66 .32 .54 .32 .37 C .32 .16 .42 .06 .55 .06 C .68 .06 .75 .15 .75 .28 b 0+2 / a tall arch whose right side turns into a c inside
1C6E / G M.06 .73 C.08 .88 .18 .94 .33 .94 C.48 .94 .60 .88 .66 .77 L.05 .24 C.12 .12 .23 .06 .37 .06 C.52 .06 .62 .12 .65 .26 / like Latin Z with a curved top and foot
1C6F / G M.05 .74 C.16 .90 .30 .94 .46 .94 C.62 .94 .74 .90 .82 .84 L.66 .64 L.66 .11 M.26 .88 L.26 .36 L.10 .16 C.20 .08 .32 .06 .46 .06 C.64 .06 .78 .10 .88 .26 / two uprights between a curved top and a curved foot
1C70 / G M.28 .93 C.13 .82 .06 .66 .06 .5 C.06 .24 .22 .10 .46 .06 L.46 .94 C.70 .90 .86 .76 .86 .5 C.86 .34 .79 .18 .64 .07 / a round letter with an upright through its middle, open at the upper left and the lower right
1C71 / G M.03 .86 C.12 .92 .22 .94 .33 .94 C.48 .94 .58 .88 .64 .72 M.14 .90 L.14 .14 e 0.06+0 M.55 .85 L.05 .18 C.12 .10 .21 .06 .33 .06 C.48 .06 .57 .12 .61 .24 / an upright and a slanting line between a curved top and a curved foot
1C72 / G M.65 .14 C.56 .08 .46 .06 .35 .06 C.20 .06 .10 .12 .04 .28 M.54 .10 L.54 .86 e 0.06+0 M.13 .15 L.63 .82 C.56 .90 .47 .94 .35 .94 C.20 .94 .11 .88 .07 .76 / a slanting line and an upright between a curved top and a curved foot
1C73 / G M.06 .66 C.08 .84 .20 .94 .40 .94 C.64 .94 .80 .76 .80 .50 C.80 .24 .64 .06 .40 .06 C.20 .06 .08 .16 .06 .34 O.55 .5 .25 .22 / a C facing left with a ring inside, at the right
1C74 / G M.06 .94 L.06 .06 M.06 .60 L.38 .94 C.56 .82 .66 .66 .66 .46 C.66 .30 .58 .16 .44 .06 / a stem with a big curve at its right, joined to it by a slanting line at the top
1C75 / G M.28 .07 C.13 .18 .06 .34 .06 .5 C.06 .76 .22 .90 .46 .94 L.46 .06 C.70 .10 .86 .24 .86 .5 C.86 .66 .79 .82 .64 .93 / a round letter with an upright through its middle, open at the lower left and the upper right
1C76 / G M.06 .74 C.06 .88 .14 .94 .26 .94 C.41 .94 .47 .82 .47 .65 C.47 .47 .41 .38 .30 .38 C.20 .38 .12 .42 .06 .52 C.06 .22 .20 .06 .42 .06 C.64 .06 .74 .20 .74 .40 L.74 .58 D.74 .83 / a small round hook inside a cup, with a dot above its right side
1C77 / G M .11 .60 C .07 .54 .06 .48 .06 .38 C .06 .24 .12 .14 .22 .06 L .43 .28 L .62 .06 C .76 .14 .85 .30 .85 .48 C .85 .74 .68 .94 .44 .94 C .30 .94 .23 .86 .23 .77 C .23 .60 .44 .50 .85 .48 b 0+1 / a round letter with a pointed peak at its foot and a loop at its top
1C78 / G D.09 .90 / a dot at the top: a sign that changes the vowel or the consonant before it
1C79 / G D.09 .08 / a dot on the line: a sign that changes the vowel before it
1C7A / G D.09 .64 D.09 .08 / two dots, one above the other
1C7B / G M.04 .55 C.10 .70 .20 .71 .31 .63 C.42 .55 .52 .56 .58 .71 / a wave at the middle: a sign that makes the vowel before it long
1C7C / G M.04 .63 L.34 .63 / a short bar at the middle
1C7D / G M.06 .36 L.20 .06 C.44 .14 .62 .36 .62 .60 C.62 .82 .52 .94 .37 .94 C.22 .94 .14 .86 .14 .75 C.14 .58 .28 .44 .50 .34 / a round letter that comes to a point at its foot, with a line across it
1C7E / G M.06 .70 L.06 .12 / a short upright: punctuation, the end of a sentence
1C7F / G M.06 .70 L.06 .12 M.37 .70 L.37 .12 / two short uprights: punctuation, the end of a section
""")
SIGNS = [*range(0x1C78, 0x1C7D), 0x1C7E, 0x1C7F]
ABOUT = ("Ol Chiki letters stand on the line and are all the same height. Round strokes meet slanting lines in sharp corners, and the corners must stay sharp.\n"
         "Dots, a wave and a short bar after a letter change its sound; they are separate characters, not marks on top of the letter.")
alphabet(globals(), FORMS, words=NOTES, bold=0.88, pairs=lambda a, b: a not in SIGNS and b not in SIGNS and not 0x1C50 <= a <= 0x1C59 and not 0x1C50 <= b <= 0x1C59)
QA = dict(
    code="Olck", ocr=None, letters=[chr(u) for u in FORMS if u not in SIGNS], words="ᱥᱟᱱᱛᱟᱲᱤ ᱯᱟᱹᱨᱥᱤ ᱚᱞ ᱪᱤᱠᱤ ᱡᱚᱛᱚ ᱦᱚᱲ ᱵᱤᱨ ᱫᱟᱜ ᱜᱷ ᱢᱮᱱ ᱧᱩᱛᱩᱢ ᱡᱤᱣᱤ", ref="ᱟ",
    trusted=["npm/noto-sans-ol-chiki", "noto/NotoSansOlChiki-Regular.ttf"], pointed="ᱡᱚᱛᱚ ᱢᱟᱱᱢᱤ ᱠᱚ ᱵᱷᱨᱟᱹ ᱟᱨ ᱥᱟᱹᱠᱷᱭᱟᱹ ᱧᱟᱢ ᱫᱟᱲᱮᱭᱟᱜ ᱠᱟᱱᱟ᱾ ᱑᱒ ᱓᱔ ᱕᱖ ᱗᱘ ᱙᱐")
ACCEPTED = {"a sharp corner in bold, drawn like the corners of Arbux Sans's Z, N and M": "᱑᱓᱔ᱚᱣᱩᱫᱭᱶ", "where two strokes meet": "᱒"}      # looked at zoomed in (qa_zoom.py)
