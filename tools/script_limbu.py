"""Arbux Limbu: original drawings for the Limbu language of eastern Nepal and Sikkim. A preview until native readers approve it.

Letters under a short bar, with round bowls and rings. Drawn with tools/alphabet.py. What every character must look like: docs/scripts/limbu.txt.
"""
from alphabet import alphabet, table

FORMS, NOTES = table("""
1900 / G W 0.8 M .04 .94 L .98 .94 L .98 .05 M .46 .94 L .12 .51 L .50 .51 L .07 .05 C .27 .16 .44 .20 .59 .20 C .75 .20 .87 .14 .98 .05 / the letter that carries a vowel: a zigzag under a bar, with a tall stem at the right
1901 / G M .04 .94 L .83 .94 L .11 .06 L .89 .06 / like Latin Z
1902 / G M .09 .94 L .99 .94 C .80 .78 .72 .57 .72 .34 C .72 .16 .78 .06 .89 .06 C .98 .06 1.03 .10 1.08 .16 M .30 .94 C .12 .80 .06 .62 .06 .41 C .06 .18 .16 .06 .34 .06 C .53 .06 .67 .18 .72 .34 / like the Greek letter alpha under a bar
1903 / G W 0.9 M .03 .94 L .37 .94 L .16 .55 C .55 .55 .77 .48 .77 .30 C .77 .18 .67 .06 .50 .06 C .34 .06 .23 .12 .23 .25 C .23 .36 .32 .41 .44 .48 C .66 .60 .78 .73 .89 .98 / like the digit 8 open at the top, with a bar at its upper left
1904 / G M .00 .94 L .83 .94 L .83 .02 M .21 .94 L .21 .55 C .21 .36 .30 .28 .44 .28 C .59 .28 .73 .36 .83 .46 / a stem at the right under a bar, with a deep cup hanging at its left
1905 / G M .23 .94 L .96 .94 L .59 .60 C .89 .64 1.07 .53 1.07 .36 C 1.07 .16 .89 .06 .64 .06 C .27 .06 .05 .39 .04 .92 O 1.30 .82 .15 .15 / like the digit 3 whose foot rises to a tall left side, with a small ring at the upper right
1906 / G M .02 .94 L .16 .94 C .44 .94 .57 .75 .57 .53 C .57 .27 .41 .11 .21 .11 O .21 .28 .17 .17 M .87 .96 L .87 .02 / a bow with a small ring at its foot, and a stem at the right
1907 / G W 0.7 M .02 .94 L .92 .94 M .39 .94 C .14 .80 .06 .59 .06 .41 C .06 .16 .25 .06 .48 .06 C .69 .06 .83 .12 .92 .25 M .14 .64 L .66 .64 L .41 .37 L .75 .37 / like Latin C under a bar, with a small Z inside
1908 / G W 0.85 M .02 .94 L .96 .94 L .96 .02 M .05 .70 L .43 .70 C .60 .70 .69 .60 .69 .46 C .69 .28 .55 .18 .43 .18 C .30 .18 .23 .27 .27 .36 C .30 .43 .39 .44 .44 .39 / a stem at the right under a bar, with a curl at its left
1909 / G M .75 .94 L .36 .94 C .16 .94 .06 .87 .06 .73 C .06 .55 .27 .50 .50 .52 C .62 .53 .69 .57 .73 .60 M .50 .52 C .18 .50 .06 .41 .06 .27 C .06 .11 .20 .06 .36 .06 C .57 .06 .71 .09 .85 .16 C .73 -.04 .50 -.18 .23 -.23 / like the digit 3 turned round, whose foot turns back into a tail below the line
190A / G W 0.85 M .00 .94 L .99 .94 M .62 .94 L .62 .55 C .62 .23 .50 .06 .28 .06 C .12 .06 .06 .16 .06 .28 C .06 .48 .21 .62 .43 .62 C .80 .62 .99 .36 1.19 .04 M 1.19 .57 C 1.12 .34 .99 .14 .82 .04 / a stem under a bar that curls into a ring, whose end crosses a short stroke at the right
190B / G M .05 .83 C .14 .92 .27 .95 .43 .95 C .62 .95 .73 .85 .73 .73 C .73 .59 .62 .52 .46 .52 L .25 .52 M .46 .52 C .69 .52 .78 .41 .78 .28 C .78 .12 .62 .06 .43 .06 C .25 .06 .12 .11 .04 .18 / like the digit 3
190C / G M .02 .94 L .64 .94 L .64 .44 C .64 .18 .50 .06 .30 .06 C .12 .06 .06 .16 .06 .28 C .06 .48 .25 .60 .52 .60 C .83 .60 1.03 .46 1.03 .27 C 1.03 .14 .98 .07 .89 .02 / a stem under a bar that curls into a ring, whose end turns down at the right
190D / G M .00 .95 C .27 .87 .71 .87 .98 .95 M .44 .89 L .42 .59 C .75 .67 .92 .53 .92 .36 C .92 .16 .75 .06 .52 .06 C .30 .06 .14 .12 .04 .23 / like the digit 5 under a bent bar
190E / G M .02 .94 L .62 .94 M .32 .94 C .20 .89 .16 .82 .16 .75 C .16 .59 .30 .53 .43 .55 C .52 .57 .55 .59 .59 .62 M .43 .55 C .18 .53 .09 .41 .09 .28 C .09 .12 .21 .06 .39 .06 C .69 .06 .78 .36 .83 .59 C .87 .75 .92 .85 1.01 .96 / like the digit 3 turned round under a bar, whose foot rises to a tall right side
190F / G M .02 .94 L .87 .94 L .09 .06 L .92 .06 M .51 .53 L .85 .53 / like Latin Z with a short bar in its middle
1910 / G M .32 .98 C .12 .83 .06 .66 .06 .44 C .06 .20 .14 .06 .30 .06 C .48 .06 .58 .18 .58 .41 C .58 .18 .66 .06 .80 .06 C .99 .06 1.08 .27 1.08 .52 C 1.08 .71 1.01 .85 .85 .96 / like the Greek letter omega
1911 / G M .07 .75 C .09 .87 .20 .95 .32 .95 C .55 .95 .59 .75 .66 .48 C .73 .18 .83 .06 .96 .06 C 1.14 .06 1.21 .27 1.21 .50 C 1.21 .78 1.10 .95 .92 .95 C .75 .95 .67 .76 .60 .48 C .53 .18 .44 .06 .28 .06 C .14 .06 .07 .20 .07 .41 / like the infinity sign, open at the left
1912 / G M .02 .94 L .92 .94 M .43 .94 C .16 .82 .06 .64 .06 .43 C .06 .18 .23 .06 .50 .06 C .76 .06 .90 .18 .90 .35 O .75 .35 .15 .15 / like Latin C under a bar, with a small ring at its right end
1913 / G M .98 .96 L .98 .04 M .41 .27 C .16 .27 .06 .41 .06 .59 C .06 .83 .23 .95 .41 .95 C .57 .95 .64 .87 .64 .76 C .64 .59 .41 .55 .41 .39 C .41 .30 .50 .27 .59 .27 C .75 .27 .87 .34 .98 .44 / a round loop open at its foot that runs into a tall stem at the right
1914 / G M .04 .94 L .89 .94 L .89 .04 C .73 .21 .44 .32 .11 .33 L .75 .94 / a stem at the right under a bar, with a pointed box at its left
1915 / G M .04 .94 L .73 .94 L .39 .60 C .69 .66 .83 .53 .83 .39 C .83 .16 .59 .06 .32 .06 C .14 .06 .06 .12 .06 .21 C .06 .32 .16 .37 .28 .37 C .52 .37 .69 .14 .91 .04 / like the digit 3 whose foot makes a loop
1916 / G M .04 .94 L .87 .94 C .55 .67 .30 .44 .07 .04 M .47 .51 L .92 .04 / a bar at the top over a long slanting stroke with a second leg
1917 / G W 0.85 M .76 .53 C .67 .48 .55 .44 .41 .44 C .11 .44 .02 .71 .09 .97 C .36 .83 .67 .83 .91 .97 L .91 .04 b 0+1 / a cup under a bent bar, with a stem at the right
1918 / G M .02 .32 L .39 .94 L .39 .52 C .39 .39 .48 .34 .59 .34 C .73 .34 .83 .39 .94 .48 M .94 .98 L .94 .04 / a slanting stroke, a cup and a tall stem
1919 / G M .07 .98 L .07 .39 C .07 .16 .16 .06 .32 .06 C .52 .06 .59 .20 .59 .41 L .59 .94 L .91 .94 / like Latin U with a bar to the right at its top
191A / G M .64 .98 L .64 .04 M .64 .78 C .59 .89 .50 .94 .39 .94 C .18 .94 .06 .82 .06 .62 C .06 .44 .16 .36 .30 .36 C .46 .36 .59 .43 .64 .57 / like Latin q
191B / G M .30 .94 L .85 .94 L .85 .04 M .34 .94 C .14 .91 .06 .78 .06 .62 C .06 .44 .16 .36 .28 .36 C .46 .36 .55 .52 .55 .69 C .55 .82 .52 .91 .44 .94 / a bowl and a stem hanging from one bar
191C / G M .92 .94 L .59 .94 C .25 .94 .06 .71 .06 .44 C .06 .18 .25 .06 .52 .06 C .73 .06 .87 .14 .98 .25 M .92 .94 L .44 .52 C .62 .55 .78 .52 .91 .43 / like Latin C whose top turns back into its middle
191D / G M .00 .94 L .91 .94 M .28 .94 L .28 .34 C .39 .52 .50 .59 .60 .59 C .75 .59 .82 .50 .82 .36 L .82 .04 / like Latin h under a bar
191E / G W 0.8 M .00 .94 L .92 .94 M .27 .94 L .27 .67 L .78 .67 L .78 .44 C .78 .20 .62 .09 .39 .07 C .21 .07 .12 .14 .12 .23 C .12 .34 .21 .39 .30 .39 C .46 .39 .52 .18 .52 -.16 / a stem under a bar that steps to the right and ends in a small loop, with a tail below the line
1930 / G M .02 .94 L .75 .94 M .30 .94 C .11 .87 .06 .76 .06 .66 C .06 .52 .20 .44 .36 .44 C .53 .44 .66 .50 .73 .59 / a final k: a small Latin C under a bar, in the upper half
1931 / G O .25 .23 .18 .18 / a final ng: a small ring at the foot
1933 / G T .2 M .04 -.30 C .18 -.07 .43 .00 .59 -.12 / a final t: a small arch below the line, after the letter
1934 / G M .04 .96 C .07 .64 .21 .43 .44 .43 C .69 .43 .80 .52 .80 .67 O .65 .67 .15 .15 / a final n: a small bowl that ends in a ring, in the upper half
1935 / G M .04 .94 C .16 .94 .18 .85 .18 .69 C .18 .50 .25 .36 .43 .36 C .55 .36 .64 .39 .75 .46 M .75 .98 L .75 .04 / a final p: a small cup and a stem at the right
1936 / G M .02 .94 C .14 .92 .14 .83 .16 .69 C .20 .55 .28 .49 .44 .49 M .44 .02 L .44 .67 C .44 .87 .52 .95 .62 .95 C .73 .95 .79 .87 .79 .75 C .79 .59 .67 .49 .44 .49 / a final m: a stem with a small bowl at each side of its top
1937 / G T .12 M .05 -.04 L .28 -.36 / a final r: a short slanting stroke below the line, after the letter
1938 / G M .06 .98 L .06 .67 C .06 .53 .12 .50 .21 .50 C .37 .50 .44 .66 .44 .98 / a final l: a small Latin u in the upper half
1940 / G M .37 .98 C .14 .80 .06 .62 .06 .41 C .06 .18 .21 .06 .39 .06 C .64 .06 .75 .16 .75 .30 O .59 .30 .16 .16 / the sign for lo: like the digit 6 with a small ring
1944 / G M .05 .80 C .04 .94 .12 1.05 .23 1.05 C .39 1.05 .44 .92 .44 .76 L .44 .11 D .44 -.18 / the exclamation mark: a tall hook over a dot
1945 / G M .04 .98 C .20 .85 .25 .69 .25 .39 M .25 .11 L .25 .53 C .25 .89 .32 1.05 .46 1.05 C .57 1.05 .60 .92 .55 .82 D .25 -.18 / the question mark: a tall Y with a hook over a dot
1946 / G O .41 .51 .36 .44 / the digit zero: a ring
1947 / G M .07 .99 L .07 .44 C .07 .18 .21 .06 .39 .06 C .55 .06 .62 .14 .62 .24 O .44 .24 .18 .18 / the digit one: a tall stem that ends in a small ring
1948 / G M .04 .04 C .12 .36 .25 .67 .39 .94 L .71 .04 / the digit two: like the Greek letter lambda
1949 / G M .57 .83 C .50 .92 .41 .95 .30 .95 C .14 .95 .06 .87 .06 .75 C .06 .44 .60 .62 .60 .32 C .60 .14 .46 .06 .30 .06 C .18 .06 .09 .09 .04 .16 / the digit three: like Latin S
194A / G M .04 .96 L .73 .04 M .73 .98 C .55 .62 .32 .32 .04 .04 / the digit four: like Latin X
194B / G W 0.8 M .50 .95 C .20 .95 .06 .76 .06 .51 C .06 .23 .21 .06 .50 .06 O .50 .80 .15 .15 O .50 .21 .15 .15 / the digit five: like Latin C with a ring at each end
194C / G M .64 .94 L .41 .94 C .18 .94 .06 .82 .06 .59 C .06 .34 .21 .20 .44 .20 C .60 .20 .67 .28 .67 .37 O .52 .37 .16 .16 M .36 .21 C .39 .07 .43 -.02 .48 -.09 / the digit six: like Latin C with a ring at its right end and a tail below
194D / G M .39 .98 C .16 .96 .07 .89 .07 .76 C .07 .52 .66 .53 .66 .27 C .66 .12 .53 .06 .36 .06 C .16 .06 .06 .14 .06 .27 C .06 .50 .53 .53 .66 .87 / the digit seven: like the digit 8, open at its top
194E / G M .05 .96 C .16 .64 .27 .32 .39 .05 C .52 .32 .64 .64 .73 .98 / the digit eight: like Latin V
194F / G W 0.7 M .46 .94 L .23 .44 L .05 .94 L .75 .94 L .44 .04 / the digit nine: a small triangle and a long stem hanging from one bar
1923 / G O .21 .79 .15 .15 M .36 .79 C .38 .48 .27 .22 .03 .02 / the vowel ee: like the digit 9, after the letter
1924 / G W 0.7 O .21 .79 .15 .15 M .36 .79 C .38 .48 .27 .22 .03 .02 O .69 .79 .15 .15 M .84 .79 C .86 .48 .69 .19 .34 .02 / the vowel ai: two digits 9 side by side, after the letter
1925 / G T .74 O -.62 1.36 .14 .14 M -.62 1.22 L -.14 1.22 O .21 .79 .15 .15 M .36 .79 C .38 .48 .27 .22 .03 .02 / the vowel oo: the sign for a above the letter, and a digit 9 after it
1926 / G T .74 W 0.7 O -.62 1.36 .14 .14 M -.62 1.22 L -.14 1.22 O .21 .79 .15 .15 M .36 .79 C .38 .48 .27 .22 .03 .02 O .69 .79 .15 .15 M .84 .79 C .86 .48 .69 .19 .34 .02 / the vowel au: the sign for a above the letter, and two digits 9 after it
1929 / G T .1 M .03 .05 C .11 .14 .21 .22 .27 .21 C .34 .16 .29 -.02 .40 -.02 C .51 -.02 .58 .18 .74 .29 / a y after a consonant: a small wave at the foot of the letter
192B / G W 0.7 M .03 .30 C .13 .42 .24 .50 .32 .48 C .40 .43 .18 .32 .19 .19 C .21 .06 .46 .06 .69 .21 M .69 .54 L .69 .03 / a w after a consonant: a small wave and a stem at the foot
""")
MARKS_ = {
    0x1920: ("top", "O -.22 .19 .14 .14 M -.22 .05 L .36 .05", "the vowel a: a small ring above on a short bar"),
    0x1921: ("top", "M -.3 .2 C -.42 .38 -.3 .5 -.08 .5 C .14 .5 .24 .4 .2 .22 L .16 .05 L .38 .05", "the vowel i: a small arch above with a foot to the right"),
    0x1922: ("bot", "O -.28 -.23 .14 .14 M -.28 -.37 C -.02 -.37 .2 -.24 .38 -.05", "the vowel u: a small ring below with a tail that rises to the right"),
    0x1927: ("top", "M -.28 .42 L .24 .06", "the short vowel e: a falling stroke above"),
    0x1928: ("top", "M -.4 .38 C -.2 .5 -.08 .4 -.08 .07 C .06 .16 .2 .3 .38 .44", "the short vowel o: a small V above with a curl at its left"),
    0x192A: ("bot", "M -.24 -.3 L 0 -.05 C .02 -.2 .1 -.28 .22 -.34", "an r after a consonant: a small roof below"),
    0x1932: ("bot", "O 0 -.24 .16 .16", "a nasal sound: a small ring below"),
    0x1939: ("bot", "M .42 -.04 L .18 -.38", "the sign that makes a vowel long: a short slanting stroke below at the right"),
    0x193A: ("top", "D -.16 .12 D .16 .12", "the sign for a glottal stop: two dots above"),
    0x193B: ("bot", "M -.4 -.1 L .4 -.1", "the sign that ends a syllable: a bar below"),
}
ABOUT = "Most Limbu letters hang from a short bar and are as tall as capitals. Vowel signs stand above, below or after the letter. Small letters after a syllable close it."
alphabet(globals(), FORMS, words=NOTES, bold=0.72, high=0.92, depth=0.35, marks=MARKS_, pairs=lambda a, b: a not in (0x1905, 0x1907, 0x1909, 0x190A, 0x190C, 0x190E, 0x1915, 0x191C, 0x1902, 0x1912, 0x1945, 0x194B, 0x194D))
METRICS = (1110, -410)
_l = [chr(u) for u in FORMS]
_words = " ".join("".join(_l[(i * a + b) % len(_l)] for a, b in ((1, 0), (7, 3), (5, 1), (3, 2))[:2 + i % 3]) for i in range(len(_l)))
_m = [chr(u) for u in MARKS_]; _words += " " + " ".join(l + m for l in _l[:30] if l != "᜕" for m in _m)
QA = dict(
    code="Limb", ocr=None, letters=[c for c in _l if c not in "ꥒᨙᨚ᜕᜴ߺᮂᮡᮦᮧ᮪ᤣᤤᤥᤦᤩᤫᤰᤱᤳᤴᤵᤶᤷᤸꯣꯤꯦꯧ꯬ꫫꫮꫯꫵ"], words=_words, ref="ᤁ", marks=_m, joined=False,
    trusted=["npm/noto-sans-limbu", "noto/NotoSansLimbu-Regular.ttf"], pointed=_words, room=(-700, 1530))
ACCEPTED = {"a sharp corner in bold, drawn like the corners of Arbux Sans's Z, N and M": "ᤀᤁᤂᤃᤅᤇᤏᤓᤔᤕᤖᤗᤘᤜᤝ᥏ᤡᤨ", "where two strokes meet": "ᤈᤍ᥌"}      # looked at zoomed in (qa_zoom.py)
