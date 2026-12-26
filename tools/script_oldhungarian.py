"""Arbux Old Hungarian: original drawings for Old Hungarian, the runes of the Szekely people of Transylvania (rovas). A preview until specialists approve it.

Straight strokes with sloping bars, as they were cut into wood. Drawn with tools/alphabet.py. What every character must look like: docs/scripts/oldhungarian.txt.
"""
from alphabet import alphabet, table

SCRIPT = dict(tag="hung", lang="hu-Hung", name="Old Hungarian", rtl=True)
GALLERY = ("Europe and the Caucasus", "Hungarian, in the runes of the Szekely people", None)
FORMS, NOTES = table("""
10C80 / G W .8 M .05 .00 L .05 .94 L .45 .62 L .06 .57 / a stem with a narrow pointed flag at its top right
10C81 / G M .05 .00 L .05 .94 L .40 .63 L .06 .34 / a stem with a pointed triangle at its top right
10C82 / G M .08 1.00 L .75 .00 M .71 1.00 L .07 .00 / like Latin X
10C83 / G W .75 M .54 .95 C .32 .80 .24 .64 .24 .50 C .24 .36 .32 .20 .54 .05 M .54 .95 C .75 .80 .84 .64 .84 .50 C .84 .36 .75 .20 .54 .05 M .02 .85 L .22 .95 L .32 .79 M 1.06 .85 L .86 .95 L .76 .79 M .02 .14 L .22 .05 L .32 .21 M 1.06 .14 L .86 .05 L .76 .21 / a pointed ring with four bent legs, like a beetle
10C84 / G M .34 .00 L .34 .93 M .03 .70 L .34 .95 L .64 .70 / an arrow that points up
10C85 / G W .8 M .34 .93 L .34 .06 M .03 .70 L .34 .95 L .64 .70 M .03 .30 L .34 .04 L .64 .30 / an arrow that points up and down
10C86 / G W .8 M .05 .00 L .05 1.00 M .64 1.00 L .64 .00 M .05 .95 L .64 .61 M .05 .38 L .64 .04 / two stems joined by two bars that slope down to the right
10C87 / G M .30 1.00 L .30 .00 M .02 .68 L .58 .36 / a stem crossed at its middle by a bar that slopes down to the right
10C88 / G M .08 1.00 L .75 .00 M .72 1.00 L .06 .00 M .05 .63 L .77 .42 / like Latin X with a sloping bar through its middle
10C89 / G W .7 M .43 .99 C .16 .82 .05 .68 .05 .50 C .05 .32 .16 .18 .43 .00 M .03 .99 L .41 .66 M .03 .01 L .41 .34 / like Latin C whose two ends are crossed by short bars
10C8A / G M .44 .99 C .16 .82 .06 .68 .06 .50 C .06 .32 .16 .18 .44 .01 M .03 .99 C .31 .82 .40 .68 .40 .50 C .40 .32 .31 .18 .03 .01 / two bows that cross near the top and the foot
10C8B / G M .14 1.01 L .31 .86 C .13 .74 .05 .63 .05 .50 C .05 .37 .13 .25 .31 .14 L .14 -.01 / like Latin C whose two ends turn sharply outwards to the left
10C8C / G W .75 M .36 .95 C .13 .81 .05 .66 .05 .50 C .05 .34 .13 .19 .36 .05 M .36 .95 C .58 .81 .66 .66 .66 .50 C .66 .34 .58 .19 .36 .05 M .17 .75 L .55 .25 M .55 .75 L .17 .25 / a pointed ring with a cross like Latin X inside
10C8D / G M .06 .00 L .45 .95 L .84 .00 M .32 .63 L .53 .00 / like a tent, with a third leg from its left side
10C8E / G M .30 1.00 L .30 .00 M .02 .80 L .58 .49 M .02 .49 L .58 .18 / a stem crossed by two bars that slope down to the right
10C8F / G W .8 M .08 .99 L .65 .51 L .08 .01 M .64 .99 L .07 .51 L .64 .01 / two angles that cross twice, with a diamond between them
10C90 / G M .30 1.00 L .30 .00 M .02 .80 L .58 .49 / a stem crossed near the top by a bar that slopes down to the right
10C91 / G M .02 1.12 L .58 .82 M .29 .97 L .29 .00 / like Latin T whose bar slopes down to the right
10C92 / G M .05 .00 L .05 .94 L .43 .61 / a stem with a short arm that falls from its top to the right
10C93 / G M .34 .95 L .06 .51 L .34 .05 L .62 .51 Z / a tall diamond
10C94 / G M .03 .30 L .34 .05 L .34 .95 L .66 .70 / a stem with an arm that falls to the right from its top and one that rises to the left from its foot
10C95 / G M .03 .87 L .23 .97 L .77 .03 L .98 .12 M .97 .87 L .77 .97 L .23 .03 L .02 .12 / like Latin X with a short bent end at every tip
10C96 / G W .75 M .06 .00 L .45 .95 L .84 .00 M .34 .66 L .58 .00 M .22 .36 L .33 .00 / like a tent with four legs
10C97 / G M .35 .95 C .12 .81 .05 .66 .05 .50 C .05 .34 .12 .19 .35 .05 M .35 .95 C .58 .81 .65 .66 .65 .50 C .65 .34 .58 .19 .35 .05 M .14 .73 L .56 .27 / a pointed ring with a bar inside that slopes down to the right
10C98 / G M .05 .00 L .05 1.00 M .05 .94 L .49 .73 L .10 .50 L .49 .27 L .05 .05 / like Latin B with two pointed bowls
10C99 / G M .43 .99 C .16 .82 .05 .68 .05 .50 C .05 .32 .16 .17 .43 .01 / a bow, like Latin C
10C9A / G M .46 1.00 L .46 .00 M .46 .95 C .18 .84 .05 .68 .05 .50 C .05 .32 .18 .16 .46 .05 / like Latin D turned round
10C9B / G M .56 .73 L .31 .96 C .12 .81 .05 .66 .05 .50 C .05 .34 .12 .19 .31 .04 L .56 .27 / a bow whose two ends turn back to the right
10C9C / G M .35 .98 C .14 .84 .05 .68 .05 .49 C .05 .32 .13 .19 .31 .04 L .57 .29 L .37 .51 / a bow whose foot turns up to the right and then back in
10C9D / G M .36 .97 L .05 .65 L .35 .34 L .05 .02 / a zigzag like a sharp letter S
10C9E / G M .07 1.00 L .49 .51 L .06 .00 M .52 1.00 L .52 .00 / an angle that points right, beside a stem, like Latin K turned round
10C9F / G W .5 M .41 .98 C .20 .84 .11 .68 .11 .49 C .11 .32 .19 .19 .37 .04 L .63 .29 L .48 .45 M .02 .88 L .29 .64 M .02 .08 L .26 .29 / a bow whose foot turns up to the right and then back in, crossed by two short bars
10CA0 / G W .75 M .05 .00 L .05 .94 L .44 .62 M .05 .63 L .44 .31 M .05 .32 L .44 .00 / a stem with three arms that slope down to the right
10CA1 / G W .75 M .56 .95 C .33 .81 .25 .66 .25 .50 C .25 .34 .33 .19 .56 .05 M .56 .95 C .79 .81 .86 .66 .86 .50 C .86 .34 .79 .19 .56 .05 M .10 .77 L .56 .96 L 1.00 .77 M .02 .35 L .23 .45 M 1.10 .35 L .89 .45 M .18 -.01 L .36 .18 M .93 -.01 L .75 .18 / a pointed ring with a roof and four short legs, like a beetle
10CA2 / G M .05 1.00 L .05 .00 M .62 1.00 L .62 .00 M .05 .67 L .62 .31 / like Latin H whose bar slopes down to the right
10CA3 / G M .02 .67 L .58 .35 / a short bar that slopes down to the right, at middle height
10CA4 / G M .06 .00 L .41 .95 L .77 .00 / like a tent, Latin V turned over
10CA5 / G M .05 1.00 L .05 .00 / a plain stem
10CA6 / G M .05 1.00 L .05 .00 M .47 1.00 L .06 .45 / a stem with an arm that rises to the right from its middle
10CA7 / G M .49 1.00 L .49 .00 M .03 .78 L .20 .95 L .49 .66 L .79 .95 L .95 .78 / a stem with two arms that rise and bend down again at their ends
10CA8 / G W .75 M .08 1.00 L .75 .00 M .72 1.00 L .06 .00 M .38 1.00 L .55 .74 M .27 .32 L .44 .00 / like Latin X with a short bar at its top and one at its foot
10CA9 / G W .6 M .36 .92 L .06 .99 L .73 .00 M .69 1.00 L .05 .03 L .41 .10 / like Latin X with a short bar at each of its left ends
10CAA / G M .37 .73 L .05 .95 L .05 .05 L .37 .26 M .37 .73 L .68 .95 L .68 .05 L .37 .26 / a tall box whose top and foot are bent inwards
10CAB / G M .05 .05 L .05 .95 L .79 .05 L .79 .95 L .05 .05 / two stems with a cross like Latin X between them
10CAC / G W .8 M .41 .95 C .18 .81 .10 .66 .10 .50 C .10 .34 .18 .19 .41 .05 M .41 .95 C .64 .81 .71 .66 .71 .50 C .71 .34 .64 .19 .41 .05 M .03 .99 L .19 .82 M .79 .99 L .63 .82 M .03 .01 L .19 .18 M .79 .01 L .63 .18 / a pointed ring with four straight legs
10CAD / G M .05 .00 L .05 .69 L .57 .36 L .57 1.00 / like Latin N whose left stem is short at the top and right stem short at the foot
10CAE / G M .05 .00 L .05 .95 L .37 .73 L .69 .95 L .69 .00 / like Latin M
10CAF / G W .65 M .05 1.00 L .05 .00 M .64 1.00 L .64 .00 M .05 .95 L .64 .61 M .05 .65 L .64 .31 M .05 .37 L .64 .05 / two stems joined by three bars that slope down to the right
10CB0 / G M .45 1.00 L .45 .00 M .03 .99 L .45 .46 L .88 .99 / a stem with two arms that rise from its middle
10CB1 / G W .5 M .49 1.00 L .49 .08 M .02 .79 L .19 .96 L .49 .67 L .78 .96 L .95 .79 M .02 .48 L .19 .65 L .49 .36 L .78 .65 L .95 .48 M .02 .16 L .19 .34 L .49 .05 L .78 .34 L .95 .16 / a stem with three pairs of arms that rise and bend down again at their ends, like a fir tree
10CB2 / G W .8 M .36 .95 C .13 .81 .05 .66 .05 .50 C .05 .34 .13 .19 .36 .05 M .36 .95 C .60 .81 .68 .66 .68 .50 C .68 .34 .60 .19 .36 .05 M .36 .94 L .36 .06 / a pointed ring with an upright inside
10CFA / G M .05 .71 L .05 .00 / a short stem, the number one
10CFB / G M .05 .71 L .33 .05 L .61 .71 / like a small letter V, the number five
10CFC / G M .06 .71 L .56 .00 M .55 .71 L .05 .00 / like a small letter X, the number ten
10CFD / G W .7 M .05 .71 L .33 .05 L .61 .71 M .33 .71 L .33 .05 / like a small letter V with an upright inside, the number fifty
10CFE / G W .7 M .06 .71 L .68 .00 M .67 .71 L .05 .00 M .36 .71 L .36 .00 / like a small letter X with an upright through it, the number one hundred
10CFF / G W .5 M .06 .71 L .68 .00 M .67 .71 L .05 .00 M .36 .71 L .36 .00 M .00 .37 L .73 .37 / like a small letter X with an upright and a level bar through it, the number one thousand
""")
ABOUT = "Old Hungarian runs from right to left. The strokes are straight and the bars slope down to the right, as they were cut into wood. Capitals and small letters have the same shape; the small ones are smaller. Six signs are numbers.\nIn the published font the capitals drop below the line. In Arbux they stand on it, like Latin capitals, so both are allowed here."
alphabet(globals(), FORMS, words=NOTES, small={u: u + 0x40 for u in FORMS if u < 0x10CFA}, bold=0.85, ease=0.6, depth=0.35, pairs=lambda a, b: False)
METRICS = (1010, -410)
_l = [chr(u) for u in FORMS]
_words = " ".join("".join(_l[(i * a + b) % len(_l)] for a, b in ((1, 0), (7, 3), (5, 1), (3, 2))[:2 + i % 3]) for i in range(len(_l)))
_s = [chr(ord(c) + 0x40) for c in _l if ord(c) < 0x10CFA]; _words += " " + " ".join("".join(_s[(i * a + b) % len(_s)] for a, b in ((1, 0), (7, 3), (5, 1), (3, 2))[:2 + i % 3]) for i in range(len(_s))) + " " + " ".join(_l[i] + _s[(i * 5 + 2) % len(_s)] + _s[(i * 3 + 7) % len(_s)] for i in range(len(_s)))
# Checked on the small letters: they stand on the line in both fonts and have the shape of the capitals. The numbers one and ten look the same as two of them.
_l = _s + [c for c in _l[-6:] if c not in "𐳺𐳼"]
QA = dict(
    code="Hung", ocr=None, letters=[c for c in _l if c not in ""], words=_words, ref="𐳀",
    trusted=["npm/noto-sans-old-hungarian"], pointed=_words, room=(-560, 1330))
ACCEPTED = {"a sharp corner in bold, drawn like the corners of Arbux Sans's Z, N and M": "𐲀𐳀𐲁𐳁𐳆𐲒𐳒𐲔𐳔𐳘𐳚𐲠𐳠𐲪𐳪𐲫𐳫𐲬𐲭𐳭𐲮𐳮𐳯"}      # looked at zoomed in (qa_zoom.py)
