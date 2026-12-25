"""Arbux Osmanya: original drawings for the alphabet Osman Yusuf Kenadid made around 1920 for Somali. A labelled preview until native readers approve it.

Osmanya leans to the right, and many letters end in a tail that swings up (tools/alphabet.py). What every character must look like: docs/scripts/osmanya.txt.
"""
from alphabet import alphabet, table


def tail(x): return f"L{x} .28 C{x} .14 {x + .08:.2f} .06 {x + .18:.2f} .06 C{x + .32:.2f} .06 {x + .38:.2f} .20 {x + .38:.2f} .44"


FORMS, NOTES = table(f"""
10480 / G I .15 M.12 .94 C.32 .80 .62 .56 .62 .34 C.62 .16 .50 .06 .34 .06 C.18 .06 .06 .16 .06 .34 C.06 .56 .30 .80 .50 .94 / a tall ring whose ends cross at the top
10481 / G I .15 W.85 M.08 .94 L.08 .68 C.08 .58 .14 .53 .22 .53 C.31 .53 .37 .58 .37 .68 L.37 .94 M.37 .68 C.37 .58 .43 .53 .51 .53 C.60 .53 .66 .58 .66 .68 M.66 .94 L.66 .30 C.66 .14 .54 .06 .36 .06 C.20 .06 .10 .11 .10 .20 C.10 .30 .24 .34 .44 .34 L.86 .34 / two cups side by side; the right stem goes on down into a loop that crosses it
10482 / G I .15 O.20 .52 .14 .14 M.20 .66 L.52 .66 M.52 .94 {tail(.52)} / a small ring at the left, tied by a bar to a stem with a tail
10483 / G I .15 M.06 .94 L.06 .06 / a leaning stem
10484 / G I .15 M.06 .06 L.06 .94 L.28 .62 L.50 .94 {tail(.50)} / like Latin M with a tail
10485 / G I .15 M.06 .06 L.06 .66 C.06 .86 .16 .94 .30 .94 C.42 .94 .50 .88 .54 .78 M.06 .36 C.08 .50 .16 .56 .27 .56 C.40 .56 .46 .49 .46 .38 {tail(.46)} / a stem that hooks over at the top, with an arch at its middle that ends in a tail
10486 / G I .15 O.39 .5 .33 .44 / like Latin O
10487 / G I .15 M.02 .86 C.16 .97 .26 .88 .40 .88 L.60 .93 L.36 .06 / like the digit 7 with a wavy top
10488 / G I .15 M.06 .78 C.06 .90 .14 .94 .24 .94 C.36 .94 .43 .86 .43 .76 C.43 .60 .06 .56 .06 .30 C.06 .14 .18 .06 .34 .06 C.51 .06 .61 .16 .61 .32 C.61 .48 .50 .57 .32 .57 / a hook at the top that runs down into a ring at the foot
10489 / G I .15 O.32 .69 .26 .25 M.32 .44 C.12 .36 .16 .06 .40 .06 C.51 .06 .59 .12 .65 .22 / a ring at the top with a curl below it that swings up to the right
1048A / G I .15 M.02 .86 C.14 .93 .22 .94 .34 .94 L.34 .28 C.34 .13 .40 .06 .49 .06 C.60 .06 .64 .14 .64 .28 L.64 .44 L.86 .44 / a stem with a flag at the left of its top; the foot turns up and ends in a bar
1048B / G I .15 M.08 .94 L.08 .70 C.08 .58 .16 .53 .27 .53 C.40 .53 .48 .58 .48 .70 M.48 .94 L.48 .30 C.48 .14 .38 .06 .24 .06 C.11 .06 .03 .11 .03 .20 C.03 .30 .16 .34 .34 .34 L.70 .34 / a cup whose right stem goes on down into a loop that crosses it
1048C / G I .15 M.06 .06 C.10 .40 .42 .54 .42 .78 C.42 .88 .35 .94 .26 .94 C.17 .94 .10 .88 .10 .78 C.10 .58 .46 .56 .46 .28 C.46 .13 .54 .06 .64 .06 C.78 .06 .84 .20 .84 .44 / a small loop at the top on two legs; the right leg ends in a tail
1048D / G I .15 M.06 .94 L.06 .70 C.06 .56 .16 .50 .30 .50 L.44 .50 M.44 .94 {tail(.44)} / like the digit 4 with a round cup and a tail
1048E / G I .15 W.9 M.06 .80 C.08 .90 .16 .94 .24 .94 C.36 .94 .40 .82 .40 .70 L.36 .30 C.34 .14 .26 .06 .16 .06 C.06 .06 .02 .14 .04 .22 C.10 .42 .84 .42 .96 .72 C1.02 .86 .96 .94 .86 .94 C.74 .94 .68 .80 .68 .66 L.68 .28 C.68 .14 .74 .06 .84 .06 C.96 .06 1.04 .20 1.04 .44 / like a handwritten Latin H: two stems tied by a slanting stroke that loops at both ends
1048F / G I .15 M.08 .94 L.08 .78 C.08 .66 .16 .61 .27 .61 C.40 .61 .48 .66 .48 .78 M.48 .94 L.48 .06 M.06 .06 L.06 .16 C.06 .30 .14 .37 .27 .37 C.40 .37 .48 .31 .48 .20 / a stem at the right with a cup at its upper left and an arch at its lower left
10490 / G I .15 M.06 .06 L.06 .70 C.06 .86 .14 .94 .27 .94 C.41 .94 .48 .86 .48 .70 {tail(.48)} / a tall arch whose right leg ends in a tail
10491 / G I .15 M.08 .94 L.08 .56 C.14 .64 .24 .66 .32 .66 C.50 .66 .58 .52 .58 .36 C.58 .18 .48 .06 .32 .06 C.16 .06 .08 .14 .04 .26 / like the digit 5 without its top bar
10492 / G I .15 M.08 .74 C.10 .88 .20 .94 .34 .94 C.50 .94 .60 .86 .60 .74 C.60 .50 .06 .56 .06 .28 C.06 .12 .18 .06 .34 .06 C.50 .06 .60 .14 .62 .30 / like a mirrored S
10493 / G I .15 M.06 .94 L.06 .72 C.06 .60 .12 .54 .21 .54 C.31 .54 .37 .60 .37 .72 M.37 .94 L.37 .06 M.37 .38 C.39 .52 .46 .58 .54 .58 C.66 .58 .72 .50 .72 .38 {tail(.72)} / a cup at the left of a stem and an arch at its right that ends in a tail
10494 / G I .15 M.08 .94 L.08 .78 C.08 .62 .16 .56 .28 .56 C.42 .56 .50 .62 .50 .78 L.50 .94 M.28 .56 C.12 .50 .06 .42 .06 .30 C.06 .14 .18 .06 .34 .06 C.50 .06 .60 .14 .62 .32 / a cup standing on a C
10495 / G I .06 M.60 .45 C.57 .16 .46 .06 .30 .06 C.14 .06 .06 .14 .06 .26 C.06 .48 .42 .56 .42 .78 C.42 .88 .36 .94 .26 .94 C.16 .94 .10 .88 .10 .78 C.10 .62 .22 .52 .37 .43 / like the digit 8 opened at the lower right, with two short arms
10496 / G I .15 M.60 .80 C.54 .90 .46 .94 .34 .94 C.18 .94 .10 .86 .10 .74 C.10 .52 .58 .52 .58 .26 C.58 .12 .48 .06 .32 .06 C.20 .06 .10 .10 .04 .20 / like Latin S
10497 / G I .15 M.06 .94 L.06 .30 C.06 .13 .14 .06 .25 .06 C.40 .06 .46 .20 .46 .44 / a stem with a tail
10498 / G I .15 O.29 .69 .23 .25 M.52 .69 C.52 .30 .38 .06 .08 .08 / like the digit 9
10499 / G I .15 M.04 .78 C.08 .90 .14 .94 .22 .94 C.34 .94 .38 .84 .38 .72 L.38 .06 M.38 .36 C.40 .51 .47 .58 .56 .58 C.68 .58 .74 .50 .74 .38 {tail(.74)} / like Latin h whose stem hooks over to the left at the top and whose arch ends in a tail
1049A / G I .15 M.06 .78 C.10 .90 .18 .94 .28 .94 C.43 .94 .51 .85 .51 .70 L.51 .06 M.06 .06 L.06 .16 C.06 .32 .15 .40 .28 .40 C.42 .40 .51 .33 .51 .22 / a stem at the right that hooks over to the left, with a low arch at its left
1049B / G I .15 M.58 .74 C.54 .88 .46 .94 .32 .94 C.14 .94 .06 .84 .06 .67 C.06 .50 .14 .40 .28 .40 C.38 .40 .45 .44 .50 .54 L.50 .06 / a C with a short stem that drops from its lower end
1049C / G I .15 M.06 .94 L.06 .28 C.06 .12 .14 .06 .25 .06 C.37 .06 .45 .12 .45 .28 L.45 .94 M.45 .28 C.45 .12 .53 .06 .63 .06 C.78 .06 .84 .20 .84 .44 / like Latin w with a tail
1049D / G I .15 M.04 .78 C.08 .90 .14 .94 .22 .94 C.34 .94 .38 .84 .38 .72 L.38 .06 M.38 .36 C.40 .51 .46 .58 .54 .58 C.66 .58 .71 .50 .71 .38 L.71 .06 M.71 .36 C.73 .51 .79 .58 .87 .58 C.99 .58 1.04 .50 1.04 .38 {tail(1.04)} / the same as 𐒙 with a second arch
104A0 / G I .15 O.36 .5 .30 .44 / the digit 0: like Latin O
104A1 / G M.46 .92 C.28 .95 .22 .88 .22 .77 C.22 .56 .45 .52 .45 .30 C.45 .12 .32 .06 .03 .06 / the digit 1: like a narrow Latin S whose ends run flat
104A2 / G I .15 M.52 .80 C.48 .90 .40 .94 .29 .94 C.16 .94 .08 .86 .08 .75 C.08 .62 .17 .54 .36 .54 C.16 .54 .06 .44 .06 .30 C.06 .14 .16 .06 .32 .06 C.50 .06 .58 .18 .60 .42 / the digit 2: like the digit 3 facing the other way, its foot swinging up
104A3 / G M.02 .92 L.56 .94 M.20 .93 L.10 .06 M.14 .44 C.18 .56 .26 .60 .33 .60 C.45 .60 .48 .52 .48 .40 L.49 .24 C.50 .12 .58 .06 .76 .06 / the digit 3: like Latin h with a bar across the top and a short tail to the right
104A4 / G I .15 M.04 .94 C.20 .70 .66 .54 .66 .30 C.66 .14 .53 .06 .36 .06 C.19 .06 .06 .14 .06 .30 C.06 .54 .48 .70 .56 .94 / the digit 4: a ring at the foot whose ends cross and spread at the top
104A5 / G M.50 .42 C.47 .16 .38 .06 .26 .06 C.13 .06 .06 .13 .06 .24 C.06 .40 .16 .46 .15 .60 C.14 .68 .10 .70 .10 .80 C.10 .90 .17 .94 .26 .94 C.36 .94 .41 .87 .39 .77 C.37 .67 .28 .63 .16 .62 / the digit 5: like the digit 8 opened at the lower right
104A6 / G I .15 M.06 .94 L.06 .72 C.06 .59 .14 .53 .26 .53 C.39 .53 .47 .59 .47 .72 M.47 .94 L.47 .30 C.47 .14 .36 .06 .10 .06 / the digit 6: like Latin y with a round cup
104A7 / G I .15 M.06 .84 C.14 .92 .22 .94 .30 .94 C.50 .94 .62 .76 .62 .50 C.62 .24 .48 .06 .28 .06 C.18 .06 .10 .10 .04 .18 / the digit 7: like Latin C facing left
104A8 / G I .15 M.62 .80 C.56 .90 .48 .94 .38 .94 C.18 .94 .06 .76 .06 .50 C.06 .24 .18 .06 .38 .06 C.50 .06 .58 .10 .64 .20 / the digit 8: like Latin C
104A9 / G I .15 M.06 .94 L.06 .36 C.06 .16 .16 .06 .30 .06 C.44 .06 .54 .16 .54 .36 L.54 .94 / the digit 9: like Latin U
""")
ABOUT = "Osmanya letters stand on the line, are all the same height and lean to the right like handwriting. Many end in a tail that swings up at the right."
alphabet(globals(), FORMS, words=NOTES)
QA = dict(
    code="Osma", ocr=None, letters=[chr(u) for u in FORMS], words="𐒈𐒝𐒑𐒛𐒐𐒘 𐒖𐒍 𐒋𐒘𐒈𐒑𐒛𐒒𐒕𐒖 𐒚𐒒 𐒓𐒖𐒇𐒖 𐒊𐒙𐒇𐒘𐒈 𐒔𐒖𐒆𐒖𐒐 𐒌𐒗𐒐 𐒎𐒙𐒇𐒖𐒄 𐒉𐒖𐒂𐒖𐒏 𐒁𐒘𐒕𐒙 𐒃𐒖𐒁𐒘𐒇", ref="𐒆",
    trusted=["npm/noto-sans-osmanya", "freefont/FreeSans.ttf"], pointed="𐒖𐒍𐒖𐒂𐒖 𐒈𐒝𐒑𐒛𐒐𐒘𐒕𐒖 𐒓𐒖𐒇𐒖 𐒊𐒙𐒇𐒘𐒈 𐒎𐒙𐒇𐒖𐒄 𐒉𐒖𐒂𐒖𐒏 𐒁𐒘𐒕𐒙 𐒃𐒖𐒁𐒘𐒇 𐒔𐒖𐒆𐒖𐒐 𐒌𐒗𐒐 𐒡𐒢𐒣 𐒤𐒥𐒦 𐒧𐒨𐒩𐒠")
