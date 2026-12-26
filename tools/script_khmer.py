"""Arbux Khmer: original drawings for the Khmer script of Cambodia. A preview until native readers approve it.

Letters are stems and bowls under a flag or a bar at the top. Drawn with tools/stacked.py. What every character must look like: docs/scripts/khmer.txt.
Forms with no code: .s is the small second letter (below, or below and to the right), .low hangs one row deeper, .j joins the bar of the letter before it, .alt has no tail.
"""
import stacked

SCRIPT = dict(tag="khmr", lang="km")
GALLERY = ("Asia", "Khmer (Cambodia)", "ខ្មែរ")
METRICS = (1140, -700)
SPACE = 0.80
JOINERS = (0x200B, 0x200C, 0x200D, 0x17B4, 0x17B5)          # the two inherent vowels have a code but never show


class K(stacked.K):
    high = 0.24

    def y(self, v):
        """What stands below is a little flatter than drawn, so that a pile of two is no deeper than in published fonts."""
        return super().y(v if self.kind not in ("mid", "bot", "right") or v > -.14 else -.14 + (v + .14) * .86)


# Pieces that several letters share. fl: the flag down into a stem; uf: a stem up into its flag; loop: the ring at the foot of a left stem
P = {
    "fl": "M .14 .94 L -.01 .94 L -.11 .83 L 0 .67", "uf": "L 0 .67 L -.11 .83 L -.01 .94 L .14 .94", "bar": "M 0 .94 L .74 .94",
    "loop": "M .07 .32 L .16 .32 C .25 .32 .29 .27 .29 .19 C .29 .11 .25 .06 .16 .06 L .07 .06", "arch": "L .07 .44 C .07 .62 .18 .69 .37 .69 C .56 .69 .67 .62 .67 .44 L .67 .06",
    "peaks": "L .07 .76 C .07 .88 .12 .94 .20 .94 C .28 .94 .31 .90 .37 .82 C .43 .90 .46 .94 .54 .94 C .63 .94 .67 .88 .67 .76", "ring": "L .76 .57 C .76 .69 .71 .74 .63 .74 C .54 .74 .49 .68 .49 .59 C .49 .50 .54 .44 .63 .44 L .76 .44",
    "roof": "M .83 .94 L .14 .94 L .04 .83 L .15 .67", "roof_up": "M .76 1.12 L .76 1.04 C .76 .97 .73 .94 .66 .94 L .14 .94 L .04 .83 L .15 .67", "foot": "L .15 .06 L .455 .28 L .76 .06",
    "kha": "M .24 .70 L .20 .70 C .12 .70 .07 .74 .07 .81 C .07 .89 .19 .94 .37 .94 C .57 .94 .68 .87 .68 .74 C .68 .53 .42 .50 .07 .44", "u_foot": "L .07 .28 C .07 .13 .16 .06 .30 .06 C .48 .06 .56 .17 .68 .27 M .68 .38 L .68 .06",
    "da": "M .68 .74 C .68 .87 .57 .94 .38 .94 C .18 .94 .07 .87 .07 .75 C .07 .55 .30 .56 .64 .48 D .63 .47 1.2 M .11 .41 L .11 .32 C .11 .14 .20 .06 .37 .06 C .54 .06 .63 .14 .63 .32 L .63 .46",
    "cup": "L .19 .36 C .19 .15 .30 .06 .485 .06 C .67 .06 .78 .15 .78 .36", "ro": "L .26 .18 C .26 .10 .22 .06 .165 .06 C .11 .06 .07 .10 .07 .18 C .07 .28 .13 .33 .26 .33",
    "i": "M -.31 1.12 L .32 1.12 C .20 1.27 .08 1.33 -.06 1.33 C -.22 1.33 -.31 1.26 -.31 1.12", "aa": "L .30 .94 C .40 .94 .43 .91 .43 .83 L .43 .06", "au": "M .19 1.45 L .32 1.45 C .40 1.45 .43 1.42 .43 1.34 L .43 1.07",
    "e": "<fl .19 0> L .19 .14 C .19 .08 .22 .06 .28 .06 L .38 .06", "tail": "M 0 -.20 L .36 -.20 C .64 -.20 .72 -.36 .96 -.36 C 1.12 -.36 1.22 -.28 1.22 -.14 L 1.02 -.14",
    "curl_s": "M .28 .94 L .20 .94 C .11 .94 .07 .89 .07 .80 C .07 .69 .13 .64 .22 .64 C .40 .64 .46 .94 .62 .94 L .62 .06",
    "curl": "M .26 .88 L .18 .88 C .11 .88 .07 .85 .07 .79 C .07 .71 .13 .67 .22 .67 C .38 .67 .44 .94 .58 .94 L .58 .06", "around": "L .02 1.41 C .18 1.41 .25 1.26 .25 1.08 L .25 -.22 C .25 -.36 .17 -.43 .02 -.43 C -.12 -.43 -.22 -.39 -.22 -.28 L -.22 -.20 L -.34 -.20",
    "around_low": "L .02 1.41 C .18 1.41 .25 1.26 .25 1.08 L .25 -.66 C .25 -.80 .17 -.87 .02 -.87 C -.12 -.87 -.22 -.84 -.22 -.75 L -.22 -.69 L -.34 -.69", "rise": "L .35 0 <uf .35 0>",
}

