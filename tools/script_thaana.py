"""Arbux Thaana: original drawings for Dhivehi, the language of the Maldives. A preview until native readers approve it.

Long slanting strokes with small loops and drops. Drawn with tools/alphabet.py. What every character must look like: docs/scripts/thaana.txt.
"""
from alphabet import alphabet, table

FORMS, NOTES = table("""
780 / G M .06 .05 S .27 .15 .44 .28 .55 .40 / one long stroke that rises to the right
781 / G M .06 -.03 S .23 .04 .36 .16 .48 .30 C .59 .27 .71 .29 .78 .35 C .82 .38 .84 .41 .86 .45 D .51 .34 1.5-10 / a long rising stroke whose head is a drop, with a cup to its right
782 / G M .06 -.03 S .23 .04 .36 .16 .49 .31 C .63 .27 .72 .33 .77 .41 M .77 .41 C .76 .33 .78 .29 .84 .29 C .92 .30 .99 .36 1.02 .44 D .52 .35 1.5-10 / a long rising stroke whose head is a drop, with two cups to its right
783 / G M .06 -.03 S .28 .07 .48 .23 .66 .37 .80 .45 M .48 .37 S .57 .27 .67 .24 .78 .25 / a long rising stroke crossed by a falling one near its head
784 / G M .21 .07 S .33 .26 .46 .35 .62 .39 .68 .31 .57 .12 .29 .05 .07 .19 .13 .32 .26 .35 .39 .31 / a wide double loop, like an eye with a slanting line inside
785 / G M .06 -.03 S .30 .06 .50 .20 .68 .35 M .48 .45 S .42 .37 .45 .30 .54 .24 / a long rising stroke with a hook on its back
786 / G M .21 .35 S .19 .24 .13 .14 .06 .05 M .06 .05 S .25 .11 .44 .24 .56 .40 / two strokes from one foot, a short one up and a long one up to the right
787 / G M .06 .05 S .27 .15 .44 .28 .59 .40 M .59 .40 S .63 .28 .59 .16 .51 .06 / a long rising stroke that turns down at its top, like a tent
788 / G M .06 -.03 S .26 .04 .47 .18 .59 .31 .61 .41 .49 .43 .39 .35 .37 .26 .44 .20 / a long rising stroke that ends in a loop
789 / G M .23 .41 C .33 .43 .54 .45 .58 .38 C .60 .26 .29 .10 .06 .04 / a flat top that turns back into a long falling stroke to the left
78A / G M .55 .55 L .42 .47 C .57 .47 .61 .40 .49 .34 L .38 .28 C .52 .28 .52 .20 .43 .14 C .31 .06 .19 -.00 .06 -.03 / a zigzag of three short teeth that ends in a long stroke down to the left
78B / G M .06 -.03 S .24 .05 .36 .15 .44 .26 C .56 .23 .68 .25 .73 .35 C .76 .41 .73 .47 .65 .50 L .77 .55 D .42 .30 1.5-10 / a long rising stroke whose head is a drop, with a tall hook to its right
78C / G M .06 .02 C .22 -.02 .34 .03 .34 .11 C .34 .15 .31 .18 .25 .20 C .29 .30 .49 .42 .63 .42 C .73 .42 .72 .34 .66 .29 C .60 .24 .50 .24 .41 .33 / a double bend that ends in a loop at the top right
78D / G M .06 -.03 S .32 .07 .53 .24 .68 .40 L .40 .41 L .53 .55 / a long rising stroke with a sharp double turn at its top
78E / G M .06 .02 C .28 -.01 .46 .03 .45 .13 C .45 .21 .40 .24 .36 .28 C .37 .34 .48 .40 .61 .44 / a double bend, like a leaning letter S
78F / G M .50 -.12 C .23 -.15 .06 -.12 .06 .01 C .06 .13 .17 .26 .26 .35 C .31 .29 .35 .27 .39 .28 C .45 .28 .49 .34 .52 .40 M .52 .40 C .50 .31 .53 .26 .59 .26 C .67 .28 .72 .36 .75 .42 D .27 .35 1.5-10 / a deep bowl below the line, with two cups at its top right
790 / G M .05 .11 C .13 .15 .18 .20 .20 .30 C .42 .24 .67 .25 .87 .28 C 1.03 .32 1.13 .36 1.17 .45 D .20 .35 1.6-10 / a very wide shallow bowl whose left end is a drop with a short tail
791 / G M .32 .01 C .13 -.02 .05 .04 .06 .11 C .07 .19 .19 .21 .27 .26 C .21 .31 .13 .31 .06 .31 L .22 .44 / a zigzag with a bowl at its foot
792 / G M .42 -.12 C .21 -.14 .06 -.11 .06 .01 C .07 .16 .31 .28 .57 .38 M .24 .31 S .30 .22 .38 .17 .46 .16 / a deep bowl below the line whose long arm is crossed near the top
793 / G M .51 -.12 C .24 -.15 .06 -.11 .06 .01 C .08 .13 .32 .21 .40 .32 C .50 .43 .67 .44 .69 .35 C .69 .26 .54 .20 .38 .19 C .22 .19 .12 .26 .13 .32 C .14 .40 .29 .43 .39 .37 / a deep bowl below the line with a wide double loop at its top
794 / G M .06 -.03 S .25 .05 .40 .18 .54 .32 C .66 .30 .76 .35 .85 .44 M .85 .44 S .87 .32 .81 .19 .72 .09 D .53 .38 1.5-10 / a long rising stroke whose head is a drop, with a bar to the right that turns down
795 / G M .55 .55 L .42 .47 C .57 .47 .61 .40 .49 .34 L .38 .28 C .52 .28 .52 .20 .43 .14 C .31 .06 .19 -.00 .06 -.04 D .39 -.14 1.1 / a zigzag of three short teeth that ends in a long stroke down to the left, with a dot below
796 / G M .51 -.11 C .26 -.15 .06 -.12 .06 .03 C .06 .13 .14 .18 .20 .22 C .30 .15 .46 .17 .51 .27 C .54 .35 .50 .40 .43 .42 L .55 .48 D .20 .22 1.4-10 / a deep bowl below the line, with a tall hook at its top right
797 / G M .06 -.13 C .21 -.07 .31 -.02 .30 .05 C .29 .10 .25 .12 .21 .15 C .24 .23 .49 .41 .87 .61 O .51 .23 .11 .10 / a long stroke that bends at its foot, with a ring below its upper half
798 / G M .06 .02 C .22 -.02 .34 .03 .34 .11 C .34 .15 .31 .18 .25 .21 C .29 .30 .49 .42 .63 .43 C .73 .43 .72 .34 .66 .29 C .60 .25 .50 .25 .41 .33 D .65 .75 D .51 .59 D .76 .59 / a double bend that ends in a loop at the top right, with three dots above
799 / G M .06 .05 S .27 .15 .44 .28 .55 .40 D .50 .05 / one long stroke that rises to the right, with a dot below it
79A / G M .06 .05 S .27 .15 .44 .28 .56 .40 D .48 .60 / one long stroke that rises to the right, with a dot above it
79B / G M .06 -.03 S .24 .04 .36 .15 .44 .26 C .56 .23 .68 .25 .73 .35 C .76 .41 .73 .47 .65 .50 L .77 .55 D .42 .30 1.5-10 D .66 .74 / a long rising stroke whose head is a drop, with a tall hook to its right and a dot above
79C / G M .06 -.04 S .28 .07 .48 .23 .66 .37 .80 .45 M .48 .37 S .57 .27 .67 .24 .77 .25 D .69 .63 / a long rising stroke crossed by a falling one near its head, with a dot above
79D / G M .05 .11 C .13 .15 .18 .20 .20 .30 C .42 .24 .67 .25 .87 .28 C 1.03 .31 1.13 .36 1.17 .45 D .20 .35 1.6-10 D .69 .69 D .55 .51 D .83 .51 / a very wide shallow bowl whose left end is a drop with a short tail, with three dots above
79E / G M .05 .11 C .14 .15 .18 .20 .20 .30 C .43 .24 .67 .25 .87 .28 C 1.03 .31 1.13 .36 1.17 .45 D .20 .35 1.6-10 D .62 .04 / a very wide shallow bowl whose left end is a drop with a short tail, with a dot below
79F / G M .06 .11 C .14 .15 .18 .20 .20 .30 C .43 .24 .67 .25 .87 .28 C 1.03 .31 1.13 .36 1.17 .45 D .20 .35 1.6-10 D .67 .51 / a very wide shallow bowl whose left end is a drop with a short tail, with a dot above
7A0 / G M .06 .02 C .22 -.02 .34 .03 .34 .11 C .34 .15 .31 .18 .25 .21 C .29 .30 .49 .42 .63 .43 C .73 .43 .72 .34 .66 .29 C .60 .25 .50 .25 .41 .33 D .55 .01 / a double bend that ends in a loop at the top right, with a dot below
7A1 / G M .06 .02 C .22 -.02 .34 .03 .34 .11 C .34 .15 .31 .18 .25 .21 C .29 .30 .49 .42 .63 .43 C .73 .43 .72 .34 .66 .29 C .60 .25 .50 .25 .41 .33 D .63 .64 / a double bend that ends in a loop at the top right, with a dot above
7A2 / G M .06 .06 S .27 .15 .44 .28 .59 .40 M .59 .40 S .63 .28 .59 .16 .50 .06 D .31 -.07 / a long rising stroke that turns down at its top, like a tent, with a dot below
7A3 / G M .06 .06 S .27 .15 .44 .28 .59 .40 M .59 .40 S .63 .28 .59 .16 .51 .06 D .57 .62 / a long rising stroke that turns down at its top, like a tent, with a dot above
7A4 / G M .06 .02 C .28 -.02 .46 .02 .45 .13 C .45 .21 .40 .23 .36 .27 C .37 .33 .48 .39 .61 .44 D .36 .61 D .61 .64 / a double bend, like a leaning letter S, with two dots above
7A5 / G M .06 -.03 S .26 .04 .47 .19 .59 .31 .61 .41 .49 .44 .39 .35 .37 .26 .44 .20 D .54 .64 / a long rising stroke that ends in a loop, with a dot above
7B1 / G M .46 -.09 C .26 -.17 .03 -.15 .03 -.05 C .04 .08 .46 .16 .46 .34 C .46 .44 .32 .45 .26 .42 C .14 .38 .14 .25 .26 .23 C .32 .23 .38 .26 .43 .30 / a loop on a long bend that ends in a bowl below the line
""")
MARKS_ = {
    0x7A6: ("top", "M -.18 .03 S -.02 .09 .18 .23", "the vowel a: a short rising stroke above"),
    0x7A7: ("top", "M -.23 .19 S -.07 .25 .13 .39 M -.13 .02 S .03 .08 .23 .22", "the long vowel aa: two short rising strokes above"),
    0x7A8: ("bot", "M -.18 -.23 S -.02 -.17 .18 -.03", "the vowel i: a short rising stroke below"),
    0x7A9: ("bot", "M -.23 -.2 S -.07 -.14 .13 0 M -.13 -.37 S .03 -.31 .23 -.17", "the long vowel ee: two short rising strokes below"),
    0x7AA: ("top", "M -.12 .25 C 0 .27 .12 .27 .14 .2 C .14 .14 .02 .07 -.16 .02", "the vowel u: a small hook above that points right"),
    0x7AB: ("top", "W .7 M -.33 .25 C -.21 .27 -.09 .27 -.07 .2 C -.07 .14 -.19 .07 -.37 .02 M .09 .25 C .21 .27 .33 .27 .35 .2 C .35 .14 .23 .07 .05 .02", "the long vowel oo: two small hooks above that point right"),
    0x7AC: ("top", "M .14 .27 C .0 .22 -.13 .15 -.13 .09 C -.13 .01 .04 .02 .14 .04", "the vowel e: a small hook above that points left"),
    0x7AD: ("top", "W .7 M -.07 .27 C -.21 .22 -.34 .15 -.34 .09 C -.34 .01 -.17 .02 -.07 .04 M .35 .27 C .21 .22 .08 .15 .08 .09 C .08 .01 .25 .02 .35 .04", "the long vowel ey: two small hooks above that point left"),
    0x7AE: ("top", "M -.2 .24 C -.08 .26 .04 .26 .05 .2 C .05 .14 -.06 .07 -.24 .02 M .24 .27 C .1 .22 -.03 .14 -.03 .09 C -.03 .01 .14 .02 .24 .04", "the vowel o: two small hooks above that cross"),
    0x7AF: ("top", "M .17 .24 C .3 .3 .3 .5 .15 .48 C -.02 .45 -.2 .25 -.2 .13 C -.2 .0 .05 .0 .12 .09", "the long vowel oa: a larger hook above that opens to the right"),
    0x7B0: ("top", "O 0 .17 .13 .15", "the sign for no vowel: a ring above"),
}
ABOUT = "Thaana letters are long strokes that rise to the right, on small-letter height. Every letter carries a vowel sign above or below it, or the ring that means no vowel."
alphabet(globals(), FORMS, words=NOTES, bold=0.75, high=1.3, depth=0.35, marks=MARKS_, pairs=lambda a, b: False)
METRICS = (1060, -480)
_l = [chr(u) for u in FORMS]
_words = " ".join("".join(_l[(i * a + b) % len(_l)] for a, b in ((1, 0), (7, 3), (5, 1), (3, 2))[:2 + i % 3]) for i in range(len(_l)))
_m = [chr(u) for u in MARKS_]; _c = [c for c in _l if c.isalpha()]; _words += " " + " ".join("".join(l + _m[(i * 3 + j) % len(_m)] for j, l in enumerate(_c[i:i + 3])) for i in range(0, 38, 3))
QA = dict(
    code="Thaa", ocr=None, letters=[c for c in _l if c not in "ꥒᨙᨚ᜕᜴ߺ"], words=_words, ref="ހ", marks=_m, joined=False,
    trusted=["npm/noto-sans-thaana", "noto/NotoSansThaana-Regular.ttf"], pointed=_words, room=(-700, 1330))
ACCEPTED = {"a sharp corner in bold, drawn like the corners of Arbux Sans's Z, N and M": "ށނޅފސޑޕޝޞޟ", "where two strokes meet": "ޏޖ"}      # looked at zoomed in (qa_zoom.py)
