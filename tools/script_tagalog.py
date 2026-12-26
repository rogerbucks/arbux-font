"""Arbux Tagalog: original drawings for the old Tagalog script (Baybayin) of the Philippines. A preview until native readers approve it.

Waves and deep curves. Drawn with tools/alphabet.py. What every character must look like: docs/scripts/tagalog.txt.
"""
from alphabet import alphabet, table

FORMS, NOTES = table("""
1700 / G W .85 M .02 1.23 C .26 1.18 .35 1.06 .33 .82 C .30 .57 .23 .38 .23 .24 C .23 .11 .28 .06 .41 .06 C .76 .06 .92 1.00 1.28 1.00 C 1.39 1.00 1.46 .95 1.49 .86 M .00 .91 L .60 .91 M .00 .65 L .28 .65 / a deep curve like Latin u whose right side bends over, its left side crossed by a long bar and joined by a short bar
1701 / G W 0.65 M .04 .89 S .33 .75 .69 .82 1.17 .91 1.53 .77 M .04 .24 C .36 .11 .55 .24 .61 .59 L .77 .28 L .93 .59 C 1.01 .22 1.19 .11 1.46 .24 / a wave over a shape with two points
1702 / G M .14 .93 C .36 1.02 .64 1.00 .64 .77 C .64 .63 .52 .56 .36 .56 L .24 .56 M .36 .56 C .58 .56 .68 .46 .68 .31 C .68 .13 .54 .06 .31 .06 C .20 .06 .11 .08 .02 .11 / like the digit 3
1703 / G M .04 .81 S .30 .68 .74 .81 1.14 .95 1.45 .87 M .04 .21 S .30 .08 .74 .21 1.14 .34 1.45 .27 M .74 .81 L .74 .21 / two waves, one above the other, joined by an upright
1704 / G W .85 M .12 .93 C .34 1.02 .64 1.00 .64 .77 C .64 .63 .50 .56 .37 .56 L .26 .56 M .37 .56 C .58 .56 .67 .46 .67 .31 C .67 .13 .52 .06 .31 .06 C .20 .06 .11 .08 .02 .11 M .63 .82 C .68 .90 .74 .94 .80 .94 C .93 .94 1.00 .82 1.00 .57 L 1.01 .31 C 1.02 .13 1.09 .06 1.26 .06 / like the digit 3 joined at the top to a stroke that comes down and turns right
1705 / G W .85 M .20 1.02 C .06 .95 .03 .84 .07 .75 C .15 .63 .36 .80 .49 .79 C .67 .75 .74 .62 .73 .47 C .72 .29 .60 .16 .44 .16 C .27 .18 .07 .24 .07 .06 M .73 .47 C 1.00 .45 1.00 .68 1.22 .68 C 1.36 .68 1.43 .57 1.42 .46 C 1.40 .29 1.31 .18 1.15 .16 / a round stroke with a hook at each end, joined in the middle to a hook at the right
1706 / G M .19 .06 C .22 .53 .56 .97 1.09 .98 C 1.23 .98 1.33 .96 1.42 .94 M .11 .71 C .05 .60 .13 .51 .35 .53 / a stroke that rises and bends over to the right, with a small hook at its left
1707 / G M .03 .89 S .32 .75 .72 .82 1.21 .91 1.54 .77 M .28 .79 C .15 .71 .11 .59 .11 .46 C .11 .25 .23 .18 .42 .19 C .81 .21 1.08 .45 1.54 .20 / a wave on top, and from its left a deep curve that ends in a second wave below
1708 / G W .75 M .09 .06 C -.02 .53 .19 .98 .58 .98 C .97 .98 1.19 .53 1.08 .06 M .58 .98 S .69 .79 .49 .61 .71 .44 .49 .27 .66 .15 .49 .01 / a tall arch with a wavy line hanging down inside
1709 / G M .01 .67 L .23 .67 C .35 .67 .33 .61 .31 .52 C .26 .31 .25 .06 .44 .06 C .82 .06 1.05 .99 1.42 .99 C 1.53 .99 1.59 .94 1.61 .85 M 1.08 .68 L 1.28 .36 / a deep curve like Latin u with a bar at its left top, its right side bending over, and a short stroke down from the right side
170A / G M .60 .22 C .54 .11 .44 .06 .32 .06 C .14 .06 .06 .20 .06 .40 C .06 .71 .30 .99 .66 .99 C .99 .99 1.14 .73 1.14 .47 C 1.14 .24 1.01 .06 .82 .06 C .73 .06 .66 .11 .60 .22 Z / a round ring with a point that goes in at the foot
170B / G M .00 .78 L .22 .78 C .35 .78 .33 .71 .31 .62 C .27 .41 .24 .06 .44 .06 C .82 .06 1.01 .99 1.35 .99 C 1.45 .99 1.51 .94 1.54 .86 M .31 .59 C .52 .65 .75 .62 .91 .50 / a deep curve like Latin u with a bar at its left top, its right side bending over, and an arched bar across the middle
170C / G M .00 .67 L .21 .67 C .34 .67 .32 .61 .30 .52 C .26 .32 .23 .06 .43 .06 C .82 .06 1.00 .99 1.33 .99 C 1.48 .99 1.56 .91 1.56 .82 C 1.56 .68 1.44 .63 1.23 .67 e 0+1 / a deep curve like Latin u with a bar at its left top, its right side curling round at the top
170E / G W .85 M .04 .89 C .25 .74 .52 .77 .74 .87 C .92 .96 1.19 1.01 1.39 .92 M .74 .87 S .64 .66 .86 .50 .64 .35 .85 .22 .64 .06 / a wave on top with a wavy line hanging down from its middle
170F / G M -.00 .68 L .22 .68 C .34 .68 .33 .61 .31 .52 C .26 .32 .25 .06 .44 .06 C .82 .06 1.03 .47 1.03 .73 C 1.03 .96 .88 1.05 .75 1.05 C .63 1.05 .53 1.02 .47 .94 / a deep round curve with a bar at its left top, its right side curling in over the top
1710 / G M .00 .94 L .31 .94 L .31 .06 C .58 .52 .74 .94 1.07 .94 C 1.24 .94 1.33 .87 1.33 .75 C 1.33 .61 1.22 .54 1.07 .54 L .93 .54 M 1.07 .54 C 1.24 .54 1.35 .45 1.35 .32 C 1.35 .14 1.11 .06 .82 .06 / a flag and a stem, joined from the foot to a shape like the digit 3
1711 / G M .03 .60 S .34 .46 .78 .52 1.18 .61 1.52 .46 / a level wave
170D / G M .04 .89 S .33 .75 .71 .82 1.18 .90 1.52 .76 M .28 .79 C .16 .70 .12 .58 .12 .45 C .12 .25 .23 .18 .42 .19 C .80 .20 1.06 .44 1.52 .20 M .82 .52 L .95 .05 / a wave on top, and from its left a deep curve that ends in a second wave below, crossed by a short stroke
171F / G W .65 M .06 .35 C .10 .21 .28 .18 .34 .35 L .53 .92 C .57 1.09 .89 1.15 .89 .95 C .89 .82 .82 .75 .71 .75 C .91 .74 .91 .46 .68 .44 C .89 .43 .89 .06 .59 .06 C .52 .06 .46 .08 .41 .11 / a stem that hooks up at its left foot and carries a narrow digit 3 at its right
1715 / G M .37 -.16 C .89 -.16 1.07 -.02 1.07 .23 L 1.07 .68 / a sign that takes the vowel away: a stroke from below the line that turns up at the right
1735 / G M .05 -.06 L .38 1.12 / the single punctuation mark: a tall leaning stroke
1736 / G M .06 -.06 L .38 1.12 M .34 -.06 L .67 1.12 / the double punctuation mark: two tall leaning strokes
""")
MARKS_ = {
    0x1712: ("top", "D 0 .08 1.2-3", "a vowel sign: a dot above"),
    0x1713: ("bot", "D 0 -.08 1.2-3", "a vowel sign: a dot below"),
    0x1714: ("bot", "M -.12 -.14 L .12 -.14 M 0 -.02 L 0 -.26", "the sign that takes the vowel away: a small cross below"),
}
ABOUT = "Baybayin letters stand on the line and are as tall as capitals. A dot above or below changes the vowel, and a cross below takes it away."
alphabet(globals(), FORMS, words=NOTES, bold=0.85, high=0.92, depth=0.35, marks=MARKS_, arms=(0x171F, 0x1710))
_l = [chr(u) for u in FORMS]
_words = " ".join("".join(_l[(i * a + b) % len(_l)] for a, b in ((1, 0), (7, 3), (5, 1), (3, 2))[:2 + i % 3]) for i in range(len(_l)))
_m = [chr(u) for u in MARKS_]; _words += " " + " ".join(l + m for l in _l[:20] if l != "᜕" for m in _m)
QA = dict(
    code="Tglg", ocr=None, letters=[c for c in _l if c not in "ꥒᨙᨚ᜕᜴"], words=_words, ref="ᜂ", marks=_m, joined=False,
    trusted=["npm/noto-sans-tagalog", "noto/NotoSansTagalog-Regular.ttf"], pointed=_words)
ACCEPTED = {"a sharp corner in bold, drawn like the corners of Arbux Sans's Z, N and M": "ᜈᜎᜐᜍ", "where two strokes meet": "ᜄᜆᜇᜋ"}      # looked at zoomed in (qa_zoom.py)
