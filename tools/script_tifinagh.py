"""Arbux Tifinagh: original drawings for the script of the Amazigh (Berber) languages, with the older Tuareg letters. A preview until native readers approve it.

The shapes are plain lines, rings and dots (tools/alphabet.py). What every character must look like: docs/scripts/tifinagh.txt.
"""
from alphabet import alphabet, table

RING = "O.47 .5 .41 .44"
FORMS, NOTES = table(f"""
2D30 / G O.29 .27 .23 .21 / a small ring on the line, half the height of the other letters
2D31 / G {RING} M.06 .5 L.88 .5 / a big ring with a bar across it
2D32 / G {RING} M.06 .5 L.88 .5 M.47 .94 L.47 .06 / a big ring with a cross inside
2D33 / G M.06 .06 L.76 .94 L.06 .94 L.76 .06 / like Latin X with a bar across the top
2D34 / G M.06 .94 L.76 .06 L.06 .06 L.76 .94 / like Latin X with a bar across the foot
2D35 / G M.06 .06 L.76 .94 L.06 .94 L.76 .06 Z / like Latin X with a bar across the top and the foot: an hourglass
2D36 / G M.35 .94 L.35 .06 D.08 .88 1.2 D.62 .88 1.2 / an upright with a dot at each side of its top
2D37 / G M.06 .06 L.44 .94 L.82 .06 / like Latin V upside down
2D38 / G M.06 .94 L.44 .06 L.82 .94 / like Latin V
2D39 / =E / like Latin E
2D3A / ~E / like Latin E facing left
2D3B / G W.6 O.30 .81 .20 .13 M.02 .5 L.58 .5 O.30 .19 .20 .13 / two small rings, one above the other, with a bar between them
2D3C / G M.04 .94 L.30 .94 L.30 .06 L.04 .06 M.92 .94 L.66 .94 L.66 .06 L.92 .06 M.30 .5 L.66 .5 / like Latin H with a short bar outwards at every end
2D3D / G M.06 .06 L.06 .94 L.72 .94 Z M.39 .5 L.76 .06 / a stem and a bar at the top closed by a slanting line into a triangle, with a leg to the lower right
2D3E / G D.1 .86 1.2 D.44 .5 1.2 D.1 .14 1.2 / three dots: two at the left, one at the right
2D3F / G M.06 .94 L.06 .06 L.72 .06 Z M.39 .5 L.76 .94 / a stem and a bar at the foot closed by a slanting line into a triangle, with an arm to the upper right
2D40 / G {RING} M.47 .94 L.47 .06 / a big ring with an upright through its middle
2D41 / G {RING} M.10 .02 L.84 .98 / a big ring crossed by a slanting line that sticks out at both ends
2D42 / G D.09 .91 D.09 .637 D.09 .363 D.09 .09 / four dots in a column
2D43 / G M.06 .06 L.68 .94 M.37 .50 L.72 .06 / a slanting line with a leg to the lower right, like Greek lambda facing the other way
2D44 / G M.06 .06 L.06 .5 L.70 .5 L.70 .06 M.38 .5 L.38 .94 / a square arch with a stem on top
2D45 / G M.06 .94 L.76 .06 M.06 .06 L.76 .94 M.41 .94 L.41 .5 / like Latin X with a short upright in its upper half
2D46 / G D.1 .78 1.2 D.60 .78 1.2 D.1 .22 1.2 D.60 .22 1.2 / four dots in a square
2D47 / G M.06 .06 L.06 .94 L.72 .94 Z L.74 .06 / a triangle at the upper left with a bar along the foot
2D48 / G D.09 .5 1.2 D.42 .5 1.2 D.75 .5 1.2 / three dots in a row
2D49 / G M.54 .94 L.06 .77 L.50 .5 L.06 .23 L.54 .06 / a zigzag, like Greek sigma with slanting ends
2D4A / G M.04 .94 L.60 .94 M.32 .94 L.32 .06 M.04 .06 L.60 .06 / like Latin I with bars at the top and the foot
2D4B / G M.04 .94 C.30 .94 .46 .74 .46 .5 C.46 .26 .30 .06 .04 .06 M.88 .94 C.62 .94 .46 .74 .46 .5 C.46 .26 .62 .06 .88 .06 / two round strokes that touch in the middle, back to back
2D4C / G M.27 .94 L.27 .06 M.67 .94 L.67 .06 M.02 .68 L.92 .68 M.02 .32 L.92 .32 / two uprights crossed by two bars, like a number sign
2D4D / G M.06 .94 L.06 .06 L.66 .94 L.66 .06 / like Latin N facing the other way
2D4E / G M.62 .94 L.06 .94 L.06 .06 L.62 .06 / a square bracket, open at the right
2D4F / G M.06 .94 L.06 .06 / an upright line
2D50 / G M.38 .94 L.38 .06 M.02 .68 L.74 .68 M.02 .32 L.74 .32 / an upright crossed by two bars
2D51 / G M.09 .94 L.09 .36 D.09 .08 1.2 / an upright with a dot under it, like an exclamation mark
2D52 / G M.04 .94 L.72 .94 L.18 .53 C.09 .45 .06 .38 .06 .31 C.06 .15 .20 .06 .38 .06 C.58 .06 .71 .18 .71 .33 C.71 .42 .67 .50 .60 .55 / a bar at the top, a slanting line, and a round bowl at the foot, like an open 3 facing the other way
2D53 / G W 0.4 O .27 .76 .20 .18 O .27 .24 .20 .18 / two small rings, one above the other
2D54 / G {RING} / a big ring, like Latin O
2D55 / G {RING} M.50 .46 L.94 .00 / a big ring with a slanting line through its lower right
2D56 / G M.06 .94 L.06 .5 L.70 .5 L.70 .94 M.38 .5 L.38 .06 / a square cup on a stem
2D57 / G D.09 .88 1.2 D.09 .5 1.2 D.09 .12 1.2 / three dots in a column
2D58 / G D.09 .82 1.2 D.65 .82 1.2 D.37 .5 1.2 D.09 .18 1.2 D.65 .18 1.2 / five dots, one in the middle of a square
2D59 / G {RING} D.47 .5 1.2 / a big ring with a dot inside
2D5A / G {RING} M.50 .54 L.94 1.0 / a big ring with a slanting line through its upper right
2D5B / G W.75 M.64 .94 C.24 .94 .06 .76 .06 .5 C.06 .24 .24 .06 .64 .06 O.64 .77 .17 .17 O.64 .23 .17 .17 / like Latin C with a ring at each end
2D5C / G M.42 .94 L.42 .06 M.02 .5 L.82 .5 / an upright crossed by one bar, like a plus sign
2D5D / G M.06 .94 L.76 .06 M.06 .06 L.76 .94 / like Latin X
2D5E / G W .7 M .74 .94 C .26 .94 .06 .76 .06 .5 C .06 .24 .26 .06 .74 .06 O .74 .77 .17 .17 O .74 .23 .17 .17 M .06 .5 L .51 .5 e 0+1.5 M .35 .68 L .35 .32 b 0+1.5 e 0+1.5 / like Latin C with a ring at each end and a small plus sign inside
2D5F / G M.66 .94 L.06 .94 L.06 .06 L.66 .06 M.06 .5 L.64 .5 M.37 .72 L.37 .28 / like Latin E with a short upright across its middle bar
2D60 / G M.06 .06 L.48 .94 L.90 .06 Z / a triangle that stands on its base
2D61 / G M.06 .94 L.06 .06 L.68 .06 L.68 .94 / like Latin U with square corners
2D62 / G M.60 .94 L.06 .80 L.52 .5 L.08 .06 / a zigzag open at the foot
2D63 / G M.06 .94 C.06 .74 .22 .64 .47 .64 C.72 .64 .88 .74 .88 .94 M.06 .06 C.06 .26 .22 .36 .47 .36 C.72 .36 .88 .26 .88 .06 M.47 .94 L.47 .06 / an upright with a cup at the top and an arch at the foot
2D64 / G M.06 .06 L.06 .94 L.40 .62 / a stem with a short slanting arm down from its top
2D65 / G M.06 .94 C.06 .78 .22 .70 .47 .70 C.72 .70 .88 .78 .88 .94 M.06 .06 C.06 .22 .22 .30 .47 .30 C.72 .30 .88 .22 .88 .06 M.47 .94 L.47 .06 M.04 .5 L.90 .5 / an upright with a cup at the top, a bar across the middle and an arch at the foot
2D66 / G M.70 .84 L.06 .5 L.70 .16 / like a "less than" sign
2D67 / G M.02 .5 L.30 .5 M.52+1 .5 L.80+1 .5 / two short bars side by side
2D6F / G M.05 .95 L.05 .73 L.33 .73 L.33 .95 / a small square cup at the top, after a letter
2D70 / G M.04 -.16 C.50 -.06 .82 .30 .92 .96 / a long curve that rises from below the line to the right: punctuation
""")
JOINERS = (0x2D7F,)                                         # the consonant joiner: invisible, it only tells software that two consonants belong together
DOTS = {0x2D36, 0x2D3E, 0x2D42, 0x2D46, 0x2D48, 0x2D57, 0x2D58, 0x2D51, 0x2D67, 0x2D6F, 0x2D70, 0x2D4F}
ABOUT = ("Tifinagh letters stand on the line and are all the same height, except the small ring for the vowel a. They are built from straight lines, rings and dots.\n"
         "Many letters differ by one bar or one dot. U+2D7F, the consonant joiner, is invisible.")
