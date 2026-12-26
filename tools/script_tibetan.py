"""Arbux Tibetan: original drawings for the Tibetan script, for Tibetan, Dzongkha, Ladakhi and Sanskrit in Tibetan letters. A preview until native readers approve it.

Letters hang from short bars at the top. Drawn with tools/stacked.py. What every character must look like: docs/scripts/tibetan.txt.
Forms with no code: .alt is a letter whose tail is cut short because something stands below it.
"""
import math, re
import stacked

SCRIPT = dict(tag="tibt", lang="bo")
GALLERY = ("Asia", "Tibetan, Dzongkha, Ladakhi", "བོད་ཡིག")
METRICS = (1100, -1050)
SPACE = 0.70
JOINERS = (0x200B, 0x200C, 0x200D)


class K(stacked.K):
    high = 0.10


# The letters, by their code from 0F40: code / drawing with the tail long / drawing with the tail short (- when there is no tail) / words
LETTERS_ = """
40 / M .06 .94 L .88 .94 M .20 .94 L .20 .78 C .20 .66 .15 .58 .06 .52 M .49 .94 L .49 .34 M .84 .94 L .84 -.62 / M .06 .94 L .88 .94 M .20 .94 L .20 .78 C .20 .66 .15 .58 .06 .52 M .49 .94 L .49 .34 M .84 .94 L .84 .16 / ka: a bar with three strokes hanging from it, the left one short and bent, the right one a long tail
41 / M .06 .94 L .84 .94 M .06 .94 L .06 -.30 M .56 .94 L .36 .56 C .54 .58 .72 .48 .80 .32 L .80 .94 / M .06 .94 L .84 .94 M .06 .94 L .06 .16 M .56 .94 L .36 .56 C .54 .58 .72 .48 .80 .32 L .80 .94 / kha: a bar with a long stroke at the left and a slanting closed shape at the right
42 / M .14 .94 L .88 .94 M .20 .94 L .07 .56 C .28 .58 .44 .50 .53 .34 L .53 .94 M .84 .94 L .84 -.62 / M .14 .94 L .88 .94 M .20 .94 L .07 .56 C .28 .58 .44 .50 .53 .34 L .53 .94 M .84 .94 L .84 .16 / ga: a bar with a slanting closed shape at the left and a long tail at the right
44 / M .12 .94 L .72 .94 M .17 .94 L .07 .48 C .38 .54 .62 .42 .78 .14 / - / nga: a bar, a slanting stroke, and an arm that falls to the right
45 / M .16 .94 L .84 .94 M .50 .94 L .50 .68 M .06 .68 C .18 .58 .22 .20 .52 .20 C .73 .20 .84 .32 .84 .46 C .84 .60 .74 .68 .60 .68 C .44 .68 .36 .58 .24 .60 / - / ca: a bar on a round bowl that starts at the upper left and curls in at the top
46 / M .16 .94 L .84 .94 M .50 .94 L .50 .45 O .28 .45 .22 .25 O .72 .45 .22 .25 / - / cha: a bar on two rings side by side
47 / M .12 .94 L .78 .94 M .17 .94 L .07 .36 C .40 .42 .66 .34 .84 .08 M .12 .66 L .72 .66 / M .12 .94 L .78 .94 M .17 .94 L .07 .40 C .40 .44 .66 .36 .82 .16 M .12 .67 L .72 .67 / ja: like the letter nga with a second bar in the middle
49 / M .06 .62 C .06 .82 .14 .94 .28 .94 L .60 .94 M .54 .94 L .52 .64 M .30 .24 C .16 .26 .10 .36 .13 .46 C .17 .58 .28 .64 .42 .64 C .58 .64 .66 .50 .66 .32 C .66 -.02 .40 -.34 .24 -.62 / M .06 .62 C .06 .82 .14 .94 .28 .94 L .60 .94 M .54 .94 L .52 .64 M .30 .24 C .16 .26 .10 .36 .13 .46 C .17 .58 .28 .64 .42 .64 C .58 .64 .66 .54 .66 .42 C .66 .30 .58 .22 .50 .16 / nya: a hooked bar on an open curl whose tail sweeps down to the left
4A / M .06 .94 L .66 .94 M .62 .94 L .60 .30 M .60 .50 C .54 .58 .46 .62 .36 .62 C .17 .62 .07 .48 .07 .30 C .07 -.02 .34 -.34 .48 -.62 / M .06 .94 L .66 .94 M .62 .94 L .60 .30 M .60 .50 C .54 .58 .46 .62 .36 .62 C .17 .62 .07 .50 .07 .38 C .07 .28 .16 .20 .28 .16 / tta: the letter ta turned round, its tail sweeping down to the right
4B / M .44 .54 C .28 .54 .10 .62 .06 .82 M .06 .06 L .06 .94 L .44 .94 C .60 .94 .66 .86 .66 .75 C .66 .62 .56 .54 .44 .54 C .50 .42 .60 .32 .74 .25 C .48 .33 .22 .27 .06 .06 / M .44 .56 C .28 .56 .10 .64 .06 .82 M .06 .16 L .06 .94 L .44 .94 C .60 .94 .66 .87 .66 .76 C .66 .64 .56 .56 .44 .56 C .50 .46 .60 .37 .74 .31 C .48 .38 .22 .33 .06 .16 / ttha: the letter tha turned round, two bowls on an upright
4C / M .10 .94 L .74 .94 M .69 .94 L .79 .52 C .56 .50 .32 .58 .18 .44 C .04 .28 .06 -.20 .06 -.62 / M .10 .94 L .74 .94 M .69 .94 L .79 .52 C .56 .50 .32 .58 .18 .46 C .08 .36 .06 .28 .06 .16 / dda: the letter da turned round, with its long tail at the left
4E / M .10 .94 L .88 .94 O .56 .45 .28 .25 M .40 .94 C .30 .80 .26 .62 .20 .38 C .10 .02 .06 -.30 .06 -.62 / M .10 .94 L .88 .94 O .56 .45 .28 .25 M .40 .94 C .30 .80 .28 .66 .22 .44 C .17 .32 .12 .24 .07 .16 / nna: the letter na turned round, a ring with a long tail at the left
4F / M .06 .94 L .68 .94 M .10 .94 L .12 .30 M .12 .50 C .18 .58 .26 .62 .36 .62 C .55 .62 .65 .48 .65 .30 C .65 -.02 .38 -.34 .24 -.62 / M .06 .94 L .68 .94 M .10 .94 L .12 .30 M .12 .50 C .18 .58 .26 .62 .36 .62 C .55 .62 .65 .50 .65 .38 C .65 .28 .56 .20 .44 .16 / ta: a bar, a short upright at the left, and an arch whose tail sweeps down to the left
50 / M .34 .94 L .82 .94 M .78 .94 L .78 .08 C .60 .28 .34 .30 .07 .26 L .32 .54 M .36 .94 C .18 .94 .10 .84 .10 .74 C .10 .62 .20 .54 .34 .54 C .54 .54 .70 .62 .77 .78 / M .34 .94 L .82 .94 M .78 .94 L .78 .16 C .60 .34 .34 .36 .07 .32 L .32 .57 M .36 .94 C .18 .94 .10 .86 .10 .76 C .10 .65 .20 .57 .34 .57 C .54 .57 .70 .65 .77 .79 / tha: two bowls, one over the other, on an upright at the right
51 / M .12 .94 L .76 .94 M .17 .94 L .07 .52 C .30 .50 .54 .58 .68 .44 C .82 .28 .80 -.20 .80 -.62 / M .12 .94 L .76 .94 M .17 .94 L .07 .52 C .30 .50 .54 .58 .68 .46 C .78 .36 .80 .28 .80 .16 / da: a bar, a slanting stroke, and an arm that bends down into a long tail
53 / M .06 .94 L .84 .94 O .36 .45 .28 .25 M .52 .94 C .62 .80 .66 .62 .72 .38 C .82 .02 .86 -.30 .86 -.62 / M .06 .94 L .84 .94 O .36 .45 .28 .25 M .52 .94 C .62 .80 .64 .66 .70 .44 C .75 .32 .80 .24 .85 .16 / na: a bar over a ring, with a long tail that runs down its right side
54 / M .12 .94 L .32 .94 M .66 .94 L .84 .94 M .18 .94 L .07 .52 C .38 .55 .64 .44 .80 .16 L .80 .94 / - / pa: like the letter ba with a gap in the bar
55 / M .12 .94 L .32 .94 M .66 .94 L .84 .94 M .18 .94 L .07 .52 C .38 .55 .64 .44 .80 .16 L .80 .94 M .40 .52 L .78 .84 / - / pha: the letter pa with a slanting stroke across the corner
56 / M .12 .94 L .84 .94 M .18 .94 L .07 .52 C .38 .55 .64 .44 .80 .16 L .80 .94 / - / ba: a closed shape under a bar, whose foot falls to the right
58 / M .12 .94 L .54 .94 M .74 .94 L .90 .94 O .29 .46 .23 .25 M .36 .94 L .50 .58 L .86 .16 L .86 .94 / - / ma: a ring under a bar, and a stroke that falls across to an upright at the right
59 / M .16 .94 L .84 .94 L .88 1.12 C .98 1.13 1.06 1.18 1.10 1.30 M .50 .94 L .50 .68 M .06 .68 C .18 .58 .22 .20 .52 .20 C .73 .20 .84 .32 .84 .46 C .84 .60 .74 .68 .60 .68 C .44 .68 .36 .58 .24 .60 / - / tsa: the letter ca with a small flag at the right of its bar
5A / M .16 .94 L .84 .94 L .88 1.12 C .98 1.13 1.06 1.18 1.10 1.30 M .50 .94 L .50 .45 O .28 .45 .22 .25 O .72 .45 .22 .25 / - / tsha: the letter cha with a small flag at the right of its bar
5B / M .12 .94 L .78 .94 L .82 1.12 C .92 1.13 1.00 1.18 1.04 1.30 M .17 .94 L .07 .36 C .40 .42 .66 .34 .84 .08 M .12 .66 L .72 .66 / M .12 .94 L .78 .94 L .82 1.12 C .92 1.13 1.00 1.18 1.04 1.30 M .17 .94 L .07 .40 C .40 .44 .66 .36 .82 .16 M .12 .67 L .72 .67 / dza: the letter ja with a small flag at the right of its bar
5D / M .07 .56 C .05 .78 .12 .94 .28 .94 L .50 .94 M .46 .94 C .52 .78 .46 .66 .36 .62 M .70 .94 C .82 .94 .92 .96 .98 1.03 M .74 .94 L .84 .60 M .32 .60 L .94 .60 M .38 .60 L .26 .16 C .52 .20 .76 .12 .90 -.12 L .90 .60 / M .07 .60 C .05 .80 .12 .94 .28 .94 L .50 .94 M .46 .94 C .52 .82 .46 .72 .36 .66 M .70 .94 C .82 .94 .92 .96 .98 1.03 M .74 .94 L .84 .64 M .32 .64 L .94 .64 M .38 .64 L .28 .34 C .52 .38 .76 .32 .90 .16 L .90 .64 / wa: a hook and an arm over the letter ba
5E / M .28 .94 L .84 .94 M .30 .94 C .14 .90 .06 .74 .06 .54 C .06 .36 .13 .26 .22 .19 O .52 .47 .23 .19 M .78 .94 C .72 .76 .74 .60 .78 .44 C .90 .06 .94 -.30 .94 -.62 / M .28 .94 L .84 .94 M .30 .94 C .14 .90 .06 .74 .06 .54 C .06 .36 .13 .26 .22 .19 O .52 .47 .23 .19 M .78 .94 C .72 .76 .74 .60 .78 .46 C .82 .34 .87 .24 .93 .16 / zha: an open curve round a small ring, with a long tail at the right
5F / M .06 .94 L .80 .94 M .76 .94 L .76 .14 C .60 .36 .34 .42 .06 .38 M .10 .66 L .76 .66 / - / za: three strokes to the left from an upright at the right
60 / M .26 .94 L .76 .94 M .28 .94 C .13 .90 .06 .80 .06 .66 C .06 .54 .11 .46 .18 .40 M .70 .94 C .76 .74 .70 .60 .58 .48 M .34 .46 C .56 .52 .76 .40 .88 .14 / - / the small a: an open curve under a bar, and an arm that falls to the right
61 / M .08 .94 L .16 .94 M .36 .94 L .52 .94 M .76 .94 L .92 .94 M .12 .94 C .04 .70 .06 .42 .26 .42 C .46 .42 .54 .58 .48 .72 C .44 .80 .40 .86 .44 .94 M .46 .54 C .64 .52 .80 .40 .88 .16 L .88 .94 / - / ya: a cup open at the top, and an arm that falls to an upright at the right
62 / M .12 .94 L .74 .94 M .38 .94 L .42 .57 M .06 .52 C .42 .62 .70 .46 .86 .14 / - / ra: a bar, a short stroke, and an arm that falls to the right
63 / M .26 .94 L .54 .94 M .74 .94 L .92 .94 M .28 .94 C .13 .90 .06 .80 .06 .66 C .06 .54 .10 .46 .16 .40 M .50 .94 C .56 .76 .52 .64 .42 .54 M .32 .53 C .58 .54 .78 .42 .88 .16 L .88 .94 / - / la: an open curve, and an arm that falls to an upright at the right
64 / M .32 .94 L .88 .94 M .84 .94 L .84 -.62 M .34 .94 C .26 .84 .22 .74 .22 .62 C .22 .46 .34 .39 .50 .39 C .68 .39 .80 .50 .83 .64 M .23 .56 L .23 .30 M .06 .28 C .20 .32 .30 .26 .36 .14 / M .32 .94 L .88 .94 M .84 .94 L .84 .16 M .34 .94 C .26 .84 .22 .74 .22 .64 C .22 .50 .34 .43 .50 .43 C .68 .43 .80 .52 .83 .66 M .23 .58 L .23 .34 M .06 .30 C .20 .34 .30 .28 .36 .16 / sha: a bowl on a short foot at the left, and a long tail at the right
65 / M .06 .94 L .62 .94 M .10 .94 L .10 -.62 M .60 .94 C .68 .84 .72 .74 .72 .62 C .72 .46 .60 .39 .44 .39 C .26 .39 .14 .50 .11 .64 M .71 .56 L .71 .30 M .88 .28 C .74 .32 .64 .26 .58 .14 / M .06 .94 L .62 .94 M .10 .94 L .10 .16 M .60 .94 C .68 .84 .72 .74 .72 .64 C .72 .50 .60 .43 .44 .43 C .26 .43 .14 .52 .11 .66 M .71 .58 L .71 .34 M .88 .30 C .74 .34 .64 .28 .58 .16 / ssa: the letter sha turned round
66 / M .14 .94 L .52 .94 M .74 .94 L .90 .94 M .28 .94 L .07 .60 C .24 .58 .36 .48 .42 .32 M .38 .94 L .86 .16 L .86 .94 / - / sa: two slanting strokes under a bar, the longer one falling across to an upright at the right
67 / M .12 .94 L .74 .94 M .18 .94 L .07 .54 C .20 .54 .32 .44 .36 .28 M .18 .52 C .26 .60 .34 .64 .46 .64 C .64 .64 .72 .50 .72 .32 C .72 0 .46 -.34 .30 -.62 / M .12 .94 L .74 .94 M .18 .94 L .07 .54 C .20 .54 .32 .44 .36 .28 M .18 .52 C .26 .60 .34 .64 .46 .64 C .64 .64 .72 .52 .72 .40 C .72 .28 .64 .20 .54 .14 / ha: a slanting stroke with a short foot, and an arch whose tail sweeps down to the left
68 / M .06 .94 L .22 .94 M .34 .94 L .74 .94 M .90 .94 L 1.06 .94 M .12 .94 C .02 .62 .04 .20 .32 .20 C .48 .20 .56 .30 .56 .42 C .56 .56 .44 .64 .28 .60 L .46 .94 M .54 .94 L 1.02 .16 L 1.02 .94 / - / the letter a: a curl, and a stroke that falls across to an upright at the right
6A / M .12 .94 L .74 .94 M .38 .94 L .42 .57 M .06 .52 C .42 .62 .70 .46 .86 .14 / - / the full form of ra: the same shape as ra
6B / M .06 .94 L .88 .94 M .74 .94 L .74 .78 C .74 .66 .79 .58 .88 .52 M .45 .94 L .45 .34 M .10 .94 L .10 -.62 / M .06 .94 L .88 .94 M .74 .94 L .74 .78 C .74 .66 .79 .58 .88 .52 M .45 .94 L .45 .34 M .10 .94 L .10 .16 / kka: the letter ka turned round
6C / M .18 .94 L .80 .94 M .54 .94 L .50 .57 M .86 .52 C .50 .62 .22 .46 .06 .14 / - / rra: the letter ra turned round
"""
L_ = {int("0F" + c[0], 16): c[1:] for c in (l.split(" / ") for l in LETTERS_.strip().split("\n"))}
wide = lambda art: max(float(v) for m in re.finditer(r"([MLCO]) ([-\d. ]+)", art) for v in ([m[2].split()[-2]] if m[1] != "O" else [float(m[2].split()[0]) + float(m[2].split()[2])]))
DEEP, REACH = -.84, .86                                    # a letter below: how far down and how tall
below = lambda art, w, dy=DEEP, s=.92: re.sub(r"([MLCO]) ([-\d. ]+)", lambda m: m[1] + " " + " ".join((f"{float(v) * (s if m[1] == 'O' and i == 2 else 1) if m[1] == 'O' and i > 1 else (float(v) - w / 2) * s:.3f}" if i % 2 == 0 else f"{float(v) * REACH if m[1] == 'O' and i > 1 else dy + float(v) * REACH:.3f}") for i, v in enumerate(m[2].split())) + " ", art)
tail = lambda art: re.sub(r"([\d.-]+) (-\.\d+)\b", lambda m: f"{m[1]} {float(m[2]) * .28:.3f}", art)              # under another letter a tail is shorter

