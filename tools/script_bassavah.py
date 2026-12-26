"""Arbux Bassa Vah: original drawings for the alphabet Thomas Narvin Lewis spread from 1900 on for the Bassa language of Liberia. A preview until native readers approve it.

Capital-like letters in one stroke; tones are small marks inside the vowels (tools/alphabet.py). What every character must look like: docs/scripts/bassavah.txt.
"""
from alphabet import alphabet, table

LOOP = "L.44 .94 C.58 .94 .64 .88 .63 .74 C.60 .30 .52 .06 .30 .06 C.14 .06 .06 .14 .06 .29 C.06 .48 .20 .60 .42 .60"
FORMS, NOTES = table(f"""
16AD0 / G M.04 .94 L.48 .94 C.64 .94 .70 .84 .70 .73 C.70 .60 .62 .52 .48 .52 L.30 .52 M.48 .52 C.64 .52 .72 .42 .72 .29 C.72 .14 .64 .06 .48 .06 L.04 .06 / like the digit 3 with straight ends
16AD1 / G M.06 .06 L.06 .58 C.06 .82 .20 .94 .41 .94 C.62 .94 .76 .82 .76 .58 L.76 .06 / a tall arch
16AD2 / G M.02 .94 L.24 .94 C.35 .94 .39 .88 .39 .78 L.39 .20 C.39 .10 .45 .06 .54 .06 L.74 .06 C.90 .06 .94 .16 .96 .30 C.98 .46 1.00 .53 1.10 .53 M.16 .54 L.62 .54 / like Latin t with a flag at its top and a long foot that rises at the right
16AD3 / G M.02 .71 L.80 .71 C1.02 .71 1.10 .62 1.10 .49 C1.10 .36 1.00 .27 .80 .27 L.54 .27 / a long bar that turns back at the right
16AD4 / G M.66 .87 C.58 .92 .48 .94 .38 .94 C.18 .94 .06 .85 .06 .70 C.06 .55 .18 .45 .38 .45 C.54 .45 .64 .51 .67 .60 M.67 .64 L.67 .30 C.67 .14 .56 .06 .38 .06 C.18 .06 .10 .16 .10 .28 / like Latin g: a C at the top and a hook below it
16AD5 / G M .74 .94 L .44 .94 C .18 .94 .06 .74 .06 .48 C .06 .20 .18 .06 .38 .06 C .60 .06 .70 .22 .70 .44 C .70 .58 .64 .70 .54 .78 e 0+2 / like the digit 6 whose bowl stays open
16AD6 / G M.60 .74 C.60 .86 .48 .94 .32 .94 C.16 .94 .06 .85 .06 .72 C.06 .60 .16 .55 .32 .50 C.52 .44 .60 .40 .60 .26 C.60 .13 .50 .06 .33 .06 C.16 .06 .06 .14 .06 .30 / like Latin S
16AD7 / G M.02 .94 {LOOP} L.94 .60 / a flag at the top, a stroke down to a round loop at the left, and a bar to the right
16AD8 / G M.02 .94 L.50 .94 C.62 .94 .66 .88 .64 .78 L.50 .06 M.20 .72 L.06 .51 L.84 .51 / like the digit 4 with a flag at its top
16AD9 / G M.02 .71 L1.00 .71 L.70 .32 / a long bar with a short slanting stroke down from its right end
16ADA / G M.02 .94 L.28 .94 C.42 .94 .46 .88 .46 .76 L.46 .30 C.46 .14 .54 .06 .66 .06 C.80 .06 .88 .12 .88 .22 C.88 .34 .80 .40 .64 .40 L.12 .40 / a flag at the top, a stem, and a loop at its foot whose end crosses to the left
16ADB / G M.34 .88 L.06 .50 L.98 .50 L.70 .10 / a bar with a slanting stroke up from its left end and one down from its right end
16ADC / G M.04 .87 C.12 .92 .20 .94 .30 .94 C.58 .94 .70 .76 .70 .50 C.70 .24 .58 .06 .30 .06 C.20 .06 .12 .08 .04 .13 / like Latin C facing left
16ADD / G M.02 .94 L.44 .94 C.58 .94 .62 .86 .62 .72 L.62 .34 O.34 .33 .28 .27 / a flag at the top and a stem with a ring at the left of its foot
16ADE / G M.24 .94 L.18 .94 C.10 .94 .06 .88 .06 .80 C.06 .68 .12 .63 .24 .63 L.50 .63 C.66 .63 .72 .56 .72 .42 L.72 .06 / a small hook at the top left, a step to the right and a stem down
16ADF / G M.02 .94 L.70 .94 L.06 .06 L.74 .06 M.10 .54 L.66 .54 / like Latin Z with a bar through the middle
16AE0 / G M.06 .94 L.38 .16 C.42 .06 .50 .06 .54 .16 L.86 .94 M.10 .06 L.82 .06 / like Latin V standing on a bar
16AE1 / G M.40 .06 L.30 .06 C.14 .06 .06 .15 .06 .30 C.06 .62 .70 .60 .70 .84 C.70 .92 .62 .95 .53 .95 C.44 .95 .36 .92 .36 .84 C.36 .60 1.00 .62 1.00 .30 C1.00 .15 .92 .06 .76 .06 L.66 .06 / a small ring at the top on a wide bell that is open at the foot
16AE2 / G M.02 .72 L.80 .72 L.38 .25 L1.16 .25 / a low Latin Z with long bars
16AE3 / G M.02 .94 L.22 .94 C.32 .94 .36 .90 .36 .78 L.36 .06 M.02 .06 L.68 .06 / a stem with a flag at the left of its top and a bar at its foot
16AE4 / G M.02 .94 L.68 .94 M.02 .06 L.68 .06 M.34 .94 L.34 .06 M.06 .55 L.62 .55 / like Latin I with bars at the top, middle and foot
16AE5 / G M.02 .94 L.50 .94 C.60 .94 .64 .88 .62 .78 L.50 .06 / like the digit 7
16AE6 / G M.02 .69 L.36 .69 C.50 .69 .56 .76 .56 .83 C.56 .92 .50 .94 .42 .94 C.32 .94 .28 .86 .28 .74 L.28 .28 C.28 .14 .34 .06 .48 .06 C.60 .06 .72 .10 .80 .14 C.98 .22 .96 .45 .82 .45 / a stem with a small loop at its top that crosses to the left, and a wide foot that curls up at the right
16AE7 / G M.02 .94 L.22 .94 C.32 .94 .35 .88 .35 .80 L.35 .06 M.35 .60 C.38 .76 .48 .82 .62 .82 C.80 .82 .92 .74 .92 .54 L.92 .06 / like Latin n with a flag at its top left
16AE8 / G W.45 M.02 .73 L.36 .73 C.50 .73 .55 .79 .55 .85 C.55 .92 .50 .94 .42 .94 C.32 .94 .27 .88 .27 .76 L.27 .36 C.27 .16 .38 .06 .58 .06 C.78 .06 .88 .18 .88 .34 C.88 .50 .78 .60 .62 .62 / a stem with a small loop at its top that crosses to the left, and a big round foot that curls back in
16AE9 / G O.48 .5 .42 .44 / a ring
16AEA / G W.85 M.52 .06 L.44 .06 C.18 .06 .06 .26 .06 .54 C.06 .80 .18 .94 .38 .94 C.56 .94 .65 .82 .65 .64 L.65 .44 M.65 .64 C.65 .82 .74 .94 .92 .94 C1.12 .94 1.24 .80 1.24 .54 C1.24 .26 1.12 .06 .86 .06 L.78 .06 / a wide round m with a short middle leg, its outer legs curling in at the foot
16AEB / G W.45 M.62 .80 C.62 .90 .50 .94 .36 .94 C.18 .94 .08 .86 .08 .74 C.08 .60 .18 .54 .34 .54 L.46 .54 M.34 .54 C.16 .54 .06 .44 .06 .30 C.06 .14 .18 .06 .36 .06 C.56 .06 .62 .14 .70 .30 C.76 .44 .80 .49 .92 .49 / like the digit 3 turned around, with a wavy tail that rises at the right
16AEC / G M.96 .94 L.06 .50 L.96 .06 / an arrow head that points to the left
16AED / G W.35 M.10 .94 {LOOP} L.98 .60 M.40 .78 L.90 .78 / the same as 𖫗 with a second bar
16AF5 / G W.6 M.00 .50 L.23-1.5 .50 M.55+1.5 .50 L.78 .50 M.39 .92 L.39 .04 / the full stop: a tall upright with a short bar at each side that does not touch it
""")
MARKS_ = {
    0x16AF0: ("mid", "D0 0 .9", "a dot inside the vowel: high tone"),
    0x16AF1: ("mid", "F -0.045 0.118 -0.014 0.114 0.014 0.102 0.038 0.083 0.057 0.059 0.069 0.031 0.073 0.000 0.069 -0.031 0.057 -0.059 0.038 -0.083 0.014 -0.102 -0.014 -0.114 -0.045 -0.118 -0.045 -0.056 -0.031 -0.054 -0.017 -0.048 -0.005 -0.040 0.003 -0.028 0.009 -0.014 0.011 0.000 0.009 0.014 0.003 0.028 -0.005 0.040 -0.017 0.048 -0.031 0.054 -0.045 0.056", "a small curve inside the vowel, open at the left: low tone"),
    0x16AF2: ("mid", "D0 .08 .62-4 D0 -.08 .62-4", "two dots inside the vowel, one above the other: middle tone"),
    0x16AF3: ("mid", "W.2 M-.08 0 L.08 0", "a short bar inside the vowel: low to middle tone"),
    0x16AF4: ("mid", "D -.06 0 .5-3 F -0.010 0.118 0.021 0.114 0.049 0.102 0.073 0.083 0.092 0.059 0.104 0.031 0.108 0.000 0.104 -0.031 0.092 -0.059 0.073 -0.083 0.049 -0.102 0.021 -0.114 -0.010 -0.118 -0.010 -0.060 0.006 -0.058 0.020 -0.052 0.032 -0.042 0.042 -0.030 0.048 -0.016 0.050 0.000 0.048 0.016 0.042 0.030 0.032 0.042 0.020 0.052 0.006 0.058 -0.010 0.060", "a dot and a small curve inside the vowel: high to low tone")}