TABLE = stacked.rows("""
1780 / - / W .7 <bar> M .07 .06 <arch> / ka: a bar over an arch
1781 / - / W .5 <kha> L .07 .30 C .07 .13 .19 .06 .37 .06 C .56 .06 .68 .13 .68 .30 L .68 .36 / kha: a curl and a curve that sweeps back over an open bowl
1782 / - / W .7 <bar> M .07 .06 <arch> M .07 .02 C .07 .18 .16 .27 .29 .27 L .40 .27 / ko: a bar over an arch, with a hook inside at the left foot
1783 / - / W .7 M 0 .94 L .13 .94 C .18 .94 .20 .92 .20 .87 L .20 .36 C .20 .15 .30 .06 .465 .06 C .64 .06 .73 .15 .73 .36 <uf .73 0> M .73 .36 C .73 .15 .84 .06 1.005 .06 C 1.18 .06 1.28 .15 1.28 .36 <uf 1.28 0> / kho: two bowls side by side, the second and third stems with a flag
1784 / t=.46,.18 / W .7 M .16 1.10 L .16 .90 C .16 .76 .24 .70 .38 .70 C .50 .70 .58 .74 .58 .86 D .58 .87 1.3 M .46 .71 C .68 .74 .76 .66 .76 .44 L .76 .06 L .46 .28 L .16 .06 L .16 .45 C .16 .51 .14 .53 .09 .53 L 0 .53 / ngo: a tall stem that curves to a dot, over a frame whose foot is a peak
1785 / - / W .5 <roof> L .15 .36 C .15 .15 .27 .06 .455 .06 C .65 .06 .76 .15 .76 .36 <ring> / ca: a roof, and a bowl whose right side ends in a small ring
1786 / - / W .5 <roof> L .15 .06 M .03 .12 C .06 .20 .10 .25 .18 .25 C .37 .25 .40 .06 .58 .06 C .70 .06 .76 .15 .76 .36 <ring> / cha: a roof, a stem, and a wave at the foot that rises to a small ring
1787 / t=.44,.18 / W .45 <roof_up> <foot> L .76 .72 / co: a roof turned up at the right, over a frame whose foot is a peak
1788 / - / W .7 <loop> L .07 .62 C .07 .84 .16 .94 .32 .94 C .49 .94 .59 .84 .59 .62 L .59 .36 C .59 .15 .69 .06 .86 .06 C 1.03 .06 1.13 .15 1.13 .36 <uf 1.13 0> M 1.13 .36 C 1.13 .15 1.24 .06 1.405 .06 C 1.58 .06 1.68 .15 1.68 .36 <uf 1.68 0> / cho: an arch with a ring at its left foot, then two bowls with flags
1789 / b=.72,-.48 m=.93 / W .5 <loop> <peaks> L .67 .06 M .67 .78 C .71 .89 .82 .94 .93 .94 C 1.12 .94 1.22 .84 1.22 .62 L 1.22 .06 <tail> / nyo: an arch with a peaked top and a ring at its left foot, a second arch, and a wavy tail below that is dropped when a letter stands there
1789.alt / b=.93 m=.93 / W .5 <loop> <peaks> L .67 .06 M .67 .78 C .71 .89 .82 .94 .93 .94 C 1.12 .94 1.22 .84 1.22 .62 L 1.22 .06 / -
178A / t=.38,.18 / W .5 M .07 1.02 L .07 .87 L .56 .87 C .64 .87 .68 .91 .68 .99 L .68 1.12 M .07 .68 L .07 .06 L .375 .28 L .68 .06 L .68 .68 / da: a bar turned up at both ends, over a frame whose foot is a peak
178B / t=.42,.18 / W .7 M 0 .94 L .11 .94 C .16 .94 .18 .92 .18 .87 L .18 .36 C .18 .15 .29 .06 .48 .06 C .67 .06 .78 .15 .78 .36 L .78 .67 L .53 .84 L .63 .94 L .70 .94 C .77 .94 .80 .97 .80 1.04 L .80 1.12 / ttha: a bowl whose right stem ends in a flag that turns up
178C / - / W .35 M .27 .66 L .21 .66 C .12 .66 .07 .71 .07 .80 C .07 .89 .12 .94 .20 .94 C .28 .94 .31 .90 .37 .82 C .43 .90 .46 .94 .54 .94 C .63 .94 .68 .88 .68 .76 C .68 .53 .42 .50 .07 .44 <u_foot> / do: a curve with a peaked top that sweeps back, and a stem at the right foot
178D / - / W .7 <loop> <peaks> L .67 .06 M .67 .32 C .69 .14 .78 .06 .94 .06 C 1.12 .06 1.20 .15 1.20 .36 <uf 1.20 0> / ttho: an arch with a peaked top and a ring at its foot, then a bowl with a flag
178E / m=.93 / W .7 <loop> L .07 .62 C .07 .84 .17 .94 .34 .94 C .52 .94 .62 .84 .62 .62 L .62 .06 L .89 .28 L 1.16 .06 L 1.16 .62 C 1.16 .84 1.26 .94 1.43 .94 C 1.60 .94 1.70 .84 1.70 .62 L 1.70 .06 / nno: two arches joined at the foot by a peak, with a ring at the left foot
178F / - / W .7 <bar> <loop> <arch> / ta: a bar over an arch with a ring at its left foot
1790 / t=.44,.18 / W .5 <roof_up> L .15 .36 C .15 .15 .27 .06 .455 .06 C .65 .06 .76 .15 .76 .36 <ring> / tha: the letter ca with its roof turned up at the right
1791 / - / W .5 <da> / to: a curve that ends in a dot at the right, over an open bowl
1792 / - / W .5 <roof> <foot> <ring> / tho: a roof over a frame whose foot is a peak and whose right side ends in a small ring
1793 / - / W .25 M .50 .66 L .56 .66 C .65 .66 .68 .71 .68 .79 C .68 .89 .57 .94 .38 .94 C .18 .94 .07 .88 .07 .74 C .07 .45 .69 .57 .69 .28 C .69 .13 .61 .06 .50 .06 C .34 .06 .32 .25 .07 .25 M .07 .42 L .07 .06 / no: a curve like an S whose foot rolls back in a wave to a short stem at the left
1794 / - / W .7 <fl .19 0> <cup> <uf .78 0> / ba: a bowl with a flag on both stems
1795 / t=.44,.18 / W .5 <roof_up> <foot> <ring> / pha: the letter tho with its roof turned up at the right
1796 / - / W .7 <loop> <peaks> L .67 .06 / po: an arch with a peaked top and a ring at its left foot
1797 / - / W .7 <bar .14 0> M .02 .16 C .04 .09 .08 .06 .13 .06 C .22 .06 .26 .11 .26 .20 C .26 .32 .20 .34 .20 .46 C .20 .62 .31 .69 .50 .69 C .69 .69 .80 .62 .80 .44 L .80 .06 / pho: a bar over an arch whose left foot curls out
1798 / - / W .7 <fl .19 0> <cup> <uf .78 0> M .19 .50 L .78 .50 / mo: the letter ba with a bar across
1799 / - / W .7 M .27 .94 L .17 .94 C .10 .94 .07 .91 .07 .85 L .07 .36 C .07 .15 .17 .06 .34 .06 C .51 .06 .61 .15 .61 .36 <uf .61 0> M .61 .36 C .61 .15 .73 .06 .89 .06 C 1.07 .06 1.17 .15 1.17 .36 <uf 1.17 0> / yo: two bowls side by side
179A / t=.24 b=.18 m=.24 / W .45 <fl .26 0> <ro> / ro: a stem with a flag and a ring at its left foot
179B / - / W .7 <loop> L .07 .62 C .07 .84 .17 .94 .33 .94 C .49 .94 .59 .84 .59 .62 L .59 .36 C .59 .15 .70 .06 .87 .06 C 1.04 .06 1.15 .15 1.15 .36 <uf 1.15 0> / lo: an arch with a ring at its left foot, then a bowl with a flag
179C / t=.24,.18 b=.18 m=.24 / W .45 M .40 1.12 L .40 1.05 C .40 .97 .37 .94 .30 .94 L .25 .94 L .15 .83 L .26 .67 <ro> / vo: the letter ro with its flag turned up
179D / - / W .4 <bar> M .07 .06 <arch> M .07 .02 C .07 .18 .14 .27 .24 .27 L .30 .27 M .52 .27 L .86 .27 / sha: the letter ko with a short bar across its right stem
179E / - / W .7 <fl .19 0> <cup> <uf .78 0> M .57 .50 L .96 .50 / sso: the letter ba with a short bar across its right stem
179F / - / W .7 M .60 .94 L .14 .94 L .04 .83 L .13 .68 <loop> L .07 .44 C .07 .62 .17 .69 .34 .69 C .52 .69 .62 .62 .62 .44 L .62 .32 C .62 .14 .72 .06 .885 .06 C 1.06 .06 1.16 .15 1.16 .36 <uf 1.16 0> / sa: a bar over an arch with a ring at its left foot, then a bowl with a flag
17A0 / - / W .7 <fl .19 0> L .19 .36 C .19 .15 .30 .06 .465 .06 C .64 .06 .74 .15 .74 .36 L .74 .64 C .74 .85 .85 .94 1.015 .94 C 1.19 .94 1.29 .85 1.29 .62 L 1.29 .06 / ha: a bowl with a flag that rises into an arch
17A1 / b=.78,-.42 m=.78,-.35 / W .45 <da> <fl 1.09 0> L 1.09 -.37 L .80 -.17 L .52 -.37 L .52 -.22 C .52 -.16 .50 -.14 .46 -.14 L .38 -.14 / la: the letter to, and a stem with a flag that runs below the line into a peak
17A2 / - / W .7 <fl .19 0> L .19 .14 C .19 .08 .17 .06 .11 .06 L .02 .06 M .19 .50 L .78 .50 <fl .78 0> L .78 .14 C .78 .08 .76 .06 .70 .06 L .61 .06 / qa: two stems with flags and feet, joined by a bar
17A3 / - / W .7 <17A2> / the old vowel aq: like the letter qa
17A4 / t=1.0 / W .7 <17A2> M .80 .94 L 1.16 .94 C 1.26 .94 1.29 .91 1.29 .83 L 1.29 .06 / the old vowel aa: the letter qa joined to the sign aa
17A5 / t=.46,.18 / W .5 M .76 1.17 L .76 1.05 C .76 .97 .73 .94 .66 .94 L .14 .94 L .05 .88 L .12 .82 <loop .09 0> <arch .09 0> / the vowel i: the letter ta with a roof turned up at the right
17A6 / - / W .7 <loop> L .07 .62 C .07 .84 .17 .94 .37 .94 C .57 .94 .67 .84 .67 .62 L .67 .06 M .68 1.58 L .68 1.24 M .68 1.30 L .92 1.30 C 1.10 1.30 1.18 1.22 1.18 1.04 L 1.18 -.18 C 1.18 -.34 1.10 -.40 .94 -.40 C .76 -.40 .70 -.32 .66 -.22 C .62 -.16 .50 -.15 .37 -.15 C .18 -.15 .10 -.19 .10 -.30 L .10 -.40 L .24 -.40 / the vowel ii: an arch with a ring at its left foot, and a long stroke that runs round it from above to below
17A7 / - / W .5 <kha> <u_foot> / the vowel u: like the letter kha with a stem at the right foot
17A8 / - / W .5 <kha> <u_foot> M 0 1.20 L .74 1.20 / the vowel uk: the vowel u with a bar above
17A9 / - / W .5 <kha> <u_foot> M .93 .41 L .93 .06 / the vowel uu: the vowel u with a second short stem
17AA / - / W .5 <kha .08 0> <u_foot .08 0> M .76 1.50 L .76 1.38 C .76 1.31 .73 1.28 .66 1.28 L .16 1.28 L .05 1.18 L .13 1.11 / the vowel uuv: the vowel u under a roof turned up at the right
17AB / b=.5,-.40 / W .5 <fl .19 0> <cup> <uf .78 0> M .58 -.14 L .80 -.14 C .80 -.32 .72 -.40 .55 -.40 L .12 -.40 / the vowel ry: the letter ba with a hook below
17AC / b=.5,-.40 / W .5 <fl .19 0> <cup> <uf .78 0> M .58 -.14 L .80 -.14 C .80 -.32 .72 -.40 .55 -.40 L .12 -.40 M .76 -.30 C .80 -.36 .87 -.40 .99 -.41 / the vowel ryy: the vowel ry whose hook has a tail to the right
17AD / b=.4,-.40 / W .5 <loop> <peaks> L .67 .06 M .47 -.14 L .68 -.14 C .68 -.32 .60 -.40 .43 -.40 L 0 -.40 / the vowel ly: the letter po with a hook below
17AE / b=.4,-.40 / W .5 <loop> <peaks> L .67 .06 M .47 -.14 L .68 -.14 C .68 -.32 .60 -.40 .43 -.40 L 0 -.40 M .64 -.30 C .68 -.36 .75 -.40 .87 -.41 / the vowel lyy: the vowel ly whose hook has a tail to the right
17AF / - / W .7 M .16 1.27 L .16 1.08 C .16 .98 .20 .94 .30 .94 L .56 .94 C .70 .94 .76 .88 .76 .74 L .76 .06 L .46 .28 L .16 .06 L .16 .62 C .16 .68 .14 .71 .08 .71 L 0 .71 / the vowel e: a tall stem that bends into a frame whose foot is a peak
17B0 / b=.4,-.36 / W .8 <loop> <peaks> L .67 -.18 C .67 -.28 .62 -.33 .55 -.33 C .47 -.33 .42 -.28 .42 -.20 C .42 -.30 .34 -.36 .25 -.36 C .15 -.36 .10 -.31 .10 -.19 L .67 -.05 / the vowel ai: the letter po on a small double loop below the line
17B1 / - / W .5 <kha .08 0> <u_foot .08 0> M .13 1.11 L .05 1.18 L .16 1.28 L .70 1.28 C .80 1.28 .84 1.21 .85 1.11 / the vowel oo: the vowel u under a roof turned down at the right
17B2 / - / W .35 M .68 .86 C .62 .92 .52 .94 .40 .94 C .18 .94 .07 .86 .07 .66 L .07 .34 C .07 .14 .18 .06 .38 .06 C .58 .06 .70 .14 .70 .28 C .70 .36 .66 .42 .58 .47 M .36 .69 L .66 .69 L .72 .60 L .45 .36 / the second vowel oo: a round bowl open at the right, with an angle inside
17B3 / - / W .5 <kha .08 0> <u_foot .08 0> M .13 1.11 L .05 1.18 L .16 1.28 L .70 1.28 C .80 1.28 .84 1.21 .85 1.11 M .66 1.28 C .54 1.34 .52 1.46 .64 1.54 / the vowel au: the vowel oo with a small hook on its roof
17B6 / t=.22 l=0 / M -.02 .94 <aa> / the vowel sign aa: a stem after the letter, with an arm to the left at its top
17B6.j / t=.22 l=0 / M -.24 .94 <aa> / -
1794_17B6 / t=1.0 b=.5 m=.5 / M .80 .94 L .17 .94 L .07 .83 L .19 .67 L .19 .30 C .19 .13 .26 .06 .38 .06 C .54 .06 .64 .18 .78 .29 M .78 .75 L .78 .06 M .74 .94 <aa .86 0> / -
17B7 / k=top nt=0,.42 / W .6 <i> / the vowel sign i: a flat arch on a bar, above
17B8 / k=top nt=0,.42 / W .6 <i> M .32 1.12 L .32 1.47 / the vowel sign ii: the sign i with a stem up at its right
17B9 / k=top nt=0,.42 / W .6 <i> O .22 1.40 .11 .10 / the vowel sign y: the sign i with a small ring at its right
17BA / k=top nt=0,.42 / W .5 <i> M .32 1.12 L .32 1.47 M .11 1.28 L .11 1.52 / the vowel sign yy: the sign i with two stems up
17BB / k=bot nb=0,-.50 / M -.14 -.14 L .06 -.14 L .06 -.47 / the vowel sign u: a short stem below with an arm to the left
17BC / k=bot nb=0,-.50 / M -.18 -.14 L -.18 -.27 C -.18 -.39 -.11 -.44 0 -.44 C .11 -.44 .18 -.39 .18 -.27 L .18 -.14 / the vowel sign uu: a small cup below
17BD / k=bot nb=0,-.50 / W .7 M -.23 -.14 L -.23 -.46 L 0 -.24 L .23 -.46 L .23 -.14 / the vowel sign ua: a small frame below whose foot is a peak
17BE / k=top nt=0,.42 / W .6 <i> M .32 1.12 L .32 1.47 / the vowel sign oe: the sign e before the letter and the sign ii above it
17BF / l=-.07 r=.40 / W .45 M -.42 1.41 C -.42 1.57 -.32 1.63 -.18 1.63 C -.04 1.63 .04 1.55 .12 1.39 M .06 1.43 L .06 1.72 M .25 1.37 L .25 1.66 M -.42 1.41 <around> / the vowel sign ya: the sign e before the letter, and a long stroke that runs round its right side from two stems above to a hook below
17BF.low / l=-.07 r=.40 / W .45 M -.42 1.41 C -.42 1.57 -.32 1.63 -.18 1.63 C -.04 1.63 .04 1.55 .12 1.39 M .06 1.43 L .06 1.72 M .25 1.37 L .25 1.66 M -.42 1.41 <around_low> / -
17C0 / l=-.07 r=.40 / W .45 M -.27 1.70 L -.27 1.35 M -.27 1.41 <around> / the vowel sign ie: the sign e before the letter, and a long stroke that runs round its right side from one stem above to a hook below
17C0.low / l=-.07 r=.40 / W .45 M -.27 1.70 L -.27 1.35 M -.27 1.41 <around_low> / -
17C1 / r=.42 / W .5 <e> / the vowel sign e: before the letter, a stem with a flag and a foot
17C2 / r=.42 / W .4 <e> M .20 1.36 L .17 1.36 C .08 1.36 .03 1.32 .03 1.24 C .03 1.16 .10 1.12 .19 1.12 C .34 1.12 .42 1.20 .42 1.34 L .42 1.48 / the vowel sign ae: the sign e with a curl above
17C3 / r=.42 / W .4 <e> M 0 1.58 L .08 1.58 L .08 1.40 L .26 1.40 C .36 1.40 .41 1.35 .41 1.26 C .41 1.17 .36 1.12 .26 1.12 L .07 1.12 / the vowel sign ai: the sign e with a stem above that bends to the right and curls back under itself
17C4 / t=.22 l=0 / M -.02 .94 <aa> / the vowel sign oo: the sign e before the letter and the sign aa after it
17C4.j / t=.22 l=0 / M -.24 .94 <aa> / -
1794_17C4 / t=1.0 b=.5 m=.5 / <1794_17B6> / -
17C5 / t=.22 l=0 / M -.02 .94 <aa> <au> / the vowel sign au: the sign e before the letter, and after it the sign aa with a hook above
17C5.j / t=.22 l=0 / M -.24 .94 <aa> <au> / -
1794_17C5 / t=1.0 b=.5 m=.5 / <1794_17B6> <au .86 0> / -
17C6 / k=top nt=0,.42 / O 0 1.26 .15 .15 / the nikahit: a small ring above
17C7 / - / O .21 .77 .15 .15 O .21 .21 .15 .15 / the reahmuk: two small rings after the letter, one over the other
17C8 / - / D .12 .80 1.3 D .12 .20 1.3 / the yuukaleapintu: two dots after the letter, one over the other
17C9 / k=top nt=0,.42 / M -.13 1.13 L -.13 1.40 M .13 1.13 L .13 1.40 / the muusikatoan: two short strokes above
17CA / k=top nt=0,.42 / M -.38 1.22 L -.15 1.22 L 0 1.12 L .15 1.22 L .38 1.22 / the triisap: a bar above that dips in the middle
17CB / k=top nt=0,.42 / M 0 1.13 L 0 1.40 / the bantoc: a short stroke above
17CC / k=top nt=0,.42 / M -.28 1.12 C -.16 1.25 .10 1.27 .28 1.10 M .02 1.22 L .12 1.48 / the robat: a low arch above with a stroke up to the right
17CD / k=top nt=0,.42 / M -.08 1.12 C -.21 1.10 -.28 1.14 -.28 1.22 C -.28 1.30 -.21 1.33 -.10 1.33 C .08 1.33 .27 1.32 .28 1.52 / the toandakhiat: a hook above whose end rises to the right
17CE / k=top nt=0,.42 / M 0 1.13 L 0 1.48 M -.21 1.27 L .21 1.27 / the kakabat: a small cross above
17CF / k=top nt=0,.42 / W .3 M .30 1.54 C .30 1.42 .22 1.40 .06 1.40 C -.18 1.40 -.29 1.32 -.29 1.10 L -.14 1.12 L .02 1.22 L .18 1.12 L .30 1.12 L .30 1.24 / the ahsda: a small arch above with a peaked foot and a stroke up at the right
17D0 / k=top nt=0,.42 / M -.03 1.38 L -.08 1.38 C -.19 1.38 -.25 1.33 -.25 1.25 C -.25 1.16 -.17 1.12 -.06 1.12 C .15 1.12 .25 1.20 .25 1.44 / the samyok sannya: a curl above whose end rises to the right
17D1 / k=top nt=0,.42 / M -.37 1.12 L .37 1.12 / the viriam: a bar above
17D2 / k=bot / M 0 -.14 L 0 -.50 M -.21 -.29 L .21 -.29 / the coeng, the sign that puts the next letter below: a small cross, seen only where it can't do so
17D3 / k=top nt=0,.42 / O 0 1.27 .28 .17 / the bathamasat: a flat ring above
17D4 / - / <curl> / the khan, the full stop: a stem with a curl to the left at its top
17D5 / - / <curl> M .86 .94 L .86 .06 / the bariyoosan, the end of a text: the full stop and a second stem
17D6 / - / W .2 O .27 .82 .14 .14 O .27 .18 .14 .14 M 0 .50 L .54 .50 / the camnuc pii kuuh, a colon: a bar between two small rings
17D7 / - / W .1 M .24 .68 L .19 .68 C .11 .68 .07 .73 .07 .80 C .07 .89 .11 .94 .18 .94 C .26 .94 .29 .90 .35 .82 C .41 .90 .46 .94 .54 .94 C .62 .94 .65 .90 .65 .80 L .65 -.12 C .65 -.26 .58 -.32 .46 -.32 L .34 -.32 / the lek too, the sign for a repeated word: like a small m on a long stem that hooks to the left below the line
17D8 / - / W -.1 <curl> <179B .84 0> <curl 2.20 0> / the beyyal, and so on: the letter lo between two full stops
17D9 / - / W .25 O .45 .50 .38 .44 O .45 .50 .16 .24 / the phnaek muan, the start of a text: a ring inside a ring
17DA / - / M .40 .55 C .56 .55 .64 .63 .64 .75 C .64 .87 .54 .94 .40 .94 C .17 .94 .07 .75 .07 .50 C .07 .22 .18 .06 .39 .06 C .64 .06 .74 .50 1.02 .90 L 1.30 .13 L 1.56 .80 L 1.78 .24 L 1.90 .50 L 2.08 .50 / the koomuut, the end of a text: a curl whose tail runs up and down to the right in falling waves
17DB / - / W .5 <fl .26 0> <ro> M 0 .50 L .50 .50 / the riel sign: the letter ro with a bar across
17DC / - / W .4 M .64 .80 C .70 .98 .62 1.10 .40 1.10 C .18 1.10 .07 1.00 .07 .84 C .07 .56 .74 .64 .74 .32 C .74 .14 .60 .06 .40 .06 C .20 .06 .07 .13 .07 .24 C .07 .34 .14 .38 .25 .38 / the avakrahasanya, for a dropped vowel: a tall S with a curl at its foot
17DD / k=top nt=0,.42 / M -.30 1.13 C -.30 1.22 -.18 1.29 0 1.29 C .18 1.29 .30 1.22 .30 1.06 / the atthacan: a low arch above
17E0 / - / W .7 O .375 .50 .31 .44 / the digit zero: a ring
17E1 / - / W .5 M .40 .50 L .07 .50 L .07 .64 C .07 .85 .18 .94 .37 .94 C .57 .94 .68 .85 .68 .64 L .68 .36 C .68 .15 .57 .06 .37 .06 C .18 .06 .07 .13 .07 .27 / the digit one: a curl that starts inside and runs round to the lower left
17E2 / - / W .7 M 0 1.10 L .07 1.10 C .12 1.15 .14 1.12 .14 1.06 L .14 .36 C .14 .15 .28 .06 .54 .06 C .80 .06 .94 .15 .94 .36 L .94 .94 L .69 .72 L .44 .94 L .44 .55 L .57 .55 / the digit two: a tall stem and a bowl whose right side ends in a small peaked top
17E3 / - / W .7 M .23 .06 L .07 .06 L .07 .62 C .07 .84 .16 .94 .32 .94 C .48 .94 .57 .84 .57 .62 L .57 .06 M .57 .62 C .57 .84 .66 .94 .82 .94 C .98 .94 1.07 .84 1.07 .62 L 1.07 .06 / the digit three: two arches, with a foot at the left
17E4 / - / W .7 M 0 1.10 L .07 1.10 C .12 1.15 .14 1.12 .14 1.06 L .14 .30 C .14 .14 .24 .06 .42 .06 L .74 .06 L .57 .36 L .57 .60 C .57 .69 .60 .73 .69 .73 L .84 .73 / the digit four: a tall stem that turns along the line and back up to a short arm
17E5 / - / W .7 D .23 1.03 1.35 M .76 1.24 L .76 1.04 C .76 .92 .68 .87 .54 .87 C .38 .87 .26 .90 .23 1.02 M .34 .88 C .15 .86 .07 .72 .07 .56 L .07 .34 C .07 .14 .18 .06 .36 .06 L .72 .06 L .50 .34 L .50 .46 C .50 .56 .53 .60 .62 .60 L .77 .60 / the digit five: a dot, an arm that turns up, and below it a bowl like the digit four
17E6 / - / W .7 M .07 .74 L .07 1.24 M .07 .94 L .40 .94 C .59 .94 .68 .85 .68 .66 L .68 .36 C .68 .15 .57 .06 .37 .06 C .18 .06 .07 .15 .07 .34 C .07 .48 .16 .53 .28 .53 L .42 .53 / the digit six: a short stem at the upper left, and a curve that runs round to the inside
17E7 / - / W .7 M .23 .06 L .07 .06 <peaks> L .67 .28 C .67 .13 .72 .06 .82 .06 C .92 .06 .97 .13 .97 .28 L .97 1.24 / the digit seven: an arch with a peaked top that turns up at the right into a tall stem
17E8 / - / W .7 M .68 1.24 L .68 .82 M .68 .94 L .36 .94 C .16 .94 .07 .84 .07 .64 L .07 .06 L .375 .28 L .68 .06 L .68 .56 L .38 .56 / the digit eight: an arch turned up at the right, on a frame whose foot is a peak
17E9 / - / W .5 M .68 1.24 L .68 .80 M .68 .94 L .36 .94 C .16 .94 .07 .88 .07 .77 C .07 .65 .16 .59 .36 .59 L .62 .59 M .36 .59 C .16 .59 .07 .50 .07 .34 C .07 .14 .18 .06 .38 .06 C .58 .06 .68 .13 .68 .23 C .68 .34 .60 .38 .36 .38 / the digit nine: two curves open at the right, one over the other, with a stem up at the right
17F0 / - / O .25 .30 .19 .25 / the lek attak zero: a small ring
17F1 / - / M .05 0 L .27 .56 L .49 0 / the lek attak one: a small peak
17F2 / - / M .07 .60 L .07 0 / the lek attak two: a short stem
17F3 / - / M .05 0 L .25 .56 L .48 .05 L .71 .56 L .92 0 / the lek attak three: two small peaks
17F4 / - / M .05 .61 L .27 .05 L .49 .61 / the lek attak four: a small V
17F5 / - / M .05 .60 C .16 .42 .44 .36 .44 .20 C .44 .11 .37 .06 .27 .06 C .17 .06 .10 .11 .10 .20 C .10 .36 .38 .42 .49 .60 / the lek attak five: a small loop with two arms up
17F6 / - / M .04 .60 L .26 0 / the lek attak six: a short stroke that falls to the right
17F7 / - / M .05 0 L .24 .56 L .46 .05 L .66 .61 / the lek attak seven: a small N
17F8 / - / M .04 0 L .26 .60 / the lek attak eight: a short stroke that rises to the right
17F9 / - / M .50 .44 L .08 .06 L .36 .06 C .50 .06 .57 -.01 .57 -.10 C .57 -.20 .48 -.25 .32 -.25 / the lek attak nine: a small angle whose foot curls round below the line
25CC / - / D .92 .5 .5 D .864 .71 .5 D .71 .864 .5 D .5 .92 .5 D .29 .864 .5 D .136 .71 .5 D .08 .5 .5 D .136 .29 .5 D .29 .136 .5 D .5 .08 .5 D .71 .136 .5 D .864 .29 .5 / the dotted circle that holds a sign with no letter
1780.s / k=mid / M -.29 -.47 L -.29 -.32 C -.29 -.19 -.20 -.14 .01 -.14 C .22 -.14 .31 -.19 .31 -.32 L .31 -.47 / -
1781.s / k=mid / W .45 M -.26 -.27 C -.25 -.17 -.14 -.14 .01 -.14 C .20 -.14 .29 -.16 .29 -.22 C .29 -.32 -.28 -.29 -.28 -.42 C -.28 -.50 -.16 -.52 .01 -.52 C .20 -.52 .29 -.44 .29 -.37 / -
1782.s / k=mid / W .8 M -.29 -.47 L -.29 -.32 C -.29 -.19 -.20 -.14 .01 -.14 C .22 -.14 .31 -.19 .31 -.32 L .31 -.47 M -.29 -.50 L .02 -.34 / -
1783.s / k=right / M -.44 -.14 L -.31 -.14 L -.31 -.28 C -.31 -.40 -.25 -.45 -.14 -.45 C -.03 -.45 .03 -.40 .03 -.28 L .03 -.14 M .03 -.28 C .03 -.40 .08 -.45 .18 -.45 C .30 -.45 .35 -.40 .35 -.26 <rise> / -
1784.s / k=mid / M 0 -.24 C -.17 -.22 -.27 -.29 -.27 -.36 C -.27 -.43 -.16 -.47 -.02 -.47 C .20 -.47 .31 -.33 .31 -.08 / -
1785.s / k=mid / M -.04 -.14 C -.10 -.22 -.29 -.29 -.29 -.38 C -.29 -.45 -.20 -.47 -.08 -.47 C .10 -.47 .16 -.36 .27 -.36 M .22 -.22 L .34 -.47 D .21 -.21 1.25 / -
1786.s / k=mid / W .8 M -.21 -.14 L -.21 -.42 D -.23 -.44 1.2 M -.21 -.30 C .02 -.28 .02 -.47 .18 -.47 C .28 -.47 .31 -.41 .31 -.32 L .31 -.14 L .16 -.14 / -
1787.s / k=mid / W .8 M -.10 -.13 C -.23 -.13 -.29 -.20 -.29 -.30 C -.29 -.42 -.22 -.47 -.12 -.47 C -.04 -.47 .01 -.42 .02 -.32 C .04 -.42 .10 -.47 .18 -.47 C .29 -.47 .34 -.41 .34 -.30 L .34 -.24 M .20 -.24 L .47 -.24 D .20 -.23 1.3 / -
1788.s / k=right / W .8 M -.54 -.45 L -.66 -.45 L -.66 -.28 C -.66 -.18 -.61 -.14 -.52 -.14 C -.43 -.14 -.38 -.18 -.38 -.26 L -.38 -.32 C -.38 -.41 -.32 -.45 -.21 -.45 C -.08 -.45 -.02 -.41 -.02 -.32 L -.02 -.14 M -.02 -.32 C -.02 -.41 .05 -.45 .17 -.45 C .30 -.45 .35 -.41 .35 -.28 <rise> / -
1789.s / k=mid / M -.33 -.19 C -.05 -.19 -.02 -.47 .20 -.47 C .31 -.47 .36 -.41 .36 -.32 L .36 -.14 L .12 -.14 / -
1789.nyo / k=mid / W .3 M -.52 -.26 L -.58 -.26 L -.58 -.13 L -.52 -.13 L -.38 -.20 L -.24 -.13 L -.18 -.13 L -.18 -.32 M -.18 -.13 L .28 -.13 L .28 -.32 M -.60 -.43 L -.20 -.43 C .04 -.43 .04 -.55 .18 -.55 C .27 -.55 .31 -.52 .31 -.42 L .20 -.42 / -
178A.s / k=mid / <178F.s> / -
178B.s / k=mid / W .5 M .47 -.18 L -.25 -.18 L -.25 -.47 L .03 -.31 L .31 -.47 L .31 -.14 / -
178C.s / k=mid / W .3 M -.16 -.28 L -.26 -.28 L -.26 -.13 L -.17 -.13 L .02 -.20 L .21 -.13 L .30 -.13 L .30 -.25 L -.27 -.37 L -.27 -.50 L .30 -.43 M .30 -.36 L .30 -.50 / -
178D.s / k=right / W .8 M -.54 -.45 L -.66 -.45 L -.66 -.14 L -.60 -.14 L -.415 -.28 L -.23 -.14 L -.17 -.14 L -.17 -.50 M -.17 -.28 L .35 -.32 M .35 -.50 <rise> / -
178E.s / k=mid / W .8 M -.42 -.47 L -.53 -.47 L -.53 -.32 C -.53 -.19 -.48 -.14 -.37 -.14 C -.26 -.14 -.22 -.19 -.22 -.32 L -.22 -.47 L .01 -.31 L .24 -.47 L .24 -.32 C .24 -.19 .28 -.14 .39 -.14 C .50 -.14 .55 -.19 .55 -.32 L .55 -.47 / -
178F.s / k=mid / M .01 -.47 L -.29 -.47 L -.29 -.32 C -.29 -.19 -.20 -.14 .01 -.14 C .22 -.14 .31 -.19 .31 -.32 L .31 -.47 / -
1790.s / k=mid / M -.10 -.47 L -.27 -.47 C -.27 -.28 -.22 -.14 -.05 -.14 C .18 -.14 .16 -.47 .42 -.47 / -
1791.s / k=mid / W .4 M .15 -.14 L .31 -.14 C .31 -.24 .20 -.24 .02 -.26 C -.20 -.28 -.28 -.30 -.28 -.36 C -.28 -.43 -.20 -.44 -.05 -.42 L .31 -.36 L .31 -.47 L .18 -.47 / -
1792.s / k=mid / W .5 M .31 -.15 L -.28 -.28 C -.30 -.40 -.22 -.47 -.11 -.47 C 0 -.47 .05 -.42 .05 -.34 M .05 -.22 L .05 -.34 C .05 -.40 .10 -.43 .17 -.43 C .27 -.43 .31 -.37 .31 -.27 L .31 -.15 / -
1793.s / k=mid  / W .4 M .44 -.23 L -.16 -.23 C -.25 -.23 -.30 -.27 -.30 -.33 C -.30 -.40 -.25 -.43 -.16 -.43 L .20 -.41 M .21 -.14 L .21 -.42 D .23 -.42 1.25 / -
1794.s / k=right / M -.01 -.14 L -.16 -.14 L -.16 -.45 L .095 -.27 L .35 -.45 <rise> / -
1795.s / k=mid / M -.25 -.14 L -.25 -.47 L .03 -.27 L .31 -.47 L .31 -.14 L .13 -.14 / -
1796.s / k=mid / M -.10 -.47 L -.24 -.47 L -.24 -.14 L -.17 -.14 L .035 -.30 L .24 -.14 L .31 -.14 L .31 -.47 / -
1797.s / k=mid / M -.35 -.47 L -.20 -.47 L -.20 -.32 C -.20 -.19 -.11 -.14 .07 -.14 C .26 -.14 .35 -.19 .35 -.32 L .35 -.47 / -
1798.s / k=mid / M -.30 -.32 L .30 -.32 M .30 -.14 L .30 -.42 D .32 -.43 1.3 / -
1799.s / k=right / M -.10 -.10 L -.10 -.24 C -.10 -.38 -.02 -.45 .12 -.45 C .27 -.45 .35 -.38 .35 -.22 <rise> / -
179A.s / r=.40 / W .5 <fl .19 0> L .19 -.22 C .19 -.38 .28 -.46 .43 -.46 C .58 -.46 .66 -.39 .66 -.29 L .66 -.20 / -
179A.s.low / r=.40 / W 0 <fl .19 0> L .19 -.64 C .19 -.86 .28 -.94 .43 -.94 C .58 -.94 .66 -.90 .66 -.84 L .66 -.80 / -
179B.s / k=mid / M -.26 -.47 L -.26 -.36 C -.26 -.20 -.22 -.14 -.13 -.14 C .04 -.14 .02 -.47 .18 -.47 C .29 -.47 .33 -.36 .33 -.14 / -
179C.s / k=mid / W .8 M .31 -.15 L -.28 -.29 C -.27 -.41 -.18 -.47 -.05 -.47 C .18 -.47 .31 -.36 .31 -.18 / -
179D.s / k=mid / W .7 M -.29 -.47 L -.29 -.32 C -.29 -.19 -.20 -.14 .01 -.14 C .22 -.14 .31 -.19 .31 -.32 L .31 -.47 M -.29 -.50 L -.02 -.36 M .13 -.33 L .47 -.33 / -
179E.s / k=right / M -.01 -.14 L -.16 -.14 L -.16 -.45 L .095 -.27 L .35 -.45 <rise> M .18 .10 L .52 .10 / -
179F.s / k=right / M -.26 -.14 L -.10 -.14 L -.10 -.24 C -.10 -.38 -.02 -.45 .12 -.45 C .27 -.45 .35 -.38 .35 -.22 <rise> M .18 .10 L .52 .10 / -
17A0.s / k=mid / M -.26 -.14 L -.26 -.36 C -.26 -.44 -.21 -.47 -.11 -.47 C 0 -.47 .03 -.43 .03 -.36 L .03 -.25 C .03 -.17 .07 -.14 .17 -.14 C .28 -.14 .31 -.17 .31 -.25 L .31 -.47 / -
17A1.s / k=right / M -.34 -.14 L -.21 -.14 L -.21 -.45 L .07 -.27 L .35 -.45 <rise> / -
17A2.s / k=mid / M -.20 -.14 L -.20 -.47 L -.33 -.47 M -.20 -.27 L .29 -.27 M .29 -.14 L .29 -.47 L .12 -.47 / -
17A7.s / k=mid / W .3 M -.16 -.28 L -.26 -.28 L -.26 -.13 L .30 -.13 L .30 -.25 L -.27 -.37 L -.27 -.50 L .30 -.43 M .30 -.36 L .30 -.50 / -
17AB.s / k=mid / W .7 <17AB -.34 -.80 .70 .70> / -
17AC.s / k=mid / W .7 <17AC -.34 -.80 .70 .70> / -
17AF.s / k=mid / W .7 <17AF -.30 -1.02 .70 .70> / -
""")

