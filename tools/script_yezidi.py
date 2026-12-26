"""Arbux Yezidi: original drawings for Kurmanji Kurdish, in the script of the Yezidis. A preview until native readers approve it.

Small angular letters: triangles, squares and crosses. Drawn with tools/alphabet.py. What every character must look like: docs/scripts/yezidi.txt.
"""
from alphabet import alphabet, table

FORMS, NOTES = table("""
10E80 / G M .05 .94 C .10 .69 .12 .36 .12 .06 / a tall stem, slightly bent
10E81 / G M .05 .55 L .31 .06 L .58 .55 / like Latin v
10E82 / G M .05 .55 L .40 .39 L .08 .13 L .41 -.03 L .06 -.36 / like the digit 3 made of straight strokes, with a tail below the line
10E83 / G M .05 .56 L .47 -.22 / a stroke that falls to the right and goes below the line
10E84 / G M .29 .55 L .31 .06 M .02 .06 L .58 .06 / a short stem on a bar
10E85 / G M .56 .55 L .03 .55 C .20 .39 .32 .22 .37 .02 / a bar whose left end turns back into a leg that falls to the right
10E86 / G M .32 .55 L .62 .06 L .02 .06 Z / a triangle
10E87 / G M .32 .55 L .62 .06 L .02 .06 Z M .62 .06 L .86 .55 / a triangle with a stroke that rises from its right corner
10E88 / G M .32 .55 L .62 .06 L .02 .06 Z M .62 .06 L .86 .55 M .04 -.20 L .60 -.20 / a triangle with a stroke that rises from its right corner, over a bar
10E89 / G M .03 .55 L .61 .55 L .32 .06 Z / a triangle that stands on its point
10E8A / G M .03 .55 L .61 .55 M .32 .55 L .61 .06 L .03 .06 Z / a triangle that hangs from a bar
10E8B / G M .06 .55 L .50 .55 L .50 .06 L .06 .06 Z / a square
10E8C / G M .05 -.32 L .05 .55 L .49 .55 L .49 .06 L .05 .06 / a square whose left side runs below the line
10E8D / G M .06 .06 L .06 .55 L .61 .55 C .55 .38 .54 .26 .55 .16 C .57 .06 .63 .04 .71 .07 / an arch with a square top, whose right foot turns out
10E8E / G M .06 .06 L .06 .55 L .61 .55 C .55 .38 .54 .26 .55 .16 C .57 .06 .63 .04 .71 .07 M .06 .75 L .65 .75 / an arch with a square top, whose right foot turns out, under a bar
10E8F / G M .34 .56 L .04 .27 L .38 .04 / a sign that points to the left
10E90 / G M .05 .55 L .41 .06 L .77 .55 M .05 .06 L .41 .55 L .77 .06 / two crosses side by side, joined at the top and foot
10E91 / G M .01 .52 C .12 .58 .13 .50 .13 .42 L .09 .06 L .82 .06 C .85 .22 .77 .34 .82 .55 M .35 .52 C .46 .58 .47 .50 .47 .42 L .43 .06 / like Latin W with a flat foot: three stems on a bar
10E92 / G M .03 .06 L .03 .55 L .79 .55 C .74 .38 .72 .27 .74 .16 C .75 .06 .79 .05 .86 .07 M .42 .55 C .36 .38 .35 .27 .36 .16 C .38 .06 .42 .05 .48 .07 / like Latin m with a flat top, whose legs turn out at the foot
10E93 / G M .03 .30 L .58 .30 M .31 .57 L .31 .04 / a small cross
10E94 / G M .03 .55 L .53 .06 M .53 .55 L .03 .06 / like Latin x
10E95 / G M .03 .55 L .19 .55 C .34 .55 .37 .47 .38 .32 L .40 -.35 / a bar with a long leg at its right end that goes below the line
10E96 / G M .02 .30 L .65 .30 M .21 .57 L .21 .04 M .45 .57 L .45 .04 / two short stems crossed by a bar
10E97 / G M .44 .57 C .48 .40 .47 .24 .47 .06 L .03 .06 / like Latin L turned to the left
10E98 / G M .02 .41 L .67 .41 M .02 .19 L .67 .19 M .23 .57 L .23 .05 M .47 .57 L .47 .05 / two stems crossed by two bars
10E99 / G M .06 .57 L .06 .06 L .51 .06 / like Latin L
10E9A / G W 0.5 M .04 .58 L .34 .33 L .05 .02 D .32 .05 / a sign that points to the right, with a dot at its lower right
10E9B / G M .35 .58 L .03 -.09 M .59 .58 L .20 -.23 / two leaning strokes side by side
10E9C / G M .03 .06 L .58 .06 M .31 .06 L .31 -.36 / a bar on the line with a short stem below it
10E9D / G M .44 .59 C .13 .51 .06 .48 .06 .42 C .06 .34 .21 .29 .39 .21 C .13 .12 .06 .08 .06 .01 C .06 -.09 .25 -.18 .43 -.33 / like the digit 3 turned round, going below the line
10E9E / G M .44 .59 C .13 .51 .06 .48 .06 .42 C .06 .34 .21 .29 .39 .21 C .13 .12 .06 .08 .06 .01 C .06 -.09 .25 -.18 .43 -.33 M .03 .66 L .42 .79 / like the digit 3 turned round, going below the line, under a rising bar
10E9F / G M .02 .55 L .62 .06 M .41 .57 L .02 .18 M .65 .42 L .25 .03 / a falling stroke crossed by two rising strokes
10EA0 / G M .31 .93 C .36 .71 .37 .47 .36 .26 C .35 .10 .26 .06 .03 .06 / a tall stem whose foot turns to the left
10EA1 / G M .05 .93 L .07 .26 C .07 .12 .13 .06 .40 .06 / a tall stem whose foot turns to the right
10EA2 / G M .02 .52 C .12 .58 .14 .51 .14 .38 L .10 .06 L .66 .06 C .69 .22 .61 .34 .66 .55 / like Latin u with a flat foot
10EA3 / G M .04 .56 L .35 .33 L .05 .01 / a sign that points to the right
10EA4 / G M .05 .56 L .35 .32 L .06 .02 M .27 -.01 L .36 .10 L .45 -.01 / a sign that points to the right, with a small roof below it
10EA5 / G M .05 .56 L .35 .32 L .06 .02 M .28 .66 L .37 .56 L .46 .66 / a sign that points to the right, with a small v above it
10EA6 / G M .23 .56 C .09 .49 .04 .34 .04 .23 C .04 .11 .13 .06 .24 .06 C .38 .06 .46 .13 .46 .26 C .46 .41 .37 .50 .23 .56 Z / a drop with its point at the top
10EA7 / G M .08 .58 C .27 .54 .46 .42 .46 .24 C .46 .11 .36 .06 .25 .06 C .13 .06 .03 .11 .03 .23 C .03 .41 .23 .54 .43 .64 / a ring whose ends cross at the top
10EA8 / G M .06 .06 L .04 .54 L .24 .54 C .44 .54 .49 .47 .49 .34 L .49 -.34 M .05 .06 L .49 .06 / a square with a round corner, whose right side runs below the line
10EA9 / G M .06 .06 L .04 .54 L .24 .54 C .44 .54 .49 .47 .49 .34 L .49 -.34 M .05 .06 L .49 .06 M .07 .73 L .50 .73 / a square with a round corner, whose right side runs below the line, under a bar
10EAD / G D .07 .71 1.2 M .02 .74 C .02 .83 .07 .89 .15 .93 / the hyphen: a comma turned over, standing high
10EB0 / G M -3.23 .93 C -3.19 .71 -3.18 .47 -3.19 .26 C -3.19 .10 -3.28 .06 -3.51 .06 D -3.23 1.16 / a tall stem whose foot turns to the left, with a dot above it
10EB1 / G M -3.49 .06 L -3.50 .54 L -3.30 .54 C -3.10 .54 -3.06 .47 -3.06 .34 L -3.06 -.35 M -3.49 .06 L -3.06 .06 M -3.48 .81 L -3.27 1.00 L -3.07 .81 / a square with a round corner, whose right side runs below the line, under a small roof
""")
MARKS_ = {
    0x10EAB: ("top", "M .16 .42 C -.1 .41 -.17 .36 -.17 .3 C -.17 .21 .02 .27 .13 .21 C .15 .15 .06 .1 -.08 .05", "the hamza: a small curl above"),
    0x10EAC: ("top", "M -.3 .05 L -.13 .2 C .05 .13 .15 .15 .3 .1", "the madda: a small wave above"),
}
ABOUT = "Yezidi letters are small and angular, and are read from right to left without joining. A few are as tall as capitals and a few go below the line."
alphabet(globals(), FORMS, words=NOTES, bold=0.72, high=1.1, depth=0.35, marks=MARKS_, pairs=lambda a, b: False)
LEANING = 125                                              # see varstroke.py
METRICS = (1210, -410)
_l = [chr(u) for u in FORMS]
_words = " ".join("".join(_l[(i * a + b) % len(_l)] for a, b in ((1, 0), (7, 3), (5, 1), (3, 2))[:2 + i % 3]) for i in range(len(_l)))
_m = [chr(u) for u in MARKS_]; _words += " " + " ".join(l + m for l in _l[:42] if l != "᜕" for m in _m)
QA = dict(
    code="Yezi", ocr=None, letters=[c for c in _l if c not in "ꥒᨙᨚ᜕᜴ߺᮂᮡᮦᮧ᮪ᤣᤤᤥᤦᤩᤫᤰᤱᤳᤴᤵᤶᤷᤸꯣꯤꯦꯧ꯬ꫫꫮꫯꫵᰤᰥᰦᰧᰨᰩᰪᰫᰴᰵꨯꨰꨳꨴꩍᯧᯪᯫᯬᯮ᯲᯳"], words=_words, ref="𐺀", marks=_m, joined=False,
    trusted=["npm/noto-serif-yezidi", "noto/NotoSerifYezidi-Regular.ttf"], pointed=_words, room=(-560, 1500))
ACCEPTED = {"a sharp corner in bold, drawn like the corners of Arbux Sans's Z, N and M": "𐺅𐺇𐺈", "where two strokes meet": "𐺨𐺩"}      # looked at zoomed in (qa_zoom.py)