ABOUT = "Bassa Vah letters stand on the line and are as tall as capitals. Five tones are small marks inside the seven vowels."
alphabet(globals(), FORMS, words=NOTES, marks=MARKS_, arms=(0x16AEC,), inside={0x16AE7: (.63, .38), 0x16AE8: (.62, .32), 0x16AE9: (.5, .5), 0x16AEA: (.727, .52), 0x16AEB: (.39, .30), 0x16AEC: (.74, .5), 0x16AED: (.33, .32)})
QA = dict(
    code="Bass", ocr=None, letters=[chr(u) for u in FORMS if u != 0x16AF5], words="𖫔𖫧𖫳𖫞𖫧𖫳 𖫤𖫧𖫰 𖫐𖫨𖫑 𖫒𖫩𖫓 𖫕𖫪𖫖 𖫗𖫫𖫘 𖫙𖫬𖫚 𖫛𖫭𖫜 𖫝𖫧𖫟 𖫠𖫨𖫡 𖫢𖫩𖫣 𖫥𖫪𖫦", ref="𖫑",
    trusted=["npm/noto-sans-bassa-vah", "noto/NotoSansBassaVah-Regular.ttf"], marks=[chr(u) for u in MARKS_], joined=False,
    pointed="𖫔𖫧𖫳𖫞𖫧𖫳 𖫤𖫧𖫰 𖫐𖫨𖫱𖫑 𖫒𖫩𖫲𖫓 𖫕𖫪𖫴𖫖 𖫗𖫫𖫰𖫘 𖫙𖫬𖫱𖫚 𖫛𖫭𖫲𖫜 𖫝𖫧𖫟 𖫠𖫨𖫴𖫡 𖫢𖫩𖫳𖫣 𖫥𖫪𖫦𖫵")
ACCEPTED = {"a sharp corner in bold, drawn like the corners of Arbux Sans's Z, N and M": "𖫘𖫙𖫛𖫟𖫢", "where two strokes meet": "𖫔𖫱𖫴"}      # looked at zoomed in (qa_zoom.py)
