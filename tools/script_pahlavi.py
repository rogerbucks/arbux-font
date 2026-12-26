"""Arbux Inscriptional Pahlavi: original drawings for Middle Persian, a language of ancient Iran, as it was cut in stone. A preview until specialists approve it.

Round hooks and bent strokes with flat feet. Drawn with tools/alphabet.py. What every character must look like: docs/scripts/pahlavi.txt.
"""
from alphabet import alphabet, table

SCRIPT = dict(tag="phli", lang="pal-Phli", name="Inscr Pahlavi", rtl=True)
GALLERY = ("Middle East", "Middle Persian, on stone", None)
FORMS, NOTES = table("""
10B60 / G M .33 1.00 L .52 .07 M 1.05 1.00 L 1.05 .07 L .00 .07 / a stem at the right on a long bar, with a leaning stroke at its left
10B61 / G M 1.39 .62 L 1.39 -.20 L .00 -.20 / a low corner: a short stem and a long bar to the left below the line
10B62 / G M .42 .98 C .69 .52 .82 .35 .89 .00 M .00 .07 L .86 .07 / a stroke that falls to the right, with a bar to the left at its foot
10B63 / G M .17 .92 C .43 1.01 .60 .93 .60 .76 C .60 .59 .42 .52 .25 .44 C .54 .44 .72 .25 .72 .01 C .72 -.24 .46 -.32 .28 -.32 C .18 -.32 .11 -.32 .00 -.29 / like the digit 3 that goes below the line
10B64 / G M .25 .00 C .08 .35 .05 .64 .12 .81 C .20 .96 .48 1.01 .71 .90 C .85 .84 .97 .75 1.14 .75 C 1.29 .75 1.37 .84 1.37 1.00 M .77 .85 L .77 .24 C .77 .05 .86 .02 1.15 .07 / a wide wave on two legs, the right one with a foot
10B65 / G M .06 .72 C .12 .88 .26 .95 .42 .95 C .63 .95 .74 .81 .74 .61 C .74 .27 .46 .13 .12 .06 M .37 .07 L .89 .07 / like the digit 2
10B66 / G M .55 .93 C .32 .98 .15 .92 .15 .72 C .15 .48 .35 .35 .51 .25 C .35 .12 .20 .07 .00 .06 / like Latin s with a corner at the lower right
10B67 / G M .00 .06 C .28 .01 .46 .07 .46 .32 C .46 .52 .38 .56 .38 .70 C .38 .87 .49 .95 .65 .95 C .80 .95 .91 .85 .91 .70 C .91 .53 .83 .48 .83 .32 C .83 .15 .92 .06 1.08 .06 C 1.25 .06 1.32 .18 1.32 .28 C 1.32 .36 1.31 .42 1.28 .48 / like the Greek capital omega with a hook at the right
10B68 / G M .71 1.32 C .48 1.42 .08 1.39 .08 1.04 C .08 .81 .31 .70 .31 .48 C .31 .30 .18 .18 .05 .07 L .66 .07 / a tall hook that winds down to a foot at the right
10B69 / G M .05 .85 C .17 .95 .26 .95 .38 .95 C .60 .95 .72 .82 .72 .64 C .72 .36 .48 .18 .18 .07 / a round hook, open at the left
10B6A / G M .03 .92 C .31 1.01 .47 .93 .47 .76 C .47 .59 .31 .50 .12 .43 C .40 .44 .54 .25 .54 .05 C .54 -.18 .29 -.32 .02 -.38 M .26 -.37 L .78 -.37 / like the digit 3 that goes below the line and has a foot to the right
10B6B / G M .18 1.42 L .18 .32 M .18 .41 C .46 .52 .68 .39 .68 .13 C .68 -.21 .35 -.19 .02 -.36 / like Latin h whose right leg swings to the left below the line
10B6C / G M .34 1.33 C .22 1.10 .23 1.04 .34 .85 L .48 .53 L .23 .21 C .34 .08 .46 .06 .60 .06 C .88 .06 1.01 .27 1.01 .50 C 1.01 .76 .85 .95 .58 .95 C .35 .95 .20 .87 .05 .76 / a big bow to the right that crosses a bent stroke at its left
10B6D / G M .23 1.00 C .26 .65 .35 .41 .46 .18 C .38 -.07 .26 -.24 .11 -.37 L .85 -.37 / a bent stroke that goes below the line and ends in a foot to the right
10B6E / G M .00 .92 C .25 .99 .49 .92 .49 .65 C .49 .35 .25 .15 .00 .06 M .50 .85 C .69 .98 1.09 1.04 1.09 .62 C 1.09 .33 .86 .15 .62 .06 / two round hooks side by side that touch at the top
10B6F / G M 1.05 .07 L .62 .07 C .26 .07 .08 .24 .08 .53 C .08 .79 .26 .95 .46 .95 C .71 .95 .83 .78 .83 .45 L .83 -.22 / like Latin Q or q: a ring with a short stem below and a short bar at the right
10B70 / G M .81 -.38 L .11 -.38 C .28 -.25 .40 -.07 .41 .14 C .20 .30 .08 .44 .08 .64 C .08 .84 .20 .95 .35 .95 C .52 .95 .60 .84 .61 .65 C .62 .50 .69 .43 .82 .43 C .95 .43 1.01 .53 1.01 .65 L 1.01 .82 / a wave with a cup at the right, on a bent stroke that ends in a foot below the line
10B71 / G M .02 .92 C .29 1.01 .47 .88 .47 .64 C .47 .38 .28 .19 .05 .06 M .14 .07 L 1.22 .07 M .62 .92 C .89 1.01 1.08 .88 1.08 .64 C 1.08 .38 .89 .19 .71 .08 / two letters like the digit 2, joined at the foot
10B72 / G M .18 1.00 C .28 .72 .37 .42 .40 .25 C .32 -.02 .22 -.22 .06 -.38 L .87 -.38 M .35 .58 C .42 .75 .55 .81 .69 .81 C .91 .81 1.02 .65 1.02 .47 C 1.02 .33 .94 .24 .82 .15 / a bent stroke that ends in a foot below the line, with a round hook at its right
10B78 / G M .00 .92 C .23 1.01 .32 .88 .32 .70 L .32 -.45 / the number one: a tall stem with a hook at its upper left
10B79 / G M .00 .92 C .23 1.01 .32 .88 .32 .70 L .32 -.45 M .51 .92 C .74 1.01 .83 .88 .83 .70 L .83 -.45 / the number two: two hooked stems
10B7A / G M .00 .92 C .23 1.01 .32 .88 .32 .70 L .32 -.45 M .51 .92 C .74 1.01 .83 .88 .83 .70 L .83 -.45 M 1.02 .92 C 1.25 1.01 1.34 .88 1.34 .70 L 1.34 -.45 / the number three: three hooked stems
10B7B / G M .00 .92 C .23 1.01 .32 .88 .32 .70 L .32 -.45 M .51 .92 C .74 1.01 .83 .88 .83 .70 L .83 -.45 M 1.02 .92 C 1.25 1.01 1.34 .88 1.34 .70 L 1.34 -.45 M 1.52 .92 C 1.75 1.01 1.85 .88 1.85 .70 L 1.85 -.45 / the number four: four hooked stems
10B7C / G M .00 .93 C .38 .99 .74 .98 .74 .72 L .74 .00 / the number ten: a flat bar that turns down into a stem at the right
10B7D / G M .03 .93 C .28 1.01 .42 .92 .42 .75 C .42 .58 .25 .47 .08 .39 C .35 .38 .51 .19 .51 -.01 C .51 -.24 .32 -.32 .18 -.32 C .12 -.32 .06 -.32 .00 -.31 / the number twenty: like the digit 3 that goes below the line
10B7E / G M .52 1.42 C .25 .96 .08 .50 .08 .07 L .62 .07 C .55 -.15 .42 -.32 .25 -.45 O .48 .75 .22 .21 / the number one hundred: a tall leaning stroke with a ring at its right and a bent foot
10B7F / G M .88 1.42 L .88 .53 L .31 .53 C .12 .53 .08 .64 .08 .75 C .08 .87 .17 .95 .28 .95 C .42 .95 .47 .87 .47 .72 L .47 -.37 L 1.23 -.37 / the number one thousand: a tall stem joined to a ring, whose right side runs down to a foot
""")
ABOUT = "Inscriptional Pahlavi runs from right to left. Its letters are round hooks and bent strokes with flat feet, as tall as capitals; many go below the line. The last eight characters are numbers."
alphabet(globals(), FORMS, words=NOTES, bold=0.8, high=0.86, depth=0.35, pairs=lambda a, b: False)
METRICS = (1110, -410)
_l = [chr(u) for u in FORMS]
_words = " ".join("".join(_l[(i * a + b) % len(_l)] for a, b in ((1, 0), (7, 3), (5, 1), (3, 2))[:2 + i % 3]) for i in range(len(_l)))
QA = dict(
    code="Phli", ocr=None, letters=[c for c in _l if c not in ""], words=_words, ref="𐭠",
    trusted=["npm/noto-sans-inscriptional-pahlavi"], pointed=_words, room=(-560, 1430))
ACCEPTED = {"a sharp corner in bold, drawn like the corners of Arbux Sans's Z, N and M": "𐭨𐭭𐭰𐭱𐭲𐭾"}      # looked at zoomed in (qa_zoom.py)
