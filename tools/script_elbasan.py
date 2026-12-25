"""Arbux Elbasan: original drawings for the alphabet of the Elbasan Gospel, made in the middle of the 18th century for Albanian. A preview until people who read it approve it.

Greek-like letters, some tall and some with a stem below the line (tools/alphabet.py). What every character must look like: docs/scripts/elbasan.txt.
"""
from alphabet import alphabet, table

FORMS, NOTES = table("""
10500 / G M.40 .94 C.16 .90 .06 .72 .06 .52 C.06 .28 .20 .08 .42 .06 M.06 .52 L.55 .52 M.88 .86 C.66 .82 .55 .70 .55 .54 C.55 .38 .66 .24 .88 .22 / two letters C, a tall one and a lower one, tied by a bar
10501 / G M.80 .94 L.08 .06 L.82 .06 L.08 .94 / like Latin X closed by a bar at the foot
10502 / G M.06 .94 L.50 .74 C.70 .64 .78 .52 .78 .36 C.78 .18 .64 .06 .46 .06 L.12 .06 M.12 .60 L.12 -.34 / a stem that drops below the line, with a wide bowl that starts from a slanting stroke at the upper left
10503 / G M.06 .34 L.06 .48 C.06 .64 .14 .71 .27 .71 C.42 .71 .50 .62 .50 .46 L.50 .30 C.50 .14 .58 .06 .71 .06 C.85 .06 .93 .15 .93 .32 L.93 1.26 / a low arch and a cup side by side; the right stem rises above the other letters
10504 / G M.08 .62 L.08 .06 L.72 .06 L.72 1.26 / a square cup whose right stem rises above the other letters
10505 / G M.08 .58 L.08 .06 L.72 .06 L.72 1.26 D.08 .90 / the same as 𐔄 with a dot above its short stem
10506 / G M.07 .92 L1.00 .92 L.53 .06 Z / a triangle that points down
10507 / G M.07 .94 L.85 .94 L.07 .06 L.80 .06 / like Latin Z
10508 / G M.48 .94 C.20 .92 .06 .72 .06 .48 C.06 .22 .22 .06 .42 .06 C.55 .06 .63 .11 .71 .16 L.71 -.34 / like Latin C with a stem down from its foot
10509 / G M.07 1.04 L.07 .34 C.07 .16 .20 .06 .40 .06 C.60 .06 .72 .16 .72 .29 C.72 .42 .60 .52 .42 .52 C.24 .52 .10 .42 .07 .30 / like Latin b
1050A / G M.04 .94 L.60 .94 C.42 .80 .33 .62 .33 .40 C.33 .18 .46 .06 .65 .06 C.83 .06 .93 .16 .93 .29 C.93 .42 .82 .52 .66 .52 C.50 .52 .38 .44 .34 .32 / like the digit 6 with a bar at its top
1050B / G M.42 .94 C.18 .90 .06 .72 .06 .50 C.06 .22 .28 .06 .62 .06 C1.00 .06 1.22 .24 1.22 .50 C1.22 .72 1.10 .84 .92 .84 C.74 .84 .63 .72 .63 .50 L.63 -.34 / like the Greek letter phi in one open stroke, its stem below the line
1050C / G M.38 .94 C.16 .92 .07 .80 .07 .66 C.07 .48 .20 .38 .42 .34 C.32 .00 .48 -.34 .80 -.34 C.92 -.34 1.00 -.31 1.06 -.25 / a small C on a bigger C that drops below the line
1050D / G M.07 .94 L.07 .06 L.79 .94 L.79 .06 / like Cyrillic И
1050E / G M.08 .94 L.08 .06 / an upright stroke
1050F / G M.08 .06 L.08 .94 L.72 .94 / like Greek capital gamma
10510 / G M.06 .06 L.56 .94 L1.06 .06 / like Greek capital lambda
10511 / G M.06 .06 L.56 .94 L1.06 .06 D.56 1.22 / the same as 𐔐 with a dot above
10512 / G M.08 1.26 L.08 .06 M.08 .82 L.74 .82 L.74 .06 / like a square Latin h
10513 / G M.07 .06 L.07 .94 L.79 .06 L.79 .94 / like Latin N
10514 / G M.50 .20 C.36 .10 .27 .06 .19 .06 C.10 .06 .06 .12 .06 .20 C.06 .40 .34 .58 .73 .94 L.73 -.34 / a stem that drops below the line, with a slanting stroke from its top that curls up at the foot
10515 / G M.04 .94 L.70 .94 L.70 .06 / a bar at the top and a stem down from its right end
10516 / G O.43 .5 .37 .44 / like Latin O
10517 / G M.08 .06 L.08 .94 L.73 .94 L.73 .06 / like Greek capital pi
10518 / G M.08 .94 L.08 .06 M.74 .94 L.08 .30 M.30 .51 L.84 .06 / like Latin K
10519 / G M.08 .62 L.08 .06 L.72 .06 M.72 1.26 L.72 -.34 / a square cup whose right stem is long above and below
1051A / G M.08 .58 L.08 .06 L.72 .06 M.72 1.26 L.72 -.34 D.08 .90 / the same as 𐔙 with a dot above its short stem
1051B / G M.76 .94 L.48 .94 C.20 .94 .07 .74 .07 .50 C.07 .26 .20 .06 .46 .06 L.70 .06 / like Latin C with straight ends
1051C / G M.08 .06 L.08 .94 L.73 .94 L.73 .06 M.08 .52 L.73 .52 / a square Latin A
1051D / G M.06 .94 L.55 .06 L1.04 .94 / like Latin V
1051E / G O.39 .65 .33 .59 M.06 .68 L.72 .68 / a tall ring with a bar across the middle
1051F / G M.06 .94 L.58 .58 C.74 .48 .80 .38 .80 .27 C.80 .14 .68 .06 .50 .06 C.32 .06 .20 .14 .20 .27 C.20 .38 .28 .50 .46 .62 L1.00 .94 / two strokes that cross, with a loop at the foot
10520 / G M.08 .94 L.08 -.34 M.08 .06 L.73 .06 L.73 .94 / a square Greek mu: a cup whose left stem drops below the line
10521 / G M.08 .94 L.08 .06 M.08 .36 C.20 .46 .30 .48 .42 .48 C.62 .48 .76 .34 .76 .08 C.76 -.14 .62 -.28 .44 -.34 / like Latin h whose right leg curves to the left below the line
10522 / G M.06 .94 L.54 .62 C.74 .48 .82 .38 .82 .26 C.82 .12 .68 .06 .50 .06 C.30 .06 .17 .14 .17 .27 C.17 .42 .30 .52 .54 .64 C.74 .74 .82 .86 .82 1.00 C.82 1.18 .66 1.26 .44 1.26 / the same loop as 𐔟, with a right arm that curls to the left high above the other letters
10523 / G M.78 .80 C.76 .90 .70 .94 .58 .94 C.34 .94 .11 .80 .11 .60 C.11 .34 .72 .44 .72 .02 C.72 -.22 .60 -.34 .38 -.34 C.18 -.34 .08 -.22 .06 -.02 / a tall Latin S that drops below the line
10524 / G M.06 .86 C.06 .58 .16 .48 .36 .48 C.56 .48 .67 .58 .67 .72 M.67 .86 L.67 .02 C.67 -.22 .56 -.34 .36 -.34 C.16 -.34 .08 -.24 .08 -.04 / like Latin y with a round foot
10525 / G M.08 .06 L.08 .94 L.72 .94 M.08 .56 L.62 .56 / like Latin F
10526 / G M.08 .94 L.08 .06 L.72 .06 / like Latin L
10527 / G M.06 .94 L.84 .06 M.08 .06 L.80 .94 / like Latin X
""")
ABOUT = "Elbasan letters stand on the line. Some rise above the others and some drop below the line, like small Latin and Greek letters."
alphabet(globals(), FORMS, words=NOTES, depth=0.25, arms=(0x10500, 0x10508, 0x10521))
QA = dict(
    code="Elba", ocr=None, letters=[chr(u) for u in FORMS], words="𐔀𐔞𐔛𐔀 𐔁𐔇𐔓 𐔂𐔈𐔐 𐔃𐔉𐔒 𐔄𐔊𐔔 𐔅𐔋𐔕 𐔆𐔌𐔖 𐔍𐔎𐔏 𐔑𐔗𐔘 𐔙𐔚𐔜 𐔝𐔟𐔠 𐔡𐔢𐔣 𐔤𐔥𐔦𐔧", ref="𐔗",
    trusted=["npm/noto-sans-elbasan", "noto/NotoSansElbasan-Regular.ttf"], pointed="𐔀𐔞𐔛𐔀 𐔁𐔇𐔓 𐔂𐔈𐔐 𐔃𐔉𐔒 𐔄𐔊𐔔 𐔅𐔋𐔕 𐔆𐔌𐔖 𐔍𐔎𐔏 𐔑𐔗𐔘 𐔙𐔚𐔜 𐔝𐔟𐔠 𐔡𐔢𐔣 𐔤𐔥𐔦𐔧")
ACCEPTED = {"a sharp corner in bold, drawn like the corners of Arbux Sans's Z, N and M": "𐔁𐔆𐔇𐔈𐔊𐔍𐔓𐔔"}      # looked at zoomed in (qa_zoom.py)
