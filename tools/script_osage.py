"""Arbux Osage: original drawings for the alphabet the Osage Nation made for its language in 2006. A labelled preview until native readers approve it.

Each small letter is its capital at a smaller size, so both come from one line of text (tools/alphabet.py).
What every character must look like: docs/scripts/osage.txt.
"""
from alphabet import alphabet, table

FORMS, NOTES = table("""
104B0 / M0 0 L.45 1 L.90 0 / like Latin A without its bar
104B1 / M0 0 L.48 1 L.96 0 M.48 0 L.48 .22 / like Latin A without its bar, with a short upright on the line between the feet
104B2 / W 0.6 M 0 0 L .48 1 L .96 0 D .48 .26 / like Latin A without its bar, with a dot inside
104B3 / M.43 1 L.43 .56 L0 0 M.43 .56 L.86 0 / like Latin Y upside down
104B4 / M0 0 L0 1 O.36 .55 .36 .35 M.44 .21 L.72 -.2 / a stem with a ring at its right, and a slanting leg that drops below the line
104B5 / M.86 .93 C.78 .98 .68 1 .56 1 h0 .5 C0 .2 .14 .02 .40 0 C.35 .14 .32 .24 .32 .34 v.58 .57 h.86 .30 C.86 .1 .78 .02 .78 -.13 C.78 -.23 .82 -.28 .90 -.32 / a big C whose foot turns up into an arch; the arch's right leg drops below the line
104B6 / W 0.9 M .86 .93 C .78 .98 .68 1 .56 1 h 0 .5 C 0 .2 .14 .02 .40 0 C .35 .14 .32 .24 .32 .34 v .58 .57 h .86 .30 C .86 .1 .78 .02 .78 -.13 C .78 -.23 .82 -.28 .90 -.32 M .62 .24 L 1.06 .24 b 0+1 / the same as 𐒵 with a bar through the right leg
104B7 / O.38 .5 .38 .5 M.92 1 C.91 .80 .76 .68 .76 .5 C.76 .32 .91 .2 .92 0 / a tall ring touched at the right by a bent upright, like Greek alpha
104B8 / O.38 .5 .38 .5 M.92 1 C.91 .80 .76 .68 .76 .5 C.76 .32 .91 .2 .92 0 D.38 .5 / the same as 𐒷 with a dot inside the ring
104B9 / M.98 1 C.54 1 .66 0 .24 0 C.10 0 0 .08 0 .2 C0 .28 .05 .34 .10 .38 / a long slanting S-shaped stroke, like an integral sign, curling up at the left foot
104BA / M1.02 .98 C.54 1 .66 0 .24 0 C.10 0 0 .08 0 .2 C0 .28 .05 .34 .10 .38 M1.02 1.14 L1.02 .82 / the same as 𐒹 with a short upright at its top end
104BB / M.14 0 C.08 .35 0 .48 0 .66 v.46 1 h.92 .66 C.92 .48 .84 .35 .78 0 / like a horseshoe, open at the foot
104BC / M0 0 L0 1 M0 .24 C.02 .43 .14 .53 .38 .53 h.76 .28 L.76 -.08 v.42 -.34 M0 .58 L.72 1 / like Latin K whose leg is an arch that drops below the line and hooks to the left
104BD / W 0.5 M 0 0 L 0 1 M 0 .24 C .02 .43 .14 .53 .38 .53 h .76 .28 L .76 -.08 v .42 -.34 e 0+1 M 0 .58 L .72 1 M -.16 .84 L .22 .84 e 0.03+3 / the same as 𐒼 with a bar through the top of the stem
104BE / M0 0 L0 1 M0 .24 C.02 .43 .14 .53 .38 .53 h.76 .28 L.76 -.20 L.86 -.42 M0 .58 L.72 1 O.53 -.23 .23 .16 / the same as 𐒼, but the leg ends in a small ring below the line
104BF / M.42 1 C.16 .8 0 .55 0 .36 v.42 0 C.6 0 .74 .1 .82 .24 / like a round L that leans over
104C0 / M0 0 L0 .62 v.38 1 C.68 1 .86 .84 .86 .62 v.59 .34 h.32 .62 C.32 .84 .5 1 .74 1 C.92 1 1.06 .98 1.18 .92 / a stem that turns right at the top and makes a hanging loop
104C1 / M0 0 L.46 1 M.29 .63 C.22 .3 .36 0 .66 0 C.88 0 .98 .1 1.04 .24 / a slanting stroke with a bowl that leaves it at the middle and curls up at the right
104C2 / O.5 .5 .5 .5 / like Latin O
104C3 / O.5 .5 .5 .5 D.5 .5 / like Latin O with a dot inside
104C4 / M0 0 L0 1 O.36 .5 .36 .35 / a stem with a ring at the middle of its right side
104C5 / M0 0 L0 1 O.36 .5 .36 .35 M-.18 .5 L.16 .5 / the same as 𐓄 with a bar through the stem
104C6 / M.72 .92 C.62 .98 .52 1 .42 1 h0 .68 C0 .4 .4 .2 .70 0 / like a C whose lower half is a slanting line
104C7 / M.68 .92 C.6 .98 .5 1 .40 1 h.08 .80 C.08 .56 .72 .60 .72 .27 v.36 0 h0 .27 C0 .47 .2 .60 .5 .60 C.86 .60 1.0 .45 1.0 .3 C1.0 .1 .92 0 .92 -.14 C.92 -.24 .96 -.28 1.04 -.32 / a hook over a ring, with an arm from the ring that drops below the line at the right
104C8 / M0 1 L.5 1 C.84 1 1.04 .8 1.04 .5 C1.04 .2 .84 0 .5 0 L.24 0 L.40 1 / like Latin D with a slanting stem and a bar to the left at the top
104C9 / M0 1 L.5 1 C.84 1 1.04 .8 1.04 .5 C1.04 .2 .84 0 .5 0 L.24 0 L.40 1 M.08 .5 L.56 .5 / the same as 𐓈 with a bar through the stem
104CA / M.1 1 L.54 1 C.82 1 1.0 .86 1.0 .64 C1.0 .40 .76 .32 .42 .24 C.16 .18 0 .08 0 -.06 C0 -.2 .14 -.30 .36 -.30 C.56 -.30 .70 -.24 .84 -.14 M.52 1 L.36 .225 / a slanting D whose foot runs on into a round C below the line
104CB / M.1 1 L.54 1 C.82 1 1.0 .86 1.0 .64 C1.0 .40 .76 .32 .42 .24 C.16 .18 0 .08 0 -.06 C0 -.2 .14 -.30 .36 -.30 C.56 -.30 .70 -.24 .84 -.14 M.52 1 L.36 .225 M.22 .64 L.66 .64 / the same as 𐓊 with a bar through the stem
104CC / M.1 1 L.54 1 C.82 1 1.0 .86 1.0 .64 C1.0 .40 .76 .32 .42 .24 C.16 .18 0 .08 0 -.06 C0 -.2 .14 -.30 .36 -.30 C.56 -.30 .70 -.24 .84 -.14 M.52 1 L.36 .225 M-.2 -.06 L.24 -.06 / the same as 𐓊 with a bar through the lower round
104CD / M0 1 L.78 1 M.30 1 L.30 0 M.30 .3 C.32 .5 .42 .58 .56 .58 h.86 .32 C.86 .1 .78 .02 .78 -.13 C.78 -.23 .82 -.28 .90 -.32 / a T with an arch at its right that drops below the line
104CE / =U / like Latin U
104CF / M.2 1 L0 .54 L.50 .54 L.30 0 / a stroke like a flash of lightning
104D0 / M0 0 L0 .32 v.36 .66 L.72 .66 h1.08 .32 L1.08 0 M.54 1 L.54 0 / an arch crossed by a tall stem
104D1 / M0 1 L0 .68 v.36 .34 L.72 .34 h1.08 .68 L1.08 1 M.54 1 L.54 0 / a cup crossed by a tall stem, like Greek psi
104D2 / M.08 1 L.80 1 L0 0 / like the digit 7
104D3 / M.06 1 L.78 1 L0 0 M.24 .30 L.44 .30 h.86 0 C.86 -.10 .80 -.14 .80 -.2 C.80 -.27 .84 -.30 .92 -.34 / like the digit 7 with an arch at its foot that drops below the line
""")
SMALL = {u: u + 0x28 for u in FORMS}
LEG = "M0 .24 C.02 .43 .14 .53 .38 .53 h.76 .28"
OWN = {0x104B3: ("M.24 1.2 L.86 0 M.51 .67 L0 0", ", and leaning like Greek lambda, its top above the other small letters"),
       0x104BC: (f"M0 0 L0 1.4 M0 .58 L.72 1 {LEG} L.76 -.08 v.42 -.34", ", but its stem is tall"),
       0x104BD: (f"M0 0 L0 1.4 M0 .58 L.72 1 {LEG} L.76 -.08 v.42 -.34 M-.16 1.16 L.24 1.16", ", but its stem is tall"),
       0x104BE: (f"M0 0 L0 1.4 M0 .58 L.72 1 {LEG} L.76 -.20 L.86 -.42 O.53 -.23 .23 .16", ", but its stem is tall"),
       0x104C4: ("M0 -.24 L0 1 O.36 .42 .36 .35", ", but its stem drops below the line"),
       0x104C5: ("M0 -.24 L0 1 O.36 .42 .36 .35 M-.18 .42 L.16 .42", ", but its stem drops below the line"),
       0x104D0: ("M0 0 L0 .42 v.36 .78 L.72 .78 h1.08 .42 L1.08 0 M.54 1.2 L.54 0", ", with a taller stem"),
       0x104D1: ("M0 .88 L0 .56 v.36 .20 L.72 .20 h1.08 .56 L1.08 .88 M.54 1.2 L.54 0", ", with a taller stem")}
