"""Arbux Gurung Khema: original drawings for Gurung, a language of Nepal and Sikkim. A preview until native readers approve it.

Letters that hang from a line along the top. Drawn with tools/alphabet.py. What every character must look like: docs/scripts/gurungkhema.txt.
"""
from alphabet import alphabet, table

SCRIPT = dict(tag="gukh", lang="gvr-Gukh", name="Gurung Khema")
GALLERY = ("South Asia", None, None)
FORMS, NOTES = table("""
16100 / G M .00 .95 L 1.15 .95 E J .00 .95 1.15 .95 M 1.00 .95 L 1.00 .06 M .38 .69 C .43 .73 .49 .74 .55 .74 C .74 .74 .94 .52 .99 .12 M .15 .61 C .22 .32 .35 .16 .52 .16 C .68 .16 .77 .28 .77 .48 C .77 .55 .75 .59 .73 .64 / a stem at the right, joined to a bowl that opens at the upper left
16101 / G M .00 .95 L .95 .95 E J .00 .95 .95 .95 M .49 .95 L .49 .27 C .49 .12 .43 .06 .32 .06 C .20 .06 .14 .13 .14 .27 C .14 .47 .25 .57 .48 .57 C .71 .57 .80 .47 .80 .28 L .80 .06 / a stem that turns into a ring at its left foot, with an arch to the right
16102 / G W .85 M .00 .95 L 1.23 .95 E J .00 .95 1.23 .95 M .49 .95 L .49 .27 C .49 .12 .43 .06 .32 .06 C .20 .06 .14 .13 .14 .27 C .14 .47 .25 .57 .48 .57 C .71 .57 .80 .47 .80 .28 L .80 .06 M 1.08 .95 L 1.08 .06 / a stem that turns into a ring at its left foot, with an arch and a stem to the right
16103 / G W .85 M .00 .95 L 1.03 .95 E J .00 .95 1.03 .95 M .18 .95 L .18 .67 C .25 .72 .31 .73 .38 .73 C .55 .73 .64 .64 .64 .52 C .64 .33 .51 .20 .32 .20 C .22 .20 .15 .26 .15 .34 C .15 .43 .22 .48 .31 .48 C .46 .48 .57 .33 .88 .06 M .88 .95 L .88 .06 / a bow with a ring at its lower left, joined to a stem at the right; a short stem at the upper left
16104 / G W .8 M .00 .95 L 1.29 .95 E J .00 .95 1.29 .95 M .18 .95 L .18 .67 C .25 .72 .31 .73 .38 .73 C .55 .73 .64 .64 .64 .52 C .64 .33 .51 .20 .32 .20 C .22 .20 .15 .26 .15 .34 C .15 .43 .22 .48 .31 .48 C .46 .48 .57 .33 .88 .06 M .88 .95 L .88 .06 M 1.14 .95 L 1.14 .06 / a bow with a ring at its lower left, joined to the first of two stems at the right; a short stem at the upper left
16105 / G W .85 M .00 .95 L 1.01 .95 E J .00 .95 1.01 .95 M .16 .95 L .16 .67 C .23 .72 .28 .73 .35 .73 C .50 .73 .58 .64 .58 .52 C .58 .33 .46 .20 .29 .20 C .20 .20 .14 .26 .14 .34 C .14 .43 .20 .48 .28 .48 C .42 .48 .52 .33 .72 .06 L .85 .25 / a bow with a ring at its lower left and a tick at the lower right; a short stem at the upper left
16106 / G W .85 M .00 .95 L 1.02 .95 E J .00 .95 1.02 .95 M .12 .65 C .17 .72 .26 .74 .35 .74 C .54 .74 .62 .65 .62 .52 C .62 .33 .49 .20 .31 .20 C .20 .20 .13 .26 .13 .34 C .13 .43 .20 .48 .29 .48 C .45 .48 .55 .33 .86 .06 M .86 .95 L .86 .06 / a bow with a ring at its lower left, joined to a stem at the right
16107 / G W .8 M .00 .95 L 1.28 .95 E J .00 .95 1.28 .95 M .12 .65 C .17 .72 .26 .74 .35 .74 C .54 .74 .62 .65 .62 .52 C .62 .33 .49 .20 .31 .20 C .20 .20 .13 .26 .13 .34 C .13 .43 .20 .48 .29 .48 C .45 .48 .55 .33 .86 .06 M .86 .95 L .86 .06 M 1.12 .95 L 1.12 .06 / a bow with a ring at its lower left, joined to the first of two stems at the right
16108 / G W .7 M .00 .95 L .93 .95 E J .00 .95 .93 .95 M .11 .76 C .16 .80 .22 .91 .28 .91 C .38 .91 .45 .83 .45 .72 C .45 .63 .34 .58 .18 .55 C .43 .55 .59 .48 .59 .32 C .59 .18 .51 .11 .35 .11 C .25 .11 .15 .16 .15 .25 C .15 .33 .22 .37 .29 .37 C .43 .37 .52 .25 .78 .06 M .78 .95 L .78 .06 / like the digit 3 whose foot closes in a ring, joined to a stem at the right
16109 / G W .7 M .00 .95 L 1.18 .95 E J .00 .95 1.18 .95 M .11 .76 C .16 .80 .22 .91 .28 .91 C .38 .91 .45 .83 .45 .72 C .45 .63 .34 .58 .18 .55 C .43 .55 .59 .48 .59 .32 C .59 .18 .51 .11 .35 .11 C .25 .11 .15 .16 .15 .25 C .15 .33 .22 .37 .29 .37 C .43 .37 .52 .25 .78 .06 M .78 .95 L .78 .06 M 1.03 .95 L 1.03 .06 / like the digit 3 whose foot closes in a ring, joined to the first of two stems at the right
1610A / G W .85 M .00 .95 L 1.09 .95 E J .00 .95 1.09 .95 M .20 .32 C .16 .41 .14 .52 .14 .61 C .14 .76 .20 .92 .31 .92 C .42 .92 .52 .70 .54 .44 C .56 .70 .66 .92 .76 .92 C .89 .92 .95 .72 .95 .59 C .95 .42 .88 .35 .88 .21 C .88 .12 .92 .06 .96 .06 / a round m close under the line, with a wavy right leg
1610B / G M .00 .95 L .95 .95 E J .00 .95 .95 .95 M .59 .95 L .59 .66 C .50 .70 .44 .71 .38 .71 C .21 .71 .13 .61 .13 .45 C .13 .28 .23 .22 .38 .22 C .46 .22 .50 .27 .57 .27 C .66 .27 .70 .19 .76 .06 / a bowl that opens to the right, hung on a short stem, with a foot to the lower right
1610C / G W .85 M .00 .95 L 1.22 .95 E J .00 .95 1.22 .95 M .65 .95 L .65 .66 C .55 .70 .48 .71 .42 .71 C .23 .71 .14 .61 .14 .45 C .14 .28 .25 .22 .42 .22 C .51 .22 .55 .27 .63 .27 C .72 .27 .75 .19 .81 .06 M 1.06 .95 L 1.06 .06 / a bowl that opens to the right, hung on a short stem, with a foot to the lower right and a stem at the right
1610D / G W .85 M .00 .95 L 1.07 .95 E J .00 .95 1.07 .95 M .63 .95 L .63 .66 C .54 .70 .48 .71 .42 .71 C .23 .71 .14 .61 .14 .45 C .14 .28 .25 .22 .42 .22 C .51 .22 .55 .27 .65 .27 C .75 .27 .80 .18 .92 .06 M .92 .95 L .92 .06 / a bowl hung on a short stem, whose foot joins a stem at the right
1610E / G W .8 M .00 .95 L 1.33 .95 E J .00 .95 1.33 .95 M .63 .95 L .63 .66 C .54 .70 .48 .71 .42 .71 C .23 .71 .14 .61 .14 .45 C .14 .28 .25 .22 .42 .22 C .51 .22 .55 .27 .65 .27 C .75 .27 .80 .18 .92 .06 M .92 .95 L .92 .06 M 1.18 .95 L 1.18 .06 / a bowl hung on a short stem, whose foot joins the first of two stems at the right
1610F / G W .75 M .00 .95 L .98 .95 E J .00 .95 .98 .95 M .14 .63 C .20 .60 .28 .59 .38 .59 C .54 .59 .62 .64 .62 .72 C .62 .80 .52 .91 .40 .91 C .23 .91 .14 .77 .14 .64 C .14 .47 .32 .38 .48 .33 C .66 .27 .78 .18 .83 .06 M .83 .45 L .83 .06 D .83 .68 .85 / a flat ring under the line that runs down in a wave to a short stem with a dot over it
16110 / G M .00 .95 L .93 .95 E J .00 .95 .93 .95 M .56 .95 L .11 .06 M .37 .56 L .72 .06 / a slanting stroke with a second leg to the right
16111 / G M .00 .95 L 1.17 .95 E J .00 .95 1.17 .95 M .60 .95 L .11 .06 M .39 .56 L .78 .06 M 1.02 .95 L 1.02 .06 / a slanting stroke with a second leg to the right, and a stem
16112 / G W .7 M .00 .95 L .95 .95 E J .00 .95 .95 .95 M .55 .95 L .55 .72 C .45 .74 .35 .75 .29 .75 C .18 .75 .13 .69 .13 .62 C .13 .53 .25 .52 .38 .51 C .54 .49 .62 .42 .62 .30 C .62 .15 .48 .08 .32 .08 C .20 .08 .12 .13 .12 .22 C .12 .29 .20 .34 .29 .34 C .46 .34 .62 .19 .80 .06 M .80 .95 L .80 .06 / a double bend hung on a short stem, whose foot closes in a ring and joins a stem at the right
16113 / G W .7 M .00 .95 L 1.22 .95 E J .00 .95 1.22 .95 M .55 .95 L .55 .72 C .45 .74 .35 .75 .29 .75 C .18 .75 .13 .69 .13 .62 C .13 .53 .25 .52 .38 .51 C .54 .49 .62 .42 .62 .30 C .62 .15 .48 .08 .32 .08 C .20 .08 .12 .13 .12 .22 C .12 .29 .20 .34 .29 .34 C .46 .34 .62 .19 .80 .06 M .80 .95 L .80 .06 M 1.06 .95 L 1.06 .06 / a double bend hung on a short stem, whose foot closes in a ring and joins the first of two stems at the right
16114 / G M .00 .95 L 1.01 .95 E J .00 .95 1.01 .95 M .50 .95 L .50 .06 M .11 .30 C .17 .15 .31 .06 .50 .06 C .69 .06 .85 .15 .90 .30 / a stem on a wide cup, like an anchor
16115 / G M .00 .95 L .84 .95 E J .00 .95 .84 .95 M .15 .95 L .15 .31 O .43 .32 .28 .27 / a stem with a ring at its foot, like b
16116 / G M .00 .95 L 1.08 .95 E J .00 .95 1.08 .95 M .15 .95 L .15 .31 O .43 .32 .28 .27 M .92 .95 L .92 .06 / a stem with a ring at its foot, like b, and a second stem
16117 / G W .75 M .00 .95 L .98 .95 E J .00 .95 .98 .95 M .14 .63 C .20 .60 .28 .59 .38 .59 C .54 .59 .62 .64 .62 .72 C .62 .80 .52 .91 .40 .91 C .23 .91 .14 .77 .14 .64 C .14 .47 .32 .38 .48 .33 C .66 .27 .78 .18 .83 .06 M .83 .95 L .83 .06 / a flat ring under the line that runs down in a wave to a stem
16118 / G W .75 M .00 .95 L 1.25 .95 E J .00 .95 1.25 .95 M .14 .59 C .20 .56 .28 .55 .38 .55 C .54 .55 .62 .60 .62 .68 C .62 .76 .52 .91 .40 .91 C .23 .91 .14 .73 .14 .61 C .14 .45 .32 .38 .48 .33 C .66 .27 .78 .18 .83 .06 M .83 .95 L .83 .06 M 1.09 .95 L 1.09 .06 / a flat ring under the line that runs down in a wave to the first of two stems
16119 / G M .00 .95 L .95 .95 E J .00 .95 .95 .95 M .81 .95 L .12 .06 M .12 .95 L .47 .50 / like y, hung from the line
1611A / G M .00 .95 L .90 .95 E J .00 .95 .90 .95 M .15 .95 L .15 .49 C .43 .48 .66 .32 .75 .06 M .75 .47 L .75 .06 D .75 .70 .9 / a stem that swings down to a short stem with a dot over it
1611B / G M .00 .95 L .95 .95 E J .00 .95 .95 .95 M .27 .95 L .27 .52 M .09 .40 C .14 .48 .20 .52 .27 .52 C .45 .52 .60 .32 .78 .06 / a short stem over a stroke that bends down to the right
1611C / G W .85 M .00 .95 L 1.14 .95 E J .00 .95 1.14 .95 M .15 .95 L .15 .33 C .15 .15 .22 .06 .32 .06 C .45 .06 .49 .19 .49 .55 C .49 .19 .55 .06 .68 .06 C .86 .06 .98 .24 .98 .47 C .98 .61 .94 .68 .85 .68 C .77 .68 .72 .61 .72 .48 C .72 .30 .85 .16 1.03 .06 / like w, whose right end loops round and crosses itself
1611D / G W .7 M .00 .95 L .95 .95 E J .00 .95 .95 .95 M .10 .76 C .15 .80 .20 .91 .25 .91 C .35 .91 .41 .78 .41 .72 C .41 .63 .31 .58 .16 .55 C .39 .55 .54 .48 .54 .32 C .54 .18 .46 .11 .32 .11 C .23 .11 .14 .16 .14 .25 C .14 .33 .20 .37 .26 .37 C .39 .37 .47 .25 .65 .06 L .77 .24 / like the digit 3 whose foot closes in a ring, with a tick at the lower right
16130 / G O .34 .49 .28 .45 / the digit zero: a tall ring
16131 / G M .18 .98 C .09 .87 .05 .79 .05 .72 C .05 .58 .25 .45 .25 .27 C .25 .16 .15 .08 .08 .06 b 0+1 D .18 1.17 / the digit one: a wavy stroke with a dot above
16132 / G M .63 .81 C .57 .88 .49 .93 .38 .93 C .18 .93 .06 .73 .06 .49 C .06 .24 .18 .06 .38 .06 C .49 .06 .57 .08 .63 .16 / the digit two: like C
16133 / G M .03 .81 C .09 .88 .17 .93 .28 .93 C .49 .93 .62 .73 .62 .49 C .62 .24 .49 .06 .28 .06 C .17 .06 .09 .08 .03 .16 / the digit three: like C in a mirror
16134 / G M .05 1.00 L .05 .35 C .05 .15 .15 .06 .33 .06 C .51 .06 .61 .15 .61 .35 L .61 1.00 / the digit four: like U
16135 / G M .05 .06 L .05 .64 C .05 .85 .15 .95 .33 .95 C .51 .95 .61 .85 .61 .64 L .61 .06 / the digit five: like U upside down
16136 / G M .62 .83 C .55 .92 .46 .95 .32 .95 C .15 .95 .06 .87 .06 .75 C .06 .58 .25 .53 .38 .47 C .54 .40 .61 .33 .61 .22 C .61 .10 .49 .06 .34 .06 C .20 .06 .11 .08 .04 .18 / the digit six: like S
16137 / G M .03 1.00 L .03 .35 C .03 .15 .15 .06 .33 .06 C .51 .06 .63 .15 .63 .35 L .63 1.00 D .33 .92 / the digit seven: like U with a dot in its mouth
16138 / G M .03 .06 L .03 .64 C .03 .85 .15 .95 .33 .95 C .51 .95 .63 .85 .63 .64 L .63 .06 D .33 .08 / the digit eight: like U upside down with a dot in its mouth
16139 / G M .05 1.00 L .05 .27 C .05 .12 .09 .06 .17 .06 C .26 .06 .29 .15 .30 .37 C .31 .15 .34 .06 .43 .06 C .51 .06 .56 .12 .56 .27 L .56 .73 C .56 .88 .61 .95 .72 .96 / the digit nine: like w, narrow, with a tall right side that bends to the right
1612A / G M .00 .95 L .28 .95 E Q J .00 .95 .28 .95 M .14 .95 L .14 -.25 C .42 -.26 .62 -.29 .82 -.35 / the sign for y after a consonant: a stem with a tail to the right below the line
1612B / G M .00 .95 L .28 .95 E Q J .00 .95 .28 .95 M .14 .95 L .14 -.25 L .53 -.26 C .70 -.27 .79 -.32 .79 -.40 C .79 -.48 .72 -.50 .62 -.48 / the sign for v after a consonant: a stem with a hooked tail to the right below the line
1612C / G W .65 M .00 .95 L .40 .95 E J .00 .95 .40 .95 O .20 .62 .14 .14 O .20 .16 .14 .14 / the sign for h after a consonant: two small rings, one above the other
""")
MARKS_ = {
    0x1611E: ("top", "M -.38 .14 L .38 .14", "the vowel aa: a second line above the first"),
    0x1611F: ("top", "O 0 .22 .11 .12", "the vowel i: a ring above the line"),
    0x16120: ("top", "O -.21 .22 .11 .12 O .21 .22 .11 .12", "the vowel ii: two rings above the line"),
    0x16121: ("top", "M -.38 .14 L .38 .14 M -.38 .36 L .38 .36", "the vowel u: two more lines above the first"),
    0x16122: ("top", "M -.38 .14 L .38 .14 M -.38 .36 L .38 .36 L .38 .64", "the vowel uu: two more lines above the first, the upper one with a stroke up at its right end"),
    0x16123: ("top", "M -.38 .14 L .38 .14 O 0 .43 .11 .12", "the vowel e: a second line with a ring on it"),
    0x16124: ("top", "M -.38 .14 L .38 .14 L .38 .46 O 0 .43 .11 .12", "the vowel ee: a second line with a ring on it and a stroke up at its right end"),
    0x16125: ("top", "M -.38 .14 L .38 .14 O -.21 .43 .11 .12 O .21 .43 .11 .12", "the vowel ai: a second line with two rings on it"),
    0x16126: ("top", "M -.38 .14 L .38 .14 M -.38 .36 L .38 .36 O 0 .65 .11 .12", "the vowel o: two more lines with a ring on the upper one"),
    0x16127: ("top", "M -.38 .14 L .38 .14 M -.38 .36 L .38 .36 L .38 .68 O 0 .65 .11 .12", "the vowel oo: two more lines, the upper one with a ring on it and a stroke up at its right end"),
    0x16128: ("top", "M -.38 .14 L .38 .14 M -.38 .36 L .38 .36 O -.21 .65 .11 .12 O .21 .65 .11 .12", "the vowel au: two more lines with two rings on the upper one"),
    0x16129: ("top", "M -.38 .14 L .38 .14 L .38 .46", "the sign that makes a vowel long: a second line with a stroke up at its right end"),
    0x1612D: ("top", "M -.22 .3 L 0 .08 L .22 .3", "the nasal sign: a small v above the line"),
    0x1612E: ("bot", "M -.22 -.3 L 0 -.08 L .22 -.3", "the sign for r after a consonant: a roof below"),
    0x1612F: ("bot", "M -.1 -.06 L .13 -.24", "the sign that takes the vowel away: a falling stroke below"),
}
ABOUT = "Gurung Khema letters hang from a line that runs along the top of the whole word, and are as tall as capitals. Vowel signs stand above the line."
alphabet(globals(), FORMS, words=NOTES, bold=0.85, high=0.98, depth=0.35, marks=MARKS_, pairs=lambda a, b: False, always=tuple(u for u, t in FORMS.items() if "J " in t))
METRICS = (1610, -480)
_l = [chr(u) for u in FORMS]
_words = " ".join("".join(_l[(i * a + b) % len(_l)] for a, b in ((1, 0), (7, 3), (5, 1), (3, 2))[:2 + i % 3]) for i in range(len(_l)))
_m = [chr(u) for u in MARKS_]; _c = [chr(u) for u in range(0x16101, 0x1611E)]; _words += " " + " ".join(l + m for l in _c for m in _m)
QA = dict(
    code="Gukh", ocr=None, letters=[c for c in _l if c not in "𖄪𖄫𖄬"], words=_words, ref="𖄕", marks=_m, joined=False,
    trusted=["npm/noto-sans-gurung-khema"], pointed=_words, room=(-800, 1930), hanging=True)
ACCEPTED = {"where a thin or bold stroke meets the foot of a stem": "𖄀𖄊𖄏𖄗𖄘", "a sharp corner in bold, drawn like the corners of Arbux Sans's Z, N and M": "𖄋𖄌", "where two strokes meet": "𖄃𖄄𖄆𖄇𖄈𖄉𖄍𖄎𖄒𖄓"}      # looked at zoomed in (qa_zoom.py)
