"""Arbux Hatran: original drawings for the Aramaic of Hatra in Iraq. A preview until specialists approve it.

Straight strokes with round corners. Drawn with tools/alphabet.py. What every character must look like: docs/scripts/hatran.txt.
"""
from alphabet import alphabet, table

SCRIPT = dict(tag="hatr", lang="arc-Hatr", rtl=True)
GALLERY = ("Middle East", "Aramaic of Hatra, in Iraq", "𐣧𐣨𐣣𐣠")
FORMS, NOTES = table("""
108E0 / G M .06 .06 L 1.00 .06 C 1.08 .06 1.10 .10 1.10 .18 L 1.10 1.00 M .42 1.00 L .42 .06 / a long foot bar with two stems that stand on it, one in the middle and one at its right end
108E1 / G M .67 .93 C .83 .78 .91 .62 .91 .45 C .91 .19 .77 .06 .57 .06 L .05 .06 / a bow like a closing bracket with a long foot to the left
108E2 / G M .28 .95 L 1.05 .06 L .05 .06 / a sharp angle that points right, lying on a foot bar
108E3 / G M .03 .94 L .51 .94 C .58 .94 .62 .90 .62 .82 L .62 .00 / like the digit 7 with an upright stem
108E4 / G M .18 .93 L 1.10 .05 L 1.10 1.00 M .37 .73 L .07 .05 / like Latin N whose left leg is short and leans
108E5 / G M .11 .93 C .32 .65 .32 .32 .08 .05 / a bow like a closing bracket
108E6 / G M .07 1.00 L .07 .00 / a plain stem
108E7 / G M .07 .00 L .07 .92 L .90 .07 L .90 1.00 / like Latin N
108E8 / G M .54 1.28 C .26 1.04 .06 .76 .06 .50 C .06 .21 .25 .06 .49 .06 C .80 .06 1.02 .30 .80 .68 / like the digit 6 whose bowl stays open at the top
108E9 / G M .42 .95 C .14 .93 .00 .81 .09 .62 C .18 .47 .38 .32 .20 .09 / a small stroke that bends twice, like Latin S
108EA / G M .03 .94 L .66 .94 C .74 .94 .77 .90 .77 .82 L .77 -.38 / like the digit 7 with a long stem that goes below the line
108EB / G M .08 1.28 L .58 .73 C .65 .67 .67 .62 .67 .53 L .67 .07 / a stroke that falls from the upper left, above the other letters, and turns into a stem
108EC / G M .03 .94 L .88 .94 C .95 .94 .98 .90 .98 .82 L .98 .00 M .28 1.25 L .28 .00 / two legs under a bar; the left leg rises above the bar
108ED / G M .07 1.00 L .07 -.38 / a long stem that goes below the line
108EE / G M .07 1.25 L .07 .00 M .07 .94 L .88 .94 C .95 .94 .98 .90 .98 .82 L .98 .00 / like Latin h with square shoulders and a high left stem
108EF / G M .06 .87 L .48 .50 L .06 .12 / an angle that points right
108F0 / G M .78 .57 C .78 .32 .62 .20 .43 .20 C .22 .20 .06 .35 .06 .56 C .06 .79 .22 .94 .43 .94 C .66 .94 .80 .78 .80 .56 L .80 -.38 / like the digit 9 with a long straight stem
108F1 / G M .07 -.38 L .07 .92 L .90 .07 L .90 1.00 / like Latin N with a long left leg that goes below the line
108F2 / G M .03 .94 L .88 .94 C .95 .94 .99 .90 .99 .82 L .99 .00 M .28 .94 L .28 .00 / two legs under a bar that goes on to the left
108F4 / G M .07 .13 L .07 .94 L 1.23 .06 L .15 .06 C .08 .06 .07 .08 .07 .15 / a triangle with an upright left side
108F5 / G M .07 1.00 L .07 -.38 M .07 .57 L .68 .57 C .75 .57 .78 .53 .78 .45 L .78 .00 / like Latin h with square shoulders, whose stem goes below the line
108FB / G M .07 1.00 L .07 -.38 / a long stem that goes below the line, the number one
108FC / G M .06 .94 L .55 .50 L .06 .06 / a tall angle that points right, the number five
108FD / G M .03 .94 L .72 .94 C .79 .94 .82 .90 .82 .82 L .82 .00 / like the digit 7 with an upright stem and a long bar, the number ten
108FE / G M .07 .95 L .42 .72 L .08 .50 L .42 .28 L .07 .05 / like the digit 3 with sharp corners, the number twenty
108FF / G M .10 .06 L .75 .95 L 1.40 .06 L .10 .06 / a wide triangle, the number one hundred
""")
ABOUT = "Hatran letters are straight strokes with round corners, about as tall as capitals, written from right to left. Some go below the line and a few rise higher. The letters daleth and resh share one shape. The last five signs are numbers."
alphabet(globals(), FORMS, words=NOTES, bold=0.85, depth=0.35, pairs=lambda a, b: False)
METRICS = (1010, -410)
_l = [chr(u) for u in FORMS]
_words = " ".join("".join(_l[(i * a + b) % len(_l)] for a, b in ((1, 0), (7, 3), (5, 1), (3, 2))[:2 + i % 3]) for i in range(len(_l)))
QA = dict(
    code="Hatr", ocr=None, letters=[c for c in _l if c not in ""], words=_words, ref="𐣥",
    trusted=["npm/noto-sans-hatran"], pointed=_words, room=(-560, 1330))
ACCEPTED = {"a sharp corner in bold, drawn like the corners of Arbux Sans's Z, N and M": "𐣢𐣤𐣧𐣰𐣱𐣴𐣿"}      # looked at zoomed in (qa_zoom.py)
