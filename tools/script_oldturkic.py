"""Arbux Old Turkic: original drawings for Old Turkic, the language of the stones of the Orkhon valley and the Yenisei. A preview until specialists approve it.

Straight strokes, angles and bows, as they were cut into stone. Drawn with tools/alphabet.py. What every character must look like: docs/scripts/oldturkic.txt.
"""
from alphabet import alphabet, table

SCRIPT = dict(tag="orkh", lang="otk-Orkh", name="Old Turkic", rtl=True)
GALLERY = ("Central Asia", "Old Turkic, on the stones of Mongolia and Siberia", None)
FORMS, NOTES = table("""
10C00 / G M .03 .30 L .43 .05 L .43 .94 L .83 .68 / a stem with an arm that falls to the right from its top and one that rises to the left from its foot
10C01 / G M .03 .68 L .44 .94 L .44 .05 L .83 .31 / a stem with an arm that falls to the left from its top and one that rises to the right from its foot
10C02 / G M .05 .98 L .32 .60 L .32 .39 L .05 .01 M .58 .98 L .32 .60 M .32 .39 L .58 .01 / like Latin X with a short upright at its middle
10C03 / G M .06 .00 L .06 .94 L .47 .68 / a stem with a short arm that falls from its top to the right
10C04 / G M .06 1.00 L .06 .00 M .06 .59 L .47 .32 / a stem with a short arm that falls from its middle to the right
10C05 / G M .04 .98 C .35 .79 .45 .65 .45 .50 C .45 .35 .35 .21 .04 .02 M .51 .98 C .21 .79 .11 .65 .11 .50 C .11 .35 .21 .21 .51 .02 / two bows that cross near the top and the foot
10C06 / G M .06 1.00 C .06 .77 .15 .64 .32 .50 C .15 .36 .06 .23 .06 .00 / a stroke with a sharp point to the right at its middle, like an angle with curved arms
10C07 / G M .06 .00 L .06 .94 L .53 .49 L .53 1.00 / a long stem and a short stem joined by a slanting stroke, like Latin N whose right stem stops halfway
10C08 / G M .06 1.00 L .06 .00 M .06 .65 L .52 .42 C .45 .62 .46 .82 .56 1.00 / a stem with an arm from its upper half that turns up in a bent stroke
10C09 / G M .35 1.00 L .35 .82 C .35 .68 .64 .62 .64 .35 C .64 .16 .52 .05 .35 .05 C .17 .05 .06 .18 .06 .35 C .06 .44 .08 .50 .12 .55 / a short stem that opens into a big round hook to the left
10C0A / G M .04 .45 L .52 .95 L .95 .50 L .47 .03 / three sides of a diamond, open at the lower left
10C0B / G M .66 .00 L .08 .65 L .35 .95 L .63 .65 L .06 .00 / a diamond on two crossed legs, like a fish standing on its tail
10C0C / G W .8 M .04 .43 L .52 .95 L 1.02 .43 M .22 .00 L .80 .65 M .82 .00 L .24 .65 / a wide roof over a cross like Latin X, with a diamond between them
10C0D / G M .04 .97 C .23 .85 .29 .77 .29 .67 C .29 .57 .23 .49 .04 .37 M .89 .97 C .69 .85 .62 .77 .62 .67 C .62 .57 .69 .49 .89 .37 M .45 .52 L .45 .00 / two bows back to back over a short stem
10C0E / G M .06 1.00 L .06 .48 M .70 1.00 L .70 .48 M .38 .52 L .38 .00 / two short uprights at the top and one between them at the foot
10C0F / G M .58 .78 L .36 .95 C .15 .79 .06 .65 .06 .48 C .06 .28 .19 .13 .43 .04 M .15 .70 L .53 .42 / a bow with two arms that slope down to the right, like a slanted letter E
10C10 / G M .70 .75 L .50 .95 L .32 .75 L .32 .37 L .05 .02 M .32 .37 L .59 .02 / a short stem on two legs, with a hook to the right at its top
10C11 / G M .08 1.00 L .35 .75 L .06 .49 L .35 .26 L .05 .00 M .51 1.00 L .77 .75 L .48 .49 L .77 .26 L .48 .00 / two zigzags of four strokes side by side
10C12 / G M .10 1.00 L .42 .68 L .07 .34 L .42 .01 M .52 1.00 L .85 .68 L .49 .34 L .84 .01 / two zigzags of three strokes side by side
10C13 / G M .08 1.00 L .75 .00 M .72 1.00 L .06 .00 / like Latin X
10C14 / G M .45 1.00 L .45 .00 M .83 1.00 L .83 .50 L .06 .50 L .06 .00 / a cross whose right arm turns up and left arm turns down
10C15 / G M .45 1.00 L .45 .00 M .06 1.00 L .06 .50 L .83 .50 L .83 .00 / a cross whose left arm turns up and right arm turns down
10C16 / G M .06 1.00 L .06 .00 M .06 .94 C .35 .82 .54 .68 .54 .50 C .54 .32 .35 .17 .06 .06 / like Latin D with a pointed bowl
10C17 / G O .47 .50 .41 .41 / a ring
10C18 / G M .10 .45 C .06 .53 .06 .59 .06 .67 C .06 .84 .18 .95 .35 .95 C .52 .95 .64 .84 .64 .67 C .64 .41 .35 .35 .35 .18 L .35 .00 / like a question mark without its dot
10C19 / G M .06 1.00 L .06 .00 M .06 .94 C .31 .87 .47 .76 .47 .62 C .47 .48 .29 .37 .06 .30 / like Latin P with a pointed bowl
10C1A / G M .03 .99 L .44 .75 L .44 .00 M .03 .64 L .44 .39 / a stem with two arms at its left that slope down to it
10C1B / G M .32 .97 L .64 .67 L .36 .38 L .36 .00 M .04 .68 L .36 .38 / a short stem with an arm to the left and one to the right that bends back in at the top
10C1C / G M .55 .72 L .55 .94 L .06 .94 L .06 .00 M .06 .49 L .55 .49 L .55 .00 / a gate with a second bar over it whose right end turns down
10C1D / G M .06 1.00 L .06 .00 M .06 .94 C .31 .88 .45 .82 .45 .72 C .45 .62 .31 .56 .08 .50 C .31 .44 .45 .38 .45 .28 C .45 .18 .31 .12 .06 .06 / like Latin B with two pointed bowls
10C1E / G M .03 .31 L .44 .05 L .44 1.00 / a stem with a short arm that rises from its foot to the left
10C1F / G M .06 1.00 L .43 .06 L .78 1.00 / like Latin V
10C20 / G M .05 .98 L .32 .61 L .32 .00 M .59 .98 L .32 .61 / like Latin Y
10C21 / G M .06 .00 L .06 .94 L .38 .66 L .71 .94 L .71 .00 / like Latin M
10C22 / G W .8 M .44 .99 L .94 .50 L .43 .01 M .02 .82 L .64 .21 M .02 .20 L .64 .79 / a big angle that points right, crossed by the ends of a cross like Latin X, with a diamond between them
10C23 / G M .03 .98 C .32 .79 .45 .65 .45 .50 C .45 .35 .32 .21 .03 .02 / a bow, like Latin C turned round
10C24 / G W .85 M .06 .00 L .06 .48 L .46 .25 M .46 1.00 L .46 .00 M .46 .73 L .85 .52 L .85 1.00 / a tall stem with a short stem hung at each side: the left one at the foot, the right one at the top
10C25 / G W .85 M .06 .00 L .06 .52 L .54 .05 L .54 .94 L 1.01 .48 L 1.01 1.00 / two letters N in one, the left one low and the right one high
10C26 / G W .7 M .20 .82 C .11 .75 .06 .62 .06 .49 C .06 .25 .24 .09 .47 .09 C .70 .09 .88 .25 .88 .49 C .88 .62 .83 .75 .74 .82 D .35 .58 .8 D .59 .58 .8 D .47 .35 .8 / a ring open at the top with three dots inside
10C27 / G O .47 .50 .41 .41 D .47 .50 / a ring with a dot in its middle
10C28 / G M .06 1.00 C .06 .82 .17 .75 .35 .65 L .14 .50 L .35 .35 C .17 .25 .06 .18 .06 .00 / a stroke with two sharp points to the right
10C29 / G M .09 .99 L .44 .67 L .07 .33 L .42 .01 / a zigzag of three strokes
10C2A / G W .75 M .02 .97 C .27 .88 .38 .77 .38 .64 C .38 .52 .31 .45 .18 .37 M .18 .63 C .31 .55 .38 .48 .38 .36 C .38 .22 .27 .12 .02 .03 / two bows, one over the other, whose inner ends cross, like the digit 3
10C2B / G W .75 M .42 .97 C .18 .88 .06 .77 .06 .64 C .06 .52 .14 .45 .28 .37 M .28 .63 C .14 .55 .06 .48 .06 .36 C .06 .22 .18 .12 .42 .03 / two bows, one over the other, whose inner ends cross, like the digit 3 turned round
10C2C / G M .52 .94 L .07 .50 L .52 .06 L .96 .50 Z D .52 .50 / a diamond with a dot in its middle
10C2D / G M .44 1.00 L .44 .00 M .03 .68 L .44 .41 / a stem with a short arm that rises from its middle to the left
10C2E / G M .06 1.00 L .06 .00 M .48 .68 L .06 .41 / a stem with a short arm that rises from its middle to the right
10C2F / G M .03 .68 L .44 .94 L .44 .00 / a stem with a short arm that falls from its top to the left, like the digit 1
10C30 / G M .06 1.00 L .06 .00 M .06 .80 L .55 .94 L .55 .72 M .06 .35 L .55 .48 L .55 .00 / a gate whose bar rises to the right, with a second bar over it whose end turns down
10C31 / G M .41 1.00 L .41 .00 M .04 .98 L .41 .52 L .78 .98 / a stem with two arms that rise from its middle
10C32 / G M .32 1.00 L .32 .38 L .05 .02 M .32 .38 L .59 .02 / like Latin Y turned over
10C33 / G M .06 1.00 L .72 .02 M .45 .42 L .17 .02 / like the Greek small lambda, with a short left leg
10C34 / G M .56 1.00 L .56 .00 M .56 .35 L .10 .60 C .18 .38 .15 .18 .06 .00 / a stem with an arm to the left that bends down in a curved leg
10C35 / G M .06 .00 L .06 .93 L .72 .35 L .72 1.00 / like Latin N whose right stem is a little short
10C36 / G M .58 .94 L .06 .50 L .58 .06 L .58 .94 / a stem with a triangle that points left
10C37 / G M .06 .94 L .58 .50 L .06 .06 L .06 .94 / a stem with a triangle that points right
10C38 / G M .41 1.00 L .41 .05 M .00 .35 C .23 .34 .35 .22 .41 .06 C .46 .22 .58 .34 .82 .35 / an arrow with curved arms that points down
10C39 / G M .41 .00 L .41 .95 M .00 .65 C .23 .66 .35 .78 .41 .94 C .46 .78 .58 .66 .82 .65 / an arrow with curved arms that points up
10C3A / G M .56 1.00 L .56 .00 M .06 1.00 C .16 .82 .17 .62 .09 .41 L .56 .65 / a stem with a bar to the left that bends up in a curved arm
10C3B / G M .06 1.00 L .06 .50 L .53 .94 L .53 .00 / a short stem and a long stem joined by a stroke that rises to the right
10C3C / G M .04 .74 L .22 .94 L .41 .73 L .59 .94 L .78 .74 M .41 .73 L .41 .00 / a stem with two arms that rise and bend down again at their ends
10C3D / G M .18 .97 C .08 .87 .05 .79 .07 .72 C .11 .48 .51 .48 .51 .16 C .51 .10 .48 .05 .45 .00 M .31 .52 C .34 .73 .42 .87 .57 .87 / a wavy stroke like Latin S turned round, with a branch that rises to the right
10C3E / G M .06 1.00 L .06 .00 / a plain stem
10C3F / G M .06 .94 L .72 .94 L .72 .06 L .06 .06 L .06 .94 / a square
10C40 / G M .04 .45 L .52 .94 L .99 .45 / a wide roof at the top
10C41 / G M .05 .98 L .32 .63 L .32 .00 M .59 .98 L .32 .63 M .02 .44 L .62 .44 / like Latin Y with a bar across its stem
10C42 / G W .65 M .05 .98 L .32 .63 L .32 .00 M .59 .98 L .32 .63 M .32 .98 L .65 .72 / like Latin Y whose right arm is crossed by a short bar
10C43 / G W .75 M .02 .68 L .39 .95 L .75 .68 M .39 .95 L .39 .56 M .39 .53 L .12 .31 L .39 .06 L .66 .31 Z / an arrow that points up, standing on a diamond
10C44 / G M .04 .45 L .52 .94 L .99 .45 M .04 .02 L .52 .51 L .99 .02 / two wide roofs, one over the other
10C45 / G M .06 1.00 L .06 .00 M .06 .35 L .55 .61 C .43 .42 .46 .19 .57 .00 / a stem with an arm to the right that bends down in a curved leg, like Latin h
10C46 / G M .06 1.00 L .06 .33 L .72 .94 L .72 .00 / like Latin N turned round, whose left stem stops short of the foot
10C47 / G W .7 M .15 .02 C .06 .10 .06 .18 .06 .24 C .06 .41 .20 .52 .39 .52 C .58 .52 .72 .41 .72 .24 C .72 .18 .72 .10 .63 .02 M .32 1.01 C .42 .84 .40 .68 .32 .52 M .38 .72 L .70 .68 C .66 .79 .68 .90 .72 .98 / a ring open at the foot, with two short horns joined by a bar on its top
10C48 / G M .06 .06 L .06 .94 L .76 .06 L .76 .94 L .06 .06 / two stems with a cross like Latin X between them
""")
ABOUT = "Old Turkic runs from right to left. The letters are straight strokes, angles and bows cut into stone, as tall as capitals. Many letters have two shapes, one from the Orkhon valley and one from the Yenisei."
alphabet(globals(), FORMS, words=NOTES, bold=0.82, depth=0.35, pairs=lambda a, b: False)
METRICS = (1010, -410)
_l = [chr(u) for u in FORMS]
_words = " ".join("".join(_l[(i * a + b) % len(_l)] for a, b in ((1, 0), (7, 3), (5, 1), (3, 2))[:2 + i % 3]) for i in range(len(_l)))
QA = dict(
    code="Orkh", ocr=None, letters=[c for c in _l if c not in ""], words=_words, ref="𐰀",
    trusted=["npm/noto-sans-old-turkic"], pointed=_words, room=(-560, 1330))
ACCEPTED = {"a sharp corner in bold, drawn like the corners of Arbux Sans's Z, N and M": "𐰀𐰁𐰃𐰇𐰞𐰡𐰤𐰥𐰯𐰰𐰵𐰶𐰷𐰻𐱆𐱈"}      # looked at zoomed in (qa_zoom.py)
