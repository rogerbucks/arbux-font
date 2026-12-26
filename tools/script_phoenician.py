"""Arbux Phoenician: original drawings for Phoenician, Punic and other old languages of the Levant and the Mediterranean. A preview until specialists approve it.

Leaning strokes, sharp corners and rings. Drawn with tools/alphabet.py. What every character must look like: docs/scripts/phoenician.txt.
"""
from alphabet import alphabet, table

SCRIPT = dict(tag="phnx", lang="phn-Phnx", rtl=True)
GALLERY = ("Middle East", "Phoenician and Punic", "𐤐𐤍𐤉𐤌")
FORMS, NOTES = table("""
10900 / G M .34 .99 C .45 .69 .57 .35 .64 .00 M .81 .89 C .50 .72 .22 .59 .08 .44 C .03 .38 .06 .34 .14 .34 L 1.01 .37 / a slanting stem crossed by a sharp angle that points left
10901 / G M .51 .56 L .08 .55 L .45 .95 C .51 .81 .55 .58 .61 .41 C .63 .25 .43 .12 .19 .04 / a triangle at the upper left on a stem that bends to the left at its foot, like the digit 9
10902 / G M .03 .59 L .45 .95 C .54 .65 .58 .35 .58 .01 / a hook like the digit 7, with a point at its top
10903 / G M .54 .48 C .35 .45 .19 .44 .06 .45 C .12 .64 .23 .82 .34 .95 C .48 .72 .62 .42 .72 .16 / a triangle whose right side runs on below
10904 / G M .03 .67 L .46 .95 C .58 .69 .71 .31 .78 .00 M .14 .41 L .54 .65 M .24 .12 L .65 .38 / like Latin E turned round, leaning, with three slanting bars
10905 / G M .09 .97 C .00 .79 .08 .68 .26 .68 C .43 .68 .52 .79 .62 .98 M .49 .73 C .48 .42 .54 .18 .68 .04 / like Latin Y with a cup at its left arm
10906 / G M .00 .86 L .36 .95 C .33 .65 .32 .35 .35 .05 L .71 .14 / like Latin Z with an upright middle
10907 / G M .06 .96 C .09 .65 .10 .35 .11 .11 L .64 .23 M .12 .77 L .59 .89 C .62 .62 .64 .31 .63 .00 M .14 .45 L .62 .56 / a ladder with two rooms between leaning sides; the left side rises at the top and the right side goes down
10908 / G W .55 O .46 .50 .40 .45 M .45 .76-.6 L .46 .25+.6 M .20+.6 .49 L .72-.6 .54 / a tall ring with a small cross inside
10909 / G M .00 .85 L .47 .95 L .23 .20 L .68 .30 M .01 .52 L .31 .58 / like Latin Z with a short bar at the left of its middle
1090A / G M .05 .96 L .48 .62 M .67 .99 C .56 .69 .43 .35 .35 .00 M .01 .35 L .45 .55 / a leaning stem that two strokes reach from the left, like Latin K turned round
1090B / G M .45 .93 C .27 .62 .12 .31 .06 .05 C .23 .05 .42 .08 .59 .13 / like Latin L with a leaning stem
1090C / G M .05 .98 L .21 .69 L .39 .88 L .55 .72 C .66 .79 .75 .92 .85 .93 C .94 .73 .60 .24 .31 -.03 / a zigzag at the top, like a small letter w, whose right side runs down to the left in a long curve
1090D / G M .05 .98 L .19 .65 C .31 .70 .40 .84 .52 .85 C .57 .65 .37 .27 .18 .02 / a hook at the left of a long stroke that curves down to the left
1090E / G M .00 .90 L .62 .95 M .02 .65 L .65 .72 M .06 .41 L .68 .47 M .30 .92 C .36 .62 .40 .31 .39 .00 / a stem crossed by three bars, the first at its top
1090F / G O .40 .67 .34 .28 / a wide ring above the line
10910 / G M .06 .75 C .09 .88 .18 .95 .31 .95 C .45 .95 .53 .87 .53 .70 C .53 .48 .40 .24 .30 .00 / a hook like the top of the digit 2, on a stroke that curves down to the left
10911 / G M .06 1.01 C .15 .65 .32 .31 .52 .04 M .20 .70 C .32 .82 .42 .90 .51 .92 C .57 .84 .58 .68 .68 .68 C .77 .68 .83 .77 .88 .90 / a leaning stem with a wave that starts at its middle and goes up to the right
10912 / G O .38 .68 .33 .27 M .42 .95 C .35 .65 .34 .31 .35 .00 / a wide ring with a stem through it that goes down to the line
10913 / G M .45 .56 L .06 .56 C .12 .72 .25 .85 .39 .95 C .45 .58 .57 .19 .72 -.13 / a small triangle at the upper left of a long leaning stem
10914 / G M .05 .98 C .11 .73 .17 .51 .25 .51 C .32 .51 .40 .81 .50 .95 C .55 .69 .60 .36 .67 .36 C .74 .36 .82 .65 .86 .87 / like Latin W, leaning
10915 / G M .47 .95 C .35 .65 .28 .35 .27 .05 M .00 .52 C .23 .55 .50 .58 .75 .58 / a leaning stem crossed by a bar
10916 / G M .21 1.00 C .19 .65 .12 .31 .06 -.01 / a leaning stroke, the number one
10917 / G M .00 .54 L .68 .55 C .83 .55 .80 .41 .71 .31 / a level bar whose right end hooks down, the number ten
10918 / G M .00 .93 L .36 .95 L .13 .58 L .52 .65 C .48 .45 .34 .28 .20 .16 / like the digit 3 with a sharp corner at its top, the number twenty
10919 / G M .05 .45 L .38 .95 C .54 .65 .68 .35 .77 .05 M .71 .96 L .55 .70 / a sharp roof whose right side is long and has a small arm that points up, the number one hundred
1091A / G M .21 1.00 C .19 .65 .12 .31 .06 -.01 M .49 1.00 C .48 .65 .40 .31 .35 -.01 / two leaning strokes, the number two
1091B / G M .21 1.00 C .19 .65 .12 .31 .06 -.01 M .48 1.00 C .46 .65 .38 .31 .32 -.01 M .75 1.00 C .73 .65 .65 .31 .59 -.01 / three leaning strokes, the number three
1091F / G D .10 .53 1.35 / a dot in the middle of the height, between words
""")
ABOUT = "Phoenician letters are leaning strokes with sharp corners and rings, about as tall as capitals, written from right to left. They are the parents of the Greek, Hebrew and Arabic letters. The last seven signs are numbers and a dot between words."
alphabet(globals(), FORMS, words=NOTES, bold=0.85, depth=0.35, pairs=lambda a, b: False)
METRICS = (1010, -410)
_l = [chr(u) for u in FORMS]
_words = " ".join("".join(_l[(i * a + b) % len(_l)] for a, b in ((1, 0), (7, 3), (5, 1), (3, 2))[:2 + i % 3]) for i in range(len(_l)))
QA = dict(
    code="Phnx", ocr=None, letters=[c for c in _l if c not in ""], words=_words, ref="𐤃",
    trusted=["npm/noto-sans-phoenician"], pointed=_words, room=(-560, 1330))
ACCEPTED = {"a sharp corner in bold, drawn like the corners of Arbux Sans's Z, N and M": "𐤁𐤋𐤓"}      # looked at zoomed in (qa_zoom.py)