# The 32 lunar dates: a number over or under the sign of a half month (a full stop), all set small
DIGIT = lambda i: [f"{0x17E0 + int(d):04X}" for d in str(i)]
SPAN = {"17E2": .94, "17E3": 1.07, "17E4": .84, "17E5": .77, "17E7": .97}
for half, name in ((0, "waxing"), (16, "waning")):
    for i in range(16):
        one = i or 8; up, down = (.60, -.60) if not half else (-.70, .52); digits = DIGIT(i) if i or not half else ["17E8"]; w = sum(SPAN.get(d, .75) for d in digits) + .20 * (len(digits) - 1); x, art = 0, ["W 0"]
        for d in digits:
            art.append(f"<{d} {x * .82:.3f} {up} .82 .82>"); x += SPAN.get(d, .75) + .20
        art.append(f"<17E8 {(w - .75) * .41:.3f} {down} .82 .82>" if not i else f"<curl_s {(w - .65) * .41:.3f} {down} .82 .82>")
        u = 0x19E0 + half + i; TABLE[f"{u:04X}"] = (u, {}, " ".join(art), f"the lunar date {name} {i or 'zero'}: " + (("the digit zero over the digit eight" if not half else "the digit eight over the digit eight") if not i else f"the number {i} {'over' if not half else 'under'} a sign like a full stop"))


