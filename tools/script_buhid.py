"""Arbux Buhid: original drawings for the Buhid Mangyan language of Mindoro. A preview until native readers approve it.

Leaning letters with square corners. Drawn with tools/alphabet.py. What every character must look like: docs/scripts/buhid.txt.
"""
from alphabet import alphabet, table

FORMS, NOTES = table("""
1740 / G M .00 .93 L .46 .93 L .25 .06 L .77 .06 L 1.31 1.28 / a flag and a slanting stem, a flat foot, and a long arm that rises high to the right
1741 / G W .85 M .00 .93 L .46 .93 L .25 .06 L .77 .06 L 1.32 1.28 M .13 -.28 L .77 -.28 / a flag and a slanting stem, a flat foot and a long arm that rises high to the right, with a bar below
1742 / G M .00 .93 L .49 .93 L .39 .50 L .85 .50 L .70 .06 / a line that steps down to the right
1743 / G M .23 .93 L .88 .93 M .02 .06 L .68 .06 / two level bars
1744 / G M .21 .99 L .09 .52 L .59 .52 L .48 .06 / a stem that steps to the right halfway down
1745 / G M .24 .93 L .82 .93 L .60 .06 L .02 .06 M .73 .51 L 1.29 .51 / a square C facing left with a bar out from its right side
1746 / G W .85 M .30 .93 L .09 .06 L .45 .06 L .65 .53 L 1.01 .53 L .91 .06 L 1.33 .06 L 1.67 .93 / like a square leaning Latin w
1747 / G M .63 1.28 L .34 .06 L .87 .06 L 1.41 1.28 M .01 .72 L .48 .72 / two tall slanting stems on a flat foot, with a bar out to the left of the first
1748 / G M .01 1.23 L .76 1.23 M .40 1.23 L .12 .06 / like a tall leaning Latin T
1749 / G M -.00 .93 L .46 .93 L .25 .06 L .75 .06 L 1.07 .93 L 1.49 .93 / a square cup with a bar out from each side at the top
174A / G M .23 .93 L .82 .93 L .60 .06 L .02 .06 / a square C facing left
174B / G M .31 .99 L .08 .06 L .76 .06 L 1.19 1.28 M .28 .93 L 1.07 .93 / a leaning box whose right side rises high
174C / G W .85 M .00 .93 L .38 .93 L .17 .06 L .60 .06 L .86 .93 L 1.28 .93 L 1.07 .06 / a flag, a square cup and a square arch side by side
174D / G M .02 .62 L .89 .62 / one level bar
174E / G W .85 M .25 .71 L .08 .06 L 1.04 .06 L 1.40 .99 L .86 .99 L .39 -.32 / a square cup whose right side turns back over the top and runs down through it below the line
174F / G W .85 M .30 .96 L .08 .06 L .97 .06 L 1.23 .71 L .72 .71 L .61 .35 / a square spiral that starts at the upper left and curls in
1750 / G M .00 1.25 L .49 1.25 L .34 .81 L .79 .81 L .64 .38 L 1.08 .38 L .94 -.06 / a line that steps down to the right three times
1751 / G M .30 .93 L .09 .06 L .74 .06 / like a leaning Latin L
""")
MARKS_ = {
    0x1752: ("top", "M -.24 .08 L .24 .08", "a vowel sign: a bar above"),
    0x1753: ("bot", "M -.24 -.08 L .24 -.08", "a vowel sign: a bar below"),
}
ABOUT = "Buhid letters are leaning, square-cornered strokes on small-capital height, and some arms rise higher. A bar above or below changes the vowel."
alphabet(globals(), FORMS, words=NOTES, bold=0.85, high=0.86, depth=0.35, marks=MARKS_, arms=(0x1742, 0x1744, 0x1750))
_l = [chr(u) for u in FORMS]
_words = " ".join("".join(_l[(i * a + b) % len(_l)] for a, b in ((1, 0), (7, 3), (5, 1), (3, 2))[:2 + i % 3]) for i in range(len(_l)))
_m = [chr(u) for u in MARKS_]; _words += " " + " ".join(l + m for l in _l[:18] if l != "᜕" for m in _m)
QA = dict(
    code="Buhd", ocr=None, letters=[c for c in _l if c not in "ꥒᨙᨚ᜕᜴"], words=_words, ref="ᝑ", marks=_m, joined=False,
    trusted=["npm/noto-sans-buhid", "noto/NotoSansBuhid-Regular.ttf"], pointed=_words)
ACCEPTED = {"a sharp corner in bold, drawn like the corners of Arbux Sans's Z, N and M": "ᝀᝁᝂᝄᝅᝆᝇᝉᝊᝌᝎᝏᝐᝑ", "where two strokes meet": "ᝋ"}      # looked at zoomed in (qa_zoom.py)
