"""Arbux Todhri: original drawings for Albanian, in the alphabet made in Elbasan in the 18th century. A preview until native readers approve it.

Tall loops, stems and triangles. Drawn with tools/alphabet.py. What every character must look like: docs/scripts/todhri.txt.
"""
from alphabet import alphabet, table

FORMS, NOTES = table("""
105C0 / G M .10 1.00 L .37 .04 L .65 .97 L .21 .75 / like Latin V with a slanting bar near the top
105C1 / G M .10 1.00 L .37 .04 L .65 .97 L .21 .75 M .61 .74 C .67 .63 .80 .59 .91 .59 C 1.00 .59 1.07 .63 1.10 .71 / like Latin V with a slanting bar near the top, and a hook at the right
105C2 / G M .11 .00 C .11 .63 .29 .97 .72 .97 C 1.15 .97 1.33 .63 1.33 .00 M .50 .92 L .72 .30 L .94 .92 / a wide arch with a letter V hanging in it
105C3 / G M .40 .55 C .51 .79 .56 1.03 .53 1.19 C .50 1.33 .39 1.35 .31 1.28 C .13 1.14 .09 .79 .09 .48 C .09 .20 .18 .03 .36 .03 C .51 .03 .60 .13 .60 .26 C .60 .44 .47 .55 .28 .55 L .10 .55 / a tall loop over a bowl, like a handwritten small b
105C4 / G M .43 .46 C .18 .44 .05 .63 .05 .90 C .05 1.17 .13 1.33 .28 1.33 C .39 1.33 .43 1.22 .43 1.06 L .43 .05 L .82 .05 / like the digit 9 with a straight stem and a foot to the right
105C5 / G M .60 .87 C .50 .95 .40 .97 .31 .97 C .13 .97 .05 .82 .05 .62 C .05 .36 .17 .24 .32 .24 C .45 .24 .55 .29 .61 .35 M .67 1.04 C .58 .71 .59 .40 .64 .08 C .69 -.21 .61 -.40 .37 -.40 / like Latin g with an open tail
105C6 / G M .05 .00 L .55 1.31 L 1.04 .00 / like the Greek capital lambda
105C7 / G M .07 1.00 L .67 -.00 L 1.29 1.00 M .07 -.00 L .67 1.00 L 1.29 -.00 / two letters X side by side that share their inner corners
105C8 / G M .09 1.33 L .09 .05 L .67 .05 L .67 .70 L .12 .12 / a tall stem with a triangle at its right foot
105C9 / G M .09 1.00 L .09 -.00 D .10 1.31 1.1 / like Latin i
105CA / G M .01 1.26 C .10 1.32 .17 1.32 .23 1.32 C .45 1.32 .55 1.18 .55 .94 C .55 .66 .43 .50 .17 -.00 M .05 .48 L .62 .35 / a big hook like the digit 7 with a slanting bar across its foot
105CB / G W 0.8 M .81 1.32 C .34 1.24 .09 .93 .09 .56 C .09 .21 .24 .04 .51 .04 C .77 .04 .96 .20 .96 .43 C .96 .64 .81 .75 .56 .75 C .58 .94 .70 1.10 .89 1.15 b 0.03+3 / like the digit 6 with a second hook inside the first
105CC / G M .09 1.33 L .09 -.00 M .09 .61 C .15 .70 .28 .74 .39 .74 C .59 .74 .70 .62 .70 .40 L .70 -.00 / like Latin h
105CD / G M .09 1.33 L .09 -.00 M .09 .61 C .15 .70 .28 .74 .39 .74 C .59 .74 .70 .62 .70 .40 L .70 -.00 M .09 .86 L .65 1.32 / like Latin h with a slanting stroke at the upper right
105CE / G M .09 1.33 L .09 -.00 e 0+1 M .09 .60 C .15 .69 .26 .70 .34 .70 C .51 .70 .60 .60 .60 .47 C .60 .33 .50 .24 .36 .24 C .61 .24 .75 .11 .75 -.07 C .75 -.29 .61 -.40 .39 -.40 C .20 -.40 .10 -.32 .12 -.16 / a tall stem joined to a letter like the digit 3 that goes below the line
105CF / G M .09 1.33 L .09 -.00 e 0+1 M .09 .60 C .15 .69 .26 .70 .34 .70 C .51 .70 .60 .60 .60 .47 C .60 .33 .50 .24 .36 .24 C .61 .24 .75 .11 .75 -.07 C .75 -.29 .61 -.40 .39 -.40 C .20 -.40 .10 -.32 .12 -.16 M .09 .87 L .66 1.32 / a tall stem joined to a letter like the digit 3 that goes below the line, with a slanting stroke at the upper right
105D0 / G M .76 .91 C .67 .96 .59 .98 .50 .98 C .23 .98 .09 .77 .09 .50 C .09 .20 .24 .03 .48 .03 C .59 .03 .67 .05 .76 .08 M .17 .68 L .66 .50 L .17 .31 / like Latin C with a triangle inside that points to the right
105D1 / G M .02 .91 C .10 .96 .18 .98 .28 .98 C .55 .98 .69 .77 .69 .50 C .69 .22 .55 .03 .29 .03 C .18 .03 .10 .05 .02 .08 M .62 .68 L .13 .50 L .61 .31 / like Latin C turned round, with a triangle inside that points to the left
105D2 / G M .09 1.00 L .09 -.00 / a plain stem
105D3 / G M .01 .97 C .32 .97 .49 .77 .49 .50 C .49 .22 .32 .04 .01 .04 / half a ring, open at the left
105D4 / G M .58 .97 C .26 .97 .09 .77 .09 .50 C .09 .22 .26 .04 .58 .04 / half a ring, open at the right
105D5 / G M .68 .99 L .68 -.45 M .68 .64 C .28 .64 .09 .53 .09 .34 C .09 .15 .28 .04 .68 .04 / like Latin q with a stem that starts higher
105D6 / G M .09 .99 L .09 -.45 M .60 .99 L .60 -.45 M .09 .65 L .60 .65 M .09 .34 L .60 .34 / like Latin H with two bars and long feet
105D7 / G M .67 1.33 L .67 .84 C .59 .88 .53 .88 .45 .88 C .23 .88 .09 .72 .09 .46 C .09 .18 .24 .03 .50 .03 C .69 .03 .78 .10 .78 .19 C .78 .27 .75 .31 .70 .33 / like Latin C with a stem at its upper right end
105D8 / G M .10 .99 L .36 .03 L .65 .99 / like Latin V
105D9 / G M .10 .99 L .36 .03 L .64 .97 L .21 .76 M .59 .78 C .83 .70 .94 .57 .94 .48 C .94 .40 .93 .35 .89 .31 / like Latin V with a slanting bar near the top, and an arch at the right
105DA / G O .48 .50 .43 .48 / like Latin O
105DB / G M .09 .99 L .09 .04 L .94 .04 L .94 .95 L .13 .12 / a stem joined to a tall triangle
105DC / G M .47 .97 C .21 .97 .09 .83 .09 .66 C .09 .44 .26 .31 .55 .30 C .86 .28 1.00 .15 1.00 -.04 C 1.00 -.27 .88 -.40 .62 -.40 M 1.00 1.00 L .09 -.42 / like Latin S with a slanting stroke through it
105DD / G M .13 1.00 L .13 .66 C .36 .64 .46 .57 .46 .47 C .46 .34 .28 .17 .05 -.01 / a short stem over a bow that opens to the left
105DE / G M .24 .97 L .24 .01 C .24 -.29 .20 -.40 .01 -.40 M .24 .97 L .37 .97 C .58 .97 .68 .87 .68 .68 C .68 .47 .56 .36 .32 .36 L .24 .36 / like Latin P with a tail to the left below the line
105DF / G M .10 .74 C .07 .88 .17 .97 .34 .97 C .50 .97 .59 .90 .59 .76 C .59 .49 .09 .49 .09 .26 C .09 .11 .20 .03 .36 .03 C .53 .03 .62 .11 .59 .28 / like Latin S turned round
105E0 / G M .05 .00 L .50 .68 C .61 .85 .65 .98 .65 1.07 C .65 1.21 .56 1.30 .45 1.30 C .34 1.30 .26 1.23 .26 1.09 C .26 .93 .34 .76 .42 .61 L .78 .00 / a loop on two legs, like a ribbon
105E1 / G M .05 .00 L .50 .68 C .61 .85 .65 .98 .65 1.07 C .65 1.21 .56 1.30 .45 1.30 C .34 1.30 .26 1.23 .26 1.09 C .26 .93 .34 .76 .42 .61 L .78 .02 M .84 .00 L .84 .72 C .84 1.04 .70 1.23 .45 1.30 / a loop on two legs, with a third line down the right side
105E2 / G M .43 .47 C .21 .44 .05 .61 .05 .91 C .05 1.17 .13 1.30 .28 1.30 C .39 1.30 .43 1.20 .43 1.04 L .43 .00 / like the digit 9 with a straight stem
105E3 / G M .18 1.10 C .12 1.22 .23 1.31 .43 1.31 C .62 1.31 .71 1.21 .71 1.05 C .71 .70 .29 .52 .29 .22 C .29 .10 .32 .02 .40 .02 C .48 .02 .51 .07 .51 .14 C .51 .32 .32 .48 .13 .48 C .07 .48 .04 .45 .02 .40 / like the digit 2 with a loop at its foot
105E4 / G O .49 .51 .43 .48 D .49 1.31 1.1 / like Latin O with a dot above
105E5 / G M .13 .59 C .34 .65 .51 .89 .51 1.11 C .51 1.24 .47 1.31 .39 1.31 C .20 1.31 .10 .98 .10 .62 C .10 .22 .20 .03 .42 .03 / a tall loop with a foot to the right, like a handwritten small l
105E6 / G M .01 .95 L .75 .95 L .12 -.44 M .37 .95 L .07 .60 L .51 .45 / like the digit 7 with a long stem and a triangle at its left
105E7 / G M .01 .95 L .75 .95 L .10 .05 L .81 .05 M .34 .95 L .07 .60 L .47 .46 / like Latin Z with a triangle at its left
105E8 / G M .60 .87 C .50 .95 .40 .98 .31 .98 C .13 .98 .05 .83 .05 .62 C .05 .37 .17 .24 .32 .24 C .45 .24 .55 .29 .61 .35 M .67 1.04 C .58 .71 .59 .40 .64 .11 C .70 -.22 .61 -.40 .40 -.40 C .29 -.40 .24 -.33 .24 -.22 C .24 -.05 .40 .08 .59 .22 / like Latin g with a loop for a tail
105E9 / G M .60 .87 C .50 .95 .40 .98 .31 .98 C .13 .98 .05 .83 .05 .62 C .05 .37 .17 .24 .32 .24 C .45 .24 .55 .29 .61 .35 M .67 1.04 C .58 .71 .59 .40 .64 .11 C .70 -.22 .61 -.40 .40 -.40 C .29 -.40 .24 -.33 .24 -.22 C .24 -.03 .47 .13 .67 .27 C .91 .46 1.04 .68 1.04 .89 C 1.04 1.00 1.00 1.06 .94 1.06 C .89 1.06 .86 1.02 .85 .97 e 0+2 / like Latin g with a loop for a tail that goes on up to the right
105EA / G M .54 1.33 L .54 .41 C .54 .17 .43 .03 .28 .03 C .15 .03 .05 .12 .05 .26 C .05 .45 .21 .56 .42 .56 C .70 .56 .86 .41 .86 .18 C .86 -.01 .75 -.12 .59 -.20 / like Latin d whose bowl goes on to the right as a hook below the line
105EB / G M .54 1.33 L .54 .41 C .54 .17 .43 .03 .28 .03 C .15 .03 .05 .12 .05 .26 C .05 .45 .21 .56 .42 .56 C .70 .56 .86 .41 .86 .18 C .86 -.01 .75 -.12 .59 -.20 M .15 1.33 L .15 .48 / two stems on a ring that goes on to the right as a hook below the line
105EC / G W 0.3 M .39 1.30 C .20 1.30 .10 1.21 .10 1.09 C .10 .94 .20 .86 .32 .86 L .32 .05 C .53 .37 .86 .69 .84 1.01 C .83 1.12 .80 1.17 .74 1.17 C .69 1.17 .66 1.13 .66 1.07 C .66 .99 .74 .94 .85 .94 C 1.00 .94 1.13 1.01 1.17 1.13 / like Latin v with a hook at the upper left and a small loop at the upper right
105ED / G M .05 -.01 L .48 .80 C .56 .94 .62 1.05 .62 1.17 C .62 1.26 .55 1.31 .45 1.31 C .35 1.31 .28 1.24 .28 1.13 C .28 .80 .80 .85 .80 .37 C .80 .15 .69 .03 .48 .03 C .24 .03 .10 .15 .07 .39 / a loop whose ends cross, the right one turning round into a bowl
105EE / G M .10 1.33 L .55 .04 L .99 1.33 M .24 .96 L .61 1.28 L .89 .99 / like Latin V with a roof inside
105EF / G M .80 1.28 L .17 1.28 L .17 .86 C .26 .90 .34 .91 .42 .91 C .66 .91 .78 .74 .78 .48 C .78 .20 .64 .04 .40 .04 C .20 .04 .07 .14 .09 .34 / like the digit 5
105F0 / G O .38 .76 .29 .22 O .40 .29 .32 .25 / like the digit 8
105F1 / G M .14 1.33 L .77 .00 M .78 1.33 L .05 .00 / like Latin X
105F2 / G M .09 1.00 L .09 .05 L .94 .05 M .13 .12 L .94 .95 L .94 -.05 C .94 -.30 .77 -.46 .48 -.46 C .24 -.46 .12 -.35 .13 -.13 e 0+1 / a stem joined to a tall triangle whose right side ends in a tail below the line
105F3 / G M .11 1.00 C .11 .36 .29 .03 .72 .03 C 1.15 .03 1.33 .36 1.33 1.00 M .50 .08 L .72 .70 L .94 .08 / a wide bowl with a letter V turned over in it
""")
ABOUT = "Todhri letters are drawn like handwriting: most are as tall as capitals, some rise higher and some go below the line."
alphabet(globals(), FORMS, words=NOTES, bold=0.85, high=0.86, depth=0.35, pairs=lambda a, b: a not in (0x105C1, 0x105C2, 0x105CC, 0x105CD, 0x105D4, 0x105DB, 0x105D9, 0x105E7, 0x105F3) and b not in (0x105D3, 0x105DF))
METRICS = (1010, -410)
_l = [chr(u) for u in FORMS]
_words = " ".join("".join(_l[(i * a + b) % len(_l)] for a, b in ((1, 0), (7, 3), (5, 1), (3, 2))[:2 + i % 3]) for i in range(len(_l)))
QA = dict(
    code="Todr", ocr=None, letters=[c for c in _l if c not in "ꥒᨙᨚ᜕᜴ߺᮂᮡᮦᮧ᮪ᤣᤤᤥᤦᤩᤫᤰᤱᤳᤴᤵᤶᤷᤸꯣꯤꯦꯧ꯬ꫫꫮꫯꫵᰤᰥᰦᰧᰨᰩᰪᰫᰴᰵꨯꨰꨳꨴꩍᯧᯪᯫᯬᯮ᯲᯳ꠣꠤꠧꢀꢁꢴꢵꢷꢸꢹꢺꢻꢼꢽꢾꢿꣀꣁꣂꣃ𑶊𑶋𑶌𑶍𑶎𑶓𑶔𑶖𑵆𑴱𑴲𑴳𑴴𑴵𑴶𑴺𑴼𑴽𑴿𑵀𑵁𑵃𑵄𑵇𑄬𑅅𑅆"], words=_words, ref="𐗚",
    trusted=["npm/noto-serif-todhri"], pointed=_words, room=(-560, 1330))
ACCEPTED = {"a sharp corner in bold, drawn like the corners of Arbux Sans's Z, N and M": "𐗈𐗙𐗛𐗦𐗧𐗬𐗯𐗲", "where two strokes meet": "𐗗𐗡𐗮"}      # looked at zoomed in (qa_zoom.py)
