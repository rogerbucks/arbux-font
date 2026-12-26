"""Arbux Wancho: original drawings for the alphabet Banwang Losu made around 2010 for the Wancho language of India. A preview until native readers approve it.

Letters look handwritten; a dot inside a letter makes another letter (tools/alphabet.py). What every character must look like: docs/scripts/wancho.txt.
"""
from alphabet import alphabet, table

AA = "M.06 .06 L.42 .78 C.46 .88 .38 .94 .28 .94 C.17 .94 .11 .88 .11 .79 C.11 .67 .24 .62 .42 .62 C.58 .62 .72 .68 .84 .78 L.58 .06"
SA = "W.85 M.28 .82 C.34 .68 .50 .64 .64 .64 C.84 .64 .94 .74 .94 .83 C.94 .91 .86 .94 .78 .94 C.62 .94 .56 .80 .42 .40 C.36 .22 .30 .06 .18 .06 C.10 .06 .05 .11 .05 .18 C.05 .27 .14 .31 .25 .28 C.48 .22 .52 .06 .74 .06 C.86 .06 .94 .10 1.00 .17"
JA = "M.06 .82 C.08 .90 .16 .94 .25 .94 C.44 .94 .56 .84 .64 .65 L.06 .65 L.27 .06"
O = "M.04 .64 L.24 .64 L.24 .78 C.24 .88 .32 .94 .45 .94 C.60 .94 .68 .88 .68 .74 L.68 .06"
RA = "M.32 .62 C.13 .62 .06 .70 .06 .78 C.06 .88 .16 .94 .32 .94 C.49 .94 .59 .86 .59 .74 L.59 .06 C.53 .14 .44 .22 .33 .17 C.22 .08 .12 .05 .04 .13"
SIX = "O.55 .28 .27 .22 M.76 .94 C.42 .96 .28 .72 .28 .28 C.27 .13 .18 .06 .04 .06"
SPIRAL = "M.10 .94 C.06 .80 .06 .64 .06 .50 C.06 .22 .20 .06 .47 .06 C.76 .06 .88 .24 .88 .48 C.88 .76 .77 .90 .59 .90 C.42 .90 .33 .77 .33 .62 C.33 .54 .35 .48 .39 .42"
FORMS, NOTES = table(f"""
1E2C0 / G {AA} / a slanting stroke with a small loop at its top left, tied by a curve to a second slanting stroke
1E2C1 / G {AA} D.44 .36 1.3-7 / the same as 𞋀 with a dot between the strokes
1E2C2 / G M.18 .06 L.58 .94 C.22 .92 .06 .74 .06 .44 C.06 .18 .22 .06 .44 .06 C.64 .06 .75 .14 .75 .26 C.75 .35 .67 .40 .54 .37 / a big C crossed by a slanting line, its foot curling up at the right
1E2C3 / G M.06 .06 L.34 .64 M.90 .85 C.83 .92 .74 .94 .64 .94 C.45 .94 .34 .80 .34 .64 C.34 .47 .45 .40 .62 .40 C.79 .40 .90 .48 .90 .58 C.90 .68 .78 .73 .62 .70 / a slanting stroke with a big C at its top that curls inside
1E2C4 / G M.58 .66 C.30 .62 .10 .68 .10 .80 C.10 .90 .18 .94 .27 .94 C.37 .94 .44 .88 .44 .80 C.44 .62 .06 .44 .06 .22 C.06 .10 .14 .06 .27 .06 C.42 .06 .49 .12 .49 .24 / a small loop at the top with an arm to the right, and a hook at the foot
1E2C5 / G M.44 .94 L.05 .18 C.14 .10 .26 .06 .42 .06 C.60 .06 .69 .14 .69 .23 C.69 .33 .60 .38 .46 .36 / a slanting stroke whose foot turns to the right and curls up
1E2C6 / G M.48 .94 L.06 .06 L.58 .06 C.45 .06 .36 .12 .36 .21 C.36 .31 .45 .36 .60 .35 / a slanting stroke, a bar along the foot, and a small c on the bar
1E2C7 / G O.5 .5 .44 .44 O.5 .73 .20 .21 / a big ring with a small ring inside at the top
1E2C8 / G M.60 .06 C.48 .34 .38 .56 .38 .80 C.38 .90 .32 .94 .23 .94 C.13 .94 .06 .88 .06 .80 C.06 .67 .18 .62 .34 .62 C.54 .62 .62 .72 .62 .94 / a small loop at the top left, an arm that turns up at the right, and a leg down to the right
1E2C9 / G M.46 .94 L.06 .06 L.66 .06 / a slanting stroke with a bar along the foot
1E2CA / G M.06 .06 L.50 .94 L.50 .06 C.62 .05 .72 .09 .80 .16 / a slanting stroke and an upright that meet at the top; the upright's foot turns to the right
1E2CB / G M.06 .86 C.16 .70 .28 .73 .40 .84 C.52 .93 .68 .92 .84 .74 C.52 .62 .06 .52 .06 .24 C.06 .12 .14 .06 .27 .06 C.38 .06 .43 .12 .45 .24 / a wave at the top that comes to a point at the right, then sweeps back and hooks at the foot
1E2CC / G O.38 .76 .22 .18 M.60 .76 L.60 .06 C.54 .14 .45 .22 .34 .17 C.23 .08 .12 .05 .04 .13 M.60 .60 C.76 .60 .70 .88 .96 .90 / a ring at the top left of a stem, a wavy arm at the upper right, and a wave to the left at the foot
1E2CD / G M.02 .5 L1.0 .5 M.42 .94 L.76 .5 L.42 .06 / a long bar with an arrow head near its right end
1E2CE / G {SA} / like a handwritten L with a loop at the top and a loop at the lower left
1E2CF / G {SA} D.72 .38 1.3-7 / the same as 𞋎 with a dot at the right
1E2D0 / G {JA} / a hook at the top that comes down to a bar, with a slanting leg from the bar's left end
1E2D1 / G {JA} D.44 .36 1.3-7 / the same as 𞋐 with a dot beside the leg
1E2D2 / G M.28 .06 C.13 .22 .06 .40 .06 .60 C.06 .83 .15 .94 .28 .94 C.42 .94 .50 .84 .50 .70 L.50 .42 M.50 .70 C.50 .84 .58 .94 .72 .94 C.85 .94 .94 .83 .94 .60 C.94 .40 .87 .22 .72 .06 / like a round m with a short middle leg
1E2D3 / G M.06 .06 L.42 .80 C.47 .90 .56 .94 .63 .94 C.71 .94 .77 .89 .77 .81 C.77 .67 .58 .60 .40 .60 C.17 .60 .06 .70 .06 .80 C.06 .87 .10 .92 .18 .95 / a slanting stroke that loops over at the top right and runs back to a hook at the upper left
1E2D4 / G M.06 .06 L.06 .72 C.06 .88 .16 .94 .33 .94 C.50 .94 .60 .88 .60 .72 L.60 .06 / a tall arch
1E2D5 / G {O} / a short bar at the left that steps up into an arch with a long right leg
1E2D6 / G {O} D.46 .62 1.3-7 / the same as 𞋕 with a dot inside the arch
1E2D7 / G {RA} / a hook at the top on a stem, and a wave to the left along the foot
1E2D8 / G M .17 .66 C .08 .64 .04 .70 .04 .78 C .04 .90 .14 .94 .27 .94 C .44 .94 .54 .90 .74 .87 C .44 .80 .22 .62 .22 .36 C .22 .16 .32 .06 .49 .06 C .63 .06 .70 .14 .70 .23 C .70 .33 .63 .38 .51 .35 b 0+2 / a hook at the upper left, a point at the upper right, and a round foot that curls inside
1E2D9 / G M.06 .06 L.44 .94 L.84 .10 C.76 .06 .70 .06 .65 .06 C.55 .06 .50 .12 .50 .21 C.50 .37 .68 .45 .94 .46 / a peak with a small loop on its right leg and an arm to the right
1E2DA / G M.32 .63 C.13 .63 .06 .71 .06 .79 C.06 .89 .16 .94 .32 .94 C.49 .94 .59 .86 .59 .74 L.59 .06 M.04 .20 C.06 .35 .14 .42 .27 .42 C.44 .42 .56 .30 .59 .06 / a hook at the top on a stem, and a low arch at the left of its foot
1E2DB / G M.28 .66 C.12 .66 .06 .72 .06 .80 C.06 .90 .14 .94 .29 .94 C.44 .94 .54 .88 .54 .76 L.54 .22 O.72 .22 .18 .16 M.54 .38 C.47 .16 .20 -.02 .04 .15 / a hook at the top, a stem with a ring at the right of its foot, and a curve to the lower left
1E2DC / G M.04 .92 L.68 .92 L.08 .15 C.20 .08 .32 .06 .41 .06 C.52 .06 .60 .10 .64 .17 / like Latin Z with a round foot
1E2DD / G M.68 .87 C.58 .93 .50 .94 .42 .94 C.20 .94 .07 .84 .07 .68 C.07 .50 .20 .43 .42 .43 C.60 .43 .69 .49 .69 .58 C.69 .67 .60 .72 .50 .71 C.30 .70 .33 .40 .27 .22 C.23 .10 .14 .04 .02 .07 / a C at the top that curls inside, with a tail that drops from the curl and turns left
1E2DE / G {SPIRAL} / a big spiral that starts at the upper left, runs along the foot and curls in from the top
1E2DF / G M.06 .06 L.06 .76 C.06 .88 .14 .94 .28 .94 C.42 .94 .50 .88 .50 .74 L.50 .26 C.50 .12 .58 .06 .72 .06 C.87 .06 .95 .12 .95 .26 L.95 .94 / an arch and a cup side by side, sharing the middle stem
1E2E0 / G M.52 .06 L.10 .94 L.30 .94 C.54 .94 .64 .85 .64 .74 C.64 .52 .06 .42 .06 .06 / a ribbon: a bowl at the upper right whose two ends cross and stand on the line
1E2E1 / G {RA} D.24 .37 1.3-7 / the same as 𞋗 with a dot at the left
1E2E2 / G M.04 .82 L.66 .94 C.58 .76 .45 .42 .23 .42 C.12 .42 .06 .46 .06 .53 C.06 .61 .15 .65 .28 .64 C.56 .62 .70 .48 .70 .32 C.70 .14 .53 .06 .36 .06 C.25 .06 .16 .08 .08 .13 / a slanting bar at the top, a small loop at the left, and a big round stroke at the right
1E2E3 / G {SIX} / like the digit 6 with a tail that turns to the left at the foot
1E2E4 / G {SIX} D .60 .73 1.1-10 / the same as 𞋣 with a dot inside its top
1E2E5 / G M.06 .17 C.16 .08 .26 .06 .37 .06 C.60 .06 .72 .22 .72 .52 C.72 .82 .58 .94 .39 .94 C.18 .94 .06 .82 .06 .66 C.06 .52 .14 .43 .28 .43 C.40 .43 .47 .47 .50 .53 / like the digit 9 with an open bowl
1E2E6 / G W.85 M.76 .06 C.58 .36 .40 .60 .40 .82 C.40 .90 .33 .94 .24 .94 C.13 .94 .06 .88 .06 .80 C.06 .69 .20 .65 .35 .65 C.55 .65 .64 .75 .66 .94 M.24 .06 L.06 .49 L.60 .30 / a small loop at the top left with an arm to the upper right and a leg to the lower right, and a slanting line at the lower left tied to the leg
1E2E7 / G M.26 .68 C.11 .68 .06 .74 .06 .81 C.06 .90 .16 .94 .29 .94 C.44 .94 .52 .88 .52 .76 L.52 .20 C.52 .11 .43 .06 .32 .06 C.19 .06 .11 .11 .11 .19 C.11 .28 .22 .32 .34 .32 L.74 .32 / a hook at the top on a stem whose foot loops round to the left and ends in a bar that crosses it
1E2E8 / G M.22 .92 L.98 .50 L.44 .42 C.18 .38 .06 .26 .06 .16 C.06 .09 .12 .06 .19 .06 C.34 .06 .42 .20 .72 .94 / like a fish: two strokes that meet in a point at the right, crossed by a slanting stroke from a loop at the lower left
1E2E9 / G M .25 .94 C .10 .92 .06 .85 .06 .79 C .06 .69 .18 .65 .36 .65 C .57 .65 .72 .71 .72 .81 C .72 .90 .64 .94 .55 .94 C .43 .94 .38 .86 .38 .76 L .38 .28 C .38 .12 .47 .06 .60 .06 C .75 .06 .82 .12 .82 .21 C .82 .30 .74 .34 .62 .31 b 0+1 / a stem with a ring at the right of its top and a hook at the left, its foot curling up at the right
1E2EA / G {SPIRAL} D.62 .52 1.3-7 / the same as 𞋞 with a dot in its middle
1E2EB / G M.66 .94 L.36 .32 C.28 .12 .22 .06 .15 .06 C.08 .06 .05 .11 .05 .17 C.05 .29 .16 .38 .33 .38 C.52 .38 .66 .28 .66 .06 / a slanting stroke from the upper right that loops at the lower left and arches over to the right
1E2F0 / G O.39 .5 .33 .44 / the digit 0: a tall ring
1E2F1 / G M.06 .72 C.06 .88 .14 .94 .25 .94 C.38 .94 .43 .88 .43 .76 L.43 .06 / the digit 1: a stem that hooks over to the left at the top
1E2F2 / G O.32 .74 .26 .20 M.68 .94 C.72 .34 .58 .06 .31 .06 C.20 .06 .11 .10 .05 .18 M.32 .54 C.50 .54 .62 .62 .67 .74 / the digit 2: a ring at the top left inside a long curve, like the digit 9
1E2F3 / G M.06 .72 C.08 .88 .16 .94 .29 .94 C.48 .94 .56 .80 .56 .50 C.56 .20 .62 .08 .80 .06 M.56 .50 C.56 .20 .45 .06 .28 .06 C.13 .06 .05 .16 .07 .32 / the digit 3: like Latin a with a round open top and an open bowl
1E2F4 / G M .16 .80 L .66 .94 C .54 .60 .48 .06 .22 .06 C .10 .06 .05 .12 .05 .20 C .05 .29 .14 .34 .30 .31 e 0+1 / the digit 4: a bar at the top, a slanting stroke, and a hook at the foot
1E2F5 / G M.40 .94 L.40 .06 C.62 .06 .72 .14 .72 .27 C.72 .41 .60 .48 .40 .48 C.18 .48 .07 .41 .07 .27 C.07 .16 .12 .11 .20 .08 / the digit 5: a stem with a bowl at the right of its foot and a hook at the left
1E2F6 / G M.05 .80 C.10 .90 .18 .94 .29 .94 C.46 .94 .55 .84 .55 .70 C.55 .53 .44 .45 .22 .44 L.22 .06 / the digit 6: like a question mark without its dot
1E2F7 / G M.04 .94 L.24 .94 L.24 .06 L.66 .94 / the digit 7: a flag, an upright and a slanting line that meet at the foot
1E2F8 / G W 0.9 M.52 .94 L.52 .06 L.05 .56 L.72 .56 / the digit 8: like the digit 4 standing on a point
1E2F9 / G M.16 .94 C.36 .96 .42 .86 .34 .74 C.27 .64 .16 .56 .04 .48 C.24 .50 .34 .52 .44 .58 C.54 .63 .62 .66 .78 .66 O.46 .29 .20 .23 / the digit 9: a hook at the top, a ring at the foot, and a stroke between them that runs up to the right
1E2FF / G W.85 M.80 .89 C.70 .93 .62 .94 .54 .94 C.31 .94 .20 .83 .20 .69 C.20 .52 .31 .46 .48 .46 C.68 .46 .79 .52 .79 .60 C.79 .68 .70 .73 .60 .71 C.42 .68 .44 .40 .38 .22 C.32 .04 .18 .00 .04 .07 M.06 .32 L.74 .32 / a C at the top that curls inside, with a tail that drops from the curl, crossed by a bar: the sign for money
""")
MARKS_ = {0x1E2EC: ("top", "D.0 .07", "a dot above the letter: a tone"), 0x1E2ED: ("top", "D-.11 .07 D.11 .07", "two dots above the letter: a tone"),
          0x1E2EE: ("top", "M.05 .20 C-.03 .16 -.05 .08 -.04 .01", "a short tick above the letter: a tone"),
          0x1E2EF: ("top", "M -.05 .20 C -.13 .16 -.15 .08 -.14 .01 b 0+1 M .16 .20 C .08 .16 .06 .08 .07 .01", "two short ticks above the letter: a tone")}
