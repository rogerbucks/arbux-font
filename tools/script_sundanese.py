"""Arbux Sundanese: original drawings for the Sundanese language of West Java. A preview until native readers approve it.

Leaning strokes with square corners. Drawn with tools/alphabet.py. What every character must look like: docs/scripts/sundanese.txt.
"""
from alphabet import alphabet, table

FORMS, NOTES = table("""
1B83 / G W 0.8 M .22 .97 C .11 .85 .07 .71 .07 .53 C .07 .23 .27 .06 .53 .06 C .78 .06 .91 .18 .91 .32 C .91 .46 .78 .53 .48 .53 L .92 .91 L .44 .91 / like the digit 3, whose foot goes round to a tall left side
1B84 / G M .60 .91 L .36 .91 L .09 .06 L .57 .06 L .65 .29 / a slanting stem with a bar at its top and its foot, the lower one turning up
1B85 / G M .00 .91 L .39 .91 L .12 .06 L .75 .06 C .59 .21 .52 .28 .52 .36 C .52 .41 .55 .43 .62 .43 L .92 .43 / a slanting Z whose foot runs into a small hook at the right
1B86 / G W 0.7 M .22 .97 C .11 .85 .07 .71 .07 .53 C .07 .23 .27 .06 .53 .06 C .78 .06 .91 .18 .91 .32 C .91 .46 .78 .53 .48 .53 L .92 .91 L .44 .91 M .52 .55 C .66 .73 .91 .71 1.03 .60 / like the digit 3, whose foot goes round to a tall left side, with a small curl at the right
1B87 / G M .00 .91 L .39 .91 L .12 .06 L .52 .06 L .59 .27 C .62 .37 .67 .43 .76 .43 C .87 .43 .89 .34 .85 .24 L .78 .04 M .07 .87 L .23 .59 / a slanting Z with a closed corner at the top and a small arch at the right of its foot
1B88 / G M .94 .91 L .82 .91 C .53 .91 .41 .80 .41 .67 C .41 .52 .55 .44 .91 .44 C .89 .18 .75 .06 .50 .06 C .21 .06 .07 .21 .07 .60 / like Latin S with a deep foot that rises at the left
1B89 / G W 0.7 M .22 .97 C .11 .85 .07 .71 .07 .53 C .07 .23 .27 .06 .53 .06 C .78 .06 .91 .16 .91 .27 C .91 .39 .78 .43 .52 .43 L .90 .67 L .44 .67 M .52 1.01 L .71 .87 L .91 1.01 / like the digit 3, whose foot goes round to a tall left side, with a small V above it
1B8A / G M .00 .91 L .37 .91 L .09 .06 M .62 .91 L 1.00 .91 L .72 .06 / two slanting stems side by side, each with a bar to the left at its top
1B8B / G M .09 .06 L .36 .91 L 1.09 .91 L .80 .06 M .73 .91 L .44 .06 / three slanting legs under one bar
1B8C / G M .00 .91 L .39 .91 L .12 .06 L .71 .06 L .82 .43 L .50 .43 / a slanting Z whose foot turns up and back to the left
1B8D / G M .00 .91 L .39 .91 L .12 .06 L .75 .06 L .60 .46 / a slanting Z whose foot turns up to the left
1B8E / G M .17 .91 L .57 .91 L .37 .30 C .34 .14 .27 .06 .17 .06 C .03 .06 .03 .30 .17 .30 C .36 .30 .41 .06 .59 .06 C .75 .06 .78 .20 .82 .32 L 1.01 .91 / a stem with a bar at its top and a loop at its foot that runs on into a second stem
1B8F / G W 0.75 M .62 .91 L .36 .91 L .09 .06 L .41 .06 L .56 .51 L .75 .04 M .83 .51 L 1.01 .04 / a slanting stem with a bar at its top, whose foot runs into a small peak, with one more stroke at the right
1B90 / G M .00 .91 L .39 .91 L .12 .06 L .52 .06 L .59 .27 C .62 .37 .67 .43 .76 .43 C .87 .43 .89 .34 .85 .24 L .78 .04 / a slanting Z with a small arch at the right of its foot
1B91 / G W 0.8 M .00 .91 L .39 .91 L .12 .06 L .48 .06 L .65 .59 L 1.04 .06 L 1.32 .91 L .78 .91 L .74 .78 / a slanting Z joined to a slanting N with a bar at its top
1B92 / G M .00 .67 L .30 .67 L .12 .06 L .43 .06 L .73 .94 M .66 .67 L 1.04 .67 L .83 .06 / a short Z joined to a tall stem, with a short stem hanging from a bar at the right
1B93 / G M .71 .91 L .36 .91 L .09 .06 L .50 .06 L .65 .51 L .83 .04 / a slanting stem with a bar at its top, whose foot runs into a small peak
1B94 / G M .00 .91 L .51 .91 L .20 .06 L .82 .06 / a slanting Z
1B95 / G M .00 .91 L .39 .91 L .12 .06 L .71 .06 L .99 .91 L .64 .91 / a slanting Z joined to a second stem with a bar to the left at its top
1B96 / G M .00 .91 L .39 .91 L .12 .06 L .67 .06 L .96 .94 / a slanting Z joined to a second stem
1B97 / G M .37 .94 L .10 .06 L .66 .06 L .94 .94 / like a slanting square U
1B98 / G W 0.8 M .55 .91 L .36 .91 L .09 .06 L .48 .06 L .64 .59 L 1.03 .06 L 1.31 .91 L .76 .91 L .72 .78 / a slanting stem with a bar at its top, joined to a slanting N with a bar at its top
1B99 / G M .04 .91 L .83 .91 L .57 .06 L .12 .06 L .27 .50 L .00 .50 / a slanting stem with a bar at its top, whose foot turns up and to the left
1B9A / G W 0.8 M .00 .67 L .28 .67 L .11 .06 L .43 .06 L .73 .94 M .62 .60 L .82 .06 L 1.05 .73 / a short Z joined to a tall stem, with a V at its right
1B9B / G W 0.7 M .02 .91 L .66 .91 M .00 .67 L .55 .67 L .34 .04 M .04 .37 L .66 .37 / three bars, a slanting stem hanging from the middle one
1B9C / G M .09 .04 L .37 .91 L .66 .91 L .38 .06 L .82 .06 L 1.10 .94 / a slanting arch joined to a slanting U
1B9D / G M .69 .91 L .37 .91 L .10 .06 L .75 .06 L .87 .43 L .50 .43 / like a slanting square G
1B9E / G W 0.75 M .00 .91 L .39 .91 L .09 .04 M .00 .49 L .46 .49 M .64 .91 L 1.02 .91 L .73 .04 M .66 .49 L 1.10 .49 / two slanting stems side by side, each with a bar at its top and one across its middle
1B9F / G M .00 .91 L .94 .91 L .64 .04 M .37 .91 L .09 .04 M .00 .49 L .80 .49 / two slanting stems joined by a bar at the top and one across the middle
1BA0 / G M .00 .51 L .28 .51 L .13 .06 L .41 .06 L .69 .91 L 1.01 .91 L .73 .04 / a short Z joined to a tall slanting arch
1BB1 / G M .06 .78 L .11 .91 L .69 .91 L .75 .78 M .39 .91 L .12 .06 L .73 .06 L .85 .43 L .52 .43 / the digit one: like a slanting G under a bar with turned-down ends
1BB2 / G W 0.8 M .05 .78 L .09 .91 L .39 .91 L .12 .06 L .62 .06 L .71 .30 M .25 .46 L .50 .46 / the digit two: a slanting Z with a short bar in its middle and a foot that turns up
1BB3 / G M .05 .78 L .09 .91 L .39 .91 L .12 .06 L .75 .06 C .59 .21 .52 .28 .52 .36 C .52 .41 .55 .43 .62 .43 L .92 .43 / the digit three: a slanting Z whose foot runs into a small hook at the right
1BB4 / G M .05 .78 L .09 .91 L .48 .91 L .20 .04 M .04 .38 L .09 .51 L .66 .51 L .61 .38 / the digit four: a slanting stem with a bar at its top and a bar across its middle
1BB5 / G M .07 .78 L .12 .91 L .37 .91 L .09 .06 L .94 .06 L .67 .91 L .92 .91 L .98 .78 / the digit five: two leaning stems on one bar, each with a small bar at its top
1BB6 / G M .64 .78 L .59 .91 L .37 .91 L .09 .06 L .75 .06 C .59 .21 .52 .28 .52 .36 C .52 .41 .55 .43 .62 .43 L .92 .43 / the digit six: a slanting stem with a small bar at its top, whose foot runs into a small hook at the right
1BB7 / G M .04 .06 L .18 .06 L .46 .91 L .76 .91 L .49 .06 L .79 .06 L 1.07 .91 L 1.25 .91 / the digit seven: a slanting zigzag of three stems
1BB8 / G M .20 .78 L .23 .91 L .57 .91 L .37 .30 C .34 .14 .27 .06 .17 .06 C .03 .06 .03 .30 .17 .30 C .36 .30 .41 .06 .55 .06 C .69 .06 .73 .20 .76 .32 L .95 .91 L 1.12 .91 L 1.15 .78 / the digit eight: a stem with a loop at its foot that runs on into a second stem, each with a bar at its top
1BB9 / G M .10 .78 L .14 .91 L .60 .91 L .66 .78 M .39 .91 L .12 .06 L .71 .06 C .55 .21 .48 .28 .48 .36 C .48 .41 .52 .43 .59 .43 L .89 .43 / the digit nine: a slanting stem under a bar with turned-down ends, whose foot runs into a small hook at the right
1BBA / G W 0.75 M .07 .91 L .37 .91 L .09 .04 M .02 .67 L .28 .67 / a slanting stem with two bars to the left at its top
1BBB / G M .00 .91 L .34 .91 L .14 .32 L .62 .32 L .82 .91 L .55 .91 M .00 .06 L .62 .06 / two leaning stems joined at the foot, each with a bar to the left at its top, and a second bar below
1BBF / G W 0.55 M .00 .91 L .80 .91 L .51 .04 M .00 .64 L .48 .64 M .00 .37 L .39 .37 M .00 .11 L .29 .11 / a slanting stem with a bar at its top and three more bars at its left
1CC0 / G W 0.4 O .63 .49 .30 .30 O .63 .49 .10 .10 M .63 .79 L .63 .98 M .50 1.12 L .63 .98 L .76 1.12 M .63 .19 L .63 .00 M .50 -.14 L .63 .00 L .76 -.14 M .33 .49 L .14 .49 M .00 .62 L .14 .49 L .00 .36 M .93 .49 L 1.12 .49 M 1.26 .62 L 1.12 .49 L 1.26 .36 / a sun: a ring with a ring inside it and four forked rays
1CC1 / G O .37 .49 .32 .32 M .15 .71 L .60 .27 M .60 .71 L .15 .27 / a ring crossed by an X
1CC2 / G O .37 .49 .32 .32 M .12 .70 C .23 .57 .52 .57 .62 .70 M .12 .28 C .23 .41 .52 .41 .62 .28 / a ring with a curve inside its top and another inside its foot
1CC3 / G O .37 .49 .32 .32 / a ring
1BAE / G W 0.7 M .02 .91 L .89 .91 L .60 .03 M .38 .91 L .09 .03 M .81 .50 L 1.05 .50 L .90 .06 L 1.18 .06 L 1.46 .91 L 1.76 .91 L 1.48 .03 / two slanting stems under one bar, joined to a slanting N at the right
1BAF / G W 0.7 M .02 .91 L .89 .91 L .60 .03 M .38 .91 L .09 .03 M .00 .48 L 1.23 .48 L 1.08 .06 L 1.42 .06 L 1.73 .95 M 1.62 .55 L 1.83 .06 L 2.07 .71 / two slanting stems joined by two bars, whose lower bar runs into a tall stem with a V at its right
1BB0 / G O .48 .48 .42 .42 / the digit zero: a ring
1BBC / G W 0.8 M .65 .91 L .36 .91 L .09 .06 L .50 .06 L .66 .50 L .86 .03 e 0+1 M 1.10 .91 L 1.49 .91 L 1.15 -.11 C 1.07 -.31 .99 -.36 .89 -.36 C .73 -.36 .73 -.12 .89 -.12 C 1.07 -.12 1.11 -.36 1.28 -.36 C 1.44 -.36 1.49 -.08 1.49 .15 / a slanting stem whose foot runs into a small peak, joined by a tall stem with a loop below the line
1BBD / G W 0.8 M .29 .42 L .06 .42 L .21 .91 L .76 .91 L .50 .06 M .15 .06 L 1.23 .06 M .90 .06 L 1.16 .91 L 1.68 .91 L 1.53 .42 L 1.31 .42 / two slanting stems on one bar, each with a hook at its top, one to the left and one to the right
1BBE / G W 0.3 M .05 .91 L .61 .91 L .34 .06 M .02 .65 L .32 .65 L .19 .24 M .84 .91 L 1.39 .91 L 1.11 .06 M .79 .65 L 1.10 .65 L .96 .24 M .03 .06 L 1.45 .06 / two slanting stems on one bar, each with a bar at its top and a small stem at its left
1CC4 / G W 0.4 M .65 .91 L .36 .91 L .09 .06 L .50 .06 L .66 .50 L .86 .03 M .86 .91 L 1.28 .91 M .87 .65 L 1.50 .65 M .95 .38 L 1.44 .38 M 1.03 .11 L 1.34 .11 M 1.49 .91 L 1.87 .91 L 1.53 -.11 C 1.47 -.31 1.37 -.36 1.28 -.36 C 1.11 -.36 1.11 -.12 1.28 -.12 C 1.45 -.12 1.50 -.36 1.65 -.36 C 1.73 -.36 1.78 -.31 1.81 -.24 M 2.07 .91 L 2.36 .91 M 1.99 .65 L 2.28 .65 M 1.91 .38 L 2.18 .38 M 1.81 .11 L 2.10 .11 / a slanting stem whose foot runs into a small peak, a stack of bars, a tall stem with a loop below the line and one more stack of bars
1CC5 / G W 0.5 M .02 .91 L .42 .91 L .13 .03 M .65 .91 L .94 .91 M .57 .65 L .86 .65 M .48 .38 L .76 .38 M .37 .11 L .66 .11 / a slanting stem with a bar at its top and a stack of four short bars at its right
1CC6 / G W 0.45 M .65 .91 L .36 .91 L .09 .06 L .50 .06 L .66 .50 L .86 .03 M .86 .91 L 1.60 .91 M .87 .65 L 1.52 .65 M .95 .38 L 1.44 .38 M 1.02 .11 L 1.34 .11 / a slanting stem whose foot runs into a small peak, with a stack of four bars at its right
1CC7 / G W 0.6 M .31 .91 L .60 .91 M .23 .65 L .52 .65 M .14 .38 L .42 .38 M .03 .11 L .32 .11 M 1.15 .91 L .87 .91 L .60 .06 L .95 .06 L 1.11 .55 L 1.51 .06 L 1.79 .91 L 1.34 .91 L 1.31 .82 M 2.08 .91 L 2.37 .91 M 2.00 .65 L 2.29 .65 M 1.91 .38 L 2.20 .38 M 1.81 .11 L 2.10 .11 / a slanting stem joined to a slanting N, between two stacks of four short bars
1B82 / G W 0.6 M .04 .36 L .15 .04 M .24 .36 L .36 .04 / the sign for a final h: two short leaning strokes after the letter
1BA1 / G T .68 M .06 -.16 L .03 -.28 L .61 -.28 L .84 .35 L 1.00 .35 L .95 .19 / the sign for y after a consonant: a low bar whose right end rises beside the letter
1BA6 / G W 0.5 M .02 .42 L .32 .42 L .11 .06 L .45 .06 M .23 .24 L .40 .24 / the vowel e: a small Z with a short bar in its middle, before the letter
1BA7 / G W 0.5 M .02 .42 L .32 .42 L .11 .06 L .45 .06 M .03 .24 L .22 .24 / the vowel o: a small Z with a short bar in its middle, after the letter
1BAA / G W 0.5 M .02 .42 L .26 .42 L .06 .27 C .23 .31 .27 .24 .27 .16 C .27 .05 .03 .00 .03 -.08 C .03 -.16 .21 -.15 .31 -.10 / the sign that takes the vowel away: a small letter like the digit 3 with a tail, after the letter
""")
MARKS_ = {
    0x1B80: ("top", "O 0 .15 .12 .12", "the sign for a final ng: a small ring above"),
    0x1B81: ("top", "M -.18 .04 L -.06 .22 L .09 .04 L .2 .24", "the sign for a final r: a small zigzag above"),
    0x1BA2: ("bot", "M -.36 -.2 L -.16 -.08 C .02 -.26 .14 -.33 .24 -.33 C .4 -.33 .42 -.14 .3 -.05", "the sign for r after a consonant: a wave below"),
    0x1BA3: ("bot", "M -.18 -.26 L -.1 -.05 L .1 -.05 L .03 -.26 L .2 -.26", "the sign for l after a consonant: a small zigzag below"),
    0x1BA4: ("top", "M -.12 .30 L .13 .30 L .06 .04 L -.13 .09", "the vowel i: a small hook above"),
    0x1BA5: ("bot", "M -.1 -.05 L .12 -.05 L .01 -.3", "the vowel u: a small stem below with a bar at its top"),
    0x1BA8: ("top", "M -.17 .27 L 0 .04 L .17 .27", "the vowel e as in begin: a small V above"),
    0x1BA9: ("top", "M -.22 .3 L 0 .04 L .22 .3 M -.02 .3 L .1 .18", "the vowel eu: a small V above with one more stroke inside"),
    0x1BAB: ("mid", "M -.1 .0 L .12 .0 M .01 .11 L .01 -.11", "the sign that joins two consonants: a small plus at the right"),
    0x1BAC: ("bot", "M .04 -.06 C -.2 -.08 -.28 -.14 -.28 -.22 C -.28 -.32 -.14 -.36 .0 -.36 C .18 -.36 .26 -.22 .27 -.04", "the sign for m after a consonant: a small open bowl below"),
    0x1BAD: ("bot", "W .3 M -.36 -.05 L -.09 -.05 L -.2 -.28 L .01 -.28 M .1 -.05 L .35 -.05 L .24 -.28 L .45 -.28", "the sign for w after a consonant: two small Zs below"),
}
ABOUT = "Sundanese letters are leaning strokes with square corners, as tall as capitals. Vowel signs stand above, below or beside the letter."
alphabet(globals(), FORMS, words=NOTES, bold=0.82, high=0.92, depth=0.35, marks=MARKS_, pairs=lambda a, b: a not in (0x1B84, 0x1B85, 0x1B87, 0x1B90, 0x1B94, 0x1BB2, 0x1BB3, 0x1BB6, 0x1BB9) and b != 0x1BBF)
LEANING = 120                                              # see varstroke.py
METRICS = (1010, -410)
_l = [chr(u) for u in FORMS]
_words = " ".join("".join(_l[(i * a + b) % len(_l)] for a, b in ((1, 0), (7, 3), (5, 1), (3, 2))[:2 + i % 3]) for i in range(len(_l)))
_m = [chr(u) for u in MARKS_]; _words += " " + " ".join(l + m for l in _l[:30] if l != "᜕" for m in _m)
QA = dict(
    code="Sund", ocr=None, letters=[c for c in _l if c not in "ꥒᨙᨚ᜕᜴ߺᮂᮡᮦᮧ᮪ᤣᤤᤥᤦᤩᤫᤰᤱᤳᤴᤵᤶᤷᤸꯣꯤꯦꯧ꯬ꫫꫮꫯꫵᰤᰥᰦᰧᰨᰩᰪᰫᰴᰵꨯꨰꨳꨴꩍᯧᯪᯫᯬᯮ᯲᯳ꠣꠤꠧꢀꢁꢴꢵꢷꢸꢹꢺꢻꢼꢽꢾꢿꣀꣁꣂꣃ"], words=_words, ref="ᮓ", marks=_m, joined=False,
    trusted=["npm/noto-sans-sundanese", "noto/NotoSansSundanese-Regular.ttf"], pointed=_words, room=(-800, 1330), touch="᳄ᮡ|᮪ᮡ")
ACCEPTED = {"a sharp corner in bold, drawn like the corners of Arbux Sans's Z, N and M": "ᮃᮅᮆᮉ᮳᮶᮹"}      # looked at zoomed in (qa_zoom.py)
