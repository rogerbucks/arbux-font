"""Arbux Hanifi Rohingya: original drawings for Rohingya, the script Mohammad Hanif made in the 1980s. A preview until native readers approve it.

Narrow letters with long feet that join along the line. Drawn with tools/alphabet.py. What every character must look like: docs/scripts/rohingya.txt.
"""
from alphabet import alphabet, table

FORMS, NOTES = table("""
10D00 / G M .06 .06 L .21 .06 C .52 .06 .55 .26 .55 .44 L .55 .75 v .42 .95 h .28 .75 L .28 .40 C .28 .22 .30 .13 .37 .06 J .06 .06 / a tall narrow loop on a short bar
10D01 / G M .14 .94 L .29 .94 h .41 .82 L .41 .44 C .41 .17 .33 .06 .06 .06 J .06 .06 .20 .06 / a tall stem that bends to the left at its top and at its foot
10D02 / G M .47 .44 C .43 .40 .18 .38 .18 .55 C .18 .64 .23 .69 .32 .69 C .45 .69 .47 .57 .47 .44 C .47 .17 .36 .06 .07 .06 J .07 .06 .27 .06 / like the digit 9 with a long foot to the left
10D03 / G M .20 .73 C .20 .88 .25 .95 .34 .95 C .45 .95 .48 .86 .48 .75 L .48 .44 C .48 .17 .36 .06 .06 .06 J .06 .06 .25 .06 / a tall stem that hooks down to the left at its top and bends to the left at its foot
10D04 / G M .71 .94 L .55 .94 h .42 .82 L .42 .44 C .42 .17 .28 .06 .06 .06 J .06 .06 .19 .06 / a tall stem that bends to the right at its top and to the left at its foot
10D05 / G M .36 .73 C .36 .88 .42 .95 .51 .95 C .62 .95 .65 .86 .65 .75 L .65 .31 C .65 .13 .58 .06 .44 .06 C .36 .06 .29 .06 .22 .12 M .06 .06 C .22 .06 .27 .13 .36 .24 L .65 .60 J .06 .06 .47 .06 / a tall stem that hooks down at its top, with a triangle at its lower left
10D06 / G M .65 .94 L .65 .31 C .65 .13 .58 .06 .45 .06 C .36 .06 .29 .06 .22 .12 M .06 .06 C .22 .06 .27 .13 .36 .24 L .65 .60 J .06 .06 .45 .06 / a tall stem with a triangle at its lower left
10D07 / G O .33 .31 .18 .17 M .46 .45 C .50 .62 .56 .67 .67 .67 C .83 .67 .89 .55 .89 .35 C .89 .13 .81 .06 .63 .06 C .55 .06 .46 .06 .37 .12 M .37 .14 C .28 .06 .19 .06 .07 .06 J .07 .06 .65 .06 / a ring with an arch over its right side, on a wavy foot
10D08 / G M .63 .94 L .23 .60 C .44 .60 .57 .50 .57 .33 C .57 .13 .44 .06 .26 .06 L .06 .06 J .06 .06 .28 .06 / a slanting stroke at the top that turns back into a round bowl
10D09 / G M .48 .44 C .43 .40 .18 .38 .18 .55 C .18 .64 .24 .69 .33 .69 C .45 .69 .48 .57 .48 .44 C .48 .17 .36 .06 .06 .06 D .32 .92 J .06 .06 .27 .06 / like the digit 9 with a long foot to the left and a dot above
10D0A / G M .13 .53 C .19 .56 .23 .57 .28 .57 C .45 .57 .52 .47 .52 .32 C .52 .13 .41 .06 .25 .06 L .06 .06 J .06 .06 .27 .06 / a half ring that opens to the left
10D0B / G W .8 M .24 .94 L .24 .06 M .06 .06 L .66 .06 C .88 .06 .93 .18 .93 .27 C .93 .38 .83 .47 .70 .47 C .52 .47 .39 .27 .28 .10 M .52 .31 C .61 .25 .63 .16 .57 .06 J .06 .06 .70 .06 / a tall stem on a bar with a round bowl at its right that is divided inside
10D0C / G M .23 .65 L .51 .65 C .69 .65 .73 .71 .73 .80 C .73 .90 .67 .94 .59 .94 C .48 .94 .45 .87 .45 .77 L .45 .38 C .45 .12 .33 .06 .06 .06 J .06 .06 .21 .06 / a small loop at the top of a stem that bends to the left at its foot, with a short bar across
10D0D / G M .11 .65 L .40 .65 C .58 .65 .62 .71 .62 .80 C .62 .90 .55 .94 .47 .94 C .36 .94 .31 .87 .31 .77 L .31 .06 M .07 .06 L .71 .06 C .92 .06 .96 .18 .96 .27 C .96 .38 .87 .47 .76 .47 C .58 .47 .45 .32 .32 .13 J .07 .06 .73 .06 / a small loop at the top of a stem on a bar, with a round bowl at its right
10D0E / G M .06 .06 L .25 .06 C .48 .06 .56 .21 .56 .43 L .56 .74 v .42 .94 h .29 .74 L .29 .38 C .29 .16 .39 .06 .56 .06 C .74 .06 .83 .12 .83 .31 J .06 .06 .65 .06 / a tall narrow loop on a line that curls up at the right
10D0F / G M .36 .39 C .26 .38 .18 .43 .18 .52 C .18 .62 .26 .68 .36 .68 C .55 .68 .59 .54 .59 .38 C .59 .12 .49 .06 .28 .06 L .06 .06 J .06 .06 .31 .06 / a bowl that opens to the left and curls inside at its top
10D10 / G M .06 .06 L .18 .06 C .31 .06 .36 .14 .36 .29 M .36 .27 C .36 .12 .44 .06 .60 .06 C .80 .06 .87 .18 .87 .38 C .87 .56 .80 .68 .64 .68 C .53 .68 .45 .62 .45 .52 C .45 .43 .52 .39 .63 .39 J .06 .06 .62 .06 / a round curl with a short wave at its lower left
10D11 / G M .06 .06 L .69 .06 C .90 .06 .94 .18 .94 .27 C .94 .38 .85 .47 .72 .47 C .56 .47 .41 .32 .29 .13 M .25 .06 L .25 .77 v .37 .94 h .51 .77 L .51 .43 J .06 .06 .71 .06 / a tall narrow arch on a bar with a round bowl at its right
10D12 / G M .54 .39 C .68 .38 .72 .45 .72 .54 C .72 .62 .65 .68 .55 .68 C .37 .68 .31 .54 .31 .38 C .31 .16 .41 .06 .59 .06 L .87 .06 M .07 .06 L .23 .06 C .31 .06 .37 .06 .42 .14 J .07 .06 .87 .06 / like Latin e that curls inside, on a bar
10D13 / G M .41 .94 L .41 .43 C .41 .14 .31 .06 .06 .06 J .06 .06 .21 .06 / a tall stem that bends to the left at its foot
10D14 / G (n M .06 .65 L .34 .65 C .47 .65 .50 .71 .50 .80 C .50 .90 .44 .94 .35 .94 C .25 .94 .21 .87 .21 .77 L .21 .32 C .21 .12 .27 .06 .38 .06 ) (l M .25 .06 L .38 .06 ) C .50 .06 .53 .16 .54 .23 C .55 .38 .62 .46 .74 .46 C .87 .46 .91 .36 .91 .27 C .91 .12 .85 .06 .74 .06 C .65 .06 .58 .06 .50 .14 J .26 .06 .74 .06 / a small loop at the top of a stem whose foot runs into a round bowl at its right; joined to the next letter only the bowl stays
10D15 / G M .06 .06 C .28 .06 .33 .16 .33 .43 L .33 .56 C .33 .78 .45 .86 .63 .86 C .83 .86 .93 .76 .93 .56 L .93 .06 M .33 .37 C .38 .41 .43 .43 .50 .43 C .63 .43 .68 .36 .68 .25 C .68 .12 .61 .06 .50 .06 C .41 .06 .34 .06 .27 .14 J .06 .06 .93 .06 / a wide arch with a ring inside at its left foot
10D16 / G O .37 .81 .13 .13 M .46 .71 L .26 .45 C .48 .48 .55 .37 .55 .27 C .55 .11 .46 .06 .30 .06 L .06 .06 J .06 .06 .32 .06 / a small ring on top of a round bowl that opens to the left
10D17 / G O .29 .76 .12 .12 M .29 .88 C .42 .90 .48 .94 .53 .94 C .61 .94 .62 .88 .62 .82 L .62 .46 C .62 .15 .51 .06 .24 .06 L .06 .06 J .06 .06 .29 .06 / a small ring at the upper left of a stem that bends to the left at its foot
10D18 / G M .69 .66 L .40 .66 C .25 .64 .17 .71 .17 .80 C .17 .90 .24 .94 .33 .94 C .45 .94 .47 .86 .47 .73 L .47 .42 C .47 .15 .36 .06 .07 .06 J .07 .06 .27 .06 / a small loop at the upper left of a stem that bends to the left at its foot, with a short bar to the right
10D19 / G M .32 .39 L .32 .29 C .32 .11 .21 .06 .06 .06 D .31 -.18 J .06 .06 .15 .06 / a short stem that bends to the left, with a dot below
10D1A / G M .65 .94 L .65 .29 C .65 .11 .58 .06 .46 .06 C .37 .06 .31 .06 .24 .12 M .06 .06 C .19 .06 .26 .13 .35 .22 L .87 .77 J .06 .06 .46 .06 / a tall stem crossed by a long slanting stroke
10D1B / G M .41 .94 L .41 .46 C .41 .15 .29 .06 .06 .06 M .41 .68 L .53 .68 C .65 .68 .66 .62 .66 .52 J .06 .06 .22 .06 / a tall stem that bends to the left at its foot, with a small hook at its upper right
10D1C / G M .47 .44 C .43 .40 .18 .37 .18 .54 C .18 .64 .23 .68 .32 .68 C .45 .68 .47 .57 .47 .44 C .47 .17 .36 .06 .06 .06 D .31 1.13 .9 D .18 .92 .9 D .45 .92 .9 J .06 .06 .27 .06 / like the digit 9 with a long foot to the left and three dots above
10D1D / G M .07 .06 L .46 .06 C .61 .06 .65 .15 .65 .22 C .65 .33 .59 .39 .48 .39 C .35 .39 .26 .24 .11 .06 J .07 .06 .47 .06 / a low round bowl that ends in a point at the left
10D1E / G M .32 .39 L .32 .29 C .32 .11 .22 .06 .06 .06 M .32 -.13 C .32 -.23 .26 -.26 .20 -.26 L .10 -.26 J .06 .06 .16 .06 / a short stem that bends to the left, with a hook below that opens to the left
10D1F / G M .06 .06 C .25 .06 .32 .13 .32 .29 L .32 .39 M .32 .29 C .32 .11 .42 .06 .53 .06 C .71 .06 .76 .15 .76 .29 L .76 .39 J .06 .06 .55 .06 / two low cups in a row
10D20 / G M .32 .39 L .32 .29 C .32 .11 .21 .06 .06 .06 M .28 -.13 C .28 -.23 .34 -.26 .41 -.26 L .52 -.26 J .06 .06 .16 .06 / a short stem that bends to the left, with a hook below that opens to the right
10D21 / G M .06 .06 L .44 .06 C .55 .06 .60 .14 .60 .21 C .60 .34 .50 .38 .37 .38 e 0+1 M .44 .39 C .52 .43 .55 .50 .55 .56 C .55 .65 .48 .68 .41 .68 C .30 .68 .24 .63 .24 .50 L .24 .06 J .06 .06 .44 .06 / like a small German ß on a bar
10D22 / G M .32 .39 L .32 .29 C .32 .11 .21 .06 .06 .06 J .06 .06 .16 .06 / a short stem that bends to the left
10D23 / G M .32 .39 L .32 .29 C .32 .11 .22 .06 .07 .06 D .31 .66 J .07 .06 .16 .06 / a short stem that bends to the left, with a dot above
10D30 / G O .30 .50 .24 .44 / a tall ring: the digit zero
10D31 / G M .06 .94 L .06 .06 / an upright: the digit one
10D32 / G M .31 .56 C .16 .53 .06 .61 .06 .75 C .06 .87 .16 .94 .26 .94 C .47 .94 .55 .81 .55 .59 C .55 .36 .50 .19 .42 .02 / like the digit 9 with an open ring: the digit two
10D33 / G M .60 .94 L .08 .94 C .41 .72 .64 .59 .64 .34 C .64 .14 .54 .06 .35 .06 C .16 .06 .06 .12 .06 .25 C .06 .41 .19 .46 .35 .46 / a flat top, a falling stroke and a round bowl that curls in: the digit three
10D34 / G M .43 .28 C .43 .13 .36 .06 .25 .06 C .11 .06 .06 .17 .06 .48 C .06 .75 .15 .87 .32 .87 C .52 .87 .69 .66 .71 .26 M .71 .94 L .71 .06 / a stem with an arch at its left whose foot curls in: the digit four
10D35 / G M .37 .94 C .15 .84 .06 .66 .06 .49 C .06 .17 .20 .06 .46 .06 L .71 .06 O .76 .77 .13 .12 M .89 .77 C .89 .53 .51 .53 .51 .06 / a large half ring open to the right with a small ring on a curved stem inside: the digit five
10D36 / G M .10 .94 L .65 .94 L .65 .44 C .65 .17 .54 .06 .33 .06 C .14 .06 .07 .17 .07 .28 C .07 .44 .16 .50 .31 .50 L .43 .50 / a flat top, a stem at the right and a round bowl that curls in: the digit six
10D37 / G M .20 .94 L .83 .94 L .32 .12 O .19 .17 .12 .11 M .32 .17 C .48 .06 .70 .02 .86 .15 / like Latin Z with a small ring at its lower left: the digit seven
10D38 / G M .06 .94 L .06 .06 M .34 .28 C .34 .13 .39 .06 .50 .06 C .65 .06 .70 .17 .70 .48 C .70 .75 .61 .87 .47 .87 C .24 .87 .08 .62 .06 .26 / a stem with an arch at its right whose foot curls in: the digit eight
10D39 / G M .43 .62 C .43 .50 .36 .43 .24 .43 C .13 .43 .06 .53 .06 .71 C .06 .86 .12 .94 .24 .94 C .36 .94 .43 .86 .43 .71 L .43 .06 L .71 .33 / like the digit 9 with a flag up to the right from its foot: the digit nine
""")
MARKS_ = {
    0x10D24: ("top", "M -.13 .04 L -.13 .33 M -.13 .22 C -.13 .12 .12 .1 .12 .32", "the sign for a high tone: like a small Greek μ above"),
    0x10D25: ("top", "M .06 .33 S -.08 .24 .03 .16 -.07 .04", "the sign for a falling tone: like a small s above"),
    0x10D26: ("top", "M -.18 .04 S -.06 .15 .06 .08 .18 .17", "the sign for a rising tone: a wave above"),
    0x10D27: ("top", "M -.17 .27 v -.085 .05 h 0 .16 L 0 .21 M 0 .16 v .085 .05 h .17 .2 L .17 .27", "the sign for a doubled consonant: like a small w above"),
}
ABOUT = "Hanifi Rohingya letters stand on a line that runs to the left, and join their neighbours along it, from right to left. Four signs stand above."
alphabet(globals(), FORMS, words=NOTES, bold=0.8, depth=0.35, marks=MARKS_)
METRICS = (1060, -330)
_l = [chr(u) for u in FORMS]
_words = " ".join("".join(_l[(i * a + b) % len(_l)] for a, b in ((1, 0), (7, 3), (5, 1), (3, 2))[:2 + i % 3]) for i in range(len(_l)))
_m = [chr(u) for u in MARKS_]; _c = [c for c in _l if c.isalpha()]; _words += " " + " ".join("".join(l + _m[(i * 3 + j) % len(_m)] for j, l in enumerate(_c[i:i + 3])) for i in range(0, 36, 2))
QA = dict(
    code="Rohg", ocr=None, letters=[c for c in _l if c not in "ꥒᨙᨚ᜕᜴ߺ"], words=_words, ref="𐴓", marks=_m, joined=False,
    trusted=["npm/noto-sans-hanifi-rohingya", "noto/NotoSansHanifiRohingya-Regular.ttf"], pointed=_words, room=(-400, 1330))
ACCEPTED = {"a sharp corner in bold, drawn like the corners of Arbux Sans's Z, N and M": "𐴈𐴒𐴳𐴹𐴜𐴦", "where two strokes meet": "𐴀𐴅𐴆𐴔𐴝𐴷𐴁𐴂𐴃𐴄𐴉𐴌𐴓𐴘𐴛𐴥𐴡", "where two strokes meet in a joined form": ["uni10D21.fina", "uni10D21.medi", "uni10D21.init"]}      # looked at zoomed in (qa_zoom.py)
