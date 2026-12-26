"""Arbux Beria Erfe: original drawings for the script Siddick Adam Issa made around 2000 for Zaghawa in Chad and Sudan. A preview until native readers approve it.

Plain stems, bars and bows, from the marks on camels. Drawn with tools/alphabet.py. What every character must look like: docs/scripts/beriaerfe.txt.
"""
from alphabet import alphabet, table

SCRIPT = dict(tag="berf", lang="zag-Berf", name="Beria Erfe")
GALLERY = ("Africa", None, None)
FORMS, NOTES = table("""
16EA0 / G M .05 -.17 L .85 .94 L .05 .94 L .85 -.17 / a cross closed at the top by a bar
16EA1 / G M .05 .98 L .55 -.14 L 1.06 .98 M .55 1.01 L .55 .55 M .26 .51 C .43 .56 .67 .56 .85 .51 / like V, with a curved bar and a short stem inside
16EA2 / G M .17 .71 L .17 .94 L .77 .94 L .77 .02 C .77 -.11 .72 -.15 .61 -.15 L .23 -.15 C .10 -.15 .05 -.08 .05 .10 / a square hook, open at the left
16EA3 / G M .89 .86 C .78 .93 .64 .97 .50 .97 C .21 .97 .06 .78 .06 .57 C .06 .33 .24 .18 .50 .18 L .65 .18 L .65 -.15 M .41 -.15 L .81 -.15 / like C on a short stem with a foot
16EA4 / G M .79 .94 L .79 -.15 L .58 -.15 C .23 -.15 .06 .00 .06 .40 C .06 .79 .23 .94 .58 .94 Z D .45 .40 / like D in a mirror, with a dot inside
16EA5 / G M .02 -.03 C .53 .14 .96 .36 .96 .65 C .96 .86 .75 .97 .51 .97 C .26 .97 .06 .86 .06 .65 C .06 .36 .50 .14 1.02 -.03 M .51 .17 L .51 -.20 / a big loop that crosses below, with a short stem
16EA6 / G M .05 -.20 L .05 .94 L .81 .94 L .81 -.20 / two stems joined at the top
16EA7 / G M .33 .98 C .15 .93 .06 .75 .06 .53 C .06 .32 .17 .18 .32 .18 C .59 .18 .80 .50 .89 .85 M .89 1.00 L .89 -.16 M .70 .13 L 1.07 .13 b 0+1 M .64 -.16 L 1.13 -.16 / a cup that swings up to a stem with a crossbar and a foot
16EA8 / G M .03 -.21 C .31 .05 .49 .42 .49 .74 C .49 .88 .43 .96 .32 .96 C .21 .96 .15 .88 .15 .75 C .15 .42 .56 .02 .92 -.16 L .92 .95 L 1.17 .95 / a tall loop, then a stem with a short bar to the right at the top
16EA9 / G M .24 .95 L .74 .95 M .49 .95 L .49 .43 C .75 .43 .90 .31 .90 .13 C .90 -.06 .75 -.18 .51 -.18 C .26 -.18 .09 -.06 .05 .14 / a stem with a bar at the top over a big hook to the left
16EAA / G M .11 .95 L .47 .95 M .29 .95 L .29 -.16 M -.00 -.16 L .59 -.16 / a stem with a short bar at the top and a longer one at the foot
16EAB / G M 1.00 .97 C .42 .78 .17 .40 .05 -.21 M .66 .80 L .96 .28 / a big bow with a short branch
16EAC / G M .22 .95 L .74 .95 M .47 .95 L .47 -.18 O .47 .13 .42 .32 / a wide ring at the foot of a stem with a bar at the top
16EAD / G W 0.9 M .05 -.00 L .05 .95 L .24 .95 C .40 .95 .49 .88 .49 .77 C .49 .64 .40 .57 .24 .57 L .05 .57 M .24 .57 C .55 .57 .74 .45 .74 .24 C .74 .04 .56 -.16 .31 -.16 M .21 -.16 L .78 -.16 / like B, open at the foot, with a bar below
16EAE / G M .30 -.16 L .05 -.16 L .43 .95 L .81 -.16 L 1.06 -.16 M .43 .95 L .90 .95 / a tall peak with feet to the right and a bar to the right at the top
16EAF / G M -.00 -.16 L .25 -.16 L .64 .79 L 1.03 -.16 L .78 -.16 M .28 .87 L 1.01 .87 M .64 1.02 L .64 .76 / a tall peak with two feet to the left and a cross at the top
16EB0 / G M .05 .98 L .57 -.16 L 1.08 .98 M .57 1.00 L .57 .57 M .28 .52 C .47 .58 .67 .58 .86 .52 M .32 -.16 L .82 -.16 / like V on a bar, with a curved bar and a short stem inside
16EB1 / G M .05 .94 L .05 .44 L .89 .44 L .89 .94 M .47 1.00 L .47 -.16 M .21 -.16 L .74 -.16 / a three-pronged fork on a foot
16EB2 / G M .21 .94 L .21 .44 L 1.05 .44 L 1.05 .94 M .63 1.00 L .63 -.00 C .63 -.11 .59 -.16 .48 -.16 L -.00 -.16 / a three-pronged fork whose stem bends to the left
16EB3 / G M .13 .95 L .74 .95 M .17 .56 L .70 .56 M .43 .95 L .43 -.00 C .43 -.11 .39 -.16 .28 -.16 L -.00 -.16 / a stem that bends to the left, with two bars across it
16EB4 / G W .85 M .13 .95 L .74 .95 M .17 .64 L .70 .64 M .17 .33 L .70 .33 M .43 .95 L .43 -.00 C .43 -.11 .39 -.16 .28 -.16 L -.00 -.16 / a stem that bends to the left, with three bars across it
16EB5 / G M .04 .97 L .54 .43 M .84 .99 L .29 -.15 L .80 -.15 / like y, with a bar to the right at the foot
16EB6 / G M -.00 .95 L .25 .95 L .25 -.15 L .32 -.15 C .59 -.15 .74 -.04 .74 .13 C .74 .32 .59 .42 .32 .42 L .25 .42 / like b, with a short bar to the left at the top
16EB7 / G W .8 M .02 .99 L .49 -.15 M 1.16 .99 L .68 -.15 M .59 1.01 L .59 -.15 M .25 -.15 L .92 -.15 / three strokes that meet on a bar
16EB8 / G M .37 .43 C .59 .51 .67 .62 .67 .75 C .67 .89 .55 .97 .37 .97 C .20 .97 .08 .89 .08 .75 C .08 .62 .17 .51 .37 .43 C .59 .35 .70 .24 .70 .08 C .70 -.07 .56 -.18 .37 -.18 C .18 -.18 .05 -.07 .05 .08 C .05 .24 .15 .35 .37 .43 M -.00 .43 L .74 .43 / like 8 with a bar through its middle
16EBB / G M .04 .00 L .74 .95 L .05 .95 L .75 .00 / a cross closed at the top by a bar
16EBC / G M .21 .95 L .57 .95 L .57 -.00 M .57 .52 L .21 .52 C .10 .52 .05 .46 .05 .34 L .05 -.00 / like h turned round, with a bar to the left at the top
16EBD / G M .08 .72 L .08 .95 L .62 .95 L .62 .19 C .62 .08 .58 .04 .47 .04 L -.00 .04 / a square hook, open at the left
16EBE / G M .81 .80 C .72 .91 .59 .97 .43 .97 C .20 .97 .05 .85 .05 .68 C .05 .49 .21 .38 .45 .38 L .66 .38 M .47 .38 L .28 .05 L .70 .05 / like C over a leaning stem with a foot
16EBF / G M -.00 .95 L .31 .95 C .50 .95 .60 .83 .60 .50 C .60 .17 .50 .05 .31 .05 L -.00 .05 / like D without its stem
16EC0 / G M .02 .12 C .53 .28 .85 .47 .85 .72 C .85 .88 .66 .97 .45 .97 C .24 .97 .05 .88 .05 .72 C .05 .47 .37 .28 .89 .12 M .45 .30 L .45 .00 / a big loop that crosses below, with a short stem
16EC1 / G M .05 .00 L .05 .95 L .70 .95 L .70 .00 / two stems joined at the top
16EC2 / G M .02 .03 C .37 .14 .55 .41 .55 .68 L .55 1.00 M .55 .68 C .55 .42 .59 .34 .72 .34 L .97 .34 D .67 .07 / a bow with a branch to the right and a dot below it
16EC3 / G W .9 M .04 .00 C .28 .25 .42 .53 .42 .79 C .42 .91 .37 .97 .28 .97 C .18 .97 .12 .91 .12 .79 C .12 .53 .31 .23 .52 .03 C .77 .23 .93 .53 .93 .79 C .93 .91 .86 .97 .78 .97 C .67 .97 .62 .91 .62 .79 C .62 .53 .78 .25 1.01 .00 / two tall loops side by side
16EC4 / G M .36 1.01 L .21 .66 C .53 .64 .69 .50 .69 .31 C .69 .12 .56 .04 .37 .04 C .17 .04 .05 .12 .05 .30 / a leaning stroke over a bow that opens to the left
16EC5 / G M .31 1.00 L .31 .05 M -.00 .05 L .61 .05 / a stem on a bar
16EC6 / G M .91 .97 C .47 .84 .17 .51 .05 -.02 M .64 .85 L .88 .40 / a big bow with a short branch
16EC7 / G M .15 .95 L .67 .95 M .41 .95 L .41 .05 O .41 .30 .36 .25 / a wide ring at the foot of a stem with a bar at the top
16EC8 / G W .8 M .05 .00 L .05 .95 L .28 .95 C .42 .95 .49 .89 .49 .78 C .49 .67 .40 .59 .28 .59 L .05 .59 M .28 .59 C .56 .59 .72 .49 .72 .27 L .72 .16 C .72 .08 .67 .04 .59 .04 L .48 .04 C .39 .04 .36 .08 .36 .16 L .36 .30 / like B, whose foot curls up inside
16EC9 / G W .8 M .41 .95 L .05 .95 L .05 .00 M .05 .54 L .45 .54 C .59 .54 .64 .49 .64 .37 L .64 .16 C .64 .08 .59 .04 .51 .04 L .45 .04 C .36 .04 .32 .08 .32 .16 L .32 .30 / a stem with a bar at the top and an arch whose foot curls up inside
16ECA / G M -.00 .05 L .22 .05 L .55 .97 L .88 .05 L .65 .05 / a tall peak with two feet to the left
16ECB / G M .18 .95 L .55 .95 L .55 .05 M .55 .50 L .20 .50 C .09 .50 .05 .45 .05 .33 L .05 .05 L .76 .05 / like a square letter a on a bar
16ECC / G M .05 1.00 L .05 .05 L .83 .05 L .83 1.00 M .43 1.00 L .43 .05 / three stems on a bar
16ECD / G M .05 1.00 L .05 .44 L .83 .44 L .83 1.00 M .44 1.00 L .44 .22 C .44 .10 .39 .05 .28 .05 L -.00 .05 / a three-pronged fork whose stem bends to the left
16ECE / G M .16 .95 L .67 .95 M .19 .62 L .64 .62 M .41 .95 L .41 .22 C .41 .10 .36 .05 .26 .05 L -.00 .05 / a stem that bends to the left, with two bars across it
16ECF / G W .8 M .14 .95 L .69 .95 M .17 .67 L .66 .67 M .17 .38 L .66 .38 M .42 .95 L .42 .22 C .42 .10 .36 .05 .26 .05 L -.00 .05 / a stem that bends to the left, with three bars across it
16ED0 / G M .03 .97 L .45 .49 M .78 .98 L .26 .05 L .75 .05 / like y, with a bar to the right at the foot
16ED1 / G M -.00 .95 L .24 .95 L .24 .05 L .34 .05 C .56 .05 .69 .15 .69 .29 C .69 .45 .56 .54 .34 .54 L .24 .54 / like b, with a short bar to the left at the top
16ED2 / G M -.00 .82 C .31 .80 .51 .66 .51 .44 C .51 .22 .36 .09 .13 .03 M 1.00 .82 C .70 .80 .51 .66 .51 .44 C .51 .22 .66 .09 .88 .03 M .51 1.01 L .51 .53 / two bows back to back with a stem at the top
16ED3 / G M .02 .57 C .34 .62 .54 .71 .54 .84 C .54 .92 .47 .97 .34 .97 C .20 .97 .13 .92 .13 .82 C .13 .62 .60 .51 .60 .21 C .60 .10 .50 .02 .36 .02 C .20 .02 .13 .10 .13 .22 C .13 .38 .32 .43 .70 .50 / like 8 with a long end at the left and one at the right
""")
ABOUT = "Beria Erfe has capitals and small letters, which often differ in shape. Small letters stand on the line; capitals are as tall and run a little below it."
alphabet(globals(), FORMS, words=NOTES, bold=0.88, depth=0.35, pairs=lambda a, b: False)
METRICS = (1010, -480)
_l = [chr(u) for u in FORMS]
_words = " ".join("".join(_l[(i * a + b) % len(_l)] for a, b in ((1, 0), (7, 3), (5, 1), (3, 2))[:2 + i % 3]) for i in range(len(_l)))
QA = dict(
    code="Berf", ocr=None, letters=[c for c in _l if c not in ""], words=_words, ref="𖻁",
    trusted=["npm/kedebideri"], pointed=_words, room=(-560, 1330))
ACCEPTED = {"a sharp corner in bold, drawn like the corners of Arbux Sans's Z, N and M": "𖺠𖺨𖺮𖺯𖺵𖺻𖺾𖻊𖻐", "where two strokes meet": "𖻀"}      # looked at zoomed in (qa_zoom.py)
