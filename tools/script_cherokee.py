"""Arbux Cherokee: original drawings for the whole Cherokee syllabary, capitals and small letters.

A labelled preview until native readers approve it (docs/overseas-scripts.md). What every character must look like: docs/scripts/cherokee.txt.
Cherokee is unusual: its small letters are the capitals at a smaller size, so both come from one line of text (tools/alphabet.py).
Letters that look like Latin ones use Arbux's own. Small hooks and bars stay where they tell two letters apart.
"""
from alphabet import alphabet

CAPITALS = {
    0x13A0: "=D", 0x13A1: "M0 0 L0 1 L.36 1 h.68 .74 v.36 .47 L0 .47 M.36 .47 h.66 .22 v.82 0 h.96 .12", 0x13A2: "=T",
    0x13A3: "W.8 M.45 1 L.77 1 M.61 1 L.61 .74 h1.06 .36 v.81 0 h.61 .20 M.61 .74 C.36 .74 .20 .64 .13 .46 O.18 .24 .18 .24",
    0x13A4: "O .44 .5 .44 .5 M .88 .5 L 1.02 .5 h 1.34 .74 v 1.16 .98 h .99 .80 e 0.06+2", 0x13A5: "M 0 0 L 0 .72 e 0+2 D 0 1 1.1",
    0x13A6: "M.68 .82 C.62 .95 .50 1 .36 1 h.03 .78 C.03 .50 .70 .56 .70 .26 v.34 0 C.18 0 .05 .06 0 .2 M-.04 .5 L.77 .5", 0x13A7: "W.8 M.70 .99 C.9 .93 1.04 .75 1.04 .5 v.58 0 C.36 0 .22 .14 .18 .32 O.22 .66 .22 .34",
    0x13A8: "M0 0 L0 1 M0 .38 L.24 .68 M.22 .80 v.40 .60 h.58 .80", 0x13A9: "M0 1 L.43 .30 M.86 1 L.43 .22 C.35 .07 .28 0 .17 0 h0 .2",
    0x13AA: "=A", 0x13AB: "=J", 0x13AC: "=E", 0x13AD: "W.8 O.18 .58 .18 .2 M.36 .58 L.54 .58 M.54 1 L.54 0 L1.04 .58 L.54 .58",
    0x13AE: "M0 .78 v.31 1 h.64 .66 v.32 .31 L.12 .31 M.12 .46 L.12 0",
    0x13AF: "M 0 .17 v .13 0 h .32 .34 L .34 .55 v .64 1 h .94 .55 L .94 .3 v .74 0 h .55 .17 e 0+2 M .33 .46 L .94 .46",
    0x13B0: "M0 0 L0 1 M0 .5 L.62 .5", 0x13B1: "M0 0 L0 1 L.64 1",
    0x13B2: "W .85 M .06 .38 C -.04 .2 .02 0 .24 0 C .5 0 .72 .3 .72 .66 v .48 1 h .24 .66 C .24 .3 .5 0 .84 0 h 1.12 .35 b 0+2 M .96 .35 L 1.28 .35",
    0x13B3: "=W", 0x13B4: "M.78 .74 L.78 .78 v.56 1 h.34 .81 C.34 .62 .64 .5 .64 .27 v.32 0 h0 .28 C0 .48 .18 .58 .42 .63",
    0x13B5: "M0 0 L0 .64 v.32 1 h.66 .72 v.38 .46", 0x13B6: "M .78 .74 C .72 .92 .6 1 .44 1 h 0 .5 v .44 0 h .84 .29 v .54 .55 L .42 .55 b 0+1 M .42 .68 L .42 .36",
    0x13B7: "=M", 0x13B8: "M0 .74 v.32 1 h.62 .66 L.62 0 M0 .42 L.12 .42 C.26 .42 .3 .28 .44 .28 L.62 .28",
    0x13B9: "W.75 M.42 1 L.70 1 M.56 1 C.56 .82 .5 .7 .4 .56 M.02 .46 C.14 .60 .26 .62 .44 .61 M.54 .78 C.68 .50 .84 .84 1.02 .84 h1.24 .60 O.4 .28 .22 .28",
    0x13BA: "O.4 .5 .4 .5 M.80 .52 L1.18 .52 M1.18 1 L1.18 0", 0x13BB: "=H",
    0x13BC: "M.12 1 L.44 1 M.28 1 L.28 .72 M.0 .58 C.06 .68 .16 .72 .28 .72 h.66 .36 v.32 0 h0 .24",
    0x13BD: "M .06 1 L .49 .30 M .92 1 L .49 .22 C .41 .07 .34 0 .25 0 h .06 .32 M -.12 .32 L .22 .32 e 0+2", 0x13BE: "O.44 .5 .44 .5 M0 .5 L.88 .5",
    0x13BF: "W .85 M .14 1 L .14 .24 v .38 0 h .64 .24 M 0 .7 L .42 .7 M .38 .40 L .92 .40 b 0+1 M .64 .40 L .64 -.14", 0x13C0: "=G",
    0x13C1: "M0 .18 v.14 0 C.40 0 .30 1 .56 1 C.66 1 .7 .9 .74 .76 L.98 0", 0x13C2: "M0 0 L0 1 M0 .36 C.02 .54 .14 .62 .34 .62 h.64 .36 L.64 0", 0x13C3: "=Z",
    0x13C4: "M.68 0 L.68 .62 v.38 1 h.13 .76 M0 .76 L.28 .76 M0 .48 L.28 .48 M.13 .48 v.36 .24 L.68 .24",
    0x13C5: "O.4 .5 .4 .5 M.79 .42 L1.05 .66 M1.05 .66 v1.28 .40 h1.50 .68", 0x13C6: "M0 0 L.6 0 M0 1 L.6 1 M.3 0 L.3 1",
    0x13C7: "M .12 .54 C 0 .42 0 .3 0 .26 v .26 0 h .52 .28 C .52 .4 .48 .46 .42 .52 e 0+1 M .52 .28 v .78 0 h 1.08 .5 v .72 1 h .40 .76",
    0x13C8: "W.75 M0 .64 C0 .86 .08 1 .22 1 C.50 1 .68 .64 .68 .36 C.68 .14 .60 0 .46 0 C.32 0 .24 .14 .24 .36 C.24 .64 .44 1 .72 1 h 1.06 .74 v .94 .50",
    0x13C9: "W.85 M.26 1 L.62 0 L.98 1 M0 .90 v.12 .72 C.22 .72 .28 .80 .28 .94 M1.0 1 C1.06 .66 1.18 1 1.36 1 h1.52 .86 v1.38 .68",
    0x13CA: "W .85 M .12 .54 C 0 .42 0 .3 0 .26 v .26 0 C .52 0 .36 .52 .58 .52 h .72 .38 e 0+2 M .50 .24 v .78 0 h 1.10 .5 v .74 1 h .42 .78",
    0x13CB: "W 0.7 M .68 .80 C .62 .94 .52 1 .4 1 h .08 .77 v .36 .55 L .48 .55 M .36 .55 h 0 .27 v .38 0 h .74 .16 v .6 .30 L .44 .30",
    0x13CC: "M0 1 L0 .36 v.42 0 h.84 .36 L.84 1 M0 .62 L.84 .62",
    0x13CD: "W.85 O.21 .25 .21 .25 M.36 .82 C.44 .94 .56 1 .74 1 h1.24 .5 v.90 0 h.58 .3 L.58 .56 M.42 .28 L.58 .36",
    0x13CE: "M.62 0 L.62 1 L0 .3 L.88 .3", 0x13CF: "M0 1 L0 0 L.36 0 h.72 .28 v.36 .56 L0 .56",
    0x13D0: "M.38 0 L.38 1 M0 .58 C0 .42 .08 .38 .18 .38 C.34 .38 .40 .60 .58 .60 h.76 .38",
    0x13D1: "W.75 O.30 .79 .18 .21 O.24 .23 .24 .23 M.42 .66 L.14 .42 M.30 .54 C.44 .66 .54 .86 .78 .86 h1.02 .66 v.84 .48",
    0x13D2: "W 0.7 M 0 0 L 0 1 L .36 1 h .68 .77 C .68 .60 .50 .53 .26 .50 C .52 .42 .70 .24 .74 0", 0x13D3: "M 0 1 L 0 .34 v .38 0 h .76 .28 v .60 .50 h .44 .28 e 0+1",
    0x13D4: "W.9 M0 1 L.36 0 L.70 1 M.44 1 L.80 0 L1.14 1", 0x13D5: "M.68 .82 C.62 .95 .50 1 .36 1 h.03 .78 C.03 .50 .70 .56 .70 .26 v.34 0 C.18 0 .05 .06 0 .2 M.68 .82 L.96 .82 M.70 .26 L.96 .26",
    0x13D6: "M0 .80 L0 1 L.74 1 M.38 1 L.38 .3 v.67 0 h.96 .28 v.67 .56 C.52 .56 .42 .48 .38 .36", 0x13D7: "M.62 1 L.62 0 M0 .2 C0 .06 .08 0 .16 0 C.4 0 .60 .3 .62 .62",
    0x13D8: "M.12 .80 L.12 1 L.66 1 L.66 0 M0 .2 C0 .06 .08 0 .16 0 C.44 0 .64 .3 .66 .62", 0x13D9: "=V", 0x13DA: "M.68 .82 C.62 .95 .50 1 .36 1 h.03 .78 C.03 .50 .70 .56 .70 .26 v.34 0 C.18 0 .05 .06 0 .2",
    0x13DB: "W 0.35 M .10 .64 C .40 .70 .56 .55 .56 .34 v .28 0 h 0 .42 C 0 .76 .16 1 .40 1 h .62 .80 L .62 .62 e 0.06+2 M .62 .80 C .64 .92 .74 1 .88 1 h 1.14 .76 v .96 .52",
    0x13DC: "W 0.5 M .5 .58 C .36 .68 .32 .74 .32 .83 v .5 1 h .68 .83 C .68 .74 .64 .68 .5 .58 M .5 .58 C .24 .48 0 .40 0 .22 v .2 0 h .38 .22 C .38 .34 .32 .42 .26 .46 M .5 .58 C .76 .48 1 .40 1 .22 v .8 0 h .62 .22 C .62 .34 .68 .42 .74 .46",
    0x13DD: "M.66 0 L0 0 L0 .62 v.33 1 h.62 .72", 0x13DE: "=L", 0x13DF: "=C",
    0x13E0: "W.85 M.80 1 L.80 .3 v.56 0 h.32 .3 L.32 .70 v.17 .92 h0 .72 v.26 .5 L.98 .5",
    0x13E1: "W .75 M .13 .66 C .13 .88 .22 1 .36 1 C .64 1 .82 .64 .82 .36 C .82 .14 .74 0 .60 0 C .46 0 .38 .14 .38 .36 C .38 .64 .58 1 .86 1 h 1.14 .74 L 1.14 .62 M -.03 .66 L .29 .66 e 0.06+2",
    0x13E2: "=P", 0x13E3: "M.70 .74 C.66 .92 .56 1 .42 1 h0 .5 v.42 0 h.78 .22 v.6 .40 M.50 .74 L.88 .74", 0x13E4: "M0 .80 L0 1 L.60 1 M.34 1 L.34 0 L.96 1",
    0x13E5: "M0 0 L0 1 M0 .34 C.06 .56 .28 .64 .54 .64 h.98 .36 M.58 .64 L.58 0", 0x13E6: "=K", 0x13E7: "M.66 1 L.66 .28 v.33 0 h0 .28 v.33 .56 h.66 .28",
    0x13E8: "W.8 M1.04 .96 L.92 .76 L.80 .96 L.68 .78 C.62 .93 .54 1 .42 1 h0 .5 v.42 0 C.54 0 .62 .07 .68 .22 L.80 .04 L.92 .24 L1.04 .04",
    0x13E9: "M .76 .74 C .7 .92 .6 1 .44 1 h 0 .5 v .42 0 C .60 0 .72 .10 .76 .26 M .56 .42 L .96 .42 M .76 .42 L .76 .18 v .96 0 h 1.14 .20 e 0+1",
    0x13EA: "W.85 M0 .32 C0 .1 .1 0 .26 0 C.5 0 .70 .4 .70 .72 v.48 1 h.26 .68 C.26 .3 .48 0 .82 0 C1.14 0 1.42 .4 1.42 .74 v1.22 1 h1.02 .76 C1.02 .54 1.14 .42 1.28 .30",
    0x13EB: "O.46 .5 .46 .5 M0 .62 L.46 .62 L.46 .38 L.92 .38", 0x13EC: "W 0.6 M .12 .20 C .32 .36 .50 .5 .50 .74 v .26 1 h 0 .5 v .60 0 h 1.20 .54 v .96 1 h .74 .82 C .74 .72 .78 .66 .86 .62",
    0x13ED: "M 0 .36 L 0 .28 v .32 0 h .76 .5 v .42 1 h .12 .74 C .12 .46 .44 .38 .70 .28 b 0+2", 0x13EE: "M.66 .80 C.62 .94 .54 1 .42 1 h0 .36 v.36 0 h.72 .3 v.36 .6 C.16 .6 .04 .5 0 .36",
    0x13EF: "W .85 M .10 .54 C 0 .42 0 .3 0 .26 v .28 0 C .69 0 .69 .5 .42 .5 C .36 .5 .32 .47 .30 .42 e 0+2 M 1.06 .42 C 1.04 .47 1.0 .5 .94 .5 C .57 .5 .55 0 .94 0 h 1.32 .5 v .90 1 h .52 .80 b 0+1",
    0x13F0: "W.85 M.32 -.26 L.32 .68 v.62 1 h.92 .77 v.60 .54 h1.0 .27 v.58 0 C.18 0 0 .12 0 .40",
    0x13F1: "W 0.6 M .38 1 L .74 1 M .56 1 L .56 .74 h 1.08 .36 v .78 0 h .50 .20 v .70 .42 M .56 .74 C .46 .58 .34 .46 .18 .40 M 0 .64 C .12 .62 .18 .52 .18 .40 C .18 .28 .12 .18 0 .16",
    0x13F2: "M 0 0 L 0 .66 v .34 1 h .68 .76 e 0+1 M 0 .32 C .02 .50 .14 .58 .36 .58 h .70 .32 L .70 0",
    0x13F3: "W.85 M1.04 .96 L.92 .76 L.80 .96 L.68 .78 C.62 .93 .54 1 .42 1 h0 .5 v.42 0 C.60 0 .72 .10 .76 .26 M.56 .44 L.96 .44 M.76 .44 L.76 0",
    0x13F4: "=B", 0x13F5: "M.76 1 C.3 .96 0 .76 0 .42 v.40 0 C.54 0 .66 .03 .76 .09 M.54 .42 L.96 .42 M.76 .42 L.76 0"}