ABOUT = "Wancho letters stand on the line and look handwritten. A dot inside or beside a letter makes another letter. Four tones are marks above the letter."
alphabet(globals(), FORMS, words=NOTES, marks=MARKS_, bold=0.72, arms=(0x1E2C6,))
QA = dict(
    code="Wcho", ocr=None, letters=[chr(u) for u in FORMS], words="𞋒𞋀𞋉𞋃𞋕 𞋂𞋁𞋉 𞋔𞋞𞋓 𞋆𞋀𞋊 𞋋𞋛𞋗 𞋌𞋜𞋘 𞋎𞋕𞋚 𞋐𞋖𞋝 𞋄𞋟𞋈 𞋅𞋇𞋍", ref="𞋔",
    trusted=["npm/noto-sans-wancho"], marks=[chr(u) for u in MARKS_], joined=False, pointed="𞋒𞋀𞋉𞋃𞋕 𞋂𞋁𞋬𞋉 𞋔𞋞𞋭𞋓 𞋆𞋀𞋮𞋊 𞋋𞋛𞋯𞋗 𞋌𞋜𞋘 𞋎𞋕𞋚 𞋐𞋖𞋝 𞋄𞋟𞋈 𞋅𞋇𞋍 𞋱𞋲𞋳 𞋴𞋵𞋶 𞋷𞋸𞋹𞋰")
ACCEPTED = {"a sharp corner in bold, drawn like the corners of Arbux Sans's Z, N and M": "𞋆𞋉𞋊𞋌𞋐𞋑𞋗𞋜𞋠𞋡𞋷𞋸", "where two strokes meet": "𞋲"}      # looked at zoomed in (qa_zoom.py)
