"""Arbux Old North Arabian: original drawings for the old languages of north and central Arabia. A preview until specialists approve it.

Round and leaning strokes with rings and gates. Drawn with tools/alphabet.py. What every character must look like: docs/scripts/oldnortharabian.txt.
"""
from alphabet import alphabet, table

SCRIPT = dict(tag="narb", lang="xna-Narb", name="Old North Arabian", rtl=True)
GALLERY = ("Middle East", "Dadanitic, Safaitic and other old languages of Arabia", None)
FORMS, NOTES = table("""
10A80 / G M .05 .95 L .57 .64 C .65 .59 .68 .53 .68 .42 L .68 .00 M .32 .78 L .21 .40 / a falling stroke that bends down into a stem, with a short stroke hanging from its middle
10A81 / G M .05 .03 L .43 .82 C .54 1.01 .82 1.01 .75 .70 L .68 .42 / a leaning stem whose top bends over into a hook at the right
10A82 / G M .05 .03 L .53 .95 L 1.01 .03 M .53 .90 L .53 .02 / an arrow head on a stem, with long arms that reach the line
10A83 / G M .05 .03 C .17 .16 .19 .35 .22 .65 C .25 .85 .32 .95 .49 .95 C .68 .95 .75 .82 .74 .61 C .72 .35 .63 .16 .53 .03 / a tall arch with bowed legs
10A84 / G O .26 .60 .20 .20 M .26 .37 L .26 .02 M .42 .78 L .52 .95 / a ring on a stem, with a short stroke that rises at its right
10A85 / G O .50 .48 .44 .44 M .50 .92 L .50 .05 / a large ring with an upright stroke through it
10A86 / G M .05 .95 L .42 .75 L .05 .49 L .42 .25 L .05 .04 / a zigzag of four strokes, like the digit 3 with sharp corners
10A87 / G M .05 .95 C .32 .93 .48 .73 .48 .50 C .48 .25 .32 .05 .05 .04 / a bow like a closing bracket
10A88 / G M .28 .05 L .07 .91 L .91 .91 L .72 .05 / a gate whose legs lean inward
10A89 / G M .05 .95 L .75 .04 M .75 .95 L .05 .04 / like Latin X
10A8A / G M .23 .05 L .06 .74 L .84 .74 L .68 .05 M .45 .95 L .45 .74 / a gate whose legs lean inward, with a short stem on its roof
10A8B / G M .23 .05 L .06 .74 L .84 .74 L .68 .05 M .06 .74 L .24 .95 / a gate whose legs lean inward, with a short stroke that rises from its left corner
10A8C / G M .05 .95 L .38 .78 L .08 .21 L .41 .04 / like Latin Z with a leaning middle
10A8D / G M .05 .92 L .32 .92 C .55 .92 .58 .81 .51 .64 C .43 .45 .26 .21 .13 .04 M .48 .58 L .72 .04 / a hook like the digit 7 on two spread legs
10A8E / G O .45 .75 .20 .20 M .45 .52 L .45 .02 M .31 .58 L .06 .04 M .60 .58 L .85 .04 / a ring on three legs
10A8F / G O .53 .57 .24 .24 M .53 .30 L .53 .01 M -.01 .56 L .26 .56 M .80 .56 L 1.08 .56 M .33 .78 L .20 .95 M .73 .78 L .85 .95 M .33 .36 L .19 .20 M .73 .36 L .86 .20 / a ring with seven rays, like a sun
10A90 / G M .12 .19 C -.02 .48 .12 .83 .51 .83 C .89 .83 1.03 .48 .89 .19 / a wide arch with feet that turn inward
10A91 / G M .23 .04 L .06 .74 L .84 .74 L .68 .04 M .28 .95 L .28 .74 M .62 .95 L .62 .74 / a gate whose legs lean inward, with two short stems on its roof
10A92 / G O .30 .49 .24 .24 / a ring in the middle of the height
10A93 / G M .06 .91 L .73 .91 L .73 .06 L .06 .06 L .06 .91 M .39 .91 L .39 .06 / a box with an upright stroke in its middle
10A94 / G M .25 .05 C .46 .05 .55 .25 .55 .50 C .55 .75 .46 .94 .25 .94 C .09 .94 .03 .84 .08 .72 C .14 .58 .18 .56 .18 .50 C .18 .42 .14 .39 .08 .27 C .03 .15 .09 .05 .25 .05 / a closed bow with a notch at its left, like a bean
10A95 / G W .7 M .06 .69 L .06 .26 L .38 .48 L .06 .69 M .37 .93 C .60 .76 .71 .64 .71 .48 C .71 .33 .60 .21 .37 .04 / a small triangle that points right, in front of a bow like a closing bracket
10A96 / G M .05 .54 L .35 .91 L .86 .91 L .86 .00 M .37 .88 L .37 .00 / a gate with an arm that falls from its left corner
10A97 / G W .8 M .05 .95 C .49 .87 .85 .62 .85 .39 C .85 .25 .77 .18 .64 .04 M .32 .87 L .08 .56 M .52 .78 L .27 .41 M .71 .65 L .46 .25 / a falling bow with three short teeth hanging from it at the left, like a comb
10A98 / G M .06 .95 L .28 .04 M 1.01 .95 L .79 .04 M .18 .51 L .90 .51 / like Latin H whose legs lean inward
10A99 / G M .06 .95 L .28 .04 M 1.01 .95 L .79 .04 M .18 .51 L .90 .51 M .53 .95 L .53 .51 / like Latin H whose legs lean inward, with a third stroke that stands on its bar
10A9A / G O .23 .77 .17 .17 M .23 .58 L .23 .02 / a small ring on a stem
10A9B / G O .33 .58 .17 .17 M .33 .38 L .33 .02 M .18 .74 L .05 .95 M .48 .74 L .62 .95 / a small ring on a stem, with two strokes like horns
10A9C / G M .05 .48 L .28 .84 C .40 1.01 .58 .96 .58 .75 C .58 .50 .38 .24 .19 .02 M .51 .47 C .65 .44 .70 .35 .70 .18 L .70 .00 / a leaning hook with a tail to the lower left, and a small leg at its right
10A9D / G M .07 1.00 L .07 .00 / a plain stem, the number one
10A9E / G M .28 .74 L .49 .52 L .28 .28 L .05 .52 L .28 .74 / a small diamond, the number ten
10A9F / G W .8 M .50 .72 L .28 .94 L .05 .72 L .28 .50 L .50 .28 L .28 .05 L .05 .28 L .28 .50 L .50 .72 / two small diamonds, one on the other, the number twenty
""")
ABOUT = "Old North Arabian letters are made of leaning strokes, rings and gates, as tall as capitals, written from right to left. They were cut into rock in many styles; Unicode shows one of them. The last three signs are numbers."
alphabet(globals(), FORMS, words=NOTES, bold=0.8, depth=0.35, pairs=lambda a, b: False)
METRICS = (1010, -410)
_l = [chr(u) for u in FORMS]
_words = " ".join("".join(_l[(i * a + b) % len(_l)] for a, b in ((1, 0), (7, 3), (5, 1), (3, 2))[:2 + i % 3]) for i in range(len(_l)))
QA = dict(
    code="Narb", ocr=None, letters=[c for c in _l if c not in ""], words=_words, ref="𐪀",
    trusted=["npm/noto-sans-old-north-arabian"], pointed=_words, room=(-560, 1330))
ACCEPTED = {"a sharp corner in bold, drawn like the corners of Arbux Sans's Z, N and M": "𐪈𐪊𐪋𐪑𐪕"}      # looked at zoomed in (qa_zoom.py)
