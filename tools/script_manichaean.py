"""Arbux Manichaean: original drawings for Middle Persian, Parthian, Sogdian and other languages, in the script of the prophet Mani’s followers. A preview until specialists approve it.

Soft waves, loops and bars that join along the line. Drawn with tools/alphabet.py. What every character must look like: docs/scripts/manichaean.txt.
"""
from alphabet import alphabet, table

SCRIPT = dict(tag="mani", lang="xmn-Mani", rtl=True)
GALLERY = ("Middle East", "Middle Persian, Parthian and Sogdian, in the books of the Manichaeans", None)
FORMS, NOTES = table("""
10AC0 / G M .11 -.02 L .11 .30 C .11 .55 .21 .65 .37 .65 C .61 .65 .85 .53 .99 .38 M .95 1.01 C .93 .69 1.06 .38 1.07 -.02 J .11 .06 1.07 .06 / an arch whose right end meets a taller bent stroke
10AC1 / G M .67 .89 C .79 .69 .95 .58 1.22 .58 C 1.53 .58 1.66 .75 1.73 .98 R 1.93 .06 .1 (n L .08 .06 ) (l L .71 .06 ) J .71 .06 1.93 .06 / a cup over a long bar, joined at the right by a slanting stroke
10AC2 / G M .69 .89 C .81 .69 .96 .58 1.23 .58 C 1.55 .58 1.68 .75 1.74 .98 R 1.94 .06 .1 (n L .09 .06 ) (l L .73 .06 ) D .99 1.18 1.15 D 1.36 1.18 1.15 J .73 .06 1.94 .06 / a cup over a long bar, joined at the right by a slanting stroke, with two dots above
10AC3 / G M .29 1.40 L .12 1.40 L .69 -.15 C .77 -.39 .71 -.53 .58 -.62 (n M .08 .06 L .61 .06 ) J .61 .06 .61 .06 / a long slanting stroke that goes below the line, with a bar on the line
10AC4 / G M .29 1.39 L .12 1.39 L .71 -.17 C .79 -.41 .66 -.70 .44 -.70 C .29 -.70 .21 -.62 .21 -.50 C .21 -.32 .37 -.24 .71 -.24 (n M .08 .06 L .61 .06 ) J .61 .06 .61 .06 / a long slanting stroke that ends in a ring below the line, with a bar on the line
10AC5 / G N M .42 .21 C .58 .35 .45 .45 .08 .44 C .08 .21 .29 -.01 .53 -.17 J .32 .06 .37 .06 / a small flag on a slanting stroke
10AC6 / G M .05 .98 C .23 .96 .30 .89 .47 .89 L 1.66 .89 M 1.66 1.00 C 1.62 .57 1.77 .43 1.75 -.03 M 1.66 .89 C 1.12 .42 .75 .06 .35 .06 C .20 .06 .12 .06 .06 .20 / a bar joined at the right to a bent stroke, with a long curve below it that swings to the left
10AC7 / G N M .23 .06 C .05 .18 .08 .56 .29 .56 C .49 .56 .64 .22 .71 -.09 J .64 .06 .64 .06 / like a comma turned over: a small hook on a slanting stroke
10AC8 / G M .19 .02 C .05 .17 .07 .58 .25 .58 C .44 .58 .60 .28 .70 -.10 D .25 1.16 1.15 D .40 -.37 1.15 / a small hook on a slanting stroke, with a dot above and a dot below
10AC9 / G N M .42 .70 C .37 .82 .08 .84 .08 .62 C .08 .25 .56 .06 .65 -.37 J .48 .06 .48 .06 / a wave that hangs from a small hook and goes below the line
10ACA / G N M .53 .70 C .48 .81 .19 .84 .19 .62 C .19 .25 .66 .02 .75 -.37 D .12 1.18 1.15 D .49 1.18 1.15 J .58 .06 .58 .06 / a wave that hangs from a small hook and goes below the line, with two dots above
10ACB / G M .64 1.39 L .45 1.40 C .55 1.04 .84 .43 .84 .26 C .84 .10 .68 .06 .47 .06 C .23 .06 .10 .15 .10 .37 C .10 .53 .15 .63 .28 .73 / a tall stroke that swings round into an open bowl at the left
10ACC / G M .64 1.39 L .45 1.40 C .55 1.04 .84 .43 .84 .26 C .84 .10 .68 .06 .47 .06 C .23 .06 .10 .15 .10 .37 C .10 .53 .15 .63 .28 .73 D .28 1.79 1.15 D .65 1.79 1.15 / a tall stroke that swings round into an open bowl at the left, with two dots above
10ACD / G M .20 .97 L 1.20 .06 C 1.16 .38 1.03 .63 1.07 1.00 M .48 .66 C .48 .23 .37 .06 .24 .06 (n C .16 .06 .11 .06 .07 .16 ) J .24 .06 1.20 .06 / like Latin N with a curved leg at the left
10ACE / G N M .19 .67 C .42 .67 .56 .76 .56 .93 C .56 1.07 .48 1.14 .37 1.14 C .16 1.14 .09 .93 .09 .70 C .09 .22 .32 -.21 .61 -.21 C .74 -.21 .79 -.11 .79 -.00 C .79 .13 .71 .20 .61 .20 C .45 .20 .32 .10 .25 .02 J .77 .06 .77 .06 / a tall curve with a ring at its top and a second ring at its foot
10ACF / G N M .11 .30 C .16 .53 .19 .71 .40 .71 C .61 .71 .77 .47 .77 .28 C .77 .10 .69 .06 .53 .06 L .08 .06 J .61 .06 .61 .06 / like Latin D without its stem: a hook over a short bar
10AD0 / G N M 1.60-1 .19 C 1.48 .19 1.43 .27 1.43 .34 C 1.43 .46 1.51 .49 1.60 .49 C 1.77 .49 1.90 .17 2.02 -.23 R 2.05 -.31 .05 L .08 -.31 J 1.92 .06 1.92 .06 / a small hook that runs down to a long bar below the line
10AD1 / G N M 1.60-1 .19 C 1.48 .19 1.43 .27 1.43 .34 C 1.43 .46 1.51 .49 1.60 .49 C 1.77 .49 1.90 .17 2.02 -.23 R 2.05 -.31 .05 L .08 -.31 D 1.28 .87 1.15 J 1.92 .06 1.92 .06 / a small hook that runs down to a long bar below the line, with a dot above
10AD2 / G N M 1.60-1 .19 C 1.48 .19 1.43 .27 1.43 .34 C 1.43 .46 1.51 .48 1.60 .48 C 1.77 .48 1.90 .17 2.02 -.23 R 2.05 -.31 .05 L .08 -.31 D 1.18 .88 1.15 D 1.56 .88 1.15 J 1.92 .06 1.92 .06 / a small hook that runs down to a long bar below the line, with two dots above
10AD3 / G M 1.48 .06 C 1.24 .36 1.16 1.15 .69 1.15 C .48 1.15 .40 .98 .40 .81 C .40 .40 .77 .16 1.19 .06 M 1.48 .06 (n L .08 .06 ) (l L .45 .06 ) J .45 .06 1.48 .06 / a tall slanting loop on a bar
10AD4 / G M 1.36 1.12 L 1.16 1.13 R 1.53 .06 .1 (n L .08 .06 ) (l L 1.06 .06 ) J 1.06 .06 1.53 .06 / a slanting stroke with a long bar to the left at its foot
10AD5 / G M .89 1.12 L .71 1.13 L 1.07 .06 M 1.35 1.12 L 1.18 1.13 R 1.52 .06 .1 (n L .08 .06 ) (l L .58 .06 ) J .58 .06 1.52 .06 / two slanting strokes on a long bar
10AD6 / G (n M .23 .83 C .09 .72 .09 .58 .09 .44 C .09 .15 .23 .06 .49 .06 ) (l M .61 .06 ) C .79 .06 .90 .23 .90 .47 C .90 .64 .86 .75 .81 .88 C .98 .65 1.11 .58 1.35 .58 C 1.61 .58 1.77 .69 1.89 .86 M 1.81 .69 C 1.90 .55 1.92 .47 1.92 .38 C 1.92 .15 1.77 .06 1.51 .06 C 1.22 .06 1.00 .21 .90 .55 J .61 .06 1.61 .06 / an open bowl joined to a closed bowl under a sagging bar; joined at the left, the first bowl is a short foot
10AD7 / G M .40 .55 C .33 .63 .09 .69 .09 .47 C .09 .18 .44 .06 .44 -.18 C .44 -.32 .35 -.32 .23 -.30 J .25 .06 .38 .06 / a wave that hangs from a small hook and goes a little below the line
10AD8 / G M 1.85 .06 C 1.75 .34 1.57 .69 1.30 .69 C 1.15 .69 1.07 .58 1.07 .45 C 1.07 .23 1.32 .10 1.70 .06 M 2.40 .06 C 2.30 .31 2.17 .55 1.98 .55 C 1.85 .55 1.75 .47 1.69 .37 M 2.40 .06 (n L .06 .06 ) (l L 1.00 .06 ) J 1.00 .06 2.40 .06 / two slanting loops side by side on a long bar
10AD9 / G M 1.12 .77 C 1.02 .85 .85 .85 .85 .74 C .85 .53 1.25 .34 1.68 .06 (i L 1.86 -.02 ) M 1.68 .06 (n L .06 .06 ) (l L .81 .06 ) J .81 .06 1.68 .06 / a slanting stroke with a hook at its top, that comes down to the right on a long bar
10ADA / G M 1.12 .77 C 1.02 .85 .85 .85 .85 .74 C .85 .53 1.25 .34 1.68 .06 (i L 1.86 -.02 ) M 1.68 .06 (n L .06 .06 ) (l L .81 .06 ) D .63-.8 1.17 1.15 D 1.02+.8 1.17 1.15 J .81 .06 1.68 .06 / a slanting stroke with a hook at its top, that comes down to the right on a long bar, with two dots above
10ADB / G M 1.76 .06 C 1.65 .37 1.50 .69 1.26 .69 C 1.12 .69 1.06 .59 1.06 .47 C 1.06 .23 1.32 .10 1.57 .06 M 1.76 .06 (n L .06 .06 ) (l L .97 .06 ) J .97 .06 1.76 .06 / a slanting loop on a long bar
10ADC / G M 1.76 .06 C 1.65 .37 1.50 .69 1.26 .69 C 1.12 .69 1.06 .59 1.06 .47 C 1.06 .23 1.32 .10 1.57 .06 M 1.76 .06 (n L .06 .06 ) (l L .97 .06 ) D 1.16 1.05 1.15 J .97 .06 1.76 .06 / a slanting loop on a long bar, with a dot above
10ADD / G N M .21 .06 C .07 .02 .03 -.43 .53 -.43 C .80 -.43 .95 -.26 .95 .02 C .95 .34 .85 .63 .33 .90 C .55 .63 .88 .53 1.40 .53 M 1.43 .97 C 1.38 .63 1.43 .42 1.51 .30 (i C 1.60 .20 1.68 .15 1.71 -.02 ) (r C 1.59 .15 1.65 .06 1.75 .06 ) J 1.73 .06 1.73 .06 / a sagging bar with a bent stroke at its right, and a big hook below the line at its left
10ADE / G (n M .23 .82 C .10 .71 .09 .55 .09 .42 C .09 .15 .23 .06 .53 .06 ) (l M .75 .06 ) C .85 .06 .97 .15 .97 .42 C .97 .58 .93 .74 .82 .88 C 1.00 .63 1.25 .61 1.52 .61 C 1.82 .61 2.00 .71 2.15 .88 M 2.11 .77 R 2.34 .06 .08 L 1.27 .06 J .75 .06 2.34 .06 / an open bowl joined to a sagging bar that runs down at the right to a bar on the line; joined at the left, the bowl is a short foot
10ADF / G (n M .23 .82 C .10 .71 .09 .55 .09 .42 C .09 .15 .23 .06 .53 .06 ) (l M .75 .06 ) C .85 .06 .97 .15 .97 .42 C .97 .58 .93 .74 .82 .88 C 1.00 .63 1.25 .61 1.52 .61 C 1.82 .61 2.00 .71 2.15 .88 M 2.11 .77 R 2.34 .06 .08 L 1.27 .06 D 1.46 1.14 1.15 J .75 .06 2.34 .06 / an open bowl joined to a sagging bar that runs down at the right to a bar on the line, with a dot above
10AE0 / G (n M .23 .82 C .10 .71 .09 .55 .09 .42 C .09 .15 .23 .06 .53 .06 ) (l M .75 .06 ) C .85 .06 .97 .15 .97 .42 C .97 .58 .93 .74 .82 .88 C 1.00 .63 1.25 .61 1.52 .61 C 1.82 .61 2.00 .71 2.15 .88 M 2.11 .77 R 2.34 .06 .08 L 1.27 .06 D 1.31 1.14 1.15 D 1.70 1.14 1.15 J .75 .06 2.34 .06 / an open bowl joined to a sagging bar that runs down at the right to a bar on the line, with two dots above
10AE1 / G N M .41 .23 C .57 .37 .45 .46 .09 .43 C .09 .20 .28 -.01 .53 -.17 D .20 .86 1.15 J .33 .06 .38 .06 / a small flag on a slanting stroke, with a dot above
10AE2 / G M .33 .96 C .17 .85 .10 .71 .10 .47 C .10 .18 .25 .06 .50 .06 C .78 .06 .93 .20 .93 .42 C .93 .58 .90 .66 .90 .80 C .95 .37 1.12 .06 1.45 .06 C 1.73 .06 1.86 .23 1.86 .47 C 1.86 .74 1.75 .90 1.52 .90 / two open bowls side by side, like Latin w
10AE3 / G M .33 .96 C .17 .85 .10 .71 .10 .47 C .10 .18 .25 .06 .50 .06 C .78 .06 .93 .20 .93 .42 C .93 .58 .90 .66 .90 .80 C .95 .37 1.12 .06 1.45 .06 C 1.73 .06 1.86 .23 1.86 .47 C 1.86 .74 1.75 .90 1.52 .90 D .72 1.17 1.15 D 1.11 1.17 1.15 / two open bowls side by side, like Latin w, with two dots above
10AE4 / G N M .26 1.13 L .07 1.14 L .47 .06 L .30 .06 M .45 .26 C .55 .45 .65 .54 .75 .54 C .90 .54 .90 .26 1.00 .12 C 1.05 .06 1.12 .06 1.24 .06 J 1.15 .06 1.15 .06 / like Latin h that leans to the left
10AEB / G (n M .12 .89 C .15 .37 .20 -.15 .15 -.62 ) (l M .07 .45 C -.11 .49 -.09 .69 .06 .69 C .19 .69 .25 .53 .25 .34 C .25 .15 .14 .06 -.01 .06 ) J .00 .06 .12 .06 / the number one: a long stroke that goes below the line; joined at the left, a small hook on the line
10AEC / G M .85 .74 C .75 .82 .60 .82 .60 .74 C .60 .53 1.05 .31 1.40 .06 (i L 1.59 -.01 ) M 1.40 .06 (n L .07 .06 ) (l L .55 .06 ) J .55 .06 1.40 .06 / the number five: a slanting stroke with a hook at its top, on a bar
10AED / G (n M .05 .69 C .15 .66 .17 .57 .33 .57 ) (l M .25 .57 ) L 1.05 .57 M 1.07 .69 (i C 1.02 .37 1.16 .20 1.16 -.07 ) (r C 1.02 .53 .97 .37 .97 .30 C .97 .12 1.05 .06 1.18 .06 ) M .41 .57 (n C .42 .10 .50 -.15 .49 -.62 ) (l C .41 .30 .50 .17 .50 -.07 ) J .25 .57 1.18 .06 / the number ten: a gate whose left leg goes below the line; joined at the left, both legs are short
10AEE / G M 1.56 .06 C 1.45 .37 1.30 .69 1.05 .69 C .93 .69 .85 .59 .85 .47 C .85 .23 1.12 .10 1.38 .06 M 1.56 .06 (n L .07 .06 ) (l L .78 .06 ) J .78 .06 1.56 .06 / the number twenty: a slanting loop on a bar
10AEF / G N M .05 .80 C .23 .39 .28 -.03 .28 -.58 M .09 .73 C .28 .53 .44 .54 .60 .54 C .80 .54 .93 .63 1.06 .80 M .96 .63 C 1.07 .45 1.07 .39 1.07 .34 C 1.07 .12 .95 .06 .78 .06 C .53 .06 .33 .23 .21 .47 J .88 .06 .88 .06 / the number one hundred: a closed bowl under a sagging bar, on a long leg that goes below the line
10AF0 / G D .94 .62 1.15 M .94 1.61 L .94 1.12 M .80 .94 C .88 1.09 1.00 1.09 1.07 .94 M .94 -.34 L .94 .12 M .80 .30 C .88 .15 1.00 .15 1.07 .30 M .01 .62 L .47 .62 M .64 .77 C .50 .69 .50 .55 .64 .47 M 1.86 .62 L 1.40 .62 M 1.24 .77 C 1.38 .69 1.38 .55 1.24 .47 / a star: a dot with four arms, each ending in a small bracket round the dot
10AF1 / G W .5 D .76 .54 1.2-2 M .60 .90 C .50 1.36 1.02 1.36 .93 .90 M .60 .18 C .50 -.26 1.02 -.26 .93 .18 M .42 .71 C .00 .82 .00 .26 .42 .37 M 1.10 .71 C 1.52 .82 1.52 .26 1.10 .37 / a flower: a dot with four petals like horseshoes
10AF2 / G O .45 .47 .43 .45 O 1.35 .47 .43 .45 D .45 .47 .9 D 1.35 .47 .9 / two rings that touch, each with a dot inside
10AF3 / G O .50 .49 .41 .45 D .50 .49 1.15 / a ring with a dot inside
10AF4 / G D .17 .53 1.2 / a dot at middle height
10AF5 / G D .16 .77 1.2 D .16 .12 1.2 / two dots, one over the other
10AF6 / G M .69 .77 C .38 .97 .10 .77 .10 .45 C .10 .20 .23 .06 .45 .06 C .55 .06 .62 .06 .69 .15 / like Latin C, used to fill the end of a line
""")
MARKS_ = {
    0x10AE5: ("top", "D -.17 .1 D .17 .1", "the sign of a shortened word: two dots above"),
    0x10AE6: ("bot", "D -.17 -.1 D .17 -.1", "the sign of a shortened word: two dots below"),
}
ABOUT = "Manichaean is written from right to left. Neighbouring letters join along the line, and some letters change a little when they do. Some letters never join to the left. Dots above make further letters."
alphabet(globals(), FORMS, words=NOTES, bold=0.66, high=0.72, depth=0.35, marks=MARKS_)
LEANING = 140                                              # see varstroke.py
METRICS = (1010, -480)
_l = [chr(u) for u in FORMS]
_words = " ".join("".join(_l[(i * a + b) % len(_l)] for a, b in ((1, 0), (7, 3), (5, 1), (3, 2))[:2 + i % 3]) for i in range(len(_l)))
_m = [chr(u) for u in MARKS_]; _c = [c for c in _l if c.isalpha()]; _words += " " + " ".join("".join(l + _m[(i * 3 + j) % len(_m)] for j, l in enumerate(_c[i:i + 3])) for i in range(0, 36, 3))
QA = dict(
    code="Mani", ocr=None, letters=[c for c in _l if c not in ""], words=_words, ref="𐫀", marks=_m, joined=False,
    trusted=["npm/noto-sans-manichaean"], pointed=_words, room=(-800, 1430))
ACCEPTED = {"a sharp corner in bold, drawn like the corners of Arbux Sans's Z, N and M": "𐫫", "where two strokes meet": "𐫉𐫊𐫎𐫘𐫝𐫯𐫇𐫞𐫟𐫠𐫫𐫭"}      # looked at zoomed in (qa_zoom.py)