ABOUT = ("Osage letters stand on the line. Some come from Latin letters. A short bar or a dot added to a letter makes a new one, so bars and dots must be easy to see.\n"
         "Each small letter is its capital at a smaller size, except that a few have a taller stem or one that drops below the line.")
alphabet(globals(), FORMS, SMALL, NOTES, spread=(1.18, 1.12), ease=0.72, own=OWN)
QA = dict(
    code="Osge", ocr=None, letters=[chr(u) for u in FORMS], words="𐓏𐓘𐓻𐓘𐓻𐓟 𐒻𐓟 𐓰𐓘𐓰𐓘 𐓀𐓣𐓟 𐓨𐓣 𐓤𐓘𐓮𐓣 𐓷𐓘𐓤𐓘 𐓇𐓪𐓤𐓟 𐓵𐓣𐓟 𐓂𐓤𐓣", ref="𐒰",
    trusted=["npm/noto-sans-osage"], pointed="𐓏𐓘𐓻𐓘𐓻𐓟 𐒻𐓟 𐓰𐓘𐓰𐓘 𐓀𐓣𐓟 𐓨𐓣 𐓤𐓘𐓮𐓣 𐓷𐓘𐓤𐓘 𐓇𐓪𐓤𐓟 𐓵𐓣𐓟 𐓂𐓤𐓣 𐓬𐓘𐓵𐓙")
ACCEPTED = {"a sharp corner in bold, drawn like the corners of Arbux Sans's Z, N and M": "𐓝𐓞𐓯𐓵𐓏𐓷𐓒𐓺𐓓𐓻", "where two strokes meet": "𐒽"}      # looked at zoomed in (qa_zoom.py)
