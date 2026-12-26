"""Arbux Lycian: original drawings for Lycian, a language of the south coast of Turkey. A preview until specialists approve it.

Straight strokes and plain Greek-like shapes. Drawn with tools/alphabet.py. What every character must look like: docs/scripts/lycian.txt.
"""
from alphabet import alphabet, table

SCRIPT = dict(tag="lyci", lang="xlc-Lyci")
GALLERY = ("Middle East", "Lycian, in the south of ancient Turkey", "𐊗𐊕𐊐𐊎𐊆𐊍𐊆")
FORMS, NOTES = table("""
10280 / G M .06 .00 L .06 .94 L .62 .44 L .06 .44 / a stem with a triangle at its upper right, like Latin P with straight sides
10281 / G M .45 .00 L .45 .90 M .05 .56 L .45 .95 L .86 .56 / an arrow that points up
10282 / G M .06 .52 L .38 .52 C .55 .52 .63 .42 .63 .29 C .63 .15 .52 .06 .35 .06 L .06 .06 L .06 .94 L .34 .94 C .51 .94 .60 .87 .60 .75 C .60 .61 .49 .53 .34 .52 / like Latin B
10283 / G M .06 .00 L .06 .95 L .28 .61 L .44 .92 L .59 .61 L .80 .98 / a tall stem whose top runs into a zigzag, like a small w at its right
10284 / G M .06 1.00 L .06 .00 M .06 .51 L .54 .98 / a stem with one arm that rises to the right
10285 / G M .06 .06 L .39 .95 L .73 .06 L .06 .06 / a triangle
10286 / G M .56 .95 L .06 .95 L .06 .06 L .56 .06 M .06 .52 L .53 .52 / like Latin E
10287 / G M .06 .00 L .06 .95 L .55 .95 M .06 .48 L .53 .48 / like Latin F
10288 / G M .00 .95 L .62 .95 M .31 .95 L .31 .05 M .00 .05 L .62 .05 / like Latin I with a bar at the top and at the foot
10289 / G M .02 .96 C .26 .90 .39 .72 .39 .50 C .39 .28 .26 .10 .02 .04 M .77 .96 C .52 .90 .39 .72 .39 .50 C .39 .28 .52 .10 .77 .04 / two bows that meet back to back, like Latin X with round strokes
1028A / G M .06 1.00 L .06 .00 / a plain stem
1028B / G M .06 1.00 L .06 .00 M .52 .87 L .09 .52 L .52 .15 / like Latin K
1028C / G M .42 1.00 L .42 .00 M .05 .87 L .79 .13 M .79 .87 L .05 .13 / a stem with a cross like Latin X over it
1028D / G M .06 .00 L .42 .95 L .78 .00 / like Latin V turned over
1028E / G M .06 .26 L .26 .94 L .57 .32 L .87 .94 L 1.07 .26 / like Latin M with spread legs, raised above the line
1028F / G M .06 .26 L .06 .94 L .69 .32 L .69 1.00 / like Latin N, raised above the line
10290 / G M .08 1.00 L .74 .00 M .72 1.00 L .06 .00 / like Latin X
10291 / G M .00 .95 L .75 .95 M .00 .51 L .75 .51 M .00 .05 L .75 .05 M .38 .95 L .38 .05 / a stem crossed by three bars, at the top, the middle and the foot
10292 / G O .46 .50 .40 .45 / like Latin O
10293 / G M .06 .00 L .06 .95 C .43 .98 .60 .75 .60 .42 / a stem with a bow that bends over to the right and stops halfway down
10294 / G M .44 .95 L .82 .51 L .44 .06 L .06 .51 L .44 .95 / a diamond
10295 / G M .06 .00 L .06 .94 L .28 .94 C .48 .94 .58 .85 .58 .70 C .58 .53 .46 .45 .28 .45 L .06 .45 / like Latin P
10296 / G M .41 .97 C .15 .85 .07 .76 .07 .67 C .07 .52 .35 .48 .35 .33 C .35 .22 .25 .12 .03 .03 / like Latin S
10297 / G M .00 .95 L .75 .95 M .38 .95 L .38 .00 / like Latin T
10298 / G W .8 M .03 .97 L .28 .68 L .50 .95 L .73 .68 L .97 .97 M .50 .67-2.5 L .50 .00 / a zigzag like Latin W standing on a stem
10299 / G W .7 M .05 1.00 L .43 .06 L .80 1.00 M .31 1.00 L .55 .36 M .52 1.00 L .65 .62 / like Latin V with two short strokes inside that lean the same way as its left side
1029A / G W .7 M .03 .97 L .28 .68 L .66 .98 M .38 .98 L .77 .68 L 1.01 .97 M .52 .67-3 L .52 .00 / two small angles that cross, over a stem
1029B / G M .38 1.00 L .38 .00 M .00 .51 L .75 .51 / a cross like a plus sign
1029C / G M .05 1.00 L .42 .06 L .79 1.00 M .42 1.00 L .42 .12 / like Latin V with an upright stroke in its middle
""")
ABOUT = "Lycian letters look like early Greek capitals, are as tall as capitals and are written from left to right. Two letters stand a little above the line."
alphabet(globals(), FORMS, words=NOTES, bold=0.85, depth=0.35, pairs=lambda a, b: False)
METRICS = (1010, -410)
_l = [chr(u) for u in FORMS]
_words = " ".join("".join(_l[(i * a + b) % len(_l)] for a, b in ((1, 0), (7, 3), (5, 1), (3, 2))[:2 + i % 3]) for i in range(len(_l)))
QA = dict(
    code="Lyci", ocr=None, letters=[c for c in _l if c not in ""], words=_words, ref="𐊀",
    trusted=["npm/noto-sans-lycian"], pointed=_words, room=(-560, 1330))
ACCEPTED = {"a sharp corner in bold, drawn like the corners of Arbux Sans's Z, N and M": "𐊀𐊃𐊅𐊏"}      # looked at zoomed in (qa_zoom.py)
