"""Arbux Mandaic: original drawings for Mandaic, the language of the Mandaeans of Iraq and Iran. A preview until native readers approve it.

Letters that join along a bar on the line. Drawn with tools/alphabet.py. What every character must look like: docs/scripts/mandaic.txt.
"""
from alphabet import alphabet, table

FORMS, NOTES = table("""
840 / G (i O .46 .31 .33 .30 ) (r M 1.00 .06 L .23 .06 C .06 .06 .10 .27 .21 .39 C .33 .52 .42 .58 .52 .58 C .73 .58 .90 .39 .92 .06 ) J .92 .06 1.00 .06 / a ring; joined, an arch on the line
841 / G M .75 .95 L .35 .52 L 1.04 .52 C 1.37 .52 1.44 .66 1.44 .98 M .90 .52 L .90 .06 L 1.54 .06 M .90 .06 L .10 .06 J .10 .06 1.54 .06 / like a slanting letter Z with a cup at its right, on a stem over a long bar
842 / G M .08 .06 L .75 .06 C .38 .46 .19 .77 .19 1.06 C .19 1.23 .29 1.38 .46 1.38 C .65 1.38 .77 1.25 .77 1.10 C .77 .90 .63 .83 .46 .83 C .37 .83 .29 .85 .23 .88 J .08 .06 .75 .06 / a bar whose right end turns up into a tall stroke with a ring at its top
843 / G M .42 .98 L .42 .54 L 1.00 .54 M 1.00 .96 L 1.00 .06 L .08 .06 J .08 .06 1.00 .06 / like the digit 4 with a bar at its foot
844 / G M .08 .06 C .42 .06 .63 .11 .63 .36 M .63 .34 C .63 .15 .73 .06 .87 .06 C 1.02 .06 1.10 .19 1.10 .36 M 1.10 .34 C 1.10 .15 1.19 .06 1.33 .06 (i C 1.48 .06 1.56 .21 1.54 .44 ) J .08 .06 1.35 .06 / a bar with three small teeth; joined at the right, two teeth
845 / G (i M .08 .06 L .33 .06 C .50 .06 .58 .15 .58 .25 C .58 .38 .48 .52 .40 .63 ) (r M .08 .06 L .65 .06 M .33 .06 L .33 .63 ) J .08 .06 .58 .06 / a small stroke that bends round to a bar on the line; joined at the right, a short stem on a bar
846 / G M .17 1.34 L .17 -.30 (r M .17 .22 C .19 .11 .27 .06 .38 .06 ) J .38 .06 .38 .06 / a tall stem that goes below the line
847 / G M .21 .06 C .04 .06 .06 .28 .21 .36 C .40 .49 .67 .61 .90 .61 C 1.17 .61 1.31 .34 1.31 .22 C 1.31 .11 1.17 .06 1.02 .06 Z (r M 1.29 .34 C 1.33 .15 1.37 .06 1.52 .06 ) J 1.52 .06 1.52 .06 / a flat ring that rises to the right
848 / G M .08 .06 L 1.08 .06 M .35 .06 L .73 1.07 C .83 1.28 .92 1.39 1.04 1.39 C 1.21 1.39 1.29 1.22 1.23 1.01 L .90 .06 J .08 .06 1.08 .06 / two leaning strokes joined at the top, on a bar
849 / G M .48 .58 C .29 .41 .12 .22 .12 .14 C .12 .06 .17 .06 .25 .06 L .67 .06 J .25 .06 .67 .06 / a slanting stroke whose foot turns to the right
84A / G M 1.00 .64 C .81 .47 .63 .29 .63 .18 C .63 .06 .69 .06 .79 .06 L 1.10 .06 C 1.08 -.05 .88 -.40 .62 -.65 (n C .42 -.44 .23 .00 .13 .45 ) (l C .46 -.36 .35 .06 .08 .06 ) J .08 .06 1.10 .06 / a slanting stroke with a flat foot, that runs into a deep v below the line
84B / G M .58 1.31 L .58 .06 L .10 .06 J .10 .06 .58 .06 / a tall stem whose foot turns to the left
84C / G M .88 .96 L .35 .58 L 1.65 .58 M 1.65 .98 (i L 1.65 -.31 ) (r L 1.65 .31 C 1.65 .13 1.73 .06 1.87 .06 ) M .94 .58 C 1.17 .58 1.25 .44 1.25 .31 C 1.25 .15 1.15 .06 .92 .06 L .06 .06 J .06 .06 1.87 .06 / like the digit 2 turned round, whose upper bar runs into a long stem at the right
84D / G (n M .12 .44 C .21 -.02 .33 -.40 .48 -.65 ) (l M .08 .06 C .31 .06 .33 -.21 .48 -.65 ) C .75 -.31 .92 .13 .88 .44 (r M .88 .40 C .88 .17 .98 .06 1.13 .06 ) J .08 .06 1.13 .06 / a deep v that goes below the line
84E / G M .06 .06 C .38 .06 .58 .09 .58 .40 M .58 .34 C .58 .13 .69 .06 .92 .06 L 1.42 .06 C 1.63 .06 1.71 .13 1.71 .27 C 1.71 .50 1.56 .61 1.37 .61 C 1.12 .61 .92 .32 .85 .06 J .06 .06 1.50 .06 / a wide loop on the line, with a tooth and a bar at its left
84F / G M .90 .98 L .38 .61 L 1.10 .61 C 1.35 .61 1.44 .46 1.44 .30 C 1.44 .13 1.29 .06 1.06 .06 L .06 .06 J .06 .06 1.17 .06 / like the digit 2 turned round, with a slanting stroke at its top
850 / G M 1.13 .06 L .88 .06 C .69 .06 .62 .20 .62 .34 C .62 .51 .73 .63 .90 .63 C 1.08 .63 1.17 .47 1.17 .30 C 1.17 -.07 .87 -.49 .63 -.70 (n C .42 -.45 .25 -.03 .13 .43 ) (l C .46 -.45 .38 .06 .08 .06 ) J .08 .06 1.13 .06 / like the digit 9 that runs into a deep v below the line
851 / G (n M .12 .43 C .21 -.03 .33 -.41 .48 -.64 ) (l M .08 .06 C .31 .06 .33 -.20 .48 -.64 ) C .71 -.35 .87 .09 .87 .38 M .87 .34 C .87 .17 .96 .06 1.08 .06 C 1.23 .06 1.33 .20 1.33 .38 M 1.33 .34 C 1.33 .17 1.42 .06 1.56 .06 (i C 1.73 .06 1.81 .20 1.77 .45 ) J .08 .06 1.58 .06 / a deep v that goes below the line, with small teeth at its right
852 / G M .69 .97 L .31 .60 L 1.40 .60 M 1.40 .97 L 1.40 .06 L .06 .06 M .65 .60 C .88 .60 .96 .45 .96 .33 C .96 .16 .85 .06 .65 .06 J .06 .06 1.40 .06 / a slanting stroke, two bars and a stem at the right, with a small arch between the bars
853 / G M .71 .97 L .33 .58 L 1.33 .58 M 1.33 .97 L 1.33 .06 L .06 .06 J .06 .06 1.33 .06 / a slanting stroke, two bars and a stem at the right
854 / G M .67 .06 L .35 .06 C .15 .06 .08 .20 .08 .35 C .08 .52 .21 .64 .37 .64 C .67 .64 .69 .06 .81 -.46 C .92 .06 .96 .64 1.29 .64 C 1.46 .64 1.58 .52 1.58 .35 C 1.58 .16 1.44 .06 1.23 .06 L .94 .06 J 1.23 .06 1.35 .06 / two rings side by side that meet in a deep point below the line
855 / G M .40 .64 C .56 .47 .62 .31 .62 .22 C .62 .10 .50 .06 .33 .06 L .08 .06 M .50 .50 C .75 .50 .90 .52 1.02 .64 M 1.02 .98 (i L 1.02 -.30 ) (r L 1.02 .27 C 1.02 .12 1.10 .06 1.23 .06 ) J .08 .06 1.23 .06 / a small bent stroke joined to a long stem at its right
856 / G M .50 .62 C .31 .44 .13 .23 .13 .15 C .13 .06 .19 .06 .27 .06 L 1.38 .06 M 1.25 .62 C 1.08 .46 .88 .27 .88 .17 C .88 .06 .94 .06 1.04 .06 J 1.35 .06 1.38 .06 / two slanting strokes on one bar
857 / G M .50 .62 C .31 .44 .13 .23 .13 .15 C .13 .06 .19 .06 .27 .06 L 1.15 .06 M .96 .62 C 1.12 .25 1.29 -.29 1.46 -.69 C 1.71 -.42 1.98 -.13 2.04 .06 L 1.73 .06 C 1.60 .06 1.58 .13 1.58 .19 C 1.58 .29 1.75 .46 1.94 .62 J 2.04 .06 2.04 .06 / a slanting stroke on a bar, joined to a deep v below the line and a second slanting stroke
858 / G M .71 .63 C .42 .46 .13 .23 .13 .13 C .13 .06 .38 -.00 .71 -.00 C .38 -.16 .12 -.33 .12 -.47 C .12 -.56 .42 -.66 .71 -.73 J .71 .06 .71 .06 / like the digit 3 turned round, going below the line
85E / G W .3 O .43 .12 .37 .37 O .43 .12 .155 .155 / a sign that divides text: a ring inside a ring
""")
MARKS_ = {
    0x859: ("bot", "D -.17 -.1 D .17 -.1", "the sign for a foreign sound: two dots below"),
    0x85A: ("bot", "M -.24 -.1 L .24 -.1", "the sign that makes a vowel long: a bar below"),
    0x85B: ("bot", "D 0 -.1", "the sign for a doubled consonant: a dot below"),
}
ABOUT = "Mandaic letters stand on a bar that runs along the line and join their neighbours there, from right to left. Many rise high, and some go deep below the line. Three signs stand below a letter."
alphabet(globals(), FORMS, words=NOTES, bold=0.8, high=0.85, depth=0.35, marks=MARKS_)
LEANING = 140                                              # see varstroke.py
METRICS = (1010, -480)
_l = [chr(u) for u in FORMS]
_words = " ".join("".join(_l[(i * a + b) % len(_l)] for a, b in ((1, 0), (7, 3), (5, 1), (3, 2))[:2 + i % 3]) for i in range(len(_l)))
_m = [chr(u) for u in MARKS_]; _c = [c for c in _l if c.isalpha()]; _words += " " + " ".join("".join(l + _m[(i * 3 + j) % len(_m)] for j, l in enumerate(_c[i:i + 3])) for i in range(0, 25, 2))
QA = dict(pad=48,
    code="Mand", ocr=None, letters=[c for c in _l if c not in "ꥒᨙᨚ᜕᜴ߺᮂᮡᮦᮧ᮪ᤣᤤᤥᤦᤩᤫᤰᤱᤳᤴᤵᤶᤷᤸꯣꯤꯦꯧ꯬ꫫꫮꫯꫵᰤᰥᰦᰧᰨᰩᰪᰫᰴᰵꨯꨰꨳꨴꩍᯧᯪᯫᯬᯮ᯲᯳"], words=_words, ref="ࡃ", marks=_m, joined=False,
    trusted=["npm/noto-sans-mandaic", "noto/NotoSansMandaic-Regular.ttf"], pointed=_words, room=(-800, 1330))
ACCEPTED = {"a sharp corner in bold, drawn like the corners of Arbux Sans's Z, N and M": "ࡌࡏࡗ", "where two strokes meet": "ࡕ"}      # looked at zoomed in (qa_zoom.py)
