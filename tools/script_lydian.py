"""Arbux Lydian: original drawings for Lydian, a language of the west of Turkey. A preview until specialists approve it.

Straight strokes and plain Greek-like shapes, turned to the left. Drawn with tools/alphabet.py. What every character must look like: docs/scripts/lydian.txt.
"""
from alphabet import alphabet, table

SCRIPT = dict(tag="lydi", lang="xld-Lydi", rtl=True)
GALLERY = ("Middle East", "Lydian, in the west of ancient Turkey", None)
FORMS, NOTES = table("""
10920 / G M .06 .00 L .45 .94 L .83 .00 M .15 .15 L .63 .45 / like Latin A whose bar rises to the right
10921 / G M .64 .52 L .31 .52 C .14 .52 .06 .42 .06 .29 C .06 .15 .17 .06 .34 .06 L .64 .06 L .64 .94 L .34 .94 C .17 .94 .09 .87 .09 .75 C .09 .61 .18 .53 .34 .52 / like Latin B turned round
10922 / G M .02 .90 C .42 1.04 .69 .84 .69 .50 C .69 .15 .42 -.02 .04 .08 / like Latin C turned round
10923 / G M .52 1.00 L .52 .00 M .52 .52 L .04 .03 / a stem with an arm that falls to the left
10924 / G M .57 1.00 L .57 .06 L .03 .36 M .57 .44 L .13 .69 / a stem with two arms at its left that slope down to it
10925 / G M .57 .00 L .57 .94 L .03 .64 M .57 .56 L .13 .30 / a stem with two arms at its left that fall away from it, like Latin F turned round
10926 / G M .06 1.00 L .06 .00 / a plain stem
10927 / G M .60 .05 L .60 .94 L .52 .94 C .22 .94 .06 .78 .06 .50 C .06 .22 .22 .05 .52 .05 L .60 .05 / like Latin D turned round
10928 / G M .48 1.00 L .48 .00 M .03 .87 L .45 .52 L .03 .15 / like Latin K turned round
10929 / G M .57 .00 L .57 .94 L .03 .64 / a stem whose top falls away to the left
1092A / G M .81 .00 L .81 .93 L .52 .62 L .28 .90 L .04 .59 / a stem whose top runs into a zigzag at the left
1092B / G M .71 .00 L .71 .93 L .35 .62 L .04 .98 / like Latin N turned round, with a high left end
1092C / G O .41 .52 .35 .33 / like Latin O, raised above the line
1092D / G M .58 .00 L .58 .94 L .43 .94 C .18 .94 .06 .85 .06 .69 C .06 .52 .18 .45 .43 .45 L .58 .45 / like Latin P turned round
1092E / G M .03 .85 C .25 .99 .56 .99 .56 .76 C .56 .59 .48 .52 .34 .51 C .49 .53 .55 .45 .55 .35 C .54 .21 .51 .15 .68 .02 / a hook open at the left over a small wave, like the digit 3 with a tail to the right
1092F / G M .00 .95 L .75 .95 M .38 .95 L .38 .00 / like Latin T
10930 / G M .52 1.00 L .52 .00 M .52 .50 L .04 .98 / a stem with an arm that rises to the left
10931 / G O .34 .75 .25 .19 O .34 .30 .28 .25 / like the digit 8
10932 / G M .37 1.00 L .37 .00 M .00 .51 L .75 .51 / a cross like a plus sign
10933 / G M .00 .95 L .75 .95 M .38 .95 L .38 .00 M .00 .51 L .75 .51 / a stem crossed by two bars, at the top and the middle
10934 / G M .00 .95 L .75 .95 M .00 .51 L .75 .51 M .00 .05 L .75 .05 M .38 .95 L .38 .05 / a stem crossed by three bars, at the top, the middle and the foot
10935 / G M .06 .00 L .33 .94 L .63 .06 L .93 .94 L 1.20 .00 / like Latin M with spread legs
10936 / G M .44 1.00 L .44 .00 M .06 .98 L .44 .41 L .82 .98 / a stem with two arms that rise from its middle
10937 / G M .03 .97 L .28 .67 L .54 .95 L .79 .67 L 1.04 .97 M .54 .92 L .54 .00 / a stem whose top runs into a zigzag on both sides
10938 / G M .42 .96 C .63 .88 .70 .79 .70 .70 C .70 .52 .44 .47 .44 .27 C .44 .15 .54 .08 .71 .04 M .04 .41 C .15 .55 .32 .53 .51 .44 / a curving stroke like Latin S turned round, with a small arch at its left
10939 / G M .45 .00 L .45 .92 M .04 .55 L .45 .95 L .86 .55 / an arrow that points up
1093F / G W .7 M .46 .76 L .46 .22 L .03 .49 L .46 .76 / a small triangle that points left, a mark between texts
""")
ABOUT = "Lydian letters look like early Greek capitals turned round, are as tall as capitals and are written from right to left. The last sign is a small triangle that marks text."
alphabet(globals(), FORMS, words=NOTES, bold=0.85, depth=0.35, pairs=lambda a, b: False)
METRICS = (1010, -410)
_l = [chr(u) for u in FORMS]
_words = " ".join("".join(_l[(i * a + b) % len(_l)] for a, b in ((1, 0), (7, 3), (5, 1), (3, 2))[:2 + i % 3]) for i in range(len(_l)))
QA = dict(
    code="Lydi", ocr=None, letters=[c for c in _l if c not in ""], words=_words, ref="𐤠",
    trusted=["npm/noto-sans-lydian"], pointed=_words, room=(-560, 1330))
ACCEPTED = {"a sharp corner in bold, drawn like the corners of Arbux Sans's Z, N and M": "𐤤𐤥𐤩𐤪𐤫𐤿"}      # looked at zoomed in (qa_zoom.py)
