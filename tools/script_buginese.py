"""Arbux Buginese: original drawings for the Bugis and Makassar languages of Sulawesi. A preview until native readers approve it.

Hills and valleys of straight strokes with round corners. Drawn with tools/alphabet.py. What every character must look like: docs/scripts/buginese.txt.
"""
from alphabet import alphabet, table

FORMS, NOTES = table("""
1A00 / G M .05 .28 L .80 .95 M .40 .06 L 1.13 .71 / two leaning strokes side by side
1A01 / G M .05 .06 R .71 .66 .22 R 1.29 -.02 .25 R 1.69 .36 .25 L 1.05 1.07 D .70 .12 1.4-4 / a hill, a valley and a long arm that leans back to the upper left, with a dot under the hill
1A02 / G M .05 .06 L .54 .50 M .27 .91 L 1.03 .05 / a stroke that leans left, joined in its middle by a short stroke from the lower left
1A03 / G M .05 .13 R .80 .80 .25 L 1.29 .29 M .45 .48 C .60 .60 .70 .48 .77 .40 L 1.04 .07 / a hill with a second right side below the first
1A04 / G M .05 .06 R .71 .66 .22 R 1.29 -.02 .25 R 1.69 .36 .25 L 1.05 1.07 / a hill, a valley and a long arm that leans back to the upper left
1A05 / G M .06 .06 L .55 .50 M 1.04 .05 R .30 .90 .25 R .71 1.26 .25 L 1.14 .77 / a stroke that leans left and hooks right at the top, joined by a short stroke from the lower left
1A06 / G M .05 .76 R .74 -.02 .25 L 1.56 .75 / a wide valley
1A07 / G M .05 .05 L .55 .50 M .26 .92 R 1.07 .02 .25 R 1.49 .38 .25 L .97 .92 / a valley whose right arm leans back, joined at the left by a short stroke from the lower left
1A08 / G M .05 .05 R .88 .80 .25 L 1.56 .05 / a wide hill
1A09 / G M .05 .76 R .74 -.02 .25 L 1.56 .75 D .76 .68 1.4-4 / a wide valley with a dot above it
1A0A / G M .05 .05 R .88 .80 .25 L 1.56 .05 D .86 .12 1.4-4 / a wide hill with a dot below it
1A0B / G M .06 .05 R .70 .63 .22 R 1.28 -.01 .25 R 1.69 .36 .25 L 1.06 1.07 M .47 .05 R .70 .26 .12 L .92 .03 / a hill, a valley and a long arm that leans back, with a small hill under the first
1A0C / G W 0.6 M .05 .07 R .88 .82 .25 L 1.31 .35 M .83 .44 R 1.26 -.04 .25 R 1.70 .36 .25 L 1.06 1.07 / a hill and a valley side by side that reach into each other, the valley's right arm leaning back
1A0D / G M .05 .07 R .87 .81 .25 L 1.27 .41 R .82 -.00 .25 L .61 .24 / a hill whose right side turns back inward at a corner and ends in a hook
1A0E / G W .7 M .05 .29 R .62 .80 .22 R 1.06 .27 .12 R 1.57 .80 .22 L 2.06 .29 M .73 .34 R 1.06 -.03 .22 L 1.43 .32 / two hills with a small valley below the middle
1A0F / G M .05 .07 R .87 .81 .25 L 1.56 .07 M .73 .07 R 1.56 .81 .25 L 2.24 .07 / two crossing hills
1A10 / G M .05 .09 R .58 .71 .17 R 1.06 .02 .15 R 1.59 .71 .17 L 2.05 .09 D .56 .16 1.3-4 D 1.58 .16 1.3-4 / two hills with a dot below each
1A11 / G M .06 .27 R .70 .85 .25 L 1.12 .40 M .36 .09 R .74 .44 .15 L 1.06 .09 / a hill with a smaller hill below it
1A12 / G M .05 .22 R .62 .73 .22 R 1.17 .13 .22 L 1.52 .48 M 1.11 .57 R 1.47 .90 .2 L 2.10 .21 / a hill and a valley, with a second hill at the upper right
1A13 / G M .05 .09 R .58 .71 .17 R 1.06 .02 .15 R 1.59 .71 .17 L 2.05 .09 / two hills
1A14 / G M .05 .42 R .50 .85 .25 L .91 .42 R .46 .01 .25 L .05 .42 Z / a leaf: a ring with a corner at the left and at the right
1A15 / G M .05 .09 R .58 .71 .17 R 1.07 .02 .15 R 1.60 .71 .17 L 2.05 .09 D 1.58 .16 1.3-4 / two hills with a dot below the second
1A16 / G M .05 .42 R .51 .85 .25 R 1.30 .01 .25 L 1.72 .42 R 1.34 .85 .25 R .47 .01 .25 L .05 .42 Z / two leaves side by side, like the sign for infinity
1A19 / G M .43 .84 R .01 .47 .15 L .53 -.03 / a vowel sign before the letter: an angle that points left
1A1A / G M .07 .43 R .42 .78 .15 L 1.11 .05 / a vowel sign after the letter: a hill with a long right side
1A1E / G D .11 .80 1.6-4 D .39 .46 1.6-4 D .67 .12 1.6-4 / the mark for a pause: three dots that step down to the right
1A1F / G W .6 M .06 .58 R .42 .90 .15 L .74 .58 b 0+1 e 0+1 M .41 1.07 L .41 .80 M .06 .41 R .36 .09 .15 L .74 .41 M .36 .15 L .36 -.08 / the mark for the end of a section: a hill over a valley, each with a short upright
""")
MARKS_ = {
    0x1A17: ("top", "D 0 .08 1.3-4", "a vowel sign: a dot above"),
    0x1A18: ("bot", "D 0 -.08 1.3-4", "a vowel sign: a dot below"),
    0x1A1B: ("top", "M -.13 .40 L .11 .19 L -.10 .02", "a vowel sign: a small angle above that points right"),
}
ABOUT = "Buginese (Lontara) letters are hills and valleys of leaning strokes. Vowel signs are dots and small angles around the letter."
alphabet(globals(), FORMS, words=NOTES, bold=0.85, high=0.86, depth=0.35, marks=MARKS_)
_l = [chr(u) for u in FORMS]
_words = " ".join("".join(_l[(i * a + b) % len(_l)] for a, b in ((1, 0), (7, 3), (5, 1), (3, 2))[:2 + i % 3]) for i in range(len(_l)))
_m = [chr(u) for u in MARKS_]; _words += " " + " ".join(l + m for l in _l[:23] if l != "᜕" for m in _m)
QA = dict(
    code="Bugi", ocr=None, letters=[c for c in _l if c not in "ꥒᨙᨚ᜕᜴"], words=_words, ref="ᨆ", marks=_m, joined=False,
    trusted=["npm/noto-sans-buginese", "noto/NotoSansBuginese-Regular.ttf"], pointed=_words)
ACCEPTED = {"a sharp corner in bold, drawn like the corners of Arbux Sans's Z, N and M": "ᨂᨅᨇ"}      # looked at zoomed in (qa_zoom.py)