rows = []
for u, (long, short, words) in L_.items():
    w = wide(long) + .06; key = f"t={w / 2 - (.10 if u in (0xF59, 0xF5A, 0xF5B) else 0):.2f} b={w / 2:.2f} m={w / 2:.2f} f={w - .10:.2f}"; dense = "W .8 "
    rows.append(f"{u:04X} / {key} / {dense}{long} / {words}")
    if short != "-": rows.append(f"{u:04X}.alt / {key} / {dense}{short} / -")
    s = u + 0x50; tall = short != "-"
    if s in (0xFAD, 0xFB1, 0xFB2): s = {0xFAD: 0xFBA, 0xFB1: 0xFBB, 0xFB2: 0xFBC}[s]
    if u in (0xF6A, 0xF6B, 0xF6C): continue
    rows.append(f"{s:04X} / k=mid nm=0,-.84 nb=0,-.86 / W .7 {below(tail(long) if tall else long, w)} / the letter {words.split(':')[0]} set below another letter{', in full' if s >= 0xFBA else ''}")
    if tall: rows.append(f"{s:04X}.alt / k=mid nm=0,-.84 nb=0,-.86 / W .7 {below(short, w)} / -")
# The breathy letters are a letter with ha below, ksha is ka with ssa below
for u, a, b, words in ((0xF43, 0xF42, 0xF67, "gha: the letter ga with ha below"), (0xF4D, 0xF4C, 0xF67, "ddha: the letter dda with ha below"), (0xF52, 0xF51, 0xF67, "dha: the letter da with ha below"), (0xF57, 0xF56, 0xF67, "bha: the letter ba with ha below"),
                       (0xF5C, 0xF5B, 0xF67, "dzha: the letter dza with ha below"), (0xF69, 0xF40, 0xF65, "kssa: the letter ka with ssa below")):
    top = L_[a][1] if L_[a][1] != "-" else L_[a][0]; w = wide(L_[a][0]) + .06; foot = tail(L_[b][0]); wb = wide(foot) + .06; shift = lambda art, d: re.sub(r"([MLC]) ([-\d. ]+)", lambda m: m[1] + " " + " ".join(f"{float(v) + (d if i % 2 == 0 else 0):.3f}" for i, v in enumerate(m[2].split())) + " ", art)
    two = f"W .7 {top} {shift(below(foot, wb), w / 2)}"; rows.append(f"{u:04X} / t={w / 2 - (.10 if u == 0xF5C else 0):.2f} b={w / 2:.2f},-.84 m={w / 2:.2f},-.84 f={w - .10:.2f} / {two} / {words}")
    rows.append(f"{u + 0x50:04X} / k=mid nm=0,-1.60 nb=0,-1.56 / W .7 {below(top, w)} {below(foot, wb, 2 * DEEP + .06)} / the letter {words} set below another letter")

