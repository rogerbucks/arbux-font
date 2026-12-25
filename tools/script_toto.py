"""Arbux Toto: original drawings for the alphabet Dhaniram Toto made in 2015 for the Toto language of India. A preview until native readers approve it.

Round letters, some with a tail below the line; a tick below a vowel makes it breathy (tools/alphabet.py). What every character must look like: docs/scripts/toto.txt.
"""
from alphabet import alphabet, table

LA = "M.24 .25 C.11 .18 .06 .32 .06 .50 C.06 .78 .22 .94 .47 .94 C.72 .94 .84 .76 .84 .52 C.84 .30 .70 .16 .50 .08 L.82 -.32"
IU = "O.45 .5 .39 .44 D.45 .5"
I = "M.05 .94 C.34 .94 .50 .86 .50 .72 C.50 .58 .36 .52 .12 .53 C.38 .53 .52 .44 .52 .28 C.52 .12 .34 .08 .04 .12"
EE = "M.24 1.12 C.54 .92 .66 .66 .66 .40 C.66 .18 .54 .06 .36 .06 C.18 .06 .06 .18 .06 .35 C.06 .52 .18 .62 .36 .62 C.50 .62 .60 .56 .64 .46"
EO = "M.06 .77 C.14 .88 .24 .94 .38 .94 C.62 .94 .74 .76 .74 .50 C.74 .24 .62 .06 .38 .06 C.24 .06 .14 .12 .06 .23"
AE = "M.06 .94 L.06 .06 M.70 .94 L.70 .06 M.06 .50 L.70 .50"
FORMS, NOTES = table(f"""
1E290 / G {LA} D.45 .52 1.3 / a big round stroke with a hook at the left and a slanting tail below the line, and a dot inside
1E291 / G M.17 -.34 L.17 .50 C.17 .80 .30 .94 .52 .94 C.74 .94 .87 .80 .87 .56 C.87 .24 .66 .08 .36 .08 L.04 .08 / a stem that drops below the line, with a big round bowl whose foot crosses the stem
1E292 / G O.36 .64 .30 .30 M.36 .34 L.36 -.02 / a ring on a short stem
1E293 / G M.06 .94 L.74 .94 M.40 .94 L.40 .50 O.40 .18 .32 .30 / a bar at the top, a short stem, and a ring at the foot
1E294 / G M.07 -.34 L.06 .40 C.06 .76 .18 .94 .40 .94 C.62 .94 .74 .78 .74 .58 C.74 .36 .62 .22 .42 .12 / a stem that drops below the line and turns over into an open bowl
1E295 / G O.34 .71 .28 .23 M.34 .48 L.34 .14 O.34 -.10 .28 .24 / two rings, one above the other, tied by a short stem; the lower one is below the line
1E296 / G M.12 .94 L.12 .06 M.02 .94 L.74 .94 L.74 .06 / two stems under a bar, like Greek pi
1E297 / G W.85 O.30 .34 .24 .28 O1.02 .34 .24 .28 M.50 .89 L.84 1.11 / two rings side by side with a slanting stroke above them
1E298 / G W.85 O.36 .34 .30 .28 M.20 .89 L.54 1.11 / a ring with a slanting stroke above it
1E299 / G M.06 .22 C.12 .10 .20 .06 .28 .06 C.45 .06 .56 .24 .56 .60 L.56 .94 M.56 .60 C.56 .24 .69 .06 .86 .06 C.95 .06 1.02 .12 1.08 .24 / a stem that parts at the foot into two hooks, one to each side
1E29A / G M.75 .06 L.75 .94 L.06 .50 Z / a triangle that points to the left
1E29B / G M.14 .94 L.80 .94 M.76 .94 C.58 .64 .46 .36 .40 .06 C.30 .28 .18 .42 .05 .50 / a bar at the top, and a tick like Latin V below it
1E29C / G {LA} D.42 -.24 1.3 / the same as 𞊠 with a dot below
1E29D / G O.34 .71 .28 .23 O.34 -.10 .28 .24 M.58 .02 C.70 -.22 .74 -.30 .86 -.30 C.93 -.30 .98 -.26 1.02 -.19 / two rings, one above the other; the lower one is below the line and has a tail to the right
1E29E / G M.27 .08 C.11 .00 .06 .28 .06 .50 C.06 .80 .18 .94 .40 .94 C.62 .94 .72 .80 .72 .54 L.71 .06 / an arch whose left foot curls in
1E29F / G M.76 .94 L.06 .52 L.76 .06 / an arrow head that points to the left
1E2A0 / G {LA} / a big round stroke with a hook at the left and a slanting tail below the line
1E2A1 / G {I} L.42 -.32 / like the digit 3 with a slanting tail below the line
1E2A2 / G W.7 {I} L.46 -.32 M-.04 -.12 L.13 -.34 / the same as 𞊡 with a second tail: breathy
1E2A3 / G {IU} / a ring with a dot in the middle
1E2A4 / G {IU} M.28 -.16 L.62 -.33 / the same as 𞊣 with a slanting stroke below: breathy
1E2A5 / G M.06 .94 L.06 .46 C.06 .20 .18 .06 .40 .06 C.62 .06 .74 .24 .74 .56 C.74 .86 .64 1.00 .50 .88 D.40 .54 / a deep cup whose right side curls in at the top, with a dot inside
1E2A6 / G {EE} / like the digit 6 turned around, its arm rising above the other letters
1E2A7 / G {EE} M.18 -.16 L.54 -.33 / the same as 𞊦 with a slanting stroke below: breathy
1E2A8 / G {EO} / like Latin C facing left
1E2A9 / G {EO} M.22 -.16 L.56 -.33 / the same as 𞊨 with a slanting stroke below: breathy
1E2AA / G M.66 .58 C.60 .42 .46 .37 .36 .37 C.18 .37 .06 .49 .06 .65 C.06 .82 .18 .94 .36 .94 C.56 .94 .66 .82 .66 .62 C.66 .30 .50 .08 .24 -.08 / like the digit 9
1E2AB / G {AE} / like Latin H
1E2AC / G W.8 {AE} M.33 -.13 L.54 -.34 / the same as 𞊫 with a slanting stroke below: breathy
1E2AD / G M.06 .06 L.48 .94 L.90 .06 / like Latin A without its bar
""")
MARKS_ = {0x1E2AE: ("top", "M-.17 .02 L.17 .18", "a rising stroke above the letter: the rising tone")}
ABOUT = "Toto letters stand on the line; several have a tail or a ring below it. A slanting stroke below a vowel makes it breathy."
alphabet(globals(), FORMS, words=NOTES, marks=MARKS_, depth=0.25, arms=(0x1E29B,))
QA = dict(
    code="Toto", ocr=None, letters=[chr(u) for u in FORMS], words="𞊒𞊪𞊒𞊪 𞊐𞊡𞊑 𞊓𞊭𞊔 𞊕𞊦𞊖 𞊗𞊥𞊘 𞊙𞊫𞊚 𞊛𞊨𞊜 𞊝𞊣𞊞 𞊟𞊭𞊠 𞊢𞊤𞊧𞊩𞊬", ref="𞊖",
    trusted=["npm/noto-serif-toto"], marks=["𞊮"], joined=False, pointed="𞊒𞊪𞊒𞊪𞊮 𞊐𞊡𞊮𞊑 𞊓𞊭𞊮𞊔 𞊕𞊦𞊖 𞊗𞊥𞊘 𞊙𞊫𞊮𞊚 𞊛𞊨𞊜 𞊝𞊣𞊞 𞊟𞊭𞊠 𞊢𞊤𞊧𞊩𞊬")
ACCEPTED = {"a sharp corner in bold, drawn like the corners of Arbux Sans's Z, N and M": "𞊚", "where two strokes meet": "𞊝"}      # looked at zoomed in (qa_zoom.py)
