"""Arbux Gothic: original drawings for the Gothic language of the 4th century, in the alphabet of Bishop Wulfila. A preview until specialists approve it.

Round capitals, some with a long stem. Drawn with tools/alphabet.py. What every character must look like: docs/scripts/gothic.txt.
"""
from alphabet import alphabet, table

SCRIPT = dict(tag="goth", lang="got")
GALLERY = ("Europe and the Caucasus", "Gothic", "𐌲𐌿𐍄𐌹𐍃𐌺")
FORMS, NOTES = table("""
10330 / G M .08 1.00 L .72 .00 M .28 .64 C .15 .62 .08 .44 .08 .22 L .08 -.24 / a long slanting stroke with a leg at the left that goes below the line
10331 / G M .06 .06 L .06 1.00 M .40 .98 C .49 .96 .53 .90 .53 .82 C .53 .68 .42 .59 .25 .56 C .54 .56 .68 .47 .68 .32 C .68 .13 .51 .06 .28 .06 L .06 .06 / like Latin B whose top is open
10332 / G M .06 .00 L .06 .94 L .62 .94 / like the Greek capital gamma
10333 / G M .25 1.00 L .91 .00 M .18 .47 C .09 .47 .06 .39 .06 .30 C .06 .15 .15 .06 .32 .06 C .51 .06 .62 .18 .62 .35 C .62 .45 .58 .50 .54 .56 / a bowl open at the upper left, with a long slanting stroke at its right
10334 / G M .84 .83 C .75 .92 .65 .95 .51 .95 C .23 .95 .07 .76 .07 .50 C .07 .24 .23 .05 .51 .05 C .65 .05 .75 .10 .85 .19 M .07 .52 L .80 .52 / like the round Greek epsilon
10335 / G M .07 1.00 L .07 .45 C .07 .18 .18 .06 .43 .06 C .57 .06 .69 .08 .78 .11 M .78 1.00 L .78 .07 / like Latin U with a stem at the right
10336 / G M .00 .94 L .74 .94 L .08 .06 L .88 .06 / like Latin Z
10337 / G M .07 1.27 L .07 .00 M .07 .92 C .15 .94 .25 .95 .34 .95 C .65 .95 .78 .84 .78 .58 L .78 .00 / like Latin h with a wide arch
10338 / G M .60 1.27 L .60 -.30 M .15 1.00 C .09 .90 .07 .79 .07 .67 C .07 .35 .27 .14 .61 .14 C .94 .14 1.14 .35 1.14 .67 C 1.14 .79 1.12 .90 1.07 1.00 / like the Greek capital psi, with a long stem
10339 / G M .07 1.00 L .07 .00 / a plain stem
1033A / G M .07 1.00 L .07 .00 M .70 1.00 C .66 .76 .43 .64 .12 .52 L .72 .00 / like Latin K whose upper arm is curved
1033B / G M .24 1.00 L .88 .00 M .36 .76 L .06 .00 / like the Greek small lambda
1033C / G M .07 .00 L .07 1.00 C .15 .70 .31 .55 .47 .55 C .63 .55 .78 .70 .87 1.00 L .87 .00 / like Latin M whose middle is a round cup
1033D / G M .07 .00 L .07 .98 L .81 .02 L .81 1.00 / like Latin N
1033E / G M .85 .82 C .77 .91 .65 .95 .52 .95 C .23 .95 .07 .76 .07 .48 C .07 .22 .23 .05 .48 .05 C .65 .05 .77 .13 .84 .32 C .86 .08 .80 -.13 .62 -.33 / like Latin G with a tail below the line
1033F / G M .07 .00 L .07 .92 C .17 .94 .26 .95 .37 .95 C .66 .95 .78 .84 .78 .58 L .78 .00 / like Latin n: a stem and a wide arch
10340 / G M .07 .00 L .07 .94 L .76 .94 L .76 .00 / like the Greek capital pi
10341 / G M .07 1.00 L .07 .45 C .07 .25 .17 .16 .35 .16 C .49 .16 .62 .19 .74 .23 M .74 1.00 L .74 -.30 / like Latin u with a long right stem that goes below the line
10342 / G M .07 1.00 L .07 -.30 M .40 .99 C .51 .96 .56 .88 .56 .79 C .56 .62 .42 .55 .12 .48 L .72 .00 / like Latin R whose top is open, with a stem that goes below the line
10343 / G M .70 .85 C .62 .92 .51 .95 .40 .95 C .20 .95 .07 .87 .07 .73 C .07 .45 .67 .58 .67 .28 C .67 .13 .54 .05 .34 .05 C .22 .05 .11 .08 .02 .14 / like Latin S
10344 / G M .00 .94 L .82 .94 M .42 .94 L .42 .00 / like Latin T
10345 / G M .08 1.00 L .50 .28 L .92 1.00 M .50 .28 L .50 -.30 / like Latin Y with a stem that goes below the line
10346 / G M .07 1.27 L .07 -.30 M .07 .94 L .59 .94 M .07 .42 L .59 .42 / like Latin F with a long stem
10347 / G M .10 1.00 L .83 .00 M .81 1.00 L .08 .00 / like Latin X
10348 / G O .51 .50 .44 .45 D .51 .50 1.3 / a ring with a dot inside
10349 / G M .06 -.13 C .43 .25 .69 .56 .69 .83 L .69 .94 L .21 .94 L .21 .83 C .21 .56 .46 .27 .81 .00 / a bow like a ribbon with a flat top, whose legs cross
1034A / G M .33 -.30 L .33 .96 M .02 .78 L .33 .97 L .64 .78 / an arrow that points up, with a long stem, the number nine hundred
""")
ABOUT = "Gothic letters are as tall as capitals and look like Greek and Latin ones. Some have a stem that rises above the others or goes below the line."
alphabet(globals(), FORMS, words=NOTES, bold=0.85, depth=0.35, pairs=lambda a, b: a not in (0x1033E, 0x10343, 0x10346))
METRICS = (1110, -460)
_l = [chr(u) for u in FORMS]
_words = " ".join("".join(_l[(i * a + b) % len(_l)] for a, b in ((1, 0), (7, 3), (5, 1), (3, 2))[:2 + i % 3]) for i in range(len(_l)))
QA = dict(
    code="Goth", ocr=None, letters=[c for c in _l if c not in ""], words=_words, ref="𐌹",
    trusted=["npm/noto-sans-gothic"], pointed=_words, room=(-600, 1430))
ACCEPTED = {"a sharp corner in bold, drawn like the corners of Arbux Sans's Z, N and M": "𐌵𐌶𐌽"}      # looked at zoomed in (qa_zoom.py)