P = {
    "flag": "M 0 .94 L .04 1.12 C .14 1.13 .22 1.18 .26 1.30", "i": "M -.20 1.32 C -.30 1.22 -.50 1.26 -.50 1.42 C -.50 1.56 -.38 1.63 -.26 1.63 C -.04 1.63 .10 1.38 .24 1.16", "ii": "M .20 1.32 C .30 1.22 .50 1.26 .50 1.42 C .50 1.56 .38 1.63 .26 1.63 C .04 1.63 -.10 1.38 -.24 1.16",
    "e": "M -.44 1.48 C -.16 1.48 .08 1.34 .24 1.16", "o": "M -.48 1.50 C -.28 1.48 -.10 1.34 .02 1.14 C .04 1.36 .18 1.42 .34 1.45 C .48 1.48 .56 1.54 .60 1.64", "moon": "M -.28 1.30 C -.20 1.12 .20 1.12 .28 1.30", "drop": "M .02 1.74 C .12 1.62 .10 1.48 0 1.48 C -.08 1.48 -.12 1.52 -.11 1.58",
    "curl": "M .04 1.14 C .30 1.00 .46 .40 .90 .40 C 1.12 .40 1.22 .53 1.22 .68 C 1.22 .85 1.12 .94 .99 .94 C .87 .94 .79 .86 .79 .76 C .79 .65 .90 .61 .99 .66", "wave": "M .04 .84 C .30 .72 .46 .15 .90 .15 C 1.08 .15 1.18 .24 1.26 .36",
    "u": "M -.44 -.10 C -.24 -.18 -.10 -.48 .14 -.48 C .32 -.48 .42 -.40 .42 -.28 C .42 -.16 .30 -.10 .16 -.14", "slash": "M .04 .16 L .60 .74 C .74 .86 .90 .74 .90 .56 C .90 .46 .86 .38 .80 .32", "nada": "<0F60>",
    "letter": "M .08 .70 C .14 .88 .28 .94 .40 .94 C .56 .94 .64 .86 .64 .74 C .64 .60 .44 .52 .20 .48 C .48 .54 .66 .40 .76 .18 M .18 .14 C .44 .20 .66 .10 .78 -.14", "thunder": "M .32 .74 L .32 1.06 M .08 .84 C .18 1.00 .46 1.00 .56 .84", "bell": "O .42 .80 .08 .08 M .42 .90 L .42 1.06 M .20 .94 C .30 1.04 .54 1.04 .64 .94",
    "om": "M .26 .94 L .74 .94 M .28 .94 C .13 .90 .07 .78 .09 .66 C .10 .56 .16 .50 .24 .46 M .68 .94 C .74 .74 .68 .62 .56 .52 M .40 .52 C .70 .52 .90 .34 .94 .12 M .06 .30 C .34 .16 .44 -.22 .74 -.22 C .94 -.22 1.04 -.12 1.04 .02 C 1.04 .16 .90 .20 .78 .12 <moon .48 0> <drop .48 0>",
    "ring4": "O .17 .86 .13 .13 O .33 .86 .13 .13 O .17 .38 .13 .13 O .33 .38 .13 .13", "loop": "O .21 .40 .15 .17", "cross": "M .06 .22 L .36 .58 M .06 .58 L .36 .22",
}
two, three = [2 * math.pi * i / 3 + .5 for i in range(3)], [2 * math.pi * i / 4 + .4 for i in range(4)]
swirl = lambda turns: " ".join(f"M .5 .5 C {.5 + .20 * math.cos(a - .9):.3f} {.5 + .20 * math.sin(a - .9):.3f} {.5 + .38 * math.cos(a - .6):.3f} {.5 + .38 * math.sin(a - .6):.3f} {.5 + .44 * math.cos(a):.3f} {.5 + .44 * math.sin(a):.3f}" for a in turns)
P["swirl3"], P["swirl4"] = swirl(two), swirl(three)
P["dots3"] = " ".join(f"D {.5 + .25 * math.cos(a + .75):.3f} {.5 + .25 * math.sin(a + .75):.3f} .7" for a in two); P["dots4"] = " ".join(f"D {.5 + .27 * math.cos(a + .5):.3f} {.5 + .27 * math.sin(a + .5):.3f} .6" for a in three)

