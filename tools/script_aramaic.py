"""Arbux Imperial Aramaic: original drawings for Aramaic, the language of the offices of the Persian empire. A preview until specialists approve it.

Bowed pen strokes, open at the top. Drawn with tools/alphabet.py. What every character must look like: docs/scripts/aramaic.txt.
"""
from alphabet import alphabet, table

SCRIPT = dict(tag="armi", lang="arc-Armi", name="Imperial Aramaic", rtl=True)
GALLERY = ("Middle East", "Aramaic, in the Persian empire", "𐡀𐡓𐡌𐡉𐡀")
FORMS, NOTES = table("""
10840 / G M .05 .31 C .23 .50 .25 .73 .17 .96 C .37 .69 .58 .36 .74 .05 C .68 .44 .82 .79 .96 .98 / like Latin N with bowed sides, the left one short
10841 / G M .05 .99 C .11 .79 .20 .72 .32 .72 C .49 .72 .63 .79 .76 .94 C .77 .38 .63 .12 .06 .02 / a cup whose right side runs down in a wide curve to the left, with a long foot
10842 / G M .03 .22 C .34 .44 .57 .70 .68 .96 C .66 .50 .80 .15 1.08 .02 / two bowed legs that meet in a point at the top
10843 / G M .06 .98 C .09 .79 .18 .72 .29 .72 C .43 .72 .57 .81 .68 .98 C .62 .62 .58 .27 .57 -.02 / a cup whose right side is a long stem, like the digit 4 with a round corner
10844 / G M .02 .68 L .70 .94 C .80 .85 .87 .72 .90 .60 C .90 .38 .80 .15 .68 .01 M .41 .81 C .40 .58 .31 .35 .18 .19 / a slanting roof on two bowed legs, the left one shorter
10845 / G M .00 .93 C .26 .98 .38 .87 .38 .65 C .38 .42 .37 .19 .34 -.02 / like the digit 7 with a round shoulder
10846 / G M .09 1.00 C .12 .65 .10 .27 .06 -.02 / a plain stem, a little bowed
10847 / G M .14 1.02 C .25 .88 .38 .86 .51 .86 C .63 .86 .72 .88 .81 .95 C .86 .65 .82 .35 .70 .12 M .30 .87 C .32 .50 .23 .19 .05 .01 / two bowed legs under a hollow roof
10848 / G M .29 .96 C .12 .82 .06 .65 .06 .46 C .06 .19 .20 .04 .37 .04 C .63 .04 .71 .31 .71 .64 C .71 .76 .63 .77 .40 .68 / a tall bowl, open at the top, whose right side turns inward
10849 / G M .03 .64 C .17 .75 .28 .85 .34 .96 C .43 .78 .54 .65 .70 .56 / a small roof at the top
1084A / G M .17 .99 C .14 .79 .18 .68 .32 .68 C .46 .68 .57 .81 .62 .99 C .51 .68 .54 .58 .54 .35 C .54 -.04 .42 -.19 .02 -.27 / a cup whose right side runs down below the line and turns to the left
1084B / G M .23 .98 C .09 .69 .06 .50 .06 .33 C .06 .10 .12 .02 .26 .02 C .42 .02 .51 .08 .65 .15 C .65 .05 .62 -.01 .58 -.08 / a tall leaning stem with a wide foot whose right end turns down
1084C / G M .47 1.09 C .38 .81 .25 .61 .05 .42 M .12 .95 C .28 .73 .46 .70 .79 .72 C .80 .42 .68 .13 .48 -.14 / a bar with a leaning stroke across its left end and a long leg at its right
1084D / G M .18 .98 C .09 .85 .06 .76 .06 .65 C .06 .52 .22 .57 .33 .58 C .40 .44 .26 .08 .12 -.15 / a zigzag stroke, like Latin S with a flat middle
1084E / G M .02 .75 L .48 .95 L .35 .55 C .54 .58 .68 .65 .80 .75 C .82 .23 .69 .01 .10 -.12 / a zigzag like the digit 3, whose lower side runs down in a wide curve to the left
1084F / G M .11 .98 C .02 .75 .08 .58 .23 .58 C .40 .58 .48 .73 .51 .99 / a small cup at the top
10850 / G M .03 .75 L .27 .95 L .54 .81 C .54 .42 .35 .18 .08 .02 / a small roof whose right side runs down to the left in a bow
10851 / G M .05 .98 C .20 .65 .18 .19 .08 -.16 M .15 .79 C .23 .65 .52 .59 .58 .91 / a bowed stem with a cup at its upper right
10852 / G M .05 .98 C .20 .65 .18 .19 .08 -.16 M .14 .84 C .26 .92 .37 .95 .46 .95 C .57 .95 .58 .84 .55 .73 C .51 .56 .35 .42 .17 .33 / like Latin P with a bowed stem
10853 / G M .06 .98 C .09 .79 .18 .72 .31 .72 C .46 .72 .60 .81 .69 .98 C .58 .73 .63 .58 .60 .35 C .58 .04 .51 -.19 .37 -.35 / a cup whose right side runs down in a long stem below the line
10854 / G M .05 .99 C .15 .50 .38 .05 .52 .05 C .65 .05 .88 .35 1.05 .63 M .52 .85 C .46 .67 .40 .55 .29 .38 / like Latin V with bowed sides and a short stroke inside at the left
10855 / G M .22 .98 C .29 .58 .25 .15 .05 -.15 M .26 .79 C .42 .92 .52 .94 .63 .94 C .74 .94 .77 .82 .74 .70 C .71 .50 .62 .33 .55 .18 / like Latin n with bowed legs, the left one long
10857 / G M .18 .98 C .31 .73 .38 .35 .31 -.02 M .58 .95 C .48 .85 .40 .75 .35 .62 M .00 .61 C .27 .58 .54 .58 .77 .64 / a stem with a second arm at its top, crossed by a bar, the sign that divides a text
10858 / G M .06 .99 C .15 .65 .20 .31 .21 -.01 / a bowed stroke, the number one
10859 / G W .8 M .05 .99 C .13 .65 .17 .31 .18 -.01 M .50 .99 C .49 .65 .45 .31 .38 .00 / two bowed strokes that lean together, the number two
1085A / G W .6 M .05 .99 C .13 .65 .17 .31 .18 -.01 M .50 .99 C .49 .65 .45 .31 .40 .00 M .88 .98 C .84 .62 .76 .31 .64 .00 / three bowed strokes that lean together at the foot, the number three
1085B / G M .00 .60 C .27 .64 .58 .64 .79 .58 C .79 .45 .75 .35 .68 .21 / a level bar whose right end turns down, the number ten
1085C / G M .00 .78 C .23 .79 .46 .79 .62 .75 L .56 .45 M .25 .45 C .46 .46 .69 .45 .87 .41 C .87 .28 .85 .19 .79 .08 / two level bars, one below the other, whose right ends turn down, the number twenty
1085D / G W .8 M .15 .89 L .06 .61 C .31 .65 .62 .64 .78 .58 C .78 .45 .75 .35 .68 .21 D .37 .38 1 / a level bar whose left end turns up and right end turns down, with a dot below, the number one hundred
1085E / G M .54 1.22 C .40 .85 .37 .65 .39 .50 C .42 .23 .57 .24 .82 .33 M .05 .74 C .31 .81 .38 .65 .38 .46 C .36 .27 .22 .13 .03 .02 / like Latin X with curling ends, the number one thousand
1085F / G W .5 M .14 1.02 L .06 .74 C .31 .78 .58 .77 .78 .72 L .72 .39 M .05 .38 C .31 .42 .54 .41 .77 .35 C .77 .22 .75 .12 .70 .01 M .25 .58 L .51 .58 / two level bars whose right ends turn down, the upper one turned up at the left, with a short bar between them, the number ten thousand
""")
ABOUT = "Imperial Aramaic letters are bowed pen strokes, open at the top, about as tall as capitals, written from right to left. Several have a tail below the line. The last nine signs are a section sign and numbers."
alphabet(globals(), FORMS, words=NOTES, bold=0.82, depth=0.35, pairs=lambda a, b: False)
METRICS = (1010, -410)
_l = [chr(u) for u in FORMS]
_words = " ".join("".join(_l[(i * a + b) % len(_l)] for a, b in ((1, 0), (7, 3), (5, 1), (3, 2))[:2 + i % 3]) for i in range(len(_l)))
QA = dict(
    code="Armi", ocr=None, letters=[c for c in _l if c not in ""], words=_words, ref="𐡃",
    trusted=["npm/noto-sans-imperial-aramaic"], pointed=_words, room=(-560, 1330))
ACCEPTED = {"a sharp corner in bold, drawn like the corners of Arbux Sans's Z, N and M": "𐡁𐡋𐡑"}      # looked at zoomed in (qa_zoom.py)
