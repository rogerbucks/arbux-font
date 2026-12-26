"""Arbux Batak: original drawings for the Batak languages of northern Sumatra. A preview until native readers approve it.

Wide letters of bent bars and long curves. Drawn with tools/alphabet.py. What every character must look like: docs/scripts/batak.txt.
"""
from alphabet import alphabet, table

FORMS, NOTES = table("""
1BC0 / G M .09 .55 C .25 .32 .35 .09 .62 .09 C .96 .09 1.42 .94 1.80 .94 C 2.13 .94 2.27 .65 2.32 .18 C 2.00 .17 1.68 .12 1.38 .06 / the vowel a: a wave whose right end turns back along the line
1BC1 / G M .08 .55 C .24 .32 .35 .09 .62 .09 C .96 .09 1.41 .94 1.79 .94 C 2.09 .94 2.20 .71 2.25 .39 M 1.73 .06 L 2.35 .06 / the vowel a of Simalungun: a wave over a short bar at the right
1BC2 / G M .06 .84 C .34 1.05 .87 1.13 1.15 .88 M .50 .06 C .81 .52 1.19 1.07 1.72 1.07 C 1.98 1.07 2.10 .94 2.10 .77 C 2.10 .50 1.77 .28 1.57 .06 / ha: a long arch crossed by a bent bar at the left
1BC3 / G M .06 .70 C .51 .98 1.58 1.03 2.16 .74 M .56 .06 L 1.06 .06 M 1.64 .06 L 2.12 .06 / ha of Simalungun: a wide bent bar over two short bars
1BC4 / G M .06 .81 C .58 1.09 1.75 1.13 2.15 .84 C 1.91 .62 1.70 .34 1.53 .06 M .60 .06 C .73 .28 .90 .47 1.04 .62 / ha of Mandailing: a wide bent bar that turns down to the left, with a slanting stroke under it
1BC5 / G M 1.09 .44 C .82 .26 .66 .06 .46 .06 C .21 .06 .06 .26 .06 .52 C .06 .87 .50 1.06 1.09 1.06 C 1.69 1.06 2.13 .87 2.13 .50 C 2.13 .23 2.00 .06 1.78 .06 C 1.54 .06 1.29 .28 1.09 .44 Z / ba: a wide ring with a dent in its foot
1BC6 / G O 1.00 .55 .94 .51 / ba of Karo: a wide ring
1BC7 / G M .07 .84 C .48 .91 1.22 .92 1.65 .88 / pa: one bent bar, standing high
1BC8 / G M .10 .65 C .23 .46 .36 .35 .53 .35 C .81 .35 1.13 .69 1.44 .69 C 1.65 .69 1.78 .57 1.89 .42 / pa of Simalungun: a low wave in the middle
1BC9 / G M .09 1.19 C .51 1.25 1.04 1.25 1.47 1.20 O 1.23 .43 .75 .40 / na: a wide ring under a bar
1BCA / G M .08 1.41 C .48 1.48 .90 1.48 1.26 1.42 M .27 1.00 C .80 .89 1.46 .61 1.46 .30 C 1.46 .10 1.27 .05 .94 .05 C .56 .05 .39 .13 .39 .36 C .39 .65 1.01 1.02 1.92 1.03 / na of Mandailing: a loop whose ends cross at the top, under a bar
1BCB / G M .61 .06 C .25 .06 .06 .10 .06 .36 C .06 .75 .50 1.06 1.01 1.06 C 1.56 1.06 1.98 .75 1.98 .36 C 1.98 .10 1.82 .06 1.42 .06 / wa: a wide arch whose feet turn in
1BCC / G M .08 .69 C .53 .98 1.57 1.01 2.16 .74 M .14 .06 L .61 .06 M 1.67 .06 L 2.15 .06 / wa of Simalungun: a wide bent bar over two short bars, far apart
1BCD / G M 1.07 .76 C 1.20 .84 1.28 .90 1.28 .98 C 1.28 1.05 .80 1.07 .06 1.04 C .07 .74 .21 .53 .58 .46 C 1.01 .37 1.41 .35 1.46 .05 / wa of Pakpak: like Latin S with a flat top
1BCE / G M .08 .75 C .55 .94 1.61 .98 1.87 .80 C 1.67 .65 1.50 .50 1.39 .36 / ga: a bent bar that turns back to the left, standing high
1BCF / G M .08 .69 C .54 .98 1.58 1.01 2.16 .74 M 1.66 .06 L 2.13 .06 / ga of Simalungun: a wide bent bar over a short bar at the right
1BD0 / G M .10 .69 C .48 .85 1.01 .99 1.49 1.03 M .57 .48 C .90 .37 1.27 .21 1.52 .06 M 1.30 .60 C 1.54 .64 1.81 .64 2.04 .60 / ja: a rising and a falling stroke, with a short bar between them at the right
1BD1 / G M .09 .69 C .48 .85 1.01 .99 1.49 1.03 M .58 .48 C .90 .37 1.27 .21 1.53 .06 / da: a rising stroke over a falling stroke
1BD2 / G M .08 .90 C .51 1.06 1.36 1.09 1.86 .96 M .08 .45 C .57 .61 1.52 .64 1.86 .50 C 1.66 .35 1.52 .22 1.38 .05 / ra: two wide bent bars, the lower one turning down to the left
1BD3 / G M .10 .90 C .48 .93 .90 .93 1.18 .90 M .44 .49 C .90 .53 1.54 .53 1.99 .49 M 1.52 .06 L 1.97 .06 / ra of Simalungun: three bars, each further to the right
1BD4 / G M .08 .90 C .44 .94 .87 .94 1.19 .91 M .41 .92 C .41 .36 .57 .05 .85 .05 C 1.35 .05 1.42 .91 2.16 .91 M 1.25 .29 C 1.56 .17 1.88 .08 2.16 .04 / ma: a deep bowl under a bar, whose right side rises like Latin Y
1BD5 / G M .09 .81 C .35 .99 .78 1.06 1.16 1.02 M .84 .39 C 1.26 .68 1.73 .96 2.17 1.04 M 1.44 .39 C 1.73 .31 2.00 .19 2.18 .05 / ma of Simalungun: a bent bar, a rising stroke and a falling stroke
1BD6 / G M .10 .06 C .58 .41 1.33 .70 1.49 .90 C 1.33 1.10 .32 1.10 .09 .94 C .32 .63 .85 .31 1.37 .07 / ta, southern: like Latin X closed at the top
1BD7 / G M .09 .90 C .28 .92 .60 .92 .83 .90 M .34 .91 C .34 .36 .50 .05 .79 .05 C 1.24 .05 1.27 .79 1.73 .79 C 2.04 .79 2.17 .57 2.17 .34 C 2.17 .10 1.98 .05 1.61 .05 / ta, northern: a bowl under a bar that runs into an arch whose foot turns in
1BD8 / G M .09 1.11 C .46 1.11 .83 1.03 1.13 .88 M 1.91 1.04 C 1.36 1.04 .67 .72 .36 .30 L 1.03 .06 / sa: a curve that rises to the right with a short foot, and a falling stroke that meets its middle
1BD9 / G M .07 .69 C .53 .98 1.59 1.01 2.15 .74 M .88 .06 L 1.35 .06 / sa of Simalungun: a wide bent bar over a short bar in the middle
1BDA / G M .08 .69 C .53 .96 1.59 .99 2.15 .74 M .57 .88 C .81 .62 1.03 .30 1.20 .05 / sa of Mandailing: a wide bent bar with a leg that falls to the right
1BDB / G M .09 .92 C .30 .95 .62 .95 .81 .92 M .33 .94 C .33 .35 .49 .05 .79 .05 C 1.28 .05 1.31 .79 1.75 .79 C 2.02 .79 2.12 .56 2.18 .27 / ya: a bowl under a bar that runs into an arch
1BDC / G M .09 .92 C .30 .95 .62 .95 .81 .92 M .35 .56 C .40 .25 .53 .05 .79 .05 C 1.26 .05 1.31 .79 1.74 .79 C 2.02 .79 2.11 .56 2.18 .27 / ya of Simalungun: a wave of a bowl and an arch, with a bar over the bowl that does not touch it
1BDD / G M 1.44 1.01 C .97 .90 .44 .72 .07 .54 C .44 .37 .97 .18 1.44 .06 / nga: a wide sign that points to the left
1BDE / G M 1.86 .79 C 1.36 .98 .57 .93 .09 .75 C .28 .62 .44 .48 .57 .30 / la: a bent bar with a short leg that falls to the right from its left end
1BDF / G M .07 .68 C .53 .97 1.59 1.00 2.15 .69 M .11 .07 L .58 .07 / la of Simalungun: a wide bent bar over a short bar at the left
1BE0 / G M 1.82 .90 C 1.19 .90 .44 .66 .08 .33 C .32 .27 .53 .17 .70 .06 M .89 .43 C 1.04 .37 1.18 .29 1.29 .19 / nya: a long rising curve with a short foot, and a short stroke under it
1BE1 / G O .49 .48 .44 .46 M .80 .18 C .94 .39 .99 .70 1.21 .70 C 1.45 .70 1.45 .31 1.70 .31 C 1.89 .31 1.97 .48 2.00 .69 / ca: a ring that runs into a small wave
1BE2 / G M .23 1.00 C .74 .85 1.27 .64 1.71 .43 M .10 .07 C .32 .19 .58 .31 .82 .37 / nda: a long falling stroke over a short rising one
1BE3 / G O 1.01 .54 .94 .51 D 1.01 .54 1.5-3 / mba: a wide ring with a dot in its middle
1BE4 / G M .09 .95 C .57 1.12 1.36 1.12 1.81 .97 M .50 .50 C .78 .54 1.10 .54 1.36 .50 M .70 .06 L 1.17 .06 / the vowel i: three bars, the widest at the top
1BE5 / G M .70 .99 C .85 .96 1.01 .96 1.17 .99 M .50 .57 C .74 .52 1.11 .52 1.37 .57 M .07 .18 C .58 .01 1.38 .01 1.80 .18 / the vowel u: three bars, the widest at the foot
1BFC / G W .7 M .41 1.72 C .12 1.71 .05 1.58 .05 1.48 C .05 1.27 .50 1.16 .99 .88 C 1.50 .60 1.95 .52 1.95 .25 C 1.95 .12 1.84 .05 1.59 .01 M 1.59 1.74 C 1.88 1.71 1.95 1.58 1.95 1.48 C 1.95 1.27 1.50 1.16 .99 .88 C .50 .60 .05 .52 .05 .25 C .05 .12 .16 .05 .41 .01 M .05 .88 C .05 1.08 .28 1.08 .50 1.18 C .65 1.29 .78 1.36 .99 1.36 C 1.21 1.36 1.33 1.29 1.50 1.18 C 1.72 1.08 1.95 1.08 1.95 .88 C 1.95 .69 1.72 .69 1.50 .59 C 1.33 .48 1.21 .31 .99 .31 C .78 .31 .65 .48 .50 .59 C .28 .69 .05 .69 .05 .88 Z / a sign that starts a text: three strands plaited together
1BFD / G W .8 M 1.03 1.75 C 1.46 1.49 1.46 1.16 1.03 .88 C .61 .61 .61 .25 1.03 -.06 C 1.46 .25 1.46 .61 1.03 .88 C .61 1.16 .61 1.49 1.03 1.75 Z M .08 .88 C .37 1.31 .74 1.31 1.03 .88 C 1.33 .46 1.70 .46 1.99 .88 C 1.70 1.31 1.33 1.31 1.03 .88 C .74 .46 .37 .46 .08 .88 Z / a sign that divides text: a flower with four leaves
1BFE / G W .8 M .38 1.74 C .14 1.61 .05 1.34 .14 1.08 C .22 .81 .37 .70 .37 .44 C .37 .23 .27 .10 .12 .05 M .87 1.74 C .63 1.61 .54 1.34 .63 1.08 C .71 .81 .86 .70 .86 .44 C .86 .23 .75 .10 .61 .05 M 1.36 1.74 C 1.12 1.61 1.03 1.34 1.12 1.08 C 1.20 .81 1.35 .70 1.35 .44 C 1.35 .23 1.24 .10 1.09 .05 / a sign that ends a part of a text: three tall waves side by side
1BFF / G M .09 1.74 C .66 1.66 .83 1.29 .83 .88 C .83 .48 .66 .12 .09 .05 / a sign that ends a text: a tall round bracket that opens to the left
1BE7 / G M 1.41 .81 C 1.59 .73 1.75 .58 1.84 .45 C 1.75 .33 1.59 .18 1.41 .09 / the vowel e: a small sign that points to the right, after the letter
1BEA / G O 1.81 .46 .40 .38 / the vowel i: a small ring after the letter
1BEB / G M 1.41 .71 L 1.92 .71 M 1.41 .32 L 1.92 .32 / the vowel i of Karo: two short bars after the letter, one over the other
1BEC / G M 1.42 .82 C 1.74 .66 2.10 .34 2.35 .10 M 2.31 .90 C 2.10 .62 1.74 .30 1.43 .09 / the vowel o: a small cross after the letter, like Latin X
1BEE / G M 1.16 .22 C 1.35 .14 1.51 -.02 1.59 -.14 C 1.51 -.26 1.35 -.42 1.16 -.50 / the vowel u: a small sign that points to the right, low after the letter
1BF2 / G M 1.42 .81 C 1.76 .66 2.12 .38 2.37 .10 / the sign that takes the vowel away: a falling stroke after the letter
1BF3 / G M 1.41 .47 C 1.62 .50 1.94 .50 2.14 .47 / the sign that takes the vowel away in other places: a bar after the letter
""")
MARKS_ = {
    0x1BE6: ("top", "M -.86 .06 L -.36 .06 M -.86 .32 L -.36 .32", "the sign that changes ba, wa or ja: two bars above, at the left"),
    0x1BE8: ("top", "M .42 .56 C .56 .5 .7 .4 .76 .31 C .7 .22 .56 .12 .42 .06", "the vowel e of Pakpak: a small sign that points to the right, above, at the right"),
    0x1BE9: ("top", "M -.88 .06 L -.34 .06", "the vowel ee: a bar above, at the left"),
    0x1BED: ("top", "M -.26 .3 L .26 .3 M .44 .56 C .58 .5 .72 .4 .78 .31 C .72 .22 .58 .12 .44 .06", "the vowel o of Karo: a bar and a small sign that points to the right, above"),
    0x1BEF: ("top", "M -.3 .06 C -.12 .18 .1 .28 .28 .32", "the vowel u of Simalungun after sa: a rising stroke above"),
    0x1BF0: ("top", "M -.27 .06 L .27 .06", "a final ng: a bar above"),
    0x1BF1: ("top", "M -.26 .06 L .26 .06 M -.26 .32 L .26 .32", "a final h: two bars above"),
}
ABOUT = "Batak letters are wide and are made of bent bars and long curves, as tall as capitals. Vowel signs stand above or after the letter."
alphabet(globals(), FORMS, words=NOTES, bold=0.78, high=0.92, depth=0.35, marks=MARKS_, pairs=lambda a, b: max(a, b) < 0x1BFC and a not in (0x1BC0, 0x1BD3, 0x1BD5, 0x1BDD))
METRICS = (1310, -410)
_l = [chr(u) for u in FORMS]
_words = " ".join("".join(_l[(i * a + b) % len(_l)] for a, b in ((1, 0), (7, 3), (5, 1), (3, 2))[:2 + i % 3]) for i in range(len(_l)))
_m = [chr(u) for u in MARKS_]; _words += " " + " ".join(l + m for l in _l[:38] if l != "᜕" for m in _m)
QA = dict(pad=48,
    code="Batk", ocr=None, letters=[c for c in _l if c not in "ꥒᨙᨚ᜕᜴ߺᮂᮡᮦᮧ᮪ᤣᤤᤥᤦᤩᤫᤰᤱᤳᤴᤵᤶᤷᤸꯣꯤꯦꯧ꯬ꫫꫮꫯꫵᰤᰥᰦᰧᰨᰩᰪᰫᰴᰵꨯꨰꨳꨴꩍᯧᯪᯫᯬᯮ᯲᯳"], words=_words, ref="ᯆ", marks=_m, joined=False,
    trusted=["npm/noto-sans-batak", "noto/NotoSansBatak-Regular.ttf"], pointed=_words, room=(-560, 1700))
ACCEPTED = {"a sharp corner in bold, drawn like the corners of Arbux Sans's Z, N and M": "ᯡ", "where two strokes meet": "ᯚ"}      # looked at zoomed in (qa_zoom.py)
