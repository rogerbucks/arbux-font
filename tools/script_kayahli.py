"""Arbux Kayah Li: original drawings for the script Htae Bu Phae made in 1962 for the Kayah languages of Burma and Thailand. A preview until native readers approve it.

Wide round letters with flat bars. Drawn with tools/alphabet.py. What every character must look like: docs/scripts/kayahli.txt.
"""
from alphabet import alphabet, table

FORMS, NOTES = table("""
A900 / G O .55 .50 .47 .44 / the digit zero: a wide ring
A901 / G W 0.55 M .01 .93 L 1.01 .93 L 1.01 .50 C .86 .59 .69 .61 .48 .61 C .18 .61 .08 .53 .08 .34 C .08 .13 .20 .07 .48 .07 L 1.01 .07 L 1.01 .31 C .77 .31 .60 .22 .48 .07 / the digit one: a flat top, and below it a round loop open at the right with a small slanting stroke inside its foot
A902 / G M .09 .93 L .55 .06 L 1.00 .93 / the digit two: like Latin V
A903 / G M .08 .68 S .13 .91 .36 .93 l .93 .93 L .08 .07 L .82 .07 h 1.02 .24 L 1.02 .40 C .74 .40 .54 .28 .40 .07 / the digit three: like Latin Z with its top turning down at the left and a small bowl on its foot
A904 / G M .08 .93 L .08 .48 M .08 .48 C .11 .73 .49 .93 1.02 .93 L 1.02 .29 v .75 .07 / the digit four: a short stem, an arch that climbs to the right, and a long right leg that turns left at the foot
A905 / G M 1.08 .93 L .07 .93 L .07 .07 L .44 .07 / the digit five: like a square C with a short foot
A906 / G M .07 .93 L .07 .07 M .07 .44 L 1.01 .93 L 1.01 .21 O .85 .21 .17 .15 / the digit six: a stem, a slanting stroke up to a second stem, and a small ring at its foot
A907 / G M .07 .75 L .07 .44 v .55 .07 h 1.01 .44 L 1.01 .93 L .65 .93 / the digit seven: a round cup whose right side turns left at the top
A908 / G M .08 .93 L .08 .07 L 1.01 .07 L 1.01 .48 / the digit eight: a stem, a flat foot and a short right side
A909 / G M .44 .93 L .08 .93 L .08 .44 v .54 .07 h 1.01 .44 L 1.01 .75 / the digit nine: a round cup whose left side turns right at the top
A90A / G W .85 M .00 .93 L .37 .93 L .37 .31 v .20 .07 L .07 .07 C .12 .53 .50 .93 1.03 .93 L 1.03 .07 / a flat bar with a leg that curls round at the left foot into a tall arch with a stem at the right
A90B / G W .85 M .07 .36 v .55 .06 h 1.01 .50 v .55 .94 h .07 .51 L 1.01 .51 b 0+2 / like Greek theta, open at the lower left
A90C / G W .85 M .07 .94 L .07 .06 M .07 .44 L 1.01 .44 M .07 .50 C .13 .77 .48 .94 1.01 .94 L 1.01 .06 / a stem and an arch with a bar across its middle
A90D / G M 1.02 .62 v .55 .94 h .07 .50 v .55 .06 h 1.02 .38 b 0+1.3 e 0+1.3 / like a wide Latin C
A90E / G W .8 M 1.02 .06 L 1.02 .50 v .55 .94 C .21 .94 .08 .83 .08 .68 C .08 .52 .18 .43 .34 .37 C .56 .29 .68 .37 .68 .48 C .68 .58 .62 .62 .53 .62 C .40 .62 .33 .46 .25 .34 L .08 .06 L .50 .06 / a wide arch whose left leg makes a small loop inside and ends in a short foot
A90F / G W .85 M .01 .93 L 1.02 .93 L 1.02 .06 C .95 .41 .64 .61 .23 .61 L .23 .30 v .01 .06 / a flat top with a right stem, and from its foot an arch back to a short left leg
A910 / G M .07 .94 L .07 -.21 M .07 .45 C .13 .71 .44 .94 .75 .94 C .91 .94 1.03 .86 1.03 .71 C 1.03 .56 .93 .48 .77 .41 L 1.00 .06 L .59 .06 / a stem that reaches below the line, and at its right a round head on a slanting leg with a foot to the left
A911 / G W .85 M .07 .62 v .54 .94 h 1.01 .50 v .54 .06 h .07 .34 L .07 .00 v .54 -.26 C .74 -.26 .90 -.22 1.01 -.12 b 0+2.5 / a round ring open at the left, its left side going on into a cup below the line
A912 / G W .8 M 1.06 .70 L .07 .91 L .07 .06 C .12 .38 .32 .54 .59 .54 C .86 .54 1.02 .41 1.02 .20 O .84 .20 .18 .15 / a slanting top bar, a stem, and an arch that ends in a small ring
A913 / G M .08 .94 L .08 .44 v .55 .06 h 1.01 .44 L 1.01 1.32 M 1.01 .92 L .64 .92 / a round cup whose right side rises high, with a short bar to the left
A914 / G W .8 M 1.00 .65 v .53 .94 C .25 .94 .07 .87 .07 .72 C .07 .57 .25 .54 .53 .50 C .82 .46 1.00 .43 1.00 .27 C 1.00 .12 .82 .06 .53 .06 C .20 .06 .08 .16 .08 .33 L .32 .33 e 0+2 M .08 .33 L .08 .00 v .53 -.26 L .80 -.26 / like Latin S, its lower left end going on into a cup below the line
A915 / G M .07 .46 L 1.02 .63 v .55 .94 h .07 .50 v .55 .06 h 1.02 .38 e 0+2.5 / like a wide Latin e with a slanting bar
A916 / G W .85 M .07 .06 L .07 .91 v .52 1.32 C .72 1.32 .88 1.27 .98 1.16 M .07 .06 C .12 .60 .48 .86 .98 .86 L .98 .29 v 1.15 .06 / a tall stem that turns right at the top and ends in a tick down, with an arch under it whose right leg turns right at the foot
A917 / G W .85 M .07 .94 L .07 .51 v .54 .06 h 1.01 .51 L 1.01 .94 M .16 .36 L .54 .60 L .92 .36 b 0+1.4 e 0+1.4 / a round cup with a pointed roof inside
A918 / G W 0.9 M .04 .93 L .94 .93 L .07 .06 L .82 .06 h 1.02 .24 L 1.02 .40 C .76 .40 .54 .29 .39 .06 / like Latin Z with a small bowl on its foot
A919 / G M .08 .94 L .08 .06 M .08 .39 C .13 .68 .48 .94 1.02 .94 L 1.02 .21 O .85 .21 .17 .15 / a stem and an arch whose right leg ends in a small ring
A91A / G M .08 .94 L .08 .06 M .08 .39 C .13 .68 .48 .94 1.02 .94 L 1.02 -.16 v .75 -.28 / a stem and an arch whose right leg turns left below the line
A91B / G M .07 .94 L .07 .37 v .33 .06 h .58 .37 L .58 .64 v .83 .94 h 1.09 .64 L 1.09 .06 / a cup joined to an arch at its right
A91C / G W .85 M .07 .06 L .07 .64 v .32 .94 h .58 .64 L .58 .37 v .84 .06 h 1.09 .37 L 1.09 .94 M 1.09 .37 L 1.09 -.03 v .56 -.28 C .34 -.28 .18 -.24 .07 -.14 / an arch joined to a cup at its right, the right side going on into a tail below the line
A91D / G M .07 1.28 L .07 .44 v .55 .06 h 1.01 .44 L 1.01 .94 M .07 .93 L .44 .93 / a round cup whose left side rises high, with a short bar to the right
A91E / G W .85 M 1.01 .62 v .55 .94 h .08 .51 v .55 .06 h 1.01 .37 L 1.01 .00 v .55 -.28 C .35 -.28 .20 -.24 .09 -.14 b 0+2.5 / like a wide Latin C whose lower end goes on into a tail below the line
A91F / G W .85 M .07 .24 C .29 .46 .41 .68 .41 .93 L .28 .93 v .07 .68 L .07 .06 C .60 .06 .96 .37 1.01 .86 M 1.01 .94 L 1.01 -.16 v .74 -.28 / a narrow leaf at the left, a curve from its foot to a tall right stem that turns left below the line
A920 / G M .07 .54 L .07 .94 L .55 .53 L 1.02 .94 L 1.02 .44 v .55 .06 h .07 .22 / like Latin M whose right leg goes on into a round foot to the left
A921 / G M .07 1.18 v .55 1.34 h 1.02 .90 L 1.02 .06 L .07 .88 L .07 .06 / like Latin N whose right stem rises high and turns left over the letter
A922 / G W .85 M 1.01 .61 v .54 .94 C .24 .94 .08 .87 .08 .72 C .08 .57 .21 .51 .43 .51 b 0+1.5 M .43 .51 C .20 .51 .07 .43 .07 .28 C .07 .12 .24 .06 .54 .06 h 1.01 .38 e 0+1.5 / like Greek epsilon
A923 / G M .07 .94 L .07 .06 C .58 .06 .98 .41 1.02 .85 M 1.02 .94 L 1.02 .06 / two stems joined by a curve that climbs from the left foot to the right top
A924 / G M .08 .60 v .55 .94 h 1.02 .51 v .55 .06 C .30 .06 .17 .10 .09 .18 L .89 .78 / a round stroke from the upper left, its foot joined by a slanting stroke to the upper right
A925 / G W .85 O .55 .51 .47 .44 M .13 .73 S .55 .55 .97 .73 / a wide ring with a sagging bar near its top
A92E / G M .02 .46 S .63 .69 1.26 .46 / the hyphen: a shallow arch at mid height
A92F / G M .08 .93 L .08 .06 / the full stop: an upright stroke
""")
MARKS_ = {
    0xA926: ("top", "D 0 .1", "a vowel sign: a dot above"),
    0xA927: ("top", "M -.34 .2 L .34 .05", "a vowel sign: a bar above that slants down to the right"),
    0xA928: ("top", "M -.34 .05 L 0 .2 L .34 .05", "a vowel sign: a flat roof above"),
    0xA929: ("top", "M -.36 .3 v 0 .05 h .36 .3", "a vowel sign: a cup above"),
    0xA92A: ("top", "M -.36 .3 v 0 .05 h .36 .3 D 0 .28 1-3", "a vowel sign: a cup above with a dot inside"),
    0xA92B: ("bot", "D 0 -.1", "a tone sign: a dot below"),
    0xA92C: ("bot", "M -.2 -.05 L -.36 -.05 L -.36 -.1 v 0 -.27 h .36 -.1", "a tone sign: a cup below whose left end turns inward"),
    0xA92D: ("bot", "M -.2 -.05 L -.36 -.05 L -.36 -.1 v 0 -.27 h .36 -.1 D .03 -.1 .9-4", "a tone sign: a cup below whose left end turns inward, with a dot inside"),
}
ABOUT = "Kayah Li letters stand on the line and are as tall as capitals; a few have a tail below the line. Vowel signs sit above and tone signs below."
alphabet(globals(), FORMS, words=NOTES, bold=0.85, high=0.9, depth=0.35, marks=MARKS_, arms=(0xA903, 0xA905, 0xA908, 0xA909, 0xA912, 0xA918))
METRICS = (1010, -560)
_l = [chr(u) for u in FORMS]
_words = " ".join("".join(_l[(i * a + b) % len(_l)] for a, b in ((1, 0), (7, 3), (5, 1), (3, 2))[:2 + i % 3]) for i in range(len(_l)))
_m = [chr(u) for u in MARKS_]; _v = "ꤢꤣꤤꤥ"; _words += " " + " ".join(v + m + t for v in _v for m in ("", *_m[:5]) for t in ("", *_m[5:]) if m or t)
QA = dict(
    code="Kali", ocr=None, letters=[c for c in _l if c not in "ꥒᨙᨚ᜕᜴ߺᮂᮡᮦᮧ᮪ᤣᤤᤥᤦᤩᤫᤰᤱᤳᤴᤵᤶᤷᤸꯣꯤꯦꯧ꯬ꫫꫮꫯꫵᰤᰥᰦᰧᰨᰩᰪᰫᰴᰵꨯꨰꨳꨴꩍᯧᯪᯫᯬᯮ᯲᯳ꠣꠤꠧꢀꢁꢴꢵꢷꢸꢹꢺꢻꢼꢽꢾꢿꣀꣁꣂꣃ"], words=_words, ref="ꤍ", marks=_m, joined=False,
    trusted=["npm/noto-sans-kayah-li", "noto/NotoSansKayahLi-Regular.ttf"], pointed=_words, room=(-560, 1330))
ACCEPTED = {"a sharp corner in bold, drawn like the corners of Arbux Sans's Z, N and M": "꤁꤃꤆ꤗꤎꤐꤘꤠꤡ"}      # looked at zoomed in (qa_zoom.py)
