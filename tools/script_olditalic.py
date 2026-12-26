"""Arbux Old Italic: original drawings for Etruscan, Oscan, Umbrian, Faliscan and the other old languages of Italy. A preview until specialists approve it.

Straight strokes, pointed bowls and rings. Drawn with tools/alphabet.py. What every character must look like: docs/scripts/olditalic.txt.
"""
from alphabet import alphabet, table

SCRIPT = dict(tag="ital", lang="ett-Ital", name="Old Italic")
GALLERY = ("Europe and the Caucasus", "Etruscan, Oscan, Umbrian and other old languages of Italy", None)
FORMS, NOTES = table("""
10300 / G M .06 .00 L .06 .94 C .42 .84 .63 .58 .74 .00 M .06 .06 L .51 .58 / like Latin A with a straight stem at the left, a bowed right side and a slanting bar that rises from the foot
10301 / G M .06 .00 L .06 1.00 M .06 .94 C .31 .92 .54 .84 .54 .73 C .54 .64 .31 .55 .06 .50 C .32 .44 .55 .35 .55 .25 C .55 .15 .31 .08 .06 .06 / like Latin B with pointed bowls
10302 / G M .56 .96 C .26 .85 .06 .68 .06 .50 C .06 .32 .26 .13 .56 .03 / like Latin C
10303 / G M .06 .00 L .06 1.00 M .06 .94 C .38 .84 .64 .67 .64 .50 C .64 .33 .38 .15 .06 .06 / like Latin D with a pointed bowl
10304 / G M .06 .00 L .06 1.00 M .06 .95 L .52 .77 M .06 .59 L .52 .42 M .06 .25 L .55 .04 / like Latin E whose bars slope down to the right
10305 / G M .06 .00 L .06 1.00 M .06 .94 L .52 .75 M .06 .48 L .54 .29 / like Latin F whose bars slope down to the right
10306 / G M .35 1.00 L .35 .00 M .02 .85 L .68 .62 M .02 .39 L .68 .16 / a stem crossed by two bars that slope down to the right
10307 / G M .06 .94 L .72 .94 L .72 .06 L .06 .06 L .06 .94 M .06 .50 L .72 .50 / a square with a bar across its middle
10308 / G O .46 .50 .40 .40 M .18 .78 L .74 .22 M .74 .78 L .18 .22 / a ring with a cross like Latin X inside
10309 / G M .06 1.00 L .06 .00 / a plain stem
1030A / G M .06 1.00 L .06 .00 M .64 .90 L .11 .52 L .62 .11 / like Latin K
1030B / G M .06 1.00 L .06 .06 L .55 .27 / like Latin L whose foot rises to the right
1030C / G M .06 .00 L .27 .94 L .55 .38 L .82 .94 L 1.01 .45 / like Latin M that stands on a long left leg
1030D / G M .06 .00 L .25 .94 L .60 .38 L .82 .97 / like Latin N that stands on a long left leg
1030E / G M .06 .94 L .81 .94 L .81 .06 L .06 .06 L .06 .94 M .43 .94 L .43 .06 M .06 .50 L .81 .50 / a square with a cross inside, like a window
1030F / G O .46 .50 .40 .40 / a ring
10310 / G M .06 .00 L .06 .94 L .58 .94 L .58 .51 / a gate whose right leg is short
10311 / G M .06 .00 L .06 .96 L .38 .65 L .71 .96 L .71 .00 / like Latin M
10312 / G O .41 .58 .35 .35 M .41 .19 L .41 -.07 / a ring on a short stem
10313 / G M .06 .00 L .06 1.00 M .06 .94 C .31 .87 .53 .73 .53 .60 C .53 .45 .31 .32 .06 .25 / like Latin P with a long pointed bowl
10314 / G M .48 .97 C .19 .88 .06 .81 .06 .72 C .06 .56 .45 .44 .45 .27 C .45 .16 .27 .07 .03 .01 / like Latin S
10315 / G M .41 1.00 L .41 .00 M .02 .52 L .80 .75 / a stem crossed by a bar that rises to the right
10316 / G M .05 .94 L .45 .06 L .85 .94 / like Latin V
10317 / G M .07 .94 L .75 .06 M .73 .94 L .05 .06 / like Latin X
10318 / G O .43 .59 .37 .32 M .43 .91 L .43 -.07 / a ring with a stem through it that goes on below
10319 / G M .48 1.00 L .48 .00 M .05 .80 L .48 .36 L .91 .80 / a stem with two arms that rise from its middle
1031A / G O .35 .73 .28 .21 O .35 .27 .29 .22 / like the digit 8
1031B / G M .06 .00 L .06 1.00 M .06 .94 C .31 .90 .55 .81 .55 .70 C .55 .58 .31 .48 .06 .44 / like Latin P with a pointed bowl
1031C / G M .06 1.00 L .06 .00 M .06 .56 C .31 .52 .55 .42 .55 .32 C .55 .19 .31 .10 .06 .06 / a stem with a pointed bowl at its foot, like Latin b
1031D / G M .40 1.00 L .40 .00 M .00 .50 L .40 .50 / a stem with a short bar at its left
1031E / G M .05 .95 L .45 .06 L .85 .95 D .45 .90 / like Latin V with a dot inside its top
1031F / G M .38 1.00 L .38 .00 M .05 .85 L .73 .15 M .73 .85 L .05 .15 / a stem with a cross like Latin X over it
10320 / G M .06 1.00 L .06 .00 / a plain stem, the number one
10321 / G M .06 .06 L .46 .94 L .85 .06 / like Latin V turned over, the number five
10322 / G M .07 .94 L .75 .06 M .73 .94 L .05 .06 / like Latin X, the number ten
10323 / G M .38 .00 L .38 .94 M .03 .71 L .38 .95 L .75 .71 / an arrow that points up, the number fifty
1032D / G M .62 .99 L .07 .52 L .62 .01 / an angle that points left, like Latin K without its stem
1032E / G M .48 .00 L .48 .92 M .05 .50 L .48 .95 L .92 .50 / an arrow that points up, with long arms
1032F / G M .06 .00 L .06 1.00 M .06 .94 C .31 .92 .50 .87 .50 .81 C .50 .73 .27 .68 .08 .65 C .29 .61 .48 .56 .48 .49 C .48 .42 .28 .38 .08 .34 C .29 .29 .50 .24 .50 .17 C .50 .10 .31 .07 .06 .06 / like Latin B with three bowls
""")
ABOUT = "Old Italic letters are the parents of the Latin alphabet: straight strokes, pointed bowls and rings, as tall as capitals. In old texts the lines often run from right to left and the letters are turned round; Unicode gives the left-to-right shapes. The last four before the newest letters are numbers."
alphabet(globals(), FORMS, words=NOTES, bold=0.85, depth=0.35, pairs=lambda a, b: a not in (0x1030B, 0x10310, 0x1032F))
METRICS = (1010, -410)
_l = [chr(u) for u in FORMS]
_words = " ".join("".join(_l[(i * a + b) % len(_l)] for a, b in ((1, 0), (7, 3), (5, 1), (3, 2))[:2 + i % 3]) for i in range(len(_l)))
QA = dict(
    code="Ital", ocr=None, letters=[c for c in _l if c not in ""], words=_words, ref="𐌀",
    trusted=["npm/noto-sans-old-italic"], pointed=_words, room=(-560, 1330))
ACCEPTED = {"a sharp corner in bold, drawn like the corners of Arbux Sans's Z, N and M": "𐌀𐌋𐌑"}      # looked at zoomed in (qa_zoom.py)
