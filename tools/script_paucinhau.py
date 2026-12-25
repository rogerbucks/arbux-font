"""Arbux Pau Cin Hau: original drawings for the alphabet Pau Cin Hau made around 1902 for the Tedim language of Burma. A preview until native readers approve it.

Capital-like letters and tone signs built from uprights, ticks and dots (tools/alphabet.py). What every character must look like: docs/scripts/paucinhau.txt.
"""
from alphabet import alphabet, table

FLAG = "M.06 .06 L.06 .94 L.35 .64"
FOOT = "M.06 .94 L.06 .06 L.36 .36"
FORMS, NOTES = table(f"""
11AC0 / G W.8 M.80 .88 C.70 .92 .60 .94 .50 .94 C.22 .94 .06 .76 .06 .50 C.06 .24 .22 .06 .48 .06 C.68 .06 .80 .14 .80 .27 C.80 .38 .74 .45 .64 .45 C.52 .45 .44 .34 .44 .18 M.44 .94 L.44 .06 / like Latin C with a stem inside whose foot is tied to a small round bowl
11AC1 / G O.46 .5 .40 .44 M.15 .80 C.36 .66 .36 .34 .15 .20 / like Latin O with a curve inside its left side
11AC2 / G M.72 .88 C.62 .93 .54 .94 .48 .94 C.22 .94 .06 .76 .06 .50 C.06 .24 .22 .06 .48 .06 C.54 .06 .62 .07 .70 .11 / like Latin C
11AC3 / G O.45 .5 .39 .44 M.16 .20 C.30 .40 .60 .40 .74 .20 / like Latin O with a low arch inside its foot
11AC4 / G M.06 .06 L.06 .94 L.36 .94 C.54 .94 .61 .86 .61 .74 C.61 .60 .52 .53 .36 .53 L.06 .53 M.36 .53 C.54 .53 .64 .44 .64 .30 C.64 .14 .54 .06 .36 .06 L.06 .06 / like Latin B
11AC5 / G M.02 .94 L.38 .94 M.18 .94 L.18 .36 C.18 .16 .30 .06 .50 .06 C.72 .06 .82 .16 .82 .36 L.82 .94 / like Latin U with a bar across the top of its left side
11AC6 / G M.06 .06 L.06 .62 C.06 .82 .18 .94 .38 .94 C.60 .94 .70 .82 .70 .62 L.70 .06 M.50 .06 L.90 .06 / a tall arch with a bar under its right foot
11AC7 / G M.04 .88 C.12 .92 .18 .94 .26 .94 C.46 .94 .56 .84 .56 .68 C.56 .50 .46 .41 .26 .41 L.08 .41 L.08 .06 L.58 .06 / like the digit 2 with square corners at its foot
11AC8 / G M.04 .84 C.14 .90 .24 .94 .34 .94 C.62 .94 .76 .76 .76 .50 C.76 .20 .60 .06 .36 .06 C.16 .06 .06 .14 .06 .26 C.06 .38 .16 .44 .32 .44 C.50 .44 .60 .36 .70 .26 / like Latin e turned half round
11AC9 / G M.06 .94 L.06 .06 M.06 .56 L.58 .94 / a stem with a slanting arm to the upper right
11ACA / G M.02 .92 C.10 .94 .14 .94 .20 .94 C.46 .94 .57 .76 .57 .50 C.57 .24 .46 .06 .20 .06 C.14 .06 .10 .06 .02 .08 M1.04 .94 L.60 .50 L1.04 .06 / a C facing left and an arrow head back to back
11ACB / G M.10 .40 L.78 .70 C.74 .86 .62 .94 .46 .94 C.20 .94 .06 .74 .06 .50 C.06 .24 .20 .06 .46 .06 C.62 .06 .74 .12 .80 .22 / like Latin e with a slanting bar
11ACC / G M.60 .88 C.50 .93 .44 .94 .36 .94 C.18 .94 .10 .86 .10 .75 C.10 .62 .18 .53 .36 .53 L.50 .53 M.36 .53 C.16 .53 .06 .44 .06 .29 C.06 .14 .18 .06 .38 .06 C.48 .06 .56 .07 .63 .11 / like the digit 3 turned around
11ACD / G M.06 .94 L.06 .06 L.62 .94 L.62 .06 / like Cyrillic И
11ACE / G M.06 .94 L.06 .06 L.56 .06 / like Latin L
11ACF / G W.7 M.41 .94 C.41 .68 .46 .60 .60 .60 C.72 .60 .79 .68 .79 .77 C.79 .88 .68 .94 .52 .94 L.44 .94 C.20 .94 .06 .74 .06 .50 C.06 .26 .20 .06 .44 .06 L.52 .06 C.68 .06 .79 .12 .79 .23 C.79 .32 .72 .40 .60 .40 C.46 .40 .41 .32 .41 .06 / like Latin C whose two ends curl back in loops
11AD0 / G M.78 .88 C.68 .93 .58 .94 .48 .94 C.22 .94 .06 .76 .06 .50 C.06 .24 .22 .06 .48 .06 C.58 .06 .68 .07 .78 .12 M.46 .94 L.46 .06 / like Latin C with a stem through it
11AD1 / G M.02 .94 L.64 .94 L.06 .06 L.66 .06 / like Latin Z
11AD2 / G M.04 .88 C.14 .92 .20 .94 .28 .94 C.48 .94 .58 .84 .58 .68 C.58 .50 .48 .40 .28 .40 L.10 .40 L.10 .06 / like a question mark without its dot
11AD3 / G M.06 .94 L.06 .06 M.06 .50 C.14 .62 .24 .67 .36 .67 C.54 .67 .64 .58 .64 .42 L.64 .06 / like Latin h
11AD4 / G M.02 .94 L.18 .94 L.18 .06 M.18 .52 L.68 .52 M.68 .06 L.68 .70 C.68 .86 .74 .94 .83 .94 C.94 .94 .98 .86 .98 .76 C.98 .60 .86 .52 .68 .52 / like Latin H with a flag at its upper left and a loop at its upper right
11AD5 / G M.04 .94 C.28 .74 .62 .52 .62 .26 C.62 .12 .53 .06 .42 .06 C.31 .06 .22 .12 .22 .26 C.22 .52 .56 .74 .80 .94 / two strokes that cross, with a loop below
11AD6 / G M.08 .88 C.18 .93 .26 .94 .34 .94 C.50 .94 .58 .84 .58 .72 C.58 .58 .48 .52 .32 .46 C.14 .40 .06 .34 .06 .24 C.06 .12 .16 .06 .34 .06 C.44 .06 .52 .07 .62 .11 / like Latin S turned around
11AD7 / G M.06 .60 C.06 .82 .18 .94 .34 .94 C.52 .94 .61 .82 .61 .62 L.61 .06 / an arch whose left leg is short
11AD8 / G M.06 .06 L.44 .94 L.82 .06 M.20 .35 L.68 .35 / like Latin A
11AD9 / G M.60 .94 L.60 .12 C.50 .08 .42 .06 .34 .06 C.16 .06 .06 .16 .06 .34 C.06 .52 .16 .60 .32 .60 C.44 .60 .54 .58 .60 .54 / like Latin d
11ADA / G M.06 .68 C.06 .86 .14 .94 .26 .94 C.40 .94 .48 .84 .48 .64 L.48 .06 M.18 .41 L.74 .41 / a hook to the left at the top of a stem, crossed by a bar: like Latin f turned around
11ADB / G M.06 .06 L.44 .94 L.82 .06 / like Latin A without its bar
11ADC / G M.14 .94 C.06 .74 .06 .60 .06 .46 C.06 .20 .20 .06 .44 .06 C.70 .06 .83 .26 .83 .54 C.83 .80 .76 .94 .64 .94 C.54 .94 .48 .86 .48 .74 C.48 .56 .60 .44 .83 .46 / a deep cup with a loop at the upper right
11ADD / G M.02 .94 L.72 .94 M.37 .94 L.37 .06 / like Latin T
11ADE / G M.06 .94 L.06 .06 M.06 .52 L.56 .52 M.56 .06 L.56 .70 C.56 .86 .62 .94 .72 .94 C.83 .94 .87 .86 .87 .76 C.87 .60 .76 .52 .56 .52 / like Latin H with a loop at its upper right
11ADF / G M.06 .94 L.44 .06 L.82 .94 / like Latin V
11AE0 / G W.7 M.58 .92 C.46 .94 .40 .94 .34 .94 C.16 .94 .06 .82 .06 .54 L.06 .42 C.06 .16 .18 .06 .38 .06 C.58 .06 .70 .14 .70 .25 C.70 .35 .61 .41 .48 .41 L.36 .41 M.48 .41 C.60 .41 .67 .46 .67 .54 C.67 .64 .58 .69 .48 .69 C.40 .69 .36 .68 .30 .65 / a tall C whose foot goes on as a digit 3 inside it
11AE1 / G M.06 .06 L.06 .64 C.06 .84 .18 .94 .38 .94 C.58 .94 .69 .84 .69 .64 L.69 .06 / a tall arch
11AE2 / G M.06 .06 L.06 .94 L.30 .94 C.48 .94 .56 .84 .56 .67 C.56 .50 .48 .40 .30 .40 L.06 .40 / like Latin P
11AE3 / G W.85 M.04 .86 C.14 .92 .22 .94 .34 .94 C.54 .94 .66 .84 .66 .66 C.66 .44 .50 .32 .30 .32 C.16 .32 .08 .37 .08 .45 C.08 .54 .16 .59 .26 .59 C.42 .59 .50 .40 .50 .06 / like a question mark whose lower end loops round and crosses itself on its way down
11AE4 / G O.45 .5 .39 .44 / like Latin O
11AE5 / G W.65 M.06 .94 L.06 .06 / a tone sign: an upright stroke
11AE6 / G W.65 M.06 .94 L.06 .06 D.33 .50 1.2-7 / a tone sign: an upright stroke and a dot at its right
11AE7 / G W.65 M.06 .94 L.06 .06 D.33 .71 1.2-7 D.33 .27 1.2-7 / a tone sign: an upright stroke and two dots at its right
11AE8 / G W.65 M.06 .94 L.06 .06 M.34 .94 L.34 .06 / a tone sign: two upright strokes
11AE9 / G W.65 M.06 .94 L.06 .06 M.34 .94 L.34 .06 D.61 .50 1.2-7 / a tone sign: two upright strokes and a dot at the right
11AEA / G W.65 M.06 .94 L.06 .06 M.34 .94 L.34 .06 D.61 .71 1.2-7 D.61 .27 1.2-7 / a tone sign: two upright strokes and two dots at the right
11AEB / G W.65 {FLAG} / a tone sign: an upright stroke with a tick down from its top
11AEC / G W.65 {FLAG} D.33 .33 1.2-7 / a tone sign: an upright stroke with a tick down from its top, and a dot below the tick
11AED / G W.65 {FLAG} M.62 .06 L.62 .94 L.91 .64 / a tone sign: two upright strokes, each with a tick down from its top
11AEE / G W.65 {FLAG} M.62 .06 L.62 .94 L.91 .64 D.89 .33 1.2-7 / a tone sign: two upright strokes, each with a tick down from its top, and a dot at the right
11AEF / G W.65 D.10 .50 1.2-7 / a tone sign: a dot at mid height
11AF0 / G W.65 D.10 .71 1.2-7 D.10 .27 1.2-7 / a tone sign: two dots, one above the other
11AF1 / G W.65 M.02 .78 L.90 .78 L.66 .46 M.10 .42 L.98 .42 L.74 .12 / a tone sign: two bars, one above the other, each with a tick down to the left from its right end
11AF2 / G W.65 M.02 .78 L.90 .78 L.66 .46 M.10 .42 L.98 .42 L.74 .12 D.48 .15 1.2-7 / a tone sign: two bars with ticks, and a dot below
11AF3 / G W.65 {FOOT} / a tone sign: an upright stroke with a tick up from its foot
11AF4 / G W.65 {FOOT} D.33 .68 1.2-7 / a tone sign: an upright stroke with a tick up from its foot, and a dot above the tick
11AF5 / G W.65 {FOOT} D.33 .89 1.2-7 D.33 .60 1.2-7 / a tone sign: an upright stroke with a tick up from its foot, and two dots above the tick
11AF6 / G W.65 {FOOT} M.62 .94 L.62 .06 L.92 .36 / a tone sign: two upright strokes, each with a tick up from its foot
11AF7 / G W.65 {FOOT} M.62 .94 L.62 .06 L.92 .36 D.89 .68 1.2-7 / a tone sign: two upright strokes, each with a tick up from its foot, and a dot at the right
11AF8 / G W.65 {FOOT} M.62 .94 L.62 .06 L.92 .36 D.89 .89 1.2-7 D.89 .60 1.2-7 / a tone sign: two upright strokes, each with a tick up from its foot, and two dots at the right
""")
TONES = range(0x11AE5, 0x11AF9)
ABOUT = "Pau Cin Hau letters stand on the line and are as tall as capitals. Twenty tone signs follow the letters; they are made of uprights, ticks and dots."
alphabet(globals(), FORMS, words=NOTES, pairs=lambda a, b: a not in TONES and b not in TONES, arms=(0x11AC9,))
QA = dict(
    code="Pauc", ocr=None, letters=[chr(u) for u in FORMS], words="𑫀𑫛𑫥 𑫁𑫜𑫦 𑫂𑫝𑫧 𑫃𑫞𑫨 𑫄𑫟𑫩 𑫅𑫠𑫪 𑫆𑫡𑫫 𑫇𑫢𑫬 𑫈𑫣𑫭 𑫉𑫤𑫮 𑫊𑫕𑫯 𑫋𑫖𑫰 𑫌𑫗𑫱 𑫍𑫘𑫲 𑫎𑫙𑫳 𑫏𑫚𑫴", ref="𑫍",
    trusted=["npm/noto-sans-pau-cin-hau", "noto/NotoSansPauCinHau-Regular.ttf"], pointed="𑫀𑫛𑫥 𑫁𑫜𑫦 𑫂𑫝𑫧 𑫃𑫞𑫨 𑫄𑫟𑫩 𑫅𑫠𑫪 𑫆𑫡𑫫 𑫇𑫢𑫬 𑫈𑫣𑫭 𑫉𑫤𑫮 𑫊𑫕𑫯 𑫋𑫖𑫰 𑫌𑫗𑫱 𑫍𑫘𑫲 𑫎𑫙𑫳 𑫏𑫚𑫴 𑫐𑫑𑫵 𑫒𑫓𑫶 𑫔𑫛𑫷 𑫀𑫁𑫸")
ACCEPTED = {"a sharp corner in bold, drawn like the corners of Arbux Sans's Z, N and M": "𑫍𑫑𑫫𑫬𑫭𑫮𑫱𑫲𑫳𑫴𑫵𑫶𑫷𑫸"}      # looked at zoomed in (qa_zoom.py)
