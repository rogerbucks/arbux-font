"""Arbux Meroitic Cursive: original drawings for Meroitic, the language of the kingdom of Kush in ancient Sudan. A preview until specialists approve it.

Quick leaning pen strokes and small hooks. Drawn with tools/alphabet.py. What every character must look like: docs/scripts/meroiticcursive.txt.
"""
from alphabet import alphabet, table

SCRIPT = dict(tag="merc", lang="xmr-Merc", name="Meroitic Cursive", rtl=True)
GALLERY = ("Africa", "Meroitic, the language of ancient Kush in Sudan", None)
FORMS, NOTES = table("""
109A0 / G M .61 .93 C .31 .98 .15 .87 .15 .72 C .15 .55 .35 .48 .55 .47 C .55 .41 .55 .36 .55 .33 C .54 .13 .37 .02 .03 .03 M .80 .89 C .92 .98 1.18 1.00 1.18 .73 C 1.18 .48 .92 .24 .75 .06 C 1.00 .02 1.08 -.10 1.38 -.10 / like the digits 5 and 2 side by side
109A1 / G M .64 .93 C .31 .98 .15 .87 .15 .72 C .15 .55 .35 .48 .55 .47 C .56 .41 .55 .36 .55 .33 C .54 .13 .37 .02 .02 .03 / like Latin S or the digit 5
109A2 / G M .16 .98 C .15 .77 .10 .64 .05 .54 L .83 .55 M .62 1.13 L .36 -.10 / like the digit 4
109A3 / G M .25 .98 L .05 .01 / a leaning stroke
109A4 / G M .25 .98 L .05 .01 M .57 .98 L .36 .01 M .89 .98 L .68 .01 / three leaning strokes
109A5 / G M .25 1.08 C .42 .99 .42 .81 .34 .69 C .20 .56 .06 .44 .06 .28 C .06 .13 .17 .05 .32 .05 C .48 .05 .58 .16 .58 .35 C .58 .52 .49 .61 .34 .69 / like Latin b with a bent top: a ring below a short hook
109A6 / G M .25 .92 L .05 .05 C .17 .18 .29 .18 .40 .33 C .51 .48 .57 .64 .68 .92 / like Latin v whose right side is a wavy stroke
109A7 / G M .52 1.03 C .42 .87 .28 .79 .11 .73 C .26 .70 .35 .65 .35 .53 C .35 .38 .22 .24 .05 .16 C .25 .13 .37 -.10 .68 -.09 / a zigzag like the digit 3 turned round, with a foot to the right
109A8 / G M .41 1.04 C .43 .58 .38 .12 .02 -.08 M .17 .55 L .36 .51 / a long bow down to the left, with a short bar at its left
109A9 / G M .05 -.10 L .22 .65 C .26 .87 .34 .95 .46 .95 C .60 .95 .65 .87 .65 .79 C .65 .65 .55 .58 .42 .53 C .57 .50 .65 .45 .65 .35 C .65 .21 .51 .10 .34 .04 C .50 .01 .60 -.19 .92 -.19 / like the German letter ß with a foot to the right
109AA / G M .02 .12 C .23 .25 .43 .56 .58 .88 L .31 .92 C .37 .50 .54 .07 .94 -.14 / two crossing legs under a small triangle, like a ribbon
109AB / G M .11 .82 C .03 .50 .05 .35 .23 .35 C .42 .35 .48 .56 .52 .82 C .45 .50 .49 .35 .66 .35 C .85 .35 .89 .56 .93 .82 / like Latin w
109AC / G M .18 .92 L .05 .55 L .37 .57 L .07 -.02 / a flash of lightning
109AD / G M .86 .70 C .58 .62 .31 .64 .05 .66 C .06 .35 .11 .13 .32 .07 C .55 .02 .75 .08 1.00 .16 / a square bowl open at the right
109AE / G M .24 1.03 C .34 .90 .43 .79 .55 .73 C .37 .72 .29 .64 .29 .50 C .29 .33 .42 .19 .58 .14 C .37 .10 .28 -.13 .01 -.17 / a wavy stroke with two points to the right
109AF / G M .22 .94 C .46 .93 .60 .85 .60 .73 C .60 .62 .49 .56 .32 .54 C .48 .52 .55 .44 .55 .33 C .55 .12 .34 -.04 .01 -.12 / like the digit 3
109B0 / G M .43 .55 C .35 .54 .26 .53 .18 .53 C .09 .53 .05 .56 .05 .64 C .05 .75 .09 .92 .17 .95 C .28 .98 .40 .98 .55 .97 L .35 .00 / like the digit 9 with square corners
109B1 / G M .05 .76 C .08 .42 .14 .21 .20 .05 C .43 .16 .60 .50 .73 1.07 M .96 .98 L .74 .00 M 1.28 .98 L 1.05 .00 / like Latin v with two leaning strokes at its right
109B2 / G M .08 .94 C .32 .93 .47 .85 .47 .73 C .47 .62 .36 .56 .19 .54 C .35 .52 .42 .44 .42 .33 C .42 .18 .23 .07 .05 .02 C .31 -.04 .48 -.25 .75 -.25 / like the digit 3 with a foot to the right
109B3 / G M .25 .98 L .05 .00 M .60 1.04 C .68 .58 .52 .05 .22 -.09 M .42 .55 L .55 .52 / a leaning stroke beside a long bow with a short bar at its left
109B4 / G M .24 .99 L .12 .54 L .55 .59 C .51 .27 .26 -.07 .02 -.23 D .16 .28 1 / a hooked stroke that swings to the left below the line, with a dot inside
109B5 / G M .25 .98 L .05 .01 M .67 .98 L .52 .30 L .74 .30 L .58 -.13 M .37 .58 L 1.12 .58 / a leaning stroke beside a zigzag with a bar across it
109B6 / G M .48 .59 C .23 .67 .06 .56 .06 .36 C .06 .16 .29 .11 .52 .11 C .75 .11 1.00 .19 1.22 .31 D .51 -.16 1.05 / a wide bowl open at the right, with a dot below
109B7 / G M .02 .12 C .25 .27 .43 .58 .58 .88 L .31 .93 C .35 .58 .45 .30 .57 .30 C .65 .30 .74 .39 .87 .51 / two crossing legs under a small triangle, the right one turned up
109BC / G D .08 .89 1.25 D .56 .89 1.25 D 1.04 .89 1.25 D 1.52 .89 1.25 D 1.99 .89 1.25 D 1.04 .49 1.25 D 1.52 .49 1.25 D 1.99 .49 1.25 D 1.04 .09 1.25 D 1.52 .09 1.25 D 1.99 .09 1.25 / the fraction eleven twelfths: eleven dots, a row of five over two rows of three
109BD / G W .4 M .02 1.43 C .05 1.05 .55 1.05 .58 1.43 D .30 1.42 .9 / the fraction one half: a small cup above with a dot in it
109BE / G M .08 1.07 C .17 .65 .17 .30 .04 -.02 M .40 1.08 C .52 .98 .52 .87 .49 .79 C .45 .67 .34 .62 .17 .63 / the sign for man: like Latin p with an open bowl
109BF / G M .01 .90 C .15 1.02 .28 1.12 .44 1.21 M .22 .87-1.5 L .22 .00 M .66 .55 C .51 .41 .51 .27 .51 .25 C .52 .12 .63 .05 .75 .05 C 1.00 .05 1.22 .27 1.22 .39 C 1.20 .45 1.06 .43 .83 .42 / the sign for the god Amun: a stem under a slanting bar, beside a round curl
109C0 / G M .05 1.07 L .05 -.01 / the number one: a plain stem
109C1 / G M .05 1.07 L .05 -.01 M .33 1.07 L .33 -.01 / the number two: two stems
109C2 / G M .05 1.07 L .05 -.01 M .33 1.07 L .33 -.01 M .61 1.07 L .61 -.01 / the number three: three stems
109C3 / G M .05 1.07 L .05 -.01 M .33 1.07 L .33 -.01 M .61 1.07 L .61 -.01 M .88 1.07 L .88 -.01 / the number four: four stems
109C4 / G M .02 .95 C .17 1.05 .26 1.04 .31 1.03 C .43 .99 .44 .88 .42 .79 C .38 .67 .28 .62 .22 .58 L .69 -.01 / the number five: a hook on a stroke that falls to the right
109C5 / G W .7 M .02 .78 L .35 .96 M .04 .55 L .51 .77 M .63 .56 L .15 .33 C .48 .35 .80 .18 1.10 -.05 / the number six: three slanting strokes over a tail to the right
109C6 / G M .02 .20 C .26 .39 .48 .59 .61 .84 M .51 .62 C .66 .65 .74 .59 .74 .48 C .74 .36 .66 .30 .55 .28 L 1.89 .05 / the number seven: a slanting stroke with a small bow and a long tail to the right
109C7 / G M .02 .10 L .51 .61 C .58 .68 .61 .76 .60 .88 M .23 -.02 L .74 .50 C .83 .61 .85 .72 .83 .88 / the number eight: two slanting strokes, bent up at the top
109C8 / G M .02 1.01 C .23 1.05 .35 1.01 .35 .85 C .35 .72 .25 .67 .05 .68 L .05 -.02 / the number nine: like Latin P with an open bowl
109C9 / G M .01 .35 L 1.91 .48 L 1.55 .03 / the number ten: a long bar that turns back down to the left
109CA / G M .01 .35 L 2.02 .49 M 1.14 .42 L .79 -.02 / the number twenty: a long bar with a short slanting stroke below
109CB / G M .02 .92 L 1.28 -.12 M 1.12 .86 L .02 .00 / the number thirty: a wide letter X
109CC / G M .01 .05 L 2.28 .05 M .78 .42 C .98 .38 1.06 .24 1.06 .05 M 1.50 .42 C 1.31 .38 1.23 .24 1.23 .05 / the number forty: a long bar with two small sprouts that curl apart
109CD / G M .09 .72 C .29 .74 .42 .73 .42 .70 C .40 .61 .32 .56 .24 .52 C .32 .52 .38 .48 .36 .42 C .34 .33 .20 .30 .05 .27 L 1.88 .01 C 1.91 -.05 1.69 -.12 1.18 -.15 / the number fifty: like the digit 3 with a long tail that turns back
109CE / G M .01 .16 C .54 .07 1.08 .05 1.62 .05 C 1.83 .05 1.89 .19 1.98 .45 M 2.25 .42 L 2.06 .02 L 2.23 -.13 / the number sixty: a long bar that turns up at the right, beside a small angle
109CF / G M .02 -.39 L .38 -.05 C .51 .05 .63 .08 .78 .08 C 1.08 .08 1.38 .04 1.69 .04 C 1.94 .04 2.03 .15 2.03 .30 C 2.03 .47 1.89 .55 1.52 .54 M 1.44 .02 L 1.31 -.35 / the number seventy: a long bar that curls back over itself, with a short leg
109D2 / G M .00 -.06 C .20 .05 .38 .08 .58 .08 C 1.00 .08 1.38 .05 1.77 .05 C 2.06 .05 2.22 .32 2.33 .65 / the number one hundred: a long bar that turns up at the right
109D3 / G M .00 -.06 C .20 .05 .38 .08 .58 .08 C 1.00 .08 1.38 .05 1.77 .05 C 2.06 .05 2.22 .32 2.33 .65 M 2.01 .62 C 1.95 .42 2.00 .37 2.08 .37 C 2.18 .37 2.25 .45 2.28 .51 / the number two hundred: a long bar that turns up at the right, with one small cup beside the turn
109D4 / G M .00 -.06 C .20 .05 .38 .08 .58 .08 C 1.00 .08 1.38 .05 1.77 .05 C 2.06 .05 2.22 .32 2.33 .65 M 1.69 .62 C 1.64 .42 1.68 .37 1.76 .37 C 1.89 .37 1.97 .48 2.01 .62 C 1.95 .42 2.00 .37 2.08 .37 C 2.18 .37 2.25 .45 2.28 .51 / the number three hundred: a long bar that turns up at the right, with two small cups beside the turn
109D5 / G M .00 -.06 C .20 .05 .38 .08 .58 .08 C 1.00 .08 1.38 .05 1.77 .05 C 2.06 .05 2.22 .32 2.33 .65 M 1.38 .62 C 1.32 .42 1.37 .37 1.45 .37 C 1.58 .37 1.65 .48 1.69 .62 C 1.64 .42 1.68 .37 1.76 .37 C 1.89 .37 1.97 .48 2.01 .62 C 1.95 .42 2.00 .37 2.08 .37 C 2.18 .37 2.25 .45 2.28 .51 / the number four hundred: a long bar that turns up at the right, with three small cups beside the turn
109D6 / G W .45 M .00 -.06 C .20 .05 .38 .08 .58 .08 C 1.00 .08 1.38 .05 1.77 .05 C 2.06 .05 2.22 .32 2.33 .65 M 1.11 .65 C 1.17 .71 1.37 .72 1.36 .57 C 1.35 .48 1.27 .44 1.19 .43 L 1.82 .31 / the number five hundred: a long bar that turns up at the right, with a small number five over it
109D7 / G W .45 M .00 -.06 C .20 .05 .38 .08 .58 .08 C 1.00 .08 1.38 .05 1.77 .05 C 2.06 .05 2.22 .32 2.33 .65 M 1.03 .61 L 1.28 .83 M 1.13 .45 L 1.43 .70 M 1.57 .59 L 1.25 .30 C 1.51 .34 1.69 .33 1.89 .29 / the number six hundred: a long bar that turns up at the right, with a small number six over it
109D8 / G W .45 M .00 -.06 C .20 .05 .38 .08 .58 .08 C 1.00 .08 1.38 .05 1.77 .05 C 2.06 .05 2.22 .32 2.33 .65 M .89 .38 C 1.06 .52 1.21 .65 1.28 .82 M 1.21 .69 C 1.44 .71 1.46 .61 1.42 .51 C 1.39 .43 1.31 .40 1.22 .39 L 1.88 .28 / the number seven hundred: a long bar that turns up at the right, with a small number seven over it
109D9 / G W .45 M .00 -.06 C .20 .05 .38 .08 .58 .08 C 1.00 .08 1.38 .05 1.77 .05 C 2.06 .05 2.22 .32 2.33 .65 M 1.46 .38 L 1.70 .60 C 1.76 .67 1.77 .72 1.76 .80 M 1.67 .26 L 1.91 .51 C 1.99 .60 2.00 .68 1.99 .80 / the number eight hundred: a long bar that turns up at the right, with a small number eight over it
109DA / G W .45 M .00 -.06 C .20 .05 .38 .08 .58 .08 C 1.00 .08 1.38 .05 1.77 .05 C 2.06 .05 2.22 .32 2.33 .65 M 1.57 .80 C 1.71 .84 1.76 .78 1.75 .70 C 1.75 .59 1.68 .57 1.56 .58 L 1.56 .28 / the number nine hundred: a long bar that turns up at the right, with a small number nine over it
109DB / G M .00 -.06 C .20 .05 .38 .08 .58 .08 C 1.00 .08 1.54 .05 1.88 .05 C 2.11 .05 2.25 .12 2.25 .25 C 2.25 .38 2.11 .42 1.88 .42 C 1.88 .65 2.20 .58 2.18 .73 C 2.17 .82 2.00 .82 1.74 .82 M 1.87 .04 L 1.74 -.35 / the number one thousand: a long bar whose right end winds up like the digit 3, with one short stroke below
109DC / G M .00 -.06 C .20 .05 .38 .08 .58 .08 C 1.00 .08 1.54 .05 1.88 .05 C 2.11 .05 2.25 .12 2.25 .25 C 2.25 .38 2.11 .42 1.88 .42 C 1.88 .65 2.20 .58 2.18 .73 C 2.17 .82 2.00 .82 1.74 .82 M 1.52 .04 L 1.38 -.35 M 1.87 .04 L 1.74 -.35 / the number two thousand: a long bar whose right end winds up like the digit 3, with two short strokes below
109DD / G M .00 -.06 C .20 .05 .38 .08 .58 .08 C 1.00 .08 1.54 .05 1.88 .05 C 2.11 .05 2.25 .12 2.25 .25 C 2.25 .38 2.11 .42 1.88 .42 C 1.88 .65 2.20 .58 2.18 .73 C 2.17 .82 2.00 .82 1.74 .82 M 1.16 .04 L 1.03 -.35 M 1.52 .04 L 1.38 -.35 M 1.87 .04 L 1.74 -.35 / the number three thousand: a long bar whose right end winds up like the digit 3, with three short strokes below
109DE / G M .00 -.06 C .20 .05 .38 .08 .58 .08 C 1.00 .08 1.54 .05 1.88 .05 C 2.11 .05 2.25 .12 2.25 .25 C 2.25 .38 2.11 .42 1.88 .42 C 1.88 .65 2.20 .58 2.18 .73 C 2.17 .82 2.00 .82 1.74 .82 M .81 .04 L .68 -.35 M 1.16 .04 L 1.03 -.35 M 1.52 .04 L 1.38 -.35 M 1.87 .04 L 1.74 -.35 / the number four thousand: a long bar whose right end winds up like the digit 3, with four short strokes below
109DF / G W .45 M .00 -.06 C .20 .05 .38 .08 .58 .08 C 1.00 .08 1.54 .05 1.88 .05 C 2.11 .05 2.25 .12 2.25 .25 C 2.25 .38 2.11 .42 1.88 .42 C 1.88 .65 2.20 .58 2.18 .73 C 2.17 .82 2.00 .82 1.74 .82 M 1.44 -.19 C 1.50 -.13 1.71 -.12 1.69 -.27 C 1.68 -.35 1.60 -.39 1.52 -.41 L 2.15 -.53 / the number five thousand: a long bar whose right end winds up like the digit 3, with a small number five below
109E0 / G W .45 M .00 -.06 C .20 .05 .38 .08 .58 .08 C 1.00 .08 1.54 .05 1.88 .05 C 2.11 .05 2.25 .12 2.25 .25 C 2.25 .38 2.11 .42 1.88 .42 C 1.88 .65 2.20 .58 2.18 .73 C 2.17 .82 2.00 .82 1.74 .82 M 1.23 -.33 L 1.48 -.11 M 1.33 -.49 L 1.63 -.24 M 1.77 -.35 L 1.45 -.64 C 1.71 -.59 1.89 -.61 2.09 -.65 / the number six thousand: a long bar whose right end winds up like the digit 3, with a small number six below
109E1 / G W .45 M .00 -.06 C .20 .05 .38 .08 .58 .08 C 1.00 .08 1.54 .05 1.88 .05 C 2.11 .05 2.25 .12 2.25 .25 C 2.25 .38 2.11 .42 1.88 .42 C 1.88 .65 2.20 .58 2.18 .73 C 2.17 .82 2.00 .82 1.74 .82 M 1.23 -.54 C 1.40 -.40 1.55 -.26 1.62 -.10 M 1.55 -.22 C 1.78 -.21 1.80 -.31 1.76 -.41 C 1.73 -.49 1.65 -.51 1.56 -.52 L 2.22 -.64 / the number seven thousand: a long bar whose right end winds up like the digit 3, with a small number seven below
109E2 / G W .45 M .00 -.06 C .20 .05 .38 .08 .58 .08 C 1.00 .08 1.54 .05 1.88 .05 C 2.11 .05 2.25 .12 2.25 .25 C 2.25 .38 2.11 .42 1.88 .42 C 1.88 .65 2.20 .58 2.18 .73 C 2.17 .82 2.00 .82 1.74 .82 M 2.12 -.28 L 2.36 -.05 C 2.42 .01 2.43 .06 2.42 .14 M 2.33 -.39 L 2.58 -.15 C 2.66 -.05 2.66 .03 2.65 .14 / the number eight thousand: a long bar whose right end winds up like the digit 3, with a small number eight below
109E3 / G W .45 M .00 -.06 C .20 .05 .38 .08 .58 .08 C 1.00 .08 1.54 .05 1.88 .05 C 2.11 .05 2.25 .12 2.25 .25 C 2.25 .38 2.11 .42 1.88 .42 C 1.88 .65 2.20 .58 2.18 .73 C 2.17 .82 2.00 .82 1.74 .82 M 2.46 .12 C 2.61 .16 2.66 .10 2.65 .02 C 2.64 -.09 2.57 -.10 2.45 -.10 L 2.45 -.40 / the number nine thousand: a long bar whose right end winds up like the digit 3, with a small number nine below
109E4 / G M .02 .76 C .22 .85 .45 .85 .45 .66 C .45 .48 .28 .45 .13 .35 L .13 .05 L 1.95 .05 M .55 .04 L .55 -.35 / the number ten thousand: a hook on a stem over a long bar, with one short stroke below
109E5 / G M .02 .76 C .22 .85 .45 .85 .45 .66 C .45 .48 .28 .45 .13 .35 L .13 .05 L 1.95 .05 M .55 .04 L .55 -.35 M .83 .04 L .83 -.35 / the number twenty thousand: a hook on a stem over a long bar, with two short strokes below
109E6 / G M .02 .76 C .22 .85 .45 .85 .45 .66 C .45 .48 .28 .45 .13 .35 L .13 .05 L 1.95 .05 M .55 .04 L .55 -.35 M .83 .04 L .83 -.35 M 1.11 .04 L 1.11 -.35 / the number thirty thousand: a hook on a stem over a long bar, with three short strokes below
109E7 / G M .02 .76 C .22 .85 .45 .85 .45 .66 C .45 .48 .28 .45 .13 .35 L .13 .05 L 1.95 .05 M .55 .04 L .55 -.35 M .83 .04 L .83 -.35 M 1.11 .04 L 1.11 -.35 M 1.38 .04 L 1.38 -.35 / the number forty thousand: a hook on a stem over a long bar, with four short strokes below
109E8 / G W .45 M .02 .76 C .22 .85 .45 .85 .45 .66 C .45 .48 .28 .45 .13 .35 L .13 .05 L 1.95 .05 M .46 -.20 C .53 -.14 .73 -.13 .71 -.28 C .70 -.36 .62 -.40 .54 -.42 L 1.17 -.54 / the number fifty thousand: a hook on a stem over a long bar, with a small number five below
109E9 / G W .45 M .02 .76 C .22 .85 .45 .85 .45 .66 C .45 .48 .28 .45 .13 .35 L .13 .05 L 1.95 .05 M .36 -.36 L .61 -.14 M .49 -.54 L .78 -.29 M .95 -.38 L .62 -.69 C .89 -.64 1.06 -.66 1.27 -.70 / the number sixty thousand: a hook on a stem over a long bar, with a small number six below
109EA / G W .45 M .02 .76 C .22 .85 .45 .85 .45 .66 C .45 .48 .28 .45 .13 .35 L .13 .05 L 1.95 .05 M .26 -.55 C .43 -.40 .58 -.27 .65 -.11 M .58 -.23 C .81 -.21 .83 -.31 .79 -.41 C .76 -.50 .68 -.52 .59 -.53 L 1.25 -.65 / the number seventy thousand: a hook on a stem over a long bar, with a small number seven below
109EB / G W .45 M .02 .76 C .22 .85 .45 .85 .45 .66 C .45 .48 .28 .45 .13 .35 L .13 .05 L 1.95 .05 M .35 -.55 L .59 -.32 C .65 -.26 .66 -.21 .65 -.13 M .56 -.66 L .81 -.42 C .89 -.32 .89 -.24 .88 -.13 / the number eighty thousand: a hook on a stem over a long bar, with a small number eight below
109EC / G W .45 M .02 .76 C .22 .85 .45 .85 .45 .66 C .45 .48 .28 .45 .13 .35 L .13 .05 L 1.95 .05 M .49 -.15 C .64 -.11 .69 -.17 .68 -.25 C .67 -.36 .61 -.37 .48 -.36 L .48 -.67 / the number ninety thousand: a hook on a stem over a long bar, with a small number nine below
109ED / G M .42 .85 L .05 .64 L .34 .42 L .05 .15 C .17 .02 .54 .05 .77 .06 C 1.08 .07 1.31 .08 1.58 .08 C 1.82 .08 1.97 .02 2.15 -.06 M .58 .04 L .58 -.35 / the number one hundred thousand: a zigzag over a long bar, with one short stroke below
109EE / G M .42 .85 L .05 .64 L .34 .42 L .05 .15 C .17 .02 .54 .05 .77 .06 C 1.08 .07 1.31 .08 1.58 .08 C 1.82 .08 1.97 .02 2.15 -.06 M .58 .04 L .58 -.35 M .86 .04 L .86 -.35 / the number two hundred thousand: a zigzag over a long bar, with two short strokes below
109EF / G M .42 .85 L .05 .64 L .34 .42 L .05 .15 C .17 .02 .54 .05 .77 .06 C 1.08 .07 1.31 .08 1.58 .08 C 1.82 .08 1.97 .02 2.15 -.06 M .58 .04 L .58 -.35 M .86 .04 L .86 -.35 M 1.14 .04 L 1.14 -.35 / the number three hundred thousand: a zigzag over a long bar, with three short strokes below
109F0 / G M .42 .85 L .05 .64 L .34 .42 L .05 .15 C .17 .02 .54 .05 .77 .06 C 1.08 .07 1.31 .08 1.58 .08 C 1.82 .08 1.97 .02 2.15 -.06 M .58 .04 L .58 -.35 M .86 .04 L .86 -.35 M 1.14 .04 L 1.14 -.35 M 1.42 .04 L 1.42 -.35 / the number four hundred thousand: a zigzag over a long bar, with four short strokes below
109F1 / G W .45 M .42 .85 L .05 .64 L .34 .42 L .05 .15 C .17 .02 .54 .05 .77 .06 C 1.08 .07 1.31 .08 1.58 .08 C 1.82 .08 1.97 .02 2.15 -.06 M .46 -.20 C .53 -.14 .73 -.13 .71 -.28 C .70 -.36 .62 -.40 .54 -.42 L 1.17 -.54 / the number five hundred thousand: a zigzag over a long bar, with a small number five below
109F2 / G W .45 M .42 .85 L .05 .64 L .34 .42 L .05 .15 C .17 .02 .54 .05 .77 .06 C 1.08 .07 1.31 .08 1.58 .08 C 1.82 .08 1.97 .02 2.15 -.06 M .38 -.33 L .63 -.11 M .49 -.49 L .78 -.24 M .93 -.35 L .60 -.64 C .87 -.59 1.04 -.61 1.25 -.65 / the number six hundred thousand: a zigzag over a long bar, with a small number six below
109F3 / G W .45 M .42 .85 L .05 .64 L .34 .42 L .05 .15 C .17 .02 .54 .05 .77 .06 C 1.08 .07 1.31 .08 1.58 .08 C 1.82 .08 1.97 .02 2.15 -.06 M .26 -.55 C .43 -.40 .58 -.27 .65 -.11 M .58 -.23 C .81 -.21 .83 -.31 .79 -.41 C .76 -.50 .68 -.52 .59 -.53 L 1.25 -.65 / the number seven hundred thousand: a zigzag over a long bar, with a small number seven below
109F4 / G W .45 M .42 .85 L .05 .64 L .34 .42 L .05 .15 C .17 .02 .54 .05 .77 .06 C 1.08 .07 1.31 .08 1.58 .08 C 1.82 .08 1.97 .02 2.15 -.06 M .35 -.55 L .59 -.32 C .65 -.26 .66 -.21 .65 -.13 M .56 -.66 L .81 -.42 C .89 -.32 .89 -.24 .88 -.13 / the number eight hundred thousand: a zigzag over a long bar, with a small number eight below
109F5 / G W .45 M .42 .85 L .05 .64 L .34 .42 L .05 .15 C .17 .02 .54 .05 .77 .06 C 1.08 .07 1.31 .08 1.58 .08 C 1.82 .08 1.97 .02 2.15 -.06 M .49 -.15 C .64 -.11 .69 -.17 .68 -.25 C .67 -.36 .61 -.37 .48 -.36 L .48 -.67 / the number nine hundred thousand: a zigzag over a long bar, with a small number nine below
109F6 / G D .08 .89 1.25 / the fraction one twelfth: one dot
109F7 / G D .08 .89 1.25 D .56 .89 1.25 / the fraction two twelfths: two dots
109F8 / G D .08 .89 1.25 D .81 .89 1.25 D .45 .49 1.25 / the fraction three twelfths: three dots
109F9 / G D .08 .89 1.25 D .56 .89 1.25 D .08 .49 1.25 D .56 .49 1.25 / the fraction four twelfths: four dots
109FA / G D .08 .89 1.25 D .81 .89 1.25 D .45 .49 1.25 D .08 .09 1.25 D .81 .09 1.25 / the fraction five twelfths: five dots
109FB / G D .08 .89 1.25 D .56 .89 1.25 D .08 .49 1.25 D .56 .49 1.25 D .08 .09 1.25 D .56 .09 1.25 / the fraction six twelfths: six dots
109FC / G D .56 .89 1.25 D .08 .49 1.25 D .56 .49 1.25 D 1.04 .49 1.25 D .08 .09 1.25 D .56 .09 1.25 D 1.04 .09 1.25 / the fraction seven twelfths: seven dots
109FD / G D .08 .89 1.25 D .56 .89 1.25 D 1.04 .89 1.25 D .08 .49 1.25 D .56 .49 1.25 D 1.04 .49 1.25 D .08 .09 1.25 D .56 .09 1.25 / the fraction eight twelfths: eight dots
109FE / G D .08 .89 1.25 D .56 .89 1.25 D 1.04 .89 1.25 D .08 .49 1.25 D .56 .49 1.25 D 1.04 .49 1.25 D .08 .09 1.25 D .56 .09 1.25 D 1.04 .09 1.25 / the fraction nine twelfths: nine dots
109FF / G D .56 1.29 1.25 D .08 .89 1.25 D .56 .89 1.25 D 1.04 .89 1.25 D .08 .49 1.25 D .56 .49 1.25 D 1.04 .49 1.25 D .08 .09 1.25 D .56 .09 1.25 D 1.04 .09 1.25 / the fraction ten twelfths: ten dots
""")
ABOUT = "Meroitic Cursive runs from right to left. Its letters are quick leaning pen strokes and hooks, about as tall as capitals. The numbers from one hundred up are long bars with small numbers over or under them, and the twelfths are groups of dots."
alphabet(globals(), FORMS, words=NOTES, bold=0.72, high=0.9, depth=0.35, pairs=lambda a, b: False)
METRICS = (1110, -560)
_l = [chr(u) for u in FORMS]
_words = " ".join("".join(_l[(i * a + b) % len(_l)] for a, b in ((1, 0), (7, 3), (5, 1), (3, 2))[:2 + i % 3]) for i in range(len(_l)))
QA = dict(
    code="Merc", ocr=None, letters=[c for c in _l if c not in ""], words=_words, ref="𐦠",
    trusted=["npm/noto-sans-meroitic"], pointed=_words, room=(-700, 1430))
ACCEPTED = {"a sharp corner in bold, drawn like the corners of Arbux Sans's Z, N and M": "𐦢𐦵𐧍"}      # looked at zoomed in (qa_zoom.py)
