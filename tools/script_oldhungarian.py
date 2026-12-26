"""Arbux Old Hungarian: original drawings for Old Hungarian, the runes of the Szekely people of Transylvania (rovas). A preview until specialists approve it.

Straight strokes with sloping bars, as they were cut into wood. Drawn with tools/alphabet.py. What every character must look like: docs/scripts/oldhungarian.txt.
"""
from alphabet import alphabet, table

SCRIPT = dict(tag="hung", lang="hu-Hung", name="Old Hungarian", rtl=True)
GALLERY = ("Europe and the Caucasus", "Hungarian, in the runes of the Szekely people", None)
FORMS, NOTES = table("""
10C80 / G W .8 M .45 .06 L .45 .94 L .04 .62 L .45 .59 / a stem with a narrow pointed flag at its top left
10C81 / G M .40 .06 L .40 .94 L .05 .63 L .39 .34 / a stem with a pointed triangle at its top left
10C82 / G M .74 .95 L .07 .06 M .11 .95 L .75 .06 / like Latin X
10C83 / G W .75 M .54 .95 C .76 .80 .84 .64 .84 .50 C .84 .36 .76 .20 .54 .06 M .54 .95 C .33 .80 .24 .64 .24 .50 C .24 .36 .33 .20 .54 .06 M 1.06 .85 L .86 .95 L .76 .79 M .02 .85 L .22 .95 L .32 .79 M 1.06 .14 L .86 .06 L .76 .21 M .02 .14 L .22 .06 L .32 .21 / a pointed ring with four bent legs, like a beetle
10C84 / G M .33 .06 L .33 .93 M .64 .70 L .33 .95 L .03 .70 / an arrow that points up
10C85 / G W .8 M .33 .93 L .33 .06 M .64 .70 L .33 .95 L .03 .70 M .64 .30 L .33 .06 L .03 .30 / an arrow that points up and down
10C86 / G W .8 M .64 .06 L .64 .95 M .05 .95 L .05 .06 M .64 .89 L .05 .57 M .64 .43 L .05 .12 / two stems joined by two bars that slope down to the left
10C87 / G M .30 .95 L .30 .06 M .58 .68 L .02 .36 / a stem crossed at its middle by a bar that slopes down to the left
10C88 / G M .74 .95 L .07 .06 M .10 .95 L .76 .06 M .77 .63 L .05 .42 / like Latin X with a sloping bar through its middle
10C89 / G W .7 M .03 .95 C .33 .84 .46 .68 .46 .50 C .46 .32 .33 .16 .03 .06 M .44 .95 L .08 .68 M .44 .06 L .08 .32 / like Latin C turned round, whose two ends are crossed by short bars
10C8A / G M .03 .95 C .31 .82 .41 .68 .41 .50 C .41 .32 .31 .18 .03 .06 M .44 .95 C .16 .82 .07 .68 .07 .50 C .07 .32 .16 .18 .44 .06 / two bows that cross near the top and the foot
10C8B / G M .22 .95 L .05 .86 C .23 .74 .31 .63 .31 .50 C .31 .37 .23 .25 .05 .14 L .22 .06 / like Latin C turned round, whose two ends turn sharply outwards to the right
10C8C / G W .75 M .35 .95 C .58 .81 .66 .66 .66 .50 C .66 .34 .58 .19 .35 .06 M .35 .95 C .13 .81 .05 .66 .05 .50 C .05 .34 .13 .19 .35 .06 M .54 .75 L .16 .25 M .16 .75 L .54 .25 / a pointed ring with a cross like Latin X inside
10C8D / G M .84 .06 L .45 .95 L .06 .06 M .58 .63 L .37 .06 / like a tent, with a third leg from its right side
10C8E / G M .30 .95 L .30 .06 M .58 .80 L .02 .49 M .58 .49 L .02 .18 / a stem crossed by two bars that slope down to the left
10C8F / G W .8 M .64 .95 L .07 .51 L .64 .06 M .08 .95 L .65 .51 L .08 .06 / two angles that cross twice, with a diamond between them
10C90 / G M .30 .95 L .30 .06 M .58 .80 L .02 .49 / a stem crossed near the top by a bar that slopes down to the left
10C91 / G M .58 1.12 L .02 .82 M .31 .95 L .31 .06 / like Latin T whose bar slopes down to the left
10C92 / G M .43 .06 L .43 .94 L .05 .61 / a stem with a short arm that falls from its top to the left
10C93 / G M .34 .95 L .62 .51 L .34 .06 L .06 .51 Z / a tall diamond
10C94 / G M .66 .30 L .35 .06 L .35 .95 L .03 .70 / a stem with an arm that falls to the left from its top and one that rises to the right from its foot
10C95 / G M .97 .87 L .77 .95 L .23 .06 L .02 .12 M .03 .87 L .23 .95 L .77 .06 L .98 .12 / like Latin X with a short bent end at every tip
10C96 / G W .75 M .84 .06 L .45 .95 L .06 .06 M .56 .66 L .32 .06 M .68 .36 L .57 .06 / like a tent with four legs
10C97 / G M .35 .95 C .58 .81 .65 .66 .65 .50 C .65 .34 .58 .19 .35 .06 M .35 .95 C .12 .81 .05 .66 .05 .50 C .05 .34 .12 .19 .35 .06 M .56 .73 L .14 .27 / a pointed ring with a bar inside that slopes down to the left
10C98 / G M .49 .06 L .49 .95 M .49 .90 L .05 .72 L .44 .50 L .05 .28 L .49 .11 / like Latin B turned round, with two pointed bowls
10C99 / G M .05 .95 C .32 .82 .43 .68 .43 .50 C .43 .32 .32 .17 .05 .06 / a bow, like Latin C turned round
10C9A / G M .05 .95 L .05 .06 M .05 .91 C .33 .81 .46 .67 .46 .50 C .46 .33 .33 .19 .05 .10 / like Latin D
10C9B / G M .05 .73 L .30 .95 C .49 .81 .56 .66 .56 .50 C .56 .34 .49 .19 .30 .06 L .05 .27 / a bow whose two ends turn back to the left
10C9C / G M .27 .95 C .48 .84 .57 .68 .57 .49 C .57 .32 .49 .19 .31 .06 L .05 .29 L .25 .51 / a bow whose foot turns up to the left and then back in
10C9D / G M .05 .95 L .36 .65 L .06 .34 L .36 .06 / a zigzag like a sharp letter S turned round
10C9E / G M .51 .95 L .09 .51 L .52 .06 M .06 .95 L .06 .06 / an angle that points left, beside a stem, like Latin K
10C9F / G W .5 M .24 .95 C .45 .84 .54 .68 .54 .49 C .54 .32 .46 .19 .28 .06 L .02 .29 L .17 .45 M .63 .88 L .36 .64 M .63 .08 L .39 .29 / a bow whose foot turns up to the left and then back in, crossed by two short bars
10CA0 / G W .75 M .44 .06 L .44 .94 L .05 .62 M .44 .63 L .05 .31 M .44 .32 L .05 .06 / a stem with three arms that slope down to the left
10CA1 / G W .75 M .56 .95 C .79 .81 .87 .66 .87 .50 C .87 .34 .79 .19 .56 .06 M .56 .95 C .33 .81 .26 .66 .26 .50 C .26 .34 .33 .19 .56 .06 M 1.02 .77 L .56 .95 L .12 .77 M 1.10 .35 L .89 .45 M .02 .35 L .23 .45 M .94 .06 L .76 .18 M .19 .06 L .37 .18 / a pointed ring with a roof and four short legs, like a beetle
10CA2 / G M .62 .95 L .62 .06 M .05 .95 L .05 .06 M .62 .67 L .05 .31 / like Latin H whose bar slopes down to the left
10CA3 / G M .58 .67 L .02 .35 / a short bar that slopes down to the left, at middle height
10CA4 / G M .77 .06 L .42 .95 L .06 .06 / like a tent, Latin V turned over
10CA5 / G M .05 .95 L .05 .06 / a plain stem
10CA6 / G M .47 .95 L .47 .06 M .05 .95 L .46 .45 / a stem with an arm that rises to the left from its middle
10CA7 / G M .49 .95 L .49 .06 M .95 .78 L .78 .95 L .49 .66 L .19 .95 L .03 .78 / a stem with two arms that rise and bend down again at their ends
10CA8 / G W .75 M .73 .95 L .06 .06 M .09 .95 L .75 .06 M .43 .95 L .26 .74 M .54 .32 L .37 .06 / like Latin X with a short bar at its top and one at its foot
10CA9 / G W .6 M .42 .92 L .72 .95 L .05 .06 M .09 .95 L .73 .06 L .37 .10 / like Latin X with a short bar at each of its right ends
10CAA / G M .36 .73 L .68 .95 L .68 .06 L .36 .26 M .36 .73 L .05 .95 L .05 .06 L .36 .26 / a tall box whose top and foot are bent inwards
10CAB / G M .79 .06 L .79 .95 L .05 .06 L .05 .95 L .79 .06 / two stems with a cross like Latin X between them
10CAC / G W .8 M .41 .95 C .64 .81 .72 .66 .72 .50 C .72 .34 .64 .19 .41 .06 M .41 .95 C .18 .81 .11 .66 .11 .50 C .11 .34 .18 .19 .41 .06 M .79 .95 L .63 .82 M .03 .95 L .19 .82 M .79 .06 L .63 .18 M .03 .06 L .19 .18 / a pointed ring with four straight legs
10CAD / G M .57 .06 L .57 .69 L .05 .36 L .05 .95 / like Latin N turned round, whose right stem is short at the top and left stem short at the foot
10CAE / G M .69 .06 L .69 .95 L .37 .73 L .05 .95 L .05 .06 / like Latin M
10CAF / G W .65 M .64 .95 L .64 .06 M .05 .95 L .05 .06 M .64 .89 L .05 .57 M .64 .66 L .05 .34 M .64 .43 L .05 .12 / two stems joined by three bars that slope down to the left
10CB0 / G M .46 .95 L .46 .06 M .88 .95 L .46 .46 L .03 .95 / a stem with two arms that rise from its middle
10CB1 / G W .5 M .48 .95 L .48 .08 M .95 .79 L .78 .95 L .48 .67 L .19 .95 L .02 .79 M .95 .48 L .78 .65 L .48 .36 L .19 .65 L .02 .48 M .95 .16 L .78 .34 L .48 .06 L .19 .34 L .02 .16 / a stem with three pairs of arms that rise and bend down again at their ends, like a fir tree
10CB2 / G W .8 M .37 .95 C .60 .81 .68 .66 .68 .50 C .68 .34 .60 .19 .37 .06 M .37 .95 C .13 .81 .05 .66 .05 .50 C .05 .34 .13 .19 .37 .06 M .37 .94 L .37 .06 / a pointed ring with an upright inside
10CFA / G M .05 .71 L .05 .06 / a short stem, the number one
10CFB / G M .61 .71 L .33 .06 L .05 .71 / like a small letter V, the number five
10CFC / G M .55 .71 L .05 .06 M .06 .71 L .56 .06 / like a small letter X, the number ten
10CFD / G W .7 M .61 .71 L .33 .06 L .05 .71 M .33 .71 L .33 .06 / like a small letter V with an upright inside, the number fifty
10CFE / G W .7 M .67 .71 L .05 .06 M .06 .71 L .68 .06 M .37 .71 L .37 .06 / like a small letter X with an upright through it, the number one hundred
10CFF / G W .5 M .67 .71 L .05 .06 M .06 .71 L .68 .06 M .37 .71 L .37 .06 M .73 .37 L .00 .37 / like a small letter X with an upright and a level bar through it, the number one thousand
""")
ABOUT = "Old Hungarian runs from right to left. The strokes are straight and the bars slope down to the left, as they were cut into wood. Capitals and small letters have the same shape; the small ones are smaller. Six signs are numbers.\nIn the published font the capitals drop below the line. The Unicode code chart stands them on the line, beside the small letters, and so does Arbux, so both are allowed here."
alphabet(globals(), FORMS, words=NOTES, small={u: u + 0x40 for u in FORMS if u < 0x10CFA}, bold=0.85, ease=0.6, depth=0.35, pairs=lambda a, b: False)
STANDS = range(0x10C80, 0x10CB3)                            # the capitals: on the line in the Unicode chart, below it in the published font (see ABOUT)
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
