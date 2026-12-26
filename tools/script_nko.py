"""Arbux NKo: original drawings for the Manding languages of West Africa. A preview until native readers approve it.

Upright letters that stand on one line and join. Drawn with tools/alphabet.py. What every character must look like: docs/scripts/nko.txt.
"""
from alphabet import alphabet, table

FORMS, NOTES = table("""
7C0 / G O .30 .50 .24 .44 / a tall ring, like the digit 0
7C1 / G M .26 .94 L .26 .06 M .06 .06 L .49 .06 M .28 .94 L .52 .62 / a stem on a bar with a flag that falls to the right from its top
7C2 / G M .07 .94 L .07 .06 M .44 .94 L .44 .58 L .07 .58 / like the digit 4 turned round
7C3 / G M .31 .94 L .31 .06 L .06 .06 M .06 .46 L .31 .46 / a stem with two bars to the left, in the middle and at its foot
7C4 / G M .35 .94 L .35 .53 L .06 .53 L .06 .06 L .35 .06 / a square bend, like the digit 2 with a straight top
7C5 / G M .06 .94 L .06 .06 M .06 .53 L .34 .53 / a stem with a short bar to the right in the middle
7C6 / G M .06 .94 L .06 .53 L .39 .53 L .39 .06 / a short stem that steps to the right into another
7C7 / G M .07 .94 L .07 .06 L .49 .71 / like a narrow Latin V with an upright left side
7C8 / G M .06 .94 L .06 .06 L .48 .68 L .06 .68 / a stem with a triangle at its right that points down
7C9 / G O .26 .78 .20 .17 M .26 .61 L .26 .06 / a ring on a stem
7CA / G M .06 .94 L .06 .06 J .06 .06 .06 .06 / one upright
7CB / G O .36 .37 .30 .32 J .36 .06 .36 .06 / a wide ring, like Latin o
7CC / G M .05 .94 L .29 .50 L .54 .94 M .29 .50 L .29 .06 J .29 .06 .29 .06 / like Latin Y
7CD / G M .07 .06 L .39 .66 L .71 .06 J .07 .06 .71 .06 / a roof, like Latin v upside down
7CE / G M .06 .66 L .06 .06 L .52 .06 L .52 .66 J .06 .06 .52 .06 / a square cup, like Latin u with corners
7CF / G M .06 .66 L .51 .66 L .51 .06 L .06 .06 J .06 .06 .51 .06 / a square bracket that opens to the left
7D0 / G O .36 .71 .30 .23 M .36 .48 L .36 .06 M .13 .06 L .60 .06 J .13 .06 .60 .06 / a ring on a stem that stands on a bar
7D1 / G M .06 .06 L .53 .06 M .37 .88 L .29 .57 J .06 .06 .53 .06 / a bar on the line with a short leaning stroke above it
7D2 / G M .41 .40 L .41 .75 v .23 .94 h .06 .76 v .25 .58 L .71 .58 L .71 .06 J .71 .06 .71 .06 / a small loop at the upper left, whose bar turns down into a stem
7D3 / G M .32 .94 L .06 .94 L .06 .06 M .06 .55 L .32 .55 J .06 .06 .06 .06 / like Latin F
7D4 / G M .06 .94 L .31 .94 L .31 .06 M .06 .55 L .31 .55 J .31 .06 .31 .06 / like Latin F turned round
7D5 / G M .06 .94 L .06 .06 L .28 .06 h .51 .30 v .28 .54 L .06 .54 J .06 .06 .28 .06 / like Latin b
7D6 / G M .50 .94 L .09 .94 C .30 .77 .41 .51 .41 .25 L .41 .06 J .41 .06 .41 .06 / a flat top and a curved stroke that falls from its left end
7D7 / G M .05 .61 L .27 .92 M .29 .94 L .29 .06 J .29 .06 .29 .06 / like the digit 1
7D8 / G M .39 .37 v .23 .60 h .07 .37 L .07 .06 L .80 .06 L .80 .37 C .80 .57 .73 .67 .60 .67 C .49 .67 .39 .57 .39 .37 L .39 .06 J .07 .06 .80 .06 / two arches on a bar, like a round Latin m that is closed below
7D9 / G M .22 .94 L .22 .06 M .06 .67 L .38 .67 J .22 .06 .22 .06 / like Latin t without its hook
7DA / G M .22 .94 L .22 .06 L .58 .06 L .58 .94 M .06 .67 L .74 .67 J .22 .06 .58 .06 / two uprights joined at the foot and crossed by a bar
7DB / G M .06 .06 L .68 .06 L .68 .67 R .06 .67 .18 L .06 .06 J .06 .06 .68 .06 / a box with one round corner at the upper left
7DC / G M .07 .94 L .63 .94 L .36 .06 Z J .36 .06 .36 .06 / a triangle that points down
7DD / G M .07 .06 L .07 .41 v .23 .59 L .60 .59 h .78 .76 v .61 .94 h .45 .76 L .45 .23 v .28 .06 L .07 .06 J .07 .06 .28 .06 / a round box at the left with a small loop at its upper right, in one stroke
7DE / G M .47 .94 L .47 .06 M .06 .85 L .06 .46 M .06 .67 L .47 .67 J .47 .06 .47 .06 / a tall stem joined by a bar to a short upright at its left
7DF / G M .42 .06 L .42 .76 v .25 .94 h .06 .76 v .26 .55 L .63 .55 J .42 .06 .42 .06 / a loop at the upper left of a stem, whose end crosses the stem
7E0 / G M .06 .94 L .52 .94 M .29 .94 L .29 .06 J .29 .06 .29 .06 / like Latin T
7E1 / G M .06 .06 L .35 .94 L .64 .06 Z J .06 .06 .64 .06 / a triangle, like Greek Δ
7E2 / G M .06 .94 L .32 .94 L .32 .67 O .32 .51 .21 .17 M .32 .35 L .32 .06 J .32 .06 .32 .06 / a stem with a ring in its middle and a bar to the left at its top
7E3 / G M .07 .63 L .07 .73 v .24 .94 L .47 .94 L .47 .06 J .47 .06 .47 .06 / a tall stem whose top bends to the left and down
7E4 / G M .06 .94 L .06 .52 M .06 .73 L .47 .73 L .47 .06 J .47 .06 .47 .06 / a short upright joined by a bar to a stem at its right
7E5 / G M .06 .94 L .42 .94 L .42 .06 L .06 .06 L .06 .36 v .24 .55 L .42 .55 J .06 .06 .42 .06 / like a square Latin a
7E6 / G M .27 .94 L .27 .68 O .27 .51 .21 .17 M .27 .35 L .27 .06 J .27 .06 .27 .06 / a stem with a ring in its middle
7E7 / G M .06 .94 L .54 .94 M .30 .94 L .30 .68 O .30 .51 .21 .17 M .30 .35 L .30 .06 J .30 .06 .30 .06 / a stem with a ring in its middle and a bar at its top
7E8 / G M .06 .06 L .31 .06 M .46 .34 L .12 -.30 C .28 -.35 .44 -.24 .47 -.12 J .06 .06 .31 .06 / a leaning stroke through the line that hooks to the right below it, with a short bar to the left
7E9 / G M .06 .06 L .31 .06 M .46 .34 L .12 -.30 C .28 -.35 .45 -.27 .45 -.14 C .45 -.07 .37 -.05 .25 -.05 J .06 .06 .31 .06 / a leaning stroke through the line with a small bowl at its foot, and a short bar to the left
7EA / G M .22 .40 L .22 -.32 M .06 .06 L .38 .06 J .06 .06 .38 .06 / a small cross that hangs through the line
7F4 / G F .05 .94 .20 .94 .08 .51 .01 .51 / a short leaning wedge high up, wide at the top
7F5 / G F .14 .94 .21 .94 .16 .51 -.00 .51 / a short leaning wedge high up, wide at the foot
7F6 / G O .36 .74 .22 .20 M .59 .74 C .59 .44 .28 .25 .08 .06 L .60 .06 / like the digit 2 with a closed ring at its top
7F7 / G M .45 .49 S .32 .71 .59 .96 .86 .71 .73 .49 M .73 .49 C .97 .53 1.13 .44 1.13 .26 C 1.13 .06 1.01 -.00 .85 -.00 C .70 -.00 .59 .06 .59 .24 M .59 .24 C .59 .06 .48 -.00 .33 -.00 C .17 -.00 .06 .06 .06 .26 C .06 .44 .21 .53 .45 .49 D .59 .71 D .33 .25 D .85 .25 / a trefoil outline with a dot in each leaf
7F8 / G M .06 .06 L .47 .06 D .27 .60 / a bar on the line with a dot above it: the comma
7F9 / G M .07 .79 L .47 .79 D .27 .42 D .27 .06 / a bar with two dots below it, one under the other: the exclamation mark
7FA / G M .17 .06 L .52 .06 J .17 .06 .52 .06 / a bar on the line that makes a join longer
7FE / G M .40 1.10 v .23 1.27 h .06 1.10 L .06 .78 L .80 .78 L .80 1.10 C .80 1.22 .74 1.30 .60 1.30 C .49 1.30 .40 1.24 .40 1.10 L .40 .06 M .24 .38 L .56 .38 / two arches on a bar, on a stem that is crossed lower down
7FF / G M .13 1.00 L .13 .06 L .34 .06 h .58 .30 v .34 .55 L .13 .55 M .01 .79 L .38 .79 / like Latin b with a bar across its stem
""")
MARKS_ = {
    0x7EB: ("top", "M -.16 .05 L .16 .05", "a tone sign: a bar above"),
    0x7EC: ("top", "M -.17 .03 S -.06 .14 .06 .03 .17 .14", "a tone sign: a wave above that ends high"),
    0x7ED: ("top", "D 0 .07", "a tone sign: a dot above"),
    0x7EE: ("top", "M -.17 .03 L 0 .25 L .17 .03", "a tone sign: a roof above"),
    0x7EF: ("top", "M -.16 .05 L .16 .05 L .02 .26", "a tone sign: a bar above with a barb up at its right end"),
    0x7F0: ("top", "M -.17 .14 S -.06 .03 .06 .14 .17 .03", "a tone sign: a wave above that ends low"),
    0x7F1: ("top", "M .16 .05 L -.16 .05 L -.02 .26", "a tone sign: a bar above with a barb up at its left end"),
    0x7F2: ("bot", "D 0 -.08", "the sign for a nasal vowel: a dot below"),
    0x7F3: ("top", "D -.18 .07 D .18 .07", "a sign for foreign sounds: two dots above"),
    0x7FD: ("bot", "M -.3 -.2 L -.3 -.05 L .3 -.05 L .3 -.2", "an abbreviation sign: a flat bracket below"),
}
ABOUT = "N’Ko letters are plain uprights, rings and boxes on capital height, written from right to left. Neighbouring letters join along the line. Tone signs stand above."
alphabet(globals(), FORMS, words=NOTES, bold=0.85, depth=0.35, marks=MARKS_, always=(0x7FA,))
METRICS = (1060, -410)
_l = [chr(u) for u in FORMS]
_words = " ".join("".join(_l[(i * a + b) % len(_l)] for a, b in ((1, 0), (7, 3), (5, 1), (3, 2))[:2 + i % 3]) for i in range(len(_l)))
_m = [chr(u) for u in MARKS_]; _c = [c for c in _l if c.isalpha()]; _words += " " + " ".join("".join(l + _m[(i * 3 + j) % len(_m)] for j, l in enumerate(_c[i:i + 3])) for i in range(0, 26, 2))
QA = dict(
    code="Nkoo", ocr=None, letters=[c for c in _l if c not in "ꥒᨙᨚ᜕᜴ߺ"], words=_words, ref="ߊ", marks=_m, joined=False,
    trusted=["npm/noto-sans-nko", "noto/NotoSansNKo-Regular.ttf"], pointed=_words, room=(-560, 1330), touch="ߺ")
ACCEPTED = {"a sharp corner in bold, drawn like the corners of Arbux Sans's Z, N and M": "߇߈ߖߜߡ߶߯߱", "where two strokes meet": "ߢߦߧߋ߬߰"}      # looked at zoomed in (qa_zoom.py)