TABLE = stacked.rows("\n".join(rows) + """
0F62.alt / t=.47 b=.47,.36 m=.47,.36 / W .8 M .12 .94 L .82 .94 M .47 .94 L .47 .36 / -
0F00 / t=.55 b=.55 m=.55 / W .8 <0F68> <o .55 0> O .61 1.74 .13 .13 / the syllable om: the letter a with the sign o and a small ring above
0F01 / t=.5 b=.5 / W .8 M .06 .94 L .22 .94 M .34 .94 L .74 .94 M .12 .94 C .02 .62 .04 .20 .32 .20 C .48 .20 .56 .30 .56 .42 C .56 .56 .44 .64 .28 .60 L .46 .94 M .54 .94 L 1.00 .18 / a mark for a shortened text: the letter a without its right upright
0F02 / - / W .5 <om> O 1.26 .78 .16 .16 O 1.26 .28 .16 .16 / a head mark: a letter with a sweep below, a moon and drop above, and two rings beside it
0F03 / - / W .5 <om> O 1.26 .84 .16 .16 O 1.26 .16 .16 .16 M 1.08 .50 L 1.44 .50 / a head mark: like the one before, with a bar between the two rings
0F04 / - / W .8 <curl> <wave> / the head mark that opens a text: a long curl with a second stroke under it
0F05 / - / W .6 M .04 .62 C .10 .46 .20 .40 .34 .40 C .54 .40 .64 .53 .64 .68 C .64 .85 .54 .94 .41 .94 C .29 .94 .21 .86 .21 .76 C .21 .65 .32 .61 .41 .66 M .04 .36 C .10 .22 .20 .15 .34 .15 C .52 .15 .62 .24 .68 .36 / the second part of the head mark: a short curl with a stroke under it
0F06 / - / W .8 <curl> <wave> M .90 -.12 L .90 -.62 / the head mark with a short stroke below it
0F07 / - / W .8 <curl> M 1.46 .94 L 1.46 .36 D 1.68 .82 D 1.68 .46 M 1.90 .94 L 1.90 .36 / a head mark: a long curl, then two dots between two uprights
0F08 / - / M .06 .76 C .12 .98 .54 1.00 .54 .84 C .54 .72 .18 .76 .18 .62 C .18 .46 .54 .60 .54 .44 C .54 .28 .20 .42 .08 .26 M .32 .36 L .32 -.62 / the snake stroke that opens a topic: a wavy head on a long tail
0F09 / - / W .8 <letter> / a mark that opens a list: a curve like the digit 2 with a second stroke below
0F0A / - / W .5 M .92 1.12 C .40 1.18 .06 .86 .06 .42 C .06 -.06 .36 -.32 .74 -.32 C .96 -.32 1.10 -.26 1.20 -.14 <letter .28 .06 .85 .85> / a mark for a petition: the list mark inside a large open curve
0F0B / - / D .12 .88 1.3 / the tsheg, between syllables: a dot at the top of the line
0F0C / - / D .12 .88 1.3 / the tsheg that doesn't break the line: a dot at the top of the line
0F0D / - / M .08 .94 L .08 -.62 / the shad, the end of a phrase: one long upright
0F0E / - / M .08 .94 L .08 -.62 M .38 .94 L .38 -.62 / the double shad, the end of a topic: two long uprights
0F0F / - / W .8 D .10 .88 1.2 M .10 .58 L .10 -.62 / the shad with a dot above
0F10 / - / W .8 D .10 .88 1.2 D .10 .58 1.2 M .10 .28 L .10 -.62 / the shad with two dots above
0F11 / - / W .8 D .10 .88 1.2 D .42 .88 1.2 D .26 .58 1.2 M .26 .28 L .26 -.62 / the shad with three dots above
0F12 / - / W .3 M .04 .74 L .56 .74 M 1.32 .74 L 1.84 .74 D .74 .74 1 D .94 .74 1 D 1.14 .74 1 M .72 .42 C .72 .60 1.16 .60 1.16 .42 M .94 .26 L .94 -.62 <moon .94 -.18> O .94 1.36 .10 .13 / the ornate shad: a long upright under three dots, with a bar at each side and a moon and ring above
0F13 / - / W .7 O .44 .50 .17 .17 D .44 .90 1.1 D .44 .10 1.1 D .06 .50 1.1 D .82 .50 1.1 / a mark for a note: a ring with four dots round it
0F14 / - / W .6 O .23 .83 .15 .13 M .04 .50 L .42 .50 O .23 .17 .15 .13 / the treasure mark: a bar between two rings
0F15 / - / W .3 M .06 .02 L .06 .94 L .92 .94 L .92 -.14 M .24 .74 L .76 .74 M .24 .54 L .44 .54 M .58 .54 L .76 .54 M .06 .34 L .92 .34 M .06 .14 C .40 .18 .70 .08 .92 -.14 / the chad mark: a square frame with bars inside, its foot falling to the right
0F16 / - / W .3 M .60 .72 L .60 .94 L .06 .94 L .06 -.14 L .84 -.14 M .84 .84 L .84 -.24 M .06 .72 L .38 .72 L .38 .50 L .84 .50 M .06 .28 L .84 .28 M .06 .07 L .84 .07 / the lhag mark: a tall frame with steps and bars inside
0F17 / - / W .4 M .12 .10 L .06 .56 M .12 .10 C .10 .44 .20 .72 .30 .90 M .12 .10 C .22 .44 .42 .72 .54 .92 M .12 .10 C .40 .20 .60 .46 .66 .70 C .70 .84 .80 .92 .94 .94 M .12 .10 C .50 .06 .74 .24 .80 .56 / the tail of a comet: a plume of curved strokes from one point
0F18 / k=bot / W .3 M -.40 -.30 C -.40 -.52 -.12 -.60 -.06 -.40 C -.02 -.24 -.24 -.20 -.22 -.36 C -.18 -.56 .12 -.50 .16 -.30 C .18 -.14 -.02 -.12 .02 -.26 C .08 -.42 .34 -.32 .38 -.10 / a sign of the stars: a small coil below
0F19 / k=bot / M 0 -.12 L 0 -.52 / a sign of the stars: a short stroke below
0F1A / - / W .7 <loop> / a sign for a good throw: one ring
0F1B / - / W .7 <loop> <loop .48 0> / two rings
0F1C / - / W .7 <loop> <loop .48 0> O .45 .82 .15 .17 / three rings, one over two
0F1D / - / W .6 <cross> / a sign for a bad throw: one cross
0F1E / - / W .6 <cross> <cross .48 0> / two crosses
0F1F / - / W .6 <loop> <cross .48 0> / a ring and a cross
0F20 / - / O .33 .62 .27 .30 / the digit zero: a ring
0F21 / - / M .20 .92 C .20 .76 .16 .66 .06 .58 M .20 .92 L .56 .92 C .56 .58 .38 .28 .06 .14 / the digit one: a roof with a short stroke at the left and a long one that falls to the left
0F22 / - / M .07 .72 C .09 .86 .20 .94 .32 .94 C .47 .94 .55 .86 .55 .75 C .55 .60 .38 .52 .14 .42 C .40 .52 .60 .40 .72 .16 / the digit two: a curve at the top and a stroke that falls to the right
0F23 / - / M .08 .78 C .10 .89 .19 .94 .29 .94 C .41 .94 .48 .89 .48 .81 C .48 .72 .40 .67 .22 .67 M .28 .67 C .44 .67 .53 .62 .53 .53 C .53 .43 .36 .38 .12 .32 C .40 .40 .60 .32 .72 .10 / the digit three: two curves, and a stroke that falls to the right
0F24 / - / M .34 .94 L .07 .78 C .24 .48 .50 .36 .92 .36 M .24 .88 C .38 .70 .58 .62 .86 .62 / the digit four: two strokes that curve to the right from a corner at the upper left
0F25 / - / M .16 .94 L .07 .50 C .20 .48 .34 .54 .46 .58 M .48 .94 C .44 .66 .46 .36 .56 .12 / the digit five: an angle at the left of a long stroke
0F26 / - / M .07 .94 C .07 .58 .16 .34 .38 .34 C .54 .34 .62 .44 .62 .55 C .62 .67 .52 .72 .38 .68 C .42 .80 .50 .88 .64 .92 / the digit six: a deep curve whose end curls back and rises to the right
0F27 / - / M .14 .52 C .04 .62 .04 .92 .28 .92 C .44 .92 .48 .80 .43 .66 C .40 .56 .34 .50 .28 .46 C .60 .38 .82 .46 .82 .68 C .82 .78 .80 .86 .75 .94 / the digit seven: a hook and a cup
0F28 / - / M .44 .94 L .08 .58 C .36 .58 .58 .42 .70 .12 / the digit eight: an angle open at the right whose foot falls to the right
0F29 / - / M .11 .12 C .04 .50 .08 .94 .36 .94 C .52 .94 .54 .80 .46 .68 C .40 .60 .34 .56 .28 .50 C .42 .48 .52 .48 .62 .54 / the digit nine: an arch on a long stroke at the left, with a foot inside
0F2A / - / W .6 <0F21 .08 0> <slash .06 .04> / the digit one struck through with a hooked stroke, for a half less than one
0F2B / - / W .6 <0F22 .08 0> <slash .06 .04> / the digit two struck through with a hooked stroke, for a half less than two
0F2C / - / W .6 <0F23 .08 0> <slash .06 .04> / the digit three struck through with a hooked stroke, for a half less than three
0F2D / - / W .6 <0F24 .02 0> <slash .06 .04> / the digit four struck through with a hooked stroke, for a half less than four
0F2E / - / W .6 <0F25 .08 0> <slash .06 .04> / the digit five struck through with a hooked stroke, for a half less than five
0F2F / - / W .6 <0F26 .08 0> <slash .06 .04> / the digit six struck through with a hooked stroke, for a half less than six
0F30 / - / W .6 <0F27 .02 0> <slash .06 .04> / the digit seven struck through with a hooked stroke, for a half less than seven
0F31 / - / W .6 <0F28 .08 0> <slash .06 .04> / the digit eight struck through with a hooked stroke, for a half less than eight
0F32 / - / W .6 <0F29 .08 0> <slash .06 .04> / the digit nine struck through with a hooked stroke, for a half less than nine
0F33 / - / W .6 <0F20 .10 0> <slash .06 .04> / the digit zero struck through with a hooked stroke, for a half less than zero
0F34 / - / W .6 D .12 .88 1.2 M .06 .60 C .16 .60 .26 .52 .32 .40 M .06 .30 C .16 .30 .26 .22 .32 .10 / the sign for a repeat: a dot over two short falling strokes
0F35 / k=bot / W .4 O 0 -.24 .11 .11 M -.30 -.32 C -.22 -.58 .22 -.58 .30 -.32 / a sign of honour: a small ring in a moon below
0F36 / - / D .44 .86 1.3 D .44 .14 1.3 D .08 .50 1.3 D .80 .50 1.3 / a mark for a note: four dots
0F37 / k=bot / O 0 -.27 .14 .14 / a sign of stress: a small ring below
0F38 / - / M .08 .54 C .06 .80 .16 .94 .30 .94 L .42 .94 C .52 .80 .46 .64 .32 .54 C .62 .46 .82 .54 .82 .74 C .82 .83 .80 .90 .77 .96 / a sign of honour: a hook and a cup, like the digit seven
0F39 / k=flag / <flag> / the tsa-phru: a small flag at the right of a letter's bar
0F3A / - / W .6 <curl> O 1.50 .66 .14 .14 <ring4 1.80 .04> / the left ornament round a title: a long curl, a ring, and four small rings that overlap
0F3B / - / W .6 <ring4 0 .04> O .80 .66 .14 .14 <curl 2.32 0 -1 1> / the right ornament round a title: four small rings that overlap, a ring, and a long curl
0F3C / - / M .06 -.62 C .30 -.56 .36 -.40 .36 -.10 L .36 .48 C .36 .76 .50 .88 .74 .90 C .72 1.10 .80 1.18 .94 1.24 C 1.06 1.29 1.12 1.36 1.14 1.48 / the left bracket: a tall stroke whose head steps up to the right
0F3D / - / M 1.14 -.62 C .90 -.56 .84 -.40 .84 -.10 L .84 .48 C .84 .76 .70 .88 .46 .90 C .48 1.10 .40 1.18 .26 1.24 C .14 1.29 .08 1.36 .06 1.48 / the right bracket: a tall stroke whose head steps up to the left
0F3E / - / M .06 .78 C .18 .74 .24 .62 .24 .44 L .24 .04 C .24 -.20 .36 -.36 .58 -.42 / a sign of the stars after a letter: a tall stroke that bends to the right
0F3F / - / M .58 .78 C .46 .74 .40 .62 .40 .44 L .40 .04 C .40 -.20 .28 -.36 .06 -.42 / a sign of the stars before a letter: a tall stroke that bends to the left
0F71 / k=bot nb=0,-.82 / W .7 """ + below(L_[0xF60][0], .94) + """ / the vowel sign aa: the small a below
0F72 / k=top nt=0,.50 / <i> / the vowel sign i: a hook above that falls to the right
0F73 / k=bot / W .7 """ + below(L_[0xF60][0], .94) + """ <i> / the vowel sign ii: the sign i above and the small a below
0F74 / k=bot nb=0,-.46 / <u> / the vowel sign u: a sweep below that curls up at the right
0F75 / k=bot / W .7 """ + below(L_[0xF60][0], .94) + """ <u 0 -.82> / the vowel sign uu: the small a below, and the sign u under it
0F76 / k=bot / W .7 <0FB2> <ii> / the vowel sign vocalic r: the small ra below and the turned sign i above
0F77 / k=bot / W .6 <0FB2> <0F71 0 -.50> <ii> / the vowel sign vocalic rr: the small ra and the small a below, and the turned sign i above
0F78 / k=bot / W .6 <0FB3> <ii> / the vowel sign vocalic l: the letter la below and the turned sign i above
0F79 / k=bot / W .6 <0FB3> <0F71 0 -.80> <ii> / the vowel sign vocalic ll: the letter la and the small a below, and the turned sign i above
0F7A / k=top nt=0,.42 / <e> / the vowel sign e: one stroke above that falls to the right
0F7B / k=top nt=0,.46 / W .8 M -.38 1.60 C -.14 1.60 .10 1.40 .20 1.16 M -.44 1.32 C -.20 1.32 .04 1.26 .20 1.16 / the vowel sign ai: two strokes above that meet at the right
0F7C / k=top nt=0,.42 / <o> / the vowel sign o: a stroke above like a bird in flight
0F7D / k=top nt=0,.58 / W .7 <o> <o 0 .21> / the vowel sign au: two strokes above like birds in flight
0F7E / k=top nt=0,.40 / O 0 1.28 .14 .14 / the sign for a nasal: a small ring above
0F7F / - / W .7 O .22 .78 .16 .16 O .22 .28 .16 .16 / the sign for a breath: two rings after the letter, one over the other
0F80 / k=top nt=0,.50 / <ii> / the turned vowel sign i: a hook above that falls to the left
0F81 / k=bot / W .7 """ + below(L_[0xF60][0], .94) + """ <ii> / the turned vowel sign ii: the turned sign i above and the small a below
0F82 / k=top / W .7 <moon> <drop> / a sign for a nasal: a moon and a drop above
0F83 / k=top / W .7 <moon> O 0 1.52 .12 .12 / a sign for a nasal: a moon and a ring above
0F84 / k=bot / M -.12 -.12 C .06 -.12 .22 -.22 .36 -.44 / the sign that takes the vowel away: a short stroke below that falls to the right
0F85 / - / M .08 .70 C .08 .86 .18 .94 .30 .94 C .44 .94 .50 .87 .50 .78 C .50 .67 .42 .60 .26 .58 M .20 .30 C .12 .40 .14 .56 .30 .58 C .50 .60 .64 .48 .64 .30 C .64 .08 .44 -.10 .12 -.12 C .38 -.16 .56 -.32 .72 -.62 / the paluta, for a dropped vowel: two curves and a long tail that falls to the right
0F86 / k=top / M .02 1.62 C -.08 1.46 .14 1.42 .14 1.29 C .14 1.20 .08 1.16 0 1.16 C -.08 1.16 -.13 1.20 -.13 1.28 / a sign of calling: a small hook above
0F87 / k=top / M 0 1.60 L 0 1.16 M -.09 1.60 L .09 1.60 / a sign of calling: a small nail above
0F88 / t=.42 b=.42,-.2 m=.42,.24 / W .5 M .06 .94 L .78 .94 M .06 .44 L .78 .44 M .14 .94 L .70 .44 M .70 .94 L .14 .44 / a head letter for ka and kha: a cross between two bars
0F89 / t=.46 b=.46,-.2 m=.46,.30 / W .8 M .20 .46 C .04 .60 .02 .94 .24 .94 C .40 .94 .46 .76 .46 .50 C .46 .76 .52 .94 .68 .94 C .84 .94 .90 .84 .90 .72 C .90 .58 .80 .48 .66 .48 / a head letter for pa and pha: two arches, the right one curling in
0F8A / t=.45 b=.45 m=.45 / W .8 M .06 .18 L .06 .94 L .32 .94 L .32 .30 L .58 .30 L .58 .94 L .84 .94 L .84 .18 / a head letter: a square meander
0F8B / t=.46 b=.46,.2 m=.46,.22 / W .8 M .24 .94 L .92 .94 M .26 .94 C .06 .90 .02 .64 .18 .48 M .70 .94 C .76 .74 .72 .62 .56 .52 M .42 .50 C .60 .56 .74 .54 .84 .40 / a head letter: an open curve under a bar
0F8C / t=.46 b=.46,.2 m=.46,.30 / W .8 M .20 .94 C .04 .80 .02 .46 .24 .46 C .40 .46 .46 .64 .46 .90 C .46 .64 .52 .46 .68 .46 C .84 .46 .90 .56 .90 .68 C .90 .82 .80 .92 .66 .92 / a head letter: two bowls, the right one curling in
0F8D / k=mid nm=0,-.62 nb=0,-.58 / W .5 M -.36 -.04 L .36 -.04 M -.36 -.50 L .36 -.50 M -.28 -.04 L .28 -.50 M .28 -.04 L -.28 -.50 / the head letter for ka and kha set below: a cross between two bars
0F8E / k=mid nm=0,-.62 nb=0,-.58 / W .8 <0F89 -.45 -.95 .95 .95> / the head letter for pa and pha set below: two arches
0F8F / k=mid nm=0,-.62 nb=0,-.58 / W .8 <0F8C -.45 -.95 .95 .95> / the head letter with two bowls set below
0FAD / k=mid nm=0,-.48 nb=0,-.62 / M .36 .14 L .36 -.48 M .36 -.10 L -.04 -.25 L .36 -.34 / the small wa below: a triangle on a short stem
0FB1 / k=mid nm=0,-.68 nb=0,-.80 / W .7 M -.50 -.10 C -.34 -.20 -.12 -.22 .02 -.22 C .20 -.22 .36 -.18 .36 -.02 L .36 .14 M -.50 -.10 C -.40 -.44 -.18 -.64 .06 -.64 C .30 -.64 .48 -.44 .60 -.16 / the small ya below: two bowls, one in the other
0FB2 / k=mid nm=0,-.52 nb=0,-.64 / M -.44 -.14 C -.32 -.08 -.24 -.08 -.14 -.09 C .08 -.12 .24 -.24 .36 -.48 L .36 .14 / the small ra below: a stroke that falls to a short upright at the right
0FBE / - / M .06 .94 L .94 .06 M .06 .06 L .94 .94 / the ku ru kha: a large cross
0FBF / - / W .6 M .06 .94 L .94 .06 M .06 .06 L .94 .94 D .50 .90 1.1 D .50 .10 1.1 D .10 .50 1.1 D .90 .50 1.1 / the ku ru kha with a dot in each corner
0FC0 / - / O .50 .50 .44 .36 / the sign of a heavy beat: a wide ring
0FC1 / - / O .36 .50 .30 .24 / the sign of a light beat: a small wide ring
0FC2 / - / W .5 O .50 .50 .27 .27 M .50 .94 C .82 .96 .98 .80 .94 .62 C .92 .54 .86 .50 .77 .50 M .50 .06 C .18 .04 .02 .20 .06 .38 C .08 .46 .14 .50 .23 .50 D .50 .94 1 D .50 .06 1 / the sign of a small drum: a ring with an arm that ends in a dot at each side
0FC3 / - / W .4 O .50 .50 .44 .44 O .50 .50 .24 .24 M .50 .50 L .50 .06 / the sign of a small cymbal: a ring in a ring, with a stroke from the middle to the foot
0FC4 / - / W .4 M .20 .56 C .20 .20 .18 .10 .06 -.08 C .30 -.16 .54 -.16 .78 -.08 C .66 .10 .64 .20 .64 .56 C .60 .70 .24 .70 .20 .56 M .20 .34 L .64 .34 <bell> / a bell with a small crown
0FC5 / - / W .3 O .32 .46 .26 .26 <dots3 -.03 .11 .70 .70> <thunder> M .32 .18 L .32 -.14 M .08 .08 C .18 -.08 .46 -.08 .56 .08 / the vajra: a ring with three dots, and a crown above and below
0FC6 / k=bot / W .2 M 0 -.12 C -.18 -.24 -.18 -.42 0 -.56 C .18 -.42 .18 -.24 0 -.12 M -.30 -.12 C -.40 -.32 -.24 -.52 0 -.56 M .30 -.12 C .40 -.32 .24 -.52 0 -.56 M -.58 -.10 C -.56 -.40 -.30 -.56 0 -.56 C .30 -.56 .56 -.40 .58 -.10 / a lotus seat below: a row of petals
0FC7 / - / W .3 <0FC5 .30 0> M .34 .46 L .04 .46 M .14 .22 C .02 .36 .02 .56 .14 .70 M .90 .46 L 1.20 .46 M 1.10 .22 C 1.22 .36 1.22 .56 1.10 .70 / the double vajra: a ring with three dots, and a crown on all four sides
0FC8 / - / W .4 M .12 .60 L .42 -.14 L .72 .60 L .12 .60 M .42 .58 L .42 .26 <bell> / the ritual dagger: a blade pointing down under a crown
0FC9 / - / W .6 M .06 .56 C .06 1.06 .84 1.06 .84 .56 L .84 .26 C .84 .11 .77 .06 .64 .06 L .26 .06 C .13 .06 .06 .11 .06 .26 L .06 .56 M .12 .76 C .20 .54 .70 .54 .78 .76 D .45 .80 1 / a jewel: a tall rounded shape with a dot at its top
0FCA / - / W .5 O .50 .50 .44 .44 M .06 .50 C .14 .74 .50 .76 .50 .50 C .50 .24 .86 .26 .94 .50 D .28 .46 1 D .72 .54 1 / a jewel of two swirls: a ring parted by a wave, with a dot in each half
0FCB / - / W .6 O .50 .50 .44 .44 <swirl3> <dots3> / a jewel of three swirls: a ring parted in three, with three dots
0FCC / - / W .5 O .50 .50 .44 .44 <swirl4> <dots4> / a jewel of four swirls: a ring parted in four, with four dots
0FCE / - / W .6 <cross> <loop .48 0> / a cross and a ring
0FCF / - / W .6 <cross> <cross .48 0> <cross .24 .42> / three crosses, one over two
0FD0 / - / W .7 M .06 .60 C .14 .84 .34 .94 .56 .94 C 1.00 .94 1.20 .48 1.84 .48 M .66 .92 C .80 .84 .78 .64 .56 .56 C .44 .52 .34 .50 .24 .48 C .52 .54 .72 .42 .84 .20 M .24 .16 C .48 .22 .72 .12 .86 -.12 / a mark that opens an order: the list mark with a long wave to the right
0FD1 / - / W .7 M .08 .78 C .14 .89 .24 .94 .36 .94 C .50 .94 .56 .86 .54 .78 C .52 .68 .34 .66 .16 .62 C .42 .68 .60 .58 .70 .38 M .12 .36 C .36 .42 .56 .34 .68 .14 M .34 .38 C .46 .26 .46 .14 .36 .02 C .28 -.08 .26 -.18 .30 -.28 C .36 -.44 .48 -.56 .66 -.62 / a mark that opens a letter: the list mark on a tail that swings down to the right
0FD2 / - / D .12 .88 1.3 D .12 .34 1.3 / the double tsheg: two dots, one over the other
0FD3 / - / W .8 <curl> / the head mark in its simple form: a long curl
0FD4 / - / W .6 M .04 .62 C .10 .46 .20 .40 .34 .40 C .54 .40 .64 .53 .64 .68 C .64 .85 .54 .94 .41 .94 C .29 .94 .21 .86 .21 .76 C .21 .65 .32 .61 .41 .66 / the second part of the simple head mark: a short curl
0FD5 / - / W .9 M .06 .94 L .06 .50 L .94 .50 L .94 .06 M .94 .94 L .50 .94 L .50 .06 L .06 .06 / the g.yung drung, a sign of good fortune: a cross with bent arms, turning to the right
0FD6 / - / W .9 M .94 .94 L .94 .50 L .06 .50 L .06 .06 M .06 .94 L .50 .94 L .50 .06 L .94 .06 / the g.yung drung, a sign of good fortune: a cross with bent arms, turning to the left
0FD7 / - / W .5 M .06 .94 L .06 .50 L .94 .50 L .94 .06 M .94 .94 L .50 .94 L .50 .06 L .06 .06 D .28 .74 .8 D .72 .74 .8 D .28 .26 .8 D .72 .26 .8 / the g.yung drung turning to the right, with four dots
0FD8 / - / W .5 M .94 .94 L .94 .50 L .06 .50 L .06 .06 M .06 .94 L .50 .94 L .50 .06 L .94 .06 D .28 .74 .8 D .72 .74 .8 D .28 .26 .8 D .72 .26 .8 / the g.yung drung turning to the left, with four dots
0FD9 / - / F .04 .78 .24 .90 .24 .66 F .28 .52 .48 .64 .48 .40 F .58 .38 .78 .50 .78 .26 / the sign that opens a note: three small triangles that point left, going down
0FDA / - / F .78 .78 .58 .90 .58 .66 F .54 .52 .34 .64 .34 .40 F .24 .38 .04 .50 .04 .26 / the sign that closes a note: three small triangles that point right, going up
25CC / t=.5 b=.5 m=.5 f=.80 / D .92 .55 .5 D .864 .73 .5 D .71 .87 .5 D .5 .92 .5 D .29 .87 .5 D .136 .73 .5 D .08 .55 .5 D .136 .37 .5 D .29 .23 .5 D .5 .18 .5 D .71 .23 .5 D .864 .37 .5 / the dotted circle that holds a sign with no letter
""")


