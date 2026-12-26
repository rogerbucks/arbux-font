"""Arbux Old Sogdian: original drawings for Sogdian, in the script of its oldest letters and coins. A preview until specialists approve it.

Simple bent strokes and bows. Drawn with tools/alphabet.py. What every character must look like: docs/scripts/oldsogdian.txt.
"""
from alphabet import alphabet, table

SCRIPT = dict(tag="sogo", lang="sog-Sogo", name="Old Sogdian", rtl=True)
GALLERY = ("Central Asia", "Sogdian, in its oldest letters", None)
FORMS, NOTES = table("""
10F00 / G M .14 1.00 C .31 .57 .62 .23 1.01 .06 L .00 .06 M 1.02 .98 L .55 .49 / like Latin X without its lower left arm, on a bar
10F01 / G M .62 1.00 C .80 .57 1.11 .23 1.49 .06 L .00 .06 M 1.50 .98 L 1.04 .49 / like Latin X without its lower left arm, on a long bar
10F02 / G M .17 1.02 C .15 .77 .25 .59 .44 .59 L .84 .59 M .84 1.02 C .88 .50 .82 .06 .38 .06 L .00 .06 / a small cup whose right side runs down to a bar on the line
10F03 / G M .72 1.02 C .70 .77 .80 .59 .99 .59 L 1.39 .59 M 1.39 1.02 C 1.43 .50 1.40 .06 .94 .06 L .00 .06 / a small cup whose right side runs down to a long bar on the line
10F04 / G M .09 -.03 L .09 .93 L 1.09 .02 C .95 .37 .97 .88 1.29 .97 / like Latin N whose right stem bends
10F05 / G M .01 .88 C .19 .98 .53 .98 .54 .74 L .54 .46 M .05 .33 L 1.01 .58 M 1.01 1.02 L 1.01 -.03 / a small arch on a slanting bar that ends at a stem on the right
10F06 / G M .96 .58 L .50 .58 C .19 .58 .10 .37 .09 .06 L 1.45 .06 C 1.60 .06 1.60 .17 1.55 .31 L 1.32 1.00 / a low hoop at the left on a long bar that turns up at the right
10F07 / G M .05 .81 C .19 .97 .35 .96 .40 .96 C .62 .96 .78 .80 .78 .53 C .78 .23 .56 .06 .33 .06 L .12 .06 / a bow that opens to the left
10F08 / G M .19 1.02 L .19 .37 C .19 .17 .12 .06 -.01 .06 / like Latin J
10F09 / G M .25 1.05 C .38 .70 .40 .12 .00 .02 M .28 .97 L 1.21 .06 M 1.23 1.02 L 1.23 -.03 / like Latin N with a second bent leg at its upper left
10F0A / G M .49 1.00 L .12 .47 C .50 .50 .70 .47 .70 .26 C .70 .06 .53 -.06 .38 -.14 / a small zigzag like the digit 5
10F0B / G M .39 1.02 C .42 .66 .62 .45 1.00 .46 M 1.16 1.02 C 1.00 .23 .69 -.32 .19 -.32 L .00 -.32 / like Latin y
10F0C / G M .33 1.83 L .86 .30 C .91 .15 .88 .06 .72 .06 L .00 .06 / a tall slanting stroke that turns back to a bar on the line
10F0D / G M .10 1.02 C .20 .63 .44 .45 .62 .45 L 1.10 .45 C 1.07 .20 1.00 .10 .88 -.02 M .88 1.02 C .72 .50 .42 .17 -.01 .06 / like Latin X whose right side turns down in a hook
10F0E / G M .38 1.02 L .38 .37 C .38 .06 .23 -.13 .04 -.27 / a stem whose foot turns to the left below the line
10F0F / G M 1.23 1.02 L 1.23 .50 C 1.23 .18 1.07 .06 .80 .06 L .00 .06 / a stem that turns to a long bar at the left
10F10 / G M .10 1.05 L .10 -.44 / a plain stem that goes below the line
10F11 / G M .17 1.02 C .25 .63 .23 .26 .09 .02 L .65 .77 C .82 1.01 1.32 1.06 1.32 .53 C 1.32 .20 1.15 .06 .86 .06 / a stem and a slanting stroke that turns round into a bow at the right
10F12 / G M 1.88 .94 L .65 .94 L .81 .37 C .88 .12 .80 .06 .68 .06 L .00 .06 / like Latin Z turned round, with a long bar at the top
10F13 / G M .80 .97 L .03 .53 C .44 .53 .62 .45 .62 .26 C .62 .06 .45 -.08 .26 -.17 M .80 .97 C .88 .50 1.06 .02 1.52 .02 C 1.77 .02 1.90 .20 1.90 .41 C 1.90 .63 1.73 .74 1.56 .74 C 1.38 .74 1.27 .63 1.24 .49 / a small zigzag joined at the top to a bow that curls up at the right
10F14 / G M .96 .34 C .62 .31 .35 .39 .35 .66 C .35 .85 .47 .97 .65 .97 C .85 .97 .96 .80 .96 .50 C .96 .06 .53 -.22 -.01 -.20 / like the digit 9 with a long tail
10F15 / G M 1.09 .96 C .81 .85 .50 .85 .29 .97 L .47 .39 C .55 .18 .50 .06 .35 .06 L .00 .06 / like Latin Z turned round
10F16 / G M 1.93 .96 C 1.65 .85 1.35 .85 1.11 .97 L 1.31 .39 C 1.39 .18 1.34 .06 1.18 .06 L .00 .06 / like Latin Z turned round, on a long bar
10F17 / G M .88 .96 C .62 .85 .31 .85 .10 .93 L .10 -.44 / a long stem with a bar to the right at its top
10F18 / G M .12 1.02 C .17 .70 .38 .53 .70 .53 M .85 1.02 C .72 .37 .44 .06 .12 .06 L .00 .06 / like Latin y with a flat foot
10F19 / G M .26 .86 C .40 .50 .35 .12 -.01 .01 M .35 .58 C .62 .50 1.06 .61 1.35 .69 L 1.10 .06 C 1.38 .06 1.81 .26 2.17 .42 / a bent stem and a long zigzag that rises to the right
10F1A / G M .39 1.08 C .42 .50 .38 .06 .00 .02 M .41 .89 L .78 .89 C 1.02 .89 1.18 .77 1.18 .50 C 1.18 .20 .94 .06 .57 .06 / like Latin D with an open foot and a bent stem
10F1B / G M 1.35 1.08 C 1.43 .50 1.35 .06 .88 .06 L .00 .06 M 1.38 .89 L 1.75 .89 C 2.00 .89 2.12 .77 2.12 .50 C 2.12 .20 1.90 .06 1.52 .06 / like Latin D with an open foot, whose stem turns to a long bar at the left
10F1C / G M .10 1.10 L .10 -.44 M .10 .89 L .53 .89 C .78 .89 .90 .77 .90 .53 C .90 .23 .69 .06 .34 .06 / like Latin P with a wide bowl that is open below
10F1D / G M .54 1.02 L .54 .43 C .54 .12 .44 .06 .31 .06 C .19 .06 .06 .10 .01 .20 / the number one: a short stem with a hook to the left
10F1E / G M .54 1.02 L .54 .43 C .54 .12 .44 .06 .31 .06 C .19 .06 .06 .10 .01 .20 M 1.07 1.02 L 1.07 .43 C 1.07 .12 .97 .06 .85 .06 C .72 .06 .60 .10 .55 .20 / the number two: two short stems with hooks to the left
10F1F / G M .54 1.02 L .54 .43 C .54 .12 .44 .06 .31 .06 C .19 .06 .06 .10 .01 .20 M 1.07 1.02 L 1.07 .43 C 1.07 .12 .97 .06 .85 .06 C .72 .06 .60 .10 .55 .20 M 1.60 1.02 L 1.60 .43 C 1.60 .12 1.50 .06 1.38 .06 C 1.25 .06 1.12 .10 1.07 .20 / the number three: three short stems with hooks to the left
10F20 / G M .54 1.02 L .54 .43 C .54 .12 .44 .06 .31 .06 C .19 .06 .06 .10 .01 .20 M 1.07 1.02 L 1.07 .43 C 1.07 .12 .97 .06 .85 .06 C .72 .06 .60 .10 .55 .20 M 1.61 1.02 L 1.61 .43 C 1.61 .12 1.51 .06 1.39 .06 C 1.26 .06 1.14 .10 1.09 .20 M 2.14 1.02 L 2.14 .43 C 2.14 .12 2.04 .06 1.91 .06 C 1.79 .06 1.66 .10 1.61 .20 / the number four: four short stems with hooks to the left
10F21 / G M .54 1.02 L .54 .43 C .54 .12 .44 .06 .31 .06 C .19 .06 .06 .10 .01 .20 M 1.07 1.02 L 1.07 .43 C 1.07 .12 .97 .06 .85 .06 C .72 .06 .60 .10 .55 .20 M 1.60 1.02 L 1.60 .43 C 1.60 .12 1.50 .06 1.38 .06 C 1.25 .06 1.12 .10 1.07 .20 M 2.14 1.02 L 2.14 .43 C 2.14 .12 2.04 .06 1.91 .06 C 1.79 .06 1.66 .10 1.61 .20 M 2.67 1.02 L 2.67 .43 C 2.67 .12 2.58 .06 2.45 .06 C 2.33 .06 2.20 .10 2.15 .20 / the number five: five short stems with hooks to the left
10F22 / G M .19 1.00 C .50 .82 .80 .63 .80 .37 C .80 .12 .62 .06 .44 .06 L .00 .06 / the number ten: a bow that turns back to a bar on the line
10F23 / G M .11 1.36 C .56 1.22 .78 1.09 .78 .90 C .78 .71 .62 .66 .45 .66 L .04 .66 M .45 .66 C .72 .63 .80 .50 .80 .37 C .80 .12 .65 .06 .47 .06 L .00 .06 / the number twenty: two bows, one over the other, like the digit 3
10F24 / G W .5 M .12 1.64 C .57 1.52 .78 1.41 .78 1.25 C .78 1.09 .62 1.04 .50 1.04 L .07 1.04 M .50 1.04 C .72 1.01 .79 .90 .79 .80 C .79 .63 .68 .55 .50 .55 L .05 .55 M .50 .55 C .72 .53 .80 .42 .80 .28 C .80 .12 .68 .06 .50 .06 L .00 .06 / the number thirty: three bows, one over the other
10F25 / G M .23 -.37 C .00 -.09 .00 .54 .62 .54 C 1.12 .54 1.75 .06 2.12 .06 C 2.35 .06 2.41 .17 2.41 .43 L 2.40 1.02 M .94 .50 L .94 1.28 L 1.70 .53 C 1.57 .88 1.65 1.25 1.88 1.30 / the number one hundred: a long wave with a small letter like Latin N on it
10F26 / G M .09 -.42 L .65 .66 C .78 .90 .88 .97 .97 .97 C 1.12 .97 1.18 .77 1.18 .57 C 1.18 .26 1.00 .06 .72 .06 / the fraction one half: a long slanting stroke that turns round into a bow
10F27 / G M .00 .96 L .97 .96 C 1.06 .50 1.25 .02 1.65 .02 C 1.90 .02 2.05 .20 2.05 .41 C 2.05 .63 1.90 .74 1.73 .74 C 1.55 .74 1.45 .66 1.40 .50 M .65 .96 L .65 -.03 / two letters in one: a bar with a stem below it, joined to a bow that curls up at the right
""")
ABOUT = "Old Sogdian is written from right to left. The letters stand apart. Some letters have a second form with a long bar or tail for the end of a word."
alphabet(globals(), FORMS, words=NOTES, bold=0.78, high=0.88, depth=0.35, pairs=lambda a, b: False)
LEANING = 140                                              # see varstroke.py
METRICS = (1210, -410)
_l = [chr(u) for u in FORMS]
_words = " ".join("".join(_l[(i * a + b) % len(_l)] for a, b in ((1, 0), (7, 3), (5, 1), (3, 2))[:2 + i % 3]) for i in range(len(_l)))
QA = dict(
    code="Sogo", ocr=None, letters=[c for c in _l if c not in ""], words=_words, ref="𐼀",
    trusted=["npm/noto-sans-old-sogdian"], pointed=_words, room=(-700, 1530))
ACCEPTED = {"a sharp corner in bold, drawn like the corners of Arbux Sans's Z, N and M": "𐼓", "where two strokes meet": "𐼔"}      # looked at zoomed in (qa_zoom.py)
