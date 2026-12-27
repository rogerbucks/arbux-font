"""Arbux Ogham: original drawings for early Irish, the script cut along the edge of standing stones. A preview until specialists approve it.

Strokes on a line. Drawn with tools/alphabet.py. What every character must look like: docs/scripts/ogham.txt.
"""
from alphabet import alphabet, table

SCRIPT = dict(tag="ogam", lang="sga-Ogam")
GALLERY = ("Europe and the Caucasus", "Early Irish", "ᚑᚌᚐᚋ")
FORMS, NOTES = table("""
1680 / G M .00 .43 L .38 .43 J .00 .43 .38 .43 / the space between words: a plain piece of the line
1681 / G M 0.23 0.43 L 0.23 -0.14 J .23 .43 0.230 .43 0.040 0.420 / one stroke below the line
1682 / G M 0.23 0.43 L 0.23 -0.14 M 0.449 0.43 L 0.449 -0.14 M .23 .43 L 0.449 .43 J .23 .43 0.449 .43 0.040 0.639 / two strokes below the line
1683 / G M 0.23 0.43 L 0.23 -0.14 M 0.449 0.43 L 0.449 -0.14 M 0.668 0.43 L 0.668 -0.14 M .23 .43 L 0.668 .43 J .23 .43 0.668 .43 0.040 0.858 / three strokes below the line
1684 / G M 0.23 0.43 L 0.23 -0.14 M 0.449 0.43 L 0.449 -0.14 M 0.668 0.43 L 0.668 -0.14 M 0.887 0.43 L 0.887 -0.14 M .23 .43 L 0.887 .43 J .23 .43 0.887 .43 0.040 1.077 / four strokes below the line
1685 / G M 0.23 0.43 L 0.23 -0.14 M 0.449 0.43 L 0.449 -0.14 M 0.668 0.43 L 0.668 -0.14 M 0.887 0.43 L 0.887 -0.14 M 1.106 0.43 L 1.106 -0.14 M .23 .43 L 1.106 .43 J .23 .43 1.106 .43 0.040 1.296 / five strokes below the line
1686 / G M 0.23 1.00 L 0.23 0.43 J .23 .43 0.230 .43 0.040 0.420 / one stroke above the line
1687 / G M 0.23 1.00 L 0.23 0.43 M 0.449 1.00 L 0.449 0.43 M .23 .43 L 0.449 .43 J .23 .43 0.449 .43 0.040 0.639 / two strokes above the line
1688 / G M 0.23 1.00 L 0.23 0.43 M 0.449 1.00 L 0.449 0.43 M 0.668 1.00 L 0.668 0.43 M .23 .43 L 0.668 .43 J .23 .43 0.668 .43 0.040 0.858 / three strokes above the line
1689 / G M 0.23 1.00 L 0.23 0.43 M 0.449 1.00 L 0.449 0.43 M 0.668 1.00 L 0.668 0.43 M 0.887 1.00 L 0.887 0.43 M .23 .43 L 0.887 .43 J .23 .43 0.887 .43 0.040 1.077 / four strokes above the line
168A / G M 0.23 1.00 L 0.23 0.43 M 0.449 1.00 L 0.449 0.43 M 0.668 1.00 L 0.668 0.43 M 0.887 1.00 L 0.887 0.43 M 1.106 1.00 L 1.106 0.43 M .23 .43 L 1.106 .43 J .23 .43 1.106 .43 0.040 1.296 / five strokes above the line
168B / G M 0.33 1.00 L 0.13 -0.14 J .23 .43 0.230 .43 0.025 0.435 / one stroke that slants across the line
168C / G M 0.33 1.00 L 0.13 -0.14 M 0.549 1.00 L 0.349 -0.14 M .23 .43 L 0.449 .43 J .23 .43 0.449 .43 0.025 0.654 / two strokes that slant across the line
168D / G M 0.33 1.00 L 0.13 -0.14 M 0.549 1.00 L 0.349 -0.14 M 0.768 1.00 L 0.568 -0.14 M .23 .43 L 0.668 .43 J .23 .43 0.668 .43 0.025 0.873 / three strokes that slant across the line
168E / G M 0.33 1.00 L 0.13 -0.14 M 0.549 1.00 L 0.349 -0.14 M 0.768 1.00 L 0.568 -0.14 M 0.987 1.00 L 0.787 -0.14 M .23 .43 L 0.887 .43 J .23 .43 0.887 .43 0.025 1.092 / four strokes that slant across the line
168F / G M 0.33 1.00 L 0.13 -0.14 M 0.549 1.00 L 0.349 -0.14 M 0.768 1.00 L 0.568 -0.14 M 0.987 1.00 L 0.787 -0.14 M 1.206 1.00 L 1.006 -0.14 M .23 .43 L 1.106 .43 J .23 .43 1.106 .43 0.025 1.311 / five strokes that slant across the line
1690 / G M 0.23 0.59 L 0.23 0.27 J .23 .43 0.230 .43 0.040 0.420 / one short stroke across the line
1691 / G M 0.23 0.59 L 0.23 0.27 M 0.449 0.59 L 0.449 0.27 M .23 .43 L 0.449 .43 J .23 .43 0.449 .43 0.040 0.639 / two short strokes across the line
1692 / G M 0.23 0.59 L 0.23 0.27 M 0.449 0.59 L 0.449 0.27 M 0.668 0.59 L 0.668 0.27 M .23 .43 L 0.668 .43 J .23 .43 0.668 .43 0.040 0.858 / three short strokes across the line
1693 / G M 0.23 0.59 L 0.23 0.27 M 0.449 0.59 L 0.449 0.27 M 0.668 0.59 L 0.668 0.27 M 0.887 0.59 L 0.887 0.27 M .23 .43 L 0.887 .43 J .23 .43 0.887 .43 0.040 1.077 / four short strokes across the line
1694 / G M 0.23 0.59 L 0.23 0.27 M 0.449 0.59 L 0.449 0.27 M 0.668 0.59 L 0.668 0.27 M 0.887 0.59 L 0.887 0.27 M 1.106 0.59 L 1.106 0.27 M .23 .43 L 1.106 .43 J .23 .43 1.106 .43 0.040 1.296 / five short strokes across the line
1695 / G M .05 1.00 L .42 -.14 M .42 1.00 L .05 -.14 J .23 .43 .23 .43 / a cross like Latin X on the line
1696 / G M .34 .96 L .05 .43 L .34 -.10 L .63 .43 L .34 .96 M .05 .43 L .63 .43 J .05 .43 .63 .43 / a diamond on the line
1697 / G W 0.6 M 0.17 .43 L 0.62 .43 M 0.17 .43 L 0.17 -.11 L 0.62 -.11 L 0.62 0.19 L 0.43 0.19 E J 0.17 .43 0.62 .43 0.00 0.81 / a square spiral below the line
1698 / G W 0.3 M 0.05 .43 L 0.82 .43 M 0.05 .43 L 0.61 -.14 M 0.26 .43 L 0.82 -.14 M 0.61 .43 L 0.05 -.14 M 0.82 .43 L 0.26 -.14 E J 0.05 .43 0.82 .43 -0.14 1.01 / a lattice of two crosses below the line
1699 / G W .5 M .15 .43 L .94 .43 M .15 1.48 L .15 .43 M .42 1.48 L .42 .43 M .68 1.48 L .68 .43 M .94 1.48 L .94 .43 M .03 1.37 L 1.06 1.37 M .03 1.15 L 1.06 1.15 M .03 .92 L 1.06 .92 M .03 .70 L 1.06 .70 E J .15 .43 .94 .43 -0.15 1.24 / a grid of four stems and four bars above the line
169A / G M .12 .20 L .71 .20 M .12 .43 L .71 .43 J .12 .43 .71 .43 / a bar under the line, apart from it
169B / G T -.06 M .06 1.00 L .42 .43 L .06 -.14 J .42 .43 .42 .43 N / the feather that opens a text: an angle that points right, where the line starts
169C / G T 0 -.06 M .42 1.00 L .06 .43 L .42 -.14 J .06 .43 .06 .43 Y / the feather that closes a text: an angle that points left, where the line ends
""")
ABOUT = "Ogham letters are one to five strokes on a line that runs through the whole text at half height. Strokes go below the line, above it or across it, and short ones for vowels just cross it."
alphabet(globals(), FORMS, words=NOTES, bold=0.5, depth=0.35, pairs=lambda a, b: False, always=tuple(u for u, t in FORMS.items() if "J " in t))


def _lighter(fn, share=.87):
    """Every stroke a little thinner, the line included: strokes this close together look darker than English otherwise (tools/qa_weight.py)."""
    def draw(P):
        st, given = fn(P)
        for s in st:
            if hasattr(s, "wf"): s.wf *= share
        return st, given
    return draw


LETTERS = {n: (u, _lighter(fn)) for n, (u, fn) in globals()["LETTERS"].items()}
METRICS = (1360, -410)
_l = [chr(u) for u in FORMS]
_words = " ".join("".join(_l[(i * a + b) % len(_l)] for a, b in ((1, 0), (7, 3), (5, 1), (3, 2))[:2 + i % 3]) for i in range(len(_l)))
QA = dict(
    code="Ogam", ocr=None, letters=[c for c in _l if c not in " "], words=_words, ref="ᚏ",
    trusted=["npm/noto-sans-ogham"], pointed=_words, room=(-560, 1530), midline=0.43, line_ends="[\u169b\u169c]")
ACCEPTED = {}
