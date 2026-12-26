"""Arbux Inscriptional Parthian: original drawings for Parthian, a language of ancient Iran, as it was cut in stone. A preview until specialists approve it.

Flat bars that bend down to the left, and round bows. Drawn with tools/alphabet.py. What every character must look like: docs/scripts/parthian.txt.
"""
from alphabet import alphabet, table

SCRIPT = dict(tag="prti", lang="xpr-Prti", name="Inscr Parthian", rtl=True)
GALLERY = ("Middle East", "Parthian, a language of ancient Iran, on stone", None)
FORMS, NOTES = table("""
10B40 / G M .35 1.00 L .85 .07 M 1.15 1.00 L 1.15 .07 L .00 .07 / a stem at the right on a long bar, with a leaning stroke at its left
10B41 / G M .22 .98 C .32 .81 .52 .82 .68 .84 C .88 .87 .97 .95 1.12 .95 C 1.34 .95 1.45 .78 1.45 .55 C 1.45 .27 1.31 .07 1.00 .07 L .00 .07 / a wide bow open at the left, with a wave in its top and a long foot
10B42 / G M .06 .79 C .18 .61 .35 .62 .49 .65 C .71 .70 .86 .85 .97 1.00 C .94 .44 .60 .07 .03 .05 / a cup whose right side runs back down to the left in a long bow
10B43 / G M .19 1.00 C .20 .79 .29 .72 .54 .72 L .98 .72 C .94 .32 .62 .13 .02 .14 M .05 -.24 C .08 -.04 .49 -.04 .52 -.24 / a hooked bar whose right end bends down to the left, with a small arch below
10B44 / G M .57 1.00 L .57 .48 C .57 .21 .46 .05 .28 .05 C .14 .05 .06 .15 .06 .27 C .06 .47 .23 .53 .43 .53 L 1.04 .53 M 1.04 1.00 L 1.04 .00 / two stems joined by a bar, the left one with a loop at its foot
10B45 / G M .08 .57 C .08 .81 .25 .95 .49 .95 C .71 .95 .85 .78 .85 .55 C .85 .22 .63 .05 .26 .05 / a wide round hook, open at the left
10B46 / G M .45 .98 C .22 .75 .22 .65 .28 .50 C .40 .24 .35 .05 .12 .05 C .08 .05 .05 .05 .00 .07 / a narrow wavy stroke like Latin s
10B47 / G M .00 .05 C .38 .12 .63 .50 .64 1.00 C .66 .45 .85 .10 1.23 .07 L 1.29 .07 M 1.29 1.00 L 1.29 .00 / a tall peak with two hollow sides, joined to a stem at the right
10B48 / G M .08 1.00 C .09 .79 .15 .72 .34 .72 L .57 .72 C .55 .30 .38 .07 .00 .07 M .79 1.00 C .80 .79 .86 .72 1.05 .72 L 1.28 .72 C 1.26 .30 1.09 .07 .72 .07 / two hooked bars side by side, each bending down to the left
10B49 / G M .27 1.00 L .27 .35 C .27 .16 .18 .05 .00 .05 / a stem whose foot bends to the left
10B4A / G M .75 1.00 C .76 .79 .85 .72 1.06 .72 L 1.40 .72 C 1.34 .27 1.03 .07 .62 .07 L .00 .07 / a hooked bar whose right end bends down into a long foot to the left
10B4B / G M .31 1.42 L .31 .75 M .05 .61 C .14 .72 .23 .75 .34 .75 C .55 .75 .71 .62 .71 .44 C .71 .21 .52 .07 .31 .07 L .12 .07 / a bow open at the left with a tall stem on top
10B4C / G M .08 1.00 C .09 .82 .17 .76 .38 .76 L 1.03 .76 C 1.02 .32 .89 .07 .62 .06 M .78 1.22 C .54 1.21 .45 1.04 .43 .76 C .42 .30 .28 .06 .06 .06 / a hooked bar with a tall curved stroke through it and a leg at the right
10B4D / G M 1.36 1.00 L 1.36 -.24 L .00 -.24 / a stem that goes below the line and turns into a long bar to the left
10B4E / G M .00 .06 C .31 .07 .42 .32 .42 .64 L .42 .93 L 1.06 .93 L 1.06 .55 C 1.06 .32 .94 .15 .75 .02 / a flat gate whose legs bend to the left
10B4F / G M .24 1.00 C .25 .82 .37 .79 .54 .82 C .78 .87 .94 .75 .94 .50 C .94 .21 .72 .07 .42 .07 L .00 .07 / a bow open at the left, with a small hook at its top left
10B50 / G M .39 1.22 C .49 .79 .48 .10 .00 .06 M .41 1.16 C .55 .79 .85 .62 1.14 .60 C 1.11 .30 .92 .07 .66 .06 / a tall peak: a leg that bends to the left, and a bow down the right side
10B51 / G M .00 -.38 L .85 -.38 C 1.18 -.38 1.26 -.12 1.31 .15 L 1.48 1.00 L 1.60 .67 C 1.66 .52 1.74 .48 1.94 .48 M 1.93 1.00 L 1.93 .65 C 1.93 .58 1.97 .53 2.02 .48 / a cup joined to a long leaning stroke that ends in a bar to the left below the line
10B52 / G M .10 1.00 C .11 .84 .22 .78 .46 .77 L .95 .76 C .92 .30 .78 .07 .55 .05 M .40 .77 C .38 .33 .26 .07 .00 .05 / a hooked bar with two legs that bend to the left
10B53 / G M .17 1.00 C .18 .79 .26 .72 .48 .72 L .98 .72 C .89 .27 .58 .07 .00 .07 / a hooked bar whose right end bends down to the left
10B54 / G M .00 .95 C .23 .95 .28 .81 .28 .50 C .28 .23 .25 .07 .19 -.12 M .28 .56 C .51 .67 .69 .79 .86 .96 M .26 .08 C .52 .16 .72 .30 .88 .44 / a hooked stem with two arms that rise to the right
10B55 / G M .26 1.22 C .42 .73 .31 .27 .05 .00 M .34 .82 C .45 .95 .57 .95 .71 .95 C .92 .95 1.02 .82 1.02 .61 C 1.02 .35 .88 .13 .74 .00 / like Latin h with leaning legs
10B58 / G M .27 1.33 L .27 .35 C .27 .16 .18 .05 .00 .05 / the number one: a tall stem whose foot bends to the left
10B59 / G M .27 1.33 L .27 .35 C .27 .16 .18 .05 .00 .05 M .72 1.33 L .72 .35 C .72 .16 .63 .05 .45 .05 / the number two: two tall stems whose feet bend to the left
10B5A / G M .27 1.33 L .27 .35 C .27 .16 .18 .05 .00 .05 M .72 1.33 L .72 .35 C .72 .16 .63 .05 .45 .05 M 1.16 1.33 L 1.16 .35 C 1.16 .16 1.08 .05 .89 .05 / the number three: three tall stems whose feet bend to the left
10B5B / G M .27 1.33 L .27 .35 C .27 .16 .18 .05 .00 .05 M .72 1.33 L .72 .35 C .72 .16 .63 .05 .45 .05 M 1.16 1.33 L 1.16 .35 C 1.16 .16 1.08 .05 .89 .05 M 1.61 1.33 L 1.61 .35 C 1.61 .16 1.52 .05 1.34 .05 / the number four: four tall stems whose feet bend to the left
10B5C / G M .91 1.00 C .89 .81 .75 .70 .52 .70 C .31 .70 .12 .78 .08 1.00 C .11 .42 .46 .05 1.04 .05 / the number ten: a cup whose left side runs down in a long bow to the right
10B5D / G M .00 .07 L .38 .07 C .78 .07 .97 .30 .97 .59 C .97 .82 .85 .95 .65 .95 C .46 .95 .35 .82 .35 .67 C .35 .48 .49 .39 .66 .39 C .80 .39 .91 .45 .95 .56 / the number twenty: like the digit 9 with a long flat foot
10B5E / G M 1.04 1.32 C 1.22 1.32 1.29 1.21 1.29 1.12 C 1.29 .95 1.20 .87 1.06 .87 C .77 .87 .71 1.27 .42 1.27 C .26 1.27 .18 1.16 .18 1.05 C .18 .85 .51 .88 .51 .68 C .51 .47 .08 .55 .08 .28 C .08 .15 .18 .08 .34 .08 L 1.52 .08 / the number one hundred: a long winding stroke over a bar
10B5F / G M .57 1.33 L .57 .87 M .27 .79 C .37 .85 .48 .87 .57 .87 C .80 .87 .97 .73 .97 .52 C .97 .24 .77 .08 .49 .08 L .00 .08 / the number one thousand: a bow open at the left with a short stem on top
""")
ABOUT = "Inscriptional Parthian runs from right to left. Its letters are flat bars that bend down to the left, round bows and plain stems, as tall as capitals; some rise higher or go below the line. The last eight characters are numbers."
alphabet(globals(), FORMS, words=NOTES, bold=0.8, high=0.86, depth=0.35, pairs=lambda a, b: False)
METRICS = (1110, -410)
_l = [chr(u) for u in FORMS]
_words = " ".join("".join(_l[(i * a + b) % len(_l)] for a, b in ((1, 0), (7, 3), (5, 1), (3, 2))[:2 + i % 3]) for i in range(len(_l)))
QA = dict(
    code="Prti", ocr=None, letters=[c for c in _l if c not in ""], words=_words, ref="𐭀",
    trusted=["npm/noto-sans-inscriptional-parthian"], pointed=_words, room=(-560, 1430))
ACCEPTED = {"a sharp corner in bold, drawn like the corners of Arbux Sans's Z, N and M": "𐭃"}      # looked at zoomed in (qa_zoom.py)
