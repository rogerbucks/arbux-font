"""Arbux Samaritan: original drawings for the Hebrew and Aramaic of the Samaritans. A preview until specialists approve it.

Leaning strokes and tilted squares, from the old Hebrew alphabet. Drawn with tools/alphabet.py. What every character must look like: docs/scripts/samaritan.txt.
"""
from alphabet import alphabet, table

SCRIPT = dict(tag="samr", lang="smp-Samr", name="Samaritan", rtl=True)
GALLERY = ("Middle East", "The Hebrew and Aramaic of the Samaritans", None)
FORMS, NOTES = table("""
800 / G M .17 .92 C .37 .84 .49 .55 .69 .15 C .78 .27 .92 .44 1.09 .55 M .58 .38 C .68 .59 .83 .78 .98 .88 M .32 .84 C .14 .58 .06 .27 .10 .00 / like Latin N with a second arm that rises to the right
801 / G M .63 .53 L .15 .54 C .06 .55 .08 .60 .12 .65 L .36 .92 C .40 .95 .43 .95 .46 .91 L .91 .22 C .95 .12 .88 .01 .69 .01 C .46 .01 .31 .12 .02 .08 / a triangle whose right side runs down into a long foot to the left
802 / G M .05 .75 C .15 .92 .31 .93 .46 .93 L .88 .92 M .60 .92 C .83 .61 .97 .35 .88 -.04 / a flat roof with a bent leg at the right
803 / G M .55 .53 L .12 .54 C .03 .55 .05 .60 .09 .65 L .32 .92 C .36 .96 .40 .95 .43 .89 C .58 .61 .78 .22 .64 -.04 M .48 .87 C .55 .93 .65 .92 .75 .87 / a triangle on a bent leg, with a short bar at its top right
804 / G M .05 .76 C .18 .95 .38 .93 .66 .93 C .86 .70 1.11 .28 .94 -.04 M .75 .79 C .51 .72 .37 .59 .26 .40 M .91 .48 C .66 .42 .52 .28 .44 .10 / three arms to the left on a long bent stroke
805 / G M .05 .65 C .22 .92 .46 .93 .74 .95 C .95 .65 1.22 .27 1.05 -.04 M .89 .67 C .63 .59 .49 .47 .38 .32 / two arms to the left on a long bent stroke
806 / G M .03 1.02 C .25 .96 .23 .58 .34 .35 C .51 .33 .74 .50 .92 .64 M .25 .75 C .46 .87 .62 .95 .82 .95 C .92 .92 1.02 .50 1.03 .25 C 1.00 .08 .69 .15 .37 -.01 / a tilted square with a stroke at its upper left, whose right side runs down into a foot to the left
807 / G M .03 .93 C .38 .82 .48 .52 .58 .10 C .71 .27 .83 .38 1.06 .48 M .29 .82 C .45 .93 .62 .93 .85 .92 C 1.08 .65 1.31 .25 1.15 -.04 M .94 .73 C .72 .65 .58 .59 .49 .45 / two leaning strokes joined by three bars, like a ladder
808 / G M .52 .93 L .09 .83 C .08 .42 .23 .01 .52 .01 C .82 .01 1.09 .58 1.09 .84 C 1.09 .98 .85 .92 .72 .82 C .62 .73 .63 .68 .71 .61 / a deep bowl with a flat top at the left and a curl at the right
809 / G M .06 .33 C .11 .65 .28 .90 .49 .90 C .68 .90 .72 .76 .66 .62 C .57 .44 .46 .32 .46 .16 M .71 .78 C .78 .92 .89 .95 1.00 .95 C 1.20 .95 1.20 .76 1.14 .58 C 1.06 .35 .89 .16 .88 .00 M 1.18 .79 C 1.23 .92 1.35 .96 1.46 .98 / like Latin m that leans to the right, with a short arm at its top right
80A / G M .11 .95 C .08 .75 .18 .68 .37 .68 C .52 .68 .63 .73 .71 .82 M .74 .96 C .69 .65 .75 .27 .71 .13 C .66 -.01 .46 -.01 .31 .04 C .20 .08 .12 .10 .02 .08 / like Latin y with a square foot to the left
80B / G M .31 1.23 C .57 1.08 .49 .81 .38 .61 C .28 .41 .14 .22 .06 .04 C .34 .02 .51 .15 .74 .09 / like the digit 2 with a tall neck
80C / G M .09 .96 C .05 .73 .08 .56 .23 .56 C .40 .56 .54 .73 .55 .96 C .51 .73 .55 .56 .69 .56 C .83 .56 .92 .62 .98 .73 M 1.02 .96 C .95 .65 1.02 .27 .98 .13 C .94 -.02 .69 -.01 .49 .04 C .34 .08 .20 .10 .02 .08 / like Latin w whose right side runs down into a long foot to the left
80D / G M .11 1.41 C .06 1.19 .05 .99 .09 .82 C .31 .93 .62 .96 .69 .82 C .80 .65 .80 .27 .69 .10 C .57 -.05 .31 .10 .02 .08 / a square bow open at the left, with a tall neck at its upper left
80E / G M .08 1.41 C .29 1.30 .25 1.12 .25 .95 C .54 .84 .77 .65 .88 .48 C .89 .35 .62 .24 .34 .15 M .37 .87 C .26 .72 .17 .65 .06 .58 C .20 .38 .28 .21 .28 .00 / a tilted square with a hooked neck at the top and a short leg
80F / G M .08 .90 C .35 .95 .72 .95 1.00 .87 C .98 .58 .78 .18 .54 .18 C .31 .18 .12 .58 .08 .90 / a rounded triangle that points down
810 / G M .05 .81 C .20 .93 .35 .93 .51 .93 C .75 .93 .80 .78 .80 .48 C .80 .19 .72 .02 .52 .01 C .32 .01 .23 .13 .02 .08 / a bow open at the left
811 / G M .02 .48 C .14 .50 .25 .47 .34 .42 C .43 .70 .55 .88 .72 .88 C .91 .88 .89 .73 .83 .58 C .75 .38 .66 .27 .66 .15 M .88 .76 C .98 .90 1.09 .94 1.20 .94 C 1.38 .94 1.38 .73 1.32 .56 C 1.25 .32 1.08 .18 1.05 .00 / like Latin m that leans to the right, with a short arm at its lower left
812 / G M .42 .32 C .66 .50 .77 .59 .78 .70 C .78 .87 .58 .95 .43 .95 C .28 .95 .17 .90 .08 .84 C .26 .65 .45 .27 .43 -.01 / like a pointed letter P
813 / G M .65 .48 L .12 .49 C .03 .50 .05 .56 .09 .62 L .37 .92 C .42 .97 .45 .95 .48 .90 C .63 .65 .83 .35 .75 -.05 / a triangle on a bent leg
814 / G M .09 1.00 C .03 .73 .09 .60 .25 .60 C .42 .60 .54 .77 .57 1.00 C .51 .73 .57 .60 .72 .60 C .91 .60 1.00 .77 1.00 1.00 / like Latin w, above the line
815 / G M .17 .92 C .38 .84 .49 .55 .69 .15 C .78 .27 .92 .44 1.09 .55 M .32 .84 C .14 .58 .06 .27 .11 -.04 / like Latin N with a short right arm
81A / G M -8.57 1.15 C -8.46 1.33 -8.35 1.15 -8.25 1.16 C -8.15 1.16 -8.14 1.19 -8.11 1.24 / a small wave high above the line
824 / G M .26 1.48 C .22 1.33 .14 1.21 .03 1.12 / a small leaning stroke high above the line
828 / G M .32 1.39 L .05 1.24 L .31 1.12 / a small angle that points left, high above the line
830 / G D .12 .55 1.4 / a dot in the middle of the line
831 / G D .12 .79 1.4 D .12 .24 1.4 / two dots, one above the other
832 / G D .12 .90 1.4-1 D .47 .90 1.4-1 / two dots side by side at the top
833 / G M .69 .84 C .46 .82 .23 .90 .05 .87 C .25 .67 .55 .45 .28 .13 D .97 .79 1.4 / a small zigzag like the digit 5, with a dot at its right
834 / G M .68 .84 C .46 .82 .23 .90 .05 .87 C .25 .67 .55 .45 .28 .13 D .96 .79 1.4 D .96 .24 1.4 / a small zigzag like the digit 5, with two dots at its right
835 / G D .12 .89 1.1 D .42 .89 1.1 M .52 .52 C .23 .48 .06 .42 .06 .33 C .08 .21 .38 .13 .56 .12 / a small bow open at the right, with two dots above
836 / G D .26 .93 1.4 M .23 .64 C .43 .48 .23 .27 .06 .07 C .31 .02 .46 .12 .68 .08 / a small letter like the digit 2, with a dot above
837 / G M .00 .54 L .88 .54 M 1.65 .83 C 1.42 .82 1.18 .90 1.00 .87 C 1.20 .67 1.51 .45 1.23 .13 / a bar with a small zigzag like the digit 5 at its right
838 / G M .00 .54 L .95 .54 D 1.25 .54 1.4 / a bar with a dot at its right
839 / G M .00 .54 L .95 .54 D 1.18 .79 1.4 D 1.18 .24 1.4 / a bar with two dots at its right
83A / G M .00 .69 L .92 .69 M .00 .35 L .92 .35 D 1.18 .79 1.4 D 1.18 .24 1.4 / two bars with two dots at their right
83B / G M .06 .91 L .06 .12 D .35 .79 1.4 D .35 .24 1.4 / a stem with two dots at its right
83C / G M .57 .93 L .05 .25 / a leaning stroke
83D / G M .55 .96 L .04 .25 D .68 .62 1.2 D .49 .33 1.2 D .83 .33 1.2 / a leaning stroke with three dots at its right
83E / G O .17 .55 .12 .12 / a small ring in the middle of the line
""")
MARKS_ = {
    0x816: ("top", "M -.12 .44 C -.26 .3 -.15 .17 -.03 .18 L .04 .26 M -.02 .17 C -.06 .0 .12 .0 .22 .16", "the sign in: like a small tilted letter w above"),
    0x817: ("top", "M -.14 .44 C -.2 .14 -.13 .04 .02 .04 C .08 .04 .12 .05 .18 .07 M .15 .29 C .0 .25 -.02 .12 .03 .05", "the sign in-alaf: a small hook with a curl in it above"),
    0x818: ("top", "M -.45 .05 L .45 .05", "a long bar above, for a hard sound"),
    0x819: ("top", "M -.13 .38 L .15 .21 L -.13 .04", "a small angle above that points right, for a doubled letter"),
    0x81B: ("top", "M -.24 .06 C -.16 .26 -.06 .18 .02 .13 C .1 .07 .18 .04 .24 .2", "a small wave above"),
    0x81C: ("top", "M -.2 .38 C -.1 .26 -.04 .14 .0 .04 C .04 .16 .12 .28 .2 .38", "the long vowel e: a small V above"),
    0x81D: ("top", "M -.15 .29 C -.07 .2 -.03 .12 .0 .04 C .03 .12 .09 .2 .15 .29", "the vowel e: a smaller V above"),
    0x81E: ("top", "M 0 .03 L 0 .46", "the overlong vowel aa: a tall stem above"),
    0x81F: ("top", "M 0 .03 L 0 .36", "the long vowel aa: a stem above"),
    0x820: ("top", "M 0 .03 L 0 .26", "the vowel aa: a short stem above"),
    0x821: ("top", "M -.33 .05 L .33 .05", "the overlong vowel a: a bar above"),
    0x822: ("top", "M -.25 .05 L .25 .05", "the long vowel a: a shorter bar above"),
    0x823: ("top", "M -.18 .05 L .18 .05", "the vowel a: a short bar above"),
    0x825: ("top", "M .13 .4 C .08 .24 -.02 .12 -.12 .04", "the short vowel a: a small leaning stroke above"),
    0x826: ("top", "M -.2 .04 C -.1 .16 -.04 .28 0 .38 C .04 .26 .12 .14 .2 .04", "the long vowel u: a small roof above"),
    0x827: ("top", "M -.15 .04 C -.07 .12 -.03 .2 0 .29 C .03 .2 .09 .12 .15 .04", "the vowel u: a smaller roof above"),
    0x829: ("top", "M .2 .41 L -.18 .23 L .2 .04", "the long vowel i: a small angle above that points left"),
    0x82A: ("top", "M .14 .31 L -.13 .18 L .14 .04", "the vowel i: a smaller angle above that points left"),
    0x82B: ("top", "M -.22 .05 L 0 .44 L .22 .05 Z", "the vowel o: a small triangle above"),
    0x82C: ("top", "O 0 .18 .14 .14", "the sign for no vowel: a ring above"),
    0x82D: ("top", "D 0 .13 1.4", "a dot above"),
}
ABOUT = "Samaritan runs from right to left and grew out of the old Hebrew alphabet. Its letters have leaning strokes and tilted squares, as tall as capitals. Vowel signs stand above the letter."
alphabet(globals(), FORMS, words=NOTES, bold=0.68, high=0.92, depth=0.35, marks=MARKS_, pairs=lambda a, b: False)
METRICS = (1310, -410)
_l = [chr(u) for u in FORMS]
_words = " ".join("".join(_l[(i * a + b) % len(_l)] for a, b in ((1, 0), (7, 3), (5, 1), (3, 2))[:2 + i % 3]) for i in range(len(_l)))
_m = [chr(u) for u in MARKS_]; _c = [chr(u) for u in range(0x800, 0x816)]; _words += " " + " ".join(l + m for l in _c for m in _m)
QA = dict(
    code="Samr", ocr=None, letters=[c for c in _l if c not in ""], words=_words, ref="ࠀ", marks=_m, joined=False,
    trusted=["npm/noto-sans-samaritan"], pointed=_words, room=(-560, 1630))
ACCEPTED = {"a sharp corner in bold, drawn like the corners of Arbux Sans's Z, N and M": "ࠀࠕࠚࠫ"}      # looked at zoomed in (qa_zoom.py)
