"""Arbux Syloti Nagri: original drawings for Sylheti, a language of Bangladesh and north-east India. A preview until native readers approve it.

Letters that hang from a line along the top. Drawn with tools/alphabet.py. What every character must look like: docs/scripts/sylotinagri.txt.
"""
from alphabet import alphabet, table

FORMS, NOTES = table("""
A800 / G M .00 .95 L 1.22 .95 E J .00 .95 1.22 .95 M .12 .17 C .18 .04 .28 .02 .38 .12 C .57 .28 .88 .70 1.06 .93 M 1.06 .95 L 1.06 .00 / the vowel a: a stem with a long stroke that falls to the left and curls up
A801 / G M .00 .95 L .80 .95 E J .00 .95 .80 .95 M .25 .95 L .25 .59 M .25 .59 C .32 .70 .42 .73 .49 .73 C .58 .73 .62 .67 .62 .59 C .62 .42 .38 .38 .14 .35 M .15 .35 C .35 .32 .54 .18 .65 .02 / the vowel i: a hanging hook with a bent tail, like the Hindi letter i
A803 / G W .8 M .00 .95 L 1.09 .95 E J .00 .95 1.09 .95 M .38 .93 C .20 .84 .14 .67 .14 .48 C .14 .21 .31 .05 .57 .05 C .82 .05 .94 .15 .94 .30 C .94 .44 .85 .48 .62 .45 M .62 .45 C .75 .50 .80 .58 .80 .65 C .80 .73 .75 .77 .66 .77 C .55 .77 .51 .70 .51 .60 e 0+1 / the vowel u: a big round bowl that ends in a shape like the digit 3
A804 / G M .00 .95 L .87 .95 E J .00 .95 .87 .95 M .21 .95 L .21 .27 C .21 .12 .26 .05 .37 .05 C .48 .05 .54 .07 .58 .10 M .21 .39 C .55 .39 .68 .50 .68 .88 C .68 1.19 .55 1.33 .25 1.33 / the vowel e: a stem with a curved foot, and a stroke that rises above the bar
A805 / G M .00 .95 L .92 .95 E J .00 .95 .92 .95 M .72 .95 L .72 .00 M .72 .58 C .66 .70 .54 .73 .45 .73 C .26 .73 .17 .64 .17 .48 C .17 .32 .28 .25 .45 .25 C .57 .25 .66 .27 .72 .36 D .22 .07 1 / the vowel o: a stem with a ring at its left and a dot below the ring
A807 / G M .00 .95 L 1.35 .95 E J .00 .95 1.35 .95 M .21 .95 L .21 .16 C .38 .44 .69 .76 1.20 .93 M .68 .95 L .68 .00 M 1.18 .95 L 1.18 .00 / the letter ko: two stems and a short one, joined by a long rising stroke
A808 / G M .00 .95 L 1.45 .95 E J .00 .95 1.45 .95 M .18 .95 L .18 .36 C .31 .58 .49 .78 .69 .93 M .71 .95 L .71 .36 C .85 .58 1.05 .78 1.26 .93 M 1.28 .95 L 1.28 .00 / the letter kho: two short stems with rising strokes, then a long stem
A809 / G M .00 .95 L 1.02 .95 E J .00 .95 1.02 .95 M .23 .93 C .43 .76 .53 .61 .53 .44 C .53 .30 .46 .24 .35 .24 C .23 .24 .16 .30 .16 .41 C .16 .55 .28 .61 .46 .65 M .82 .95 L .82 .00 / the letter go: a hanging loop and a stem
A80A / G M .00 .95 L .94 .95 E J .00 .95 .94 .95 M .75 .95 L .75 .00 M .75 .77 L .62 .77 C .43 .77 .29 .70 .18 .64 C .29 .53 .42 .45 .62 .45 L .75 .45 M .62 .45 C .38 .45 .23 .38 .14 .30 C .25 .19 .38 .14 .62 .14 L .75 .14 / the letter gho: a stem with two pointed loops at its left
A80C / G M .00 .95 L .92 .95 E J .00 .95 .92 .95 M .72 .95 L .72 .00 M .72 .71 C .46 .72 .25 .62 .12 .50 C .25 .36 .46 .28 .72 .29 / the letter co: a stem with one pointed loop at its left
A80D / G W .85 M .00 .95 L 1.12 .95 E J .00 .95 1.12 .95 M .21 .95 L .21 .26 C .34 .47 .51 .61 .70 .68 L .70 .19 C .70 .01 .74 -.07 .82 -.07 C .92 -.07 .99 .01 .99 .12 C .99 .19 .94 .23 .86 .23 C .63 .23 .46 .07 .36 -.19 / the letter cho: a short stem, a rising stroke and a stem that ends in a loop with a tail below the line
A80E / G M .00 .95 L 1.14 .95 E J .00 .95 1.14 .95 M .38 .93 C .22 .82 .14 .67 .14 .48 C .14 .27 .26 .17 .42 .17 C .57 .17 .66 .24 .66 .36 C .66 .48 .60 .55 .46 .56 L .95 .62 M .95 .95 L .95 .00 / the letter jo: a round bowl that curls in, joined to a stem
A80F / G W .8 M .00 .95 L 1.41 .95 E J .00 .95 1.41 .95 M .21 .95 L .21 .23 C .32 .44 .49 .64 .68 .73 L .68 .15 C .92 .18 1.05 .33 1.05 .52 C 1.05 .61 1.02 .67 .96 .73 M 1.19 .74 C 1.26 .65 1.28 .56 1.28 .47 C 1.28 .32 1.17 .16 1.00 .08 / the letter jho: a short stem, a rising stroke and a hanging bowl, with one more curved stroke at the right
A810 / G M .00 .95 L .85 .95 E J .00 .95 .85 .95 M .22 .64 C .18 .72 .20 .93 .42 .93 C .57 .93 .63 .85 .63 .73 C .63 .48 .18 .47 .18 .24 C .18 .12 .26 .05 .40 .05 C .57 .05 .65 .15 .63 .31 / the letter tto: like the digit 2 with an open bowl at its foot
A811 / G M .00 .95 L .82 .95 E J .00 .95 .82 .95 M .18 .95 L .18 .05 C .48 .08 .67 .25 .67 .48 C .67 .62 .57 .70 .40 .62 / the letter ttho: a stem whose foot rises into a hook
A812 / G M .00 .95 L 1.15 .95 E J .00 .95 1.15 .95 M .58 .95 L .58 .38 C .65 .52 .80 .62 1.00 .65 C 1.02 .58 1.02 .52 1.02 .45 C 1.02 .19 .86 .05 .58 .05 C .31 .05 .14 .19 .14 .42 C .14 .55 .18 .64 .27 .70 / the letter ddo: a short stem that turns up and round into a big open bowl
A813 / G M .00 .95 L .86 .95 E J .00 .95 .86 .95 M .19 .95 L .19 .06 C .51 .10 .70 .25 .70 .45 C .70 .56 .65 .63 .54 .63 C .42 .63 .35 .56 .40 .47 C .42 .42 .46 .41 .51 .38 / the letter ddho: a stem whose foot rises into a curl
A814 / G M .00 .95 L .88 .95 E J .00 .95 .88 .95 M .72 .95 L .72 .00 M .72 .57 C .54 .48 .32 .45 .12 .56 M .14 .55 C .29 .41 .32 .19 .12 .02 / the letter to: a stem with a curved arm at its left that bends down
A815 / G M .00 .95 L 1.40 .95 E J .00 .95 1.40 .95 M .12 .34 C .17 .24 .28 .24 .37 .33 C .48 .45 .57 .59 .69 .72 L .69 .32 C .82 .53 .98 .75 1.20 .93 M 1.22 .95 L 1.22 .00 / the letter tho: a curled rising stroke, then a second one, against a stem
A816 / G M .00 .95 L 1.04 .95 E J .00 .95 1.04 .95 M .21 .95 L .21 .26 C .32 .45 .49 .61 .71 .68 L .71 -.04 C .71 -.16 .75 -.19 .83 -.19 C .88 -.19 .92 -.17 .95 -.14 / the letter do: a short stem, a rising stroke and a stem with a hook below the line
A817 / G M .00 .95 L 1.22 .95 E J .00 .95 1.22 .95 M .13 .92 C .14 .72 .20 .63 .32 .63 C .40 .63 .46 .67 .52 .72 L .52 .32 C .63 .53 .80 .75 1.03 .93 M 1.04 .95 L 1.04 .00 / the letter dho: a small hanging cup, a rising stroke and a stem
A818 / G M .00 .95 L .96 .95 E J .00 .95 .96 .95 M .77 .95 L .77 .00 M .75 .93 C .46 .92 .14 .62 .14 .38 C .14 .24 .20 .18 .31 .18 C .42 .18 .48 .24 .48 .35 C .48 .48 .38 .56 .27 .61 / the letter no: a stem with a long curved stroke at its left that ends in a loop
A819 / G M .00 .95 L 1.15 .95 E J .00 .95 1.15 .95 M .19 .95 L .19 .13 C .37 .45 .65 .73 .95 .92 M .98 .95 L .98 .00 / the letter po: a stem, a long rising stroke and a second stem
A81A / G W .8 M .00 .95 L 1.43 .95 E J .00 .95 1.43 .95 M .18 .95 L .18 .13 C .35 .45 .63 .73 .95 .92 M .97 .95 L .97 .00 M .97 .58 C 1.12 .64 1.29 .62 1.29 .52 C 1.29 .41 1.15 .37 .98 .36 M .98 .36 C 1.08 .28 1.15 .16 1.33 .15 / the letter pho: like po with a small letter like the digit 2 at its right
A81B / G M .00 .95 L .92 .95 E J .00 .95 .92 .95 M .72 .95 L .72 .00 M .72 .62 C .66 .70 .55 .72 .45 .72 C .26 .72 .16 .64 .16 .47 C .16 .30 .26 .23 .45 .23 C .55 .23 .66 .25 .72 .35 / the letter bo: a stem with a ring at its left
A81C / G M .00 .95 L 1.09 .95 E J .00 .95 1.09 .95 M .89 .95 L .89 .00 M .88 .93 C .54 .92 .27 .59 .27 .33 C .27 .22 .34 .18 .45 .18 C .55 .18 .62 .22 .62 .33 C .62 .53 .40 .65 .08 .63 / the letter bho: a stem with a curved stroke at its left whose loop crosses it and ends in a bar
A81D / G M .00 .95 L 1.01 .95 E J .00 .95 1.01 .95 M .82 .95 L .82 .00 M .12 .93 C .32 .76 .48 .58 .48 .36 C .48 .25 .43 .20 .32 .20 C .23 .20 .18 .25 .18 .33 C .18 .56 .46 .72 .82 .87 / the letter mo: a stem and a loop whose two ends cross
A81E / G M .00 .95 L 1.00 .95 E J .00 .95 1.00 .95 M .82 .95 L .82 .00 M .15 .45 C .22 .36 .31 .36 .40 .44 C .52 .56 .63 .76 .80 .93 / the letter ro: a stem with a short stroke that falls to the left and curls up
A81F / G M .00 .95 L 1.00 .95 E J .00 .95 1.00 .95 M .82 .95 L .82 .00 M .13 .46 C .20 .38 .29 .38 .38 .45 C .51 .58 .62 .76 .78 .93 M .64 .41 C .51 .32 .46 .22 .46 .15 C .46 .05 .51 -.02 .58 -.06 / the letter lo: like ro with a small curved stroke below
A820 / G M .00 .95 L .95 .95 E J .00 .95 .95 .95 M .21 .95 L .21 .25 C .29 .47 .49 .58 .74 .62 C .77 .55 .75 .45 .75 .39 C .75 .12 .65 -.07 .42 -.22 / the letter rro: a short stem that turns up and falls in a long curve below the line
A821 / G W 0.6 M .00 .95 L 1.15 .95 E J .00 .95 1.15 .95 M .97 .95 L .97 .00 M .12 .69 C .18 .78 .28 .75 .35 .75 C .46 .74 .52 .70 .52 .61 C .52 .44 .34 .36 .12 .34 M .14 .34 C .34 .30 .48 .16 .54 .02 M .52 .55 C .65 .68 .80 .79 .97 .88 / the letter so: like the Hindi digit 2, joined by a rising stroke to a stem
A822 / G W .8 M .00 .95 L 1.20 .95 E J .00 .95 1.20 .95 M .18 .95 L .18 .14 C .32 .44 .60 .70 1.00 .88 M 1.02 .95 L 1.02 .00 M .83 .44 C .71 .33 .66 .22 .66 .13 C .66 .02 .72 -.04 .85 -.07 / the letter ho: like po with a small curved stroke below
A823 / G M .78 .95 L 1.23 .95 E J .78 .95 1.23 .95 M 1.04 .95 L 1.04 .00 / the vowel aa: a stem under a bar
A824 / G T .2 M .78 .95 L 1.20 .95 E J .78 .95 1.20 .95 M 1.01 .00 L 1.01 1.04 C 1.01 1.25 .95 1.36 .83 1.36 C .72 1.36 .65 1.27 .58 1.09 e 0+1 / the vowel i: a stem whose top curls to the left above the bar
A827 / G T .2 M .78 .95 L 1.20 .95 E J .78 .95 1.20 .95 M 1.01 .00 L 1.01 .99 C .92 1.15 .80 1.27 .63 1.35 / the vowel oo: a stem whose top bends to the left above the bar
A828 / G W .45 O .17 .55 .12 .11 / a verse mark: one ring
A829 / G W .45 O .17 .67 .12 .11 O .17 .26 .12 .11 / a verse mark: two rings, one above the other
A82A / G W .45 O .17 .67 .12 .11 O .60 .67 .12 .11 O .38 .31 .12 .11 / a verse mark: three rings
A82B / G W .45 O .17 .68 .12 .11 O .58 .68 .12 .11 O .17 .28 .12 .11 O .58 .28 .12 .11 / a verse mark: four rings
""")
MARKS_ = {
    0xA802: ("top", "M -.3 .34 L -.08 .08 e 0+2 M -.04 .38 L .13 .08", "the second half of a double vowel: two falling strokes above"),
    0xA806: ("top", "M -.21 .05 L 0 .25 L .21 .05", "the sign that takes the vowel away: a roof above"),
    0xA80B: ("top", "O 0 .19 .13 .13", "a final ng: a ring above"),
    0xA825: ("bot", "M .02 -.06 C .3 -.03 .3 -.35 .02 -.36 C -.1 -.36 -.18 -.35 -.28 -.32", "the vowel u: a hook below"),
    0xA826: ("top", "M -.4 .28 C -.24 .24 -.1 .14 0 .0", "the vowel e: a falling stroke above at the left"),
    0xA82C: ("bot", "M -.18 -.06 L .18 -.24", "the other sign that takes the vowel away: a falling stroke below"),
}
ABOUT = "Syloti Nagri letters hang from a line that runs along the top of the whole word, and are as tall as capitals."
alphabet(globals(), FORMS, words=NOTES, bold=0.78, high=0.98, depth=0.35, marks=MARKS_, pairs=lambda a, b: False, always=tuple(u for u, t in FORMS.items() if "J " in t))
METRICS = (1310, -480)
_l = [chr(u) for u in FORMS]
_words = " ".join("".join(_l[(i * a + b) % len(_l)] for a, b in ((1, 0), (7, 3), (5, 1), (3, 2))[:2 + i % 3]) for i in range(len(_l)))
_m = [chr(u) for u in MARKS_]; _c = [chr(u) for u in range(0xA807, 0xA823) if u != 0xA80B]; _words += " " + " ".join(l + m for l in _c for m in _m)
QA = dict(
    code="Sylo", ocr=None, letters=[c for c in _l if c not in "ꥒᨙᨚ᜕᜴ߺᮂᮡᮦᮧ᮪ᤣᤤᤥᤦᤩᤫᤰᤱᤳᤴᤵᤶᤷᤸꯣꯤꯦꯧ꯬ꫫꫮꫯꫵᰤᰥᰦᰧᰨᰩᰪᰫᰴᰵꨯꨰꨳꨴꩍᯧᯪᯫᯬᯮ᯲᯳ꠣꠤꠧꢀꢁꢴꢵꢷꢸꢹꢺꢻꢼꢽꢾꢿꣀꣁꣂꣃ"], words=_words, ref="ꠇ", marks=_m, joined=False,
    trusted=["npm/noto-sans-syloti-nagri", "noto/NotoSansSylotiNagri-Regular.ttf"], pointed=_words, room=(-800, 1630), hanging=True)
ACCEPTED = {"a sharp corner in bold, drawn like the corners of Arbux Sans's Z, N and M": "ꠁꠇꠈꠍꠏꠒꠕꠖꠗꠙꠚꠠꠢ"}      # looked at zoomed in (qa_zoom.py)
