"""Arbux Sora Sompeng: original drawings for the alphabet Mangei Gomango made in 1936 for the Sora language of India. A preview until native readers approve it.

Tall narrow letters with small rings (tools/alphabet.py). What every character must look like: docs/scripts/sorasompeng.txt.
"""
from alphabet import alphabet, table

STAR = "M.28 .94 L.28 .06 M.28 .92 L.09 .75 M.05 .49 C.17 .43 .27 .28 .28 .08"
FORMS, NOTES = table(f"""
110D0 / G M.24 .94 L.24 .06 M.24 .94 L.05 .46 M.24 .54 C.24 .80 .32 .94 .44 .94 C.57 .94 .64 .84 .64 .72 O.51 .70 .13 .14 / a stem with a slanting stroke at its upper left, and an arch at its upper right that ends in a ring
110D1 / G W .7 O .24 .84 .12 .10 M .24 .94 C .37 .94 .44 .86 .44 .77 C .44 .69 .39 .64 .27 .63 C .45 .60 .56 .47 .56 .32 C .56 .16 .45 .06 .29 .06 C .13 .06 .06 .18 .06 .32 O .185 .32 .125 .13 / like the digit 3 with a ring at its top and a ring at the end of its lower bowl
110D2 / G M.06 .76 L.06 .94 L.36 .94 L.36 .06 C.30 .30 .20 .46 .04 .50 L.36 .50 / a stem at the right with a hooked bar at its top and a pointed wedge at its lower left
110D3 / G M.36 .78 C.36 .89 .30 .94 .21 .94 C.11 .94 .06 .86 .06 .75 C.06 .62 .12 .55 .28 .55 L.28 .06 L.58 .06 / a small C at the top, a stem down from its lower end, and a bar along the foot
110D4 / G O.17 .82 .13 .12 M.30 .82 L.30 .06 M.30 .34 C.32 .50 .40 .56 .50 .56 C.66 .56 .74 .42 .74 .21 O.60 .21 .14 .15 / a stem with a ring at the left of its top and an arch at its right that ends in a ring
110D5 / G M.08 .78 L.36 .94 L.36 .56 C.50 .50 .56 .40 .56 .28 C.56 .14 .46 .06 .32 .06 L.20 .06 O.20 .21 .14 .15 / a flag at the top left, then a round stroke that ends in a ring at the lower left
110D6 / G M.04 .68 C.30 .48 .46 .36 .46 .18 C.46 .10 .39 .06 .30 .06 C.21 .06 .14 .10 .14 .18 C.14 .36 .30 .46 .48 .50 C.36 .54 .26 .66 .26 .82 O.39 .82 .13 .12 / a loop at the foot whose ends cross; one ends at the left, the other turns up into a ring at the top right
110D7 / G {STAR} M.05 .49 C.21 .53 .31 .76 .40 .89 O.51 .84 .12 .10 / a stem with a slanting stroke and a pointed wedge at its left, and a ring at its upper right
110D8 / G W .7 M .06 .93 C .14 .82 .28 .73 .60 .73 O .60 .835 .12 .105 M .48 .83 L .48 .30 C .48 .14 .39 .06 .27 .06 C .13 .06 .06 .18 .06 .38 O .18 .39 .12 .15 / a ring at the top right with an arm to the left, on a stem that turns at the foot and ends in a ring at the left
110D9 / G M.08 .78 L.08 .94 L.46 .94 L.46 .30 C.46 .14 .38 .06 .26 .06 C.12 .06 .06 .18 .06 .42 O.19 .42 .13 .16 / a hooked bar at the top on a stem that turns at the foot and ends in a ring at the left
110DA / G M.08 .78 L.08 .94 L.42 .94 L.42 .55 L.28 .55 C.13 .55 .06 .43 .06 .29 C.06 .14 .15 .06 .28 .06 C.40 .06 .48 .12 .48 .21 O.35 .21 .13 .15 / a hooked bar at the top on a short stem, then a C at the foot that ends in a ring inside
110DB / G O.18 .82 .13 .12 M.31 .82 L.31 .58 L.44 .74 L.44 .46 C.54 .42 .60 .34 .60 .25 C.60 .13 .51 .06 .37 .06 L.20 .06 O.20 .20 .13 .14 / a ring at the top, a zigzag down, and a round stroke that ends in a ring at the lower left
110DC / G M.06 .94 C.06 .80 .14 .74 .26 .74 C.38 .74 .46 .80 .46 .94 L.46 .30 C.46 .14 .38 .06 .26 .06 C.12 .06 .06 .18 .06 .40 O.19 .40 .13 .16 / a cup at the top whose right side goes down, turns at the foot and ends in a ring at the left
110DD / G W 0.7 M .02 .80 C .08 .73 .18 .70 .28 .70 O .28 .82 .13 .12 M .15 .82 L .15 .06 M .15 .34 C .17 .50 .25 .56 .36 .56 C .52 .56 .60 .42 .60 .21 O .46 .21 .14 .15 / a stem with a ring at the right of its top, a short arm to the left, and an arch at its right that ends in a ring
110DE / G M.04 .94 C.22 .96 .30 .88 .24 .77 C.17 .66 .18 .57 .34 .56 C.16 .52 .06 .42 .06 .28 C.06 .14 .15 .06 .28 .06 C.41 .06 .50 .12 .50 .21 O.36 .21 .14 .15 / a small wavy hook at the top on a C that ends in a ring inside
110DF / G M.06 .78 L.06 .94 L.40 .94 C.24 .82 .26 .64 .46 .58 L.46 .28 C.46 .14 .38 .06 .26 .06 L.19 .06 O.19 .21 .13 .15 / a hooked bar at the top, a dent, and a stem that turns at the foot and ends in a ring at the left
110E0 / G W 0.7 O.34 .83 .12 .11 M.34 .94 L.06 .94 L.06 .34 C.06 .16 .14 .06 .26 .06 C.42 .06 .48 .20 .48 .41 O.34 .41 .14 .16 / a stem at the left whose foot turns to the right and rises into a ring, and a bar at the top that ends in a small ring
110E1 / G W .5 {STAR} M.05 .49 C.15 .51 .24 .58 .36 .60 C.46 .61 .48 .58 .56 .55 M.48 .59 L.48 .82 O.61 .82 .13 .12 / the same as 𑃗, with a step before the ring
110E2 / G M.39 .94 C.20 .66 .06 .50 .06 .26 C.06 .12 .12 .06 .19 .06 C.27 .06 .30 .14 .30 .24 C.30 .36 .24 .44 .11 .48 M.39 .94 C.58 .66 .72 .50 .72 .26 C.72 .12 .66 .06 .59 .06 C.51 .06 .48 .14 .48 .24 C.48 .36 .54 .44 .67 .48 / two curves that part from a point at the top, each ending in a loop at the foot
110E3 / G M.16 .94 L.16 .22 C.16 .11 .23 .06 .32 .06 C.42 .06 .48 .13 .48 .24 C.48 .40 .36 .50 .16 .50 L.02 .50 M.16 .50 C.36 .56 .32 .92 .54 .94 / a stem with a loop at the right of its foot, a curved arm above it, and a short bar to the left
110E4 / G M.04 .76 L.04 .94 L.40 .94 C.20 .80 .10 .58 .36 .58 C.16 .53 .06 .42 .06 .28 C.06 .14 .15 .06 .28 .06 C.41 .06 .50 .12 .50 .21 O.36 .21 .14 .15 / a hooked bar at the top, a slanting stroke, and a C at the foot that ends in a ring inside
110E5 / G M.04 .94 L.24 .94 L.24 .28 C.24 .13 .32 .06 .43 .06 C.55 .06 .62 .13 .62 .28 L.62 .94 / like Latin U with a flag at the left of its top
110E6 / G M.06 .74 C.06 .88 .14 .94 .26 .94 C.40 .94 .48 .86 .48 .72 C.48 .48 .14 .30 .08 .06 L.50 .06 O.19 .74 .13 .14 / like the digit 2 with a ring inside its top
110E7 / G M.06 .94 L.06 .06 M.06 .17 C.16 .24 .26 .22 .36 .17 M.32 .18 C.27 .50 .24 .94 .46 .94 O.46 .83 .12 .11 / two stems tied by a bar near the foot, with a ring at the top right
110E8 / G M.06 .78 L.06 .30 C.06 .14 .14 .06 .34 .06 O.21 .78 .15 .16 / a ring at the top right of a stem whose foot turns to the right
110F0 / G O.23 .5 .17 .44 / the digit 0: a tall narrow ring
110F1 / G O.25 .80 .13 .14 M.12 .80 L.12 .06 M.02 .66 L.25 .66 / the digit 1: a stem with a ring at the right of its top and a short bar to the left
110F2 / G O.20 .80 .14 .14 M.34 .80 L.34 .06 M.20 .66 L.46 .66 / the digit 2: a stem with a ring at the left of its top and a short bar to the right
110F3 / G O.19 .81 .13 .13 M.32 .81 L.32 .19 O.19 .19 .13 .13 / the digit 3: a stem with a ring at the left of both ends
110F4 / G M.40 .94 L.40 .19 O.27 .19 .13 .13 M.03 .13 C.08 .08 .16 .06 .27 .06 / the digit 4: a stem with a ring at the left of its foot and a short arm further left
110F5 / G M.06 .94 L.06 .06 L.34 .36 L.06 .36 / the digit 5: a stem with a small triangle at the right of its foot
110F6 / G M.18 .94 L.18 .26 C.18 .14 .13 .08 .03 .06 O.29 .18 .11 .12 / the digit 6: a stem with a ring at the right of its foot, the end turning left
110F7 / G M.28 .68 L.08 .94 L.08 .19 O.21 .19 .13 .13 / the digit 7: a stem with a slanting flag at the right of its top and a ring at the right of its foot
110F8 / G M.06 .94 L.06 .06 L.36 .06 / the digit 8: like Latin L
110F9 / G M.12 .94 L.12 .06 M.01 .05 C.24 .08 .40 .18 .40 .30 C.40 .41 .29 .45 .12 .44 / the digit 9: a stem with a bowl at the right of its foot that crosses it
""")
ABOUT = "Sora Sompeng letters stand on the line and are tall and narrow. Small rings are part of most letters, so every ring must stay open."
alphabet(globals(), FORMS, words=NOTES, bold=0.62, high=1.1, wide=1.0)
QA = dict(
    code="Sora", ocr=None, letters=[chr(u) for u in FORMS], words="𑃐𑃦𑃝𑃤 𑃐𑃦𑃖𑃛𑃣𑃗 𑃑𑃤𑃙𑃢 𑃒𑃦𑃚𑃥 𑃓𑃡𑃘 𑃔𑃠𑃕 𑃜𑃦𑃞 𑃟𑃧𑃨", ref="𑃙",
    trusted=["npm/noto-sans-sora-sompeng"], pointed="𑃐𑃦𑃝𑃤 𑃐𑃦𑃖𑃛𑃣𑃗 𑃑𑃤𑃙𑃢 𑃒𑃦𑃚𑃥 𑃓𑃡𑃘 𑃔𑃠𑃕 𑃜𑃦𑃞 𑃟𑃧𑃨 𑃑𑃦𑃙𑃤 𑃱𑃲𑃳 𑃴𑃵𑃶 𑃷𑃸𑃹𑃰")
ACCEPTED = {"a sharp corner in bold, drawn like the corners of Arbux Sans's Z, N and M": "𑃐𑃕𑃟𑃤𑃦𑃵𑃷", "where two strokes meet": "𑃗𑃡𑃢𑃧𑃹"}      # looked at zoomed in (qa_zoom.py)
