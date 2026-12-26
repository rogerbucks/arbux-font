"""Arbux Tai Le: original drawings for the Dehong Dai script of south-west China. A preview until native readers approve it.

Round letters on small-letter height, some with tall arches or tails. Drawn with tools/alphabet.py. What every character must look like: docs/scripts/taile.txt.
"""
from alphabet import alphabet, table

FORMS, NOTES = table("""
1950 / G M .07 .87 L .13 .57 S .32 .68 .57 .93 .78 .82 .82 .50 l .80 .06 / a short stem at the left whose foot runs up into a tall arch at the right
1951 / G W 0.8 M .05 .79 S .20 .93 .31 .64 S .45 .91 .75 .94 1.03 .75 1.09 .47 l 1.08 .06 M 1.09 .54 S .57 .54 .43 .31 .55 .08 .82 .07 1.08 .24 / a small hook, then a letter like Latin a
1952 / G M .07 .94 L .07 .06 M .07 .62 S .23 .91 .49 .94 .71 .82 .76 .53 l .71 .06 / like Latin n
1953 / G M .07 .94 L .08 .71 S .17 .91 .30 .94 .43 .82 .45 .53 .54 .17 .79 .06 1.07 .17 1.20 .48 1.12 .82 .86 .94 .61 .86 .47 .66 M 1.20 .50 L 1.20 .06 / a short stem and a small arch that runs into a round ring with a stem at its right
1954 / G M .07 .94 L .08 .71 S .17 .91 .31 .94 .46 .79 .49 .48 .56 .13 .74 .06 .95 .13 1.06 .31 M 1.06 .94 L 1.06 .06 / a short stem and a small arch that runs into a letter like Latin u
1955 / G M .07 .94 L .08 .47 s .27 .07 .45 .34 S .71 .07 .90 .47 l .88 .94 / like Latin w with round feet and a short middle
1956 / G O .43 .50 .40 .44 M .83 .50 L .83 .06 M .83 .62 S .96 .91 1.18 .94 1.40 .79 1.43 .48 l 1.41 .06 / a round ring with a stem at its right, joined to an arch
1957 / G O .40 .50 .37 .44 O 1.15 .50 .37 .44 M 1.52 .50 L 1.52 .06 / two round rings side by side with a stem at the right
1958 / G M .06 .28 s .25 .07 .45 .34 S .62 .08 .87 .34 M .85 .94 L .87 .06 / two low cups side by side, joined to a full-height stem at the right
1959 / G M .05 .94 L .06 .47 s .32 .06 .67 .36 M .67 .94 L .67 .06 / like Latin u
195A / G M .05 .94 L .06 .47 s .30 .06 .64 .36 O .97 .41 .33 .36 M 1.30 .41 L 1.30 .06 M .86 .93 C .69 .95 .64 .75 .64 .41 b 0.03+0 / a cup that joins a round ring at the right, a hook over the ring and a stem at its right
195B / G M .06 .94 L .07 .46 s .32 .06 .68 .36 M .68 .94 L .68 .06 M .07 .62 L .68 .62 / like Latin u with a bar across its middle
195C / G M .06 .94 L .07 .46 s .31 .06 .65 .37 O .97 .42 .32 .36 M 1.29 .42 C 1.29 -.06 1.19 -.27 .95 -.27 C .85 -.27 .78 -.25 .71 -.20 M .87 .93 C .70 .95 .65 .74 .65 .42 / a cup that joins a round ring at the right, a hook over the ring and a tail that turns left below the line
195D / G O .45 .50 .38 .44 M .83 .50 L .83 .06 / like a round Latin a: a ring with a stem at its right
195E / G O .41 .53 .36 .41 M .77 .53 S .74 -.02 .61 -.23 .39 -.27 .17 -.21 M .77 .62 S .89 .91 1.10 .94 1.30 .83 1.32 .50 l 1.28 .06 / a ring whose right side goes on as a tail that turns left below the line, joined to an arch at the right
195F / G M .07 .94 L .08 .71 S .17 .92 .33 .94 .46 .83 .49 .47 .44 -.02 .31 -.17 .07 -.14 M .49 .62 S .64 .91 .86 .94 1.08 .83 1.11 .50 l 1.07 .06 / a small arch whose right leg turns left below the line, joined to a second arch
1960 / G W 0.3 M .06 .94 L .06 .71 S .17 .92 .40 .94 .67 .78 .70 .43 .67 -.10 .49 -.33 .13 -.30 M .70 .54 S .18 .54 .06 .32 .18 .09 .44 .06 .69 .23 / like Latin a with a small stem at its upper left and a tail that turns left below the line
1961 / G M .06 .94 L .08 .71 S .17 .92 .34 .94 .49 .83 .52 .47 .58 .12 .76 .06 .96 .14 1.06 .32 M 1.06 .94 S 1.09 .47 1.04 -.10 .89 -.33 .65 -.37 .45 -.30 / a short stem and a small arch that runs into a letter like Latin y
1962 / G M .07 .94 L .07 .06 L .71 .94 L .72 .06 / like Cyrillic И with a steep middle
1963 / G M .08 1.60 L .11 .47 C .12 .21 .19 .08 .35 .06 / a tall stem that turns right at the foot
1964 / G M .07 .06 L .07 .96 v .41 1.60 h .75 .96 L .75 .06 M .75 .70 C .47 .68 .34 .56 .34 .38 C .34 .18 .47 .06 .75 .06 / a tall narrow arch with a bowl inside, on its right leg
1965 / G M .07 .06 L .07 .96 v .38 1.60 h .68 .96 L .68 .27 / a tall narrow arch whose right leg stops short
1966 / G M .08 .06 L .08 .91 v .42 1.60 h .75 .91 L .75 .33 C .75 -.16 .63 -.37 .39 -.37 C .30 -.37 .22 -.34 .14 -.27 / a tall narrow arch whose right leg turns left below the line
1967 / G W 0.8 M .16 .94 L .18 .37 C .20 -.03 .29 -.16 .53 -.16 C .66 -.16 .77 -.13 .87 -.10 M .03 -.25 C .24 -.46 .60 -.43 .88 -.35 / a stem that turns right at the foot, over a shallow curve
1968 / G M .07 .94 L .09 .29 C .11 -.20 .22 -.36 .47 -.36 C .60 -.36 .71 -.34 .83 -.31 / a stem that turns right below the line
1969 / G M .09 .94 L .10 .29 s .37 -.38 .64 .29 l .64 .94 / a deep narrow cup that reaches below the line
196A / G M 1.01 -.27 C .82 -.35 .66 -.40 .50 -.40 h .06 .29 L .06 1.00 v .40 1.60 h .74 1.00 L .74 .06 M .74 .72 C .47 .70 .34 .59 .34 .39 C .34 .20 .47 .08 .74 .06 / a tall round stroke open at the lower right, with a bowl inside on its right leg
196B / G M 1.00 -.27 C .81 -.35 .65 -.40 .49 -.40 h .06 .29 L .06 1.00 v .37 1.60 h .68 1.00 L .68 .60 / a tall round stroke open at the lower right, its right leg stopping short
196C / G M .07 .06 L .07 .91 C .07 1.40 .21 1.59 .52 1.59 C .69 1.59 .85 1.55 .98 1.48 / a tall stem that turns right at the top
196D / G M .07 .94 L .08 .72 C .12 .86 .19 .94 .28 .94 C .42 .94 .48 .77 .48 .42 C .48 .02 .39 -.15 .07 -.11 M .48 .26 S .68 .13 .90 .21 1.02 .46 l 1.00 .94 / a short stem and a small arch whose right leg turns left below the line, joined to a cup at the right
1970 / G M .01 .85 S .26 .94 .44 .94 .65 .84 .70 .51 .74 .15 .87 .06 1.04 .08 M .23 .91 L .21 .06 / a tone sign like the Greek letter pi, its right leg turning right at the foot
1971 / G M .07 .41 S .51 .46 .71 .68 .65 .90 .44 .94 .16 .79 .05 .44 .16 .13 .38 .06 .60 .11 .78 .21 / a tone sign like Latin e
1972 / G O .42 .50 .35 .44 M .76 .50 S .76 .18 .87 .06 1.07 .10 / a tone sign like the Greek letter alpha: a ring and a stroke that turns right at the foot
1973 / G M .08 .94 L .09 .53 C .11 .19 .21 .06 .43 .06 C .66 .06 .77 .21 .77 .55 L .75 .94 C .53 .94 .43 .85 .43 .69 C .43 .54 .55 .47 .76 .47 / a tone sign: a cup with a small bowl hanging inside from its right side
1974 / G M .74 .80 S .60 .93 .42 .94 .14 .83 .06 .48 .16 .16 .42 .06 .64 .10 .77 .20 / a tone sign like Latin c
""")
ABOUT = "Tai Le letters stand on the line and are as tall as Latin small letters; some vowels rise high and some letters have a tail below the line."
alphabet(globals(), FORMS, words=NOTES, high=0.8, bold=0.85, depth=0.35, arms=(0x196C,))
_l = [chr(u) for u in FORMS]
_words = " ".join("".join(_l[(i * a + b) % len(_l)] for a, b in ((1, 0), (7, 3), (5, 1), (3, 2))[:2 + i % 3]) for i in range(len(_l)))
QA = dict(
    code="Tale", ocr=None, letters=[c for c in _l if c not in "ꥒᨙᨚ᜕᜴"], words=_words, ref="ᥝ",
    trusted=["npm/noto-sans-tai-le", "noto/NotoSansTaiLe-Regular.ttf"], pointed=_words)
ACCEPTED = {"a sharp corner in bold, drawn like the corners of Arbux Sans's Z, N and M": "ᥟᥠᥡᥢ", "where two strokes meet": "ᥓ"}      # looked at zoomed in (qa_zoom.py)