def seats(name, keys, width):
    """Signs sit over and under the right half of a wide letter, and over the middle of a narrow one. A letter that stands beside starts at the right edge."""
    x = max(.37, width - .40); return dict(top=(x, 0), bot=(x, 0), mid=(x, 0), right=(width + (.35 if name == "17A1" else .06), 0))


for _n in [n for n in TABLE if n.endswith(".s") and TABLE[n][1].get("k")]:             # what may follow under a second letter
    TABLE[_n][1].update(nb="0,-.50", nm="0,-.43") if TABLE[_n][1]["k"] == "mid" else TABLE[_n][1].update(nb=".28,-.50", nm=".10,-.43")
TABLE["1793.s"][1]["nb"] = "0,-.56"
stacked.fill(globals(), TABLE, seats, K, P)
ABOUT = """Khmer letters stand on the line under a flag, a bar or a peaked top, and what is at the top and at the foot tells them apart. Vowel signs stand above, below, before, after or round the letter. A second consonant stands small below the first, or below and up its right side."""
# Where the measured description is wrong for this design, the right value and why
CORRECTIONS = {0x17BE: dict(where="around", parts="any"),      # it stands before and above the letter, and published fonts draw a dotted circle in it
               0x17C5: dict(parts="any"), 0x17C4: dict(parts="any")}      # the same: a half before and a half after the letter

