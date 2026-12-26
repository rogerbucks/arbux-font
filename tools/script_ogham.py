"""Arbux Ogham: original drawings for early Irish, the script cut along the edge of standing stones. A preview until specialists approve it.

Strokes on a line. Drawn with tools/alphabet.py. What every character must look like: docs/scripts/ogham.txt.
"""
from alphabet import alphabet, table

SCRIPT = dict(tag="ogam", lang="sga-Ogam")
GALLERY = ("Europe and the Caucasus", "Early Irish", "ᚑᚌᚐᚋ")
FORMS, NOTES = table("""
1680 / G M .00 .43 L .38 .43 J .00 .43 .38 .43 / the space between words: a plain piece of the line
1681 / G M 0.23 .43 L 0.23 -.14 J .23 .43 .23 .43 / one stroke below the line
1682 / G M 0.23 .43 L 0.23 -.14 M 0.452+0.35 .43 L 0.452+0.35 -.14 M .23 .43 L 0.452+0.35 .43 J .23 .43 0.452 .43 / two strokes below the line
1683 / G M 0.23 .43 L 0.23 -.14 M 0.452+0.35 .43 L 0.452+0.35 -.14 M 0.674+0.70 .43 L 0.674+0.70 -.14 M .23 .43 L 0.674+0.70 .43 J .23 .43 0.674 .43 / three strokes below the line
1684 / G M 0.23 .43 L 0.23 -.14 M 0.452+0.35 .43 L 0.452+0.35 -.14 M 0.674+0.70 .43 L 0.674+0.70 -.14 M 0.896+1.05 .43 L 0.896+1.05 -.14 M .23 .43 L 0.896+1.05 .43 J .23 .43 0.896 .43 / four strokes below the line
1685 / G M 0.23 .43 L 0.23 -.14 M 0.452+0.35 .43 L 0.452+0.35 -.14 M 0.674+0.70 .43 L 0.674+0.70 -.14 M 0.896+1.05 .43 L 0.896+1.05 -.14 M 1.118+1.40 .43 L 1.118+1.40 -.14 M .23 .43 L 1.118+1.40 .43 J .23 .43 1.118 .43 / five strokes below the line
1686 / G M 0.23 1.00 L 0.23 .43 J .23 .43 .23 .43 / one stroke above the line
1687 / G M 0.23 1.00 L 0.23 .43 M 0.452+0.35 1.00 L 0.452+0.35 .43 M .23 .43 L 0.452+0.35 .43 J .23 .43 0.452 .43 / two strokes above the line
1688 / G M 0.23 1.00 L 0.23 .43 M 0.452+0.35 1.00 L 0.452+0.35 .43 M 0.674+0.70 1.00 L 0.674+0.70 .43 M .23 .43 L 0.674+0.70 .43 J .23 .43 0.674 .43 / three strokes above the line
1689 / G M 0.23 1.00 L 0.23 .43 M 0.452+0.35 1.00 L 0.452+0.35 .43 M 0.674+0.70 1.00 L 0.674+0.70 .43 M 0.896+1.05 1.00 L 0.896+1.05 .43 M .23 .43 L 0.896+1.05 .43 J .23 .43 0.896 .43 / four strokes above the line
168A / G M 0.23 1.00 L 0.23 .43 M 0.452+0.35 1.00 L 0.452+0.35 .43 M 0.674+0.70 1.00 L 0.674+0.70 .43 M 0.896+1.05 1.00 L 0.896+1.05 .43 M 1.118+1.40 1.00 L 1.118+1.40 .43 M .23 .43 L 1.118+1.40 .43 J .23 .43 1.118 .43 / five strokes above the line
168B / G M 0.35 1.00 L 0.11 -.14 J .23 .43 .23 .43 / one stroke that slants across the line
168C / G M 0.35 1.00 L 0.11 -.14 M 0.572+0.35 1.00 L 0.332+0.35 -.14 M .23 .43 L 0.452+0.35 .43 J .23 .43 0.452 .43 / two strokes that slant across the line
168D / G M 0.35 1.00 L 0.11 -.14 M 0.572+0.35 1.00 L 0.332+0.35 -.14 M 0.794+0.70 1.00 L 0.554+0.70 -.14 M .23 .43 L 0.674+0.70 .43 J .23 .43 0.674 .43 / three strokes that slant across the line
168E / G M 0.35 1.00 L 0.11 -.14 M 0.572+0.35 1.00 L 0.332+0.35 -.14 M 0.794+0.70 1.00 L 0.554+0.70 -.14 M 1.016+1.05 1.00 L 0.776+1.05 -.14 M .23 .43 L 0.896+1.05 .43 J .23 .43 0.896 .43 / four strokes that slant across the line
168F / G M 0.35 1.00 L 0.11 -.14 M 0.572+0.35 1.00 L 0.332+0.35 -.14 M 0.794+0.70 1.00 L 0.554+0.70 -.14 M 1.016+1.05 1.00 L 0.776+1.05 -.14 M 1.238+1.40 1.00 L 0.998+1.40 -.14 M .23 .43 L 1.118+1.40 .43 J .23 .43 1.118 .43 / five strokes that slant across the line
1690 / G M 0.23 .61 L 0.23 .25 J .23 .43 .23 .43 / one short stroke across the line
1691 / G M 0.23 .61 L 0.23 .25 M 0.452+0.35 .61 L 0.452+0.35 .25 M .23 .43 L 0.452+0.35 .43 J .23 .43 0.452 .43 / two short strokes across the line
1692 / G M 0.23 .61 L 0.23 .25 M 0.452+0.35 .61 L 0.452+0.35 .25 M 0.674+0.70 .61 L 0.674+0.70 .25 M .23 .43 L 0.674+0.70 .43 J .23 .43 0.674 .43 / three short strokes across the line
1693 / G M 0.23 .61 L 0.23 .25 M 0.452+0.35 .61 L 0.452+0.35 .25 M 0.674+0.70 .61 L 0.674+0.70 .25 M 0.896+1.05 .61 L 0.896+1.05 .25 M .23 .43 L 0.896+1.05 .43 J .23 .43 0.896 .43 / four short strokes across the line
1694 / G M 0.23 .61 L 0.23 .25 M 0.452+0.35 .61 L 0.452+0.35 .25 M 0.674+0.70 .61 L 0.674+0.70 .25 M 0.896+1.05 .61 L 0.896+1.05 .25 M 1.118+1.40 .61 L 1.118+1.40 .25 M .23 .43 L 1.118+1.40 .43 J .23 .43 1.118 .43 / five short strokes across the line
1695 / G M .05 1.00 L .42 -.14 M .42 1.00 L .05 -.14 J .23 .43 .23 .43 / a cross like Latin X on the line
1696 / G M .34 .96 L .05 .43 L .34 -.10 L .63 .43 L .34 .96 M .05 .43 L .63 .43 J .05 .43 .63 .43 / a diamond on the line
1697 / G M .17 .43 L .68 .43 M .17 .43 L .17 -.11 L .68 -.11 L .68 .18 L .46 .18 J .17 .43 .68 .43 / a square spiral below the line
1698 / G W .5 M .03 .43 L .63 -.14 M .25 .43 L .85 -.14 M .63 .43 L .03 -.14 M .85 .43 L .25 -.14 M .03 .43 L .85 .43 J .03 .43 .85 .43 / a lattice of two crosses below the line
1699 / G W .5 M .15 1.48 L .15 .43 M .42 1.48 L .42 .43 M .68 1.48 L .68 .43 M .94 1.48 L .94 .43 M .03 1.37 L 1.06 1.37 M .03 1.15 L 1.06 1.15 M .03 .92 L 1.06 .92 M .03 .70 L 1.06 .70 M .15 .43 L .94 .43 J .15 .43 .94 .43 / a grid of four stems and four bars above the line
169A / G M .12 .20 L .71 .20 M .12 .43 L .71 .43 J .12 .43 .71 .43 / a bar under the line, apart from it
169B / G M .06 1.00 L .42 .43 L .06 -.14 J .42 .43 .42 .43 N / the feather that opens a text: an angle that points right, where the line starts
169C / G M .42 1.00 L .06 .43 L .42 -.14 J .06 .43 .06 .43 Y / the feather that closes a text: an angle that points left, where the line ends
""")
ABOUT = "Ogham letters are one to five strokes on a line that runs through the whole text at half height. Strokes go below the line, above it or across it, and short ones for vowels just cross it."
alphabet(globals(), FORMS, words=NOTES, bold=0.62, depth=0.35, pairs=lambda a, b: False, always=tuple(u for u, t in FORMS.items() if "J " in t))
METRICS = (1360, -410)
_l = [chr(u) for u in FORMS]
_words = " ".join("".join(_l[(i * a + b) % len(_l)] for a, b in ((1, 0), (7, 3), (5, 1), (3, 2))[:2 + i % 3]) for i in range(len(_l)))
QA = dict(
    code="Ogam", ocr=None, letters=[c for c in _l if c not in " "], words=_words, ref="ᚏ",
    trusted=["npm/noto-sans-ogham"], pointed=_words, room=(-560, 1530), midline=0.43)
ACCEPTED = {}
