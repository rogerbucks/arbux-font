"""Arbux Hanunoo: original drawings for the Hanunoo Mangyan language of Mindoro. A preview until native readers approve it.

Leaning strokes, as they are cut into bamboo. Drawn with tools/alphabet.py. What every character must look like: docs/scripts/hanunoo.txt.
"""
from alphabet import alphabet, table

FORMS, NOTES = table("""
1720 / G M .03 .65 C .21 .74 .33 .80 .39 .81 C .45 .81 .43 .73 .39 .54 L .27 .05 C .58 .23 1.01 .65 1.32 .94 / a slanting stem with a bar rising to it from the left, and a long stroke from its foot to the upper right
1721 / G M .02 .77 C .20 .88 .34 .94 .40 .94 C .45 .93 .44 .84 .40 .68 L .25 .05 C .58 .25 1.01 .68 1.30 .94 M .82 .18 C .96 .27 1.08 .36 1.19 .47 / a slanting stem with a bar rising to it from the left, a long stroke from its foot to the upper right, and a short stroke below that one
1722 / G M .02 .94 C .24 .89 .42 .90 .62 .94 L .05 .50 L .62 .50 L .08 .06 / like the digit 3 made of straight strokes
1723 / G M .14 1.00 C .17 .74 .37 .55 .55 .55 C .71 .55 .76 .64 .76 .75 C .76 .88 .68 .95 .56 .95 C .33 .95 .28 .65 .07 .06 / a slanting stem whose top makes a loop to the right
1724 / G M .29 .94 L .08 .06 L .94 .94 L .73 .06 / like a leaning Cyrillic И
1725 / G M .29 .94 L .09 .06 C .40 .23 .85 .68 1.11 .94 M .66 .48 L .97 .13 / like a leaning Latin K whose arm starts at the foot
1726 / G M .29 .94 L .07 .06 L .80 .94 L .76 .06 L 1.39 .94 / like a leaning Latin W
1727 / G M .03 .47 C .21 .56 .34 .63 .41 .63 C .47 .62 .44 .52 .40 .36 L .31 .06 C .61 .23 1.06 .68 1.32 .94 M .52 1.05 L .46 .79 e 0+1 / a short slanting stem with a dash above, a bar rising to it from the left, and a long stroke from its foot to the upper right
1728 / G M .02 .95 C .20 .89 .43 .91 .61 .95 L .28 .06 M .53 .87 C .70 .71 .87 .66 1.04 .66 C 1.20 .66 1.26 .73 1.26 .80 C 1.26 .89 1.19 .94 1.11 .92 C .96 .89 .91 .56 .73 .06 / a flat top and two slanting stems, the second making a loop at its top
1729 / G M .03 .69 C .21 .78 .33 .83 .39 .83 C .46 .82 .44 .71 .39 .55 L .26 .05 C .56 .23 1.00 .65 1.29 .94 M .83 .46 L 1.15 .13 / a slanting stem with a bar rising to it from the left, a long stroke to the upper right, and a short stroke down from its middle
172A / G M .01 .94 C .22 .89 .44 .90 .64 .94 L .21 .06 / like the digit 7 with a sagging top
172B / G M .02 .73 C .21 .83 .34 .88 .41 .88 C .47 .86 .44 .76 .40 .61 L .26 .06 C .57 .25 1.01 .63 1.28 .93 M .40 .75 L 1.13 .13 / a slanting stem with a bar rising to it from the left, a long stroke to the upper right, and a stroke that crosses it to the lower right
172C / G M .01 .73 C .19 .84 .34 .92 .42 .93 C .49 .91 .47 .81 .44 .66 L .28 .06 L 1.11 .93 L .91 .06 / a bar rising to a shape like a leaning Cyrillic И
172D / G M .01 .52 L .76 .52 / one level bar
172E / G M .30 .93 L .08 .06 L .94 .93 L .73 .06 L 1.05 .18 C 1.19 .22 1.17 .08 .97 -.22 / like a leaning Cyrillic И whose foot goes on into a hook below the line
172F / G M .01 .73 C .18 .84 .35 .92 .43 .93 C .50 .91 .46 .79 .43 .64 L .29 .06 C .63 .27 .95 .76 1.02 .97 C 1.01 .72 1.11 .60 1.23 .61 C 1.35 .63 1.44 .70 1.50 .81 / a slanting stem with a bar rising to it from the left, a long stroke to the upper right, and a cup at its top
1730 / G M .02 .77 C .25 .87 .38 .93 .46 .93 C .52 .91 .49 .76 .44 .61 L .14 .07 C .49 .29 .94 .63 1.14 .93 C 1.08 .63 .96 .32 .84 .07 L 1.32 .26 C 1.25 .12 1.22 -.04 1.22 -.22 / a bar rising to a slanting stem, a stroke to a second stem, and from its foot a stroke that turns down below the line
1731 / G M .30 .93 L .09 .06 C .44 .25 .89 .63 1.14 .93 / a slanting stem and a long curve from its foot to the upper right
1734 / G M .28 -.08 C 1.04 -.07 1.61 .34 1.78 1.16 / the sign that takes the vowel away: a long curve from below the line up to the right
1735 / G M .07 -.08 L .35 1.16 / the single punctuation mark: a tall leaning stroke
1736 / G M .07 -.08 L .35 1.16 M .33 -.08 L .61 1.16 / the double punctuation mark: two tall leaning strokes
""")
MARKS_ = {
    0x1732: ("top", "M -.2 .08 L .2 .08", "a vowel sign: a bar above"),
    0x1733: ("bot", "M -.2 -.08 L .2 -.08", "a vowel sign: a bar below"),
}
ABOUT = "Hanunoo letters are leaning strokes cut into bamboo, as tall as capitals. A bar above or below changes the vowel."
alphabet(globals(), FORMS, words=NOTES, bold=0.85, high=0.95, depth=0.35, marks=MARKS_)
_l = [chr(u) for u in FORMS]
_words = " ".join("".join(_l[(i * a + b) % len(_l)] for a, b in ((1, 0), (7, 3), (5, 1), (3, 2))[:2 + i % 3]) for i in range(len(_l)))
_m = [chr(u) for u in MARKS_]; _words += " " + " ".join(l + m for l in _l[:18] if l != "᜕" for m in _m)
QA = dict(
    code="Hano", ocr=None, letters=[c for c in _l if c not in "ꥒᨙᨚ᜕᜴"], words=_words, ref="ᜤ", marks=_m, joined=False,
    trusted=["npm/noto-sans-hanunoo", "noto/NotoSansHanunoo-Regular.ttf"], pointed=_words)
ACCEPTED = {"a sharp corner in bold, drawn like the corners of Arbux Sans's Z, N and M": "ᜢᜫ"}      # looked at zoomed in (qa_zoom.py)
