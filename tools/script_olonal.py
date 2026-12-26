"""Arbux Ol Onal: original drawings for the script Mahendra Nath Sardar made in the 1980s for Bhumij in eastern India. A preview until native readers approve it.

Big round bows with hooks and strokes inside. Drawn with tools/alphabet.py. What every character must look like: docs/scripts/olonal.txt.
"""
from alphabet import alphabet, table

SCRIPT = dict(tag="onao", lang="unr-Onao", name="Ol Onal")
GALLERY = ("South Asia", None, None)
FORMS, NOTES = table("""
1E5D0 / G O .32 .50 .27 .45 M .83 .00 L .83 .96 C .74 .75 .57 .62 .42 .62 C .28 .62 .22 .70 .22 .79 C .22 .88 .25 .95 .32 .95 / a tall ring with a loop inside its top that runs up to a stem at the right
1E5D1 / G M .19 .81 C .19 .90 .28 .95 .38 .95 C .62 .95 .73 .76 .73 .50 C .73 .22 .60 .05 .37 .05 C .17 .05 .05 .21 .05 .39 C .05 .53 .12 .61 .20 .61 C .31 .61 .36 .50 .37 .33 L .74 1.04 / a big bow that closes at the lower left, with a long slanting stroke inside that rises to the upper right
1E5D2 / G M .42 .05 L .42 .56 C .34 .47 .26 .44 .20 .45 C .09 .48 .08 .61 .09 .70 C .12 .87 .23 .95 .38 .95 C .62 .95 .73 .76 .73 .50 C .73 .22 .60 .05 .38 .05 C .17 .05 .05 .21 .05 .38 C .05 .48 .08 .55 .12 .58 M .50 .67 L .75 .93 b 0+2 / a tall ring with a hook and a stem inside, and a slanting tick across its upper right
1E5D3 / G M .19 .81 C .19 .90 .28 .95 .38 .95 C .62 .95 .73 .76 .73 .50 C .73 .22 .60 .05 .37 .05 C .15 .05 .05 .21 .05 .39 C .05 .53 .11 .59 .18 .59 C .26 .59 .29 .52 .31 .39 L .35 .72 M .49 .30 L .55 .62 e 0+1 / a big bow with a hook at the left and two short leaning strokes inside
1E5D4 / G M .19 .81 C .19 .90 .28 .95 .38 .95 C .62 .95 .73 .76 .73 .50 C .73 .22 .60 .05 .37 .05 C .15 .05 .05 .21 .05 .39 C .05 .56 .11 .64 .17 .64 C .25 .64 .28 .56 .28 .33 C .28 .56 .32 .64 .40 .64 C .48 .64 .51 .56 .51 .33 / a big bow with two small arches inside, like a letter m
1E5D5 / G M .22 .75 C .20 .88 .28 .95 .38 .95 C .57 .95 .70 .84 .70 .58 L .69 .36 C .62 .52 .49 .58 .35 .58 C .15 .58 .05 .47 .05 .33 C .05 .15 .17 .05 .38 .05 C .55 .05 .68 .10 .74 .18 / a hook at the top that turns back into a wide curve open at the right
1E5D6 / G O .32 .50 .27 .45 M .83 .00 L .83 .96 C .74 .75 .57 .62 .42 .62 C .28 .62 .22 .70 .22 .79 C .22 .88 .25 .95 .32 .95 M 1.06 .98 L 1.06 .00 / a tall ring with a loop inside its top that runs up to a stem, and a second stem at the right
1E5D7 / G M .29 .99 C .12 .84 .05 .62 .05 .41 C .05 .19 .14 .05 .25 .05 C .35 .05 .39 .16 .39 .39 C .39 .16 .45 .05 .55 .05 C .69 .05 .74 .21 .74 .50 C .74 .79 .68 .93 .55 .93 C .48 .93 .43 .87 .43 .78 C .43 .69 .49 .63 .60 .63 C .75 .63 .88 .78 .97 .98 L .97 .00 / a double bowl whose right side loops at the top and runs up to a stem
1E5D8 / G M .28 .30 L .28 .65 L .53 .65 L .53 .48 C .53 .39 .57 .35 .63 .35 C .71 .35 .73 .42 .73 .52 C .73 .78 .63 .95 .40 .95 C .17 .95 .05 .76 .05 .50 C .05 .22 .17 .05 .40 .05 C .52 .05 .62 .10 .66 .16 / like the at sign, with a square arch inside
1E5D9 / G W .6 M .34 .46 L .55 .72 C .50 .56 .50 .35 .61 .35 C .71 .35 .74 .45 .74 .56 C .74 .81 .62 .95 .40 .95 C .17 .95 .05 .76 .05 .50 C .05 .22 .17 .05 .40 .05 C .52 .05 .62 .10 .66 .16 b 0+1 e 0+2 M .00 .02 L .22 .27 / like the at sign, with a slanting stroke inside and a tick across its lower left
1E5DA / G M .00 .94 L .42 .94 L .42 .42 M .67 .99 L .67 .48 C .58 .59 .46 .64 .34 .64 C .15 .64 .05 .52 .05 .35 C .05 .15 .17 .05 .38 .05 C .55 .05 .68 .10 .74 .18 / a wide curve open at the right with a stem at its upper right, and a bar with a short stem at the top left
1E5DB / G M .66 .84 C .58 .65 .45 .60 .32 .60 C .20 .60 .13 .68 .13 .78 C .13 .89 .20 .95 .31 .95 C .49 .95 .60 .78 .60 .48 C .60 .21 .49 .05 .31 .05 C .14 .05 .05 .19 .05 .41 C .05 .56 .09 .65 .17 .68 M .60 .44 L .75 .44 L .75 .00 / a tall ring with a loop across its top, and a step down at the right
1E5DC / G M .19 .81 C .19 .90 .28 .95 .38 .95 C .62 .95 .73 .76 .73 .50 C .73 .22 .60 .05 .37 .05 C .15 .05 .05 .21 .05 .39 C .05 .53 .12 .58 .20 .58 C .28 .58 .34 .52 .37 .28 L .37 .64 M .52 .65 L .77 .95 b 0+2 / a big bow with a hook and a short stem inside, and a slanting tick across its upper right
1E5DD / G O .39 .50 .34 .45 M .10 .72 L .40 .42 L .68 .72 / a tall ring with a letter V hanging in it
1E5DE / G W 0.9 M .23 .32 L .48 .72 L .71 .33 C .73 .41 .73 .45 .73 .53 C .73 .79 .62 .95 .40 .95 C .17 .95 .05 .76 .05 .50 C .05 .22 .17 .05 .40 .05 C .52 .05 .62 .10 .66 .16 b 0+2 / like the at sign, with a roof inside
1E5DF / G M .60 .84 C .55 .92 .49 .95 .40 .95 C .17 .95 .05 .76 .05 .50 C .05 .22 .17 .05 .40 .05 C .60 .05 .72 .15 .72 .28 C .72 .38 .66 .42 .58 .42 C .52 .42 .48 .39 .42 .32 L .72 .64 C .62 .58 .52 .58 .46 .62 C .40 .66 .38 .72 .42 .78 / a big curve open at the right whose foot turns up into a shape like the digit 3
1E5E0 / G M .02 .50 C .12 .53 .23 .58 .32 .64 C .25 .53 .22 .42 .22 .32 C .22 .15 .29 .05 .40 .05 C .51 .05 .57 .16 .58 .39 C .58 .16 .65 .05 .75 .05 C .88 .05 .93 .21 .93 .45 C .93 .78 .82 .95 .63 .95 C .58 .95 .55 .94 .51 .91 M .71 .64 L .95 .93 / a double bowl with a wave at the left, whose right side swings over the top, with a tick across it
1E5E1 / G M .02 .02 L .26 .38 L .48 .02 C .57 .19 .60 .35 .60 .55 C .60 .79 .51 .95 .34 .95 C .20 .95 .12 .87 .12 .76 C .12 .65 .22 .59 .34 .59 C .57 .59 .74 .76 .83 .96 L .83 .00 / a loop at the top that runs up to a stem at the right, over a roof on the line
1E5E2 / G M .06 .19 C .12 .10 .23 .05 .35 .05 C .60 .05 .72 .22 .72 .50 C .72 .78 .60 .95 .37 .95 C .17 .95 .05 .78 .05 .56 C .05 .44 .09 .38 .17 .38 C .26 .38 .32 .47 .34 .64 L .28 .30 M .51 .65 L .75 .95 b 0+2 / a big bow open at the lower left, with a hook inside and a slanting tick across its upper right
1E5E3 / G W .7 M .15 .94 L .48 .94 L .48 .52 C .42 .61 .34 .64 .26 .64 C .12 .64 .05 .52 .05 .35 C .05 .16 .12 .05 .23 .05 C .34 .05 .39 .13 .40 .31 C .41 .13 .46 .05 .56 .05 C .69 .05 .75 .21 .75 .41 C .75 .53 .74 .64 .69 .73 / a double bowl whose left side runs up to a stem with a bar at the top
1E5E4 / G M .19 .81 C .19 .90 .28 .95 .38 .95 C .62 .95 .73 .76 .73 .50 C .73 .22 .60 .05 .45 .05 C .32 .05 .26 .15 .26 .27 C .26 .33 .28 .38 .31 .45 L .05 .45 L .05 .00 / a big bow whose foot turns up into a square step at the left
1E5E5 / G M .29 .98 C .12 .82 .05 .61 .05 .41 C .05 .19 .14 .05 .25 .05 C .35 .05 .39 .15 .39 .27 L .37 .45 L .60 .45 L .58 .27 C .58 .15 .62 .05 .71 .05 C .83 .05 .88 .19 .88 .41 C .88 .61 .82 .82 .65 .98 / a double bowl open at the top, with a flat bar in the middle
1E5E6 / G M .05 .00 L .05 .45 L .31 .45 C .28 .38 .27 .32 .27 .25 C .27 .13 .34 .05 .45 .05 C .63 .05 .73 .22 .73 .50 C .73 .78 .62 .95 .38 .95 C .26 .95 .18 .88 .18 .79 C .18 .68 .28 .63 .40 .63 C .57 .63 .71 .70 .78 .82 / a big bow with a loop at the top, whose foot turns up into a square step at the left
1E5E7 / G M .68 .98 L .45 .62 L .20 .98 C .09 .84 .05 .68 .05 .50 C .05 .22 .17 .05 .38 .05 C .54 .05 .63 .12 .68 .22 / a big curve open at the right with a letter V at its top
1E5E8 / G W .55 M .37 .51 L .55 .72 C .50 .63 .50 .48 .62 .48 C .71 .48 .74 .54 .74 .62 C .72 .83 .62 .95 .40 .95 C .17 .95 .05 .76 .05 .50 C .05 .22 .17 .05 .40 .05 C .55 .05 .65 .10 .65 .19 C .65 .26 .60 .30 .53 .30 C .45 .30 .41 .25 .41 .17 C .41 .08 .49 .02 .59 -.08 b 0+1 / like the at sign, with a slanting stroke inside and a small loop at the foot
1E5E9 / G M .22 .75 C .20 .88 .28 .95 .38 .95 C .57 .95 .70 .84 .70 .58 L .69 .36 C .62 .52 .49 .58 .35 .58 C .15 .58 .05 .47 .05 .33 C .05 .15 .17 .05 .38 .05 C .55 .05 .68 .10 .74 .18 M .49 .67 L .77 .98 b 0+2 / a hook at the top that turns back into a wide curve open at the right, with a slanting tick across its upper right
1E5EA / G W .55 M .19 .81 C .19 .90 .28 .95 .38 .95 C .62 .95 .73 .76 .73 .50 C .73 .22 .60 .05 .37 .05 C .15 .05 .05 .21 .05 .39 C .05 .53 .14 .61 .23 .61 C .33 .61 .37 .56 .37 .50 C .37 .42 .31 .36 .23 .36 L .54 .36 / a big bow with a shape like the digit 2 inside
1E5EB / G W .55 M .20 .80 C .20 .90 .26 .95 .35 .95 C .45 .95 .48 .87 .48 .75 L .48 .52 C .42 .61 .34 .64 .26 .64 C .12 .64 .05 .52 .05 .35 C .05 .16 .12 .05 .23 .05 C .34 .05 .39 .13 .40 .31 C .41 .13 .46 .05 .56 .05 C .69 .05 .75 .21 .75 .41 C .75 .48 .75 .55 .72 .62 b 0+1 e 0+1 M .39 .79 L .60 .99 / a double bowl whose left side runs up into a hook, with a slanting tick across it
1E5EC / G M .18 .79 C .18 .90 .26 .95 .35 .95 C .57 .95 .65 .76 .65 .50 C .65 .22 .54 .05 .35 .05 C .15 .05 .05 .19 .05 .38 C .05 .53 .12 .61 .20 .61 C .31 .61 .35 .52 .36 .38 L .88 .93 L .88 .00 / a big bow that closes at the lower left, with a slanting stroke inside that rises to a stem at the right
1E5ED / G W 0.9 M .19 .81 C .19 .90 .28 .95 .38 .95 C .62 .95 .73 .76 .73 .50 C .73 .22 .60 .05 .37 .05 C .15 .05 .05 .21 .05 .39 C .05 .50 .08 .58 .12 .64 L .35 .28 L .55 .67 e 0+2 / a big bow whose foot turns up into a letter V inside
1E5F0 / G M .17 .88 C .08 .88 .04 .81 .04 .73 C .04 .55 .30 .48 .30 .27 C .30 .18 .25 .12 .17 .12 M .17 .88 C .26 .88 .30 .81 .30 .73 C .30 .55 .04 .48 .04 .27 C .04 .18 .09 .12 .17 .12 / like a small digit 8
1E5F1 / G O .32 .50 .27 .45 / like the digit 0
1E5F2 / G M .05 .98 L .05 .30 C .35 .38 .55 .45 .55 .70 C .55 .81 .51 .85 .43 .85 C .29 .85 .25 .68 .25 .47 C .25 .19 .32 .05 .45 .05 C .51 .05 .55 .07 .60 .12 / a stem whose foot turns up into a loop like a handwritten letter e
1E5F3 / G M .05 .70 C .05 .85 .14 .95 .28 .95 C .46 .95 .56 .84 .56 .68 C .56 .44 .31 .28 .06 .05 L .62 .05 / like the digit 2
1E5F4 / G M .52 .76 L .52 .94 L .06 .94 L .45 .53 C .18 .53 .05 .44 .05 .30 C .05 .15 .17 .05 .35 .05 C .49 .05 .58 .13 .62 .24 / like the digit 3 turned round, with a flat top
1E5F5 / G W 0.4 M .62 .81 C .38 .65 .22 .44 .22 .24 C .22 .12 .28 .05 .34 .05 C .43 .05 .47 .19 .47 .45 C .47 .76 .37 .95 .20 .95 C .11 .95 .05 .88 .05 .79 C .05 .68 .11 .62 .18 .62 C .24 .62 .26 .68 .23 .75 / a tall loop on two crossing arms, the left one curling in
1E5F6 / G M .55 .87 C .51 .93 .43 .95 .34 .95 C .17 .95 .08 .87 .08 .76 C .08 .59 .22 .52 .34 .47 C .46 .42 .54 .36 .54 .25 C .54 .13 .45 .05 .29 .05 C .15 .05 .08 .10 .03 .18 M .55 .87 L .06 .00 / like Latin S with a slanting stroke through it
1E5F7 / G M .23 .72 C .31 .64 .26 .53 .18 .53 C .09 .53 .05 .64 .05 .75 C .05 .87 .15 .95 .29 .95 C .46 .95 .56 .84 .56 .68 C .56 .44 .31 .28 .06 .05 L .63 .05 / like the digit 2 whose top curls in
1E5F8 / G O .31 .73 .25 .22 M .62 .84 C .57 .58 .31 .30 .06 .05 L .63 .05 / like the digit 2 with a ring for a top
1E5F9 / G M .00 .94 L .58 .94 C .25 .70 .05 .52 .05 .30 C .05 .13 .15 .05 .31 .05 C .48 .05 .57 .15 .57 .32 O .45 .33 .12 .13 / a bar with a slanting stem whose foot curls round into a ring
1E5FA / G M .56 .56 C .49 .45 .42 .41 .29 .41 C .14 .41 .05 .50 .05 .67 C .05 .84 .15 .95 .29 .95 C .46 .95 .56 .81 .56 .56 C .56 .24 .42 .05 .17 .05 / like the digit 9
1E5FF / G T -.06 -.06 O .18 .50 .12 .12 / a small ring in the middle
""")
MARKS_ = {
    0x1E5EE: ("top", "D 0 .13 1.1", "a dot above"),
    0x1E5EF: ("bot", "D 0 -.13 1.1", "a dot below"),
}
ABOUT = "Ol Onal letters stand on the line and are as tall as capitals. Two marks are dots, one above and one below."
alphabet(globals(), FORMS, words=NOTES, bold=0.62, depth=0.35, marks=MARKS_, arms=(0x1E5D9,))
METRICS = (1210, -510)
_l = [chr(u) for u in FORMS]
_words = " ".join("".join(_l[(i * a + b) % len(_l)] for a, b in ((1, 0), (7, 3), (5, 1), (3, 2))[:2 + i % 3]) for i in range(len(_l)))
_m = [chr(u) for u in MARKS_]; _words += " " + " ".join(l + m for l in _l[:40] if l != "᜕" for m in _m)
QA = dict(
    code="Onao", ocr=None, letters=[c for c in _l if c not in ""], words=_words, ref="𞗠", marks=_m, joined=False,
    trusted=["npm/noto-serif-ol-onal"], pointed=_words, room=(-700, 1530))
ACCEPTED = {"a sharp corner in bold, drawn like the corners of Arbux Sans's Z, N and M": "𞗐𞗑𞗒𞗓𞗔𞗖𞗗𞗚𞗜𞗟𞗡𞗤𞗦𞗪𞗬𞗭𞗲𞗳𞗴𞗷𞗸𞗹", "where two strokes meet": "𞗛𞗣𞗫"}      # looked at zoomed in (qa_zoom.py)