def seats(name, keys, width):
    """Signs sit over and under the middle; the small flag at the end of the bar."""
    x = (width + .06) / 2; f = stacked.point(keys["f"]) if "f" in keys else (width - .10, 0); return dict(top=(x, 0), bot=(x, 0), mid=(x, 0), flag=f)


stacked.fill(globals(), TABLE, seats, K, P)
ABOUT = """Tibetan letters hang from short bars at the top. Many have a long tail below the line. A second or third consonant stands below the first, in the same shape, and the tail above it is cut short. Vowel signs stand above or below the whole stack, and a dot at the top of the line parts the syllables."""

n = stacked.glyph
B = lambda names: "[" + " ".join(n(x) for x in names) + "]"
KIND = {x: r[1].get("k") for x, r in TABLE.items()}
UNDER = [x for x in TABLE if KIND[x] in ("mid", "bot")]; OVER = [x for x in TABLE if KIND[x] in ("top", "flag")]
SHORT = [x[:-4] for x in TABLE if x.endswith(".alt") and x != "0F62.alt"]
FULL = ("0F71", "0F99", "0F99.alt", "0FAD", "0FB1", "0FB2", "0FB3")                       # what stands below the full shape of ra; all other letters take the short one


def features(met, k):
    split = {"0F73": "0F71 0F72", "0F75": "0F71 0F74", "0F76": "0FB2 0F80", "0F77": "0FB2 0F71 0F80", "0F78": "0FB3 0F80", "0F79": "0FB3 0F71 0F80", "0F81": "0F71 0F80"}; over = B(OVER)
    L = ["feature ccmp {", *(f" sub {n(a)} by {' '.join(n(x) for x in b.split())};" for a, b in split.items()), "} ccmp;", "feature blws {", " lookup SHORT {", *(f"  sub {n(x)}' {c}{B(UNDER)} by {n(x + '.alt')};" for x in SHORT for c in ("", over + " ")), " } SHORT;", " lookup RA {", f"  sub {n('0F62')}' {B([x for x in UNDER if KIND[x] == 'mid' and x not in FULL])} by {n('0F62.alt')};", " } RA;", "} blws;"]
    return "\n".join(L) + "\n"


