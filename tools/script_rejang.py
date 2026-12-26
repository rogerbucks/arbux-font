"""Arbux Rejang: original drawings for the Rejang language of Sumatra. A preview until native readers approve it.

Leaning strokes and zigzags. Drawn with tools/alphabet.py. What every character must look like: docs/scripts/rejang.txt.
"""
from alphabet import alphabet, table

FORMS, NOTES = table("""
A930 / G M .05 .06 L .43 .94 L .58 .56 M .32 .56 L .45 .24 / a leaning stem with a tick down from its top and a second tick from its middle
A931 / G M .06 .06 L .43 .94 L .58 .56 / a leaning stem with a tick down from its top
A932 / G M .06 .06 L .42 .94 L .77 .06 L 1.14 .94 M .39 .06 L .79 .94 / a zigzag like Latin N crossed by another leaning stroke
A933 / G M .05 .06 L .42 .94 L .57 .55 L .43 .24 L .29 .62 / a leaning stem with a diamond at its top right
A934 / G M .05 .06 L .42 .94 L .58 .56 e 0+2 M .30 .64 L .42 .29 L .48 .46 L .58 .21 / a leaning stem with a tick down from its top and a small zigzag from its middle
A935 / G M .05 .06 L .42 .94 L .50 .06 L .93 .94 L 1.01 .06 / like a leaning Latin M
A936 / G W .8 M .06 .43 L .20 .06 L .57 .94 / a tick mark
A937 / G M .06 .06 L .44 .94 / one leaning stroke
A938 / G W .8 M .19 .94 L .51 .16 L .66 .55 M .05 .43 L .19 .06 L .57 .94 / two crossing strokes, each with a tick up at its foot
A939 / G M .05 .06 L .42 .94 L .58 .56 M .30 .64 L .45 .32 L .32 .06 L .18 .36 / a leaning stem with a tick down from its top and a small diamond at its foot
A93A / G M .05 .06 L .43 .94 L .56 .59 L .43 .24 L .29 .62 M .56 .59 L .70 .94 L .85 .56 / a leaning stem and a diamond joined to a second point with a tick down
A93B / G M .05 .06 L .43 .94 L .58 .54 L .72 .94 L .86 .54 L 1.03 .94 / a leaning stem that goes on as a high zigzag
A93C / G M .06 .06 L .43 .94 L .56 .63 M .35 .06 L .72 .94 L .87 .55 / two leaning stems side by side, each with a tick down from its top
A93D / G M .06 .06 L .42 .94 L .57 .56 M .23 .47 L .39 .06 L .77 .94 / two leaning stems, the first with a tick down from its top, joined at the foot by a slanting stroke
A93E / G M .05 .06 L .42 .94 L .61 .06 L .97 .94 / like a leaning Latin N
A93F / G M .06 .94 L .13 .06 L .31 .52 L .38 .06 L .74 .94 / like a leaning Latin W with a short middle
A940 / G M .05 .06 L .43 .94 L .59 .61 M .35 .06 L .75 .94 / two leaning stems, the first with a tick down that meets the second
A941 / G M .06 .43 L .20 .06 L .53 .94 L .68 .55 / a tick mark with another tick down from its top
A942 / G M .06 .06 L .44 .94 M .24 .47 L .41 .06 L .79 .94 / two leaning stems joined by a slanting stroke from the middle of the first to the foot of the second
A943 / G M .05 .06 L .44 .94 L .83 .06 M .27 .06 L .44 .46 L .62 .06 / a small roof inside a big roof
A944 / G M .05 .06 L .42 .94 L .50 .06 L .97 .94 M .68 .94 L .77 .06 L 1.24 .94 / like a leaning Latin N crossed by a tall V
A945 / G M .05 .06 L .43 .94 L .58 .56 M .24 .47 L .40 .06 L .72 .94 L .87 .56 L 1.03 .94 / two leaning stems joined at the foot, the second going on as a high zigzag
A946 / G M .05 .06 L .43 .94 L .58 .53 L .74 .94 M .29 .62 L .45 .25 / a leaning stem that goes on as a high zigzag, with a tick from its middle
A952 / G D .10 .55 D .10 .10 / the sign for a final h: two dots after the letter, one above the other
A95F / G W .35 O .42 .49 .19 .19 M .46 .72 S .48 .83 .61 .87 M .61 .63 S .72 .71 .83 .63 M .65 .49 S .79 .48 .79 .32 M .58 .32 S .66 .21 .57 .10 M .40 .26 S .36 .12 .24 .11 M .23 .36 S .13 .28 .03 .35 M .19 .52 S .06 .53 .06 .67 M .26 .67 S .18 .78 .28 .88 / the section mark: a small ring with eight curved rays, like a sun
""")
MARKS_ = {
    0xA947: ("left", "D -.06 .1", "a vowel sign: a dot at the upper left"),
    0xA948: ("bot", "D -.12 -.1", "a vowel sign: a dot below, at the left"),
    0xA949: ("left", "M -.08 .27 L -.08 .07", "a vowel sign: a short upright at the upper left"),
    0xA94A: ("top", "M -.16 .03 L 0 .25 L .16 .03", "a vowel sign: a roof above"),
    0xA94B: ("left", "M -.08 .27 L -.08 .07 D .03 -.78", "a vowel sign: a short upright at the upper left and a dot below"),
    0xA94C: ("bot", "M -.1 -.03 v .1 -.2", "a vowel sign: a hook below that turns right"),
    0xA94D: ("bot", "M -.14 -.03 L -.14 -.2 M .08 -.03 L .08 -.2", "a vowel sign: two short uprights below"),
    0xA94E: ("bot", "M .0 -.03 L .0 -.2 M .22 -.03 L .22 -.2", "a vowel sign: two short uprights below, at the right"),
    0xA94F: ("left", "M -.2 .06 L -.1 .28", "the sign for a final ng: a short leaning stroke at the upper left"),
    0xA950: ("left", "W 0.9 M -.39 .06 L -.29 .28 M -.2 .06 L -.1 .28", "the sign for a final n: two short leaning strokes at the upper left"),
    0xA951: ("top", "M -.16 .25 L 0 .03 L .16 .25", "the sign for a final r: a small V above"),
    0xA953: ("top", "O 0 .15 .12 .12", "the sign that takes the vowel away: a ring above"),
}
ABOUT = "Rejang letters are made of leaning straight strokes and are as tall as capitals. Vowel signs sit above, below, or at the upper left, where the lean leaves room."
alphabet(globals(), FORMS, words=NOTES, bold=0.85, depth=0.35, marks=MARKS_, pairs=lambda a, b: False)
_l = [chr(u) for u in FORMS]
_words = " ".join("".join(_l[(i * a + b) % len(_l)] for a, b in ((1, 0), (7, 3), (5, 1), (3, 2))[:2 + i % 3]) for i in range(len(_l)))
_m = [chr(u) for u in MARKS_]; _words += " " + " ".join(_l[i] + _m[(i + j) % 12] for i in range(23) for j in range(12))
QA = dict(
    code="Rjng", ocr=None, letters=[c for c in _l if c not in "ꥒᨙᨚ᜕᜴ߺᮂᮡᮦᮧ᮪ᤣᤤᤥᤦᤩᤫᤰᤱᤳᤴᤵᤶᤷᤸꯣꯤꯦꯧ꯬ꫫꫮꫯꫵᰤᰥᰦᰧᰨᰩᰪᰫᰴᰵꨯꨰꨳꨴꩍᯧᯪᯫᯬᯮ᯲᯳ꠣꠤꠧꢀꢁꢴꢵꢷꢸꢹꢺꢻꢼꢽꢾꢿꣀꣁꣂꣃ"], words=_words, ref="ꤷ", marks=_m, joined=False,
    trusted=["npm/noto-sans-rejang", "noto/NotoSansRejang-Regular.ttf"], pointed=_words)
ACCEPTED = {"where two strokes meet": "꥟"}      # looked at zoomed in (qa_zoom.py)
