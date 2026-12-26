"""Arbux Shavian: original drawings for the alphabet made around 1960 to spell English by sound, paid for by George Bernard Shaw's will.
A labelled preview until it is reviewed.

Shavian has no capitals. Letters are tall, deep or short, and many are the same shape turned round (tools/alphabet.py).
What every character must look like: docs/scripts/shavian.txt.
"""
from alphabet import alphabet, table

FORMS, NOTES = table("""
10450 / G M.04 .94 C.22 .93 .29 .80 .29 .58 L.29 .06 / a tall stem whose top turns over to the left
10451 / G M.04 .72 C.16 .75 .26 .83 .31 .94 L.31 .06 / a tall stem with a slanting flag at the left of its top, like the digit 1
10452 / G M.40 .94 L.40 .57 C.22 .66 .06 .53 .06 .34 C.06 .14 .2 .04 .44 .06 / a C with a short stem that rises from its upper end
10453 / G M.29 .94 L.29 .42 C.29 .20 .22 .07 .04 .06 / a tall stem whose foot turns to the left
10454 / G M.20 .94 C.42 .82 .52 .6 .52 .36 C.52 .16 .42 .06 .29 .06 C.14 .06 .06 .15 .06 .28 C.06 .42 .17 .54 .30 .59 / a tall stroke that curves down from the top left and curls round at the foot
10455 / G M.34 .94 C.10 .98 .02 .84 .14 .70 C.26 .54 .36 .46 .36 .28 C.36 .10 .22 .04 .04 .06 / a tall narrow S
10456 / G M.34 .94 C.14 .74 .06 .5 .06 .28 C.06 .06 .22 .04 .50 .07 / a tall stroke that comes down to the left and turns right along the line
10457 / G M.42 .94 C.25 .76 .17 .5 .17 .28 C.17 .06 .33 .04 .60 .07 M-.02 .72 C.06 .72 .14 .72 .22 .66 / the same as 𐑖 with a short bar at its upper left
10458 / G M.06 .94 L.34 .06 / a tall line that slants down to the right
10459 / G M.05 .06 C.28 .2 .38 .5 .38 .74 C.38 .88 .33 .94 .25 .94 C.17 .94 .12 .88 .12 .74 C.12 .5 .22 .2 .45 .06 / a tall narrow loop whose ends cross at the foot
1045A / G M.06 .64 L.06 .10 C.06 -.12 .16 -.24 .34 -.24 / a deep stem whose foot turns to the right
1045B / G M.06 .64 L.06 -.24 C.11 -.13 .21 -.05 .33 -.02 / a deep stem with a slanting flag at the right of its foot
1045C / G M.06 -.24 L.06 .13 C.24 .04 .40 .17 .40 .36 C.40 .56 .26 .66 .02 .64 / a round stroke open at the left, with a short stem that drops from its lower end
1045D / G M.06 -.24 L.06 .28 C.06 .50 .14 .64 .32 .64 / a deep stem whose top turns to the right
1045E / G M.38 -.24 C.16 -.12 .06 .10 .06 .34 C.06 .54 .16 .64 .29 .64 C.44 .64 .52 .55 .52 .42 C.52 .28 .41 .16 .28 .11 / a curl at the top whose left side runs down to the right below the line
1045F / G M.04 .64 C.28 .68 .36 .56 .36 .42 C.36 .24 .26 .16 .14 .00 C.02 -.14 .08 -.28 .34 -.24 / a deep narrow S facing the other way
10460 / G M.04 .63 C.32 .66 .44 .64 .44 .42 C.44 .20 .36 -.04 .18 -.24 / a stroke that starts along the top and comes down to the left below the line
10461 / G M.04 .63 C.32 .66 .44 .64 .44 .42 C.44 .20 .36 -.04 .18 -.24 M.28 .04 C.36 -.02 .44 -.02 .54 -.02 / the same as 𐑠 with a short bar at its lower right
10462 / G M.06 -.24 L.34 .64 / a deep line that slants up to the right
10463 / G M.05 .64 C.28 .50 .38 .20 .38 -.04 C.38 -.18 .33 -.24 .25 -.24 C.17 -.24 .12 -.18 .12 -.04 C.12 .20 .22 .50 .45 .64 / a deep narrow loop whose ends cross at the top
10464 / G M.42 .64 C.20 .66 .06 .54 .06 .35 C.06 .16 .20 .04 .42 .06 / a short C
10465 / G M.04 .06 C.20 .06 .23 .18 .26 .35 C.29 .52 .32 .64 .48 .64 / a short S-shaped stroke that rises to the right
10466 / G M.06 .64 L.06 .06 / a short upright
10467 / G M.06 .64 L.06 .32 C.06 .14 .16 .06 .33 .06 / a short stem whose foot turns to the right
10468 / G M.31 .64 L.31 .32 C.31 .14 .21 .06 .04 .06 / a short stem whose foot turns to the left
10469 / G M.06 .06 L.06 .38 C.06 .56 .16 .64 .33 .64 / a short stem whose top turns to the right
1046A / G M.04 .64 C.21 .64 .31 .56 .31 .38 L.31 .06 / a short stem whose top turns to the left
1046B / G M.06 .64 L.32 .06 L.58 .64 / like Latin small v
1046C / G M.34 .66 C.32 .48 .22 .36 .04 .34 C.20 .33 .24 .27 .25 .19 C.26 .09 .32 .06 .42 .06 / a stroke that comes down to a point at the left and turns back to the right, like a curly bracket
1046D / G M.56 .64 C.32 .68 .22 .58 .22 .47 C.22 .34 .32 .28 .46 .29 C.38 .14 .26 .06 .04 .06 / a small c whose lower end comes to a point and sweeps down to the left
1046E / G M.04 .64 C.26 .66 .40 .54 .40 .35 C.40 .16 .26 .04 .04 .06 / a short C facing left
1046F / G M.04 .64 C.20 .64 .23 .52 .26 .35 C.29 .18 .32 .06 .48 .06 / a short S-shaped stroke that falls to the right
10470 / G M.06 .64 L.06 .30 L.36 .50 L.36 .06 / two short uprights joined by a slanting line, the left one high and the right one low
10471 / G M.42 .64 L.07 .64 C.07 .30 .16 .06 .42 .06 / a bar at the top, with a curve from its left end down to the right
10472 / G M.04 .64 L.39 .64 C.39 .30 .30 .06 .04 .06 / a bar at the top, with a curve from its right end down to the left
10473 / G M.04 .64 L.44 .64 C.26 .50 .17 .30 .15 .06 / like the digit 7
10474 / G O.31 .35 .25 .29 / like Latin small o
10475 / G M.06 .06 L.32 .64 L.58 .06 / like Latin small v upside down
10476 / G M.04 .64 C.14 .64 .20 .61 .21 .51 C.22 .43 .26 .37 .42 .36 C.24 .34 .14 .22 .12 .04 / a stroke that comes down to a point at the right and turns back to the left
10477 / G M.04 .64 C.26 .68 .38 .60 .38 .47 C.38 .34 .28 .28 .14 .29 C.18 .14 .30 .06 .56 .06 / a small hook at the top whose lower end comes to a point and sweeps down to the right
10478 / G W .75 M .04 .06 C .20 .06 .30 .14 .32 .28 C .14 .26 .08 .36 .08 .44 C .08 .56 .22 .64 .40 .64 C .60 .64 .72 .52 .72 .35 C .72 .17 .60 .06 .42 .06 e 0+1 / a big round stroke open at the foot, whose left side comes to a point inside and sweeps down to the left
10479 / G W .75 M .04 .64 C .22 .65 .34 .58 .34 .48 C .34 .37 .24 .32 .07 .34 C .07 .17 .20 .06 .38 .06 C .60 .06 .72 .18 .72 .36 C .72 .53 .62 .64 .46 .64 e 0+1 / a big round stroke open at the top, whose left side comes to a point and turns over inside
1047A / G W.75 M.24 .06 C.06 .04 .00 .20 .10 .28 C.17 .34 .26 .32 .34 .24 M.23 .32 C.20 .50 .32 .64 .52 .64 C.70 .64 .80 .52 .80 .35 C.80 .17 .70 .06 .50 .06 / a big C facing left with a small c hanging from its left side
1047B / G W.75 M.24 .64 C.06 .66 .00 .50 .10 .42 C.17 .36 .26 .38 .34 .46 M.23 .38 C.20 .20 .32 .06 .52 .06 C.70 .06 .80 .18 .80 .35 C.80 .53 .70 .64 .50 .64 / a big C facing left with a small c on top of its left side
1047C / G M.06 .06 C.08 .42 .22 .64 .46 .64 C.64 .64 .74 .52 .74 .36 C.74 .17 .62 .06 .38 .06 / a round stroke that rises from the left foot, goes over the top and curls back along the line
1047D / G M.06 .64 L.06 .06 C.10 .42 .26 .64 .50 .64 C.67 .64 .76 .52 .76 .36 C.76 .17 .64 .06 .40 .06 / the same as 𐑼 with a stem at the left
1047E / G M.06 .64 L.06 .06 C.10 .40 .24 .62 .48 .64 / like Latin small r
1047F / G M.06 .94 L.28 .06 L.52 .64 L.74 .06 / a tall slanting line, then a shape like Latin small v upside down
""")
ABOUT = ("Shavian spells English by its sounds and has no capitals. Tall letters rise to capital height, deep letters drop below the line, and short letters fill the space between.\n"
         "Many letters are another letter turned round, so height, depth and direction tell them apart.")
