"""Arbux Adlam: original drawings for Fulani (Pular, Fulfulde), the script the Barry brothers made in 1989. A preview until native readers approve it.

Round letters with flat feet that join along the line. Drawn with tools/alphabet.py. What every character must look like: docs/scripts/adlam.txt.
"""
from alphabet import alphabet, table

FORMS, NOTES = table("""
1E900 / G M .55 .94 R .06 .94 .1 L .06 .35 v .36 .06 h .67 .32 C .67 .48 .55 .56 .27 .59 M .27 .59 C .44 .54 .59 .56 .71 .60 J .36 .06 .41 .06 / a deep bowl with a bar at its top, whose right side curls back across the middle
1E901 / G M .56 .94 R .56 .06 .12 L .06 .06 M .06 .94 L .06 .64 C .06 .42 .29 .43 .42 .38 C .53 .33 .56 .26 .56 .17 J .06 .06 .45 .06 / like Latin Y turned into a square: two arms that meet at the right over a bar
1E902 / G M .07 .54 L .07 .71 v .30 .95 h .52 .71 L .52 .22 v .38 .06 L .07 .06 M .86 .94 L .86 .06 M .86 .68 L .52 .41 J .07 .06 .86 .06 / an arch whose right leg bends to the left at its foot, joined by a slanting stroke to a stem at its right
1E903 / G M .60 .57 C .70 .66 .67 .95 .36 .95 C .12 .95 .06 .84 .06 .75 C .06 .40 .67 .57 .67 .26 C .67 .13 .58 .06 .45 .06 L .06 .06 (r M 1.08 .94 L 1.08 .06 M .67 .34 L 1.08 .62 J .06 .06 1.08 .06 ) (i J .06 .06 .45 .06 ) / like Latin S with a flat foot
1E904 / G M .06 .94 L .06 .06 M .40 .89 C .55 .97 .79 .95 .79 .68 C .79 .44 .55 .41 .40 .41 C .24 .41 .13 .45 .06 .52 M .40 .89 L .40 .17 v .52 .06 L .79 .06 J .06 .06 .79 .06 / a stem joined to the bowl of a second stem at its right, whose foot bends to the right
1E905 / G M .06 .94 L .06 .31 v .28 .06 h .50 .31 L .50 .71 M .50 .31 v .72 .06 h .94 .29 L .94 .82 v .83 .94 L .45 .94 J .28 .06 .72 .06 / two deep cups, the right one closed by a bar at its top
1E906 / G M .54 .06 R .06 .06 .12 L .06 .87 C .17 .95 .56 1.03 .56 .63 C .56 .40 .44 .29 .36 .22 J .17 .06 .54 .06 / a stem with a bar at its foot, and a long curve from its top that swings to the right and back
1E907 / G M .65 .94 L .23 .94 C .01 .94 .03 .71 .15 .62 C .28 .51 .42 .44 .42 .26 C .42 .13 .35 .06 .23 .06 L .07 .06 M .65 .68 L .65 .06 M .42 .31 L .65 .50 J .07 .06 .65 .06 / like Latin S with a flat top and foot, joined to a short stem at its right
1E908 / G M .06 .94 (i R .06 .06 .12 L .64 .06 ) (r L .06 .06 M .64 .68 L .64 .06 ) M .64 .94 L .64 .66 C .64 .46 .53 .39 .36 .39 C .22 .39 .13 .43 .06 .52 J .13 .06 .64 .06 / a cup whose left side runs down to a bar at the foot
1E909 / G M .06 .06 L .06 .68 C .06 .88 .20 .95 .38 .95 C .51 .95 .67 .93 .67 .77 C .67 .62 .56 .57 .34 .41 C .20 .31 .06 .22 .06 .06 M .41 .45 C .65 .45 .74 .32 .74 .22 C .74 .06 .65 .06 .51 .06 C .34 .06 .22 .06 .22 .22 C .22 .27 .25 .32 .29 .38 J .06 .06 .53 .06 / like a round Latin B with a small loop at its foot
1E90A / G M .62 .94 R .06 .94 .1 L .06 .06 M .06 .47 C .14 .62 .28 .64 .36 .64 C .54 .64 .60 .56 .60 .35 (i L .60 -.09 ) (r L .60 .06 ) J .06 .06 .60 .06 / a stem with a bar at its top, and an arch to its right that runs below the line
1E90B / G M .06 .94 L .06 .38 v .42 .06 h .77 .38 L .77 .94 J .42 .06 .42 .06 / like Latin U
1E90C / G (i M .76 .76 C .69 .89 .60 .94 .44 .94 ) (r M .81 .06 L .81 .56 C .81 .83 .69 .94 .44 .94 ) C .20 .94 .06 .78 .06 .50 C .06 .21 .21 .06 .48 .06 (i L .81 .06 ) (r L .55 .06 ) J .48 .06 .81 .06 / like Latin C with a flat foot; joined to the letter before, its right side closes with a stem
1E90D / G M .31 .94 L .54 .94 h .67 .83 L .67 .06 M .07 .94 L .07 .38 v .36 .06 h .67 .34 M .07 .46 C .09 .61 .23 .64 .38 .64 C .54 .64 .67 .56 .67 .43 J .36 .06 .67 .06 / a round bowl between two stems, with a bar at the top right
1E90E / G M .35 .96 L .65 .70 L .43 .70 C .17 .70 .06 .56 .06 .37 C .06 .16 .17 .06 .36 .06 L .67 .06 J .36 .06 .67 .06 / like a low Latin C with a flat foot and a flag that rises to the left from its top
1E90F / G M .06 .06 L .06 .94 L .59 .94 L .59 .06 M .06 .47 L .19 .47 C .31 .47 .35 .46 .40 .39 J .06 .06 .59 .06 / a square arch with a short bar inside at the left
1E910 / G M .11 .87 C .18 .94 .27 .94 .38 .94 C .58 .94 .66 .89 .66 .76 C .66 .47 .06 .61 .06 .25 C .06 .09 .13 .06 .27 .06 L .40 .06 M .62 .46 (i L .62 .18 C .62 .09 .65 .06 .69 .01 ) (r L .62 .06 ) J .27 .06 .62 .06 / like the digit 2, with a short upright hanging at its lower right
1E911 / G M .06 .94 L .69 .94 h .81 .83 L .81 .06 M .06 .06 L .29 .06 h .41 .18 L .41 .78 M .14 .51 L .81 .51 J .06 .06 .81 .06 / a tall stem that bends to the left at its top, joined by a bar to a shorter stem that bends to the left at its foot
1E912 / G M .05 .87 C .15 .94 .23 .94 .32 .94 C .50 .94 .57 .87 .57 .77 C .57 .56 .32 .56 .12 .51 M .35 .58 C .53 .55 .60 .47 .60 .31 C .60 .12 .50 .06 .32 .06 L .07 .06 (r M .99 .94 L .99 .06 M .60 .34 L .99 .63 J .07 .06 .99 .06 ) (i J .07 .06 .32 .06 ) / like the digit 3 with a flat foot
1E913 / G M .33 .30 C .48 .43 .48 .61 .48 .74 C .48 .89 .40 .94 .28 .94 C .13 .94 .06 .87 .06 .70 L .06 .34 v .44 .06 h .83 .34 L .83 .83 v .71 .94 L .60 .95 M .49 .54 L .83 .76 J .44 .06 .44 .06 / a wide cup whose left side curls over and inside, joined by a slanting stroke to its right side
1E914 / G M .06 .39 L .06 .71 v .29 .94 h .50 .71 L .50 .21 v .36 .06 L .06 .06 M .50 .68 C .50 .87 .60 .90 .74 .90 C .89 .90 .95 .83 .95 .68 L .95 .21 (i C .95 .09 .94 .06 .88 -.02 ) (r L .95 .06 ) J .06 .06 .95 .06 / two arches side by side, the middle leg bending to the left at its foot
1E915 / G M .10 .96 L .10 .78 C .10 .62 .19 .61 .36 .59 C .54 .57 .69 .54 .69 .38 M .34 .94 L .57 .94 h .69 .83 L .69 .06 M .34 .57 C .14 .54 .06 .47 .06 .30 C .06 .12 .19 .06 .32 .06 L .52 .06 J .32 .06 .69 .06 / a stem that bends to the left at its top, with two curves at its left like the digit 5
1E916 / G M .06 .94 L .06 .75 v .17 .66 L .30 .66 C .52 .66 .61 .55 .61 .36 C .61 .15 .52 .06 .32 .06 L .06 .06 J .06 .06 .32 .06 / like the digit 5 without its top bar
1E917 / G M .06 .06 L .34 .06 h .46 .18 L .46 .77 C .46 .91 .37 .94 .27 .94 C .13 .94 .06 .86 .06 .73 C .06 .51 .24 .45 .42 .45 C .55 .45 .69 .46 .79 .50 M .79 .94 L .79 .06 J .06 .06 .79 .06 / a loop at the top left of a stem that bends to the left at its foot, joined to a second stem at the right
1E918 / G M .31 .94 L .45 .94 C .55 .94 .61 .89 .61 .76 C .61 .62 .52 .55 .38 .52 M .07 .94 L .07 .64 v .20 .52 L .36 .52 C .54 .52 .62 .42 .62 .27 C .62 .11 .54 .06 .40 .06 L .07 .06 J .07 .06 .40 .06 / like the digit 3 with a short upright at its upper left
1E919 / G M .71 .86 C .61 .94 .52 .94 .34 .94 C .17 .94 .11 .88 .11 .75 C .11 .51 .73 .60 .73 .20 (i L .73 -.02 ) (r L .73 .06 ) M .36 .54 C .15 .49 .06 .42 .06 .27 C .06 .11 .15 .06 .30 .06 L .56 .06 J .30 .06 .73 .06 / like Latin S over a small bowl, whose right end runs down through the line
1E91A / G M .06 .06 L .06 .77 v .28 .94 h .51 .77 L .51 .18 v .62 .06 L 1.02 .06 M .51 .74 C .55 .91 .64 .94 .73 .94 C .90 .94 .98 .82 .98 .60 C .98 .37 .89 .29 .82 .21 J .06 .06 1.02 .06 / two arches, the middle leg bending to the right at its foot under the right arch
1E91B / G M .15 .86 C .27 .94 .36 .94 .49 .94 C .71 .94 .81 .91 .81 .75 C .81 .42 .06 .64 .06 .24 C .06 .11 .13 .06 .27 .03 M .48 .94 L .48 .18 v .58 .06 L .84 .06 J .16 .06 .84 .06 / like the digit 2 crossed by a stem that bends to the right at its foot
1E91C / G M .06 .06 L .06 .94 L .60 .94 L .60 .06 M .60 .48 L .28 .48 J .06 .06 .60 .06 / a square arch with a short bar inside at the right
1E91D / G M .87 .94 L .07 .94 L .07 .06 M .07 .51 L .72 .51 M .46 .77 L .46 .06 L .87 .06 J .07 .06 .87 .06 / like Latin F joined to a small cross with a bar at its foot
1E91E / G M .01 .94 L .35 .94 C .57 .94 .64 .89 .64 .75 C .64 .51 .31 .46 .31 .24 C .31 .11 .40 .06 .53 .06 L .71 .06 M .06 .77 L .06 .06 M .06 .27 L .31 .27 J .06 .06 .71 .06 / like the digit 2 with a short stem at its left, joined to it by a bar
1E91F / G M .06 .06 L .06 .77 v .26 .94 h .45 .77 L .45 .24 M .82 .94 L .82 .18 v .71 .06 L .38 .06 M .45 .52 L .82 .52 J .06 .06 .71 .06 / an arch joined by a bar to a stem at its right that bends to the left at its foot
1E920 / G M .66 .06 R .06 .06 .12 L .06 .86 C .19 .94 .28 .94 .36 .94 C .57 .94 .65 .84 .65 .68 C .65 .44 .50 .39 .36 .39 C .28 .39 .25 .40 .20 .43 J .19 .06 .66 .06 / like Latin P with an open bowl and a bar at its foot
1E921 / G M .06 .94 L .06 .30 v .27 .06 h .46 .30 L .46 .72 M .39 .94 L .75 .94 h .85 .83 L .85 .06 M .46 .48 L .85 .48 J .27 .06 .85 .06 / a deep cup joined by a bar to a stem at its right that bends to the left at its top
1E922 / G M .06 .85 L .06 .32 v .33 .06 h .61 .34 C .61 .53 .48 .59 .25 .68 M .42 .61 C .53 .59 .60 .63 .67 .67 J .33 .06 .35 .06 / the small letter alif: a bowl with a tall left side, whose right side curls back at the top
1E923 / G M .07 .75 L .07 .59 C .07 .39 .23 .41 .36 .37 C .49 .34 .55 .27 .55 .16 M .55 .75 R .55 .06 .12 L .07 .06 J .07 .06 .43 .06 / the small letter daali: the capital's shape, smaller
1E924 / G M .06 .43 L .06 .53 C .06 .69 .17 .75 .30 .75 C .48 .75 .54 .67 .54 .53 L .54 .18 v .41 .06 L .06 .06 J .06 .06 .41 .06 / the small letter laam: an arch whose right leg bends to the left at its foot, like a square C turned round
1E925 / G M .06 .06 L .44 .06 h .55 .16 L .55 .53 C .55 .69 .46 .75 .31 .75 C .15 .75 .06 .67 .06 .56 C .06 .39 .19 .37 .33 .35 C .49 .33 .55 .27 .55 .16 J .06 .06 .44 .06 / the small letter miim: a loop at the top of a stem that bends to the left at its foot
1E926 / G M .06 .94 R .06 .06 .12 L .75 .06 M .37 .53 L .37 .67 C .44 .75 .71 .81 .71 .56 C .71 .34 .53 .31 .36 .31 C .22 .31 .13 .34 .06 .41 J .18 .06 .75 .06 / the small letter ba: a tall stem with a bar at its foot, joined to a round bowl that curls in
1E927 / G M .06 .89 L .06 .30 v .27 .06 h .46 .30 L .46 .75 M .46 .30 v .68 .06 h .87 .30 L .87 .75 J .27 .06 .68 .06 / the small letter sinnyiiyhe: two cups, like Latin w, with a taller left side
1E928 / G M .50 .06 R .07 .06 .1 L .07 .72 C .17 .77 .47 .81 .47 .51 C .47 .36 .41 .30 .34 .23 J .19 .06 .50 .06 / the small letter pe: the capital's shape, smaller
1E929 / G M .51 .88 C .35 .72 .06 .67 .06 .48 C .06 .36 .13 .32 .25 .32 C .35 .32 .44 .34 .49 .42 M .49 .63 R .49 .06 .1 L .01 .06 J .01 .06 .40 .06 / the small letter bhe: a small bowl on a stem that bends to the left at its foot, with a long flag up to the right
1E92A / G M .06 .94 R .06 .06 .12 L .65 .06 M .58 .75 L .58 .59 C .58 .41 .47 .35 .34 .35 C .20 .35 .11 .38 .06 .47 J .18 .06 .65 .06 / the small letter ra: a cup whose taller left side runs down to a bar at the foot
1E92B / G M .06 .06 L .06 .53 C .06 .69 .19 .75 .34 .75 C .54 .75 .61 .71 .61 .59 C .61 .43 .23 .36 .25 .19 C .26 .06 .34 .06 .41 .06 L .42 .06 M .44 .40 C .60 .35 .67 .27 .67 .16 C .67 .06 .65 .02 .58 -.06 J .06 .06 .45 .06 / the small letter e: a stem with an arch that bends back into a small loop at its foot
1E92C / G M .60 .75 R .06 .75 .1 (n L .06 -.16 ) (l L .06 .06 ) M .06 .33 C .17 .44 .26 .45 .35 .45 C .52 .45 .59 .40 .59 .25 C .59 .11 .52 .06 .41 .06 L .24 .06 J .06 .06 .41 .06 / the small letter fa: a stem that runs below the line, with a bar at its top and a small bowl at its right
1E92D / G M .06 .75 L .06 .35 v .35 .06 h .64 .35 L .64 .75 J .35 .06 .35 .06 / the small letter i: like Latin u without its stem
1E92E / G (i M .64 .58 C .55 .73 .49 .75 .38 .75 ) (r M .58 -.04 C .67 .09 .71 .22 .71 .40 C .71 .62 .63 .75 .38 .75 ) C .14 .75 .07 .62 .07 .41 C .07 .17 .16 .06 .40 .06 (i L .69 .06 ) (r L .45 .06 ) J .40 .06 .65 .06 / the small letter o: like Latin c with a flat foot; joined to the letter before, it closes into a ring with a tail
1E92F / G M .06 .75 L .06 .35 v .36 .06 h .66 .35 L .66 .94 M .06 .38 C .08 .62 .21 .69 .36 .69 C .52 .69 .66 .62 .66 .38 J .36 .06 .36 .06 / the small letter dha: a round bowl between two stems, the right one taller
1E930 / G M .71 .80 C .64 .73 .55 .75 .42 .75 L .08 .75 M .37 .75 C .15 .73 .06 .57 .06 .40 C .06 .17 .17 .06 .37 .06 L .73 .06 J .37 .06 .73 .06 / the small letter yhe: like Latin c with a flat foot and a wavy bar at its top
1E931 / G M .06 .06 L .06 .49 C .06 .69 .18 .75 .29 .75 C .44 .75 .52 .66 .52 .51 M .52 .75 (i L .52 .17 C .52 .09 .54 .06 .60 .01 ) (r L .52 .06 ) M .06 .39 L .33 .39 J .06 .06 .52 .06 / the small letter waw: an arch with a short bar inside at the left
1E932 / G M .08 .73 C .16 .75 .25 .75 .29 .75 C .47 .75 .53 .71 .53 .60 C .53 .40 .06 .49 .06 .22 C .06 .10 .13 .06 .25 .06 L .54 .06 J .21 .06 .54 .06 / the small letter nun: like the digit 2
1E933 / G M .07 .75 L .53 .75 h .63 .65 L .63 .06 M .05 .06 L .19 .06 h .29 .17 L .29 .57 M .10 .41 L .63 .41 J .05 .06 .63 .06 / the small letter kaf: the capital's shape, smaller
1E934 / G M .06 .75 L .31 .75 C .46 .75 .50 .71 .50 .62 C .50 .49 .31 .47 .10 .41 M .28 .46 C .46 .44 .52 .37 .52 .26 C .52 .11 .44 .06 .28 .06 L .06 .06 J .06 .06 .28 .06 / the small letter ya: like the digit 3 with a flat top and foot
1E935 / G M .20 .06 C .42 .26 .42 .44 .42 .53 C .42 .71 .34 .75 .25 .75 C .11 .75 .06 .66 .06 .53 L .06 .31 C .06 .13 .16 .06 .38 .06 C .62 .06 .70 .13 .70 .33 L .70 .75 M .42 .40 L .70 .57 J .34 .06 .38 .06 / the small letter tu: a wide cup whose left side curls over and inside, joined to its right side
1E936 / G M .06 .06 L .06 .55 v .26 .75 h .44 .55 L .44 .06 M .44 .49 C .46 .69 .54 .73 .66 .73 C .78 .73 .83 .65 .83 .51 (i L .83 -.16 ) (r L .83 .06 ) J .06 .06 .83 .06 / the small letter nha: two arches, like Latin m, the last leg running below the line
1E937 / G M .79 .87 C .61 .70 .39 .70 .21 .56 C .11 .48 .06 .39 .06 .28 C .06 .12 .14 .06 .28 .06 L .48 .06 M .17 .78 C .48 .72 .76 .52 .76 .28 C .76 .12 .70 .06 .63 -.05 J .28 .06 .69 .06 / the small letter va: two long curves that cross at the top, like a ribbon
1E938 / G M .06 .82 L .06 .71 L .24 .71 C .46 .71 .55 .58 .55 .39 C .55 .16 .46 .06 .24 .06 L .06 .06 J .06 .06 .29 .06 / the small letter kha: like the digit 5 without its top bar
1E939 / G M .07 .06 L .34 .06 h .46 .17 L .46 .58 C .46 .72 .38 .77 .26 .77 C .14 .77 .07 .70 .07 .58 C .07 .43 .16 .38 .31 .38 C .49 .38 .63 .42 .76 .47 M .76 .95 L .76 .06 J .07 .06 .76 .06 / the small letter gbe: a small loop joined to a tall stem at its right
1E93A / G M .06 .95 L .06 .56 v .17 .43 L .34 .43 C .49 .43 .55 .37 .55 .25 C .55 .10 .48 .06 .36 .06 L .06 .06 M .30 .76 L .39 .76 C .50 .76 .54 .70 .54 .61 C .54 .49 .45 .46 .33 .43 J .06 .06 .36 .06 / the small letter zal: like the digit 3 with a taller upright at its left
1E93B / G M .62 .68 C .55 .76 .46 .76 .33 .76 C .15 .76 .10 .71 .10 .61 C .10 .39 .61 .52 .61 .21 (i L .61 -.01 ) (r L .61 .06 ) M .31 .44 C .10 .40 .06 .34 .06 .24 C .06 .10 .13 .06 .24 .06 L .44 .06 J .24 .06 .61 .06 / the small letter kpo: the capital's shape, smaller
1E93C / G (n M .06 -.15 ) (l M .06 .06 ) L .06 .58 v .24 .76 h .43 .58 L .43 .18 v .53 .06 L .87 .06 M .43 .55 C .47 .74 .56 .76 .65 .76 C .79 .76 .83 .65 .83 .52 C .83 .34 .77 .27 .71 .27 J .06 .06 .87 .06 / the small letter sha: two arches, the left leg running below the line and the middle one bending to the right
1E93D / G M .13 .68 C .25 .76 .34 .76 .43 .76 C .63 .76 .68 .72 .68 .61 C .68 .37 .06 .52 .06 .21 C .06 .06 .12 .03 .24 -.02 M .40 .76 L .40 .18 v .49 .06 L .74 .06 J .15 .06 .74 .06 / the small letter jim: the capital's shape, smaller
1E93E / G M .07 .06 L .07 .49 C .07 .70 .17 .76 .30 .76 C .44 .76 .52 .67 .52 .52 M .52 .81 (i L .52 .21 C .52 .10 .55 .06 .61 .01 ) (r L .52 .06 ) M .23 .38 L .52 .38 J .07 .06 .52 .06 / the small letter gemination of waw: an arch with a short bar inside at the right
1E93F / G M .67 .76 L .06 .76 L .06 .06 M .06 .41 L .63 .41 M .40 .61 L .40 .06 L .67 .06 J .06 .06 .67 .06 / the small letter ng: the capital's shape, smaller
1E940 / G M .05 .89 C .25 .70 .49 .63 .49 .48 C .49 .36 .40 .33 .31 .33 C .18 .33 .11 .39 .06 .47 M .06 .62 R .06 .06 .1 L .54 .06 J .16 .06 .54 .06 / the small letter: a stem with a bar at its foot, and a bowl whose top rises to the left
1E941 / G M .06 .26 L .06 .58 v .25 .76 h .44 .58 L .44 .21 v .30 .06 L .04 .06 M .44 .55 C .46 .73 .54 .76 .61 .76 C .76 .76 .79 .68 .79 .56 L .79 .40 C .79 .32 .81 .29 .84 .25 M .44 .21 v .59 .06 L .83 .06 J .04 .06 .83 .06 / the small letter: two arches whose middle leg stands on a bar
1E942 / G M .06 .77 R .06 .06 .12 L .61 .06 M .06 .58 C .14 .74 .26 .77 .34 .77 C .52 .77 .57 .67 .57 .53 C .57 .35 .46 .30 .36 .30 C .28 .30 .29 .33 .26 .38 J .18 .06 .61 .06 / the small letter: like Latin p with an open bowl and a bar at its foot
1E943 / G M .06 .88 L .06 .29 v .24 .06 h .42 .29 L .42 .77 M .42 .43 L .77 .43 M .77 .77 L .77 .06 J .24 .06 .77 .06 / the small letter: a cup joined by a bar to a stem at its right
1E94B / G M .07 .95 L .06 .75 / a short upright high up: it marks a nasal sound
1E950 / G M .06 .51 C .06 .85 .15 .97 .35 .97 C .58 .97 .63 .77 .63 .50 C .63 .19 .55 .06 .35 .06 C .19 .06 .12 .12 .08 .25 / a tall ring open at the left: the digit zero
1E951 / G M .06 .95 L .06 .06 / an upright: the digit one
1E952 / G M .36 .96 C .36 .88 .23 .78 .05 .62 M .16 .72 C .32 .72 .36 .65 .36 .54 L .36 .06 / a stem with a flag that falls to the left from its top: the digit two
1E953 / G M .08 .95 L .08 .71 C .08 .54 .23 .52 .35 .52 C .50 .52 .58 .54 .58 .65 L .58 .95 M .31 .51 C .12 .48 .06 .40 .06 .29 C .06 .12 .15 .06 .31 .06 L .63 .06 / a cup on top of a curve that opens to the right: the digit three
1E954 / G M .30 .95 L .30 .69 C .30 .35 .06 .42 .06 .19 C .06 .06 .14 .06 .23 .06 L .64 .06 M .25 .39 C .46 .50 .54 .58 .61 .68 / a stem that swings to the left into a flat foot, with an arm up to the right: the digit four
1E955 / G M .35 .95 L .67 .54 L .37 .38 L .06 .55 Z M .37 .38 C .22 .31 .15 .25 .15 .17 C .15 .06 .23 .06 .35 .06 C .54 .06 .63 .14 .68 .33 / a diamond with a hook below it: the digit five
1E956 / G M .05 .86 C .14 .95 .22 .95 .32 .95 C .50 .95 .58 .91 .58 .78 C .58 .54 .06 .69 .06 .31 C .06 .12 .12 .06 .22 .06 C .32 .06 .36 .12 .36 .22 C .36 .31 .34 .35 .29 .41 M .48 .58 C .58 .50 .60 .42 .60 .27 L .60 .14 C .60 .06 .62 -.02 .65 -.06 / a hook over a curl, with a leg at the right that runs below the line: the digit six
1E957 / G M .13 .02 C .00 .14 .06 .31 .35 .46 C .58 .58 .64 .65 .64 .75 C .64 .91 .52 .96 .35 .96 C .15 .96 .06 .88 .06 .75 C .06 .62 .19 .54 .35 .46 C .58 .37 .64 .23 .64 .06 / a loop at the top whose ends cross and spread like legs: the digit seven
1E958 / G M .06 .97 C .06 .77 .15 .65 .35 .54 C .58 .42 .64 .35 .64 .25 C .64 .12 .52 .06 .35 .06 C .18 .06 .06 .12 .06 .25 C .06 .38 .18 .45 .35 .54 C .58 .65 .71 .77 .59 .98 / a loop at the foot whose ends cross and spread like horns: the digit eight
1E959 / G M .28 .06 C .19 .09 .13 .14 .13 .23 C .13 .46 .63 .54 .63 .78 C .63 .91 .52 .96 .35 .96 C .15 .96 .06 .88 .06 .75 C .06 .62 .15 .54 .29 .49 / like the digit 9 with an open bowl: the digit nine
1E95E / G M .05 .19 C .13 .27 .15 .35 .15 .42 L .15 .86 M .39 .95 L .39 .35 C .39 .12 .23 .02 .05 .02 C .19 .00 .31 -.08 .42 -.27 D .08 -.25 / two uprights that bend to the left over a slanting tail, with a dot: the exclamation mark that opens a sentence
1E95F / G M .09 .64 C .09 .85 .35 .86 .58 1.02 L .58 .48 C .50 .55 .42 .56 .35 .56 C .17 .56 .06 .48 .06 .33 C .06 .15 .17 .06 .35 .06 C .46 .06 .55 .09 .65 .12 M .62 .12 C .42 .00 .27 -.12 .13 -.27 / a bowl under a bent roof, with a slanting tail: the question mark that opens a sentence
""")
MARKS_ = {
    0x1E944: ("top", "M -.32 .23 L -.03 .23 v .04 .16 L .04 .04 M .05 .09 L .23 .27", "the sign for a long alif: a bar above that turns down, with a tick up to the right"),
    0x1E945: ("top", "M .12 .27 L -.05 .27 C -.2 .27 -.2 .05 -.05 .05 L .16 .05 L .2 0", "the sign for a long vowel: a small hook above that opens to the right"),
    0x1E946: ("top", "M -.27 .0 L -.22 .06 L .2 .06 L .25 .11", "the sign for a doubled consonant: a bar above with turned ends"),
    0x1E947: ("top", "M 0 .25 C -.18 .3 -.2 .2 -.18 .13 C -.16 .05 -.1 .04 -.03 .04 C .1 .04 .16 .14 .15 .34", "the hamza: a small curl above"),
    0x1E948: ("top", "M -.18 .28 L 0 .04 L .18 .28", "a sign for foreign sounds: a small V above"),
    0x1E949: ("top", "M -.26 .28 L -.09 .04 L .08 .28 M .1 .04 L .27 .28", "a sign for foreign sounds, doubled: a small V above with one more stroke"),
    0x1E94A: ("top", "D 0 .08", "the nukta: a dot above"),
}
ABOUT = "Adlam has capitals and small letters, written from right to left. Neighbouring letters join along the line, and some letters change a little when they do."
alphabet(globals(), FORMS, words=NOTES, bold=0.68, depth=0.35, marks=MARKS_)
_l = [chr(u) for u in FORMS]
_words = " ".join("".join(_l[(i * a + b) % len(_l)] for a, b in ((1, 0), (7, 3), (5, 1), (3, 2))[:2 + i % 3]) for i in range(len(_l)))
_m = [chr(u) for u in MARKS_]; _c = [c for c in _l if c.isalpha()]; _words += " " + " ".join("".join(l + _m[(i * 3 + j) % len(_m)] for j, l in enumerate(_c[i:i + 3])) for i in range(0, 66, 2))
QA = dict(
    code="Adlm", ocr=None, letters=[c for c in _l if c not in "ꥒᨙᨚ᜕᜴ߺ"], words=_words, ref="𞤋", marks=_m, joined=False,
    trusted=["npm/noto-sans-adlam", "noto/NotoSansAdlam-Regular.ttf"], pointed=_words)
ACCEPTED = {"a sharp corner in bold, drawn like the corners of Arbux Sans's Z, N and M": "𞤎𞥒𞥟𞤽", "where two strokes meet": "𞤒𞤕𞤵𞤼𞥄"}      # looked at zoomed in (qa_zoom.py)
