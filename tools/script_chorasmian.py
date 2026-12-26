"""Arbux Chorasmian: original drawings for Chorasmian, the old language of Khwarazm on the lower Amu Darya. A preview until specialists approve it.

Plain stems, bows and hooks on one line. Drawn with tools/alphabet.py. What every character must look like: docs/scripts/chorasmian.txt.
"""
from alphabet import alphabet, table

SCRIPT = dict(tag="chrs", lang="xco-Chrs", rtl=True)
GALLERY = ("Central Asia", "Chorasmian", None)
FORMS, NOTES = table("""
10FB0 / G M 1.78 1.29 L 1.67 .70 C 1.60 .35 1.41 .06 1.08 .06 M 1.67 .66 C 1.69 .27 1.82 .06 2.04 .06 J 1.08 .06 2.00 .06 / a bar with a short upright at its right end; joined, a peak on the line with a long arm up
10FB1 / G M .41 1.19 C .34 .86 .23 .70 .06 .57 M .19 .72 C .34 .70 .52 .70 .65 .62 / a tiny peak with a long arm up, above the line
10FB2 / G (i M .81 1.23 C 1.19 .95 1.19 .64 1.19 .56 C 1.19 .17 .82 .06 .46 .06 ) (r M .82 1.23 C 1.04 .87 1.19 .52 1.28 .06 L .35 .06 ) (n L -.00 .06 ) J .53 .06 1.19 .06 / a bow that opens to the left; joined at the right, a slanting stroke on a bar
10FB3 / G N M .01 1.19 L 1.07 1.19 L .85 -.04 J .89 .06 .89 .06 / like the digit 7
10FB4 / G N M .03 1.01 C .31 .89 .64 .85 .93 .93 M .99 1.30 C .97 .77 .79 .30 .60 -.02 J .68 .06 .68 .06 / like the digit 4 without its corner: a small arm on a leaning stroke
10FB5 / G N (i M .03 1.22 L 1.04 .77 L .30 -.41 ) (r M .15 1.26 L 1.04 .06 C .78 -.15 .41 -.30 .04 -.37 ) J 1.04 .06 1.04 .06 / an angle that points to the right
10FB6 / G N M .11 1.29 C .20 .75 .16 .36 .12 -.14 J .16 .06 .16 .06 / a plain stem that bows a little
10FB7 / G M .01 1.12 C .30 1.26 .52 1.14 .52 .91 C .52 .67 .38 .57 .12 .57 / a small hook that opens to the left, above the line
10FB8 / G M .05 1.23 C .16 1.12 .20 .96 .20 .77 L .20 -.03 J .20 .06 .20 .06 / a stem with a bent top
10FB9 / G N M .01 1.17 L .78 1.17 C 1.15 1.17 1.24 1.00 1.24 .69 L 1.24 -.03 M .30 1.17 L .30 -.03 J 1.24 .06 1.24 .06 / a gate: two legs under a bar that sticks out at the left
10FBA / G N M .14 1.29 C .35 .76 .31 .37 .07 -.12 J .18 .06 .18 .06 / a plain bow, like a closing bracket
10FBB / G M .43 1.25 C .52 .94 .82 .74 1.26 .70 M 1.33 1.29 C 1.33 .57 .94 .06 .34 .06 J .34 .06 1.13 .06 / like the digit 7 with a long tail; joined at the left, like Latin y
10FBC / G M .07 1.87 C .51 1.34 1.06 .82 1.06 .50 C 1.06 .17 .60 .06 .07 .06 J .23 .06 .60 .06 / a long stroke that turns back to a bar on the line
10FBD / G N M .50 1.65 L .50 -.55 M .01 1.17 L 1.51 1.17 C 1.66 .52 1.48 .06 1.15 .06 L .87 .06 J 1.04 .06 1.04 .06 / a long stem crossed by a bar whose right end comes down and curls in
10FBE / G (n M .11 1.28 L .11 -.68 ) (l M .11 1.28 L .11 .38 C .11 .15 .01 .06 -.17 .06 ) J -.10 .06 .11 .06 / a long plain stem; joined at the left, a stem with a foot
10FBF / G M .36 1.47 L .36 .48 M .36 .73 C .48 .93 .63 1.01 .82 1.01 C 1.11 1.01 1.31 .81 1.31 .54 C 1.31 .23 1.07 .06 .78 .06 L .01 .06 J .08 .06 .94 .06 / a short stem with a bow at its right that turns back to a bar on the line
10FC0 / G M .07 1.14 C .27 .79 .46 .59 .71 .46 M .86 1.29 C .81 .73 .68 .24 .53 -.14 / like Latin y with a straight tail
10FC1 / G M .71 1.24 C .82 1.12 .83 .98 .83 .79 L .83 .06 L .25 .06 J .30 .06 .83 .06 / a bow that opens to the left; joined at the left, a stem on a bar
10FC2 / G N M .05 1.10 C .27 .92 .51 .77 .81 .71 M .95 1.29 C .88 .79 .75 .34 .58 -.12 J .66 .06 .66 .06 / a small arm on a leaning stroke
10FC3 / G N M .10 1.29 L .10 -.45 M .10 .45 C .41 .22 .74 .06 .96 .06 C 1.15 .06 1.44 .69 1.68 1.27 M .52 .20 C .67 .49 .82 .84 1.00 1.27 J .89 .06 .89 .06 / a long stem with two leaning arms on a bar at its right
10FC4 / G M 1.96 1.19 L .60 1.19 C .27 1.19 .09 .94 .09 .62 C .09 .27 .27 .06 .57 .06 C .86 .06 1.06 .21 1.06 .51 L 1.06 1.19 M 1.96 1.19 C 2.00 .94 2.00 .78 2.00 .66 C 2.00 .27 1.82 .06 1.56 .06 C 1.30 .06 1.12 .16 1.06 .43 J .42 .06 1.60 .06 / two rings side by side under one bar
10FC5 / G M .08 1.29 C .19 1.03 .19 .74 .17 -.01 / the number one: a plain stem that bows a little
10FC6 / G M .07 1.28 C .18 1.03 .18 .76 .16 -.02 M .55 1.28 C .66 1.03 .66 .76 .64 -.02 / the number two: two stems
10FC7 / G M .08 1.28 C .19 1.03 .19 .76 .17 -.02 M .56 1.28 C .67 1.03 .67 .76 .65 -.02 M 1.04 1.28 C 1.15 1.03 1.15 .76 1.13 -.02 / the number three: three stems
10FC8 / G M .07 1.28 C .18 1.03 .18 .75 .16 -.02 M .55 1.28 C .66 1.03 .66 .75 .64 -.02 M 1.03 1.28 C 1.14 1.03 1.14 .75 1.12 -.02 M 1.50 1.28 C 1.61 1.03 1.61 .75 1.60 -.02 / the number four: four stems
10FC9 / G N (i M .03 1.51 C .58 1.32 1.07 .85 1.07 .54 C 1.07 .19 .58 .06 .01 .06 ) (r M .01 1.69 C .48 1.34 .76 1.05 1.04 .77 C .82 .46 .52 .15 .21 -.13 ) J 1.04 .77 1.04 .77 / the number ten: a bow that opens to the left; joined, an angle that points to the right
10FCA / G N (i M -.00 1.69 C .60 1.70 .82 1.49 .82 1.29 C .82 1.02 .51 .81 .14 .77 C .60 .87 1.06 .67 1.06 .32 C 1.06 .01 .64 -.25 .33 -.37 ) (r M .36 1.70 C .79 1.53 1.01 1.33 1.01 1.16 C 1.01 .91 .60 .77 .05 .77 M .57 .77 C .93 .71 1.04 .48 1.04 .28 C 1.04 .01 .79 -.15 .51 -.26 ) J .57 .77 .57 .77 / the number twenty: two bows, one over the other, like the digit 3
10FCB / G M .32 1.69 C .94 1.70 1.17 1.49 1.17 1.29 C 1.17 1.02 .85 .81 .48 .77 C 1.13 .87 1.66 .61 1.66 .06 C 1.66 -.34 1.31 -.59 .89 -.59 C .52 -.59 .23 -.48 .04 -.26 D .85 .06 1.7 / the number one hundred: like the digit 3 with a big lower bow and a dot inside it
""")
ABOUT = "Chorasmian is written from right to left. Neighbouring letters join along the line and some change their shape when they do. Many letters never join to the left, and a few never join."
alphabet(globals(), FORMS, words=NOTES, bold=0.72, high=0.85, depth=0.35)
LEANING = 140                                              # see varstroke.py
METRICS = (1110, -480)
_l = [chr(u) for u in FORMS]
_words = " ".join("".join(_l[(i * a + b) % len(_l)] for a, b in ((1, 0), (7, 3), (5, 1), (3, 2))[:2 + i % 3]) for i in range(len(_l)))
OWN = {                                                    # forms that are not the letter with a bar
    (0x10FB0, ""): "G M 1.67 1.03 L 1.67 .51 L -.00 .51",
    (0x10FBB, ".medi"): "G J .34 .06 .52 .06 M .43 1.25 C .52 .94 .82 .74 1.26 .70 M 1.33 1.29 C 1.33 .57 .94 .06 .23 .06",
    (0x10FBB, ""): "G M .01 1.17 C .39 1.07 .94 1.05 1.40 1.19 C 1.22 .57 .76 -.11 .12 -.38",
    (0x10FBB, ".fina"): "G J .89 .06 .89 .06 M -.14 .86 C .21 .76 .76 .74 1.26 .88 C 1.04 .27 .67 -.33 -.03 -.60",
    (0x10FC1, ""): "G M .03 1.16 C .48 1.28 .89 1.10 .89 .75 C .89 .32 .45 -.03 .04 -.26",
    (0x10FC1, ".fina"): "G J .71 .06 .71 .06 M .50 1.20 C .85 1.06 .91 .63 .76 .28 C .67 .06 .48 -.10 .25 -.26",
}
bare, LETTERS = globals()["bare"], globals()["LETTERS"]        # made by alphabet()


def own_form(u, end, text):
    t = {}; alphabet(t, {u: text}, bold=0.72, high=0.85, depth=0.35); n = f"uni{u:04X}{end}"; old = bare; LETTERS[n] = t["LETTERS"][n]
    globals()["bare"] = lambda name, P: t["bare"](n, P) if name == n and "bare" in t else t["LETTERS"][n][1](P)[0] if name == n else old(name, P)
    if "J " not in text:
        LETTERS[n] = (u, lambda P: (lambda s: (s, dict(alphabet.__globals__["places"](n, P, s), xl=None, xr=None)))(t["LETTERS"][n][1](P)[0]))


for (_u, _e), _t in OWN.items():
    own_form(_u, _e, _t)
QA = dict(
    code="Chrs", ocr=None, letters=[c for c in _l if c not in ""], words=_words, ref="𐾴",
    trusted=["npm/noto-sans-chorasmian"], pointed=_words, room=(-800, 1430))
ACCEPTED = {"a sharp corner in bold, drawn like the corners of Arbux Sans's Z, N and M": "𐾴", "where two strokes meet": "𐾱𐾻𐾿"}      # looked at zoomed in (qa_zoom.py)
