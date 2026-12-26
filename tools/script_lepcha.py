"""Arbux Lepcha: original drawings for the Lepcha (Rong) language of Sikkim. A preview until native readers approve it.

Curved strokes and bent bars. Drawn with tools/alphabet.py. What every character must look like: docs/scripts/lepcha.txt.
"""
from alphabet import alphabet, table

FORMS, NOTES = table("""
1C00 / G M .76 .92 C .55 .89 .37 .89 .21 .94 C .07 .62 .05 .50 .07 .39 C .11 .12 .36 .04 .76 .09 M .12 .53 C .36 .48 .62 .48 .85 .53 / like Latin E with bent bars and a round back
1C01 / G M .73 .92 C .55 .89 .36 .89 .20 .94 L .07 .41 C .27 .57 .50 .59 .59 .44 C .67 .30 .64 .12 .50 .02 / like the digit 5
1C02 / G M .27 .96 C .09 .71 .06 .53 .06 .39 C .06 .16 .21 .06 .41 .06 C .64 .06 .75 .18 .75 .34 C .75 .52 .59 .62 .59 .78 C .59 .96 .76 .98 .92 .83 / a deep bowl whose right side curls up and over like Latin S
1C03 / G M .44 .96 C .18 .83 .06 .62 .06 .43 C .06 .18 .20 .06 .36 .06 C .53 .06 .67 .18 .67 .50 C .67 .18 .82 .06 .96 .06 C 1.14 .06 1.27 .20 1.27 .43 C 1.27 .64 1.14 .83 .89 .96 / like the Greek letter omega
1C04 / G M .00 .53 L 1.47 .53 M .52 .96 C .27 .83 .14 .64 .14 .43 C .14 .18 .28 .06 .43 .06 C .60 .06 .74 .18 .74 .53 C .74 .18 .87 .06 1.03 .06 C 1.21 .06 1.33 .20 1.33 .43 C 1.33 .64 1.23 .83 .96 .96 / like the Greek letter omega, crossed by a long bar
1C05 / G M .00 .92 C .21 .87 .41 .87 .62 .94 C .23 .69 .20 .39 .44 .02 / a bent bar whose right end turns back into a curved stem
1C06 / G M .00 .50 L .28 .50 O .60 .50 .32 .44 / a tall ring with a short bar at its left
1C07 / G M .09 .89 C .20 .96 .39 .96 .46 .85 C .59 .67 .71 .44 .99 .09 C .69 .18 .36 .18 .07 .05 C .30 .32 .53 .55 .59 .75 C .64 .89 .78 .98 .99 .90 / a triangle with a bent foot, whose sides cross at the top and curl out
1C08 / G M .12 .02 C .04 .44 .02 .94 .43 .94 C .67 .94 .92 .73 .92 .50 C .92 .37 .82 .30 .67 .30 C .53 .30 .44 .39 .44 .52 C .44 .76 .75 .94 1.05 .92 / a tall arch that ends in a loop and a bar to the right
1C09 / G M .00 .93 C .27 .87 .60 .87 .87 .93 M .46 .88 L .07 .48 C .21 .36 .36 .20 .43 .02 M .39 .80 L .82 .37 / a bent bar with a pointed stroke at the left and a slanting leg at the right
1C0A / G M .52 .96 L .91 .57 C 1.05 .39 .85 .20 .71 .34 L .37 .69 L .07 .39 L .48 .02 / a slanting zigzag whose right end is a round loop back
1C0B / G M .09 .96 C .04 .62 .21 .39 .52 .39 C .78 .39 .94 .53 .94 .71 C .94 .87 .83 .94 .69 .94 C .44 .94 .30 .62 .39 .02 / like the Greek letter phi in handwriting
1C0C / G M .00 .93 C .27 .87 .60 .87 .87 .93 M .44 .87 L .44 .36 M .00 .28 C .27 .38 .60 .38 .87 .28 / like Latin I with bent bars, standing high
1C0D / G M .12 .02 C .02 .44 .05 .94 .52 .94 C .80 .94 .94 .76 .94 .57 C .94 .37 .83 .30 .71 .30 C .55 .30 .46 .41 .48 .62 / a tall arch that curls in like a snail
1C0E / G M .00 .93 C .27 .87 .60 .87 .87 .93 M .57 .88 C .80 .69 .82 .32 .57 .32 C .43 .32 .36 .41 .23 .41 C .07 .41 .04 .21 .11 .02 / a bent bar with a wave that falls from its right end to the left foot
1C0F / G M .00 .93 C .27 .87 .60 .87 .87 .93 M .23 .88 C .02 .66 .04 .34 .25 .34 C .39 .34 .44 .41 .59 .41 C .80 .41 .83 .21 .73 .02 / a bent bar with a wave that falls from its left end to the right foot
1C10 / G M .00 .93 C .27 .87 .60 .87 .87 .93 M .18 .89 C .05 .66 .07 .50 .14 .34 M .60 .88 C .82 .69 .82 .32 .59 .32 C .44 .32 .37 .41 .25 .39 C .05 .36 .04 .18 .09 .02 / a round loop hanging from a bent bar, with a foot at the left
1C11 / G W .8 M .75 .92 C .55 .89 .37 .89 .20 .94 C .05 .64 .05 .36 .11 .16 M .10 .52 C .36 .47 .62 .47 .85 .53 M .64 .49 C .82 .27 .78 .05 .57 .05 C .41 .05 .36 .21 .21 .20 C .09 .18 .05 .09 .07 -.02 / like Latin E with bent bars, whose foot is a loop with a tail
1C12 / G M .57 .07 C .27 .02 .06 .21 .06 .50 C .06 .73 .18 .85 .36 .94 L 1.05 .07 C 1.24 .18 1.33 .36 1.33 .55 C 1.33 .82 1.12 .96 .83 .94 C .76 .75 .83 .60 .99 .60 C 1.15 .60 1.24 .66 1.29 .69 / a large slanting letter N with round sides, whose top right makes a loop
1C13 / G M .43 .96 C .20 .82 .06 .62 .06 .43 C .06 .20 .20 .06 .43 .06 C .66 .06 .79 .20 .79 .43 C .79 .62 .66 .82 .43 .96 / a drop with its point at the top
1C14 / G M .46 .04 C .20 .16 .06 .34 .06 .59 C .06 .83 .18 .94 .34 .94 C .53 .94 .67 .83 .67 .50 C .67 .83 .82 .94 .96 .94 C 1.15 .94 1.26 .82 1.26 .59 C 1.26 .34 1.14 .16 .89 .04 / like the Greek letter omega turned upside down
1C15 / G M .00 .93 C .30 .87 .67 .87 .98 .93 M .67 .88 C .50 .71 .41 .53 .41 .36 C .41 .16 .52 .06 .67 .06 C .83 .06 .91 .16 .91 .27 C .91 .48 .73 .55 .50 .55 C .18 .55 .04 .37 .05 .02 / an arch whose right end is a loop, hanging from a bent bar by one stroke
1C16 / G M .00 .93 C .30 .87 .67 .87 .98 .93 M .30 .88 C .48 .71 .57 .53 .57 .36 C .57 .16 .46 .06 .30 .06 C .14 .06 .06 .16 .06 .27 C .06 .48 .25 .55 .48 .55 C .80 .55 .94 .37 .92 .02 / an arch whose left end is a loop, hanging from a bent bar by one stroke
1C17 / G M .01 .93 C .28 .87 .61 .87 .88 .93 M .28 .88 C .12 .75 .07 .57 .07 .41 C .07 .18 .21 .06 .44 .06 C .67 .06 .82 .18 .82 .41 C .82 .57 .76 .75 .60 .88 / a round bowl hanging from a bent bar
1C18 / G M .57 .92 C .23 .98 .06 .76 .06 .46 C .06 .20 .18 .06 .37 .06 C .55 .06 .65 .18 .65 .50 C .65 .28 .75 .22 .87 .22 C 1.15 .22 1.33 .39 1.33 .59 C 1.33 .71 1.26 .82 1.14 .82 C 1.01 .82 .94 .73 .94 .60 C .94 .39 1.15 .25 1.56 .23 / a wide letter: like Latin C joined to a cup and a high loop
1C19 / G M .00 .64 L .87 .64 M .28 .98 C .12 .71 .14 .27 .32 .02 M .71 .98 C .55 .71 .55 .27 .75 .02 / two curved stems crossed by a bar
1C1A / G M .60 .91 C .36 .96 .07 .92 .07 .71 C .07 .55 .27 .51 .59 .52 M .39 .52 C .20 .50 .07 .43 .07 .27 C .07 .07 .30 .02 .66 .11 / like the digit 3 turned round
1C1B / G M .75 .92 C .53 .87 .27 .87 .04 .94 C .46 .71 .59 .36 .43 .02 / a bent bar whose left end turns back into a curved stem
1C1C / G M .57 .07 C .27 .02 .06 .21 .06 .50 C .06 .73 .18 .85 .36 .94 L 1.05 .07 C 1.24 .18 1.33 .36 1.33 .55 C 1.33 .82 1.12 .96 .82 .91 / a large slanting letter N with round sides
1C1D / G M .00 .53 L 1.07 .53 M .02 .87 C .18 .98 .28 .89 .28 .75 L .28 .36 C .28 .16 .37 .06 .53 .06 C .69 .06 .80 .16 .80 .36 L .80 .75 C .80 .89 .91 .98 1.05 .87 / a deep cup with curled ends, crossed by a bar
1C1E / G M .04 .96 L .85 .02 M .85 .96 L .04 .02 / like Latin X
1C1F / G M .43 .96 C .20 .82 .06 .62 .06 .43 C .06 .20 .20 .06 .43 .06 C .66 .06 .79 .20 .79 .43 C .79 .62 .66 .82 .43 .96 M .06 .46 L .79 .46 / a drop with its point at the top, crossed by a bar
1C20 / G M .57 .92 C .23 .98 .06 .76 .06 .46 C .06 .20 .18 .06 .37 .06 C .55 .06 .65 .18 .65 .50 C .65 .28 .75 .22 .85 .22 C .98 .22 1.04 .30 1.04 .59 C 1.04 .30 1.14 .22 1.26 .22 C 1.44 .22 1.53 .39 1.44 .71 / a wide letter: like Latin C joined to a small letter w
1C21 / G M .55 .92 C .23 .98 .06 .76 .06 .55 C .06 .43 .12 .37 .25 .37 C .41 .37 .51 .44 .51 .64 C .51 .43 .59 .37 .69 .37 C .85 .37 .92 .53 .85 .76 M .13 .41 C .11 .12 .32 .02 .64 .12 / like Latin C with a small letter w inside
1C22 / G W 0.7 M .12 .02 C .04 .44 .02 .92 .39 .92 C .64 .92 .89 .69 .89 .48 C .89 .37 .78 .30 .66 .30 C .52 .30 .43 .39 .43 .52 C .43 .75 .69 .92 .92 .92 C 1.26 .92 1.55 .71 1.55 .48 C 1.55 .37 1.44 .30 1.30 .30 C 1.15 .30 1.07 .39 1.07 .52 C 1.07 .75 1.39 .94 1.67 .92 / a tall arch that ends in two loops and a bar to the right
1C23 / G M .05 .83 C .27 .96 .67 .99 .67 .76 C .67 .48 .07 .64 .07 .30 C .07 .11 .27 .05 .41 .05 C .57 .05 .71 .11 .85 .25 M .20 .90 L .75 .12 / like the digit 2 with a deep foot, crossed by a slanting stroke
1C3B / G M .07 .96 L .07 .02 / the comma: a tall stem
1C3C / G M .07 .96 L .07 .02 M .36 .96 L .36 .02 / the full stop: two tall stems
1C3D / G M .05 .83 L .69 .16 M .69 .83 L .05 .16 / a sign that divides text: like a small Latin X
1C3E / G M .12 .83 L .76 .16 M .76 .83 L .12 .16 D .07 .50 D .82 .50 / a sign that ends text: like Latin X between two dots
1C3F / G M .05 .98 C .27 .66 .27 .28 .05 -.04 M .80 .98 C .59 .66 .59 .28 .80 -.04 D .43 .78 D .43 .16 / a sign that ends text: two curved stems with a dot above and below between them
1C40 / G O .32 .50 .27 .44 / the digit zero: a tall ring
1C41 / G M .51 .53 C .48 .39 .39 .32 .28 .32 C .14 .32 .06 .44 .06 .64 C .06 .83 .14 .94 .28 .94 C .44 .94 .52 .75 .51 .53 C .50 .32 .44 .16 .32 .04 / the digit one: like the digit 9
1C42 / G M .02 .87 C .27 .96 .69 .92 .69 .69 C .69 .52 .44 .46 .07 .43 L .55 .05 / the digit two: a wide bow whose foot turns down to the right
1C43 / G M .02 .87 C .27 .94 .66 .94 .66 .76 C .66 .64 .50 .61 .32 .60 M .02 .56 C .27 .64 .67 .64 .67 .44 C .67 .30 .44 .28 .12 .28 L .50 .04 / the digit three: two bows, whose foot turns down to the right
1C44 / G M .85 .73 C .62 .67 .41 .67 .21 .75 L .07 .37 C .36 .27 .64 .27 .92 .36 / the digit four: like a low square bracket with a leaning back
1C45 / G M .05 .92 C .23 .67 .21 .39 .07 .05 L .87 .89 C .67 .62 .71 .32 .89 .07 / the digit five: like a round letter N turned round
1C46 / G M .82 .80 L .53 .94 L .37 .60 C .66 .57 .78 .37 .75 .21 C .69 .02 .32 .02 .04 .28 / the digit six: like the digit 5 leaning to the right
1C47 / G M .04 .73 C .25 .53 .27 .30 .27 .05 C .59 .32 .64 .64 .39 .94 / the digit seven: like Latin v with a tall curved right side
1C48 / G M .71 .83 C .36 .92 .07 .71 .07 .23 C .32 .23 .53 .21 .71 .09 / the digit eight: a curved stem with a wave at its foot
1C49 / G M .60 .32 L .41 .48 C .59 .67 .55 .94 .32 .94 C .12 .94 .06 .75 .06 .55 C .06 .32 .16 .16 .32 .04 / the digit nine: like the digit 9 turned round, with a foot in its middle
1C4D / G M .00 .92 C .18 .89 .36 .89 .52 .94 C .64 .64 .64 .32 .46 .02 M .05 .51 L .80 .51 / a bent bar with a curved stem at its right end, crossed by a bar
1C4E / G M .00 .92 C .18 .89 .36 .89 .52 .94 C .64 .64 .64 .32 .46 .02 M .05 .62 L .80 .62 M .05 .37 L .80 .37 / a bent bar with a curved stem at its right end, crossed by two bars
1C4F / G M .00 .92 C .27 .87 .53 .87 .76 .94 C .91 .64 .89 .28 .73 .02 M .41 1.03 C .30 .71 .32 .44 .48 .20 M .00 .21 C .18 .28 .36 .27 .52 .18 / two curved stems hanging from a bent bar, the left one on a short bent foot
1C24 / G M .05 .82 C .21 .66 .30 .46 .34 .26 C .48 .40 .54 .62 .46 .86 / the sign for y after a consonant: a small round v, after the letter
1C25 / G M .06 .86 C .22 .61 .21 .35 .05 .10 / the sign for r after a consonant: a small curved stem, after the letter
1C26 / G M .27 -.03 C .03 .27 .00 .61 .27 .94 C .29 .80 .35 .69 .46 .58 / the vowel aa: a curved stem with a short stroke down at its top right, after the letter
1C27 / G M .56 1.01 L .32 1.22 L .05 .98 C .40 .72 .51 .32 .45 .00 C .38 -.26 .18 -.26 .05 -.19 / the vowel i: a tall curved stem with a hook at its top and its foot, before the letter
1C28 / G M .24 .99 C .02 .67 .02 .29 .24 -.03 / the vowel o: a curved stem, before the letter
1C29 / G T 0 1.0 M .21 -.03 C -.03 .32 .02 .88 .29 1.26 C .64 1.17 .96 1.18 1.30 1.30 / the vowel oo: a curved stem before the letter, with a long bar that runs over it
1C2A / G M .27 .98 C .53 .56 .53 .16 .38 -.06 C .29 -.22 .14 -.26 .03 -.18 / the vowel u: a curved stem with a hook at its foot, after the letter
1C2B / G M .05 .83 C .16 .96 .44 .99 .44 .77 C .44 .62 .29 .51 .10 .40 M .27 .50 C .45 .24 .51 -.21 .21 -.24 C .14 -.25 .10 -.23 .03 -.18 / the vowel uu: like the digit 3 with a tail below the line, after the letter
1C34 / G M .14 .74 C .02 .53 .02 .37 .14 .14 M .30 1.01 C .54 .64 .54 .29 .30 -.08 / the sign for ng after the vowel i: a short and a long curved stem, before the letter
1C35 / G M .14 .74 C .00 .53 .00 .37 .14 .14 / the sign for a final ng: a short curved stem, before the letter
""")
MARKS_ = {
    0x1C2C: ("bot", "M -.1 -.05 L -.24 -.28 C -.06 -.2 .1 -.2 .28 -.25", "the vowel e: a small bent stroke below with a tick at its left"),
    0x1C2D: ("top", "D -.02 .1 1.3 M -.07 .12 C -.1 .24 -.04 .32 .06 .38", "a final k: a comma turned round, above"),
    0x1C2E: ("top", "D -.16 .1 D .16 .1", "a final m: two dots above"),
    0x1C2F: ("top", "D -.17 .08 D .17 .08 D 0 .3", "a final l: three dots above"),
    0x1C30: ("top", "M -.28 .05 C -.16 .2 -.06 .38 .08 .38 C .24 .38 .28 .28 .24 .18 C .2 .06 .06 .02 -.03 .09", "a final n: a small open curl above with a tail at its left"),
    0x1C31: ("top", "O 0 .19 .15 .14", "a final p: a small ring above"),
    0x1C32: ("top", "M -.3 .06 C -.26 .34 -.08 .28 .01 .18 C .1 .08 .28 .06 .3 .34", "a final r: a wave above"),
    0x1C33: ("top", "M -.28 .1 L .28 .1", "a final t: a bar above"),
    0x1C36: ("top", "M -.28 .05 L -.1 .26 C .02 .14 .18 .12 .3 .22", "a sign over a final sound: a small tick and a cup above"),
    0x1C37: ("bot", "D 0 -.14", "a sign that changes the consonant: a dot below"),
}
ABOUT = "Lepcha letters have curved strokes and bent bars and are as tall as capitals. The sign for the last consonant of a syllable stands above the letter."
alphabet(globals(), FORMS, words=NOTES, bold=0.78, high=0.92, depth=0.35, marks=MARKS_, pairs=lambda a, b: a not in (0x1C1B, 0x1C3D, 0x1C48))
METRICS = (1210, -410)
_l = [chr(u) for u in FORMS]
_words = " ".join("".join(_l[(i * a + b) % len(_l)] for a, b in ((1, 0), (7, 3), (5, 1), (3, 2))[:2 + i % 3]) for i in range(len(_l)))
_m = [chr(u) for u in MARKS_]; _words += " " + " ".join(l + m for l in _l[:36] if l != "᜕" for m in _m)
QA = dict(
    code="Lepc", ocr=None, letters=[c for c in _l if c not in "ꥒᨙᨚ᜕᜴ߺᮂᮡᮦᮧ᮪ᤣᤤᤥᤦᤩᤫᤰᤱᤳᤴᤵᤶᤷᤸꯣꯤꯦꯧ꯬ꫫꫮꫯꫵᰤᰥᰦᰧᰨᰩᰪᰫᰴᰵꨯꨰꨳꨴꩍᯧᯪᯫᯬᯮ᯲᯳"], words=_words, ref="ᰀ", marks=_m, joined=False,
    trusted=["npm/noto-sans-lepcha", "noto/NotoSansLepcha-Regular.ttf"], pointed=_words, room=(-700, 1630))
ACCEPTED = {"a sharp corner in bold, drawn like the corners of Arbux Sans's Z, N and M": "ᰣ᱇", "where two strokes meet": "ᰇᰐᰡ᱃ᱏ"}      # looked at zoomed in (qa_zoom.py)
