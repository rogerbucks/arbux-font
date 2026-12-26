"""Arbux Carian: original drawings for Carian, an old language of south-west Turkey. A preview until specialists approve it.

Plain capitals, close to Greek ones. Drawn with tools/alphabet.py. What every character must look like: docs/scripts/carian.txt.
"""
from alphabet import alphabet, table

SCRIPT = dict(tag="cari", lang="xcr-Cari", name="Carian")
GALLERY = ("Europe and the Caucasus", "Carian, an old language of south-west Turkey", None)
FORMS, NOTES = table("""
102A0 / G M .06 .00 L .45 .94 L .82 .00 M .25 .37 L .64 .37 / like Latin A
102A1 / G M .06 .94 L .32 .94 C .51 .94 .60 .87 .60 .75 C .60 .61 .51 .52 .34 .52 L .06 .52 M .34 .52 C .54 .52 .63 .44 .63 .30 C .63 .14 .52 .06 .34 .06 L .06 .06 L .06 .94 / like Latin B
102A2 / G M .73 .90 C .63 .94 .55 .95 .48 .95 C .20 .95 .06 .76 .06 .50 C .06 .22 .20 .05 .48 .05 C .57 .05 .65 .06 .72 .08 / like Latin C
102A3 / G M .38 .94 L .08 .06 L .68 .06 L .38 .94 / a tall triangle, like the Greek capital delta
102A4 / G M .06 1.00 L .06 .00 M .06 .94 L .58 .83 M .06 .55 L .48 .46 M .06 .15 L .58 .04 / like Latin E whose bars slope down to the right
102A5 / G M .06 .00 L .06 1.00 M .06 .94 L .58 .83 M .06 .55 L .47 .46 / like Latin F whose bars slope down to the right
102A6 / G M .28 .94 L .28 .06 M .00 .94 L .56 .94 M .00 .06 L .56 .06 / like Latin I with a bar at its top and foot
102A7 / G M .06 .94 L .69 .94 L .69 .06 L .06 .06 L .06 .94 M .06 .52 L .69 .52 / a tall box with a bar across its middle
102A8 / G W .85 O .46 .50 .40 .45 M .46 .95 L .46 .05 M .06 .52 L .86 .52 / a ring with an upright cross inside
102A9 / G M .06 .00 L .06 .94 L .59 .83 / a stem with an arm that slopes down to the right from its top
102AA / G M .06 .00 L .06 .93 L .73 .32 L .73 1.00 / like Latin N whose right stem stops short of the foot
102AB / G O .46 .50 .40 .45 / like Latin O
102AC / G M .06 .00 L .06 .62 C .06 .84 .18 .95 .38 .95 C .60 .95 .72 .84 .72 .57 / an arch whose right leg is short
102AD / G O .41 .63 .35 .32 M .41 .28 L .41 .00 / a ring on a short stem
102AE / G M .58 1.00 L .58 .00 M .58 .77 L .37 .77 C .15 .77 .06 .67 .06 .52 C .06 .38 .15 .27 .37 .27 L .58 .27 / a stem with a round bowl at its left, at middle height
102AF / G M .06 .00 L .06 .94 L .29 .94 C .49 .94 .58 .85 .58 .70 C .58 .53 .49 .45 .29 .45 L .06 .45 M .09 .41 L .39 .14 / like Latin P with a short slanting tail under its bowl
102B0 / G M .06 .00 L .33 .94 L .63 .06 L .93 .94 L 1.19 .00 / like Latin M with spread legs
102B1 / G M .00 .94 L .75 .94 M .37 .94 L .37 .00 / like Latin T
102B2 / G M .06 1.00 L .39 .38 L .72 1.00 M .39 .38 L .39 .00 / like Latin Y
102B3 / G O .41 .52 .35 .32 M .41 1.00 L .41 .00 / a ring with a tall stem through it, like the Greek capital phi
102B4 / G M .08 1.00 L .74 .00 M .71 1.00 L .06 .00 / like Latin X
102B5 / G M .44 1.00 L .44 .00 M .06 1.00 L .44 .45 L .82 1.00 / a stem with two arms that rise from its middle
102B6 / G M .00 .06 L .35 .06 C .17 .19 .10 .35 .10 .55 C .10 .81 .25 .95 .49 .95 C .74 .95 .88 .81 .88 .55 C .88 .35 .82 .19 .64 .06 L .98 .06 / like the Greek capital omega
102B7 / G W .7 M 1.19 .06 L .07 .06 L .33 .94 L .63 .06 L .93 .94 L 1.19 .06 / like Latin M on a bar, two triangles side by side
102B8 / G O .46 .50 .40 .45 M .46 .95 L .46 .05 / a ring with an upright inside
102B9 / G M .55 1.00 L .55 .00 M .55 .94 C .20 .94 .06 .76 .06 .50 C .06 .24 .20 .06 .55 .06 M .06 .52 L .55 .52 / half a ring at the left of a stem, with a bar across its middle
102BA / G M .06 .94 L .57 .94 L .57 .06 L .06 .06 L .06 .94 / a tall box
102BB / G M .06 .94 L .57 .94 L .57 .42 L .06 .42 L .06 .94 M .32 .42 L .32 .00 / a square on a short stem
102BC / G M .06 .94 L .68 .94 L .38 .06 L .06 .94 / a tall triangle that points down
102BD / G M .37 .48 L .06 .94 L .68 .94 L .37 .48 M .37 .50 L .37 .00 / a triangle that points down, on a stem
102BE / G M .04 .55 L .45 .93 L .86 .55 M .04 .03 L .45 .42 L .86 .03 / two wide roofs, one over the other
102BF / G M .06 .00 L .06 .94 L .94 .94 L .94 .00 M .50 .94 L .50 .00 / a bar on three legs
102C0 / G M .07 .06 L .72 .94 L .09 .94 L .74 .06 L .07 .06 / two triangles that meet at their points, like an hourglass
102C1 / G M .06 .00 L .72 .94 L .08 .94 L .74 .00 / like Latin X with a bar across its top
102C2 / G M .00 .95 C .25 .92 .35 .75 .35 .50 C .35 .25 .25 .08 .00 .05 M .94 .95 C .69 .92 .59 .75 .59 .50 C .59 .25 .69 .08 .94 .05 / two bows back to back
102C3 / G W .65 M .35 .95 C .15 .95 .06 .84 .06 .67 C .06 .50 .14 .40 .32 .40 M .41 .59 C .58 .59 .67 .48 .67 .33 C .67 .16 .58 .05 .36 .05 / two bows, the upper one open at the right and the lower one open at the left, that do not touch
102C4 / G M .05 .63 L .25 .94 L .88 .00 M 1.04 .63 L .83 .94 L .20 .00 / like Latin X whose upper ends bend down again
102C5 / G M .06 1.00 L .06 .00 M .49 1.00 L .49 .00 M .92 1.00 L .92 .00 M .06 .52 L .92 .52 / three stems with a bar through their middle
102C6 / G M .26 .98 L .57 .59 M .00 .58 L .57 .58 C .40 .50 .38 .39 .38 .32 C .38 .15 .49 .05 .67 .05 C .82 .05 .91 .12 .95 .23 / an arrowhead that points right, over a bow open at the right
102C7 / G M .45 .00 L .45 .91 M .03 .55 L .45 .94 L .87 .55 / an arrow that points up
102C8 / G M .06 1.00 L .06 .44 M .69 1.00 L .69 .44 M .38 .56 L .38 .00 / two short uprights at the top and one between them at the foot
102C9 / G M .60 .95 C .22 .95 .06 .75 .06 .44 C .06 .19 .18 .05 .37 .05 C .55 .05 .66 .16 .66 .32 C .66 .48 .57 .58 .42 .58 C .35 .58 .31 .58 .26 .55 / like the digit 6, with a bowl that stays open at the left
102CA / G M .21 .96 C .34 .84 .38 .70 .38 .55 C .38 .38 .32 .21 .17 .07 M .00 .05 C .54 .08 .85 .38 .85 .76 C .85 .85 .84 .93 .82 1.00 / a big bow that rises to the right, with a smaller bow inside that starts at its foot
102CB / G M .20 .04 C .32 .15 .38 .28 .38 .45 C .38 .65 .28 .87 .09 .94 M .00 .94 C .52 .92 .85 .61 .85 .22 C .85 .13 .84 .05 .82 .00 / a big bow that falls to the right, with a smaller bow inside that starts at its top
102CC / G M .06 1.00 L .06 .62 C .06 .47 .15 .40 .32 .40 C .46 .40 .55 .42 .65 .46 M .55 1.00 C .48 .69 .48 .31 .55 .00 / like the digit 4 with a cup at the left, a bent stem and a bar that runs on past it
102CD / G M .06 1.00 L .06 .00 M .06 .47 C .17 .42 .28 .40 .40 .40 C .58 .40 .66 .48 .66 .64 L .66 1.00 / a stem with a curved arm at the right that rises to the top, like the Greek small letter mu
102CE / G W .7 M .06 .00 L .45 .94 L .83 .00 M .34 .15 L .55 .15 / like Latin A with a low bar that does not touch its legs
102CF / G M .06 1.00 L .06 .00 M .69 1.00 L .69 .00 M .06 .52 L .69 .52 / like Latin H
102D0 / G M .06 1.00 L .06 .52 L .70 .52 L .70 1.00 M .38 1.00 L .38 .00 / a square cup with a long stem through its middle, like a trident
""")
ABOUT = "Carian letters look like plain Greek capitals and are as tall as Latin ones, but most have a sound of their own. Old texts run in both directions; Unicode gives the left-to-right shapes."
alphabet(globals(), FORMS, words=NOTES, bold=0.85, depth=0.35, pairs=lambda a, b: False)
METRICS = (1010, -410)
_l = [chr(u) for u in FORMS]
_words = " ".join("".join(_l[(i * a + b) % len(_l)] for a, b in ((1, 0), (7, 3), (5, 1), (3, 2))[:2 + i % 3]) for i in range(len(_l)))
QA = dict(
    code="Cari", ocr=None, letters=[c for c in _l if c not in ""], words=_words, ref="𐊠",
    trusted=["npm/noto-sans-carian"], pointed=_words, room=(-560, 1330))
ACCEPTED = {"a sharp corner in bold, drawn like the corners of Arbux Sans's Z, N and M": "𐊣𐊪𐊶𐊷𐊼𐊽𐋀𐋁"}      # looked at zoomed in (qa_zoom.py)
