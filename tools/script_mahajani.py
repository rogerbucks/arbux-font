"""Arbux Mahajani: original drawings for the merchants of north-west India, who kept their account books in it. A preview until native readers approve it.

Round arches, hooks and loops without a head line. Drawn with tools/alphabet.py. What every character must look like: docs/scripts/mahajani.txt.
"""
from alphabet import alphabet, table

SCRIPT = dict(tag="mahj", lang="hi-Mahj")
FORMS, NOTES = table("""
11150 / G M .14 .32 C .08 .38 .06 .45 .06 .54 C .06 .67 .13 .75 .25 .75 C .38 .75 .45 .65 .45 .52 L .45 .39 M .45 .52 C .46 .65 .53 .75 .65 .75 C .78 .75 .84 .65 .84 .52 L .84 .39 M .84 .52 C .85 .65 .93 .75 1.05 .75 C 1.16 .75 1.22 .66 1.22 .55 C 1.22 .46 1.21 .41 1.18 .35 / three arches in a row, like a round Latin m with one more curve at the left, standing in the upper part of the letter height
11151 / G M .48 .95 C .25 .73 .06 .48 .06 .27 C .06 .13 .14 .05 .26 .05 C .38 .05 .45 .13 .45 .25 C .45 .38 .38 .45 .26 .45 C .18 .45 .12 .43 .08 .39 / like the digit 6 with a straight leaning top
11152 / G M .74 .87 C .66 .92 .57 .94 .47 .94 C .20 .94 .06 .73 .06 .48 C .06 .22 .18 .05 .38 .05 C .52 .05 .60 .13 .60 .23 C .60 .33 .53 .39 .42 .39 C .52 .41 .59 .47 .59 .55 C .59 .64 .52 .68 .43 .68 C .39 .68 .36 .68 .33 .68 / a big curve open at the right whose foot turns inside into a small digit 3
11153 / G M .05 .04 C .12 .15 .20 .23 .27 .33 C .20 .38 .18 .45 .18 .53 C .18 .67 .28 .77 .40 .83 M .27 .33 C .45 .30 .54 .38 .62 .48 L .80 .75 / a stroke rising from the lower left into a cup that leans, with a long right arm
11154 / G M .05 1.03 C .11 .98 .17 .95 .26 .95 C .38 .95 .46 .91 .48 .75 M .37 .32 C .32 .38 .29 .45 .29 .54 C .29 .67 .36 .75 .48 .75 C .61 .75 .68 .65 .68 .52 L .68 .39 M .68 .52 C .69 .65 .76 .75 .88 .75 C 1.01 .75 1.07 .65 1.07 .52 L 1.07 .39 M 1.07 .52 C 1.08 .65 1.16 .75 1.28 .75 C 1.39 .75 1.45 .66 1.45 .55 C 1.45 .46 1.44 .41 1.41 .35 / the letter a, three arches in a row, with a stroke that comes down on it from the upper left
11155 / G M .05 .75 C .12 .82 .19 .85 .28 .85 C .41 .85 .48 .78 .48 .68 C .48 .55 .38 .48 .23 .47 C .45 .47 .57 .39 .57 .25 C .57 .12 .46 .04 .27 .02 / like the digit 3
11156 / G M .33 .86 C .17 .81 .06 .68 .06 .53 C .06 .38 .17 .28 .31 .28 C .40 .28 .48 .31 .55 .35 M .31 .28 C .23 .21 .18 .15 .15 .03 / like Latin C whose foot rises at the right, with a short tail down to the left
11157 / G M .05 .68 C .12 .72 .18 .75 .28 .75 C .45 .75 .54 .65 .54 .52 C .54 .36 .43 .25 .28 .20 M .73 .83 C .88 .62 .88 .37 .73 .16 / a hook open at the left, and a curved stroke like a closing bracket after it
11158 / G M .28 .86 C .14 .82 .06 .72 .06 .61 C .06 .50 .12 .44 .22 .44 C .28 .44 .32 .46 .37 .50 C .28 .44 .22 .36 .22 .25 C .22 .12 .31 .05 .45 .05 C .65 .05 .75 .21 .82 .49 C .82 .28 .88 .15 1.02 .04 / two hooks one above the other at the left, whose foot swings up into a stem with a tail to the lower right
11159 / G M .06 .61 C .14 .67 .22 .72 .29 .75 C .38 .58 .43 .41 .48 .25 C .60 .44 .75 .61 .91 .75 C .86 .50 .94 .22 1.05 .02 / a short rise, a deep valley and a long right leg
1115A / G M .31 .86 C .15 .82 .06 .72 .06 .61 C .06 .50 .12 .44 .22 .44 C .26 .44 .29 .45 .32 .48 C .22 .43 .16 .35 .16 .22 C .16 .11 .25 .05 .39 .05 C .60 .05 .86 .28 .86 .56 C .86 .67 .81 .74 .72 .74 C .62 .74 .57 .67 .57 .58 C .57 .32 .95 .32 .95 .10 C .95 .01 .89 -.03 .82 -.03 C .77 -.03 .74 -.02 .72 -.01 / two hooks one above the other at the left, whose foot swings up into a loop that ends in a curl at the lower right
1115B / G M .06 .03 C .34 .10 .52 .31 .52 .61 C .52 .76 .43 .85 .29 .85 C .17 .85 .10 .77 .10 .65 C .10 .54 .17 .47 .29 .47 C .38 .47 .45 .48 .50 .52 / like the digit 9 with a tail that swings to the lower left
1115C / G M .34 .86 C .18 .82 .08 .72 .08 .61 C .08 .50 .15 .44 .24 .44 C .28 .44 .32 .45 .34 .48 C .26 .42 .19 .35 .19 .24 C .19 .11 .28 .05 .42 .05 C .65 .05 .87 .30 .87 .56 C .87 .67 .82 .74 .73 .74 C .64 .74 .59 .67 .59 .58 C .59 .38 .81 .27 .83 .00 M .19 .24 C .18 .12 .14 .01 .06 -.09 / the letter cha without the curl: two hooks at the left, a tail to the lower left, and a loop whose stroke ends at the lower right
1115D / G M .32 .79 C .37 .84 .42 .85 .48 .85 C .56 .85 .62 .79 .62 .70 C .62 .64 .58 .58 .52 .53 C .62 .62 .69 .66 .79 .66 C .95 .66 1.04 .56 1.04 .42 C 1.04 .21 .88 .10 .63 .10 C .40 .10 .22 .18 .05 .29 / a small hook on top of a big curve that is open at the left
1115E / G M .06 .85 C .09 .70 .15 .59 .26 .55 C .35 .57 .45 .57 .52 .55 M .26 .55 C .18 .47 .17 .39 .17 .30 C .17 .14 .26 .05 .41 .05 C .52 .05 .60 .09 .66 .16 / a stroke from the upper left that meets a round letter like Latin C
1115F / G M .49 .91 C .43 .94 .36 .95 .29 .95 C .18 .95 .12 .87 .12 .77 C .12 .55 .49 .50 .49 .26 C .49 .13 .40 .05 .28 .05 C .15 .05 .06 .13 .06 .25 C .06 .38 .14 .47 .26 .53 / like Greek delta: a ring with a hook on top
11160 / G M .25 .87 C .12 .81 .07 .73 .07 .64 C .07 .52 .25 .45 .25 .30 C .25 .21 .18 .15 .05 .10 / like a slim Latin s turned round at the foot
11161 / G M .05 .83 C .23 .77 .25 .61 .28 .42 C .33 .19 .42 .05 .55 .05 C .75 .05 .92 .30 .92 .55 C .92 .67 .85 .75 .75 .75 C .65 .75 .60 .67 .60 .56 C .60 .45 .66 .38 .75 .38 C .81 .38 .85 .40 .88 .42 / a stroke from the upper left into a deep cup, whose right side ends in an inner loop
11162 / G M .07 .75 C .06 .50 .08 .27 .12 .05 M .32 .75 C .32 .50 .33 .27 .37 .05 M .59 .75 C .58 .50 .59 .27 .63 .05 / three uprights side by side
11163 / G M .05 .71 C .11 .74 .17 .75 .25 .75 C .40 .75 .48 .67 .48 .54 C .48 .38 .35 .25 .20 .19 C .43 .27 .46 .14 .59 .14 C .69 .14 .75 .21 .78 .30 / like the digit 2 whose foot is a wave
11164 / G M .83 .32 C .89 .39 .92 .47 .92 .56 C .92 .67 .85 .75 .72 .75 C .61 .75 .54 .67 .52 .53 C .50 .67 .42 .75 .28 .75 C .14 .75 .05 .61 .05 .47 C .05 .38 .12 .32 .18 .32 C .26 .32 .32 .38 .32 .45 C .32 .55 .24 .59 .17 .71 / a small loop at the left that goes on into two arches
11165 / G M .31 .87 C .15 .82 .06 .72 .06 .61 C .06 .50 .14 .44 .23 .44 C .29 .44 .33 .46 .37 .50 C .25 .44 .16 .36 .16 .25 C .16 .12 .25 .05 .38 .05 C .50 .05 .57 .09 .62 .15 / like the digit 3 turned round, with a longer foot
11166 / G M .05 .64 C .11 .72 .18 .75 .26 .75 C .40 .75 .48 .67 .48 .55 C .48 .47 .46 .44 .43 .36 M .21 .21 C .48 .36 .72 .55 .97 .75 M .72 .56 C .68 .45 .70 .36 .73 .30 C .76 .25 .82 .22 .89 .22 C 1.05 .22 1.15 .30 1.22 .41 / a hook at the left and an open curve at the right, crossed by a long stroke rising to the right
11167 / G M .12 .48 C .17 .51 .22 .52 .26 .52 C .38 .52 .45 .44 .45 .33 C .45 .21 .38 .14 .26 .14 C .14 .14 .06 .22 .06 .35 C .06 .59 .22 .75 .46 .75 C .71 .75 .85 .61 .85 .42 C .85 .28 .77 .18 .64 .13 / a ring at the left with a big arch from it over to the right
11168 / G M .05 .83 C .15 .65 .18 .45 .24 .27 C .34 .44 .46 .62 .55 .72 C .62 .77 .68 .75 .67 .67 C .63 .45 .66 .22 .77 .04 / like Latin N drawn by hand, with a long right leg that curves out
11169 / G M .05 .94 L .21 .79 C .29 .73 .34 .64 .34 .53 C .34 .41 .31 .33 .22 .33 C .14 .33 .10 .41 .10 .50 C .10 .67 .22 .75 .34 .75 C .47 .75 .54 .67 .55 .53 C .58 .67 .65 .75 .77 .75 C .89 .75 .95 .66 .95 .55 C .95 .45 .93 .38 .88 .32 / a loop at the left with a stroke from the upper left, going on into two arches
1116A / G M .05 .83 C .15 .65 .18 .45 .24 .27 C .34 .44 .46 .62 .55 .72 C .62 .77 .68 .75 .67 .67 C .63 .45 .66 .22 .77 .04 D .45 .08 1.2 / the letter la, like Latin N drawn by hand, with a dot under it
1116B / G M .08 .44 C .14 .40 .20 .38 .27 .38 C .38 .38 .45 .45 .45 .56 C .45 .68 .38 .75 .28 .75 C .14 .75 .06 .62 .06 .44 C .06 .19 .15 .05 .34 .05 C .43 .05 .49 .08 .54 .12 / like a tall Latin e
1116C / G M .06 .78 C .20 .68 .25 .55 .25 .39 C .25 .27 .22 .15 .20 .05 M .25 .39 C .28 .61 .42 .75 .58 .75 C .71 .75 .77 .67 .76 .53 C .75 .36 .72 .19 .69 .05 / like a Latin n with a stroke from the upper left
1116D / G M .05 .65 C .11 .72 .19 .75 .31 .75 C .48 .75 .57 .66 .57 .52 C .57 .36 .45 .25 .25 .21 / a hook open at the left
1116E / G M .24 .32 C .12 .35 .06 .44 .06 .55 C .06 .67 .14 .75 .25 .75 C .38 .75 .45 .67 .47 .54 C .49 .67 .57 .75 .69 .75 C .82 .75 .88 .66 .88 .55 C .88 .42 .82 .35 .70 .30 / two arches that meet in the middle and curl in at the feet
1116F / G M .12 .75 C .06 .61 .05 .53 .06 .45 C .08 .32 .14 .25 .25 .25 C .38 .25 .48 .35 .52 .48 C .54 .58 .57 .67 .59 .75 M .52 .48 C .48 .25 .55 .08 .75 .04 D .28 -.02 1.2 / like Latin U with a tail to the lower right and a dot below
11170 / G M .40 .95 C .20 .87 .06 .75 .06 .61 C .06 .52 .12 .46 .22 .46 C .31 .46 .35 .53 .45 .53 C .52 .53 .55 .47 .55 .39 C .55 .27 .48 .18 .34 .15 / like Latin s with a long rising top
11171 / G M .06 .58 C .22 .63 .35 .72 .45 .82 M .19 .32 C .35 .38 .49 .47 .58 .58 / two short strokes, one above the other, that rise to the right
11172 / G M .25 .87 C .12 .81 .07 .73 .07 .64 C .07 .52 .25 .45 .25 .30 C .25 .21 .18 .15 .05 .10 O .62 .46 .19 .17 / a slim curve like Latin s turned round at the foot, with a ring after it
11174 / G D .09 .38 1.3 / a dot at half height
11175 / G M .06 .86 C .07 .58 .09 .32 .14 .12 C .15 .04 .18 .03 .23 .07 L .41 .22 / a long stroke that turns up at the foot, like a tick
11176 / G M .05 .15 C .25 .32 .35 .48 .43 .62 C .49 .72 .55 .75 .62 .75 C .71 .75 .75 .67 .73 .53 C .77 .67 .85 .75 .95 .75 C 1.05 .75 1.09 .67 1.07 .53 C 1.11 .67 1.18 .75 1.29 .75 C 1.41 .75 1.46 .65 1.46 .55 C 1.46 .25 1.25 .05 .91 .05 C .78 .05 .69 .08 .62 .15 M .25 .36 C .17 .42 .13 .50 .13 .58 C .13 .68 .18 .75 .25 .75 C .34 .75 .39 .70 .39 .62 C .39 .58 .38 .54 .35 .49 / a loop at the left that goes on into three arches, the last one swinging round into a big curve below
""")
MARKS_ = {
    0x11173: ("bot", "D 0 -.13 1.1", "a dot below"),
}
ABOUT = "Mahajani letters have no line along the top and are as tall as capitals; many have a short stem or tail that leans. Vowels are letters, and one dot stands below."
alphabet(globals(), FORMS, words=NOTES, bold=0.8, depth=0.35, marks=MARKS_, pairs=lambda a, b: False)
METRICS = (1110, -410)
_l = [chr(u) for u in FORMS]
_words = " ".join("".join(_l[(i * a + b) % len(_l)] for a, b in ((1, 0), (7, 3), (5, 1), (3, 2))[:2 + i % 3]) for i in range(len(_l)))
_m = [chr(u) for u in MARKS_]; _words += " " + " ".join(l + m for l in _l[:35] if l != "᜕" for m in _m)
QA = dict(
    code="Mahj", ocr=None, letters=[c for c in _l if c not in ""], words=_words, ref="𑅒", marks=_m, joined=False,
    trusted=["npm/noto-sans-mahajani"], pointed=_words, room=(-560, 1430))
GALLERY = ("South Asia", None, "𑅬𑅱𑅛𑅧𑅑")
ACCEPTED = {"where two strokes meet": "𑅜"}      # looked at zoomed in (qa_zoom.py)