n = stacked.glyph
B = lambda names: "[" + " ".join(n(x) for x in names) + "]"
CONS = [f"{u:04X}" for u in range(0x1780, 0x17B4)]
SECOND = [x[:-2] for x in TABLE if x.endswith(".s") and x != "179A.s"]; MID = [x + ".s" for x in SECOND if TABLE[x + ".s"][1]["k"] == "mid"]; RIGHT = [x + ".s" for x in SECOND if x + ".s" not in MID]
ABOVE = ["17B7", "17B8", "17B9", "17BA", "17BE", "17C6", "17C9", "17CA", "17CB", "17CC", "17CD", "17CE", "17CF", "17D0", "17D1", "17D3", "17DD"]
FLAT = [f"{ord(c):04X}" for c in "កគឃចឆឈឍតធបភមយរលឝឞសឡអ"]                # letters whose top right end meets the arm of the sign aa


def features(met, k):
    after = ("17B6", "17C4", "17C5"); low = [x for x in ("17BF", "17C0")]; pre = B(["17B7", "17B8", "17B9", "17BA", "17BE", "17D0"]); cons = B([*CONS, "1789.alt", "25CC"])
    L = ["feature pref {", f" sub {n('17D2')} {n('179A')} by {n('179A.s')};", "} pref;", "feature blwf {", *(f" sub {n('17D2')} {n(x)} by {n(x + '.s')};" for x in SECOND), "} blwf;", "feature pres {",
         " lookup DEEP {", *(f"  sub {n('179A.s')}' {cons} {x}{B(MID + RIGHT)} by {n('179A.s.low')};" for x in ("", B(ABOVE) + " ")), f"  sub {n('179A.s')}' {B(['1789', '17A1'])} by {n('179A.s.low')};", " } DEEP;",
         " lookup TAIL {", f"  sub {n('1789')}' {B(MID + RIGHT)} by {n('1789.alt')};", f"  sub {n('1789.alt')} {n('1789.s')}' by {n('1789.nyo')};", " } TAIL;",
         # a register sign makes room for a vowel sign above: it is then written like the sign u below
         " lookup SHIFT {", f"  sub {B(['17C9', '17CA'])}' {pre} by {n('17BB')};", " } SHIFT;", "} pres;", "feature psts {",
         " lookup PA_AA {", *(f"  sub {n('1794')} {n(x)} by {n('1794_' + x)};" for x in after), " } PA_AA;",
         " lookup JOIN {", *(f"  sub {B(FLAT)} {c}{n(x)}' by {n(x + '.j')};" for x in after for c in ("", B(MID) + " ")), *(f"  sub {B(RIGHT)} {n(x)}' by {n(x + '.j')};" for x in after), " } JOIN;",
         " lookup ROUND {", *(f"  sub {B(MID + RIGHT)} {c}{n(x)}' by {n(x + '.low')};" for x in low for c in ("", B(ABOVE) + " ")), *(f"  sub {B(['1789', '17A1'])} {c}{n(x)}' by {n(x + '.low')};" for x in low for c in ("", B(ABOVE) + " ")), " } ROUND;", "} psts;"]
    return "\n".join(L) + "\n"