SMALL = {u: 0xAB70 + u - 0x13A0 if u < 0x13F0 else u + 8 for u in CAPITALS}
ARMS = {0x13D5, 0x13B9, 0x13C5, 0x13C9, 0x13D0, 0x13E5, 0x13A8}      # an arm at the right: kerning would push it into the next letter

# ---------------------------------------------------------------- for the description file and the checks
ABOUT = ("Cherokee letters stand on the line and look like Latin capitals, some with hooks, curls and loops of their own. Many resemblances are only in shape: "
         "Ꭰ looks like D but is the vowel a.\nEach small letter is its capital at a smaller size. That is how Cherokee is written, so it looks small beside other scripts: don't enlarge it.")
WORDS = """like Latin D
like Latin R, the leg ending in a small hook to the right
like Latin T
a short bar on a stem, over a big round stroke that curls in at the right and a small ring at the left
a big round O with a small hook at its upper right
like Latin small i, as tall as a capital
like Latin S with a bar through the middle
a narrow loop at the upper left that runs into a big bowl, open at the top
an upright stem with a small cup on a branch at its right
like Latin Y with a tail that hooks to the left
like Latin A
like Latin J
like Latin E
a small ring at the left, a stem, and a pointed triangle at the right of the stem
like Latin P with a gap at the upper left, the bowl reaching over a short stem
like Latin A with a round top and both feet hooked to the left
an upright stem with a bar to the right at mid height
a stem with a bar to the right at the top, like Greek gamma
a tall loop whose ends cross at the foot; the left end hooks up, the right end carries a short bar
like Latin W
a ring at the foot with a stroke that rises from it and hooks over at the top right
a stem whose top turns over to the right and curls in
like Latin G with a bowl inside, closed to the right, on a short stem
like Latin M
a stem at the right whose top turns over to the left, and a wavy arm to the left below the middle
a short bar on a stem over an oval ring, with an arm to the left and a wave to the right
a round O tied by a bar to a stem at its right
like Latin H
a short bar on a stem, over a round stroke that is open at the left
like Latin Y with a hooked tail that carries a short bar
a round O with a bar across the middle
like Latin small t whose foot runs into a T that drops below the line
like Latin G
like Latin A without its bar, with a round top and the left foot hooked
like Latin small h
like Latin Z
like a mirrored P with two short bars to the left
a round O with a small cup on a branch at its right
like Latin I with bars at the top and the foot
like Greek small omega, the right side sweeping over the top to the left
a tall narrow loop whose ends cross near the top; the left end hooks down, the right end curls in
like Latin V with a hook at the upper left and a wave at the upper right
like Greek small omega with a curl in the middle, the right side sweeping over the top to the left
like a round E, the lower part curling in with a bar
like Latin U with a bar across the middle
a small ring at the left, tied to a big round stroke that sweeps over the top
like the digit 4
like Latin small b with a flat top and foot
an upright stem crossed by a wave
a small ring at the top and a bigger one at the foot, with an arm that curls to the right
like Latin R whose bowl and leg meet in a point before the stem
a stem that turns up to the right and curls in
two Vs that cross in the middle
like Latin S with two short bars to the right
a bar at the top with a stem at its middle that ends in a ring at the right
a stem at the right and a curved stroke that comes down from it to a hook at the left
a stem at the right with a bar to the left at the top, and a curved stroke down to a hook at the left
like Latin V
like Latin S
an oval ring, with two arches that run from its top to the right
three loops: one at the top, two side by side at the foot
like Latin L whose top turns over to the right
like Latin L
like Latin C
like Latin U with a small loop at the upper left and a bar across
a tall narrow loop whose ends cross near the top; the left end carries a short bar, the right end hooks down
like Latin P
like Latin C with a short bar at its upper end and a curl at its lower end
a T whose stem meets a long slanting stroke at the foot
a stem with an arch from its middle that passes a second stem and hooks down
like Latin K
like Latin small d
like Latin C with a zigzag at both ends
like Latin G with a short bar and a tail that hooks to the right
two tall loops side by side, joined at the foot, the left end hooking up
a round O with a stepped line inside
a loop at the left and a big round stroke at the right, joined at the foot, the right end curling in
a loop at the top whose stroke crosses to the right and ends in a hook at the left foot
like the digit 6
like Greek small omega with a wave across its middle
like Greek small beta with a hook at the left and a stem that drops below the line
a short bar on a stem over a round stroke that curls in, with an arm to the left that ends in a curve
like Latin small h whose top turns over to the right
like Latin G with a zigzag at its upper end and a stem at the right
like Latin B
like Latin G with a straight slanting top and a stem at the right"""
alphabet(globals(), CAPITALS, SMALL, WORDS, arms=ARMS)
QA = dict(
    code="Cher", ocr="chr", again=True, letters=[chr(u) for u in CAPITALS], words="tesseract:chr", ref="Ꭰ",
    trusted=["npm/noto-sans-cherokee", "freefont/FreeSans.ttf", "freefont/FreeSerif.ttf", "aboriginal/AboriginalSansREGULAR9433.ttf", "aboriginal/AboriginalSerifREGULAR943.ttf"],
    # The start of the Universal Declaration of Human Rights in Cherokee
    pointed="ᏂᎦᏓ ᎠᏂᏴᏫ ᏂᎨᎫᏓᎸᎾ ᎠᎴ ᎤᏂᏠᏱ ᎤᎾᏕᎿ ᏚᏳᎧᏛ ᎨᏒᎢ ᎨᏥᏁᎳ ᎤᎾᏓᏅᏖᏗ ᎠᎴ ᎤᏃᏟᏍᏗ ᎠᎴ ᏌᏊ ᎨᏒ ᏧᏂᎸᏫᏍᏓᏁᏗ ᎠᎾᏟᏅᏢ ᎠᏓᏅᏙ ᎬᏗ")
ACCEPTED = {"a sharp corner in bold, drawn like the corners of Arbux Sans's Z, N and M": "ᎭꭽᎷꮇᏃꮓꮚᏎꮞᏤꮴꮼ", "where two strokes meet": "ꭱꭳᏅᏉꮙᏑꮡꮫꮿᎤꭴᏈꮘᏯ"}      # looked at zoomed in (qa_zoom.py)