alphabet(globals(), FORMS, words=NOTES, arms={0x2D30}, pairs=lambda a, b: a not in DOTS and b not in DOTS)
QA = dict(
    code="Tfng", ocr=None, letters=[chr(u) for u in FORMS if u not in (0x2D6F, 0x2D70)], words="ⵜⴰⵎⴰⵣⵉⵖⵜ ⵜⵉⴼⵉⵏⴰⵖ ⴰⵣⵓⵍ ⴰⵎⴰⵏ ⴰⴷⵔⴰⵔ ⵉⴳⴻⵔ ⴰⵙⵙ ⵢⵓⵙ ⴰⵡⴰⵍ ⴰⵅⵅⴰⵎ ⵇⵇⵉⵎ ⵄⵍⵉ ⵚⴱⴰⵃ ⵟⵟⴰⵍⴱ ⵥⵓⵕ ⵛⵛⵉⵀ", ref="ⴱ",
    trusted=["npm/noto-sans-tifinagh", "freefont/FreeSans.ttf", "dejavu/DejaVuSans.ttf", "tagmukay/Tagmukay-Regular.ttf"],
    pointed="ⵉⵎⴷⴰⵏⴻⵏ ⴰⴽⴽⵯ ⵜⵜⵍⴰⵍⴻⵏ ⴷ ⵉⵍⴻⵍⵍⵉⵢⴻⵏ ⵎⵙⴰⵡⴰⵏ ⴷⵉ ⵍⵃⵡⵕⵎⴰ ⴷ ⵢⵉⵣⴻⵔⴼⴰⵏ")
ACCEPTED = {"a sharp corner in bold, drawn like the corners of Arbux Sans's Z, N and M": "ⴳⴴⴵⴽⴿⵇⵍⵒⵠⵤ"}      # looked at zoomed in (qa_zoom.py)
