"""Arbux Sunuwar: original drawings for the alphabet Krishna Bahadur Jentich made in 1942 for the Sunuwar language of Nepal and India. A preview until native readers approve it.

Capital-like letters with short serifs and hooks (tools/alphabet.py). What every character must look like: docs/scripts/sunuwar.txt.
"""
from alphabet import alphabet, table

FORMS, NOTES = table("""
11BC0 / G M.04 .94 C.20 .76 .54 .74 .71 .92 L.71 .08 C.54 .24 .20 .24 .04 .06 M.24 .80 L.24 .20 / a box whose top and foot bend inwards and stick out at the left
11BC1 / G M.04 .82 C.12 .90 .20 .94 .32 .94 C.56 .94 .70 .78 .70 .50 C.70 .20 .54 .06 .30 .06 C.16 .06 .06 .12 .06 .22 C.06 .32 .20 .44 .33 .50 C.46 .42 .62 .22 .72 .06 / like a round digit 2 with a pointed loop at its foot
11BC2 / G M.34 .94 L.34 .06 M.02 .06 L.66 .06 M.02 .53 L.64 .53 / a cross standing on a bar
11BC3 / G M.31 .94 L.31 .06 M.02 .42 L.61 .66 / a stem crossed by a slanting bar
11BC4 / G M.06 .06 L.06 .94 L.80 .06 M.38 .94 L.38 .06 / two stems crossed by a long slanting stroke from the top left
11BC5 / G M.05 .72 C.05 .86 .12 .94 .22 .94 C.40 .94 .50 .60 .48 .06 C.54 .26 .68 .42 .87 .46 / a hook that comes down to a point and rises again in a curve at the right
11BC6 / G M.25 .94 L.25 .06 M.02 .64 L.75 .64 C.60 .54 .50 .40 .50 .26 C.50 .12 .56 .06 .66 .06 C.74 .06 .76 .08 .80 .12 / a stem crossed by a bar that ends in a curved leg at the right
11BC7 / G M.06 .94 L.90 .94 M.12 .94 C.22 .60 .20 .24 .05 .06 M.48 .94 L.48 .06 M.84 .94 C.76 .60 .76 .24 .92 .06 / a bar at the top with a stem in the middle and a curved leg at each side
11BC8 / G M.02 .06 C.36 .08 .48 .16 .48 .40 L.48 .94 C.28 .90 .08 .76 .08 .66 C.08 .56 .18 .54 .30 .42 / like the digit 9 with a pointed top and an open bowl
11BC9 / G M.04 .10 C.12 .07 .18 .06 .26 .06 C.40 .06 .45 .12 .45 .26 L.45 .76 C.45 .88 .38 .94 .28 .94 C.14 .94 .06 .82 .06 .70 C.06 .58 .14 .53 .26 .53 L.40 .53 C.60 .53 .72 .62 .72 .80 L.72 .94 / like Latin g whose bowl runs on to the right and turns up
11BCA / G M.28 .94 C.12 .92 .06 .82 .06 .70 C.06 .56 .16 .48 .32 .48 C.46 .48 .57 .56 .57 .70 M.57 .94 L.57 .26 C.57 .12 .48 .06 .30 .06 C.20 .06 .12 .08 .05 .12 / like Latin y whose left side curls in at the top
11BCB / G M.25 .94 L.25 .06 M.02 .62 L.55 .62 L.66 .06 / a stem crossed by a bar that turns down at the right
11BCC / G M.54 .94 L.06 .50 L.54 .06 / an arrow head that points to the left
11BCD / G W.85 M.02 .94 C.20 .94 .37 .80 .37 .58 C.37 .44 .33 .38 .27 .38 C.18 .38 .15 .44 .15 .54 C.15 .82 .30 .94 .45 .94 C.60 .94 .68 .84 .68 .70 C.68 .48 .52 .36 .52 .20 C.52 .10 .58 .06 .66 .06 C.70 .06 .74 .08 .77 .11 / a flag that loops round and goes on as an arch with a hooked right foot
11BCE / G M.47 .94 L.47 .40 C.47 .16 .32 .07 .02 .06 M.22 .44 L.70 .68 / a stem whose foot turns to the left, crossed by a slanting bar
11BCF / G M .06 .94 L .40 .06 L .73 .94 M .38 .63 L .84 .63 b 0+1 / like Latin V with a bar across its right side
11BD0 / G M.32 .94 L.32 .28 M.04 .06 C.14 .22 .32 .28 .60 .28 / a stem standing on a curve that rises from the lower left
11BD1 / G O.36 .5 .30 .44 / like Latin O
11BD2 / G M.02 .94 L.54 .94 L.10 .06 M.08 .49 L.54 .49 / like the digit 7 with a bar through its stem
11BD3 / G M.06 .94 L.06 .06 M.06 .50 L.40 .16 C.44 .40 .56 .60 .74 .66 / a stem with a slanting stroke down to the right that turns up in a curve
11BD4 / G M.14 .06 L.60 .84 C.56 .90 .44 .94 .36 .94 C.16 .94 .06 .76 .06 .50 C.06 .22 .20 .06 .42 .06 C.54 .06 .62 .10 .70 .16 / like Latin C whose top turns back in a long slanting stroke to the foot
11BD5 / G M.02 .94 L.40 .94 L.40 .28 C.40 .12 .34 .06 .23 .06 C.12 .06 .06 .12 .06 .26 M.40 .58 L.86 .58 M.86 .94 L.86 .36 C.72 .36 .66 .28 .66 .20 C.66 .10 .74 .06 .82 .06 C.90 .06 .94 .08 .98 .12 / two stems tied by a bar, the left one with a hook at its foot and the right one ending in a small C
11BD6 / G M.02 .94 L.58 .94 L.58 .06 L.06 .20 L.30 .48 L.06 .60 L.28 .94 / a stem at the right, closed at the left by a zigzag
11BD7 / G M.02 .94 L.76 .94 M.36 .94 L.36 .36 C.40 .50 .46 .56 .56 .56 C.68 .56 .75 .46 .75 .34 C.75 .16 .60 .06 .42 .06 C.26 .06 .14 .12 .06 .22 / a bar at the top, a short stem and a round stroke like the foot of the digit 5
11BD8 / G M.04 .94 L.50 .94 L.50 .30 C.50 .14 .44 .06 .30 .06 C.14 .06 .06 .16 .06 .28 C.06 .46 .24 .54 .44 .54 C.70 .54 .82 .44 .82 .26 C.82 .16 .82 .12 .80 .06 / a flag and a stem with a round loop at the left of its foot, whose end crosses to the right and turns down
11BD9 / G M.79 .94 C.76 .56 .60 .06 .34 .06 C.16 .06 .06 .24 .06 .50 C.06 .76 .16 .94 .34 .94 C.60 .94 .76 .44 .79 .06 / like Greek alpha
11BDA / G M.10 .94 L.64 .94 C.54 .78 .42 .64 .22 .54 C.50 .58 .63 .46 .63 .32 C.63 .14 .50 .06 .34 .06 C.20 .06 .12 .10 .04 .18 / like the digit 3 with a flat top
11BDB / G M.06 .06 L.06 .94 L.52 .94 L.52 .22 C.52 .10 .58 .06 .64 .06 C.70 .06 .73 .08 .76 .11 / two stems under a bar, the right one with a hooked foot
11BDC / G M.06 .94 L.06 .30 C.06 .14 .16 .06 .30 .06 C.46 .06 .55 .14 .55 .30 L.55 .94 L.76 .94 / a deep cup with a flag to the right at its upper right
11BDD / G M.06 .94 C.28 .80 .42 .60 .42 .20 M.92 .76 C.72 .70 .60 .48 .58 .20 M.04 .06 C.18 .16 .30 .20 .48 .20 C.64 .20 .78 .16 .92 .06 / two curves that rise and part from a low arch
11BDE / G M.08 .94 L.66 .94 L.06 .06 M.42 .56 L.80 .06 / a bar at the top and two slanting legs, like the digit 7 with a second leg
11BDF / G M.02 .94 L.62 .94 L.06 .06 L.66 .06 M.33 .47 L.66 .47 / like Latin Z with a short bar at the middle
11BE0 / G M.06 .94 L.06 .52 M.06 .64 C.14 .74 .24 .80 .36 .80 C.54 .80 .64 .64 .64 .44 C.64 .20 .50 .06 .32 .06 C.20 .06 .12 .08 .04 .14 / like Latin C facing left with a short upright at the left of its top
11BE1 / G M.02 .94 C.18 .92 .24 .76 .22 .56 L.16 .22 C.28 .10 .42 .06 .58 .06 C.74 .06 .90 .12 1.02 .22 C.92 .50 .90 .94 1.08 .94 C1.24 .94 1.28 .72 1.14 .56 M.58 .94 L.58 .06 / a wide cup with a stem in its middle, its left side turning out and its right side curling over at the top
11BF0 / G O.35 .5 .29 .44 M.10 .34 L.60 .66 / the digit 0: a ring with a slanting stroke inside
11BF1 / G M.06 .94 L.06 .06 / the digit 1: an upright stroke
11BF2 / G M.31 .94 L.31 .06 M.02 .58 L.61 .82 M.02 .22 L.61 .46 / the digit 2: a stem crossed by two slanting bars
11BF3 / G M.31 .94 L.31 .06 M.02 .58 L.61 .82 M.02 .22 L.31 .34 / the digit 3: like the digit 2, but the lower bar stops at the stem
11BF4 / G M.06 .06 L.06 .94 L.52 .94 L.52 .06 Z / the digit 4: a tall box
11BF5 / G M.06 .06 L.06 .94 L.52 .94 L.52 .06 Z M.06 .50 L.52 .50 / the digit 5: a tall box with a bar across the middle
11BF6 / G M.66 .06 L.66 .94 L.38 .94 C.38 .56 .28 .26 .06 .06 Z / the digit 6: a closed shape with a straight right side and a curved left side, wider at the foot
11BF7 / G M.06 .06 L.06 .94 L.60 .94 C.60 .50 .66 .26 .80 .06 Z M.34 .94 L.34 .06 / the digit 7: a closed box, wider at the foot, with a stem in the middle
11BF8 / G M.06 .06 L.62 .94 M.06 .94 L.62 .06 / the digit 8: like Latin X
11BF9 / G M.06 .94 L.06 .06 M.06 .63 L.38 .63 M.38 .82 L.38 .44 / the digit 9: a stem with a bar to the right that ends in a short upright
""")
ABOUT = "Sunuwar letters stand on the line and are as tall as capitals."
alphabet(globals(), FORMS, words=NOTES, arms=(0x11BCC, 0x11BCF, 0x11BF2, 0x11BF9))
QA = dict(
    code="Sunu", ocr=None, letters=[chr(u) for u in FORMS], words="𑯑𑯁𑯂 𑯃𑯄𑯅 𑯆𑯇𑯈 𑯉𑯊𑯋 𑯌𑯍𑯎 𑯏𑯐𑯒 𑯓𑯔𑯕 𑯖𑯗𑯘 𑯙𑯚𑯛 𑯜𑯝𑯞 𑯟𑯠𑯀", ref="𑯛",
    trusted=["npm/noto-sans-sunuwar"], pointed="𑯑𑯁𑯂 𑯃𑯄𑯅 𑯆𑯇𑯈 𑯉𑯊𑯋 𑯌𑯍𑯎 𑯏𑯐𑯒 𑯓𑯔𑯕 𑯖𑯗𑯘 𑯙𑯚𑯛 𑯜𑯝𑯞 𑯟𑯠𑯀𑯡 𑯱𑯲𑯳 𑯴𑯵𑯶 𑯷𑯸𑯹𑯰")
ACCEPTED = {"a sharp corner in bold, drawn like the corners of Arbux Sans's Z, N and M": "𑯀𑯄𑯆𑯒𑯖𑯚𑯞𑯟𑯶𑯷"}      # looked at zoomed in (qa_zoom.py)
