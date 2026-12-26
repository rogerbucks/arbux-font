"""Arbux Tagbanwa: original drawings for the Tagbanwa languages of Palawan. A preview until native readers approve it.

Deep curves and wavy lines. Drawn with tools/alphabet.py. What every character must look like: docs/scripts/tagbanwa.txt.
"""
from alphabet import alphabet, table

FORMS, NOTES = table("""
1760 / G M .02 .51 C .17 .60 .28 .62 .35 .58 C .44 .52 .26 .31 .27 .15 C .28 .03 .46 .03 .59 .14 C .79 .31 .92 .95 1.15 .95 C 1.19 .95 1.21 .92 1.21 .85 M .28 .14 C .12 .07 .11 -.07 .28 -.09 / a deep curve like Latin u with a hook at its left top and its right top, and a small tail below its left side
1761 / G M .03 .65 C .20 .74 .29 .77 .37 .72 C .44 .65 .26 .38 .26 .19 C .27 .03 .48 .03 .60 .14 C .82 .33 .95 .85 1.30 .83 M .87 .97 C .95 1.04 1.04 1.07 1.17 1.08 / a deep curve like Latin u with a hook at each top, and a short stroke above its right side
1762 / G M .00 1.02 S .30 .89 .07 .70 .31 .52 .07 .32 .29 .15 .09 -.05 / a wavy line that runs down
1763 / G M .04 .94 C .25 .61 .52 .34 .88 .22 M .74 .94 C .43 .74 .17 .38 .06 .06 / two crossing curves
1764 / G M .02 .85 C .33 1.07 .77 1.07 1.06 .85 M .58 1.01 S .47 .79 .66 .63 .47 .44 .65 .27 .52 .14 .55 .03 / an arched roof with a wavy line hanging down from its middle
1765 / G M .04 .76 L .36 .46 L .04 .16 M .36 .46 L .65 .46 C .89 .46 .93 .63 1.11 .63 C 1.29 .63 1.31 .43 1.15 .23 / a fork open to the left, and a stroke that hooks down at the right
1766 / G W 0.65 M .23 1.08 S .07 .94 .31 .76 .05 .59 .33 .44 .05 .26 .29 .14 .10 .00 M .29 .46 C .65 .56 .99 .60 1.15 .60 C 1.40 .59 1.41 .27 1.03 .26 / a wavy line that runs down, and from its middle a stroke that hooks back at the right
1767 / G M .03 .60 C .19 .69 .32 .70 .39 .66 C .43 .58 .28 .38 .28 .21 C .29 .02 .47 .03 .59 .14 C .81 .34 .88 .72 1.19 .72 M .39 .63 C .53 .87 .77 1.05 1.05 1.09 / a deep curve like Latin u with a hook at each top, and a longer curve above its right side
1768 / G M .03 .78 C .31 1.01 .78 1.01 1.06 .78 M .55 .94 L .55 .06 / an arched roof on a stem
1769 / G M .02 .67 C .18 .76 .28 .78 .35 .74 C .42 .67 .25 .38 .26 .21 C .27 .02 .47 .05 .58 .15 C .80 .38 .91 .93 1.29 .93 M .81 .55 L 1.13 .26 / a deep curve like Latin u with a hook at each top, and a stroke down from its right side
176A / G O .59 .47 .53 .41 / a wide ring
176B / G M .03 .71 C .20 .80 .29 .82 .36 .77 C .44 .68 .24 .37 .24 .19 C .26 .02 .48 .05 .60 .15 C .79 .37 .92 .87 1.30 .87 M .36 .67 C .52 .70 .70 .68 .84 .59 / a deep curve like Latin u with a hook at each top and a bar across the middle
176C / G M .03 .71 C .20 .80 .29 .82 .37 .77 C .45 .68 .24 .37 .24 .19 C .26 .02 .48 .05 .60 .15 C .82 .42 .86 .93 1.15 .93 C 1.39 .93 1.40 .54 1.05 .54 / a deep curve like Latin u with a hook at its left top, its right side curling round at the top
176E / G W .85 M -1.58 .68 C -1.42 .76 -1.32 .78 -1.25 .74 C -1.17 .65 -1.37 .37 -1.37 .19 C -1.35 .02 -1.13 .05 -1.02 .15 C -.81 .37 -.68 .89 -.28 .89 M -.79 .60 L -.70 .60 L -.70 .42 L -.55 .42 L -.55 .27 L -.42 .27 L -.42 .12 L -.32 .12 / a deep curve like Latin u with a hook at each top, and a line of small steps down from its right side
176F / G M -.56 .77 C -.65 1.00 -1.01 1.00 -1.23 .77 C -1.45 .55 -1.61 .29 -1.54 .15 C -1.45 -.04 -1.01 .29 -.81 .29 C -.61 .29 -.54 .17 -.58 .06 / a big curve open at the right, with a second curve from its foot that turns down at the right
1770 / G M -1.58 .71 C -1.41 .80 -1.31 .82 -1.24 .77 C -1.16 .68 -1.37 .37 -1.37 .19 C -1.35 .02 -1.13 .05 -1.01 .15 C -.80 .42 -.75 .86 -.54 .86 C -.33 .84 -.77 .49 -.65 .37 C -.54 .28 -.35 .53 -.28 .42 C -.22 .31 -.49 .29 -.42 .17 C -.35 .10 -.20 .22 -.17 .06 / a deep curve like Latin u with a hook at its left top, its right side going on as a wavy line that runs down
""")
MARKS_ = {
    0x1772: ("top", "M .02 .26 C .2 .28 .2 .06 .02 .06", "a vowel sign: a small hook above"),
    0x1773: ("bot", "M .02 -.04 C .2 -.02 .2 -.24 .02 -.24", "a vowel sign: a small hook below"),
}
ABOUT = "Tagbanwa letters stand on the line and are as tall as capitals. A small hook above or below changes the vowel."
alphabet(globals(), FORMS, words=NOTES, bold=0.85, high=0.92, depth=0.35, marks=MARKS_)
_l = [chr(u) for u in FORMS]
_words = " ".join("".join(_l[(i * a + b) % len(_l)] for a, b in ((1, 0), (7, 3), (5, 1), (3, 2))[:2 + i % 3]) for i in range(len(_l)))
_m = [chr(u) for u in MARKS_]; _words += " " + " ".join(l + m for l in _l[:16] if l != "᜕" for m in _m)
QA = dict(
    code="Tagb", ocr=None, letters=[c for c in _l if c not in "ꥒᨙᨚ᜕᜴"], words=_words, ref="ᝪ", marks=_m, joined=False,
    trusted=["npm/noto-sans-tagbanwa", "noto/NotoSansTagbanwa-Regular.ttf"], pointed=_words)
ACCEPTED = {"a sharp corner in bold, drawn like the corners of Arbux Sans's Z, N and M": "ᝢ", "where two strokes meet": "ᝠᝤᝧᝩᝫᝦ"}      # looked at zoomed in (qa_zoom.py)
