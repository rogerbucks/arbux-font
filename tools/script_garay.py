"""Arbux Garay: original drawings for the script Assane Faye made in 1961 for Wolof in Senegal. A preview until native readers approve it.

Leaning strokes, peaks and rings; capitals are the small letters inside a big swinging bow. Drawn with tools/alphabet.py. What every character must look like: docs/scripts/garay.txt.
"""
from alphabet import alphabet, table

SCRIPT = dict(tag="gara", lang="wo-Gara", rtl=True)
GALLERY = ("Africa", None, None)
FORMS, NOTES = table("""
10D40 / G O .44 .48 .39 .45 / like the digit 0
10D41 / G M .05 .96 L .05 .00 / a plain upright
10D42 / G M .27 .94 L .05 .17 L .25 -.06 / a leaning stroke with a short foot that slants down to the right
10D43 / G M .32 .94 L .05 .40 L .34 .40 L .10 .00 / a zigzag like a flash of lightning
10D44 / G M .32 .94 L .05 .40 L .34 .40 L .10 .00 L .44 .00 / a zigzag like a flash of lightning, with a foot
10D45 / G O .31 .69 .27 .27 M .31 .42 L .31 .00 / a ring on a stem
10D46 / G O .31 .69 .29 .27 M .31 .96 L .31 .00 / a ring with a stem through it
10D47 / G M .40 .96 L .40 .00 M .40 .95 L .25 .95 C .12 .95 .07 .88 .07 .80 C .07 .69 .13 .63 .25 .63 L .40 .63 M .25 .63 C .12 .63 .04 .56 .04 .46 C .04 .35 .12 .28 .25 .28 L .40 .28 / like Latin B turned round, on a stem
10D48 / G M 1.09 .57 C .79 .50 .40 .52 .21 .65 C .06 .75 .00 .87 .05 .92 C .12 .99 .20 .96 .28 .85 C .40 .67 .48 .35 .60 .00 L .93 .93 / like Latin V with a bar that loops over at the left
10D49 / G M .06 .96 L .06 .00 M .06 .95 L .23 .95 C .38 .95 .48 .87 .48 .74 C .48 .61 .38 .52 .23 .52 L .06 .52 / like Latin P
10D4A / G M .06 .00 L .37 .63 / a stroke that leans to the right
10D4B / G M .06 .63 L .37 .00 / a stroke that leans to the left
10D4C / G D .13 .42 1.7 M .23 .42 C .24 .25 .17 .12 .06 .00 / like a big comma on the line
10D4D / G M .38 .65 C .23 .58 .19 .51 .21 .42 C .25 .33 .31 .27 .29 .21 C .27 .13 .15 .06 .04 -.01 / like a small leaning letter S
10D4E / G M .05 .05 L .80 .05 / a long bar on the line
10D4F / G M .41 .29 C .37 .36 .31 .38 .24 .38 C .12 .38 .04 .31 .04 .19 C .04 .08 .12 .00 .24 .00 C .32 .00 .38 .03 .42 .10 / like a small Latin c
10D50 / G M .47 1.17 C .47 1.27 .52 1.31 .58 1.30 C .69 1.27 .81 1.14 .81 .91 C .81 .56 .75 .34 .63 .20 C .52 .07 .30 .02 .04 -.01 M .48 .90 C .35 .84 .26 .78 .26 .69 C .26 .58 .37 .48 .37 .37 C .37 .24 .26 .13 .04 -.01 / a leaning letter S whose foot swings round and over it at the right
10D51 / G M .35 .90 C .35 1.12 .52 1.21 .88 1.21 C 1.40 1.21 1.68 .93 1.68 .45 C 1.68 .13 1.55 .00 1.31 .00 L .20 .00 C .09 .00 .04 .07 .04 .15 C .04 .26 .11 .31 .22 .31 L 1.01 .31 C 1.16 .31 1.24 .37 1.24 .47 C 1.24 .53 1.21 .58 1.18 .62 / a flat fold with a hook inside a big bow that is open at the left
10D52 / G M .04 .00 L .35 .60 L .65 .00 L .94 .60 L 1.25 .00 M .35 .60 C .56 .97 .75 1.09 .91 1.09 C 1.06 1.09 1.18 1.03 1.27 .95 / like Latin M with an arch from its first top to the right
10D53 / G M .35 .61 L .06 .00 L 1.25 .00 C 1.44 .00 1.53 .19 1.53 .48 C 1.53 .97 1.23 1.20 .71 1.20 C .34 1.20 .20 1.08 .20 .90 / an angle whose foot swings round and over it, open at the left
10D54 / G W 0.8 M .04 .00 L .35 .60 L .64 .00 L 1.57 .00 M .04 .00 L 1.29 1.14 C 1.47 1.29 1.57 1.08 1.53 .75 b 0+1 / a peak with a long foot, crossed by a long slanting stroke that hooks down at the right
10D55 / G M 1.26 1.21 L .65 -.05 M 1.19 1.08 C 1.03 1.18 .88 1.20 .75 1.20 C .48 1.20 .35 1.04 .35 .86 C .35 .71 .45 .61 .60 .61 L .96 .61 M .60 .61 C .20 .61 .05 .48 .05 .30 C .05 .09 .19 -.05 .39 -.05 L .67 -.05 C .99 -.12 1.27 .19 1.44 .56 C 1.60 .93 1.53 1.31 1.42 1.53 C 1.31 1.77 1.14 1.86 .88 1.85 / like a handwritten letter B turned round, with a big bow up its right side
10D56 / G M .65 1.20 L .04 .00 M 1.25 1.20 L .63 .00 M .50 1.49 C .65 1.62 .82 1.68 1.01 1.68 C 1.45 1.68 1.75 1.27 1.75 .76 C 1.75 .26 1.38 -.33 .67 -.33 C .41 -.33 .22 -.26 .11 -.15 / two leaning strokes inside a big bow that is open at the left
10D57 / G O .56 .90 .30 .30 M .39 .63 L .06 .00 C .78 .02 1.23 .52 1.23 1.08 C 1.23 1.40 1.03 1.62 .80 1.62 C .69 1.62 .62 1.59 .54 1.51 / a ring on a leaning stem whose foot swings round and over it
10D58 / G M .05 .00 L .35 .61 L .65 .00 L 1.25 1.20 M .05 .00 L 1.42 1.01 C 1.62 1.18 1.57 1.38 1.44 1.51 C 1.31 1.66 1.10 1.60 1.08 1.36 / like Latin N with a long right arm, crossed by a slanting stroke that loops over at the top
10D59 / G M .64 1.20 L .05 .00 M 1.24 1.20 L .64 .00 M .35 .60 L 1.03 .60 C 1.34 .62 1.49 .78 1.60 1.01 C 1.75 1.32 1.64 1.62 1.42 1.81 C 1.29 1.92 1.12 1.92 .99 1.85 / like a leaning letter H whose bar goes on to the right and swings up and over
10D5A / G M 1.13 1.08 C 1.03 1.18 .93 1.19 .82 1.19 C .39 1.19 .05 .82 .05 .41 C .05 .13 .15 .00 .35 .00 C .65 .00 .91 .28 .97 .60 L .36 .60 C .39 .34 .63 .00 .90 .00 C 1.10 .00 1.23 .09 1.25 .32 / a hanging triangle on two crossing curves, the left one swinging up and over
10D5B / G M 1.13 1.08 C 1.03 1.18 .93 1.19 .80 1.19 C .35 1.19 .05 .82 .05 .41 C .05 .13 .09 .00 .26 .00 L 1.59 .00 L .69 .60 L .69 .00 / a triangle on a long foot that swings up and over at the left
10D5C / G M .04 .00 L .35 .59 C .45 .41 .54 .00 .75 .00 C .91 .00 .99 .24 .99 .47 C .99 .88 .84 1.17 .63 1.17 C .37 1.17 .24 1.10 .26 .88 / a peak that runs down into a bowl and swings up and over it
10D5D / G M 1.12 1.08 C 1.01 1.18 .91 1.20 .80 1.20 C .35 1.20 .05 .82 .05 .41 C .05 .13 .11 .00 .28 .00 L 1.68 .00 L 1.38 .59 L 1.08 .00 L .78 .59 L .48 .00 / two peaks on a long foot that swings up and over at the left
10D5E / G M 1.15 .73 C 1.29 .80 1.29 .90 1.21 .99 C 1.12 1.16 .90 1.20 .73 1.20 C .35 1.20 .06 .97 .05 .69 C .04 .52 .11 .45 .28 .43 C .08 .24 .04 -.07 .31 -.32 C .41 .15 .78 .34 1.29 .28 / two hollow curves that meet in a point below the line, under a big hook
10D5F / G M 1.77 .90 C 1.72 1.12 1.60 1.19 1.45 1.19 C .97 1.19 1.03 .56 .67 .17 C .50 .00 .39 .00 .30 .00 C .13 .00 .05 .13 .05 .30 C .05 .48 .19 .59 .37 .59 C .82 .59 1.03 .00 1.45 .00 C 1.79 .00 2.02 .35 2.02 .73 C 2.02 1.25 1.68 1.55 1.16 1.55 C .82 1.55 .60 1.40 .48 1.19 / a loop on its side whose ends cross and swing up, the lower one round and over the other
10D60 / G W 0.6 M 1.13 1.08 C 1.03 1.18 .91 1.20 .80 1.20 C .35 1.20 .05 .82 .05 .41 C .05 .13 .09 .00 .24 .00 L 1.49 .14 L .69 .59 L .69 .06 M 1.04 .08 C 1.16 -.07 1.31 -.09 1.44 -.06 C 1.53 -.03 1.59 .02 1.62 .09 e 0+3 / a triangle on a foot that swings up and over at the left, with a small hook under its right end
10D61 / G M .92 .60 L 1.23 .00 L .05 .00 C .11 .28 .15 .47 .24 .67 C .41 1.03 .62 1.20 .91 1.20 C 1.06 1.20 1.16 1.16 1.23 1.08 / an angle that opens to the left on a foot that swings up and over at the left
10D62 / G M .90 1.14 C .71 1.23 .43 1.21 .22 1.10 C .02 .99 .00 .65 .15 .48 L .26 .43 C .09 .35 .04 .26 .05 .17 C .06 .04 .17 -.02 .32 .00 C .58 .02 .79 .19 .79 .39 C .79 .54 .73 .62 .64 .62 C .54 .62 .48 .54 .48 .46 C .48 .35 .60 .31 .71 .34 C .90 .37 1.08 .67 1.25 .91 / a small loop with a long arm to the upper right, whose foot swings up at the left in two waves
10D63 / G W 0.4 M .63 .81 C .52 .84 .50 .93 .54 1.03 C .63 1.18 .80 1.20 1.08 1.20 C 1.64 1.20 1.94 .93 1.95 .41 C 1.96 -.04 1.73 -.28 1.42 -.34 C .99 -.39 .47 -.37 .22 -.28 C .06 -.20 .00 -.07 .06 .06 L .18 .34 L .18 .13 C .18 .05 .22 .00 .32 .00 L 1.68 .00 L .63 .60 L .63 .00 / a triangle on a long foot with a small peak at the left, inside a big bow that runs right round it
10D64 / G M .20 .90 C .22 1.14 .39 1.20 .76 1.20 C 1.27 1.20 1.54 .93 1.54 .45 C 1.54 .15 1.44 .00 1.27 .00 L .05 .00 L .35 .61 M .42 .00 L .60 .50 M .76 .00 L .90 .41 / three leaning strokes that get shorter, on a foot that swings round and over them, open at the left
10D65 / G M 1.42 .75 C 1.57 .75 1.64 .86 1.60 .95 C 1.55 1.06 1.34 1.10 1.16 1.08 C .54 1.03 .06 .65 .06 .28 C .06 .07 .19 .00 .37 .00 C .60 .00 .71 .07 .69 .26 C .73 .07 .80 .00 .90 .00 C 1.03 .00 1.08 .09 1.06 .28 C 1.10 .07 1.21 .00 1.34 .00 C 1.59 .00 1.60 .22 1.42 .34 / three small bowls in a row under a big bow that is open at the right
10D6E / G M .71 .63 L .40 .00 M .59 .38 L .04 .31 / a leaning stroke with a slanting bar at its left
10D6F / G M .06 .46 L .52 .00 M .52 .46 L .06 .00 / a small letter x
10D70 / G M .51 .93 C .31 .81 .25 .73 .27 .62 C .31 .48 .42 .42 .40 .33 C .38 .21 .19 .08 .05 .02 / a leaning letter S
10D71 / G M 1.21 .63 C 1.25 .59 1.27 .53 1.27 .48 C 1.27 .38 1.19 .32 1.04 .32 L .21 .32 C .10 .32 .04 .25 .04 .15 C .04 .06 .10 .00 .21 .00 L 1.31 .00 / a flat fold with a hook at its upper right end
10D72 / G M .05 .00 L .37 .62 L .67 .00 L .98 .62 L 1.29 .00 / like a low Latin M with slanting sides
10D73 / G M .37 .63 L .05 .00 L 1.31 .00 / an angle that opens to the upper right
10D74 / G M .05 .00 L .37 .62 L .67 .00 L 1.62 .00 / a peak with a long foot to the right
10D75 / G M 1.31 1.24 L .69 .00 M 1.24 1.12 C 1.08 1.21 .92 1.24 .79 1.24 C .50 1.24 .37 1.08 .37 .88 C .37 .73 .46 .62 .62 .62 L 1.00 .62 M .62 .62 C .21 .62 .05 .50 .05 .31 C .05 .12 .19 .00 .40 .00 L .69 .00 / like a handwritten letter B turned round
10D76 / G M .67 1.24 L .06 .00 M 1.29 1.24 L .67 .00 / two leaning strokes side by side
10D77 / G O .58 .92 .31 .31 M .40 .65 L .06 .00 / a ring on a leaning stem
10D78 / G M .05 .00 L .37 .62 L .67 .00 L 1.29 1.24 / like Latin N with a long right arm
10D79 / G M .66 1.24 L .05 .00 M 1.29 1.24 L .67 .00 M .37 .62 L .98 .62 / like a leaning letter H
10D7A / G M .05 .33 C .08 .10 .19 .00 .35 .00 C .65 .00 .94 .29 1.00 .62 L .36 .62 C .40 .31 .67 .00 .94 .00 C 1.13 .00 1.25 .10 1.27 .33 / a hanging triangle on two crossing curves
10D7B / G M .09 .35 L .07 .19 C .06 .06 .12 .00 .23 .00 L 1.60 .00 L .66 .62 L .66 .00 / a triangle on a long foot with a hook at the left
10D7C / G M .04 .00 L .37 .62 C .46 .40 .54 .00 .77 .00 C .98 .00 1.02 .23 .94 .44 / a peak that runs down into a bowl
10D7D / G M .02 .00 L 1.60 .00 L 1.28 .62 L .98 .00 L .67 .62 L .37 .00 / two peaks on a long foot
10D7E / G M .51 .62 C .08 .52 -.12 .02 .27 -.33 C .38 .15 .77 .35 1.27 .29 / two hollow curves that meet in a point below the line
10D7F / G M 1.83 .92 C 1.77 1.15 1.65 1.22 1.50 1.22 C 1.00 1.22 1.06 .58 .69 .17 C .54 .00 .40 .00 .31 .00 C .13 .00 .05 .13 .05 .31 C .05 .50 .19 .61 .38 .61 C .85 .61 1.06 .00 1.50 .00 C 1.69 .00 1.81 .08 1.87 .19 / a loop on its side whose ends cross, one swinging up and one along the line
10D80 / G W 0.6 M .09 .35 L .07 .19 C .06 .06 .10 .00 .21 .00 L 1.50 .14 L .67 .62 L .67 .06 M 1.06 .09 C 1.17 -.07 1.31 -.10 1.44 -.06 C 1.52 -.03 1.58 .02 1.62 .10 e 0.03+3 / a triangle on a foot with a hook at the left and a small hook under its right end
10D81 / G M .97 .62 L 1.29 .00 L .05 .00 / an angle that opens to the upper left
10D82 / G M .04 -.01 C .33 .02 .53 .19 .53 .40 C .53 .56 .46 .63 .38 .63 C .27 .63 .20 .56 .20 .47 C .20 .37 .31 .32 .42 .35 C .62 .38 .83 .69 1.00 .94 / a small loop with a long arm to the upper right and a tail to the left
10D83 / G M .05 .00 L .23 .37 L .23 .15 C .23 .05 .28 .00 .38 .00 L 1.75 .00 L .66 .62 L .66 .00 / a triangle on a long foot with a small peak at the left
10D84 / G M .37 .62 L .05 .00 L 1.33 .00 M .44 .00 L .62 .54 M .81 .00 L .95 .44 / three leaning strokes that get shorter, on a foot
10D85 / G M .05 .00 L .48 .00 C .65 .00 .73 .10 .69 .29 C .75 .08 .83 .00 .92 .00 C 1.06 .00 1.12 .10 1.08 .31 C 1.13 .08 1.23 .00 1.35 .00 C 1.60 .00 1.62 .23 1.42 .35 / three small bowls in a row with a foot at the left
10D8E / G M .06 .62 L .63 .62 M .37 .62 L .06 .00 / like a small leaning letter T
10D8F / G M .05 .00 L .62 .00 M .63 .62 L .33 .00 / like a small leaning letter T upside down
""")
MARKS_ = {
    0x10D69: ("top", "D 0 .24 1.2 M .06 .24 C .07 .14 .02 .07 -.06 .02", "a comma above"),
    0x10D6A: ("top", "M -.24 .04 L 0 .24 L .24 .04", "a roof above"),
    0x10D6B: ("top", "D 0 .12 1.2", "a dot above"),
    0x10D6C: ("top", "D -.17 .12 1.2 D .17 .12 1.2", "two dots above"),
    0x10D6D: ("top", "M -.28 .1 L .28 .1", "a bar above"),
}
ABOUT = "Garay runs from right to left. Its consonants have capitals and small letters. A capital is the small letter with a big curve that swings round or over it. Vowels and marks have one form."
alphabet(globals(), FORMS, words=NOTES, bold=0.85, depth=0.35, marks=MARKS_, pairs=lambda a, b: False)
METRICS = (1410, -410)
_l = [chr(u) for u in FORMS]
_words = " ".join("".join(_l[(i * a + b) % len(_l)] for a, b in ((1, 0), (7, 3), (5, 1), (3, 2))[:2 + i % 3]) for i in range(len(_l)))
_m = [chr(u) for u in MARKS_]; _words += " " + " ".join(l + m for l in _l[:60] if l != "᜕" for m in _m)
QA = dict(
    code="Gara", ocr=None, letters=[c for c in _l if c not in ""], words=_words, ref="𐵅", marks=_m, joined=False,
    trusted=["npm/wolof-garay"], pointed=_words, room=(-560, 1830))
ACCEPTED = {"a sharp corner in bold, drawn like the corners of Arbux Sans's Z, N and M": "𐵃𐵄𐵓𐵗𐵛𐵝𐵠𐵡𐵣𐵤𐵳𐵻𐵽𐶀𐶁𐶃𐶄", "where two strokes meet": "𐵇𐵉𐵩"}      # looked at zoomed in (qa_zoom.py)