alphabet(globals(), FORMS, words=NOTES, spread=(1.30, 1.3), depth=0.3)
zone = lambda name, P: ((-0.05 * P.cap, 0.75 * P.cap), 1.30)      # most of the letters stand between the line and small-letter height
QA = dict(
    code="Shaw", ocr=None, letters=[chr(u) for u in FORMS], words="𐑞 𐑖𐑱𐑝𐑾𐑯 𐑨𐑤𐑓𐑩𐑚𐑧𐑑 𐑣𐑨𐑟 𐑯𐑴 𐑒𐑨𐑐𐑦𐑑𐑩𐑤𐑟 𐑢𐑻𐑛 𐑘𐑳𐑙 𐑜𐑫𐑛 𐑗𐑲𐑤𐑛 𐑡𐑶 𐑷𐑤 𐑬𐑑", ref="𐑐",
    trusted=["npm/noto-sans-shavian"], pointed="𐑷𐑤 𐑣𐑿𐑥𐑩𐑯 𐑚𐑰𐑦𐑙𐑟 𐑸 𐑚𐑹𐑯 𐑓𐑮𐑰 𐑯 𐑰𐑒𐑢𐑩𐑤 𐑦𐑯 𐑛𐑦𐑜𐑯𐑦𐑑𐑦 𐑯 𐑮𐑲𐑑𐑕")
ACCEPTED = {"a sharp corner in bold, drawn like the corners of Arbux Sans's Z, N and M": "𐑑𐑒𐑛𐑜𐑰𐑳"}      # looked at zoomed in (qa_zoom.py)