_mark_code = globals()["mark_code"]


def mark_code(at, box, p):
    """Room for the second letters that rise at the right of the first."""
    return _mark_code(at, box, p) + f"feature dist {{ lookup ROOM {{ pos {n('17A1')} {B(RIGHT)}' <0 0 {round(.88 * K(p).q)} 0>;\n pos {B(RIGHT)}' <0 0 {round(.49 * K(p).q)} 0>;\n pos {B(["179A.s", "179A.s.low"])} {B([*CONS, "1789.alt"])} {B(["17BB", "17BC", "17BD"])}' <{round(.17 * K(p).q)} 0 0 0>; }} ROOM; }} dist;\n"


_c = "".join(chr(u) for u in range(0x1780, 0x17A3) if u not in (0x179D, 0x179E))
_all = [c for c in map(chr, sorted(u for u, *_ in TABLE.values() if u)) if c != "\u25cc"]
QA = dict(
    code="Khmr", ocr="khm", again=True, letters=[*_c], words="tesseract:khm", ref="ត", taught=("battambang", "noto-serif-khmer"), joined=False, bases=[*_c],
    trusted=["npm/noto-sans-khmer", "npm/kantumruy-pro", "npm/battambang", "npm/noto-serif-khmer"],
    marks=[*"ាិីឹឺុូួើឿៀេែៃោៅំះ៉៊់៍័", "ុំ", "ាំ", "៉ា", "៊ី", "្រ", "្ត", "្យ", "្ស", "្ម", "្ល", "្វ", "្រី", "្តុ"], room=(-840, 1330), touch="[ាោៅ]",
    # The start of the Universal Declaration of Human Rights in Khmer, and words with every second letter and sign
    pointed="មនុស្សទាំងអស់ កើតមកមានសេរីភាព និងសមភាព ក្នុងផ្នែកសេចក្ដីថ្លៃថ្នូរ និងសិទ្ធិ ។ មនុស្ស មានវិចារណញ្ញាណ និងសតិសម្បជញ្ញៈជាប់ពីកំណើត ហើយគប្បីប្រព្រឹត្ត ចំពោះគ្នាទៅវិញទៅមក ក្នុងស្មារតីភាតរភាពជាបងប្អូន ។ "
            "ខ្មែរ កម្ពុជា ភ្នំពេញ ស្រី ស្ត្រី មន្ត្រី សង្ឃ អង្គ ខ្ញុំ ច្បាប់ ឆ្នាំ វដ្ត បណ្ឌិត កណ្ដាល ខ្លួន ពណ៌ធម៌ ប៉ុន្មាន ម៉ែ ស៊ី ហ៊ាន រឿង រៀន គ្រឿង ឡើង អាជ្ញា ប្រជ្ញា វិទ្យា ព្រះពុទ្ធ សព្វ ឥឡូវ ឪពុក ឧត្ដម ឯកសារ ឱកាស ឫស្សី ១២៣៤៥៦៧៨៩០ ៗ ៛")
ACCEPTED = {"a sharp corner in bold, drawn like the corners of Arbux Sans's Z, N and M": "ជដណធផឯ៨៹᧠᧨᧰᧸ិឹួ៝ឋបវឞឡ", "where two strokes meet": "ងទឡឬឮឿ២៤៥᧢᧤᧥᧬᧮᧯᧲᧴᧵᧼᧾᧿ឺខច", "a sharp corner in bold, on a second letter": ["uni178B.s", "uni178E.s", "uni1794.s", "uni1795.s", "uni179D.s", "uni179E.s", "uni17A1.s", "uni17AF.s"], "a knot where strokes meet, or the end of a tight hook": ["uni1785.s", "uni1787.s", "uni17AC.s", "uni179A.s.low"]}      # looked at zoomed in (qa_zoom.py)