_c = "".join(map(chr, L_)).replace("ཪ", "")
_all = [c for c in map(chr, sorted(u for u, *_ in TABLE.values() if u)) if c != "\u25cc"]
QA = dict(
    code="Tibt", ocr="bod", again=True, letters=[*_c], words="tesseract:bod", ref="པ", joined=False, bases=[*_c],
    trusted=["npm/noto-serif-tibetan", "npm/jomolhari", "tibetan-machine/TibetanMachineUni.ttf"],
    marks=[*"ིེོུ", "ྱ", "ྲ", "ླ", "ྭ", "ྱི", "ྲུ", "ཱི", "ཾ", "ྒ", "ྐྱ"], leading=2.6, room=(-1600, 1330), may_meet=("marks touch",), touch="[ྲྱྭ]|ར[ྐ-ྼ]",
    # The start of the Universal Declaration of Human Rights in Tibetan, and syllables with stacks of every kind
    pointed="འགྲོ་བ་མིའི་རིགས་རྒྱུད་ཡོངས་ལ་སྐྱེས་ཙམ་ཉིད་ནས་ཆེ་མཐོངས་དང༌། ཐོབ་ཐངགི་རང་དབང་འདྲ་མཉམ་དུ་ཡོད་ལ། ཁོང་ཚོར་རང་བྱུང་གི་བློ་རྩལ་དང་བསམ་ཚུལ་བཟང་པོ་འདོན་པའི་འོས་བབས་ཀྱང་ཡོད། "
            "བོད་ཡིག བཀྲ་ཤིས་བདེ་ལེགས། རྫོང་ཁ འབྲུག་ཡུལ བསྒྲུབས རྒྱལ་པོ སྤྱན་རས་གཟིགས ཧཱུྃ༔ པདྨེ་ ཨོཾ་མ་ཎི་ གྲྭ་ཚང ལྷ་ས སྔགས རྗེ རྙིང་མ བརྒྱད ༡༢༣༤༥༦༧༨༩༠ ། ༎ ཀྵ གྷ དྷ བྷ ཌྷ ཛྷ ཧྲཱིཿ")
ACCEPTED = {"a sharp corner in bold, drawn like the corners of Arbux Sans's Z, N and M": "ཀཁགཊཋཏཐཔཕབམཝཟལསཧཨཫགྷཌྷདྷབྷཛྷༀ༕༨༱࿄࿈ྐྑྒྔྗྚྛྜྟྠྡྤྥྦྨྫྯླྶྷྸྒྷྜྷྡྷྦྷྫྷྲྀླྀཹྲ", "where two strokes meet": "ཝཡཤཥཀྵ༂༃༈༒༪༬༰༲ྋ࿂ྺྻྴྵྐྵྂ"}      # looked at zoomed in (qa_zoom.py)
