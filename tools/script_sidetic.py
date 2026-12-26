"""Arbux Sidetic: original drawings for Sidetic, the language of the town of Side on the south coast of Turkey. A preview until specialists approve it.

Straight strokes with cut corners. Drawn with tools/alphabet.py. What every character must look like: docs/scripts/sidetic.txt.
"""
from alphabet import alphabet, table

SCRIPT = dict(tag="sidt", lang="xsd-Sidt", rtl=True)
GALLERY = ("Middle East", "Sidetic, in the south of ancient Turkey", None)
FORMS, NOTES = table("""
10940 / G M .37 .98 L .06 .68 L .32 .37 L .05 .04 / like Latin S with straight strokes
10941 / G M .30 .98 L .06 .75 L .71 .04 M .71 .73 L .05 .04 / like Latin X whose left arm turns up to the right
10942 / G M .06 1.00 L .06 .59 L .35 .31 M .69 1.00 L .69 .59 L .12 .04 / like Latin Y with upright arms, whose right side runs down to the left
10943 / G M .45 .98 L .06 .55 M .25 .68 L .44 .50 L .04 .04 M .06 .55 L .25 .32 / a small diamond on a leaning stroke that passes it above and below
10944 / G M .06 1.00 L .06 .73 L .38 .44 L .69 .73 L .69 1.00 M .38 .44 L .38 .00 / like Latin Y with upright ends on its arms
10945 / G M .05 .98 L .32 .68 L .06 .37 L .35 .04 / like Latin S turned round, with straight strokes
10946 / G M .03 .96 L .44 .50 L .03 .04 M 1.09 .96 L .68 .50 L 1.09 .04 / two angles that point at each other
10947 / G M .00 .68 L .68 .68 L .68 .00 M .31 1.00 L .31 .00 / a stem crossed by a bar that turns down at its right end
10948 / G M .06 1.00 L .06 .68 L .25 .50 L .75 .50 L .94 .68 L .94 1.00 M .50 1.00 L .50 .00 / a wide cup with cut corners and a stem through its middle, like the Greek capital psi
10949 / G M .48 .97 L .08 .50 L .48 .03 / an angle that points left
1094A / G M .00 .94 L .68 .94 L .68 .00 / like the digit 7 with an upright stem
1094B / G M .02 .97 L .18 .83 L .18 .65 L .06 .48 L .06 .22 L .23 .06 L .68 .06 L .68 1.00 / a cup with a flat foot, whose left side has a small step at its top
1094C / G M .25 .94 L .51 .94 L .69 .76 L .69 .24 L .51 .06 L .25 .06 L .06 .24 L .06 .76 L .25 .94 / a ring with cut corners
1094D / G M .06 1.00 L .06 .00 / a plain stem
1094E / G M .06 1.00 L .06 .00 M .06 .75 L .68 .22 M .68 1.00 L .68 .00 / like Latin N whose slanting stroke starts below the top and ends above the foot
1094F / G M .03 .97 L .44 .50 L .03 .03 M .25 .72 L .05 .50 L .25 .28 / an angle that points right with a small diamond in its corner
10950 / G W .7 M .06 1.00 L .06 .00 M .62 .97 L .31 .67 L .56 .36 L .28 .03 / a stem beside a letter like Latin S with straight strokes
10951 / G M .38 .00 L .38 .92 M .03 .65 L .38 .95 L .72 .65 / an arrow that points up
10952 / G M .06 1.00 L .06 .00 M .06 .22 L .68 .75 M .68 1.00 L .68 .00 / like Latin N turned round, whose slanting stroke starts above the foot and ends below the top
10953 / G M .06 1.00 L .06 .79 L .69 .21 L .69 .00 M .69 1.00 L .69 .79 L .06 .21 L .06 .00 / like Latin X with upright ends
10954 / G M .06 .00 L .06 .65 L .38 .95 L .69 .65 L .69 .00 / a gate with a pointed roof
10955 / G M .35 .97 L .06 .68 L .32 .37 L .04 .03 M .04 .97 L .20 .82 / like Latin S with straight strokes and one more short stroke at the upper left
10956 / G M .06 .00 L .06 .94 L .52 .94 L .69 .78 L .69 .67 L .52 .50 L .06 .50 / like Latin P with cut corners
10957 / G M .03 .97 L .44 .50 L .03 .03 / an angle that points right
10958 / G M .00 .94 L .32 .94 L .06 .67 L .32 .36 L .04 .03 / like Latin S with straight strokes and a bar at its top
10959 / G M .06 1.00 L .06 .58 L .34 .32 M .69 1.00 L .69 .58 L .12 .03 M .18 .47 L .08 .36 L -.03 .36 / like Latin Y with upright arms, whose right side runs down to the left, with a small hook at its left arm
""")
ABOUT = "Sidetic letters are straight strokes with cut corners, as tall as capitals, written from right to left. Unicode numbers the letters because the sound of some is not certain."
alphabet(globals(), FORMS, words=NOTES, bold=0.85, depth=0.35, pairs=lambda a, b: False)
METRICS = (1010, -410)
_l = [chr(u) for u in FORMS]
_words = " ".join("".join(_l[(i * a + b) % len(_l)] for a, b in ((1, 0), (7, 3), (5, 1), (3, 2))[:2 + i % 3]) for i in range(len(_l)))
QA = dict(
    code="Sidt", ocr=None, letters=[c for c in _l if c not in ""], words=_words, ref="𐥉",
    trusted=["npm/lentariso"], pointed=_words, room=(-560, 1330))
ACCEPTED = {"a sharp corner in bold, drawn like the corners of Arbux Sans's Z, N and M": "𐥘𐥙"}      # looked at zoomed in (qa_zoom.py)
